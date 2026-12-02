"""research#663: the necessary-candidate level-two shadow, with its exact scope.

For T_Co = B(2), an isometry g congruent to identity modulo 2 has
h(g) = (g-id)/2 mod 2, and h is additive under multiplication. A root
reflection has h(s_v) = v v^t B modulo 2.

The E8 Dynkin diagram has arms of lengths 2, 4 and 1.
The candidate list below uses only T_Co(v,v) == -2 modulo 4. Its 1024
residues span dimension 56. Actual roots satisfy the sharper congruence
modulo 8: writing B=<1>+E, v=(1,x) modulo 2, they require
q_E(x)=x^2/2 == 1 modulo 2. Their 496 residues span dimension 55.
The complete proof is prop:level-two-shadow-consistent-with-both-answers
in writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group.md.

The printed sigma_U negates the hyperbolic U(2) block. It is not the
book's positive-plane epsilon. It is outside W(T_Co): it reverses
orientation on <zeta,e+f>; its shadow is also outside the actual
55-dimensional root span. Its presence in this larger candidate span
does not show that the actual root shadow admits it.

The earlier iota-not-in-W declaration and coarse-space splitting argument
were false. thm:coble-block-sign-in-w proves integral membership of
iota=-id_T, delta_E8 and epsilon'; cor:coble-rel-section settles (REL).
This candidate computation supplies none of those integral membership
proofs. Its numerical candidate count and rank remain valid.

Usage: python3 computations/reports/coble_663-rel-level2-shadow.py
"""
import sympy


C = sympy.zeros(8)
for i in range(8):
    C[i, i] = 2
for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)]:
    C[i, j] = C[j, i] = -1


GT = [[0] * 11 for _ in range(11)]
GT[0][0] = 2
GT[1][2] = GT[2][1] = 2
for i in range(8):
    for j in range(8):
        GT[3 + i][3 + j] = -2 * int(C[i, j])
GB = [[GT[i][j] // 2 for j in range(11)] for i in range(11)]

def bits(x):
    return [(x >> i) & 1 for i in range(11)]

def quad(G, x):
    t = bits(x)
    return sum(t[i] * G[i][j] * t[j] for i in range(11) for j in range(11))

print("T_Co det:", sympy.Matrix(GT).det(), " B det:", sympy.Matrix(GB).det())

cands = [v for v in range(2048) if quad(GT, v) % 4 == (-2) % 4]
print("classes whose beta-square is -2 mod 4:", len(cands))

def h_of(v):
    vb = bits(v)
    gv = [sum(GB[a][c] * vb[c] for c in range(11)) % 2 for a in range(11)]
    return tuple((vb[a] * gv[c]) % 2 for a in range(11) for c in range(11))

def span_basis(vecs):
    basis = {}
    for v in vecs:
        cur = list(v)
        while any(cur):
            piv = next(i for i, x in enumerate(cur) if x)
            if piv in basis:
                cur = [x ^ y for x, y in zip(cur, basis[piv])]
            else:
                basis[piv] = cur
                break
    return basis

def in_span(vec, basis):
    cur = list(vec)
    while any(cur):
        piv = next(i for i, x in enumerate(cur) if x)
        if piv not in basis:
            return False
        cur = [x ^ y for x, y in zip(cur, basis[piv])]
    return True

Basis = span_basis(h_of(v) for v in cands)
print("dimension of the necessary candidate shadow span:", len(Basis))

def proj(coords):
    m = [[0] * 11 for _ in range(11)]
    for c in coords:
        m[c][c] = 1
    return tuple(m[a][c] for a in range(11) for c in range(11))

g = (1 << 0) | (1 << 3)
print("control, zeta + alpha_1: beta-square =", quad(GT, g), "(want -2), in span:",
      in_span(h_of(g), Basis))

for name, m in [
    ("h(iota) = identity", proj(range(11))),
    ("h(sigma_U), minus identity on U(2)", proj([1, 2])),
    ("h(epsilon_prime), minus identity on <2> + U(2)", proj([0, 1, 2])),
    ("h(delta_E8)", proj(range(3, 11))),
]:
    print(f"  {name}: in necessary candidate span? {in_span(m, Basis)}")
print()
print("This is the 56-dimensional necessary candidate span, not the actual root shadow.")
print("The actual root shadow has dimension 55 and excludes h(sigma_U).")
print("Integral membership of iota, epsilon_prime and delta_E8, and (REL), are proved")
print("in thm:coble-block-sign-in-w and cor:coble-rel-section; this run is a finite candidate calculation.")
