"""
solace-agent reference: truth loop in pure Python.

Day 1 of Phase 7. This is the smallest possible end-to-end demonstration
of the BI-native agent inner loop running against real BRT anchors.

The loop has five stages:

    [1] bound-check     → is the answer already in the truth library?
    [2] provider-router → if not, pick the cheapest provider that can answer
    [3] truth-loop      → the bounded oscillator (tanh + sech²)
    [4] verify          → reconcile every numerical claim against an anchor
    [5] solace-chain    → append (query, answer, verification) to the chain

This file imports the existing 65-claim truth library directly from
`gap177_reanchor_truth_library.py` rather than duplicating the data.
The chain is written to `sample_chain.jsonl` next to this file.

Run from the BRT root:

    python solace-agent/reference/truth_loop.py

No external dependencies beyond stdlib + numpy (already a BRT requirement).
No network. No API keys. No Anthropic. The brain answers from itself.

License: GPL-3.0
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import numpy as np

# ─────────────────────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────────────────────

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
TRUTH_LIBRARY_PATH = REPO_ROOT / "gap177_reanchor_truth_library.py"
CHAIN_PATH = Path(__file__).resolve().parent / "sample_chain.jsonl"

BI_FLOOR = 1.0 / 15.0          # the 1/15 floor — sech² convergence threshold
MAX_LOOP_STEPS = 32            # hard cap on oscillator iterations
GENESIS_HASH = "0" * 64        # chain genesis link

# ─────────────────────────────────────────────────────────────────────
# Truth library loader
# ─────────────────────────────────────────────────────────────────────


def load_truth_library() -> list[dict[str, Any]]:
    """Import gap177's CLAIMS list directly. No copy, no duplication.

    The truth library is the source of truth (literally). Any change to
    gap177 propagates here on next run. The 65 claims become 65 anchors.
    """
    spec = importlib.util.spec_from_file_location(
        "gap177_truth_library", TRUTH_LIBRARY_PATH
    )
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load truth library from {TRUTH_LIBRARY_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    claims = list(module.CLAIMS)
    if not claims:
        raise RuntimeError("truth library loaded but CLAIMS is empty")
    return claims


def index_anchors(claims: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Build a name→claim index for O(1) bound-check lookup."""
    index: dict[str, dict[str, Any]] = {}
    for c in claims:
        index[c["name"].lower()] = c
        # Also index by short keywords from the name (first noun-ish token)
        for token in c["name"].lower().replace("(", " ").replace(")", " ").split():
            if len(token) >= 2 and token not in index:
                index[token] = c
    return index


# ─────────────────────────────────────────────────────────────────────
# Stage [1] — bound-check
# ─────────────────────────────────────────────────────────────────────


@dataclass
class Query:
    """A user query in canonical form."""

    text: str
    numerical_claim: float | None = None     # what the user asserts (if any)
    target_name: str | None = None           # which anchor they're asking about


@dataclass
class BoundCheckResult:
    """The output of stage [1]. If hit, no model call is needed."""

    hit: bool
    anchor: dict[str, Any] | None = None
    reason: str = ""


def bound_check(query: Query, anchors: dict[str, dict[str, Any]]) -> BoundCheckResult:
    """Stage [1]: is the answer already in the truth library?

    Returns hit=True if any token of the query matches an anchor name. The
    production version will use embedding similarity; the reference uses
    exact token match because the brain already has the anchor names indexed.
    """
    if query.target_name:
        anchor = anchors.get(query.target_name.lower())
        if anchor is not None:
            return BoundCheckResult(hit=True, anchor=anchor, reason="explicit target")

    text_lower = query.text.lower()
    # Longest key wins — prevents 'fermi' (G_F) from beating 'fermion' (N_gen)
    for key in sorted(anchors.keys(), key=len, reverse=True):
        if len(key) < 3:
            continue
        if key in text_lower:
            return BoundCheckResult(
                hit=True, anchor=anchors[key], reason=f"token match: {key!r}"
            )

    return BoundCheckResult(hit=False, reason="no anchor matches query tokens")


# ─────────────────────────────────────────────────────────────────────
# Stage [2] — provider-router (stub)
# ─────────────────────────────────────────────────────────────────────


@dataclass
class ProviderResponse:
    """What a provider returns when asked something."""

    provider: str
    text: str
    numerical_value: float | None = None
    cost_tokens: int = 0


