/**
 * BRT Plugin for NullAPI — adapted from openclaw-plugin/src/index.ts
 *
 * Registers BRT tools using NullAPI's OpenClawPluginApi interface:
 *   - brt_run_pipeline   — Run analysis pipeline (light/moderate/heavy)
 *   - brt_verify         — Symbolic integrity check (<1s)
 *   - brt_results        — List/fetch pipeline results
 *   - brt_solace_verify  — Verify tamper-evident .solace chains
 *   - brt_search_arxiv   — Search arXiv via cached proxy
 *   - brt_ollama_absorb  — Ollama substrate absorption test
 *   - brt_update_data    — Check NIST/Planck/PDG for updates
 *   - brt_compare        — Compare results vs baseline
 *   - brt_health         — System health check
 *
 * Also registers a TruthLibrary instance with 470+ NIST anchors.
 */

import { execSync, exec } from "child_process";
import { readFileSync, existsSync } from "fs";
import { join, resolve } from "path";
import { BRTTruthLibrary } from "./truth-library.js";

// Resolved at registration time from plugin config
let BRT_ROOT = "";
let BRT_API = "http://localhost:3001";

/** Call BRT Express API */
async function brtApi(path: string, method = "GET", body?: unknown): Promise<unknown> {
  const url = `${BRT_API}${path}`;
  const options: RequestInit = {
    method,
    headers: { "Content-Type": "application/json" },
  };
  if (body) {
    options.body = JSON.stringify(body);
  }
  const apiKey = process.env.BRT_API_KEY;
  if (apiKey) {
    (options.headers as Record<string, string>)["Authorization"] = `Bearer ${apiKey}`;
  }
  const response = await fetch(url, options);
  return response.json();
}

/** Run shell command in BRT directory */
function brtExec(cmd: string, timeoutMs = 300_000): string {
  return execSync(cmd, {
    cwd: BRT_ROOT,
    timeout: timeoutMs,
    encoding: "utf-8",
    env: { ...process.env, PYTHONPATH: BRT_ROOT },
  });
}

// ====================================================================
// Tool definitions as NullAPI-compatible agent tools
// ====================================================================

function createTools() {
  return [
    {
      name: "brt_run_pipeline",
      description:
        "Run BRT's Python analysis pipeline. Tier: 'light' (~15 min, 70 scripts), 'moderate' (~44 min), 'heavy' (~96 min).",
      parameters: {
        type: "object" as const,
        properties: {
          tier: { type: "string", enum: ["light", "moderate", "heavy"], default: "light" },
          verify: { type: "boolean", default: false },
        },
      },
      execute: (params: Record<string, unknown>) =>
        new Promise((res) => {
          const tier = (params.tier as string) || "light";
          const verify = params.verify ? " --verify" : "";
          exec(
            `python scripts/run_pipeline.py --tier ${tier}${verify}`,
            { cwd: BRT_ROOT, timeout: 600_000, env: { ...process.env, PYTHONPATH: BRT_ROOT } },
            (error, stdout, stderr) => {
              if (error) {
                res({ status: "error", message: error.message, stdout: stdout.slice(-2000), stderr: stderr.slice(-1000) });
              } else {
                res({ status: "complete", output: stdout.slice(-3000), tier });
              }
            },
          );
        }),
    },

    {
      name: "brt_verify",
      description: "Run BRT symbolic integrity verification (<1s). Checks core identity, M* bracket, status consistency.",
      parameters: { type: "object" as const, properties: {} },
      execute: async () => {
        try {
          const output = brtExec("python scripts/verify_symbolic_integrity.py", 30_000);
          return { status: output.includes("FAIL") ? "FAIL" : "PASS", output: output.slice(-2000) };
        } catch (e: unknown) {
          return { status: "error", message: (e as Error).message };
        }
      },
    },

    {
      name: "brt_results",
      description: "List or fetch BRT pipeline results. Without name → list all. With name → fetch specific result.",
      parameters: {
        type: "object" as const,
        properties: {
          name: { type: "string", description: "Result name (e.g. 'pipeline-light'). Omit to list all." },
        },
      },
      execute: async (params: Record<string, unknown>) => {
        const name = params.name as string | undefined;
        return name ? brtApi(`/api/results/${name}`) : brtApi("/api/results");
      },
    },

    {
      name: "brt_solace_verify",
      description: "Verify a .solace block/chain for tamper-evidence (SHA256 + chain linkage).",
      parameters: {
        type: "object" as const,
        properties: {
          file: { type: "string", description: "Path to .solace file (relative to BRT root)" },
          check_arxiv: { type: "boolean", default: false },
        },
        required: ["file"],
      },
      execute: async (params: Record<string, unknown>) => {
        const filePath = join(BRT_ROOT, params.file as string);
        if (!existsSync(filePath)) {
          return { error: `File not found: ${params.file}` };
        }
        const content = readFileSync(filePath, "utf-8");
        return brtApi("/api/verify", "POST", { blocks: content, check_arxiv: params.check_arxiv || false });
      },
    },

    {
      name: "brt_search_arxiv",
      description: "Search arXiv for papers related to BRT topics via cached proxy.",
      parameters: {
        type: "object" as const,
        properties: {
          query: { type: "string" },
          id: { type: "string", description: "arXiv paper ID (e.g. '2401.12345')" },
          max: { type: "number", default: 5 },
        },
      },
      execute: async (params: Record<string, unknown>) => {
        if (params.id) return brtApi(`/api/arxiv?id=${encodeURIComponent(params.id as string)}`);
        if (params.query) return brtApi(`/api/arxiv?search=${encodeURIComponent(params.query as string)}&max=${(params.max as number) || 5}`);
        return { error: "Provide either 'query' or 'id'" };
      },
    },

    {
      name: "brt_ollama_absorb",
      description: "Run BRT absorption test against an Ollama model (substrate #10).",
      parameters: {
        type: "object" as const,
        properties: { model: { type: "string", default: "llama3.1" } },
      },
      execute: async (params: Record<string, unknown>) => {
        const model = (params.model as string) || "llama3.1";
        try {
          const output = brtExec(`python scripts/ollama_substrate.py --model ${model}`, 180_000);
          return { status: "complete", model, output: output.slice(-3000) };
        } catch (e: unknown) {
          return { status: "error", model, message: (e as Error).message };
        }
      },
    },

    {
      name: "brt_update_data",
      description: "Check NIST/Planck/PDG for updated constants. Dry-run by default.",
      parameters: {
        type: "object" as const,
        properties: {
          apply: { type: "boolean", default: false },
          tier: { type: "string", enum: ["light", "moderate", "heavy"] },
        },
      },
      execute: async (params: Record<string, unknown>) => {
        const apply = params.apply as boolean;
        const cmd = apply
          ? `python scripts/ingest_and_rerun.py --apply --json${params.tier ? ` --tier ${params.tier}` : ""}`
          : "python scripts/update_constants.py --json";
        const timeout = apply ? 3600_000 : 30_000;
        try {
          const output = brtExec(cmd, timeout);
          try { return JSON.parse(output); } catch { return { status: "complete", output: output.slice(-3000) }; }
        } catch (e: unknown) {
          return { status: "error", message: (e as Error).message };
        }
      },
    },

    {
      name: "brt_compare",
      description: "Compare current results against saved baseline.",
      parameters: {
        type: "object" as const,
        properties: {
          save_baseline: { type: "boolean", default: false },
          threshold: { type: "number", default: 1.0 },
        },
      },
      execute: async (params: Record<string, unknown>) => {
        const args = params.save_baseline ? ["--save-baseline"] : ["--json"];
        if (params.threshold) args.push("--threshold", String(params.threshold));
        try {
          const output = brtExec(`python scripts/compare_results.py ${args.join(" ")}`, 60_000);
          try { return JSON.parse(output); } catch { return { status: "complete", output: output.slice(-3000) }; }
        } catch (e: unknown) {
          return { status: "error", message: (e as Error).message };
        }
      },
    },

    {
      name: "brt_health",
      description: "Check BRT system health — API, pipeline readiness, bridge connectivity.",
      parameters: { type: "object" as const, properties: {} },
      execute: async () => {
        const results: Record<string, unknown> = {};
        try { results.api = await brtApi("/api/health"); } catch { results.api = { status: "down" }; }
        const bridgeScript = join(BRT_ROOT, "bridge", "bridge-status.sh");
        if (existsSync(bridgeScript)) {
          try { results.bridge = JSON.parse(brtExec("bash bridge/bridge-status.sh --json", 15_000)); } catch { results.bridge = { status: "error" }; }
        }
        try {
          const output = brtExec("python scripts/verify_symbolic_integrity.py", 30_000);
          results.symbolic = { status: output.includes("FAIL") ? "FAIL" : "PASS" };
        } catch { results.symbolic = { status: "error" }; }
        return results;
      },
    },
  ];
}

