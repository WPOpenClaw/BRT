/**
 * BRT OpenClaw Plugin — Bounded Resonance Theory tools for OpenClaw
 *
 * Registers tools that let OpenClaw's AI assistant interact with BRT:
 * - Run the Python pipeline (light/moderate/heavy tiers)
 * - Verify symbolic integrity
 * - Fetch pipeline results
 * - Verify solace chains
 * - Search arXiv papers
 * - Run Ollama substrate absorption tests
 *
 * Install: openclaw plugins install -l /path/to/BRT/openclaw-plugin
 */

import { execSync, exec } from "child_process";
import { readFileSync, existsSync } from "fs";
import { join, resolve } from "path";

// BRT root is two levels up from this plugin
const BRT_ROOT = resolve(__dirname, "..", "..");
const BRT_API = process.env.BRT_API_URL || "http://localhost:3001";

interface ToolDefinition {
  name: string;
  description: string;
  parameters: Record<string, unknown>;
  execute: (params: Record<string, unknown>) => Promise<unknown>;
}

/**
 * Helper: call BRT Express API
 */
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

/**
 * Helper: run shell command in BRT directory
 */
function brtExec(cmd: string, timeoutMs = 300_000): string {
  return execSync(cmd, {
    cwd: BRT_ROOT,
    timeout: timeoutMs,
    encoding: "utf-8",
    env: {
      ...process.env,
      PYTHONPATH: BRT_ROOT,
    },
  });
}

// ====================================================================
// Tool Definitions
// ====================================================================

