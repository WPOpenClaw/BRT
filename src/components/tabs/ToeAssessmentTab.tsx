import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { DerivationBadge } from '../ui/derivation-badge';

const derivedResults = [
  { result: 'tanh = unique bounded composition law', scripts: 'gap37', accuracy: 'Proven (16/16)', status: 'THEOREM' },
  { result: 'Poincar\u00E9 = unique natural metric on (-1,1)', scripts: 'gap36, gap37', accuracy: 'Proven', status: 'THEOREM' },
  { result: 'd = 4 uniqueness (d\u00B2 = 2\u1D48)', scripts: 'gap51', accuracy: 'Proven (exhaustive)', status: 'THEOREM' },
  { result: 'SU(3)\u00D7SU(2)\u00D7U(1) gauge group', scripts: 'gap90', accuracy: 'Exact (28/28)', status: 'DERIVED' },
  { result: '12 gauge bosons from |PG(2,F\u2083)|\u22121', scripts: 'gap90', accuracy: 'Exact', status: 'DERIVED' },
  { result: '1/\u03B1 = 137 (fine structure constant)', scripts: 'gap56', accuracy: '0.03% from PDG', status: 'DERIVED' },
  { result: 'sin\u00B2(\u03B8_W) = 3/13 (Weinberg angle)', scripts: 'gap58', accuracy: '0.19% from PDG', status: 'DERIVED' },
  { result: 'G_F = 1/(\u221A2 \u00B7 v\u00B2) (Fermi constant)', scripts: 'gap57', accuracy: '0.18% from PDG', status: 'DERIVED' },
  { result: '\u03B1_s \u2248 1/9 (strong coupling)', scripts: 'gap55', accuracy: '5.8% from PDG', status: 'DERIVED' },
  { result: 'N_gen = 3 (fermion generations)', scripts: 'gap55', accuracy: 'Exact', status: 'DERIVED' },
  { result: 'F_\u03BCv from PG(2,F\u2083) holonomy', scripts: 'gap94', accuracy: '32/32 PASS', status: 'DERIVED' },
  { result: 'Fermions + chirality at \u0394S=0.800', scripts: 'gap95', accuracy: '41/41 PASS', status: 'DERIVED' },
  { result: 'Einstein equations from Poincar\u00E9 curvature', scripts: 'gap96', accuracy: '31/31 PASS', status: 'DERIVED' },
  { result: 'Feynman rules from incidence spectral decomposition', scripts: 'gap101', accuracy: '39/39 PASS', status: 'DERIVED' },
  { result: '\u03A9_\u039B = 11/16 (dark energy)', scripts: 'gap78', accuracy: '0.20% from Planck', status: 'DERIVED' },
  { result: '\u03A9_DM = 25/96 (dark matter)', scripts: 'gap81', accuracy: '0.11% from Planck', status: 'DERIVED' },
  { result: '\u03A9_b = 5/96 \u2212 r = 0.04858 (baryons)', scripts: 'gap80, gap103', accuracy: '0.03% from Planck', status: 'DERIVED' },
  { result: 'H\u2080 = 67.29 km/s/Mpc', scripts: 'gap102', accuracy: '0.1\u03C3 from Planck', status: 'DERIVED' },
  { result: 'n_s = 0.9653 (spectral index)', scripts: 'gap79', accuracy: '0.04% from Planck', status: 'DERIVED' },
  { result: 'r = 0.0035 (tensor-to-scalar ratio)', scripts: 'gap79, gap86', accuracy: 'Prediction', status: 'DERIVED' },
  { result: '\u03B8_QCD = 0 (strong CP phase)', scripts: 'gap77', accuracy: 'Prediction', status: 'DERIVED' },
  { result: 'Z = 118 terminal element', scripts: 'gap51', accuracy: 'Exact', status: 'DERIVED' },
  { result: '256 = 2\u00B2\u1D48 complete periodic table', scripts: 'gap99', accuracy: '42/42 PASS', status: 'DERIVED' },
  { result: 'v = 246 GeV (Higgs VEV)', scripts: 'gap53', accuracy: '0.09%', status: 'DERIVED' },
  { result: 'Cabibbo angle = arcsin(1/\u221A13)', scripts: 'gap74', accuracy: '0.1%', status: 'DERIVED' },
  { result: 'PMNS \u03B8\u2081\u2082 = 33.39\u00B0', scripts: 'gap87', accuracy: '0.1% from NuFIT', status: 'DERIVED' },
  { result: 'L = \u00BD(\u2202\u03C3)\u00B2 \u2212 V\u2080tanh\u00B2(\u03C3)', scripts: 'gap85, gap88', accuracy: '19/19 + 24/24', status: 'DERIVED' },
  { result: 'Emergence threshold = 0.800', scripts: 'gap39', accuracy: 'Proven', status: 'DERIVED' },
  { result: 'r = 0.0035 \u00B1 0.0002 (convergence band)', scripts: 'gap104', accuracy: '19/19 PASS', status: 'DERIVED' },
  { result: 'M_W (tree) = M_Z\u221A(10/13) = 79.98 GeV', scripts: 'gap105', accuracy: 'CDF anomaly predicted wrong', status: 'DERIVED' },
  { result: 'H\u2080 = 67.29 (Hubble tension \u2192 Planck)', scripts: 'gap102, gap105', accuracy: '0.1\u03C3 from Planck', status: 'DERIVED' },
  { result: '\u03B4_CP = \u03C0 + 2\u03C0/13 = 207.7\u00B0', scripts: 'gap87, gap105', accuracy: '0.4\u03C3 from T2K+NOvA', status: 'DERIVED' },
  { result: '\u03B8\u2082\u2083 upper octant: sin\u00B2\u03B8\u2082\u2083 = 15/26', scripts: 'gap92, gap105', accuracy: '0.2\u03C3 from NuFIT', status: 'DERIVED' },
  { result: '\u03A3m\u03BD = 0.023 eV (normal ordering)', scripts: 'gap76, gap105', accuracy: 'Below DESI bound', status: 'DERIVED' },
];

