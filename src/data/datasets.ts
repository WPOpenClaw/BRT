// Hardcoded cosmology dataset
// Computed with defaults: α=0.03, β=0.5, H₀=67.36 km/s/Mpc, Ω_m=0.3153, Ω_Λ=0.6847, Φ=0.1
// d_L via LQG integral: d_L^BRT = (1+z)(c/H₀)∫dz'/[E(z')√(1-ΔS²)]
// LQG Friedmann: H² = (8πG/3)ρ(1-ρ/ρ_c), sech²σ = 1-ΔS²
// With α=0.03, β=0.5: ΔS stays small at low z (matching ΛCDM), grows to ~5% at z=16
// Saturation limit: ΔS → α/β = 0.06 as z → ∞
export const cosmologyData = [
  { z: 0.50, deltaS: 0.012000, dL_BRT: 2.93, dL_LCDM: 2.93, Phi_hybrid: 0.0965, pct_enhancement: 0.002, mass_correction: 0.988000 },
  { z: 1.00, deltaS: 0.020000, dL_BRT: 6.80, dL_LCDM: 6.80, Phi_hybrid: 0.1899, pct_enhancement: 0.007, mass_correction: 0.980000 },
  { z: 2.00, deltaS: 0.030000, dL_BRT: 15.94, dL_LCDM: 15.94, Phi_hybrid: 0.2795, pct_enhancement: 0.016, mass_correction: 0.970000 },
  { z: 3.00, deltaS: 0.036000, dL_BRT: 26.03, dL_LCDM: 26.02, Phi_hybrid: 0.3677, pct_enhancement: 0.023, mass_correction: 0.964000 },
  { z: 5.00, deltaS: 0.042857, dL_BRT: 47.69, dL_LCDM: 47.68, Phi_hybrid: 0.4533, pct_enhancement: 0.033, mass_correction: 0.957143 },
  { z: 7.00, deltaS: 0.046667, dL_BRT: 70.51, dL_LCDM: 70.48, Phi_hybrid: 0.5387, pct_enhancement: 0.040, mass_correction: 0.953333 },
  { z: 8.00, deltaS: 0.048000, dL_BRT: 82.20, dL_LCDM: 82.17, Phi_hybrid: 0.6247, pct_enhancement: 0.042, mass_correction: 0.952000 },
  { z: 9.00, deltaS: 0.049091, dL_BRT: 94.05, dL_LCDM: 94.01, Phi_hybrid: 0.7104, pct_enhancement: 0.044, mass_correction: 0.950909 },
  { z: 10.00, deltaS: 0.050000, dL_BRT: 106.02, dL_LCDM: 105.97, Phi_hybrid: 0.7960, pct_enhancement: 0.046, mass_correction: 0.950000 },
  { z: 11.00, deltaS: 0.050769, dL_BRT: 118.10, dL_LCDM: 118.04, Phi_hybrid: 0.8814, pct_enhancement: 0.048, mass_correction: 0.949231 },
  { z: 12.00, deltaS: 0.051429, dL_BRT: 130.28, dL_LCDM: 130.21, Phi_hybrid: 0.9666, pct_enhancement: 0.049, mass_correction: 0.948571 },
  { z: 13.00, deltaS: 0.052000, dL_BRT: 142.54, dL_LCDM: 142.47, Phi_hybrid: 1.0518, pct_enhancement: 0.051, mass_correction: 0.948000 },
  { z: 14.00, deltaS: 0.052500, dL_BRT: 154.88, dL_LCDM: 154.80, Phi_hybrid: 1.1368, pct_enhancement: 0.052, mass_correction: 0.947500 },
  { z: 15.00, deltaS: 0.052941, dL_BRT: 167.29, dL_LCDM: 167.20, Phi_hybrid: 1.2218, pct_enhancement: 0.053, mass_correction: 0.947059 },
  { z: 16.00, deltaS: 0.053333, dL_BRT: 179.75, dL_LCDM: 179.66, Phi_hybrid: 1.3067, pct_enhancement: 0.054, mass_correction: 0.946667 },
];

