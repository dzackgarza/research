# Restricted null-curve proposition


Let V be a smooth projective rational surface with K_V=-E for an integral
elliptic curve E and a big, nef divisor class H. If C is an integral curve
different from E with H.C=0, then C is smooth rational and either
(C^2,E.C)=(-1,1) or (C^2,E.C)=(-2,0). Any whole intersection matrix of such
curves is negative definite. If an automorphism sigma of V preserves H and E,
then it preserves this null set and its intersection products.

The proposition does not say whether E itself is null: then E.C=E^2, which
need not be nonnegative. It does not identify a big nef restriction, pick a
retained component, or decide which curves occur in a chosen realization of
the cusp-245 family. No polynomial model or a priori sign of E^2 is assumed.

# Proof

Kulikov/AE Proposition 3.3 supplies K_V=-E at a smooth rational end in the
intended application, but the computation needs only this identity, not a
numerical value of E^2. Since H is big, Hodge index gives C^2<0 for each
integral H-null curve. Since C!=E and E is integral, E.C>=0. Adjunction with
K_V=-E gives

    C^2-E.C=2p_a(C)-2.

The left side is at most -1 and the right side is at least -2. Hence there are
exactly two integral solutions: C^2=-1 and E.C=1, or C^2=-2 and E.C=0. Both
have p_a(C)=0, and an integral curve of arithmetic genus zero is a smooth
rational curve. Beyond these alternatives, every linear combination of the
null curves lies in H^perp, on which Hodge index gives negative definiteness.
This proves the full matrix assertion without enumerating a finite class set.
If sigma preserves H and E, it preserves H.C=0, C!=E, the intersection
products and the pairs (C^2,E.C), so it preserves the whole configuration and
its intersection form.

For the boundary C=E, the quantity E.C is E^2 rather than a sum of
transversal intersections. No positivity or non-contraction conclusion follows
without actually computing E^2 and H.E in the realization. This is precisely
the distinction from the withdrawn equal-normal-degree/exchanged-end case.

# Exact residual construction

A solution of the conductor problem therefore needs a chosen genuine marked
realization, with component effective polarizations and their actual null
configurations, an induced normalized pushout/conductor identification, and
the fourth conductor coordinate. The BB j-invariant and lambda-family
existence discussion do not provide that effective configuration or fourth
coordinate. If the proposed Coble involution is used, the model must further
realize its prescribed lattice action as a regular algebraic involution with
an effective fixed curve and preserved ramification, after any required
contraction. The current monodromy data alone proves none of these. The actual
remaining theorem is thus a root-effective marked realization with all required
regular involutions, component periods and gluing, not another generic
component classification or cohomological section-ring argument.
