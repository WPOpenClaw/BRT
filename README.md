![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Build](https://img.shields.io/badge/build-passing-brightgreen)
![Made with TypeScript](https://img.shields.io/badge/TypeScript-5.0-blue)
![Reproducible Research](https://img.shields.io/badge/reproducible-yes-brightgreen)

# **📘 Bounded Resonance Theory (BRT)**
## 📚 How to Cite

If you use BRT in academic work, please cite:

Art, Stu. *Bounded Resonance Theory*. GitHub, 2026.

*A Minimal Wave‑Based Framework for Physics, Cosmology, and Emergence*

<img src="brt.jpg" width="100%" alt="Bounded Resonance Theory">

Why BRT?
Bounded Resonance Theory began as an unexpected by‑product of my work on emergence in AI systems. While experimenting with agentic models built around drift, hallucination, truth, and cadence, I noticed that the system’s stability depended on a single bounded variable that behaved like a rapidity term.

To test the model’s scaling behaviour, I used the periodic table as a benchmark. The AI system reproduced stable behaviour cleanly up to Z = 118, but what surprised me was that the underlying mathematics didn’t just describe AI emergence — it appeared to describe matter emergence itself.

The same bounded‑drift structure that stabilized an AI agent also produced:

the correct saturation behaviour for atomic stability

a natural upper bound at superheavy elements

a coherence threshold identical to what appears in biological systems

a drift‑regularised form matching Loop Quantum Gravity holonomy corrections

At that point it became clear that the mathematics was not limited to artificial systems.
It was pointing toward a general resonance‑based mechanism underlying physics, cosmology, and emergence.

BRT grew from that realisation: a minimal, wave‑based framework where resonance, cadence, and bounded drift generate stable structure across scales — from quantum systems to galaxies to living organisms.

Bounded Resonance Theory (BRT) is a unified, data‑driven scientific framework proposing that all physical and emergent structures arise from three primitives:

- **Resonance (R)** — amplitude, stability, and mode structure  
- **Cadence (C)** — frequency and phase regularity  
- **Bounded Drift (ΔS)** — a universal modulation term derived from Loop Quantum Gravity (LQG), with  
  \[
  \Delta S = \tanh(\sigma), \quad |\Delta S| < 1
  \]

BRT is designed to be **empirically grounded**, **mathematically minimal**, and **testable** across more than 40 orders of magnitude.  
This repository contains:

- The full BRT manuscript (LaTeX)
- Equations and derivations
- Real‑world datasets and references
- Code for visualisations and interactive tools
- Documentation for building the BRT science app

---

## **🔍 Key Concepts**

### **Resonance (R)**
Represents the amplitude and stability of a mode.  
In LQG terms, it corresponds to collective area/volume eigenvalues of spin‑network excitations.

### **Cadence (C)**
Represents phase regularity.  
Microscopically, it maps to holonomy phase coherence across spin‑network loops.

### **Bounded Drift (ΔS)**
A universal modulation term derived from LQG holonomy corrections:
\[
1 - \frac{\rho}{\rho_c} = \sech^2 \sigma \quad\Rightarrow\quad \Delta S = \tanh \sigma
\]

This bound eliminates singularities and ensures finite behaviour in strong‑field regimes.

### **Coherence Threshold (Cₑ ≥ 0.8)**
A universal emergence threshold derived from the coherence‑sector Lagrangian.  
When integrated coherence exceeds **0.8**, stable structures form — from Planck cores to atoms to galaxies to biological systems.

---

## **📊 Empirical Domains Covered**

BRT is tested against real public datasets, including:

- **Cosmology:** Planck, JWST (CEERS/JADES), reionization data  
- **Galactic Dynamics:** SPARC rotation curves, RAR  
- **Cluster Mergers:** Bullet Cluster, El Gordo, MACS J0416, Abell 2744  
- **Neutron Stars:** NICER mass–radius constraints  
- **Black Holes:** LIGO ringdown residuals, horizon regularisation  
- **QGP:** ALICE/CMS elliptic flow and η/s  
- **Baryogenesis:** CP‑violation amplification  
- **Biological Emergence:** DNA fidelity thresholds, LUCA stability  

All numerical values in this project must be **verifiable** and **sourced**.

---

## **📁 Repository Structure**

```
BRT/
│
├── paper/
│   ├── brt_full.tex          # Full LaTeX manuscript
│   ├── figures/              # TikZ and PNG figures
│   └── references.bib        # BibTeX references
│
├── data/
│   ├── sparc/                # SPARC rotation curves
│   ├── planck/               # Planck cosmology data
│   ├── jwst/                 # High‑z galaxy catalogs
│   ├── nicer/                # Neutron star constraints
│   └── qgp/                  # ALICE/CMS flow data
│
├── app/
│   ├── src/                  # Frontend code (React/Next.js recommended)
│   ├── api/                  # Data fetchers for real APIs
│   └── charts/               # D3/Chart.js visualisations
│
└── README.md                 # You are here
```

---

## **🧪 Scientific Integrity**

This project follows strict rules:

### **✔ Real‑world data only**
No fabricated values.  
If data is missing, the app must explicitly say so.

### **✔ Transparent provenance**
Every dataset must include:
- Source name  
- URL  
- Citation  
- Date accessed  

### **✔ Reproducible calculations**
All derived quantities must show:
- The equation used  
- The input data source  
- Any assumptions  

### **✔ Clear distinction between data and theory**
Charts must label:
- **Observed data**  
- **BRT model curves**  
- **Derived quantities**  

---

## **📱 BRT Science App (Rebuild)**

The original AI Studio prototype broke — this repo includes the rebuild plan.

### **Core Features**
- ΔS(z) cosmological drift visualisation  
- Time compression \(T^c = 1/(1 - \Delta S)\)  
- Galaxy rotation curves (SPARC)  
- Radial acceleration relation  
- Black hole near‑horizon profiles  
- Neutron star mass–radius bands  
- QGP flow (v₂, η/s)  
- Emergence threshold visualisation (Cₑ ≈ 0.8)

### **Data Sources**
- SPARC: [https://astroweb.cwru.edu/SPARC/](https://astroweb.cwru.edu/SPARC/)  
- Planck 2018: `https://pla.esac.esa.int` [(pla.esac.esa.int in Bing)](https://www.bing.com/search?q="https%3A%2F%2Fpla.esac.esa.int%2F")  
- JWST CEERS/JADES: public catalogs  
- NICER: M–R posteriors  
- ALICE/CMS: QGP flow data  
- LIGO/Virgo: ringdown residuals  

### **Tech Stack (Recommended)**
- **Next.js + TypeScript**  
- **D3.js** for scientific plots  
- **FastAPI** backend for data fetching  
- **Vercel** or **Netlify** for deployment  

---

## **🚀 Getting Started**

### **1. Clone the repo**
```bash
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
```

### **2. Install dependencies**
(Example for a Next.js frontend)
```bash
cd app
npm install
```

### **3. Run the development server**
```bash
npm run dev
```

### **4. Build the LaTeX paper**
```bash
cd paper
pdflatex brt_full.tex
```

---

## **🤝 Contributing**

Contributions are welcome — especially:

- Verified datasets  
- Improved visualisations  
- API integrations  
- Error‑checked equations  
- UI/UX improvements  
- Scientific critiques  

Please open an issue before submitting a PR.

---

## **📜 License**

MIT License — see `LICENSE` for details.

---

## **📧 Contact**

For questions, collaborations, or data contributions:

**Stu Art**  
ORCID: 0009‑0004‑8489‑0449  
GitHub: [https://github.com/WPOpenClaw](https://github.com/WPOpenClaw)  

---

TO-DO generate:

- A **CONTRIBUTING.md**  
- A **DATA_SOURCES.md** with citations  
- A **ROADMAP.md** for the app  
- A **landing page** for the GitHub repo  
