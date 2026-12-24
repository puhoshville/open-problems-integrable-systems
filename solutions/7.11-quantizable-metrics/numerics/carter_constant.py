"""Exact check of [Delta, div K grad] = c * (div I)^l d_l,  I = K Ric - Ric K, for Killing K.

Metric of Di Pirro type (more general than the family of the theorem):
  g = (gamma+c)(dx^2/a + dy^2/b + dz^2),  a, b, gamma depend on (x, y), c on z.
All data are polynomials, evaluated at rational points, so the arithmetic is exact.
The control replaces K by a tensor that is not Killing: the commutator must then have order > 1."""
import sympy as sp
X = x, y, z = sp.symbols('x y z')
R = sp.Rational
def geom(a, b, gam, c):
    f = gam + c
    g = sp.diag(f/a, f/b, f); gi = sp.diag(a/f, b/f, 1/f)
    return f, g, gi
def run(killing):
    a = 1 + x**2/3 + y; b = 2 + x*y; gam = 3 + x + x*y**2; c = 1 + z + z**2
    f, g, gi = geom(a, b, gam, c)
    pt = {x: R(1, 2), y: R(1, 3), z: R(1, 5)}
    s = f**R(3, 2)/sp.sqrt(a*b)                       # sqrt(det g)
    K = sp.diag(c*a/f, c*b/f, -gam/f)
    if not killing: K = K + sp.diag(x, 0, 0)
    ls = [sp.diff(sp.log(s), v) for v in X]
    def div(T, phi):
        d = [sp.diff(phi, v) for v in X]; w = [T[i, i]*d[i] for i in range(3)]
        return sum(sp.diff(w[i], X[i]) + ls[i]*w[i] for i in range(3))
    com = lambda phi: sp.simplify((div(gi, div(K, phi)) - div(K, div(gi, phi))).subs(pt))
    sh = [X[i] - pt[X[i]] for i in range(3)]
    first = [com(sh[i]) for i in range(3)]
    second = [com(sh[i]*sh[j]) for i in range(3) for j in range(i, 3)]
    G = [[[sum(gi[k, l]*(sp.diff(g[l, i], X[j]) + sp.diff(g[l, j], X[i]) - sp.diff(g[i, j], X[l])) for l in range(3))/2
           for j in range(3)] for i in range(3)] for k in range(3)]
    Ric = sp.Matrix(3, 3, lambda i, j: sum(sp.diff(G[k][i][j], X[k]) - sp.diff(G[k][i][k], X[j])
          + sum(G[k][k][l]*G[l][i][j] - G[k][j][l]*G[l][i][k] for l in range(3)) for k in range(3)))
    Ru = gi*Ric                                         # Ric^i_j
    KR = K*Ru.T; I = KR - KR.T                          # K^{il}R^j_l - (i<->j)
    dI = [sp.simplify(sum((sp.diff(I[k, l], X[k]) + ls[k]*I[k, l]) for k in range(3)).subs(pt)) for l in range(3)]
    print("Killing" if killing else "control (not Killing)")
    print("  first-order part  ", first); print("  div(K Ric - Ric K)", dI)
    print("  ratios            ", [sp.simplify(p/q) if q != 0 else None for p, q in zip(first, dI)])
    print("  on quadratic functions", second)
run(True); run(False)
