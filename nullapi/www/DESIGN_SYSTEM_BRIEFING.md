# Design System Briefing for Claude Design

**Purpose:** copy-paste this document into Claude Design's "Set up design system" prompt so the tool inherits the existing nullapi/badapi visual discipline. Saves re-describing the design language in every chat.

**Two design systems to set up** — one per domain. Each follows the same structural-discipline; the difference is the colour palette + register.

---

## Universal Discipline (applies to BOTH systems)

- **Output format**: vanilla HTML + CSS only. No JavaScript framework (React, Vue, Svelte). No CSS framework (Tailwind, Bootstrap). No build step. No CDN dependencies. The exported file must run as-is from a static HTTP server.
- **JS allowance**: zero or one tiny function. Avoid entirely if possible. Forms use PHP backends (see `nullapi/www/nullapi.ai/security/report.php` for the existing PHP pattern).
- **Accessibility**: semantic HTML (`<header>`, `<nav>`, `<main>`, `<section>`, `<footer>`, `<article>`, headings hierarchy). Keyboard navigation supported. Visible focus states. Skip-to-content links if any nav is present. Colour contrast WCAG AA minimum.
- **No telemetry**: no analytics scripts, no tracking pixels, no third-party cookies, no Google Fonts (use system fonts), no font-loading services.
- **No fixed widths**: max-width containers with `width: 100%` for responsiveness.
- **Mobile-first**: responsive breakpoints at 640px and 768px.
- **Reduced-motion respect**: `@media (prefers-reduced-motion: reduce) { * { transition: none !important; animation: none !important; } }`
- **Footer**: every page includes the standard footer (see component patterns below).
- **Single CSS file per site**: no per-page stylesheets. Shared `style.css` at the site root.

---

## System A — `nullapi.ai` (light / clinical theme)

**Register**: professional / commercial / regulator-facing. The verification layer the framework offers paying customers.

**Colours (CSS variables, named in the existing `style.css`):**

```css
--bg: #ffffff;             /* page background, near-pure white */
--bg-soft: #fafafa;        /* section-light variant background */
--text: #111111;           /* primary text, near-black */
--text-muted: #555555;     /* secondary text, body copy */
--text-faint: #777777;     /* tertiary, captions, fine print */
--accent: #374151;         /* graphite — links, accents */
--accent-strong: #111827;  /* deeper graphite — hover, emphasis */
--hairline: #e5e5e5;       /* subtle borders */
--hairline-strong: #d4d4d4;
```

**Typography:**

```css
--font-sans: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
--font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
```

Body 16px / 1.6 line-height. Headings: h1 clamp(1.75rem, 4vw, 2.5rem) at line-height 1.2; h2 clamp(1.5rem, 3vw, 1.875rem); h3 1.125rem. Letter-spacing -0.01em on headings. Font-weight 600 for headings, 400 body.

**Layout tokens:**

```css
--content-max: 720px;   /* prose column */
--container-max: 1080px; /* page-width cap */
--space-xs: 0.5rem;
--space-sm: 1rem;
--space-md: 2rem;
--space-lg: 4rem;
--space-xl: 6rem;
--radius: 4px;
```

**Logo + favicon**: single `/logo.jpg` file at the domain root, served by the HTML as both `<img>` header brand mark (140×40 displayed, 280×80 source for Retina) and `<link rel="icon" type="image/jpeg" href="/logo.jpg">`. Replacing the logo = single file overwrite, both update.

**Voice / tone**: clinical, professional, honest hedging. "Anchored confidence with receipts. No hype." Bounded discipline ("the math survives the hedge; the framing usually needed one in the first place"). Avoid: marketing speak, capitalised superlatives, emoji.

---

## System B — `badapi.org` (dark / research theme)

**Register**: open-source / research / community / developer-facing. Where the framework's actual code + derivations live.

**Colours (actual values from existing `badapi/style.css:7-31` — matched to user-provided cyan dark logo):**

```css
--bg: #0a0a0a;              /* near-black page background */
--bg-soft: #0f1419;         /* section variant background */
--text: #f8fafc;            /* near-white primary text */
--text-muted: #cbd5e1;      /* body copy */
--text-faint: #94a3b8;      /* fine print */
--accent: #22d3ee;          /* cyan — matches logo */
--accent-strong: #67e8f9;   /* lighter cyan — hover */
--hairline: #1f2937;
--hairline-strong: #334155;
```

**Typography (current shipped state):**

Same font stack as nullapi.ai — `system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif` for everything. **Open design decision** for the first Claude Design session: keep system-ui throughout for visual continuity, OR switch headings to `ui-monospace` for stronger research-developer register. The current shipped badapi.org uses sans throughout; switching is a deliberate change, not a fix.

Body 16px / 1.6 line-height (same as nullapi). Headings + spacing tokens identical to nullapi system.

**Layout tokens**: same as nullapi.ai system. Identical spatial discipline.

