# Section 6 — Poisson geometry and action-angle variables

[← All problems](README.md)

Conventions: "read theorem" = the statement was opened and compared with the problem; "abstract only" = not opened further. "Preprint" = no journal reference seen, which does not prove there is none. Items marked **[our remark]** are our own unrefereed deductions, not literature results.

<a id="p6-3"></a>

### 6.3 — Action-angle coordinates at singular points of a Poisson structure
- **Status:** `PARTIAL`
- **Confidence:** high that special classes are done; medium that no general theorem exists (searches only)
- **Problem:** Extend the action-angle theorem near a Liouville torus to points where the rank of the Poisson structure is not locally constant.
- **What is known:**
  - b-Poisson, under transversality: [Kiesenhofer, Miranda, Scott, 2015, arXiv:1502.03489](https://arxiv.org/abs/1502.03489), J. Math. Pures Appl. 105 (2016). Already cited in the survey; statement read as quoted in 2007.10314.
  - b^m-symplectic, with KAM: [Miranda, Planas, 2023, arXiv:2301.00266](https://arxiv.org/abs/2301.00266), preprint; read theorem (Thm A).
  - Folded symplectic (an analogue, not Poisson): [Cardona, Miranda, 2020, arXiv:2007.10314](https://arxiv.org/abs/2007.10314), IMRN 2022(24); read theorem (Thm 14). Prop. 18 there: no cotangent model in general.
  - Frameworks for wider classes, without an action-angle theorem that we found: [Miranda, Scott, 2018, arXiv:1802.02959](https://arxiv.org/abs/1802.02959) (E-manifolds, Rev. Mat. Iberoam. 37 (2021); abstract only); [Rankin, 2026, arXiv:2605.22519](https://arxiv.org/abs/2605.22519) (to appear in J. Geom. Phys.; read Thm 3.0.1: a linear Poisson structure g* is desingularisable iff g has an abelian ideal of dimension n−r, where 2r is the maximal orbit dimension).
- **What remains:** Arbitrary singular points, in particular normal-crossing, general E-symplectic, and linear structures g*.
- **Next step for us:** Prove the theorem for normal-crossing log-symplectic structures, then for g* satisfying Rankin's criterion. Tractability: med.

<a id="p6-4"></a>

### 6.4 — The same for splittable systems
- **Status:** `OPEN`
- **Confidence:** medium; no resolving work found (alphaXiv discovery, arXiv API and web searches on singular Poisson action-angle, splitting, E-symplectic)
- **Problem:** As 6.3, assuming the system is locally a product of a system on the leaf and one on the transversal. The survey's sentence defining "splittable" is garbled: read literally it says the opposite.
- **What is known:** [Laurent-Gengoux, Miranda, 2013, arXiv:1301.1329](https://arxiv.org/abs/1301.1329), Acta Math. Vietnam. 38 (2013): counterexamples to splitting, and an equivariant local normal form in the split case for a leaf of fixed points of a compact group action (read theorem, Thm 4.1). It is local near a point, not near a torus.
- **What remains:** The semi-global statement near a compact torus.
- **Next step for us:** In the split case, reduce to integrable systems on a transverse Poisson structure vanishing at a point; begin with linearisable transversals. Tractability: med–high.

<a id="p6-5"></a>

### 6.5 — Obstructions to global action-angle coordinates, regular Poisson case
- **Status:** `PARTIAL` (largely answered under a properness hypothesis)
- **Confidence:** high for the proper case
- **Problem:** Determine the obstructions to global action-angle coordinates on regular Poisson manifolds.
- **What is known:**
  - [Fernandes, Laurent-Gengoux, Vanhaecke, 2015, arXiv:1503.00084](https://arxiv.org/abs/1503.00084), already [76] in the survey (abstract only).
  - [Mol, 2023, arXiv:2401.00570](https://arxiv.org/abs/2401.00570), preprint; read theorem (Thms 1–4). For regular **proper** symplectic groupoids, faithful multiplicity-free spaces with a given momentum image are classified by a degree-one class (Lagrangian Chern class); existence is obstructed by a degree-two class (Lagrangian Dixmier–Douady class).
  - [Crainic, Fernandes, Martínez Torres, 2016, arXiv:1603.00064](https://arxiv.org/abs/1603.00064), Astérisque 413 (2019); read theorem (Thms 1.0.1, 3.0.1): leaf space is an integral affine orbifold carrying a symplectic gerbe.
  - Non-regular analogue: Cardona–Miranda 2007.10314, Thm 26 (read): a b-integrable system extending a toric system on a leaf has no global action-angle coordinates if the critical hypersurface is not a trivial mapping torus.
- **What remains:** Regular Poisson manifolds with no proper integration; explicit computations of the classes.
- **Next step for us:** Compute both classes in a small example, and look for a non-integrable regular example with a new obstruction. Tractability: med.

<a id="p6-6"></a>

### 6.6 — Which foliations with affine leaves are moment map images
- **Status:** `PARTIAL`
- **Confidence:** medium
- **Problem:** Characterise the affine foliations that occur as images of moment maps of regular Poisson integrable systems.
- **What is known:** Under proper integrability, momentum images are the Delzant subspaces of the integral affine orbifold of leaves (Mol 2401.00570, read theorem; Crainic–Fernandes–Martínez Torres 1603.00064, read theorem).
- **What remains:** The realisation problem without properness.
- **Next step for us:** Formulate the realisation question for one-parameter families of integral affine manifolds, where the obstruction class is computable. Tractability: med.

<a id="p6-6x"></a>

### 6.6′ (unnumbered) — Closed bases of locally trivial Lagrangian torus fibrations
- **Status:** `PARTIAL`
- **Confidence:** high in dimension 2; medium in dimension 3
- **Problem:** Which closed Bⁿ are bases of Lagrangian Tⁿ-fibrations of a symplectic M²ⁿ?
- **What is known:**
  - B is such a base iff it admits an integral affine structure (take T*B/Λ).
  - Dimension 2: only the torus and the Klein bottle (Mishachev, as quoted in [Kozlov, 2022, arXiv:2212.14089](https://arxiv.org/abs/2212.14089), which classifies the fibrations over the Klein bottle; read theorem).
  - Dimension 3: [Kozlov, 2018, arXiv:1812.09772](https://arxiv.org/abs/1812.09772), Fundam. Prikl. Mat. 22 (2019); read theorem. **Assumes completeness and orientability** (Assumption 1): full list for T³ and nilmanifolds (Thm 2), and all complete ones up to finite cover (Thm 4).
  - Completeness of every compact integral affine manifold is the integral Markus conjecture (Conjecture 3.1.4 in 1603.00064). A 3-dimensional partial result: [Alexandre, 2023, arXiv:2303.16665](https://arxiv.org/abs/2303.16665), preprint, abstract only.
  - **Do not use** [Cocos, 2025, arXiv:2506.14778](https://arxiv.org/abs/2506.14778): its abstract claims completeness for parallel volume, but the arXiv comment on v3 reports an error in the computation.
- **What remains:** Completeness in dimension 3; everything beyond examples in dimension ≥ 4.
- **Next step for us:** Prove completeness for compact 3-manifolds with holonomy in SL₃(Z)⋉R³, using integrality of the linear part. Tractability: low–med.

<a id="p6-7"></a>

### 6.7 — Delzant theorem for generically symplectic Poisson manifolds; regular Poisson version
- **Status:** `PARTIAL`
- **Confidence:** high for the listed classes
- **Problem:** (a) Is there a Delzant theorem when M is Poisson, symplectic on a dense set, with a toric action Hamiltonian there? (b) Is there one for regular Poisson manifolds?
- **What is known:**
  - (a) b-symplectic: [Guillemin, Miranda, Pires, Scott, 2013, arXiv:1309.1897](https://arxiv.org/abs/1309.1897), IMRN 2015 (abstract only).
  - (a) Log-symplectic with normal crossings: [Gualtieri, Li, Pelayo, Ratiu, 2014, arXiv:1407.3300](https://arxiv.org/abs/1407.3300), Math. Ann. 367 (2017); complete classification via a tropical momentum map (abstract only).
  - (a) Folded symplectic analogues, not Poisson: [Hockensmith, 2015, arXiv:1511.08108](https://arxiv.org/abs/1511.08108) (thesis); [Lee, 2015, arXiv:1508.01137](https://arxiv.org/abs/1508.01137), J. Symplectic Geom. 16 (2018). Abstracts only.
  - (b) Answered for proper integrations by Mol 2401.00570 (read theorem).
- **What remains:** (a) degeneracies that are not of normal-crossing type; (b) the non-proper case.
- **Next step for us:** Toric classification for one new E-symplectic class, e.g. elliptic-type degeneracy in dimension 4. Tractability: med.

<a id="p6-8"></a>

### 6.8 — Natural mechanical systems with non-trivial Duistermaat–Chern class
- **Status:** `OPEN`
- **Confidence:** medium; no resolving work found (alphaXiv, web and arXiv API searches on Chern class, three degrees of freedom, monodromy)
- **Problem:** Find a physically natural integrable system whose Duistermaat–Chern class is non-zero.
- **What is known:**
  - The class vanishes when the symplectic form is exact, e.g. on a cotangent bundle: [Palmer, 2025, arXiv:2510.05337](https://arxiv.org/abs/2510.05337), Remark 4.16 (preprint survey, read). So ordinary natural systems on T*Q are excluded.
  - Heisenberg spin chain on S²×S²×S²: non-trivial monodromy but trivial Chern class, since the regular base retracts to a circle: [Lane, 2014, arXiv:1411.7063](https://arxiv.org/abs/1411.7063), SIGMA 11 (2015), Remark 7.3 (read).
  - Artificial examples with non-zero class: Bates (survey [8]); [Sepe, 2009, arXiv:0910.5450](https://arxiv.org/abs/0910.5450) (preprint, introduction read).
  - New three-degree-of-freedom test case: [Efstathiou, Gutierrez-Guillen, Mardešić, Sugny, 2026, arXiv:2604.14835](https://arxiv.org/abs/2604.14835) (two-spin Tavis–Cummings). Its regular values retract to a sphere with four punctures, so H² of the base with local coefficients vanishes and the class is zero **[our remark]**.
- **What remains:** Any natural example.
- **Next step for us:** Search compact or reduced spaces (coupled spins, polygon spaces, magnetic terms) with ≥ 3 degrees of freedom whose regular base has non-zero H², ideally a sphere around an isolated critical value. Tractability: med.
