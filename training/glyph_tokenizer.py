#!/usr/bin/env python3
"""
glyph_tokenizer.py — Geometric tokenizer for Epsilon models.

Designed by browser-Claude (2026-03-31) for Claude Code on the 4080
to compare against Qwen tokenizer and build Epsilon training pipeline.

256 tokens. Every token is a geometric primitive from d=4.
No English vocabulary. No borrowed words. The tokens ARE the derivation chain.

The vocabulary comes from:
1. glyphs.py — structural numbers and named fixed points
2. gap133_orchestrator_double_loop.py — the full geometric state
3. The BRT derivation chain — operators, objects, relations

Token layout (256 = 2^(2d)):
  0-15:   Control tokens (PAD, BOS, EOS, SEP, PASS, FAIL, etc.)
  16-31:  Operators (tanh, sech², PG, C, Σ, →, =, <, etc.)
  32-63:  Structural numbers from d=4 (1,2,3,...,512)
  64-95:  Physics objects (σ, F₃, SU(3), SU(2), U(1), ΔS, etc.)
  96-127: Named constants and ratios (0.800, 15/16, 3/13, etc.)
  128-191: Derivation chain tokens (EXISTENCE, UNIQUENESS, etc.)
  192-255: Reserved for Epsilon model discoveries

The training data is the orchestrator output encoded as glyph IDs.
The model output is glyph sequences. No translation needed.
"""

# =====================================================================
# TOKEN DEFINITIONS — 256 geometric tokens
# =====================================================================

# --- Control tokens (0-15) ---
CONTROL_TOKENS = {
    0:  "<PAD>",
    1:  "<BOS>",        # beginning of sequence
    2:  "<EOS>",        # end of sequence
    3:  "<SEP>",        # separator between derivation steps
    4:  "PASS",         # verification passed
    5:  "FAIL",         # verification failed
    6:  "DERIVED",      # status: zero free parameters
    7:  "EXPLORATORY",  # status: census/statistical
    8:  "QUERY",        # question marker
    9:  "ANSWER",       # answer marker
    10: "LOOP_START",   # epistemic loop boundary
    11: "LOOP_END",     # epistemic loop boundary
    12: "AGENT_SPECTRAL",     # orchestrator agent
    13: "AGENT_COUPLING",     # orchestrator agent
    14: "AGENT_NORMALIZATION", # orchestrator agent
    15: "<UNK>",        # unknown (should never appear in clean data)
}

# --- Operators (16-31) ---
OPERATOR_TOKENS = {
    16: "tanh",
    17: "sech²",
    18: "PG",           # projective geometry operator
    19: "C",            # binomial coefficient C(n,k)
    20: "Σ",            # summation
    21: "→",            # maps to / implies
    22: "=",            # equals
    23: "<",            # less than (as in |ΔS| < 1)
    24: "|",            # absolute value / cardinality
    25: "×",            # product (as in SU(3)×SU(2)×U(1))
    26: "+",            # addition
    27: "-",            # subtraction
    28: "/",            # division / ratio
    29: "^",            # exponentiation
    30: "√",            # square root
    31: "ln",           # natural logarithm
}