def provider_router_stub(query: Query) -> ProviderResponse:
    """Stage [2]: stub provider router.

    The production version routes to Ollama (default), Claude Code MCP,
    Grok, Gemini, etc. based on a cheapest-capable-first policy. The
    reference simply returns a placeholder so we can demonstrate the loop
    without a network dependency.

    A query that reaches this stage is one where bound-check missed —
    i.e. an UNTESTED claim. The router would normally return a candidate
    answer; the reference returns a "would-call" placeholder so the
    verify stage can flag UNTESTED downstream.
    """
    return ProviderResponse(
        provider="stub",
        text=f"[would route to ollama:default for {query.text!r}]",
        numerical_value=None,
        cost_tokens=0,
    )


# ─────────────────────────────────────────────────────────────────────
# Stage [3] — the bounded oscillator
# ─────────────────────────────────────────────────────────────────────


@dataclass
class OscillatorTrace:
    """Diagnostic record of one truth-loop convergence."""

    steps: int
    sigma_final: float
    tanh_sq: float        # the committed-to part
    sech_sq: float        # the still-thinking part
    converged: bool       # sech² < BI_FLOOR


def truth_loop_oscillator(initial_sigma: float = 0.0) -> OscillatorTrace:
    """Stage [3]: the bounded oscillator inner loop.

    This is gap188 made operational. tanh(σ) is the bounded answer, sech²(σ)
    is the kinetic term — the energy still in the "still thinking" state.
    The identity tanh²(σ) + sech²(σ) = 1 holds at every step.

    The loop terminates when sech² falls below the BI floor (1/15). The
    1/15 is not arbitrary — it is the structural confidence cap from
    the d²=2^d=16 cell count, with 1 cell reserved for the user.

    Termination is provable: sech²(σ) is monotone decreasing in |σ|, so
    any drive toward larger |σ| converges. The hard MAX_LOOP_STEPS cap
    is defensive only — in practice convergence is reached in <10 steps.
    """
    sigma = float(initial_sigma)
    tanh_sq = math.tanh(sigma) ** 2
    sech_sq = 1.0 - tanh_sq

    for step in range(1, MAX_LOOP_STEPS + 1):
        if sech_sq < BI_FLOOR:
            return OscillatorTrace(
                steps=step,
                sigma_final=sigma,
                tanh_sq=tanh_sq,
                sech_sq=sech_sq,
                converged=True,
            )
        # Drive σ toward the emergence threshold ln(q) = ln(3) ≈ 1.0986
        # which is where tanh(σ) = 0.800 (the universal emergence value).
        sigma += 0.5
        tanh_sq = math.tanh(sigma) ** 2
        sech_sq = 1.0 - tanh_sq

    # Did not converge inside the cap (should never happen with the math)
    return OscillatorTrace(
        steps=MAX_LOOP_STEPS,
        sigma_final=sigma,
        tanh_sq=tanh_sq,
        sech_sq=sech_sq,
        converged=False,
    )


# ─────────────────────────────────────────────────────────────────────
# Stage [4] — verify
# ─────────────────────────────────────────────────────────────────────


VerifyStatus = str  # CONFIRMED | TENSION | CAUTION | INCORRECT | UNTESTED


@dataclass
class VerifyResult:
    """The reconciliation of a numerical claim against an anchor."""

    status: VerifyStatus
    detail: str
    deviation_pct: float | None = None
    anchor_name: str | None = None
    anchor_source: str | None = None


def verify_against_anchor(
    claim_value: float | None, anchor: dict[str, Any] | None
) -> VerifyResult:
    """Stage [4]: reconcile a numerical claim against the truth library.

    The status taxonomy comes from gap177:
      CONFIRMED — within tolerance band of anchor
      TENSION   — outside tolerance but within 5× tolerance
      CAUTION   — outside 5× tolerance but plausible
      INCORRECT — order-of-magnitude wrong
      UNTESTED  — no anchor available
    """
    if anchor is None:
        return VerifyResult(
            status="UNTESTED",
            detail="no anchor matched the query",
        )

    ref_value = float(anchor["ref_value"])
    tolerance_pct = float(anchor["tolerance_pct"])

    # If the user did not assert a value, we are simply *retrieving* the
    # anchor. That is the canonical CONFIRMED case — the answer is the
    # anchor itself.
    if claim_value is None:
        return VerifyResult(
            status="CONFIRMED",
            detail=(
                f"retrieved anchor: {anchor['name']} = "
                f"{anchor['brt_value']:.6g} (BRT) vs "
                f"{ref_value:.6g} ({anchor['ref_source']})"
            ),
            deviation_pct=0.0,
            anchor_name=anchor["name"],
            anchor_source=anchor["ref_source"],
        )

    # The user asserted a value — reconcile it.
    if ref_value == 0:
        deviation_pct = abs(claim_value - ref_value) * 100.0
    else:
        deviation_pct = abs(claim_value - ref_value) / abs(ref_value) * 100.0

    if deviation_pct <= tolerance_pct:
        status: VerifyStatus = "CONFIRMED"
        detail = f"within tolerance ({deviation_pct:.4f}% ≤ {tolerance_pct}%)"
    elif deviation_pct <= 5 * tolerance_pct:
        status = "TENSION"
        detail = f"outside tolerance ({deviation_pct:.4f}% > {tolerance_pct}%)"
    elif deviation_pct <= 50 * tolerance_pct:
        status = "CAUTION"
        detail = f"plausibly anomalous ({deviation_pct:.4f}%)"
    else:
        status = "INCORRECT"
        detail = (
            f"rejected: deviation {deviation_pct:.4f}% exceeds "
            f"{50 * tolerance_pct:.4f}% (50× tolerance band)"
        )

    return VerifyResult(
        status=status,
        detail=detail,
        deviation_pct=deviation_pct,
        anchor_name=anchor["name"],
        anchor_source=anchor["ref_source"],
    )


