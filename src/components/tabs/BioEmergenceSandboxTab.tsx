import { useState, useEffect, useCallback } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, ReferenceLine,
} from 'recharts';

export default function BioEmergenceSandboxTab() {
  const [bioSimType, setBioSimType] = useState<'luca' | 'cambrian'>('luca');
  const [energyGradient, setEnergyGradient] = useState(1.0);
  const [mutationRate, setMutationRate] = useState(0.002);
  const [simData, setSimData] = useState<any[]>([]);
  const [emergenceTime, setEmergenceTime] = useState<number | null>(null);

  const loadExample = () => {
    setBioSimType('luca');
    setEnergyGradient(1.0);
    setMutationRate(0.002);
  };

  const runSim = useCallback(() => {
    const steps = 100;
    const dt = bioSimType === 'luca' ? 4 : 0.5;
    const newData = [];
    let currentCe = 0;
    let eTime: number | null = null;

    for (let i = 0; i <= steps; i++) {
      const t = i * dt;
      const deltaS = Math.tanh(mutationRate * t);
      const dCe = energyGradient * Math.exp(-2 * deltaS) * (dt / 10);
      currentCe += dCe;

      if (currentCe >= 0.8 && eTime === null) {
        eTime = t;
      }

      newData.push({
        time: parseFloat(t.toFixed(1)),
        deltaS: parseFloat(deltaS.toFixed(4)),
        Ce: parseFloat(currentCe.toFixed(3)),
        threshold: 0.8,
        status: currentCe >= 0.8 ? 'Emerged' : 'Pre-emergence',
      });
    }

    setSimData(newData);
    setEmergenceTime(eTime);
  }, [bioSimType, energyGradient, mutationRate]);

  useEffect(() => {
    runSim();
  }, [runSim]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Biological Emergence Sandbox</CardTitle>
            <Badge variant="secondary">Interactive</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Simulate the emergence of complex biological structures like LUCA (Last Universal Common Ancestor)
            or the Cambrian explosion. Adjust environmental energy gradient and mutation drift rate to see how
            they affect the time required for integrated coherence (C_e) to cross the resilience threshold (0.8).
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
                <label className="text-xs font-medium text-slate-400">Event Type</label>
                <div className="flex bg-slate-800 rounded-md border border-slate-700 p-1">
                  <button
                    onClick={() => { setBioSimType('luca'); setMutationRate(0.002); }}
                    className={`flex-1 text-xs py-1.5 rounded transition-colors ${bioSimType === 'luca' ? 'bg-emerald-900/50 text-emerald-300 font-medium' : 'text-slate-400'}`}
                  >
                    LUCA (~400 Myr)
                  </button>
                  <button
                    onClick={() => { setBioSimType('cambrian'); setMutationRate(0.05); }}
                    className={`flex-1 text-xs py-1.5 rounded transition-colors ${bioSimType === 'cambrian' ? 'bg-emerald-900/50 text-emerald-300 font-medium' : 'text-slate-400'}`}
                  >
                    Cambrian (~50 Myr)
                  </button>
                </div>
              </div>

              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Energy Gradient (R&middot;C)</span>
                  <span className="font-mono text-slate-300">{energyGradient.toFixed(2)}</span>
                </div>
                <Slider min={0.1} max={5.0} step={0.1} value={[energyGradient]} onValueChange={([v]) => setEnergyGradient(v)} />
                <p className="text-[10px] text-slate-500">Drives coherence buildup</p>
              </div>

              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Mutation Drift Rate</span>
                  <span className="font-mono text-slate-300">{mutationRate.toFixed(3)}</span>
                </div>
                <Slider min={0.001} max={0.1} step={0.001} value={[mutationRate]} onValueChange={([v]) => setMutationRate(v)} />
                <p className="text-[10px] text-slate-500">Increases &Delta;S, suppressing coherence</p>
              </div>

              <div className="bg-slate-800 rounded-lg p-3 mt-2">
                {emergenceTime !== null ? (
                  <div className="flex items-center gap-2">
                    <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                    <span className="text-xs font-medium text-emerald-300">Emergence at {emergenceTime.toFixed(1)} Myr</span>
                  </div>
                ) : (
                  <div className="flex items-center gap-2">
                    <div className="w-2 h-2 rounded-full bg-rose-400" />
                    <span className="text-xs font-medium text-rose-300">No Emergence (C_e &lt; 0.8)</span>
                  </div>
                )}
              </div>
            </div>

            <div className="md:col-span-2 space-y-4">
              <div className="h-64">
                <h4 className="text-xs font-medium text-slate-400 mb-2">Coherence Evolution (C_e)</h4>
                <ResponsiveContainer width="100%" height="100%">
                  <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                    <XAxis dataKey="time" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Time (Myr)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                    <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                    <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                    <Line type="monotone" dataKey="Ce" name="Integrated Coherence (C_e)" stroke="#34d399" strokeWidth={3} dot={false} />
                    <ReferenceLine y={0.8} stroke="#f87171" strokeDasharray="5 5" label={{ value: 'Threshold (0.8)', fill: '#f87171', fontSize: 10, position: 'right' }} />
                  </ComposedChart>
                </ResponsiveContainer>
              </div>
              <div className="h-48">
                <h4 className="text-xs font-medium text-slate-400 mb-2">Bounded Drift &Delta;S</h4>
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={simData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                    <XAxis dataKey="time" tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} />
                    <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                    <Line type="monotone" dataKey="deltaS" name="\u0394S" stroke="#818cf8" strokeWidth={2} dot={false} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
