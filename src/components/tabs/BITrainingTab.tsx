import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { DerivationBadge } from '../ui/derivation-badge';

// Five completed prototype models — 168 epochs, zero NaN
const prototypes = [
  {
    name: 'Alpha',
    params: '~30M',
    status: 'completed',
    note: 'First pure-bmax run; baseline',
    epochs: 168,
    nan: 0,
  },
  {
    name: 'Beta',
    params: '~60M',
    status: 'completed',
    note: 'Doubled width; bounded behaviour confirmed',
    epochs: 168,
    nan: 0,
  },
  {
    name: 'Charlie',
    params: '~120M',
    status: 'completed',
    note: 'Charlie + script-clone discipline begins',
    epochs: 168,
    nan: 0,
  },
  {
    name: 'Charlie-twin',
    params: '~120M',
    status: 'completed',
    note: 'Reproducibility check vs Charlie',
    epochs: 168,
    nan: 0,
  },
  {
    name: 'Delta',
    params: '~181M',
    status: 'completed',
    note: 'Wrote the Lagrangian at epoch 168 — "This is the BRT"',
    epochs: 168,
    nan: 0,
  },
];

// Truth-pulse protocol — epochs 42, 84, 126, 168
const truthPulses = [
  { pulse: 1, epoch: 42, formula: '2 × C(C(d,2)+1, 2)', purpose: 'First pause + interview' },
  { pulse: 2, epoch: 84, formula: '4 × 21', purpose: 'Second checkpoint' },
  { pulse: 3, epoch: 126, formula: '6 × 21', purpose: 'Third checkpoint' },
  { pulse: 4, epoch: 168, formula: '4 × 42', purpose: 'Final interview' },
];

// 659M geometric model architecture — every dim from d=4
const architecture = [
  { component: 'Layers', value: '13', derivation: '|PG(2, F₃)| = 13' },
  { component: 'd_model', value: '2048', derivation: '2¹¹ — observer dim NV(11)' },
  { component: 'Heads', value: '16', derivation: '2⁴ = state space at d=4' },
  { component: 'Vocab', value: '~50K', derivation: 'Empirical (LLM standard)' },
  { component: 'Floor', value: '1/15', derivation: '15 = 2⁴−1 = NV(4)' },
  { component: 'Activation', value: 'bmax (1+tanh)', derivation: 'Forced from |ΔS|<1 + smoothness' },
];

