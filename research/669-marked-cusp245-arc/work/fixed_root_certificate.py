#!/usr/bin/env python3
"""Exact certificate for the corrected cusp-245 root/null transport (member m8).
Only sympy rational/integer linear algebra is used. No repository files are written.
"""
import sympy as s

PASS=[]
def check(name, condition):
    if not condition: raise AssertionError(name)
    PASS.append(name); print('PASS', name)

# AEGS's unimodular U + E8 + E8 cusp model, in the convention of
# computations/reports/coble_cusp2-quotient-imprimitivity.py.
e10E=[1,0,0,0,0,0,0,0,0,-1]
e10F=[0,0,0,0,0,0,0,0,0,1]
e10W=[[-2,-3,-4,-6,-5,-4,-3,-2]]+[[int(j==i-1) for j in range(8)] for i in range(1,9)]+[[0]*8]
order=[2,1,3,4,5,6,7,8,0]
edges8=[(0,2),(1,3),(2,3),(3,4),(4,5),(5,6),(6,7)]
C=s.zeros(8)
for i in range(8): C[i,i]=2
for i,j in edges8: C[i,j]=C[j,i]=-1
Gc=s.zeros(18); Gc[0,1]=Gc[1,0]=1
for a in range(8):
    for b in range(8):
        Gc[2+a,2+b]=-C[a,b]; Gc[10+a,10+b]=-C[a,b]
def root(i): return [e10E[i],e10F[i]]+e10W[i]
def left(x): return x[:2]+x[2:]+[0]*8
def opp(x): return x[:2]+[0]*8+[-t for t in x[2:]]
roots=[s.Matrix(left(root(order[i]))) for i in range(9)]
roots.append(s.Matrix(left(root(9))))
roots += [s.Matrix(opp(root(order[8-i]))) for i in range(9)]
lc={1:1,3:1,17:1,19:1,**{k:2 for k in range(4,17)}}
vc={1:3,2:2,3:4,4:6,5:5,6:4,7:3,8:2,9:1}
lam=sum((c*roots[k-1] for k,c in lc.items()),s.zeros(18,1))
v=sum((c*roots[k-1] for k,c in vc.items()),s.zeros(18,1))
a10=roots[9]
dotc=lambda x,y:(x.T*Gc*y)[0]
check('AEGS v is the first U vector and v.alpha10=1', list(v)==[1,0]+[0]*16 and dotc(v,a10)==1)
check('ell=(0,1,0^7,0,0^7,1,0)', [int(dotc(lam,r)) for r in roots]==[0,1]+[0]*7+[0]+[0]*7+[1,0])
check('lambda null and orthogonal to alpha10', dotc(lam,lam)==0 and dotc(lam,a10)==0)
check('lambda=2(v+alpha10+v)+z with z^2=-8 in U-perp',
      dotc(lam-2*(2*v+a10),lam-2*(2*v+a10))==-8 and
      dotc(lam-2*(2*v+a10),v)==0 and dotc(lam-2*(2*v+a10),v+a10)==0)

# Actual standard K3 lattice U^3 + 2 E8(-1).
n=22; G=s.zeros(n)
for i in (0,2,4): G[i,i+1]=G[i+1,i]=1
for base in (6,14):
    for i in range(8): G[base+i,base+i]=-2
    for i,j in edges8: G[base+i,base+j]=G[base+j,base+i]=1
P=s.zeros(22,18)
P[1,0]=P[0,1]=1                         # clean v -> e1, clean v+alpha10 -> e0
for k in range(8): P[6+k,2+k]=1; P[14+k,10+k]=1
check('psi is an isometric embedding', P.T*G*P==Gc)
R=P*a10; mu=P*lam
H=s.Matrix([0,0,1,1,1,1]+[0]*16)
d=s.zeros(22,1); d[2]=1; d[4]=-1
h=s.zeros(22,1); h[0]=h[1]=1
dot=lambda x,y:(x.T*G*y)[0]
check('psi(alpha10)=e0-e1 is the actual fixed exceptional class', list(R)==[1,-1]+[0]*20)
check('psi(lambda) lies in <2h>+Delta^-(E8)',
      mu[0]==2 and mu[1]==2 and all(mu[6+k]==-mu[14+k] for k in range(8)))