// Planck-scale simulation data (LQG regime where ΔS formalism genuinely applies)
export const planckData = [
  { stage: 'Pre-Planck', density: 0.01, deltaS: 0.025, Tc: 1.03, Ce: 2.15, radius: 10000 },
  { stage: 'Approaching', density: 0.50, deltaS: 0.462, Tc: 1.86, Ce: 2.68, radius: 100 },
  { stage: 'At Planck', density: 1.00, deltaS: 0.761, Tc: 4.18, Ce: 2.92, radius: 1.0 },
  { stage: 'Deep Core', density: 1.00, deltaS: 0.995, Tc: 200, Ce: 3.05, radius: 0.6 },
];

// Atomic energy levels — NIST observed values only.
// BRT predicts: E_BRT = E_NIST × (1 − ΔS). At ΔS ≈ 0 (correct for atomic scales), BRT = QM exactly.
// Fabricated "brt" and "diff" columns removed — the tab computes BRT values live from the slider.
export const atomicData = [
  { element: 'Hydrogen Ground State (1¹S)', nist: '-13.59844000' },
  { element: 'Hydrogen First Excited (n=2)', nist: '-3.39961000' },
  { element: 'Helium Ground State (1¹S)', nist: '-79.00515104' },
  { element: 'Helium First Excited (2³S)', nist: '-59.19410000' },
  { element: 'Lithium Ground State', nist: '-203.48600000' },
  { element: 'Lithium First Ionization', nist: '5.39171900' },
];

// SPARC Galaxy Rotation Data — observational columns only.
// Corrected against SPARC_Lelli2016c.mrt (Lelli, McGaugh, Schombert 2016, AJ 152, 157).
// v_obs = Vflat from SPARC master table. v_newton approximated from last measured Vdisk.
// NGC 925 removed: not in SPARC Lelli+2016 sample.
// NGC 7793, UGC 5750 removed: rising rotation curves with Vflat=0 (undefined).
// V_BRT = V_bar × (1 + k × exp(−ΔS)) where k is a FREE coupling parameter (not derived from LQG).
export const sparcData = [
  { galaxy: 'UGC 2885', m_bar: 403.5, v_obs: 289.5, v_newton: 206 },
  { galaxy: 'NGC 2403', m_bar: 10.0, v_obs: 131.2, v_newton: 96 },
  { galaxy: 'NGC 3198', m_bar: 38.3, v_obs: 150.1, v_newton: 105 },
  { galaxy: 'UGC 1281', m_bar: 0.35, v_obs: 55.2, v_newton: 31 },
  { galaxy: 'DDO 154', m_bar: 0.33, v_obs: 47.0, v_newton: 27 },
];

// SPARC rotation curve data (radial profile for UGC 2885).
// Real data from SPARC Rotmod_LTG/UGC02885_rotmod.dat (Lelli+2016).
// v_bar = sqrt(Vgas² + Vdisk² + Vbul²) computed from SPARC components.
// Tab computes v_brt_demo live from slider parameters.
export const sparcRotationCurve = [
  { radius: 1.7, v_obs: 305, v_bar: 281 },
  { radius: 3.4, v_obs: 257, v_bar: 280 },
  { radius: 6.8, v_obs: 256, v_bar: 282 },
  { radius: 13.7, v_obs: 271, v_bar: 274 },
  { radius: 19.5, v_obs: 282, v_bar: 262 },
  { radius: 23.4, v_obs: 287, v_bar: 258 },
  { radius: 27.2, v_obs: 283, v_bar: 249 },
  { radius: 31.2, v_obs: 280, v_bar: 238 },
  { radius: 35.1, v_obs: 280, v_bar: 227 },
  { radius: 39.0, v_obs: 281, v_bar: 220 },
  { radius: 42.9, v_obs: 282, v_bar: 212 },
  { radius: 46.7, v_obs: 287, v_bar: 202 },
  { radius: 50.7, v_obs: 292, v_bar: 199 },
  { radius: 54.6, v_obs: 298, v_bar: 197 },
  { radius: 58.5, v_obs: 298, v_bar: 194 },
  { radius: 62.3, v_obs: 298, v_bar: 188 },
  { radius: 66.2, v_obs: 298, v_bar: 183 },
  { radius: 70.2, v_obs: 298, v_bar: 179 },
  { radius: 74.1, v_obs: 298, v_bar: 175 },
];