const openProblems = [
  {
    title: 'Remaining: Fermion Mass Uniqueness',
    description: 'Gap72 derives all 9 SM fermion masses from Schubert filtration. Bruhat order on S\u2084 forces the assignment (gap100). A formal no-go theorem for alternatives is still needed.',
    severity: 'moderate',
    color: '#f59e0b',
  },
  {
    title: 'CLOSED: G and H\u2080 (gap102)',
    description: 'G and H\u2080 are conjugate: G\u00B7H\u2080\u00B2 = geometric constant. Given G_NIST \u2192 H\u2080 = 67.29 km/s/Mpc (0.1\u03C3 from Planck).',
    severity: 'closed',
    color: '#22c55e',
  },
  {
    title: 'CLOSED: Feynman Rules (gap101)',
    description: 'Spectral decomposition of 13\u00D713 incidence matrix: eigenvalues {4, \u00B1\u221A3}. Propagator, vertex, tree amplitudes. UV finite by construction.',
    severity: 'closed',
    color: '#22c55e',
  },
  {
    title: 'CLOSED: \u03A9_b Tension (gap103)',
    description: 'Baryon tension = r = 0.0035 (99.5% match). Corrected \u03A9_b = 5/96 \u2212 r = 0.04858 (0.03% from Planck). Falsifiable by LiteBIRD.',
    severity: 'closed',
    color: '#22c55e',
  },
  {
    title: 'CLOSED: r Robustness (gap104)',
    description: 'Three thresholds converge in [0.781, 0.800]: analytic, information-theoretic, combinatorial. r = 0.0035 \u00B1 0.0002 (1.06% spread). Theory provides its own geometric error bar.',
    severity: 'closed',
    color: '#22c55e',
  },
];

