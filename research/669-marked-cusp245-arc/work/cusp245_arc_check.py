#!/usr/bin/env python3
"""Exact integral checks for the root-compatible cusp-{2,4,5} data.
No family-existence assertion is made by this script."""
import itertools
import sympy as sp

# B with T_Co = B(2): <zeta> + U(2) + E8(2).
# Basis zeta,A,B,c1..c8. c's use the standard E8 Cartan graph.
edges=[(0,2),(1,3),(2,3),(3,4),(4,5),(5,6),(6,7)]
C=sp.zeros(8)
for i in range(8): C[i,i]=2
for i,j in edges: C[i,j]=C[j,i]=-1
G=sp.zeros(11);G[0,0]=1;G[1,2]=G[2,1]=1
G[3:,3:]=-C
GT=2*G # Gram on T_Co itself
v=lambda xs:sp.Matrix(xs)
zeta=v([1]+[0]*10);A=v([0,1]+[0]*9);B=v([0,0,1]+[0]*8)
c1=v([0,0,0,1]+[0]*7);c2=v([0,0,0,0,1]+[0]*6)
lam=2*A+B+c1+c2
delta=-2*zeta+2*A-B
w=delta-lam
Ddot=lambda x,y: int((x.T*G*y)[0])
def N_on_B(x):
    # N on T_Co: (x,lam)_T delta-(x,delta)_T lam = 2*(...) in B coords.
    return 2*(Ddot(x,lam)*delta-Ddot(x,delta)*lam)
columns=[N_on_B(v([int(i==j) for i in range(11)])) for j in range(11)]
Nmat=sp.Matrix.hstack(*columns)
assert Nmat==sp.Matrix.hstack(*[sp.Matrix(col) for col in columns])
assert all(x.is_integer for x in Nmat)
assert Nmat**2==sp.zeros(11)
# Skew-adjointness on T_Co.
assert GT*Nmat+Nmat.T*GT==sp.zeros(11)
for name,x in [('lambda',lam),('delta',delta),('delta-lambda',w)]:
    print(name,list(x),'B-square',Ddot(x,x),'T-square',2*Ddot(x,x),'gcd',sp.gcd(list(x)))
print('pairings (B): lam.delta=',Ddot(lam,delta),'lam.w=',Ddot(lam,w),'delta.w=',Ddot(delta,w))
import math
minors=[int(lam[i]*delta[j]-lam[j]*delta[i]) for i in range(11) for j in range(i+1,11)]
plane_gcd=math.gcd(*minors)
assert plane_gcd==1
print('gcd of all 2x2 plane-coordinate minors =',plane_gcd,'(primitive plane)')
print('N matrix on T_Co basis =',Nmat.tolist())
Tm=sp.eye(11)+Nmat
Thalf=sp.eye(11)+Nmat/2
assert Tm**2-2*Tm+sp.eye(11)==sp.zeros(11)
assert (Tm.T*GT*Tm-GT)==sp.zeros(11)
assert (Thalf.T*GT*Thalf-GT)==sp.zeros(11)