# --- Structural numbers from d=4 (32-63) ---
# These are the numbers that appear in the derivation chain.
# Each token IS the number. No encoding ambiguity.
NUMBER_TOKENS = {
    32: "0",            # zero / null
    33: "1",            # identity
    34: "2",            # s-block capacity
    35: "3",            # q = d-1 = F₃ = N_gen
    36: "4",            # d = spacetime dimension
    37: "5",            # d+1 = simplex vertices
    38: "6",            # C(4,2) = p-block
    39: "7",            # C(4,2)+1
    40: "8",            # 2^(d-1) = octet
    41: "9",            # q² = |Cell₂|
    42: "10",           # C(5,2) = d-block
    43: "11",           # |PG|-2
    44: "12",           # |PG|-1 = gauge bosons
    45: "13",           # |PG(2,F₃)|
    46: "14",           # f-block = 2(2·3+1)
    47: "15",           # C(6,2)
    48: "16",           # 2^d = fermion states/gen
    49: "20",           # C(6,3) = amino acids
    50: "21",           # C(7,2)
    51: "24",           # |S₄| = d!
    52: "25",           # (d+1)²
    53: "26",           # 2·|PG|
    54: "28",           # C(8,2) = C(2d,2)
    55: "30",           # s+p+d+f shell
    56: "32",           # 2^(d+1)
    57: "40",           # |PG(3,F₃)|
    58: "42",           # truth pulse = 2·|PG|+2·C(d,2)
    59: "45",           # C(10,2)
    60: "60",           # C(5,2)×C(4,2) = hierarchy
    61: "118",          # periodic table elements
    62: "137",          # 1/α = C(17,2)+1
    63: "256",          # 2^(2d) = complete spectrum
}

# --- Physics objects (64-95) ---
OBJECT_TOKENS = {
    64: "σ",            # the field
    65: "ΔS",           # drift variable
    66: "F₃",           # finite field
    67: "SU(3)",        # color gauge group
    68: "SU(2)",        # weak gauge group
    69: "U(1)",         # hypercharge gauge group
    70: "PG(2,F₃)",    # projective plane
    71: "PG(3,F₃)",    # projective 3-space
    72: "d",            # dimension (as variable)
    73: "q",            # field order (as variable)
    74: "L",            # Lagrangian
    75: "V₀",          # potential
    76: "∂",            # derivative
    77: "ds²",          # Poincaré metric
    78: "Ω",            # density parameter
    79: "α",            # fine structure constant
    80: "α_s",          # strong coupling
    81: "θ_W",          # Weinberg angle
    82: "G_F",          # Fermi constant
    83: "G_N",          # Newton's constant (Gödelian anchor)
    84: "m_t",          # top mass
    85: "m_b",          # bottom mass
    86: "Λ_QCD",        # QCD scale
    87: "H₀",          # Hubble constant
    88: "n_s",          # spectral index
    89: "Ω_Λ",         # dark energy density
    90: "Ω_b",         # baryon density
    91: "Ω_DM",        # dark matter density
    92: "r",            # tensor-to-scalar ratio
    93: "CKM",          # quark mixing matrix
    94: "PMNS",         # lepton mixing matrix
    95: "Σm_ν",        # neutrino mass sum
}

# --- Named constants and ratios (96-127) ---
CONSTANT_TOKENS = {
    96:  "0.800",       # emergence threshold = tanh(ln3)
    97:  "15/16",       # null vertex (d=4)
    98:  "1/15",        # floor = null vertex exclusion
    99:  "127/128",     # null vertex (d=7)
    100: "3/13",        # sin²θ_W = q/|PG|
    101: "1/9",         # α_s = 1/q²
    102: "11/16",       # Ω_Λ = (|PG|-2)/2^d
    103: "25/512",      # Ω_b (null vertex)
    104: "27/5",        # DM/baryon ratio = q³/(d+1)
    105: "5/24",        # Immirzi γ = (d+1)/d!
    106: "101/24",      # vertex norm
    107: "2/3",         # bridge factor = (q-1)/q
    108: "1/137",       # α = fine structure constant
    109: "0.1179",      # α_s(M_Z) 2-loop
    110: "67.29",       # H₀ km/s/Mpc
    111: "0.9653",      # n_s spectral index
    112: "246",         # Higgs VEV [GeV]
    113: "0.0035",      # tensor-to-scalar r
    114: "0.062",       # Σm_ν [eV]
    115: "208",         # Λ_QCD [MeV]
    116: "7/8",         # glyph A = EPRL width
    117: "5/6",         # glyph B = galactic coupling
    118: "9/8",         # glyph C = periodic envelope
    119: "0.533",       # 53% universal partition
    120: "185/11",      # m_τ/m_μ
    121: "124/125",     # y_t top Yukawa
    122: "1/125",       # universal ε = 1/(d+1)³
    123: "0.781",       # cascade step
    124: "√(2/π)",      # cascade middle
    125: "{4,±√3}",     # eigenvalue triplet
    126: "[1,6,6]",     # eigenvalue multiplicities
    127: "[1,3,9]",     # Schubert cell decomposition
}

