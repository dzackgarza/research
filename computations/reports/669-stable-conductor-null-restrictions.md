# Status

The supported result is a **conditional algebraic restriction on null curves** on
smooth rational ends, not the missing genuine marked realization, retained map,
or gluing. Full research #669 remains open.

# Proposition


Let V be a smooth projective rational surface with K_V=-E for an integral
elliptic curve E, and let H be big and nef on V. For every integral curve C
distinct from E with H.C=0, exactly one of

    (C^2,E.C)=(-1,1)     or     (C^2,E.C)=(-2,0)

holds, and C is smooth rational. Their full intersection matrix is negative
definite. If sigma is an automorphism of V preserving H and E, it preserves the
null set and its intersections.

# Proof

For C different from E, Hodge index gives C^2<0 because H is big, while
integrality gives E.C>=0. Adjunction with K_V=-E reads

    C^2-E.C=2p_a(C)-2.

The left side is at most -1, and the right side is at least -2. The two integer
solutions are precisely those displayed, each with p_a(C)=0, and such a curve
is smooth rational. Linear combinations of the null curves lie in H^perp, where
Hodge index gives negative definiteness. If sigma preserves H and E, then it
preserves H.C=0, C!=E and both intersection products.

This does not require E^2=0 or E to be nef. For C=E, however, E.C=E^2 need not
be nonnegative. Hence the proof makes no assertion about E itself being null.
An actual big nef restriction and the intersections H.E and E^2 must be computed
in a genuine chosen realization before one can decide the conductor map.

# What remains unproved

A solution of `prob:cusp2-245-stable-conductor-comparison` needs a genuine
root-effective realization, not merely monodromy or a generic central-fibre
shape. It must provide its component effective polarizations and complete
null configurations, the normalized map and retained conductor pushout, and
explicit component periods, gluing and fourth-point coordinates. A regular
Coble action requires its lattice action to be realized as a regular algebraic
automorphism on the relevant model or its prescribed contraction, with an
effective fixed curve and preserved ramification. A third involution must not
be inferred from the Enriques/del Pezzo pair or the abstract w_alpha10 class.

The normalized index-two _2B~_8 component type, log-class order two, and the
Theorem 5.9 modulus recovery established at `5f5c9ca1cc` remain unchanged.
Those theorems do not choose the actual component for these new hypotheses or
select a four-point gluing. The missing genuine root-effective marked divisor
model, period parameters and regular compatible action remain the exact
residual construction. All general direct Coble obligations remain open.
