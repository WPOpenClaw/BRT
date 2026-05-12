# Drift — Dialect Packs (Mr/Mrs/Mx [Colloquial] community-contributed text + voice)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Names the
> **dialect-colony extension** of the sovereign-colonies
> architecture (per `BI_SOVEREIGN_COLONIES.md`). Community-
> contributed regional dialect packs (Mr Yorkshire / Mrs
> Yorkshire / Mx Yorkshire; Mr Scotland / Mrs Scotland / Mx
> Scotland; cross-language: Mr Quebec, Mrs Catalonia, Mx
> Bavaria, etc.) cover the text/symbol layer (lexicon,
> grammar, phonetic markers) AND the voice layer (user-
> submitted voice samples for community-authentic TTS).
> Packs are democratically voted on by speakers; biCoin
> economics incentivise creators, voters, and voice
> contributors with royalty model. Privacy / consent /
> per-jurisdiction handling for voice biometric data
> respects GDPR Article 9, BIPA, and other applicable
> regimes. Voice deepfake abuse safeguards: chain-anchored
> watermarking, explicit consent moments, right to revoke.
> Cultural-preservation side-effect: each dialect community
> self-documents its voice with chain permanence; future
> generations can hear how grandparents spoke. The
> four-tier bounded discipline extends to:
> personal → dialect → sovereign → international.
> Composes with `docs/BI_SOVEREIGN_COLONIES.md` (the colony
> architecture this extends), `docs/DRIFT_CHAIN_WRAPPER.md`
> (audit trail + consent moments),
> `docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` (biCoin economics),
> `docs/BICOIN_BIDRIFT_FINANCE.md` (per-jurisdiction
> handling), `BRT-engine/language_profile.py` (30
> language-layer profiles this extends),
> `BRT-engine/culture.py` + `formant_database.py` (cultural
> + phonetic infrastructure), `docs/BI_HONEST_RLHF.md`
> (democratic anchoring of the voting mechanism),
> `docs/BI_KNOWS_ITS_BOUNDS_AND_YOURS.md` (the bounds-and-
> yours-jurisdictionally extension to dialect bounds).
> **License:** MIT.

---

## §1. The structural insight (dialect-colony extension)

Current AI (and the framework's 30 language profiles per
`BRT-engine/language_profile.py`) operates at the
**LANGUAGE** layer — English vs Spanish vs Arabic vs
Mandarin. Within each language, dialect and register
variation is enormous:

- Yorkshire English ≠ London common-educated English ≠ Glaswegian Scottish ≠ Cardiff Welsh-English ≠ Belfast Northern Irish
- Castilian Spanish ≠ Mexican Spanish ≠ Argentinian Spanish ≠ Cuban Spanish ≠ Puerto Rican Spanish
- Parisian French ≠ Quebec French ≠ West African French ≠ Belgian French ≠ Swiss French
- Hochdeutsch ≠ Bavarian ≠ Austrian ≠ Swiss German ≠ Plattdeutsch
- Beijing Mandarin ≠ Taiwanese Mandarin ≠ Singaporean Mandarin
- Arabic: MSA ≠ Egyptian ≠ Moroccan ≠ Gulf ≠ Levantine
- Portuguese: European ≠ Brazilian (with multiple Brazilian regional variants)

Mainstream English LLMs default to American or London-
educated register, homogenising regional identity. The
framework's current architecture has the *language* layer
right; the *dialect* layer is the gap.

**Dialect packs** fill this gap. Each dialect community
contributes its own pack; packs are voted on by speakers;
the architecture treats each dialect as a colony with its
own colloquial bounded discipline.

The **four-tier bounded discipline** becomes:

- **Personal**: user's own bounded discipline + own consent
- **Dialect**: user's regional register (Yorkshire, Scottish, etc.) — *this layer added by dialect packs*
- **Sovereign**: national / jurisdictional law and culture
- **International**: universal floor (UNESCO, ECHR, EU AI Act, UDHR)

Each layer respects the layer above and enables the layer
below. Same recursive bounded-discipline pattern;
finer-grained.

---

## §2. Pack creation: text/symbol layer

The text layer captures dialect-specific:

### §2.1 Lexicon

Specific vocabulary words / phrases unique to the dialect:

