import sympy as sp

x0,x1,y0,y1 = sp.symbols('x0 x1 y0 y1', nonzero=True)
A,B,C = sp.symbols('A B C')
# Homogeneous form of A*x^2+B*x*y+C*y^2 in O(4,4).
Q = A*x1**2*x0**2*y0**4 + B*x0**3*x1*y0**3*y1 + C*x0**4*y0**2*y1**2
R = A*x1**2*y0**2 + B*x0*x1*y0*y1 + C*x0**2*y1**2
assert sp.expand(Q-x0**2*y0**2*R) == 0
assert sp.expand((Q/x0**4/y0**4).subs({x1:sp.Symbol('x')*x0,y1:sp.Symbol('y')*y0})) == A*sp.Symbol('x')**2+B*sp.Symbol('x')*sp.Symbol('y')+C*sp.Symbol('y')**2
x,y = sp.symbols('x y')
q = A*x**2+B*x*y+C*y**2
assert [sp.expand(z.subs({x:0,y:0})) for z in (q,sp.diff(q,x),sp.diff(q,y))] == [0,0,0]
assert sp.expand(sp.diff(q,x,2)*sp.diff(q,y,2)-sp.diff(q,x,y)**2) == sp.expand(4*A*C-B**2)
a1,a2,b1,b2 = sp.symbols('a1 a2 b1 b2', nonzero=True)
L1 = a1*x1*y0+b1*x0*y1
L2 = a2*x1*y0+b2*x0*y1
Rfac = R.subs({A:a1*a2,B:a1*b2+a2*b1,C:b1*b2})
assert sp.expand(Rfac-L1*L2) == 0
Ddisc = (a1*b2+a2*b1)**2-4*(a1*a2)*(b1*b2)
assert sp.expand(Ddisc-(a1*b2-a2*b1)**2) == 0
Qxy = Q.subs({A:0,C:0})
assert sp.expand(Qxy-B*x0**3*x1*y0**3*y1) == 0

# A valuation profile on the actual coefficient list: x^4y^4 and xy have
# order zero, all i=0 terms have positive order, and all other coefficients
# are integral. Equal total-degree valuation bookkeeping is tested separately.
coeff = {(4,4):0,(1,1):0,(2,0):2,(0,2):2,(3,3):2,(2,2):3}
def val(n,m):
    return min(a+n*i+m*j for (i,j),a in coeff.items())
assert val(0,0) == 0 and val(1,0) == 1
assert val(0,0)%2 == 0 and val(1,0)%2 == 1
# After stripping t^-1, only coefficients with new valuation one survive.
# In this profile that is exactly the xy coefficient.
survivors = [ij for ij,a in coeff.items() if a+ij[0] == val(1,0)]
assert survivors == [(1,1)]
# phi_(1,0)'s central equation in this profile is therefore xy.

# Large equal scaling. Negative higher-order valuations are allowed; N=10
# is large enough to isolate the quadratic stratum, h=3.
coeff2 = {(2,0):3,(1,1):5,(0,2):4,(2,2):-10,(3,3):-8,(4,4):0}
def total_val(N):
    return min(a+N*(i+j) for (i,j),a in coeff2.items())
h = min(coeff2[(2,0)],coeff2[(1,1)],coeff2[(0,2)])
assert h == 3
assert total_val(10) == 2*10+h
for (i,j),a in coeff2.items():
    if i+j >= 4:
        assert 10*((i+j)-2)+a-h > 0

# Abstract twist/Jordan identity on a nonzero unipotent block. sigma is
# semisimple of order two and commutes with N.
N = sp.Matrix([[0,1,0],[0,0,0],[0,0,0]])
sigma = sp.diag(1,1,-1)
U = sp.eye(3)+N  # exp(N), N^2=0
assert N*N == sp.zeros(3)
assert sigma*sigma == sp.eye(3)
assert sigma*N == N*sigma
M = sigma*U
assert M*M == U*U
assert (M-sigma)*sigma == U-sp.eye(3)
print('PASS: homogeneous central factor x0^2*y0^2*R and local Hessian')
print('PASS: integral valuation profile has v=0, delta=0; after phi_(1,0), v=1, delta=1, f0=xy')
print('PASS: N=10 large-scale model has h=3, v=23, delta=1, all higher central terms zero')
print('PASS: opposite quadratic twist has M^2=exp(2N) and semisimple factor sigma')
