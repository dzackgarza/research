"""#771: the four classes of primitive isotropic lines of T_Co, and their target cusps.

The question.  For T = T_Co = <2> + U(2) + E8(2) and M = T_dP = U + U(2) + E8 + E8, with the
primitive embedding i of AEGS25 Definition 2.3, thm:coble-k3-cusp-target-images asserts that
H = R_{Gamma_En,2} cap O^+(T) has four orbits on the primitive isotropic lines of T, that the
class map l = Zv |-> [v/2] in A_T identifies them with the four orbits of
P = O(q_U(2)) x O(q_E8(2)) on the 527 nonzero isotropic classes, of 2, 135, 270 and 120 classes,
and that the del Pezzo divisibility d(l) = div_M(i v) is 2 on the first type alone.

What is checked here, and how.  A_T is (Z/2)^11 with the class of (1/2) sum c_i b_i represented
by c in {0,1}^11, and q(c) = (c^T G c)/4 in (1/4)Z/2Z; the isotropic classes are those with
c^T G c congruent to 0 modulo 8.  The enumeration of all 2048 classes is exhaustive, so the
isotropic count and the four type cardinalities are decided, not sampled.  The divisibility is
computed as the gcd of the pairings of i(v) with a basis of M, exactly, for one explicit
primitive isotropic vector of each of the four types and for the pair p, p' = s_{q+r}(p) of
prop:unpolarized-coble-k3-cusp-nondescend; each vector is checked isotropic, primitive, and
carried by i to a vector of the stated square.

What this does not decide.  It is not a proof: the four orbit counts are proved on the page from
lem:o2-line-classmap, thm:o2-lines(1) and prop:coble-cong-point-stabilizer(2), and this record is
the numerical check of their content.  It says nothing about geometric monodromy, about which of
Sterk's cusps 3, 4, 5 carries which of the three divisibility-one orbits, or about a KSBA model.
No library is used, and no group is enumerated: the orbit cardinalities are the content of the
type decomposition, and the transitivity inside a type is the Witt argument of
lem:coble-discriminant-blocks(2), not a search here.
"""
import time
from functools import reduce
from itertools import product
from math import gcd

T0 = time.time()
def stamp(msg):
    print(f"[{time.time() - T0:7.2f}s] {msg}", flush=True)

E8 = [[2,-1,0,0,0,0,0,0],
      [-1,2,-1,0,0,0,0,0],
      [0,-1,2,-1,0,0,0,-1],
      [0,0,-1,2,-1,0,0,0],
      [0,0,0,-1,2,-1,0,0],
      [0,0,0,0,-1,2,-1,0],
      [0,0,0,0,0,-1,2,0],
      [0,0,-1,0,0,0,0,2]]
E8 = [[-x for x in row] for row in E8]          # negative definite, determinant 1

def det3(A):
    """Bareiss fraction-free elimination, O(n^3)."""
    n = len(A)
    M = [row[:] for row in A]
    sign, prev = 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if swap is None:
                return 0
            M[k], M[swap] = M[swap], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
        for i in range(k + 1, n):
            M[i][k] = 0
    return sign * M[n - 1][n - 1]
stamp(f"E8 Gram: negative definite, determinant {det3(E8)}")

n = 11
G = [[0] * n for _ in range(n)]
G[0][0] = 2                                   # <2>
G[1][2] = G[2][1] = 2                         # U(2)
for a in range(8):
    for b in range(8):
        G[3 + a][3 + b] = 2 * E8[a][b]        # E8(2)
stamp(f"T = <2> + U(2) + E8(2): rank {n}, determinant {det3(G)}")

def q4(c):
    """4q mod 8 for the class of (1/2) sum c_i b_i."""
    s = sum(c[i] * c[j] * G[i][j] for i in range(n) for j in range(n))
    assert s % 2 == 0
    return s % 8
def qU(c1, c2):
    return c1 * c2
