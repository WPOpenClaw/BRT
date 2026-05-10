/**
 * BRT Calculation Engine — Numerical Regression Tests
 *
 * Reference values computed with Python (numpy 2.4 + scipy 1.17)
 * using scipy.integrate.quad for integrals. See AUDIT.md for methodology.
 *
 * These tests ensure the JS calculation engine matches the Python
 * reference implementation to within stated tolerances.
 */
import { describe, it, expect } from 'vitest';
import {
  calculateDeltaS,
  calculateLambdaCDM_dL,
  calculateBRT_dL,
  calculatePhiHybrid,
  calculateCeAccumulation,
  calculateCoherenceSectorMass,
  calculateTimeCompression,
  calculateTrust,
  calculateLQGAreaOperator,
  calculateCollectiveResonance,
  calculateWilsonLoopCadence,
  calculateCurvatureReplacement,
  calculateDeltaS_LQG,
  calculateGalaxyRotation,
  coldSpotAmplitude,
  dCarrierFactor,
  coldSpotMicroKelvin,
  nQuadConvergenceAnchors,
  d2CarrierTripletStats,
  calculateNSRadius,
} from '../calculations';

// Default cosmological parameters (Planck 2018, Aghanim et al. 2020)
const H0 = 67.36;
const omegaM = 0.3153;
const omegaL = 0.6847;
const alpha = 0.03;
const beta = 0.5;

// Helper for floating point comparison
function expectClose(actual: number, expected: number, tolerance: number, label?: string) {
  const diff = Math.abs(actual - expected);
  const msg = label ? `${label}: ` : '';
  expect(diff, `${msg}expected ${expected}, got ${actual}, diff ${diff}`).toBeLessThan(tolerance);
}

describe('calculateDeltaS — Padé[1,1] bounded drift', () => {
  // ΔS(z) = α·z / (1 + β·z), exact algebra — should match to machine precision
  const cases = [
    { z: 0.5,  expected: 0.012000000000000 },
    { z: 1.0,  expected: 0.020000000000000 },
    { z: 2.0,  expected: 0.030000000000000 },
    { z: 5.0,  expected: 0.042857142857143 },
    { z: 10.0, expected: 0.050000000000000 },
    { z: 12.0, expected: 0.051428571428571 },
    { z: 16.0, expected: 0.053333333333333 },
  ];

  for (const { z, expected } of cases) {
    it(`z=${z}`, () => {
      expectClose(calculateDeltaS(z, alpha, beta), expected, 1e-12, `ΔS(z=${z})`);
    });
  }

  it('z=0 gives ΔS=0', () => {
    expect(calculateDeltaS(0, alpha, beta)).toBe(0);
  });

  it('saturation: ΔS → α/β as z → ∞', () => {
    const ds = calculateDeltaS(1e6, alpha, beta);
    expectClose(ds, alpha / beta, 1e-6, 'saturation limit');
  });
});

describe('calculateLambdaCDM_dL — Standard luminosity distance', () => {
  // Reference: scipy.integrate.quad
  // JS uses 1000-step midpoint rule; expected accuracy < 0.001% vs quad
  const cases = [
    { z: 0.5,  expected: 2.9285188469 },
    { z: 1.0,  expected: 6.8053850748 },
    { z: 2.0,  expected: 15.9417288560 },
    { z: 5.0,  expected: 47.6892798448 },
    { z: 10.0, expected: 105.9975998387 },
    { z: 12.0, expected: 130.2457705959 },
    { z: 16.0, expected: 179.7001796583 },
  ];

  for (const { z, expected } of cases) {
    it(`z=${z}`, () => {
      const actual = calculateLambdaCDM_dL(z, H0, omegaM, omegaL);
      // Midpoint rule with 1000 steps: error < 0.001% for z ≤ 16
      const relErr = Math.abs(actual - expected) / expected;
      expect(relErr, `ΛCDM dL(z=${z}): relErr=${relErr}`).toBeLessThan(3e-6);
    });
  }
});