const tools: ToolDefinition[] = [
  {
    name: "brt_run_pipeline",
    description:
      "Run BRT's Python analysis pipeline. Tier options: 'light' (~15 min, 70 scripts), 'moderate' (~44 min), 'heavy' (~96 min). Light tier is recommended for most uses.",
    parameters: {
      type: "object",
      properties: {
        tier: {
          type: "string",
          enum: ["light", "moderate", "heavy"],
          description: "Pipeline tier to run",
          default: "light",
        },
        verify: {
          type: "boolean",
          description: "Run verification after pipeline (adds ~2 min)",
          default: false,
        },
      },
    },
    async execute(params) {
      const tier = (params.tier as string) || "light";
      const verify = params.verify ? " --verify" : "";
      const cmd = `python scripts/run_pipeline.py --tier ${tier}${verify}`;

      return new Promise((resolve, reject) => {
        exec(cmd, {
          cwd: BRT_ROOT,
          timeout: 600_000, // 10 min max for light
          env: { ...process.env, PYTHONPATH: BRT_ROOT },
        }, (error, stdout, stderr) => {
          if (error) {
            resolve({
              status: "error",
              message: error.message,
              stdout: stdout.slice(-2000),
              stderr: stderr.slice(-1000),
            });
          } else {
            resolve({
              status: "complete",
              output: stdout.slice(-3000),
              tier,
            });
          }
        });
      });
    },
  },

  {
    name: "brt_verify",
    description:
      "Run BRT symbolic integrity verification. Checks core identity (DeltaS = tanh), M* bracket, status consistency, absorption drift, and SOT anchors. Takes <1 second.",
    parameters: { type: "object", properties: {} },
    async execute() {
      try {
        const output = brtExec("python scripts/verify_symbolic_integrity.py", 30_000);
        const passed = output.includes("PASS") && !output.includes("FAIL");
        return {
          status: passed ? "PASS" : "FAIL",
          output: output.slice(-2000),
        };
      } catch (e: any) {
        return { status: "error", message: e.message };
      }
    },
  },

  {
    name: "brt_results",
    description:
      "List or fetch BRT pipeline results. Without a name, lists all available results. With a name, fetches that specific result JSON.",
    parameters: {
      type: "object",
      properties: {
        name: {
          type: "string",
          description: "Result name to fetch (e.g., 'pipeline-light', 'gap37-lie-algebra'). Omit to list all.",
        },
      },
    },
    async execute(params) {
      const name = params.name as string | undefined;
      if (name) {
        return brtApi(`/api/results/${name}`);
      }
      return brtApi("/api/results");
    },
  },

  {
    name: "brt_solace_verify",
    description:
      "Verify a .solace block or chain for tamper-evidence. Checks SHA256 hashes and chain linkage. Can optionally cross-verify arXiv anchors.",
    parameters: {
      type: "object",
      properties: {
        file: {
          type: "string",
          description: "Path to .solace file to verify (relative to BRT root)",
        },
        check_arxiv: {
          type: "boolean",
          description: "Cross-verify arXiv metadata against live API",
          default: false,
        },
      },
      required: ["file"],
    },
    async execute(params) {
      const filePath = join(BRT_ROOT, params.file as string);
      if (!existsSync(filePath)) {
        return { error: `File not found: ${params.file}` };
      }

      try {
        const content = readFileSync(filePath, "utf-8");
        // Parse solace blocks from file and send to verify endpoint
        return brtApi("/api/verify", "POST", {
          blocks: content, // Server will parse
          check_arxiv: params.check_arxiv || false,
        });
      } catch (e: any) {
        return { error: e.message };
      }
    },
  },

  {
    name: "brt_search_arxiv",
    description:
      "Search arXiv for papers related to BRT topics. Uses BRT's cached proxy.",
    parameters: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search query (e.g., 'loop quantum gravity bounded')",
        },
        id: {
          type: "string",
          description: "arXiv paper ID to fetch directly (e.g., '2401.12345')",
        },
        max: {
          type: "number",
          description: "Max results (default 5, max 50)",
          default: 5,
        },
      },
    },
    async execute(params) {
      if (params.id) {
        return brtApi(`/api/arxiv?id=${encodeURIComponent(params.id as string)}`);
      }
      if (params.query) {
        const max = (params.max as number) || 5;
        return brtApi(`/api/arxiv?search=${encodeURIComponent(params.query as string)}&max=${max}`);
      }
      return { error: "Provide either 'query' or 'id'" };
    },
  },

  {
    name: "brt_ollama_absorb",
    description:
      "Run BRT absorption test against an Ollama model. Tests whether the model can correctly decompress BRT geometric primitives. Makes Ollama substrate #10.",
    parameters: {
      type: "object",
      properties: {
        model: {
          type: "string",
          description: "Ollama model to test (default: llama3.1)",
          default: "llama3.1",
        },
      },
    },
    async execute(params) {
      const model = (params.model as string) || "llama3.1";
      try {
        const output = brtExec(
          `python scripts/ollama_substrate.py --model ${model}`,
          180_000, // 3 min timeout
        );
        return {
          status: "complete",
          model,
          output: output.slice(-3000),
        };
      } catch (e: any) {
        return { status: "error", model, message: e.message };
      }
    },
  },

  {
    name: "brt_update_data",
    description:
      "Check trusted sources (NIST, Planck, PDG) for updated constants. Dry-run by default — shows what changed without modifying anything. Human must review before applying. With apply=true, updates constants and reruns affected gap scripts.",
    parameters: {
      type: "object",
      properties: {
        apply: {
          type: "boolean",
          description: "If true, apply updates + rerun affected scripts (default: false, dry-run only)",
          default: false,
        },
        tier: {
          type: "string",
          enum: ["light", "moderate", "heavy"],
          description: "Pipeline tier for rerun (only used with apply=true). Default: targeted scripts only.",
        },
      },
    },
    async execute(params) {
      const apply = params.apply as boolean;
      if (apply) {
        const tierArg = params.tier ? ` --tier ${params.tier}` : "";
        try {
          const output = brtExec(
            `python scripts/ingest_and_rerun.py --apply --json${tierArg}`,
            3600_000, // 1 hour for full pipeline
          );
          try {
            return JSON.parse(output);
          } catch {
            return { status: "complete", output: output.slice(-3000) };
          }
        } catch (e: any) {
          return { status: "error", message: e.message };
        }
      }
      // Dry-run: check only
      try {
        const output = brtExec(
          "python scripts/update_constants.py --json",
          30_000,
        );
        try {
          return JSON.parse(output);
        } catch {
          return { status: "complete", output: output.slice(-3000) };
        }
      } catch (e: any) {
        return { status: "error", message: e.message };
      }
    },
  },

  {
    name: "brt_compare",
    description:
      "Compare current BRT pipeline results against the saved baseline. Shows what changed after a data update or pipeline rerun. Run brt_update_data first to create a baseline.",
    parameters: {
      type: "object",
      properties: {
        save_baseline: {
          type: "boolean",
          description: "Save current results as new baseline (default: false)",
          default: false,
        },
        threshold: {
          type: "number",
          description: "Flag changes above this percentage (default: 1.0)",
          default: 1.0,
        },
      },
    },
    async execute(params) {
      const args: string[] = ["--json"];
      if (params.save_baseline) {
        args.length = 0;
        args.push("--save-baseline");
      }
      if (params.threshold) {
        args.push("--threshold", String(params.threshold));
      }
      try {
        const output = brtExec(
          `python scripts/compare_results.py ${args.join(" ")}`,
          60_000,
        );
        try {
          return JSON.parse(output);
        } catch {
          return { status: "complete", output: output.slice(-3000) };
        }
      } catch (e: any) {
        return { status: "error", message: e.message };
      }
    },
  },

  {
    name: "brt_health",
    description: "Check BRT system health — API status, pipeline readiness, and bridge connectivity.",
    parameters: { type: "object", properties: {} },
    async execute() {
      const results: Record<string, unknown> = {};

      // API health
      try {
        results.api = await brtApi("/api/health");
      } catch {
        results.api = { status: "down" };
      }

      // Bridge status
      const bridgeScript = join(BRT_ROOT, "bridge", "bridge-status.sh");
      if (existsSync(bridgeScript)) {
        try {
          const output = brtExec("bash bridge/bridge-status.sh --json", 15_000);
          results.bridge = JSON.parse(output);
        } catch {
          results.bridge = { status: "error" };
        }
      }

      // Symbolic integrity
      try {
        const output = brtExec("python scripts/verify_symbolic_integrity.py", 30_000);
        results.symbolic = {
          status: output.includes("FAIL") ? "FAIL" : "PASS",
        };
      } catch {
        results.symbolic = { status: "error" };
      }

      return results;
    },
  },
];

// ====================================================================
// Plugin Registration
// ====================================================================

/**
 * OpenClaw plugin entry point.
 * Called by OpenClaw's plugin loader when the extension is activated.
 */
export default function register(api: any) {
  // Register each tool with OpenClaw's gateway
  for (const tool of tools) {
    api.registerTool({
      name: tool.name,
      description: tool.description,
      parameters: tool.parameters,
      handler: tool.execute,
    });
  }

  // Register the BRT skill
  api.registerSkill?.({
    name: "brt",
    path: join(__dirname, "..", "skills", "brt", "SKILL.md"),
  });

  console.log(`[BRT Plugin] Registered ${tools.length} tools + BRT skill`);
}
