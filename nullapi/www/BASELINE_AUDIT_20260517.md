# Baseline Audit — nullapi/www State as of 2026-05-17

**Purpose:** snapshot the current state of the two static landing sites BEFORE the Claude Design migration begins. Useful for: comparing post-design exports against baseline; restoring known-good state if a Claude Design experiment goes sideways; confirming "we're starting from this, not from zero."

---

## Top-level structure

```
nullapi/www/
├── README.md                                 ← FTP deployment notes (8.0K)
├── SITEMAP.md                                ← architecture sitemap (460K, framework-level not site-level)
├── DESIGN_SYSTEM_BRIEFING.md                 ← NEW 2026-05-17, paste into Claude Design
├── PAGES_ROADMAP.md                          ← NEW 2026-05-17, what to build
├── BASELINE_AUDIT_20260517.md                ← this file
├── nullapi.ai/                               ← 80K total (LIGHT clinical theme)
│   ├── index.html                            ← 156 lines, fully built
│   ├── style.css                             ← 281 lines, full design system
│   ├── robots.txt
│   ├── sitemap.xml                           ← lists / + /security/{vulnerability-disclosure,report}
│   ├── .well-known/
│   │   └── security.txt                      ← RFC 9116 compliant, URL contact only
│   ├── assets/
│   │   └── favicon.svg                       ← fallback (primary is /logo.jpg at root)
│   └── security/
│       ├── .htaccess                         ← mod_rewrite for clean URLs + security headers
│       ├── report.php                        ← PHP form with honeypot + time-trap
│       └── vulnerability-disclosure.html     ← full disclosure policy page
└── badapi/                                   ← 36K total (DARK research theme)
    ├── index.html                            ← 155 lines, fully built
    ├── style.css                             ← 195 lines, dark theme tokens set
    ├── robots.txt
    ├── sitemap.xml
    └── assets/
        └── favicon.svg                       ← fallback
```

**Total**: 13 files committed across two sites + supporting docs.

---

## nullapi.ai — Light / Clinical Theme

### CSS Design System (style.css, lines 7-31)

```css
:root {
  --bg: #ffffff;
  --bg-soft: #fafafa;
  --text: #111111;
  --text-muted: #555555;
  --text-faint: #777777;
  --accent: #374151;            /* graphite */
  --accent-strong: #111827;     /* deeper graphite for hover */
  --hairline: #e5e5e5;
  --hairline-strong: #d4d4d4;

  --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  --content-max: 720px;
  --container-max: 1080px;

  --space-xs: 0.5rem;
  --space-sm: 1rem;
  --space-md: 2rem;
  --space-lg: 4rem;
  --space-xl: 6rem;

  --radius: 4px;
}
```

### Component sections in style.css

| Comment marker | Lines | Pattern |
|---|---|---|
| `/* Header */` | 89-111 | `.site-header`, `.brand`, `.brand-logo`, `.site-nav` |
| `/* Hero */` | 112-131 | `.hero`, `.lede`, `.anchor-line` |
| `/* Sections */` | 132-136 | `.section`, `.section-light` |
| `/* Pillars */` | 137-170 | `.pillars` (CSS counter-based numbering, 3-column grid >= 768px) |
| `/* Footer */` | 171-180 | `.site-footer`, `.footer-line`, `.footer-meta`, `.footer-fineprint` |
| `/* Mobile refinements */` | 181-188 | `@media (max-width: 640px)` overrides |
| `/* Forms (security report form) */` | 189-277 | `.form-group`, `.submit-button`, `.honeypot-field`, `.banner-*` |
| `/* Reduced-motion */` | 278-281 | `@media (prefers-reduced-motion: reduce)` |

### Pages live

| URL | Backed by | Status |
|---|---|---|
| `/` | `index.html` | Built, 156 lines |
| `/.well-known/security.txt` | `security.txt` | RFC 9116 compliant |
| `/security/vulnerability-disclosure` | `security/vulnerability-disclosure.html` (via `.htaccess` rewrite) | Full policy: scope, how-to-report, response expectations, safe harbour, coordinated disclosure, out-of-scope, recognition, RFC reference |
| `/security/report` | `security/report.php` (via `.htaccess` rewrite) | Server-side PHP form, mail() to `security@nullapi.ai`, honeypot + time-trap |

### Voice / discipline confirmed

