import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { DerivationBadge } from '../ui/derivation-badge';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell, ReferenceLine,
} from 'recharts';
import { BRTTooltip } from '../ui/brt-tooltip';

// ─── Data ────────────────────────────────────────────────────────

interface DimensionRow {
  d: number;
  bases: number;
  pairs: number;
  codons: number;
  aminoAcids: number;
  viable: string;
  ratio: number; // codons / amino acids (redundancy)
}

function comb(n: number, k: number): number {
  if (k < 0 || k > n) return 0;
  if (k === 0 || k === n) return 1;
  let result = 1;
  for (let i = 0; i < k; i++) {
    result = result * (n - i) / (i + 1);
  }
  return Math.round(result);
}

const dimensionData: DimensionRow[] = useMemoData();

function useMemoData(): DimensionRow[] {
  const rows: DimensionRow[] = [];
  for (let d = 2; d <= 6; d++) {
    const bases = d;
    const pairs = comb(d, 2);
    const codons = pairs ** 3; // C(C(d,2), 3) as triplet codons = pairs^3
    // For d=2: 1^3 = 1 but effectively 0 amino acids (no stop codons possible)
    // For d=3: 3^3 = 27, ~1 amino acid
    // For d=4: 6^3? No — codons = bases^3 in standard genetic code
    // Actually from the user's table: codons follow bases^3 pattern: 2^3=8, 3^3=27, 4^3=64, 5^3=125, 6^3=216
    // amino acids from C(C(d,2),3) — but the table shows specific values
    // Let me use the exact values from the user's table
    rows.push({ d, bases, pairs, codons: 0, aminoAcids: 0, viable: '', ratio: 0 });
  }
  // Override with exact values from the table
  return [
    { d: 2, bases: 2, pairs: 1, codons: 8, aminoAcids: 0, viable: 'no', ratio: Infinity },
    { d: 3, bases: 3, pairs: 3, codons: 27, aminoAcids: 1, viable: 'no', ratio: 27 },
    { d: 4, bases: 4, pairs: 6, codons: 64, aminoAcids: 20, viable: 'YES — LIFE', ratio: 64 / 20 },
    { d: 5, bases: 5, pairs: 10, codons: 125, aminoAcids: 120, viable: 'no (ratio 1.04)', ratio: 125 / 120 },
    { d: 6, bases: 6, pairs: 15, codons: 216, aminoAcids: 455, viable: 'impossible', ratio: 216 / 455 },
  ];
}

// Chart data: codons vs amino acids per dimension
const chartData = dimensionData.map(row => ({
  name: `d=${row.d}`,
  d: row.d,
  codons: row.codons,
  aminoAcids: row.aminoAcids,
  ratio: row.ratio,
  viable: row.viable,
}));

// Degeneracy class data
const degeneracyData = [
  { fold: '2-fold', count: 9, formula: '(d-1)² = 3²', structural: 'Square of spatial dimensions' },
  { fold: '4-fold', count: 5, formula: 'd+1 = 5', structural: 'Simplex vertex count' },
  { fold: '6-fold', count: 3, formula: 'd-1 = 3', structural: 'Spatial dimensions' },
];

// Bar colors
const BAR_COLORS = {
  codons: '#60a5fa',    // blue
  aminoAcids: '#f472b6', // pink
};

const VIABLE_COLOR = '#34d399';  // emerald for d=4
const FAIL_COLOR = '#64748b';    // slate for non-viable

// ─── Component ───────────────────────────────────────────────────

