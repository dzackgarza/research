#!/usr/bin/env python3
"""Exact lattice checks for the alpha_10 / I_Co root-marking question (swarm smx6vgahi, m2, direction d2).

Model (writing/.../the-sign-involution.md, thm:theta-co-coordinates):
  Lambda = U_1 + U_2 + U_3 + E8_1 + E8_2, basis e_0..e_21
  U = [[0,1],[1,0]] on (e_0,e_1), (e_2,e_3), (e_4,e_5)
  E8 blocks = -Cartan(E8) on (e_6..e_13), (e_14..e_21)   [so alpha^2 = -2, adjacent = +1]
  theta_Co : e0<->e1, e2->-e4, e4->-e2, e3->-e5, e5->-e3, e_{6+k}->-e_{14+k}, e_{14+k}->-e_{6+k}
  I_Co = -theta_Co = J_Co = w_alpha . I_En, alpha = e_0-e_1
All arithmetic over Z; every assertion is printed together with its residual.
"""
from fractions import Fraction
import itertools, sys

N = 22
def zeros(r, c):
    return [[0]*c for _ in range(r)]

def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    C = zeros(n, p)
    for i in range(n):
        Ai = A[i]
        for k in range(m):
            a = Ai[k]
            if a:
                Bk = B[k]
                for j in range(p):
                    C[i][j] += a*Bk[j]
    return C

def transpose(A):
    return [list(r) for r in zip(*A)]

CARTAN_E8 = [
 [ 2,-1, 0, 0, 0, 0, 0, 0],
 [-1, 2,-1, 0, 0, 0, 0, 0],
 [ 0,-1, 2,-1, 0, 0, 0, 0],
 [ 0, 0,-1, 2,-1, 0, 0, 0],
 [ 0, 0, 0,-1, 2,-1, 0,-1],
 [ 0, 0, 0, 0,-1, 2,-1, 0],
 [ 0, 0, 0, 0, 0,-1, 2, 0],
 [ 0, 0, 0, 0,-1, 0, 0, 2]]

def gram():
    G = zeros(N, N)
    def U(i):
        G[i][i+1] = G[i+1][i] = 1
    U(0); U(2); U(4)
    for i in range(8):
        for j in range(8):
            G[6+i][6+j] = -CARTAN_E8[i][j]
            G[14+i][14+j] = -CARTAN_E8[i][j]
    return G

G = gram()

def vec(d):
    v = [0]*N
    for k, c in d.items():
        v[k] += c
    return v

def dot(x, y):
    return sum(x[i]*G[i][j]*y[j] for i in range(N) for j in range(N))

def add(*vs):
    out = [0]*N
    for v in vs:
        for i in range(N):
            out[i] += v[i]
    return out

def smul(c, v):
    return [c*x for x in v]

def basis(d):
    return vec(d)

def lincomb(bs, cs):
    out = [0]*N
    for b, c in zip(bs, cs):
        out = add(out, smul(c, b))
    return out

report = []
def say(*a):
    s = " ".join(str(x) for x in a)
    report.append(s)
    print(s)

def check(name, cond):
    say(("PASS " if cond else "FAIL ") + name)
    return cond

# ---------- 1. theta_Co as a matrix ----------
def theta_matrix():
    T = zeros(N, N)
    T[0][1] = 1; T[1][0] = 1                       # e0<->e1
    T[2][4] = -1; T[4][2] = -1                      # e2->-e4, e4->-e2
    T[3][5] = -1; T[5][3] = -1                      # e3->-e5, e5->-e3
    for k in range(8):
        T[6+k][14+k] = -1
        T[14+k][6+k] = -1
    return T

Th = theta_matrix()
I22 = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
def neg(A):
    return [[-x for x in r] for r in A]

say("== 1. theta_Co: matrix identities ==")
check("Theta^2 = id", matmul(Th, Th) == I22)
Gt = transpose(Th)
check("Theta^T G Theta = G", matmul(matmul(Gt, G), Th) == G)
check("trace Theta = 0", sum(Th[i][i] for i in range(N)) == 0)
import math
# det of a signed permutation = sign of permutation * (-1)^{#minus signs}
perm = []
for i in range(N):
    j = [k for k in range(N) if Th[i][k] != 0][0]
    perm.append(j)
