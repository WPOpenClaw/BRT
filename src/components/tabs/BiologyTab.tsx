import { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, ReferenceLine,
} from 'recharts';
import { BRTTooltip } from '../ui/brt-tooltip';
import { dnaData, explanationTexts } from '../../data/datasets';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';
import { TruthLibraryAnchors } from '../ui/truth-library-anchors';
import DUniquenessVisual from './DUniquenessVisual';

export default function BiologyTab() {
  const { params, setParam, loadExample: loadCtxExample } = useParameters();
  const [showThreshold, setShowThreshold] = useState(true);

  const chartData = dnaData.map((d) => ({
    ...d,
    threshold: 0.8,
  }));

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Biology</CardTitle>
            <Badge variant="secondary">Emergence</Badge>
            <DerivationBadge status="phenomenological" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">{explanationTexts.biology}</p>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => { loadCtxExample('biosandbox'); setShowThreshold(true); }}>
        <ParamSlider label="Energy Gradient" value={params.energyGradient} min={0.1} max={5.0} step={0.1} format={(v) => v.toFixed(1)} onChange={(v) => setParam('energyGradient', v)} description="External energy input" />
        <ParamSlider label="Mutation Rate" value={params.mutationRate} min={0.001} max={0.1} step={0.001} format={(v) => v.toFixed(3)} onChange={(v) => setParam('mutationRate', v)} description="Mutation-driven drift" />
      </GuidedDemo>

      {/* DNA Evolution Chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">DNA Evolution &amp; Emergence Thresholds</CardTitle>
            <ChartTypeBadge type="model" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={chartData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="gen" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Generations', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Coherence (C_e)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Drift (ΔS)', angle: 90, position: 'insideRight', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip content={<BRTTooltip />} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Line yAxisId="left" type="monotone" dataKey="Ce" name="Coherence (C_e)" stroke="#fbbf24" strokeWidth={3} dot={{ r: 5, fill: '#fbbf24' }} />
                <Line yAxisId="right" type="monotone" dataKey="deltaS" name="Bounded Drift (ΔS)" stroke="#34d399" strokeWidth={2} dot={{ r: 4 }} />
                {showThreshold && (
                  <ReferenceLine yAxisId="left" y={0.8} stroke="#f87171" strokeDasharray="5 5" label={{ value: 'Threshold (0.8)', fill: '#f87171', fontSize: 14, position: 'right' }} />
                )}
              </ComposedChart>
            </ResponsiveContainer>
          </div>

          {/* Framing note */}
          <div className="mt-4 p-4 bg-emerald-950/30 rounded-lg border border-emerald-800/30">
            <p className="text-sm text-emerald-300/80">
              <strong>Derived anchors:</strong> The 0.8 threshold is derived from tanh saturation (gap37/gap95, cascade 0.781 &rarr; &radic;(2/&pi;) &rarr; 0.800). The genetic code structure is derived: 64 = d&sup3; codons &rarr; 20 = 2&middot;C(5,2) amino acids (gap54, 26/26 PASS).
            </p>
            <p className="text-xs text-amber-300/60 mt-1">
              The time-evolution ODE and generation counts are phenomenological &mdash; the rate of coherence accumulation is not derived from BRT equations.
            </p>
          </div>

          <div className="mt-2 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-amber-400">Threshold Crossing:</strong> At generation ~2850, integrated coherence C_e crosses 0.8.
              This marks the onset of stable self-replication in the model. Before this threshold, drift dominates and no stable
              structures persist. After crossing, bounded mutations enable faithful DNA copying &mdash; modeling LUCA emergence.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* DNA Data Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">DNA &amp; LUCA Evolution Data</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Generations</TableHead>
                <TableHead className="text-slate-400">&Delta;S</TableHead>
                <TableHead className="text-slate-400">C_e</TableHead>
                <TableHead className="text-slate-400">Status</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {dnaData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.gen}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS.toFixed(4)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.Ce.toFixed(3)}</TableCell>
                  <TableCell className={`text-sm ${row.Ce >= 0.8 ? 'text-emerald-400' : 'text-slate-400'}`}>{row.status}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Derived Genetic Code Structure from gap46 + gap54 */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Derived Genetic Code from d=4 Geometry</CardTitle>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-4">
            {[
              { value: '4', label: 'DNA bases = d', source: 'gap46' },
              { value: '64', label: 'Codons = d³', source: 'gap54' },
              { value: '20', label: 'Amino acids = 2·C(5,2)', source: 'gap54' },
              { value: '10', label: 'bp/turn = C(5,2)', source: 'gap46' },
            ].map((item, i) => (
              <div key={i} className="bg-slate-800/50 rounded-lg p-3 border border-slate-700">
                <p className="text-xl font-mono font-bold text-indigo-300">{item.value}</p>
                <p className="text-xs text-slate-400">{item.label}</p>
                <p className="text-xs text-emerald-400/60 mt-1">{item.source}</p>
              </div>
            ))}
          </div>
          <div className="p-3 bg-indigo-950/30 rounded-lg border border-indigo-800/30">
            <p className="text-xs text-indigo-300/80">
              <strong>gap46 (13/13 PASS):</strong> 4 bases, 10 bp/turn, 23 chromosome pairs = |S&#8324;| &minus; 1, ~355 LUCA genes.
              <strong className="ml-2">gap54 (26/26 PASS):</strong> 64 codons &rarr; 20 amino acids from Pascal at d=4.
              All numbers forced by spacetime dimension. Zero free parameters.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* d=4 Uniqueness Visual — why this dimension gives life */}
      <DUniquenessVisual />

      <TruthLibraryAnchors
        domainIds={['molecular_biology', 'enzyme_kinetics', 'ecology']}
        title="Truth Library: Biology Anchors"
        description="Machine-verified constants from molecular biology, enzyme kinetics, and ecology — anchored from NCBI, BRENDA, and textbook references."
      />
    </div>
  );
}