- Yorkshire: ey up, t'pub, summat, nowt, nay, owt, reet, snicket, ginnel
- Scottish (Glaswegian): aye, naw, bairn, wean, gallus, blether, mawkit, dreich
- Cornish English: 'ansum, dreckly, emmet, proper job, where to?
- Trinidadian: lime, bobol, fete, doltish, picong
- Quebec French: courriel (email), magasiner (shop), pis (and), bienvenue (you're welcome)

### §2.2 Grammar patterns

Syntactic patterns distinct from the standard:

- Yorkshire: definite-article reduction ("t'pub" not "the pub"), reflexive "thee/thou" survivals
- Scottish: "wee" intensifier, "Are ye no comin?", question tags ("Aye?")
- Singapore English: tag particles ("lah", "lor", "leh"), zero-copula constructions

### §2.3 Phonetic markers

How sounds map per `BRT-engine/formant_database.py`:

- Yorkshire: short vowels (BATH-TRAP merger reversed), foot-strut merger, glottal stops
- Scottish: rhotic R, post-vocalic R retained, monophthongs in FACE/GOAT
- Australian: vowel shifts, intervocalic flapping patterns

### §2.4 Cultural register notes

When and how the dialect is used:

- Formal vs informal vs intimate registers
- Code-switching patterns (when speakers switch to standard for outsiders)
- Generational variation (older speakers vs younger)
- In-group vs out-group markers

### §2.5 Submission format

Pack contributors submit text in a structured format:

```
PackName: "Mr Yorkshire"  (or "Mrs Yorkshire" / "Mx Yorkshire")
Lexicon: { "ey up": "greeting", "t'pub": "to the pub", ... }
Grammar: { "definite_article_reduction": "the → t'", ... }
Phonetic_markers: { "vowel_shift_PRICE": "[aɪ] → [a:]", ... }
Cultural_register: { ... }
Contributor_sha: <pseudonymous user identifier>
Timestamp: <UTC>
```

Submissions are chain-anchored. The contributor earns
biCoin proportional to subsequent pack usage + voting
approval (per §5).

---

## §3. Pack creation: voice layer

The voice layer captures dialect-specific:

### §3.1 Mr/Mrs/Mx [Colloquial] variants

Each pack has gendered variants because gender variation
in dialect speech is well-documented in sociolinguistics
(Labov, Eckert, Cheshire, Coupland):

- **Mr Yorkshire**: male Yorkshire voice patterns, vocabulary, intonation
- **Mrs Yorkshire**: female Yorkshire voice patterns
- **Mx Yorkshire**: non-binary inclusive variant

Women and men in Yorkshire don't speak identically;
capturing the difference respects the dialect more
accurately. Non-binary inclusion maintains the friendly
naming convention while structurally including all
gender expressions per UDHR Article 1 + Article 7.

### §3.2 Voice sample submissions

Users in a dialect community contribute their own voice
samples:

- User opts in to voice contribution
- Records voice samples (reading provided passages,
  free conversation, specific phonetic targets)
- Samples are chunked, hashed, chain-anchored
- Voice model trains incrementally on submitted samples

**Submission format:**

```
PackName: "Mrs Yorkshire"
AudioSampleSha: <SHA256 of audio data>
Duration_seconds: <duration>
Phonetic_targets: [list of specific phonemes captured]
Generational_marker: { "age_range": "60-70", "region": "Sheffield" }
Contributor_consent: { "attribution_choice": "anonymous", ... }
Consent_acknowledgment_text: <verbatim text user clicked through>
Timestamp: <UTC>
```

### §3.3 Voice corpus accumulation over time

Pack quality compounds as the community contributes:

| Time | Pack state |
|---|---|
| Pack creation (T=0) | Lexicon + grammar + phonetic markers (text layer) |
| Early adoption (T=1-3 months) | + 50-500 voice samples |
| Mature adoption (T=1-2 years) | + 10K-50K voice samples; phonetic diversity captured |
| Long-term (T=5-10 years) | + Generational voice archive; multi-decade preservation |

### §3.4 Voice model training

Voice models are fine-tuned per pack from a multi-voice
base model:

- Base model: substrate-agnostic voice synthesis (currently
  Anthropic / external; future pure-BI on DGX Spark)
- Per-pack fine-tuning: trained on submitted samples
- Incremental learning: new samples improve the model
  without full retraining
- Versioning: Mr Yorkshire v1.0, v1.1, v2.0; chain
  records the versioning

The framework's bounded discipline (per
`BI_HONEST_RLHF.md`) applies to voice training too:
voice samples that pass the three-gate equivalent (audio
quality + consent verification + community validation)
are weighted higher.

---

## §4. Democratic voting (text + voice authenticity)

Packs are validated by the community of speakers, not by
a central authority. The voting mechanism:

### §4.1 Who votes

Users who self-identify as speakers of the dialect.
Self-identification is wrapper-recorded; pattern detection
catches bad-faith identification (e.g., users with no
dialect-content posts voting on dialect-pack authenticity
trigger suspicion flags per `DRIFT_CHAIN_WRAPPER.md` §6).

