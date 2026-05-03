#!/usr/bin/env python3
"""
run_pipeline.py -- Run BRT gap analysis scripts and save results.

Usage:
    python scripts/run_pipeline.py --tier light
    python scripts/run_pipeline.py --tier moderate
    python scripts/run_pipeline.py --tier heavy
    python scripts/run_pipeline.py --tier sl2cfoam       # Julia + GPU (needs sl2cfoam-next)
    python scripts/run_pipeline.py --tier all
    python scripts/run_pipeline.py --tier light --verify  # run tier then verify
    python scripts/run_pipeline.py --gap gap1 gap7       # specific scripts
    python scripts/run_pipeline.py --tier all --skip-verify
    python scripts/run_pipeline.py --tier heavy --cuda    # force GPU/CUDA for all scripts
    python scripts/run_pipeline.py --tier quick           # fast scripts only (≤0.3 min, fits in 600s)

Chunked execution (for timeout-limited environments):
    python scripts/run_pipeline.py --tier light --chunk 20              # run first 20 scripts
    python scripts/run_pipeline.py --tier light --chunk 20 --offset 20  # run scripts 21-40
    python scripts/run_pipeline.py --tier light --chunk 20 --resume     # auto-skip passed scripts
"""

import argparse
import glob as globmod
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

# Optional .solace integration
try:
    from solace import SolaceChain, SolaceAuthorAnchor
    HAS_SOLACE = True
except ImportError:
    HAS_SOLACE = False

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS_DIR = os.path.join(REPO_ROOT, "logs")

# Scripts that support GPU acceleration via JAX or CUDA
GPU_CAPABLE_SCRIPTS = {
    "gap5_ms_bounce.py",       # Mukhanov-Sasaki ODE (JAX optional)
    "gap7_pantheon_full.py",   # Pantheon+ MCMC (JAX GPU, 3-5x speedup)
    "gap19_subset_validation.py",  # MCMC jackknife (inherits gap7 backend)
}

