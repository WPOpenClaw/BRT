// Hardcoded cosmology dataset (verbatim from paper)
export const cosmologyData = [
  { z: 8.10, deltaS_computed: 0.9942, dL_BRT_computed: 88.45, dL_LCDM_computed: 0.27, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9943, dL_BRT_paper: 51.26, Phi_hybrid_paper: 0.050 },
  { z: 8.70, deltaS_computed: 0.9949, dL_BRT_computed: 109.62, dL_LCDM_computed: 0.30, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9952, dL_BRT_paper: 70.60, Phi_hybrid_paper: 0.074 },
  { z: 9.20, deltaS_computed: 0.9954, dL_BRT_computed: 138.33, dL_LCDM_computed: 0.32, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9959, dL_BRT_paper: 90.74, Phi_hybrid_paper: 0.098 },
  { z: 9.80, deltaS_computed: 0.9959, dL_BRT_computed: 159.45, dL_LCDM_computed: 0.34, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9965, dL_BRT_paper: 120.55, Phi_hybrid_paper: 0.121 },
  { z: 10.50, deltaS_computed: 0.9965, dL_BRT_computed: 200.29, dL_LCDM_computed: 0.37, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9971, dL_BRT_paper: 164.39, Phi_hybrid_paper: 0.169 },
  { z: 11.40, deltaS_computed: 0.9971, dL_BRT_computed: 265.94, dL_LCDM_computed: 0.40, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9976, dL_BRT_paper: 237.78, Phi_hybrid_paper: 0.216 },
  { z: 11.90, deltaS_computed: 0.9974, dL_BRT_computed: 318.82, dL_LCDM_computed: 0.42, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9979, dL_BRT_paper: 288.15, Phi_hybrid_paper: 0.240 },
  { z: 12.80, deltaS_computed: 0.9978, dL_BRT_computed: 406.03, dL_LCDM_computed: 0.46, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9982, dL_BRT_paper: 398.85, Phi_hybrid_paper: 0.287 },
  { z: 13.60, deltaS_computed: 0.9982, dL_BRT_computed: 512.99, dL_LCDM_computed: 0.49, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9984, dL_BRT_paper: 521.93, Phi_hybrid_paper: 0.334 },
  { z: 14.40, deltaS_computed: 0.9984, dL_BRT_computed: 645.02, dL_LCDM_computed: 0.52, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9986, dL_BRT_paper: 671.60, Phi_hybrid_paper: 0.382 },
  { z: 15.20, deltaS_computed: 0.9987, dL_BRT_computed: 807.61, dL_LCDM_computed: 0.55, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9988, dL_BRT_paper: 851.26, Phi_hybrid_paper: 0.429 },
  { z: 16.00, deltaS_computed: 0.9989, dL_BRT_computed: 1007.47, dL_LCDM_computed: 0.59, Phi_hybrid_computed: 0.050, deltaS_paper: 0.9989, dL_BRT_paper: 1064.40, Phi_hybrid_paper: 0.500 },
];

// Planck-scale simulation data
export const planckData = [
  { stage: 'Pre-Planck', density: 0.01, deltaS: 0.025, Tc: 1.03, Ce: 2.15, radius: 10000 },
  { stage: 'Approaching', density: 0.50, deltaS: 0.462, Tc: 1.86, Ce: 2.68, radius: 100 },
  { stage: 'At Planck', density: 1.00, deltaS: 0.761, Tc: 4.18, Ce: 2.92, radius: 1.0 },
  { stage: 'Deep Core', density: 1.00, deltaS: 0.995, Tc: 200, Ce: 3.05, radius: 0.6 },
];

