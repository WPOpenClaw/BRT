# BRT Explorer — build & reproducibility pipeline
# Usage: make all       (full pipeline)
#        make test      (just tests)
#        make export    (regenerate Python → JSON)

.PHONY: all install install-py install-js export lint test build clean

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