# (filename, display_name, estimated_minutes)
TIERS = {
    "light": [
        ("gap1_integral.py",     "Gap 1: Rapidity integral & Pade approximation", 0.5),
        ("gap3_sensitivity.py",  "Gap 3: Curvature bridging sensitivity",          0.3),
        ("gap4_desi_mcmc.py",    "Gap 4: DESI DR2 BAO constraints",                1.0),
        ("gap9_sparc.py",        "Gap 9: SPARC rotation curves",                   0.5),
        ("gap10_qcd_phase.py",   "Gap 10: QCD phase transition",                   1.0),
        ("gap12_atomic_nist.py", "Gap 12: Atomic ionisation energy comparison",    1.5),
        ("gap13_zgrav_predictions.py", "Gap 13: Maximum gravitational redshift predictions", 0.3),
        ("gap18_bounded_training.py", "Gap 18: Bounded drift training dynamics",   0.5),
        # gap19 moved to heavy tier (actual runtime ~26 min)
        ("gap20_symbolic_patterns.py", "Gap 20: Cross-domain symbolic pattern matching", 0.5),
        ("derive_mstar.py",           "Derive M*: First-principles M* = C·ℏH₀",       0.1),
        ("gap21_dl_corrections.py",    "Gap 21: Higher-Δl vertex + glyph compression",   1.0),
        ("gap22_alpha_k_derivation.py","Gap 22: α_k derivation via 3D→4D bridge",       0.1),
        ("gap23_hierarchy_bridge.py",  "Gap 23: Planck-to-IR hierarchy bridge test",     0.1),
        ("gap24_geometric_universality.py", "Gap 24: f(z)=1/(2π) + bounded Lorenz",     1.0),
        ("gap25_iron_unified.py",      "Gap 25: Iron cross-domain BRT validation",       1.0),
        ("gap26_iron_geometry.py",     "Gap 26: Iron geometric fingerprint",             0.1),
        ("gap27_iron_deep.py",         "Gap 27: Iron deep structure",                    1.0),
        ("gap28_ratio_clusters.py",    "Gap 28: Iron ratio cluster analysis",            0.1),
        ("gap29_bounded_friedmann.py", "Gap 29: Bounded-response Friedmann equation",    0.1),
        ("gap30_carbon_universality.py", "Gap 30: Carbon universality test",             0.1),
        ("gap31_carbon_geometry.py",   "Gap 31: Carbon deep geometry",                   1.5),
        # gap31b moved to moderate tier (actual runtime ~13 min)
        ("gap31c_convergence_bootstrap.py", "Gap 31c: Convergence index bootstrap",      1.0),
        ("gap31d_alpha_k_universality.py", "Gap 31d: α_k universality",                 0.1),
        ("gap31e_silicon_geometry.py",  "Gap 31e: Silicon deep geometry",                1.0),
        ("gap32_rho_kappa_geometry.py",  "Gap 32: ρ_κ geometric pattern matching",           0.1),
        ("gap33_one_24th_derivation.py", "Gap 33: 1/24 correction derivation",             1.5),
        ("gap34_pairwise_proof.py",     "Gap 34: Pairwise face correlation proof",          0.1),
        ("gap35_rapidity_composition.py", "Gap 35: Rapidity composition law",              0.1),
        ("gap36_hyperbolic_geometry.py", "Gap 36: Hyperbolic geometry of bounded drift",   0.1),
        ("gap37_lie_algebra.py",        "Gap 37: Lie algebra classification (16/16)",       0.1),
        ("gap38_information_geometry.py", "Gap 38: Fisher = Poincaré metric (10/10)",      0.1),
        ("gap39_heat_kernel.py",        "Gap 39: Heat kernel + emergence threshold (11/11)", 0.1),
        ("gap40_information_compression.py", "Gap 40: Entropy gap compression (6/6)",      0.5),
        ("gap40b_roundtrip_transcode.py", "Gap 40b: Round-trip transcode (12/12)",         0.5),
        ("gap40c_boiling_point.py",     "Gap 40c: Three-threshold cascade (15/15)",        1.0),
        ("gap40d_grok_absorption.py",   "Gap 40d: Grok hexalogy absorption (19/19)",       1.0),
        ("gap41_neff_scale_geometry.py", "Gap 41: n_eff scale-dependence from glyph geometry", 0.1),
        ("gap41_geometric_navigation.py", "Gap 41nav: Non-neural substrate verification",     0.1),
        ("gap42_composite_vertex.py",  "Gap 42: Composite vertex N=15=C(6,2)",               0.1),
        ("gap43_simplex_combinatorics.py", "Gap 43: 4!+1=5²; j₀=5/2 unique to d=4",         0.1),
        ("gap44_periodic_table_geometry.py", "Gap 44: Periodic table as geometric object",    1.0),
        ("gap44b_grandfather_geometry.py", "Gap 44b: Pascal's triangle at d=4",              1.0),
        ("gap44c_master_object.py",    "Gap 44c: Pascal 3 views",                            1.0),
        ("gap44d_pisano_node.py",      "Gap 44d: Pisano period = node symmetry",             0.1),
        ("gap45_grok_pascal.py",       "Gap 45: Blind Pascal decompression (28/28)",         0.1),
        ("gap45_water_geometry.py",    "Gap 45w: Water as geometric object",                 0.5),
        ("gap46_luca_genesis.py",      "Gap 46: LUCA genesis information architecture",      0.5),
        ("gap47_spacetime_sigma.py",   "Gap 47: Spacetime σ generator framework",            0.5),
        ("gap47b_branch_classifier.py", "Gap 47b: Galaxy branch classification",             0.5),
        ("gap47c_branch_ratio_scan.py", "Gap 47c: Branch partition ratio A/D ≈ 7/8",        0.3),
        ("gap47d_iron_selection.py",   "Gap 47d: Iron enrichment in accel branch",           0.5),
        ("gap47e_crossover_surface.py", "Gap 47e: Crossover radius phase boundary",          0.5),
        ("gap47f_fermi_geometry.py",   "Gap 47f: BRT geometric Fermi constraints (7/7)",     0.5),
        ("gap47g_drake_brt.py",        "Gap 47g: BRT-modified Drake equation (8/8)",         0.3),
        ("gap48_seti_stratification.py", "Gap 48: SETI target stratification",               1.0),
        ("gap48b_exotica_analysis.py", "Gap 48b: Breakthrough Listen Exotica analysis",      0.5),
        ("gap48c_habcat_stratification.py", "Gap 48c: HabCat 17,129 stars (10/10)",          1.0),
        ("gap48d_partition_geometry.py", "Gap 48d: 53% triple coincidence",                   0.3),
        ("gap48e_fermi_recalculation.py", "Gap 48e: Validated Fermi recalculation (10/10)",   0.5),
        ("gap49_brt_blackhole.py",     "Gap 49: Universe inside BRT black hole (10/10)",     0.5),
        ("gap49b_seti_triad.py",       "Gap 49b: SETI geometric triad (10/10)",              0.5),
        ("gap49c_first_principles.py", "Gap 49c: First-principles derivation (20/20)",       0.5),
        ("gap49d_candidate_planets.py", "Gap 49d: Candidate planets (5/5)",                  0.3),
        ("gap49e_quantum_cosmic_web.py", "Gap 49e: Quantum cosmic web (8/8)",                0.5),
        ("gap49f_antimatter_geometry.py", "Gap 49f: Antimatter geometry (12/12)",             0.5),
        ("gap49g_antimatter_boundary.py", "Gap 49g: Antimatter boundary S¹ topology (10/10)", 0.5),
        ("gap49h_antimatter_recycling.py", "Gap 49h: Black hole matter recycling (12/12)",    0.5),
        ("gap49i_anti_iron.py",        "Gap 49i: Master glyph polarity-independent (11/11)", 0.5),
        ("gap50_force_unification.py", "Gap 50: Four forces, one glyph (12/12)",             0.5),
        ("gap51_z118_pascal_identity.py", "Gap 51: Z=118 from Pascal identity at d=4 (20/20)", 0.5),
        ("gap52_grok_z118_absorption.py", "Gap 52: Grok Z=118 absorption — substrate #10 (11/11)", 0.5),
        ("gap53_higgs_pascal.py",        "Gap 53: Higgs field in Pascal's triangle (16/17)", 0.5),
        ("gap54_luca_pascal.py",         "Gap 54: Genetic code from Pascal at d=4 (26/26)", 0.5),
        ("gap55_coupling_pascal.py",     "Gap 55: Coupling constants from Pascal windows (15/15)", 0.5),
        ("gap56_dual137_uniqueness.py",  "Gap 56: Dual-137 uniqueness — 1/α from d=4 (23/23)", 0.5),
        ("gap57_fermi_geometric.py",   "Gap 57: Fermi constant from geometric space (26/26)", 0.5),
        ("gap58_weinberg_d4.py",       "Gap 58: Weinberg angle from d=4 geometry (27/27)", 0.5),
        ("gap59_mass_geometry_explore.py", "Gap 59: Mass ratios from d=4 projective geometry (28/28)", 0.5),
        ("gap60_chemistry_d4.py",      "Gap 60: Chemistry from d=4 geometry", 0.5),
        ("gap61_paracetamol_d4.py",    "Gap 61: Paracetamol d=4 molecular geometry", 0.5),
        ("gap62_molecular_census_d4.py", "Gap 62: Molecular census d=4", 0.5),
        ("gap63_psychoactives_d4.py",  "Gap 63: Psychoactives PG(2,F₃) geometry", 0.5),
        ("gap64_pressure_test_d4.py",  "Gap 64: Pressure test sticky vs non-sticky (12/12)", 0.5),
        ("gap65_extended_pressure_d4.py", "Gap 65: Extended pressure test n=30+30 Monte Carlo", 0.5),
        ("gap66_receptor_evolution_d4.py", "Gap 66: Receptor evolution d=4 signaling lattice", 0.5),
        ("gap67_nachr_geometric_triangle_d4.py", "Gap 67: nAChR geometric triangle ACh-Nic-Var", 0.5),
        ("constraint_analysis.py",     "Constraint analysis: Joint cosmic constraints",  0.3),
        # === gap68+ derived scripts (added 2026-03-12, filenames corrected) ===
        ("gap68_pascal_self_feeding.py",      "Gap 68: Pascal self-feeding (25/25)", 0.3),
        ("gap71_pascal_null_convergence.py",  "Gap 71: Null wall 128=2^7 (24/24)", 0.3),
        ("gap72_schubert_mass_spectrum.py",   "Gap 72: All SM fermion masses from d=4 (50/50)", 0.5),
        ("gap73_gravitational_constant.py",   "Gap 73: G from d=4 geometry (18/18)", 0.3),
        ("gap74_ckm_geometric.py",            "Gap 74: Full CKM matrix from PG(2,F₃) (31/31)", 0.3),
        ("gap75_hierarchy_closure.py",        "Gap 75: C(5,2)×C(4,2)=60 hierarchy (15/15)", 0.3),
        ("gap76_neutrino_seesaw.py",          "Gap 76: Seesaw + PMNS from S₄ (22/22)", 0.3),
        ("gap77_strong_cp_topology.py",       "Gap 77: θ_QCD=0 from Hodge *²=+1 (16/16)", 0.3),
        ("gap78_cosmological_constant.py",    "Gap 78: Ω_Λ=11/16 (16/16)", 0.3),
        ("gap79_inflation_tanh.py",           "Gap 79: n_s, r from tanh² (18/18)", 0.3),
        ("gap80_baryon_asymmetry.py",         "Gap 80: Ω_b=5/96, Sakharov (18/18)", 0.3),
        ("gap81_dark_matter_geometry.py",     "Gap 81: Ω_DM=25/96 (16/16)", 0.3),
        ("gap82_extended_periodic_geometry.py", "Gap 82: Z=128=118+C(5,2) (26/26)", 0.3),
        ("gap85_brt_lagrangian.py",           "Gap 85: L=(1/2)(∂σ)²-V₀tanh²(σ) (19/19)", 0.3),
        ("gap86_falsifiable_predictions.py",  "Gap 86: 7 falsifiable predictions (13/13)", 0.3),
        ("gap87_pmns_schubert.py",     "Gap 87: PMNS from dual PG(2,F₃) (20/20)", 0.3),
        ("gap88_axiom_to_lagrangian.py", "Gap 88: 3 axioms → 7 theorems → L (24/24)", 0.3),
        ("gap89_coupling_unification.py", "Gap 89: All couplings at Q*≈137 GeV (14/14)", 0.3),
        ("gap90_gauge_geometry.py",       "Gap 90: SU(3)×SU(2)×U(1) from PG(2,F₃) (28/28)", 0.5),
        ("gap91_geometric_closure.py", "Gap 91: 21 params from d=4 alone (33/33)", 0.5),
        ("gap92_quantum_geometry.py",  "Gap 92: θ₂₃=15/26, Δ(1/α)=9 (26/26)", 0.3),
        ("gap94_gauge_dynamics.py",    "Gap 94: F_μν from PG(2,F₃) holonomy (32/32)", 0.5),
        ("gap95_fermion_emergence.py", "Gap 95: Spinors + chirality at 0.800 (40/40)", 0.5),
        ("gap96_gravity_from_geometry.py", "Gap 96: Einstein from Poincaré (31/31)", 0.5),
        ("gap97_scale_setting.py",     "Gap 97: Hierarchy exponent 60 (26/26)", 0.3),
        ("gap99_periodic_table_complete.py", "Gap 99: 256=2^(2d) periodic table (42/42)", 0.5),
        ("gap100_frontier_closure.py", "Gap 100: 6 geometric insights (24/24)", 0.5),
        ("gap101_perturbative_amplitudes.py", "Gap 101: Feynman rules from incidence (39/39)", 0.5),
        ("gap102_g_h0_single_anchor.py", "Gap 102: H₀=67.29 from G (10/10)", 0.3),
        ("gap103_omega_b_correction.py", "Gap 103: Ω_b tension = r (20/20)", 0.3),
        ("gap104_convergence_band.py", "Gap 104: r robustness across band (19/19)", 0.3),
        ("gap105_advance_predictions.py", "Gap 105: 12 advance predictions (19/19)", 0.3),
        # === gap69-70: Age/Hubble ===
        ("gap69_brt_age.py",                  "Gap 69: BRT age = 13.80 Gyr", 0.3),
        ("gap70_hubble_tension.py",           "Gap 70: Hubble tension geometry", 0.3),
        # === gap83-84: Pascal/Ancient ===
        ("gap83_pascal_single_loop.py",       "Gap 83: Pascal single loop (16/16)", 0.3),
        ("gap84_ancient_geometry.py",         "Gap 84: Ancient geometry (37/37)", 0.3),
        # === gap93: Forward-looking ===
        ("gap93_forward_looking_edge_cases.py", "Gap 93: Forward-looking edge cases (25/25)", 0.3),
        # === gap98: Hierarchy residual ===
        ("gap98_hierarchy_residual.py",       "Gap 98: Hierarchy residual (16/20)", 0.5),
        # === gap106-116: SETI/Drake ===
        ("gap106_drake_brt_geometric.py",     "Gap 106: BRT geometric Drake equation", 0.3),
        ("gap107_fe_target_selection.py",     "Gap 107: Fe-based SETI target selection", 0.3),
        ("gap108_bounded_hz_53pct.py",        "Gap 108: Bounded HZ at 53% partition", 0.3),
        ("gap109_trappist1_three_in_hz.py",   "Gap 109: TRAPPIST-1 three in HZ", 0.3),
        ("gap110_hz_triad_geometry.py",       "Gap 110: HZ triad geometry", 0.3),
        ("gap111_three_system_filter.py",     "Gap 111: Three-system filter (32/32)", 0.3),
        ("gap112_fe_partition_filter.py",     "Gap 112: Fe partition filter (36/36)", 0.3),
        ("gap113_53_percent_universal.py",    "Gap 113: 53% universal (32/32)", 0.5),
        ("gap114_brt_mond_selection_rule.py", "Gap 114: BRT vs MOND selection (39/39)", 0.5),
        ("gap115_mw_fe_filter_scan.py",       "Gap 115: MW Fe filter scan (39/39)", 0.5),
        ("gap116_n4_drake_closure.py",        "Gap 116: n=4 Drake closure (37/37)", 0.5),
        # === gap117-119: Foam/Orchestrator ===
        ("gap117_geometric_foam.py",          "Gap 117: Geometric foam (40/40)", 0.5),
        ("gap118_cross_verification_protocol.py", "Gap 118: Cross-verification (42/42)", 0.5),
        ("gap119_orchestrator_full_chain.py", "Gap 119: Full-chain orchestrator (86/86)", 1.0),
        # === gap120-122: CMB/PMNS closure ===
        ("gap120_cmb_power_spectrum.py",      "Gap 120: CMB power spectrum (23/23)", 0.5),
        ("gap121_theta13_schubert_bridge.py", "Gap 121: θ₁₃ Schubert bridge (23/23)", 0.3),
        ("gap122_delta_cp_bridge.py",         "Gap 122: δ_CP Schubert bridge (21/21)", 0.3),
        # === gap123-129: Propulsion/Experiment ===
        ("gap123_matter_replicator_energy.py", "Gap 123: Matter replicator energy (42/42)", 0.5),
        ("gap124_hydrogen_replication_experiment.py", "Gap 124: Hydrogen replication (31/31)", 0.3),
        ("gap125_warp_bubble_hydrogen_geometry.py", "Gap 125: Warp bubble H geometry (28/28)", 0.3),
        ("gap126_warp_magnetic_confinement.py", "Gap 126: Warp magnetic confinement (32/32)", 0.3),
        ("gap127_subwarp_propulsion.py",      "Gap 127: Sub-warp propulsion (23/23)", 0.3),
        ("gap128_engine_test_satellite.py",   "Gap 128: Engine test satellite (24/24)", 0.3),
        ("gap129_vasimr_sech2_nozzle.py",     "Gap 129: VASIMR sech² nozzle (26/26)", 0.3),
        # === gap130-134: Orchestrator/Truth ===
        ("gap130_orchestrator_statement.py",  "Gap 130: Orchestrator statement (29/29)", 0.3),
        ("gap131_einstein_engine_unity.py",   "Gap 131: Einstein-engine unity (26/26)", 0.3),
        ("gap132_orchestrator_questions.py",  "Gap 132: Orchestrator questions", 0.3),
        ("gap133_orchestrator_double_loop.py", "Gap 133: Quadruple loop (82/82)", 1.0),
        ("gap134_truth_library_audit.py",     "Gap 134: Truth library audit (45/45)", 0.5),
        # === gap135-138: Fe-Ni/SETI ===
        ("gap135_fe_ni_resolution.py",        "Gap 135: Fe-Ni resolution (27/27)", 0.3),
        ("gap136_fe_ni_hydrogenase_bridge.py", "Gap 136: Fe-Ni biological bridge (46/46)", 0.5),
        ("gap137_fe_ni_seti_filter.py",       "Gap 137: Fe-Ni SETI filter (34/34)", 0.3),
        ("gap138_seti_target_list.py",        "Gap 138: SETI target list (52/52)", 0.5),
        # === gap139-148: Applications/Cosmology ===
        ("gap139_geometric_compression_protocol.py", "Gap 139: Geometric compression protocol", 0.3),
        ("gap140_applied_compression_prompts.py", "Gap 140: Applied compression prompts", 0.3),
        ("gap141_nufit6_geometric_mass_spectrum.py", "Gap 141: NuFIT6 geometric mass spectrum", 0.3),
        ("gap142_enso_tanh_geometry.py",      "Gap 142: ENSO tanh geometry", 0.3),
        ("gap143_enso_prediction_bounds.py",  "Gap 143: ENSO prediction bounds", 0.5),
        ("gap144_master_prediction_registry.py", "Gap 144: Master prediction registry", 0.3),
        ("gap145_starship_heat_shield_geometry.py", "Gap 145: Starship heat shield geometry", 0.3),
        ("gap146_inflation_cmb_test.py",      "Gap 146: Inflation CMB test", 0.3),
        ("gap147_full_cosmology.py",          "Gap 147: Full cosmology", 0.5),
        ("gap148_reionization_halofit.py",    "Gap 148: Reionization halofit", 0.5),
        # === gap149-160: Nuclear/Bounded equilibrium ===
        ("gap149_pair_production_geometry.py", "Gap 149: Pair production geometry (50/50)", 0.5),
        ("gap150_bounded_equilibrium_crossover.py", "Gap 150: Bounded equilibrium (52/52)", 0.5),
        ("gap151_bounded_equilibrium_orchestrator.py", "Gap 151: Bounded equilibrium orchestrator", 0.5),
        ("gap152_qgp_edge_ratio.py",          "Gap 152: QGP edge ratio", 0.3),
        ("gap153_hurricane_tanh_boundary.py", "Gap 153: Hurricane tanh boundary", 0.3),
        ("gap154_earthquake_tanh_boundary.py", "Gap 154: Earthquake tanh boundary", 0.3),
        ("gap155_earthquake_prediction_bounds.py", "Gap 155: Earthquake prediction bounds", 0.3),
        ("gap156_multichannel_composition.py", "Gap 156: Multichannel composition", 0.3),
        ("gap157_kepler220d_locked_weather.py", "Gap 157: Kepler-220d locked weather", 0.3),
        ("gap158_n4_evolutionary_sequence.py", "Gap 158: n=4 evolutionary sequence", 0.3),
        ("gap159_solar_system_candidates.py", "Gap 159: Solar system candidates", 0.3),
        ("gap160_pressure_temperature_filter.py", "Gap 160: Pressure-temperature filter", 0.3),
        # === gap161-169: Optics/Nuclear/Orchestrator ===
        ("gap161_optics_from_tanh.py",        "Gap 161: Optics from tanh (49/49)", 0.5),
        ("gap162_orchestrator_open_questions.py", "Gap 162: Orchestrator open questions", 0.3),
        ("gap163_fission_from_nine_numbers.py", "Gap 163: Fission from nine numbers", 0.3),
        ("gap164_binding_energy_valley.py",   "Gap 164: Binding energy valley", 0.3),
        ("gap165_chain_reaction_geometry.py", "Gap 165: Chain reaction geometry", 0.3),
        ("gap166_emission_probability_space.py", "Gap 166: Emission probability space", 0.3),
        ("gap167_string_dimensions_from_d4.py", "Gap 167: String dimensions from d=4", 0.3),
        ("gap168_orchestrator_sweep.py",      "Gap 168: Orchestrator sweep", 0.3),
        ("gap169_universal_truth_library.py", "Gap 169: Universal truth library", 0.3),
        # === gap170-176: Precision/Propulsion ===
        ("gap170_exotic_magic_numbers.py",    "Gap 170: Exotic magic numbers (29/29)", 0.3),
        ("gap171_tau_muon_mass_ratio.py",     "Gap 171: τ/μ mass ratio (17/17)", 0.3),
        ("gap172_alpha_second_order.py",      "Gap 172: 1/α second order (18/18)", 0.3),
        ("gap173_alpha_s_running.py",         "Gap 173: α_s QCD running (24/24)", 0.3),
        ("gap174_baryon_dm_precision.py",     "Gap 174: Baryon+DM precision (30/30)", 0.3),
        ("gap175_acceleration_time_reality.py", "Gap 175: Acceleration time reality (26/26)", 0.3),
        ("gap176_geometric_engine_blueprint.py", "Gap 176: Geometric engine blueprint (32/32)", 0.3),
        # === gap177-183: Verification/Foam/Precision ===
        ("gap177_joint_probability_falsification.py", "Gap 177: Joint probability falsification", 0.3),
        ("gap178_eprl_vertex_53_percent.py",  "Gap 178: EPRL vertex 53% (35/35)", 0.5),
        ("gap179_toe_fact_check.py",          "Gap 179: ToE fact check", 0.3),
        ("gap180_born_rule_compressed_eprl.py", "Gap 180: Born rule + 8 SL2C runs (60/60)", 0.5),
        ("gap181_sl2cfoam_geometric_closure.py", "Gap 181: SL2C foam geometric closure (50/50)", 0.5),
        ("gap182_hydrogen_helium_geometric_compression.py", "Gap 182: H/He geometric compression", 0.3),
        ("gap183_precision_geometric_orchestrator.py", "Gap 183: 128-bit geometric orchestrator (51/51)", 0.5),
        ("gap184_dimensional_stress_test.py", "Gap 184: Dimensional stress test (24/24)", 0.3),
        ("gap185_observer_dimension_collapse.py", "Gap 185: Observer dimension collapse (25/25)", 0.3),
        ("gap186_seti_observer_signatures.py", "Gap 186: SETI observer signatures (27/27)", 0.3),
        ("gap187_qubit_register_observer.py", "Gap 187: Observer completion d=11 (74/74)", 0.5),
        ("gap188_bounded_softmax_orchestrator.py", "Gap 188: Bounded softmax orchestrator (61/61)", 0.5),
        ("gap189_null_vertex_chain.py", "Gap 189: Null vertex chain (33/33)", 0.5),
        ("gap190_python_absorption.py", "Gap 190: Python absorption (28/28)", 0.3),
        ("gap191_glyph_guided_derivation.py", "Gap 191: Glyph-guided derivation (27/27)", 0.3),
        ("gap192_scattering_cross_sections.py", "Gap 192: Scattering cross-sections (28/28)", 0.3),
        ("gap177_reanchor_truth_library.py", "Gap 177r: Reanchor truth library (46/46)", 0.3),
        ("gap178_complete_glyph_audit.py", "Gap 178a: Complete glyph audit (69/69)", 0.5),
        ("gap193_fermion_uniqueness.py", "Gap 193a: Fermion mass uniqueness", 0.3),
        ("gap193_null_vertex_nufit6_comparison.py", "Gap 193b: Null vertex vs NuFIT 6.0 (15/15)", 0.3),
        ("gap194_neff_scale_resolution.py", "Gap 194a: n_eff scale resolution", 0.3),
        ("gap194_nufit7_prediction.py", "Gap 194b: NuFIT 7.x predictions (5/5)", 0.3),
        ("gap195_sl2cfoam_geometric_comparison.py", "Gap 195: SL2Cfoam geometric comparison", 0.3),
        ("gap196_hawking_self_feeding.py", "Gap 196: Hawking self-feeding", 0.3),
        ("gap197_pharmacology_qubit_measurement.py", "Gap 197: Pharmacology qubit measurement (42/42)", 0.3),
        ("gap198_fermion_mass_nogo.py", "Gap 198: Fermion mass uniqueness no-go (53/53)", 0.3),
        ("gap199_sl2cfoam_benchmark.py", "Gap 199: sl2cfoam benchmark receipt for Gozzini (14/14)", 0.3),
        ("gap202_geometric_binary.py", "Gap 202: Compressed geometric binary (31/31)", 0.3),
        ("gap203_binary_substrate_test.py", "Gap 203: Binary substrate verification (30/30)", 0.3),
        ("gap200_gozzini_sl2cfoam_verification.py", "Gap 200: Gozzini sl2cfoam verification (21/21)", 0.3),
        ("gap201_hawking_saturation_leakage.py", "Gap 201: Hawking saturation leakage (54/54)", 0.3),
        ("gap204_neutrino_mass_splitting.py", "Gap 204: Neutrino mass splitting (35/35)", 0.3),
        ("gap205_top_yukawa_correction.py", "Gap 205: Top Yukawa correction (27/27)", 0.3),
        ("gap206_lambda_qcd_explicit.py", "Gap 206: Λ_QCD explicit (18/18)", 0.3),
        ("gap207_gravitational_anchor.py", "Gap 207: Gravitational anchor (26/26)", 0.3),
        ("gap208_proof_atlas.py", "Gap 208: Proof Atlas 29 lemmas (29/29)", 0.3),
        ("gap222_universal_null_vertex.py", "Gap 222: Universal null vertex (32/32)", 0.3),
        ("gap223_bounded_intelligence.py", "Gap 223: Bounded intelligence (41/41)", 0.3),
        ("gap225_godelian_observer_bound.py", "Gap 225: Godelian observer bound (33/33)", 0.3),
        ("gap226_probability_of_chance.py", "Gap 226: Probability of chance P~10⁻⁶¹", 0.3),
        ("gap227_cmb_galaxy_counts.py", "Gap 227: CMB spectrum χ²/dof=0.06", 0.3),
        ("gap228_primordial_amplitude.py", "Gap 228: Primordial amplitude A_s", 0.3),
        ("gap231_fe_isw_cold_spot.py", "Gap 231: Fe-ISW Cold Spot (14/15)", 0.3),
        ("gap232_primordial_fe_cold_spot.py", "Gap 232: Primordial Fe Cold Spot — self-corrected (11/13)", 0.3),
        ("gap233_bh_interior_cold_spot.py", "Gap 233: BH interior Cold Spot 87% (10/10)", 0.3),
        ("gap234_orchestrator_v2.py", "Gap 234: Orchestrator v2.0 (131/131)", 0.3),
        ("gap235_cold_spot_residual.py", "Gap 235: Cold Spot residual NV(3) bridge (17/17)", 0.3),
        ("gap236_cold_spot_lrd_prediction.py", "Gap 236: LRD prediction for Cold Spot (13/13)", 0.3),
        ("gap237_cold_spot_derived.py", "Gap 237: DERIVED Cold Spot 15/2=7.5× (12/12)", 0.3),
        ("gap_temporal_confusion.py", "Temporal confusion H₀ nested (10/10)", 0.3),
        ("gap_temporal_drift_equation.py", "Temporal drift equation ΔT(z)", 0.3),
        ("gap_d2_propagation.py", "d=2 propagation 4/3 amplification (10/10)", 0.3),
        ("gap_em_pre_universe.py", "EM pre-universe", 0.3),
        ("gap_explosion_birth.py", "Explosion birth Λ problem (10/10)", 0.3),
        ("gap_s8_tension.py", "S₈ tension prediction (11/11)", 0.3),
        ("gap_fe_abundance_falsifier_v2.py", "Fe abundance falsifier v2", 0.3),
        ("gap_little_red_dots.py", "Little Red Dots JWST prediction", 0.3),
        ("gap_holographic_boundary.py", "Holographic boundary", 0.3),
        ("gap_sigma_unification.py", "σ unification", 0.3),
    ],
    "moderate": [
        ("gap6_emcee.py",          "Gap 6: MCMC constraints (57 data points)",  5.0),
        ("gap8_tov.py",            "Gap 8: TOV neutron star mass-radius",       8.0),
        ("gap14_eprl_booster.py",  "Gap 14: EPRL spin-foam booster functions",  5.0),
        ("gap15_gft_kernel.py",    "Gap 15: EPRL-derived GFT kinetic kernel",   8.0),
        ("gap31b_shuffle_deep.py", "Gap 31b: Deep shuffle analysis",           13.0),
        ("gap31f_silicon_full.py", "Gap 31f: Silicon full pipeline",             5.0),
    ],
    "heavy": [
        ("gap5_ms_bounce.py",     "Gap 5: Mukhanov-Sasaki bounce solver",          45.0),
        ("gap7_pantheon_full.py", "Gap 7: Full Pantheon+ covariance MCMC (1617 pts)", 25.0),
        ("gap19_subset_validation.py", "Gap 19: MCMC subset validation (jackknife)", 26.0),
    ],
    "sl2cfoam": [
        ("gap16_sl2cfoam_bridge.jl",    "Gap 16 Bridge: EPRL vertex computation (Julia)", 30.0),
        ("gap16_gpu_validation.jl",     "Gap 16 GPU: Validation suite (Julia)",            5.0),
        ("gap16_full_vertex.py",        "Gap 16: Full EPRL vertex analysis",               5.0),
        ("gap17_normalization_audit.py", "Gap 17: sl2cfoam normalization → M*",            5.0),
    ],
}