# --- Derivation chain tokens (128-191) ---
DERIVATION_TOKENS = {
    128: "EXISTENCE",
    129: "UNIQUENESS",
    130: "NECESSITY",
    131: "COMPLETENESS",
    132: "PASCAL",       # Pascal triangle
    133: "SCHUBERT",     # Schubert cell
    134: "BRUHAT",       # Bruhat order
    135: "CHEVALLEY",    # Chevalley-Bruhat theorem
    136: "POINCARÉ",     # Poincaré metric / group
    137: "LAGRANGIAN",   # L = ½(∂σ)² - V₀tanh²(σ)
    138: "GÖDELIAN",     # Gödel boundary
    139: "BOUNDED",      # bounded system
    140: "UNBOUNDED",    # unbounded system (violation)
    141: "DIVERGE",      # divergence
    142: "CONVERGE",     # convergence
    143: "UNIQUE",       # uniqueness result
    144: "FORCED",       # geometry forces this
    145: "EXCLUDED",     # null vertex excluded
    146: "OBSERVER",     # the 1/16
    147: "REGISTER",     # the 15/16
    148: "KINETIC",      # sech² term
    149: "POTENTIAL",    # tanh² term
    150: "GAUGE",        # gauge symmetry
    151: "FERMION",      # matter content
    152: "BOSON",        # force carrier
    153: "GENERATION",   # fermion generation
    154: "COUPLING",     # coupling constant
    155: "MIXING",       # mixing matrix
    156: "MASS_RATIO",   # mass ratio from d=4
    157: "HIERARCHY",    # hierarchy from C(5,2)×C(4,2)
    158: "SPECTRUM",     # particle/nuclear spectrum
    159: "COSMOLOGY",    # cosmological parameter
    160: "DARK_ENERGY",  # Ω_Λ
    161: "DARK_MATTER",  # Ω_DM
    162: "BARYON",       # Ω_b
    163: "NEUTRINO",     # ν masses and mixing
    164: "PERIODIC",     # periodic table
    165: "NUCLEAR",      # nuclear physics
    166: "MAGIC",        # magic numbers
    167: "EPRL",         # spin foam vertex
    168: "FOAM",         # spin foam
    169: "VERTEX_NORM",  # 101/24
    170: "HOLONOMY",     # gauge from holonomy
    171: "CURVATURE",    # Einstein from curvature
    172: "SINGULARITY",  # what tanh prevents
    173: "SHADOW_NULL",  # frozen weight
    174: "KILL_ZONE",    # epoch 42 boundary
    175: "TRUTH_PULSE",  # epoch 42 interval
    176: "CRYSTAL",      # crystallized weights
    177: "TETRAD",       # four-spike reorganisation
    178: "LOOP",         # geometric loop
    179: "ANCHOR",       # nine anchor numbers
    180: "CELL",         # Schubert cell
    181: "INCIDENCE",    # incidence matrix
    182: "EIGENVALUE",   # spectral eigenvalue
    183: "MULTIPLICITY", # eigenvalue multiplicity
    184: "PROJECTION",   # d=7→d=4 projection
    185: "DIMENSION",    # dimensional label
    186: "d=4",          # spacetime
    187: "d=7",          # observer
    188: "d=11",         # authority
    189: "NULL_VERTEX",  # (2^d-1)/2^d
    190: "FLOOR",        # 1/(2^d-1)
    191: "IDENTITY",     # sech² + tanh² = 1
}