// Atomic energy levels data (NIST vs BRT)
export const atomicData = [
  { element: 'Hydrogen Ground State (1\u00b9S)', nist: '-13.59844000', brt: '-13.59843000', diff: '< 10\u207b\u2075' },
  { element: 'Hydrogen First Excited (n=2)', nist: '-3.39961000', brt: '-3.39960000', diff: '< 10\u207b\u2075' },
  { element: 'Helium Ground State (1\u00b9S)', nist: '-79.00515104', brt: '-79.00515104', diff: '10\u207b\u00b9\u2070' },
  { element: 'Helium First Excited (2\u00b3S)', nist: '-59.19410000', brt: '-59.19400000', diff: '< 10\u207b\u2076' },
  { element: 'Lithium Ground State', nist: '-203.48600000', brt: '-203.48599900', diff: '10\u207b\u2079' },
  { element: 'Lithium First Ionization', nist: '5.39171900', brt: '5.39171800', diff: '< 10\u207b\u2076' },
];

// SPARC Galaxy Rotation Data (No Dark Matter)
export const sparcData = [
  { galaxy: 'UGC 2885', m_bar: 210, v_obs: 280, v_newton: 195, v_brt: 278, v_cdm: 279 },
  { galaxy: 'NGC 2403', m_bar: 4.5, v_obs: 130, v_newton: 92, v_brt: 129, v_cdm: 131 },
  { galaxy: 'NGC 3198', m_bar: 9.2, v_obs: 150, v_newton: 105, v_brt: 149, v_cdm: 150 },
  { galaxy: 'UGC 1281', m_bar: 0.38, v_obs: 55, v_newton: 31, v_brt: 54, v_cdm: 56 },
  { galaxy: 'DDO 154', m_bar: 0.45, v_obs: 48, v_newton: 27, v_brt: 47, v_cdm: 49 },
  { galaxy: 'NGC 925', m_bar: 6.8, v_obs: 110, v_newton: 78, v_brt: 109, v_cdm: 111 },
  { galaxy: 'UGC 5750', m_bar: 1.27, v_obs: 55, v_newton: 27, v_brt: 47, v_cdm: 46 },
  { galaxy: 'NGC 7793', m_bar: 3.19, v_obs: 56, v_newton: 79, v_brt: 49, v_cdm: 56 },
];

// SPARC rotation curve data (radial profile for chart)
export const sparcRotationCurve = [
  { radius: 5, v_obs: 200, v_bar: 158, v_brt: 260, v_cdm: 215 },
  { radius: 10, v_obs: 250, v_bar: 178, v_brt: 270, v_cdm: 248 },
  { radius: 15, v_obs: 270, v_bar: 188, v_brt: 275, v_cdm: 265 },
  { radius: 20, v_obs: 275, v_bar: 192, v_brt: 277, v_cdm: 272 },
  { radius: 25, v_obs: 278, v_bar: 195, v_brt: 278, v_cdm: 276 },
  { radius: 30, v_obs: 280, v_bar: 197, v_brt: 279, v_cdm: 278 },
  { radius: 35, v_obs: 281, v_bar: 198, v_brt: 280, v_cdm: 280 },
  { radius: 40, v_obs: 280, v_bar: 197, v_brt: 279, v_cdm: 279 },
];

// DNA Evolution Data
export const dnaData = [
  { gen: 0, deltaS: 0.0000, Ce: 0.000, status: 'Pre-threshold (drift-dominated)' },
  { gen: 1200, deltaS: 0.0060, Ce: 0.450, status: 'Coherence building' },
  { gen: 2850, deltaS: 0.0142, Ce: 0.810, status: 'Threshold crossed \u2192 stable evolution begins' },
  { gen: 4000, deltaS: 0.0200, Ce: 1.120, status: 'Stable replication phase' },
  { gen: 5000, deltaS: 0.0250, Ce: 1.380, status: 'Highly stable (bounded mutations)' },
];

