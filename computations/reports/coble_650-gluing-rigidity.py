from fractions import Fraction as Q
import sympy as sp

# The A3 chain C9-C10-C11, with R orthogonal to all three curves.
G = sp.Matrix([[-2, 1, 0], [1, -2, 1], [0, 1, -2]])
R = sp.zeros(3, 1)
C10 = sp.Matrix([0, 1, 0])
R0 = R - C10
degrees = [(R0.T * G)[0, i] for i in range(3)]
assert degrees == [-1, 2, -1]
assert sum(degrees) == 0
print("A3 Gram matrix:", G.tolist())
print("(R0.C9,R0.C10,R0.C11) =", degrees)
print("R0.(C9+C10+C11) =", sum(degrees))

# E = C/Lambda, Lambda = Z + tau Z, has these four 2-torsion classes.
torsion = [(Q(a, 2), Q(b, 2)) for a in range(2) for b in range(2)]
nonzero = [p for p in torsion if p != (Q(0), Q(0))]
assert len(torsion) == 4 and len(nonzero) == 3
assert all((2*p[0]).denominator == 1 and (2*p[1]).denominator == 1 for p in torsion)
print("E[2] representatives in (1/2 Lambda)/Lambda:", torsion)
print("nonzero translations available for the Type-II flip:", nonzero)
print("number of nonzero two-torsion translations =", len(nonzero))
