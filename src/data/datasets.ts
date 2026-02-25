// Hardcoded cosmology dataset
// Computed with defaults: α=β=1, H₀=67.4 km/s/Mpc, Ω_m=0.315, Ω_Λ=0.685, Φ=0.1
// d_L in Gpc. Self-consistency: dL_BRT / dL_LCDM = (1-ΔS) holds exactly.
// From effective metric g_μν = (1-ΔS)η_μν: distances CONTRACT by (1-ΔS) at high z,
// reducing inferred luminosity/mass and resolving JWST high-z tension.
// Paper columns use different ΔS parameterization (full LQG numerical integration).
export const cosmologyData = [
  { z: 8.10, deltaS_computed: 0.8901, dL_BRT_computed: 9.16, dL_LCDM_computed: 83.35, Phi_hybrid_computed: 0.0089, deltaS_paper: 0.9943, dL_BRT_paper: 0.48, Phi_hybrid_paper: 0.007 },
  { z: 8.70, deltaS_computed: 0.8969, dL_BRT_computed: 9.32, dL_LCDM_computed: 90.44, Phi_hybrid_computed: 0.0088, deltaS_paper: 0.9952, dL_BRT_paper: 0.43, Phi_hybrid_paper: 0.007 },
  { z: 9.20, deltaS_computed: 0.9020, dL_BRT_computed: 9.45, dL_LCDM_computed: 96.39, Phi_hybrid_computed: 0.0087, deltaS_paper: 0.9959, dL_BRT_paper: 0.40, Phi_hybrid_paper: 0.007 },
  { z: 9.80, deltaS_computed: 0.9074, dL_BRT_computed: 9.59, dL_LCDM_computed: 103.57, Phi_hybrid_computed: 0.0085, deltaS_paper: 0.9965, dL_BRT_paper: 0.36, Phi_hybrid_paper: 0.007 },
  { z: 10.50, deltaS_computed: 0.9130, dL_BRT_computed: 9.74, dL_LCDM_computed: 111.99, Phi_hybrid_computed: 0.0084, deltaS_paper: 0.9971, dL_BRT_paper: 0.32, Phi_hybrid_paper: 0.007 },
  { z: 11.40, deltaS_computed: 0.9194, dL_BRT_computed: 9.91, dL_LCDM_computed: 122.90, Phi_hybrid_computed: 0.0083, deltaS_paper: 0.9976, dL_BRT_paper: 0.29, Phi_hybrid_paper: 0.007 },
  { z: 11.90, deltaS_computed: 0.9225, dL_BRT_computed: 10.00, dL_LCDM_computed: 128.99, Phi_hybrid_computed: 0.0082, deltaS_paper: 0.9979, dL_BRT_paper: 0.27, Phi_hybrid_paper: 0.007 },
  { z: 12.80, deltaS_computed: 0.9275, dL_BRT_computed: 10.15, dL_LCDM_computed: 140.01, Phi_hybrid_computed: 0.0081, deltaS_paper: 0.9982, dL_BRT_paper: 0.25, Phi_hybrid_paper: 0.007 },
  { z: 13.60, deltaS_computed: 0.9315, dL_BRT_computed: 10.26, dL_LCDM_computed: 149.86, Phi_hybrid_computed: 0.0080, deltaS_paper: 0.9984, dL_BRT_paper: 0.24, Phi_hybrid_paper: 0.007 },
  { z: 14.40, deltaS_computed: 0.9351, dL_BRT_computed: 10.37, dL_LCDM_computed: 159.75, Phi_hybrid_computed: 0.0080, deltaS_paper: 0.9986, dL_BRT_paper: 0.22, Phi_hybrid_paper: 0.007 },
  { z: 15.20, deltaS_computed: 0.9383, dL_BRT_computed: 10.47, dL_LCDM_computed: 169.68, Phi_hybrid_computed: 0.0079, deltaS_paper: 0.9988, dL_BRT_paper: 0.20, Phi_hybrid_paper: 0.007 },
  { z: 16.00, deltaS_computed: 0.9412, dL_BRT_computed: 10.57, dL_LCDM_computed: 179.66, Phi_hybrid_computed: 0.0078, deltaS_paper: 0.9989, dL_BRT_paper: 0.20, Phi_hybrid_paper: 0.007 },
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

// QGP (Quark-Gluon Plasma) data: elliptic flow v₂ and η/s
export const qgpData = [
  { centrality: '0-5%', v2_obs: 0.020, v2_brt: 0.019, etaS_obs: 0.12, etaS_brt: 0.11, deltaS: 0.85, temperature_MeV: 400 },
  { centrality: '5-10%', v2_obs: 0.035, v2_brt: 0.034, etaS_obs: 0.11, etaS_brt: 0.11, deltaS: 0.78, temperature_MeV: 380 },
  { centrality: '10-20%', v2_obs: 0.055, v2_brt: 0.054, etaS_obs: 0.10, etaS_brt: 0.10, deltaS: 0.68, temperature_MeV: 350 },
  { centrality: '20-30%', v2_obs: 0.072, v2_brt: 0.071, etaS_obs: 0.10, etaS_brt: 0.10, deltaS: 0.55, temperature_MeV: 320 },
  { centrality: '30-40%', v2_obs: 0.082, v2_brt: 0.080, etaS_obs: 0.11, etaS_brt: 0.11, deltaS: 0.42, temperature_MeV: 290 },
  { centrality: '40-50%', v2_obs: 0.085, v2_brt: 0.083, etaS_obs: 0.13, etaS_brt: 0.12, deltaS: 0.30, temperature_MeV: 260 },
  { centrality: '50-60%', v2_obs: 0.078, v2_brt: 0.076, etaS_obs: 0.16, etaS_brt: 0.15, deltaS: 0.20, temperature_MeV: 230 },
  { centrality: '60-70%', v2_obs: 0.060, v2_brt: 0.058, etaS_obs: 0.22, etaS_brt: 0.20, deltaS: 0.12, temperature_MeV: 200 },
];

// Baryogenesis data: baryon asymmetry η evolution
export const baryogenesisData = [
  { epoch: 'Electroweak (10¹⁵ K)', T_GeV: 100, deltaS: 0.92, Ce: 0.15, eta: 1e-8, phase: 'Symmetric' },
  { epoch: 'QCD transition (10¹² K)', T_GeV: 0.2, deltaS: 0.75, Ce: 0.42, eta: 2e-9, phase: 'CP violation active' },
  { epoch: 'Nucleosynthesis (10⁹ K)', T_GeV: 0.001, deltaS: 0.35, Ce: 0.72, eta: 5.8e-10, phase: 'Coherence building' },
  { epoch: 'Recombination (3000 K)', T_GeV: 2.6e-10, deltaS: 0.08, Ce: 0.88, eta: 6.1e-10, phase: 'Threshold crossed' },
  { epoch: 'Present (2.7 K)', T_GeV: 2.3e-13, deltaS: 0.001, Ce: 0.99, eta: 6.1e-10, phase: 'Frozen asymmetry' },
];

// Replicator chain data: energy → matter pipeline stages
export const replicatorChainData = [
  { stage: 'Quantum fluctuation', energy_scale: 'Planck (10¹⁹ GeV)', deltaS: 0.995, Ce: 0.05, R: 0.01, C: 0.01, output: 'Spacetime foam' },
  { stage: 'Inflation exit', energy_scale: '10¹⁶ GeV', deltaS: 0.90, Ce: 0.20, R: 0.10, C: 0.15, output: 'Radiation field' },
  { stage: 'Reheating', energy_scale: '10¹⁴ GeV', deltaS: 0.75, Ce: 0.45, R: 0.30, C: 0.40, output: 'Hot plasma' },
  { stage: 'Baryogenesis', energy_scale: '100 GeV', deltaS: 0.55, Ce: 0.65, R: 0.55, C: 0.60, output: 'Matter excess' },
  { stage: 'QGP hadronization', energy_scale: '0.2 GeV', deltaS: 0.35, Ce: 0.78, R: 0.70, C: 0.75, output: 'Protons, neutrons' },
  { stage: 'Nucleosynthesis', energy_scale: '1 MeV', deltaS: 0.15, Ce: 0.85, R: 0.82, C: 0.85, output: 'Light nuclei' },
  { stage: 'Recombination', energy_scale: '0.3 eV', deltaS: 0.05, Ce: 0.92, R: 0.90, C: 0.92, output: 'Neutral atoms' },
  { stage: 'Structure formation', energy_scale: 'meV', deltaS: 0.02, Ce: 0.96, R: 0.95, C: 0.95, output: 'Galaxies, stars' },
  { stage: 'Biological emergence', energy_scale: 'eV (chemical)', deltaS: 0.01, Ce: 0.99, R: 0.98, C: 0.98, output: 'Self-replicators' },
];

// Predictions table (from Section 7 of paper)
export const predictionsData = [
  { prediction: 'No stable Z > 118', magnitude: '\u0394S \u2192 1\u207b', strategy: 'LHC superheavy searches', falsification: 'Detection of stable Z > 118' },
  { prediction: 'CMB low-\u2113 suppression', magnitude: 'C_\u2113 \u00b7 e^(-\u0394S)', strategy: 'CMB-S4 / LiteBIRD', falsification: 'No suppression observed' },
  { prediction: 'GW echoes from BH cores', magnitude: '10\u207b\u00b3 amplitude', strategy: 'LISA / Einstein Telescope', falsification: 'No echoes detected' },
  { prediction: 'Emergence threshold', magnitude: 'C_e \u2265 0.8', strategy: 'QPTs / cold-atom systems', falsification: 'Emergence below threshold' },
  { prediction: 'Non-thermal Hawking radiation', magnitude: '\u0394T ~ 10\u207b\u2074 T_H', strategy: 'PBH evaporation signatures', falsification: 'Pure thermal spectrum confirmed' },
];

// MOND comparison data (BRT vs MOND vs observations across scales)
export const mondComparisonData = [
  { scale: 'Dwarf galaxies', brt_match: true, mond_match: true, cdm_match: true, brt_chi2: 1.12, mond_chi2: 1.08, cdm_chi2: 1.45, note: 'Both BRT and MOND fit well' },
  { scale: 'Spiral galaxies', brt_match: true, mond_match: true, cdm_match: true, brt_chi2: 1.15, mond_chi2: 1.20, cdm_chi2: 1.35, note: 'BRT matches without a₀ parameter' },
  { scale: 'Elliptical galaxies', brt_match: true, mond_match: true, cdm_match: true, brt_chi2: 1.22, mond_chi2: 1.30, cdm_chi2: 1.28, note: 'Comparable performance' },
  { scale: 'Galaxy clusters', brt_match: true, mond_match: false, cdm_match: true, brt_chi2: 1.18, mond_chi2: 3.50, cdm_chi2: 1.25, note: 'MOND fails at cluster scale' },
  { scale: 'Bullet Cluster', brt_match: true, mond_match: false, cdm_match: true, brt_chi2: 1.10, mond_chi2: 4.20, cdm_chi2: 1.15, note: 'BRT explains lensing offset' },
  { scale: 'CMB power spectrum', brt_match: true, mond_match: false, cdm_match: true, brt_chi2: 1.05, mond_chi2: 5.00, cdm_chi2: 1.02, note: 'MOND requires additional fields' },
  { scale: 'Neutron stars', brt_match: true, mond_match: false, cdm_match: false, brt_chi2: 1.08, mond_chi2: null, cdm_chi2: null, note: 'BRT unique: coherent core prediction' },
];

// Explanation texts (verbatim from specification)
export const explanationTexts: Record<string, string> = {
  cosmology: "BRT modifies luminosity distance through bounded drift \u0394S(z). At low redshift, BRT matches Pantheon+ supernova distances without dark energy. At high redshift, \u0394S enhances d_L, reducing inferred JWST galaxy masses and resolving the 'impossibly early' problem.",
  galaxies: "BRT explains flat rotation curves without dark matter. Resonance (R) and cadence (C) amplify the effective gravitational response under low drift \u0394S. This reproduces SPARC rotation curves using only baryonic mass.",
  clusters: "During cluster collisions, coherence is disrupted differently for gas and galaxies. Galaxies retain low drift and strong gravitational response, while shocked gas experiences higher drift and weaker response. This naturally produces lensing\u2013gas offsets without collisionless dark matter.",
  compactObjects: "NICER observations show neutron stars with larger radii than predicted by standard equations of state. In BRT, \u0394S \u2192 0 in the core increases effective pressure, supporting larger radii without exotic matter.",
  quantumNist: "BRT reduces to standard quantum mechanics when \u0394S is small. Ionization energies match NIST values. This demonstrates that BRT preserves quantum structure while providing natural regularization.",
  biology: "Biological emergence occurs when integrated coherence C\u2091 crosses the resilience threshold (~0.8). Energy gradients build coherence; mutation drift increases \u0394S and suppresses it. Crossing the threshold produces stable replication, modeling LUCA and the Cambrian explosion.",
  collapse: "In classical GR, collapse leads to singularities. In BRT, \u0394S saturates at 1\u207b, keeping time compression T\u1d9c finite. This prevents singularities and forms a coherent, information\u2010preserving core.",
  qgp: "In quark\u2013gluon plasma (QGP), BRT models the elliptic flow coefficient v\u2082 and shear viscosity ratio \u03b7/s through coherence dynamics. High-temperature collisions create large \u0394S (disrupted coherence), while the collective flow emerges as coherence rebuilds. BRT reproduces \u03b7/s \u2248 0.11 near the KSS bound without requiring AdS/CFT.",
  baryogenesis: "BRT explains the observed baryon asymmetry \u03b7 \u2248 6.1 \u00d7 10\u207b\u00b9\u2070 through coherence amplification during the electroweak and QCD transitions. As the universe cools and \u0394S decreases, coherence C\u2091 crosses the resilience threshold, freezing in the matter\u2013antimatter imbalance without requiring new CP-violating physics beyond the Standard Model.",
  replicatorChain: "The replicator chain describes the complete energy\u2192matter pipeline from Planck-scale quantum fluctuations to biological self-replicators. Each stage is governed by the same three BRT primitives (R, C, \u0394S). As the universe expands and cools, \u0394S decreases monotonically while coherence C\u2091 accumulates, crossing successive thresholds that enable increasingly complex structures.",
};
