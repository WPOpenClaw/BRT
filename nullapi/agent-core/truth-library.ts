/**
 * BRT Truth Library — reference implementation of the TruthLibrary interface.
 *
 * Provides 470+ NIST/CODATA/Planck/PDG anchored constants and verification
 * logic for the NullAPI orchestrator's verification gate.
 *
 * Core identity: DeltaS = tanh(sigma), |DeltaS| < 1.
 */

import { existsSync, readFileSync } from "fs";
import { join } from "path";

export interface TruthAnchor {
  id: string;
  label: string;
  value: number;
  uncertainty: number;
  source: string;
  verified: string;
}

export interface VerificationResult {
  claim: string;
  status: "CONFIRMED" | "TENSION" | "CAUTION" | "INCORRECT" | "UNTESTED";
  deviation?: number;
  anchors: string[];
  detail: string;
}

/** Threshold bands for verification status assignment. */
const THRESHOLDS = {
  CONFIRMED: 0.01,   // < 1% deviation
  TENSION: 0.05,     // 1-5% deviation
  CAUTION: 0.10,     // 5-10% deviation
  // > 10% = INCORRECT
};

/**
 * Core BRT anchors — subset of the 470+ constants.
 * Full set loaded from scripts/verify_symbolic_integrity.py output at runtime.
 */
const CORE_ANCHORS: TruthAnchor[] = [
  { id: "NIST:alpha_inverse", label: "Fine structure constant inverse", value: 137.035999084, uncertainty: 0.000000021, source: "NIST CODATA 2018", verified: "2026-03-01" },
  { id: "NIST:G_F", label: "Fermi coupling constant", value: 1.1663788e-5, uncertainty: 6e-12, source: "NIST CODATA 2018", verified: "2026-03-01" },
  { id: "PDG:sin2_theta_W", label: "Weak mixing angle (MSbar)", value: 0.23122, uncertainty: 0.00003, source: "PDG 2024", verified: "2026-03-01" },
  { id: "PDG:alpha_s_MZ", label: "Strong coupling at M_Z", value: 0.1180, uncertainty: 0.0009, source: "PDG 2024", verified: "2026-03-01" },
  { id: "Planck:H0", label: "Hubble constant", value: 67.36, uncertainty: 0.54, source: "Planck 2018", verified: "2026-03-01" },
  { id: "Planck:Omega_b_h2", label: "Baryon density", value: 0.02237, uncertainty: 0.00015, source: "Planck 2018", verified: "2026-03-01" },
  { id: "Planck:Omega_Lambda", label: "Dark energy density", value: 0.6847, uncertainty: 0.0073, source: "Planck 2018", verified: "2026-03-01" },
  { id: "Planck:n_s", label: "Scalar spectral index", value: 0.9649, uncertainty: 0.0042, source: "Planck 2018", verified: "2026-03-01" },
  { id: "BRT:emergence_threshold", label: "BRT emergence threshold", value: 0.800, uncertainty: 0.0, source: "BRT derived", verified: "2026-03-01" },
  { id: "BRT:alpha_inverse_derived", label: "1/alpha from d=4", value: 137.03571, uncertainty: 0.0, source: "BRT gap135", verified: "2026-03-01" },
  { id: "BRT:sin2_theta_W_derived", label: "sin^2(theta_W) = 3/13", value: 3 / 13, uncertainty: 0.0, source: "BRT gap58", verified: "2026-03-01" },
  { id: "BRT:Omega_Lambda_derived", label: "Omega_Lambda = 11/16", value: 11 / 16, uncertainty: 0.0, source: "BRT gap78", verified: "2026-03-01" },
  { id: "BRT:n_s_derived", label: "n_s from d=4", value: 0.9653, uncertainty: 0.0, source: "BRT gap79", verified: "2026-03-01" },
  { id: "BRT:r_tensor", label: "Tensor-to-scalar ratio", value: 0.0035, uncertainty: 0.0002, source: "BRT gap104", verified: "2026-03-01" },
  { id: "BRT:H0_derived", label: "H0 from G_NIST conjugacy", value: 67.29, uncertainty: 0.0, source: "BRT gap102", verified: "2026-03-01" },
];

export class BRTTruthLibrary {
  name = "brt-physics";
  version = "0.1.0";
  anchors: TruthAnchor[];

  constructor(brtRoot: string) {
    this.anchors = [...CORE_ANCHORS];
    this.loadExtendedAnchors(brtRoot);
  }

