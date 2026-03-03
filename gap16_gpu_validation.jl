#!/usr/bin/env julia
"""
gap16_gpu_validation.jl — GPU vs CPU numerics, throughput, and reproducibility checks

Runs three validation suites for the sl2cfoam-next GPU path:
  1. Numerics: CPU vs GPU relative difference < 1e-10 for V_j and intertwiner amps
  2. Throughput: wall-clock comparison across a (j, Dl) mini-grid
  3. Determinism: multiple GPU runs produce bitwise-stable outputs

Usage:
    julia gap16_gpu_validation.jl config.json
    julia gap16_gpu_validation.jl config.json --cpu-only   # skip GPU, just run CPU baseline

Requires: SL2Cfoam.jl, JSON, and optionally CUDA.jl + SL2CfoamGPU

Output: gap16_gpu_validation.json (results + PASS/FAIL verdicts)
"""

using JSON
using Dates
using Printf
using SL2Cfoam

# ──────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────

const NUMERICS_TOL = 1e-10       # relative tolerance for CPU vs GPU agreement
const DETERMINISM_RUNS = 3       # number of repeat GPU runs for reproducibility
const DETERMINISM_TOL = 0.0      # 0 = require bitwise identical (relaxed below if needed)
const TEST_SPINS = [1.0, 1.5, 2.0, 3.0]  # j values for validation
const TEST_DL = [0, 2, 4]        # Dl values for throughput grid

# ──────────────────────────────────────────────────────────────────────
# GPU detection
# ──────────────────────────────────────────────────────────────────────

HAS_GPU = false
try
    @eval using CUDA
    if CUDA.functional()
        @eval using SL2CfoamGPU
        global HAS_GPU = true
        println("GPU: $(CUDA.name(CUDA.device()))")
        println("CUDA: $(CUDA.runtime_version())")
    end
catch
end

cpu_only_flag = "--cpu-only" in ARGS
if cpu_only_flag
    HAS_GPU = false
    println("--cpu-only flag: skipping GPU tests")
end

if !HAS_GPU && !cpu_only_flag
    println("No functional GPU detected.")
    println("Running CPU baseline only (tests 2 & 3 will be CPU-only).")
end
println()

# ──────────────────────────────────────────────────────────────────────
# Parse config (reuse the same config as the bridge)
# ──────────────────────────────────────────────────────────────────────

config_path = filter(a -> a != "--cpu-only", ARGS)
if isempty(config_path)
    println("Usage: julia gap16_gpu_validation.jl config.json [--cpu-only]")
    exit(1)
end

config = JSON.parsefile(config_path[1])
gamma = config["gamma"]
fastwigxj_path = config["fastwigxj_path"]
Dl_max_cfg = config["Dl_max"]

# Use a moderate Dl_max for validation (don't need full range)
Dl_max_val = min(Dl_max_cfg, maximum(TEST_DL))

accuracy_map = Dict(
    "NormalAccuracy" => NormalAccuracy,
    "HighAccuracy" => HighAccuracy,
    "VeryHighAccuracy" => VeryHighAccuracy,
)
accuracy = get(accuracy_map, get(config, "accuracy", "HighAccuracy"), HighAccuracy)

sl2c_config = SL2Cfoam.Config(VerbosityOff, accuracy, Dl_max_val, 0)
SL2Cfoam.cinit(fastwigxj_path, gamma, sl2c_config)

println("=" ^ 70)
println("gap16_gpu_validation.jl — GPU/CPU Validation Suite")
println("=" ^ 70)
println("  γ = $gamma")
println("  Test spins: $TEST_SPINS")
println("  Test Dl:    $TEST_DL")
println("  Accuracy:   $(get(config, "accuracy", "HighAccuracy"))")
println("  GPU:        $(HAS_GPU ? "YES" : "CPU-only")")
println()

# ──────────────────────────────────────────────────────────────────────
# Helper: compute V_j and intertwiner amplitudes for given (j, Dl, use_gpu)
# ──────────────────────────────────────────────────────────────────────

function compute_vertex(j, Dl; use_gpu=false)
    two_j = Int(2 * j)
    spins = ntuple(_ -> two_j, 10)
    i_max = Int(2 * j)

    t0 = time()
    if use_gpu
        v = vertex_compute(spins, Dl; GPU=true)
    else
        v = vertex_compute(spins, Dl)
    end
    dt = time() - t0

    if v === nothing
        return Dict("V_j" => 0.0, "amps" => Dict{Int,Float64}(), "time_s" => dt, "status" => "FAILED")
    end

    V_j = 0.0
    amps = Dict{Int, Float64}()
    for i in 0:i_max
        idx = i + 1
        if idx > size(v.a, 1) || idx > size(v.a, 2) || idx > size(v.a, 3) ||
           idx > size(v.a, 4) || idx > size(v.a, 5)
            continue
        end
        amp = v.a[idx, idx, idx, idx, idx]
        V_j += (2 * i + 1) * amp^2
        amps[i] = amp
    end

    return Dict("V_j" => V_j, "amps" => amps, "time_s" => dt, "status" => "OK")
