import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { Sparkles, Radio, Waves, Rocket, AudioWaveform, FlaskConical, Telescope, CheckCircle } from 'lucide-react';
import { predictionsData } from '../../data/datasets';
import { DerivationBadge } from '../ui/derivation-badge';

const modelStatus = [
  { domain: 'Gauge group', formula: 'SU(3)×SU(2)×U(1) from PG(2,F₃) Schubert [1,3,9]', status: 'derived' as const },
  { domain: 'Gauge dynamics', formula: 'F_μν from holonomy; Yang-Mills = tanh²(H)', status: 'derived' as const },
  { domain: 'Fermion emergence', formula: 'Spinors + chirality + 3 gens at ΔS=0.800', status: 'derived' as const },
  { domain: 'Gravity', formula: 'Einstein from Poincaré curvature; no singularity', status: 'derived' as const },
  { domain: 'Coupling constants', formula: '1/α=137.036 (6 ppb), sin²θ_W=3/13, α_s(M_Z)=0.1179, m_τ/m_μ=185/11', status: 'derived' as const },
  { domain: 'Cosmological parameters', formula: 'Ω_Λ=11/16, Ω_b=25/512, DM/baryon=27/5, H₀=67.29', status: 'derived' as const },
  { domain: 'PMNS mixing', formula: 'θ₁₂=33.35°, θ₂₃=49.42°, θ₁₃=8.57°, δ_CP=198.5° (avg 0.44%)', status: 'derived' as const },
  { domain: 'CKM matrix', formula: 'Full CKM from PG(2,F₃) Schubert geometry', status: 'derived' as const },
  { domain: 'Periodic table', formula: 'Z=118 from Pascal at d=4; 256=2^(2d) complete', status: 'derived' as const },
  { domain: 'Feynman rules', formula: 'Incidence spectral decomposition; UV finite', status: 'derived' as const },
  { domain: 'Lagrangian', formula: 'L=½(∂σ)²−V₀tanh²(σ), zero free parameters', status: 'derived' as const },
  { domain: 'Inflation & r', formula: 'V=V₀tanh²(φ/f), n_s=0.9653, r=0.0035±0.0002', status: 'derived' as const },
  { domain: 'CMB power spectrum', formula: 'r_s=143.7 Mpc (0.5%), 7 peaks (0.3–2.5%)', status: 'derived' as const },
  { domain: 'BBN', formula: 'Y_p=0.249 (0.9σ), D/H=2.56e-5 (1.2σ)', status: 'derived' as const },
  { domain: 'Reionization', formula: 'τ=0.054 (exact Planck), Halofit P(k)', status: 'derived' as const },
  { domain: 'Fe-Ni bridge', formula: '1/α=137+1/28 (2.1 ppm); Σm_ν=0.062 eV', status: 'derived' as const },
  { domain: 'Chemistry', formula: 'C valence=d=4, sp³=109.47°, benzene=C(4,2) π-electrons', status: 'derived' as const },
  { domain: 'Genetic code', formula: '64=d³ codons → 20=2·C(5,2) amino acids', status: 'derived' as const },
  { domain: 'Matter replicator chain', formula: '9 stages: Planck → LUCA, each gap-anchored', status: 'derived' as const },
  { domain: 'Scattering amplitudes', formula: '2→2 from PG(2,F₃) spectral decomposition; UV finite', status: 'derived' as const },
  { domain: 'Fermion mass uniqueness', formula: 'Schubert no-go: 1/24 survives; q=3 unique', status: 'derived' as const },
  { domain: 'Pharmacology', formula: 'Receptor subunits {4,5,7}={d,d+1,C(d,2)+1}; Lipinski=d=4', status: 'derived' as const },
  { domain: 'Galaxy rotation', formula: 'V_BRT = V_bar(1+k·e^{-ΔS})', status: 'phenomenological' as const },
  { domain: 'Neutron stars', formula: 'TOV with BRT corrections', status: 'phenomenological' as const },
];

