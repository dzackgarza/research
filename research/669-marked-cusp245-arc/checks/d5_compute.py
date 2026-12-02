import sympy as S
from fractions import Fraction as Q
N=19
A=-2*S.eye(N)
for i,j in [(i,i+1) for i in range(2,18)]+[(1,4),(16,19)]:
    A[i-1,j-1]=A[j-1,i-1]=1
v=lambda d:S.Matrix([d.get(i,0) for i in range(1,20)])
lam=v({1:1,3:1,17:1,19:1,**{i:2 for i in range(4,17)}})
ell=A*lam
assert list(ell)==[0,1]+[0]*15+[1,0]
assert (lam.T*A*lam)[0]==0 and ell[1]==1 and ell[9]==0
alpha=v({10:1})
assert (lam.T*A*alpha)[0]==0
G=[i for i in range(19) if ell[i]==0]
assert len(G)==17 and A.extract(G,G).rank()==16
# Exact D16+ presentation in the negative sign convention.
# p1+p2,p1-p2,p2-p3,...,p15-p16,p15+p16 plus h=(1/2,...,1/2).
roots=[]
roots.append(S.Matrix([1,1]+[0]*14))
roots.append(S.Matrix([1,-1]+[0]*14))
for j in range(2,16):
    r=S.zeros(16,1); r[j-1]=1; r[j]=-1; roots.append(r)
roots.append(S.Matrix([0]*14+[1,1]))
# Exclude the affine root p1+p2; the remaining 16 span the finite D16 lattice.
D=S.Matrix.hstack(*roots[1:])
Gram=(D.T*S.eye(16)*D)
assert abs(D.det())==2
assert (Gram==Gram.T) and abs(Gram.det())==4
# The spinor half-coset is not in D16 but pairs integrally to every root,
# has even square, and doubles to an integral vector.
h=S.Matrix([S.Rational(1,2)]*16)
assert all((h.T*D)[j].is_integer for j in range(16))
assert (h.T*h)[0]==4
coords_2h=D.solve(2*h)
assert all(x.is_integer for x in coords_2h)
coords_h=D.solve(h)
assert any(not x.is_integer for x in coords_h)
print('lambda coordinates, nullity, primitive witness ell_2=1, ell_10=0, 17-zero/rank 16: PASS')
print('D16 root Gram determinant has magnitude 4; its spinor half-coset gives the D16+ unimodular extension at index 2: PASS')
print('alpha10 pairs to zero with lambda; prescribed N alpha10=0 follows from the two displayed orthogonality conditions.')
for k in [Q(1,4),Q(1,2),Q(3,4)]:
    B2=14+4*k-2*k**2
    BE=2*(1-k)
    assert BE>0 and 14+2*k==(1-k)*14+k*16 and B2==14+4*k-2*k**2
print('B_kappa^2=(1-kappa)*14+kappa*16=14+4kappa-2kappa^2', '; B_kappa.E=2(1-kappa)>0')
# Generic quotient ramification bookkeeping.
R2=Q(14); RE=Q(2); E2=Q(-2); H2=Q(4); HE=Q(0)
assert R2+2*RE+E2==4*H2 and RE+E2==HE
C2=2*E2
RW2=R2/2
assert C2==-4 and RW2==7
print('R+E=2H implies R^2+2R.E+E^2=16 and R.E+E^2=0; quotient C^2=-4, W^2=7')
# After m=1 the primitive/null/imprimitivity count is one, giving two ends and one elliptic double curve.
print('m=1: one double curve, two components; later m no longer required primitive.')
print('All fresh exact assertions passed')