# row i has entry in column perm[i]; det = sign(perm reversed?) compute directly: product of nonzero entries times sign of the column permutation
sgn = 1
seen = perm[:]
# parity of the permutation i -> perm[i]
p = perm[:]
par = 1
for i in range(N):
    while p[i] != i:
        j = p[i]
        p[i], p[j] = p[j], p[i]
        par = -par
nnz = 1
for r in range(N):
    for c in range(N):
        if Th[r][c]:
            nnz *= Th[r][c]
say("det Theta =", par*nnz, "(claim: -1)")
check("det Theta = -1", par*nnz == -1)

I_Co = neg(Th)
say("I_Co := -Theta")

# ---------- 2. I_Co = w_alpha . I_En,  alpha = e0-e1 ----------
def I_En_matrix():
    M = zeros(N, N)
    M[0][0] = -1; M[1][1] = -1                      # -id on U_1
    M[2][4] = 1; M[3][5] = 1                        # swap U_2 -> U_3
    M[4][2] = 1; M[5][3] = 1
    for k in range(8):
        M[6+k][14+k] = 1
        M[14+k][6+k] = 1
    return M
IEn = I_En_matrix()
alpha = vec({0: 1, 1: -1})
def reflection(a):
    """s_a(v) = v - 2 (v,a)/(a,a) a ; returns matrix on our basis using exact rationals.
    Implemented on vectors only by linearity: build by columns."""
    cols = []
    for j in range(N):
        ej = vec({j: 1})
        q = dot(ej, a)
        v = add(ej, smul(Fraction(-2*q, dot(a, a)), a))
        cols.append(v)
    return [[cols[c][r] for c in range(N)] for r in range(N)]
Walpha = reflection(alpha)
say("== 2. I_Co = w_alpha o I_En with alpha = e0-e1 ==")
check("w_alpha o I_En = -Theta", matmul(Walpha, IEn) == I_Co)
check("I_En^2 = id and I_En^T G I_En = G", matmul(IEn, IEn) == I22 and matmul(matmul(transpose(IEn), G), IEn) == G)
check("w_alpha^2 = id", matmul(Walpha, Walpha) == I22)

# ---------- 3. the two special classes ----------
def act(M, v):
    return [sum(M[i][j]*v[j] for j in range(N)) for i in range(N)]

H = vec({2: 1, 3: 1, 4: 1, 5: 1})
w9  = vec({3: 1, 2: -1})     # e3 - e2
w9p = vec({5: 1, 4: -1})     # e5 - e4
say("== 3. alpha_ex = e0-e1, w_9 = e3-e2 ==")
check("alpha_ex^2 = -2", dot(alpha, alpha) == -2)
check("w_9^2 = -2", dot(w9, w9) == -2)
check("H^2 = 4", dot(H, H) == 4)
check("H.alpha_ex = 0", dot(H, alpha) == 0)
check("H.w_9 = 0", dot(H, w9) == 0)
check("I_Co(alpha_ex) = alpha_ex", act(I_Co, alpha) == alpha)
say("  I_Co(w_9) =", act(I_Co, w9), " (w_9' = e5-e4 =", w9p, ")")
check("I_Co(w_9) = w_9'", act(I_Co, w9) == w9p)
check("I_Co(w_9') = w_9", act(I_Co, w9p) == w9)
check("I_Co(w_9) != w_9  (so not I_Co-fixed)", act(I_Co, w9) != w9)
check("I_Co(w_9) != -w_9 (not anti-fixed)", act(I_Co, w9) != smul(-1, w9))
check("w_9 . w_9' = 0", dot(w9, w9p) == 0)
say("(w_9 + w_9')^2 =", dot(add(w9, w9p), add(w9, w9p)), "  (w_9 - w_9')^2 =", dot(add(w9, smul(-1, w9p)), add(w9, smul(-1, w9p))))
check("(w_9+w_9')^2 = -4", dot(add(w9, w9p), add(w9, w9p)) == -4)
check("(w_9-w_9')^2 = -4", dot(add(w9, smul(-1, w9p)), add(w9, smul(-1, w9p))) == -4)
# no integral combination a w_9 + b w_9' that is I_Co-fixed and of square -2
fixed = [(a, b) for a in range(-6, 7) for b in range(-6, 7)
         if (a, b) != (0, 0) and act(I_Co, add(smul(a, w9), smul(b, w9p))) == add(smul(a, w9), smul(b, w9p))]
