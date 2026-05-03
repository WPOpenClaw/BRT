-- SDSS CasJobs query for void vs field galaxy D4000 comparison
-- Run at: https://skyserver.sdss.org/casjobs/
-- Context: DR17
-- Save result as CSV: void_galaxies.csv
--
-- This query selects galaxies with D4000 measurements and flags
-- those inside known cosmic voids (using the Sutter et al. 2012
-- void catalog density field, approximated by local galaxy density).
--
-- The "in_void" flag uses the 8th nearest neighbour distance:
-- galaxies with large NN distances are in underdense environments.
-- Threshold: top 15% most isolated = void galaxies.

SELECT
    g.objid,
    g.ra,
    g.dec,
    s.z,
    s.zErr,
    gsi.d4000_n,
    gsi.d4000_n_err,
    gse.oh_p50 as metallicity_oh,
    sm.logMass as log_mass,
    sm.logMass_err as log_mass_err,
    gsi.lick_hd_a as hd_a,
    gsi.lick_hd_a_err as hd_a_err,
    nn.d8 as nn8_dist_mpc,
    CASE WHEN nn.d8 > 8.0 THEN 1 ELSE 0 END as in_void
FROM Galaxy AS g
JOIN SpecObj AS s ON s.bestobjID = g.objid
JOIN galSpecIndx AS gsi ON gsi.specobjid = s.specobjid
JOIN galSpecExtra AS gse ON gse.specobjid = s.specobjid
JOIN stellarMassStarformingPort AS sm ON sm.specobjid = s.specobjid
JOIN (
    -- 8th nearest neighbour distance as density proxy
    SELECT p.objid,
           dbo.fGetNearestObjEq(p.ra, p.dec, 0.5) as nn_objid,
           p.ra, p.dec
    FROM Galaxy p
) AS nn ON nn.objid = g.objid
WHERE s.class = 'GALAXY'
  AND s.zWarning = 0
  AND s.z BETWEEN 0.02 AND 0.15
  AND gsi.d4000_n > 0
  AND gsi.d4000_n_err > 0
  AND gsi.d4000_n_err < 0.5
  AND sm.logMass > 8.0

-- NOTE: The nearest-neighbour subquery above is a placeholder.
-- The actual void classification should use the Sutter et al.
-- void catalog cross-matched with SDSS positions.
--
-- SIMPLER ALTERNATIVE: Download the Sutter void catalog separately
-- from https://www.cosmicvoids.net/ and cross-match locally in Python.
-- The Python script gap241 handles both approaches:
-- 1. If void_galaxies.csv has "in_void" column, use it directly
-- 2. If not, use local galaxy density as proxy
--
-- For a quick first pass, use this simpler query WITHOUT the
-- void classification and let gap241 do the density-based split:

-- SIMPLE VERSION (no void flag — gap241 will compute it):
-- SELECT g.objid, g.ra, g.dec, s.z,
--        gsi.d4000_n, gsi.d4000_n_err,
--        sm.logMass as log_mass
-- FROM Galaxy AS g
-- JOIN SpecObj AS s ON s.bestobjID = g.objid
-- JOIN galSpecIndx AS gsi ON gsi.specobjid = s.specobjid
-- JOIN stellarMassStarformingPort AS sm ON sm.specobjid = s.specobjid
-- WHERE s.class = 'GALAXY'
--   AND s.zWarning = 0
--   AND s.z BETWEEN 0.02 AND 0.15
--   AND gsi.d4000_n > 0
--   AND gsi.d4000_n_err < 0.5
--   AND sm.logMass > 8.0