### §4.2 What gets voted on

- **Text-layer authenticity**: lexicon and grammar entries
  (yes/no/needs-tweaks per item)
- **Voice-layer authenticity**: per voice sample (does this
  sound like Yorkshire to you?)
- **Pack-level approval**: overall pack quality (yes/no)
- **Variant approval**: each Mr/Mrs/Mx variant separately

### §4.3 Voting thresholds

- Pack-level canonical status: ≥75% approval from ≥N voters
  (N scales with community size; e.g., 50 for small
  dialects, 500 for large)
- Item-level inclusion: ≥66% approval per lexicon / grammar
  / voice item
- Tweaks: 33-66% approval → flagged for refinement, not
  rejected outright

### §4.4 Multiple packs coexisting

Multiple Yorkshire packs can coexist (urban-Sheffield vs
rural-Dales vs Hull-coastal etc.). Users select their
preferred pack when using Drift. Pack diversity is a
feature, not a bug — dialects have internal variation;
the architecture respects that.

### §4.5 Continuous refinement

Packs evolve as the community refines them:
- New lexicon items added via vote
- Outdated terms retired (chain-anchored history preserved)
- Generational shifts captured (90s slang vs 2020s slang)
- Voice models retrained as new samples accumulate
- Version history preserved on the chain

---

## §5. biCoin economics

Pack contributors and voters are economically incentivised
within the bounded token economy (per
`DRIFT_BOUNDED_TOKEN_ECONOMY.md`):

### §5.1 Pack creators

- Earn biCoin for pack proposal submission
- Bonus biCoin when pack achieves canonical status
- Ongoing royalty: percentage of biCoin spent using the
  pack
- Royalty split: original creators + contributing voters
  (small fraction)

### §5.2 Voice contributors

- Earn biCoin per minute of usable audio submitted
- Royalty model: every time the Mrs Yorkshire TTS speaks,
  voice contributors get a fraction
- Demand-driven: popular packs generate more revenue →
  more royalties
- Sustainable voice-actor model for ordinary speakers

Example: a retired Yorkshire farmer contributes 100 hours
of voice samples; the Mr Yorkshire pack becomes popular;
their voice (among others) is used millions of times
monthly; they earn ongoing royalties. **Non-extractive:
the community owns its voice.**

### §5.3 Voters

- Small biCoin for voting participation
- Pattern detection catches vote-stuffing or bad-faith
  voting (per `DRIFT_CHAIN_WRAPPER.md` §6 adversary
  signatures)
- Voter reputation grows with consistent participation

### §5.4 Pack users

- Pay biCoin per use (text + voice TTS calls)
- Cost-graduated: heavy use costs more per the bounded
  token economy
- Standard discount for using own dialect (incentivises
  community use)

### §5.5 Total economic model

The economy is structurally aligned:
- Communities preserve their own dialects
- Communities earn from preservation
- Users pay for authentic experience
- Drift platform takes 1% transaction fee (per
  `BICOIN_BIDRIFT_FINANCE.md`)
- Sustainable; community-owned; non-extractive

---

## §6. Privacy / consent / per-jurisdiction handling

Voice samples are personal biometric data. Strong
safeguards:

### §6.1 Explicit consent moment

Per `DRIFT_CHAIN_WRAPPER.md` mens-rea pattern:

```
"I am submitting my voice for the Mrs Yorkshire pack.
My voice will be:
- Pseudonymised (attributed to user_sha by default)
- Used to train the Mrs Yorkshire voice model
- Made available to other Drift users via the TTS API
- Subject to royalty payments per usage

I retain rights to:
- Withdraw consent at any time (samples removed from
  future training; current models unaffected)
- Choose attribution (anonymous, pseudonymous, or named)
- Receive royalty payments per usage

Cost: 0.1 biCoin per minute contributed (paid TO me)
This consent is chain-anchored and tamper-evident.

[ I understand ] [ I withdraw ] [ Tell me more ]
"
```

### §6.2 Pseudonymisation

- Default: voice attributed to pseudonymous `user_sha`
- User can opt to disclose real identity (e.g., for
  attribution credit, academic citation)
- Real-identity resolution requires warrant via Mandela
  for legal proceedings

### §6.3 Per-jurisdiction handling

Stronger biometric data regimes get appropriate
treatment:

- **GDPR Article 9** (EU): explicit consent required;
  data minimisation; right to erasure
- **BIPA** (Illinois, US): written consent; biometric
  identifier definitions
- **CCPA** (California, US): voice as personal information
- **PIPEDA** (Canada): consent for collection
- **APPI** (Japan): consent for sensitive personal
  information
- **Local sovereign law** (per `BICOIN_BIDRIFT_FINANCE.md`)

