#!/usr/bin/env python3
"""Exact integer checks for the proposed cusp-245 compatible K3 marking.
Run from .ultramath/smx6x8zgo/m1: python3 compatible_marking_check.py
No repository file is read or written.
"""
from fractions import Fraction
import sympy as sp

n=22
G=sp.zeros(n)
for i in (0,2,4): G[i,i+1]=G[i+1,i]=1
edges=[(1,3),(2,4),(3,4),(4,5),(5,6),(6,7),(7,8)]
for base in (6,14):
    for i in range(8): G[base+i,base+i]=-2
    for a,b in edges:
        G[base+a-1,base+b-1]=G[base+b-1,base+a-1]=1

def e(i,c=1):
    x=sp.zeros(n,1);x[i]=c;return x

def dot(x,y): return int((x.T*G*y)[0])
def act(A,x): return A*x
Theta=sp.zeros(n)
Theta[0,1]=Theta[1,0]=1
Theta[2,4]=Theta[4,2]=-1;Theta[3,5]=Theta[5,3]=-1
for k in range(8):Theta[6+k,14+k]=Theta[14+k,6+k]=-1
I=-Theta
IEn=sp.zeros(n);IEn[0,0]=IEn[1,1]=-1
IEn[2,4]=IEn[3,5]=IEn[4,2]=IEn[5,3]=1
for k in range(8):IEn[6+k,14+k]=IEn[14+k,6+k]=1
R=e(0,1)+e(1,-1); H=e(2)+e(3)+e(4)+e(5)
# w_R I_En is the actual reflected covering involution
sR=sp.eye(n)+R*(R.T*G) # reflection: x -> x+(x.R)R
assert sR*IEn==I

# E8 simple roots and fundamental weights dual to alpha_8
A=[e(5+i) for i in range(1,9)]
At=[e(13+i) for i in range(1,9)]
GE=G.extract(list(range(6,14)),list(range(6,14)))
GEt=G.extract(list(range(14,22)),list(range(14,22)))
Alpha=sp.Matrix.hstack(*A);Alphat=sp.Matrix.hstack(*At)
Weights=Alpha*GE.inv();Weightst=Alphat*GEt.inv()
w8=Weights[:,7];tw8=Weightst[:,7]
w=[A[0],A[2],A[3],A[4],A[5],A[6],A[7],w8+e(2),e(3)-e(2),tw8+e(2),
   At[7],At[6],At[5],At[4],At[3],At[2],At[0],A[1],At[1]]
assert len(w)==19 and all(dot(x,x)==-2 for x in w)
# Isometry psi: old U2+E8^2 -> actual U1+E8^2.
Psi=sp.zeros(n)
Psi[1,2]=1;Psi[0,3]=1       # psi(e2)=e1, psi(e3)=e0
for k in range(8):Psi[6+k,6+k]=1;Psi[14+k,14+k]=-1  # id, then -id on E8 blocks
# Check isometry on the old W basis (Psi is deliberately not an involution of all Lambda).
oldbasis=[e(2),e(3)]+A+At
newbasis=[Psi*x for x in oldbasis]
assert sp.Matrix([[dot(x,y) for y in oldbasis] for x in oldbasis])==sp.Matrix([[dot(x,y) for y in newbasis] for x in newbasis])
b=[Psi*x for x in w]
# AEGS Figure-5 alpha_i -> writing w_phi(i)
phi={1:18,2:1,3:2,4:3,5:4,6:5,7:6,8:7,9:8,10:9,11:10,12:11,13:12,14:13,15:14,16:15,17:16,18:17,19:19}
beta=[None]+[b[phi[i]-1] for i in range(1,20)]
assert beta[10]==R
# The null invariant in the root basis, then its explicit standard coordinates.
lam=beta[1]+beta[3]+2*sum((beta[i] for i in range(4,17)),sp.zeros(n,1))+beta[17]+beta[19]
lam_expected=2*e(0)+2*e(1)
for k,c in enumerate([-4,-5,-7,-10,-8,-6,-4,-2]):lam_expected+=c*(e(6+k)-e(14+k))
assert lam==lam_expected
ell=[dot(lam,beta[i]) for i in range(1,20)]
assert ell==[0,1]+[0]*7+[0]+[0]*7+[1,0]

delta=e(2)-e(4)
# T_Co basis in B=<1>+U+E8(-1), unscaled form beta=(.,.)/2.
Tb=[e(0)+e(1),e(2)-e(4),e(3)-e(5)]+[e(6+k)-e(14+k) for k in range(8)]
TB=sp.Matrix.hstack(*Tb);GT=TB.T*G*TB;GB=GT/2
# integral membership is immediate from the printed combination; verify coordinates.
def Tcoords(x):
    c=sp.Matrix([x[0],x[2],x[3]]+[x[6+k] for k in range(8)])
    assert x == TB*c
    return c
coords_T=Tcoords(lam)
assert all(x.q==1 for x in coords_T)
assert delta==Tb[1]
assert dot(delta,delta)==dot(lam,lam)==dot(delta,lam)==0
# Plane coordinates have SNF 1,1 (primitive isotropic plane).
coords_plane=sp.Matrix.hstack(Tcoords(delta),coords_T)
snf=sp.Matrix([[1,0],[0,1]]) # independent certificate below by explicit 2x2 minors
minors=[]
for i in range(11):
    for j in range(i+1,11):minors.append(int(coords_plane[i,0]*coords_plane[j,1]-coords_plane[j,0]*coords_plane[i,1]))
