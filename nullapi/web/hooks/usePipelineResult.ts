import { useState, useEffect, useCallback, useRef } from 'react';

const API_BASE = '/api';

// ── Shared SSE connection (one EventSource for all hook instances) ──

let eventSource: EventSource | null = null;
let refCount = 0;
const listeners = new Map<string, Set<() => void>>();

function ensureSSE() {
  if (eventSource && eventSource.readyState !== EventSource.CLOSED) return;
  try {
    eventSource = new EventSource(`${API_BASE}/results/stream`);
    eventSource.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.type === 'updated' && data.name) {
          const callbacks = listeners.get(data.name);
          if (callbacks) callbacks.forEach(cb => cb());
        }
      } catch { /* ignore parse errors */ }
    };
    eventSource.onerror = () => {
      // Will auto-reconnect per SSE spec; no action needed
    };
  } catch { /* SSE not available — fallback only */ }
}

function closeSSEIfUnused() {
  if (refCount <= 0 && eventSource) {
    eventSource.close();
    eventSource = null;
  }
}

function subscribe(name: string, callback: () => void): () => void {
  if (!listeners.has(name)) listeners.set(name, new Set());
  listeners.get(name)!.add(callback);
  refCount++;
  ensureSSE();
  return () => {
    listeners.get(name)?.delete(callback);
    if (listeners.get(name)?.size === 0) listeners.delete(name);
    refCount--;
    closeSSEIfUnused();
  };
}

// ── Hook ──

interface PipelineResult<T> {
  data: T;
  source: 'live' | 'fallback';
  updatedAt: number | null;
}

export function usePipelineResult<T>(name: string, fallback: T): PipelineResult<T> {
  const [data, setData] = useState<T>(fallback);
  const [source, setSource] = useState<'live' | 'fallback'>('fallback');
  const [updatedAt, setUpdatedAt] = useState<number | null>(null);
  const fallbackRef = useRef(fallback);

  const fetchResult = useCallback(async () => {
    try {
      const res = await fetch(`${API_BASE}/results/${name}`, {
        signal: AbortSignal.timeout(5000),
      });
      if (!res.ok) throw new Error('not ok');
      const json = await res.json();
      setData(json.data);
      setSource('live');
      setUpdatedAt(json.updatedAt);
    } catch {
      // Keep current data (fallback on first load, or last live data)
      setData(fallbackRef.current);
      setSource('fallback');
    }
  }, [name]);

  useEffect(() => {
    fetchResult();
    const unsub = subscribe(name, fetchResult);
    return unsub;
  }, [name, fetchResult]);

  return { data, source, updatedAt };
}
