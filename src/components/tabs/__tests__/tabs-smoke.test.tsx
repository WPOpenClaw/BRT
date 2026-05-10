// @vitest-environment jsdom
/**
 * Tab Component Smoke Tests
 *
 * Verifies every tab renders without crashing.
 * Mocks recharts, Three.js, ParameterContext, and usePipelineResult
 * so tests run in jsdom without a real browser or API server.
 */
import { describe, it, expect, vi, beforeAll } from 'vitest';
import React from 'react';
import { render } from '@testing-library/react';
import { ParameterProvider } from '../../../contexts/ParameterContext';
import type { ReactNode } from 'react';

// ── Stub factory: returns a div with children ──
const makeStub = (name: string) =>
  function Stub(props: Record<string, unknown>) {
    return React.createElement('div', { 'data-testid': name }, props.children as ReactNode);
  };

// ── Mock recharts ──
vi.mock('recharts', () => {
  const names = [
    'LineChart', 'Line', 'XAxis', 'YAxis', 'CartesianGrid', 'Tooltip',
    'Legend', 'ResponsiveContainer', 'ComposedChart', 'BarChart', 'Bar',
    'ScatterChart', 'Scatter', 'AreaChart', 'Area', 'PieChart', 'Pie',
    'Cell', 'ReferenceLine', 'ReferenceDot', 'ReferenceArea', 'Brush',
    'RadarChart', 'Radar', 'PolarGrid', 'PolarAngleAxis', 'PolarRadiusAxis',
  ];
  const mocks: Record<string, unknown> = {};
  for (const n of names) {
    mocks[n] = (props: Record<string, unknown>) =>
      React.createElement('div', { 'data-testid': n }, props.children as ReactNode);
  }
  return mocks;
});

// ── Mock Three.js / R3F ──
vi.mock('@react-three/fiber', () => ({
  Canvas: makeStub('r3f-canvas'),
  useFrame: vi.fn(),
  useThree: () => ({ gl: {}, camera: {}, scene: {}, size: { width: 800, height: 600 } }),
  extend: vi.fn(),
}));
vi.mock('@react-three/drei', () =>
  new Proxy({}, { get: (_t, name) => (typeof name === 'string' ? makeStub(name) : undefined) }),
);

// ── Mock Three.js core (prevents WebGL errors) ──
vi.mock('three', () =>
  new Proxy({}, { get: (_t, name) => (typeof name === 'string' ? vi.fn() : undefined) }),
);

// ── Mock usePipelineResult: return the fallback (2nd arg) as data ──
vi.mock('../../../hooks/usePipelineResult', () => ({
  usePipelineResult: (_name: string, fallback: unknown) => ({
    data: fallback,
    source: 'fallback' as const,
    updatedAt: null,
  }),
}));

// ── Mock motion (framer-motion replacement) ──
vi.mock('motion/react', () =>
  new Proxy({}, {
    get: (_t, name) => {
      if (name === 'motion') {
        return new Proxy({}, {
          get: (_t2, el) => makeStub(`motion-${String(el)}`),
        });
      }
      if (name === 'AnimatePresence') return makeStub('AnimatePresence');
      return makeStub(String(name));
    },
  }),
);

// ── Globals ──
beforeAll(() => {
  vi.stubGlobal('fetch', vi.fn(() =>
    Promise.resolve({ ok: true, json: () => Promise.resolve({}), text: () => Promise.resolve('') }),
  ));
  vi.stubGlobal('ResizeObserver', class { observe() {} unobserve() {} disconnect() {} });
  // Canvas stub for any 2D canvas usage
  HTMLCanvasElement.prototype.getContext = vi.fn(() => ({
    fillRect: vi.fn(), clearRect: vi.fn(), getImageData: vi.fn(() => ({ data: [] })),
    putImageData: vi.fn(), createImageData: vi.fn(() => []),
    setTransform: vi.fn(), drawImage: vi.fn(), save: vi.fn(), fillText: vi.fn(),
    restore: vi.fn(), beginPath: vi.fn(), moveTo: vi.fn(), lineTo: vi.fn(),
    closePath: vi.fn(), stroke: vi.fn(), translate: vi.fn(), scale: vi.fn(),
    rotate: vi.fn(), arc: vi.fn(), fill: vi.fn(), measureText: vi.fn(() => ({ width: 0 })),
    transform: vi.fn(), rect: vi.fn(), clip: vi.fn(),
  })) as unknown as typeof HTMLCanvasElement.prototype.getContext;
});

function Wrapper({ children }: { children: ReactNode }) {
  return React.createElement(ParameterProvider, null, children);
}

// ── All tabs ──
const allTabs: Record<string, () => Promise<{ default: React.ComponentType }>> = {
  HomeTab: () => import('../HomeTab'),
  PaperTab: () => import('../PaperTab'),
  ReferencesTab: () => import('../ReferencesTab'),
  StatsExportsTab: () => import('../StatsExportsTab'),
  CosmologyTab: () => import('../CosmologyTab'),
  CollapseTab: () => import('../CollapseTab'),
  GalaxiesTab: () => import('../GalaxiesTab'),
  ClustersTab: () => import('../ClustersTab'),
  CompactObjectsTab: () => import('../CompactObjectsTab'),
  QuantumNistTab: () => import('../QuantumNistTab'),
  BiologyTab: () => import('../BiologyTab'),
  QGPTab: () => import('../QGPTab'),
  BaryogenesisTab: () => import('../BaryogenesisTab'),
  HexalogyTab: () => import('../HexalogyTab'),
  CrossDomainTab: () => import('../CrossDomainTab'),
  IronCrossDomainTab: () => import('../IronCrossDomainTab'),
  ConstraintsTab: () => import('../ConstraintsTab'),
  DerivationsTab: () => import('../DerivationsTab'),
  JWSTTab: () => import('../JWSTTab'),
  TruthLibraryTab: () => import('../TruthLibraryTab'),
  ReplicatorChainTab: () => import('../ReplicatorChainTab'),
  QuantumSimulatorTab: () => import('../QuantumSimulatorTab'),
  BioEmergenceSandboxTab: () => import('../BioEmergenceSandboxTab'),
  CambrianSimulationTab: () => import('../CambrianSimulationTab'),
  ColdSpotTab: () => import('../ColdSpotTab'),
  BITrainingTab: () => import('../BITrainingTab'),
  MethodologyTab: () => import('../MethodologyTab'),
  DimensionTowerTab: () => import('../DimensionTowerTab'),
};

// WebGL tabs require full Three.js runtime — skip in jsdom
const webglTabs = ['GenesisGeometryTab', 'BlackHoleVisualizerTab'];

describe('Tab smoke tests — renders without crashing', () => {
  for (const [name, loader] of Object.entries(allTabs)) {
    if (webglTabs.includes(name)) {
      it.skip(`${name} renders (requires WebGL)`, () => {});
      continue;
    }
    it(`${name} renders`, async () => {
      const mod = await loader();
      const Component = mod.default;
      const { container } = render(
        React.createElement(Wrapper, null, React.createElement(Component)),
      );
      expect(container.firstChild).toBeTruthy();
    }, 10000);
  }
});
