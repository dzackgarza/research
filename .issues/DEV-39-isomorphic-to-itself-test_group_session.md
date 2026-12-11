# Bug: DEV-39 — `assert group.is_isomorphic_to(group)` tests weaker notion on an object with itself

## Violated statement

CONTRIBUTING.md `DEV-39`: "Isometry, isomorphism, same genus and same class are equivalence relations weaker than equality, and equality implies every one of them. Assert a weaker notion only between objects that are **not equal** -- two constructions of the same lattice (Cartan against gluing, two decompositions), two lattices of the same genus built differently, two non-equal isomorphic objects."

"`L` is isometric to `L` by definition, so the assertion cannot fail and proves nothing about the isometry code."

## Evidence (file:line)

- `tests/user_simulations/test_group_session.sage:93` — `assert group.is_isomorphic_to(group)` — group is isomorphic to itself by definition; the assertion cannot fail
- `tests/user_simulations/test_group_session.sage:94` — `assert not group.is_isomorphic_to(Groups.C(order + 1))` — this one is valid (comparing different objects), kept for contrast

## Policy search

Rules searched: DEV-39, DEV-02.
Why none applies in favor of the current code: DEV-39 explicitly bans asserting a weaker notion (isomorphism) between equal objects. The assertion at line 93 is `group.is_isomorphic_to(group)` — identical object on both sides — so it cannot fail and proves nothing about the isomorphism code.

## Required fix

Replace line 93 with an isomorphism assertion between two **different** constructions of the same group, or between two non-equal isomorphic groups. For example, construct the same group through two different routes and assert they are isomorphic, or assert isomorphism between two known-non-equal groups that are isomorphic.

## Impact

This assertion passes whether or not the isomorphism code works. It cannot falsify what it claims to verify.

## Related

- Protected-subtree DEV-39 violations in `tests/constructions/` (separate bug report)
- DEV-38 (isinstance ElementType) findings in tests/constructions/ (separate bugs)
