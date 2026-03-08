import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart,
} from 'recharts';
import { cosmologyData, explanationTexts } from '../../data/datasets';
import { calculateDeltaS, calculateLambdaCDM_dL, calculateBRT_dL, calculatePhiHybrid, calculateCeAccumulation } from '../../utils/calculations';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

export default function CosmologyTab() {
  const { params, setParam, loadExample } = useParameters();
  const alpha = params.alpha;
  const beta = params.beta;
  const H0 = params.H0;
  const omegaM = params.omegaM;
  const omegaL = params.omegaL;
  const Phi = params.Phi;

  const guidedData = useMemo(() => {
    const zValues = Array.from({ length: 50 }, (_, i) => 0.5 + i * 0.4);
    const deltaSValues = zValues.map((z) => calculateDeltaS(z, alpha, beta));
    const ceValues = calculateCeAccumulation(deltaSValues);

    return zValues.map((z, i) => {
      const deltaS = deltaSValues[i];
      const dL_LCDM = calculateLambdaCDM_dL(z, H0, omegaM, omegaL);
      const dL_BRT = calculateBRT_dL(z, alpha, beta, H0, omegaM, omegaL);
      const phi_hybrid = calculatePhiHybrid(Phi, ceValues[i], deltaS);
      return {
        z: parseFloat(z.toFixed(2)),
        deltaS: parseFloat(deltaS.toFixed(6)),
        dL_LCDM: parseFloat(dL_LCDM.toFixed(4)),
        dL_BRT: parseFloat(dL_BRT.toFixed(4)),
        Phi_hybrid: parseFloat(phi_hybrid.toFixed(4)),
      };
    });
  }, [alpha, beta, H0, omegaM, omegaL, Phi]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Cosmology</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">Luminosity Distance</Badge>
            <DataSourceBadge sourceId="planck2018" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">{explanationTexts.cosmology}</p>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('cosmology')}>
        <ParamSlider label="α (drift scale)" value={alpha} min={0.001} max={0.5} step={0.001} format={(v) => v.toFixed(3)} onChange={(v) => setParam('alpha', v)} description="Drift scale — constrained by SNe Ia + H(z) data (default: 0.03)" constrainedRange={{ min: 0.029, max: 0.085, label: 'MCMC 68% CI' }} />
        <ParamSlider label="β (saturation)" value={beta} min={0.01} max={5} step={0.01} format={(v) => v.toFixed(2)} onChange={(v) => setParam('beta', v)} description="Drift saturation rate — α/β sets max ΔS (default: 0.5)" constrainedRange={{ min: 0.49, max: 1.63, label: 'MCMC 68% CI' }} />
        <ParamSlider label="H₀ (km/s/Mpc)" value={H0} min={50} max={100} step={0.5} onChange={(v) => setParam('H0', v)} description="Hubble constant" />
        <ParamSlider label="Ω_m" value={omegaM} min={0} max={1} step={0.01} onChange={(v) => setParam('omegaM', v)} description="Matter density" />
        <ParamSlider label="Ω_Λ" value={omegaL} min={0} max={1} step={0.01} onChange={(v) => setParam('omegaL', v)} description="Dark energy density" />
        <ParamSlider label="Φ (potential)" value={Phi} min={0.01} max={1} step={0.01} format={(v) => v.toFixed(2)} onChange={(v) => setParam('Phi', v)} description="Hybrid potential amplitude" />
      </GuidedDemo>

      {/* Luminosity Distance Chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Luminosity Distance d_L(z)</CardTitle>
            <ChartTypeBadge type="model" />
            <DataSourceBadge sourceId="brt_paper" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={guidedData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Redshift (z)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'd_L(z) [Gpc]', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Line type="monotone" dataKey="dL_BRT" name="BRT Model" stroke="#818cf8" strokeWidth={2} dot={false} />
                <Line type="monotone" dataKey="dL_LCDM" name={'\u039bCDM'} stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-6">
            <div className="h-64">
              <h4 className="text-sm font-medium text-slate-400 mb-4">Drift Function &Delta;S(z)</h4>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={guidedData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'z', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Line type="monotone" dataKey="deltaS" name={'\u0394S'} stroke="#34d399" strokeWidth={2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
            <div className="h-64">
              <h4 className="text-sm font-medium text-slate-400 mb-4">&Phi;_hybrid(z)</h4>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={guidedData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'z', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Line type="monotone" dataKey="Phi_hybrid" name={'\u03a6_hybrid'} stroke="#fbbf24" strokeWidth={2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>

          <p className="text-xs text-slate-400 italic mt-4">&Delta;S(z) = &alpha; &middot; z / (1 + &beta; &middot; z) &nbsp;|&nbsp; d_L(BRT) = (1+z)&middot;(c/H&sub0;)&middot;&int; dz&prime;/[E(z&prime;)&middot;&radic;(1&minus;&Delta;S&sup2;)] &nbsp;|&nbsp; d_L in Gpc</p>
        </CardContent>
      </Card>

      {/* Reference Dataset Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">LQG Integral Dataset (&alpha;=0.03, &beta;=0.5)</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">z</TableHead>
                <TableHead className="text-slate-400">&Delta;S</TableHead>
                <TableHead className="text-slate-400">d_L BRT [Gpc]</TableHead>
                <TableHead className="text-slate-400">d_L &Lambda;CDM [Gpc]</TableHead>
                <TableHead className="text-slate-400">Enhancement</TableHead>
                <TableHead className="text-indigo-400">Mass Correction</TableHead>
                <TableHead className="text-slate-400">&Phi;_hybrid</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {cosmologyData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.z.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS.toFixed(4)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.dL_BRT.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.dL_LCDM.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-emerald-300">{row.pct_enhancement.toFixed(3)}%</TableCell>
                  <TableCell className="font-mono text-indigo-300">{(row.mass_correction * 100).toFixed(1)}%</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.Phi_hybrid.toFixed(3)}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-400 italic mt-3">Mass correction = (1 &minus; &Delta;S) &times; 100%. At z=12, inferred JWST galaxy masses are reduced by ~5.1%, resolving part of the "too massive, too early" tension.</p>
        </CardContent>
      </Card>
    </div>
  );
}
