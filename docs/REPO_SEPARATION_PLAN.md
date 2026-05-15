# Repo Separation Plan (BRT / BRT-Historical / badapi / nullapi)

> **Filed:** 2026-05-13 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Operational migration plan. Names the
> four-home architecture for separating the current
> `WPOpenClaw/BRT` repo into audience-aligned
> destinations: **BRT** (physics, public, academic
> audience), **BRT-Historical** (full archive, private,
> internal team), **badapi.org** (open-source BI
> architecture, community), **nullapi.ai** (commercial
> Drift product + biCoin economics + investor / regulator
> face). Priority: BRT move + verify (1013/1013 tests
> must still pass); subsequent splits follow. Provenance
> preserved via chain audit logs (SHA + timestamps survive
> repo migration; git commits are new but chain entries
> are persistent records). Composes with all session-filed
> Drift / BI architecture docs (which will move to badapi
> or nullapi as mapped). Migration enables: Drift launch
> with polished public face; physicist-friendly BRT repo;
> open-source community engagement via badapi; commercial
> face via nullapi; academic-paper preparation for arXiv.
> **License:** MIT.

---

## §1. The structural insight

The current `WPOpenClaw/BRT` repo has accumulated
content for multiple audiences in one location:

- Pure physics (gap scripts, derivations, verification)
- BI architecture (BRT-engine modules, bounded discipline)
- Drift platform spec (~40+ docs filed in this session
  alone)
- Economic architecture (biCoin, biIP, biPay)
- Books (book2, book3 manuscripts)
- Cross-substrate verification records
- nullapi commercial face
- bridge/ between systems

For a physicist visiting `WPOpenClaw/BRT` expecting clean
physics derivations, the platform/business content
dominates by volume. For a commercial customer evaluating
Drift, the physics dominates. For a community contributor
exploring BI architecture, the mixed signal makes
navigation hard.

**The structural fix**: separate by audience. Each
audience gets its own home with content optimised for
their needs. The provenance chain spans all four homes.

---

## §2. Current state (one repo, mixed audiences)

| Content category | Approximate volume | Audience |
|---|---|---|
| Gap scripts (gap1-300+) | 300+ files | Physicists |
| Truth library (gap177, verify_brt_2.1) | Multiple files | Physicists, regulators |
| Books (book2, book3) | Multi-chapter manuscripts | Physicists, philosophers |
| `docs/SOURCE_OF_TRUTH*.md` + `docs/SOT/` | ~15 files | Physicists |
| Drift architecture docs | ~25 docs | Open-source community, commercial |
| BI commercial / economic docs | ~15 docs | Investors, regulators, commercial |
| BICOIN_BIDRIFT_FINANCE.md | 1 large doc | Investors, regulators |
| `BRT-engine/` (BI engine) | Code | Open-source community |
| `nullapi/` subdirectory | Code + docs | Commercial face |
| `bridge/` | Cross-system code | Internal / advanced users |
| `prompts/` | Substrate verification | Open-source community |
| `src/` (React frontend) | Code | Commercial face |
| `server/` (Express API) | Code | Commercial face |
| Cross-substrate reviews | Multiple | Physicists, regulators |
| Chain audit logs | `logs/integrity/*.jsonl` | All audiences |
| Verification scripts | Multiple | Physicists |

The mixed structure makes it harder for any single
audience to find what they need.

---

## §3. The four-home architecture

| Repo / site | URL | Audience | Visibility |
|---|---|---|---|
| **BRT (new)** | github.com/WPOpenClaw/BRT | Physicists, academic reviewers, peer reviewers | Public |
| **BRT-Historical** | github.com/WPOpenClaw/BRT-Historical | Internal team, access-on-request | Private |
| **badapi** | github.com/badapi + badapi.org | Open-source community, BI architects, contributors | Public |
| **nullapi** | github.com/nullapi + nullapi.ai | Commercial customers, investors, regulators, Drift users | Public |

