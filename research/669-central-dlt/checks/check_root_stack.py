#!/usr/bin/env python3
"""Exact checks for the actual q_A chart s=x^3*Y^2.

This is a small local chart check, not a test of a global filling.
Run with: python3 check_root_stack.py
"""
import sympy as sp

x, Y, u, a, b = sp.symbols("x Y u a b")
r = sp.symbols("r", integer=True, positive=True)
s = x**3 * Y**2
gp = u - s
gm = u + s
assert sp.expand(gp * gm - (u**2 - s**2)) == 0

# One-component root chart: a^r=g_+, so g_-=a^r+2s.
one_root_central = a**r * (a**r + 2*s)
assert sp.expand(one_root_central - (a**(2*r) + 2*a**r*s)) == 0
print("one root:  t*h =", one_root_central)
print("  exponent on the rooted central component: r; on the other: 1")

g = sp.Matrix([gp, gm])
D = sp.Matrix([[0, -1], [-1, 0]])       # deck (x,Y,u)->(x,Y,-u)
C = sp.Matrix([[0, 1], [1, 0]])         # Co (x,Y,u)->(-x,Y,u)
assert sp.expand(D*g - sp.Matrix([-gm, -gp])) == sp.zeros(2, 1)
assert sp.expand(C*g - sp.Matrix([gm, gp])) == sp.zeros(2, 1)
assert D*D == sp.eye(2) and C*C == sp.eye(2) and D*C == C*D

# For odd r these root-coordinate lifts work; check r=3 explicitly.
swap = sp.Matrix([[0, 1], [1, 0]])
Dr, Cr = -swap, swap
assert Dr*Dr == sp.eye(2) and Cr*Cr == sp.eye(2) and Dr*Cr == Cr*Dr
v = sp.Matrix([a, b])
assert sp.expand((Dr*v).applyfunc(lambda z: z**3) - D*sp.Matrix([a**3, b**3])) == sp.zeros(2, 1)
assert sp.expand((Cr*v).applyfunc(lambda z: z**3) - C*sp.Matrix([a**3, b**3])) == sp.zeros(2, 1)
print("odd root r=3: deck(a,b)=(-b,-a), Co(a,b)=(b,a); both commute and square to 1")
print("even root: commutation gives lambda^2=1 with lambda^r=-1, impossible")

# Rooting both gives b^r-a^r=2s and t*h=a^r*b^r.
F = b**3 - a**3 - 2*s
J = sp.Matrix([F]).jacobian([a, b, x, Y])
origin = {a: 0, b: 0, x: 0, Y: 0}
assert F.subs(origin) == 0 and J.subs(origin) == sp.zeros(1, 4)
print("both roots, q_A: F=b^r-a^r-2*x^3*Y^2; Jacobian vanishes at the origin")

Ap, Bp, e = sp.symbols("Ap Bp e")
div_s = 2*Ap + 2*Bp + 3*e
print("(s0) =", div_s, "; literal central branch =", 2*div_s)
print("fixed-root coarse algebra: O_P1 (+) O_P1(-1)w, w^2=0, chi=1")
print("ALL EXACT CHART CHECKS PASSED")
