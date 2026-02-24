// Frontend data fetching layer
// Calls the Express proxy server endpoints and falls back to hardcoded datasets

import {
  sparcData,
  sparcRotationCurve,
  cosmologyData,
  atomicData,
  compactObjectData,
  qgpData,
} from './datasets';

const API_BASE = '/api';

interface FetchOptions {
  timeout?: number;
}

async function apiFetch<T>(endpoint: string, opts: FetchOptions = {}): Promise<{ data: T; source: 'live' | 'cache' | 'fallback' }> {
  const { timeout = 8000 } = opts;
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeout);

  try {
    const res = await fetch(`${API_BASE}${endpoint}`, { signal: controller.signal });
    clearTimeout(timer);
    if (!res.ok) throw new Error(`API ${res.status}`);
    const json = await res.json();
    return { data: json.data, source: json.source === 'cache' ? 'cache' : 'live' };
  } catch {
    clearTimeout(timer);
    throw new Error('API unreachable');
  }
}

// SPARC galaxy rotation data
export interface SPARCGalaxy {
  name: string;
  hubbleType: string;
  distance_Mpc: number;
  inclination_deg: number;
  luminosity_Lsun: number;
  effectiveRadius_kpc: number;
  vFlat_kms: number;
}

export async function fetchSPARCGalaxy(name: string): Promise<{ data: SPARCGalaxy; source: string }> {
  try {
    return await apiFetch<SPARCGalaxy>(`/sparc/galaxy/${encodeURIComponent(name)}`);
  } catch {
    const match = sparcData.find(g => g.galaxy.toLowerCase() === name.toLowerCase());
    return {
      data: match ? {
        name: match.galaxy,
        hubbleType: 'Spiral',
        distance_Mpc: 0,
        inclination_deg: 0,
        luminosity_Lsun: 0,
        effectiveRadius_kpc: 0,
        vFlat_kms: match.v_obs,
      } : { name, hubbleType: 'Unknown', distance_Mpc: 0, inclination_deg: 0, luminosity_Lsun: 0, effectiveRadius_kpc: 0, vFlat_kms: 0 },
      source: 'fallback',
    };
  }
}

// SPARC rotation curve data (cached dataset)
export function getSPARCRotationCurve() {
  return { data: sparcRotationCurve, source: 'reference' as const };
}

// NIST atomic energy levels
export interface NISTLevel {
  configuration: string;
  term: string;
  J: string;
  level_eV: string;
}

export async function fetchNISTLevels(element: string): Promise<{ data: NISTLevel[]; source: string }> {
  try {
    return await apiFetch<NISTLevel[]>(`/nist/levels/${encodeURIComponent(element)}`);
  } catch {
    // Fall back to hardcoded NIST data
    const fallback = atomicData
      .filter(a => a.element.toLowerCase().includes(element.toLowerCase()))
      .map(a => ({
        configuration: a.element,
        term: '',
        J: '',
        level_eV: a.nist,
      }));
    return { data: fallback, source: 'fallback' };
  }
}

// HEPData (ALICE QGP)
export async function fetchHEPData(inspireId: number, table: string = 'Table1'): Promise<{ data: any; source: string }> {
  try {
    return await apiFetch<any>(`/hepdata/${inspireId}?table=${encodeURIComponent(table)}`);
  } catch {
    return { data: qgpData, source: 'fallback' };
  }
}

// JWST JADES catalog
export async function fetchJADESCatalog(): Promise<{ data: any; source: string }> {
  try {
    return await apiFetch<any>('/jwst/jades');
  } catch {
    return {
      data: cosmologyData.map(d => ({
        redshift: d.z,
        deltaS: d.deltaS_paper,
        dL_BRT: d.dL_BRT_paper,
      })),
      source: 'fallback',
    };
  }
}

// NICER pulsar data
export async function fetchNICERPulsars(): Promise<{ data: any; source: string }> {
  try {
    return await apiFetch<any>('/nicer/pulsars');
  } catch {
    return { data: compactObjectData, source: 'fallback' };
  }
}

// Planck cosmological parameters
export interface PlanckParams {
  H0: number;
  H0_err: number;
  omega_b_h2: number;
  omega_c_h2: number;
  Omega_m: number;
  Omega_Lambda: number;
  sigma8: number;
  age_Gyr: number;
  [key: string]: number;
}

export async function fetchPlanckParams(): Promise<{ data: PlanckParams; source: string }> {
  try {
    return await apiFetch<PlanckParams>('/planck/params');
  } catch {
    return {
      data: {
        H0: 67.36, H0_err: 0.54,
        omega_b_h2: 0.02237, omega_c_h2: 0.1200,
        Omega_m: 0.3153, Omega_Lambda: 0.6847,
        sigma8: 0.8111, age_Gyr: 13.797,
      },
      source: 'fallback',
    };
  }
}

// API health check
export async function checkAPIHealth(): Promise<boolean> {
  try {
    const res = await fetch(`${API_BASE}/health`, { signal: AbortSignal.timeout(3000) });
    return res.ok;
  } catch {
    return false;
  }
}
