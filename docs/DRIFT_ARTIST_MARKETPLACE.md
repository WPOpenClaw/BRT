# Drift — Artist Marketplace (creator economy + multi-media packs + IP-anchored royalties)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Names the
> **user-content artist marketplace** that extends the
> collectible-packs mechanism in `DRIFT_MICRO_ECONOMY.md`
> from platform-commissioned content to community-
> contributed creator economy. Users (artists) submit
> packs of visual emojis, animated emotes, sound packs,
> stickers, GIFs, music snippets, voice clips, etc.
> Community votes on submissions (≥75% approval from ≥N
> voters per category). Approved packs enter the
> marketplace. Every sale produces royalty split:
> **70% artist / 20% platform / 10% community curators**.
> Artist rights anchored to verbatim international IP law
> (Berne Convention, WIPO Copyright Treaty, WPPT, TRIPS,
> per-jurisdiction copyright) via the framework's
> regulatory-native architecture. Sound + voice packs
> inherit the consent + watermarking safeguards from
> dialect packs. Flows naturally into biIP infrastructure
> for prior-art anchoring + plagiarism detection +
> derivative-attribution tracking. Composes with
> `docs/DRIFT_MICRO_ECONOMY.md` (extends §6 on packs),
> `docs/DRIFT_DIALECT_PACKS.md` (same voting mechanism +
> voice safeguards), `docs/DRIFT_ACHIEVEMENTS_AND_REWARDS.md`
> (new artist achievement category),
> `docs/BI_REGULATORY_NATIVE.md` (IP-law anchoring),
> `docs/BI_SOVEREIGN_COLONIES.md` (per-jurisdiction
> handling), `docs/DRIFT_CHAIN_WRAPPER.md` (audit trail).
> **License:** MIT.

---

## §1. The structural insight

`DRIFT_MICRO_ECONOMY.md` §6 introduced collectible packs
purchased by users, with platform-commissioned artists
producing pack content (one-time commission ~£100-£500
per pack). This was the initial design.

The user's insight extends this fundamentally:

- Artists are **users**, not platform-commissioned
  contractors
- Packs are **community-contributed**, not platform-curated
- Submissions are **democratically validated** by community
  voting (same mechanism as dialect packs)
- Artists earn **ongoing royalties** per pack sale, not
  one-time commissions
- Pack types extend beyond visual emojis: **sounds, emotes,
  stickers, GIFs, music snippets, voice clips**

This transforms Drift from a platform-with-commissioned-
content into a **creator marketplace** with structurally
sustainable artist economics + community curation +
international IP-law-anchored rights.

The result: Drift hosts the world's most diverse
collection of community-contributed cultural content,
with artists earning real income, communities curating
their own representation, and IP rights legally
defensible at the international-law floor.

---

## §2. Pack types (multi-media creator content)

Artists can submit any of these pack types:

| Pack type | Examples | Typical pack contents |
|---|---|---|
| **Visual emojis** | Yorkshire rose, Welsh dragon, festival flowers, regional landmarks | 10-25 unique static images |
| **Animated emotes** | Bouncy "ey up" wave, Scottish bagpipe flourish, Diwali fireworks, Pride rainbow swirl | 10-20 short animated loops |
| **Sound packs** | "Ka-ching" tipping, regional folk snippets, "Ey up" greeting, applause, drum rolls | 10-30 audio clips (1-5 seconds each) |
| **Sticker packs** | Larger images for chat / posts; regional cartoons; cultural icons | 20-50 unique larger images |
| **GIFs** | Animated cultural moments; regional celebrations; bridge-building gestures | 10-30 short animated sequences |
| **Music snippets** | 5-15 second audio for celebrations; birthday tunes; cultural music intros | 5-20 music clips |
| **Voice clips** | Pre-recorded greetings in dialect; multilingual celebratory phrases; cultural blessings | 10-50 voice samples |
| **Mixed packs** | Combinations of the above; thematic experiences | Variable |

