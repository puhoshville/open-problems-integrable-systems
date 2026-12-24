# Section 5 — Bi-Hamiltonian systems, Jordan–Kronecker invariants, Nijenhuis operators (Problems 5.2–5.17)

[← All problems](README.md)

Checked 24 Dec 2026. "Read theorem" = the statement was read in the paper; no published proof was re-verified line by line. "Own remark" = derived during this survey, not in the literature we found, needs an independent check.

**Later lists by the same authors**
- [Bolsinov, Konyaev, Matveev, 2024, arXiv:2410.04276](https://arxiv.org/abs/2410.04276), published in 2024 MATRIX Annals, Part I (Springer, 2026), 229–268. Read in part.
- [Bolsinov, Konyaev, Matveev, 28 Nov 2026, arXiv:2611.39065](https://arxiv.org/abs/2611.39065), preprint; the authors declare ChatGPT was used for checks, references and grammar. Read in full. Section 11.1 ("Some related problems from the 'Open problems 2018' paper") and Section 12 re-pose as open: 5.14 (Problems 68 and 73), 5.16 (Problem 69, dimension 3 done), 5.13 (Problem 72), 5.17 (Problem 75). This is the best recent evidence of openness for those four. 5.2–5.12 are not mentioned, which says nothing about their status.
- [Bolsinov, Konyaev, Lecture 21 "Open Problems", spring 2021, slides](https://mathematical-research-institute.sydney.edu.au/wp-content/uploads/2022/02/Lecture21_Nijenhuis.pdf). Comments on 5.10–5.14 and 5.16.


<a id="p5-2"></a>

### 5.2 — Aut(V,J)-orbits on V and on k-dimensional subspaces
- **Status:** `PARTIAL`
- **Confidence:** medium. One unrefereed preprint, read at theorem level.
- **Problem:** For a pencil J of skew forms on V, describe the Aut(V,J)-orbits on V, and more generally on k-dimensional subspaces: orbits, invariants, fixed points (= invariant subspaces).
- **What is known:** [Kozlov, 2024, arXiv:2409.09855](https://arxiv.org/abs/2409.09855) (preprint, read theorem), Section 7, for **Jordan** pencils only: all Aut-invariant subspaces, all orbits of vectors, all invariant bi-isotropic and bi-Lagrangian subspaces. For l equal blocks J_{0,2n} the invariant subspaces are exactly Ker P^i = Im P^{n−i} (Assertion 7.1).
- **What remains:** Pencils with Kronecker blocks (pure and mixed); orbits on general k-dimensional subspaces, even for Jordan pencils. Kozlov's Remark 14.1 compares this with classifying invariant subspaces of nilpotent operators, which is wild for nilpotency index > 6, so a full list is not a realistic goal.
- **Next step for us:** Orbits of vectors and invariant subspaces for pure Kronecker pencils, then mixed ones, using the core/mantle filtration K ⊂ K^⊥. Tractability: high for vectors, low for general k.

<a id="p5-3"></a>

### 5.3 — Smoothness and orbits of the bi-Lagrangian Grassmannian LG(V,J)
- **Status:** `PARTIAL`
- **Confidence:** medium-high. The smoothness part has a proof, but only in an unrefereed text.
- **Problem:** Give necessary and sufficient conditions for LG(V,J) to be a smooth algebraic variety; describe its Aut(V,J)-orbits.
- **What is known:** [Kozlov, 2024, arXiv:2409.09855](https://arxiv.org/abs/2409.09855) (preprint, read theorem):
  - reduction to Jordan pencils with one eigenvalue (Thm 3.3);
  - one block J_{λ,2n}: [n/2]+1 orbits, classified by height (Thm 3.5; the introduction prints a different count);
  - unique open orbit (Thm 6.2); dim = Σ j·n_j for half-sizes n_1 ≥ n_2 ≥ … (Thm 6.4); path connected (Thm 10.2);
  - l equal blocks: C([n/2]+l, l) orbits (Thm 9.2); two distinct blocks fully classified (Section 11);
  - for J_{0,2}⊕J_{0,6}⊕…⊕J_{0,4n−2} with n > 5 there are **infinitely many** orbits (Lemma 8.2).
- **Smoothness criterion:** the reduced variety LG(V,J) is smooth if and only if all Jordan blocks are 2×2; Kronecker blocks are arbitrary. Kozlov expects this in Remark 14.4 and asks for it in Problem 14.8. A proof is in [ipitchford/sharp-bilagrangian-smoothness](https://github.com/ipitchford/sharp-bilagrangian-smoothness) (12 September 2026): an unrefereed candidate made with an AI system, without a formal proof. We read it and found no error, but did not check it line by line.
- **What remains:** The description of the orbits in general. In particular, for which pencils is the number of orbits finite?
- **Next step for us:** None planned. The smoothness part needs a referee, not another proof; see our [note](../solutions/5.3-bilagrangian-grassmannian/).

<a id="p5-4"></a>

### 5.4 — Bi-integrable systems of every algebraic type
- **Status:** `PARTIAL` (close to complete)
- **Confidence:** medium. Theorem read in an unrefereed preprint; the comparison with the exact question is ours.
- **Problem:** Near a generic point of a Poisson pencil, is every Aut-orbit type of bi-Lagrangian subspaces realised as span{df_i} for some complete family in bi-involution?
- **What is known:**
  - [Kozlov, 2024, arXiv:2410.20574](https://arxiv.org/abs/2410.20574) (preprint, read theorem): local bi-integrability near generic points, in the complex analytic case and the real smooth case with real eigenvalues.
  - [Kozlov, Part II, 2024, arXiv:2410.21642](https://arxiv.org/abs/2410.21642) (preprint, read theorem): all real smooth pencils. Thm 1.2: let F be the standard integrals (Casimirs, eigenvalues, Hamiltonians), with dim dF locally constant and the point JK-regular before and after reduction by dF. Then **every** bi-Lagrangian L ⊃ dF(x0) equals dG(x0) for some complete G ⊃ F in bi-involution. The author says this "can be considered as an answer" to this problem.
  - These supply the local existence result that the 2018 paper called known but unpublished.
- **What remains:** The theorem needs L to contain the differentials dλ_i of the eigenvalues; the original question does not. If all eigenvalues are constant there is nothing left. For a non-constant eigenvalue the question is whether every *type* has a representative containing dλ_i.
  - *Own remark.* Let N be the nilpotent part at λ and m its index. Any N-invariant Lagrangian L meets Im N^{m−1} non-trivially: either N^{m−1}L ≠ 0, or L ⊂ Ker N^{m−1} and then L = L^⊥ ⊃ Im N^{m−1}. Aut acts transitively on non-zero vectors of Im N^{m−1}. So if dλ ∈ Im N^{m−1} modulo the core, every type is realised by Thm 1.2. This holds automatically when all blocks at λ have equal size.
  - The gap is therefore non-constant eigenvalues with blocks of different sizes and dλ ∉ Im N^{m−1} + core.
- **Next step for us:** Check the remark, then decide whether dλ ∉ Im N^{m−1} + core can occur at a generic point; start with blocks 4×4 and 2×2 at one eigenvalue. Tractability: high.

<a id="p5-5"></a>

### 5.5 — Generalised Argument Shift conjecture
- **Status:** `OPEN`
- **Confidence:** medium. No proof or counterexample found in two targeted searches; a 2023 paper still calls it a conjecture.
- **Problem:** For every finite-dimensional Lie algebra g and regular a ∈ g*, there is a complete family of polynomials in involution for both { , } and { , }_a.
- **What is known:**
  - Shifts of invariants are complete iff codim Sing ≥ 2 (Bolsinov's criterion, as quoted in the Kozlov paper below).
  - [Izosimov, 2014, arXiv:1406.3777](https://arxiv.org/abs/1406.3777): completeness criterion for the extended Mischenko–Fomenko family, in terms of the generic stabilisers on the codimension-1 part of Sing (read as quoted by Kozlov).
  - [Kozlov, 2023, arXiv:2307.10418](https://arxiv.org/abs/2307.10418) (preprint, read theorem): adding shifts of all semi-invariants gives the same transcendence degree as Izosimov's family, so this route gives nothing new.
  - Vorushilov, *Complete sets of polynomials in bi-involution on nilpotent seven-dimensional Lie algebras*, Sb. Math. 212:9 (2021), 1193–1207, and Garazha, *Kronecker's method and complete systems of functions in bi-involution on classical Lie algebras*, J. Lie Theory 33:2 (2023), 663–686. Both seen only as references in arXiv:2409.09535.
- **What remains:** The general case, in particular Lie algebras with Jordan blocks where Izosimov's criterion fails.
- **Next step for us:** List low-dimensional algebras (dimension 6–7) that fail Izosimov's criterion and search for the missing polynomials by linear algebra, degree by degree. Sadetov's theorem handles one bracket only. Tractability: low for the conjecture, med for new classes or a candidate counterexample.

<a id="p5-6"></a>

### 5.6 — Jordan–Kronecker invariants of classes of Lie algebras
- **Status:** `PROGRAMMATIC`. (a) partly done, (b) treated in a paper we could not open, (e) partly done, (c) and (d) nothing found.
- **Confidence:** medium. The main journal papers were not accessible to us.
- **Problem:** Compute the invariants for (a) g ⋉ V with g semisimple and V abelian, (b) Borel subalgebras, (c) parabolic subalgebras, (d) centralisers of singular elements, (e) low-dimensional Lie algebras.
- **What is known:**
  - (a) Sums of m standard representations. so(n) and sp(n): Vorushilov, Lobachevskii J. Math. (2017). sl(n) and gl(n) for m ≥ n or m | n: Vorushilov, Fundam. Prikl. Mat. 22:6 (2019). sl(n) with m < n and n ≡ ±1 mod m: [Kozlov, 2024, arXiv:2409.04454](https://arxiv.org/abs/2409.04454) (abstract only). All collected in Table 2 of [Kozlov, 2024, arXiv:2409.09535](https://arxiv.org/abs/2409.09535) (Lobachevskii J. Math. 46 (2025), read theorem). Its Thm 1.4 transfers the Kronecker indices from the dual representation to g ⋉ V when that representation has no horizontal indices.
  - (a, input) Invariants of representations: [Kozlov, 2023, arXiv:2306.04831](https://arxiv.org/abs/2306.04831) (abstract only).
  - (b) Vorushilov, *Jordan-Kronecker invariants of Borel subalgebras of semisimple Lie algebras*, Chebyshevskii Sb. 22:3 (2021), 32–56. Seen only as a reference; which types it covers is **unverified**.
  - (e) Dimension ≤ 5: P. Zhang, in [Bolsinov, Zhang, 2012, arXiv:1211.0579](https://arxiv.org/abs/1211.0579). Nilpotent, dimension 7: Vorushilov, Sb. Math. (2021), as in 5.5. [Nguyen, Nguyen, Le, 2025, arXiv:2512.04438](https://arxiv.org/abs/2512.04438) (preprint, read): a Matlab test for Kronecker/Jordan/mixed type only, **not** block sizes, applied to 12 families in dimension 7.
- **What remains:** gl(n), sl(n) with m < n outside the cases above; other representations; parabolics; centralisers; full block sizes in dimension 6.
- **Next step for us:** Write a program returning full block sizes for a random pair (x,a) (exact rational or mod p) and run it on parabolics and centralisers in sl(n), n ≤ 6, to guess formulas. Obtain Vorushilov's Borel paper first. Tractability: high.

<a id="p5-7"></a>

### 5.7 — Which algebraic types are realised by Lie algebras
- **Status:** `PARTIAL` (nearly complete)
- **Confidence:** medium-high. Theorems read; unrefereed preprint.
- **Problem:** Which restrictions hold for the algebraic type of a generic pencil A_{x+λa}, and which types occur?
- **What is known:** [Kozlov, 2023, arXiv:2307.08642](https://arxiv.org/abs/2307.08642) (preprint, read theorem). "Multiple maxima" below means the largest block of a Jordan tuple is not unique.
  - Pure Kronecker: everything occurs (Thms 3.1, 3.4).
  - Pure Jordan: a type occurs iff every Jordan tuple has a unique largest block (Thm 4.1).
  - Mixed, with a 3×3 Kronecker block or at least two 1×1 blocks: everything occurs (Thms 6.1, 7.1). With exactly one 1×1 block and no other Kronecker block: iff at most one tuple has multiple maxima (Thm 6.1).
  - Other mixed types, Kronecker sizes 2k_i−1: possible if the number of tuples with multiple maxima is ≤ Σk_i (Thm 7.6); impossible if the number of *unique* such tuples exceeds Σk_i (Thm 9.4). Theorem 10.18 as printed seems to state the reverse of what is intended.
- **What remains:** His Problem 11.1: is "number of tuples with multiple maxima ≤ Σk_i" necessary when tuples repeat? Smallest undecided case: one 5×5 Kronecker block and four tuples J(2,2), a 21-dimensional Lie algebra.
- **Next step for us:** Attack the 21-dimensional case through the factorisation of the fundamental semi-invariant when equal tuples are permuted by monodromy. Tractability: med.

<a id="p5-8"></a>

### 5.8 — "Quadratic + linear" Poisson pencils
- **Status:** `PROGRAMMATIC`
- **Confidence:** medium. Several example families found, no general theory of algebraic types.
- **Problem:** Study such pencils, compute their algebraic types, construct complete polynomial families in bi-involution.
- **What is known:**
  - [Panasyuk, Shevchishin, 2019, arXiv:1909.03561](https://arxiv.org/abs/1909.03561) (read theorem; journal not checked): theory of quadratic brackets on (s⊕K)*, s semisimple, whose linearisation at a central point is the Lie–Poisson bracket; a 10-parameter family on gl(3)*. Kroneckerity, hence completeness of the canonical family, follows if codim Sing π_2 ≥ 2 (Remark 3.2). For gl(3)* completeness, with Kronecker blocks they describe as of dimensions 1, 2, 3, is only **conjectured** (Remark 7.2).
  - [arXiv:2502.16925](https://arxiv.org/abs/2502.16925), 2025 (abstract only): quadratic brackets on gl(n) generalising Sklyanin's; argument shift gives the compatible linear brackets.
  - [arXiv:2509.24054](https://arxiv.org/abs/2509.24054), 2025, on gl(N), and [arXiv:2204.02077](https://arxiv.org/abs/2204.02077), 2022, on gl(n,R) and Toda lattices (abstract only).
  - [Li, Li, Lu, 2024, v2 Mar 2026, arXiv:2411.18904](https://arxiv.org/abs/2411.18904) (read theorem): polynomial integrable systems on *linearisations* of Poisson varieties with cluster structures. One bracket, not bi-involution.
- **What remains:** Algebraic types for most of these pencils; completeness for gl(3)*; r-matrix and elliptic brackets on gl(n).
- **Next step for us:** Settle the gl(3)* conjecture by checking codim Sing π_2 ≥ 2 with computer algebra, first at random parameters, then generically. Tractability: high.

<a id="p5-9"></a>

### 5.9 — Polynomial integrable systems for quadratic Poisson brackets
- **Folder:** [solutions/5.9-quadratic-poisson-brackets](../solutions/5.9-quadratic-poisson-brackets/)
- **Status:** `REFUTED` as worded, **by our own short proof below** (not from the literature, not externally reviewed)
- **Confidence:** high in the counterexample (proof checked twice, two independent computer checks); medium that it is new. Several searches, including for Poisson centralisers of log-canonical brackets, found no statement of it, but it is close in spirit to known centraliser results for generic quantum tori, so an expert may call it folklore.
- **Problem:** Does every quadratic Poisson bracket on a vector space admit a complete set of commuting polynomials, as linear brackets do by Sadetov's theorem?
- **What is known:** No paper found that states or answers the question for general quadratic brackets.
- **Own remark: counterexample in dimension 3.** Take {x,y}=αxy, {x,z}=βxz, {y,z}=γyz with α, β, γ linearly independent over Q, e.g. 1, √2, √3. The rank is 2, so an integrable system needs 3 − 1 = 2 algebraically independent commuting polynomials. Suppose f, g are such.
  1. All elements of K[f,g] commute. Fix a monomial order. If all leading exponents of K[f,g] lay on one line through 0, the span of f^i g^j, i+j ≤ N, would contain only O(N) distinct leading exponents. But its dimension is about N²/2, a contradiction. So there are h1, h2 ∈ K[f,g] with linearly independent leading exponents u, v.
  2. The coefficient of x^{u+v} in {h1,h2} is a non-zero multiple of α(u1v2−u2v1)+β(u1v3−u3v1)+γ(u2v3−u3v2), so this vanishes. By Q-independence all three minors vanish, so u ∥ v, a contradiction.

  The same argument works in every dimension n ≥ 3 with Q-independent coefficients.
  Computer check (coefficients random mod 2^61−1): for test polynomials f of degree 1 and 2, dense and monomial, the homogeneous polynomials of degree ≤ 7 commuting with f formed a space of dimension at most 1 in each degree, as the proof predicts; in a control case with Casimir xyz extra ones appeared. A second check, with α, β, γ symbolic and eight test polynomials f, gave centralisers in degree ≤ 4 of exactly the dimension of span{1, f, f², …}.
- **What remains:** A corrected question. For a log-canonical bracket with matrix A the argument gives a sharp answer: the maximal number of independent commuting polynomials is the largest dimension of an A-isotropic subspace spanned by vectors of N^n. Natural versions: (i) brackets with rational coefficients; (ii) analytic or multivalued integrals instead of polynomials (here x^γ y^{−β} z^α is a multivalued Casimir); (iii) unimodular quadratic brackets.
- **Next step for us:** Have the proof checked, search the skew-polynomial/quantum-torus literature for a known analogue, then write a short note with the corrected question. Tractability: high for the note, unknown for version (i).

<a id="p5-10"></a>

### 5.10 — Closed manifolds with a gl-regular Nijenhuis operator
- **Status:** `PARTIAL` (dimension 2 solved in the real analytic class)
- **Confidence:** high for dimension 2 analytic (theorem read, refereed); medium for the rest being open.
- **Problem:** Describe closed manifolds admitting a Nijenhuis operator that is algebraically regular at every point.
- **What is known:**
  - [Bolsinov, Konyaev, Matveev, Nijenhuis Geometry III, arXiv:2007.09506](https://arxiv.org/abs/2007.09506), Rev. Mat. Iberoam. 40 (2024), 155–188 (read theorem). Thm 1.3, **real analytic**, closed connected surfaces: (1) orientable, L = αId+βA with A a complex structure, β ≠ 0; (2) torus or Klein bottle, two distinct real eigenvalues everywhere; (3) torus, a Jordan block everywhere; (4) torus or Klein bottle, one eigenvalue constant. So the sphere and genus ≥ 2 have only type (1), and non-orientable surfaces other than the Klein bottle have none.
  - [Bolsinov, Konyaev, Matveev, Nijenhuis Geometry, arXiv:1903.04603](https://arxiv.org/abs/1903.04603), Adv. Math. 394 (2022), 108001 (read theorem): on closed manifolds non-real eigenvalues are constant (Thm 6.1) and there are no differentially non-degenerate points (Cor. 6.1); on S^4 all eigenvalues are real (Cor. 6.2).
  - The 2021 slides say analyticity matters: smooth counterexamples to the two-dimensional list exist. They call the general problem "much harder".
- **What remains:** The smooth case in dimension 2; all of dimension ≥ 3.
- **Next step for us:** Closed 3-manifolds of constant algebraic type first (distinct real eigenvalues, a 3×3 Jordan block, 2+1), which is a question about foliations; then use the partial normal forms in [arXiv:2607.04913](https://arxiv.org/abs/2607.04913). Tractability: med for constant type, low in general.

<a id="p5-11"></a>

### 5.11 — Compactly supported Nijenhuis operators of a given Segre type
- **Status:** `OPEN`
- **Confidence:** medium. No resolving work found (one alphaXiv search on compact support, Jordan blocks and closed manifolds, web searches, the later lists as far as read). The 2021 slides still pose it and say the Jordan-block case is open.
- **Problem:** Given a Segre characteristic, is there a compactly supported Nijenhuis operator on R^n with that constant type on some domain? Find necessary and sufficient conditions.
- **What is known:** From the 2018 paper: yes for semisimple type with real eigenvalues; no if some eigenvalue is non-real (consistent with Thm 6.1 of arXiv:1903.04603); yes for a 2×2 Jordan block of the form [[y,x],[0,y]].
  - Related, local: [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), §10, calls the description of nilpotent Nijenhuis operators with a given Jordan structure "open and quite difficult" and links it to flags of distributions. Bolsinov–Konyaev–Matveev, J. Geom. Phys. 218 (2025), 105656, gives tensorial criteria in dimensions 3 and 4 for an upper triangular form when there is one eigenvalue and one Jordan block (cited).
- **What remains:** Single Jordan blocks of size ≥ 3; mixed types. The slides say simply that the Jordan-block case is open, while the 2018 paper claims a 2×2 example; the reason for the difference is unclear.
- **Next step for us:** Write out the 2×2 example, then try a 3×3 block through a compactly supported map Φ = (σ_1,σ_2,σ_3) in L = J^{-1}L_comp J, or through extension from an annulus as the slides suggest. Tractability: med.

<a id="p5-12"></a>

### 5.12 — Real analytic Nijenhuis operators on closed surfaces, real generically distinct eigenvalues
- **Status:** `PARTIAL` (torus and Klein bottle done; sphere examples reported; arbitrary genus announced only)
- **Confidence:** medium. The announcement and later remarks do not fully agree.
- **Problem:** Construct such examples on closed two-dimensional surfaces.
- **What is known:**
  - [arXiv:2007.09506](https://arxiv.org/abs/2007.09506), Examples 6.1–6.3 (read): explicit operators on the torus and Klein bottle, e.g. diag(f(φ1), g(φ2)) with f < c < g.
  - 2021 slides: examples with linearisable singular points exist on the sphere and torus, related to integrable geodesic flows.
  - [arXiv:1903.04603](https://arxiv.org/abs/1903.04603), Section 7 (read): **announces** a construction of analytic R-diagonalisable operators on closed surfaces of every genus g ≥ 0, and says that non-degenerate singular points force g = 0, 1. The promised paper ("Nijenhuis Geometry 5") was not found.
- **What remains:** A published construction for genus ≥ 2. The 2021 slides, later than the announcement, say such operators "should" exist on all closed surfaces but that it is not yet clear how to construct them explicitly.
- **Next step for us:** Look for L on genus ≥ 2 with very degenerate singular points, e.g. from pairs of analytic functions (tr L, det L) satisfying the cancellation condition of 5.13; ask the authors about the announced construction. Tractability: med.

<a id="p5-13"></a>

### 5.13 — Functions f(x,y) with (f_x(x−f_x)−f)/f_y smooth
- **Status:** `PARTIAL`
- **Confidence:** high. Theorems read; re-posed as open in Nov 2026 (Problem 72 of arXiv:2611.39065, with another sign convention).
- **Problem:** Describe germs f at 0 with f_y ≢ 0, f_y(0,0) = 0, for which this quotient extends smoothly.
- **What is known:** [Akpan, Singularities of two-dimensional Nijenhuis operators, arXiv:2503.11852](https://arxiv.org/abs/2503.11852), Eur. J. Math. 8 (2022), 1328–1340 (read theorem). With g = x²/4 − f:
  - g_yy(0,0) ≠ 0, smooth: g = ±y² or ±y² + x²/4 in suitable coordinates (Thm 3.7);
  - order 3 in y, analytic: g = y³ or y³ + x²/4 (Thm 3.9);
  - g = G(y) with a finite-order zero is admissible (Thm 4.1), with a flat counterexample (Remark 4.2);
  - g = a(x)+b(x)y (Thm 4.4); homogeneous of degree ≠ 2: g = ±x^m(ax+by)^k, b ≠ 0, k ≥ 1, m ≥ 0, m ≠ 1 (Thm 4.6).
  - gl-regular analytic case fully classified in [arXiv:2007.09506](https://arxiv.org/abs/2007.09506), Thm 6.1.
  - Related, with a metric added: [Akpan, Singularities of Separation Coordinates, Nov 2026, arXiv:2611.02939](https://arxiv.org/abs/2611.02939), preprint (introduction read): complete local classification, dimension 2, real analytic, of the operators attached to a quadratic integral of a (pseudo-)Riemannian metric. The metric is an extra condition, so this does not settle 5.13, but its normal forms are a source of admissible f.
- **What remains:** Order ≥ 4 in y; non-homogeneous germs in general; flat smooth germs.
- **Next step for us:** Order 4 in y by the method of Thm 3.9, with computer algebra for the resulting ODE system; then look for a pattern in k. Tractability: high.

<a id="p5-14"></a>

### 5.14 — n-dimensional version: admissible singular maps Φ = (σ_1,…,σ_n)
- **Status:** `PARTIAL`
- **Confidence:** high. Re-posed as open in Nov 2026 (Problem 68 of arXiv:2611.39065; its Section 10 treats gl-regular operators in dimension 3 and says the full classification remains open).
- **Problem:** Describe Φ, singular at 0 and regular almost everywhere, for which L = J^{-1}L_comp J extends smoothly.
- **What is known:**
  - [Akpan, Almost Differentially Nondegenerate Nijenhuis Operators, arXiv:2503.11860](https://arxiv.org/abs/2503.11860), Russ. J. Math. Phys. 29 (2022), 413–416 (read theorem). Thm 2.6: for n > 2, if σ_1..σ_{n−1} are coordinates and σ_n has a Morse singularity in the last variable, the only normal form is σ_n = ±y².
  - [Akpan, Oshemkov, arXiv:2503.11865](https://arxiv.org/abs/2503.11865), Russ. J. Math. Phys. 30 (2023), 425–431 (abstract only): elementary singularities, n = 3.
  - [arXiv:2007.09506](https://arxiv.org/abs/2007.09506), Thms 1.1–1.2 (read): analytic gl-regular operators have a companion form determined by n functions of one variable.
  - [Akpan, Manenti, 2026, arXiv:2607.04913](https://arxiv.org/abs/2607.04913) (preprint, read; the proof is labelled a sketch): Bolsinov's conjecture for n = 3. In companion form, if on the z-axis g_0 has order 1 and h_0 has order k ≥ 2, then f = x, g = z(α+y), h = εz^k. According to [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), §10, the same paper also covers some more degenerate cases, including some with det L ≡ 0.
  - [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), Problems 62–66, splits n = 3 into concrete cases. One may assume h_0 = z^k. Named first targets: all gl-regular operators with k = 2 (Problem 64); k = 2 and g_0 ≡ 0 with f_0 arbitrary (65); f_0 ≡ g_0 ≡ 0 with h_0 = z^k (66). Problem 63 asks when two triples (f_0, g_0, h_0) give equivalent operators. Problem 74 asks how the critical set of Φ relates to the singular set of L, and whether at a nilpotent Jordan block the critical set is always the smooth hypersurface det L = 0.
- **What remains:** most of n = 3 with g_0 of order ≥ 2; all non-gl-regular singularities for n ≥ 3 in general; the smooth category; stability.
- **Next step for us:** start with Problem 66 (f_0 ≡ g_0 ≡ 0, h_0 = z^k), where the Taylor coefficients depend on k alone and can be computed by machine, then Problem 65; also write out the "technical part" of their induction. Tractability: med/high.

<a id="p5-16"></a>

### 5.16 — Homogeneous σ_1,…,σ_n (deg σ_k = k) giving a linear L
- **Status:** `PARTIAL` (n ≤ 3 solved over R)
- **Confidence:** high. Two independent classifications for n = 3; the general case is re-posed in Nov 2026 (Problem 69 of arXiv:2611.39065).
- **Problem:** Classify such tuples, i.e. differentially non-degenerate left-symmetric algebras (LSAs).
- **What is known:**
  - n = 2: 4 real algebras (b4^±, c5^±), from [Konyaev, Nijenhuis geometry II, arXiv:1903.06411](https://arxiv.org/abs/1903.06411), Differential Geom. Appl. 74 (2021), 101706 (abstract only; list as quoted by Scapucci).
  - n = 3: exactly 8 over R, 4 decomposable and 4 indecomposable: [Scapucci, 2024, arXiv:2404.11282](https://arxiv.org/abs/2404.11282) (read theorem; computer-algebra assisted), published in 2024 MATRIX Annals, Part I (Springer, 2026), 287–315. Also Degtyareva, Moscow Univ. Math. Bull. 79:4 (2024), 192–197 (seen only as a reference). Scapucci also gives some families for every n.
  - Related: [Manenti, Scapucci, 2026, arXiv:2611.16954](https://arxiv.org/abs/2611.16954) (preprint, read theorem): all eight are non-degenerate (linearisable) formally and analytically. For any n, formal non-degeneracy implies analytic (Prop. 2.7).
  - All left-symmetric algebras in dimension 3, not only these: over R, [Aït Aissa–El Bourkadi–Mansouri, 2026, arXiv:2606.29317](https://arxiv.org/abs/2606.29317); over C, [Abdurasulov–Daukeyeva–Saydaliyev, 2026, arXiv:2607.28254](https://arxiv.org/abs/2607.28254), which adds a one-parameter family missing from Bai's older list (abstracts only). [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), Problem 67, asks for an independent check of both through linear Nijenhuis operators, and for higher dimensions.
- **What remains:** n ≥ 4. Side questions in [arXiv:2611.39065](https://arxiv.org/abs/2611.39065): are all such algebras non-degenerate (Problem 70; yes for n = 3 by the paper above), and is a direct sum of two non-degenerate algebras non-degenerate (Problem 71)? The authors say the diagonal algebra is the only non-degenerate example they know in every dimension.
- **Next step for us:** n = 4. Take σ_1 linear, normalise σ_2, impose divisibility by det J and solve with Gröbner bases, starting with indecomposable algebras; use the n-dimensional families as a check. Tractability: med/high.

<a id="p5-17"></a>

### 5.17 — Singularities of Φ for bi-Hamiltonian systems with recursion operator R
- **Folder:** [solutions/5.17-bihamiltonian-singularities](../solutions/5.17-bihamiltonian-singularities/)
- **Status:** `OPEN` in the literature. **Our own short argument** settles the points where R has n distinct eigenvalues; eigenvalue collisions stay open
- **Confidence:** high. Re-posed in Nov 2026 (Problem 75 of arXiv:2611.39065), including the Eliasson question.
- **Problem:** Describe singularities of Φ = (σ_1,…,σ_n) through the singular points of R, their linearisations and LSAs; when are they non-degenerate in the Eliasson sense?
- **What is known:** [Bolsinov, Konyaev, Matveev, 2020, arXiv:2001.04851](https://arxiv.org/abs/2001.04851), Eur. J. Math. 8 (2022), 1355–1376 (read theorem; it cites 5.17). Thm 2.1, real analytic: if d tr L, …, d tr L^n are independent at p (dim M = 2n), there are Darboux coordinates in which L is an explicit matrix, the cotangent (Turiel) lift of a companion form. This covers points where the *algebraic type* of L jumps, but there Φ is a submersion, so singularities of Φ itself are not touched.
  - The analogous theory for Kronecker pencils is [Bolsinov–Izosimov, arXiv:1203.3419](https://arxiv.org/abs/1203.3419), which says the symplectic case is not treated and remains open (introduction and parts of §4 read). We found no later paper that treats it.
- **Own remark 1: distinct eigenvalues (dim M = 2n, both forms closed, R = ω0⁻¹ω1).** Suppose R(p) has n distinct eigenvalues, each of multiplicity 2.
  1. The splitting theorem for Nijenhuis operators makes R block diagonal in product coordinates. The blocks are orthogonal for ω0, and dω0 = 0 forces each block of ω0 to depend on its own coordinates only. So (M, ω0, ω1) is locally a product.
  2. A real eigenvalue gives a surface with R = λ·Id. There **any** smooth function λ is allowed, since λ·Id is Nijenhuis in dimension 2 and λω0 is closed. A complex pair gives a complex surface with ω0 = Re Ω and R = multiplication by any holomorphic function λ.
  3. The σ's are local coordinates in the space of the λ_i, because the λ_i(p) are distinct. So near p the fibration of Φ is that of (λ_1,…,λ_n), one independent function per factor.

  Hence p is non-degenerate in the Eliasson sense **iff** each λ_i is either regular or has a non-degenerate critical point at p. Real minima and maxima give elliptic blocks, real saddles hyperbolic ones, complex λ focus-focus ones. All types occur. So the question repeated as Problem 75 in 2026, whether such singularities can be non-degenerate, has the answer yes.
  Computer check in dimension 4 (sympy): elliptic-elliptic λ = 1+(q1²+p1²)/2, 2+(q2²+p2²)/2; elliptic-hyperbolic with λ_2 = 2+q2p2; focus-focus λ = i+zw. In each case both forms are closed, R is Nijenhuis, σ1 and σ2 commute, dΦ(0) = 0, the two Hessians are independent, and the linearised spectrum is simple and of the expected type.
- **Own remark 2: cotangent (Turiel) lifts are never non-degenerate at critical points of Φ.** For a lift the σ_i depend on q only. Every linearised operator on the reduced space then maps q-directions to p-directions and kills the latter, so it is nilpotent. A Cartan subalgebra of sp is not made of nilpotent operators.
- **What remains:** Points where eigenvalues of R collide, which is where the singular points of R, linearisations and left-symmetric algebras of the question enter. Also Problem 76 (which pairs ω0, ω1 reduce to the Turiel form; by the two remarks, those with a non-degenerate critical point of Φ do not) and Problem 77 (why the lift of a non-constant nilpotent operator becomes constant).
- **Next step for us:** Have the two remarks checked by an expert; they are elementary and may be known. Then take n = 2 and a point where the two eigenvalues collide, first with R(p) = c·Id: classify the linear parts of R compatible with ω0 and compute the Hessians of σ1, σ2. Tractability: high for the note, med for collisions.
