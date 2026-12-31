"""Exact arithmetic for the explicit Target-B wall in proof.md (plain Python)."""
import math
import sympy as sp

G = sp.Matrix([[0, 2], [2, 0]])  # U(2), e.f = 2
e = sp.Matrix([1, 0])
f = sp.Matrix([0, 1])
H = e + f
s = e - f
e2, f2 = sp.Matrix([1, 0]), sp.Matrix([0, 1])
t = e2 - f2
ip = lambda x, y: int((x.T * G * y)[0])

assert H == sp.Matrix([1, 1])
assert ip(H, H) == 4
assert ip(s, s) == -4
assert ip(t, t) == -4
assert ip(H, s) == 0
# alpha is an orthogonal (-2)-summand, hence alpha.r = 0.
# r = (s+t)/2 uses orthogonal S/T copies, so r^2 = (s^2+t^2)/4.
r2 = sp.Rational(ip(s, s) + ip(t, t), 4)
assert r2 == -2
# A = 2H-alpha: A.r = H.s = 0 (the factor 2 cancels the 1/2).
Ar = ip(H, s)
assert Ar == 0
# Mod 2U(2), e'+f' and e'-f' have the same half-class.
assert all(int(x) % 2 == 0 for x in ((e2 + f2) - (e2 - f2)))
q_values = {
    "[e'/2]": sp.Rational(ip(e2, e2), 4),
    "[f'/2]": sp.Rational(ip(f2, f2), 4),
    "[(e'+f')/2]": sp.Rational(ip(e2 + f2, e2 + f2), 4),
    "[(e'-f')/2]": sp.Rational(ip(e2 - f2, e2 - f2), 4),
}
# t is primitive in a basis of a direct summand.
assert math.gcd(*(abs(int(x)) for x in t)) == 1

print("U(2) Gram:", G.tolist())
print("H^2 =", ip(H, H), "; H.s =", ip(H, s))
print("s^2 =", ip(s, s), "; t^2 =", ip(t, t))
print("r^2 =", r2, "; A.r =", Ar)
print("discriminant q numerators (mod 2Z):", q_values)
print("(e'+f')-(e'-f') =", list((e2 + f2) - (e2 - f2)), "belongs to 2U(2)")
print("t primitive: True")
print("All exact assertions passed.")
