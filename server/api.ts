import express, { type Request, type Response, type NextFunction } from 'express';
import Database from 'better-sqlite3';
import crypto from 'crypto';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const app = express();
const PORT = parseInt(process.env.API_PORT || '3001', 10);
const FETCH_TIMEOUT_MS = 15_000; // 15s timeout for external API calls

// --- Process-level crash protection ---
// Track consecutive uncaught exceptions; exit after MAX_CRASHES to avoid
// running in a degraded state. Use a process manager (PM2, systemd) to restart.
const MAX_CRASHES = 5;
let crashCount = 0;
let lastCrashTime = 0;

process.on('uncaughtException', (err) => {
  const now = Date.now();
  if (now - lastCrashTime > 60_000) crashCount = 0;
  crashCount++;
  lastCrashTime = now;
  console.error(`[BRT API] Uncaught exception (${crashCount}/${MAX_CRASHES}):`, err.message);
  if (crashCount >= MAX_CRASHES) {
    console.error('[BRT API] Too many uncaught exceptions, shutting down.');
    process.exit(1);
  }
});
process.on('unhandledRejection', (reason) => {
  console.error('[BRT API] Unhandled rejection:', reason);
});

// SQLite cache
const db = new Database(path.join(__dirname, 'api_cache.db'));
db.exec(`CREATE TABLE IF NOT EXISTS api_cache (
  endpoint TEXT PRIMARY KEY,
  data TEXT NOT NULL,
  fetched_at INTEGER NOT NULL
)`);

const CACHE_TTL_MS = 24 * 60 * 60 * 1000; // 24 hours

function getCached(endpoint: string): string | null {
  const row = db.prepare('SELECT data, fetched_at FROM api_cache WHERE endpoint = ?').get(endpoint) as
    | { data: string; fetched_at: number }
    | undefined;
  if (!row) return null;
  if (Date.now() - row.fetched_at > CACHE_TTL_MS) {
    db.prepare('DELETE FROM api_cache WHERE endpoint = ?').run(endpoint);
    return null;
  }
  return row.data;
}

/** Parse cached JSON safely; returns null and purges entry on corruption */
function parseCached(endpoint: string, raw: string): any | null {
  try {
    return JSON.parse(raw);
  } catch {
    db.prepare('DELETE FROM api_cache WHERE endpoint = ?').run(endpoint);
    return null;
  }
}

function setCache(endpoint: string, data: string): void {
  db.prepare('INSERT OR REPLACE INTO api_cache (endpoint, data, fetched_at) VALUES (?, ?, ?)').run(
    endpoint,
    data,
    Date.now()
  );
}

// JSON body parsing for POST endpoints
app.use(express.json({ limit: '1mb' }));

// CORS — permissive for local dev. For production, restrict Access-Control-Allow-Origin
// to your deployment domain and add proper authentication.
app.use((_req, res, next) => {
  res.header('Access-Control-Allow-Origin', '*');
  res.header('Access-Control-Allow-Headers', 'Origin, X-Requested-With, Content-Type, Accept, Authorization');
  res.header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  next();
});

// Optional API key authentication — set API_KEY env var to enable
const API_KEY = process.env.API_KEY;
if (API_KEY) {
  app.use((req, res, next) => {
    if (req.path === '/api/health') return next();
    const provided = req.headers.authorization?.replace('Bearer ', '');
    if (provided !== API_KEY) {
      res.status(401).json({ error: 'Unauthorized' });
      return;
    }
    next();
  });
}

