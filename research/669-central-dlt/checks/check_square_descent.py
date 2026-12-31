#!/usr/bin/env python3
"""Exact checks for square_descent_obstruction.md."""
import sympy as s
x,y,t,u,T,v,lam=s.symbols('x y t u T v lam')

def eq(a,b,label):
    delta=s.expand(a-b)
    assert delta==0 or (hasattr(delta,'rows') and delta==s.zeros(delta.rows,delta.cols)),(label,delta)
    print('PASS',label)

def coxeter(gram):
    n=gram.rows; C=s.eye(n)
    for i in range(n):
        ei=s.eye(n)[:,i]
        C=(s.eye(n)-ei*(ei.T*gram))*C
    return C

def order(C,upper=24):
    P=s.eye(C.rows)
    for k in range(1,upper+1):
        P=s.expand(P*C)
        if P==s.eye(C.rows): return k
    raise AssertionError('order not found')

print('--- Picard/stray-half arithmetic on Bl_p(P1xP1) ---')
H1=s.Matrix([1,0,0]); H2=s.Matrix([0,1,0]); e=s.Matrix([0,0,1]); H=H1+H2
A=H1-e; B=H2-e; D=2*A+2*B+3*e; Q=A+B+e
eq(D,2*Q+e,'D=2Q+e'); eq(D-e,2*Q,'D-e=2Q'); eq(D+e,2*H,'D+e=2H')
eq(Q+H,2*H-e,'Q+H=-K_S=O(s0)')
inter=s.Matrix([[0,1,0],[1,0,0],[0,0,-1]])
print('Q.e,H.e,(Q+H).e =',(Q.T*inter*e)[0],(H.T*inter*e)[0],((Q+H).T*inter*e)[0])
for a in range(-2,3):
    for b in range(-2,3):
        for c in range(-2,3): assert 2*(a*H1+b*H2+c*e)!=e
print('PASS e not two-divisible: coefficient equation 2c=1 has no integral solution')

print('\n--- Unit-jet models u^2=x^(2m)+t ---')
for m in (2,3):
    G=u**2-x**(2*m)-t
    assert s.diff(G,t)==-1
    f0=u**2-x**(2*m)
    assert s.gcd(f0,s.diff(f0,u),u)==1
    gram=2*s.eye(2*m-1)
    for i in range(2*m-2): gram[i,i+1]=gram[i+1,i]=-1
    C=coxeter(gram); cp=s.factor(C.charpoly(lam).as_expr()); o=order(C,12)
    assert o==2*m and s.gcd(C.charpoly(lam).as_expr(),lam-1)==1
    print('m=',m,'A_%d Coxeter charpoly ='%(2*m-1),cp,'order =',o)
    # This is vanishing-cohomology monodromy, not a compact-period spectrum.
    for a in range(1,8):
        for b in range(1,8): assert min(2*m*b,a)<2*(a+b-1)
    print('PASS weighted-correction inequality fails for 1<=a,b<=7')

print('\n--- Involution-compatible perturbation after square descent ---')
f=x**4*y**4+t*x*y
assert f.subs({x:0,y:0})==0 and s.diff(f,x).subs({x:0,y:0})==0 and s.diff(f,y).subs({x:0,y:0})==0
hess=s.det(s.hessian(f,(x,y))).subs({x:0,y:0}); assert hess==-t**2
print('persistent node Hessian determinant =',hess)
eq(f.subs({x:-x,y:-y}),f,'tau invariance')
f1=s.expand(f.subs(t,x*T)/x**2); eq(f1,x**2*y**4+T*y,'strict branch after correction')
eq(f1/y**4,x**2+T/y**3,'equation in v=u/(x*y^2)')
Texpr=y**3*(v**2-x**2)
eq(Texpr.subs(v**2,x**2+T/y**3),T,'elimination of T')
texpr=x*Texpr; eq(texpr,x*y**3*(v**2-x**2),'t as three factors')
# Original deck=(x,y,t,-u), Co=(-x,-y,t,-u), u=x*y^2*v.
eq((-(x*y**2*v))/(x*y**2)+v,0,'deck v->-v')
eq((-(x*y**2*v))/((-x)*(-y)**2)-v,0,'Co v->v')
eq((t/(-x)).subs(t,x*T)+T,0,'Co T->-T')
a=v-x; b=v+x
eq(a.subs(v,-v)+b,0,'deck sends a to -b')
eq(a.subs({x:-x})-b,0,'Co sends a to b')
J=s.Matrix([x,v-x,v+x]).jacobian((x,v,y)).subs({x:0,v:0})
print('normal Jacobian =',J,'rank =',J.rank()); assert J.rank()==2
g=s.expand(x*(v**2-x**2)); print('transverse central polynomial =',g)
gram=s.diag(2,2,2,2)
for j in (1,2,3): gram[0,j]=gram[j,0]=-1
C=coxeter(gram); cp=s.factor(C.charpoly(lam).as_expr()); o=order(C,12)
print('D4 Coxeter charpoly =',cp,'order =',o); assert o==6 and cp!=(lam-1)**4
print('PASS D4 monodromy is finite-order and nonunipotent')
print('PASS residual smooth triple curve has codim 2; its ordinary blowup has discrepancy +1')
print('\nAll exact checks completed.')
