import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { Sparkles, Radio, Waves, Rocket, AudioWaveform, BarChart3, Brain, Link } from 'lucide-react';
import { predictionsData } from '../../data/datasets';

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
            Bounded Resonance Theory (BRT) is a unified framework that derives gravity,
            quantum mechanics, and biological emergence from three primitives:
            Resonance (R), Cadence (C), and Bounded Drift (&Delta;S). Rather than
            introducing new particles or forces, BRT shows that observed phenomena
            &mdash; dark matter effects, dark energy, singularity prevention, and the
            emergence of life &mdash; arise naturally from the interplay of these
            primitives under a single bounded constraint.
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
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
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
