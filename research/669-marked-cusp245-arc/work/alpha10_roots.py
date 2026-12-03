#!/usr/bin/env python3
"""Part 2 (swarm smx6vgahi, m2, direction d2): the 19 cusp-2 roots, the alpha_10 label, and the cusp data.

Same model as alpha10_check.py.  Root vectors are the ones printed in
computations/reports/coble_a13-diagram-roots-run.txt (section 3), which is the record for
thm:diagram-roots-coordinates (writing/.../comparison-of-the-arithmetic-groups.md).
Two numberings are checked:
  (W) the writing's w_1..w_19 labels, in which I_Co(w_k) = w'_{18-k};
  (A) the AEGS-Fig.-5 style numbering used in research/669-marked-cusp245-arc/checks/claim.md
      (chain 2-3-...-18, leaf 1 at 4, leaf 19 at 16), in which J fixes node 10.
The isomorphism phi: (A) -> (W) sends 10 -> 9, so 'alpha_10' is the vector w_9 in both.
"""
from fractions import Fraction
from math import gcd

N = 22
def zeros(r, c): return [[0]*c for _ in range(r)]
def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    C = zeros(n, p)
    for i in range(n):
        for k in range(m):
            a = A[i][k]
            if a:
                for j in range(p): C[i][j] += a*B[k][j]
    return C
def transpose(A): return [list(r) for r in zip(*A)]

CARTAN_E8 = [
 [ 2,-1, 0, 0, 0, 0, 0, 0],
 [-1, 2,-1, 0, 0, 0, 0, 0],
 [ 0,-1, 2,-1, 0, 0, 0, 0],
 [ 0, 0,-1, 2,-1, 0, 0, 0],
 [ 0, 0, 0,-1, 2,-1, 0,-1],
 [ 0, 0, 0, 0,-1, 2,-1, 0],
 [ 0, 0, 0, 0, 0,-1, 2, 0],
 [ 0, 0, 0, 0,-1, 0, 0, 2]]
# NOTE: this is the E8 diagram with the branch node at position 5 (the convention of the
# writing's *record* for alpha_i = e_{5+i}); the explicit root vectors below do not use it.

def gram():
    G = zeros(N, N)
    for i in (0, 2, 4):
        G[i][i+1] = G[i+1][i] = 1
    # Bourbaki E8 edges used by the writing: 1-3,2-4,3-4,4-5,5-6,6-7,7-8 on e_6..e_13
    edges = [(1,3),(2,4),(3,4),(4,5),(5,6),(6,7),(7,8)]
    for blk in (0, 1):
        base = 6 if blk == 0 else 14
        for i in range(8):
            G[base+i][base+i] = -2
        for (a, b) in edges:
            G[base+a-1][base+b-1] = G[base+b-1][base+a-1] = 1
    return G
G = gram()

def vec(d):
    v = [0]*N
    for k, c in d.items(): v[k] += c
    return v
def dot(x, y): return sum(x[i]*G[i][j]*y[j] for i in range(N) for j in range(N))
def add(*vs):
    out = [0]*N
    for v in vs:
        for i in range(N): out[i] += v[i]
    return out
def smul(c, v): return [c*x for x in v]
def act(M, v): return [sum(M[i][j]*v[j] for j in range(N)) for i in range(N)]

report = []
def say(*a):
    s = " ".join(str(x) for x in a); report.append(s); print(s)
def check(name, cond):
    say(("PASS " if cond else "FAIL ") + name); return cond

Th = zeros(N, N)
Th[0][1] = Th[1][0] = 1
Th[2][4] = Th[4][2] = -1
Th[3][5] = Th[5][3] = -1
for k in range(8):
    Th[6+k][14+k] = -1
    Th[14+k][6+k] = -1
I_Co = [[-x for x in r] for r in Th]

# Bourbaki E8 first block: alpha_1 = e_6, alpha_2 = e_7, alpha_3 = e_8, alpha_4 = e_9,
# alpha_5 = e_10, alpha_6 = e_11, alpha_7 = e_12, alpha_8 = e_13
# second block: alpha'_i = e_{13+i}
def A(i, blk=0):
    return vec({(5+i if blk == 0 else 13+i): 1})

say("== 1. the writing's root table, from coble_a13-diagram-roots-run.txt ==")
check("(alpha_1,alpha_3) = 1", dot(A(1), A(3)) == 1)
check("(alpha_2,alpha_4) = 1", dot(A(2), A(4)) == 1)
check("(alpha_1,alpha_2) = 0", dot(A(1), A(2)) == 0)
check("(alpha_5,alpha_8) = 0 in the writing's Bourbaki convention", dot(A(5), A(8)) == 0)

w = {}
w[1] = A(1); w[2] = A(3); w[3] = A(4); w[4] = A(5); w[5] = A(6); w[6] = A(7); w[7] = A(8)
w[8] = add(vec({2: 1}), smul(-2, A(1)), smul(-3, A(2)), smul(-4, A(3)), smul(-6, A(4)),
           smul(-5, A(5)), smul(-4, A(6)), smul(-3, A(7)), smul(-2, A(8)))