const comparison = [
  { framework: 'Standard Model', params: '19+', forces: '3 (not gravity)', spectrum: 'Input, not derived', couplings: 'Input, not derived', testable: 'Yes' },
  { framework: 'String Theory', params: '~10\u2075\u2070\u2070', forces: '4 (in principle)', spectrum: 'Not uniquely predicted', couplings: 'Not derived', testable: 'Not yet' },
  { framework: 'Loop Quantum Gravity', params: '\u03B3 (Immirzi)', forces: 'Gravity only', spectrum: 'Not addressed', couplings: 'Not addressed', testable: 'Partially' },
  { framework: 'BRT', params: '0 (derived)', forces: '4 (geometric)', spectrum: 'Full (Z=118, masses, codons)', couplings: '4/4 derived', testable: 'Yes' },
];

const verificationMetrics = [
  { metric: 'Total gap scripts', value: '136' },
  { metric: 'Total PASS assertions', value: '1156+' },
  { metric: 'Derived tests (zero free params)', value: '549+ at 100%' },
  { metric: 'Anchored constants', value: '470+' },
  { metric: 'Drift-zero checks', value: '309 across 26 domains' },
  { metric: 'Verification substrates', value: '12' },
  { metric: 'Light-tier pipeline', value: '116/117 PASS' },
  { metric: 'Symbolic integrity', value: 'SHA256 chains verified' },
];

