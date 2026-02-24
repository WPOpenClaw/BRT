import { useState, useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Button } from '../ui/button';
import { Slider } from '../ui/slider';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ComposedChart, Scatter,
} from 'recharts';
import { cosmologyData, explanationTexts } from '../../data/datasets';
import { calculateDeltaS, calculateLambdaCDM_dL, calculateBRT_dL, calculatePhiHybrid, calculateCeAccumulation } from '../../utils/calculations';

export default function CosmologyTab() {
  const [alpha, setAlpha] = useState(0.025);
  const [beta, setBeta] = useState(0.4);
  const [H0, setH0] = useState(70);
  const [omegaM, setOmegaM] = useState(0.3);
  const [omegaL, setOmegaL] = useState(0.7);
  const [Phi, setPhi] = useState(0.1);

  const loadExample = () => {
    setAlpha(0.025);
    setBeta(0.4);
    setH0(70);
    setOmegaM(0.3);
    setOmegaL(0.7);
    setPhi(0.1);
  };

  const guidedData = useMemo(() => {
    const zValues = Array.from({ length: 50 }, (_, i) => 0.5 + i * 0.4);
    const deltaSValues = zValues.map((z) => calculateDeltaS(z, alpha, beta));
    const ceValues = calculateCeAccumulation(deltaSValues);

    return zValues.map((z, i) => {
      const deltaS = deltaSValues[i];
      const dL_LCDM = calculateLambdaCDM_dL(z, H0, omegaM, omegaL);
      const dL_BRT = calculateBRT_dL(dL_LCDM, deltaS);
      const phi_hybrid = calculatePhiHybrid(Phi, ceValues[i], deltaS);
      return {
        z: parseFloat(z.toFixed(2)),
        deltaS: parseFloat(deltaS.toFixed(6)),
        dL_LCDM: parseFloat(dL_LCDM.toFixed(4)),
        dL_BRT: parseFloat(dL_BRT.toFixed(4)),
        Phi_hybrid: parseFloat(phi_hybrid.toFixed(4)),
      };
    });
  }, [alpha, beta, H0, omegaM, omegaL, Phi]);

  return (
    <div className="space-y-6">
      {/* Title & Explanation */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">Cosmology</CardTitle>
            <Badge variant="secondary">Luminosity Distance</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">{explanationTexts.cosmology}</p>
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
                  <span className="text-slate-400">Drift &alpha;</span>
                  <span className="font-mono text-slate-300">{alpha.toFixed(3)}</span>
                </div>
                <Slider min={0.001} max={0.2} step={0.001} value={[alpha]} onValueChange={([v]) => setAlpha(v)} />
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">Drift &beta;</span>
                  <span className="font-mono text-slate-300">{beta.toFixed(2)}</span>
                </div>
                <Slider min={0.01} max={2} step={0.01} value={[beta]} onValueChange={([v]) => setBeta(v)} />
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">H&sub0;</span>
                  <span className="font-mono text-slate-300">{H0}</span>
                </div>
                <Slider min={50} max={100} step={0.5} value={[H0]} onValueChange={([v]) => setH0(v)} />
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">&Omega;_m</span>
                  <span className="font-mono text-slate-300">{omegaM.toFixed(2)}</span>
                </div>
                <Slider min={0} max={1} step={0.01} value={[omegaM]} onValueChange={([v]) => setOmegaM(v)} />
              </div>
              <div className="space-y-2">
                <div className="flex justify-between text-xs">
                  <span className="text-slate-400">&Omega;_&Lambda;</span>
                  <span className="font-mono text-slate-300">{omegaL.toFixed(2)}</span>
                </div>
                <Slider min={0} max={1} step={0.01} value={[omegaL]} onValueChange={([v]) => setOmegaL(v)} />
              </div>
              <p className="text-[10px] text-slate-500 mt-2">&Delta;S(z) = &alpha; &middot; z / (1 + &beta; &middot; z)</p>
            </div>

            {/* Luminosity Distance Chart */}
            <div className="md:col-span-2 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={guidedData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'Redshift (z)', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'd_L(z)', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 12 }} />
                  <Line type="monotone" dataKey="dL_BRT" name="BRT d_L" stroke="#818cf8" strokeWidth={2} dot={false} />
                  <Line type="monotone" dataKey="dL_LCDM" name="\u039bCDM d_L" stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* Drift & Phi Charts */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-6">
            <div className="h-56">
              <h4 className="text-xs font-medium text-slate-400 mb-2">Drift Function &Delta;S(z)</h4>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={guidedData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'z', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Line type="monotone" dataKey="deltaS" name="\u0394S" stroke="#34d399" strokeWidth={2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
            <div className="h-56">
              <h4 className="text-xs font-medium text-slate-400 mb-2">&Phi;_hybrid(z)</h4>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={guidedData} margin={{ top: 5, right: 20, bottom: 25, left: 20 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 11 }} label={{ value: 'z', position: 'insideBottom', offset: -15, style: { fill: '#94a3b8', fontSize: 11 } }} />
                  <YAxis tick={{ fill: '#94a3b8', fontSize: 11 }} />
                  <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #475569', borderRadius: '8px', color: '#e2e8f0' }} />
                  <Line type="monotone" dataKey="Phi_hybrid" name="\u03a6_hybrid" stroke="#fbbf24" strokeWidth={2} dot={false} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Hardcoded Comparison Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Computed Dataset (Paper Comparison)</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">z</TableHead>
                <TableHead className="text-slate-400">&Delta;S (Computed)</TableHead>
                <TableHead className="text-slate-400">d_L BRT (Computed)</TableHead>
                <TableHead className="text-slate-400">d_L &Lambda;CDM (Computed)</TableHead>
                <TableHead className="text-slate-400">&Phi;_hybrid (Computed)</TableHead>
                <TableHead className="text-indigo-400">&Delta;S (Paper)</TableHead>
                <TableHead className="text-indigo-400">d_L BRT (Paper)</TableHead>
                <TableHead className="text-indigo-400">&Phi;_hybrid (Paper)</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {cosmologyData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200">{row.z.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.deltaS_computed.toFixed(4)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.dL_BRT_computed.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.dL_LCDM_computed.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-slate-300">{row.Phi_hybrid_computed.toFixed(3)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.deltaS_paper.toFixed(4)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.dL_BRT_paper.toFixed(2)}</TableCell>
                  <TableCell className="font-mono text-indigo-300">{row.Phi_hybrid_paper.toFixed(3)}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>
    </div>
  );
}
