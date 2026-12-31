"""Exact cusp-five Type II rays in Sterk/AEGS coordinates.

Run with /opt/math/bin/python computations/reports/coble_650-cusp-five-typeii-rays.py. The geometric definitions are
reloaded read-only from the deposited Sterk reconstruction; all enumeration,
orbit, survival, and vector assertions are performed here.
"""
from sage.all import *

SOURCE = "computations/scripts/sterk-enriques-cusps/sterk_cusp_diagrams.sage"
text = open(SOURCE).read()
for call in ("report", "primitivity_report", "qrank_report", "rank_condition_report"):
    target = "\n%s()\n" % call
    assert text.count(target) == 1
    text = text.replace(target, "\npass  # disabled in this independent audit\n")
ns = {"__name__": "sterk_reconstruction_readonly"}
exec("from sage.all import *", ns)
exec(compile(text, SOURCE, "exec"), ns)
roots = ns["cusp_2e2fa1"]()
M = ns["gram_of"](roots)
ip = ns["ip"]
eta = 2*ns["e"] + 2*ns["f"] + ns["abar"][0]
delta = ns["e"] - ns["f"]
assert roots[10] == -delta
r12 = roots[11]
assert all(ip(eta, r) == 0 for r in roots)
f0 = QQ(1)/4*(ns["e"]+ns["f"]) - QQ(1)/16*eta
ipq = lambda x,y: vector(QQ,x)*ns["GRAM"].change_ring(QQ)*vector(QQ,y)
assert ipq(f0,f0) == 0 and ipq(f0,eta) == 1 and ipq(f0,delta) == 0

def coxeter_weight(x):
    return {QQ(0):2, QQ(1)/4:3, QQ(1)/2:4, QQ(3)/4:6, QQ(1):"infinity"}[x]
G = Graph(loops=False, multiedges=False)
G.add_vertices(range(14))
classes = {}
for i in range(14):
    classes.setdefault(int(M[i,i]), []).append(i)
for i in range(14):
    for j in range(i+1,14):
        if M[i,j]:
            x = QQ(M[i,j])**2/(QQ(M[i,i])*QQ(M[j,j]))
            G.add_edge(i,j,coxeter_weight(x))
partition = [classes[k] for k in sorted(classes)]
action = G.automorphism_group(partition=partition, edge_labels=True, algorithm="sage")
assert action.order() == 8
for g in action:
    assert all(M[g(i),g(j)] == M[i,j] for i in range(14) for j in range(14))

parabolics = ns["maximal_parabolic_subdiagrams"](M, rank=8)
assert len(parabolics) == 13
sets = [frozenset(S) for S, comps in parabolics]
remaining = list(sets)
orbits = []
while remaining:
    rep = remaining[0]
    orbit = {frozenset(g(i) for i in rep) for g in action}
    assert orbit <= set(sets)
    remaining = [S for S in remaining if S not in orbit]
    orbits.append((rep, sorted(orbit, key=lambda S: sorted(S))))
assert len(orbits) == 5

irrelevant = {6,8,10,11,12,13}  # printed labels 7,9,11,12,13,14
def survives(S):
    comps = ns["components"](M, sorted(S))
    return all(not set(comp) <= irrelevant for comp in comps)

def component_radical(comp):
    answer = ns["isotropic_vector_of"](M, roots, comp)
    assert answer is not None
    v, content = answer
    assert v != "non-integral"
    v = vector(ZZ, v)
    v = v/gcd(list(v))
    assert ip(v,v) == 0 and ip(v,eta) == 0
    assert all(ip(v,roots[i]) == 0 for i in comp)
    return v

assert all({g(i) for i in irrelevant} == irrelevant for g in action)
assert sum(survives(S) for S in sets) == 10
assert sum(all(survives(S) for S in orbit) for rep,orbit in orbits) == 3
print("action order", action.order(), "; parabolics", len(parabolics), "; orbits", len(orbits))
for k,(rep,orbit) in enumerate(orbits,1):
    S0, comps0 = next((S,comps) for S,comps in parabolics if frozenset(S) == rep)
    types = [ns["affine_name"](M,comp) for comp in comps0]
    published = {1:"A~7 + A~1", 2:"C~8", 3:"C~6 + C~2", 4:"B~3 + B~3 + C~2", 5:"C~4 + C~4"}
    print("\nORBIT", k, "published cusp-five type", published[k], "(helper normalization", types, ")", "size", len(orbit), "survives", survives(rep))
    print("representative printed labels", [i+1 for i in sorted(rep)])
    print("components", [[i+1 for i in comp] for comp in comps0])
    print("contains delta wall and r12 wall", 10 in rep, 11 in rep)
    print("orbit survives uniformly", all(survives(S) for S in orbit))
    for comp in comps0:
        v = component_radical(comp)
        pairings = [ip(v,r) for r in roots]
        if all(x <= 0 for x in pairings):
            v = -v
            pairings = [-x for x in pairings]
        print("radical for", [i+1 for i in comp], "=", list(v))
        print("  primitive", gcd(list(v)) == 1, "square", ip(v,v), "eta pairing", ip(v,eta))
        print("  pairings labels 1..14", pairings)
        print("  all nonnegative", all(x >= 0 for x in pairings),
              "delta,r12 pairings", ip(v,delta), ip(v,r12))
print("\nIRRELEVANT INVARIANCE/SURVIVORS")
for g in action:
    print("g irrelevant image", sorted(g(i) for i in irrelevant))
for k,(rep,orbit) in enumerate(orbits,1):
    print(k, [( [i+1 for i in sorted(S)], survives(S)) for S in orbit])

print("tube partner f0 square, eta pairing, delta pairing:", ipq(f0,f0), ipq(f0,eta), ipq(f0,delta))
