# Foldings of Dynkin diagrams {#sec-dynkin-foldings}

::: {#not:folding-sign-convention .notation title="Sign convention" defines="negative definite root lattice"}

We use the @{term:not:folding-sign-convention} convention (@def:definiteness), with roots of @{term:not:lattice-basic-invariants} $-2$ (@def:root-lattice).
:::

## Foldings of simply-laced diagrams

::: {.proposition #prop:classical-foldings title="Classical foldings of Dynkin diagrams"}

Let $(X_N, r)$ be one of $(D_{n+1}, 2)$, $(A_{2n-1}, 2)$, $(E_6, 2)$ or $(D_4, 3)$, and let $\mu$ be the diagram automorphism of order $r$ of the simple Lie algebra $\mathfrak{g}(X_N)$.
Then the fixed point subalgebra $\mathfrak{g}(X_N)^{\mu}$ is the simple Lie algebra of type $B_n$, $C_n$, $F_4$ or $G_2$, respectively.
The simple roots of $X_N$ fixed by $\mu$ are long simple roots of $\mathfrak{g}(X_N)^{\mu}$, and the sum of the simple roots in a $\mu$-orbit of size $r$ is $r$ times a short simple root.
So the @{term:def:group-orbit/orbit} sums of the simple roots of $X_N$ are the simple coroots $\Pi_\ell \cup r\Pi_s$ of $\mathfrak{g}(X_N)^{\mu}$ [@Kac90, Prop. 7.9(b), (e), (f)].
:::

::: {.proof proves="prop:classical-foldings"}

This is [@Kac90, Prop. 7.9(b), (e), (f)].
:::

## Orbit sums, root systems, and fixed-lattice reflections

::: {.definition #def:folded-root title="Orbit sums in the fixed lattice" defines="$[\alpha]$; orbit-sum vector; beta-alpha|$\beta_{[\alpha]}$; phi-sum-g|$\Phi_{\mathrm{sum}}^G$; folded-roots|folded roots; folded root; orbit-sum vectors"}

Let $L$ be a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice}, let $\Phi\subset L$ be a specified $G$-stable set of roots, and let $G\subset\Orth(L)$ be finite. Write @{term:def:folded-root} for the @{term:def:group-orbit/orbit} $O$ of $\alpha$ in $\Phi$. Summing over distinct elements, set
$$
\beta_O=\sum_{\alpha'\in O}\alpha'\in L^G,\qquad
\Phi_{\mathrm{sum}}^G=\{\beta_O:O\in\Phi/G\}.
$$
These are @{term:def:folded-root/orbit-sum-vectors}. For an @{term:def:endomorphism-monoid/involution} $I$, the sum is $\alpha$ when $I\alpha=\alpha$ and $\alpha+I\alpha$ otherwise.

For a nonzero @{term:def:group-orbit/orbit} sum with $\beta_O^2<0$, let $r_O$ be the @{term:def:saturation/primitive-vector} of $L^G$ on the ray $\mathbb R_{>0}\beta_O$. The @{term:def:reflection-in-a-vector/reflection} is
$$
s_{r_O}(x)=x-\frac{2(x,r_O)}{(r_O,r_O)}r_O
$$
and it @{term:def:group-orbit/preserves} $L^G$ if and only if
$$
2(r_O,L^G)\subseteq(r_O,r_O)\mathbb Z.
$$
Indeed, primitivity gives $\mathbb Qr_O\cap L^G=\mathbb Zr_O$, so $s_{r_O}(x)\in L^G$ exactly when $2(x,r_O)/(r_O,r_O)\in\mathbb Z$; the inclusion is an equality because $s_{r_O}^2=1$.
The vectors $\beta_O$, $|O|^{-1}\beta_O$ and $r_O$ define the same @{term:def:reflection-in-a-vector/reflection} and perpendicular hyperplane. Their squares and their membership in $L^G$ can differ.

A diagram @{term:def:folding-bc} has, in addition, a @{term:def:weyl-chamber/simple-system} $\Pi\subseteq\Phi$ with $G\Pi=\Pi$. Its candidate simple vectors are the @{term:def:group-orbit/orbit} sums for $O\in\Pi/G$. For a specified @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} $G_M\leq\Orth(L^G)$ and a specified set of allowed @{term:not:lattice-basic-invariants} and @{term:def:lattice-divisibility/divisibility} pairs, an admissible @{term:def:saturation/primitive} candidate $r_O$ satisfies the displayed integrality condition, $s_{r_O}\in G_M$, and the @{term:not:lattice-basic-invariants} and @{term:def:lattice-divisibility/divisibility} restriction. The root-system and chamber [comparisons]{.other-sense} for these candidates are the questions in @qst:fixed-lattice-chamber-comparison.
:::

For the finite simply-laced examples below, the diagram action @{term:def:group-orbit/preserves} the specified @{term:def:weyl-chamber/simple-system} and the simple roots in each @{term:def:group-orbit/orbit} are pairwise @{term:def:orthogonal-complement/orthogonal}. These are the admissible @{term:def:folding-bc} hypotheses of Stembridge [@Ste08, condition (1) and Claims 1, 3–4, pp. 1–3]; @prop:classical-foldings gives the associated root/coroot convention. The @{term:def:definiteness/hyperbolic} problem requires its own chamber and arithmetic-group [comparison]{.other-sense}.

::: {.example #ex:orbit-sums-need-root-hypotheses title="A root-set involution need not give integral folded reflections"}

In $A_3=\{x\in\mathbb Z^4:\sum x_i=0\}$ with the negative @{term:def:euclidean-structure/euclidean} pairing, let $I$ exchange coordinates $1,2$. It @{term:def:group-orbit/preserves} the root set, but not the usual @{term:def:weyl-chamber/simple-system}. The @{term:def:group-orbit/orbit} sum of $e_2-e_3$ is $u=e_1+e_2-2e_3$, while $v=e_3-e_4$ is fixed. Thus $u^2=-6$, $v^2=-2$, $(u,v)=2$, and
$$
s_u(v)=v+\frac23u\notin A_3^I.
$$
The nonzero @{term:def:group-orbit/orbit} sums therefore do not form an integral @{term:def:root-system-base/root-system} under the hypotheses of a root-set action alone. Also, the @{term:def:endomorphism-monoid/involution} $-\id$ of $A_1$ has zero as its only root-orbit sum.
:::

::: {.definition #def:fixed-lattice-chamber-groups title="The groups in a chamber-folding comparison" defines="restricted wall arrangement; full integral-root reflection group; folded|$W_{\mathrm{fold}}$; centralizer|$C_W(\sigma)$; reflection-subgroup|$W(G_M)$"}

Let $L$ be an @{term:def:even-lattice/even} @{term:not:reflection-groups-sign-convention} with a chosen @{term:not:reflection-groups-sign-convention/positive-cone}, $W\leq\Orth^+(L)$ a @{term:def:reflection/reflection-group} with chamber $C$ and specified @{term:def:saturation/primitive} inward @{term:not:coxeter-polytope-faces} normals $\Pi$, and $\sigma\in\Orth(L)$ an @{term:def:endomorphism-monoid/involution}. Put $M=L^\sigma$ and assume its real fixed subspace meets the @{term:not:reflection-groups-sign-convention/positive-cone}.

1. The @{term:def:fixed-lattice-chamber-groups} consists of the proper hyperplanes $\alpha^\perp\cap M_\mathbb R$ for ambient @{term:not:hyperbolic-polytope-setting/mirrors} under consideration. Its @{term:def:facet-maximal-face/facet} normals are projections of ambient roots, with duplicate hyperplanes removed.
2. If $\sigma C=C$, conjugation @{term:def:group-orbit/preserves} the Coxeter generators of $W$. Its fixed subgroup is $C_W(\sigma)=\{w\in W:w\sigma=\sigma w\}$, with restriction homomorphism $\operatorname{res}\colon C_W(\sigma)\to\Orth(M)$.
3. Given those @{term:def:saturation/primitive} @{term:def:facet-maximal-face/facet} normals whose @{term:def:reflection-in-a-vector/reflections} preserve $M$, their @{term:def:reflection-in-a-vector/reflections} generate a subgroup $W_{\mathrm{fold}}\leq\Orth^+(M)$.
4. For an independently specified @{term:def:arithmetic-group} $G_M\leq\Orth^+(M)$, put $W(G_M)=\langle s_r:s_r\in G_M,\ r\in M\text{ primitive},\ r^2<0\rangle$. The @{term:def:fixed-lattice-chamber-groups/full-integral-root-reflection-group} is the special case $G_M=\Orth^+(M)$.

:::

::: {.question #qst:fixed-lattice-chamber-comparison title="When does a folded chamber give the arithmetic fixed-lattice chamber?"}

Determine and prove the [exact]{.other-sense} hypotheses under which $C\cap M_\mathbb R$ is a fundamental chamber for $W_{\mathrm{fold}}$, identify the restriction of $C_W(\sigma)$ and its @{term:def:kernel-cokernel}, and prove the criterion for equality with the independently specified $W(G_M)$. Include nonorthogonal simple-root @{term:def:group-orbit/orbits}, @{term:def:saturation/primitive} integral normalization and any redundant restricted @{term:not:coxeter-polytope-faces/walls}. The root converse must account for every @{term:not:hyperbolic-polytope-setting/mirror} of $W(G_M)$; a negative @{term:def:group-orbit/orbit} sum alone does not supply it.

For a chamber-preserving diagram action on a @{term:def:coxeter-group/coxeter-system} with finitely many simple @{term:def:reflection-in-a-vector/reflections}, the fixed subgroup is a @{term:def:coxeter-group} generated by the longest elements of the finite @{term:def:coxeter-subdiagram/parabolic-subgroups} associated to the simple-reflection @{term:def:group-orbit/orbits} (see [@GI14, Theorem 1]). Determine their geometric restrictions and integral @{term:def:reflection-in-a-vector/reflection} roots, and compare the resulting @{term:def:reflection/reflection-group} with $W(G_M)$.

Treat separately an @{term:def:endomorphism-monoid/involution} which does not preserve the chosen chamber, including the reflection-composed @{term:def:endomorphism-monoid/involutions} at Enriques cusps $3,5$ in [@AEGS25, Lemma 3.10, pp. 594–595]. In that case the diagram fixed-subgroup theorem is not a substitute for the restricted-mirror argument and full-lattice extension in [@AEGS25, Lemmas 3.4, 3.8 and 3.11]. Recover all five published Enriques cases and establish the new Coble root converse, chamber equality and labelled lifts in @prob:C1–@prob:C5.

:::

## Examples

::: {.example #ex:classical-foldings title="Examples of classical foldings"}

Number the simple roots as in Bourbaki and write Gram matrices for the positive-definite root @{term:def:lattice/lattices}; the Gram matrices in the convention of @def:root-lattice are their negatives.
For each diagram automorphism below, the simple roots in one @{term:def:group-orbit/orbit} are pairwise @{term:def:orthogonal-complement/orthogonal}, and the @{term:def:folded-root/folded-roots} of @def:folded-root have the following Gram matrices.

- $A_5 \to B_3(2)$: for the @{term:def:endomorphism-monoid/involution} with @{term:def:group-orbit/orbits} $\{\alpha_1, \alpha_5\}, \{\alpha_2, \alpha_4\}, \{\alpha_3\}$, the Gram matrix is $\begin{pmatrix} 4 & -2 & 0 \\ -2 & 4 & -2 \\ 0 & -2 & 2 \end{pmatrix} = 2\, G_{B_3}$ (@{term:not:lattice-basic-invariants/norms} $4, 4, 2$: two long, one short).

- $D_4 \to C_3$: for the @{term:def:endomorphism-monoid/involution} with @{term:def:group-orbit/orbits} $\{\alpha_1\}, \{\alpha_2\}, \{\alpha_3, \alpha_4\}$, the Gram matrix is $\begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -2 \\ 0 & -2 & 4 \end{pmatrix} = G_{C_3}$.

- $D_4 \to G_2$: for the automorphism of order $3$ with @{term:def:group-orbit/orbits} $\{\alpha_2\}, \{\alpha_1, \alpha_3, \alpha_4\}$, the Gram matrix is $\begin{pmatrix} 2 & -3 \\ -3 & 6 \end{pmatrix} = G_{G_2}$.

- $E_6 \to F_4(2)$: for the @{term:def:endomorphism-monoid/involution} with @{term:def:group-orbit/orbits} $\{\alpha_1, \alpha_6\}, \{\alpha_3, \alpha_5\}, \{\alpha_4\}, \{\alpha_2\}$, the Gram matrix is $\begin{pmatrix} 4 & -2 & 0 & 0 \\ -2 & 4 & -2 & 0 \\ 0 & -2 & 2 & -1 \\ 0 & 0 & -1 & 2 \end{pmatrix} = 2\, G_{F_4}$.

Here $G_{B_3}$, $G_{C_3}$, $G_{G_2}$ and $G_{F_4}$ are the Gram matrices of the simple roots of the @{term:def:root-system-base/root-systems} in their Bourbaki coordinates, and the scaling notation $B_3(2)$ and $F_4(2)$ records the factor $2$.
In each case the type is the Langlands @{term:def:dualizable-object/dual} of the type of the fixed point subalgebra in @prop:classical-foldings, as the @{term:def:group-orbit/orbit} sums are its simple coroots.
:::

## The root-folding criterion for $\tdp$

::: {#not:short-and-long-roots-tdp .notation title="Short and long roots of $\tdp$" defines="$\Phi^2$; phi-4|$\Phi^4$"}

@{term:not:short-and-long-roots-tdp} denotes the @{term:def:2elementary-roots/short-roots} ($(-2)$-roots) and $\Phi^4$ the @{term:def:2elementary-long-root/long-roots} ($(-4)$-roots, of @{term:def:lattice-divisibility/divisibility} $2$) of @def:k-root.
:::

::: {.lemma #lem:root-folding-tdp title="Root folding criterion"}

Let $\Phi(\tdp) = \Phi^2(\tdp)\union\Phi^4(\tdp)$ be the set of roots of $\tdp$ (@def:2elementary-roots), let $I = -\Ien$ be the @{term:def:endomorphism-monoid/involution} of $\tdp$ induced by $\Ien$, whose fixed @{term:def:lattice/lattice} is $\ten$, and write $x\cdot y$ for the form of $\tdp$.
For $v\in\Phi(\tdp)$ let $\beta_{[v]}\in\ten$ be the folded vector of its $\generators{I}$-orbit (@def:folded-root): $\beta_{[v]} = v$ if $I(v) = v$, and $\beta_{[v]} = v + I(v)$ otherwise.
Then $\beta_{[v]}\in\Phi(\ten)$ if and only if exactly one of the following holds:

1. $I(v) = v$ and $v\in\Phi^2(\tdp)$, in which case $\beta_{[v]} = v\in\Phi^2(\ten)$;

2. $I(v) = v$ and $v\in\Phi^4(\tdp)$, in which case $\beta_{[v]} = v\in\Phi^4(\ten)$; or

3. $v\in\Phi^2(\tdp)$ and $v\cdot I(v) = 0$, in which case $\beta_{[v]} = v + I(v)\in\Phi^4(\ten)$ is the sum of two @{term:def:orthogonal-complement/orthogonal} roots in $\Phi^2(\tdp)$.

In particular, a @{term:def:2elementary-long-root} $v\in\Phi^4(\tdp)$ with $I(v)\neq v$ never folds to a root of $\ten$.
Moreover, if $\beta_{[v]}^2<0$, then $\beta_{[v]}\in\Phi(\ten)$.
:::

::: {.proof proves="lem:root-folding-tdp"}

By @def:lattice-involutions-k3 [@AEGS25, Def. 2.3], $\tdp = \lkt^{\Idp = -1}$ consists of the vectors $(u_1, w, -w, \alpha_1, \alpha_2)$ with $u_1, w\in U$ and $\alpha_1,\alpha_2\in E_8$.
Write such a vector as $(u, \alpha_1, \alpha_2)$ with $u = (u_1, w, -w)$ in the sublattice $N\cong U\oplus U(2)$ formed by the first three coordinates, so that $\tdp = N\perp E_8\perp E_8$.
Then $I(u, \alpha_1, \alpha_2) = -\Ien(u, \alpha_1, \alpha_2) = (u, -\alpha_2, -\alpha_1)$, whose fixed vectors $(u, \alpha, -\alpha)$ form $\lkt^{\Ien = -1} = \ten$.
By @prop:k3-cover-eigenlattices both $\tdp$ and $\ten$ are @{term:def:even-lattice/even} and $2$-elementary, so their roots are the two types of @def:2elementary-roots.

Suppose $I(v) = v$, so $\beta_{[v]} = v\in\ten$.
If $v = m y$ with $y\in\ten$ then $y\in\tdp$, so $v$ is @{term:def:saturation/primitive} in $\ten$ because it is @{term:def:saturation/primitive} in $\tdp$.
If $v^2 = -2$, then $v\in\Phi^2(\ten)$.
If $v^2 = -4$, then $v\cdot\ten\iscontainedin v\cdot\tdp\iscontainedin 2\ZZ$, so $v$ satisfies the integrality condition of @def:k-root in $\ten$, and $v\in\Phi^4(\ten)$ by @prop:root-integrality.
So in this case $\beta_{[v]}\in\Phi(\ten)$, and (1) or (2) holds according to $v^2$.

Suppose $I(v)\neq v$, so $\beta = \beta_{[v]} = v + I(v)$.
Because $I$ is an isometry,
$$
\beta^2 = 2v^2 + 2\,v\cdot I(v),
\qquad
\beta\cdot x = v\cdot x + v\cdot I(x) = 2\,v\cdot x
\quad\text{for } x\in\ten
.
$$
In coordinates $\beta = (2u, \alpha_1 - \alpha_2, \alpha_2 - \alpha_1)$, so $\beta^2 = 4u^2 + 2(\alpha_1-\alpha_2)^2\in 4\ZZ$, since $N$ and $E_8$ are @{term:def:even-lattice/even}.
So $\beta^2\neq -2$, and by @def:2elementary-roots $\beta\in\Phi(\ten)$ exactly when $\beta^2 = -4$ and $\divisibility_\ten(\beta) = 2$.
If $\beta^2 = -4$ and $\beta = m y$ with $y\in\ten$, then $y^2 = -4/m^2$ lies in $2\ZZ$, so $m = \pm1$ and $\beta$ is @{term:def:saturation/primitive}; and $\beta\cdot\ten\iscontainedin 2\ZZ$ by the displayed identity, so $\divisibility_\ten(\beta) = 2$.
Hence $\beta\in\Phi(\ten)$ if and only if $v^2 + v\cdot I(v) = -2$.

For $v\in\Phi^2(\tdp)$ this is the condition $v\cdot I(v) = 0$ of (3), and then $v$ and $I(v)$ are @{term:def:orthogonal-complement/orthogonal} roots in $\Phi^2(\tdp)$.
For $v\in\Phi^4(\tdp)$ it would require $v\cdot I(v) = 2$.
But $\divisibility_\tdp(v) = 2$ gives $u\cdot N\iscontainedin 2\ZZ$ and $\alpha_j\cdot E_8\iscontainedin 2\ZZ$.
As $E_8$ is unimodular, $\alpha_j\in 2E_8$, so $\alpha_1\cdot\alpha_2\in 4\ZZ$.
Writing $u = u' + u''$ with $u'\in U$ and $u''\in U(2)$, unimodularity of $U$ gives $u'\in 2U$, so $u'^2\in 8\ZZ$, while $u''^2\in 4\ZZ$ because the form of $U(2)$ is twice an @{term:def:even-bilinear-form/even} form.
So $v\cdot I(v) = u^2 - 2\,\alpha_1\cdot\alpha_2\in 4\ZZ$, which excludes $v\cdot I(v) = 2$.

The three cases are mutually exclusive: (1) and (2) differ in $v^2$, and in (3) $v\cdot I(v) = 0\neq v^2$, so $I(v)\neq v$.

For the last statement, suppose $\beta_{[v]}^2<0$.
If $I(v)=v$, then $\beta_{[v]}\in\Phi(\ten)$ by the first case.
Suppose $I(v)\neq v$, that is, $\alpha_1+\alpha_2\neq0$.
In coordinates,
$$
v^2-v\cdot I(v)
=\alpha_1^2+\alpha_2^2+2\,\alpha_1\cdot\alpha_2
=(\alpha_1+\alpha_2)^2
.
$$
The @{term:def:lattice/lattice} $E_8$ is @{term:def:even-lattice/even} and @{term:def:definiteness/negative-definite}, so $v\cdot I(v)\geq v^2+2$, and $v\cdot I(v)=u^2-2\,\alpha_1\cdot\alpha_2$ is [even]{.other-sense}.
If $v\in\Phi^2(\tdp)$, then $v\cdot I(v)\geq0$, and $\beta_{[v]}^2=-4+2\,v\cdot I(v)<0$ gives $v\cdot I(v)<2$.
So $v\cdot I(v)=0$, and $\beta_{[v]}\in\Phi(\ten)$ by (3).
If $v\in\Phi^4(\tdp)$, then $\alpha_1,\alpha_2\in2E_8$ as above, so $(\alpha_1+\alpha_2)^2\leq-8$ and $v\cdot I(v)\geq4$.
Then $\beta_{[v]}^2=-8+2\,v\cdot I(v)\geq0$, which contradicts $\beta_{[v]}^2<0$.
The last statement and the list (1)--(3) together are the forward direction of [@AEGS25, Lemma 3.4].
:::

## Mirror moves

::: {.definition #def:mirror-move title="Mirror moves" defines="mirror move; overline-t-eta|$\overline{T}_\eta$; mirror-moves|mirror moves; initial-mirror-moves|Mirror moves; target; targets"}

A @{term:def:mirror-move} is a lattice-theoretic operation governed by the existence of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vector $\eta \in T$ of a specified type and splitting [@AE22, Def. 5.6, printed p. 23]. The @{term:def:lattice/lattice} produced by the move is its @{term:def:mirror-move/target}.

- @{term:def:two-elementary-isotropic-types/initial-odd}/simple: $\divisibility_T(\eta) = 1$, splitting as $T \cong U \oplus K$.
  The new invariants are $(r-2, a, \delta)$: the @{term:def:two-elementary-isotropic-types/odd} move @{term:def:group-orbit/preserves} the @{term:def:lattice-coparity}.

- @{term:def:two-elementary-isotropic-types/initial-even-ordinary}: $\divisibility_T(\eta) = 2$ and $\eta^*$ is [ordinary]{.other-sense}, splitting as $T \cong U(2) \oplus K$.
  The new invariants are $(r-2, a-2, \delta)$: the @{term:def:two-elementary-isotropic-types/even-ordinary} move @{term:def:group-orbit/preserves} the @{term:def:lattice-coparity} and lowers the @{term:def:coble-discriminant-forms/discriminant-generator-length} by two.

- [Even]{.other-sense}, @{term:def:two-elementary-isotropic-types/characteristic}: $\divisibility_T(\eta) = 2$ and $\eta^*$ is @{term:def:two-elementary-isotropic-types/characteristic}, splitting as $T \cong I_{1,1}(2) \oplus K$.
  The move is possible only from a @{term:def:lattice/lattice} of @{term:def:lattice-coparity} $\delta = 1$, and the new invariants are $(r-2, a-2, 0)$.

The move replaces $T$ with $\overline{T}_\eta = \eta^{\perp T}/\eta$.
:::