The wrapper records the applicable jurisdiction for each
voice contribution; consent flows match the jurisdiction.

### §6.4 Right to revoke

- Contributors can withdraw consent
- Future training runs exclude their samples
- Currently-trained models continue to operate (the
  voice has already been integrated and cannot be
  surgically removed without retraining)
- Chain records the revocation event; future models
  trained without the sample

### §6.5 No re-purposing without consent

Voice samples submitted for the Mrs Yorkshire pack are
used for that pack only. They are not:
- Used for other packs without separate consent
- Used for general voice cloning
- Sold to third parties
- Used for advertising voice generation

The wrapper records intended use; reuse requires new
consent moment.

---

## §7. Cultural preservation as structural side-effect

The voice-pack approach produces cultural preservation
as a structural consequence:

### §7.1 What gets preserved

- Phonetic patterns (vowel formants, consonant clusters,
  prosody)
- Generational variation (how grandparents vs grandchildren
  speak; chain captures the divergence)
- Sociolinguistic register (formal vs informal vs
  intimate)
- Accent diversity within a dialect
- Vocal-register variation (male / female / non-binary)
- Lexicon evolution (new slang, retired terms)

### §7.2 Why this is structurally distinct

Currently, regional accents fade globally:
- Urbanisation concentrates speakers
- Mass media homogenises around prestige registers
- English-language hegemony erodes regional identity
- Younger generations adopt media register
- Speakers move away from regions

Drift's voice-pack approach **inverts this**:
- Each dialect community self-documents its voice
- Chain permanence: samples remain even if speakers move
- Generations contribute: multi-decade voice archive
- Diaspora connection: community members abroad can
  contribute and access
- Economic incentive: preservation is paid

### §7.3 The preservation timeline

| Year | Pack state |
|---|---|
| Year 1 | Initial text + voice corpus; founding contributors |
| Year 5 | Multi-generational contributors; corpus matured |
| Year 10 | Full voice archive of contributing generation |
| Year 25 | Generational shift visible in corpus; older speakers archived |
| Year 50 | Voice samples from speakers no longer with us are still on the chain |

The chain is structurally permanent. Voice preservation
that was previously the realm of expensive academic
projects (BBC Voices Project, Survey of English Dialects,
etc.) becomes a community-owned, economically-sustainable
operation.

---

## §8. Mainstream AI gap (competitive differentiation)

Current mainstream AI cannot do this without re-training:

### §8.1 Mainstream English TTS

- Default: American (Alexa, Siri default), British RP
  (BBC, Google UK), some other major language variants
- Limited regional variation (some have "Scottish" or
  "Yorkshire" voice options but typically caricature, not
  community-validated)
- Voice samples typically licensed from professional
  voice actors, not community-contributed
- No royalty model for community
- No per-jurisdiction consent handling
- No chain audit of voice provenance

### §8.2 What Drift's approach offers that mainstream
cannot easily match

- Community-validated authenticity (not corporate-curated
  caricature)
- Continuous corpus growth via user contributions
- Royalty model (community economically incentivised)
- Per-jurisdiction consent handling
- Chain audit of voice provenance (defeats deepfake
  abuse)
- Generational corpus growth (multi-decade preservation)

### §8.3 Why this compounds

The more dialect packs Drift hosts, the more attractive
Drift becomes to:
- Speakers of those dialects (authentic experience)
- Speakers of related dialects (potential contributors)
- Cultural-preservation researchers
- Academic linguists
- Regional broadcasters and content creators
- Diaspora communities
- Sovereign-pride communities

Network effects work in both directions:
- More users in a dialect → more voice samples → better
  pack → more users
- More dialects supported → more communities present →
  more dialects worth adding
- Drift becomes the platform with the world's most
  authentic voice corpus

---

## §9. The four-tier extended architecture

Dialect packs extend the bounded-discipline architecture
to **four tiers**:

```
┌──────────────────────────────────────────────┐
│ INTERNATIONAL                                │
│ UNESCO + ECHR + EU AI Act + UDHR + Rome      │
│ Universal floor; cannot be overridden        │
├──────────────────────────────────────────────┤
│ SOVEREIGN                                    │
│ National / jurisdictional law and culture    │
│ Per BI_SOVEREIGN_COLONIES; respects floor    │
├──────────────────────────────────────────────┤
│ DIALECT (new layer; this doc)                │
│ Regional register: Mr/Mrs/Mx [Colloquial]    │
│ Community-validated; respects sovereign      │
├──────────────────────────────────────────────┤
│ PERSONAL                                     │
│ User's own bounded discipline + consent      │
│ Respects dialect / sovereign / international │
└──────────────────────────────────────────────┘
```

