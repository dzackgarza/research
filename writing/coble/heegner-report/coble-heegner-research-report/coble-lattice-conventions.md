# Coble lattice conventions {#sec-coble-lattices}

## The orthogonal complement lattice {#sec-orthogonal-complement}

Write $T_{\mathrm{En}} \cong U\oplus E(2)$ and $E=U\oplus E_8$.

Choose a standard @{term:def:based-module} $e,f$ of the first copy of $U$, and define $\alpha=e-f$ and $\eta=e+f$.

Then $\alpha^2=-2$, $\eta^2=2$, and $(\alpha,\eta)=0$.

::: {.proposition #prop:coble-transcendental title="Coble anti-invariant lattice"}
The @{term:def:orthogonal-complement/orthogonal-complement} of $\alpha$ in $T_{\mathrm{En}}$ is

$$
T_{\Co}
 :=\alpha^\perp_{T_{\mathrm{En}}}
 \cong \langle2\rangle\oplus U(2)\oplus E_8(2).
$$

It has @{term:def:signature} $(2,9)$, @{term:def:rank-of-free-module/rank} $11$, @{term:def:metric-dual/discriminant-group} $(\bZ/2)^{11}$, and $2$-elementary invariant $\delta=1$.
Equivalently, $T_{\Co}\cong I_{2,9}(2)$.
:::

::: {.proof}

*The complement inside the first copy of $U$.*
Write the first summand $U=\bZ e\oplus\bZ f$ with $e^2=f^2=0$ and $e\cdot f=1$, and put $\alpha=e-f$, $\eta=e+f$.
Then
$$
\alpha^2=-2,\qquad \eta^2=2,\qquad \alpha\cdot\eta=(e-f)\cdot(e+f)=e^2-f^2+e\cdot f-f\cdot e=0,
$$
and $e=\tfrac12(\eta+\alpha)$, $f=\tfrac12(\eta-\alpha)$, so $\bZ\alpha\oplus\bZ\eta$ is the sublattice of $U$ of @{term:def:index} $2$ with Gram matrix $\operatorname{diag}(-2,2)$.
An element $x=ae+bf$ satisfies $x\cdot\alpha=(ae+bf)\cdot(e-f)=-a+b$, so $x\in\alpha^{\perp}$ exactly when $a=b$, that is $\alpha^{\perp}\cap U=\bZ\eta=\langle2\rangle$.
Since $E(2)$ is @{term:def:orthogonal-complement/orthogonal} to $U$, the complement is
$$
T_{\Co}=\alpha^{\perp}_{T_{\mathrm{En}}}=\bZ\eta\oplus E(2)\cong\langle2\rangle\oplus U(2)\oplus E_8(2).
$$

@{term:def:rank-of-free-module/initial-rank} and @{term:def:signature}.
$\langle2\rangle$ contributes $(1,0)$, $U(2)$ contributes $(1,1)$ because the @{term:def:isotropic-subspace/isotropic} @{term:def:based-module} $e,f$ of $U$ survives the @{term:def:form-twist}, and $E_8(2)$ is @{term:def:definiteness/negative-definite} of @{term:def:rank-of-free-module/rank} $8$; by @def:signature @{term:def:signature/signatures} add over an @{term:def:orthogonal-sum} of @{term:def:polarization/nondegenerate} summands, so $\signature(T_{\Co})=(2,1+8)=(2,9)$ and the @{term:def:rank-of-free-module/rank} is $1+2+8=11$.

@{term:def:metric-dual/initial-discriminant-group}.
Each summand has determinant a power of $2$, so $T_{\Co}$ is integral and its discriminant is a $2$-group; by @prop:discriminant-orthogonal-sum the discriminant of an @{term:def:orthogonal-sum} is the @{term:def:orthogonal-sum} of the discriminants, and here
$$
\abs{A_{\langle2\rangle}}=2,\qquad \abs{A_{U(2)}}=4=2^2,\qquad \abs{A_{E_8(2)}}=2^8,
$$
the first because $\langle2\rangle$ is @{term:def:rank-of-free-module/rank} one with Gram $(2)$, the second because $\det U(2)=-4$, the third because $\det E_8=1$ makes $\det E_8(2)=2^8$.
So $\abs{A_{T_{\Co}}}=2^{1+2+8}=2^{11}$, and since $2T_{\Co}^{\#}\subseteq T_{\Co}$ the @{term:def:group/group} is $(\bZ/2)^{11}$.

*The invariant $\delta$.*
By @def:two-elementary-isotropic-types and the criterion of @thm:two-elementary-classification, $\delta(T_{\Co})=0$ exactly when the quadratic form $q_L$ takes values in $\bZ/2\bZ\subseteq\bQ/2\bZ$.
For the $\langle2\rangle$ summand with generator $\eta$ of square $2$, the @{term:def:lattice-discriminant-class} is $\eta/2$ and
$$
q(\eta/2)=\tfrac{1}{4}\,\eta^2=\tfrac12.
$$
The class $[\tfrac12]$ lies outside $\bZ/2\bZ$, so $\delta(T_{\Co})=1$. In the $U(2)$ summand, by contrast, $q((e+f)/2)=1$ lies in $\bZ/2\bZ$.

Finally $T_{\Co}$ is @{term:def:even-lattice/even}: every vector of $\langle2\rangle\perp U(2)\perp E_8(2)$ has [even]{.other-sense} square, $\eta^2 = 2$ being [even]{.other-sense} in $\bZ$. An @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(2,9)$ with $A=(\bZ/2)^{11}$ and $\delta=1$ is unique by @thm:two-elementary-classification, and this one is $I_{2,9}(2)$ in the notation of @sec-unimodular-lattice-classification.
:::

## The invariant lattice and the composite involution $I_{\Co}=w_\alpha I_{\mathrm{En}}$ {#sec-coble-involution}

Let $I_{\mathrm{En}}$ be the @{term:def:enriques-surface/enriques-involution} on the K3 @{term:def:lattice/lattice}, acting as $+1$ on $S_{\mathrm{En}}$ and as $-1$ on $T_{\mathrm{En}}$.
Let $w_\alpha$ be the @{term:def:reflection-in-a-vector/reflection} in the root $\alpha$.

::: {.construction #cons:coble-involution title="The composite involution $I_{\Co}=w_\alpha I_{\mathrm{En}}$" defines="$I_{\Co}$"}
Define the @{term:def:endomorphism-monoid/involution} @{term:cons:coble-involution} by

$$
I_{\Co}:=w_\alpha I_{\mathrm{En}}.
$$
:::

Since $I_{\mathrm{En}}(\alpha)=-\alpha$, the two factors commute.

::: {.proposition #prop:coble-eigenspaces title="Eigenspaces of the composite involution $I_{\Co}$"}
One has

$$
L_{K3}^{I_{\Co}=1}
  =S_{\mathrm{En}}\oplus\bZ\alpha
  \cong U(2)\oplus E_8(2)\oplus\langle-2\rangle,
$$

and

$$
L_{K3}^{I_{\Co}=-1}
  =\alpha^\perp_{T_{\mathrm{En}}}
  =T_{\Co}.
$$

Thus the @{term:def:invariant_coinvariant_lattices/invariant-lattice} is

$$
S_{\Co}
 \cong U(2)\oplus E_8(2)\oplus\langle-2\rangle
 \cong I_{1,10}(2).
$$
:::

::: {.proof}

*The eigenspaces over* $\bQ$. The @{term:def:endomorphism-monoid/involution} $I_{\mathrm{En}}$ acts as $+1$ on $S_{\mathrm{En}}$ and as $-1$ on $T_{\mathrm{En}}$, and $w_\alpha$ fixes $\alpha^\perp$ and sends $\alpha\mapsto-\alpha$, so over $\bQ$ the composite $I_\Co = w_\alpha I_{\mathrm{En}}$ acts as $+1$ on $S_{\mathrm{En}}\oplus\bZ\alpha$ and as $-1$ on $\alpha^{\perp T_{\mathrm{En}}} = T_\Co$.

*The gluing, and the extension of the factors.* $S_\En\oplus T_\En\subseteq\lkt$ has @{term:def:index} $2^{10}$ with the full graph gluing of its two discriminant forms; $I_\En$ acts trivially on $A_{S_\En}\oplus A_{T_\En}$ because the forms are $2$-elementary and $-\id$ is the identity there, so the gluing subgroup is preserved and $I_\En$ extends to an integral isometry of $\lkt$. And $w_\alpha(x) = x+(x\cdot\alpha)\alpha$ is integral on $\lkt$ because $x\cdot\alpha\in\bZ$ for $x\in\lkt$. Hence $I_\Co = w_\alpha I_\En\in\Orth(\lkt)$.

The @{term:def:invariant_coinvariant_lattices/invariant-lattice}. Write $y\in\lkt^{I_\Co}$ as $y = y_S+y_T$ over $\bQ$ with $y_S\in S_\En^\#$ and $y_T\in T_\En^\#$, possible because $S_\En$ is @{term:def:saturation/primitive}. Then
$$I_\Co y = y_S - w_\alpha(y_T) = y_S - y_T - (y_T\cdot\alpha)\,\alpha,$$
so $y = I_\Co y$ forces $2y_T = -(y_T\cdot\alpha)\alpha$. Writing $y_T = q\alpha + r$ with $r$ in the $\alpha$-orthogonal part of $T_\En^\#$ gives $2r = 0$ and hence $r = 0$, so $y_T = q\alpha$; and testing $q\alpha\in T_\En^\#$ against the generator $e$ of the summand $U$ of $T_\En$ gives $q\,(\alpha\cdot e) = -q\in\bZ$, so $q\in\bZ$. Therefore
$$L_{K3}^{I_\Co = 1} = S_\En\oplus\bZ\alpha,$$
and the $(-1)$-eigenspace is $T_\Co$ by the same computation with the sign reversed.

*The type.* The summands $S_\En\cong U(2)\oplus E_8(2)$ and $\bZ\alpha\cong\langle-2\rangle$ are @{term:def:orthogonal-complement/orthogonal}, so the @{term:def:invariant_coinvariant_lattices/invariant-lattice} is $U(2)\oplus E_8(2)\oplus\langle-2\rangle$, of @{term:def:signature} $(1,\ 1+8+1) = (1,10)$ (summing to the @{term:def:rank-of-free-module/rank} $11$), determinant $(-2)\det S_\En = 2048$ and @{term:def:metric-dual/discriminant-group} $(\bZ/2)^{11}$: the @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} $I_{1,10}(2)$. The @{term:def:invariant_coinvariant_lattices/invariant-lattice} and $T_\Co$ are mutually @{term:def:orthogonal-complement/orthogonal-complements} in $\lkt$ of @{term:def:rank-of-free-module/ranks} $11+11 = 22$, and $S_\Co\oplus T_\Co$ has @{term:def:index} $2^{11}$ there.

:::

::: {.example #ex:roots-of-t-en-outside-u title="roots of $T_\En$ outside $U$"}
Let $e,f$ be the @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} of the summand $U$ of $T_\En = U\oplus U(2)\oplus E_8(2)$, with $e\cdot f = 1$, so that $\alpha = e-f$.
Since $E_8$ is @{term:def:definiteness/negative-definite}, the vectors of square $-4$ in $E_8(2)$ are the $240$ roots of $E_8$.
For each such $v$ the vector $\beta = (e+f)+v$ has $\beta^2 = 2-4 = -2$, and $\beta\notin U$.
So $T_\En$ has vectors of square $-2$ outside $U$, and @cons:coble-involution depends on the choice of $\alpha$.
:::

::: {.proposition #prop:coble-involution-conjugacy title="Conjugacy of the composite involutions"}
For every $\beta\in T_\En$ with $\beta^2=-2$, the pair $(I_\En,w_\beta I_\En)$ is conjugate to $(I_\En,w_\alpha I_\En)$ by an integral isometry of $\lkt$ commuting with $I_\En$.
:::

::: {.proof}
By @thm:coble-root-orbit-uniqueness-published, there is $g\in\gent$ carrying $\beta$ to $\alpha$. By the definition of $\gent$ as the restriction @{term:def:codomain-of-a-map/image} of the degree-two K3-lattice centralizer, verified in @prop:sterk-group-identification, lift $g$ to $\widetilde g\in\Orth(\lkt)$ commuting with $I_\En$. @{term:def:reflection-in-a-vector/initial-reflections} commute with transport by an isometry: $\widetilde g w_\beta\widetilde g^{-1}=w_{\widetilde g\beta}=w_\alpha$. Consequently $\widetilde g(w_\beta I_\En)\widetilde g^{-1}=w_\alpha I_\En$, while $\widetilde gI_\En\widetilde g^{-1}=I_\En$.
:::

## The local geometric meaning of the root {#sec-root-geometry}

Let $\wX\too X^\sharp$ be the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the $A_1$-point, and let $E\subset\wX$ be the exceptional $(-2)$-curve.
In the explicit local model, the lift of $\iota_{\Co}$ fixes $E$ pointwise, while the lift of $\iota_{\mathrm{dP}}$ acts nontrivially on $E$ with two fixed points.
The cohomology class $[E]$ is the geometric realization of $\alpha$ after a choice of marking.

The [comparison]{.other-sense} in families, including simultaneous-resolution data, is the problem in @prob:cover-singular-equivalence.

## Labeled lattice data {#sec-labeled-lattice-data}

Consider the [labeled]{.other-sense} tuple

$$
\mathfrak L_{\Co,2}
 =\qty{
 L_{K3},
 I_{\Co},
 I_{\mathrm{dP}},
 H,
 \alpha,
 \mcc
 },
$$

where

- $I_{\Co}$ and $I_{\mathrm{dP}}$ are commuting nonsymplectic @{term:def:endomorphism-monoid/involutions};

- $H^2=4$ is fixed by both @{term:def:endomorphism-monoid/involutions};

- $\alpha^2=-2$, $H\cdot\alpha=0$, and $\alpha$ is fixed by $I_{\Co}$;

- $\mcc$ is the chosen positive/@{term:def:nef-cone/nef} chamber in which $\alpha$ is effective and $H$ is @{term:def:nef-cone/nef} and big;

- the product $I_{\Co}I_{\mathrm{dP}}$ has the required symplectic character.

::: {.remark #rmk:coble-rigidity title="Labelled lattice data and chambers"}
On the one-node locus the chamber-free labels are conjugate by @thm:a21-labels, but @thm:chamber-clause-fails gives two one-node members for which no label-preserving isometry identifies their chambers. Independently, @prop:node-count-invariant proves that the invariant @{term:def:rank-of-free-module/rank} of $I_{\mathrm{dP}}$ is $k+2$, and exhibits both one-node and two-node members, so their tuples cannot be conjugate [even]{.other-sense} after omitting the chamber. The uniform @{term:def:group/group} of @thm:B25 is the chamber-free labelled @{term:def:group/group}, not the varying memberwise chamber subgroup of @thm:chamber-subscript-image.
:::

The direct @{term:def:projective-variety/projective} construction gives the tuple of @prop:tuple-of-the-construction. The ambient isometry of @prop:coble-enriques-ambient-isometry compares the Coble-to-Enriques labels in the AEGS marking. For one-node members, @thm:reflected-pair-integral-gluing identifies the geometric @{term:def:endomorphism-monoid/involutions}, @{term:def:numerical-polarization/polarization} and @{term:def:effective-irreducible-root/effective-root} with the reflected AEGS labels in the integral K3 @{term:def:lattice/lattice}. At the split-fibre member, however, the restriction @{term:def:codomain-of-a-map/image} of the chamber @{term:def:group-orbit/stabilizer} is strictly smaller than the Heegner @{term:def:codomain-of-a-map/image} by @thm:chamber-subscript-image.

::: {.lemma #lem:one-node-picard-rank title="the invariant lattices of a one-node member"}
Let $b$ be a one-node member of @prop:one-node-family.
Then
$$S_{\mathrm{dP},b}\subseteq S_{\Co,b}\subseteq\Pic(\widehat X_b),\qquad \rank S_{\mathrm{dP},b} = 3,\qquad \rank S_{\Co,b} = 11,$$
and in particular $\rank\Pic(\widehat X_b)\ge11$.
Moreover $S_{\Co,b}$ is an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(1,10)$ with invariants $(r,a,\delta) = (11,11,1)$, so $S_{\Co,b}\cong\latI_{1,10}(2)\cong S_\Co$.
:::

::: {.proof}
The @{term:def:rank-of-free-module/ranks} are part (5) of @prop:tuple-of-the-construction with $k=1$.
By part (4) of the same proposition $I_{\Co,b}$ is nonsymplectic, so it acts by $-1$ on $H^{2,0}(\widehat X_b)$ and on $H^{0,2}(\widehat X_b)$.
An $I_{\Co,b}$-invariant integral class is therefore @{term:def:orthogonal-complement/orthogonal} to $H^{2,0}\oplus H^{0,2}$, hence of type $(1,1)$, hence in $\Pic(\widehat X_b)$ by the Lefschetz $(1,1)$ theorem.
This gives $S_{\Co,b}\subseteq\Pic(\widehat X_b)$.

By @prop:det-saturation-del-pezzo, $S_{\mathrm{dP},b} = \langle e_b,f_b,[D_b]\rangle$, where $e_b$ and $f_b$ are the @{term:def:pullback-of-divisor/pullbacks} of the two ruling classes of $Y=\PP^1\times\PP^1$.
The @{term:def:endomorphism-monoid/involution} $\iota_\Co$ covers $\tau$, and $\tau$ acts by $[-1]$ on each factor, so $\tau$ fixes each ruling class and $I_{\Co,b}$ fixes $e_b$ and $f_b$.
The class $[D_b]=\alpha_b$ is fixed by $I_{\Co,b}$ by part (2) of @prop:tuple-of-the-construction.
Hence $S_{\mathrm{dP},b}\subseteq S_{\Co,b}$.

*The isometry class.*
$T(\widehat X_b) = \Pic(\widehat X_b)^\perp$ lies in $S_{\Co,b}^\perp$, on which $I_{\Co,b}$ acts by $-1$, and $\Pic(\widehat X_b)^{I_{\Co,b}} = S_{\Co,b}$ because $S_{\Co,b}\subseteq\Pic(\widehat X_b)$.
So @prop:nikulin-fixed-locus applies to $\widehat\iota_{\Co,b}$ with $M = S_{\Co,b}$: this @{term:def:lattice/lattice} is $2$-elementary, and $r = 11$.
Its @{term:def:signature} is $(1,10)$, because it contains $H_b$ with $H_b^2 = 4$ and lies in $\Pic(\widehat X_b)$, which is @{term:def:definiteness/hyperbolic} by the Hodge [index]{.other-sense} theorem.
The fixed locus of $\widehat\iota_{\Co,b}$ is the single $(-2)$-curve $D_b$ (proof of part (5) of @prop:tuple-of-the-construction, with $k = 1$).
Since $r = 11$, the invariants are neither $(10,10,0)$ nor $(10,8,0)$, so @prop:nikulin-fixed-locus writes the fixed locus as $C^{(g)}+\Sum_{i=1}^{k'}R_i$; a single smooth rational curve forces $g = 0$ and $k' = 0$, that is $22-r-a = 0$ and $r = a$, so $a = 11$.
The @{term:def:lattice-coparity} is $\delta = 1$, because $\delta = 0$ requires $p-q\equiv0\pmod4$ and here $p-q = -9$ (@thm:two-elementary-classification).
The @{term:def:lattice/lattice} $\latI_{1,10}(2) = S_\Co$ is @{term:def:even-lattice/even} and $2$-elementary with the same @{term:def:signature} and invariants $(11,11,1)$ (@prop:coble-invariant-lattice), and both @{term:def:lattice/lattices} are @{term:def:definiteness/indefinite}, so @thm:two-elementary-classification gives $S_{\Co,b}\cong S_\Co$.
:::

::: {.proposition #prop:one-node-period-image title="the period map of the one-node family"}
Let $B$ be the one-node locus of @prop:one-node-family.
Let $\Gamma_{\mathrm{lab}}\subseteq\Orth(T_\Co)$ be the @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} in $\Orth(\lkt)$ of the labels $(S_\Co,S_{\mathrm{dP}},H,\alpha)$, and let
$$\mathcal P\colon B\too\Gamma_{\mathrm{lab}}\backslash\bD(T_\Co)$$
be the @{term:def:period-map/period-map} of the family.
Let $G$ be the @{term:def:group-orbit/stabilizer} of the point $p$ of @prop:one-node-family in the centralizer of $\tau$ in $\Aut(Y)$.
Then:

1. the @{term:def:injective-map/fibres} of $\mathcal P$ are the $G$-orbits in $B$;
2. the @{term:def:codomain-of-a-map/image} of $\mathcal P$ contains a nonempty Zariski-open subset of a component of $\Gamma_{\mathrm{lab}}\backslash\bD(T_\Co)$, and the differential of $\mathcal P$ has @{term:def:rank-of-free-module/rank} $9$ on a dense open subset of $B$;
3. $\Pic(\widehat X_b) = S_{\Co,b}$ for a very general $b\in B$.
:::

::: {.proof}
*The map.* By part (4) of @prop:tuple-of-the-construction, $I_{\Co,b}$ is nonsymplectic, so $H^{2,0}(\widehat X_b)\subseteq T_{\Co,b}\otimes\bC$.
By @cor:construction-monodromy the monodromy of the family @{term:def:group-orbit/preserves} the labels, so a marking that carries the labels of $\widehat X_b$ to $(S_\Co,S_{\mathrm{dP}},H,\alpha)$ is defined up to the @{term:def:group-orbit/stabilizer} of the labels, and the @{term:def:period-map/period} of $\widehat X_b$ is a point of $\bD(T_\Co)$ defined up to $\Gamma_{\mathrm{lab}}$.
The family is smooth and proper over the smooth @{term:def:projective-variety/quasi-projective-variety} $B$, so $\mathcal P$ is holomorphic and lifts locally to $\bD(T_\Co)$.
The @{term:def:group/group} $\Gamma_{\mathrm{lab}}$ is @{term:def:hsd-arithmetic-subgroup/arithmetic}, being the @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} of @{term:def:lattice/lattice} data, so $\Gamma_{\mathrm{lab}}\backslash\bD(T_\Co)$ is quasi-projective.
After passage to a neat subgroup of finite @{term:def:index} and the corresponding finite étale cover of $B$, Borel's extension theorem [@Bor72, Thm. 3.10] makes $\mathcal P$ algebraic.

The @{term:def:base-scheme/fibres}. Let $b,b'\in B$ with $\mathcal P(b) = \mathcal P(b')$.
Then there is a @{term:not:k3-automorphism-data/hodge-isometry} $g\colon H^2(\widehat X_b,\bZ)\to H^2(\widehat X_{b'},\bZ)$ that carries the labels of $b$ to the labels of $b'$.
Each @{term:def:endomorphism-monoid/involution} acts by $+1$ on its @{term:def:invariant_coinvariant_lattices/invariant-lattice} and by $-1$ on the @{term:def:orthogonal-complement/orthogonal-complement}, so $g$ intertwines the @{term:def:endomorphism-monoid/involutions} of $b$ and $b'$.
Let $\sigma\colon\widehat Y=\Bl_{p_0}Y\to Y$ be the blow-up and $e$ its exceptional curve.
By part (1) of @lem:face-at-H, $\alpha_b = \widehat\pi_b^*e$, and $H_b = \widehat\pi_b^*\sigma^*\OO_Y(1,1)$, so
$$2H_b-\alpha_b = \widehat\pi_b^*\qty{\sigma^*\OO_Y(2,2)-e} = \widehat\pi_b^*(-K_{\widehat Y}).$$
The surface $\widehat Y$ is a @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} of @{term:def:degree-of-del-pezzo-surface/degree} $7$, so $-K_{\widehat Y}$ is @{term:def:ample-line-bundle}, and $\widehat\pi_b$ is finite, so $2H_b-\alpha_b$ is @{term:def:ample-line-bundle}.
The isometry $g$ carries $2H_b-\alpha_b$ to the @{term:def:ample-line-bundle/ample-class} $2H_{b'}-\alpha_{b'}$, so by the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] $g = \varphi^*$ for an @{term:def:isomorphism-of-objects/isomorphism} $\varphi\colon\widehat X_{b'}\to\widehat X_b$.
The action of the @{term:def:endomorphism-monoid/automorphism-group} of a @{term:def:k3-surface/k3-surface} on its second cohomology is @{term:def:permutation-representation/faithful}, so $\varphi$ conjugates $\widehat\iota_{\mathrm{dP},b'}$ to $\widehat\iota_{\mathrm{dP},b}$ and $\widehat\iota_{\Co,b'}$ to $\widehat\iota_{\Co,b}$.
So $\varphi$ descends to an automorphism of $\widehat X_b/\widehat\iota_{\mathrm{dP},b} = \widehat Y$ that @{term:def:commutative-diagram/commutes} with $\tau$, carries the branch curve of $b'$ to the branch curve of $b$, and @{term:def:group-orbit/preserves} $e$ because $g(\alpha_b)=\alpha_{b'}$.
It therefore descends to an element of $G$ that carries $b'$ to $b$.
Conversely, an element of $G$ that carries $b'$ to $b$ lifts to an @{term:def:isomorphism-of-objects/isomorphism} $\widehat X_{b'}\to\widehat X_b$ that @{term:def:commutative-diagram/commutes} with both @{term:def:endomorphism-monoid/involutions} and @{term:def:group-orbit/preserves} $H$ and $\alpha$, so $\mathcal P(b) = \mathcal P(b')$.

The @{term:def:codomain-of-a-map/image}. The identity component of the centralizer of $\tau$ in $\Aut(Y)$ is the product of the diagonal tori of the two factors $\mathrm{PGL}_2$, which fixes each $\tau$-fixed point.
So $\dim G = 2$, and by (1) every @{term:def:base-scheme/fibre} of $\mathcal P$ has dimension at most $2$.
By @prop:one-node-connected, $B$ is a nonempty open subset of a @{term:def:projective-morphism-of-schemes} of dimension $11$, so the closure of the @{term:def:codomain-of-a-map/image} of $\mathcal P$ has dimension at least $11-2 = 9$.
The @{term:def:codomain-of-a-map/target} has dimension $\rank T_\Co-2 = 9$, so the closure of the @{term:def:codomain-of-a-map/image} is a component of the @{term:def:codomain-of-a-map/target}.
By Chevalley's theorem the @{term:def:codomain-of-a-map/image} is constructible, so it contains a nonempty Zariski-open subset of that component.
By generic smoothness in @{term:def:characteristic-of-field/characteristic} $0$, the differential of $\mathcal P$ has @{term:def:rank-of-free-module/rank} $9$ on a dense open subset of $B$.

*The very general member.* Let $v\in T_\Co$ be nonzero.
The set $\bD(T_\Co)\cap v^\perp$ is empty if $v^2\ge0$ and has dimension $8$ if $v^2<0$, so by (2) the set of $b\in B$ whose @{term:def:period-map/period} is @{term:def:orthogonal-complement/orthogonal} to a $\Gamma_{\mathrm{lab}}$-translate of $v$ is a proper @{term:def:closed-analytic-subset} of the @{term:def:irreducible-closed-subset/irreducible} variety $B$.
There are countably many $v$, so a very general $b$ lies in none of these subsets, and for such $b$ no nonzero class of $T_{\Co,b}$ is @{term:def:orthogonal-complement/orthogonal} to $H^{2,0}(\widehat X_b)$, that is, $T_{\Co,b}\cap\Pic(\widehat X_b) = 0$.
Let $x\in\Pic(\widehat X_b)$.
The automorphism $\widehat\iota_{\Co,b}$ @{term:def:group-orbit/preserves} $\Pic(\widehat X_b)$, so $x-I_{\Co,b}x$ lies in $T_{\Co,b}\cap\Pic(\widehat X_b) = 0$, and $x\in S_{\Co,b}$.
With @lem:one-node-picard-rank this gives $\Pic(\widehat X_b) = S_{\Co,b}$.
:::

::: {.theorem #thm:chamber-clause-fails title="the chamber clause of labeled Coble rigidity fails on the one-node locus"}
There are one-node members $b_0$ and $b_\star$ of the direct @{term:def:projective-variety/projective} construction whose tuples satisfy all five conditions of @sec-labeled-lattice-data, whose labels, degree-$4$ class and root are conjugate (@thm:a21-labels), and for which no isometry $\gamma\in\Orth(\lkt)$ with $\gamma H_{b_0}=H_{b_\star}$ and $\gamma\alpha_{b_0}=\alpha_{b_\star}$ that conjugates the two pairs of @{term:def:endomorphism-monoid/involutions} carries the chamber of the tuple at $b_0$ to the chamber of the tuple at $b_\star$.
:::

::: {.proof}
*The chamber.*
By @def:coble-kahler-chamber, the chamber of a member is the component of $\mathcal C_b\setminus\bigcup_{\delta\in\Delta_b}\delta^\perp$ containing the @{term:def:ample-cone}, inside $\Pic(\widehat X_b)\tensor\RR$, where $\Delta_b$ is the set of effective classes of square $-2$.
So $\mathfrak c_b$ is open in $\Pic(\widehat X_b)\tensor\RR$ and every @{term:def:facet-maximal-face/facet} of it lies in $\delta^\perp$ for some $\delta\in\Delta_b$, with normal $\pm\delta$: two @{term:def:saturation/primitive} classes defining the same hyperplane are proportional.
An isometry $\gamma$ with $\gamma\mathfrak c_{b_0}=\mathfrak c_{b_\star}$ therefore has $\gamma(\Pic(\widehat X_{b_0})\tensor\RR)=\Pic(\widehat X_{b_\star})\tensor\RR$, a chamber being open in its own linear span.

*The invariant.*
Put
$$\nu(b)\definedas\cardinality{\set{\delta\in\Pic(\widehat X_b):\ \delta^2=-2,\ \delta\cdot H_b=1}}.$$
For $\delta$ with $\delta^2=-2$, Riemann–Roch gives $h^0(\delta)+h^0(-\delta)\ge1$, and $H_b$ is @{term:def:nef-cone/nef} (@prop:tuple-of-the-construction, part 3) with $H_b\cdot(-\delta)=-1<0$, so $-\delta$ is not effective and $\delta$ is.
Write $k\definedas\delta\cdot e_b$ and $m\definedas\delta\cdot f_b$; both are $\ge0$ because $e_b=\widehat\pi_b^*h_1$ and $f_b=\widehat\pi_b^*h_2$ are @{term:def:nef-cone/nef} and $\delta$ is effective, and $k+m=\delta\cdot H_b=1$.
So $(k,m)$ is $(1,0)$ or $(0,1)$, and every component of $\delta$ is contracted by one and the same of the two ruling fibrations, hence lies in a @{term:def:base-scheme/fibre} of it; no component is a whole @{term:def:base-scheme/fibre}, because $H_b$ of a @{term:def:base-scheme/fibre} is $2$.
Components in different @{term:def:base-scheme/fibres} are disjoint and a @{term:def:base-scheme/fibre} with two components has negative semidefinite intersection matrix, so a $\delta$ of square $-2$ is supported on a single reducible @{term:def:base-scheme/fibre}, where it is a proper sub-divisor.
Conversely a component of a reducible ruling @{term:def:base-scheme/fibre} of $H_b$-degree $1$ is such a class, components of reducible @{term:def:base-scheme/fibres} of a genus-one fibration of a @{term:def:k3-surface/k3-surface} being $(-2)$-curves.
So $\nu(b)$ is the number of components of $H_b$-degree $1$ in the reducible @{term:def:base-scheme/fibres} of the two fibrations, and an isometry with $\gamma H_{b_0}=H_{b_\star}$ and $\gamma(\Pic(\widehat X_{b_0})\tensor\RR)=\Pic(\widehat X_{b_\star})\tensor\RR$ carries the set counted for $b_0$ onto the set counted for $b_\star$. Hence $\nu(b_0)=\nu(b_\star)$.

*The two members.*
Take
$$f_0=5x^4y^4-2x^4y^2+3x^4+x^3y^3-4x^3y+2x^2y^4+x^2y^2+2x^2-3xy^3+7xy-y^4-5y^2,$$
$$f_\star=8x^4y^4+7x^4y^2+6x^4+5x^3y^3+4x^3y+3x^2y^4+2x^2y^2+3x^2-13xy^3-28xy-10y^4+13y^2.$$
Both are $\tau$-invariant, both vanish at $p$ with @{term:def:polarization/nondegenerate} quadratic part, $2x^2+7xy-5y^2$ and $3x^2-28xy+13y^2$, and both branch curves are smooth away from $p$: the Jacobian ideal (@cons:pf-from-jacobian) is $\generators{x,y}$ in the chart at $p$ and the unit ideal in each of the other three charts of $\PP^1\times\PP^1$.
So both are members of @prop:one-node-family and the tuples attached to them by @prop:tuple-of-the-construction satisfy the five conditions.

For $b_0$ the $y$-discriminant of $f_0$ is $x^2$ times a squarefree polynomial of @{term:def:degree-of-polynomial/degree} $22$ coprime to $x^2-1$, the $x$-discriminant is $y^2$ times a squarefree polynomial of @{term:def:degree-of-polynomial/degree} $22$, and the leading $x$-coefficient is the squarefree $5y^4-2y^2+3$.
A ruling whose @{term:def:base-scheme/fibre} is not reduced gives a multiple root of the relevant discriminant, and a simple root of a discriminant which is otherwise squarefree means exactly one double point, that is a @{term:def:nodal-curve/nodal} @{term:def:base-scheme/fibre}; so every ruling of either fibration away from the node's has an @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-curve/nodal} @{term:def:base-scheme/fibre}.
The ruling through $p$ is $F_1=\set{x=0}$, and its @{term:def:strict-transform} $\widetilde F_1$ in $\Bl_pY$ satisfies $h_1=[\widetilde F_1]+[e]$; applying $\widehat\pi_b^*$ and using $\widehat\pi_b^*e=D_b$ (@lem:face-at-H, part 1) gives $L_1=\widehat\pi_b^*\widetilde F_1+D_b$, so that @{term:def:base-scheme/fibre} is $\widehat\pi_b^*F_1=(L_1-D_b)+D_b$, with $H_b$-degrees $2$ and $0$, and the @{term:def:base-scheme/fibres} at $x=\infty$ and at $y=\infty$ are smooth [elliptic]{.other-sense}.
None of those @{term:def:base-scheme/fibres} contributes a component of $H_b$-degree $1$, so $\nu(b_0)=0$.

For $b_\star$ the $y$-discriminant is $x^2(x-1)^2(x+1)^2$ times a squarefree polynomial of @{term:def:degree-of-polynomial/degree} $18$ that does not vanish at $x=0,1,-1$, the $x$-discriminant is $y^2$ times a squarefree polynomial of @{term:def:degree-of-polynomial/degree} $22$, the leading $x$-coefficient is the squarefree $8y^4+7y^2+6$, and $f_\star(1,y)=(y-1)^2(y-3)^2$ and $f_\star(-1,y)=(y+1)^2(y+3)^2$.
So $\set{x=1}$ and $\set{x=-1}$ are the only reducible @{term:def:base-scheme/fibres} away from the node's, and over each the @{term:def:base-scheme/fibre} is $\widehat\pi_b^*h_1=C_++C_-$ with $C_\pm$ smooth rational, $C_\pm\cdot \widehat\pi_b^*h_1=0$ and $C_+\cdot C_-=2$, whence $C_\pm^2=-2$ and $C_\pm\cdot H_{b_\star}=C_\pm\cdot\widehat\pi_b^*h_2=1$.
On such a @{term:def:base-scheme/fibre} a class $aC_++bC_-$ has square $-2(a-b)^2$ and $H_{b_\star}$-degree $a+b$, so the classes of square $-2$ and $H$-degree $1$ there are exactly $(a,b)=(1,0)$ and $(0,1)$, the two components; and on the node's @{term:def:base-scheme/fibre}, whose two components have $H$-degrees $0$ and $2$, the same computation gives none.
So $\nu(b_\star)=2+2=4$.

Thus $\nu(b_0)=0\ne4=\nu(b_\star)$, and no isometry with the stated properties exists.
The polynomial calculations are recorded in `computations/reports/coble_a21_chamber_fails.py` and `computations/reports/coble_a21_chamber_fails-run.txt`.
:::

::: {.remark #rmk:the-reading-under-which-the-fourth-bullet-is-a-theorem-and-why-it-is-not-the-one-in-force title="Chambers in the labelled sublattice"}
The chamber cut out by the root arrangement of the labelled sublattice $\generators{e_b,f_b,\alpha_b}$ is determined by $H$ and $\alpha$ and is transported by every label-preserving isometry. The chamber of @def:coble-kahler-chamber instead uses the @{term:def:effective-irreducible-root/effective-roots} in the full Picard @{term:def:lattice/lattice} of the member. These chambers need not be conjugate [even]{.other-sense} when the labels are conjugate, by @thm:chamber-clause-fails.
:::

::: {.proposition #prop:del-pezzo-saturation-higher-k title="The del Pezzo invariant lattice for several fixed nodes"}
Let a reduced $\tau$-invariant curve $B\subset Y=\PP^1\times\PP^1$ of bidegree $(4,4)$ have $k\ge2$ @{term:def:nodal-curve/ordinary-nodes} at distinct $\tau$-fixed corners and be smooth elsewhere. Then $2\le k\le4$, $B$ is integral, and on the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} $X$ of its double cover the deck-invariant @{term:def:lattice/lattice} is exactly
$$
S_{\mathrm{dP}}=\pi^*\Pic(Y)\perp\bigoplus_{i=1}^k\ZZ D_i
\cong U(2)\perp A_1^{\oplus k},
$$
where the $D_i$ are the exceptional $(-2)$-curves. In particular this displayed @{term:def:lattice/lattice} is already @{term:def:saturation/saturated} in the full integral @{term:def:invariant_coinvariant_lattices/invariant-lattice}, for every member satisfying these hypotheses.
:::

::: {.proof}
There are four fixed corners, so $k\le4$. If $B$ were reducible, choose a nonempty proper union of components of bidegree $(a,b)$; its complementary union has bidegree $(4-a,4-b)$. Their total intersection is $4a+4b-2ab$. Every such intersection is one of the @{term:def:nodal-curve/ordinary-nodes}, with multiplicity one and no triple branch. For integral $0\le a,b\le4$, excluding $(0,0),(4,4)$, the intersection is at least four, with equality only at $(1,0),(0,1),(3,4),(4,3)$. This follows by minimizing the linear expression in $a$ for each $b=0,1,2,3,4$. Reducibility would therefore force $k=4$ and a ruling component meeting the complement at four distinct fixed corners. A ruling contains at most two fixed corners, a contradiction. Thus $B$ is integral and its normalization has genus $(4-1)(4-1)-k=9-k$.

Blow up the $k$ nodes of $Y$. The smooth branch @{term:def:strict-transform} is anti-bicanonical on the blown-up surface, so its double cover is the [minimal]{.other-sense} K3 resolution $X$. The exceptional curve of each blowup meets the branch in two distinct points; its @{term:def:codomain-of-a-map/inverse-image} $D_i$ is a smooth rational double cover branched at those two points. The deck @{term:def:endomorphism-monoid/involution} @{term:def:group-orbit/preserves} $D_i$ but does not fix it pointwise. Its entire fixed locus is therefore the genus-$(9-k)$ ramification curve. The fixed-locus formula @prop:nikulin-fixed-locus gives $r-a=0$ and $r+a=22-2(9-k)$, hence $r=a=k+2$ and $|\det S_{\mathrm{dP}}|=2^{k+2}$.

The two @{term:def:pullback-of-divisor/pullback} ruling classes have intersection matrix $U(2)$, each $D_i$ has square $-2$, and they are mutually @{term:def:orthogonal-complement/orthogonal} because the $D_i$ are contracted to distinct points of $Y$. All these classes are invariant. Their direct sum has full @{term:def:rank-of-free-module/rank} $k+2$ and determinant of absolute value $4\cdot2^k=2^{k+2}$. The square of its @{term:def:index} in $S_{\mathrm{dP}}$ is the ratio of the two determinants, namely one.
:::

::: {.proposition #prop:twist-pair-not-construction-pair title="the pair $\{I_\En,I_\Co\}$ is not the pair of a one-node member"}
Let $b$ be a one-node member.
No isometry of $\lkt$ conjugates the set $\{I_\En,I_\Co\}$ of @cons:coble-involution to the set $\{I_{\Co,b},I_{\mathrm{dP},b}\}$.
:::

::: {.proof}
For commuting @{term:def:endomorphism-monoid/involutions} $A,A'$ of $\lkt$ and signs $\epsilon,\epsilon'\in\{\pm1\}$, let $r_{\epsilon\epsilon'}(A,A')$ be the @{term:def:rank-of-free-module/rank} of the subspace of $\lkt\otimes\bQ$ on which $A$ acts by $\epsilon$ and $A'$ acts by $\epsilon'$.
A conjugation @{term:def:group-orbit/preserves} these four @{term:def:rank-of-free-module/ranks}, and exchanging $A$ and $A'$ exchanges $r_{+-}$ and $r_{-+}$.
So the multiset of the four @{term:def:rank-of-free-module/ranks} is an invariant of the set $\{A,A'\}$ under conjugation.

The @{term:def:endomorphism-monoid/involutions} $I_\Co$ and $I_\En$ commute, because $I_\En(\alpha) = -\alpha$.
By @prop:coble-eigenspaces, over $\bQ$ the @{term:def:endomorphism-monoid/involution} $I_\Co$ acts by $+1$ on $S_\En\oplus\bZ\alpha$ and by $-1$ on $T_\Co$, and $I_\En$ acts by $+1$ on $S_\En$ and by $-1$ on $\bZ\alpha\oplus T_\Co\subseteq T_\En$.
So
$$\qty{r_{++},r_{+-},r_{-+},r_{--}}(I_\Co,I_\En) = (10,1,0,11).$$

For the member $b$, @lem:one-node-picard-rank gives $\rank S_{\mathrm{dP},b} = 3$, $\rank S_{\Co,b} = 11$ and $S_{\mathrm{dP},b}\subseteq S_{\Co,b}$.
So $r_{++} = \rank S_{\mathrm{dP},b} = 3$, $r_{+-} = 11-3 = 8$, $r_{-+} = 0$ because the $(+1)$-eigenspace of $I_{\mathrm{dP},b}$ lies in that of $I_{\Co,b}$, and $r_{--} = 22-11 = 11$:
$$\qty{r_{++},r_{+-},r_{-+},r_{--}}(I_{\Co,b},I_{\mathrm{dP},b}) = (3,8,0,11).$$
The multisets $\{10,1,0,11\}$ and $\{3,8,0,11\}$ differ.
:::

::: {.proposition #prop:reflected-pair-conjugacy title="The reflected pair is integrally conjugate, including the effective root"}
Let $I_{\mathrm{dP}}$ and $I_\En$ be the AEGS @{term:def:endomorphism-monoid/involutions} (see [@AEGS25, Def. 2.3, p. 586]). For every one-node member $b$ there is $g\in\Orth(\lkt)$ with
$$g\,(w_\alpha I_\En)\,g^{-1} = I_{\Co,b},\qquad g\,(w_\alpha I_{\mathrm{dP}})\,g^{-1} = I_{\mathrm{dP},b},\qquad g(H) = H_b,\qquad g(\alpha) = \alpha_b.$$
The two reflected @{term:def:endomorphism-monoid/involutions} commute. This is @thm:reflected-pair-integral-gluing, applied in the inverse direction. The unreflected pair has different invariant @{term:def:rank-of-free-module/ranks} by @prop:twist-pair-not-construction-pair, and the chamber [comparison]{.other-sense} fails by @thm:chamber-clause-fails.
:::

::: {.proof}
Let $m_b$ be the integral marking of @thm:reflected-pair-integral-gluing.
It intertwines the actual pair with the reflected pair and carries $(H_b,\alpha_b)$ to $(H,\alpha)$, including the sign of the @{term:def:effective-irreducible-root/effective-root}.
Set $g=m_b^{-1}$ in the chosen @{term:def:lattice/lattice} coordinates.
Inverting the two intertwining identities gives both displayed conjugations, and inverting the last two equalities gives the labelled classes.
The actual pair @{term:def:commutative-diagram/commutes}, hence so does its conjugate.
The [comparisons]{.other-sense} for the unreflected pair and for the chamber are respectively @prop:twist-pair-not-construction-pair and @thm:chamber-clause-fails.
:::

## The embedded comparison chain {#sec-embedded-chain}

The root $\alpha$ determines the embedded chain

$$
T_{\Co}
  =\alpha^\perp_{T_{\mathrm{En}}}
  \embeds T_{\mathrm{En}}
  \embeds T_{\mathrm{dP}}
  \embeds L_{K3}.
$$

The geometric construction gives $T_\Co$ as the anti-invariant @{term:def:lattice/lattice} of $I_\Co$. For the Coble-to-Enriques chains, @prop:coble-enriques-ambient-isometry gives the ambient isometry in $L_{K3}$ and its action on the labels.
