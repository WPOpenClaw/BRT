/**
 * BRT API server integration tests
 *
 * Tests the local endpoints (health, pipeline results, SSE).
 * Requires `npm run server` to be running on port 3001.
 * Skips gracefully if the server isn't available.
 */
import { describe, it, expect, beforeAll } from 'vitest';

const API_BASE = 'http://localhost:3001';
let serverAvailable = false;

// Check if server is running before all tests
beforeAll(async () => {
  try {
    const res = await fetch(`${API_BASE}/api/health`, { signal: AbortSignal.timeout(2000) });
    serverAvailable = res.ok;
  } catch {
    serverAvailable = false;
  }
});

function skipIfNoServer() {
  if (!serverAvailable) {
    console.log('  [skipped] API server not running on :3001 — start with: npm run server');
    return true;
  }
  return false;
}

async function apiFetch(path: string, opts?: RequestInit) {
  return fetch(`${API_BASE}${path}`, {
    signal: AbortSignal.timeout(5000),
    ...opts,
  });
}

describe('BRT API Server (integration)', () => {
  describe('GET /api/health', () => {
    it('returns 200 with status ok', async () => {
      if (skipIfNoServer()) return;
      const res = await apiFetch('/api/health');
      expect(res.status).toBe(200);
      const body = await res.json();
      expect(body.status).toBe('ok');
      expect(body.timestamp).toBeDefined();
    });
  });

  describe('GET /api/results', () => {
    it('returns a list of available pipeline results', async () => {
      if (skipIfNoServer()) return;
      const res = await apiFetch('/api/results');
      expect(res.status).toBe(200);
      const body = await res.json();
      expect(body.results).toBeInstanceOf(Array);
      const names = body.results.map((r: any) => r.name);
      expect(names).toContain('sparc-fits');
      expect(names).toContain('tov-curves');
      expect(names).toContain('lattice-qcd');
    });
  });

  describe('GET /api/results/:name', () => {
    it('returns data for a known result', async () => {
      if (skipIfNoServer()) return;
      const res = await apiFetch('/api/results/sparc-fits');
      expect(res.status).toBe(200);
      const body = await res.json();
      expect(body.source).toBe('pipeline');
      expect(body.updatedAt).toBeGreaterThan(0);
      expect(body.data).toBeDefined();
    });

    it('returns 404 for unknown result', async () => {
      if (skipIfNoServer()) return;
      const res = await apiFetch('/api/results/nonexistent-result');
      expect(res.status).toBe(404);
    });

    it('returns 400 for uppercase names', async () => {
      if (skipIfNoServer()) return;
      const res = await apiFetch('/api/results/SPARC-FITS');
      expect(res.status).toBe(400);
    });
  });

  describe('GET /api/results/stream', () => {
    it('returns SSE content-type and connected event', async () => {
      if (skipIfNoServer()) return;
      const controller = new AbortController();
      const res = await fetch(`${API_BASE}/api/results/stream`, {
        signal: controller.signal,
      });

      expect(res.status).toBe(200);
      expect(res.headers.get('content-type')).toBe('text/event-stream');
      expect(res.headers.get('cache-control')).toBe('no-cache');

      const reader = res.body!.getReader();
      const decoder = new TextDecoder();
      const { value } = await reader.read();
      const text = decoder.decode(value);
      expect(text).toContain('"type":"connected"');

      controller.abort();
      reader.releaseLock();
    });
  });
});
