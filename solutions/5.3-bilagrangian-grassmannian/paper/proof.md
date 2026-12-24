# Smooth points of the bi-Lagrangian Grassmannian: paper proof

Status: **unused draft**, work on it has stopped. Not checked by Lean, not reviewed; nothing is claimed on its basis. Section 5 rests on theorems of Kozlov.

## 1. Setting

`k` is an infinite field of any characteristic. `(A, B)` are alternating forms on `V`, `dim V = 2N`, and some form
`ω = sA + tB` is nondegenerate. Choose `D` in the pencil so that `ω, D` span it, and define `P` by `D(x,y) = ω(Px,y)`. Then
`ω(Px,y) = ω(x,Py)`, and `L` is bi-Lagrangian if and only if `L^⊥ = L` and `PL ⊂ L`. Write `X` for the set of such `L`.

Let `O = k[t]` act on `V` by `t = P`. Instead of `ω` use the pairing with values in rational functions modulo polynomials,

    ⟨x,y⟩ = Σ_{i≥0} ω(P^i x, y) t^{-i-1}   in k(t)/k[t].

It is `O`-bilinear and perfect. It is alternating: `ω(P^{2i}x,x) = ω(P^i x,P^i x) = 0`, `ω(P^{2i+1}x,x) = D(P^i x,P^i x) = 0`.
For a submodule the orthogonal complements for `ω` and for `⟨,⟩` are the same. For `L` in `X` it gives `V/L ≅ Hom_O(L, k(t)/k[t])`.

**Theorem A.** `X` is smooth at `L` if and only if `L` has a complement `L'` in `X`, `V = L ⊕ L'`. This holds both for the
reduced variety and for the scheme given by the equations `A|_L = 0`, `B|_L = 0`.

**Theorem B.** For any pencil, `X` is smooth if and only if all Jordan blocks are `2 × 2`.

## 2. What obstructs a complement

Fix `L` in `X` and write `L = ⊕ O x_i`, `Ann(x_i) = (g_i)`. Choose `u_i` in `V` with `⟨x_i, u_j⟩ = δ_ij / g_i`. The classes of
the `u_i` generate `V/L = ⊕ O/(g_i)`. Put `c_ij = g_i g_j ⟨u_i, u_j⟩`, so `c_ii = 0`. Since `⟨g_i u_i, x_l⟩ = 0` for all `l`,

    g_i u_i = Σ_j c_ij x_j  ∈ L.                                                                (1)

**Lemma 1.** If `c_ij ∈ (g_i, g_j)` for all `i ≠ j`, then `L` has a complement in `X`.

Proof. For `i < j` write `⟨u_i,u_j⟩ = a_ij/g_i + b_ij/g_j`. Replace `u_j` by `u_j + Σ_l r_jl x_l` with `r_ji = a_ij`,
`r_ij = -b_ij` for `i < j` and `r_ii = 0`. This changes `⟨u_i,u_j⟩` by `-r_ji/g_i + r_ij/g_j`, so all these pairings become 0.
Now `L' = Σ O u_i` is isotropic, and `g_i u_i = 0` by (1), so `dim L' ≤ Σ deg g_i = N`. Since `L + L' = V`, it is a complement. ∎

## 3. Singular points

**Lemma 2 (a line in X).** For every `i` and `s ∈ k` the subspace `L_s = O(x_i + s u_i) + Σ_{l≠i} O x_l` is in `X`. A basis is
`t^a (x_i + s u_i)`, `a < deg g_i`, and `t^a x_l`, `a < deg g_l`.

Proof. It is isotropic because `⟨u_i, x_l⟩ = 0` for `l ≠ i` and `⟨u_i,u_i⟩ = 0`. The span of the listed vectors is invariant:
`g_i (x_i + s u_i) = s g_i u_i` lies in `Σ_{l≠i} O x_l` by (1) and `c_ii = 0`. They are independent: if `p (x_i + s u_i) ∈ L` with
`s ≠ 0`, `deg p < deg g_i`, then pairing with `x_i` gives `p/g_i = 0`. ∎

The velocity at `s = 0` is the map `v_i : L → V/L` that sends `x_i` to `u_i` and the other `x_l` to 0. Since `k` is infinite, every
polynomial that vanishes on `X` vanishes on the line, so `v_i` is tangent to the *reduced* variety. So is `v_i + v_j`.

**Lemma 3.** Suppose `v_i + v_j`, `i ≠ j`, extends to second order: there is a bi-Lagrangian `L̃ ⊂ V ⊗ k[ε]/ε³` with this
first-order part. Then `c_ij ∈ (g_i, g_j)`.

