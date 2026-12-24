"""Problem 5.9: the bracket {x,y}=a*xy, {x,z}=b*xz, {y,z}=c*yz with independent symbols a, b, c.

Independent symbols stand for coefficients that are linearly independent over Q. Needs sympy: uv run --with sympy centralisers.py
"""
import sympy as sp
x,y,z=X=sp.symbols('x y z'); a,b,c=sp.symbols('a b c')
P={(0,1):a*x*y,(0,2):b*x*z,(1,2):c*y*z}
def br(f,g): return sp.expand(sum(v*(sp.diff(f,X[i])*sp.diff(g,X[j])-sp.diff(f,X[j])*sp.diff(g,X[i])) for (i,j),v in P.items()))
print("Jacobi",sp.simplify(br(x,br(y,z))+br(y,br(z,x))+br(z,br(x,y))))
def centr(f,D):
    ms=[x**i*y**j*z**k for i in range(D+1) for j in range(D+1-i) for k in range(D+1-i-j)]
    u=sp.symbols('u0:%d'%len(ms))
    e=sp.Poly(br(f,sum(p*q for p,q in zip(u,ms))),x,y,z,a,b,c)
    M,_=sp.linear_eq_to_matrix(e.coeffs(),u); return len(ms)-M.rank()
tests=[x,x*y*z,x+y,x*y+z,x+y+z,x*y+y*z+x*z,x**2+y*z,x+y**2+x*z]
for f in tests: print(f,"deg f",sp.Poly(f,x,y,z).total_degree(),"dim centraliser, deg<=4:",centr(f,4))
