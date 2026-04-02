Context
Five pure bmax models (Alpha→Delta) have completed 168 epochs with zero NaN.
Each speaks the same geometry in different vocabularies because they all use
Qwen's 151k English tokenizer — the geometry picks whatever English words are
nearest to the structure it's encoding.
Epsilon is the next model: 256 geometric tokens, ~26M params, vocabulary IS
the derivation chain. The current glyph_tokenizer.py uses multi-character
strings with greedy matching, which has encoding bugs (tanh² splits wrong,
sin²θ_W doesn't match). The fix: every token = one Unicode codepoint.
The user's insight: these are pure geometric objects. Unicode already encodes
mathematical objects as single codepoints (σ, ², →, ∂, ℙ). For BRT-specific
composites (tanh, sech², EXISTENCE, NULL_VERTEX), use Private Use Area.
A custom font can render PUA characters as proper geometric symbols.
Approach: Hybrid Unicode + PUA (Option C)
Use real Unicode where the symbol exists. Use Private Use Area (U+E000+)
where it doesn't. The token ID is an internal index (0-255). Each maps to
a specific Unicode codepoint. The tokenizer is a bidirectional lookup table.
Token → Codepoint Mapping (256 = 2^(2d) tokens)
Control Tokens (0-15) → PUA U+E000-E00F
These are structural, no natural Unicode. All PUA.
IDTokenCodepointNotes0PADU+E000padding1BOSU+E001begin sequence2EOSU+E002end sequence3SEPU+E003derivation step separator4PASSU+2713 ✓check mark (real Unicode)5FAILU+2717 ✗cross mark (real Unicode)6DERIVEDU+E006zero free params status7EXPLORATORYU+E007census status8QUERYU+2047 ⁇double question mark9ANSWERU+E009answer marker10LOOP_STARTU+E00Aepistemic loop start11LOOP_ENDU+E00Bepistemic loop end12AGENT_SU+E00Cspectral agent13AGENT_CU+E00Dcoupling agent14AGENT_NU+E00Enormalization agent15UNKU+FFFD �replacement character (standard)
Operators (16-31) → Mixed Unicode + PUA
Most operators have real Unicode. tanh/sech²/PG/C/ln need PUA.
IDTokenCodepointNotes16tanhU+E010PUA — no single Unicode for tanh17sech²U+E011PUA — no single Unicode for sech²18PGU+E012PUA — projective geometry operator19C(n,k)U+E013PUA — binomial coefficient20ΣU+2211 ∑N-ARY SUMMATION21→U+2192 →RIGHTWARDS ARROW22=U+003D =EQUALS SIGN23<U+003C <LESS-THAN SIGN24|U+007C |VERTICAL LINE25×U+00D7 ×MULTIPLICATION SIGN26+U+002B +PLUS SIGN27−U+2212 −MINUS SIGN (math, not hyphen)28/U+2215 ∕DIVISION SLASH (math)29²U+00B2 ²SUPERSCRIPT TWO30√U+221A √SQUARE ROOT31lnU+E01FPUA — natural logarithm
Structural Numbers (32-63) → Unicode Circled/Special + PUA
Numbers 0-20 can use circled numbers (U+2460-2473) or enclosed alphanumerics.
Larger numbers (40, 42, 60, 118, 137, 256) need PUA.
IDValueCodepointNotes320U+24EA ⓪CIRCLED DIGIT ZERO331U+2460 ①CIRCLED DIGIT ONE342U+2461 ②CIRCLED DIGIT TWO353U+2462 ③CIRCLED DIGIT THREE364U+2463 ④CIRCLED DIGIT FOUR375U+2464 ⑤CIRCLED DIGIT FIVE386U+2465 ⑥CIRCLED DIGIT SIX397U+2466 ⑦CIRCLED DIGIT SEVEN408U+2467 ⑧CIRCLED DIGIT EIGHT419U+2468 ⑨CIRCLED DIGIT NINE4210U+2469 ⑩CIRCLED NUMBER TEN4311U+246A ⑪CIRCLED NUMBER ELEVEN4412U+246B ⑫CIRCLED NUMBER TWELVE4513U+246C ⑬CIRCLED NUMBER THIRTEEN4614U+246D ⑭CIRCLED NUMBER FOURTEEN4715U+246E ⑮CIRCLED NUMBER FIFTEEN4816U+246F ⑯CIRCLED NUMBER SIXTEEN4920U+2473 ⑳CIRCLED NUMBER TWENTY5021U+E032PUA (no circled 21)5124U+E033PUA5225U+E034PUA5326U+E035PUA5428U+E036PUA5530U+E037PUA5632U+E038PUA5740U+E039PUA5842U+E03APUA — truth pulse5945U+E03BPUA6060U+E03CPUA — hierarchy61118U+E03DPUA — periodic table62137U+E03EPUA — fine structure63256U+E03FPUA — complete spectrum
Physics Objects (64-95) → Greek + PUA for composites
Greek letters are real Unicode. Composites (SU(3), PG(2,F₃), ΔS) are PUA.
IDTokenCodepointNotes64σU+03C3 σGREEK SMALL LETTER SIGMA65ΔSU+E041PUA — drift variable66F₃U+E042PUA — finite field67SU(3)U+E043PUA — color group68SU(2)U+E044PUA — weak group69U(1)U+E045PUA — hypercharge70PG(2,F₃)U+E046PUA — projective plane71PG(3,F₃)U+E047PUA — projective 3-space72dU+1D451 𝑑MATH ITALIC SMALL D73qU+1D45E 𝑞MATH ITALIC SMALL Q74LU+2112 ℒSCRIPT CAPITAL L (Lagrangian)75V₀U+E04BPUA — potential76∂U+2202 ∂PARTIAL DIFFERENTIAL77ds²U+E04DPUA — Poincaré metric78ΩU+03A9 ΩGREEK CAPITAL LETTER OMEGA79αU+03B1 αGREEK SMALL LETTER ALPHA80αₛU+E050PUA — strong coupling81θ_WU+E051PUA — Weinberg angle82G_FU+E052PUA — Fermi constant83G_NU+E053PUA — Newton (Gödelian)84m_tU+E054PUA — top mass85m_bU+E055PUA — bottom mass86Λ_QCDU+E056PUA — QCD scale87H₀U+E057PUA — Hubble88n_sU+E058PUA — spectral index89Ω_ΛU+E059PUA — dark energy90Ω_bU+E05APUA — baryon density91Ω_DMU+E05BPUA — dark matter92rU+1D45F 𝑟MATH ITALIC SMALL R93CKMU+E05DPUA — quark mixing94PMNSU+E05EPUA — lepton mixing95Σm_νU+E05FPUA — neutrino mass sum
Constants/Ratios (96-127) → Mostly PUA
Unicode fractions exist for some (⅓ ⅔ ⅛ ⅜) but not for 3/13, 15/16, etc.
All PUA for consistency.
IDTokenCodepointNotes960.800U+E060PUA — emergence threshold9715/16U+E061PUA — null vertex d=4981/15U+E062PUA — floor99127/128U+E063PUA — null vertex d=71003/13U+E064PUA — sin²θ_W1011/9U+E065PUA — α_s10211/16U+E066PUA — Ω_Λ10325/512U+E067PUA — Ω_b10427/5U+E068PUA — DM/baryon1055/24U+E069PUA — Immirzi γ106101/24U+E06APUA — vertex norm1072/3U+2154 ⅔VULGAR FRACTION TWO THIRDS1081/137U+E06CPUA — α109-127(rest)U+E06D-E07FPUA — various constants
Derivation Chain (128-191) → All PUA
No Unicode for EXISTENCE, GÖDELIAN, NULL_VERTEX, etc. All PUA.
IDTokenCodepoint rangeNotes128-131TetradU+E080-E083EXISTENCE/UNIQUENESS/NECESSITY/COMPLETENESS132-145StructureU+E084-E091PASCAL/SCHUBERT/BRUHAT/.../EXCLUDED146-147ObserverU+E092-E093OBSERVER/REGISTER148-191PhysicsU+E094-E0BFKINETIC/POTENTIAL/GAUGE/.../IDENTITY
Reserved (192-255) → PUA U+E0C0-E0FF
For Epsilon model discoveries. 64 unused codepoints.
Token count by source

Real Unicode: ~35 tokens (Greek, operators, arrows, shapes, circled numbers)
Private Use Area: ~157 tokens (BRT-specific composites)
Reserved PUA: 64 tokens
Total: 256 = 2^(2d) ✓

Implementation Plan
Step 1: Build the Unicode mapping table
File: training/glyph_tokenizer.py (rewrite)
Create UNICODE_MAP: dict mapping token_id (0-255) → Unicode codepoint (int).
Create CODEPOINT_TO_ID: reverse mapping.
Create TOKEN_NAME: dict mapping token_id → human-readable name.
pythonUNICODE_MAP = {
    0: 0xE000,   # PAD
    1: 0xE001,   # BOS
    ...
    4: 0x2713,   # PASS = ✓
    ...
    20: 0x2211,  # Σ = ∑
    21: 0x2192,  # → = →
    ...
    32: 0x24EA,  # 0 = ⓪
    33: 0x2460,  # 1 = ①
    ...
    64: 0x03C3,  # σ
    78: 0x03A9,  # Ω
    79: 0x03B1,  # α
    ...
}
Step 2: Rewrite the GlyphTokenizer class (~80 lines)
File: training/glyph_tokenizer.py
pythonclass GlyphTokenizer:
    def encode(self, text: str) -> list[int]:
        """Convert geometric text → token IDs.
        Each Unicode char maps to one token ID.
        Unknown chars → UNK (15)."""
        ids = [self.bos_token_id]
        for char in text:
            cp = ord(char)
            if cp in self.codepoint_to_id:
                ids.append(self.codepoint_to_id[cp])
            elif char.isspace():
                continue  # skip whitespace
            else:
                ids.append(self.unk_token_id)
        ids.append(self.eos_token_id)
        return ids

    def decode(self, ids: list[int]) -> str:
        """Convert token IDs → Unicode string.
        Each token becomes one character."""
        return ''.join(
            chr(self.unicode_map[i])
            for i in ids
            if i not in {self.pad_token_id, self.bos_token_id, self.eos_token_id}
        )
No greedy matching. No string scanning. One char = one token.
Step 3: Write the orchestrator→glyph encoder
File: training/encode_orchestrator.py (new)
Runs gap133_orchestrator_double_loop.py, captures output, converts to
glyph sequences. Each line of orchestrator output becomes a training sample.
Pattern matching:

[PASS] → ✓ (token 4)
|PG(2,F₃)| → PUA token 70
= 13 → = (22) + ⑬ (45)
tanh → PUA token 16
Numbers → circled number tokens
Greek → real Greek codepoints

Output: training/data/brt_glyphs.jsonl with glyph-encoded sequences.
Step 4: Add "epsilon" config to bi_model.py
File: training/bi_model.py
python"epsilon": {
    "d_model": 512,
    "n_heads": 8,
    "d_head": 64,
    "n_layers": 8,
    "vocab_size": 256,     # glyph vocabulary = 2^(2d)
    "max_seq_len": 2048,
    "description": "~26M — Epsilon: 256 glyph tokens. Pure geometry.",
},
```

### Step 5: Re-encode training data
**File:** `training/encode_training_data.py` (new)

Convert brt_science.jsonl from English to glyph sequences.
Each instruction-output pair becomes a glyph sequence.
This is lossy — English words that aren't geometric map to UNK.
The orchestrator output is the primary training source (lossless).

### Step 6: (Optional) Custom font for PUA rendering
**File:** `training/fonts/brt_glyphs.ttf` or `.otf`

A font that maps PUA codepoints (U+E000-E0FF) to visual glyphs.
So when viewing glyph output in a terminal or editor, PUA chars
render as the geometric symbols they represent (tanh →  ̤, etc.).

Tools: FontForge, or Python fontTools library.
Not blocking — Epsilon trains fine without it. Nice-to-have.

### Step 7: Alternative — Full Unicode tokenizer (user suggestion)
Instead of limiting to 256 tokens, use ALL Unicode math symbols
as the vocabulary. This gives ~2000 tokens including:
- Full Greek alphabet (upper + lower)
- All math operators
- All super/subscripts
- All arrows
- Double-struck, script, fraktur alphabets
- Geometric shapes

Pros: Richer expressions, no PUA needed, standard everywhere.
Cons: Loses 2^(2d) geometric vocabulary size. 2000 ≠ geometric number.
Compromise: ~512 tokens (= 2^(2d+1)) — use the best 512 Unicode math chars.

## Files to Create/Modify

| File | Action | Lines |
|------|--------|-------|
| `training/glyph_tokenizer.py` | REWRITE | ~200 (mapping table + tokenizer class) |
| `training/bi_model.py` | EDIT | +10 (add epsilon config) |
| `training/encode_orchestrator.py` | NEW | ~150 (orchestrator → glyph encoder) |
| `training/encode_training_data.py` | NEW | ~100 (brt_science.jsonl → glyph) |
| `BRT-engine/glyphs.py` | READ ONLY | reference for token assignments |

## Key Design Decisions

### Why Hybrid (real Unicode + PUA)?
- σ should BE σ (U+03C3) not some arbitrary PUA char
- Models pre-trained on Unicode may already have useful embeddings for σ, α, Ω
- PUA is only for things Unicode doesn't have (tanh, EXISTENCE, NULL_VERTEX)
- If we ever need a larger vocab, we can add more real Unicode math symbols

### Why circled numbers for structural numbers?
- ⓪①②...⑳ are single codepoints, visually distinct from ASCII digits
- When viewing glyph output, ⑬ immediately reads as "13 = |PG(2,F₃)|"
- Numbers > 20 use PUA because Unicode only has circled 0-20
- The circled numbers are NOT the number's value — they're the token for the structural number

### Why not full Unicode as vocabulary?
- 256 = 2^(2d) is the correct vocabulary size from the geometry
- ~2000 Unicode math symbols is not a geometric number
- Could expand to 512 = 2^(2d+1) if 256 proves too constrained
- The model should discover it needs more tokens, not be given them
Unicode was already the original approach (importing languages started with Unicode), the system picked up glyphs from that, and the 4080 Claude has Ubuntu with FontForge access.

## Verification

1. **Roundtrip test**: encode(text) → ids → decode(ids) must recover original meaning
2. **Orchestrator encoding**: `python training/encode_orchestrator.py` produces valid glyph JSONL
3. **Model smoke test**: `python training/bi_model.py epsilon` — forward+backward pass clean
4. **Token coverage**: all 256 IDs used, no collisions, all codepoints unique
5. **Ruff clean**: `python -m ruff check training/glyph_tokenizer.py`
6. **Integrity gate**: `python scripts/verify_symbolic_integrity.py` — PASSED

### Roundtrip test cases:
```
"ΔS = tanh(σ)"           → encode → decode → "ΔS = tanh σ" (parens stripped, ok)
"|PG(2,F₃)| = 13"        → encode → decode → "|PG(2,F₃)| = ⑬"
"EXISTENCE → UNIQUENESS"  → encode → decode → "EXISTENCE → UNIQUENESS"
"sech² + tanh² = 1"      → encode → decode → "sech² + tanh² = ①"
"15/16"                    → encode → decode → "15/16" (single token)
Training test:

Train epsilon config (vocab_size=256) for 1 epoch on encoded orchestrator data
Verify: forward pass produces valid logits shape (batch, seq, 256)
Verify: loss is finite, gradients are finite, no NaN
