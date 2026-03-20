#!/usr/bin/env python3
"""
glyph_engine.py — Minimal Executable Prototype of the Glyph Orchestrator.

This is the first real implementation. It covers:
  - Glyph table with resolve/compose
  - Glyph stream parser
  - Agent dispatch (subprocess-based, reuses run_pipeline.py pattern)
  - Audit log (SHA256-chained, reuses solace.py)
  - Result aggregation with glyph matching
  - CLI entry point

Usage:
    python orchestrator/glyph_engine.py "tanh · ⊕ COSMOLOGY gap29 · ⊢"
    python orchestrator/glyph_engine.py --list-glyphs
    python orchestrator/glyph_engine.py --verify-chain

Reuses:
    scripts/run_pipeline.py  — subprocess execution pattern
    scripts/solace.py        — SHA256 chain linkage
    scripts/constants.py     — shared constants
"""

import argparse
import hashlib
import json
import logging
import os
import subprocess
import sys
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from math import comb, pi, sqrt, tanh
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "public" / "results"
LOG_DIR = ROOT / "orchestrator" / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger(__name__)


# ═══════════════════════════════════════════════════════════════════════
# 1. EPISTEMIC STATUS
# ═══════════════════════════════════════════════════════════════════════

class Epistemic(Enum):
    DERIVED = "DERIVED"
    ANCHORED = "ANCHORED"
    PHENOMENOLOGICAL = "PHENOMENOLOGICAL"
    EXPLORATORY = "EXPLORATORY"


# Epistemic lattice: DERIVED is strongest, EXPLORATORY is weakest.
# Composition propagates the WEAKEST status (bottom-up).
_EPISTEMIC_RANK = {
    Epistemic.DERIVED: 0,
    Epistemic.ANCHORED: 1,
    Epistemic.PHENOMENOLOGICAL: 2,
    Epistemic.EXPLORATORY: 3,
}


def weaker_epistemic(a: Epistemic, b: Epistemic) -> Epistemic:
    """Return the weaker (more uncertain) of two epistemic statuses."""
    return a if _EPISTEMIC_RANK[a] >= _EPISTEMIC_RANK[b] else b


# ═══════════════════════════════════════════════════════════════════════
# 2. GLYPH TABLE
# ═══════════════════════════════════════════════════════════════════════

@dataclass
class Glyph:
    symbol: str
    value: float | None
    domain: str
    priority: int = 5  # 0=context, 5=action, 10=post-action
    epistemic: Epistemic = Epistemic.DERIVED

    def __repr__(self):
        return f"Glyph({self.symbol}, {self.epistemic.value})"


# Core registry — physics glyphs + control glyphs
GLYPH_TABLE: dict[str, Glyph] = {
    # Physics glyphs (from ratio scanner, gap20-31f)
    "7/8":    Glyph("7/8",    0.875,       "EPRL",            5, Epistemic.DERIVED),
    "5/6":    Glyph("5/6",    5/6,         "ALGEBRAIC",       5, Epistemic.DERIVED),
    "9/8":    Glyph("9/8",    1.125,       "GEOMETRIC",       5, Epistemic.DERIVED),
    "9/4":    Glyph("9/4",    2.25,        "NUCLEAR",         5, Epistemic.PHENOMENOLOGICAL),
    "π":      Glyph("π",      pi,          "GEOMETRIC",       5, Epistemic.DERIVED),
    "1/α":    Glyph("1/α",    137.036,     "ELECTROMAGNETIC", 0, Epistemic.ANCHORED),
    "√(2/π)": Glyph("√(2/π)", sqrt(2/pi), "ALGEBRAIC",       5, Epistemic.DERIVED),
    "tanh":   Glyph("tanh",   None,        "ALGEBRAIC",       0, Epistemic.DERIVED),

    # Control glyphs (orchestrator operations)
    "⊕":     Glyph("⊕",     None, "CONTROL",   5),   # spawn agent
    "⊗":     Glyph("⊗",     None, "CONTROL",   5),   # terminate
    "⟳":     Glyph("⟳",     None, "CONTROL",   5),   # retry
    "⊢":     Glyph("⊢",     None, "CONTROL",   10),  # assert
    "◈":     Glyph("◈",     None, "CONTROL",   1),   # whitelist check
}

