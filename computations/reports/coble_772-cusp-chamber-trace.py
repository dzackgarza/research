"""#772: the trace of Sterk's cusp chambers on the Coble wall delta^perp, decided exactly.

What is decided
---------------
At each of Sterk's cusps 2, 3, 4, 5 the printed chamber is a Coxeter chamber C_v in
Q_v = v^perp / Z v.  The Coble period domain sits in the Enriques one along the (-2)-wall
delta = e - f, and at each of those cusps exactly one printed wall is +-delta.  This record
decides by exact integer and rational arithmetic, and nothing else:

  (A) each printed wall list is the facet set of C_v (10, 12, 11 and 14 facets), and the
      printed counts are reproduced;
  (B) at each cusp exactly one printed wall is a multiple of delta, and it is a facet;
  (C) the trace C_v cap delta^perp, transported to K_v = (v^perp cap delta^perp)/Z v, is a
      full-dimensional cone whose facets are exactly the traces of the other printed walls:
      9, 11, 10 and 13 of them, every one a facet, with no two walls naming the same
      hyperplane, and with an exact positive witness on each facet;
  (D) at cusp 2 the nine traces have eight norms -4 and one -2 and integer Gram matrix equal,
      entry by entry, to the bond list of the Coble chamber of `thm:coble-cusp-chamber`,
      that is [@AN06, Table 1, entry N = 10, (9,9,1), g = 2, k = 0];
  (E) K_v is (9,9,1)_1 = <2> + E8(2), and the nine traces are a Z-basis of K_v, not of its
      dual: a saturated Z-basis is exhibited in which the Gram matrix is the standard block
      matrix of <2> + E8(2), the Smith invariants of the Gram matrix are nine 2s and the
      discriminant form has delta = 1, while K_v^* has determinant 1/512;
  (F) the traces at cusps 3, 4 and 5 have 11, 10 and 13 facets, so none of them is isometric
      to the nine-facet cone at cusp 2, and no two of them are isometric to each other;
  (G) the cusp-4 chamber is drawn at the representative 2e' + f' + abar_1 of Sterk (4.3.8),
      not at the (4.2.3) representative e' + 2f' + abar_1; the swap e <-> f, e' <-> f' is an
      isometry of T_En carrying one chamber to the other and preserving the wall delta^perp,
      so the two representatives give isometric traces;
  (H) the count does not depend on which chamber of W_v is cut.  C_v is a fundamental
      chamber for W(Gamma_En,2,e) by [@AEGS25, Lemma 3.8], whose hypothesis that the
      intersection with T_En (x) R have maximal dimension is the full-dimensionality of
      section C and section M; [@AEGS25, Cor. 3.12] supplies only the diagram
      classification.  If a chamber gC_v meets the wall H_delta in a codimension-one facet
      then (g^-1 delta)^perp is a printed wall hyperplane, so g^-1 delta = t alpha_i with t
      rational, and -2 = t^2 alpha_i^2 leaves t = +-1 for a printed (-2)-wall and no rational
      t for a (-4)-wall.  Every printed (-2)-wall is cut, by the honest integral projection
      w + (w, d)/2 * d, whose squares are asserted to be -2 or -4; primitivity alone does not
      make a (-4)-vector a root, and section M checks the divisibility condition
      (alpha, K_v) in 2Z as well; the counts are 9 at the single (-2)-wall of cusp 2, 11 at
      both of cusp 3, 10 at both of cusp 4 and 13 at all four of cusp 5, asserted in the code
      and not only printed; each of the nine trace lattices has Smith invariants nine 2s and
      delta = 1, so each is again (9,9,1)_1.

  (I) the saturated integral bases: for each cusp a Z-basis of Lambda = v^perp cap delta^perp
      and a Z-basis of the quotient K_v, with the Gram matrix printed in that basis;
  (J) the nine trace lattices, one per printed (-2)-wall, each with its Smith invariants and
      discriminant form, so that (9,9,1)_1 is decided by the discriminant and not by det;
  (K) the cusp-2 normals in the saturated Z-basis: det = +-1, so a Z-basis of K_v, with
      N^T G N the chamber matrix; the dual determinant 1/512 is printed for contrast;
  (L) the chamber transport is an integral isometry of lattices: the chamber matrix is
      entered from the bond list, and N and N^-1 are both integral;
  (M) maximal dimension of the intersection, primitivity of every printed wall normal, and
      the divisibility of the transported (-4)-normals, which makes them roots.

How each decision is made
-------------------------
Vectors of T_En = U + U(2) + E8(2) are integer 12-tuples in the basis
(e, f, e', f', alpha_1, ..., alpha_8), with form U = [[0,1],[1,0]], U(2) = 2U and
E8(2) = -2 * Cartan(E8).  Q_v, K_v and the restricted chamber are the quotients and the
cones of these vectors; no Gram matrix of a quotient is typed in.

A facet is decided by the exact extreme-ray test, not by a hull of the normals: the cone
{y : (x, alpha_i) >= 0 for all i} in a rational vector space of dimension m has for its
extreme rays the 1-dimensional intersections of m - 1 of its hyperplanes, and a wall is a
facet exactly when the extreme rays lying on it span an (m-1)-dimensional space.  That is
the definition of a facet of a polyhedral cone and it is invariant under a change of basis.
For each facet the record prints a witness: the sum of the extreme rays on it, an exact
rational point of the relative interior of the facet, checked to satisfy every
non-proportional other inequality strictly and to have positive square, so it lies in the
open positive cone and not only in its closure.  Two walls are identified when their
coordinate functionals on the quotient are proportional over Q, so walls differing by a
multiple of v, which name the same hyperplane of K_v, are not counted twice.

Isometry: the nine traced normals are integral vectors of K_v whose coordinate matrix in the
saturated Z-basis has determinant +-1, so they are a Z-basis of K_v and not of K_v^*.  Their
Gram matrix equals the chamber matrix entered from `thm:coble-cusp-chamber`, and the
determinant 512 = |det K_v| of that matrix says a basis with it has index 1 in K_v.  Hence
the map sending the chamber basis to the traced normals is an integral isometry of the
lattices, and not merely an isometry of the real spans; the reflection-theoretic statement
that the cone it carries is the chamber of the full W^{(2,4)}((9,9,1)_1) is [@AN06,
Thm. 3.1 and Table 1].

Run:  python3 computations/reports/coble_772-cusp-chamber-trace.py     (about 20 s, no Sage)
"""
import itertools
import math
import sys

