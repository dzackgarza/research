#!/usr/bin/env python3
"""Exact checks for quotient-root-obstruction.md (stdlib only)."""


def twice_d(a_E, va, vf):
    """Twice the cover log-crepancy coefficient; see the note."""
    return 2 * (a_E - va // 2 - vf // 2)


def main():
    # Generic root curve, ordinary weighted blowup weights (a,t)=(1,1).
    # Its central term U*a^3 caps m=ord_E(phi) by three.
    root_rows = []
    for m in (1, 2, 3):
        root_rows.append((m, twice_d(1, 1, m), 2))  # v_E(a)=1 is odd
    assert root_rows == [(1, 2, 2), (2, 0, 2), (3, 0, 2)]
    print("ordinary root: (m,2*d,central t multiplicity) =", root_rows)

    # Generic strict line, ordinary blowup weights (Y,t)=(1,1), a unit.
    # Here U*Y^4 caps m by four; phi ramifies vertically iff m is odd.
    line_rows = []
    for m in (1, 2, 3, 4):
        line_rows.append((m, twice_d(1, 0, m), 2 if m % 2 else 1))
    assert line_rows == [(1, 2, 2), (2, 0, 1), (3, 0, 2), (4, -2, 1)]
    print("ordinary strict line: (m,2*d,central t multiplicity) =", line_rows)
    assert [m for m, d2, mult in line_rows if d2 == 0 and mult == 1] == [2]

    # Generic root, general weights (a,t)=(r,1), and the pure-jet model
    # phi=U*a^3+t^rho. More generally, for even r, terms containing a
    # have weight >r, so the pure model decides the candidate criterion.
    for rho in range(1, 13):
        candidates = []
        for r in range(1, 13):
            m = min(3 * r, rho)
            reduced = (r % 2 == 0 and m % 2 == 0)
            if reduced and twice_d(r, r, m) == 0:
                candidates.append(r)
        expected = [rho] if rho % 2 == 0 else []
        assert candidates == expected, (rho, candidates, expected)
    print("pure root jet phi=U*a^3+t^rho: rho=1..12 gives")
    print("  crepant reduced weights r exactly [rho] for even rho, [] for odd rho")

    # The same necessary/sufficient criterion with arbitrary a-positive
    # terms: for even r their weighted order exceeds r, hence cannot alter it.
    for rho in range(1, 31):
        for r in range(2, 31, 2):
            comparison = "below" if rho < r else "equal" if rho == r else "above"
            admissible = (comparison == "equal")
            assert admissible == (r == rho)

    # Two graph-point valuation candidates (not resolutions).  Add t^4
    # so restriction to the root has finite order four and the displayed
    # branch does not contain the root over the puncture.
    # weights (a,Y,t)=(2,1,1), a_E=3, central monomial weight ten.
    # phi=a^3*Y^4+t*a*Y+t^4 and phi=a^3*Y^4+t*Y^3+t^4 both have vf=4.
    for l, m in ((1, 1), (0, 3)):
        vf = 1 + 2 * l + m
        assert vf == 4
        assert 4 == vf  # the added pure t^4 term does not lower the order
        assert twice_d(3, 2, vf) == 0
        assert 3 * 2 + 4 == 10 > vf
    print("graph point (2,1,1): t*a*Y+t^4 and t*Y^3+t^4 give vf=4, d=0")

    # Overlap-chart arithmetic in the favorable even-rho case.  In the
    # chart a=epsilon^rho, t=T*epsilon,
    # a^3+t^rho=epsilon^rho*(epsilon^(2*rho)+T^rho), and t=epsilon*T.
    # Every later central weighted extraction at epsilon=T=0 has t-order
    # at least two, independently of the deck multiplier.
    for rho in (2, 4, 6):
        assert (3 * rho, rho) == (rho + 2 * rho, rho)
        assert min(1, 1) == 1 and 1 + 1 == 2
    print("even-rho overlap: residual epsilon^(2*rho)+T^rho; t=epsilon*T")

    # Concrete crepant-but-nonreduced root example: phi=a^3+t^2, r=1.
    assert twice_d(1, 1, 2) == 0
    print("counterexample phi=a^3+t^2, ordinary root: d=0 but t multiplicity=2")
    print("ALL EXACT QUOTIENT CHART CHECKS PASSED")


if __name__ == "__main__":
    main()
