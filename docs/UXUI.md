# UX/UI Improvement Plan

BRT Explorer frontend polish and bug fixes.
Last updated: 2026-03-08

---

## Critical Bugs

### 1. Black Hole Visualizer broken
- **Tab:** 3D Black Hole (`blackhole`)
- **File:** `src/components/tabs/BlackHoleVisualizerTab.tsx`
- **Status:** Not rendering / non-functional
- **Priority:** HIGH — fix or temporarily disable

### 2. 3D label orientation (all Three.js scenes)
- **Problem:** `<Text>` labels in Three.js scenes are fixed in world space. When the user rotates the camera with OrbitControls, labels face away and disappear.
- **Affected files:** `BlackHoleVisualizerTab.tsx` (InfoLabels), `GenesisGeometryTab.tsx` (all `<Text>` elements)
- **Fix:** Use `@react-three/drei` `Billboard` wrapper or `<Text>` with `billboard` prop so labels always face the camera regardless of rotation.

### 3. Cinematic overlay text overlaps scene content
- **Problem:** When Play is pressed on Genesis Geometry, the overlay title/subtitle renders at `justify-end pb-16` (bottom of frame) and can overlap 3D labels or other HUD text.
- **File:** `GenesisGeometryTab.tsx` lines 502-515
- **Fix:** Move cinematic overlay text to the **top** of the frame where there is unused space. Use `justify-start pt-6` instead of `justify-end pb-16`. Reserve the top strip for BRT-related dynamic information (act name, sigma values, ΔS readout) during playback.

---

## Black Hole Visualizer — Upgrade Plan

The Genesis Geometry tab's play/record cinematic system made a strong impression. The Black Hole visualizer should get the same treatment:

### Phase 1: Fix and restore
- Debug and fix the current rendering failure
- Verify Three.js scene initializes correctly with current dependencies

### Phase 2: Add cinematic playback
- Port the `CinematicController` + `startCanvasRecording` pattern from Genesis Geometry
- Design a cinematic sequence: zoom into core, sweep ΔS from 0→saturation, show singularity prevention, pull back to full structure
- Add Play / Record buttons matching Genesis Geometry's UI

### Phase 3: Improve label system
- Replace fixed `<Text>` with billboard-mode labels that always face camera
- Move dynamic values (ΔS, T^c, C_e) to an HTML overlay HUD (top of canvas frame) rather than in-scene Text — this prevents them from rotating away and allows proper formatting
- During cinematic playback, use the top strip for act titles and live BRT values

---

## Quick Wins (< 1 hour each)

### 4. URL hash routing
- **Current:** Tab state is `useState` only — refresh or share always lands on Home
- **Fix:** Sync `activeTab` with `window.location.hash` (`#cosmology`, `#qgp`). Read hash on mount, update on tab change. Enables bookmarking and link sharing.
- **File:** `App.tsx`

### 5. Loading skeletons
- **Current:** Suspense fallback is plain text: `"Loading..."`
- **Fix:** Create a `TabSkeleton` component with pulsing card placeholders matching the typical tab layout. Prevents layout shift on lazy load.
- **File:** `App.tsx` line 210

### 6. Chart subtitle spacing (DONE)
- **Fixed:** `mb-2` → `mb-4` on grey `<h4>` chart subtitles across 7 tab files.
- **Commit:** `4efa7ec`

---

## Medium Effort

### 7. Custom chart tooltips
- **Current:** Default Recharts tooltips — white background, generic styling, no units
- **Fix:** Custom tooltip component with slate-900 background, proper units (Mpc, eV, z), formatted numbers. Apply globally via a shared `BRTTooltip` component.
- **Files:** All tabs using Recharts (CosmologyTab, GalaxiesTab, QGPTab, ConstraintsTab, etc.)

### 8. Mobile navigation
- **Current:** Two-level tab bar (6 group buttons + sub-tabs) overflows on small screens
- **Fix:** Add `overflow-x-auto` with scroll snap on the sub-tab row. On mobile (`< md`), collapse group buttons to icons only or use a dropdown.
- **File:** `App.tsx` lines 166-204

### 9. Sticky parameter panel
- **Current:** Sliders on Cosmology/Galaxies tabs scroll out of view
- **Fix:** Wrap the GuidedDemo/ParamSlider section in a collapsible sticky panel or move to a floating sidebar. Users should be able to tweak parameters while viewing charts further down the page.

### 10. Live/fallback data indicator
- **Current:** `usePipelineResult` hook returns `source: 'live' | 'fallback'` but the UI never shows which is active
- **Fix:** Add a small badge in card headers showing data source. "Live" (green) vs "Cached" (amber) with timestamp.

### 11. Responsive grid breakpoints
- **Current:** HomeTab primitives grid jumps 1→3 columns (`grid-cols-1 md:grid-cols-3`)
- **Fix:** Add intermediate breakpoint: `grid-cols-1 md:grid-cols-2 lg:grid-cols-3`
- **File:** `HomeTab.tsx` line 52

---

## Larger Improvements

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

## Cinematic System — General Notes

The Genesis Geometry cinematic (play/record) is the standout feature of the frontend. Principles to apply when extending it to other 3D tabs:

1. **Labels as HTML overlays, not in-scene Text** — HTML overlays stay readable at any camera angle and support proper typography. Reserve in-scene Text for labels that are spatially meaningful (e.g., axis markers).
2. **Top strip for dynamic info** — Keep the top ~60px of the canvas frame for BRT readouts (ΔS, sigma, act name). Bottom for cinematic narration only if needed.
3. **Play/Record as standard controls** — Every 3D tab should have consistent play/record buttons in the same position.
4. **Camera keyframes** — Define cinematic camera paths as keyframe arrays. The CinematicController pattern from Genesis Geometry is the template.
