import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, ReferenceLine, Area,
} from 'recharts';
import { replicatorChainData, explanationTexts } from '../../data/datasets';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { TruthLibraryAnchors } from '../ui/truth-library-anchors';

export default function ReplicatorChainTab() {
  const chartData = replicatorChainData.map((d, i) => ({
    stage: d.stage,
    index: i,
    deltaS: d.deltaS,
    Ce: d.Ce,
    R: d.R,
    C: d.C,
    trust: parseFloat(Math.exp(-d.deltaS).toFixed(4)),
    Ms: parseFloat((d.R * d.C).toFixed(4)),
  }));

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Replicator Chain</CardTitle>
            <Badge variant="secondary">Energy &rarr; Matter Pipeline</Badge>
            <DerivationBadge status="illustrative" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.replicatorChain}</p>
        </CardContent>
      </Card>

      {/* Pipeline Visualization */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Coherence Evolution Through Cosmic Pipeline</CardTitle>
            <ChartTypeBadge type="model" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={chartData} margin={{ top: 5, right: 20, bottom: 45, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="stage" tick={{ fill: '#94a3b8', fontSize: 13 }} angle={-30} textAnchor="end" interval={0} height={60} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 13 }} domain={[0, 1]} label={{ value: 'Value', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 13 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 13 }} />
                <Area type="monotone" dataKey="Ce" name="Coherence (C_e)" fill="#818cf8" fillOpacity={0.15} stroke="#818cf8" strokeWidth={3} dot={{ r: 5 }} />
                <Line type="monotone" dataKey="deltaS" name="Bounded Drift (ΔS)" stroke="#f87171" strokeWidth={2} dot={{ r: 4 }} />
                <Line type="monotone" dataKey="trust" name="Trust" stroke="#34d399" strokeWidth={2} strokeDasharray="5 5" dot={{ r: 3 }} />
                <ReferenceLine y={0.8} stroke="#fbbf24" strokeDasharray="5 5" label={{ value: 'ResTh = 0.8', fill: '#fbbf24', fontSize: 13, position: 'right' }} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>

          <div className="mt-4 p-3 bg-amber-950/30 rounded-lg border border-amber-800/30">
            <p className="text-xs text-amber-300/80">
              <strong>Conceptual pipeline:</strong> &Delta;S and C_e values are illustrative &mdash; chosen to tell a qualitative narrative, not computed from BRT equations. This maps how BRT primitives could describe cosmic evolution stages.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* R, C, and M_s Chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Resonance, Cadence &amp; Emergent Mass</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={chartData} margin={{ top: 5, right: 20, bottom: 45, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="stage" tick={{ fill: '#94a3b8', fontSize: 13 }} angle={-30} textAnchor="end" interval={0} height={60} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 13 }} domain={[0, 1]} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 13 }} />
                <Line type="monotone" dataKey="R" name="Resonance (R)" stroke="#818cf8" strokeWidth={2} dot={{ r: 4 }} />
                <Line type="monotone" dataKey="C" name="Cadence (C)" stroke="#fbbf24" strokeWidth={2} dot={{ r: 4 }} />
                <Line type="monotone" dataKey="Ms" name="M_s = R·C" stroke="#f472b6" strokeWidth={3} dot={{ r: 5 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {/* Pipeline Data Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Replicator Chain Stages</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Stage</TableHead>
                <TableHead className="text-slate-400">Energy Scale</TableHead>
                <TableHead className="text-slate-400">&Delta;S</TableHead>
                <TableHead className="text-slate-400">C_e</TableHead>
                <TableHead className="text-slate-400">R</TableHead>
                <TableHead className="text-slate-400">C</TableHead>
                <TableHead className="text-indigo-400">Output</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {replicatorChainData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.stage}</TableCell>
                  <TableCell className="font-mono text-slate-300 text-sm">{row.energy_scale}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS.toFixed(3)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.Ce.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.R.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.C.toFixed(2)}</TableCell>
                  <TableCell className={`text-sm ${row.Ce >= 0.8 ? 'text-emerald-400' : 'text-slate-400'}`}>{row.output}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-amber-400">Pipeline summary:</strong> From Planck-scale fluctuations to biological self-replicators,
              the same three BRT primitives are used to describe each transition. &Delta;S decreases monotonically as energy density drops,
              while coherence C_e accumulates. The values shown are illustrative &mdash; they represent a qualitative narrative, not quantitative predictions.
            </p>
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
