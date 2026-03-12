import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { Sparkles, Radio, Waves, Rocket, AudioWaveform, BarChart3, Brain, Link } from 'lucide-react';
import { predictionsData } from '../../data/datasets';
import { DerivationBadge } from '../ui/derivation-badge';

const modelStatus = [
  { domain: 'Gauge group', formula: 'SU(3)×SU(2)×U(1) from PG(2,F₃) Schubert [1,3,9]', status: 'derived' as const },
  { domain: 'Gauge dynamics', formula: 'F_μν from holonomy; Yang-Mills = tanh²(H)', status: 'derived' as const },
  { domain: 'Fermion emergence', formula: 'Spinors + chirality + 3 gens at ΔS=0.800', status: 'derived' as const },
  { domain: 'Gravity', formula: 'Einstein from Poincaré curvature; no singularity', status: 'derived' as const },
  { domain: 'Coupling constants', formula: '1/α=137, sin²θ_W=3/13, α_s=1/9, G_F', status: 'derived' as const },
  { domain: 'Cosmological parameters', formula: 'Ω_Λ=11/16, Ω_DM=25/96, Ω_b=5/96−r, H₀=67.29', status: 'derived' as const },
  { domain: 'Periodic table', formula: 'Z=118 from Pascal at d=4; 256=2^(2d) complete', status: 'derived' as const },
  { domain: 'Feynman rules', formula: 'Incidence spectral decomposition; UV finite', status: 'derived' as const },
  { domain: 'Lagrangian', formula: 'L=½(∂σ)²−V₀tanh²(σ), zero free parameters', status: 'derived' as const },
  { domain: 'Inflation & r', formula: 'r=0.0035±0.0002; convergence band [0.781,0.800]', status: 'derived' as const },
  { domain: 'Galaxy rotation', formula: 'V_BRT = V_bar(1+k·e^{-ΔS})', status: 'phenomenological' as const },
  { domain: 'Neutron stars', formula: 'TOV with BRT corrections', status: 'phenomenological' as const },
];

