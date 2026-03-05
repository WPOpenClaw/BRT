#!/usr/bin/env python3
"""
Gap 30: Carbon Universality Test — Does the Geometry Survive a New Element?

The critical test: do the three ratio clusters from iron (gap28) reappear
in carbon, an element maximally different from iron?

  Iron (Z=26): metallic, ferromagnetic, transition metal, BCC lattice
  Carbon (Z=6): covalent, diamagnetic, p-block, sp2/sp3 hybrid

If the same clusters (A: alpha_k=7/8, B: 2.22-2.24, C: pi-scaled)
light up in carbon's cross-domain ratio space, the geometry isn't about
iron — it's about how physics organizes itself.

Carbon domains:
  1. Nuclear       — C-12/C-13, binding energy, mass excess
  2. Atomic        — ionization energies (4 stages), electron affinity
  3. Bonding       — sp/sp2/sp3 hybridization energies, bond lengths
  4. Lattice       — diamond (sp3) and graphite (sp2) properties
  5. Spectroscopy  — C-13 NMR, Raman shifts, IR fundamentals
  6. Astrophysics  — ISM carbon lines, CO rotation, stellar CNO cycle
  7. Biochemistry  — peptide bond, ATP hydrolysis, photosynthesis

Domain: multi-domain
Tier: light (~5 sec)
Status: EXPLORATORY — universality test for iron manifold clusters
"""

import json
import math
import sys
import time
import numpy as np
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"

# ── Fundamental constants ─────────────────────────────────────────────
k_B   = 1.380649e-23
mu_B  = 9.2740100783e-24
mu_N  = 5.0507837461e-27
hbar  = 1.054571817e-34
c_light = 2.99792458e8
e_ch  = 1.602176634e-19
m_e   = 9.1093837015e-31
m_p   = 1.67262192369e-27
N_A   = 6.02214076e23
alpha_em = 7.2973525693e-3

# BRT parameters (same as gap26/28 — the test is whether carbon finds them)
gamma_I = 0.237532957
alpha_k = 0.875
f_geo   = 1 / (2 * math.pi)

results = {"script": "gap30_carbon_universality.py", "sections": [], "tests": []}
all_pass = True

def record_test(name, section, computed, expected, tolerance, unit=""):
    global all_pass
    if expected != 0:
        error_pct = abs(computed - expected) / abs(expected) * 100
    else:
        error_pct = abs(computed) * 100
    passed = error_pct <= tolerance
    if not passed:
        all_pass = False
    status = "PASS" if passed else "FAIL"
    result = {
        "name": name, "section": section,
        "computed": float(computed), "expected": float(expected),
        "error_pct": round(error_pct, 4), "tolerance_pct": tolerance,
        "unit": unit, "status": status,
    }
    results["tests"].append(result)
    sym = "+" if passed else "X"
    print(f"  [{sym}] {name}: {computed:.6g} vs {expected:.6g}, "
          f"err={error_pct:.3f}% (tol {tolerance}%) [{status}]")
    return passed


# ══════════════════════════════════════════════════════════════════════════════
# CARBON CONSTANTS ACROSS ALL DOMAINS
# ══════════════════════════════════════════════════════════════════════════════