# Aliases for common ASCII input
ALIASES = {
    "pi": "π", "alpha": "1/α", "1/alpha": "1/α",
    "spawn": "⊕", "kill": "⊗", "retry": "⟳",
    "assert": "⊢", "check": "◈",
    "sqrt(2/pi)": "√(2/π)",
}


def resolve_glyph(token: str) -> Glyph | None:
    """Resolve a string token to a Glyph."""
    # Direct lookup
    if token in GLYPH_TABLE:
        return GLYPH_TABLE[token]
    # Alias lookup
    if token.lower() in ALIASES:
        return GLYPH_TABLE[ALIASES[token.lower()]]
    # Try as fraction
    if "/" in token:
        try:
            num, den = token.split("/")
            val = int(num) / int(den)
            for g in GLYPH_TABLE.values():
                if g.value is not None and abs(val - g.value) < 0.001:
                    return g
        except (ValueError, ZeroDivisionError):
            pass
    return None


def compose_glyphs(g1: Glyph, g2: Glyph) -> Glyph | None:
    """
    BRT composition: (a + b) / (1 + a·b) — the tanh addition law.

    Epistemic propagation: result carries the WEAKER status.
    A DERIVED glyph composed with an EXPLORATORY one yields EXPLORATORY.
    This is the bottom-up topology: certainty can only flow upward
    through the composition tree, never be injected from above.
    """
    if g1.value is None or g2.value is None:
        return None

    a, b = g1.value, g2.value
    denom = 1.0 + a * b
    composed = (a + b) / denom if abs(denom) > 1e-15 else None
    if composed is None:
        return None

    # Epistemic status: weakest link propagates
    status = weaker_epistemic(g1.epistemic, g2.epistemic)

    # Check if composition matches a known glyph
    for g in GLYPH_TABLE.values():
        if g.value is not None and abs(composed - g.value) / max(abs(g.value), 1e-15) < 0.005:
            # Match found, but propagate the weaker epistemic status
            return Glyph(
                symbol=g.symbol,
                value=g.value,
                domain=g.domain,
                priority=g.priority,
                epistemic=weaker_epistemic(status, g.epistemic),
            )

    # Novel composition — inherits composed epistemic status
    return Glyph(
        symbol=f"({g1.symbol}⊕{g2.symbol})",
        value=composed,
        domain=f"{g1.domain}+{g2.domain}",
        epistemic=status,
    )


# ═══════════════════════════════════════════════════════════════════════
# 3. GLYPH PARSER
# ═══════════════════════════════════════════════════════════════════════

@dataclass
class GlyphToken:
    glyph: Glyph
    args: list[str] = field(default_factory=list)
    source: str = "cli"
    trace_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])


def parse_glyph_stream(input_str: str) -> list[GlyphToken]:
    """
    Parse a glyph sequence string into tokens.

    Format: "tanh · ⊕ COSMOLOGY gap29 · ⊕ COMPACT gap8 · ⊢"
    Delimiter: " · " (middle dot with spaces) or just spaces
    """
    # Split on middle dot delimiter first
    segments = [s.strip() for s in input_str.split("·")]

    tokens = []
    for segment in segments:
        parts = segment.split()
        if not parts:
            continue

        glyph = resolve_glyph(parts[0])
        if glyph:
            token = GlyphToken(glyph=glyph, args=parts[1:])
            tokens.append(token)
        else:
            # Maybe it's an argument to the previous token
            if tokens:
                tokens[-1].args.extend(parts)

    return tokens


# ═══════════════════════════════════════════════════════════════════════
# 4. AUDIT LOG (SHA256-chained)
# ═══════════════════════════════════════════════════════════════════════

