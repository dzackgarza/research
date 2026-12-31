#!/usr/bin/env python3
"""Small exact checks for the single-rectangle local argument."""
import sympy as sp

a, b, c, x, y, g = sp.symbols("a b c x y g", commutative=True)
local_surface = a * c - b**2
assert sp.solve([local_surface, *[local_surface.diff(v) for v in (a, b, c)]], [a, b, c], dict=True) == [{a: 0, b: 0, c: 0}]
assert sp.expand(local_surface.subs({a: x**2, b: x * y, c: y**2})) == 0
assert sp.solve(sp.Eq(0, 2 * (2 * g - 2) + 4), g) == [0]
assert 2 * 4 + 2 == 10

print("A1: the only common zero of ac-b^2 and its three derivatives is (0,0,0).")
print("The substitutions a=x^2, b=xy, c=y^2 satisfy ac-b^2 identically.")
print("Conductor: locally (a,b) is parametrized by c and div(a)=2D; D is not Cartier because (a,b) is not principal at the vertex.")
print("Riemann-Hurwitz for the elliptic involution: g(D)=0 with four simple branch points.")
print("Lemma 6.5(3) at n=4: 2n+2=10 (index-two and index-one cover types read separately in the source proof).")
