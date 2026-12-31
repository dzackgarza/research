#!/usr/bin/env python3
"""Small exact checks for source-route-cusp245.md; no existence claim."""
import sympy as sp

# In U_1+U_2 with bases (e1,f1),(e2,f2), take delta=e1, lambda=e2.
# They are isotropic, mutually orthogonal and primitive, as the cusp formula requires.
G = sp.Matrix([[0, 1], [1, 0]])
B = sp.diag(G, G)
TG = 2 * B
v = sp.symbols("a1 b1 a2 b2", integer=True)
x = sp.Matrix(v)
delta = sp.Matrix([1, 0, 0, 0])
lam = sp.Matrix([0, 0, 1, 0])
Nx = (x.T * TG * lam)[0] * delta - (x.T * TG * delta)[0] * lam
columns = []
for i in range(4):
    columns.append(sp.simplify(Nx.subs({v[j]: int(i == j) for j in range(4)})))
N = sp.simplify(sp.Matrix.hstack(*columns))
T = sp.eye(4) + N
assert list(Nx) == [2*v[3], 0, -2*v[1], 0]
assert N * N == sp.zeros(4)
assert sp.simplify(T.T * TG * T - TG) == sp.zeros(4)
# The discriminant module is (1/2 B)/B; test its generators.
halves = [sp.Matrix([int(i == j) * sp.Rational(1, 2) for i in range(4)]) for j in range(4)]
for z in halves:
    assert all(value.is_integer for value in T*z-z)
print("N =", N.tolist(), "; N^2 = 0")
print("exp(N) =", T.tolist(), "; exp(N)^T (2G) exp(N) = 2G")
for name, z in zip(["e1/2", "f1/2", "e2/2", "f2/2"], halves):
    print("exp(N)(%s)-%s ="%(name, name), (T*z-z).T.tolist()[0], ", integral")

# Branch example on A^2: D={x=0}, W={y=x^2}, V=A^2\W.
# C={y=x} has tangent L=(1,1), outside T_0D and the tangent cone {y=0} of W.
t = sp.symbols("t")
q_on_C = t
f_on_C = sp.expand(t - t**2)  # (y-x^2)|C, nonzero germ => C not contained in W.
naive_f_on_bad_curve = sp.expand(t**2 - t**2)  # C_bad={y=x^2} is contained in W.
assert q_on_C == t and f_on_C != 0 and naive_f_on_bad_curve == 0
print("C={y=x}: q|C =", q_on_C, "(order one); (y-x^2)|C =", f_on_C)
print("C_bad={y=x^2}: q|C_bad =", t**2, "(order two); C_bad is contained in W")
print("all small exact checks passed")
