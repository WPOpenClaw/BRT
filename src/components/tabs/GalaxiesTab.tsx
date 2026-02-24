import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, Scatter, BarChart, Bar,
} from 'recharts';
import { sparcData, sparcRotationCurve, mondComparisonData, explanationTexts } from '../../data/datasets';

export default function GalaxiesTab() {
  const [deltaS, setDeltaS] = useState(0.15);
  const [couplingK, setCouplingK] = useState(0.65);

  const loadExample = () => {
    setDeltaS(0.15);
    setCouplingK(0.65);
  };

  const curveData = useMemo(() => {
    return sparcRotationCurve.map((d) => {
      const v_brt_calc = d.v_bar * (1 + couplingK * Math.exp(-deltaS));
      return {
        ...d,
        v_brt_demo: parseFloat(v_brt_calc.toFixed(1)),
      };
    });
  }, [deltaS, couplingK]);

  return (
    <div className="space-y-6">
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Galaxies</CardTitle>
            <Badge variant="secondary">Rotation Curves</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.galaxies}</p>
        </CardContent>
      </Card>

      {/* Guided Demo */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center justify-between">
            <CardTitle className="text-base">Guided Demo</CardTitle>
            <Button variant="outline" size="sm" onClick={loadExample}>Load Example</Button>
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="space-y-4">
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Galactic &Delta;S</span>
                  <span className="font-mono text-slate-300">{deltaS.toFixed(3)}</span>
                </div>
                <Slider min={0.01} max={0.5} step={0.01} value={[deltaS]} onValueChange={([v]) => setDeltaS(v)} />
                <p className="text-[10px] text-slate-500">Low drift in galactic disk</p>
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Coupling k (R&middot;C)</span>
                  <span className="font-mono text-slate-300">{couplingK.toFixed(2)}</span>
                </div>
                <Slider min={0.1} max={2.0} step={0.05} value={[couplingK]} onValueChange={([v]) => setCouplingK(v)} />
                <p className="text-[10px] text-slate-500">Coherence coupling constant</p>
              </div>
              <p className="text-[10px] text-slate-500 mt-4">V_brt = V_bar &middot; (1 + k &middot; exp(-&Delta;S))</p>
            </div>

            <div className="md:col-span-2 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={curveData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="radius" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Radius (kpc)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Velocity (km/s)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Scatter dataKey="v_obs" name="Observed" fill="#e2e8f0" shape="circle" />
                  <Line type="monotone" dataKey="v_bar" name="Newtonian (Baryons)" stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                  <Line type="monotone" dataKey="v_brt_demo" name="BRT (No DM)" stroke="#818cf8" strokeWidth={3} dot={false} />
                  <Line type="monotone" dataKey="v_cdm" name="CDM Halo" stroke="#34d399" strokeWidth={2} strokeDasharray="3 3" dot={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* SPARC Data Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">SPARC Galaxy Comparison</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Galaxy</TableHead>
                <TableHead className="text-slate-400">M_bar (10&sup9; M&odot;)</TableHead>
                <TableHead className="text-slate-400">V_obs (flat)</TableHead>
                <TableHead className="text-slate-400">Newtonian</TableHead>
                <TableHead className="text-indigo-400">BRT (no DM)</TableHead>
                <TableHead className="text-slate-400">CDM Halo</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {sparcData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.galaxy}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.m_bar}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v_obs}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v_newton}</TableCell>
                  <TableCell className="font-mono font-semibold text-indigo-300">{row.v_brt}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.v_cdm}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* MOND Comparison */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">BRT vs MOND vs &Lambda;CDM</CardTitle>
            <Badge variant="secondary">Cross-Scale Comparison</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-72 mb-6">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={mondComparisonData.filter(d => d.brt_chi2 !== null && d.mond_chi2 !== null && d.cdm_chi2 !== null)} margin={{ top: 5, right: 20, bottom: 45, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="scale" tick={{ fill: '#94a3b8', fontSize: 10 }} angle={-20} textAnchor="end" interval={0} height={60} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: '\u03c7\u00b2_red', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} domain={[0, 6]} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                <Bar dataKey="brt_chi2" name="BRT" fill="#818cf8" />
                <Bar dataKey="mond_chi2" name="MOND" fill="#f87171" />
                <Bar dataKey="cdm_chi2" name="\u039bCDM" fill="#34d399" />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Scale</TableHead>
                <TableHead className="text-indigo-400">BRT</TableHead>
                <TableHead className="text-rose-400">MOND</TableHead>
                <TableHead className="text-emerald-400">&Lambda;CDM</TableHead>
                <TableHead className="text-slate-400">Note</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {mondComparisonData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.scale}</TableCell>
                  <TableCell className="text-center">
                    <span className={`inline-block w-4 h-4 rounded-full ${row.brt_match ? 'bg-emerald-500' : 'bg-rose-500'}`} />
                  </TableCell>
                  <TableCell className="text-center">
                    <span className={`inline-block w-4 h-4 rounded-full ${row.mond_match ? 'bg-emerald-500' : 'bg-rose-500'}`} />
                  </TableCell>
                  <TableCell className="text-center">
                    <span className={`inline-block w-4 h-4 rounded-full ${row.cdm_match ? 'bg-emerald-500' : 'bg-rose-500'}`} />
                  </TableCell>
                  <TableCell className="text-xs text-slate-400">{row.note}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>

          <div className="mt-4 p-4 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-sm text-slate-300">
              <strong className="text-indigo-400">Key advantage:</strong> BRT matches SPARC rotation curves without modifying Newton&apos;s law (unlike MOND)
              and succeeds at cluster scales where MOND fails. BRT requires no free acceleration parameter a&sub0; and naturally
              extends to neutron star interiors &mdash; a domain where neither MOND nor &Lambda;CDM makes predictions.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
