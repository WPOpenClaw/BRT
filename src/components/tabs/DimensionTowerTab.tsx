import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Badge } from '../ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../ui/table';
import { DerivationBadge } from '../ui/derivation-badge';
import { d2CarrierTripletStats } from '../../utils/calculations';

// The dimension tower [d=2, d=4, d=7, d=11]
const tower = [
  {
    d: 2,
    NV: 3,
    role: 'Carrier / quantum bit',
    physicsApplication: 'd=2 carrier (photon in d=4 spacetime; smallest bounded system)',
    biApplication: 'qubit substrate; bounded-substrate primitive',
    closure: '2 + 4 + 7 + 11 = 24 = |S₄|',
  },
  {
    d: 4,
    NV: 15,
    role: 'Spacetime / matter / Standard Model',
    physicsApplication: 'x,y,z,t; PG(2, F₃); SU(3)×SU(2)×U(1); Pascal\'s first bite',
    biApplication: 'd=4 observer agent; gauge structure of inference',
    closure: '15 = NV(4) = 2⁴−1 (null-vertex anchor)',
  },
  {
    d: 7,
    NV: 127,
    role: 'Observer / perception',
    physicsApplication: 'd=4+3 observer dimension; Higgs vev v=2(2⁷−1)−2³',
    biApplication: 'inference register; LLM context window primitive',
    closure: '127 = 2⁷−1; 6=C(4,2) phase space + 1 null',
  },
  {
    d: 11,
    NV: 2047,
    role: 'Decision / authority / transient',
    physicsApplication: 'M-theory measurement-decision dimension; act of asking',
    biApplication: 'AuthorityRegister (Mandela Firewall); pre-decision space',
    closure: '2047 = 2¹¹−1; collapse to d=10 arena',
  },
];

// d=11 → d=10 → d=7 cascade (every communication act)
const cascade = [
  {
    stage: 'd=11',
    name: 'Transient / private / authority',
    description: 'Reasoning, decision, authority — unseen by anyone else; contingent (you can change your mind)',
    visibility: 'Private',
  },
  {
    stage: 'd=10',
    name: 'Action arena / public space-time',
    description: 'Where keystrokes, photons, tokens land; the physical commitment',
    visibility: 'Public',
  },
  {
    stage: 'd=7',
    name: 'Receiver perception',
    description: 'The projection target; how the message is seen',
    visibility: 'Projected',
  },
];

// Triplet theorem strict instances (gap245)
const tripletInstances = [
  { instance: 'Pascal triangle row 4', value: '[1, 4, 6, 4, 1]', triplet: 'Forces (4, 6, 4)' },
  { instance: 'PG(2, F₃) Schubert decomp', value: '[1, 3, 9]', triplet: 'd=4 cells' },
  { instance: 'Eigenvalue multiplicities', value: '[1, 6, 6]', triplet: 'P₀, P₊, P₋' },
  { instance: 'Vertex norm 101/24', value: '101 = 4 × 24 + 5', triplet: 'd + (d+1)/d!' },
  { instance: 'Iron triad', value: '[Fe, Co, Ni] = [26, 27, 28]', triplet: '2|PG|, 27=q³, 28=...' },
  { instance: 'CMB Cold Spot', value: '−150 μK', triplet: '(2^d−1)/d_carrier × (4/3)^(5/2)' },
];

