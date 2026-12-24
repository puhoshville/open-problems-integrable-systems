# Quantisable integrals of Liouville metrics on the torus

**Status: unused draft of 2026-12-25. Not checked in Lean, not reviewed, and nothing is claimed on its basis (see the README of this solution).**

## Result

Let n ≥ 3, let u₁, …, uₙ be smooth 2π-periodic functions of one variable with f(x) = u₁(x₁) + … + uₙ(xₙ) > 0, and let

  g = f · (dx₁² + … + dxₙ²) on Tⁿ = (ℝ/2πℤ)ⁿ,  H = |p|²/(2f),  Δ = Laplace-Beltrami operator of g.

An integral F of the geodesic flow, homogeneous polynomial of degree d in p, is *quantisable* if some differential operator of order d with smooth coefficients has symbol F (pⱼ ↔ ∂ⱼ) and commutes with Δ.

**Theorem.** The following are equivalent:

- (a) every polynomial integral of the geodesic flow of g is quantisable;
- (b) every quadratic integral is quantisable;
- (c) at most one of the functions uᵢ is not constant.

For example, g = (3 + cos x₁ + cos x₃)(dx₁² + dx₂² + dx₃²) on T³ has a quadratic integral that is not quantisable.

(a) ⇒ (b) is trivial. The idea of (b) ⇒ (c): the classical integrals Fᵢ = pᵢ² − 2uᵢH always exist, but conjugating Δ to a multiple of the flat Laplacian produces a potential W, and W does not separate unless (c) holds. In dimension 2 the potential is zero, so this obstruction disappears.

## (b) ⇒ (c)

Put m = (n−2)/4 > 0. A direct computation from Δφ = f^{−n/2} Σ ∂ᵢ(f^{n/2−1} ∂ᵢφ) gives

  f^{m} Δ f^{−m} = f^{−1}(Δ₀ − W),  Δ₀ = Σ ∂ᵢ²,  W = f^{−m} Δ₀(f^{m}).

**Step 1: a good candidate.** Let D₁ = f^{−m} ∂₁² f^{m} − u₁Δ (products of operators). Its symbol is F₁ = p₁² − 2u₁H. Then

  f [Δ, D₁] = f^{−m} (2W₁∂₁ + W₁₁) f^{m},  W₁ = ∂₁W, W₁₁ = ∂₁²W.  (1)

Proof. Conjugate by f^{m}, and write L = f^{−1}(Δ₀ − W), so that fL = Δ₀ − W, and D = ∂₁² − u₁L. Since ∂₁²f = u₁'' and ∂₁f = u₁',

  f∂₁²L = ∂₁²(fL) − 2u₁'∂₁L − u₁''L,  Δ₀(u₁L) = u₁Δ₀L + 2u₁'∂₁L + u₁''L.

Substituting, all terms with L cancel: f(LD − DL) = (Δ₀−W)∂₁² − (Δ₀−W)u₁L − f∂₁²L + f u₁L² = [∂₁², W]. ∎

In particular {F₁, H} = 0, because the commutator has order at most 1.

**Step 2: the freedom in the choice of the operator.** Let D be any operator of order 2 with symbol F₁ and [Δ, D] = 0. Then D = D₁ + B + q, where B is a vector field and q is a function.

By (1) and [Δ, D] = 0, the part of order 2 of [Δ, B] is zero, so B is a Killing field, and then [Δ, B] = 0. What is left is [Δ, D₁ + q] = 0. Its first-order part reads

  2W₁ dx₁ + 2dq = 0, hence ∂ⱼq = 0 for j ≥ 2.  (2)

**Step 3: closedness.** D commutes with Δ and Δ1 = 0, so Δ(D1) = 0, and D1 is constant on the closed manifold Tⁿ. As D1 = h + q with h = f^{−m} ∂₁²(f^{m}), equation (2) gives ∂ⱼh = 0 for j ≥ 2.

**Step 4: the end.** We have h = m u₁''/f + m(m−1)u₁'²/f², so

  0 = ∂₂h = −m u₂' f^{−3} ( u₁'' f + 2(m−1) u₁'² ).

Suppose that u₂ is not constant and choose an interval J where u₂' ≠ 0. For fixed x₁, x₃, …, xₙ the bracket is zero for all x₂ ∈ J. It is an affine function of f, and f takes more than one value on J. Hence u₁''(x₁) = 0. This holds for every x₁, so u₁ is affine and periodic, that is constant. The same argument applies to every pair i ≠ j. ∎

## (c) ⇒ (a)

After renumbering, f = v(x₁) depends only on x₁. Write p' = (p₂, …, pₙ), q² = |p'|².