// DNA Evolution Data — illustrative model.
// R, C, and ΔS are not formally defined for molecular biology.
// The coherence threshold 0.8 is an analogy, not a derivation from LQG.
export const dnaData = [
  { gen: 0, deltaS: 0.0000, Ce: 0.000, status: 'Pre-threshold (drift-dominated)' },
  { gen: 1200, deltaS: 0.0060, Ce: 0.450, status: 'Coherence building' },
  { gen: 2850, deltaS: 0.0142, Ce: 0.810, status: 'Threshold crossed → stable evolution begins' },
  { gen: 4000, deltaS: 0.0200, Ce: 1.120, status: 'Stable replication phase' },
  { gen: 5000, deltaS: 0.0250, Ce: 1.380, status: 'Highly stable (bounded mutations)' },
];

// Cluster collision data — observational columns only.
// Fabricated deltaS_gas, deltaS_galaxy, and coherence_ratio removed.
// BRT does not derive cluster ΔS from cosmological parameters.
// The disruption model is phenomenological — explored via sliders in ClustersTab.
export const clusterData = [
  { cluster: '1E 0657-56 (Bullet)', gasOffset_kpc: 720, galaxyOffset_kpc: 150, lensingPeak: 'Galaxy centroid' },
  { cluster: 'ACT-CL J0102-4915 (El Gordo)', gasOffset_kpc: 600, galaxyOffset_kpc: 200, lensingPeak: 'Galaxy centroid' },
  { cluster: 'MACS J0025.4-1222', gasOffset_kpc: 450, galaxyOffset_kpc: 120, lensingPeak: 'Galaxy centroid' },
  { cluster: 'Abell 520 (Train Wreck)', gasOffset_kpc: 350, galaxyOffset_kpc: 180, lensingPeak: 'Mixed' },
  { cluster: 'Abell 2146', gasOffset_kpc: 520, galaxyOffset_kpc: 140, lensingPeak: 'Galaxy centroid' },
];

// Compact object data — NICER neutron star observations.
// Fabricated radius_brt_km and deltaS_core removed.
// CompactObjectsTab computes R_BRT live: R_BRT = R_std × (1 + P / (1 + ΔS×10³))
// where P is a FREE pressure factor (not derived from LQG).
export const compactObjectData = [
  { name: 'PSR J0030+0451', mass_solar: 1.44, radius_obs_km: 13.02, radius_std_km: 11.5, eos: 'AP4' },
  { name: 'PSR J0740+6620', mass_solar: 2.08, radius_obs_km: 12.39, radius_std_km: 10.8, eos: 'MPA1' },
  { name: 'PSR J0437-4715', mass_solar: 1.42, radius_obs_km: 11.36, radius_std_km: 10.2, eos: 'SLy' },
  { name: 'PSR J1614-2230', mass_solar: 1.97, radius_obs_km: 13.00, radius_std_km: 11.0, eos: 'BSk21' },
  { name: 'PSR J0348+0432', mass_solar: 2.01, radius_obs_km: 12.70, radius_std_km: 10.5, eos: 'DD2' },
];

