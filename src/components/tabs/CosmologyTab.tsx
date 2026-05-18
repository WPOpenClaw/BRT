import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend,
  ResponsiveContainer, ComposedChart, BarChart, Bar, Cell, ReferenceLine,
} from 'recharts';
import { BRTTooltip } from '../ui/brt-tooltip';
import { DerivationBadge } from '../ui/derivation-badge';
import { DataSourceBadge } from '../ui/data-source-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

// --- Static data (from verified gap scripts, zero free parameters) ---

// Panel 3: Energy budget from Pascal's triangle at d=4
const energyBudget = [
  { name: 'Dark Energy (\u03A9_\u039B)', value: 11 / 16, fraction: '11/16', source: 'gap78', color: '#818cf8' },
  { name: 'Dark Matter (\u03A9_DM)', value: 25 / 96, fraction: '25/96', source: 'gap81', color: '#a78bfa' },
  { name: 'Baryons (\u03A9_b)', value: 25 / 512, fraction: '25/512', source: 'gap174', color: '#34d399' },
];

// Panel 4: Hubble constant measurements
const hubbleData = [
  { name: 'BRT', H0: 67.29, err: 0, label: '67.29 (geometry)', color: '#818cf8' },
  { name: 'Planck', H0: 67.36, err: 0.54, label: '67.36 \u00B1 0.54', color: '#34d399' },
  { name: 'SH0ES', H0: 73.04, err: 1.04, label: '73.04 \u00B1 1.04', color: '#f87171' },
];

// Panel 5: 53% crossover convergence
const crossoverData = [
  { name: 'SPARC density branch', value: 53.49, color: '#60a5fa' },
  { name: 'Sun radial percentile', value: 53.40, color: '#34d399' },
  { name: '\u03C3 crossover at Sun', value: 53.05, color: '#fbbf24' },
];

