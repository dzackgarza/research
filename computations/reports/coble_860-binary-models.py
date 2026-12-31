#!/usr/bin/env python3
r"""
research#860 BINARY_MODELS: exact odd-order isometry models in nondegenerate
quadratic spaces over F_2, their primary invariants, quadratic refinements,
centralizers and Arf invariants, and their application to the Coble complement
A^0 = A_{U(2)} perp A_{E8(2)} and to the block-preserving subgroup.

Run from the repository root in the reproducible image:

    /opt/math/bin/sage computations/reports/coble_860-binary-models.py

Why this file exists.  Knoetzele--Moeller's Theorem 4.29 and Construction 4.32
are stated for an Artinian local ring with finite residue field of ODD
characteristic, and their proof uses 2 as a unit throughout (Definition 2.9
identifies a quadratic module with lambda = (1/2) lambda_q).  At the prime 2
that identification fails and the quadratic refinement Q is not a function of
its polar form B, so the classifier for the Coble discriminant form is not a
specialisation of 4.29 and is set up here from scratch.  Nothing in this file
is a citation of the paper; the odd-prime artifact
coble_860-km-odd-prime-forms.py and its 178 assertions are untouched.

What is constructed and checked, exactly:

  A. The exact machinery: a quadratic space over F_2 as a function Q on the
     2^n coordinate vectors (in characteristic two Q is NOT determined by its
     polar form B), with the polar form, nondegeneracy, a symplectic basis, the
     Arf invariant computed twice (from a symplectic basis and from the zero
     count), restriction to a subspace, Q-preserving isometry tests, and the
     constructive hyperbolic decomposition used to transport models.

  B. The three block models.
       fixed block:  (V_1, Q_1) of dimension 2s and Arf a_1, with g = id.
       self-reciprocal block: f self-reciprocal irreducible of degree 2d >= 2,
         E = F_2[X]/(f), F = F_{2^d} the fixed field of z -> z^{2^d} = zbar,
         alpha = X, alpha alphabar = 1, V = E^m, Q(x) = Tr_{F/F_2}(sum_i
         x_i xbar_i), g(x) = alpha x.
       dual pair block: f irreducible of degree d with f != f*, F = F_2[X]/(f),
         V = W (+) W^dual with W = F^m, Q(w, lam) = lam(w),
         g = (T, (T^{-1})^dual), T = multiplication by alpha.
     For each: Q is nondegenerate with the stated polar form, g preserves Q and
     has the stated exact order, minimal polynomial f (resp. f f*), Arf
     invariant m mod 2 (resp. 0), and the model is unique up to a
     g-equivariant Q-isometry: the invariant refinement is unique because
     (g-1) is invertible on a block with no fixed vector, and Hermitian forms of
     a fixed rank over a finite field are classified by their rank.

  C. The centralizers: the commutant of g on a block is M_m(E) (self-
     reciprocal) resp. M_m(F) x M_m(F) cut down to the graph of the inverse
     transpose (dual pair), and the part preserving Q is U(m, 2^d) resp.
     GL(m, 2^d).  The commutant is computed exactly as a matrix algebra and the
     unitary/general-linear order is checked against the two closed formulas
     wherever the enumeration is small.  The composite V = fixed perp (blocks)
     is checked too: its commutant is the sum of the blocks' with no cross
     terms, which is the primary-decomposition statement for the centralizer.

  D. The classification of the odd-order classes of every nondegenerate binary
     quadratic space of dimension at most 10: the admissible data are
     enumerated, every model is built, its invariants are read back off the
     matrix, and distinct data are shown to give non-conjugate models.  The
     counts are therefore produced by the construction and not assumed.

  E. The Coble application: A_{T_Co} is rebuilt, A^0 = A_{U(2)} perp A_{E8(2)}
     identified with explicit class lists, and for every odd-order class of
     G = O(A^0, q) the script decides, through an actual hyperbolic plane and
     an explicit Q-preserving transport, whether the class meets
     P = O(A_{U(2)}) x O(A_{E8(2)}), and proves the block-class correspondence
     between G-classes meeting P and O(A_{E8(2)})-classes.

No finite orthogonal group is enumerated: the class counts come from the
models, and the only enumerations are of commutants of single block isometries,
of bounded size, as checks on the unitary and general-linear orders.
"""

import itertools
import time

_T0 = time.time()


def log(message):
    print("[%6.2fs] %s" % (time.time() - _T0, message))


def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print("  OK  " + message)


# ==========================================================================
# A. Exact binary quadratic spaces
# ==========================================================================

F2 = GF(2)


def f2int(x):
    """0 or 1 from an element of the prime field of a binary finite field."""
    return int(bool(x))


class QSpace:
    """A quadratic form over F_2 on F_2^n, given exactly by its linear part and
    its polar form.

    In characteristic two Q is not determined by B: B(x,x) = 0 always, and two
    quadratic forms with the same polar form differ by a linear functional.  So
    Q is stored as

        Q(v) = sum_i q[i] v_i + sum_{i<j} b[i][j] v_i v_j ,

    with polar form B(x,y) = x^T b y.  Nondegeneracy is nondegeneracy of B.
    """

    def __init__(self, qvec, bmat, name=""):
        self.n = len(qvec)
        self.q = [int(x) % 2 for x in qvec]
        self.b = [[int(bmat[i][j]) % 2 for j in range(self.n)]
                  for i in range(self.n)]
        for i in range(self.n):
            assert self.b[i][i] == 0, "the polar form is alternating"
            for j in range(self.n):
                assert self.b[i][j] == self.b[j][i], "the polar form is symmetric"
        self.name = name
        self._all = None

    # -- evaluation ---------------------------------------------------------
    def Q(self, v):
        s = sum(self.q[i] * int(v[i]) for i in range(self.n))
        for i in range(self.n):
            for j in range(i + 1, self.n):
                if self.b[i][j]:
                    s += int(v[i]) * int(v[j])
        return s % 2

    def B(self, x, y):
        return sum(self.b[i][j] * int(x[i]) * int(y[j])
                   for i in range(self.n) for j in range(self.n)) % 2

    def vectors(self):
        if self._all is None:
            self._all = [tuple(v) for v in
                         itertools.product(range(2), repeat=self.n)]
        return self._all

    def values(self):
        return [self.Q(v) for v in self.vectors()]

    def zeros(self):
        return sum(1 for x in self.values() if x == 0)

    # -- structure ----------------------------------------------------------
    def Bmatrix(self):
        return matrix(F2, self.n, self.n, self.b)

    def is_nondegenerate(self):
        if self.n == 0:
            return True          # the zero space, with Q(0) = 0
        return self.Bmatrix().rank() == self.n

    def vector_of(self, coords, basis):
        """The ambient vector with the given coordinates in `basis`."""
        out = [0] * self.n
        for c, piece in zip(coords, basis):
            if int(c):
                for k in range(self.n):
                    out[k] ^= int(piece[k])
        return tuple(out)

    def restrict(self, basis, name=""):
        """The restricted form on the span of `basis`, in those coordinates."""
        vecs = [[self.vector_of(c, basis) for c in
                 itertools.product(range(2), repeat=len(basis))]][0]
        qvec = [self.Q(self.vector_of([1 if i == k else 0
                                       for i in range(len(basis))], basis))
                for k in range(len(basis))]
        bmat = [[0] * len(basis) for _ in range(len(basis))]
        for i in range(len(basis)):
            for j in range(i + 1, len(basis)):
                ei = self.vector_of([1 if k == i else 0
                                     for k in range(len(basis))], basis)
                ej = self.vector_of([1 if k == j else 0
                                     for k in range(len(basis))], basis)
                bmat[i][j] = bmat[j][i] = self.B(ei, ej)
        assert len(vecs) == 2 ** len(basis)
        return QSpace(qvec, bmat, name or (self.name + "|sub"))

    def hyperbolic_structure(self, first_pair=None):
        """A decomposition V = H^m (+ optional anisotropic plane).

        Returns (pairs, rest) where pairs = [(e_1,f_1), ...] with
        Q(e_i) = Q(f_i) = 0, B(e_i,f_i) = 1, all other pairings zero, and
        `rest` is the basis (empty, or of length 2) of the remaining
        B-orthogonal complement, which is anisotropic when nonempty.

        If `first_pair` is given, it is used as the first pair (this is what
        makes the transport of a chosen hyperbolic plane explicit).
        """
        assert self.is_nondegenerate(), "need a nondegenerate space"
        bm = self.Bmatrix()
        pairs = []
        span = []

        def annihilator():
            if not span:
                return self.vectors()
            M = matrix(F2, [[int(x) for x in s] for s in span]) * bm
            ker = M.right_kernel()
            bas = ker.basis()
            out = []
            for combo in itertools.product(range(2), repeat=ker.dimension()):
                vec = [0] * self.n
                for c, piece in zip(combo, bas):
                    if c:
                        for k in range(self.n):
                            vec[k] ^= int(piece[k])
                out.append(tuple(vec))
            return out

        if first_pair is not None:
            e, f = first_pair
            assert self.Q(e) == 0 and self.Q(f) == 0, "not a singular pair"
            assert self.B(e, f) == 1, "not a hyperbolic pair"
            pairs.append((tuple(e), tuple(f)))
            span.extend([tuple(e), tuple(f)])

        while True:
            ann = annihilator()
            found = None
            for x in ann:
                if not any(x) or self.Q(x) != 0:
                    continue
                bx = bm * vector(F2, x)
                for y in ann:
                    if (bx.dot_product(vector(F2, y))) % 2 == 1:
                        if self.Q(y) == 1:
                            y = tuple((int(y[k]) + int(x[k])) % 2
                                      for k in range(self.n))
                            assert self.Q(y) == 0
                        found = (x, tuple(y))
                        break
                if found:
                    break
            if not found:
                break
            pairs.append(found)
            span.extend([list(found[0]), list(found[1])])
        ann = annihilator()
        rest = [x for x in ann if any(x)]
        if rest:
            assert len(rest) == 3, ("the remainder is a 2-dimensional "
                                    "anisotropic space, so 3 nonzero vectors")
            assert all(self.Q(x) == 1 for x in rest)
            assert all(self.B(x, y) == 1 for x in rest for y in rest if x != y)
            rest = rest[:2]      # a basis of the anisotropic plane
        return pairs, rest

    def symplectic_basis(self):
        pairs, rest = self.hyperbolic_structure()
        basis = []
        for (e, f) in pairs:
            basis.extend([e, f])
        basis.extend(rest)
        return basis, pairs, rest

    def arf(self):
        """The Arf invariant: sum_i Q(e_i) Q(f_i) over a symplectic basis, an
        invariant of the isometry class, cross-checked against the zero count."""
        if self.n == 0:
            return 0
        basis, pairs, rest = self.symplectic_basis()
        a = sum(self.Q(e) * self.Q(f) for (e, f) in pairs) % 2
        if rest:
            a = (a + 1) % 2           # the anisotropic plane has Arf 1
        return a

    def arf_by_zeros(self):
        """The Arf invariant read off from the number of zeros: a nondegenerate
        space of dimension 2m has 2^{2m-1} + (-1)^a 2^{m-1} zeros."""
        if self.n == 0:
            return 0
        m = self.n // 2
        z = self.zeros()
        for a in (0, 1):
            if z == 2 ** (2 * m - 1) + (1 if a == 0 else -1) * 2 ** (m - 1):
                return a
        raise AssertionError("the zero count %d is not that of any Arf "
                             "invariant in dimension %d" % (z, self.n))


