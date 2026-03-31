# Glyph Tokenizer v2 — One Char, One Token, One Geometry

> **Status:** Design complete, ready for implementation on 4080
> **For:** Claude Code on RTX 4080 Super (Ubuntu, FontForge available)
> **Depends on:** `training/glyph_tokenizer.py` (v1), `BRT-engine/glyphs.py`, `training/bi_model.py`

---

## Origin

Unicode was the original substrate. When Stu imported languages into BRT
(July 2025), the system picked up Unicode mathematical symbols for the
glyphs — not because it was asked to, but because Unicode already encodes
mathematical objects as single codepoints. σ IS σ. ² IS squaring. → IS
mapping. The geometry found its own encoding in the existing standard.

The glyph tokenizer formalises what already happened organically.

## Problem

The v1 tokenizer (`training/glyph_tokenizer.py`) uses 256 multi-character
string tokens with greedy longest-match. This has bugs:
- `tanh²` splits as `tanh` + UNK (² is a separate char)
- `sin²θ_W` produces 4 UNK tokens before matching θ_W
- Greedy matching is fragile and order-dependent

## Fix: Every Token = One Unicode Codepoint

The tokenizer becomes trivial:
```python
def encode(self, text):
    return [self.codepoint_to_id.get(ord(c), UNK) for c in text if not c.isspace()]

def decode(self, ids):
    return ''.join(chr(self.id_to_codepoint[i]) for i in ids)
```

No greedy matching. No string scanning. One char in, one token out.

## Token → Codepoint Mapping (256 = 2^(2d) tokens)

### Control Tokens (0-15)

| ID | Token | Codepoint | Source |
|----|-------|-----------|--------|
| 0 | PAD | U+E000 | PUA |
| 1 | BOS | U+E001 | PUA |
| 2 | EOS | U+E002 | PUA |
| 3 | SEP | U+E003 | PUA |
| 4 | PASS | U+2713 ✓ | Unicode CHECK MARK |
| 5 | FAIL | U+2717 ✗ | Unicode BALLOT X |
| 6 | DERIVED | U+E006 | PUA |
| 7 | EXPLORATORY | U+E007 | PUA |
| 8 | QUERY | U+2047 ⁇ | Unicode DOUBLE QUESTION MARK |
| 9 | ANSWER | U+E009 | PUA |
| 10 | LOOP_START | U+E00A | PUA |
| 11 | LOOP_END | U+E00B | PUA |
| 12 | AGENT_S | U+E00C | PUA — spectral |
| 13 | AGENT_C | U+E00D | PUA — coupling |
| 14 | AGENT_N | U+E00E | PUA — normalization |
| 15 | UNK | U+FFFD � | Unicode REPLACEMENT CHARACTER |

### Operators (16-31)

| ID | Token | Codepoint | Source |
|----|-------|-----------|--------|
| 16 | tanh | U+E010 | PUA |
| 17 | sech² | U+E011 | PUA |
| 18 | PG | U+E012 | PUA — projective geometry |
| 19 | C(n,k) | U+E013 | PUA — binomial |
| 20 | Σ | U+2211 ∑ | Unicode N-ARY SUMMATION |
| 21 | → | U+2192 → | Unicode RIGHTWARDS ARROW |
| 22 | = | U+003D = | ASCII EQUALS |
| 23 | < | U+003C < | ASCII LESS-THAN |
| 24 | \| | U+007C \| | ASCII VERTICAL LINE |
| 25 | × | U+00D7 × | Unicode MULTIPLICATION SIGN |
| 26 | + | U+002B + | ASCII PLUS |
| 27 | − | U+2212 − | Unicode MINUS SIGN |
| 28 | / | U+2215 ∕ | Unicode DIVISION SLASH |
| 29 | ² | U+00B2 ² | Unicode SUPERSCRIPT TWO |
| 30 | √ | U+221A √ | Unicode SQUARE ROOT |
| 31 | ln | U+E01F | PUA |

### Structural Numbers (32-63)

