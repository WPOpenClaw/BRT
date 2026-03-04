# Contributing to Bounded Resonance Theory (BRT)

Thank you for your interest in contributing to **Bounded Resonance Theory (BRT)**.
This project combines theoretical physics, cosmology, emergence theory, and reproducible computational tools.
Contributions of all kinds are welcome --- from code improvements to documentation, data analysis, and theoretical discussion.

---

## Project Philosophy

BRT is built on three principles:

1. **Minimalism** --- The framework uses only three primitives (R, C, ΔS) and avoids unnecessary complexity.
2. **Reproducibility** --- All results must be backed by open data and open-source code.
3. **Scientific Integrity** --- Claims must be testable, falsifiable, and grounded in transparent methodology.

Contributions should follow these principles.

---

## How to Contribute

### 1. Fork the repository

Click "Fork" in the top-right corner of the GitHub page.

### 2. Create a feature branch

```bash
git checkout -b feature/my-improvement
```

### 3. Make your changes

Please ensure:

- Code is clean and typed (TypeScript)
- Functions are documented where non-obvious
- UI components follow the existing structure (shadcn/ui + Radix UI patterns)
- Mathematical expressions match the LaTeX manuscript
- New parameters are added to `ParameterContext.tsx`

### 4. Run the development server

```bash
npm install
npm run dev
```

The app runs at `http://localhost:3000`. Verify your changes in the browser.

### 5. Type-check before submitting

```bash
npx tsc --noEmit
```

Ensure zero TypeScript errors.

### 6. Submit a Pull Request

Include:

- A clear description of the change
- Any relevant equations, plots, or reasoning
- Links to datasets if applicable

---

## Repository Structure

```
BRT/
├── src/
│   ├── main.tsx                    # React DOM entry point
│   ├── index.css                   # Tailwind v4 theme
│   ├── App.tsx                     # Main app (21 tabs, 6 groups)
│   ├── components/
│   │   ├── tabs/                   # Tab components (one per domain)
│   │   └── ui/                     # Reusable UI (shadcn/ui style)
│   ├── contexts/
│   │   └── ParameterContext.tsx     # Global parameter state
│   ├── data/
│   │   ├── datasets.ts             # Hardcoded datasets from paper
│   │   ├── latex-source.ts         # LaTeX source for Paper tab
│   │   └── sources.ts              # Data source metadata
│   ├── utils/
│   │   ├── calculations.ts         # BRT calculation engine
│   │   └── advancedCalculations.ts # Regression, FFT
│   └── lib/
│       └── utils.ts                # Tailwind class merger
├── server/
│   └── api.ts                      # Express API (port 3001)
├── public/                         # Static assets (PDF)
├── paper/                          # LaTeX sources and compiled PDFs
├── docs/                           # Project documentation
└── data/external/                  # Observational datasets
```

Please place new files in the appropriate directory.

---

## Testing and Reproducibility

Before submitting a PR:

- Ensure the dev server builds with zero TypeScript errors (`npx tsc --noEmit`)
- Run `npm run build` to verify production build succeeds
- Verify numerical outputs against the LaTeX equations
- Confirm ΔS(z), Cₑ, Φ_hybrid, and metric expressions match the manuscript
- Run any simulations you modify (Collapse, 3D Black Hole, Bio Sandbox, Quantum Sim)

---

## Style Guidelines

### Code

- TypeScript (strict types preferred)
- Functional React components with hooks
- Keep parameter definitions in `ParameterContext`
- Avoid magic numbers --- document constants
- Use Recharts for data visualisation
- Use KaTeX (react-katex) for equation rendering

### LaTeX

- Use standard packages only (arXiv-safe)
- Keep figures in TikZ/pgfplots
- Ensure equations match the calculation engine in `src/utils/calculations.ts`

### UI

- Follow existing dark theme (slate/indigo palette)
- Use `text-base` for description text, `text-xl` for card titles
- Use shadcn/ui card, badge, table, and slider components
- Include `GuidedDemo` wrapper with `ParamSlider` controls for interactive tabs
- Include `DataSourceBadge` and `ChartTypeBadge` on charts

---

## Scientific Contributions

If you are contributing:

- new derivations
- new empirical tests
- new predictions
- new simulations

Please include:

- a short explanation of the method
- references to public datasets
- reproducible code
- a comparison to existing BRT results

---

## Code of Conduct

Be respectful, constructive, and collaborative.
This project welcomes contributors from all backgrounds and disciplines.

---

## Contact

For major contributions or theoretical discussions, please contact:

**Stu Art**
ORCID: 0009-0004-8489-0449
Email: revdrstu@outlook.com
