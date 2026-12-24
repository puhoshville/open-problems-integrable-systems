# Section 4 — Billiards, Birkhoff conjecture, pentagram and noncommutative maps

[← All problems](README.md)

*Literature checked up to 24 Dec 2026. "Read theorem" = the theorem statement was opened and compared with the wording of the problem; no proofs were verified, except that 4.6 is checked in Lean. "Our remark" = our own deduction, not a citation.*

> **Caveat on the OpenAI preprints (affects 4.1, 4.8, 4.9).** Two long manuscripts dated Sept 2026, author given only as "OpenAI" (to be treated as predominantly AI-written), claim the smooth Birkhoff conjecture. They are unrefereed, not on arXiv, and we found no independent verification, formalisation or refutation.

<a id="p4-1"></a>

### 4.1 — Birkhoff conjecture (neighbourhood of the boundary foliated by caustics)
- **Status:** `SOLVED (claimed, unrefereed)`; without that claim it is `PARTIAL`
- **Confidence:** high that the claim exists and covers the C^∞, positively curved case; no opinion on whether the proof is correct
- **Problem:** If a neighbourhood of the boundary of a strictly convex planar billiard table is foliated by caustics, the table is an ellipse.
- **What is known:**
  - Claimed full result: ["Rigidity of Smooth Billiards with a Continuous Caustic Collar" (OpenAI, 24 Sep 2026, 146 pp.)](https://github.com/openai/math/tree/main/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026). Thm 1.2: C^∞ boundary, positive curvature, a continuous collar of smooth closed convex caustics near the boundary ⇒ ellipse. Read theorem. The companion "Continuous Phase Foliations Create Analytic Caustic Collars" (27 pp., depends on the first), Thm 1.1, needs only a continuous foliation of a grazing annulus of phase space by invariant essential curves. Read theorem. [Ledger entry: "proof claimed", no Lean](https://thsis.org/ledger/openai-math-147).
  - Best refereed global result: [Bialy, Mironov, 2022, arXiv:2008.03566](https://arxiv.org/abs/2008.03566) (Annals 196, 389–413). γ is C², centrally symmetric, positively curved; there is an invariant curve of rotation number 1/4 made of 4-periodic orbits, and the region between it and the boundary is foliated by continuous rotational invariant curves ⇒ ellipse. Read theorem.
  - Near centrally symmetric tables: [Kaloshin, Koudjinan, Zhang, 2024, arXiv:2306.12301](https://arxiv.org/abs/2306.12301) (GAFA 34). Tables C⁵-close to a centrally symmetric C^m one (m ≥ 40), with an integrable 1/3 caustic and either the 4-rational or the C⁰ integrability condition ⇒ ellipse. Read theorem.
  - Near ellipses: [Kaloshin, Sorrentino, 2018, arXiv:1612.09194](https://arxiv.org/abs/1612.09194) (Annals 188). Read only as summarised in later papers.
  - Complex-algebraic caustics: [Glutsyuk, 2026, arXiv:2509.11257](https://arxiv.org/abs/2509.11257) (Regul. Chaotic Dyn. 31). A C² nonlinear curve having a *complex* algebraic caustic is a conic. Read theorem. The same paper says Birkhoff was still open even for ovals of algebraic curves.
  - The survey [Bialy, Mironov, 2025, arXiv:2510.03790](https://arxiv.org/abs/2510.03790) called the conjecture "unsolved in full generality"; it predates the OpenAI texts.
- **What remains:** Independent verification of the claimed proof. Not covered even by the claim: finite smoothness (C^k) and boundaries with points of zero curvature.
- **Next step for us:** Audit the 146-page proof: extract the lemma dependency graph and test the key identities on ellipses and on perturbed ellipses. Tractability: medium for locating a gap or gaining confidence, low for an independent proof.

<a id="p4-1x"></a>

### 4.1′ (unnumbered) — Generalised Birkhoff conjecture: any foliated open subset
- **Status:** `OPEN` globally; `PARTIAL` near noncircular ellipses
- **Confidence:** medium (the main partial result is a preprint)
- **Problem:** If some open subset of the table (not necessarily adjacent to the boundary) is foliated by caustics, the table is an ellipse.
- **What is known:** [Huang, 2026, arXiv:2610.24848](https://arxiv.org/abs/2610.24848), preprint, declares AI assistance. Fix a noncircular ellipse E₀ and any nonempty open interval I ⊂ (0,1/2). A C¹-small perturbation, bounded in H^r with r > 11/2, that has an integrable rational caustic for every rational in I is an ellipse (Thm 1.2). Read theorem.
- **What remains:** Everything away from ellipses, and neighbourhoods of the circle. The OpenAI theorems need the foliation to reach the boundary, so they do not apply.
- **Next step for us:** Test whether Huang's argument survives E₀ → circle; first compute the linearised operator restricted to I at the circle. Tractability: medium.

<a id="p4-2"></a>

### 4.2 — Outer billiards: whole exterior foliated by invariant curves
- **Status:** `SOLVED`
- **Confidence:** high (refereed; hypotheses match)
- **Problem:** If the exterior of an outer billiard table is foliated by invariant curves, the table is an ellipse.
- **What is known:** [Bialy, 2024, arXiv:2306.12494](https://arxiv.org/abs/2306.12494) (J. Mod. Dyn. 20, 51–65). γ is C², strictly convex, positively curved; the whole exterior is foliated by continuous rotational invariant curves ⇒ ellipse. Read theorem.
- **What remains:** The local version, where only a neighbourhood of γ (or of infinity) is foliated. Listed as open in [Bialy et al., 2022, arXiv:2110.10750](https://arxiv.org/abs/2110.10750) and in arXiv:2510.03790.
- **Next step for us:** Attack the local version for centrally symmetric γ, imitating the 1/4-caustic argument of Bialy–Mironov. Tractability: medium.

<a id="p4-3"></a>

### 4.3 — Tabachnikov's projective (dual billiard) conjecture
- **Status:** `PARTIAL` (open for smooth foliations)
- **Confidence:** high (still stated as a conjecture in May 2026)
- **Problem:** γ ⊂ RP² is a smooth closed strictly convex curve; an exterior neighbourhood is foliated by convex closed curves including γ, and the foliation induces a projective involution on every tangent line of γ. Then γ is an ellipse and the foliation is a pencil of conics.
- **What is known:**
  - [Glutsyuk, arXiv:2112.07056](https://arxiv.org/abs/2112.07056) (Invent. Math. 245 (2026), doi 10.1007/s00222-026-01422-8). Thm 1.11: true if γ is C⁴ and the foliation has a rational first integral. Read theorem.
  - [Glutsyuk, 2026, arXiv:2605.24434](https://arxiv.org/abs/2605.24434), preprint: restates the conjecture as open with this partial answer. Read introduction.
- **What remains:** The smooth or continuous case with no algebraic first integral. By Remark 1.10 of 2112.07056 the conjecture implies the Birkhoff conjecture and its constant-curvature and outer versions, so the OpenAI claim covers at most one special case of it.
- **Next step for us:** Study the linearised problem at the circle: which deformations of the involution field keep a foliation to second order? Tractability: low for the conjecture, medium for a perturbative version.

<a id="p4-4"></a>

### 4.4 — Algebraic Birkhoff conjecture for outer billiards in constant curvature
- **Status:** `SOLVED` by a published theorem **plus a short reduction of ours** that has not been externally checked
- **Confidence:** medium-high; we found no paper stating it explicitly for curved outer billiards
- **Problem:** Prove that an outer billiard on the sphere or hyperbolic plane with an algebraic (polynomial) first integral has a conic as its table.
- **What is known:**
  - [Glutsyuk, arXiv:2112.07056](https://arxiv.org/abs/2112.07056), Thm 1.16: any C⁴ nonlinear germ whose dual billiard is rationally integrable is a conic. Read theorem.
  - **Our remark (reduction).** Project the surface centrally to RP². On a tangent geodesic the outer billiard map is θ ↦ −θ, i.e. t ↦ −t with t = tan θ (tanh in the hyperbolic case). This is a projective involution, so the map is a dual billiard. It is linear on the ambient 2-plane, so the even and odd parts of a polynomial integral are separately invariant; the even part, or the square of the odd part, divided by a power of ⟨x,x⟩ is a rational integral on RP². Glutsyuk's theorem then applies.
  - **Our remark (converse).** t ↦ −t swaps the points t = ±i of the absolute, so every conic is integrable, with invariant pencil spanned by the conic and the absolute.
  - Euclidean polynomial case: Glutsyuk–Shustin (as cited in 2112.07056). Inner constant-curvature case: [Glutsyuk, 2021, arXiv:1706.04030](https://arxiv.org/abs/1706.04030) (JEMS 23); not opened.
- **What remains:** Curves of class below C⁴, piecewise smooth curves, and integrals that are algebraic but not rational (see 4.5(ii)).
- **Next step for us:** Write the reduction up as a 2–3 page note, after asking whether experts regard it as known. Tractability: high.

<a id="p4-5"></a>

### 4.5 — Conjecture 4.3 with (i) a rational, (ii) an algebraic first integral
- **Status:** `PARTIAL`: (i) `SOLVED`, (ii) `OPEN`
- **Confidence:** (i) high; (ii) medium (no resolving work found, no source confirming it open by name)
- **Problem:** Prove Conjecture 4.3 when the foliation admits a rational, or an algebraic, first integral.
- **What is known:**
  - (i) [Glutsyuk, arXiv:2112.07056](https://arxiv.org/abs/2112.07056), Thm 1.11, γ of class C⁴. Read theorem. Germs also admit "exotic" non-pencil foliations, which do not occur on closed curves.
  - (ii) [Glutsyuk, 2026, arXiv:2509.11257](https://arxiv.org/abs/2509.11257), Thm 1.25: a C⁴ curve whose projective billiard has at least two different *complex* caustics is a conic. Read theorem. Its Remark 1.5 warns that the complexification of a real algebraic caustic need not be a complex caustic.
- **What remains:** (ii) reduces to controlling branches: the involution might send one branch of the complexified invariant curve to a different curve.
- **Next step for us:** Take an integral of degree 2 over the rational functions, so leaves lie on curves with two branches, and check whether branch switching is possible. Tractability: medium.

<a id="p4-5x"></a>

### 4.5′ (unnumbered) — Magnetic billiards: algebraic non-integrability for every field strength
- **Status:** `PARTIAL`
- **Confidence:** medium (the strongest result is a recent preprint)
- **Problem:** Bialy–Mironov proved that a noncircular magnetic Birkhoff billiard is not algebraically integrable for all but finitely many constant field strengths. Remove the exceptions.
- **What is known:**
  - Original result: [Bialy, Mironov, 2016, arXiv:1605.03372](https://arxiv.org/abs/1605.03372) (J. Phys. A 49), Cor. 1.6. Read theorem.
  - Strong field, all but finitely many values: [Bialy, Mironov, Shalom, 2020, arXiv:2001.02119](https://arxiv.org/abs/2001.02119) (J. Geom. Phys. 154).
  - No exceptions in the strong-field regime: [Bhandari, 2026, arXiv:2609.18937](https://arxiv.org/abs/2609.18937), preprint, discloses AI assistance. C^∞ boundary, Larmor radius below half of the paper's threshold r₀(γ), nonconstant polynomial integral ⇒ circle. Read theorem.
  - Different notion of integrability: total integrability with a weak constant field 0 < B < min k ⇒ circle (survey arXiv:2510.03790, Thm 15).
- **What remains:** Exceptional values outside the strong-field regime. The non-algebraic question, total integrability in a strong field, is open per [Bialy, 2026, arXiv:2602.12896](https://arxiv.org/abs/2602.12896).
- **Next step for us:** In the weak-field range, compute the exceptional field values allowed by Bialy–Mironov's Thm 1.5 for low-degree integrals and exclude them one by one. Tractability: medium-high.

<a id="p4-6"></a>

### 4.6 — Billiard locally conjugate to a rigid rotation (Treschev)
- **Folder:** [solutions/4.6-treschev-billiard](../solutions/4.6-treschev-billiard/)
- **Status:** `SOLVED`: **yes**, for every Diophantine angle. Proof formally verified in Lean 4 in [puhoshville/treschev-billiard](https://github.com/puhoshville/treschev-billiard); the papers are not peer reviewed yet
- **Confidence:** high. The Lean project has no `sorry`, and we confirmed on 24 December 2026 (commit `8e179e0`) that the main theorems use only the standard axioms `propext`, `Classical.choice` and `Quot.sound`. What a reader still has to check is that the formal statements say what is meant. This is our own work, so an outside reading is welcome.
- **Problem:** For a table with the symmetry of an ellipse and a 2-periodic orbit on the y-axis, can the billiard map be conjugate near that orbit to the rotation by some angle α?
- **What is known:**
  - *Convergence.* If λ = e^{iθ} satisfies |λ^s − 1| ≥ γ|s|^{−τ} for all integers s ≠ 0, the formal power series of the table has a positive radius of convergence and is the only formal solution, and the conjugacy to the rotation can be chosen convergent. Lean: `Treschev.treschev`.
  - *Actual tables, which is the question asked.* There is a compact strictly convex table, symmetric in both axes, with C^∞ boundary that is real analytic near the bounce points, whose billiard map near the 2-periodic orbit, composed with the central symmetry, is analytically conjugate to the rotation by θ. The second iterate is conjugate to the rotation by 2θ. The table is not an ellipse near the bounce points. Lean: `Treschev.billiard`.
  - *Any dimension.* The same convergence and uniqueness for billiards in R^{n+1} symmetric in all coordinate hyperplanes, n ≥ 1. This is Conjecture 1 of [Treschev, arXiv:1612.00187](https://arxiv.org/abs/1612.00187). Lean: `Treschev.N.treschev_conjecture`. For n ≥ 2 the step from the series to actual domains, and the derivation of the equation from the reflection law, have ordinary proofs in the second paper and are not checked in Lean.
  - *Earlier work.* Numerical evidence by Schastnyy and Treschev (quoted in the 2018 list). [Wang, Zhang, 2022, arXiv:2211.03182](https://arxiv.org/abs/2211.03182), preprint as far as we saw: a formal solution exists for every irrational angle, and for Diophantine angles it is Gevrey of order 1+α for any α > 5/4; they left convergence open. Read theorem.
- **What remains:** Nothing for the question as worded. Related questions the theorem does not cover: irrational angles that are not Diophantine, and the behaviour of these tables away from the periodic orbit.
- **Next step for us:** Outside review of the papers. Then try angles under a weaker arithmetic condition (Brjuno type), and look for divergence at Liouville angles.

<a id="p4-7"></a>

### 4.7 — Two rational caustics with different rotation numbers
- **Status:** `OPEN` (perturbative negative results near the circle only)
- **Confidence:** medium-high for inner billiards; medium for outer (search only)
- **Problem:** Are there non-elliptic plane billiards with rational caustics of two different rotation numbers? Same for outer billiards.
- **What is known:**
  - [Kaloshin, Koudjinan, 2021, arXiv:2107.03499](https://arxiv.org/abs/2107.03499), preprint as far as we saw. A deformation of the disc, C³ with analytic first-order term, preserving both the 1/2 and 1/(2l+1) caustics is trivial. Read theorem. It calls the question "still widely open".
  - Earlier symmetric analytic case for 1/2 and 1/3: [Kaloshin, Zhang, 2017, arXiv:1711.10541](https://arxiv.org/abs/1711.10541) (DCDS 39); abstract only.
  - [Koudjinan, Ramírez-Ros, arXiv:2503.07488](https://arxiv.org/abs/2503.07488) (to appear in ETDS): necessary and sufficient conditions for persistence of a p/q caustic to any order in the deformation. Read theorem. Its §6.1 lists Question 4.7 as an open problem.
  - A [2022 talk by Koudjinan](https://ista.ac.at/en/news-events/event/?eid=3784) (with Kaloshin and Zhang) announced that periods 2 and 3 cannot coexist near the circle, and that there "may be" infinitely many deformations keeping periods 3 and 5 *up to a third-order error*. That is not an exact example. We found no paper.
- **What remains:** Any exact non-elliptic example, or a proof of rigidity for even one pair away from the circle. For outer billiards we found nothing.
- **Next step for us:** Use the recurrences of 2503.07488 to push the (1/3, 1/5) pair to orders 3–6 by computer algebra and see whether an obstruction appears. Then do the same for outer billiards, where that paper says the method extends. Tractability: medium-high.

<a id="p4-8"></a>

### 4.8 — q₀-rational integrability (Kaloshin)
- **Status:** `PARTIAL`; a global proof would follow from the claimed 4.1
- **Confidence:** high for the local results; low for the global consequence
- **Problem:** If a table has p/q-rational caustics for all 0 < p/q < 1/q₀, it is an ellipse.
- **What is known:**
  - Near ellipses of small eccentricity, q₀ = 3, 4, 5 (conditional for q₀ ≥ 6): [Huang, Kaloshin, Sorrentino, 2018, arXiv:1705.10601](https://arxiv.org/abs/1705.10601) (GAFA 28). As summarised in 2610.24848.
  - For each q₀ > 2, near every noncircular ellipse outside a locally finite set of eccentricities: [Koval, arXiv:2111.12171](https://arxiv.org/abs/2111.12171) (Invent. Math. 244). As summarised in 2610.24848.
  - Near noncircular ellipses, any open interval of rationals suffices: [Huang, 2026, arXiv:2610.24848](https://arxiv.org/abs/2610.24848), preprint. Read theorem.
  - Near centrally symmetric tables, rationals in (0,1/4] together with 1/3: [Kaloshin, Koudjinan, Zhang, 2024, arXiv:2306.12301](https://arxiv.org/abs/2306.12301). Read theorem.
  - **Our remark:** 2306.12301 also shows that smooth rational caustics at all rationals in (0,β) give a foliation near the boundary. The OpenAI theorem, if correct, would therefore imply 4.8 for C^∞ positively curved tables.
- **What remains:** An independently verified global result.
- **Next step for us:** Write out the implication "4.1 ⇒ 4.8" with exact regularity. Tractability: high for the implication, low for an unconditional global proof.

<a id="p4-9"></a>

### 4.9 — Invariant circles of periodic points for all rotation numbers in (0,1/2) (Bialy)
- **Status:** `PARTIAL`; would follow from the claimed companion to 4.1
- **Confidence:** medium
- **Problem:** If the billiard map has rotational invariant circles consisting of periodic points for all rotation numbers in (0,1/2), the table is an ellipse.
- **What is known:**
  - Innami's theorem (quoted in the problem list): convex *caustics* with rotation numbers tending to 1/2 ⇒ ellipse. The difficulty in 4.9 is that an invariant circle need not come from a convex caustic. Extending Innami to such curves is listed as open in [arXiv:2510.03790](https://arxiv.org/abs/2510.03790).
  - Centrally symmetric C² tables: follows from [Bialy, Mironov, 2022, arXiv:2008.03566](https://arxiv.org/abs/2008.03566), once the circles are completed to a foliation.
  - Claimed: the OpenAI companion theorem (see 4.1) uses invariant curves in phase space, not caustics, so it would apply directly to C^∞ positively curved tables.
- **What remains:** Tables without central symmetry, by a verified argument.
- **Next step for us:** Prove the Innami extension under a mild extra condition, e.g. invariant circles that are graphs with a uniform Lipschitz bound near rotation number 1/2. Tractability: medium.

<a id="p4-10"></a>

### 4.10 — Caustics with rotation numbers converging to ω ∈ (0,1/2) (Kaloshin)
- **Status:** `REFUTED` as literally worded (our remark); `PARTIAL` for the intended version with *rational* caustics
- **Confidence:** medium-high for the literal version; medium for the intended one
- **Problem:** Does a sequence of convex caustics with rotation numbers converging to some ω ∈ (0,1/2) force the table to be an ellipse?
- **What is known:**
  - **Our remark:** Lazutkin (1973) showed that every sufficiently smooth, strictly convex, positively curved table has convex caustics for a positive-measure set of Diophantine rotation numbers near 0 (quoted e.g. in the introduction of [arXiv:2503.07488](https://arxiv.org/abs/2503.07488)). Such a set has accumulation points ω ∈ (0,1/2), so the answer as worded is "no". The question presumably means caustics made of periodic orbits.
  - Rational version near a noncircular ellipse: [Huang, 2026, arXiv:2610.24848](https://arxiv.org/abs/2610.24848), preprint, Thm 12.2. Rational caustics with rotation numbers ⌈qρ\*⌉/q for all q ≥ N, plus a finite set, force an ellipse; their only accumulation point is ρ\*. Read theorem.
- **What remains:** The rational version for general tables, and for arbitrary rather than specially chosen sequences.
- **Next step for us:** State the corrected question explicitly in our notes, then ask how sparse Huang's sequence can be made. Tractability: medium.

<a id="p4-11"></a>

### 4.11 — Multidimensional billiards with invariant hypersurfaces (Bialy)
- **Status:** `PARTIAL`: outer billiards **answered yes**, inner billiards `OPEN`
- **Confidence:** medium-high (outer result published, with an explicit construction; inner case rests on the same paper calling it open)
- **Problem:** Are there convex non-ellipsoidal tables in dimension ≥ 3 whose billiard map has an invariant hypersurface in phase space? Same for multidimensional outer billiards.
- **What is known:** [Berezovik, Bialy, 2025, arXiv:2501.12165](https://arxiv.org/abs/2501.12165), Math. Ann. 394 (2026). For a symplectically self-polar convex body in R^{2n} with C¹ boundary, the outer billiard map has an invariant hypersurface made of centrally symmetric 4-periodic orbits; C^∞ examples not linearly symplectomorphic to the ball exist. Read theorem. The same paper says the question for inner billiards is open.
- **What remains:** The inner case. Also, for outer billiards, more than one invariant hypersurface or a foliation.
- **Next step for us:** Look for an inner analogue: a convex body in R³ with a codimension-one family of 4-periodic orbits. Count equations and unknowns first. Constant-width bodies do not work: their 2-periodic orbits have too small a dimension. Tractability: medium.

<a id="p4-12"></a>

### 4.12 — Commuting billiards (Glutsyuk, Tabachnikov)
- **Status:** `SOLVED`
- **Confidence:** high (refereed; hypotheses match)
- **Problem:** If the billiard maps of two nested closed convex hypersurfaces commute, they are confocal ellipsoids; also in spherical and hyperbolic geometry.
- **What is known:** [Glutsyuk, 2020, arXiv:1807.10567](https://arxiv.org/abs/1807.10567) (Pacific J. Math. 305, 577–595), Thms 1.2 and 1.7: true for C² nested strictly convex closed hypersurfaces in R^d, S^d, H^d, d ≥ 3. Read theorem. The planar case was known earlier (Glutsyuk, piecewise C⁴).
- **What remains:** The list's side request for a more geometric proof in the plane, and projective-billiard analogues.
- **Next step for us:** Low priority. A geometric planar proof is a self-contained small project. Tractability: medium.

<a id="p4-13"></a>

### 4.13 — Integrability of the pentagram maps T_{I,I} (Khesin, Soloviev)
- **Status:** `OPEN`; the companion conjecture that all T_{I,J} are Hamiltonian is `PARTIAL`
- **Confidence:** medium-high (no proof or refutation found by direct search)
- **Problem:** The maps T_{I,I} are completely integrable for every multi-index I.
- **What is known:**
  - Origin and numerics: [Khesin, Soloviev, 2015, arXiv:1404.6221](https://arxiv.org/abs/1404.6221) (J. Geom. Phys. 87). Read.
  - [Izosimov, 2022, arXiv:1803.00726](https://arxiv.org/abs/1803.00726) (Adv. Math. 404): Lax form and invariant Poisson structure for pentagram-type maps given by pairs of arithmetic progressions with the same difference. Read theorem.
  - [Izosimov, Khesin, 2023, arXiv:2203.07578](https://arxiv.org/abs/2203.07578) (Bull. LMS 55): all long-diagonal maps have a Lax form and Poisson-commuting spectral invariants. Read theorem. This settles some of the numerically integrable cases, e.g. the pair (2,2),(1,2), but **not** T_{I,I} with non-constant I such as (1,2). The authors say general (J,I) maps are "apparently not integrable".
  - Plane only: [Weinreich, 2025, arXiv:2512.10062](https://arxiv.org/abs/2512.10062), preprint. Infinitely many skew pentagram maps have dynamical degree 4, which is strong evidence of non-integrability. Read theorem.
  - **Our remark:** T_{I,I} is trivial for I = (k) and (m,…,m). By duality it is conjugate to its own inverse by index reversal, i.e. reversible. We checked this on random closed 17-gons mod a prime for six multi-indices in dimensions 3 and 4. We did not test integrability.
- **What remains:** Any T_{I,I} with non-constant I. The smallest case is d = 3, I = (1,2). An invariant Poisson structure for general T_{I,J} is also missing.
- **Next step for us:** Measure degree growth of T_{(1,2),(1,2)}, T_{(1,3),(1,3)} and larger I modulo primes. Quadratic growth supports the conjecture; exponential growth for one I would refute it. Then look for a refactorization form. Tractability: high for the experiment, medium for a Lax form.

<a id="p4-14"></a>

### 4.14 — Noncommutative leapfrog and pentagram maps (Retakh)
- **Status:** `PARTIAL`
- **Confidence:** medium-high
- **Problem:** Prove complete integrability of the noncommutative leapfrog map; define noncommutative pentagram maps, including higher-dimensional and Grassmannian ones, and prove their complete integrability.
- **What is known:**
  - Leapfrog: [Wang, Li, 2023, arXiv:2310.01993](https://arxiv.org/abs/2310.01993), preprint as far as we saw. Explicit map, Lax pair with spectral parameter, invariant noncommutative Poisson bracket, family in involution. Read theorem. Maximality of the family is left open.
  - Pentagram: [Ovenhouse, 2020, arXiv:1810.11742](https://arxiv.org/abs/1810.11742) (Adv. Math. 373). Noncommutative pentagram map, invariant bracket, invariants in involution; covers the Grassmann pentagram map. Read theorem. Independence and maximality are not addressed.
  - [Hand, Izosimov, 2025, arXiv:2405.06122](https://arxiv.org/abs/2405.06122), accepted to JEMS. Pentagram map in the projective plane over any stably finite ring, with Lax representation. Read theorem.
- **What remains:** (a) independence and maximality of the invariants, which first needs an agreed definition of "complete" in the noncommutative setting; (b) higher-dimensional noncommutative pentagram maps.
- **Next step for us:** Specialise to n×n matrices, count independent invariants numerically for small n and N-gons, and compare with half the dimension of a generic symplectic leaf. For (b), extend Hand–Izosimov to short-diagonal maps in P^d(R). Tractability: medium-high.
