import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip,
  Legend, ResponsiveContainer, BarChart, Bar, Cell,
  ReferenceLine,
} from 'recharts';
import { DerivationBadge } from '../ui/derivation-badge';

import fallbackData from '../../data/python-results/iron-cross-domain.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

const MATCH_COLORS: Record<string, string> = {
  'IDENTICAL':   '#22c55e',
  'ISOMORPHIC':  '#60a5fa',
  'SATURATES':   '#fbbf24',
  'BOUNDED':     '#f97316',
  'DERIVED':     '#818cf8',
};

const DOMAIN_ICONS: Record<string, string> = {
  'Nuclear Physics': 'Nuclear',
  'Statistical Mechanics (Ferromagnetism)': 'Ferromagnetism',
  'Solid State Physics': 'Solid State',
  'Stellar Nucleosynthesis': 'Stellar',
  'Biochemistry (Hemoglobin)': 'Hemoglobin',
  'Astrophysics (X-ray)': 'X-ray',
  'Materials Science': 'Materials',
  'Electromagnetism': 'EM',
};

const DOMAIN_MATCH_TYPES: Record<string, string> = {
  'Nuclear Physics': 'SATURATES',
  'Statistical Mechanics (Ferromagnetism)': 'IDENTICAL',
  'Solid State Physics': 'BOUNDED',
  'Stellar Nucleosynthesis': 'SATURATES',
  'Biochemistry (Hemoglobin)': 'ISOMORPHIC',
  'Astrophysics (X-ray)': 'DERIVED',
  'Materials Science': 'BOUNDED',
  'Electromagnetism': 'IDENTICAL',
};

