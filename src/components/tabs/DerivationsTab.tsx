import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, Cell,
} from 'recharts';
import 'katex/dist/katex.min.css';
import { BlockMath, InlineMath } from 'react-katex';
import { DerivationBadge } from '../ui/derivation-badge';
import eprlFallback from '../../data/python-results/eprl-booster.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

interface DerivationSectionProps {
  title: string;
  badge?: string;
  equations: string[];
  explanation: string;
  variables?: { symbol: string; meaning: string }[];
}

function DerivationSection({ title, badge, equations, explanation, variables }: DerivationSectionProps) {
  return (
    <Card className="bg-slate-900 border-slate-700">
      <CardHeader className="pb-3">
        <div className="flex items-center gap-3">
          <CardTitle className="text-base">{title}</CardTitle>
          {badge && <Badge variant="secondary">{badge}</Badge>}
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="bg-slate-950/50 rounded-lg p-4 space-y-2">
          {equations.map((eq, i) => (
            <BlockMath key={i} math={eq} />
          ))}
        </div>
        <p className="text-base text-slate-300 leading-relaxed">{explanation}</p>
        {variables && variables.length > 0 && (
          <div className="grid grid-cols-2 md:grid-cols-3 gap-2 pt-2">
            {variables.map((v, i) => (
              <div key={i} className="flex items-center gap-2 text-xs">
                <span className="font-mono text-indigo-400"><InlineMath math={v.symbol} /></span>
                <span className="text-slate-500">&mdash;</span>
                <span className="text-slate-400">{v.meaning}</span>
              </div>
            ))}
          </div>
        )}
      </CardContent>
    </Card>
  );
}