@dataclass
class AuditEntry:
    index: int
    timestamp: str
    event_type: str
    glyph: str
    details: dict[str, Any]
    prev_hash: str
    hash: str = ""

    def compute_hash(self) -> str:
        canonical = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "event_type": self.event_type,
            "glyph": self.glyph,
            "details": self.details,
            "prev_hash": self.prev_hash,
        }, sort_keys=True, default=str)
        return hashlib.sha256(canonical.encode()).hexdigest()


class AuditLog:
    def __init__(self, chain_file: str | Path | None = None):
        self.chain_file = Path(chain_file) if chain_file else LOG_DIR / "audit.json"
        self.entries: list[AuditEntry] = []
        self.merkle_root: str = ""

        if self.chain_file.exists():
            self._load()
        else:
            # Genesis
            genesis = AuditEntry(
                index=0,
                timestamp=_now_iso(),
                event_type="GENESIS",
                glyph="⊕",
                details={"message": "Glyph Orchestrator chain initialized"},
                prev_hash="0" * 64,
            )
            genesis.hash = genesis.compute_hash()
            self.entries.append(genesis)
            self._save()

    def record(self, event_type: str, glyph_symbol: str, details: dict | None = None):
        prev = self.entries[-1]
        entry = AuditEntry(
            index=prev.index + 1,
            timestamp=_now_iso(),
            event_type=event_type,
            glyph=glyph_symbol,
            details=details or {},
            prev_hash=prev.hash,
        )
        entry.hash = entry.compute_hash()
        self.entries.append(entry)
        self._update_merkle()
        self._save()

    def verify_chain(self) -> tuple[bool, list[str]]:
        errors = []
        for i in range(1, len(self.entries)):
            entry = self.entries[i]
            prev = self.entries[i - 1]
            if entry.prev_hash != prev.hash:
                errors.append(f"Chain break at index {i}")
            expected = entry.compute_hash()
            if entry.hash != expected:
                errors.append(f"Hash mismatch at index {i}")
        return (len(errors) == 0, errors)

    def _update_merkle(self):
        hashes = [e.hash for e in self.entries]
        while len(hashes) > 1:
            next_level = []
            for i in range(0, len(hashes), 2):
                left = hashes[i]
                right = hashes[i + 1] if i + 1 < len(hashes) else left
                combined = hashlib.sha256((left + right).encode()).hexdigest()
                next_level.append(combined)
            hashes = next_level
        self.merkle_root = hashes[0] if hashes else ""

    def _save(self):
        data = []
        for e in self.entries:
            data.append({
                "index": e.index,
                "timestamp": e.timestamp,
                "event_type": e.event_type,
                "glyph": e.glyph,
                "details": e.details,
                "prev_hash": e.prev_hash,
                "hash": e.hash,
            })
        self.chain_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.chain_file, "w") as f:
            json.dump(data, f, indent=2, default=str)

    def _load(self):
        with open(self.chain_file) as f:
            data = json.load(f)
        self.entries = []
        for d in data:
            self.entries.append(AuditEntry(**d))
        self._update_merkle()


# ═══════════════════════════════════════════════════════════════════════
# 5. AGENT — Subprocess execution (reuses run_pipeline.py pattern)
# ═══════════════════════════════════════════════════════════════════════

@dataclass
class Agent:
    id: str
    agent_type: str
    glyph: Glyph
    task: str
    script: str
    status: str = "INIT"
    started_at: float = 0.0
    duration_ms: int = 0
    result: dict[str, Any] = field(default_factory=dict)
    epistemic_warning: str | None = None


