#!/usr/bin/env bash
# run_brt.sh — One-shot BRT pipeline runner
#
# Runs gap scripts in priority order:
#   1. Symbolic integrity check (instant)
#   2. Core derived results (M*, EPRL chain, constraints)
#   3. Discovery engine (Fe/C/Si scanner)
#   4. Remaining light tier
#   5. Moderate tier
#   6. Heavy tier (optional, --heavy flag)
#   7. Export results to JSON
#   8. Verification (optional, --verify flag)
#
# Usage:
#   bash run_brt.sh              # light + moderate + export (~55 min)
#   bash run_brt.sh --light      # light + export only (~12 min)
#   bash run_brt.sh --heavy      # everything including heavy (~150 min)
#   bash run_brt.sh --verify     # add verification pass
#   bash run_brt.sh --all        # heavy + verify (full run)
#
# Run logs go to: logs/run_<timestamp>_priority/
# JSON exports to: public/results/ + src/data/python-results/

set -euo pipefail

cd "$(dirname "$0")"

# Source environment if available
if [[ -f "$HOME/BRT/env.sh" ]]; then
  source "$HOME/BRT/env.sh"
fi

# Fallback: activate venv directly if env.sh didn't
if [[ -z "${VIRTUAL_ENV:-}" && -f ".venv/bin/activate" ]]; then
  source .venv/bin/activate
fi

PYTHON="${PYTHON:-python3}"

# Fail fast: check that Python has required packages
if ! "$PYTHON" -c "import numpy, scipy, mpmath" 2>/dev/null; then
  echo ""
  echo "ERROR: Python packages missing (numpy, scipy, or mpmath not found)."
  echo ""
  echo "If you ran installer.sh, activate the environment first:"
  echo "  source ~/BRT/env.sh"
  echo ""
  echo "If you haven't run the installer yet:"
  echo "  ./installer.sh"
  echo ""
  echo "Or install packages manually:"
  echo "  pip install -r requirements.txt"
  echo ""
  exit 1
fi

RUN_HEAVY=0
RUN_VERIFY=0
LIGHT_ONLY=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --heavy)  RUN_HEAVY=1; shift ;;
    --verify) RUN_VERIFY=1; shift ;;
    --light)  LIGHT_ONLY=1; shift ;;
    --all)    RUN_HEAVY=1; RUN_VERIFY=1; shift ;;
    -h|--help)
      echo "Usage: bash run_brt.sh [--light|--heavy|--all] [--verify]"
      echo "  (default)   light + moderate + export (~55 min)"
      echo "  --light     light + export only (~12 min)"
      echo "  --heavy     everything including heavy tier (~150 min)"
      echo "  --verify    add verification pass at the end"
      echo "  --all       heavy + verify (full run)"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

TIMESTAMP=$(date +"%Y-%m-%d_%H%M%S")
RUN_DIR="logs/run_${TIMESTAMP}_priority"
mkdir -p "$RUN_DIR"

LOG="$RUN_DIR/run_brt.log"
PASS=0
FAIL=0
SKIP=0
TOTAL_START=$SECONDS

log() { echo "[$(date +'%H:%M:%S')] $*" | tee -a "$LOG"; }

run_script() {
  local script="$1"
  local label="$2"

  if [[ ! -f "$script" ]]; then
    log "  SKIP: $script not found"
    SKIP=$((SKIP + 1))
    return 0
  fi

  local base="${script%.*}"
  local logfile="$RUN_DIR/${base//\//_}.log"
  local start=$SECONDS

  log "  Running $label ($script)..."

  if MPLBACKEND=Agg "$PYTHON" "$script" 2>&1 | tee "$logfile"; then
    local elapsed=$(( SECONDS - start ))
    log "  PASS (${elapsed}s)"
    PASS=$((PASS + 1))
  else
    local elapsed=$(( SECONDS - start ))
    log "  FAIL (${elapsed}s) — see $logfile"
    FAIL=$((FAIL + 1))
  fi
}

# ── Phase 0: Symbolic integrity (instant) ────────────────────
log "============================================================"
log "BRT Priority Pipeline — $(date)"
log "============================================================"
log ""
log "Phase 0: Symbolic integrity check"
if "$PYTHON" scripts/verify_symbolic_integrity.py >> "$LOG" 2>&1; then
  log "  Symbolic integrity: PASS"
else
  log "  Symbolic integrity: FAIL — continuing anyway"
fi