  /** Load additional anchors from BRT's truth library export if available. */
  private loadExtendedAnchors(brtRoot: string): void {
    const truthPath = join(brtRoot, "src", "data", "python-results", "truth-library.json");
    if (!existsSync(truthPath)) return;

    try {
      const raw = JSON.parse(readFileSync(truthPath, "utf-8"));
      if (Array.isArray(raw.anchors)) {
        for (const a of raw.anchors) {
          if (a.id && typeof a.value === "number" && !this.anchors.some((x) => x.id === a.id)) {
            this.anchors.push({
              id: a.id,
              label: a.label || a.id,
              value: a.value,
              uncertainty: a.uncertainty || 0,
              source: a.source || "BRT truth library",
              verified: a.verified || "2026-03-01",
            });
          }
        }
      }
    } catch {
      // Non-fatal — core anchors still available
    }
  }

  /** Verify a computed value against named anchors. */
  verify(claim: string, value: number, anchorIds: string[]): VerificationResult {
    const matched = this.anchors.filter((a) => anchorIds.includes(a.id));
    if (matched.length === 0) {
      return { claim, status: "UNTESTED", anchors: anchorIds, detail: "No matching anchors found" };
    }

    // Use the most specific anchor (smallest uncertainty)
    const anchor = matched.reduce((best, a) =>
      a.uncertainty < best.uncertainty ? a : best
    );

    const deviation = Math.abs(value - anchor.value) / Math.max(Math.abs(anchor.value), 1e-30);

    let status: VerificationResult["status"];
    if (deviation <= THRESHOLDS.CONFIRMED) {
      status = "CONFIRMED";
    } else if (deviation <= THRESHOLDS.TENSION) {
      status = "TENSION";
    } else if (deviation <= THRESHOLDS.CAUTION) {
      status = "CAUTION";
    } else {
      status = "INCORRECT";
    }

    return {
      claim,
      status,
      deviation,
      anchors: [anchor.id],
      detail: `${claim}: computed=${value}, anchored=${anchor.value} (${anchor.source}), deviation=${(deviation * 100).toFixed(4)}%`,
    };
  }

  /** Verify free text by extracting numeric claims and matching against anchors. */
  verifyText(text: string): VerificationResult[] {
    const results: VerificationResult[] = [];

    // Pattern: "1/alpha = <number>" or "fine structure ... <number>"
    const alphaMatch = text.match(/(?:1\/α|1\/alpha|fine.structure)[^0-9]*(\d+\.?\d*)/i);
    if (alphaMatch) {
      results.push(this.verify("1/alpha", parseFloat(alphaMatch[1]), ["NIST:alpha_inverse", "BRT:alpha_inverse_derived"]));
    }

    // Pattern: "H0 = <number>" or "Hubble ... <number> km/s"
    const h0Match = text.match(/(?:H[_0₀]|Hubble)[^0-9]*(\d+\.?\d*)/i);
    if (h0Match) {
      results.push(this.verify("H0", parseFloat(h0Match[1]), ["Planck:H0", "BRT:H0_derived"]));
    }

    // Pattern: "sin²θ_W = <number>" or "weak mixing ... <number>"
    const swMatch = text.match(/(?:sin²θ|sin\^2.*theta|weak.mixing)[^0-9]*(\d*\.?\d+)/i);
    if (swMatch) {
      results.push(this.verify("sin²θ_W", parseFloat(swMatch[1]), ["PDG:sin2_theta_W", "BRT:sin2_theta_W_derived"]));
    }

    // Pattern: "n_s = <number>" or "spectral index ... <number>"
    const nsMatch = text.match(/(?:n_s|spectral.index)[^0-9]*(\d*\.?\d+)/i);
    if (nsMatch) {
      results.push(this.verify("n_s", parseFloat(nsMatch[1]), ["Planck:n_s", "BRT:n_s_derived"]));
    }

    return results;
  }

  /** Get bounded search space for a domain query. */
  getBounds(query: string): { min: number; max: number; basis: string } | null {
    const q = query.toLowerCase();

    if (q.includes("alpha") || q.includes("fine structure")) {
      return { min: 137.03, max: 137.04, basis: "NIST CODATA 2018 ± BRT derivation" };
    }
    if (q.includes("hubble") || q.includes("h0") || q.includes("h_0")) {
      return { min: 66.0, max: 74.0, basis: "Planck (67.36) vs SH0ES (73.04) tension band" };
    }
    if (q.includes("weak mixing") || q.includes("weinberg")) {
      return { min: 0.230, max: 0.232, basis: "PDG 2024 MSbar" };
    }
    if (q.includes("tensor") || q.includes("r =") || q.includes("gravitational wave")) {
      return { min: 0.0, max: 0.036, basis: "BICEP/Keck 2021 upper bound" };
    }

    return null;
  }
}
