#!/usr/bin/env python3
"""Exact checks for the scoped F4 component/conductor comparison."""
from fractions import Fraction
import sympy as sp

r = sp.sqrt(2)
# Coordinate on D = E/sigma: u = xi-rho = (x+x^-1)-s/x.
q = [2-r, 2+r, -2+r, -2-r]
assert all(sp.simplify(z-z0) != 0 for i,z in enumerate(q) for z0 in q[i+1:])

# The chart change u -> 2/u sends xi-rho to xi+rho.
assert sp.simplify(q[0]*q[1]) == 2
assert sp.simplify(q[2]*q[3]) == 2

# Moebius normalization q1,q2,q3 -> 0,1,infinity.
q1,q2,q3,q4 = q
lam = sp.simplify((q4-q1)*(q2-q3)/((q4-q3)*(q2-q1)))
j = sp.simplify(256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2))
print("normalized conductor D: rho^2 = xi^2-2")
print("fixed-point coordinates u = xi-rho:", q)
print("Legendre parameter after (q1,q2,q3) -> (0,1,oo):", lam)
print("j(D cover):", j)
assert lam == 2 and j == 1728
print("Legendre orbit check:", {sp.simplify(z) for z in [lam,1/lam,1-lam,1/(1-lam),lam/(lam-1),(lam-1)/lam]})

# Intersection form on <R,E0>.
G = sp.Matrix([[14,2],[2,-2]])
k,eps = sp.symbols('kappa epsilon', positive=True)
B = sp.Matrix([1,k]) # B_kappa = R+kappa E0
B2 = sp.expand((B.T*G*B)[0])
Broot = sp.expand((B.T*G*sp.Matrix([0,1]))[0])
vol = sp.expand(B2/2)
print("Gram(R,E0):", G, "det =", G.det())
print("B_kappa^2 =", B2)
print("B_kappa.E0 =", Broot)
print("normalized quotient volume/epsilon^2 =", vol)
print("8 - volume/epsilon^2 =", sp.factor(8-vol))
assert B2 == 14+4*k-2*k**2
assert Broot == 2*(1-k)
assert sp.simplify(8-vol-(1-k)**2) == 0

for val in [Fraction(1,2), Fraction(1,3), Fraction(1,1)]:
    b2 = sp.simplify(B2.subs(k,sp.Rational(val.numerator,val.denominator)))
    deg = sp.simplify(Broot.subs(k,sp.Rational(val.numerator,val.denominator)))
    print(f"kappa={val}: B^2={b2}, B.E0={deg}, quotient volume/eps^2={b2/2}")

# Manifest exact equality cases for generic volume and quarter coefficient.
print("volume equality with F4 generic family iff", sp.solve(sp.Eq(vol,8),k))
print("quarter/root coefficient equality (1+k*eps)/2=(1+eps)/2 iff", sp.solve(sp.Eq(1+k*eps,1+eps),k))
print("hand check k=1/2: (R,E0).B =", list(G*sp.Matrix([1,sp.Rational(1,2)])))
print("ALL EXACT CHECKS PASS")
