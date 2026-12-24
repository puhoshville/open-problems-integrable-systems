# 7.11 — Metrics for which every polynomial integral is quantisable

> **Reference note, no new result.** Problem 7.11 itself is open. A special case, the criterion for a single quadratic integral, was solved in 2002. This page only says where.

**Problem.** "What are necessary and/or sufficient conditions on a metric g such that every polynomial integral of its geodesic flow is quantisable?" (Problem 7.11 of the [2018 list](https://arxiv.org/abs/1804.03737).) An integral F is quantisable if some differential operator with symbol F commutes with the Laplace-Beltrami operator Δ.

## The special case that is known

**Quadratic integrals: S. Benenti, C. Chanu, G. Rastelli, 2002.** Let K be a Killing 2-tensor and C = K·Ric − Ric·K. Then

  [∇ₐK^{ab}∇_b + E, Δ] = 0 if and only if ∇E = −⅓ div C.

So the integral K^{ab}pₐp_b is quantisable by an operator of this form if and only if div C is a gradient. The sufficient condition div C = 0 goes back to B. Carter, 1977.

- Benenti, Chanu, Rastelli, *Remarks on the connection between the additive separation of the Hamilton-Jacobi equation and the multiplicative separation of the Schrödinger equation. II. First integrals and symmetry operators*, [J. Math. Phys. 43 (2002), 5223–5253](https://doi.org/10.1063/1.1506181), Theorem 2.2.
- Carter, *Killing tensor quantum numbers and conserved currents in curved space*, [Phys. Rev. D 16 (1977), 3395–3414](https://doi.org/10.1103/PhysRevD.16.3395).

**How this was checked.** We did not open these two papers. The theorem was read as quoted in [Michel, Radoux, Šilhan, arXiv:1308.1046](https://arxiv.org/abs/1308.1046), section "Second order symmetries", and in [Chanu, Degiovanni, Rastelli, arXiv:1608.07243](https://arxiv.org/abs/1608.07243), which gives the number 2.2.

**Closed manifolds.** On a closed Riemannian manifold the condition becomes div C = 0. Indeed C is skew-symmetric, so div C has zero divergence, E is harmonic, and hence E is constant. This is an immediate consequence of the theorem and not a separate result. The tensor B of [Duval, Valent, 2004](https://arxiv.org/abs/math-ph/0412059) is proportional to C.

## What the known case does not answer

- It is a condition on the integral K. The problem asks for a condition on the metric g.
- It says nothing about integrals of degree 3 and higher.

## What Lean checks

Nothing. There is no formal proof here.

## Unused drafts

[`paper/proof.md`](paper/proof.md), [`numerics/`](numerics/) and [`lean/Solution/Statement.lean`](lean/Solution/Statement.lean) come from an abandoned plan to treat Liouville metrics on the torus. That plan is not covered by the 2002 theorem. The draft proof was not reviewed or checked in Lean, and nothing is claimed on its basis.
