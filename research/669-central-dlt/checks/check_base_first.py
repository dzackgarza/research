#!/usr/bin/env python3
"""Exact checks for the base-first ordinary-blow-up obstruction.

Run: PYTHONDONTWRITEBYTECODE=1 python3 check_base_first.py
Only SymPy is used. The calculations are local; no global model is asserted.
"""
import sympy as s

x, y, t, T, v, U, H, c = s.symbols("x y t T v U H c")


def factor_rank(polynomial, variables, factors):
    products = s.expand(s.prod(factors))
    assert s.expand(polynomial - products) == 0
    matrix = s.Matrix([[s.diff(f, z) for z in variables] for f in factors])
    return matrix, matrix.rank()


def main():
    # The residual term t*P is arbitrary. On the strict transform T=0
    # after t=x*T, dividing the branch section by x^2 leaves exactly the
    # central monomial divided by x^2. No unit assumption on P is needed.
    P = 1 + x + y + t + x*t + y*t**2 + x**3*t**2
    for m in (2, 3):
        f = x**(2*m)*U + t*P
        pulled = s.expand(f.subs(t, x*T))
        on_strict = s.expand((pulled / x**2).subs(T, 0))
        expected = x**(2*m-2)*U
        assert on_strict == expected
        print(f"m={m}: (b^*f/x^2)|_(T=0) = {on_strict}")

    # Solve the regular cover equation v^2=x^(2m-2)U+T H for T.
    for m in (2, 3):
        a = 2*m-2
        branch = x**a*U + T*H
        T_solved = (v**2 - x**a*U)/H
        assert s.simplify((v**2 - branch.subs(T, T_solved))) == 0
        central = s.factor(x*T_solved)
        print(f"m={m}: regular transformed chart t = {central}")
        if m == 2:
            factors = [x, v-c*x, v+c*x]
            target = s.expand(x*(v**2-c**2*x**2))
            matrix, rank = factor_rank(target, (x, y, v), factors)
            assert rank == 2
            print("m=2 central-factor Jacobian:", matrix, "rank", rank)
        else:
            vp, vm = v-c*x**2, v+c*x**2
            assert s.expand(vp+vm-2*v) == 0
            assert s.expand(vp-vm+2*c*x**2) == 0
            assert s.gcd(vp, vm) == 1
            resultant = s.resultant(vp, vm, v)
            assert resultant == 2*c*x**2
            print("m=3: (V_+)+(V_-)=(v,c*x^2), a nonreduced intersection along x=v=0")

    # Any further base blow-up at D=(x=T=0) makes t vanish twice on E_D.
    a, b = s.symbols('a b')
    chart_1 = (x*T).subs(T, x*b)
    chart_2 = (x*T).subs(x, a*T)
    assert chart_1 == x**2*b
    assert chart_2 == a*T**2
    print("blow-up of D: t=x^2*b in chart 1; t=a*T^2 in chart 2 (multiplicity 2)")

    # Check the suggested f=x^4*y^4+t*x*y chart independently.
    f_example = x**4*y**4 + t*x*y
    fprime = s.cancel(f_example.subs(t, x*T)/x**2)
    assert fprime == x**2*y**4 + T*y
    w = s.symbols('w')
    assert s.expand((y**4*w**2-fprime) - y*(y**3*(w**2-x**2)-T)) == 0
    central_example = s.expand(x*y**3*(w**2-x**2))
    factors = [x, w-x, w+x]
    matrix = s.Matrix([[s.diff(f, z) for z in (x, y, w)] for f in factors])
    assert s.expand(s.prod(factors)*y**3-central_example) == 0
    assert matrix.rank() == 2
    print("f=x^4*y^4+t*x*y: t=x*y^3*(w-x)*(w+x), factor rank=2 along x=w=0")
    print("ALL EXACT CHECKS PASSED: regular base-first charts are not reduced SNC")


if __name__ == '__main__':
    main()