describe('calculateBRT_dL — LQG holonomy-corrected luminosity distance', () => {
  // Reference: scipy.integrate.quad with sech²σ = 1 - ΔS² correction
  const cases = [
    { z: 0.5,  expected: 2.9285920241 },
    { z: 1.0,  expected: 6.8058636308 },
    { z: 2.0,  expected: 15.9442689336 },
    { z: 5.0,  expected: 47.7050359373 },
    { z: 10.0, expected: 106.0466584761 },
    { z: 12.0, expected: 130.3101623617 },
    { z: 16.0, expected: 179.7972866967 },
  ];

  for (const { z, expected } of cases) {
    it(`z=${z}`, () => {
      const actual = calculateBRT_dL(z, alpha, beta, H0, omegaM, omegaL);
      const relErr = Math.abs(actual - expected) / expected;
      expect(relErr, `BRT dL(z=${z}): relErr=${relErr}`).toBeLessThan(3e-6);
    });
  }

  it('BRT dL > ΛCDM dL for z > 0 (positive ΔS enhances distance)', () => {
    for (const z of [1, 5, 10, 16]) {
      const brt = calculateBRT_dL(z, alpha, beta, H0, omegaM, omegaL);
      const lcdm = calculateLambdaCDM_dL(z, H0, omegaM, omegaL);
      expect(brt).toBeGreaterThan(lcdm);
    }
  });

  it('BRT deviation from ΛCDM increases with z', () => {
    const deviations = [1, 5, 10, 16].map(z => {
      const brt = calculateBRT_dL(z, alpha, beta, H0, omegaM, omegaL);
      const lcdm = calculateLambdaCDM_dL(z, H0, omegaM, omegaL);
      return (brt - lcdm) / lcdm;
    });
    for (let i = 1; i < deviations.length; i++) {
      expect(deviations[i]).toBeGreaterThan(deviations[i - 1]);
    }
  });
});

describe('calculateCoherenceSectorMass', () => {
  // m_κ² = 1 + 1.25·ΔS/(1-ΔS)
  const cases = [
    { ds: 0.00, expected: 1.0000000000 },
    { ds: 0.01, expected: 1.0126262626 },
    { ds: 0.10, expected: 1.1388888889 },
    { ds: 0.50, expected: 2.2500000000 },
    { ds: 0.90, expected: 12.2500000000 },
    { ds: 0.99, expected: 124.7500000000 },
  ];

  for (const { ds, expected } of cases) {
    it(`ΔS=${ds}`, () => {
      expectClose(calculateCoherenceSectorMass(ds), expected, 1e-6);
    });
  }

  it('diverges as ΔS → 1⁻', () => {
    expect(calculateCoherenceSectorMass(0.999)).toBeGreaterThan(1000);
  });
});

describe('calculateTimeCompression', () => {
  // T^c = 1/(1-ΔS)
  const cases = [
    { ds: 0.00, expected: 1.0 },
    { ds: 0.01, expected: 1.0101010101 },
    { ds: 0.10, expected: 1.1111111111 },
    { ds: 0.50, expected: 2.0 },
    { ds: 0.90, expected: 10.0 },
    { ds: 0.99, expected: 100.0 },
  ];

  for (const { ds, expected } of cases) {
    it(`ΔS=${ds}`, () => {
      expectClose(calculateTimeCompression(ds), expected, 1e-6);
    });
  }
});

describe('calculateTrust', () => {
  // Trust = exp(-ΔS)
  const cases = [
    { ds: 0.00, expected: 1.0000000000 },
    { ds: 0.01, expected: 0.9900498337 },
    { ds: 0.10, expected: 0.9048374180 },
    { ds: 0.50, expected: 0.6065306597 },
    { ds: 0.90, expected: 0.4065696597 },
    { ds: 0.99, expected: 0.3715766910 },
  ];

  for (const { ds, expected } of cases) {
    it(`ΔS=${ds}`, () => {
      expectClose(calculateTrust(ds), expected, 1e-8);
    });
  }
});