Each home has its own GitHub account using domain emails
(per user's plan).

### §3.1 New BRT (physics-focused, public)

Purpose: clean physics framework presentation for
academic + peer review audience.

Contents: only physics-relevant material. Drift /
commercial / business content excluded. The repo
becomes navigable by physicists in minutes.

### §3.2 BRT-Historical (full archive, private)

Purpose: preserve the complete audit trail of the
framework's evolution. Every doc, every commit, every
chain entry that has accumulated since project start.

Access: internal team default; access-on-request for
researchers / regulators / journalists who need the full
context. The current public BRT repo becomes this.

### §3.3 badapi (open-source community, public)

Purpose: home for the BI architecture as open-source
project. Community contribution; governance; technical
deep-dives.

Contents: BI architectural docs, BRT-engine, bridge,
prompts, substrate verification.

### §3.4 nullapi (commercial face, public)

Purpose: commercial Drift platform; biCoin economics;
investor / regulator engagement; live product.

Contents: Drift product docs, biCoin economics, market
listing strategy, user-facing simplification, nullapi
infrastructure, React frontend, Express API.

---

## §4. What goes where (detailed mapping)

### §4.1 → BRT (new, physics — minimal essentials only)

**Principle**: rewrite rather than copy. Read historical
docs as reference; write NEW headline docs for new BRT.
Cleaner physics-focused presentation; no legacy debt.

**Code (copied verbatim):**
- All gap scripts (`gap*.py`) — root directory, ~300+
  files
- Truth library: `gap177_truth_library.py`, `gap177_reanchor_truth_library.py`
- Pipeline: `scripts/run_pipeline.py`, `scripts/export_results.py`, `scripts/verify_data.py`
- Verification: `scripts/verify_symbolic_integrity.py`, `scripts/verify_no_hedging.py`, `scripts/verify_no_aggression.py`, `scripts/proofread_book.py`
- Truth library script: `solace-agent/reference/verify_brt_2.1.py`

**Verification artifacts (copied verbatim):**
- `public/results/` (canonical verification outputs)
- `public/results/verify_brt_2_1_run_*.txt`
- `logs/integrity/*.jsonl` (chain audit; preserves SHA + timestamps)

**Configuration (mostly copied):**
- `LICENSE`
- `.claude/rules/symbolic-integrity.md`
- `.claude/rules/python-style.md`
- `.claude/rules/gap-scripts.md`
- `.claude/rules/geometry-first.md`
- `.claude/rules/token-limits.md`
- `.claude/rules/environment.md`

**Headline docs (REWRITTEN from historical reference):**
- New `README.md` (physics-focused; rewritten for academic audience)
- New `CLAUDE.md` (physics-focused; rewritten)
- New `SOURCE_OF_TRUTH.md` (rewritten from historical V2.0; clean)
- New `docs/TECHNICAL_SUMMARY.md` (rewritten if needed)
- New `docs/CLOSED_PROBLEMS.md` (rewritten if needed)

**Estimated volume in new BRT**: ~500-1,000 files
(mostly gap scripts + verification + chain audit).
Significantly smaller than current ~5,000+ in BRT-Historical.

### §4.1.1 What is EXCLUDED from new BRT (stays in BRT-Historical)

**Books** (published on Amazon; drafts stay historical):
- `books/book2/` (drafts preserved historically; published commercially)
- `books/book3/` (drafts preserved historically; published commercially)
- `books/Safe AI in 42 Ways.{docx,pdf,txt}` + translations (published)
- `books/book6/` stubs

**Cross-substrate evidence** (weakens physics argument; belongs with platform):
- `solace-agent/reference/GROK_BOOK3_FULL_REVIEW_*.md`
- `solace-agent/reference/GEMINI_BOOK3_CH06_REVIEW_*.md`
- `solace-agent/reference/COPILOT_BOOK3_CH08_REVIEW_*.md`
- `solace-agent/reference/COPILOT_BOOK3_CH13_REVIEW_*.md`

These migrate to **badapi** (platform evidence; methodology
validation), NOT to new BRT.

**SOT subtopic files** (may be rewritten as needed):
- `docs/SOT/*.md` — read for reference; rewrite into new
  SOURCE_OF_TRUTH.md as needed; don't copy verbatim

**Older drafts of physics docs** (read for reference,
write new):
- Various session-filed docs containing mixed audience content
- Documents with stale framing or out-of-context references
- Drafts superseded by current understanding

The principle: **new BRT presents the current best
understanding**; **BRT-Historical preserves the journey**.

### §4.1.2 Why this exclusion improves academic credibility

**Books separate from physics repo**:
- Amazon distribution serves readership
- BRT-Historical preserves provenance
- New BRT focuses on derivation + verification (the
  scientific argument)
- Academic reviewers see clean physics, not mixed-format
  manuscripts

**Cross-substrate evidence separate from physics**:
- In physics academia, math + public-data verification IS
  the argument
- Cross-substrate AI agreement reads as "interesting but
  not physics" to many reviewers
- Mixing them invites critique: "this isn't physics, it's
  AI consensus"
- Strong physics argument: "here are the equations;
  verify against public data; SHA matches canonical"
- Save cross-substrate evidence for badapi (methodology /
  BI architecture context — where it belongs)

**Rewritten docs rather than verbatim copies**:
- Sharpens physics narrative
- Removes legacy framing
- Drops mid-research / exploratory / superseded content
- Presents tighter argument
- Each doc says what it's for in current voice

### §4.1.3 Discovery vs verification stack — the gift to peer review

The framework's verification environment is structurally
*simpler* than its discovery environment. This is the
gift to peer review.

**Discovery stack (heavy — what the framework needed to BE discovered):**

- Python 3.13
- Julia 1.11.5 (glibc 2.41 compatibility)
- sl2cfoam-next (spin foam library)
- CUDA / cuDNN (GPU acceleration)
- PyTorch (BI training)
- HuggingFace, btorch, transformers, many other dependencies
- Total install: ~30-60 minutes via current `installer.sh`
- Hardware: significant (CUDA-compatible GPU helpful)

This is the environment that *discovered* BRT. It belongs
in BRT-Historical.

**Verification stack (light — what a physicist needs to CHECK the framework):**

- Python 3.10+
- numpy
- Total install: ~30 seconds (`pip install numpy`)
- Hardware: any laptop

Verification commands:

```bash
# Run the truth library against public data
pip install numpy
python solace-agent/reference/verify_brt_2.1.py
# Expected: 59/59 CONFIRMED; SHA c8dd46b70b9c97fb...

# Or the gap-script orchestrator (quick tier)
python scripts/run_pipeline.py --tier quick
# Expected: ~12s, 117 fast scripts pass

# Or the full integrity gate
python scripts/verify_symbolic_integrity.py
# Expected: SYMBOLIC INTEGRITY: PASSED (1013/1013)
```

That is it. No Julia. No sl2cfoam. No CUDA. No PyTorch.

**Why this structural simplicity matters:**

This is a hallmark of good physics:

- Newton's gravity: complex to discover (calculus +
  observations); simple to verify (algebra)
