import { useState } from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '../ui/card';
import 'katex/dist/katex.min.css';
import { BlockMath, InlineMath } from 'react-katex';
import { latexSource } from '../../data/latex-source';

const sections = [
  { num: '1', title: 'Introduction' },
  { num: '2', title: 'Mathematical Foundations', sub: [
    '2.1 Primitives',
    '2.2 Derivation of σ from Loop Quantum Gravity',
    '2.3 Derivation of ΔS(z)',
    '2.4 Derivation of ΔS_typ = 0.25 and C_e Threshold',
    '2.5 Micro-dynamics of R and C from LQG',
    '2.6 Derivation of the Effective Metric g_μν',
    '2.7 Time Compression',
  ]},
  { num: '3', title: 'Empirical Tests with Real Data', sub: [
    '3.1 Atomic Physics (Hydrogen, Helium, Lithium)',
    '3.2 Galactic Dynamics (SPARC)',
    '3.3 Cluster Mergers (Bullet, El Gordo, MACS J0416, Abell 2744)',
    '3.4 Neutron Stars (NICER)',
    '3.5 Black Holes',
    '3.6 High-z Cosmology and Reionization (JWST/CEERS/JADES)',
    '3.7 Quark-Gluon Plasma (ALICE/CMS)',
    '3.8 Baryogenesis',
    '3.9 Biological Emergence (DNA + LUCA)',
    '3.10 Replicator Chain (Energy → Matter)',
    '3.11 Planck-Scale Regularization',
  ]},
  { num: '4', title: 'Comparison to MOND' },
  { num: '5', title: 'Related Work' },
  { num: '6', title: 'Predictions' },
  { num: '7', title: 'Model Limitations' },
  { num: '8', title: 'Discussion and Future Work' },
  { num: '9', title: 'Conclusion' },
  { num: '10', title: 'Methods / Data Provenance' },
  { num: '11', title: 'Notation' },
];

const keyEquations = [
  {
    label: 'Bounded Drift',
    tex: '\\Delta S = \\tanh(\\sigma), \\quad |\\Delta S| < 1',
  },
  {
    label: 'Cosmological Drift',
    tex: '\\Delta S(z) = \\frac{\\alpha\\, z}{1 + \\beta\\, z}, \\quad \\alpha = 0.03,\\; \\beta = 0.5',
  },
  {
    label: 'LQG Effective Friedmann Equation',
    tex: 'H^2 = \\frac{8\\pi G}{3}\\rho\\left(1 - \\frac{\\rho}{\\rho_c}\\right)',
  },
  {
    label: 'Integrated Coherence',
    tex: 'C_e = \\int_0^T R \\cdot C \\cdot e^{-2\\Delta S}\\, dT',
  },
  {
    label: 'Hybrid Emergence Measure',
    tex: '\\Phi_{\\text{hybrid}} = \\Phi \\cdot \\frac{C_e}{1 + \\Delta S}',
  },
  {
    label: 'BRT Luminosity Distance',
    tex: 'd_L^{\\text{BRT}}(z) = \\frac{(1+z)}{H_0} \\int_0^z \\frac{c \\, dz\'}{E(z\') \\sqrt{1 - \\Delta S^2}}',
  },
  {
    label: 'Effective Metric',
    tex: 'g_{\\mu\\nu} = (1 - \\Delta S)\\,\\eta_{\\mu\\nu} + h_{\\mu\\nu}(R, C)',
  },
  {
    label: 'Time Compression',
    tex: 'T^c = \\frac{1}{1 - \\Delta S}',
  },
  {
    label: 'Coherence-Sector Mass',
    tex: 'm_\\kappa^2(\\Delta S) = 1 + 1.25\\,\\frac{\\Delta S}{1 - \\Delta S}',
  },
  {
    label: 'Trust Metric',
    tex: '\\text{Trust} = e^{-\\Delta S}',
  },
  {
    label: 'Resilience Threshold',
    tex: 'C_{\\text{eff}} = \\frac{C_e}{1 + \\Delta S} \\geq 0.8',
  },
  {
    label: 'Galactic Rotation Enhancement',
    tex: 'V_{\\text{BRT}} = V_{\\text{bar}} \\cdot \\left(1 + k\\, e^{-\\Delta S}\\right)',
  },
];

