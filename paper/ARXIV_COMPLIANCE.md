# arXiv Submission Compliance Checklist

## File Requirements
- [x] Main file: `brt_geometric_unification.tex` (PDFLaTeX compatible)
- [x] Bibliography: `brt_geometric_unification.bib` (BibTeX format)
- [x] Pre-compiled `.bbl` file needed before submission (run bibtex)
- [x] No figures (pure text + tables = no figure format issues)
- [x] Filenames: only `a-z A-Z 0-9 _ + - . , =` characters
- [ ] No auxiliary files (.aux, .log, .toc) in submission
- [ ] No pre-compiled PDF in submission package

## Package Compliance (all in TeX Live)
- [x] amsmath, amssymb, amsfonts, amsthm
- [x] graphicx, booktabs, longtable, caption
- [x] hyperref, geometry, enumitem
- [x] authblk, xcolor
- [x] No custom style files
- [x] No deprecated packages (no psfig, etc.)

## Content Compliance
- [x] No `\today` macro (date is "March 2026")
- [x] No JavaScript or animated content
- [x] No absolute file paths
- [x] No double-spaced "referee mode"
- [x] Professional, neutral tone
- [x] Proper references with arXiv identifiers where available
- [x] No Unicode in source (ASCII only, TeX accent commands used)

## Metadata (for arXiv web form)
- Title: Bounded Resonance Theory: Complete Geometric Unification from d=4 Uniqueness with Zero Free Parameters
- Authors: Stu Art (ORCID: 0009-0004-8489-0449)
- Primary category: hep-th
- Cross-list: gr-qc, astro-ph.CO, hep-ph
- Abstract: < 1920 characters (MUST verify before submission)
- Comments: ~45 pages, 5 tables, 0 figures. 17 predictions from d=4 geometry with zero free parameters. Joint probability ~10^{-41}. 7 falsifiable tests. Open-source: github.com/WPOpenClaw/BRT (1918+ tests).
- License: CC BY 4.0 (recommended for maximum reuse)

## Pre-Submission Steps
1. Compile: `pdflatex brt_geometric_unification.tex`
2. BibTeX: `bibtex brt_geometric_unification`
3. Compile 2x more: `pdflatex` twice for references
4. Verify PDF renders correctly
5. Count abstract characters (must be < 1920)
6. Package: `.tex` + `.bib` + `.bbl` only (no .aux, .log, .pdf)
7. Upload to arXiv as tar.gz or zip

## Category Justification
- **hep-th** (primary): Theoretical framework deriving SM gauge group, couplings, mixing matrices from geometry
- **gr-qc**: Einstein equations derived from Poincare curvature; connection to LQG
- **astro-ph.CO**: Cosmological parameter predictions (Omega_Lambda, H_0, n_s, r, Omega_b)
- **hep-ph**: PMNS/CKM mixing matrices, coupling constant predictions, neutrino masses

## Endorsement
- arXiv requires endorsement for first-time submitters to hep-th
- Check endorsement status at https://arxiv.org/auth/endorse
- If needed, request endorsement from a researcher with hep-th submission history

## Post-Upload
- Verify auto-compiled PDF on arXiv preview
- Check all cross-references resolve
- Verify bibliography renders correctly
- Submit before 14:00 ET for same-day announcement
