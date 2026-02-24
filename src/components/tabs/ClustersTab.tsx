import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
} from 'recharts';
import { clusterData, explanationTexts } from '../../data/datasets';

export default function ClustersTab() {
  const [gasDisruption, setGasDisruption] = useState(0.65);
  const [galaxyRetention, setGalaxyRetention] = useState(0.10);

  const loadExample = () => {
    setGasDisruption(0.65);
    setGalaxyRetention(0.10);
  };

  const chartData = useMemo(() => {
    return clusterData.map((c) => ({
      name: c.cluster.split('(')[1]?.replace(')', '') || c.cluster.substring(0, 12),
      gasOffset: c.gasOffset_kpc,
      galaxyOffset: c.galaxyOffset_kpc,
      deltaS_gas: c.deltaS_gas,
      deltaS_galaxy: c.deltaS_galaxy,
    }));
  }, []);

  const demoData = useMemo(() => {
    const gasResponse = 1 / (1 + gasDisruption);
    const galaxyResponse = 1 / (1 + galaxyRetention);
    return [
      { component: 'Gas', drift: gasDisruption, response: parseFloat(gasResponse.toFixed(3)), offset: parseFloat((gasDisruption * 800).toFixed(0)) },
      { component: 'Galaxies', drift: galaxyRetention, response: parseFloat(galaxyResponse.toFixed(3)), offset: parseFloat((galaxyRetention * 800).toFixed(0)) },
    ];
  }, [gasDisruption, galaxyRetention]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Clusters</CardTitle>
            <Badge variant="secondary">Collision Dynamics</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.clusters}</p>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle className="text-base">Guided Demo</CardTitle>
            <Button variant="outline" size="sm" onClick={loadExample}>Load Example</Button>
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="space-y-4">
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Gas &Delta;S (shocked)</span>
                  <span className="font-mono text-slate-300">{gasDisruption.toFixed(2)}</span>
                </div>
                <Slider min={0.1} max={0.95} step={0.01} value={[gasDisruption]} onValueChange={([v]) => setGasDisruption(v)} />
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Galaxy &Delta;S (retained)</span>
                  <span className="font-mono text-slate-300">{galaxyRetention.toFixed(2)}</span>
                </div>
                <Slider min={0.01} max={0.5} step={0.01} value={[galaxyRetention]} onValueChange={([v]) => setGalaxyRetention(v)} />
              </div>

              <div className="bg-slate-800 rounded-lg p-3 mt-4 space-y-2">
                {demoData.map((d) => (
                  <div key={d.component} className="flex justify-between text-xs">
                    <span className="text-slate-400">{d.component} grav. response:</span>
                    <span className="font-mono text-slate-200">{d.response}</span>
                  </div>
                ))}
                <div className="text-[10px] text-slate-500 mt-2 pt-2 border-t border-slate-700">
                  Ratio: {(demoData[1].response / demoData[0].response).toFixed(2)}x (galaxies feel {((demoData[1].response / demoData[0].response - 1) * 100).toFixed(0)}% stronger gravity)
                </div>
              </div>
            </div>

            <div className="md:col-span-2 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={chartData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="name" tick={{ fill: '#94a3b8', fontSize: 10 }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Offset (kpc)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Bar dataKey="gasOffset" name="Gas Offset (kpc)" fill="#f87171" />
                  <Bar dataKey="galaxyOffset" name="Galaxy Offset (kpc)" fill="#818cf8" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Cluster Data Table */}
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
                <TableHead className="text-slate-400">&Delta;S Gas</TableHead>
                <TableHead className="text-slate-400">&Delta;S Galaxy</TableHead>
                <TableHead className="text-indigo-400">Coherence Ratio</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {clusterData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-xs">{row.cluster}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.gasOffset_kpc}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.galaxyOffset_kpc}</TableCell>
                  <TableCell className="text-slate-300">{row.lensingPeak}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS_gas}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS_galaxy}</TableCell>
                  <TableCell className="font-mono font-semibold text-indigo-300">{row.coherence_ratio.toFixed(1)}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>
    </div>
  );
}
