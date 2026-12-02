import itertools
import sympy as S

G0 = S.diag(2, *([-2] * 8))
R = [S.Matrix([1, -1, -1, -1, 0, 0, 0, 0, 0])]
R += [S.Matrix([0]*i+[1,-1]+[0]*(7-i)) for i in range(1,8)]
R += [S.Matrix([0]*8+[1])]
G = S.Matrix(9,9,lambda i,j:(R[i].T*G0*R[j])[0])
assert list(G.diagonal()) == [-4]*8+[-2]
expected_edges={(0,3),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8)}
assert {(i,j) for i in range(9) for j in range(i+1,9) if G[i,j]} == expected_edges

V = [S.Matrix([1]+[0]*8), S.Matrix([1,-1]+[0]*7), S.Matrix([2,-1,-1]+[0]*6)]
V += [S.Matrix([3]+[-1]*j+[0]*(8-j)) for j in range(3,9)]
expected_norms=[2,0,4,12,10,8,6,4,2]
for j,v in enumerate(V):
    pairs=[(v.T*G0*r)[0] for r in R]
    assert all(pairs[i]==0 for i in range(9) if i!=j)
    assert pairs[j]==2
    assert (v.T*G0*v)[0]==expected_norms[j]
    from math import gcd
    assert gcd(*[abs(int(x)) for x in v])==1

affine=(0,2,3,4,5,6,7,8)
relation=R[0]+R[2]+2*sum(R[3:9],S.zeros(9,1))
assert relation==V[1]
A=G.extract(affine,affine)
assert A.rank()==7 and A.is_negative_semidefinite and not A.is_negative_definite

negative_definite=[]
for k in range(10):
    for sub in itertools.combinations(range(9),k):
        M=G.extract(sub,sub)
        if M.is_negative_definite:
            negative_definite.append(sub)
counts=[sum(len(sub)==k for sub in negative_definite) for k in range(10)]
assert counts==[1,9,36,84,126,126,84,36,8,0]
assert len(negative_definite)==510
assert G.rank()==9 and not G.is_negative_definite
assert all(sub!=affine for sub in negative_definite)
assert all(sub in negative_definite for sub in itertools.combinations((0,2,3,4,5,6,7,8),7))

v=V[1]
perp=v.T*G0
B=perp.nullspace()
assert len(B)==8
# A direct basis independent of RREF choice.
basis=[v]+[S.Matrix([0]*i+[1]+[0]*(8-i)) for i in range(2,9)]
for b in basis:
    assert (v.T*G0*b)[0]==0
# Adjoining E_1 completes this ordered perpendicular basis to a basis of K.
E_1=S.Matrix([0,1]+[0]*7)
assert abs(S.Matrix.hstack(*basis,E_1).det())==1
Q=S.Matrix(7,7,lambda i,j:(basis[i+1].T*G0*basis[j+1])[0])
assert Q==-2*S.eye(7)
print('deletion norms:',expected_norms)
print('deleted-root-pairing convention: all zero off the deletion, exactly 2 on it')
print('affine rank/inertia:',A.rank(),A.eigenvals())
print('elliptic counts by cardinality:',counts,'total',len(negative_definite))
print('boundary quotient basis/gram: primitive integral basis,',Q.tolist())
print('all independent assertions passed')
