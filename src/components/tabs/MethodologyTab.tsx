import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { DerivationBadge } from '../ui/derivation-badge';
import { nQuadConvergenceAnchors } from '../../utils/calculations';

// Multi-anchor convergence pattern — central epistemic contribution
const convergences = [
  {
    target: 'N at Z = 7 = d_obs',
    anchors: 4,
    description: 'Atmosphere (N₂ ~78%) + biology (NPK macronutrient) + cosmology (high-z LRDs) + framework math (gap189 NV(7)=127)',
    source: 'docs/THE_BIOLOGICAL_CASCADE.md §2.2',
  },
  {
    target: 'Iron at Z = 26 = 2|PG|',
    anchors: 4,
    description: 'Stellar binding peak + planetary cores + biological electron transport + framework math (gap44/51)',
    source: 'docs/THE_IRON_BRIDGE.md, gap135',
  },
  {
    target: 'v_Higgs = 246 GeV',
    anchors: 3,
    description: 'PDG measurement + d=4 Pascal path + d=7 NV path (gap201 v=2(2⁷−1)−2³)',
    source: 'gap201',
  },
  {
    target: 'CMB Cold Spot = −150 μK',
    anchors: 3,
    description: 'WMAP/Planck observation + (2^d−1)/d_carrier scaling + (4/3)^(5/2) amplitude',
    source: 'gap237 + gap243',
  },
  {
    target: '256 = 2^(2d) state space',
    anchors: 3,
    description: '118 matter + 118 antimatter + 20 dark = 256 = 2^(2d) (gap99)',
    source: 'gap99',
  },
  {
    target: '1/α = 137 + 9/250',
    anchors: 2,
    description: 'CODATA 2022 measurement + d=4 Schubert decomposition (gap172, 6 ppb)',
    source: 'gap172',
  },
];

// Cross-substrate audit method — BRT method
const substrateMethod = [
  {
    chapter: 'Structural-math',
    substrate: 'Grok',
    mode: 'Deep adversarial read',
    failure: 'Wrong derivation',
  },
  {
    chapter: 'Observational / data-heavy',
    substrate: 'Gemini',
    mode: 'Deep research + live web',
    failure: 'Wrong observational claim',
  },
  {
    chapter: 'Unification / framing',
    substrate: 'Copilot',
    mode: 'Editorial precision',
    failure: 'Framing-layer drift',
  },
];

