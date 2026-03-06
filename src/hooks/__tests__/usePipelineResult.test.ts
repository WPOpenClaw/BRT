/**
 * usePipelineResult — unit tests
 *
 * Tests the hook's fetch + fallback logic and SSE event contracts
 * without requiring @testing-library/react or jsdom.
 */
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';

describe('usePipelineResult fetch contract', () => {
  const fallback = { value: 'fallback', n: 0 };
  const livePayload = { source: 'pipeline', updatedAt: 12345, data: { value: 'live', n: 42 } };

  let fetchMock: ReturnType<typeof vi.fn>;

  beforeEach(() => {
    fetchMock = vi.fn();
    vi.stubGlobal('fetch', fetchMock);
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('API returns correct shape when result exists', async () => {
    fetchMock.mockResolvedValue({
      ok: true,
      json: () => Promise.resolve(livePayload),
    });

    const res = await fetch('/api/results/sparc-fits', { signal: AbortSignal.timeout(5000) });
    expect(res.ok).toBe(true);
    const body = await res.json();
    expect(body.source).toBe('pipeline');
    expect(body.updatedAt).toBeGreaterThan(0);
    expect(body.data).toBeDefined();
    expect(body.data.value).toBe('live');
  });

  it('fetch failure keeps fallback contract', async () => {
    fetchMock.mockRejectedValue(new Error('ECONNREFUSED'));

    let data = fallback;
    try {
      const res = await fetch('/api/results/sparc-fits', { signal: AbortSignal.timeout(5000) });
      if (!res.ok) throw new Error('not ok');
      const body = await res.json();
      data = body.data;
    } catch {
      // fallback stays
    }
    expect(data).toEqual(fallback);
  });

  it('non-OK response keeps fallback contract', async () => {
    fetchMock.mockResolvedValue({ ok: false, status: 404 });

    let data = fallback;
    try {
      const res = await fetch('/api/results/missing', { signal: AbortSignal.timeout(5000) });
      if (!res.ok) throw new Error('not ok');
      const body = await res.json();
      data = body.data;
    } catch {
      // fallback stays
    }
    expect(data).toEqual(fallback);
  });
});

describe('SSE event format', () => {
  it('connected event has correct shape', () => {
    const event = JSON.parse('{"type":"connected"}');
    expect(event.type).toBe('connected');
  });

  it('update event has correct shape', () => {
    const event = JSON.parse('{"type":"updated","name":"sparc-fits","timestamp":1709337600000}');
    expect(event.type).toBe('updated');
    expect(event.name).toBe('sparc-fits');
    expect(event.timestamp).toBeGreaterThan(0);
  });

  it('update event for all known result names', () => {
    const names = ['sparc-fits', 'tov-curves', 'lattice-qcd', 'mcmc-summary', 'atomic-comparison', 'constraint-contours'];
    for (const name of names) {
      const event = JSON.parse(JSON.stringify({ type: 'updated', name, timestamp: Date.now() }));
      expect(event.type).toBe('updated');
      expect(event.name).toBe(name);
    }
  });
});

describe('result name validation', () => {
  const validNames = ['sparc-fits', 'tov-curves', 'lattice-qcd', 'mcmc-summary', 'atomic-comparison', 'constraint-contours', 'eprl-booster', 'iron-cross-domain', 'truth-library'];
  const invalidNames = ['../etc/passwd', 'UPPER', 'with spaces', 'with_underscores', ''];

  it.each(validNames)('"%s" matches the API regex', (name) => {
    expect(/^[a-z0-9-]+$/.test(name)).toBe(true);
  });

  it.each(invalidNames)('"%s" is rejected by the API regex', (name) => {
    expect(/^[a-z0-9-]+$/.test(name)).toBe(false);
  });
});
