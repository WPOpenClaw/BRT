FROM python:3.12-slim

LABEL maintainer="Stu Art <revdrstu@outlook.com>"
LABEL description="BRT: Bounded Resonance Theory — deterministic verification image"

WORKDIR /brt
COPY . .

RUN pip install --no-cache-dir numpy scipy matplotlib

# Stage 1: symbolic integrity (< 1 s)
RUN python scripts/verify_symbolic_integrity.py

# Stage 2: core derived scripts (~30 s)
RUN python gap37_lie_algebra.py \
 && python gap51_z118_pascal_identity.py \
 && python gap56_dual137_uniqueness.py \
 && python gap58_weinberg_projective.py \
 && python gap85_lagrangian_zero_param.py \
 && python gap90_gauge_geometry.py \
 && python gap94_gauge_dynamics.py \
 && python gap95_fermion_emergence.py \
 && python gap96_gravity_from_geometry.py

# Stage 3: cosmology chain (~30 s)
RUN python gap102_g_h0_single_anchor.py \
 && python gap103_omega_b_correction.py \
 && python gap104_convergence_band.py \
 && python gap105_advance_predictions.py \
 && python gap120_cmb_power_spectrum.py \
 && python gap146_inflation_tanh_squared.py \
 && python gap147_full_cosmology.py \
 && python gap148_reionization_halofit.py

# Stage 4: mixing matrices (~15 s)
RUN python gap121_theta13_schubert_bridge.py \
 && python gap122_delta_cp_bridge.py \
 && python gap135_fe_ni_resolution.py

# Stage 5: truth audit (~10 s)
RUN python gap134_truth_library_audit.py

# Default: full light pipeline
CMD ["python", "scripts/run_pipeline.py", "--tier", "light"]