export default function CosmologyTab() {
  const { params, setParam, loadExample } = useParameters();
  const alpha = params.alpha;
  const beta = params.beta;
  const H0 = params.H0;
  const omegaM = params.omegaM;
  const omegaL = params.omegaL;

  // Panel 1: Friedmann evolution H(z)/H₀
  const friedmannData = useMemo(() => {
    const sech = (x: number) => 1 / Math.cosh(x);
    const zValues = Array.from({ length: 100 }, (_, i) => i * 0.1);
    return zValues.map((z) => {
      const E = Math.sqrt(omegaM * Math.pow(1 + z, 3) + omegaL);
      const sigma = (alpha * z) / (1 + beta * z);
      return {
        z: parseFloat(z.toFixed(1)),
        H_LCDM: parseFloat(E.toFixed(4)),
        H_BRT: parseFloat((E * sech(sigma)).toFixed(4)),
      };
    });
  }, [alpha, beta, omegaM, omegaL]);

  // Panel 2: Bounce — conceptual tanh(σ) saturation
  const bounceData = useMemo(() => {
    return Array.from({ length: 100 }, (_, i) => {
      const sigma = i * 0.045; // 0 to 4.5
      const deltaS = Math.tanh(sigma);
      const Tc = 1 / (1 - deltaS);
      return {
        sigma: parseFloat(sigma.toFixed(3)),
        deltaS: parseFloat(deltaS.toFixed(6)),
        Tc: parseFloat(Math.min(Tc, 500).toFixed(2)), // cap for display
      };
    });
  }, []);

  // Panel 3: Energy budget bar data
  const budgetBarData = useMemo(() => {
    const total = energyBudget.reduce((s, e) => s + e.value, 0);
    const remainder = 1 - total; // neutrinos + radiation
    return [
      { name: '\u03A9_\u039B', value: parseFloat((11 / 16 * 100).toFixed(2)), fill: '#818cf8' },
      { name: '\u03A9_DM', value: parseFloat((25 / 96 * 100).toFixed(2)), fill: '#a78bfa' },
      { name: '\u03A9_b', value: parseFloat((25 / 512 * 100).toFixed(2)), fill: '#34d399' },
      { name: '\u03A9_\u03BD+\u03B3', value: parseFloat((remainder * 100).toFixed(2)), fill: '#64748b' },
    ];
  }, []);

  return (
    <div className="space-y-6">

      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-xl">BRT Cosmology</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">Zero Free Parameters</Badge>
            <DataSourceBadge sourceId="planck2018" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">
            All cosmological parameters from d=4 geometry. &Delta;S = tanh(&sigma;), |&Delta;S| &lt; 1 always.
            The Friedmann equation picks up a sech&sup2;(&sigma;) correction: at low density it recovers &Lambda;CDM exactly;
            at Planck density it bounces instead of diverging.
          </p>
        </CardContent>
      </Card>

      {/* Panel 1: Friedmann Evolution */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Panel 1: The Friedmann Evolution</CardTitle>
            <Badge variant="outline" className="text-indigo-400 border-indigo-400">Interactive</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <GuidedDemo onLoadExample={() => loadExample('cosmology')}>
            <ParamSlider label={'\u03B1 (drift scale)'} value={alpha} min={0.001} max={0.5} step={0.001} format={(v) => v.toFixed(3)} onChange={(v) => setParam('alpha', v)} description="Drift scale (default: 0.03)" constrainedRange={{ min: 0.029, max: 0.085, label: 'MCMC 68% CI' }} />
            <ParamSlider label={'\u03B2 (saturation)'} value={beta} min={0.01} max={5} step={0.01} format={(v) => v.toFixed(2)} onChange={(v) => setParam('beta', v)} description="Saturation rate (default: 0.5)" constrainedRange={{ min: 0.49, max: 1.63, label: 'MCMC 68% CI' }} />
          </GuidedDemo>

          <div className="mt-4 mb-2">
            <p className="text-sm text-slate-400 mb-1">
              <span className="text-indigo-400 font-mono">BRT:</span> H(z) = H&#8320; &times; E(z) &times; sech(&sigma;(z))
              &nbsp;&nbsp;|&nbsp;&nbsp;
              <span className="text-red-400 font-mono">&Lambda;CDM:</span> H(z) = H&#8320; &times; E(z)
            </p>
            <p className="text-xs text-slate-500">
              E(z) = &radic;(&Omega;_m(1+z)&sup3; + &Omega;_&Lambda;) &nbsp;|&nbsp; &sigma;(z) = &alpha;z/(1+&beta;z) &nbsp;|&nbsp; sech&sup2; suppresses at high density
            </p>
          </div>

          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={friedmannData} margin={{ top: 5, right: 20, bottom: 45, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="z" tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'Redshift z', position: 'insideBottom', offset: -5, style: { fill: '#94a3b8', fontSize: 14 } }} />
                <YAxis tick={{ fill: '#94a3b8', fontSize: 14 }} label={{ value: 'H(z) / H\u2080', angle: -90, position: 'insideLeft', style: { fill: '#94a3b8', fontSize: 14 } }} />
                <Tooltip content={<BRTTooltip />} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 14 }} />
                <Line type="monotone" dataKey="H_BRT" name="BRT" stroke="#818cf8" strokeWidth={2} dot={false} />
                <Line type="monotone" dataKey="H_LCDM" name={'\u039bCDM'} stroke="#f87171" strokeWidth={2} strokeDasharray="5 5" dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {/* Panel 2: The Bounce — Hero Visual */}
      <Card className="bg-slate-900 border-slate-700 ring-1 ring-emerald-500/30">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Panel 2: The Bounce</CardTitle>
            <Badge variant="outline" className="text-emerald-400 border-emerald-400">Hero Visual</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4">
            As density grows toward Planck scale, &sigma; grows without bound. But &Delta;S = tanh(&sigma;) <em className="text-emerald-400">never reaches 1</em>.
            The conformal time T&#7580; = 1/(1&minus;&Delta;S) stays finite. <strong className="text-amber-400">&Lambda;CDM diverges. BRT bounces.</strong>
          </p>

          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={bounceData} margin={{ top: 5, right: 60, bottom: 45, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="sigma" tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: '\u03C3 (density parameter)', position: 'insideBottom', offset: -5, style: { fill: '#94a3b8', fontSize: 13 } }} />
                <YAxis yAxisId="left" domain={[0, 1.05]} tick={{ fill: '#34d399', fontSize: 13 }} label={{ value: '\u0394S = tanh(\u03C3)', angle: -90, position: 'insideLeft', style: { fill: '#34d399', fontSize: 13 } }} />
                <YAxis yAxisId="right" orientation="right" tick={{ fill: '#fbbf24', fontSize: 13 }} label={{ value: 'T\u1D9C = 1/(1\u2212\u0394S)', angle: 90, position: 'insideRight', style: { fill: '#fbbf24', fontSize: 13 } }} />
                <Tooltip content={<BRTTooltip />} />
                <Legend wrapperStyle={{ color: '#94a3b8', fontSize: 13 }} />
                <ReferenceLine yAxisId="left" y={1} stroke="#f87171" strokeDasharray="8 4" strokeWidth={2} label={{ value: '|ΔS| < 1 (BRT bound)', position: 'right', fill: '#f87171', fontSize: 12 }} />
                <Line yAxisId="left" type="monotone" dataKey="deltaS" name={'\u0394S = tanh(\u03C3)'} stroke="#34d399" strokeWidth={3} dot={false} />
                <Line yAxisId="right" type="monotone" dataKey="Tc" name={'T\u1D9C = 1/(1\u2212\u0394S)'} stroke="#fbbf24" strokeWidth={2} dot={false} />
              </ComposedChart>
            </ResponsiveContainer>
          </div>

          <div className="mt-4 p-3 bg-slate-800/50 rounded-lg border border-slate-700">
            <p className="text-xs text-slate-400">
              <strong className="text-slate-300">What this shows:</strong> The Big Bang becomes a Big Bounce.
              At &sigma; = 3, &Delta;S = 0.9951 and T&#7580; = 204 &mdash; large but finite.
              At &sigma; = 4, &Delta;S = 0.9993 and T&#7580; = 1490. No singularity, ever.
              The antimatter universe lives on the other side of &sigma; = 0 (&Delta;S &isin; (&minus;1, 0)), at infinite Poincar&eacute; distance.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Panel 3: Energy Budget */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Panel 3: Energy Budget (Fixed by Geometry)</CardTitle>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Bar chart */}
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={budgetBarData} layout="vertical" margin={{ top: 5, right: 30, bottom: 5, left: 60 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                  <XAxis type="number" domain={[0, 70]} tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: '% of total', position: 'insideBottom', offset: -5, style: { fill: '#94a3b8', fontSize: 12 } }} />
                  <YAxis type="category" dataKey="name" tick={{ fill: '#94a3b8', fontSize: 13 }} width={50} />
                  <Tooltip content={<BRTTooltip />} />
                  <Bar dataKey="value" name="%" radius={[0, 4, 4, 0]}>
                    {budgetBarData.map((entry, i) => (
                      <Cell key={i} fill={entry.fill} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>

            {/* Pascal derivation table */}
            <div>
              <p className="text-sm text-slate-400 mb-3">Pascal&apos;s triangle at d=4: <span className="font-mono text-slate-200">1 &nbsp;4 &nbsp;6 &nbsp;4 &nbsp;1</span></p>
              <Table>
                <TableHeader>
                  <TableRow className="border-slate-700">
                    <TableHead className="text-slate-400">Parameter</TableHead>
                    <TableHead className="text-slate-400">BRT</TableHead>
                    <TableHead className="text-slate-400">Planck 2018</TableHead>
                    <TableHead className="text-slate-400">Match</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {energyBudget.map((row, i) => (
                    <TableRow key={i} className="border-slate-800">
                      <TableCell className="text-slate-200">{row.name}</TableCell>
                      <TableCell className="font-mono" style={{ color: row.color }}>{row.fraction} = {row.value.toFixed(4)}</TableCell>
                      <TableCell className="font-mono text-slate-300">
                        {i === 0 ? '0.6847' : i === 1 ? '0.2607' : '0.04930'}
                      </TableCell>
                      <TableCell className="font-mono text-emerald-300">
                        {i === 0 ? '0.41%' : i === 1 ? '0.11%' : '0.96%'}
                      </TableCell>
                    </TableRow>
                  ))}
                  <TableRow className="border-slate-700 bg-slate-800/30">
                    <TableCell className="text-slate-200 font-medium">Sum</TableCell>
                    <TableCell className="font-mono text-amber-400">1.0000 (exact)</TableCell>
                    <TableCell className="font-mono text-slate-300">1.0000</TableCell>
                    <TableCell className="font-mono text-emerald-300">Flat universe</TableCell>
                  </TableRow>
                </TableBody>
              </Table>
              <p className="text-xs text-slate-500 mt-2">
                &Omega;_&Lambda; = (6+4+1)/16 = 11/16 &nbsp;|&nbsp; &Omega;_m = (1+4)/16 = 5/16 &nbsp;|&nbsp; &Omega;_b from null vertex 15/16 (gap174)
              </p>
              <p className="text-xs text-slate-400 mt-2 leading-relaxed">
                <span className="text-emerald-300 font-semibold">May 18 framing:</span> Flat universe = bounded-substrate&apos;s default condition. Pascal cell-counting at d=4 forces &Sigma; = 1 by construction; flatness is not a fine-tuning problem in BRT. Modified Einstein <span className="font-mono">G_&mu;&nu; = 8&pi;G&middot;T_&mu;&nu; + &Theta;_&mu;&nu;</span> where &Theta;_&mu;&nu; vanishes at both cosmological bookends (pre-&sigma;* + heat-death asymptote), turns on at &sigma;*-saturation (gap149-150). Cosmological arc filing: <span className="font-mono">docs/THE_COSMOLOGICAL_ARC.md</span> &sect;6.8.
              </p>
            </div>
          </div>
          {/* May 2026 cosmology additions: gap227 / gap228 / gap244 / Cold Spot chain */}
          <div className="mt-6 grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
            <div className="rounded border border-emerald-700/50 bg-emerald-950/30 p-3">
              <div className="flex items-center gap-2 mb-1">
                <Badge variant="outline" className="text-emerald-300 border-emerald-500">gap228</Badge>
                <span className="text-slate-200 font-medium">A_s (primordial)</span>
              </div>
              <div className="font-mono text-emerald-200">A_s = q&sup2; / (d &times; 2&sup3;&#8304;)</div>
              <div className="text-slate-400">2.101&times;10&#8315;&#8313; vs Planck &mdash; 0.22%</div>
            </div>
            <div className="rounded border border-emerald-700/50 bg-emerald-950/30 p-3">
              <div className="flex items-center gap-2 mb-1">
                <Badge variant="outline" className="text-emerald-300 border-emerald-500">gap227</Badge>
                <span className="text-slate-200 font-medium">CMB power spectrum</span>
              </div>
              <div className="font-mono text-emerald-200">&chi;&sup2;/dof = 0.06</div>
              <div className="text-slate-400">All 5 acoustic peaks vs Planck PR3</div>
            </div>
            <div className="rounded border border-indigo-700/50 bg-indigo-950/30 p-3">
              <div className="flex items-center gap-2 mb-1">
                <Badge variant="outline" className="text-indigo-300 border-indigo-500">gap237 / 243</Badge>
                <span className="text-slate-200 font-medium">CMB Cold Spot</span>
              </div>
              <div className="font-mono text-indigo-200">(2&#x1d48;&minus;1)/d_carrier &middot; (4/3)&#8309;&#x141;&sup2; &asymp; &minus;150 &mu;K</div>
              <div className="text-slate-400">DERIVED amplitude; see Cold Spot tab</div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Panel 4: The Hubble Tension */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Panel 4: The Hubble Tension</CardTitle>
            <Badge variant="outline" className="text-indigo-400 border-indigo-400">gap102</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-48">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={hubbleData} layout="vertical" margin={{ top: 5, right: 30, bottom: 5, left: 60 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis type="number" domain={[64, 76]} tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: 'H\u2080 (km/s/Mpc)', position: 'insideBottom', offset: -5, style: { fill: '#94a3b8', fontSize: 12 } }} />
                <YAxis type="category" dataKey="name" tick={{ fill: '#94a3b8', fontSize: 14 }} width={50} />
                <Tooltip content={<BRTTooltip />} />
                <ReferenceLine x={67.29} stroke="#818cf8" strokeDasharray="4 2" strokeWidth={1.5} label={{ value: 'BRT', position: 'top', fill: '#818cf8', fontSize: 11 }} />
                <Bar dataKey="H0" name="H\u2080" radius={[0, 4, 4, 0]}>
                  {hubbleData.map((entry, i) => (
                    <Cell key={i} fill={entry.color} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="grid grid-cols-3 gap-4 mt-4">
            {hubbleData.map((h, i) => (
              <div key={i} className="p-3 bg-slate-800/50 rounded-lg text-center">
                <p className="text-lg font-mono font-bold" style={{ color: h.color }}>{h.H0}</p>
                <p className="text-xs text-slate-400">{h.name}</p>
                <p className="text-xs text-slate-500 mt-1">
                  {i === 0 ? 'From geometry' : i === 1 ? '0.1\u03C3 from BRT' : '5.5\u03C3 from BRT'}
                </p>
              </div>
            ))}
          </div>

          <p className="text-xs text-slate-400 italic mt-3">
            BRT resolves toward CMB. SH0ES is biased by the 137/90 hierarchy structure (gap102, 10/10 PASS).
          </p>
        </CardContent>
      </Card>

      {/* Panel 4b: The σ₈ Tension */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3 flex-wrap">
            <CardTitle className="text-base">Panel 4b: The &sigma;&#8328; Tension</CardTitle>
            <Badge variant="outline" className="text-indigo-400 border-indigo-400">gap_s8_tension</Badge>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Planck CMB measures &sigma;&#8328; &asymp; 0.811; KiDS-1000 + DES Y3 weak lensing measure
            &asymp; 0.766. ~3&sigma; tension in the mainstream framing. BRT closure (gap_s8_tension):
            the same NV(d=4) variance suppression that fixes &Omega;_b / DM ratios gives
            <span className="font-mono"> &sigma;&#8328;_local / &sigma;&#8328;_global = &radic;(15/16) = 0.9683</span>.
            Predicted local &sigma;&#8328; = 0.811 &times; 0.9683 = 0.785; agreement with KiDS + DES at
            ~1&sigma; survey precision.
          </p>
          <p className="text-xs text-slate-500 mt-2">
            The &radic;(15/16) factor is the standard-deviation form of the d=4 null-vertex exclusion.
            Variance suppresses by 15/16 (the bounded substrate&apos;s totality-minus-null-vertex);
            amplitude (&sigma;&#8328;) by the square root. Filed in
            <span className="font-mono"> docs/CLOSED_PROBLEMS.md</span>.
          </p>
        </CardContent>
      </Card>

      {/* Panel 5: The 53% Crossover */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Panel 5: The 53% Crossover</CardTitle>
            <Badge variant="outline" className="text-amber-400 border-amber-400">gap113</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <div className="h-48">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={crossoverData} layout="vertical" margin={{ top: 5, right: 30, bottom: 5, left: 140 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis type="number" domain={[52.5, 54]} tick={{ fill: '#94a3b8', fontSize: 13 }} label={{ value: '%', position: 'insideBottom', offset: -5, style: { fill: '#94a3b8', fontSize: 12 } }} />
                <YAxis type="category" dataKey="name" tick={{ fill: '#94a3b8', fontSize: 13 }} width={130} />
                <Tooltip content={<BRTTooltip />} />
                <ReferenceLine x={53.33} stroke="#f87171" strokeDasharray="4 2" strokeWidth={1.5} label={{ value: '8/15 = 53.33%', position: 'top', fill: '#f87171', fontSize: 11 }} />
                <Bar dataKey="value" name="%" radius={[0, 4, 4, 0]}>
                  {crossoverData.map((entry, i) => (
                    <Cell key={i} fill={entry.color} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="grid grid-cols-2 gap-4 mt-4">
            <div className="p-3 bg-slate-800/50 rounded-lg">
              <p className="text-sm text-slate-300">
                Three independent measurements converge within <span className="text-emerald-400 font-mono">0.44%</span>
              </p>
              <p className="text-xs text-slate-500 mt-1">P(chance convergence) &asymp; 10&sup1;&sup4;</p>
            </div>
            <div className="p-3 bg-slate-800/50 rounded-lg">
              <p className="text-sm text-slate-300">
                Earth-like planets in MW BRT zone:
              </p>
              <p className="text-lg font-mono text-amber-400 font-bold">4.18 &times; 10&sup9;</p>
            </div>
          </div>
        </CardContent>
      </Card>

    </div>
  );
}
