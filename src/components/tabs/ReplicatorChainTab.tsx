import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { BRTTooltip } from '../ui/brt-tooltip';
import { replicatorChainData, explanationTexts } from '../../data/datasets';
import { DerivationBadge } from '../ui/derivation-badge';
import { TruthLibraryAnchors } from '../ui/truth-library-anchors';

// Pascal self-feeding trajectory from gap68: block capacity at each iteration
const pascalTrajectory = [
  { step: 0, capacity: 2, tanh: 0.964, label: 'Seed (d=4)' },
  { step: 1, capacity: 10, tanh: 1.000, label: 'C(5,2)' },
  { step: 2, capacity: 42, tanh: 1.000, label: 'C(10,2)−3' },
  { step: 3, capacity: 170, tanh: 1.000, label: 'Saturated' },
];

// d=4 genetic viability from gap68: ONLY d=4 gives viable biology
const geneticViability = [
  { d: 3, codons: 27, aa: 10, ratio: '37.0%', viable: 'Too few AA' },
  { d: 4, codons: 64, aa: 20, ratio: '31.3%', viable: 'Viable (observed)' },
  { d: 5, codons: 125, aa: 35, ratio: '28.0%', viable: 'Explodes — no stable code' },
];

export default function ReplicatorChainTab() {
  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Matter Replicator Chain</CardTitle>
            <Badge variant="secondary">Energy &rarr; Matter &rarr; Life</Badge>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.replicatorChain}</p>
        </CardContent>
      </Card>

      {/* Derivation Chain Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">9-Stage Derivation Chain</CardTitle>
            <Badge variant="outline" className="text-emerald-400 border-emerald-600">Zero Free Parameters</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Stage</TableHead>
                <TableHead className="text-slate-400">Energy Scale</TableHead>
                <TableHead className="text-slate-400">Gap Script</TableHead>
                <TableHead className="text-slate-400">Derived Quantity</TableHead>
                <TableHead className="text-indigo-400">Output</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {replicatorChainData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.stage}</TableCell>
                  <TableCell className="font-mono text-slate-300 text-sm">{row.energy_scale}</TableCell>
                  <TableCell className="font-mono text-emerald-400 text-sm">{row.gap}</TableCell>
                  <TableCell className="font-mono text-slate-300 text-xs">{row.derived}</TableCell>
                  <TableCell className="text-sm text-indigo-300">{row.output}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-emerald-950/30 rounded-lg border border-emerald-800/30">
            <p className="text-sm text-emerald-300/80">
              <strong>Every stage is anchored:</strong> Each row references a specific gap script with verified tests. The chain runs from Planck geometry to self-replicating biology with zero free parameters at every step. This is not a narrative &mdash; it is the derivation chain.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Pascal Self-Feeding from gap68 */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Pascal Self-Feeding (gap68): Universe = First Bite Only</CardTitle>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-400 mb-4">
            The Pascal loop starts at d=4 and diverges: block capacity 2 &rarr; 10 &rarr; 42 &rarr; 170.
            tanh saturates to 1.0 by iteration 1. The universe takes the first bite (d=4) and everything follows.
            No second bite is possible &mdash; no interior fixed point exists.
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Iteration</TableHead>
                <TableHead className="text-slate-400">Block Capacity</TableHead>
                <TableHead className="text-slate-400">tanh(Cap)</TableHead>
                <TableHead className="text-slate-400">Label</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {pascalTrajectory.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-mono text-slate-200">{row.step}</TableCell>
                  <TableCell className="font-mono text-indigo-300 font-bold">{row.capacity}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.tanh.toFixed(3)}</TableCell>
                  <TableCell className="text-sm text-slate-400">{row.label}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-3 bg-indigo-950/30 rounded-lg border border-indigo-800/30">
            <p className="text-xs text-indigo-300/80">
              <strong>Fixed-point theorem (gap68, 25/25 PASS):</strong> Pascal &rarr; &infin;, tanh &rarr; 0, BRT &rarr; 1.
              The composition a&oplus;a has no interior fixed point. Life exists at the first bite only.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Genetic Viability from gap68 */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">d=4 Genetic Viability (gap68 + gap54)</CardTitle>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-400 mb-4">
            Only d=4 gives a viable genetic code: 64 = d&sup3; codons encoding 20 = 2&middot;C(5,2) amino acids with 31.3% usage efficiency.
            d=3 has too few amino acids; d=5 and above explode combinatorially. This is why life uses 4 bases,
            triplet codons, and 20 amino acids &mdash; they are forced by spacetime dimension.
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Dimension d</TableHead>
                <TableHead className="text-slate-400">Codons (d&sup3;)</TableHead>
                <TableHead className="text-slate-400">Amino Acids</TableHead>
                <TableHead className="text-slate-400">Usage Ratio</TableHead>
                <TableHead className="text-slate-400">Status</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {geneticViability.map((row, i) => (
                <TableRow key={i} className={`border-slate-800 hover:bg-slate-800/50 ${row.d === 4 ? 'bg-emerald-950/20' : ''}`}>
                  <TableCell className={`font-mono ${row.d === 4 ? 'text-emerald-400 font-bold' : 'text-slate-300'}`}>{row.d}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.codons}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.aa}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.ratio}</TableCell>
                  <TableCell className={`text-sm ${row.d === 4 ? 'text-emerald-400' : 'text-rose-400'}`}>{row.viable}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-xs text-slate-400">
              <strong className="text-amber-400">gap54 (26/26 PASS):</strong> 64 codons &rarr; 20 amino acids from Pascal at d=4.
              <strong className="text-amber-400 ml-2">gap46 (13/13 PASS):</strong> LUCA genesis &mdash; 4 bases = d, 10 bp/turn = C(5,2), 23 chromosome pairs = |S&#8324;| &minus; 1.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Key Numbers from Derivation Chain */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Key Derived Numbers Across the Chain</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            {[
              { value: '0.800', label: 'Emergence threshold', source: 'gap95' },
              { value: '3', label: 'Fermion generations', source: 'gap95 (χ=6)' },
              { value: '48', label: 'Total fermions (2×|S₄|)', source: 'gap95' },
              { value: '118', label: 'Stable elements', source: 'gap51' },
              { value: '256', label: 'Complete table (2^2d)', source: 'gap99' },
              { value: '25/512', label: 'Ω_b (baryon fraction)', source: 'gap174' },
              { value: '27/5', label: 'DM/baryon ratio', source: 'gap174' },
              { value: '64→20', label: 'Codons → amino acids', source: 'gap54' },
            ].map((item, i) => (
              <div key={i} className="bg-slate-800/50 rounded-lg p-3 border border-slate-700">
                <p className="text-lg font-mono font-bold text-indigo-300">{item.value}</p>
                <p className="text-xs text-slate-400">{item.label}</p>
                <p className="text-xs text-emerald-400/60 mt-1">{item.source}</p>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      <TruthLibraryAnchors
        domainIds={['cosmology', 'nuclear_physics', 'molecular_biology', 'ecology']}
        title="Truth Library: Pipeline Stage Anchors"
        description="Anchored constants spanning the replicator chain — from Planck cosmology through nucleosynthesis to molecular biology and ecology."
      />
    </div>
  );
}