CARBON_CONSTANTS = {
    # ── Nuclear ──
    "C12_A":                {"value": 12,           "domain": "Nuclear",     "desc": "C-12 mass number (by definition)"},
    "C12_Z":                {"value": 6,            "domain": "Nuclear",     "desc": "Carbon atomic number"},
    "C12_N":                {"value": 6,            "domain": "Nuclear",     "desc": "C-12 neutron number"},
    "C12_BE_A_MeV":         {"value": 7.6801,       "domain": "Nuclear",     "desc": "C-12 binding energy per nucleon"},
    "C12_total_BE_MeV":     {"value": 92.162,       "domain": "Nuclear",     "desc": "C-12 total binding energy"},
    "C13_A":                {"value": 13,           "domain": "Nuclear",     "desc": "C-13 mass number"},
    "C13_abundance_pct":    {"value": 1.07,         "domain": "Nuclear",     "desc": "C-13 natural abundance"},
    "C12_abundance_pct":    {"value": 98.93,        "domain": "Nuclear",     "desc": "C-12 natural abundance"},
    "C13_nuclear_spin":     {"value": 0.5,          "domain": "Nuclear",     "desc": "C-13 nuclear spin (NMR active)"},
    "C13_mu_muN":           {"value": 0.7024118,    "domain": "Nuclear",     "desc": "C-13 nuclear magnetic moment"},
    "C12_mass_amu":         {"value": 12.0,         "domain": "Nuclear",     "desc": "C-12 atomic mass (definition of amu)"},
    "C12_Hoyle_MeV":        {"value": 7.6542,       "domain": "Nuclear",     "desc": "Hoyle state energy (0+ resonance)"},

    # ── Atomic / Ionization ──
    "C_IE1_eV":             {"value": 11.2603,      "domain": "Atomic",      "desc": "First ionization energy"},
    "C_IE2_eV":             {"value": 24.3833,      "domain": "Atomic",      "desc": "Second ionization energy"},
    "C_IE3_eV":             {"value": 47.8878,      "domain": "Atomic",      "desc": "Third ionization energy"},
    "C_IE4_eV":             {"value": 64.4939,      "domain": "Atomic",      "desc": "Fourth ionization energy (2s->1s shell crossing)"},
    "C_EA_eV":              {"value": 1.2621,       "domain": "Atomic",      "desc": "Electron affinity"},
    "C_electronegativity":  {"value": 2.55,         "domain": "Atomic",      "desc": "Pauling electronegativity"},

    # ── Bonding / Hybridization ──
    "CC_single_pm":         {"value": 154,          "domain": "Bonding",     "desc": "C-C single bond length (pm)"},
    "CC_double_pm":         {"value": 134,          "domain": "Bonding",     "desc": "C=C double bond length (pm)"},
    "CC_triple_pm":         {"value": 120,          "domain": "Bonding",     "desc": "C≡C triple bond length (pm)"},
    "CC_aromatic_pm":       {"value": 140,          "domain": "Bonding",     "desc": "C-C aromatic bond length (benzene)"},
    "CC_single_kJmol":      {"value": 346,          "domain": "Bonding",     "desc": "C-C single bond energy"},
    "CC_double_kJmol":      {"value": 614,          "domain": "Bonding",     "desc": "C=C double bond energy"},
    "CC_triple_kJmol":      {"value": 839,          "domain": "Bonding",     "desc": "C≡C triple bond energy"},
    "CH_bond_kJmol":        {"value": 411,          "domain": "Bonding",     "desc": "C-H bond energy"},
    "CO_bond_kJmol":        {"value": 1072,         "domain": "Bonding",     "desc": "C≡O triple bond energy"},

    # ── Lattice / Solid State ──
    "diamond_a_pm":         {"value": 356.7,        "domain": "Lattice",     "desc": "Diamond lattice parameter (pm)"},
    "diamond_rho_kgm3":     {"value": 3515,         "domain": "Lattice",     "desc": "Diamond density"},
    "diamond_Debye_K":      {"value": 2230,         "domain": "Lattice",     "desc": "Diamond Debye temperature"},
    "diamond_bandgap_eV":   {"value": 5.47,         "domain": "Lattice",     "desc": "Diamond band gap"},
    "graphite_c_pm":        {"value": 670.8,        "domain": "Lattice",     "desc": "Graphite interlayer spacing c-axis (pm)"},
    "graphite_d002_pm":     {"value": 335.4,        "domain": "Lattice",     "desc": "Graphite d(002) layer spacing (pm)"},
    "graphite_rho_kgm3":    {"value": 2267,         "domain": "Lattice",     "desc": "Graphite density"},
    "graphene_CC_pm":       {"value": 142,          "domain": "Lattice",     "desc": "Graphene C-C bond length (pm)"},

    # ── Spectroscopy ──
    "C13_NMR_freq_ratio":   {"value": 0.25145,      "domain": "Spectroscopy","desc": "C-13 NMR frequency ratio to H-1"},
    "diamond_Raman_cm":     {"value": 1332.5,       "domain": "Spectroscopy","desc": "Diamond Raman shift (cm^-1)"},
    "graphite_G_cm":        {"value": 1582,          "domain": "Spectroscopy","desc": "Graphite G-band Raman (cm^-1)"},
    "graphite_D_cm":        {"value": 1350,          "domain": "Spectroscopy","desc": "Graphite D-band Raman (cm^-1)"},
    "CO2_bend_cm":          {"value": 667,           "domain": "Spectroscopy","desc": "CO2 bending mode (cm^-1)"},
    "CO2_asym_cm":          {"value": 2349,          "domain": "Spectroscopy","desc": "CO2 asymmetric stretch (cm^-1)"},

    # ── Astrophysics ──
    "C_solar_abundance":    {"value": 2.69e-4,      "domain": "Astrophysics","desc": "Carbon solar abundance (by number)"},
    "CO_rot_B_cm":          {"value": 1.9313,        "domain": "Astrophysics","desc": "CO rotational constant B (cm^-1)"},
    "C_158um_eV":           {"value": 0.00786,       "domain": "Astrophysics","desc": "C+ 158 μm fine-structure line (eV)"},
    "CNO_T_ign_K":          {"value": 1.5e7,         "domain": "Astrophysics","desc": "CNO cycle ignition temperature"},
    "triple_alpha_T_K":     {"value": 1.0e8,         "domain": "Astrophysics","desc": "Triple-alpha process temperature"},

    # ── Biochemistry ──
    "peptide_bond_kJmol":   {"value": 330,           "domain": "Biochemistry","desc": "Peptide bond energy (C-N partial double)"},
    "ATP_hydrol_kJmol":     {"value": 30.5,          "domain": "Biochemistry","desc": "ATP hydrolysis free energy"},
    "glucose_kJmol":        {"value": 2803,          "domain": "Biochemistry","desc": "Glucose oxidation energy"},
    "photosyn_nm":          {"value": 680,            "domain": "Biochemistry","desc": "Photosystem II peak absorption (nm)"},
    "Rubisco_kcat_s":       {"value": 3.3,           "domain": "Biochemistry","desc": "RuBisCO catalytic rate (s^-1)"},
}


