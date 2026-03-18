#!/usr/bin/env python3
"""
model_router.py — Tiered Model Router for BRT Orchestrator

Routes queries to the appropriate model tier based on operation type:

  READ  (lookups, queries)     → fast/small model (8B, port 5001)
  WRITE (verify, anchor, save) → reasoning model  (14B, port 5000)

The router checks provider availability and falls back gracefully:
  - If the target tier is unavailable, try the other tier
  - If no model is available, return None (orchestrator runs without model)

USAGE
-----
    from server.model_router import ModelRouter

    router = ModelRouter()
    provider = router.route("READ", glyph="1/α")   # fast model
    provider = router.route("WRITE", glyph="⊢")    # reasoning model

    # Or let the router decide from glyph properties:
    provider = router.route_glyph(glyph)  # auto-detect read vs write

DESIGN
------
- READ operations: glyph lookups, constant retrieval, status checks
- WRITE operations: verification chains, derivation checks, anchor updates
- Routing signals: glyph symbol (⊢ = write), epistemic status, priority
- Graceful degradation: works with 0, 1, or 2 models available

Author: Claude (Opus 4.6)
Date: 2026-03-18
"""

import json
import logging
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger(__name__)

CONFIG_PATH = Path(__file__).parent / "model_tiers.json"

# Default tier configuration
DEFAULT_TIERS = {
    "tiers": {
        "fast": {
            "name": "fast",
            "description": "Fast lookups, glyph queries, constant retrieval",
            "port": 5001,
            "url": "http://localhost:5001",
            "models": [
                "cognitivecomputations/Dolphin3.0-Llama3.1-8B",
                "Qwen/Qwen2.5-Math-7B-Instruct",
            ],
            "max_tokens": 1024,
            "temperature": 0.05,
        },
        "reason": {
            "name": "reason",
            "description": "Verification, derivation chains, anchor updates",
            "port": 5000,
            "url": "http://localhost:5000",
            "models": [
                "deepseek-ai/DeepSeek-R1-Distill-Qwen-14B",
                "microsoft/Phi-4-reasoning-plus",
                "Qwen/Qwen3-14B",
            ],
            "max_tokens": 2048,
            "temperature": 0.1,
        },
    },
    "routing_rules": {
        "glyph_write_symbols": ["⊢", "⊗"],
        "glyph_read_symbols": ["◈", "⊕", "⟳"],
        "epistemic_write": ["DERIVED", "ANCHORED"],
        "epistemic_read": ["PHENOMENOLOGICAL", "EXPLORATORY"],
        "priority_threshold": 8,
    },
}

# Glyph symbols that signal WRITE operations (verification, assertion)
WRITE_GLYPHS = {"⊢", "⊗"}

# Glyph symbols that signal READ operations (lookup, spawn, check)
READ_GLYPHS = {"◈", "⊕", "⟳"}


@dataclass
class RouteResult:
    """Result of a routing decision."""

    tier: str  # "fast" or "reason"
    url: str
    available: bool
    max_tokens: int
    temperature: float
    reason: str