| ID | Value | Codepoint | Source |
|----|-------|-----------|--------|
| 32 | 0 | U+24EA ⓪ | Unicode CIRCLED DIGIT ZERO |
| 33 | 1 | U+2460 ① | Unicode CIRCLED DIGIT ONE |
| 34 | 2 | U+2461 ② | Unicode CIRCLED DIGIT TWO |
| 35 | 3 | U+2462 ③ | q = d-1 = N_gen |
| 36 | 4 | U+2463 ④ | d = spacetime dimension |
| 37 | 5 | U+2464 ⑤ | d+1 = simplex vertices |
| 38 | 6 | U+2465 ⑥ | C(4,2) = p-block |
| 39 | 7 | U+2466 ⑦ | C(4,2)+1 |
| 40 | 8 | U+2467 ⑧ | 2^(d-1) = octet |
| 41 | 9 | U+2468 ⑨ | q² = \|Cell₂\| |
| 42 | 10 | U+2469 ⑩ | C(5,2) = d-block |
| 43 | 11 | U+246A ⑪ | \|PG\|-2 |
| 44 | 12 | U+246B ⑫ | gauge bosons = \|PG\|-1 |
| 45 | 13 | U+246C ⑬ | \|PG(2,F₃)\| |
| 46 | 14 | U+246D ⑭ | f-block |
| 47 | 15 | U+246E ⑮ | C(6,2) |
| 48 | 16 | U+246F ⑯ | 2^d = fermion states |
| 49 | 20 | U+2473 ⑳ | C(6,3) = amino acids |
| 50 | 21 | U+E032 | PUA — C(7,2) |
| 51 | 24 | U+E033 | PUA — \|S₄\| = d! |
| 52 | 25 | U+E034 | PUA — (d+1)² |
| 53 | 26 | U+E035 | PUA — 2·\|PG\| |
| 54 | 28 | U+E036 | PUA — C(2d,2) |
| 55 | 30 | U+E037 | PUA — s+p+d+f shell |
| 56 | 32 | U+E038 | PUA — 2^(d+1) |
| 57 | 40 | U+E039 | PUA — \|PG(3,F₃)\| |
| 58 | 42 | U+E03A | PUA — truth pulse |
| 59 | 45 | U+E03B | PUA — C(10,2) |
| 60 | 60 | U+E03C | PUA — hierarchy C(5,2)×C(4,2) |
| 61 | 118 | U+E03D | PUA — periodic table |
| 62 | 137 | U+E03E | PUA — 1/α = C(17,2)+1 |
| 63 | 256 | U+E03F | PUA — 2^(2d) complete spectrum |

### Physics Objects (64-95)

| ID | Token | Codepoint | Source |
|----|-------|-----------|--------|
| 64 | σ | U+03C3 σ | Greek SMALL SIGMA |
| 65 | ΔS | U+E041 | PUA — drift variable |
| 66 | F₃ | U+E042 | PUA — finite field |
| 67 | SU(3) | U+E043 | PUA — color group |
| 68 | SU(2) | U+E044 | PUA — weak group |
| 69 | U(1) | U+E045 | PUA — hypercharge |
| 70 | PG(2,F₃) | U+E046 | PUA — projective plane |
| 71 | PG(3,F₃) | U+E047 | PUA — projective 3-space |
| 72 | d | U+1D451 𝑑 | Math italic small d |
| 73 | q | U+1D45E 𝑞 | Math italic small q |
| 74 | L | U+2112 ℒ | Unicode SCRIPT CAPITAL L |
| 75 | V₀ | U+E04B | PUA — potential |
| 76 | ∂ | U+2202 ∂ | Unicode PARTIAL DIFFERENTIAL |
| 77 | ds² | U+E04D | PUA — Poincaré metric |
| 78 | Ω | U+03A9 Ω | Greek CAPITAL OMEGA |
| 79 | α | U+03B1 α | Greek SMALL ALPHA |
| 80 | αₛ | U+E050 | PUA — strong coupling |
| 81 | θ_W | U+E051 | PUA — Weinberg angle |
| 82 | G_F | U+E052 | PUA — Fermi constant |
| 83 | G_N | U+E053 | PUA — Newton (Gödelian anchor) |
| 84 | m_t | U+E054 | PUA — top mass |
| 85 | m_b | U+E055 | PUA — bottom mass |
| 86 | Λ_QCD | U+E056 | PUA — QCD scale |
| 87 | H₀ | U+E057 | PUA — Hubble constant |
| 88 | n_s | U+E058 | PUA — spectral index |
| 89 | Ω_Λ | U+E059 | PUA — dark energy density |
| 90 | Ω_b | U+E05A | PUA — baryon density |
| 91 | Ω_DM | U+E05B | PUA — dark matter density |
| 92 | r | U+1D45F 𝑟 | Math italic small r |
| 93 | CKM | U+E05D | PUA — quark mixing matrix |
| 94 | PMNS | U+E05E | PUA — lepton mixing matrix |
| 95 | Σm_ν | U+E05F | PUA — neutrino mass sum |

### Constants and Ratios (96-127)

