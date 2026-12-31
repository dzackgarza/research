# Harness fix: the original outer chart loop unpacked two nested coordinate
# pairs as four scalar values and stopped before computing. It now unpacks
# ((X0,X1),(Y0,Y1)). No polynomial input or mathematical assertion changed.
import sympy as sp
x,y,Xc,Yc = sp.symbols('x y X Y')
s,t,u,v = sp.symbols('s t u v')

F = x**2 + x*y + y**2 + x**2*y**2
G = 1 + x**2 + 2*x*y + 3*y**2 + x**2*y**2
f0 = sp.expand(F*G)
H  = x**4 + y**4 + x**3*y + x*y**3 + x**2*y**2 + x**2 + x*y + 2*y**2 + x**2*y**4 + 3*x**4*y**2

def homog(p,d):
    P = sp.Poly(sp.expand(p), x, y); out=0
    for (i,j),c in P.terms():
        out += c * s**(d-i)*t**i * u**(d-j)*v**j
    return sp.expand(out)

def sing_set(pol, tag):
    """distinct singular points of a bihomogeneous form on P1xP1, as canonical keys"""
    pts = {}
    for ((X0,X1),(Y0,Y1)) in [((s,t),(u,v)),((s,t),(v,u)),((t,s),(u,v)),((t,s),(v,u))]:
        xx,yy = sp.symbols('a b')
        Gp = sp.expand(pol.subs({X0:1,X1:xx,Y0:1,Y1:yy}))
        sol = sp.solve([sp.diff(Gp,xx),sp.diff(Gp,yy),Gp],[xx,yy],dict=True)
        for d in sol:
            a,b = sp.simplify(d[xx]), sp.simplify(d[yy])
            # canonical representative: (ratio X1/X0, ratio Y1/Y0) in P1 coordinates
            # chart (X0,X1) means first P1 coord = (X1:X0) = (a : 1) when X0==s ...
            key = None
            if (X0,X1)==(s,t): cx=(a,1)
            else: cx=(1,a)          # chart with t=1 : s/t = 1/x  => x = 1/a
            if (Y0,Y1)==(u,v): cy=(b,1)
            else: cy=(1,b)
            # normalise: represent x = cx[0]/cx[1] unless denominator 0
            def rat(c):
                num,den = c
                if den==0: return ('inf',)
                if num==0: return (0,)
                return sp.nsimplify(sp.simplify(num/den))
            key = (rat(cx), rat(cy))
            if key not in pts: pts[key]=(a,b,(X0,X1,Y0,Y1))
    return pts

for lab,pol in [("f0=FG",homog(f0,4)),("f1=FG+H",homog(f0+H,4)),("f2=FG+2H",homog(f0+2*H,4)),("f_{1/2}",homog(f0+sp.Rational(1,2)*H,4))]:
    pts = sing_set(pol,lab)
    print(lab,"#singular =",len(pts))
    for k in pts: print("    ",k)

# F cap G explicit intersection
print("---- F cap G ----")
sol = sp.solve([F,G],[x,y],dict=True)
pts=[(sp.simplify(d[x]),sp.simplify(d[y])) for d in sol]
print(len(pts), pts)
# tau-pairing: tau(x,y)=(-x,-y); is any of them fixed or a tau-fixed point?
tau = lambda a,b: (-a,-b)
fixed = [(0,0)]
for p0 in pts:
    a,b=p0
    print("   pt",p0,"tau->",tau(a,b), "is tau-fixed?", sp.simplify(a)==0 and sp.simplify(b)==0)
print("---- F,G at tau-fixed points (0,0),(0,inf),(inf,0),(inf,inf) ----")
print("F(0,0)=",F.subs({x:0,y:0}), " G(0,0)=",G.subs({x:0,y:0}))
# (0,inf): set y=1/Y, multiply by Y^2
FY=sp.expand(F.subs(y,1/Yc)*Yc**2); GY=sp.expand(G.subs(y,1/Yc)*Yc**2)
print("F(x=0,y=inf)=",sp.limit(sp.limit(FY,x,0),Yc,0),"  G=",sp.limit(sp.limit(GY,x,0),Yc,0))
FX=sp.expand(F.subs(x,1/Xc)*Xc**2); GX=sp.expand(G.subs(x,1/Xc)*Xc**2)
print("F(x=inf,y=0)=",sp.limit(sp.limit(FX,y,0),Xc,0),"  G=",sp.limit(sp.limit(GX,y,0),Xc,0))
FXY=sp.expand(F.subs({x:1/Xc,y:1/Yc})*Xc**2*Yc**2); GXY=sp.expand(G.subs({x:1/Xc,y:1/Yc})*Xc**2*Yc**2)
print("F(inf,inf)=",sp.limit(sp.limit(FXY,Xc,0),Yc,0),"  G=",sp.limit(sp.limit(GXY,Xc,0),Yc,0))
print("---- tangent cone of f1 at p, and of f0 ----")
for lab,ff in [("f0",f0),("f1",f0+H),("f2",f0+2*H)]:
    P=sp.Poly(ff,x,y)
    # lowest degree part
    dmin=min(sum(m) for m in P.monoms())
    q=sum(c*x**m[0]*y**m[1] for m,c in zip(P.monoms(),P.coeffs()) if sum(m)==dmin)
    print(lab,"ord at p =",dmin,"tangent cone =",sp.factor(q), " nondegenerate?", sp.factor(sp.discriminant(sp.Poly(q,x),x))!=0)
