"""Exact checks for the single-rectangle stable-transfer calculation.

No bounded enumeration is used.  The two adjunction rows follow symbolically
from pa=0, E.C=C^2+2, C^2<0 and E.C>=0, hence -2 <= C^2 < 0.
"""
import sympy as sp

x, y, a, lam = sp.symbols("x y a lambda", integer=True)
print("Adjunction: 2*pa(C)-2 = C^2-E.C.")
print("H-big and H.C=0 imply C^2<0; C != E implies E.C>=0.")
print("Thus C^2-E.C <= -1.  It is even and >= -2, so it equals -2 and pa(C)=0.")
print("With E.C=C^2+2, the exact inequalities are -2 <= C^2 < 0.")
print("Integral rows (C^2,E.C):", [(-1, 1), (-2, 0)])
for row in [(-1, 1), (-2, 0)]:
    print("row", row, "adjunction value", row[0] - row[1],
          "pa", sp.expand((row[0] - row[1] + 2) / 2))

M = sp.Matrix([[-1, a], [a, -1]])
print("Two distinct invariant-swapped (-1)-curves meeting at p have intersection a>=1.")
print("Gram determinant:", sp.factor(M.det()), "; 1-a^2<=0, so not negative definite.")

print("At an isolated fixed smooth point of an involution, the tangent action is -Id.")
print("Blow-up chart (u,v) -> (u,uv), with exceptional u=0:")
print("(-u,-uv) in base coordinates lifts to (u,v) -> (-u,v); exceptional v is fixed.")

gD = sp.symbols("gD")
print("Riemann--Hurwitz genus(D):", sp.solve(sp.Eq(0, 2*(2*gD-2)+4), gD)[0])
J = 256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2)
print("Legendre modulus j(lambda) =", J)
print("Coefficient-wall restriction: H1.Gamma=0 implies H0.Gamma=-Xi.Gamma.")
print("A neighboring null curve has Xi.Gamma>0 and is H0-negative; Gamma=Xi has degree -Xi^2>0.")
print("These are sign/intersection calculations, not a stable b0 model or a base-change claim.")