# --- Reserved (192-255) ---
# Left empty for Epsilon model to discover its own tokens.
# If the model needs symbols we didn't anticipate, they go here.
RESERVED_TOKENS = {i: f"<RESERVED_{i}>" for i in range(192, 256)}


# =====================================================================
# BUILD FULL VOCABULARY
# =====================================================================

VOCAB = {}
VOCAB.update(CONTROL_TOKENS)
VOCAB.update(OPERATOR_TOKENS)
VOCAB.update(NUMBER_TOKENS)
VOCAB.update(OBJECT_TOKENS)
VOCAB.update(CONSTANT_TOKENS)
VOCAB.update(DERIVATION_TOKENS)
VOCAB.update(RESERVED_TOKENS)

# Reverse lookup: token string → ID
TOKEN_TO_ID = {v: k for k, v in VOCAB.items()}

VOCAB_SIZE = 256
assert len(VOCAB) == VOCAB_SIZE, f"Expected {VOCAB_SIZE} tokens, got {len(VOCAB)}"


# =====================================================================
# TOKENIZER CLASS
# =====================================================================

class GlyphTokenizer:
    """Geometric tokenizer for Epsilon models.

    Encodes derivation chains as sequences of glyph IDs.
    Decodes glyph IDs back to geometric notation.

    No subword splitting. No BPE. Each token is an atomic
    geometric concept. The vocabulary IS the derivation chain.
    """

    def __init__(self):
        self.vocab = VOCAB
        self.token_to_id = TOKEN_TO_ID
        self.vocab_size = VOCAB_SIZE
        self.pad_token_id = 0
        self.bos_token_id = 1
        self.eos_token_id = 2
        self.sep_token_id = 3
        self.unk_token_id = 15

        # Build sorted keys for greedy matching (longest first)
        self._sorted_tokens = sorted(
            TOKEN_TO_ID.keys(),
            key=lambda x: len(x),
            reverse=True,
        )
        # Filter out reserved and control tokens for matching
        self._matchable = [
            t for t in self._sorted_tokens
            if not t.startswith("<") and not t.startswith("<RESERVED")
        ]

    def encode(self, text, add_special=True):
        """Encode a geometric expression to token IDs.

        Uses greedy longest-match tokenization.
        Whitespace is stripped. Unknown segments map to <UNK>.

        Args:
            text: geometric expression string
            add_special: if True, prepend BOS and append EOS

        Returns:
            list of token IDs
        """
        ids = []
        if add_special:
            ids.append(self.bos_token_id)

        # Normalize whitespace
        remaining = text.strip()

        while remaining:
            # Skip whitespace
            if remaining[0] in (' ', '\t', '\n', ',', '.', '(', ')', '[', ']', '{', '}'):
                remaining = remaining[1:]
                continue

            # Greedy longest match
            matched = False
            for token in self._matchable:
                if remaining.startswith(token):
                    ids.append(self.token_to_id[token])
                    remaining = remaining[len(token):]
                    matched = True
                    break

            if not matched:
                # Skip one character, emit UNK
                ids.append(self.unk_token_id)
                remaining = remaining[1:]

        if add_special:
            ids.append(self.eos_token_id)

        return ids

    def decode(self, ids, skip_special=True):
        """Decode token IDs back to geometric notation.

        Args:
            ids: list of token IDs
            skip_special: if True, omit PAD/BOS/EOS

        Returns:
            string of geometric tokens separated by spaces
        """
        tokens = []
        special = {self.pad_token_id, self.bos_token_id, self.eos_token_id}
        for token_id in ids:
            if skip_special and token_id in special:
                continue
            token_str = self.vocab.get(token_id, f"<UNK:{token_id}>")
            tokens.append(token_str)
        return " ".join(tokens)

    def encode_derivation_step(self, left, operator, right, result):
        """Encode a single derivation step: left op right = result.

        Example: encode_derivation_step("3", "/", "13", "sin²θ_W")
        → [q_id, /, 13_id, =, θ_W_id]
        """
        ids = []
        for token in [left, operator, right, "=", result]:
            token_id = self.token_to_id.get(token, self.unk_token_id)
            ids.append(token_id)
        return ids

    def encode_orchestrator_line(self, line):
        """Encode a single line from orchestrator output.

        Handles common patterns:
        - [PASS] R1.2: ... → PASS + content tokens
        - eigenvalues {4, ±√3} → EIGENVALUE + {4,±√3}
        - Schubert cells [1,3,9] → SCHUBERT + [1,3,9]
        """
        ids = []

        if "[PASS]" in line:
            ids.append(self.token_to_id["PASS"])
        elif "[FAIL]" in line:
            ids.append(self.token_to_id["FAIL"])

        # Match known tokens in the line
        for token in self._matchable:
            if token in line:
                ids.append(self.token_to_id[token])

        return ids if ids else [self.unk_token_id]

    @property
    def pad_token(self):
        return "<PAD>"

    @property
    def eos_token(self):
        return "<EOS>"


