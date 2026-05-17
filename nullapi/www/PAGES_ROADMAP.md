# Pages Roadmap — nullapi.ai + badapi.org

**Filed:** 2026-05-17
**Purpose:** what pages each site needs to ship for v1, what already exists, what's still to build. Scope for the Claude Design migration prep.

---

## nullapi.ai (light / clinical theme)

**Current state**: 1 main page + 3 security pages live.

### Existing (committed to repo, ready to FTP)

| Path | Status | Purpose |
|---|---|---|
| `/` (index.html) | EXISTS, 156 lines | Hero + What this is + How it works + Honest hedges + Footer |
| `/.well-known/security.txt` | EXISTS | RFC 9116 security disclosure (URL contact only, no harvestable email) |
| `/security/vulnerability-disclosure` (.html via mod_rewrite) | EXISTS | Full disclosure policy: scope, how to report, response expectations, safe harbour, coordinated disclosure, out-of-scope, recognition, RFC reference |
| `/security/report` (.php) | EXISTS | Server-side PHP form, honeypot + time-trap anti-spam, mail() to security@nullapi.ai (operator must verify mailbox routes) |

### Planned for v1 (need building — Claude Design candidates)

| Page | Priority | Purpose | Source content available |
|---|---|---|---|
| `/about` | HIGH | Who's behind nullapi, the BRT framework, ORCID, contact paths. One-page (anchored sections, no nav-page). | Author bio in books/book3/final/back_matter.md; framework summary from CLAUDE.md + paper |
| `/paper` | HIGH | Landing for the BRT consolidation paper. Abstract preview + PDF/Markdown links + verify_brt SHA + GitHub link. | docs/BRT_CONSOLIDATION_2026.md (just filed); abstract + reproducibility section as the page content |
| `/verify` | MEDIUM | One-page reproducibility guide. Big "Run This Command" instruction + expected SHA256 + 3-step setup. Mirror of paper Appendix F. | paper Appendix F (just written) |
| `/contact` (or anchor on /about) | LOW | Contact paths: ORCID, GitHub issues, security report form, badapi.org for OS contributors. Probably an anchor section on /about, not a separate page. | — |

### Deferred to v2+

- Customer/subscription page (waiting for Warren product to ship)
- API documentation portal (waiting for FastAPI deployment)
- Drift dashboard (waiting for live drift platform)
- Pricing page (waiting for revenue model to firm up)

---

## badapi.org (dark / research theme)

**Current state**: 1 main page BUILT (155 lines) + dark theme tokens set in `style.css` (195 lines, all design system variables defined). Not a placeholder.

### Existing (committed to repo, ready to FTP)

