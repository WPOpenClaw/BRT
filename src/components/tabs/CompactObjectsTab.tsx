import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
} from 'recharts';
import { compactObjectData, explanationTexts } from '../../data/datasets';

export default function CompactObjectsTab() {
  const [deltaSCore, setDeltaSCore] = useState(0.001);
  const [pressureFactor, setPressureFactor] = useState(1.0);

  const loadExample = () => {
    setDeltaSCore(0.001);
    setPressureFactor(1.0);
  };

  const chartData = useMemo(() => {
    return compactObjectData.map((d) => ({
      name: d.name.replace('PSR ', ''),
      observed: d.radius_obs_km,
      standard: d.radius_std_km,
      brt: parseFloat((d.radius_std_km * (1 + pressureFactor / (1 + deltaSCore * 1000))).toFixed(2)),
    }));
  }, [deltaSCore, pressureFactor]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Compact Objects</CardTitle>
            <Badge variant="secondary">Neutron Stars</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.compactObjects}</p>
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
                  <span className="text-slate-400">Core &Delta;S</span>
                  <span className="font-mono text-slate-300">{deltaSCore.toFixed(4)}</span>
                </div>
                <Slider min={0.0001} max={0.01} step={0.0001} value={[deltaSCore]} onValueChange={([v]) => setDeltaSCore(v)} />
                <p className="text-[10px] text-slate-500">&Delta;S &rarr; 0 in neutron star core</p>
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">BRT Pressure Factor</span>
                  <span className="font-mono text-slate-300">{pressureFactor.toFixed(2)}</span>
                </div>
                <Slider min={0.1} max={3.0} step={0.1} value={[pressureFactor]} onValueChange={([v]) => setPressureFactor(v)} />
                <p className="text-[10px] text-slate-500">Effective pressure enhancement from bounded drift</p>
              </div>

              <div className="bg-slate-800 rounded-lg p-3 mt-4">
                <p className="text-xs text-slate-400 mb-2">BRT Enhancement:</p>
                <p className="text-sm font-mono text-indigo-300">
                  R_BRT = R_std &times; (1 + P / (1 + &Delta;S&times;10&sup3;))
                </p>
              </div>
            </div>

            <div className="md:col-span-2 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={chartData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="name" tick={{ fill: '#94a3b8', fontSize: 10 }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Radius (km)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} domain={[8, 16]} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Bar dataKey="observed" name="NICER Observed" fill="#e2e8f0" />
                  <Bar dataKey="standard" name="Standard EoS" fill="#f87171" />
                  <Bar dataKey="brt" name="BRT Predicted" fill="#818cf8" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Data Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">NICER Neutron Star Observations</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Pulsar</TableHead>
                <TableHead className="text-slate-400">Mass (M&odot;)</TableHead>
                <TableHead className="text-slate-400">R_obs (km)</TableHead>
                <TableHead className="text-slate-400">R_std (km)</TableHead>
                <TableHead className="text-indigo-400">R_BRT (km)</TableHead>
                <TableHead className="text-slate-400">&Delta;S Core</TableHead>
                <TableHead className="text-slate-400">EoS</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {compactObjectData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-xs">{row.name}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.mass_solar}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.radius_obs_km}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.radius_std_km}</TableCell>
                  <TableCell className="font-mono font-semibold text-indigo-300">{row.radius_brt_km}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS_core}</TableCell>
                  <TableCell className="text-slate-300">{row.eos}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>
    </div>
  );
}
