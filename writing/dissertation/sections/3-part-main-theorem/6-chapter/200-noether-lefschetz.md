### $\fentwo$ as a Noether–Lefschetz Locus in $\fttz$ {#section-7-2}

The coarse period map from degree-two numerically polarized Enriques surfaces to K3 surfaces with a del Pezzo involution is the finite normalization map of Alexeev–Engel–Garza–Schaffler [@AEGS25, Lem. 2.8], not an embedding. The projective models and their intrinsic double-cover diagrams are those of [@AEGS25, §§2.1–2.2, Rmk. 2.2]; their Remark 2.1 credits Cossec's construction and the related Horikawa and Enriques models.

For a smooth Enriques surface $(Z,[L])$ with ample numerical polarization of square $2$, the canonical étale double cover $\pi:X\to Z$ has deck involution $\ien$. Its pullback polarization $H=\pi^*L$ has square $4$. The del Pezzo involution $\idp$ is the deck involution of the degree-two model given by the polarization, as in the cited intrinsic diagram. Merely commuting with $\ien$ and preserving $H$ does not characterize it uniquely: $\ien\idp$ also satisfies those conditions and is the symplectic involution in the same diagram. The special (unigonal) model and the ADE models are retained as in [@AEGS25, §§2.1–2.3]; statements about a smooth double-quadric cover below are not assertions of ampleness on every smooth resolution of an ADE model.

::: {.definition
    title="{The Canonical Map $j$}"
    #def:canonical-map-j
}
With the arithmetic groups specified in [@AEGS25, Defs. 2.6–2.7], define the coarse period morphism
$$
j:\fentwo\longrightarrow\fttz
$$
by the inclusion of the marked period domains, with the corresponding degree-two polarization stabilizer. On the smooth geometric locus its pointwise description is $(Z,[L])\mapsto (X,H,\idp)$, forgetting the choice of $\ien$. In the paper's full period quotients the discriminant locus and contracted ADE models have the interpretations specified in §2.3. The construction of a morphism of the appropriate family stacks and relative base-change compatibility is a separate assertion; the coarse period morphism alone does not prove it.
:::

::: {.definition
    title="{Noether–Lefschetz locus}"
    #def:noether-lefschetz-locus
}
Use the eigenspaces and their primitive embeddings of Alexeev–Engel–Garza–Schaffler [@AEGS25, Def. 2.3 and Lem. 2.4]. Writing $E_8$ here for the negative-definite unimodular root lattice, they are
$$
S_{\rm En}=U(2)\oplus E_8(2),\qquad
T_{\rm En}=U\oplus U(2)\oplus E_8(2),
$$
with signatures $(1,9)$ and $(2,10)$, respectively. These are the invariant and anti-invariant sublattices of the full K3 lattice under the Enriques involution. In the marked domain the NL section is $\mathbb D(T_{\rm En})\subset\mathbb D(T_{\rm dP})$ with the specified embedding and the common polarization vector. Denote its reduced arithmetic image by $\mathrm{NL}_{\ten}$. On the smooth cover locus the invariant lattice embeds primitively in $\Pic(X)$; the full anti-invariant lattice contains the period plane, and is not a Picard lattice. The discriminant exclusions and the distinction between smooth and ADE geometric loci are as in [@AEGS25, Defs. 2.5–2.7].
:::

::: {.proposition
    title="{Lattice-Theoretic Description of the Image of $j$}"
    #prop:lattice-theoretic-image-j
}
On the locus of smooth K3 double covers of a smooth quadric $Q=\mathbb P^1\times\mathbb P^1$, with $H$ the pullback of $\mathcal O_Q(1,1)$ and $\idp$ the covering involution, the image of smooth degree-two numerically polarized Enriques surfaces consists exactly of triples admitting a free involution $\ien$ commuting with $\idp$ and preserving $H$.

For such an involution $\Pic(X)^{\ien=1}=S_{\rm En}$, whereas $\Pic(X)^{\ien=-1}=\Pic(X)\cap T_{\rm En}$ is negative definite and contains no vectors of square $-2$.
:::

::: {.proof}
The forward direction is the double-cover construction in [@AEGS25, §2.1 and Rmk. 2.2]. Conversely, the free quotient is an Enriques surface. The invariant line bundle $H$ descends: an isomorphism $\ien^*H\simeq H$ can be rescaled over $\CC$ to have composite square the identity (the original square is a nonzero scalar on the connected projective surface). Descent for the étale double cover gives an ample line bundle $L$ on the quotient, with $2L^2=H^2=4$. The two order-two linearizations differ by the sign character, so their descents differ by the canonical torsion line bundle and have the same numerical class. Commutation makes $\ien$ descend to an involution of $Q$. A ruling interchange would fix a graph of bidegree $(1,1)$, and a nontrivial action on only one ruling would fix ruling fibres. Both would meet the branch curve, producing a fixed point upstairs; the identity action on $Q$ cannot give a free lift either. Thus the descended action is the product of two nontrivial ruling involutions, with fixed points avoiding the branch curve, exactly the model of [@AEGS25, §2.1].

