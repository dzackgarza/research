"""The imprimitivity of the null monodromy invariant in delta^perp/delta at cusp 2.

Data source.  The unimodular coordinates are the ones used by lean-categories main in
LeanCategories/Lattices/Valued/FoldingAEGSCuspQuotient.lean and VinbergE10Chamber.lean:
  TdbarIndex = Fin 2 (+) (Fin 8 (+) Fin 8),  tdpBarGram = fromBlocks U 0 0 tdpE8Gram,
  e10RootE = (1,0,0,0,0,0,0,0,0,-1),  e10RootF = (0,0,0,0,0,0,0,0,0,1),
  e10RootW row 0 = (-2,-3,-4,-6,-5,-4,-3,-2) the negative E8 highest root, rows 1..8 the
  standard basis, row 9 zero;  aegsTenOfNine = (2,1,3,4,5,6,7,8,0);
  aegsLeftRoot i = aegsLeftHalf (e10Root (aegsTenOfNine i)), aegsCentralRoot = aegsLeftHalf
  (e10Root 9), aegsRightRoot i = aegsOppositeRoot (e10Root (aegsTenOfNine i.rev)), where
  aegsLeftHalf puts the U-coordinates and the E8-coordinates in the first E8 block, and
  aegsOppositeRoot puts them in the second with a sign.
The pairing is U = [[0,1],[1,0]] on the U-block and -Cartan(E8) on each E8 block.

What is checked:
  1. the 19 ambient roots alpha_1..alpha_19, in the paper's numbering, have square -2 and
     their off-diagonal pairings are exactly the Figure 5 adjacency (chain 2..18, leaf 1 at
     4, leaf 19 at 16); the Gram has rank 18;
  2. the left side of the printed relation (3.3) is (1,0,...,0), matching
     aegsRelationCoordinates in the Lean file, and it lies in the kernel;
  3. lambda = a_1+a_3+2(a_4+...+a_16)+a_17+a_19 is null, and its coordinates in this
     unimodular basis are (2,2,-4,-5,-7,-10,-8,-6,-4,-2,4,5,7,10,8,6,4,2): four of them are
     odd, so lambda is not in 2(U + E_8^2).
Consequently lambda is primitive in the unimodular lattice: its imprimitivity in
delta^perp/delta is 1, and by AE v3 Theorem 3.13 the Type II fibre at the null point has one
double curve and hence two components.  Nothing here asserts a stable contraction or a
retained KSBA component.
"""
import sympy as sp

e10E = [1, 0, 0, 0, 0, 0, 0, 0, 0, -1]
e10F = [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
e10W = [[-2, -3, -4, -6, -5, -4, -3, -2]] + \
       [[1 if j == i - 1 else 0 for j in range(8)] for i in range(1, 9)] + [[0] * 8]
tenOfNine = [2, 1, 3, 4, 5, 6, 7, 8, 0]
E8EDGES = [(0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
C = sp.zeros(8, 8)
for i in range(8):
    C[i, i] = 2
for i, j in E8EDGES:
    C[i, j] = -1
    C[j, i] = -1
U = sp.Matrix([[0, 1], [1, 0]])
E8G = -C
G = sp.zeros(18, 18)
for a in range(2):
    for b in range(2):
        G[a, b] = U[a, b]
for a in range(8):
    for b in range(8):
        G[2 + a, 2 + b] = E8G[a, b]
        G[10 + a, 10 + b] = E8G[a, b]


def e10root(i):
    return [e10E[i], e10F[i]] + e10W[i]


def leftHalf(x):
    return list(x[:2]) + list(x[2:]) + [0] * 8


def oppositeRoot(x):
    return list(x[:2]) + [0] * 8 + [-t for t in x[2:]]


roots = [sp.Matrix(leftHalf(e10root(tenOfNine[i]))) for i in range(9)]
roots.append(sp.Matrix(leftHalf(e10root(9))))
roots += [sp.Matrix(oppositeRoot(e10root(tenOfNine[8 - i]))) for i in range(9)]

A = sp.Matrix(19, 19, lambda r, c: (roots[r].T * G * roots[c])[0])
edges = [(i, i + 1) for i in range(1, 17)] + [(0, 3), (15, 18)]
assert all(A[i, i] == -2 for i in range(19))
assert all(A[i, j] == (1 if ((i, j) in edges or (j, i) in edges) else 0)
           for i in range(19) for j in range(19) if i != j)
assert A.rank() == 18
print("1. the 19 ambient roots: squares -2, off-diagonals the Figure 5 adjacency, rank 18")

Krel = sp.Matrix([3, 2, 4, 6, 5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5, -6, -4, -2, -3])
left = sp.zeros(18, 1)
for k in range(1, 10):
    left = left + Krel[k - 1] * roots[k - 1]
assert list(left) == [1] + [0] * 17
assert A * Krel == sp.zeros(19, 1)
print("2. the left side of (3.3) is (1,0,...,0) in this basis and is the kernel generator")

lam = sp.zeros(18, 1)
for k in (1, 3, 17, 19):
    lam = lam + roots[k - 1]
for k in range(4, 17):
    lam = lam + 2 * roots[k - 1]
assert (lam.T * G * lam)[0] == 0
assert abs(G.det()) == 1
coords = [int(x) for x in lam]
assert coords == [2, 2, -4, -5, -7, -10, -8, -6, -4, -2, 4, 5, 7, 10, 8, 6, 4, 2]
odd = [i for i, x in enumerate(coords) if x % 2]
assert len(odd) == 4
assert sp.gcd(coords) == 1
print("3. lambda is null and has coordinates", coords)
print("   four coordinates are odd, at positions", odd, "so lambda is not in 2(U + E_8^2);")
print("   their gcd is", sp.gcd(coords), "-- odd entries alone would not exclude odd divisors")
# the direct primitive argument: ell_2 = (lambda, alpha_2) = 1 in the cusp lattice
a2 = roots[1]
assert (lam.T * G * a2)[0] == 1
print("   direct argument: (lambda, alpha_2) = 1, so lambda = k v forces 1 = k (v, alpha_2) and k = 1")
print()
print("conclusion: lambda is primitive in the unimodular lattice, so its imprimitivity in")
print("delta^perp/delta is 1; by AE v3 Theorem 3.13 the null-point Type II fibre has one")
print("double curve and two components. No stable contraction or retained component is")
print("asserted here.")
