"""Exact check of the key identity for g = f * flat on R^n, f = sum u_i(x_i), m = (n-2)/4:
  D_V = f^-m d_1^2 f^m - u_1 Delta + V   satisfies
  f [Delta, D_V] = f^-m ( 2 W_1 d_1 + W_11 + 2 grad V . grad + Lap V ) f^m,   W = f^-m Lap(f^m).
Also: criterion  f^-m d_1^2 f^m depends on x_1 only  <=>  d_j d_1 W = 0 for j != 1  fails for n>=3 and holds for n=2."""
import sympy as sp
R = sp.Rational
def run(n):
    X = sp.symbols('x1:%d' % (n+1)); m = R(n-2, 4)
    u = [2 + X[0] + X[0]**3, 1 + X[1]**2 + X[1]] + [1 + R(k, 7)*X[k]**2 for k in range(2, n)]
    f = sum(u); pt = {X[i]: R(1, i+2) for i in range(n)}
    lap0 = lambda h: sum(sp.diff(h, v, 2) for v in X)
    Lap = lambda h: (lap0(h) + 2*m*sum(sp.diff(f, v)*sp.diff(h, v) for v in X)/f)/f
    fm = f**m; V = X[0]*X[1] + X[0]**2
    D = lambda h: sp.diff(fm*h, X[0], 2)/fm - u[0]*Lap(h) + V*h
    W = lap0(fm)/fm
    def rhs(h):
        k = fm*h
        return (2*sp.diff(W, X[0])*sp.diff(k, X[0]) + sp.diff(W, X[0], 2)*k
                + 2*sum(sp.diff(V, v)*sp.diff(k, v) for v in X) + lap0(V)*k)/fm
    ok = all(sp.simplify((f*(Lap(D(h)) - D(Lap(h))) - rhs(h)).subs(pt)) == 0
             for h in [sp.Integer(1), X[0], X[1], X[0]*X[1], X[0]**2 + X[1]**3])
    mixed = sp.simplify(sp.diff(W, X[0], X[1]).subs(pt))
    print("n =", n, " identity:", ok, "  d1 d2 W at a point:", sp.nsimplify(mixed))
for n in (2, 3, 4, 6): run(n)