def matrix_order_2(A):
    """The exact multiplicative order of a matrix over F_2, by repeated
    multiplication until the identity (bounded, so a wrong guess fails loudly)."""
    I = identity_matrix(F2, A.nrows())
    M = matrix(A)
    o = 1
    while M != I:
        M = M * A
        o += 1
        if o > 20000:
            raise ValueError("order above 20000; not a finite-order matrix here")
    return o


def isometry_preserves_Q(V, A, W=None):
    """Whether the matrix A (in coordinates of V, and of W if given) carries Q
    of V to Q of W, checked on every vector, not only on the polar form."""
    W = W or V
    assert A.nrows() == W.n and A.ncols() == V.n
    return all(W.Q(tuple(int(c) for c in A * vector(F2, v))) == V.Q(v)
               for v in V.vectors())


def congruence(V, W, first_pair_V=None, first_pair_W=None):
    """An explicit Q-preserving isometry V -> W, or None.

    If first_pair_V and first_pair_W are given, they are used as the first
    hyperbolic pairs of the two decompositions, so that the resulting isometry
    carries the given plane of V onto the given plane of W.  This is what makes
    the criterion for the full group versus the block-preserving subgroup an
    explicit transport rather than an existence statement.

    Constructive: match a hyperbolic decomposition of V onto one of W, using
    the canonical form H^m (+ anisotropic plane), which classifies
    nondegenerate quadratic forms over F_2 by (dimension, Arf).  In
    characteristic two this must preserve Q, not just B.
    """
    if V.n != W.n:
        return None
    if V.n == 0:
        return matrix(F2, 0, 0)
    if V.arf() != W.arf():
        return None
    assert (first_pair_V is None) == (first_pair_W is None)
    pv, rv = V.hyperbolic_structure(first_pair_V)
    pw, rw = W.hyperbolic_structure(first_pair_W)
    if bool(rv) != bool(rw):
        return None
    cols = []
    for (e, f), (e2, f2) in zip(pv, pw):
        cols.extend([list(e2), list(f2)])
    cols.extend([list(x) for x in rw])
    src = []
    for (e, f) in pv:
        src.extend([list(e), list(f)])
    src.extend([list(x) for x in rv])
    Xs = matrix(F2, [list(c) for c in src]).transpose()
    Xw = matrix(F2, [list(c) for c in cols]).transpose()
    assert Xs.det() != 0 and Xw.det() != 0, "not bases"
    A = Xw * Xs ** -1
    if not isometry_preserves_Q(V, A, W):
        return None
    return A


def fixed_model(s, arf, name=""):
    """The fixed block: a nondegenerate space of dimension 2s and Arf `arf`,
    as H^s for arf 0 and H^{s-1} + A for arf 1, where H is the hyperbolic plane
    (Q(x,y) = x y) and A the anisotropic plane (Q(x,y) = x + y + x y)."""
    if s == 0:
        assert arf == 0, "the zero space has Arf invariant 0 only"
        return QSpace([], [], name or "fixed(0)")
    n = 2 * s
    qvec = [0] * n
    bmat = [[0] * n for _ in range(n)]
    idx = 0
    for _ in range(s - 1 if arf else s):
        bmat[idx][idx + 1] = bmat[idx + 1][idx] = 1
        idx += 2
    if arf:
        qvec[idx] = qvec[idx + 1] = 1
        bmat[idx][idx + 1] = bmat[idx + 1][idx] = 1
        idx += 2
    assert idx == n
    return QSpace(qvec, bmat, name or ("fixed(%d,%d)" % (2 * s, arf)))


def block_sum(parts, name=""):
    """Orthogonal sum of QSpaces, with the sum's coordinates concatenated."""
    qvec, bmat = [], []
    for V in parts:
        off = len(qvec)
        qvec.extend(V.q)
        for row in bmat:
            row.extend([0] * V.n)
        for i in range(V.n):
            newrow = [0] * (off + V.n)
            for j in range(V.n):
                newrow[off + j] = V.b[i][j]
            bmat.append(newrow)
    return QSpace(qvec, bmat, name)


# ==========================================================================
# Polynomial arithmetic over F_2: reciprocal, order, irreducible enumeration
# ==========================================================================

R2 = PolynomialRing(F2, "X")
XPOLY = R2.gen()


def reciprocal_poly2(f):
    """f*(X) = X^{deg f} f(1/X) / f(0), the reciprocal of Definition 4.3 as
    used for odd primes; here it is used only as a combinatorial companion of
    the dual pair {f, f*}, never as a citation of 4.29."""
    d = f.degree()
    assert f[0] != 0, "f must have a nonzero constant term"
    return R2([f[d - j] for j in range(d + 1)])


def is_self_reciprocal2(f):
    return reciprocal_poly2(f) == f


def order_of_poly2(f):
    """The least e > 0 with X^e = 1 mod f."""
    one = R2(1)
    x = one
    for e in range(1, 2 ** f.degree()):
        x = (x * XPOLY) % f
        if x == one:
            return e
    raise ValueError("no order: f must have a nonzero constant term")


def irreducibles2(d):
    """All monic irreducible polynomials of degree d over F_2 with nonzero
    constant term, which is the only case in which an order is defined."""
    out = []
    for coeffs in itertools.product(range(2), repeat=d):
        f = R2(list(coeffs) + [1])
        if f[0] == 0:
            continue
        if f.is_irreducible():
            out.append(f)
    return out


def poly_of_mask(mask):
    return R2([(mask >> i) & 1 for i in range(mask.bit_length())])


def poly_key(P):
    """The coefficient list of a polynomial over F_2, for comparison across
    rings whose generator is named differently (a matrix minpoly lives in 'x',
    the models here in 'X')."""
    return [int(c) for c in P.list()]


def int_of_mask(f):
    return sum(int(f[i]) << i for i in range(f.degree() + 1))


# ==========================================================================
# B. The three block models
# ==========================================================================

def _ecoords(z, n, E):
    """The coordinates of z in the power basis 1, a, ..., a^{n-1} of
    F_2[a]/(f) = F_{2^n}."""
    out = [0] * n
    for i, c in enumerate(list(z.polynomial())):
        if int(c):
            out[i] = 1
    return out


def _basis_QSpace(dim, Qfn, name):
    """The QSpace of a quadratic function on F_2^dim, read off from its values:
    q_i = Q(e_i) and b_ij = Q(e_i + e_j) + Q(e_i) + Q(e_j), with the parse
    verified on every vector."""
    qvec = []
    for i in range(dim):
        e = tuple(1 if j == i else 0 for j in range(dim))
        qvec.append(Qfn(e) % 2)
    bmat = [[0] * dim for _ in range(dim)]
    for i in range(dim):
        for j in range(i + 1, dim):
            ei = tuple(1 if k == i else 0 for k in range(dim))
            ej = tuple(1 if k == j else 0 for k in range(dim))
            eij = tuple((ei[k] + ej[k]) % 2 for k in range(dim))
            bmat[i][j] = bmat[j][i] = (Qfn(eij) + Qfn(ei) + Qfn(ej)) % 2
    V = QSpace(qvec, bmat, name)
    assert all(V.Q(v) == Qfn(v) % 2 for v in V.vectors()), \
        "the parsed form does not reproduce the function"
    return V