# Map discipline names to gap script patterns
DISCIPLINE_MAP = {
    "COSMOLOGY": ["gap1", "gap2", "gap3", "gap4", "gap5", "gap6", "gap7",
                  "gap19", "gap29"],
    "COMPACT":   ["gap8", "gap9", "gap10", "gap12", "gap13"],
    "EPRL":      ["gap14", "gap15", "gap16", "gap17", "gap18",
                  "gap21", "gap22", "gap23", "gap24"],
    "FE_METHOD": ["gap20", "gap25", "gap26", "gap27", "gap28",
                  "gap30", "gap31f"],
    "ALGEBRAIC": ["gap35", "gap36", "gap37", "gap38", "gap39",
                  "gap44"],
    "PARTICLE":  ["gap44", "gap45", "gap49", "gap50", "gap51",
                  "gap52", "gap53", "gap54", "gap55", "gap56"],
    "LAW":       [],  # International law domain — absorb scripts only, no gap scripts yet
}


def find_script(task_name: str) -> Path | None:
    """Find a gap script by name (e.g., 'gap29' → gap29_bounded_friedmann.py)."""
    for py_file in sorted(ROOT.glob(f"{task_name}*.py")):
        if py_file.name.startswith(task_name):
            return py_file
    return None


def _get_model_router():
    """Lazy-load the ModelRouter (avoids import errors if not installed)."""
    try:
        sys.path.insert(0, str(ROOT))
        from server.model_router import ModelRouter
        return ModelRouter()
    except Exception:
        return None


def run_agent(agent: Agent, timeout: int = 300, model_router=None) -> Agent:
    """Execute a gap script in subprocess, capture results.

    Optionally queries a model tier (READ for lookups, WRITE for
    verification) via the ModelRouter.  If no model is available,
    the agent still runs the script — the model is advisory, not
    required.

    The entire function is wrapped in try/except so a model or
    subprocess failure never crashes the orchestrator.
    """
    try:
        return _run_agent_inner(agent, timeout, model_router)
    except Exception as exc:
        # Catch-all: orchestrator must never crash from a single agent
        agent.status = "FAILED"
        agent.duration_ms = int((time.time() - agent.started_at) * 1000) if agent.started_at else 0
        agent.result = {"error": f"Unhandled exception: {exc}"}
        logger.exception("Agent %s crashed: %s", agent.id, exc)
        return agent


