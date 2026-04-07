# Grok Plan — nullapi Brand & GitHub Architecture

> **Source:** Provided by Stu in planning conversation (April 2026), authored
> by Grok. Captures Grok's master brief on the nullapi brand strategy and
> zero-cost GitHub architecture. Saved here verbatim as a reference artifact.
>
> **Reconciliation note (April 2026):** This brief pre-dates the
> badapi.org / two-org decision made later in the same planning session.
> Where this brief says "all public code lives under nullapi-ai/", the
> current working plan splits public code between:
>
> - **`badapi/`** (open source — pure permissive licences, all source code)
> - **`nullapi/`** (corporate / commercial — products, services, future
>   dual-licensed editions)
>
> The reconciliation is captured in
> `~/.claude/plans/squishy-dazzling-starlight.md` under "The Two-Org
> Architecture (decided this turn)". Grok's plan still applies in full
> for everything *except* the single-org assumption — in particular the
> Organisation-vs-personal recommendation, the domain verification step,
> the offline-first / `act` workflow, the public-repo free CI fact, and
> the README banner pattern all carry through.

---

## 1. Overall Goal & Brand Strategy

- **Old identity (WpOpenClaw)** → Treated as portfolio / showcase pieces
  only.
- **New identity (nullapi)** → Positioned as the official "company so to
  speak" brand and future home of active development.
- **Core principle:** Maximum separation between personal dev workspace
  and public professional brand, while staying 100% free on GitHub
  (no paid plans ever required).

## 2. Final GitHub Architecture (Zero-Cost)

- **Personal account (WpOpenClaw):** Keep it.
  - Switch all existing repos to private (or archive them).
  - Use only for private dev notes, book drafts, experiments,
    half-finished ideas.
- **New nullapi GitHub presence** (recommended name: `nullapi-ai` —
  still available right now).
  - Create as a GitHub Organization (free tier) on a new or existing
    account.
  - Immediately verify your domain `nullapi.ai` → gets the official
    green "Verified" badge.
  - All public, active, and polished code lives here
    (`nullapi-ai/WPOpenClaw`, `nullapi-ai/BRT`, future repos, etc.).

**Why Organization over personal account?** Slightly more "company-like",
better future-proofing for teams/sponsors, and same free pricing.

## 3. How to Turn Old Projects into Portfolio Pieces

For every old repo (WPOpenClaw, BRT, etc.):

- Archive or privatize on GitHub.
- Use Claude locally to generate:
  - A clean release ZIP (only final plugin/theme/docker/docs, no
    personal notes or keys).
  - A single-page modern HTML portfolio showcase (Tailwind, screenshots,
    live-demo button, full setup instructions, download link).
- Host the HTML + ZIP + screenshots on your own webspace/domains (you
  already have multiple domains).
  - Example URLs: `portfolio.nullapi.ai/wpopenclaw`,
    `nullapi.ai/portfolio`, or keep `wpopenclaw.com` as a redirect
    landing page.
- Add a clear banner in the old GitHub README:
  > "Archived as portfolio piece. Active development moved to
  > @nullapi-ai".

## 4. Development & CI Workflow (Offline-First, Zero GitHub Cost)

- **Daily work:** 100% local / offline.
  - Use your machine + Claude Code + Docker Compose + `act` (local
    GitHub Actions runner).
  - Test, build, lint, package everything locally before ever touching
    GitHub.
- **Push only when ready:** Commit & push to the new `nullapi-ai` org
  only for major milestones or final releases.
- **GitHub CI usage:**
  - Make all new repos public → GitHub Actions is completely free &
    unlimited (no minutes deducted).
  - Run CI only right before the last release (final build, artifact
    upload, Docker publish, etc.).
  - Even if you ever use private repos, you have a generous **2,000
    free minutes/month** buffer — but your plan avoids spending any.

**Result:** GitHub bill stays $0 forever while still looking
professional.

## 5. Immediate Next Steps (Do These in Order)