w[9] = add(vec({3: 1}), vec({2: -1}))
w[10] = add(vec({2: 1}), smul(-2, A(1, 1)), smul(-3, A(2, 1)), smul(-4, A(3, 1)), smul(-6, A(4, 1)),
            smul(-5, A(5, 1)), smul(-4, A(6, 1)), smul(-3, A(7, 1)), smul(-2, A(8, 1)))
w[11] = A(8, 1); w[12] = A(7, 1); w[13] = A(6, 1); w[14] = A(5, 1)
w[15] = A(4, 1); w[16] = A(3, 1); w[17] = A(1, 1)
w[18] = A(2); w[19] = A(2, 1)
sq = {k: dot(w[k], w[k]) for k in w}
check("all 19 squares are -2", all(v == -2 for v in sq.values()))
check("(w_8, alpha_j) = delta_{8j}", [dot(w[8], A(j)) for j in range(1, 9)] == [0]*7 + [1])
check("(w_8)^2 = -2 (so w_8 = e_2 + omega_8 with omega_8^2 = -2)", dot(w[8], w[8]) == -2)
edges = [(i, j) for i in range(1, 20) for j in range(i+1, 20) if dot(w[i], w[j]) != 0]
say("  edges:", edges)
check("18 edges (a tree on 19 nodes)", len(edges) == 18)
check("all nonzero off-diagonal pairings are +1", all(dot(w[i], w[j]) == 1 for (i, j) in edges))
check("w_9 is adjacent exactly to w_8 and w_10",
      sorted([j for (i, j) in edges if i == 9] + [i for (i, j) in edges if j == 9]) == [8, 10])
check("(w_8, w_10) = 0 (so {w_8,w_9,w_10} is an A_3 path)", dot(w[8], w[10]) == 0)

