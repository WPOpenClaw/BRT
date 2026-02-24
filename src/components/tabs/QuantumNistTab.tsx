import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
} from 'recharts';
import { atomicData, explanationTexts } from '../../data/datasets';

export default function QuantumNistTab() {
  const [deltaS, setDeltaS] = useState(1e-6);

  const loadExample = () => {
    setDeltaS(1e-6);
  };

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

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Quantum &amp; NIST</CardTitle>
            <Badge variant="secondary">Ionization Energies</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.quantumNist}</p>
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
                  <span className="text-slate-400">&Delta;S Magnitude</span>
                  <span className="font-mono text-slate-300">{deltaS.toExponential(1)}</span>
                </div>
                <Slider
                  min={-10}
                  max={-1}
                  step={0.1}
                  value={[Math.log10(deltaS)]}
                  onValueChange={([v]) => setDeltaS(Math.pow(10, v))}
                />
                <p className="text-[10px] text-slate-500">Laboratory: ~10&sup{-6}, BRT limit: &Delta;S &rarr; 0 recovers QM</p>
              </div>

              <div className="bg-slate-800 rounded-lg p-3 mt-4">
                <p className="text-xs text-slate-400 mb-2">At &Delta;S = {deltaS.toExponential(1)}:</p>
                <p className="text-xs text-slate-300">
                  BRT correction: {((1 - (1 - deltaS)) * 100).toExponential(2)}% deviation from NIST
                </p>
                <p className="text-xs text-emerald-400 mt-1">
                  {deltaS < 1e-4 ? 'Indistinguishable from standard QM' : deltaS < 0.01 ? 'Detectable in precision measurements' : 'Large deviation - non-physical regime'}
                </p>
              </div>
            </div>

            <div className="md:col-span-2 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={chartData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="name" tick={{ fill: '#94a3b8', fontSize: 9 }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: '|Energy| (eV)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Bar dataKey="nist" name="NIST" fill="#e2e8f0" />
                  <Bar dataKey="brt" name="BRT" fill="#818cf8" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* NIST Data Table */}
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
                <TableHead className="text-slate-400">BRT (&Delta;S = 10&sup{-6})</TableHead>
                <TableHead className="text-emerald-400">Difference (eV)</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {atomicData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-xs">{row.element}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.nist}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.brt}</TableCell>
                  <TableCell className="font-mono text-emerald-300">{row.diff}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-slate-200">Atomic Precision:</strong> BRT recovers standard quantum mechanics exactly at &Delta;S = 0.
              At realistic laboratory drift (&Delta;S &asymp; 10&sup{-6}), BRT matches NIST data to extreme precision for Hydrogen, Helium, and Lithium.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