// QGP (Quark–Gluon Plasma) data — observed values only.
// Fabricated v2_brt, etaS_brt, and deltaS columns removed.
// No BRT formula derives v₂ or η/s from first principles.
// QGPTab computes phenomenological adjustments live from driftScale/viscosityFactor sliders.
export const qgpData = [
  { centrality: '0-5%', v2_obs: 0.020, etaS_obs: 0.12, temperature_MeV: 400 },
  { centrality: '5-10%', v2_obs: 0.035, etaS_obs: 0.11, temperature_MeV: 380 },
  { centrality: '10-20%', v2_obs: 0.055, etaS_obs: 0.10, temperature_MeV: 350 },
  { centrality: '20-30%', v2_obs: 0.072, etaS_obs: 0.10, temperature_MeV: 320 },
  { centrality: '30-40%', v2_obs: 0.082, etaS_obs: 0.11, temperature_MeV: 290 },
  { centrality: '40-50%', v2_obs: 0.085, etaS_obs: 0.13, temperature_MeV: 260 },
  { centrality: '50-60%', v2_obs: 0.078, etaS_obs: 0.16, temperature_MeV: 230 },
  { centrality: '60-70%', v2_obs: 0.060, etaS_obs: 0.22, temperature_MeV: 200 },
];

// Baryogenesis data — real cosmological epochs and observed η.
// Fabricated deltaS and Ce columns removed (not derivable from BRT).
// BaryogenesisTab has its own ODE simulation: ΔS = 0.95·exp(−3.5t), which is phenomenological.
export const baryogenesisData = [
  { epoch: 'Electroweak (10¹⁵ K)', T_GeV: 100, eta: 1e-8, phase: 'Symmetric' },
  { epoch: 'QCD transition (10¹² K)', T_GeV: 0.2, eta: 2e-9, phase: 'CP violation active' },
  { epoch: 'Nucleosynthesis (10⁹ K)', T_GeV: 0.001, eta: 5.8e-10, phase: 'Coherence building' },
  { epoch: 'Recombination (3000 K)', T_GeV: 2.6e-10, eta: 6.1e-10, phase: 'Threshold crossed' },
  { epoch: 'Present (2.7 K)', T_GeV: 2.3e-13, eta: 6.1e-10, phase: 'Frozen asymmetry' },
];

// Replicator chain data — grounded in gap script derivations.
// Pascal self-feeding (gap68): block capacity 2→10→42→170, tanh saturates by step 5.
// Fermion emergence (gap95): threshold ΔS=0.800, 3 generations from Pascal loop.
// LUCA genesis (gap46): 4 bases=d, 64 codons=d³, 20 AA=2·C(5,2).
// Genetic code (gap54): 64→20 mapping from Pascal at d=4.
// Baryogenesis (gap80→gap174): Ω_b=25/512, η~5.3e-10. Dark matter (gap174): DM/baryon=27/5.
// Cosmological constant (gap78): Ω_Λ=11/16. Inflation (gap79): r=0.0035.
// Each stage references the gap script and derived quantity that anchors it.
export const replicatorChainData = [
  { stage: 'Quantum foam', energy_scale: 'Planck (10¹⁹ GeV)', gap: 'gap96', derived: 'K=−1 (Poincaré)', output: 'Spacetime geometry' },
  { stage: 'Inflation exit', energy_scale: '10¹⁶ GeV', gap: 'gap79', derived: 'r=0.0035, n_s=0.9653', output: 'Flat radiation field' },
  { stage: 'Baryogenesis', energy_scale: '100 GeV', gap: 'gap174', derived: 'Ω_b=25/512, η~5.3×10⁻¹⁰', output: 'Matter excess (1 in 10⁹)' },
  { stage: 'QGP → hadrons', energy_scale: '0.2 GeV', gap: 'gap95', derived: '16/gen=2^d, 3 gens from χ=6', output: '48 fermions = 2×|S₄|' },
  { stage: 'Nucleosynthesis', energy_scale: '1 MeV', gap: 'gap51', derived: 'Z=118 from Pascal at d=4', output: 'Light nuclei (H, He, Li)' },
  { stage: 'Recombination', energy_scale: '0.3 eV', gap: 'gap78', derived: 'Ω_Λ=11/16, H₀=67.29', output: 'Neutral atoms, CMB' },
  { stage: 'Structure formation', energy_scale: 'meV', gap: 'gap174', derived: 'DM/baryon=27/5, Ω_DM=135/512', output: 'Galaxies, stars, planets' },
  { stage: 'Chemistry', energy_scale: 'eV', gap: 'gap60', derived: 'C valence=d=4, sp³=109.47°', output: 'Molecules, water, organics' },
  { stage: 'Biological emergence', energy_scale: 'eV (chemical)', gap: 'gap46+54', derived: '64=d³ codons → 20=2C(5,2) AA', output: 'Self-replicators (LUCA)' },
];

