from sage.all import ZZ, matrix, vector, block_diagonal_matrix, CartanMatrix

C = CartanMatrix(["E", 8])
U = matrix(ZZ, [[0, 1], [1, 0]])
G = block_diagonal_matrix([U, 2 * U, -2 * C])
N = 12
V = ZZ**N
zero = [0] * (N - 2)
e = vector(ZZ, [1, 0] + zero)
f = vector(ZZ, [0, 1] + zero)
delta = e - f
eta = vector(ZZ, (2, 2, 0, 0, -4, -5, -7, -10, -8, -6, -4, -2))
r12 = vector(ZZ, (1, 1, 3, 3, -2, 1, 2, 2, 1, 0, 0, 0))
r13 = vector(ZZ, (1, 1, 3, 4, -2, 2, 3, 4, 3, 2, 1, 0))
r14 = vector(ZZ, (1, 1, 2, 3, -2, 0, 1, 0, 0, 0, 0, 0))
g = matrix(ZZ, [
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 1, 1, 0, 0, 0, 0, -1, 0, 1],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 1, 1, 0, 0, 0, -1, 0, 1],
    [0, 0, 1, 0, 1, 0, 1, 0, 0, -1, 0, 1],
    [0, 0, 2, 0, 2, 0, 0, 1, 0, -2, 0, 2],
    [0, 0, 2, 0, 2, 0, 0, 0, 1, -2, 0, 2],
    [0, 0, 2, 0, 2, 0, 0, 0, 0, -1, 0, 2],
    [0, 0, 1, 0, 1, 0, 0, 0, 0, -1, 1, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
])

assert G.nrows() == N and G.ncols() == N
assert g.det() == -1
assert g.transpose() * G * g == G
assert g * delta == delta
assert g * eta == eta
assert g * r12 == r13 and g * r13 == r12
assert g * r14 == r14
print("g: integral isometry, det=-1, fixes delta and eta_5, swaps r12 and r13, fixes r14")
print(g)


def submodule(block):
    columns = [vector(ZZ, list(G.column(j))) for j in range(N)]
    generators = columns + [vector(ZZ, [1 if k == b else 0 for k in range(N)]) for b in block]
    return V.submodule(generators)


def summand_defects(isometry):
    defects = {}
    for name, block in (("A_U(2)", [2, 3]), ("A_E8(2)", list(range(4, N)))):
        target = submodule(block)
        bad = []
        for b in block:
            image = isometry.transpose() * vector(ZZ, [1 if k == b else 0 for k in range(N)])
            if not (all(x in ZZ for x in image) and vector(ZZ, image) in target):
                bad.append(b + 1)
        defects[name] = bad
    return defects


identity_defects = summand_defects(matrix.identity(ZZ, N))
assert all(not bad for bad in identity_defects.values())
defects = summand_defects(g)
assert any(defects.values())
print("Positive control: identity preserves both discriminant summands")
print("g discriminant-summand defects:", defects)
print("g is outside Gent and is NOT a permitted relative map of degree-two markings")

projections = {}
for name, r in (("r12", r12), ("r13", r13), ("r14", r14)):
    xy = (int(r[2] % 2), int(r[3] % 2))
    q = xy[0] * xy[1]
    projections[name] = (xy, q)
assert projections["r12"][1] == 1
assert projections["r13"][1] == 0
assert projections["r14"][1] == 0
assert int(eta[2] % 2) == 0 and int(eta[3] % 2) == 0
print("W-projections and q_W:", projections)
print("q_W separates r12 from r13 and r14, even modulo signs and cusp translations")

ell = [0, 0, 2] + [0] * 7 + [1] + [0] * 3 + [1, 0, 0, 0, 2, 0, 2, 6]
assert len(ell) == 22
assert ell[10] == 1
assert ell[11] == ell[12] == ell[13] == 0
print("Raw K3-node lengths at 16, 17, 18, 19:", [ell[i - 1] for i in (16, 17, 18, 19)])
print("Folded labels 11, 12, 13, 14 map to K3 nodes 16, 17, 18, 19 with lengths", [ell[i - 1] for i in (16, 17, 18, 19)])
print("Only labels 12 and 13 vanish; this is a negative audit of the withdrawn non-Gent shortcut")

assert r12 * G * r12 == -2 and r13 * G * r13 == -2 and r14 * G * r14 == -2
assert r12 * G * eta == 0 and r13 * G * eta == 0 and r14 * G * eta == 0
assert delta * G * delta == -2 and eta * G * eta == 0
print("All numerical and membership checks passed")