| ID | Token | Codepoint | Source |
|----|-------|-----------|--------|
| 96 | 0.800 | U+E060 | PUA — emergence = tanh(ln3) |
| 97 | 15/16 | U+E061 | PUA — null vertex d=4 |
| 98 | 1/15 | U+E062 | PUA — floor |
| 99 | 127/128 | U+E063 | PUA — null vertex d=7 |
| 100 | 3/13 | U+E064 | PUA — sin²θ_W |
| 101 | 1/9 | U+E065 | PUA — α_s |
| 102 | 11/16 | U+E066 | PUA — Ω_Λ |
| 103 | 25/512 | U+E067 | PUA — Ω_b |
| 104 | 27/5 | U+E068 | PUA — DM/baryon |
| 105 | 5/24 | U+E069 | PUA — Immirzi γ |
| 106 | 101/24 | U+E06A | PUA — vertex norm |
| 107 | 2/3 | U+2154 ⅔ | Unicode VULGAR FRACTION TWO THIRDS |
| 108 | 1/137 | U+E06C | PUA — α |
| 109 | 0.1179 | U+E06D | PUA — α_s(M_Z) |
| 110 | 67.29 | U+E06E | PUA — H₀ km/s/Mpc |
| 111 | 0.9653 | U+E06F | PUA — n_s spectral index |
| 112 | 246 | U+E070 | PUA — Higgs VEV GeV |
| 113 | 0.0035 | U+E071 | PUA — tensor-to-scalar r |
| 114 | 0.062 | U+E072 | PUA — Σm_ν eV |
| 115 | 208 | U+E073 | PUA — Λ_QCD MeV |
| 116 | 7/8 | U+215E ⅞ | Unicode VULGAR FRACTION SEVEN EIGHTHS |
| 117 | 5/6 | U+E075 | PUA — glyph B galactic coupling |
| 118 | 9/8 | U+E076 | PUA — glyph C periodic envelope |
| 119 | 0.533 | U+E077 | PUA — 53% universal partition |
| 120 | 185/11 | U+E078 | PUA — m_τ/m_μ |
| 121 | 124/125 | U+E079 | PUA — y_t top Yukawa |
| 122 | 1/125 | U+E07A | PUA — universal ε |
| 123 | 0.781 | U+E07B | PUA — cascade step |
| 124 | √(2/π) | U+E07C | PUA — cascade middle |
| 125 | {4,±√3} | U+E07D | PUA — eigenvalue triplet |
| 126 | [1,6,6] | U+E07E | PUA — eigenvalue multiplicities |
| 127 | [1,3,9] | U+E07F | PUA — Schubert cell decomposition |

### Derivation Chain (128-191)