export default function PaperTab() {
  const [expandedSections, setExpandedSections] = useState<Set<string>>(new Set());
  const [showSource, setShowSource] = useState(false);

  const toggleSection = (num: string) => {
    setExpandedSections(prev => {
      const next = new Set(prev);
      if (next.has(num)) next.delete(num);
      else next.add(num);
      return next;
    });
  };

  return (
    <div className="space-y-8">
      {/* Title Card */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader className="pb-4">
          <CardTitle className="text-3xl text-center">
            Bounded Resonance Theory
          </CardTitle>
          <p className="text-base text-slate-400 text-center mt-1">
            A Minimal Wave-Based Framework for Physics, Cosmology, and Emergence
          </p>
          <p className="text-sm text-slate-500 text-center mt-2">
            Stu Art &middot; Independent Researcher &middot; February 2026
          </p>
        </CardHeader>
        <CardContent>
          <div className="flex flex-wrap gap-3 justify-center">
            <a
              href="https://github.com/WPOpenClaw/BRT/blob/main/Bounded%20Resonance%20Theory%20(BRT).tex"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-medium rounded-lg transition-colors"
            >
              View LaTeX on GitHub
            </a>
            <a
              href="/bounded_resonance_theory.pdf"
              download="bounded_resonance_theory.pdf"
              className="inline-flex items-center gap-2 px-4 py-2 bg-emerald-600 hover:bg-emerald-500 text-white text-sm font-medium rounded-lg transition-colors"
            >
              Download PDF
            </a>
            <button
              onClick={() => setShowSource(!showSource)}
              className="inline-flex items-center gap-2 px-4 py-2 bg-slate-700 hover:bg-slate-600 text-white text-sm font-medium rounded-lg transition-colors"
            >
              {showSource ? 'Hide' : 'Show'} LaTeX Source
            </button>
          </div>
        </CardContent>
      </Card>

      {/* Abstract */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-xl">Abstract</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-base text-slate-300 leading-7">
            Bounded Resonance Theory (BRT) proposes that the universe is fundamentally wave-based.
            All physical, cosmological, and emergent structures arise from two primitives — resonance{' '}
            <InlineMath math="R" /> (amplitude, stability, and mode structure) and cadence{' '}
            <InlineMath math="C" /> (frequency and phase regularity) — modulated by a single bounded
            drift variable <InlineMath math="\Delta S = \tanh(\sigma)" /> with the universal constraint{' '}
            <InlineMath math="|\Delta S| < 1" />.
          </p>
          <p className="text-base text-slate-300 leading-7 mt-4">
            This bound, inherited from Loop Quantum Gravity holonomy corrections, regularizes
            strong-field regimes, prevents singularities, and enables stable emergence when integrated
            coherence <InlineMath math="C_e" /> exceeds the derived resilience threshold{' '}
            <InlineMath math="\text{ResTh} \approx 0.8" />.
          </p>
          <p className="text-base text-slate-300 leading-7 mt-4">
            Using only these three primitives, BRT quantitatively reproduces real public datasets
            spanning more than forty orders of magnitude: galactic rotation curves, cluster lensing
            offsets, neutron-star mass&ndash;radius relations, high-redshift JWST galaxy properties,
            reionization timing, quark&ndash;gluon plasma flow, baryogenesis, atomic spectra, and
            biological emergence thresholds. No dark-matter particles, exotic sectors, or
            singularities are required.
          </p>
          <p className="text-base text-slate-300 leading-7 mt-4">
            BRT provides a minimal, testable framework linking quantum-gravity regularization,
            macroscopic gravity, and biological complexity. Emergence becomes an inevitable
            consequence of bounded resonance dynamics given energy and time.
          </p>
        </CardContent>
      </Card>

      {/* Key Equations */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-xl">Key Equations</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            {keyEquations.map((eq) => (
              <div key={eq.label} className="bg-slate-800/50 rounded-lg p-5 border border-slate-700/50">
                <p className="text-sm text-indigo-400 font-medium mb-3">{eq.label}</p>
                <div className="overflow-x-auto">
                  <BlockMath math={eq.tex} />
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Three Primitives */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-xl">The Three Primitives</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
            <div className="bg-blue-900/20 border border-blue-800/30 rounded-lg p-5">
              <h4 className="font-semibold text-blue-400 mb-3 text-base">
                <InlineMath math="R" /> — Resonance
              </h4>
              <p className="text-sm text-slate-300 leading-relaxed">
                Amplitude, stability, and mode structure. Emerges from LQG spin-network area/volume
                eigenvalues.
              </p>
            </div>
            <div className="bg-emerald-900/20 border border-emerald-800/30 rounded-lg p-5">
              <h4 className="font-semibold text-emerald-400 mb-3 text-base">
                <InlineMath math="C" /> — Cadence
              </h4>
              <p className="text-sm text-slate-300 leading-relaxed">
                Frequency and phase regularity. Encoded in holonomy operators along spin-network
                edges.
              </p>
            </div>
            <div className="bg-amber-900/20 border border-amber-800/30 rounded-lg p-5">
              <h4 className="font-semibold text-amber-400 mb-3 text-base">
                <InlineMath math="\Delta S" /> — Bounded Drift
              </h4>
              <p className="text-sm text-slate-300 leading-relaxed">
                <InlineMath math="\Delta S = \tanh(\sigma)" />, always{' '}
                <InlineMath math="|\Delta S| < 1" />. Derived from LQG holonomy corrections.
                Prevents all singularities.
              </p>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Testable Predictions */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-xl">Key Testable Predictions</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-slate-700">
                  <th className="text-left py-3 px-4 text-slate-400 font-medium">Prediction</th>
                  <th className="text-left py-3 px-4 text-slate-400 font-medium">Magnitude / Equation</th>
                  <th className="text-left py-3 px-4 text-slate-400 font-medium">Strategy</th>
                  <th className="text-left py-3 px-4 text-slate-400 font-medium">Falsification</th>
                </tr>
              </thead>
              <tbody>
                <tr className="border-b border-slate-800">
                  <td className="py-3 px-4 text-slate-200 font-medium">No stable Z &gt; 118</td>
                  <td className="py-3 px-4 text-slate-300 font-mono text-xs">
                    <InlineMath math="\Delta S \to 1^-" /> for Z &gt; 118
                  </td>
                  <td className="py-3 px-4 text-slate-400">Superheavy searches (LHC)</td>
                  <td className="py-3 px-4 text-slate-400">Detection of stable Z &gt; 118</td>
                </tr>
                <tr className="border-b border-slate-800">
                  <td className="py-3 px-4 text-slate-200 font-medium">Persistent CMB low-&#8467; suppression</td>
                  <td className="py-3 px-4 text-slate-300 font-mono text-xs">
                    <InlineMath math="C_\ell^{\text{BRT}} = C_\ell^{\Lambda\text{CDM}} \cdot e^{-\Delta S(\ell)}" />
                  </td>
                  <td className="py-3 px-4 text-slate-400">CMB-S4, Simons Observatory</td>
                  <td className="py-3 px-4 text-slate-400">No low-&#8467; suppression</td>
                </tr>
                <tr className="border-b border-slate-800">
                  <td className="py-3 px-4 text-slate-200 font-medium">Small GW ringdown echoes</td>
                  <td className="py-3 px-4 text-slate-300 font-mono text-xs">
                    Amplitude ~ 10&#x207B;&#xB3;, delay ~ 0.1&ndash;1 ms
                  </td>
                  <td className="py-3 px-4 text-slate-400">LISA / Einstein Telescope</td>
                  <td className="py-3 px-4 text-slate-400">No echoes in ringdowns</td>
                </tr>
                <tr className="border-b border-slate-800">
                  <td className="py-3 px-4 text-slate-200 font-medium">Coherence thresholds for emergence</td>
                  <td className="py-3 px-4 text-slate-300 font-mono text-xs">
                    <InlineMath math="C_e \geq 0.8" />
                  </td>
                  <td className="py-3 px-4 text-slate-400">Cold-atom QPTs, origin-of-life experiments</td>
                  <td className="py-3 px-4 text-slate-400">Emergence below threshold</td>
                </tr>
                <tr>
                  <td className="py-3 px-4 text-slate-200 font-medium">Non-thermal Hawking spectrum</td>
                  <td className="py-3 px-4 text-slate-300 font-mono text-xs">
                    <InlineMath math="\Delta T \approx 10^{-4}\, T_H" />
                  </td>
                  <td className="py-3 px-4 text-slate-400">Future PBH / analogue BH studies</td>
                  <td className="py-3 px-4 text-slate-400">Pure thermal spectrum</td>
                </tr>
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>

      {/* Section Outline */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-xl">Paper Outline</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-1">
            {sections.map((sec) => (
              <div key={sec.num}>
                <button
                  onClick={() => sec.sub && toggleSection(sec.num)}
                  className={`w-full text-left px-4 py-2.5 rounded text-sm font-medium transition-colors ${
                    sec.sub
                      ? 'hover:bg-slate-800 cursor-pointer text-slate-200'
                      : 'text-slate-400 cursor-default'
                  }`}
                >
                  <span className="text-indigo-400 mr-2">{sec.num}.</span>
                  {sec.title}
                  {sec.sub && (
                    <span className="text-slate-500 ml-2 text-xs">
                      {expandedSections.has(sec.num) ? '▼' : '▶'} {sec.sub.length} subsections
                    </span>
                  )}
                </button>
                {sec.sub && expandedSections.has(sec.num) && (
                  <div className="ml-8 space-y-0.5 pb-2">
                    {sec.sub.map((sub) => (
                      <div key={sub} className="text-sm text-slate-400 py-1.5 px-3">
                        {sub}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Notation Table */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-xl">Notation</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-slate-700">
                  <th className="text-left py-3 px-4 text-slate-400 font-medium w-1/3">Symbol</th>
                  <th className="text-left py-3 px-4 text-slate-400 font-medium">Meaning</th>
                </tr>
              </thead>
              <tbody>
                {[
                  { sym: 'R', meaning: 'Resonance amplitude, stability, and mode structure' },
                  { sym: 'C', meaning: 'Cadence (frequency and phase regularity)' },
                  { sym: '\\Delta S = \\tanh(\\sigma)', meaning: 'Bounded drift (|ΔS| < 1)' },
                  { sym: 'C_e', meaning: 'Integrated coherence (coherence-capacity measure)' },
                  { sym: '\\text{ResTh} \\approx 0.8', meaning: 'Resilience threshold for emergence' },
                  { sym: 'T^c = 1/(1 - \\Delta S)', meaning: 'Time compression factor' },
                  { sym: 'g_{\\mu\\nu}', meaning: 'Effective metric' },
                  { sym: '\\Phi_{\\text{hybrid}}', meaning: 'Hybrid emergence measure' },
                  { sym: '\\sigma', meaning: 'Rapidity-like parameter from LQG holonomy correction' },
                ].map((row, i) => (
                  <tr key={i} className="border-b border-slate-800">
                    <td className="py-3 px-4"><InlineMath math={row.sym} /></td>
                    <td className="py-3 px-4 text-slate-300">{row.meaning}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>

      {/* LaTeX Source (collapsible) */}
      {showSource && (
        <Card className="bg-slate-900 border-slate-800">
          <CardHeader>
            <CardTitle className="text-xl">Full LaTeX Source</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-slate-400 mb-4">
              Full source available in the repository at{' '}
              <code className="text-indigo-400">bounded_resonance_theory.tex</code>.
              Compile with: <code className="text-emerald-400">pdflatex</code> (twice) +{' '}
              <code className="text-emerald-400">bibtex</code>.
            </p>
            <div className="bg-slate-950 border border-slate-800 rounded-lg p-4 max-h-[600px] overflow-y-auto">
              <pre className="text-xs text-slate-300 whitespace-pre-wrap font-mono leading-relaxed">
                {latexSource}
              </pre>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
}