# ─────────────────────────────────────────────────────────────────────
# Stage [5] — solace chain
# ─────────────────────────────────────────────────────────────────────


@dataclass
class ChainEntry:
    """One append-only entry in the solace chain."""

    index: int
    timestamp: float
    query: str
    bound_check_hit: bool
    provider: str
    verify_status: VerifyStatus
    verify_detail: str
    deviation_pct: float | None
    anchor_name: str | None
    anchor_source: str | None
    oscillator_steps: int
    oscillator_converged: bool
    sigma_final: float
    prev_hash: str
    entry_hash: str = ""

    def compute_hash(self) -> str:
        """SHA-256 over the canonical JSON form, excluding entry_hash."""
        payload = asdict(self)
        payload.pop("entry_hash", None)
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def append_to_chain(entry: ChainEntry, path: Path = CHAIN_PATH) -> None:
    """Stage [5]: append entry to the chain. Tamper-evident, append-only.

    Each entry's prev_hash points at the previous entry's entry_hash. The
    chain is a JSONL file — one entry per line, human-readable, easy to
    audit, easy to federate.
    """
    entry.entry_hash = entry.compute_hash()
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(entry), sort_keys=True) + "\n")


def read_chain_tail_hash(path: Path = CHAIN_PATH) -> str:
    """Read the entry_hash of the last chain entry, or GENESIS_HASH if empty."""
    if not path.exists() or path.stat().st_size == 0:
        return GENESIS_HASH
    last_hash = GENESIS_HASH
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                last_hash = obj.get("entry_hash", GENESIS_HASH)
            except json.JSONDecodeError:
                continue
    return last_hash


# ─────────────────────────────────────────────────────────────────────
# The full loop
# ─────────────────────────────────────────────────────────────────────


@dataclass
class LoopResult:
    """Everything one trip through the truth loop produced."""

    query: Query
    bound: BoundCheckResult
    provider: ProviderResponse | None
    oscillator: OscillatorTrace
    verify: VerifyResult
    chain_entry: ChainEntry


def run_truth_loop(
    query: Query,
    anchors: dict[str, dict[str, Any]],
    chain_index: int,
    prev_hash: str,
) -> LoopResult:
    """One full pass through the five-stage truth loop."""
    # [1] bound-check
    bound = bound_check(query, anchors)

    # [2] provider-router (only if bound-check missed)
    if bound.hit:
        provider: ProviderResponse | None = None
    else:
        provider = provider_router_stub(query)

    # [3] truth-loop oscillator
    osc = truth_loop_oscillator(initial_sigma=0.0)

    # [4] verify
    verified = verify_against_anchor(query.numerical_claim, bound.anchor)

    # [5] solace chain
    entry = ChainEntry(
        index=chain_index,
        timestamp=time.time(),
        query=query.text,
        bound_check_hit=bound.hit,
        provider=provider.provider if provider else "bound-check-only",
        verify_status=verified.status,
        verify_detail=verified.detail,
        deviation_pct=verified.deviation_pct,
        anchor_name=verified.anchor_name,
        anchor_source=verified.anchor_source,
        oscillator_steps=osc.steps,
        oscillator_converged=osc.converged,
        sigma_final=osc.sigma_final,
        prev_hash=prev_hash,
    )
    append_to_chain(entry)

    return LoopResult(
        query=query,
        bound=bound,
        provider=provider,
        oscillator=osc,
        verify=verified,
        chain_entry=entry,
    )


# ─────────────────────────────────────────────────────────────────────
# Demo / smoke test
# ─────────────────────────────────────────────────────────────────────


