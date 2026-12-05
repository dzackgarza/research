from fractions import Fraction as Q

# Resolved nodal (4,4) model: P^2=16, P.E=0, E^2=-2, R=P-E.
P2, PE, E2 = Q(16), Q(0), Q(-2)
R2 = P2 + E2 - 2*PE
RE = PE - E2
C2, KC = Q(-4), Q(2)
assert R2 == 14 and RE == 2
W2 = R2/2       # psi^*W=R and deg(psi)=2.
WC = RE          # psi_*E=C and psi^*W=R.
assert W2 == 7 and WC == 2

# mu^*K_Z = K_S+aC and mu^*Wbar = W+bC; intersect with C.
a = KC/(-C2)
b = WC/(-C2)
assert a == b == Q(1,2)
# K_S+C/2 is numerically trivial for the resolved pair.
contracted = W2 + 2*b*WC + b*b*C2
resolved = W2
assert contracted == 8 and resolved == 7
# R=P-E and psi^*(W+C/2)=R+E=P; nullity on E follows.
assert RE + E2 == PE
# Signs: the new scalar extraction has coefficient +1/2 in
# K_Y-pi^*K_X, while the Wahl minimal resolution has discrepancy -a.
assert Q(2,4) == a
assert -a == Q(-1,2)

for k, v in [('R^2', R2), ('R.E', RE), ('W^2', W2), ('W.C', WC),
             ('a in K_S+aC=mu^*K_Z', a), ('b in W+bC=mu^*Wbar', b),
             ('contracted volume coefficient', contracted),
             ('resolved volume coefficient', resolved),
             ('scalar extraction coefficient', Q(1,2)),
             ('(R+E).E', RE+E2)]:
    print(f'{k} = {v}')
print('All exact intersection and discrepancy assertions passed.')
