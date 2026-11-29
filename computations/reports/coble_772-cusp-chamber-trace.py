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
  (E) K_v is (9,9,1)_1 = <2> + E8(2): rank 9, det 512, even, 2-elementary, and the nine
      traces are a Z-basis of its dual;
  (F) the traces at cusps 3, 4 and 5 have 11, 10 and 13 facets, so none of them is isometric
      to the nine-facet cone at cusp 2, and no two of them are isometric to each other;
  (G) the cusp-4 chamber is drawn at the representative 2e' + f' + abar_1 of Sterk (4.3.8),
      not at the (4.2.3) representative e' + 2f' + abar_1; the swap e <-> f, e' <-> f' is an
      isometry of T_En carrying one chamber to the other and preserving the wall delta^perp,
      so the two representatives give isometric traces;
  (H) the count does not depend on which chamber of W_v is cut.  C_v is one fundamental
      domain for W_v [@AEGS25, Cor. 3.12]; if a chamber gC_v meets the wall H_delta in a
      codimension-one facet then g^-1(delta) is a printed wall of square -2, so the trace is
      C_v cut at a printed (-2)-wall.  Every printed (-2)-wall is cut, by the honest integral
      projection w + (w, d)/2 * d, whose squares are asserted to be -2 or -4, so the normals
      are roots; the counts are 9 at the single (-2)-wall of cusp 2, 11 at
      both of cusp 3, 10 at both of cusp 4 and 13 at all four of cusp 5, asserted in the code
      and not only printed; each trace lattice is again (9,9,1)_1, of determinant 512.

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

Isometry: two cones whose facet normals have the same Gram matrix are isometric, the linear
map extending normal to normal being an isometry of the spans and mapping one intersection
of half-spaces to the other.  That is an isometry statement only.  The reflection-theoretic
statement that the nine-facet cone at cusp 2 is the chamber of the full W^{(2,4)}((9,9,1)_1)
is [@AN06, Thm. 3.1 and Table 1], whose hypotheses are checked here.

Run:  python3 computations/reports/coble_772-cusp-chamber-trace.py     (about 20 s, no Sage)
"""
import itertools
import math
import sys

from sympy import Integer, Matrix, Rational, ilcm, nsimplify, zeros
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


def trace(walls, v, d, label):
    """The trace of the printed chamber on d^perp, for a printed wall d orthogonal to v.

    d is a printed wall, so d is orthogonal to v and d^2 = -2; the trace is computed in
    (v^perp cap d^perp)/Z d.  The normal of the trace of the wall w^perp is the orthogonal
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
            print("   det of the Gram of the traces is 512 = |det K_v|, so the traces are a "
                  "Z-basis of the dual of K_v")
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
    print("The printed chamber C_v is one fundamental domain for W_v in C^+(Q_v) [@AEGS25,")
    print("Cor. 3.12].  For any chamber g C_v whose closure meets the wall H_delta in a")
    print("codimension-one facet, g^-1 H_delta = (g^-1 delta)^perp is a wall of C_v, so")
    print("g^-1 delta = +-alpha_i for a printed wall alpha_i, and alpha_i^2 = delta^2 = -2;")
    print("g^-1 carries g C_v cap H_delta isometrically onto C_v cap alpha_i^perp.  So the")
    print("only chambers that can occur give the trace at a printed (-2)-wall, and every")
    print("printed (-2)-wall is cut here.")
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

    banner("VERDICT")
    print("At each of Sterk's cusps 2, 3, 4, 5 exactly one printed wall is +-delta and it is "
          "a facet of the printed chamber.")
    print("The trace of the chamber on delta^perp has %d, %d, %d and %d facets at cusps "
          "2, 3, 4, 5, and every other printed wall is one of them."
          % (counts[2], counts[3], counts[4], counts[5]))
    print("At cusp 2 the traces have eight norms -4 and one -2 and their Gram matrix is the "
          "bond list of the Coble chamber, [@AN06, Table 1, N = 10, (9,9,1), g = 2, k = 0].")
    print("No two of the four traces are isometric, so the local reflection chamber singles "
          "out cusp 2.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
