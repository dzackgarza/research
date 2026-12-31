import sympy as sp

# Exact first-three-hyperbolic-plane part of the standard model U^3 + E8^2.
# Indices 0..5 are e_0,...,e_5; indices 6..21 play no role in these roots.
n = 22
G = sp.zeros(n)
for a, b in ((0, 1), (2, 3), (4, 5)):
    G[a, b] = G[b, a] = 1

Theta = sp.zeros(n)
Theta[0, 1] = Theta[1, 0] = 1
for a, b in ((2, 4), (3, 5)):
    Theta[a, b] = Theta[b, a] = -1
for k in range(8):
    a, b = 6 + k, 14 + k
    Theta[a, b] = Theta[b, a] = -1
I_Co = -Theta

def e(i):
    v = sp.zeros(n, 1)
    v[i] = 1
    return v

def pair(v, w):
    return (v.T * G * w)[0]

def sq(v):
    return pair(v, v)

alpha_ex = e(0) - e(1)
alpha10 = e(3) - e(2)          # w_9, in W
alpha10_other = e(5) - e(4)   # w'_9, in W'
H = e(2) + e(3) + e(4) + e(5)

assert Theta**2 == sp.eye(n)
assert (Theta.T * G * Theta) == G
assert I_Co * alpha_ex == alpha_ex
assert I_Co * alpha10 == alpha10_other
assert I_Co * alpha10_other == alpha10
assert I_Co * alpha10 != alpha10
assert sq(alpha_ex) == sq(alpha10) == sq(alpha10_other) == -2
assert pair(alpha_ex, alpha10) == 0
assert pair(alpha10, alpha10_other) == 0
assert pair(H, alpha_ex) == pair(H, alpha10) == 0
assert sq(alpha10 + alpha10_other) == -4
assert sq(alpha10 - alpha10_other) == -4
assert I_Co * (alpha10 + alpha10_other) == alpha10 + alpha10_other
assert I_Co * (alpha10 - alpha10_other) == -(alpha10 - alpha10_other)

print('theta^2 = 1 and theta preserves U^3: PASS')
print('alpha_ex = e0-e1 is I_Co-fixed: PASS')
print('alpha10 = w9 = e3-e2 maps to w9prime = e5-e4, not itself: PASS')
print('alpha_ex and alpha10 are distinct orthogonal (-2)-classes: PASS')
print('(w9 +/- w9prime)^2 = -4, so symmetrization gives no (-2)-root: PASS')
print('Old-order empty-fibre model: U=A^2, P=D(x), C=V(x), P_eta=empty.')
print('Postselection model: choose eta_C in D(x), then P_eta is nonempty.')