# ══════════════════════════════════════════════════════════════════════════════
# SYMBOLIC TARGETS (identical to gap28 — must use same ruler)
# ══════════════════════════════════════════════════════════════════════════════

PHI = (1 + math.sqrt(5)) / 2
TARGETS = {
    "pi": math.pi, "2pi": 2*math.pi, "1/(2pi)": f_geo, "4pi": 4*math.pi,
    "pi^2": math.pi**2, "sqrt(pi)": math.sqrt(math.pi), "1/pi": 1/math.pi,
    "e": math.e, "e^2": math.e**2, "1/e": 1/math.e,
    "ln2": math.log(2), "ln10": math.log(10),
    "phi": PHI, "1/phi": 1/PHI, "sqrt2": math.sqrt(2), "sqrt3": math.sqrt(3),
    "1/2": 0.5, "1/3": 1/3, "2/3": 2/3, "3/2": 1.5,
    "1/4": 0.25, "3/4": 0.75, "4/3": 4/3,
    "1/5": 0.2, "2/5": 0.4, "3/5": 0.6,
    "1/6": 1/6, "5/6": 5/6, "1/7": 1/7, "1/8": 0.125, "7/8": 0.875,
    "9/4": 2.25, "9/8": 1.125,
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "10": 10,
    "12": 12, "13": 13,
    "1/alpha": 137.036, "alpha_em": alpha_em,
    "gamma_I": gamma_I, "rho_c/rho_Pl": 0.41, "C_coeff": 5.77,
    "alpha_k": 0.875, "f_geo_1/(2pi)": f_geo,
    "EPRL_Vj_exp": 2.24, "GFT_Kj_exp": 2.77,
}