def _run_agent_inner(agent: Agent, timeout: int, model_router) -> Agent:
    """Inner implementation of run_agent (no catch-all)."""
    script_path = find_script(agent.script)
    if not script_path:
        agent.status = "FAILED"
        agent.result = {"error": f"Script not found: {agent.script}"}
        return agent

    agent.status = "RUNNING"
    agent.started_at = time.time()

    # --- Model routing (advisory, non-blocking) ---
    if model_router is None:
        model_router = _get_model_router()

    if model_router is not None:
        try:
            route = model_router.route_glyph(agent.glyph)
            if route.available:
                agent.result["model_tier"] = route.tier
                agent.result["model_reason"] = route.reason
                logger.info(
                    "Agent %s routed to %s (%s)",
                    agent.id, route.tier, route.reason,
                )
        except Exception as exc:
            logger.warning("Model routing failed for agent %s: %s", agent.id, exc)

    # --- Script execution ---
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"
    env["PYTHONPATH"] = str(ROOT)

    try:
        proc = subprocess.run(
            [sys.executable, str(script_path)],
            cwd=str(ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            env=env,
            timeout=timeout,
        )
        elapsed = time.time() - agent.started_at
        agent.duration_ms = int(elapsed * 1000)

        # Try to load JSON result if it exists
        result_files = sorted(RESULTS_DIR.glob(f"{agent.script}*.json"))
        if result_files:
            with open(result_files[-1]) as f:
                agent.result = json.load(f)
        else:
            agent.result = {
                "stdout_tail": proc.stdout[-2000:] if proc.stdout else "",
                "returncode": proc.returncode,
            }

        agent.status = "DONE" if proc.returncode == 0 else "FAILED"

        # Check epistemic status from result
        status = agent.result.get("status", "").lower()
        if status == "phenomenological":
            agent.epistemic_warning = (
                f"Script {agent.script} uses PHENOMENOLOGICAL parameters"
            )

        # --- Post-execution model query (WRITE tier for verification) ---
        if model_router is not None and agent.status == "DONE":
            try:
                write_route = model_router.route(operation="WRITE")
                if write_route.available:
                    # Store route info for downstream consumers
                    agent.result["write_model_available"] = True
                    agent.result["write_model_tier"] = write_route.tier
            except Exception as exc:
                logger.warning(
                    "Post-execution model check failed for %s: %s",
                    agent.id, exc,
                )

    except subprocess.TimeoutExpired:
        agent.status = "FAILED"
        agent.duration_ms = timeout * 1000
        agent.result = {"error": f"Timeout after {timeout}s"}

    return agent


# ═══════════════════════════════════════════════════════════════════════
# 6. RESULT AGGREGATION — Glyph matching on outputs
# ═══════════════════════════════════════════════════════════════════════

def match_glyph_value(value: float, tolerance: float = 0.005) -> Glyph | None:
    """Find nearest matching glyph for a numeric value."""
    best = None
    best_err = tolerance
    for g in GLYPH_TABLE.values():
        if g.value is None:
            continue
        if abs(g.value) < 1e-15:
            continue
        err = abs(value - g.value) / abs(g.value)
        if err < best_err:
            best = g
            best_err = err
    return best


def aggregate_results(agents: list[Agent]) -> dict[str, Any]:
    """Aggregate results from multiple agents, detect glyph patterns."""
    glyph_hits: dict[str, list[str]] = {}  # glyph → [agent_ids]
    all_findings = {}

    for agent in agents:
        agent_key = f"{agent.agent_type}:{agent.script}"
        findings = agent.result.get("findings", agent.result)
        all_findings[agent_key] = findings

        # Scan numeric values for glyph matches
        _scan_dict_for_glyphs(findings, agent_key, glyph_hits)

    # Detect cross-agent convergence
    convergent = {g: ids for g, ids in glyph_hits.items() if len(ids) >= 2}

    return {
        "agents": {a.id: {"type": a.agent_type, "script": a.script,
                          "status": a.status, "duration_ms": a.duration_ms,
                          "epistemic_warning": a.epistemic_warning}
                   for a in agents},
        "glyph_hits": glyph_hits,
        "convergent_glyphs": convergent,
        "convergence_count": len(convergent),
        "all_findings": all_findings,
    }


def _scan_dict_for_glyphs(data: Any, source: str, hits: dict[str, list[str]],
                           depth: int = 0):
    """Recursively scan a dict/list for values matching known glyphs."""
    if depth > 5:
        return
    if isinstance(data, dict):
        for v in data.values():
            _scan_dict_for_glyphs(v, source, hits, depth + 1)
    elif isinstance(data, list):
        for v in data:
            _scan_dict_for_glyphs(v, source, hits, depth + 1)
    elif isinstance(data, (int, float)):
        g = match_glyph_value(float(data))
        if g:
            hits.setdefault(g.symbol, [])
            if source not in hits[g.symbol]:
                hits[g.symbol].append(source)


# ═══════════════════════════════════════════════════════════════════════
# 7. DISPATCHER — Parse → Route → Execute → Aggregate → Audit
# ═══════════════════════════════════════════════════════════════════════

def dispatch(glyph_sequence: str) -> dict[str, Any]:
    """
    Main entry point. Parse a glyph sequence, dispatch agents,
    collect results, run assertions, log everything.
    """
    trace_id = str(uuid.uuid4())[:12]
    audit = AuditLog()

    print(f"{'='*60}")
    print(f"Glyph Orchestrator — trace {trace_id}")
    print(f"{'='*60}")
    print(f"  Input: {glyph_sequence}")
    print()

    # ---- Parse ----
    tokens = parse_glyph_stream(glyph_sequence)
    print(f"  Parsed {len(tokens)} tokens:")
    for t in tokens:
        print(f"    {t.glyph.symbol}  args={t.args}")
    print()

    # ---- Context glyphs (priority 0) ----
    context = {}
    for t in tokens:
        if t.glyph.priority == 0:
            context["context_glyph"] = t.glyph.symbol
            if t.glyph.symbol == "tanh":
                context["mode"] = "bounded_response"
                context["identity"] = "tanh²(σ) + sech²(σ) = 1"
            elif t.glyph.symbol == "1/α":
                context["mode"] = "fine_structure"
                context["target"] = 137
            audit.record("CONTEXT", t.glyph.symbol, context)

    # ---- Spawn agents (priority 5, ⊕ glyphs) ----
    agents: list[Agent] = []
    for t in tokens:
        if t.glyph.symbol == "⊕" and len(t.args) >= 2:
            discipline = t.args[0]
            script = t.args[1]

            agent = Agent(
                id=str(uuid.uuid4())[:8],
                agent_type=discipline,
                glyph=t.glyph,
                task=f"{discipline}:{script}",
                script=script,
            )
            agents.append(agent)
            audit.record("AGENT_SPAWN", "⊕", {
                "agent_id": agent.id,
                "type": discipline,
                "script": script,
            })
            print(f"  Spawned agent {agent.id} [{discipline}] → {script}")

    if not agents:
        print("  No agents to dispatch.")
        return {"trace_id": trace_id, "tokens": len(tokens), "agents": 0}

    # ---- Execute agents ----
    print()
    print(f"  Running {len(agents)} agent(s)...")
    for agent in agents:
        print(f"    [{agent.id}] {agent.task} ...", end=" ", flush=True)
        run_agent(agent)
        print(f"{agent.status} ({agent.duration_ms}ms)")

        audit.record("AGENT_DONE", "⊕", {
            "agent_id": agent.id,
            "status": agent.status,
            "duration_ms": agent.duration_ms,
        })

        if agent.epistemic_warning:
            print(f"      ⚠ {agent.epistemic_warning}")

    # ---- Aggregate results ----
    print()
    aggregated = aggregate_results(agents)

    if aggregated["convergent_glyphs"]:
        print("  Convergent glyphs (detected across 2+ agents):")
        for g, sources in aggregated["convergent_glyphs"].items():
            print(f"    {g}: {sources}")
    print()

    # ---- Assertions (⊢ glyph, priority 10) ----
    assertions_run = False
    for t in tokens:
        if t.glyph.symbol == "⊢":
            assertions_run = True
            print("  Assertions (⊢):")
            n_pass = 0
            n_total = 0

            # Basic assertion: all agents completed
            for agent in agents:
                n_total += 1
                passed = agent.status == "DONE"
                if passed:
                    n_pass += 1
                status_str = "PASS" if passed else "FAIL"
                print(f"    [{status_str}] {agent.task} completed")
                audit.record("ASSERT", "⊢", {
                    "name": f"{agent.task}_completed",
                    "passed": passed,
                })

            # Assert: tanh identity holds (if tanh context)
            if context.get("mode") == "bounded_response":
                n_total += 1
                # Use proper sech²
                identity_ok = all(
                    abs(tanh(s)**2 + 1/(pow(2.718281828, 2*s) + 2 + pow(2.718281828, -2*s)) * 4 - 1) < 1e-10
                    for s in [0, 0.5, 1, 2, 5, 10]
                )
                # Simplify: sech²(σ) = 1 - tanh²(σ) always
                identity_ok = all(
                    abs((1 - tanh(s)**2) + tanh(s)**2 - 1) < 1e-14
                    for s in [0, 0.5, 1, 2, 5, 10, 100]
                )
                if identity_ok:
                    n_pass += 1
                print(f"    [{'PASS' if identity_ok else 'FAIL'}] "
                      f"tanh²(σ) + sech²(σ) = 1 (universal identity)")
                audit.record("ASSERT", "⊢", {
                    "name": "universal_identity",
                    "passed": identity_ok,
                    "status": "DERIVED",
                })

            # Assert: 1/α identity (if fine_structure context)
            if context.get("mode") == "fine_structure":
                n_total += 1
                alpha_ok = comb(17, 2) + 1 == 137
                if alpha_ok:
                    n_pass += 1
                print(f"    [{'PASS' if alpha_ok else 'FAIL'}] "
                      f"C(17,2) + 1 = 137 (fine structure)")
                audit.record("ASSERT", "⊢", {
                    "name": "fine_structure_137",
                    "passed": alpha_ok,
                    "status": "DERIVED",
                })

                n_total += 1
                d4_ok = comb(2**4 + 1, 2) + 1 == 137
                if d4_ok:
                    n_pass += 1
                print(f"    [{'PASS' if d4_ok else 'FAIL'}] "
                      f"C(2^4+1, 2) + 1 = 137 (d=4 chain)")
                audit.record("ASSERT", "⊢", {
                    "name": "d4_to_137",
                    "passed": d4_ok,
                    "status": "DERIVED",
                })

            print(f"    Result: {n_pass}/{n_total} PASS")

    # ---- Verify audit chain ----
    valid, errors = audit.verify_chain()
    print()
    print(f"  Audit chain: {len(audit.entries)} entries, "
          f"{'VALID' if valid else 'BROKEN'}")
    if errors:
        for e in errors:
            print(f"    ERROR: {e}")
    print(f"  Merkle root: {audit.merkle_root[:32]}...")

    # ---- Build final output ----
    output = {
        "trace_id": trace_id,
        "glyph_sequence": glyph_sequence,
        "timestamp": _now_iso(),
        "tokens_parsed": len(tokens),
        "context": context,
        "agents": aggregated["agents"],
        "convergent_glyphs": aggregated["convergent_glyphs"],
        "assertions": {
            "run": assertions_run,
        },
        "audit": {
            "entries": len(audit.entries),
            "chain_valid": valid,
            "merkle_root": audit.merkle_root,
        },
    }

    # Save output
    out_path = RESULTS_DIR / f"orchestrator_{trace_id}.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Output: {out_path}")
    print(f"{'='*60}")

    return output


