# Notes


1. Published main is `5f5c9ca1cc`. Accepted inputs are primitive/two-end
   arithmetic, preservation under the single-rectangle action, the sum of
   normal degrees, rectangle-independent cohomology, stable type/index, and
   Theorem 5.9's general recovery of the Enriques modulus. The older
   exchanged-end examples and null-family deductions are excluded.
2. The newest issue comments contain an explicit F_4 double-cover end, a
   collapsed complementary end, and an equivariant Ferrand pushout, but their
   own scope says no realization in the marked cusp-245 family, no prescribed
   Coble root, and no regular direct Coble action. They cannot be upgraded to
   the genuine chosen realization required here merely because they exist.
3. AEGS Theorem 4.6 says a general divisor model has the Enriques involution
   through anti-invariance of period and invariant component/gluing data. AE23
   Proposition 5.6 says the Type II j-invariant agrees with the BB modular
   function. These determine/record moduli, not the coordinates of a chosen
   fourth point or an effective null configuration. AE23 Definition 7.14
   introduces lambda-families for Type III and explicitly delays the Type II
   implementation; Definition 7.30 and Proposition 7.33 distinguish nef and
   divisor lambda-families from the needed effective-curve data.
4. AE22 Theorem 8.3 at arXiv 2208.10383 constructs an involution-equivariant
   Type III smoothing and chooses the period. AE22 Section 8H treats Type II
   limits: the mirror polarisation is nef not big; collision classes are
   parabolic and stable surfaces are resolved ADE surfaces. None of these is a
   third regular Coble involution with a prescribed effective alpha_10 root.
5. The exact next specimen is the following restriction on smooth rational
   ends, with no sign/value assumption on E^2: if C is an integral H-null curve
   distinct from E with K_V=-E and H big and nef, then C has exactly one of
   (C^2,E.C)=(-1,1) or (-2,0). In both cases C is smooth rational. Hodge
   index suffices for C^2<0 and the full numerical span to be negative
   definite; C!=E gives E.C>=0, while adjunction gives
   C^2-E.C=2p_a(C)-2. An involution preserving both H and E preserves the set
   and matrix, but does not tell whether specific curves exist. Boundary E
   may only be decided using its own E^2 and H.E in the realization, not a
   universal positivity assertion from the withdrawn E^2=0 model.
6. The Coble action requires more than the reflection w_alpha10. In any model
   carrying actual C9,C10,C11 with the stated intersections, regularity
   violates positive intersection with C9+C10, so either an appropriate
   contraction/dlt modification must precede it or the algebraic-extension
   problem remains. A lattice action alone must not be called regular. What
   remains to identify is the effective marked root, its induced divisor
   model, effective polarisation and null configuration, and a regular
   compatible action on that model/its contraction.


7. Independent published paragraphs used: AEGS Proposition 4.8 and Corollary
   4.9; AEGS Theorems 4.6 and 5.9; AEGS section 6.3 on the family over the
   j-line and section 6.6/Lemma 6.5(3); AE23 Propositions 3.3, 4.9, 4.16(17),
   5.6 and section 7B--7E; AE22 Theorem 8.3 and section 8H. The web search
   provider returned no usable results in two attempts and none are used.

8. The restricted null-curve result is proved at `checks/2-proof.md`.
   On smooth rational ends with K_V=-E and big nef H, the only integral null
   curves C!=E are smooth rational with (-1,1) or (-2,0), and their whole
   numerical span is negative definite. Hodge index is used on H^perp, not a
   finite lattice enumeration. An involution preserving both H and E preserves
   this set. The proof explicitly does not decide whether E itself is null, nor
   choose the retained component or a big nef restriction.
9. This yields a necessary datum, not a realization: the actual component
   polarizations, the effective null configurations with boundary intersections,
   the induced map and conductor pushout, and explicit component periods and
   gluing are required. The fourth point is not selected by a BB recovery
   theorem. If `iota_Co` is required, it must also be a regular algebraic
   involution with its effective fixed curve and preserved ramification on
   that model or its prescribed contraction. No such regular third action is
   inferred from AEGS or the abstract reflection.
10. Verification: independent prose reading in `checks/2-read.md` and finite
   arithmetic recomputation in `checks/2-compute.txt`. The goal remains open
   because the genuine marked realization was not constructed. The next
   artifact records this bounded result and identifies that exact residual
   construction; it does not assert a new KSBA stable limit.
