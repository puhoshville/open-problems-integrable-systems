import Mathlib

/-! # The statement

**Unused draft.** This statement is not proved in Lean and nothing is claimed on its basis, see the README of this solution.

Problem 7.11 asks for conditions on a metric `g` such that every polynomial integral of its geodesic flow is the
symbol of a differential operator commuting with the Laplace-Beltrami operator. The definitions below express this for an
arbitrary metric on the torus `T^n = (ℝ / 2πℤ)^n`; functions on the torus are `2π`-periodic functions on `ℝ^n`.
The statement answers the question for the Liouville metrics `(u₁(x₁) + ... + uₙ(xₙ)) (dx₁² + ... + dxₙ²)`, `n ≥ 3`. -/

open scoped ContDiff

namespace Solution

variable {n : ℕ}

/-- Points of `ℝ^n`, and also covectors `p`. -/
abbrev Pt (n : ℕ) := Fin n → ℝ

/-- Smooth functions on the torus `T^n`. -/
def TorusFun (φ : Pt n → ℝ) : Prop :=
  ContDiff ℝ ∞ φ ∧ ∀ x i, φ (x + Pi.single i (2 * Real.pi)) = φ x

/-- The partial derivative `∂φ/∂xᵢ`. -/
noncomputable def pd (i : Fin n) (φ : Pt n → ℝ) : Pt n → ℝ :=
  fun x => fderiv ℝ φ x (Pi.single i 1)

/-- The iterated partial derivative `∂^α φ` for a multi-index `α`. -/
noncomputable def pdm (α : Fin n →₀ ℕ) (φ : Pt n → ℝ) : Pt n → ℝ :=
  (List.finRange n).foldr (fun i ψ => (pd i)^[α i] ψ) φ

/-- `g` is a smooth Riemannian metric on `T^n`, given by its matrix `g_{ij}(x)`. -/
structure IsMetric (g : Pt n → Matrix (Fin n) (Fin n) ℝ) : Prop where
  smooth : ∀ i j, TorusFun fun x => g x i j
  posDef : ∀ x, (g x).PosDef

/-- The Laplace-Beltrami operator `Δφ = (det g)^{-1/2} ∑ ∂ᵢ ((det g)^{1/2} g^{ij} ∂ⱼ φ)`. -/
noncomputable def laplace (g : Pt n → Matrix (Fin n) (Fin n) ℝ) (φ : Pt n → ℝ) : Pt n → ℝ :=
  fun x => (√(g x).det)⁻¹ * ∑ i, pd i (fun y => √(g y).det * ∑ j, (g y)⁻¹ i j * pd j φ y) x

/-- The Hamiltonian of the geodesic flow, `H(x, p) = ½ ∑ g^{ij}(x) pᵢ pⱼ`. -/
noncomputable def hamiltonian (g : Pt n → Matrix (Fin n) (Fin n) ℝ) (x p : Pt n) : ℝ :=
  (1 / 2) * ∑ i, ∑ j, (g x)⁻¹ i j * p i * p j

/-- The canonical Poisson bracket of two functions of `(x, p)`. -/
noncomputable def poisson (F G : Pt n → Pt n → ℝ) (x p : Pt n) : ℝ :=
  ∑ i, (pd i (F x) p * pd i (fun y => G y p) x - pd i (fun y => F y p) x * pd i (G x) p)

/-- `F` assigns to every `x` a polynomial in `n` variables; its coefficients are smooth functions on `T^n`. -/
def TorusCoeffs (F : Pt n → MvPolynomial (Fin n) ℝ) : Prop :=
  ∀ α, TorusFun fun x => (F x).coeff α

/-- `F` is an integral of the geodesic flow of `g`, homogeneous polynomial of degree `d` in the momenta. -/
def IsIntegral (g : Pt n → Matrix (Fin n) (Fin n) ℝ) (d : ℕ) (F : Pt n → MvPolynomial (Fin n) ℝ) : Prop :=
  TorusCoeffs F ∧ (∀ x, (F x).IsHomogeneous d) ∧
    ∀ x p, poisson (fun y q => MvPolynomial.eval q (F y)) (hamiltonian g) x p = 0

