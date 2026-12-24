# Open problems in finite-dimensional integrable systems: status in December 2026

Source list: Bolsinov, Matveev, Miranda, Tabachnikov, *Open Problems, Questions, and Challenges in Finite-Dimensional Integrable Systems*, [arXiv:1804.03737v2](https://arxiv.org/abs/1804.03737), Phil. Trans. R. Soc. A 376 (2018) ([PDF](https://arxiv.org/pdf/1804.03737v2)). Problem numbers follow that paper. Literature checked up to 24 December 2026.

> **Solved here: [Problem 4.6](#p4-6), Treschev's billiard.** The power series of the billiard table that is formally conjugate to a rotation converges for Diophantine angles, so such tables exist. The proof is formally verified in Lean 4: [puhoshville/treschev-billiard](https://github.com/puhoshville/treschev-billiard). The accompanying papers have not been peer reviewed yet.

## Overview

The list has 69 numbered problems. We also track 4 unnumbered ones, marked ′.

| Status | Count | Meaning |
|---|---|---|
| 🟢 Solved | 4 | Answered by a refereed theorem whose hypotheses we compared with the wording (4.4 also needs a short reduction of ours), or by a proof checked in Lean (4.6, our own, papers not yet refereed) |
| ⚫ Refuted | 2 | The answer to the question as worded is no (3.9: refereed theorem; 5.9: our own unreviewed proof) |
| 🟠 Claimed | 3 | A full answer exists, but only in an unrefereed text (2.2, 4.1) or unrefereed and under an extra hypothesis (7.5) |
| 🟡 Partial | 33 | Real cases proved, a precise gap remains |
| 🔴 Open | 21 | We found no resolving work |
| 🔵 Programmatic | 6 | Open-ended task that cannot be closed by one theorem |

Counts cover the numbered problems only.

**Read this before relying on a status**

- **We did not check published proofs.** The exception is 4.6, where Lean checks the proof. We read theorem statements and compared them with the problems. Entries say "read theorem" or "abstract only".
- **"Open" means we found nothing**, not that nothing exists. Papers without an arXiv version are poorly covered; 3.8 and 7.9 are the least certain.
- **Items marked "our remark", "own remark" or "our inference" are ours** and have not been reviewed by anyone. The most important ones are 5.9, 4.4, 5.17, 7.2 and 7.11.
- **4.1 (Birkhoff conjecture) is not settled.** A manuscript of 24 September 2026 in [OpenAI's repository](https://github.com/openai/math) claims it for smooth positively curved tables. OpenAI's own readme says unformalised results there "could have issues"; we found no Lean proof of this one and no expert verdict. A keyword scan of the repository's result families showed no other entry that addresses a problem on this list.
- **3.9:** the negative answer is published. The *complete* classification claimed in arXiv:2612.11397 is a December 2026 preprint written with AI help; do not cite it as settled.

**A newer list exists, and we have read it in full.** [Bolsinov, Konyaev, Matveev, 28 November 2026, arXiv:2611.39065](https://arxiv.org/abs/2611.39065), has 77 problems. It repeats 5.13, 5.14, 5.16 and 5.17 as open, and it does not claim a solution of any problem of the 2018 list beyond what is recorded here. The [appendix](#bkm-2026) maps its problems to ours.

## Where to start

This is our recommendation, ordered by expected result per effort.

| Priority | Problem | Task | Why |
|---|---|---|---|
| 1 | 5.9 | Write up the counterexample and state the corrected question | The proof is half a page. First ask an expert whether it is folklore |
| 2 | 7.2 | Turn the Weyl law + Sard argument into a proof | Looks like a complete answer for proper momentum maps |
| 3 | 7.11 | Prove the divergence criterion for quadratic integrals on closed manifolds, then find a T³ counterexample | Short computation, no competing work found |
| 4 | 4.4 | Write the reduction to Glutsyuk's theorem | 2–3 pages, closes a named problem |
| 5 | 5.17 | Write up the case of distinct eigenvalues, then study eigenvalue collisions | The first part is two short arguments and answers the "can they be non-degenerate?" question asked again in 2026 |
| 6 | 4.13 | Measure degree growth of T_{(1,2),(1,2)} and larger cases modulo primes | Cheap experiment that could refute the conjecture |
| 7 | 5.8 | Check codim Sing ≥ 2 for the gl(3)* family | Finite computer algebra, settles a stated conjecture |
| 8 | 5.13, 5.16 | Order 4 in y; dimension n = 4 | Known methods extend, and the authors still ask for it |
| 9 | 5.3 | Prove "smooth ⇔ all Jordan blocks are 2×2" | Clear conjecture with a tangent-space approach |
| 10 | 2.4 | Resonance s = 2, analytic case | Clean first case with a predicted answer |
| 11 | 4.7 | Higher-order perturbation series by computer | Good numerical targets, theory harder |

Not recommended as first targets: 3.9 (at least seven papers in 2026), 4.1 (auditing a 146-page proof), and 3.2, 5.5, 4.3 (no visible way in).

## Summary table

"Next step" rates how tractable our suggested first step is, not the whole problem.

| #              | Problem                                                                                     | Status          | Where it stands                                                            | Key source                                               | Next step                |
| -------------- | ------------------------------------------------------------------------------------------- | --------------- | -------------------------------------------------------------------------- | -------------------------------------------------------- | ------------------------ |
| [2.1](#p2-1)   | When does the singular affine base determine the fibration?                                 | 🔵 Programmatic | False in general, true in a growing list of cases                          | [2510.05337](https://arxiv.org/abs/2510.05337)           | low–med                  |
| [2.2](#p2-2)   | Almost toric fibrations: does the affine base suffice?                                      | 🟠 Claimed      | **No** in general (multi-pinched fibres); yes for once-pinched semitoric   | [2401.10881](https://arxiv.org/abs/2401.10881)           | high                     |
| [2.3](#p2-3)   | Local symplectic invariants of degenerate singularities                                     | 🟡 Partial      | A_k in 1 d.o.f. and unfolded A_n done; D_k, E_k open                       | [2305.01814](https://arxiv.org/abs/2305.01814)           | high (D₄)                |
| [2.4](#p2-4)   | Symplectic invariants of Kalashnikov's stable rank-1 singularities                          | 🟡 Partial      | Parabolic case done; resonant cases s ≥ 2 open                             | [2008.01067](https://arxiv.org/abs/2008.01067)           | high (s = 2)             |
| [2.5](#p2-5)   | Recovering the singularity type from action asymptotics                                     | 🟡 Partial      | 1 d.o.f. nondegenerate case only                                           | [2305.01814](https://arxiv.org/abs/2305.01814)           | high (1 d.o.f.)          |
| [2.6](#p2-6)   | Singularities of algebraically integrable systems, ≤3 d.o.f.                                | 🟡 Partial      | Nodal spectral curves, Mumford fibres                                      | [1509.08996](https://arxiv.org/abs/1509.08996)           | high (genus 2)           |
| [2.7](#p2-7)   | Semitoric classification with hyperbolic blocks                                             | 🔴 Open         | Partial invariants only                                                    | [2411.17509](https://arxiv.org/abs/2411.17509)           | med                      |
| [2.8](#p2-8)   | Complexity-one invariants versus higher-dimensional semitoric invariants                    | 🟡 Partial      | Dim 4 known; first structural theorem in higher dim                        | [2402.05814](https://arxiv.org/abs/2402.05814)           | med                      |
| [2.9](#p2-9)   | Singular fibres of systems from toric degenerations                                         | 🟡 Partial      | U(n), SO(n), polygon spaces done; no general theorem                       | [1806.01529](https://arxiv.org/abs/1806.01529)           | med                      |
| [2.10](#p2-10) | SYZ: singular fibres over the vertices in complex dimension 3                               | 🟡 Partial      | Topological/Lagrangian local model of the negative vertex                  | [1905.09229](https://arxiv.org/abs/1905.09229)           | low–med                  |
| [3.1](#p3-1)   | Table of polynomial integrals on S² and T²: new systems / nonexistence                      | 🔵 Programmatic | Good progress on S², almost none on T²                                     | [2501.18485](https://arxiv.org/abs/2501.18485)           | high (deg 4–5)           |
| [3.2](#p3-2)   | Cubic integral on T² ⇒ Killing vector field (conjecture)                                    | 🔴 Open         | Still called unproven in July 2026                                         | [2511.10398](https://arxiv.org/abs/2511.10398)           | low; med perturbative    |
| [3.3](#p3-3)   | Natural systems with nonconstant potential on T²: reduction to degree 1 or 2 (conjecture)   | 🔴 Open         | Nothing beyond the flat case                                               | [2210.02961](https://arxiv.org/abs/2210.02961)           | low; med if Liouville    |
| [3.4](#p3-4)   | The same on the flat T² (Bialy's conjecture)                                                | 🟡 Partial      | Degrees 3, 4; degree 5 analytic; trig. polynomial potentials               | [2210.02961](https://arxiv.org/abs/2210.02961)           | med                      |
| [3.5](#p3-5)   | Degree-5 integral on S², nonconstant potential, nothing of lower degree                     | 🟡 Partial      | Done for geodesic flows; nonconstant potential missing                     | [2501.18485](https://arxiv.org/abs/2501.18485)           | med–low                  |
| [3.5′](#p3-5x) | Magnetic terms, H = K + L + U                                                               | 🔵 Programmatic | Magnetic systems: scattered results                                        | [1812.01290](https://arxiv.org/abs/1812.01290)           | med–high                 |
| [3.6](#p3-6)   | New higher-dimensional natural systems with polynomial integrals                            | 🔵 Programmatic | New local families; few closed examples                                    | [2512.17609](https://arxiv.org/abs/2512.17609)           | med                      |
| [3.7](#p3-7)   | Stationary axisymmetric 4D Einstein metrics with higher-order Killing tensors               | 🔴 Open         | Nonexistence results only                                                  | [1602.08968](https://arxiv.org/abs/1602.08968)           | med (negative direction) |
| [3.8](#p3-8)   | Is a Riemannian 1-homogeneous manifold locally homogeneous? (Gilkey)                        | 🔴 Open         | Nothing found after 2009; weakest coverage                                 | [0904.1192](https://arxiv.org/abs/0904.1192)             | med–low                  |
| [3.9](#p3-9)   | Is every Killing tensor on a symmetric space a polynomial in Killing vectors?               | ⚫ Refuted       | **No**: HPⁿ (n ≥ 3), OP². Classification nearly done                       | [2312.16518](https://arxiv.org/abs/2312.16518)           | crowded field            |
| [3.10](#p3-10) | Superintegrable natural system on S², nonconstant potential, integrals of degree ≥3 only    | 🔴 Open         | Even the version without potential not found                               | [2611.39065](https://arxiv.org/abs/2611.39065)           | med–low                  |
| [3.11](#p3-11) | Non-conformally-flat, maximally superintegrable metric on Sⁿ, n > 2                         | 🔴 Open         | Candidates must be Besse/Zoll-type                                         | [2611.12821](https://arxiv.org/abs/2611.12821)           | med (first order)        |
| [4.1](#p4-1)   | Birkhoff conjecture (neighbourhood of the boundary foliated by caustics)                    | 🟠 Claimed      | 146-page OpenAI manuscript, unverified; refereed: centrally symmetric case | [2008.03566](https://arxiv.org/abs/2008.03566)           | audit: med               |
| [4.1′](#p4-1x) | Generalised Birkhoff conjecture: any foliated open subset                                   | 🔴 Open         | Only near noncircular ellipses                                             | [2610.24848](https://arxiv.org/abs/2610.24848)           | med                      |
| [4.2](#p4-2)   | Outer billiards: whole exterior foliated by invariant curves                                | 🟢 Solved       | Yes, C² positively curved tables                                           | [2306.12494](https://arxiv.org/abs/2306.12494)           | local version: med       |
| [4.3](#p4-3)   | Tabachnikov's projective (dual billiard) conjecture                                         | 🟡 Partial      | True with a rational first integral                                        | [2112.07056](https://arxiv.org/abs/2112.07056)           | low                      |
| [4.4](#p4-4)   | Algebraic Birkhoff conjecture for outer billiards in constant curvature                     | 🟢 Solved       | Follows from Glutsyuk's theorem via our reduction                          | [2112.07056](https://arxiv.org/abs/2112.07056)           | high (short note)        |
| [4.5](#p4-5)   | Conjecture 4.3 with (i) a rational, (ii) an algebraic first integral                        | 🟡 Partial      | (i) rational: solved; (ii) algebraic: open                                 | [2112.07056](https://arxiv.org/abs/2112.07056)           | med                      |
| [4.5′](#p4-5x) | Magnetic billiards: algebraic non-integrability for every field strength                    | 🟡 Partial      | All field strengths only for strong fields                                 | [2609.18937](https://arxiv.org/abs/2609.18937)           | med–high                 |
| [4.6](#p4-6)   | Billiard locally conjugate to a rigid rotation (Treschev)                                   | 🟢 Solved       | Yes, for Diophantine angles; proof checked in Lean                         | [treschev-billiard](https://github.com/puhoshville/treschev-billiard) | done; peer review        |
| [4.7](#p4-7)   | Two rational caustics with different rotation numbers                                       | 🔴 Open         | Negative results near the circle only                                      | [2503.07488](https://arxiv.org/abs/2503.07488)           | med–high                 |
| [4.8](#p4-8)   | q₀-rational integrability (Kaloshin)                                                        | 🟡 Partial      | Proved near ellipses; global only if 4.1 holds                             | [2111.12171](https://arxiv.org/abs/2111.12171)           | low (global)             |
| [4.9](#p4-9)   | Invariant circles of periodic points for all rotation numbers in (0,1/2) (Bialy)            | 🟡 Partial      | Centrally symmetric tables; rest only if 4.1 holds                         | [2008.03566](https://arxiv.org/abs/2008.03566)           | med                      |
| [4.10](#p4-10) | Caustics with rotation numbers converging to ω ∈ (0,1/2) (Kaloshin)                         | 🟡 Partial      | Literal wording false (Lazutkin); rational version open                    | [2610.24848](https://arxiv.org/abs/2610.24848)           | med                      |
| [4.11](#p4-11) | Multidimensional billiards with invariant hypersurfaces (Bialy)                             | 🟡 Partial      | Outer billiards: yes, examples exist; inner: open                          | [2501.12165](https://arxiv.org/abs/2501.12165)           | med                      |
| [4.12](#p4-12) | Commuting billiards (Glutsyuk, Tabachnikov)                                                 | 🟢 Solved       | Yes, C² hypersurfaces, all constant curvatures                             | [1807.10567](https://arxiv.org/abs/1807.10567)           | done                     |
| [4.13](#p4-13) | Integrability of the pentagram maps T_{I,I} (Khesin, Soloviev)                              | 🔴 Open         | Not covered by the long-diagonal theorems                                  | [2203.07578](https://arxiv.org/abs/2203.07578)           | high (experiment)        |
| [4.14](#p4-14) | Noncommutative leapfrog and pentagram maps (Retakh)                                         | 🟡 Partial      | Lax forms and involution; completeness missing                             | [2405.06122](https://arxiv.org/abs/2405.06122)           | med–high                 |
| [5.2](#p5-2)   | Aut(V,J)-orbits on V and on k-dimensional subspaces                                         | 🟡 Partial      | Jordan pencils only                                                        | [2409.09855](https://arxiv.org/abs/2409.09855)           | high (vectors)           |
| [5.3](#p5-3)   | Smoothness and orbits of the bi-Lagrangian Grassmannian LG(V,J)                             | 🟡 Partial      | Orbits largely described; smoothness criterion open                        | [2409.09855](https://arxiv.org/abs/2409.09855)           | med–high                 |
| [5.4](#p5-4)   | Bi-integrable systems of every algebraic type                                               | 🟡 Partial      | Nearly complete                                                            | [2410.21642](https://arxiv.org/abs/2410.21642)           | high                     |
| [5.5](#p5-5)   | Generalised Argument Shift conjecture                                                       | 🔴 Open         | Still a conjecture                                                         | [2307.10418](https://arxiv.org/abs/2307.10418)           | low                      |
| [5.6](#p5-6)   | Jordan–Kronecker invariants of classes of Lie algebras                                      | 🔵 Programmatic | Several classes done; parabolics, centralisers untouched                   | [2409.09535](https://arxiv.org/abs/2409.09535)           | high (computation)       |
| [5.7](#p5-7)   | Which algebraic types are realised by Lie algebras                                          | 🟡 Partial      | Nearly complete; one family of mixed types left                            | [2307.08642](https://arxiv.org/abs/2307.08642)           | med                      |
| [5.8](#p5-8)   | "Quadratic + linear" Poisson pencils                                                        | 🔵 Programmatic | Example families, no theory                                                | [1909.03561](https://arxiv.org/abs/1909.03561)           | high (gl(3) case)        |
| [5.9](#p5-9)   | Polynomial integrable systems for quadratic Poisson brackets                                | ⚫ Refuted       | **No** as worded: our own elementary counterexample                        | –                                                        | high (short note)        |
| [5.10](#p5-10) | Closed manifolds with a gl-regular Nijenhuis operator                                       | 🟡 Partial      | Analytic surfaces done                                                     | [2007.09506](https://arxiv.org/abs/2007.09506)           | med                      |
| [5.11](#p5-11) | Compactly supported Nijenhuis operators of a given Segre type                               | 🔴 Open         | Jordan blocks of size ≥ 3 open                                             | [1903.04603](https://arxiv.org/abs/1903.04603)           | med                      |
| [5.12](#p5-12) | Real analytic Nijenhuis operators on closed surfaces, real generically distinct eigenvalues | 🟡 Partial      | Torus, Klein bottle, sphere; higher genus only announced                   | [2007.09506](https://arxiv.org/abs/2007.09506)           | med                      |
| [5.13](#p5-13) | Functions f(x,y) with (f_x(x−f_x)−f)/f_y smooth                                             | 🟡 Partial      | Order ≤ 3 in y and several families                                        | [2503.11852](https://arxiv.org/abs/2503.11852)           | high (order 4)           |
| [5.14](#p5-14) | n-dimensional version: admissible singular maps Φ = (σ_1,…,σ_n)                             | 🟡 Partial      | Morse case; gl-regular n = 3 partly                                        | [2607.04913](https://arxiv.org/abs/2607.04913)           | med–high                 |
| [5.16](#p5-16) | Homogeneous σ_1,…,σ_n (deg σ_k = k) giving a linear L                                       | 🟡 Partial      | n ≤ 3 classified                                                           | [2404.11282](https://arxiv.org/abs/2404.11282)           | med–high (n = 4)         |
| [5.17](#p5-17) | Singularities of Φ for bi-Hamiltonian systems with recursion operator R                     | 🔴 Open         | Distinct eigenvalues: short answer of ours; collisions open                | [2611.39065](https://arxiv.org/abs/2611.39065)           | high (short note)        |
| [6.3](#p6-3)   | Action-angle coordinates at singular points of a Poisson structure                          | 🟡 Partial      | b-, b^m-Poisson, folded cases                                              | [2301.00266](https://arxiv.org/abs/2301.00266)           | med                      |
| [6.4](#p6-4)   | The same for splittable systems                                                             | 🔴 Open         | Only a normal form near a point, not near a torus                          | [1301.1329](https://arxiv.org/abs/1301.1329)             | med–high                 |
| [6.5](#p6-5)   | Obstructions to global action-angle coordinates, regular Poisson case                       | 🟡 Partial      | Largely answered under properness                                          | [2401.00570](https://arxiv.org/abs/2401.00570)           | med                      |
| [6.6](#p6-6)   | Which foliations with affine leaves are moment map images                                   | 🟡 Partial      | Answered under properness                                                  | [2401.00570](https://arxiv.org/abs/2401.00570)           | med                      |
| [6.6′](#p6-6x) | Closed bases of locally trivial Lagrangian torus fibrations                                 | 🟡 Partial      | Dim 2 done; dim 3 assuming completeness                                    | [1812.09772](https://arxiv.org/abs/1812.09772)           | low–med                  |
| [6.7](#p6-7)   | Delzant theorem for generically symplectic Poisson manifolds; regular Poisson version       | 🟡 Partial      | Log-symplectic normal crossings done                                       | [1407.3300](https://arxiv.org/abs/1407.3300)             | med                      |
| [6.8](#p6-8)   | Natural mechanical systems with non-trivial Duistermaat–Chern class                         | 🔴 Open         | Exact phase spaces excluded; no natural example                            | [2510.05337](https://arxiv.org/abs/2510.05337)           | med                      |
| [7.1](#p7-1)   | Quantise an arbitrary classical integrable system with exact commutation                    | 🔴 Open         | Toric and formal algebraic cases only                                      | [0802.1647](https://arxiv.org/abs/0802.1647)             | med (semitoric)          |
| [7.2](#p7-2)   | Detect independence of the principal symbols from the spectrum                              | 🔴 Open         | No literature; we have a short candidate proof                             | –                                                        | high                     |
| [7.3](#p7-3)   | Bohr–Sommerfeld rules at focus-focus points in Berezin–Toeplitz quantisation                | 🔴 Open         | Precise conjecture exists                                                  | [2104.06704](https://arxiv.org/abs/2104.06704)           | med                      |
| [7.4](#p7-4)   | Quantum Chern class                                                                         | 🔴 Open         | No definition yet                                                          | –                                                        | low–med                  |
| [7.5](#p7-5)   | Semitoric systems are determined by their joint spectrum (conjecture)                       | 🟠 Claimed      | Proved for simple systems (preprint); experts expect failure otherwise     | [2104.06704](https://arxiv.org/abs/2104.06704)           | med                      |
| [7.6](#p7-6)   | Taylor series invariant directly at the focus-focus value                                   | 🟡 Partial      | Constructive, but still a double limit                                     | [2104.06704](https://arxiv.org/abs/2104.06704)           | med–high                 |
| [7.7](#p7-7)   | Is the singular Bohr–Sommerfeld ħ-series a spectral invariant                               | 🔴 Open         | Leading order only                                                         | [1302.2260](https://arxiv.org/abs/1302.2260)             | med                      |
| [7.8](#p7-8)   | What symbol information the joint spectrum contains                                         | 🔵 Programmatic | All simple semitoric invariants recovered                                  | [2104.06704](https://arxiv.org/abs/2104.06704)           | varies                   |
| [7.9](#p7-9)   | Detect a degenerate singularity from the joint spectrum                                     | 🔴 Open         | Classical input only                                                       | [2110.13758](https://arxiv.org/abs/2110.13758)           | med–high                 |
| [7.10](#p7-10) | Fixed points of symplectic circle actions via the quantised circle-valued moment map        | 🔴 Open         | Classical counting moved, spectral question untouched                      | [2007.12592](https://arxiv.org/abs/2007.12592)           | low–med                  |
| [7.11](#p7-11) | Metrics for which every polynomial integral is quantisable                                  | 🟡 Partial      | Quadratic integrals understood locally                                     | [math-ph/0412059](https://arxiv.org/abs/math-ph/0412059) | high (quadratic)         |
| [7.12](#p7-12) | Quantise the Mishchenko–Fomenko algebra for arbitrary g                                     | 🟡 Partial      | Semisimple, type A/C, many centralisers                                    | [1611.00852](https://arxiv.org/abs/1611.00852)           | high (experiment)        |
| [7.15](#p7-15) | Finite-dimensional geometric quantisation with focus-focus and hyperbolic singularities     | 🟡 Partial      | Finite dimension achieved, invariants not captured                         | [2102.02699](https://arxiv.org/abs/2102.02699)           | med                      |

# Details


## Section 2 — Topology and symplectic invariants of singular Lagrangian fibrations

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

## Section 3 — Natural Hamiltonian systems on closed manifolds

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

## Section 4 — Billiards, Birkhoff conjecture, pentagram and noncommutative maps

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

## Section 5 — Bi-Hamiltonian systems, Jordan–Kronecker invariants, Nijenhuis operators (Problems 5.2–5.17)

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
- **Confidence:** medium-high. The key preprint cites this problem and says the smoothness part is open.
- **Problem:** Give necessary and sufficient conditions for LG(V,J) to be a smooth algebraic variety; describe its Aut(V,J)-orbits.
- **What is known:** [Kozlov, 2024, arXiv:2409.09855](https://arxiv.org/abs/2409.09855) (preprint, read theorem):
  - reduction to Jordan pencils with one eigenvalue (Thm 3.3);
  - one block J_{λ,2n}: [n/2]+1 orbits, classified by height (Thm 3.5; the introduction prints a different count);
  - unique open orbit (Thm 6.2); dim = Σ j·n_j for half-sizes n_1 ≥ n_2 ≥ … (Thm 6.4); path connected (Thm 10.2);
  - l equal blocks: C([n/2]+l, l) orbits (Thm 9.2); two distinct blocks fully classified (Section 11);
  - for J_{0,2}⊕J_{0,6}⊕…⊕J_{0,4n−2} with n > 5 there are **infinitely many** orbits (Lemma 8.2).
- **What remains:** The smoothness criterion (his Problem 14.8, citing 5.3). Remark 14.4 expects LG to be non-smooth unless all Jordan blocks are 2×2, when it is a product of Lagrangian Grassmannians. For one real 4×4 block it is a pinched torus, so singular. Also: for which pencils is the number of orbits finite?
- **Next step for us:** Prove "smooth ⇔ all Jordan blocks are 2×2" by computing the Zariski tangent space at a point of a minimal orbit and comparing with Σ j·n_j. Decide first whether "smooth" refers to the reduced variety or the scheme. Tractability: med/high.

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

## Section 6 — Poisson geometry and action-angle variables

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

## Section 7 — Integrability and quantisation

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

<a id="bkm-2026"></a>

# Appendix: the November 2026 list and how it relates to this one

Bolsinov, Konyaev, Matveev, *Research problems on relations of Integrable Systems, Liouville Foliations, and Nijenhuis Geometry*, [arXiv:2611.39065](https://arxiv.org/abs/2611.39065), v1 of 28 November 2026, 77 problems, read in full on 24 December 2026. It is a preprint. BKM systems are a family of integrable PDEs (KdV, Camassa–Holm, Kaup–Boussinesq and others) built from a Nijenhuis operator; Benenti systems are their finite-dimensional reductions. The last column is our reading. We did not search the literature separately for the problems marked "new".

| Their problems | Topic | Ours | Remark |
|---|---|---|---|
| 1–4 | Liouville foliation and singular fibres of Benenti systems; fibres carrying solitons | near 2.3–2.7 | New. Problem 3 has six explicit conjectures for the two-soliton fibre |
| 5–30 | The same for N = 2: KdV, Harry Dym, Camassa–Holm, Kaup–Boussinesq, two-component Camassa–Holm | near 2.3–2.7 | New, mostly direct computation. Good entry-level tasks |
| 31, 37–40 | Exact and finite-gap solutions, finite-band spectra | – | New, outside our list |
| 32–35 | Integrable natural systems on the round sphere generalising Neumann's | [3.6](#p3-6) | New examples on a closed manifold; 32 is computer algebra for small N |
| 36 | All polynomial integrals of the peakon metric | near 3.6 | Their computations suggest no extra ones for N = 3 (degrees 2, 3) and N = 4 (degree 2) |
| 41–43 | Density of finite-gap solutions, limits N → ∞ | – | 41 solved for deg m = 0 and partly for deg m = 1: [Quaschner–Steneker, arXiv:2604.16233](https://arxiv.org/abs/2604.16233), Nonlinearity 39 (2026) |
| 44 | Quantisation of BKM systems as a limit | near [7.11](#p7-11) | New |
| 45–46 | Haantjes operators on symplectic manifolds: is there a Nijenhuis generator? | – | Semisimple case done by Tempesta–Tondo; background in [arXiv:2606.04985](https://arxiv.org/abs/2606.04985) |
| 47 | Algebraic relations between integrals when a potential or magnetic term is present | near [3.10](#p3-10) | Known for geodesic flows (2501.18485) |
| 48 | Maximally superintegrable magnetic geodesic flows in dimension 3 | [3.5′](#p3-5x) | Open |
| 49 | Superintegrable Tannery metrics on S², degree ≥ 4 | [3.1](#p3-1) | Odd degrees have examples; degree 4 is the first empty case |
| 50, 52 | Abundant quadratic superintegrable systems | near [3.11](#p3-11) | New |
| 51, 53–56, 58, 61 | Frobenius structures, Hamiltonian operators, hydrodynamic-type systems | – | Mostly outside our list. Background to 61: [Arsie–Lorenzoni, arXiv:2607.29373](https://arxiv.org/abs/2607.29373) |
| 57 | Benenti pairs (g, L) near singular points of L | near [5.13](#p5-13), [5.14](#p5-14) | The singularities are classified in dimension 2, real analytic, by [arXiv:2611.02939](https://arxiv.org/abs/2611.02939), which the list does not cite; dimensions 3 and 4 open |
| 59–60 | Killing tensors on symmetric spaces and Lie groups | [3.9](#p3-9) | 59 is moving fast (several December 2026 papers); 60 is less crowded |
| 62–66 | gl-regular Nijenhuis operators in dimension 3 | [5.14](#p5-14) | Partly done in [arXiv:2607.04913](https://arxiv.org/abs/2607.04913) |
| 67, 70, 71 | Classification and non-degeneracy of left-symmetric algebras | [5.16](#p5-16) | Dimension 3 claimed; 70 true for n = 3 |
| 68, 73 | Admissible singular maps Φ | [5.14](#p5-14) | Same problem |
| 69 | Homogeneous σ_1,…,σ_n | [5.16](#p5-16) | Same problem; n = 3 done |
| 72 | Functions f(x,y) with a smooth quotient | [5.13](#p5-13) | Same problem after f → −f |
| 74 | Singular set of L versus critical set of Φ | [5.14](#p5-14) | New |
| 75 | Singularities of Φ for bi-Hamiltonian systems | [5.17](#p5-17) | Same problem; the "can they be non-degenerate?" part answered by our remark |
| 76–77 | Turiel's construction and lifts of nilpotent operators | [5.17](#p5-17) | New |

---

This survey was compiled with substantial use of an AI system (Claude, Anthropic). Corrections are welcome as issues.