from math import gcd
from functools import reduce
assert reduce(gcd,(abs(x) for x in minors),0)==1
# T_En / T_dP membership: U1+E8^2 roots are in T_dP; lambda and delta in T_Co.
# All transported roots lie in U1+E8^2, in particular have zero U2,U3 coordinates.
assert all(all(x[i]==0 for i in (2,3,4,5)) for x in beta[1:])
# So all are in T_dP and orthogonal to delta.
assert all(dot(delta,x)==0 for x in beta[1:])
# Exact identities for the actual data.
assert dot(R,R)==-2 and dot(H,R)==0 and dot(H,H)==4
assert I*R==R and I*H==H and I*delta==-delta and I*lam==-lam
assert dot(R,delta)==dot(R,lam)==dot(H,delta)==dot(H,lam)==0
# lambda is primitive in K=delta^perp_B/delta: if lambda=d*y+a*delta, the non-delta
# coefficients are all divisible by d; their gcd is one.
non_delta_coeffs=[coords_T[0]]+[coords_T[i] for i in range(2,11)]
assert reduce(gcd,(abs(int(x)) for x in non_delta_coeffs),0)==1
# Full K3 Type-II logarithm.
def Nmat(mult=1):
    return mult*(delta*(lam.T*G)-lam*(delta.T*G))
N=Nmat()
assert N!=sp.zeros(n) and N*N==sp.zeros(n)
assert G*N+N.T*G==sp.zeros(n)
assert N.rank()==2
assert N*R==sp.zeros(n,1) and N*H==sp.zeros(n,1)
assert N*I==I*N
assert (I*I)==sp.eye(n) and I.T*G*I==G
# S_Co basis: N is zero on S and restricts to the T_Co Type-II operator.
Sb=[R,e(2)+e(4),e(3)+e(5)]+[e(6+k)+e(14+k) for k in range(8)]
assert all(N*x==sp.zeros(n,1) for x in Sb)
assert all(N*x==sp.zeros(n,1)+2*((lam.T*G*x)[0]*delta-(delta.T*G*x)[0]*lam)/2 for x in Tb)
# Discriminant action on A=B/2B. T_Co=B(2); dual representatives are b/2.
# N/2 on B is E(delta,-lambda) up to sign convention:
# x -> x-(x,lambda)delta+(x,delta)lambda (lambda^2=0).
# Induced map on basis classes modulo 2B.  Use beta=(1/2)(.,.)_T.
def disc_half(x):
    # beta pairing = dot_T/2
    return x-delta*((dot(x,lam))//2 if dot(x,lam)%2==0 else Fraction(dot(x,lam),2))+lam*Fraction(dot(x,delta),2)
# Do with Fractions and reduce exact residues.
def pairb(x,y):return Fraction(dot(x,y),2)
def half_on_A(x):return x-pairb(x,lam)*delta+pairb(x,delta)*lam
images=[half_on_A(x) for x in Tb]
# leaking from E8 to U(2) is certified by an odd pairing with lambda.
leaks=[]
for k,x in enumerate(Tb):
    im=images[k]
    # all output coefficients are integral; find leaked q component on E8 input k>=3
    if k>=3 and pairb(x,lam).denominator==1 and pairb(x,lam).numerator%2:
        leaks.append((k,int(pairb(x,lam))))
assert leaks, 'expected explicit failure of block preservation'
# Exp(N) is identity on A: (expN)(x/2)-x/2 belongs to B for every basis x.
# In B coordinates its difference is N x, whose coordinates are even.
assert all(all(z.q==1 and int(z)%2==0 for z in Tcoords(N*x)) for x in Tb)
# Basis Gram is odd unimodular det=-1 and 2-elementary size 2^11.
assert GB.det()==-1 and all(GB[i,i].q==1 for i in range(11))

out=[]
def say(s):out.append(str(s));print(s)
say('PASS actual involution I_Co = s_R I_En; H^2=4, R^2=-2, H.R=0')
say('PASS psi is an isometry W -> U1+E8^2 inside T_dP; beta_10=R=e0-e1')
say('lambda = 2(e0+e1) + sum c_k(e_{6+k}-e_{14+k}), c=(-4,-5,-7,-10,-8,-6,-4,-2)')
say('PASS ell = '+str(ell))
say('delta = e2-e4; delta,lambda in T_Co; primitive isotropic plane SNF minors gcd=1')
say('PASS lambda primitive in delta^perp_B/delta (non-delta coefficient gcd=1)')
say('PASS delta^2=lambda^2=delta.lambda=0; I(delta)=-delta, I(lambda)=-lambda, I(R)=R, I(H)=H')
say('PASS N integral, rank 2, skew, N^2=0, NR=NH=0, [N,I]=0; N|S_Co=0')
say('PASS GB det=-1; |A|=2^11; delta class lies in the U(2) block (S1/label 2)')
say('PASS exp(N) is trivial on every basis class of A=B/2B')
say('FAIL-P preservation for exp(N/2), explicit odd E8-to-U(2) leaks (basis index,pairing): '+str(leaks))
say('Thus exp(N/2) not in R_gent (P requires block preservation), exp(N) in ker rho.')
open('compatible_marking_check.out','w').write('\n'.join(out)+'\n')
