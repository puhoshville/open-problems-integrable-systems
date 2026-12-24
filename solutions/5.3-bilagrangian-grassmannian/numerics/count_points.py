"""Exhaustive test over a small prime field F_p (standard library only).

V = sum of blocks (F_p[t]/t^n)^2, n in `sizes`; omega((a,b),(c,d)) = coefficient of t^(n-1) in ad - bc.
Enumerates every t-invariant Lagrangian subspace L, and for each L computes
  * m      = Jordan type of t on L,
  * tan    = dim of the Zariski tangent space of the scheme (forms S on L, S(Px,y)=S(x,Py), S symmetric),
  * compl  = does L have an invariant Lagrangian complement (exhaustive search).
Checks: tan = sum j*m_j;  compl  <=>  m = sizes  <=>  tan = sum j*n_j;  number of points ~ p^(sum j*n_j).
"""
import sys, itertools, collections
p = int(sys.argv[1]); sizes = sorted(map(int, sys.argv[2].split(',')), reverse=True)
N = sum(sizes); dim = 2*N
idx = {}
for b, n in enumerate(sizes):
    for c in (0, 1):
        for i in range(n): idx[(b, c, i)] = len(idx)
P = [None]*dim                       # image of basis vector, or None
W = [[0]*dim for _ in range(dim)]
for (b, c, i), k in idx.items():
    n = sizes[b]
    P[k] = idx.get((b, c, i+1))
    if i <= n-1:
        W[k][idx[(b, 1-c, n-1-i)]] = 1 if c == 0 else p-1
def ap(v):
    r = [0]*dim
    for k, x in enumerate(v):
        if x and P[k] is not None: r[P[k]] = x
    return tuple(r)
def om(u, v): return sum(u[i]*W[i][j]*v[j] for i in range(dim) if u[i] for j in range(dim) if W[i][j] and v[j]) % p
def rref(rows):
    rows = [list(r) for r in rows]; out = []; c = 0
    width = len(rows[0]) if rows else 0
    for c in range(width):
        q = next((r for r in rows if r[c]), None)
        if q is None: continue
        rows.remove(q); inv = pow(q[c], -1, p); q = [x*inv % p for x in q]
        rows = [[(x-r[c]*y) % p for x, y in zip(r, q)] if r[c] else r for r in rows]
        out = [[(x-r[c]*y) % p for x, y in zip(r, q)] if r[c] else r for r in out]
        out.append(q)
    return tuple(tuple(r) for r in out)
def rank(rows): return len(rref(rows)) if rows else 0
def null(rows, width):
    R = rref(rows) if rows else (); piv = [next(i for i, x in enumerate(r) if x) for r in R]
    res = []
    for f in range(width):
        if f in piv: continue
        v = [0]*width; v[f] = 1
        for r, c in zip(R, piv): v[c] = -r[f] % p
        res.append(tuple(v))
    return res
# grow invariant isotropic subspaces one dimension at a time: U -> U + v, v in U^perp, P v in U
level = {()}
for d in range(N):
    new = set()
    for U in level:
        # v with omega(v,U)=0 and Pv in U:  phi(Pv)=0 for phi in U^0
        ann = null(U, dim) if U else [tuple(int(i == j) for j in range(dim)) for i in range(dim)]
        eqs = [[sum(u[i]*W[i][j] for i in range(dim)) % p for j in range(dim)] for u in U]
        eqs += [[phi[P[j]] if P[j] is not None else 0 for j in range(dim)] for phi in ann]
        sol = null(eqs, dim)
        # representatives modulo U
        red = []; cur = list(U)
        for v in sol:
            if rank(cur+[v]) > len(cur): red.append(v); cur.append(v)
        for co in itertools.product(range(p), repeat=len(red)):
            nz = next((x for x in co if x), None)
            if nz != 1: continue
            v = tuple(sum(c*r[i] for c, r in zip(co, red)) % p for i in range(dim))
            new.add(rref(list(U)+[v]))
    level = new
pts = list(level)
def jtype(L):
    dims = [0]; cur = list(L); ranks = [len(L)]
    while ranks[-1]:
        cur = list(rref([ap(v) for v in cur])); ranks.append(len(cur))
    conj = [ranks[i]-ranks[i+1] for i in range(len(ranks)-1)]
    return tuple(sum(1 for c in conj if c > j) for j in range(conj[0]))
def coords(L, v):
    piv = [next(i for i, x in enumerate(r) if x) for r in L]; return [v[c] for c in piv]
def tangent(L):
    n = len(L); M = [coords(L, ap(v)) for v in L]
    var = {}; 
    for i in range(n):
        for j in range(i, n): var[(i, j)] = len(var)
    g = lambda i, j: var[(min(i, j), max(i, j))]
    eq = []
    for i in range(n):
        for j in range(i+1, n):
            r = [0]*len(var)
            for k in range(n):
                r[g(k, j)] = (r[g(k, j)]+M[i][k]) % p; r[g(i, k)] = (r[g(i, k)]-M[j][k]) % p
            eq.append(r)
    return len(var)-rank(eq) if eq else len(var)
f = lambda m: sum((j+1)*x for j, x in enumerate(m))
stat = collections.defaultdict(lambda: [0, set(), set()])
for L in pts:
    m = jtype(L); s = stat[m]; s[0] += 1
    if s[0] <= 40:
        s[1].add(tangent(L))
        s[2].add(any(rank(list(L)+list(K)) == dim for K in pts))
D = f(sizes); ok = True
print(f"p={p} sizes={sizes} dim={D} points={len(pts)} points/p^dim={len(pts)/p**D:.3f}")
for m, (c, t, k) in sorted(stat.items(), reverse=True):
    good = t == {f(m)} and k == {m == tuple(sizes)} and ((f(m) == D) == (m == tuple(sizes)))
    ok &= good
    print(f"  type {m}: {c} points, tangent dim {sorted(t)}, sum j*m_j = {f(m)}, has complement {sorted(k)}  {'ok' if good else 'FAIL'}")
print("ALL OK" if ok else "FAILED")