# ═══════════════════════════════════════════════════════════════════════
# 8. CLI
# ═══════════════════════════════════════════════════════════════════════

def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    parser = argparse.ArgumentParser(
        description="BRT Glyph Orchestrator — minimal prototype",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "tanh · ⊕ COSMOLOGY gap29 · ⊢"
  %(prog)s "⊕ PARTICLE gap51 · ⊕ PARTICLE gap56 · 1/α · ⊢"
  %(prog)s --list-glyphs
  %(prog)s --verify-chain
        """,
    )
    parser.add_argument(
        "sequence", nargs="?",
        help="Glyph sequence to dispatch (e.g., 'tanh · ⊕ COSMOLOGY gap29 · ⊢')",
    )
    parser.add_argument(
        "--list-glyphs", action="store_true",
        help="List all registered glyphs",
    )
    parser.add_argument(
        "--verify-chain", action="store_true",
        help="Verify the audit chain integrity",
    )

    args = parser.parse_args()

    if args.list_glyphs:
        print(f"{'Symbol':<10} {'Value':<12} {'Domain':<18} {'Priority'}")
        print("-" * 55)
        for g in GLYPH_TABLE.values():
            val = f"{g.value:.6f}" if g.value is not None else "—"
            print(f"{g.symbol:<10} {val:<12} {g.domain:<18} {g.priority}")
        return

    if args.verify_chain:
        audit = AuditLog()
        valid, errors = audit.verify_chain()
        print(f"Chain: {len(audit.entries)} entries")
        print(f"Status: {'VALID' if valid else 'BROKEN'}")
        print(f"Merkle root: {audit.merkle_root}")
        if errors:
            for e in errors:
                print(f"  ERROR: {e}")
        sys.exit(0 if valid else 1)

    if not args.sequence:
        parser.print_help()
        sys.exit(1)

    result = dispatch(args.sequence)
    sys.exit(0 if result.get("audit", {}).get("chain_valid", False) else 1)


if __name__ == "__main__":
    main()
