import sympy as s

# Exact small checks for the formulas in proof.md.
S = [(i, j) for i in range(5) for j in range(5)
     if (i + j) % 2 == 0 and (i, j) != (4, 4)]
assert len(S) == 12

# Diagonal clearing, including an odd corner order and negative coefficients.
orders = {ij: 0 for ij in S}
orders.update({(0, 0): 1, (0, 2): -5, (1, 1): -1,
               (2, 0): 7, (2, 2): -2, (4, 0): 2, (0, 4): -3})
nonzero = set(orders)
n = orders[(0, 0)]
M = 1 + max([0] + [n - orders[ij] for ij in nonzero if ij != (0, 0)])
assert M == 7
new_orders = {ij: orders[ij] + M * (ij[0] + ij[1]) for ij in nonzero}
assert new_orders[(0, 0)] == n
assert min(new_orders.values()) == n
assert all(new_orders[ij] > n for ij in nonzero if ij != (0, 0))

# Central cover and base-blowup chart.
x, y, w, e, Y = s.symbols('x y w e Y')
f0 = x**4 * y**4
g = x**2 * y**2
assert s.expand(s.factor(w**2 - f0) - (w - g) * (w + g)) == 0
assert s.cancel(f0.subs({x: e, y: e * Y}) / e**2) == e**6 * Y**4
assert s.cancel(g.subs({x: e, y: e * Y}) / e) == e**3 * Y**2

# Intersection lattice on Bl_p(P^1 x P^1):
# h1^2=h2^2=e.h1=e.h2=0, h1.h2=1, e^2=-1.
# Use coordinate vectors (h1,h2,e).
def D(v, wv):
    return v[0]*wv[1] + v[1]*wv[0] - v[2]*wv[2]
H1, H2, E = (1,0,0), (0,1,0), (0,0,1)
At = tuple(H1[i] - E[i] for i in range(3))
Bt = tuple(H2[i] - E[i] for i in range(3))
assert D(At, At) == -1 and D(At, Bt) == 0 and D(At, E) == 1
barg = tuple(2*At[i] + 2*Bt[i] + 3*E[i] for i in range(3))
Mroot = tuple(2*H1[i] + 2*H2[i] - E[i] for i in range(3))
assert barg == Mroot
barf = tuple(4*At[i] + 4*Bt[i] + 6*E[i] for i in range(3))
assert barf == tuple(2*x for x in Mroot)
Ktilde = tuple(-2*H1[i] - 2*H2[i] + E[i] for i in range(3))
assert tuple(Ktilde[i] + Mroot[i] for i in range(3)) == (0,0,0)

# Upstairs root degrees have a factor two from the finite double cover.
Hpol = tuple(H1[i] + H2[i] for i in range(3))
Apol = Mroot
assert 2 * D(Apol, E) == 2
assert 2 * D(Hpol, E) == 0
k = s.symbols('k', positive=True)
Bbase = tuple((1-k)*Apol[i] + 2*k*Hpol[i] for i in range(3))
assert s.simplify(2 * D(Bbase, E) - 2*(1-k)) == 0
assert s.expand(2*D(barg, E)) == 2  # barg.e=1 on the base central fibre

print('13-dimensional invariant monomial source: PASS (12 nonzero plus node=0)')
print(f'diagonal clearing with n={n}, M={M}: PASS')
print('central factorization w^2-g^2=(w-g)(w+g): PASS')
print('base-blowup chart multiplicities 6 and 3: PASS')
print('central divisor classes and K+M=0: PASS')
print('A.E=2, H.E=0, B_kappa.E=2(1-kappa): PASS')
print('ALL EXACT CHECKS PASSED')
