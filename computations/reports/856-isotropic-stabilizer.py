"""research#856: exact verification of the isotropic stabilizer theorems.

The page ``writing/lattice-theory/arithmetic/primitive-vector-stabilizer-generators.md``
proves, for a primitive isotropic vector v of an even integral lattice L:

* ``thm:isotropic-stabilizer-kernel``: the unipotent kernel is U_v = {t(v,a)} for the
  embedded lattice P_v = (1/d) P~_v / QQ v, which contains K_v = v^perp/ZZ v with
  index [P_v:K_v] = [P~_v : d M_v + ZZ v] dividing d^(n-2);
* ``lem:isotropic-image-well-defined`` and ``prop:isotropic-stabilizer-image``: the
  image in O(K_v) is decided by the finite set Sigma_psi in K_v/dK_v together with
  Phi_s = kappa_s + p^2/2 modulo d, and the explicit lift has matrix
  [[h_lambda, p + mu e_1],[0,1]].

This script checks exactly those statements, in integer arithmetic, on

1. every example of the page (Gram matrix, d, M_v, K_v, P~_v, [P_v:K_v], the
   transvection matrices, the displayed pairings, and the image on all of O(K_v));
2. a deterministic sweep over small even lattices of rank 3 and 4 with a primitive
   isotropic vector of divisibility d >= 2: the inclusion K_v <= P_v, the index
   bound, the transvection basis, the congruence level Gamma_v(d) <= image, the
   split case, and constructive lifts for every psi that the criterion admits.

Run: python3 computations/reports/856-isotropic-stabilizer.py
No third-party dependency; no Sage.
"""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt

FAILURES = []


def check(name, ok, detail=""):
    if not ok:
        FAILURES.append(f"{name}: {detail}")
    return ok


# ---------------------------------------------------------------- linear algebra


def det(A):
    A = [[Fraction(x) for x in row] for row in A]
    n = len(A)
    d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        inv = A[c][c]
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] / inv
                for k in range(c, n):
                    A[r][k] -= f * A[c][k]
    return d


def solve(A, b):
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])] for i in range(n)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            raise ValueError("singular")
        M[c], M[p] = M[p], M[c]
        piv = M[c][c]
        M[c] = [x / piv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


def inverse(A):
    n = len(A)
    aug = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(1 if i == j else 0) for j in range(n)]
           for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if aug[r][c] != 0)
        aug[c], aug[p] = aug[p], aug[c]
        piv = aug[c][c]
        aug[c] = [x / piv for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] != 0:
                f = aug[r][c]
                aug[r] = [a - f * bb for a, bb in zip(aug[r], aug[c])]
    return [row[n:] for row in aug]


