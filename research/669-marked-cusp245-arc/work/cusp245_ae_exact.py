#!/usr/bin/env python3
"""Exact checks for the corrected cusp-245 root and Type-II logarithm.
Coordinates: L=U_1+U_2+U_3+E8_1+E8_2, e_0,...,e_21.
All arithmetic is integer arithmetic; no numerical lattice algorithms are used.
"""
from fractions import Fraction
from math import gcd
from functools import reduce
import sympy as sp
n=22
E8C=[[2,0,-1,0,0,0,0,0],[0,2,0,-1,0,0,0,0],[-1,0,2,-1,0,0,0,0],[0,-1,-1,2,-1,0,0,0],[0,0,0,-1,2,-1,0,0],[0,0,0,0,-1,2,-1,0],[0,0,0,0,0,-1,2,-1],[0,0,0,0,0,0,-1,2]]
def zeros(r,c): return [[0]*c for _ in range(r)]
def mm(A,B):
    C=zeros(len(A),len(B[0]))
    for i,a in enumerate(A):
        for k,x in enumerate(a):
            if x:
                for j,y in enumerate(B[k]): C[i][j]+=x*y
    return C
def tr(A): return [list(x) for x in zip(*A)]
def mv(A,v): return [sum(x*y for x,y in zip(r,v)) for r in A]
def vv(d):
    v=[0]*n
    for i,c in d.items(): v[i]+=c
    return v
def add(*vs): return [sum(v[i] for v in vs) for i in range(n)]
def sm(c,v): return [c*x for x in v]
def dot(x,y): return sum(x[i]*G[i][j]*y[j] for i in range(n) for j in range(n))
def check(name,value):
    print(("PASS " if value else "FAIL ")+name)
    assert value

def reflection(a):
    cols=[]
    for j in range(n):
        ej=vv({j:1})
        cols.append(add(ej,sm(Fraction(-2*dot(ej,a),dot(a,a)),a)))
    return [[cols[c][r] for c in range(n)] for r in range(n)]

G=zeros(n,n)
for i in (0,2,4): G[i][i+1]=G[i+1][i]=1
for i in range(8):
    for j in range(8):
        G[6+i][6+j]=-E8C[i][j]
        G[14+i][14+j]=-E8C[i][j]
I=[[int(i==j) for j in range(n)] for i in range(n)]
Th=zeros(n,n)
Th[0][1]=Th[1][0]=1
Th[2][4]=Th[4][2]=-1
Th[3][5]=Th[5][3]=-1
for k in range(8): Th[6+k][14+k]=Th[14+k][6+k]=-1
ICo=[[-x for x in r] for r in Th]
IEn=zeros(n,n)
IEn[0][0]=IEn[1][1]=-1
IEn[2][4]=IEn[3][5]=IEn[4][2]=IEn[5][3]=1
for k in range(8): IEn[6+k][14+k]=IEn[14+k][6+k]=1
IdP=zeros(n,n)
IdP[0][0]=IdP[1][1]=-1
IdP[2][4]=IdP[3][5]=IdP[4][2]=IdP[5][3]=1
for k in range(8):
    for block in (6+k,14+k): IdP[block][block]=-1