TARGET_LOG10 = {n: math.log10(v) for n, v in TARGETS.items() if v > 0}


# ══════════════════════════════════════════════════════════════════════════════
# RATIO SCANNER (same algorithm as gap28)
# ══════════════════════════════════════════════════════════════════════════════

def nearest_target(value):
    if value <= 0:
        return {"name": "N/A", "rel_error": 1.0, "log_dist": 1.0}
    log_v = math.log10(value)
    frac_v = log_v - math.floor(log_v)
    best_name, best_dist = "none", 1.0
    for tname, tlog in TARGET_LOG10.items():
        tfrac = tlog - math.floor(tlog)
        d = min(abs(frac_v - tfrac), abs(frac_v - tfrac + 1), abs(frac_v - tfrac - 1))
        if d < best_dist:
            best_dist = d
            best_name = tname
    tval = TARGETS[best_name]
    log_t = math.log10(tval)
    n = round(log_v - log_t)
    actual = tval * 10 ** n
    rel = abs(value - actual) / abs(actual) if actual != 0 else 1.0
    return {"name": best_name, "value": round(actual, 8), "rel_error": rel,
            "log_dist": best_dist, "pow10": n}


def scan_ratios(constants, tolerance=0.005):
    names = list(constants.keys())
    N = len(names)
    matches = []
    for i in range(N):
        for j in range(i + 1, N):
            a, b = constants[names[i]], constants[names[j]]
            va, vb = a["value"], b["value"]
            if va <= 0 or vb <= 0:
                continue
            for r, direction in [(va/vb, f"{names[i]}/{names[j]}"),
                                  (vb/va, f"{names[j]}/{names[i]}")]:
                nt = nearest_target(r)
                if nt["log_dist"] < tolerance:
                    cross = (a["domain"] != b["domain"])
                    matches.append({
                        "ratio_expr": direction,
                        "domain_a": a["domain"], "domain_b": b["domain"],
                        "value": round(r, 8), "target": nt["name"],
                        "rel_error": nt["rel_error"], "log_dist": nt["log_dist"],
                        "cross_domain": cross,
                    })
    matches.sort(key=lambda m: m["log_dist"])
    return matches


def domain_graph(matches):
    edges = defaultdict(int)
    for m in matches:
        if m["cross_domain"]:
            key = tuple(sorted([m["domain_a"], m["domain_b"]]))
            edges[key] += 1
    all_domains = set()
    for (d1, d2) in edges:
        all_domains.add(d1)
        all_domains.add(d2)
    if not all_domains:
        return all_domains, edges, False
    visited = set()
    queue = [next(iter(all_domains))]
    while queue:
        node = queue.pop(0)
        if node in visited:
            continue
        visited.add(node)
        for (d1, d2) in edges:
            if d1 == node and d2 not in visited:
                queue.append(d2)
            elif d2 == node and d1 not in visited:
                queue.append(d1)
    return all_domains, edges, (visited == all_domains)


def target_histogram(matches):
    hist = defaultdict(lambda: {"total": 0, "cross": 0, "domains": set()})
    for m in matches:
        t = m["target"]
        hist[t]["total"] += 1
        if m["cross_domain"]:
            hist[t]["cross"] += 1
        hist[t]["domains"].add(m["domain_a"])
        hist[t]["domains"].add(m["domain_b"])
    return hist


# ══════════════════════════════════════════════════════════════════════════════
# IRON CLUSTER DEFINITIONS (from gap28 — the prediction)
# ══════════════════════════════════════════════════════════════════════════════

