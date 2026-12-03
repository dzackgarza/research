# Proposed input-gap analysis for review (not yet an acceptance claim)

## Existing established construction

Start with a supplied stable family and log-section comparison on the accepted section-ring model. The invariant quotient $\bar{\mathcal V}^{\rm inv}=\operatorname{Proj}_A(\mathscr R^G)$ has all of the following properties (the proof is in `research/669-central-dlt/checks/stable_proj.md`):

* flat projectivity and finite generation by Reynolds splitting and Noether's theorem;
* arbitrary corresponding base change, including the closed field and ramified extensions, with central geometric fibre $V_0=X_0/G$;
* relatively ample descended log class;
* a nonzero effective specialized one-cycle of fixed-root degree $2(1-\kappa)>0$.

This is the strongest current direct geometric statement. It does not supply a normalized marked component decomposition or gluing. It also does not state the genus, purity or irreducibility of that cycle.

## Exact supporting theorem that survives

The normalized-cover identity is
$$K_{X^\nu}+C_X+\Delta^\nu=\widetilde q^{\,*}(K_{V^\nu}+C_V+\Gamma^\nu).$$
For a demi-normal geometric quotient with an effective boundary obtained by extending the complete central branch divisorially, finite-cover discrepancy comparison supplies slc and ampleness. Moreover the generic coefficient is exactly
$$K_X+\epsilon(\mathcal R+\kappa\mathcal E)
 =q^*\!\left(K_V+\epsilon\mathcal W+\frac{1+\kappa\epsilon}{2}\mathcal C\right).$$
These statements are not sufficient to identify the zero-degree pushout's normalization: the actual $\Gamma$ and every prime of the central conductor and normalized cover must be known.

## Which present accepted family is missing

The accepted fine one-node family does provide regular generic involutions, polarization, and effective specialization of a fixed root. But #669 still must supply the following geometric inputs at its actual zero-degree Type II end:

1. the complete central fixed locus including every newly acquired ramification prime and its coefficient, not merely closures of the old labeled branch;
2. the normalized conductor on each component, including every pinched or nonreduced branch, and its different;
3. the actual normalized marked components and their gluing involutions, not the abstract F4 component or its period;
4. the two coefficient-specific stable contractions of these normalized data and an identification with the actual relative log canonical models on every trait.

Without these inputs, `prop:coble-normalized-graph-fibre-criterion` cannot be used: its exceptional-locus criterion concerns actual normalized comparison points, not a partial usual central pair or an arithmetic period. No positive-dimensional fibre is established by merely varying that period either; the normalized polarized component data must vary.

## Nonreduced branch warning

The exchanged $t=yz$ chart has normalized cover conductor upstairs but $D_Z=0$ downstairs while the flat old branch specializes as $2L$. Therefore one cannot declare its normalized different from the generic formula. That example does not violate adaptedness, so it does not prove an alternative zero-degree model. It proves only why the full schematic branch and actual conductor are required before applying a normalization formula.

## Marked-stability correction

ABIP Definition 2.7 was now checked directly. It requires every nonempty marked-support component to dominate an irreducible base component. Therefore a new central branch prime not belonging to either generic labeled closure is not compatible with the unchanged marked stable family. The raw quotient may still be slc and log-ample using full effective descent, but that is a different assertion from marked stable reduction. If the actual adaptedness proof eliminates this case, it must then supply the remaining normalized pushout and Mumford/Cartier conditions. No source checked supplies them at present.

## Proposed disposition pending review

This file records only those facts. It is not a proof of global finiteness, of non-finiteness, or of an alternative zero-degree pushout. It must not be used to infer conclusions about Type III, the unpolarized objective, or the full #650 question. If no actual family exhibiting these inputs can be established in review, then the precise missing data are the raw normalized conductor and full branch/gluing information, not just a fixed modulus or a section-ring description.
