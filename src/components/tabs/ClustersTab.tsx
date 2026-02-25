import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
} from 'recharts';
import { clusterData, explanationTexts } from '../../data/datasets';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

export default function ClustersTab() {
  const { params, setParam, loadExample } = useParameters();
  const gasDisruption = params.gasDisruption;
  const galaxyRetention = params.galaxyRetention;

  const chartData = useMemo(() => {
    return clusterData.map((c) => ({
      name: c.cluster.split('(')[1]?.replace(')', '') || c.cluster.substring(0, 12),
      gasOffset: c.gasOffset_kpc,
      galaxyOffset: c.galaxyOffset_kpc,
    }));
  }, []);

  const demoData = useMemo(() => {
    const gasResponse = 1 / (1 + gasDisruption);
    const galaxyResponse = 1 / (1 + galaxyRetention);
    return [
      { component: 'Gas', drift: gasDisruption, response: parseFloat(gasResponse.toFixed(3)) },
      { component: 'Galaxies', drift: galaxyRetention, response: parseFloat(galaxyResponse.toFixed(3)) },
    ];
  }, [gasDisruption, galaxyRetention]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Clusters</CardTitle>
            <Badge variant="secondary">Collision Dynamics</Badge>
            <DerivationBadge status="phenomenological" />
            <DataSourceBadge sourceId="bullet_cluster" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">{explanationTexts.clusters}</p>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('clusters')}>
        <ParamSlider label="Gas ΔS (shocked)" value={gasDisruption} min={0.1} max={0.95} step={0.01} format={(v) => v.toFixed(2)} onChange={(v) => setParam('gasDisruption', v)} description="Phenomenological disruption level" />
        <ParamSlider label="Galaxy ΔS (retained)" value={galaxyRetention} min={0.01} max={0.5} step={0.01} format={(v) => v.toFixed(2)} onChange={(v) => setParam('galaxyRetention', v)} description="Phenomenological retention level" />
      </GuidedDemo>

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Gas vs Galaxy Offsets</CardTitle>
            <ChartTypeBadge type="observational" />
            <DataSourceBadge sourceId="bullet_cluster" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="name" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Offset (kpc)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Bar dataKey="gasOffset" name="Gas Offset (kpc)" fill="#f87171" />
                <Bar dataKey="galaxyOffset" name="Galaxy Offset (kpc)" fill="#818cf8" />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="bg-slate-800 rounded-lg p-3 mt-4 space-y-2">
            {demoData.map((d) => (
              <div key={d.component} className="flex justify-between text-sm">
                <span className="text-slate-400">{d.component} grav. response:</span>
                <span className="font-mono text-slate-200">{d.response}</span>
              </div>
            ))}
            <div className="text-xs text-slate-500 mt-2 pt-2 border-t border-slate-700">
              Ratio: {(demoData[1].response / demoData[0].response).toFixed(2)}x (galaxies feel {((demoData[1].response / demoData[0].response - 1) * 100).toFixed(0)}% stronger gravity)
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Cluster Collision Data — observational only */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Cluster Collision Data</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Cluster</TableHead>
                <TableHead className="text-slate-400">Gas Offset (kpc)</TableHead>
                <TableHead className="text-slate-400">Galaxy Offset (kpc)</TableHead>
                <TableHead className="text-slate-400">Lensing Peak</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {clusterData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.cluster}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.gasOffset_kpc}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.galaxyOffset_kpc}</TableCell>
                  <TableCell className="text-slate-300">{row.lensingPeak}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <div className="mt-3 p-3 bg-amber-950/30 rounded-lg border border-amber-800/30">
            <p className="text-sm text-amber-300/80">
              <strong>Note:</strong> BRT does not derive cluster &Delta;S from cosmological parameters. The disruption model shown here is phenomenological &mdash; gas and galaxy drift values are free parameters explored via sliders above.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