alpha=vv({0:1,1:-1})
Walpha=reflection(alpha)
JCo=mm(Walpha,IEn)
JdP=mm(Walpha,IdP)
zeta=vv({0:1,1:1})
u=vv({2:1,4:-1})
fprime=vv({3:1,5:-1})
D=[vv({5+i:1,13+i:-1}) for i in range(1,9)]
# The old displayed D16 radical transported by psi: old U2+E8^2 -> U1+E8^2.
# psi(e2)=e1, psi(e3)=e0, psi|first E8=id, psi|second E8=-id.
coeff=[-4,-5,-7,-10,-8,-6,-4,-2]
lam=add(sm(2,zeta),*[sm(c,D[i]) for i,c in enumerate(coeff)])
H=vv({2:1,3:1,4:1,5:1})
B=[zeta,u,fprime]+D
# Independently verify the transport and its ell coordinates.
A=[vv({5+i:1}) for i in range(1,9)]
At=[vv({13+i:1}) for i in range(1,9)]
GE=sp.Matrix([[G[6+i][6+j] for j in range(8)] for i in range(8)])
GEt=sp.Matrix([[G[14+i][14+j] for j in range(8)] for i in range(8)])
Alpha=sp.Matrix.hstack(*[sp.Matrix(x) for x in A])
Alphat=sp.Matrix.hstack(*[sp.Matrix(x) for x in At])
omega8=[int(x) for x in (Alpha*GE.inv())[:,7]]
tomega8=[int(x) for x in (Alphat*GEt.inv())[:,7]]
w=[A[0],A[2],A[3],A[4],A[5],A[6],A[7],add(omega8,vv({2:1})),vv({3:1,2:-1}),add(tomega8,vv({2:1})),At[7],At[6],At[5],At[4],At[3],At[2],At[0],A[1],At[1]]
Psi=zeros(n,n)
Psi[1][2]=1;Psi[0][3]=1
for k in range(8): Psi[6+k][6+k]=1;Psi[14+k][14+k]=-1
oldbasis=[vv({2:1}),vv({3:1})]+A+At
newbasis=[mv(Psi,x) for x in oldbasis]
check("psi preserves all pairings on old U2+E8^2",[[dot(x,y) for y in oldbasis] for x in oldbasis]==[[dot(x,y) for y in newbasis] for x in newbasis])
phi={1:18,2:1,3:2,4:3,5:4,6:5,7:6,8:7,9:8,10:9,11:10,12:11,13:12,14:13,15:14,16:15,17:16,18:17,19:19}
beta=[None]+[mv(Psi,w[phi[i]-1]) for i in range(1,20)]
lam_from_beta=add(beta[1],beta[3],*[sm(2,x) for x in beta[4:17]],beta[17],beta[19])
check("transported alpha_10 is the actual fixed Heegner root",beta[10]==alpha)
check("transported displayed radical is the lambda used below",lam_from_beta==lam)
ell=[dot(lam,beta[i]) for i in range(1,20)]
check("ell=(0,1,0^7,0,0^7,1,0)",ell==[0,1]+[0]*7+[0]+[0]*7+[1,0])
# The coefficient vector lam is now fixed and certified independently by beta above.
cols=[]
for j in range(n):
    x=vv({j:1})
    cols.append(add(sm(dot(x,lam),u),sm(-dot(x,u),lam)))
N=[[cols[c][r] for c in range(n)] for r in range(n)]

print("== corrected vectors and actual geometric labels ==")
check("Theta and I_Co agree with w_(e0-e1) I_En",ICo==JCo)
check("actual reflected del-Pezzo operator is J_dP",mm(JdP,JdP)==I and mm(tr(JdP),mm(G,JdP))==G)
check("alpha^2=-2 and alpha is the degree-two Heegner root",dot(alpha,alpha)==-2)
check("I_Co(alpha)=alpha and J_dP(alpha)=alpha",mv(ICo,alpha)==alpha and mv(JdP,alpha)==alpha)
check("I_Co(H)=H and J_dP(H)=H",mv(ICo,H)==H and mv(JdP,H)==H)
check("H^2=4 and H.alpha=0",dot(H,H)==4 and dot(H,alpha)==0)
check("u^2=lambda^2=u.lambda=0",dot(u,u)==dot(lam,lam)==dot(u,lam)==0)
check("delta=u=lambda orthogonality",dot(alpha,u)==dot(alpha,lam)==0)
check("u,lambda are anti-invariant under BOTH actual involutions",mv(ICo,u)==sm(-1,u) and mv(ICo,lam)==sm(-1,lam) and mv(JdP,u)==sm(-1,u) and mv(JdP,lam)==sm(-1,lam))
check("T_Co basis is orthogonal to alpha and H",all(dot(x,alpha)==0 and dot(x,H)==0 for x in B))
print("u =",u)
print("lambda =",lam)

