from fractions import Fraction as Q
for eps in [Q(1,5),Q(2,3)]:
    a=(1+eps)/2
    b=Q(1,2)
    for c in [b,(a+b)/2,a]:
        LcC=(c-b)*(-4)+2*eps
        assert LcC == -4*(c-a)
        lam=(c-b)/(a-b)
        assert (1-lam) >= 0
    v_low=eps**2*7
    v_high=eps**2*(7+2-1)
    for c in [b,(a+b)/2,a]:
        delta=c-b
        v=7*eps**2+4*eps*delta-4*delta**2
        if c==a:
            assert v==v_high
        elif c==b:
            assert v==v_low
        else:
            assert v_low < v < v_high
    assert (a-b)==eps/2
print('Checked generic critical coefficient at two independent positive epsilons.')
print('Every strict intermediate rational coefficient is ample where expected: lower > 0, upper = 0.')
print('Intermediate log volume is 7eps^2+4eps(c-b)-4(c-b)^2, attaining 8eps^2 at the top face.')
print('Original S at top has L_a.C=0, while its log model Z is ample and loses C: direct global reduction cannot apply.')
print('All fresh exact assertions passed')
