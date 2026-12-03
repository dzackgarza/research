#!/usr/bin/env python3
"""Exact checks for the scoped F4-family smoothing/fixed-root obstruction."""
import sympy as sp

x, t, w, z = sp.symbols("x t w z")
a = x**4 + 1
q = sum(x**(2*k) for k in range(6))
r = (x - 1)**2 + t*(x + 1)**2
c = sp.expand(q*r)
F = z**2 - a*w**2 - c

print("1. Reciprocity and covariance of the displayed double cover")
assert sp.expand(x**4*a.subs(x, 1/x) - a) == 0
assert sp.expand(x**12*c.subs(x, 1/x) - c) == 0
Fs = F.subs({x: 1/x, w: -w/x**4, z: -z/x**6}, simultaneous=True)
assert sp.expand(x**12*Fs - F) == 0
print("x^4*a(1/x)-a =", sp.expand(x**4*a.subs(x, 1/x)-a))
print("x^12*c_t(1/x)-c_t =", sp.expand(x**12*c.subs(x, 1/x)-c))
print("x^12*F(sigma(x,w,z))-F =", sp.expand(x**12*Fs-F))

print("\n2. Sigma and delta*sigma fixed-point equations for t != 0")
vals = {e: sp.factor(c.subs(x, e)) for e in (1, -1)}
print("c_t(1) =", vals[1], "; c_t(-1) =", vals[-1])
assert vals[1] == 24*t and vals[-1] == 24
print("a(1) =", a.subs(x, 1), "; a(-1) =", a.subs(x, -1))
print("sigma off E: w=z=0, so c_t(+/-1) must vanish: impossible for t != 0.")
print("sigma on E: s^2=a(+/-1)=2, giving two points over each of x=+/-1.")
print("delta*sigma off E: w=0 and z^2=c_t(+/-1), giving four points for t != 0.")
print("delta*sigma on E would require s=-s and s^2=2, impossible.")

print("\n3. Smoothness for all sufficiently small t != 0 and a noncentral witness")
res_qr = sp.factor(sp.resultant(q, r, x))
res_ac = sp.factor(sp.resultant(a, c, x))
print("Res(q,r_t) =", res_qr)
print("Res(a,c_t) =", res_ac)
print("gcd(q,q') =", sp.gcd(q, sp.diff(q, x), x))
assert sp.gcd(q, sp.diff(q, x), x) == 1
assert res_qr.subs(t, 0) == 36 and res_ac.subs(t, 0) == 16
assert res_qr == 4*(t-3)**2*(t-1)**2*(3*t-1)**2*(t**2-14*t+1)**2
assert res_ac == 16*(t**2-6*t+1)**2
cw = sp.expand(c.subs(t, sp.Rational(1, 10)))
print("t=1/10: gcd(a,c_t) =", sp.gcd(a, cw, x))
print("t=1/10: gcd(c_t,c_t') =", sp.gcd(cw, sp.diff(cw, x), x))
assert sp.gcd(a, cw, x) == 1
assert sp.gcd(cw, sp.diff(cw, x), x) == 1
c0 = sp.expand(c.subs(t, 0))
g0 = sp.gcd(c0, sp.diff(c0, x), x)
print("t=0: gcd(c_0,c_0') =", g0)
assert sp.expand(sp.primitive(g0)[1] - (x-1)) == 0
print("discriminant_x((x-1)^2+t(x+1)^2) =", sp.discriminant(r, x))
assert sp.discriminant(r, x) == -16*t
assert sp.gcd(a, c0, x) == 1
print("t=0: gcd(a,c_0) =", sp.gcd(a, c0, x))

print("\n4. Adjunction arithmetic for the delta-fixed ramification curve")
# On F4: C^2=-4, C.F=1, F^2=0; M=C+6F and B=2M.
C2, CF, F2 = -4, 1, 0
M2 = C2 + 12*CF + 36*F2
MC = C2 + 6*CF
R2 = 2*M2                 # R=pi^*M and deg(pi)=2
RE = 2*MC                 # E=pi^*C
K_R_degree = R2-RE         # K_S=-E; R is smooth for t != 0
genus_num, genus_den = sp.fraction(sp.Rational(K_R_degree+2, 2))
assert (M2, MC, R2, RE, K_R_degree, genus_num) == (8, 2, 16, 4, 12, 7)
print("M^2 =", M2, "; M.C =", MC)
print("R^2 =", R2, "; R.E =", RE)
print("2g(R)-2 = R^2+K_S.R =", K_R_degree, "; hence g(R) =", genus_num)
print("The two delta-fixed ruling fibres on P1xP1 have square 0.")

print("\nALL EXACT CHECKS PASSED")
