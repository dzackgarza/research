# Problem

In the verified published report at `aeae4bcba91bb35bdbdd98fda8022d9570223bf8`, cusp 245 is classified as a double-rectangle Type II case. Correct every affected statement to the actual AEGS case and prove the consequences for the length-one local quotient, preserving all surviving primitive/Type II arithmetic and all remaining research #669 obligations.

The exact bounded result sought here is: AEGS Figure 4 makes 245 single-rectangled; hence `@prop:possible-cusp-images(2)` admits the five candidates 34, 35, 45, 55, 245; Proposition 4.8 preserves the two end components of the primitive length-one model and gives four fixed points on its elliptic double curve; its normalization and conductor must be computed from that action. Old exchanged-end, elliptic-self-gluing, index and null-curve claims must not survive merely under new wording. A final KSBA contraction or direct Coble action is not claimed unless genuinely proved.

## Focused repair and acceptance plan — native run `a98601df`

1. Correct only the four double-rectangle exclusions in `@prop:possible-cusp-images(2)` to the
   four double rectangles 12, 13, 14, 15. Retain the exact `-2`-root argument;
   add that 245 is allowed by this necessary test. The expected candidate set
   is {34, 35, 45, 55, 245}, not a realization theorem.
2. Replace the exchanged-end normalization by the following conditional
   half-divisor result: if the primitive length-one model is in the scope of
   Proposition 4.8, each end is preserved; its normalized quotient is
   `W_1 disjoint_union W_2`, glued along `D=E/<elliptic involution>` with D
   rational. Prove the four local A1 singularities on each `W_i`, the four
   distinguished branch points, the local log-Cartier index two of
   `K_{W_i}+D_i`, and the local index two of the nonnormal dualizing sheaf.
3. Preserve the primitive/two-end calculation and the d-semistability sum
   `E^2|V_1 + E^2|V_2 = 0`. Remove the former equal-normal-degrees step and
   with it the computed individual self-intersections, Picard/Betti ranks,
   conductor positivity and null-curve alternatives derived from it.
4. Preserve the total-space vanishing and central restriction argument only
   with the corrected two-component normalization and rational conductor;
   remove the elliptic degree-two restriction and its numerical corollaries.
5. Apply the published stable-component classification at its actual scope:
   AEGS §7.4 sends cusp-245 folded Type II components to §6.6; Lemma 6.5(3)
   at n=4 gives `D16:2 = _2B8 subset D10''`. State the index-two component
   type and distinguish `D10''` as the index-one-cover type. This is not a
   direct Coble construction. Proposition 6.1(6) supplies the exact
   order-two retained normalized log class, and Theorem 5.9 supplies the
   general recovery of the Enriques Baily--Borel modulus from four points.
6. Remove the obsolete effective-null-configuration problem and its
   exchanged-end branch artifacts. Replace it with the genuinely remaining
   comparison: for a chosen realization, identify the explicit retained
   boundary/gluing and four branch-point coordinates. Theorem 5.9 already
   recovers the modulus from those points; it does not choose these coordinates
   from the fan. The direct regular Coble action remains separate.

Acceptance: the red regression passes unchanged; no affected claim uses a
free exchanged-end action or infers equal normal degrees at 245; the rendered
PDF and numbered propositions support each local assertion; the remaining
#669 dlt/stable/direct-Coble obligations stay open and unweakened. Run only
the touched-point regression and the source-documentation check; no lattice
enumeration, full render, Lean or engineering suite is used.
