"""Exact finite calculations for f_t=x^2+y^2+x^4+y^4+x^4*y^4+t*x*y.

Elements (a,b,e) of mu_4^2 rtimes C_2 act by
  e=0: (x,y) -> (i^a*x, i^b*y),
  e=1: (x,y) -> (i^a*y, i^b*x).
All arithmetic below is exact modulo four; no numerical root finding is used.
"""
from collections import defaultdict

Z4 = range(4)
P = [(a,b,e) for a in Z4 for b in Z4 for e in (0,1)]
ID = (0,0,0)
TAU = (2,2,0)
SWAP = (0,0,1)
NSWAP = (2,2,1)
A = (2,0,0)
B = (0,2,0)


def compose(g,h):
    """Return g after h, using direct substitution in both swap cases."""
    a,b,e = g
    c,d,f = h
    if e == 0:
        out = (a+c,b+d)
    else:
        out = (a+d,b+c)
    return (out[0]%4,out[1]%4,e^f)


def affine(g):
    """Affine representation on logarithmic coordinates: (offset, signed permutation)."""
    a,b,e = g
    matrix = ((0,1),(1,0)) if e else ((1,0),(0,1))
    return (a,b),matrix


def exponent_map(g,ij):
    """Return (scalar_power_of_i, new_exponents) for substitution in x^i y^j."""
    a,b,e = g
    i,j = ij
    return ((a*i+b*j)%4, (j,i) if e else (i,j))


def act(g, polynomial):
    """Substitute g into a polynomial with exact complex coefficients as pairs."""
    out = defaultdict(lambda: (0,0))
    for ij,coeff in polynomial.items():
        r,kl = exponent_map(g,ij)
        re,im = coeff
        mult = [(re,im),(-im,re),(-re,-im),(im,-re)][r]
        old = out[kl]
        out[kl] = (old[0]+mult[0],old[1]+mult[1])
    return {ij:c for ij,c in out.items() if c != (0,0)}


def polynomial(t=None):
    """If t is None, return the t-free polynomial and the xy monomial."""
    base = {(2,0):(1,0),(0,2):(1,0),(4,0):(1,0),
            (0,4):(1,0),(4,4):(1,0)}
    xy = {(1,1):(1,0)}
    if t is None:
        return base,xy
    out = dict(base)
    if t:
        out[(1,1)] = (t,0)
    return out


def invariant(g,t):
    """Exact invariance test for t=0 or t=1; symmetry in t makes t=1 generic."""
    return act(g,polynomial(t)) == polynomial(t)


def stabilizer(t):
    return [g for g in P if invariant(g,t)]


def name(g):
    names = {ID:"1",TAU:"tau",SWAP:"s",NSWAP:"tau*s",A:"a=(-1,1)",B:"b=(1,-1)"}
    return names.get(g,str(g))


def order(g):
    h = ID
    for n in range(1,33):
        h = compose(g,h)
        if h == ID:
            return n
    raise AssertionError(g)


def inverse(g):
    h = ID
    for _ in range(order(g)-1):
        h = compose(h,g)
    assert compose(h,g) == ID and compose(g,h) == ID
    return h


def orbits(group, labels):
    unseen = set(labels)
    out = []
    while unseen:
        g = min(unseen)
        orb = {compose(compose(h,g),inverse(h)) for h in group}
        out.append((g,sorted(orb)))
        unseen -= orb
    return out


# Verify associativity, every inverse, and the composition formula against the
# affine signed-permutation representation on coordinates.
for g in P:
    for h in P:
        (og,Ag),(oh,Ah) = affine(g),affine(h)
        offset = tuple((og[i]+Ag[i][0]*oh[0]+Ag[i][1]*oh[1])%4 for i in (0,1))
        matrix = tuple(tuple(sum(Ag[i][k]*Ah[k][j] for k in (0,1)) for j in (0,1)) for i in (0,1))
        assert compose(g,h) == (offset[0],offset[1],1 if matrix == ((0,1),(1,0)) else 0)
        test_poly = {(1,0):(1,2),(0,1):(2,-1),(2,3):(1,0),(4,4):(-1,1)}
        assert act(g,act(h,test_poly)) == act(compose(h,g),test_poly)
        for k in P:
            assert compose(compose(g,h),k) == compose(g,compose(h,k))
    assert compose(g,inverse(g)) == ID
    assert compose(inverse(g),g) == ID

assert len(P) == 32
assert set(stabilizer(1)) == {ID,TAU,SWAP,NSWAP}
assert set(stabilizer(0)) == {ID,TAU,SWAP,NSWAP,A,B,(0,2,1),(2,0,1)}
assert all(order(g) <= 2 for g in [ID,TAU,SWAP,NSWAP,A,B])
assert order((0,2,1)) == 4
assert order((2,0,1)) == 4
square_one = [g for g in P if order(g) <= 2]
assert len(square_one) == 8

generic_labels = [g for g in stabilizer(1) if g != TAU and order(g) <= 2]
central_labels = [g for g in stabilizer(0) if g != TAU and order(g) <= 2]
assert set(generic_labels) == {ID,SWAP,NSWAP}
assert set(central_labels) == {ID,SWAP,NSWAP,A,B}

print("square-one elements of P:", [name(g) for g in square_one])
print("generic stabilizer:", [name(g) for g in stabilizer(1)])
print("central stabilizer:", [name(g) for g in stabilizer(0)])
print("generic enhancement labels (Coble deck excluded):", [name(g) for g in generic_labels])
print("central enhancement labels (Coble deck excluded):", [name(g) for g in central_labels])
for t in (1,0):
    G = stabilizer(t)
    labels = central_labels if t == 0 else generic_labels
    print("t =",t)
    for g,orb in orbits(G,labels):
        cent = [h for h in G if compose(h,g) == compose(g,h)]
        assert len(cent)*len(orb) == len(G)
        print("  label",name(g),"orbit",[name(x) for x in orb],
              "centralizer",[name(h) for h in cent])

base,xy = polynomial(None)
for g in (A,B):
    assert act(g,base) == base
    assert act(g,xy) == {(1,1):(-1,0)}
print("special-label equation verified: f_t o a = f_t o b = f_t - 2*t*x*y")