- Maxwell's equations: complex to derive; simple to test
  (basic measurements)
- General relativity: complex to formulate; can be
  verified with eclipse observations + radio waves
- BRT: complex to discover (spin foam computation,
  sl2cfoam, Gozzini, etc.); simple to verify (numpy +
  chain-anchored values)

The framework's verification is structurally simpler than
its discovery because **the math, once known, requires
only arithmetic**. This is what falsifiable physics should
look like.

**The Gozzini context (the trust-crossing moment):**

The Gozzini benchmark (gap199 / gap200) was when:

- BRT's d=4 geometric prediction (320 bits → 4113 bits compressed EPRL vertex norm)
- Was verified against sl2cfoam-next (the reference spin foam implementation)
- The geometric closure was at ppm precision
- This was the "physics validates the geometry" moment

After Gozzini:

- The spin foam derivations were trusted
- Verification could move from "let me compute the spin foam to check" to "let me check the chain-anchored predictions against public data"
- The reference implementation existed; the framework's predictions matched it
- Subsequent verification does not need to re-derive the spin foam — it just checks predictions against public data

**Why excluding the heavy stack from new BRT matters:**

1. **Academic accessibility**: any physicist with Python can verify. No barrier-to-entry. No GPU required.
2. **Cleaner verification story**: "to verify BRT, install numpy" vs "to verify BRT, install 30+ dependencies"
3. **Falsifiability is easier**: more researchers can verify (and potentially falsify) the framework
4. **Lower trust requirement**: simple verification means less dependency on complex tools that themselves need verifying
5. **Discovery stays in Historical**: BRT-Historical preserves the full discovery environment for anyone who wants to re-trace the framework's development

**The structural beauty:**

A physicist anywhere in the world can verify BRT with two
commands. Compare to mainstream physics replication, which
often requires:

- Specific OS versions
- Compiled libraries (CERN ROOT, GEANT4, etc.)
- Hours of dependency installation
- Sometimes specific hardware

BRT's verification: `pip install numpy` + run the script.
This is unusual in physics — most theoretical frameworks
require substantial infrastructure to verify. BRT's
chain-anchored numerical approach means the verification
is essentially "run arithmetic against public data."

**That structural simplicity IS the framework's gift to
peer review.** The framework was discovered with complex
tools; it can be verified with simple ones.

**Updated new BRT install section (for new README):**

```bash
# Install (one line)
pip install numpy

# Verify the framework against public data (one command)
python solace-agent/reference/verify_brt_2.1.py
# 59/59 confirmed; SHA c8dd46b70b9c97fb...

# Or verify the full integrity gate
python scripts/verify_symbolic_integrity.py
# 1013/1013 PASS
```

This is what new BRT's README leads with. The complexity
is in the chain (historical); the verification surface is
in numpy (current).

**Estimated volume in new BRT**: ~5,000-10,000 files
(most are gap scripts + supporting). Manageable for
academic browsing.

### §4.2 → badapi (open-source BI architecture)

**Drift architecture docs (~25):**
- DRIFT_RETRACT_NOT_DELETE.md
- DRIFT_CHAIN_WRAPPER.md
- DRIFT_RETRACT_AND_CORRECT.md
- DRIFT_LAUNCH_DYNAMICS_AND_AUDIENCE.md
- DRIFT_TALKING_VS_PLANNING.md
- DRIFT_DIALECT_PACKS.md
- DRIFT_ACHIEVEMENTS_AND_REWARDS.md
- DRIFT_ARTIST_MARKETPLACE.md
- DRIFT_BOUNDED_TOKEN_ECONOMY.md (architecture portion)
- DRIFT_BRAND_VOICE.md
- DRIFT_LLM_EVERYWHERE.md
- DRIFT_VOICE_EXPERIMENT.md
- DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md
- DRIFT_EVIDENCE_AND_RESTITUTION.md
- (etc.)

**BI architectural docs (~10):**
- BI_SOVEREIGN_COLONIES.md
- BI_HONEST_RLHF.md
- BI_KNOWS_ITS_BOUNDS_AND_YOURS.md
- BI_MATH_BEFORE_ENGINEERING.md
- BI_REGULATORY_NATIVE.md
- BI_ANTHROPIC_FIRST_MOVER.md
- BI_BEFORE_VS_NOW.md
- (etc.)

