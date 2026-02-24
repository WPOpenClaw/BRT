import { useState } from 'react';
import { Card, CardHeader, CardTitle, CardContent } from '../ui/card';
import 'katex/dist/katex.min.css';
import { BlockMath, InlineMath } from 'react-katex';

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
    tex: '\\Delta S(z) = \\frac{\\alpha\\, z}{1 + \\beta\\, z}, \\quad \\alpha \\approx 1,\\; \\beta \\approx 1',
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
    tex: 'd_L^{\\text{BRT}} = \\frac{d_L^{\\Lambda\\text{CDM}}}{1 - \\Delta S}',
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
    <div className="space-y-6">
      {/* Title Card */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-2xl text-center">
            Bounded Resonance Theory
          </CardTitle>
          <p className="text-sm text-slate-400 text-center">
            A Minimal Wave-Based Framework for Physics, Cosmology, and Emergence
          </p>
          <p className="text-xs text-slate-500 text-center mt-2">
            Stu Art &middot; Independent Researcher &middot; February 2026
          </p>
        </CardHeader>
        <CardContent>
          <div className="flex gap-3 justify-center">
            <a
              href="https://github.com/WPOpenClaw/BRT/blob/main/Bounded%20Resonance%20Theory%20(BRT).tex"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white text-sm font-medium rounded-lg transition-colors"
            >
              View LaTeX on GitHub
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
          <CardTitle className="text-lg">Abstract</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            Bounded Resonance Theory (BRT) proposes that the universe is fundamentally wave-based.
            All physical, cosmological, and emergent structures arise from two primitives — resonance{' '}
            <InlineMath math="R" /> (amplitude, stability, and mode structure) and cadence{' '}
            <InlineMath math="C" /> (frequency and phase regularity) — modulated by a single bounded
            drift variable <InlineMath math="\Delta S = \tanh(\sigma)" /> with the universal constraint{' '}
            <InlineMath math="|\Delta S| < 1" />.
          </p>
          <p className="text-sm text-slate-300 leading-relaxed mt-3">
            This bound, inherited from Loop Quantum Gravity holonomy corrections, regularizes
            strong-field regimes, prevents singularities, and enables stable emergence when integrated
            coherence <InlineMath math="C_e" /> exceeds the derived resilience threshold{' '}
            <InlineMath math="\text{ResTh} \approx 0.8" />.
          </p>
          <p className="text-sm text-slate-300 leading-relaxed mt-3">
            Using only these three primitives, BRT quantitatively reproduces real public datasets
            spanning more than forty orders of magnitude: galactic rotation curves, cluster lensing
            offsets, neutron-star mass-radius relations, high-redshift JWST galaxy properties,
            reionization timing, quark-gluon plasma flow, baryogenesis, atomic spectra, and
            biological emergence thresholds. No dark-matter particles, exotic sectors, or
            singularities are required.
          </p>
        </CardContent>
      </Card>

      {/* Key Equations */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-lg">Key Equations</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {keyEquations.map((eq) => (
              <div key={eq.label} className="bg-slate-800/50 rounded-lg p-4 border border-slate-700/50">
                <p className="text-xs text-indigo-400 font-medium mb-2">{eq.label}</p>
                <div className="text-sm overflow-x-auto">
                  <BlockMath math={eq.tex} />
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Section Outline */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-lg">Paper Outline</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-1">
            {sections.map((sec) => (
              <div key={sec.num}>
                <button
                  onClick={() => sec.sub && toggleSection(sec.num)}
                  className={`w-full text-left px-3 py-2 rounded text-sm font-medium transition-colors ${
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
                  <div className="ml-8 space-y-0.5 pb-1">
                    {sec.sub.map((sub) => (
                      <div key={sub} className="text-xs text-slate-400 py-1 px-2">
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

      {/* Three Primitives */}
      <Card className="bg-slate-900 border-slate-800">
        <CardHeader>
          <CardTitle className="text-lg">The Three Primitives</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="bg-blue-900/20 border border-blue-800/30 rounded-lg p-4">
              <h4 className="font-semibold text-blue-400 mb-2">
                <InlineMath math="R" /> — Resonance
              </h4>
              <p className="text-xs text-slate-300">
                Amplitude, stability, and mode structure. Emerges from LQG spin-network area/volume
                eigenvalues.
              </p>
            </div>
            <div className="bg-emerald-900/20 border border-emerald-800/30 rounded-lg p-4">
              <h4 className="font-semibold text-emerald-400 mb-2">
                <InlineMath math="C" /> — Cadence
              </h4>
              <p className="text-xs text-slate-300">
                Frequency and phase regularity. Encoded in holonomy operators along spin-network
                edges.
              </p>
            </div>
            <div className="bg-amber-900/20 border border-amber-800/30 rounded-lg p-4">
              <h4 className="font-semibold text-amber-400 mb-2">
                <InlineMath math="\Delta S" /> — Bounded Drift
              </h4>
              <p className="text-xs text-slate-300">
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
          <CardTitle className="text-lg">Key Testable Predictions</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full text-xs">
              <thead>
                <tr className="border-b border-slate-700">
                  <th className="text-left py-2 px-3 text-slate-400 font-medium">Prediction</th>
                  <th className="text-left py-2 px-3 text-slate-400 font-medium">Strategy</th>
                  <th className="text-left py-2 px-3 text-slate-400 font-medium">Falsification</th>
                </tr>
              </thead>
              <tbody>
                <tr className="border-b border-slate-800">
                  <td className="py-2 px-3 text-slate-300">No stable Z &gt; 118</td>
                  <td className="py-2 px-3 text-slate-400">Superheavy searches (LHC)</td>
                  <td className="py-2 px-3 text-slate-400">Detection of stable Z &gt; 118</td>
                </tr>
                <tr className="border-b border-slate-800">
                  <td className="py-2 px-3 text-slate-300">Persistent CMB low-ℓ suppression</td>
                  <td className="py-2 px-3 text-slate-400">CMB-S4, Simons Observatory</td>
                  <td className="py-2 px-3 text-slate-400">No low-ℓ suppression</td>
                </tr>
                <tr className="border-b border-slate-800">
                  <td className="py-2 px-3 text-slate-300">Small GW ringdown echoes</td>
                  <td className="py-2 px-3 text-slate-400">LISA / Einstein Telescope</td>
                  <td className="py-2 px-3 text-slate-400">No echoes in ringdowns</td>
                </tr>
                <tr className="border-b border-slate-800">
                  <td className="py-2 px-3 text-slate-300">Coherence thresholds for emergence</td>
                  <td className="py-2 px-3 text-slate-400">Cold-atom QPTs, origin-of-life experiments</td>
                  <td className="py-2 px-3 text-slate-400">Emergence below threshold</td>
                </tr>
                <tr>
                  <td className="py-2 px-3 text-slate-300">Non-thermal Hawking spectrum</td>
                  <td className="py-2 px-3 text-slate-400">Future PBH / analogue BH studies</td>
                  <td className="py-2 px-3 text-slate-400">Pure thermal spectrum</td>
                </tr>
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>

      {/* LaTeX Source (collapsible) */}
      {showSource && (
        <Card className="bg-slate-900 border-slate-800">
          <CardHeader>
            <CardTitle className="text-lg">LaTeX Source</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-xs text-slate-400 mb-3">
              Full source available in the repository at{' '}
              <code className="text-indigo-400">Bounded Resonance Theory (BRT).tex</code>.
              Compile with: <code className="text-emerald-400">pdflatex</code> (twice) +{' '}
              <code className="text-emerald-400">bibtex</code>.
            </p>
            <div className="bg-slate-950 border border-slate-800 rounded-lg p-4 max-h-96 overflow-y-auto">
              <pre className="text-xs text-slate-300 whitespace-pre-wrap font-mono leading-relaxed">
{`\\documentclass[12pt,a4paper]{article}
\\usepackage{amsmath,amssymb,amsfonts}
\\usepackage{graphicx,booktabs,longtable}
\\usepackage{caption,subcaption,hyperref}
\\usepackage{geometry,tikz,pgfplots}
\\usetikzlibrary{arrows.meta,positioning,calc}
\\geometry{margin=1in}

\\title{\\textbf{Bounded Resonance Theory}\\\\
\\large A Minimal Wave-Based Framework for Physics,
       Cosmology, and Emergence}
\\author{Stu Art}
\\date{February 2026}

% Core equation:
% ΔS(z) = αz / (1 + βz),  α ≈ 1, β ≈ 1
% d_L^BRT = d_L^ΛCDM / (1 - ΔS)
% Φ_hybrid = Φ · C_e / (1 + ΔS)
% C_e = ∫ R·C·exp(-2ΔS) dT

% Compile: pdflatex twice + bibtex`}
              </pre>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
}