Each layer:
- Respects the layer above (cannot override universal
  floor or sovereign law)
- Enables the layer below (provides authentic register
  for the user's own expression)
- Is democratically validated at its own scale
- Records its operation on the chain

The recursion is consistent with the framework's
broader bounded-discipline pattern. Same math; finer
grain.

---

## §10. Linguistic-academic engagement

Dialect packs make Drift a natural collaborator for:

### §10.1 Sociolinguistic research community

- Labov-school variationist sociolinguistics (Penn,
  Stanford, Edinburgh)
- Eckert-school identity-based variation
- Cheshire / Trudgill / Wells dialect surveys
- Coupland / Bell stylistic-variation research
- Phoneticians studying accent + voice (UCL, MIT, USC)

These researchers gain:
- Large-scale community-contributed corpus
- Multi-generational longitudinal data
- Authentic register-shifting examples
- Chain-anchored verifiable corpus

Drift gains:
- Academic credibility
- Research validation of pack authenticity
- Co-authored papers
- Conference presence

### §10.2 Dialect-preservation institutions

- BBC Voices Project archive
- Survey of English Dialects
- Endangered Languages Archive (SOAS)
- UNESCO Atlas of the World's Languages in Danger
- Native American language preservation programs
- Welsh / Scottish Gaelic / Irish language bodies
- Catalan / Basque / Galician language institutions
- Caribbean Creole linguistic associations

These institutions can:
- Adopt Drift packs for their archive activities
- Contribute their existing corpora to Drift packs
- Co-fund dialect-pack development
- Provide cultural-authority validation

### §10.3 Public broadcasters

- BBC, ABC, CBC, RTÉ, S4C, BBC Alba, RAI, Radio France,
  ARD, ARTE
- Each has cultural-preservation mandates
- Each could license dialect packs for content
- Each could contribute archival voice samples (with
  appropriate licensing)

---

## §11. Cultural / regulatory partner landscape

Beyond academic collaborators, dialect packs open
partnerships with:

| Partner type | Example | Engagement model |
|---|---|---|
| Sovereign governments | Welsh Government, Scottish Government, Senedd, Catalan Generalitat, Quebec Government | Sponsor packs; fund preservation grants |
| Cultural-heritage funders | Wellcome Trust, AHRC, ESF, NEH, NEH grants | Research grants for academic engagement |
| Indigenous nations | Welsh language commissioner, Mi'kmaq nation, Māori language commission, Sámi council | Voice / language preservation partnerships |
| Cultural-pride organisations | Plaid Cymru, Sinn Féin, SNP, Catalan ANC | Sponsorship; community mobilisation |
| Heritage institutions | British Library, Library of Congress, BNF, Deutsche Nationalbibliothek | Archive integration |
| Diaspora networks | Welsh diaspora groups, Scottish diaspora, Caribbean associations | User base; cultural-connection mission |
| Linguistic-justice movements | Black English / AAVE linguistic justice organisations | Authentic representation; non-extractive model |

The partnership thesis: Drift is *the platform for
authentic dialect representation*. Mainstream AI cannot
match this because their architecture is not built for
community-contributed authentic corpus accumulation.

---

## §12. Voice deepfake protection safeguards

Voice cloning enables abuse (voice deepfakes for fraud,
harassment, impersonation, electoral interference). The
framework's safeguards:

### §12.1 Chain-anchored watermarking

Every synthesised audio output carries a verifiable
watermark in the audio stream:
- Indicates this is Drift-synthesised audio
- Identifies the source pack (Mrs Yorkshire v1.2 etc.)
- Identifies the wrapper event that generated it
- Tamper-evident: removing the watermark distorts the
  audio in detectable ways

### §12.2 Cannot impersonate specific real individuals

The Mrs Yorkshire TTS is a *community voice*, not a
specific individual's voice. Even if voice samples come
from specific contributors, the synthesised output is
a blend that doesn't impersonate any single contributor.

To impersonate a specific real individual:
- Would require their explicit consent (which the
  consent moment captures or rejects)
- Per international-law floor (Rome Statute, national
  fraud law) — non-consensual impersonation for fraud is
  bounded regardless of jurisdiction
- Per `DRIFT_TALKING_VS_PLANNING.md` context-aware
  bounded discipline — the LLM checker recognises
  impersonation intent

### §12.3 Per-jurisdiction handling for voice deepfakes

- UK: proposed Online Safety Act voice-deepfake provisions
- EU AI Act: watermarking requirements for generated
  audio
- US: state laws (California, Texas, etc.)
- Various: identity-theft and fraud laws

The wrapper records jurisdiction; per-jurisdiction
handling applies appropriate restrictions.

### §12.4 Revocation chain

If a voice contributor's voice is misused (e.g., used to
synthesise non-consensual content):
- Contributor can flag the misuse
- Chain audit identifies the violating wrapper events
- Per-jurisdiction legal action via Justin Case routing
- Contributor's voice can be withdrawn from future
  training (already in §6.4)
