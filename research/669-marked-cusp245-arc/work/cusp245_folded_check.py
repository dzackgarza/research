#!/usr/bin/env python3
"""Exact checks for the folded cusp-2 / one-node Coble marking.

T_En = U + U(2) + E8(2), basis (e,f,e',f',a1,...,a8).
The Cartan convention is the Bourbaki order in
coble_cusp2-restricted-semifan.py (not the relabelled full-K3 script).
"""
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

C = sp.Matrix([
 [ 2, 0,-1, 0, 0, 0, 0, 0],
 [ 0, 2, 0,-1, 0, 0, 0, 0],
 [-1, 0, 2,-1, 0, 0, 0, 0],
 [ 0,-1,-1, 2,-1, 0, 0, 0],
 [ 0, 0, 0,-1, 2,-1, 0, 0],
 [ 0, 0, 0, 0,-1, 2,-1, 0],
 [ 0, 0, 0, 0, 0,-1, 2,-1],
 [ 0, 0, 0, 0, 0, 0,-1, 2]])
U = sp.Matrix([[0,1],[1,0]])
G = sp.diag(U, 2*U, -2*C)
n = 12
BAS = [sp.Matrix([int(i == j) for i in range(n)]) for j in range(n)]
e,f,ep,fp = BAS[:4]
a = BAS[4:]
h = e+f
eta = ep
delta = e-f
ab8 = sum(((-C.inv()[k,7])*a[k] for k in range(8)), sp.zeros(n,1))
R = [a[3],a[2],a[0],a[1],a[4],a[5],a[6],a[7],ab8+2*f,delta]
# Fold the original null vector BEFORE restricting to r_10=delta^perp:
# r4+r2+2(r1+r5+r6+r7+r8+r9)+2r10; r3={alpha2,alpha18}.
lam = R[3]+R[1]+2*(R[0]+R[4]+R[5]+R[6]+R[7]+R[8])+2*R[9]
lam_expected = 2*h-4*a[0]-5*a[1]-7*a[2]-10*a[3]-8*a[4]-6*a[5]-4*a[6]-2*a[7]

def ip(x,y):
    return sp.expand((x.T*G*y)[0])
def N(x):
    return ip(x,lam)*eta-ip(x,eta)*lam

def check(name, cond):
    print(("PASS " if cond else "FAIL ")+name)
    assert cond

print("T_En Gram = U + U(2) + E8(2)")
print("delta =", list(delta), " eta =", list(eta))
print("lambda =", list(lam))
check("lambda has the displayed closed form", lam == lam_expected)
check("delta^2=-2 and all other folded representatives have square -4",
      ip(delta,delta) == -2 and all(ip(R[i],R[i]) == -4 for i in range(9)))
check("the only incidence with r10 is the double bond r9--r10",
      ip(R[8],R[9]) == 2 and all(ip(R[i],R[9]) == 0 for i in range(8)))
check("eta^2=lambda^2=0", ip(eta,eta) == 0 and ip(lam,lam) == 0)
check("eta.lambda=0", ip(eta,lam) == 0)
check("delta is orthogonal to eta and lambda", ip(delta,eta) == 0 and ip(delta,lam) == 0)
print("pairings (lambda.r_i), i=1..10:", [ip(lam,r) for r in R])
check("folded null pairings are (0,0,2,0,0,0,0,0,0,0)",
      [ip(lam,r) for r in R] == [0,0,2,0,0,0,0,0,0,0])
check("lambda is primitive in T_En/T_Co (gcd of coordinates is one)",
      sp.gcd(list(lam)) == 1)
check("N(delta)=0", N(delta) == sp.zeros(n,1))
check("N has rank two", sp.Matrix.hstack(*[N(x) for x in BAS]).rank() == 2)
check("the isotropic plane (eta,lambda) is primitive",
      all(q == 1 for q in smith_normal_form(sp.Matrix.hstack(eta,lam)).diagonal()[:2]))
check("N(lambda)=N(eta)=N^2(delta+lambda)=0",
      N(lam) == sp.zeros(n,1) and N(eta) == sp.zeros(n,1) and N(N(delta+lam)) == sp.zeros(n,1))
check("N^2 vanishes on every basis vector", all(N(N(x)) == sp.zeros(n,1) for x in BAS))
check("N is skew on every basis pair",
      all(ip(N(x),y)+ip(x,N(y)) == 0 for x in BAS for y in BAS))
check("N is integral on T_En", all(all(q.is_integer for q in N(x)) for x in BAS))
print("N(e) =", list(N(e)), "(integral on the extra T_En gluing vector)")
check("N on the extra T_En gluing vector e", N(e) == 2*eta)
TC = [h,ep,fp]+a
check("T_Co has rank 11 and is delta^perp in T_En",
      len(TC) == 11 and all(ip(delta,x) == 0 for x in TC) and
      sp.Matrix.hstack(*TC).rank() == 11)
check("delta+T_Co index-two gluing: 2e=delta+h", 2*e == delta+h)
def s_delta(x):
    return x+ip(x,delta)*delta
check("the reflected rank-three del Pezzo Gram has rank three and determinant eight",
      sp.diag(2*U, sp.Matrix([[-2]])).rank() == 3 and sp.diag(2*U, sp.Matrix([[-2]])).det() == 8)
check("J_Co(delta)=delta and J_Co=-id on T_Co",
      -s_delta(delta) == delta and all(-s_delta(x) == -x for x in TC))
check("J_dP(delta)=delta and J_dP=-id on T_Co",
      s_delta(-delta) == delta and all(s_delta(-x) == -x for x in TC))
check("N commutes with J_Co on T_En",
      all(N(-s_delta(x)) == -s_delta(N(x)) for x in BAS))
check("N commutes with J_dP on T_En",
      all(N(s_delta(-x)) == s_delta(-N(x)) for x in BAS))
GB = sp.Matrix(11,11,lambda i,j: sp.Rational(ip(TC[i],TC[j]),2))
print("det Gram(B) =", GB.det())
check("B is unimodular", abs(GB.det()) == 1)
def beta(x,y):
    return sp.Rational(ip(x,y),2)
b = a[0]
c = beta(b,lam)*eta-beta(b,eta)*lam
print("c(a1) =", list(c), "; beta(a1,lambda) =", beta(b,lam))
check("half-generator discriminant action moves the U(2) block",
      sp.Mod(beta(b,lam),2) == 1)
check("half-generator therefore does not preserve the P block decomposition",
      any(sp.Mod(q,2) == 1 for q in c[1:3]))
def discr_exp_N_residual(x):
    return beta(x,lam)*eta-beta(x,eta)*lam
check("exp(N) is discriminant-trivial on all B/2B generators",
      all(all(q.is_integer for q in discr_exp_N_residual(x)) for x in TC))
print("ALL EXACT CHECKS PASSED")
