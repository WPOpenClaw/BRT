# BRT Explorer — build & reproducibility pipeline
# Usage: make all       (full pipeline)
#        make test      (just tests)
#        make export    (regenerate Python → JSON)

.PHONY: all install install-py install-js export lint test build clean dev \
       verify verify-build run-light run-moderate run-heavy run-all \
       run-gap15 run-gap16-mock run-gap16 verify-claims verify-claims-full \
       context-cache context-check

all: install export lint test build

# ── Dependencies ──────────────────────────────────────────────

install: install-js install-py

install-js:
	npm ci

install-py:
	pip install -r requirements.txt

# ── Python → JSON export ─────────────────────────────────────

export:
	python scripts/export_results.py

# ── Checks ───────────────────────────────────────────────────

lint:
	npx tsc --noEmit

test:
	npx vitest run

# ── Build ────────────────────────────────────────────────────

build:
	npm run build

clean:
	rm -rf dist node_modules/.vite

dev:
	npm run dev:full

verify-build:
	@test -f dist/index.html || (echo "ERROR: dist/index.html not found — run 'make build' first" && exit 1)
	@echo "Build verified: dist/index.html exists"

# ── Local computation (run on your hardware) ────────────────

verify:
	python scripts/verify_data.py

run-light: verify
	python scripts/run_pipeline.py --tier light

run-moderate: verify
	python scripts/run_pipeline.py --tier moderate

run-heavy: verify
	python scripts/run_pipeline.py --tier heavy

run-all: verify
	python scripts/run_pipeline.py --tier all

# ── EPRL & verification targets ────────────────────────────────

run-gap15:
	python gap15_gft_kernel.py

run-gap16-mock:
	python gap16_full_vertex.py --mock

# gap16 real run requires Julia + sl2cfoam-next (see README.md)
run-gap16:
	julia gap16_sl2cfoam_bridge.jl gap16_config.json
	python gap16_full_vertex.py

verify-claims:
	python verify_all_claims.py --skip-gap14 --skip-vitest

verify-claims-full:
	python verify_all_claims.py

# ── Context cache (for Claude Code sessions) ─────────────────

context-cache:
	python scripts/generate_context_cache.py

context-check:
	python scripts/generate_context_cache.py --check
