import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
  ReferenceLine,
} from 'recharts';
import { BRTTooltip } from '../ui/brt-tooltip';
import { DerivationBadge } from '../ui/derivation-badge';
import { useParameters } from '../../contexts/ParameterContext';
import { GuidedDemo } from '../ui/guided-demo';
import { ParamSlider } from '../ui/param-slider';

const SIGMA_STAR = Math.atanh(0.800);  // 1.0986 — emergence threshold

export default function WarpBubbleTab() {
  const { params, setParam, loadExample } = useParameters();
  const sigmaWall = params.sigmaWall ?? SIGMA_STAR;
  const deltaWall = params.deltaWall ?? 0.10;

  // --- Bubble cross-section: sigma(r), g_tt(r), cosh(sigma(r)) ---
  const bubbleData = useMemo(() => {
    const points = [];
    for (let i = 0; i <= 200; i++) {
      const rR = i / 50;  // r/R from 0 to 4
      const x = (1.0 - rR) / deltaWall;
      const sigma = sigmaWall * Math.tanh(x);
      const gtt = 1.0 - Math.tanh(Math.abs(sigma));
      const omega = Math.cosh(sigma);
      const grr = omega * omega;
      const fBRT = 0.5 * (1.0 + Math.tanh(x));
      points.push({
        rR: parseFloat(rR.toFixed(3)),
        sigma: parseFloat(sigma.toFixed(5)),
        gtt: parseFloat(gtt.toFixed(6)),
        omega: parseFloat(omega.toFixed(5)),
        grr: parseFloat(grr.toFixed(4)),
        fBRT: parseFloat(fBRT.toFixed(5)),
      });
    }
    return points;
  }, [sigmaWall, deltaWall]);

  // --- Metric components table ---
  const metricTable = useMemo(() => {
    const locations = [
      { name: 'Bubble center', rR: 0.0 },
      { name: 'Inner edge', rR: 0.8 },
      { name: 'Wall center', rR: 1.0 },
      { name: 'Outer edge', rR: 1.2 },
      { name: 'Far exterior', rR: 3.0 },
    ];
    return locations.map(({ name, rR }) => {
      const x = (1.0 - rR) / deltaWall;
      const sigma = sigmaWall * Math.tanh(x);
      const gtt = 1.0 - Math.tanh(Math.abs(sigma));
      const omega = Math.cosh(sigma);
      return { name, rR, sigma, gtt, grr: omega * omega, omega };
    });
  }, [sigmaWall, deltaWall]);

  // --- Energy scaling across wall thickness ---
  const energyData = useMemo(() => {
    const points = [];
    const logDeltas = [-35, -30, -25, -20, -15, -10, -5];
    for (const logD of logDeltas) {
      const delta = Math.pow(10, logD);
      // E/A ~ sigma_wall^3 / delta (kink scaling, dimensionless)
      const ePerArea = (2.0 / 3.0) * Math.pow(sigmaWall, 3) / delta;
      points.push({
        logDelta: logD,
        label: `10^${logD} m`,
        logEperA: parseFloat(Math.log10(ePerArea).toFixed(1)),
      });
    }
    return points;
  }, [sigmaWall]);

  // Derived values for display
  const deltaS = Math.tanh(sigmaWall);
  const gttInside = 1.0 - deltaS;

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3 flex-wrap">
            <CardTitle className="text-xl">Warp Bubble Hydrogen Geometry</CardTitle>
            <DerivationBadge status="exploratory" />
            <Badge variant="secondary">gap125</Badge>
            <Badge variant="outline" className="text-green-400 border-green-600">28/28 PASS</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-relaxed">
            The BRT warp bubble replaces Alcubierre&apos;s shape function with f(r) = tanh(&sigma;/&sigma;*) &mdash; bounded
            by construction. The metric g_tt = 1 &minus; tanh(|&sigma;|) &gt; 0 <strong>always</strong>: no exotic matter,
            no singularity. The wall is a CPT domain wall: hydrogen (+&sigma;) inside, anti-hydrogen (&minus;&sigma;) outside,
            flat vacuum (&sigma;=0) at the wall center. Hydrogen is 73% of the universe by mass &mdash;
            the building block was always there.
          </p>
        </CardContent>
      </Card>

      {/* Parameters */}
      <GuidedDemo onLoadExample={() => loadExample('warpbubble')}>
        <ParamSlider
          label="&sigma;_wall"
          value={sigmaWall}
          min={0.3}
          max={2.5}
          step={0.05}
          format={(v) => v.toFixed(2)}
          onChange={(v) => setParam('sigmaWall', v)}
          description="Bubble wall field strength (default: atanh(0.800) = 1.099)"
        />
        <ParamSlider
          label="&delta;/R (wall width)"
          value={deltaWall}
          min={0.02}
          max={0.5}
          step={0.01}
          format={(v) => v.toFixed(2)}
          onChange={(v) => setParam('deltaWall', v)}
          description="Wall thickness as fraction of bubble radius"
        />
      </GuidedDemo>

      {/* Main visualization: Bubble cross-section */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-2">
            <CardTitle className="text-base">Bubble Cross-Section: &sigma;(r) and g_tt(r)</CardTitle>
            <Badge variant="outline" className="text-xs">interactive</Badge>
          </div>
          <p className="text-sm text-slate-400 mt-1">
            &sigma; field transitions from +&sigma;* (matter) through 0 (wall) to &minus;&sigma;* (antimatter).
            g_tt stays positive everywhere &mdash; no horizon, no exotic matter.
          </p>
        </CardHeader>
        <CardContent>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={bubbleData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="rR"
                  label={{ value: 'r / R (radius / bubble radius)', position: 'bottom', offset: 10, fill: '#94a3b8' }}
                  stroke="#94a3b8"
                />
                <YAxis stroke="#94a3b8" domain={[-1.5, 2]} />
                <Tooltip content={<BRTTooltip />} />
                <Legend />
                <ReferenceLine x={1.0} stroke="#fbbf24" strokeDasharray="5 5" label={{ value: 'Wall', fill: '#fbbf24', position: 'top' }} />
                <ReferenceLine y={0} stroke="#475569" />
                <Line type="monotone" dataKey="sigma" stroke="#818cf8" strokeWidth={2} dot={false} name="&sigma;(r)" />
                <Line type="monotone" dataKey="gtt" stroke="#34d399" strokeWidth={2} dot={false} name="g_tt (> 0 always!)" />
                <Line type="monotone" dataKey="fBRT" stroke="#f472b6" strokeWidth={1.5} dot={false} name="f_BRT (shape fn)" strokeDasharray="4 2" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {/* Conformal factor visualization */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-2">
            <CardTitle className="text-base">Conformal Bubble: &Omega;(r) = cosh(&sigma;)</CardTitle>
          </div>
          <p className="text-sm text-slate-400 mt-1">
            The conformal factor cosh(&sigma;) is MINIMIZED at the wall center (&sigma;=0).
            The wall is the flattest point in the geometry. CPT-symmetric: cosh(s) = cosh(&minus;s).
          </p>
        </CardHeader>
        <CardContent>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={bubbleData} margin={{ top: 5, right: 20, bottom: 30, left: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis
                  dataKey="rR"
                  label={{ value: 'r / R', position: 'bottom', offset: 10, fill: '#94a3b8' }}
                  stroke="#94a3b8"
                />
                <YAxis stroke="#94a3b8" domain={[0.8, 'auto']} />
                <Tooltip content={<BRTTooltip />} />
                <Legend />
                <ReferenceLine x={1.0} stroke="#fbbf24" strokeDasharray="5 5" label={{ value: 'Wall', fill: '#fbbf24', position: 'top' }} />
                <Line type="monotone" dataKey="omega" stroke="#fb923c" strokeWidth={2.5} dot={false} name="&Omega; = cosh(&sigma;)" />
                <Line type="monotone" dataKey="grr" stroke="#a78bfa" strokeWidth={1.5} dot={false} name="g_rr = cosh&sup2;(&sigma;)" strokeDasharray="4 2" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </CardContent>
      </Card>

      {/* Metric components table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Metric Components at Key Locations</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Location</TableHead>
                <TableHead className="text-right">r/R</TableHead>
                <TableHead className="text-right">&sigma;</TableHead>
                <TableHead className="text-right">g_tt</TableHead>
                <TableHead className="text-right">g_rr</TableHead>
                <TableHead className="text-right">&Omega;</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {metricTable.map((row) => (
                <TableRow key={row.name}>
                  <TableCell className="font-medium">{row.name}</TableCell>
                  <TableCell className="text-right">{row.rR.toFixed(1)}</TableCell>
                  <TableCell className="text-right font-mono">{row.sigma.toFixed(4)}</TableCell>
                  <TableCell className={`text-right font-mono ${row.gtt > 0.99 ? 'text-green-400' : 'text-yellow-400'}`}>
                    {row.gtt.toFixed(4)}
                  </TableCell>
                  <TableCell className="text-right font-mono">{row.grr.toFixed(4)}</TableCell>
                  <TableCell className="text-right font-mono">{row.omega.toFixed(4)}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <div className="mt-3 text-sm text-slate-400">
            <span className="text-green-400 font-bold">g_tt &gt; 0 everywhere</span> &mdash;
            no exotic matter required. Compare Alcubierre: requires g_tt &lt; 0 (negative energy density).
          </div>
        </CardContent>
      </Card>

      {/* Key derived quantities */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm text-slate-400">Wall &sigma;</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-indigo-400">{sigmaWall.toFixed(4)}</p>
            <p className="text-xs text-slate-500 mt-1">&Delta;S = tanh(&sigma;) = {deltaS.toFixed(4)}</p>
          </CardContent>
        </Card>
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm text-slate-400">g_tt (inside bubble)</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-emerald-400">{gttInside.toFixed(4)}</p>
            <p className="text-xs text-slate-500 mt-1">1 &minus; tanh(&sigma;*) = 1 &minus; {deltaS.toFixed(3)} &gt; 0</p>
          </CardContent>
        </Card>
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm text-slate-400">H abundance</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-orange-400">73%</p>
            <p className="text-xs text-slate-500 mt-1">of baryonic mass &mdash; the building block</p>
          </CardContent>
        </Card>
      </div>

      {/* Bubble structure diagram */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Bubble Structure: CPT Domain Wall</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="bg-slate-950 rounded-lg p-6 font-mono text-sm leading-relaxed">
            <div className="text-center space-y-1">
              <p className="text-slate-500">r = 0 (center)&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;r = R (wall)&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;r &rarr; &infin;</p>
              <p className="text-slate-600">&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;</p>
              <p>
                <span className="text-indigo-400">&sigma; = +&sigma;*&emsp;&emsp;</span>
                <span className="text-yellow-400">&emsp;&emsp;&emsp;&sigma; &rarr; 0&emsp;&emsp;&emsp;</span>
                <span className="text-pink-400">&emsp;&emsp;&emsp;&sigma; = &minus;&sigma;*</span>
              </p>
              <p>
                <span className="text-indigo-400">HYDROGEN&emsp;&emsp;</span>
                <span className="text-yellow-400">&emsp;&emsp;&ensp;FLAT VACUUM&emsp;&emsp;</span>
                <span className="text-pink-400">&emsp;&emsp;ANTI-HYDROGEN</span>
              </p>
              <p>
                <span className="text-indigo-400">(matter)&emsp;&emsp;&emsp;</span>
                <span className="text-yellow-400">&emsp;&emsp;(Minkowski)&emsp;&emsp;&emsp;</span>
                <span className="text-pink-400">&emsp;&emsp;(antimatter mirror)</span>
              </p>
              <p className="text-slate-600">&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;&boxh;</p>
              <p className="text-emerald-400 mt-3">g_tt = 1 &minus; tanh(|&sigma;|) &gt; 0&emsp;<strong>EVERYWHERE</strong></p>
              <p className="text-emerald-400">&Omega; = cosh(&sigma;) minimized at wall &rarr; flattest point</p>
              <p className="text-orange-400 mt-2">CPT isometry: &sigma; &rarr; &minus;&sigma; (gap49, Poincar&eacute;)</p>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Predictions */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-2">
            <CardTitle className="text-base">Falsifiable Predictions</CardTitle>
            <Badge variant="outline" className="text-amber-400 border-amber-600">5 predictions</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>#</TableHead>
                <TableHead>Prediction</TableHead>
                <TableHead>Test</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {[
                { pred: 'POSITIVE energy (no exotic matter)', test: 'Compute T\u2070\u2070 from BRT Lagrangian' },
                { pred: 'Wall = CPT domain wall (H\u2013H\u0304 boundary)', test: 'Simulate H\u2013H\u0304 annihilation in spherical geometry' },
                { pred: 'Shape function = tanh (bounded by 1)', test: 'Compare to Alcubierre top-hat' },
                { pred: 'Energy ~ \u03C3\u00B3/\u03B4 (kink scaling)', test: 'Numerical \u03C3 field simulation' },
                { pred: 'Hydrogen abundance sufficient for raw material', test: '73% of baryonic mass is hydrogen' },
              ].map((row, i) => (
                <TableRow key={i}>
                  <TableCell className="font-mono text-slate-500">{i + 1}</TableCell>
                  <TableCell>{row.pred}</TableCell>
                  <TableCell className="text-slate-400">{row.test}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Connection chain */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Derivation Chain</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex flex-wrap gap-2 items-center text-sm">
            {[
              { script: 'gap37', label: 'tanh UNIQUE' },
              { script: 'gap49', label: 'CPT isometry' },
              { script: 'gap85', label: 'Lagrangian' },
              { script: 'gap95', label: '0.800 emergence' },
              { script: 'gap96', label: 'g_tt > 0' },
              { script: 'gap119', label: 'Orchestrator' },
              { script: 'gap124', label: 'H = 11 bits' },
              { script: 'gap125', label: 'Warp bubble' },
            ].map((item, i) => (
              <span key={item.script} className="flex items-center gap-1">
                <Badge variant="outline" className="text-xs">{item.script}</Badge>
                <span className="text-slate-400">{item.label}</span>
                {i < 7 && <span className="text-slate-600 mx-1">&rarr;</span>}
              </span>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