# ── Phase 1: Core derived (highest priority) ─────────────────
log ""
log "Phase 1: Core derived results (~2 min)"
log "────────────────────────────────────────"
run_script "derive_mstar.py"              "M* first-principles derivation"
run_script "gap14_eprl_booster.py"        "EPRL spin-foam booster functions"
run_script "gap22_alpha_k_derivation.py"  "alpha_k derivation (3D->4D bridge)"
run_script "gap21_dl_corrections.py"      "Higher-Dl vertex + glyph compression"
run_script "gap13_zgrav_predictions.py"   "Max gravitational redshift predictions"
run_script "constraint_analysis.py"       "Joint cosmic constraints"

# ── Phase 2: Observational constraints ────────────────────────
log ""
log "Phase 2: Observational constraints (~3 min)"
log "────────────────────────────────────────"
run_script "gap1_integral.py"             "Rapidity integral & Pade"
run_script "gap3_sensitivity.py"          "Curvature bridging sensitivity"
run_script "gap4_desi_mcmc.py"            "DESI DR2 BAO constraints"
run_script "gap29_bounded_friedmann.py"   "Bounded-response Friedmann equation"

# ── Phase 3: Discovery engine (Fe/C/Si scanner) ──────────────
log ""
log "Phase 3: Discovery engine — ratio scanner (~5 min)"
log "────────────────────────────────────────"
run_script "gap25_iron_unified.py"        "Iron cross-domain BRT validation"
run_script "gap26_iron_geometry.py"        "Iron geometric fingerprint"
run_script "gap27_iron_deep.py"            "Iron deep structure"
run_script "gap28_ratio_clusters.py"       "Iron ratio cluster analysis"
run_script "gap30_carbon_universality.py"  "Carbon universality test"
run_script "gap31_carbon_geometry.py"      "Carbon deep geometry"
run_script "gap31c_convergence_bootstrap.py" "Convergence index bootstrap"
run_script "gap31d_alpha_k_universality.py"  "alpha_k universality"
run_script "gap31e_silicon_geometry.py"    "Silicon deep geometry"

# ── Phase 4: Remaining light tier ─────────────────────────────
log ""
log "Phase 4: Remaining light tier (~4 min)"
log "────────────────────────────────────────"
run_script "gap9_sparc.py"                "SPARC rotation curves"
run_script "gap10_qcd_phase.py"           "QCD phase transition"
run_script "gap12_atomic_nist.py"         "Atomic ionisation (NIST)"
run_script "gap18_bounded_training.py"    "Bounded drift training dynamics"
run_script "gap20_symbolic_patterns.py"   "Cross-domain symbolic patterns"
run_script "gap23_hierarchy_bridge.py"    "Planck-to-IR hierarchy bridge"
run_script "gap24_geometric_universality.py" "f(z)=1/(2pi) + bounded Lorenz"

# ── Phase 5: 1/24 trilogy + pentalogy + hexalogy ─────────────
log ""
log "Phase 5: 1/24 trilogy + pentalogy + hexalogy (~4 min)"
log "────────────────────────────────────────"
# 1/24 trilogy
run_script "gap32_rho_kappa_geometry.py"   "rho_kappa geometric pattern matching"
run_script "gap33_one_24th_derivation.py"  "1/24 correction derivation"
run_script "gap34_pairwise_proof.py"       "Pairwise face correlation proof"
# Pentalogy: algebraic uniqueness (60/60, derived)
run_script "gap35_rapidity_composition.py" "Rapidity composition law"
run_script "gap36_hyperbolic_geometry.py"  "Hyperbolic geometry of bounded drift"
run_script "gap37_lie_algebra.py"          "Lie algebra classification (16/16)"
run_script "gap38_information_geometry.py" "Fisher=Poincare metric (10/10)"
run_script "gap39_heat_kernel.py"          "Heat kernel + emergence threshold (11/11)"
# Hexalogy: verification substrates
run_script "gap40_information_compression.py"  "Entropy gap compression (6/6)"
run_script "gap40b_roundtrip_transcode.py"     "Round-trip transcode (12/12)"
run_script "gap40c_boiling_point.py"           "Three-threshold cascade (15/15)"
run_script "gap40d_grok_absorption.py"         "Grok hexalogy absorption (19/19)"