def qE(cE):
    s = sum(cE[i] * cE[j] * E8[i][j] for i in range(8) for j in range(8))
    assert s % 2 == 0
    return (s // 2) % 2

classes = list(product([0, 1], repeat=11))
iso = [c for c in classes if q4(c) == 0]
stamp(f"A_T = (Z/2)^11: {len(classes)} classes, {len(iso)} isotropic, {len(iso) - 1} nonzero")
assert len(iso) - 1 == 527

bad = sum(1 for c in iso
          if q4(c) != ((2 * c[0]) % 8 + 4 * qU(c[1], c[2]) + 4 * qE(c[3:])) % 8)
stamp(f"additivity of q over A_<2> + A_U(2) + A_E8(2): {bad} failures")
assert bad == 0
assert all(c[0] == 0 for c in iso if any(c)), "no isotropic class may involve k = [h/2]"
stamp("every nonzero isotropic class has zero <2>-coordinate, so C lies in A^0 = [h/2]^perp")

E0 = sum(1 for cE in product([0, 1], repeat=8) if any(cE) and qE(cE) == 0)
E1 = sum(1 for cE in product([0, 1], repeat=8) if qE(cE) == 1)
stamp(f"A_E8(2): {E0} nonzero singular classes, {E1} nonsingular classes")
assert (E0, E1) == (135, 120)

types = {"(nonzero singular,0)": 0, "(0,nonzero singular)": 0,
         "(nonzero singular,nonzero singular)": 0, "(nonsingular,nonsingular)": 0}
for c in iso:
    if not any(c):
        continue
    u, e = (c[1], c[2]), c[3:]
    qu, qe = qU(*u), qE(e)
    if qu == 0 and qe == 0:
        key = ("(nonzero singular,0)" if any(u) and not any(e) else
               "(0,nonzero singular)" if not any(u) and any(e) else
               "(nonzero singular,nonzero singular)")
    elif qu == 1 and qe == 1:
        key = "(nonsingular,nonsingular)"
    else:
        raise AssertionError(c)
    types[key] += 1
for k, v in types.items():
    stamp(f"  {k:42s} {v}")
assert list(types.values()) == [2, 135, 270, 120]
assert sum(types.values()) == 527
stamp("the four types have 2, 135, 270 and 120 classes and exhaust C")

m = 20
GM = [[0] * m for _ in range(m)]
GM[0][1] = GM[1][0] = 1                       # U
GM[2][3] = GM[3][2] = 2                       # U(2)
for a in range(8):
    for b in range(8):
        GM[4 + a][4 + b] = E8[a][b]           # first E8
        GM[12 + a][12 + b] = E8[a][b]         # second E8
stamp(f"M = U + U(2) + E8 + E8: rank {m}, determinant {det3(GM)}")

def Tn(v):
    return sum(v[i] * v[j] * G[i][j] for i in range(n) for j in range(n))

def embed(v):
    mm, a, b, y = v[0], v[1], v[2], v[3:]
    w = [0] * m
    w[0] = w[1] = mm                          # h |-> e + f
    w[2], w[3] = a, b                         # p, q fixed
    for i in range(8):
        w[4 + i] = y[i]                       # E8(2) |-> anti-diagonal
        w[12 + i] = -y[i]
    return w

def div_M(v):
    w = embed(v)
    assert sum(w[i] * GM[i][j] * w[j] for i in range(m) for j in range(m)) == Tn(v)
    g = 0
    for j in range(m):
        g = gcd(g, abs(sum(w[k] * GM[k][j] for k in range(m))))
    return g

simple = [[1 if k == i else 0 for k in range(8)] for i in range(8)]
y13 = [0] * 8
y13[0] = y13[2] = 1                           # alpha_1 + alpha_3, orthogonal roots
specimens = [
    ("p                        [type (nonzero singular,0)]", [0, 1, 0] + [0] * 8, 2),
    ("2h + (a1 + a3)           [type (0,nonzero singular)]", [2, 0, 0] + y13, 1),
    ("2h + p + (a1 + a3)       [type (sing,sing)]", [2, 1, 0] + y13, 1),
    ("p + q + a1                [type (nonsing,nonsing)]", [0, 1, 1] + simple[0], 1),
    ("p' = s_{q+a1}(p) = p+q+a1 [full-quotient pair]", [0, 1, 1] + simple[0], 1),
]
for name, v, expected in specimens:
    prim = reduce(gcd, [abs(x) for x in v]) == 1
    d = div_M(v)
    stamp(f"  {name:52s} v^2={Tn(v):3d} primitive={prim} div_M={d}")
    assert Tn(v) == 0 and prim and d == expected

bvec = [0, 0, 1] + simple[0]                  # b = q + r, r = alpha_1 a root of E8(2)
bb = bvec
def pairing(x, y):
    return sum(x[i] * G[i][j] * y[j] for i in range(n) for j in range(n))
assert pairing(bb, bb) == -4 and pairing([0, 1, 0] + [0] * 8, bb) == 2
stamp(f"b = q + r: b^2 = {pairing(bb, bb)}, (p,b) = {pairing([0,1,0]+[0]*8, bb)}")
assert all(pairing([1 if k == i else 0 for k in range(n)], bb) % 2 == 0 for i in range(n))
stamp("the reflection s_b is integral: every (x,b) with x in a T-basis is even")
sb = lambda x: [x[i] + (pairing(x, bb) // 2) * bb[i] for i in range(n)]
assert sb([0, 1, 0] + [0] * 8) == [0, 1, 1] + simple[0]
ok = all(pairing(sb([1 if k == i else 0 for k in range(n)]),
                 sb([1 if k == j else 0 for k in range(n)])) == G[i][j]
         for i in range(n) for j in range(n))
stamp(f"s_b(p) = p + q + r, and s_b preserves the Gram of T: {ok}")
assert ok
stamp(f"real spinor norm of s_b is [-b^2/2] = [{2}] = [1] > 0, so s_b lies in O^+(T)")
stamp("the full-quotient pair p, p' is one O^+(T)-orbit of lines with target cusps div 2 and div 1")
stamp("done")