The architecture handles all media types through
chain-anchored storage + appropriate provenance metadata
+ per-jurisdiction handling (sounds and voice trigger
biometric/consent safeguards per `DRIFT_DIALECT_PACKS.md`).

### §2.1 Pack metadata structure

```
ChainEntry {
  pack_sha: bytes
  artist_sha: bytes                    # pseudonymous artist identifier
  pack_name: str                       # "Mrs Yorkshire Sound Pack"
  pack_category: enum                  # emoji / emote / sound / sticker / GIF / music / voice / mixed
  pack_description: str
  pack_price: int                      # in biCent
  pack_contents: list[ContentItem]
  ip_anchor: IPAnchor {
    copyright_claim: str               # "© 2026 [Artist] under Berne Convention"
    jurisdiction_filing: str           # "UK CDPA 1988, US Copyright Act 1976, etc."
    creation_timestamp: UTC            # provenance anchor
    derivative_of: list[bytes] | None  # if remix; original pack SHAs
  }
  submission_timestamp: UTC
  approval_state: enum                 # submitted / voting / approved / rejected / revised
}
```

The chain entry IS the IP filing. Prior-art anchoring is
automatic.

---

## §3. Submission and voting mechanics

### §3.1 Submission flow

1. **Artist creates content**: emojis, sounds, emotes, etc.
2. **Artist drafts pack metadata**: name, category, price, description, contents
3. **Artist submits to marketplace**: pack enters "voting" state
4. **Submission cost**: small biCoin fee (1 biCoin = £0.10) to discourage spam; refunded if approved
5. **Community voting period**: 7-14 days (calibrated per category)
6. **Voting eligibility**: users with relevant context (e.g., Yorkshire users for Yorkshire packs, music-pack reviewers for music packs)
7. **Voting threshold**: ≥75% approval from ≥N voters (N scales with pack category and community size)

### §3.2 Voting criteria (community-driven)

Voters evaluate on:
- **Quality**: is the content well-made?
- **Authenticity**: does it represent the claimed community/culture authentically?
- **Originality**: is it the artist's own work (not stolen)?
- **Fit**: does it fit the proposed pack category and price?
- **Cultural sensitivity**: does it respect the community it represents?
- **Bounded discipline**: does it pass the three gates (no triumphalism, no aggression, no hedge issues for any text descriptions)?

### §3.3 Approval outcomes

- **Approved (≥75% yes)**: pack enters marketplace; artist refunded submission fee + earns first-approval biCoin bonus
- **Revisions requested (33-75% yes)**: artist receives community feedback; can revise and resubmit within 30 days
- **Rejected (<33% yes)**: pack does not enter marketplace; artist can resubmit a new version after 90-day cooldown
- **Withdrawn**: artist can withdraw submission anytime

### §3.4 Voter participation incentives

Curators (voters) earn small biCent for participation:
- 0.5 biCent per substantive vote (with comment)
- 1 biCent per vote on contested submissions
- Additional biCoin if community curators score correlates with eventual market success (good curators are themselves rewarded)

This makes community curation sustainable; voters
participate because participation has value, both
intrinsic and economic.

### §3.5 Continuous curation

Even after approval, packs can be:
- **Reported** by users (quality / IP / cultural issues)
- **Re-reviewed** by community curators
- **Withdrawn** by the platform if issues confirmed
- **Updated** by artist (new versions with chain-recorded version history)
- **Forked** by other artists (derivative packs with attribution chain)

The chain captures the full lifecycle.

---

## §4. Royalty split (70/20/10)

Every pack sale produces a royalty distribution:

| Recipient | Share | Rationale |
|---|---|---|
| **Artist** | 70% | Creator gets majority; sustainable income |
| **Platform** | 20% | Operations, infrastructure, payment processing, IP enforcement (Justin Case routing) |
| **Community curators** | 10% | Voters who approved the pack get a share; rewards quality curation |

### §4.1 Why these specific percentages