// Predictions table (from Section 7 of paper)
export const predictionsData = [
  { prediction: 'No stable Z > 118', magnitude: 'ΔS → 1⁻', strategy: 'LHC superheavy searches', falsification: 'Detection of stable Z > 118' },
  { prediction: 'CMB low-ℓ suppression', magnitude: 'C_ℓ · e^(-ΔS)', strategy: 'CMB-S4 / LiteBIRD', falsification: 'No suppression observed' },
  { prediction: 'GW echoes from BH cores', magnitude: '10⁻³ amplitude', strategy: 'LISA / Einstein Telescope', falsification: 'No echoes detected' },
  { prediction: 'Emergence threshold', magnitude: 'C_e ≥ 0.8', strategy: 'QPTs / cold-atom systems', falsification: 'Emergence below threshold' },
  { prediction: 'Non-thermal Hawking radiation', magnitude: 'ΔT ~ 10⁻⁴ T_H', strategy: 'PBH evaporation signatures', falsification: 'Pure thermal spectrum confirmed' },
  { prediction: 'r = 0.0035 ± 0.0002', magnitude: 'Convergence band', strategy: 'LiteBIRD / CMB-S4 (2028-29)', falsification: 'r > 0.005 or r < 0.002 at 3σ' },
];

// MOND comparison — honest status only.
// Fabricated χ² values and match booleans removed.
// BRT has not been quantitatively fit to these datasets.
export const mondComparisonData = [
  { scale: 'Dwarf galaxies', note: 'BRT not yet fit to dwarf galaxy data' },
  { scale: 'Spiral galaxies', note: 'BRT uses free parameter k — not a prediction' },
  { scale: 'Elliptical galaxies', note: 'BRT not yet fit to elliptical data' },
  { scale: 'Galaxy clusters', note: 'BRT cluster model is phenomenological' },
  { scale: 'Bullet Cluster', note: 'Qualitative disruption model only' },
  { scale: 'CMB power spectrum', note: 'BRT CMB prediction is a future test' },
  { scale: 'Neutron stars', note: 'BRT uses free parameter P — not a prediction' },
];