# Discriminant module A_T=B/2B, all 2^11 classes.
vectors=[v(bits) for bits in itertools.product(range(2),repeat=11)]
def mod2(x):return tuple(int(a)%2 for a in x)
def eichler(x,k):
    # E(delta,k) on B, k^2=0 here.
    return x-Ddot(x,k)*delta+Ddot(x,delta)*k-(Ddot(k,k)//2)*Ddot(x,delta)*delta
for name,k,T in [('N',-2*lam,Tm),('N/2',-lam,Thalf)]:
    images={}
    for x in vectors:
        y=eichler(x,k)
        assert all((y[i]-x[i]).is_integer for i in range(11))
        # T acting on B/2B is the same formula.
        images[mod2(x)]=mod2(y)
    nontrivial=sum(images[mod2(x)]!=mod2(x) for x in vectors)
    # P preserves the [zeta] block, the U block {1,2}, and E8 block {3..10}.
    def block_class(x,inds):
        return tuple(x[i] for i in inds)
    preserves=True
    for x in vectors:
        x=mod2(x)
        y=images[x]
        for inds in ([1,2],list(range(3,11))):
            other=[i for i in range(11) if i not in inds]
            # A class belongs to this coordinate block exactly when its other coordinates vanish.
            inside=not any(x[i] for i in other)
            if inside and any(y[i] for i in other): preserves=False
    print(name,'discriminant moved classes',nontrivial,'discriminant-block preservation',preserves)
assert all(mod2(eichler(x,-2*lam))==mod2(x) for x in vectors)
print('delta/2 parity coordinates',mod2(delta),'nonzero support is U(2) block:',mod2(delta)[1:3])
assert mod2(delta)==(0,0,1)+(0,)*8

# Full K3 standard basis Gram and the unique gluing vector w9=e3-e2.
Gk3=sp.zeros(22)
for i in (0,2,4):Gk3[i,i+1]=Gk3[i+1,i]=1
for base in (6,14):
    Gk3[base:base+8,base:base+8]=-C
# T basis embedded as zeta=e0+e1,A=e2-e4,B=e3-e5,c_k=e_(6+k)-e_(14+k).
P=sp.zeros(22,11)
P[0,0]=P[1,0]=1;P[2,1]=1;P[4,1]=-1;P[3,2]=1;P[5,2]=-1
for k in range(8):P[6+k,3+k]=1;P[14+k,3+k]=-1
assert P.T*Gk3*P==GT
Nfull=sp.zeros(22)
# Define N on the T summand: N(P*b)=P*Nmat*b, and zero on S.
# Since S+T has index 2^11 in Lambda, integrality on Lambda needs the discriminant-kernel check.
# Test it independently on a full Z-basis by solving Nx from its values on a basis of S+T.
S=sp.zeros(22,11)
S[0,0]=1;S[1,0]=-1;S[2,1]=S[4,1]=1;S[3,2]=S[5,2]=1
for k in range(8):S[6+k,3+k]=1;S[14+k,3+k]=1
Q=sp.Matrix.hstack(S,P)
assert Q.rank()==22
# Q is a 22x22 basis matrix of S+T. Define Nfull*Q=[0,P*Nmat].
Nfull=sp.Matrix.hstack(sp.zeros(22,11),P*Nmat)*Q.inv()
assert all(x.is_integer for x in Nfull) # enough on S+T only
# Integrality on Lambda is certified by extension of exp(N), not by S+T alone.
TF=sp.eye(22)+Nfull
assert Nfull**2==sp.zeros(22)
assert Gk3*Nfull+Nfull.T*Gk3==sp.zeros(22)
# On the gluing vector w9, verify N and exp(N)-1 are integral explicitly.
w9=v([0,0,-1,1]+[0]*18)
assert all(x.is_integer for x in Nfull*w9)
print('N(w9) =',list(Nfull*w9),'(integral; exp(N)-1=N on all checked gluing input)')
# I_Co commutation on the whole K3 lattice: N=0 on S and N(T) subset T.
Th=sp.zeros(22);Th[0,1]=Th[1,0]=1
Th[2,4]=Th[4,2]=-1;Th[3,5]=Th[5,3]=-1
for k in range(8):Th[6+k,14+k]=Th[14+k,6+k]=-1
Ico=-Th
assert Nfull*Ico==Ico*Nfull
D=v([1,-1]+[0]*20);H=v([0,0,1,1,1,1]+[0]*16)
assert Nfull*D==sp.zeros(22,1)
assert not all(x.is_integer for x in Nfull/2)
print('N/2 is not integral on the full K3 lattice')
print('full K3: N^2=0, skew, [N,I_Co]=0, N(D)=0; D^2=',int((D.T*Gk3*D)[0]),'H.D=',int((H.T*Gk3*D)[0]),'H^2=',int((H.T*Gk3*H)[0]))
lam4=sp.Integer(3)
j4=sp.simplify(256*(lam4**2-lam4+1)**3/(lam4**2*(lam4-1)**2))
assert j4==sp.Rational(21952,9)
print('four branch points {0,1,infinity,3}: j =',j4)
# Restricted Type II tube coordinates: rational pairings and doubled period form.
DdotQ=lambda x,y:(x.T*G*y)[0]
f0=B/4
hat=lam-2*DdotQ(f0,lam)*delta
assert 2*DdotQ(f0,delta)==1 and 2*DdotQ(f0,lam)==1
assert DdotQ(hat,hat)==0 and DdotQ(hat,delta)==0 and DdotQ(f0,hat)==0
assert hat==2*zeta+2*B+c1+c2
Ntilde=-Nmat
# N0(f0)=(f0,lam)_T delta-(f0,delta)_T lam.
assert Ntilde*f0==-(2*DdotQ(f0,lam)*delta-2*DdotQ(f0,delta)*lam)
assert Ntilde*f0==hat
for vv in [zeta+B]+[v([int(i==j) for i in range(11)]) for j in range(3,11)]:
    assert Ntilde*vv==-2*DdotQ(vv,hat)*delta
assert Ntilde**2==sp.zeros(11)
y=zeta+B
assert 2*DdotQ(y,y)==2 and 2*DdotQ(y,hat)==4
svar=sp.symbols('s', real=True)
positivity=sp.expand(2*(2*DdotQ(y+svar*hat,y+svar*hat)))
assert positivity==4+16*svar
print('restricted tube: Ntilde(f0)=hat, Ntilde(v)=-(v,hat)delta on V; period positivity =',positivity)
print('ALL EXACT CHECKS PASSED')
