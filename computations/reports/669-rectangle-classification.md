# Cusp 245: the single-rectangle correction

## Published local consequence and open boundary

The false exchanged-end premise at published `aeae4bcba9` is corrected below.
The retained stable Enriques component type is now supplied, and the local
rational conductor and exact local indices are computed. This does not complete
research #669: the explicit total retained gluing and four branch-point
coordinates, regular direct Coble action, general dlt quotient and general
stable Proj and component classification remain open. The retained normalized
log index and the general recovery of the Enriques Baily--Borel modulus are
supplied by Proposition 6.1(6) and Theorem 5.9, respectively. The primitive length-one invariant still
needs the stated regular half-divisor hypothesis for its local quotient
computation; it is not an existence theorem for every smooth Kulikov model.

Citations use author and numbered statement (AEGS Figure 4, Proposition 4.8,
Proposition 6.1, Lemma 6.5(3), Corollary 4.9, Theorem 5.9 and section 7.4; AE Proposition 3.3
and Theorem 3.13). Issue #669's generic acceptance text also requests printed
page locators, while the current citation policy used for this work requests
author and numbered statement without printed-page locators. That conflict is
recorded rather than silently resolved; no new printed-page location is used.

# Proved statement and its boundary

Cusp 245 is single-rectangled in AEGS Figure 4. Consequently:

1. In `@prop:possible-cusp-images(2)`, the necessary candidate list is
   `{34,35,45,55,245}`. Only `12,13,14,15` are excluded by the
   `E_8(2)` norm-divisibility argument. This is not a realization assertion.
2. Suppose a regular half-divisor model in the scope of AEGS Proposition 4.8
   realizes the primitive length-one invariant. Put
   `X_0=V_1 cup_E V_2`. Its Enriques involution preserves both ends and has
   exactly four fixed points on E. With `W_i=V_i/<sigma_i>` and
   `D_i=E/<sigma_i|E>`, the normalization of `Z_0` is `W_1 disjoint_union W_2`;
   the two `D_i` are identified with a common reduced conductor `D=P^1` having
   four distinguished branch points. The smooth Weil divisor `D_i` is not
   Cartier at any of the four A1 points on `W_i`; both `K_{W_i}+D_i` and the
   central dualizing sheaf have local Cartier index exactly two at those points.
3. The conductor's four branch points recover the isomorphism class of E before
   contraction, hence its j-invariant. There is no two-isogeny.
4. The corresponding retained stable Enriques component has index-two type
   `_2 B~_8` in `D~_16:2 = _2B~_8 subset D~_10''`. The last type belongs to
   the index-one cover Z', not to the index-two Enriques cover or to a direct
   Coble quotient. This is the published stable-component classification, not
   the completed stable-conductor descent.

# Proof

AEGS Figure 4 draws one border around 245, compared to two around each of
12,13,14,15. Figure 3 and its following paragraph distinguish the fixed Type II
segment at `(8,6,0)_0` from the flipped segment at `(8,8,0)_0`. Figure 4 identifies
the single rectangles as 245,34,35,45,55 and the double rectangles as
12,13,14,15. The four double rectangles therefore are exactly those excluded by
the square-minus-two obstruction. This proves item 1 without asserting which
members of the necessary set are realized.

Proposition 4.8 assigns component preservation and elliptic involutions with
four fixed points and no other central-fibre fixed points to the single-rectangle
case. Under the regular-model hypothesis, each end is therefore preserved. Each
`D_i=E/<sigma_i|E>` is computed by Riemann--Hurwitz:

    0 = 2g(E)-2 = 2(2g(D_i)-2)+4,

so `g(D_i)=0`. The original gluing identifies the two copies of E equivariantly,
so their quotient boundaries are identified as one conductor. Proposition 4.8's
equation (6), restricted to either branch of `xz=0`, gives the quotient of a
smooth surface chart by `(x,y) -> (-x,-y)`, hence exactly four A1 points on each
normal end. Put `a=x^2`, `b=xy`, `c=y^2`. The completed local invariant ring is
`C[[a,b,c]]/(ac-b^2)`. The conductor on that A1 surface is `(a,b)`, parametrized
by c, while `(a)=2D_i` as divisors. Since `(a,b)` needs two generators modulo
the maximal ideal, D_i is not Cartier at the vertex, while 2D_i is Cartier. The
A1 surface is Gorenstein, so `K_{W_i}+D_i` has exact local Cartier index two.

On the nonnormal central quotient, the dualizing generator is the residue of
`dx wedge dy wedge dz` modulo `d(xz)`. The action in equation (6) negates all
three differentials and leaves xz invariant, hence negates this residue. Its
square descends. If a locally Cartier canonical generator existed, its pullback
would be an invariant unit multiple of the anti-invariant generator on the cover,
where the dualizing sheaf is trivial. Such a unit would be nonzero at the fixed
point and could not be negated. Exact local index two follows. The conductor is
already included by the dualizing adjustment, so it is not added again.

For the precontraction modulus, map three conductor branch points to
`0,1,infinity` and call the fourth lambda. The smooth projective model of
`y^2=x(x-1)(x-lambda)` is the double cover of `P^1` with precisely those four
branch points, and therefore recovers E up to isomorphism.

For the retained component, AEGS section 7.4 sends the folded Type II surfaces
at cusps 2,3,4 to section 6.6. Proposition 4.8's componentwise action and
Corollary 4.9's option of taking the stable anticanonical component before its
quotient remove the exchanged-end objection to using Proposition 6.1 there.
At n=4, Lemma 6.5(3) yields the displayed affine formula. Proposition
6.1(6) makes `_2B~_8` the type on the index-two cover Z, and Proposition
6.1(4) makes `D~_10''` the type on the index-one cover Z'. This supplies the
published retained-component type, not the full map from either precontraction
normal end to that stable component.

Finally, AE Proposition 3.3(2) at an elliptic double curve only gives
`E^2|V_1 + E^2|V_2 = 0`. Since the ends are not exchanged, there is no equivariant
reason for their two summands to be equal. Hence no individual normal degree,
K^2, Betti/Picard rank, or null-curve classification from the exchanged-end
case survives on this basis.


# Retained normalized index and Enriques modulus

For the normalized index-two-cover pair (Z,D_Z) in this same classification,
Proposition 6.1(6) states 2(K_Z+D_Z)~0 and K_Z+D_Z not~0. The log class
therefore has exact order two; this is neither the discarded index-one claim
nor an inference from an arbitrary precontraction normalized end.

The proof of Theorem 5.9's finiteness statement requires recovery of the
Type II j-invariant from the stable pair. It gives two alternatives: an
elliptic double curve, or a P^1 double curve with four distinguished A1
points on a component containing it. In the latter case, the corresponding
j-invariant is that of the double cover of P^1 branched over those points.
The single-rectangle action selects the latter alternative here. Thus the
Enriques Baily--Borel modulus is recovered from the stable four-point
conductor in exactly the published way. No isogeny is involved. A chosen
specialization still requires the actual gluing and the coordinate of its
fourth branch point; neither the bare fan nor this recovery theorem supplies
that coordinate, and the direct Coble stable limit remains a separate
question.
