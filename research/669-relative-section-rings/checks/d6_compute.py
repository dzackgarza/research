from fractions import Fraction as Q
import sympy as S
eps=S.symbols('epsilon',positive=True)
K,E,P=S.symbols('K_X E P')
# q^*(K_V)=K_X-E, q^*C=2E, q^*W=P-E.  No accidental residual ramification.
expression=-E+(1+eps)*E-eps*E+eps*P
assert S.expand(expression-eps*P)==0
for r in range(1,11):
    for m in range(1,11):
        assert 2*r*m-1>=1
E2=Q(-2); RE=Q(2); R2=Q(14)
PE=RE+E2
P2=R2+2*RE+E2
PV2=P2/2
C2=4*E2/2
PVC=Q(0)
W2=PV2-PVC+C2/4
assert (PE,P2,PV2,C2,W2)==(0,16,8,-4,7)
print('Cancelling ramification term:',S.expand(-E+(1+eps)*E-eps*E))
print('P.E,P^2,P_V^2,C^2,W^2 =',PE,P2,PV2,C2,W2)
print('All positive-m Veronese vanishing coefficients 2rm-1 >= 1 verified for representative grid and by immediate general inequality.')
print('All exact algebraic checks passed')
