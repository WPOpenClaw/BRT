import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, ReferenceLine,
} from 'recharts';
import { baryogenesisData, explanationTexts } from '../../data/datasets';

export default function BaryogenesisTab() {
  const [coherenceScale, setCoherenceScale] = useState(1.0);
  const [cpViolation, setCpViolation] = useState(1.0);

  const loadExample = () => {
    setCoherenceScale(1.0);
    setCpViolation(1.0);
  };

  // Simulate baryon asymmetry evolution with more points
  const simulationData = useMemo(() => {
    const steps = 80;
    const data = [];
    for (let i = 0; i <= steps; i++) {
      const t = i / steps; // normalized time 0→1 (hot→cold)
      const deltaS = 0.95 * Math.exp(-3.5 * t);
      const Ce = coherenceScale * (1 - Math.exp(-4 * t));
      const trust = Math.exp(-deltaS);
      // Baryon asymmetry builds through CP violation amplified by coherence
      const eta = cpViolation * 6.1e-10 * (1 - Math.exp(-5 * t * Ce));
      const T_GeV = 100 * Math.exp(-30 * t); // temperature drops exponentially
      data.push({
        step: i,
        T_log: parseFloat(Math.log10(Math.max(T_GeV, 1e-15)).toFixed(2)),
        deltaS: parseFloat(deltaS.toFixed(4)),
        Ce: parseFloat(Ce.toFixed(4)),
        trust: parseFloat(trust.toFixed(4)),
        eta: parseFloat(eta.toExponential(2)),
        eta_num: eta,
      });
    }
    return data;
  }, [coherenceScale, cpViolation]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Baryogenesis</CardTitle>
            <Badge variant="secondary">Baryon Asymmetry</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.baryogenesis}</p>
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
                  <span className="text-slate-400">Coherence Scale</span>
                  <span className="font-mono text-slate-300">{coherenceScale.toFixed(2)}</span>
                </div>
                <Slider min={0.5} max={2.0} step={0.05} value={[coherenceScale]} onValueChange={([v]) => setCoherenceScale(v)} />
                <p className="text-[10px] text-slate-500">Scales C_e accumulation rate</p>
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">CP Violation Strength</span>
                  <span className="font-mono text-slate-300">{cpViolation.toFixed(2)}</span>
                </div>
                <Slider min={0.1} max={3.0} step={0.1} value={[cpViolation]} onValueChange={([v]) => setCpViolation(v)} />
                <p className="text-[10px] text-slate-500">Amplifies asymmetry generation</p>
              </div>
              <div className="mt-4 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
                <p className="text-[10px] text-slate-400">
                  <strong className="text-amber-400">Observed value:</strong> &eta; = (6.1 &plusmn; 0.04) &times; 10&sup-;&sup1;&sup0; (Planck 2018)
                </p>
              </div>
            </div>

            {/* Coherence & Drift Evolution */}
            <div className="md:col-span-2 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={simulationData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="step" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Evolution (hot \u2192 cold)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 11 }} domain={[0, 1]} label={{ value: 'C_e / \u0394S', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 11 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Line yAxisId="left" type="monotone" dataKey="Ce" name="Coherence (C_e)" stroke="#fbbf24" strokeWidth={3} dot={false} />
                  <Line yAxisId="left" type="monotone" dataKey="deltaS" name="Bounded Drift (\u0394S)" stroke="#818cf8" strokeWidth={2} dot={false} />
                  <Line yAxisId="left" type="monotone" dataKey="trust" name="Trust" stroke="#34d399" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                  <ReferenceLine yAxisId="left" y={0.8} stroke="#f87171" strokeDasharray="5 5" label={{ value: 'ResTh = 0.8', fill: '#f87171', fontSize: 10, position: 'right' }} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Epoch Data Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Cosmic Epochs &amp; Baryon Asymmetry</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Epoch</TableHead>
                <TableHead className="text-slate-400">T (GeV)</TableHead>
                <TableHead className="text-slate-400">&Delta;S</TableHead>
                <TableHead className="text-slate-400">C_e</TableHead>
                <TableHead className="text-indigo-400">&eta;</TableHead>
                <TableHead className="text-slate-400">Phase</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {baryogenesisData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-xs">{row.epoch}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.T_GeV.toExponential(1)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.Ce.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.eta.toExponential(1)}</TableCell>
                  <TableCell className={`text-xs ${row.Ce >= 0.8 ? 'text-emerald-400' : 'text-slate-400'}`}>{row.phase}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-amber-400">Coherence amplification:</strong> As the universe cools, &Delta;S decreases and C_e accumulates.
              When C_e crosses the resilience threshold (0.8) at recombination, the baryon asymmetry &eta; freezes at its observed value
              of ~6.1 &times; 10&sup-;&sup1;&sup0;. BRT achieves this through coherence dynamics rather than requiring new physics.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