export default function IronCrossDomainTab() {
  const { data } = usePipelineResult('gap25_iron_cross_domain', fallbackData);
  const { domains, tests, summary } = data as typeof fallbackData;

  // Ferromagnetism tanh curve
  const ferroCurve = useMemo(() => {
    const ferroDomain = domains.find(d => d.domain.includes('Ferromagnetism'));
    if (!ferroDomain || !('curve' in ferroDomain)) return [];
    return (ferroDomain as { curve: Array<{ sigma: number; M_Ms: number }> }).curve;
  }, [domains]);

  // Hemoglobin curve
  const hbCurve = useMemo(() => {
    const hbDomain = domains.find(d => d.domain.includes('Hemoglobin'));
    if (!hbDomain || !('curve' in hbDomain)) return [];
    return (hbDomain as { curve: Array<{ pO2: number; Y_Hill: number; sigma: number }> }).curve;
  }, [domains]);

  // Debye curve
  const debyeCurve = useMemo(() => {
    const ssDomain = domains.find(d => d.domain.includes('Solid State'));
    if (!ssDomain || !('curve' in ssDomain)) return [];
    return (ssDomain as { curve: Array<{ T_K: number; C_V_ratio: number }> }).curve;
  }, [domains]);

  // Nuclear BE/A data
  const nuclearData = useMemo(() => {
    const nucDomain = domains.find(d => d.domain === 'Nuclear Physics');
    if (!nucDomain || !('nuclei_bea' in nucDomain)) return [];
    const bea = (nucDomain as { nuclei_bea: Record<string, number> }).nuclei_bea;
    return Object.entries(bea)
      .map(([name, value]) => ({
        name,
        bea: value,
        isFe: name === 'Fe-56',
        A: parseInt(name.split('-')[1]) || 0,
      }))
      .sort((a, b) => a.A - b.A);
  }, [domains]);

  // Test results grouped by domain
  const domainResults = useMemo(() => {
    const grouped: Record<string, { passed: number; total: number }> = {};
    for (const domain of domains) {
      const domainTests = tests.filter(t =>
        domain.domain.includes(t.domain) || t.domain.includes(domain.domain.split(' (')[0])
      );
      grouped[domain.domain] = {
        passed: domainTests.filter(t => t.status === 'PASS').length,
        total: domainTests.length,
      };
    }
    return grouped;
  }, [domains, tests]);

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between flex-wrap gap-2">
            <CardTitle className="text-xl text-indigo-300">
              Iron (Fe): Cross-Domain BRT Validation
            </CardTitle>
            <DerivationBadge status="derived" />
          </div>
          <p className="text-sm text-slate-400 mt-1">
            Iron spans <span className="text-indigo-300 font-bold">8 independent physics domains</span> and
            sits at a natural saturation point in every one — validating
            <span className="text-green-400 font-mono"> ΔS = tanh(σ)</span> as a universal bound.
            Ferromagnetism provides an <span className="text-green-400">EXACT tanh identity</span> with zero free parameters.
          </p>
        </CardHeader>
      </Card>

      {/* Domain summary cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        {domains.map((domain) => {
          const matchType = DOMAIN_MATCH_TYPES[domain.domain] || 'BOUNDED';
          const color = MATCH_COLORS[matchType] || '#94a3b8';
          const shortName = DOMAIN_ICONS[domain.domain] || domain.domain;
          const result = domainResults[domain.domain];
          return (
            <Card key={domain.domain} className="bg-slate-900 border-slate-700">
              <CardContent className="pt-4 pb-3">
                <div className="text-center">
                  <div className="text-xs text-slate-500 mb-1">{shortName}</div>
                  {result && result.total > 0 ? (
                    <div className="text-2xl font-bold" style={{ color }}>
                      {result.passed}/{result.total}
                    </div>
                  ) : (
                    <div className="text-2xl font-bold text-slate-500">--</div>
                  )}
                  <Badge
                    className="text-[10px] mt-1"
                    style={{
                      backgroundColor: color + '22',
                      color,
                      border: `1px solid ${color}55`,
                    }}
                  >
                    {matchType}
                  </Badge>
                </div>
              </CardContent>
            </Card>
          );
        })}
      </div>

      {/* Overall result */}
      <Card className="bg-slate-900 border-green-800">
        <CardContent className="pt-4">
          <div className="flex items-center justify-between">
            <div>
              <div className="text-sm text-slate-400">Total Tests</div>
              <div className="text-3xl font-bold text-green-400">
                {summary.passed}/{summary.total_tests} PASS
              </div>
            </div>
            <div className="text-right">
              <div className="text-sm text-slate-400">Domains Tested</div>
              <div className="text-3xl font-bold text-indigo-400">{summary.domains_tested}</div>
            </div>
            <div className="text-right">
              <div className="text-sm text-slate-400">Exact tanh</div>
              <div className="text-3xl font-bold text-green-400">{summary.tanh_identical_count}</div>
            </div>
            <div className="text-right">
              <div className="text-sm text-slate-400">Isomorphic</div>
              <div className="text-3xl font-bold text-blue-400">{summary.tanh_isomorphic_count}</div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Ferromagnetism chart — EXACT tanh */}
      {ferroCurve.length > 0 && (
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-lg text-slate-200">
              Ferromagnetism: M/M<sub>s</sub> = tanh(μB/k<sub>B</sub>T)
            </CardTitle>
            <p className="text-xs text-slate-500">
              <span className="text-green-400 font-bold">EXACT tanh identity</span> — zero free parameters.
              μ<sub>B</sub> is fundamental (NIST/CODATA). This IS BRT's ΔS = tanh(σ).
            </p>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={ferroCurve} margin={{ top: 10, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="sigma"
                  stroke="#94a3b8"
                  label={{ value: 'σ = μB/k_BT', position: 'bottom', fill: '#94a3b8', offset: 15 }}
                />
                <YAxis
                  stroke="#94a3b8"
                  domain={[-1.1, 1.1]}
                  label={{ value: 'M/M_s = tanh(σ)', angle: -90, position: 'insideLeft', fill: '#94a3b8' }}
                />
                <Tooltip
                  contentStyle={{ background: '#1e293b', border: '1px solid #475569', borderRadius: 8 }}
                  formatter={(value: number) => [value.toFixed(4), 'M/M_s']}
                />
                <ReferenceLine y={1} stroke="#22c55e44" strokeDasharray="4 4" />
                <ReferenceLine y={-1} stroke="#22c55e44" strokeDasharray="4 4" />
                <ReferenceLine y={0} stroke="#475569" />
                <Line type="monotone" dataKey="M_Ms" stroke="#22c55e" strokeWidth={3} dot={false} name="tanh(σ)" />
              </LineChart>
            </ResponsiveContainer>
            <p className="text-xs text-slate-500 mt-2 text-center">
              The bounded response |M/M<sub>s</sub>| &lt; 1 is guaranteed by the tanh structure.
              Iron ferromagnetism independently discovered BRT's core identity.
            </p>
          </CardContent>
        </Card>
      )}

      {/* Nuclear BE/A — Iron Peak */}
      {nuclearData.length > 0 && (
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-lg text-slate-200">
              Nuclear Binding Energy: The Iron Peak
            </CardTitle>
            <p className="text-xs text-slate-500">
              Fe-56 marks the maximum binding energy per nucleon — stellar fusion cannot
              proceed past iron exothermically. The iron peak is a hard saturation bound.
            </p>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={nuclearData} margin={{ top: 10, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="name"
                  stroke="#94a3b8"
                  tick={{ fontSize: 10, fill: '#94a3b8' }}
                  angle={-45}
                  textAnchor="end"
                  height={60}
                />
                <YAxis
                  stroke="#94a3b8"
                  domain={[6, 9]}
                  label={{ value: 'BE/A (MeV)', angle: -90, position: 'insideLeft', fill: '#94a3b8' }}
                />
                <Tooltip
                  contentStyle={{ background: '#1e293b', border: '1px solid #475569', borderRadius: 8 }}
                  formatter={(value: number) => [`${value.toFixed(4)} MeV`, 'BE/A']}
                />
                <Bar dataKey="bea" radius={[4, 4, 0, 0]}>
                  {nuclearData.map((entry, i) => (
                    <Cell key={i} fill={entry.isFe ? '#f59e0b' : '#818cf8'} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
            <p className="text-xs text-slate-500 mt-2 text-center">
              <span className="text-amber-400 font-bold">Fe-56</span> (highlighted) at 8.7903 MeV —
              the saturation ceiling of nuclear binding. Supernovae happen because fusion past iron is endothermic.
            </p>
          </CardContent>
        </Card>
      )}

      {/* Hemoglobin O₂ binding */}
      {hbCurve.length > 0 && (
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-lg text-slate-200">
              Hemoglobin O<sub>2</sub> Binding: Hill Sigmoid = tanh
            </CardTitle>
            <p className="text-xs text-slate-500">
              4 Fe<sup>2+</sup> heme groups bind O<sub>2</sub> with cooperative saturation.
              The Hill equation Y = p<sup>n</sup>/(p<sup>n</sup> + P50<sup>n</sup>) is{' '}
              <span className="text-blue-400">isomorphic to tanh</span> under variable substitution.
            </p>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={hbCurve} margin={{ top: 10, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="pO2"
                  stroke="#94a3b8"
                  label={{ value: 'pO₂ (mmHg)', position: 'bottom', fill: '#94a3b8', offset: 15 }}
                />
                <YAxis
                  stroke="#94a3b8"
                  domain={[0, 1.05]}
                  label={{ value: 'Y (O₂ saturation)', angle: -90, position: 'insideLeft', fill: '#94a3b8' }}
                />
                <Tooltip
                  contentStyle={{ background: '#1e293b', border: '1px solid #475569', borderRadius: 8 }}
                  formatter={(value: number) => [value.toFixed(4), 'Saturation']}
                />
                <ReferenceLine y={1} stroke="#60a5fa44" strokeDasharray="4 4" />
                <ReferenceLine x={26} stroke="#f9731644" strokeDasharray="4 4" label={{ value: 'P50', fill: '#f97316', fontSize: 10 }} />
                <Line type="monotone" dataKey="Y_Hill" stroke="#f87171" strokeWidth={3} dot={false} name="Hill equation" />
              </LineChart>
            </ResponsiveContainer>
            <p className="text-xs text-slate-500 mt-2 text-center">
              Oxygen-hemoglobin dissociation curve. Y approaches 1 asymptotically — bounded saturation.
              Iron (Fe<sup>2+</sup>) is the functional center enabling O<sub>2</sub> transport in blood.
            </p>
          </CardContent>
        </Card>
      )}

      {/* Debye specific heat */}
      {debyeCurve.length > 0 && (
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-lg text-slate-200">
              Debye Specific Heat: C<sub>V</sub> Saturates at Dulong-Petit
            </CardTitle>
            <p className="text-xs text-slate-500">
              Iron's Debye temperature Θ<sub>D</sub> = 470 K. At high T, C<sub>V</sub> →
              3Nk<sub>B</sub> (bounded above). Another saturation pattern.
            </p>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={debyeCurve} margin={{ top: 10, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="T_K"
                  stroke="#94a3b8"
                  label={{ value: 'Temperature (K)', position: 'bottom', fill: '#94a3b8', offset: 15 }}
                />
                <YAxis
                  stroke="#94a3b8"
                  domain={[0, 1.1]}
                  label={{ value: 'C_V / 3Nk_B', angle: -90, position: 'insideLeft', fill: '#94a3b8' }}
                />
                <Tooltip
                  contentStyle={{ background: '#1e293b', border: '1px solid #475569', borderRadius: 8 }}
                  formatter={(value: number) => [value.toFixed(4), 'C_V/C_max']}
                />
                <ReferenceLine y={1} stroke="#fbbf2444" strokeDasharray="4 4" label={{ value: 'Dulong-Petit', fill: '#fbbf24', fontSize: 10 }} />
                <Line type="monotone" dataKey="C_V_ratio" stroke="#fbbf24" strokeWidth={2} dot={false} name="Debye model" />
              </LineChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      )}

      {/* Test results table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-slate-200">All Tests</CardTitle>
          <p className="text-xs text-slate-500">
            Quantitative verification across all 8 domains
          </p>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead className="text-slate-400">Test</TableHead>
                  <TableHead className="text-slate-400">Domain</TableHead>
                  <TableHead className="text-slate-400 text-right">Computed</TableHead>
                  <TableHead className="text-slate-400 text-right">Expected</TableHead>
                  <TableHead className="text-slate-400 text-right">Error %</TableHead>
                  <TableHead className="text-slate-400 text-center">Status</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {tests.map((test, i) => (
                  <TableRow key={i}>
                    <TableCell className="text-slate-300 text-sm">{test.name}</TableCell>
                    <TableCell className="text-slate-400 text-sm">{test.domain}</TableCell>
                    <TableCell className="font-mono text-sm text-slate-300 text-right">
                      {typeof test.computed === 'number' && Math.abs(test.computed) < 0.01
                        ? test.computed.toExponential(3)
                        : test.computed.toFixed(4)}
                    </TableCell>
                    <TableCell className="font-mono text-sm text-slate-300 text-right">
                      {typeof test.expected === 'number' && Math.abs(test.expected) < 0.01
                        ? test.expected.toExponential(3)
                        : test.expected.toFixed(4)}
                    </TableCell>
                    <TableCell className="font-mono text-sm text-slate-300 text-right">
                      {test.error_pct.toFixed(3)}%
                    </TableCell>
                    <TableCell className="text-center">
                      <Badge
                        className="text-xs"
                        style={{
                          backgroundColor: test.status === 'PASS' ? '#22c55e22' : '#ef444422',
                          color: test.status === 'PASS' ? '#22c55e' : '#ef4444',
                          border: `1px solid ${test.status === 'PASS' ? '#22c55e55' : '#ef444455'}`,
                        }}
                      >
                        {test.status}
                      </Badge>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </div>
        </CardContent>
      </Card>

      {/* Finding */}
      <Card className="bg-indigo-950 border-indigo-800">
        <CardContent className="pt-6">
          <blockquote className="border-l-4 border-indigo-500 pl-4 text-lg text-indigo-200 italic">
            "{summary.finding}"
          </blockquote>
          <p className="text-xs text-slate-500 mt-3">
            Result from <span className="font-mono">gap25_iron_unified.py</span> —
            {summary.total_tests} tests across {summary.domains_tested} domains.
            Iron is the single strongest cross-domain validation element for BRT.
          </p>
        </CardContent>
      </Card>
    </div>
  );
}
