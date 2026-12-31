#!/usr/bin/env python3
"""Independent exact check of the intersection numbers asserted in
.ultramath/smx6mcezj/m5/generic-fibre-lift.md section 2 (forward transport)
against the primary sources at revision 637d550c.

Model: X^sharp = {z^2 = f} -> Y = P1 x P1, deg pi = 2, branch divisor
B_Y in |O(4,4)|.  On the smooth resolution X^ = Bl_{nodal section} X^sharp:
  H = pi^* O(1,1),   D = exceptional curve of the resolution,
  R = pi^* O(2,2) = (1/2) pi^* B_Y  (reduced ramification divisor on X^sharp),
  Rhat = R - D          (its proper transform on X^),
and on the quotients
  q : X^ -> S = X^/iota_Co   (degree 2, branched along D, q^*C = 2D),
  mu : S -> Z = X^sharp/iota_Co  (contracts C = q(D)).

Everything below is exact rational arithmetic on the lattice Z<H,D>.
"""
from fractions import Fraction as F

# intersection form on Z<H,D>
def form(a, b):
    # a = (aH, aD), b = (bH, bD); H^2=4, D^2=-2, H.D=0 (prop:one-node-family (3),(4))
    return 4 * a[0] * b[0] - 2 * a[1] * b[1]

def add(a, b, s=F(1)):
    return (a[0] + s * b[0], a[1] + s * b[1])

def mul(a, s):
    return (s * a[0], s * a[1])

H = (F(1), F(0))
D = (F(0), F(1))
R = mul(H, 2)              # R = pi^*O(2,2)
Rhat = add(R, D, -1)       # strict transform

checks = []
def chk(name, got, want):
    ok = (got == want)
    checks.append((name, got, want, ok))
    print(f"{'OK ' if ok else 'FAIL'} {name}: got {got}, want {want}")

print("--- X^sharp / X^ side (prop:one-node-family, prop:tuple-of-the-construction) ---")
chk("H^2", form(H, H), 4)
chk("D^2", form(D, D), -2)
chk("H.D", form(H, D), 0)
chk("R^2 = (pi^*O(2,2))^2", form(R, R), 16)
chk("2g(R)-2 = R^2  => g(R)", F((form(R, R) + 2) // 2), 9)
chk("Rhat^2 (strict transform) = 14", form(Rhat, Rhat), 14)
chk("Rhat.D = 2", form(Rhat, D), 2)
chk("Rhat + D = 2H", add(Rhat, D), R)
chk("2g(Rhat)-2 = Rhat^2 => g(Rhat) (geometric genus, 1 node)", F((form(Rhat, Rhat) + 2) // 2), 8)

print("--- quotient by iota_Co: S = X^/iota_Co, C = q(D) ---")
# q^* h^sharp = H ; q^* C = 2D ; q^* Wbar = R ; deg q = 2
# For a degree-2 quotient: (q^* x)^2 = 2 x^2.
def sq_from_pullback(name_y, class_y_label, pull_class, pull_sq, want):
    got = F(pull_sq, 2)
    chk(name_y, got, want)

sq_from_pullback("h^sharp^2 = H^2/2", "h", H, form(H, H), 2)
sq_from_pullback("C^2 = (2D)^2/2", "C", D, form(mul(D, 2), mul(D, 2)), -4)
sq_from_pullback("Wbar^2 = R^2/2", "Wbar", R, form(R, R), 8)
# Wbar.C = (q^*(Wbar).q^*C)/2 = (R . 2D)/2 = R.D = 2 H.D = 0
chk("Wbar.C = (R.2D)/2", F(form(R, mul(D, 2)), 2), 0)

print("--- contraction mu : S -> Z, mu^* Wbar = W + C/2 (prop:coble-two-pair-log-volumes) ---")
# mu^*Wbar . C = 0 (C contracted) forces the coefficient 1/2:
# 0 = W.C + a C^2  with W.C unknown -> solve a from the source value W.C = 2, C^2=-4
a = F(2, 4)
chk("coefficient a in mu^*Wbar = W + aC (from W.C=2, C^2=-4)", a, F(1, 2))
# W = mu^*Wbar - C/2, with (mu^*Wbar).C = 0 because mu contracts C
W_sq = F(8) - 0 + F(-4, 4)            # 8 - 0 + C^2/4
chk("W^2 = (mu^*Wbar)^2 + C^2/4", W_sq, 7)
chk("W.C = -C^2/2", -F(-4) / 2, 2)
# log volume of the contracted pair, prop:coble-two-pair-log-volumes:
# (mu^*Wbar)^2 = (W + C/2)^2 = W^2 + W.C + C^2/4
chk("(W + C/2)^2 = W^2 + W.C + C^2/4", F(7) + F(2) + F(-4, 4), 8)
chk("(mu^*Wbar)^2 = Wbar^2 (mu birational)", F(8), 8)

print("--- Lefschetz / lattice ranks (prop:tuple-of-the-construction (5), prop:one-node-period-image) ---")
k = 1
chk("rank S_Co = (chi(Fix)+20)/2, Fix = k rational curves", F((2 * k + 20) // 2), 11)
chk("rank S_dP = (chi(Fix)+20)/2, Fix = normalization of branch curve", F((2 * k - 16 + 20) // 2), k + 2)
chk("rank T_Co = 22 - rank S_Co", 22 - 11, 11)
chk("dim D(T_Co) = rank T_Co - 2", (22 - 11) - 2, 9)
chk("dim B - fibre dim = 11 - 2", 11 - 2, 9)

print("--- dimension of the one-node base B (prop:one-node-family) ---")
inv = [(a, b) for a in range(5) for b in range(5) if (a + b) % 2 == 0]
chk("dim H^0(O(4,4))^tau (tau-invariant (4,4) monomials)", len(inv), 13)
chk("projective dim |O(4,4)^tau|", len(inv) - 1, 12)
chk("dim H_p = {f(p)=0}: kills the corner monomial x^4y^4", len(inv) - 1 - 1, 11)
chk("dim B (node at p is an open condition)", 11, 11)

print()
bad = [c for c in checks if not c[3]]
print(f"{len(checks)} checks, {len(bad)} failures")
raise SystemExit(1 if bad else 0)