# Verification scripts — run after tier with --verify
VERIFY_SCRIPTS = [
    ("test_mstar_propagator.py", "Verify: M* propagator unit tests (24 tests)", 0.1),
    ("verify_all_claims.py",     "Verify: Anti-hallucination claim verification", 15.0),
]


def validate_pipeline_coverage():
    """Check that all gap*.py files on disk are registered in TIERS.

    Returns (ok, missing_from_registry, missing_from_disk) where:
      missing_from_registry = files on disk but not in any tier
      missing_from_disk = files in tiers but not on disk
    """
    # Collect all filenames registered across tiers (+ verify scripts)
    registered = set()
    for tier_scripts in TIERS.values():
        for filename, _display, _est in tier_scripts:
            registered.add(filename)
    for filename, _display, _est in VERIFY_SCRIPTS:
        registered.add(filename)

    # Collect all gap*.py files on disk (root only, not scripts/ or subdirs)
    on_disk = set()
    for path in globmod.glob(os.path.join(REPO_ROOT, "gap*.py")):
        on_disk.add(os.path.basename(path))
    # Also include derive_mstar.py and constraint_analysis.py (non-gap utilities in tiers)
    for name in ("derive_mstar.py", "constraint_analysis.py",
                 "test_mstar_propagator.py", "verify_all_claims.py"):
        if os.path.isfile(os.path.join(REPO_ROOT, name)):
            on_disk.add(name)

    # Only compare .py files from the registry (skip .jl Julia files)
    registered_py = {f for f in registered if f.endswith(".py")}

    missing_from_registry = on_disk - registered_py
    missing_from_disk = registered_py - on_disk

    ok = len(missing_from_registry) == 0 and len(missing_from_disk) == 0
    return ok, sorted(missing_from_registry), sorted(missing_from_disk)


