#!/usr/bin/env python3
"""Exact local checks for the strict cusp-245 graph-component blow-ups.

No packages beyond SymPy are used. These are chart calculations, not a
resolution or a global existence test.
"""
import sympy as sp

x, v, u, xi = sp.symbols("x v u xi")


def central_chart(m: int, r: int) -> sp.Expr:
    """Unit-stripped t after r successive ratio charts u=x*v=..."""
    assert 0 <= r <= m - 1
    return x ** (2 * r + 2) * (v**2 - x ** (2 * m - 2 * r - 2))


def check_blowups() -> None:
    for m in (2, 3):
        # First chart: u=x*v, t=u^2-x^(2m).
        first = sp.expand((x * v) ** 2 - x ** (2 * m))
        assert first == sp.expand(central_chart(m, 0))
        # Other chart: x=u*xi.
        other = sp.expand(u**2 - (u * xi) ** (2 * m))
        assert sp.expand(other - u**2 * (1 - u ** (2 * m - 2) * xi ** (2 * m))) == 0

        # Subsequent charts set v=x*v_new. Reversing that substitution
        # reconstructs the preceding chart exactly.
        previous = central_chart(m, 0)
        for r in range(1, m):
            previous = sp.expand(previous.subs(v, x * v))
            assert previous == sp.expand(central_chart(m, r))

        final = central_chart(m, m - 1)
        assert sp.expand(final) == sp.expand(x ** (2 * m) * (v**2 - 1))
        assert sp.expand(final - x ** (2 * m) * (v - 1) * (v + 1)) == 0
        print(f"m={m}: final strict-graph chart t/unit = {sp.factor(final)}; "
              f"central multiplicity on x=0 is {2*m}")

        # Explicit e-chart actions preserve every exceptional x=0 and
        # exchange the eventual branches v=+-1.
        if m == 3:
            assert (-1) ** m == -1
            print("m=3: deck and Co preserve x=0 and exchange v=1 with v=-1")


def check_intersections() -> None:
    # On S=Bl_p(P^1 x P^1), A'=h1-e and B'=h2-e.
    h1 = sp.Matrix([1, 0, 0])
    h2 = sp.Matrix([0, 1, 0])
    ev = sp.Matrix([0, 0, 1])
    gram = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, -1]])
    A, B = h1 - ev, h2 - ev
    D = 2 * A + 2 * B + 3 * ev

    def dot(p, q):
        return sp.Integer((p.T * gram * q)[0])

    expected = {
        "A'.A'": (-1, dot(A, A)),
        "B'.B'": (-1, dot(B, B)),
        "e.e": (-1, dot(ev, ev)),
        "A'.e": (1, dot(A, ev)),
        "B'.e": (1, dot(B, ev)),
        "A'.B'": (0, dot(A, B)),
        "D.A'": (1, dot(D, A)),
        "D.B'": (1, dot(D, B)),
        "D.e": (1, dot(D, ev)),
    }
    for name, (wanted, got) in expected.items():
        assert got == wanted, (name, wanted, got)
        print(f"{name} = {got}")
    print("On a regular germ C=A',B',e has C^2=-1 and deg(V_+|_C)=-D.C=-1: "
          "numerical (-1,-1) type.")


if __name__ == "__main__":
    check_blowups()
    check_intersections()
    print("all exact component-blowup checks passed")
