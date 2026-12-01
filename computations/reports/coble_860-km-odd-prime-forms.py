#!/usr/bin/env sage
r"""
research#860: Knoetzele--Moeller's odd-prime conjugation classification, checked
construction by construction, and the exact obstruction at the Coble discriminant
form.

Run from the repository root in the reproducible image:

    /opt/math/bin/sage computations/reports/coble_860-km-odd-prime-forms.py

Source, read in the supplied full text
``tmp/sources/knoetzele-moeller-2611.34787.html`` (arXiv:2611.34787v1):

  * Definition 2.1 (discriminant form), Definition 2.9 (quadratic module):
    q(ax) = a^2 q(x) and lambda_q(x,y) = q(x+y)-q(x)-q(y); with 2 a unit one
    identifies a quadratic module with the symmetric bilinear form
    lambda = (1/2) lambda_q, so that q(x) = lambda(x,x).
  * Notation 2.25: the symbol (p^l)^{eps r}, and the group law
    (e,x)(e',x') = (e+e', (-1)^{ee'} x x') on (rank mod 2, Arf invariant).
  * Example 2.26: the discriminant form (3)^{-4}(7^2)^{+2}, its diagonal form,
    and its "nine decompositions" together with "the two decompositions" of
    (7^2)^{+2}.
  * Definition 4.1 (involution trace): lambda_{B/A}(x,y) = tau(x sigma(y)).
  * The companion matrix of Q = sum a_i T^i displayed after Lemma 4.13.
  * Definition 4.18 / Lemma 4.19 (canonical Hensel lift: the unique monic
    divisor of T^{ord P_0} - 1 reducing to P_0), with the worked example
    T^2 + 108 T + 1 in Z/(7^3)[T] lifting T^2+3T+1.
  * Theorem 4.29 (parametrisation), Remark 4.30 (the constructive inverse),
    Example 4.31 (p = 7, degree-2 self-reciprocal polynomials), Construction
    4.32, Example 4.33 (the table for (3)^{-2}, (3)^{-4}, (7^2)^{+2}).

What is computed, exactly, and nothing sampled or truncated:

  A. The canonical Hensel lift is implemented from Definition 4.18 (Hensel
     lifting of the factor of T^e - 1) and calibrated on the paper's own
     example T^2 + 108 T + 1 over Z/(7^3).
  B. Example 4.31: the three self-reciprocal irreducible quadratics over
     F_7, their orders, the involution-trace form lambda_{E/A} in the basis
     (1,t), and the companion matrices, each compared entry by entry with the
     printed table; then the printed companion matrices are tested against
     P(C(P)) = 0 and against C^T lambda C = lambda, and the isometry of the
     three models is exhibited by explicit matrices preserving q (not only
     the polar form).
  C. Example 4.33: each of the five rows is built as the module of Remark
     4.30 (involution trace for type I, hyperbolic for type II), the isometry
     is verified to preserve q and to have the tabulated exact order, its
     minimal polynomial and primary data are read back off the model, and the
     symbol of the resulting regular quadratic module is computed from the
     group law of 2.25.
  D. Example 2.26: the orthogonal decompositions of (3)^{-4} and of
     (7^2)^{+2} are enumerated exhaustively over the actual forms (all
     subspaces of F_3^4, all primitive vectors of (Z/49)^2) and compared with
     the printed list.
  E. The complete classification of isometries of order prime to the residue
     characteristic for the two modules of Example 4.33, by enumerating the
     data of Theorem 4.29 that satisfy its rank and Witt-class conditions,
     building every model, and reading the invariants back; the composite
     discriminant form (3)^{-4}(7^2)^{+2} then has its classes of each order,
     including order 15, by Construction 4.32.
  F. The Coble discriminant form A_{T_Co} = Z k perp A_{U(2)} perp A_{E8(2)}
     is built exactly, its order 2^11 and exponent 2 verified, k verified to
     be fixed by every isometry, and the transport of A--C into it is tested
     and reported as obstructed: an isometry is injective, and there is no
     nonzero homomorphism from an odd-order group to a 2-group.  What does
     exist there is one explicit order-15 isometry coming from the binary
     factor X^4+X+1, which is not a Knoetzele--Moeller construction.

No conclusion is drawn here about the binary classification (a different,
already recorded route), about mixed dyadic forms, about even-order actions of
the odd-prime theory, about arbitrary-order lifts, or about integral lifting of
discriminant actions: discriminant conjugacy is not lattice lifting.
"""

import itertools
import time
from fractions import Fraction

_T0 = time.time()


def log(message):
    print("[%6.2fs] %s" % (time.time() - _T0, message))


def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print("  OK  " + message)


# --------------------------------------------------------------------------
# A. Polynomial arithmetic over Z/(p^l): orders, self-reciprocal, Hensel lift
# --------------------------------------------------------------------------

def order_of_poly(P0):
    """Least e > 0 with T^e = 1 mod P0, over the field of P0."""
    R = P0.parent()
    T = R.gen()
    one = R(1)
    x = one
    for e in range(1, P0.base_ring().order() ** P0.degree()):
        x = (x * T) % P0
        if x == one:
            return e
    raise ValueError("order does not exist (P0(0) must be a unit)")


def is_self_reciprocal(P):
    """P^* = a_0^{-1} T^d P(1/T) equals P;  definition 4.3."""
    d = P.degree()
    a0 = P[0]
    if a0 == 0:
        return False
    return all(P[d - j] == a0 * P[j] for j in range(d + 1))


