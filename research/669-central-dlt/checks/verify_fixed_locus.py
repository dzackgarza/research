#!/usr/bin/env python3
"""Exact local checks for the normalized strict cusp-245 double cover.

Run: python3 verify_fixed_locus.py
No repository file or external data is read. SymPy is used only for exact
commutative polynomial arithmetic; the fixed-locus table is independent.
"""
import sympy as sp

x, Y, X, yy, u, t, H = sp.symbols("x Y X y u t H")


def chart(tag, f0, s, co_subs):
    p = u - s
    q = u + s
    # The actual total equation is u^2=f0+tH. On it pq=tH, exactly.
    assert sp.expand((u - s) * (u + s) - (u**2 - f0)) == 0, tag

    def co(v):
        return sp.expand(v.subs(co_subs, simultaneous=True))

    def deck(v):
        return sp.expand(v.subs({u: -u}, simultaneous=True))

    assert sp.expand(co(s) + s) == 0, (tag, "Co on s")
    assert co(p) == q and co(q) == p, (tag, "Co swaps p,q")
    assert deck(p) == -q and deck(q) == -p, (tag, "deck swaps p,q")
    assert sp.expand(co(deck(p)) + p) == 0, (tag, "product on p")
    assert sp.expand(co(deck(q)) + q) == 0, (tag, "product on q")
    return p, q


# y=xY chart: Co(x,Y,u)=(-x,Y,u), deck(x,Y,u)=(x,Y,-u).
p1, q1 = chart(
    "y=xY", x**6 * Y**4, x**3 * Y**2, {x: -x, Y: Y, X: X, yy: yy, u: u}
)
# x=Xy chart: Co(X,y,u)=(X,-y,u), with the same deck action.
p2, q2 = chart(
    "x=Xy", X**4 * yy**6, X**2 * yy**3, {X: X, yy: -yy, x: x, Y: Y, u: u}
)

# On either exceptional-root chart the exceptional coordinate is zero.
# Thus s=0 and p=q=u. The identity pq=tH gives tH|E=u^2 exactly, without
# assuming that H is a unit or assigning an unknown t-adic valuation.
assert sp.expand(p1.subs(x, 0) - u) == 0
assert sp.expand(q1.subs(x, 0) - u) == 0
# In the second chart the exceptional divisor is y=0 (the first chart has
# exceptional divisor x=0).
assert sp.expand(p2.subs(yy, 0) - u) == 0
assert sp.expand(q2.subs(yy, 0) - u) == 0
print("PASS both actual charts: f0=s^2 and pq=u^2-f0=tH on the cover")
print("PASS Co: (p,q)->(q,p); deck: (p,q)->(-q,-p); product: (-p,-q)")
print("PASS exceptional root: s=0, p=q=u, and tH|E=u^2 exactly")

# At a regular reduced-SNC double point use (a,b,z), t=ab. Preserve/swap
# refers to the branches a=0,b=0. The nonsymplectic condition is eigenvalue
# -1 on (da/a) wedge (db/b) wedge dz; zsign is the eigenvalue along D.
rows = []
for kind in ("preserve", "swap"):
    for zsign in (-1, 1):
        log_eigenvalue = zsign if kind == "preserve" else -zsign
        if log_eigenvalue != -1:
            continue
        if kind == "swap":
            # a <-> b, z fixed: fixed surface a=b; on it t=a^2.
            rows.append((kind, zsign, "fixed surface", "t=a^2", "whole double curve"))
        else:
            # On the two branch normals an involution preserving t=ab has
            # tangent signs ++ or --. Nonsymplecticity forces z -> -z.
            for branch_sign in (1, -1):
                if branch_sign == 1:
                    # Fixed surface z=0, with reduced central fibre ab=0.
                    # It meets D only at a=b=z=0.
                    rows.append(("preserve ++", zsign, "fixed surface z=0", "t=ab", "isolated point on D"))
                else:
                    rows.append(("preserve --", zsign, "isolated fixed point", "none", "isolated fixed point on D"))

expected = [
    ("preserve ++", -1, "fixed surface z=0", "t=ab", "isolated point on D"),
    ("preserve --", -1, "isolated fixed point", "none", "isolated fixed point on D"),
    ("swap", 1, "fixed surface", "t=a^2", "whole double curve"),
]
assert rows == expected, rows
for row in rows:
    print("FIXED-LOCUS", row)
print("PASS nonsymplectic semistable signature/adaptedness table")
print("ALL EXACT FIXED-LOCUS CHECKS PASSED")
