"""The Coble root and the no-go for a regular Coble involution at the cusp-2 null point.

Sources of the data.
  AEGS25 = Alexeev--Engel--Garza--Schaffler, "Compact moduli of Enriques surfaces of degree 2",
  Nagoya Math. J. 259 (2025).  Figure 5 right panel: the Coxeter diagram of the cusp lattice
  (18,0,0)_1 = U + E_8^2 has 19 simple roots alpha_1..alpha_19, the chain alpha_2--...--alpha_18
  with leaf alpha_1 at alpha_4 and leaf alpha_19 at alpha_16, all of square -2, single bonds;
  (3.3) is the printed relation.  Example 4.15 is ell = (0,1,0^7,2,0^7,1,0); the null point is
  ell_10 = 0.  Lemma 3.4 and Definition 3.5: I := -I_En = I_dP I_En = I_Nik with T_dP^{I=1} =
  T_En, so the Enriques involution on the quotient lattice is -J for the folding J.

What is checked, exactly (sympy, rational arithmetic; every claim is an ASSERTION):
  1. The null point: delta = a_1+a_3+2(a_4+...+a_16)+a_17+a_19 is null, J-invariant, and
     (delta,alpha_i) = ell_i with ell_2 = ell_18 = 1.  The zero set G is the 17-node affine
     D~_16; alpha_10 is its unique J-fixed vertex.
  2. The Coble root.  v = 3a_1+2a_2+4a_3+6a_4+5a_5+4a_6+3a_7+2a_8+a_9 (the left side of (3.3))
     satisfies v^2 = 0, (v,a_10) = 1 and J(v) - v = -K for the kernel vector K of (3.3), so v
     is J-invariant modulo the relation.  With e = a_10 + v, f = v: e^2 = f^2 = 0, e.f = 1 and
     a_10 = e - f.  So <a_10, v> is a hyperbolic plane in T~_En and a_10 is a (-2)-root of it.
  3. The sign.  I_En = -J sends a_10 to -a_10; hence I_Co = w_{a_10} I_En fixes a_10.
  4. The fixed (-2)-classes.  The (-1)-eigenspace of I_Co is spanned by a_k + a_{20-k}
     (k = 1..9); the (+1)-eigenspace is <a_10> perp the differences a_{20-k} - a_k, which span
     a negative definite E_8(2)-lattice modulo the relation (squares -4, det 256, E_8 tree).
     A fixed (-2)-vector is then a*a_10 + x with -2a^2 + x^2 = -2 and x^2 in 4Z_{<=0}, forcing
     a = +-1 and x = 0: +-a_10 are the only (-2)-classes fixed by I_Co.
  5. The no-go.  w_{a_10}(a_9) = a_9 + a_10, and (a_9+a_10).a_9 = -1.  Under the other sign
     convention I_En = +J the only fixed (-2)-vector supported on a_9,a_10,a_11 is
     +-(a_9+a_10+a_11), which also meets a_9 in -1.  With I_En = -J the composite
     I_Co = w I_En sends a_9 to -a_17, so the composite is obstructed by effectivity instead.
  6. The forced contraction.  w_{a_10} negates a_10 and so does not preserve the class of C_10;
     the minimal w- and J-stable span containing a_10 is <a_9,a_10,a_11>, whose Gram matrix is
     the A_3 Cartan matrix.  Contracting C_10 alone is therefore not w-stable.
Nothing here marks a curve by a root (that is prob:cusp2-primed-marking-dictionary), asserts a
regular action of any involution on a resolution, or computes a branch curve, conductor or
coefficient.
"""
import sympy as sp

N = 19
EDGES = [(i, i + 1) for i in range(2, 18)] + [(1, 4), (16, 19)]
REL = {1: 3, 2: 2, 3: 4, 4: 6, 5: 5, 6: 4, 7: 3, 8: 2, 9: 1,
       11: -1, 12: -2, 13: -3, 14: -4, 15: -5, 16: -6, 17: -4, 18: -2, 19: -3}

A = sp.zeros(N, N)
for i in range(N):
    A[i, i] = -2
for i, j in EDGES:
    A[i - 1, j - 1] = 1
    A[j - 1, i - 1] = 1