describe('calculatePhiHybrid', () => {
  // Φ_hybrid = Φ·Ce/(1+ΔS)
  const cases = [
    { ds: 0.00, expected: 0.0800000000 },
    { ds: 0.01, expected: 0.0792079208 },
    { ds: 0.10, expected: 0.0727272727 },
    { ds: 0.50, expected: 0.0533333333 },
    { ds: 0.90, expected: 0.0421052632 },
    { ds: 0.99, expected: 0.0402010050 },
  ];

  for (const { ds, expected } of cases) {
    it(`ΔS=${ds}`, () => {
      expectClose(calculatePhiHybrid(0.1, 0.8, ds), expected, 1e-8);
    });
  }
});

describe('calculateCeAccumulation', () => {
  it('single value: exp(-2·ΔS)', () => {
    const result = calculateCeAccumulation([0.1]);
    expectClose(result[0], Math.exp(-0.2), 1e-12);
  });

  it('cumulative sum of exp(-2·ΔS)', () => {
    const dsValues = [0.01, 0.02, 0.03];
    const result = calculateCeAccumulation(dsValues);
    let cumSum = 0;
    for (let i = 0; i < dsValues.length; i++) {
      cumSum += Math.exp(-2 * dsValues[i]);
      expectClose(result[i], cumSum, 1e-12, `index ${i}`);
    }
  });

  it('matches cosmologyData Phi_hybrid values', () => {
    // Verify the first few cosmologyData entries
    const zVals = [0.50, 1.00, 2.00];
    const expectedPhiH = [0.0965, 0.1899, 0.2795];
    const Phi = 0.1;

    const dsVals = zVals.map(z => calculateDeltaS(z, alpha, beta));
    const ceVals = calculateCeAccumulation(dsVals);

    for (let i = 0; i < zVals.length; i++) {
      const phiH = calculatePhiHybrid(Phi, ceVals[i], dsVals[i]);
      expectClose(phiH, expectedPhiH[i], 0.001, `z=${zVals[i]}`);
    }
  });
});

describe('calculateGalaxyRotation', () => {
  // V_BRT = V_bar × (1 + k × (1 − exp(-ΔS)))
  // GR recovery: ΔS→0 gives V_bar; max boost: ΔS→∞ gives V_bar×(1+k)
  const cases = [
    { v_bar: 195, k: 0.65, ds: 0.01, expected: 196.2611835723 },
    { v_bar: 195, k: 0.65, ds: 0.05, expected: 201.1816704445 },
    { v_bar: 195, k: 0.65, ds: 0.15, expected: 212.6552639881 },
    { v_bar: 195, k: 0.65, ds: 0.30, expected: 227.8512905286 },
    { v_bar: 195, k: 0.65, ds: 0.50, expected: 244.8722388814 },
  ];

  for (const { v_bar, k, ds, expected } of cases) {
    it(`ΔS=${ds}`, () => {
      expectClose(calculateGalaxyRotation(v_bar, k, ds), expected, 1e-6);
    });
  }
});

describe('calculateNSRadius', () => {
  // R_BRT = R_std × (1 + P / (1 + ΔS × 1000))
  const cases = [
    { r_std: 11.5, P: 1.0, ds: 0.001, expected: 17.2500000000 },
    { r_std: 11.5, P: 1.0, ds: 0.005, expected: 13.4166666667 },
    { r_std: 11.5, P: 1.0, ds: 0.010, expected: 12.5454545455 },
  ];

  for (const { r_std, P, ds, expected } of cases) {
    it(`ΔS=${ds}`, () => {
      expectClose(calculateNSRadius(r_std, P, ds), expected, 1e-6);
    });
  }
});

describe('calculateLQGAreaOperator', () => {
  // A = 8π·γ·ℓ_P²·√(j(j+1)), γ=0.2375, ℓ_P²=1 (Planck units)
  const cases = [
    { j: 0.5, expected: 5.1693281881 },
    { j: 1.0, expected: 8.4414775825 },
    { j: 1.5, expected: 11.5589692265 },
    { j: 2.0, expected: 14.6210680638 },
    { j: 5.0, expected: 32.6937020944 },
  ];

  for (const { j, expected } of cases) {
    it(`j=${j}`, () => {
      expectClose(calculateLQGAreaOperator(j), expected, 1e-6);
    });
  }
});

