#!/usr/bin/env python3
"""Exact integral check for the degree-two Coble normal-generator index.

Genuine data (prop:coble-enriques-ambient-isometry, owner-checked):

  Lambda = U^3 + 2E8(-1), delta = e0-e1, zeta = e0+e1,
  T_Co = delta^{perp T_En} = <zeta> (+) Delta^-(U2,U3) (+) Delta^-(E8_1,E8_2)
       = <2> (+) U(2) (+) E8(2),   rank 11, |det| = 2^11.

Coordinates: b0 = zeta, b1 = g1 = e2-e4, b2 = g2 = e3-e5, b3..b10 = h_i = f_i-f'_i
  G_B = [1] (+) [[0,1],[1,0]] (+) (-C_E8)  = Gram of the odd unimodular B = I_{2,9}
  G_T = 2 G_B                              = Gram of T_Co = B(2)

A = T^#/T = B/2B  (class of x/2 in T^#  <->  x mod 2B),
  q(x) = x^2_B/2 mod 2,   b(x,y) = x.y_B mod 2.
Blocks  Z = <zeta> (q=1/2),  W = <g1,g2> = A_{U(2)},  E = <h_i> = A_{E8(2)}.
P = O(q_U(2)) x O(q_E8(2)) = block-preserving subgroup of O(q); R_gent = rho^{-1}(P)
(thm:gamma-co-2-comparison(1), def:congruence-group).

For primitive isotropic delta in T_Co and null lambda with (delta,lambda)_T = 0:
  E(delta,lambda)(x) = x - b(x,lambda) delta + b(x,delta) lambda
(lem:cusp-vector-stabilizer-image), exp(N/2) = E(delta,-lambda), exp(N) = E(delta,-2lambda).
We compute rho of every Eichler element in the delta-direction, exactly.
"""
from itertools import product
from fractions import Fraction
from collections import Counter

N = 11

def e8_cartan():
    C = [[0] * 8 for _ in range(8)]
    for i in range(8):
        C[i][i] = 2
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)]:
        C[i][j] = C[j][i] = -1
    return C

C8 = e8_cartan()

def det_int(M):
    n = len(M)
    M = [[Fraction(x) for x in row] for row in M]
    d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        inv = M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / inv
            if f:
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
    return d

def signature(G):
    n = len(G)
    A = [[Fraction(x) for x in row] for row in G]
    idx = list(range(n))
    pos = neg = 0
    while idx:
        piv = next((i for i in idx if A[i][i] != 0), None)
        if piv is None:
            pos += 1
            neg += 1
            break
        p = A[piv][piv]
        if p > 0:
            pos += 1
        else:
            neg += 1
        for i in idx:
            if i != piv:
                f = A[i][piv] / p
                if f:
                    for j in idx:
                        A[i][j] -= f * A[piv][j]
        idx.remove(piv)
    return pos, neg

G_B = [[0] * N for _ in range(N)]
G_B[0][0] = 1
G_B[1][2] = G_B[2][1] = 1
for i in range(8):
    for j in range(8):
        G_B[3 + i][3 + j] = -C8[i][j]
assert abs(int(det_int(G_B))) == 1
assert abs(int(det_int([[2 * x for x in row] for row in G_B]))) == 2 ** N
_np = __import__("numpy")
_ev = _np.linalg.eigvalsh(_np.array(G_B, dtype=float))
assert sum(1 for e in _ev if e > 1e-6) == 2 and sum(1 for e in _ev if e < -1e-6) == 9
print("[ok] B = I_{2,9}: even-free, unimodular, signature (2,9);  T_Co = B(2), |det| = 2^11")

V = list(range(2 ** N))
def vec(mask):
    return [((mask >> i) & 1) for i in range(N)]
def sq(v):
    return sum(v[i] * G_B[i][j] * v[j] for i in range(N) for j in range(N))
def bilin(x, y):
    return sum(x[i] * G_B[i][j] * y[j] for i in range(N) for j in range(N)) % 2

BI = [[bilin(vec(a), vec(b)) for b in V] for a in V]
Q = [sq(vec(a)) % 4 for a in V]      # q = Q/2 in (1/2)Z; isotropic <=> Q == 0 (mod 4)
ISO = [a for a in V if a != 0 and Q[a] == 0]
print("[ok] |A| =", len(V), "; nonzero isotropic classes:", len(ISO),
      "(repo 527, lem:isotropic-classes-lift(2))")

Z = [0, 1]
W = [0, 2, 4, 6]
E = [sum(((m >> i) & 1) << (i + 3) for i in range(8)) for m in range(256)]
assert all(BI[a][b] == 0 for a in Z for b in W)
assert all(BI[a][b] == 0 for a in Z for b in E)
assert all(BI[a][b] == 0 for a in W for b in E)
print("[ok] A = Z (+) W (+) E orthogonal;  q(Z) =", [Q[z] for z in Z],
      " q(W) =", [Q[w] for w in W],
      " #(q=0 in E) =", sum(1 for e in E if Q[e] == 0),
      " #(q=1 in E) =", sum(1 for e in E if Q[e] == 2))

S1 = [w for w in W if w != 0 and Q[w] == 0]
S2 = [e for e in E if e != 0 and Q[e] == 0]
S3 = [w ^ e for w in S1 for e in S2]
S4 = [w ^ e for w in W if Q[w] == 2 for e in E if Q[e] == 2]
assert sorted(S1 + S2 + S3 + S4) == sorted(ISO)
print("[ok] P-stable strata of isotropic classes:", len(S1), len(S2), len(S3), len(S4),
      "sum =", len(S1 + S2 + S3 + S4), "(repo: 2,135,270,120)")