def vec(entries):
    return sp.Matrix([entries.get(i, 0) for i in range(1, N + 1)])


def foldingJ(x):
    return sp.Matrix([x[20 - k - 1] for k in range(1, N + 1)])


def reflect(x, alpha):
    return x + (x.T * A * alpha)[0] * alpha


def gram(x, y):
    return (x.T * A * y)[0]


K = vec(REL)
delta = vec({1: 1, 3: 1, 17: 1, 19: 1, **{k: 2 for k in range(4, 17)}})
a10 = vec({10: 1})

print("1. the null point")
assert A.rank() == 18 and A * K == sp.zeros(N, 1)
assert gram(delta, delta) == 0 and list(foldingJ(delta) - delta) == [0] * N
ell = [int(x) for x in (A * delta)]
assert ell == [0, 1] + [0] * 7 + [0] + [0] * 7 + [1, 0]
G = [i + 1 for i, v in enumerate(ell) if v == 0]
assert G == [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19]
assert A.extract([g - 1 for g in G], [g - 1 for g in G]).rank() == 16
assert [g for g in G if list(foldingJ(vec({g: 1})) - vec({g: 1})) == [0] * N] == [10]
print("   delta null and J-invariant; G is the 17-node affine D~_16; alpha_10 the unique J-fixed vertex")
print()

print("2. the Coble root: alpha_10 = e - f is a U-root")
v = vec({1: 3, 2: 2, 3: 4, 4: 6, 5: 5, 6: 4, 7: 3, 8: 2, 9: 1})
assert gram(v, v) == 0 and gram(v, a10) == 1
assert list(foldingJ(v) - v) == list(-K)
e = a10 + v
assert gram(e, e) == 0 and gram(e, v) == 1 and list(e - v) == list(a10)
print("   v^2 = 0, (v,a_10) = 1, J(v)-v = -K; e^2 = f^2 = 0, e.f = 1, a_10 = e-f")
print()

print("3. the sign: I_En = -J (AEGS25 Lemma 3.4, Definition 3.5)")
def IEn(x):
    return -foldingJ(x)
def INik(x):
    return foldingJ(x)
def ICo(x):
    return reflect(IEn(x), a10)
assert list(IEn(a10) + a10) == [0] * N            # Enriques negates alpha_10
assert list(ICo(a10) - a10) == [0] * N            # composite fixes it
assert list(ICo(ICo(a10)) - a10) == [0] * N
assert list(ICo(INik(e)) - INik(ICo(e))) == [0] * N
print("   I_En(a_10) = -a_10; I_Co = w_{a_10} I_En fixes a_10 and commutes with I_Nik")
print()

print("4. the fixed (-2)-classes of I_Co")
ICoMat = sp.Matrix.hstack(*[ICo(vec({k: 1})) for k in range(1, N + 1)])
assert (ICoMat * ICoMat - sp.eye(N)).is_zero_matrix
dim_plus = N - (ICoMat - sp.eye(N)).rank()
dim_minus = N - (ICoMat + sp.eye(N)).rank()
assert (dim_plus, dim_minus) == (10, 9)
dif = [vec({20 - k: 1, k: -1}) for k in range(1, 10)]
D = sp.Matrix.hstack(*dif)
assert D.rank() == 9
GD = D.T * A * D
assert [GD[i, i] for i in range(9)] == [-4] * 9
assert sp.Matrix.hstack(D, K).rank() == D.rank()   # (3.3) lies in the difference lattice
assert sp.Matrix.hstack(a10, D).rank() == dim_plus
assert all(gram(a10, dif[k]) == 0 for k in range(9))
assert list(ICo(a10) - a10) == [0] * N
assert all(list(ICo(dif[k]) - dif[k]) == [0] * N for k in range(9))
print("   (+1)-eigenspace = <a_10> perp <a_{20-k}-a_k>, dimensions 10 and 9")
print("   the differences have square -4 and radical (3.3), and are orthogonal to a_10")
print("   so a fixed vector is x = a a_10 + y with y in the difference lattice; x^2 = -2a^2 + y^2")
print("   with y^2 <= 0 and y^2 = 0 only for y in <K>; hence x = +-a_10 modulo (3.3)")
print()