Proof. `L̃` is free of rank `N` and equal to its orthogonal complement, so it is `P`-invariant. Take `X̃ = x_i + ε u_i + ε² y` in `L̃`.
By (1), `z = g_i u_i` is in `L`; take its lift `Z̃ = z + ε z_1 + …` in `L̃`, where `z_1 ≡ (v_i+v_j)(z) = c_ij u_j` modulo `L`. Then

    g_i X̃ − ε Z̃ = ε² (g_i y − z_1) ∈ L̃ ∩ ε²V = ε² L.

So `c_ij u_j ∈ g_i (V/L)`. Compare the components in `O/(g_j) u_j`. ∎

If `X` is smooth at `L`, every tangent vector extends to second order, so Lemma 3 holds for all `i ≠ j` and Lemma 1 gives a
complement. The argument is the same for the variety and for the scheme: tangent vectors come from the smaller object, the
equations used in Lemma 3 hold on both. This proves one half of Theorem A.

## 4. Smooth points and Theorem B

Let `L'` be a complement in `X`. Subspaces near `L` are graphs of `T : L → L'`. Since `A` and `B` vanish on `L'`, the equations are
*linear*: `ω(x,Ty) + ω(Tx,y) = 0` and the same for `D`. So near `L` the scheme is an affine space; it is reduced and smooth. This
proves Theorem A.

*Kronecker blocks.* Let `K` be the sum of the kernels of the regular forms and `M` its orthogonal complement. In Jordan–Kronecker
coordinates `M = K ⊕ V_J`, where `V_J` is the sum of Jordan blocks. Every bi-Lagrangian `L` satisfies `K ⊂ L ⊂ M`. The same is true
over any local `k`-algebra `R`: for a regular `C` the map `L̃ → (V/L̃)^*` given by `C` is onto, because it is onto over the residue
field, so its kernel has rank `corank C`, lies in `ker C ⊗ R` and is equal to it. Hence `X(V) = X(V_J)`, also as schemes.

*If all Jordan blocks are `2 × 2`*, `P` is a scalar `λ` on each summand `V_λ`, and `L = ⊕ L_λ` with `L_λ` Lagrangian in `V_λ`. Take a
Lagrangian complement in each `V_λ`. So `X` is smooth at every point; it is a product of Lagrangian Grassmannians.

*If some block is `W = (O/q^n)e ⊕ (O/q^n)f`, `q = t − λ`, `n ≥ 2`*, take `L_0 = q O e ⊕ q^{n-1} O f` in it and `O e_j` in all the others. If
`V = L_0 ⊕ L'` with `L'` invariant, then `L_0 ∩ qV = q L_0`. But `qe` is in the left side and not in the right one. So `X` is
singular at `L_0`. This proves Theorem B. ∎

*Real smooth version.* If the real locus is a `C²` submanifold near `L`, there is a `C²` curve with velocity `v_i + v_j`; its second
order jet contradicts Lemma 3 in the same way.

## 5. Consequences (paper only; uses Kozlov's Theorems 6.1 and 6.3)

Let `k = ℂ` and let the half-sizes for one eigenvalue be `n_1 ≥ n_2 ≥ …`.

1. By his Theorem 6.3, `L` has a complement if and only if it is in the open orbit `O_max`. So **the singular locus of `LG(V,J)` is the
   complement of the open orbit.**
2. The tangent space of the scheme at `L` has dimension `Σ j·m_j`, where `m_1 ≥ m_2 ≥ …` is the Jordan type of `P|_L`
   (symmetric forms on `L` for which `P|_L` is self-adjoint).
3. **`O_max` is dense, so `LG(V,J)` is irreducible** (his Problem 14.10). Induction on `dim V`. If `P|_L` has the same height `n_1` as `P`,
   split off a generic block by his Theorem 6.1. If not, take `u` of height `n_1` and the least `r` with `t^r u ∈ L`. The subspaces
   `L_s = {x + s c u : x ∈ L, c ∈ O, c ≡ t^r⟨x,u⟩ mod t^r}` are in `X`, `L_0 = L`, and they have height `n_1` for `s ≠ 0`, because
   `t^{r-1}u ∉ L = L^⊥` makes `c(0) ≠ 0` for some `x`.
4. This contradicts Lemma 11.1 and Remark 11.9 of arXiv:2409.09855v1, which say that for `J_{0,6} ⊕ J_{0,2}` the indecomposable
   subspaces are not in the closure of `O_max` and that there are two components. In his basis

       L_s = < e_2 + ê_1, e_3, f_2 − f̂_1 + s e_1, f_1 + s e_2 >

   is bi-Lagrangian for all `s`, is in `O_max` for `s ≠ 0`, and `L_0` is his indecomposable subspace (`numerics/kozlov_closure.py`). In his
   proof the last row of the generic matrix has zeros in the columns `e_3`, `f_1`; these entries can be nonzero.
