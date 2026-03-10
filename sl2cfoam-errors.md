ERROR:
sl2cfoam] Step 5/8: Generating config...
[sl2cfoam] Config written to /home/dev/BRT/gap16_config.json
[sl2cfoam]   Dl_max = 8 (good first pass; increase to 15 for publication)
[sl2cfoam]   accuracy = HighAccuracy (use VeryHighAccuracy for final run)
{
  "gamma": 0.237532957,
  "j_values": [0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
  "Dl_max": 8,
  "fastwigxj_path": "/home/dev/sl2cfoam-next/ext/fastwigxj",
  "output_path": "/home/dev/BRT/gap16_vertex_data.json",
  "accuracy": "HighAccuracy"
}

[sl2cfoam] Step 6/8: Running sl2cfoam-next vertex computation...
[sl2cfoam] Using GPU acceleration (NVIDIA GeForce RTX 4080 SUPER) — estimated 15-30 min

GPU acceleration not available (CUDA.jl or SL2CfoamGPU not installed)
  To enable: julia -e 'using Pkg; Pkg.add("CUDA"); Pkg.add("SL2CfoamGPU")'
  Continuing with CPU (OpenMP threads: 16)

SOLLUTION:

# 1. Install CUDA.jl (big download, one-time)
julia -e 'using Pkg; Pkg.add("CUDA")'
julia -e 'using CUDA; println(CUDA.functional()); println(CUDA.name(CUDA.device()))'

# 2. Rebuild sl2cfoam-next with GPU support
cd /home/dev/sl2cfoam-next
mkdir -p build && cd build
cmake .. -DCMAKE_BUILD_TYPE=Release -DWITH_CUDA=ON
make -j$(nproc)

# 3. Verify
julia gap16_gpu_validation.jl gap16_config.json

TEST: julia -e 'using Pkg; Pkg.add("CUDA"); Pkg.add("SL2CfoamGPU")' to enable CUDA

# Install with forced CUDA
./installer.sh --gpu

# Run heavy tier on GPU
python scripts/run_pipeline.py --tier heavy --cuda

# Run heavy tier CPU-only (no JAX)
python scripts/run_pipeline.py --tier heavy --cpu

# Auto-detect (default, same as before)
python scripts/run_pipeline.py --tier heavy

======================================================================
gap16_sl2cfoam_bridge.jl — Full EPRL Vertex via sl2cfoam-next
======================================================================
  γ (Immirzi):    0.237532957
  j values:       Any[0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
  Dl_max (shells): 8
  fastwigxj path: /home/dev/sl2cfoam-next/ext/fastwigxj
  Output:         /home/dev/BRT/gap16_vertex_data.json

sl2cfoam: ERROR at file src/setup.c, line 124. Terminating...
sl2cfoam: no 3j table found in root folder
dev@dev:~/BRT$ 

SOLVED:
[sl2cfoam]   accuracy = HighAccuracy (use VeryHighAccuracy for final run)
{
  "gamma": 0.237532957,
  "j_values": [0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
  "Dl_max": 8,
  "fastwigxj_path": "/home/dev/sl2cfoam-next/ext/fastwigxj",
  "output_path": "/home/dev/BRT/gap16_vertex_data.json",
  "accuracy": "HighAccuracy"
}

[sl2cfoam] Step 6/8: Running sl2cfoam-next vertex computation...
[sl2cfoam] Using GPU acceleration (NVIDIA GeForce RTX 4080 SUPER) — estimated 15-30 min

GPU acceleration not available (CUDA.jl or SL2CfoamGPU not installed)
  To enable: julia -e 'using Pkg; Pkg.add("CUDA"); Pkg.add("SL2CfoamGPU")'
  Continuing with CPU (OpenMP threads: 16)

======================================================================
gap16_sl2cfoam_bridge.jl — Full EPRL Vertex via sl2cfoam-next
======================================================================
  γ (Immirzi):    0.237532957
  j values:       Any[0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
  Dl_max (shells): 8
  fastwigxj path: /home/dev/sl2cfoam-next/ext/fastwigxj
  Output:         /home/dev/BRT/gap16_vertex_data.json

sl2cfoam: ERROR at file src/setup.c, line 124. Terminating...
sl2cfoam: no 3j table found in root folder
dev@dev:~/BRT$ 

SOLLUTION: ADDED BY STU:
export SL2CFOAM_ROOT=/home/dev/sl2cfoam-next
./run_sl2cfoam_setup.sh