export default function DerivationsTab() {
  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Derivations &amp; Math</CardTitle>
            <Badge variant="secondary">Core Equations</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            All key equations of Bounded Resonance Theory, inspired by Loop Quantum Gravity
            foundations. Each section shows the equation, its physical meaning, and variable definitions.
          </p>
        </CardContent>
      </Card>

      <DerivationSection
        title="1. Bounded Drift from LQG"
        badge="Foundation"
        equations={[
          '1 - \\frac{\\rho}{\\rho_c} = \\operatorname{sech}^2(\\sigma)',
          '\\Delta S = \\tanh(\\sigma), \\quad |\\Delta S| < 1',
        ]}
        explanation="The bounded drift parameter ΔS is derived from the Loop Quantum Gravity effective density equation. As density approaches the critical Planck density ρ_c, σ grows, but tanh(σ) never reaches 1. This boundedness is what prevents singularities throughout BRT."
        variables={[
          { symbol: '\\rho', meaning: 'Local energy density' },
          { symbol: '\\rho_c', meaning: 'Planck critical density' },
          { symbol: '\\sigma', meaning: 'LQG deformation parameter' },
          { symbol: '\\Delta S', meaning: 'Bounded drift ∈ [0, 1)' },
        ]}
      />

      <DerivationSection
        title="2. Cosmological Drift Function"
        badge="Cosmology"
        equations={[
          '\\Delta S(z) = \\frac{\\alpha \\, z}{1 + \\beta \\, z}',
        ]}
        explanation="At cosmological scales, drift depends on redshift z. The function saturates at α/β for large z, ensuring ΔS remains bounded. Default parameters α = 0.03, β = 0.5 are constrained by Type Ia supernova and cosmic chronometer H(z) data: BRT must match ΛCDM at z < 2 where observations are precise."
        variables={[
          { symbol: '\\alpha', meaning: 'Drift scale factor (0.03)' },
          { symbol: '\\beta', meaning: 'Saturation rate (0.5)' },
          { symbol: 'z', meaning: 'Cosmological redshift' },
        ]}
      />

      <DerivationSection
        title="3. Typical Drift from Coherence Lagrangian"
        badge="Derived"
        equations={[
          '\\mathcal{L}_{\\kappa} = -\\frac{1}{2}(\\partial_\\mu \\kappa)^2 - \\frac{1}{2}m_\\kappa^2 \\kappa^2',
          'm_\\kappa^2(\\Delta S) = 1 + \\frac{1.25 \\, \\Delta S}{1 - \\Delta S}',
          '\\Delta S_{\\text{typ}} \\approx 0.25',
        ]}
        explanation="The coherence-sector Lagrangian introduces a mass term m_κ² that depends on ΔS. Setting m_κ² = 1 + 1.25·ΔS/(1−ΔS) and requiring the effective coherence field to remain perturbative yields ΔS_typ ≈ 0.25. Note: this exceeds the cosmological maximum of α/β = 0.06. The cosmological and astrophysical ΔS regimes are not derived from the same formula."
        variables={[
          { symbol: '\\kappa', meaning: 'Coherence scalar field' },
          { symbol: 'm_\\kappa^2', meaning: 'Effective mass squared' },
          { symbol: '\\Delta S_{\\text{typ}}', meaning: 'Typical astrophysical drift' },
        ]}
      />

      <DerivationSection
        title="4. Coherence Threshold"
        badge="Emergence"
        equations={[
          'C_e = \\sum_i \\exp(-2 \\, \\Delta S_i)',
          'C_{\\text{eff}} \\geq 0.8 \\quad \\Rightarrow \\quad \\text{stable emergence}',
        ]}
        explanation="Integrated coherence C_e accumulates as a cumulative sum of exp(−2·ΔS). When the effective coherence C_eff crosses the threshold of 0.8, the system transitions from drift-dominated to coherence-dominated, producing stable emergent structures (particles, atoms, replicators)."
        variables={[
          { symbol: 'C_e', meaning: 'Integrated coherence' },
          { symbol: 'C_{\\text{eff}}', meaning: 'Effective coherence' },
          { symbol: '0.8', meaning: 'Universal resilience threshold' },
        ]}
      />

      <DerivationSection
        title="5. Wilson Loop Cadence"
        badge="LQG"
        equations={[
          'C = \\left| \\left\\langle \\prod_e h_e \\right\\rangle \\right|',
          'h_e = \\mathcal{P} \\exp\\!\\left( i \\int_e A \\right)',
        ]}
        explanation="Cadence C is derived from the Wilson loop — the path-ordered product of holonomies h_e around a closed loop in the spin network. The magnitude of this expectation value measures how coherently the gravitational connection winds around the loop. High cadence means strong phase coherence; low cadence means decoherence."
        variables={[
          { symbol: 'C', meaning: 'Cadence (phase coherence)' },
          { symbol: 'h_e', meaning: 'Holonomy along edge e' },
          { symbol: 'A', meaning: 'Ashtekar connection' },
          { symbol: '\\mathcal{P}', meaning: 'Path ordering operator' },
        ]}
      />

      <DerivationSection
        title="6. Spin Network Resonance"
        badge="LQG"
        equations={[
          'R = \\sqrt{\\sum_i j_i(j_i + 1)}',
          'A = 8\\pi \\gamma \\, \\ell_P^2 \\sqrt{j(j+1)}',
        ]}
        explanation="Resonance R is the collective amplitude from spin-network edge spins j_i. Each spin label j quantizes area via the LQG area operator. The total resonance measures how strongly the spin network couples matter to geometry. Higher spin sums yield stronger gravitational response."
        variables={[
          { symbol: 'R', meaning: 'Collective resonance amplitude' },
          { symbol: 'j_i', meaning: 'Spin labels on edges' },
          { symbol: '\\gamma', meaning: 'Immirzi parameter (≈ 0.2375)' },
          { symbol: '\\ell_P', meaning: 'Planck length' },
        ]}
      />

      <DerivationSection
        title="7. Time Compression"
        badge="Strong-field"
        equations={[
          'T^c = \\frac{1}{1 - \\Delta S}',
          '\\Delta S \\to 1^- \\quad \\Rightarrow \\quad T^c \\to \\infty \\text{ (but finite, never singular)}',
        ]}
        explanation="In BRT, gravitational time dilation is governed by the bounded drift. As ΔS approaches (but never reaches) 1, time compression T^c grows large but remains finite. This is the mechanism that prevents singularities: the classical divergence 1/(1−ΔS) → ∞ is tamed because ΔS = tanh(σ) < 1 always."
        variables={[
          { symbol: 'T^c', meaning: 'Time compression factor' },
          { symbol: '1^-', meaning: 'Approaching 1 from below' },
        ]}
      />

      <DerivationSection
        title="8. BRT Luminosity Distance"
        badge="Cosmology"
        equations={[
          'd_L^{\\text{BRT}}(z) = \\frac{(1+z)}{H_0} \\int_0^z \\frac{c \\, dz\'}{E(z\') \\sqrt{1 - \\Delta S(z\')^2}}',
          'E(z) = \\sqrt{\\Omega_m(1+z)^3 + \\Omega_\\Lambda}',
          'H^2_{\\text{BRT}} = H_0^2 \\, E^2(z) \\cdot (1 - \\Delta S^2)',
        ]}
        explanation="From LQG: H² = (8πG/3)ρ(1 − ρ/ρ_c) where 1 − ρ/ρ_c = sech²σ = 1 − ΔS². The holonomy correction reduces H, increasing d_L. At low ΔS, BRT matches ΛCDM. At high ΔS the correction 1/√(1−ΔS²) enhances d_L. Mass inference is then corrected by the effective metric g_μν = (1−ΔS)η_μν."
        variables={[
          { symbol: 'd_L', meaning: 'Luminosity distance' },
          { symbol: 'H_0', meaning: 'Hubble constant' },
          { symbol: '\\Omega_m', meaning: 'Matter density parameter' },
          { symbol: '\\Omega_\\Lambda', meaning: 'Dark energy density parameter' },
        ]}
      />

      <DerivationSection
        title="9. Hybrid Potential"
        badge="Unified"
        equations={[
          '\\Phi_{\\text{hybrid}} = \\frac{\\Phi \\cdot C_e}{1 + \\Delta S}',
        ]}
        explanation="The hybrid gravitational potential combines the Newtonian potential Φ with coherence C_e and drift ΔS. High coherence amplifies the potential (explaining flat rotation curves), while high drift suppresses it (explaining cluster gas offsets)."
        variables={[
          { symbol: '\\Phi_{\\text{hybrid}}', meaning: 'BRT effective potential' },
          { symbol: '\\Phi', meaning: 'Newtonian gravitational potential' },
          { symbol: 'C_e', meaning: 'Integrated coherence' },
        ]}
      />

      <DerivationSection
        title="10. LQG Curvature Replacement"
        badge="LQG"
        equations={[
          'F_{ab} \\to \\frac{\\sin(\\mu K)}{\\mu}',
        ]}
        explanation="In Loop Quantum Gravity, the classical curvature tensor F_ab is replaced by a bounded function sin(μK)/μ, where μ is related to the minimum area gap. This replacement ensures curvature never diverges, which in BRT maps directly to the boundedness of ΔS."
        variables={[
          { symbol: 'F_{ab}', meaning: 'Curvature tensor' },
          { symbol: '\\mu', meaning: 'LQG discreteness scale' },
          { symbol: 'K', meaning: 'Extrinsic curvature' },
        ]}
      />

      <DerivationSection
        title="11. Trust Metric"
        badge="Diagnostic"
        equations={[
          '\\text{Trust} = \\exp(-\\Delta S)',
        ]}
        explanation="The trust metric quantifies how reliable coherent structure is at a given drift level. At ΔS = 0, trust = 1 (perfect coherence). As ΔS increases, trust decays exponentially. This metric is used diagnostically across all BRT domains."
        variables={[
          { symbol: '\\text{Trust}', meaning: 'Coherence reliability ∈ (0, 1]' },
        ]}
      />

      <DerivationSection
        title="12. Galactic Rotation Enhancement"
        badge="Galaxies"
        equations={[
          'V_{\\text{BRT}}(r) = V_{\\text{bar}}(r) \\cdot \\left(1 + k \\cdot e^{-\\Delta S}\\right)',
        ]}
        explanation="BRT enhances baryonic rotation velocities through the coherence coupling factor k·exp(−ΔS). Note: k is a free coupling parameter — it is not derived from LQG or the cosmological Padé ansatz. The galactic ΔS is also phenomenological, not computed from the cosmological formula."
        variables={[
          { symbol: 'V_{\\text{BRT}}', meaning: 'BRT rotation velocity' },
          { symbol: 'V_{\\text{bar}}', meaning: 'Baryonic (Newtonian) velocity' },
          { symbol: 'k', meaning: 'Coherence coupling constant' },
        ]}
      />

      <DerivationSection
        title="13. Neutron Star Radius Enhancement"
        badge="Compact Objects"
        equations={[
          'R_{\\text{BRT}} = R_{\\text{std}} \\times \\left(1 + \\frac{P}{1 + \\Delta S \\times 10^3}\\right)',
        ]}
        explanation="In neutron star cores, ΔS → 0 maximizes the effective pressure enhancement, supporting larger radii than standard equations of state predict. Note: P is a free pressure factor — it is not derived from LQG. The agreement with NICER data depends on the choice of P."
        variables={[
          { symbol: 'R_{\\text{BRT}}', meaning: 'BRT-corrected radius' },
          { symbol: 'R_{\\text{std}}', meaning: 'Standard EoS radius' },
          { symbol: 'P', meaning: 'BRT pressure factor' },
        ]}
      />

      <EPRLBoosterSection />
    </div>
  );
}

