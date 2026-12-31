# Coble lattice conventions {#sec-coble-lattices}

We use the root and the embedding of @prop:coble-transcendental.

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

::: {.proof proves="prop:coble-eigenspaces"}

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

::: {.proof proves="prop:coble-involution-conjugacy"}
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

::: {.proof proves="lem:one-node-picard-rank"}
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

::: {.proof proves="prop:one-node-period-image"}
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

::: {.proof proves="thm:chamber-clause-fails"}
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

::: {.proof proves="prop:del-pezzo-saturation-higher-k"}
There are four fixed corners, so $k\le4$. If $B$ were reducible, choose a nonempty proper union of components of bidegree $(a,b)$; its complementary union has bidegree $(4-a,4-b)$. Their total intersection is $4a+4b-2ab$. Every such intersection is one of the @{term:def:nodal-curve/ordinary-nodes}, with multiplicity one and no triple branch. For integral $0\le a,b\le4$, excluding $(0,0),(4,4)$, the intersection is at least four, with equality only at $(1,0),(0,1),(3,4),(4,3)$. This follows by minimizing the linear expression in $a$ for each $b=0,1,2,3,4$. Reducibility would therefore force $k=4$ and a ruling component meeting the complement at four distinct fixed corners. A ruling contains at most two fixed corners, a contradiction. Thus $B$ is integral and its normalization has genus $(4-1)(4-1)-k=9-k$.

Blow up the $k$ nodes of $Y$. The smooth branch @{term:def:strict-transform} is anti-bicanonical on the blown-up surface, so its double cover is the [minimal]{.other-sense} K3 resolution $X$. The exceptional curve of each blowup meets the branch in two distinct points; its @{term:def:codomain-of-a-map/inverse-image} $D_i$ is a smooth rational double cover branched at those two points. The deck @{term:def:endomorphism-monoid/involution} @{term:def:group-orbit/preserves} $D_i$ but does not fix it pointwise. Its entire fixed locus is therefore the genus-$(9-k)$ ramification curve. The fixed-locus formula @prop:nikulin-fixed-locus gives $r-a=0$ and $r+a=22-2(9-k)$, hence $r=a=k+2$ and $|\det S_{\mathrm{dP}}|=2^{k+2}$.

The two @{term:def:pullback-of-divisor/pullback} ruling classes have intersection matrix $U(2)$, each $D_i$ has square $-2$, and they are mutually @{term:def:orthogonal-complement/orthogonal} because the $D_i$ are contracted to distinct points of $Y$. All these classes are invariant. Their direct sum has full @{term:def:rank-of-free-module/rank} $k+2$ and determinant of absolute value $4\cdot2^k=2^{k+2}$. The square of its @{term:def:index} in $S_{\mathrm{dP}}$ is the ratio of the two determinants, namely one.
:::

