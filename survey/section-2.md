# Section 2 — Topology and symplectic invariants of singular Lagrangian fibrations

[← All problems](README.md)

Search window 2018 – Dec 2026. "read theorem" = the theorem and its hypotheses were read in the paper; "abstract only" = only title/abstract/snippet seen. "Preprint" means no journal version was seen in this search, not that none exists. Lines marked *(our inference)* are not stated in any paper and need checking before use.

**Main dependencies.** 2.2 is a special case of 2.1. 2.4 is a special case of 2.3. The best single source for what is still open is Palmer's survey, [Palmer, 2025, arXiv:2510.05337](https://arxiv.org/abs/2510.05337) (preprint).

<a id="p2-1"></a>

### 2.1 — When does the singular affine base determine the fibration?
- **Status:** `PROGRAMMATIC` (true in a growing list of cases, false in general, no general theorem)
- **Confidence:** high; a 2025 survey calls it "a key open question" and cites this very question
- **Problem:** Find additional assumptions under which "affinely equivalent bases ⇒ fiberwise symplectomorphic singular Lagrangian fibrations" becomes a theorem.
- **What is known:**
  - *True, parabolic case.* C^∞: the integer affine structure is a complete invariant near parabolic orbits, cuspidal tori and flaps, 2 d.o.f. [Kudryavtseva–Martynchuk, 2021, arXiv:2110.13758](https://arxiv.org/abs/2110.13758) (read theorem; preprint). The analytic parabolic/cuspidal case is [Bolsinov–Guglielmi–Kudryavtseva, 2018, arXiv:1802.09910](https://arxiv.org/abs/1802.09910) (Phil. Trans. R. Soc. A 376, 20170424; read as Part II of Guglielmi's thesis).
  - *True, unfolded A_n, real-analytic, n d.o.f.* Actions are complete near the singular orbit. [Kudryavtseva, 2025, arXiv:2505.12169](https://arxiv.org/abs/2505.12169) (read theorem; Regul. Chaotic Dyn. 30 (2025)).
  - *True, semitoric with every focus-focus fibre once-pinched*, dim 4. [Tang, 2024, arXiv:2401.10881](https://arxiv.org/abs/2401.10881) (read theorem; preprint).
  - *True, 1 d.o.f., real-analytic:* all singularities nondegenerate or of the form y^p − x^q with p ≠ q primes, one critical point per singular fibre. [Guglielmi, SISSA thesis, 2018](https://www.math.sissa.it/sites/default/files/PhD_Thesis_pdf/PHD.pdf) (statement of Cor. 3.3 read in the thesis introduction).
  - *Regular and elliptic:* classification by affine base plus a Chern-type class, extended to elliptic singularities in [Mol, 2024, arXiv:2401.00570](https://arxiv.org/abs/2401.00570) (abstract only; described in Palmer's survey).
  - *False, 1 d.o.f.:* for H = ξ² + x^{2ℓ}, ℓ ≥ 2, there are symplectic forms with identical actions that are not fiberwise equivalent, both C^∞ and analytic. [Martynchuk–Vũ Ngọc, 2023, arXiv:2305.01814](https://arxiv.org/abs/2305.01814) (read theorem, Remark 4.2 and Thms 4.4, 4.7; preprint, v3 2024).
  - *False, 2 d.o.f.:* multi-pinched focus-focus fibres, see 2.2.
- **What remains:** A rigorous definition of "singular affine manifold" and of equivalence, then a general sufficient condition. Hyperbolic blocks in ≥2 d.o.f., general degenerate singularities and global gluing obstructions are not covered.
- **Next step for us:** Both known failures come from data the actions cannot see: an odd-in-x term for x^{2ℓ}, and comparisons between several focus points on one fibre. Try to prove a criterion of the form "the principle holds iff the action map on relative cohomology of the fibration is injective", starting in 1 d.o.f. with isolated quasi-homogeneous singularities. Tractability: med (1 d.o.f.), low (general).

<a id="p2-2"></a>

### 2.2 — Almost toric fibrations: does the affine base suffice?
- **Status:** `SOLVED (claimed, unrefereed)` — answer **NO in general**, YES for once-pinched semitoric systems
- **Confidence:** medium-high; the theorems were read and the m = 2 counterexample rechecked by hand, but the source is a preprint with a slip in one printed example
- **Problem:** If two 4-dim almost toric fibrations (only elliptic and focus-focus singularities) have affinely diffeomorphic bases, are they symplectomorphic?
- **What is known:**
  - [Tang, 2024, arXiv:2401.10881](https://arxiv.org/abs/2401.10881) (read theorem; preprint) explicitly addresses this problem. Thm 4.5/Cor. 4.6: for semitoric systems with all focus-focus fibres once-pinched, affine equivalence ⇔ isomorphism. Ex. 4.12, 4.13 and Thm 4.15: with m ≥ 2 pinches on one fibre there are affinely equivalent, non-symplectomorphic systems.
  - **Slip to be aware of:** Example 4.14 as printed, with complex parameters a, b, does not fit the paper's own sign/reality convention. With a = iα, b = iβ, α, β real and αβ ≠ 0, the m = 2 counterexample works *(our check)*.
  - [Tang, 2024, arXiv:2410.08175](https://arxiv.org/abs/2410.08175) (read theorem; preprint): compact almost toric systems with proper momentum map, connected fibres and base a disk are classified by base + Taylor series labels + relative twisting indices, with no circle action needed.
  - Background for multi-pinched fibres: [Pelayo–Tang, arXiv:1803.00998](https://arxiv.org/abs/1803.00998) (J. Fixed Point Theory Appl. 26 (2024) No. 6) and [Palmer–Pelayo–Tang, arXiv:1909.03501](https://arxiv.org/abs/1909.03501) (RACSAM 118 (2024) No. 161) (abstract only).
- **What remains:** The positive statement for once-pinched almost toric fibrations *without* an S¹-action is not stated anywhere we looked; it seems to follow by combining the two Tang papers *(our inference)*. General bases (not a disk) and the exact size of the failure for m ≥ 2 are also open as far as we found.
- **Next step for us:** Write out the once-pinched almost toric theorem, then describe all fibrations over a fixed affine base for m = 2. Tractability: high for the first, med for the second.

<a id="p2-3"></a>

### 2.3 — Local symplectic invariants of degenerate singularities
- **Status:** `PARTIAL`
- **Confidence:** high for the A_k results (theorems read); medium that no broader real classification exists
- **Problem:** Do diffeomorphic degenerate singularities have local symplectic invariants? How many, and of what kind? Already meaningful for 1 d.o.f.
- **What is known:**
  - *1 d.o.f., type A_{k−1}, complete.* [Martynchuk–Vũ Ngọc, 2023, arXiv:2305.01814](https://arxiv.org/abs/2305.01814) (read theorem; preprint). Normal form H = ξ² ± x^k, ω = Σ_{i=0}^{k−2} x^i c_i(H) dξ∧dx. Up to H-preserving maps there are k−1 functions of one variable; up to fibration-preserving maps c_0 can be set to 1, leaving k−2. For even k there is one extra sign ambiguity. In the analytic case and for k odd or H = ξ² − x^k only the Taylor series matter; for H = ξ² + x^{2ℓ} in C^∞ some invariants are function germs and others Taylor series.
  - So the answer to "do they exist?" is **yes**, in 1 d.o.f., for k ≥ 3.
  - *Parabolic orbits:* invariants exist near the orbit but none at the point. [arXiv:2110.13758](https://arxiv.org/abs/2110.13758), analytic Thm 1.6 (read theorem).
  - *Unfolded A_n, analytic, n d.o.f.:* no invariants at the point; n−1 analytic germs in n variables near the orbit; n−1+ℓ germs near the fibre, ℓ = number of components of the fibre minus the orbit. [Kudryavtseva, 2025, arXiv:2505.12169](https://arxiv.org/abs/2505.12169) (read theorem; Regul. Chaotic Dyn. 30 (2025)). The paper says the general degenerate case is left open.
  - The complex-analytic 1-d.o.f. case for general isolated singularities goes back to Françoise (1978), as cited in 2305.01814.
- **What remains:** Real C^∞ classification beyond A_k in 1 d.o.f. (D_k, E_k, singularities with moduli); any degenerate type in ≥2 d.o.f. other than unfolded A_n. Whether two of the parabolic theorems have C^∞ analogues was open in 2110.13758 (Remark 1.7).
- **Next step for us:** Do real D_4 (H = x³ − 3xy² and x³ + xy²) in C^∞ with the same method: cohomological equation + Moser path + regularity of local actions. Expected count: μ = 4 functions, 3 up to fibration equivalence *(our inference)*. Tractability: high.

<a id="p2-4"></a>

### 2.4 — Symplectic invariants of Kalashnikov's stable rank-1 singularities
- **Status:** `PARTIAL` (non-resonant parabolic case done; resonant cases open)
- **Confidence:** medium-high; key papers read, no symplectic classification of the resonant types found
- **Problem:** For the typical degenerate rank-1 singularities in 2 d.o.f., one action I₁ is smooth and I₂ is singular. Do I₁, I₂ suffice for the symplectic classification?
- **What is known:**
  - *Order s = 1 (parabolic orbits, cuspidal tori):* yes. Analytic: [arXiv:1802.09910](https://arxiv.org/abs/1802.09910); C^∞: [arXiv:2110.13758](https://arxiv.org/abs/2110.13758) (read theorem).
  - *Resonance ℓ/s, s ≥ 2:* [Kudryavtseva, 2020, arXiv:2008.01067](https://arxiv.org/abs/2008.01067), Prop. 4.3 (read theorem; Eur. J. Math. 2021). In the real-analytic case these orbits are structurally stable under all integrable perturbations, with a persistent "preliminary normal form": H = f_{λ,s}(x,y) on a Z_s-quotient, with an essentially arbitrary Z_s-invariant symplectic form. The symplectic form is **not** normalised, so this is not a symplectic classification. For s = 4 there is an extra function a(λ) that affects the smooth structure.
  - A persistent C^∞ Hamiltonian circle action exists near every parabolic orbit: [arXiv:2106.04838](https://arxiv.org/abs/2106.04838) (abstract only).
- **What remains:** Normalise the symplectic form for s = 2, 3, 4, ≥5 and decide whether the actions separate the classes.
- **Next step for us:** Start with s = 2, H = x² ± y⁴ + λy². Warning sign: at λ = 0 this is the A_3 type, and for x² + y⁴ actions alone are *not* complete without symmetry (see 2.3). But the missing invariant c_1 multiplies an odd term, and Z_2-invariance of ω forces it to vanish, so the actions may suffice after all *(our inference; needs the parametric version in λ)*. A clean, publishable first target. Tractability: high for s = 2 analytic, med for s = 3, 4, C^∞.

<a id="p2-5"></a>

### 2.5 — Recovering the singularity type from action asymptotics
- **Status:** `PARTIAL` (1 d.o.f. nondegenerate case known; no result found for ≥2 d.o.f.)
- **Confidence:** medium; "nothing found" for ≥2 d.o.f. rests on our searches only
- **Problem:** Can the type of a singularity be read off from the asymptotics of the actions near the singular fibre? For example, does h ln h characterise nondegenerate hyperbolic singularities?
- **What is known:**
  - *1 d.o.f., real-analytic:* a singularity is nondegenerate iff its periods are logarithmic, via toric resolutions. [Guglielmi, SISSA thesis, 2018](https://www.math.sissa.it/sites/default/files/PhD_Thesis_pdf/PHD.pdf), Props 4.5–4.7 (statement read in the introduction; proofs not checked). This is reference [99] of the problem list.
  - For A_{k−1} the period expansion has exponents (i+1)/k − 1/2, but for H = ξ² + x^{2ℓ} the actions miss some symplectic invariants: [arXiv:2305.01814](https://arxiv.org/abs/2305.01814) (read theorem). They miss symplectic data, not the type.
  - Direct (not inverse) asymptotics near focus-focus singularities: [arXiv:1412.2414](https://arxiv.org/abs/1412.2414), "Asymptotics of action variables near semi-toric singularities" (abstract only).
- **What remains:** The inverse question for degenerate types in 1 d.o.f., and everything in ≥2 d.o.f.
- **Next step for us:** Leading exponents alone cannot work: x² ± y^{12} (A_11) and x³ + y⁴ (E_6) both give h^{−5/12}, because 1/2 + 1/12 = 1/3 + 1/4, and all E_6 exponents occur among the A_11 ones *(our hand calculation)*. So ask instead whether exponents plus the topology of the base determine the type. Then test the 2-d.o.f. claim "log term along a codim-1 stratum ⇒ hyperbolic" by symplectic reduction. Tractability: high (1 d.o.f. table), med (2 d.o.f., rank 1).

<a id="p2-6"></a>

### 2.6 — Singularities of algebraically integrable systems, ≤3 d.o.f.
- **Status:** `PARTIAL` (far from complete)
- **Confidence:** medium; no claimed full classification was found
- **Problem:** Describe all topological types of singularities occurring in algebraically integrable systems with at most 3 d.o.f., then their symplectic invariants.
- **What is known:**
  - *Nodal spectral curves:* for polynomial matrix systems and Beauville systems, a nodal spectral curve forces all singular points on the fibre to be nondegenerate, and the Williamson type is read off from the real structure. [Izosimov, 2015, arXiv:1509.08996](https://arxiv.org/abs/1509.08996) (read theorem). Local only. The paper states that no classification of degenerate singularities exists, and conjectures a link with plane curve singularities.
  - *Mumford systems (hyperelliptic, any genus, complex):* every singular fibre is stratified by smooth equidimensional strata, and lower strata are maximal strata of lower-genus systems. [Fittouhi, 2019, arXiv:1902.07994](https://arxiv.org/abs/1902.07994) (read theorem; preprint, in French). Fibres only, not neighbourhoods or real forms.
  - *Codimension-1 fibres of complex abelian fibrations:* a Kodaira-type classification for minimal δ-regular fibrations over a curve, any fibre dimension. [Y.-J. Kim, 2026, arXiv:2603.02347](https://arxiv.org/abs/2603.02347) (read theorem; preprint). The symplectic form plays no role there.
  - *Topological input:* algorithm for semi-local saddle-focus singularities with 3 d.o.f. [arXiv:2301.10298](https://arxiv.org/abs/2301.10298) (abstract only); structural stability of nondegenerate fibres under a connectedness condition [Kudryavtseva–Oshemkov, 2021, arXiv:2112.00130](https://arxiv.org/abs/2112.00130) (read theorem; Russ. J. Math. Phys. 29 (2022)); hyperbolic 1:1 resonance [Kudryavtseva–Lerman, 2026, arXiv:2612.33057](https://arxiv.org/abs/2612.33057) (read theorem; preprint; smooth/topological, not symplectic).
- **What remains:** Cuspidal and worse spectral curves; passage from fibres to neighbourhoods; real forms; symplectic invariants of all of these.
- **Next step for us:** Genus 2 Mumford system (2 d.o.f.): list the root patterns of the degree-5 polynomial h, use Fittouhi's strata for the fibres, and identify each real singularity. A double root should give nondegenerate points (Izosimov); test whether a triple root gives a parabolic orbit. Tractability: high for this example, low for the full problem.

<a id="p2-7"></a>

### 2.7 — Semitoric classification with hyperbolic blocks
- **Status:** `OPEN` (with partial invariants)
- **Confidence:** high; a 2025 survey says hypersemitoric systems have "not yet been classified"
- **Problem:** Extend the Pelayo–Vũ Ngọc classification to systems whose nondegenerate singularities may have hyperbolic blocks.
- **What is known:**
  - Openness: [Palmer, 2025, arXiv:2510.05337](https://arxiv.org/abs/2510.05337), §§4.4, 7.4 (read; preprint).
  - A polytope-type affine invariant for compact hypersemitoric systems (4-dim, effective S¹, singularities nondegenerate or parabolic), not claimed complete: [Efstathiou–Hohloch–Santos, 2024, arXiv:2411.17509](https://arxiv.org/abs/2411.17509) (read theorem; preprint).
  - Every compact 4-dim Hamiltonian S¹-space lifts to a hypersemitoric system: [Hohloch–Palmer, arXiv:2105.00523](https://arxiv.org/abs/2105.00523) (as stated in Palmer's survey).
  - Local/semi-local building blocks: flaps and cuspidal tori are classified by the affine structure in C^∞ ([arXiv:2110.13758](https://arxiv.org/abs/2110.13758), read theorem).
  - Overviews: [arXiv:2307.04483](https://arxiv.org/abs/2307.04483), [arXiv:2308.16346](https://arxiv.org/abs/2308.16346) (abstract only).
- **What remains:** A complete invariant list and a realisation theorem. Allowing hyperbolic points while excluding parabolic ones is unnatural, since hyperbolic-regular families typically end at parabolic points. Fibres with several hyperbolic orbits, and hyperbolic-hyperbolic points (which cannot occur with a global S¹-action), need separate treatment.
- **Next step for us:** Classify the smallest class: one flap, no other hyperbolic points, and otherwise simple semitoric. Glue the flap theorem to the semitoric invariants. Tractability: med.

<a id="p2-8"></a>

### 2.8 — Complexity-one invariants versus higher-dimensional semitoric invariants
- **Status:** `PARTIAL` (dim 4 known; higher dimension open)
- **Confidence:** medium-high; listed as future work in the 2025 survey
- **Problem:** For a compact 2n-manifold with a Hamiltonian (S¹)^{n−1}-action extended to an integrable system without hyperbolic blocks, relate the invariants of the complexity-one space to those of the system.
- **What is known:**
  - 2n = 4: Hohloch–Sabatini–Sepe (2015), already cited in the problem list.
  - *First structural step in all dimensions:* if the torus moment map is proper, tall singular points are nondegenerate and none has both a hyperbolic block and connected stabiliser, then all fibres are connected and all reduced spaces are simply connected. [Sepe–Tolman, 2024, arXiv:2402.05814](https://arxiv.org/abs/2402.05814), Thm 1.6 (read theorem; preprint, v4 Feb 2026). In particular, systems as in 2.8 force **genus 0** reduced spaces, so not every complexity-one space can occur. The authors hope this leads to a higher-dimensional classification.
  - Extension to some degenerate ("ephemeral") points: [Sepe–Tolman, 2025, arXiv:2510.16976](https://arxiv.org/abs/2510.16976) (abstract only).
  - Recent complexity-one work: [arXiv:2607.00441](https://arxiv.org/abs/2607.00441), [arXiv:2607.28837](https://arxiv.org/abs/2607.28837), [arXiv:2603.12404](https://arxiv.org/abs/2603.12404) (abstract only).
  - Openness: [Palmer, 2025, arXiv:2510.05337](https://arxiv.org/abs/2510.05337), §7.4.2 (read; preprint).
- **What remains:** There is no semitoric classification for 2n ≥ 6 to compare with. Which complexity-one spaces of genus 0 extend, and how the "painting" and skeleton are read off from the system, is open.
- **Next step for us:** In dimension 6 with tall spaces, express the skeleton and painting through the images of focus-focus and elliptic strata, and test on products of a 4-dim semitoric system with a toric S². Tractability: med.

<a id="p2-9"></a>

### 2.9 — Singular fibres of systems from toric degenerations
- **Status:** `PARTIAL` (several families proved; general statement open)
- **Confidence:** high for the listed families; medium that nothing general exists
- **Problem:** Study singular fibres of integrable systems coming from toric degenerations. Conjecture: in most cases degenerate fibres are smooth manifolds or orbifolds, and are isotropic or Lagrangian.
- **What is known:**
  - *U(n) coadjoint orbits (Gelfand–Cetlin):* every fibre is a smooth isotropic submanifold, with a dimension formula and explicit Lagrangian ones. [Bouloc–Miranda–Zung, 2018, arXiv:1803.08332](https://arxiv.org/abs/1803.08332) (read theorem); independently Cho–Kim–Oh, see [arXiv:1911.04132](https://arxiv.org/abs/1911.04132) (abstract only).
  - *SO(n) coadjoint orbits:* every fibre is a smooth isotropic submanifold and an iterated bundle with fibres points or products of spheres; Lagrangian fibres are classified. [Cho–Kim, 2018, arXiv:1806.01529](https://arxiv.org/abs/1806.01529), Thms 4.1, Cor. 7.6 (read theorem). Prop. 5.9 extends this to multiplicity-free Hamiltonian SO(n)-manifolds.
  - *Bending flows on 3D polygon spaces:* fibres are isotropic homogeneous submanifolds or orbifolds. [Bouloc, arXiv:1505.04748](https://arxiv.org/abs/1505.04748) (abstract only).
  - *A large new test class:* Gelfand–Zeitlin-like systems on Lie(K)* for every compact connected K. [Hoffman–Lane, 2020, arXiv:2008.13656](https://arxiv.org/abs/2008.13656) (read theorem). It says nothing about smoothness or isotropy of the singular fibres.
- **What remains:** Any theorem for a general toric degeneration; non-classical K in Hoffman–Lane; symplectic normal forms of *neighbourhoods* (in what we read, known only for the S³ fibre in u(3)*).
- **Next step for us:** The proofs for U(n) and SO(n) use transitivity from multiplicity-free actions, which is missing for general degenerations. Compute the fibres over non-smooth faces for Sp(2) or G_2 in the Hoffman–Lane construction and look for a counterexample or a pattern. Tractability: med.

<a id="p2-10"></a>

### 2.10 — SYZ: singular fibres over the vertices in complex dimension 3
- **Status:** `PARTIAL`
- **Confidence:** medium-high for the local model; medium on the global situation
- **Problem:** For Lagrangian torus fibrations on Calabi–Yau 3-folds, describe clearly the special singular fibres where 1-dimensional families of focus-focus singularities meet.
- **What is known:**
  - *Negative vertex:* a Lagrangian torus fibration of a local model over the 3-ball, with codimension-2 discriminant a Y-graph. The vertex fibre is a solid torus attached to a wedge of two circles, with one boundary generator going to the commutator aba⁻¹b⁻¹; Euler characteristic −1. [Evans–Mauri, 2019, arXiv:1905.09229](https://arxiv.org/abs/1905.09229), Thm 3.4 (read theorem; Ann. H. Lebesgue 4 (2021) 537–570). Caveats: the map is only continuous across strata, the fibres are Lagrangian but not special, the attaching map is known up to homotopy, and there is no compact gluing.
  - *Positive vertex:* the easy case (explicit torus-invariant model, Euler characteristic +1), as described there.
  - *Topological compactification:* codimension-2 discriminant fibrations over integral affine manifolds with singularities, up to homeomorphism, no symplectic structure. [Ruddat–Zharkov, 2020, arXiv:2003.08521](https://arxiv.org/abs/2003.08521) (read; an announcement with proofs deferred).
  - *Global, but away from the singular fibres:* for every maximal Calabi–Yau degeneration, a *smooth* Lagrangian torus fibration exists on a region whose volume fraction tends to 1, asymptotically special. [Fernández de Bobadilla–Pełka, 2023, arXiv:2312.13248](https://arxiv.org/abs/2312.13248), Thms 1.1, 1.2 (read theorem; v4 July 2026). It omits the codimension-2 part of the skeleton, so it says nothing about the vertex fibres.
  - *Special Lagrangian, generic region only:* [Li, 2019, arXiv:1912.02360](https://arxiv.org/abs/1912.02360) (abstract only). Not opened: [arXiv:2612.13084](https://arxiv.org/abs/2612.13084), "On the SYZ Mirror of a Compact Calabi–Yau Threefold" (Dec 2026).
- **What remains:** A smooth integrable system (or a proof that none exists with codimension-2 discriminant) near the negative vertex; the fibre up to homeomorphism/symplectic neighbourhood; the special Lagrangian version, where the discriminant is expected to thicken to codimension 1 (Joyce); compact examples.
- **Next step for us:** Take the Evans–Mauri model and compute the action coordinates near the vertex, to decide whether the three focus-focus legs can be smoothed simultaneously. Tractability: low-med.


**Searches behind "nothing found" statements**
alphaXiv and web searches on: singular Lagrangian fibrations and affine structure; degenerate/parabolic/cusp singularities; resonant parabolic orbits and Kalashnikov; asymptotics of action variables; 1-d.o.f. degenerate and isochore normal forms; hyperbolic-hyperbolic/saddle-saddle; structural stability; semitoric, hypersemitoric and complexity one, including dimension > 4; toric degenerations and Gelfand–Cetlin fibres; spectral curves and algebraically integrable systems; special Lagrangian SYZ fibres and negative-vertex local models; papers citing arXiv:1804.03737. Journal-only papers without an arXiv version may be missed.

**Related new problem list**
[Bolsinov–Konyaev–Matveev, Nov 2026, arXiv:2611.39065](https://arxiv.org/abs/2611.39065) (read in full; preprint; the authors disclose using ChatGPT to check arguments, references and grammar). It does not update any Section 2 problem. Its Problems 1–30 and 33–34 ask for the singular fibres, bifurcations and equilibrium points of explicit Benenti systems. They are good worked examples for 2.3–2.7, because the systems separate and the formulas are written out. In particular Problem 3 conjectures a saddle-saddle point on the fibre carrying the KdV two-soliton solution. These systems live on noncompact manifolds with an indefinite metric, so fibres can be noncompact.