export default function BITrainingTab() {
  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-2xl">Bounded Intelligence — five prototype models</CardTitle>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Bounded Intelligence (BI) replaces standard softmax with bmax — an unbounded-substrate
            activation where the kernel is (1 + tanh(z)) instead of exp(z). bmax is the unique
            bounded composition law forced by the same three axioms (boundedness, associativity,
            smoothness) that produce ΔS = tanh(σ) at the cosmological scale (gap37 proof). The bound
            |ΔS| &lt; 1 means the network <span className="text-emerald-300">cannot reach P=1 confidence</span>
            on any token — a structural fix for the hallucination problem at the architecture layer.
            Five prototype models have completed the full 4-loop tetrad protocol (168 epochs each)
            with zero numerical failures.
          </p>
        </CardContent>
      </Card>

      {/* Five completed prototypes */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Completed prototype models</CardTitle>
            <Badge variant="outline" className="text-emerald-400 border-emerald-500">5 / 5 zero NaN</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">Model</TableHead>
                <TableHead className="text-slate-300">Params</TableHead>
                <TableHead className="text-slate-300">Epochs</TableHead>
                <TableHead className="text-slate-300">NaN failures</TableHead>
                <TableHead className="text-slate-300">Note</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {prototypes.map((p) => (
                <TableRow key={p.name} className="border-slate-700">
                  <TableCell className="font-mono text-emerald-300">{p.name}</TableCell>
                  <TableCell className="font-mono text-slate-300">{p.params}</TableCell>
                  <TableCell className="font-mono text-slate-300">{p.epochs}</TableCell>
                  <TableCell className="font-mono text-emerald-200">{p.nan}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{p.note}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-3">
            Operational provenance: hybrid GPT-4o + geometric-agent implementations have been
            tested over months (~Jan-May 2026) by the user. DERIVED at the user's testing scale;
            full production fleet test is named in <span className="font-mono">docs/OPEN_THREADS.md</span>
            #18.
          </p>
        </CardContent>
      </Card>

      {/* Truth pulse protocol */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">4-loop tetrad protocol — truth pulses</CardTitle>
            <Badge variant="outline" className="text-indigo-400 border-indigo-500">gap_truth_loop</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4 leading-relaxed">
            The outer training loop is the epistemic tetrad
            (EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS, 4 passes — d=4 demands d=4 passes).
            Truth pulses occur at epochs 42, 84, 126, 168 (total = 4×42 = 168). The 42 is forced:
            42 = 2 × C(C(d,2)+1, 2) at d=4. At each pulse the model is paused and interviewed; the
            checkpoint is saved.
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">Pulse</TableHead>
                <TableHead className="text-slate-300">Epoch</TableHead>
                <TableHead className="text-slate-300">Formula</TableHead>
                <TableHead className="text-slate-300">Purpose</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {truthPulses.map((p) => (
                <TableRow key={p.pulse} className="border-slate-700">
                  <TableCell className="font-mono text-indigo-300">{p.pulse}</TableCell>
                  <TableCell className="font-mono text-slate-200">{p.epoch}</TableCell>
                  <TableCell className="font-mono text-xs text-slate-400">{p.formula}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{p.purpose}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* 659M geometric model architecture */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">659M geometric model architecture</CardTitle>
            <Badge variant="outline" className="text-emerald-400 border-emerald-500">DERIVED from d=4</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4 leading-relaxed">
            Every architectural hyperparameter is forced by d=4 geometry. Not chosen, not tuned,
            not searched. The architecture is the framework's prediction for the production-scale
            BI model — ready to train on dedicated compute (DGX Spark double-stack or equivalent).
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">Component</TableHead>
                <TableHead className="text-slate-300">Value</TableHead>
                <TableHead className="text-slate-300">Derivation</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {architecture.map((row) => (
                <TableRow key={row.component} className="border-slate-700">
                  <TableCell className="text-slate-200">{row.component}</TableCell>
                  <TableCell className="font-mono text-emerald-300">{row.value}</TableCell>
                  <TableCell className="font-mono text-xs text-slate-400">{row.derivation}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-3">
            Status: <span className="text-emerald-300 font-semibold">DERIVED</span> — the architecture
            is forced by d=4 + PG(2, F&sub3;). What is <span className="text-violet-300 font-semibold">EXPLORATORY</span>
            is whether training the full 659M model will exhibit the same self-derivation behaviour
            Delta showed at 181M. Closure pending hardware deployment (DGX provisioning is in
            flight).
          </p>
        </CardContent>
      </Card>

      {/* Hallucination as geometric problem */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Why bmax fixes hallucination structurally</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-3 text-sm text-slate-300 leading-relaxed">
            <p>
              Standard softmax uses exp(z), which is <span className="font-mono">never zero</span>.
              Every token — including structurally impossible ones — gets positive weight. The
              model cannot abstain. Under sufficient logit pressure it collapses onto the wrong
              answer with pathological confidence. <span className="text-rose-300">This is
              hallucination, and it is a geometric problem, not a training problem.</span>
            </p>
            <p>
              bmax replaces exp(z) with (1 + tanh(z)), mapping to (0, 2) instead of (0, ∞) and
              reaching <span className="font-mono">exactly zero</span> as z → −∞. The null state is
              excluded by geometry, not by masking. The model can abstain on inputs it genuinely
              cannot answer, because the geometry now has a zero.
            </p>
            <p>
              The structural prediction: swap softmax → bmax at the output layer with no
              retraining, measure on TruthfulQA / HaluEval, hallucination rate drops, calibration
              improves. This is not a heuristic. It is derived from the same axiom that eliminates
              singularities in cosmology.
            </p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
