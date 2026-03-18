---
description: React frontend rules
globs:
  - "src/**/*.tsx"
  - "src/**/*.ts"
  - "web/**/*.tsx"
  - "web/**/*.ts"
---

# Frontend Rules

React 19 + Vite 6 + TypeScript 5.8 + Tailwind v4.
32 interactive tabs in 6 groups, lazy-loaded.

- Tab components live in `src/components/tabs/` (or `web/components/tabs/` in nullapi)
- Utils in `src/utils/` are verified against Python reference values
- All calculation functions must match the Python gap script outputs exactly
- Build: `npm run build`
- Test: `npx vitest run`
- Type check: `npx tsc --noEmit`
