import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { Sparkles, Radio, Waves, Rocket, AudioWaveform, BarChart3, Brain, Link } from 'lucide-react';
import { predictionsData } from '../../data/datasets';
import { DerivationBadge } from '../ui/derivation-badge';

const modelStatus = [
  { domain: 'Cosmology d_L', formula: 'Padé + LQG integral', status: 'derived' as const },
  { domain: 'Singularity prevention', formula: 'ΔS = tanh(σ) < 1', status: 'derived' as const },
  { domain: 'Atomic (QM recovery)', formula: 'ΔS → 0 recovers QM (not a prediction)', status: 'consistency-check' as const },
  { domain: 'Galaxy rotation', formula: 'V_BRT = V_bar(1+k·e^{-ΔS})', status: 'phenomenological' as const },
  { domain: 'Neutron stars', formula: 'R_BRT = R_std(1+P/(1+ΔS·10³))', status: 'phenomenological' as const },
  { domain: 'Cluster dynamics', formula: 'Gas/galaxy disruption model', status: 'phenomenological' as const },
  { domain: 'QGP elliptic flow', formula: 'Phenomenological scaling (lattice QCD data in gap10)', status: 'phenomenological' as const },
  { domain: 'Baryogenesis', formula: 'Phenomenological ODE', status: 'illustrative' as const },
  { domain: 'Biology / emergence', formula: 'R, C, ΔS undefined', status: 'illustrative' as const },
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
            Bounded Resonance Theory (BRT) is a framework built on three primitives:
            Resonance (R), Cadence (C), and Bounded Drift (&Delta;S), derived from
            Loop Quantum Gravity. BRT has one rigorously derived computation chain
            (cosmological d_L integral + singularity prevention) and several domains
            where it offers phenomenological models with free parameters (galaxy rotation,
            neutron stars) or illustrative analogies (QGP, baryogenesis, biology).
            This dashboard honestly distinguishes derived predictions from phenomenological fits.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="bg-indigo-950/50 border border-indigo-800/50 rounded-lg p-6">
            <p className="text-lg font-semibold text-indigo-300 text-center">
              Key Insight: &ldquo;Emergence is inevitable given energy + time.&rdquo;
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
              <CardTitle className="text-base">Resonance (R)</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              The fundamental coupling between matter and spacetime geometry.
              Resonance determines how strongly local mass-energy configurations
              affect the surrounding metric.
            </p>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-3">
            <div className="flex items-center gap-2">
              <Waves size={18} className="text-amber-400" />
              <CardTitle className="text-base">Cadence (C)</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              The temporal rhythm of coherence cycling. Cadence sets the rate
              at which systems accumulate or dissipate integrated information,
              governing emergence timescales.
            </p>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-3">
            <div className="flex items-center gap-2">
              <Sparkles size={18} className="text-indigo-400" />
              <CardTitle className="text-base">Bounded Drift (&Delta;S)</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              The entropy-like drift parameter bounded in [0, 1). &Delta;S
              prevents divergences (singularities) and modulates effective
              coupling. Its boundedness is what makes BRT fundamentally
              different from unbounded theories.
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Model Status Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-lg">Model Status by Domain</CardTitle>
            <Badge variant="secondary">Honest Assessment</Badge>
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