describe('calculateCollectiveResonance', () => {
  it('single spin j=1: √(1·2) = √2', () => {
    expectClose(calculateCollectiveResonance([1]), Math.sqrt(2), 1e-12);
  });

  it('multiple spins: √(Σ j_i(j_i+1))', () => {
    // [0.5, 1.0, 1.5] → 0.5*1.5 + 1*2 + 1.5*2.5 = 0.75 + 2 + 3.75 = 6.5
    expectClose(calculateCollectiveResonance([0.5, 1.0, 1.5]), Math.sqrt(6.5), 1e-12);
  });
});

describe('calculateWilsonLoopCadence', () => {
  it('all zero phases: C = 1', () => {
    expect(calculateWilsonLoopCadence([0, 0, 0])).toBe(1);
  });

  it('product of cos(θ)', () => {
    const phases = [0.1, 0.2, 0.3];
    const expected = Math.abs(Math.cos(0.1) * Math.cos(0.2) * Math.cos(0.3));
    expectClose(calculateWilsonLoopCadence(phases), expected, 1e-12);
  });
});

describe('calculateCurvatureReplacement', () => {
  // F → sin(μK)/μ
  const cases = [
    { mu: 0.1, K: 1.0, expected: 0.9983341665 },
    { mu: 0.5, K: 2.0, expected: 1.6829419696 },
    { mu: 1.0, K: 3.14159, expected: 0.0000026536 },
  ];

  for (const { mu, K, expected } of cases) {
    it(`mu=${mu}, K=${K}`, () => {
      expectClose(calculateCurvatureReplacement(mu, K), expected, 1e-6);
    });
  }

  it('approaches K as μ → 0', () => {
    // The function returns K when |μ| < 1e-15
    expect(calculateCurvatureReplacement(0, 5.0)).toBe(5.0);
    expect(calculateCurvatureReplacement(1e-16, 100.0)).toBe(100.0);
  });
});

describe('calculateDeltaS_LQG', () => {
  // ΔS = √(ρ/ρ_c), ρ_c = 2.11e96
  it('cosmological density: ΔS ≈ 10⁻⁶¹', () => {
    const ds = calculateDeltaS_LQG(1e-26);
    expect(ds).toBeLessThan(1e-60);
    expect(ds).toBeGreaterThan(0);
  });

  it('at critical density: ΔS = 1', () => {
    expect(calculateDeltaS_LQG(2.11e96)).toBe(1);
  });

  it('above critical density: clamped to 1', () => {
    expect(calculateDeltaS_LQG(1e100)).toBe(1);
  });

  it('zero density: ΔS = 0', () => {
    expect(calculateDeltaS_LQG(0)).toBe(0);
  });
});

describe('cosmologyData consistency — full pipeline verification', () => {
  // Verify that cosmologyData entries can be reproduced from calculations.ts
  const cosmologyData = [
    { z: 0.50, deltaS: 0.012000, dL_BRT: 2.93, dL_LCDM: 2.93, mass_correction: 0.988000 },
    { z: 1.00, deltaS: 0.020000, dL_BRT: 6.81, dL_LCDM: 6.81, mass_correction: 0.980000 },
    { z: 5.00, deltaS: 0.042857, dL_BRT: 47.71, dL_LCDM: 47.69, mass_correction: 0.957143 },
    { z: 12.00, deltaS: 0.051429, dL_BRT: 130.31, dL_LCDM: 130.25, mass_correction: 0.948571 },
    { z: 16.00, deltaS: 0.053333, dL_BRT: 179.80, dL_LCDM: 179.70, mass_correction: 0.946667 },
  ];

  for (const row of cosmologyData) {
    it(`z=${row.z}: ΔS matches`, () => {
      expectClose(calculateDeltaS(row.z, alpha, beta), row.deltaS, 1e-5);
    });

    it(`z=${row.z}: dL_LCDM matches (2dp)`, () => {
      const computed = calculateLambdaCDM_dL(row.z, H0, omegaM, omegaL);
      expectClose(computed, row.dL_LCDM, 0.01);
    });

    it(`z=${row.z}: dL_BRT matches (2dp)`, () => {
      const computed = calculateBRT_dL(row.z, alpha, beta, H0, omegaM, omegaL);
      expectClose(computed, row.dL_BRT, 0.01);
    });

    it(`z=${row.z}: mass_correction = 1 - ΔS`, () => {
      const ds = calculateDeltaS(row.z, alpha, beta);
      expectClose(1 - ds, row.mass_correction, 1e-5);
    });
  }
});