- Tone: clinical, professional, hedged where framing requires
- No telemetry, no third-party scripts, no Google Fonts
- Footer attribution: "Built with discipline, hedged where the framing layer needs it"
- Accessible: semantic HTML, ARIA labels on nav + form, focus-visible styles, prefers-reduced-motion respected
- No JavaScript at all on the static pages (the PHP form's anti-spam logic is server-side)

---

## badapi.org — Dark / Research Theme

### CSS Design System (style.css, lines 7-31)

```css
:root {
  --bg: #0a0a0a;
  --bg-soft: #0f1419;
  --text: #f8fafc;
  --text-muted: #cbd5e1;
  --text-faint: #94a3b8;
  --accent: #22d3ee;            /* cyan to match logo */
  --accent-strong: #67e8f9;     /* lighter cyan for hover */
  --hairline: #1f2937;
  --hairline-strong: #334155;

  --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  /* same spacing + radius tokens as nullapi.ai */
}
```

**Note**: same font stack as nullapi.ai. The DESIGN_SYSTEM_BRIEFING.md initially proposed monospace headings for the research register — that's a CHANGE from the current state, not what's currently shipped. If the operator wants to keep the existing system-ui sans headings on badapi.org, the briefing's "monospace headings" proposal should be skipped; if they want to upgrade to mono headings for visual differentiation, that's a Claude Design design-system decision to make in the first session.

### Pages live

| URL | Backed by | Status |
|---|---|---|
| `/` | `index.html` | **BUILT, 155 lines** — not a placeholder as PAGES_ROADMAP.md initially said. Has header + hero ("The geometric architecture, open for inspection") + nav linking to #what, #pillars, #hedges, and nullapi.ai sister site |
| Other pages | not yet | All planned pages from PAGES_ROADMAP.md need building |

### Content match

The badapi.org homepage already uses the same component-pattern class names as nullapi.ai (`.site-header`, `.hero`, `.lede`, `.anchor-line`, `.container`). Theme inversion is achieved via the `--bg`, `--text`, `--accent` CSS variable swap — not by writing different HTML. This is the correct discipline; the briefing's emphasis on "shared component patterns, different theme tokens" matches what's been built.

---

## Corrections to my prep docs (today's writing)

The two prep docs I wrote earlier this session need small fixes after reading the actual files:

### DESIGN_SYSTEM_BRIEFING.md corrections

- **badapi colour values were wrong**: I proposed `--bg: #000000`, `--accent: #00d4d4`. Actual values: `--bg: #0a0a0a`, `--bg-soft: #0f1419`, `--accent: #22d3ee`, `--accent-strong: #67e8f9`. Fixing.
- **badapi typography**: I proposed monospace headings. Current shipped state uses the same system-ui sans as nullapi.ai. That's a design-decision-to-make in the first Claude Design session, not a documented preference. Fixing the briefing to reflect this as "operator's call: keep sans headings or switch to mono for visual differentiation."

### PAGES_ROADMAP.md corrections

- **badapi `/` (homepage) status was wrong**: I labelled it PLACEHOLDER. It's BUILT at 155 lines. Fixing to "EXISTS but may want refresh / polish."
- The other badapi pages (/repo, /contribute, /derivations, /notation, /predictions) genuinely don't exist yet. Those remain as planned.

These fixes go into the next commit alongside this audit.

---

## Cloudflare + Deployment posture (per nullapi/TODO.md)

Both sites:
- Owned domains (nullapi.ai expires 2028-02, badapi.org TBD)
- Cloudflare zone active (full TLS strict mode)
- DreamHost shared hosting active for static files
- IPv6 redirect needs manual toggle off (per nullapi/TODO.md Cloudflare config note)
- FTP upload pattern per `nullapi/www/README.md`

Deployment is NOT in this audit's scope; both sites need FTP push when operator is ready. The static files are committed to the repo for git-as-source-of-truth.

---

## Site sitemaps (current state)

**nullapi.ai/sitemap.xml** lists:
- https://nullapi.ai/
- https://nullapi.ai/security/vulnerability-disclosure
- https://nullapi.ai/security/report

**badapi/sitemap.xml**: lists `/` only.

When new pages added per PAGES_ROADMAP.md, sitemaps must be updated.

---

## Reproducibility check on baseline files

To verify the current state is what this audit describes:

```bash
cd ~/BRT
wc -l nullapi/www/nullapi.ai/index.html nullapi/www/nullapi.ai/style.css \
      nullapi/www/badapi/index.html nullapi/www/badapi/style.css
# Expected:
#   156 nullapi.ai/index.html
#   281 nullapi.ai/style.css
#   155 badapi/index.html
#   195 badapi/style.css
#   787 total

ls nullapi/www/nullapi.ai/security/
# Expected: .htaccess  report.php  vulnerability-disclosure.html

ls nullapi/www/nullapi.ai/.well-known/
# Expected: security.txt
```

---

## What Claude Design inherits

When the first Claude Design session begins:

1. **Web-capture** can pull the existing rendered pages (https://nullapi.ai/, https://badapi.org/) IF they're deployed at FTP time. Otherwise, capture from local preview (`python -m http.server 8000` in the relevant directory).
2. **Design system seed**: paste DESIGN_SYSTEM_BRIEFING.md content into Claude Design's design-system setup prompt.
3. **Files to upload as context** (optional, if Claude Design accepts file uploads in the design-system step):
   - `nullapi/www/nullapi.ai/style.css` (the canonical CSS reference)
   - `nullapi/www/nullapi.ai/index.html` (the canonical structural reference)
   - `nullapi/www/badapi/style.css` (the dark-theme variant)
4. **Confirm matching**: first prototype Claude Design produces should visually match the existing index.html files. If it doesn't, the design system was configured wrong — adjust before continuing.

Once a design system in Claude Design produces output that matches the baseline, the operator can build new pages confidently knowing they'll integrate cleanly with the existing live sites.
