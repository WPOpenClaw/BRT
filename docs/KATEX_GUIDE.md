# KaTeX Math Guide — What Renders on GitHub, What Doesn't

> **Why this exists:** GitHub renders markdown math with KaTeX,
> not full LaTeX. KaTeX has a stricter allowlist than LaTeX. If
> you write a blocked macro like `\operatorname{sech}`, GitHub
> shows a red error box instead of the math. This guide is the
> reference so every chapter, paper, and doc in the repo uses
> math that actually renders.
>
> **Rule:** before committing a doc that contains math, scan it
> with `grep -n '\\\\operatorname\|\\\\DeclareMathOperator\|\\\\newcommand' <file>`.
> If the grep returns anything, fix it before pushing — or GitHub
> will display an error box to every reader.

---

## Where the math gets rendered

| Target | Renderer | Notes |
|---|---|---|
| **GitHub web** | KaTeX | Strict subset of LaTeX. This is the main audience. |
| **VS Code markdown preview** | KaTeX | Same subset as GitHub. |
| **badapi.org** (future) | KaTeX likely | Will use the same toolchain as the repo. |
| **Local markdown viewers** | Varies, often KaTeX | Stick to KaTeX to be safe. |
| **arXiv submission** | Full LaTeX (`.tex`) | Papers are rewritten in real LaTeX on submission; KaTeX limitations do not constrain arXiv. |
| **KDP paperback / Kindle** | Pre-rendered images or Unicode | Does not use markdown math at all. |

**Conclusion:** every place the `.md` files are actually read in
2026 uses KaTeX. Write for KaTeX and the math will always render.
The places that use full LaTeX (arXiv) or no LaTeX at all (KDP)
require different file formats anyway, so KaTeX-only costs us
nothing in practice.

---

## Allowed in KaTeX (use these freely)

### Functions

- `\sin` `\cos` `\tan` `\sec` `\csc` `\cot`
- `\sinh` `\cosh` `\tanh` — **but NOT `\sech` or `\csch`** (they
  are not built-in; use `\mathrm{sech}` and `\mathrm{csch}`)
- `\arcsin` `\arccos` `\arctan`
- `\log` `\ln` `\exp` `\lg`
- `\min` `\max` `\inf` `\sup` `\lim` `\liminf` `\limsup`
- `\det` `\dim` `\deg` `\ker` `\gcd` `\hom` `\Pr`

### Greek letters (full set)

- `\alpha` `\beta` `\gamma` `\delta` `\epsilon` `\varepsilon`
  `\zeta` `\eta` `\theta` `\vartheta` `\iota` `\kappa` `\lambda`
  `\mu` `\nu` `\xi` `\pi` `\varpi` `\rho` `\varrho` `\sigma`
  `\varsigma` `\tau` `\upsilon` `\phi` `\varphi` `\chi` `\psi`
  `\omega`
- Uppercase: `\Gamma` `\Delta` `\Theta` `\Lambda` `\Xi` `\Pi`
  `\Sigma` `\Upsilon` `\Phi` `\Psi` `\Omega`

### Operators and relations

- `+` `-` `\cdot` `\times` `\div` `\ast` `\star` `\circ`
- `=` `\neq` `\leq` `\geq` `\ll` `\gg` `\approx` `\equiv`
  `\sim` `\simeq` `\cong` `\propto`
- `\in` `\notin` `\subset` `\supset` `\subseteq` `\supseteq`
  `\cup` `\cap` `\setminus` `\emptyset`
- `\to` `\rightarrow` `\leftarrow` `\leftrightarrow`
  `\Rightarrow` `\Leftarrow` `\Leftrightarrow` `\mapsto`
- `\infty` `\partial` `\nabla` `\forall` `\exists`
- `\sum` `\prod` `\int` `\oint` `\bigcup` `\bigcap` `\bigoplus`

### Structures

- `\frac{a}{b}` — fractions
- `\sqrt{x}` and `\sqrt[n]{x}` — roots
- `x^{n}` `x_{i}` — super/subscripts
- `\binom{n}{k}` — binomial coefficient
- `\left( ... \right)` — auto-sized delimiters
- `\begin{matrix} ... \end{matrix}` — matrices (also `pmatrix`,
  `bmatrix`, `vmatrix`, `Vmatrix`)
- `\begin{align} ... \end{align}` — multi-line equations
- `\begin{cases} ... \end{cases}` — case distinctions

### Text inside math mode

- `\text{...}` — typeset text in normal font inside math
- `\mathrm{...}` — roman font inside math (use for operator
  names like `\mathrm{sech}`)
