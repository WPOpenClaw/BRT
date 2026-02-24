// Updated BRT Calculation Engine
// ΔS(z) = α * z / (1 + β * z) with defaults α=0.025, β=0.4

export function calculateDeltaS(z: number, alpha: number, beta: number): number {
  return (alpha * z) / (1 + beta * z);
}

export function calculateLambdaCDM_dL(z: number, H0: number, omegaM: number, omegaL: number): number {
  const steps = 500;
  const dz = z / steps;
  let integral = 0;
  for (let i = 0; i < steps; i++) {
    const zp = (i + 0.5) * dz;
    const E = Math.sqrt(omegaM * Math.pow(1 + zp, 3) + omegaL);
    integral += (1 / E) * dz;
  }
  return ((1 + z) / H0) * integral;
}

// d_L BRT = d_L_ΛCDM / (1 - ΔS)
export function calculateBRT_dL(dL_LCDM: number, deltaS: number): number {
  const denom = Math.max(1 - deltaS, 1e-10);
  return dL_LCDM / denom;
}

// Φ_hybrid = Φ * C_e / (1 + ΔS)
export function calculatePhiHybrid(Phi: number, Ce: number, deltaS: number): number {
  return (Phi * Ce) / (1 + deltaS);
}

// C_e accumulation = cumulative sum of exp(-2*ΔS)
export function calculateCeAccumulation(deltaSValues: number[]): number[] {
  let cumSum = 0;
  return deltaSValues.map((ds) => {
    cumSum += Math.exp(-2 * ds);
    return cumSum;
  });
}