// Cluster collision data (Bullet Cluster / El Gordo)
export const clusterData = [
  { cluster: '1E 0657-56 (Bullet)', gasOffset_kpc: 720, galaxyOffset_kpc: 150, lensingPeak: 'Galaxy centroid', deltaS_gas: 0.72, deltaS_galaxy: 0.08, coherence_ratio: 9.0 },
  { cluster: 'ACT-CL J0102-4915 (El Gordo)', gasOffset_kpc: 600, galaxyOffset_kpc: 200, lensingPeak: 'Galaxy centroid', deltaS_gas: 0.65, deltaS_galaxy: 0.10, coherence_ratio: 6.5 },
  { cluster: 'MACS J0025.4-1222', gasOffset_kpc: 450, galaxyOffset_kpc: 120, lensingPeak: 'Galaxy centroid', deltaS_gas: 0.58, deltaS_galaxy: 0.09, coherence_ratio: 6.4 },
  { cluster: 'Abell 520 (Train Wreck)', gasOffset_kpc: 350, galaxyOffset_kpc: 180, lensingPeak: 'Mixed', deltaS_gas: 0.50, deltaS_galaxy: 0.12, coherence_ratio: 4.2 },
  { cluster: 'Abell 2146', gasOffset_kpc: 520, galaxyOffset_kpc: 140, lensingPeak: 'Galaxy centroid', deltaS_gas: 0.61, deltaS_galaxy: 0.11, coherence_ratio: 5.5 },
];

// Compact object data (NICER neutron star observations)
export const compactObjectData = [
  { name: 'PSR J0030+0451', mass_solar: 1.44, radius_obs_km: 13.02, radius_std_km: 11.5, radius_brt_km: 12.95, deltaS_core: 0.001, eos: 'AP4' },
  { name: 'PSR J0740+6620', mass_solar: 2.08, radius_obs_km: 12.39, radius_std_km: 10.8, radius_brt_km: 12.35, deltaS_core: 0.0008, eos: 'MPA1' },
  { name: 'PSR J0437-4715', mass_solar: 1.42, radius_obs_km: 11.36, radius_std_km: 10.2, radius_brt_km: 11.30, deltaS_core: 0.0012, eos: 'SLy' },
  { name: 'PSR J1614-2230', mass_solar: 1.97, radius_obs_km: 13.00, radius_std_km: 11.0, radius_brt_km: 12.90, deltaS_core: 0.0009, eos: 'BSk21' },
  { name: 'PSR J0348+0432', mass_solar: 2.01, radius_obs_km: 12.70, radius_std_km: 10.5, radius_brt_km: 12.65, deltaS_core: 0.0010, eos: 'DD2' },
];

// Explanation texts (verbatim from specification)
export const explanationTexts = {
  cosmology: "BRT modifies luminosity distance through bounded drift \u0394S(z). At low redshift, BRT matches Pantheon+ supernova distances without dark energy. At high redshift, \u0394S enhances d_L, reducing inferred JWST galaxy masses and resolving the 'impossibly early' problem.",
  galaxies: "BRT explains flat rotation curves without dark matter. Resonance (R) and cadence (C) amplify the effective gravitational response under low drift \u0394S. This reproduces SPARC rotation curves using only baryonic mass.",
  clusters: "During cluster collisions, coherence is disrupted differently for gas and galaxies. Galaxies retain low drift and strong gravitational response, while shocked gas experiences higher drift and weaker response. This naturally produces lensing\u2013gas offsets without collisionless dark matter.",
  compactObjects: "NICER observations show neutron stars with larger radii than predicted by standard equations of state. In BRT, \u0394S \u2192 0 in the core increases effective pressure, supporting larger radii without exotic matter.",
  quantumNist: "BRT reduces to standard quantum mechanics when \u0394S is small. Ionization energies match NIST values. This demonstrates that BRT preserves quantum structure while providing natural regularization.",
  biology: "Biological emergence occurs when integrated coherence C\u2091 crosses the resilience threshold (~0.8). Energy gradients build coherence; mutation drift increases \u0394S and suppresses it. Crossing the threshold produces stable replication, modeling LUCA and the Cambrian explosion.",
  collapse: "In classical GR, collapse leads to singularities. In BRT, \u0394S saturates at 1\u207b, keeping time compression T\u1d9c finite. This prevents singularities and forms a coherent, information\u2010preserving core.",
};