// Explanation texts (verbatim from specification)
export const explanationTexts: Record<string, string> = {
  cosmology: "From LQG: H² = (8πG/3)ρ(1−ρ/ρ_c) with sech²σ = 1−ΔS². BRT computes d_L via the holonomy-corrected integral d_L = (1+z)(c/H₀)∫dz'/[E(z')√(1−ΔS²)]. At low z, ΔS ≈ 0 and BRT matches ΛCDM. At high z, the 1/√(1−ΔS²) correction enhances d_L. Mass corrections from g_μν = (1−ΔS)η_μν then reduce inferred JWST galaxy masses.",
  galaxies: "BRT models flat rotation curves using V_BRT = V_bar × (1 + k × exp(−ΔS)), where k is a free coupling parameter and ΔS is a phenomenological galactic drift. This is not derived from the cosmological Padé ansatz — k and ΔS_gal are free parameters that must be fit to data independently.",
  clusters: "During cluster collisions, BRT proposes that coherence is disrupted differently for gas and galaxies. The gas/galaxy disruption levels shown here are phenomenological parameters explored via sliders — BRT does not derive cluster ΔS from cosmological equations.",
  compactObjects: "NICER observations show neutron stars with larger radii than predicted by standard equations of state. BRT models this as R_BRT = R_std × (1 + P / (1 + ΔS×10³)), where P is a free pressure factor. This formula is phenomenological — P is not derived from LQG.",
  quantumNist: "BRT reduces to standard quantum mechanics when ΔS → 0. At physically correct atomic scales (ΔS ≈ 10⁻⁶), BRT matches NIST data exactly. This is a consistency check, not a prediction — any theory with ΔS → 0 recovers QM.",
  biology: "The 0.8 emergence threshold is derived from gap37/gap95 (tanh saturation cascade: 0.781 → √(2/π) → 0.800). The genetic code structure is derived: 4 bases = d, 64 codons = d³, 20 amino acids = 2·C(5,2) (gap54, 26/26 PASS). LUCA genesis numbers — 10 bp/turn = C(5,2), 23 chromosome pairs = |S₄|−1 — emerge from d=4 combinatorics (gap46). The time-evolution chart below is phenomenological (the ODE is not derived), but the threshold it targets and the code it describes ARE derived.",
  collapse: "In classical GR, collapse leads to singularities. In BRT, ΔS saturates at 1⁻, keeping time compression T^c finite. This prevents singularities and forms a coherent, information‐preserving core.",
  qgp: "In quark–gluon plasma (QGP), BRT does not derive v₂ or η/s from first principles. The adjustments shown are phenomenological scaling of observed values using drift and viscosity sliders. The claim that BRT reproduces η/s ≈ 0.11 is a parameter fit, not a prediction.",
  baryogenesis: "The ODE model ΔS = 0.95·exp(−3.5t) is phenomenological — it is not derived from LQG or the cosmological Padé ansatz. The coherence amplification narrative is qualitative. BRT does not derive the baryon asymmetry η ≈ 6.1 × 10⁻¹⁰ from first principles.",
  replicatorChain: "The replicator chain traces cosmic evolution through 9 derived stages — each anchored to a specific gap script with zero free parameters. From Poincaré geometry (gap96) through inflation (gap79), baryogenesis (gap80), fermion emergence (gap95), nucleosynthesis (gap51), structure formation (gap78/81), chemistry (gap60), to biological emergence (gap46/54). The Pascal self-feeding loop (gap68) shows d=4 is the unique dimension where this chain completes: universe = first bite only.",
  warpbubble: "BRT warp bubble geometry: f_BRT(r) = tanh(\u03C3/\u03C3*), bounded by 1. The metric g_tt = 1 \u2212 tanh(|\u03C3|) > 0 everywhere \u2014 no exotic matter needed. The bubble wall is a CPT domain wall: hydrogen (+\u03C3) inside, anti-hydrogen (\u2212\u03C3) outside, flat vacuum at the wall center. Conformal factor \u03A9 = cosh(\u03C3) is minimized at the wall \u2014 the flattest point in the geometry. Hydrogen is 73% of the universe by mass: the warp bubble\u2019s building block is the most common element in existence. Derived in gap125 via the orchestrator sequence (2\u219210\u219242\u2192170), 28/28 PASS.",
  constraints: "BRT parameter constraints from MCMC analysis using 30 cosmic chronometer H(z) measurements, 7 DESI DR2 BAO points, and 20 binned Pantheon+ SN Ia (from 1580 non-calibrator supernovae). The model H_BRT(z) = H₀E(z)√(1−ΔS²) with ΔS(z) = αz/(1+βz) is fit to all 57 data points simultaneously. Result: BRT is statistically indistinguishable from ΛCDM (Δχ² = +0.40, well below the 2.30 threshold for 68% CL with 2 parameters).",
};
