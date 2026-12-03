# The classifying map and the Enriques involution

## Global extension of the Enriques involution

::: {.proposition #prop:enriques-involution-extends title="The retained involution and the induced coarse classifying morphism"}
Let $B$ be the reduced closure of the Enriques image in the coarse K3 stable-pair compactification. The normalized stack $\mathfrak E$ of [prop:existence-uniqueness-universal-family](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/300-extend-univ-family.md#prop:existence-uniqueness-universal-family) has coarse space $B^\nu$ and carries the actual stable K3 family with its two commuting labelled involutions. The Enriques action is global on this stack by [thm:global-extension-enriques-involution](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/300-extend-univ-family.md#thm:global-extension-enriques-involution). Its quotient gives the specified Enriques stable models on the divisor-model charts in [@AEGS25, Prop. 4.8 and Cor. 4.9]. The relative comparison with the stable Enriques stack, including the canonical-power conditions, is [qst:enriques-nl-classifying-descent](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-classifying-descent).

The coarse classifying morphism
$$\phi:B^\nu\longrightarrow\ksbacpt{\fentwo}$$
is the morphism constructed in [@AEGS25, proof of Thm. 5.9]. It agrees with the polarized Enriques identification on the interior. Its existence as a coarse morphism does not assert a universal family over $B^\nu$; the tautological coarse-descent claim is ruled out by [prop:enriques-tautological-coarse-nondescent](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/300-extend-univ-family.md#prop:enriques-tautological-coarse-nondescent).
:::

## Finiteness of the classifying map

::: {.theorem #thm:classifying-map-finite title="Finiteness of the classifying map"}

The classifying morphism
$$
\phi\colon \normalize{B} \to \ksbacpt{\fentwo}
$$
of @prop:enriques-involution-extends, from the normalization $\normalize{B}$ of the Noether--Lefschetz closure (@def:nl-locus-enriques), is finite [@AEGS25, proof of Thm. 5.9].
:::

::: {.proof}

The normalization of the KSBA compactification (@def:ksba-compactification) dominates its Baily–Borel compactification: at a Type II boundary point, the elliptic modulus can be recovered from the slc Enriques pair. Either its double curve is elliptic, or it is a rational curve with four distinguished $A_1$ points. In the latter case, the double cover of $\PP^1$ branched at those points has the required $j$-invariant [@AEGS25, proof of Thm. 5.9; @AET23, Thm. 3.17].

The normalized KSBA space therefore lies between the semitoroidal compactification (@def:semitoroidal-compactification) determined by the folded semifans $\semifan{F}_k$ and Baily–Borel. The semitoroidal comparison theorem makes its semifans coarsenings $\semifan{G}_k$ of the $\semifan{F}_k$ [@AE23, Thm. 7.18]. If a maximal (@def:maximal-lattice) cone (@def:closed-cone) were lost in a strict coarsening (@def:refinement-coarsening-of-fan), a codimension-one cone of some $\semifan{F}_k$ would parametrize a one-dimensional family of K3 pairs with fewer than the maximal number of double curves while their Enriques quotients had the maximal number. The explicit quotient models have the maximal number of double curves exactly when their K3 covers do [@AEGS25, Prop. 4.8, Cor. 4.9]. Thus the maximal cones (@def:maximal-cone-of-fan) remain distinct, and the classifying morphism is finite by the semitoroidal cone comparison [@AEGS25, proof of Thm. 5.9].
:::

::: {.proposition #prop:enriques-semifan-coarsening title="The semifans of the normalized KSBA compactification"}

Let $\semitorfan = \theset{\semifan{F}_k}_{k=1}^5$ be the generalized Coxeter semifans (@def:generalized-coxeter-semifan) of the folded Coxeter--Vinberg diagrams (@def:coxeter-vinberg-diagram) of the five $0$-cusps of $\fentwo$ [@AEGS25, Def. 5.3, Lem. 5.5].

1. The normalization $\normksbacpt{\fentwo}$ dominates the Baily--Borel compactification $\bbcpt{\fentwo}$, and it is the semitoroidal compactification (@def:semitoroidal-compactification) for a collection of semifans $\semifan{G}_k$ that coarsen the $\semifan{F}_k$.

2. If the maximal (@def:maximal-lattice) cones (@def:closed-cone) of the $\semifan{G}_k$ are the maximal cones (@def:maximal-cone-of-fan) of the $\semifan{F}_k$, then $\phi$ is finite.

3. A degeneration of $(\mcz, \eps\mcr_\mcz)$ has the maximal number of double curves if and only if the corresponding degeneration of $(\mcx, \eps\mcr)$ does.

[@AEGS25, proof of Thm. 5.9].
:::

## Zariski's Main Theorem and the classifying isomorphism

::: {.theorem #thm:zariski_main_theorem title="Finite birational maps onto a normal variety"}

Let $f\colon X \to Y$ be a finite birational morphism of varieties, with $Y$ normal.
Then $f$ is an isomorphism (@def:isomorphism-of-objects).
:::

::: {.proof}

A finite morphism is affine, so locally $Y = \Spec A$ and $X = \Spec B$ with $B$ a finite $A$-module containing $A$; birationality identifies $\Frac B$ with $\Frac A = K$, giving $A\iscontainedin B\iscontainedin K$.
Since $Y$ is normal, $A$ is integrally closed in $K$, and $B$ is integral over $A$, so $B = A$.

:::

::: {.theorem #thm:classifying-map-isomorphism title="The classifying map is an isomorphism onto the normalization"}

Let $\nu\colon\normksbacpt{\fentwo}\to\ksbacpt{\fentwo}$ be the normalization morphism, and let $\phi\colon\normalize{B}\to\ksbacpt{\fentwo}$ be the classifying morphism of @thm:classifying-map-finite.
Then there is a unique morphism
$$
\psi\colon\normalize{B}\too\normksbacpt{\fentwo}
$$
with $\nu\circ\psi=\phi$, and $\psi$ is an isomorphism (@def:isomorphism-of-objects).
:::

::: {.proof}

The relevant connected arithmetic quotient is irreducible and normal. Its reduced closure and the reduced closure $B$ of its image are irreducible. The morphism $\phi$ is finite by @thm:classifying-map-finite and agrees on the dense interior with the original degree-two moduli identification [@AEGS25, Lem. 2.8 and proof of Thm. 5.9]; hence it is birational. Since $B^\nu$ is normal, finite birationality identifies it with the normalization of its target. Explicitly, on affine charts $A\subset D\subset\Frac A$, the algebra $D$ is finite over $A$ and integrally closed, so it equals the integral closure of $A$. This gives the unique isomorphism $\psi$ and its compatibility with $\phi$. No family on the coarse space is used in this argument.
:::
