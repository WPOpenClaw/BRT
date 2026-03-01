import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
} from 'recharts';
import { atomicData, explanationTexts } from '../../data/datasets';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

export default function QuantumNistTab() {
  const { params, setParam, loadExample } = useParameters();
  const deltaS = Math.pow(10, params.quantumDeltaS);

  const chartData = useMemo(() => {
    return atomicData.map((d) => {
      const nistVal = Math.abs(parseFloat(d.nist));
      const brtVal = nistVal * (1 - deltaS);
      return {
        name: d.element.split('(')[0].trim().substring(0, 15),
        nist: parseFloat(nistVal.toFixed(4)),
        brt: parseFloat(brtVal.toFixed(4)),
      };
    });
  }, [deltaS]);

  // Compute live BRT values for the table
  const tableData = useMemo(() => {
    return atomicData.map((d) => {
      const nistVal = parseFloat(d.nist);
      const brtVal = nistVal * (1 - deltaS);
      const diff = Math.abs(nistVal - brtVal);
      return {
        element: d.element,
        nist: d.nist,
        brt: brtVal.toFixed(8),
        diff: diff < 1e-10 ? '< 10⁻¹⁰' : diff.toExponential(1),
      };
    });
  }, [deltaS]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Quantum &amp; NIST</CardTitle>
            <Badge variant="secondary">Ionization Energies</Badge>
            <DerivationBadge status="consistency-check" />
            <DataSourceBadge sourceId="nist_asd" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">{explanationTexts.quantumNist}</p>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('quantum')}>
        <ParamSlider label="log₁₀(ΔS)" value={params.quantumDeltaS} min={-10} max={-5} step={0.1} format={(v) => v.toFixed(1)} onChange={(v) => setParam('quantumDeltaS', v)} description="Quantum-scale drift (gap12: ΔS ≤ 10⁻⁶ at atomic scales)" />
      </GuidedDemo>

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">NIST vs BRT Energy Levels</CardTitle>
            <ChartTypeBadge type="observational" />
            <DataSourceBadge sourceId="nist_asd" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="name" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: '|Energy| (eV)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Bar dataKey="nist" name="Observed (NIST)" fill="#e2e8f0" />
                <Bar dataKey="brt" name="BRT Model (live)" fill="#818cf8" />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="bg-slate-800 rounded-lg p-3 mt-4">
            <p className="text-sm text-slate-400 mb-2">At &Delta;S = {deltaS.toExponential(1)}:</p>
            <p className="text-sm text-slate-300">
              BRT correction: {((1 - (1 - deltaS)) * 100).toExponential(2)}% deviation from NIST
            </p>
            <p className="text-sm text-emerald-400 mt-1">
              {deltaS < 1e-4 ? 'Indistinguishable from standard QM' : deltaS < 0.01 ? 'Detectable in precision measurements' : 'Large deviation - non-physical regime'}
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Atomic Energy Table — live-computed BRT values */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Atomic Energy Levels (NIST vs BRT)</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">System</TableHead>
                <TableHead className="text-slate-400">NIST Energy (eV)</TableHead>
                <TableHead className="text-indigo-400">BRT (computed)</TableHead>
                <TableHead className="text-emerald-400">Difference</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {tableData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.element}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.nist}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.brt}</TableCell>
                  <TableCell className="font-mono text-emerald-300">{row.diff}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-slate-200">Consistency check:</strong> At &Delta;S &asymp; 0 (physically correct for atomic scales), BRT reproduces standard QM exactly. This is a necessary consistency requirement, not a prediction &mdash; any theory with &Delta;S &rarr; 0 recovers QM.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