- **70% artist**: comparable to App Store (70%), better than Spotify (~58%), better than Patreon (88% but with payment processing fees that bring it down)
- **20% platform**: covers operations + IP enforcement + payment processing (much less than typical platform takes; e.g., Amazon takes 30-50% for similar marketplaces)
- **10% community curators**: rewards democratic curation; sustainable voter participation

### §4.2 Distribution mechanics

Each pack sale triggers a wrapper event:

```
WrapperEvent {
  event_type: "pack_sale"
  payload: {
    pack_sha: bytes
    buyer_sha: bytes
    sale_price_biCent: int
    artist_sha: bytes
    artist_payment_biCent: int        # 70% of sale_price
    platform_payment_biCent: int      # 20%
    curator_payments: list[(curator_sha, biCent)]  # 10% split across approving curators
    timestamp: UTC
  }
}
```

Distribution is automatic:
- Artist's biCoin balance updates instantly
- Platform's biCoin balance updates instantly
- Curator balances update instantly
- All transactions chain-anchored

### §4.3 Per-jurisdiction handling

Royalty payments respect per-jurisdiction tax handling
(per `BICOIN_BIDRIFT_FINANCE.md`):
- Artists in different jurisdictions get appropriate tax treatment
- VAT / GST applied where applicable
- Income reporting available
- KYC required for high-volume artists (for cashout / tax compliance)

### §4.4 Patron / subscription support

Artists can also accept patron support:
- Monthly recurring biCoin gifts from fans
- Tier-based patron access (some packs exclusive to patrons)
- Cross-jurisdiction patron support flows
- Lower platform fee for patron subscriptions (5% vs 20% pack sale)

---

## §5. IP-law anchoring (Berne + WIPO + per-jurisdiction)

Artist rights anchored to verbatim international IP law
via the framework's regulatory-native architecture (per
`BI_REGULATORY_NATIVE.md`).

### §5.1 International IP framework

Anchored to:
- **Berne Convention (1886)** — copyright protection across signatory nations
- **WIPO Copyright Treaty (1996)** — digital rights framework
- **WPPT (1996)** — performances and phonograms (relevant for sounds/voice)
- **TRIPS Agreement** — IP enforcement standards
- **Rome Convention (1961)** — performers, producers of phonograms, broadcasting organisations

These are chain-anchored verbatim in their original
languages (per `BI_REGULATORY_NATIVE.md` §3).

### §5.2 Per-jurisdiction copyright law

Inherited per-jurisdiction:
- **UK**: Copyright Designs and Patents Act 1988
- **US**: Copyright Act 1976; DMCA 1998
- **EU**: InfoSoc Directive 2001/29/EC; DSM Directive 2019/790
- **China**: Copyright Law of the PRC
- **India**: Copyright Act 1957
- **Japan**: Copyright Act
- **Per-sovereign**: each colony's applicable copyright law

The chain entry for each pack records:
- The creation timestamp (prior-art anchor)
- The applicable jurisdictions (where the artist resides + where they assert rights)
- The cited law (chain-anchored verbatim)
- The artist's contact mechanism (for licensing inquiries)

### §5.3 What this means practically

When a pack sale generates royalties:
- The royalty flows under public international IP law
- If a dispute arises (e.g., "this pack copies my work"), the chain history is the evidence
- Courts can reference the same chain-anchored law
- Platform doesn't claim royalty interpretation discretion
- Per-jurisdiction enforcement (per Justin Case legal routing) handles disputes

When a derivative work is created:
- Original pack's SHA is recorded as `derivative_of`
- Attribution chain is preserved
- Royalty-sharing models can be negotiated (e.g., remix gets 50% royalty, original artist gets 50%)
- Berne Convention's "derivative work" definitions apply

When plagiarism is detected:
- biIP's prior-art anchoring (per §6) flags the issue
- Community report flow
- Mandela-routed legal review
- Per-jurisdiction copyright enforcement

The chain is the IP infrastructure.

---

## §6. Connection to biIP infrastructure

Per `CLAUDE.md` ("biIP / biCoin / biPay" specialised
infrastructure), the framework has biIP for intellectual
property management. Artist pack royalties flow naturally
into biIP:

### §6.1 Pack submission = prior-art anchoring

When an artist submits a pack:
- Chain records authorship + creation timestamp
- This is publishing under prior-art principles
- Patent / copyright claims dated from this moment
- Subsequent claims to similar work are second-mover

### §6.2 Pack registration = copyright filing

- The chain entry IS the registration record
- Equivalent to (or supplementary to) national copyright office filings
- Per-jurisdiction validity (some jurisdictions recognise chain anchoring; others may require formal filing — biIP handles the cross-jurisdiction bridging)

### §6.3 Royalty distribution = biIP-mediated

- biIP infrastructure handles the cross-jurisdiction royalty flows
- Tax reporting automated per jurisdiction
- Royalty-collection-society relationships managed (PRS for Music, ASCAP, GEMA, etc. for sound/music packs)

### §6.4 Derivative tracking

- Pack derivatives (remixes, adaptations) recorded with attribution chain
- Original artist's permission required (per Berne Article 12)
- Permission can be expressed via:
  - Explicit license terms (CC-BY, CC-BY-SA, etc.)
  - Direct negotiation through biIP
  - Open-source-style licensing where artist chooses
- biIP enforces the license terms via chain

### §6.5 Plagiarism detection

- biIP can scan submissions for similarity to existing chain entries
- Visual + audio + text similarity matching
- Suspected plagiarism flagged before community voting
- Reduces voter burden + protects artists' work

biIP is the IP-infrastructure layer; the artist
marketplace is one of its user-facing products.

---

## §7. Artist achievements

Extending `DRIFT_ACHIEVEMENTS_AND_REWARDS.md` §5 with
artist category:

### §7.1 Submission achievements

- **First Pack Approved**: 50 biCoin + Pack Artist badge
- **Successive Submissions**: 5 packs approved → 100 biCoin
- **Multi-disciplinary**: packs in 3+ categories → 100 biCoin + Multi-disciplinary badge

### §7.2 Sales achievements

- **First Sale**: 10 biCoin + First Sale badge
- **Bestseller**: pack sells 100+ copies → 100 biCoin + Bestseller badge
- **Hit Maker**: pack sells 1,000+ copies → 500 biCoin + Hit Maker badge
- **Anchor Artist**: lifetime sales > 10,000 → 2,000 biCoin + Anchor Artist badge

### §7.3 Cultural achievements

- **Cultural Pioneer**: first pack in a new cultural category → 200 biCoin + Pioneer badge
- **Heritage Artist**: pack endorsed by sovereign cultural body → sovereign-endorsement badge
- **Diaspora Bridge**: packs serving diaspora community of specific culture → recognition + biCoin
- **Generational Artist**: packs spanning 5+ years on Drift → Generational badge + collector edition

### §7.4 Curator achievements

- **Community Curator**: voted on 100+ pack submissions → 100 biCoin + Curator badge
- **Sharp Eye**: curator score correlates with eventual market success → bonus biCoin
- **Quality Guardian**: flagged plagiarism that was confirmed → 50 biCoin + Quality Guardian badge

### §7.5 Patron achievements

- **First Patron**: first monthly recurring gift to an artist → 5 biCoin + Patron badge
- **Sustaining Patron**: 12 months of patron support → 50 biCoin
- **Patron of the Year**: nominated by an artist → 100 biCoin

---

## §8. Cross-jurisdiction royalty handling

Artist royalties flow across jurisdictions:

### §8.1 Artist residency

- Artist registers their primary jurisdiction (where they pay tax)
- biIP records this; per-jurisdiction handling per `BICOIN_BIDRIFT_FINANCE.md`
- Tax forms generated per jurisdiction (UK self-assessment, US 1099, EU equivalents, etc.)

### §8.2 Buyer-jurisdiction VAT

- VAT / GST collected from buyer at point of sale
- Per-jurisdiction VAT rates applied (UK 20%, EU varies by country, US sales tax, etc.)
- Platform handles VAT remittance to relevant tax authorities
- Artist's payment is post-VAT