# ── Phase 5b: n_eff + Pascal + periodic table (~3 min) ───────
log ""
log "Phase 5b: n_eff, Pascal, periodic table"
log "────────────────────────────────────────"
# n_eff series
run_script "gap41_neff_scale_geometry.py"       "n_eff scale-dependence from glyph geometry"
run_script "gap41_geometric_navigation.py"      "Non-neural substrate verification"
run_script "gap42_composite_vertex.py"          "Composite vertex N=15=C(6,2)"
run_script "gap43_simplex_combinatorics.py"     "4!+1=25; j0=5/2 unique to d=4"
# Pascal / periodic table (102/102)
run_script "gap44_periodic_table_geometry.py"   "Periodic table as geometric object"
run_script "gap44b_grandfather_geometry.py"     "Pascal's triangle at d=4"
run_script "gap44c_master_object.py"            "Pascal 3 views"
run_script "gap44d_pisano_node.py"              "Pisano period = node symmetry"
run_script "gap45_grok_pascal.py"               "Blind Pascal decompression (28/28)"
run_script "gap45_water_geometry.py"            "Water as geometric object"
run_script "gap46_luca_genesis.py"              "LUCA genesis information architecture"

# ── Phase 5c: SETI/Fermi (~5 min) ────────────────────────────
log ""
log "Phase 5c: SETI/Fermi geometric constraints"
log "────────────────────────────────────────"
run_script "gap47_spacetime_sigma.py"           "Spacetime sigma generator framework"
run_script "gap47b_branch_classifier.py"        "Galaxy branch classification"
run_script "gap47c_branch_ratio_scan.py"        "Branch partition ratio A/D ~ 7/8"
run_script "gap47d_iron_selection.py"           "Iron enrichment in accel branch"
run_script "gap47e_crossover_surface.py"        "Crossover radius phase boundary"
run_script "gap47f_fermi_geometry.py"           "BRT geometric Fermi constraints (7/7)"
run_script "gap47g_drake_brt.py"                "BRT-modified Drake equation (8/8)"
run_script "gap48_seti_stratification.py"       "SETI target stratification"
run_script "gap48b_exotica_analysis.py"         "Breakthrough Listen Exotica analysis"
run_script "gap48c_habcat_stratification.py"    "HabCat 17,129 stars (10/10)"
run_script "gap48d_partition_geometry.py"       "53% triple coincidence"
run_script "gap48e_fermi_recalculation.py"      "Validated Fermi recalculation (10/10)"

# ── Phase 5d: Antimatter + force unification (~5 min) ────────
log ""
log "Phase 5d: Antimatter, forces, capstone"
log "────────────────────────────────────────"
run_script "gap49_brt_blackhole.py"             "Universe inside BRT black hole (10/10)"
run_script "gap49b_seti_triad.py"               "SETI geometric triad (10/10)"
run_script "gap49c_first_principles.py"         "First-principles derivation (20/20)"
run_script "gap49d_candidate_planets.py"        "Candidate planets (5/5)"
run_script "gap49e_quantum_cosmic_web.py"       "Quantum cosmic web (8/8)"
run_script "gap49f_antimatter_geometry.py"      "Antimatter geometry (12/12)"
run_script "gap49g_antimatter_boundary.py"      "Antimatter boundary S1 topology (10/10)"
run_script "gap49h_antimatter_recycling.py"     "Black hole matter recycling (12/12)"
run_script "gap49i_anti_iron.py"                "Master glyph polarity-independent (11/11)"
run_script "gap50_force_unification.py"         "Four forces, one glyph (12/12)"

# ── Phase 5e: Capstone — Z=118 + couplings (~2 min) ─────────
log ""
log "Phase 5e: Z=118 capstone + coupling constants"
log "────────────────────────────────────────"
run_script "gap51_z118_pascal_identity.py"      "Z=118 from Pascal identity at d=4 (20/20)"
run_script "gap52_grok_z118_absorption.py"      "Grok Z=118 absorption — substrate #10 (11/11)"
run_script "gap53_higgs_pascal.py"              "Higgs field in Pascal's triangle (16/17)"
run_script "gap54_luca_pascal.py"               "Genetic code from Pascal at d=4 (26/26)"
run_script "gap55_coupling_pascal.py"           "Coupling constants from Pascal windows (15/15)"
run_script "gap56_dual137_uniqueness.py"        "Dual-137 uniqueness — 1/alpha from d=4 (23/23)"
run_script "gap57_fermi_geometric.py"           "Fermi constant from geometric space (26/26)"
run_script "gap58_weinberg_d4.py"              "Weinberg angle from d=4 geometry (27/27)"
run_script "gap59_mass_geometry_explore.py"    "Mass ratios from d=4 projective geometry (28/28)"

