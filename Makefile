# BRT Explorer — build & reproducibility pipeline
# Usage: make all       (full pipeline)
#        make test      (just tests)
#        make export    (regenerate Python → JSON)

.PHONY: all install install-py install-js export lint test build clean \
       verify run-light run-moderate run-heavy run-all \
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

# ── Context cache (for Claude Code sessions) ─────────────────

context-cache:
	python scripts/generate_context_cache.py

context-check:
	python scripts/generate_context_cache.py --check