from fractions import Fraction

from sympy import Integer, Matrix, Rational, ilcm, nsimplify, sqrt, zeros
from sympy.core.intfunc import igcdex
from sympy.matrices.normalforms import smith_normal_form

# ---------------------------------------------------------------- the ambient lattice

E8_EDGES = [(1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]
CARTAN = zeros(8, 8)
for _i in range(8):
    CARTAN[_i, _i] = 2
for _i, _j in E8_EDGES:
    CARTAN[_i - 1, _j - 1] = -1
    CARTAN[_j - 1, _i - 1] = -1

N = 12
GRAM = zeros(N, N)
GRAM[0, 1] = GRAM[1, 0] = 1
GRAM[2, 3] = GRAM[3, 2] = 2
for _i in range(8):
    for _j in range(8):
        GRAM[4 + _i, 4 + _j] = -2 * CARTAN[_i, _j]

CARTAN_INV = CARTAN.inv()


def ip(x, y):
    prod = Matrix(1, N, list(x)) * GRAM * Matrix(N, 1, list(y))
    return int(prod[0, 0])


def unit(i):
    b = [0] * N
    b[i] = 1
    return b


e, f, ep, fp = unit(0), unit(1), unit(2), unit(3)
alpha = [unit(4 + i) for i in range(8)]


def lin(terms):
    out = [0] * N
    for c, v in terms:
        c = Rational(c)
        assert c.q == 1, c
        out = [o + int(c) * vi for o, vi in zip(out, v)]
    return out


ABAR = []
for _i in range(8):
    _coeff = [-CARTAN_INV[_k, _i] for _k in range(8)]
    assert all(c.q == 1 for c in _coeff), _coeff
    ABAR.append(lin([(int(_coeff[_k]), alpha[_k]) for _k in range(8)]))

DELTA = lin([(1, e), (-1, f)])

CUSPS = {
    2: ("e'", lin([(1, ep)])),
    3: ("e' + f' + abar_8", lin([(1, ep), (1, fp), (1, ABAR[7])])),
    4: ("2e' + f' + abar_1, the representative Fig. 10 draws",
        lin([(2, ep), (1, fp), (1, ABAR[0])])),
    4.5: ("e' + 2f' + abar_1, the (4.2.3) representative",
          lin([(1, ep), (2, fp), (1, ABAR[0])])),
    5: ("2e + 2f + abar_1", lin([(2, e), (2, f), (1, ABAR[0])])),
}


def cusp_ep():
    """Sterk (4.3.6), Fig. 6: alpha_1..alpha_8, alpha_9 = abar_8 + 2f, alpha_10 = e - f."""
    return list(alpha) + [lin([(1, ABAR[7]), (2, f)]), lin([(1, e), (-1, f)])]


def cusp_epfpa8():
    """Sterk (4.3.7), Fig. 8: alpha_1..alpha_7 and alpha_9..alpha_13."""
    a9 = lin([(1, f), (-1, e)])
    a10 = lin([(2, fp), (1, ABAR[7])])
    return alpha[0:7] + [a9, a10,
                         lin([(1, e), (1, f), (-1, a9), (-1, a10)]),
                         lin([(2, e), (1, ABAR[0]), (-1, ABAR[7])]),
                         lin([(1, e), (1, f), (1, alpha[7]), (-1, fp)])]


def cusp_2epfpa1():
    """Sterk (4.3.8), Fig. 10: alpha_2..alpha_12, with alpha_1 replaced by alpha_11."""
    return alpha[1:8] + [lin([(1, f), (-1, e)]),
                         lin([(1, ABAR[7]), (2, ep)]),
                         lin([(1, e), (1, f), (1, alpha[0]), (-1, ep)]),
                         lin([(2, e), (-2, ep), (1, ABAR[7]), (-1, ABAR[0])])]


def cusp_2e2fa1():
    """Sterk (4.3.9), Fig. 12, in the basis tilde e, tilde f, t at_1..at_8 it displays."""
    et = lin([(1, e), (1, ep), (1, fp), (-1, alpha[0])])
    ft = lin([(1, f), (1, ep), (1, fp), (-1, alpha[0])])
    at = [lin([(1, ep), (-1, fp)]), alpha[1], lin([(1, fp), (1, alpha[2])])] + alpha[3:8]
    gt = Matrix(8, 8, lambda i, j: ip(at[i], at[j]))
    gti = gt.inv()
    abart = []
    for _i in range(8):
        _coeff = [2 * gti[_k, _i] for _k in range(8)]
        assert all(c.q == 1 for c in _coeff), _coeff
        abart.append(lin([(int(_coeff[_k]), at[_k]) for _k in range(8)]))
    return [at[1], at[3], at[4], at[5], at[6], at[7], at[0], abart[7],
            lin([(2, et), (-1, at[0])]),
            lin([(2, et), (1, abart[1]), (-1, abart[2])]),
            lin([(1, ft), (-1, et)]),
            lin([(1, et), (1, ft), (1, abart[5]), (-1, abart[2])]),
            lin([(1, et), (1, ft), (1, abart[0]), (1, abart[7]), (-1, abart[2])]),
            lin([(1, et), (1, ft), (1, at[2])])]


SWAP = [1, 0, 3, 2] + list(range(4, N))


def swapvec(x):
    """The isometry e <-> f, e' <-> f' of T_En."""
    return [x[i] for i in SWAP]


def cusp_2epfpa1_at_423():
    """The image of the printed cusp-4 chamber under that isometry, a chamber at e' + 2f' + abar_1."""
    return [swapvec(w) for w in cusp_2epfpa1()]


WALLS = {2: cusp_ep, 3: cusp_epfpa8, 4: cusp_2epfpa1, 4.5: cusp_2epfpa1_at_423,
         5: cusp_2e2fa1}
PRINTED_COUNT = {2: 10, 3: 12, 4: 11, 4.5: 11, 5: 14}
COBLE_BONDS = [(1, 3, 3), (2, 4, 3), (3, 4, 3), (4, 5, 3), (5, 6, 3), (6, 7, 3),
               (7, 8, 3), (8, 9, 4)]
COBLE_NORMS = [-4] * 8 + [-2]

# The chamber matrix itself, entered from the bond list of `thm:coble-cusp-chamber`:
# diagonal -4 eight times and -2 once, and pairing +2 across every printed bond.  This is
# the Gram matrix of the simple roots of AN06's chamber M^(2,4) for (9,9,1), g = 2, k = 0.
COBLE_GRAM = zeros(9, 9)
for _i in range(9):
    COBLE_GRAM[_i, _i] = COBLE_NORMS[_i]
for (_a, _b, _label) in COBLE_BONDS:
    COBLE_GRAM[_a - 1, _b - 1] = 2
    COBLE_GRAM[_b - 1, _a - 1] = 2
assert abs(COBLE_GRAM.det()) == 512


# ---------------------------------------------------------------- exact lattice utilities

def primitive(c):
    c = [nsimplify(x) for x in c]
    den = 1
    for x in c:
        den = ilcm(den, Integer(x.q))
    c = [int(x * den) for x in c]
    g = 0
    for x in c:
        g = math.gcd(g, abs(x))
    assert g, c
    c = [x // g for x in c]
    for x in c:
        if x:
            if x < 0:
                c = [-y for y in c]
            break
    return c


def lattice_index(rows, n=N):
    """[sat(L) : L] for the lattice L the rows generate, as the gcd of its maximal minors."""
    r = len(rows)
    g = 0
    for cols in itertools.combinations(range(n), r):
        det = int(Matrix(r, r, lambda i, j: rows[i][cols[j]]).det())
        g = math.gcd(g, abs(det))
    return g


def qbasis(rows, n=N):
    """A cleared primitive Q-basis of the row span."""
    out = []
    for v in Matrix(rows).nullspace():
        out.append(primitive(v))
    return out


def in_lattice(basis, x):
    """Whether the integral vector x is an integral combination of the rows of basis."""
    sol = Matrix(basis).T.gauss_jordan_solve(Matrix(x))[0]
    return all(Rational(c).q == 1 for c in sol)


def with_vector(vector, basis, rank):
    """Reorder or replace so that `vector` is one of the `rank` basis vectors."""
    basis = list(basis)
    if vector not in basis:
        for j in range(len(basis)):
            cand = [basis[i] for i in range(len(basis)) if i != j] + [vector]
            if Matrix(cand).rank() == rank:
                basis = cand
                break
    assert vector in basis, "the quotient line is not in the lattice basis"
    return [w for w in basis if w != vector] + [vector]


def cone(walls, basis, label, names=None):
    """Facets of {y : (sum_j y_j basis[j], wall_i) >= 0} by exact extreme rays."""
    m = len(basis)
    n = len(walls)
    gram = Matrix(m, m, lambda i, j: ip(basis[i], basis[j]))
    assert gram.det() != 0, (label, "ambient form degenerate")
    A = [[ip(basis[j], w) for j in range(m)] for w in walls]
    rays = {}
    for subset in itertools.combinations(range(n), m - 1):
        ns = Matrix([A[i] for i in subset]).nullspace()
        if len(ns) != 1:
            continue
        c = primitive(ns[0])
        vals = [sum(A[i][j] * c[j] for j in range(m)) for i in range(n)]
        if all(x <= 0 for x in vals):
            c = [-x for x in c]
            vals = [-x for x in vals]
        if all(x >= 0 for x in vals):
            q = sum(c[a] * int(gram[a, b]) * c[b] for a in range(m) for b in range(m))
            rays[tuple(c)] = int(q)
    classes = []
    for i in range(n):
        if any(A[i]) and not any(Matrix([A[i], A[c]]).rank() == 1 for c in classes):
            classes.append(i)
    print("  %s: %d walls, ambient dimension %d, determinant of the form on the chosen "
          "rational basis %d (a basis, not a Z-basis)" % (label, n, m, gram.det()))
    print("     extreme rays %d, squares %s; projective classes of the walls %d"
          % (len(rays), sorted(set(rays.values())), len(classes)))
    facets = []
    for i in range(n):
        if not any(A[i]):
            print("     wall %-10s projects to zero: not a wall of the trace" % _name(names, i))
            continue
        on = [c for c, q in rays.items() if sum(A[i][j] * c[j] for j in range(m)) == 0]
        dim = Matrix(on).rank() if on else 0
        if dim != m - 1:
            print("     wall %-10s rank of the rays on it %d of %d: not a facet"
                  % (_name(names, i), dim, m - 1))
            continue
        w = [sum(c[j] for c in on) for j in range(m)]
        vals = [sum(A[t][j] * w[j] for j in range(m)) for t in range(n)]
        strict = all(vals[t] > 0 for t in range(n)
                     if t != i and any(A[t]) and Matrix([A[t], A[i]]).rank() == 2)
        q = sum(w[a] * int(gram[a, b]) * w[b] for a in range(m) for b in range(m))
        facets.append(i)
        print("     wall %-10s facet; rays on it %2d; witness square %4d; strictly inside "
              "every other non-proportional wall: %s" % (_name(names, i), len(on), q, strict))
    print("     -> %d facets" % len(facets))
    return dict(gram=gram, A=A, rays=rays, facets=facets, classes=classes, m=m, n=n)


def _name(names, i):
    return names[i] if names else str(i + 1)


def gram_of(walls):
    return Matrix(len(walls), len(walls), lambda i, j: ip(walls[i], walls[j]))


def bonds(walls):
    g = gram_of(walls)
    out = []
    for i in range(len(walls)):
        for j in range(i + 1, len(walls)):
            if g[i, j] != 0:
                x = Rational(g[i, j]) ** 2 / (Rational(g[i, i]) * Rational(g[j, j]))
                label = {Rational(1, 4): 3, Rational(1, 2): 4, Rational(3, 4): 6}.get(x)
                out.append((i + 1, j + 1, int(g[i, j]), x, label))
    return out


# ------------------------------------------------- integral bases and discriminant forms

def kernel2(M, n):
    """A Z-basis of the kernel of the two integer rows of M, by tracked column reduction.

    The column operations are carried along, so the returned vectors are a basis of the
    kernel and not merely a set of solutions: some V unimodular brings M to [D | 0], and
    the columns of V outside the two pivot columns span the kernel.  A kernel of a map
    Z^n -> Z^2 is saturated in Z^n, so no index correction is needed anywhere below.
    """
    A = [list(M[0]), list(M[1])]
    V = [[1 if i == j else 0 for i in range(n)] for j in range(n)]

    def colop(j, i, q):
        for r in range(2):
            A[r][j] += q * A[r][i]
        V[j] = [V[j][r] + q * V[i][r] for r in range(n)]

    def colswap(i, j):
        for r in range(2):
            A[r][i], A[r][j] = A[r][j], A[r][i]
        V[i], V[j] = V[j], V[i]

    piv = next(j for j in range(n) if A[1][j])
    while True:
        moved = False
        for j in range(n):
            if j == piv or A[1][j] == 0:
                continue
            colop(j, piv, -(A[1][j] // A[1][piv]))
            if A[1][j]:
                colswap(j, piv)
                moved = True
                break
        if not moved:
            break
    p0 = next(j for j in range(n) if j != piv and A[0][j])
    while True:
        moved = False
        for j in range(n):
            if j in (piv, p0) or A[0][j] == 0:
                continue
            colop(j, p0, -(A[0][j] // A[0][p0]))
            if A[0][j]:
                colswap(j, p0)
                moved = True
                break
        if not moved:
            break
    out = [V[j] for j in range(n) if j not in (piv, p0)]
    assert len(out) == n - 2, len(out)
    assert all(sum(M[r][t] * x[t] for t in range(n)) == 0 for r in range(2) for x in out)
    return out


def complete_primitive(c):
    """Return (U, k) with U unimodular and U c = e_k, for a primitive integer vector c."""
    n = len(c)
    assert math.gcd(*[abs(t) for t in c]) == 1, c
    U = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    x = list(c)
    while True:
        nz = [i for i in range(n) if x[i]]
        if len(nz) == 1:
            i = nz[0]
            if x[i] < 0:
                U[i] = [-t for t in U[i]]
                x[i] = -x[i]
            assert x[i] == 1
            return U, i
        i, j = nz[0], nz[1]
        a, b = x[i], x[j]
        s, t, g = igcdex(a, b)
        ri, rj = U[i], U[j]
        U[i] = [int(s) * ri[k] + int(t) * rj[k] for k in range(n)]
        U[j] = [(-b // g) * ri[k] + (a // g) * rj[k] for k in range(n)]
        x[i], x[j] = int(g), 0


def integral_frame(v, d):
    """A saturated Z-basis of K = (v^perp cap d^perp)/Z v, and the Gram matrix in it.

    Lambda = v^perp cap d^perp is the kernel of two integer row functionals, so it is a
    saturated sublattice of Z^12 with a Z-basis from kernel2.  v is primitive in Z^12,
    hence primitive in Lambda; a unimodular change of coordinates sending its coordinate
    vector to e_k presents Lambda/Z v with the other nine coordinate columns as a basis.
    Nothing here is a rational basis and there is no index to divide by: the basis below
    is a Z-basis of the quotient, asserted in lattice_index.
    """
    M = [[ip(v, unit(j)) for j in range(N)], [ip(d, unit(j)) for j in range(N)]]
    lam = kernel2(M, N)
    assert len(lam) == 10 and Matrix(lam).rank() == 10
    assert all(sum(M[r][t] * x[t] for t in range(N)) == 0 for r in range(2) for x in lam)
    frame_v = Matrix(lam).T.gauss_jordan_solve(Matrix(v))[0]
    assert all(Rational(t).q == 1 for t in frame_v)
    c = [int(t) for t in frame_v]
    U, kpos = complete_primitive(c)
    Uinv = Matrix(U).inv()
    assert all(Rational(Uinv[i, j]).q == 1 for i in range(10) for j in range(10))
    basis = []
    for j in range(10):
        if j == kpos:
            continue
        coef = [int(Uinv[i, j]) for i in range(10)]
        basis.append([sum(coef[i] * lam[i][t] for i in range(10)) for t in range(N)])
    gram = Matrix(9, 9, lambda i, j: ip(basis[i], basis[j]))
    assert lattice_index(basis + [v]) == 1, "not a Z-basis of the quotient"
    assert all(ip(v, b) == 0 and ip(d, b) == 0 for b in basis)
    return dict(lam=lam, basis=basis, gram=gram, v=v, d=d)


def coordinates_of(frame, p):
    """The class of the integral vector p in K_v, in the saturated basis of the frame."""
    assert ip(frame["v"], p) == 0 and ip(frame["d"], p) == 0, "p is not in the boundary lattice"
    sol = Matrix(frame["basis"] + [frame["v"]]).T.gauss_jordan_solve(Matrix(p))[0]
    assert all(Rational(t).q == 1 for t in sol), sol
    return [int(t) for t in sol[:9]]


def signature(G):
    """The signature of a rational symmetric matrix, by exact Schur complements."""
    A = [[Rational(G[i, j]) for j in range(G.rows)] for i in range(G.rows)]
    pos = neg = 0
    while A:
        m = len(A)
        diag = next((i for i in range(m) if A[i][i] != 0), None)
        if diag is not None:
            if diag:
                A[0], A[diag] = A[diag], A[0]
                for row in A:
                    row[0], row[diag] = row[diag], row[0]
            p = A[0][0]
            if p > 0:
                pos += 1
            else:
                neg += 1
            row0 = A[0]
            A = [[A[i][j] - A[i][0] * row0[j] / p for j in range(1, m)] for i in range(1, m)]
        else:
            pair = next(((i, j) for i in range(m) for j in range(i + 1, m) if A[i][j] != 0),
                        None)
            if pair is None:
                break
            i, j = pair
            order = [i, j] + [t for t in range(m) if t not in (i, j)]
            A = [[A[r][c] for c in order] for r in order]
            block = Matrix(2, 2, lambda r, c: A[r][c])
            assert block.det() != 0
            rest = Matrix(m - 2, m - 2, lambda r, c: A[r + 2][c + 2])
            cross = Matrix(2, m - 2, lambda r, c: A[r][c + 2])
            schur = rest - cross.T * block.inv() * cross
            A = [[schur[r, c] for c in range(m - 2)] for r in range(m - 2)]
            pos += 1
            neg += 1
    return pos, neg


def discriminant_form(G):
    """(invariant factors, delta, q-values) of the finite quadratic form of the lattice G.

    G is an even integral Gram matrix in a Z-basis.  The discriminant group is then
    covered by (1/2)Z^9/Z^9, because q(m/2) = m^T G m / 4 and an even G has all its
    entries even; that subgroup has 2^9 elements, which is |det G| here, so it is the
    whole of A = K^*/K.  delta = 0 exactly when q is Z-valued (Nikulin 1980, 3.6.1).
    """
    m = G.rows
    factors = []
    S = smith_normal_form(Matrix(G))
    for i in range(S.rows):
        if S[i, i] != 0:
            factors.append(abs(int(S[i, i])))
    values = {}
    for bits in itertools.product((0, 1), repeat=m):
        q = sum(bits[a] * int(G[a, b]) * bits[b] for a in range(m) for b in range(m))
        assert q % 2 == 0, "not an even lattice"
        val = Fraction(q % 8, 4)
        values[bits] = val
    delta = 0 if all(v.denominator == 1 for v in values.values()) else 1
    dist = {}
    for v in values.values():
        dist[v] = dist.get(v, 0) + 1
    return factors, delta, dist


def trace(walls, v, d, label):
    """The trace of the printed chamber on d^perp, for a printed wall d orthogonal to v.

    d is a printed wall, so d is orthogonal to v and d^2 = -2; the trace is computed in
    (v^perp cap d^perp)/Z v.  The normal of the trace of the wall w^perp is the orthogonal
    projection w + (w, d)/2 * d of w to d^perp, integral because (w, d) is even.  Its square
    is w^2 + (w, d)^2/2, which the record asserts to lie in {-2, -4}: a vector of square -2 or
    -4 in an even lattice is primitive, so the transported normal is a root.  Clearing the
    half by writing 2w + (w, d) * d instead would multiply every square by four and make the
    class generate an index-two sublattice.  The wall proportional to d projects to 0 and is
    dropped.  The index correction gives |det| of the quotient lattice, not of the rational
    basis.
    """
    Wq = qbasis([[ip(v, unit(j)) for j in range(N)],
                 [ip(d, unit(j)) for j in range(N)]])
    assert len(Wq) == 10, len(Wq)
    b10 = with_vector(v, Wq, 10)
    basis = b10[:9]
    index = lattice_index(basis + [v])
    gram = Matrix(9, 9, lambda i, j: ip(basis[i], basis[j]))
    det = abs(Rational(gram.det())) / index ** 2
    projected = []
    for w in walls:
        c = ip(w, d)
        assert c % 2 == 0, (label, c)
        projected.append([w[i] + (c // 2) * d[i] for i in range(N)])
    keep = [i for i, p in enumerate(projected) if any(ip(b, p) != 0 for b in basis)]
    squares = [ip(projected[i], projected[i]) for i in keep]
    assert all(q in (-2, -4) for q in squares), (label, squares)
    names = ["printed %d" % (i + 1) for i in keep]
    r = cone([projected[i] for i in keep], basis, label, names=names)
    assert abs(det) == 512, (label, det)
    print("     |det| of the quotient lattice: %d" % abs(det))
    return r, keep


def banner(text):
    print()
    print("=" * 100)
    print(text)
    print("=" * 100)


def main():
    banner("A. Sterk's five printed cusp vectors and the (-2)-wall of the Coble embedding")

    print("T_En = U + U(2) + E8(2) in the basis (e, f, e', f', alpha_1..alpha_8), "
          "E8(2) = -2 Cartan(E8)")
    print("   convention check, norms of alpha_1..alpha_8: %s" % [ip(a, a) for a in alpha])
    print("   the E8 bonds are those of the Cartan matrix: %s" % (E8_EDGES,))
    print("   coordinates of abar_8, the (-4)-vector of (4.2.3): %s" % ABAR[7])
    print("   norms abar_1, abar_8, which Sterk gives as -8 and -4: %d, %d"
          % (ip(ABAR[0], ABAR[0]), ip(ABAR[7], ABAR[7])))
    print("delta = e - f: square %d, content %d"
          % (ip(DELTA, DELTA), math.gcd(*[abs(x) for x in DELTA])))
    for k in (2, 3, 4, 4.5, 5):
        name, v = CUSPS[k]
        print("cusp %-3s v = %-56s v^2 = %d, primitive: %s, (v, delta) = %d"
              % (k, name, ip(v, v), math.gcd(*[abs(x) for x in v]) == 1, ip(v, DELTA)))
    tco = qbasis([[ip(DELTA, unit(j)) for j in range(N)]])
    tco_gram = Matrix(len(tco), len(tco), lambda i, j: ip(tco[i], tco[j]))
    print("T_Co = delta^perp cap T_En: rank %d, det %s"
          % (len(tco), abs(Rational(tco_gram.det())) / lattice_index(tco) ** 2))

    banner("B. the printed wall lists, and which printed wall is the Coble wall")
    for k in (2, 3, 4, 4.5, 5):
        name, v = CUSPS[k]
        walls = WALLS[k]()
        print()
        print("cusp %s: %d printed walls, Sterk's printed count %d"
              % (k, len(walls), PRINTED_COUNT[k]))
        print("   every printed wall is orthogonal to v: %s" % all(ip(v, w) == 0 for w in walls))
        print("   every printed wall is primitive: %s"
              % all(math.gcd(*[abs(x) for x in w]) == 1 for w in walls))
        print("   norms of the printed walls: %s" % [ip(w, w) for w in walls])
        proportional = [i + 1 for i, w in enumerate(walls)
                        if ip(w, DELTA) ** 2 == ip(w, w) * ip(DELTA, DELTA)]
        print("   printed walls proportional to delta: %s" % proportional)
        print("   pairings of the printed walls with delta: %s"
              % [(i + 1, ip(w, DELTA)) for i, w in enumerate(walls) if ip(w, DELTA) != 0])
        print("   printed bonds (i, j, pairing, cos^2, label): %s"
              % [(i, j, g, str(x), lab) for (i, j, g, x, lab) in bonds(walls)])

    banner("C. the printed chamber in Q_v = v^perp / Z v is the facet set of Sterk's cone")
    ambient = {}
    for k in (2, 3, 4, 4.5, 5):
        name, v = CUSPS[k]
        walls = WALLS[k]()
        Wv = qbasis([[ip(v, unit(j)) for j in range(N)]])
        assert len(Wv) == 11, len(Wv)
        basis = with_vector(v, Wv, 11)[:10]
        r = cone(walls, basis, "cusp %s, Q_v" % k)
        ambient[k] = (basis, r, walls)
        assert len(r["facets"]) == len(walls) == PRINTED_COUNT[k]

    banner("D. the trace on the Coble wall: K_v = (v^perp cap delta^perp) / Z v")
    traces = {}
    for k in (2, 3, 4, 4.5, 5):
        name, v = CUSPS[k]
        walls = WALLS[k]()
        Wq = qbasis([[ip(v, unit(j)) for j in range(N)],
                     [ip(DELTA, unit(j)) for j in range(N)]])
        assert len(Wq) == 10, len(Wq)
        B10 = with_vector(v, Wq, 10)
        basis = B10[:9]
        index = lattice_index(basis + [v])   # [W' : span(basis, v)], W' being saturated
        projected = []
        for w in walls:
            c = ip(w, DELTA)
            assert c % 2 == 0
            projected.append([w[i] + (c // 2) * DELTA[i] for i in range(N)])
        keep = []
        for i, p in enumerate(projected):
            if any(ip(b, p) != 0 for b in basis):
                keep.append(i)
        P = [projected[i] for i in keep]
        squares_delta = [ip(p, p) for p in P]
        assert all(q in (-2, -4) for q in squares_delta), (k, squares_delta)
        names = ["printed %d" % (i + 1) for i in keep]
        print()
        print("cusp %s: kept printed walls %s; dropped (trace in Q v) %s"
              % (k, [i + 1 for i in keep], [i + 1 for i in range(len(walls)) if i not in keep]))
        print("   squares of the traces: %s" % [ip(p, p) for p in P])
        M = gram_of(P)
        print("   rank of the traces %d; bonds (kept index, pairing, cos^2, label): %s"
              % (M.rank(), [(a, b, g, str(x), lab) for (a, b, g, x, lab) in bonds(P)]))
        r = cone(P, basis, "cusp %s, K_v" % k, names=names)
        kv = Matrix(9, 9, lambda i, j: ip(basis[i], basis[j]))
        det_kv = abs(Rational(kv.det())) / index ** 2
        print("   the basis of W = v^perp cap delta^perp generates a sublattice of index %s, "
              "so det K_v = %s" % (index, det_kv))
        print("   K_v: rank %d, even %s, |det K_v| = 512 = 2^9 %s"
              % (kv.rank(),
                 all(kv[i, j] % 2 == 0 for i in range(9) for j in range(9)),
                 det_kv == 512))
        kv = Matrix(9, 9, lambda i, j: ip(basis[i], basis[j]))
        if abs(M.det()) == 512:
            print("   det of the Gram of the nine integral traces is 512 = |det K_v|; in the")
            print("   saturated basis of section K this makes them a Z-basis of K_v, not of")
            print("   K_v^*, whose Gram determinant would be 1/512")
        else:
            print("   the traces are more numerous than rank K_v, so their Gram is singular "
                  "and its determinant is 0: they generate K_v^* with relations, not a basis")
        traces[k] = dict(r=r, P=P, keep=keep, M=M, basis=basis, kv=kv, names=names)

    banner("E. at cusp 2 the traces are the Coble chamber of thm:coble-cusp-chamber")
    cusp2 = traces[2]
    norms = [ip(p, p) for p in cusp2["P"]]
    bondlist = [(a, b, lab) for (a, b, g, x, lab) in bonds(cusp2["P"])]
    print("cusp 2 norms %s against the Coble list %s: %s"
          % (norms, COBLE_NORMS, norms == COBLE_NORMS))
    print("cusp 2 bonds %s" % bondlist)
    print("Coble bonds %s" % COBLE_BONDS)
    print("the two bond lists agree with the norms: %s"
          % (sorted(bondlist) == sorted(COBLE_BONDS) and norms == COBLE_NORMS))
    G2 = cusp2["M"]
    print("integer Gram matrix of the nine traces:")
    for row in G2.tolist():
        print("   ", row)
    print("the nine traces are roots (every square is -2 or -4): %s"
          % all(x in (-2, -4) for x in norms))
    print("the cone at cusp 2 has %d extreme rays, squares %s: one ideal vertex and %d finite "
          "ones, as for the Coble chamber" % (len(cusp2["r"]["rays"]),
                                              sorted(cusp2["r"]["rays"].values()),
                                              sum(1 for q in cusp2["r"]["rays"].values() if q > 0)))
    print("they span K_v (Gram rank %d of 9) and the Gram determinant is %d = |det K_v|: %s"
          % (G2.rank(), abs(G2.det()), abs(G2.det()) == abs(cusp2["kv"].det())))
    print("so the nine-facet cone at cusp 2 is isometric to the Coble chamber, and by "
          "[@AN06, Thm. 3.1 and Table 1] it is the chamber of the full W^{(2,4)}((9,9,1)_1)")

    banner("F. the traces at cusps 3, 4, 5 are not isometric to the Coble chamber")
    counts = {k: len(traces[k]["r"]["facets"]) for k in (2, 3, 4, 4.5, 5)}
    print("facet counts %s" % counts)
    print("an isometry of cones carries facets to facets; cusp 2 alone has nine")

    banner("G. cusp 4: the two printed representatives give isometric traces")
    print("the swap e<->f, e'<->f' is an isometry of T_En: %s"
          % all(ip(swapvec(unit(i)), swapvec(unit(j))) == ip(unit(i), unit(j))
                for i in range(N) for j in range(N)))
    print("it carries delta to -delta, so it preserves the wall delta^perp: %s"
          % (swapvec(DELTA) == [-x for x in DELTA]))
    print("it carries the (4.3.8) representative to the (4.2.3) one: %s"
          % (swapvec(CUSPS[4][1]) == CUSPS[4.5][1]))
    print("it carries the printed cusp-4 walls to walls of the (4.2.3) representative: %s"
          % all(ip(CUSPS[4.5][1], swapvec(w)) == 0 for w in WALLS[4]()))
    print("the trace Gram matrices at the two representatives agree entry by entry: %s"
          % (traces[4]["M"].tolist() == traces[4.5]["M"].tolist()))
    print("so the two traces are isometric, both with %d facets" % counts[4])

    banner("H. the choice of chamber does not change the count: every printed (-2)-wall")
    print("C_v is a fundamental chamber for W(Gamma_En,2,e) in C^+(T^En), by [@AEGS25,")
    print("Lemma 3.8]: C_v is the folded chamber C cap (T_En (x) R) of the chamber C of")
    print("W(Gamma_dP,e) on the boundary lattice T^dP [@AEGS25, Fig. 5, Section 3.5,")
    print("Lemmas 3.9-3.10], and the lemma's hypothesis - that this intersection have")
    print("maximal dimension - is the full-dimensionality asserted in section C and")
    print("section M: all ten, twelve, eleven and fourteen printed walls are facets of a")
    print("cone of dimension 10 in T^En = v^perp/Z v.  [@AEGS25, Cor. 3.12] supplies only")
    print("the classification of the five folded diagrams, not the chamber.")
    print("For any chamber gC_v whose closure meets the wall H_delta in a codimension-one")
    print("facet, g^-1(H_delta) contains a facet of C_v, so (g^-1 delta)^perp = alpha_i^perp")
    print("for a printed wall normal alpha_i.  Every printed wall normal is primitive")
    print("(content 1, asserted in section M), so hyperplane equality gives only")
    print("g^-1 delta = t alpha_i with t rational; applying the form, -2 = t^2 alpha_i^2.")
    print("For alpha_i^2 = -2 this forces t = +-1; for alpha_i^2 = -4 it asks for")
    print("t^2 = 1/2, which no rational t satisfies.  So only the printed (-2)-walls can")
    print("be reached, and g^-1 carries gC_v cap H_delta isometrically onto")
    print("C_v cap alpha_i^perp.  Every printed (-2)-wall is cut below.")
    expected = {2: [9], 3: [11, 11], 4: [10, 10], 5: [13, 13, 13, 13]}
    for k in (2, 3, 4, 5):
        walls = WALLS[k]()
        v = CUSPS[k][1]
        neg2 = [i for i, w in enumerate(walls) if ip(w, w) == -2]
        print()
        print("cusp %s: %d printed (-2)-walls, at printed nodes %s"
              % (k, len(neg2), [i + 1 for i in neg2]))
        per_wall = []
        for i in neg2:
            r, keep = trace(walls, v, walls[i], "cusp %s cut by printed %d" % (k, i + 1))
            per_wall.append(len(r["facets"]))
            print("   printed %2d: %d facets of the trace, from the %d non-vanishing walls"
                  % (i + 1, len(r["facets"]), len(keep)))
        assert per_wall == expected[k], (k, per_wall, expected[k])
        print("   asserted: the trace has %s facets at cusp %s, at every printed (-2)-wall"
              % (" and ".join(str(c) for c in per_wall), k))
    print()
    print("Every printed (-2)-wall is a (-2)-vector, so every chamber that meets H_delta in a")
    print("faceting wall gives one of the traces computed above; their counts are 9 at cusp 2,")
    print("11 at cusp 3, 10 at cusp 4 and 13 at cusp 5, the same as at delta.  No count in item")
    print("(3) depends on which chamber of W_v is chosen.")

    banner("I. saturated integral bases of K_v, and its finite discriminant form")
    frames = {}
    for k in (2, 3, 4, 4.5, 5):
        name, v = CUSPS[k]
        fr = integral_frame(v, DELTA)
        G = fr["gram"]
        factors, delta, dist = discriminant_form(G)
        sig = signature(G)
        print()
        print("cusp %s: Lambda = v^perp cap delta^perp in Z^12, saturated, ten columns:" % k)
        for row in fr["lam"]:
            print("   ", row)
        print("   the nine vectors of the quotient basis, each orthogonal to v and to delta:")
        for row in fr["basis"]:
            print("   ", row)
        print("   Gram matrix of K_v in that Z-basis:")
        for row in G.tolist():
            print("   ", row)
        print("   rank %d, even %s, |det| = %d, signature %s"
              % (G.rank(), all(G[i, j] % 2 == 0 for i in range(9) for j in range(9)),
                 abs(G.det()), sig))
        print("   Smith invariant factors of the Gram matrix: %s, so A(K_v) = (Z/2)^%d"
              % (factors, len(factors)))
        print("   q-values on A = (1/2)Z^9/Z^9 with multiplicities: %s"
              % sorted((str(t), c) for t, c in dist.items()))
        print("   delta(K_v) = %d, so (t_+, t_-, a, delta) = (%d, %d, %d, %d)"
              % (delta, sig[0], sig[1], len(factors), delta))
        assert set(factors) == {2} and delta == 1 and sig == (1, 8)
        assert abs(G.det()) == 512
        if k == 2:
            standard = zeros(9, 9)
            standard[0, 0] = 2
            for _i in range(8):
                for _j in range(8):
                    standard[1 + _i, 1 + _j] = -2 * CARTAN[_i, _j]
            assert G == standard, G
            print("   the Gram matrix is, entry by entry, the standard block matrix of")
            print("   <2> + E8(2) = diag(2) + (-2 Cartan(E8)): K_v is that lattice in this")
            print("   exhibited saturated Z-basis, so no isometry has to be cited for it")
        frames[k] = fr

    banner("J. the nine trace lattices are (9,9,1)_1, by Smith data and discriminant form")
    for k in (2, 3, 4, 5):
        walls = WALLS[k]()
        vk = CUSPS[k][1]
        for i, w in enumerate(walls):
            if ip(w, w) != -2:
                continue
            fr = integral_frame(vk, w)
            G = fr["gram"]
            factors, delta, dist = discriminant_form(G)
            sig = signature(G)
            print("cusp %s cut at printed %-2d: |det| %3d, Smith %s, signature %s, delta %d"
                  % (k, i + 1, abs(G.det()), "[2]*%d" % len(factors), sig, delta))
            assert abs(G.det()) == 512 and set(factors) == {2} and delta == 1 and sig == (1, 8)
            assert sorted(str(t) for t in dist) == sorted(str(t) for t in
                                                         discriminant_form(frames[k]["gram"])[2])

    banner("K. the cusp-2 normals are a Z-basis of K_v, and not of K_v^*")
    fr = frames[2]
    G = fr["gram"]
    cusp2 = traces[2]
    coords = [coordinates_of(fr, p) for p in cusp2["P"]]
    Nmat = Matrix(9, 9, lambda r, c: coords[c][r])
    print("the nine normals in the saturated Z-basis, one column per printed wall %s:"
          % [i + 1 for i in cusp2["keep"]])
    for row in Nmat.tolist():
        print("   ", row)
    print("N is integral and det N = %d: the normals are a Z-basis of K_v" % Nmat.det())
    assert abs(Nmat.det()) == 1
    print("N^T G_K N, entry by entry the chamber matrix of section L:")
    for row in (Nmat.T * G * Nmat).tolist():
        print("   ", row)
    assert Nmat.T * G * Nmat == COBLE_GRAM
    Ginv = G.inv()
    print("det G_K = %d; the dual K_v^* has Gram G_K^-1 of determinant %s = 1/512, so the"
          % (G.det(), Ginv.det()))
    print("integral normals with Gram determinant 512 are a basis of K_v, not of K_v^*.")
    print("the dual basis, for contrast, is the nine columns of G_K^-1:")
    for row in Ginv.tolist():
        print("   ", [str(Rational(t)) for t in row])

    banner("L. the chamber transport is an integral isometry of lattices")
    print("The chamber matrix entered from the bond list of thm:coble-cusp-chamber, which is")
    print("also the matrix of [@AN06, Table 1, entry N = 10, (9,9,1), g = 2, k = 0]:")
    for row in COBLE_GRAM.tolist():
        print("   ", row)
    print("det = %d = |det K_v|, so nine roots with this Gram matrix span a sublattice of"
          % COBLE_GRAM.det())
    print("index 1 in K_v; det N = %d says the same directly for the traced normals."
          % Nmat.det())
    print("So e_i -> n_i extends to an integral isometry phi: (Z^9, G_chamber) -> K_v, with")
    print("matrix N and inverse")
    for row in Nmat.inv().tolist():
        print("   ", row)
    assert all(Rational(t).q == 1 for t in Nmat.inv())
    print("Both sides are Z-bases of their lattices - on the chamber side because")
    print("det G_chamber = 512 = |det K_v| forces index 1.  The trace cone is therefore the")
    print("chamber of W^(2,4)(K_v) [@AN06, Thm. 3.1 and Table 1] carried by an isometry of")
    print("the integral lattices, not an isometry of their real spans alone.")

    banner("M. the remaining hypotheses, checked: maximal dimension, primitive normals, roots")
    for k in (2, 3, 4, 4.5, 5):
        walls = WALLS[k]()
        prim = all(math.gcd(*[abs(x) for x in w]) == 1 for w in walls)
        print("cusp %-3s: %2d printed walls, all primitive (content 1): %s; all of them facets"
              % (k, len(walls), prim))
        print("           of a full-dimensional cone in T^En = v^perp/Z v, of dimension 10")
        assert prim
        assert len(ambient[k][1]["facets"]) == len(walls)
    print()
    print("the wall scalars: t^2 = -2/alpha_i^2 is 1 for alpha_i^2 = -2, and irrational for")
    print("alpha_i^2 = -4: sqrt(-2/-2) = %s, sqrt(-2/-4) rational: %s"
          % (sqrt(Rational(-2, -2)), sqrt(Rational(-2, -4)).is_rational))
    assert sqrt(Rational(-2, -2)) == 1 and not sqrt(Rational(-2, -4)).is_rational
    print()
    print("the transported normals at cusp 2: square, and div in K_v = gcd of the pairings")
    print("with the nine basis vectors; a (-4)-vector is a root only if that gcd is even:")
    for p in traces[2]["P"]:
        div = 0
        for b in frames[2]["basis"]:
            div = math.gcd(div, ip(b, p))
        print("   square %d, div %d, root %s"
              % (ip(p, p), div, ip(p, p) == -2 or div % 2 == 0))
        assert ip(p, p) in (-2, -4)
        assert ip(p, p) == -2 or div % 2 == 0
    print("the eight (-4)-normals have even divisibility, and a (-2)-vector is a root")
    print("whatever its divisibility is, so all nine are roots of K_v [@AEGS25, 3.4].")

    banner("VERDICT")
    print("At each of Sterk's cusps 2, 3, 4, 5 exactly one printed wall is +-delta and it is "
          "a facet of the printed chamber.")
    print("The trace of the chamber on delta^perp has %d, %d, %d and %d facets at cusps "
          "2, 3, 4, 5, and every other printed wall is one of them."
          % (counts[2], counts[3], counts[4], counts[5]))
    print("At cusp 2 the traces have eight norms -4 and one -2 and their Gram matrix is the "
          "bond list of the Coble chamber, [@AN06, Table 1, N = 10, (9,9,1), g = 2, k = 0].")
    print("The nine traced normals are a Z-basis of K_v (det N = 1 in a saturated Z-basis),")
    print("all nine are roots (eight of square -4 with divisibility 2, one of square -2),")
    print("and the map from the chamber matrix to K_v is an integral isometry of the two")
    print("lattices.  K_v is <2> + E8(2) in an exhibited saturated Z-basis, and the nine")
    print("trace lattices are each (9,9,1)_1 by Smith invariants nine 2s and delta = 1.")
    print("No two of the four traces are isometric, so the local reflection chamber singles "
          "out cusp 2.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
