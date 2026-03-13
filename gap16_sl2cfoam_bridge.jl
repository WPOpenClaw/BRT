#!/usr/bin/env julia
"""
gap16_sl2cfoam_bridge.jl — Julia bridge for sl2cfoam-next

Computes full EPRL vertex amplitudes V_j(Dl) for isotropic 4-simplices
(all 10 boundary spins = j) at varying shell truncation Dl.

Usage:
    julia gap16_sl2cfoam_bridge.jl config.json

Config JSON format:
    {
        "gamma": 0.237532957,
        "j_values": [0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
        "Dl_max": 15,
        "fastwigxj_path": "/path/to/sl2cfoam-next/data_sl2cfoam",
        "output_path": "gap16_vertex_data.json",
        "accuracy": "VeryHighAccuracy"
    }

Output JSON format:
    {
        "gamma": 0.237532957,
        "Dl_max": 15,
        "results": {
            "1.0": {
                "0": {"V_j": 2.87e-05, "intertwiner_data": {...}},
                "1": {"V_j": ..., "intertwiner_data": {...}},
                ...
            },
            ...
        },
        "metadata": {
            "sl2cfoam_version": "...",
            "julia_version": "...",
            "timestamp": "..."
        }
    }

Prerequisites:
    1. sl2cfoam-next compiled (https://github.com/qg-cpt-marseille/sl2cfoam-next)
    2. Julia >= 1.5
    3. SL2Cfoam.jl module installed: using Pkg; Pkg.develop(path="path/to/sl2cfoam-next/julia/")
    4. JSON package: using Pkg; Pkg.add("JSON")

References:
    [1] Gozzini (2021) arXiv:2107.13952 — sl2cfoam-next
    [2] Dona & Frisoni (2022) arXiv:2202.04360 — How-to compute EPRL
    [3] Speziale (2017) arXiv:1609.01632 — Boosting Wigner's nj-symbols
"""

using JSON
using Dates

# sl2cfoam-next is CPU-only (OpenMP). No CUDA path exists upstream.
println("Using CPU (OpenMP, $(Threads.nthreads()) threads)")
println()

# ──────────────────────────────────────────────────────────────────────
# Parse config
# ──────────────────────────────────────────────────────────────────────

if length(ARGS) < 1
    println("Usage: julia gap16_sl2cfoam_bridge.jl config.json")
    println()
    println("Generate a default config with:")
    println("  julia gap16_sl2cfoam_bridge.jl --generate-config")
    exit(1)
end

if ARGS[1] == "--generate-config"
    default_config = Dict(
        "gamma" => 0.237532957,
        "j_values" => [1.0, 1.5, 2.0, 2.5, 3.0],
        "Dl_max" => 15,
        "fastwigxj_path" => "/path/to/sl2cfoam-next/data_sl2cfoam",
        "output_path" => "gap16_vertex_data.json",
        "accuracy" => "VeryHighAccuracy"
    )
    open("gap16_config.json", "w") do f
        JSON.print(f, default_config, 2)
    end
    println("Default config written to gap16_config.json")
    println("Edit fastwigxj_path before running.")
    exit(0)
end

config = JSON.parsefile(ARGS[1])
gamma = config["gamma"]
j_values = config["j_values"]
Dl_max = config["Dl_max"]
fastwigxj_path = config["fastwigxj_path"]
output_path = config["output_path"]

println("=" ^ 70)
println("gap16_sl2cfoam_bridge.jl — Full EPRL Vertex via sl2cfoam-next")
println("=" ^ 70)
println("  γ (Immirzi):    $gamma")
println("  j values:       $j_values")
println("  Dl_max (shells): $Dl_max")
println("  fastwigxj path: $fastwigxj_path")
println("  Output:         $output_path")
println()

# ──────────────────────────────────────────────────────────────────────
# Initialize sl2cfoam-next
# ──────────────────────────────────────────────────────────────────────

# sl2cfoam C library looks for 3j/6j/9j hash tables in the current
# working directory ("root folder" in src/setup.c). The C library also
# reads hash tables LAZILY during vertex_compute, so we must stay in
# the data directory for the entire computation — not just during cinit.
original_dir = pwd()
if isdir(fastwigxj_path)
    println("Changing to fastwigxj data directory: $fastwigxj_path")
    cd(fastwigxj_path)
else
    error("fastwigxj_path does not exist: $fastwigxj_path — run run_sl2cfoam_setup.sh")
end

using SL2Cfoam

# Map accuracy string to SL2Cfoam constant
accuracy_map = Dict(
    "NormalAccuracy" => NormalAccuracy,
    "HighAccuracy" => HighAccuracy,
    "VeryHighAccuracy" => VeryHighAccuracy,
)
accuracy_str = get(config, "accuracy", "VeryHighAccuracy")
accuracy = get(accuracy_map, accuracy_str, VeryHighAccuracy)

# max_spin must cover boundary spin + shell truncation
# Config(verbosity, accuracy, max_spin, max_MB_mem_per_thread)
max_spin = Int(ceil(maximum(j_values))) + Dl_max
max_spin = max(max_spin, 100)  # minimum 100 for wigxjpf factorial table headroom
sl2c_config = SL2Cfoam.Config(VerbosityOff, accuracy, max_spin, 0)
SL2Cfoam.cinit(fastwigxj_path, gamma, sl2c_config)

# NOTE: Do NOT cd back yet — sl2cfoam reads hash tables lazily during
# vertex_compute. We restore the working directory after all computation.

