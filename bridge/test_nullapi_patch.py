#!/usr/bin/env python3
"""
BRT → NullAPI Patch Simulation Test

Validates the patch components WITHOUT requiring a running NullAPI instance.
Tests file structure, interface compatibility, truth library anchors, and
verification logic by simulating the plugin lifecycle.

Run: python bridge/test_nullapi_patch.py
"""

import json
import os
import sys

PASS = 0
FAIL = 0
TESTS = []

def test(name, condition, detail=""):
    global PASS, FAIL
    if condition:
        PASS += 1
        TESTS.append(("PASS", name))
        print(f"  PASS  {name}")
    else:
        FAIL += 1
        TESTS.append(("FAIL", name, detail))
        print(f"  FAIL  {name}{f' — {detail}' if detail else ''}")


def main():
    global PASS, FAIL

    script_dir = os.path.dirname(os.path.abspath(__file__))
    brt_root = os.path.dirname(script_dir)
    nullapi_plugin = os.path.join(script_dir, "nullapi-plugin")

    print("=" * 60)
    print("BRT → NullAPI Patch Simulation Test")
    print("=" * 60)
    print(f"BRT root: {brt_root}")
    print(f"Plugin:   {nullapi_plugin}")
    print()

    # ================================================================
    # Phase 1: File structure validation
    # ================================================================
    print("Phase 1: File structure")

    required_files = [
        "patch-nullapi.sh",
        "nullapi-plugin/src/index.ts",
        "nullapi-plugin/src/truth-library.ts",
        "nullapi-plugin/package.json",
        "nullapi-plugin/tsconfig.json",
        "nullapi-plugin/openclaw.plugin.json",
        "nullapi-plugin/sdk/truth-library.ts",
    ]
    for f in required_files:
        path = os.path.join(script_dir, f)
        test(f"File exists: {f}", os.path.exists(path), f"Not found: {path}")

    # ================================================================
    # Phase 2: Plugin manifest validation
    # ================================================================
    print("\nPhase 2: Plugin manifest")

    manifest_path = os.path.join(nullapi_plugin, "openclaw.plugin.json")
    try:
        with open(manifest_path) as f:
            manifest = json.load(f)
        test("Manifest is valid JSON", True)
        test("Manifest has 'id'", "id" in manifest, "Missing 'id' field")
        test("Manifest id = 'brt-physics'", manifest.get("id") == "brt-physics")
        test("Manifest has configSchema", "configSchema" in manifest)
        test("configSchema requires brt_root",
             "brt_root" in manifest.get("configSchema", {}).get("properties", {}))
        test("Manifest has skills", "skills" in manifest)
    except Exception as e:
        test("Manifest is valid JSON", False, str(e))

    # ================================================================
    # Phase 3: Package.json validation
    # ================================================================
    print("\nPhase 3: Package.json")

    pkg_path = os.path.join(nullapi_plugin, "package.json")
    try:
        with open(pkg_path) as f:
            pkg = json.load(f)
        test("Package.json valid", True)
        test("Name is @brt/nullapi-plugin", pkg.get("name") == "@brt/nullapi-plugin")
        test("Type is module", pkg.get("type") == "module")
        test("Has peerDependencies on openclaw", "openclaw" in pkg.get("peerDependencies", {}))
        test("Main points to dist/index.js", pkg.get("main") == "dist/index.js")
    except Exception as e:
        test("Package.json valid", False, str(e))

    # ================================================================
    # Phase 4: TypeScript interface compatibility
    # ================================================================
    print("\nPhase 4: Interface compatibility")

    # Check that the adapted plugin exports a default register function
    plugin_src = os.path.join(nullapi_plugin, "src", "index.ts")
    try:
        with open(plugin_src) as f:
            src = f.read()
        test("Plugin exports default register()", "export default function register" in src)
        test("register() accepts api parameter", "api:" in src)
        test("Uses api.registerTool()", "api.registerTool" in src)
        test("Uses api.registerSkill()", "api.registerSkill" in src)
        test("Reads BRT_ROOT from pluginConfig", "pluginConfig" in src)
        test("Has all 9 tools", src.count('"brt_') >= 9)
        test("No 'any' type (strict TS)", ": any" not in src.replace("e: unknown", ""))

        # Verify tool names match original plugin
        expected_tools = [
            "brt_run_pipeline", "brt_verify", "brt_results",
            "brt_solace_verify", "brt_search_arxiv", "brt_ollama_absorb",
            "brt_update_data", "brt_compare", "brt_health",
        ]
        for tool in expected_tools:
            test(f"Tool '{tool}' defined", f'"{tool}"' in src)
    except Exception as e:
        test("Plugin source readable", False, str(e))

    # Check TruthLibrary SDK interface
    sdk_iface = os.path.join(nullapi_plugin, "sdk", "truth-library.ts")
    try:
        with open(sdk_iface) as f:
            iface = f.read()
        test("SDK exports TruthAnchor", "export interface TruthAnchor" in iface)
        test("SDK exports VerificationResult", "export interface VerificationResult" in iface)
        test("SDK exports TruthLibrary", "export interface TruthLibrary" in iface)
        test("TruthLibrary has verify()", "verify(" in iface)
        test("TruthLibrary has verifyText()", "verifyText(" in iface)
        test("TruthLibrary has getBounds()", "getBounds(" in iface)
        test("VerificationResult has 5 statuses",
             all(s in iface for s in ["CONFIRMED", "TENSION", "CAUTION", "INCORRECT", "UNTESTED"]))
    except Exception as e:
        test("SDK interface readable", False, str(e))

    # ================================================================
    # Phase 5: Truth library anchor validation
    # ================================================================
    print("\nPhase 5: Truth library anchors")

    truth_src = os.path.join(nullapi_plugin, "src", "truth-library.ts")
    try:
        with open(truth_src) as f:
            truth = f.read()
        test("TruthLibrary class exists", "class BRTTruthLibrary" in truth)
        test("Has CORE_ANCHORS array", "CORE_ANCHORS" in truth)

        # Check key anchors are present
        key_anchors = [
            ("NIST:alpha_inverse", "137.035999084"),
            ("PDG:sin2_theta_W", "0.23122"),
            ("Planck:H0", "67.36"),
            ("BRT:emergence_threshold", "0.800"),
            ("BRT:r_tensor", "0.0035"),
            ("BRT:H0_derived", "67.29"),
        ]
        for anchor_id, value in key_anchors:
            test(f"Anchor {anchor_id} = {value}",
                 anchor_id in truth and value in truth)

        # Check verification thresholds
        test("CONFIRMED threshold = 1%", "0.01" in truth)
        test("TENSION threshold = 5%", "0.05" in truth)
        test("CAUTION threshold = 10%", "0.10" in truth)

        # Check verifyText patterns
        test("verifyText matches 1/alpha", "1/alpha" in truth.lower() or "1/α" in truth)
        test("verifyText matches Hubble", "Hubble" in truth or "H0" in truth)
        test("verifyText matches weak mixing", "weak.mixing" in truth.lower() or "weak mixing" in truth.lower())

        # Check getBounds covers key domains
        test("getBounds covers alpha", '"alpha"' in truth or "'alpha'" in truth)
        test("getBounds covers hubble", '"hubble"' in truth or "'hubble'" in truth)
        test("getBounds covers tensor ratio", '"tensor"' in truth or "'tensor'" in truth)
    except Exception as e:
        test("Truth library readable", False, str(e))

    # ================================================================
    # Phase 6: Patch script validation
    # ================================================================
    print("\nPhase 6: Patch script")

    patch_script = os.path.join(script_dir, "patch-nullapi.sh")
    try:
        with open(patch_script) as f:
            patch = f.read()
        test("Patch script has shebang", patch.startswith("#!/usr/bin/env bash"))
        test("Patch has set -euo pipefail", "set -euo pipefail" in patch)
        test("Patch has --dry-run mode", "--dry-run" in patch)
        test("Patch has --verify mode", "--verify" in patch)
        test("Patch creates extensions/brt-physics/", "extensions/brt-physics" in patch)
        test("Patch injects TruthLibrary into plugin-sdk", "plugin-sdk/truth-library.ts" in patch)
        test("Patch creates .env.bridge", ".env.bridge" in patch)
        test("Patch adds brt:build script", "brt:build" in patch)
        test("Patch adds brt:verify script", "brt:verify" in patch)
        test("Patch adds brt:health script", "brt:health" in patch)
        test("Patch phases are sequential (1-4)", all(
            f"Phase {i}" in patch for i in range(1, 5)
        ))
    except Exception as e:
        test("Patch script readable", False, str(e))

    # ================================================================
    # Phase 7: Cross-reference with original plugin
    # ================================================================
    print("\nPhase 7: Cross-reference with original openclaw-plugin")

    original = os.path.join(brt_root, "openclaw-plugin", "src", "index.ts")
    if os.path.exists(original):
        with open(original) as f:
            orig_src = f.read()
        with open(plugin_src) as f:
            adapted_src = f.read()

        # All tool names from original should appear in adapted
        import re
        orig_tools = re.findall(r'name:\s*"(brt_\w+)"', orig_src)
        adapted_tools = re.findall(r'name:\s*"(brt_\w+)"', adapted_src)

        test(f"Original has {len(orig_tools)} tools", len(orig_tools) >= 8)
        test(f"Adapted has {len(adapted_tools)} tools", len(adapted_tools) >= 8)
        test("All original tools preserved",
             set(orig_tools).issubset(set(adapted_tools)),
             f"Missing: {set(orig_tools) - set(adapted_tools)}")

        # Adapted should use OpenClawPluginApi instead of bare register
        test("Adapted uses OpenClawPluginApi pattern",
             "pluginConfig" in adapted_src and "registerTool" in adapted_src)
        test("Adapted adds TruthLibrary hook",
             "BRTTruthLibrary" in adapted_src)
    else:
        test("Original plugin exists", False, f"Not found: {original}")

    # ================================================================
    # Phase 8: Simulated patch dry-run
    # ================================================================
    print("\nPhase 8: Simulated NullAPI integration")

    nullapi_dir = os.environ.get("NULLAPI_DIR", "/home/user/nullapi")
    if os.path.exists(nullapi_dir):
        nullapi_pkg = os.path.join(nullapi_dir, "package.json")
        with open(nullapi_pkg) as f:
            nullapi = json.load(f)

        test("NullAPI detected", True)
        test(f"NullAPI version = {nullapi.get('version', '?')}",
             nullapi.get("version", "").startswith("2026"))
        test("NullAPI exports plugin-sdk",
             "plugin-sdk" in str(nullapi.get("exports", {})))
        test("NullAPI has plugin loader",
             os.path.exists(os.path.join(nullapi_dir, "src", "plugins")))

        # Check that the plugin could be loaded
        plugin_loader = os.path.join(nullapi_dir, "src", "plugins", "loader.ts")
        if os.path.exists(plugin_loader):
            with open(plugin_loader) as f:
                loader = f.read()
            test("Loader supports extensions/ directory",
                 "extension" in loader.lower() or "plugin" in loader.lower())
        else:
            test("Plugin loader exists", os.path.exists(plugin_loader))

        # Check no conflicts with existing extensions
        ext_dir = os.path.join(nullapi_dir, "extensions")
        if os.path.isdir(ext_dir):
            existing = os.listdir(ext_dir)
            test("No 'brt-physics' conflict in extensions/",
                 "brt-physics" not in existing,
                 "Already exists — patch may overwrite")
    else:
        test("NullAPI directory found", False, f"Set NULLAPI_DIR or ensure {nullapi_dir} exists")

    # ================================================================
    # Summary
    # ================================================================
    print()
    print("=" * 60)
    total = PASS + FAIL
    print(f"Results: {PASS}/{total} PASS, {FAIL}/{total} FAIL")
    print("=" * 60)

    if FAIL > 0:
        print("\nFailed tests:")
        for t in TESTS:
            if t[0] == "FAIL":
                detail = t[2] if len(t) > 2 else ""
                print(f"  - {t[1]}{f': {detail}' if detail else ''}")

    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