### §8.3 Cross-border tax treaty handling

- Artists in countries with bilateral tax treaties (e.g., UK-US) have appropriate withholding
- Justin Case (legal routing) maintains per-jurisdiction tax treaty tables
- Artist receives net payment + withholding documentation

### §8.4 KYC for high-volume artists

- Artists earning >£5,000/year (or jurisdiction equivalent) require KYC
- Real-identity verification (per Mandela / per-jurisdiction handling)
- Required for cashout privileges
- Per-jurisdiction AML compliance

### §8.5 Royalty collection society interfaces

For music / sound packs that may have collection-society
implications:
- biIP can register packs with relevant societies (PRS for Music UK, ASCAP/BMI US, GEMA Germany, etc.)
- Optional — artists choose
- Useful for traditional broadcast / public performance scenarios beyond Drift

---

## §9. Sound + voice provenance safeguards

Sound and voice packs inherit the safeguards from
`DRIFT_DIALECT_PACKS.md` §6 + §12:

### §9.1 Explicit consent for voice contributions

Voice packs require:
- Artist explicitly recording voice samples (not extracted from other recordings)
- If using other voice talent, consent of voice talent required
- Wrapper records consent chain
- Artist asserts they have rights to all voice content

### §9.2 No impersonation of real individuals

- Voice packs cannot impersonate specific real individuals without consent
- Even with permission of voice talent, packs are pseudonymously attributed
- Cannot synthesise voices of public figures without explicit licensing

### §9.3 Watermarking for audio packs

- Chain-anchored watermarks in audio
- Identifies pack + artist + sale event
- Tamper-evident
- Defeats voice-deepfake misuse

### §9.4 Per-jurisdiction handling

- GDPR Article 9 for EU voice biometric data
- BIPA for Illinois biometric privacy
- Per-jurisdiction music rights (broadcast vs synchronisation vs mechanical)

### §9.5 Right to revoke

- Voice contributors can revoke consent
- Future sales of packs containing revoked voice samples halted
- Refund flow for buyers (chain-recorded; biCent returned)
- Existing buyers retain their copies (pre-revocation; protected by Berne first-sale doctrine in many jurisdictions)

---

## §10. Marketplace UX

The artist marketplace user experience:

### §10.1 For artists (creators)

- **Submission interface**: drag-and-drop content; metadata form; preview generation
- **Pricing suggestions**: based on category + complexity + market history
- **Voting status**: real-time view of community voting progress
- **Earnings dashboard**: real-time biCoin earnings + sales history + curator-bonus payouts
- **Tax reporting**: per-jurisdiction tax summary; year-end reports
- **Pack management**: update versions; respond to community feedback; manage derivatives
- **Promotion tools**: optional promoted listings (small biCoin fee for marketplace placement)

### §10.2 For buyers (collectors)

- **Marketplace browse**: by category, region, popularity, rarity, recency
- **Search**: by artist, theme, keyword
- **Wishlist**: track packs for later purchase
- **Recommendations**: based on owned packs + region + community connections (algorithm transparent; user can disable)
- **Preview**: try emojis / hear sounds before buying
- **Purchase**: one-click with biCoin balance display
- **Collection**: view owned packs; achievements towards Tax Collector / Curator / Pack Master

### §10.3 For curators (voters)

- **Submission queue**: packs awaiting review; per-category filtering
- **Voting interface**: quality assessment + cultural sensitivity check + originality flag
- **Voter dashboard**: contribution history + curator-bonus earnings + Sharp Eye progress
- **Community feedback**: receive thanks from artists whose packs they approved + community-recognition

### §10.4 For sovereign / institutional sponsors