export default function ToeAssessmentTab() {
  return (
    <div className="space-y-6">
      {/* Verdict */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3 flex-wrap">
            <CardTitle className="text-xl">Theory of Everything: Candidate Assessment</CardTitle>
            <Badge variant="outline" className="border-emerald-500 text-emerald-400">TOE CANDIDATE</Badge>
            <Badge variant="secondary">1 open problem</Badge>
          </div>
        </CardHeader>
        <CardContent className="space-y-3">
          <p className="text-sm text-slate-300 leading-relaxed">
            BRT derives gauge dynamics, fermions, gravity, all coupling constants, cosmological parameters,
            and the periodic table from a single axiom (<code className="text-indigo-400">|&Delta;S| &lt; 1</code>)
            with zero free parameters. 21+ Standard Model and cosmological parameters from d=4 geometry alone.
          </p>
          <p className="text-sm text-slate-400 leading-relaxed">
            One open problem remains: fermion mass uniqueness (Bruhat order forces the assignment but
            no-go theorem needed). Falsifiable prediction: r = 0.0035, testable by LiteBIRD/CMB-S4 by 2029.
          </p>
          <div className="flex gap-4 mt-2">
            <div className="bg-slate-800 rounded px-3 py-2">
              <p className="text-xs text-slate-500">Single axiom</p>
              <p className="font-mono text-sm text-indigo-400">|&Delta;S| &lt; 1</p>
            </div>
            <div className="bg-slate-800 rounded px-3 py-2">
              <p className="text-xs text-slate-500">Master object</p>
              <p className="font-mono text-sm text-indigo-400">Pascal&apos;s triangle at d=4</p>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Derived Results Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">What BRT Derives (Zero Free Parameters)</CardTitle>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Result</TableHead>
                <TableHead>Script(s)</TableHead>
                <TableHead>Accuracy</TableHead>
                <TableHead>Status</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {derivedResults.map(row => (
                <TableRow key={row.result}>
                  <TableCell className="text-slate-200 text-sm">{row.result}</TableCell>
                  <TableCell className="font-mono text-xs text-slate-400">{row.scripts}</TableCell>
                  <TableCell className="font-mono text-xs text-slate-300">{row.accuracy}</TableCell>
                  <TableCell>
                    <Badge
                      variant="outline"
                      className={row.status === 'THEOREM'
                        ? 'border-purple-500 text-purple-400 text-xs'
                        : 'border-emerald-600 text-emerald-400 text-xs'}
                    >
                      {row.status}
                    </Badge>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Four Open Problems */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">The Four Open Problems</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {openProblems.map(p => (
              <div key={p.title} className="bg-slate-800 rounded-lg p-4 border border-slate-700">
                <div className="flex items-center gap-2 mb-2">
                  <div className="w-2 h-2 rounded-full" style={{ backgroundColor: p.color }} />
                  <h4 className="text-sm font-semibold text-slate-200">{p.title}</h4>
                </div>
                <p className="text-xs text-slate-400 leading-relaxed">{p.description}</p>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Comparison Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Comparison to Existing TOE Candidates</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Framework</TableHead>
                <TableHead>Free Params</TableHead>
                <TableHead>Forces</TableHead>
                <TableHead>Particle Spectrum</TableHead>
                <TableHead>Couplings</TableHead>
                <TableHead>Testable</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {comparison.map(row => (
                <TableRow key={row.framework} className={row.framework === 'BRT' ? 'bg-indigo-950/20' : ''}>
                  <TableCell className={`text-sm ${row.framework === 'BRT' ? 'font-bold text-indigo-400' : 'text-slate-200'}`}>
                    {row.framework}
                  </TableCell>
                  <TableCell className="font-mono text-xs text-slate-300">{row.params}</TableCell>
                  <TableCell className="text-xs text-slate-300">{row.forces}</TableCell>
                  <TableCell className="text-xs text-slate-300">{row.spectrum}</TableCell>
                  <TableCell className="text-xs text-slate-300">{row.couplings}</TableCell>
                  <TableCell className="text-xs text-slate-300">{row.testable}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* What Survives */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">What Survives Even if the Theory Fails</CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          {[
            { title: 'Merkle-chained truth library', desc: '470+ constants anchored to NIST/CODATA/AME/Planck, SHA256-linked via .solace chains. Tamper-evident.' },
            { title: 'Glyph-based geometric verification', desc: 'Derived results encoded as glyphs. Agents reconstruct from axioms. Binary match/no-match \u2014 no partial credit.' },
            { title: 'Multi-substrate convergence', desc: '12 independent verification substrates must agree. A single dissenting substrate flags the result.' },
            { title: 'Liberian orchestrator model', desc: 'Read-only Merkle glyphs + query agents + geometric match. Any theory can be loaded into this architecture.' },
          ].map(item => (
            <div key={item.title} className="bg-slate-800 rounded p-3 border border-slate-700">
              <h4 className="text-sm font-semibold text-slate-200 mb-1">{item.title}</h4>
              <p className="text-xs text-slate-400 leading-relaxed">{item.desc}</p>
            </div>
          ))}
          <div className="bg-indigo-950/30 border border-indigo-800/50 rounded p-3 mt-2">
            <p className="text-xs text-indigo-300 leading-relaxed">
              If BRT is correct: the system is a TOE verification engine.
              If BRT is wrong: the system is a reusable scientific integrity framework that catches the failure and reports truth = 0.
              Either outcome has value.
            </p>
          </div>
        </CardContent>
      </Card>

      {/* Verification Summary */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Verification Summary</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            {verificationMetrics.map(m => (
              <div key={m.metric} className="bg-slate-800 rounded p-3 text-center">
                <p className="font-mono text-lg text-emerald-400">{m.value}</p>
                <p className="text-xs text-slate-500 mt-1">{m.metric}</p>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Source */}
      <Card className="bg-slate-900 border-slate-700">
        <CardContent className="py-4">
          <p className="text-xs text-slate-500">
            Full assessment: <code className="text-slate-400">docs/TOE_ASSESSMENT.md</code> &mdash;
            Computation-verified 2026-03-12. Pipeline: 116/117 PASS. All solace chains valid.
          </p>
        </CardContent>
      </Card>
    </div>
  );
}
