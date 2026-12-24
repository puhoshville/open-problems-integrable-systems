"""J_{0,6} + J_{0,2} over Q, in the basis and with the matrices of Kozlov, arXiv:2409.09855v1 (his example before Lemma 11.1).
L_s = < e2+g, e3, f2-h+s e1, f1+s e2 >.  L_0 is his indecomposable L.  For s != 0 it is bi-Lagrangian of height 3, i.e. in
the open orbit.  So L_0 lies in the closure of the open orbit, contrary to his Lemma 11.1."""
from fractions import Fraction as F
n = 8; E = lambda i: [F(int(j == i)) for j in range(n)]
e1, e2, e3, f1, f2, f3, g, h = map(E, range(n))
A = [[0]*n for _ in range(n)]; B = [[0]*n for _ in range(n)]
for i in range(3): B[i][3+i] = 1; B[3+i][i] = -1
B[6][7] = 1; B[7][6] = -1
for i in range(2): A[i][4+i] = 1; A[4+i][i] = -1
b = lambda M, u, v: sum(u[i]*M[i][j]*v[j] for i in range(n) for j in range(n))
add = lambda *t: [sum(c*v[i] for c, v in t) for i in range(n)]
P = lambda v: [b(A, v, E(3+i)) for i in range(3)]+[-b(A, v, E(i)) for i in range(3)]+[b(A, v, h), -b(A, v, g)]
def rank(R):
    R = [r[:] for r in R]; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(R)) if R[i][c]), None)
        if p is None: continue
        R[r], R[p] = R[p], R[r]
        for i in range(len(R)):
            if i != r and R[i][c]: q = R[i][c]/R[r][c]; R[i] = [x-q*y for x, y in zip(R[i], R[r])]
        r += 1
    return r
assert all(b(B, P(E(i)), E(j)) == b(A, E(i), E(j)) for i in range(n) for j in range(n))
for s in (F(0), F(1), F(1, 1000), F(-7, 3)):
    L = [add((1, e2), (1, g)), e3, add((1, f2), (-1, h), (s, e1)), add((1, f1), (s, e2))]
    iso = all(b(M, u, v) == 0 for M in (A, B) for u in L for v in L)
    print(f"s={s}: dim {rank(L)}, isotropic for A and B: {iso}, rank of P^2 on L: {rank([P(P(v)) for v in L])}")
    assert rank(L) == 4 and iso and rank([P(P(v)) for v in L]) == int(s != 0)
print('ALL OK')