def rank_int(rows, cols):
    M = [[Fraction(cols[j][i]) for j in range(len(cols))] for i in range(rows)]
    r = 0
    for c in range(len(cols)):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]; M[r] = [x/pv for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r
check("the 19 roots span W = U_2+E8^2 (rank 18)", rank_int(N, [w[k] for k in w]) == 18)
Gr = [[dot(w[i], w[j]) for j in range(1, 20)] for i in range(1, 20)]
# integer kernel of Gr
M2 = [[Fraction(Gr[i][j]) for j in range(19)] + [Fraction(0)] for i in range(19)]
r2 = 0; piv2 = []
for c in range(19):
    p = next((i for i in range(r2, 19) if M2[i][c] != 0), None)
    if p is None: continue
    M2[r2], M2[p] = M2[p], M2[r2]
    pv = M2[r2][c]; M2[r2] = [x/pv for x in M2[r2]]
    for i in range(19):
        if i != r2 and M2[i][c] != 0:
            f = M2[i][c]; M2[i] = [a - f*b for a, b in zip(M2[i], M2[r2])]
    piv2.append(c); r2 += 1
free = [c for c in range(19) if c not in piv2]
y = [Fraction(0)]*19; y[free[0]] = Fraction(1)
for k, c in enumerate(piv2): y[c] = -M2[k][free[0]]
den = 1
for x in y: den = den*x.denominator // gcd(den, x.denominator)
ki = [int(x*den) for x in y]
g = 0
for x in ki: g = gcd(g, abs(x))
ki = [x//g for x in ki]
say("  rank of the 19x19 Gram =", r2, "; integer kernel relation K on (w_1..w_19):", ki)
Kv = [sum(ki[i]*w[i+1][j] for i in range(19)) for j in range(N)]
check("the kernel relation maps to the zero lattice vector (table consistent)", all(x == 0 for x in Kv))

say("== 2. I_Co on the roots: node 9 is fixed as a label, not as a vector ==")
wp = {k: act(I_Co, w[k]) for k in w}
sigma = {}
for k in w:
    hit = [j for j in w if wp[k] == w[j]]
    sigma[k] = None
    if hit: sigma[k] = hit[0]
# images lie in W'; build the W'-copy of the table
wp2 = {}
wp2[1] = A(1, 1); wp2[2] = A(3, 1); wp2[3] = A(4, 1); wp2[4] = A(5, 1); wp2[5] = A(6, 1)
wp2[6] = A(7, 1); wp2[7] = A(8, 1); wp2[11] = A(8); wp2[12] = A(7); wp2[13] = A(6)
wp2[14] = A(5); wp2[15] = A(4); wp2[16] = A(3); wp2[17] = A(1); wp2[18] = A(2, 1); wp2[19] = A(2)
wp2[8] = add(vec({4: 1}), smul(-2, A(1, 1)), smul(-3, A(2, 1)), smul(-4, A(3, 1)), smul(-6, A(4, 1)),
              smul(-5, A(5, 1)), smul(-4, A(6, 1)), smul(-3, A(7, 1)), smul(-2, A(8, 1)))
wp2[9] = add(vec({5: 1}), vec({4: -1}))
wp2[10] = add(vec({4: 1}), smul(-2, A(1)), smul(-3, A(2)), smul(-4, A(3)), smul(-6, A(4)),
               smul(-5, A(5)), smul(-4, A(6)), smul(-3, A(7)), smul(-2, A(8)))
pairing = {}
for k in w:
    hit = [j for j in w if wp[k] == wp2[j]]
    pairing[k] = hit[0] if hit else None
say("  I_Co(w_k) = w'_{sigma(k)} with sigma =", pairing)
check("sigma(9) = 9: the node label is preserved",
      pairing[9] == 9)
check("sigma is the identity in the same-formula labelling of the W' copy",
      all(pairing[k] == k for k in w))
say("  (with the writing's reversed orientation of the second E8 branch, w'_k |-> w'_{18-k}, the")
say("   same statement reads k -> 18-k for k<=8 and 18<->19, as thm:diagram-roots-coordinates(4) prints)")
check("I_Co(w_9) = w'_9 = e_5-e_4 (node label fixed, vector moved)",
      wp[9] == add(vec({5: 1}), vec({4: -1})))
check("I_Co(w_9) != w_9", wp[9] != w[9])
check("I_Co(w_9) != -w_9", wp[9] != smul(-1, w[9]))
check("w'_9 != w_9 and w'_9 != -w_9", wp2[9] != w[9] and wp2[9] != smul(-1, w[9]))
delta = add(vec({0: 1}), vec({1: -1}))
check("delta = e_0-e_1 is orthogonal to all 19 roots of W and of W'",
      all(dot(delta, w[k]) == 0 for k in w) and all(dot(delta, wp2[k]) == 0 for k in w))
folded = [add(w[k], w[18-k]) for k in range(1, 9)] + [w[9], add(w[18], w[19])]
say("  norms of the folded roots:", [dot(v, v) for v in folded])
check("folded norms are (-4^8, -2, -4)", [dot(v, v) for v in folded] == [-4]*8 + [-2, -4])
check("no folded vector is I_Co-fixed: I_Co(w_k+w_{18-k}) = w'_{18-k}+w'_k",
      all(act(I_Co, folded[i]) == add(wp2[18-(i+1)], wp2[i+1]) for i in range(8)))
check("I_Co(w_9) is not w_9, so the folded (-2) node is not an I_Co-invariant vector of Lambda",
      act(I_Co, w[9]) != w[9])

say("== 3. the AEGS-Fig.-5 numbering of claim.md, and the cusp data ell, lambda ==")
phi = {1: 18, 2: 1, 3: 2}
for k in range(4, 17): phi[k] = k-1
phi[17] = 16; phi[18] = 17; phi[19] = 19
say("  phi (claim.md node -> writing w-label):", phi)
claim_edges = set()
for i in range(2, 18):
    claim_edges.add((i, i+1))
claim_edges.add((1, 4)); claim_edges.add((16, 19))
w_edges = set()
for i in range(1, 20):
    for j in range(i+1, 20):
        if dot(w[i], w[j]) != 0:
            w_edges.add((i, j))
check("phi is a tree isomorphism (edges map to edges, non-edges to non-edges)",
      set(tuple(sorted((phi[i], phi[j]))) for (i, j) in claim_edges) == w_edges)
check("phi(10) = 9, so claim.md's alpha_10 is the writing's w_9", phi[10] == 9)
# claim.md's lambda, transported
lam = [0]*N
coef = {1: 1, 3: 1, 17: 1, 19: 1}
for i in range(4, 17): coef[i] = 2
for i, c in coef.items():
    lam = add(lam, smul(c, w[phi[i]]))
say("  claim.md lambda, transported, = ", [(j, c) for j, c in enumerate(lam) if c])
say("  lambda^2 =", dot(lam, lam))
say("  lambda in W?", all(lam[k] == 0 for k in (0, 1, 4, 5)))
ell = [Fraction(0)]*19
ell[2-1] = 1; ell[18-1] = 1
got = [dot(lam, w[phi[i]]) for i in range(1, 20)]
say("  (lambda, alpha_i) in the claim.md numbering:", got)
say("  claimed ell:                              ", ell)
check("claim.md's lambda reproduces its own printed ell = (0,1,0^7,0,0^7,1,0)", [Fraction(x) for x in got] == ell)
say("  lambda . alpha_10 = ell_10 =", got[9], "  (so N alpha_10 = 0 for N x = (x.lambda)delta - (x.delta)lambda)")
say("  lambda . alpha_9 =", got[8], "  lambda . alpha_11 =", got[10])
say("  lambda =", [(j, c) for j, c in enumerate(lam) if c])
say("  lambda . e_2 =", dot(lam, vec({2: 1})), "  lambda . e_3 =", dot(lam, vec({3: 1})))
say("  (e_2, e_3 are the two isotropic rays of U_2; lambda pairs 2 with each, so lambda is not")
say("   orthogonal to either, and a Type-II N built from e_2 or e_3 would not have N^2 = 0)")
open("alpha10_roots.out", "w").write("\n".join(report) + "\n")