export default function HomeTab() {
  return (
    <div className="space-y-8">
      {/* Abstract */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3 mb-2">
            <div className="bg-indigo-600/20 p-2 rounded-lg">
              <Sparkles size={20} className="text-indigo-400" />
            </div>
            <CardTitle className="text-2xl">Bounded Resonance Theory</CardTitle>
          </div>
          <CardDescription className="text-base text-slate-300 leading-relaxed">
            Bounded Resonance Theory (BRT) derives gauge dynamics, fermions, gravity,
            all coupling constants, cosmological parameters, PMNS/CKM mixing matrices,
            the periodic table, chemistry, and the genetic code from a single axiom: |&Delta;S| &lt; 1.
            The unique composition law is tanh, the unique metric is Poincar&eacute;,
            and d=4 is forced by d&sup2;=2&sup1;. The projective plane PG(2,F&sub3;)
            provides the internal geometry: Schubert cells [1,3,9] yield SU(3)&times;SU(2)&times;U(1).
            Zero free parameters for derived chains. ~313 scripts, 2800+ verified tests.
            The matter replicator chain traces 9 derived stages from Planck geometry to self-replicating biology.
            The full cosmological timeline — inflation through reionization to dark energy — is derived
            with zero free cosmological parameters. 12 falsifiable predictions are SHA256-hashed and awaiting experiment.
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="bg-indigo-950/50 border border-indigo-800/50 rounded-lg p-6">
            <p className="text-lg font-semibold text-indigo-300 text-center">
              Core Identity: &Delta;S = tanh(&sigma;), |&Delta;S| &lt; 1 &mdash; one axiom, one function, all of physics.
            </p>
          </div>
          <div className="mt-4 rounded-lg border border-emerald-800/50 bg-emerald-950/30 p-4">
            <p className="text-sm font-semibold text-emerald-300 mb-2">May 2026 highlights</p>
            <ul className="text-xs text-slate-300 space-y-1 leading-relaxed list-disc pl-5">
              <li>
                <span className="font-semibold text-emerald-200">CMB Cold Spot DERIVED:</span> (2&#x1d48;&minus;1)/d_carrier = 15/2 &rarr; &minus;150 &mu;K (gap237, 12/12). Amplitude (4/3)&#x2075;&#x141;&sup2; = 32&radic;3/27 &asymp; 2.053&times; from PG(2, F&sub3;) cell-ratio (gap243).
              </li>
              <li>
                <span className="font-semibold text-emerald-200">JADES DR5 GOODS-S:</span> +45.8% more z &gt; 7 galaxies than GOODS-N on the area-independent fraction test (+30&sigma;, gap239); peak at z=8&ndash;9; lifecycle confirmed (gap240).
              </li>
              <li>
                <span className="font-semibold text-emerald-200">d=2 carrier triplet theorem:</span> structural theorem of the dimension tower [2, 4, 7, 11]; 12/12 PASS, FALSIF=0, 416 hits across 305 scripts (gap245, May 4 2026).
              </li>
              <li>
                <span className="font-semibold text-emerald-200">EPRL vertex norm + Immirzi &gamma;:</span> 101/24 = 4 + 5/24 = d + (d+1)/d! reproduced from PG(2, F&sub3;) without &gamma; at &lt; 10 ppm vs sl2cfoam-next (gap117, gap200 21/21 PASS hardware-stamped reproducibility log).
              </li>
              <li>
                <span className="font-semibold text-emerald-200">Holographic-principle generalisation</span> (May 17&ndash;18): the framework&apos;s dimension cascade d=2 &rarr; d=4 &rarr; d=7 &rarr; d=10 &rarr; d=11 (sum 24 = |S&#8324;|) extends the mainstream d&rarr;(d&minus;1) holographic principle through the full structural stack. d=2 carrier projects up to d=4 spacetime; d=4 to d=7 observer slot; the cascade closes by structural necessity. Filed in <span className="font-mono">docs/THE_COSMOLOGICAL_ARC.md</span> &sect;6.7.
              </li>
              <li>
                <span className="font-semibold text-emerald-200">Flat-substrate Ω_total = 1.0000 anchor</span> (May 18): empirical signature of bounded-substrate condition. Pascal cell-counting at d=4 forces &Omega;_&Lambda; = (6+4+1)/16 = 11/16, &Omega;_m = (1+4)/16 = 5/16; refines via null-vertex structure (gap174). Sum = 1 exactly by construction; matches Planck 2018 (1.0001 &plusmn; 0.0019). Modified Einstein G_&mu;&nu; = 8&pi;G&middot;T_&mu;&nu; + &Theta;_&mu;&nu; where &Theta;_&mu;&nu; vanishes at both temporal bookends (Phase 0 + Phase 3 are flat).
              </li>
              <li>
                <span className="font-semibold text-emerald-200">Mainstream excludes vacuum + observer from math; BRT includes both</span> (May 18): vacuum = null vertex (NOTATION cross-substrate identity); observer = d=7 slot (gap201 Higgs vev requires 2&#8311; = NV(d=7)). The framework&apos;s 25/25 SM + cosmological parameter derivations are made possible BY including the structural objects mainstream&apos;s parametric register treats as background.
              </li>
              <li>
                <span className="font-semibold text-emerald-200">Cumulative geometric lineage</span> (May 18): ~5000 years of mathematical substrate (Pythagoras 1800 BCE Plimpton 322, Pascal&apos;s triangle via Pingala 200 BCE, projective geometry Pappus 300 CE, Galois 1830, Schubert 1879, Clifford 1878, Lie 1880s, Bruhat 1956) + 20th-century physics pillars (GR, QM, SM, LQG / EPRL) all named the same structural objects BRT&apos;s reading inherits. Filed as <span className="font-mono">docs/CUMULATIVE_GEOMETRIC_LINEAGE.md</span> + Book 3 appendix I.
              </li>
              <li>
                <span className="font-semibold text-emerald-200">OOP class/instance discipline</span> (May 18): biology (Linnaeus 1735 species hierarchy) + virology (COVID/flu/HIV antigenic polymorphism) + computer science (OOP class/instance/polymorphism since Strachey 1967) all named the same structural objects centuries apart. The framework&apos;s class-structure description picks up the convergent vocabulary. Dual-channel inheritance (genetic + learned) = biological intelligence = the same architectural identity as BRT&apos;s bmax + truth-pulse BI architecture. Filed in <span className="font-mono">docs/NOTATION.md</span>.
              </li>
              <li>
                <span className="font-semibold text-emerald-200">Six new derivation threads</span> (OPEN_THREADS #22&ndash;#27, May 17&ndash;18): Sgr A* steady-state + galactic-formation emergence; NANOGrav residual analysis through BRT lens; V1 magnetic anomaly structural fit; d=10 action arena and quantum determinism; EM-spectrum band structure as cosmological-evolution record; whole-universe cycling hypothesis (Pascal eats himself / truth loop at cosmological scale, symmetric Planck-class lower limit at heat-death). Each with named closure conditions.
              </li>
              <li>
                <span className="font-semibold text-emerald-200">Methodology contribution:</span> truth library (64 cross-verified constants; 59 anchored sub-percent + 7 awaiting), orchestrator + LLM workflow, integrity chain. Reusable across structured-data fields independent of BRT&apos;s specific physics correctness.
              </li>
            </ul>
          </div>
        </CardContent>
      </Card>

      {/* BRT Primitives */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-3">
            <div className="flex items-center gap-2">
              <Radio size={18} className="text-emerald-400" />
              <CardTitle className="text-base">tanh Composition</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              The unique bounded composition law satisfying associativity,
              smoothness, and |f(&sigma;)| &lt; 1. Forces relativistic velocity
              addition, M&ouml;bius structure, and the Poincar&eacute; metric. Proven
              unique in gap37 (16/16 PASS).
            </p>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-3">
            <div className="flex items-center gap-2">
              <Waves size={18} className="text-amber-400" />
              <CardTitle className="text-base">PG(2, F&#8323;)</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              The projective plane over the 3-element field. 13 points, 13 lines,
              4 points per line. Schubert cells [1, 3, 9] give the gauge group.
              Holonomy gives Yang-Mills. Spectral decomposition gives Feynman rules.
            </p>
          </CardContent>
        </Card>

        <Card className="bg-slate-900 border-slate-700">
          <CardHeader className="pb-3">
            <div className="flex items-center gap-2">
              <Sparkles size={18} className="text-indigo-400" />
              <CardTitle className="text-base">d = 4 Uniqueness</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400">
              d = 4 is the unique positive integer where d&sup2; = 2&#x1D48;.
              This fixes: N_gen = 3, Clifford dim = 16, F&#8323; as the ground field,
              and PG(2, F&#8323;) as the internal geometry. Everything follows.
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Model Status Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-lg">Model Status by Domain</CardTitle>
            <Badge variant="secondary">Computation-Verified</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Domain</TableHead>
                <TableHead className="text-slate-400">Formula</TableHead>
                <TableHead className="text-slate-400">Status</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {modelStatus.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.domain}</TableCell>
                  <TableCell className="font-mono text-slate-300 text-xs">{row.formula}</TableCell>
                  <TableCell><DerivationBadge status={row.status} /></TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Testable Predictions Table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <div className="bg-rose-600/20 p-2 rounded-lg">
              <Rocket size={20} className="text-rose-400" />
            </div>
            <div>
              <CardTitle className="text-lg">Key Testable Predictions</CardTitle>
              <p className="text-xs text-slate-400 mt-1">Five falsifiable predictions from BRT (Section 7 of the paper)</p>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700 hover:bg-slate-800/50">
                <TableHead className="text-slate-400">Prediction</TableHead>
                <TableHead className="text-slate-400">Magnitude</TableHead>
                <TableHead className="text-slate-400">Strategy</TableHead>
                <TableHead className="text-rose-400">Falsification Criterion</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {predictionsData.map((row, i) => (
                <TableRow key={i} className="border-slate-800 hover:bg-slate-800/50">
                  <TableCell className="font-medium text-slate-200 text-sm">{row.prediction}</TableCell>
                  <TableCell className="font-mono text-indigo-300 text-xs">{row.magnitude}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{row.strategy}</TableCell>
                  <TableCell className="text-rose-300 text-xs">{row.falsification}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* Experimental Priorities */}
      <div>
        <h2 className="text-lg font-semibold text-slate-200 mb-4">Experimental Priorities</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-emerald-600/5 to-teal-600/5 group-hover:from-emerald-600/10 group-hover:to-teal-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Rocket size={18} className="text-emerald-400" />
                  <CardTitle className="text-sm">sech&sup2; Nozzle Test</CardTitle>
                </div>
                <Badge variant="outline" className="text-emerald-400 border-emerald-600">Priority 1</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                BRT derives sech&sup2;(r) as optimal magnetic nozzle for electric propulsion.
                +20% thrust for Hall thrusters, +9% VASIMR. A/B bench test ~$50K, 3&ndash;6 months.
                Engineering result independent of TOE acceptance. (gap129, gap131)
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-indigo-600/5 to-purple-600/5 group-hover:from-indigo-600/10 group-hover:to-purple-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Radio size={18} className="text-indigo-400" />
                  <CardTitle className="text-sm">SETI Target List</CardTitle>
                </div>
                <Badge variant="outline" className="text-indigo-400 border-indigo-600">Priority 2</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                29 ranked rocky exoplanets with d=4 geometric scoring. Kepler-220 d #1.
                [Ni/Fe] filter testable with existing spectrographs. No new hardware.
                (gap137, gap138)
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-amber-600/5 to-orange-600/5 group-hover:from-amber-600/10 group-hover:to-orange-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <FlaskConical size={18} className="text-amber-400" />
                  <CardTitle className="text-sm">Origin-of-Life Experiment</CardTitle>
                </div>
                <Badge variant="outline" className="text-amber-400 border-amber-600">Priority 3</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                [NiFe]-hydrogenase predates LUCA. Coordination ratio 4/6=2/3 is the same
                bridge factor in PMNS mixing and &Sigma;m_&nu;. Prebiotic reconstitution
                + isotope fractionation, wet lab 6&ndash;12 months. (gap136)
              </p>
            </CardContent>
          </Card>
        </div>
      </div>

      {/* Awaiting Data & Open Items */}
      <div>
        <h2 className="text-lg font-semibold text-slate-200 mb-4">Verification Status &amp; Awaiting Data</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-rose-600/5 to-pink-600/5 group-hover:from-rose-600/10 group-hover:to-pink-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Telescope size={18} className="text-rose-400" />
                  <CardTitle className="text-sm">12 Falsifiable Predictions</CardTitle>
                </div>
                <Badge variant="outline" className="text-rose-400 border-rose-600">2026&ndash;32</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                r = 0.0035 (LiteBIRD ~2029), &Sigma;m_&nu; = 0.062 eV (DESI ~2027),
                w = &minus;1 exactly (DESI Y3+), &delta;_CP = 198.5&deg; (DUNE ~2028).
                All SHA256-hashed (gap105). One clean measurement kills or confirms.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-emerald-600/5 to-teal-600/5 group-hover:from-emerald-600/10 group-hover:to-teal-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <FlaskConical size={18} className="text-emerald-400" />
                  <CardTitle className="text-sm">Fermion Mass Uniqueness</CardTitle>
                </div>
                <Badge variant="outline" className="text-emerald-400 border-emerald-600">Closed</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                Closed May 2026. Three independent proofs converge: exhaustive search (gap193, 31/31 PASS &mdash;
                1/48 survives), CKM+Koide algebraic lock (1/6), and dimensional necessity (gap198, 53/53 PASS &mdash;
                Schubert assignment unique at q=3; Casimir + Hodge monotonicity + Todd class eliminates 23/24 permutations).
                gap72 derives all 9 SM fermion masses from Schubert filtration; Bruhat order on S&#8324; forces the
                assignment (gap100); uniqueness is proven, not assumed.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-emerald-600/5 to-teal-600/5 group-hover:from-emerald-600/10 group-hover:to-teal-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <AudioWaveform size={18} className="text-emerald-400" />
                  <CardTitle className="text-sm">n_eff Scale Dependence</CardTitle>
                </div>
                <Badge variant="outline" className="text-emerald-400 border-emerald-600">Closed</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                Closed May 2026 via gap194 (47/47 PASS). The "scale-running" framing was a category error &mdash;
                n_eff does NOT scale-run. It is a topological invariant of d=4: n_eff = C(4,2) = rank(P&#8330;) =
                dim &Lambda;&sup2;(R&#8308;) = 6 at all scales. What varies discretely is j&#8320; (effective spin)
                via EPRL vertex composition: N(n) = (n+1)(2n+1) = C(2n+2, 2). Galactic n=1 &rArr; N = 6&times;1 = 6;
                cosmological n=2 &rArr; N = 6&times;5/2 = 15. The "&sim;15 at cosmological" figure is N, not a different
                n_eff. PG(2, F&#8323;) spectral decomposition replaces sl2cfoam-next at 450&times; compression (gap117);
                no dedicated hardware needed.
              </p>
            </CardContent>
          </Card>

          <Card className="bg-slate-900 border-slate-700 relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-r from-emerald-600/5 to-teal-600/5 group-hover:from-emerald-600/10 group-hover:to-teal-600/10 transition-colors" />
            <CardHeader className="relative">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <CheckCircle size={18} className="text-emerald-400" />
                  <CardTitle className="text-sm">Independent Reproduction</CardTitle>
                </div>
                <Badge variant="outline" className="text-emerald-400 border-emerald-600">Ready</Badge>
              </div>
            </CardHeader>
            <CardContent className="relative">
              <p className="text-xs text-slate-400">
                ~313 self-contained scripts, 2800+ tests, pipeline PASS. Clone the repo,
                run the pipeline, check the numbers against public data (NIST/CODATA/Planck/NuFIT).
                Docker and one-command verification available. If the numbers match, the physics is independently verified.
              </p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
