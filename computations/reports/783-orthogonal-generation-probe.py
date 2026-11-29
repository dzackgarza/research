"""Exact checks for research#783's binary orthogonal-group constructions."""
from sympy import Matrix, S, integer_nthroot


def check_pell_automorph(a, b, c, t, u):
    gram = Matrix([[2 * a, b], [b, 2 * c]])
    automorph = Matrix([[S(t - b * u) / 2, -c * u],
                        [a * u, S(t + b * u) / 2]])
    assert automorph.det() == 1
    assert automorph.T * gram * automorph == gram
    assert t * t - (b * b - 4 * a * c) * u * u == 4
    return automorph


for coefficients in [(1, 1, -1, 3, 1), (1, 0, -2, 6, 2),
                     (2, 0, -1, 6, 2), (1, 2, -2, 4, 1),
                     (2, 2, -1, 4, 1)]:
    matrix = check_pell_automorph(*coefficients)
    print(coefficients[:3], "Pell", coefficients[3:], "matrix", matrix.tolist())

for discriminant, expected in [(5, (3, 1)), (8, (6, 2)), (12, (4, 1))]:
    _, already_square = integer_nthroot(discriminant, 2)
    assert not already_square
    u = 1
    while True:
        radicand = discriminant * u * u + 4
        t, exact = integer_nthroot(radicand, 2)
        if exact:
            assert (t, u) == expected
            print("minimal positive Pell second coordinate", discriminant, (t, u))
            break
        u += 1

# A non-primitive Gram form is normalized before applying the Pell formula.
nonprimitive = Matrix([[4, 2], [2, -4]])
normalized = nonprimitive / 2
assert normalized == Matrix([[2, 1], [1, -2]])
assert check_pell_automorph(1, 1, -1, 3, 1).T * normalized * check_pell_automorph(1, 1, -1, 3, 1) == normalized
print("content-two form normalized before applying the primitive Pell formula")

# An explicit improper automorphism of x^2 + xy - y^2.
gram = Matrix([[2, 1], [1, -2]])
improper = Matrix([[1, 1], [0, -1]])
assert improper.det() == -1
assert improper.T * gram * improper == gram
print("improper automorphism", improper.tolist())

# The four factor-permutation candidates for q(x,y) = xy.
gram = Matrix([[0, 1], [1, 0]])
swap = Matrix([[0, 1], [1, 0]])
for matrix in [Matrix.eye(2), -Matrix.eye(2), swap, -swap]:
    assert matrix.T * gram * matrix == gram
print("square-discriminant factor candidates: all four preserve q(x,y)=xy")
print("ALL EXACT CHECKS PASSED")