| Path | Status | Notes |
|---|---|---|
| `/` (index.html) | EXISTS, 155 lines | Hero ("The geometric architecture, open for inspection") + nav (#what, #pillars, #hedges) + sister-site link to nullapi.ai |
| `style.css` | EXISTS, 195 lines | Dark theme tokens (--bg #0a0a0a, --accent #22d3ee cyan, etc.) all set |
| `sitemap.xml`, `robots.txt`, `assets/favicon.svg` | EXIST | Sitemap currently lists only `/`; needs updates when new pages added |

### Planned for v1 (need building — Claude Design candidates)

| Page | Priority | Purpose | Source content available |
|---|---|---|---|
| `/` refresh | OPTIONAL | If operator wants to refresh the existing homepage with Claude Design rather than keep current 155-line version. Either keep as-is or use Claude Design to iterate. | Existing `badapi/index.html` (capture as starting point) |
| `/repo` (or anchored on /) | HIGH | Direct GitHub link, install instructions, pipeline run instructions, what tests pass. | REPRODUCE.md content |
| `/contribute` | MEDIUM | How to contribute: code style (.claude/rules/), gap script pattern, what's in scope vs out of scope, how the framework's discipline works. | .claude/rules/ + docs/CLAUDE_DESIGN_INTEGRATION.md methodology section |
| `/derivations` | MEDIUM | Browsable list of the 313+ gap scripts grouped by domain (matches CLAUDE.md §181-283 scripts index). Each entry: name, test count, one-line description, link to script in GitHub. | CLAUDE.md scripts-by-domain index |
| `/notation` | LOW | Browsable version of NOTATION.md — symbol catalogue with first-use definitions. | docs/NOTATION.md |
| `/predictions` | LOW | The 7 SHA-anchored predictions from Appendix E. Each: prediction, mechanism, status, falsification condition. | paper Appendix E + gap105 |

### Deferred to v2+

- Interactive React frontend for explorer (the existing src/ React app eventually surfaces here)
- Per-gap-script result page (auto-generated from public/results/*.json)
- Cross-substrate review browser (Grok/Gemini/Copilot reviews from solace-agent/reference/)
- Live solace chain anchor viewer

---

## Shared / cross-site

| Concern | Approach |
|---|---|
| Sister-site links | nullapi.ai header nav links to badapi.org; badapi.org footer links to nullapi.ai. Bidirectional, visible. |
| Brand consistency | Both sites share component-pattern names (`.site-header`, `.hero`, `.section`, `.pillars`, `.site-footer`) but apply different colour/font tokens per the DESIGN_SYSTEM_BRIEFING.md |
| Logo files | Two separate `/logo.jpg` files — light variant for nullapi.ai root, dark variant for badapi.org root. Single file per site, same path, replaceable by overwrite. |
| Privacy | No third-party scripts on either site. Cloudflare-fronted but no Cloudflare Analytics. No Google Fonts. No telemetry. |
| Deployment | Both via DreamHost shared hosting + Cloudflare zone. FTP from local repo files. Per nullapi/www/README.md instructions. |

---

## Build order recommendation (for Claude Design sessions)

If the operator wants a logical sequence:

1. **First session**: configure both design systems in Claude Design (System A for nullapi.ai, System B for badapi.org). Web-capture existing nullapi.ai index for inheritance.
2. **Second session**: build nullapi.ai `/about` page. Smaller, lower-risk first try. Tests the design-to-code handoff loop.
3. **Third session**: build nullapi.ai `/paper` landing. Higher complexity (links + abstract + reproducibility). Tests handoff at slightly larger scope.
4. **Fourth session**: pivot to badapi.org `/` homepage. Tests the dark-theme design system.
5. **Fifth session**: badapi.org `/contribute` page. Multi-section content; tests the page-pattern reusability.
6. **Subsequent**: badapi.org `/repo`, `/derivations`, `/notation`, `/predictions` in priority order.

Each session: design in Claude Design → export HTML/CSS → bring back to Claude Code → integrate into the right `nullapi/www/<site>/` directory → commit + push → optionally FTP to DreamHost.

---

## Integration checklist (per page Claude Design produces)

When the operator brings me an exported HTML page, I'll:

- [ ] Read the exported HTML + CSS
- [ ] Verify vanilla HTML/CSS only (no React, no Tailwind, no CDN dependencies)
- [ ] Check accessibility: semantic HTML, ARIA where needed, keyboard nav
- [ ] Confirm class names match the existing component-pattern conventions (`.site-header`, `.section`, `.pillars`, etc.)
- [ ] Match the existing style.css's CSS variable structure (`--bg`, `--text`, etc.)
- [ ] Replace any inline `<style>` or `<script>` blocks with linked external files
- [ ] Update site's `sitemap.xml` to include the new page
- [ ] Update site's `robots.txt` if any new sections need indexing or excluding
- [ ] Add `<link rel="canonical">` with the correct https://<site>/<path> URL
- [ ] Add Open Graph + Twitter meta tags
- [ ] Run `python scripts/verify_symbolic_integrity.py` (no math change expected — sanity check)
- [ ] Commit with descriptive message
- [ ] Push to `claude/debug-session-crashes-MMJwp` branch (or current working branch)
- [ ] Note to operator: "Page X ready for FTP to DreamHost. Files: A, B, C."

---

## Out-of-scope reminders

- This roadmap is for the **public-facing landing sites** only. The API infrastructure (`api.nullapi.tech` Cloudflare tunnel to Scan DGX, FastAPI, BI backend) is per `nullapi/TODO.md` and is a separate workstream.
- The **production deployment** is per `nullapi/www/README.md` FTP-to-DreamHost instructions. Claude Design produces the source files; FTP push is operator action.
- **Logos**: operator-provided JPG files at `/logo.jpg` root of each domain. Claude Design doesn't need to generate logos (operator has Grok or other tools for that).
- **Photographs / hero imagery**: defer to operator's existing image tools. Claude Design accepts uploaded images as design inputs.