def get_scripts_for_tier(tier_name):
    if tier_name == "all":
        scripts = []
        for t in ("light", "moderate", "heavy"):
            scripts.extend(TIERS[t])
        return scripts
    if tier_name == "quick":
        return [s for s in TIERS["light"] if s[2] <= 0.3]
    return list(TIERS.get(tier_name, []))


def detect_gpu():
    """Detect GPU via nvidia-smi. Returns GPU name or None."""
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
            capture_output=True, text=True, timeout=10,
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip().split("\n")[0]
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    return None


def check_sl2cfoam_ready():
    """Pre-flight checks for sl2cfoam tier. Returns (ready, messages)."""
    messages = []
    ready = True

    # Check Julia
    if not shutil.which("julia"):
        messages.append("ERROR: julia not found on PATH.")
        messages.append("  Install Julia or run: bash run_sl2cfoam_setup.sh")
        ready = False
    else:
        try:
            result = subprocess.run(
                ["julia", "--version"], capture_output=True, text=True, timeout=10,
            )
            messages.append(f"  Julia: {result.stdout.strip()}")
        except (subprocess.TimeoutExpired, OSError):
            messages.append("  Julia: found but --version failed")

    # Check GPU
    gpu_name = detect_gpu()
    if gpu_name:
        messages.append(f"  GPU: {gpu_name}")
    else:
        messages.append("  GPU: none (CPU mode — sl2cfoam will use OpenMP)")

    # Check sl2cfoam installation
    config_path = os.path.join(REPO_ROOT, "gap16_config.json")
    sl2cfoam_dir = os.path.join(REPO_ROOT, "sl2cfoam-next")
    if os.path.isfile(config_path) or os.path.isdir(sl2cfoam_dir):
        messages.append("  sl2cfoam-next: found")
    else:
        messages.append("WARNING: sl2cfoam-next not found.")
        messages.append("  Run: bash run_sl2cfoam_setup.sh")
        # Not fatal — Julia bridge may still work if sl2cfoam is installed elsewhere

    return ready, messages


