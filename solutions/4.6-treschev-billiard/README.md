# 4.6 — Billiard locally conjugate to a rigid rotation (Treschev)

**This solution lives in its own repository: [puhoshville/treschev-billiard](https://github.com/puhoshville/treschev-billiard).** It holds the papers, the Lean project and the numerics. The commit checked here is in [`problem.toml`](problem.toml).

**Problem.** Take a convex billiard table with the symmetry of an ellipse and its 2-periodic orbit along an axis. Can the table be chosen so that the billiard map near this orbit is conjugate to the rotation through some angle α? (Problem 4.6 of the [2018 list](https://arxiv.org/abs/1804.03737).)

**Result.** Yes, for every Diophantine angle. The formal power series of the table converges, and there is a strictly convex C^∞ table, analytic near the bounce points and not an ellipse there, with this property. Convergence and uniqueness of the series also hold in any dimension (Conjecture 1 of [arXiv:1612.00187](https://arxiv.org/abs/1612.00187)).

**What it leaves open.** Irrational angles that are not Diophantine, and the behaviour of these tables away from the periodic orbit.

## What Lean checks

| In words | In Lean |
|---|---|
| Such a table exists (this answers 4.6) | `Treschev.billiard` |
| The series converges and is unique | `Treschev.treschev` |
| The same with the boundary given as a graph | `Treschev.treschev_graph` |
| Convergence and uniqueness in any dimension | `Treschev.N.treschev_conjecture` |

**Not checked by Lean.** For billiards in R^{n+1}, n ≥ 2: the step from the series to actual domains and the derivation of the equation from the reflection law. They have ordinary proofs in the second paper.

## Related work

See the [survey entry](../../survey/section-4.md#p4-6).