- **Sponsorship interface**: sponsor specific pack categories (St David's Day pack sponsored by Welsh Government, etc.)
- **Cultural authentication**: endorse packs that meet cultural authenticity standards
- **Revenue sharing**: receive a portion of sponsored-pack sales (returned to cultural fund)
- **Per-jurisdiction transparency**: chain-recorded sponsorship; auditable

---

## §11. Composition with other docs

| Doc | How artist marketplace composes |
|---|---|
| `DRIFT_MICRO_ECONOMY.md` | Extends §6 (collectible packs) to community-contributed; royalty model |
| `DRIFT_DIALECT_PACKS.md` | Same democratic voting mechanism; same voice provenance safeguards |
| `DRIFT_ACHIEVEMENTS_AND_REWARDS.md` | New artist achievement category (§7) |
| `BI_REGULATORY_NATIVE.md` | IP-law anchoring (Berne, WIPO, TRIPS, per-jurisdiction copyright) |
| `BI_SOVEREIGN_COLONIES.md` | Per-jurisdiction handling; sovereign-sponsored events |
| `DRIFT_CHAIN_WRAPPER.md` | Wrapper records every submission, vote, sale, royalty |
| `BICOIN_BIDRIFT_FINANCE.md` | Per-jurisdiction royalty payment + tax handling |
| `DRIFT_BOUNDED_TOKEN_ECONOMY.md` | 1% platform transaction fee; cost-graduated for flagged content |
| `BI_TOKEN_COST_ECONOMICS.md` | Revenue-flow economics; artist marketplace adds revenue stream |
| `BI_HONEST_RLHF.md` | Democratic anchoring of community curation |
| `BI_COMPLIANCE_MODELS.md` | Per-sector compliance variants (e.g., music industry compliance for music packs) |
| Future `BIIP_ARCHITECTURE.md` | The IP-infrastructure layer this builds on |

---

## §12. Risks and mitigations

### Risk: plagiarism / IP infringement

Artist submits content stolen from another creator.

**Mitigations:**
- biIP plagiarism detection (visual + audio + text similarity)
- Community report flow
- Pre-approval AI scan against existing chain entries
- Per-jurisdiction copyright enforcement via Justin Case routing
- Pack withdrawn if plagiarism confirmed; offending artist sanctioned
- Damages paid via biCoin restitution flow (per `DRIFT_EVIDENCE_AND_RESTITUTION.md`)

### Risk: deepfake voice misuse

Voice pack used to impersonate someone without consent.

**Mitigations:**
- Watermarking in all audio
- Consent verification for all voice content
- Per-jurisdiction deepfake law handling (UK Online Safety Act, EU AI Act, etc.)
- Right to revoke voice consent
- Per `DRIFT_DIALECT_PACKS.md` §12 voice deepfake safeguards apply

### Risk: cultural appropriation concerns

Artist from outside a culture creates packs claiming to represent that culture.

**Mitigations:**
- Community voting validates authenticity (voters with relevant context required)
- Sovereign cultural body endorsement available
- Per-region voting (e.g., Yorkshire pack requires Yorkshire voters)
- Pattern detection flags suspicious authenticity claims
- Disputed packs go to extended community review
- Self-identification policed by community, not platform

### Risk: royalty fraud

Artist attempts to inflate own sales (buying own packs).

**Mitigations:**
- Pattern detection on suspicious purchase patterns
- KYC for high-volume artists
- Per-jurisdiction AML compliance
- Buy-from-self transactions excluded from royalty calculation
- Wrapper aggregate detection of sock-puppet purchasing

### Risk: low-quality submission flood

Submission spam degrades community curation experience.

**Mitigations:**
- Submission fee (small biCoin; refunded if approved)
- Reputation system: low-quality submitters get reduced visibility for future submissions
- Curator-friendly interface (filtering by category; one-click rejection for obvious spam)
- AI pre-screening for quality + originality
- Cooldown on rejected submissions (90 days before resubmission)

### Risk: voter gaming / vote brigading

Coordinated groups vote to approve/reject packs for reasons other than quality.

**Mitigations:**
- Pattern detection (per `DRIFT_CHAIN_WRAPPER.md` §6)
- Voter-context requirements (e.g., Yorkshire voters for Yorkshire packs)
- Bonus weight for diverse curator pools (single-source coordination flagged)
- Mandela escalation for confirmed brigading
- Pack approval requires both quantity (≥N voters) and quality (community-context match)

### Risk: per-jurisdiction copyright complexity

Different jurisdictions have different copyright regimes; complexity could overwhelm artists.

**Mitigations:**
- Default to artist's residence jurisdiction
- Justin Case (legal) provides per-jurisdiction guidance
- Simple opt-in licensing (CC-BY, CC-BY-SA, full reserved, etc.)
- Cross-jurisdiction bridging via Berne Convention default rules
- Optional consultation with per-jurisdiction legal team for high-value artists

### Risk: payment processing / cashout issues

Cross-jurisdiction royalty payments may face banking / regulatory friction.

**Mitigations:**
- biCoin stays in-platform until cashout (no per-transaction banking)
- Cashout consolidated to single per-jurisdiction event (KYC + AML)
- Strategic relationships with payment processors per jurisdiction
- Patient cashout timing (1-3 days standard; longer for high-value)

### Risk: tax compliance complexity

Artists earning royalties have cross-jurisdiction tax obligations.

**Mitigations:**
- Automated tax reporting per jurisdiction
- Year-end summary for self-assessment / tax filing
- Justin Case provides per-jurisdiction tax guidance
- Optional referral to accountant network (for high-volume artists)
- VAT / GST handling built into pack pricing

---

## §13. What this is NOT

- **Not a stock-photo / NFT marketplace.** Drift packs
  are utility-focused (used as gifts, reactions, etc.);
  not investment vehicles. No artificial scarcity beyond
  limited-edition packs. No secondary trading market.
- **Not a replacement for traditional copyright filing.**
  The chain provides prior-art anchoring; artists may
  still file with national copyright offices for
  additional protections. biIP bridges the two.
- **Not a label / publisher.** Artists retain rights to
  their work; Drift facilitates distribution but does
  not own the work. Standard license terms; artists
  free to publish elsewhere.
- **Not exclusive.** Artists can publish the same pack
  on other platforms (subject to their own license
  terms). Drift is one distribution channel.
- **Not a guarantee of income.** Artists earn based on
  pack sales; pack quality determines sales; sales
  vary; the platform is meritocratic + community-driven.
- **Not free of curation.** Community voting prevents
  spam, low-quality, and inauthentic content. Artists
  may need to revise submissions or resubmit.
- **Not opaque.** Royalty calculations transparent (70%
  / 20% / 10% on chain); sales auditable; pricing
  visible.

---

## §14. Why filed now

The artist marketplace transforms Drift from a
platform-with-content into a **community creator
economy**. Filing it now lets:

- **Artist outreach** can begin (independent artists
  + cultural organisations + indigenous communities +
  sound designers + emoji creators)
- **biIP integration** can be specified (when biIP
  architecture is fully documented)
- **Investor materials** include creator-economy
  revenue stream as a structural feature
- **Sovereign-sponsor materials** reference artist
  marketplace as a cultural-preservation mechanism
- **IP-law engagement** (with copyright bodies,
  collection societies, international IP organisations)
  has a clear architectural reference
- **Drift launch communications** position creator
  economy as differentiator from mainstream social
  (which treats users as content-producers but
  doesn't pay them fairly)
- **Per-jurisdiction artist onboarding** can be
  planned (UK first, then EU, then global)

The user's observations consolidated:
- *"artist contributions thats it"* → creator economy is the structural extension
- *"artists can submit packs sounds emotes etc"* → multi-media pack types (visual + audio + animated + sticker + GIF + music + voice)
- *"when another user buys the pack we can give them a cut too"* → royalty per sale (70% artist)
- *"truely user content upvoted by community after submission"* → democratic voting validates
- *"once your in it goes on the market place as a pack you earn biCoin"* → marketplace + ongoing income

All operationalised. The recursive self-similarity
holds: artist marketplace is the framework's pattern
(bounded discipline + community contribution +
democratic validation + chain anchoring + economic
alignment + IP-law anchoring) applied at the creator-
economy layer. Same architecture, creator surface.

---

**End of doc.**
