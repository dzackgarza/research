import sympy as sp

x, y, t = sp.symbols('x y t')
I = sp.I
roots = [sp.Integer(1), sp.Integer(-1), I, -I]
f0 = x**2 + y**2 + x**4 + y**4 + x**4*y**4
ft = f0 + t*x*y

# An element is ('D',s,t): (x,y)->(s*x,t*y), or
# ('E',s,t): (x,y)->(s*y,t*x).
def act(poly, g):
    kind, s, u = g
    if kind == 'D':
        return sp.expand(poly.subs({x:s*x, y:u*y}, simultaneous=True))
    return sp.expand(poly.subs({x:s*y, y:u*x}, simultaneous=True))

def compose(g, h):
    # gh means first h, then g.
    a, s, u = g
    b, v, w = h
    if a == 'D' and b == 'D':
        return ('D', sp.simplify(s*v), sp.simplify(u*w))
    if a == 'D' and b == 'E':
        return ('E', sp.simplify(s*v), sp.simplify(u*w))
    if a == 'E' and b == 'D':
        return ('E', sp.simplify(s*w), sp.simplify(u*v))
    return ('D', sp.simplify(s*w), sp.simplify(u*v))

P = [(k,s,u) for k in ['D','E'] for s in roots for u in roots]
stab0 = [g for g in P if sp.expand(act(f0,g)-f0) == 0]
print('|P| =', len(P), '; |Stab(f0)| =', len(stab0))
print('Stab(f0) =', stab0)
print('square-one in Stab(f0) =', [g for g in stab0 if compose(g,g) == ('D',sp.Integer(1),sp.Integer(1))])

whole_line = []
for g in P:
    difference = sp.Poly(sp.expand(act(ft,g)-ft), x,y,t)
    if all(c == 0 for c in difference.coeffs()):
        whole_line.append(g)
print('Stab(ft) over the whole t-line =', whole_line)

labels = [('D',sp.Integer(1),sp.Integer(1)),
          ('D',sp.Integer(-1),sp.Integer(1)),
          ('D',sp.Integer(1),sp.Integer(-1)),
          ('E',sp.Integer(1),sp.Integer(1)),
          ('E',sp.Integer(-1),sp.Integer(-1))]
tau = ('D',sp.Integer(-1),sp.Integer(-1))
for g in [tau] + labels:
    print('equalizer for', g, ':', sp.expand(act(ft,g)-ft))