println("sl2cfoam-next initialized successfully.")
println()

# ──────────────────────────────────────────────────────────────────────
# Compute vertex amplitudes
# ──────────────────────────────────────────────────────────────────────

results = Dict{String, Any}()

# TOOL WORKAROUND — NOT A PHYSICS CONSTRAINT.
#
# BRT REQUIRES j=1/2: it is the fundamental spinor representation
# (gap95: Spin(3,1) ≅ SL(2,C), Weyl chirality = 2^(d/2-1)).
# gap14 validates j=0.5 EPRL booster to 1e-10 via Speziale formula.
# gap43 derives j₀=5/2 from d=4 topology (j₀ = n²/C(n,2) = 25/10).
#
# The skip is purely a sl2cfoam-next C library crash:
#   j=0.5 → two_j=1, i_max=1, B₄(j;0,0)=0 by antisymmetry (gap14:181)
#   → 5D vertex tensor effectively 1D → degenerate Wigner symbol path
#   → segfault in fastwigxj hash lookup
#
# j=0.5 EPRL data comes from gap14 (analytic), not from sl2cfoam.
# j≥1.0 gives non-trivial intertwiner spaces (i_max≥2) where sl2cfoam
# is both safe and necessary (no analytic form exists).
safe_j_values = filter(j -> j >= 1.0, j_values)
if length(safe_j_values) < length(j_values)
    skipped = filter(j -> j < 1.0, j_values)
    println("  Skipping degenerate j values (known C library edge case): $skipped")
    println("  Computing j values: $safe_j_values")
    println()
end

for j in safe_j_values
    j_str = string(j)
    results[j_str] = Dict{String, Any}()

    # Isotropic 4-simplex: all 10 face spins = j
    # SL2Cfoam expects twice-integer spins (2j) for half-integers
    two_j = Int(2 * j)
    spins = ntuple(_ -> two_j, 10)

    # Intertwiner range for isotropic case
    # For j ⊗ j, allowed i ∈ {0, 1, ..., 2j}
    i_max = Int(2 * j)

    println("  j = $j (2j = $two_j, i_max = $i_max):")

    for Dl in 0:Dl_max
        print("    Dl=$Dl: computing... ")
        t0 = time()

        # Compute vertex tensor with error handling
        # vertex_compute returns a Vertex object with .a (5D array)
        # Always CPU — sl2cfoam-next has no GPU compute path
        local v
        try
            v = vertex_compute(spins, Dl)
        catch e
            dt = time() - t0
            println("ERROR ($(round(dt, digits=2))s): $e")
            results[j_str][string(Dl)] = Dict(
                "V_j" => 0.0,
                "status" => "ERROR",
                "error" => string(e)
            )
            continue
        end

        dt = time() - t0

        if v === nothing
            println("FAILED (returned nothing)")
            results[j_str][string(Dl)] = Dict(
                "V_j" => 0.0,
                "status" => "FAILED"
            )
            continue
        end

        # Extract V_j = Σ_i (2i+1) × |A_v(i,i,i,i,i)|²
        # For the isotropic case, we sum over the diagonal of the 5D tensor
        # where all 5 intertwiner indices are equal
        V_j = 0.0
        intertwiner_data = Dict{String, Float64}()

        for i in 0:i_max
            # Index into the tensor (1-based in Julia)
            # The tensor indices correspond to the 5 edges of the 4-simplex
            # For isotropic case, all intertwiners equal: (i, i, i, i, i)
            idx = i + 1  # 1-based indexing

            # Check bounds
            if idx > size(v.a, 1) || idx > size(v.a, 2) || idx > size(v.a, 3) ||
               idx > size(v.a, 4) || idx > size(v.a, 5)
                continue
            end

            amp = v.a[idx, idx, idx, idx, idx]
            contribution = (2 * i + 1) * amp^2
            V_j += contribution
            intertwiner_data[string(i)] = amp
        end

        println("V_j = $(V_j) ($(round(dt, digits=2))s)")

        results[j_str][string(Dl)] = Dict(
            "V_j" => V_j,
            "intertwiner_data" => intertwiner_data,
            "time_s" => dt,
            "status" => "OK"
        )

        # Check convergence: if V_j hasn't changed by >0.1% from previous Dl, note it
        if Dl > 0
            prev_key = string(Dl - 1)
            if haskey(results[j_str], prev_key)
                prev_V = results[j_str][prev_key]["V_j"]
                if prev_V > 0 && abs(V_j - prev_V) / prev_V < 0.001
                    println("      ↑ Converged (< 0.1% change from Dl=$(Dl-1))")
                end
            end
        end
    end
    println()
end

# Restore original working directory now that all computation is done
cd(original_dir)

# ──────────────────────────────────────────────────────────────────────
# Write output
# ──────────────────────────────────────────────────────────────────────

output = Dict(
    "gamma" => gamma,
    "Dl_max" => Dl_max,
    "results" => results,
    "metadata" => Dict(
        "julia_version" => string(VERSION),
        "timestamp" => Dates.format(now(), "yyyy-mm-dd HH:MM:SS"),
        "script" => "gap16_sl2cfoam_bridge.jl",
        "note" => "Isotropic 4-simplex, all 10 spins equal"
    )
)

open(output_path, "w") do f
    JSON.print(f, output, 2)
end

println("Results written to $output_path")

# ──────────────────────────────────────────────────────────────────────
# Cleanup
# ──────────────────────────────────────────────────────────────────────

SL2Cfoam.cclear()
println("sl2cfoam-next cleanup complete.")
