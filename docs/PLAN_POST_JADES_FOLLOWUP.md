# Plan: Post-JADES Follow-up Questions

## Context

JADES DR5 GOODS-S vs GOODS-N comparison (gap239) shows:
- z > 3: +18% excess in Cold Spot direction
- z > 7: +59% excess
- z > 9: +62% excess
- Excess grows with redshift — area-independent fraction test

Six follow-up questions, to be addressed methodically.

## Questions we can answer NOW (data already loaded)

### Q1: Are GOODS-S high-z galaxies more compact?

FWHM data loaded from HDU 3. If the Cold Spot region processed
first, denser environments → smaller effective radii. Compare
FWHM distributions at z > 5 between GOODS-S and GOODS-N.

**Test:** median FWHM(z > 5) GOODS-S vs GOODS-N
**BRT prediction:** GOODS-S galaxies more compact (smaller FWHM)
**Script:** extend gap239 or new gap240

### Q2: Where does the excess peak?

Plot redshift distribution of both fields (binned counts
normalised by total). The peak of GOODS-S's EXCESS over GOODS-N
tells us WHEN the first-processing region was at maximum
activity — the "cosmic noon" of the dead black hole.

**Test:** at which z bin is (frac_S - frac_N) / frac_N maximised?
**BRT prediction:** peak at z ~ 5-8 (shifted earlier than
standard cosmic noon z ~ 2)
**Script:** extend gap239

### Q3: Is the excess uniform or spatially concentrated?

Within GOODS-S, do the high-z sources cluster spatially or
spread uniformly? Clustering → large-scale structure at high-z
behind the void. Uniform → the whole field is enhanced.

**Test:** angular two-point correlation of z > 5 sources in
GOODS-S vs GOODS-N
**BRT prediction:** more uniform (the entire region processed
first, not a single structure)
**Script:** new gap240 or gap241

## Questions requiring other public data

### Q4: Do other voids show the same pattern?

If first-to-process = high-z excess is universal BRT physics,
every large void direction should show it. The Boötes void
(RA ~218°, Dec +46°) is the second-largest void.

**Test:** find JWST or HST deep fields near other large voids,
repeat the GOODS-S/GOODS-N comparison
**Data needed:** Boötes void coordinates + nearest deep field
**Status:** CEERS/EGS is at RA 215°, Dec 53° — near Boötes!
Check if CEERS shows same high-z excess pattern.
**Script:** new gap241

### Q5: Fe abundance in Eridanus void galaxies (z ~ 0.2)

SDSS and DESI have spectra of galaxies inside the Eridanus
void. If Fe depletion = exhaustion (not absence), expect:
- Old stellar populations (strong 4000Å break, high D4000)
- Low CURRENT metallicity (Fe processed into remnants)
- NOT young metal-poor stars (which would be the ΛCDM picture)

**Test:** D4000 index + [Fe/H] for SDSS galaxies at
RA ~ 49°, Dec ~ -19°, z ~ 0.15-0.30
**Data needed:** SDSS DR17 spectroscopic catalog (public)
**Script:** new gap242

### Q6: X-ray background in Cold Spot direction

eROSITA all-sky survey has X-ray point source catalogs.
More ancient AGN remnants in the Cold Spot direction =
more X-ray sources. gap236 prediction P5.

**Test:** X-ray point source density in Cold Spot direction
vs anti-Cold Spot direction
**Data needed:** eROSITA DR1 catalog (public since Jan 2024)
**Script:** new gap243

## Priority order

1. Q1 (compactness) — fastest, data loaded, one comparison
2. Q2 (peak redshift) — same data, binned distribution
3. Q3 (clustering) — same data, angular correlation
4. Q4 (Boötes void / CEERS) — needs CEERS catalog download
5. Q5 (Fe in void galaxies) — needs SDSS query
6. Q6 (X-ray) — needs eROSITA catalog

## Critical note

Q1-Q3 can be done by extending gap239 on the VM right now.
Q4-Q6 require additional public data downloads.
All six are falsifiable. Each tests a different aspect of
the dead-BH hypothesis. If they all confirm, the case is
overwhelming. If any fails, we document it honestly (gap232
style) and update the model.
