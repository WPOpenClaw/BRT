import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, Bar, Scatter,
} from 'recharts';
import { qgpData, explanationTexts } from '../../data/datasets';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';
import { ReferenceLine } from 'recharts';
import { TruthLibraryAnchors } from '../ui/truth-library-anchors';

import latticeDataFallback from '../../data/python-results/lattice-qcd.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

export default function QGPTab() {
  const { params, setParam, loadExample } = useParameters();
  const { data: latticeData } = usePipelineResult('lattice-qcd', latticeDataFallback);
  const driftScale = params.driftScale;
  const viscosityFactor = params.viscosityFactor;

  const chartData = useMemo(() => {
    // Phenomenological model: assign a ΔS based on temperature scaling
    // Higher temperature → higher drift (more disrupted)
    const maxTemp = 400;
    return qgpData.map((d) => {
      const baseDeltaS = 0.85 * (d.temperature_MeV / maxTemp);
      const adjustedDeltaS = Math.min(baseDeltaS * driftScale, 0.99);
      const trust = Math.exp(-adjustedDeltaS);
      // Phenomenological v2 adjustment: scale observed values
      const v2_adjusted = d.v2_obs * viscosityFactor * (1 - 0.1 * adjustedDeltaS);
      // Phenomenological η/s adjustment
      const etaS_adjusted = d.etaS_obs * (1 + 0.2 * (adjustedDeltaS - baseDeltaS)) / viscosityFactor;
      return {
        centrality: d.centrality,
        v2_obs: d.v2_obs,
        v2_brt: parseFloat(v2_adjusted.toFixed(4)),
        etaS_obs: d.etaS_obs,
        etaS_brt: parseFloat(Math.max(etaS_adjusted, 0.08).toFixed(3)),
        deltaS: parseFloat(adjustedDeltaS.toFixed(3)),
        trust: parseFloat(trust.toFixed(3)),
        temperature_MeV: d.temperature_MeV,
      };
    });
  }, [driftScale, viscosityFactor]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Quark&ndash;Gluon Plasma</CardTitle>
            <Badge variant="secondary">Elliptic Flow</Badge>
            <Badge variant="secondary">&eta;/s</Badge>
            <DerivationBadge status="phenomenological" />
            <DataSourceBadge sourceId="alice_v2" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.qgp}</p>
        </CardContent>
      </Card>

      {/* Lattice QCD Fit (from gap10 analysis) */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Lattice QCD Fit (HotQCD 2014)</CardTitle>
            <DerivationBadge status="phenomenological" />
            <DataSourceBadge sourceId="hotqcd_2014" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Pressure p/T^4 fit */}
            <div className="h-64">
              <h4 className="text-sm font-medium text-slate-400 mb-2">Pressure p/T&#x2074; vs Temperature</h4>
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={latticeData.data_points} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="T_MeV" tick={{ fill: '#94a3b8', fontSize: 12 }} label={{ value: 'T (MeV)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 12 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 12 }} label={{ value: 'p/T⁴', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 12 } }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 11 }} />
                  <Scatter dataKey="p_T4_obs" name="HotQCD (obs)" fill="#e2e8f0" shape="circle" />
                  <Line type="monotone" dataKey="p_T4_brt" name="BRT Fit" stroke="#818cf8" strokeWidth={2.5} dot={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>

            {/* Sigma and DeltaS profiles */}
            <div className="h-64">
              <h4 className="text-sm font-medium text-slate-400 mb-2">&sigma;(T) and &Delta;S(T) Profiles</h4>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={latticeData.profile} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="T_MeV" tick={{ fill: '#94a3b8', fontSize: 12 }} label={{ value: 'T (MeV)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 12 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 12 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 11 }} />
                  <Line type="monotone" dataKey="deltaS" name="ΔS(T)" stroke="#818cf8" strokeWidth={2} dot={{ r: 3 }} />
                  <Line type="monotone" dataKey="coherence" name="Coherence" stroke="#34d399" strokeWidth={2} dot={{ r: 3 }} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* η/s prediction */}
          <div className="h-64 mt-6">
            <h4 className="text-sm font-medium text-slate-400 mb-2">Shear Viscosity &eta;/s from BRT</h4>
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={latticeData.eta_s} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="T_MeV" tick={{ fill: '#94a3b8', fontSize: 12 }} label={{ value: 'T (MeV)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 12 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 12 }} label={{ value: 'η/s', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 12 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 11 }} />
                <Line type="monotone" dataKey="eta_s" name="BRT η/s" stroke="#fbbf24" strokeWidth={2.5} dot={{ r: 3 }} />
                <ReferenceLine y={latticeData.KSS_bound} stroke="#f87171" strokeDasharray="8 4" label={{ value: 'KSS bound (1/4π)', fill: '#f87171', fontSize: 11, position: 'insideBottomRight' }} />
              </LineChart>
            </ResponsiveContainer>
          </div>

          {/* Fit quality */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-4">
            <div className="bg-slate-800/50 rounded-lg p-3 text-center">
              <p className="text-xs text-slate-400">&chi;&sup2;/dof</p>
              <p className="text-lg font-mono text-indigo-300">{latticeData.fit_quality.chi2_dof.toFixed(3)}</p>
            </div>
            <div className="bg-slate-800/50 rounded-lg p-3 text-center">
              <p className="text-xs text-slate-400">T_onset</p>
              <p className="text-lg font-mono text-slate-300">{latticeData.fit_params.T_onset.toFixed(0)} MeV</p>
            </div>
            <div className="bg-slate-800/50 rounded-lg p-3 text-center">
              <p className="text-xs text-slate-400">Width</p>
              <p className="text-lg font-mono text-slate-300">{latticeData.fit_params.w.toFixed(0)} MeV</p>
            </div>
            <div className="bg-slate-800/50 rounded-lg p-3 text-center">
              <p className="text-xs text-slate-400">&gamma;</p>
              <p className="text-lg font-mono text-slate-300">{latticeData.fit_params.gamma.toFixed(2)}</p>
            </div>
          </div>

          <div className="mt-3 p-3 bg-sky-950/30 rounded-lg border border-sky-800/30">
            <p className="text-xs text-sky-300/80">
              <strong>Lattice QCD fit:</strong> BRT models the QGP crossover via &sigma;(T) = ((T&minus;T_onset)/w)^&gamma; with &Delta;S = tanh(&sigma;).
              Fit to 16 HotQCD 2014 data points ({latticeData.fit_quality.n_pts} observables: pressure + trace anomaly). {latticeData.fit_quality.n_params} free parameters.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Exploratory Mode: Phenomenological Sliders */}
      <h3 className="text-lg font-semibold text-slate-300">Exploratory Scaling (Phenomenological)</h3>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('qgp')}>
        <ParamSlider label="Drift Scale" value={driftScale} min={0.5} max={2.0} step={0.1} format={(v) => v.toFixed(1)} onChange={(v) => setParam('driftScale', v)} description="Phenomenological QGP drift scale" />
        <ParamSlider label="Viscosity Factor" value={viscosityFactor} min={0.5} max={2.0} step={0.1} format={(v) => v.toFixed(1)} onChange={(v) => setParam('viscosityFactor', v)} description="Phenomenological viscosity scaling" />
      </GuidedDemo>

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Elliptic Flow v&#x2082;</CardTitle>
            <ChartTypeBadge type="observational" />
            <DataSourceBadge sourceId="alice_v2" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={chartData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="centrality" tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: 'Centrality', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 13 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: 'v₂ (elliptic flow)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 13 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 13 }} />
                <Scatter dataKey="v2_obs" name="Observed (ALICE)" fill="#e2e8f0" shape="circle" />
                <Line type="monotone" dataKey="v2_brt" name="BRT Adjusted (live)" stroke="#818cf8" strokeWidth={3} dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-6">
            <div className="h-64">
              <h4 className="text-sm font-medium text-slate-400 mb-2">Shear Viscosity &eta;/s vs Centrality</h4>
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={chartData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="centrality" tick={{ fill: '#94a3b8', fontSize: 13 }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 13 }} domain={[0, 0.3]} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 13 }} />
                  <Bar dataKey="etaS_obs" name="Observed η/s" fill="#f87171" opacity={0.6} />
                  <Line type="monotone" dataKey="etaS_brt" name="BRT η/s (live)" stroke="#34d399" strokeWidth={2} dot={{ r: 3 }} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
            <div className="h-64">
              <h4 className="text-sm font-medium text-slate-400 mb-2">Trust = exp(-&Delta;S) vs Centrality</h4>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={chartData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="centrality" tick={{ fill: '#94a3b8', fontSize: 13 }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 13 }} domain={[0, 1]} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Line type="monotone" dataKey="trust" name="Trust" stroke="#fbbf24" strokeWidth={2} dot={{ r: 4 }} />
                  <Line type="monotone" dataKey="deltaS" name={'ΔS'} stroke="#818cf8" strokeWidth={2} strokeDasharray="5 5" dot={{ r: 3 }} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="mt-4 p-3 bg-amber-950/30 rounded-lg border border-amber-800/30">
            <p className="text-xs text-amber-300/80">
              <strong>Note:</strong> No BRT formula derives v&#x2082; or &eta;/s from first principles. The adjustments shown are phenomenological scaling of observed values. The &Delta;S values assigned to each centrality bin are illustrative, not computed from LQG.
            </p>
          </div>
          <div className="mt-2 p-3 bg-sky-950/30 rounded-lg border border-sky-800/30">
            <p className="text-xs text-sky-300/80">
              <strong>Lattice QCD data:</strong> The HotQCD 2014 fit (16 temperature points, 130&ndash;400 MeV) with &sigma;(T) onset model is shown above in the &ldquo;Lattice QCD Fit&rdquo; section.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* QGP Data Table — observed values + live adjustments */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">QGP Centrality Data</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Centrality</TableHead>
                <TableHead className="text-slate-400">T (MeV)</TableHead>
                <TableHead className="text-slate-400">v&sub2; (obs)</TableHead>
                <TableHead className="text-indigo-400">v&sub2; (adjusted)</TableHead>
                <TableHead className="text-slate-400">&eta;/s (obs)</TableHead>
                <TableHead className="text-indigo-400">&eta;/s (adjusted)</TableHead>
                <TableHead className="text-slate-400">&Delta;S (assigned)</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {chartData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.centrality}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.temperature_MeV}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v2_obs.toFixed(3)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.v2_brt.toFixed(3)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.etaS_obs.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.etaS_brt.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-500">{row.deltaS.toFixed(3)}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      <TruthLibraryAnchors
        domainIds={['nuclear_physics', 'particle_physics', 'statistical_mechanics']}
        title="Truth Library: Nuclear & QGP Anchors"
        description="Anchored constants from AME 2020, PDG 2024, and NIST CODATA — binding energies, quark masses, thermodynamic constants."
      />
    </div>
  );
}