// ── EPRL Booster Data Section ──

function EPRLBoosterSection() {
  const { data: eprl } = usePipelineResult('eprl-booster', eprlFallback);

  const vjData = useMemo(() => {
    return Object.entries(eprl.V_j).map(([j, v]) => ({
      j: `j=${j}`,
      jNum: parseFloat(j),
      V_j: v as number,
      log10: Math.log10(v as number),
    }));
  }, [eprl]);

  const j0 = eprl.j0_results?.Laplacian_K4jj1;

  return (
    <>
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader className="pb-3">
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">14. EPRL Vertex Spectrum</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">gap14</Badge>
          </div>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="bg-slate-950/50 rounded-lg p-4 space-y-2">
            <BlockMath math="V_j = \sum_i (2i+1) |B_4(j;\,i,i)|^2" />
            <BlockMath math={`V_j \\sim ${eprl.asymptotics?.A ?? '2.1 \\times 10^{-5}'} \\cdot j^{-${eprl.asymptotics?.alpha ?? 2.24}} \\quad (j \\geq 1)`} />
            <BlockMath math="j_0 = \\operatorname{argmax}\\!\\left(\\frac{V_j}{K_j}\\right) = 1" />
          </div>
          <p className="text-base text-slate-300 leading-relaxed">
            Spectral weights V<sub>j</sub> from the EPRL 4-node spin-foam vertex amplitude
            (Speziale 2017, Eq. 44). Computed at {eprl.precision} precision with
            Immirzi parameter {'\u03B3'} = {eprl.gamma_immirzi}. The dominant spin j<sub>0</sub> = 1
            emerges from argmax(V<sub>j</sub>/K<sub>j</sub>) with no free parameters.
          </p>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
            {/* V_j bar chart (log scale) */}
            <div>
              <h4 className="text-sm font-medium text-slate-400 mb-4">
                Spectral Weights V<sub>j</sub> (log<sub>10</sub> scale)
              </h4>
              <ResponsiveContainer width="100%" height={240}>
                <BarChart data={vjData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="j" tick={{ fill: '#94a3b8', fontSize: 12 }} />
                  <YAxis
                    tick={{ fill: '#94a3b8', fontSize: 11 }}
                    label={{ value: 'log₁₀(Vⱼ)', angle: -90, position: 'insideLeft', fill: '#94a3b8', fontSize: 12 }}
                  />
                  <Tooltip
                    contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569' }}
                    formatter={(_value: number, _name: string, props) => [
                      `${(props?.payload?.V_j as number)?.toExponential(2) ?? _value}`,
                      'V_j',
                    ]}
                  />
                  <Bar dataKey="log10" radius={[4, 4, 0, 0]}>
                    {vjData.map((entry, i) => (
                      <Cell
                        key={i}
                        fill={entry.jNum === 1.0 ? '#22c55e' : '#6366f1'}
                      />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
              <p className="text-xs text-slate-500 mt-1">
                Green bar = dominant mode j<sub>0</sub> = 1. Note 62-order suppression at j = 1/2.
              </p>
            </div>

            {/* Key derived quantities table */}
            <div>
              <h4 className="text-sm font-medium text-slate-400 mb-4">Derived Quantities</h4>
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Quantity</TableHead>
                    <TableHead>Value</TableHead>
                    <TableHead>Status</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  <TableRow>
                    <TableCell className="font-mono text-xs">j<sub>0</sub></TableCell>
                    <TableCell>{j0?.j0}</TableCell>
                    <TableCell><DerivationBadge status="derived" /></TableCell>
                  </TableRow>
                  <TableRow>
                    <TableCell className="font-mono text-xs">{'\u03B1'}<sub>k</sub> = 1 - 1/(8j<sub>0</sub>)</TableCell>
                    <TableCell>{j0?.alpha_k}</TableCell>
                    <TableCell><DerivationBadge status="derived" /></TableCell>
                  </TableRow>
                  <TableRow>
                    <TableCell className="font-mono text-xs">C (holographic)</TableCell>
                    <TableCell>{j0?.C}</TableCell>
                    <TableCell><DerivationBadge status="derived" /></TableCell>
                  </TableRow>
                  <TableRow>
                    <TableCell className="font-mono text-xs">C vs C<sub>obs</sub></TableCell>
                    <TableCell>{j0?.error_pct}%</TableCell>
                    <TableCell><Badge variant="secondary">{'\u0394'}l=0</Badge></TableCell>
                  </TableRow>
                  <TableRow>
                    <TableCell className="font-mono text-xs">Power law exponent</TableCell>
                    <TableCell>{eprl.asymptotics?.alpha}</TableCell>
                    <TableCell><DerivationBadge status="derived" /></TableCell>
                  </TableRow>
                  <TableRow>
                    <TableCell className="font-mono text-xs">{'\u03B3'} (Immirzi)</TableCell>
                    <TableCell>{eprl.gamma_immirzi}</TableCell>
                    <TableCell><Badge variant="secondary">input</Badge></TableCell>
                  </TableRow>
                </TableBody>
              </Table>
            </div>
          </div>

          {/* Parity selection rule */}
          <div className="bg-indigo-950/30 border border-indigo-800/50 rounded-lg p-3">
            <h4 className="text-sm font-medium text-indigo-300 mb-1">Parity Selection Rule</h4>
            <p className="text-xs text-slate-400">
              {eprl.parity_selection_rule?.description}. {eprl.parity_selection_rule?.integer_j}; {eprl.parity_selection_rule?.half_integer_j}.
            </p>
          </div>

          {/* Novel findings */}
          <div className="space-y-1">
            <h4 className="text-sm font-medium text-slate-400">Novel Findings</h4>
            <ul className="text-xs text-slate-400 space-y-1 list-disc list-inside">
              {eprl.novel_findings?.map((f: string, i: number) => (
                <li key={i}>{f}</li>
              ))}
            </ul>
          </div>

          {/* Provenance */}
          <div className="flex flex-wrap gap-2 text-xs text-slate-500">
            <span>Quadrature: {eprl.provenance?.quadrature_method} (r<sub>max</sub>={eprl.provenance?.quadrature_r_max})</span>
            <span>|</span>
            <span>Precision: {eprl.provenance?.precision_bits}-bit</span>
            <span>|</span>
            <span>Truncation: {eprl.truncation}</span>
          </div>
        </CardContent>
      </Card>
    </>
  );
}
