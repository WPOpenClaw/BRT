import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '../ui/card';
import { Badge } from '../ui/badge';
import { Sparkles, Radio, Waves, Rocket, Globe, Network, Users } from 'lucide-react';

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

      {/* Coming Soon Cards */}
      <div>
        <h2 className="text-lg font-semibold text-slate-200 mb-4">Future Expansions</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-indigo-600/5 to-purple-600/5 group-hover:from-indigo-600/10 group-hover:to-purple-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Waves size={18} className="text-indigo-400" />
                  <CardTitle className="text-sm">Gravitational Wave Signatures</CardTitle>
                </div>
                <Badge variant="outline" className="text-indigo-400 border-indigo-600">Coming Soon</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                BRT predictions for LIGO/Virgo waveforms. Bounded drift modifies
                the ringdown phase of binary mergers, producing detectable deviations
                from GR templates.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-emerald-600/5 to-teal-600/5 group-hover:from-emerald-600/10 group-hover:to-teal-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Globe size={18} className="text-emerald-400" />
                  <CardTitle className="text-sm">Live Astronomical Data Fetching</CardTitle>
                </div>
                <Badge variant="outline" className="text-emerald-400 border-emerald-600">Coming Soon</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                Real-time SPARC/JWST API integration. Connect to public astronomical
                databases and automatically apply BRT modulation to incoming data.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-amber-600/5 to-orange-600/5 group-hover:from-amber-600/10 group-hover:to-orange-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Network size={18} className="text-amber-400" />
                  <CardTitle className="text-sm">Multi-scale Coherence Network</CardTitle>
                </div>
                <Badge variant="outline" className="text-amber-400 border-amber-600">Coming Soon</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                Visualization of R, C, and &Delta;S across the cosmic web. Interactive
                network graph showing how coherence propagates through large-scale structure.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-rose-600/5 to-pink-600/5 group-hover:from-rose-600/10 group-hover:to-pink-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Users size={18} className="text-rose-400" />
                  <CardTitle className="text-sm">Peer Review Dashboard</CardTitle>
                </div>
                <Badge variant="outline" className="text-rose-400 border-rose-600">Coming Soon</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                Community validation and dataset submission portal. Submit your own
                observational data and compare against BRT predictions.
              </p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