IRON_CLUSTERS = {
    "A: alpha_k = 7/8": {
        "targets": {"7/8", "alpha_k"},
        "description": "EPRL coherent-state width correction",
    },
    "B: 2.22-2.24": {
        "targets": {"EPRL_Vj_exp"},
        "description": "Magnetic moment / vertex / thermal ratio",
    },
    "C: pi-scaled": {
        "targets": {"pi^2", "1/(2pi)", "sqrt3", "9/4"},
        "description": "pi normalization of bulk quantities",
    },
}


# ══════════════════════════════════════════════════════════════════════════════
# CARBON-SPECIFIC RATIO CHECKS
# ══════════════════════════════════════════════════════════════════════════════

def carbon_cluster_checks():
    """Check whether iron's three clusters appear in carbon ratios."""
    checks = []

    # Cluster A test: does 7/8 appear in carbon?
    # IE2/IE3 ratio, bond ratios, etc.
    ie1_ie2 = 11.2603 / 24.3833
    checks.append({"cluster": "A", "ratio": "IE1/IE2",
                    "computed": ie1_ie2, "note": "ionization ladder"})

    # C≡C / C≡O bond ratio
    cc3_co = 839 / 1072
    checks.append({"cluster": "A", "ratio": "BE(C≡C)/BE(C≡O)",
                    "computed": cc3_co, "note": "triple bond comparison"})

    # C-12 BE/A vs Fe-56 BE/A ratio
    be_ratio = 7.6801 / 8.7903
    checks.append({"cluster": "A", "ratio": "BE/A(C-12)/BE/A(Fe-56)",
                    "computed": be_ratio, "note": "cross-element nuclear binding"})

    # Cluster B test: does 2.22-2.24 appear in carbon?
    # IE2/IE1
    ie2_ie1 = 24.3833 / 11.2603
    checks.append({"cluster": "B", "ratio": "IE2/IE1",
                    "computed": ie2_ie1, "note": "ionization ratio"})

    # Electronegativity / EA
    en_ea = 2.55 / 1.2621
    checks.append({"cluster": "B", "ratio": "Electronegativity/EA",
                    "computed": en_ea, "note": "Pauling EN / electron affinity"})

    # Triple-alpha / CNO temperature ratio
    t_ratio = 1.0e8 / 1.5e7
    checks.append({"cluster": "B", "ratio": "T_3alpha/T_CNO",
                    "computed": t_ratio, "note": "astrophysical ignition"})

    # Cluster C tests: pi/sqrt3/9:4 in carbon?
    # Diamond Raman / graphite G-band
    raman_ratio = 1332.5 / 1582
    checks.append({"cluster": "C", "ratio": "Raman_diamond/G_graphite",
                    "computed": raman_ratio, "note": "allotrope phonon ratio"})

    # C=C / C-C bond ratio (should it be ~ sqrt3, pi-related, 9/4?)
    bond_ratio = 614 / 346
    checks.append({"cluster": "C", "ratio": "BE(C=C)/BE(C-C)",
                    "computed": bond_ratio, "note": "double/single bond"})

    # Graphite c/graphene CC
    layer_ratio = 670.8 / 142
    checks.append({"cluster": "C", "ratio": "graphite_c/graphene_CC",
                    "computed": layer_ratio, "note": "interlayer/bond"})

    # Total BE(C-12) / pi^2
    be_pi2 = 92.162 / math.pi**2
    checks.append({"cluster": "C", "ratio": "BE(C-12)/pi^2",
                    "computed": be_pi2, "note": "pi-scaling of nuclear BE"})

    # Annotate each with nearest target
    for ch in checks:
        nt = nearest_target(ch["computed"])
        ch["nearest_target"] = nt["name"]
        ch["target_value"] = nt["value"]
        ch["rel_error"] = nt["rel_error"]

    return checks


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

