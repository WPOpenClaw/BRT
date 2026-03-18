/**
 * TruthLibrary — NullAPI Plugin SDK interface for domain-specific verification.
 *
 * Any domain plugin can implement TruthLibrary to provide bounded verification
 * of LLM outputs against known constants and computed results.
 *
 * The BRT plugin is the reference implementation (470+ NIST/CODATA/Planck anchors).
 */

/** A single anchored physical/mathematical constant from a trusted source. */
export interface TruthAnchor {
  /** Unique identifier (e.g., "NIST:alpha_inverse", "PDG:m_top") */
  id: string;
  /** Human-readable label */
  label: string;
  /** Anchored value */
  value: number;
  /** Absolute uncertainty (1σ) */
  uncertainty: number;
  /** Source institution (NIST, CODATA, Planck, PDG, AME, etc.) */
  source: string;
  /** Last verified date (ISO 8601) */
  verified: string;
}

/** Result of verifying a computed value against truth anchors. */
export interface VerificationResult {
  /** The claim being verified */
  claim: string;
  /** Verification status */
  status: "CONFIRMED" | "TENSION" | "CAUTION" | "INCORRECT" | "UNTESTED";
  /** Computed vs anchored deviation (dimensionless ratio) */
  deviation?: number;
  /** Which anchor IDs were used */
  anchors: string[];
  /** Human-readable explanation */
  detail: string;
}

/**
 * Domain-specific truth library.
 *
 * Plugins implement this interface to provide:
 * - Anchored constants for their domain
 * - Verification of computed values against those anchors
 * - Bounded search spaces for LLM output validation
 * - Text verification for natural language claims
 */
export interface TruthLibrary {
  /** Plugin/domain name (e.g., "brt-physics", "drug-discovery") */
  name: string;
  /** Version string */
  version: string;
  /** All anchored constants in this domain */
  anchors: TruthAnchor[];

  /** Verify a computed numeric result against named anchors. */
  verify(claim: string, value: number, anchorIds: string[]): VerificationResult;

  /** Verify free-text LLM output against known facts. Returns one result per claim found. */
  verifyText(text: string): VerificationResult[];

  /**
   * Get bounded search space for a query.
   * Returns min/max/basis if the domain can bound the answer, null otherwise.
   */
  getBounds(query: string): { min: number; max: number; basis: string } | null;
}
