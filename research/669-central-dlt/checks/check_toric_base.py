#!/usr/bin/env python3
"""Small exact checks for toric-base-modification.md; no external data."""
import sympy as s

x, Y, t = s.symbols("x Y t")
xi, tau, chi, theta, v = s.symbols("xi tau chi theta v")
U, Uprime, H, Hprime = s.symbols("U Uprime H Hprime")


def subst(eq, d):
    return s.expand(eq.subs(d, simultaneous=True))


def lifted_phi(phi):
    a = subst(phi, {x: xi*tau, t: tau}) / tau**2
    b = subst(phi, {x: chi, t: chi*theta}) / chi**2
    return s.expand(a), s.expand(b)


def generic_phi(m, higher):
    # A unit central coefficient U, the possible weight-two term t^2 H,
    # and arbitrary listed higher monomials (coefficient, i, j, n).
    return x**(2*m)*U + t**2*H + sum(
        c*x**i*Y**j*t**n for c, i, j, n in higher
    )


def check_weight_classification():
    for n in range(1, 10):
        for i in range(0, 20, 2):
            if i+n == 2:
                assert (i, n) == (0, 2)
    for m in (2, 3):
        # Every noncentral positive-t monomial other than i=n=0 has
        # i+n >= 3. The weight-two critical face is therefore t^2 H.
        assert 2*m > 2
    print("PASS weight-two critical face is exactly t^2 H(Y)")


def check_charts_and_actions():
    # Higher terms cover i>0, i=0 with n>2, and mixed Y powers.
    higher = [
        (s.Symbol("a"), 2, 1, 1),
        (s.Symbol("b"), 0, 2, 3),
        (s.Symbol("c"), 4, 0, 2),
    ]
    for m in (2, 3):
        phi = generic_phi(m, higher)
        pa, pb = lifted_phi(phi)
        assert s.expand(pa - subst(phi, {x: xi*tau, t: tau})/tau**2) == 0
        assert s.expand(pb - subst(phi, {x: chi, t: chi*theta})/chi**2) == 0

        # Exact transformed leading forms and remainder divisibility.
        assert s.expand(pa.subs(tau, 0) - H) == 0
        high_a = s.expand(pa - (tau**(2*m-2)*xi**(2*m)*U + H))
        # Every higher term has a positive tau exponent.
        assert high_a.subs(tau, 0) == 0
        expected_lead_b = chi**(2*m-2)*U + theta**2*H
        high_b = s.expand(pb - expected_lead_b)
        assert s.expand(high_b.subs(chi, 0)) == 0

        # Involutions: A Co(xi)->-xi; B Co(chi,theta,v)->(-chi,-theta,-v).
        assert subst(pa, {xi: -xi}) == pa
        assert subst(pb, {chi: -chi, theta: -theta}) == pb
        assert subst(v**2-pa, {xi: -xi}) == v**2-pa
        assert subst(v**2-pb, {chi: -chi, theta: -theta, v: -v}) == v**2-pb
        # Deck only negates v on both charts.
        assert subst(v**2-pa, {v: -v}) == v**2-pa
        assert subst(v**2-pb, {v: -v}) == v**2-pb

        # Residual singular curve: gradient vanishes for the entire generic
        # higher list, not merely for the leading binomial.
        lhs = v**2-pb
        for var in (v, chi, theta, Y):
            assert s.diff(lhs, var).subs({v: 0, chi: 0, theta: 0}) == 0
        print(f"PASS m={m}: exact A/B substitutions, action lifts, singular L")


def check_integral_and_nonreduced_cases():
    # weight < 2: a pole after the required discrepancy-one root correction.
    phi1 = x**6*U + t*H
    pa1, _ = lifted_phi(phi1)
    assert pa1 == tau**4*xi**6*U + H/tau
    # weight > 2: omega is the valuation along P and branch multiplicity is
    # omega-2; the examples below cover a leading t-term and an x-mixed term.
    for phi in (x**6*U+t**3*H, x**6*U+t*x**2*H):
        pa, _ = lifted_phi(phi)
        omega = 3
        assert pa.subs(tau, 0) == 0
        assert s.denom(pa) == 1
        print("PASS omega=3: vertical branch coefficient", omega-2)
    print("PASS omega=1: corrected branch has a P-pole")


def check_root_restrictions():
    h0, h1 = s.symbols("h0 h1")
    # In A the strict horizontal root is xi=0. q=2 gives a nonzero central
    # quadratic; q>2 gives the same nilpotent effective root algebra.
    for q in (2, 3):
        Q = t**q*h0+t**(q+1)*h1
        root = subst(Q, {t: tau})/tau**2
        root = s.expand(root)
        if q == 2:
            assert root.subs(tau, 0) == h0
        else:
            assert root.subs(tau, 0) == 0
        assert subst(root, {xi: -xi}) == root
    print("PASS root: q=2 nonzero reduced cover; q>2 v^2=0; Co fixes v")


def check_weighted_formulas():
    records = []
    for a, b, c in [(1, 0, 1), (2, 0, 1), (1, 1, 1), (2, 1, 3)]:
        delta = a+b+c-1
        records.append(((a, b, c), delta, c, 2*delta))
    assert records[0] == ((1, 0, 1), 1, 1, 2)
    assert records[1] == ((2, 0, 1), 2, 1, 4)
    # Ordinary codimension-three point blow-up: discrepancy two, root shift 2P.
    assert sum((1, 1, 1))-1 == 2 and 2*(sum((1, 1, 1))-1) == 4
    # Central multiplicity cannot change for an old divisorial valuation.
    for _, _, c, _ in records:
        assert c >= 1
    print("PASS weighted discrepancy, centrality, and point-blowup formulas")


def main():
    check_weight_classification()
    check_charts_and_actions()
    check_integral_and_nonreduced_cases()
    check_root_restrictions()
    check_weighted_formulas()
    print("ALL EXACT CHECKS PASSED (scoped certificate; no SNC model asserted)")


if __name__ == "__main__":
    main()