sq = {(a, b): dot(add(smul(a, w9), smul(b, w9p)), add(smul(a, w9), smul(b, w9p))) for (a, b) in fixed}
say("  I_Co-fixed integral combos a*w_9+b*w_9' in |a|,|b|<=6:", fixed, " squares:", sq)
check("none of them has square -2", all(v != -2 for v in sq.values()))

# ---------- 4. eigenspaces ----------
beta = vec({0: 1, 1: 1})
u2a = vec({2: 1, 4: -1})   # e2-e4
u2b = vec({3: 1, 5: -1})   # e3-e5
Tbasis = [beta, u2a, u2b] + [add(vec({6+k: 1}), smul(-1, vec({14+k: 1}))) for k in range(8)]
Sbasis = [alpha, add(vec({2: 1}, ), vec({4: 1})), add(vec({3: 1}), vec({5: 1}))] + \
         [add(vec({6+k: 1}), vec({14+k: 1})) for k in range(8)]
say("== 4. eigenspaces T_Co (theta=+1, I_Co=-1) and S_Co (theta=-1, I_Co=+1) ==")
check("all T basis vectors have theta=+1 (I_Co=-1)", all(act(Th, v) == v for v in Tbasis))
check("all S basis vectors have theta=-1 (I_Co=+1)", all(act(Th, v) == smul(-1, v) for v in Sbasis))
TG = [[dot(Tbasis[i], Tbasis[j]) for j in range(11)] for i in range(11)]
SG = [[dot(Sbasis[i], Sbasis[j]) for j in range(11)] for i in range(11)]
say("  Gram T_Co (basis beta, e2-e4, e3-e5, e_{6+k}-e_{14+k}):")
for r in TG: say("   ", r)
say("  Gram S_Co (basis alpha, e2+e4, e3+e5, e_{6+k}+e_{14+k}):")
for r in SG: say("   ", r)
check("S_Co is orthogonal to T_Co", all(dot(s, t) == 0 for s in Sbasis for t in Tbasis))

def rank_int(rows, cols):
    """rank over Q of the matrix with given columns"""
    M = [[Fraction(cols[j][i]) for j in range(len(cols))] for i in range(rows)]
    r = 0
    ncol = len(cols)
    for c in range(ncol):
        piv = None
        for i in range(r, rows):
            if M[i][c] != 0:
                piv = i; break
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x/pv for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r
check("rank T_Co = 11", rank_int(N, Tbasis) == 11)
check("rank S_Co = 11", rank_int(N, Sbasis) == 11)

# ---------- 5. w_9 versus the two isotypic pieces ----------
say("== 5. where w_9 sits relative to S_Co, T_Co, S_Co+T_Co ==")
say("  w_9 . (e_0+e_1) =", dot(w9, beta))
say("  w_9 . (e_2-e_4) =", dot(w9, u2a))
say("  w_9 . (e_3-e_5) =", dot(w9, u2b))
say("  w_9 . (e_{6+k}-e_{14+k}) for k=0..7 =", [dot(w9, t) for t in Tbasis[3:]])
check("w_9 is NOT orthogonal to T_Co", any(dot(w9, t) != 0 for t in Tbasis))
check("w_9 not in T_Co (w_9 not in the theta=+1 eigenspace)", act(Th, w9) != w9)
check("w_9 not in S_Co (w_9 not in the theta=-1 eigenspace)", act(Th, w9) != smul(-1, w9))
# half-sum / half-difference projections
proj_S = smul(Fraction(1, 2), add(w9, act(I_Co, w9)))
proj_T = smul(Fraction(1, 2), add(w9, smul(-1, act(I_Co, w9))))
say("  (w_9+w_9')/2 =", proj_S, " integral?", all(x.denominator == 1 for x in proj_S))
say("  (w_9-w_9')/2 =", proj_T, " integral?", all(x.denominator == 1 for x in proj_T))
check("w_9 is not in S_Co + T_Co (its S- and T-projections are half-integral)",
      not (all(x.denominator == 1 for x in proj_S) and all(x.denominator == 1 for x in proj_T)))
say("  index [Lambda : S_Co + T_Co] = 2^11 = 2048 by construction of the two primitive rank-11 pieces")

open("alpha10_check.out", "w").write("\n".join(report) + "\n")
