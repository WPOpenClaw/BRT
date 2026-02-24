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
}

// Global parameters (affect multiple tabs)
export const globalParamDefs: ParamDef[] = [
  { key: 'H0', label: 'H\u2080', min: 50, max: 100, step: 0.5, default: 70, description: 'Hubble constant (km/s/Mpc)' },
  { key: 'omegaM', label: '\u03A9_m', min: 0, max: 1, step: 0.01, default: 0.3, description: 'Matter density parameter' },
  { key: 'omegaL', label: '\u03A9_\u039B', min: 0, max: 1, step: 0.01, default: 0.7, description: 'Dark energy density parameter' },
  { key: 'alpha', label: '\u03B1 (drift)', min: 0.001, max: 0.2, step: 0.001, default: 0.025, description: 'Drift scale factor', format: (v) => v.toFixed(3) },
  { key: 'beta', label: '\u03B2 (drift)', min: 0.01, max: 2, step: 0.01, default: 0.4, description: 'Drift saturation rate', format: (v) => v.toFixed(2) },
];

// Per-tab parameter definitions
export const tabParamDefs: Record<string, ParamDef[]> = {
  cosmology: [
    { key: 'Phi', label: '\u03A6', min: 0.01, max: 1, step: 0.01, default: 0.1, description: 'Hybrid potential amplitude', format: (v) => v.toFixed(2) },
  ],
  galaxies: [
    { key: 'galDeltaS', label: 'Galactic \u0394S', min: 0.01, max: 0.5, step: 0.01, default: 0.15, description: 'Low drift in galactic disk', format: (v) => v.toFixed(3) },
    { key: 'couplingK', label: 'Coupling k (R\u00B7C)', min: 0.1, max: 2.0, step: 0.05, default: 0.65, description: 'Coherence coupling constant', format: (v) => v.toFixed(2) },
  ],
  clusters: [
    { key: 'gasDisruption', label: 'Gas \u0394S (shocked)', min: 0.1, max: 0.95, step: 0.01, default: 0.65, description: 'Gas disruption drift', format: (v) => v.toFixed(2) },
    { key: 'galaxyRetention', label: 'Galaxy \u0394S (retained)', min: 0.01, max: 0.5, step: 0.01, default: 0.10, description: 'Galaxy retention drift', format: (v) => v.toFixed(2) },
  ],
  compact: [
    { key: 'deltaSCore', label: 'Core \u0394S', min: 0.0001, max: 0.01, step: 0.0001, default: 0.001, description: '\u0394S \u2192 0 in neutron star core', format: (v) => v.toFixed(4) },
    { key: 'pressureFactor', label: 'BRT Pressure Factor', min: 0.1, max: 3.0, step: 0.1, default: 1.0, description: 'Effective pressure enhancement', format: (v) => v.toFixed(2) },
  ],
  quantum: [
    { key: 'quantumDeltaS', label: 'log\u2081\u2080(\u0394S)', min: -10, max: -1, step: 0.1, default: -6, description: 'Quantum-scale drift (logarithmic)', format: (v) => v.toFixed(1) },
  ],
  qgp: [
    { key: 'driftScale', label: 'Drift Scale', min: 0.5, max: 2.0, step: 0.05, default: 1.0, description: 'QGP drift scaling', format: (v) => v.toFixed(2) },
    { key: 'viscosityFactor', label: 'Viscosity Factor', min: 0.5, max: 2.0, step: 0.05, default: 1.0, description: 'Shear viscosity scaling', format: (v) => v.toFixed(2) },
  ],
  baryogenesis: [
    { key: 'coherenceScale', label: 'Coherence Scale', min: 0.5, max: 2.0, step: 0.05, default: 1.0, description: 'Coherence amplitude', format: (v) => v.toFixed(2) },
    { key: 'cpViolation', label: 'CP Violation Strength', min: 0.1, max: 3.0, step: 0.1, default: 1.0, description: 'CP violation amplitude', format: (v) => v.toFixed(1) },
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
