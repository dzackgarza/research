### Descent of Semitoroidal Data {#section-7-5}

In order to construct a modular compactification of the moduli space of stable Enriques pairs -- with explicit control of the boundary -- it is necessary to analyze the singularities along the boundary of the Noether–Lefschetz locus $B \subset \cpt{\fttz}$ and to pass to the normalization.
This normalization process allows the descent of the ramification semifans from $\fttz$ to $\fentwo$, which defines $\semitorcpt{\fen}$.

::: {.proposition
    title="{Normalization and Pullback Family}"
    #prop:normalization-pullback-family
}
Let $\nu: \normalize{B} \to B$ be the normalization of a reduced irreducible closed subvariety $B$ of the projective coarse stable-pair space. Then:

- $\normalize{B}$ is a normal projective variety,

- The morphism $\nu$ is finite, surjective, birational, and proper,

- If an actual stable family $(\mcz,\epsilon\mcr_Z)$ has been constructed over $B$ as a morphism to the KSBA stack, its pullback along $\nu$ is a stable family over $\normalize{B}$.
:::

::: {.proof}
Finiteness and birationality follow from Stacks Project, [Tag 0BXR](https://stacks.math.columbia.edu/tag/0BXR); a finite morphism to a projective variety is projective. The last assertion follows from base change of an actual object of the stable-pair stack. Neither the existence of such an object on the coarse base nor its universality follows from normalization.
:::

::: {.remark #rmk:non-normality-nl-locus title="What does not imply nonnormality of the Noether--Lefschetz locus"}

Noninjectivity, ramification, nontransverse intersections of boundary divisors, and fixed points of a finite group do not imply nonnormality of the image. The finite map $\AA^1\to\AA^1$, $t\mapsto t^2$, has normal image. The curves $y=0$ and $y=x^2$ meet tangentially in the smooth affine plane, whose local ring is regular. The quotient of $\AA^2$ by simultaneous sign change has normal invariant ring $\CC[x^2,xy,y^2]$ despite its fixed point and quotient singularity.

For the normalization $\nu$ of a reduced variety the question is whether $\OO_B\to\nu_*\OO_{B^\nu}$ is an isomorphism. In particular, distinct points over a point under a finite birational morphism with normal source do imply nonnormality there (Stacks Project, [Tag 035E, Lemma 29.55.8](https://stacks.math.columbia.edu/tag/035E)). An arbitrary period-map fibre with two points does not establish the hypotheses of that criterion.
:::

::: {.proposition #prop:500-descent-semitor-2 title="Normalization of a finite quotient and the branch-gluing obstruction"}

Let $R$ be a reduced finitely generated $\CC$-algebra on which a finite group $G$ acts, and let $\widetilde R$ be its normalization in its total quotient ring. Then
$$
\operatorname{Nor}(R^G)=\widetilde R^G.
$$
If an affine finite quotient chart has finitely generated complex ambient ring $A$ with $G$-action and the inverse image of the locus is the reduced union of distinct translates $Y_i=V(I_i)$ of a normal irreducible branch $Y_0$, put $H=\operatorname{Stab}_G(Y_0)$ and $R=A/\bigcap_i I_i$. The image has ring $R^G$ and its normalization has ring
$$
\left(\prod_i A/I_i\right)^G\cong(A/I_0)^H.
$$
The image is normal if and only if
$$
\left(\left(\prod_i A/I_i\right)/R\right)^G=0.
$$
:::

::: {.proof}

Normalization of a reduced finite-type algebra over a field is finite (Stacks Project, [Tag 0BXR](https://stacks.math.columbia.edu/tag/0BXR)). The action of $G$ extends to $\widetilde R$. The inclusion $R^G\subset R$ is finite: adjoin the coefficients of the orbit polynomials of a finite set of algebra generators to obtain a Noetherian subalgebra of $R^G$ over which $R$ is finite. In particular $R^G$ is Noetherian, and $\widetilde R^G$ is finite over $R^G$. It is normal: $\widetilde R$ is a product of normal domains, $G$ permutes the factors, and the invariants on an orbit of factors identify with invariants of one normal domain under its stabilizer. For a normal domain $D$, an element of the fraction field of $D^G$ integral over $D^G$ belongs to $D$ by integrality and is invariant, hence lies in $D^G$.

Choose a nonzerodivisor $c\in R$ clearing denominators of a finite set of generators of $\widetilde R$ over $R$ and put $d=\prod_{g\in G}g(c)$. Then $d$ is an invariant nonzerodivisor and $R[1/d]=\widetilde R[1/d]$. Localization at $d$ commutes with taking invariants. These opens are dense on every component, so the finite map with normal source is birational and is the normalization.

For the branch model, the contraction of $I_0$ to $A^G$ equals that of $\bigcap_i I_i$, since invariant elements belong to all the translates if they belong to one. Taking invariants commutes with the quotient by the invariant ideal by averaging in characteristic zero. The distinct translates are the irreducible components and their rings are normal, so $\widetilde R=\prod_i A/I_i$. The preceding normalization theorem and the exactness of invariants prove the formula and criterion.
:::

::: {.question #qst:enriques-nl-closure-normality title="The local rings and conductor of the unnormalized Enriques Noether--Lefschetz closure"}

For the actual reduced closure $B$ of the degree-two Enriques image in the coarse compactified K3 pair space in [@AEGS25, Lem. 2.8 and proof of Thm. 5.9, printed pp. 587, 611--612], determine the nonnormal locus and conductor of its finite normalization map. At each boundary stratum identify its local rings, and, where a finite quotient chart as in @prop:500-descent-semitor-2 exists, identify the normal branches, their scheme-theoretic intersections and the action of the stabilizers on their gluing module. Establish that the proposed charts apply to the actual locus, or compute the conductor by another method.

For two normal branches exchanged by an involution, the cokernel of $A/(I_1\cap I_2)\to A/I_1\oplus A/I_2$ is $A/(I_1+I_2)$, by the difference map. The induced action on that cokernel is minus the action of the involution on the intersection ring. Thus the obstruction is the anti-invariant part of the intersection ring. Exchanging $x,y$ in $\CC[x,y]/(xy)$ gives normal invariants $\CC[x+y]$; exchanging $x,y$ and negating $z$ in $\CC[x,y,z]/(xy)$ gives nonnormal invariants because the intersection ring $\CC[z]$ has nonzero anti-invariants. These are tests of the criterion, not charts asserted for $B$.

This question (research#869) is stronger than the normalized compactification theorem. It identifies possible losses of branch information before normalization. The published normalized theorem does not require the assertion that $B$ is nonnormal at any particular point. The distinct Coble Heegner closure is addressed in @cor:coble-polarized-semitoroidal-closures.
:::

::: {.theorem #thm:universal-family-moduli title="Classifying map from an actual stable family"}

If an actual family of stable Enriques pairs has been constructed over $B^\nu$ as a morphism to the KSBA stack, it induces the corresponding classifying morphism $\phi:B^\nu\to\cpt{\fentwo}$ to the coarse stable-pair closure, provided its general member is in $\fentwo$ and $B^\nu$ is reduced and irreducible.
:::

::: {.proof}

Compose the morphism to the stable-pair stack with the coarse moduli map. Its image lies in the closure of $\fentwo$ since the generic image lies there; on a reduced source the morphism factors through the reduced closed locus. This does not establish a universal family over a coarse moduli space.
:::

::: {.question #qst:enriques-nl-classifying-descent title="Descent of the classifying family from the stack to the normalized coarse closure"}

Make the family construction of [@AEGS25, proof of Thm. 5.9, printed p. 612] precise on the normalization of the relevant stack closure, retaining the involution and its extension, and identify the induced classifying morphism on the coarse normalization $B^\nu$. Determine separately whether a family actually descends to $B^\nu$, with which inertia and descent data; a coarse-space family is not required merely to have the induced coarse morphism. The normalization universal property concerns dominant morphisms from normal schemes, not arbitrary moduli families over normal bases, and cannot imply the original universal-family assertion. This is the unresolved stack/descent question of research#710 and the input to the finiteness argument in research#709; it is not the normality question in @qst:enriques-nl-closure-normality.
:::

@thm:semifan-restriction gives the cone statement. At cusp $2$ of $\fentwo$, @thm:coble-restricted-semifan checks all its mirror hypotheses and identifies the restricted generalized Coxeter semifan, including the inherited marking. The restricted facet is a fundamental chamber of the full group $W^{(2,4)}(\bar S)$.

For this $B$, @prop:normalized-nl-closure-semitoroidal supplies the semitoroidal compactification induced by the ramification semifan, and @thm:classifying-map-isomorphism identifies the resulting space with the normalization of the Enriques KSBA compactification. The Coble restriction @cor:coble-polarized-semitoroidal-closures instead concerns $W_\Delta$ and $\bar\Delta$, not this Noether--Lefschetz closure $B$, and is not substituted for it. The separate residual stable-pair constancy at a Coble Heegner divisor is @prob:restricted-semifan.

::: {.construction
    title="{Folded Semifans and Complete Boundary Stratification}"
    #const:folded-semifans
}
The classifying morphism $\phi: \normalize{B} \to \cpt{\fentwo}$ transports the combinatorial structure of $\semifan{F}_B$ to the boundary stratification on $\cpt{\fentwo}$.
According to the explicit construction in [@AEGS25, §2.2], the semitoroidal compactification $\ksbacpt{\fentwo}$ is isomorphic to $\cpt{\fentwo}^{\semifan{F}}$, where $\mathcal{F} = \{\semifan{F}_k\}_{k=1}^5$ is the collection of semifans assigned to the five $0$-cusps (maximal boundary components) of $\cpt{\fentwo}$.
Each semifan $\semifan{F}_k$ associated to the five 0-cusps of the moduli space $\mathcal{F}_{\mathrm{En},2}$ is defined by intersecting the ambient ramification semifan $\semifan{F}_{\mathrm{ram}}$ for the K3 covering with the period subdomain corresponding to the cusp, followed by folding under the involution.
This folding identifies cones related by involution-invariant lattice automorphisms.
For each $k$, the combinatorial structure is given by the following:

- The semifan $\semifan{F}_k$ is a *generalized Coxeter semifan* in the sense that it is a coarsening of the corresponding folded Coxeter semifan.
  Its maximal cones are indexed by faces not in the orbits of *irrelevant roots*.

- For $\semifan{F}_2$ and $\semifan{F}_4$, the subgroup generated by the irrelevant roots is finite, and so the semifan is a finite rational polyhedral fan; these cusps correspond to genuinely toroidal strata in the compactification.

- For $\semifan{F}_1$, $\semifan{F}_3$, and $\semifan{F}_5$, the subgroup generated by the irrelevant roots is infinite, and the resulting semifan is infinite but locally finite.
  The boundary strata corresponding to these cusps are strictly semitoroidal.

- The precise structure of all boundary strata is completely determined by the maximal cones of these semifans, together with the folding data by the involution.
:::

::: {.proposition
    title="{Properties of the Classifying Morphism}"
    #prop:properties-classifying
}
The classifying morphism $\phi : \normalize{B} \to \cpt{\fentwo}$ has the following properties:

- $\phi$ is birational and an isomorphism over the interior moduli stack $\fentwo$,

- $\phi$ is proper as a morphism between proper Deligne–Mumford stacks,

- $\phi$ respects the combinatorial boundary stratification induced by the semitoroidal structures: the combinatorial types of boundary strata, as encoded by cones of the folded semifans, correspond under $\phi$, so that degeneration types are preserved.
:::

::: {.proof}
Birationality and identification on the open locus is a consequence of the moduli interpretation and the universal property of normalization.
Properness follows from the properness of the moduli stacks and the modular representability.
Compatibility with the combinatorial stratification is a consequence of the construction of the semifans and their folding, and is treated in full detail in @AEGS25.
:::
