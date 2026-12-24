# 5.9 — Polynomial integrable systems for quadratic Poisson brackets

> **Draft.** The argument is written and tested numerically, but Lean has not checked it and no expert has read it. It is short and may be known.
> **Wanted:** the Lean proof, or a reference where this already appears.

**Problem.** Does every quadratic Poisson bracket on a vector space admit a complete set of commuting polynomials, as linear brackets do by Sadetov's theorem? (Problem 5.9 of the [2018 list](https://arxiv.org/abs/1804.03737).)

**Result.** No. Let α, β, γ be linearly independent over Q, for example 1, √2, √3. The bracket on K[x,y,z]

{x,y} = αxy, {x,z} = βxz, {y,z} = γyz

has rank 2, so a complete set needs 3 − 1 = 2 algebraically independent commuting polynomials. It has none.

**What it leaves open.** The corrected questions: brackets with rational coefficients, unimodular quadratic brackets, and integrals that are not polynomial (x^γ y^{−β} z^α is a multivalued Casimir).

## Proof

Suppose f and g commute and are algebraically independent. Then all elements of K[f,g] commute. Fix a monomial order.

1. **Two independent exponents.** If all leading exponents of K[f,g] lay on one line through 0, the span of f^i g^j with i + j ≤ N would have only O(N) distinct leading exponents. Its dimension is (N+1)(N+2)/2, a contradiction. So there are h₁, h₂ in K[f,g] with linearly independent leading exponents u, v.
2. **The leading term of the bracket.** The coefficient of x^{u+v} in {h₁,h₂} is a non-zero multiple of α(u₁v₂−u₂v₁) + β(u₁v₃−u₃v₁) + γ(u₂v₃−u₃v₂), so this sum vanishes. The three minors are integers and α, β, γ are independent over Q, so all minors vanish and u is parallel to v, a contradiction. ∎

The same argument works in every dimension n ≥ 3.

## What Lean checks

Nothing yet. A possible plan:

1. In `Statement.lean`: the bracket on `MvPolynomial (Fin 3) ℝ` defined by partial derivatives, and the claim that any f, g with {f,g} = 0 are algebraically dependent over ℝ.
2. The Jacobi identity for this bracket, as a sanity check of the definition.
3. Step 2 with `MonomialOrder.degree`, then the counting in step 1.

## Numerical check

[`numerics/centralisers.py`](numerics/centralisers.py) verifies the Jacobi identity and computes, for eight polynomials f, all polynomials of degree ≤ 4 that commute with f. The dimension is always that of span{1, f, f², …}. Output: [`numerics/centralisers.txt`](numerics/centralisers.txt).

## Related work

See the [survey entry](../../survey/section-5.md#p5-9). Searches in December 2026 found no statement of this, but it is close to known results on centralisers in generic quantum tori.
