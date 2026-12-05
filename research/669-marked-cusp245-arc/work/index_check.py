#!/usr/bin/env python3
"""Index check for .ultramath/smx6mcezj/m1/source-route-cusp245.md.

The report's own model: T_Co = B(2), B = U1 + U2 + <-1>^7 unimodular;
delta = e1, lambda = e2 in the two hyperbolic planes; N x = (x,lambda) delta - (x,delta) lambda
with (.,.) the form 2*beta on B.  Only the two hyperbolic planes are instantiated; the
argument is structural in beta.
"""
import sympy as sp

G = sp.Matrix([[0, 1], [1, 0]])
B = sp.diag(G, G)              # beta on B (rank-4 truncation)
TG = 2 * B                     # form on T_Co = B(2)
v = sp.symbols("a1 b1 a2 b2", integer=True)
x = sp.Matrix(v)
delta = sp.Matrix([1, 0, 0, 0])
lam = sp.Matrix([0, 0, 1, 0])
Nx = (x.T * TG * lam)[0] * delta - (x.T * TG * delta)[0] * lam
columns = [sp.simplify(Nx.subs({v[j]: int(i == j) for j in range(4)})) for i in range(4)]
N = sp.simplify(sp.Matrix.hstack(*columns))

print("N =", N.tolist())
Nhalf = sp.Rational(1, 2) * N
print("N/2 =", Nhalf.tolist())
assert all(e.is_integer for e in Nhalf), "N/2 not integral"
print("N/2 is an integral endomorphism of T_Co")

assert sp.simplify(Nhalf.T * TG + TG * Nhalf) == sp.zeros(4)
assert Nhalf * Nhalf == sp.zeros(4)
H = sp.eye(4) + Nhalf
print("exp(N/2) =", H.tolist())
assert sp.simplify(H.T * TG * H - TG) == sp.zeros(4)
print("exp(N/2) is an integral isometry of T_Co")

# Whether exp(N/2) acts trivially on A_T = T^v/T = (1/2 B)/B:
# need (N/2)(T^v) subset T, i.e. (N/2)((1/2)B) subset B, i.e. N(B) subset 4B.
# Test on half basis vectors: (N/2)(f1/2) = -e2/2.
half_f1 = sp.Matrix([0, sp.Rational(1, 2), 0, 0])
img = Nhalf * half_f1
print("(N/2)(f1/2) =", img.T.tolist()[0], " -> in T_Co?", all(e.is_integer for e in img))
assert not all(e.is_integer for e in img)
print("hence exp(N/2) acts nontrivially on A_T, so exp(N/2) is NOT in the discriminant kernel O~(T_Co)")

# exp N itself IS in the discriminant kernel: N(B) subset 2B.
for j in range(4):
    col = N * sp.Matrix([int(i == j) for i in range(4)])
    assert all(e.is_integer and e % 2 == 0 for e in col), col
print("N(B) subset 2B: exp N acts trivially on A_T (agrees with m1's script)")

# lambda/2 is in T^v = (1/2)B but not in T = B.
lam_half = sp.Rational(1, 2) * lam
assert not all(e.is_integer for e in lam_half)
for j in range(4):
    b = sp.Matrix([int(i == j) for i in range(4)])
    assert (b.T * TG * lam_half)[0].is_integer
print("lambda/2 is in T^v \\ T_Co: an integral N/2 has invariant in the dual, not the lattice")

print()
print("Conclusion: in the report's own T_Co = B(2) model the displayed N is even as an")
print("endomorphism; exp(N/2) is an integral isometry of T_Co, connected to 1, and is not")
print("in the discriminant kernel.  The report's primitivity sentence does not exclude it")
print("from Gamma_Co,2 = R_gent cap O^+(T_Co); it only shows lambda/2 is not in T_Co.")
print("all index checks passed")
