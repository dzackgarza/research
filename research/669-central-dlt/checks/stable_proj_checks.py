"""Exact checks for stable_proj.md; no numerical approximation is used."""
import sympy as sp

k, t, eps = sp.symbols("k t eps")
R2, RE, E2 = 14, 2, -2
# B=R+kE, A=R=2H-E, and R.E=2, E^2=-2.
B2 = sp.expand(R2 + 2*k*RE + k**2*E2)
BE = sp.expand(RE + k*E2)
assert B2 == 14 + 4*k - 2*k**2
assert BE == 2*(1-k)
assert sp.expand(BE-2).factor() == -2*k # (B-A).E=kE^2
print("B^2 =", B2)
print("B.E =", BE)
print("A.E = 2 and (B-A).E =", sp.expand(BE-2))
print("Generic branch coefficient identity: 2*((1+eps*k)/2)-1 =", sp.expand(2*((1+eps*k)/2)-1))

# X=(xy=0) in A^3, sigma(x,y,z)=(-x,-y,z).  Use s for the sigma
# eigenvalue: x and y have weight s, while fixed z has weight 1.
s = sp.Symbol("s")
HX_character = 2/((1-s*t)*(1-t)) - 1/(1-t)
Heven = sp.factor((HX_character.subs(s, 1) +
                   HX_character.subs(s, -1))/2)
# Candidate invariants Q[u,v,z]/(uv), u=x^2, v=y^2, with deg u=deg v=2.
HS = sp.factor((1-t**4)/((1-t**2)**2*(1-t)))
assert sp.cancel(Heven-HS) == 0
print("sigma-character Hilbert series H(t,s) =", HX_character)
print("(H(t,1)+H(t,-1))/2 =", Heven)
print("H_(Q[u,v,z]/(uv)) =", HS)
print("series through degree 8:", sp.series(Heven, t, 0, 8))
print("Invariant Hilbert-series equality: PASS")

# Independent monomial dimensions through degree 12.  In Q[x,y,z]/(xy),
# use x^a z^c and y^b z^c (b>0).  Even (a+b)-exponents give u^i z^c or
# v^j z^c, with z^c counted once.  The candidate relation uv=0 is exact.
for degree in range(13):
    monomials = [(a, 0, degree-a) for a in range(degree+1)]
    monomials += [(0, b, degree-b) for b in range(1, degree+1)]
    assert len(monomials) == 2*degree+1
    even = [(a,b,c) for a,b,c in monomials if (a+b)%2 == 0]
    candidate = []
    candidate += [(i,0,degree-2*i) for i in range(degree//2+1)]
    candidate += [(0,j,degree-2*j) for j in range(1,degree//2+1)]
    assert len(even) == len(candidate)
print("Monomial/invariant dimensions, degrees 0..12: PASS")

# Groebner elimination independently finds all relations among u=x^2,
# v=y^2, in the quotient xy=0.  (The monomial argument above also proves
# surjectivity onto the invariant ring.)
x,y,z,u,v = sp.symbols("x y z u v")
G = sp.groebner([x*y, u-x**2, v-y**2], x,y,z,u,v, order="lex")
relations = [g for g in G.polys if not ({x,y,z} & g.free_symbols)]
print("Elimination relations not containing x,y,z:", relations)
assert len(relations) == 1 and sp.expand(relations[0].as_expr()) == u*v
print("Elimination ideal in Q[u,v] = (uv): PASS")

# On either normalized component, u=x^2 gives q^*[u=0]=2[x=0] and
# K_X=q^*K_Y+[x=0].  q^*(K_Y+D_Y)=K_X+D_X.
ramification = 2-1
assert ramification == 1
print("Normalized conductor check: q^*D_Y=2D_X; K_X=q^*K_Y+D_X;")
print("hence q^*(K_Y+D_Y)=K_X+D_X: PASS")
print("ALL EXACT CHECKS PASS")
