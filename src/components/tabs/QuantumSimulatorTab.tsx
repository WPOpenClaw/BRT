import { useState, useEffect, useCallback } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart,
} from 'recharts';

export default function QuantumSimulatorTab() {
  const [driftRate, setDriftRate] = useState(0.05);
  const [initialN, setInitialN] = useState(5);
  const [simData, setSimData] = useState<any[]>([]);

  const loadExample = () => {
    setDriftRate(0.05);
    setInitialN(5);
  };

  const runSim = useCallback(() => {
    const steps = 100;
    const dt = 0.1;
    const newData = [];
    let currentN = initialN;
    let coherence = 1.0;

    for (let i = 0; i <= steps; i++) {
      const t = i * dt;
      const deltaS = Math.tanh(driftRate * t);
      const unboundedN = initialN * Math.exp(-0.5 * t);
      const effectiveDecay = 0.5 * (1 - deltaS);
      currentN = currentN * Math.exp(-effectiveDecay * dt);
      coherence = coherence * Math.exp(-effectiveDecay * dt);

      newData.push({
        time: parseFloat(t.toFixed(1)),
        deltaS: parseFloat(deltaS.toFixed(4)),
        n_brt: parseFloat(currentN.toFixed(3)),
        n_unbounded: parseFloat(unboundedN.toFixed(3)),
        coherence: parseFloat(coherence.toFixed(3)),
      });
    }

    setSimData(newData);
  }, [driftRate, initialN]);

  useEffect(() => {
    runSim();
  }, [runSim]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Interactive Quantum Simulator</CardTitle>
            <Badge variant="secondary">Planck Scale</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            This simulates a quantum harmonic oscillator undergoing decoherence. In standard quantum mechanics
            (unbounded), coherence and particle number expectation &langle;n&rangle; decay to zero. In BRT,
            the bounded drift (&Delta;S) prevents total decoherence, allowing stable states to emerge at the Planck scale.
          </p>
        </CardContent>
      </Card>

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle className="text-base">Simulation Controls</CardTitle>
            <Button variant="outline" size="sm" onClick={loadExample}>Load Example</Button>
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="space-y-4">
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Drift Rate (&alpha;)</span>
                  <span className="font-mono text-slate-300">{driftRate.toFixed(3)}</span>
                </div>
                <Slider min={0.01} max={0.5} step={0.01} value={[driftRate]} onValueChange={([v]) => setDriftRate(v)} />
                <p className="text-[10px] text-slate-500">Higher rate = faster saturation of &Delta;S</p>
              </div>

              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Initial State &langle;n&rangle;</span>
                  <span className="font-mono text-slate-300">{initialN}</span>
                </div>
                <Slider min={1} max={20} step={1} value={[initialN]} onValueChange={([v]) => setInitialN(v)} />
                <p className="text-[10px] text-slate-500">Initial particle number expectation</p>
              </div>

              <div className="bg-slate-800 rounded-lg p-3 mt-2">
                <p className="text-xs text-slate-400 mb-1">Final Values:</p>
                {simData.length > 0 && (
                  <>
                    <p className="text-xs text-emerald-300">BRT &langle;n&rangle;: {simData[simData.length - 1].n_brt.toFixed(3)}</p>
                    <p className="text-xs text-rose-300">QM &langle;n&rangle;: {simData[simData.length - 1].n_unbounded.toExponential(2)}</p>
                    <p className="text-xs text-indigo-300 mt-1">&Delta;S saturated: {simData[simData.length - 1].deltaS.toFixed(4)}</p>
                  </>
                )}
              </div>
            </div>

            <div className="md:col-span-2 space-y-4">
              <div className="h-64">
                <h4 className="text-xs font-medium text-slate-400 mb-2">Particle Number Expectation &langle;n&rangle;</h4>
                <ResponsiveContainer width="100%" height="100%">
                  <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                    <XAxis dataKey="time" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Time (t)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                    <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                    <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                    <Line type="monotone" dataKey="n_brt" name="BRT (Bounded)" stroke="#34d399" strokeWidth={3} dot={false} />
                    <Line type="monotone" dataKey="n_unbounded" name="Standard QM (Unbounded)" stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
              <div className="h-48">
                <h4 className="text-xs font-medium text-slate-400 mb-2">Coherence &amp; Bounded Drift Evolution</h4>
                <ResponsiveContainer width="100%" height="100%">
                  <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                    <XAxis dataKey="time" tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                    <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                    <Line yAxisId="left" type="monotone" dataKey="coherence" name="Coherence" stroke="#fbbf24" strokeWidth={2} dot={false} />
                    <Line yAxisId="right" type="monotone" dataKey="deltaS" name="\u0394S" stroke="#818cf8" strokeWidth={2} dot={false} />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
