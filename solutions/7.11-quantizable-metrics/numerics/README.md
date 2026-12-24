# Numerics

Evidence, not proof. Python 3 with sympy and numpy; every run takes less than a minute.

| Script | What it checks | Outcome |
|---|---|---|
| `carter_constant.py` | [Δ, ∇K∇] = ⅔ div(K Ric − Ric K)·∇ for a Killing tensor of a Di Pirro metric, exact arithmetic at one point. Control: a tensor that is not Killing | ratios ⅔, ⅔, ⅔; the control fails as it should |
| `liouville_obstruction.py` | Formula (1) of `paper/proof.md` with an extra potential V, n = 2, 3, 4, 6, exact arithmetic at one point; ∂₁∂₂W | formula holds; ∂₁∂₂W = 0 for n = 2 and ≠ 0 for n = 3, 4, 6 |
| `fourier_search.py CASE` | Without the formulas of the paper: dimensions of the spaces of integrals of degree 1, 2, 3 on T³, and least squares for a commuting operator with symbol F₁ | see below |

`fourier_search.py` (outputs `fourier_search_0.txt`, `_1.txt`, `_2.txt`):

| f | dimensions, degree 1, 2, 3 | residual, band 1, 2, 3 |
|---|---|---|
| 3 + cos x₁ (control, must be quantisable) | 2, 4, 6 | 7e-2, 4e-15, 6e-15 |
| 3 + cos x₁ + cos x₃ | 1, 3, 3 | 5e-2, 1.5e-2, 1.7e-2 |
| 3 + cos x₁ + 0.5 cos x₂ + 0.7 cos x₃ | 0, 3, 0 | 5e-2, 1.2e-2, 1.6e-2 |

The sample points differ between bands, so the residuals need not decrease monotonically. The search sees only coefficients of the form (trigonometric polynomial of the given band)/f². In a first version the denominator was missing, and the control case failed for this reason.