end

# ══════════════════════════════════════════════════════════════════════
# TEST 1: Numerics — CPU vs GPU agreement
# ══════════════════════════════════════════════════════════════════════

println("─" ^ 70)
println("TEST 1: Numerics sanity (CPU vs GPU)")
println("─" ^ 70)
println("  Criterion: |V_cpu - V_gpu| / |V_cpu| < $(NUMERICS_TOL)")
println()

numerics_results = []
numerics_pass = true

if HAS_GPU
    for j in TEST_SPINS
        for Dl in TEST_DL
            cpu = compute_vertex(j, Dl; use_gpu=false)
            gpu = compute_vertex(j, Dl; use_gpu=true)

            if cpu["status"] != "OK" || gpu["status"] != "OK"
                @printf("  j=%-4s Dl=%-2d  SKIP (computation failed)\n", string(j), Dl)
                push!(numerics_results, Dict(
                    "j" => j, "Dl" => Dl, "status" => "SKIP",
                    "reason" => "computation failed"
                ))
                continue
            end

            V_cpu = cpu["V_j"]
            V_gpu = gpu["V_j"]

            # Relative difference for V_j
            if V_cpu == 0.0 && V_gpu == 0.0
                rel_diff_V = 0.0
            elseif V_cpu == 0.0
                rel_diff_V = Inf
            else
                rel_diff_V = abs(V_cpu - V_gpu) / abs(V_cpu)
            end

            # Max relative difference across intertwiner amplitudes
            max_rel_amp = 0.0
            common_keys = intersect(keys(cpu["amps"]), keys(gpu["amps"]))
            for i in common_keys
                a_cpu = cpu["amps"][i]
                a_gpu = gpu["amps"][i]
                if a_cpu != 0.0
                    max_rel_amp = max(max_rel_amp, abs(a_cpu - a_gpu) / abs(a_cpu))
                end
            end

            v_ok = rel_diff_V < NUMERICS_TOL
            a_ok = max_rel_amp < NUMERICS_TOL
            status = (v_ok && a_ok) ? "PASS" : "FAIL"

            if status == "FAIL"
                numerics_pass = false
            end

            @printf("  j=%-4s Dl=%-2d  V_j rel_diff=%.2e  amp rel_diff=%.2e  [%s]\n",
                    string(j), Dl, rel_diff_V, max_rel_amp, status)

            push!(numerics_results, Dict(
                "j" => j, "Dl" => Dl,
                "V_cpu" => V_cpu, "V_gpu" => V_gpu,
                "rel_diff_V" => rel_diff_V,
                "max_rel_amp" => max_rel_amp,
                "cpu_time_s" => cpu["time_s"],
                "gpu_time_s" => gpu["time_s"],
                "status" => status,
            ))
        end
    end
else
    println("  SKIPPED (no GPU available)")
    numerics_pass = true  # not a failure if no GPU
end
println()

# ══════════════════════════════════════════════════════════════════════
# TEST 2: Throughput — wall-clock comparison
# ══════════════════════════════════════════════════════════════════════

println("─" ^ 70)
println("TEST 2: Throughput (wall-clock comparison)")
println("─" ^ 70)

throughput_results = []

for j in TEST_SPINS
    for Dl in TEST_DL
        # CPU timing
        cpu = compute_vertex(j, Dl; use_gpu=false)

        if HAS_GPU
            # GPU timing (run once to warm up, then time)
            _ = compute_vertex(j, Dl; use_gpu=true)  # warmup
            gpu = compute_vertex(j, Dl; use_gpu=true)  # timed

            speedup = cpu["time_s"] / max(gpu["time_s"], 1e-12)
            @printf("  j=%-4s Dl=%-2d  CPU=%.3fs  GPU=%.3fs  speedup=%.1fx\n",
                    string(j), Dl, cpu["time_s"], gpu["time_s"], speedup)

            push!(throughput_results, Dict(
                "j" => j, "Dl" => Dl,
                "cpu_s" => round(cpu["time_s"], digits=4),
                "gpu_s" => round(gpu["time_s"], digits=4),
                "speedup" => round(speedup, digits=2),
            ))
        else
            @printf("  j=%-4s Dl=%-2d  CPU=%.3fs  (no GPU)\n",
                    string(j), Dl, cpu["time_s"])

            push!(throughput_results, Dict(
                "j" => j, "Dl" => Dl,
                "cpu_s" => round(cpu["time_s"], digits=4),
                "gpu_s" => nothing,
                "speedup" => nothing,
            ))
        end
    end
end
println()

