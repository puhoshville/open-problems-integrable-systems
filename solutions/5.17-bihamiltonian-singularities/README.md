# 5.17 — Singularities of Φ for bi-Hamiltonian systems with recursion operator R

> **Draft.** The argument is written and tested on examples, but Lean has not checked it and no expert has read it. It is elementary and may be known.
> **Wanted:** the Lean proof, a reference, or progress on colliding eigenvalues.

**Problem.** Let ω₀, ω₁ be compatible symplectic forms on M²ⁿ, R = ω₀⁻¹ω₁, and Φ = (σ₁,…,σₙ) the map given by the characteristic polynomial of R, which is a square. Describe the singularities of Φ. When are they non-degenerate in the sense of Eliasson? (Problem 5.17 of the [2018 list](https://arxiv.org/abs/1804.03737), asked again as Problem 75 of [arXiv:2611.39065](https://arxiv.org/abs/2611.39065).)

**Result.**

1. *Distinct eigenvalues.* If R(p) has n distinct eigenvalues λᵢ, each of multiplicity 2, then p is non-degenerate iff every λᵢ is regular at p or has a non-degenerate critical point there. Elliptic, hyperbolic and focus-focus blocks all occur.
2. *Cotangent (Turiel) lifts.* If the pair is the lift of a Nijenhuis operator from the base to T*M, critical points of Φ are never non-degenerate.

**What it leaves open.** Points where eigenvalues of R collide. This is the main part of the problem.

## Proof

**1.** The splitting theorem for Nijenhuis operators makes R block diagonal in product coordinates. The blocks are orthogonal for ω₀, and dω₀ = 0 forces each block of ω₀ to depend on its own coordinates only. So (M, ω₀, ω₁) is locally a product. A real eigenvalue gives a surface with R = λ·Id, where any smooth λ is allowed. A complex pair gives a complex surface with ω₀ = Re Ω and R = multiplication by a holomorphic λ. Since the λᵢ(p) are distinct, the σ's are local coordinates in the space of the λᵢ, so the fibration of Φ is that of (λ₁,…,λₙ), one independent function per factor.

**2.** For a lift the σᵢ depend on q only. Every linearised operator on the reduced space maps q-directions to p-directions and kills the latter, so it is nilpotent. A Cartan subalgebra of sp does not consist of nilpotent operators. ∎

## What Lean checks

Nothing yet. A good first target is the linear algebra of part 2: commuting operators of this form do not span a Cartan subalgebra. Part 1 rests on the splitting theorem ([arXiv:1903.04603](https://arxiv.org/abs/1903.04603), Theorem 3.1), which we have not found in Mathlib.

## Numerical check

[`numerics/examples.py`](numerics/examples.py) takes one explicit example each of type elliptic-elliptic, elliptic-hyperbolic and focus-focus in dimension 4. It verifies that both forms are closed, R is Nijenhuis, σ₁ and σ₂ commute, dΦ(0) = 0, the Hessians are independent, and the linearised spectrum has the expected type. Output: [`numerics/examples.txt`](numerics/examples.txt).

## Related work

See the [survey entry](../../survey/section-5.md#p5-17).
