"""Exact cusp-five chamber data for the reverse marked-root comparison.

The root vectors are Sterk's cusp-five roots in the basis used by
coble_759-cusp5-discriminant-and-orientation.py (Sterk (4.3.9), Fig. 12).
The Type II direction is the primitive radical of the maximal parabolic
subdiagram {1,2,3,4,6,7,10,11,12}.  Its nonzero affine coefficient list is
therefore explicit: it is r_1+r_2+r_3+r_4+r_10+r_11+r_12.

Run: /opt/math/bin/python computations/reports/coble_650-cusp-five-converse.py
"""
from sage.all import ZZ, matrix, vector, block_diagonal_matrix, CartanMatrix, identity_matrix

C = CartanMatrix(["E", 8])
U = matrix(ZZ, [[0, 1], [1, 0]])
G = block_diagonal_matrix([U, 2 * U, -2 * C])
e, f, ep, fp, *a = identity_matrix(ZZ, 12).columns()
A = matrix(ZZ, a).transpose()
abar = (-A * C.inverse()).columns()
delta = e - f
eta = 2 * e + 2 * f + abar[0]
et, ft = e + ep + fp - a[0], f + ep + fp - a[0]
at = [ep - fp, a[1], fp + a[2]] + a[3:]
B = matrix(ZZ, at).transpose()
abart = (2 * B * (B.transpose() * G * B).inverse()).columns()
R = [
    at[1], at[3], at[4], at[5], at[6], at[7], at[0], abart[7],
    2 * et - at[0], 2 * et + abart[1] - abart[2], ft - et,
    et + ft + abart[5] - abart[2], et + ft + abart[0] + abart[7] - abart[2],
    et + ft + at[2],
]
ip = lambda x, y: x * G * y

assert R[10] == -delta
assert R[11] == vector(ZZ, [1, 1, 3, 3, -2, 1, 2, 2, 1, 0, 0, 0])
assert all(ip(r, eta) == 0 for r in R)

# The Type II radical and its maximal parabolic diagram.
lambda_II = R[0] + R[1] + R[2] + R[3] + R[9] + R[10] + R[11]
parabolic = (0, 1, 2, 3, 5, 6, 9, 10, 11)
coefficients = (1, 1, 1, 1, 0, 0, 1, 1, 1)
labels = tuple(i + 1 for i in parabolic)
assert lambda_II == vector(ZZ, [2, 2, 7, 7, -4, 4, 6, 8, 6, 4, 2, 1])
assert lambda_II == sum((c * R[i] for c, i in zip(coefficients, parabolic)), vector(ZZ, 12))
assert ip(lambda_II, lambda_II) == 0
assert ip(lambda_II, eta) == 0
assert ip(lambda_II, delta) == 0
assert ip(lambda_II, R[11]) == 0

H = matrix(ZZ, [[ip(R[i], R[j]) for j in parabolic] for i in parabolic])
assert H.rank() == 8
assert H.right_kernel_matrix(ZZ).nrows() == 1
assert vector(ZZ, coefficients) in H.right_kernel()
# Delete a vertex with nonzero radical coefficient.  The remaining form is
# negative definite, certified by Sylvester's criterion on its negative.
rest = parabolic[1:]
Hdef = matrix(ZZ, [[ip(R[i], R[j]) for j in rest] for i in rest])
assert all((-Hdef).submatrix(0, 0, k, k).det() > 0 for k in range(1, 9))

# Verify that no component of this parabolic is wholly irrelevant.  The
# irrelevant cusp-five labels are 8,...,14; labels 6 and 7 are relevant.
def components(vertices):
    remaining = set(vertices)
    result = []
    while remaining:
        seed = remaining.pop()
        component = {seed}
        stack = [seed]
        while stack:
            i = stack.pop()
            linked = {j for j, k in enumerate(parabolic) if k not in component and ip(R[k], R[i]) != 0}
            new = {parabolic[j] for j in linked} & remaining
            remaining -= new
            component |= new
            stack.extend(new)
        result.append(component)
    return result

parabolic_components = components(parabolic)
assert all(any(i + 1 not in set(range(8, 15)) for i in component) for component in parabolic_components)

lambda_II_pairings = [ip(lambda_II, r) for r in R]
assert lambda_II_pairings == [0, 0, 0, 0, 2, 0, 0, 2, 4, 0, 0, 0, 0, 2]

# A Type III direction with exactly the same two vanishing wall labels 11,12.
lambda_III = vector(ZZ, [24, 24, 45, 47, -48, -6, 0, -10, -12, -12, -10, -6])
lambda_III_pairings = [ip(lambda_III, r) for r in R]
assert ip(lambda_III, lambda_III) == 172
assert ip(lambda_III, eta) == 0
assert ip(lambda_III, delta) == 0
assert ip(lambda_III, R[11]) == 0
assert lambda_III_pairings == [4, 4, 4, 4, 4, 4, 4, 4, 28, 4, 0, 0, 6, 6]
assert ip(lambda_II, lambda_III) == 20

print("cusp-five roots: r_11 = -delta; r_12 is the retained extra decoration")
print("Type II parabolic labels:", labels)
print("Type II connected components:", [sorted(i + 1 for i in c) for c in parabolic_components])
print("Type II radical coefficients:", coefficients)
print("lambda_II =", list(lambda_II), "square", ip(lambda_II, lambda_II))
print("lambda_II pairings with r_1,...,r_14:", lambda_II_pairings)
print("lambda_III =", list(lambda_III), "square", ip(lambda_III, lambda_III))
print("lambda_III pairings with r_1,...,r_14:", lambda_III_pairings)
print("common wall conditions: delta-perp and r_12-perp; eta_5-perp")
print("mutual pairing (lambda_II, lambda_III) =", ip(lambda_II, lambda_III))
print("the Type II parabolic survives the irrelevant-component deletion rule")