/-- The differential operator `φ ↦ ∑_α a_α(x) ∂^α φ`, where `a_α(x)` are the coefficients of the polynomial `A x`. -/
noncomputable def op (A : Pt n → MvPolynomial (Fin n) ℝ) (φ : Pt n → ℝ) : Pt n → ℝ :=
  fun x => ∑ α ∈ (A x).support, (A x).coeff α * pdm α φ x

/-- `F`, of degree `d`, is quantisable: it is the symbol (the part of order `d`) of a differential operator of order at
most `d` with smooth coefficients on `T^n` that commutes with `Δ`. All terms of lower order are allowed, and the operator
is not required to be symmetric. -/
def Quantizable (g : Pt n → Matrix (Fin n) (Fin n) ℝ) (d : ℕ) (F : Pt n → MvPolynomial (Fin n) ℝ) : Prop :=
  ∃ A : Pt n → MvPolynomial (Fin n) ℝ, TorusCoeffs A ∧ (∀ x, (A x).totalDegree ≤ d) ∧
    (∀ x, MvPolynomial.homogeneousComponent d (A x) = F x) ∧
    ∀ φ, TorusFun φ → laplace g (op A φ) = op A (laplace g φ)

/-- The Liouville metric `(u₁(x₁) + ... + uₙ(xₙ)) (dx₁² + ... + dxₙ²)`. -/
noncomputable def liouville (u : Fin n → ℝ → ℝ) : Pt n → Matrix (Fin n) (Fin n) ℝ :=
  fun x => Matrix.diagonal fun _ => ∑ i, u i (x i)

/-- For a Liouville metric on `T^n`, `n ≥ 3`, the following are equivalent: every polynomial integral of the geodesic flow
is quantisable; every quadratic integral is quantisable; at most one of the functions `uᵢ` is not constant. -/
def statement : Prop :=
  ∀ (n : ℕ), 3 ≤ n → ∀ u : Fin n → ℝ → ℝ,
    (∀ i, ContDiff ℝ ∞ (u i) ∧ Function.Periodic (u i) (2 * Real.pi)) →
    (∀ x : Pt n, 0 < ∑ i, u i (x i)) →
    List.TFAE [
      ∀ d F, IsIntegral (liouville u) d F → Quantizable (liouville u) d F,
      ∀ F, IsIntegral (liouville u) 2 F → Quantizable (liouville u) 2 F,
      ∀ i j, i ≠ j → (∀ s t, u i s = u i t) ∨ (∀ s t, u j s = u j t)]

/-! ## Checks of the definitions -/

/-- Under the hypotheses of the statement, `liouville u` is a metric on the torus. -/
theorem liouville_isMetric (u : Fin n → ℝ → ℝ)
    (hu : ∀ i, ContDiff ℝ ∞ (u i) ∧ Function.Periodic (u i) (2 * Real.pi))
    (hpos : ∀ x : Pt n, 0 < ∑ i, u i (x i)) : IsMetric (liouville u) where
  smooth i j := by
    by_cases h : i = j
    · subst h
      simp only [liouville, Matrix.diagonal_apply_eq]
      refine ⟨ContDiff.sum fun k _ => (hu k).1.comp (by fun_prop), fun x i => ?_⟩
      refine Finset.sum_congr rfl fun k _ => ?_
      by_cases hk : k = i
      · subst hk; simpa using (hu k).2 (x k)
      · simp [hk]
    · simp only [liouville, Matrix.diagonal_apply_ne _ h]
      exact ⟨contDiff_const, fun _ _ => rfl⟩
  posDef x := Matrix.PosDef.diagonal fun _ => hpos x

/-- For the flat metric, `laplace` is the usual Laplacian. -/
theorem laplace_flat (φ : Pt n → ℝ) (x : Pt n) :
    laplace (fun _ => 1) φ x = ∑ i, pd i (pd i φ) x := by
  simp [laplace, Matrix.one_apply]

/-- For the flat metric, `hamiltonian` is `½ |p|²`. -/
theorem hamiltonian_flat (x p : Pt n) : hamiltonian (fun _ => 1) x p = (1 / 2) * ∑ i, p i ^ 2 := by
  simp [hamiltonian, Matrix.one_apply, pow_two]

end Solution
