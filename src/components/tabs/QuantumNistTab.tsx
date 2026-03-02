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

import atomicComparisonFallback from '../../data/python-results/atomic-comparison.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

export default function QuantumNistTab() {
  const { params, setParam, loadExample } = useParameters();
  const { data: atomicComparison } = usePipelineResult('atomic-comparison', atomicComparisonFallback);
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

      {/* Null-Model Comparison (from gap12 analysis) */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Null-Model Comparison (gap12 Analysis)</CardTitle>
            <DerivationBadge status="consistency-check" />
            <DataSourceBadge sourceId="nist_asd" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4">
            {atomicComparison.n_elements} NIST ionization energies (Z=1&ndash;118) fit against {atomicComparison.models.length} models: 3 BRT variants + {atomicComparison.models.length - 3} null models. Lower AIC/BIC = better.
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-400">#</TableHead>
                <TableHead className="text-slate-400">Model</TableHead>
                <TableHead className="text-slate-400">n_params</TableHead>
                <TableHead className="text-slate-400">RMSE (eV)</TableHead>
                <TableHead className="text-slate-400">&chi;&sup2;/dof</TableHead>
                <TableHead className="text-slate-400">AIC</TableHead>
                <TableHead className="text-slate-400">BIC</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {[...atomicComparison.models].sort((a, b) => a.aic - b.aic).map((model, i) => {
                const isBRT = model.name.includes('BRT');
                const isBest = i === 0;
                return (
                  <TableRow key={i} className={`border-slate-800 hover:bg-slate-800/50 ${isBest ? 'bg-emerald-950/20' : ''}`}>
                    <TableCell className="text-slate-500 text-sm">{i + 1}</TableCell>
                    <TableCell className={`font-medium text-sm ${isBRT ? 'text-indigo-300' : 'text-slate-200'}`}>{model.name}</TableCell>
                    <TableCell className="font-mono text-slate-300">{model.n_params}</TableCell>
                    <TableCell className="font-mono text-slate-300">{model.rmse.toFixed(2)}</TableCell>
                    <TableCell className="font-mono text-slate-300">{model.chi2_dof.toFixed(2)}</TableCell>
                    <TableCell className={`font-mono ${isBest ? 'text-emerald-400 font-semibold' : 'text-slate-300'}`}>{model.aic.toFixed(1)}</TableCell>
                    <TableCell className={`font-mono ${isBest ? 'text-emerald-400 font-semibold' : 'text-slate-300'}`}>{model.bic.toFixed(1)}</TableCell>
                  </TableRow>
                );
              })}
            </TableBody>
          </Table>

          {/* Periodic Structure Analysis */}
          <div className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-slate-800/50 rounded-lg p-4 border border-slate-700">
              <h4 className="text-sm font-medium text-slate-300 mb-2">Periodic Structure</h4>
              <p className="text-xs text-slate-400">
                Noble gas peaks: {atomicComparison.periodic_analysis.noble_gas_Z.join(', ')}
              </p>
              <p className="text-xs text-slate-400 mt-1">
                Alkali troughs: {atomicComparison.periodic_analysis.alkali_Z.join(', ')}
              </p>
              <p className="text-xs text-slate-400 mt-1">
                Peak/trough ratio: <span className="text-indigo-300 font-mono">{atomicComparison.periodic_analysis.peak_to_trough_ratio}</span>
              </p>
              <p className="text-xs text-slate-400 mt-1">
                Periodic models capture <span className="text-emerald-400 font-mono">{atomicComparison.periodic_analysis.periodic_accounts_for_pct}%</span> more variance than smooth models
              </p>
            </div>
            <div className="bg-slate-800/50 rounded-lg p-4 border border-slate-700">
              <h4 className="text-sm font-medium text-slate-300 mb-2">Verdict</h4>
              <div className={`inline-block px-2 py-1 rounded text-xs font-bold mb-2 ${
                atomicComparison.verdict.overall === 'FAIL' ? 'bg-amber-900/50 text-amber-400' :
                atomicComparison.verdict.overall === 'PASS' ? 'bg-emerald-900/50 text-emerald-400' :
                'bg-slate-700 text-slate-300'
              }`}>
                BRT at atomic scales: {atomicComparison.verdict.overall}
              </div>
              <p className="text-xs text-slate-400 mt-1">
                Best BRT: {atomicComparison.verdict.best_brt}
              </p>
              <p className="text-xs text-slate-400">
                Best null (same k): {atomicComparison.verdict.best_null_same_k}
              </p>
              <p className="text-xs text-slate-400">
                &Delta;AIC = {atomicComparison.verdict.delta_aic.toFixed(1)}, &Delta;BIC = {atomicComparison.verdict.delta_bic.toFixed(1)}
              </p>
            </div>
          </div>

          <div className="mt-4 p-4 bg-emerald-950/30 rounded-lg border border-emerald-800/30">
            <p className="text-sm text-emerald-300/80">
              <strong>Key finding:</strong> {atomicComparison.verdict.reason} This confirms that &Delta;S &rarr; 0 at atomic scales, which is exactly what BRT requires for consistency with QM.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