# Test queries — designed to exercise every branch of the loop.
# Each one tests one of: hit+confirm, hit+correct claim, hit+wrong claim,
# hit+tension, miss (UNTESTED), and a retrieval-only call.
DEMO_QUERIES: list[Query] = [
    Query(text="What is 1/α (fine structure, second order)?"),
    Query(
        text="Is sin²θ_W (Weinberg angle) equal to 0.23077?",
        numerical_claim=3 / 13,
    ),
    Query(
        text="Is Ω_Λ (dark energy density) equal to 0.6875?",
        numerical_claim=11 / 16,
    ),
    Query(
        text="Is 1/α (fine structure, second order) equal to 138?",
        numerical_claim=138.0,
    ),
    Query(
        text="What is the orbital period of Kepler-220-d in days?",
        numerical_claim=None,
    ),
    Query(text="Tell me about N_gen (fermion generations)."),
]


def fmt_status(status: str) -> str:
    """Color-free status formatter (works in any terminal)."""
    glyphs = {
        "CONFIRMED": "[+]",
        "TENSION":   "[~]",
        "CAUTION":   "[?]",
        "INCORRECT": "[X]",
        "UNTESTED":  "[ ]",
    }
    return f"{glyphs.get(status, '[?]')} {status}"


def main() -> int:
    print("─" * 72)
    print(" solace-agent reference truth loop  —  Phase 7 day 1")
    print("─" * 72)

    print(f"\nLoading truth library from: {TRUTH_LIBRARY_PATH.name}")
    claims = load_truth_library()
    anchors = index_anchors(claims)
    print(f"Loaded {len(claims)} anchored claims, indexed under "
          f"{len(anchors)} keys.")

    # Reset chain for the demo run (production never deletes)
    if CHAIN_PATH.exists():
        CHAIN_PATH.unlink()
    print(f"Chain reset: {CHAIN_PATH.name}")

    print(f"\nRunning {len(DEMO_QUERIES)} demo queries through the loop:\n")

    prev_hash = GENESIS_HASH
    bound_hits = 0
    confirmed = 0
    untested = 0
    incorrect = 0

    for i, query in enumerate(DEMO_QUERIES, start=1):
        result = run_truth_loop(query, anchors, chain_index=i, prev_hash=prev_hash)
        prev_hash = result.chain_entry.entry_hash

        print(f"  [{i}] {query.text}")
        print(f"      bound-check : "
              f"{'HIT' if result.bound.hit else 'MISS'}  ({result.bound.reason})")
        if result.provider is not None:
            print(f"      provider    : {result.provider.provider}")
        print(f"      oscillator  : {result.oscillator.steps} steps, "
              f"sech²={1 - result.oscillator.tanh_sq:.5f}, "
              f"{'converged' if result.oscillator.converged else 'capped'}")
        print(f"      verify      : {fmt_status(result.verify.status)}  "
              f"{result.verify.detail}")
        print(f"      chain       : entry #{result.chain_entry.index} → "
              f"{result.chain_entry.entry_hash[:12]}…")
        print()

        if result.bound.hit:
            bound_hits += 1
        if result.verify.status == "CONFIRMED":
            confirmed += 1
        elif result.verify.status == "UNTESTED":
            untested += 1
        elif result.verify.status == "INCORRECT":
            incorrect += 1

    print("─" * 72)
    print(" Summary")
    print("─" * 72)
    print(f"  total queries        : {len(DEMO_QUERIES)}")
    print(f"  bound-check hits     : {bound_hits} "
          f"({bound_hits / len(DEMO_QUERIES) * 100:.0f}%)")
    print(f"  CONFIRMED            : {confirmed}")
    print(f"  INCORRECT (rejected) : {incorrect}")
    print(f"  UNTESTED (deferred)  : {untested}")
    print(f"  chain entries        : {len(DEMO_QUERIES)}")
    print(f"  chain file           : {CHAIN_PATH}")

    # Sanity check: every entry hash chains to the next entry's prev_hash
    print("\n  chain integrity check:")
    with CHAIN_PATH.open("r", encoding="utf-8") as f:
        prev = GENESIS_HASH
        ok = True
        for line in f:
            obj = json.loads(line)
            if obj["prev_hash"] != prev:
                ok = False
                break
            prev = obj["entry_hash"]
    print(f"  chain valid          : {'YES' if ok else 'NO  *** TAMPERED ***'}")

    print("\nThe loop closed. The brain answered from itself.")
    print("Zero model calls. Zero network. The 1/16 is the user.")
    print()

    # numpy is imported to make the dependency real (BRT-wide convention).
    # The reference loop's math is pure-stdlib, but we use numpy here to
    # confirm the import path works for the production version.
    _bi_floor_check = float(np.tanh(np.log(3))) ** 2
    assert abs(_bi_floor_check - 0.64) < 1e-9, "tanh²(ln 3) should be 16/25"

    return 0


if __name__ == "__main__":
    sys.exit(main())