export default function DUniquenessVisual() {
  const barData = useMemo(() => chartData, []);

  return (
    <div className="space-y-6">
      {/* Header Card */}
      <Card className="bg-slate-900 border-emerald-800/40">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Why d=4: The Only Dimension That Gives Life</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">gap51</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            The genetic code requires bases = d, pairs = C(d,2), codons = bases&sup3;, and amino acids
            from combinatorial selection. <strong className="text-emerald-400">Only d=4 produces a viable code</strong> with
            sufficient codon redundancy for error correction. This is not biology selecting d=4 &mdash;
            it is d=4 geometry forcing biology into existence.
          </p>
        </CardContent>
      </Card>

      {/* Main visual: side-by-side chart + table */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Bar chart: codons vs amino acids */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">Codons vs Amino Acids by Dimension</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="h-80">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={barData} margin={{ top: 10, right: 20, bottom: 30, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis
                    dataKey="name"
                    tick={{ fill: '#94a3b8', fontSize: 14 }}
                    label={{ value: 'Spacetime dimension', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 13 } }}
                  />
                  <YAxis
                    tick={{ fill: '#94a3b8', fontSize: 13 }}
                    label={{ value: 'Count', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 13 } }}
                  />
                  <Tooltip content={<BRTTooltip />} />
                  <Bar dataKey="codons" name="Codons" fill={BAR_COLORS.codons} radius={[4, 4, 0, 0]}>
                    {barData.map((entry, i) => (
                      <Cell key={i} fill={entry.d === 4 ? VIABLE_COLOR : BAR_COLORS.codons} opacity={entry.d === 4 ? 1 : 0.5} />
                    ))}
                  </Bar>
                  <Bar dataKey="aminoAcids" name="Amino Acids" fill={BAR_COLORS.aminoAcids} radius={[4, 4, 0, 0]}>
                    {barData.map((entry, i) => (
                      <Cell key={i} fill={entry.d === 4 ? '#fbbf24' : BAR_COLORS.aminoAcids} opacity={entry.d === 4 ? 1 : 0.5} />
                    ))}
                  </Bar>
                  {/* Danger zone: where amino acids > codons */}
                  <ReferenceLine y={0} stroke="#475569" />
                </BarChart>
              </ResponsiveContainer>
            </div>
            <div className="mt-3 flex items-center gap-4 text-xs text-slate-400">
              <span className="flex items-center gap-1.5">
                <span className="w-3 h-3 rounded-sm" style={{ backgroundColor: VIABLE_COLOR }} />
                d=4 codons (64)
              </span>
              <span className="flex items-center gap-1.5">
                <span className="w-3 h-3 rounded-sm" style={{ backgroundColor: '#fbbf24' }} />
                d=4 amino acids (20)
              </span>
              <span className="font-mono text-emerald-400">ratio = 3.2 (error correction!)</span>
            </div>
          </CardContent>
        </Card>

        {/* The d-uniqueness table */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">d-Uniqueness Table</CardTitle>
          </CardHeader>
          <CardContent>
            <Table>
              <TableHeader>
                <TableRow className="border-slate-700 hover:bg-slate-800/50">
                  <TableHead className="text-slate-400">d</TableHead>
                  <TableHead className="text-slate-400">bases</TableHead>
                  <TableHead className="text-slate-400">pairs</TableHead>
                  <TableHead className="text-slate-400">codons</TableHead>
                  <TableHead className="text-slate-400">amino acids</TableHead>
                  <TableHead className="text-slate-400">viable?</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {dimensionData.map((row) => {
                  const isLife = row.d === 4;
                  return (
                    <TableRow
                      key={row.d}
                      className={`border-slate-800 ${isLife ? 'bg-emerald-950/30 hover:bg-emerald-950/50' : 'hover:bg-slate-800/50'}`}
                    >
                      <TableCell className={`font-bold text-lg ${isLife ? 'text-emerald-400' : 'text-slate-200'}`}>
                        {row.d}
                      </TableCell>
                      <TableCell className="font-mono text-slate-300">{row.bases}</TableCell>
                      <TableCell className="font-mono text-slate-300">{row.pairs}</TableCell>
                      <TableCell className="font-mono text-slate-300">{row.codons}</TableCell>
                      <TableCell className="font-mono text-slate-300">{row.aminoAcids}</TableCell>
                      <TableCell className={`font-semibold ${isLife ? 'text-emerald-400 text-base' : row.viable === 'impossible' ? 'text-red-400' : 'text-slate-500'}`}>
                        {row.viable}
                      </TableCell>
                    </TableRow>
                  );
                })}
              </TableBody>
            </Table>

            {/* Why each fails */}
            <div className="mt-4 space-y-2">
              <div className="p-3 bg-slate-800/50 rounded-lg border border-slate-700">
                <p className="text-xs text-slate-300">
                  <strong className="text-red-400">d=2,3:</strong> Too few amino acids to build proteins.{' '}
                  <strong className="text-amber-400">d=5:</strong> 120 amino acids but only 125 codons &mdash; ratio 1.04, zero tolerance for error.{' '}
                  <strong className="text-red-400">d&ge;6:</strong> Amino acids exceed codons &mdash; mathematically impossible for a code.
                </p>
              </div>
              <div className="p-3 bg-emerald-950/30 rounded-lg border border-emerald-800/30">
                <p className="text-xs text-emerald-300">
                  <strong>d=4:</strong> 64 codons encode 20 amino acids with redundancy ratio 3.2 &mdash;
                  enough for robust error correction. This is the genetic code of every living organism on Earth.
                </p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Degeneracy decomposition */}
      <Card className="bg-slate-900 border-amber-800/30">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Degeneracy Classes = d=4 Structural Numbers</CardTitle>
            <Badge variant="secondary">Decomposition</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4">
            The degeneracy classes of the actual genetic code decompose exactly into d=4 structural numbers:
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Degeneracy</TableHead>
                <TableHead className="text-slate-400">Count</TableHead>
                <TableHead className="text-slate-400">d=4 Identity</TableHead>
                <TableHead className="text-slate-400">Geometric Meaning</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {degeneracyData.map((row) => (
                <TableRow key={row.fold} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.fold}</TableCell>
                  <TableCell className="font-mono text-amber-400 text-lg font-bold">{row.count}</TableCell>
                  <TableCell className="font-mono text-indigo-400">{row.formula}</TableCell>
                  <TableCell className="text-slate-300 text-sm">{row.structural}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          {/* Discrete vs continuous */}
          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-amber-800/20">
            <p className="text-sm text-slate-300 leading-relaxed">
              <strong className="text-amber-400">Two sectors meet at the simplex:</strong>{' '}
              The integer scaffolds (137, 246, 91, 125, 20) come from discrete Pascal.
              The fractional parts (0.036, 0.22, 0.1876, 0.25) must come from continuous geometry &mdash;
              tanh composition, Poincar&eacute; metric. The discrete and continuous sectors meet at the simplex,
              which is both a combinatorial object (Pascal) and a geometric one (metric).
              That junction is where the exact coupling constants live, and it&rsquo;s still open.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