# ── Phase 5f: Chemistry & molecular geometry (~5 min) ─────────
log ""
log "Phase 5f: Chemistry, molecular geometry, receptor evolution"
log "────────────────────────────────────────"
run_script "gap60_chemistry_d4.py"                "Chemistry from d=4 geometry"
run_script "gap61_paracetamol_d4.py"              "Paracetamol d=4 molecular geometry"
run_script "gap62_molecular_census_d4.py"         "Molecular census d=4"
run_script "gap63_psychoactives_d4.py"            "Psychoactives PG(2,F₃) geometry"
run_script "gap64_pressure_test_d4.py"            "Pressure test sticky vs non-sticky (12/12)"
run_script "gap65_extended_pressure_d4.py"        "Extended pressure test n=30+30 Monte Carlo"
run_script "gap66_receptor_evolution_d4.py"       "Receptor evolution d=4 consciousness lattice"
run_script "gap67_nachr_geometric_triangle_d4.py" "nAChR geometric triangle ACh-Nic-Var"

# ── Phase 5g: Pascal self-feeding + null/masses (~3 min) ──────
log ""
log "Phase 5g: Pascal self-feeding, null convergence, fermion masses"
log "────────────────────────────────────────"
run_script "gap68_pascal_self_feeding.py"         "Pascal self-feeding (25/25)"
run_script "gap71_pascal_null_convergence.py"     "Null wall 128=2^7 (24/24)"
run_script "gap72_schubert_mass_spectrum.py"      "All SM fermion masses from d=4 (50/50)"

# ── Phase 5h: Gravity, CKM, hierarchy, neutrinos (~3 min) ────
log ""
log "Phase 5h: Gravity, CKM, hierarchy, neutrinos, strong CP"
log "────────────────────────────────────────"
run_script "gap73_gravitational_constant.py"      "G from d=4 geometry (18/18)"
run_script "gap74_ckm_geometric.py"               "Full CKM matrix from PG(2,F₃) (31/31)"
run_script "gap75_hierarchy_closure.py"           "C(5,2)×C(4,2)=60 hierarchy (15/15)"
run_script "gap76_neutrino_seesaw.py"             "Seesaw + PMNS from S₄ (22/22)"
run_script "gap77_strong_cp_topology.py"          "θ_QCD=0 from Hodge *²=+1 (16/16)"

# ── Phase 5i: Cosmology closure (~3 min) ──────────────────────
log ""
log "Phase 5i: Cosmological constant, inflation, baryogenesis, dark matter"
log "────────────────────────────────────────"
run_script "gap78_cosmological_constant.py"       "Ω_Λ=11/16 (16/16)"
run_script "gap79_inflation_tanh.py"              "n_s, r from tanh² (18/18)"
run_script "gap80_baryon_asymmetry.py"            "Ω_b=5/96, Sakharov (18/18)"
run_script "gap81_dark_matter_geometry.py"        "Ω_DM=25/96 (16/16)"
run_script "gap82_extended_periodic_geometry.py"  "Z=128=118+C(5,2) (26/26)"

# ── Phase 5j: Foundations + dynamics (~5 min) ─────────────────
log ""
log "Phase 5j: Lagrangian, predictions, gauge dynamics, fermions, gravity"
log "────────────────────────────────────────"
run_script "gap85_brt_lagrangian.py"              "L=(1/2)(∂σ)²-V₀tanh²(σ) (19/19)"
run_script "gap86_falsifiable_predictions.py"     "7 falsifiable predictions (13/13)"
run_script "gap87_pmns_schubert.py"               "PMNS from dual PG(2,F₃) (20/20)"
run_script "gap88_axiom_to_lagrangian.py"         "3 axioms → 7 theorems → L (24/24)"
run_script "gap89_coupling_unification.py"        "All couplings at Q*≈137 GeV (14/14)"
run_script "gap90_gauge_geometry.py"              "SU(3)×SU(2)×U(1) from PG(2,F₃) (28/28)"
run_script "gap91_geometric_closure.py"           "21 params from d=4 alone (33/33)"
run_script "gap92_quantum_geometry.py"            "θ₂₃=15/26, Δ(1/α)=9 (26/26)"
run_script "gap94_gauge_dynamics.py"              "F_μν from PG(2,F₃) holonomy (32/32)"
run_script "gap95_fermion_emergence.py"           "Spinors + chirality at 0.800 (40/40)"
run_script "gap96_gravity_from_geometry.py"       "Einstein from Poincaré (31/31)"

