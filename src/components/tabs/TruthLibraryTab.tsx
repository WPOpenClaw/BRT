import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, BarChart, Bar, Cell, Legend,
} from 'recharts';
import { DerivationBadge } from '../ui/derivation-badge';
import { BRTTooltip } from '../ui/brt-tooltip';

import truthLibraryFallback from '../../data/python-results/truth-library.json';
import { usePipelineResult } from '../../hooks/usePipelineResult';

const PHASE_LABELS: Record<number, string> = {
  1: 'Phase 1: Cosmology & Biology',
  2: 'Phase 2: Astrophysics & QM',
  3: 'Phase 3: Classical & Applied',
  4: 'Phase 4: All Science',
};

const PHASE_COLORS: Record<number, string> = {
  1: '#818cf8', // indigo
  2: '#60a5fa', // blue
  3: '#34d399', // emerald
  4: '#fbbf24', // amber
};

function formatNumber(n: unknown): string {
  if (typeof n !== 'number') return String(n);
  if (Math.abs(n) < 0.001 || Math.abs(n) > 1e6) return n.toExponential(4);
  if (Number.isInteger(n)) return n.toString();
  return n.toPrecision(6);
}

export default function TruthLibraryTab() {
  const { data } = usePipelineResult('truth-library', truthLibraryFallback);
  const [selectedDomain, setSelectedDomain] = useState<string | null>(null);

  const { domains, summary, crossDomain } = data as typeof truthLibraryFallback;

  // Group domains by phase for the bar chart
  const phaseData = useMemo(() => {
    const phases: Record<number, { phase: number; label: string; domains: number; checks: number; anchors: number }> = {};
    for (const d of domains) {
      if (!phases[d.phase]) {
        phases[d.phase] = {
          phase: d.phase,
          label: PHASE_LABELS[d.phase] || `Phase ${d.phase}`,
          domains: 0,
          checks: 0,
          anchors: 0,
        };
      }
      phases[d.phase].domains++;
      phases[d.phase].checks += d.checks;
      phases[d.phase].anchors += d.anchorCount;
    }
    return Object.values(phases).sort((a, b) => a.phase - b.phase);
  }, [domains]);

  // Build scatter data: expected vs computed for all anchors
  const scatterData = useMemo(() => {
    const points: { expected: number; computed: number; domain: string; claim: string; phase: number }[] = [];
    for (const d of domains) {
      for (const a of d.anchors) {
        if (typeof a.computed === 'number' && typeof a.expected === 'number' && a.expected !== 0) {
          // Normalize to ratio for cross-scale comparison
          points.push({
            expected: a.expected,
            computed: a.computed,
            domain: d.name,
            claim: a.claim,
            phase: d.phase,
          });
        }
      }
    }
    return points;
  }, [domains]);

  // Selected domain details
  const selectedData = useMemo(() => {
    if (!selectedDomain) return null;
    return domains.find(d => d.id === selectedDomain) || null;
  }, [selectedDomain, domains]);

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between flex-wrap gap-2">
            <CardTitle className="text-xl text-indigo-300">Universal Truth Library</CardTitle>
            <DerivationBadge status="derived" />
          </div>
          <p className="text-sm text-slate-400 mt-1">
            Machine-verified, hash-chained knowledge graph across {summary.totalDomains} scientific domains.
            Every constant anchored from authoritative sources (NIST, CODATA, PDG, AME, IAU).
          </p>
        </CardHeader>
      </Card>

      {/* Peer-Review Explainer */}
      <Card className="bg-slate-900 border-emerald-800">
        <CardHeader>
          <CardTitle className="text-lg text-emerald-300">How to Read This Page</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="space-y-3">
              <h4 className="text-sm font-medium text-slate-200">What the scores mean</h4>
              <div className="space-y-2 text-sm">
                <div className="flex items-center gap-2">
                  <Badge className="bg-green-900 text-green-300 border-green-700 min-w-[90px] justify-center">CONFIRMED</Badge>
                  <span className="text-slate-400">BRT value matches experiment within stated precision</span>
                </div>
                <div className="flex items-center gap-2">
                  <Badge className="bg-yellow-900 text-yellow-300 border-yellow-700 min-w-[90px] justify-center">CAUTION</Badge>
                  <span className="text-slate-400">Match exists but interpretation or scale-dependence needs care</span>
                </div>
                <div className="flex items-center gap-2">
                  <Badge className="bg-red-900 text-red-300 border-red-700 min-w-[90px] justify-center">INCORRECT</Badge>
                  <span className="text-slate-400">BRT prediction contradicts experiment beyond error bars</span>
                </div>
                <div className="flex items-center gap-2">
                  <Badge className="bg-slate-700 text-slate-300 border-slate-600 min-w-[90px] justify-center">UNTESTED</Badge>
                  <span className="text-slate-400">Prediction awaits experimental measurement (e.g., r = 0.0035)</span>
                </div>
              </div>
            </div>
            <div className="space-y-3">
              <h4 className="text-sm font-medium text-slate-200">What &quot;zero free parameters&quot; means</h4>
              <p className="text-sm text-slate-400">
                Every derived result is computed from d = 4 and the PG(2,F&#x2083;) incidence matrix alone.
                No fitting, no tuning, no adjustable constants. The computation IS the verification:
                if you run the script, you get the number. If the number matches experiment, the
                derivation is confirmed. If it doesn&apos;t, the theory is wrong.
              </p>
              <h4 className="text-sm font-medium text-slate-200">How to verify independently</h4>
              <p className="text-sm text-slate-400">
                Clone the repo, run any gap script. Each prints PASS/FAIL tests comparing BRT
                arithmetic against published experimental values. No GPU, no special libraries &mdash;
                just Python + NumPy. See{' '}
                <a href="https://github.com/WPOpenClaw/BRT/blob/main/REPRODUCE.md"
                   className="text-indigo-400 hover:text-indigo-300 underline"
                   target="_blank" rel="noopener noreferrer">REPRODUCE.md</a>.
              </p>
            </div>
          </div>
          <div className="border-t border-slate-700 pt-3">
            <p className="text-xs text-slate-500">
              Current audit (gap134, 45/45 PASS): {summary.totalPassed} checks across {summary.totalDomains} domains.
              All drift-zero: every BRT-computed value exactly reproduces the anchored experimental constant.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Summary Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <Card className="bg-slate-900 border-slate-700">
          <CardContent className="pt-4 text-center">
            <div className="text-3xl font-bold text-indigo-400">{summary.totalDomains}</div>
            <div className="text-sm text-slate-400">Domains</div>
          </CardContent>
        </Card>
        <Card className="bg-slate-900 border-slate-700">
          <CardContent className="pt-4 text-center">
            <div className="text-3xl font-bold text-emerald-400">{summary.totalAnchors}</div>
            <div className="text-sm text-slate-400">Anchored Constants</div>
          </CardContent>
        </Card>
        <Card className="bg-slate-900 border-slate-700">
          <CardContent className="pt-4 text-center">
            <div className="text-3xl font-bold text-green-400">{summary.totalPassed}/{summary.totalChecks}</div>
            <div className="text-sm text-slate-400">Checks Passed</div>
          </CardContent>
        </Card>
        <Card className="bg-slate-900 border-slate-700">
          <CardContent className="pt-4 text-center">
            <div className="text-3xl font-bold text-green-400">{summary.allDriftZero ? 'YES' : 'NO'}</div>
            <div className="text-sm text-slate-400">All Drift-Zero</div>
          </CardContent>
        </Card>
      </div>

      {/* Phase breakdown bar chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-slate-200">Absorption Phases</CardTitle>
        </CardHeader>
        <CardContent>
          <ResponsiveContainer width="100%" height={250}>
            <BarChart data={phaseData} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
              <XAxis type="number" stroke="#94a3b8" />
              <YAxis type="category" dataKey="label" width={200} stroke="#94a3b8" tick={{ fontSize: 12 }} />
              <Tooltip content={<BRTTooltip />} />
              <Legend />
              <Bar dataKey="checks" fill="#34d399" name="Checks Passed" />
              <Bar dataKey="anchors" fill="#818cf8" name="Anchors" />
            </BarChart>
          </ResponsiveContainer>
        </CardContent>
      </Card>

      {/* Domain grid — click to expand */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-slate-200">Domain Grid</CardTitle>
          <p className="text-xs text-slate-500">Click a domain to see its verified anchors</p>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-2">
            {domains.map(d => (
              <button
                key={d.id}
                onClick={() => setSelectedDomain(selectedDomain === d.id ? null : d.id)}
                className={`p-3 rounded-lg border text-left transition-all ${
                  selectedDomain === d.id
                    ? 'border-indigo-400 bg-indigo-950'
                    : 'border-slate-700 bg-slate-800 hover:border-slate-500'
                }`}
              >
                <div className="text-sm font-medium text-slate-200 truncate">{d.name}</div>
                <div className="flex items-center gap-2 mt-1">
                  <Badge
                    className="text-xs"
                    style={{ backgroundColor: PHASE_COLORS[d.phase] + '33', color: PHASE_COLORS[d.phase], border: `1px solid ${PHASE_COLORS[d.phase]}55` }}
                  >
                    P{d.phase}
                  </Badge>
                  <span className="text-xs text-green-400">{d.passed}/{d.checks}</span>
                </div>
              </button>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Selected domain detail */}
      {selectedData && (
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <div className="flex items-center justify-between flex-wrap gap-2">
              <CardTitle className="text-lg text-indigo-300">{selectedData.name}</CardTitle>
              <Badge variant="outline" className="text-green-400 border-green-700">
                {selectedData.passed}/{selectedData.checks} verified
              </Badge>
            </div>
            {selectedData.sources.length > 0 && (
              <p className="text-xs text-slate-500">
                Sources: {selectedData.sources.join(' · ')}
              </p>
            )}
          </CardHeader>
          <CardContent>
            <div className="overflow-x-auto">
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead className="text-slate-400">Claim</TableHead>
                    <TableHead className="text-slate-400 text-right">Computed</TableHead>
                    <TableHead className="text-slate-400 text-right">Expected</TableHead>
                    <TableHead className="text-slate-400">Detail</TableHead>
                    <TableHead className="text-slate-400 text-center">Status</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {selectedData.anchors.map((a, i) => (
                    <TableRow key={i}>
                      <TableCell className="text-slate-300 text-sm">{a.claim}</TableCell>
                      <TableCell className="text-right font-mono text-sm text-slate-300">
                        {formatNumber(a.computed)}
                      </TableCell>
                      <TableCell className="text-right font-mono text-sm text-slate-300">
                        {formatNumber(a.expected)}
                      </TableCell>
                      <TableCell className="text-xs text-slate-400">{a.delta}</TableCell>
                      <TableCell className="text-center">
                        <Badge className={a.status === 'PASS'
                          ? 'bg-green-900 text-green-300 border-green-700'
                          : 'bg-red-900 text-red-300 border-red-700'
                        }>
                          {a.status}
                        </Badge>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </div>
          </CardContent>
        </Card>
      )}

      {/* Verification scatter: expected vs computed */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-slate-200">Anchor Verification Scatter</CardTitle>
          <p className="text-xs text-slate-500">
            Every point should sit on the y=x line. Deviations indicate drift. Colored by absorption phase.
          </p>
        </CardHeader>
        <CardContent>
          <ResponsiveContainer width="100%" height={400}>
            <ScatterChart margin={{ top: 10, right: 20, bottom: 40, left: 20 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
              <XAxis
                type="number"
                dataKey="expected"
                name="Expected"
                stroke="#94a3b8"
                scale="log"
                domain={['auto', 'auto']}
                label={{ value: 'Expected Value', position: 'bottom', fill: '#94a3b8', offset: 20 }}
              />
              <YAxis
                type="number"
                dataKey="computed"
                name="Computed"
                stroke="#94a3b8"
                scale="log"
                domain={['auto', 'auto']}
                label={{ value: 'Computed Value', angle: -90, position: 'insideLeft', fill: '#94a3b8' }}
              />
              <Tooltip
                content={({ payload }) => {
                  if (!payload || payload.length === 0) return null;
                  const p = payload[0].payload;
                  return (
                    <div className="bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 shadow-xl text-sm">
                      <div className="font-medium text-slate-200">{p.claim}</div>
                      <div className="text-slate-400 text-xs">{p.domain}</div>
                      <div className="text-xs mt-1 text-slate-300">
                        Expected: {formatNumber(p.expected)} | Computed: {formatNumber(p.computed)}
                      </div>
                    </div>
                  );
                }}
              />
              <Scatter data={scatterData} shape="circle">
                {scatterData.map((entry, i) => (
                  <Cell key={i} fill={PHASE_COLORS[entry.phase] || '#818cf8'} fillOpacity={0.7} r={4} />
                ))}
              </Scatter>
            </ScatterChart>
          </ResponsiveContainer>
        </CardContent>
      </Card>

      {/* Universal patterns */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-lg text-slate-200">Universal Mathematical Patterns</CardTitle>
          <p className="text-xs text-slate-500">
            How many of the {summary.totalDomains} domains exhibit each mathematical pattern
          </p>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
            {Object.entries(summary.universalPatterns).map(([key, count]) => {
              const labels: Record<string, string> = {
                exponentialDecay: 'Exponential Decay',
                powerLaws: 'Power Laws',
                conservationLaws: 'Conservation Laws',
                waveEquations: 'Wave Equations',
                boundedResponse: 'Bounded Response',
              };
              const colors: Record<string, string> = {
                exponentialDecay: '#f87171',
                powerLaws: '#fbbf24',
                conservationLaws: '#34d399',
                waveEquations: '#60a5fa',
                boundedResponse: '#818cf8',
              };
              return (
                <div
                  key={key}
                  className="p-3 rounded-lg border border-slate-700 bg-slate-800 text-center"
                >
                  <div className="text-2xl font-bold" style={{ color: colors[key] }}>
                    {count}
                  </div>
                  <div className="text-xs text-slate-400 mt-1">{labels[key] || key}</div>
                  <div className="text-xs text-slate-500">domains</div>
                </div>
              );
            })}
          </div>
        </CardContent>
      </Card>

      {/* Cross-domain finding */}
      {crossDomain && (
        <Card className="bg-slate-900 border-indigo-800">
          <CardHeader>
            <CardTitle className="text-lg text-indigo-300">Cross-Domain Finding</CardTitle>
          </CardHeader>
          <CardContent>
            <blockquote className="border-l-4 border-indigo-500 pl-4 text-slate-300 italic">
              {crossDomain.finding}
            </blockquote>
            <div className="grid grid-cols-3 gap-4 mt-4">
              <div className="text-center p-3 bg-slate-800 rounded-lg">
                <div className="text-xl font-bold text-green-400">
                  {crossDomain.level1.passed}/{crossDomain.level1.total}
                </div>
                <div className="text-xs text-slate-400">L1: Structural</div>
              </div>
              <div className="text-center p-3 bg-slate-800 rounded-lg">
                <div className="text-xl font-bold text-green-400">
                  {crossDomain.level2.passed}/{crossDomain.level2.total}
                </div>
                <div className="text-xs text-slate-400">L2: Numerical</div>
              </div>
              <div className="text-center p-3 bg-slate-800 rounded-lg">
                <div className="text-xl font-bold text-blue-400">
                  {crossDomain.level3.bounded_domains}
                </div>
                <div className="text-xs text-slate-400">L3: Bounded Domains</div>
              </div>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
}
