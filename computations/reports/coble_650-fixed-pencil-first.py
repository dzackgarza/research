import sympy as sp

x,y = sp.symbols('x y')

# bidegree (2,2) forms: sum a_ij x^i y^j, 0<=i,j<=2
def homog22(p):
    # bihomogenize to bidegree (2,2) in (s:t)x(u:v): s^(2-i)t^i u^(2-j)v^j
    P = sp.Poly(sp.expand(p), x, y)
    s,t,u,v = sp.symbols('s t u v')
    out = 0
    for (i,j),c in P.terms():
        out += c * s**(2-i)*t**i * u**(2-j)*v**j
    return sp.expand(out)

def homog44(p):
    P = sp.Poly(sp.expand(p), x, y)
    s,t,u,v = sp.symbols('s t u v')
    out = 0
    for (i,j),c in P.terms():
        out += c * s**(4-i)*t**i * u**(4-j)*v**j
    return sp.expand(out)

s,t,u,v = sp.symbols('s t u v')

def singular_points(Fpoly, deg, label, uv_deg=None):
    """Fpoly: bihomogeneous form of bidegree (deg,deg) in s,t,u,v.
    Return list of singular points as tuples of chart coords, plus chart name."""
    res = []
    charts = [((s,t),(u,v)), ((s,t),(v,u)), ((t,s),(u,v)), ((t,s),(v,u))]
    for (X0,X1),(Y0,Y1) in charts:
        # chart: X0=1, Y0=1 ; coordinates xx = X1/X0, yy = Y1/Y0
        xx, yy = sp.symbols('xx yy')
        sub = {X0:1, X1:xx, Y0:1, Y1:yy}
        G = sp.expand(Fpoly.subs(sub))
        eqs = [sp.expand(sp.diff(G,xx)), sp.expand(sp.diff(G,yy)), G]
        sol = sp.solve(eqs, [xx,yy], dict=True)
        for d in sol:
            if d.get(xx)==sp.zoo or d.get(yy)==sp.zoo: continue
            res.append((label, str((X0,X1,Y0,Y1)), sp.nsimplify(d[xx]), sp.nsimplify(d[yy])))
    return res

# ---- F: node at p=(0,0), nothing else
F = x**2 + x*y + y**2 + x**2*y**2
G = 1 + x**2 + 2*x*y + 3*y**2 + x**2*y**2
f0 = sp.expand(F*G)
H  = x**4 + y**4 + x**3*y + x*y**3 + x**2*y**2 + x**2 + x*y + 2*y**2 + x**2*y**4 + 3*x**4*y**2
f1 = sp.expand(f0 + H)

Fb, Gb, f0b, f1b = homog22(F), homog22(G), homog44(f0), homog44(f1)

for pol,lab,dg in [(Fb,'F',2),(Gb,'G',2),(f0b,'f0=FG',4),(f1b,'f1=FG+H',4)]:
    pts = singular_points(pol,dg,lab)
    print(lab, "num singular:", len(pts))
    for q in pts: print("   ", q)
