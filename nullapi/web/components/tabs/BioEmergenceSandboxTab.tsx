import { useState, useEffect, useCallback } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, ReferenceLine,
} from 'recharts';
import { BRTTooltip } from '../ui/brt-tooltip';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

export default function BioEmergenceSandboxTab() {
  const { params, setParam, loadExample } = useParameters();
  const energyGradient = params.energyGradient;
  const mutationRate = params.mutationRate;
  const [bioSimType, setBioSimType] = useState<'luca' | 'cambrian'>('luca');
  const [simData, setSimData] = useState<{ time: number; deltaS: number; Ce: number; threshold: number; status: string }[]>([]);
  const [emergenceTime, setEmergenceTime] = useState<number | null>(null);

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

      if (currentCe >= 0.8 && eTime === null) eTime = t;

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

  useEffect(() => { runSim(); }, [runSim]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Biological Emergence Sandbox</CardTitle>
            <DerivationBadge status="phenomenological" />
            <Badge variant="secondary">Interactive</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Simulate the emergence of complex biological structures like LUCA (Last Universal Common Ancestor)
            or the Cambrian explosion. Adjust energy gradient and mutation drift rate to see how
            they affect the time required for integrated coherence (C_e) to cross the resilience threshold (0.8).
          </p>
          <div className="mt-3 p-3 bg-emerald-950/30 rounded-lg border border-emerald-800/30">
            <p className="text-xs text-emerald-300/80">
              <strong>The 0.8 threshold is derived</strong> from tanh saturation (gap37, 16/16 PASS; gap95, 41/41 PASS): cascade 0.781 &rarr; &radic;(2/&pi;) &rarr; 0.800. The ODE dynamics below are phenomenological &mdash; the rate parameters are free &mdash; but the target threshold they cross is a geometric necessity of d=4.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('biosandbox')}>
        <ParamSlider label="Energy Gradient" value={energyGradient} min={0.1} max={5.0} step={0.1} format={(v) => v.toFixed(1)} onChange={(v) => setParam('energyGradient', v)} description="External energy input" />
        <ParamSlider label="Mutation Rate" value={mutationRate} min={0.001} max={0.1} step={0.001} format={(v) => v.toFixed(3)} onChange={(v) => setParam('mutationRate', v)} description="Mutation-driven drift" />
      </GuidedDemo>

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle className="text-base">Simulation</CardTitle>
              <ChartTypeBadge type="model" />
            <div className="flex bg-slate-800 rounded-md border border-slate-700 p-1">
              <button
                onClick={() => setBioSimType('luca')}
                className={`text-sm px-3 py-1.5 rounded transition-colors ${bioSimType === 'luca' ? 'bg-emerald-900/50 text-emerald-300 font-medium' : 'text-slate-400'}`}
              >
                LUCA (~400 Myr)
              </button>
              <button
                onClick={() => setBioSimType('cambrian')}
                className={`text-sm px-3 py-1.5 rounded transition-colors ${bioSimType === 'cambrian' ? 'bg-emerald-900/50 text-emerald-300 font-medium' : 'text-slate-400'}`}
              >
                Cambrian (~50 Myr)
              </button>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <div className="mb-4">
            {emergenceTime !== null ? (
              <div className="flex items-center gap-2 p-3 bg-slate-800 rounded-lg">
                <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                <span className="text-sm font-medium text-emerald-300">Emergence at {emergenceTime.toFixed(1)} Myr</span>
              </div>
            ) : (
              <div className="flex items-center gap-2 p-3 bg-slate-800 rounded-lg">
                <div className="w-2 h-2 rounded-full bg-rose-400" />
                <span className="text-sm font-medium text-rose-300">No Emergence (C_e &lt; 0.8)</span>
              </div>
            )}
          </div>

          <div className="space-y-4">
            <div className="h-64">
              <h4 className="text-sm font-medium text-slate-400 mb-4">Coherence Evolution (C_e)</h4>
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="time" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Time (Myr)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <Tooltip content={<BRTTooltip />} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                  <Line type="monotone" dataKey="Ce" name="Integrated Coherence (C_e)" stroke="#34d399" strokeWidth={3} dot={false} />
                  <ReferenceLine y={0.8} stroke="#f87171" strokeDasharray="5 5" label={{ value: 'Threshold (0.8)', fill: '#f87171', fontSize: 14, position: 'right' }} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
            <div className="h-48">
              <h4 className="text-sm font-medium text-slate-400 mb-4">Bounded Drift &Delta;S</h4>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={simData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="time" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <Tooltip content={<BRTTooltip />} />
                  <Line type="monotone" dataKey="deltaS" name={'\u0394S'} stroke="#818cf8" strokeWidth={2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