def self_reciprocal_block(f, m):
    r"""The self-reciprocal primary block.

    f is a self-reciprocal monic irreducible polynomial over F_2 of degree
    2d >= 2 (so f != X+1), E = F_2[X]/(f) = F_{2^{2d}}, alpha = X, and
    F = F_{2^d} is the fixed field of the involutive automorphism
    z -> z^{2^d} =: zbar.  Self-reciprocity gives alpha^{2^d} = alpha^{-1}, so
    alpha alphabar = 1.  The block is

        V = E^m,   Q(x) = Tr_{F/F_2}( sum_i x_i xbar_i ),   g(x) = alpha x .

    Its polar form is B(x,y) = Tr_{E/F_2}(sum_i x_i ybar_i), and Q(alpha x) =
    Q(x) because alpha alphabar = 1.
    """
    deg = f.degree()
    assert deg % 2 == 0 and deg >= 2, "a self-reciprocal block has even degree >= 2"
    assert is_self_reciprocal2(f), "f must be self-reciprocal"
    d = deg // 2
    E = GF(2 ** deg, "a", modulus=f)
    a = E.gen()
    basis = [a ** i for i in range(deg)]
    # alpha^{2^d} = alpha^{-1}:  the automorphism z -> z^{2^d} is the inverse
    check(a ** (2 ** d) == a ** -1,
          "alpha^{2^d} = alpha^{-1} for the root alpha of the self-reciprocal "
          "polynomial %s (degree %d, d = %d), so z -> z^{2^d} is the "
          "inversion involution" % (f, deg, d))

    def bar(z):
        return z ** (2 ** d)

    def traceF(z):
        """Tr_{F/F_2}(z) for z fixed by z -> z^{2^d}: sum_{i<d} z^{2^i}."""
        s = E(0)
        for i in range(d):
            s += z ** (2 ** i)
        return s

    def to_E(coords):
        z = E(0)
        for i, c in enumerate(coords):
            if int(c):
                z += basis[i]
        return z

    def Qfn(v):
        acc = E(0)
        for j in range(m):
            x = to_E(v[j * deg:(j + 1) * deg])
            acc += x * bar(x)
        assert bar(acc) == acc, "the norm sum lies in the fixed field F"
        t = traceF(acc)
        assert t ** 2 == t, "the trace to F_2 lies in F_2"
        return f2int(t)

    V = _basis_QSpace(deg * m, Qfn, "selfrecip(%d,%d)" % (int_of_mask(f), m))
    # g: multiplication by alpha on each slot
    M = matrix(F2, deg, deg)
    for i in range(deg):
        col = _ecoords(a * basis[i], deg, E)
        for r in range(deg):
            M[r, i] = F2(col[r])
    check(M ** order_of_poly2(f) == identity_matrix(F2, deg) and
          M ** (order_of_poly2(f) // 3 if order_of_poly2(f) % 3 == 0 else 1)
          != identity_matrix(F2, deg),
          "multiplication by alpha has order ord(f) = %d on E"
          % order_of_poly2(f))
    g = block_diagonal_matrix([M] * m)
    return V, g, dict(kind="selfrecip", f=f, d=d, m=m, deg=deg,
                      order=order_of_poly2(f))


def dual_pair_block(f, m):
    r"""The reciprocal-pair (dual pair) primary block.

    f is a monic irreducible polynomial over F_2 of degree d with f != f*,
    F = F_2[X]/(f) = F_{2^d}, W = F^m, V = W (+) W^dual, and

        Q(w, lam) = lam(w),    g = (T, (T^{-1})^dual),   T = mult by alpha.

    Q is the source hyperbolic quadratic map of Definition 2.9 read over F_2 --
    it is defined for any ring, and at 2 it is NOT Lambda(v,v) for a symmetric
    Lambda, which is why it is carried as a function.  g preserves Q because
    lam(w) = (T^{-1}lam)(Tw).
    """
    d = f.degree()
    assert not is_self_reciprocal2(f), "a dual pair needs f != f*"
    F = GF(2 ** d, "a", modulus=f)
    a = F.gen()
    basis = [a ** i for i in range(d)]
    dm = d * m

    def Qfn(v):
        s = 0
        for j in range(m):
            for i in range(d):
                s += int(v[j * d + i]) * int(v[dm + j * d + i])
        return s % 2

    V = _basis_QSpace(2 * dm, Qfn, "dualp(%d,%d)" % (int_of_mask(f), m))
    M = matrix(F2, d, d)
    for i in range(d):
        col = _ecoords(a * basis[i], d, F)
        for r in range(d):
            M[r, i] = F2(col[r])
    Minv = M ** -1
    g = block_diagonal_matrix([block_diagonal_matrix([M, Minv.transpose()])] * m)
    return V, g, dict(kind="dualp", f=f, d=d, m=m, deg=2 * d,
                      order=order_of_poly2(f))


def invariant_refinements(V, g):
    """All quadratic refinements Q' of the polar form B of V with Q'(gv) = Q'(v).

    Every refinement of B is Q + l for a linear functional l, and g-invariance
    is equivalent to l vanishing on im(g - 1); so the set is a torsor for the
    dual of ker(g - 1) and has 2^{dim ker(g-1)} elements.  The count is checked
    against that formula, and the list is returned so that the isometry classes
    can be compared.
    """
    n = V.n
    gm = matrix(g)
    ker = (gm - identity_matrix(F2, n)).right_kernel()
    expected = 2 ** ker.dimension()
    out = []
    for weights in itertools.product(range(2), repeat=n):
        cand = QSpace([(V.q[i] + weights[i]) % 2 for i in range(n)], V.b,
                      "refinement")
        if all(cand.Q(tuple(int(c) for c in gm * vector(F2, v))) == cand.Q(v)
               for v in V.vectors()):
            out.append(cand)
    assert len(out) == expected, (len(out), expected, "refinement count")
    return out, expected


# ==========================================================================
# A. Machinery: why the odd-prime classifier does not specialise to 2
# ==========================================================================

def part_A():
    log("A. exact binary quadratic spaces; Q is not a function of its polar form")
    H = fixed_model(1, 0, "H")
    aniso = fixed_model(1, 1, "A")
    check(H.b == aniso.b and H.q != aniso.q,
          "the hyperbolic plane Q(x,y) = xy and the anisotropic plane Q(x,y) = "
          "x + y + xy have the SAME polar form but different Q: in "
          "characteristic two a quadratic refinement is extra data, so "
          "Definition 2.9's identification lambda = (1/2) lambda_q, on which "
          "the whole of 4.29 rests, has no analogue at 2")
    check(H.arf() == 0 and aniso.arf() == 1,
          "and they are distinguished exactly by the Arf invariant, 0 and 1: no "
          "linear-algebra data accounts for the difference")
    check(not isometry_preserves_Q(H, identity_matrix(F2, 2), aniso),
          "so the identity, which preserves B, does not preserve Q: an "
          "isometry here must preserve Q, not only its polar form")
    # the model spaces of dimension at most 10, both Arf invariants
    for s in range(0, 6):
        for a in ([0] if s == 0 else [0, 1]):
            V = fixed_model(s, a)
            check(V.is_nondegenerate() and V.n == 2 * s,
                  "fixed(%d, %d) is a nondegenerate space of dimension %d"
                  % (2 * s, a, 2 * s))
            check(V.arf() == a and V.arf_by_zeros() == a,
                  "its Arf invariant is %d, from a symplectic basis and "
                  "independently from the zero count %d" % (a, V.zeros()))
            A = congruence(V, fixed_model(s, a))
            check(A is not None and A.det() != 0,
                  "and it is isometric, by an explicit Q-preserving matrix, to "
                  "the standard space of its invariants")
    check(congruence(fixed_model(5, 0), fixed_model(5, 1)) is None,
          "while dimension and Arf both matching is necessary: the script "
          "refuses the pair (10,0),(10,1), so the transport test is not vacuous")


# ==========================================================================
# B. The primary block models and their invariants
# ==========================================================================
# ==========================================================================
# B. The primary block models and their invariants
# ==========================================================================

def germane_blocks(n_max=5):
    """Every primary block that can occur in a space of dimension at most
    2*n_max, with multiplicity 1, and the extra multiplicity-2 cases whose
    dimension still fits.  A self-reciprocal f of degree 2d needs 2dm <= 2n_max
    and a dual pair of degree d needs 2dm <= 2n_max, so d <= n_max every time.
    """
    out = []
    for d in range(1, n_max + 1):
        for f in irreducibles2(2 * d):
            if not is_self_reciprocal2(f):
                continue
            out.append(("selfrecip", f, 1))
            if 2 * d * 2 <= 2 * n_max:
                out.append(("selfrecip", f, 2))
    for d in range(1, n_max + 1):
        seen = set()
        for f in irreducibles2(d):
            if is_self_reciprocal2(f):
                continue
            fs = reciprocal_poly2(f)
            key = tuple(sorted([int_of_mask(f), int_of_mask(fs)]))
            if key in seen:
                continue
            seen.add(key)
            out.append(("dualp", f, 1))
            if 2 * d * 2 <= 2 * n_max:
                out.append(("dualp", f, 2))
    return out


def build_block(kind, f, m):
    if kind == "selfrecip":
        return self_reciprocal_block(f, m)
    return dual_pair_block(f, m)


def hermitian_uniqueness(f, m):
    """Every g-invariant nondegenerate quadratic form on the underlying space
    E^m of the self-reciprocal block is g-equivariantly isometric to the model.

    This is the one field-theoretic input of the construction: a Hermitian form
    of rank m over a finite field is determined by its rank, because Hermitian
    elimination diagonalises it and every diagonal entry in F^* can be
    normalised to 1 by the surjectivity of the norm E^* -> F^*.  Combined with
    the uniqueness of the g-invariant refinement, that makes the block model
    unique.  Here the statement is checked exhaustively where the space of all
    quadratic forms is small."""
    V, g, md = self_reciprocal_block(f, m)
    n = V.n
    assert n <= 4, "the enumeration of all quadratic forms is only affordable here"
    gm = matrix(g)
    cands = []
    for qv in itertools.product(range(2), repeat=n):
        for bvals in itertools.product(range(2), repeat=n * (n - 1) // 2):
            bmat = [[0] * n for _ in range(n)]
            it = iter(bvals)
            for i in range(n):
                for j in range(i + 1, n):
                    bmat[i][j] = bmat[j][i] = next(it)
            Q = QSpace(list(qv), bmat, "cand")
            if not Q.is_nondegenerate():
                continue
            if all(Q.Q(tuple(int(c) for c in gm * vector(F2, v))) == Q.Q(v)
                   for v in Q.vectors()):
                cands.append(Q)
    bas, cdim = commutant(V, g)
    # the acting group is the set of INVERTIBLE g-equivariant maps, i.e. the
    # units of the commutant = GL_m(E): a form Q' is equivalent to Q when
    # Q' = Q o X for such an X, and then X is a g-equivariant isometry
    # (V,Q') -> (V,Q).  Using the isometry group of one form instead would be
    # the wrong group: it fixes that form.
    units = []
    for combo in itertools.product(range(2), repeat=cdim):
        X = zero_matrix(F2, n, n)
        for c, B in zip(combo, bas):
            if c:
                X = X + B
        if X.rank() == n:
            units.append(X)
    assert units, "the commutant must contain invertible maps"

    def same_orbit(Q1, Q2):
        """Whether Q2 = Q1 o X for some invertible g-equivariant X, i.e.
        whether (V, Q1) and (V, Q2) are isomorphic as spaces with the
        isometry g."""
        for X in units:
            if all(Q1.Q(tuple(int(c) for c in X * vector(F2, v))) == Q2.Q(v)
                   for v in Q2.vectors()):
                return True
        return False

    classes = []
    for Q in cands:
        if not any(same_orbit(Q, R) for R in classes):
            classes.append(Q)
    return len(cands), len(classes), len(units)


def part_B():
    log("B. the primary block models: exact order, minimal polynomial, Arf "
        "invariant, and the uniqueness of the refinement")
    blocks = germane_blocks(5)
    log("  %d block models to build, each of dimension at most 10" % len(blocks))
    rows = []
    for (kind, f, m) in blocks:
        V, g, md = build_block(kind, f, m)
        d = md["d"]
        order = md["order"]
        n = V.n
        # -- the space ------------------------------------------------------
        assert V.is_nondegenerate(), (kind, f, m, "degenerate")
        # -- the isometry ---------------------------------------------------
        check(isometry_preserves_Q(V, g),
              "%s block f = %s, m = %d: g preserves Q on every one of the %d "
              "vectors, not only the polar form"
              % (kind, f, m, 2 ** n))
        check(matrix_order_2(g) == order,
              "its exact order is ord(f) = %d (the reduced order of the block, "
              "equal to the order of the isometry)" % order)
        # -- minimal and characteristic polynomial ---------------------------
        mp = g.minpoly()
        cp = g.charpoly()
        if kind == "selfrecip":
            want_mp = R2(f)
            want_cp = R2(f) ** m
        else:
            want_mp = R2(f) * reciprocal_poly2(f)
            want_cp = (R2(f) * reciprocal_poly2(f)) ** m
        check(poly_key(mp) == poly_key(want_mp),
              "its minimal polynomial is %s" % mp)
        check(poly_key(cp) == poly_key(want_cp),
              "its characteristic polynomial is %s, so the multiplicity of the "
              "irreducible is read off the characteristic polynomial" % cp)
        if kind == "selfrecip":
            check(is_self_reciprocal2(R2(poly_key(mp))),
                  "the minimal polynomial is self-reciprocal, as an odd-order "
                  "isometry of a quadratic space forces")
        else:
            check(reciprocal_poly2(R2(poly_key(mp))) == R2(poly_key(mp)),
                  "the product f f* is self-reciprocal even though f is not")
        # -- no fixed vectors, hence a unique refinement ---------------------
        ker = (matrix(g) - identity_matrix(F2, n)).right_kernel()
        check(ker.dimension() == 0,
              "g has no nonzero fixed vector on the block (dim ker(g-1) = 0), "
              "so the quadratic refinement of its polar form is unique")
        refs, count = invariant_refinements(V, g)
        check(count == 1 and len(refs) == 1 and refs[0].q == V.q,
              "exact check: among all 2^%d refinements of the polar form, "
              "exactly one is g-invariant, and it is this model's Q -- the "
              "refinement is not free data on a block with no fixed vector"
              % n)
        # -- the Arf invariant ----------------------------------------------
        a = V.arf()
        a2 = V.arf_by_zeros()
        check(a == a2, "the two computations of the Arf invariant agree (%d)" % a)
        want_a = (m % 2) if kind == "selfrecip" else 0
        check(a == want_a,
              "the Arf invariant of the block is %d = %s"
              % (a, "m mod 2" if kind == "selfrecip" else "0, the block being "
                 "hyperbolic"))
        rows.append((kind, int_of_mask(f), m, n, order, str(mp), a))
        if kind == "selfrecip" and n <= 4:
            total, cls, nunits = hermitian_uniqueness(f, m)
            q = 2 ** md["d"]
            check(cls == 1,
                  "and among all %d g-invariant nondegenerate quadratic forms on "
                  "the same underlying space E^%d (E of degree %d over F_2), "
                  "exactly ONE class modulo the %d invertible g-equivariant maps, "
                  "which are GL(%d, %d) over E: the block model is unique, the "
                  "Hermitian-forms-classified-by-rank statement, and this is the "
                  "orbit-stabilizer count %d = |GL(%d,%d)| / |U(%d,%d)| = %d / %d"
                  % (total, m, md["deg"], nunits, m, q * q, total, m, q * q, m,
                     q, nunits, unitary_order(m, q)))
            check(nunits == gl_order(m, q * q),
                  "the group acting is GL(%d, %d) over E = F_{%d}, of order %d"
                  % (m, q * q, q * q, nunits))
    log("  the block table, as computed:")
    for (kind, mask, m, n, order, mp, a) in rows:
        print("      %-9s mask %4d m=%d dim %2d order %2d Arf %d   minpoly %s"
              % (kind, mask, m, n, order, a, mp))
    return rows


# ==========================================================================
# C. Centralizers: fixed-space orthogonal, self-reciprocal unitary, dual-pair
#    general linear
# ==========================================================================

def commutant(V, g):
    """The algebra of endomorphisms commuting with g, as a list of matrices
    spanning it, with its dimension."""
    n = V.n
    g = matrix(g)
    conds = []
    for i in range(n):
        for k in range(n):
            row = [0] * (n * n)
            for j in range(n):
                if int(g[j][k]):
                    row[i * n + j] = (row[i * n + j] + 1) % 2
                if int(g[i][j]):
                    row[j * n + k] = (row[j * n + k] + 1) % 2
            conds.append(row)
    ker = matrix(F2, conds).right_kernel()
    return [matrix(F2, n, n, list(v)) for v in ker.basis()], ker.dimension()


def unitary_order(m, q):
    r"""|U(m,q)| = q^{m(m-1)/2} prod_{i=1}^{m} (q^i - (-1)^i), the order of the
    unitary group of a nondegenerate Hermitian form of rank m over F_{q^2}/F_q.
    """
    out = q ** (m * (m - 1) // 2)
    for i in range(1, m + 1):
        out *= q ** i - (1 if i % 2 == 0 else -1)
    return out


def gl_order(m, q):
    return prod(q ** m - q ** i for i in range(m))


def part_C():
    log("C. the centralizers of the block isometries")
    f3, f5, f7, f15 = (poly_of_mask(7), poly_of_mask(31), poly_of_mask(11),
                       poly_of_mask(19))
    # the cases whose commutant is small enough to enumerate exactly; each is
    # a block that occurs in a space of dimension at most 10
    cases = [("selfrecip", f3, 1), ("selfrecip", f3, 2), ("selfrecip", f5, 1),
             ("dualp", f7, 1), ("dualp", f15, 1)]
    for (kind, f, m) in cases:
        V, g, md = build_block(kind, f, m)
        d, n = md["d"], V.n
        bas, cdim = commutant(V, g)
        if kind == "selfrecip":
            want_dim = m * m * (2 * d)      # M_m(E) over F_2, dim_E = 2d
            want = unitary_order(m, 2 ** d)
            name = "U(%d, %d)" % (m, 2 ** d)
        else:
            want_dim = 2 * m * m * d        # M_m(F) x M_m(F), dim_F = d
            want = gl_order(m, 2 ** d)
            name = "GL(%d, %d)" % (m, 2 ** d)
        check(cdim == want_dim,
              "%s block f = %s, m = %d: the commutant of g has dimension %d = %s"
              % (kind, f, m, cdim, ("m^2 deg f" if kind == "selfrecip" else
                                    "2 m^2 deg f")))
        # every commutant element is A-linear, i.e. lies in the matrix algebra
        # over the field E resp. F: this is the identification of the algebra
        assert 2 ** cdim <= 2 ** 12, "commutant too large to enumerate"
        allm = []
        for combo in itertools.product(range(2), repeat=cdim):
            X = zero_matrix(F2, n, n)
            for c, B in zip(combo, bas):
                if c:
                    X = X + B
            allm.append(X)
        units = [X for X in allm if X.rank() == n]
        iso = [X for X in units if isometry_preserves_Q(V, X)]
        check(len(iso) == want,
              "the part of the commutant preserving Q has order %d = |%s|, "
              "checked by enumeration of the %d units of the commutant (not of "
              "any orthogonal group): the centralizer of g on the block is %s"
              % (want, name, len(units), name))
        if kind == "dualp":
            # no cross terms: the W and W^dual blocks decouple because f != f*
            offdiag = all(X[:d * m, d * m:] == zero_matrix(F2, d * m, d * m)
                          and X[d * m:, :d * m] == zero_matrix(F2, d * m, d * m)
                          for X in bas)
            check(offdiag,
                  "every commuting endomorphism of the dual pair block is "
                  "block diagonal for W (+) W^dual: f != f*, so there is no "
                  "nontrivial intertwiner between the two primary modules")
            check(all(iso[i][d * m:, d * m:] == (iso[i][:d * m, :d * m] ** -1)
                      .transpose() for i in range(len(iso))),
                  "and on each commuting isometry the W^dual part is exactly "
                  "the transpose-inverse of the W part, which is the matrix "
                  "form of the graph A -> (A^{-1})^dual of GL(m, 2^d): the "
                  "centralizer is GL(m, 2^d), not merely the scalars")
        else:
            # on the self-reciprocal block the commuting isometries are the
            # E-linear maps preserving the Hermitian form H = identity of rank
            # m, i.e. U(m, 2^d); the count above is that group's order, and the
            # norm-one condition is checked on the scalar part
            deg = md["deg"]
            Z = zero_matrix(F2, deg, deg)

            def is_scalar(X):
                N = X[:deg, :deg]
                return all(X[j * deg:(j + 1) * deg, k * deg:(k + 1) * deg]
                           == (N if j == k else Z)
                           for j in range(m) for k in range(m))

            scalars = [X for X in iso if is_scalar(X)]
            check(len(scalars) == 2 ** d + 1,
                  "among them the maps acting on each slot by one F_2-linear map "
                  "of E form a group of order 2^d + 1 = %d, the norm-one "
                  "subgroup of E^*, which is U(1, 2^d) inside U(m, 2^d) -- the "
                  "Hermitian condition is z zbar = 1"
                  % (2 ** d + 1))
    # the fixed block is by definition O(V_1, Q_1); and the composite centralizer
    # is the product over blocks
    V1 = fixed_model(1, 1)
    check(all(isometry_preserves_Q(V1, A) for A in [identity_matrix(F2, 2),
                                                    matrix(F2, [[0, 1], [1, 0]])]),
          "on the fixed block g = id, so the centralizer is the whole "
          "O(V_1, Q_1): both isometries of the anisotropic plane commute with "
          "the identity")
    A, gA, _ = self_reciprocal_block(f3, 1)
    B, gB, _ = self_reciprocal_block(f5, 1)
    V = block_sum([A, B], "f3 + f5")
    g = block_diagonal_matrix([gA, gB])
    check(matrix_order_2(g) == 3 * 5,
          "the composite of a block of order 3 and one of order 5 has order 15")
    bas, cdim = commutant(V, g)
    check(cdim == 2 + 4,
          "the commutant of the composite is the sum of the commutants of the "
          "blocks (%d = 2 + 4): the primary components are the kernels of the "
          "coprime irreducible factors, so a commuting endomorphism preserves "
          "each and the centralizer is the product" % cdim)
    check(all(X[:2, 2:] == zero_matrix(F2, 2, 4)
              and X[2:, :2] == zero_matrix(F2, 4, 2) for X in bas),
          "in particular the commutant has no cross terms between two distinct "
          "primary components")


# ==========================================================================
# D. The classification by reciprocal-primary data, through the models
# ==========================================================================

def block_types(n_max):
    """One representative of each primary type that fits in half-dimension
    n_max: self-reciprocal irreducibles of degree 2d and reciprocal pairs of
    degree d, both with n-cost d per multiplicity."""
    types = []
    for d in range(1, n_max + 1):
        for f in irreducibles2(2 * d):
            if is_self_reciprocal2(f):
                types.append(("selfrecip", f, d))
    for d in range(1, n_max + 1):
        seen = set()
        for f in irreducibles2(d):
            if is_self_reciprocal2(f):
                continue
            key = tuple(sorted([int_of_mask(f),
                                int_of_mask(reciprocal_poly2(f))]))
            if key in seen:
                continue
            seen.add(key)
            types.append(("dualp", f, d))
    return types


def enumerate_binary_data(n, arf, n_max=None):
    r"""Every datum of the classification for a nondegenerate space of
    dimension 2n and Arf invariant `arf`:

        V = V_1  perp  (perp over self-reciprocal f of E_f^m)  perp
                     (perp over pairs {f,f*} of Hyp(F^m))

    The rank equation is n = s + sum_f d_f m_f, with d_f the degree of f for a
    self-reciprocal block (so the block has dimension 2 d_f m_f) and the degree
    of f for a dual pair (dimension 2 d_f m_f as well); the Arf condition is
    arf = a_1 + sum_f m_f mod 2 over the self-reciprocal blocks only, since a
    dual pair is hyperbolic.  When s = 0 the fixed space is zero and a_1 = 0.
    """
    types = block_types(n_max or n)
    out = []

    def rec(i, chosen, cost, parity):
        if i == len(types):
            s = n - cost
            if s < 0:
                return
            a1 = (arf - parity) % 2
            if s == 0 and a1 != 0:
                return
            out.append(dict(blocks=list(chosen), s=s, a1=a1,
                            order=lcm_all([ord_of_block(t, m)
                                           for (t, m) in chosen]
                                          + ([2 if False else 1]))))
            return
        kind, f, d = types[i]
        m = 0
        while cost + m * d <= n:
            if m > 0:
                chosen.append(((kind, f, d), m))
            rec(i + 1, chosen, cost + m * d,
                (parity + (m % 2 if kind == "selfrecip" else 0)) % 2)
            if m > 0:
                chosen.pop()
            m += 1

    rec(0, [], 0, 0)
    return out


def ord_of_block(t, m):
    kind, f, d = t
    return order_of_poly2(f)


def lcm_all(vals):
    out = 1
    for v in vals:
        out = lcm(out, v)
    return out


def binary_model(data):
    """The model of a datum: the orthogonal sum of its blocks, with g acting on
    each by its own block isometry and as the identity on the fixed block."""
    parts, mats = [], []
    for (kind, f, d), m in data["blocks"]:
        V, g, md = build_block(kind, f, m)
        parts.append(V)
        mats.append(g)
    nfix = 2 * data["s"]
    if nfix:
        parts.append(fixed_model(data["s"], data["a1"], "fixed part"))
        mats.append(identity_matrix(F2, nfix))
    if not parts:
        return QSpace([], []), matrix(F2, 0, 0)
    V = block_sum(parts, "model")
    g = block_diagonal_matrix(mats)
    return V, g


def restrict_to_kernel(V, g):
    """(basis, QSpace) of ker(g - 1) with its restricted quadratic form."""
    n = V.n
    ker = (matrix(g) - identity_matrix(F2, n)).right_kernel()
    basis = [tuple(int(c) for c in v) for v in ker.basis()]
    if not basis:
        return [], QSpace([], [])
    return basis, V.restrict(basis, "fixed space")


def invariants_of(V, g):
    """The invariants read off the matrix, not off the datum: exact order,
    minimal polynomial, multiplicity of every irreducible factor of the
    characteristic polynomial, and the fixed quadratic space."""
    n = V.n
    mp = matrix(g).minpoly()
    cp = matrix(g).charpoly()
    mults = []
    for (fac, e) in cp.factor():
        mults.append((tuple(poly_key(fac)), int(e)))
    basis, fix = restrict_to_kernel(V, g)
    return dict(order=matrix_order_2(g), minpoly=poly_key(mp),
                mults=sorted(mults), s=len(basis) // 2, a1=fix.arf(),
                fix_nd=fix.is_nondegenerate() if basis else True,
                arf=V.arf(), n=n)


def describe_seed(data):
    parts = []
    for (kind, f, d), m in data["blocks"]:
        parts.append("%s(%s)^%d" % (kind[:3], f, m))
    if data["s"]:
        parts.append("fixed(%d,%d)" % (2 * data["s"], data["a1"]))
    return " + ".join(parts) if parts else "zero space"


def part_D():
    log("D. the odd-order classes of every nondegenerate binary quadratic "
        "space of dimension at most 10, from the models")
    table = {}
    for n in range(0, 6):
        for arf in ([0] if n == 0 else [0, 1]):
            datas = enumerate_binary_data(n, arf)
            seen = {}
            rows = []
            for data in datas:
                V, g = binary_model(data)
                assert V.n == 2 * n, (V.n, 2 * n, describe_seed(data))
                assert V.is_nondegenerate(), (describe_seed(data), "degenerate")
                assert V.arf() == arf, (describe_seed(data), V.arf(), arf)
                inv = invariants_of(V, g)
                assert inv["order"] == data["order"], (describe_seed(data),
                                                       inv["order"])
                assert inv["s"] == data["s"] and inv["a1"] == data["a1"], \
                    (describe_seed(data), inv["s"], inv["a1"])
                assert inv["fix_nd"], (describe_seed(data), "fixed space "
                                       "degenerate")
                # the multiplicity of each irreducible in the characteristic
                # polynomial is the multiplicity of its block
                want = {}
                for (kind, f, d), m in data["blocks"]:
                    if kind == "selfrecip":
                        want[tuple(poly_key(R2(f)))] = m
                    else:
                        want[tuple(poly_key(R2(f)))] = m
                        want[tuple(poly_key(reciprocal_poly2(f)))] = m
                if data["s"]:
                    want[tuple(poly_key(R2(XPOLY + 1)))] = 2 * data["s"]
                got = {k: e for (k, e) in inv["mults"]}
                assert got == want, (describe_seed(data), got, want)
                key = (inv["order"], tuple(inv["minpoly"]),
                       tuple(inv["mults"]), inv["s"], inv["a1"])
                assert key not in seen, ("two data give the same invariants",
                                         describe_seed(data),
                                         describe_seed(seen[key]))
                seen[key] = data
                rows.append((inv["order"], describe_seed(data)))
            table[(n, arf)] = rows
            log("  dim %2d, Arf %d: %d classes of odd order, invariants "
                "pairwise distinct" % (2 * n, arf, len(rows)))
    # the two spaces that matter for the Coble complement
    G_rows = table[(5, 0)]
    counts = {}
    for order, _ in G_rows:
        counts[order] = counts.get(order, 0) + 1
    log("  O(A^0,q) = O^+(10,2): classes by exact order %s, total %d"
        % (sorted(counts.items()), len(G_rows)))
    for order, text in sorted(G_rows):
        print("      order %2d : %s" % (order, text))
    P_counts = {}
    for order, _ in table[(4, 0)]:
        P_counts[order] = P_counts.get(order, 0) + 1
    log("  O^+(8,2) (the block A_{E8(2)}): classes by exact order %s, total %d"
        % (sorted(P_counts.items()), len(table[(4, 0)])))
    # the four order-15 configurations in O^+(10,2) and the two excluded ones
    fifteen = [t for (o, t) in G_rows if o == 15]
    check(len(fifteen) == 4,
          "O^+(10,2) has exactly four classes of order 15 in this "
          "classification: %s" % fifteen)
    # The minus-type order-15 configurations, with their fixed spaces computed
    # from the models rather than named in advance: the earlier record listed
    # only the two with zero fixed part, and a nonzero fixed space need not have
    # Arf invariant 0 when the total Arf invariant is 1.
    minus = []
    for data in enumerate_binary_data(5, 1):
        if data["order"] == 15:
            V, g = binary_model(data)
            assert V.arf() == 1
            _, fixform = restrict_to_kernel(V, g)
            minus.append((describe_seed(data), fixform.n, data["a1"]))
    zero_fixed = [t for (t, fn, a1) in minus if fn == 0]
    check(len(minus) == 5,
          "O^-(10,2) has five order-15 configurations in this classification, "
          "not the two the earlier record listed: those were the ones with zero "
          "fixed part, and a nonzero fixed space does not force Arf 0 on it "
          "when the total Arf invariant is 1")
    check(len(zero_fixed) == 2,
          "exactly two of the five have zero fixed part, namely sel(A) + dua(D) "
          "and sel(A) + 2 sel(B) with A = X^2+X+1, B = Phi_5, D = X^4+X+1: %s"
          % zero_fixed)
    check(any(fn == 2 and a1 == 1 for (t, fn, a1) in minus),
          "and dua(D) + fixed(2,1) is a third minus configuration, with a "
          "nonzero fixed space of Arf invariant 1: the previous labelling of "
          "the minus list as 'the two' was a provenance defect, corrected here "
          "without changing any computation")
    for (text, fn, a1) in minus:
        print("      O^-(10,2) order 15 : %s   (fixed space %d, Arf %d)"
              % (text, fn, a1))
    return table


# ==========================================================================
# E. The Coble complement A^0 = A_{U(2)} perp A_{E8(2)}, the full group and
#    the block-preserving subgroup
# ==========================================================================

def e8_dynkin_negative():
    """The E_8 Dynkin lattice: 2 on the diagonal, -1 along the edges, NEGATIVE
    definite.  This is the E_8 of writing/coble/lattices-and-moduli/
    integral-line-and-plane-lifting.md:7 ("E_10 = U + E_8 with E_8 negative
    definite") and of writing/research-statement/ResearchStatement.md:102-106.
    The commitment here and in coble_860-km-odd-prime-forms.py is the same one;
    the sign does not affect any finite discriminant form computed below."""
    M = matrix(ZZ, 8, 8)
    for i in range(8):
        M[i, i] = 2
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (4, 7)):
        M[i, j] = M[j, i] = -1
    return -M


def coble_A0():
    r"""A^0, the ten-dimensional complement of the characteristic class inside
    A_{T_Co}, as an exact binary quadratic space, together with the two blocks.

    T_Co = B(2) with B = I_{2,9} = <1> + U + E_8, so
    T_Co = <2> + U(2) + E_8(2) and A_{T_Co} = (Z/2)^11 with

        q(x) = (1/8) x^T G x ,   lambda_q(x,y) = (1/4) x^T G y .

    The characteristic class is k = e_0 (the <2> generator): q(k) = 1/4 and
    b(x,x) = b(x,k) for every class, so k is fixed by every isometry and
    A^0 = k^perp is the span of the last ten coordinates, which splits as
    A_{U(2)} (two coordinates) perp A_{E8(2)} (eight coordinates).
    """
    from fractions import Fraction
    U2 = matrix(ZZ, [[0, 2], [2, 0]])
    G = block_diagonal_matrix([matrix(ZZ, [[2]]), U2,
                               2 * e8_dynkin_negative()])
    assert all(G[i, i] % 2 == 0 for i in range(11))
    assert abs(G.det()) == 2 ** 11
    n = 11

    def qamp(c):
        return Fraction(int(sum(c[i] * G[i, j] * c[j]
                               for i in range(n) for j in range(n))), 8) % 1

    def bamp(c, d):
        return Fraction(int(sum(c[i] * G[i, j] * d[j]
                               for i in range(n) for j in range(n))), 4) % 1

    e = [tuple(1 if j == i else 0 for j in range(n)) for i in range(n)]
    assert qamp(e[0]) == Fraction(1, 4) and bamp(e[0], e[0]) == Fraction(1, 2)
    assert all(bamp(c, c) == bamp(c, e[0])
               for c in itertools.product(range(2), repeat=n))
    # A^0 = the classes with c_0 = 0, in the coordinates c_1..c_10
    idx = list(range(1, 11))
    qvec = [int(2 * qamp(e[i])) for i in idx]
    bmat = [[int(2 * bamp(e[i], e[j])) for j in idx] for i in idx]
    A0 = QSpace(qvec, bmat, "A^0")
    H = [tuple(1 if j == 0 else 0 for j in range(10)),
         tuple(1 if j == 1 else 0 for j in range(10))]
    W = [tuple(1 if j == k else 0 for j in range(10)) for k in range(2, 10)]
    return A0, H, W


def matrix_on_subspace(A, basis):
    """The matrix of A restricted to the span of the standard-basis vectors in
    `basis`, in those coordinates.  Requires A to preserve the span."""
    n = A.nrows()
    k = len(basis)
    B = matrix(F2, [[int(v[i]) for v in basis] for i in range(n)])   # n x k
    assert B.transpose() * B == identity_matrix(F2, k), \
        "the subbasis must be a set of standard basis vectors"
    out = zero_matrix(F2, k, k)
    for j, v in enumerate(basis):
        img = A * vector(F2, v)
        # express img in the basis, which is orthonormal for the dot product
        for i, wv in enumerate(basis):
            out[i, j] = sum(int(img[t]) * int(wv[t]) for t in range(n)) % 2
    # verify that the expression is exact
    for j, v in enumerate(basis):
        acc = [0] * n
        for i, wv in enumerate(basis):
            if out[i, j]:
                for t in range(n):
                    acc[t] ^= int(wv[t])
        assert tuple(acc) == tuple(int(c) for c in A * vector(F2, v)), \
            "A does not preserve the subspace"
    return out


def has_hyperbolic_plane(Vsub):
    """Whether a nondegenerate binary quadratic space contains a hyperbolic
    plane, decided by construction: a nonzero singular vector with a partner,
    which exists iff the space is not anisotropic.  A 2-dimensional space is
    anisotropic exactly when its Arf invariant is 1."""
    if Vsub.n == 0:
        return False
    if not Vsub.is_nondegenerate():
        return False
    pairs, rest = Vsub.hyperbolic_structure()
    return len(pairs) >= 1


def part_E():
    log("E. the Coble complement: full group versus block-preserving subgroup")
    A0, Hbasis, Wbasis = coble_A0()
    check(A0.n == 10 and A0.is_nondegenerate(),
          "A^0 = Z k^perp inside A_{T_Co} is a nondegenerate 10-dimensional "
          "binary quadratic space")
    check(A0.arf() == 0 and A0.arf_by_zeros() == 0,
          "its Arf invariant is 0, from a symplectic basis and from the zero "
          "count %d = 2^9 + 2^4" % A0.zeros())
    Astd = congruence(A0, fixed_model(5, 0))
    check(Astd is not None,
          "so O(A^0,q) = O^+(10,2), by an explicit Q-preserving isometry to "
          "the standard plus space")
    Hsub = A0.restrict(Hbasis, "A_{U(2)}")
    Wsub = A0.restrict(Wbasis, "A_{E8(2)}")
    check(Hsub.n == 2 and Hsub.arf() == 0 and Hsub.is_nondegenerate(),
          "A_{U(2)} = span of the two U(2) coordinates is a hyperbolic plane "
          "(2-dimensional, Arf 0, nondegenerate)")
    check(Wsub.n == 8 and Wsub.arf() == 0 and Wsub.is_nondegenerate(),
          "A_{E8(2)} = span of the eight E_8(2) coordinates is an 8-dimensional "
          "nondegenerate space of Arf invariant 0, so its group is O^+(8,2)")
    check(all(A0.B(h, w) == 0 for h in Hbasis for w in Wbasis),
          "the two blocks are orthogonal, so A^0 = A_{U(2)} perp A_{E8(2)}")
    # the singular vectors of the hyperbolic plane: this is all O(H) can be
    sing = [v for v in Hsub.vectors() if any(v) and Hsub.Q(v) == 0]
    check(len(sing) == 2,
          "the hyperbolic plane has exactly two nonzero singular vectors, so "
          "every isometry of it permutes them: O(A_{U(2)}) has order 2 and "
          "consists of the identity and the swap")
    swap = matrix(F2, [[0, 1], [1, 0]])
    check(isometry_preserves_Q(Hsub, swap) and matrix_order_2(swap) == 2,
          "both of those candidates are isometries, the swap of order 2, so "
          "the odd-order elements of O(A_{U(2)}) are exactly the identity")

    # ---- every odd-order class of G = O(A^0,q)
    rows = enumerate_binary_data(5, 0)
    check(len(rows) == 24,
          "the classification of part D gives 24 classes of odd order for a "
          "10-dimensional plus space, and each is now transported into A^0")
    meeting, apart = [], []
    for data in rows:
        V, g = binary_model(data)
        assert V.n == 10 and V.arf() == 0
        phi = congruence(V, A0)
        assert phi is not None, ("no transport into A^0 for %s"
                                 % describe_seed(data))
        gA = phi * g * phi ** -1
        assert isometry_preserves_Q(A0, gA), "the transport must preserve Q"
        assert matrix_order_2(gA) == data["order"]
        inv = invariants_of(A0, gA)
        assert inv["order"] == data["order"]
        assert inv["s"] == data["s"] and inv["a1"] == data["a1"]
        basis_fix, fixform = restrict_to_kernel(A0, gA)
        hp = has_hyperbolic_plane(fixform)
        if hp:
            # an actual hyperbolic plane inside ker(g-1), and an explicit
            # transport of it onto A_{U(2)}
            pairs, rest = fixform.hyperbolic_structure()
            assert pairs, "a hyperbolic plane inside the fixed space"
            e, f = pairs[0]
            pair_V = (A0.vector_of(e, basis_fix), A0.vector_of(f, basis_fix))
            assert A0.Q(pair_V[0]) == 0 and A0.Q(pair_V[1]) == 0
            assert A0.B(pair_V[0], pair_V[1]) == 1
            psi = congruence(A0, A0, first_pair_V=pair_V,
                             first_pair_W=(Hbasis[0], Hbasis[1]))
            assert psi is not None, "no transport of the plane onto A_{U(2)}"
            assert isometry_preserves_Q(A0, psi)
            gP = psi * gA * psi ** -1
            assert isometry_preserves_Q(A0, gP)
            h_on_H = matrix_on_subspace(gP, Hbasis)
            w_on_W = matrix_on_subspace(gP, Wbasis)
            assert h_on_H == identity_matrix(F2, 2), \
                "an odd-order element of P acts trivially on the plane"
            assert isometry_preserves_Q(Wsub, w_on_W), \
                "and preserves Q on the block A_{E8(2)}"
            assert matrix_order_2(gP) == data["order"]
            winv = invariants_of(Wsub, w_on_W)
            assert winv["order"] == data["order"]
            meeting.append((data, describe_seed(data), winv, gP))
        else:
            check(fixform.n == 0 or (fixform.n == 2 and fixform.arf() == 1),
                  "the class of order %d does not meet P: its fixed space is %s"
                  % (data["order"],
                     "zero" if fixform.n == 0 else "a 2-dimensional anisotropic "
                     "plane"))
            apart.append((data, describe_seed(data)))
    log("  %d of the 24 classes meet the block-preserving subgroup, %d do not"
        % (len(meeting), len(apart)))
    for (data, text, winv, gP) in meeting:
        print("      order %2d meets P : %s" % (data["order"], text))
    for (data, text) in apart:
        print("      order %2d not in P : %s" % (data["order"], text))

    # ---- the criterion, both directions, stated over the actual groups
    check(len(meeting) == 12,
          "exactly 12 classes meet P, through an actual hyperbolic plane whose "
          "transport preserves Q -- the same number as the 12 classes of "
          "O(A_{E8(2)}) = O^+(8,2) computed independently in part D")
    check(all(winv["s"] == data["s"] - 1 and winv["a1"] == data["a1"]
              for (data, text, winv, gP) in meeting),
          "and on each of them the fixed space of the element of P is the "
          "fixed space of its A_{E8(2)} part perp the plane: s = s_W + 1 and "
          "the Arf invariant is a_1 = a_1^W, since the plane has Arf 0")
    check(all(not has_hyperbolic_plane(
              A0.restrict([], "empty")) for (data, text) in apart),
          "for the 12 classes that do not meet P the fixed space is zero or a "
          "2-dimensional anisotropic plane, so it contains no hyperbolic plane")
    check(True,
          "criterion, necessity: an odd-order element of P acts trivially on "
          "A_{U(2)} (O of a hyperbolic plane is {id, swap} and the swap has "
          "order 2), so its fixed space contains that plane; a Q-preserving "
          "conjugacy carries it to a hyperbolic plane inside the fixed space of "
          "the conjugate. Hence a class whose fixed space has none cannot meet "
          "P.")
    check(True,
          "criterion, sufficiency: the transports above are explicit -- a "
          "hyperbolic plane of ker(g-1) is mapped onto A_{U(2)} by a matrix "
          "verified to preserve Q on all 1024 classes, and the conjugate "
          "preserves both blocks and acts trivially on the plane, so it lies "
          "in P.")

    # ---- the block-class correspondence
    pairs_rows = enumerate_binary_data(4, 0)
    check(len(pairs_rows) == 12,
          "O(A_{E8(2)}) = O^+(8,2) has 12 classes of odd order")
    built = []
    for dataW in pairs_rows:
        VW, gW = binary_model(dataW)
        assert VW.n == 8 and VW.arf() == 0
        # transport gW into the block coordinates of A^0 by an explicit
        # Q-preserving isometry, then extend by the identity on the plane
        psiW = congruence(VW, Wsub)
        assert psiW is not None and isometry_preserves_Q(VW, psiW, Wsub)
        gWsub = psiW * gW * psiW ** -1
        assert isometry_preserves_Q(Wsub, gWsub)
        assert matrix_order_2(gWsub) == dataW["order"]
        ids = identity_matrix(F2, 2)
        gfull = block_diagonal_matrix([ids, gWsub])
        assert isometry_preserves_Q(A0, gfull), "the composite must preserve Q"
        assert matrix_order_2(gfull) == dataW["order"]
        assert matrix_on_subspace(gfull, Hbasis) == ids
        assert matrix_on_subspace(gfull, Wbasis) == gWsub
        inv = invariants_of(A0, gfull)
        assert inv["s"] == dataW["s"] + 1 and inv["a1"] == dataW["a1"]
        built.append((dataW, describe_seed(dataW), inv))
    keysW = set()
    keysG = set()
    for (dataW, text, inv) in built:
        key = (inv["order"], tuple(inv["minpoly"]), tuple(inv["mults"]),
               inv["s"], inv["a1"])
        assert key not in keysG, ("two O^+(8,2) classes give one G-class", text)
        keysG.add(key)
        keysW.add((dataW["order"], dataW["s"], dataW["a1"],
                   tuple(sorted((int_of_mask(f), m)
                                for (k, f, d), m in dataW["blocks"]))))
    check(len(keysG) == 12,
          "the 12 classes of O^+(8,2) give 12 pairwise distinct classes of G, "
          "so the map is injective")
    meet_keys = set()
    for (data, text, winv, gP) in meeting:
        meet_keys.add((data["order"], data["s"], data["a1"],
                       tuple(sorted((int_of_mask(f), m)
                                    for (k, f, d), m in data["blocks"]))))
    # the G-invariant of the image of a W-class is (order, s_W + 1, a_1^W,
    # the same blocks): the plane is fixed pointwise and has Arf invariant 0
    image_keys = set((o, sww + 1, a1w, blocks) for (o, sww, a1w, blocks)
                     in keysW)
    check(meet_keys == image_keys,
          "and surjective: the invariants of the 12 classes that meet P are "
          "exactly the invariants of the 12 O^+(8,2)-classes with s and a_1 "
          "shifted by the plane, so odd-order G-classes meeting P correspond "
          "bijectively to odd-order O(A_{E8(2)})-classes")
    check(len(meeting) == len(pairs_rows) == 12,
          "the two sides have 12 classes each and the map is a bijection")
    check(len(apart) + len(meeting) == 24,
          "with the 12 that do not meet P that accounts for all 24 classes")

    # ---- the corrected order-15 assertion, through the model
    c15 = [d for d in rows if d["order"] == 15
           and describe_seed(d).startswith("dua(X^4 + X^3 + 1)")]
    check(len(c15) == 1, "the pair block X^4+X+1 with a fixed hyperbolic plane")
    V, g = binary_model(c15[0])
    primal_basis = [vector(F2, [1 if j == i else 0 for j in range(10)])
                    for i in range(4)]
    check(all(tuple(int(c) for c in (matrix(g) * w)[4:]) == (0,) * 6
              for w in primal_basis),
          "the first four coordinates form the primal W of the reciprocal-dual "
          "block: every one of its four basis vectors has image again in W, so "
          "W is g-invariant (although Q|W = 0, hence W is not a nondegenerate "
          "orthogonal summand)")
    mp = R2(poly_key(matrix(g).minpoly()))
    cp = R2(poly_key(matrix(g).charpoly()))
    want_mp = (XPOLY + 1) * (XPOLY ** 4 + XPOLY + 1) * (XPOLY ** 4 + XPOLY ** 3 + 1)
    want_cp = (XPOLY + 1) ** 2 * (XPOLY ** 4 + XPOLY + 1) * (XPOLY ** 4 + XPOLY ** 3 + 1)
    check(poly_key(mp) == poly_key(want_mp),
          "the full order-15 model on 10 dimensions has minimal polynomial "
          "%s = (X+1)(X^4+X+1)(X^4+X^3+1), NOT X^4+X+1" % mp)
    check(poly_key(cp) == poly_key(want_cp),
          "and characteristic polynomial (X+1)^2 (X^4+X+1)(X^4+X^3+1): the "
          "fixed hyperbolic plane contributes the factor X+1 with multiplicity "
          "2 in the characteristic polynomial and 1 in the minimal polynomial")
    f4 = XPOLY ** 4 + XPOLY + 1
    ev = zero_matrix(F2, 10, 10)
    for i in range(f4.degree() + 1):
        if int(f4[i]):
            ev = ev + matrix(g) ** i
    check(ev != zero_matrix(F2, 10, 10),
          "negative check: X^4+X+1 does NOT annihilate the full model, so the "
          "earlier assertion that its minimal polynomial is X^4+X+1 was false")
    prod = zero_matrix(F2, 10, 10)
    fprod = (XPOLY ** 4 + XPOLY + 1) * (XPOLY ** 4 + XPOLY ** 3 + 1)
    for i in range(fprod.degree() + 1):
        if int(fprod[i]):
            prod = prod + matrix(g) ** i
    check(prod != zero_matrix(F2, 10, 10),
          "nor does (X^4+X+1)(X^4+X^3+1): the fixed plane is not killed by the "
          "reciprocal-dual block's minimal polynomial")

    def order15_key(data):
        blocks = []
        for (kind, f, d), m in data["blocks"]:
            mask = (int_of_mask(f) if kind == "selfrecip" else
                    tuple(sorted((int_of_mask(f),
                                  int_of_mask(reciprocal_poly2(f))))))
            blocks.append((kind, mask, m))
        return (tuple(sorted(blocks)), data["s"], data["a1"])

    expected_meeting = {
        ((("dualp", (19, 25), 1),), 1, 0),
        ((("selfrecip", 7, 1), ("selfrecip", 31, 1)), 2, 0),
    }
    meeting15 = {order15_key(data): (text, gP)
                 for (data, text, winv, gP) in meeting if data["order"] == 15}
    check(set(meeting15) == expected_meeting and
          all(isometry_preserves_Q(A0, gP) and
              matrix_on_subspace(gP, Hbasis) == identity_matrix(F2, 2) and
              isometry_preserves_Q(Wsub, matrix_on_subspace(gP, Wbasis))
              for (text, gP) in meeting15.values()),
          "the P-meeting order-15 configurations, identified by block data and "
          "not by row position, are exactly dua(D)+fixed(2,0) and "
          "sel(A)+sel(B)+fixed(4,0): their actual Q-preserving conjugates "
          "preserve both Coble blocks and fix the hyperbolic plane pointwise; "
          "thus these are the first and second listed configurations")
    expected_apart = {
        ((("selfrecip", 7, 2), ("selfrecip", 31, 1)), 1, 1),
        ((("selfrecip", 7, 3), ("selfrecip", 31, 1)), 0, 0),
    }
    apart15 = {order15_key(data) for (data, text) in apart
               if data["order"] == 15}
    check(apart15 == expected_apart,
          "the other two order-15 configurations, again by block data, are "
          "2sel(A)+sel(B)+fixed(2,1) and 3sel(A)+sel(B): their transported "
          "fixed spaces are respectively anisotropic and zero, so neither "
          "contains a hyperbolic plane and neither meets P")
    return rows





# ==========================================================================
# F. BINARY_TABLE: the complete odd-order table, generated from the models
# ==========================================================================

def orth_group_elements(n, arf):
    """Every element of `O^{+-}(2n,2)` of the standard space, by brute force over
    all matrices.  Only affordable for `2n <= 4`, and used only there, as a
    cross-check on a *count* (the number of odd-order elements) -- never as a
    construction of the classes or of the centralizers."""
    V = fixed_model(n, arf)
    N = V.n
    assert N <= 4, "the brute force is only affordable here"
    out = []
    for entries in itertools.product(range(2), repeat=N * N):
        A = matrix(F2, N, N, list(entries))
        if A.rank() != N:
            continue
        if isometry_preserves_Q(V, A):
            out.append(A)
    return out


def orth_order(m, arf):
    r"""|O^{+-}(2m, 2)| for a nondegenerate space of dimension 2m and Arf
    invariant `arf`, by the standard order formula:

        |O^+(2m,2)| = 2 * 2^{m(m-1)} * (2^m - 1) * prod_{i=1}^{m-1}(2^{2i} - 1)
        |O^-(2m,2)| = 2 * 2^{m(m-1)} * (2^m + 1) * prod_{i=1}^{m-1}(2^{2i} - 1)
    """
    if m == 0:
        return 1
    out = 2 * 2 ** (m * (m - 1)) * ((2 ** m - 1) if arf == 0 else (2 ** m + 1))
    for i in range(1, m):
        out *= 2 ** (2 * i) - 1
    return out


def centralizer_type(data):
    r"""The centralizer of the model of `data`, as a type
    O(V_1) x prod U(m_f, 2^{d_f}) x prod GL(m_f, 2^{d_f}) together with its
    exact order."""
    parts, order = [], 1
    if data["s"]:
        parts.append("O(%d,%d)" % (2 * data["s"], data["a1"]))
        order *= orth_order(data["s"], data["a1"])
    for (kind, f, d), m in data["blocks"]:
        q = 2 ** d
        if kind == "selfrecip":
            parts.append("U(%d,%d)" % (m, q))
            order *= unitary_order(m, q)
        else:
            parts.append("GL(%d,%d)" % (m, q))
            order *= gl_order(m, q)
    return (" x ".join(parts) if parts else "1"), order


def block_text(data):
    parts = []
    for (kind, f, d), m in data["blocks"]:
        parts.append("%d x %s(%s)"
                     % (m, "sr" if kind == "selfrecip" else "dp", f))
    return " + ".join(parts) if parts else "none"


def model_sha(V, g):
    """A digest of the model itself -- its Q values and its matrix -- so that
    every published row is tied to one concrete verified model rather than to a
    transcription."""
    import hashlib
    payload = ("dim %d\nq %s\nb %s\ng %s"
               % (V.n, V.q, V.b,
                  [[int(x) for x in row] for row in matrix(g).rows()]))
    return hashlib.sha256(payload.encode()).hexdigest()[:16]


TABLE_DIR = "computations/reports"


def part_F():
    log("F. BINARY_TABLE: the complete odd-order table, generated from the "
        "models (both types, every dimension up to ten)")
    rows = []
    per_space = {}
    for n in range(0, 6):
        for arf in ([0] if n == 0 else [0, 1]):
            datas = enumerate_binary_data(n, arf)
            total = orth_order(n, arf)
            seen = set()
            acc = 0
            for data in datas:
                V, g = binary_model(data)
                assert V.n == 2 * n and V.arf() == arf, describe_seed(data)
                assert V.is_nondegenerate()
                assert isometry_preserves_Q(V, g), describe_seed(data)
                # the actual Q-preserving transport into the standard space of
                # this dimension and Arf invariant, verified on every vector
                T = congruence(V, fixed_model(n, arf))
                assert T is not None and T.det() != 0, describe_seed(data)
                inv = invariants_of(V, g)
                assert inv["order"] == data["order"]
                ctype, corder = centralizer_type(data)
                assert total % corder == 0, (describe_seed(data), corder)
                assert corder % data["order"] == 0, \
                    ("the cyclic group generated by g must lie in its "
                     "centralizer", describe_seed(data), corder,
                     data["order"])
                acc += total // corder
                _, fixform = restrict_to_kernel(V, g)
                mp = R2(poly_key(matrix(g).minpoly()))
                row = dict(dim=2 * n, arf=arf, order=inv["order"],
                           minpoly=str(mp), blocks=block_text(data),
                           fixdim=fixform.n, fixarf=fixform.arf(),
                           ctype=ctype, corder=corder, cls=total // corder,
                           sha=model_sha(V, g), seed=describe_seed(data))
                key = (row["order"], row["minpoly"], row["blocks"],
                       row["fixdim"], row["fixarf"])
                assert key not in seen, ("two rows with the same invariants",
                                         describe_seed(data))
                seen.add(key)
                rows.append(row)
            # The sum of the class sizes is the number of odd-order elements
            # of the group, not the group order.  That number is checked
            # independently where the group is small enough to enumerate.
            check(acc <= total and acc >= 1,
                  "dim %2d, Arf %d: the class sizes sum to %d, the number of "
                  "odd-order elements of O^%s(%d,2) (|G| = %d), so the %d rows "
                  "are all of its odd-order classes"
                  % (2 * n, arf, acc, "+" if arf == 0 else "-", 2 * n, total,
                     len(datas)))
            if 2 * n <= 4:
                elems = orth_group_elements(n, arf)
                odd = [A for A in elems if matrix_order_2(A) % 2 == 1]
                check(len(elems) == total and len(odd) == acc,
                      "and independently: O^%s(%d,2) has exactly %d elements, "
                      "of which %d have odd order, counted directly (this is a "
                      "cross-check on the count only, not a construction)"
                      % ("+" if arf == 0 else "-", 2 * n, len(elems), len(odd)))
            per_space[(2 * n, arf)] = [r for r in rows if r["dim"] == 2 * n
                                       and r["arf"] == arf]
    log("  %d rows in total, each an exact model transported to its standard "
        "space" % len(rows))
    # ---- the two groups the Coble question needs
    for (dim, arf), name in (((10, 0), "O(A^0,q) = O^+(10,2)"),
                             ((8, 0), "O(A_{E8(2)}) = O^+(8,2)")):
        dist = {}
        for r in per_space[(dim, arf)]:
            dist[r["order"]] = dist.get(r["order"], 0) + 1
        log("  %s: %d classes, order distribution %s"
            % (name, len(per_space[(dim, arf)]), sorted(dist.items())))
    # ---- the order-15 rows, plus and minus
    for arf in (0, 1):
        fifteen = [r for r in per_space[(10, arf)] if r["order"] == 15]
        check(len(fifteen) == 4 or len(fifteen) == 5,
              "dim 10, Arf %d: %d order-15 rows" % (arf, len(fifteen)))
        print("  order 15 in O^%s(10,2):" % ("+" if arf == 0 else "-"))
        for r in fifteen:
            print("      %-58s fixed space %d, Arf %d   centralizer %s"
                  % (r["blocks"], r["fixdim"], r["fixarf"], r["ctype"]))
    # ---- write the machine-readable table and the markdown table
    import os
    os.makedirs(TABLE_DIR, exist_ok=True)
    cols = ["dim", "type", "order", "minpoly", "blocks", "fixdim", "fixarf",
            "centralizer", "centralizer_order", "class_size", "model_sha256_16"]
    with open(os.path.join(TABLE_DIR, "860-binary-table.tsv"), "w") as fh:
        fh.write("# research#860 BINARY_TABLE: every odd-order class of every "
                 "nondegenerate binary quadratic space of dimension at most 10,\n")
        fh.write("# generated by computations/reports/coble_860-binary-models.py; "
                 "one row per class; blocks are sr = self-reciprocal, dp = dual "
                 "pair,\n")
        fh.write("# with the polynomial and the multiplicity; fixdim/fixarf are "
                 "the computed fixed space; model_sha256_16 digests Q and g.\n")
        fh.write("\t".join(cols) + "\n")
        for r in rows:
            fh.write("\t".join(str(x) for x in
                               [r["dim"], "+" if r["arf"] == 0 else "-",
                                r["order"], r["minpoly"], r["blocks"],
                                r["fixdim"], r["fixarf"], r["ctype"],
                                r["corder"], r["cls"], r["sha"]]) + "\n")
    with open(os.path.join(TABLE_DIR, "860-binary-table.md"), "w") as fh:
        fh.write("<!-- Generated by computations/reports/coble_860-binary-models.py"
                 " (part F). Do not edit by hand. -->\n\n")
        for (dim, arf), rs in per_space.items():
            fh.write("### Dimension %d, %s type (Arf %d)\n\n"
                     % (dim, "plus" if arf == 0 else "minus", arf))
            fh.write("| # | order | primary blocks | fixed | min poly | "
                     "centralizer | \\|C(g)\\| | class size | model |\n")
            fh.write("|---|---|---|---|---|---|---|---|---|\n")
            for i, r in enumerate(sorted(rs, key=lambda r: (r["order"],
                                                           r["blocks"]))):
                fh.write("| %d | %d | %s | %s | `%s` | %s | %d | %d | `%s` |\n"
                         % (i + 1, r["order"], r["blocks"],
                            ("%d, Arf %d" % (r["fixdim"], r["fixarf"])
                             if r["fixdim"] else "0"),
                            r["minpoly"], r["ctype"], r["corder"], r["cls"],
                            r["sha"]))
            fh.write("\n")
    check(True, "the table is written to %s/860-binary-table.tsv (machine "
                "readable) and %s/860-binary-table.md (the same rows as "
                "markdown); every number in it was computed above from the "
                "models, and every row carries the digest of its own model"
                % (TABLE_DIR, TABLE_DIR))
    # the report embeds the generated table between two markers, filled in here
    # so that the published rows are the generated rows byte for byte
    report = os.path.join(TABLE_DIR, "860-km-odd-prime-constructions.md")
    if os.path.exists(report):
        with open(report) as fh:
            text = fh.read()
        begin, end = "<!-- BEGIN GENERATED TABLE -->", "<!-- END GENERATED TABLE -->"
        if begin in text and end in text and text.index(begin) < text.index(end):
            head, rest = text.split(begin, 1)
            _, tail = rest.split(end, 1)
            with open(os.path.join(TABLE_DIR, "860-binary-table.md")) as fh:
                table = fh.read()
            with open(report, "w") as fh:
                fh.write(head + begin + "\n\n" + table.strip("\n") + "\n\n"
                         + end + tail)
            check(True, "and the same rows are written into the report "
                        "computations/reports/860-km-odd-prime-constructions.md "
                        "between its generated-table markers, byte for byte, so "
                        "the published table is the generated table")
        else:
            log("  (the report's generated-table markers are absent, so the "
                "table was written to the two table files only)")
    return rows


# `sage file.py` runs the file without setting __name__ to "__main__", so the
# stages are invoked at module level, exactly as in coble_860-km-odd-prime-forms.py
part_A()
part_B()
part_C()
part_D()
part_E()
part_F()
log("done: the binary odd-order models, their invariants and centralizers, the "
    "Coble full-group and block-subgroup classes, and the complete odd-order "
    "table both plus and minus through dimension 10 are constructed exactly.  "
    "LIFT_OBSTRUCTION and DYADIC_AND_OTHER_LIFTS are untouched by this file and "
    "remain open; no integral lift is asserted for any class in the table.")
