import { createContext, useContext, useState, useCallback, type ReactNode } from 'react';

// Parameter definition for sidebar rendering
export interface ParamDef {
  key: string;
  label: string;
  min: number;
  max: number;
  step: number;
  default: number;
  description?: string;
  format?: (v: number) => string;
  constrainedRange?: { min: number; max: number; label: string };
}

// Global parameters (affect multiple tabs)
//
// Provenance discipline:
//   - H0 / omegaM / omegaL: Planck 2018 PR3 best-fit values; experimental anchors,
//     not BRT outputs. The framework's H0 = 67.29 km/s/Mpc DERIVATION is in gap102
//     (0.1\u03C3 from Planck) \u2014 that's a separate output, not the slider default here.
//   - alpha (0.03) / beta (0.5): PHENOMENOLOGICAL MCMC posterior medians from the
//     Pantheon+ + DESI BAO MCMC pipeline (constrained range = 68% CI). These are
//     fits at the bounded-drift computation layer (DeltaS = alpha*z/(1+beta*z)),
//     NOT first-principles BRT outputs. The structural derivations
//     (1/alpha = 137 + 9/250 from gap172, alpha_s = 0.1179 from gap173, etc.) are
//     separate quantities \u2014 see ToeAssessmentTab + DerivationsTab for the math
//     layer. The drift-MCMC fits are tagged here as constrained ranges so users
//     understand they're at a different epistemic layer than the gap-script
//     derivations.
export const globalParamDefs: ParamDef[] = [
  { key: 'H0', label: 'H\u2080', min: 50, max: 100, step: 0.01, default: 67.36, description: 'Hubble constant (km/s/Mpc) \u2014 Planck 2018 (Aghanim et al. 2020). BRT derivation: gap102 67.29 km/s/Mpc, 0.1\u03C3' },
  { key: 'omegaM', label: '\u03A9_m', min: 0, max: 1, step: 0.01, default: 0.3153, description: 'Matter density parameter \u2014 Planck 2018' },
  { key: 'omegaL', label: '\u03A9_\u039B', min: 0, max: 1, step: 0.01, default: 0.6847, description: 'Dark energy density parameter \u2014 Planck 2018. BRT derivation: gap78 11/16 = 0.6875, 0.41%' },
  { key: 'alpha', label: '\u03B1 (drift)', min: 0.001, max: 0.5, step: 0.001, default: 0.03, description: 'Drift scale \u2014 phenomenological MCMC fit (Pantheon+ + DESI BAO posterior median). 68% CI [0.029, 0.085]. NOT a gap-script derivation; bounded-drift-layer parameter only.', format: (v) => v.toFixed(3), constrainedRange: { min: 0.029, max: 0.085, label: 'MCMC 68% CI' } },
  { key: 'beta', label: '\u03B2 (drift)', min: 0.01, max: 5, step: 0.01, default: 0.5, description: 'Drift saturation \u2014 phenomenological MCMC fit. \u03B1/\u03B2 sets max \u0394S. 68% CI [0.49, 1.63]. NOT a gap-script derivation; bounded-drift-layer parameter only.', format: (v) => v.toFixed(2), constrainedRange: { min: 0.49, max: 1.63, label: 'MCMC 68% CI' } },
];

