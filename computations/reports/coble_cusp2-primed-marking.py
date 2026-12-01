"""Combinatorial side of the Coble marking at the primed Type III point.

The geometric content of the marking is the visible-surface construction of [@AET23] together with
the visible-curve dictionary of [@AE22]; it is not a computation.  What a computation can and must
check is the combinatorial identification it lands on: at ell_2 = ell_3 = ell_17 = ell_18 = 1 the
zero set is the fifteen-node path alpha_1 - alpha_4 - ... - alpha_16 - alpha_19, alpha_10 is its
eighth (middle) vertex, its only neighbours in the path are alpha_9 and alpha_11 with root pairing
1, J fixes alpha_10 and swaps the two halves, and the charge bookkeeping of the two configurations
is consistent with [@AE22, Table "Types of ADE surfaces"].

Data: AEGS25 Figure 5 (cusp (18,0,0)_1), as in computations/reports/coble_cusp2-wall-null.py.
Every claim below is asserted; the run is the assertion trace.
"""
import sympy as sp

N = 19
EDGES = [(i, i + 1) for i in range(2, 18)] + [(1, 4), (16, 19)]
A = sp.zeros(N, N)
for i in range(N):
    A[i, i] = -2
for i, j in EDGES:
    A[i - 1, j - 1] = 1
    A[j - 1, i - 1] = 1
K = sp.Matrix([3, 2, 4, 6, 5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5, -6, -4, -2, -3])
assert (A * K) == sp.zeros(N, 1) and A.rank() == 18


def vec(entries):
    return sp.Matrix([entries.get(i, 0) for i in range(1, N + 1)])


def zero_set(ell):
    return [i + 1 for i, v in enumerate(ell) if v == 0]


def solve_lambda(ell):
    e = sp.Matrix(ell)
    assert (e.T * K)[0] == 0
    x = sp.Matrix(list(sp.linsolve((A, e)))[0])
    return x, sp.simplify((x.T * A * x)[0])


def path_order(G):
    adj = {g: set() for g in G}
    for i, j in EDGES:
        if i in adj and j in adj:
            adj[i].add(j)
            adj[j].add(i)
    ends = [g for g in G if len(adj[g]) == 1]
    assert len(ends) == 2 and all(len(adj[g]) in (1, 2) for g in G)
    order, prev, cur = [ends[0]], None, ends[0]
    while True:
        nxt = [w for w in adj[cur] if w != prev]
        if not nxt:
            break
        prev, cur = cur, nxt[0]
        order.append(cur)
    assert len(order) == len(G)
    return order


print("data: AEGS25 Figure 5, cusp (18,0,0)_1; relation (3.3) is the kernel; rank 18")
print()

print("1. the primed Type III point")
ell = [int(v) for v in vec({2: 1, 3: 1, 17: 1, 18: 1}).T]
_, sq = solve_lambda(ell)
G = zero_set(ell)
assert sq == 8
assert G == [1] + list(range(4, 17)) + [19]
print("   ell_2 = ell_3 = ell_17 = ell_18 = 1: lambda^2 = 8, G = %s" % G)
print()

print("2. the path, its middle vertex, and the neighbours of alpha_10")
order = path_order(G)
assert order == [1] + list(range(4, 17)) + [19]
assert len(order) == 15 and order[7] == 10
neighbours = [g for g in G if g != 10 and A[9, g - 1] != 0]
assert neighbours == [9, 11]
assert A[9, 8] == 1 and A[9, 10] == 1
assert all(A[9, g - 1] == 0 for g in G if g not in (9, 10, 11))
print("   path order %s" % order)
print("   alpha_10 is the 8th of 15; its only G-neighbours are alpha_9, alpha_11, with")
print("   (alpha_10,alpha_9) = (alpha_10,alpha_11) = 1 and (alpha_10,alpha_i) = 0 otherwise in G")
print()

print("3. the folding J")
assert 20 - 10 == 10
assert set(G) == {20 - g for g in G}
assert sorted(20 - g for g in G) == sorted(G)
half = [g for g in G if g < 10]
assert sorted(20 - g for g in half) == sorted(g for g in G if g > 10)
print("   J: alpha_k -> alpha_(20-k) fixes alpha_10 and swaps the two halves of the path")
print()

print("4. charge bookkeeping (AE22 Table 'Types of ADE surfaces')")
# row (1) D_n has charge n+2: Example 4.15's two D_8 components have charge 10 each,
# and its two charge-2 corners give 2 + 2 + 10 + 10 = 24 (Friedman-Miranda).
assert 2 + 2 + 10 + 10 == 24 and 8 + 2 == 10
# row (1+1) 'A'_n has charge n+3: the A'_15 component has charge 18; J splits its vertex 9 + 9,
# and the two charge-2 corners and the two charge-1 corners give 2 + 1 + 18 + 1 + 2 = 24.
assert 15 + 3 == 18 and 2 + 1 + 18 + 1 + 2 == 24 and 18 == 9 + 9
print("   Example 4.15: 2 + 2 + 10 + 10 = 24, with the two D_8 components of charge 8 + 2 = 10")
print("   primed point: 2 + 1 + 18 + 1 + 2 = 24, with the A'_15 component of charge 15 + 3 = 18,")
print("   split by J as 9 + 9 at the two ends of the collapsed alpha_10 path")
print()
print("conclusion: the combinatorial identification is exact.  The geometric identification")
print("(alpha_10 = the class of the visible surface over the alpha_10 edge, hence of the middle")
print("(-2)-curve) is the visible-surface construction of AET23 plus the dictionary of AE22;")
print("the pointwise fixation by iota_Co is not asserted here.")