// Health check
app.get('/api/health', (_req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

// -------------------------------------------------------------------
// SPARC: Galaxy rotation curves
// Source: http://astroweb.cwru.edu/SPARC/
// Citation: Lelli et al. AJ 152 (2016) 157
// -------------------------------------------------------------------
app.get('/api/sparc/galaxy/:name', async (req, res) => {
  const galaxyName = req.params.name;
  const cacheKey = `sparc_galaxy_${galaxyName}`;
  const cached = getCached(cacheKey);
  if (cached) { const parsed = parseCached(cacheKey, cached); if (parsed) return res.json({ source: 'cache', data: parsed }); }

  try {
    // SPARC provides individual galaxy files in their Rotmod_LTG zip
    // For direct access, we fetch the master table first
    const url = `http://astroweb.cwru.edu/SPARC/SPARC_Lelli2016c.mrt`;
    const response = await fetch(url, { signal: AbortSignal.timeout(FETCH_TIMEOUT_MS) });
    if (!response.ok) throw new Error(`SPARC fetch failed: ${response.status}`);
    const text = await response.text();

    // Parse MRT (Machine-Readable Table) format
    const lines = text.split('\n').filter((l) => !l.startsWith('#') && l.trim().length > 0);
    const galaxies = lines
      .map((line) => {
        const parts = line.trim().split(/\s+/);
        if (parts.length < 10) return null;
        return {
          name: parts[0],
          hubbleType: parts[1],
          distance_Mpc: parseFloat(parts[2]),
          inclination_deg: parseFloat(parts[4]),
          luminosity_Lsun: parseFloat(parts[6]),
          effectiveRadius_kpc: parseFloat(parts[7]),
          vFlat_kms: parseFloat(parts[9]),
        };
      })
      .filter(Boolean);

    const galaxy = galaxies.find(
      (g) => g && g.name.toLowerCase() === galaxyName.toLowerCase()
    );

    if (!galaxy) {
      return res.status(404).json({ error: `Galaxy ${galaxyName} not found in SPARC catalog` });
    }

    setCache(cacheKey, JSON.stringify(galaxy));
    res.json({
      source: 'live',
      citation: 'Lelli et al. AJ 152 (2016) 157',
      url: 'http://astroweb.cwru.edu/SPARC/',
      data: galaxy,
    });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

// -------------------------------------------------------------------
// NIST Atomic Spectra Database
// Source: https://physics.nist.gov/cgi-bin/ASD/lines1.pl
// Citation: Kramida et al. NIST ASD (2024)
// -------------------------------------------------------------------
app.get('/api/nist/levels/:element', async (req, res) => {
  const element = req.params.element;
  const cacheKey = `nist_levels_${element}`;
  const cached = getCached(cacheKey);
  if (cached) { const parsed = parseCached(cacheKey, cached); if (parsed) return res.json({ source: 'cache', data: parsed }); }

  try {
    // NIST ASD CGI endpoint for energy levels
    const url =
      `https://physics.nist.gov/cgi-bin/ASD/energy1.pl?` +
      `spectrum=${encodeURIComponent(element + ' I')}&` +
      `units=1&` + // eV
      `format=3&` + // CSV-like
      `output=0&` + // entire output
      `page_size=15&` +
      `multiplet_ordered=0&` +
      `conf_out=on&` +
      `term_out=on&` +
      `level_out=on&` +
      `unc_out=on&` +
      `j_out=on`;

    const response = await fetch(url, { signal: AbortSignal.timeout(FETCH_TIMEOUT_MS) });
    if (!response.ok) throw new Error(`NIST fetch failed: ${response.status}`);
    const text = await response.text();

    // Parse the NIST response (tab-separated or HTML table depending on format)
    // Extract energy levels from the text response
    const levels: Array<{ configuration: string; term: string; J: string; level_eV: string }> = [];
    const lines = text.split('\n');
    for (const line of lines) {
      // Skip header lines and empty lines
      if (line.startsWith('"') || line.trim().length === 0) continue;
      const parts = line.split('|').map((p) => p.trim().replace(/"/g, ''));
      if (parts.length >= 4 && !isNaN(parseFloat(parts[2]))) {
        levels.push({
          configuration: parts[0],
          term: parts[1],
          J: parts[3],
          level_eV: parts[2],
        });
      }
    }

    setCache(cacheKey, JSON.stringify(levels));
    res.json({
      source: 'live',
      citation: 'Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team (2024). NIST Atomic Spectra Database',
      url: 'https://physics.nist.gov/asd',
      data: levels,
    });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

// -------------------------------------------------------------------
// HEPData: ALICE QGP measurements
// Source: https://www.hepdata.net/
// Citation: ALICE Collaboration, PRL 105 (2010) 252302
// -------------------------------------------------------------------
app.get('/api/hepdata/:inspireId', async (req, res) => {
  const inspireId = req.params.inspireId;
  const table = (req.query.table as string) || 'Table1';
  const cacheKey = `hepdata_${inspireId}_${table}`;
  const cached = getCached(cacheKey);
  if (cached) { const parsed = parseCached(cacheKey, cached); if (parsed) return res.json({ source: 'cache', data: parsed }); }

  try {
    const url = `https://www.hepdata.net/record/ins${inspireId}?format=json&table=${encodeURIComponent(table)}`;
    const response = await fetch(url, { signal: AbortSignal.timeout(FETCH_TIMEOUT_MS) });
    if (!response.ok) throw new Error(`HEPData fetch failed: ${response.status}`);
    const data = await response.json();

    setCache(cacheKey, JSON.stringify(data));
    res.json({
      source: 'live',
      citation: 'ALICE Collaboration',
      url: `https://www.hepdata.net/record/ins${inspireId}`,
      data,
    });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

// -------------------------------------------------------------------
// JWST / JADES: High-z galaxy catalog
// Source: https://archive.stsci.edu/hlsp/jades
// Citation: Eisenstein et al. (2023)
// -------------------------------------------------------------------
app.get('/api/jwst/jades', async (_req, res) => {
  const cacheKey = 'jwst_jades_catalog';
  const cached = getCached(cacheKey);
  if (cached) { const parsed = parseCached(cacheKey, cached); if (parsed) return res.json({ source: 'cache', data: parsed }); }

  try {
    // MAST API for JADES catalog query
    const url = 'https://mast.stsci.edu/api/v0/invoke?request=Mast.Hlsp.Search&data=' +
      encodeURIComponent(JSON.stringify({
        service: 'Mast.Hlsp.Search',
        format: 'json',
        params: { hlsp_name: 'JADES', page: 1, pagesize: 50 },
      }));

    const response = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      signal: AbortSignal.timeout(FETCH_TIMEOUT_MS),
    });
    if (!response.ok) throw new Error(`MAST fetch failed: ${response.status}`);
    const data = await response.json();

    setCache(cacheKey, JSON.stringify(data));
    res.json({
      source: 'live',
      citation: 'Eisenstein, D. J. et al. (2023). JADES',
      url: 'https://archive.stsci.edu/hlsp/jades',
      data,
    });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

// -------------------------------------------------------------------
// NICER: Neutron star mass-radius
// Source: HEASARC
// Citation: Riley et al. ApJL 887 (2019) L21
// -------------------------------------------------------------------
app.get('/api/nicer/pulsars', async (_req, res) => {
  const cacheKey = 'nicer_pulsars';
  const cached = getCached(cacheKey);
  if (cached) { const parsed = parseCached(cacheKey, cached); if (parsed) return res.json({ source: 'cache', data: parsed }); }

  try {
    // HEASARC Xamin TAP query for NICER sources
    const url =
      'https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?' +
      'REQUEST=doQuery&LANG=ADQL&FORMAT=json&' +
      `QUERY=${encodeURIComponent('SELECT name, ra, dec, lii, bii FROM nicermastr LIMIT 50')}`;

    const response = await fetch(url, { signal: AbortSignal.timeout(FETCH_TIMEOUT_MS) });
    if (!response.ok) throw new Error(`HEASARC fetch failed: ${response.status}`);
    const data = await response.json();

    setCache(cacheKey, JSON.stringify(data));
    res.json({
      source: 'live',
      citation: 'Riley et al. ApJL 887 (2019) L21; Miller et al. ApJL 887 (2019) L24',
      url: 'https://heasarc.gsfc.nasa.gov/docs/nicer/',
      data,
    });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

// -------------------------------------------------------------------
// Planck 2018 cosmological parameters
// Citation: Planck Collaboration, A&A 641 (2020) A6
// -------------------------------------------------------------------
app.get('/api/planck/params', async (_req, res) => {
  const cacheKey = 'planck_params';
  const cached = getCached(cacheKey);
  if (cached) { const parsed = parseCached(cacheKey, cached); if (parsed) return res.json({ source: 'cache', data: parsed }); }

  // Planck 2018 best-fit parameters (TT,TE,EE+lowE+lensing)
  // These are the published values from Table 2 of Planck 2018 results VI
  const params = {
    H0: 67.36,
    H0_err: 0.54,
    omega_b_h2: 0.02237,
    omega_b_h2_err: 0.00015,
    omega_c_h2: 0.1200,
    omega_c_h2_err: 0.0012,
    n_s: 0.9649,
    n_s_err: 0.0042,
    tau: 0.0544,
    tau_err: 0.0073,
    ln10As: 3.044,
    ln10As_err: 0.014,
    Omega_m: 0.3153,
    Omega_m_err: 0.0073,
    Omega_Lambda: 0.6847,
    Omega_Lambda_err: 0.0073,
    sigma8: 0.8111,
    sigma8_err: 0.0060,
    age_Gyr: 13.797,
    age_Gyr_err: 0.023,
  };

  setCache(cacheKey, JSON.stringify(params));
  res.json({
    source: 'reference',
    citation: 'Planck Collaboration, A&A 641 (2020) A6, Table 2 (TT,TE,EE+lowE+lensing)',
    url: 'https://www.aanda.org/articles/aa/full_html/2020/09/aa33910-18/aa33910-18.html',
    data: params,
  });
});

// -------------------------------------------------------------------
// arXiv: Paper metadata for scientific claim anchoring
// Source: https://export.arxiv.org/api/
// Usage: GET /api/arxiv?id=2401.12345
//        GET /api/arxiv?search=bounded+resonance+theory&max=5
// -------------------------------------------------------------------

interface ArxivEntry {
  id: string;
  title: string;
  authors: string[];
  published: string;
  updated: string;
  summary: string;
  categories: string[];
  version: string;
  pdf_url: string;
  abs_url: string;
}

/** Parse arXiv Atom XML into structured JSON entries */
function parseArxivXML(xml: string): ArxivEntry[] {
  const entries: ArxivEntry[] = [];

  // Split on <entry> tags
  const entryBlocks = xml.split('<entry>').slice(1);

  for (const block of entryBlocks) {
    const entry = block.split('</entry>')[0];

    const getTag = (tag: string): string => {
      const m = entry.match(new RegExp(`<${tag}[^>]*>([\\s\\S]*?)</${tag}>`));
      return m ? m[1].trim() : '';
    };

    const getAttr = (tag: string, attr: string): string => {
      const m = entry.match(new RegExp(`<${tag}[^>]*${attr}="([^"]*)"[^>]*/>`));
      return m ? m[1] : '';
    };

    // Extract arXiv ID and version from the <id> URL
    const rawId = getTag('id'); // e.g. http://arxiv.org/abs/2401.12345v2
    const idMatch = rawId.match(/abs\/([^v]+)(v\d+)?$/);
    const arxivId = idMatch ? idMatch[1] : rawId;
    const version = idMatch && idMatch[2] ? idMatch[2] : 'v1';

    // Extract authors
    const authors: string[] = [];
    const authorMatches = entry.matchAll(/<author>\s*<name>([^<]+)<\/name>/g);
    for (const am of authorMatches) {
      authors.push(am[1].trim());
    }

    // Extract categories
    const categories: string[] = [];
    const catMatches = entry.matchAll(/<category[^>]*term="([^"]+)"/g);
    for (const cm of catMatches) {
      categories.push(cm[1]);
    }

    // Extract PDF link
    const pdfUrl = getAttr('link', 'title') === 'pdf'
      ? getAttr('link', 'href')
      : `https://arxiv.org/pdf/${arxivId}`;

    // Clean title and summary (remove newlines, collapse whitespace)
    const title = getTag('title').replace(/\s+/g, ' ');
    const summary = getTag('summary').replace(/\s+/g, ' ');

    entries.push({
      id: arxivId,
      title,
      authors,
      published: getTag('published'),
      updated: getTag('updated'),
      summary,
      categories,
      version,
      pdf_url: `https://arxiv.org/pdf/${arxivId}`,
      abs_url: `https://arxiv.org/abs/${arxivId}`,
    });
  }

  return entries;
}

// GET /api/arxiv — fetch arXiv paper metadata
app.get('/api/arxiv', async (req: Request, res: Response) => {
  const id = req.query.id as string | undefined;
  const search = req.query.search as string | undefined;
  const maxResults = Math.min(parseInt(req.query.max as string || '10', 10), 50);

  if (!id && !search) {
    return res.status(400).json({
      error: 'Provide ?id=<arxiv_id> or ?search=<query>',
      examples: [
        '/api/arxiv?id=2401.12345',
        '/api/arxiv?id=0902.1170,1609.01632',
        '/api/arxiv?search=loop+quantum+gravity&max=5',
      ],
    });
  }

  // Build arXiv API URL
  let apiUrl: string;
  let cacheKey: string;

  if (id) {
    // Direct ID lookup — supports comma-separated IDs
    const cleanIds = id.replace(/\s/g, '');
    apiUrl = `https://export.arxiv.org/api/query?id_list=${encodeURIComponent(cleanIds)}&max_results=${maxResults}`;
    cacheKey = `arxiv_id_${cleanIds}`;
  } else {
    apiUrl = `https://export.arxiv.org/api/query?search_query=all:${encodeURIComponent(search!)}&start=0&max_results=${maxResults}&sortBy=relevance&sortOrder=descending`;
    cacheKey = `arxiv_search_${search}_${maxResults}`;
  }

  // Check cache
  const cached = getCached(cacheKey);
  if (cached) {
    const parsed = parseCached(cacheKey, cached);
    if (parsed) return res.json({ source: 'cache', ...parsed });
  }

  try {
    const response = await fetch(apiUrl, { signal: AbortSignal.timeout(FETCH_TIMEOUT_MS) });
    if (!response.ok) throw new Error(`arXiv API returned ${response.status}`);
    const xml = await response.text();

    const entries = parseArxivXML(xml);

    if (entries.length === 0) {
      return res.status(404).json({
        error: id ? `No arXiv entry found for: ${id}` : `No results for: ${search}`,
      });
    }

    const result = {
      query: id ? { id } : { search, max_results: maxResults },
      count: entries.length,
      entries: id && !id.includes(',') ? entries[0] : entries,
    };

    setCache(cacheKey, JSON.stringify(result));
    res.json({ source: 'live', ...result });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

// -------------------------------------------------------------------
// .solace Verification API
// Stateless tamper-evidence checking for .solace blocks and chains.
// Any system with SHA256 can verify — no server state required.
// See docs/SOLACE_FORMAT.md for format specification.
// -------------------------------------------------------------------

/** Recompute a .solace block hash from its fields (mirrors scripts/solace.py) */
function recomputeBlockHash(block: {
  filename: string;
  chain_id: string;
  fields: Record<string, string>;
}): string {
  // Known field order (must match scripts/solace.py SolaceBlock.KNOWN_FIELDS)
  const KNOWN_FIELDS = [
    'INFO', 'EVENT', 'TIMESTAMP', 'DESCRIPTION',
    'CLAIM', 'COMPUTED', 'EXPECTED', 'TOLERANCE',
    'STATUS', 'DRIFT', 'DETAIL',
    'ARXIV_ID', 'ARXIV_VERSION', 'ARXIV_TITLE', 'ARXIV_PUBLISHED',
    'AUTHOR', 'ORCID', 'ORCID_URI', 'AUTHOR_GITHUB', 'AUTHOR_VERIFIED',
    'COMPRESSION RESPONSE', 'KEY INSIGHT', 'RECOMMENDATION',
    'CHAIN ID', 'PROTOCOL', 'NOTE',
  ];

  const lines: string[] = [];
  lines.push(`Filename: ${block.filename}`);
  lines.push('Hash (SHA256): {hash}');
  lines.push(`Chain ID: ${block.chain_id}`);
  lines.push('');

  // Render fields in canonical order
  const rendered = new Set<string>();
  for (const field of KNOWN_FIELDS) {
    if (field in block.fields) {
      const value = block.fields[field];
      if (value.includes('\n')) {
        lines.push(`[${field}]`);
        lines.push(value);
      } else {
        lines.push(`[${field}] :: ${value}`);
      }
      rendered.add(field);
    }
  }

  // Render any unknown fields at the end
  for (const [field, value] of Object.entries(block.fields)) {
    if (!rendered.has(field)) {
      if (value.includes('\n')) {
        lines.push(`[${field}]`);
        lines.push(value);
      } else {
        lines.push(`[${field}] :: ${value}`);
      }
    }
  }

  lines.push(':: EOF ::');
  const body = lines.join('\n');
  return crypto.createHash('sha256').update(body, 'utf-8').digest('hex');
}

/** Verify arXiv metadata in a .solace block against live arXiv API */
async function verifyArxivAnchor(fields: Record<string, string>): Promise<{
  arxiv_valid: boolean;
  arxiv_details: Record<string, any>;
} | null> {
  const arxivId = fields.ARXIV_ID;
  if (!arxivId) return null; // No arXiv anchor — skip

  try {
    const url = `https://export.arxiv.org/api/query?id_list=${encodeURIComponent(arxivId)}&max_results=1`;
    const response = await fetch(url, { signal: AbortSignal.timeout(FETCH_TIMEOUT_MS) });
    if (!response.ok) {
      return { arxiv_valid: false, arxiv_details: { error: `arXiv API returned ${response.status}` } };
    }

    const xml = await response.text();
    const entries = parseArxivXML(xml);

    if (entries.length === 0) {
      return { arxiv_valid: false, arxiv_details: { error: `arXiv ID ${arxivId} not found` } };
    }

    const paper = entries[0];
    const checks: Record<string, { expected: string; actual: string; match: boolean }> = {};

    // Check arXiv ID
    checks.id = { expected: arxivId, actual: paper.id, match: paper.id === arxivId };

    // Check version if anchored
    if (fields.ARXIV_VERSION) {
      checks.version = {
        expected: fields.ARXIV_VERSION,
        actual: paper.version,
        match: paper.version === fields.ARXIV_VERSION,
      };
    }

    // Check title if anchored
    if (fields.ARXIV_TITLE) {
      // Normalize whitespace for comparison
      const normalizedExpected = fields.ARXIV_TITLE.replace(/\s+/g, ' ').trim();
      const normalizedActual = paper.title.replace(/\s+/g, ' ').trim();
      checks.title = {
        expected: normalizedExpected,
        actual: normalizedActual,
        match: normalizedExpected === normalizedActual,
      };
    }

    // Check published date if anchored
    if (fields.ARXIV_PUBLISHED) {
      checks.published = {
        expected: fields.ARXIV_PUBLISHED,
        actual: paper.published,
        match: paper.published.startsWith(fields.ARXIV_PUBLISHED),
      };
    }

    const allMatch = Object.values(checks).every(c => c.match);

    return {
      arxiv_valid: allMatch,
      arxiv_details: {
        paper_id: paper.id,
        paper_title: paper.title,
        paper_version: paper.version,
        paper_published: paper.published,
        checks,
      },
    };
  } catch (err: any) {
    return { arxiv_valid: false, arxiv_details: { error: err.message } };
  }
}

// POST /api/verify — verify a single block or full chain
// Checks: hash integrity, chain linkage, and optionally arXiv anchors
app.post('/api/verify', async (req: Request, res: Response) => {
  const { block, blocks, check_arxiv } = req.body;

  // Single block verification
  if (block && !blocks) {
    if (!block.filename || !block.chain_id || !block.fields || !block.hash) {
      return res.status(400).json({
        error: 'Block must have: filename, chain_id, fields, hash',
      });
    }

    const recomputed = recomputeBlockHash(block);
    const hash_valid = recomputed === block.hash;

    const result: Record<string, any> = {
      hash_valid,
      recomputed_hash: recomputed,
      stored_hash: block.hash,
      filename: block.filename,
      chain_id: block.chain_id,
    };

    // Optional arXiv cross-verification
    if (check_arxiv && block.fields.ARXIV_ID) {
      const arxivResult = await verifyArxivAnchor(block.fields);
      if (arxivResult) {
        result.arxiv_valid = arxivResult.arxiv_valid;
        result.arxiv_details = arxivResult.arxiv_details;
      }
    }

    return res.json(result);
  }

  // Chain verification (array of blocks)
  if (blocks && Array.isArray(blocks)) {
    const results: Array<{
      index: number;
      filename: string;
      hash_valid: boolean;
      chain_valid: boolean;
      arxiv_valid?: boolean;
      arxiv_details?: Record<string, any>;
      error?: string;
    }> = [];

    let chain_intact = true;

    for (let i = 0; i < blocks.length; i++) {
      const b = blocks[i];
      if (!b.filename || !b.chain_id || !b.fields || !b.hash) {
        results.push({
          index: i,
          filename: b.filename || 'unknown',
          hash_valid: false,
          chain_valid: false,
          error: 'Missing required fields',
        });
        chain_intact = false;
        continue;
      }

      const recomputed = recomputeBlockHash(b);
      const hash_valid = recomputed === b.hash;

      // Check chain linkage (PREV_HASH must match previous block's hash)
      let chain_valid = true;
      if (i > 0) {
        const prev_hash = b.fields.PREV_HASH;
        const expected = blocks[i - 1].hash;
        if (prev_hash !== expected) {
          chain_valid = false;
          chain_intact = false;
        }
      }

      if (!hash_valid) chain_intact = false;

      const blockResult: typeof results[number] = {
        index: i,
        filename: b.filename,
        hash_valid,
        chain_valid,
      };

      // Optional arXiv cross-verification per block
      if (check_arxiv && b.fields.ARXIV_ID) {
        const arxivResult = await verifyArxivAnchor(b.fields);
        if (arxivResult) {
          blockResult.arxiv_valid = arxivResult.arxiv_valid;
          blockResult.arxiv_details = arxivResult.arxiv_details;
        }
      }

      results.push(blockResult);
    }

    return res.json({
      chain_valid: chain_intact,
      block_count: blocks.length,
      blocks_valid: results.filter(r => r.hash_valid).length,
      blocks: results,
    });
  }

  return res.status(400).json({
    error: 'Request must contain "block" (single) or "blocks" (chain array)',
    usage: {
      single: 'POST { "block": { ... }, "check_arxiv": true }',
      chain: 'POST { "blocks": [ ... ], "check_arxiv": true }',
    },
  });
});

// GET /api/verify/anchor/:file — verify a SOURCE_OF_TRUTH-style anchor
app.get('/api/verify/anchor/:file', (req: Request, res: Response) => {
  const fileName = req.params.file;

  // Validate filename (prevent path traversal)
  if (!/^[a-zA-Z0-9_.-]+$/.test(fileName)) {
    return res.status(400).json({ error: 'Invalid filename' });
  }

  const docsDir = path.join(__dirname, '..', 'docs');
  const filePath = path.join(docsDir, fileName);
  const anchorPath = path.join(docsDir, fileName.replace(/\.md$/, '') + '.anchor.json');

  // Check file exists
  if (!fs.existsSync(filePath)) {
    return res.status(404).json({ error: `File not found: ${fileName}` });
  }

  // Check anchor exists
  if (!fs.existsSync(anchorPath)) {
    return res.status(404).json({
      error: `No anchor found for ${fileName}`,
      hint: `Run: python scripts/solace.py anchor docs/${fileName} --dir docs`,
    });
  }

  // Read anchor metadata
  const anchorData = JSON.parse(fs.readFileSync(anchorPath, 'utf-8'));
  const storedHash = anchorData.content_hash;

  // Compute current hash
  const content = fs.readFileSync(filePath);
  const currentHash = crypto.createHash('sha256').update(content).digest('hex');

  const valid = currentHash === storedHash;

  res.json({
    file: fileName,
    anchor_valid: valid,
    status: valid ? 'MATCH' : 'DRIFT',
    stored_hash: storedHash,
    current_hash: currentHash,
    anchor_created: anchorData.timestamp,
    detail: valid
      ? `${fileName} unchanged since anchor`
      : `${fileName} has been modified since anchor was created`,
  });
});

// GET /api/verify/author — verify the author identity anchor
app.get('/api/verify/author', (_req: Request, res: Response) => {
  const docsDir = path.join(__dirname, '..', 'docs');
  const anchorPath = path.join(docsDir, 'AUTHOR.anchor.json');

  if (!fs.existsSync(anchorPath)) {
    return res.status(404).json({
      error: 'No author anchor found',
      hint: 'Run: python scripts/solace.py author-anchor <orcid> <name> --github <gh>',
    });
  }

  const anchorData = JSON.parse(fs.readFileSync(anchorPath, 'utf-8'));

  // Recompute identity hash
  const orcid = anchorData.orcid || '';
  const authorName = anchorData.author || '';
  const github = anchorData.github || '';
  let identityStr = `${orcid}:${authorName}`;
  if (github) identityStr += `:${github}`;

  const currentHash = crypto.createHash('sha256')
    .update(identityStr, 'utf-8')
    .digest('hex');

  const storedHash = anchorData.identity_hash;
  const valid = currentHash === storedHash;

  res.json({
    valid,
    author: authorName,
    orcid,
    orcid_uri: `https://orcid.org/${orcid}`,
    github: github || null,
    identity_hash_match: valid,
    stored_hash: storedHash,
    computed_hash: currentHash,
    anchor_block_hash: anchorData.hash,
    timestamp: anchorData.timestamp,
    detail: valid
      ? `Author identity verified: ${authorName} (ORCID: ${orcid})`
      : 'Author identity hash mismatch — anchor may have been tampered with',
  });
});

// -------------------------------------------------------------------
// Model providers: Ollama + HuggingFace LAN servers (BRT-native)
// NO OpenAI format. Direct HuggingFace via server/lan_serve.py.
// -------------------------------------------------------------------
const OLLAMA_HOST = process.env.OLLAMA_HOST || 'http://localhost:11434';
const HF_LAN_HOST = process.env.HF_LAN_HOST || 'http://localhost:5000';

// --- Ollama provider ---
app.get('/api/ollama/status', async (_req, res) => {
  try {
    const response = await fetch(`${OLLAMA_HOST}/api/tags`, {
      signal: AbortSignal.timeout(5_000),
    });
    if (!response.ok) throw new Error(`Ollama returned ${response.status}`);
    const data = await response.json() as { models?: Array<{ name: string; size: number }> };
    const models = (data.models || []).map((m: { name: string; size: number }) => ({
      name: m.name,
      size_gb: Math.round((m.size || 0) / 1e9 * 10) / 10,
    }));
    res.json({ status: 'connected', host: OLLAMA_HOST, models });
  } catch (err: any) {
    res.json({ status: 'disconnected', host: OLLAMA_HOST, error: err.message });
  }
});

app.post('/api/ollama/generate', async (req: Request, res: Response) => {
  const { model, prompt } = req.body;
  if (!model || !prompt) {
    return res.status(400).json({ error: 'Provide model and prompt' });
  }

  try {
    const response = await fetch(`${OLLAMA_HOST}/api/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        model,
        prompt,
        stream: false,
        options: { temperature: 0.1, num_predict: 2048 },
      }),
      signal: AbortSignal.timeout(120_000),
    });
    if (!response.ok) throw new Error(`Ollama returned ${response.status}`);
    const data = await response.json();
    res.json({ source: 'ollama', model, data });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

// --- HuggingFace LAN provider (BRT-native, NO OpenAI) ---
// Talks to server/lan_serve.py instances running any HF model.
// Start a model: python server/lan_serve.py --model revdrstu/WizardLM-13B-Uncensored
app.get('/api/hf/status', async (_req, res) => {
  try {
    const response = await fetch(`${HF_LAN_HOST}/status`, {
      signal: AbortSignal.timeout(5_000),
    });
    if (!response.ok) throw new Error(`HF LAN server returned ${response.status}`);
    const data = await response.json();
    res.json({ status: 'connected', host: HF_LAN_HOST, ...data as Record<string, unknown> });
  } catch (err: any) {
    res.json({ status: 'disconnected', host: HF_LAN_HOST, error: err.message });
  }
});

app.post('/api/hf/generate', async (req: Request, res: Response) => {
  const { prompt, max_tokens, temperature } = req.body;
  if (!prompt) {
    return res.status(400).json({ error: 'Provide prompt in JSON body' });
  }

  try {
    const response = await fetch(`${HF_LAN_HOST}/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        prompt,
        max_tokens: max_tokens || 2048,
        temperature: temperature ?? 0.1,
      }),
      signal: AbortSignal.timeout(300_000), // 5 min for large models
    });
    if (!response.ok) throw new Error(`HF LAN server returned ${response.status}`);
    const data = await response.json();
    res.json({ source: 'huggingface', ...data as Record<string, unknown> });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

app.post('/api/hf/glyph', async (req: Request, res: Response) => {
  const { glyph, question, context } = req.body;
  if (!glyph && !question) {
    return res.status(400).json({ error: 'Provide glyph and/or question' });
  }

  try {
    const response = await fetch(`${HF_LAN_HOST}/glyph`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ glyph, question, context }),
      signal: AbortSignal.timeout(300_000),
    });
    if (!response.ok) throw new Error(`HF LAN server returned ${response.status}`);
    const data = await response.json();
    res.json({ source: 'huggingface', ...data as Record<string, unknown> });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

app.get('/api/hf/absorb', async (_req, res) => {
  try {
    const response = await fetch(`${HF_LAN_HOST}/absorb`, {
      signal: AbortSignal.timeout(300_000),
    });
    if (!response.ok) throw new Error(`HF LAN server returned ${response.status}`);
    const data = await response.json();
    res.json({ source: 'huggingface', ...data as Record<string, unknown> });
  } catch (err: any) {
    res.status(502).json({ error: err.message, source: 'error' });
  }
});

// --- Model Router: tiered READ/WRITE routing ---
// Routes queries to fast (8B, port 5001) or reason (14B, port 5000)
// based on operation type, glyph symbol, or epistemic status.
const FAST_HOST = process.env.BRT_FAST_HOST || 'http://localhost:5001';
const REASON_HOST = process.env.BRT_REASON_HOST || 'http://localhost:5000';

const WRITE_GLYPHS = new Set(['⊢', '⊗']);
const READ_GLYPHS = new Set(['◈', '⊕', '⟳']);

app.post('/api/route', async (req: Request, res: Response) => {
  const { operation, glyph, epistemic, prompt } = req.body;

  // Classify: explicit operation or infer from glyph
  let op: 'READ' | 'WRITE' = 'READ';
  if (operation === 'WRITE' || operation === 'READ') {
    op = operation;
  } else if (glyph && WRITE_GLYPHS.has(glyph)) {
    op = 'WRITE';
  } else if (epistemic && ['DERIVED', 'ANCHORED'].includes(epistemic)) {
    op = 'WRITE';
  }

  const primaryHost = op === 'WRITE' ? REASON_HOST : FAST_HOST;
  const fallbackHost = op === 'WRITE' ? FAST_HOST : REASON_HOST;
  const primaryTier = op === 'WRITE' ? 'reason' : 'fast';
  const fallbackTier = op === 'WRITE' ? 'fast' : 'reason';

  // Try primary tier
  for (const [host, tier] of [[primaryHost, primaryTier], [fallbackHost, fallbackTier]] as const) {
    try {
      const healthResp = await fetch(`${host}/health`, { signal: AbortSignal.timeout(2_000) });
      if (!healthResp.ok) continue;

      // If no prompt, just return routing info
      if (!prompt) {
        return res.json({
          operation: op,
          tier,
          host,
          available: true,
          reason: tier === primaryTier
            ? `${op} → ${tier} (primary)`
            : `${op} → ${tier} (fallback, ${primaryTier} unavailable)`,
        });
      }

      // Forward the prompt to the model
      const genResp = await fetch(`${host}/generate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          prompt,
          max_tokens: op === 'WRITE' ? 2048 : 1024,
          temperature: op === 'WRITE' ? 0.1 : 0.05,
        }),
        signal: AbortSignal.timeout(300_000),
      });

      if (!genResp.ok) continue;
      const data = await genResp.json();
      return res.json({
        operation: op,
        tier,
        host,
        available: true,
        ...data as Record<string, unknown>,
      });
    } catch {
      continue;
    }
  }

  // Both tiers unavailable
  res.json({
    operation: op,
    tier: primaryTier,
    host: primaryHost,
    available: false,
    reason: `No model available for ${op} (both tiers offline)`,
  });
});

// GET /api/route/status — check which tiers are alive
app.get('/api/route/status', async (_req, res) => {
  const tiers: Record<string, unknown>[] = [];

  for (const [name, host] of [['fast', FAST_HOST], ['reason', REASON_HOST]] as const) {
    try {
      const r = await fetch(`${host}/health`, { signal: AbortSignal.timeout(2_000) });
      if (r.ok) {
        const statusResp = await fetch(`${host}/status`, { signal: AbortSignal.timeout(5_000) });
        const info = statusResp.ok ? await statusResp.json() as Record<string, unknown> : {};
        tiers.push({ tier: name, host, status: 'alive', ...info });
      } else {
        tiers.push({ tier: name, host, status: 'dead' });
      }
    } catch {
      tiers.push({ tier: name, host, status: 'dead' });
    }
  }

  res.json({ tiers });
});

// --- Unified provider status (both Ollama + HuggingFace) ---
app.get('/api/providers', async (_req, res) => {
  const providers: Array<Record<string, unknown>> = [];

  // Check Ollama
  try {
    const r = await fetch(`${OLLAMA_HOST}/api/tags`, { signal: AbortSignal.timeout(3_000) });
    if (r.ok) {
      const data = await r.json() as { models?: Array<{ name: string }> };
      providers.push({
        type: 'ollama', host: OLLAMA_HOST, status: 'alive',
        models: (data.models || []).map((m: { name: string }) => m.name),
      });
    }
  } catch { providers.push({ type: 'ollama', host: OLLAMA_HOST, status: 'dead' }); }

  // Check HuggingFace LAN
  try {
    const r = await fetch(`${HF_LAN_HOST}/status`, { signal: AbortSignal.timeout(3_000) });
    if (r.ok) {
      const data = await r.json() as Record<string, unknown>;
      providers.push({ type: 'huggingface', host: HF_LAN_HOST, status: 'alive', ...data });
    }
  } catch { providers.push({ type: 'huggingface', host: HF_LAN_HOST, status: 'dead' }); }

  // Check providers.json for additional registered servers
  const providersJsonPath = path.join(__dirname, 'providers.json');
  if (fs.existsSync(providersJsonPath)) {
    try {
      const registry = JSON.parse(fs.readFileSync(providersJsonPath, 'utf-8'));
      for (const p of registry.providers || []) {
        if (p.url !== OLLAMA_HOST && p.url !== HF_LAN_HOST) {
          providers.push({ type: 'huggingface', host: p.url, status: p.status, model: p.model_id });
        }
      }
    } catch { /* ignore corrupt registry */ }
  }

  res.json({ providers });
});

// -------------------------------------------------------------------
// Pipeline results: serve JSON from src/data/python-results/ live
// -------------------------------------------------------------------
const RESULTS_DIR = path.join(__dirname, '..', 'src', 'data', 'python-results');
const sseClients = new Set<Response>();

// SSE stream — must be defined BEFORE the :name param route
app.get('/api/results/stream', (req, res) => {
  res.writeHead(200, {
    'Content-Type': 'text/event-stream',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
  });
  res.write(`data: ${JSON.stringify({ type: 'connected' })}\n\n`);
  sseClients.add(res);
  req.on('close', () => sseClients.delete(res));
});

// Serve individual result files
app.get('/api/results/:name', (req, res) => {
  const name = req.params.name;
  if (!/^[a-z0-9-]+$/.test(name)) {
    return res.status(400).json({ error: 'Invalid result name' });
  }
  const filePath = path.join(RESULTS_DIR, `${name}.json`);
  try {
    const raw = fs.readFileSync(filePath, 'utf-8');
    const stat = fs.statSync(filePath);
    res.json({ source: 'pipeline', updatedAt: stat.mtimeMs, data: JSON.parse(raw) });
  } catch {
    res.status(404).json({ error: `Result '${name}' not found` });
  }
});

// List available results
app.get('/api/results', (_req, res) => {
  try {
    const files = fs.readdirSync(RESULTS_DIR)
      .filter(f => f.endsWith('.json'))
      .map(f => {
        const stat = fs.statSync(path.join(RESULTS_DIR, f));
        return { name: f.replace('.json', ''), updatedAt: stat.mtimeMs };
      });
    res.json({ results: files });
  } catch {
    res.json({ results: [] });
  }
});

// Watch python-results/ for changes and push SSE updates
let debounceTimer: ReturnType<typeof setTimeout> | null = null;
if (fs.existsSync(RESULTS_DIR)) {
  try {
    fs.watch(RESULTS_DIR, (_eventType, filename) => {
      if (!filename?.endsWith('.json')) return;
      // Debounce: file writes can trigger multiple events
      if (debounceTimer) clearTimeout(debounceTimer);
      debounceTimer = setTimeout(() => {
        const name = filename.replace('.json', '');
        const msg = JSON.stringify({ type: 'updated', name, timestamp: Date.now() });
        console.log(`[BRT API] Pipeline result updated: ${name} → notifying ${sseClients.size} client(s)`);
        for (const client of sseClients) {
          try { client.write(`data: ${msg}\n\n`); } catch { sseClients.delete(client); }
        }
      }, 300);
    });
    console.log(`[BRT API] Watching ${RESULTS_DIR} for live updates`);
  } catch (err: any) {
    console.error('[BRT API] Could not watch results directory:', err.message);
  }
} else {
  console.warn(`[BRT API] Results directory not found: ${RESULTS_DIR}`);
  console.warn('[BRT API] Pipeline live-reload will be unavailable. Run: python scripts/export_results.py');
}

// --- Catch-all error handler (prevents unhandled route errors from crashing) ---
app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
  console.error('[BRT API] Route error:', err.message);
  res.status(500).json({ error: 'Internal server error', message: err.message });
});

const server = app.listen(PORT, () => {
  console.log(`BRT API proxy server running on http://localhost:${PORT}`);
  console.log('Endpoints:');
  console.log('  GET  /api/health');
  console.log('  POST /api/verify               (.solace block/chain verification)');
  console.log('  GET  /api/verify/anchor/:file   (file anchor verification)');
  console.log('  GET  /api/verify/author         (author identity verification)');
  console.log('  GET  /api/results              (list pipeline results)');
  console.log('  GET  /api/results/stream        (SSE live updates)');
  console.log('  GET  /api/results/:name         (fetch pipeline result)');
  console.log('  GET  /api/sparc/galaxy/:name');
  console.log('  GET  /api/nist/levels/:element');
  console.log('  GET  /api/hepdata/:inspireId?table=Table1');
  console.log('  GET  /api/jwst/jades');
  console.log('  GET  /api/nicer/pulsars');
  console.log('  GET  /api/planck/params');
  console.log('  GET  /api/arxiv?id=...         (arXiv paper metadata)');
  console.log('  GET  /api/arxiv?search=...     (arXiv search)');
  console.log('  --- Model Providers ---');
  console.log('  GET  /api/providers            (all providers: Ollama + HuggingFace)');
  console.log('  POST /api/route                (tiered READ/WRITE model routing)');
  console.log('  GET  /api/route/status          (model tier health check)');
  console.log('  GET  /api/hf/status            (HuggingFace LAN server status)');
  console.log('  POST /api/hf/generate          (generate via HF model)');
  console.log('  POST /api/hf/glyph             (glyph-context query via HF)');
  console.log('  GET  /api/hf/absorb            (BRT absorption test via HF)');
});

server.on('error', (err: NodeJS.ErrnoException) => {
  if (err.code === 'EADDRINUSE') {
    console.error(`[BRT API] Port ${PORT} is already in use.`);
    console.error('[BRT API] Either stop the other process or set API_PORT=<number> to use a different port.');
    process.exit(1);
  }
  throw err;
});

// Keep connections alive longer to prevent premature drops
server.keepAliveTimeout = 65_000;   // 65s (above typical LB idle timeout of 60s)
server.headersTimeout = 66_000;     // must be > keepAliveTimeout

// --- Graceful shutdown ---
function shutdown(signal: string) {
  console.log(`[BRT API] ${signal} received, shutting down gracefully...`);
  server.close(() => {
    db.close();
    console.log('[BRT API] Server closed.');
    process.exit(0);
  });
  // Force exit after 5s if connections don't drain
  setTimeout(() => process.exit(1), 5000);
}
process.on('SIGTERM', () => shutdown('SIGTERM'));
process.on('SIGINT', () => shutdown('SIGINT'));

export default app;
