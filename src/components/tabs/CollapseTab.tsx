import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, ReferenceDot,
} from 'recharts';
import { planckData, explanationTexts } from '../../data/datasets';
import { calculateCoherenceSectorMass, calculateTrust, calculateTimeCompression } from '../../utils/calculations';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

export default function CollapseTab() {
  const { params, setParam, loadExample } = useParameters();
  const maxDensity = params.maxDensity;
  const boundingFactor = params.boundingFactor;
  const alpha = params.alpha;
  const beta = params.beta;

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

  // BH radial profile data: ΔS(r), T^c(r)
  // Uses tanh(σ) where σ is derived from gravitational redshift.
  // NOTE: This is a phenomenological application of the ΔS = tanh(σ) identity
  // to gravitational fields. The σ(r) generator here is σ = α'·z_grav, which
  // is analogous to (but not derived from) the cosmological Padé ansatz.
  const bhRadialData = useMemo(() => {
    const points = [];
    for (let i = 1; i <= 60; i++) {
      const r_rs = 1.01 + (i / 60) * 19; // r/r_s from 1.01 to 20
      const z_grav = 1 / Math.sqrt(1 - 1 / r_rs) - 1;
      // Use tanh(σ) directly: σ scales with gravitational redshift
      // This ensures ΔS < 1 by construction (singularity prevention)
      const sigma = alpha * z_grav / (1 + beta * z_grav);
      const dS = Math.tanh(sigma * 10); // amplified σ for strong-field regime
      const Tc = 1 / (1 - Math.min(dS, 0.999));
      points.push({
        r_rs: parseFloat(r_rs.toFixed(2)),
        z_grav: parseFloat(z_grav.toFixed(4)),
        deltaS: parseFloat(dS.toFixed(6)),
        Tc: parseFloat(Math.min(Tc, 1000).toFixed(1)),
      });
    }
    return points;
  }, [alpha, beta]);

  // Standalone T^c vs ΔS with annotated regimes
  const tcData = useMemo(() => {
    const points = [];
    for (let i = 0; i <= 200; i++) {
      const ds = i * 0.005; // 0 to 1.0
      if (ds >= 1) continue;
      const tc = calculateTimeCompression(ds);
      points.push({
        deltaS: parseFloat(ds.toFixed(4)),
        Tc: parseFloat(Math.min(tc, 500).toFixed(1)),
      });
    }
    return points;
  }, []);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Collapse</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">Singularity Prevention</Badge>
            <DataSourceBadge sourceId="lqg" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">{explanationTexts.collapse}</p>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('collapse')}>
        <ParamSlider label="Max Density (ρ/ρ_P)" value={maxDensity} min={0.1} max={2.0} step={0.05} format={(v) => v.toFixed(2)} onChange={(v) => setParam('maxDensity', v)} description="Peak collapse density" />
        <ParamSlider label="ΔS Saturation" value={boundingFactor} min={0.9} max={0.999} step={0.001} format={(v) => v.toFixed(3)} onChange={(v) => setParam('boundingFactor', v)} description="ΔS < 1 always (bounded)" />
      </GuidedDemo>

      {/* Collapse Simulation */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">&Delta;S and Coherence vs Density</CardTitle>
            <ChartTypeBadge type="model" />
            <DataSourceBadge sourceId="brt_paper" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={simData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="density" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: '\u03c1/\u03c1_P', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                  <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                  <Line yAxisId="left" type="monotone" dataKey="deltaS" name={'\u0394S (Bounded Drift)'} stroke="#34d399" strokeWidth={2} dot={false} />
                  <Line yAxisId="right" type="monotone" dataKey="Ce" name="C_e (Coherence)" stroke="#fbbf24" strokeWidth={2} dot={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={simData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="density" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: '\u03c1/\u03c1_P', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Line type="monotone" dataKey="Tc" name={'T\u1d9c (Time Compression)'} stroke="#f87171" strokeWidth={2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
          <div className="bg-slate-800 rounded-lg p-3 mt-4">
            <p className="text-sm text-emerald-400">
              T&#x1D9C; remains finite ({simData[simData.length - 1]?.Tc.toFixed(0)}) even at &rho;/&rho;_P = {maxDensity.toFixed(2)}
            </p>
            <p className="text-sm text-amber-400 mt-1">
              C_e stays above threshold ({simData[simData.length - 1]?.Ce.toFixed(2)} &gt; 0.8)
            </p>
          </div>
        </CardContent>
      </Card>

      {/* BH Radial Profile */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Black Hole Radial Profile &Delta;S(r), T&#x1D9C;(r)</CardTitle>
            <ChartTypeBadge type="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={bhRadialData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="r_rs" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'r / r_s', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: '\u0394S(r)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'T\u1d9c(r)', angle: 90, position: 'insideRight', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Line yAxisId="left" type="monotone" dataKey="deltaS" name={'\u0394S(r)'} stroke="#34d399" strokeWidth={2} dot={false} />
                <Line yAxisId="right" type="monotone" dataKey="Tc" name={'T\u1d9c(r)'} stroke="#f87171" strokeWidth={2} dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
          <div className="mt-3 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-400">
              <strong className="text-slate-200">Gravitational redshift:</strong> z_grav(r) = 1/&radic;(1 &minus; r_s/r) &minus; 1 &nbsp;|&nbsp;
              &Delta;S(r) = tanh(&sigma;(r)) &nbsp;|&nbsp;
              T&#x1D9C;(r) = 1/(1 &minus; &Delta;S)
            </p>
            <p className="text-xs text-amber-400/80 mt-1">
              Note: The &sigma;(r) generator for gravitational fields is phenomenological&mdash;it uses the cosmological &alpha;, &beta; sliders as a proxy but is not derived from LQG for this domain. The key result is that &Delta;S = tanh(&sigma;) &lt; 1 prevents the singularity.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Standalone T^c Visualization */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Time Compression T&#x1D9C; vs &Delta;S</CardTitle>
            <ChartTypeBadge type="model" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={tcData} margin={{ top: 5, right: 30, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="deltaS" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: '\u0394S', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'T\u1d9c = 1/(1-\u0394S)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} domain={[0, 500]} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Line type="monotone" dataKey="Tc" name={'T\u1d9c'} stroke="#f472b6" strokeWidth={3} dot={false} />
                <ReferenceDot x={0.02} y={1.02} r={6} fill="#34d399" stroke="#34d399" label={{ value: 'Galaxy disk', fill: '#34d399', fontSize: 14, position: 'right' }} />
                <ReferenceDot x={0.5} y={2} r={6} fill="#fbbf24" stroke="#fbbf24" label={{ value: 'Cluster shock', fill: '#fbbf24', fontSize: 14, position: 'right' }} />
                <ReferenceDot x={0.95} y={20} r={6} fill="#f87171" stroke="#f87171" label={{ value: 'BH horizon', fill: '#f87171', fontSize: 14, position: 'right' }} />
                <ReferenceDot x={0.995} y={200} r={6} fill="#818cf8" stroke="#818cf8" label={{ value: 'Planck density', fill: '#818cf8', fontSize: 14, position: 'left' }} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
          <div className="mt-3 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-400">
              <strong className="text-pink-400">T&#x1D9C; = 1/(1 &minus; &Delta;S)</strong> &mdash; Time compression diverges as &Delta;S &rarr; 1, but since &Delta;S = tanh(&sigma;) is bounded below 1, T&#x1D9C; remains finite at all physical densities. Annotated points show illustrative &Delta;S values for different astrophysical regimes (these are not computed from a single derivation chain).
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Coherence-Sector Mass Plot */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Coherence-Sector Mass m&kappa;&sup2;(&Delta;S)</CardTitle>
            <ChartTypeBadge type="model" />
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
                margin={{ top: 5, right: 20, bottom: 30, left: 20 }}
              >
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="deltaS" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: '\u0394S', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'm\u03ba\u00b2', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 14 }} domain={[0, 1]} label={{ value: 'Trust', angle: 90, position: 'insideRight', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Line yAxisId="left" type="monotone" dataKey="mKappa2" name={'m\u03ba\u00b2(\u0394S)'} stroke="#f472b6" strokeWidth={3} dot={false} />
                <Line yAxisId="right" type="monotone" dataKey="trust" name={'Trust = exp(-\u0394S)'} stroke="#34d399" strokeWidth={2} strokeDasharray="5 5" dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
          <div className="mt-3 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-400">
              <strong className="text-pink-400">m&kappa;&sup2;(&Delta;S) = 1 + 1.25 &middot; &Delta;S / (1 &minus; &Delta;S)</strong> &mdash;
              The coherence-sector mass diverges as &Delta;S &rarr; 1&#x207B;, but since &Delta;S is bounded, the mass remains finite.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Planck-Scale Data */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Planck-Scale Collapse Stages</CardTitle>
            <DerivationBadge status="illustrative" />
          </div>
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
            <p className="text-xs text-amber-400/80 mt-2">
              Note: The specific &Delta;S, T&#x1D9C;, and C_e values in this table are illustrative &mdash; they demonstrate
              the saturation mechanism but are not outputs of a numerical LQG simulation. The Mukhanov&ndash;Sasaki
              bounce solver (gap5) produces different quantitative results.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