**Logo + favicon**: cyan slashed-zero glyph on the dark background. Same single-file pattern as nullapi.ai (`/logo.jpg` at the domain root).

**Voice / tone**: technical, direct, code-forward. "Show the code." Less hedging in the architectural register (more confident about WHAT'S BUILT, still hedged about WHAT'S CLAIMED). Welcoming to contributors, hostile to hype.

---

## Component Patterns (shared structure, theme-themed)

These already exist in the nullapi.ai `style.css` and should be reproduced in Claude Design's design system. Same class names → same CSS structure across both sites; only the colour values + font choices change.

### Header

```html
<header class="site-header">
  <div class="container">
    <a class="brand" href="/" aria-label="<site> home">
      <img src="/logo.jpg" alt="<site>" class="brand-logo" width="140" height="40">
    </a>
    <nav class="site-nav" aria-label="Primary">
      <a href="#what">What this is</a>
      <a href="#byom">How it works</a>
      <a href="#hedges">Honest hedges</a>
      <a href="<sister-site>" rel="external">sister project</a>
    </nav>
  </div>
</header>
```

### Hero

```html
<main>
  <section class="hero" aria-labelledby="hero-heading">
    <div class="container">
      <h1 id="hero-heading">The headline.</h1>
      <p class="lede">The supporting paragraph (max 640px wide).</p>
      <p class="anchor-line">Italic, faint, the framework's tagline.</p>
    </div>
  </section>
```

### Section

```html
  <section id="anchor" class="section" aria-labelledby="<id>-heading">
    <div class="container content-column">
      <h2 id="<id>-heading">Section title</h2>
      <p>Body content (max 720px wide).</p>
    </div>
  </section>

  <section class="section section-light" aria-labelledby="...">
    <!-- alternating .section-light gives the soft-grey banded background -->
  </section>
```

### Pillars (3-column on desktop, stacked mobile)

```html
  <section class="section" aria-labelledby="pillars-heading">
    <div class="container">
      <h2 id="pillars-heading">Section title</h2>
      <ol class="pillars">
        <li>
          <h3>Pillar 1</h3>
          <p>Content (auto-numbered via CSS counter "01", "02", "03").</p>
        </li>
        <li>...</li>
        <li>...</li>
      </ol>
    </div>
  </section>
```

### Footer

```html
  </main>

  <footer class="site-footer">
    <div class="container">
      <p class="footer-line">Site tagline.</p>
      <p class="footer-meta">
        Sister project link · ORCID 0009-0004-8489-0449.
      </p>
      <p class="footer-meta">
        Powered by BI — open source, removable, voluntary attribution.
      </p>
      <p class="footer-meta footer-fineprint">
        © 2026 NullAPI. Built with discipline, hedged where the framing layer needs it.
      </p>
    </div>
  </footer>
</body>
</html>
```

### Forms (when needed — see `report.php` for the working example)

```html
<form method="POST" action="/path/to/handler.php" novalidate>
  <input type="hidden" name="form_time" value="<?= time() ?>">
  <div class="honeypot-field" aria-hidden="true">
    <label for="website">Website (leave blank)</label>
    <input type="text" id="website" name="website" tabindex="-1" autocomplete="off">
  </div>
  <div class="form-group">
    <label for="field">Field label<span class="required">*</span></label>
    <input type="text" id="field" name="field" required>
    <span class="hint">Helper text.</span>
  </div>
  <button type="submit" class="submit-button">Submit</button>
</form>
```

### Banners (notices, errors, success)

```html
<div class="banner banner-success">
  <h2>Success heading</h2>
  <p>Body content.</p>
</div>
```

---

## Instructions for Claude Design

When prompted in Claude Design's design-system setup:

1. **Paste this entire briefing** as the design-system context.
2. **Explicitly state**: "Output format MUST be vanilla HTML + CSS only — no React, no Tailwind, no JavaScript framework, no build step, no CDN dependencies."
3. **Web-capture** the existing live site (https://nullapi.ai once deployed) to inherit the actual rendered style.
4. **Create two design systems**: System A (light/clinical for nullapi.ai), System B (dark/research for badapi.org). Same component patterns; different colour palettes + font weights.
5. **First test prototype**: try the existing index.html as a starting point. If Claude Design's regenerated version matches the original visually, the design system is configured correctly.

---

## Reference files (already in the repo)

| Path | Purpose |
|---|---|
| `nullapi/www/nullapi.ai/index.html` | Reference structure for both sites (156 lines) |
| `nullapi/www/nullapi.ai/style.css` | Reference CSS (281 lines, fully commented) |
| `nullapi/www/nullapi.ai/security/vulnerability-disclosure.html` | Multi-section page pattern |
| `nullapi/www/nullapi.ai/security/report.php` | Form pattern (PHP backend) |
| `nullapi/www/README.md` | FTP deployment instructions |

When in doubt: read the existing files and replicate the patterns. The discipline is already encoded; Claude Design's job is to extend it consistently, not replace it.
