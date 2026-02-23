export function calculateLambdaCDM_dL(z: number, H0: number, omegaM: number, omegaL: number): number {
  const steps = 500;
  const dz = z / steps;
  let integral = 0;
  for (let i = 0; i < steps; i++) {
    const zp = (i + 0.5) * dz;
    const E = Math.sqrt(omegaM * Math.pow(1 + zp, 3) + omegaL);
    integral += 1 / E * dz;
  }
  // c / H0 is often used, but we'll just use 1 / H0 to match the paper's formula structure if c=1
  // or we can add c=300000 km/s. The paper formula (1) is: (1+z) \int dz' / H(z')
  // H(z) = H0 * E(z). So it's (1+z) / H0 * integral(1/E)
  return ((1 + z) / H0) * integral;
}

export function calculateBRT_dL(z: number, H0: number, C: number, alpha: number, beta: number): number {
  const steps = 500;
  const dz = z / steps;
  let integral = 0;
  for (let i = 0; i < steps; i++) {
    const zp = (i + 0.5) * dz;
    const deltaS = Math.tanh(alpha * zp + beta);
    // To avoid division by zero if deltaS is exactly 1
    const denom = Math.max(1 - deltaS, 1e-10);
    integral += 1 / (C * denom) * dz;
  }
  return ((1 + z) / H0) * integral;
}

export function calculatePhiHybrid(z: number, Phi: number, Ce: number, alpha: number, beta: number): number {
  const deltaS = calculateDeltaS(z, alpha, beta);
  return (Phi * Ce) / (1 + deltaS);
}

export function calculateDeltaS(z: number, alpha: number, beta: number): number {
  return Math.tanh(alpha * z + beta);
}
