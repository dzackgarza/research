from collections import Counter
from itertools import product
from sage.all import CartanMatrix, ZZ, block_diagonal_matrix, identity_matrix, matrix

C = CartanMatrix(["E", 8])
G = block_diagonal_matrix(matrix(ZZ, 1, 1, [2]), -2 * C)
abar8 = -C.inverse().column(7)
N = matrix(ZZ, 9, 9)
for i in range(8):
    N[i + 1, i] = 1
N[0, 8] = 1
for i in range(8):
    N[i + 1, 8] = abar8[i]
chamber = matrix(ZZ, 9, 9)
for i in range(8):
    chamber[i, i] = -4
chamber[8, 8] = -2
for i, j in [(0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]:
    chamber[i, j] = chamber[j, i] = 2
chamber[7, 8] = chamber[8, 7] = 2
print("N before checks:", N)
print("C:", C)
print("abar8:", abar8)
assert abs(N.det()) == 1
assert N.inverse().change_ring(ZZ) == N.inverse()
assert N.transpose() * G * N == chamber
assert G.det() == chamber.det() == 512
assert G.inverse().det() == 1 / 512
assert G.elementary_divisors() == [2] * 9
counts = Counter()
for bits in product((0, 1), repeat=9):
    m = matrix(ZZ, 1, 9, list(bits))
    q_num = (m * G * m.transpose())[0, 0]
    assert q_num % 2 == 0
    counts[q_num % 8] += 1
print("counts before assertion:", counts)
assert counts == Counter({0: 136, 2: 136, 4: 120, 6: 120})
U = matrix(ZZ, 2, 2, [0, 1, 1, 0])
ambient = block_diagonal_matrix(U, 2 * U, -2 * C)
h = matrix(ZZ, 1, 12, [1, 1, 0, 0] + [0] * 8)
v = matrix(ZZ, 1, 12, [0, 0, 1, 0] + [0] * 8)
alphas = matrix(
    ZZ, 8, 12, [[0] * 4 + [int(i == j) for j in range(8)] for i in range(8)]
)
L = h.stack(v).stack(alphas)
delta = matrix(ZZ, 12, 1, [1, -1, 0, 0] + [0] * 8)
assert L * ambient * delta == matrix(ZZ, 10, 1)
assert L * ambient * matrix(ZZ, 12, 1, v.list()) == matrix(ZZ, 10, 1)
print(
    "cusp2: Lambda has the direct saturated basis (e+f, e', alpha_1..alpha_8); quotient basis (e+f, alpha_1..alpha_8)"
)
print("G elementary divisors:", G.elementary_divisors())
print("G determinant:", G.det(), "dual determinant:", G.inverse().det())
print(
    "N determinant:",
    N.det(),
    "N inverse integral:",
    N.inverse().change_ring(ZZ) == N.inverse(),
)
print(
    "N^T G N equals independently entered N=10 chamber Gram:",
    N.transpose() * G * N == chamber,
)
print("dual q numerator counts mod 8:", dict(sorted(counts.items())))
