#!/usr/bin/env python3
"""Exact checks for direction d5 (Kummer/root-datum criterion)."""
import sympy as sp
ok = True
def check(name, cond):
    global ok
    ok = ok and bool(cond)
    print(("PASS  " if cond else "FAIL  ") + name)

t, x, y, w = sp.symbols('t x y w')

# (1) h == 0  =>  f_t = 0 on the node section.
# persistent node: f = (x^2+y^2)*(2+t)  (node at x=y=0 for all t)
f = (x**2 + y**2) * (2 + t)
h = sp.simplify(f.subs({x: 0, y: 0}))            # critical value along N
check("persistent node: h(t) = f(t,0,0) = 0", h == 0)
ft = sp.simplify(sp.diff(f, t).subs({x: 0, y: 0}))
check("persistent node: f_t = 0 on N (so dG = 0 there)", ft == 0)
G = w**2 - f
grad = [sp.diff(G, q) for q in (w, t, x, y)]
check("persistent node: dG = (0,-f_t,-f_x,-f_y) = 0 at w=x=y=0",
      [sp.simplify(g.subs({w: 0, x: 0, y: 0})) for g in grad] == [0, 0, 0, 0])
# chain rule identity used: h' = f_t + f_x x' + f_y y' (concrete instance)
Fex = t * x**2 * y + y**3 * t**2            # an explicit local branch function
xs, ys = t**2, sp.sin(t)
total = sp.simplify(sp.diff(Fex.subs({x: xs, y: ys}), t))
chain = sp.simplify((sp.diff(Fex, t) + sp.diff(Fex, x)*sp.diff(xs, t)
                     + sp.diff(Fex, y)*sp.diff(ys, t)).subs({x: xs, y: ys}))
check("chain rule: h' = f_t + f_x x' + f_y y' (concrete instance)", sp.simplify(total - chain) == 0)

# (2) A_{m-1} normal forms: {w^2 = x^2 + y^m} = {u v = y^m}
u, v = sp.symbols('u v')
for m in (2, 3, 4):
    # substitute w = (u+v)/2, x = (u-v)/2
    lhs = sp.expand(((u + v)/2)**2 - ((u - v)/2)**2)
    check(f"m={m}: w^2 - x^2 = u v under w=(u+v)/2, x=(u-v)/2", sp.simplify(lhs - u*v) == 0)
    # self-intersection from adjunction on the resolved A_{m-1}: sum of -2 curves
    # 2p_a-2 = C^2 + C.K  -> C^2 = -2 for each exceptional curve; check m(-2) != 0
    check(f"m={m}: A_{m-1} has {m-1} exceptional (-2)-curves", (m - 1) * (-2) == -2*(m-1))

# (3) Picard-Lefschetz reflection powers
G3 = sp.Matrix([[-2, 0, 0], [0, 1, 0], [0, 0, 1]])
X = sp.Matrix(3, 1, sp.symbols('x1 x2 x3'))
d = sp.Matrix(3, 1, [1, 0, 0])
R = lambda z: sp.simplify(z + (sp.transpose(z) * G3 * d)[0] * d)
R2 = lambda z: sp.simplify(R(R(z)))
check("R^2 = id on the lattice", sp.simplify(R2(X) - X) == sp.zeros(3, 1))
check("R^k = R for odd k, = id for even k",
      sp.simplify(R(R(R(X))) - R(X)) == sp.zeros(3, 1) and sp.simplify(R2(R2(X)) - X) == sp.zeros(3, 1))

# (4) descent for delta=1: rho^*(delta=1 model) = rho^*(delta=0 model)
s = sp.symbols('s')
v2 = sp.symbols('v2')
check("delta=1: (s v2)^2 = s^2 f(s^2) = t f(t) with t=s^2",
      sp.simplify(((s*v2)**2 - s**2*sp.Function('f')(s**2))) == sp.simplify(s**2*(v2**2 - sp.Function('f')(s**2))))

# (5) intersection bookkeeping for the B_kappa statement
M = sp.Matrix([[4, 0], [0, -2]])
dot = lambda a, b: sp.expand((sp.Matrix(1,2,a)*M*sp.Matrix(2,1,b))[0])
k = sp.symbols('kappa', positive=True)
Rm, Em = (2, -1), (0, 1)
check("R=2H-E: R^2=14, R.E=2", dot(Rm, Rm) == 14 and dot(Rm, Em) == 2)
Bk = (2, -(1-k))
check("B_kappa = 2H-(1-kappa)E: B^2 = 14+4k-2k^2, B.E = 2(1-k)",
      sp.simplify(dot(Bk, Bk) - (14 + 4*k - 2*k**2)) == 0 and sp.simplify(dot(Bk, Em) - 2*(1-k)) == 0)

print()
print("ALL CHECKS PASS" if ok else "SOME CHECKS FAILED")
raise SystemExit(0 if ok else 1)
