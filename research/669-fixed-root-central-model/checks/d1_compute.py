import sympy as S
from fractions import Fraction as Q
x,t=S.symbols('x t')
a=x**4+1
q=sum(x**(2*i) for i in range(6))
c0=S.expand((x-1)**2*q)
ct=S.expand(c0+t*(x+1)**2*q)
r=S.expand((x-1)**2+t*(x+1)**2)
assert S.expand(q*(x**2-1))==x**12-1
assert S.expand(x**4*a.subs(x,1/x))==a
assert S.expand(x**12*c0.subs(x,1/x))==c0
assert S.expand(x**12*ct.subs(x,1/x))==ct
assert S.gcd(a,c0)==1 and S.gcd(c0,S.diff(c0,x))==x-1
assert c0.subs(x,1)==0 and S.diff(c0,x,2).subs(x,1)==12
assert a.subs(x,1)==2 and c0.subs(x,-1)==24
assert S.expand(ct.subs(x,1))==24*t and ct.subs(x,-1)==24
assert S.discriminant(r,x)==-16*t
assert S.resultant(a,ct,x).subs(t,0)==16
assert S.resultant(q,r,x).subs(t,0)==36
assert q.subs(x,1)==q.subs(x,-1)==6
# Y and double-cover intersections
C2,CF,F2=Q(-4),Q(1),Q(0)
M2=C2+12*CF
MC=C2+6*CF
assert (M2,MC)==(8,2)
H2,HE,E2=2*M2,2*MC,2*C2
assert (H2,HE,E2)==(16,4,-8)
E02,HE0=Q(-2),Q(0)
R2=H2+E02-2*HE0
RE0=HE0-E02
assert (R2,RE0)==(14,2)
C02=Q(2)*E02
RW2=R2/2
RWC0=RE0
L2=RW2+RWC0+Q(1,4)*C02
assert (C02,RW2,RWC0,L2)==(-4,7,2,8)
# Quotient discrepancy and volume
KW_C=-C02/2
a_disc=KW_C/(-C02)
b_disc=RWC0/(-C02)
assert KW_C==2 and a_disc==b_disc==Q(1,2)
assert 7+2-1==8
print('Branch gcds, reciprocity, node coefficients, resultants and quadratic discriminant: exact PASS')
print('M^2,M.C =',M2,MC,'; H^2,H.E,E^2 =',H2,HE,E2)
print('strict R^2,R.E0 =',R2,RE0)
print('quotient C0^2,RW^2,RW.C0 =',C02,RW2,RWC0)
print('Wahl discrepancy along C0 =',-a_disc,'; L^2 =',L2,'; distinct volume coefficients 8 and 7')
print('all fresh exact assertions passed')
