# UX/UI Improvement Plan

BRT Explorer frontend polish and bug fixes.
Last updated: 2026-03-08

---

## Critical Bugs

### 1. Black Hole Visualizer broken
- **Tab:** 3D Black Hole (`blackhole`)
- **File:** `src/components/tabs/BlackHoleVisualizerTab.tsx`
- **Status:** Compiles and type-checks clean. Needs browser testing to diagnose runtime rendering issue. Labels upgraded to HTML overlay HUD.
- **Priority:** HIGH — needs visual debugging in browser

### 2. 3D label orientation (DONE)
- **Fixed:** All `<Text>` elements in `BlackHoleVisualizerTab.tsx` and `GenesisGeometryTab.tsx` wrapped in `<Billboard>` from `@react-three/drei`. Labels now always face the camera regardless of rotation.
- **Black hole HUD:** Dynamic values (ΔS, T^c, C_e) moved from in-scene Text to HTML overlay positioned at top-left of canvas.
- **Commit:** `e325228`

### 3. Cinematic overlay text (DONE)
- **Fixed:** Genesis Geometry overlay text moved from `justify-end pb-16` (bottom) to top strip with flexbox layout. Act/time HUD on left, cinematic title centered, no overlap with 3D content.
- **Commit:** `e325228`

---

## Black Hole Visualizer — Upgrade Plan

The Genesis Geometry tab's play/record cinematic system made a strong impression. The Black Hole visualizer should get the same treatment:

### Phase 1: Fix and restore
- Debug runtime rendering failure in browser (compiles fine)
- Verify Three.js scene initializes correctly with current dependencies

### Phase 2: Add cinematic playback
- Port the `CinematicController` + `startCanvasRecording` pattern from Genesis Geometry
- Design a cinematic sequence: zoom into core, sweep ΔS from 0→saturation, show singularity prevention, pull back to full structure
- Add Play / Record buttons matching Genesis Geometry's UI

### Phase 3: Improve label system (DONE — Phase 3 complete)
- Billboard-mode labels that always face camera ✓
- Dynamic values moved to HTML overlay HUD ✓
- Top strip reserved for cinematic playback ✓

---

## Quick Wins

### 4. URL hash routing (DONE)
- **Fixed:** Tab state synced with `window.location.hash`. Supports bookmarking (`#cosmology`), link sharing, and browser back/forward. Reads hash on mount, validates against known tab values.
- **Commit:** `e325228`

### 5. Loading skeletons (DONE)
- **Fixed:** Pulsing card placeholders with `animate-pulse` replace "Loading..." text. Layout matches typical tab structure (header card + 3-column grid).
- **Commit:** `e325228`

### 6. Chart subtitle spacing (DONE)
- **Fixed:** `mb-2` → `mb-4` on grey `<h4>` chart subtitles across 7 tab files.
- **Commit:** `4efa7ec`

---

## Medium Effort

### 7. Custom chart tooltips (DONE)
- **Fixed:** Created `BRTTooltip` component (`src/components/ui/brt-tooltip.tsx`) with slate-900 background, color swatches, and smart number formatting (exponential for very small/large, fixed-point otherwise). Applied across 19 tab files, replacing 30+ inline `contentStyle` declarations.
- **Commit:** `e325228`

### 8. Mobile navigation (DONE)
- **Fixed:** Both nav levels now have `overflow-x-auto` with hidden scrollbars via `.scrollbar-hide` CSS utility. Group buttons have `whitespace-nowrap`. Sub-tabs container has `w-max min-w-full`.
- **Commit:** `e325228`

### 9. Sticky parameter panel
- **Current:** Sliders on Cosmology/Galaxies tabs scroll out of view
- **Fix:** Wrap the GuidedDemo/ParamSlider section in a collapsible sticky panel or move to a floating sidebar. Users should be able to tweak parameters while viewing charts further down the page.

### 10. Live/fallback data indicator
- **Current:** `usePipelineResult` hook returns `source: 'live' | 'fallback'` but the UI never shows which is active
- **Fix:** Add a small badge in card headers showing data source. "Live" (green) vs "Cached" (amber) with timestamp.