// Per-tab parameter definitions
export const tabParamDefs: Record<string, ParamDef[]> = {
  cosmology: [
    { key: 'Phi', label: '\u03A6', min: 0.01, max: 1, step: 0.01, default: 0.1, description: 'Hybrid potential amplitude', format: (v) => v.toFixed(2) },
  ],
  galaxies: [
    { key: 'galDeltaS', label: 'Galactic \u0394S', min: 0.01, max: 0.5, step: 0.01, default: 0.15, description: 'Phenomenological galactic drift (not from cosmological formula)', format: (v) => v.toFixed(3) },
    { key: 'couplingK', label: 'Coupling k (R\u00B7C)', min: 0.1, max: 2.0, step: 0.05, default: 0.65, description: 'Free coupling parameter (not derived from LQG)', format: (v) => v.toFixed(2) },
  ],
  clusters: [
    { key: 'gasDisruption', label: 'Gas \u0394S (shocked)', min: 0.1, max: 0.95, step: 0.01, default: 0.65, description: 'Phenomenological gas disruption level', format: (v) => v.toFixed(2) },
    { key: 'galaxyRetention', label: 'Galaxy \u0394S (retained)', min: 0.01, max: 0.5, step: 0.01, default: 0.10, description: 'Phenomenological galaxy retention level', format: (v) => v.toFixed(2) },
  ],
  compact: [
    { key: 'deltaSCore', label: 'Core \u0394S', min: 0.0001, max: 0.01, step: 0.0001, default: 0.001, description: '\u0394S \u2192 0 in neutron star core', format: (v) => v.toFixed(4) },
    { key: 'pressureFactor', label: 'BRT Pressure Factor', min: 0.1, max: 3.0, step: 0.1, default: 1.0, description: 'Free pressure factor P (not derived from LQG)', format: (v) => v.toFixed(2) },
  ],
  quantum: [
    { key: 'quantumDeltaS', label: 'log\u2081\u2080(\u0394S)', min: -10, max: -5, step: 0.1, default: -6, description: 'Quantum-scale drift (gap12: \u0394S \u2264 10\u207B\u2076 at atomic scales)', format: (v) => v.toFixed(1) },
  ],
  collapse: [
    { key: 'maxDensity', label: 'Max Density (\u03C1/\u03C1_P)', min: 0.1, max: 2.0, step: 0.05, default: 1.0, description: 'Peak collapse density', format: (v) => v.toFixed(2) },
    { key: 'boundingFactor', label: '\u0394S Saturation', min: 0.9, max: 0.999, step: 0.001, default: 0.995, description: '\u0394S < 1 always (bounded)', format: (v) => v.toFixed(3) },
  ],
  blackhole: [
    { key: 'coreDensity', label: 'Core Density', min: 0.1, max: 2.0, step: 0.05, default: 0.8, description: 'BH core density parameter', format: (v) => v.toFixed(2) },
    { key: 'deltaSaturation', label: '\u0394S Saturation', min: 0.9, max: 0.999, step: 0.001, default: 0.995, description: 'Maximum drift bound', format: (v) => v.toFixed(3) },
  ],
  biosandbox: [
    { key: 'energyGradient', label: 'Energy Gradient', min: 0.1, max: 5.0, step: 0.1, default: 1.0, description: 'External energy input', format: (v) => v.toFixed(1) },
    { key: 'mutationRate', label: 'Mutation Rate', min: 0.001, max: 0.1, step: 0.001, default: 0.002, description: 'Mutation-driven drift', format: (v) => v.toFixed(3) },
  ],
  quantumsim: [
    { key: 'driftRate', label: 'Drift Rate', min: 0.01, max: 0.5, step: 0.01, default: 0.05, description: 'Decoherence drift rate', format: (v) => v.toFixed(2) },
    { key: 'initialN', label: 'Initial N', min: 1, max: 20, step: 1, default: 5, description: 'Initial quantum number', format: (v) => v.toFixed(0) },
  ],
  cambrian: [
    { key: 'cambrianRC', label: 'R\u00B7C Coupling', min: 0.1, max: 2.0, step: 0.05, default: 0.8, description: 'Replicator-coherence coupling strength', format: (v) => v.toFixed(2) },
    { key: 'cambrianDrift', label: 'Drift Rate', min: 0.001, max: 0.1, step: 0.001, default: 0.003, description: 'Mutation-driven entropy drift', format: (v) => v.toFixed(3) },
    { key: 'cambrianCoupling', label: 'Neighbor Coupling', min: 0.0, max: 1.0, step: 0.05, default: 0.3, description: 'Lattice neighbor influence strength', format: (v) => v.toFixed(2) },
  ],
  baryogenesis: [
    { key: 'coherenceScale', label: 'Coherence Scale', min: 0.1, max: 5.0, step: 0.1, default: 1.0, description: 'Coherence amplification factor', format: (v) => v.toFixed(1) },
    { key: 'cpViolation', label: 'CP Violation', min: 0.001, max: 1.0, step: 0.001, default: 0.1, description: 'CP violation strength', format: (v) => v.toFixed(3) },
  ],
  qgp: [
    { key: 'driftScale', label: 'Drift Scale', min: 0.5, max: 2.0, step: 0.1, default: 1.0, description: 'Phenomenological QGP drift scale', format: (v) => v.toFixed(1) },
    { key: 'viscosityFactor', label: 'Viscosity Factor', min: 0.5, max: 2.0, step: 0.1, default: 1.0, description: 'Phenomenological viscosity scaling', format: (v) => v.toFixed(1) },
  ],
  warpbubble: [
    { key: 'sigmaWall', label: '\u03C3 wall', min: 0.3, max: 2.5, step: 0.05, default: 1.0986, description: 'Bubble wall field strength (default: atanh(0.800))', format: (v) => v.toFixed(2) },
    { key: 'deltaWall', label: '\u03B4/R (wall width)', min: 0.02, max: 0.5, step: 0.01, default: 0.10, description: 'Wall thickness as fraction of bubble radius', format: (v) => v.toFixed(2) },
  ],
};

// Build defaults map
function buildDefaults(): Record<string, number> {
  const defaults: Record<string, number> = {};
  for (const p of globalParamDefs) defaults[p.key] = p.default;
  for (const defs of Object.values(tabParamDefs)) {
    for (const p of defs) defaults[p.key] = p.default;
  }
  return defaults;
}

const defaultValues = buildDefaults();

interface ParameterContextValue {
  params: Record<string, number>;
  setParam: (key: string, value: number) => void;
  resetAll: () => void;
  resetTab: (tabId: string) => void;
  loadExample: (tabId: string) => void;
}

const ParameterContext = createContext<ParameterContextValue | null>(null);

export function ParameterProvider({ children }: { children: ReactNode }) {
  const [params, setParams] = useState<Record<string, number>>({ ...defaultValues });

  const setParam = useCallback((key: string, value: number) => {
    setParams(prev => ({ ...prev, [key]: value }));
  }, []);

  const resetAll = useCallback(() => {
    setParams({ ...defaultValues });
  }, []);

  const resetTab = useCallback((tabId: string) => {
    const defs = tabParamDefs[tabId];
    if (!defs) return;
    setParams(prev => {
      const next = { ...prev };
      for (const p of defs) next[p.key] = p.default;
      return next;
    });
  }, []);

  const loadExample = useCallback((tabId: string) => {
    // Reset global + tab params to defaults (example values)
    setParams(prev => {
      const next = { ...prev };
      for (const p of globalParamDefs) next[p.key] = p.default;
      const defs = tabParamDefs[tabId];
      if (defs) for (const p of defs) next[p.key] = p.default;
      return next;
    });
  }, []);

  return (
    <ParameterContext.Provider value={{ params, setParam, resetAll, resetTab, loadExample }}>
      {children}
    </ParameterContext.Provider>
  );
}

export function useParameters() {
  const ctx = useContext(ParameterContext);
  if (!ctx) throw new Error('useParameters must be used within ParameterProvider');
  return ctx;
}