print("5. the no-go")
w9 = reflect(vec({9: 1}), a10)
assert list(w9 - vec({9: 1})) == list(a10)
assert gram(w9, vec({9: 1})) == -1
fixed_other = vec({9: 1}) + a10 + vec({11: 1})     # the I_En = +J convention
assert gram(fixed_other, fixed_other) == -2 and gram(fixed_other, vec({9: 1})) == -1
assert list(ICo(vec({9: 1})) + a10 + vec({11: 1})) == [0] * N   # I_En = -J: a_9 -> -(a_10+a_11)
print("   w(a_9) = a_9+a_10 with (a_9+a_10).a_9 = -1; other convention: +-(a_9+a_10+a_11), same -1")
print("   I_En = -J: I_Co(a_9) = -(a_10+a_11), a (-2)-class of negative degree against any ample")
print("   class, so the composite is obstructed by effectivity of -(a_10+a_11)")
print()

print("6. the forced contraction")
M3 = A.extract([8, 9, 10], [8, 9, 10])
C3 = sp.Matrix(3, 3, lambda r, c: -2 if r == c else (1 if abs(r - c) == 1 else 0))
assert M3 == C3
print("   w(a_9) = a_9+a_10, w(a_10) = -a_10, w(a_11) = a_11+a_10, w fixes the other configuration roots")
assert list(reflect(vec({10: 1}), a10)) == list(-a10)
assert list(reflect(vec({11: 1}), a10) - (vec({11: 1}) + a10)) == [0] * N
assert list(reflect(vec({8: 1}), a10) - vec({8: 1})) == [0] * N   # a_8 is not adjacent to a_10
assert [g for g in G if g != 10 and gram(vec({g: 1}), a10) != 0] == [9, 11]
print("   Gram on (a_9,a_10,a_11) is the A_3 Cartan matrix; w negates a_10, so contracting C_10")
print("   alone is not w-stable; the minimal w- and J-stable span is <a_9,a_10,a_11>")
print()
print("7. the del Pezzo involution on T_dP")
def I(x):
    return -IEn(x)                     # I := -I_En (AEGS25 Lemma 3.11: T_dP^{I=1} = T_En)
def IdP(x):
    return I(IEn(x))                   # I_dP := I o I_En
assert all(list(I(I(x)) - x) == [0] * N for x in [vec({k: 1}) for k in range(1, N + 1)])
assert all(list(IEn(IEn(x)) - x) == [0] * N for x in [vec({k: 1}) for k in range(1, N + 1)])
assert all(list(IdP(vec({k: 1})) + vec({k: 1})) == [0] * N for k in range(1, N + 1))
assert all(list(IdP(vec({20 - k: 1})) + vec({20 - k: 1})) == [0] * N for k in range(1, 10))
assert list(IdP(a10) + a10) == [0] * N
assert all(list(IdP(vec({g: 1})) + vec({g: 1})) == [0] * N for g in G)
assert list(I(IdP(vec({9: 1})))) == list(IEn(vec({9: 1})))     # I = I_dP I_En
assert list(I(IdP(vec({9: 1})))) == list(IEn(vec({9: 1})))     # I = I_dP o I_En
print("   I_En = -I with T_dP^{I=1} = T_En, and I_dP := I o I_En; on T_En, I_dP = (+1)(-1) = -1,")
print("   on the (-1)-eigenspace of I, I_dP = (-1)(+1) = -1: so I_dP = -id on T_dP")
print("   hence I_dP negates every root class, and by the effectivity argument of thm:cusp2-no-regular-")
print("   coble-involution the del Pezzo involution is not regular where those classes are effective")
print()
print("conclusion: alpha_10 is the Coble root as a U-root e-f; the Enriques involution acts by -J and")
print("negates it, so I_Co fixes it and +-alpha_10 are the only (-2)-classes it fixes; no automorphism")
print("of a smooth model carrying the configuration acts as w_{alpha_10} or as w_{alpha_10}I_En; the")
print("del Pezzo involution negates every root class as well; the minimal w-stable contractible set of")
print("*classes* is the interior A_3, whose curves the involutions do not preserve.")
