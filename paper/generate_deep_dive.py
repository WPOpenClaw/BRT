#!/usr/bin/env python3
"""Generate 'BRT: A Deep Dive for the Curious Reader' as a PDF."""

from fpdf import FPDF

class DeepDivePDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(120, 120, 120)
            self.cell(0, 5, "BRT: A Deep Dive for the Curious Reader", align="C")
            self.ln(8)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def title_page(self):
        self.add_page()
        self.ln(50)
        self.set_font("Helvetica", "B", 28)
        self.set_text_color(20, 20, 80)
        self.multi_cell(0, 14, "Bounded Resonance Theory", align="C")
        self.ln(5)
        self.set_font("Helvetica", "", 18)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 10, "A Deep Dive for the Curious Reader", align="C")
        self.ln(15)
        self.set_font("Helvetica", "", 12)
        self.set_text_color(80, 80, 80)
        self.multi_cell(0, 7, "From an AI hallucination fix to a cross-domain physics framework\nin 60 scripts, 60/60 algebraic proofs, and 8 independent verification substrates", align="C")
        self.ln(20)
        self.set_font("Helvetica", "I", 11)
        self.multi_cell(0, 7, "Based on the BRT repository by Stu Art\ngithub.com/WPOpenClaw/BRT", align="C")
        self.ln(5)
        self.multi_cell(0, 7, "March 2026", align="C")

    def section(self, title, level=1):
        self.ln(6)
        if level == 1:
            self.set_font("Helvetica", "B", 16)
            self.set_text_color(20, 20, 100)
            self.set_draw_color(20, 20, 100)
            self.cell(0, 10, title)
            self.ln(10)
            y = self.get_y()
            self.line(10, y, 200, y)
            self.ln(4)
        elif level == 2:
            self.set_font("Helvetica", "B", 13)
            self.set_text_color(40, 40, 120)
            self.cell(0, 9, title)
            self.ln(10)
        elif level == 3:
            self.set_font("Helvetica", "BI", 11)
            self.set_text_color(60, 60, 60)
            self.cell(0, 8, title)
            self.ln(9)

    def body(self, text):
        self.set_font("Helvetica", "", 10.5)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, text.strip())
        self.ln(2)

    def italic_body(self, text):
        self.set_font("Helvetica", "I", 10.5)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, text.strip())
        self.ln(2)

    def bold_body(self, text):
        self.set_font("Helvetica", "B", 10.5)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, text.strip())
        self.ln(2)

    def equation(self, text):
        self.set_font("Courier", "", 11)
        self.set_text_color(0, 60, 120)
        self.set_fill_color(240, 245, 255)
        self.multi_cell(0, 6, "    " + text.strip(), fill=True)
        self.set_text_color(30, 30, 30)
        self.ln(3)

    def bullet(self, text):
        self.set_font("Helvetica", "", 10.5)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.cell(8, 5.5, "-")
        self.multi_cell(0, 5.5, text.strip())
        self.ln(1)

    def table_row(self, cells, bold=False, fill=False):
        style = "B" if bold else ""
        if fill:
            self.set_fill_color(230, 235, 245)
        self.set_font("Helvetica", style, 9.5)
        widths = [190 / len(cells)] * len(cells)
        if len(cells) == 2:
            widths = [60, 130]
        elif len(cells) == 3:
            widths = [50, 70, 70]
        elif len(cells) == 4:
            widths = [35, 50, 55, 50]
        elif len(cells) == 5:
            widths = [30, 40, 40, 40, 40]
        h = 6
        for i, c in enumerate(cells):
            self.cell(widths[i], h, str(c), border=1, fill=fill)
        self.ln(h)

    def callout(self, text):
        self.set_fill_color(255, 250, 230)
        self.set_draw_color(200, 180, 100)
        x = self.get_x()
        y = self.get_y()
        self.set_font("Helvetica", "I", 10)
        self.set_text_color(80, 60, 0)
        self.multi_cell(180, 5.5, text.strip(), border=1, fill=True)
        self.set_text_color(30, 30, 30)
        self.ln(3)


