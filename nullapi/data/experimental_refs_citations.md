# Experimental Reference Citations

Canonical sources for all numerical values used in `data/experimental_refs.json`,
the reproducibility manifest, and BRT comparison tables.

---

## Primary Sources

### CODATA 2022 (Fine Structure Constant)

**Value:** 1/α = 137.035 999 177(21)

- Tiesinga, E., Mohr, P.J., Newell, D.B., Taylor, B.N. (2021).
  "CODATA recommended values of the fundamental physical constants: 2018."
  *Rev. Mod. Phys.* **93**, 025010.
- DOI: [10.1103/RevModPhys.93.025010](https://doi.org/10.1103/RevModPhys.93.025010)
- Updated 2022 adjustment: [physics.nist.gov/constants](https://physics.nist.gov/cuu/Constants/)

### PDG 2024 (Particle Masses, Couplings, CKM)

**Values:** α\_s(M\_Z), sin²θ\_W, G\_F, quark masses, lepton masses, M\_Z, M\_W, CKM elements

- Navas, S. et al. (Particle Data Group) (2024).
  "Review of Particle Physics."
  *Phys. Rev. D* **110**, 030001.
- DOI: [10.1103/PhysRevD.110.030001](https://doi.org/10.1103/PhysRevD.110.030001)
- Online: [pdg.lbl.gov](https://pdg.lbl.gov)

### NuFIT 6.0 (Neutrino Oscillation Parameters)

**Values:** θ₁₂, θ₂₃, θ₁₃, δ\_CP, Δm²₂₁, Δm²₃₁

- Esteban, I., Gonzalez-Garcia, M.C., Maltoni, M., Schwetz, T., Zhou, A. (2024).
  "The fate of hints: updated global analysis of three-flavor neutrino oscillations."
  *JHEP* **2024**, 071.
- DOI: [10.1007/JHEP09(2024)071](https://doi.org/10.1007/JHEP09(2024)071)
- Online: [nu-fit.org](http://www.nu-fit.org)

### Planck 2018 (Cosmological Parameters)

**Values:** Ω\_Λ, Ω\_m, Ω\_b, Ω\_DM, n\_s, H₀, σ₈, t₀

- Aghanim, N. et al. (Planck Collaboration) (2020).
  "Planck 2018 results. VI. Cosmological parameters."
  *Astron. Astrophys.* **641**, A6.
- DOI: [10.1051/0004-6361/201833910](https://doi.org/10.1051/0004-6361/201833910)
- arXiv: [1807.06209](https://arxiv.org/abs/1807.06209)

### BICEP/Keck 2021 (Tensor-to-Scalar Ratio Upper Bound)

**Value:** r < 0.036 (95% CL)

- Ade, P.A.R. et al. (BICEP/Keck Collaboration) (2021).
  "Improved Constraints on Primordial Gravitational Waves using Planck, WMAP, and BICEP/Keck Observations through the 2018 Observing Season."
  *Phys. Rev. Lett.* **127**, 151301.
- DOI: [10.1103/PhysRevLett.127.151301](https://doi.org/10.1103/PhysRevLett.127.151301)
- arXiv: [2110.00483](https://arxiv.org/abs/2110.00483)

### DESI 2024 (Dark Matter / Baryon Ratio)

**Value:** DM/baryon = 5.43

- DESI Collaboration (2024).
  "DESI 2024 VI: Cosmological Constraints from the Measurements of Baryon Acoustic Oscillations."
  *arXiv:* [2404.03002](https://arxiv.org/abs/2404.03002)

### nEDM Bound (Strong CP)

**Value:** θ\_QCD < 10⁻¹⁰

- Abel, C. et al. (2020).
  "Measurement of the Permanent Electric Dipole Moment of the Neutron."
  *Phys. Rev. Lett.* **124**, 081803.
- DOI: [10.1103/PhysRevLett.124.081803](https://doi.org/10.1103/PhysRevLett.124.081803)

---

## Upcoming Experiments (BRT Falsification Targets)

| Experiment | Observable | Sensitivity | Timeline |
|-----------|-----------|-------------|----------|
| LiteBIRD (JAXA) | r | σ(r) ≈ 0.001 | Launch 2032 |
| CMB-S4 (NSF/DOE) | r | σ(r) < 0.001 | First light ~2029 |
| Hyper-Kamiokande (Japan) | δ\_CP | ~15° resolution | Operational 2027 |
| DUNE (Fermilab) | δ\_CP | ~10-15° resolution | First beam 2029 |
| nEDM@PSI II (Switzerland) | d\_n | 10⁻²⁷ e·cm | 2027+ |
| XENON-nT / LZ / DARWIN | WIMP σ | 10⁻⁴⁸ cm² | Ongoing / ~2030 |
| KATRIN (Germany) | m(ν\_e) endpoint | ~0.2 eV | Ongoing |
| Euclid (ESA) | Σm\_ν (cosmological) | ~0.03 eV | Data 2025-2030 |
| DESI (DOE) | Σm\_ν (BAO+lensing) | ~0.02 eV | Data 2024-2029 |

---

## Key Mapping: JSON → Source

| JSON Key | Source | Table/Section |
|----------|--------|--------------|
| `CODATA_alpha_inv_2022` | CODATA 2022 | Fundamental constants |
| `PDG_sin2_thetaW_2024` | PDG 2024 | Electroweak, Table 10.2 |
| `PDG_alpha_s_MZ_2024` | PDG 2024 | QCD, §9 |
| `PDG_v_2024_GeV` | PDG 2024 | Higgs, §11 |
| `PDG_G_F_2024_GeV-2` | PDG 2024 | Electroweak, §10 |
| `PDG_m_*` | PDG 2024 | Quark/Lepton summary tables |
| `NuFIT_*` | NuFIT 6.0 | Global fit, normal ordering |
| `Planck_*` | Planck 2018 | Table 2, TT,TE,EE+lowE+lensing |
| `BICEP_r_upper_95CL` | BICEP/Keck 2021 | Combined BK18+Planck |
| `DESI_DM_baryon_ratio_2024` | DESI 2024 | BAO+CMB combined |
| `nEDM_theta_QCD_upper` | Abel et al. 2020 | nEDM measurement |
