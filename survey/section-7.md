# Section 7 — Integrability and quantisation

[← All problems](README.md)

<a id="p7-1"></a>

### 7.1 — Quantise an arbitrary classical integrable system with exact commutation
- **Status:** `OPEN` (toric and formal algebraic cases known)
- **Confidence:** high that the general case is open
- **Problem:** Given (p₁,…,pₙ), find exactly commuting semiclassical operators with these principal symbols.
- **What is known:**
  - Compact toric: [Charles, Pelayo, Vũ Ngọc, 2011, arXiv:1111.5985](https://arxiv.org/abs/1111.5985), Ann. Sci. ENS 2013 (abstract only; the survey credits it).
  - Formal in ħ, polynomial symbols: if the module H²(f) is torsion free, commuting lifts exist: [Garay, van Straten, 2008, arXiv:0802.1647](https://arxiv.org/abs/0802.1647), Mosc. Math. J. 10 (2010); read theorem (Thm 1). Already [78] in the survey.
  - Existence for semitoric systems is still posed as a problem in [Palmer, Pelayo, Tang, 2019, arXiv:1909.03501](https://arxiv.org/abs/1909.03501) §§1, 8.2 (read), citing Pelayo's 2023 problem list.
  - Special families: [Yu, 2026, arXiv:2612.33481](https://arxiv.org/abs/2612.33481) (minimal nilpotent orbits; preprint, abstract only).
- **What remains:** From formal or O(ħ^∞) commutation to exact commutation; any global obstruction.
- **Next step for us:** Compact semitoric systems: use the circle action to split into finite-dimensional blocks, then correct the second operator to commute exactly. Tractability: med for this case, low in general.

<a id="p7-2"></a>

### 7.2 — Detect independence of the principal symbols from the spectrum
- **Status:** `OPEN` in the literature; a short positive answer appears available
- **Confidence:** medium; no resolving work found (joint-spectrum and inverse-spectral searches)
- **Problem:** Given commuting self-adjoint semiclassical operators, decide from joint eigenvalues or eigenfunctions whether the symbols are independent almost everywhere.
- **What is known:** No paper found that addresses it. Related: [Pelayo, Vũ Ngọc, 2015, arXiv:1506.04591](https://arxiv.org/abs/1506.04591) (joint spectrum converges to the classical spectrum; abstract only).
- **What remains:** **[our remark, unverified]** With F=(p₁,…,pₙ) proper, a joint Weyl law says that (2πħ)ⁿ times the joint-eigenvalue counting measure, with multiplicity, converges to the push-forward F₍*₎(Liouville). By Sard and the coarea formula, the symbols are independent a.e. iff this limit measure is absolutely continuous with respect to Lebesgue measure. This would answer the eigenvalue version when F is proper.
- **Next step for us:** Write out the proof with precise hypotheses for both quantisations and check that it is not already recorded; then treat the spectrum as a set without multiplicity, and non-proper F. Tractability: high.

<a id="p7-3"></a>

### 7.3 — Bohr–Sommerfeld rules at focus-focus points in Berezin–Toeplitz quantisation
- **Status:** `OPEN`
- **Confidence:** high up to May 2024 (stated by experts); medium since then
- **Problem:** Establish singular Bohr–Sommerfeld rules, uniform near a focus-focus value, for Berezin–Toeplitz operators.
- **What is known:**
  - [Le Floch, Vũ Ngọc, 2021, arXiv:2104.06704](https://arxiv.org/abs/2104.06704) v4 (read) calls the rule "still conjectural for Berezin-Toeplitz operators".
  - Precise conjecture with numerics: [Le Floch, Pelayo, 2016, arXiv:1607.05419](https://arxiv.org/abs/1607.05419), J. Nonlinear Sci. 29 (2019), Conjecture 4.8 (read).
  - Pseudodifferential case is a theorem: [Vũ Ngọc, 1998, arXiv:math/9810137](https://arxiv.org/abs/math/9810137), CPAM 2000 (abstract only).
  - One degree of freedom, hyperbolic Toeplitz case: [Le Floch, 2013, arXiv:1309.5322](https://arxiv.org/abs/1309.5322), Anal. PDE 7 (2014) (title and journal only).
- **What remains:** The theorem itself.
- **Next step for us:** Microlocal normal form at the focus-focus point by a Toeplitz-to-pseudodifferential Fourier integral operator, then glue along the regular part of the fibre as in math/9810137. Tractability: med.

<a id="p7-4"></a>

### 7.4 — Quantum Chern class
- **Status:** `OPEN`
- **Confidence:** medium; no resolving work found (searches on quantum Chern class and quantum monodromy)
- **Problem:** Define a quantum analogue of the Duistermaat–Chern class and a way to detect it.
- **What is known:** Nothing beyond the survey's suggestion that it may appear as a phase on eigenfunctions rather than in the spectrum.
- **What remains:** Definition and detection. Lack of natural classical examples (6.8) is part of the difficulty.
- **Next step for us:** Take a regular T³-fibration with non-zero class, quantise it, and compute the cocycle formed by local shift operators between joint eigenspaces. Tractability: low–med.

<a id="p7-5"></a>

### 7.5 — Semitoric systems are determined by their joint spectrum (conjecture)
- **Status:** `SOLVED (claimed, unrefereed)` for simple systems with proper J; non-simple case not covered
- **Confidence:** high for simple systems (theorem read; accepted in later literature); no journal reference seen
- **Problem:** The semiclassical joint spectrum determines a semitoric system up to symplectic equivalence, and the system can be constructed from it.
- **What is known:**
  - Le Floch–Vũ Ngọc 2104.06704 v4 (115 pp.), Theorem 3.9 (read): the joint spectrum modulo O(ħ²) determines all invariants, **including the twisting index**, algorithmically, for pseudodifferential and Berezin–Toeplitz operators. Hypotheses: J proper, system simple.
  - Accepted as settling the simple case in Palmer 2510.05337 §7.3 and Palmer–Pelayo–Tang 1909.03501 §8.2 (both read).
- **What remains:** Non-simple systems. Palmer–Pelayo–Tang §8.3 calls the multiply-pinched case open and expects that non-isomorphic systems **can** share a joint spectrum. So the conjecture, read without "simple", is probably false.
- **Next step for us:** Construct two non-isomorphic systems with a double-pinched fibre and equal joint spectra modulo O(ħ²). Tractability: med.

<a id="p7-6"></a>

### 7.6 — Taylor series invariant directly at the focus-focus value
- **Status:** `PARTIAL`
- **Confidence:** high
- **Problem:** Compute the Taylor series invariant from the spectrum "at" the critical value, not by a limit of regular values.
- **What is known:**
  - Le Floch–Vũ Ngọc 2104.06704, Theorem 6.14 (read): explicit recovery of the full series, but by ħ→0 at regular values c, then c→c₀. This removes non-constructiveness, not the double limit.
  - [Pelayo, Vũ Ngọc, 2013, arXiv:1302.2260](https://arxiv.org/abs/1302.2260), Comm. Math. Phys. 329 (2014), Theorem 3.3 (read): uniqueness, assuming the Bohr–Sommerfeld rules.
- **What remains:** A formula using eigenvalues at distance O(ħ) from c₀.
- **Next step for us:** Do it for pseudodifferential operators, where the singular rule is known, by inverting the rule for eigenvalue spacings at c₀. Tractability: med–high there; the Toeplitz case waits on 7.3.

<a id="p7-7"></a>

### 7.7 — Is the singular Bohr–Sommerfeld ħ-series a spectral invariant
- **Status:** `OPEN`
- **Confidence:** medium; no resolving work found
- **Problem:** Does the joint spectrum determine the full formal ħ-series in the singular Bohr–Sommerfeld rule?
- **What is known:** Leading-order data are determined (1302.2260; 2104.06704). Nothing found on higher orders.
- **What remains:** All orders in ħ, including the ambiguity from the choice of normal form.
- **Next step for us:** Pseudodifferential case: assume two systems share a spectrum modulo O(ħ^∞) and compare the rules order by order. Tractability: med.

<a id="p7-8"></a>

### 7.8 — What symbol information the joint spectrum contains
- **Status:** `PROGRAMMATIC`
- **Confidence:** high
- **Problem:** Which symplectic invariants of (f₁,…,fₙ) can be computed from the semiclassical joint spectrum?
- **What is known:**
  - Classical spectrum F(M): Pelayo–Vũ Ngọc 1506.04591 (abstract only).
  - Asymptotic lattices, good labellings, rotation number: [Dauge, Hall, Vũ Ngọc, 2019, arXiv:1904.10668](https://arxiv.org/abs/1904.10668), DCDS 42 (2022) (abstract only).
  - One degree of freedom, simple Morse Hamiltonians: recovered from the spectrum modulo O(ħ²): [Vũ Ngọc, 2020, arXiv:2009.09207](https://arxiv.org/abs/2009.09207), Thm 3.1 (read).
  - All simple semitoric invariants: 2104.06704.
- **What remains:** Hyperbolic singularities in two degrees of freedom, degenerate singularities, higher dimensions.
- **Next step for us:** Treat 7.2 and 7.9 as the first concrete cases. Tractability: varies.

<a id="p7-9"></a>

### 7.9 — Detect a degenerate singularity from the joint spectrum
- **Status:** `OPEN`
- **Confidence:** low–medium: one alphaXiv search timed out; a later web search found nothing
- **Problem:** Can the joint spectrum show that a singularity is degenerate?
- **What is known:** Classical input only: [Kudryavtseva, Martynchuk, 2021, arXiv:2110.13758](https://arxiv.org/abs/2110.13758), smooth symplectic invariants of parabolic orbits and flaps (preprint, abstract only).
- **What remains:** Any spectral criterion.
- **Next step for us:** Compare the singular behaviour of the limiting eigenvalue density at parabolic values with non-degenerate ones: logarithmic at focus-focus and hyperbolic values, expected power law at a cusp **[our remark]**. Tractability: med–high for parabolic orbits.

<a id="p7-10"></a>

### 7.10 — Fixed points of symplectic circle actions via the quantised circle-valued moment map
- **Status:** `OPEN` as a spectral question; the classical counting problem has moved
- **Confidence:** medium; no spectral work found
- **Problem:** Use the spectrum of the quantised map μ: M→S¹ to count fixed points.
- **What is known (classical side only):**
  - Non-Hamiltonian actions with isolated fixed points: [Tolman, 2015, arXiv:1510.02829](https://arxiv.org/abs/1510.02829); fewer fixed points: [Jang, Tolman, 2020, arXiv:2007.12592](https://arxiv.org/abs/2007.12592), IMRN 2023(7). Abstracts only.
  - Kosniowski's bound for **unitary** manifolds fails: [Lü, Ma, Tan, 2026, arXiv:2610.23855](https://arxiv.org/abs/2610.23855) (preprint, Oct 2026; statements read) construct a non-bounding 18-dimensional example with four fixed points. It is not symplectic, so the symplectic question is untouched.
  - The earlier "proof" [Lü, 2021, arXiv:2108.08699](https://arxiv.org/abs/2108.08699) should not be used: [Chen, Lü, Yang, 2026, arXiv:2607.01889](https://arxiv.org/abs/2607.01889) state that its Lemma 3.1 has a logical gap (read).
- **What remains:** Any link between the unitary operator's spectrum and the fixed-point count.
- **Next step for us:** Compute how an isolated fixed point with given weights affects the eigenvalue density of the quantised μ, and test it on Tolman's example. Tractability: med for the local step, low for bounds.

<a id="p7-11"></a>

### 7.11 — Metrics for which every polynomial integral is quantisable
- **Status:** `PARTIAL`
- **Confidence:** high for quadratic integrals; medium that nothing general exists
- **Problem:** Find necessary and/or sufficient conditions on g so that every polynomial integral of its geodesic flow is the symbol of an operator commuting with Δ.
- **What is known:**
  - [Duval, Valent, 2004, arXiv:math-ph/0412059](https://arxiv.org/abs/math-ph/0412059), J. Math. Phys. 46 (2005); read theorem (Prop. 3.4, Remark 3.5, Cor. 3.10). For a Killing tensor P, the minimal quantisation has an anomaly given by the divergence of B^{jk} = −P^{ℓ[j}R^{k]}_ℓ. A Stäckel system is quantum integrable in this scheme iff the Ricci tensor is diagonal in the Stäckel coordinates (Robertson condition).
  - c-projectively and projectively equivalent metrics give commuting quantum integrals: [Schumm, 2021, arXiv:2103.08708](https://arxiv.org/abs/2103.08708), preprint; read theorem (Thms 3, 4).
  - Benenti systems, including those with the potentials coming from BKM reductions: the operators ∇K∇ + U commute (known; stated with references in [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), Problem 44). There the metric is flat. Problem 44 asks whether these quantisations converge to a quantisation of the PDE as N → ∞.
  - **[our remark]** Integrals that are polynomials in Killing vector fields are always quantisable, since Killing fields commute with Δ. This covers constant curvature.
- **What remains:** Integrals of degree ≥ 3, and conditions on g alone.
- **Next step for us:** **[our remark, unverified]** On a closed Riemannian manifold, lower-order corrections reduce to a function V with ∇V proportional to div B. Since div B is divergence free, V is harmonic, hence constant. So a quadratic integral would be quantisable iff div B = 0. In dimension 2, B vanishes identically. Verify this, then exhibit a Stäckel metric on T³ with div B ≠ 0 as a non-quantisable example. Tractability: high for quadratic, med for cubic.

<a id="p7-12"></a>

### 7.12 — Quantise the Mishchenko–Fomenko algebra for arbitrary g
- **Status:** `PARTIAL`
- **Confidence:** high for the listed classes; medium that the general case is open
- **Problem:** Lift F_a ⊂ P(g) to a commutative subalgebra of U(g) for every finite-dimensional g, or find an obstruction.
- **What is known:**
  - Semisimple g: Rybnikov (survey [196]).
  - Types A and C for all parameters, and centralisers of nilpotents there: [Molev, Yakimova, 2017, arXiv:1711.03917](https://arxiv.org/abs/1711.03917), Represent. Theory 23 (2019) (introduction read).
  - Centralisers g_e with a good generating system and codimension ≥ 2 singular set: [Arakawa, Premet, 2016, arXiv:1611.00852](https://arxiv.org/abs/1611.00852), read theorem (Thm 1.3); accepted for publication per arXiv. Covers all of type A and most minimal nilpotents.
  - Takiff algebras: generators of the centre are constructed, the quantised shift algebra is only expected: [Molev, 2020, arXiv:2004.02515](https://arxiv.org/abs/2004.02515), J. Math. Phys. 62 (2021) (read).
  - Every finite-dimensional q has a commutative subalgebra of U(q) of maximal transcendence degree: [Yakimova, 2020, arXiv:2001.11493](https://arxiv.org/abs/2001.11493), preprint, read theorem (Thm 1). It does **not** quantise F_a, so it does not solve the problem.
  - Quantum argument shift for gl_d: [Ikeda, Molev, Sharygin, 2023, arXiv:2309.15684](https://arxiv.org/abs/2309.15684), Commun. Algebra 54 (2026) (abstract only).
- **What remains:** General non-reductive g. No obstruction example was found.
- **Next step for us:** Test all Lie algebras of dimension ≤ 5 or 6 by computer algebra, order by order, plus Takiff sl₂. Tractability: high for the experiment, low–med for the theorem.

<a id="p7-15"></a>

### 7.15 — Finite-dimensional geometric quantisation with focus-focus and hyperbolic singularities
- **Status:** `PARTIAL`
- **Confidence:** high
- **Problem:** Modify the sheaf-cohomology scheme so that these singularities give finite-dimensional spaces that still capture the invariants of the system.
- **What is known:**
  - [Mir, Miranda, 2021, arXiv:2102.02699](https://arxiv.org/abs/2102.02699), Anal. Math. Phys. 11 (2021); read theorem (Thms 5.7–5.11). Finite-dimensional for surfaces, for compact systems with at most one hyperbolic component (more is conjectured, Remark 5.9), and for closed almost toric 4-manifolds. A K3 example gives dimension 50, equal to the Kähler count.
  - The original scheme is infinite-dimensional: [Miranda, Presas, Solha, 2017, arXiv:1705.06572](https://arxiv.org/abs/1705.06572), J. Symplectic Geom. 18 (2020) (abstract only).
  - Kähler-to-real limits on K3: [Hattori, 2020, arXiv:2011.11833](https://arxiv.org/abs/2011.11833), to appear in Asian J. Math. (abstract only).
- **What remains:** The finite answer comes from replacing the sheaf near each singular fibre by a regular model; hyperbolic points contribute zero. Invariants such as the Taylor series are not seen. The "capture the invariants" half is open.
- **Next step for us:** Define the space as a limit of Kähler quantisations near a focus-focus fibre, and test whether the limit depends on the Taylor series. Tractability: med.
