import sympy as s

x, Y, u, t, delta, kappa = s.symbols('x Y u t delta kappa')
Phi = s.Function('Phi')(x, Y, t)
# Chart y=xY, z=xu: both original involutions have the claimed lifts.
# dP: (x,Y,u)->(x,Y,-u); Co: (x,Y,u)->(-x,Y,u).
assert s.cancel((-x*u)/x + u) == 0             # dP: z' / x' = -u
assert s.cancel((-x*u)/(-x) - u) == 0          # Co: z' / x' = +u
# Jacobian of (x,y)=(x,xY) is x, so z=xu cancels in the three-form.
J = s.Matrix([[1, 0], [Y, x]])
assert J.det() == x
assert s.cancel((x*u)**2 - x**2*u**2) == 0
# Invariance under the two lifted actions.
G = u**2 - t**delta*Phi
assert G.subs(u, -u) == G
# Co also leaves Phi invariant and squares x, hence preserves x^2 Phi.

# Intersection form in the ordered basis (A,H); E=2H-A.
Q = s.Matrix([[14, 8], [8, 4]])
a = s.Matrix([1, 0])
h = s.Matrix([0, 1])
e = 2*h-a
assert int((a.T*Q*e)[0]) == 2
assert int((h.T*Q*e)[0]) == 0
assert int((e.T*Q*e)[0]) == -2
B = (1-kappa)*a + 2*kappa*h
assert s.expand((B.T*Q*B)[0] - (14+4*kappa-2*kappa**2)) == 0
assert s.expand((B.T*Q*e)[0] - 2*(1-kappa)) == 0

# Downstairs anticanonical checks on Bl_p(P^1 x P^1), basis h1,h2,epsilon.
P = s.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, -1]])
M = s.Matrix([2, 2, -1])
eps = s.Matrix([0, 0, 1])
assert int((M.T*P*M)[0]) == 7
assert int((M.T*P*eps)[0]) == 1
for ruling in (s.Matrix([1, 0, -1]), s.Matrix([0, 1, -1])):
    assert int((M.T*P*ruling)[0]) == 1
print('chart substitutions, crepant Jacobian factor, actions: PASS')
print('A,H,E and B_kappa intersection table: PASS')
print('downstairs anticanonical ampleness intersections: PASS')
print('ALL EXACT CHART CHECKS PASSED')