The eigensublattices come from [@AEGS25, Def. 2.3]. Since $\ien$ negates the holomorphic two-form, every invariant integral class is of type $(1,1)$ and hence is a Picard class. For any ample class $a$, the invariant ample class $a+\ien^*a$ is orthogonal to every anti-invariant Picard class. The Hodge index theorem gives negative definiteness. If an anti-invariant class had square $-2$, K3 Riemann–Roch would make one of its signs effective, contradicting orthogonality to this ample class. In particular the rank-ten lattice $U(2)\oplus E_8(2)$ of signature $(1,9)$ cannot be the anti-invariant Picard lattice. The singular-quadric and ADE models require the separate interpretation in [@AEGS25, §§2.2–2.3].
:::

::: {.proposition
    title="{Period Compatibility and Linear Subdomain}"
    #prop:period-compatibility
}
In the marking of [@AEGS25, Def. 2.3 and Lem. 2.4], the invariant lattice $S_{\rm dP}=U(2)$ embeds primitively in $S_{\rm En}$, and the orthogonal lattices satisfy
$$
T_{\rm En}\hookrightarrow T_{\rm dP}=U\oplus U(2)\oplus E_8^{\oplus2}\hookrightarrow\Lambda.
$$
The period inclusion is the linear section cut out by $S_{\rm En}^{\perp}$ in the marked del Pezzo domain.
:::

::: {.proof}
The simultaneous eigenspaces are precisely those computed by Alexeev–Engel–Garza–Schaffler [@AEGS25, Def. 2.3]; their Lemma 2.4 establishes uniqueness of the primitive embedding sequence up to isometry. Their Definition 2.5 gives the resulting inclusion of type IV domains. It does not assert injectivity after taking arithmetic quotients.
:::

::: {.definition
    title="{Zariski Closure $B$}"
    #def:zariski-closure-b
}
As in [@AEGS25, §5.3, proof of Thm. 5.9], define $B$ to be the reduced coarse closure
$$
B:=\overline{j(\fentwo)}\subset\ksbacpt{\fttz}.
$$
This is the closure of the indicated image in the stable-pair compactification. It records limits of the ramification pairs after forgetting the Enriques structure. It is not a moduli functor retaining a choice of both involutions. The precise relative extension, quotient and conductor problems for the boundary are treated separately in this chapter; their solutions do not follow from the definition of $B$.
:::

::: {.proposition
    title="{Realization and Dimension}"
    #prop:realization-dimension
}
Alexeev–Engel–Garza–Schaffler [@AEGS25, Lem. 2.8] prove that $\fentwo$ is the normalization of the reduced closed period image $\mathrm{NL}_{\ten}\subset\fttz$. The image and its reduced KSBA closure $B$ have dimension $10$; the ambient period quotient $\fttz$ has dimension $18$.
:::

::: {.proof}
The cited lemma uses the stabilizer of the marked Enriques subdomain in the del Pezzo arithmetic group to prove finiteness and generic injectivity, hence normalization. The source has dimension $10$ by its signature $(2,10)$; the del Pezzo lattice has signature $(2,18)$, so its type IV domain has dimension $18$. Indeed the domain of a lattice of signature $(2,n)$ is open in a projective quadric of dimension $n$. Arithmetic quotient does not change the dimension, and a finite map onto its image preserves dimension. The dimension of the closure equals that of the image.

The degree of this finite birational map is one; the numeral two in the source moduli notation refers to the numerical polarization, not to the degree of $j$. The general normalized comparison is the cited published result. The particular multibranch and conductor assertions in @thm:enriques-nl-interior-multibranch and @thm:enriques-nl-interior-conductor concern the failure of an unnormalized identification and require their separate arguments.
:::

::: {.proposition
    title="{Compatibility of Period Map}"
    #prop:compatibility-period-map
}
The marked Enriques period domain is the codimension-eight linear section $\mathbb D(T_{\rm En})\subset\mathbb D(T_{\rm dP})$. The coarse period map is obtained from this inclusion using the groups in [@AEGS25, Defs. 2.6–2.7].
:::

::: {.proof}
This is [@AEGS25, Def. 2.5 and Lem. 2.8], with the preceding signature computation. The orthogonality condition is a statement about marked periods, not a proof of uniqueness of a forgotten involution on an arithmetic-quotient point.
:::