def ext_gcd(a, b):
    old_r, r, old_s, s = a, b, 1, 0
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
    return (old_s, 0) if b == 0 else (old_s, (old_r - old_s * a) // b)


def row_kernel(l):
    """ZZ-basis of {x : l.x = 0}, from a unimodular matrix and the gcd."""
    n = len(l)
    l = list(l)
    V = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for j in range(1, n):
        if l[j] == 0:
            continue
        s, t = ext_gcd(l[0], l[j])
        g = s * l[0] + t * l[j]
        if g < 0:
            s, t, g = -s, -t, -g
        a, b = l[0], l[j]
        c0 = [V[i][0] for i in range(n)]
        cj = [V[i][j] for i in range(n)]
        for i in range(n):
            V[i][0] = s * c0[i] + t * cj[i]
            V[i][j] = (-b // g) * c0[i] + (a // g) * cj[i]
        l[0], l[j] = g, 0
    return [[V[i][j] for i in range(n)] for j in range(1, n)]


def basis_with_vector(rows, v):
    """A basis of the lattice spanned by rows whose first element is the primitive v."""
    k, n = len(rows), len(rows[0])
    A = [[Fraction(rows[i][j]) for j in range(n)] for i in range(k)]
    for comb in __import__("itertools").combinations(range(n), k):
        Msys = [[A[i][comb[t]] for i in range(k)] for t in range(k)]
        if det(Msys) != 0:
            break
    x = solve(Msys, [v[c] for c in comb])
    y = [int(Fraction(xi)) for xi in x]
    assert all(Fraction(xi).denominator == 1 for xi in x)
    g = 0
    for a in y:
        g = gcd(g, abs(a))
    assert g == 1
    U = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
    for i in range(1, k):
        if y[i] == 0:
            continue
        gm = gcd(y[0], y[i])
        s, t = ext_gcd(y[0], y[i])
        r0, ri = list(U[0]), list(U[i])
        U[0] = [s * p + t * q for p, q in zip(r0, ri)]
        U[i] = [(-y[i] // gm) * p + (y[0] // gm) * q for p, q in zip(r0, ri)]
        y[0], y[i] = gm, 0
    if y[0] < 0:
        U[0] = [-p for p in U[0]]
        y[0] = -y[0]
    assert y[0] == 1 and all(z == 0 for z in y[1:])
    new = [[sum(U[i][j] * rows[j][c] for j in range(k)) for c in range(n)] for i in range(k)]
    assert new[0] == list(v)
    return new


def coords(basis_rows, x):
    """Coordinates of x in the Q-span of the independent rows."""
    k, n = len(basis_rows), len(basis_rows[0])
    A = [[Fraction(basis_rows[i][j]) for j in range(n)] for i in range(k)]
    for comb in __import__("itertools").combinations(range(n), k):
        Msys = [[A[i][comb[t]] for i in range(k)] for t in range(k)]
        if det(Msys) != 0:
            break
    return solve(Msys, [x[c] for c in comb])


def hnf(vectors):
    """A basis of the lattice spanned by integer vectors."""
    rows = [[int(x) for x in r] for r in vectors if any(r)]
    if not rows:
        return []
    n = len(rows[0])
    out, c = [], 0
    while rows and c < n:
        while True:
            nz = [r for r in rows if r[c] != 0]
            if len(nz) <= 1:
                break
            nz.sort(key=lambda r: abs(r[c]))
            base = nz[0]
            for r in rows:
                if r is not base and r[c] != 0:
                    q = r[c] // base[c]
                    for k in range(n):
                        r[k] -= q * base[k]
            rows = [r for r in rows if any(r)]
        nz = [r for r in rows if r[c] != 0]
        if nz:
            piv = nz[0]
            if piv[c] < 0:
                piv = [-x for x in piv]
            rows.remove(nz[0])
            out.append(piv)
            for r in out[:-1]:
                q = r[c] // piv[c]
                if q:
                    for k in range(n):
                        r[k] -= q * piv[k]
        c += 1
    return out


def dot(B, x, y):
    return sum(x[i] * B[i][j] * y[j] for i in range(len(x)) for j in range(len(y)))


def signature(B):
    """(positive, negative, zero) index of inertia, by exact congruence elimination."""
    A = [[Fraction(x) for x in row] for row in B]
    n = len(A)
    live = list(range(n))
    pos = neg = zer = 0
    while live:
        i = live[0]
        if A[i][i] != 0:
            if A[i][i] > 0:
                pos += 1
            else:
                neg += 1
            piv = A[i][i]
            for p in live[1:]:
                for q in live[1:]:
                    A[p][q] -= A[p][i] * A[i][q] / piv
            live = live[1:]
            continue
        j = next((t for t in live[1:] if A[t][i] != 0), None)
        if j is None:
            zer += 1
            live = live[1:]
            continue
        pos += 1
        neg += 1
        S = [[A[i][i], A[i][j]], [A[j][i], A[j][j]]]
        Si = inverse(S)
        rest = [t for t in live if t not in (i, j)]
        for p in rest:
            for q in rest:
                vp = [A[p][i], A[p][j]]
                vq = [A[i][q], A[j][q]]
                A[p][q] -= sum(vp[a] * Si[a][b] * vq[b] for a in range(2) for b in range(2))
        live = rest
    return pos, neg, zer


# ------------------------------------------------------- the isotropic data of v


class Isotropic:
    """M_v, K_v, P~_v, P_v and the transvection formula for a primitive isotropic v."""

    def __init__(self, B, v, f=None):
        self.B, self.v, self.n = B, list(v), len(B)
        assert dot(B, v, v) == 0
        Bv = [sum(B[i][j] * v[j] for j in range(self.n)) for i in range(self.n)]
        self.d = 0
        for x in Bv:
            self.d = gcd(self.d, abs(x))
        assert self.d > 0
        self.M = basis_with_vector(row_kernel(Bv), v)
        self.r, self.k = self.n - 1, self.n - 2
        self.K = self.M[1:]
        if f is None:
            f = [0] * self.n
            cur, w = 0, [0] * self.n
            for i in range(self.n):
                if Bv[i] == 0:
                    continue
                s, t = ext_gcd(cur, Bv[i])
                ng = s * cur + t * Bv[i]
                if ng < 0:
                    s, t, ng = -s, -t, -ng
                w = [s * wi for wi in w]
                w[i] += t
                cur = ng
            assert cur == self.d
            f = w
        self.f = f
        assert dot(B, v, self.f) == self.d
        self.GM = [[dot(B, x, y) for y in self.M] for x in self.M]
        self.GK = [[dot(B, x, y) for y in self.K] for x in self.K]

    def ambient(self, c):
        return [sum(c[i] * self.M[i][t] for i in range(self.r)) for t in range(self.n)]

    def Ptilde(self):
        """ZZ-basis of P~_v, in M_v coordinates, with v first."""
        d, GM, r = self.d, self.GM, self.r
        reps = []
        for c in product(range(d), repeat=r):
            if all(sum(GM[i][j] * c[j] for j in range(r)) % d == 0 for i in range(r)):
                reps.append(list(c))
        gens = [[d if i == j else 0 for j in range(r)] for i in range(r)] + reps
        keep = []
        for g in gens:
            m = self.ambient(g)
            q = dot(self.B, m, m)
            if q % 2:
                continue
            if (dot(self.B, m, self.f) + q // 2) % d == 0:
                keep.append(g)
        return basis_with_vector(hnf(keep), [1] + [0] * (r - 1))

    def index_PV_KV(self, P):
        """[P_v:K_v] = [P~_v : d M_v + ZZ v]."""
        big = hnf(P)
        small = hnf([[self.d if i == j else 0 for j in range(self.r)] for i in range(self.r)]
                    + [[1] + [0] * (self.r - 1)])
        return Fraction(abs(det(small)), abs(det(big)))

    def transvection(self, a):
        """Matrix of t(v,a) in the coordinate basis of L, from the GHS formula."""
        B, v, n = self.B, self.v, self.n
        q = dot(B, a, a)
        Ba = [sum(B[i][j] * a[j] for j in range(n)) for i in range(n)]
        Bv = [sum(B[i][j] * v[j] for j in range(n)) for i in range(n)]
        T = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                T[i][j] += (-Fraction(v[i]) * Ba[j]
                            + (Fraction(a[i]) - Fraction(q, 2) * v[i]) * Bv[j])
        return T

    def integral(self, T):
        return all(x.denominator == 1 for row in T for x in row)

    def isometry(self, T):
        n = self.n
        BT = [[sum(self.B[i][k] * T[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        X = [[sum(T[k][i] * BT[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        return all(X[i][j] == self.B[i][j] for i in range(n) for j in range(n))

    def fixes_v(self, T):
        return [T[i][0] * 0 + sum(T[i][j] * self.v[j] for j in range(self.n))
                for i in range(self.n)] == self.v

    def acts_trivially_on_K(self, T):
        for y in self.K:
            ty = [sum(T[i][j] * y[j] for j in range(self.n)) for i in range(self.n)]
            diff = [ty[i] - y[i] for i in range(self.n)]
            if any(diff[i] * self.v[k] != diff[k] * self.v[i]
                   for i in range(self.n) for k in range(self.n)):
                return False
        return True


# ------------------------------------------------------------- isometries of K_v


def orthogonal_group(G):
    """All X with X^T G X = G, for definite G (G or -G positive definite)."""
    k = len(G)
    Gi = inverse(G)
    cols = []
    for i in range(k):
        bnd = [isqrt(int(abs(Fraction(G[i][i]) * Gi[j][j]))) + 1 for j in range(k)]
        col = []
        for c in product(*[range(-b, b + 1) for b in bnd]):
            q = sum(c[a] * G[a][b] * c[b] for a in range(k) for b in range(k))
            if q == G[i][i]:
                col.append(list(c))
        cols.append(col)
    out = []
    for combo in product(*cols):
        X = [[combo[j][i] for j in range(k)] for i in range(k)]
        if all(sum(X[a][i] * G[a][b] * X[b][j] for a in range(k) for b in range(k)) == G[i][j]
               for i in range(k) for j in range(k)):
            out.append(X)
    return out


def section(I, p):
    """s(p) = sum p_i m_{i+1}: the section of @eq-isotropic-complement-basis."""
    out = [0] * I.n
    for i, pi in enumerate(p):
        for t in range(I.n):
            out[t] += pi * I.K[i][t]
    return out


def criterion(I, psi):
    """(passes, hits) as in lem:isotropic-image-well-defined and prop:isotropic-stabilizer-image.

    p0 = eta-hat (the dual of gamma(z) = (f, z - h0 z)); the classes of K_v/dK_v in
    Sigma_psi satisfy p - psi p0 in d K_v^#; Phi(p) = (f,s(p)) + p^2/2 decides
    integrality of mu, and lambda-hat = (p0 - psi^{-1}p)/d names the lift.
    """
    G, d, k = I.GK, I.d, I.k
    h0 = [[0] * I.r for _ in range(I.r)]
    h0[0][0] = 1
    for i in range(k):
        for j in range(k):
            h0[1 + i][1 + j] = psi[i][j]
    psi_inv = inverse(psi)
    gamma = []
    for j in range(k):
        z = I.K[j]
        zc = [int(c) for c in coords(I.M, z)]
        hz = [sum(h0[a][b] * zc[b] for b in range(I.r)) for a in range(I.r)]
        y = [sum(hz[a] * I.M[a][t] for a in range(I.r)) for t in range(I.n)]
        gamma.append(Fraction(dot(I.B, I.f, z) - dot(I.B, I.f, y)))
    p0 = solve(G, gamma)
    hits = []
    for p in product(range(d), repeat=k):
        pinv = [sum(psi_inv[i][j] * p[j] for j in range(k)) for i in range(k)]
        diff = [pinv[i] - p0[i] for i in range(k)]
        pairs = [dot(G, diff, [1 if t == j else 0 for t in range(k)]) for j in range(k)]
        if any(x.denominator != 1 or x % d != 0 for x in pairs):
            continue
        sp = section(I, p)
        Phi = Fraction(dot(I.B, I.f, sp)) + Fraction(dot(G, list(p), list(p)), 2)
        mu = -Phi / d
        lamhat = [-x / d for x in diff]
        g = None
        if mu.denominator == 1:
            h = [row[:] for row in h0]
            for i in range(k):
                li = sum(G[i][j] * lamhat[j] for j in range(k))
                assert li.denominator == 1
                h[0][1 + i] = int(li)
            g = extension(I, h, sp, int(mu))
        hits.append((list(p), Phi, mu, g, lamhat))
    return any(Phi % d == 0 for _, Phi, _, _, _ in hits), hits


def extension(I, h, pvec, mu):
    """Matrix of g in the basis (m_1,...,m_{n-1}, f): h on M_v, f |-> f + pvec + mu v."""
    n, r = I.n, I.r
    cols = [[h[a][b] for a in range(r)] + [0] for b in range(r)]
    cp = [int(c) for c in coords(I.M, pvec)]
    cp[0] += mu
    cols.append(cp + [1])
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def check_extension(I, g, psi):
    basis = I.M + [I.f]
    G = [[dot(I.B, x, y) for y in basis] for x in basis]
    n, k = I.n, I.k
    ok = all(sum(g[a][i] * G[a][b] * g[b][j] for a in range(n) for b in range(n)) == G[i][j]
             for i in range(n) for j in range(n))
    ok = ok and [g[i][0] for i in range(n)] == [1] + [0] * (n - 1)
    ok = ok and all(g[1 + i][1 + j] == psi[i][j] for i in range(k) for j in range(k))
    ok = ok and abs(det(g)) == 1
    return ok


def single_lift(I, psi, lam):
    """The fixed-lift test for lambda(k_i) = lam[i]: the resulting class and Phi."""
    G, d, k = I.GK, I.d, I.k
    h0 = [[0] * I.r for _ in range(I.r)]
    h0[0][0] = 1
    for i in range(k):
        for j in range(k):
            h0[1 + i][1 + j] = psi[i][j]
    eta = []
    for j in range(k):
        z = I.K[j]
        zc = [int(c) for c in coords(I.M, z)]
        hz = [sum(h0[a][b] * zc[b] for b in range(I.r)) for a in range(I.r)]
        y = [sum(hz[a] * I.M[a][t] for a in range(I.r)) for t in range(I.n)]
        eta.append(Fraction(dot(I.B, I.f, z) - dot(I.B, I.f, y)))
    et = solve(G, eta)
    lamhat = solve(G, [Fraction(x) for x in lam])
    p = [sum(psi[i][j] * (et[j] - d * lamhat[j]) for j in range(k)) for i in range(k)]
    if any(x.denominator != 1 for x in p):
        return None, p
    p = [int(x) for x in p]
    sp = section(I, p)
    return (p, Fraction(dot(I.B, I.f, sp)) + Fraction(dot(G, p, p), 2)), p


# ------------------------------------------------------------------- the examples

EXAMPLES = {
    # label: (Gram matrix, v, claimed determinant, claimed signature, claimed d)
    "ex:isotropic-kernel-grows": (
        [[2, 0, 0, 0], [0, 2, 0, 0], [0, 0, -2, 0], [0, 0, 0, -2]], [1, 0, 1, 0], 16, (2, 2), 2),
    "ex:isotropic-integrality-pairing": (
        [[0, 2, 0], [2, 0, 1], [0, 1, 2]], [1, 0, 0], -8, (2, 1), 2),
    "ex:isotropic-naive-conditions-not-sufficient": (
        [[0, 2, 0, 0], [2, 0, 1, 0], [0, 1, 2, 0], [0, 0, 0, 2]], [1, 0, 0, 0], -16, (3, 1), 2),
    "ex:isotropic-kernel-does-not-grow": (
        [[0, 2, 0], [2, 0, 0], [0, 0, 2]], [1, 0, 0], -8, (2, 1), 2),
    "ex:isotropic-image-trivial": (
        [[0, 3, 0], [3, 2, 1], [0, 1, 6]], [1, 0, 0], -54, (2, 1), 3),
    "ex:isotropic-image-proper": (
        [[0, 2, 0, 0], [2, 0, 1, 0], [0, 1, 2, 0], [0, 0, 0, 2]], [1, 0, 0, 0], -16, (3, 1), 2),
    "ex:isotropic-image-weyl": (
        [[2, 1, 1, 0], [1, 2, 0, 0], [1, 0, 0, 3], [0, 0, 3, 0]], [0, 0, 0, 1], -27, (3, 1), 3),
    "ex:isotropic-image-all": (
        [[0, 1, 0], [1, 0, 1], [0, 1, 2]], [1, 0, 0], -2, (2, 1), 1),
}

# the image claimed on the page, as the number of elements of O(K_v) that lift
CLAIMED_IMAGE = {
    "ex:isotropic-kernel-grows": 4,
    "ex:isotropic-integrality-pairing": 2,
    "ex:isotropic-naive-conditions-not-sufficient": 4,
    "ex:isotropic-kernel-does-not-grow": 2,
    "ex:isotropic-image-trivial": 1,
    "ex:isotropic-image-proper": 4,
    "ex:isotropic-image-weyl": 6,
    "ex:isotropic-image-all": 2,
}

CLAIMED_KERNEL_INDEX = {
    "ex:isotropic-kernel-grows": 2,
    "ex:isotropic-integrality-pairing": 2,
    "ex:isotropic-naive-conditions-not-sufficient": 2,
    "ex:isotropic-kernel-does-not-grow": 1,
    "ex:isotropic-image-trivial": 1,
    "ex:isotropic-image-proper": 2,
    "ex:isotropic-image-weyl": 1,
    "ex:isotropic-image-all": 1,
}


def verify_examples():
    out = {}
    for name, (B, v, det_claim, sig_claim, d_claim) in EXAMPLES.items():
        I = Isotropic(B, v)
        check(f"{name}: even", all(B[i][i] % 2 == 0 for i in range(len(B))))
        check(f"{name}: determinant {det_claim}", det(B) == det_claim, str(det(B)))
        check(f"{name}: signature {sig_claim}", signature(B)[:2] == sig_claim, str(signature(B)))
        check(f"{name}: divisibility {d_claim}", I.d == d_claim, str(I.d))
        check(f"{name}: K_v nondegenerate", det(I.GK) != 0, str(I.GK))
        P = I.Ptilde()
        idx = I.index_PV_KV(P)
        check(f"{name}: [P_v:K_v] = {CLAIMED_KERNEL_INDEX[name]}",
              idx == CLAIMED_KERNEL_INDEX[name], str(idx))
        check(f"{name}: index divides d^(n-2)", idx.denominator == 1 and (I.d ** I.k) % int(idx) == 0,
              f"{idx} vs {I.d ** I.k}")
        # transvection basis: m_2,...,m_{n-1} of P~_v, each m_i/d integral, an isometry, trivial on K_v
        for mc in P[1:]:
            m = I.ambient(mc)
            T = I.transvection([Fraction(x, I.d) for x in m])
            check(f"{name}: t(v,m/d) integral", I.integral(T))
            check(f"{name}: t(v,m/d) isometry", I.isometry(T))
            check(f"{name}: t(v,m/d) fixes v", I.fixes_v(T))
            check(f"{name}: t(v,m/d) trivial on K_v", I.acts_trivially_on_K(T))
        # image: every psi of O(K_v) decided by the criterion, every positive decided by a verified lift
        orth = orthogonal_group(I.GK)
        good = 0
        for psi in orth:
            ok, hits = criterion(I, psi)
            if ok:
                good += 1
                verified = any(Phi % I.d == 0 and check_extension(I, g, psi)
                               for _, Phi, _, g, _ in hits if g is not None)
                check(f"{name}: lift of {psi}", verified)
        check(f"{name}: image has {CLAIMED_IMAGE[name]} elements", good == CLAIMED_IMAGE[name], str(good))
        # the congruence level of thm:isotropic-stabilizer-image-level
        for psi in orth:
            if all((psi[i][j] - (1 if i == j else 0)) % I.d == 0
                   for i in range(I.k) for j in range(I.k)):
                check(f"{name}: Gamma_v(d) element {psi} lifts", criterion(I, psi)[0])
        out[name] = dict(d=I.d, index=idx, image=good, orthogonal=len(orth), P=P, I=I)
    return out


def verify_displayed_claims():
    """The specific numbers and matrices printed in the examples."""
    # ex:isotropic-kernel-grows: the displayed matrix of t(v,(g2+h2)/2)
    I = Isotropic(*EXAMPLES["ex:isotropic-kernel-grows"][:2])
    a = [Fraction(0), Fraction(1, 2), Fraction(0), Fraction(1, 2)]
    T = I.transvection(a)
    shown = [[1, -1, 0, 1], [1, 1, -1, 0], [0, -1, 1, 1], [1, 0, -1, 1]]
    check("kernel-grows: displayed matrix of t(v,(g2+h2)/2)",
          [[int(x) for x in row] for row in T] == shown, str(T))
    check("kernel-grows: T^T G T = G and det 1", I.isometry(T) and det(T) == 1)
    check("kernel-grows: fixes v", I.fixes_v(T))
    half_g2 = [Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0)]
    check("kernel-grows: t(v,g2/2) not integral", not I.integral(I.transvection(half_g2)))
    check("kernel-grows: t(v,g2/2) sends h1 to h1-g2+v/2",
          I.transvection(half_g2)[0][2] == Fraction(1, 2)
          and I.transvection(half_g2)[1][2] == -1 and I.transvection(half_g2)[2][2] == Fraction(3, 2),
          str([row[2] for row in I.transvection(half_g2)]))

    # the note in lem:isotropic-image-well-defined: dK_v^# contains K_v here, so the
    # literal intersection (nu + dK_v^#) cap K_v is all of K_v, not a finite set
    dKsharp_contains_K = all(I.GK[i][j] % I.d == 0
                              for i in range(I.k) for j in range(I.k))
    check("kernel-grows: d K_v^# contains K_v, so the untranslated intersection is infinite",
          dKsharp_contains_K)

    # ex:isotropic-integrality-pairing: the displayed matrix of t(v,e3/2)
    I = Isotropic(*EXAMPLES["ex:isotropic-integrality-pairing"][:2])
    T = I.transvection([Fraction(0), Fraction(0), Fraction(1, 2)])
    shown = [[1, -1, -1], [0, 1, 0], [0, 1, 1]]
    check("integrality-pairing: displayed matrix of t(v,e3/2)",
          [[int(x) for x in row] for row in T] == shown, str(T))
    check("integrality-pairing: T^T G T = G and det 1", I.isometry(T) and det(T) == 1)

    # ex:isotropic-naive: the separate conditions hold and t(v,a) is not integral
    B, v = EXAMPLES["ex:isotropic-naive-conditions-not-sufficient"][:2]
    I = Isotropic(B, v)
    a = [Fraction(1, 4), Fraction(0), Fraction(1, 2), Fraction(1, 2)]
    basis = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    check("naive: (a,L) is integral", all(dot(B, a, x).denominator == 1 for x in basis))
    check("naive: 2a in L + QQ v", all((2 * a[i] - Fraction(1, 2) * v[i]).denominator == 1
                                       for i in range(4)), str([2 * a[i] for i in range(4)]))
    check("naive: d(a,a)/2 is integral", (dot(B, a, a)).denominator == 1)
    T = I.transvection(a)
    check("naive: t(v,a) is not integral", not I.integral(T))
    check("naive: t(v,a)(e2) = -3/2 e1 + e2 + e3 + e4",
          [T[i][1] for i in range(4)] == [-Fraction(3, 2), 1, 1, 1], str([T[i][1] for i in range(4)]))

    # ex:isotropic-kernel-does-not-grow: P~_v = d M_v + ZZ v, so the kernel does not grow
    I = Isotropic(*EXAMPLES["ex:isotropic-kernel-does-not-grow"][:2])
    P = I.Ptilde()
    small = hnf([[I.d if i == j else 0 for j in range(I.r)] for i in range(I.r)]
                + [[1] + [0] * (I.r - 1)])
    check("kernel-does-not-grow: P~_v = d M_v + ZZ v", hnf(P) == hnf(small), f"{P} vs {small}")
    check("kernel-does-not-grow: [M_v : d M_v + ZZ v] = d = 2",
          Fraction(abs(det(hnf(small))),
                   abs(det([[1 if i == j else 0 for j in range(I.r)] for i in range(I.r)]))) == I.d)
    check("kernel-does-not-grow: [P_v : K_v] = 1", I.index_PV_KV(P) == 1)

    # rem:isotropic-image-lift-dependence: Phi = c^2 for the lifts h_c
    I = Isotropic(*EXAMPLES["ex:isotropic-kernel-does-not-grow"][:2])
    for c in range(-3, 4):
        res, p = single_lift(I, [[-1]], [c])
        check(f"lift-dependence: c={c} gives Phi=c^2", res is not None and res[1] == c * c, str(res))
        check(f"lift-dependence: c={c} gives p=ck", p == [c], str(p))

    # ex:isotropic-image-trivial: Sigma_id has three classes with Phi = 0, 4, 14
    I = Isotropic(*EXAMPLES["ex:isotropic-image-trivial"][:2])
    ok, hits = criterion(I, [[1]])
    vals = sorted(int(Phi) for _, Phi, _, _, _ in hits)
    check("image-trivial: Phi on the three classes is 0,4,14", vals == [0, 4, 14], str(vals))
    check("image-trivial: exactly one class gives integral mu",
          sum(1 for _, Phi, mu, _, _ in hits if mu.denominator == 1) == 1)
    check("image-trivial: -id is excluded", not criterion(I, [[-1]])[0])

    # ex:isotropic-image-all: the lift of -id is w |-> -w+2v, and w |-> -w+v is not an isometry
    B, v = EXAMPLES["ex:isotropic-image-all"][:2]
    I = Isotropic(B, v)
    g = [[1, 0, 2], [0, 1, 0], [0, 0, -1]]          # basis (v,f,w)
    check("image-all: w |-> -w+2v is an isometry fixing v and f",
          all(sum(g[a][i] * B[a][b] * g[b][j] for a in range(3) for b in range(3)) == B[i][j]
              for i in range(3) for j in range(3)) and g[0][2] == 2)
    bad = [[1, 0, 1], [0, 1, 0], [0, 0, -1]]        # w |-> -w+v
    check("image-all: w |-> -w+v is not an isometry",
          any(sum(bad[a][i] * B[a][b] * bad[b][j] for a in range(3) for b in range(3)) != B[i][j]
              for i in range(3) for j in range(3)))
    check("image-all: (-w+v,f) = 0 != 1 = (w,f)",
          dot(B, [-1, 0, 1], [0, 1, 0]) == 0 and dot(B, [0, 0, 1], [0, 1, 0]) == 1)

    # ex:isotropic-image-weyl: the six displayed matrices are isometries fixing v
    B = EXAMPLES["ex:isotropic-image-weyl"][0]
    mats = [
        [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[-1, -1, -1, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[-1, -1, -1, 0], [1, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[0, 1, -1, 0], [-1, -1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[0, 1, -1, 0], [1, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[1, 0, 0, 0], [-1, -1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
    ]
    for g in mats:
        check("image-weyl: displayed matrix is an isometry fixing v",
              all(sum(g[a][i] * B[a][b] * g[b][j] for a in range(4) for b in range(4)) == B[i][j]
                  for i in range(4) for j in range(4)) and [g[i][3] for i in range(4)] == [0, 0, 0, 1])


# ---------------------------------------------------------------- the specimen sweep

def even_forms(n, bound):
    idx = [(i, j) for i in range(n) for j in range(i, n)]
    diags = [0, 2, -2, 4, -4]
    for vals in product(*[range(-bound, bound + 1) if i != j else diags for (i, j) in idx]):
        B = [[0] * n for _ in range(n)]
        for (i, j), x in zip(idx, vals):
            B[i][j] = x
            B[j][i] = x
        if det(B) == 0:
            continue
        yield B


def sweep(max_forms, n, bound, label):
    tested = 0
    stats = dict(specimens=0, index=0, transvections=0, criterion=0, level=0, split=0, psi=0)
    dist = {}
    for form_no, B in enumerate(even_forms(n, bound)):
        if form_no >= max_forms:
            break
        for v in product(range(-2, 3), repeat=n):
            if not any(v) or gcd(*[abs(x) for x in v]) != 1:
                continue
            if dot(B, list(v), list(v)) != 0:
                continue
            try:
                I = Isotropic(B, list(v))
            except Exception:
                continue
            if I.k not in (1, 2):
                continue
            try:
                orth = orthogonal_group(I.GK)
            except Exception:
                continue
            if not orth:
                continue
            stats["specimens"] += 1
            P = I.Ptilde()
            idx = I.index_PV_KV(P)
            if idx.denominator == 1 and idx > 0 and (I.d ** I.k) % int(idx) == 0:
                stats["index"] += 1
                dist[(I.d, int(idx))] = dist.get((I.d, int(idx)), 0) + 1
            else:
                check(f"{label}: index of {B} {v}", False, str(idx))
            ok = True
            for mc in P[1:]:
                m = I.ambient(mc)
                T = I.transvection([Fraction(x, I.d) for x in m])
                ok = ok and I.integral(T) and I.isometry(T) and I.fixes_v(T) and I.acts_trivially_on_K(T)
            if ok:
                stats["transvections"] += 1
            else:
                check(f"{label}: transvection basis of {B} {v}", False)
            if all(dot(I.B, I.f, z) == 0 for z in I.K):
                stats["split"] += 1
                if not all(criterion(I, psi)[0] for psi in orth):
                    check(f"{label}: split case {B} {v}", False)
            good = True
            for psi in orth:
                ok2, hits = criterion(I, psi)
                stats["psi"] += 1
                if all((psi[i][j] - (1 if i == j else 0)) % I.d == 0
                       for i in range(I.k) for j in range(I.k)):
                    stats["level"] += 1
                    if not ok2:
                        check(f"{label}: level element of {B} {v}", False, str(psi))
                if ok2 and not any(Phi % I.d == 0 and g is not None and check_extension(I, g, psi)
                                   for _, Phi, _, g, _ in hits):
                    good = False
            if good:
                stats["criterion"] += 1
            else:
                check(f"{label}: criterion of {B} {v}", False)
            tested += 1
    stats["distribution"] = dict(sorted(dist.items()))
    return stats, tested


def main():
    print("research#856: exact verification of the isotropic stabilizer theorems")
    print()
    print("== the examples of the page")
    out = verify_examples()
    for name, data in out.items():
        print(f"  {name}: d={data['d']} [P_v:K_v]={data['index']} "
              f"|O(K_v)|={data['orthogonal']} image={data['image']}")
    print()
    print("== the displayed matrices, pairings and test values")
    verify_displayed_claims()
    print("  checked")
    print()
    print("== the specimen sweep (rank 3, |entries| <= 2)")
    stats3, n3 = sweep(400, 3, 2, "rank3")
    print("  ", n3, "specimens:", stats3)
    print("== the specimen sweep (rank 4, |entries| <= 1)")
    stats4, n4 = sweep(150, 4, 1, "rank4")
    print("  ", n4, "specimens:", stats4)
    print()
    print()
    print("  the sweep enumerates O(K_v) only when K_v is definite; for indefinite K_v of")
    print("  rank two the listed elements are genuine isometries but not all of O(K_v), so")
    print("  the image counts there are lower bounds and every check made is one-directional.")
    print()
    if FAILURES:
        print(f"FAILED: {len(FAILURES)} checks")
        for f in FAILURES[:40]:
            print("  -", f)
        raise SystemExit(1)
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
