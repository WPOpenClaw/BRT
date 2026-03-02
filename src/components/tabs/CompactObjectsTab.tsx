import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
  LineChart, Line, ScatterChart, Scatter, Cell, ComposedChart,
} from 'recharts';
import { compactObjectData, explanationTexts } from '../../data/datasets';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

import tovDataFallback from '../../data/python-results/tov-curves.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

export default function CompactObjectsTab() {
  const { params, setParam, loadExample } = useParameters();
  const { data: tovData } = usePipelineResult('tov-curves', tovDataFallback);
  const deltaSCore = params.deltaSCore;
  const pressureFactor = params.pressureFactor;

  const chartData = useMemo(() => {
    return compactObjectData.map((d) => ({
      name: d.name.replace('PSR ', ''),
      observed: d.radius_obs_km,
      standard: d.radius_std_km,
      brt: parseFloat((d.radius_std_km * (1 + pressureFactor / (1 + deltaSCore * 1000))).toFixed(2)),
    }));
  }, [deltaSCore, pressureFactor]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Compact Objects</CardTitle>
            <Badge variant="secondary">Neutron Stars</Badge>
            <DerivationBadge status="phenomenological" />
            <DataSourceBadge sourceId="nicer" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">{explanationTexts.compactObjects}</p>
        </CardContent>
      </Card>

      {/* TOV Mass-Radius Curves (from gap8_tov.py) */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Mass&ndash;Radius Curves (TOV Solver)</CardTitle>
            <DerivationBadge status="derived" />
            <DataSourceBadge sourceId="nicer" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="R" type="number" name="Radius"
                  domain={[8, 18]}
                  tick={{ fill: '#94a3b8', fontSize: 12 }}
                  label={{ value: 'Radius (km)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 12 } }}
                />
                <YAxis
                  dataKey="M" type="number" name="Mass"
                  domain={[0.2, 2.8]}
                  tick={{ fill: '#94a3b8', fontSize: 12 }}
                  label={{ value: 'Mass (M☉)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 12 } }}
                />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 11 }} />
                {/* TOV curves */}
                {tovData.curves.map((curve: { label: string; M: number[]; R: number[]; eos: string; alpha: number }, idx: number) => {
                  const colors: Record<string, string> = { SLy: '#818cf8', APR: '#34d399', DD2: '#fbbf24' };
                  const dashes: Record<number, string> = { 0: '0', 0.03: '5 5', 0.05: '2 2' };
                  const data = curve.M.map((m: number, i: number) => ({ M: m, R: curve.R[i] }));
                  return (
                    <Line
                      key={idx}
                      data={data}
                      dataKey="M"
                      name={curve.label}
                      stroke={colors[curve.eos] || '#94a3b8'}
                      strokeDasharray={dashes[curve.alpha] || '0'}
                      strokeWidth={curve.alpha === 0 ? 2.5 : 1.5}
                      dot={false}
                      type="monotone"
                    />
                  );
                })}
                {/* NICER observations */}
                <Scatter
                  name="NICER"
                  data={tovData.nicer.map((p: { name: string; M: number; R: number }) => ({ M: p.M, R: p.R }))}
                  fill="#e2e8f0"
                  shape="diamond"
                >
                  {tovData.nicer.map((_: unknown, i: number) => (
                    <Cell key={i} fill="#e2e8f0" r={5} />
                  ))}
                </Scatter>
              </ComposedChart>
            </ResponsiveContainer>
          </div>

          {/* TOV Summary Table */}
          <Table className="mt-4">
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-400">EoS</TableHead>
                <TableHead className="text-slate-400">Model</TableHead>
                <TableHead className="text-slate-400">M_max (M&odot;)</TableHead>
                <TableHead className="text-slate-400">R(M_max) (km)</TableHead>
                <TableHead className="text-slate-400">R(1.4 M&odot;) (km)</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {tovData.curves.map((curve: { label: string; eos: string; alpha: number; M_max: number; R_Mmax: number; R_14: number | null }, i: number) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{curve.eos}</TableCell>
                  <TableCell className="text-slate-300 text-sm">{curve.alpha === 0 ? 'GR' : `BRT (α=${curve.alpha})`}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{curve.M_max?.toFixed(3)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{curve.R_Mmax?.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{curve.R_14?.toFixed(2) ?? '—'}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-3 p-3 bg-sky-950/30 rounded-lg border border-sky-800/30">
            <p className="text-xs text-sky-300/80">
              <strong>TOV solver:</strong> Computed from gap8_tov.py using scipy.integrate.solve_ivp.
              BRT modifies the TOV equation: dP/dr &times; (1 &minus; &Delta;S) where &Delta;S = tanh(&alpha;<sub>eff</sub> &times; (&epsilon;/&epsilon;&#x2080;)^0.14).
              Solid lines = GR, dashed = BRT(&alpha;=0.03), dotted = BRT(&alpha;=0.05).
              Diamonds = NICER observations.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Exploratory Mode: Phenomenological Sliders */}
      <h3 className="text-lg font-semibold text-slate-300">Exploratory Mode (Phenomenological)</h3>

      {/* Guided Demo */}
      <GuidedDemo onLoadExample={() => loadExample('compact')}>
        <ParamSlider label="Core ΔS" value={deltaSCore} min={0.0001} max={0.01} step={0.0001} format={(v) => v.toFixed(4)} onChange={(v) => setParam('deltaSCore', v)} description="ΔS → 0 in neutron star core" />
        <ParamSlider label="BRT Pressure Factor" value={pressureFactor} min={0.1} max={3.0} step={0.1} format={(v) => v.toFixed(2)} onChange={(v) => setParam('pressureFactor', v)} description="Free pressure factor P (not derived)" />
      </GuidedDemo>

      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Neutron Star Radii</CardTitle>
            <ChartTypeBadge type="observational" />
            <DataSourceBadge sourceId="nicer" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="name" tick={{ fill: '#94a3b8', fontSize: 14 }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Radius (km)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} domain={[8, 16]} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Bar dataKey="observed" name="Observed (NICER)" fill="#e2e8f0" />
                <Bar dataKey="standard" name="Standard EoS" fill="#f87171" />
                <Bar dataKey="brt" name="BRT Model (live)" fill="#818cf8" />
              </BarChart>
            </ResponsiveContainer>
          </div>
          <p className="text-xs text-slate-400 italic mt-2">R_BRT = R_std &times; (1 + P / (1 + &Delta;S&times;10&sup3;)) &mdash; P is a free parameter</p>
        </CardContent>
      </Card>

      {/* NICER Data Table — live-computed R_BRT */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">NICER Neutron Star Observations</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Pulsar</TableHead>
                <TableHead className="text-slate-400">Mass (M&odot;)</TableHead>
                <TableHead className="text-slate-400">R_obs (km)</TableHead>
                <TableHead className="text-slate-400">R_std (km)</TableHead>
                <TableHead className="text-indigo-400">R_BRT (computed)</TableHead>
                <TableHead className="text-slate-400">EoS</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {chartData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{compactObjectData[i].name}</TableCell>
                  <TableCell className="font-mono text-slate-300">{compactObjectData[i].mass_solar}</TableCell>
                  <TableCell className="font-mono text-slate-300">{compactObjectData[i].radius_obs_km}</TableCell>
                  <TableCell className="font-mono text-slate-300">{compactObjectData[i].radius_std_km}</TableCell>
                  <TableCell className="font-mono font-semibold text-indigo-300">{row.brt}</TableCell>
                  <TableCell className="text-slate-300">{compactObjectData[i].eos}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <div className="mt-3 p-3 bg-amber-950/30 rounded-lg border border-amber-800/30">
            <p className="text-sm text-amber-300/80">
              <strong>Note:</strong> P is a free pressure factor (not derived from LQG). The &Delta;S &rarr; 0 limit in neutron star cores is physically motivated but the enhancement magnitude depends entirely on the choice of P.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