def kernel_basis(rows):
    """Z-basis of the kernel of the 2 x 11 integer matrix `rows` (saturated)."""
    A = [rows[0][:], rows[1][:]]
    U = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    used = []
    for r in range(2):
        avail = [j for j in range(N) if j not in used]
        for _ in range(10000):
            nz = [j for j in avail if A[r][j] != 0]
            assert nz
            j0 = min(nz, key=lambda j: abs(A[r][j]))
            progressed = False
            for j in avail:
                if j == j0 or A[r][j] == 0:
                    continue
                q = A[r][j] // A[r][j0]
                if q:
                    for i in range(2):
                        A[i][j] -= q * A[i][j0]
                    for i in range(N):
                        U[i][j] -= q * U[i][j0]
                if A[r][j] != 0:
                    progressed = True
            if not progressed:
                break
        if A[r][j0] < 0:
            for i in range(2):
                A[i][j0] = -A[i][j0]
            for i in range(N):
                U[i][j0] = -U[i][j0]
        assert A[r][j0] == 1, ("pivot", A[r][j0])
        used.append(j0)
    free = [j for j in range(N) if j not in used]
    basis = [[U[i][j] for i in range(N)] for j in free]
    for b in basis:
        for row in rows:
            assert sum(row[i] * b[i] for i in range(N)) == 0
    assert len(basis) == N - 2
    return basis

def gram_of(basis):
    return [[sum(basis[i][a] * G_B[a][b] * basis[j][b] for a in range(N) for b in range(N))
             for j in range(len(basis))] for i in range(len(basis))]

def find_lift(u):
    x = vec(u)
    if sq(x) == 0:
        return x
    for i in range(N):
        y = x[:]
        y[i] += 2
        if sq(y) == 0:
            return y
    for i in range(N):
        for j in range(N):
            y = x[:]
            y[i] += 2
            y[j] += 2
            if sq(y) == 0:
                return y
    raise RuntimeError("no lift")

def find_w(delta):
    for i in range(N):
        for c in (1, -1):
            w = [0] * N
            w[i] = c
            if bilin(delta, w) == 1:
                return w
    raise RuntimeError

def eichler_class_image(u, m):
    return tuple((x ^ (u if BI[x][m] else 0) ^ (m if BI[x][u] else 0)) for x in V)

def preserves_blocks(perm):
    if any(perm[x] not in (0, 1) for x in Z):
        return False
    if any(perm[x] not in (0, 2, 4, 6) for x in W):
        return False
    Es = set(E)
    if any(perm[x] not in Es for x in E):
        return False
    return True

results = {}
for u in ISO:
    delta = find_lift(u)
    assert sq(delta) == 0
    w = find_w(delta)
    rows = [[sum(G_B[i][j] * delta[j] for j in range(N)) for i in range(N)],
            [sum(G_B[i][j] * w[j] for j in range(N)) for i in range(N)]]
    K = kernel_basis(rows)
    GK = gram_of(K)
    assert abs(int(det_int(GK))) == 1, det_int(GK)          # K = I_{1,8} is unimodular
    _evK = _np.linalg.eigvalsh(_np.array(GK, dtype=float))
    assert sum(1 for e in _evK if e > 1e-6) == 1 and sum(1 for e in _evK if e < -1e-6) == 8
    assert any(sq(b) % 2 == 1 for b in K)                    # K is odd
    psi = [sq(b) % 2 for b in K]
    assert 1 in psi
    i0 = psi.index(1)
    basis_ev = []
    for i, b in enumerate(K):
        if i == i0:
            basis_ev.append([2 * c for c in b])
        elif psi[i] == 1:
            basis_ev.append([b[c] + K[i0][c] for c in range(N)])
        else:
            basis_ev.append(b[:])
    assert all(sq(b) % 2 == 0 for b in basis_ev)
    Mset = set()
    for coeffs in product(range(2), repeat=9):
        s = [0] * N
        for c, b in zip(coeffs, basis_ev):
            if c:
                for i in range(N):
                    s[i] += b[i]
        Mset.add(sum(((s[i] & 1) << i) for i in range(N)))
    assert len(Mset) == 256
    M = sorted(Mset)
    perms = {m: eichler_class_image(u, m) for m in M}
    assert len(set(perms.values())) == 256
    results[u] = tuple(sorted(m for m in M if preserves_blocks(perms[m])))

print()
print("== exact result: |N_c cap P| where N_c = rho(U_delta) ≅ K_ev/2K ==")
for name, S in (("S1  c in W        (size 2)", S1),
                ("S2  c in E        (size 135)", S2),
                ("S3  c = w_s + e_s (size 270)", S3),
                ("S4  c = w_n + e_n (size 120)", S4)):
    cnt = Counter(len(results[u]) for u in S)
    print(f"{name}: " + "; ".join(f"|N_c cap P| = {k} for {v} classes" for k, v in sorted(cnt.items())))
    u = S[0]
    print("      representative c =", u, ", q(c) =", Fraction(Q[u], 2),
          ", N_c cap P =", results[u])
print()
for name, S in (("S1", S1), ("S2", S2), ("S3", S3), ("S4", S4)):
    n = len(results[S[0]])
    print(f"{name}: index [N_c : N_c cap P] = {256 // n}   "
          f"(so [U_delta : U_delta cap R_gent] = {256 // n})")