def get_interpreter(filename):
    """Return the interpreter command for a script file."""
    if filename.endswith(".jl"):
        julia = shutil.which("julia")
        return julia if julia else "julia"
    return sys.executable


def get_scripts_by_name(gap_names):
    all_scripts = {}
    for tier_scripts in TIERS.values():
        for filename, display, est in tier_scripts:
            key = filename.split("_")[0]
            all_scripts[key] = (filename, display, est)
    result = []
    for name in gap_names:
        if name in all_scripts:
            result.append(all_scripts[name])
        else:
            print(f"WARNING: Unknown script '{name}'. Available: {sorted(all_scripts.keys())}")
    return result


def verify_pantheon_data():
    sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))
    from verify_data import verify_all
    return verify_all(quiet=False)


def find_passed_scripts(tier_label):
    """Scan logs/ for most recent summary.json matching tier, return set of passed script names."""
    passed = set()
    if not os.path.isdir(LOGS_DIR):
        return passed
    candidates = sorted(
        d for d in os.listdir(LOGS_DIR)
        if d.startswith("run_") and d.endswith(f"_{tier_label}")
        and os.path.isdir(os.path.join(LOGS_DIR, d))
    )
    if not candidates:
        return passed
    latest = os.path.join(LOGS_DIR, candidates[-1], "summary.json")
    if not os.path.isfile(latest):
        return passed
    try:
        with open(latest) as f:
            summary = json.load(f)
        for r in summary.get("results", summary.get("scripts", [])):
            if r.get("status") == "PASS":
                passed.add(r["script"])
    except (json.JSONDecodeError, KeyError):
        pass
    return passed


