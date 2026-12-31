#!/usr/bin/env python3
"""Small exact certificate for the bounded adapted-model reduction."""
import sympy as s

k = s.symbols('k', real=True)
H = s.Matrix([1, 0])   # formal coordinates with G = diag(H^2,E^2)
E = s.Matrix([0, 1])
G = s.Matrix([[4, 0], [0, -2]])
def dot(x, y):
    return (x.T * G * y)[0]
R = 2 * H - E
assert dot(R, R) == 14
assert dot(R, E) == 2
assert (dot(R, R) + 2) // 2 == 8
Bsq = dot(R + k * E, R + k * E)
assert s.expand(Bsq) == 14 + 4 * k - 2 * k ** 2
assert s.expand(Bsq - (14 + 2 * k + 2 * k * (1 - k))) == 0
assert s.expand(dot(R + k * E, E) - 2 * (1 - k)) == 0
assert s.Matrix([[0, 2, 0], [2, 0, 0], [0, 0, -2]]).det() == 8

# The actual full K3 Gram form and N0, in independent Sage-free arithmetic.
n = 22
edges8 = [(0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
Q = s.zeros(n)
for i in (0, 2, 4):
    Q[i, i + 1] = Q[i + 1, i] = 1
for base in (6, 14):
    for i in range(8):
        Q[base + i, base + i] = -2
    for i, j in edges8:
        Q[base + i, base + j] = Q[base + j, base + i] = 1
eta = s.zeros(n, 1); eta[2] = 1; eta[4] = -1
lam = s.zeros(n, 1); lam[0] = lam[1] = 2
coeffs = (-4, -5, -7, -10, -8, -6, -4, -2)
for j, c in enumerate(coeffs):
    lam[6 + j] = c
    lam[14 + j] = -c
def vdot(x, y):
    return (x.T * Q * y)[0]
N = s.zeros(n)
for j in range(n):
    unit = s.zeros(n, 1); unit[j] = 1
    N[:, j] = vdot(unit, lam) * eta - vdot(unit, eta) * lam
assert N.rank() == 2 and N * N == s.zeros(n)
assert Q * N + N.T * Q == s.zeros(n)
assert vdot(eta, eta) == vdot(eta, lam) == vdot(lam, lam) == 0

h = s.zeros(n, 1); h[0] = h[1] = 1
fp = s.zeros(n, 1); fp[3] = 1; fp[5] = -1
avec = []
for j in range(8):
    a = s.zeros(n, 1); a[6 + j] = 1; a[14 + j] = -1
    avec.append(a)
TB = s.Matrix.hstack(h, eta, fp, *avec)
assert ((TB.T * Q * TB) / 2).det() in (1, -1)
assert all((N * TB)[r, c] % 2 == 0 for r in range(n) for c in range(11))
half_corr = (N / 2) * (fp / 2)
assert half_corr == -lam / 2
coords = (TB.T * Q * TB).inv() * TB.T * Q * half_corr
assert coords[4] in (-s.Rational(5, 2), s.Rational(5, 2))
assert coords[5] in (-s.Rational(7, 2), s.Rational(7, 2))
# Odd coefficients are in the second (E8(2)) discriminant block,
# not merely zero-integral entries modulo the whole lattice.
assert any(2 * coords[j] % 2 == 1 for j in range(3, 11))
assert coords[4].q == 2 and coords[5].q == 2
print('20 exact divisor/monodromy identities: PASS')
print('Half-transvection leakage into E8(2): PASS')
print('Adapted reduction numerical checks complete; no model construction asserted.')
