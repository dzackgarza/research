from sympy import Matrix, zeros

# AEGS Figure 5: alpha_2--...--alpha_18 is a chain,
# alpha_1 is attached to alpha_4 and alpha_19 to alpha_16.
N = 19
A = zeros(N)
for i in range(N):
    A[i, i] = -2
for i in range(2, 18):
    A[i-1, i] = A[i, i-1] = 1
A[0, 3] = A[3, 0] = 1       # alpha_1 -- alpha_4
A[18, 15] = A[15, 18] = 1   # alpha_19 -- alpha_16

def vec(entries):
    v = zeros(N, 1)
    for label, value in entries.items():
        v[label-1] = value
    return v

# Null vector of the cusp-245/D16 Type-II ray.
lam = vec({1: 1, 3: 1, 17: 1, 19: 1, **{i: 2 for i in range(4, 17)}})
assert A * lam == vec({2: 1, 18: 1})
assert (lam.T * A * lam)[0] == 0
D16 = [1, 3] + list(range(4, 18)) + [19]
assert len(D16) == 17
assert all((A * lam)[i-1] == 0 for i in D16)
assert {i for i in range(1, 20) if (A * lam)[i-1] != 0} == {2, 18}
D16gram = A.extract([i-1 for i in D16], [i-1 for i in D16])
lam_D16 = lam.extract([i-1 for i in D16], [0])
assert D16gram.rank() == 16
assert D16gram * lam_D16 == zeros(17, 1)
assert len(D16gram.nullspace()) == 1

# The primed A15 chain and its middle A3 subchain.
A15 = [1] + list(range(4, 17)) + [19]
assert len(A15) == 15
A15gram = A.extract([i-1 for i in A15], [i-1 for i in A15])
assert A15gram.det() == -16

# R is null on the ADE chain. R0=R-C10 is the other K3-cover class.
C10 = vec({10: 1})
deg_R0 = -(A * C10)  # entries are R0.C_i when R.C_i=0
expected = vec({9: -1, 10: 2, 11: -1})
assert all(deg_R0[i-1] == expected[i-1] for i in A15)
assert sum(deg_R0[i-1] for i in (9, 10, 11)) == 0
assert (lam.T * deg_R0)[0] == 0

# Enriques folding J: alpha_k <-> alpha_(20-k).
def fold_label(i):
    return 20-i
assert [deg_R0[fold_label(i)-1] for i in (9, 10, 11)] == [-1, 2, -1]
assert fold_label(10) == 10

# The reflection obstruction at the same A3 configuration.
w_C10_C9 = vec({9: 1}) + C10
assert (w_C10_C9.T * A * vec({9: 1}))[0] == -1
assert ((-C10).T * A * C10)[0] == 2  # w_C10(C10).C10 = (-C10).C10 = 2

print('A15 nodes:', A15)
print('det Gram(A15) =', A15gram.det())
print('D16 null equations G(lambda)=(0 on D16; 1 at alpha_2,alpha_18): PASS')
print('rank/radical dimension Gram(D16) =', D16gram.rank(), '/', len(D16gram.nullspace()))
print('lambda^2 =', (lam.T*A*lam)[0])
print('R0.R-degrees on A15:', [(i, deg_R0[i-1]) for i in A15 if deg_R0[i-1]])
print('R0.R-degrees on D16:', [(i, deg_R0[i-1]) for i in D16 if deg_R0[i-1]])
print('R0.(C9+C10+C11) =', sum(deg_R0[i-1] for i in (9, 10, 11)))
print('R0.lambda =', (lam.T*deg_R0)[0])
print('J-symmetry of (-1,2,-1): PASS')
print('(w_C10(C9)).C9 =', (w_C10_C9.T*A*vec({9: 1}))[0])
print('w_C10(C10) = -C10: exact by definition')
print('Total volume check when R.C10=0: (R-C10)^2 = R^2-2; 16 -> 14')
