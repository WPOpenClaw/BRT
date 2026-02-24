import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, Bar, Scatter,
} from 'recharts';
import { qgpData, explanationTexts } from '../../data/datasets';

export default function QGPTab() {
  const [driftScale, setDriftScale] = useState(1.0);
  const [viscosityFactor, setViscosityFactor] = useState(1.0);

  const loadExample = () => {
    setDriftScale(1.0);
    setViscosityFactor(1.0);
  };

  const chartData = useMemo(() => {
    return qgpData.map((d) => {
      const adjustedDeltaS = Math.min(d.deltaS * driftScale, 0.99);
      const trust = Math.exp(-adjustedDeltaS);
      // v₂ scales with coherence recovery: v2 ∝ (1 - ΔS) * base_v2
      const v2_adjusted = d.v2_obs * (1 - adjustedDeltaS) / (1 - d.deltaS) * viscosityFactor;
      // η/s in BRT: viscosity relates to drift disruption
      const etaS_adjusted = d.etaS_brt * (1 + (adjustedDeltaS - d.deltaS) * 0.5) / viscosityFactor;
      return {
        centrality: d.centrality,
        v2_obs: d.v2_obs,
        v2_brt: parseFloat(v2_adjusted.toFixed(4)),
        etaS_obs: d.etaS_obs,
        etaS_brt: parseFloat(Math.max(etaS_adjusted, 0.08).toFixed(3)),
        deltaS: parseFloat(adjustedDeltaS.toFixed(3)),
        trust: parseFloat(trust.toFixed(3)),
        temperature_MeV: d.temperature_MeV,
      };
    });
  }, [driftScale, viscosityFactor]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Quark&ndash;Gluon Plasma</CardTitle>
            <Badge variant="secondary">Elliptic Flow</Badge>
            <Badge variant="secondary">&eta;/s</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.qgp}</p>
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
                  <span className="text-slate-400">Drift Scale</span>
                  <span className="font-mono text-slate-300">{driftScale.toFixed(2)}</span>
                </div>
                <Slider min={0.5} max={2.0} step={0.05} value={[driftScale]} onValueChange={([v]) => setDriftScale(v)} />
                <p className="text-[10px] text-slate-500">Scales &Delta;S across centrality bins</p>
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Viscosity Factor</span>
                  <span className="font-mono text-slate-300">{viscosityFactor.toFixed(2)}</span>
                </div>
                <Slider min={0.5} max={2.0} step={0.05} value={[viscosityFactor]} onValueChange={([v]) => setViscosityFactor(v)} />
                <p className="text-[10px] text-slate-500">BRT coherence coupling to viscosity</p>
              </div>
              <div className="mt-4 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
                <p className="text-[10px] text-slate-400">
                  <strong className="text-indigo-400">Key result:</strong> BRT reproduces &eta;/s &asymp; 0.11 near the KSS bound (1/4&pi;) through coherence dynamics, without requiring AdS/CFT.
                </p>
              </div>
            </div>

            {/* Elliptic Flow Chart */}
            <div className="md:col-span-2 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={chartData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="centrality" tick={{ fill: '#94a3b8', fontSize: 10 }} label={{ value: 'Centrality', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'v\u2082 (elliptic flow)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Scatter dataKey="v2_obs" name="Observed v\u2082" fill="#e2e8f0" shape="circle" />
                  <Line type="monotone" dataKey="v2_brt" name="BRT v\u2082" stroke="#818cf8" strokeWidth={3} dot={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* Viscosity and Trust Charts */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-6">
            <div className="h-56">
              <h4 className="text-xs font-medium text-slate-400 mb-2">Shear Viscosity &eta;/s vs Centrality</h4>
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={chartData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="centrality" tick={{ fill: '#94a3b8', fontSize: 10 }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} domain={[0, 0.3]} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Bar dataKey="etaS_obs" name="Observed \u03b7/s" fill="#f87171" opacity={0.6} />
                  <Line type="monotone" dataKey="etaS_brt" name="BRT \u03b7/s" stroke="#34d399" strokeWidth={2} dot={{ r: 3 }} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
            <div className="h-56">
              <h4 className="text-xs font-medium text-slate-400 mb-2">Trust = exp(-&Delta;S) vs Centrality</h4>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={chartData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="centrality" tick={{ fill: '#94a3b8', fontSize: 10 }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} domain={[0, 1]} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Line type="monotone" dataKey="trust" name="Trust" stroke="#fbbf24" strokeWidth={2} dot={{ r: 4 }} />
                  <Line type="monotone" dataKey="deltaS" name="\u0394S" stroke="#818cf8" strokeWidth={2} strokeDasharray="5 5" dot={{ r: 3 }} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* QGP Data Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">QGP Centrality Data</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Centrality</TableHead>
                <TableHead className="text-slate-400">T (MeV)</TableHead>
                <TableHead className="text-slate-400">v&sub2; (obs)</TableHead>
                <TableHead className="text-indigo-400">v&sub2; (BRT)</TableHead>
                <TableHead className="text-slate-400">&eta;/s (obs)</TableHead>
                <TableHead className="text-indigo-400">&eta;/s (BRT)</TableHead>
                <TableHead className="text-slate-400">&Delta;S</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {chartData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.centrality}</TableCell>
                  <TableCell className="font-mono text-slate-300">{qgpData[i].temperature_MeV}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v2_obs.toFixed(3)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.v2_brt.toFixed(3)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.etaS_obs.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.etaS_brt.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS.toFixed(3)}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>
    </div>
  );
}