::: {.proposition #prop:twist-pair-not-construction-pair title="the pair $\{I_\En,I_\Co\}$ is not the pair of a one-node member"}
Let $b$ be a one-node member.
No isometry of $\lkt$ conjugates the set $\{I_\En,I_\Co\}$ of @cons:coble-involution to the set $\{I_{\Co,b},I_{\mathrm{dP},b}\}$.
:::

::: {.proof proves="prop:twist-pair-not-construction-pair"}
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

## The four-label group and the chamber-preserving group

::: {.theorem #thm:reflected-pair-integral-gluing title="Integral comparison of the actual one-node labels with the reflected AEGS pair"}

Let $b$ be any one-node member of @prop:tuple-of-the-construction. In the AEGS marking of $\lkt=U_1\perp U_2\perp U_3\perp E_{8,1}\perp E_{8,2}$, take $\alpha=a-b'$ and $\beta=a+b'$ for a standard @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} $(a,b')$ of $U_1$. Write $J_\Co=s_\alpha I_\En$ and $J_{\mathrm{dP}}=s_\alpha I_{\mathrm{dP}}$ with the two operators of [@AEGS25, Def. 2.3, printed p. 586]. There exists an integral marking of the actual resolved cover intertwining $(I_{\Co,b},I_{\mathrm{dP},b})$ with $(J_\Co,J_{\mathrm{dP}})$, carrying $H_b$ to $h$ and the @{term:def:effective-irreducible-root/effective-root} $\alpha_b$ to $\alpha$. The unreflected smooth pair cannot be conjugate to the actual pair. After restricting the four-label centralizer to the chosen @{term:def:hsd-period-domain/period} component, its restriction @{term:def:codomain-of-a-map/image} is exactly the Heegner @{term:def:codomain-of-a-map/image} in $\Orth^+(T_\Co)$. No memberwise chamber condition is imposed in this equality.
:::

::: {.proof proves="thm:reflected-pair-integral-gluing"}

The AEGS formulas give $I_\En(v,u,u',e,e')=(-v,u',u,e',e)$ and $I_{\mathrm{dP}}(v,u,u',e,e')=(-v,u',u,-e,-e')$. Hence the common reflected model has
$$
S=\Delta U(2)\perp\Delta E_8(2)\perp\ZZ\alpha,\quad
S_{\mathrm{dP}}=\Delta U(2)\perp\ZZ\alpha,\quad
T=\ZZ\beta\perp\Delta^- U(2)\perp\Delta^-E_8(2).
$$
Here $\Delta U(2)$ denotes the diagonal copy of the unscaled $U$ in $U_2\perp U_3$, with its induced form (similarly for the other diagonal and antidiagonal copies). Both reflected @{term:def:endomorphism-monoid/involutions} fix $\alpha$; the unreflected pair has invariant @{term:def:rank-of-free-module/ranks} $10,2$ while the actual one-node pair has invariant @{term:def:rank-of-free-module/ranks} $11,3$.

On the actual member, $S_b\cong\latI_{1,10}(2)$ (@lem:one-node-picard-rank) and $S_{\mathrm{dP},b}=\ZZ e_b+\ZZ f_b+\ZZ\alpha_b\cong U(2)\perp\langle-2\rangle$ (@prop:det-saturation-del-pezzo). The quotient $p:\widehat X_b\to W_b=\widehat X_b/I_{\Co,b}$ is smooth since the fixed locus consists of the exceptional smooth rational curve, with local action a @{term:def:reflection-in-a-vector/reflection} transverse to that curve. The double cover formula, with branch half-line bundle $L$ on $W_b$, gives $p^*L=\OO_{\widehat X_b}(\alpha_b)$ and $p^*(K_{W_b}+L)=K_{\widehat X_b}=0$. Thus $p^*K_{W_b}=-\alpha_b$ in cohomology. Transfer identifies the rational cohomology of the quotient with the invariant rational cohomology, of @{term:def:rank-of-free-module/rank} $11$; the @{term:def:free-module/free} integral intersection @{term:def:lattice/lattice} of the smooth compact oriented surface $W_b$ is unimodular by Poincare duality. Its @{term:def:pullback-square}, with form multiplied by two, has determinant of absolute value $2^{11}$, equal to that of $S_b$, and is contained in $S_b$, so is all of $S_b$. The @{term:def:canonical-bundle/canonical-class} is @{term:def:characteristic-vector/characteristic} by the Wu formula. It follows that $\alpha_b$ is @{term:def:characteristic-vector/characteristic} for the halved integral form on $S_b$. In that halved form $e_b,f_b$ span a unimodular $U$, and $\alpha_b$ is an @{term:def:orthogonal-complement/orthogonal} unit of square $-1$, so their @{term:def:orthogonal-complement/orthogonal-complement} is @{term:def:even-lattice/even} unimodular @{term:def:definiteness/negative-definite} of @{term:def:rank-of-free-module/rank} eight, hence $E_8$ (uniqueness of the @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of @{term:def:rank-of-free-module/rank} eight). Therefore there is an isometry $\psi:S_b\to S$ taking the two specified ruling classes to the diagonal @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis}, and $\alpha_b$ to $\alpha$. In particular it takes $H_b=e_b+f_b$ to $h$ and the actual rank-three del Pezzo @{term:def:invariant_coinvariant_lattices/invariant-lattice} to the model's rank-three del Pezzo @{term:def:invariant_coinvariant_lattices/invariant-lattice}.

To extend integrally, let $\gamma_b:A_{S_b}\to A_{T_b}$ and $\gamma:A_S\to A_T$ be the actual anti-isometries of the primitive-complement gluings in the two unimodular K3 @{term:def:lattice/lattices}. The ambient @{term:def:overlattice/overlattices} are precisely the @{term:def:codomain-of-a-map/inverse-images} of their graphs in the respective @{term:def:metric-dual/dual} direct sums [@Nik80, Prop. 1.6.1, before Cor. 1.6.2 on printed p. 112]. Both complements have @{term:def:signature} $(2,9)$ and the same $2$-elementary discriminant form (opposite that of the isometric @{term:def:invariant_coinvariant_lattices/invariant-lattices}); by [@Nik80, Thm. 3.6.2, printed p. 144] take an isometry $\varphi_0:T_b\to T$. The automorphism $\bar\varphi_0^{-1}\gamma\bar\psi\gamma_b^{-1}$ of $A_{T_b}$ @{term:def:form-categories/preserves} the @{term:def:discquad}, and lifts to $\chi\in\Orth(T_b)$ by [@Nik80, Thm. 3.6.3, printed p. 144], since $T_b$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary. Set $\varphi=\varphi_0\chi$. Now $\bar\varphi\gamma_b=\gamma\bar\psi$, so $\psi\perp\varphi$ maps the entire actual gluing graph onto the model graph. It extends integrally to the K3 @{term:def:lattice/lattices}. It conjugates both @{term:def:endomorphism-monoid/involutions} because it carries their respective fixed rational subspaces to the fixed rational subspaces (an @{term:def:orthogonal-complement/orthogonal} @{term:def:endomorphism-monoid/involution} is determined by this subspace). For the plane-model @{term:def:numerical-polarization/polarization} $\tilde h_\Co$ of @prop:coble-cover-marking, the two ruling classes $F_1,F_2$ give the very same labelled @{term:def:orthogonal-sum/orthogonal} decomposition by @prop:coble-enriques-polarized-match. Apply the same graph-gluing argument to identify that labelled @{term:def:lattice/lattice} with the actual one-node model: the plane-model $H=\tilde h_\Co$ goes to $h$ and the ramification class goes to $\alpha$ (compose with the model root @{term:def:reflection-in-a-vector/reflection} if the opposite sign convention for $\delta$ was chosen). The rank-two operator of @prop:coble-cover-marking corresponds to the unreflected del Pezzo operator, and its composition with the ramification @{term:def:reflection-in-a-vector/reflection} corresponds to the actual rank-three geometric operator.

In this marking an ambient four-label isometry fixing $\alpha$ @{term:def:commutative-diagram/commutes} with $s_\alpha$ and therefore with the unreflected operators as well. Conversely any lift of an element of the AEGS Heegner @{term:def:group-orbit/stabilizer} @{term:def:commutative-diagram/commutes} with $I_\En$ and fixes $h$ by Def. 2.6; it @{term:def:group-orbit/preserves} the line $\ZZ\alpha$, and after composing with $s_\alpha$ if necessary fixes $\alpha$ without changing its restriction to $T$. On $S_\En=U(2)\perp E_8(2)$ the only @{term:def:isotropic-subspace/isotropic-vectors} pairing $2$ with $h$ are the two diagonal @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors: writing such a vector as $xe+yf+r$ gives $x+y=1$ and $4xy+r^2=0$, so $xy=x(1-x)\le0$ and $r^2\le0$ force $r=0$, $x=0$ or $1$. Thus the lift @{term:def:group-orbit/preserves} the diagonal $U(2)$, hence @{term:def:commutative-diagram/commutes} with $I_{\mathrm{dP}}$, whose invariant rational subspace is precisely this plane. It also @{term:def:commutative-diagram/commutes} with both reflected @{term:def:endomorphism-monoid/involutions}. This proves equality of the four-label restriction @{term:def:codomain-of-a-map/image} with the Heegner @{term:def:codomain-of-a-map/image}. At a member with $N_b=S_b$ the chamber is automatic.
:::

::: {.proposition #prop:reflected-pair-conjugacy title="The reflected pair is integrally conjugate, including the effective root"}
Let $I_{\mathrm{dP}}$ and $I_\En$ be the AEGS @{term:def:endomorphism-monoid/involutions} (see [@AEGS25, Def. 2.3, p. 586]). For every one-node member $b$ there is $g\in\Orth(\lkt)$ with
$$g\,(w_\alpha I_\En)\,g^{-1} = I_{\Co,b},\qquad g\,(w_\alpha I_{\mathrm{dP}})\,g^{-1} = I_{\mathrm{dP},b},\qquad g(H) = H_b,\qquad g(\alpha) = \alpha_b.$$
The two reflected @{term:def:endomorphism-monoid/involutions} commute. This is @thm:reflected-pair-integral-gluing, applied in the inverse direction. The unreflected pair has different invariant @{term:def:rank-of-free-module/ranks} by @prop:twist-pair-not-construction-pair, and the chamber [comparison]{.other-sense} fails by @thm:chamber-clause-fails.
:::

::: {.proof proves="prop:reflected-pair-conjugacy"}
Let $m_b$ be the integral marking of @thm:reflected-pair-integral-gluing.
It intertwines the actual pair with the reflected pair and carries $(H_b,\alpha_b)$ to $(H,\alpha)$, including the sign of the @{term:def:effective-irreducible-root/effective-root}.
Set $g=m_b^{-1}$ in the chosen @{term:def:lattice/lattice} coordinates.
Inverting the two intertwining identities gives both displayed conjugations, and inverting the last two equalities gives the labelled classes.
The actual pair @{term:def:commutative-diagram/commutes}, hence so does its conjugate.
The [comparisons]{.other-sense} for the unreflected pair and for the chamber are respectively @prop:twist-pair-not-construction-pair and @thm:chamber-clause-fails.
:::

## The one-node period image

::: {.theorem #thm:effective-roots-are-the-h-positive-ones title="At every member the effective classes of square $-2$ are the member's $H$-positive ones, with $\alpha_b$"}

In the situation of @prop:one-node-family, at every member $b$ of the construction,
$$\Delta_b = \set{\gamma\in\Pic(\widehat X_b) : \gamma^2 = -2,\ H_b\cdot\gamma>0}\cup\set{\alpha_b},$$
and $\alpha_b$ is the only class of $\Delta_b$ @{term:def:orthogonal-complement/orthogonal} to $H_b$.

So @thm:chamber-pinned-by-labels, part 1, holds at every member once $S_{\Co,b}$ is replaced by the member's own Picard @{term:def:lattice/lattice}, and the member's arrangement is a function of $H_b$ and $\Pic(\widehat X_b)$ alone.
:::

::: {.proof proves="thm:effective-roots-are-the-h-positive-ones"}

Let $\gamma\in\Pic(\widehat X_b)$ have $\gamma^2 = -2$. If the effective sign of $\pm\gamma$ is $\gamma$ then $H_b\cdot\gamma\ge0$ because $H_b$ is @{term:def:nef-cone/nef} (@prop:tuple-of-the-construction, part 3) and $\gamma$ is a nonnegative combination of effective curves; and if $H_b\cdot\gamma = 0$ then $\gamma = \alpha_b$ by @lem:face-at-H, part 4.

Conversely, let $h\definedas H_b\cdot\gamma>0$. Riemann--Roch gives $h^0(\gamma)+h^0(-\gamma) = 1+h^1(\gamma)\ge1$, and $H_b\cdot(-\gamma) = -h<0$ with $H_b$ @{term:def:nef-cone/nef} excludes $h^0(-\gamma)>0$; so $h^0(\gamma)>0$ and $\gamma$ is effective. This is the argument @thm:chamber-clause-fails runs on its $H$-degree-one classes, and it does not use the @{term:def:degree-line-bundle-curve/degree} beyond its sign.
:::

::: {.theorem #thm:direct-period-misses-root-walls title="no period of the direct construction lies on a root divisor of $T_\Co$"}
Let $X$ be a @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surface}, $\iota$ a nonsymplectic @{term:def:endomorphism-monoid/involution} of $X$, $h$ an @{term:def:ample-line-bundle/ample-class} fixed by $\iota^*$, and $T\subset H^2(X,\ZZ)$ the $(-1)$-eigenspace of $\iota^*$.
Then $T\intersect\Pic(X)$ contains no class of square $-2$.

Consequently at every member $b$ of the direct one-node construction (@prop:one-node-family), with its Coble @{term:def:endomorphism-monoid/involution} $\widehat\iota_{\Co,b}$, its @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_{\Co,b}$, its anti-invariant @{term:def:lattice/lattice} $T_{\Co,b}=S_{\Co,b}^{\perp}$ and $A_b=2H_b-\alpha_b$, the @{term:def:lattice/lattice} $T_{\Co,b}\intersect\Pic(\widehat X_b)$ contains no class of square $-2$.
Equivalently, the @{term:def:period-map/period} of $\widehat X_b$ is @{term:def:orthogonal-complement/orthogonal} to no $(-2)$-vector of $T_{\Co,b}$: the @{term:def:codomain-of-a-map/image} of the direct @{term:def:period-map/period-map} is disjoint from the $(-2)$-Heegner divisor of $T_\Co$.

This is the obstruction to ampleness on the $(-2)$-Heegner divisor [@DK13, §3, paragraph following equation (3.3), arXiv v1]. The same necessary condition occurs for real polarized K3 @{term:def:period-map/periods} (see [@Nik80, §3.10, discussion preceding Definition 3.10.2]).

:::

::: {.proof proves="thm:direct-period-misses-root-walls"}

Let $\delta\in T\intersect\Pic(X)$ with $\delta^2=-2$.

The @{term:def:ample-line-bundle/ample-class} is @{term:def:orthogonal-complement/orthogonal} to $\delta$.
The action $\iota^*$ is an isometry fixing $h$ and negating $\delta$, so
$$h\cdot\delta=(\iota^*h)\cdot(\iota^*\delta)=-h\cdot\delta,$$
an equality in $\ZZ$, hence $h\cdot\delta=0$.
At a member, $A_b$ is fixed by $\widehat\iota_{\Co,b}$, because $H_b$ and $\alpha_b$ are fixed by both @{term:def:endomorphism-monoid/involutions} of the tuple (@sec-labeled-lattice-data, and @prop:tuple-of-the-construction for the members of the construction).
So $A_b\in S_{\Co,b}$, which is @{term:def:orthogonal-complement/orthogonal} to $T_{\Co,b}$: these are the two eigenspaces of an isometry, and for $s\in S_{\Co,b}$ and $t\in T_{\Co,b}$ one has $s\cdot t=(\widehat\iota_{\Co,b}^*s)\cdot(\widehat\iota_{\Co,b}^*t)=-s\cdot t$.
And $A_b$ is @{term:def:ample-line-bundle}: $2H_b-\alpha_b=\widehat\pi_b^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ @{term:def:ample-line-bundle} and $\widehat\pi_b$ finite (@prop:one-node-period-image).

*The class is effective up to sign.*
Riemann–Roch on a @{term:def:k3-surface/k3-surface} reads [@AN06, equation (11)]
$$l(\delta)+l(-\delta)=h^1(\delta)+\tfrac12\delta^2+2\ge\tfrac12\delta^2+2=1,$$
so one of $\pm\delta$ is effective.

*The contradiction.*
Let $D\ne0$ be an effective divisor whose class is $\pm\delta$, so that $h\cdot D=0$.
A positive multiple of an @{term:def:ample-line-bundle/ample-class} embeds the surface into @{term:def:projective-morphism-of-schemes}. Each component of $D$ has positive @{term:def:degree-line-bundle-curve/degree} in that embedding, and its multiplicity is positive.
So $h\cdot D>0$, a contradiction.

From algebraicity to the @{term:def:period-map/period}.
A class of $T_{\Co,b}$ is @{term:def:orthogonal-complement/orthogonal} to the @{term:def:period-map/period} $\omega_b$ exactly when it lies in $H^{1,1}(\widehat X_b)$, and on a @{term:def:k3-surface/k3-surface} the integral classes of type $(1,1)$ are exactly the classes of divisors by @prop:k3-ns-transcendental(1).
So no $(-2)$-vector of $T_{\Co,b}$ is @{term:def:orthogonal-complement/orthogonal} to $\omega_b$.
:::

::: {.remark #rmk:where-the-argument-stops-and-what-it-leaves-to-the-discriminant-form title="Root effectivity and the additional ample-class obstruction"}
The Riemann--Roch argument above excludes all roots of $T_\Co$ and says nothing by itself about square $-4$ classes, which can be ineffective in both signs. The additional excluded divisors are determined by @thm:B24: project all roots of the full K3 @{term:def:lattice/lattice} @{term:def:orthogonal-complement/orthogonal} to the actual @{term:def:ample-line-bundle/ample-class} $A=2H-\alpha$ through the fixed @{term:def:saturation/primitive} gluing. This gives precisely the square-$-4$ vectors whose half-classes belong to the explicitly defined $121$-element subset $\mathcal B$ of $\{q_T=1\}$. The full level set has $496$ elements. The bound on projected @{term:not:lattice-basic-invariants/norms} follows from the negative definiteness of $A^\perp$ on the invariant side; a finite search without that reduction would not prove completeness.
:::

The @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} of the auxiliary one-node cover-tuple stack is $O/\Gamma_{\mathrm{lab}}$ (@thm:B24; @thm:B25). The memberwise chamber subgroup varies with the member. Its [comparison]{.other-sense} with the intrinsic degree-two stack identifies the @{term:def:codomain-of-a-map/image} on complex geometric points and recovers the one-node auxiliary data and automorphisms (@thm:direct-projective-essential-image; @prop:second-involution-fibre); the family [comparison]{.other-sense} is @thm:unmarked-essential-image-and-two-fibres under its marking-cover hypotheses. The unpolarized classical Coble @{term:def:period-map/period} description is [@DK13, Proposition 3.2], with universal cover monodromy @thm:gamma-co-is-the-stack-monodromy. The direct [image]{.other-sense} omits classical @{term:def:period-map/periods} by @cor:direct-classical-coverage-fails. The relative contracted-pair, divisor and broader presentation [comparisons]{.other-sense} are @prob:cover-singular-equivalence and @prob:B21.

The whole root arrangement is excluded, while the actual split-fibre member in @thm:direct-period-meets-minus-four realizes a square-$-4$ hyperplane outside the excluded $121$-class set. Thus the excluded arrangement is a proper, nonempty part of the negative Heegner arrangement.

::: {.remark #rmk:coble-discriminant-levels title="Discriminant values, divided vectors and the 121 excluded classes"}
For $q_L([x])=x^2\bmod2\ZZ$, the numbers of classes at the four possible values are

| @{term:def:lattice/lattice} | $q=0$ | $q=\frac12$ | $q=1$ | $q=\frac32$ |
|:--|--:|--:|--:|--:|
| $S_\Co=I_{1,10}(2)$ | $528$ | $496$ | $496$ | $528$ |
| $T_\Co=I_{2,9}(2)$ | $528$ | $528$ | $496$ | $496$ |

These counts follow directly from parity vectors: a vector with $p$ [odd]{.other-sense} positive coordinates and $q$ [odd]{.other-sense} negative coordinates has value $(p-q)/2\bmod2$. Equivalently, reduce $(1+z)(1+z^3)^{10}$ and $(1+z)^2(1+z^3)^9$ modulo $z^4-1$ and read the coefficients of $1,z,z^2,z^3$. The explicit count $120+240+136=496$ at value one is proved in @thm:B24.

The integral vector and its divided @{term:def:lattice-discriminant-class/discriminant-class} must be distinguished. For a @{term:def:saturation/primitive} $v\in T_\Co$, @{term:def:lattice-divisibility/divisibility} is two and $q_T([v/2])=v^2/4\bmod2$; hence squares $-2,-4,-6,-8$ give values $\frac32,1,\frac12,0$, respectively. The class $[v]$ itself is zero. The $121$ classes in @thm:B24 are the @{term:def:codomain-of-a-map/images} of the $242$ roots of $A^{\perp I_{1,10}}=E_8(-1)\perp Q$, modulo sign, under the specified @{term:def:saturation/primitive} gluing. They are a proper subset of the $496$ value-one classes. Their geometric exclusion and the absence of further excluded divisors are proved by the ample-class reconstruction, not by identifying $121$ with a [complete]{.other-sense} discriminant level.
:::

::: {.theorem #thm:direct-period-meets-minus-four title="the direct period image meets a $(-4)$-Heegner divisor"}
Let $b_\star$ be the one-node member of @prop:one-node-family exhibited in @thm:chamber-clause-fails, whose branch curve is bitangent to the two ruling @{term:def:base-scheme/fibres} $\set{x=1}$ and $\set{x=-1}$.
Then $T_{\Co,b_\star}\intersect\Pic(\widehat X_{b_\star})$ contains a @{term:def:saturation/primitive} class of square $-4$, and the @{term:def:period-map/period} of $b_\star$ lies on the $(-4)$-Heegner divisor of $T_\Co$ that this class defines.
Together with @thm:direct-period-misses-root-walls this says that the excluded locus of the direct @{term:def:period-map/period-map} is a proper, nonempty subarrangement of the negative Heegner arrangement of $T_\Co$: it contains every $(-2)$-divisor and does not contain this $(-4)$-divisor.
:::

::: {.proof proves="thm:direct-period-meets-minus-four"}
The two [split]{.other-sense} @{term:def:base-scheme/fibres}.
At $b_\star$ the restrictions of the branch curve to the two ruling @{term:def:base-scheme/fibres} are
$$f_\star(1,y)=(y-3)^2(y-1)^2,\qquad f_\star(-1,y)=(y+1)^2(y+3)^2,$$
so each @{term:def:base-scheme/fibre} meets the branch curve in two points of multiplicity two and nowhere else away from the node's own @{term:def:base-scheme/fibre} $x=0$ (@thm:chamber-clause-fails, and its record `computations/reports/coble_a21_chamber_fails-run.txt`, which prints these two factorisations and $\gcd(q,q')=x^2-1$ for the $x$-discriminant).
Over such a @{term:def:injective-map/fibre} $F$ the covering surface is $z^2=\prod_i(y-a_i)^2$, which is the union of the two curves $z=\pm\prod_i(y-a_i)$: two smooth rational curves meeting in the two points $y=a_i$, so $\widehat\pi_b^{-1}(F)=D_+ + D_-$ with $D_+\cdot D_- = 2$.
Each component is rational, so $D_\pm^2 = 2p_a-2 = -2$ by the genus formula [@AN06, equation (10)].

The @{term:def:endomorphism-monoid/involution} exchanges the two @{term:def:base-scheme/fibres}.
$\widehat\iota_{\Co,b_\star}$ covers $\tau$ (@prop:tuple-of-the-construction), and $\tau$ carries $\set{x=c}$ to $\set{x=-c}$; the point $p=(0,0)$ lies on neither of the @{term:def:base-scheme/fibres} $c=\pm1$, so on them $\tau$ acts as on $Y$.
Hence $\widehat\iota_{\Co,b_\star}$ maps the two components over $x=1$ bijectively onto the two components over $x=-1$.
Write $D_{1,\pm}$ for the components over $x=1$ and put $D_{-1,\pm}\definedas\widehat\iota_{\Co,b_\star}(D_{1,\pm})$.

*The class.*
$v\definedas D_{1,+}-D_{-1,+}$ is nonzero, and
$$\widehat\iota_{\Co,b_\star}v=D_{-1,+}-D_{1,+}=-v,$$
so $v\in T_{\Co,b_\star}$, and it is the class of a difference of curves, so $v\in\Pic(\widehat X_{b_\star})$.
The two ruling @{term:def:base-scheme/fibres} are disjoint, so $D_{1,+}\cdot D_{-1,+}=0$, and with $D_{1,+}^2=D_{-1,+}^2=-2$ the class has
$$v^2=-2-2-2\cdot0=-4.$$
It is @{term:def:saturation/primitive}: $v=2w$ with $w\in T_{\Co,b_\star}$ would give $w^2=-1$, and $T_\Co$ is @{term:def:even-lattice/even} (@prop:coble-transcendental).
So the @{term:def:period-map/period} of $b_\star$ is @{term:def:orthogonal-complement/orthogonal} to a @{term:def:saturation/primitive} class of square $-4$ of $T_{\Co,b_\star}$, that is, it lies on the corresponding $(-4)$-Heegner divisor of $T_\Co$; that divisor is not one of the root divisors of @thm:direct-period-misses-root-walls, which are the divisors of classes of square $-2$.
:::

::: {.remark #rmk:what-this-fixes-in-the-complement-and-what-it-leaves title="The exact arrangement and the split-fibre member"}
The actual member $b_\star$ meets the square-$-4$ hyperplane just constructed and meets no root hyperplane. Theorem @thm:B24 determines the [complete]{.other-sense} excluded arrangement: the root hyperplanes and exactly the square-$-4$ hyperplanes with half-class in $\mathcal B$. Consequently the half-class of this @{term:def:saturation/primitive} square-$-4$ vector is outside $\mathcal B$; the integral class $[v]$ is zero but the relevant half-class $[v/2]$ is not. The [comparison]{.other-sense} of the auxiliary one-node functor with the intrinsic surface and contracted-pair functors is @prob:cover-singular-equivalence.
:::

::: {.lemma #lem:known-part-of-the-picard-lattice-at-the-test-member title="A sublattice of $\Pic(\widehat X_{b_\star})$"}

At the member $b_\star$ of @thm:direct-period-meets-minus-four, let $D_{1,\pm}$ be the two components of the ruling @{term:def:base-scheme/fibre} over $x=1$, $D_{-1,\pm}\definedas\widehat\iota_{\Co,b_\star}D_{1,\pm}$ those over $x=-1$, $f\definedas\widehat\pi^*h_1$ the @{term:def:base-scheme/fibre} class, and $v\definedas D_{1,+}-D_{-1,+}$. Then

1. $D_{1,+}+D_{1,-} = D_{-1,+}+D_{-1,-} = f$, $D_{\pm1,\pm}^2=-2$, and $s_0\definedas D_{1,+}+D_{-1,+}\in S_{\Co,b}$;
2. $v\in T_\Co$ has $v^2=-4$, is @{term:def:saturation/primitive}, and has @{term:def:lattice-divisibility/divisibility} $2$ in $T_\Co$;
3. the @{term:def:lattice/lattice} $M\definedas S_{\Co,b}+\ZZ D_{1,+}$ spanned by $S_{\Co,b}$ and the four components is the index-two @{term:def:overlattice} of $S_{\Co,b}\perp\langle v\rangle$ glued by $D_{1,+}=\tfrac12(s_0+v)$, of @{term:def:rank-of-free-module/rank} $12$, @{term:def:signature} $(1,11)$ and $\abs{\det M}=2^{11}$;
4. $M\subseteq\Pic(\widehat X_{b_\star})$ and $T_{\Co,b_\star}\subseteq v^{\perp T_\Co}$, a @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $10$, @{term:def:signature} $(2,8)$ and $\abs{\det}=2^{11}$; so $\rho(\widehat X_{b_\star})\ge12$.

The difference $C_+-C_-$ of the two components over one @{term:def:base-scheme/fibre} is not in $T_\Co$: it is $2D_{1,+}-f$, and its @{term:def:codomain-of-a-map/image} $2D_{-1,+}-f$ is a different class.
:::

::: {.proof proves="lem:known-part-of-the-picard-lattice-at-the-test-member"}

(1) @thm:direct-period-meets-minus-four and its proof give the components, their squares and $D_{1,+}\cdot D_{1,-}=2$. $\widehat\iota_{\Co,b_\star}$ covers $\tau$, which @{term:def:group-orbit/preserves} the ruling $h_1$, so $f$ is invariant; $s_0$ is invariant because $\widehat\iota_{\Co,b_\star}$ is an @{term:def:endomorphism-monoid/involution} exchanging $D_{1,+}$ and $D_{-1,+}$, and $S_{\Co,b}$ is the @{term:def:invariant_coinvariant_lattices/invariant-lattice}.

(2) $v$ is anti-invariant, so $v\in T_\Co$; $v^2=-4$ and primitivity are @thm:direct-period-meets-minus-four. $T_\Co = B(2)$ with $B$ unimodular (@prop:tco-as-twist), so $v\cdot T_\Co = 2(v'\cdot B)$ for $v=v'$ read in $B$, and $v'$ is @{term:def:saturation/primitive} in $B$, so $v'\cdot B=\ZZ$ and the @{term:def:lattice-divisibility/divisibility} is $2$.

(3) $D_{1,-}=f-D_{1,+}$ and $D_{-1,\pm}$ lie in $S_{\Co,b}+\ZZ D_{1,+}$, and $2D_{1,+}=s_0+v$. $D_{1,+}\notin S_{\Co,b}\perp\langle v\rangle$, since $v\cdot D_{1,+} = -2$ and $\tfrac{v\cdot D_{1,+}}{v^2}=\tfrac12$. So the @{term:def:index} is $2$ and $\abs{\det M}=2^{11}\cdot4/4=2^{11}$, with $\abs{\det S_{\Co,b}}=2^{11}$ (@prop:coble-invariant-lattice).

(4) The components are curves, so $M\subseteq\Pic$; the @{term:not:k3-automorphism-data/transcendental-lattice} is @{term:def:orthogonal-complement/orthogonal} to $v$ and lies in $T_\Co$. $\abs{\det v^{\perp T_\Co}} = \abs{\det T_\Co}\cdot\abs{v^2}/\divisibility(v)^2 = 2^{11}\cdot4/4$.
:::

## Arithmetic groups and universal monodromy {#sec-four-groups}

Fix an embedded root $\alpha\in T_{\mathrm{En}}$ and put $T_{\Co}=\alpha^\perp$.

::: {.definition #def:unpolarized-centralizer-image title="The image of the unpolarized centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co}^{\mathrm{dir}}$"}
Dropping the degree-$4$ @{term:def:numerical-polarization/polarization} and the del Pezzo @{term:def:endomorphism-monoid/involution} from the [labeled]{.other-sense} datum gives the @{term:def:codomain-of-a-map/image} @{term:def:unpolarized-centralizer-image} defined by

$$
\Gamma_{\Co}^{\mathrm{dir}}
 :=\im\qty{
 Z_{O(L_{K3})}(I_{\Co})_{\alpha,\mcc}
 \too O(T_{\Co})
 }\cap O^+(T_{\Co}).
$$

The chamber in this displayed @{term:def:group/group} belongs to a specified marked member. The universal @{term:def:group/group} $\Gamma_\Co$ is the monodromy of the anti-invariant integral VHS on the universal K3 family over the cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)); it equals $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. That theorem realizes the full ambient restriction @{term:def:codomain-of-a-map/image} by @{term:def:path-connectedness/paths} of marked families.

The labelled plane-presentation @{term:def:group/group} $\Gamma_\Co(B)$ is defined in @def:coble-family-unpolarized(3) and lies in $\widetilde\Orth^+(T_\Co)$; its specified integral lift has the central-sign question @qst:gamma-co-sign-is-realised. The integral anti-invariant VHS does not descend to the surface stack (@prop:coble-cover-vhs-rigidification).
:::

::: {.definition #def:heegner-stabilizer-image title="The image of the Heegner stabilizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{Hdg}}$"}

The @{term:def:group-orbit/stabilizer} of the root line induces the @{term:def:group/group} @{term:def:heegner-stabilizer-image} on the perpendicular @{term:def:lattice/lattice}.
$$
\Gamma_{\Co,2}^{\mathrm{Hdg}}
 :=\im\qty{
   \Stab_{\Gamma_{\mathrm{En},2}}(\bZ\alpha)
   \too O(T_{\Co})
  }\cap O^+(T_{\Co}).
$$
:::

This @{term:def:codomain-of-a-map/image} is the natural @{term:def:group/group} of a fixed normalized Heegner component once the Enriques construction has been fixed.

::: {.definition #def:labeled-centralizer-image title="The image of the labeled centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{dir}}$"}

The @{term:def:group/group} @{term:def:labeled-centralizer-image} is the restriction @{term:def:codomain-of-a-map/image} preserving the labels and the chosen @{term:def:hsd-period-domain/period} component.
$$
\Gamma_{\Co,2}^{\mathrm{dir}}
 :=\im\qty{
 Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha,\mcc}
 \too O(T_{\Co})
 }\cap O^+(T_{\Co}).
$$
:::

::: {.remark #rmk:labeled-centralizer-chamber title="The chamber in the datum of the labeled centralizer"}

The chamber $\mcc$ is part of the datum of @def:labeled-centralizer-image. It is not an extra label at a member whose Picard @{term:def:lattice/lattice} is the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_{\Co,b}$: there the chamber is a function of $H$ and $\alpha$, so every element of the centralizer $Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha}$ @{term:def:group-orbit/preserves} it and the @{term:def:group/group} above is the one @prop:direct-eq-heegner computes, $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$. At a member whose Picard @{term:def:lattice/lattice} is larger the chamber is cut finer and the subscript is a genuine condition on the centralizer (@rmk:chamber-pinned-scope, and @thm:chamber-subscript-is-a-condition for the element that witnesses it); it is not one on the elements that preserve the member's @{term:def:period-map/period}, which preserve its chamber at every member (@lem:chamber-preserved-on-period). Thus this @{term:def:group/group} depends on the member, and @thm:chamber-subscript-image proves that it changes the full @{term:def:codomain-of-a-map/image} at $b_\star$: the restriction @{term:def:codomain-of-a-map/image} is the Heegner @{term:def:group/group} intersected with the @{term:def:group-orbit/stabilizer} of $\Pic(\widehat X_b)\cap T_\Co$.
:::

::: {.definition #def:geometric-monodromy title="geometric monodromy group" defines="geometric monodromy group; gamma-co-2-geom|$\Gamma_{\Co,2}^{\mathrm{geom}}$; geometric monodromy groups"}
Let $\mathfrak R_2^{\mathrm{node}}$ be the full analytic substack of $\mathfrak R_2$ whose geometric objects are the one-node Horikawa cover tuples of @prop:one-node-family and @prop:tuple-of-the-construction, with the labelled conjugacy type of @thm:reflected-pair-integral-gluing and a chosen @{term:def:hsd-period-domain/period} component. Its arrows are all @{term:def:isomorphism-of-objects/isomorphisms} of those tuples, not only changes of plane coordinates. It retains the actual cover, both @{term:def:endomorphism-monoid/involutions}, the relative Picard class and the contraction.

Define @{term:def:geometric-monodromy/gamma-co-2-geom} to be the @{term:def:codomain-of-a-map/image} of the fundamental @{term:def:group/group} of this analytic stack on the universal anti-invariant integral local system $\mathbf T$. A [base]{.other-sense} object and marking identify the @{term:def:codomain-of-a-map/image} with a subgroup of $\Orth(T_\Co)$, determined up to conjugacy. This is universal monodromy for this specified auxiliary cover-tuple problem. It is distinct by definition from the @{term:def:codomain-of-a-map/image} of a particular parameter family, from a member's chamber @{term:def:group-orbit/stabilizer}, and from the universal @{term:def:codomain-of-a-map/image} on the intrinsic $\mathcal K_2$ before their [comparisons]{.other-sense} are proved.
:::

::: {.theorem #thm:B24 title="B2.4. The exact period image of the one-node cover tuples"}
Fix the actual chamber-free one-node labels $(I_\Co,I_{\mathrm{dP}},H,\alpha)$ in $L=\lkt$ and a connected component $D\subset\bD(T_\Co)$. Write $S=S_\Co$, $T=S^\perp$ and $A=2H-\alpha$. In the marking of @prop:coble-cover-marking,
$$
S=I_{1,10}(2),\quad
H=6e_0-2\sum_{i=1}^8e_i-e_9-e_{10},\quad
\alpha=3e_0-\sum_{i=1}^{10}e_i,\quad
A=9e_0-3\sum_{i=1}^8e_i-e_9-e_{10},\quad A^2=14.
$$
Let $L_0=I_{1,10}$ denote the same underlying @{term:def:group/group} with half the pairing, and put $K=A^{\perp L_0}$. Let $\gamma:A_S\to A_T$ be the anti-isometry defining the @{term:def:saturation/primitive} unimodular gluing in $L$, and set
$$
\mathcal B=\{\gamma([a/2]):a\in K,\ a^2_{L_0}=-2\}\subset A_T.
$$
The two unions below describe the excluded hyperplanes.

1. No marked one-node @{term:def:period-map/period} lies on $t^\perp$ for $t\in T$ with $t^2=-2$.
2. The additional excluded hyperplanes are exactly $v^\perp$ for $v\in T$ with $v^2=-4$ and $[v/2]\in\mathcal B$. The set $\mathcal B$ consists of exactly $121$ distinct classes of value $q_T=1$, among the $496$ classes at that value.

The fine analytic space of fully marked one-node cover tuples is exactly
$$
O=D\setminus\qty{
\bigcup_{\substack{t\in T\\t^2=-2}}t^\perp
\ \cup\!
\bigcup_{\substack{v\in T\\v^2=-4\\[v/2]\in\mathcal B}}v^\perp
}.
$$
Every class in $\mathcal B$ has a vector $v$ occurring in the second union. This arrangement is nonempty and locally finite, and $O$ is connected and dense. The unmarked @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} is $O/\Gamma_{\mathrm{lab}}$, where $\Gamma_{\mathrm{lab}}$ is the restriction to $T$ of the isometries of $L$ preserving the four labels and $D$. A quotient presentation of the unmarked stack must retain the @{term:def:kernel-cokernel} of the ambient label action, rather than replacing that ambient @{term:def:group/group} by its @{term:def:codomain-of-a-map/image} on $T$ without checking inertia.
:::

::: {.proof proves="thm:B24"}
The @{term:def:ample-line-bundle/ample-class} and its [exact]{.other-sense} root obstruction. On an actual one-node member, the quotient by $I_{\mathrm{dP}}$ is $Y=\operatorname{Bl}_p(\PP^1\times\PP^1)$ and $A=\pi^*(-K_Y)$, hence $A$ is @{term:def:ample-line-bundle} (@prop:one-node-period-image). In particular no root of $L$ perpendicular to $A$ is algebraic on such a member. Conversely the @{term:def:period-map/period} theorem for a primitively polarized @{term:def:k3-surface/k3-surface} identifies the marked $A$-ample locus with the complement of the hyperplanes of all $d\in L$ satisfying $d^2=-2$ and $(d,A)=0$. See [@Huy16, Chapter 6, Theorem 3.4 and Remark 3.7]. The argument is surjectivity of the K3 @{term:def:period-map/period-map}, followed by root @{term:def:reflection-in-a-vector/reflections} to place $A$ in the @{term:def:ample-line-bundle} chamber; a perpendicular root is precisely the obstruction. Restrict this locus to $D$, where every vector of $S$ is of type $(1,1)$.

The @{term:def:lattice/lattice} calculation. In $L_0$ put $k=3e_0-\sum_{i=1}^8e_i$, so $k^2=1$. The rank-nine summand spanned by $e_0,\ldots,e_8$ @{term:def:lattice-split/splits} integrally as $\ZZ k\perp E_8$: $k$ is @{term:def:characteristic-vector/characteristic} of @{term:not:lattice-basic-invariants} one, so its perpendicular is @{term:def:even-lattice/even} @{term:def:definiteness/negative-definite} unimodular of @{term:def:rank-of-free-module/rank} eight. Equivalently, its standard roots $e_i-e_{i+1}$ and $e_0-e_1-e_2-e_3$ give the $E_8$ Gram matrix of determinant one. Thus
$$
L_0=E_8\perp\langle k,e_9,e_{10}\rangle,
\qquad A=3k-e_9-e_{10}.
$$
The perpendicular of $A$ in the last summand has @{term:def:based-module}
$$
u=e_9-e_{10},\qquad w=k-2e_9-e_{10},
$$
with Gram matrix $\qty{\begin{smallmatrix}-2&1\\1&-4\end{smallmatrix}}$. These generate the full perpendicular: its integral coordinates satisfy $3x+y+z=0$, and every solution is $xw+(y+2x)u$. Consequently
$$
K=E_8\perp Q,
\qquad Q=\qty{\begin{smallmatrix}-2&1\\1&-4\end{smallmatrix}}.
$$
The only roots of $Q$ are $\pm u$, because a vector $mu+nw$ has square $-2(m^2-mn+2n^2)$ and $m^2-mn+2n^2=1$ forces $n=0$, $m=\pm1$. The $E_8$ factor has $240$ roots: in its @{term:def:euclidean-structure/euclidean} model they are the $112$ vectors with two entries $\pm1$ and the $128$ vectors with all entries $\pm\frac12$ and [even]{.other-sense} sign parity. Since both factors are @{term:def:definiteness/negative-definite}, $K$ has $242$ roots in total.

Now decompose an obstructing K3 root $d=s+t$ in $S^\vee\oplus T^\vee$. Since $S=L_0(2)$, write $s=a/2$ with $a\in L_0$. Orthogonality to $A$ gives $a\in K$. The case $t=0$ cannot occur: then $d\in S\cap A^\perp=K(2)$, whose @{term:not:lattice-basic-invariants/norms} are divisible by four. For nonzero $t$, its hyperplane meets $D$ only if $t^2<0$, since a positive two-plane has @{term:def:definiteness/negative-definite} perpendicular in $T_\RR$; in particular a nonzero @{term:def:isotropic-subspace/isotropic} $t$ contributes no such hyperplane. As $d^2=-2$, this gives $s^2>-2$. The @{term:def:even-lattice/even} @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice} $K$ therefore allows exactly two cases:

- $a=0$, so $s=0$ and $t\in T$ with $t^2=-2$;
- $a^2_{L_0}=-2$, so $s^2=-1$, $t^2=-1$ and $[t]=\gamma([a/2])$.

In the second case $v=2t\in T$ has square $-4$; it is @{term:def:saturation/primitive} because a nontrivial multiple would contradict the evenness of $T$. Conversely, each displayed $t$ or $v/2$ together with its indicated $s$ belongs to $L$ by the gluing condition, and is a root perpendicular to $A$. Thus these are exactly the restrictions of the polarized K3 root obstruction.

Opposite roots of $K$ give the same class $[a/2]\in A_S$, and no others do. Indeed if $a-b=2x\in2L_0$ for roots $a,b\in K$, then $x\in K$. The @{term:def:lattice/lattice} $K$ is @{term:def:even-lattice/even}, so $(a-b)^2=4x^2$ is divisible by eight. For two roots in a @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice} it lies between $-8$ and $0$, with endpoints exactly $b=-a$ and $b=a$. This proves $|\mathcal B|=242/2=121$; anti-isometry gives $q_T=1$ on these classes.

For [comparison]{.other-sense}, write $T=I_{2,9}(2)$. A @{term:def:lattice-discriminant-class/discriminant-class} is a parity vector with $p$ positive and $q$ negative [odd]{.other-sense} coordinates, and its quadratic value is $(p-q)/2\bmod2$. There are
$$
\binom92+\binom96
+2\qty{\binom93+\binom97}
+\binom90+\binom94+\binom98
=120+240+136=496
$$
classes of value one. Each has a representative $v\in I_{2,9}$ of @{term:not:lattice-basic-invariants} $-2$, hence of @{term:not:lattice-basic-invariants} $-4$ in $T$. Start with its zero-one parity representative, whose @{term:not:lattice-basic-invariants} is $2,-2$ or $-6$. @{term:not:lattice-basic-invariants/initial-norm} $-2$ already works. At @{term:not:lattice-basic-invariants} $2$ add $2$ in an [even]{.other-sense} negative coordinate. At @{term:not:lattice-basic-invariants} $-6$ add $2$ in an [even]{.other-sense} positive coordinate if one exists. Otherwise both positive coordinates are [odd]{.other-sense} and eight negative coordinates are [odd]{.other-sense}; changing one positive entry from $1$ to $3$ and the remaining [even]{.other-sense} negative entry from $0$ to $2$ changes the @{term:not:lattice-basic-invariants} by $8-4=4$. These operations preserve the class and give @{term:not:lattice-basic-invariants} $-2$. This proves the asserted existence for all $121$ chosen classes.

The finite set of $s$ above bounds $t^2$ to $-1$ or $-2$. The corresponding hyperplanes are locally finite: at a @{term:def:period-map/period} in a compact subset, an @{term:def:orthogonal-complement/orthogonal} vector of either fixed negative @{term:not:lattice-basic-invariants} lies in a uniformly bounded subset for any auxiliary @{term:def:euclidean-structure/euclidean} [norm]{.other-sense}, and $T^\vee$ is discrete. The complement of a locally finite union of complex hypersurfaces in the connected complex manifold $D$ is connected and dense; a @{term:def:path-connectedness} can be perturbed locally to avoid real-codimension-two hypersurfaces. Thus $O$ is connected.

**Geometric reconstruction on the whole complement.** On each marked $A$-ample @{term:def:k3-surface/k3-surface} over $O$, both fixed integral @{term:def:endomorphism-monoid/involutions} are Hodge isometries preserving $A$. Strong Torelli realizes them by unique automorphisms. They commute because their cohomological actions commute and the action of K3 automorphisms on $H^2$ is @{term:def:permutation-representation/faithful}. They act in the fine local families by the finite-group marked-moduli theorem [@AEH24, Theorem 5.5(1)].

The fixed loci of each @{term:def:endomorphism-monoid/involution} in these smooth local families are smooth and proper over the @{term:def:base-scheme/base}: in @{term:def:characteristic-of-field/characteristic} zero a finite-order action is locally linearizable, and the fixed tangent space is the invariant direct summand. Hence their curve classes are locally constant in the full marking. The fixed-locus formula @prop:nikulin-fixed-locus says that $I_\Co$ has one rational fixed curve and $I_{\mathrm{dP}}$ has one genus-eight fixed curve. Since $O$ is connected and contains an actual one-node member, their classes everywhere are respectively $\alpha$ and $A$, as on that member.

The quotient $\pi:X\to Y=X/I_{\mathrm{dP}}$ is smooth: near its fixed curve the local action is $(z_1,z_2)\mapsto(-z_1,z_2)$ and elsewhere it is @{term:def:free-module/free}. The double-cover @{term:def:canonical-bundle/canonical} formula gives $\pi^*(-K_Y)=A$, so $Y$ is a smooth @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} of @{term:def:degree-of-del-pezzo-surface/degree} $A^2/2=7$. Its classification is the blowup of the plane at two distinct points; see [@Dol12, §§8.1.3 and 8.4.1]. The rational fixed curve of $I_\Co$ is preserved by $I_{\mathrm{dP}}$, which acts on it nontrivially: otherwise it would be a component of the latter's @{term:def:irreducible-closed-subset/irreducible} genus-eight fixed curve. Its @{term:def:codomain-of-a-map/image} $e\subset Y$ is a smooth rational curve with $\pi^*e=\alpha$, hence $e^2=-1$.

Moreover $\pi^*\Pic(Y)=S_{\mathrm{dP}}$. Both have @{term:def:rank-of-free-module/rank} three and determinant eight: $\Pic(Y)$ is unimodular and the @{term:def:pullback-of-divisor/pullback} doubles its pairing, while $S_{\mathrm{dP}}=U(2)\perp\ZZ\alpha$ is the actual @{term:def:invariant_coinvariant_lattices/invariant-lattice} of the labels. Equality follows by the @{term:def:index} formula. Therefore $e^\perp\subset\Pic(Y)$ is $U$, and contracting $e$ gives the degree-eight @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} with @{term:def:even-lattice/even} Picard @{term:def:lattice/lattice}, namely $Q=\PP^1\times\PP^1$, rather than the odd-lattice Hirzebruch surface $\mathbb F_1$.

The branch curve on $Y$ is smooth. It meets $e$ in two distinct transverse points: the @{term:def:endomorphism-monoid/involution} on the rational curve of class $\alpha$ has exactly two fixed points, with tangent eigenvalue $-1$, whereas the fixed genus-eight curve has tangent eigenvalue $+1$. Thus these curves intersect transversely upstairs, and the induced degree-two branch divisor on $e$ is reduced. Blowing down $e$ consequently gives a $(4,4)$ curve on $Q$ with exactly one @{term:def:nodal-curve} and no other singularity.

Finally $I_\Co$ induces an @{term:def:endomorphism-monoid/involution} $\tau$ of $Q$ with no fixed curve. Before contraction its only fixed curve on $Y$ is $e$: a fixed curve lifts either to a fixed curve of $I_\Co$ or to one of the product $I_\Co I_{\mathrm{dP}}$, and the latter is a nonidentity symplectic @{term:def:endomorphism-monoid/involution} and has no fixed curve. Indeed along such a curve its tangent eigenvalue is one, preservation of the holomorphic two-form forces the other eigenvalue to be one, and finite-order linearization would make it the identity. An @{term:def:endomorphism-monoid/involution} of $\PP^1\times\PP^1$ with no fixed curve @{term:def:group-orbit/preserves} the two rulings and acts nontrivially on both; an @{term:def:endomorphism-monoid/involution} exchanging the rulings has a graph as fixed curve. Thus $\tau$ is conjugate to $(x,y)\mapsto(-x,-y)$. Its node is a fixed corner. The other corners are off the branch curve, since any branch point there would lift to an additional fixed point of $I_\Co$, outside its sole fixed curve. This reconstructs exactly an actual one-node member, with the prescribed two @{term:def:endomorphism-monoid/involutions}, root and @{term:def:numerical-polarization/polarization}.

Every @{term:def:period-map/period} of $O$ is therefore realized, and every member has $A$ @{term:def:ample-line-bundle} and hence belongs to $O$. Marked Torelli makes the reconstruction unique as a fully marked tuple, and the local @{term:def:hsd-period-domain/period} charts identify the fine marked space with $O$. Forgetting markings gives the asserted @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} and retains, on the stack, the actual label-action inertia.
:::

The marked-family argument for monodromy is given in @thm:B25. The [comparison]{.other-sense} with the intrinsic degree-two Coble functor identifies its @{term:def:codomain-of-a-map/image} on complex geometric points (@thm:direct-projective-essential-image) and recovers the one-node auxiliary data and automorphisms (@prop:second-involution-fibre). The family [comparison]{.other-sense} is @thm:unmarked-essential-image-and-two-fibres under its marking-cover hypotheses. The contracted-pair and broader ADE [comparisons]{.other-sense} are @prob:cover-singular-equivalence and @prob:B21.

::: {.lemma #lem:chamber-from-marked-period title="The chamber is a function of the marked period"}

In the situation of @prop:one-node-family, let $(X_b,\psi_b)$ and $(X_{b'},\psi_{b'})$ be marked tuples of the construction whose @{term:def:period-map/periods} agree as points of $\bD(T_\Co)$ after transport by the markings. Then the two marked tuples are isomorphic, and their chambers — the @{term:def:nef-cone/nef-cones} of the two surfaces, transported by the markings — coincide.
:::

::: {.proof proves="lem:chamber-from-marked-period"}

The transition isometry $g = \psi_{b'}^{-1}\psi_b\colon H^2(X_b,\ZZ)\iso H^2(X_{b'},\ZZ)$ is a @{term:not:k3-automorphism-data/hodge-isometry}, the @{term:def:period-map/periods} agreeing. The class $A = 2H-\alpha\in\lkt$ is @{term:def:ample-line-bundle} on every member of the construction: $H$ is @{term:def:nef-cone/nef} and big and $\alpha$ is effective by @prop:tuple-of-the-construction, part 3, and in the model $2H_b-\alpha_b = \widehat\pi_b^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ @{term:def:ample-line-bundle} and $\widehat\pi_b$ finite, as in the proof of @prop:one-node-period-image. So $g$ carries the @{term:def:ample-line-bundle/ample-class} $\psi_b^{-1}A$ to the @{term:def:ample-line-bundle/ample-class} $\psi_{b'}^{-1}A$, and the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] makes $g$ the @{term:def:pullback-of-divisor/pullback} of an @{term:def:isomorphism-of-objects/isomorphism} $\varphi\colon X_{b'}\to X_b$, that is $g = \varphi^*$. Hence $\psi_{b'}^{-1}\psi_b = \varphi^*$ and $\psi_{b'} = \psi_b(\varphi^*)^{-1}$, so the two marked tuples agree and their chambers correspond.

The chamber can differ at two @{term:def:period-map/periods} with the same labels, as in @thm:chamber-clause-fails.
:::

::: {.lemma #lem:chamber-preserved-on-period title="The chamber is preserved by the part of the centralizer that preserves the member's period"}

In the situation of @prop:one-node-family, let $b$ be a member, let $\psi\colon H^2(\widehat X_b,\ZZ)\iso\lkt$ be a marking, and let $g\in Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$ satisfy $g\psi(\omega_b)\in\CC\psi(\omega_b)$ for a holomorphic $2$-form $\omega_b$ on $\widehat X_b$.
Then $\psi^{-1}g\psi$ @{term:def:group-orbit/preserves} the chamber $\mathfrak c_b$ and the arrangement $\Delta_b$ of @def:coble-kahler-chamber.

Thus the period-preserving four-label centralizer equals its chamber-preserving subgroup at every member, including those with larger Picard @{term:def:lattice/lattice}.
:::

::: {.proof proves="lem:chamber-preserved-on-period"}

Put $\gamma\definedas\psi^{-1}g\psi$, an isometry of $H^2(\widehat X_b,\ZZ)$; the hypothesis says it carries $\omega_b$ to a multiple of itself, so it is a @{term:not:k3-automorphism-data/hodge-isometry}.
It fixes $H_b$ and $\alpha_b$ because $g$ fixes $H$ and $\alpha$, hence it fixes $A_b = 2H_b-\alpha_b$, and $A_b$ is @{term:def:ample-line-bundle} on every member of the construction (@lem:chamber-from-marked-period).
A @{term:not:k3-automorphism-data/hodge-isometry} carrying an @{term:def:ample-line-bundle/ample-class} to an @{term:def:ample-line-bundle/ample-class} is the @{term:def:pullback-square} of an automorphism: that is the form of the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] used in @lem:chamber-from-marked-period, applied here with the two @{term:def:ample-line-bundle/ample-classes} equal.
So $\gamma = \varphi^*$ for some $\varphi\in\Aut(\widehat X_b)$, and an automorphism @{term:def:group-orbit/preserves} the effective classes: $\gamma\Delta_b = \Delta_b$, and $\gamma$ permutes the @{term:not:coxeter-polytope-faces/walls} $\delta^\perp$, $\delta\in\Delta_b$, of $\mathfrak c_b$.
Since $\gamma A_b = A_b$ and $A_b$ is @{term:def:ample-line-bundle}, $\mathfrak c_b$ and $\gamma\mathfrak c_b$ are both components of $\mathcal C_b\setminus\bigcup_{\delta\in\Delta_b}\delta^\perp$ containing the @{term:def:ample-line-bundle/ample-class} $A_b$; components are disjoint, so they are equal.
:::

::: {.remark #rmk:root-arrangement-answered title="The root arrangement"}

Every $g\in Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$ @{term:def:group-orbit/preserves} the $(-2)$-root arrangement $\Delta_b$ of the tuple and its chamber, at a member whose Picard @{term:def:lattice/lattice} is the @{term:def:invariant_coinvariant_lattices/invariant-lattice}: there $\Delta_b$ is the set of classes of square $-2$ pairing positively with $H_b$, together with $\alpha_b$, and the chamber is the set of classes of $\mathcal C_b$ positive on all of $\Delta_b$, so both are functions of the two labels (@thm:chamber-pinned-by-labels).

For an algebraic class of square $-2$, exactly one sign is effective. Its positive pairing with $H_b$ determines that sign; the only @{term:def:effective-irreducible-root/effective-root} @{term:def:orthogonal-complement/orthogonal} to $H_b$ is $\alpha_b$ (@thm:chamber-pinned-by-labels). Elements acting trivially on $S_{\Co,b}$ fix its @{term:not:reflection-groups-sign-convention/positive-cone} pointwise.

When the Picard @{term:def:lattice/lattice} is larger, its additional algebraic roots can cut the chamber more finely. At the split-fibre member, @thm:chamber-subscript-is-a-condition exhibits a label-preserving isometry moving the chamber, and @thm:chamber-subscript-image computes the resulting proper restriction @{term:def:codomain-of-a-map/image}. The period-preserving subgroup still @{term:def:group-orbit/preserves} the chamber at every member (@lem:chamber-preserved-on-period).
:::

::: {.theorem #thm:divisibility-of-the-difference-class title="If the Picard rank is twelve, the known part is the whole Picard lattice"}

In the notation of @lem:known-part-of-the-picard-lattice-at-the-test-member, if $\rho(\widehat X_{b_\star})=12$ then $\Pic(\widehat X_{b_\star})=M$ and $T_{\Co,b_\star}=v^{\perp T_\Co}$.
:::

::: {.proof proves="thm:divisibility-of-the-difference-class"}
With $\rho=12$ both inclusions of @lem:known-part-of-the-picard-lattice-at-the-test-member, part 4, are of finite @{term:def:index}, say $j=[\Pic:M]$ and $k=[v^{\perp T_\Co}:T_{\Co,b_\star}]$. $\Pic$ and $T_{\Co,b_\star}$ are mutual @{term:def:orthogonal-complement/orthogonal-complements} in the unimodular $\lkt$, so $\abs{\det\Pic}=\abs{\det T_{\Co,b_\star}}$, that is $2^{11}/j^2 = 2^{11}k^2$, and $j=k=1$.
:::

::: {.remark #rmk:dichotomy-not-decided-by-the-root-exclusion title="The Picard rank of the split-fibre member"}

The @{term:def:endomorphism-monoid/involution} $\widehat\iota_{\Co,b_\star}$ carries the ruling @{term:def:base-scheme/fibre} over $x=1$ to that over $x=-1$, so $C_+-C_-$ is not the anti-invariant difference class. The known class is $v$ of @thm:direct-period-meets-minus-four, of @{term:def:lattice-divisibility/divisibility} determined in @thm:divisibility-of-the-difference-class. It gives $\rho\ge12$; the precise Picard number of this member remains to be determined. At a prime of good reduction, a Frobenius calculation with no eigenvalue $p\zeta$ on the ten-dimensional complement of the known algebraic anti-invariant class would give $\rho=12$.

Those counts were run at $p=11,13,17,19,23$, $n\le5$ (`computations/reports/coble_766_a20_picard_number.py`, with `coble_766_a20_counts.gp`; transcript `coble_766_a20_picard_number-run.txt`). They give $\rho\le13$, not $\rho=12$. These primes are of good reduction (the branch curve is smooth on $\PP^1\times\PP^1$ over $\overline{\FF}_p$ away from an @{term:def:nodal-curve} at $(0,0)$). The traces of $F^n$ and of $F^n\circ\widehat\iota_{\Co,b_\star}$ on $H^2$ come from the counts of the member and of its @{term:def:form-twist} by $\widehat\iota_{\Co,b_\star}$, the lift $z\mapsto-z$ over $\tau$ being the one whose invariant part has every trace in $p^n\ZZ$, as $S_{\Co,b}$ requires; on the anti-invariant $11$-dimensional part, $v$ is defined over $\QQ$ and contributes the eigenvalue $p$. On the complement $v^\perp$ the normalized [characteristic]{.other-sense} polynomial $Q$ of $F/p$ has @{term:def:degree-of-polynomial/degree} $10$ and satisfies $Q(t)=\pm t^{10}Q(1/t)$; Newton's identities [@vL07, Lemma 2.4, arXiv v2 p. 4] give its coefficients up to $t^5$.

- At $p=17$ and $p=23$ the coefficient of $t^5$ is nonzero, so the sign is $+1$, and $Q=(t-1)^2(t+1)^2Q_6$: the bound there is $16$.
- At $p=11,13,19$ the coefficient of $t^5$ is $0$. With the sign $+1$, $Q$ has no cyclotomic factor and $\rho\le12$ [@vL07, Prop. 2.2 and Cor. 2.3, arXiv v2 p. 3]. With the sign $-1$, $Q=(t-1)(t+1)Q_8$, the bound is $14$, and by the Artin--Tate formula over $\FF_{p^2}$ the class of $\disc\NS(\widehat X_{b_\star,\overline{\FF}_p})$ in $\QQ^*/\QQ^{*2}$ is that of $R(p)R(-p)$, $R(t)=p^8Q_8(t/p)$, the Brauer @{term:def:group/group} of an [elliptic]{.other-sense} surface having square order: $7$ at $p=11$, $6$ at $p=13$, $870$ at $p=19$.

So $\rho\le13$: if the sign is $+1$ at $11$ or at $19$, $\rho=12$; if it is $-1$ at both, the two bounds are $14$ and the discriminants differ by a non-square, so $\rho\le13$ [@vL07, Remark 2, arXiv v2 p. 6]. The argument uses Artin--Tate for [ordinary]{.other-sense} reductions in @{term:def:characteristic-of-field/characteristic} $p\ge5$, as cited there. At $11$ and $19$ the reductions are [ordinary]{.other-sense} because the traces $52$ and $110$ of $F$ on $H^2$ are respectively coprime to $11$ and $19$. What is open is $\rho=12$ against $\rho=13$. No tested prime gives the bound $12$, which is what an [odd]{.other-sense} geometric Picard number forces at every prime. The curves $x=A(y)/B(y)$, $\deg A,\deg B\le2$, whose preimage [splits]{.other-sense} (`computations/reports/coble_766_a20_curve_search.py`) exist over $\FF_{11}$ (one $\tau$-pair) and $\FF_{17}$ (two), and none over $\FF_{13}$; no curve $y=A(x)/B(x)$ of that @{term:def:degree-of-polynomial/degree} and no $(1,1)$-curve [splits]{.other-sense} over $\FF_{11}$. Of these, only one $\tau$-pair at $17$ lifts to $\ZZ_{17}$ (`coble_766_a20_curve_lift.py`), so it comes from a curve $C$ over $\overline\QQ$; its class $w=C_+-\widehat\iota_{\Co,b_\star}C_+$ has $w^2=-4$ and $w\cdot v=4$ (`coble_766_a20_curve_class.py`), so $w+v$ is anti-invariant, algebraic and of square $0$, hence $0$, the anti-invariant part of $\NS$ being @{term:def:definiteness/negative-definite}. So $w=-v$, and this curve adds no class.
:::

::: {.theorem #thm:chamber-subscript-image title="The full chamber-preserving image is strictly smaller at the split-fibre member"}

Use the actual chamber of @def:labeled-centralizer-image, in the real Picard space of the member. At the one-node member $b_\star$ of @thm:direct-period-meets-minus-four, the restriction @{term:def:codomain-of-a-map/image} of the chamber-preserving four-label centralizer in $\Orth^+(T_\Co)$ is a proper subgroup of the Heegner @{term:def:codomain-of-a-map/image}. More generally, after the labelled identification of @thm:reflected-pair-integral-gluing, its @{term:def:codomain-of-a-map/image} at a one-node member $b$ is
$$
\Gamma^{\mathrm{dir}}_{\Co,2}(b)=
\Gamma^{\mathrm{Hdg}}_{\Co,2}\intersect
\Stab_{\Orth^+(T_\Co)}(\Pic(\widehat X_b)\intersect T_\Co).
$$
In particular the full Heegner @{term:def:codomain-of-a-map/image} is larger than the chamber-preserving @{term:def:codomain-of-a-map/image} at $b_\star$.
:::

::: {.proof proves="thm:chamber-subscript-image"}

Write $N_b=\Pic(\widehat X_b)$ and $V_b=N_b\intersect T_\Co$. An isometry preserving the actual chamber @{term:def:group-orbit/preserves} $N_b\otimes\RR$, since the chamber is open and nonempty in this space. The Picard @{term:def:lattice/lattice} is @{term:def:saturation/primitive} in $\lkt$ by the integral $(1,1)$ criterion, so $N_b=(N_b\otimes\RR)\intersect\lkt$ and such an isometry @{term:def:group-orbit/preserves} $N_b$. Every four-label lift @{term:def:group-orbit/preserves} $S_\Co$ and $T_\Co$, and $N_b\otimes\QQ=S_\Co\otimes\QQ\perp V_b\otimes\QQ$ because $S_\Co\subset N_b$ and the @{term:def:endomorphism-monoid/involution} @{term:def:group-orbit/preserves} $N_b$. Consequently a four-label lift @{term:def:group-orbit/preserves} $N_b$ if and only if its restriction to $T_\Co$ @{term:def:group-orbit/preserves} $V_b$ (use primitivity of $N_b$ and of $V_b$ in $T_\Co$). Conversely, a four-label lift preserving $N_b$ @{term:def:group-orbit/preserves} the @{term:def:effective-irreducible-root/effective-roots}: for any root $\gamma$ with $H\cdot\gamma>0$, Riemann--Roch and nefness give effectivity; the only @{term:def:effective-irreducible-root/effective-root} @{term:def:orthogonal-complement/orthogonal} to $H$ is $\alpha$ by @lem:face-at-H, part 4 (@thm:effective-roots-are-the-h-positive-ones). The lift fixes $H$ and $\alpha$, and hence @{term:def:group-orbit/preserves} the positive chamber containing the @{term:def:ample-cone}. This proves the displayed subgroup formula, using the four-label @{term:def:codomain-of-a-map/image} in @thm:reflected-pair-integral-gluing.

For strictness take the actual integral algebraic class $v=D_{1,+}-\widehat\iota_{\Co,b_\star}D_{1,+}$, where the two curves are on the disjoint [split]{.other-sense} @{term:def:injective-map/fibres} over $1,-1$; it belongs to $V_{b_\star}$ and has square $-4$ (@thm:direct-period-meets-minus-four and @lem:known-part-of-the-picard-lattice-at-the-test-member). The roots of square $-2$ of $T_\Co$ span $T_\Co\otimes\QQ$: in $B=\latI_{2,9}$ they include the nine negative coordinate vectors $c_j$ and the two vectors $u_i+c_1+c_2$, where the $u_i$ are positive unit vectors. Thus some root $\delta\in T_\Co$ has $(v,\delta)\ne0$. No such root is algebraic on $\widehat X_{b_\star}$: otherwise one of $\pm\delta$ is effective by Riemann--Roch, and being perpendicular to $H$ must be $\alpha$, impossible since $\alpha\in S_\Co$. This uses the actual @{term:def:cells/morphism} defined by $H$, the resolution followed by the finite double cover of $Y$; it contracts only the exceptional curve.

The integral @{term:def:reflection-in-a-vector/reflection} $s_\delta(x)=x+(x,\delta)\delta$ fixes $S_\Co$ pointwise. Its restriction to $T_\Co$ acts trivially on $A_{T_\Co}$ since $T_\Co=B(2)$ and $s_\delta\equiv1\bmod 2T_\Co$ there. Hence the pair $(1,s_\delta|_{T_\Co})$ @{term:def:group-orbit/preserves} the actual graph of the gluing anti-isometry and extends to $\lkt$ (indeed the displayed integral @{term:def:reflection-in-a-vector/reflection} is that extension). It is in $\Orth^+(T_\Co)$ since it fixes a positive two-plane in $\delta^\perp$ pointwise. In the Enriques marking it fixes $S_\En$ and $\alpha$, @{term:def:commutative-diagram/commutes} with $I_\En$ and fixes $h$, so is in the @{term:def:codomain-of-a-map/image} of the Heegner @{term:def:group-orbit/stabilizer} in [@AEGS25, Def. 2.6, printed p. 587]. But $s_\delta v=v+(v,\delta)\delta$ is not algebraic: if it were, primitivity of the Picard @{term:def:lattice/lattice} would imply $\delta\in N_{b_\star}$. No lift whatsoever of this particular restriction can preserve the chamber, because every such lift acts on $v$ by this very formula. Thus the full restriction @{term:def:codomain-of-a-map/image} is proper [even]{.other-sense} if its finite discriminant @{term:def:codomain-of-a-map/image} is all of $P$.
:::

At the split-fibre member, the chamber-preserving @{term:def:codomain-of-a-map/image} is a proper subgroup (@thm:chamber-subscript-image). For the chamber @{term:def:group-orbit/stabilizer}, see @cor:chamber-preserved-by-picard-stabilizer.

::: {.proposition #prop:direct-eq-heegner title="The four-label group and the generic chamber-preserving group equal the Heegner group"}

Let $\Gamma_{\mathrm{lab}}$ be the restriction @{term:def:codomain-of-a-map/image} of the subgroup of $Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}$ preserving the chosen component $D^+_{T_\Co}$, and let $\Gamma^{\mathrm{Hdg}}_{\Co,2}$ be the @{term:def:group/group} of @def:heegner-stabilizer-image.
Then
$$
\Gamma_{\mathrm{lab}} = \Gamma^{\mathrm{Hdg}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co).
$$
The memberwise chamber-preserving @{term:def:group/group} of @def:labeled-centralizer-image satisfies
$$
\Gamma^{\mathrm{dir}}_{\Co,2}(b)\subseteq\Gamma_{\mathrm{lab}}.
$$
If $\Pic(\widehat X_b)=S_{\Co,b}$, then $\Gamma^{\mathrm{dir}}_{\Co,2}(b)=\Gamma_{\mathrm{lab}}$. At the split-fibre member of @thm:chamber-subscript-image the inclusion is [strict]{.other-sense}.
:::

::: {.proof proves="prop:direct-eq-heegner"}

*The $S$-side of the centralizer.*
The decomposition of @prop:coble-enriques-ambient-isometry gives:

1. $\alpha^{\perp}\cap S_\Co = S_\En$, since $S_\Co=S_\En\oplus\ZZ\alpha$;
2. $I_{\mathrm{dP}}$ acts on $S_\Co$ by $+1$ on the slot $\Delta(U_2,U_3)$, by $-1$ on $\Delta(E_{8,1},E_{8,2})$ and by $-1$ on $\ZZ\alpha$ for the unreflected operator (by $+1$ for the actual reflected operator), and by $-\id$ on $T_\Co$.

So an isometry of $\lkt$ commuting with $I_\Co$ and $I_{\mathrm{dP}}$ is a pair preserving $S_\Co$ and $T_\Co$ and, inside $S_\Co$, the three pieces; if it fixes $\alpha$ it @{term:def:group-orbit/preserves} $\alpha^{\perp}\cap S_\Co = S_\En$, and restriction to $S_\En$ is @{term:def:injective-map/injective} because an isometry acting trivially on $S_\En$ and on $\alpha$ is the identity.
Conversely every $\psi\in\Stab_{\Orth(S_\En)}(h)$ extends by $\id$ on $\ZZ\alpha$, fixes the three pieces, and hence @{term:def:commutative-diagram/commutes} with $I_{\mathrm{dP}}$ and fixes $H = h$ and $\alpha$.
Therefore
$$
\{\,\psi \mid (\psi,\varphi)\in Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}\,\} = \Stab_{\Orth(S_\En)}(h),
$$
whose discriminant @{term:def:codomain-of-a-map/image} is $P_{S_\En}$ of order $\abs{W(E_8)}$ (@prop:gamma-co-heegner-strict).

The @{term:def:codomain-of-a-map/image} in $\Orth(A_{T_\Co})$.
The glue condition is $\bar\varphi\gamma_\Co=\gamma_\Co\bar\psi$ (@thm:automorphism-lifting-criterion). A lift with negative component sign can be multiplied by $(\id_{S_\Co},s_\zeta)$, where $\zeta^2=2$ is the vector of @prop:gamma-co-reflective-set(2). This pair glues because $s_\zeta$ is discriminant-trivial, fixes $H,\alpha$, and @{term:def:commutative-diagram/commutes} with both @{term:def:endomorphism-monoid/involutions}, which act as $-\id$ on $T_\Co$. It reverses the @{term:def:hsd-period-domain/period} component without changing the discriminant action. Hence the component-preserving centralizer has the same discriminant @{term:def:codomain-of-a-map/image} as the unrestricted one, and
$$
\rho_{T_\Co}\qty{\Gamma_{\mathrm{lab}}}
= \gamma_\Co P_{S_\En}\gamma_\Co^{-1}
= \Stab_{\Orth(q_{T_\Co})}\qty{\gamma_\Co(A_{U(2)})}
= P,
$$
the second equality by @lem:coble-discriminant-blocks(4) and the third by @prop:coble-block-compatibility.

The @{term:def:kernel-cokernel} and the sign.
For $\varphi\in\widetilde\Orth^+(T_\Co)$ the pair $(\id_{S_\Co},\varphi)$ acts trivially on both discriminant forms, so it glues; it fixes $H$ and $\alpha$ and @{term:def:commutative-diagram/commutes} with both @{term:def:endomorphism-monoid/involutions}, since $I_{\mathrm{dP}}$ is $-\id$ on $T_\Co$ by fact 2.
Hence $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\mathrm{lab}}$, and the same inclusion holds for $\Gamma^{\mathrm{Hdg}}_{\Co,2}$ (@prop:gamma-co-in-heegner-group).
An element of $\Orth^+(T_\Co)$ whose discriminant action lies in $P$ therefore differs from one of $\Gamma_{\mathrm{lab}}$ by an element of $\widetilde\Orth^+(T_\Co)$, so
$$
\Gamma_{\mathrm{lab}} = \rho_{T_\Co}^{-1}(P)\intersect\Orth^+(T_\Co) = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co),
$$
and by @cor:gamma-hdg-is-congruence that is $\Gamma^{\mathrm{Hdg}}_{\Co,2}$.

*The chamber.*

At a one-node member with $\Pic(\widehat X_b)=S_{\Co,b}$, the chamber is determined by $H_b$ and $\alpha_b$ (@thm:chamber-pinned-by-labels). Thus
$$Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc} = Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha}.$$
The equality also holds after intersecting both centralizers with the chosen-component subgroup, giving $\Gamma^{\mathrm{dir}}_{\Co,2}(b)=\Gamma_{\mathrm{lab}}$. At any member the chamber @{term:def:group-orbit/stabilizer} is a subgroup of the four-label centralizer, which gives the asserted inclusion; its strictness at the split-fibre member is @thm:chamber-subscript-image. For a member with larger Picard @{term:def:lattice/lattice}, an element preserving its @{term:def:period-map/period} @{term:def:group-orbit/preserves} its chamber by @lem:chamber-preserved-on-period.
:::

::: {.lemma #lem:minus-id-in-labeled-centralizer title="Deck sign and the component-preserving labelled centralizer"}

Let $b$ be a one-node member with $\Pic(\widehat X_b)=S_{\Co,b}$, and put
$$
Z=Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc},
\qquad
Z^+=\{g\in Z:g|_{T_\Co}\in O^+(T_\Co)\}.
$$
Then $\id_{S_\Co}\oplus(-\id_{T_\Co})$ belongs to $Z^+$, and
$$
\operatorname{im}(Z^+\to O(T_\Co))
 =\Gamma^{\mathrm{dir}}_{\Co,2}
 =\rho_{T_\Co}^{-1}(P)\cap O^+(T_\Co).
$$
The unrestricted @{term:def:group/group} $Z$ also contains component-reversing elements.
:::

::: {.proof proves="lem:minus-id-in-labeled-centralizer"}
The @{term:def:metric-dual/discriminant-groups} of $S_\Co$ and $T_\Co$ are both $2$-torsion. Thus $\id_{S_\Co}\oplus(-\id_{T_\Co})$ acts trivially on their @{term:def:metric-dual/discriminant-groups} and @{term:def:group-orbit/preserves} the gluing subgroup defining $\lkt$ (@thm:nikulin-gluing). It @{term:def:commutative-diagram/commutes} with both labels, fixes $H,\alpha$, and fixes the chamber because $\Pic(\widehat X_b)=S_{\Co,b}$. On a positive two-plane, $-\id$ has determinant $1$ and @{term:def:group-orbit/preserves} @{term:def:orientation-classes/orientation}, so this element lies in $Z^+$. The @{term:def:codomain-of-a-map/image} equality is @prop:direct-eq-heegner.

For the last assertion, choose a vector $\zeta\in T_\Co$ of square $2$ as in @prop:kernel-exceeds-short-roots. Its @{term:def:reflection-in-a-vector/reflection}
$$
s_\zeta(x)=x-(x,\zeta)\zeta
$$
is integral and discriminant-trivial: for $x\in T_\Co^\vee$ the difference belongs to $T_\Co$. Hence $\id_{S_\Co}\oplus s_\zeta$ extends through the gluing. Both @{term:def:endomorphism-monoid/involutions} act as $-\id$ on $T_\Co$, so this extension @{term:def:commutative-diagram/commutes} with them; it fixes $H,\alpha$ and the generic Picard chamber pointwise. It therefore belongs to $Z$. On a positive two-plane containing $\zeta$, the @{term:def:reflection-in-a-vector/reflection} has determinant $-1$, so it reverses the @{term:def:hsd-period-domain/period} component.
:::

::: {.remark #rmk:labeled-centralizer-orth-plus title="The period-component condition"}

For @{term:def:signature} $(2,9)$, $O^+(T_\Co)$ @{term:def:group-orbit/preserves} a component of the space of oriented positive two-planes. The deck sign $-\id_T$ @{term:def:group-orbit/preserves} it, while $s_\zeta$ reverses it. Thus the positive @{term:def:codomain-of-a-map/image} in @def:labeled-centralizer-image requires the explicit component restriction; preservation of the labelled Picard chamber alone does not imply it.
:::

::: {.lemma #lem:b25-O-connected title="The actual marked one-node period image is connected"}
The [exact]{.other-sense} open set $O$ of @thm:B24 is connected, dense in the chosen component of $\bD(T_\Co)$, and $\Gamma_{\mathrm{lab}}$-invariant.
:::

::: {.proof proves="lem:b25-O-connected"}
Theorem @thm:B24 proves that the excluded hyperplanes are exactly the restrictions of K3 roots @{term:def:orthogonal-complement/orthogonal} to the invariant @{term:def:ample-line-bundle/ample-class} $A=2H-\alpha$, and proves their local finiteness and the connectedness of their complement. A component-preserving label isometry fixes $A$ and permutes those roots, so its restriction [preserves]{.other-sense} $O$.
:::

::: {.theorem #thm:sign-is-isotropy title="Deck inertia and the integral monodromy image"}

Every one-node cover tuple has the automorphisms
$$
\{\id,I_\Co,I_{\mathrm{dP}},I_\Co I_{\mathrm{dP}}\}\cong(\ZZ/2)^2.
$$
Its deck element $I_\Co$ acts by $-\id_T$ on the universal anti-invariant integral local system. The @{term:def:transport-and-monodromy/monodromy-representation} therefore contains that sign.
:::

::: {.proof proves="thm:sign-is-isotropy"}

The two @{term:def:endomorphism-monoid/involutions} are the commuting automorphisms of @prop:tuple-of-the-construction. They preserve the class, the exceptional curve, the prescribed contraction, and each other's labels. Their distinct cohomological actions make the four displayed automorphisms distinct. By the definition of the anti-invariant @{term:def:lattice/lattice}, $I_\Co$ restricts to $-\id_T$. A local system on the analytic stack assigns an automorphism of its @{term:def:base-scheme/fibre} to each isotropy arrow, so this action is in its fundamental-group monodromy.
:::

::: {.theorem #thm:B25 title="B2.5. Universal monodromy of the one-node cover-tuple stack"}

Let $\mathfrak R_2^{\mathrm{node}}$ be the analytic stack in @def:geometric-monodromy, and let $\Gamma_{\mathrm{lab}}\subset\Orth^+(T_\Co)$ be the restriction @{term:def:codomain-of-a-map/image} of the ambient isometries preserving $(I_\Co,I_{\mathrm{dP}},H,\alpha)$ and the chosen @{term:def:hsd-period-domain/period} component. Then its universal anti-invariant integral local system has monodromy
$$
\Gamma^{\mathrm{geom}}_{\Co,2}
=\Gamma_{\mathrm{lab}}
=\Gamma^{\mathrm{Hdg}}_{\Co,2}
=\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co).
$$
At a member with $\Pic=S_\Co$, this @{term:def:group/group} also equals $\Gamma^{\mathrm{dir}}_{\Co,2}$; the memberwise equality fails at the special member of @thm:chamber-subscript-image. The integral local system belongs to the cover-tuple stack. Projectivizing it gives the @{term:def:codomain-of-a-map/image} $P\Gamma_{\mathrm{lab}}=\Gamma_{\mathrm{lab}}/\{\pm\id_T\}$.
:::

::: {.proof proves="thm:B25"}

Let $N_{\mathrm{lab}}$ be the fine analytic space of the tuples in $\mathfrak R_2^{\mathrm{node}}$ with a full integral K3 marking carrying their labels to the fixed ones. Full markings remove automorphisms because the action of K3 automorphisms on $H^2$ is @{term:def:permutation-representation/faithful}. The required local families with both @{term:def:endomorphism-monoid/involutions} are supplied by the finite-group version of the marked moduli theorem [@AEH24, arXiv:2110.13834v2, Theorem 5.5(1), manuscript pp. 16--17], together with marked local Torelli [@AE25, Theorems 3.9 and 3.11]. Here the @{term:def:group/group} is $\langle I_\Co,I_{\mathrm{dP}}\rangle\cong(\ZZ/2)^2$, and its Hodge character sends each indicated generator to $-1$. The simultaneous eigenspace is $T_\Co\otimes\CC$, since $T_\Co\subset T_{\mathrm{dP}}$ in the labelled construction. The class $A=2H-\alpha$ is invariant under both @{term:def:endomorphism-monoid/involutions} and @{term:def:ample-line-bundle} on every one-node member, so the actual chamber meets the @{term:def:invariant_coinvariant_lattices/invariant-lattice}. Restrict the resulting fine local families to the open locus where $A$ remains @{term:def:ample-line-bundle} and the one-node Horikawa model is defined. The prescribed relative contraction and quotient there are those of @prop:tuple-of-the-construction; the labels and the action are retained in the family.

The @{term:def:period-map/period-map} from $N_{\mathrm{lab}}$ is @{term:def:injective-map/injective} by @lem:chamber-from-marked-period: $A$ is @{term:def:ample-line-bundle} on every member, so a period-preserving label isometry @{term:def:group-orbit/preserves} an @{term:def:ample-line-bundle/ample-class} and is induced by a unique @{term:def:isomorphism-of-objects/isomorphism} of tuples. Its @{term:def:codomain-of-a-map/image} is exactly the open set $O$ proved in @thm:B24 by the invariant ample-class @{term:def:period-map/period} theorem, the full $121$-class gluing calculation and geometric reconstruction of the one-node quotient. The local @{term:def:hsd-period-domain/period} charts therefore identify $N_{\mathrm{lab}}$ with $O$ as a fine marked analytic space. In particular genuine local families cover @{term:def:path-connectedness/paths} in $O$.

Every @{term:def:based-loop} in the cover-tuple stack @{term:def:group-orbit/preserves} the four labels and the @{term:def:hsd-period-domain/period} component, so its anti-invariant transport lies in $\Gamma_{\mathrm{lab}}$. Conversely choose $g\in\Gamma_{\mathrm{lab}}$ and an ambient label-preserving lift $\gamma$. Starting from a marked tuple with @{term:def:period-map/period} $x\in O$, re-marking by $\gamma$ gives another marked tuple with @{term:def:period-map/period} $gx\in O$. Since $O$ is connected and open in a complex manifold (@lem:b25-O-connected), choose a @{term:def:path-connectedness} from $x$ to $gx$. Lift it through the marked local families. Its endpoint is the re-marked starting tuple by the injectivity just proved. Forgetting the marking and using that endpoint identification closes the @{term:def:path-connectedness} in the actual stack. Its anti-invariant transport is $g$ or $g^{-1}$, according to the endpoint convention. This proves the reverse inclusion. In particular the argument also applies to an element acting trivially on [projective]{.other-sense} @{term:def:period-map/periods}: the endpoint @{term:def:isomorphism-of-objects/isomorphism}, not a nontrivial @{term:def:path-connectedness} in the @{term:def:hsd-period-domain/period-domain}, records its action on the integral @{term:def:base-scheme/fibre}.

The equality of $\Gamma_{\mathrm{lab}}$ with the Heegner @{term:def:group/group} is the four-label calculation @thm:reflected-pair-integral-gluing; its identification with the positive half of the @{term:def:congruence-group/congruence-group} is @cor:gamma-hdg-is-congruence. The [comparison]{.other-sense} with the generic and special chamber-preserving @{term:def:codomain-of-a-map/images} is @prop:direct-eq-heegner and @thm:chamber-subscript-image. Projectivization composes the integral @{term:def:permutation-representation/representation} with $\Orth(T)\to P\Orth(T)$. Its scalar @{term:def:kernel-cokernel} is $\{\pm\id_T\}$, and the deck @{term:def:endomorphism-monoid/involution} realizes $-\id_T$ (@thm:sign-is-isotropy), which gives the stated [projective]{.other-sense} @{term:def:codomain-of-a-map/image}.
:::

## Mirrors and monodromy

::: {.theorem #thm:chamber-subscript-is-a-condition title="A label-preserving isometry that moves the chamber"}

Let $b$ be the member of @thm:chamber-clause-fails, with the two $H_b$-degree-one components $C_+,C_-$ of its ruling @{term:def:base-scheme/fibre}, of square $-2$, of sum $C_++C_-\in S_{\Co,b}$, and let $v\definedas C_+-\widehat\iota_{\Co,b}C_+$ be the class of square $-4$ in $T_{\Co,b}\intersect\Pic(\widehat X_b)$ of @thm:direct-period-meets-minus-four (@rmk:chamber-pinned-scope). Then there is a class $\delta\in T_\Co$ of square $-2$ with $v\cdot\delta\neq0$, and for such a class
$$g\definedas s_\delta\;\in\;Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha},\qquad
g\;\notin\;Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc}.$$
The restriction $g|_{T_\Co}$ is the identity modulo $2T_\Co$, so it lies in $\ker\rho_{T_\Co}$.

:::

::: {.proof proves="thm:chamber-subscript-is-a-condition"}

*The class $\delta$ exists.* The classes of square $-2$ of $T_\Co$ span $T_\Co\tensor\QQ$, so a nonzero vector of $T_\Co$ pairs nontrivially with one of them, and $v^2 = -4$ makes $v$ nonzero. For the span: write $B\cong\latI_{2,9}$ with $T_\Co = B(2)$ and $B = \langle u_1,u_2\rangle\perp\langle c_1,\dots,c_9\rangle$ (@prop:tco-as-twist); the vectors $c_j$ and $u_i + c_1 + c_2$ have square $-1$ in $B$, hence $-2$ in $T_\Co$, and a vector @{term:def:orthogonal-complement/orthogonal} to all of them is @{term:def:orthogonal-complement/orthogonal} to the $c_j$, hence lies in $\langle u_1,u_2\rangle\otimes\QQ$, and @{term:def:orthogonal-complement/orthogonal} to $u_1+c_1+c_2$ and to $u_2+c_1+c_2$, hence @{term:def:orthogonal-complement/orthogonal} to $u_1$ and $u_2$, hence zero.

*$g$ fixes the labels.* The class $\delta$ lies in $T_\Co$, so $s_\delta$ is the identity on $S_\Co$ and, $H$ and $\alpha$ lying in $S_\Co$, fixes both; and $I_\Co$ and $I_{\mathrm{dP}}$ act on $T_\Co$ by $-\id$ (@prop:coble-transcendental, and the action of $I_{\mathrm{dP}}$ computed in @prop:direct-eq-heegner), so both commute with $s_\delta$ and both leave $S_\Co$ invariant, so $g$ @{term:def:commutative-diagram/commutes} with both.

*Discriminant action.* Every pairing in $T_\Co=B(2)$ is @{term:def:even-lattice/even}. Thus for $x\in T_\Co$, $s_\delta(x)-x=(x\cdot\delta)\delta\in2T_\Co$, so $s_\delta|_{T_\Co}\equiv\id\pmod{2T_\Co}$. Since $T_\Co^\vee=\tfrac12T_\Co$, its discriminant action is trivial.

*The class $v$.* $\widehat\iota_{\Co,b}$ covers $\tau$, which carries the ruling @{term:def:base-scheme/fibre} over $x=1$ to the one over $x=-1$ (@thm:direct-period-meets-minus-four, proof), so $C_+$ and $\widehat\iota_{\Co,b}C_+$ lie in disjoint @{term:def:base-scheme/fibres}; $v$ is anti-invariant, hence in $T_\Co$, and $C_++\widehat\iota_{\Co,b}C_+$ is invariant, hence in $S_{\Co,b}$. The class $C_+-C_-$ is not anti-invariant, since $\widehat\iota_{\Co,b}$ does not carry the @{term:def:base-scheme/fibre} over $x=1$ to itself, and it does not lie in $T_\Co$.

*$g$ moves the arrangement.* Write $m\definedas C_+\cdot\delta = \tfrac12 v\cdot\delta$, which is nonzero because $C_++\widehat\iota_{\Co,b}C_+$ lies in $S_{\Co,b}$ and $\delta\perp S_\Co$. Then
$$g(C_+) = C_+ + (C_+\cdot\delta)\,\delta = C_+ + m\delta,$$
again of square $-2$; and it is not a class of $\widehat X_b$: if $C_+ + m\delta$ were algebraic at the member, then $m\delta\in\Pic(\widehat X_b)$ with $m\neq0$, and $\Pic(\widehat X_b)$ being @{term:def:saturation/primitive} in $\lkt$ this would put $\delta$ in it, whereas no @{term:def:period-map/period} of the construction lies on a @{term:not:coxeter-polytope-faces} of a class of square $-2$ in $T_\Co$ (@thm:B24, part 1, @thm:direct-period-misses-root-walls). So $g(C_+)$ is not algebraic at $b$, hence not effective, and $g\Delta_b\neq\Delta_b$.

*$g$ moves the chamber.* Both $\mathfrak c_b$ and $g\mathfrak c_b$ contain $A_b$, since $A = 2H-\alpha$ lies in $S_\Co$, is fixed by $g$ and is @{term:def:ample-line-bundle}. If the two chambers were equal, $g$ would carry each @{term:def:facet-maximal-face/facet} of $\mathfrak c_b$ to a @{term:def:facet-maximal-face/facet}, and the @{term:def:facet-maximal-face/facets} lie in the @{term:not:coxeter-polytope-faces/walls} $\gamma^\perp$ for $\gamma\in\Delta_b$ with the sign fixed by $A$-positivity (@def:coble-kahler-chamber); so $g$ would permute the classes of $\Delta_b$, contradicting the previous paragraph. Hence $g\mathfrak c_b\neq\mathfrak c_b$, that is $g\notin Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc}$.
:::

The full chamber-preserving restriction @{term:def:codomain-of-a-map/image} is computed in @thm:chamber-subscript-image.

::: {.corollary #cor:d1-minus-two-half title="The excluded $(-2)$ mirrors"}

In the situation of @prop:one-node-family, every Heegner divisor $\delta^\perp$ with $\delta\in T_\Co$ of square $-2$ lies in the complement of the @{term:def:period-map/period} @{term:def:codomain-of-a-map/image}. Thus every such @{term:not:hyperbolic-polytope-setting/mirror}, and hence every $\Gamma^{\mathrm{dir}}_{\Co,2}$-orbit of these @{term:not:hyperbolic-polytope-setting/mirrors}, is excluded.
:::

::: {.proof proves="cor:d1-minus-two-half"}

That the @{term:def:codomain-of-a-map/image} meets no such @{term:not:coxeter-polytope-faces} is @thm:B24, part 1, whose statement is exactly that no @{term:def:period-map/period} of the construction lies on $\delta^\perp$ for $\delta$ of square $-2$.
A @{term:not:coxeter-polytope-faces} disjoint from the @{term:def:codomain-of-a-map/image} is a subset of the complement, which is the discriminant; and since this holds for every class of square $-2$, for every @{term:def:group-orbit/orbit} of @{term:not:coxeter-polytope-faces/walls} at least one member — in fact every member — lies in the discriminant.
:::

::: {.theorem #thm:d1-minus-four-half title="The $(-4)$ mirrors met by the period image"}

Let $L\definedas\set{c\in A_{T_\Co} : q_{T_\Co}(c) = 1}$, the level set of @rmk:coble-discriminant-levels, which has $496$ classes, and let $B\subseteq L$ be the $121$ classes that @thm:B24, part 2 carries there and whose @{term:not:coxeter-polytope-faces/walls} the @{term:def:codomain-of-a-map/image} misses.
Then $B\neq L$, and both $B$ and $L\setminus B$ are [stable]{.other-sense} under $\Gamma_{\mathrm{lab}}$ and every memberwise subgroup $\Gamma^{\mathrm{dir}}_{\Co,2}(b)$. They are unions of $P$-orbits (@def:group-orbit). For each class in $L\setminus B$, the @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} meets its @{term:not:coxeter-polytope-faces}. In particular, the excluded-wall classes do not meet every $P$-orbit in $L$.
:::

::: {.proof proves="thm:d1-minus-four-half"}

*The size.* $|L| = 496$ is the level count of @rmk:coble-discriminant-levels, reproduced from the Gram matrix of $T_\Co = \langle 2\rangle\perp U(2)\perp E_8(2)$ by the record `computations/reports/coble_663-d1-level-orbits.py` and its transcript.
$|B| = 121$ is @thm:B24, part 2.

*The stability.* Use $A=2H-\alpha$, $L_0=I_{1,10}$ and $K=A^{\perp L_0}$ from @thm:B24. The set is
$$
B=\{\gamma_\Co([a/2]):a\in K,\ a^2_{L_0}=-2\}.
$$
Every element of $\Gamma_{\mathrm{lab}}$ has an ambient lift preserving $S_\Co$ and fixing $H,\alpha$, hence fixing $A$. Its action on $S_\Co=L_0(2)$ @{term:def:group-orbit/preserves} $K$ and its roots. Compatibility with the gluing anti-isometry $\gamma_\Co$ therefore @{term:def:group-orbit/preserves} $B$. Since $\rho_{T_\Co}(\Gamma_{\mathrm{lab}})=P$ by @thm:B25, the set $B$ is $P$-stable. Every memberwise direct @{term:def:group/group} is a subgroup of $\Gamma_{\mathrm{lab}}$, so it @{term:def:group-orbit/preserves} $B$ as well.

*The consequence.* Since $121<496$, the $P$-stable complement $L\setminus B$ is nonempty. By @thm:B24, part 2, the missed @{term:not:coxeter-polytope-faces/walls} are exactly those with classes in $B$. Each $P$-orbit in the complement therefore consists of @{term:not:coxeter-polytope-faces} classes met by the @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} and contains no excluded-wall class.
:::

::: {.corollary #cor:d1-concrete-witness title="An exhibited class of the level set whose wall the image meets"}

Let $v$ be the class of @thm:direct-period-meets-minus-four — a @{term:def:saturation/primitive} class of square $-4$ in $T_{\Co,b_\star}\intersect\Pic(\widehat X_{b_\star})$, whose @{term:def:period-map/period} lies on $v^\perp$ — and let $L$ and $B$ be as in @thm:d1-minus-four-half. Then

1. the class $[v/2]$ lies in $L$;
2. $[v/2]\notin B$, and its @{term:def:group-orbit/orbit} under $P = \gamma_\Co P_{S_\En}\gamma_\Co^{-1}$ lies in $L\setminus B$;
3. every class of that @{term:def:group-orbit/orbit} has its @{term:not:coxeter-polytope-faces} met by the @{term:def:codomain-of-a-map/image}.

Thus $L\setminus B$ contains the whole $P$-orbit of $[v/2]$.
:::

::: {.proof proves="cor:d1-concrete-witness"}

(1) $v^2 = -4$ gives $q_{T_\Co}([v/2]) = v^2/4 = -1\equiv1\pmod 2$, so $[v/2]$ lies at the level $1$ (@prop:coble-transcendental for the normalization of $q$).

(2) The @{term:def:period-map/period} of $b_\star$ lies on $v^\perp$ (@thm:direct-period-meets-minus-four), so $v^\perp$ is met by the @{term:def:codomain-of-a-map/image}; but the @{term:not:coxeter-polytope-faces/walls} the @{term:def:codomain-of-a-map/image} misses are exactly the @{term:not:coxeter-polytope-faces/walls} of the classes of $B$ (@thm:B24, part 2, as @thm:d1-minus-four-half uses it). So $[v/2]\notin B$, and $B$ being [stable]{.other-sense} under $P$ (@thm:d1-minus-four-half), the @{term:def:group-orbit/orbit} of $[v/2]$ misses $B$ too.

(3) is the argument of @thm:d1-minus-four-half: a class of $L\setminus B$ has a @{term:not:coxeter-polytope-faces} the @{term:def:codomain-of-a-map/image} meets.
:::

The $P$-orbits on $L$ have sizes $240,135,120,1$ (`computations/reports/coble_663-d1-level-orbits.py`). Since $B$ is invariant and has cardinality $121$, it is the union of the two smallest @{term:def:group-orbit/orbits}: $121=120+1$ is the only subset sum of these four @{term:def:group-orbit/orbit} sizes with that value. The geometric witness in @cor:d1-concrete-witness is the class $[v/2]\in L\setminus B$ from @thm:direct-period-meets-minus-four.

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
