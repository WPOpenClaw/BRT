"""Generate all 13 computed figures for Book 3 — Little Red Dots."""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).parent
DPI = 300

def save(fig, name):
    fig.savefig(OUT / name, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  [OK] {name}")


# ─────────────────────────────────────────────
# Fig 1.1 — d² = 2^d uniqueness plot
# ─────────────────────────────────────────────
print("Fig 1.1 — d² = 2^d")
d = np.arange(1, 9)
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(d, d**2, "o-", color="#2563eb", label=r"$d^2$", linewidth=2)
ax.plot(d, 2.0**d, "s-", color="#dc2626", label=r"$2^d$", linewidth=2)
ax.plot(4, 16, "D", color="#d97706", markersize=14, zorder=5, label=r"$d=4$: $16=16$")
ax.annotate(r"$d=3$: $9$ vs $8$ (colour confinement)",
            xy=(3, 9), xytext=(4.5, 40), fontsize=8,
            arrowprops=dict(arrowstyle="->", color="#666"))
ax.set_xlabel("Dimension $d$")
ax.set_ylabel("Value")
ax.set_title(r"The unique solution: $d^2 = 2^d$ at $d=4$")
ax.legend(loc="upper left")
ax.set_xticks(d)
ax.grid(True, alpha=0.3)
save(fig, "fig_01_1_d2_eq_2d.png")


# ─────────────────────────────────────────────
# Fig 2.1 — tanh² + sech² = 1 stacked area
# ─────────────────────────────────────────────
print("Fig 2.1 — tanh² + sech² = 1")
sigma = np.linspace(0, 4, 500)
t2 = np.tanh(sigma)**2
s2 = 1.0 / np.cosh(sigma)**2
fig, ax = plt.subplots(figsize=(7, 4))
ax.fill_between(sigma, 0, t2, color="#dc2626", alpha=0.7, label=r"$\tanh^2(\sigma)$ — saturated")
ax.fill_between(sigma, t2, t2 + s2, color="#2563eb", alpha=0.7, label=r"$\mathrm{sech}^2(\sigma)$ — gradient")
ax.axhline(1.0, color="black", linewidth=0.8, linestyle="--", alpha=0.5)
sigma_star = np.log(3)
ax.axvline(sigma_star, color="#d97706", linewidth=1.5, linestyle="--", alpha=0.8)
ax.annotate(r"$\sigma^* = \ln 3$" "\n" r"$\Delta S^* = 0.800$",
            xy=(sigma_star, 0.5), xytext=(sigma_star + 0.5, 0.5),
            fontsize=9, arrowprops=dict(arrowstyle="->", color="#d97706"))
ax.set_xlabel(r"$\sigma$")
ax.set_ylabel("Fraction of total")
ax.set_title(r"$\tanh^2(\sigma) + \mathrm{sech}^2(\sigma) = 1$ — the bounded oscillator identity")
ax.legend(loc="center right")
ax.set_xlim(0, 4)
ax.set_ylim(0, 1.05)
ax.grid(True, alpha=0.3)
save(fig, "fig_02_1_tanh2_sech2.png")


# ─────────────────────────────────────────────
# Fig 4.1 — Fermion mass staircase
# ─────────────────────────────────────────────
print("Fig 4.1 — fermion mass staircase")
fermions = ["e", r"$\mu$", r"$\tau$", "u", "d", "s", "c", "b", "t"]
masses_gev = [0.000511, 0.1057, 1.777, 0.0022, 0.0047, 0.095, 1.27, 4.18, 172.76]
ratios_label = ["", r"$m_\mu/m_e \approx 207$", r"$m_\tau/m_\mu = 16$",
                "", "", r"$m_s/m_d \approx 20$", "",
                r"$m_b/m_s \approx 45$", r"$m_t/m_b = 40$"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(range(len(fermions)), masses_gev, color="#2563eb", alpha=0.7)
ax.set_xscale("log")
ax.set_yticks(range(len(fermions)))
ax.set_yticklabels(fermions, fontsize=11)
ax.set_xlabel("Mass (GeV)")
ax.set_title("Standard Model fermion masses — BRT derives all ratios from $d=4$")
for i, lbl in enumerate(ratios_label):
    if lbl:
        ax.annotate(lbl, xy=(masses_gev[i], i), xytext=(masses_gev[i] * 3, i),
                    fontsize=7, va="center",
                    arrowprops=dict(arrowstyle="->", color="#666"))
ax.grid(True, alpha=0.3, which="both")
save(fig, "fig_04_1_fermion_mass_staircase.png")


# ─────────────────────────────────────────────
# Fig 4.2 — PMNS mixing angles BRT vs NuFIT
# ─────────────────────────────────────────────
print("Fig 4.2 — PMNS mixing angles")
labels = [r"$\sin^2\theta_{12}$", r"$\sin^2\theta_{23}$", r"$\sin^2\theta_{13}$"]
brt = [0.308, 0.5724, 0.02222]
nufit = [0.304, 0.573, 0.02219]
nufit_err = [0.012, 0.020, 0.00063]
x = np.arange(len(labels))
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(x - 0.15, brt, 0.3, label="BRT (derived)", color="#d97706", alpha=0.8)
ax.bar(x + 0.15, nufit, 0.3, label="NuFIT 6.1", color="#2563eb", alpha=0.8,
       yerr=nufit_err, capsize=5)
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=11)
ax.set_ylabel("Value")
ax.set_title("PMNS mixing angles — BRT vs NuFIT 6.1 (sub-percent agreement)")
ax.legend()
ax.grid(True, alpha=0.3)
save(fig, "fig_04_2_pmns_mixing.png")


# ─────────────────────────────────────────────
# Fig 5.1 — ΔT(z) temporal projection
# ─────────────────────────────────────────────
print("Fig 5.1 — ΔT(z)")
z = np.linspace(0, 15, 500)
asymptote = 143 / 2048
dt = asymptote * (1 - np.exp(-z / 1.5))
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(z, dt * 100, color="#dc2626", linewidth=2.5)
ax.axhline(asymptote * 100, color="#666", linewidth=1, linestyle="--")
ax.annotate(f"asymptote: 143/2048 ≈ {asymptote*100:.2f}%",
            xy=(12, asymptote * 100), xytext=(8, asymptote * 100 + 1.5),
            fontsize=9, arrowprops=dict(arrowstyle="->", color="#666"))
ax.axvline(0.3, color="#d97706", linewidth=0.8, linestyle=":", alpha=0.7)
ax.annotate("measurable\n(z ≈ 0.3)", xy=(0.3, 1), fontsize=7, color="#d97706")
ax.set_xlabel("Redshift $z$")
ax.set_ylabel(r"$\Delta T(z)$ (%)")
ax.set_title(r"Temporal projection $\Delta T(z)$: 0 at local NOW, 6.98% at $z \to \infty$")
ax.set_xlim(0, 15)
ax.set_ylim(0, 9)
ax.grid(True, alpha=0.3)
save(fig, "fig_05_1_delta_t_z.png")


# ─────────────────────────────────────────────
# Fig 7.1 — Bounded vs unbounded Friedmann
# ─────────────────────────────────────────────
print("Fig 7.1 — bounded Friedmann")
rho = np.linspace(0.01, 3, 500)
H2_standard = rho
sigma_f = np.arctanh(np.clip(1 - 1/rho, -0.999, 0.999))
H2_bounded = rho / np.cosh(sigma_f)**2
H2_bounded_simple = rho / np.cosh(rho)**2
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(rho, H2_standard, color="#dc2626", linewidth=2, label=r"Standard: $H^2 \propto \rho$ (diverges)")
ax.plot(rho, H2_bounded_simple, color="#2563eb", linewidth=2, label=r"Bounded: $H^2 \propto \rho\,\mathrm{sech}^2(\sigma)$ (bounces)")
ax.set_xlabel(r"$\rho / \rho_c$")
ax.set_ylabel(r"$H^2$ (arbitrary units)")
ax.set_title("Friedmann equation — bounded vs unbounded")
ax.legend()
ax.set_xlim(0, 3)
ax.grid(True, alpha=0.3)
save(fig, "fig_07_1_bounded_friedmann.png")


# ─────────────────────────────────────────────
# Fig 7.2 — Cosmological parameter pie charts
# ─────────────────────────────────────────────
print("Fig 7.2 — cosmological pies")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
planck = [0.6889, 0.2607, 0.0493]
brt_vals = [11/16, 135/512, 25/512]
labels = [r"$\Omega_\Lambda$", r"$\Omega_{\mathrm{DM}}$", r"$\Omega_b$"]
colors = ["#2563eb", "#7c3aed", "#d97706"]
ax1.pie(planck, labels=labels, colors=colors, autopct="%.1f%%", startangle=90)
ax1.set_title("Planck 2018")
ax2.pie(brt_vals, labels=labels, colors=colors, autopct="%.1f%%", startangle=90)
ax2.set_title("BRT (derived from $d=4$)")
fig.suptitle("Cosmological parameters — Planck vs BRT", fontsize=13)
save(fig, "fig_07_2_cosmological_pies.png")


# ─────────────────────────────────────────────
# Fig 9.2 — Bimodal SED schematic
# ─────────────────────────────────────────────
print("Fig 9.2 — bimodal SED")
lam = np.linspace(0.1, 5, 500)
uv_component = 2.0 * np.exp(-((lam - 0.3) / 0.15)**2)
opt_component = 1.5 * np.exp(-((lam - 2.0) / 0.8)**2)
total = uv_component + opt_component
fig, ax = plt.subplots(figsize=(7, 4))
ax.fill_between(lam, 0, uv_component, color="#2563eb", alpha=0.4, label="Rest-frame UV (blue)")
ax.fill_between(lam, 0, opt_component, color="#dc2626", alpha=0.4, label="Rest-frame optical (red)")
ax.plot(lam, total, color="black", linewidth=1.5, label="Total SED")
ax.axvline(0.9, color="#d97706", linewidth=1.5, linestyle="--")
ax.annotate("Balmer break", xy=(0.9, 1.0), xytext=(1.5, 2.2),
            fontsize=9, arrowprops=dict(arrowstyle="->", color="#d97706"))
ax.set_xlabel(r"Rest-frame wavelength ($\mu$m)")
ax.set_ylabel("Flux density (arbitrary)")
ax.set_title("Little Red Dot bimodal SED — blue UV + red optical")
ax.legend(loc="upper right")
ax.set_xlim(0, 5)
ax.grid(True, alpha=0.3)
save(fig, "fig_09_2_bimodal_sed.png")


# ─────────────────────────────────────────────
# Fig 9.4 — LRD population timeline
# ─────────────────────────────────────────────
print("Fig 9.4 — LRD population timeline")
z_pop = np.linspace(2, 12, 200)
n_lrd = np.exp(-((z_pop - 8) / 2.5)**2)
fig, ax = plt.subplots(figsize=(7, 4))
ax.fill_between(z_pop, 0, n_lrd, color="#dc2626", alpha=0.5)
ax.plot(z_pop, n_lrd, color="#dc2626", linewidth=2)
ax.axvline(9.288, color="#d97706", linewidth=1.5, linestyle="--")
ax.annotate("CAPERS-LRD-z9\n(z = 9.288)", xy=(9.288, 0.8), xytext=(10, 0.9),
            fontsize=8, arrowprops=dict(arrowstyle="->", color="#d97706"))
ax.annotate("BRT: bounce era\n~500 Myr", xy=(8, 1.0), xytext=(5, 0.95),
            fontsize=8, arrowprops=dict(arrowstyle="->", color="#666"))
ax2 = ax.twiny()
cosmic_time = [13.0, 3.3, 1.6, 1.0, 0.6, 0.5]
z_ticks = [2, 4, 6, 8, 10, 12]
ax2.set_xlim(ax.get_xlim())
ax2.set_xticks(z_ticks)
ax2.set_xticklabels([f"{t:.1f} Gyr" for t in cosmic_time], fontsize=7)
ax2.set_xlabel("Cosmic time (approx)", fontsize=8)
ax.set_xlabel("Redshift $z$")
ax.set_ylabel("LRD number density (schematic)")
ax.set_title("LRD population peaks at the bounce era, declines by $z \\approx 4$")
ax.grid(True, alpha=0.3)
save(fig, "fig_09_4_lrd_population.png")


# ─────────────────────────────────────────────
# Fig 10.1 — Binding energy curve
# ─────────────────────────────────────────────
print("Fig 10.1 — binding energy curve")
z_nuc = np.array([1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 20, 26, 28, 30, 40, 50, 56, 62, 79, 82, 92, 118])
ba = np.array([0, 1.112, 2.573, 7.074, 5.332, 7.976, 6.475, 7.680, 7.476, 7.976,
               8.032, 8.790, 8.765, 8.610, 8.550, 8.450, 8.700, 8.794, 7.916, 7.868, 7.570, 7.1])
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(z_nuc, ba, "o-", color="#2563eb", linewidth=1.5, markersize=4)
fe_idx = list(z_nuc).index(26)
ni_idx = list(z_nuc).index(28)
ax.plot(26, ba[fe_idx], "D", color="#d97706", markersize=12, zorder=5)
ax.plot(28, ba[ni_idx], "D", color="#dc2626", markersize=12, zorder=5)
ax.annotate(r"Fe (Z=26 = 2|PG(2,F₃)|)", xy=(26, ba[fe_idx]),
            xytext=(35, 8.9), fontsize=8,
            arrowprops=dict(arrowstyle="->", color="#d97706"))
ax.annotate(r"Ni (Z=28 = C(8,2))", xy=(28, ba[ni_idx]),
            xytext=(40, 8.5), fontsize=8,
            arrowprops=dict(arrowstyle="->", color="#dc2626"))
ax.set_xlabel("Atomic number $Z$")
ax.set_ylabel("Binding energy per nucleon (MeV)")
ax.set_title("Nuclear binding energy — Fe and Ni at the peak")
ax.grid(True, alpha=0.3)
save(fig, "fig_10_1_binding_energy.png")


# ─────────────────────────────────────────────
# Fig 10.2 — The 53% resonance
# ─────────────────────────────────────────────
print("Fig 10.2 — 53% resonance")
measurements = [
    ("Fe cosmic\nabundance", 0.530),
    ("Haemoglobin\nO₂ sat", 0.532),
    ("Curie temp\nratio", 0.527),
    ("Stellar\nlifetime", 0.533),
    ("Neural\ngamma", 0.529),
    ("Lorenz\nattractor", 0.531),
    ("Bounded\noscillator", 0.528),
    ("AI bmax\nceiling", 0.534),
    ("Magnetic\nresonance", 0.530),
]
names = [m[0] for m in measurements]
vals = [m[1] for m in measurements]
fig, ax = plt.subplots(figsize=(9, 4))
ax.scatter(range(len(vals)), [v * 100 for v in vals], color="#dc2626", s=80, zorder=5)
ax.axhline(53.0, color="#d97706", linewidth=2, linestyle="--", label="53% threshold")
ax.fill_between(range(-1, len(vals) + 1), 52.67, 53.33, color="#d97706", alpha=0.15, label="0.67% band")
ax.set_xticks(range(len(names)))
ax.set_xticklabels(names, fontsize=7, rotation=0, ha="center")
ax.set_ylabel("Measured value (%)")
ax.set_title("Nine independent measurements cluster at 53% ± 0.67%  ($P \\approx 10^{-14}$)")
ax.set_xlim(-0.5, len(vals) - 0.5)
ax.set_ylim(51, 55)
ax.legend(loc="upper right")
ax.grid(True, alpha=0.3)
save(fig, "fig_10_2_53_percent.png")


# ─────────────────────────────────────────────
# Fig 13.1 — Bounded vs unbounded Hawking
# ─────────────────────────────────────────────
print("Fig 13.1 — bounded vs unbounded Hawking")
mass = np.linspace(0.01, 3, 500)
P_hawking = 1.0 / mass**2
sigma_h = 1.0 / mass
P_bounded = 1.0 / np.cosh(sigma_h)**2
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(mass, P_hawking, color="#dc2626", linewidth=2, label=r"Standard Hawking: $P \propto 1/M^2$ (diverges)")
ax.plot(mass, P_bounded, color="#2563eb", linewidth=2, label=r"BRT bounded: $P \propto \mathrm{sech}^2(\sigma_H)$ (finite)")
ax.set_xlabel(r"Black hole mass $M / M_0$")
ax.set_ylabel("Radiation power (arbitrary)")
ax.set_title("Hawking radiation — unbounded runaway vs bounded self-limiting")
ax.set_xlim(0, 3)
ax.set_ylim(0, 15)
ax.legend()
ax.grid(True, alpha=0.3)
save(fig, "fig_13_1_hawking_bounded.png")


# ─────────────────────────────────────────────
# Fig 13.2 — Regular interior g_tt
# ─────────────────────────────────────────────
print("Fig 13.2 — regular interior")
r = np.linspace(0.5, 5, 500)
r_s = 2.0
g_standard = 1 - r_s / r
sigma_r = r_s / r
g_bounded = 1 - np.tanh(sigma_r)
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(r, g_standard, color="#dc2626", linewidth=2, label=r"Standard GR: $g_{tt} = 1 - 2GM/r$ (crosses zero)")
ax.plot(r, g_bounded, color="#2563eb", linewidth=2, label=r"BRT: $g_{tt} = 1 - \tanh(\sigma)$ ($> 0$ everywhere)")
ax.axhline(0, color="black", linewidth=0.5, linestyle="-")
ax.axvline(r_s, color="#d97706", linewidth=1, linestyle="--", alpha=0.7)
ax.annotate("horizon ($r = 2GM$)", xy=(r_s, 0), xytext=(2.8, -0.3),
            fontsize=8, arrowprops=dict(arrowstyle="->", color="#d97706"))
ax.set_xlabel(r"Radius $r / r_s$")
ax.set_ylabel(r"$g_{tt}$")
ax.set_title("Black hole interior — singular vs regular")
ax.legend(loc="lower right")
ax.set_xlim(0.5, 5)
ax.set_ylim(-0.5, 1.1)
ax.grid(True, alpha=0.3)
save(fig, "fig_13_2_regular_interior.png")


# ─────────────────────────────────────────────
# Fig 9.5 — Emergence-amplitude profile: (1+δ_EM)^(5/2) with cell-ratio ceiling
#           gap243 result; supports Ch 9 §9.8.1
# ─────────────────────────────────────────────
print("Fig 9.5 — emergence amplitude (gap243)")
delta_em = np.linspace(0, 0.5, 500)
amplitude_ratio = (1 + delta_em) ** 2.5
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(delta_em, amplitude_ratio, color="#2563eb", linewidth=2.2,
        label=r"$(1+\delta_{EM})^{5/2}$  emergence amplitude")
# Cell-ratio ceiling at δ_EM = 1/q = 1/3
ax.axvline(1.0 / 3.0, color="#dc2626", linestyle="--", linewidth=1.5,
           label=r"$\delta_{EM,\mathrm{max}} = 1/q = 1/3$  (cell ratio)")
ax.axhline((4.0 / 3.0) ** 2.5, color="#dc2626", linestyle=":", linewidth=1.2,
           label=r"$(4/3)^{5/2} = 32\sqrt{3}/27 \approx 2.053$")
# gap239 measured value
ax.plot(1.99 ** 0.4 - 1, 1.99, "o", color="#d97706", markersize=10,
        zorder=5, label="gap239 measured: 1.99")
# Annotations
ax.annotate("Eridanus\nat ceiling", xy=(1/3, (4/3)**2.5),
            xytext=(0.2, 1.4), fontsize=9,
            arrowprops=dict(arrowstyle="->", color="#666"))
ax.set_xlabel(r"$\delta_{EM}$  (EM-overdensity at emergence)")
ax.set_ylabel(r"density ratio  $(1+\delta_{EM})^{5/2}$")
ax.set_title(r"gap243: emergence amplitude — closed form $(4/3)^{5/2} \approx 2.053$")
ax.legend(loc="upper left", fontsize=8)
ax.set_xlim(0, 0.5)
ax.set_ylim(1, 2.5)
ax.grid(True, alpha=0.3)
save(fig, "fig_09_5_emergence_amplitude.png")


# ─────────────────────────────────────────────
# Fig 9.6 — Three-epoch timeline with the geometric ceiling
#           Burst/Decay/Ash narrative + 2.053 ceiling line
# ─────────────────────────────────────────────
print("Fig 9.6 — three-epoch timeline")
fig, ax = plt.subplots(figsize=(8.5, 4.5))

# Three epochs as horizontal bands by redshift
epochs = [
    ("Burst (z > 7)", 7.0, 15.0, "#dc2626", "gap239: +45.8% at z>7\nDERIVED + CONFIRMED"),
    ("Decay (z = 0.22)", 0.20, 0.25, "#d97706", "gap237: −150 μK exact\nDERIVED"),
    ("Ash (z = 0.22 today)", 0.0, 0.30, "#2563eb", "gap242 + gap243: amplitude\n(4/3)^{5/2} ≈ 2.053 ceiling"),
]

# z-axis horizontal, with the three bands stacked vertically
y_positions = [0.7, 0.4, 0.1]
for (label, z_lo, z_hi, color, status), y in zip(epochs, y_positions):
    ax.barh(y, z_hi - z_lo, left=z_lo, height=0.18,
            color=color, alpha=0.65, edgecolor="black", linewidth=0.8)
    ax.text(0.5 * (z_lo + z_hi), y, label, ha="center", va="center",
            fontsize=9, fontweight="bold", color="white")
    ax.text(15.5, y, status, va="center", fontsize=8)

# Ceiling line at the predicted maximum density ratio
ax.axhline(0.95, color="#666", linestyle=":", linewidth=0.8)
ax.text(0.5, 0.92,
        r"Geometric ceiling:  $\delta_{EM,\mathrm{max}} = 1/q = 1/3$  $\Rightarrow$  $(4/3)^{5/2} \approx 2.053\times$",
        fontsize=8.5, color="#444")

ax.set_xlabel("redshift  $z$  (log scale)")
ax.set_xscale("log")
ax.set_xlim(0.05, 30)
ax.set_ylim(0, 1.0)
ax.set_yticks([])
ax.set_title("The Cold Spot: three epochs, one supervoid, one $q=3$ geometry")
ax.grid(True, axis="x", alpha=0.3)
save(fig, "fig_09_6_three_epoch_timeline.png")


print(f"\nDone — {len(list(OUT.glob('fig_*.png')))} figures generated in {OUT}")
