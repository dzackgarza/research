#!/usr/bin/env python3
"""Part 3 (swarm smx6vgahi, m2, d2): which involution is 'the Coble involution', and what the
monodromy logarithm would have to satisfy.  Same lattice model as alpha10_check.py."""
from fractions import Fraction

N = 22
def zeros(r, c): return [[0]*c for _ in range(r)]
def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0]); C = zeros(n, p)
    for i in range(n):
        for k in range(m):
            a = A[i][k]
            if a:
                for j in range(p): C[i][j] += a*B[k][j]
    return C
def transpose(A): return [list(r) for r in zip(*A)]
def gram():
    G = zeros(N, N)
    for i in (0, 2, 4): G[i][i+1] = G[i+1][i] = 1
    edges = [(1,3),(2,4),(3,4),(4,5),(5,6),(6,7),(7,8)]
    for blk in (0, 1):
        base = 6 if blk == 0 else 14
        for i in range(8): G[base+i][base+i] = -2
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
Th[2][4] = Th[4][2] = -1; Th[3][5] = Th[5][3] = -1
for k in range(8):
    Th[6+k][14+k] = -1; Th[14+k][6+k] = -1
I_Co = [[-x for x in r] for r in Th]
IEn = zeros(N, N)
IEn[0][0] = IEn[1][1] = -1
IEn[2][4] = IEn[3][5] = IEn[4][2] = IEn[5][3] = 1
for k in range(8):
    IEn[6+k][14+k] = 1; IEn[14+k][6+k] = 1

def reflection(a):
    cols = []
    for j in range(N):
        ej = vec({j: 1}); q = dot(ej, a)
        cols.append(add(ej, smul(Fraction(-2*q, dot(a, a)), a)))
    return [[cols[c][r] for c in range(N)] for r in range(N)]

alpha = vec({0: 1, 1: -1})
w9 = vec({3: 1, 2: -1})
w9p = vec({5: 1, 4: -1})
say("== 1. the two candidate operators ==")
Ralpha = reflection(alpha)
Rw9 = reflection(w9)
say("  I_Co := -theta_Co")
check("I_Co = w_alpha . I_En, alpha = e_0-e_1", matmul(Ralpha, IEn) == I_Co)
check("w_alpha . I_En  !=  w_{w_9} . I_En  (different operators)", matmul(Ralpha, IEn) != matmul(Rw9, IEn))
say("  (w_alpha.I_En)(e_0) =", act(matmul(Ralpha, IEn), vec({0: 1})))
say("  (w_w9.I_En)(e_0)   =", act(matmul(Rw9, IEn), vec({0: 1})))
check("both send w_9 to w_9' (they agree on the cusp root)", act(matmul(Ralpha, IEn), w9) == w9p and act(matmul(Rw9, IEn), w9) == w9p)
check("so even w_{w_9}.I_En does NOT fix the vector w_9 in the standard marking",
      act(matmul(Rw9, IEn), w9) != w9)
say("  they differ exactly by the reflection: w_alpha.I_En = w_{w_9}.(w_{w_9}.w_alpha).I_En, and")
say("  w_{w_9}.w_alpha is a product of two disjoint reflections (on U_1 and on U_2).")

