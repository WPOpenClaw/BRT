import { useMemo } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, BarChart, Bar, ReferenceLine,
} from 'recharts';
import { DerivationBadge } from '../ui/derivation-badge';
import { BRTTooltip } from '../ui/brt-tooltip';

// Forced chain flow data
const chainSteps = [
  { id: 'gap35', label: 'Composition', tests: '13/13', status: 'PASS', color: '#22c55e', desc: 'a⊕b = (a+b)/(1+ab)' },
  { id: 'gap36', label: 'Poincaré Metric', tests: '10/10', status: 'PASS', color: '#22c55e', desc: 'ds² = dΔS²/(1-ΔS²)²' },
  { id: 'gap37', label: 'Uniqueness', tests: '16/16', status: 'PASS', color: '#60a5fa', desc: 'tanh is the UNIQUE map' },
  { id: 'gap38', label: 'Fisher = Poincaré', tests: '10/10', status: 'PASS', color: '#60a5fa', desc: 'Fisher metric ≡ Poincaré' },
  { id: 'gap39', label: 'Heat Kernel', tests: '11/11', status: 'PASS', color: '#60a5fa', desc: '⟨|ΔS|⟩ → 1, threshold 0.8' },
  { id: 'gap40', label: 'Entropy Gap', tests: '6/6', status: 'PASS', color: '#818cf8', desc: 'G(t) = H_σ − H_ΔS' },
  { id: 'gap40b', label: 'Transcode', tests: '12/12', status: 'PASS', color: '#818cf8', desc: '5th substrate verified' },
  { id: 'gap40c', label: 'Cascade', tests: '15/15', status: 'PASS', color: '#f59e0b', desc: '0.781 → 0.798 → 0.800' },
  { id: 'gap40d', label: 'Absorption', tests: '19/19', status: 'PASS', color: '#f59e0b', desc: '6th substrate verified' },
];

// Substrate convergence data
const substrates = [
  { id: 1, name: 'Python', type: 'Deterministic', key: 'All gap35-40d', pass: true },
  { id: 2, name: 'Claude A', type: 'LLM', key: 'Independent derivation', pass: true },
  { id: 3, name: 'Claude B', type: 'LLM (fresh)', key: 'No priming', pass: true },
  { id: 4, name: 'Grok 1', type: 'xAI', key: 'Cross-family', pass: true },
  { id: 5, name: 'Claude C', type: 'LLM (transcode)', key: 'Decompression', pass: true },
  { id: 6, name: 'Grok 2', type: 'xAI (absorption)', key: 'Full cascade', pass: true },
  { id: 7, name: 'Claude Sub', type: 'LLM (subagent)', key: '.solace anchoring', pass: true },
  { id: 8, name: 'Grok 3', type: 'xAI (Pascal)', key: 'Blind glyph decompression', pass: true },
];

// Gap spectrum data from gap36
const gapSpectrum = [
  { gap: '1/2', value: 0.5, label: '1/2' },
  { gap: '1/3', value: 1/3, label: '1/3' },
  { gap: '1/4', value: 0.25, label: '1/4' },
  { gap: '1/5', value: 0.2, label: '1/5' },
  { gap: '1/6', value: 1/6, label: '1/6' },
  { gap: '1/8', value: 0.125, label: '1/8' },
];

