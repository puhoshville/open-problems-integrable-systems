"""Problem 5.17: bi-Hamiltonian examples whose map Phi has non-degenerate singular points. Needs sympy: uv run --with sympy examples.py"""
from sympy import *
x=symbols('q1 q2 p1 p2',real=True); q1,q2,p1,p2=x
def closed(W):
    return all(simplify(diff(W[j,k],x[i])+diff(W[k,i],x[j])+diff(W[i,j],x[k]))==0 for i in range(4) for j in range(i) for k in range(j))
def nij(L):
    n=4
    for i in range(n):
        for j in range(n):
            for k in range(n):
                e=sum(L[l,j]*diff(L[i,k],x[l])-L[l,k]*diff(L[i,j],x[l])-L[i,l]*(diff(L[l,k],x[j])-diff(L[l,j],x[k])) for l in range(n))
                if expand(e)!=0: return False
    return True
def form(pairs):
    W=zeros(4)
    for (i,j),c in pairs.items(): W[i,j]=c; W[j,i]=-c
    return W
t=symbols('t')
def test(name,W0,W1):
    R=(W0.inv()*W1).applyfunc(expand)
    cp=factor(R.charpoly(t).as_expr())
    half=Poly(prod([f**(m//2) for f,m in factor_list(cp,t)[1]]),t)
    s1=-half.coeff_monomial(t)/half.LC(); s2=-half.coeff_monomial(1)/half.LC()
    z={v:0 for v in x}
    P=W0.inv()
    pb=lambda f,g: expand(sum(diff(f,x[i])*P[i,j]*diff(g,x[j]) for i in range(4) for j in range(4)))
    A=[(P*hessian(f,x)).subs(z) for f in (s1,s2)]
    M=A[0]+Rational(7,10)*A[1]
    print(name,'| closed',closed(W0),closed(W1),'| Nijenhuis',nij(R),'| {s1,s2}=0:',pb(s1,s2)==0,'| rank dPhi(0)=',Matrix([[diff(f,v) for v in x] for f in (s1,s2)]).subs(z).rank(),
          '| Hessians independent:',Matrix([list(a) for a in A]).rank()==2,'| eigenvalues of a combination',M.eigenvals())
a=1+(q1**2+p1**2)/2; b=2+(q2**2+p2**2)/2; h=2+q2*p2
W0=form({(0,2):1,(1,3):1})
test('elliptic-elliptic',W0,form({(0,2):a,(1,3):b}))
test('elliptic-hyperbolic',W0,form({(0,2):a,(1,3):h}))
# holomorphic: z=q1+i q2, w=p1-i p2, Omega=dz^dw, h=i+z w ; w0=Re Omega, w1=Re(h Omega)
u=q1*p1+q2*p2; v=1+q2*p1-q1*p2
Re=form({(0,2):1,(1,3):1}); Im=form({(0,3):-1,(1,2):1})
test('focus-focus',Re,(u*Re-v*Im).applyfunc(expand))
