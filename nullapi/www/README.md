# nullapi/www — static landing pages for nullapi.ai + badapi.org

Two single-page static landing sites, vanilla HTML + CSS, no build
step, no JS dependency. Designed for direct FTP upload to DreamHost
shared hosting (same account hosts both domains; same Cloudflare
zone fronts both).

## Layout

```
nullapi/www/
├── README.md                              ← this file
├── nullapi.ai/                            ← LIGHT clinical theme
│   ├── index.html                         ← references /logo.jpg in root (both header logo + favicon)
│   ├── style.css
│   ├── robots.txt
│   ├── sitemap.xml
│   └── assets/                            ← optional alternative; SVG favicon kept as fallback
│       └── favicon.svg
└── badapi/                                ← DARK research theme (uploads to badapi.org)
    ├── index.html                         ← references /logo.jpg in root
    ├── style.css
    ├── robots.txt
    ├── sitemap.xml
    └── assets/                            ← optional alternative
        └── favicon.svg
```

**Upload pattern**: all files go flat into the domain's DreamHost
document root. `logo.jpg` goes in the same root as `index.html`
(not in a subdirectory) — the HTML references `/logo.jpg` so the
browser fetches it from the root path. Same file serves as both
the header logo (via `<img>`) and the browser-tab favicon (via
`<link rel="icon">`). Replacing the logo later is a single file
overwrite — both header and favicon update from the same source.

## User actions before upload

1. **Upload `logo.jpg` to the domain's document root** alongside
   `index.html`.
   - `nullapi.ai` document root → `logo.jpg` (white-background
     minimalist mark — the dark branching glyph on white)
   - `badapi.org` document root → `logo.jpg` (dark-background
     cyan mark — the slashed-zero on circuit-board black)
   - HTML references `/logo.jpg` directly for both the header logo
     and the browser-tab favicon. One file, two roles.
   - Recommended dimensions: 280×80 (2× the 140×40 displayed size
     for Retina). Square crops also work — they become both a
     header brand mark and a favicon. JPG is fine; PNG with
     transparency works too if you rename the file to `logo.png`
     and update the two `<img src>` and three `<link rel="icon">`
     references in `index.html`.

2. **Replacing the logo later** is a single file overwrite via
   FTP — no HTML edit needed. Both header logo and browser-tab
   favicon update from the same source file.

## Cloudflare configuration (manual, in dashboard)

For BOTH zones (nullapi.ai + badapi.org):

1. **Toggle off IPv6 redirect** (currently enabled on at least the
   nullapi.ai zone — disable so the page serves cleanly).
   - Cloudflare dashboard → zone → Network → "Pseudo IPv4" or
     "IPv6 Compatibility" → off.
2. **Confirm SSL/TLS mode is "Full (Strict)"**.
   - Cloudflare dashboard → zone → SSL/TLS → Overview → set to Full
     (Strict).
3. **Confirm DNS A record for `@` points at DreamHost IP**.
   - Cloudflare dashboard → zone → DNS → verify root A-record.
4. **(Recommended) Always Use HTTPS** + **Auto Minify HTML/CSS** on.

## DreamHost FTP upload

Same shared account hosts both domains. Each domain has its own
document root in DreamHost.

For `nullapi.ai`:

```
Local:   nullapi/www/nullapi.ai/*
Remote:  ~/nullapi.ai/  (or whatever DreamHost shows as the
                          document root for nullapi.ai)
```

Upload the entire contents of `nullapi/www/nullapi.ai/` (the
`index.html`, `style.css`, `robots.txt`, `sitemap.xml`, and the
`assets/` directory). **This replaces the existing WordPress
installation at `nullapi.ai`** — recommend backing up the
WordPress install first via the DreamHost panel if any content
might be needed later.

For `badapi.org`:

```
Local:   nullapi/www/badapi/*
Remote:  ~/badapi.org/  (or whatever DreamHost shows as the
                          document root for badapi.org)
```

Upload the entire contents of `nullapi/www/badapi/` similarly.

## Email-address creation

While you're in the DreamHost panel for the FTP upload, the
recommended `info@` mailbox creation can be done in the same
session. The HTML does not currently include a mailto link in the
footer — once the email is created, add the line back to the
footer's `.footer-meta` element if desired:

```html
<a href="mailto:info@nullapi.ai">info@nullapi.ai</a>
```

(Same pattern for badapi.org.)

## Smoke test (after upload)

```
curl -I https://nullapi.ai/        # → 200 OK + text/html
curl -I https://badapi.org/        # → 200 OK + text/html
curl -sS https://nullapi.ai/ | head -10
curl -sS https://badapi.org/ | head -10
```

In a browser:

- Both pages load over HTTPS without certificate warnings.
- Theme correct per site (light for nullapi, dark for badapi).
- Logo loads (or shows alt text if logo.png hasn't been uploaded yet).
- Mobile responsive at 375 / 768 / 1280 widths (browser dev tools).
- Lighthouse: Performance 90+, Accessibility 90+ (vanilla CSS +
  semantic HTML should clear easily).

## What this does NOT include (deferred)

- Contact forms (no backend; mailto link is the v1 ceiling).
- The React platform at `drift.nullapi.ai` / `app.nullapi.ai`
  (separate build, behind Cloudflare Tunnel to DGX, post-DGX
  provisioning).
- Multi-page navigation (anchored sections only for v1).
- Analytics / tracking / cookies.
- JSON-LD structured data + full Open Graph metadata (basic OG
  tags included; richer SEO meta is v1.5).
- Multi-language translations (English only for v1).

## Editing in future sessions

The HTML and CSS are direct-edit files. To change copy or styling,
edit the files in this directory and re-upload via FTP. There is no
build step, no compile, no framework rebuild — what's in the file
is what serves.

Source documents that copy is distilled from (for register
consistency in future edits):

- `docs/BI_LAUNCH_COMMUNICATION_REGISTER.md`
- `docs/BI_BRING_YOUR_OWN.md`
- `docs/BI_BEFORE_VS_NOW.md`
- `docs/BRAND_ARCHITECTURE_NULLAPI_BADAPI_SOLACE.md`
- `docs/BI_AUDIT_CHAIN_ARCHITECTURE.md`

## Status

EXPLORATORY v1. Two static landing pages ready for FTP. Tested
locally via `file://` browser load; not yet tested live on
DreamHost (deployment is the user's manual step).
