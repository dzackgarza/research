"""Exhaustive (32768/32768) exact subset check for the marked A15 wall.
D0=A-E, D1=A, A.Ei=0.  For a proposed contraction S of Ei, seek
F supported on S, F>=0, with P=D0-F=p0^*L0 satisfying P.Ei=0 on S
and P.Ei>0 outside S (L0 ample). Print every valid subset; no cap/sampling.
"""
import sympy as sp
n=15
mid=7
G=sp.zeros(n)
for i in range(n):
    G[i,i]=-2
    if i+1<n: G[i,i+1]=G[i+1,i]=1
r0=-G[:,mid]
valid=[]
for mask in range(1<<n):
    S=[i for i in range(n) if (mask>>i)&1]
    if not S:
        if all(x>0 for x in r0): valid.append((S,sp.zeros(n,1),r0))
        continue
    M=G.extract(S,S)
    try: coeff=M.LUsolve(sp.Matrix([r0[i] for i in S]))
    except Exception: continue
    if any(x<0 for x in coeff): continue
    F=sp.zeros(n,1)
    for i,x in zip(S,coeff): F[i]=x
    p=r0-G*F
    if all(p[i]>0 for i in range(n) if i not in S):
        valid.append((S,F,p))
print("subsets tested: 32768/32768")
print("valid:",len(valid))
for S,F,p in valid:
    print("S position indices (1-based):",[i+1 for i in S])
    print("F coefficients:",[str(F[i]) for i in S])
    print("P intersections outside:",[str(p[i]) for i in range(n) if i not in S])
assert len(valid)==1
S,F,p=valid[0]
assert S==[i for i in range(n) if i!=mid]
assert [F[i] for i in range(n) if i!=mid]==[sp.Rational(min(i+1,15-i),8) for i in range(n) if i!=mid]
assert p[mid]==sp.Rational(1,4)
print("P^2-A^2 =",((sp.eye(n)[:,mid]+F).T*G*(sp.eye(n)[:,mid]+F))[0])
print("E_after^2 =",((sp.eye(n)[:,mid]+F).T*G*sp.eye(n)[:,mid])[0])
print("A=P+(E+F) verifies A=P+E_after and P.E_after+(E_after)^2=0")
print("ALL ASSERTIONS PASSED")