- `\mathbf{...}` — bold
- `\mathit{...}` — italic
- `\mathcal{...}` — calligraphic (use for sets like
  `\mathcal{L}`, `\mathcal{F}`)
- `\mathbb{...}` — blackboard bold (for `\mathbb{R}`,
  `\mathbb{Z}`, `\mathbb{N}`, `\mathbb{C}`)
- `\mathfrak{...}` — fraktur

---

## Blocked in KaTeX (do NOT use)

These produce a **red error box** on GitHub. Replace them with
the alternatives in the right column.

| Blocked macro | Why blocked | Replacement |
|---|---|---|
| `\operatorname{...}` | Not on KaTeX allowlist | `\mathrm{...}` or `\text{...}` |
| `\operatorname*{...}` | Same | `\underset{\text{...}}{\mathrm{...}}` if you need a subscript |
| `\DeclareMathOperator{...}` | Preamble command, no preamble in markdown | Inline each use as `\mathrm{...}` |
| `\newcommand{...}` | Same | Write the full expression each time |
| `\def\foo...` | Same | Write the full expression each time |
| `\renewcommand{...}` | Same | N/A |
| `\input{...}` / `\include{...}` | No file system in markdown | Inline the content |
| `\usepackage{...}` | No preamble in markdown | N/A — stick to KaTeX defaults |
| `\label{...}` / `\ref{...}` | Cross-references not supported | Use manual labelling and prose references |
| `\begin{equation}` with label | Labels not supported | Use `$$...$$` for display math without label |
| `\begin{align*}` with `\tag` | Partial support | Use `\begin{align}` without tags |

### Specific gotchas

1. **`\sech` and `\csch` are NOT built-in.** LaTeX doesn't
   define them either — that's why physicists use
   `\operatorname{sech}`. In KaTeX, use `\mathrm{sech}` instead.
   This is the most common trip in BRT math because the tanh
   identity is everywhere.

2. **`\bmod` works but `\pmod` has quirks.** Use
   `x \equiv y \pmod{n}` carefully; `x \bmod n` is simpler.

3. **`\text{}` vs `\mathrm{}`.** Use `\text{}` for normal
   English words inside math (e.g. "where"). Use `\mathrm{}`
   for operator names and acronyms that should stay upright
   (e.g. `\mathrm{sech}`, `\mathrm{BRT}`).

4. **Inline vs display math.** Inline: `$x^2$`. Display:
   `$$x^2$$` on its own line. GitHub KaTeX supports both.
   Do not use `\(...\)` or `\[...\]` — they are LaTeX syntax
   but not universally supported in GitHub markdown.

5. **The dollar sign.** Inline math is `$...$`. To write a
   literal dollar sign outside math, escape it as `\$`. Inside
   math mode, `\$` does not work — use `\text{\$}` or avoid
   the character.

---

## Audit workflow (before every doc commit)

```bash
# Find all files that could contain blocked macros
grep -rln '\\operatorname\|\\DeclareMathOperator\|\\newcommand' \
    docs/ books/ solace-agent/ 2>/dev/null

# If any files returned, fix them with:
sed -i 's/\\operatorname{\([^}]*\)}/\\mathrm{\1}/g' <file>

# Then verify the fix took effect:
grep -n '\\operatorname' <file>
# Expected: no output
```

## Known KaTeX-safe files in the repo

- `books/book2/ch01_the_activation.md` — fixed 2026-04-11
  (commit `72c0476`)
- `docs/THE_BOUNDED_ENGINEER_PAPER_katex.md` — KaTeX sibling
  of the original, created 2026-04-11

## Known files with blocked macros (originals preserved)

- `docs/THE_BOUNDED_ENGINEER_PAPER.md` — original preserved
  for comparison, has `\operatorname{sech}` instances that do
  not render on GitHub. Use the `_katex.md` sibling for
  GitHub-readable math.

---

## When to re-audit

- **After adding any new doc or chapter with math.** Grep for
  the blocked macros before committing.
- **After pulling new commits that touched docs with math.**
  Another contributor may have reintroduced a blocked macro.
- **Whenever GitHub adds a new blocked macro to KaTeX.** KaTeX
  changes its allowlist occasionally; if a previously-working
  macro starts failing, it may have been moved to the blocklist.

---

*Filed April 11 2026 after the `\operatorname{sech}` bug was
caught in Book 2 Chapter 1 while Stu was reading the chapter on
GitHub. The fix took two minutes. The guide exists so the bug
does not come back.*

*License: MIT.*
