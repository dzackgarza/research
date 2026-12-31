"""Exact checks for the normalized one-node atlas (sympy, no floating point)."""
import sympy as sp

x, y, t = sp.symbols("x y t")
I = sp.I
roots = (sp.Integer(1), sp.Integer(-1), I, -I)
one = ("D", sp.Integer(1), sp.Integer(1))
tau = ("D", sp.Integer(-1), sp.Integer(-1))


def act(poly, g):
    kind, a, b = g
    if kind == "D":
        return sp.expand(poly.subs({x: a*x, y: b*y}, simultaneous=True))
    return sp.expand(poly.subs({x: a*y, y: b*x}, simultaneous=True))


def compose(g, h):
    """gh: first h, then g."""
    a, s, u = g
    b, v, w = h
    if a == "D" and b == "D":
        ans = ("D", s*v, u*w)
    elif a == "D" and b == "E":
        ans = ("E", s*v, u*w)
    elif a == "E" and b == "D":
        ans = ("E", s*w, u*v)
    else:
        ans = ("D", s*w, u*v)
    return (ans[0], sp.simplify(ans[1]), sp.simplify(ans[2]))


def inverse(g):
    ans = [h for h in P if compose(g, h) == one and compose(h, g) == one]
    assert len(ans) == 1
    return ans[0]


def order(g):
    h, n = one, 0
    while True:
        h, n = compose(g, h), n + 1
        if h == one:
            return n
        assert n < 8


def determinant(g):
    kind, a, b = g
    return a*b if kind == "D" else -a*b


def name(g):
    kind, a, b = g
    return f"{kind}({a},{b})"


def stabilizer(poly):
    return [g for g in P if sp.expand(act(poly, g) - poly) == 0]


def square_one(group):
    return [g for g in group if compose(g, g) == one]


def orbits(group, labels):
    unseen = set(labels)
    ans = []
    while unseen:
        g = min(unseen, key=name)
        orbit = {compose(compose(r, g), inverse(r)) for r in group}
        centralizer = [r for r in group if compose(compose(r, g), inverse(r)) == g]
        ans.append((g, orbit, centralizer))
        unseen -= orbit
    return ans


P = [(k, a, b) for k in ("D", "E") for a in roots for b in roots]
assert len(P) == 32
assert all(compose(tau, g) == compose(g, tau) for g in P)
assert all(compose(g, inverse(g)) == one for g in P)
for g in P:
    for h in P:
        for k in P:
            assert compose(compose(g, h), k) == compose(g, compose(h, k))

f0 = x**2 + y**2 + x**4 + y**4 + x**4*y**4
ft = f0 + t*x*y
S0 = stabilizer(f0)
A0 = square_one(S0)
print("|P| =", len(P), "; |Stab(f0)| =", len(S0), "; square-one =", len(A0))
print("Stab(f0):", [name(g) for g in S0])
print("Enhancements excluding iota:", len(A0) - 1)
print("Element orders in Stab(f0):", sorted(order(g) for g in S0))
for g, orbit, centralizer in orbits(S0, [g for g in A0 if g != tau]):
    print("orbit", name(g), "size", len(orbit), "; |C_P| =", len(centralizer),
          "; |enhanced Aut| =", 2*len(centralizer))

Sline = [g for g in P if all(c == 0 for c in sp.Poly(sp.expand(act(ft, g)-ft), x, y, t).coeffs())]
print("Whole-line stabilizer:", [name(g) for g in Sline])
print("Whole-line enhancements excluding iota:", len(square_one(Sline))-1)
for value in (1, -1, 2, sp.Rational(1, 3)):
    Sv = stabilizer(ft.subs(t, value))
    assert {name(g) for g in Sv} == {name(g) for g in Sline}
    assert len(square_one(Sv)) == 4

print("Equalizers on the t-line for labels occurring at 0 or generically:")
for g in square_one(P):
    if g in S0 or g in Sline:
        difference = sp.expand(act(ft, g) - ft)
        print(name(g), ": (", difference, "), det =", determinant(g))

# Independent-sign equalizers are exactly (2t) = (t), since 2 is invertible.
a = ("D", sp.Integer(-1), sp.Integer(1))
b = ("D", sp.Integer(1), sp.Integer(-1))
assert sp.expand(act(ft, a)-ft) == -2*t*x*y
assert sp.expand(act(ft, b)-ft) == -2*t*x*y
print("All exact assertions passed.")
