import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, LineChart, Line, ReferenceLine, Cell,
} from 'recharts';
import { DerivationBadge } from '../ui/derivation-badge';
import { BRTTooltip } from '../ui/brt-tooltip';

import fallbackData from '../../data/python-results/fe-ni-bridge.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

const RESOLUTION_COLORS: Record<string, string> = {
  'RESOLVED': '#22c55e',
  'PARTIAL': '#fbbf24',
  'OPEN': '#ef4444',
};

export default function FeNiBridgeTab() {
  const { data } = usePipelineResult('fe-ni-bridge', fallbackData);
  const {
    resolutions,
    binding_energy_curve,
    bridge_factor,
    hydrogenase,
    chain_stages,
    neutrino_masses,
    alpha_correction,
    nuclear_geometry,
  } = data as typeof fallbackData;

  // Binding energy chart data with plateau highlighting
  const beData = useMemo(() =>
    binding_energy_curve.map(d => ({
      ...d,
      fill: (d as { highlight?: boolean }).highlight ? '#f59e0b' : '#6366f1',
    })),
    [binding_energy_curve]
  );

  // Bridge factor applications chart
  const bridgeApps = useMemo(() =>
    bridge_factor.applications.map(app => ({
      name: app.observable,
      gap: app.gap,
      oldError: parseFloat(app.old_error) || 100,
      newError: parseFloat(app.new_error) || 0,
    })),
    [bridge_factor]
  );

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between flex-wrap gap-2">
            <CardTitle className="text-xl text-indigo-300">
              Fe-Ni Bridge: Nuclear Geometry to Life
            </CardTitle>
            <div className="flex gap-2">
              <DerivationBadge status="derived" />
              <Badge variant="outline" className="border-green-600 text-green-400">
                73/73 PASS
              </Badge>
            </div>
          </div>
          <p className="text-sm text-slate-400 mt-1">
            gap135 + gap136: Four truth audit tensions resolved by Fe-Ni geometry.
            The same d=4 structure that fixes 1/α, neutrino masses, and binding energy
            appears in life's oldest enzyme — [NiFe]-hydrogenase.
          </p>
        </CardHeader>
      </Card>

      {/* Four Tensions Resolved */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-amber-300">Four Tensions Resolved</CardTitle>
          <p className="text-xs text-slate-500">gap134 flagged → gap135 resolved. Zero new parameters.</p>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {resolutions.map((r, i) => (
              <div key={i} className="bg-slate-800 rounded-lg p-4 border border-slate-700">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-sm font-semibold text-slate-200">{r.tension}</span>
                  <Badge className="text-xs" style={{
                    backgroundColor: RESOLUTION_COLORS[r.status] + '20',
                    color: RESOLUTION_COLORS[r.status],
                    borderColor: RESOLUTION_COLORS[r.status],
                  }}>
                    {r.status}
                  </Badge>
                </div>
                <div className="space-y-1 text-xs">
                  <div className="flex justify-between">
                    <span className="text-red-400">Old: {r.old_value}</span>
                    <span className="text-red-400/60">{r.old_error}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-green-400">New: {r.new_value}</span>
                    <span className="text-green-400/60">{r.new_error}</span>
                  </div>
                  <div className="text-slate-400 mt-1 border-t border-slate-700 pt-1">
                    {r.method}
                  </div>
                  {r.improvement && (
                    <div className="text-amber-400">{r.improvement}× improvement</div>
                  )}
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* 1/α Correction */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-indigo-300">1/α = 137 + 9/250 = 137.036 (gap172, 6 ppb)</CardTitle>
          <p className="text-xs text-slate-500">
            First-order: 1/C(2d,2) = 1/28 = Z(Ni)/magic. Second-order: 1/28 + 1/3500 = 9/250
            with expansion parameter 1/N&sup3;_Sakharov = 1/125 (gap172, 18/18 PASS).
            Supersedes the integer-137 framing at 350&times; — the headline closure (May 2026).
          </p>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-3 gap-4 mb-4">
            <div className="bg-slate-800 rounded p-3 text-center">
              <div className="text-2xl font-mono text-red-400">{alpha_correction.old_value}</div>
              <div className="text-xs text-slate-500">Old BRT (integer)</div>
              <div className="text-xs text-red-400">{alpha_correction.old_error_ppm} ppm error</div>
            </div>
            <div className="bg-slate-800 rounded p-3 text-center border border-green-600/30">
              <div className="text-2xl font-mono text-green-400">{alpha_correction.corrected_value.toFixed(5)}</div>
              <div className="text-xs text-slate-500">Ni-corrected</div>
              <div className="text-xs text-green-400">{alpha_correction.new_error_ppm} ppm error</div>
            </div>
            <div className="bg-slate-800 rounded p-3 text-center">
              <div className="text-2xl font-mono text-slate-300">{alpha_correction.experimental}</div>
              <div className="text-xs text-slate-500">CODATA 2022</div>
              <div className="text-xs text-slate-400">reference</div>
            </div>
          </div>
          <div className="text-center text-amber-400 text-sm">
            {alpha_correction.improvement_factor}× improvement: {alpha_correction.correction_term}
          </div>
        </CardContent>
      </Card>

      {/* Binding Energy Curve */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-amber-300">Nuclear Binding Energy Curve</CardTitle>
          <p className="text-xs text-slate-500">
            Peak at Ni-62 (Z={nuclear_geometry.Ni.Z}=C(8,2)=magic), not Fe-56.
            Plateau width = C(d,2) = {nuclear_geometry.plateau_width} mass units.
          </p>
        </CardHeader>
        <CardContent>
          <ResponsiveContainer width="100%" height={320}>
            <LineChart data={beData} margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
              <XAxis
                dataKey="A"
                stroke="#94a3b8"
                label={{ value: 'Mass Number A', position: 'insideBottom', offset: -5, fill: '#94a3b8' }}
              />
              <YAxis
                stroke="#94a3b8"
                domain={[7.0, 9.0]}
                label={{ value: 'BE/A (MeV)', angle: -90, position: 'insideLeft', fill: '#94a3b8' }}
              />
              <Tooltip content={<BRTTooltip />} />
              <ReferenceLine
                x={62}
                stroke="#f59e0b"
                strokeDasharray="5 5"
                label={{ value: 'Ni-62 peak', fill: '#f59e0b', fontSize: 11 }}
              />
              <ReferenceLine
                x={56}
                stroke="#6366f1"
                strokeDasharray="5 5"
                label={{ value: 'Fe-56', fill: '#6366f1', fontSize: 11 }}
              />
              <Line
                type="monotone"
                dataKey="BE_A"
                stroke="#818cf8"
                strokeWidth={2}
                dot={(props) => {
                  const { cx = 0, cy = 0, payload } = props as { cx?: number; cy?: number; payload?: { highlight?: boolean; peak?: boolean } };
                  if (payload?.peak) {
                    return <circle key={`${cx}-${cy}`} cx={cx} cy={cy} r={6} fill="#f59e0b" stroke="#fbbf24" strokeWidth={2} />;
                  }
                  if (payload?.highlight) {
                    return <circle key={`${cx}-${cy}`} cx={cx} cy={cy} r={5} fill="#f59e0b" stroke="#f59e0b80" strokeWidth={1} />;
                  }
                  return <circle key={`${cx}-${cy}`} cx={cx} cy={cy} r={3} fill="#6366f1" />;
                }}
                name="BE/A (MeV)"
              />
            </LineChart>
          </ResponsiveContainer>
          <div className="flex justify-center gap-6 mt-2 text-xs text-slate-400">
            <span><span className="inline-block w-3 h-3 rounded-full bg-amber-500 mr-1" /> Fe-Ni plateau (A=56-62)</span>
            <span><span className="inline-block w-3 h-3 rounded-full bg-indigo-500 mr-1" /> Other nuclei</span>
          </div>
        </CardContent>
      </Card>

      {/* Neutrino Masses */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-emerald-300">Neutrino Masses: Bridge Factor 2/3</CardTitle>
          <p className="text-xs text-slate-500">
            Same (q-1)/q = 2/3 that fixed θ₁₃ and δ_CP now fixes Σm_ν
          </p>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-4">
            <div className="bg-slate-800 rounded p-3 text-center">
              <div className="text-lg font-mono text-red-400">{neutrino_masses.old_sum}</div>
              <div className="text-xs text-slate-500">Old Σm_ν (eV)</div>
              <div className="text-xs text-red-400">below floor</div>
            </div>
            <div className="bg-slate-800 rounded p-3 text-center border border-green-600/30">
              <div className="text-lg font-mono text-green-400">{neutrino_masses.corrected_sum}</div>
              <div className="text-xs text-slate-500">Corrected Σm_ν (eV)</div>
              <div className="text-xs text-green-400">above floor</div>
            </div>
            <div className="bg-slate-800 rounded p-3 text-center">
              <div className="text-lg font-mono text-blue-400">{neutrino_masses.oscillation_floor}</div>
              <div className="text-xs text-slate-500">Oscillation floor (eV)</div>
              <div className="text-xs text-blue-400">normal ordering</div>
            </div>
            <div className="bg-slate-800 rounded p-3 text-center">
              <div className="text-lg font-mono text-purple-400">{neutrino_masses.desi_bound}</div>
              <div className="text-xs text-slate-500">DESI DR2 bound (eV)</div>
              <div className="text-xs text-purple-400">95% CL</div>
            </div>
          </div>
          <div className="bg-slate-800 rounded p-3">
            <div className="text-xs text-slate-400 mb-2">Individual masses (variety-weighted 1:4:13):</div>
            <div className="flex gap-4 justify-center text-sm font-mono">
              <span className="text-slate-300">m₁ = {neutrino_masses.individual.m1} eV</span>
              <span className="text-slate-300">m₂ = {neutrino_masses.individual.m2} eV</span>
              <span className="text-slate-300">m₃ = {neutrino_masses.individual.m3} eV</span>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Bridge Factor */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-violet-300">Bridge Factor (q-1)/q = 2/3</CardTitle>
          <p className="text-xs text-slate-500">
            {bridge_factor.derivation}
          </p>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-400">Gap</TableHead>
                <TableHead className="text-slate-400">Observable</TableHead>
                <TableHead className="text-slate-400">Before bridge</TableHead>
                <TableHead className="text-slate-400">After bridge</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {bridge_factor.applications.map((app, i) => (
                <TableRow key={i} className="border-slate-700">
                  <TableCell className="text-indigo-400 font-mono text-xs">{app.gap}</TableCell>
                  <TableCell className="text-slate-300">{app.observable}</TableCell>
                  <TableCell className="text-red-400">{app.old_error}</TableCell>
                  <TableCell className="text-green-400">{app.new_error}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* [NiFe]-Hydrogenase */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-teal-300">[NiFe]-Hydrogenase: Life's Oldest Catalyst</CardTitle>
          <p className="text-xs text-slate-500">
            Pre-LUCA enzyme. {hydrogenase.reaction}. Ref: {hydrogenase.reference}
          </p>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Active site diagram */}
            <div className="bg-slate-800 rounded p-4">
              <div className="text-xs text-slate-400 mb-2">Active Site Structure</div>
              <pre className="text-xs text-teal-300 font-mono leading-relaxed">
{`       Cys─S    S─Cys
          \\  /
      Cys─Ni    Fe─CO
          /  \\    |
       Cys─S    CN⁻
                 |
                CN⁻

  Ni: 4 Cys (tetrahedral)
  Fe: 2 Cys + CO + 2 CN⁻ (octahedral)
  Ratio: Ni(4)/Fe(6) = 2/3 = (q-1)/q`}
              </pre>
            </div>

            {/* d=4 connections */}
            <div className="bg-slate-800 rounded p-4">
              <div className="text-xs text-slate-400 mb-2">d=4 Connections</div>
              <Table>
                <TableHeader>
                  <TableRow className="border-slate-700">
                    <TableHead className="text-slate-400 text-xs">Component</TableHead>
                    <TableHead className="text-slate-400 text-xs">Count</TableHead>
                    <TableHead className="text-slate-400 text-xs">d=4 Expression</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {hydrogenase.d4_connections.map((conn, i) => (
                    <TableRow key={i} className="border-slate-700">
                      <TableCell className="text-slate-300 text-xs">{conn.component}</TableCell>
                      <TableCell className="text-amber-400 font-mono text-xs">{conn.count}</TableCell>
                      <TableCell className="text-indigo-400 text-xs">{conn.d4}</TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Nine-Stage Chain */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-orange-300">Nine-Stage Chain: d=4 → Life</CardTitle>
          <p className="text-xs text-slate-500">
            9 = q² = total active site components. Each stage follows from d=4 geometry.
          </p>
        </CardHeader>
        <CardContent>
          <div className="space-y-2">
            {chain_stages.map((stage, i) => (
              <div key={i} className="flex items-start gap-3 bg-slate-800 rounded p-3">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-indigo-600/30 border border-indigo-500/50 flex items-center justify-center text-sm font-bold text-indigo-300">
                  {stage.stage}
                </div>
                <div>
                  <div className="text-sm font-semibold text-slate-200">{stage.name}</div>
                  <div className="text-xs text-slate-400">{stage.result}</div>
                </div>
                {i < chain_stages.length - 1 && (
                  <div className="ml-auto text-slate-600">→</div>
                )}
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Nuclear Geometry Summary */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-slate-300">Nuclear Geometry: Fe + Ni = 54 = 2q³</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-3 gap-4 text-center">
            <div className="bg-slate-800 rounded p-4">
              <div className="text-3xl font-mono text-indigo-400">Fe</div>
              <div className="text-xl font-mono text-slate-300">Z = {nuclear_geometry.Fe.Z}</div>
              <div className="text-xs text-slate-400">{nuclear_geometry.Fe.formula}</div>
              <div className="text-xs text-slate-500 mt-1">d⁶ electrons = C(d,2)</div>
            </div>
            <div className="bg-slate-800 rounded p-4 border border-amber-600/30">
              <div className="text-3xl font-mono text-amber-400">Ni</div>
              <div className="text-xl font-mono text-slate-300">Z = {nuclear_geometry.Ni.Z}</div>
              <div className="text-xs text-slate-400">{nuclear_geometry.Ni.formula}</div>
              <div className="text-xs text-slate-500 mt-1">d⁸ electrons = 2d</div>
            </div>
            <div className="bg-slate-800 rounded p-4">
              <div className="text-3xl font-mono text-teal-400">Co</div>
              <div className="text-xl font-mono text-slate-300">Z = {nuclear_geometry.Co.Z}</div>
              <div className="text-xs text-slate-400">{nuclear_geometry.Co.formula}</div>
              <div className="text-xs text-slate-500 mt-1">between Fe and Ni</div>
            </div>
          </div>
          <div className="mt-4 text-center text-sm text-slate-400">
            Plateau width: {nuclear_geometry.Ni.isotope} − {nuclear_geometry.Fe.isotope} = {nuclear_geometry.plateau_width} = {nuclear_geometry.plateau_formula}
          </div>
          <div className="mt-2 text-center text-xs text-slate-500">
            Magic numbers: {nuclear_geometry.magic_numbers.join(', ')}
            <span className="text-amber-400 ml-2">(28 = C(8,2) = Ni)</span>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