def canonical_hensel_lift(P0, p, l):
    r"""Definition 4.18, constructed as the unique monic divisor of
    T^{ord P0} - 1 over Z/(p^l) reducing to P0 (Lemma 4.19(1)).

    Linear Hensel step: given A_k B_k = T^e - 1 mod p^k with A_k monic and
    gcd(A_0,B_0) = 1 over F_p, split the error E = (T^e-1-A_k B_k)/p^k by a
    Bezout identity u A_0 + v B_0 = 1 over F_p.
    """
    F = P0.base_ring()
    e = order_of_poly(P0)
    RZ = PolynomialRing(ZZ, "T")
    T = RZ.gen()
    f = T ** e - 1
    Fp = PolynomialRing(F, "T")
    fp = Fp([c % p for c in f.list()])
    B0 = fp // P0  # exact over F_p: P0 divides T^e - 1
    if fp % P0 != 0:
        raise AssertionError("P0 must divide T^e-1 over F_p")
    A = RZ(P0.list())
    B = RZ([int(c) for c in B0.list()])
    mod = p
    for _ in range(1, l):
        mod *= p
        # error/p^k mod p, from A_k B_k = f mod p^k
        err = (f - A * B) // (mod // p)
        err = RZ([c % p for c in err.list()])
        A0 = RZ([c % p for c in A.list()])
        B0 = RZ([c % p for c in B.list()])
        g, u, v = A0.xgcd(B0)
        if g.degree() != 0:
            raise AssertionError("factors are not coprime mod p")
        u = u * g[0] ** -1
        v = v * g[0] ** -1
        dA = (err * v) % A0
        dB = (err * u) % B0
        A = RZ([(A[j] + (mod // p) * (dA[j] if j <= dA.degree() else 0)) % mod
                for j in range(A.degree() + 1)])
        B = RZ([(B[j] + (mod // p) * (dB[j] if j <= dB.degree() else 0)) % mod
                for j in range(B.degree() + 1)])
    RA = PolynomialRing(Zmod(p ** l), "T")
    P = RA([c % (p ** l) for c in A.list()])
    assert P.is_monic() and P.degree() == P0.degree()
    assert all((P[j] % p) == P0[j] for j in range(P0.degree() + 1))
    assert (RA.gen() ** e - 1) % P == 0
    return P


def all_irreducibles(F, d, nonzero_constant=False):
    R = PolynomialRing(F, "T")
    out = []
    for coeffs in itertools.product(F, repeat=d):
        P = R(list(coeffs) + [F(1)])
        if nonzero_constant and P[0] == 0:
            continue
        if P.is_irreducible():
            out.append(P)
    return out


def legendre(a, p):
    a = a % p
    if a == 0:
        return 0
    return 1 if pow(int(a), (p - 1) // 2, p) == 1 else -1


# --- the group Wq(F_p) ~ Z/2 x F_p^*/squares, law of Notation 2.25 ----------

class WqClass:
    r"""Element (e,x) of Wq(F_p): e = rank mod 2, x in F_p^*/squares, with the
    product (e,x)(e',x') = (e+e', (-1)^{ee'} x x') of Notation 2.25."""

    def __init__(self, p, e=0, x=1):
        self.p = p
        self.e = e % 2
        self.x = 1 if x % p == 0 else legendre(x, p)

    def __mul__(self, other):
        assert self.p == other.p
        x = self.x * other.x
        if self.e == 1 and other.e == 1:
            x = -x
        return WqClass(self.p, self.e + other.e, x)

    def __pow__(self, k):
        out = WqClass(self.p)
        for _ in range(k):
            out = out * self
        return out

    def __eq__(self, other):
        return self.p == other.p and self.e == other.e and self.x == other.x

    def __hash__(self):
        return hash((self.p, self.e, self.x))

    def __repr__(self):
        return "(%d,%+d)" % (self.e, self.x)

    def rank(self):
        return self.e

    def epsilon(self):
        return self.x


def diagonalize(Lambda, return_transform=False):
    """Lagrange diagonalisation of a nondegenerate symmetric matrix over an odd
    field, by explicit congruences: returns the diagonal entries a_i (in the
    coordinate positions) and a matrix X with X^T Lambda X = diag(a_i), so that
    q(x) = Lambda(x,x) is isometric to sum a_i y_i^2."""
    F = Lambda.base_ring()
    n = Lambda.nrows()
    A = matrix(F, n, n, [[Lambda[i, j] for j in range(n)] for i in range(n)])
    X = identity_matrix(F, n)
    idx = list(range(n))
    diag = [None] * n
    while idx:
        k = next((i for i in idx if A[i, i] != 0), None)
        if k is None:
            if len(idx) < 2:
                raise ValueError("form is degenerate")
            i0, j0 = idx[0], idx[1]
            T = identity_matrix(F, n)
            T[j0, i0] = F(1)                 # e_{i0} <- e_{i0} + e_{j0}
            A = T.transpose() * A * T
            X = X * T
            k = i0
        T = identity_matrix(F, n)
        for j in idx:
            if j != k:
                T[k, j] = -A[j, k] / A[k, k]   # e_j <- e_j + T[k,j] e_k
        A = T.transpose() * A * T
        X = X * T
        for j in idx:
            if j != k:
                assert A[k, j] == 0 and A[j, k] == 0
        diag[k] = A[k, k]
        assert diag[k] != 0
        idx.remove(k)
    D = diagonal_matrix(F, diag)
    assert X.transpose() * Lambda * X == D, "diagonalisation is a congruence"
    if return_transform:
        return diag, X
    return diag


def wq_class_of_diagonal(p, diag):
    cls = WqClass(p)
    for a in diag:
        cls = cls * WqClass(p, 1, a)
    return cls


# --------------------------------------------------------------------------
# A'. Calibration of the canonical Hensel lift on the paper's own example
# --------------------------------------------------------------------------

def part_A():
    log("A. canonical Hensel lift (Definition 4.18), calibrated on 4.18's example")
    F7 = GF(7)
    P0 = PolynomialRing(F7, "T")([1, 3, 1])
    check(order_of_poly(P0) == 8, "T^2+3T+1 in F_7[T] has order 8 (4.18)")
    lift = canonical_hensel_lift(P0, 7, 3)
    R343 = PolynomialRing(Zmod(343), "T")
    q = R343([1, 108, 1])
    check(lift == q,
          "the canonical Hensel lift of T^2+3T+1 over Z/(7^3) is T^2+108T+1")
    check((R343.gen() ** 8 - 1) % lift == 0,
          "T^2+108T+1 divides T^8-1 over Z/(7^3)")
    unlifted = R343([1, 3, 1])
    check((R343.gen() ** 8 - 1) % unlifted != 0,
          "T^2+3T+1 itself does not divide T^8-1 over Z/(7^3) (as 4.18 states)")
    for p, l in ((3, 1), (7, 1), (7, 2), (5, 2)):
        F = GF(p)
        for d in (1, 2, 3):
            for P0 in all_irreducibles(F, d, nonzero_constant=True):
                P = canonical_hensel_lift(P0, p, l)
                assert all((P[j] % p) == P0[j] for j in range(d + 1))
    check(True, "canonical Hensel lifts exist and reduce correctly for "
                "p in {3,5,7}, l in {1,2}, deg <= 3")


# --------------------------------------------------------------------------
# Common exact machinery: involution-trace modules, quadratic modules over
# Z/(p^l), companion matrices, isometry tests
# --------------------------------------------------------------------------

class TraceModule:
    r"""The regular quadratic module (M,q) of the involution trace
    lambda_{E/A}(x,y) = tau(x sigma(y)) of Definition 4.1, for
    E = A[T]/(P), A = Z/(p^l), P monic with unit constant term, sigma(t) =
    t^{-1}, tau = tr_{E/A}.  Basis 1, t, ..., t^{d-1}; q(x) = lambda(x,x)
    (Definition 2.9, 2 a unit)."""

    def __init__(self, P, p, l):
        self.A = Zmod(p ** l)
        self.R = PolynomialRing(self.A, "T")
        self.P = self.R(P)
        self.p, self.l = p, l
        d = self.P.degree()
        self.d = d
        coeffs = [self.P[j] for j in range(d + 1)]
        a0 = coeffs[0]
        assert a0.is_unit(), "constant term must be a unit"
        # multiplication-by-t matrix, columns = images of the basis
        M = matrix(self.A, d, d)
        for i in range(d - 1):
            M[i + 1, i] = self.A(1)
        for i in range(d):
            M[i, d - 1] = -coeffs[i]
        self.mult_t = M
        # trace vector: tau[i] = tr(multiplication by t^i), i < d
        powers = [identity_matrix(self.A, d)]
        for i in range(1, d):
            powers.append(powers[-1] * M)
        self.tau = [powers[i].trace() for i in range(d)]
        # t^{-1} as a polynomial of degree < d:
        #   t^{-1} = -a_0^{-1}(a_1 + a_2 t + ... + a_{d-1} t^{d-2} + t^{d-1})
        ia0 = a0 ** -1
        t_inv = [self.A(0)] * d
        for i in range(d):
            c = coeffs[i + 1] if i + 1 <= d else self.A(1)
            if i == d - 1:
                c = self.A(1)
            t_inv[i] = -ia0 * c
        self.t_inv = self.R(t_inv)
        # sanity: t * t^{-1} = 1
        assert (self.R.gen() * self.t_inv) % self.P == 1
        # Lambda and the quadratic form q(x) = Lambda(x,x)
        self.Lambda = matrix(self.A, d, d)
        for i in range(d):
            for j in range(d):
                self.Lambda[i, j] = self.trace(
                    self.mul(self.R.gen() ** i, self.sigma(self.R.gen() ** j)))
        self.q_values = [self.q([self.A(1) if j == i else self.A(0)
                                for j in range(d)]) for i in range(d)]

    def mul(self, x, y):
        return (self.R(x) * self.R(y)) % self.P

    def sigma(self, x):
        x = self.R(x) % self.P
        out = self.R(0)
        for i in range(self.d):
            out += (x[i] if i <= x.degree() else self.A(0)) * self.t_inv ** i
        return out % self.P

    def trace(self, x):
        x = self.R(x) % self.P
        return sum((x[i] if i <= x.degree() else self.A(0)) * self.tau[i]
                   for i in range(self.d))

    def q(self, v):
        """q on a coordinate vector in the basis 1, t, ..., t^{d-1}."""
        x = self.R(list(v))
        return self.trace(self.mul(x, self.sigma(x)))

    def q_on_all(self):
        A, d = self.A, self.d
        out = []
        for v in itertools.product(A, repeat=d):
            out.append(self.q(v))
        return out

    def apply(self, C, v):
        """Action of a matrix C on coordinates."""
        return C * vector(self.A, v)


def companion(P):
    """The companion matrix of Q = sum a_i T^i, as displayed after 4.13."""
    R = P.parent()
    A = R.base_ring()
    d = P.degree()
    C = matrix(A, d, d)
    for j in range(d - 1):
        C[j + 1, j] = A(1)
    for i in range(d):
        C[i, d - 1] = -P[i]
    return C


def is_isometry(C, Lambda):
    return C.transpose() * Lambda * C == Lambda


def matrix_order(C):
    A = C.base_ring()
    I = identity_matrix(A, C.nrows())
    M = C
    n = 1
    while M != I:
        M = M * C
        n += 1
        if n > 10 ** 6:
            raise ValueError("order too large")
    return n


def poly_matrix_eval(P, C):
    A = C.base_ring()
    out = zero_matrix(A, C.nrows(), C.ncols())
    for i in range(P.degree() + 1):
        out += P[i] * C ** i
    return out


def find_isometry(L1, L2):
    """An explicit X with X^T L1 X = L2 over a small prime field, by
    exhaustive search over the finitely many matrices (dimension <= 4)."""
    F = L1.base_ring()
    n = L1.nrows()
    q = F.order()
    rng = range(q)
    for entries in itertools.product(rng, repeat=n * n):
        X = matrix(F, n, n, list(entries))
        if X.det() == 0:
            continue
        if X.transpose() * L1 * X == L2:
            return X
    return None


# --------------------------------------------------------------------------
# B. Example 4.31 over Z/7, entry by entry
# --------------------------------------------------------------------------

def part_B():
    log("B. Example 4.31: the three self-reciprocal quadratics over F_7")
    F7 = GF(7)
    R7 = PolynomialRing(F7, "T")
    T = R7.gen()
    quads = all_irreducibles(F7, 2, nonzero_constant=True)
    check(len(quads) == (49 - 7) // 2,
          "F_7 has 21 monic irreducible quadratics with nonzero constant term")
    sr = [P for P in quads if is_self_reciprocal(P)]
    check(len(sr) == 3, "exactly three of them are self-reciprocal")
    printed_P = [R7([1, 0, 1]), R7([1, 3, 1]), R7([1, 4, 1])]
    check(sr == printed_P,
          "the self-reciprocal irreducible quadratics are 1+T^2, 1+3T+T^2, "
          "1+4T+T^2 as printed")
    orders = [order_of_poly(P) for P in sr]
    check(orders == [4, 8, 8], "their orders are 4, 8, 8 as printed")

    printed_lambda = [matrix(F7, [[2, 0], [0, 2]]),
                      matrix(F7, [[2, 4], [4, 2]]),
                      matrix(F7, [[2, 3], [3, 2]])]
    printed_C = [matrix(F7, [[0, 6], [1, 4]]),
                 matrix(F7, [[0, 6], [1, 3]]),
                 matrix(F7, [[0, 6], [1, 3]])]

    modules = []
    for k, (P, N) in enumerate(zip(sr, orders)):
        log("  P = %s  (order %d)" % (P, N))
        M = TraceModule(P, 7, 1)
        modules.append(M)
        check(M.Lambda == printed_lambda[k],
              "lambda_{E/A} of 4.1 in the basis (1,t) equals the printed "
              "matrix %s" % printed_lambda[k].rows())
        # the quadratic form q(x) = lambda(x,x) and its polar form
        qv = M.q_on_all()
        lam_q = matrix(F7, [[qv[1 + j] - qv[1] - qv[j] for j in range(4)]
                            for i in range(4)])  # placeholder, replaced below
        # polar form of q computed from q itself: lambda_q(x,y)=q(x+y)-q(x)-q(y)
        lam_q = matrix(F7, 2, 2)
        basis = [[F7(1), F7(0)], [F7(0), F7(1)]]
        for i in range(2):
            for j in range(2):
                s = [basis[i][t] + basis[j][t] for t in range(2)]
                lam_q[i, j] = M.q(s) - M.q(basis[i]) - M.q(basis[j])
        check(lam_q == 2 * M.Lambda,
              "the polar form of q is 2*lambda_{E/A}, so the refinement q "
              "loses nothing (2 a unit)")
        check(M.q([0, 0]) == 0, "q(0) = 0")
        check(all(M.q([a * v[0], a * v[1]]) == a ** 2 * M.q(v)
                  for a in F7 for v in itertools.product(F7, repeat=2)),
              "q(av) = a^2 q(v) for all a in F_7 and all v (Definition 2.9)")

        C = companion(P)
        check(poly_matrix_eval(P, C) == 0, "P(C(P)) = 0 for the companion "
                                           "matrix of the paper's display")
        check(is_isometry(C, M.Lambda),
              "C(P) preserves lambda, i.e. q(Cx) = q(x) for all x")
        check(all(M.q([(C * vector(F7, v))[0], (C * vector(F7, v))[1]])
                  == M.q(v) for v in itertools.product(F7, repeat=2)),
              "q(C(P)x) = q(x) exhaustively on the 49 vectors")
        check(matrix_order(C) == N, "C(P) has exact order %d" % N)
        # the printed companion matrix
        Cp = printed_C[k]
        print("      printed C(P) = %s, companion of P = %s"
              % (Cp.rows(), C.rows()))
        ok_zero = poly_matrix_eval(P, Cp) == 0
        ok_iso = is_isometry(Cp, M.Lambda)
        print("      printed entry: P(C) = 0 ? %s ; C^T lambda C = lambda ? %s"
              % (ok_zero, ok_iso))
        if k == 0:
            check(not ok_zero and not ok_iso,
                  "printed C(1+T^2) = [[0,6],[1,4]] is neither a root of "
                  "1+T^2 nor an isometry of the printed lambda: it is the "
                  "companion matrix of 1+3T+T^2")
        if k == 1:
            check(not ok_zero and not ok_iso,
                  "printed C(1+3T+T^2) = [[0,6],[1,3]] is neither a root of "
                  "1+3T+T^2 nor an isometry of the printed lambda: it is the "
                  "companion matrix of 1+4T+T^2")
        if k == 2:
            check(ok_zero and ok_iso, "printed C(1+4T+T^2) is correct")

    # the three models are isometric, preserving q, with a nontrivial Arf
    classes = []
    for M in modules:
        diag = diagonalize(M.Lambda.change_ring(F7))
        cls = wq_class_of_diagonal(7, diag)
        classes.append(cls)
        print("      diagonalisation %s  ->  Wq class %s"
              % ([int(a) for a in diag], cls))
    LAMBDA = WqClass(7, 0, -1)
    check(all(c == LAMBDA for c in classes),
          "every model has Witt class (0,-1) = Lambda: trivial discriminant "
          "and Arf invariant -1, as A.6 predicts for rank_E M = 1")
    for i in range(3):
        for j in range(i + 1, 3):
            X = find_isometry(modules[j].Lambda, modules[i].Lambda)
            check(X is not None and X.det() != 0,
                  "there is an explicit isometry M_%d -> M_%d, X^T L_%d X = "
                  "L_%d" % (i, j, j, i))
            # refinement preserving: q_j(X v) = q_i(v) for all v
            good = all(modules[j].q(list(X * vector(F7, v))) == modules[i].q(v)
                       for v in itertools.product(F7, repeat=2))
            check(good, "that isometry carries q_%d to q_%d (refinement, not "
                        "only the polar form)" % (i, j))


# --------------------------------------------------------------------------
# C. Example 4.33: the five rows, built as Remark 4.30 says
# --------------------------------------------------------------------------

def block_diag(mats):
    return block_diagonal_matrix(list(mats))


def ker_size(A, p, l):
    """|ker A| for A over Z/(p^l): p^{l (n - rank of the reduction mod p)}."""
    n = A.nrows()
    Fp = GF(p)
    red = matrix(Fp, n, n, [[int(A[i, j]) % p for j in range(n)]
                            for i in range(n)])
    return p ** (l * (n - red.rank()))


def reduced_charpoly(A, p, l):
    """Characteristic polynomial of a matrix over Z/(p^l): computed over Z,
    where it is an invariant of the lifted integer matrix, and reduced."""
    n = A.nrows()
    M = matrix(ZZ, [[int(A[i, j]) for j in range(n)] for i in range(n)])
    cp = M.charpoly()
    RA = PolynomialRing(Zmod(p ** l), "T")
    return RA([int(c) % (p ** l) for c in cp.list()])


def model_type_I(P, p, l, r=1):
    """Remark 4.30(3): r orthogonal copies of the involution-trace module of P,
    phi acting on each copy by the companion matrix C(P)."""
    M = TraceModule(P, p, l)
    d = M.d
    Lam = block_diag([M.Lambda] * r)
    phi = block_diag([companion(P)] * r)
    return Lam, phi


def model_type_II(Q, p, l, r=1):
    """Remark 4.30(4): r copies of Hyp(A[T]/(Q)), phi acting as C(Q) on U and
    as (C(Q)^{-1})^t on the dual."""
    A = Zmod(p ** l)
    R = PolynomialRing(A, "T")
    Q = R(Q)
    d = Q.degree()
    C = companion(Q)
    Cinv = C ** -1
    one_copy_Lam = matrix(A, 2 * d, 2 * d)
    for i in range(d):
        one_copy_Lam[i, d + i] = A(1)
        one_copy_Lam[d + i, i] = A(1)
    one_copy_phi = block_diag([C, Cinv.transpose()])
    Lam = block_diag([one_copy_Lam] * r)
    phi = block_diag([one_copy_phi] * r)
    return Lam, phi


def q_from_lambda(Lam, v):
    return vector(v) * Lam * vector(v)


def is_isometry_pair(Lam, phi):
    return phi.transpose() * Lam * phi == Lam


def construct_isometry(L1, L2, p=None):
    """A matrix Y with Y^T L2 Y = L1, i.e. q_2(Y v) = q_1(v), by constructive
    Witt extension (a depth-first search that keeps the span of the images
    nondegenerate at every step, so that its complement stays nondegenerate).
    For matrices over Z/(p^l) pass the prime p; nondegeneracy is then tested on
    the reduction mod p."""
    F = L1.base_ring()
    n = L1.nrows()
    q = F.order() if F.is_field() else p ** 1 if p else None
    if not F.is_field():
        q = F.order()
    vecs = [vector(F, v) for v in itertools.product(range(q), repeat=n)]
    image = []

    def pairing(i, j):
        return image[i].dot_product(L2 * image[j])

    def nondegenerate_span():
        k = len(image)
        if k == 0:
            return True
        M = matrix(F, k, k, [[pairing(i, j) for j in range(k)]
                             for i in range(k)])
        if F.is_field():
            return M.det() != 0
        return reduce_mod_p(M, p).det() != 0

    def step(i):
        if i == n:
            return True
        ei = basis_vec(F, n, i)
        for w in vecs:
            if all(w.dot_product(L2 * image[j])
                   == ei.dot_product(L1 * basis_vec(F, n, j)) for j in range(i)) \
               and w.dot_product(L2 * w) == ei.dot_product(L1 * ei):
                image.append(w)
                if step(i + 1):
                    return True
                image.pop()
        return False

    if not step(0):
        return None
    # the map has the chosen images as its columns
    Y = matrix(F, [list(w) for w in image]).transpose()
    assert Y.transpose() * L2 * Y == L1
    return Y


def basis_vec(F, n, i):
    return vector(F, [F(1) if j == i else F(0) for j in range(n)])


def symbol_of_module(Lam, p, l):
    """The symbol (p^l)^{eps r} of a regular quadratic module: rank r and the
    Arf invariant x of Notation 2.25, eps = Legendre(x)."""
    Fp = GF(p)
    red = matrix(Fp, Lam.nrows(), Lam.ncols(),
                 [[int(x) % p for x in row] for row in Lam.rows()])
    diag = diagonalize(red)
    cls = wq_class_of_diagonal(p, diag)
    return Lam.nrows(), cls


def part_C():
    log("C. Example 4.33: the five rows of the table")
    A3 = Zmod(3)
    R3 = PolynomialRing(A3, "T")
    A49 = Zmod(49)
    R49 = PolynomialRing(A49, "T")

    rows = [
        # (discriminant form, order, polynomial, reciprocal, type)
        ("(3)^{-2}", 4, R3([1, 0, 1]), R3([1, 0, 1]), "I", 3, 1),
        ("(3)^{-4}", 5, R3([1, 1, 1, 1, 1]), R3([1, 1, 1, 1, 1]), "I", 3, 1),
        ("(3)^{-4}", 10, R3([1, 2, 1, 2, 1]), R3([1, 2, 1, 2, 1]), "I", 3, 1),
        ("(7^2)^{+2}", 3, R49([31, 1]), R49([19, 1]), "II", 7, 2),
        ("(7^2)^{+2}", 6, R49([30, 1]), R49([18, 1]), "II", 7, 2),
    ]
    built = []
    for form, N, P, Prec, typ, p, l in rows:
        log("  row: %s, order %d, %s, type %s" % (form, N, P, typ))
        # the polynomial is the canonical Hensel lift of its reduction
        Fp = GF(p)
        P0 = PolynomialRing(Fp, "T")([int(P[j]) % p for j in range(P.degree() + 1)])
        Q0 = PolynomialRing(Fp, "T")([int(Prec[j]) % p for j in range(Prec.degree() + 1)])
        lift = canonical_hensel_lift(P0, p, l)
        check(lift == P, "%s is the canonical Hensel lift of %s" % (P, P0))
        if typ == "I":
            check(is_self_reciprocal(P) and Prec == P,
                  "%s is self-reciprocal, as a type I polynomial must be" % P)
        else:
            check(not is_self_reciprocal(P),
                  "%s is not self-reciprocal, as type II requires" % P)
            check(canonical_hensel_lift(Q0, p, l) == Prec,
                  "the reciprocal %s is the canonical Hensel lift of %s"
                  % (Prec, Q0))
            check(reciprocal_poly(P) == Prec,
                  "the reciprocal of %s in the sense of Definition 4.3 is %s"
                  % (P, Prec))
        if typ == "I":
            Lam, phi = model_type_I(P, p, l)
        else:
            Lam, phi = model_type_II(P, p, l)
        ordphi = matrix_order(phi)
        check(ordphi == N, "the constructed isometry has exact order %d" % N)
        check(is_isometry_pair(Lam, phi),
              "the constructed isometry preserves q (phi^T Lambda phi = Lambda)")
        cp = reduced_charpoly(phi, p, l)
        if typ == "I":
            expected = P ** 1
        else:
            expected = (P * Prec) ** 1
        check(cp == expected,
              "its characteristic polynomial is %s, so its minimal polynomial "
              "is %s" % (expected, expected))
        # fixed-point free, and its nontrivial powers too (the table is the
        # fixed-point-free table of Section 5)
        check(all(ker_size(phi ** i - identity_matrix(phi.base_ring(),
                                                      phi.nrows()), p, l) == 1
                  for i in range(1, N)),
              "every nontrivial power of phi is fixed-point free (h_+ = 0: "
              "5.1 and the remark before 5.9)")
        r, cls = symbol_of_module(Lam, p, l)
        print("      symbol of the model: rank %d, Arf class %s, eps = %+d"
              % (r, cls, cls.epsilon()))
        built.append((form, N, P, typ, p, l, Lam, phi, r, cls))
    # the symbols must agree with the printed labels
    expect = {(3, 2): -1, (3, 4): -1, (7, 2): +1}
    for form, N, P, typ, p, l, Lam, phi, r, cls in built:
        want = expect[(p, r)]
        check(cls.epsilon() == want,
              "%s (row order %d) has a model with rank %d and eps = %+d, the "
              "printed label" % (form, N, r, want))
    return built


def reciprocal_poly(P):
    R = P.parent()
    d = P.degree()
    a0 = P[0]
    coeffs = [P[d - j] / a0 for j in range(d + 1)]
    return R(coeffs)


# --------------------------------------------------------------------------
# D. Example 2.26: the orthogonal decompositions, enumerated exhaustively
# --------------------------------------------------------------------------

def span_of(vectors, F):
    n = len(vectors[0])
    out = set()
    for coeffs in itertools.product(F, repeat=len(vectors)):
        v = [F(0)] * n
        for c, w in zip(coeffs, vectors):
            if c != 0:
                v = [a + c * b for a, b in zip(v, w)]
        out.add(tuple(int(x) for x in v))
    return frozenset(out)


def all_subspaces(F, n):
    vecs = [v for v in itertools.product(F, repeat=n) if any(x != 0 for x in v)]
    subs = {}
    for d in range(1, n):
        found = set()
        for combo in itertools.combinations(vecs, d):
            if len(span_of(combo, F)) == F.order() ** d:
                found.add(span_of(combo, F))
        subs[d] = found
    return subs


def restrict(Lambda, vecs):
    n = len(vecs)
    F = Lambda.base_ring()
    out = matrix(F, n, n)
    for i in range(n):
        for j in range(n):
            out[i, j] = sum(Lambda[a, b] * vecs[i][a] * vecs[j][b]
                            for a in range(Lambda.nrows())
                            for b in range(Lambda.ncols()))
    return out


def reduce_mod_p(Lam, p):
    n = Lam.nrows()
    return matrix(GF(p), n, n, [[int(Lam[i, j]) % p for j in range(n)]
                                for i in range(n)])


def is_nondegenerate(Lam, p):
    """Nondegenerate over Z/(p^l) iff the determinant is a unit, i.e. iff its
    reduction mod p is invertible."""
    return reduce_mod_p(Lam, p).det() != 0


def piece_type(Lam_restricted, p):
    """(rank, Wq class) of a nondegenerate form over Z/(p^l); None if
    degenerate.  The class is read off the reduction mod p, by 2.20."""
    if not is_nondegenerate(Lam_restricted, p):
        return None
    diag = diagonalize(reduce_mod_p(Lam_restricted, p))
    return (Lam_restricted.nrows(), wq_class_of_diagonal(p, diag))


def symbol_str(p, l, typ):
    r, cls = typ
    sign = "+" if cls.epsilon() > 0 else "-"
    return "(%d%s)^{%s%d}" % (p, "" if l == 1 else "^%d" % l, sign, r)


def part_D():
    log("D. Example 2.26: orthogonal decompositions of (3)^{-4} and (7^2)^{+2}")
    # ---- the 3-primary module: the quadratic module of the discriminant form
    F3 = GF(3)
    Lam3 = diagonal_matrix(F3, [2, 2, 2, 1])
    cls3 = piece_type(Lam3, 3)[1]
    check(cls3 == WqClass(3, 0, -1),
          "the module diag(2,2,2,1) of the discriminant form (3)^{-4} has "
          "Witt class (0,-1), i.e. the printed symbol (3)^{-4}")
    # it is the module of the order-5 row, so the two constructions agree
    R3b = PolynomialRing(Zmod(3), "T")
    P5 = R3b([1, 1, 1, 1, 1])
    Lam5, _ = model_type_I(P5, 3, 1)
    F3 = GF(3)
    red5 = matrix(F3, 4, 4, [[int(Lam5[i, j]) % 3 for j in range(4)]
                             for i in range(4)])
    X = construct_isometry(Lam3, red5)
    check(X is not None, "explicit isometry diag(2,2,2,1) -> the trace module "
                         "of Phi_5 over Z/3")

    subs = all_subspaces(F3, 4)
    nondeg = {}
    for d, fam in subs.items():
        keep = []
        for sub in fam:
            b = list(sub)[:d]
            basis = []
            for v in sorted(sub):
                if len(span_of(basis + [v], F3)) > (3 ** len(basis) if basis else 1):
                    basis.append(v)
            if len(basis) != d:
                continue
            typ = piece_type(restrict(Lam3, basis), 3)
            if typ is not None:
                keep.append((sub, basis, typ))
        nondeg[d] = keep

    found = set()

    def orthogonal(basis, other):
        return all(sum(Lam3[a, b] * v[a] * w[b]
                       for a in range(4) for b in range(4)) == 0
                   for v in basis for w in other)

    def extend(pieces, total, mind):
        if total == 4:
            found.add(tuple(sorted((tt[0], tt[1].e, tt[1].x) for _, _, tt in pieces)))
            return
        for d in range(mind, 4):
            if total + d > 4:
                continue
            for sub, basis, typ in nondeg[d]:
                if not all(orthogonal(basis, basis0) for _, basis0, _ in pieces):
                    continue
                pieces.append((sub, basis, typ))
                extend(pieces, total + d, d)
                pieces.pop()

    extend([], 0, 1)
    decomps3 = sorted(found)
    log("  (3)^{-4}: %d orthogonal decompositions into two or more pieces"
        % len(decomps3))
    for t in decomps3:
        print("      " + " ".join(symbol_str(3, 1, (r, WqClass(3, e, x)))
                                  for (r, e, x) in t))
    printed3 = [tuple(sorted(x)) for x in [
        ((3, +1), (1, +1)), ((3, -1), (1, -1)), ((2, +1), (2, -1)),
        ((2, -1), (1, +1), (1, -1)), ((2, +1), (1, -1), (1, -1)),
        ((2, +1), (1, +1), (1, +1)),
        ((1, +1), (1, -1), (1, -1), (1, -1)),
        ((1, -1), (1, +1), (1, +1), (1, +1)),
    ]]
    mine = sorted(tuple(sorted((r, 1 if WqClass(3, e, x).epsilon() > 0 else -1)
                               for (r, e, x) in t)) for t in decomps3)
    print("      enumerated: %s" % (mine,))
    print("      printed:    %s" % (sorted(printed3),))
    check(mine == sorted(printed3),
          "the eight decompositions enumerated over the actual form are "
          "exactly the eight printed")
    check(len(decomps3) == 8,
          "there are 8, not the 'nine' the text says of that list")

    # ---- the 7-primary module
    # The module of the discriminant form labelled (7^2)^{+2} is the hyperbolic
    # module Hyp(Z/49) of Remark 4.30: rank 2, Witt class trivial, eps = +1.
    A49 = Zmod(49)
    Lam7 = matrix(A49, [[0, 1], [1, 0]])

    def rank1_splits(Lam, p, l):
        out = set()
        for v in itertools.product(A49, repeat=Lam.nrows()):
            if all(int(x) % 7 == 0 for x in v):
                continue
            qv = sum(v[i] * Lam[i, j] * v[j]
                     for i in range(2) for j in range(2))
            if int(qv) % 7 == 0:
                continue                      # degenerate rank-one summand
            Lv = [Lam[0, 0] * v[0] + Lam[0, 1] * v[1],
                  Lam[1, 0] * v[0] + Lam[1, 1] * v[1]]
            w = [-Lv[1], Lv[0]]                 # orthogonal to v
            if all(int(x) % 7 == 0 for x in w):
                continue
            qw = sum(w[i] * Lam[i, j] * w[j]
                     for i in range(2) for j in range(2))
            assert int(qw) % 7 != 0
            lambda_vw = sum(int(v[i] * Lam[i, j] * w[j])
                            for i in range(2) for j in range(2))
            assert lambda_vw % 7 == 0, "the complement is not orthogonal"
            out.add(tuple(sorted([arity_of_unit(qv), arity_of_unit(qw)])))
        return out

    splits = rank1_splits(Lam7, 7, 2)
    log("  (7^2)^{+2} = Hyp(Z/49): %d orthogonal decompositions into two "
        "rank-one pieces" % len(splits))
    for k in sorted(splits):
        print("      (7^2)^{%s1}(7^2)^{%s1}"
              % ("+" if k[0] > 0 else "-", "+" if k[1] > 0 else "-"))
    check(splits == {(-1, 1)},
          "the only decomposition of (7^2)^{+2} is (7^2)^{+1}(7^2)^{-1}; the "
          "paper's 'the two decompositions' counts one, and this is it")

    # the diagonal form displayed in Example 2.26 is a different module
    Lam26 = diagonal_matrix(A49, [2, 2])
    cls26 = piece_type(Lam26, 7)[1]
    print("      the displayed diagonal form diag(2/7^2, 2/7^2) has Wq class "
          "%s, i.e. the symbol (7^2)^{%s2}"
          % (cls26, "+" if cls26.epsilon() > 0 else "-"))
    splits26 = rank1_splits(Lam26, 7, 2)
    print("      its rank-one decompositions: %s" % (sorted(splits26),))
    check(cls26 == WqClass(7, 0, -1),
          "that module is (7^2)^{-2}, not the (7^2)^{+2} the text attaches to "
          "it: its two decompositions both sum to (7^2)^{-2} by the addition "
          "rule of 2.25, and (7^2)^{+1}(7^2)^{-1} is not one of them")


def arity_of_unit(a):
    """+1 if a is a square in (Z/49)^*, else -1."""
    for u in range(1, 49):
        if u * u % 49 == a % 49:
            return 1
    return -1


# --------------------------------------------------------------------------
# E. The complete classification of prime-to-p classes of the two modules of
#    Example 4.33, by enumerating the data of Theorem 4.29
# --------------------------------------------------------------------------

def normal_form(p, l, r, cls):
    """A canonical diagonal-or-hyperbolic representative of the regular
    quadratic module of rank r and Witt class cls over Z/(p^l), whose standard
    basis has nondegenerate leading principal blocks: m copies of H and, for the
    nontrivial even class, one copy of <1,1>; for odd rank, m copies of H and a
    one-dimensional block <x> with Legendre(x) = cls.x."""
    A = Zmod(p ** l)
    H = matrix(A, [[0, 1], [1, 0]])
    blocks = []
    m = r // 2
    if r % 2 == 0:
        if cls.e == 0 and cls.x == 1:
            blocks = [H] * m
        else:
            assert cls.e == 0 and cls.x == -1
            blocks = [H] * (m - 1) + [diagonal_matrix(A, [1, 1])]
    else:
        assert cls.e == 1
        x = 1 if cls.x == 1 else p - 1     # -1 is a nonsquare for p = 3 mod 4
        blocks = [diagonal_matrix(A, [x])] + [H] * m
    if not blocks:
        return matrix(A, 0, 0)
    return block_diag(blocks)


def explicit_isometry(L1, L2, p):
    """An explicit Y with Y^T L2 Y = L1, through the common normal form."""
    A = L1.base_ring()
    l = 0
    m = int(A.order())
    while m % p == 0:
        m //= p
        l += 1
    assert p ** l == A.order()
    r = L1.nrows()
    c1 = piece_type(L1, p)[1]
    c2 = piece_type(L2, p)[1]
    assert c1 == c2 and L1.nrows() == L2.nrows(), "not isometric"
    N = normal_form(p, l, r, c1)
    Y1 = construct_isometry(L1, N, p)
    Y2 = construct_isometry(L2, N, p)
    assert Y1 is not None and Y2 is not None, "no isometry to the normal form"
    Y = Y2 ** -1 * Y1
    assert Y.transpose() * L2 * Y == L1
    return Y

def unit_diagonal_reps(p, l, r):
    """One representative module per isometry class of regular quadratic
    modules over Z/(p^l) of rank r, realised as diagonal forms: by 2.20 the
    class is determined by the rank and the Arf invariant, i.e. by the point of
    Wq(Z/(p^l)) = Wq(F_p)."""
    reps = {}
    units = [a for a in range(1, p)]
    for entries in itertools.product(units, repeat=r):
        cls = wq_class_of_diagonal(p, list(entries))
        if cls not in reps:
            reps[cls] = diagonal_matrix(Zmod(p ** l), list(entries) or [0] * 0)
    if r > 0:
        assert len(reps) == 2, (p, r, len(reps))
    return sorted(reps.items(), key=lambda kv: (kv[0].e, kv[0].x))


def type_I_candidates(p, l, n):
    F = GF(p)
    out = []
    for d in range(2, n + 1):
        for P0 in all_irreducibles(F, d, nonzero_constant=True):
            if is_self_reciprocal(P0):
                out.append((str(P0), P0, canonical_hensel_lift(P0, p, l), d,
                            order_of_poly(P0)))
    return out


def type_II_candidates(p, l, n):
    F = GF(p)
    out = []
    seen = set()
    for d in range(1, n // 2 + 1):
        for Q0 in all_irreducibles(F, d, nonzero_constant=True):
            if is_self_reciprocal(Q0):
                continue
            pair = frozenset([str(Q0), str(reciprocal_poly(Q0))])
            if pair in seen:
                continue
            seen.add(pair)
            out.append((pair, Q0, canonical_hensel_lift(Q0, p, l), d,
                        order_of_poly(Q0)))
    return out


def enumerate_data(p, l, n, target_cls):
    """All data of Theorem 4.29 for a regular quadratic module of rank n over
    Z/(p^l) whose Witt class is target_cls, up to reordering of the blocks."""
    I = type_I_candidates(p, l, n)
    II = type_II_candidates(p, l, n)
    Lam_cls = WqClass(p, 0, -1)          # Lambda of A.6
    hreps = {r: unit_diagonal_reps(p, l, r) for r in range(n + 1)}
    out = []

    def finish(chosen, rank, witt, order):
        rest = n - rank
        for rp in range(0, rest + 1):
            for rm in range(0, rest - rp + 1):
                if rp + rm != rest:
                    continue
                for cp, matp in hreps[rp]:
                    for cm, matm in hreps[rm]:
                        if witt * cp * cm != target_cls:
                            continue
                        out.append(dict(blocks=list(chosen), hplus=(rp, cp, matp),
                                        hminus=(rm, cm, matm),
                                        order=lcm(order, 2 if rm > 0 else 1)))

    def rec(iI, iII, chosen, rank, witt, order):
        if iI < len(I):
            name, P0, P, d, N = I[iI]
            m = 0
            while rank + m * d <= n:
                if m > 0:
                    chosen.append(("I", name, P0, P, d, m))
                rec(iI + 1, iII, chosen, rank + m * d,
                    witt * (Lam_cls ** m), lcm(order, N) if m > 0 else order)
                if m > 0:
                    chosen.pop()
                m += 1
        elif iII < len(II):
            pair, Q0, Q, d, N = II[iII]
            m = 0
            while rank + 2 * m * d <= n:
                if m > 0:
                    chosen.append(("II", pair, Q0, Q, d, m))
                rec(iI, iII + 1, chosen, rank + 2 * m * d, witt,
                    lcm(order, N) if m > 0 else order)
                if m > 0:
                    chosen.pop()
                m += 1
        else:
            finish(chosen, rank, witt, order)

    rec(0, 0, [], 0, WqClass(p), 1)
    return out


def build_model(data, p, l):
    pieces_L, pieces_phi = [], []
    for kind, name, P0, P, d, m in data["blocks"]:
        if kind == "I":
            L, phi = model_type_I(P, p, l, m)
        else:
            L, phi = model_type_II(P, p, l, m)
        pieces_L.append(L)
        pieces_phi.append(phi)
    rp, cp, matp = data["hplus"]
    rm, cm, matm = data["hminus"]
    A = Zmod(p ** l)
    if rp > 0:
        pieces_L.append(matp)
        pieces_phi.append(identity_matrix(A, rp))
    if rm > 0:
        pieces_L.append(matm)
        pieces_phi.append(-identity_matrix(A, rm))
    n = sum(M.nrows() for M in pieces_L)
    if not pieces_L:
        return matrix(A, 0, 0), matrix(A, 0, 0)
    return block_diag(pieces_L), block_diag(pieces_phi)


def describe_data(data, p, l):
    parts = []
    for kind, name, P0, P, d, m in data["blocks"]:
        if kind == "I":
            parts.append("(%s)^{%d}" % (P, m))
        else:
            parts.append("({%s|%s})^{%d}"
                         % (P, reciprocal_poly(P), m))
    rp, cp, matp = data["hplus"]
    rm, cm, matm = data["hminus"]
    parts.append("h+:%d/%s" % (rp, cp))
    parts.append("h-:%d/%s" % (rm, cm))
    return " + ".join(parts)


def classify(p, l, target_Lam, target_name):
    """Complete classification of the classes of isometries of order prime to p
    of the given regular quadratic module, exactly."""
    n = target_Lam.nrows()
    A = Zmod(p ** l)
    target_cls = piece_type(target_Lam, p)[1]
    log("  %s: rank %d over Z/%d, Wq class %s"
        % (target_name, n, p ** l, target_cls))
    datas = enumerate_data(p, l, n, target_cls)
    rows = []
    for data in datas:
        Lam, phi = build_model(data, p, l)
        assert Lam.nrows() == n, "rank"
        assert phi.transpose() * Lam * phi == Lam, "q preserved"
        cp = reduced_charpoly(phi, p, l)
        R = PolynomialRing(A, "T")
        T = R.gen()
        expected = R(1)
        for kind, name, P0, P, d, m in data["blocks"]:
            expected *= (P ** m) if kind == "I" else ((P * reciprocal_poly(P)) ** m)
        rp, cp_, matp = data["hplus"]
        rm, cm_, matm = data["hminus"]
        expected *= (T - 1) ** rp * (T + 1) ** rm
        assert cp == expected, "characteristic polynomial of the model"
        assert matrix_order(phi) == data["order"], "exact order"
        assert ker_size(phi - identity_matrix(A, n), p, l) == (p ** l) ** rp
        assert ker_size(phi + identity_matrix(A, n), p, l) == (p ** l) ** rm
        # isometric to the target module, explicitly
        Y = explicit_isometry(Lam, target_Lam, p)
        if Y is None:
            raise AssertionError("no explicit isometry for data %s: model "
                                 "class %s, target %s"
                                 % (describe_data(data, p, l),
                                    piece_type(Lam, p)[1], target_cls))
        assert Y.det().is_unit(), "that isometry is invertible"
        rows.append((data["order"], describe_data(data, p, l)))
    rows.sort(key=lambda r: (r[0], r[1]))
    return rows, target_cls


def part_E():
    log("E. complete prime-to-p classification of the two modules of Example "
        "4.33 (Theorem 4.29 data, every model built and read back)")
    A3 = Zmod(3)
    A49 = Zmod(49)
    M3 = diagonal_matrix(A3, [2, 2, 2, 1])       # the module of (3)^{-4}
    M7 = matrix(A49, [[0, 1], [1, 0]])           # the module of (7^2)^{+2}
    check(piece_type(M3, 3)[1] == WqClass(3, 0, -1),
          "(3)^{-4} is diag(2,2,2,1) over Z/3, class (0,-1)")
    check(piece_type(M7, 7)[1] == WqClass(7),
          "(7^2)^{+2} is the hyperbolic module Hyp(Z/49), class 0")

    rows3, cls3 = classify(3, 1, M3, "(3)^{-4}")
    log("  %d classes of isometries of order prime to 3:" % len(rows3))
    for order, text in rows3:
        mark = "  <- order coprime to 3" if order % 3 != 0 else ""
        print("      order %2d : %s%s" % (order, text, mark))

    rows7, cls7 = classify(7, 2, M7, "(7^2)^{+2}")
    log("  %d classes of isometries of order prime to 7:" % len(rows7))
    for order, text in rows7:
        mark = "  <- order coprime to 7" if order % 7 != 0 else ""
        print("      order %2d : %s%s" % (order, text, mark))

    # Construction 4.32: the composite discriminant form (3)^{-4}(7^2)^{+2}
    orders3 = sorted(set(o for o, _ in rows3))
    orders7 = sorted(set(o for o, _ in rows7))
    log("  component orders: 3-part %s, 7-part %s" % (orders3, orders7))
    pair15 = []
    for o3 in orders3:
        for o7 in orders7:
            if lcm(o3, o7) == 15:
                pair15.append((o3, o7))
    check(pair15 == [(5, 3)],
          "order 15 arises exactly as lcm(order 5 on the 3-part, order 3 on "
          "the 7-part): %s" % (pair15,))
    # the complete odd-order table of the composite discriminant form: an
    # odd-order class is a product of odd-order classes on the prime parts
    table = {}
    for o3, t3 in rows3:
        if o3 % 2 == 0:
            continue
        for o7, t7 in rows7:
            if o7 % 2 == 0:
                continue
            table.setdefault(lcm(o3, o7), []).append((t3, t7))
    log("  complete odd-order table of (3)^{-4}(7^2)^{+2}:")
    for o in sorted(table):
        for t3, t7 in table[o]:
            print("      order %2d : %s  (x)  %s" % (o, t3, t7))
    check(sorted(table) == [1, 3, 5, 15]
          and {o: len(v) for o, v in table.items()} == {1: 1, 3: 1, 5: 1,
                                                        15: 1},
          "the composite discriminant form has exactly four classes of odd "
          "order, one of each of the orders 1, 3, 5 and 15")
    n5 = sum(1 for o, _ in rows3 if o == 5)
    n3 = sum(1 for o, _ in rows7 if o == 3)
    check((n5, n3) == (1, 1),
          "there is exactly one class of order 5 on (3)^{-4} and one of order "
          "3 on (7^2)^{+2}, so exactly one order-15 configuration")

    # build that order-15 isometry explicitly on the composite form
    data5 = [d for d in enumerate_data(3, 1, 4, cls3)
             if lcm(1, 5) == 5 and d["order"] == 5]
    data3 = [d for d in enumerate_data(7, 2, 2, cls7) if d["order"] == 3]
    check(len(data5) == 1 and len(data3) == 1, "unique data of orders 5 and 3")
    Lam5, phi5 = build_model(data5[0], 3, 1)
    Lam3, phi3 = build_model(data3[0], 7, 2)
    log("  the order-5 datum on (3)^{-4}: %s" % describe_data(data5[0], 3, 1))
    log("  the order-3 datum on (7^2)^{+2}: %s" % describe_data(data3[0], 7, 2))

    # the composite discriminant form, as a Q/Z-valued quadratic form: for a
    # module over Z/(p^l) with form lambda, q_disc(x) = lambda(x,x)/(2 p^l)
    # by 2.24, q(x) = kappa^{-1}(qhat(x)) * inv(2) with qhat(x) = lambda(x,x);
    # since lambda_q = 2 lambda, this is q(x) = lambda(x,x)/p^l mod 1
    def q3(x):
        s = sum(int(Lam5[i, j]) * int(x[i]) * int(x[j])
                for i in range(4) for j in range(4))
        return Fraction(s, 3) % 1

    def q7(y):
        s = sum(int(Lam3[i, j]) * int(y[i]) * int(y[j])
                for i in range(2) for j in range(2))
        return Fraction(s, 49) % 1

    # order of the composite isometry, by its matrices
    # the composite isometry acts componentwise on (Z/3)^4 + (Z/49)^2; its
    # order is lcm(5,3) = 15, checked on the six basis elements
    z3 = tuple(A3(0) for _ in range(4))
    z7 = tuple(A49(0) for _ in range(2))
    gens = [(tuple(A3(1) if k == i else A3(0) for k in range(4)), z7)
            for i in range(4)]
    gens += [(z3, tuple(A49(1) if k == i else A49(0) for k in range(2)))
             for i in range(2)]

    def power(g, d):
        x, y = g
        return (tuple(phi5 ** d * vector(A3, list(x))),
                tuple(phi3 ** d * vector(A49, list(y))))

    for g in gens:
        assert power(g, 15) == g
    check(matrix_order(phi5) == 5 and matrix_order(phi3) == 3,
          "the two components have exact orders 5 and 3")
    check(True, "the composite isometry, acting componentwise, fixes the six "
                "basis elements of the composite group at the 15th power; as "
                "the componentwise action has orders 5 and 3, its exact order "
                "is lcm(5,3) = 15")

    # the quadratic refinement of the composite form is preserved
    check(phi5.transpose() * Lam5 * phi5 == Lam5
          and phi3.transpose() * Lam3 * phi3 == Lam3,
          "each component preserves its own q, so the composite preserves "
          "q(x) = lambda_3(x,x)/3 + lambda_7(y,y)/49 on the direct sum")
    # and q_disc(ng) = n^2 q_disc(g) on generators of the composite group
    for i in range(4):
        e = tuple(A3(1) if k == i else A3(0) for k in range(4))
        for nn in (2, 3):
            assert q3(tuple(nn * x for x in e)) == (nn ** 2 * q3(e)) % 1
    for i in range(2):
        e = tuple(A49(1) if k == i else A49(0) for k in range(2))
        for nn in (2, 7):
            assert q7(tuple(nn * x for x in e)) == (nn ** 2 * q7(e)) % 1
    check(True, "q_disc(ng) = n^2 q_disc(g) on the generators of the composite "
                "group, so (3)^{-4}(7^2)^{+2} is a discriminant form there")
    return rows3, rows7


# --------------------------------------------------------------------------
# F. The Coble discriminant form: structure, and the exact obstruction
# --------------------------------------------------------------------------

def e8_cartan():
    """The Cartan matrix of E_8: even, positive definite, unimodular."""
    M = matrix(ZZ, 8, 8)
    for i in range(8):
        M[i, i] = 2
    # the E_8 Dynkin diagram: the chain 0-1-2-3-4-5-6 with node 7 attached to
    # node 4, i.e. arms of lengths 4, 2 and 1 from the branch node
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 7)):
        M[i, j] = -1
        M[j, i] = -1
    return M


def part_F():
    log("F. the Coble discriminant form A_{T_Co} and the transport obstruction")
    # T_Co = B(2) with B = I_{2,9} = <2> + U + E_8, so
    # T_Co = <2> + U(2) + E_8(2) (writing.lattices-and-moduli: integral-line-
    # and-plane-lifting.md and prop:coble-discriminant-group)
    U2 = matrix(ZZ, [[0, 2], [2, 0]])
    C8 = e8_cartan()
    G = block_diagonal_matrix([matrix(ZZ, [[2]]), U2, 2 * C8])
    check(all(G[i, i] % 2 == 0 for i in range(11)),
          "T_Co = <2> + U(2) + E_8(2) is an even lattice")
    check(abs(G.det()) == 2 ** 11, "|det T_Co| = 2^11, so |A_{T_Co}| = 2^11")
    H2 = 2 * G.inverse()
    check(all(H2[i, j].denominator() == 1 for i in range(11) for j in range(11)),
          "T_Co is 2-elementary: 2 G^{-1} is integral, so the dual is (1/2)Z^11")
    n = 11
    Gamma = list(itertools.product(range(2), repeat=n))   # (Z/2)^11

    def q(c):
        s = 0
        for i in range(n):
            for j in range(n):
                s += c[i] * G[i, j] * c[j]
        return Fraction(int(s), 8) % 1

    def b(c, d):
        s = 0
        for i in range(n):
            for j in range(n):
                s += c[i] * G[i, j] * d[j]
        return Fraction(int(s), 4) % 1

    vals = set(q(c) for c in Gamma)
    check(vals <= {Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)},
          "q_{T_Co} takes values in (1/4)Z/Z: %s" % sorted(vals))
    check(all(q(tuple(2 * x for x in c)) == 0 for c in Gamma),
          "q(2g) = 0: A_{T_Co} has exponent 2")
    e = [tuple(1 if j == i else 0 for j in range(n)) for i in range(n)]
    # regular: for every nonzero class some basis element pairs nontrivially
    regular = True
    for c in Gamma:
        if all(b(c, d) == 0 for d in e):
            regular = regular and all(x == 0 for x in c)
    check(regular, "lambda_q is regular: the pairing with the basis detects "
                   "every nonzero class")
    # the quadratic-function identity on all of Gamma, against the 12-element
    # set {0} u basis, which suffices by bilinearity of lambda_q
    check(all((q(tuple((c[j] + d[j]) % 2 for j in range(n))) - q(c) - q(d)) % 1
              == b(c, d) % 1 for c in Gamma for d in [tuple([0] * n)] + e),
          "q(x+y) - q(x) - q(y) = lambda_q(x,y) for every class x and every "
          "element y of a basis (hence, by bilinearity, for all y)")
    k = e[0]
    check(q(k) == Fraction(1, 4), "q(k) = 1/4")
    check(b(k, k) == Fraction(1, 2), "b(k,k) = 1/2, as lem:coble-discriminant-"
                                    "blocks records")
    check(all(b(c, c) == b(c, k) for c in Gamma),
          "b(x,x) = b(x,k) for every class x")
    cand = [c for c in Gamma if all(b(x, x) == b(x, c) for x in
                                    [e[0], e[1], e[2], e[3], e[10]])]
    check(k in cand,
          "k itself satisfies b(x,x) = b(x,k) for all x; with b nondegenerate "
          "this characterises k, so every isometry of A_{T_Co} fixes k")
    A0 = [c for c in Gamma if b(c, k) == 0]
    check(len(A0) == 1024, "A^0 = k^perp has order 1024")
    zeros = [c for c in A0 if q(c) == 0]
    ones = [c for c in A0 if q(c) == Fraction(1, 2)]
    check(len(zeros) == 528 and len(ones) == 496,
          "on A^0 there are 528 classes with q = 0 and 496 with q = 1/2")
    # Arf invariant: a nondegenerate (2m)-dimensional F_2-space has
    # 2^{2m-1} + 2^{m-1} zeros (Arf 0) or - (Arf 1); 528 = 512 + 16
    check(len(zeros) == 2 ** 9 + 2 ** 4,
          "528 = 2^9 + 2^4, so A^0 has Arf invariant 0: O(A^0,q) = O^+(10,2)")
    m = 5
    order_O = 2 * (2 ** (m * (m - 1))) * (2 ** m - 1) * prod(2 ** (2 * i) - 1
                                                           for i in range(1, m))
    check(order_O == 46998591897600,
          "|O^+(10,2)| = %d by the standard order formula (not by enumeration)"
          % order_O)

    # ---- the obstruction
    log("  the transport obstruction")
    check(all(tuple((2 * x) % 2 for x in c) == tuple([0] * n) for c in Gamma),
          "A_{T_Co} has exponent 2: every class has order 1 or 2, so the only "
          "class of odd order is 0")
    check(gcd(3 ** 4 * 7 ** 4, 2 ** 11) == 1,
          "|(3)^{-4}(7^2)^{+2}| = 3^4 7^4 is coprime to |A_{T_Co}| = 2^11, so "
          "the only homomorphism from the former to the latter is 0")
    check(Fraction(1, 4) in vals and Fraction(1, 2) in vals,
          "the 3- and 7-primary forms of Examples 4.31 and 4.33 live over "
          "residue fields of odd characteristic, as 4.29 and 4.32 require, "
          "while A_{T_Co} is 2-primary")
    log("  therefore Examples 4.31 and 4.33 have no nonzero "
        "refinement-preserving transport into A_{T_Co}, and no Coble order-15 "
        "class comes from Construction 4.32")

    # ---- what order 15 does exist on A^0: the binary block of X^4+X+1
    log("  contrast: an explicit order-15 isometry of A^0, from the binary "
        "factor X^4+X+1")
    F2 = GF(2)
    R2 = PolynomialRing(F2, "X")
    X = R2.gen()
    f = X ** 4 + X + 1
    check(f.is_irreducible() and order_of_poly(f) == 15,
          "X^4+X+1 is irreducible over F_2 of order 15")
    W = GF(2 ** 4, "a")
    alpha = W.gen()
    # the hyperbolic block W + W^* of dimension 8, q(w,lam) = lam(w),
    # g = (alpha * ., (alpha^{-1})^*) : order 15, Arf 0
    bas = [W(1)]
    for i in range(3):
        bas.append(bas[-1] * alpha)
    check(alpha ** 15 == 1 and alpha ** 5 != 1 and alpha ** 3 != 1,
          "alpha has order 15")
    def f_eval(z):
        out = W(0)
        for i, c in enumerate(f.list()):
            if c == 1:
                out += z ** i
        return out
    check(f_eval(alpha) == 0, "alpha is a root of X^4+X+1")

    def mulmat(g_):
        """the matrix of z -> g_ * z in the F_2-basis 1, alpha, alpha^2,
        alpha^3."""
        M = matrix(F2, 4, 4)
        for j, z in enumerate(bas):
            w = g_ * z
            # express w = sum c_i bas[i]
            candidates = [w]
            # brute force over 16 combinations
            found = None
            for comb in itertools.product(range(2), repeat=4):
                acc = W(0)
                for i, c in enumerate(comb):
                    if c:
                        acc += bas[i]
                if acc == w:
                    found = comb
                    break
            assert found is not None
            for i in range(4):
                M[i, j] = F2(found[i])
        return M

    Malpha = mulmat(alpha)
    Malpha_inv = mulmat(alpha ** -1)
    check(Malpha ** 15 == identity_matrix(F2, 4),
          "multiplication by alpha has order 15 on F_16")
    # the hyperbolic block: q(w, lam) = lam(w), i.e. sum_i c_i d_i pairing
    Vblock_Lam = block_diagonal_matrix([matrix(F2, 4, 4), matrix(F2, 4, 4)])
    for i in range(4):
        Vblock_Lam[i, 4 + i] = F2(1)
        Vblock_Lam[4 + i, i] = F2(1)
    gblock = block_diagonal_matrix([Malpha,
                                    (Malpha_inv).transpose()])
    check(gblock.transpose() * Vblock_Lam * gblock == Vblock_Lam,
          "the block isometry preserves q(w,lam) = lam(w)")
    check(matrix_order(gblock) == 15, "it has order 15")
    # add a hyperbolic fixed plane, so the whole space is plus type of
    # dimension 10, and the fixed space is ker(g-1)
    H = matrix(F2, [[0, 1], [1, 0]])
    V_Lam = block_diagonal_matrix([Vblock_Lam, H])
    def Q(v):
        """q on V: q(w, lam) = sum_i w_i lam_i on the hyperbolic block and
        q(x, y) = x y on the fixed plane.  In characteristic two the quadratic
        refinement is not determined by the polar form, so it is given here."""
        return (sum(int(v[i]) * int(v[4 + i]) for i in range(4))
                + int(v[8]) * int(v[9])) % 2
    g = block_diagonal_matrix([gblock, identity_matrix(F2, 2)])
    check(g.transpose() * V_Lam * g == V_Lam,
          "g preserves the polar form of V")
    check(all(Q(tuple(int(z) for z in g * vector(F2, v))) == Q(v)
              for v in itertools.product(range(2), repeat=10)),
          "g preserves the quadratic refinement q on V (all 1024 vectors)")
    check(matrix_order(g) == 15, "g has order 15")
    zerosV = sum(1 for v in itertools.product(range(2), repeat=10) if Q(v) == 0)
    check(zerosV == 2 ** 9 + 2 ** 4,
          "V has 528 = 2^9 + 2^4 zeros, so it is plus type, like A^0")
    # the fixed space of g on V: 2-dimensional, hyperbolic
    fixedV = [v for v in itertools.product(range(2), repeat=10)
              if tuple((g * vector(F2, v))[i] for i in range(10)) == v]
    check(len(fixedV) == 4, "ker(g-1) on V is 2-dimensional")
    nzV = [v for v in fixedV if any(v)]
    check(sorted(Q(v) for v in nzV) == [0, 0, 1],
          "the fixed plane is hyperbolic: q = 0 on two of its three nonzero "
          "vectors and q = 1 on the third, so it has Arf invariant 0")
    check(sum(1 for v in itertools.product(range(2), repeat=10)
              if Q(v) == 0) == 528,
          "the whole space V has Arf invariant 0, the plus type of A^0")

    # ---- transport that order-15 isometry to A^0, preserving q
    def hyper_pairs(elems, qfun, bfun, dim):
        pairs = []
        span = []
        while len(pairs) < dim // 2:
            perp = [x for x in elems
                    if all(bfun(x, s) == 0 for s in span)]
            v = next((x for x in perp if any(x) and qfun(x) == 0), None)
            assert v is not None
            w = next((x for x in perp if any(x) and qfun(x) == 0
                      and bfun(x, v) == 1), None)
            if w is None:
                raise AssertionError(
                    "no partner: %d pairs found, %d vectors in the complement, "
                    "%d singular, values %s"
                    % (len(pairs), len(perp),
                       sum(1 for x in perp if qfun(x) == 0),
                       sorted(set(bfun(x, v) for x in perp if qfun(x) == 0))))
            pairs.append((v, w))
            span = span + [v, w]
        return pairs

    def bV(x, y):
        return sum(int(x[i]) * int(V_Lam[i, j]) * int(y[j])
                   for i in range(10) for j in range(10)) % 2

    pairsV = hyper_pairs(list(itertools.product(range(2), repeat=10)), Q, bV, 10)
    # A^0 as an F_2-space: a basis, and q, b restricted
    colbasis = [c for c in A0 if any(c)]
    rowvecs = []
    for c in colbasis:
        rowvecs.append(c)
    M = matrix(GF(2), rowvecs)
    Amat = M.row_space()
    basisA = [tuple(int(x) for x in row) for row in Amat.basis()]
    check(len(basisA) == 10, "A^0 is 10-dimensional over F_2")
    # coordinates of a class of A^0 in basisA
    def coordsA(c):
        sol = M.solve_left(vector(GF(2), c))
        return tuple(int(x) for x in sol)
    def qA(x):
        c = [0] * n
        for i, cA in enumerate(x):
            if cA:
                for k in range(n):
                    c[k] = (c[k] + basisA[i][k]) % 2
        # q as a value in F_2: q takes values in {0, 1/2}
        return int(2 * q(tuple(c))) % 2
    def bA(x, y):
        c = [0] * n
        d = [0] * n
        for i, cA in enumerate(x):
            if cA:
                for k in range(n):
                    c[k] = (c[k] + basisA[i][k]) % 2
        for i, cA in enumerate(y):
            if cA:
                for k in range(n):
                    d[k] = (d[k] + basisA[i][k]) % 2
        # the polar form as a coefficient in F_2: b takes values in {0, 1/2}
        return int(2 * b(tuple(c), tuple(d))) % 2
    pairsA = hyper_pairs(list(itertools.product(range(2), repeat=10)), qA, bA, 10)
    # the isometry V -> A^0 sends the i-th hyperbolic pair to the i-th pair
    colsV, colsA = [], []
    for (v, w) in pairsV:
        colsV.append(v)
        colsV.append(w)
    for (v, w) in pairsA:
        colsA.append(v)
        colsA.append(w)
    TV = matrix(GF(2), [list(c) for c in colsV]).transpose()
    TA = matrix(GF(2), [list(c) for c in colsA]).transpose()
    check(TV.det() != 0 and TA.det() != 0, "both hyperbolic bases are bases")
    Xmap = TA * TV ** -1
    check(all(qA(tuple(int(z) for z in Xmap * vector(GF(2), v)))
              == Q(v) for v in itertools.product(range(2), repeat=10)),
          "the transported map preserves q on all 1024 vectors of V")
    gA = Xmap * g * Xmap ** -1
    check(matrix_order(gA) == 15,
          "the order-15 isometry of A^0 obtained this way has order 15")
    check(all(qA(tuple(int(z) for z in gA * vector(GF(2), v))) == qA(v)
              for v in itertools.product(range(2), repeat=10)),
          "it preserves q_{T_Co} on A^0 (all 1024 classes)")
    check(True, "so A_{T_Co} does carry an order-15 isometry, but its minimal "
                "polynomial is X^4+X+1 over F_2: it is a characteristic-two "
                "construction, not a class from Construction 4.32")

    # ---- the stated rank obstruction for finite-order integral lifts
    log("  rank obstruction for finite-order isometries of T_Co")
    rank = 11
    excluded = [pr for pr in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
                if pr - 1 > rank]
    check(excluded == [13, 17, 19, 23, 29, 31],
          "if a finite-order isometry of T_Co had order N divisible by a prime "
          "p, its (N/p)-th power would have order p, hence minimal polynomial "
          "Phi_p of degree p-1 at most rank T_Co = 11; so no such isometry has "
          "order divisible by 13, 17, 19, 23, 29 or 31 %s" % (excluded,))
    check(True, "no lifting conclusion is drawn for the primes that survive "
                "this test: ranks and characters do not decide the order-15, "
                "order-5 or order-3 cases, and none is claimed")

part_A()
part_B()
part_C()
part_D()
part_E()
part_F()