// ====================================================================
// NullAPI Plugin Registration (OpenClawPluginApi interface)
// ====================================================================

/**
 * NullAPI/OpenClaw plugin entry point.
 *
 * Called by the plugin loader. Receives the full OpenClawPluginApi
 * which provides registerTool, registerCommand, registerHook, etc.
 */
export default function register(api: {
  pluginConfig?: { brt_root?: string; brt_api_url?: string };
  registerTool: (tool: unknown) => void;
  registerCommand?: (cmd: unknown) => void;
  registerSkill?: (skill: { name: string; path: string }) => void;
  registerHook?: (events: string | string[], handler: (...args: unknown[]) => void) => void;
  on?: (event: string, handler: (...args: unknown[]) => void) => void;
  logger?: { info: (msg: string) => void };
}) {
  const log = api.logger?.info ?? console.log;

  // Resolve BRT paths from plugin config or environment
  const config = api.pluginConfig ?? {};
  BRT_ROOT = config.brt_root || process.env.BRT_ROOT || resolve(__dirname, "..", "..", "..", "..");
  BRT_API = config.brt_api_url || process.env.BRT_API_URL || "http://localhost:3001";

  if (!existsSync(BRT_ROOT)) {
    log(`[BRT Plugin] WARNING: BRT_ROOT not found at ${BRT_ROOT}`);
  }

  // Register all tools
  const tools = createTools();
  for (const tool of tools) {
    api.registerTool({
      name: tool.name,
      description: tool.description,
      parameters: tool.parameters,
      handler: tool.execute,
    });
  }

  // Register BRT skill
  const skillPath = join(__dirname, "..", "skills", "brt", "SKILL.md");
  if (existsSync(skillPath)) {
    api.registerSkill?.({ name: "brt", path: skillPath });
  }

  // Register truth library as a verification hook
  if (api.on) {
    const truthLib = new BRTTruthLibrary(BRT_ROOT);
    api.on("after_tool_call", (result: unknown) => {
      // Attach truth library instance for downstream consumers
      if (typeof result === "object" && result !== null) {
        (result as Record<string, unknown>)._truthLibrary = truthLib;
      }
    });
  }

  log(`[BRT Plugin] Registered ${tools.length} tools for BRT at ${BRT_ROOT}`);
}