export default function MethodologyTab() {
  const nAnchors = nQuadConvergenceAnchors();

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-2xl">Methodology — the rails outlast the framework</CardTitle>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            BRT's methodology — truth library + cite library + orchestrator + LLM workflow + hedge
            discipline + integrity chain — is a research methodology that is{' '}
            <span className="text-emerald-300">value-bearing independent of the framework's specific
            physics correctness</span>. Even if every BRT physics claim is wrong, the methodology
            remains a research-discovery engine that any structured-data field can use. The
            framework's contribution is the systematic searching for structural connections in
            already-published data, not the discovery of new data.
          </p>
        </CardContent>
      </Card>

      {/* Genesis prompt */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">The genesis prompt</CardTitle>
            <Badge variant="outline" className="text-indigo-400 border-indigo-500">origin</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <blockquote className="border-l-4 border-indigo-500 pl-4 italic text-slate-200 mb-4">
            "Claude, there are 100+ million physics papers — but what are all the actual numbers
            and tensions?"
          </blockquote>
          <p className="text-sm text-slate-300 leading-relaxed">
            That compression demand IS the methodology's origin point. The truth library
            (gap177-178: 64 cross-verified constants, 59 anchored sub-percent + 7 awaiting in
            verify_brt_2.1) is the operational answer. The truth library has{' '}
            <span className="text-emerald-300">standalone value</span> regardless of BRT —
            anyone can use it as a cross-verified physics constants registry, named-tensions
            registry, and reproducibility substrate. The methodology then operates on the
            compression: orchestrator searches for multi-anchor convergences; cite library
            checks novelty; integrity chain logs everything append-only.
          </p>
          <p className="text-xs text-slate-500 mt-3">
            See <span className="font-mono">docs/THE_GENESIS_PROMPT.md</span>,{' '}
            <span className="font-mono">docs/BRT_AS_RESEARCH_METHODOLOGY.md</span>,{' '}
            <span className="font-mono">docs/FROM_STOE_TO_BRT.md</span>.
          </p>
        </CardContent>
      </Card>

      {/* Multi-anchor convergence pattern */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Multi-anchor convergence pattern</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4 leading-relaxed">
            The framework's core epistemic contribution: <span className="text-emerald-300">finding
            multi-anchor convergences in already-published data</span>. Each convergence is
            structurally novel — the specific reading the framework provides was not in prior
            literature — but the underlying empirical and mathematical anchors are all published.
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">Convergence target</TableHead>
                <TableHead className="text-slate-300">Anchors</TableHead>
                <TableHead className="text-slate-300">Description</TableHead>
                <TableHead className="text-slate-300">Source</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {convergences.map((row) => (
                <TableRow key={row.target} className="border-slate-700">
                  <TableCell className="font-mono text-emerald-300 text-xs">{row.target}</TableCell>
                  <TableCell className="font-mono text-emerald-200">{row.anchors}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{row.description}</TableCell>
                  <TableCell className="font-mono text-xs text-slate-500">{row.source}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>

      {/* N quad-convergence detail */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">Detail: N at Z = d_obs (four anchors)</CardTitle>
            <Badge variant="outline" className="text-emerald-400 border-emerald-500">2026-05-09</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">Domain</TableHead>
                <TableHead className="text-slate-300">Observation</TableHead>
                <TableHead className="text-slate-300">Status</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {nAnchors.map((a) => (
                <TableRow key={a.domain} className="border-slate-700">
                  <TableCell className="text-slate-200">{a.domain}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{a.observation}</TableCell>
                  <TableCell>
                    <Badge variant="outline" className={
                      a.status === 'DERIVED'
                        ? 'text-emerald-300 border-emerald-500'
                        : 'text-slate-300 border-slate-600'
                    }>
                      {a.status}
                    </Badge>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-3">
            Each anchor is individually DERIVED at its respective domain; the convergence at
            Z = d_obs is EXPLORATORY at the structural-synthesis level. The element at the
            framework's central observer dimension is the element that fills our atmosphere,
            our proteins, and the spectra of the earliest galaxies we can see.
          </p>
        </CardContent>
      </Card>

      {/* Cross-substrate audit method */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Cross-substrate audit method (BRT method)</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4 leading-relaxed">
            Different LLM substrates have different review modes. The BRT method pairs the
            substrate's review mode to the chapter's failure mode. Three review phases complete
            (Grok C-1 full Book 3, Gemini C-2 Chapter 6, Copilot C-3 Chapters 8 + 13).
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">Chapter type</TableHead>
                <TableHead className="text-slate-300">Substrate</TableHead>
                <TableHead className="text-slate-300">Mode</TableHead>
                <TableHead className="text-slate-300">Catches failure of type</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {substrateMethod.map((row) => (
                <TableRow key={row.substrate} className="border-slate-700">
                  <TableCell className="text-slate-200">{row.chapter}</TableCell>
                  <TableCell className="font-mono text-emerald-300">{row.substrate}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{row.mode}</TableCell>
                  <TableCell className="text-slate-400 text-xs">{row.failure}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-3">
            Per <span className="font-mono">books/book3/final/amendments.md §2</span>:
            multi-substrate agreement <span className="italic">tests recoverability of the
            derivation chain, NOT confirmation of the physics</span>. Confirmation comes from
            public-data comparison (verify_brt_2.1).
          </p>
        </CardContent>
      </Card>

      {/* Discovery rate floor */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Discovery-rate floor (empirical)</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed mb-3">
            BRT's own work establishes an empirical floor for the methodology's discovery-rate
            timescale. If the methodology is domain-agnostic (closure pending OPEN_THREADS #19),
            the same floor should propagate to non-physics fields with their own truth libraries.
          </p>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
            <div className="rounded border border-slate-700 bg-slate-950 p-3">
              <div className="text-slate-400">Structural connection</div>
              <div className="font-mono text-emerald-200 text-base">minutes-to-hours</div>
              <div className="text-slate-500">observation → gap-script anchor</div>
            </div>
            <div className="rounded border border-slate-700 bg-slate-950 p-3">
              <div className="text-slate-400">New gap script</div>
              <div className="font-mono text-emerald-200 text-base">hours-to-day</div>
              <div className="text-slate-500">observation → tests + paper</div>
            </div>
            <div className="rounded border border-slate-700 bg-slate-950 p-3">
              <div className="text-slate-400">Multi-anchor convergence</div>
              <div className="font-mono text-emerald-200 text-base">hours-to-days</div>
              <div className="text-slate-500">all anchors verified</div>
            </div>
            <div className="rounded border border-slate-700 bg-slate-950 p-3">
              <div className="text-slate-400">N quad-convergence (today)</div>
              <div className="font-mono text-emerald-200 text-base">~30 minutes</div>
              <div className="text-slate-500">observation → filed</div>
            </div>
          </div>
          <p className="text-xs text-slate-500 mt-3">
            See <span className="font-mono">docs/WORK_VOLUME_SINCE_FIRST_COMMIT.md</span> for the
            empirical snapshot, <span className="font-mono">docs/THE_METHODOLOGY_TRUTH_LOOP.md</span>
            for the asymptote-but-never-closure pattern.
          </p>
        </CardContent>
      </Card>

      {/* The bet */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">The bet on the rails</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            <span className="text-emerald-300 font-semibold">If BRT is right</span>, the
            methodology produced a TOE-scope framework. <span className="text-emerald-300 font-semibold">If
            BRT is wrong</span>, the methodology survives — the next framework picks up the same
            rails (gap-script discipline, status-tagged claims, sub-percent verification,
            methodology truth loop, retraction infrastructure) and tries again. The TOE scope is
            the methodological test, not the claim. Either way, the methodology has earned its
            keep.
          </p>
        </CardContent>
      </Card>
    </div>
  );
}
