from fractions import Fraction
import sympy as sp

# A15 chain, centrally indexed: -7,-6,...,-1 (C1,C4,...,C9), 0 (C10),
# +1,...,+7 (C11,...,C19). R1 is zero on all fifteen curves.
N = 15
G = sp.zeros(N)
for i in range(N):
    G[i, i] = -2
    if i:
        G[i, i-1] = G[i-1, i] = 1

# q = C0 + sum weights*C_r, so R0=R1-C0 and L=R1-q.
# Coordinates in R1 are 0 on roots, hence L|roots = -G*q.
q0 = sp.zeros(N, 1); q0[7] = 1
print('R0 degrees:', list(-G*q0))
assert list(-G*q0) == [0]*6 + [-1, 2, -1] + [0]*6

for k in range(1, 8):
    q = q0.copy()
    for r in range(1, k+1):
        w = sp.Rational(k+1-r, k+1)
        q[7-r] += w
        q[7+r] += w
    deg = list(-G*q)
    print(f'k={k}: weights near center={[sp.Rational(k+1-r,k+1) for r in range(1,k+1)]}')
    print('  degrees:', deg)
    assert deg[7] == sp.Rational(2,k+1)
    for r in range(1,k+1):
        assert deg[7-r] == deg[7+r] == 0
    if k < 7:
        assert deg[7-k-1] == deg[7+k+1] == sp.Rational(-1,k+1)
    for j in range(7-k, 7+k+1):
        if j != 7:
            assert deg[j] == 0

# Local identities only: component restriction is not the global smooth-cover volume.
# Do not identify these degrees/squares with the total stable-family log volumes.
assert (q0.T*G*q0)[0] == -2
print('R0^2 =', 16+(q0.T*G*q0)[0])
q7 = q0.copy()
for r in range(1,8):
    w = sp.Rational(8-r,8)
    q7[7-r] += w; q7[7+r] += w
print('final vector q:', list(q7))
print('final degrees:', list(-G*q7))
print('local square correction q^2:', sp.expand((q7.T*G*q7)[0]))
print('A15 determinant:', G.det())
assert G.det() == -16
print('PASS: exact seven-side-chain recursion, middle degree 1/4; no global-volume claim')

# Direct-group contraction-kernel test. Index 6=E7=alpha9, 7=E8=alpha10,
# 8=E9=alpha11 in zero-based coordinates.
E = sp.eye(15)
w_alpha9 = E[:,6] + E[:,7]
w_alpha10 = -E[:,7]
side_span = sp.Matrix.hstack(*[E[:,i] for i in range(15) if i != 7])
# The quotient by the side-root span keeps E8 nonzero. After pushforward,
# w(alpha9)=E7+E8 maps to the retained E8 class, not to zero.
assert w_alpha9[6] == 1 and w_alpha9[7] == 1
print('reflection image of side root alpha9:', list(w_alpha9))
print('retained central class is nonzero: polarization degree', (-G*q7)[7])
# Standard composite: alpha9 -> -(alpha10+alpha11), again nonzero after quotient.
icom_alpha9 = -(E[:,7]+E[:,8])
assert icom_alpha9[7] == -1
print('standard prescribed composite on alpha9:', list(icom_alpha9))
print('alternative prescribed composite on central alpha10:', list(w_alpha10))
print('PASS: side contraction kernel is not preserved; alternative negates retained effective class')
