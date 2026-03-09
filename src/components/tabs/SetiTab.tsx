import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, ReferenceLine, PieChart, Pie, Cell,
} from 'recharts';
import { DerivationBadge } from '../ui/derivation-badge';

// Galaxy partition data from SPARC
const partitionData = [
  { name: 'Density\n(disordered)', count: 69, fill: '#ef4444' },
  { name: 'Acceleration\n(ordered)', count: 60, fill: '#22c55e' },
];

// Drake filter levels
const filterLevels = [
  { level: 'L1: Galaxy', filter: 'Accel branch only', fraction: 0.465, reduction: 2.15 },
  { level: 'L2: Radial zone', filter: '4.76–11.0 kpc', fraction: 0.378, reduction: 2.64 },
  { level: 'L3: Iron', filter: '[Fe/H] > −0.2', fraction: 1.0, reduction: 1.0 },
  { level: 'L4: η_Earth', filter: 'HabCat-weighted', fraction: 0.221, reduction: 4.52 },
];

// HabCat spectral distribution
const spectralData = [
  { type: 'F', count: 7445, pct: 43.5, fill: '#fbbf24' },
  { type: 'G', count: 6753, pct: 39.4, fill: '#f59e0b' },
  { type: 'K', count: 1719, pct: 10.0, fill: '#f97316' },
  { type: 'M', count: 1194, pct: 7.0, fill: '#ef4444' },
  { type: 'A', count: 18, pct: 0.1, fill: '#60a5fa' },
];

// 53% triple coincidence
const tripleCoincidence = [
  { measurement: 'SPARC density fraction', value: 53.49, source: '69/129 galaxies' },
  { measurement: 'Sun HabCat percentile', value: 53.40, source: '17,129 stars' },
  { measurement: 'σ_space/(σ_space+σ_time)', value: 53.05, source: 'Dual σ equation' },
];

// Scenario table
const scenarios = [
  { name: 'Rare Earth', f_bio: 0.01, f_i: 0.01, f_c: 0.01, L: 100, N_brt: 0.0000, N_std: 0.0000 },
  { name: 'Moderate', f_bio: 0.1, f_i: 0.01, f_c: 0.10, L: 1000, N_brt: 0.014, N_std: 0.033 },
  { name: 'Optimistic', f_bio: 0.5, f_i: 0.1, f_c: 0.10, L: 10000, N_brt: 6.89, N_std: 16.5 },
  { name: 'Very optimistic', f_bio: 1.0, f_i: 0.5, f_c: 0.20, L: 100000, N_brt: 1379, N_std: 3300 },
];

// SETI priority tiers
const setiTiers = [
  { tier: 1, desc: 'G-type within 50 pc at R ≈ 8 kpc', targets: '~3,376' },
  { tier: 2, desc: 'FGK within 100 pc in BRT zone', targets: '~15,917' },
  { tier: 3, desc: 'HabCat anticenter hemisphere', targets: '~7,742' },
  { tier: 4, desc: 'Full HabCat catalog', targets: '17,129' },
];

const COLORS = ['#ef4444', '#22c55e'];