### 11. Responsive grid breakpoints (DONE)
- **Fixed:** Added `md:grid-cols-2` intermediate breakpoint on HomeTab, CrossDomainTab, PaperTab, GenesisGeometryTab. Grids now go 1→2→3 columns instead of jumping 1→3.
- **Commit:** `e325228`

---

## Remaining Improvements

### 12. Tab search / quick filter
- With 25 tabs across 6 groups, a quick-filter search box in the nav would help users find content. Cmd+K / Ctrl+K pattern.

### 13. Chart export buttons
- Small PNG/SVG download icon per chart for presentations and papers. Recharts supports ref-based export.

### 14. Parameter presets with localStorage
- Save/restore custom parameter configurations across sessions. Show a visual indicator when non-default parameters are active.

### 15. Contrast audit (WCAG AA)
- Some `text-slate-400` on `bg-slate-900` combinations fail WCAG AA contrast ratio (< 4.5:1). Audit and bump to `text-slate-300` where needed.

### 16. Skip-nav link (accessibility)
- Add a hidden link at top of App.tsx, visible on keyboard focus, that jumps past all navigation to `<main>`. Standard WCAG 2.4.1 requirement.

### 17. Keyboard navigation
- Arrow keys to move between tabs within a group. Number keys or Alt+N for groups. Useful for power users exploring across domains.

---

## Cross-Browser Testing Plan

Pre-launch and paper submission readiness requires cross-browser verification. This completes the verification matrix alongside the existing cross-substrate and cross-hardware results.

### Test environment
- **OS:** Ubuntu 24.04.3 LTS (Noble Numbat)
- **Early pipeline tests** completed on this same OS — results in `public/results/`

### Browsers to test
| Browser | Engine | Status |
|---------|--------|--------|
| Firefox (Ubuntu 24.04 default) | Gecko | Pending |
| Chrome | Blink/V8 | Pending — install required |
| Edge | Blink/V8 | Pending — install required |

### Test protocol
For each browser, open dev console and test:

1. **Tab navigation** — all 25 tabs load without console errors
2. **Hash routing** — `#cosmology`, `#qgp` etc. work on refresh, back/forward
3. **Three.js scenes** — Genesis Geometry (play/record), Black Hole, Collapse render correctly
4. **Billboard labels** — rotate camera in all 3D tabs, verify labels face camera
5. **Cinematic overlay** — play Genesis Geometry, verify HUD text at top, no overlap
6. **Chart tooltips** — hover on charts across Cosmology, QGP, Constraints, verify dark theme
7. **Mobile viewport** — resize to 375px width, verify nav scrolls horizontally
8. **Loading skeletons** — hard refresh, verify pulsing placeholders appear before tab loads
9. **WebGL context** — check for any WebGL warnings/errors in console
10. **Performance** — note any janky animations or slow tab switches

### Report format
Upload results as `docs/BROWSER_TEST_REPORT.md` with:
- Browser name + version
- OS version
- Pass/fail per test item
- Console errors (screenshot or copy-paste)
- Any visual issues (screenshots)

### Why this matters
The verification architecture currently has:
- **6 AI substrates** — Python, Claude A/B/C, Grok 1/2
- **2 hardware substrates** — CPU, RTX 4080
- **Cross-browser** adds the frontend rendering layer

For paper submission, this demonstrates the system produces consistent results across:
- Different floating-point pipelines (CPU vs GPU)
- Different LLM architectures (Claude vs Grok)
- Different browser engines (Gecko vs Blink)

No reviewer can attribute results to environment-specific behavior when the same outputs converge across this matrix.

---

## Cinematic System — General Notes

The Genesis Geometry cinematic (play/record) is the standout feature of the frontend. Principles to apply when extending it to other 3D tabs:

1. **Labels as HTML overlays, not in-scene Text** — HTML overlays stay readable at any camera angle and support proper typography. Reserve in-scene Text for labels that are spatially meaningful (e.g., axis markers).
2. **Top strip for dynamic info** — Keep the top ~60px of the canvas frame for BRT readouts (ΔS, sigma, act name). Bottom for cinematic narration only if needed.
3. **Play/Record as standard controls** — Every 3D tab should have consistent play/record buttons in the same position.
4. **Camera keyframes** — Define cinematic camera paths as keyframe arrays. The CinematicController pattern from Genesis Geometry is the template.