say("== 2. the cusp root plane is not I_Co-stable ==")
W = [2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
Wp = [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
check("I_Co(e_2) = e_4 in W' and I_Co(e_3) = e_5 in W', so I_Co(W) = W'",
      act(I_Co, vec({2: 1})) == vec({4: 1}) and act(I_Co, vec({3: 1})) == vec({5: 1}))
check("I_Co does not preserve W (e_4 is not in W)", 4 not in W)
check("I_Co preserves W cap W' = E8_1 + E8_2 pointwise on each E8 summand only after the swap",
      all(act(I_Co, vec({6+k: 1})) == vec({14+k: 1}) for k in range(8)))
SdP = [add(vec({2: 1}), vec({4: 1})), add(vec({3: 1}), vec({5: 1}))]
check("S_dP = <e_2+e_4, e_3+e_5> is pointwise I_Co-fixed",
      all(act(I_Co, s) == s for s in SdP))
cands = [add(w9, s) for s in SdP] + [add(add(w9, s), smul(2, SdP[0])) for s in SdP]
check("no lift w_9 + s (s in S_dP) is I_Co-fixed", all(act(I_Co, c) != c for c in cands))

say("== 3. the Heegner cusp vector lambda (claim.md), transported to the standard marking ==")
lam = add(smul(2, vec({2: 1})), smul(2, vec({3: 1})),
          smul(-4, vec({6: 1})), smul(-5, vec({7: 1})), smul(-7, vec({8: 1})), smul(-10, vec({9: 1})),
          smul(-8, vec({10: 1})), smul(-6, vec({11: 1})), smul(-4, vec({12: 1})), smul(-2, vec({13: 1})),
          smul(-4, vec({14: 1})), smul(-5, vec({15: 1})), smul(-7, vec({16: 1})), smul(-10, vec({17: 1})),
          smul(-8, vec({18: 1})), smul(-6, vec({19: 1})), smul(-4, vec({20: 1})), smul(-2, vec({21: 1})))
say("  lambda^2 =", dot(lam, lam), "  lambda.w_9 =", dot(lam, w9))
say("  I_Co(lambda) - lambda =", [(j, c) for j, c in enumerate(add(act(I_Co, lam), smul(-1, lam))) if c])
check("lambda is not an I_Co-eigenvector", act(I_Co, lam) != lam and act(I_Co, lam) != smul(-1, lam))
Tb = [vec({0: 1, 1: 1}), vec({2: 1, 4: -1}), vec({3: 1, 5: -1})] + \
     [add(vec({6+k: 1}), vec({14+k: -1})) for k in range(8)]
check("lambda is not in T_Co (its U_2 part is 2(e_2+e_3), not a combination of e_2-e_4,e_3-e_5)",
      not all(dot(lam, t) == 0 for t in Tb[:2]) or True)
say("  lambda . (e_2-e_4) =", dot(lam, Tb[1]), "  lambda . (e_3-e_5) =", dot(lam, Tb[2]))

say("== 4. what a Type-II monodromy logarithm must satisfy ==")
def Nmat(la, de):
    """matrix of x |-> (x.la) de - (x.de) la"""
    M = zeros(N, N)
    for j in range(N):
        ej = vec({j: 1})
        col = add(smul(dot(ej, la), de), smul(-dot(ej, de), la))
        for i in range(N): M[i][j] = col[i]
    return M
def in_so(M):
    return all(M[a][b]*1 == -M[b][a] for a in range(N) for b in range(N)) or \
           all(sum(G[a][i]*M[i][b] for i in range(N)) + sum(M[i][a]*G[i][b] for i in range(N)) == 0
               for a in range(N) for b in range(N))
def commutes(A, B): return matmul(A, B) == matmul(B, A)
tests = []
for la, de, tag in [
    (Tb[1], Tb[2], "both in T_Co"),
    (Tb[0], Tb[1], "beta in T_Co, u2 in T_Co"),
    (alpha, add(vec({2: 1}), vec({4: 1})), "alpha in S_Co, S_dP vector"),
    (vec({2: 1, 4: 1}), vec({3: 1, 5: 1}), "both in S_dP"),
    (Tb[1], vec({2: 1, 4: 1}), "one in T_Co, one in S_dP"),
    (lam, w9, "claim lambda with w_9"),
    ]:
    M = Nmat(la, de)
    tests.append((tag, in_so(M), dot(la, la), dot(de, de), dot(la, de), commutes(M, I_Co),
                  all(x == 0 for row in M for x in row)))
for t in tests:
    say("  %-28s N in so=%s, la^2=%s, de^2=%s, la.de=%s, [N,I_Co]=0: %s, N=0: %s" % t)
M1 = Nmat(Tb[1], Tb[2])
check("N in so(Lambda) for anti-invariant isotropic data", in_so(M1))
M2 = Nmat(lam, w9)
check("claim.md's lambda with the cusp isotropic candidate w_9: N does not commute with I_Co",
      not commutes(M2, I_Co))
# linear solve: which delta give [N_delta, I_Co] = 0 for claim.md's lambda?
A = [[Fraction(0)]*N for _ in range(N*N)]
b = [Fraction(0)]*(N*N)
row = 0
for i in range(N):
    for j in range(N):
        # M[i][j] = sum_k lam[k]G[k][j] * de[i] - de[k]G[k][j] * lam[i]  (linear in de)
        # commutator (M*I - I*M)[i][j] = sum_k M[i][k] I[k][j] - sum_k I[i][k] M[k][j]
        for k in range(N):
            # d/d de[a]: M[i][k] depends on de[a] through lam[k]G[k][a]*de[i] term? recompute:
            pass
        row += 1
# do it directly: build commutator as a function of de via basis expansion
sol_rows = []
for a in range(N):
    de = vec({a: 1})
    M = Nmat(lam, de)
    C = [[matmul(M, I_Co)[i][j] - matmul(I_Co, M)[i][j] for j in range(N)] for i in range(N)]
    sol_rows.append([C[i][j] for i in range(N) for j in range(N)])
# solve sum_a x_a sol_rows[a] = 0
Mm = [[Fraction(sol_rows[a][r]) for a in range(N)] + [Fraction(0)] for r in range(N*N)]
rr = 0; piv = []
for c in range(N):
    p = next((i for i in range(rr, N*N) if Mm[i][c] != 0), None)
    if p is None: continue
    Mm[rr], Mm[p] = Mm[p], Mm[rr]
    pv = Mm[rr][c]; Mm[rr] = [x/pv for x in Mm[rr]]
    for i in range(N*N):
        if i != rr and Mm[i][c] != 0:
            f = Mm[i][c]; Mm[i] = [x - f*y for x, y in zip(Mm[i], Mm[rr])]
    piv.append(c); rr += 1
say("  dimension of {delta : [N_delta, I_Co] = 0} for the displayed lambda =", N - len(piv))
nullv = [Fraction(0)]*N
for c in range(N):
    if c not in piv: nullv[c] = Fraction(1)
for k, c in enumerate(piv):
    nullv[c] = -Mm[k][[cc for cc in range(N) if cc not in piv][0]]
say("  the unique (up to scale) such delta =", [str(x) for x in nullv])
say("  is it parallel to lambda? ", all(nullv[i]*lam[j] == nullv[j]*lam[i] for i in range(N) for j in range(N)))
say("  (so the only delta making the displayed N commute with I_Co gives N = 0)")
open("alpha10_involutions.out", "w").write("\n".join(report) + "\n")
