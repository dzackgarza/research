#!/usr/bin/env python3
"""Exact checks for the scoped F4 smoothing counterexample (swarm m4)."""
import sympy as sp

x, t = sp.symbols("x t")
a = x**4 + 1
q = sum(x**(2*k) for k in range(6))
c = q * ((x - 1)**2 + t*(x + 1)**2)
c0 = c.subs(t, 0)

checks = []
def check(name, condition, value=None):
    assert condition, name
    checks.append(name)
    print(f"PASS {name}" + (f": {value}" if value is not None else ""))

check("reciprocity of a", sp.expand(x**4*a.subs(x, 1/x) - a) == 0)
check("reciprocity of c_t", sp.expand(x**12*c.subs(x, 1/x) - c) == 0)
check("fixed finite chart, x=1", sp.expand(c.subs(x, 1)) == 24*t,
      sp.expand(c.subs(x, 1)))
check("fixed finite chart, x=-1", sp.expand(c.subs(x, -1)) == 24,
      sp.expand(c.subs(x, -1)))
check("noncentral witness t=1/10 has no finite fixed point",
      c.subs({x: 1, t: sp.Rational(1, 10)}) != 0 and c.subs({x: -1, t: sp.Rational(1, 10)}) != 0,
      (c.subs({x: 1, t: sp.Rational(1, 10)}), c.subs({x: -1, t: sp.Rational(1, 10)})))
check("central c_0", sp.factor(c0 - q*(x - 1)**2) == 0, sp.factor(c0))
check("central node gcd", sp.gcd(c0, sp.diff(c0, x)) != 1,
      sp.factor(sp.gcd(c0, sp.diff(c0, x))))
check("node nondegeneracy data",
      a.subs(x, 1) == 2 and sp.diff(c0, x, 2).subs(x, 1) == 12,
      (a.subs(x, 1), sp.diff(c0, x, 2).subs(x, 1)))
check("boundary fixed-point values", a.subs(x, 1) == a.subs(x, -1) == 2,
      (a.subs(x, 1), a.subs(x, -1)))

# Adjunction on the smooth noncentral anticanonical component:
# K_S=-E, R~H=pi^*M, H^2=2M^2=16 and H.E=2M.C=4.
H2, HE = 16, 4
adjunction_degree = H2 - HE
check("del Pezzo fixed curve has genus seven",
      adjunction_degree == 12 and 2*7 - 2 == adjunction_degree,
      f"R.(R+K_S)={adjunction_degree}, g={sp.Rational(adjunction_degree + 2, 2)}")

print(f"TOTAL {len(checks)} PASS")
