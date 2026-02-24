import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart,
} from 'recharts';
import { planckData, explanationTexts } from '../../data/datasets';
import { calculateCoherenceSectorMass, calculateTrust } from '../../utils/calculations';

export default function CollapseTab() {
  const [maxDensity, setMaxDensity] = useState(1.0);
  const [boundingFactor, setBoundingFactor] = useState(0.995);

  const loadExample = () => {
    setMaxDensity(1.0);
    setBoundingFactor(0.995);
  };

  const simData = useMemo(() => {
    const points = [];
    for (let i = 0; i <= 50; i++) {
      const density = (i / 50) * maxDensity;
      const deltaS = boundingFactor * (1 - Math.exp(-3 * density));
      const Tc = 1 + (density * 200) / (1 + density * 5) * (1 / (1 - deltaS + 0.005));
      const Ce = 2.0 + Math.log(1 + density * 5) * (1 - deltaS * 0.3);
      points.push({
        density: parseFloat(density.toFixed(3)),
        deltaS: parseFloat(deltaS.toFixed(4)),
        Tc: parseFloat(Math.min(Tc, 500).toFixed(1)),
        Ce: parseFloat(Ce.toFixed(3)),
      });
    }
    return points;
  }, [maxDensity, boundingFactor]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Collapse</CardTitle>
            <Badge variant="secondary">Singularity Prevention</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.collapse}</p>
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
                  <span className="text-slate-400">Max Density (&rho;/&rho;_P)</span>
                  <span className="font-mono text-slate-300">{maxDensity.toFixed(2)}</span>
                </div>
                <Slider min={0.1} max={2.0} step={0.05} value={[maxDensity]} onValueChange={([v]) => setMaxDensity(v)} />
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">&Delta;S Saturation Limit</span>
                  <span className="font-mono text-slate-300">{boundingFactor.toFixed(3)}</span>
                </div>
                <Slider min={0.9} max={0.999} step={0.001} value={[boundingFactor]} onValueChange={([v]) => setBoundingFactor(v)} />
                <p className="text-[10px] text-slate-500">&Delta;S &lt; 1 always (bounded)</p>
              </div>

              <div className="bg-slate-800 rounded-lg p-3 mt-4">
                <p className="text-xs text-slate-400 mb-2">Key Result:</p>
                <p className="text-xs text-emerald-400">
                  T&#x1D9C; remains finite ({simData[simData.length - 1]?.Tc.toFixed(0)}) even at &rho;/&rho;_P = {maxDensity.toFixed(2)}
                </p>
                <p className="text-xs text-amber-400 mt-1">
                  C_e stays above threshold ({simData[simData.length - 1]?.Ce.toFixed(2)} &gt; 0.8)
                </p>
              </div>
            </div>

            <div className="md:col-span-2 space-y-4">
              <div className="h-56">
                <h4 className="text-xs font-medium text-slate-400 mb-2">&Delta;S and Coherence vs Density</h4>
                <ResponsiveContainer width="100%" height="100%">
                  <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                    <XAxis dataKey="density" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: '\u03c1/\u03c1_P', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                    <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                    <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                    <Line yAxisId="left" type="monotone" dataKey="deltaS" name="\u0394S (Bounded Drift)" stroke="#34d399" strokeWidth={2} dot={false} />
                    <Line yAxisId="right" type="monotone" dataKey="Ce" name="C_e (Coherence)" stroke="#fbbf24" strokeWidth={2} dot={false} />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
              <div className="h-56">
                <h4 className="text-xs font-medium text-slate-400 mb-2">Time Compression T&#x1D9C; vs Density</h4>
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={simData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                    <XAxis dataKey="density" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: '\u03c1/\u03c1_P', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                    <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                    <Line type="monotone" dataKey="Tc" name="T\u1D9C (Time Compression)" stroke="#f87171" strokeWidth={2} dot={false} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Coherence-Sector Mass Plot */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Coherence-Sector Mass m&kappa;&sup2;(&Delta;S)</CardTitle>
            <Badge variant="secondary">Lagrangian</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart
                data={Array.from({ length: 96 }, (_, i) => {
                  const ds = i * 0.01;
                  return {
                    deltaS: parseFloat(ds.toFixed(3)),
                    mKappa2: parseFloat(calculateCoherenceSectorMass(ds).toFixed(4)),
                    trust: parseFloat(calculateTrust(ds).toFixed(4)),
                  };
                })}
                margin={{ top: 5, right: 20, bottom: 25, left: 20 }}
              >
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="deltaS" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: '\u0394S', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'm\u03ba\u00b2', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} />
                <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 11 }} domain={[0, 1]} label={{ value: 'Trust', angle: 90, position: 'insideRight', style: { fill: '#94a3b8', fontSize: 11 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                <Line yAxisId="left" type="monotone" dataKey="mKappa2" name="m\u03ba\u00b2(\u0394S)" stroke="#f472b6" strokeWidth={3} dot={false} />
                <Line yAxisId="right" type="monotone" dataKey="trust" name="Trust = exp(-\u0394S)" stroke="#34d399" strokeWidth={2} strokeDasharray="5 5" dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
          <div className="mt-3 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-xs text-slate-400">
              <strong className="text-pink-400">m&kappa;&sup2;(&Delta;S) = 1 + 1.25 &middot; &Delta;S / (1 &minus; &Delta;S)</strong> &mdash;
              The coherence-sector mass diverges as &Delta;S &rarr; 1&sup-;, but since &Delta;S is bounded, the mass remains finite.
              At the transitional drift &Delta;S = 0.25, the stability condition yields the universal resilience threshold ResTh = 0.8.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Planck-Scale Data */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Planck-Scale Collapse Stages</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Stage</TableHead>
                <TableHead className="text-slate-400">&rho;/&rho;_P</TableHead>
                <TableHead className="text-slate-400">&Delta;S</TableHead>
                <TableHead className="text-slate-400">T&#x1D9C;</TableHead>
                <TableHead className="text-slate-400">C_e</TableHead>
                <TableHead className="text-slate-400">Radius</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {planckData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.stage}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.density}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.Tc}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.Ce}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.radius}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-rose-400">Singularity Prevention:</strong> &Delta;S saturates at 0.995, never reaching 1.
              Time compression T&#x1D9C; reaches ~200 but remains finite. The coherence C_e stabilizes above 0.8,
              preserving information throughout the collapse process.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