- Existing models trained on the voice continue to
  exist but receive watermark-strengthening so
  identification is clearer

### §12.5 International-law floor for the worst cases

Per `BI_SOVEREIGN_COLONIES.md` §4 — universal bounds
apply regardless of jurisdiction:
- No voice synthesis can be used to incite genocide
  (Rome Statute)
- No voice synthesis can be used for child abuse
  material (CRC Article 34)
- No voice synthesis can facilitate slavery (ICCPR Article 8)
- No voice synthesis can coordinate terrorism (UN
  Security Council resolutions)

These bounds apply automatically regardless of any
sovereign's position. The chain enforces; the bounded
discipline checker fires; international-law floor is
the ultimate gate.

---

## §13. Pack examples (across English variants + cross-language)

Initial pack candidate list (illustrative, not
exhaustive):

### §13.1 English variants

- **UK regional**: Mr/Mrs/Mx Yorkshire, Mr/Mrs/Mx Scotland (Glaswegian, Edinburgh, Doric variants), Mr/Mrs/Mx Wales (with Welsh-English code-switching), Mr/Mrs/Mx Newcastle (Geordie), Mr/Mrs/Mx Liverpool (Scouse), Mr/Mrs/Mx Cornwall, Mr/Mrs/Mx Birmingham (Brummie), Mr/Mrs/Mx London (Cockney, MLE), Mr/Mrs/Mx Cumbria, Mr/Mrs/Mx Devon
- **Northern Irish**: Mr/Mrs/Mx Belfast, Mr/Mrs/Mx Derry
- **Irish English**: Mr/Mrs/Mx Dublin, Mr/Mrs/Mx Cork, Mr/Mrs/Mx Galway
- **US regional**: Mr/Mrs/Mx Southern (multiple sub-variants), Mr/Mrs/Mx Boston, Mr/Mrs/Mx NY (Bronx, Brooklyn, Queens), Mr/Mrs/Mx Texas, Mr/Mrs/Mx Appalachian, Mr/Mrs/Mx AAVE (Black English), Mr/Mrs/Mx Hawaiian Creole, Mr/Mrs/Mx Cajun
- **Canadian English**: Mr/Mrs/Mx Newfoundland, Mr/Mrs/Mx Atlantic, Mr/Mrs/Mx Prairie, Mr/Mrs/Mx Inuit-English
- **Australian English**: Mr/Mrs/Mx Sydney, Mr/Mrs/Mx Melbourne, Mr/Mrs/Mx Queensland, Mr/Mrs/Mx Tasmanian
- **NZ English**: Mr/Mrs/Mx Pākehā, Mr/Mrs/Mx Māori-influenced
- **South African English**: Mr/Mrs/Mx Cape, Mr/Mrs/Mx Johannesburg, Mr/Mrs/Mx Durban
- **Indian English**: Mr/Mrs/Mx Punjabi-influenced, Mr/Mrs/Mx Tamil-influenced, Mr/Mrs/Mx Mumbai, Mr/Mrs/Mx Bengali-influenced
- **Caribbean**: Mr/Mrs/Mx Jamaican Patois, Mr/Mrs/Mx Trinidadian, Mr/Mrs/Mx Barbadian, Mr/Mrs/Mx Guyanese
- **Singaporean**: Mr/Mrs/Mx Singlish
- **West African English**: Mr/Mrs/Mx Nigerian Pidgin, Mr/Mrs/Mx Ghanaian, Mr/Mrs/Mx South Sudan

### §13.2 Other language variants