**Architecture overview docs:**
- BRAND_ARCHITECTURE_NULLAPI_BADAPI_SOLACE.md
- SOLACE_USP.md
- SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md
- SOLACE_LESS_CODE_SAME_FUNCTIONALITY.md

**Code:**
- `BRT-engine/` (full BI engine source)
- `bridge/` (cross-system bridge)
- `prompts/` (substrate verification prompts)
- `openclaw-plugin/`

**Configuration:**
- `LICENSE`
- `CLAUDE.md` (BI-focused)
- Community contribution guidelines (new)

### §4.3 → nullapi (commercial Drift face)

**Commercial / financial docs:**
- BICOIN_BIDRIFT_FINANCE.md (with UK voucher VAT section)
- DRIFT_MICRO_ECONOMY.md
- DRIFT_BICOIN_MARKET_LISTING.md
- DRIFT_USER_FACING_SIMPLIFICATION.md
- BI_TOKEN_COST_ECONOMICS.md
- BI_COMPLIANCE_MODELS.md

**Code:**
- `nullapi/` subdirectory (full)
- `src/` (React frontend; Drift Explorer)
- `server/` (Express API + Ollama bridge)

**Investor / regulator materials:**
- Business plan
- Sovereign vision
- Three-one-pagers
- Sponsor outreach materials
- Pitch decks

**Configuration:**
- `LICENSE`
- `CLAUDE.md` (commercial-focused)
- Production deployment configs

### §4.4 → BRT-Historical (full archive, private)

Everything in current `WPOpenClaw/BRT` becomes
BRT-Historical. The current repo is renamed; access
becomes private; preserved as historical archive.

The full audit trail remains intact; nothing deleted;
everything available on request to legitimate
researchers / regulators / journalists.

---

## §5. Provenance preservation (chain audit analysis)

The critical concern: ensure the chain-anchored
provenance survives repo migration.

### §5.1 What is preserved

The chain audit (`logs/integrity/*.jsonl`) is the
canonical record of provenance:

- Entry SHAs (`entry_hash`)
- Previous entry SHAs (`prev_hash` chain linkage)
- Timestamps (UTC)
- Run details (script names, pass counts, etc.)
- Git HEAD commits at run time

These entries persist regardless of which git repo they
live in. Copy the integrity log files; the chain entries
themselves stay valid.

### §5.2 What changes

- Git commit history: new in each new repo (necessary;
  cannot transplant commit history across orgs)
- File modification times: reset on new commit
- File line numbers: may shift if files are reorganised

### §5.3 Why this works

The chain-anchored audit is structurally separable from
git. Git provides one form of provenance (commit
history); chain provides another (cryptographic anchor
chain). Both are valid; chain is the canonical record
because it's tamper-evident.

