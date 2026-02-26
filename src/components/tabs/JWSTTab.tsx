import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, Scatter,
} from 'recharts';
import { cosmologyData } from '../../data/datasets';
import { calculateDeltaS } from '../../utils/calculations';
import { DataSourceBadge } from '../ui/data-source-badge';
import { ChartTypeBadge } from '../ui/chart-type-badge';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';

// High-z galaxy candidates from JWST observations
const jwstGalaxies = [
  { id: 'JADES-GS-z14-0', z: 14.32, logM_inferred: 9.1, logM_std_err: 0.3 },
  { id: 'JADES-GS-z13-0', z: 13.20, logM_inferred: 8.7, logM_std_err: 0.3 },
  { id: 'JADES-GS-z12-0', z: 12.63, logM_inferred: 8.5, logM_std_err: 0.4 },
  { id: 'JADES-GS-z11-0', z: 11.58, logM_inferred: 9.4, logM_std_err: 0.3 },
  { id: 'GN-z11', z: 10.60, logM_inferred: 9.0, logM_std_err: 0.2 },
  { id: 'CEERS-93316', z: 11.04, logM_inferred: 8.9, logM_std_err: 0.3 },
  { id: 'Maisie Galaxy', z: 11.40, logM_inferred: 8.6, logM_std_err: 0.4 },
  { id: 'GLASS-z12', z: 12.30, logM_inferred: 8.8, logM_std_err: 0.3 },
];

export default function JWSTTab() {
  const { params } = useParameters();
  const alpha = params.alpha;
  const beta = params.beta;

  const galaxyData = useMemo(() => {
    return jwstGalaxies.map(g => {
      const deltaS = calculateDeltaS(g.z, alpha, beta);
      // BRT mass correction: M_true = M_inferred × (1 - ΔS)
      // From effective metric g_μν = (1-ΔS)η_μν: inferred mass reduced by (1-ΔS) at high z
      const correctionFactor = 1 - deltaS;
      const logM_brt = g.logM_inferred + Math.log10(correctionFactor);
      return {
        ...g,
        deltaS: parseFloat(deltaS.toFixed(4)),
        correctionFactor: parseFloat(correctionFactor.toFixed(4)),
        logM_brt: parseFloat(logM_brt.toFixed(2)),
        massReduction: parseFloat(((1 - correctionFactor) * 100).toFixed(1)),
      };
    }).sort((a, b) => a.z - b.z);
  }, [alpha, beta]);

  // Mass correction factor vs redshift curve
  const correctionCurve = useMemo(() => {
    const points = [];
    for (let z = 0; z <= 16; z += 0.5) {
      const deltaS = calculateDeltaS(z, alpha, beta);
      const factor = 1 - deltaS;
      points.push({
        z: parseFloat(z.toFixed(1)),
        correctionFactor: parseFloat(factor.toFixed(4)),
        deltaS: parseFloat(deltaS.toFixed(4)),
      });
    }
    return points;
  }, [alpha, beta]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">JWST High-z Galaxies</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">Mass Corrections</Badge>
            <DataSourceBadge sourceId="jwst_jades" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            JWST has discovered galaxies at z &gt; 10 that appear "impossibly" massive for their epoch under &Lambda;CDM.
            In BRT, bounded drift &Delta;S(z) inflates luminosity distance at high redshift, causing standard analysis
            to overestimate galaxy masses. The BRT mass correction factor (1 &minus; &Delta;S) reduces inferred masses,
            resolving the "too early, too massive" problem without new physics.
          </p>
        </CardContent>
      </Card>

      {/* Mass Correction Factor Chart */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">BRT Mass Correction Factor vs Redshift</CardTitle>
            <ChartTypeBadge type="model" />
            <DataSourceBadge sourceId="brt_paper" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={correctionCurve} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: 'Redshift (z)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 13 } }} />
                <YAxis yAxisId="left" tick={{ fill: '#94a3b8', fontSize: 13 }} domain={[0.93, 1]} label={{ value: 'Correction Factor', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 13 } }} />
                <YAxis yAxisId="right" orientation="right" tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: '\u0394S(z)', angle: 90, position: 'insideRight', style: { fill: '#94a3b8', fontSize: 13 } }} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 13 }} />
                <Line yAxisId="left" type="monotone" dataKey="correctionFactor" name="Mass Correction (1-\u0394S)" stroke="#818cf8" strokeWidth={3} dot={false} />
                <Line yAxisId="right" type="monotone" dataKey="deltaS" name={'\u0394S(z)'} stroke="#34d399" strokeWidth={2} strokeDasharray="5 5" dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
          <p className="text-xs text-slate-400 italic mt-2">M_true = M_inferred &times; (1 &minus; &Delta;S) &nbsp;|&nbsp; Higher z &rarr; larger correction</p>
        </CardContent>
      </Card>

      {/* JWST Galaxy Scatter */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Galaxy Mass: Standard vs BRT Corrected</CardTitle>
            <ChartTypeBadge type="derived" />
            <DataSourceBadge sourceId="jwst_jades" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={galaxyData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: 'Redshift (z)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 13 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: 'log\u2081\u2080(M/M\u2609)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 13 } }} domain={[7.5, 10]} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 13 }} />
                <Scatter dataKey="logM_inferred" name="Standard Inferred Mass" fill="#f87171" shape="circle" />
                <Scatter dataKey="logM_brt" name="BRT Corrected Mass" fill="#818cf8" shape="diamond" />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {/* High-z Distance Data */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">High-z Distance &amp; Mass Correction (LQG Integral)</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">z</TableHead>
                <TableHead className="text-slate-400">&Delta;S</TableHead>
                <TableHead className="text-slate-400">d_L BRT [Gpc]</TableHead>
                <TableHead className="text-slate-400">d_L &Lambda;CDM [Gpc]</TableHead>
                <TableHead className="text-indigo-400">Mass Correction</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {cosmologyData.filter(row => row.z >= 7).map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.z.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS.toFixed(4)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.dL_BRT.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.dL_LCDM.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{(row.mass_correction * 100).toFixed(1)}%</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-400 italic mt-3">At z &gt; 12, BRT predicts ~5% lower stellar masses than &Lambda;CDM, testable with upcoming JWST spectroscopy.</p>
        </CardContent>
      </Card>

      {/* Galaxy Details Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">JWST Galaxy Mass Corrections</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Galaxy ID</TableHead>
                <TableHead className="text-slate-400">z</TableHead>
                <TableHead className="text-slate-400">&Delta;S</TableHead>
                <TableHead className="text-slate-400">log M (inferred)</TableHead>
                <TableHead className="text-indigo-400">log M (BRT)</TableHead>
                <TableHead className="text-slate-400">Mass Reduction</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {galaxyData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.id}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.z.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.logM_inferred.toFixed(1)}</TableCell>
                  <TableCell className="font-mono font-semibold text-indigo-300">{row.logM_brt}</TableCell>
                  <TableCell className="font-mono text-amber-300">{row.massReduction}%</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-indigo-400">Resolution:</strong> BRT reduces inferred galaxy masses by {galaxyData[galaxyData.length - 1]?.massReduction}% at z &asymp; {galaxyData[galaxyData.length - 1]?.z},
              bringing them into agreement with standard hierarchical assembly timescales. No new physics or formation mechanisms required.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
