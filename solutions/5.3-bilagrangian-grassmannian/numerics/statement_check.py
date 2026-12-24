"""The matrices of `Blocks` in Statement.lean, copied literally, over F_p. Counts LG(A,B) from its definition
(isotropic for A and B, 2 dim L = dim V + corank) and compares with the expected number of points:
Kronecker blocks change nothing; different eigenvalues give a product; m blocks of size 2x2 give LG(m,2m)."""
import itertools, sys
def jordan(n, m): return [[m if i == j else int(i+1 == j) for j in range(n)] for i in range(n)]
def ident(n): return jordan(n, 1) if n == 1 else [[int(i == j) for j in range(n)] for i in range(n)]
def corner(D, which):
    blocks = []
    for n, ev in D[0]:
        blocks.append((ident(n) if ev is not None else jordan(n, 0)) if which == 'A' else (jordan(n, ev) if ev is not None else ident(n)))
    for d in D[1]: blocks.append([[int(a+(which == 'B') == b) for b in range(d+1)] for a in range(d)])
    cols = sum(n for n, _ in D[0])+sum(d+1 for d in D[1]); X = []; c = 0
    for (B, w) in zip(blocks, [n for n, _ in D[0]]+[d+1 for d in D[1]]):
        X += [[0]*c+r+[0]*(cols-c-w) for r in B]; c += w
    return X, cols
def skew(D, which, p):
    X, c = corner(D, which); r = len(X); n = r+c; M = [[0]*n for _ in range(n)]
    for i in range(r):
        for j in range(c): M[i][r+j] = X[i][j] % p; M[r+j][i] = -X[i][j] % p
    return M
def rref(rows, p):
    rows = [list(r) for r in rows if any(r)]; out = []
    for c in range(len(rows[0]) if rows else 0):
        q = next((r for r in rows if r[c]), None)
        if q is None: continue
        rows.remove(q); i = pow(q[c], -1, p); q = [x*i % p for x in q]
        el = lambda r: [(x-r[c]*y) % p for x, y in zip(r, q)] if r[c] else r
        rows = [el(r) for r in rows]; out = [el(r) for r in out]+[q]
    return tuple(tuple(r) for r in out)
def null(rows, n, p):
    R = rref(rows, p) if rows else (); piv = [next(i for i, x in enumerate(r) if x) for r in R]; res = []
    for f in range(n):
        if f in piv: continue
        v = [0]*n; v[f] = 1
        for r, c in zip(R, piv): v[c] = -r[f] % p
        res.append(tuple(v))
    return res
def count(D, p):
    A, B = skew(D, 'A', p), skew(D, 'B', p); n = len(A)
    cork = min(len(null([[(s*a+t*b) % p for a, b in zip(x, y)] for x, y in zip(A, B)], n, p)) for s in range(p) for t in range(p))
    N = (n+cork)//2; assert 2*N == n+cork
    # every bi-Lagrangian L contains the kernels of the regular forms: start from their sum
    K = []
    for s in range(p):
        for t in range(p):
            k = null([[(s*a+t*b) % p for a, b in zip(x, y)] for x, y in zip(A, B)], n, p)
            if len(k) == cork: K += k
    level = {rref(K, p) if K else ()}
    while level and len(next(iter(level))) < N:
        new = set()
        for U in level:
            eq = [[sum(u[i]*M[i][j] for i in range(n)) % p for j in range(n)] for u in U for M in (A, B)]
            cur = list(U); red = []
            for v in null(eq, n, p):
                if len(rref(cur+[v], p)) > len(cur): cur.append(v); red.append(v)
            for co in itertools.product(range(p), repeat=len(red)):
                if next((x for x in co if x), None) == 1:
                    new.add(rref(list(U)+[tuple(sum(c*r[i] for c, r in zip(co, red)) % p for i in range(n))], p))
        level = new
    return n, cork, len(level)
tests = [((((1, 0),), ()), 3, 4), ((((1, 0), (1, 0)), ()), 3, 40), ((((1, 0), (1, 1)), ()), 3, 16), ((((1, None),), ()), 3, 4),
         ((((2, 0),), ()), 3, 13), ((((2, None),), ()), 3, 13), ((((2, 1),), (1,)), 3, 13), (((), (0,)), 3, 1), (((), (1, 2)), 3, 1),
         ((((1, 0),), (0, 1)), 3, 4), ((((1, 0), (1, None)), (1,)), 3, 16), ((((2, 1), (1, 0)), ()), 3, 52)]
ok = True
for D, p, want in tests:
    n, c, got = count(D, p); ok &= got == want
    print(f"p={p} Jordan (half-size, eigenvalue)={D[0]} Kronecker degrees={D[1]}: dim V={n} corank={c} points={got} expected={want} {'ok' if got == want else 'FAIL'}")
print('ALL OK' if ok else 'FAILED')