export default function HomeTab() {
  return (
    <div className="space-y-8">
      {/* Abstract */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3 mb-2">
            <div className="bg-indigo-600/20 p-2 rounded-lg">
              <Sparkles size={20} className="text-indigo-400" />
            </div>
            <CardTitle className="text-2xl">Bounded Resonance Theory</CardTitle>
          </div>
          <CardDescription className="text-base text-slate-300 leading-relaxed">
            Bounded Resonance Theory (BRT) derives gauge dynamics, fermions, gravity,
            and 21+ Standard Model parameters from a single axiom: |&Delta;S| &lt; 1.
            The unique composition law is tanh, the unique metric is Poincar&eacute;,
            and d=4 is forced by d&sup2;=2&sup1;. The projective plane PG(2,F&sub3;)
            provides the internal geometry: Schubert cells [1,3,9] yield SU(3)&times;SU(2)&times;U(1).
            Zero free parameters for derived chains. 136 scripts, 1156+ verified tests.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="bg-indigo-950/50 border border-indigo-800/50 rounded-lg p-6">
            <p className="text-lg font-semibold text-indigo-300 text-center">
              Core Identity: &Delta;S = tanh(&sigma;), |&Delta;S| &lt; 1 &mdash; one axiom, one function, all of physics.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* BRT Primitives */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-3">
            <div className="flex items-center gap-2">
              <Radio size={18} className="text-emerald-400" />
              <CardTitle className="text-base">tanh Composition</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              The unique bounded composition law satisfying associativity,
              smoothness, and |f(&sigma;)| &lt; 1. Forces relativistic velocity
              addition, M&ouml;bius structure, and the Poincar&eacute; metric. Proven
              unique in gap37 (16/16 PASS).
            </p>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-3">
            <div className="flex items-center gap-2">
              <Waves size={18} className="text-amber-400" />
              <CardTitle className="text-base">PG(2, F&#8323;)</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              The projective plane over the 3-element field. 13 points, 13 lines,
              4 points per line. Schubert cells [1, 3, 9] give the gauge group.
              Holonomy gives Yang-Mills. Spectral decomposition gives Feynman rules.
            </p>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-3">
            <div className="flex items-center gap-2">
              <Sparkles size={18} className="text-indigo-400" />
              <CardTitle className="text-base">d = 4 Uniqueness</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              d = 4 is the unique positive integer where d&sup2; = 2&#x1D48;.
              This fixes: N_gen = 3, Clifford dim = 16, F&#8323; as the ground field,
              and PG(2, F&#8323;) as the internal geometry. Everything follows.
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Model Status Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-lg">Model Status by Domain</CardTitle>
            <Badge variant="secondary">Computation-Verified</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Domain</TableHead>
                <TableHead className="text-slate-400">Formula</TableHead>
                <TableHead className="text-slate-400">Status</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {modelStatus.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.domain}</TableCell>
                  <TableCell className="font-mono text-slate-300 text-xs">{row.formula}</TableCell>
                  <TableCell><DerivationBadge status={row.status} /></TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Testable Predictions Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <div className="bg-rose-600/20 p-2 rounded-lg">
              <Rocket size={20} className="text-rose-400" />
            </div>
            <div>
              <CardTitle className="text-lg">Key Testable Predictions</CardTitle>
              <p className="text-xs text-slate-400 mt-1">Five falsifiable predictions from BRT (Section 7 of the paper)</p>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Prediction</TableHead>
                <TableHead className="text-slate-400">Magnitude</TableHead>
                <TableHead className="text-slate-400">Strategy</TableHead>
                <TableHead className="text-rose-400">Falsification Criterion</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {predictionsData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.prediction}</TableCell>
                  <TableCell className="font-mono text-indigo-300 text-xs">{row.magnitude}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{row.strategy}</TableCell>
                  <TableCell className="text-rose-300 text-xs">{row.falsification}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Coming Soon Cards */}
      <div>
        <h2 className="text-lg font-semibold text-slate-200 mb-4">Future Expansions</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-indigo-600/5 to-purple-600/5 group-hover:from-indigo-600/10 group-hover:to-purple-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Link size={18} className="text-indigo-400" />
                  <CardTitle className="text-sm">Replicator Chain Simulator</CardTitle>
                </div>
                <Badge variant="outline" className="text-indigo-400 border-indigo-600">Coming Soon</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                Trace the full energy&rarr;matter pipeline from Planck-scale fluctuations
                to biological self-replicators. Each stage governed by R, C, and &Delta;S.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-emerald-600/5 to-teal-600/5 group-hover:from-emerald-600/10 group-hover:to-teal-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <BarChart3 size={18} className="text-emerald-400" />
                  <CardTitle className="text-sm">Multi-Domain MCMC Fitting</CardTitle>
                </div>
                <Badge variant="outline" className="text-emerald-400 border-emerald-600">Coming Soon</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                Fit BRT parameters (&alpha;, &beta;, &Phi;) simultaneously across cosmology,
                galaxy rotation, and neutron star data using Markov Chain Monte Carlo.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-amber-600/5 to-orange-600/5 group-hover:from-amber-600/10 group-hover:to-orange-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Brain size={18} className="text-amber-400" />
                  <CardTitle className="text-sm">Proto-Conscious AGI Alignment Layer</CardTitle>
                </div>
                <Badge variant="outline" className="text-amber-400 border-amber-600">Coming Soon</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                Explore how BRT&rsquo;s coherence threshold maps to artificial general intelligence
                alignment. When C_e crosses 0.8 in a neural network, emergence becomes inevitable.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-rose-600/5 to-pink-600/5 group-hover:from-rose-600/10 group-hover:to-pink-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <AudioWaveform size={18} className="text-rose-400" />
                  <CardTitle className="text-sm">Gravitational Wave Echo Predictor</CardTitle>
                </div>
                <Badge variant="outline" className="text-rose-400 border-rose-600">Coming Soon</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                BRT predicts detectable echoes from coherent black hole cores. Configure mass,
                spin, and &Delta;S saturation to generate echo templates for LIGO/LISA comparison.
              </p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