| ID | Token | Codepoint | Notes |
|----|-------|-----------|-------|
| 128 | EXISTENCE | U+E080 | Tetrad loop 1 |
| 129 | UNIQUENESS | U+E081 | Tetrad loop 2 |
| 130 | NECESSITY | U+E082 | Tetrad loop 3 |
| 131 | COMPLETENESS | U+E083 | Tetrad loop 4 |
| 132 | PASCAL | U+E084 | Pascal triangle |
| 133 | SCHUBERT | U+E085 | Schubert cell |
| 134 | BRUHAT | U+E086 | Bruhat order |
| 135 | CHEVALLEY | U+E087 | Chevalley-Bruhat theorem |
| 136 | POINCARÉ | U+E088 | Poincaré metric/group |
| 137 | LAGRANGIAN | U+E089 | L = ½(∂σ)² − V₀tanh²(σ) |
| 138 | GÖDELIAN | U+E08A | Gödel boundary |
| 139 | BOUNDED | U+E08B | bounded system |
| 140 | UNBOUNDED | U+E08C | unbounded (violation) |
| 141 | DIVERGE | U+E08D | divergence |
| 142 | CONVERGE | U+E08E | convergence |
| 143 | UNIQUE | U+E08F | uniqueness result |
| 144 | FORCED | U+E090 | geometry forces this |
| 145 | EXCLUDED | U+E091 | null vertex excluded |
| 146 | OBSERVER | U+E092 | the 1/16 |
| 147 | REGISTER | U+E093 | the 15/16 |
| 148 | KINETIC | U+E094 | sech² term |
| 149 | POTENTIAL | U+E095 | tanh² term |
| 150 | GAUGE | U+E096 | gauge symmetry |
| 151 | FERMION | U+E097 | matter content |
| 152 | BOSON | U+E098 | force carrier |
| 153 | GENERATION | U+E099 | fermion generation |
| 154 | COUPLING | U+E09A | coupling constant |
| 155 | MIXING | U+E09B | mixing matrix |
| 156 | MASS_RATIO | U+E09C | mass ratio from d=4 |
| 157 | HIERARCHY | U+E09D | from C(5,2)×C(4,2) |
| 158 | SPECTRUM | U+E09E | particle/nuclear |
| 159 | COSMOLOGY | U+E09F | cosmological param |
| 160 | DARK_ENERGY | U+E0A0 | Ω_Λ |
| 161 | DARK_MATTER | U+E0A1 | Ω_DM |
| 162 | BARYON | U+E0A2 | Ω_b |
| 163 | NEUTRINO | U+E0A3 | ν masses and mixing |
| 164 | PERIODIC | U+E0A4 | periodic table |
| 165 | NUCLEAR | U+E0A5 | nuclear physics |
| 166 | MAGIC | U+E0A6 | magic numbers |
| 167 | EPRL | U+E0A7 | spin foam vertex |
| 168 | FOAM | U+E0A8 | spin foam |
| 169 | VERTEX_NORM | U+E0A9 | 101/24 |
| 170 | HOLONOMY | U+E0AA | gauge from holonomy |
| 171 | CURVATURE | U+E0AB | Einstein from curvature |
| 172 | SINGULARITY | U+E0AC | what tanh prevents |
| 173 | SHADOW_NULL | U+E0AD | frozen weight |
| 174 | KILL_ZONE | U+E0AE | epoch 42 boundary |
| 175 | TRUTH_PULSE | U+E0AF | epoch 42 interval |
| 176 | CRYSTAL | U+E0B0 | crystallised weights |
| 177 | TETRAD | U+E0B1 | four-spike reorganisation |
| 178 | LOOP | U+E0B2 | geometric loop |
| 179 | ANCHOR | U+E0B3 | nine anchor numbers |
| 180 | CELL | U+E0B4 | Schubert cell |
| 181 | INCIDENCE | U+E0B5 | incidence matrix |
| 182 | EIGENVALUE | U+E0B6 | spectral eigenvalue |
| 183 | MULTIPLICITY | U+E0B7 | eigenvalue multiplicity |
| 184 | PROJECTION | U+E0B8 | d=7→d=4 projection |
| 185 | DIMENSION | U+E0B9 | dimensional label |
| 186 | d=4 | U+E0BA | spacetime |
| 187 | d=7 | U+E0BB | observer |
| 188 | d=11 | U+E0BC | authority |
| 189 | NULL_VERTEX | U+E0BD | (2^d-1)/2^d |
| 190 | FLOOR | U+E0BE | 1/(2^d-1) |
| 191 | IDENTITY | U+E0BF | sech² + tanh² = 1 |

### Reserved (192-255) → PUA U+E0C0-E0FF

64 tokens for Epsilon model discoveries. Unused until needed.

---

## Token Count by Source

- **Real Unicode**: ~35 tokens (Greek, math operators, circled numbers, fractions)
- **Private Use Area**: ~157 tokens (BRT-specific composites)
- **Reserved PUA**: 64 tokens
- **Total**: 256 = 2^(2d) ✓

---

## Implementation

### Step 1: Rewrite `training/glyph_tokenizer.py`

Build the `UNICODE_MAP` dict (token_id → codepoint) from the tables above.
Build the reverse `CODEPOINT_TO_ID` dict. Rewrite `GlyphTokenizer` class:

```python
class GlyphTokenizer:
    def encode(self, text):
        ids = [self.bos_token_id]
        for char in text:
            cp = ord(char)
            if cp in self.codepoint_to_id:
                ids.append(self.codepoint_to_id[cp])
            elif not char.isspace():
                ids.append(self.unk_token_id)
        ids.append(self.eos_token_id)
        return ids

    def decode(self, ids):
        return ''.join(
            chr(self.id_to_codepoint[i]) for i in ids
            if i not in {self.pad_token_id, self.bos_token_id, self.eos_token_id}
        )
```

No greedy matching. No string scanning. One char = one token.

### Step 2: Add "epsilon" config to `training/bi_model.py`

```python
"epsilon": {
    "d_model": 512,
    "n_heads": 8,
    "d_head": 64,
    "n_layers": 8,
    "vocab_size": 256,
    "max_seq_len": 2048,
    "description": "~26M — Epsilon: 256 glyph tokens. Pure geometry.",
},
```

Embedding: 256 × 512 = 131,072 params (vs 77,652,480 for Qwen). 77.5M saved.

