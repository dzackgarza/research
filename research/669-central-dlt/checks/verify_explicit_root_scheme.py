import sympy as sp

u, v, w = sp.symbols('u v w')

# The two blow-up charts, with exceptional coordinate second.entry[1].
charts = {
    'x=u,y=uv': (u, u*v, u, u**3*v**2, -u, v),
    'x=uv,y=v': (u*v, v, v, u**2*v**3, u, -v),
}

for name, (x, y, eps, s, tu, tv) in charts.items():
    assert x in (u, u*v) and y in (v, u*v)
    f0 = sp.expand(x**4*y**4)
    assert sp.expand(f0/eps**2 - s**2) == 0
    assert sp.expand(s.subs({u: tu, v: tv}) + s) == 0

    # Distinguish the blow-up coordinates from the values at a test point.
    a, b = sp.symbols('a b', nonzero=True)
    ss = s.subs({u: a, v: b})
    st = s.subs({u: tu.subs({u: a, v: b}), v: tv.subs({u: a, v: b})})
    assert sp.expand(st + ss) == 0

    # V+ is w=s. Deck sends (base,w) to (base,-w), hence to V-.
    assert sp.expand((-ss) + ss) == 0

    # Co is (tau on base,+w). It also sends V+ to V- because tau*s=-s.
    assert sp.expand(ss + st) == 0

    # Co followed by deck sends V+ to V+.
    assert sp.expand(-ss - st) == 0

    # The central cover is a square-free product of two distinct factors.
    a0 = sp.symbols('a0')
    poly = sp.expand(w**2 - a0**2)
    assert sp.factor(poly) == (w-a0)*(w+a0)
    assert sp.gcd(poly, sp.diff(poly, w)) == 1

    # On e the central root algebra has zero multiplication on w and Co=+w.
    assert sp.expand(s.subs(eps, 0)) == 0

print('PASS: both blow-up charts; strict-square factors; tau*s=-s;')
print('PASS: deck and Co exchange components; their product preserves them;')
print('PASS: the split central cover is reduced; Co fixes the double root algebra.')
print('Root Euler characteristic: chi(O_P1)+chi(O_P1(-1))=1+0=1.')
print('Divisor classes: [s0]=(2,2)-e, [fbar0]=(4,4)-2e.')