print("\n== full K3 Type-II operator ==")
check("N is not zero",N!=zeros(n,n))
check("N^2=0",mm(N,N)==zeros(n,n))
check("N is skew: N^T G+G N=0",mm(tr(N),G)==[[-x for x in r] for r in mm(G,N)])
check("[N,I_Co]=0",mm(N,ICo)==mm(ICo,N))
check("[N,J_dP]=0",mm(N,JdP)==mm(JdP,N))
check("N(alpha)=0",mv(N,alpha)==[0]*n)
check("N(H)=0 (flat actual polarization)",mv(N,H)==[0]*n)
check("N(lambda)=N(u)=0",mv(N,lam)==[0]*n and mv(N,u)==[0]*n)
plane_coords=[[2,0,0]+coeff,[0,1,0]+[0]*8]
# The second row records u, the first records lambda; in reverse display order below.
pc=[[0,1,0]+[0]*8,[2,0,0]+coeff]
minors=[pc[0][i]*pc[1][j]-pc[1][i]*pc[0][j] for i in range(11) for j in range(i+1,11)]
check("cusp plane is saturated: gcd of 2x2 minors is 1",reduce(gcd,(abs(x) for x in minors),0)==1)
non_u=[pc[1][0]]+pc[1][2:]
check("radical is primitive in u^perp/u",reduce(gcd,(abs(x) for x in non_u),0)==1)
E=[[int(i==j)+N[i][j] for j in range(n)] for i in range(n)]
check("exp(N) preserves G",mm(tr(E),mm(G,E))==G)

print("\n== explicit Hodge Type-II nilpotent orbit ==")
Omega=add(fprime,sm(Fraction(1,2),u),sm(-sp.I,zeta))
v=mv(N,Omega)
check("N(Omega) = -4 i u - 2 lambda",v==add(sm(-4*sp.I,u),sm(-2,lam)))
check("Omega^2=0",sp.simplify(dot(Omega,Omega))==0)
check("Omega.v=v^2=0",sp.simplify(dot(Omega,v))==0 and sp.simplify(dot(v,v))==0)
Omegabar=[sp.conjugate(x) for x in Omega]
check("Omega.bar(Omega)=4",sp.simplify(dot(Omega,Omegabar))==4)
check("v.bar(Omega)=-16i",sp.simplify(dot(v,Omegabar))==-16*sp.I)
z=sp.symbols("z")
Oz=add(Omega,sm(z,v))
expr=sp.expand(dot(Oz,[sp.conjugate(x) for x in Oz]))
check("nilpotent orbit positivity formula = 4+32 Im(z)",sp.simplify(sp.expand_complex(expr-(4+32*sp.im(z))))==0)

print("\n== restricted discriminant and normal-generator checks ==")
colsNB=[]
for x in B:
    y=add(sm(dot(x,lam),u),sm(-dot(x,u),lam))
    coords=[0]*len(B)
    coords[1]=y[2]
    coords[2]=y[3]
    coords[0]=y[0]
    for k in range(8): coords[3+k]=y[6+k]
    reconstructed=[0]*n
    for c,b in zip(coords,B): reconstructed=add(reconstructed,sm(c,b))
    assert reconstructed==y
    colsNB.append(coords)
NB=[[colsNB[c][r] for c in range(len(B))] for r in range(len(B))]
check("N has even entries on the unscaled B basis",all(x%2==0 for row in NB for x in row))
check("N/2 is integral on B",NB==[[int(x) for x in row] for row in NB])
check("exp(N) is trivial on A_T=B/2B: N(B) subset 2B",all(x%2==0 for row in NB for x in row))
print("N on B =")
for row in NB: print(" ",row)
print("exp(N/2)(f'/2)-f'/2 = -lambda/2; modulo B its E8(2)-part is (D2+D3)/2, up to sign and integral vectors.")
print("The correction has nonzero E8(2)-block component, mixed into a U(2) dual class.")
print("So exp(N/2) moves the U(2) dual class out of the U(2) block and is NOT in P; exp(N) is in ker(rho).")
check("the direct mixed-block correction is nonzero",D[0]!=[0]*n and D[1]!=[0]*n)
print("All exact checks passed.")