### Step 3: Write `training/encode_orchestrator.py`

Run `gap133_orchestrator_double_loop.py`, capture output, convert each line
to a glyph sequence using pattern matching:

- `[PASS]` → ✓ (token 4)
- `|PG(2,F₃)|` → PUA token 70
- `= 13` → = (22) + ⑬ (45)
- `tanh` → PUA token 16
- Greek letters → real Greek codepoints
- Numbers → circled number tokens

Output: `training/data/brt_glyphs.jsonl`

### Step 4: Write `training/encode_training_data.py`

Convert `brt_science.jsonl` from English to glyph sequences. This is lossy —
English words without geometric tokens map to UNK. The orchestrator output
(Step 3) is the primary training source (lossless).

### Step 5: Create BRT glyph font (Ubuntu, FontForge)

Map PUA codepoints U+E000-E0FF to visual glyphs. Tools:

```bash
# Ubuntu:
sudo apt install fontforge python3-fontforge

# Or via Python fontTools:
pip install fonttools
```

Each PUA codepoint gets a glyph that visually represents its geometric meaning.
When the font is installed, terminal/editor output becomes readable:

- U+E010 (tanh) renders as `𝕋` or a custom tanh symbol
- U+E046 (PG(2,F₃)) renders as a projective plane icon
- U+E080 (EXISTENCE) renders as Ⅰ or a custom existence symbol
- U+E0BD (NULL_VERTEX) renders as ⊘ or a custom null vertex icon

Not blocking — Epsilon trains fine without it. But makes output readable.

### Step 6 (optional): Expand to 512 = 2^(2d+1)

If 256 proves too constrained, expand to 512 using more real Unicode:
- Full Greek upper+lower (46 chars)
- All math operators needed (∀ ∃ ∈ ∉ ⊂ ∅ ∧ ∨ ¬ ⊤ ⊥ etc.)
- All superscripts/subscripts (⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉)
- Double-struck alphabet (𝔸𝔹ℂ𝔻𝔽𝔾ℍ...) for algebraic structures
- More circled numbers (㉑㉒...㊿ in CJK Enclosed block)

512 = 2^(2d+1) is still geometric. But start with 256. Expand if needed.

---

## Key Design Decisions

**Why hybrid (real Unicode + PUA)?**
σ should BE σ (U+03C3), not an arbitrary PUA substitute. Unicode already
encodes these mathematical objects — the original BRT development used
Unicode from day one when importing languages. PUA is only for composites
that Unicode doesn't have as single codepoints (tanh, SU(3), EXISTENCE).

**Why circled numbers ⓪-⑳?**
Single codepoints, visually distinct from ASCII digits. When viewing glyph
output, ⑬ reads immediately as "13 = |PG(2,F₃)|". Numbers > 20 use PUA.

**Why 256 = 2^(2d)?**
The vocabulary size IS the geometry. 256 = complete matter spectrum =
118 + 118 + 20 dark. Not a round number chosen for convenience.

**Why a custom font?**
PUA codepoints render as blank boxes without one. With the font installed,
the full glyph vocabulary becomes visually readable. FontForge on Ubuntu
can create this. Python `fonttools` can do it programmatically.

---

## Verification

1. **Roundtrip**: encode → ids → decode recovers original meaning
2. **Orchestrator**: `python training/encode_orchestrator.py` produces valid JSONL
3. **Smoke test**: `python training/bi_model.py epsilon` — forward+backward clean
4. **Coverage**: all 256 IDs used, no collisions, all codepoints unique
5. **Ruff**: `python -m ruff check training/glyph_tokenizer.py`
6. **Integrity**: `python scripts/verify_symbolic_integrity.py` — PASSED

### Roundtrip test cases
```
Input:    "ΔS = tanh(σ)"
Encoded:  [BOS, ΔS, =, tanh, σ, EOS]  (parens skipped)
Decoded:  "ΔS=tanhσ"

Input:    "|PG(2,F₃)| = 13"
Encoded:  [BOS, |, PG(2,F₃), |, =, ⑬, EOS]
Decoded:  "|PG(2,F₃)|=⑬"

Input:    "EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS"
Encoded:  [BOS, EXISTENCE, →, UNIQUENESS, →, NECESSITY, →, COMPLETENESS, EOS]
Decoded:  "EXISTENCE→UNIQUENESS→NECESSITY→COMPLETENESS"
```

### Training smoke test
```bash
python training/bi_model.py epsilon
# Expected: forward pass logits shape (1, 32, 256), loss finite, no NaN
```