describe('Edge cases and physical constraints', () => {
  it('ΔS is always < 1 for any finite z', () => {
    for (const z of [1, 10, 100, 1000, 1e6]) {
      expect(calculateDeltaS(z, alpha, beta)).toBeLessThan(1);
    }
  });

  it('ΔS is non-negative for z ≥ 0', () => {
    for (const z of [0, 0.1, 1, 10]) {
      expect(calculateDeltaS(z, alpha, beta)).toBeGreaterThanOrEqual(0);
    }
  });

  it('Trust is in (0, 1] for ΔS ≥ 0', () => {
    for (const ds of [0, 0.01, 0.1, 0.5, 0.99]) {
      const t = calculateTrust(ds);
      expect(t).toBeGreaterThan(0);
      expect(t).toBeLessThanOrEqual(1);
    }
  });

  it('Time compression ≥ 1 for ΔS ∈ [0,1)', () => {
    for (const ds of [0, 0.01, 0.1, 0.5, 0.99]) {
      expect(calculateTimeCompression(ds)).toBeGreaterThanOrEqual(1);
    }
  });

  it('Coherence sector mass ≥ 1 for ΔS ≥ 0', () => {
    for (const ds of [0, 0.01, 0.1, 0.5]) {
      expect(calculateCoherenceSectorMass(ds)).toBeGreaterThanOrEqual(1);
    }
  });
});

// === May 2026 anchored derivations ===

describe('coldSpotAmplitude (gap243)', () => {
  it('(4/3)^(5/2) = 32√3/27 ≈ 2.053', () => {
    const v = coldSpotAmplitude();
    expect(v).toBeCloseTo(32 * Math.sqrt(3) / 27, 12);
    expect(v).toBeGreaterThan(2.0);
    expect(v).toBeLessThan(2.1);
  });
});

describe('dCarrierFactor (gap237)', () => {
  it('(2^4 − 1)/2 = 7.5 at d=4, dCarrier=2', () => {
    expect(dCarrierFactor(4, 2)).toBe(7.5);
  });
  it('matches the d-tower [2,4,7,11] structurally', () => {
    expect(dCarrierFactor(2, 2)).toBe(1.5);
    expect(dCarrierFactor(7, 2)).toBe(63.5);
    expect(dCarrierFactor(11, 2)).toBe(1023.5);
  });
});

describe('coldSpotMicroKelvin (gap237 + gap243 chain)', () => {
  it('reproduces ~ -150 μK Cold Spot match within order of magnitude', () => {
    // baseline -9.74 μK × 7.5 × 2.053 ≈ -150 μK
    const result = coldSpotMicroKelvin(-9.74);
    expect(result).toBeLessThan(-140);
    expect(result).toBeGreaterThan(-160);
  });
});

describe('nQuadConvergenceAnchors (THE_BIOLOGICAL_CASCADE §2.2)', () => {
  it('returns the four anchors at Z = d_obs', () => {
    const anchors = nQuadConvergenceAnchors();
    expect(anchors).toHaveLength(4);
    expect(anchors[0].status).toBe('DERIVED');
    expect(anchors.map((a) => a.domain)).toEqual([
      'Framework math',
      'Atmospheric',
      'Biological',
      'Cosmological',
    ]);
  });
});

describe('d2CarrierTripletStats (gap245)', () => {
  it('reports 12/12 PASS, FALSIF=0, 416 hits across 305 scripts', () => {
    const s = d2CarrierTripletStats();
    expect(s.strictInstances).toBe(11);
    expect(s.counterExamplesExcluded).toBe(4);
    expect(s.hits).toBe(416);
    expect(s.scripts).toBe(305);
    expect(s.falsifications).toBe(0);
    expect(s.status).toBe('DERIVED');
  });
});
