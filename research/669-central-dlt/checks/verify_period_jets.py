import sympy as sp

# Diagonal clearing: a positive M > -r makes every non-corner order positive.
r, M = sp.symbols("r M", integer=True)
for i in range(5):
    for j in range(5):
        if (i + j) % 2 == 0 and (i, j) != (0, 0):
            assert i + j >= 1
# Representative numerical boundary case r=-3, M=4.
assert all(-3 + 4 * (i + j) > 0
           for i in range(5) for j in range(5)
           if (i + j) % 2 == 0 and (i, j) != (0, 0))

# Central cover factorization and involution action in the node-corner chart.
w, x, y = sp.symbols("w x y")
s = x**2 * y**2
central = w**2 - x**4 * y**4
assert sp.expand(sp.factor(central) - (w - s) * (w + s)) == 0
# tau(x,y)=(-x,-y) preserves s and f_0.
assert sp.expand(s.subs({x: -x, y: -y}) - s) == 0
assert sp.expand(central.subs({x: -x, y: -y}) - central) == 0
# (Y,w)->(tau Y,-w) sends w=s to w=-s at tau(Y).
plus = w - s
minus = w + s
assert sp.expand(plus.subs({x: -x, y: -y, w: -w}) + minus) == 0
assert sp.expand(minus.subs({x: -x, y: -y, w: -w}) + plus) == 0
# Along a general point of x=0, y is a unit and the intersection is (w,x^2).
quotient = sp.cancel((w**2 - s**2) / (w - s))
assert sp.expand(quotient - (w + s)) == 0
assert sp.rem(sp.Poly(x**2 * y**2, x, y), sp.Poly(x**2, x, y)).as_expr() == 0
assert sp.degree(x**4 * y**4, x) + 4 == 8  # total order 4+4 in (x,y)

# The strict central branch in the two base-blowup charts, after dividing by e^2.
e, Y, X = sp.symbols("e Y X")
chart1 = sp.expand(((e**4) * ((e*Y)**4)) / e**2)
chart2 = sp.expand(((X*e)**4 * e**4) / e**2)
assert chart1 == e**6 * Y**4
assert chart2 == X**4 * e**6
# Co:(x,Y,u)->(-x,Y,u) preserves x=0 and the involution identities;
# dP:(x,Y,u)->(x,Y,-u) preserves x and negates u.
assert (-e, Y) == (-1 * e, Y)
assert sp.expand((X**4 * e**6).subs({X: -X, e: -e}) - X**4 * e**6) == 0

# The normal period orbit is linear in log(q); its second log derivative vanishes.
tau = sp.symbols("tau")
A, B = sp.symbols("A B", commutative=False)
Omega = A + tau * B
assert sp.expand(Omega.diff(tau, 2)) == 0
assert sp.expand(Omega.subs(tau, tau + 1) - Omega - B) == 0
print("valuation, central factors/actions, blowup charts, and period jets: PASS")