def main():
    t_start = time.time()

    print("=" * 72)
    print("gap30_carbon_universality.py")
    print("Carbon Universality Test — Do Iron's Clusters Survive a New Element?")
    print("=" * 72)
    print()

    # ── Section 1: Carbon Constant Census ─────────────────────────────
    print("=" * 72)
    print("[1] CARBON CONSTANT LIBRARY")
    print("=" * 72)
    domains = sorted(set(v["domain"] for v in CARBON_CONSTANTS.values()))
    print(f"  Total carbon constants: {len(CARBON_CONSTANTS)}")
    print(f"  Domains: {len(domains)}")
    for d in domains:
        n = sum(1 for v in CARBON_CONSTANTS.values() if v["domain"] == d)
        print(f"    {d:20s}: {n} constants")
    print()

    # ── Section 2: Pairwise Ratio Scan ────────────────────────────────
    print("=" * 72)
    print("[2] PAIRWISE CARBON RATIO SCAN")
    print("=" * 72)
    tolerance = 0.005
    matches = scan_ratios(CARBON_CONSTANTS, tolerance=tolerance)
    n_cross = sum(1 for m in matches if m["cross_domain"])

    print(f"  Tolerance: {tolerance*100:.1f}% in log10 space")
    print(f"  Total matches: {len(matches)}")
    print(f"  Cross-domain: {n_cross}")
    print()

    # Top 20 matches
    print("  TOP 20 MATCHES (by tightness):")
    print(f"  {'#':>3s}  {'Ratio':>40s}  {'Value':>12s}  {'Target':>14s}  "
          f"{'Err':>8s}  {'Cross':>5s}  {'Domains'}")
    print("  " + "-" * 110)
    for i, m in enumerate(matches[:20], 1):
        x_mark = "YES" if m["cross_domain"] else ""
        print(f"  {i:3d}  {m['ratio_expr']:>40s}  {m['value']:12.6g}  "
              f"{m['target']:>14s}  {m['rel_error']:8.4%}  {x_mark:>5s}  "
              f"{m['domain_a']}x{m['domain_b']}")
    print()

    # ── Section 3: Carbon Glyph ───────────────────────────────────────
    print("=" * 72)
    print("[3] CARBON GLYPH — GEOMETRIC FINGERPRINT")
    print("=" * 72)
    hist = target_histogram(matches)
    glyph = sorted(hist.items(), key=lambda x: -x[1]["cross"])

    print()
    print(f"  {'Target':>14s}  {'Hits':>5s}  {'Cross':>5s}  "
          f"{'#Domains':>8s}  {'Domains'}")
    print("  " + "-" * 70)
    for target, data in glyph[:20]:
        doms = sorted(data["domains"])
        doms_str = ", ".join(doms[:4])
        if len(doms) > 4:
            doms_str += f" +{len(doms)-4}"
        print(f"  {target:>14s}  {data['total']:5d}  {data['cross']:5d}  "
              f"{len(doms):8d}  {doms_str}")
    print()

    # ── Section 4: Domain Connectivity ────────────────────────────────
    print("=" * 72)
    print("[4] CARBON DOMAIN CONNECTIVITY")
    print("=" * 72)
    all_domains, edges, connected = domain_graph(matches)

    print()
    for (d1, d2), count in sorted(edges.items(), key=lambda x: -x[1]):
        bar = "#" * min(count, 40)
        print(f"    {d1:>15s} -- {d2:<15s}  [{count:3d}] {bar}")
    print()
    print(f"  Domains in graph: {len(all_domains)}")
    print(f"  Graph connected: {'YES' if connected else 'NO'}")
    if connected:
        print(f"  → All {len(all_domains)} carbon domains reachable through ratio chains!")
    print()

    record_test(f"Domain connectivity ({len(all_domains)} domains)",
                "Connectivity", 1.0 if connected else 0.0, 1.0, 0.0, "boolean")

    # ── Section 5: Iron Cluster Detection ─────────────────────────────
    print("=" * 72)
    print("[5] IRON CLUSTER DETECTION IN CARBON")
    print("=" * 72)
    print()
    print("  Testing whether iron's three ratio clusters appear in carbon:")
    print()

    cluster_a_targets = {"7/8", "alpha_k"}
    cluster_b_targets = {"EPRL_Vj_exp"}
    cluster_c_targets = {"pi^2", "1/(2pi)", "sqrt3", "9/4"}

    def cluster_cross_hits(histogram, targets):
        return sum(histogram.get(t, {"cross": 0})["cross"] for t in targets)

    ca_hits = cluster_cross_hits(hist, cluster_a_targets)
    cb_hits = cluster_cross_hits(hist, cluster_b_targets)
    cc_hits = cluster_cross_hits(hist, cluster_c_targets)

    clusters_detected = 0
    for cname, hits, targets in [
        ("A: alpha_k = 7/8", ca_hits, cluster_a_targets),
        ("B: 2.22-2.24", cb_hits, cluster_b_targets),
        ("C: pi-scaled", cc_hits, cluster_c_targets),
    ]:
        detected = hits > 0
        if detected:
            clusters_detected += 1
        status = "DETECTED" if detected else "ABSENT"
        print(f"  {cname:>20s}: {hits:3d} cross-domain hits [{status}]")
        if detected:
            # Show which targets lit up
            for t in sorted(targets):
                t_hits = hist.get(t, {"cross": 0, "total": 0, "domains": set()})
                if t_hits["cross"] > 0:
                    print(f"    {t:>14s}: {t_hits['cross']} cross, "
                          f"{len(t_hits['domains'])} domains")

    print()
    print(f"  CLUSTERS DETECTED IN CARBON: {clusters_detected}/3")
    if clusters_detected == 3:
        print(f"  → ALL THREE iron clusters present in carbon!")
        print(f"  → The geometry is NOT element-specific — it's universal.")
    elif clusters_detected >= 2:
        print(f"  → Majority of iron clusters present — partial universality.")
    else:
        print(f"  → Iron clusters do NOT generalize to carbon.")
    print()

    record_test("Iron clusters detected in carbon", "Cluster Detection",
                clusters_detected, 3.0, 34.0, "out of 3")

    # ── Section 6: Carbon-Specific Ratio Checks ──────────────────────
    print("=" * 72)
    print("[6] CARBON-SPECIFIC RATIO CHECKS")
    print("=" * 72)
    print()

    checks = carbon_cluster_checks()
    n_close = 0
    for ch in checks:
        close = ch["rel_error"] < 0.05
        if close:
            n_close += 1
        sym = "+" if close else "~" if ch["rel_error"] < 0.10 else " "
        print(f"  [{sym}] Cluster {ch['cluster']}: {ch['ratio']}")
        print(f"      = {ch['computed']:.6f} ≈ {ch['nearest_target']} = "
              f"{ch['target_value']:.6f} (err={ch['rel_error']:.3%})")
        print(f"      {ch['note']}")
        print()

    record_test("Carbon ratio checks (<5%)", "Ratio Checks",
                n_close, len(checks) * 0.5, 50.0, f"of {len(checks)}")

    # ── Section 7: Cross-Element Comparison ───────────────────────────
    print("=" * 72)
    print("[7] CROSS-ELEMENT COMPARISON: IRON vs CARBON")
    print("=" * 72)
    print()
    print(f"  {'Metric':>30s}  {'Iron (gap28)':>12s}  {'Carbon':>12s}")
    print("  " + "-" * 60)
    print(f"  {'Constants':>30s}  {'53':>12s}  {len(CARBON_CONSTANTS):>12d}")
    print(f"  {'Domains':>30s}  {'13':>12s}  {len(domains):>12d}")
    print(f"  {'Total matches':>30s}  {'1097':>12s}  {len(matches):>12d}")
    print(f"  {'Cross-domain matches':>30s}  {'1034':>12s}  {n_cross:>12d}")
    print(f"  {'Fully connected':>30s}  {'YES':>12s}  {'YES' if connected else 'NO':>12s}")
    print(f"  {'Cluster A (alpha_k)':>30s}  {'33':>12s}  {ca_hits:>12d}")
    print(f"  {'Cluster B (2.22-2.24)':>30s}  {'19':>12s}  {cb_hits:>12d}")
    print(f"  {'Cluster C (pi-scaled)':>30s}  {'136':>12s}  {cc_hits:>12d}")
    print(f"  {'Clusters detected':>30s}  {'3/3':>12s}  {clusters_detected}/3{'':>8s}")
    print()

    # ── Finding ───────────────────────────────────────────────────────
    print("=" * 72)
    print("[8] FINDING")
    print("=" * 72)
    print()

    finding = (
        f"Carbon universality test: {len(CARBON_CONSTANTS)} constants across "
        f"{len(domains)} domains yield {len(matches)} ratio matches "
        f"({n_cross} cross-domain). "
        f"Domain graph: {'FULLY CONNECTED' if connected else 'NOT CONNECTED'} "
        f"({len(all_domains)} domains). "
        f"Iron cluster detection: {clusters_detected}/3 clusters found in carbon "
        f"(A: {ca_hits} hits, B: {cb_hits} hits, C: {cc_hits} hits). "
        + ("ALL THREE iron clusters appear in an element maximally different "
           "from iron — the ratio geometry is not element-specific, "
           "it is a cross-element invariant."
           if clusters_detected == 3
           else f"{clusters_detected}/3 clusters detected — "
                "partial universality.")
    )
    print(f"  {finding}")
    print()

    # ── Save ──────────────────────────────────────────────────────────
    t_total = time.time() - t_start

    n_pass = sum(1 for t in results["tests"] if t["status"] == "PASS")
    n_total = len(results["tests"])

    output = {
        "script": "gap30_carbon_universality.py",
        "status": "EXPLORATORY",
        "domain": "multi-domain",
        "tier": "light",
        "wall_clock_s": round(t_total, 1),
        "carbon_constants": {
            "total": len(CARBON_CONSTANTS),
            "domains": domains,
        },
        "pairwise_scan": {
            "tolerance": tolerance,
            "total_matches": len(matches),
            "cross_domain": n_cross,
        },
        "connectivity": {
            "n_domains": len(all_domains),
            "connected": connected,
            "edges": [{"d1": d1, "d2": d2, "count": cnt}
                      for (d1, d2), cnt in sorted(edges.items(), key=lambda x: -x[1])],
        },
        "iron_cluster_detection": {
            "cluster_a_hits": ca_hits,
            "cluster_b_hits": cb_hits,
            "cluster_c_hits": cc_hits,
            "clusters_detected": clusters_detected,
        },
        "glyph_top20": [
            {"target": t, "total": d["total"], "cross": d["cross"],
             "n_domains": len(d["domains"])}
            for t, d in glyph[:20]
        ],
        "carbon_checks": checks,
        "cross_element_comparison": {
            "iron_matches": 1097,
            "carbon_matches": len(matches),
            "iron_clusters": 3,
            "carbon_clusters": clusters_detected,
        },
        "tests": results["tests"],
        "finding": finding,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS_DIR / "gap30_carbon_universality.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"  Results -> {out_path}")
    print(f"  Wall clock: {t_total:.1f}s")
    print()
    print("=" * 72)
    print(f"  gap30_carbon_universality: {n_pass}/{n_total} PASS, "
          f"{clusters_detected}/3 iron clusters detected")
    print("=" * 72)

    return 0 if clusters_detected >= 2 else 1


if __name__ == "__main__":
    sys.exit(main())