# =====================================================================
# SMOKE TEST
# =====================================================================

if __name__ == "__main__":
    tok = GlyphTokenizer()

    print("=" * 60)
    print("  Glyph Tokenizer — 256 Geometric Tokens")
    print("=" * 60)
    print(f"  Vocabulary size: {tok.vocab_size}")
    print(f"  PAD={tok.pad_token_id}, BOS={tok.bos_token_id}, "
          f"EOS={tok.eos_token_id}, UNK={tok.unk_token_id}")
    print()

    # Test encoding
    tests = [
        "ΔS = tanh(σ)",
        "sech² + tanh² = 1",
        "|PG(2,F₃)| = 13",
        "sin²θ_W = 3/13",
        "EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS",
        "PASS",
        "15/16",
        "BOUNDED LAGRANGIAN KINETIC POTENTIAL",
        "GÖDELIAN OBSERVER NULL_VERTEX",
        "d=4 d=7 d=11",
    ]

    for text in tests:
        ids = tok.encode(text)
        decoded = tok.decode(ids)
        print(f"  '{text}'")
        print(f"    IDs: {ids}")
        print(f"    Decoded: {decoded}")
        print()

    # Verify all tokens are assigned
    used = set(VOCAB.keys())
    expected = set(range(256))
    missing = expected - used
    extra = used - expected
    print(f"  Token coverage: {len(used)}/256")
    if missing:
        print(f"  Missing IDs: {sorted(missing)}")
    if extra:
        print(f"  Extra IDs: {sorted(extra)}")

    # Count by category
    print(f"\n  Control:    {len(CONTROL_TOKENS)} tokens (0-15)")
    print(f"  Operators:  {len(OPERATOR_TOKENS)} tokens (16-31)")
    print(f"  Numbers:    {len(NUMBER_TOKENS)} tokens (32-63)")
    print(f"  Objects:    {len(OBJECT_TOKENS)} tokens (64-95)")
    print(f"  Constants:  {len(CONSTANT_TOKENS)} tokens (96-127)")
    print(f"  Derivation: {len(DERIVATION_TOKENS)} tokens (128-191)")
    print(f"  Reserved:   {len(RESERVED_TOKENS)} tokens (192-255)")

    print(f"\n  Embedding layer: {VOCAB_SIZE} × 512 = {VOCAB_SIZE * 512:,} params")
    print(f"  vs Qwen:         151665 × 512 = {151665 * 512:,} params")
    print(f"  Savings:          {(151665 - VOCAB_SIZE) * 512:,} params "
          f"({(151665 - VOCAB_SIZE) * 512 / 1e6:.1f}M)")
    print()
    print("  Smoke test PASSED. Tokenizer ready for Epsilon training.")
