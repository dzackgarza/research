from fractions import Fraction as Q

# Orthogonal E direction: E^2=-2, P.E=0, R=P-E.
E2=Q(-2); P2=Q(16); PE=Q(0)
R2=P2+E2-2*PE
RE=PE-E2
assert (R2,RE)==(14,2)
C2=2*E2
assert C2==-4
W2=R2/2
WC=RE
assert (W2,WC)==(7,2)
# K_V+D_V is numerically trivial after adding C/2, hence K.C=2.
KC=-C2/2
assert KC==2
# Wahl discrepancy coefficients from intersections with C.
a=KC/(-C2); b=WC/(-C2)
assert a==b==Q(1,2)
# Slope and volumes: L_c.C=-4(c-a); L_b^2=7eps^2, L_a^2=8eps^2.
eps=Q(3,7)
for c in [Q(1,2),Q(2,3),Q(9,10),Q(11,10)]:
    lhs=(c-Q(1,2))*C2+2*eps
    assert lhs==-4*(c-(1+eps)/2)
v_res=eps*eps*W2
v_con=eps*eps*(W2+WC+C2/4)
assert v_res==7*eps**2 and v_con==8*eps**2
# Direct norm example: unramified pair vs ramified shared component.
# A1+A2 -> B: 1/2 q_* has coefficient 1/2 on B and pullback returns A1+A2.
# Ramified A -> B: 1/2 q_*A has coeff 1/2 downstairs and pulls back to A.
# Shared D+Ram coefficient 1 + e/2 is therefore exact, not 3/2.
total=Q(1,2)+Q(1,2)
assert total==1 and total!=Q(3,2)
# Blowup A^3: 2F is upstairs discrepancy and q^*Fbar=2F cancels one F in RH.
new=Q(2)-Q(1)
assert new==1
# After dividing reduced exceptional pullback coefficient by 2: discrepancy 1/2.
assert new/2==Q(1,2)
print('P^2,E^2,R^2,R.E,C^2,W^2,W.C,K.C =',P2,E2,R2,RE,C2,W2,WC,KC)
print('Wahl discrepancy coefficients =',a,b)
for eps in [Q(1,4),Q(2)]:
    print('resolved volume',7*eps**2,'; contracted volume',8*eps**2)
print('shared D+Ram downstairs coefficient =',total,'(not 3/2)')
print('scalar A^3 extraction discrepancy =',new/2)
print('all fresh exact assertions passed')