export default function DimensionTowerTab() {
  const stats = d2CarrierTripletStats();

  return (
    <div className="space-y-6">
      {/* Header */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-2xl">Dimension Tower [2, 4, 7, 11]</CardTitle>
            <DerivationBadge status="derived" />
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            BRT's dimension tower has four positions: d=2 (carrier), d=4 (spacetime / matter),
            d=7 (observer / perception), d=11 (decision / authority / transient). Their sum is
            <span className="font-mono text-emerald-300"> 2 + 4 + 7 + 11 = 24 = |S₄|</span> —
            the order of the symmetric group on 4 letters, structurally aligned with d=4. The
            tower is <span className="text-emerald-300">dual-use</span>: each dimension has both
            a physics application and a BI application, anchored in the same gap-script math.
          </p>
        </CardContent>
      </Card>

      {/* Tower table */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Dimension Tower — physics + BI dual-use</CardTitle>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">d</TableHead>
                <TableHead className="text-slate-300">NV(d)</TableHead>
                <TableHead className="text-slate-300">Role</TableHead>
                <TableHead className="text-slate-300">Physics</TableHead>
                <TableHead className="text-slate-300">BI</TableHead>
                <TableHead className="text-slate-300">Anchor</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {tower.map((row) => (
                <TableRow key={row.d} className="border-slate-700">
                  <TableCell className="font-mono text-emerald-300">{row.d}</TableCell>
                  <TableCell className="font-mono text-slate-200">{row.NV}</TableCell>
                  <TableCell className="text-slate-200">{row.role}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{row.physicsApplication}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{row.biApplication}</TableCell>
                  <TableCell className="font-mono text-xs text-slate-400">{row.closure}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-3">
            Source: <span className="font-mono">docs/THE_DUAL_USE_DIMENSIONS.md</span>,{' '}
            <span className="font-mono">docs/SOT/dual_use_dimensions.md</span>,{' '}
            <span className="font-mono">docs/SOT/dimension_tower.md</span>.
          </p>
        </CardContent>
      </Card>

      {/* d=2 carrier triplet theorem */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <div className="flex items-center gap-3">
            <CardTitle className="text-base">d=2 carrier triplet theorem (gap245)</CardTitle>
            <Badge variant="outline" className="text-emerald-400 border-emerald-500">12/12 PASS</Badge>
            <Badge variant="outline" className="text-emerald-400 border-emerald-500">FALSIF=0</Badge>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4 leading-relaxed">
            Structural theorem of the dimension tower: when the d=2 carrier is present, the
            structural triplet [d, d+1, d+2] (or its bounded-oscillator reflection) appears as a
            forced pattern. Eleven verified strict instances + cascade extension; four
            counter-examples correctly excluded. <span className="font-mono">FALSIF=0</span> across
            <span className="font-mono"> {stats.hits} hits</span> in
            <span className="font-mono"> {stats.scripts} scripts</span>. Three cross-substrate
            review phases complete (Grok / Gemini / Copilot) — zero counter-examples surfaced.
          </p>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-xs mb-4">
            <div className="rounded border border-emerald-700/50 bg-emerald-950/30 p-3">
              <div className="text-slate-400">Strict instances</div>
              <div className="font-mono text-emerald-200 text-xl">{stats.strictInstances}</div>
            </div>
            <div className="rounded border border-emerald-700/50 bg-emerald-950/30 p-3">
              <div className="text-slate-400">Counter-examples excluded</div>
              <div className="font-mono text-emerald-200 text-xl">{stats.counterExamplesExcluded}</div>
            </div>
            <div className="rounded border border-emerald-700/50 bg-emerald-950/30 p-3">
              <div className="text-slate-400">Hits across scripts</div>
              <div className="font-mono text-emerald-200 text-xl">{stats.hits}</div>
            </div>
            <div className="rounded border border-rose-700/50 bg-rose-950/30 p-3">
              <div className="text-slate-400">Falsifications</div>
              <div className="font-mono text-rose-200 text-xl">{stats.falsifications}</div>
            </div>
          </div>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">Instance</TableHead>
                <TableHead className="text-slate-300">Value</TableHead>
                <TableHead className="text-slate-300">Triplet structure</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {tripletInstances.map((row) => (
                <TableRow key={row.instance} className="border-slate-700">
                  <TableCell className="text-slate-200">{row.instance}</TableCell>
                  <TableCell className="font-mono text-xs text-slate-300">{row.value}</TableCell>
                  <TableCell className="font-mono text-xs text-emerald-300">{row.triplet}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-3">
            Source: <span className="font-mono">gap245_d2_triplet_audit.py</span>,{' '}
            <span className="font-mono">docs/SOT/d2_carrier_triplet_theorem.md</span>,{' '}
            <span className="font-mono">docs/D2_CARRIER_TRIPLET_THEOREM_PAPER.md</span>{' '}
            (standalone). Filed May 4 2026; cross-substrate review complete.
          </p>
        </CardContent>
      </Card>

      {/* d=11 → d=10 → d=7 cascade */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">d=11 → d=10 → d=7 cascade (every communication act)</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 mb-4 leading-relaxed">
            Every communication act runs the cascade. d=11 = transient/private/authority/reasoning
            (unseen by anyone else); d=10 = real-world action arena (public space-time, where
            keystrokes, photons, tokens land); d=7 = receiver perception (the projection target).
            The cascade is <span className="text-emerald-300">contingent at d=11</span>: press
            stop, phone call disturbs, the same reasoning need not produce the same action.
          </p>
          <Table>
            <TableHeader>
              <TableRow className="border-slate-700">
                <TableHead className="text-slate-300">Stage</TableHead>
                <TableHead className="text-slate-300">Name</TableHead>
                <TableHead className="text-slate-300">Description</TableHead>
                <TableHead className="text-slate-300">Visibility</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {cascade.map((row) => (
                <TableRow key={row.stage} className="border-slate-700">
                  <TableCell className="font-mono text-emerald-300">{row.stage}</TableCell>
                  <TableCell className="text-slate-200">{row.name}</TableCell>
                  <TableCell className="text-slate-300 text-xs">{row.description}</TableCell>
                  <TableCell className="text-slate-400 text-xs">{row.visibility}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <p className="text-xs text-slate-500 mt-3">
            The framework's bounded-oscillator identity |ΔS|&lt;1 manifests at the d=11→d=10
            collapse: multiple d=10 outcomes are accessible from one d=11 state. See{' '}
            <span className="font-mono">docs/THE_DIMENSION_CASCADE.md</span>,{' '}
            <span className="font-mono">docs/SOT/dimension_cascade.md</span>.
          </p>
        </CardContent>
      </Card>

      {/* Observer slot consciousness disclaimer */}
      <Card className="bg-slate-900 border-slate-700">
        <CardHeader>
          <CardTitle className="text-base">Observer slot — consciousness disclaimer</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-slate-300 leading-relaxed">
            The framework makes <span className="text-emerald-300 font-semibold">no metaphysical
            claim about consciousness, thought, or awareness</span> — those are for philosophers.
            What it claims is <span className="text-emerald-300">mathematical</span>: the observer
            slot (dimensional architecture at d=7 perception + d=11 transient/decision) is
            required by gap201's Higgs vev formula (which contains 2⁷ = NV(d=7)). Because
            v = 246 GeV gives every fermion its mass, the slot has been continuously present
            since the first fermion got its mass — at the σ*-saturation emergence event
            (gap149-150). The slot preceded its biological occupants by ~13.6 billion years.
            <span className="font-semibold"> Slot = mathematical and permanent;
            occupant = contingent and evolutionary.</span> The framework's claim is about the
            slot, never about the occupant.
          </p>
          <p className="text-xs text-slate-500 mt-3">
            Source: <span className="font-mono">docs/THE_OBSERVER_SLOT.md §5b</span>.
          </p>
        </CardContent>
      </Card>
    </div>
  );
}