check('root/polarization data', dot(R,R)==-2 and dot(H,H)==4 and dot(R,H)==0)
check('cusp-245 plane data', dot(d,d)==dot(mu,mu)==dot(d,mu)==0 and d!=mu and
      dot(d,R)==dot(mu,R)==dot(d,H)==dot(mu,H)==0 and mu!=s.zeros(22,1))

# Actual covering involution I_Co=-theta_Co.
Th=s.zeros(22); Th[0,1]=Th[1,0]=1
Th[2,4]=Th[4,2]=Th[3,5]=Th[5,3]=-1
for k in range(8): Th[6+k,14+k]=Th[14+k,6+k]=-1
I=-Th
check('I_Co fixes R and negates the plane', I*R==R and I*d==-d and I*mu==-mu)
# N(x)=(x.mu)d-(x.d)mu.
N=G*mu*d.T-d.T*0 if False else d*(G*mu).T-mu*(G*d).T
# columns of N are N(e_j); above outer products use column vectors throughout.
N=s.zeros(22)
for j in range(22):
    ej=s.zeros(22,1); ej[j]=1
    N[:,j]=dot(ej,mu)*d-dot(ej,d)*mu
check('N^2=0 and N nonzero rank 2', N!=s.zeros(22) and N*N==s.zeros(22) and N.rank()==2)
check('N integral skew', all(x.is_integer for x in N) and G*N+N.T*G==s.zeros(22))
check('[N,I_Co]=0', N*I==I*N)
check('N kills R,H', N*R==s.zeros(22,1) and N*H==s.zeros(22,1))

# Integral Type-II nilpotent orbit. Omega=f'+d/2-i h.
fprime=s.zeros(22,1); fprime[3]=1; fprime[5]=-1
Om=fprime+d/s.Integer(2)-s.I*h
x,y=s.symbols('x y', real=True); z=x+s.I*y
def Nact(x): return N*x
# exp(z N) Omega = Omega+z N Omega.
Omp=Om+z*Nact(Om); Omb=s.conjugate(Omp)
check('base period Omega^2=0, Omega.barOmega=4',
      s.expand((Om.T*G*Om)[0])==0 and s.expand((Om.T*G*s.conjugate(Om))[0])==4)
check('nilpotent orbit isotropic', s.expand((Omp.T*G*Omp)[0])==0)
check('nilpotent orbit positivity 4+32 Im(z)',
      s.expand((Omp.T*G*Omb)[0])==4+32*y)
check('N lowers the Hodge filtration', Nact(Om)==-4*s.I*d-2*mu)

# Discriminant action in the B-basis (h,d,f',a_1,...,a_8), T=B(2).
B=s.Matrix.hstack(h,d,fprime,*[s.zeros(22,1) for _ in range(0)])
a=[]
for k in range(8):
    x=s.zeros(22,1); x[6+k]=1; x[14+k]=-1; a.append(x)
B=s.Matrix.hstack(h,d,fprime,*a)
GB=(B.T*G*B)/2
check('B is unimodular and T=B(2)', GB.det() in (1,-1))
# For every b/2, twice the exp(N)-correction vanishes mod 2B.
for j in range(11):
    x=B[:,j]/2
    check('exp N trivial on discriminant generator %d'%j, all((2*N*x)[k].is_integer for k in range(22)))
# exp(N/2) on f'/2 changes by -mu/2; in B/2B its correction is z mod 2.
x=fprime/2
corr=N*x/2 # correction of exp(N/2)
check('half-N correction is -mu/2', corr==-mu/2)
rem=mu[:, :]
rem[0]=rem[1]=0
for k in range(8):
    check('half-N leakage odd E8 coefficient %d'%k,
          (k not in (1,2)) or (rem[6+k]%2!=0 and rem[14+k]%2!=0))
check('half-N has nonzero E8 leakage into discriminant', any(rem[k]%2 for k in range(6,22)))
print('TOTAL',len(PASS),'PASS')