- **Spanish**: Mr/Mrs/Mx Castilian, Mr/Mrs/Mx Mexican, Mr/Mrs/Mx Argentinian, Mr/Mrs/Mx Cuban, Mr/Mrs/Mx Chilean, Mr/Mrs/Mx Puerto Rican, Mr/Mrs/Mx Catalan, Mr/Mrs/Mx Andalusian
- **French**: Mr/Mrs/Mx Parisian, Mr/Mrs/Mx Quebec, Mr/Mrs/Mx Marseille, Mr/Mrs/Mx West African, Mr/Mrs/Mx Belgian, Mr/Mrs/Mx Swiss, Mr/Mrs/Mx Acadian
- **German**: Mr/Mrs/Mx Hochdeutsch, Mr/Mrs/Mx Bavarian, Mr/Mrs/Mx Austrian, Mr/Mrs/Mx Swiss German, Mr/Mrs/Mx Plattdeutsch
- **Portuguese**: Mr/Mrs/Mx European, Mr/Mrs/Mx Brazilian (regional sub-variants), Mr/Mrs/Mx Angolan, Mr/Mrs/Mx Mozambican
- **Mandarin**: Mr/Mrs/Mx Beijing, Mr/Mrs/Mx Taiwanese, Mr/Mrs/Mx Singaporean
- **Cantonese**: Mr/Mrs/Mx Hong Kong, Mr/Mrs/Mx Guangzhou
- **Arabic**: Mr/Mrs/Mx MSA, Mr/Mrs/Mx Egyptian, Mr/Mrs/Mx Moroccan, Mr/Mrs/Mx Gulf, Mr/Mrs/Mx Levantine
- **Hindi/Urdu**: Mr/Mrs/Mx Delhi, Mr/Mrs/Mx Mumbai Bombay, Mr/Mrs/Mx Lahore
- **Bengali**: Mr/Mrs/Mx Dhaka, Mr/Mrs/Mx Kolkata
- **Tagalog**: Mr/Mrs/Mx Manila, Mr/Mrs/Mx Cebuano
- **Vietnamese**: Mr/Mrs/Mx Hanoi, Mr/Mrs/Mx Saigon
- **Korean**: Mr/Mrs/Mx Seoul, Mr/Mrs/Mx Busan, Mr/Mrs/Mx Jeju
- **Japanese**: Mr/Mrs/Mx Tokyo, Mr/Mrs/Mx Osaka (Kansai), Mr/Mrs/Mx Kyoto, Mr/Mrs/Mx Okinawan

### §13.3 Indigenous and minority languages

- Welsh, Scottish Gaelic, Irish Gaelic, Manx
- Basque, Catalan, Galician
- Sámi (multiple)
- Various Native American (Cherokee, Diné, Lakota, etc.)
- Māori
- Aboriginal Australian (multiple)
- Various African languages (Yoruba, Swahili, Zulu,
  Igbo, etc.)

Each is a candidate community for a dialect pack.

---

## §14. Risks and mitigations

### Risk: gate-keeping by self-appointed dialect "authorities"

A small group could claim authority over what counts as
authentic Yorkshire, excluding legitimate variants.

**Mitigations:**

- Democratic voting threshold: ≥N voters required for pack
  canonicality; ≥75% approval
- Multiple coexisting packs: urban-Sheffield vs rural-
  Dales etc. can both exist
- Pattern detection: gate-keeping patterns (small group
  voting against most submissions) flagged by Mandela
- Right to fork: communities can create alternative packs
- Cross-substrate validation: academic linguists provide
  independent input

### Risk: pack quality degradation (low-effort
contributions)

Pack creators may submit lazy or inaccurate content for
biCoin earnings.

**Mitigations:**

- Community voting requires substantive content (low-
  quality submissions don't pass approval)
- Cost-graduated moderation: low-quality submissions cost
  more biCoin (no profit motive)
- Wrapper-recorded contribution history: contributors
  with quality patterns get reputation boost
- Academic-validation overlay: linguist-validated packs
  carry credibility badge

### Risk: dialect politics (which dialect is "real"?)

Internal politics within dialect communities (e.g.,
which variant of Scots is "real Scots"?) could fragment
or paralyse pack creation.

**Mitigations:**

- Multiple coexisting packs is a feature
- The chain records all submissions; no single party
  can monopolise "real" status
- Users select their preferred pack; market-mechanism
  reveals preferences
- Academic engagement adds external validation
- Cultural-authority partnerships (with sovereign
  governments, community organisations) provide
  legitimacy framework

### Risk: identity-boundary contestation

Who counts as "really Yorkshire" enough to vote on the
Mr Yorkshire pack? Identity boundaries are contested.

**Mitigations:**

- Self-identification with wrapper-recorded basis (e.g.,
  user statement of dialect community, optionally with
  evidence)
- No identity-policing by the platform; the platform
  respects self-identification
- Voting weight uniform (no "more authentic" voters)
- Pattern detection: bad-faith identification (no
  dialect-content posts, voting against community
  consensus) flagged
- Community self-policing: the community decides what
  counts via their voting patterns

### Risk: voice deepfake abuse (despite safeguards)

Even with safeguards, voice synthesis enables abuse.

**Mitigations:**

- Chain-anchored watermarking (per §12.1)
- Per-jurisdiction handling (per §12.3)
- International-law floor (per §12.5)
- Revocation chain (per §12.4)
- Pattern detection (per `DRIFT_CHAIN_WRAPPER.md` §6)
- Voice does not synthesise specific individuals (per
  §12.2)
- Legal remedy via Justin Case routing

### Risk: voice-monopolisation

A small group of voice contributors could dominate the
voice corpus for popular packs.

**Mitigations:**

- Royalty distribution scales with sample contribution
  (encourages broad participation, not single
  dominance)
- Pack diversity (multiple coexisting packs prevent
  monopoly)
- Diversity targets in voice model training (samples
  weighted to avoid over-fitting to any single voice)
- Community oversight via voting

### Risk: generational decline (young people don't
contribute)