export default function SetiTab() {
  // BRT zone radial profile
  const zoneProfile = useMemo(() => {
    const pts = [];
    for (let r = 0; r <= 20; r += 0.5) {
      const Rd = 2.6; // disk scale length kpc
      const density = Math.exp(-r / Rd) / (2 * Math.PI * Rd * Rd);
      const inZone = r >= 4.76 && r <= 11.0;
      pts.push({
        r,
        density: parseFloat((density * 1000).toFixed(3)),
        zone: inZone ? parseFloat((density * 1000).toFixed(3)) : 0,
      });
    }
    return pts;
  }, []);

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle className="text-xl">
              SETI & Fermi Geometry — BRT Habitability Constraints
            </CardTitle>
            <div className="flex gap-2">
              <DerivationBadge status="exploratory" />
              <Badge variant="outline" className="text-emerald-400 border-emerald-500/30">
                10/10 PASS
              </Badge>
            </div>
          </div>
          <p className="text-sm text-slate-400 mt-2">
            Two σ generators partition galaxies into ordered/disordered phases at ratio 7/8.
            The BRT zone (4.76–11 kpc) validated by 17,129 HabCat stars.
            Search volume reduction: 6× = C(4,2).
          </p>
        </CardHeader>
      </Card>

      {/* Key numbers */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {[
          { label: 'Earth-like planets', value: '4.18 B', sub: 'in MW BRT zone' },
          { label: 'Search reduction', value: '6×', sub: '= C(4,2)' },
          { label: 'Mean spacing', value: '~15 ly', sub: 'in BRT zone' },
          { label: 'HabCat validated', value: '100%', sub: '17,129 stars in zone' },
        ].map(({ label, value, sub }) => (
          <Card key={label} className="bg-slate-900 border-slate-700">
            <CardContent className="pt-4 pb-3 text-center">
              <p className="text-2xl font-bold text-indigo-400">{value}</p>
              <p className="text-sm font-medium text-slate-300">{label}</p>
              <p className="text-xs text-slate-500">{sub}</p>
            </CardContent>
          </Card>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Galaxy Partition */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">Galaxy Partition (129 SPARC)</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="flex items-center gap-6">
              <ResponsiveContainer width="50%" height={200}>
                <PieChart>
                  <Pie data={partitionData} cx="50%" cy="50%" outerRadius={80}
                    dataKey="count" nameKey="name" label={({ value }: { value: number }) => `${value}`}>
                    {partitionData.map((_, i) => (
                      <Cell key={i} fill={COLORS[i]} />
                    ))}
                  </Pie>
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569' }} />
                </PieChart>
              </ResponsiveContainer>
              <div className="space-y-3 text-sm">
                <div className="flex items-center gap-2">
                  <div className="w-3 h-3 rounded-sm bg-red-500" />
                  <span>69 density (disordered)</span>
                </div>
                <div className="flex items-center gap-2">
                  <div className="w-3 h-3 rounded-sm bg-green-500" />
                  <span>60 acceleration (ordered)</span>
                </div>
                <div className="mt-4 p-2 bg-slate-800 rounded text-xs">
                  <p><strong>A/D = 60/69 = 0.870</strong></p>
                  <p>α_k = 7/8 = 0.875 (0.6% match)</p>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* BRT Zone Profile */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">BRT Habitable Zone (MW disk)</CardTitle>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={200}>
              <BarChart data={zoneProfile} barCategoryGap={0}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="r" stroke="#94a3b8" tick={{ fontSize: 11 }}
                  label={{ value: 'R (kpc)', position: 'insideBottom', offset: -2, fill: '#94a3b8', fontSize: 11 }} />
                <YAxis stroke="#94a3b8" tick={{ fontSize: 11 }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569' }} />
                <Bar dataKey="density" fill="#475569" name="All disk" />
                <Bar dataKey="zone" fill="#818cf8" name="BRT zone" />
                <ReferenceLine x={8.2} stroke="#22c55e" strokeDasharray="5 5" label={{ value: 'Sun', fill: '#22c55e', fontSize: 11 }} />
                <ReferenceLine x={4.76} stroke="#f59e0b" strokeDasharray="3 3" />
              </BarChart>
            </ResponsiveContainer>
            <p className="text-xs text-slate-500 mt-1">
              Yellow dashed: r_cross = 4.76 kpc. Green dashed: Sun at 8.2 kpc.
            </p>
          </CardContent>
        </Card>
      </div>

      {/* HabCat Spectral Distribution */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">HabCat Spectral Distribution (17,129 stars)</CardTitle>
        </CardHeader>
        <CardContent>
          <ResponsiveContainer width="100%" height={180}>
            <BarChart data={spectralData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
              <XAxis dataKey="type" stroke="#94a3b8" />
              <YAxis stroke="#94a3b8" tick={{ fontSize: 11 }} />
              <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569' }}
                formatter={(value: number) => value.toLocaleString()} />
              <Bar dataKey="count" name="Stars">
                {spectralData.map((entry, i) => (
                  <Cell key={i} fill={entry.fill} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
          <p className="text-xs text-slate-500 mt-1">
            FGK fraction: <strong>93.0%</strong> — validates η_Earth weighting.
            All 17,129 stars in BRT zone [4.76, 11.0] kpc.
          </p>
        </CardContent>
      </Card>

      {/* 53% Triple Coincidence */}
      <Card className="bg-slate-900 border-slate-700 border-l-4 border-l-amber-500">
        <CardHeader>
          <CardTitle className="text-base text-amber-400">
            53% Triple Coincidence (0.44% precision)
          </CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Measurement</TableHead>
                <TableHead className="text-right">Value</TableHead>
                <TableHead>Source</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {tripleCoincidence.map((row) => (
                <TableRow key={row.measurement}>
                  <TableCell className="font-mono text-sm">{row.measurement}</TableCell>
                  <TableCell className="text-right font-bold text-amber-400">
                    {row.value.toFixed(2)}%
                  </TableCell>
                  <TableCell className="text-slate-400 text-sm">{row.source}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-sm text-slate-400 mt-3">
            The Sun sits at the partition boundary — the geometric optimum of
            ΔS = tanh(σ), where σ = max(σ_space, σ_time).
          </p>
        </CardContent>
      </Card>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Drake Filter Levels */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">Geometric Drake Filters</CardTitle>
          </CardHeader>
          <CardContent>
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Level</TableHead>
                  <TableHead>Filter</TableHead>
                  <TableHead className="text-right">Fraction</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {filterLevels.map((row) => (
                  <TableRow key={row.level}>
                    <TableCell className="font-mono text-xs">{row.level}</TableCell>
                    <TableCell className="text-sm">{row.filter}</TableCell>
                    <TableCell className="text-right font-mono">
                      {row.fraction.toFixed(3)}
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
            <p className="text-xs text-slate-500 mt-2">
              Combined: 6× reduction ≈ C(4,2) = 4-simplex face count.
            </p>
          </CardContent>
        </Card>

        {/* SETI Priority Tiers */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">SETI Target Priorities</CardTitle>
          </CardHeader>
          <CardContent>
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Tier</TableHead>
                  <TableHead>Description</TableHead>
                  <TableHead className="text-right">Targets</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {setiTiers.map((row) => (
                  <TableRow key={row.tier}>
                    <TableCell>
                      <Badge variant="outline" className={
                        row.tier === 1 ? 'text-emerald-400 border-emerald-500/30' :
                        row.tier === 2 ? 'text-blue-400 border-blue-500/30' :
                        row.tier === 3 ? 'text-amber-400 border-amber-500/30' :
                        'text-slate-400 border-slate-500/30'
                      }>T{row.tier}</Badge>
                    </TableCell>
                    <TableCell className="text-sm">{row.desc}</TableCell>
                    <TableCell className="text-right font-mono text-sm">{row.targets}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </CardContent>
        </Card>
      </div>

      {/* Scenario Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Drake Equation Scenarios (BRT vs Standard)</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Scenario</TableHead>
                <TableHead className="text-right">f_bio</TableHead>
                <TableHead className="text-right">f_i</TableHead>
                <TableHead className="text-right">f_c</TableHead>
                <TableHead className="text-right">L (yr)</TableHead>
                <TableHead className="text-right">N_BRT</TableHead>
                <TableHead className="text-right">N_standard</TableHead>
                <TableHead className="text-right">Ratio</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {scenarios.map((s) => (
                <TableRow key={s.name}>
                  <TableCell className="font-medium">{s.name}</TableCell>
                  <TableCell className="text-right font-mono text-xs">{s.f_bio}</TableCell>
                  <TableCell className="text-right font-mono text-xs">{s.f_i}</TableCell>
                  <TableCell className="text-right font-mono text-xs">{s.f_c}</TableCell>
                  <TableCell className="text-right font-mono text-xs">{s.L.toLocaleString()}</TableCell>
                  <TableCell className="text-right font-mono text-xs text-indigo-400">
                    {s.N_brt < 0.001 ? s.N_brt.toExponential(1) : s.N_brt.toFixed(s.N_brt < 1 ? 3 : 0)}
                  </TableCell>
                  <TableCell className="text-right font-mono text-xs text-slate-400">
                    {s.N_std < 0.001 ? s.N_std.toExponential(1) : s.N_std.toFixed(s.N_std < 1 ? 3 : 0)}
                  </TableCell>
                  <TableCell className="text-right font-mono text-xs">41.8%</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-2">
            BRT constrains WHERE (geometric filter). The unknown terms (f_bio, f_i, f_c, L)
            operate on a 41.8% smaller base.
          </p>
        </CardContent>
      </Card>

      {/* Falsifiable Predictions */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Falsifiable Predictions</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-2 text-sm">
            {[
              'P1: Biosignatures in V_flat > 100 km/s galaxies only',
              'P2: Biosignatures at R > r_cross from galactic center',
              'P3: Host stars [Fe/H] > −0.5',
              'P4: No biosignatures in irregular/dwarf galaxies (density branch)',
              'P5: Biosignature radial peak at 7–9 kpc',
              'P6: SETI density correlates with morphology, not just stellar density',
              'P7: Habitable density DROPS inside r_cross ≈ 5 kpc despite higher stellar density',
            ].map((pred) => (
              <div key={pred} className="flex items-start gap-2">
                <Badge variant="outline" className={
                  pred.startsWith('P7') ? 'text-amber-400 border-amber-500/30 mt-0.5' :
                  'text-slate-400 border-slate-500/30 mt-0.5'
                }>
                  {pred.slice(0, 2)}
                </Badge>
                <span className={pred.startsWith('P7') ? 'text-amber-300' : ''}>
                  {pred.slice(4)}
                </span>
              </div>
            ))}
          </div>
          <p className="text-xs text-slate-500 mt-3">
            P7 is the key prediction — immediately testable against archival SETI survey data
            stratified by galactocentric radius.
          </p>
        </CardContent>
      </Card>

      {/* Data sources */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Data Sources</CardTitle>
        </CardHeader>
        <CardContent className="text-xs text-slate-400 space-y-1">
          <p><strong>SPARC:</strong> Lelli, McGaugh & Schombert 2016, AJ 152, 157 (129 galaxies)</p>
          <p><strong>HabCat:</strong> Turnbull & Tarter 2003, ApJS 145, 181 (17,129 stars)</p>
          <p><strong>Kepler:</strong> Petigura+ 2013, PNAS 110, 19273; Dressing & Charbonneau 2015, ApJ 807, 45</p>
          <p><strong>Milky Way:</strong> Bland-Hawthorn & Gerhard 2016, ARA&A 54, 529</p>
          <p><strong>Metallicity:</strong> Genovali+ 2014, A&A 566, A37 (Cepheid gradient)</p>
          <p><strong>Scripts:</strong> gap47a–g, gap48–48e | <strong>Paper:</strong> spacetime_sigma_fermi.tex</p>
        </CardContent>
      </Card>
    </div>
  );
}