**Proposition.** Every polynomial integral of degree d is a polynomial with constant coefficients in p₂, …, pₙ, H if v is not constant, and in p₁, …, pₙ if v is constant.

This proves (a): p₂, …, pₙ ↦ ∂₂, …, ∂ₙ and 2H ↦ Δ (or p₁ ↦ ∂₁ as well, when v is constant) are commuting operators, so the same polynomial of them commutes with Δ and has symbol F.

Proof. {F, H} = 0 is equivalent to

  Σ pᵢ ∂F/∂xᵢ + (v'/2v) |p|² ∂F/∂p₁ = 0.  (3)

Take the Fourier coefficient G(x₁, p) of F at e^{i k·x'}, k ∈ ℤ^{n−1}, and put κ = k·p'. Write G = Σ_{j ≤ J} gⱼ(x₁, p') p₁ʲ. Comparing the coefficients of p₁^{j+1} and of p₁⁰ in (3), and using v^{−j/2}(v^{j/2}g)' = g' + j(v'/2v)g:

  v^{−j/2} (v^{j/2} gⱼ)' = −iκ g_{j+1} − (j+2)(v'/2v) q² g_{j+2},  j ≥ 0,  (4)
  iκ g₀ + (v'/2v) q² g₁ = 0.  (5)

*Case k ≠ 0: G = 0.* If g_i = 0 for all i > j, then by (4) gⱼ = c v^{−j/2} with c = c(p'). If j ≥ 1, equation (4) for j−1 is (v^{(j−1)/2} g_{j−1})' = −iκ c v^{−1/2}. The left side has integral zero over the period and v^{−1/2} > 0, so κc = 0 and gⱼ = 0. If j = 0, use (5). By descending induction G = 0.

So F does not depend on x₂, …, xₙ, and k = 0, κ = 0 from now on. The even and the odd part of F in p₁ satisfy (3) separately.

*Even part.* The top coefficient is g_J = c_J(p') v^{−J/2} with J even, and c_J is a polynomial in p'. The integral c_J(p')(2H)^{J/2} has the same top coefficient. Subtract it and repeat: the even part is a polynomial S(p', H).

*Odd part.* If v is constant, (4) shows that all gⱼ are independent of x₁, and nothing more is needed (the same holds for the even part). If v is not constant, let G be the odd part. G² is an even integral, so G² = S(p', H) for a polynomial S. At p₁ = 0 this gives S(p', q²/(2v(x₁))) = 0 for all x₁ and p'. For q ≠ 0 the second argument takes infinitely many values, so S = 0 and G = 0. ∎

## Remarks

1. **Self-adjoint operators.** Requiring D to be self-adjoint does not change the theorem. In (c) ⇒ (a) every monomial ∂^αΔᵏ that occurs has |α| ≡ d mod 2, so i^{−d}D is symmetric. In (b) ⇒ (c) all operators are excluded, symmetric or not.
2. **Complex coefficients** do not help either: g and F are real, so the real part of D also commutes with Δ and has the same symbol.
3. **Dimension 2.** There m = 0, W = 0, and D₁ commutes with Δ for all u₁, u₂. The hypothesis n ≥ 3 is needed for (b) ⇒ (c).
4. **Curvature.** For i ≠ j the Ricci tensor of g is Rᵢⱼ = ¾(n−2) uᵢ'uⱼ'/f². So (c) says that the Ricci tensor is diagonal in the coordinates x (Robertson's condition).

## The general criterion for quadratic integrals

This part is known up to its last line. It is not needed above.

For a Killing tensor K put C = K·Ric − Ric·K, a skew-symmetric tensor (in the notation of Duval and Valent, C is proportional to B). Then

  [Δ, ∇ₐK^{ab}∇_b] = ⅔ (∇ₐC^{ab}) ∇_b,

and [Δ, ∇K∇ + E] = 0 if and only if ∇E = −⅓ div C (Carter 1977; Benenti, Chanu, Rastelli 2002, quoted as a theorem in arXiv:1308.1046 and as Proposition 1 in arXiv:1608.07243).

**Proposition.** On a closed Riemannian manifold K is quantisable if and only if div C = 0.

Proof. Let D = ∇K∇ + B + E commute with Δ. The part of order 2 of the commutator says that the vector field B is Killing, so B commutes with Δ. Then ∇E = −⅓ div C. The divergence of div C is zero because C is skew, so E is harmonic, hence constant. ∎

On a manifold that is not closed the condition is only that div C is a gradient. The condition div C = 0 is weaker than C = 0: this is the difference between the pre-Robertson and the Robertson condition.