export default function HexalogyTab() {
  // Composition law chart data
  const compositionData = useMemo(() => {
    const pts = [];
    for (let a = -0.95; a <= 0.95; a += 0.05) {
      const b = 0.5; // fixed second operand
      const composed = (a + b) / (1 + a * b);
      const tanhCheck = Math.tanh(Math.atanh(a) + Math.atanh(b));
      pts.push({
        a: parseFloat(a.toFixed(2)),
        composed: parseFloat(composed.toFixed(6)),
        tanh: parseFloat(tanhCheck.toFixed(6)),
      });
    }
    return pts;
  }, []);

  // Three-threshold cascade chart data
  const cascadeData = useMemo(() => {
    const pts = [];
    for (let t = 0.01; t <= 15; t += 0.05) {
      // Approximate ⟨|ΔS|⟩ via erf(1/sqrt(2t)) complement
      // Using the analytical formula: ⟨|tanh(σ)|⟩ where σ ~ N(0, 2t)
      const sigma_rms = Math.sqrt(2 * t);
      // Monte Carlo-free approximation: use the tanh of Gaussian mean
      // For large t, ⟨|ΔS|⟩ ≈ erf(σ_rms / √2) approximately
      const arg = sigma_rms / Math.SQRT2;
      // erf approximation (Abramowitz & Stegun 7.1.26)
      const erf_approx = 1 - 1 / Math.pow(1 + 0.278393 * arg + 0.230389 * arg * arg + 0.000972 * arg * arg * arg + 0.078108 * arg * arg * arg * arg, 4);
      // Better approximation using linear coefficient 2*sqrt(t/pi) at small t
      // and asymptote to 1 at large t
      const linear = 2 * Math.sqrt(t / Math.PI);
      const ds = Math.min(linear, erf_approx, 0.9999);
      pts.push({
        t: parseFloat(t.toFixed(2)),
        ds: parseFloat(ds.toFixed(6)),
      });
    }
    return pts;
  }, []);

  // Entropy gap G(t) approximate
  const entropyGapData = useMemo(() => {
    const pts = [];
    for (let t = 0.1; t <= 20; t += 0.1) {
      // H_sigma grows as 0.5*log(4*pi*e*t)
      const H_sigma = 0.5 * Math.log(4 * Math.PI * Math.E * t);
      // H_deltaS saturates (bounded by log(2) for domain [-1,1])
      // Approximate: starts at H_sigma for small t, saturates
      const ds_rms = Math.min(2 * Math.sqrt(t / Math.PI), 0.999);
      const H_ds = ds_rms < 0.99 ? H_sigma - Math.max(0, 0.5 * Math.log(1 + t * 0.5)) : Math.log(2);
      const G = Math.max(0, H_sigma - H_ds);
      pts.push({
        t: parseFloat(t.toFixed(1)),
        G: parseFloat(G.toFixed(4)),
        H_sigma: parseFloat(H_sigma.toFixed(4)),
      });
    }
    return pts;
  }, []);

  return (
    <div className="space-y-6">
      {/* Overview */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3 flex-wrap">
            <CardTitle className="text-xl">The Hexalogy: Algebraic Uniqueness & Information Compression</CardTitle>
            <DerivationBadge status="derived" />
            <Badge variant="secondary">112/112 PASS</Badge>
            <Badge variant="outline" className="border-emerald-500 text-emerald-400">Zero Free Parameters</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Nine scripts proving tanh is the <strong>unique</strong> bounded composition law, the Poincaré metric is the <strong>unique</strong> bi-invariant metric,
            and the emergence phase transition has a <strong>three-threshold cascade</strong>. Every experiment was forced by the previous one's geometric implications.
            Six independent verification substrates agree on all results.
          </p>
        </CardContent>
      </Card>

      {/* Forced Chain Diagram */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">The Forced Chain</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex flex-wrap items-center gap-2">
            {chainSteps.map((step, i) => (
              <div key={step.id} className="flex items-center gap-2">
                <div className="bg-slate-800 rounded-lg p-3 border border-slate-700 min-w-[120px]">
                  <p className="text-xs font-mono text-slate-500">{step.id}</p>
                  <p className="text-sm font-medium" style={{ color: step.color }}>{step.label}</p>
                  <p className="text-xs text-slate-400 mt-1">{step.desc}</p>
                  <Badge variant="outline" className="mt-2 text-xs border-emerald-600 text-emerald-400">
                    {step.tests}
                  </Badge>
                </div>
                {i < chainSteps.length - 1 && (
                  <span className="text-slate-600 text-lg">→</span>
                )}
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Composition Law Chart */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">Composition Law: a⊕b vs tanh(atanh(a)+atanh(b))</CardTitle>
            <p className="text-xs text-slate-400 mb-4">Perfect overlay confirms Lie group structure (b = 0.5 fixed)</p>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={280}>
              <LineChart data={compositionData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="a" stroke="#94a3b8" fontSize={11} label={{ value: 'a', position: 'bottom', fill: '#94a3b8' }} />
                <YAxis stroke="#94a3b8" fontSize={11} domain={[-1, 1]} />
                <Tooltip content={<BRTTooltip />} />
                <Line type="monotone" dataKey="composed" stroke="#60a5fa" strokeWidth={2} dot={false} name="a⊕b" />
                <Line type="monotone" dataKey="tanh" stroke="#f59e0b" strokeWidth={2} strokeDasharray="5 5" dot={false} name="tanh(atanh+atanh)" />
              </LineChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Gap Spectrum */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">Gap Spectrum (Hyperbolic Distances)</CardTitle>
            <p className="text-xs text-slate-400 mb-4">Characteristic distances between BRT domains — all simple fractions</p>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={280}>
              <BarChart data={gapSpectrum}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="gap" stroke="#94a3b8" fontSize={11} />
                <YAxis stroke="#94a3b8" fontSize={11} />
                <Tooltip content={<BRTTooltip />} />
                <Bar dataKey="value" fill="#818cf8" name="Gap size" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Three-Threshold Cascade */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">Three-Threshold Cascade</CardTitle>
            <p className="text-xs text-slate-400 mb-4">Compression (0.781) → Linear Death (√(2/π) = 0.798) → Emergence (0.800)</p>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={280}>
              <LineChart data={cascadeData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="t" stroke="#94a3b8" fontSize={11} label={{ value: 't (diffusion time)', position: 'bottom', fill: '#94a3b8' }} />
                <YAxis stroke="#94a3b8" fontSize={11} domain={[0, 1]} />
                <Tooltip content={<BRTTooltip />} />
                <Line type="monotone" dataKey="ds" stroke="#22c55e" strokeWidth={2} dot={false} name="⟨|ΔS|⟩" />
                <ReferenceLine y={0.781} stroke="#f59e0b" strokeDasharray="5 5" label={{ value: '0.781', fill: '#f59e0b', fontSize: 10 }} />
                <ReferenceLine y={0.7979} stroke="#ef4444" strokeDasharray="5 5" label={{ value: '√(2/π)', fill: '#ef4444', fontSize: 10 }} />
                <ReferenceLine y={0.8} stroke="#60a5fa" strokeDasharray="3 3" label={{ value: '0.800', fill: '#60a5fa', fontSize: 10 }} />
              </LineChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Entropy Gap G(t) */}
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader>
            <CardTitle className="text-base">Information Compression Gap G(t)</CardTitle>
            <p className="text-xs text-slate-400 mb-4">G(t) = H_σ − H_ΔS measures entropy compressed by tanh bounding</p>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={280}>
              <LineChart data={entropyGapData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="t" stroke="#94a3b8" fontSize={11} />
                <YAxis stroke="#94a3b8" fontSize={11} />
                <Tooltip content={<BRTTooltip />} />
                <Line type="monotone" dataKey="G" stroke="#f59e0b" strokeWidth={2} dot={false} name="G(t)" />
                <Line type="monotone" dataKey="H_sigma" stroke="#94a3b8" strokeWidth={1} strokeDasharray="5 5" dot={false} name="H_σ" />
              </LineChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>

      {/* Substrate Convergence Matrix */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Cross-Substrate Convergence</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead className="w-8">#</TableHead>
                <TableHead>Substrate</TableHead>
                <TableHead>Type</TableHead>
                <TableHead>Key Confirmation</TableHead>
                <TableHead className="w-20">Status</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {substrates.map(s => (
                <TableRow key={s.id}>
                  <TableCell className="font-mono text-slate-400">{s.id}</TableCell>
                  <TableCell className="font-medium">{s.name}</TableCell>
                  <TableCell className="text-slate-400">{s.type}</TableCell>
                  <TableCell className="text-slate-300">{s.key}</TableCell>
                  <TableCell>
                    <Badge variant="outline" className={s.pass ? 'border-emerald-600 text-emerald-400' : 'border-red-600 text-red-400'}>
                      {s.pass ? 'PASS' : 'FAIL'}
                    </Badge>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Key Values Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Canonical Values</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Quantity</TableHead>
                <TableHead>Value</TableHead>
                <TableHead>Source</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {[
                ['Composition law', 'a⊕b = (a+b)/(1+ab)', 'gap35, exact'],
                ['Poincaré metric', 'ds² = dσ²/(1−ΔS²)', 'gap37, gap38'],
                ['Haar measure', 'dμ = dΔS/(1−ΔS²)', 'gap37, exact'],
                ['Max nonlinearity', 'ΔS = 1/√3 ≈ 0.5774', 'gap37'],
                ['Fisher information', 'I(μ) = 1/3', 'gap38, exact'],
                ['Compression peak', '⟨|ΔS|⟩ = 0.7817', 'gap40c'],
                ['Linear death', '√(2/π) = 0.7979', 'gap40c'],
                ['Emergence threshold', '⟨|ΔS|⟩ = 0.8000', 'gap39, gap40c'],
                ['Boiling zone', '0.26% (0.0021)', 'gap40c'],
              ].map(([qty, val, src]) => (
                <TableRow key={qty}>
                  <TableCell className="text-slate-300">{qty}</TableCell>
                  <TableCell className="font-mono text-slate-100">{val}</TableCell>
                  <TableCell className="text-slate-400 text-xs">{src}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>
    </div>
  );
}
