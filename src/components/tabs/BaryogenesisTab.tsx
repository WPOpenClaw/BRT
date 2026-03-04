import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, ReferenceLine,
} from 'recharts';
import { baryogenesisData, explanationTexts } from '../../data/datasets';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { TruthLibraryAnchors } from '../ui/truth-library-anchors';

export default function BaryogenesisTab() {
  const { params } = useParameters();
  const coherenceScale = params.coherenceScale;
  const cpViolation = params.cpViolation;

  const simulationData = useMemo(() => {
    const steps = 80;
    const data = [];
    for (let i = 0; i <= steps; i++) {
      const t = i / steps;
      const deltaS = 0.95 * Math.exp(-3.5 * t);
      const Ce = coherenceScale * (1 - Math.exp(-4 * t));
      const trust = Math.exp(-deltaS);
      const eta = cpViolation * 6.1e-10 * (1 - Math.exp(-5 * t * Ce));
      const T_GeV = 100 * Math.exp(-30 * t);
      data.push({
        step: i,
        T_log: parseFloat(Math.log10(Math.max(T_GeV, 1e-15)).toFixed(2)),
        deltaS: parseFloat(deltaS.toFixed(4)),
        Ce: parseFloat(Ce.toFixed(4)),
        trust: parseFloat(trust.toFixed(4)),
        eta: parseFloat(eta.toExponential(2)),
        eta_num: eta,
      });
    }
    return data;
  }, [coherenceScale, cpViolation]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Baryogenesis</CardTitle>
            <Badge variant="secondary">Baryon Asymmetry</Badge>
            <DerivationBadge status="illustrative" />
            <DataSourceBadge sourceId="planck_bbn" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.baryogenesis}</p>
        </CardContent>
      </Card>

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Coherence &amp; Drift Evolution (ODE Model)</CardTitle>
            <ChartTypeBadge type="model" />
            <DataSourceBadge sourceId="brt_paper" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={simulationData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="step" tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: 'Evolution (hot → cold)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 13 } }} />
                <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 13 }} domain={[0, 1]} label={{ value: 'C_e / ΔS', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 13 } }} />
                <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 13 }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 13 }} />
                <Line yAxisId="left" type="monotone" dataKey="Ce" name="Coherence (C_e)" stroke="#fbbf24" strokeWidth={3} dot={false} />
                <Line yAxisId="left" type="monotone" dataKey="deltaS" name={'Bounded Drift (ΔS)'} stroke="#818cf8" strokeWidth={2} dot={false} />
                <Line yAxisId="left" type="monotone" dataKey="trust" name="Trust" stroke="#34d399" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                <ReferenceLine yAxisId="left" y={0.8} stroke="#f87171" strokeDasharray="5 5" label={{ value: 'ResTh = 0.8', fill: '#f87171', fontSize: 13, position: 'right' }} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>

          <div className="mt-4 p-3 bg-amber-950/30 rounded-lg border border-amber-800/30">
            <p className="text-xs text-amber-300/80">
              <strong>Note:</strong> The ODE model &Delta;S = 0.95&middot;exp(-3.5t) is phenomenological, not derived from LQG or the cosmological Pad&eacute; ansatz. The coherence amplification narrative is qualitative.
            </p>
          </div>

          <div className="mt-2 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-xs text-slate-400">
              <strong className="text-amber-400">Observed value:</strong> &eta; = (6.1 &plusmn; 0.04) &times; 10&#x207B;&#x00B9;&#x2070; (Planck 2018)
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Cosmic Epochs — observational data only */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Cosmic Epochs &amp; Baryon Asymmetry</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Epoch</TableHead>
                <TableHead className="text-slate-400">T (GeV)</TableHead>
                <TableHead className="text-indigo-400">&eta; (observed)</TableHead>
                <TableHead className="text-slate-400">Phase</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {baryogenesisData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.epoch}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.T_GeV.toExponential(1)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.eta.toExponential(1)}</TableCell>
                  <TableCell className="text-sm text-slate-400">{row.phase}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-amber-400">Honest assessment:</strong> BRT does not derive the baryon asymmetry &eta; &asymp; 6.1 &times; 10&#x207B;&#x00B9;&#x2070; from first principles.
              The ODE simulation above is a parametric model that can be tuned to match the observed value, but this constitutes a fit, not a prediction.
            </p>
          </div>
        </CardContent>
      </Card>

      <TruthLibraryAnchors
        domainIds={['particle_physics', 'cosmology']}
        title="Truth Library: Particle & Cosmology Anchors"
        description="Anchored constants from PDG 2024 and Planck 2018 — CKM matrix, quark masses, W/Z/Higgs, cosmological parameters."
      />
    </div>
  );
}