def build():
    pdf = DeepDivePDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # ─── Title ───
    pdf.title_page()

    # ─── Table of Contents ───
    pdf.add_page()
    pdf.section("Contents")
    toc = [
        "1. The One-Sentence Version",
        "2. What Problem Does BRT Solve?",
        "3. The Core Idea: One Equation to Rule Them All",
        "4. Where Did This Come From? (The Origin Story)",
        "5. The Physics: Domain by Domain",
        "   5.1 Cosmology: Dark Energy Without Lambda",
        "   5.2 Galaxies: Rotation Without Dark Matter",
        "   5.3 Compact Objects: No More Singularities",
        "   5.4 The Periodic Table: Why Z = 118?",
        "   5.5 Astrobiology: Where Is Everybody?",
        "6. The Pentalogy: Why tanh Is the Only Answer",
        "7. The Emergence Threshold: When Order Beats Chaos",
        "8. The Verification Architecture: Trust, But Verify",
        "9. What BRT Does NOT Explain (Yet)",
        "10. The Numbers That Matter",
        "11. How to Break This Theory",
        "12. Why Should You Care?",
        "Appendix A: Key Equations at a Glance",
        "Appendix B: The 60 Scripts",
        "Appendix C: Glossary",
    ]
    for t in toc:
        pdf.set_font("Helvetica", "", 11)
        pdf.cell(0, 6.5, t)
        pdf.ln(6.5)

    # ═══════════════════════════════════════════════════════════════
    # SECTION 1
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("1. The One-Sentence Version")
    pdf.body(
        "A single mathematical identity -- that the change in any bounded system must "
        "follow DeltaS = tanh(sigma), always less than 1 in magnitude -- turns out to "
        "stabilize AI reasoning, prevent singularities in quantum cosmology, organize "
        "the periodic table, explain galaxy rotation, and constrain where life can exist "
        "in the Milky Way. It was not designed to do all of this. It was discovered doing "
        "all of this."
    )
    pdf.body(
        "If that sounds too good to be true, this document exists to show you exactly how "
        "each claim is derived, what the evidence is, where the free parameters hide, and "
        "how you could falsify the whole thing."
    )

    # ═══════════════════════════════════════════════════════════════
    # SECTION 2
    # ═══════════════════════════════════════════════════════════════
    pdf.section("2. What Problem Does BRT Solve?")
    pdf.body(
        "Modern physics has an embarrassing collection of infinities. General relativity "
        "predicts that black holes contain points of infinite density (singularities). "
        "The standard model of cosmology requires a 'cosmological constant' -- a fudge "
        "factor that makes the math work but that nobody can derive from first principles. "
        "Galaxies rotate too fast for the matter we can see, so we postulate invisible "
        "'dark matter' that interacts with nothing except gravity. The strong nuclear force "
        "is 10^61 times stronger than gravity, and nobody knows why."
    )
    pdf.body(
        "Meanwhile, in artificial intelligence, large language models (LLMs) sometimes "
        "'hallucinate' -- they generate confident-sounding nonsense. When an AI agent's "
        "internal state drifts without bound, its representations escape reality. This is "
        "the same mathematical problem as a physical singularity: a variable that should "
        "be bounded goes to infinity."
    )
    pdf.body(
        "BRT proposes that all of these problems share a single root cause: unbounded "
        "response functions. And it proposes a single fix: bound them."
    )
    pdf.callout(
        "Key insight: When you force every response to stay below 1 using the hyperbolic "
        "tangent function, singularities become impossible. Not suppressed. Not "
        "regularized. Impossible."
    )

    # ═══════════════════════════════════════════════════════════════
    # SECTION 3
    # ═══════════════════════════════════════════════════════════════
    pdf.section("3. The Core Idea: One Equation to Rule Them All")
    pdf.body(
        "The entire theory rests on one identity:"
    )
    pdf.equation("DeltaS = tanh(sigma),    |DeltaS| < 1")
    pdf.body(
        "Here, sigma is an unbounded 'driving variable' -- it can be anything: density, "
        "acceleration, curvature, redshift, gradient magnitude. It measures how hard the "
        "system is being pushed. DeltaS is the bounded response -- how much the system "
        "actually changes. The hyperbolic tangent (tanh) is the bridge between them."
    )
    pdf.section("Why tanh?", level=2)
    pdf.body(
        "The tanh function has three crucial properties:"
    )
    pdf.bullet("It maps any real number to the interval (-1, 1). No matter how large the input, the output never reaches 1.")
    pdf.bullet("It is smooth -- infinitely differentiable. No sharp corners or discontinuities.")
    pdf.bullet("It composes like relativistic velocities: if you combine two bounded drifts a and b, the result is (a + b) / (1 + a*b), which is also bounded. This is the same addition law Einstein discovered for velocities approaching the speed of light.")
    pdf.body(
        "The pentalogy (Section 6) proves something remarkable: tanh is not merely a "
        "convenient choice. It is the ONLY smooth, bounded, composable function from the "
        "real line to (-1, 1). If you want a bounded response that composes sensibly, "
        "the math forces you to use tanh. There is no alternative."
    )
    pdf.section("What does this buy you?", level=2)
    pdf.body(
        "Consider the 'time compression' variable from physics:"
    )
    pdf.equation("T^c = 1 / (1 - DeltaS)")
    pdf.body(
        "If DeltaS could reach 1, T^c would blow up to infinity -- that is a singularity. "
        "But since DeltaS = tanh(sigma) is always strictly less than 1, T^c is always "
        "finite. The singularity simply cannot form. This is not a patch or a "
        "regularization -- it is a structural impossibility."
    )
    pdf.body(
        "The same logic applies everywhere: black holes cannot have infinite density "
        "(DeltaS < 1 at all densities), galaxy rotation curves flatten naturally "
        "(the response saturates), and AI agents cannot hallucinate indefinitely "
        "(drift is bounded)."
    )

    # ═══════════════════════════════════════════════════════════════
    # SECTION 4
    # ═══════════════════════════════════════════════════════════════
    pdf.section("4. Where Did This Come From? (The Origin Story)")
    pdf.body(
        "BRT did not start as physics. It started as an AI safety idea."
    )
    pdf.section("August 2025: The STOE Framework", level=2)
    pdf.body(
        "In August 2025, a framework called the 'Symbolic Theory of Everything' (STOE) "
        "proposed that large language models store information as geometric relationships "
        "in a bounded representation space. STOE identified four key variables: Resonance "
        "(amplitude/stability), Cadence (phase regularity), Drift (DeltaS = dR/dT, "
        "unbounded), and Trust (grounded assertions)."
    )
    pdf.body(
        "The critical observation was Equation 6 of the STOE paper: when Drift approaches "
        "1, the agent's internal time T^c = 1/(1 - DeltaS) diverges to infinity. This IS "
        "hallucination: the AI's internal representations escape reality. The proposed fix: "
        "replace the unbounded drift with DeltaS = tanh(sigma), which can never reach 1."
    )
    pdf.callout(
        "The divergence T^c -> infinity flagged in STOE's Equation 6 (August 2025) is the "
        "crack the entire theory grew from. Seven months later, gap37 proved that tanh is "
        "the ONLY resolution."
    )
    pdf.section("September-December 2025: The Physics Connection", level=2)
    pdf.body(
        "When the tanh-bounded framework was tested against physical data (starting with "
        "atomic stability up to Z = 118), it reproduced known results. More importantly, "
        "the mathematical structure turned out to be identical to something already known "
        "in quantum gravity: the holonomy corrections in Loop Quantum Cosmology (LQC)."
    )
    pdf.body(
        "In LQC, the Friedmann equation (which governs the expansion of the universe) "
        "gets modified:"
    )
    pdf.equation("H^2 = (8 pi G / 3) rho (1 - rho/rho_c)")
    pdf.body(
        "The correction factor (1 - rho/rho_c) can be rewritten as sech^2(sigma), which "
        "means DeltaS = tanh(sigma) = sqrt(rho/rho_c). The bounded drift variable IS the "
        "LQC holonomy correction. The AI anti-hallucination formula and the quantum gravity "
        "equation are the same mathematical object."
    )
    pdf.section("January-March 2026: The Gap Scripts", level=2)
    pdf.body(
        "What followed was an intensive computational investigation: 60+ Python scripts "
        "(called 'gap scripts' because each one addresses a gap in the theory), spanning "
        "13 scientific domains. Each script is self-contained, independently runnable, and "
        "produces JSON results that feed into a verification chain. The key timeline:"
    )
    pdf.bullet("January 2026: MCMC constraints against 57 cosmological measurements (gap6)")
    pdf.bullet("January 2026: Full Pantheon+ supernova analysis with 1,617 SNe (gap7)")
    pdf.bullet("February 2026: The Pentalogy -- five scripts proving tanh is unique (gap35-39)")
    pdf.bullet("February 2026: The Hexalogy -- information compression cascade (gap40-40d)")
    pdf.bullet("March 2026: Spacetime sigma framework for galaxies and habitability (gap47-48)")
    pdf.bullet("March 2026: Full pipeline run -- 46/46 scripts PASS in 63 minutes on RTX 4080")

    # ═══════════════════════════════════════════════════════════════
    # SECTION 5
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("5. The Physics: Domain by Domain")
    pdf.body(
        "BRT applies the same bounded-response principle to multiple physical domains. "
        "Crucially, the STATUS of each application varies -- some are rigorously derived, "
        "some are phenomenological (contain free parameters), and some are illustrative. "
        "The theory is honest about which is which."
    )

    # 5.1
    pdf.section("5.1 Cosmology: Dark Energy Without Lambda", level=2)
    pdf.body(
        "The standard model of cosmology (Lambda-CDM) explains the accelerating expansion "
        "of the universe by adding a cosmological constant Lambda to Einstein's equations. "
        "It works beautifully -- but nobody can derive Lambda from first principles. Its "
        "observed value is 120 orders of magnitude smaller than quantum field theory predicts."
    )
    pdf.section("What BRT does differently", level=3)
    pdf.body(
        "Instead of adding Lambda, BRT modifies the Hubble expansion rate using the "
        "bounded drift variable:"
    )
    pdf.equation("H_BRT(z) = H_0 * E(z) * sqrt(1 - DeltaS(z)^2)")
    pdf.body(
        "where E(z) is the standard expansion function and DeltaS(z) = alpha*z / (1 + beta*z) "
        "is a Pade approximant that captures how the accumulated quantum-gravity correction "
        "grows with redshift z. Two free parameters: alpha (drift amplitude) and beta "
        "(saturation rate)."
    )
    pdf.section("The evidence", level=3)
    pdf.body(
        "An MCMC (Markov Chain Monte Carlo) analysis against 57 cosmological measurements "
        "-- 30 cosmic chronometer H(z) measurements, 7 DESI DR2 BAO data points, and 20 "
        "Pantheon+ supernova bins covering 1,580 supernovae -- yields:"
    )
    pdf.bullet("Delta-chi-squared = +0.404 compared to Lambda-CDM (threshold for 'significantly worse' with 2 extra parameters: 2.30)")
    pdf.bullet("Posterior: alpha = 0.057 [0.029, 0.085], beta = 1.06 [0.49, 1.63] (68% confidence)")
    pdf.bullet("Luminosity distance deviation: < 0.02% at z < 2, rising to ~5% at z > 10")
    pdf.body(
        "Translation: BRT fits the same data as Lambda-CDM to within measurement error, "
        "using two parameters instead of one cosmological constant. It is not better than "
        "Lambda-CDM at low redshift -- it is statistically equivalent. But it makes different "
        "predictions at z > 10 (early universe), which JWST can test."
    )
    pdf.bold_body("Status: LQG-inspired structure, phenomenological amplitude. The integral form is derived from loop quantum gravity; the amplitude of the correction is fitted to data.")

    # 5.2
    pdf.section("5.2 Galaxies: Rotation Without Dark Matter", level=2)
    pdf.body(
        "Galaxies rotate too fast. The visible matter (stars, gas, dust) does not produce "
        "enough gravity to hold them together at the speeds observed. The standard fix: "
        "postulate invisible 'dark matter' halos surrounding each galaxy."
    )
    pdf.section("What BRT does differently", level=3)
    pdf.body(
        "BRT treats the galaxy rotation anomaly as a bounded-response effect. The sigma "
        "generator is the ratio of a critical density scale rho_kappa to the local "
        "baryonic density:"
    )
    pdf.equation("sigma(r) = rho_kappa / rho_bar(r)")
    pdf.equation("V_BRT(r) = V_bar(r) * sqrt(1 + k * tanh(sigma(r)))")
    pdf.body(
        "At high density (galaxy center): sigma is small, tanh(sigma) is near zero, "
        "V_BRT matches Newtonian prediction. At low density (outer galaxy): sigma is "
        "large, tanh(sigma) saturates near 1, giving a maximum velocity boost of "
        "sqrt(1 + k). This naturally produces flat rotation curves."
    )
    pdf.section("The spacetime sigma framework (gap47 series)", level=3)
    pdf.body(
        "A deeper analysis reveals that there are TWO independent sigma generators for "
        "galaxies -- one from density (sigma_space) and one from acceleration (sigma_time). "
        "Applied to 129 galaxies from the SPARC database:"
    )
    pdf.bullet("69 galaxies are classified by the density generator (dwarfs, irregulars -- they lose metals to galactic winds)")
    pdf.bullet("60 galaxies are classified by the acceleration generator (massive spirals -- they retain iron, which enables rocky planet formation)")
    pdf.bullet("Zero overlap between the two groups")
    pdf.bullet("The partition ratio 60/69 = 0.870 matches alpha_k = 7/8 = 0.875 to 0.6%")
    pdf.bold_body("Status: Phenomenological. k = 2.94 and rho_kappa are free parameters fitted to SPARC data. The bounded structure (tanh) is derived; the amplitude is not.")

    # 5.3
    pdf.section("5.3 Compact Objects: No More Singularities", level=2)
    pdf.body(
        "General relativity predicts that when enough matter collapses, it forms a "
        "singularity -- a point of literally infinite density. This is widely regarded as "
        "a sign that the theory breaks down, not a physical prediction."
    )
    pdf.body(
        "In BRT, singularities are structurally impossible. Since DeltaS = tanh(sigma) < 1 "
        "for all finite sigma, the time compression T^c = 1/(1 - DeltaS) is always finite. "
        "No matter how dense the object, the response saturates -- it approaches 1 but never "
        "reaches it. The singularity is replaced by a maximum-density state, analogous to the "
        "'quantum bounce' in loop quantum cosmology."
    )
    pdf.body(
        "For neutron stars, BRT predicts small corrections to the mass-radius relationship. "
        "These corrections are consistent with NICER X-ray telescope measurements, though "
        "the corrections are small (~0.04) and the model includes a free pressure parameter."
    )
    pdf.bold_body("Status: Derived structure (singularity prevention from |DeltaS| < 1). Phenomenological amplitude (pressure factor P is free).")

    # 5.4
    pdf.section("5.4 The Periodic Table: Why Z = 118?", level=2)
    pdf.body(
        "The periodic table has a remarkably organized structure: blocks of 2, 6, 10, and "
        "14 elements (s, p, d, f orbitals), repeating in a specific pattern up to element "
        "118. BRT observes that these block capacities are combinatorial numbers:"
    )
    pdf.bullet("p-block: 6 = C(4,2) -- the number of ways to choose 2 faces from 4 (same as EPRL spin-foam face count)")
    pdf.bullet("d-block: 10 = C(5,2) -- the number of edges in a 4-simplex")
    pdf.bullet("Spacing between blocks: always 4 = dimension of spacetime")
    pdf.bullet("Total capacity: 32 = 2^5")
    pdf.body(
        "The iron-carbon-silicon triad serves as a 'glyph' -- a geometric fingerprint. "
        "53 atomic constants across 13 domains were analyzed using pairwise log-ratios "
        "(the 'Fe-method'). The dominant geometric target appearing across all 13 domains "
        "is 7/8, which is alpha_k from the EPRL spin-foam vertex calculation."
    )
    pdf.bold_body("Status: Exploratory. These are pattern observations, not causal derivations. The combinatorial coincidences are striking but not yet proven to be more than coincidence.")

    # 5.5
    pdf.section("5.5 Astrobiology: Where Is Everybody?", level=2)
    pdf.body(
        "The Fermi Paradox asks: if the universe is so vast, why haven't we detected "
        "other civilizations? BRT proposes a geometric constraint."
    )
    pdf.body(
        "The dual sigma framework (Section 5.2) partitions galaxies into 'density-dominated' "
        "and 'acceleration-dominated' regimes. Stars in the density-dominated regime lose "
        "metals (heavy elements) to galactic winds -- and without metals, you cannot form "
        "rocky planets or complex chemistry. Stars in the acceleration-dominated regime "
        "retain iron and other metals necessary for life."
    )
    pdf.body(
        "This creates a 'BRT habitable zone' in the Milky Way between roughly 4.8 and "
        "11 kpc from the galactic center. Validation against the HabCat catalog (17,129 "
        "independently identified habitable star candidates): 100% fall within the BRT zone, "
        "and 93% are FGK-type stars (the types most conducive to life)."
    )
    pdf.body(
        "A remarkable triple coincidence emerges:"
    )
    pdf.bullet("SPARC density branch fraction: 53.49%")
    pdf.bullet("Sun's percentile within HabCat: 53.40%")
    pdf.bullet("sigma_space / (sigma_space + sigma_time) at the Sun: 53.05%")
    pdf.body(
        "All three independently-computed quantities agree to within 0.44%. The Sun sits "
        "at the geometric optimum of the BRT habitable zone."
    )
    pdf.bold_body("Status: Exploratory hypothesis. Validated against HabCat but not against actual biosignature detections. The Drake equation estimate gives ~4.2 billion habitable planets in the Milky Way BRT zone.")

    # ═══════════════════════════════════════════════════════════════
    # SECTION 6
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("6. The Pentalogy: Why tanh Is the Only Answer")
    pdf.body(
        "This is the mathematical heart of BRT. Five scripts (gap35-39), producing 60 "
        "tests with 60 passes, each one forced by the implications of the previous result. "
        "Nobody prompted the chain -- each discovery made the next question unavoidable."
    )

    pdf.section("Step 1: Rapidity Composition (gap35, 13/13 PASS)", level=2)
    pdf.body(
        "Question: Does DeltaS compose like relativistic velocity?"
    )
    pdf.body(
        "In special relativity, velocities don't add normally. If you're on a train going "
        "0.6c and throw a ball at 0.6c, the ball doesn't go at 1.2c. It goes at "
        "(0.6 + 0.6)/(1 + 0.6*0.6) = 0.882c. This is the relativistic addition law."
    )
    pdf.body(
        "gap35 tested whether BRT's bounded drift composes the same way:"
    )
    pdf.equation("DeltaS_combined = (DeltaS_1 + DeltaS_2) / (1 + DeltaS_1 * DeltaS_2)")
    pdf.body(
        "Result: exact agreement to 10^-14 (machine precision). DeltaS composes like "
        "rapidity in special relativity. This is not a coincidence -- it implies BRT has "
        "a hidden Lie group structure."
    )

    pdf.section("Step 2: Hyperbolic Geometry (gap36, 10/10 PASS)", level=2)
    pdf.body(
        "Forced question: If DeltaS composes like rapidity, what geometry does it live in?"
    )
    pdf.body(
        "Answer: The Poincare metric on the interval (-1, 1). The natural distance between "
        "two bounded drift values a and b is:"
    )
    pdf.equation("d(a, b) = arctanh(|(a - b) / (1 - a*b)|)")
    pdf.body(
        "This is hyperbolic geometry -- the same geometry used in special relativity, "
        "where rapidity is the hyperbolic 'angle' of a Lorentz boost. DeltaS lives on "
        "a hyperbolic manifold."
    )

    pdf.section("Step 3: Uniqueness Theorem (gap37, 16/16 PASS) -- DERIVED", level=2)
    pdf.body(
        "Forced question: Is tanh the only function that works, or could something else "
        "be bounded and composable?"
    )
    pdf.bold_body(
        "Theorem (gap37): tanh is the UNIQUE smooth function f: R -> (-1,1) satisfying:"
    )
    pdf.bullet("Bounded: |f(x)| < 1 for all finite x")
    pdf.bullet("Composable: f(x + y) = f(x) [+] f(y) where [+] is the Mobius addition (a + b)/(1 + ab)")
    pdf.bullet("Smooth: continuously differentiable everywhere")
    pdf.body(
        "Proof outline: The composition law f(x + y) = (f(x) + f(y))/(1 + f(x)f(y)) "
        "implies f is a group homomorphism from (R, +) to ((-1,1), [+]). The only "
        "continuous homomorphism between these groups is tanh (up to rescaling of the "
        "domain). This follows from the classification of one-dimensional Lie groups."
    )
    pdf.callout(
        "This is the most important result in BRT. The bound is not a choice -- it is the "
        "only mathematically consistent option. If you want a bounded response that composes "
        "sensibly, the universe gives you exactly one function: tanh."
    )

    pdf.section("Step 4: Information Geometry (gap38, 10/10 PASS) -- DERIVED", level=2)
    pdf.body(
        "Forced question: Where does this unique structure come from physically?"
    )
    pdf.body(
        "In information geometry, every statistical family has a natural metric called the "
        "Fisher information metric. It measures how distinguishable nearby distributions are. "
        "gap38 proves:"
    )
    pdf.bold_body("The Fisher information metric of the logistic distribution family IS the Poincare metric (up to a constant factor of sqrt(3)).")
    pdf.body(
        "The logistic CDF is F(x) = (1 + tanh(x/2))/2. So the statistical family whose "
        "information geometry matches the bounded-drift geometry is... the logistic family, "
        "which is defined by tanh. The circle closes."
    )
    pdf.body(
        "Bonus result: The Cramer-Rao bound (the minimum variance of any estimator) "
        "goes to zero as DeltaS approaches the boundary. At saturation, you have infinite "
        "statistical precision -- the system's state becomes exactly determined."
    )

    pdf.section("Step 5: Heat Kernel and Emergence (gap39, 11/11 PASS) -- DERIVED", level=2)
    pdf.body(
        "Forced question: How does information diffuse on this manifold over time?"
    )
    pdf.body(
        "The heat kernel describes how a localized disturbance spreads over a manifold. "
        "On the BRT manifold, the heat kernel shows that the average |DeltaS| monotonically "
        "increases with time and asymptotically approaches 1 (for the non-compact group). "
        "Physically: every bounded system evolves toward saturation."
    )
    pdf.body(
        "A critical phase transition occurs at <|DeltaS|> = 0.800, where global geometric "
        "structure begins to dominate local fluctuations. Below 0.8: stochastic, local, "
        "unpredictable. Above 0.8: geometric, global, ordered. This is the emergence "
        "threshold (Section 7)."
    )

    # ═══════════════════════════════════════════════════════════════
    # SECTION 7
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("7. The Emergence Threshold: When Order Beats Chaos")
    pdf.body(
        "One of BRT's most striking predictions is a universal phase transition at "
        "<|DeltaS|> = 0.800. The hexalogy (gap40 series) established that this is not "
        "a single threshold but a three-step cascade:"
    )

    pdf.table_row(["Step", "Name", "Value", "Physical Meaning"], bold=True, fill=True)
    pdf.table_row(["1", "Compression peak", "0.7817", "Manifold curvature activates"])
    pdf.table_row(["2", "Linear death", "0.7979", "erf^-1 diverges (Gaussian fails)"])
    pdf.table_row(["3", "Emergence", "0.8000", "Global geometry dominates"])

    pdf.ln(3)
    pdf.body(
        "The gap between Step 2 and Step 3 is only 0.0021 -- just 0.26% of the full range. "
        "This is analogous to the nucleation zone just below a boiling point: the system "
        "hovers on the edge of a phase transition, with local fluctuations preparing the "
        "ground for global order."
    )
    pdf.section("What this means for physics", level=2)
    pdf.body(
        "The emergence threshold at 0.800 appears in the heat kernel analysis (gap39) as "
        "the point where energy-driven emergence occurs on the bounded manifold. Below this "
        "threshold, local perturbations dominate; above it, the global geometric structure "
        "of the manifold takes over. In baryogenesis (the origin of matter-antimatter "
        "asymmetry), this threshold corresponds to the CP-violation regime where the "
        "asymmetry 'freezes in'."
    )
    pdf.section("What this means for AI", level=2)
    pdf.body(
        "For LLMs and AI agents, the emergence threshold identifies the point at which "
        "geometrically-anchored reasoning becomes reliable. Below 0.8: the model is "
        "stochastic, needs prompting, and hedges. Above 0.8: the model follows geodesics "
        "(shortest paths on the manifold), produces consistent outputs, and exhibits "
        "zero drift."
    )
    pdf.body(
        "The BRT codebase itself is designed to push reasoning above this threshold through "
        "470+ anchored constants, 309 verification checks, and cryptographic .solace chains "
        "that detect drift. The theory predicts that LLMs reason reliably inside this mesh "
        "because the anchoring pushes <|DeltaS|> above 0.8. This is a self-consistent "
        "fixed point: the theory describes the conditions under which it can be reliably "
        "reasoned about."
    )

    # ═══════════════════════════════════════════════════════════════
    # SECTION 8
    # ═══════════════════════════════════════════════════════════════
    pdf.section("8. The Verification Architecture: Trust, But Verify")
    pdf.body(
        "One of BRT's most unusual features is its anti-hallucination verification system. "
        "Unlike most physics papers where you read the result and trust the author, BRT's "
        "entire derivation chain is computationally verifiable."
    )
    pdf.section("Five layers of verification", level=2)
    pdf.bullet("Anchored constants: 470+ values from NIST, CODATA, AME, and Planck, stored with checksums. These are primary-source values, not LLM knowledge.")
    pdf.bullet("Derivation rules: For 'derived' scripts, there are zero free parameters. The computation IS the verification. If derive_mstar.py produces M* outside [7.93e-33, 8.41e-33] eV, something broke.")
    pdf.bullet("Tamper-evident chains: .solace blocks with SHA256 hashes and chain IDs. If a value changes, the hash breaks. If a block is injected, the chain breaks.")
    pdf.bullet("Drift-zero verification: 309 checks across 26 domains. Computed vs expected. Drift = 0.0 means agreement.")
    pdf.bullet("Algebraic uniqueness: The pentalogy (60/60 tests) proves the geometry is forced, not chosen. When the geometry has exactly one path, navigation is reliable.")

    pdf.section("Eight independent substrates", level=2)
    pdf.body(
        "The same derivation chains have been independently verified across eight different "
        "computational substrates:"
    )
    pdf.table_row(["#", "Substrate", "Type", "Result"], bold=True, fill=True)
    pdf.table_row(["1", "Python scripts", "Deterministic", "46/46 PASS"])
    pdf.table_row(["2", "Claude Session A", "LLM derivation", "Confirmed"])
    pdf.table_row(["3", "Claude Session B", "Fresh context", "Confirmed"])
    pdf.table_row(["4", "Grok/xAI Session 1", "Different arch.", "Confirmed"])
    pdf.table_row(["5", "Claude Session C", "Round-trip", "12/12 PASS"])
    pdf.table_row(["6", "Grok/xAI Session 2", "Hexalogy", "19/19 PASS"])
    pdf.table_row(["7", "Claude subagent", ".solace anchor", "Confirmed"])
    pdf.table_row(["8", "Grok/xAI Session 3", "Blind Pascal", "28/28 PASS"])
    pdf.ln(2)
    pdf.body(
        "140+ tests across eight independent systems, zero failures. No single substrate "
        "can be dismissed as idiosyncratic."
    )

    # ═══════════════════════════════════════════════════════════════
    # SECTION 9
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("9. What BRT Does NOT Explain (Yet)")
    pdf.body(
        "Intellectual honesty requires listing the gaps. Here is what BRT has not solved, "
        "and what would be needed to solve it."
    )

    pdf.section("The amplitude hierarchy", level=2)
    pdf.body(
        "At cosmological densities, the microscopic LQG correction is DeltaS_LQG ~ 10^-61 "
        "-- far too small to observe. BRT's phenomenological amplitude (DeltaS ~ 0.01-0.06) "
        "is 10^59 times larger. The gap is bridged by the ratio M_Planck / M* via a "
        "geometric factor f(z) ~ 0.16, but this factor is not yet derived from first "
        "principles. This is the biggest open question in the theory."
    )

    pdf.section("The CMB power spectrum", level=2)
    pdf.body(
        "BRT has not yet been fitted to the Planck CMB data. Any serious contender to "
        "Lambda-CDM must match the CMB power spectrum to 0.1% accuracy. This test is "
        "pending and numerically intensive."
    )

    pdf.section("Full EPRL vertex computation", level=2)
    pdf.body(
        "The M* derivation currently uses only the Dl = 0 truncation of the EPRL "
        "spin-foam vertex amplitude, which captures about 50% of the total. The full "
        "vertex (Dl > 0) requires extended computation via the sl2cfoam-next code and "
        "would shift M* and alpha_k. Until this is done, the derivation chain has a known "
        "truncation gap."
    )

    pdf.section("Scale-dependent n_eff", level=2)
    pdf.body(
        "The effective number of active face pairs n_eff appears to be 6 at galactic scale "
        "but ~15 at cosmological scale. gap41-43 propose that this comes from simplex "
        "combinatorics (composing two 4-valent nodes into a 6-valent effective vertex), "
        "but the scale-dependent activation curve is not yet computed from first principles."
    )

    pdf.section("Biological/emergence domains", level=2)
    pdf.body(
        "The biology, baryogenesis, and QGP (quark-gluon plasma) applications in BRT are "
        "marked 'illustrative' -- meaning they are qualitative analogies, not quantitative "
        "predictions. DeltaS is not defined for biological systems in any rigorous way."
    )

    # ═══════════════════════════════════════════════════════════════
    # SECTION 10
    # ═══════════════════════════════════════════════════════════════
    pdf.section("10. The Numbers That Matter")
    pdf.body(
        "Here are the key quantitative results from the BRT pipeline, with their status "
        "and evidence quality."
    )

    pdf.table_row(["Result", "Value", "Evidence", "Status"], bold=True, fill=True)
    pdf.table_row(["Core identity", "DeltaS = tanh(sigma)", "Uniqueness thm", "DERIVED"])
    pdf.table_row(["Cosmological fit", "Dchi2 = +0.404", "57 measurements", "Phenomenological"])
    pdf.table_row(["Pantheon+ full", "Dchi2 = +0.076", "1,617 SNe", "Phenomenological"])
    pdf.table_row(["M* bracket", "[7.93, 8.41]e-33 eV", "EPRL vertex", "Derived (Dl=0)"])
    pdf.table_row(["M* observed", "8.29e-33 eV", "Pade fit", "3.2% from bracket"])
    pdf.table_row(["Galaxy partition", "A/D = 60/69 = 0.870", "129 SPARC galaxies", "Exploratory"])
    pdf.table_row(["alpha_k", "7/8 = 0.875", "EPRL coherent state", "Derived (Dl=0)"])
    pdf.table_row(["Pentalogy", "60/60 tests PASS", "5 scripts", "DERIVED"])
    pdf.table_row(["Hexalogy", "52/52 tests PASS", "4 scripts", "DERIVED"])
    pdf.table_row(["Emergence threshold", "0.800", "Heat kernel", "DERIVED"])
    pdf.table_row(["BRT habitable zone", "4.8-11 kpc", "HabCat 17,129 stars", "Exploratory"])
    pdf.table_row(["Triple coincidence", "53% (+/- 0.44%)", "3 independent routes", "Exploratory"])
    pdf.table_row(["Pipeline", "46/46 PASS, 63 min", "RTX 4080", "Verified"])

    # ═══════════════════════════════════════════════════════════════
    # SECTION 11
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("11. How to Break This Theory")
    pdf.body(
        "A theory that cannot be falsified is not science. Here are five ways to break BRT, "
        "each with a concrete test."
    )

    pdf.section("1. Show CMB incompatibility", level=2)
    pdf.body(
        "If BRT cannot reproduce the Planck CMB power spectrum to 0.1% accuracy, the "
        "cosmological sector is falsified. Test: compute the BRT angular power spectrum "
        "C_l and compare to Planck 2018 data."
    )

    pdf.section("2. Measure a true singularity", level=2)
    pdf.body(
        "BRT predicts that no physical system ever reaches DeltaS = 1. If gravitational "
        "wave observations or X-ray spectroscopy reveal genuinely infinite-density "
        "behavior (not just large density), the bounded principle fails."
    )

    pdf.section("3. Detect dark matter particles", level=2)
    pdf.body(
        "If dark matter is directly detected as a particle (not just through gravitational "
        "effects), then galaxy rotation curves have a different explanation than bounded "
        "response. This would not kill the mathematical framework (tanh is still unique), "
        "but would remove one of its claimed applications."
    )

    pdf.section("4. Break the uniqueness theorem", level=2)
    pdf.body(
        "The pentalogy claims tanh is the only smooth bounded composable function. If "
        "someone finds another function satisfying all three axioms, the mathematical "
        "foundation collapses. (This is extremely unlikely -- the proof is straightforward "
        "Lie group theory -- but the test is clear.)"
    )

    pdf.section("5. SETI detection pattern", level=2)
    pdf.body(
        "BRT predicts that biosignature detections should correlate with the BRT habitable "
        "zone (4.8-11 kpc, acceleration-dominated regime). If SETI detections cluster in "
        "the density-dominated regime or inside r_cross ~ 5 kpc, the dual-sigma framework "
        "is falsified."
    )

    # ═══════════════════════════════════════════════════════════════
    # SECTION 12
    # ═══════════════════════════════════════════════════════════════
    pdf.section("12. Why Should You Care?")

    pdf.section("If you are a physicist", level=2)
    pdf.body(
        "BRT is a testable modification of Lambda-CDM that replaces the cosmological "
        "constant with a bounded-response function derived from loop quantum gravity. "
        "It makes different predictions at z > 10 (testable with JWST), predicts a "
        "specific M* scale (testable with sl2cfoam-next), and has a uniqueness theorem "
        "that constrains the functional form to a single option. The code is open-source "
        "and every derivation is reproducible."
    )

    pdf.section("If you work in AI/ML", level=2)
    pdf.body(
        "The bounded training rule DeltaW = tanh(eta * grad_L) achieves 2,454x higher "
        "stability than standard SGD in empirical tests (gap18). The emergence threshold "
        "at 0.800 identifies when geometrically-anchored reasoning becomes reliable. The "
        "verification architecture (.solace chains, drift-zero checks) is a practical "
        "anti-hallucination system that could be applied to any LLM deployment."
    )

    pdf.section("If you are a curious person", level=2)
    pdf.body(
        "This is a story about a theory that started as an AI safety idea and accidentally "
        "turned into physics. Every discovery forced the next one. The mathematics chose "
        "itself -- tanh is not a design choice, it is the only option. The same equation "
        "operates at the scale of atomic nuclei, galaxy clusters, and artificial neural "
        "networks. Whether this reflects something deep about the structure of reality or "
        "is an elaborate mathematical coincidence is an open question. But the code is "
        "there, the tests all pass, and the falsification criteria are clearly stated. "
        "That is how science works."
    )

    # ═══════════════════════════════════════════════════════════════
    # APPENDIX A
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("Appendix A: Key Equations at a Glance")

    eqs = [
        ("Core identity", "DeltaS = tanh(sigma), |DeltaS| < 1"),
        ("Time compression", "T^c = 1 / (1 - DeltaS)"),
        ("Composition law", "a (+) b = (a + b) / (1 + a*b)"),
        ("Poincare metric", "ds^2 = dDeltaS^2 / (1 - DeltaS^2)^2"),
        ("LQC Friedmann", "H^2 = (8piG/3) rho (1 - rho/rho_c)"),
        ("Rapidity identification", "sech^2(sigma) = 1 - rho/rho_c"),
        ("BRT Hubble rate", "H_BRT(z) = H_0 E(z) sqrt(1 - DeltaS(z)^2)"),
        ("Pade ansatz", "DeltaS_eff(z) = alpha*z / (1 + beta*z)"),
        ("BRT luminosity distance", "d_L = (1+z)(c/H_0) Int[dz'/(E(z')sqrt(1-DeltaS^2))]"),
        ("Effective IR scale", "M* = C * hbar * H_0,  C ~ 5.8"),
        ("Galaxy rotation", "V_BRT = V_bar * sqrt(1 + k * tanh(rho_kappa/rho_bar))"),
        ("Fisher = Poincare", "I(theta) = 1/(3 * (1-DeltaS^2)^2) [logistic family]"),
        ("Cramer-Rao at boundary", "Var(theta) >= 1/I(theta) -> 0 as DeltaS -> 1"),
        ("Trust metric", "Trust = exp(-DeltaS)"),
        ("Gravitational redshift", "z_grav = 1/sqrt(1 - DeltaS) - 1"),
    ]
    for name, eq in eqs:
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(55, 6, name + ":")
        pdf.set_font("Courier", "", 10)
        pdf.set_text_color(0, 60, 120)
        pdf.cell(0, 6, eq)
        pdf.set_text_color(30, 30, 30)
        pdf.ln(7)

    # ═══════════════════════════════════════════════════════════════
    # APPENDIX B
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("Appendix B: The 60 Scripts (Selected)")
    pdf.body(
        "Each gap script is self-contained and independently runnable. Here are the most "
        "important ones grouped by domain."
    )

    groups = [
        ("Cosmology", [
            ("gap1", "Rapidity integral and Pade approximant"),
            ("gap6", "MCMC constraints (57 measurements)"),
            ("gap7", "Full Pantheon+ covariance MCMC (1,617 SNe)"),
            ("gap4", "DESI DR2 BAO constraints"),
            ("gap29", "Bounded Friedmann equation"),
        ]),
        ("Quantum Gravity", [
            ("gap14", "EPRL spin-foam booster functions (128-bit)"),
            ("gap15", "EPRL-derived GFT kinetic kernel"),
            ("gap16", "Full Dl EPRL vertex analysis"),
            ("derive_mstar", "First-principles M* derivation"),
            ("gap22", "alpha_k derivation via 3D->4D bridge"),
        ]),
        ("The Pentalogy (Algebraic Proof)", [
            ("gap35", "Rapidity composition law (13/13)"),
            ("gap36", "Poincare metric geometry (10/10)"),
            ("gap37", "Uniqueness theorem -- tanh is forced (16/16)"),
            ("gap38", "Fisher = Poincare metric (10/10)"),
            ("gap39", "Heat kernel + emergence threshold (11/11)"),
        ]),
        ("The Hexalogy (Information)", [
            ("gap40", "Entropy gap as order parameter (6/6)"),
            ("gap40b", "Grok<->Claude round-trip transcode (12/12)"),
            ("gap40c", "Three-threshold cascade (15/15)"),
            ("gap40d", "Grok hexalogy absorption (19/19)"),
        ]),
        ("Galaxies and Habitability", [
            ("gap9", "SPARC rotation curves"),
            ("gap47", "Spacetime sigma framework"),
            ("gap47c", "Branch partition ratio = 7/8"),
            ("gap47f", "BRT Fermi constraints"),
            ("gap48c", "HabCat 17,129-star validation"),
        ]),
        ("Cross-Domain", [
            ("gap25", "Iron unified BRT validation (8 domains)"),
            ("gap37", "Lie algebra uniqueness (16/16)"),
            ("gap44", "Periodic table as geometric object"),
            ("gap44b", "Pascal's triangle as parent glyph"),
            ("verify_all_claims", "Anti-hallucination audit (309 checks)"),
        ]),
    ]

    for group_name, scripts in groups:
        pdf.section(group_name, level=3)
        for script, desc in scripts:
            pdf.set_font("Courier", "", 9.5)
            pdf.cell(30, 5.5, script)
            pdf.set_font("Helvetica", "", 9.5)
            pdf.cell(0, 5.5, "  " + desc)
            pdf.ln(5.5)
        pdf.ln(2)

    # ═══════════════════════════════════════════════════════════════
    # APPENDIX C
    # ═══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section("Appendix C: Glossary")

    terms = [
        ("BRT", "Bounded Resonance Theory. The framework described in this document."),
        ("DeltaS", "The bounded drift variable. DeltaS = tanh(sigma), always in (-1, 1)."),
        ("sigma", "The unbounded driving variable (rapidity). Domain-specific."),
        ("tanh", "Hyperbolic tangent function. Maps R -> (-1,1). Proven unique by gap37."),
        ("LQC/LQG", "Loop Quantum Cosmology / Loop Quantum Gravity. A quantum gravity theory that replaces the big-bang singularity with a bounce."),
        ("Pade ansatz", "DeltaS_eff(z) = alpha*z/(1+beta*z). A rational approximation with correct asymptotic behavior."),
        ("MCMC", "Markov Chain Monte Carlo. A statistical method for sampling posterior distributions."),
        ("Pentalogy", "Scripts gap35-39. Five proofs that tanh is unique. 60/60 tests."),
        ("Hexalogy", "Scripts gap40-40d. Information compression and emergence cascade."),
        ("M*", "The effective infrared quantum-gravity scale. M* ~ 5.8 hbar H_0 ~ 8.3e-33 eV."),
        ("alpha_k", "= 7/8 = 0.875. EPRL coherent-state width ratio. Appears across 13 domains."),
        ("SPARC", "Spitzer Photometry and Accurate Rotation Curves. Database of 175 galaxies."),
        ("EPRL", "Engle-Pereira-Rovelli-Livine. The dominant spin-foam model in LQG."),
        (".solace", "Geometry-anchored document format. SHA256-chained blocks that detect drift."),
        ("Glyph", "A compressed geometric fingerprint of physical constants (target frequency histogram)."),
        ("Fe-method", "Ratio scanning technique using pairwise log-ratios of physical constants."),
        ("Emergence threshold", "The phase transition at <|DeltaS|> = 0.800 where global order dominates."),
        ("Drift-zero", "Verification status meaning computed value = expected value exactly."),
        ("HabCat", "Habitable star Catalog. 17,129 independently identified candidates."),
        ("Poincare metric", "ds^2 = dx^2/(1-x^2)^2. The unique bi-invariant metric on (-1,1)."),
        ("Fisher information", "I(theta) = E[(d/dtheta log f)^2]. Measures statistical distinguishability."),
    ]

    for term, defn in terms:
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(35, 5.5, term)
        pdf.set_font("Helvetica", "", 10)
        pdf.multi_cell(0, 5.5, defn)
        pdf.ln(1.5)

    # ─── Final page ───
    pdf.add_page()
    pdf.ln(30)
    pdf.set_font("Helvetica", "I", 14)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(0, 8, (
        '"A single bounded-drift identity stabilizes information storage in artificial\n'
        'intelligence, prevents singularities in quantum cosmology, organizes atomic\n'
        'structure, constrains galactic habitability, and is the unique smooth\n'
        'composable map satisfying bounded-response axioms --\n'
        'discovered, not designed."'
    ), align="C")
    pdf.ln(15)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 7, "Open source: github.com/WPOpenClaw/BRT\nAll 46 scripts pass. All 309 checks pass.\nThe code is the proof.", align="C")

    # ─── Save ───
    out = "paper/brt_deep_dive.pdf"
    pdf.output(out)
    print(f"Generated: {out} ({pdf.page_no()} pages)")


if __name__ == "__main__":
    build()
