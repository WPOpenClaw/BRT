import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, Scatter, Line,
} from 'recharts';
import { sparcData, sparcRotationCurve, mondComparisonData, explanationTexts } from '../../data/datasets';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

import sparcFitsFallback from '../../data/python-results/sparc-fits.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

export default function GalaxiesTab() {
  const { params, setParam, loadExample } = useParameters();
  const { data: sparcFits } = usePipelineResult('sparc-fits', sparcFitsFallback);
  const deltaS = params.galDeltaS;
  const couplingK = params.couplingK;

  const curveData = useMemo(() => {
    return sparcRotationCurve.map((d) => {
      const v_brt_calc = d.v_bar * (1 + couplingK * (1 - Math.exp(-deltaS)));
      return {
        ...d,
        v_brt_demo: parseFloat(v_brt_calc.toFixed(1)),
      };
    });
  }, [deltaS, couplingK]);

  // Compute BRT velocities live for SPARC table
  const sparcComputed = useMemo(() => {
    return sparcData.map((d) => {
      const v_brt = d.v_newton * (1 + couplingK * (1 - Math.exp(-deltaS)));
      return {
        ...d,
        v_brt: parseFloat(v_brt.toFixed(1)),
      };
    });
  }, [deltaS, couplingK]);

  // RAR data: g_bar vs g_obs log-log
  const rarData = useMemo(() => {
    const G = 4.3e-3; // G in (km/s)^2 * pc / M_sun
    return sparcData.map((d) => {
      const r_kpc = 10; // characteristic radius
      const r_pc = r_kpc * 1000;
      const M_sun = d.m_bar * 1e9;
      const g_bar = G * M_sun / (r_pc * r_pc);
      const g_obs = (d.v_obs * d.v_obs) / (r_kpc * 3.086e16 / 1e3);
      const g_brt = g_bar * (1 + couplingK * (1 - Math.exp(-deltaS)));
      return {
        galaxy: d.galaxy,
        log_g_bar: parseFloat(Math.log10(Math.max(g_bar, 1e-15)).toFixed(3)),
        log_g_obs: parseFloat(Math.log10(Math.max(g_obs, 1e-15)).toFixed(3)),
        log_g_brt: parseFloat(Math.log10(Math.max(g_brt, 1e-15)).toFixed(3)),
      };
    });
  }, [deltaS, couplingK]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Galaxies</CardTitle>
            <Badge variant="secondary">Rotation Curves</Badge>
            <DerivationBadge status="phenomenological" />
            <DataSourceBadge sourceId="sparc" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">{explanationTexts.galaxies}</p>
        </CardContent>
      </Card>

      {/* Fitted Results from gap9 analysis */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Fitted Results (gap9 Analysis)</CardTitle>
            <DerivationBadge status="phenomenological" />
            <DataSourceBadge sourceId="sparc" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Model comparison */}
            <div>
              <h4 className="text-sm font-medium text-slate-400 mb-2">Model Comparison</h4>
              <Table>
                <TableHeader>
                  <TableRow className="border-slate-700">
                    <TableHead className="text-slate-400">Model</TableHead>
                    <TableHead className="text-slate-400">&chi;&sup2;/dof</TableHead>
                    <TableHead className="text-slate-400">Key Param</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  <TableRow className="border-slate-800 hover:bg-slate-800/50">
                    <TableCell className="font-medium text-indigo-300">BRT (global)</TableCell>
                    <TableCell className="font-mono text-slate-300">{sparcFits.global_brt.chi2_dof.toFixed(2)}</TableCell>
                    <TableCell className="font-mono text-slate-300">k = {sparcFits.global_brt.k.toFixed(3)}, ρ_κ = {sparcFits.global_brt.rho_kappa?.toExponential?.(1) ?? sparcFits.global_brt.a0_brt?.toExponential?.(1) ?? 'N/A'}</TableCell>
                  </TableRow>
                  <TableRow className="border-slate-800 hover:bg-slate-800/50">
                    <TableCell className="font-medium text-emerald-300">MOND</TableCell>
                    <TableCell className="font-mono text-slate-300">{sparcFits.mond.chi2_dof.toFixed(2)}</TableCell>
                    <TableCell className="font-mono text-slate-300">a&#x2080; = {sparcFits.mond.a0.toExponential(2)}</TableCell>
                  </TableRow>
                </TableBody>
              </Table>
              <div className="mt-3 p-3 bg-amber-950/30 rounded-lg border border-amber-800/30">
                <p className="text-xs text-amber-300/80">
                  <strong>Note:</strong> BRT (acceleration-driven) achieves comparable fits to MOND on this 5-galaxy sample. On full SPARC (129 galaxies): BRT wins 52%, MOND 46%. k is a free coupling constant.
                </p>
              </div>
            </div>

            {/* Per-galaxy BRT fits */}
            <div>
              <h4 className="text-sm font-medium text-slate-400 mb-2">Per-Galaxy BRT Fits</h4>
              <Table>
                <TableHeader>
                  <TableRow className="border-slate-700">
                    <TableHead className="text-slate-400">Galaxy</TableHead>
                    <TableHead className="text-slate-400">k</TableHead>
                    <TableHead className="text-slate-400">&Delta;S</TableHead>
                    <TableHead className="text-slate-400">Residual</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {sparcFits.per_galaxy.map((g, i) => (
                    <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                      <TableCell className="text-slate-200 text-sm">{g.name}</TableCell>
                      <TableCell className="font-mono text-slate-300">{g.k.toFixed(3)}</TableCell>
                      <TableCell className="font-mono text-slate-300">{g.deltaS.toFixed(3)}</TableCell>
                      <TableCell className={`font-mono ${Math.abs(g.residual) < 1 ? 'text-emerald-400' : 'text-amber-400'}`}>{g.residual.toFixed(1)}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </div>
          </div>

          {/* Galaxy comparison: Obs vs BRT vs MOND */}
          <h4 className="text-sm font-medium text-slate-400 mt-6 mb-2">Velocity Comparison (SPARC Galaxies)</h4>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-400">Galaxy</TableHead>
                <TableHead className="text-slate-400">V_obs</TableHead>
                <TableHead className="text-slate-400">V_Newton</TableHead>
                <TableHead className="text-indigo-400">V_BRT</TableHead>
                <TableHead className="text-emerald-400">V_MOND</TableHead>
                <TableHead className="text-slate-400">&sigma;</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {sparcFits.comparison.map((g, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{g.name}</TableCell>
                  <TableCell className="font-mono text-slate-300">{g.V_obs}</TableCell>
                  <TableCell className="font-mono text-slate-300">{g.V_newton}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{g.V_brt}</TableCell>
                  <TableCell className="font-mono text-emerald-300">{g.V_mond}</TableCell>
                  <TableCell className="font-mono text-slate-500">{g.V_err}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          {/* UGC 2885 Radial Profile */}
          <h4 className="text-sm font-medium text-slate-400 mt-6 mb-2">UGC 2885 Radial Profile (Fitted)</h4>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={sparcFits.ugc2885_profile.data} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="r_kpc" tick={{ fill: '#94a3b8', fontSize: 12 }} label={{ value: 'Radius (kpc)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 12 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 12 }} label={{ value: 'Velocity (km/s)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 12 } }} domain={[100, 380]} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 11 }} />
                <Scatter dataKey="V_obs" name="Observed" fill="#e2e8f0" shape="circle" />
                <Line type="monotone" dataKey="V_bar" name="Baryonic" stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                <Line type="monotone" dataKey="V_brt" name="BRT Fit" stroke="#818cf8" strokeWidth={2.5} dot={false} />
                <Line type="monotone" dataKey="V_mond" name="MOND" stroke="#34d399" strokeWidth={2} strokeDasharray="8 4" dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
          <div className="mt-2 p-3 bg-sky-950/30 rounded-lg border border-sky-800/30">
            <p className="text-xs text-sky-300/80">
              <strong>Profile fit:</strong> k={sparcFits.ugc2885_profile.fit.k.toFixed(3)}, ρ_κ={sparcFits.ugc2885_profile.fit.rho_kappa?.toExponential?.(1) ?? sparcFits.ugc2885_profile.fit.a0_brt?.toExponential?.(1) ?? 'N/A'}, &chi;&sup2;/dof={sparcFits.ugc2885_profile.fit.chi2_dof.toFixed(2)} (dof={sparcFits.ugc2885_profile.fit.dof}).
              BRT uses density-driven &Delta;S = tanh(ρ_κ/ρ_bar) — bounded response to local density geometry.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Exploratory Mode: Phenomenological Sliders */}
      <h3 className="text-lg font-semibold text-slate-300">Exploratory Mode (Phenomenological)</h3>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('galaxies')}>
        <ParamSlider label="Galactic ΔS" value={deltaS} min={0.01} max={0.5} step={0.01} format={(v) => v.toFixed(3)} onChange={(v) => setParam('galDeltaS', v)} description="Phenomenological galactic drift (not from cosmological formula)" />
        <ParamSlider label="Coupling k (R·C)" value={couplingK} min={0.1} max={2.0} step={0.05} format={(v) => v.toFixed(2)} onChange={(v) => setParam('couplingK', v)} description="Free coupling parameter (not derived from LQG)" />
      </GuidedDemo>

      {/* Rotation Curve */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Rotation Curve (UGC 2885)</CardTitle>
            <ChartTypeBadge type="observational" />
            <DataSourceBadge sourceId="sparc" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={curveData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="radius" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Radius (kpc)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Velocity (km/s)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Scatter dataKey="v_obs" name="Observed (SPARC)" fill="#e2e8f0" shape="circle" />
                <Line type="monotone" dataKey="v_bar" name="Newtonian (Baryons)" stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                <Line type="monotone" dataKey="v_brt_demo" name="BRT Model (live)" stroke="#818cf8" strokeWidth={3} dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
          <p className="text-xs text-slate-400 italic mt-2">V_brt = V_bar &middot; (1 + k &middot; (1 &minus; exp(-&Delta;S))) &mdash; k and &Delta;S are free parameters</p>
        </CardContent>
      </Card>

      {/* RAR Plot */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Radial Acceleration Relation (RAR)</CardTitle>
            <ChartTypeBadge type="derived" />
            <DataSourceBadge sourceId="sparc" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={rarData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="log_g_bar" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'log₁₀(g_bar)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'log₁₀(g_obs)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Scatter dataKey="log_g_obs" name="Observed (SPARC)" fill="#e2e8f0" shape="circle" />
                <Line type="monotone" dataKey="log_g_brt" name="BRT Model" stroke="#818cf8" strokeWidth={2} dot={false} />
                <Line type="monotone" dataKey="log_g_bar" name="1:1 (No DM)" stroke="#f87171" strokeWidth={1} strokeDasharray="5 5" dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
          <div className="mt-3 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-400">
              <strong className="text-indigo-400">RAR:</strong> The Radial Acceleration Relation shows observed gravitational acceleration vs baryonic prediction. Points above the 1:1 line indicate &ldquo;missing mass.&rdquo; BRT explains the offset through coherence coupling without dark matter.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* SPARC Data Table — live-computed BRT values */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">SPARC Galaxy Comparison</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Galaxy</TableHead>
                <TableHead className="text-slate-400">M_bar (10&sup9; M&odot;)</TableHead>
                <TableHead className="text-slate-400">V_obs (flat)</TableHead>
                <TableHead className="text-slate-400">Newtonian</TableHead>
                <TableHead className="text-indigo-400">BRT (computed)</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {sparcComputed.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.galaxy}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.m_bar}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v_obs}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v_newton}</TableCell>
                  <TableCell className="font-mono font-semibold text-indigo-300">{row.v_brt}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <div className="mt-3 p-3 bg-amber-950/30 rounded-lg border border-amber-800/30">
            <p className="text-sm text-amber-300/80">
              <strong>Note:</strong> k is a free coupling parameter (not derived from LQG). With k={couplingK.toFixed(2)} and &Delta;S={deltaS.toFixed(3)}, BRT enhances velocities by ~{((couplingK * (1 - Math.exp(-deltaS))) * 100).toFixed(0)}%. This is phenomenological, not a prediction.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* MOND Comparison — honest status */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Cross-Scale Comparison Status</CardTitle>
            <Badge variant="secondary">Honest Assessment</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Scale</TableHead>
                <TableHead className="text-slate-400">Status</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {mondComparisonData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.scale}</TableCell>
                  <TableCell className="text-sm text-slate-400">{row.note}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-emerald-400">Status:</strong> Acceleration-driven BRT competes with MOND on rotation curves.
              Full SPARC (129 galaxies): BRT &chi;&sup2;/dof = 51.9 vs MOND = 54.4; BRT wins 52% of galaxies.
              BRT uses 2 free params (k, ρ_κ) vs MOND&apos;s 1 (a₀), but BRT&apos;s bounded response (tanh) is structurally distinct from MOND&apos;s algebraic interpolation.
              BRT also handles high-z &ldquo;impossible galaxies&rdquo; (JWST tab) where MOND cannot.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
