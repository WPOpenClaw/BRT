import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import {
  ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Line, ComposedChart,
} from 'recharts';
import { cosmologyData, sparcData, atomicData, clusterData, compactObjectData, dnaData, planckData } from '../../data/datasets';
import { linearRegression } from '../../utils/advancedCalculations';
import Papa from 'papaparse';
import { ChartTypeBadge } from '../ui/chart-type-badge';

function downloadCSV(data: any[], filename: string) {
  const csv = Papa.unparse(data);
  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
  const link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.download = filename;
  link.click();
  URL.revokeObjectURL(link.href);
}

const defaultRegression = { slope: 0, intercept: 0, rSquared: 0 };

export default function StatsExportsTab() {
  const brtRegression = useMemo(() => {
    const data = cosmologyData.map((d) => ({ x: d.z, y: d.dL_BRT_computed }));
    return linearRegression(data) ?? defaultRegression;
  }, []);

  const lcdmRegression = useMemo(() => {
    const data = cosmologyData.map((d) => ({ x: d.z, y: d.dL_LCDM_computed }));
    return linearRegression(data) ?? defaultRegression;
  }, []);

  const regressionChartData = useMemo(() => {
    return cosmologyData.map((d) => ({
      z: d.z,
      dL_BRT: d.dL_BRT_computed,
      dL_LCDM: d.dL_LCDM_computed,
      brt_fit: brtRegression.slope * d.z + brtRegression.intercept,
      lcdm_fit: lcdmRegression.slope * d.z + lcdmRegression.intercept,
    }));
  }, [brtRegression, lcdmRegression]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Stats &amp; Exports</CardTitle>
            <Badge variant="secondary">Regression &amp; Data</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">
            Side-by-side regression analysis for BRT vs &Lambda;CDM (z vs d_L). Export any dataset as CSV.
          </p>
        </CardContent>
      </Card>

      {/* What this analysis shows */}
      <Card className="bg-indigo-950/50 border-indigo-800/50">
        <CardHeader className="pb-2">
          <CardTitle className="text-base text-indigo-300">What this analysis shows</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">
            This analysis compares BRT and &Lambda;CDM luminosity distance predictions across high-redshift
            data (z&nbsp;=&nbsp;8.1&ndash;16.0). Both models show strong linear trends in this regime. BRT&rsquo;s bounded
            drift &Delta;S produces systematically larger d_L values, which reduces inferred galaxy masses
            at high z and addresses the JWST &ldquo;impossibly early galaxies&rdquo; tension.
          </p>
        </CardContent>
      </Card>

      {/* Regression Comparison */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base text-indigo-400">BRT Regression (z vs d_L)</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Slope:</span>
                <span className="font-mono text-slate-200">{brtRegression.slope.toFixed(4)}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Intercept:</span>
                <span className="font-mono text-slate-200">{brtRegression.intercept.toFixed(4)}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">R&sup2;:</span>
                <span className="font-mono text-emerald-400 font-bold">{brtRegression.rSquared.toFixed(6)}</span>
              </div>
              <div className="pt-3 border-t border-slate-700">
                <p className="text-xs text-slate-500 font-mono">
                  d_L = {brtRegression.slope.toFixed(2)}z + ({brtRegression.intercept.toFixed(2)})
                </p>
              </div>
            </div>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base text-rose-400">&Lambda;CDM Regression (z vs d_L)</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Slope:</span>
                <span className="font-mono text-slate-200">{lcdmRegression.slope.toFixed(4)}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Intercept:</span>
                <span className="font-mono text-slate-200">{lcdmRegression.intercept.toFixed(4)}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">R&sup2;:</span>
                <span className="font-mono text-emerald-400 font-bold">{lcdmRegression.rSquared.toFixed(6)}</span>
              </div>
              <div className="pt-3 border-t border-slate-700">
                <p className="text-xs text-slate-500 font-mono">
                  d_L = {lcdmRegression.slope.toFixed(4)}z + ({lcdmRegression.intercept.toFixed(4)})
                </p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Regression Chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">BRT vs &Lambda;CDM: Scatter + Regression</CardTitle>
            <ChartTypeBadge type="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={regressionChartData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Redshift (z)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'd_L', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Scatter dataKey="dL_BRT" name="BRT Data" fill="#818cf8" shape="circle" />
                <Scatter dataKey="dL_LCDM" name="\u039bCDM Data" fill="#f87171" shape="diamond" />
                <Line type="monotone" dataKey="brt_fit" name="BRT Fit" stroke="#818cf8" strokeWidth={1} strokeDasharray="5 5" dot={false} />
                <Line type="monotone" dataKey="lcdm_fit" name="\u039bCDM Fit" stroke="#f87171" strokeWidth={1} strokeDasharray="5 5" dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {/* Export Buttons */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Export Datasets</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            <Button variant="outline" size="sm" onClick={() => downloadCSV(cosmologyData, 'brt_cosmology.csv')}>
              Cosmology Data
            </Button>
            <Button variant="outline" size="sm" onClick={() => downloadCSV(sparcData, 'brt_sparc_galaxies.csv')}>
              SPARC Galaxies
            </Button>
            <Button variant="outline" size="sm" onClick={() => downloadCSV(atomicData, 'brt_nist_atomic.csv')}>
              NIST Atomic
            </Button>
            <Button variant="outline" size="sm" onClick={() => downloadCSV(clusterData, 'brt_clusters.csv')}>
              Cluster Data
            </Button>
            <Button variant="outline" size="sm" onClick={() => downloadCSV(compactObjectData, 'brt_compact_objects.csv')}>
              Compact Objects
            </Button>
            <Button variant="outline" size="sm" onClick={() => downloadCSV(dnaData, 'brt_dna_evolution.csv')}>
              DNA Evolution
            </Button>
            <Button variant="outline" size="sm" onClick={() => downloadCSV(planckData, 'brt_planck_collapse.csv')}>
              Planck Collapse
            </Button>
            <Button variant="outline" size="sm" onClick={() => {
              const allData = {
                cosmology: cosmologyData,
                galaxies: sparcData,
                atomic: atomicData,
                clusters: clusterData,
                compact: compactObjectData,
                dna: dnaData,
                planck: planckData,
              };
              const blob = new Blob([JSON.stringify(allData, null, 2)], { type: 'application/json' });
              const link = document.createElement('a');
              link.href = URL.createObjectURL(blob);
              link.download = 'brt_all_datasets.json';
              link.click();
              URL.revokeObjectURL(link.href);
            }}>
              All (JSON)
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
