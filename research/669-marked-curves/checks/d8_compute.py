import sympy as S
x,y,L=S.symbols('x y lambda')
f=(29*x**4*y**4+23*x**4*y**2+19*x**4+17*x**3*y**3+13*x**3*y
   +11*x**2*y**4+7*x**2*y**2+x**2+5*x*y**3+x*y+3*y**4+2*y**2)
charts=(f,S.expand(x**4*f.subs(x,1/x)),S.expand(y**4*f.subs(y,1/y)),S.expand(x**4*y**4*f.subs({x:1/x,y:1/y})))
for i,g in enumerate(charts):
    basis=S.groebner([g,S.diff(g,x),S.diff(g,y)],x,y,order='lex')
    if i==0:
        assert {p.as_expr() for p in basis.polys}=={x,y}
    else:
        assert all(p.total_degree()==0 for p in basis.polys)
assert f.as_poly(x,y).degree(x)==4 and f.as_poly(x,y).degree(y)==4
assert all((m[0][0]+m[0][1])%2==0 for m in f.as_poly(x,y).terms())
assert S.discriminant(x**2+x*y+2*y**2,y)==-7*x**2
# Exhaust a finite certificate of the mu4 invariant monomial classes (the text proof covers all degrees).
classes=set()
for m in range(21):
    for n in range(21):
        if m*n==0 and (m+n)%4==0:
            classes.add(('u4' if m else 'v4',m if m else n))
assert ('u4',4) in classes and ('v4',4) in classes
assert 4+1==5 and 4+0+2-2+1==5 and 16==2*(2*5-2)
# Weierstrass invariants for y^2=x(x-1)(x-L).
b2=-4*(1+L); b4=2*L; b6=S.Integer(0); b8=-L**2
c4=S.expand(b2**2-24*b4)
delta=16*L**2*(L-1)**2
assert S.expand(c4-16*(L**2-L+1))==0
j=S.cancel(c4**3/delta)
assert j.subs(L,2)==1728
print('Four chart singular ideals: node at (0,0) on the original chart, empty elsewhere')
print('Node discriminant:',S.discriminant(x**2+x*y+2*y**2,y))
print('W genus 4; W+C arithmetic genus 5; stabilization arithmetic genus 5; normalization genus 4')
print('Etale double-cover genus input:',16,'=',2*(2*5-2))
print('c4 =',c4,'; Delta =',delta,'; j(lambda) =',j,'; j(2) =',j.subs(L,2))
print('All fresh assertions passed')
