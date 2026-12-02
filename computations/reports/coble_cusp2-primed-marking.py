"""Combinatorial and monodromy checks for the Coble marking at the primed Type III point.

What the sources give at the alpha_10 edge is class-level: alpha_10 is a root of the cusp lattice
(square -2) and [omega].alpha_10 = ell_10 (AEGS25 Definition 4.1 together with the mirror
identification of AET23 Theorem 2.43), and the curve-level visible-curve dictionary of [@AE22] is
what turns the class into the middle curve.  The generic visible-surface construction of AET23 does
not apply at the charged ends of this edge, and section 5 records the countercheck.

What a computation can and must check: at ell_2 = ell_3 = ell_17 = ell_18 = 1 the zero set is the
fifteen-node path alpha_1 - alpha_4 - ... - alpha_16 - alpha_19, alpha_10 is its eighth (middle)
vertex, its only neighbours in the path are alpha_9 and alpha_11 with root pairing 1, J fixes
alpha_10 and swaps the two halves, the charge bookkeeping is consistent with [@AE22, Table "Types
of ADE surfaces"], and the total monodromy at the I(2,2,6) singularity of the charge-10 D_8
components has no nonzero invariant vector.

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
# row (1+1) 'A'_n has charge n+3, so the primed component has charge 18; the corner-by-corner
# split at the primed point is not an independent input of the sources and is not asserted.
assert 15 + 3 == 18
print("   Example 4.15: 2 + 2 + 10 + 10 = 24, with the two D_8 components of charge 8 + 2 = 10")
print("   primed point: the A'_15 component has charge 15 + 3 = 18 (table); the corner split is")
print("   not an independent input, and no step of the marking uses either count")
print()

print("5. the charged ends: total monodromy at the I(2,2,6) singularity")
print("   AET23 Definition 2.13: I(n1 v1,...,nk vk) is the collision of n1+...+nk I1's with")
print("   monodromy directions along the vi, and M = M(v1)^n1 ... M(vk)^nk; Table 2 lists D_n")
print("   as I(2,2,n-2), so the charge-10 D_8 component is I(2,2,6).")


def unit_shear(v):
    """The unit shear fixing v as a column vector: M v = v, M = I + v u^T with u . v = 0."""
    vx, vy = v
    u = (-vy, vx)
    M = sp.eye(2) + sp.Matrix([vx, vy]) * sp.Matrix([list(u)])
    assert M * sp.Matrix(list(v)) == sp.Matrix(list(v)) and M.det() == 1
    assert (M - sp.eye(2)) ** 2 == sp.zeros(2, 2)
    return M


Mu = unit_shear((1, 0))
Mv = unit_shear((0, 1))
Mw = unit_shear((-1, -1))
P = Mu ** 2 * Mv ** 2 * Mw ** 6
assert P == sp.Matrix([[3, -4], [4, -5]])
assert sp.det(P - sp.eye(2)) == 4 and (P - sp.eye(2)).nullspace() == []
print("   M_u = %s, M_v = %s, M_w = %s" % (Mu.tolist(), Mv.tolist(), Mw.tolist()))
print("   M_u^2 M_v^2 M_w^6 = %s, det(M - id) = 4, no nonzero invariant vector" % P.tolist())
print("   so no constant field along the edge meets Con. 2.39's boundary condition at these ends")
print()
print("conclusion: the combinatorial identification is exact, and at the charged ends the sources")
print("give only the class-level statement alpha_10^2 = -2, [omega].alpha_10 = ell_10 -> 0; the")
print("generic visible-surface construction does not apply there (section 5).  The curve-level")
print("dictionary of AE22 is the remaining bridge from the class to the curve, and the pointwise")
print("fixation by iota_Co is not asserted here.")