# ── Phase 5k: Scale setting + frontier (~5 min) ──────────────
log ""
log "Phase 5k: Scale setting, periodic table, frontier, amplitudes, predictions"
log "────────────────────────────────────────"
run_script "gap97_scale_setting.py"               "Hierarchy exponent 60 (26/26)"
run_script "gap99_periodic_table_complete.py"     "256=2^(2d) periodic table (42/42)"
run_script "gap100_frontier_closure.py"           "6 geometric insights (24/24)"
run_script "gap101_perturbative_amplitudes.py"    "Feynman rules from incidence (39/39)"
run_script "gap102_g_h0_single_anchor.py"         "H₀=67.29 from G (10/10)"
run_script "gap103_omega_b_correction.py"         "Ω_b tension = r (20/20)"
run_script "gap104_convergence_band.py"           "r robustness across band (19/19)"
run_script "gap105_advance_predictions.py"        "12 advance predictions (19/19)"

# ── Phase 6: Moderate tier (skip if --light) ──────────────────
if [[ "$LIGHT_ONLY" -eq 0 ]]; then
  log ""
  log "Phase 6: Moderate tier (~44 min)"
  log "────────────────────────────────────────"
  run_script "gap6_emcee.py"              "MCMC constraints (57 pts)"
  run_script "gap8_tov.py"                "TOV neutron star mass-radius"
  run_script "gap15_gft_kernel.py"        "EPRL-derived GFT kinetic kernel"
  # gap16/gap17 require sl2cfoam-next (Julia) — not in default pipeline
  run_script "gap31b_shuffle_deep.py"     "Deep shuffle analysis"
  run_script "gap31f_silicon_full.py"     "Silicon full pipeline"
fi

# ── Phase 7: Heavy tier (only with --heavy or --all) ─────────
if [[ "$RUN_HEAVY" -eq 1 ]]; then
  log ""
  log "Phase 7: Heavy tier (~96 min)"
  log "────────────────────────────────────────"
  run_script "gap5_ms_bounce.py"          "Mukhanov-Sasaki bounce solver"
  run_script "gap7_pantheon_full.py"      "Full Pantheon+ covariance MCMC"
  run_script "gap19_subset_validation.py" "MCMC subset validation (jackknife)"
fi

# ── Phase 8: Export results to JSON ───────────────────────────
log ""
log "Phase 8: Exporting results to JSON"
log "────────────────────────────────────────"
if "$PYTHON" scripts/export_results.py >> "$LOG" 2>&1; then
  log "  Export: PASS"
else
  log "  Export: FAIL — see $LOG"
fi

# ── Phase 9: Verification (only with --verify or --all) ──────
if [[ "$RUN_VERIFY" -eq 1 ]]; then
  log ""
  log "Phase 9: Verification"
  log "────────────────────────────────────────"
  run_script "test_mstar_propagator.py"   "M* propagator unit tests (24 tests)"
  run_script "verify_all_claims.py"       "Anti-hallucination verification"
fi

# ── Summary ───────────────────────────────────────────────────
TOTAL_ELAPSED=$(( SECONDS - TOTAL_START ))
TOTAL_MIN=$(( TOTAL_ELAPSED / 60 ))
TOTAL_SEC=$(( TOTAL_ELAPSED % 60 ))

log ""
log "============================================================"
log "PIPELINE COMPLETE"
log "============================================================"
log "  Time:    ${TOTAL_MIN}m ${TOTAL_SEC}s"
log "  Passed:  $PASS"
log "  Failed:  $FAIL"
log "  Skipped: $SKIP"
log "  Results: $RUN_DIR"
log "  JSON:    public/results/ + src/data/python-results/"
log "============================================================"

# Write machine-readable summary
cat > "$RUN_DIR/summary.json" << SUMEOF
{
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "elapsed_seconds": $TOTAL_ELAPSED,
  "passed": $PASS,
  "failed": $FAIL,
  "skipped": $SKIP,
  "run_dir": "$RUN_DIR"
}
SUMEOF

if [[ "$FAIL" -gt 0 ]]; then
  log ""
  log "Some scripts failed. Check individual logs in $RUN_DIR/"
  exit 1
fi

log ""
log "All scripts passed. Ready to push results:"
log "  bash push_results.sh"