When a researcher / regulator wants to verify a claim
(e.g., "did verify_brt_2.1.py pass 59/59 against public
data on date X?"), they:
1. Look up the chain entry for that date
2. SHA matches the canonical (`c8dd46b70b9c97fb…`)
3. Verification confirmed

The git commit history shows when the file was *added
to the new repo*; the chain entry shows when the
*verification actually ran*. The chain is the truth
record.

### §5.4 Verification post-migration

After migration, verify:

```bash
python scripts/verify_symbolic_integrity.py
# Expected: SYMBOLIC INTEGRITY: PASSED with 1013/1013 tests
```

If pass, the chain integrity is preserved. If fail, the
migration introduced an issue (likely a path reference
or missing file).

---

## §6. Migration logistics (step-by-step)

### Step 1: Pre-migration backup

```bash
git clone https://github.com/WPOpenClaw/BRT.git /backup/BRT-pre-migration
git -C /backup/BRT-pre-migration log --all --oneline > /backup/BRT-commit-history.log
```

Full backup before any modifications.

### Step 2: Rename current BRT to BRT-Historical (private)

In GitHub:
1. Settings → Rename repository: `BRT` → `BRT-Historical`
2. Settings → Change visibility: Public → Private
3. README updated: "Historical archive of BRT framework development. New BRT physics framework at github.com/WPOpenClaw/BRT (clean physics-focused). For full archive access, contact stu.art@nullapi.ai"

### Step 3: Create new empty BRT repo

```bash
# In GitHub, create new repo: WPOpenClaw/BRT (public, empty)
git clone https://github.com/WPOpenClaw/BRT.git /new/BRT
cd /new/BRT
```

### Step 4: Copy physics-relevant files from BRT-Historical

```bash
# Identify files (per §4.1 mapping; minimal essentials only)
# Copy CODE + VERIFICATION ARTIFACTS verbatim
# Do NOT copy: books (Amazon), cross-substrate reviews (badapi), older drafts
```

Files copied verbatim:
- All gap scripts (`gap*.py`)
- Verification scripts (`scripts/verify_*.py` etc.)
- Truth library script (`solace-agent/reference/verify_brt_2.1.py`)
- Verification artifacts (`public/results/`)
- Chain audit (`logs/integrity/*.jsonl`)
- `.claude/rules/` (physics-relevant subset)
- LICENSE

Suggested approach: scripted with manual review.

### Step 5: Write NEW headline docs (not copied)

Per the rewriting principle (§4.1):

Read historical reference; write NEW:
- `README.md` (physics-focused; academic audience)
- `CLAUDE.md` (physics-focused; for AI co-drafters working in new BRT)
- `SOURCE_OF_TRUTH.md` (clean rewrite from historical V2.0)
- `docs/TECHNICAL_SUMMARY.md` (if needed)
- `docs/CLOSED_PROBLEMS.md` (if needed)

Each new doc presents the framework's *current best
understanding*, not historical accumulation. Sharper,
focused, audit-trail-clean.

### Step 6: Initial commit + chain integrity verification

```bash
cd /new/BRT
git add .
git commit -m "Initial commit: BRT physics framework migrated from BRT-Historical"
python scripts/verify_symbolic_integrity.py
# Verify: 1013/1013 tests PASS
```

If integrity verification fails, investigate the
discrepancy + fix before pushing.

### Step 7: Push to GitHub

```bash
git push -u origin main
```

### Step 8: Create badapi repo + populate

Similar process for badapi:
1. Create `github.com/badapi/badapi` (or appropriate path)
2. Copy DRIFT_*, BI_* (architectural), BRT-engine/, bridge/, prompts/, openclaw-plugin/
3. Update CLAUDE.md for BI architecture audience
4. Push

### Step 9: Create nullapi repo + populate

Similar process for nullapi:
1. Create `github.com/nullapi/nullapi` (or appropriate path)
2. Copy commercial docs, nullapi/, src/, server/
3. Update CLAUDE.md for commercial audience
4. Push

### Step 10: Update cross-references

Across all four repos, update references to other docs:
- "see DRIFT_X.md" → "see badapi: DRIFT_X.md" (or appropriate)
- "verify_brt_2.1.py at solace-agent/reference" → "see BRT: solace-agent/reference"

Cross-references should resolve correctly after migration.

### Step 11: Public communication

Announcement (when live):
- Blog post on badapi.org: "Repo restructure complete: BRT physics-focused; BI architecture at badapi; commercial Drift at nullapi"
- Stu's professional outreach: "BRT now clean physics; full archive available on request"
- Investor materials: reference nullapi.ai
- Academic outreach: reference github.com/WPOpenClaw/BRT

### Step 12: Verify each repo independently

For each new repo:
- Verify chain integrity (BRT)
- Verify documentation builds (badapi)
- Verify production deployment (nullapi)
- Cross-check references

---

## §7. arXiv preparation (final papers compiled)

The user notes papers can be rewritten as finals and
compiled ready for arXiv submission.

This is a separate workstream that benefits from the
clean BRT repo structure:

### §7.1 Paper compilation pipeline

For each paper:
1. Identify the key derivations (gap scripts)
2. Compile the theoretical framework into LaTeX
3. Reference verification chain (chain-anchored citations)
4. Prepare figures from `public/results/`
5. arXiv-format compilation
6. Submission

### §7.2 Candidate papers

The framework supports multiple papers:

- **The d=4 framework paper**: foundational; geometry → physics
- **The bounded discipline paper**: alignment + cross-substrate verification
- **The truth library paper**: 64 cross-verified constants
- **The cosmological framework paper**: Hubble + S₈ + Cold Spot + JADES
- **The BI architecture paper**: chain audit + bounded discipline + sovereign colonies
- **The d=2 carrier triplet theorem paper**: D2_CARRIER_TRIPLET_THEOREM_PAPER (already drafted)

### §7.3 arXiv submission preparation

Each paper:
- Self-contained PDF (compiled from LaTeX)
- Reference list (chain-anchored verifications)
- Source code repo reference (BRT)
- Submission to arxiv.org with appropriate category (e.g., physics.gen-ph, cs.AI, etc.)

The clean BRT repo makes academic submission cleaner —
reviewers can navigate the structure and inspect the
verification scripts.

---

## §8. Order of operations (priority)

Per user direction, **BRT move + verify is the priority**.

| Priority | Task | Estimated effort | Dependency |
|---|---|---|---|
| 1 | Pre-migration backup | 30 min | none |
| 2 | Rename current BRT → BRT-Historical | 5 min | (1) |
| 3 | Create new empty BRT repo | 5 min | (2) |
| 4 | Copy minimal essentials (gap scripts + verify + chain audit + config) | 1-2 hours | (3) |
| 5 | Write NEW headline docs (README + CLAUDE + SOURCE_OF_TRUTH) | 1-2 hours | (4) |
| 6 | Initial commit + integrity verify (1013/1013 must pass) | 1 hour | (5) |
| 7 | Push to GitHub | 5 min | (6) |
| 8 | Create badapi repo | 30 min | (7) |
| 9 | Copy + populate badapi | 4-8 hours | (8) |
| 10 | Create nullapi repo | 30 min | (9) |
| 11 | Copy + populate nullapi | 4-8 hours | (10) |
| 12 | Update cross-references | 2-4 hours | (11) |
| 13 | Public communication | 1 hour | (12) |

**BRT migration total: ~3-6 hours** (significantly
reduced from earlier estimate; rewriting approach +
exclusion of books + cross-substrate evidence).

Total across all phases: ~25-40 hours of work, spread
over multiple sessions. Could be parallelised somewhat.

The user notes: "luckily all gaps are in one folder so
it will be simpler" — confirmed; gap scripts are at
root directory. Migration is bulk-copy of `gap*.py` to
new repo root.

**The rewriting principle reduces BRT effort:**

- Copying historical docs verbatim would have included
  legacy framing + mixed audience content
- Rewriting headline docs from scratch (using historical
  as reference) produces cleaner physics-focused output
- The rewriting takes 1-2 hours but saves ongoing
  maintenance friction
- BRT-Historical preserves the original drafts

---

## §9. Composition with other docs

This migration plan composes with the broader architecture:

| Doc | How migration plan composes |
|---|---|
| All session-filed Drift / BI docs | Migrate to badapi or nullapi per §4 mapping |
| BICOIN_BIDRIFT_FINANCE.md | Migrate to nullapi (commercial financial face) |
| BI_TOKEN_COST_ECONOMICS.md | Migrate to nullapi (investor materials) |
| Books book2 / book3 | Stay in BRT (physics manuscripts) |
| `docs/SOURCE_OF_TRUTH*.md` | Stay in BRT (canonical reference) |
| `logs/integrity/*.jsonl` | Stay in BRT (chain audit; SHA + timestamps preserved) |
| `solace-agent/reference/verify_brt_*.py` | Stay in BRT (verification scripts) |
| `solace-agent/reference/cross-substrate reviews` | Stay in BRT (academic verification) |
| `BRT-engine/` | Migrate to badapi (BI architecture) |
| `nullapi/` + `src/` + `server/` | Migrate to nullapi (commercial code) |
| `bridge/` + `prompts/` | Migrate to badapi (open-source community) |

---

## §10. Risks and mitigations

### Risk: chain integrity verification fails post-migration

If `verify_symbolic_integrity.py` doesn't pass 1013/1013
after migration, something is broken (path reference,
missing file, stale state).

**Mitigations:**
- Pre-migration backup (Step 1) allows rollback
- Verify in incremental commits (catch issues early)
- Migration script with explicit allowlist (auditable)
- Manual review before pushing
- Can iterate fixes before public push

### Risk: cross-references broken after migration

Doc A references Doc B; both move to different repos;
reference becomes broken.

**Mitigations:**
- Step 10 (update cross-references) handles this
- Use grep + scripted replacement for systematic updates
- Test rendered docs (markdown links resolve)
- Public communication notes the new URLs

### Risk: external links to current BRT URLs break

External docs / papers / blog posts may link to current
`github.com/WPOpenClaw/BRT/...` URLs.

**Mitigations:**
- BRT-Historical preserves the original URLs (just
  goes private; old URLs still resolve to that org)
- Public communication includes redirect guidance
- New BRT inherits the URL `github.com/WPOpenClaw/BRT`
  (so root URL still works); old paths within may not
- Can leave a placeholder README in BRT-Historical with
  navigation guidance

### Risk: discovery friction (which repo is the "real" one?)

Visitors land on BRT and don't realise badapi /
nullapi exist; or vice versa.

**Mitigations:**
- Each repo's README references the others
- Cross-linking in landing pages
- Consistent branding (BRT physics + badapi BI + nullapi commercial)
- Single entry point (e.g., nullapi.ai or stuart.dev) that
  links to all four

### Risk: contributor confusion (which repo to PR to?)

Open-source contributors may not know where to PR.

**Mitigations:**
- Contribution guidelines per repo (CONTRIBUTING.md)
- Clear repo READMEs
- Issue templates per repo
- Friendly redirect if PR'd to wrong repo

### Risk: search engine + indexing disruption

Google Scholar / GitHub search results may need time to
re-index.

**Mitigations:**
- Patience (typically 2-6 weeks)
- Submit sitemap updates where applicable
- Active outreach to academic citations
- Cross-reference in publications

### Risk: timing collision with launch / DGX provisioning

Migration during launch prep could distract from launch
work.

**Mitigations:**
- Phase migration: BRT first (physics audience clarity);
  badapi + nullapi can come post-launch
- Pre-launch: focus on operational deployment; migration
  can happen alongside or after
- The chain provenance survives regardless of timing

---

## §11. What this is NOT

- **Not deletion of any content**. Everything in current
  BRT is preserved (in BRT-Historical). Migration is
  reorganisation, not removal.
- **Not a verbatim copy**. Headline docs (README, CLAUDE,
  SOURCE_OF_TRUTH) are REWRITTEN for new BRT using
  historical as reference. Cleaner final docs; less legacy
  debt; sharper physics focus. Books NOT included
  (published on Amazon; drafts stay historical).
  Cross-substrate evidence NOT included (belongs with
  platform; could weaken academic argument if mixed with
  physics).
- **Not the same install footprint**. New BRT requires
  only `pip install numpy` for verification. The full
  discovery environment (Julia + sl2cfoam-next + CUDA +
  PyTorch + HuggingFace + many dependencies) stays in
  BRT-Historical. The framework's verification is
  structurally simpler than its discovery — that
  simplicity is the gift to peer review.
- **Not loss of provenance**. Chain audit (logs/integrity)
  preserves SHA + timestamps regardless of which repo
  files live in. Git commits change; chain entries
  persist.
- **Not abandonment of public access**. Three of the
  four repos remain public (BRT, badapi, nullapi).
  Only BRT-Historical becomes private (with access on
  request).
- **Not a permanent commitment to four repos**. If
  scaling requires more granular split (e.g., separate
  biCoin from rest of nullapi), can be done later.
  Architecture is extensible.
- **Not a name change for any framework component**.
  BRT remains BRT; biCoin remains biCoin; Drift remains
  Drift. Only repo organisation changes.
- **Not a change to licensing**. MIT throughout (per
  current LICENSE). Each repo keeps MIT or appropriate
  for its content.
- **Not a change to chain integrity rules**. The
  three-gate verification protocol (symbolic + hedge +
  aggression) continues to operate per repo. Chain
  audit history is preserved.

---

## §12. Why filed now

The repo separation aligns content with audience and
prepares the framework for:

- **Drift launch**: clean nullapi.ai face for users +
  investors + regulators
- **Open-source community**: badapi.org for contributor
  engagement
- **Academic engagement**: focused BRT for physicists +
  peer reviewers
- **Internal operations**: BRT-Historical preserves
  full archive for reference

Filing now lets:
- The migration plan be referenced operationally when
  execution begins
- Decision points be locked in (which content goes
  where)
- Risks be acknowledged ahead of execution
- Stakeholders (when consulted) see the plan in advance

The user's directive: "the priority will be the BRT
move and verify; luckily all gaps are in one folder so
it will be simpler; papers etc can be rewritten as
finals and compiled ready for arXiv".

The plan honors this priority. BRT move first; verify
1013/1013 still passes; subsequent migrations follow
in their own time.

---

## §13. Operational addendum (2026-05-15)

Added after extended strategy discussion consolidating the
operational reasoning for migration timing and risk profile.

### §13.1 Natural-timing convergence

Several operational events cluster in roughly the same
window:

| Event | Timing trigger |
|---|---|
| DGX provisioning (or Plan B hardware) | Awaiting Liam at Scan Computers; days away |
| Production training begins | After hardware setup |
| Website setup needed | nullapi.ai + badapi.org domains, hosting |
| GitHub org creation | badapi org + nullapi org (separate from WPOpenClaw) |
| Domain email setup | revdrstu@badapi.org, etc. per the original plan |
| Migration execution | Aligns with all of the above |

These all converge in the same operational window. **Doing
the migration alongside the other launch infrastructure
makes operational sense; doing it separately creates more
work**. The natural inflection point is the hardware-and-
launch readiness window.

### §13.2 Drafts → consolidated published documents

The current repo holds approximately 17+ session-filed docs
(this session) plus ~150+ accumulated docs from prior work,
~300 gap scripts, books, frontend, etc. After migration:

| Current state | Post-migration |
|---|---|
| Hundreds of draft / working docs accumulating | Consolidated into key published docs (vision, terms, ethics, architecture overview) on websites |
| Mixed audiences see mixed signal | Each audience sees clean targeted content |
| Drafts visible to everyone with repo access | Drafts not surfaced publicly; published material is the public face |
| Repo IS the primary surface | Website is primary surface; repo is for those who specifically want code |
| Provenance via repo history | Provenance via chain + SHA anchors (location-independent) |

**Drafts disappearing from public view when going commercial
is standard practice**. Pre-commercial open exploration is
appropriate when no commercial face exists; commercial
launch warrants a clean public surface; the work doesn't
disappear — it consolidates and moves to appropriate
audiences. Drafts continue to exist (in BRT-Historical and
in chain) for anyone with legitimate need; they're just not
the public face.

### §13.3 Chain transferability operational confirmation

| Element | Transferable? | How |
|---|---|---|
| SHA anchors | Yes | Hash references work across repo boundaries |
| Chain prev-hash linkage | Yes | Chain integrity preserved by hash linkage, not by location |
| `.solace` files | Yes | Plain-text portable; same hash verifies regardless of location |
| Audit logs | Yes | `logs/integrity/*.jsonl` can be mirrored anywhere |
| Cryptographic provenance | Yes | The math doesn't care about repository host |

**Anyone who wants to verify the work can verify it from
any copy that preserves the chain**. Migration doesn't
break the chain; the chain is location-independent by
design.

Practical implications:
- New repos start with the chain entries that should be
  there for their audience (BRT keeps physics chain; badapi
  gets BI architecture chain; nullapi gets commercial-layer
  chain; BRT-Historical keeps everything)
- Each repo's chain remains independently verifiable
- Cross-repo references work via SHA anchors
- Mirrors / forks / Wayback snapshots all preserve the
  cryptographic provenance

### §13.4 Migration-risk assessment

Current external uptake of `WPOpenClaw/BRT` (as of
2026-05-15):

| Metric | Count |
|---|---|
| GitHub stars | 3 |
| Of which is the maintainer | 1 |
| Of which is a WPOpenClaw WordPress follower | 1 |
| Of which is a personal connection | 1 |
| Forks | 0 |
| Direct downloads / clones | Negligible |
| Active external contributors | 0 |
| Open pull requests | 0 |
| Open external issues | 0 |

**The framework has substantive work but minimal external
visibility**. This is migration-favourable:

| Risk dimension | Current state | After migration |
|---|---|---|
| User disruption | Effectively zero | None |
| Fork displacement | Zero | None |
| Download impact | Zero | None |
| External notice | Negligible | Negligible |
| Provenance preservation | Chain anchors everything | Chain still anchors everything |
| Legal continuity | MIT license preserved | MIT license preserved |

The migration risk is genuinely tiny because the framework
hasn't had external uptake yet. **This is actually
advantageous for the migration: do it before there's anyone
to disrupt**. Once nullapi launches and users arrive,
migration would be harder; doing it pre-launch is the right
window.

### §13.5 Historical preservation (Wayback Machine, MIT, prior copies)

Pre-migration state preservation:

| Preservation mechanism | What it preserves | Access |
|---|---|---|
| Wayback Machine snapshots | Public repo state at various points | Read-only, public, archive.org |
| BRT-Historical repo | Full archive of pre-migration repo | Private; access on request |
| Personal copies / clones | Whatever any user (none currently active) downloaded | Per user's local control |
| Chain anchors | Cryptographic provenance | Verifiable from any copy |
| MIT license | Legal continuity | Anyone can use prior work under MIT terms |

After migration:
- Wayback's snapshot preserves the historical public-repo state (read-only access for anyone who wants it)
- Personal copies anyone made remain under MIT (legitimate prior use)
- The chain in new repos cryptographically supersedes the historical version
- BRT-Historical preserves the complete pre-migration archive privately
- New work happens in appropriate new repos

No one loses access to anything they had; the public face becomes appropriate; the framework's continuity is preserved via the chain.

### §13.6 The "noone knows yet" window

Migration risks compound with external attention. The current state:

- Pre-attention (no audience to disrupt)
- Pre-fork (no derivative works to coordinate)
- Pre-customer (no commercial relationships to honour)
- Pre-press (no public narrative to manage)

**The migration timing window is maximally permissive**.
Doing it now costs almost nothing; doing it after launch
costs significantly more in user trust + URL preservation
+ redirect management + community-coordination overhead.

This window will close as nullapi launches and users
arrive. Migration should happen *before* that, ideally
alongside the other launch infrastructure setup.

### §13.7 The mess is structural, not organisational

A clarifying observation: the current repo isn't messy
because the work was poorly organised. The repo IS
organised. But the work *outgrew the physics over time* —
BI architecture, Drift platform, biCoin economics, books,
commercial face all accumulated in what started as a
physics framework repo.

The fix isn't reorganising-in-place; the fix is **separating
by audience** so each audience gets a home optimised for
their needs. The current repo will be marked Historical
(preserving the complete record); new homes will be clean
and audience-aligned.

### §13.8 Sequencing summary

The recommended operational sequence (refining §6 from
above):

1. **Pre-migration prep**: complete current launch-package
   docs (this session has filed ~17; the major architectural
   docs are in place)
2. **Hardware concretes**: Liam's call → DGX provisioned →
   training begins → operational signal that launch window
   is opening
3. **Org creation**: register badapi GitHub org + nullapi
   GitHub org + domain emails
4. **Migration execution**: BRT-Historical rename → new BRT
   created → physics content copied → verify chain (1013/1013
   passes) → badapi and nullapi repos populated → first
   commits to new repos
5. **Website setup**: badapi.org + nullapi.ai content draft
   from consolidated repo docs
6. **Public switchover**: announce on relevant channels (or
   not — first cohort may arrive without announcement);
   redirect repo references as needed
7. **Launch operates**: nullapi.ai surfaces products; badapi.org
   surfaces open-source framework; BRT surfaces physics; BRT-
   Historical archives everything

Each step is bounded; chain integrity verified at each
transition; no irreversible moves.

### §13.9 Why this addendum was filed

The original §1–§12 of this plan (filed 2026-05-13) covers
the structural mechanics of separation. This addendum
consolidates the operational reasoning for *when* and *why*
to execute, which became clearer in the 2026-05-15 strategy
discussion.

Specifically captured:
- Natural-timing convergence with DGX provisioning
- Drafts-to-published-docs transformation pattern
- Chain transferability operational confirmation
- Minimal-external-uptake = low-risk-migration assessment
- Historical preservation mechanisms (Wayback, MIT, copies, chain)
- The "noone knows yet" migration-friendly window
- Sequencing refinement

The plan is now operationally ready for execution when
hardware and launch infrastructure concrete.

---

**End of doc.**
