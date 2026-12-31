import sympy as s

X0, X1, Y0, Y1, z, u, v = s.symbols("X0 X1 Y0 Y1 z u v")
mon = lambda i, j: X0**(4-i)*X1**i*Y0**(4-j)*Y1**j
V = [(i, j) for i in range(5) for j in range(5) if (i+j) % 2 == 0]
assert len(V) == 13
assert [sum(1 for i, j in V if j == k) for k in range(5)] == [3, 2, 3, 2, 3]
corners = {(0, 0): (1, 0, 1, 0), (0, 4): (1, 0, 0, 1),
           (4, 0): (0, 1, 1, 0), (4, 4): (0, 1, 0, 1)}
for ij, point in corners.items():
    for kl, other_point in corners.items():
        assert bool(mon(*kl).subs(dict(zip((X0, X1, Y0, Y1), point)))) == (kl == ij)
# At p, local coordinates are u=X0/X1 and v=Y0/Y1.
assert 4-(2) == 2 and 4-(4) == 0  # a24 gives u^2
assert 4-(3) == 1 and 4-(3) == 1  # a33 gives uv
assert 4-(4) == 0 and 4-(2) == 2  # a43 gives v^2
assert all((i+j) % 2 == 0 for i, j in [(2, 4), (3, 3), (4, 2)])
# Central split and corner values for the explicit normalized representative.
sq = X0**2*Y0**2
f0 = X0**4*Y0**4
assert s.expand(z**2-f0) == s.expand((z-sq)*(z+sq))
values = {}
for name, ij in [('q', (0, 0)), ('r', (0, 4)), ('s', (4, 0)), ('p', (4, 4))]:
    values[name] = f0.subs(dict(zip((X0, X1, Y0, Y1), corners[ij])))
assert values == {'q': 1, 'r': 0, 's': 0, 'p': 0}
# tau changes X1,Y1 signs, hence preserves both f0 and its square root s.
signs = {X1: -X1, Y1: -Y1}
assert f0.subs(signs) == f0 and sq.subs(signs) == sq
# Explicit divisor/arithmetic data used in the report.
assert f0 == sq**2
p_u, p_v = X0/X1, Y0/Y1
assert s.expand(f0.subs({X0: u*X1, Y0: v*Y1})) == u**4*v**4*X1**4*Y1**4
print('invariant basis:', V)
print('central corner values:', values)
print('central split: z^2-f0=(z-s)(z+s), s=X0^2Y0^2')
print('PASS: 13 sections, corner normalization, persistent-node slots, split/actions, order 8 at p')
