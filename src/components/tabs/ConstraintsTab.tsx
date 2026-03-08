import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip,
  Legend, ResponsiveContainer, Cell, ReferenceLine,
} from 'recharts';
import { explanationTexts } from '../../data/datasets';
import { DataSourceBadge } from '../ui/data-source-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';

import constraintDataFallback from '../../data/python-results/constraint-contours.json';
import mcmcDataFallback from '../../data/python-results/mcmc-summary.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

// Color scale for delta-chi2 values
function chi2Color(val: number): string {
  if (val < 2.30) return '#818cf8';   // indigo — 1sigma allowed
  if (val < 6.18) return '#60a5fa';   // blue — 2sigma allowed
  if (val < 20)   return '#fbbf24';   // amber — marginal
  return '#475569';                     // slate — excluded
}

export default function ConstraintsTab() {
  const { params } = useParameters();
  const currentAlpha = params.alpha;
  const currentBeta = params.beta;
  const { data: constraintData } = usePipelineResult('constraint-contours', constraintDataFallback);
  const { data: mcmcData } = usePipelineResult('mcmc-summary', mcmcDataFallback);

  // Build scatter data for contour heatmap (subsample for performance)
  const contourData = useMemo(() => {
    const { alphas, betas, delta_chi2 } = constraintData.grid;
    const points: { alpha: number; beta: number; dchi2: number }[] = [];
    // Sample every 2nd point for performance (50x50 = 2500 points)
    for (let i = 0; i < alphas.length; i += 2) {
      for (let j = 0; j < betas.length; j += 2) {
        const dchi2 = delta_chi2[i][j];
        if (dchi2 < 50) {
          points.push({ alpha: alphas[i], beta: betas[j], dchi2 });
        }
      }
    }
    return points;
  }, []);

  // 1sigma and 2sigma boundary polygons
  const contour1s = useMemo(() => {
    const { lower, upper } = constraintData.contours['1sigma'];
    return [
      ...lower.map(([b, a]: [number, number]) => ({ beta: b, alpha: a })),
      ...([...upper].reverse()).map(([b, a]: [number, number]) => ({ beta: b, alpha: a })),
    ];
  }, []);

  const contour2s = useMemo(() => {
    const { lower, upper } = constraintData.contours['2sigma'];
    return [
      ...lower.map(([b, a]: [number, number]) => ({ beta: b, alpha: a })),
      ...([...upper].reverse()).map(([b, a]: [number, number]) => ({ beta: b, alpha: a })),
    ];
  }, []);

  // MCMC scatter
  const posteriorScatter = useMemo(() => {
    return mcmcData.scatter.alpha.map((a: number, i: number) => ({
      alpha: a, beta: mcmcData.scatter.beta[i],
    }));
  }, []);

  // Current slider position
  const sliderPos = [{ alpha: currentAlpha, beta: currentBeta }];

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Parameter Constraints &amp; MCMC</CardTitle>
            <Badge variant="secondary">57 data points</Badge>
            <DerivationBadge status="derived" />
            <DataSourceBadge sourceId="pantheon_shoes" />
            <DataSourceBadge sourceId="desi_dr2" />
            <DataSourceBadge sourceId="cosmic_chronometers" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.constraints}</p>
        </CardContent>
      </Card>

      {/* Key Finding */}
      <Card className="bg-emerald-950/30 border-emerald-800/30">
        <CardContent className="pt-6">
          <p className="text-base text-emerald-300 text-center font-semibold">
            BRT statistically indistinguishable from &Lambda;CDM:
            &Delta;&chi;&sup2; = +0.40 &lt; 2.30 threshold (68% CL, 2 dof)
          </p>
        </CardContent>
      </Card>

      {/* Chi-squared comparison table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">&chi;&sup2; Comparison: BRT vs &Lambda;CDM</CardTitle>
            <Badge variant="outline" className="text-slate-400 border-slate-600">Fiducial &alpha;=0.03, &beta;=0.5</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Model</TableHead>
                <TableHead className="text-slate-400">CC (30)</TableHead>
                <TableHead className="text-slate-400">DESI (7)</TableHead>
                <TableHead className="text-slate-400">Pantheon+ (20)</TableHead>
                <TableHead className="text-slate-400">Total &chi;&sup2;</TableHead>
                <TableHead className="text-slate-400">&Delta;&chi;&sup2;</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              <TableRow className="border-slate-800 hover:bg-slate-800/50">
                <TableCell className="font-medium text-slate-200">&Lambda;CDM</TableCell>
                <TableCell className="font-mono text-slate-300">{mcmcData.chi_squared.lcdm_breakdown.cc.toFixed(2)}</TableCell>
                <TableCell className="font-mono text-slate-300">{mcmcData.chi_squared.lcdm_breakdown.desi.toFixed(2)}</TableCell>
                <TableCell className="font-mono text-slate-300">{mcmcData.chi_squared.lcdm_breakdown.pantheon.toFixed(2)}</TableCell>
                <TableCell className="font-mono text-slate-200 font-semibold">{mcmcData.chi_squared.lcdm_total.toFixed(2)}</TableCell>
                <TableCell className="font-mono text-slate-500">baseline</TableCell>
              </TableRow>
              <TableRow className="border-slate-800 hover:bg-slate-800/50">
                <TableCell className="font-medium text-indigo-300">BRT</TableCell>
                <TableCell className="font-mono text-indigo-300">{mcmcData.chi_squared.breakdown.cc.toFixed(2)}</TableCell>
                <TableCell className="font-mono text-indigo-300">{mcmcData.chi_squared.breakdown.desi.toFixed(2)}</TableCell>
                <TableCell className="font-mono text-indigo-300">{mcmcData.chi_squared.breakdown.pantheon.toFixed(2)}</TableCell>
                <TableCell className="font-mono text-indigo-200 font-semibold">{mcmcData.chi_squared.brt_total.toFixed(2)}</TableCell>
                <TableCell className="font-mono text-emerald-400">+{mcmcData.chi_squared.delta_chi2.toFixed(3)}</TableCell>
              </TableRow>
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-3">
            Data: 30 cosmic chronometers + 7 DESI DR2 BAO + 20 Pantheon+ bins (1580 SNe Ia).
            Threshold for 68% CL with 2 parameters: &Delta;&chi;&sup2; &lt; 2.30.
          </p>
        </CardContent>
      </Card>

      {/* Constraint Contour Plot + MCMC Posterior */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Chi-squared contour */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <div className="flex items-center gap-3">
              <CardTitle className="text-base">&Delta;&chi;&sup2; Contour: (&alpha;, &beta;) Space</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <div className="h-80">
              <ResponsiveContainer width="100%" height="100%">
                <ScatterChart margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis
                    dataKey="beta" type="number" name="β"
                    domain={[0, 2.1]}
                    tick={{ fill: '#94a3b8', fontSize: 12 }}
                    label={{ value: 'β (drift saturation)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 12 } }}
                  />
                  <YAxis
                    dataKey="alpha" type="number" name="α"
                    domain={[0, 0.105]}
                    tick={{ fill: '#94a3b8', fontSize: 12 }}
                    label={{ value: 'α (drift scale)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 12 } }}
                  />
                  <Tooltip
                    contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }}
                    formatter={(value: number, name: string) => {
                      if (name === 'Δχ²') return [value.toFixed(2), 'Δχ²'];
                      return [value.toFixed(4), name];
                    }}
                  />
                  {/* Heatmap points */}
                  <Scatter name="Δχ²" data={contourData} dataKey="alpha">
                    {contourData.map((entry, i) => (
                      <Cell key={i} fill={chi2Color(entry.dchi2)} fillOpacity={0.7} r={2} />
                    ))}
                  </Scatter>
                  {/* Current slider position */}
                  <Scatter name="Current (slider)" data={sliderPos} dataKey="alpha"
                    fill="#f43f5e" shape="cross" legendType="cross">
                    {sliderPos.map((_, i) => (
                      <Cell key={i} fill="#f43f5e" r={8} />
                    ))}
                  </Scatter>
                </ScatterChart>
              </ResponsiveContainer>
            </div>
            <div className="flex gap-4 mt-2 text-xs text-slate-500 justify-center">
              <span><span className="inline-block w-3 h-3 rounded-sm bg-indigo-400 mr-1" />1&sigma; (&lt;2.30)</span>
              <span><span className="inline-block w-3 h-3 rounded-sm bg-blue-400 mr-1" />2&sigma; (&lt;6.18)</span>
              <span><span className="inline-block w-3 h-3 rounded-sm bg-amber-400 mr-1" />Marginal</span>
              <span><span className="inline-block w-3 h-3 rounded-sm bg-slate-600 mr-1" />Excluded</span>
            </div>
          </CardContent>
        </Card>

        {/* MCMC Posterior Scatter */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <div className="flex items-center gap-3">
              <CardTitle className="text-base">MCMC Posterior (emcee, 128K samples)</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <div className="h-80">
              <ResponsiveContainer width="100%" height="100%">
                <ScatterChart margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis
                    dataKey="beta" type="number" name="β"
                    domain={[0, 2.1]}
                    tick={{ fill: '#94a3b8', fontSize: 12 }}
                    label={{ value: 'β', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 12 } }}
                  />
                  <YAxis
                    dataKey="alpha" type="number" name="α"
                    domain={[0, 0.105]}
                    tick={{ fill: '#94a3b8', fontSize: 12 }}
                    label={{ value: 'α', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 12 } }}
                  />
                  <Tooltip
                    contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }}
                  />
                  {/* Posterior samples */}
                  <Scatter name="Posterior samples" data={posteriorScatter} fill="#818cf8" fillOpacity={0.4} r={2} />
                  {/* Median */}
                  <ReferenceLine
                    x={mcmcData.posterior.beta.median}
                    stroke="#34d399" strokeDasharray="5 5" strokeWidth={1}
                  />
                  <ReferenceLine
                    y={mcmcData.posterior.alpha.median}
                    stroke="#34d399" strokeDasharray="5 5" strokeWidth={1}
                  />
                  {/* Current slider */}
                  <Scatter name="Current (slider)" data={sliderPos} dataKey="alpha"
                    fill="#f43f5e" shape="cross">
                    {sliderPos.map((_, i) => (
                      <Cell key={i} fill="#f43f5e" r={8} />
                    ))}
                  </Scatter>
                </ScatterChart>
              </ResponsiveContainer>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* MCMC Results Summary */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">MCMC Posterior Summary</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <Table>
                <TableHeader>
                  <TableRow className="border-slate-700">
                    <TableHead className="text-slate-400">Parameter</TableHead>
                    <TableHead className="text-slate-400">Median</TableHead>
                    <TableHead className="text-slate-400">68% CI</TableHead>
                    <TableHead className="text-slate-400">95% CI</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  <TableRow className="border-slate-800">
                    <TableCell className="font-medium text-slate-200">&alpha; (drift scale)</TableCell>
                    <TableCell className="font-mono text-indigo-300">{mcmcData.posterior.alpha.median}</TableCell>
                    <TableCell className="font-mono text-slate-300">[{mcmcData.posterior.alpha.ci68[0]}, {mcmcData.posterior.alpha.ci68[1]}]</TableCell>
                    <TableCell className="font-mono text-slate-400">[{mcmcData.posterior.alpha.ci95[0]}, {mcmcData.posterior.alpha.ci95[1]}]</TableCell>
                  </TableRow>
                  <TableRow className="border-slate-800">
                    <TableCell className="font-medium text-slate-200">&beta; (saturation)</TableCell>
                    <TableCell className="font-mono text-indigo-300">{mcmcData.posterior.beta.median}</TableCell>
                    <TableCell className="font-mono text-slate-300">[{mcmcData.posterior.beta.ci68[0]}, {mcmcData.posterior.beta.ci68[1]}]</TableCell>
                    <TableCell className="font-mono text-slate-400">[{mcmcData.posterior.beta.ci95[0]}, {mcmcData.posterior.beta.ci95[1]}]</TableCell>
                  </TableRow>
                </TableBody>
              </Table>
            </div>
            <div className="space-y-3 text-sm">
              <div className="flex justify-between text-slate-300">
                <span>Correlation corr(&alpha;, &beta;):</span>
                <span className="font-mono text-indigo-300">{mcmcData.posterior.correlation}</span>
              </div>
              <div className="flex justify-between text-slate-300">
                <span>&Delta;S(z=12) at median:</span>
                <span className="font-mono text-indigo-300">{mcmcData.derived.deltaS_z12}</span>
              </div>
              <div className="flex justify-between text-slate-300">
                <span>Saturation &alpha;/&beta;:</span>
                <span className="font-mono text-indigo-300">{mcmcData.derived.saturation}</span>
              </div>
              <div className="flex justify-between text-slate-300">
                <span>Samples (effective):</span>
                <span className="font-mono text-slate-400">{mcmcData.mcmc_settings.total_samples.toLocaleString()} (~{mcmcData.mcmc_settings.effective_samples.toLocaleString()})</span>
              </div>
              <div className="flex justify-between text-slate-300">
                <span>JWST prior:</span>
                <span className="font-mono text-amber-400">{mcmcData.mcmc_settings.jwst_prior ? 'ON' : 'OFF'} (Gaussian on &Delta;S(12))</span>
              </div>
            </div>
          </div>

          <div className="mt-4 p-3 bg-sky-950/30 rounded-lg border border-sky-800/30">
            <p className="text-xs text-sky-300/80">
              <strong>Note:</strong> The scatter plot shows 500 samples from a synthetic 2D Gaussian matching the MCMC posterior
              (median + covariance). Full MCMC chains (128K samples) are available in the gap6_emcee.py analysis script.
              The green dashed crosshairs show the posterior median; the red marker shows your current slider position.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Best-fit details */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Best-Fit &amp; Data Sources</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h4 className="text-sm font-medium text-slate-400 mb-4">Best-Fit Point (maximum likelihood)</h4>
              <Table>
                <TableBody>
                  <TableRow className="border-slate-800">
                    <TableCell className="text-slate-300">&alpha;</TableCell>
                    <TableCell className="font-mono text-indigo-300">{mcmcData.best_fit.alpha}</TableCell>
                  </TableRow>
                  <TableRow className="border-slate-800">
                    <TableCell className="text-slate-300">&beta;</TableCell>
                    <TableCell className="font-mono text-indigo-300">{mcmcData.best_fit.beta}</TableCell>
                  </TableRow>
                  <TableRow className="border-slate-800">
                    <TableCell className="text-slate-300">&chi;&sup2;</TableCell>
                    <TableCell className="font-mono text-slate-300">{mcmcData.best_fit.chi2}</TableCell>
                  </TableRow>
                </TableBody>
              </Table>
            </div>
            <div>
              <h4 className="text-sm font-medium text-slate-400 mb-4">Data Breakdown</h4>
              <Table>
                <TableBody>
                  <TableRow className="border-slate-800">
                    <TableCell className="text-slate-300">Cosmic chronometers</TableCell>
                    <TableCell className="font-mono text-slate-400">{mcmcData.data_summary.n_cc} points</TableCell>
                  </TableRow>
                  <TableRow className="border-slate-800">
                    <TableCell className="text-slate-300">DESI DR2 BAO</TableCell>
                    <TableCell className="font-mono text-slate-400">{mcmcData.data_summary.n_desi} points</TableCell>
                  </TableRow>
                  <TableRow className="border-slate-800">
                    <TableCell className="text-slate-300">Pantheon+ (binned)</TableCell>
                    <TableCell className="font-mono text-slate-400">{mcmcData.data_summary.n_pantheon_bins} bins ({mcmcData.data_summary.n_pantheon_sne} SNe)</TableCell>
                  </TableRow>
                  <TableRow className="border-slate-800">
                    <TableCell className="text-slate-300 font-semibold">Total</TableCell>
                    <TableCell className="font-mono text-slate-200 font-semibold">{mcmcData.data_summary.n_total} points</TableCell>
                  </TableRow>
                </TableBody>
              </Table>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
