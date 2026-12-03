#!/usr/bin/env python3
"""Identify exp(N/2) with the Eichler transvection E(v,-lambda) of the repository's
lem:cusp-vector-stabilizer-image (T_Co = B(2), B = I_{2,9}).

B = U1 + U2 (rank-4 truncation), beta = diag(U,U), T_Co = B(2), v=delta=e1, lambda=e2.
K = v^perp_B / v = U2 (unimodular in this truncation), K_ev = {k : k^2 in 2Z} = K here.
"""
import sympy as sp

U = sp.Matrix([[0, 1], [1, 0]])
G = sp.diag(U, U)                 # beta
v = sp.Matrix([1, 0, 0, 0])       # delta
lam = sp.Matrix([0, 0, 1, 0])     # lambda
I4 = sp.eye(4)

def beta(x, y):
    return (x.T * G * y)[0]

def E(k):
    """E(v,k)(x) = x - (x,k)v + (x,v)k - (1/2)(k,k)(x,v)v, matrix form."""
    k = sp.Matrix(k)
    return sp.simplify(I4 - v * k.T * G + k * v.T * G - sp.Rational(1, 2) * beta(k, k) * v * v.T * G)

TG = 2 * G
Nmat = sp.zeros(4, 4)
for j in range(4):
    e = sp.Matrix([int(i == j) for i in range(4)])
    Nmat[:, j] = (e.T * TG * lam)[0] * v - (e.T * TG * v)[0] * lam
Nmat = sp.simplify(Nmat)
Nhalf = sp.Rational(1, 2) * Nmat
exp_half = sp.simplify(I4 + Nhalf)
exp_full = sp.simplify(I4 + Nmat)

Ev_minus_lam = E(-lam)
Ev_minus_2lam = E(-2 * lam)
print("exp(N/2) =", exp_half.tolist())
print("E(v,-lambda) =", Ev_minus_lam.tolist())
print("equal:", sp.simplify(exp_half - Ev_minus_lam) == sp.zeros(4, 4))
assert sp.simplify(exp_half - Ev_minus_lam) == sp.zeros(4, 4)
print("exp(N) = E(v,-2 lambda):", sp.simplify(exp_full - Ev_minus_2lam) == sp.zeros(4, 4))
assert sp.simplify(exp_full - Ev_minus_2lam) == sp.zeros(4, 4)
print("lambda in K_ev (lambda^2 =", beta(lam, lam), ", even):", beta(lam, lam) % 2 == 0)
assert beta(lam, lam) % 2 == 0
print("lambda is primitive in K, hence primitive in K_ev (index 2 in K)")
print("So exp(N/2) = E(v,-lambda) is the PRIMITIVE element of the unipotent radical U_v ~ K_ev,")
print("and exp(N) = E(v,-2 lambda) is its square.  The report's N is not primitive in O(T_Co).")