1. **Create the organization**
   - Go to `https://github.com/organizations/new` → name: `nullapi-ai`
     (or `nullapiai` / `nullapihq` if you prefer) → Free tier.
2. **Verify domain**
   - Org Settings → Verified & approved domains → add `nullapi.ai`
     (simple TXT DNS record).
3. **Set up local workspace**
   - Clone all old repos to one folder. Feed Claude your plan files +
     the full conversation summary above and ask it to:
     - Generate the clean release ZIPs.
     - Generate the portfolio HTML pages.
     - (Optional) Generate a local `act` + Docker CI setup script.
4. **Build first portfolio page** (start with WPOpenClaw)
   - Host it on your webspace and link from your main site.
5. **Migrate any code you still want active**
   - Cherry-pick / clean version → push to new org as the first public
     repo.
6. **Update external links**
   - Old site, READMEs, marketing, etc., now point to new GitHub + new
     portfolio pages.

## 6. Key Trade-offs & Edge Cases We Covered

- **History / stars:** You lose public history on old repos (they
  become static portfolio pieces). Acceptable because the focus is
  now nullapi as the brand.
- **Redirects:** No automatic GitHub redirects (unlike a transfer),
  so the README banner + your own site updates handle this.
- **Cost creep:** Only possible if you push huge Docker images or run
  massive private-repo CI — your offline-first plan prevents it.
- **Future growth:** When nullapi scales, you can add collaborators,
  sponsors, or upgrade later with zero lock-in.
- **Monorepo vs multi-repo:** You can keep the monorepo structure or
  split later — the plan works either way.

## One-Sentence Master Summary

> Keep WpOpenClaw as a private personal workspace + static portfolio
> showcases (ZIP + beautiful HTML on your own domains), create a free
> `nullapi-ai` GitHub Organization as the clean public company brand,
> do all development offline with Claude + local tools, and only push
> + run GitHub CI right before final releases — everything stays $0
> while looking professional.

This is the complete, final plan we converged on after exploring
transfers, new accounts, cherry-picking, portfolio conversion, domain
verification, and strict cost control.

---

## What this brief contributes that the working plan didn't already have

The current working plan at
`~/.claude/plans/squishy-dazzling-starlight.md` is broader and more
detailed, but Grok's brief contributes five specific tactical elements
that should be carried into action time:

1. **GitHub Organisation domain verification** — adding `nullapi.ai` as
   a Verified domain via TXT DNS record, which gives the org a green
   verified badge and makes it look credible at zero cost. Should be
   step 1.2.5 in the migration sequence.
2. **`act` for local GitHub Actions** — a real Rust/Go tool that runs
   GitHub Actions workflows locally inside Docker, so CI can be
   tested offline before any push. Worth mentioning under the "manual
   release cadence" decision.
3. **Public repo = unlimited free CI minutes** — a real GitHub policy.
   Worth recording as a constraint-confirmation in the working plan.
4. **2,000 free minutes/month for private repos** — also a real
   GitHub policy. Worth recording for the case where Stu eventually
   wants private repos with CI.
5. **The README banner pattern** for archived repos — exact text:
   "Archived as portfolio piece. Active development moved to
   @nullapi-ai" (or whichever org name lands).

## What this brief and the working plan disagree on

- **One org vs two.** Grok proposes one org (`nullapi-ai`). The working
  plan splits into two (`badapi/` for open source, `nullapi/` for
  corporate). The two-org pattern was decided after Grok wrote this
  brief, in response to needing a separate home for the safety
  evidence and the BiopenWeb spec.
- **Where the science goes.** Grok says `nullapi-ai/BRT`. The working
  plan says `badapi/brt`. Different repo, different licence (both MIT,
  but different *org* with different brand connotations).

These disagreements are minor and easily reconciled — Grok's brief was
the right plan at the moment it was written, and the working plan is
its evolved successor. Both stay in the repo as historical record.

---

*Filed as historical reference in the planning chain. Not an active
spec — see `~/.claude/plans/squishy-dazzling-starlight.md` for the
current working plan.*
