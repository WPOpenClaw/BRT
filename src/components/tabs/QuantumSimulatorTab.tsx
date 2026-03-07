import { useEffect, useCallback, useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import {
  XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, Line,
} from 'recharts';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

export default function QuantumSimulatorTab() {
  const { params, setParam, loadExample } = useParameters();
  const driftRate = params.driftRate;
  const initialN = params.initialN;
  const [simData, setSimData] = useState<{ time: number; deltaS: number; n_brt: number; n_unbounded: number; coherence: number }[]>([]);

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

  useEffect(() => { runSim(); }, [runSim]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Interactive Quantum Simulator</CardTitle>
            <DerivationBadge status="phenomenological" />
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

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('quantumsim')}>
        <ParamSlider label="Drift Rate" value={driftRate} min={0.01} max={0.5} step={0.01} format={(v) => v.toFixed(2)} onChange={(v) => setParam('driftRate', v)} description="Decoherence drift rate" />
        <ParamSlider label="Initial N" value={initialN} min={1} max={20} step={1} format={(v) => v.toFixed(0)} onChange={(v) => setParam('initialN', v)} description="Initial quantum number" />
      </GuidedDemo>

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Simulation Results</CardTitle>
            <ChartTypeBadge type="model" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="mb-4">
            {simData.length > 0 && (
              <div className="bg-slate-800 rounded-lg p-3 space-y-1">
                <p className="text-sm text-slate-400 mb-1">Final Values:</p>
                <p className="text-sm text-emerald-300">BRT &langle;n&rangle;: {simData[simData.length - 1].n_brt.toFixed(3)}</p>
                <p className="text-sm text-rose-300">QM &langle;n&rangle;: {simData[simData.length - 1].n_unbounded.toExponential(2)}</p>
                <p className="text-sm text-indigo-300 mt-1">&Delta;S saturated: {simData[simData.length - 1].deltaS.toFixed(4)}</p>
              </div>
            )}
          </div>

          <div className="space-y-4">
            <div className="h-64">
              <h4 className="text-sm font-medium text-slate-400 mb-2">Particle Number Expectation &langle;n&rangle;</h4>
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="time" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Time (t)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                  <Line type="monotone" dataKey="n_brt" name="BRT (Bounded)" stroke="#34d399" strokeWidth={3} dot={false} />
                  <Line type="monotone" dataKey="n_unbounded" name="Standard QM (Unbounded)" stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
            <div className="h-48">
              <h4 className="text-sm font-medium text-slate-400 mb-2">Coherence &amp; Bounded Drift Evolution</h4>
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="time" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                  <Line yAxisId="left" type="monotone" dataKey="coherence" name="Coherence" stroke="#fbbf24" strokeWidth={2} dot={false} />
                  <Line yAxisId="right" type="monotone" dataKey="deltaS" name={'\u0394S'} stroke="#818cf8" strokeWidth={2} dot={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
