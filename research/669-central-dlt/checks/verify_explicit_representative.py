import sympy as s
x,y,X,Y,w,t=s.symbols('x y X Y w t')
# At p, f0=x^4*y^4; strict transforms after removing epsilon^2.
assert s.expand((x**4*(x*Y)**4)/x**2) == x**6*Y**4
assert s.expand(((X*y)**4*y**4)/y**2) == X**4*y**6
# Central cover and the two strict-cover factorizations.
f=s.symbols('f')
assert s.expand((w-x**2*y**2)*(w+x**2*y**2)) == w**2-x**4*y**4
assert s.expand((w-x**3*Y**2)*(w+x**3*Y**2)) == w**2-x**6*Y**4
assert s.expand((w-X**2*y**3)*(w+X**2*y**3)) == w**2-X**4*y**6
# The odd comparison has no generalized eigenvalue +1.
N=s.Matrix([[0,1],[0,0]])
G=-s.exp(N)
assert (G-s.eye(2)).det() == 4
# Numerical classes on the fixed-node resolution.
H2,E2,AE=4,-2,2
A2=4*H2+E2  # (2H-E)^2, since H.E=0
assert A2==14
for k in (s.Rational(1,4),s.Rational(1,2),s.Rational(3,4)):
    BkE=(1-k)*AE
    assert BkE>0
# Every non-q invariant monomial has i+j >= 2.
S=[(i,j) for i in range(5) for j in range(5) if (i+j)%2==0]
assert len(S)==13 and all(i+j>=2 for i,j in S if (i,j)!=(0,0))
print('ALL SQUARE-GAUGE EXACT CHECKS PASSED')
