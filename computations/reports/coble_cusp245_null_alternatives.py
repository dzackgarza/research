import sympy as sp

x, y, u = sp.symbols('x y u')
F1 = x**2 + (1 + x**4) * (y**2 + 1)
assert sp.solve([F1, sp.diff(F1, x), sp.diff(F1, y)], [x, y], dict=True) == []
assert F1.subs({x: 0, y: 0}) == 1
assert sp.simplify(F1.subs({x: sp.sqrt(-sp.Rational(1, 2)), y: 0})) == sp.Rational(3, 4)
F0 = x**2 + (1 + x**4) * y**2
assert sp.solve([F0, sp.diff(F0, x), sp.diff(F0, y)], [x, y], dict=True) == [{x: 0, y: 0}]
F1u = u**2 + (1 + u**4) * (y**2 + 1)
assert sp.solve([F1u, sp.diff(F1u, u), sp.diff(F1u, y)], [u, y], dict=True) == []
F0u = u**2 + (1 + u**4) * y**2
assert sp.solve([F0u, sp.diff(F0u, u), sp.diff(F0u, y)], [u, y], dict=True) == [{u: 0, y: 0}]
assert sp.hessian(F0, (x, y)).subs({x: 0, y: 0}).det() == 4
assert sp.hessian(F0u, (u, y)).subs({u: 0, y: 0}).det() == 4
assert sp.discriminant(x**4 + 1, x) == 256
assert sp.expand(F1 - F0) == 1 + x**4
s, f = sp.Matrix([1, 0]), sp.Matrix([0, 1])
J = sp.Matrix([[0, 1], [1, 0]])
A = s + 2 * f
B = 2 * A
C = s
assert (A.T * J * A)[0] == 4
assert (B.T * J * B)[0] == 16
assert (B.T * J * C)[0] == 4
assert 2 * (A.T * J * A)[0] == 8
M = sp.Matrix([
    [4, 2, 2, 4],
    [2, -2, 0, 0],
    [2, 0, -2, 0],
    [4, 0, 0, 0],
])
hat_R, C1, C2, E = [sp.eye(4).col(i) for i in range(4)]
D = hat_R + C1 + C2
assert (D.T * M * D)[0] == 8
assert (D.T * M * E)[0] == 4
assert (hat_R.T * M * hat_R)[0] == 4
assert (C1.T * M * C1)[0] == -2
assert (C2.T * M * C2)[0] == -2
assert (C1.T * M * C2)[0] == 0
assert (E.T * M * E)[0] == 0
assert (D.T * M * C1)[0] == 0
assert (D.T * M * C2)[0] == 0
print('B_t: B_1 is smooth on the displayed affine chart; B_0 has one displayed A_1 node on each of the two symmetric charts.')
print('Class checks: A^2=4, B^2=16, B.C=4; ramification R^2=8, R.E=4, E^2=0.')
print('2A1 matrix (hat R,C1,C2,E):')
print(M)
print('A-degrees =', tuple((D.T * M * v)[0] for v in [hat_R, C1, C2, E]))
print('All exact finite assertions passed.')
