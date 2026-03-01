// Central registry of all data sources used in the BRT app.
// Every dataset and chart links back to one or more of these sources.

export interface DataSource {
  id: string;
  name: string;
  shortName: string;
  citation: string;
  url: string;
  description: string;
  dataType: 'observational' | 'theoretical' | 'derived' | 'reference';
  apiEndpoint?: string;
  hasLiveAPI: boolean;
}

export const dataSources: Record<string, DataSource> = {
  sparc: {
    id: 'sparc',
    name: 'Spitzer Photometry & Accurate Rotation Curves',
    shortName: 'SPARC',
    citation: 'Lelli, F., McGaugh, S. S., & Schombert, J. M. (2016). AJ, 152, 157.',
    url: 'http://astroweb.cwru.edu/SPARC/',
    description: 'Rotation curves and photometry for 175 disk galaxies. Used for galaxy rotation curves and the Radial Acceleration Relation.',
    dataType: 'observational',
    apiEndpoint: '/api/sparc/galaxy',
    hasLiveAPI: true,
  },

  planck2018: {
    id: 'planck2018',
    name: 'Planck 2018 Cosmological Parameters',
    shortName: 'Planck 2018',
    citation: 'Planck Collaboration. (2020). A&A, 641, A6.',
    url: 'https://www.aanda.org/articles/aa/full_html/2020/09/aa33910-18/aa33910-18.html',
    description: 'CMB-derived cosmological parameters (H\u2080, \u03a9_m, \u03a9_\u039b). Used as baseline cosmology for BRT comparisons.',
    dataType: 'observational',
    apiEndpoint: '/api/planck/params',
    hasLiveAPI: true,
  },

  nicer: {
    id: 'nicer',
    name: 'NICER Neutron Star Mass\u2013Radius Measurements',
    shortName: 'NICER',
    citation: 'Riley, T. E. et al. (2019). ApJL, 887, L21; Miller, M. C. et al. (2019). ApJL, 887, L24.',
    url: 'https://heasarc.gsfc.nasa.gov/docs/nicer/',
    description: 'X-ray timing measurements of millisecond pulsars, providing mass and radius constraints for neutron stars.',
    dataType: 'observational',
    apiEndpoint: '/api/nicer/pulsars',
    hasLiveAPI: true,
  },

  jwst_jades: {
    id: 'jwst_jades',
    name: 'JWST Advanced Deep Extragalactic Survey (JADES)',
    shortName: 'JADES/JWST',
    citation: 'Eisenstein, D. J. et al. (2023). arXiv:2306.02465; CEERS/JADES Collaborations (2023\u20132026).',
    url: 'https://archive.stsci.edu/hlsp/jades',
    description: 'Deep NIRCam + NIRSpec survey providing photometric and spectroscopic redshifts for high-z galaxies (z > 8).',
    dataType: 'observational',
    apiEndpoint: '/api/jwst/jades',
    hasLiveAPI: true,
  },

  nist_asd: {
    id: 'nist_asd',
    name: 'NIST Atomic Spectra Database',
    shortName: 'NIST ASD',
    citation: 'Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team (2024). NIST Atomic Spectra Database (ver. 5.12).',
    url: 'https://physics.nist.gov/asd',
    description: 'Critically evaluated atomic energy levels, wavelengths, and transition probabilities. Used for BRT quantum verification.',
    dataType: 'observational',
    apiEndpoint: '/api/nist/levels',
    hasLiveAPI: true,
  },

  alice_v2: {
    id: 'alice_v2',
    name: 'ALICE Elliptic Flow Measurements',
    shortName: 'ALICE',
    citation: 'ALICE Collaboration. (2010). PRL, 105, 252302. Data via HEPData ins877822.',
    url: 'https://www.hepdata.net/record/ins877822',
    description: 'Elliptic flow v\u2082 and shear viscosity \u03b7/s measurements in Pb\u2013Pb collisions at \u221as_NN = 2.76 TeV.',
    dataType: 'observational',
    apiEndpoint: '/api/hepdata/877822',
    hasLiveAPI: true,
  },

  bullet_cluster: {
    id: 'bullet_cluster',
    name: 'Bullet Cluster Weak Lensing',
    shortName: 'Bullet Cluster',
    citation: 'Clowe, D. et al. (2006). ApJL, 648, L109.',
    url: 'https://ui.adsabs.harvard.edu/abs/2006ApJ...648L.109C',
    description: 'Weak gravitational lensing map of 1E 0657\u201356 showing mass\u2013gas offset after cluster collision.',
    dataType: 'observational',
    hasLiveAPI: false,
  },

  lqg: {
    id: 'lqg',
    name: 'Loop Quantum Gravity Holonomy Corrections',
    shortName: 'LQG',
    citation: 'Ashtekar, A., Pawlowski, T., & Singh, P. (2006). PRD, 73, 124038.',
    url: 'https://ui.adsabs.harvard.edu/abs/2006PhRvD..73l4038A',
    description: 'LQG effective Friedmann equation and holonomy corrections. Provides the theoretical basis for bounded drift \u0394S = tanh(\u03c3).',
    dataType: 'theoretical',
    hasLiveAPI: false,
  },

  brt_paper: {
    id: 'brt_paper',
    name: 'Bounded Resonance Theory Paper',
    shortName: 'BRT Paper',
    citation: 'Art, Stu (2026). Bounded Resonance Theory: A Minimal Wave-Based Framework.',
    url: '',
    description: 'The BRT paper defining the three primitives (R, C, \u0394S) and deriving predictions across all domains.',
    dataType: 'theoretical',
    hasLiveAPI: false,
  },

  pantheon_shoes: {
    id: 'pantheon_shoes',
    name: 'Pantheon+SH0ES Type Ia Supernovae',
    shortName: 'Pantheon+',
    citation: 'Brout, D. et al. (2022). ApJ, 938, 110; Scolnic, D. et al. (2022). ApJ, 938, 113.',
    url: 'https://github.com/PantheonPlusSH0ES/DataRelease',
    description: '1701 SNe Ia with full statistical + systematic covariance. 1580 non-calibrator SNe used for BRT MCMC analysis.',
    dataType: 'observational',
    hasLiveAPI: false,
  },

  desi_dr2: {
    id: 'desi_dr2',
    name: 'DESI DR2 Baryon Acoustic Oscillations',
    shortName: 'DESI DR2',
    citation: 'DESI Collaboration (2024). DESI DR2 BAO measurements.',
    url: 'https://data.desi.lbl.gov/',
    description: '7 BAO measurements from DESI Data Release 2 covering z = 0.3\u20132.3.',
    dataType: 'observational',
    hasLiveAPI: false,
  },

  cosmic_chronometers: {
    id: 'cosmic_chronometers',
    name: 'Cosmic Chronometer H(z) Compilation',
    shortName: 'CC H(z)',
    citation: 'Moresco, M. et al. (2016). JCAP, 05, 014.',
    url: 'https://ui.adsabs.harvard.edu/abs/2016JCAP...05..014M',
    description: '30 differential age H(z) measurements from massive early-type galaxies.',
    dataType: 'observational',
    hasLiveAPI: false,
  },

  hotqcd_2014: {
    id: 'hotqcd_2014',
    name: 'HotQCD Lattice QCD Thermodynamics',
    shortName: 'HotQCD',
    citation: 'Bazavov, A. et al. (2014). PRD, 90, 094503.',
    url: 'https://ui.adsabs.harvard.edu/abs/2014PhRvD..90i4503B',
    description: 'Continuum-extrapolated lattice QCD thermodynamics for N_f = 2+1 quarks. Temperature range 130\u2013400 MeV.',
    dataType: 'observational',
    hasLiveAPI: false,
  },

  planck_bbn: {
    id: 'planck_bbn',
    name: 'Planck BBN Baryon Asymmetry',
    shortName: 'Planck BBN',
    citation: 'Planck Collaboration. (2020). A&A, 641, A6. \u03b7 = (6.104 \u00b1 0.058) \u00d7 10\u207b\u00b9\u2070.',
    url: 'https://www.aanda.org/articles/aa/full_html/2020/09/aa33910-18/aa33910-18.html',
    description: 'Baryon-to-photon ratio \u03b7 from CMB + BBN concordance. Used to validate BRT baryogenesis predictions.',
    dataType: 'observational',
    hasLiveAPI: false,
  },
};

export function getSource(id: string): DataSource | undefined {
  return dataSources[id];
}

export function getSourcesByType(type: DataSource['dataType']): DataSource[] {
  return Object.values(dataSources).filter((s) => s.dataType === type);
}