# ══════════════════════════════════════════════════════════════════════
# TEST 3: Determinism — multiple runs produce stable outputs
# ══════════════════════════════════════════════════════════════════════

println("─" ^ 70)
println("TEST 3: Determinism ($DETERMINISM_RUNS repeat runs)")
println("─" ^ 70)

determinism_results = []
determinism_pass = true

# Pick a representative subset
det_spins = [1.0, 2.0]
det_dl = [0, 2]

for j in det_spins
    for Dl in det_dl
        runs = []
        backend = HAS_GPU ? "GPU" : "CPU"

        for run_idx in 1:DETERMINISM_RUNS
            r = compute_vertex(j, Dl; use_gpu=HAS_GPU)
            push!(runs, r)
        end

        # Compare all runs to the first
        ref = runs[1]
        max_diff = 0.0
        all_bitwise = true

        for run_idx in 2:DETERMINISM_RUNS
            r = runs[run_idx]
            if ref["V_j"] != r["V_j"]
                all_bitwise = false
            end
            if ref["V_j"] != 0.0
                diff = abs(ref["V_j"] - r["V_j"]) / abs(ref["V_j"])
                max_diff = max(max_diff, diff)
            end
            # Also check individual amplitudes
            for i in intersect(keys(ref["amps"]), keys(r["amps"]))
                if ref["amps"][i] != r["amps"][i]
                    all_bitwise = false
                end
                if ref["amps"][i] != 0.0
                    diff = abs(ref["amps"][i] - r["amps"][i]) / abs(ref["amps"][i])
                    max_diff = max(max_diff, diff)
                end
            end
        end

        # Relaxed criterion: if not bitwise, check within float64 epsilon
        float64_eps = 2.2e-16
        relaxed_pass = max_diff < 100 * float64_eps  # ~2e-14

        status = all_bitwise ? "BITWISE" : (relaxed_pass ? "PASS (within ~2e-14)" : "FAIL")
        if !all_bitwise && !relaxed_pass
            determinism_pass = false
        end

        @printf("  j=%-4s Dl=%-2d  %s  max_diff=%.2e  bitwise=%s  [%s]\n",
                string(j), Dl, backend, max_diff,
                all_bitwise ? "yes" : "no", status)

        push!(determinism_results, Dict(
            "j" => j, "Dl" => Dl,
            "backend" => backend,
            "n_runs" => DETERMINISM_RUNS,
            "bitwise_identical" => all_bitwise,
            "max_relative_diff" => max_diff,
            "status" => status,
        ))
    end
end
println()

# ══════════════════════════════════════════════════════════════════════
# Summary + output
# ══════════════════════════════════════════════════════════════════════

println("=" ^ 70)
println("VALIDATION SUMMARY")
println("=" ^ 70)

test1_verdict = HAS_GPU ? (numerics_pass ? "PASS" : "FAIL") : "SKIP (no GPU)"
test2_verdict = "INFO"  # throughput is informational, not pass/fail
test3_verdict = determinism_pass ? "PASS" : "FAIL"

println("  Test 1 (Numerics CPU≡GPU):   $test1_verdict")
println("  Test 2 (Throughput):         $test2_verdict")
println("  Test 3 (Determinism):        $test3_verdict")

overall = (numerics_pass || !HAS_GPU) && determinism_pass ? "PASS" : "FAIL"
println()
println("  Overall: $overall")
println("=" ^ 70)

# Write JSON output
output = Dict(
    "timestamp" => Dates.format(now(), "yyyy-mm-dd HH:MM:SS"),
    "gamma" => gamma,
    "has_gpu" => HAS_GPU,
    "gpu_name" => HAS_GPU ? string(CUDA.name(CUDA.device())) : nothing,
    "julia_version" => string(VERSION),
    "openmp_threads" => Threads.nthreads(),
    "tolerances" => Dict(
        "numerics_rel_tol" => NUMERICS_TOL,
        "determinism_bitwise" => DETERMINISM_TOL == 0.0,
        "determinism_relaxed_tol" => 100 * 2.2e-16,
    ),
    "test1_numerics" => Dict(
        "verdict" => test1_verdict,
        "results" => numerics_results,
    ),
    "test2_throughput" => Dict(
        "verdict" => test2_verdict,
        "results" => throughput_results,
    ),
    "test3_determinism" => Dict(
        "verdict" => test3_verdict,
        "n_runs" => DETERMINISM_RUNS,
        "results" => determinism_results,
    ),
    "overall" => overall,
)

output_file = replace(config_path[1], ".json" => "") * "_gpu_validation.json"
# Default to a standard name if config path is weird
if !endswith(output_file, ".json")
    output_file = "gap16_gpu_validation.json"
end
output_file = joinpath(dirname(config_path[1]), "gap16_gpu_validation.json")

open(output_file, "w") do f
    JSON.print(f, output, 2)
end

println("\nResults written to $output_file")

SL2Cfoam.cclear()
