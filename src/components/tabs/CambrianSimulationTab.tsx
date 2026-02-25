import { useState, useEffect, useCallback } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend,
  ResponsiveContainer, ComposedChart, ReferenceLine,
} from 'recharts';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

const N_SITES = 100;
const N_STEPS = 500;

interface SimPoint {
  gen: number;
  meanCe: number;
  meanDeltaS: number;
}

export default function CambrianSimulationTab() {
  const { params, setParam, loadExample } = useParameters();
  const rcCoupling = params.cambrianRC;
  const driftRate = params.cambrianDrift;
  const neighborCoupling = params.cambrianCoupling;

  const [simData, setSimData] = useState<SimPoint[]>([]);
  const [emergenceGen, setEmergenceGen] = useState<number | null>(null);

  const runSim = useCallback(() => {
    // Effective time window for integration (controls total coherence accumulation)
    const T_TOTAL = 3.5;
    const dt = T_TOTAL / N_STEPS;
    const newData: SimPoint[] = [];
    let eGen: number | null = null;

    // Initialize lattice: deterministic per-site seeds for spatial heterogeneity
    const seeds = new Float64Array(N_SITES);
    for (let i = 0; i < N_SITES; i++) {
      seeds[i] = (((i * 7919 + 104729) % 10007) / 10007) * 0.5;
    }

    // Site-local coherence starts near zero with small perturbation
    let ce = new Float64Array(N_SITES);
    for (let i = 0; i < N_SITES; i++) {
      ce[i] = 0.01 + seeds[i] * 0.005;
    }

    for (let t = 0; t < N_STEPS; t++) {
      const ceNext = new Float64Array(N_SITES);
      let sumDeltaS = 0;

      for (let i = 0; i < N_SITES; i++) {
        // Local ΔS grows with time, bounded by tanh; seed adds per-site variation
        const deltaS_i = Math.tanh(driftRate * (t + seeds[i] * 20));
        sumDeltaS += deltaS_i;

        // BRT coherence accumulation: C_e += R·C · exp(-2·ΔS) · dt
        const dCe = rcCoupling * Math.exp(-2 * deltaS_i) * dt;

        // Diffusive neighbor coupling (periodic boundary)
        const left = (i - 1 + N_SITES) % N_SITES;
        const right = (i + 1) % N_SITES;
        const coupling = neighborCoupling * (ce[left] + ce[right] - 2 * ce[i]);

        ceNext[i] = Math.max(0, ce[i] + dCe + coupling);
      }

      ce = ceNext;

      // Aggregate statistics across all sites
      let sumCe = 0;
      for (let i = 0; i < N_SITES; i++) sumCe += ce[i];
      const meanCe = sumCe / N_SITES;
      const meanDeltaS = sumDeltaS / N_SITES;

      if (meanCe >= 0.8 && eGen === null) eGen = t;

      newData.push({
        gen: t,
        meanCe: parseFloat(meanCe.toFixed(4)),
        meanDeltaS: parseFloat(meanDeltaS.toFixed(4)),
      });
    }

    setSimData(newData);
    setEmergenceGen(eGen);
  }, [rcCoupling, driftRate, neighborCoupling]);

  useEffect(() => { runSim(); }, [runSim]);

  const finalData = simData.length > 0 ? simData[simData.length - 1] : null;

  return (
    <div className="space-y-6">
      {/* Intro */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Cambrian Simulation</CardTitle>
            <DerivationBadge status="illustrative" />
            <Badge variant="secondary">1D Lattice</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">
            Simulate coherence growth across a 1D lattice of {N_SITES} biological sites over {N_STEPS} generations.
            Each site accumulates integrated coherence C_e via the BRT formula R&middot;C&middot;exp(&minus;2&Delta;S),
            with neighbor coupling creating spatial coherence fronts. When the mean lattice C_e crosses the
            threshold (0.8), complex multi-cellular structures become viable &mdash; analogous to the
            Cambrian explosion.
          </p>
        </CardContent>
      </Card>

      {/* Parameter Controls */}
      <GuidedDemo onLoadExample={() => loadExample('cambrian')}>
        <ParamSlider label="R·C Coupling" value={rcCoupling} min={0.1} max={2.0} step={0.05} format={(v) => v.toFixed(2)} onChange={(v) => setParam('cambrianRC', v)} description="Replicator-coherence coupling strength" />
        <ParamSlider label="Drift Rate" value={driftRate} min={0.001} max={0.1} step={0.001} format={(v) => v.toFixed(3)} onChange={(v) => setParam('cambrianDrift', v)} description="Mutation-driven entropy drift" />
        <ParamSlider label="Neighbor Coupling" value={neighborCoupling} min={0.0} max={1.0} step={0.05} format={(v) => v.toFixed(2)} onChange={(v) => setParam('cambrianCoupling', v)} description="Lattice neighbor influence strength" />
      </GuidedDemo>

      {/* Live Values */}
      <Card className="bg-slate-900 border-slate-700">
        <CardContent className="pt-6">
          <div className="mb-4">
            {emergenceGen !== null ? (
              <div className="flex items-center gap-2 p-3 bg-slate-800 rounded-lg">
                <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                <span className="text-sm font-medium text-emerald-300">
                  Threshold Crossed at Generation {emergenceGen} of {N_STEPS}
                </span>
              </div>
            ) : (
              <div className="flex items-center gap-2 p-3 bg-slate-800 rounded-lg">
                <div className="w-2 h-2 rounded-full bg-rose-400" />
                <span className="text-sm font-medium text-rose-300">
                  No Emergence (C_e &lt; 0.8)
                </span>
              </div>
            )}
          </div>

          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="bg-slate-800 rounded-lg p-3">
              <p className="text-xs text-slate-500 mb-1">Final C_e</p>
              <p className="text-lg font-mono text-emerald-300">
                {finalData ? finalData.meanCe.toFixed(4) : '---'}
              </p>
            </div>
            <div className="bg-slate-800 rounded-lg p-3">
              <p className="text-xs text-slate-500 mb-1">Final &Delta;S</p>
              <p className="text-lg font-mono text-amber-300">
                {finalData ? finalData.meanDeltaS.toFixed(4) : '---'}
              </p>
            </div>
            <div className="bg-slate-800 rounded-lg p-3">
              <p className="text-xs text-slate-500 mb-1">Generations</p>
              <p className="text-lg font-mono text-slate-300">{N_STEPS}</p>
            </div>
            <div className="bg-slate-800 rounded-lg p-3">
              <p className="text-xs text-slate-500 mb-1">Lattice Sites</p>
              <p className="text-lg font-mono text-slate-300">{N_SITES}</p>
            </div>
          </div>

          {emergenceGen !== null && (
            <div className="mt-4 p-3 bg-emerald-900/20 border border-emerald-700/30 rounded-lg">
              <p className="text-sm text-emerald-300">
                <strong>Cambrian Threshold Crossed:</strong> Mean lattice coherence C_e reached 0.8 at
                generation {emergenceGen}. Above this threshold, BRT predicts stable complex structures
                become viable, analogous to the rapid diversification of the Cambrian explosion.
              </p>
            </div>
          )}
        </CardContent>
      </Card>

      {/* C_e Chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Coherence Evolution (C_e) &mdash; {N_SITES}-Site Lattice</CardTitle>
            <ChartTypeBadge type="model" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="gen"
                  tick={{ fill: '#94a3b8', fontSize: 14 }}
                  label={{ value: 'Generation', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }}
                />
                <YAxis
                  tick={{ fill: '#94a3b8', fontSize: 14 }}
                  domain={[0, 'auto']}
                />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Line type="monotone" dataKey="meanCe" name="Mean C_e (100 sites)" stroke="#34d399" strokeWidth={3} dot={false} />
                <ReferenceLine y={0.8} stroke="#f87171" strokeDasharray="5 5" label={{ value: 'Threshold (0.8)', fill: '#f87171', fontSize: 14, position: 'right' }} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {/* ΔS Chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Bounded Drift &Delta;S Evolution</CardTitle>
            <ChartTypeBadge type="model" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-48">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={simData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="gen"
                  tick={{ fill: '#94a3b8', fontSize: 14 }}
                  label={{ value: 'Generation', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }}
                />
                <YAxis
                  tick={{ fill: '#94a3b8', fontSize: 14 }}
                  domain={[0, 1]}
                />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Line type="monotone" dataKey="meanDeltaS" name={'\u0394S (Mean Drift)'} stroke="#fbbf24" strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