def run_script(script_path, log_path, timeout=7200, cuda_mode=None):
    """Run a script and capture output.

    cuda_mode: True = force GPU, False = force CPU, None = auto-detect.
    """
    start = time.time()
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"
    script_name = os.path.basename(script_path)
    interpreter = get_interpreter(script_name)

    # Propagate CUDA preference via environment variable
    if cuda_mode is not None:
        env["BRT_CUDA"] = "1" if cuda_mode else "0"
        # For Julia scripts, also set CUDA preference
        if script_name.endswith(".jl"):
            env["JULIA_CUDA_MEMORY_POOL"] = "none" if not cuda_mode else "cuda"

    try:
        result = subprocess.run(
            [interpreter, script_path],
            cwd=REPO_ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            env=env,
            timeout=timeout,
        )
        returncode = result.returncode
        output = result.stdout
    except subprocess.TimeoutExpired:
        returncode = -1
        output = f"TIMEOUT: Script exceeded {timeout // 60}-minute limit.\n"

    elapsed = time.time() - start

    with open(log_path, "w") as f:
        f.write(f"# Script: {os.path.basename(script_path)}\n")
        f.write(f"# Started: {datetime.now(timezone.utc).isoformat()}\n")
        f.write(f"# Elapsed: {elapsed:.1f}s\n")
        f.write(f"# Return code: {returncode}\n")
        f.write(f"# {'='*60}\n\n")
        f.write(output)

    return {
        "script": os.path.basename(script_path),
        "returncode": returncode,
        "elapsed_seconds": round(elapsed, 1),
        "log_file": os.path.basename(log_path),
        "status": "PASS" if returncode == 0 else "FAIL",
    }


