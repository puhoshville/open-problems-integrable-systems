"""Test of the key lemma over F_p (standard library only).

For u in V let k be minimal with P^k u in L, and phi_u(x) = sum_{i<k} omega(P^i x,u) P^(k-1-i) u.
(1) L_s = {x + s phi_u(x)} + ... is an invariant Lagrangian subspace for every s (a line through L);
(2) a first order deformation phi extends to second order iff a linear system for the second order term has a
    solution (see `obstructed`).  Claim: some sum phi_u+phi_w is obstructed <=> L has no invariant
    Lagrangian complement.  Types with a complement are the control case: there nothing may be obstructed.
"""
import sys, io, random, contextlib, itertools
p, sizes = int(sys.argv[1]), sys.argv[2]
src = open(__file__.replace('key_lemma', 'count_points')).read()
g = {'__name__': 'x'}
buf = io.StringIO()
with contextlib.redirect_stdout(buf): exec(src, g)
assert 'ALL OK' in buf.getvalue()
P, om, rank, rref, jtype, dim, N, coords = (g[x] for x in ('ap', 'om', 'rank', 'rref', 'jtype', 'dim', 'N', 'coords'))
random.seed(1)
def comb(*t): return tuple(sum(c*v[i] for c, v in t) % p for i in range(dim))
def phi(L, u):
    pw = [u]
    while rank(list(L)+[pw[-1]]) > N: pw.append(P(pw[-1]))
    k = len(pw)-1; res = []
    for x in L:
        px = [x]
        for _ in range(k): px.append(P(px[-1]))
        res.append(comb(*[(om(px[i], u), pw[k-1-i]) for i in range(k)]) if k else (0,)*dim)
    return res
def lagr(M): return rank(M) == N and rank(list(M)+[P(v) for v in M]) == N and all(om(a, b) == 0 for a in M for b in M)
def obstructed(L, f):
    # second order term psi, r(x,y)=omega(psi x,y) an arbitrary bilinear form on L; order eps^2 of the two equations:
    #   r(x,y)-r(y,x)   = -omega(phi x, phi y)
    #   r(x,Py)-r(y,Px) = -omega(P phi x, phi y)
    M = [coords(L, P(x)) for x in L]; prs = [(i, j) for i in range(N) for j in range(i+1, N)]
    rhs = [-om(f[i], f[j]) % p for i, j in prs]+[-om(P(f[i]), f[j]) % p for i, j in prs]
    cols = []
    for a in range(N):
        for b in range(N):
            r = lambda i, j: int((i, j) == (a, b))
            cols.append([(r(i, j)-r(j, i)) % p for i, j in prs]
                        + [(sum(M[j][q]*r(i, q) for q in range(N))-sum(M[i][q]*r(j, q) for q in range(N))) % p for i, j in prs])
    return rank(cols+[rhs]) > rank(cols)
bytype = {}
for L in sorted(g['pts']): bytype.setdefault(jtype(L), []).append(L)
good = True
for m, Ls in sorted(bytype.items(), reverse=True):
    Ls = random.sample(Ls, min(4, len(Ls))); lines = 0; res = set(); tot = 0; ob = 0
    for L in Ls:
        us = [tuple(random.randrange(p) for _ in range(dim)) for _ in range(40)]
        # also vectors of small order modulo L
        us += [P(u) for u in us[:15]] + [P(P(u)) for u in us[:10]]
        fs = [phi(L, u) for u in us]
        for f in fs:
            for s in range(1, p): assert lagr([comb((1, x), (s, y)) for x, y in zip(L, f)]); lines += 1
            assert not obstructed(L, f)
        seen = False
        for f, h in random.sample(list(itertools.combinations(fs, 2)), 300):
            o = obstructed(L, [comb((1, a), (1, b)) for a, b in zip(f, h)]); seen |= o; ob += o; tot += 1
        res.add(seen)
    ok = res == {m != tuple(sorted(map(int, sizes.split(',')), reverse=True))}; good &= ok
    print(f"p={p} sizes={sizes} type {m}: {lines} lines ok, obstructed sums {ob}/{tot}, every L has one: {sorted(res)}  {'ok' if ok else 'FAIL'}")
print('ALL OK' if good else 'FAILED')
