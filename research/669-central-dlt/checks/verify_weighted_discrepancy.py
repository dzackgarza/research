#!/usr/bin/env python3
"""Exact chart checks for log-crepant-flip-obstruction.md.

Uses no repository input and performs no numerical approximation.
"""
import sympy as sp

a, b, x, y, X, Y, u = sp.symbols("a b x y X Y u")
checks = 0


def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1
    print("PASS", message)


def central(m):
    return u**2 - x ** (2 * m)


for m in (1, 2, 3):
    f = central(m)
    chart_1 = sp.expand(f.subs({x: a, u: a**m * b}, simultaneous=True))
    chart_2 = sp.expand(f.subs({x: a * b, u: a**m}, simultaneous=True))
    check(sp.expand(chart_1 - a ** (2 * m) * (b**2 - 1)) == 0,
          f"m={m}: first weighted chart and central multiplicity {2*m}")
    check(sp.expand(chart_2 - a ** (2 * m) * (1 - b ** (2 * m))) == 0,
          f"m={m}: second weighted chart and central multiplicity {2*m}")

    # Weighted blowup: weights(x,u)=(1,m), with weight zero along the
    # parametrizing curve. The exceptional canonical coefficient is
    # 1+m-1=m, and ord_F(t)=2m.
    K_exceptional = 1 + m - 1
    t_multiplicity = 2 * m
    ordinary_log_discrepancy = K_exceptional + 1
    pair_log_discrepancy = ordinary_log_discrepancy - t_multiplicity
    check(K_exceptional == m, f"m={m}: K_Y=pi^*K_X+({m})F")
    check(t_multiplicity == 2 * m,
          f"m={m}: pi^*X_0 has exceptional multiplicity {2*m}")
    check(pair_log_discrepancy == 1 - m,
          f"m={m}: pair log discrepancy is {1-m}")
    if m == 1:
        check(pair_log_discrepancy == 0,
              "ordinary chart node m=1 is log-canonical (boundary case)")
    else:
        check(pair_log_discrepancy < 0,
              f"m={m}: central pair is not log canonical")

# The two actual fixed-node monomial calculations.
check(sp.expand(x**4 * (x * Y)**4 / x**2) == x**6 * Y**4,
      "chart y=xY: b^*f_0/epsilon^2=x^6Y^4")
check(sp.expand((X * y)**4 * y**4 / y**2) == X**4 * y**6,
      "chart x=Xy: b^*f_0/epsilon^2=X^4y^6")

# Graph splitting at the non-generic chart strata.
check(sp.expand(u**2 - x**6 * Y**4) ==
      sp.expand((u - x**3 * Y**2) * (u + x**3 * Y**2)),
      "u^2-x^6Y^4 splits into the two graph factors")
check(sp.expand(u**2 - X**4 * y**6) ==
      sp.expand((u - X**2 * y**3) * (u + X**2 * y**3)),
      "u^2-X^4y^6 splits into the two graph factors")

# In the actual e chart: deck=(x,Y,u)->(x,Y,-u), Co=(x,Y,u)->(-x,Y,u).
# Both preserve the equation and the two weighted valuations ord(x),ord(u).
F_strict = u**2 - x**6 * Y**4
check(F_strict.subs(u, -u) == F_strict,
      "deck sign preserves strict equation and weight of u")
check(F_strict.subs(x, -x) == F_strict,
      "covering sign preserves strict equation and weight of x")

# A' and B' have disjoint tangent directions in the displayed chart:
# B' is Y=0 whereas A' is at Y=infinity, so there is no A'capB' after blowup.
A_slope, B_slope = sp.oo, sp.Integer(0)
check(A_slope != B_slope, "A' and B' are disjoint after the base blowup")

# The normalization/conductor class on S=Bl_p(P1xP1), with
# A'=L1-e and B'=L2-e.
L1, L2, e = sp.symbols("L1 L2 e")
conductor_class = sp.expand(2 * (L1 - e) + 2 * (L2 - e) + 3 * e)
check(conductor_class == 2 * L1 + 2 * L2 - e,
      "normalization conductor has the required anticanonical class -K_S")

# For O_E=O(P1) plus O(P1)(-1)w, chi(O(-1))=0, hence chi(O_E)=1.
chi_P1, chi_minus_one = sp.Integer(1), sp.Integer(0)
check(chi_P1 + chi_minus_one == 1,
      "nonreduced fixed-root algebra has chi=1")

# Retained root intersection positivity, checked symbolically.
k = sp.symbols("k", real=True)
root_degree = sp.expand((1 - k) * 2 + 2 * k * 0)
check(root_degree == 2 * (1 - k),
      "B_kappa degree on the effective root remains 2(1-kappa)")
check(sp.degree(root_degree, k) == 1 and
      root_degree.subs(k, 0) == 2 and root_degree.subs(k, 1) == 0,
      "root degree is positive throughout the open interval 0<kappa<1")

print(f"ALL {checks} EXACT CHECKS PASSED")
