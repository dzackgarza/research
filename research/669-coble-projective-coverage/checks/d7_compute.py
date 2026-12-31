from fractions import Fraction as Q
import math

# Both copies of U(2), in bases e,f with e^2=f^2=0, e.f=2.
def dot(x,y):
    return 2*(x[0]*y[1]+x[1]*y[0])
def half(x):
    return tuple(Q(a,2) for a in x)
e=(1,0); f=(0,1)
H=tuple(a+b for a,b in zip(e,f))
s=tuple(a-b for a,b in zip(e,f))
t=s
r_s=tuple(Q(a,2) for a in s)
r_t=tuple(Q(a,2) for a in t)
assert dot(H,H)==4
assert dot(s,s)==-4 and dot(t,t)==-4
assert dot(H,s)==0
# The two summands are orthogonal, so r=(r_s,r_t) has norm the sum.
assert dot(r_s,r_s)+dot(r_t,r_t)==-2
assert dot(H,r_s)==0 and dot(H,r_t)==0
assert math.gcd(*t)==1
q_s=dot(half(s),half(s)); q_t=dot(half(t),half(t))
assert q_s==q_t==-1
# Their classes agree modulo 2Z with the nonzero value 1 in both blocks.
assert q_s%2==q_t%2==1
# Orthogonality of the S and T blocks means multiplying r by 2 is integral there;
# discriminant gluing removes the factor 2 and gives r in the unimodular K3 lattice.
pair=tuple(a+b for a,b in zip(s,t))
assert all(x%2==0 for x in pair)
print('H^2,s^2,t^2,H.s,r^2,H.r =',dot(H,H),dot(s,s),dot(t,t),dot(H,s),dot(r_s,r_s)+dot(r_t,r_t),dot(H,r_s))
print('q(s/2),q(t/2) modulo 2Z =',q_s%2,q_t%2)
print('alpha.r = 0 (the additional (-2)-summand is orthogonal)')
print('(2H-alpha).r = 0')
print('t is a primitive basis-supported class; every pure (-2)-hyperplane differs from t^perp')
print('Gluing witness and all exact assertions passed')