def main():
    parser = argparse.ArgumentParser(description="Run BRT analysis pipeline")
    parser.add_argument(
        "--tier", choices=["light", "moderate", "heavy", "sl2cfoam", "all", "quick"],
        help="Run all scripts in the specified tier (quick = light scripts ≤0.3 min)",
    )
    parser.add_argument(
        "--gap", nargs="+",
        help="Run specific gap scripts (e.g., gap1 gap7)",
    )
    parser.add_argument(
        "--verify", action="store_true",
        help="Run verification after tier (test_mstar_propagator + verify_all_claims)",
    )
    parser.add_argument(
        "--skip-verify", action="store_true",
        help="Skip Pantheon data verification before heavy runs",
    )
    parser.add_argument(
        "--solace", action="store_true",
        help="Emit .solace tamper-evident provenance chain for pipeline results",
    )
    parser.add_argument(
        "--cuda", action="store_true",
        help="Force GPU/CUDA mode for all GPU-capable scripts (sets BRT_CUDA=1)",
    )
    parser.add_argument(
        "--cpu", action="store_true",
        help="Force CPU-only mode for all scripts (sets BRT_CUDA=0, disables JAX GPU)",
    )
    parser.add_argument(
        "--check", action="store_true",
        help="Validate pipeline coverage (all gap*.py registered) without running scripts",
    )
    parser.add_argument(
        "--chunk", type=int, default=0,
        help="Run only N scripts per invocation, then exit (0=all)",
    )
    parser.add_argument(
        "--offset", type=int, default=0,
        help="Skip first M scripts (for manual chunked resume)",
    )
    parser.add_argument(
        "--resume", action="store_true",
        help="Resume from last run: skip scripts that already passed",
    )
    args = parser.parse_args()

    if args.check:
        print("=" * 60)
        print("PIPELINE COVERAGE CHECK")
        print("=" * 60)
        ok, missing_reg, missing_disk = validate_pipeline_coverage()
        if missing_reg:
            print(f"\n  Files on disk but NOT in pipeline registry ({len(missing_reg)}):")
            for f in missing_reg:
                print(f"    - {f}")
        if missing_disk:
            print(f"\n  Files in registry but NOT on disk ({len(missing_disk)}):")
            for f in missing_disk:
                print(f"    - {f}")
        if ok:
            print("\n  All gap scripts accounted for. Coverage: OK")
        else:
            print(f"\n  MISMATCH: {len(missing_reg)} unregistered, {len(missing_disk)} missing")
        sys.exit(0 if ok else 1)

    if args.cuda and args.cpu:
        print("ERROR: --cuda and --cpu are mutually exclusive.")
        sys.exit(1)

    if not args.tier and not args.gap:
        parser.print_help()
        sys.exit(1)

    if args.gap:
        scripts = get_scripts_by_name(args.gap)
        tier_label = "custom"
    else:
        scripts = get_scripts_for_tier(args.tier)
        tier_label = args.tier

    if not scripts:
        print("ERROR: No scripts selected.")
        sys.exit(1)

    # --resume: filter out already-passed scripts from last run
    total_before_filter = len(scripts)
    if args.resume and tier_label != "custom":
        already_passed = find_passed_scripts(tier_label)
        if already_passed:
            scripts = [s for s in scripts if s[0] not in already_passed]
            skipped = total_before_filter - len(scripts)
            print(f"  Resume: skipping {skipped} already-passed scripts "
                  f"({len(scripts)} remaining)")
            if not scripts:
                print("All scripts already passed. Nothing to run.")
                sys.exit(0)

    # --offset: skip first M scripts
    if args.offset > 0:
        scripts = scripts[args.offset:]

    # --chunk: run only N scripts
    total_in_tier = len(scripts)
    if args.chunk > 0:
        scripts = scripts[:args.chunk]

    # sl2cfoam pre-flight checks
    is_sl2cfoam = (tier_label == "sl2cfoam")
    if is_sl2cfoam:
        print("=" * 60)
        print("sl2cfoam pre-flight checks")
        print("=" * 60)
        ready, messages = check_sl2cfoam_ready()
        for msg in messages:
            print(msg)
        if not ready:
            sys.exit(1)
        print()

    # Verify Pantheon data before heavy runs
    needs_heavy = any("gap7" in s[0] or "gap5" in s[0] for s in scripts)
    if needs_heavy and not args.skip_verify:
        print("=" * 60)
        print("Verifying Pantheon+ data integrity...")
        print("=" * 60)
        if not verify_pantheon_data():
            print("\nERROR: Data verification failed. Use --skip-verify to bypass.")
            sys.exit(1)
        print()

    # Create timestamped output directory
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    run_dir = os.path.join(LOGS_DIR, f"run_{timestamp}_{tier_label}")
    os.makedirs(run_dir, exist_ok=True)

    total_est = sum(s[2] for s in scripts)
    if args.verify:
        total_est += sum(s[2] for s in VERIFY_SCRIPTS)

    print("=" * 60)
    print("BRT Pipeline Runner")
    print(f"  Tier:      {tier_label}")
    scripts_label = str(len(scripts))
    if args.chunk > 0:
        scripts_label += f" (chunk of {args.chunk}, offset {args.offset})"
    print(f"  Scripts:   {scripts_label}")
    if args.verify:
        print(f"  Verify:    {len(VERIFY_SCRIPTS)} scripts after tier")
    print(f"  Estimated: {total_est:.0f} min")
    print(f"  Output:    {run_dir}")

    # Determine CUDA mode: True=force GPU, False=force CPU, None=auto
    if args.cuda:
        cuda_mode = True
    elif args.cpu:
        cuda_mode = False
    else:
        cuda_mode = None

    # Show GPU info
    gpu_name = detect_gpu()
    if args.cuda:
        if gpu_name:
            print(f"  GPU:       {gpu_name} (--cuda: forced ON)")
        else:
            print("  GPU:       none detected (--cuda: will attempt JAX CPU fallback)")
    elif args.cpu:
        print("  GPU:       disabled (--cpu: forced CPU-only)")
    elif gpu_name:
        print(f"  GPU:       {gpu_name} (auto-detect)")
    elif is_sl2cfoam:
        print("  GPU:       none (CPU mode)")

    # Show which scripts will use GPU
    if cuda_mode is not None:
        gpu_scripts = [s[0] for s in scripts if s[0] in GPU_CAPABLE_SCRIPTS]
        if gpu_scripts:
            mode_label = "GPU" if cuda_mode else "CPU-only"
            print(f"  {mode_label}:    {', '.join(gpu_scripts)}")

    print("=" * 60)

    # Initialize .solace chain if requested
    solace_chain = None
    author_fields = {}
    if args.solace and HAS_SOLACE:
        solace_chain = SolaceChain(chain_prefix=f"BRT-PIPELINE-{tier_label.upper()}")
        # Load author identity if anchor exists
        author_anchor = SolaceAuthorAnchor(
            "0009-0004-8489-0449", "Stu Art", github="WpOpenClaw"
        )
        valid, _ = author_anchor.verify()
        if valid:
            author_fields = author_anchor.author_fields()

    results = []
    overall_start = time.time()

    # Use longer timeout for sl2cfoam (Julia vertex computation can take 30+ min)
    script_timeout = 3600 if is_sl2cfoam else 7200

    for i, (filename, display, est_min) in enumerate(scripts, 1):
        script_path = os.path.join(REPO_ROOT, filename)
        # Handle both .py and .jl extensions
        base = filename.rsplit(".", 1)[0]
        log_name = base + ".log"
        log_path = os.path.join(run_dir, log_name)

        print(f"\n[{i}/{len(scripts)}] {display}")
        print(f"  Est: {est_min:.0f} min | {filename}")

        if not os.path.isfile(script_path):
            print(f"  SKIP: {script_path} not found")
            results.append({
                "script": filename, "status": "SKIP",
                "returncode": -1, "elapsed_seconds": 0,
                "log_file": "",
            })
            continue

        # Only pass cuda_mode to GPU-capable scripts
        script_cuda = cuda_mode if filename in GPU_CAPABLE_SCRIPTS else None
        result = run_script(script_path, log_path, timeout=script_timeout,
                            cuda_mode=script_cuda)
        results.append(result)
        if script_cuda is not None:
            mode_tag = " [GPU]" if script_cuda else " [CPU]"
        else:
            mode_tag = ""
        print(f"  {result['status']} ({result['elapsed_seconds']:.1f}s){mode_tag}")

        # Add to .solace chain
        if solace_chain is not None:
            solace_name = base  # filename without extension
            block_fields = {
                "EVENT": "PIPELINE_SCRIPT_COMPLETED",
                "SCRIPT": filename,
                "STATUS": result["status"],
                "ELAPSED": f"{result['elapsed_seconds']}s",
                "RETURN_CODE": str(result["returncode"]),
                "LOG_FILE": result.get("log_file", ""),
            }
            block_fields.update(author_fields)
            solace_chain.add(
                filename=f"pipeline.{solace_name}.solace",
                fields=block_fields,
            )

    # --verify: run verification scripts after tier
    if args.verify:
        print("\n" + "=" * 60)
        print("VERIFICATION PHASE")
        print("=" * 60)
        for j, (vfile, vdisplay, vest) in enumerate(VERIFY_SCRIPTS, 1):
            vpath = os.path.join(REPO_ROOT, vfile)
            vbase = vfile.rsplit(".", 1)[0]
            vlog = os.path.join(run_dir, vbase + ".log")

            print(f"\n[V{j}/{len(VERIFY_SCRIPTS)}] {vdisplay}")
            print(f"  Est: {vest:.0f} min | {vfile}")

            if not os.path.isfile(vpath):
                print(f"  SKIP: {vpath} not found")
                results.append({
                    "script": vfile, "status": "SKIP", "phase": "verify",
                    "returncode": -1, "elapsed_seconds": 0, "log_file": "",
                })
                continue

            vresult = run_script(vpath, vlog)
            vresult["phase"] = "verify"
            results.append(vresult)
            print(f"  {vresult['status']} ({vresult['elapsed_seconds']:.1f}s)")

            if solace_chain is not None:
                block_fields = {
                    "EVENT": "PIPELINE_VERIFY_COMPLETED",
                    "SCRIPT": vfile,
                    "STATUS": vresult["status"],
                    "ELAPSED": f"{vresult['elapsed_seconds']}s",
                    "RETURN_CODE": str(vresult["returncode"]),
                }
                block_fields.update(author_fields)
                solace_chain.add(
                    filename=f"pipeline.{vbase}.solace",
                    fields=block_fields,
                )

    overall_elapsed = time.time() - overall_start

    summary = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tier": tier_label,
        "total_elapsed_seconds": round(overall_elapsed, 1),
        "results": results,
        "passed": sum(1 for r in results if r["status"] == "PASS"),
        "failed": sum(1 for r in results if r["status"] == "FAIL"),
        "skipped": sum(1 for r in results if r["status"] == "SKIP"),
        "verified": args.verify,
    }
    if gpu_name or args.cuda or is_sl2cfoam:
        summary["gpu"] = gpu_name or "none"
    if cuda_mode is not None:
        summary["cuda_mode"] = "gpu" if cuda_mode else "cpu"
    summary_path = os.path.join(run_dir, "summary.json")
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)

    # Also write to public/results/ for easy git upload via browser
    public_dir = os.path.join(REPO_ROOT, "public", "results")
    os.makedirs(public_dir, exist_ok=True)
    public_summary = os.path.join(public_dir, f"pipeline-{tier_label}.json")
    with open(public_summary, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"  -> Also wrote {public_summary}")

    print("\n" + "=" * 60)
    print("PIPELINE SUMMARY")
    print("=" * 60)
    print(f"  Total time: {overall_elapsed / 60:.1f} min")
    print(f"  Passed:     {summary['passed']}/{len(results)}")
    if summary["failed"]:
        print(f"  Failed:     {summary['failed']}")
        for r in results:
            if r["status"] == "FAIL":
                print(f"    - {r['script']}")
    if summary["skipped"]:
        print(f"  Skipped:    {summary['skipped']}")
    print(f"  Results:    {run_dir}")

    # Show chunk progress if applicable
    if args.chunk > 0:
        remaining = total_in_tier - len(scripts)
        next_offset = args.offset + len(scripts)
        if remaining > 0:
            print(f"\n  CHUNK: ran {len(scripts)}/{total_in_tier} scripts")
            print(f"  REMAINING: {remaining} scripts")
            print(f"  NEXT: --tier {tier_label} --chunk {args.chunk} "
                  f"--offset {next_offset}")
            print(f"  OR:   --tier {tier_label} --chunk {args.chunk} --resume")
        else:
            print(f"\n  CHUNK: all {len(scripts)} scripts completed")

    print("=" * 60)

    # Save .solace provenance chain
    if solace_chain is not None:
        solace_path = os.path.join(run_dir, "provenance.solace")
        solace_file, json_file = solace_chain.save(solace_path)
        valid, errors = solace_chain.verify_all()
        print(f"\n.solace provenance chain: {solace_file}")
        print(f"  Blocks: {len(solace_chain.blocks)}")
        print(f"  Chain integrity: {'VALID' if valid else 'BROKEN'}")
        if errors:
            for err in errors:
                print(f"  ERROR: {err}")
        print(f"  JSON metadata: {json_file}")

    sys.exit(1 if summary["failed"] > 0 else 0)


if __name__ == "__main__":
    main()
