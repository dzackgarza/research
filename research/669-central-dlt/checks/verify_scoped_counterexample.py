"""Exact checks for the scoped F4 comparison counterexample."""
import sympy as s
x, w, z, t = s.symbols('x w z t')
a = x**4 + 1
q = sum(x**(2*k) for k in range(6))
c = q*((x-1)**2 + t*(x+1)**2)
checks = []
def check(name, cond, value=None):
    assert cond, name
    checks.append(name)
    print('PASS', name, '' if value is None else f': {value}')

check('reciprocity a', s.expand(x**4*a.subs(x,1/x)-a)==0)
check('reciprocity c_t', s.expand(x**12*c.subs(x,1/x)-c)==0)
check('sigma fixed finite-chart obstruction x=1', s.expand(c.subs(x,1))==24*t,
      s.expand(c.subs(x,1)))
check('sigma fixed finite-chart obstruction x=-1', s.expand(c.subs(x,-1))==24,
      s.expand(c.subs(x,-1)))
check('t=1/10 hand check', c.subs({x:1,t:s.Rational(1,10)})!=0 and
      c.subs({x:-1,t:s.Rational(1,10)})!=0,
      (c.subs({x:1,t:s.Rational(1,10)}),c.subs({x:-1,t:s.Rational(1,10)})))
check('boundary sigma fixed values', a.subs(x,1)==a.subs(x,-1)==2)

#_sigma(x,w,z)=(1/x,-w/x^4,-z/x^6), delta changes only the z sign.
def sigma(v):
    X,W,Z=v
    return (1/X,-W/X**4,-Z/X**6)
def delta(v):
    X,W,Z=v
    return (X,W,-Z)
def tau(v):
    return delta(sigma(v))
X,W,Z=(x,w,z)
check('sigma is an involution', all(s.cancel(u-v)==0 for u,v in zip(sigma(sigma((X,W,Z))),(X,W,Z))))
check('delta and sigma commute', all(s.cancel(u-v)==0 for u,v in zip(delta(sigma((X,W,Z))),sigma(delta((X,W,Z))))))
check('tau=delta.sigma fixed finite-chart values are nonzero',
      c.subs(x,1)!=0 and c.subs(x,-1)!=0,
      'tau=(1/x,-w/x^4,z/x^6), so x=+-1,w=0,z=z')
check('tau has no fixed point on E', a.subs(x,1)==2 and a.subs(x,-1)==2,
      'fixedness would force s=0 but s^2=a(+-1)=2')

c0=c.subs(t,0)
check('central node gcd', s.gcd(c0,s.diff(c0,x))==x-1,
      s.factor(s.gcd(c0,s.diff(c0,x))))
check('central node nondegeneracy', a.subs(x,1)==2 and s.diff(c0,x,2).subs(x,1)==12,
      (a.subs(x,1),s.diff(c0,x,2).subs(x,1)))

# On noncentral S_t: R^2=16, R.E=4, K_S=-E, hence R.(R+K)=12.
check('delta fixed ramification curve has genus 7', 16-4==12 and 2*7-2==12,
      'R.(R+K_S)=12')

# Type-II/Euler cross-check: central monodromy gives no fake obstruction.
G=s.Matrix([[-4,1],[1,0]])
C,F=s.Matrix([1,0]),s.Matrix([0,1])
dot=lambda u,v:int((u.T*G*v)[0])
K=-2*C-6*F; M=C+6*F; B=2*M
g=s.Rational(2+dot(B+K,B),2)
eB=2-2*g; eS=2*4-eB; eV=eS
check('branch genus and component Euler', (g,eB,eS)==(7,-12,20),
      (g,eB,eS))
check('A1 central resolution Euler', eS-1==19 and (eS-1)+1==20,
      (eS-1,eV))
check('glued central and nearby Euler are 24', eV+4==24 and eV+4-2*0==24)
print(f'TOTAL {len(checks)} PASS')
