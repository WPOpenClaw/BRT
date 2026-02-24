import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, Scatter,
} from 'recharts';
import { sparcData, sparcRotationCurve, explanationTexts } from '../../data/datasets';

export default function GalaxiesTab() {
  const [deltaS, setDeltaS] = useState(0.15);
  const [couplingK, setCouplingK] = useState(0.65);

  const loadExample = () => {
    setDeltaS(0.15);
    setCouplingK(0.65);
  };

  const curveData = useMemo(() => {
    return sparcRotationCurve.map((d) => {
      const v_brt_calc = d.v_bar * (1 + couplingK * Math.exp(-deltaS));
      return {
        ...d,
        v_brt_demo: parseFloat(v_brt_calc.toFixed(1)),
      };
    });
  }, [deltaS, couplingK]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Galaxies</CardTitle>
            <Badge variant="secondary">Rotation Curves</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.galaxies}</p>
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
                  <span className="text-slate-400">Galactic &Delta;S</span>
                  <span className="font-mono text-slate-300">{deltaS.toFixed(3)}</span>
                </div>
                <Slider min={0.01} max={0.5} step={0.01} value={[deltaS]} onValueChange={([v]) => setDeltaS(v)} />
                <p className="text-[10px] text-slate-500">Low drift in galactic disk</p>
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Coupling k (R&middot;C)</span>
                  <span className="font-mono text-slate-300">{couplingK.toFixed(2)}</span>
                </div>
                <Slider min={0.1} max={2.0} step={0.05} value={[couplingK]} onValueChange={([v]) => setCouplingK(v)} />
                <p className="text-[10px] text-slate-500">Coherence coupling constant</p>
              </div>
              <p className="text-[10px] text-slate-500 mt-4">V_brt = V_bar &middot; (1 + k &middot; exp(-&Delta;S))</p>
            </div>

            <div className="md:col-span-2 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={curveData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="radius" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Radius (kpc)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Velocity (km/s)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Scatter dataKey="v_obs" name="Observed" fill="#e2e8f0" shape="circle" />
                  <Line type="monotone" dataKey="v_bar" name="Newtonian (Baryons)" stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                  <Line type="monotone" dataKey="v_brt_demo" name="BRT (No DM)" stroke="#818cf8" strokeWidth={3} dot={false} />
                  <Line type="monotone" dataKey="v_cdm" name="CDM Halo" stroke="#34d399" strokeWidth={2} strokeDasharray="3 3" dot={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* SPARC Data Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">SPARC Galaxy Comparison</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Galaxy</TableHead>
                <TableHead className="text-slate-400">M_bar (10&sup9; M&odot;)</TableHead>
                <TableHead className="text-slate-400">V_obs (flat)</TableHead>
                <TableHead className="text-slate-400">Newtonian</TableHead>
                <TableHead className="text-indigo-400">BRT (no DM)</TableHead>
                <TableHead className="text-slate-400">CDM Halo</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {sparcData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.galaxy}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.m_bar}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v_obs}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v_newton}</TableCell>
                  <TableCell className="font-mono font-semibold text-indigo-300">{row.v_brt}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v_cdm}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>
    </div>
  );
}
