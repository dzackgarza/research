# Intended research #669 record — direct Coble theory remains open


AEGS Figure 4 shows one rectangular border at cusp 245, not two. Proposition
4.8 therefore places 245 in the component-preserving single-rectangle case,
with four fixed points on each elliptic double curve and no other fixed
points on the Type II central fibre. The previous exchanged-end premise is
withdrawn.

`@prop:possible-cusp-images(2)` now has the necessary candidate set
{34,35,45,55,245}; only 12,13,14,15 are excluded by the negative-root square
test. This is not a realization theorem.

Assume a regular half-divisor model of the primitive length-one invariant, not
merely an arbitrary Kulikov model. Its Enriques quotient has normalization
W_1 disjoint_union W_2, with a common P^1 conductor carrying four branch
points. Each W_i has four A1 points on its boundary. The local conductor
ideal is non-Cartier, but its double is Cartier; hence K_{W_i}+D_i has exact
local log-Cartier index two. The character of equation (6) proves exact
local dualizing index two for the nonnormal central quotient without adding
D twice.


Separately, AEGS §7.4 and Lemma 6.5(3) at n=4 give
D16:2 = _2B8 subset D10''. The retained normalized Enriques component has
index-two type _2B8; D10'' belongs to the index-one-cover Z', not to a direct
Coble quotient. Proposition 6.1(6) gives exact order two for K_Z+D_Z on the
retained normalized pair: 2(K_Z+D_Z)~0 and K_Z+D_Z not~0. The proof of
Theorem 5.9 recovers the Enriques Type II j-invariant from the actual stable
rational conductor's four marked A1 points via its branched double cover. No
two-isogeny is involved.

The primitive/two-end arithmetic and the sum of the normal degrees still hold;
there is no equivariant equality of the two individual normal degrees now.
The values, Picard ranks, elliptic conductor positivity, and null-curve
classification previously deduced from that equality are removed. The
rectangle-independent total-space vanishing, central section-ring comparison,
and central semiampleness are retained without a normalization or
conductor-degree formula. The old exchanged-end branch-family alternatives
are withdrawn as evidence for 245.

For a chosen specialization, the actual retained gluing and the fourth
branch-point coordinate are still not read off from the bare Type II ray;
Theorem 5.9 proves what those coordinates recover, not what their numerical
value is. A regular direct Coble involution, effective fixed curve, conductor,
dlt quotient, general stable Proj and full component classification remain
open. In terms of #669's A26 labels, @prob:affine-realization,
@prob:algebraic-extension, @prob:dlt-quotient, @prob:stable-proj and
@prob:component-classification remain NOT MET in their required generality.
Only the corrected single-rectangle Enriques local/stable data are supplied
here, under the stated conditional hypotheses and the published
retained-component theorem.

Verification: the focused regression was committed RED at 9439892844 before
correction and is GREEN after correction. Its expanded checks include exact
indices, component types, Theorem 5.9 and block-splice integrity. The exact
local algebra is recomputed. The documentation source checker has 48
pre-existing missing-bibliography findings on untouched pages and none on
the edited report; this is not a global docs pass. No full render, Lean run,
lattice enumeration or engineering suite was run.

Review status: smx5v5ktu (three DeepSeek members) and smx5vjtpd (one Kimi
member) both ended without submitting a finding or verdict. The final
self-contained request smx5vpqav reached its five-minute deadline after one
recorded usage call and produced no submission. These are procedural failures,
not mathematical approval or refutation. No independent check is claimed.
Native Spec Kit run a98601df is blocked_dependency at convergence, and this
correction has not been pushed as independently reviewed. The complete status
is preserved in research/669-rectangle-correction/proof.md. No issue comment
is posted by this read-only connector; this file is the intended record.
