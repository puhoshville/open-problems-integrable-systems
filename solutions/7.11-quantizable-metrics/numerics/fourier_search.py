"""Independent numerical test on T^3, g = f * flat, H = |p|^2/(2f); does not use the formulas of the paper.
Usage: python fourier_search.py CASE   (CASE = 0, 1, 2; each takes well under a minute)

(1) kill: dimension of the space of polynomial integrals of degree d whose coefficients are
    (trigonometric polynomial of band 1) / f^[d/2].  The denominator is needed because H is of this form.
(2) quant: least squares for [Delta, D] = 0 with D = (d1^2 - u1 Delta) + A.grad + q, unknown
    A, q = (trigonometric polynomial of band N) / f^2, evaluated on plane waves e^{ikx}.
    Residual 0 means that F_1 = p1^2 - 2 u1 H is quantisable within the ansatz.
Expected: f = 3+cos x1         : dims 2, 4, 6 (polynomials in p2, p3, H), residual 0 (control: must succeed)
          f = 3+cos x1+cos x3  : dims 1, 3, 3, residual bounded away from 0 as N grows
          three nonconstant u_i: dims 0, 3, 0, residual bounded away from 0 as N grows"""
import itertools
import sys

import numpy as np
import sympy as sp

rng = np.random.default_rng(1)


def modes(N):
    return np.array(list(itertools.product(range(-N, N + 1), repeat=3)))


def kill(d, u, pts=900):
    # F = Ft / f^r;  {F,H} = 0  <=>  2f p.grad Ft - 2r Ft p.grad f + |p|^2 grad f . d_p Ft = 0
    al = [a for a in itertools.product(range(d + 1), repeat=3) if sum(a) == d]
    M, r = modes(1), d // 2
    x = rng.uniform(0, 2 * np.pi, (pts, 3))
    p = rng.normal(size=(pts, 3))
    f = 3 + np.cos(x) @ np.array(u)
    g = -np.sin(x) * np.array(u)
    e = np.exp(1j * x @ M.T)
    cols = []
    for a in al:
        pa = np.prod(p ** np.array(a), 1)
        dp = np.zeros(pts)
        for i in range(3):
            if a[i]:
                b = list(a)
                b[i] -= 1
                dp += g[:, i] * a[i] * np.prod(p ** np.array(b), 1)
        rest = (p ** 2).sum(1) * dp - 2 * r * pa * (p * g).sum(1)
        cols.append(e * ((2 * f * pa)[:, None] * (1j * (p @ M.T)) + rest[:, None]))
    s = np.linalg.svd(np.concatenate(cols, 1), compute_uv=False)
    k = int((s < 1e-9 * s[0]).sum())
    return k, round(float(s[-k - 1] / s[0]), 6)


def build(u):
    X, k, l = sp.symbols('x0:3'), sp.symbols('k0:3'), sp.symbols('l0:3')
    f = 3 + sum(u[i] * sp.cos(X[i]) for i in range(3))

    def L(h):
        return sum(sp.diff(h, v, 2) + sp.diff(f, v) * sp.diff(h, v) / (2 * f) for v in X) / f

    E = sp.exp(sp.I * sum(k[i] * X[i] for i in range(3)))
    e = sp.exp(sp.I * sum(l[i] * X[i] for i in range(3))) / f ** 2
    ops = [lambda h: e * h] + [lambda h, i=i: e * sp.diff(h, X[i]) for i in range(3)]

    def com(o):
        return sp.expand((L(o(E)) - o(L(E))) / E)

    F = com(lambda h: sp.diff(h, X[0], 2) - u[0] * sp.cos(X[0]) * L(h))
    return (sp.lambdify((*X, *k), F, 'numpy', cse=True),
            [sp.lambdify((*X, *k, *l), com(o), 'numpy', cse=True) for o in ops])


def quant(FG, N):
    F, Gs = FG
    M = modes(N)
    pts = 8 * len(M)
    x = rng.uniform(0, 2 * np.pi, (pts, 3))
    kk = 2 * rng.normal(size=(pts, 3))
    b = F(*x.T, *kk.T) * np.ones(pts)
    A = np.stack([G(*x.T, *kk.T, *map(float, m)) * np.ones(pts) for G in Gs for m in M], 1)
    A = A / np.maximum(np.linalg.norm(A, axis=0), 1e-300)
    sol = np.linalg.lstsq(A, -b, rcond=1e-11)[0]
    return float(np.linalg.norm(A @ sol + b) / np.linalg.norm(b))


cases = [("f=3+cos x1", (1, 0, 0)), ("f=3+cos x1+cos x3", (1, 0, 1)),
         ("f=3+cos x1+.5cos x2+.7cos x3", (1, .5, .7))]
name, u = cases[int(sys.argv[1])]
print(name)
for d in (1, 2, 3):
    print("  integrals of degree", d, ": dim, spectral gap =", kill(d, u))
FG = build(u)
for N in (1, 2, 3):
    print("  residual of quantising F_1, band", N, ": %.2e" % quant(FG, N), flush=True)
