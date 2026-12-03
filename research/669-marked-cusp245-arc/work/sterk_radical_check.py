#!/usr/bin/env python3
"""Independent exact derivation of the cusp-245 radical in the T_En basis.
The 10 Sterk cusp-2 roots are the eight E8(2) simple roots, r9 and delta.
Nodes 2,...,10 are the maximal parabolic subdiagram labelled {2,4,5} by
computations/reports/coble_cusp-admissibility-run.txt.  I compute its radical.
"""
from math import gcd,lcm
from functools import reduce
import sympy as sp
C=sp.zeros(8)
for i in range(8): C[i,i]=2
for i,j in [(1,3),(2,4),(3,4),(4,5),(5,6),(6,7),(7,8)]:
    C[i-1,j-1]=C[j-1,i-1]=-1
G=sp.diag(sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,2],[2,0]]),-2*C)
b=[sp.Matrix([int(i==j) for i in range(12)]) for j in range(12)]
e,f,ep,fp=b[:4]; a=b[4:]
def ip(x,y):return int((x.T*G*y)[0])
abar=[sum((-C.inv()[k,i]*a[k] for k in range(8)),sp.zeros(12,1)) for i in range(8)]
assert all(all(q.q==1 for q in x) for x in abar)
delta=e-f; eta=ep
roots=a+[abar[7]+2*f,delta]
# Sterk node 10 is delta and node 9 is r9, as in the public computation.
S=list(range(1,10))
A=sp.Matrix(9,9,lambda i,j:ip(roots[S[i]],roots[S[j]]))
assert A.rank()==8
ker=A.nullspace();assert len(ker)==1
c=ker[0]
den=reduce(lcm,[q.q for q in c],1)
lam=den*sum((c[i]*roots[S[i]] for i in range(9)),sp.zeros(12,1))
g=reduce(gcd,[abs(int(q)) for q in lam]);lam=lam/g
expected=2*(e+f)-4*a[0]-5*a[1]-7*a[2]-10*a[3]-8*a[4]-6*a[5]-4*a[6]-2*a[7]
assert lam==expected or lam==-expected
if lam==-expected:lam=-lam
assert ip(lam,lam)==ip(eta,lam)==ip(delta,lam)==0
# Certify the three Enriques cusp labels from the nine Sterk reflections on
# the mod-two stratum mask. This is a finite exact orbit computation.
import itertools
def mask(v):return sum((int(v[2+k])%2)<<k for k in range(10))
def refl(v):
    R=sp.zeros(12)
    for j in range(12):
        num=2*ip(b[j],v);assert num%ip(v,v)==0
        R[:,j]=b[j]-(num//ip(v,v))*v
    assert R.T*G*R==G
    return R
def dcols(v):
    R=refl(v);return [mask(R*b[2+k]) for k in range(10)]
def apply_col(cols,m):
    ans=0
    for k,c in enumerate(cols):
        if (m>>k)&1:ans^=c
    return ans
def orbit(seed,gens):
    seen={seed};todo=[seed]
    while todo:
        x=todo.pop()
        for gg in gens:
            y=apply_col(gg,x)
            if y not in seen:seen.add(y);todo.append(y)
    return seen
gens=[dcols(x) for x in a]+[dcols(ep-fp)]
eta3=ep+fp+abar[7];eta4=2*ep+fp+abar[0];eta5=2*e+2*f+abar[0]
labels={}
for lab,v in [(2,eta),(3,eta3),(4,eta4),(5,eta5)]:
    for mm in orbit(mask(v),gens):labels[mm]=lab
def primitive(v):
    gg=reduce(gcd,[abs(int(q)) for q in v]);assert gg>0;return v/gg
def cusp(v):
    v=primitive(v);assert ip(v,v)==0
    if int(v[0])%2 or int(v[1])%2:return 1
    return labels[mask(v)]
plane_labels=[cusp(v) for v in [eta,lam,eta+lam]]
assert sorted(plane_labels)==[2,4,5]
Bplane=sp.Matrix.hstack(eta,lam).T
minors=[Bplane.extract([0,1],[i,j]).det() for i,j in itertools.combinations(range(12),2)]
assert reduce(gcd,[abs(int(q)) for q in minors])==1
# T_Co basis zeta,eta,fp,a_1,...,a_8 and its N0 coordinate matrix.
zeta=e+f
TB=[zeta,eta,fp]+a
B=sp.Matrix.hstack(*TB)
GT=B.T*G*B
def tc(x):
    assert x[0]==x[1]
    return sp.Matrix([x[0]]+list(x[2:]))
N=sp.Matrix.hstack(*[tc(ip(x,lam)*eta-ip(x,eta)*lam) for x in TB])
assert N*N==sp.zeros(11) and N.rank()==2 and GT*N+N.T*GT==sp.zeros(11)
assert N*sp.Matrix([1,0,0]+[0]*8)==sp.Matrix([0,4]+[0]*9) # N(zeta)=4 eta
assert N*sp.Matrix([0,0,1]+[0]*8)==-2*tc(lam)
assert N*sp.Matrix([0,0,0,1]+[0]*7)==sp.Matrix([0,2]+[0]*9) # N(a1)=2 eta
# Matrix entry gcd 2: only N/2 can be a smaller integral positive scalar.
entry_gcd=reduce(gcd,[abs(int(q)) for q in N if q]);assert entry_gcd==2
# Discriminant: T_Co^#=(1/2)T_Co. N maps T_Co to 2T_Co.
assert all(q%2==0 for q in N)
# exp(N/2) on the E8 dual generator a1/2 adds eta/2, so mixes E8 and U(2).
halfcol=N[:,3]/2 # N/2 applied to coordinate a1; on a1/2 divide once more below
residual=halfcol/2
assert residual[1]==sp.Rational(1,2) and all(residual[i]==0 for i in range(11) if i!=1)
out=[
'Cusp-2 Sterk roots: alpha_10=delta=e-f; parabolic nodes 2..10 rank 8.',
'Radical lambda = [2,2,0,0,-4,-5,-7,-10,-8,-6,-4,-2] in T_En basis.',
'PASS lambda^2=eta^2=eta.lambda=delta.lambda=0; lambda,delta orthogonal.',
'The three nonzero plane lines have Enriques labels '+str(plane_labels)+' (sorted {2,4,5}); plane maximal minors gcd 1.',
'N0 has rank 2, is skew, N0^2=0; N0(zeta)=4eta, N0(fp)=-2lambda, N0(a1)=2eta, all others zero.',
'PASS nonzero N0 matrix entries have gcd 2: a smaller integral scalar can only be N0/2.',
'PASS N0(T_Co) subset 2T_Co, so exp(N0) acts trivially on T_Co^#/T_Co.',
'FAIL-P exp(N0/2): on [a1/2] it adds nonzero [eta/2], moving E8 into U(2).',
'ALL STERK RADICAL AND NORMAL-GENERATOR CHECKS PASSED']
print('\n'.join(out));open('sterk_radical_check.out','w').write('\n'.join(out)+'\n')
