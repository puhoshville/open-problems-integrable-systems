# Section 3 — Natural Hamiltonian systems on closed manifolds

[← All problems](README.md)

Literature checked up to 24 Dec 2026. Reading marks: **read theorem** = theorem statement read in the paper; **abstract only** = abstract/introduction only; **cited** = result taken from a later paper that quotes it. "No resolving work found" means the searches found nothing; it is not proof that the problem is open. "Next step" entries are our own suggestions, not claims from the literature.

<a id="p3-1"></a>

### 3.1 — Table of polynomial integrals on S² and T²: new systems / nonexistence
- **Status:** `PROGRAMMATIC` (real progress on S², almost none on T²)
- **Confidence:** high, main sources read
- **Problem:** Complete the table "surface × degree of the integral": (1) construct or classify natural systems on closed surfaces with a nontrivial polynomial integral; (2) prove nonexistence. In 2018: degrees 1, 2 classified; 3, 4 examples on S², partial negative results on T²; ≥5 almost nothing.
- **What is known:**
  - S², geodesic flows, every degree k ≥ 3: Kiyohara's C^∞ metrics have an integral of degree k and no nontrivial one of smaller degree. The missing irreducibility step was proved in [Matveev, 2025, arXiv:2501.18485](https://arxiv.org/abs/2501.18485), Regul. Chaotic Dyn. 30(4), 677–687 (read theorem).
  - S², superintegrable, one linear plus higher-degree integrals: [Valent, 2020, arXiv:2002.10507](https://arxiv.org/abs/2002.10507), J. Geom. Phys. 159 (2021): globally defined Zoll metrics when the degree n is odd; for even n the metrics found are never global on S² (abstract only).
  - Cubic case: [Dullin–Matveev–Palshin–Scapucci, 2026, arXiv:2609.31481](https://arxiv.org/abs/2609.31481), preprint: explicit complete 2-parameter family of rotationally symmetric Zoll metrics on S² with a nontrivial cubic integral; corrects an earlier parameter range (read theorem).
  - Local only: [Agapov, 2024/25, arXiv:2411.18920](https://arxiv.org/abs/2411.18920), J. Geom. Phys. 217 (2025): explicit local metrics with integrals of degree 3, 4, 5 (read).
  - S² with potential, degree 6: Gaffet's system, see [Tsiganov, 2022, arXiv:2211.08750](https://arxiv.org/abs/2211.08750) (section read). The potential is singular; the author says this does **not** give a sextic system on S² with a smooth metric.
- **What remains:** explicit or analytic examples of degree ≥5 on S²; examples with a nonconstant potential (3.5); any classification for degree ≥3; everything of degree ≥3 on T² (3.2–3.4). The 2026 list [Bolsinov–Konyaev–Matveev, arXiv:2611.39065](https://arxiv.org/abs/2611.39065) asks (Problem 49) which Tannery metrics on S² are superintegrable with an additional integral of degree ≥4 (read). Odd degrees have the global Valent examples above; we found no global example of even degree, so degree 4 is the first case with nothing known.
- **Next step for us:** repeat the Funk-form + algebraic-relation method of 2609.31481 for degree 4 or 5. Finite algebra plus a positivity check. Tractability: **high**.

<a id="p3-2"></a>

### 3.2 — Cubic integral on T² ⇒ Killing vector field (conjecture)
- **Status:** `OPEN`
- **Confidence:** high; several 2025–26 papers say so
- **Problem:** If the geodesic flow of a Riemannian metric on T² has a nontrivial cubic integral, then the metric has a Killing vector field.
- **What is known:**
  - Openness: [Matveev, 2025, arXiv:2501.18485](https://arxiv.org/abs/2501.18485) calls degree >2 on a nonflat T² "still an open question" (read); [Henheik–Kaloshin–Li–Vig, arXiv:2511.10398](https://arxiv.org/abs/2511.10398), v2 of July 2026, calls "polynomially integrable ⇒ Liouville" "yet unproven" (passage read).
  - If the conformal factor is a trigonometric polynomial, polynomial integrability gives an integral of degree ≤2 (Denisova–Kozlov 1994); the same holds under a parity assumption on the integral (Denisova–Kozlov 1995). Both cited from [Henheik, 2022, arXiv:2210.02961](https://arxiv.org/abs/2210.02961).
  - Deformations: the same paper proves that conformal deformations of Liouville metrics preserving enough rational tori stay Liouville, under smallness, analyticity or trigonometric-polynomial assumptions depending on the case (read theorems I–III). This assumes preserved tori, not a cubic integral.
  - Warning: the general folklore conjecture is false for *local* integrability: [Corsi–Kaloshin, 2018, arXiv:1803.01222](https://arxiv.org/abs/1803.01222), a non-separable analytic system integrable on one energy level over a cone of momenta (cited). It does not concern polynomial integrals.
  - Local metrics with cubic integrals and no linear one exist ([arXiv:2411.18920](https://arxiv.org/abs/2411.18920)), so a proof must use the global topology.
- **What remains:** the whole conjecture without extra assumptions on metric or integral.
- **Next step for us:** a perturbative version: a family of metrics near a Liouville or flat metric with a smooth family of cubic integrals; show first by Fourier analysis that no irreducible cubic integral appears at first order, then at all orders. 2511.10398 itself suggests that restricting its rigidity question to polynomial integrability may be more feasible. Tractability: **medium** (perturbative), **low** (full).

<a id="p3-3"></a>

### 3.3 — Natural systems with nonconstant potential on T²: reduction to degree 1 or 2 (conjecture)
- **Status:** `OPEN`
- **Confidence:** medium; no resolving work found, and the openness statements found concern geodesic flows (3.2) or flat metrics (3.4)
- **Problem:** For K+U on T² with arbitrary metric and nonconstant U: a nontrivial odd-degree integral implies a linear one; a nontrivial even-degree integral implies a quadratic one. The survey calls degrees 3 and 4 unsolved.
- **What is known:** only the flat-metric case (3.4) and the special metrics of 3.2. By Maupertuis, a counterexample would give integrable geodesic flows on T² for high energies, so 3.3 is tied to 3.2.
- **What remains:** all degrees ≥3 for non-flat metrics.
- **Next step for us:** degree 3 with nonconstant U. The top-degree part is itself a cubic integral of the metric, and the lower part gives extra equations on U that 3.2 lacks. First case: metric already Liouville or rotational, and classify U. Tractability: **medium** for that case, **low** in general.

<a id="p3-4"></a>

### 3.4 — The same on the flat T² (Bialy's conjecture)
- **Status:** `PARTIAL`
- **Confidence:** high for degrees 3–5; medium that nothing closes degree ≥6
- **Problem:** 3.3 for the flat metric on T².
- **What is known:**
  - Degrees 3 and 4: proved (Bialy; Agapov–Aleksandrov; Denisova–Kozlov–Treschev). Degree 5: proved by Mironov for **real-analytic** systems. Trigonometric-polynomial potentials: proved in every degree (Denisova–Kozlov). All from the 2018 survey, repeated in [arXiv:2210.02961](https://arxiv.org/abs/2210.02961), Thm 3.6.
  - [Kozlov, "Discrete symmetries of equations of dynamics with polynomial integrals of higher degrees", Izv. Math. 87:5 (2023) 972–986](https://doi.org/10.4213/im9378e): verified "in full generality" for m = 3, 4; for m = 5, 6 gives symmetries of the set of resonance lines and necessary conditions for integrability, **not** a proof of the conjecture (abstract only).
- **What remains:** degree 5 for smooth non-analytic U; degree ≥6 for non-polynomial U.
- **Next step for us:** degree 6 (or smooth degree 5): use Kozlov's symmetry restrictions to list the possible resonance-line sets, then eliminate each by computer algebra on Fourier coefficients. Read the full 2023 paper first. Tractability: **medium**.

<a id="p3-5"></a>

### 3.5 — Degree-5 integral on S², nonconstant potential, nothing of lower degree
- **Status:** `PARTIAL` (geodesic-flow version solved; literal version not evidently covered)
- **Confidence:** medium. The theorem is clear; how it matches the wording is our reading and differs from the paper's own claim
- **Problem:** Construct a natural system on S² **with a nonconstant potential**, with a nontrivial integral of degree 5 and none of smaller degree.
- **What is known:**
  - [Matveev, 2025, arXiv:2501.18485](https://arxiv.org/abs/2501.18485), Regul. Chaotic Dyn. 30(4) (read theorem): Kiyohara's C^∞ metrics on S² with an integral of any degree k admit no nontrivial integral of degree <k. This solves two Bolsinov–Kozlov–Fomenko conjectures, and the paper says it "also solves" Problem 3.5.
  - **Our caveat:** those are geodesic flows, i.e. constant potential, while 3.5 asks for a nonconstant one. Maupertuis does not repair this: going back from a geodesic flow gives an integral on one energy level only.
  - Degree 6 with nonconstant potential: Gaffet's system ([arXiv:2211.08750](https://arxiv.org/abs/2211.08750), section read). Singular potential, sphere cut into chambers, so not a smooth global system, and not degree 5.
- **What remains:** a smooth K+U on S² with nonconstant U and a degree-5 integral irreducible to lower degree, or an obstruction.
- **Next step for us:** (a) ask V. Matveev whether the potential case is considered settled; (b) redo Kiyohara's construction with a potential, starting from an integral F₅+F₃+F₁ on a sphere with a rotationally symmetric or constant-curvature part. Tractability: **medium/low**.

<a id="p3-5x"></a>

### 3.5′ (unnumbered) — Magnetic terms, H = K + L + U
- **Status:** `PROGRAMMATIC` (negative results on T², new families on spheres; the 2D quadratic local description not found)
- **Confidence:** medium, mostly abstracts
- **Problem:** Find new integrable examples with magnetic terms, on all of T*M or on one energy level. Even the explicit local description of quadratic integrals in dimension 2 was open.
- **What is known:**
  - T², several energy levels: [Agapov–Valyuzhenich, 2018, arXiv:1812.01290](https://arxiv.org/abs/1812.01290): a degree-N integral, analytic periodic coefficients, on N+2 energy levels forces metric and field to depend on one variable and gives a linear integral on all levels; for N = 3 and 4, two and three levels suffice (read theorems 1, 2 and abstract). Quadratic integrals on two levels were excluded earlier (cited there).
  - One energy level: [Agapov–Bialy–Mironov, arXiv:1605.04234](https://arxiv.org/abs/1605.04234), Comm. Math. Phys. 351 (2017): examples on T² with quadratic integrals as deformations of Liouville metrics (abstract only). [Agapov–Potashnikov–Shubin, 2022, arXiv:2205.12499](https://arxiv.org/abs/2205.12499): exact solutions with quadratic and rational integrals, "generally speaking, local" (abstract only).
  - Spheres of any dimension, constant 2-form: conjecture from [arXiv:2504.20515](https://arxiv.org/abs/2504.20515), proved in [Bolsinov–Konyaev–Matveev, 2025, arXiv:2506.23312](https://arxiv.org/abs/2506.23312), Int. J. Geom. Methods Mod. Phys., with a Lax pair in [arXiv:2506.23299](https://arxiv.org/abs/2506.23299) (abstracts only).
  - Not relevant despite its abstract: [Nikitin, Dec 2026, arXiv:2612.32587](https://arxiv.org/abs/2612.32587) "complete classification … second order integrability" treats the flat plane with scalar potential, no magnetic term (introduction read).
  - Two linear integrals on a surface (besides H) force constant curvature and a constant multiple of the area form as the field: Agapov–Demina, J. Geom. Phys. 232 (2027), 106036 (cited in [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), §8.1).
  - Maximally superintegrable with polynomial integrals and no scalar potential: products of identical magnetic Euclidean planes, explicit in dimension 4 ([arXiv:2611.39065](https://arxiv.org/abs/2611.39065), §8.1, read). Products of magnetic spheres or hyperbolic planes generally fail.
- **What remains:** local classification of quadratic integrals in dimension 2 with magnetic term; closed surfaces, especially S²; the 3-dimensional maximally superintegrable case is listed as open in [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), Problem 48.
- **Next step for us:** the 2D quadratic case on **all** energy levels: overdetermined PDEs; the top part is a Killing tensor, so use Liouville coordinates and run compatibility analysis. Check the older plane literature first. Tractability: **medium/high**.

<a id="p3-6"></a>

### 3.6 — New higher-dimensional natural systems with polynomial integrals
- **Status:** `PROGRAMMATIC`
- **Confidence:** medium, abstracts and parts of one long paper
- **Problem:** Construct new natural systems on manifolds of dimension ≥3 integrable by polynomial integrals.
- **What is known:**
  - [Bolsinov–Konyaev–Matveev, 2025, arXiv:2512.17609](https://arxiv.org/abs/2512.17609) (accepted, J. Nonlinear Sci.): commuting quadratic integrals from Killing tensors that are not simultaneously diagonalisable (abstract only). Related: [arXiv:2604.03195](https://arxiv.org/abs/2604.03195) (cited).
  - [arXiv:2611.39065](https://arxiv.org/abs/2611.39065) (read in full): the Benenti systems there are mostly local, with a flat indefinite metric. The exception is its §5.2 (Problems 32–35): changing the separation function turns them into natural systems on the **round sphere S^N**, with N commuting quadratic integrals. KdV gives the Neumann system; the other BKM systems should give new generalisations of it. The authors ask for the potential and integrals in ambient coordinates (Problem 32) and for the Liouville foliation when it is compact (Problem 33).
  - Closed manifolds: the magnetic spheres above.
- **What remains:** global examples on closed Riemannian manifolds, particularly with integrals of degree ≥3 that do not come from symmetry or separation of variables.
- **Next step for us:** solve Problem 32 of 2611.39065 for N = 2 by computer algebra, starting with Kaup–Boussinesq (n = 2, m = const), and check that the potential is smooth on all of S². The authors call small dimensions "an exercise in computer algebra". This gives closed Riemannian examples, but they are separable, so the harder gap above stays. Tractability: **high** for small N.

<a id="p3-7"></a>

### 3.7 — Stationary axisymmetric 4D Einstein metrics with higher-order Killing tensors
- **Status:** `OPEN` (no example found; partial nonexistence results)
- **Confidence:** medium
- **Problem:** Construct stationary, axially symmetric 4-dimensional Einstein metrics with irreducible Killing tensors of higher order.
- **What is known:**
  - Negative: [Vollmer, 2016, arXiv:1602.08968](https://arxiv.org/abs/1602.08968): no nontrivial Killing tensor for a Tomimatsu–Sato metric up to valence 7, a C-metric up to 9, a Zipoy–Voorhees metric up to 11 (computer-assisted, rigorous according to the abstract; abstract only).
  - Negative: [Vollmer, 2015, arXiv:1506.06926](https://arxiv.org/abs/1506.06926): in the *static* axisymmetric vacuum class every valence-3 Killing tensor is generated by Killing vectors and quadratic Killing tensors (abstract only).
  - Rank 2: [2026, arXiv:2608.22523](https://arxiv.org/abs/2608.22523), Class. Quantum Grav. 43 (2026): in Weyl's class only Schwarzschild admits the rank-2 tensors considered (abstract only).
  - Positive but outside the problem: [Cariglia–Galajinsky, 2015, arXiv:1503.02162](https://arxiv.org/abs/1503.02162): Ricci-flat metrics with irreducible rank-3 and rank-4 Killing tensors, signature (2,q), q = 2, 3, 4, so not Lorentzian in dimension 4 (abstract only).
- **What remains:** any example; or valence-3 reducibility for rotating (non-static) metrics; nonzero cosmological constant.
- **Next step for us:** extend Vollmer's valence-3 argument from static to stationary vacuum, by computer algebra in Weyl–Papapetrou coordinates. Tractability: **medium** (negative direction), **low** (finding an example).

<a id="p3-8"></a>

### 3.8 — Is a Riemannian 1-homogeneous manifold locally homogeneous? (Gilkey)
- **Status:** `OPEN` (no resolving work found)
- **Confidence:** medium/low: no recent source confirms openness
- **Problem:** All scalar curvature invariants up to order 1 (built from R and ∇R) are constant on a Riemannian manifold. Is it locally homogeneous? Yes in dimensions 3 and 4; false in non-Riemannian signature.
- **What is known:**
  - [Brozos-Vázquez–Gilkey–Nikčević, 2009, arXiv:0904.1192](https://arxiv.org/abs/0904.1192) (passage read): no known Riemannian examples that are 1-curvature homogeneous but not locally homogeneous; complete simply connected ones of dimension ≤5 are homogeneous.
  - Order 0 only: [Verdiani–Ziller, 2020, arXiv:2006.11294](https://arxiv.org/abs/2006.11294): complete curvature homogeneous metrics on simply connected 4-manifolds of cohomogeneity one under a compact group are symmetric or the Tsukada example (read theorem). It shows how flexible order 0 is, but does not address order 1.
- **What remains:** dimension 5 without completeness, and all dimensions ≥6.
- **Next step for us:** search dimensions 5 and 6 for algebraic data (R, ∇R) whose stabiliser chain does not stabilise at order 1, starting with cohomogeneity-one metrics, where the condition becomes ODEs. Also trace papers citing the dimension-4 and -5 results in journals; arXiv coverage here is thin. Tractability: **medium** (cohomogeneity one), **low** (general).

<a id="p3-9"></a>

### 3.9 — Is every Killing tensor on a symmetric space a polynomial in Killing vectors?
- **Status:** `REFUTED` as stated (true for many spaces; the replacement question is a classification)
- **Confidence:** high: published counterexample confirmed by several independent later papers
- **Problem:** On a symmetric space, is every Killing tensor a sum of symmetric products of Killing vector fields? Yes for constant curvature.
- **What is known:**
  - Counterexample: [Matveev–Nikolayevsky, 2024, arXiv:2312.16518](https://arxiv.org/abs/2312.16518), C. R. Math. 362, 1043–1049: indecomposable quadratic Killing tensors on HPⁿ, n ≥ 3, and on OP² (read theorems 1 and 2; the paper quotes this very question and answers it negatively).
  - Structure: [Matveev–Nikolayevsky, 2026, arXiv:2604.27950](https://arxiv.org/abs/2604.27950), preprint (read theorem): answers this exact question; reduction to irreducible compact factors and duality; full quadratic answer in rank one.
  - Positive: CPⁿ, all degrees ([Eastwood, arXiv:2309.00589](https://arxiv.org/abs/2309.00589), cited); CPⁿ and HP², all degrees, and generators for HPⁿ ([Dearricott–Nikolayevsky, arXiv:2607.05819](https://arxiv.org/abs/2607.05819), preprint, abstract only); compact Lie groups with bi-invariant metric, all degrees ([Nienhaus, arXiv:2612.28311](https://arxiv.org/abs/2612.28311), preprint, 17 Dec 2026, read theorem).
  - Quadratic tensors on irreducible *classical* spaces: decomposable except on HPⁿ and its dual, n ≥ 3 (survey [Matveev–Nguyen–Nikolayevsky, arXiv:2612.30047](https://arxiv.org/abs/2612.30047), 18 Dec 2026, preprint, read; the last classical types are in [arXiv:2612.26258](https://arxiv.org/abs/2612.26258)).
  - Exceptional: E₆/F₄ has indecomposable quadratic ones ([Eastwood–Leistner, arXiv:2604.17855](https://arxiv.org/abs/2604.17855), preprint, abstract only).
  - **Claimed full answer, treat with caution:** [Jentsch, 2026, arXiv:2612.11397](https://arxiv.org/abs/2612.11397), preprint: all degrees, all simply connected Riemannian symmetric spaces (read main theorems, proofs not checked). The author says ChatGPT was used for proof exploration, computation and drafting; 80+ pages with machine certificates; unrefereed. The survey above, 11 days later, does not mention it.
  - Also: quadratic tensors on compact classical Lie groups ([Matveev–Nguyen–Nikolayevsky, arXiv:2607.04208](https://arxiv.org/abs/2607.04208), preprint, abstract only; now contained in the all-degree result of Nienhaus above); left-invariant Killing tensors on almost abelian Lie groups (Berto-Cuevas–del Barco–Moroianu, Differential Geom. Appl. 104 (2026), 102416, cited); more spaces of higher rank (Nguyen–Nikolayevsky, J. Geom. Phys. 231 (2027), 106011, cited).
  - [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), Problem 59, poses the classification on the remaining irreducible spaces as open, and Problem 60 the same question for left-invariant metrics on Lie groups. It is dated 28 Nov 2026, before the December papers listed here, so its account of 59 is already behind.
- **What remains** (leaving Jentsch aside): the degree-2 list for the other exceptional spaces, all-degree generators for OP², all degrees on classical spaces that are neither rank-one nor groups. Pseudo-Riemannian symmetric spaces are a separate question we did not search. Left-invariant metrics (Problem 60) look less crowded than symmetric spaces.
- **Next step for us:** check Jentsch's claims independently by computing dimensions of degree-2 and degree-3 Killing tensors on small cases: OP², E₆/F₄, and a quaternionic Grassmannian with |p−q| ≥ 2. Tractability: **high** (degree 2), **medium** (degree 3).

<a id="p3-10"></a>

### 3.10 — Superintegrable natural system on S², nonconstant potential, integrals of degree ≥3 only
- **Status:** `OPEN` (no resolving work found)
- **Confidence:** medium
- **Problem:** Construct K+U on S², U nonconstant, superintegrable by integrals of degree ≥3, with no nontrivial integral of degree 1 or 2.
- **What is known:**
  - The global superintegrable examples found ([2002.10507](https://arxiv.org/abs/2002.10507), [2609.31481](https://arxiv.org/abs/2609.31481)) have constant potential **and** a linear integral, so they miss both conditions.
  - With one linear and one cubic integral (nontrivially), the potential must be constant (stated in [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), §8.1, attributed to Matveev–Shevchishin; read).
  - Kiyohara's metrics from 3.5 are not polynomially superintegrable ([arXiv:2501.18485](https://arxiv.org/abs/2501.18485), read theorem). The same paper shows superintegrable metrics are real-analytic and outlines an algorithmic PDE scheme for finding them (§3.4).
- **What remains:** the whole problem. Even the version without potential, on S² with no linear or quadratic integral, was not found.
- **Next step for us:** first settle the geodesic version: run the §3.4 scheme for two cubic integrals and no linear one, then add a potential. Tractability: **medium/low**.

<a id="p3-11"></a>

### 3.11 — Non-conformally-flat, maximally superintegrable metric on Sⁿ, n > 2
- **Status:** `OPEN` (no resolving work found)
- **Confidence:** medium
- **Problem:** Does Sⁿ, n > 2, carry a metric that is not conformally flat and has 2n−1 independent polynomial integrals of the geodesic flow?
- **What is known:**
  - Only a local non-conformally-flat example, in dimension 4 and with a potential, not on a sphere: [Kalnins–Kress–Miller, 2012, arXiv:1211.1452](https://arxiv.org/abs/1211.1452) (abstract only).
  - Maximal superintegrability on a closed manifold forces all geodesics to be closed ([arXiv:2611.39065](https://arxiv.org/abs/2611.39065), §8.2, read), so candidates are Besse/Zoll-type metrics on Sⁿ.
  - Near miss: [Munden, Nov 2026, arXiv:2611.12821](https://arxiv.org/abs/2611.12821), preprint: SO(n)-invariant deformations of the round sphere have 2N−2 independent integrals (N = dimension), one short of maximal; the paper proves they are not maximally superintegrable, and they are conformally flat anyway (read theorem).
- **What remains:** any example or obstruction.
- **Next step for us:** linearise at the round Sⁿ: find infinitesimal deformations keeping all geodesics closed and all quadratic (then cubic) integrals to first order, and test whether the linearised Weyl tensor vanishes. S³ (Cotton tensor instead of Weyl) is a finite representation-theory computation in each degree. Tractability: **medium** (first order), **low** (full).


**Searches behind the "no resolving work found" entries**
alphaXiv full-text search and web search on: polynomial/cubic/quartic integrals on the 2-torus; Bialy and Kozlov conjectures; higher-degree integrals on S² with potential; Kiyohara, Zoll and Tannery metrics; superintegrable systems on S² and Sⁿ; Killing tensors of rank ≥3 in stationary axisymmetric vacuum; curvature homogeneous of order one, Singer invariant; magnetic geodesic flows. arXiv is well covered; journal-only papers (especially for 3.4 and 3.8) are not.

**Outside Section 3**
- [arXiv:2611.39065](https://arxiv.org/abs/2611.39065) (Bolsinov–Konyaev–Matveev, 28 Nov 2026) has a section revisiting problems of the 2018 list; relevant to Section 5.3 (Nijenhuis geometry).
- [arXiv:2610.14065](https://arxiv.org/abs/2610.14065) "A Proof of the Analytic Entropy Conjecture" and [arXiv:2610.16640](https://arxiv.org/abs/2610.16640): October 2026 preprints on entropy of analytically integrable geodesic flows; not read.