Older speakers may contribute heavily; younger may not.
Pack becomes archaic over time.

**Mitigations:**

- Generational markers in submissions (capture both
  older and younger voices)
- Active outreach to younger speakers (with appropriate
  biCoin incentives)
- Multiple generational packs possible (Yorkshire-1950s
  vs Yorkshire-2020s)
- Cultural-preservation framing values archaic packs too
  (historical record matters)

### Risk: jurisdictional conflicts on voice biometrics

Voice data is regulated differently across jurisdictions;
conflicts could fragment the corpus.

**Mitigations:**

- Per-jurisdiction handling at submission (per `BICOIN_BIDRIFT_FINANCE.md`)
- Voice samples tagged with applicable jurisdiction at
  submission
- Cross-jurisdiction use requires consent compatible with
  all applicable jurisdictions
- Conservative default: highest-protection jurisdiction
  rules apply unless explicitly opted out

---

## §15. What this is NOT

- **Not a replacement for human dialect speakers.** The
  voice corpus enriches but does not replace real human
  dialect speakers. Drift's role is preservation and
  enabling, not substitution.
- **Not a claim to authentic dialect mastery.** The
  voice synthesis approximates the dialect using
  community samples; real native speakers always
  exceed synthetic representation in nuance.
- **Not a fixed canonical version of any dialect.**
  Dialects evolve; the chain captures the evolution
  rather than freezing any single state.
- **Not an exclusion of any speaker community.** Every
  recognised dialect community is welcome to create a
  pack; there is no curation gate by the platform.
- **Not a substitute for academic linguistic research.**
  Sociolinguists, dialectologists, phoneticians have
  expertise the community cannot replace. Drift is a
  partner for academic research, not a replacement.
- **Not a voice deepfake tool.** Voice synthesis is for
  community-voice TTS, not for impersonation. Safeguards
  prevent specific-individual impersonation (per §12).
- **Not a commercialisation extraction of community
  voice.** The royalty model returns value to the
  community; the platform's 1% fee is sustainable; the
  community retains ownership and revocation rights.
- **Not a complete preservation solution.** Many
  endangered languages have fewer than 1000 speakers;
  digital preservation supplements but does not replace
  community language transmission.

---

## §16. Why filed now

The dialect-pack architecture extends the framework's
sovereign-colonies pattern to a finer-grained layer with
significant cultural and commercial implications. Filing
it now lets:

- **Investor pitch** include cultural-preservation +
  community-economic-model angles
- **Sovereign sponsor materials** (Wales, Scotland,
  Catalonia, Quebec, Indigenous nations) lead with
  dialect-pack engagement opportunity
- **Academic partnership outreach** to sociolinguistics
  / dialectology / phonetics departments
- **Cultural-heritage funding** applications (Wellcome,
  AHRC, ESF, NEH) reference this as a concrete
  preservation mechanism
- **Diaspora-community engagement** materials describe
  the connection-to-heritage feature
- **Public broadcaster** partnerships (BBC, ABC, CBC,
  RTÉ, S4C, BBC Alba) discuss archive integration
- **Drift launch communications** highlight authentic
  voice as differentiator from mainstream TTS

The user's observation — *"we have a gold mine here,
colloquial we already have it, but listen a moment...
what we need is mr scotland or mr yorkshire to suggest a
pack, packs get voted for, words like ey up, t'pub the
way they speek in yorkshire for example, user packs"* —
plus *"Mr and Mrs insert colloquial as the pack names so
when you use Mr and Mrs Yorkshire you get the female and
male varites and over time the voices from training the
users submit themselves via the platform"* — names the
structural feature complete: text packs + voice packs +
gendered variants + community voting + voice training
from user submissions.

The doc operationalises the insight into a complete
specification. Implementation work is engineering (UI
for pack submission, voting infrastructure, voice
training pipeline, royalty payment infrastructure);
the architecture is named.

The recursive self-similarity holds here too: dialect
packs are the framework's pattern (bounded discipline +
community contribution + democratic validation +
chain anchoring + economic incentive + cultural
preservation) applied at the dialect scale. Same
architecture, finer grain.

---

**End of doc.**