class ModelRouter:
    """Routes queries to the appropriate model tier."""

    def __init__(self, config_path=None):
        self.config_path = Path(config_path) if config_path else CONFIG_PATH
        self.config = self._load_config()
        self._cache = {}  # tier -> (alive, timestamp)

    def _load_config(self):
        """Load tier config from disk, or create defaults."""
        if self.config_path.exists():
            with open(self.config_path) as f:
                return json.load(f)
        # Write defaults
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_path, "w") as f:
            json.dump(DEFAULT_TIERS, f, indent=2)
        return DEFAULT_TIERS

    def _check_alive(self, tier_name, force=False):
        """Check if a tier's server is alive. Caches for 30s."""
        now = datetime.now(timezone.utc).timestamp()
        if not force and tier_name in self._cache:
            alive, ts = self._cache[tier_name]
            if now - ts < 30:
                return alive

        tier = self.config["tiers"].get(tier_name)
        if not tier:
            return False

        url = tier.get("url", f"http://localhost:{tier.get('port', 5000)}")
        try:
            req = urllib.request.urlopen(f"{url}/health", timeout=2)
            data = json.loads(req.read().decode())
            alive = data.get("status") == "ok"
        except Exception:
            alive = False

        self._cache[tier_name] = (alive, now)
        return alive

    def classify_operation(self, operation=None, glyph=None, epistemic=None,
                           priority=None):
        """Classify an operation as READ or WRITE.

        Args:
            operation: Explicit "READ" or "WRITE"
            glyph: Glyph object or symbol string
            epistemic: Epistemic status string
            priority: Glyph priority (0-10)

        Returns:
            "READ" or "WRITE"
        """
        # Explicit override
        if operation in ("READ", "WRITE"):
            return operation

        # Glyph-based classification
        symbol = glyph if isinstance(glyph, str) else getattr(glyph, "symbol", "")
        if symbol in WRITE_GLYPHS:
            return "WRITE"
        if symbol in READ_GLYPHS:
            return "READ"

        # Epistemic-based: DERIVED/ANCHORED need reasoning model
        rules = self.config.get("routing_rules", {})
        if epistemic:
            ep_str = epistemic if isinstance(epistemic, str) else epistemic.value
            if ep_str in rules.get("epistemic_write", []):
                return "WRITE"
            if ep_str in rules.get("epistemic_read", []):
                return "READ"

        # Priority-based: high priority = assertion = write
        threshold = rules.get("priority_threshold", 8)
        if priority is not None and priority >= threshold:
            return "WRITE"

        # Default to READ (cheaper)
        return "READ"

    def route(self, operation=None, glyph=None, epistemic=None,
              priority=None):
        """Route to the appropriate model tier.

        Returns a RouteResult with the best available provider,
        or available=False if nothing is up.
        """
        op = self.classify_operation(operation, glyph, epistemic, priority)

        # Map operation to primary/fallback tiers
        if op == "WRITE":
            primary, fallback = "reason", "fast"
        else:
            primary, fallback = "fast", "reason"

        # Try primary tier
        if self._check_alive(primary):
            tier = self.config["tiers"][primary]
            return RouteResult(
                tier=primary,
                url=tier.get("url", f"http://localhost:{tier.get('port', 5000)}"),
                available=True,
                max_tokens=tier.get("max_tokens", 2048),
                temperature=tier.get("temperature", 0.1),
                reason=f"{op} → {primary} (primary)",
            )

        # Try fallback tier
        if self._check_alive(fallback):
            tier = self.config["tiers"][fallback]
            return RouteResult(
                tier=fallback,
                url=tier.get("url", f"http://localhost:{tier.get('port', 5000)}"),
                available=True,
                max_tokens=tier.get("max_tokens", 2048),
                temperature=tier.get("temperature", 0.1),
                reason=f"{op} → {fallback} (fallback, {primary} unavailable)",
            )

        # Nothing available
        return RouteResult(
            tier=primary,
            url="",
            available=False,
            max_tokens=0,
            temperature=0,
            reason=f"No model available for {op} (both tiers offline)",
        )

    def route_glyph(self, glyph):
        """Route based on glyph properties (convenience method)."""
        symbol = glyph if isinstance(glyph, str) else getattr(glyph, "symbol", "")
        epistemic = getattr(glyph, "epistemic", None)
        priority = getattr(glyph, "priority", None)
        return self.route(glyph=symbol, epistemic=epistemic, priority=priority)

    def query_model(self, route_result, prompt, endpoint="/generate"):
        """Send a query to the routed model. Returns response dict or None."""
        if not route_result.available:
            return None

        payload = json.dumps({
            "prompt": prompt,
            "max_tokens": route_result.max_tokens,
            "temperature": route_result.temperature,
        }).encode()

        url = f"{route_result.url}{endpoint}"
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            logger.warning("Model query failed (%s): %s", url, e)
            return None

    def status(self):
        """Return status of all tiers."""
        result = {}
        for name in self.config["tiers"]:
            alive = self._check_alive(name, force=True)
            tier = self.config["tiers"][name]
            result[name] = {
                "alive": alive,
                "url": tier.get("url", f"http://localhost:{tier.get('port', 5000)}"),
                "models": tier.get("models", []),
                "description": tier.get("description", ""),
            }
        return result


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main():
    import sys

    router = ModelRouter()

    if len(sys.argv) < 2 or sys.argv[1] == "status":
        print("Model Router — Tier Status")
        print("=" * 50)
        for name, info in router.status().items():
            status_str = "ALIVE" if info["alive"] else "OFFLINE"
            print(f"  [{status_str}] {name}: {info['url']}")
            print(f"           {info['description']}")
            print(f"           Models: {', '.join(info['models'][:2])}")
        return

    if sys.argv[1] == "route":
        op = sys.argv[2] if len(sys.argv) > 2 else "READ"
        result = router.route(operation=op)
        print(f"Operation: {op}")
        print(f"Tier:      {result.tier}")
        print(f"URL:       {result.url}")
        print(f"Available: {result.available}")
        print(f"Reason:    {result.reason}")
        return

    if sys.argv[1] == "test":
        # Quick test: route a glyph
        for symbol in ["⊕", "⊢", "◈", "1/α", "tanh"]:
            result = router.route(glyph=symbol)
            print(f"  {symbol:6s} → {result.tier:6s} ({result.reason})")
        return

    print("Usage:")
    print("  python server/model_router.py status   # check tier health")
    print("  python server/model_router.py route READ|WRITE")
    print("  python server/model_router.py test     # route test glyphs")


if __name__ == "__main__":
    main()
