# Indefinite even $2$-elementary lattices {#sec-indefinite-two-elementary-lattices}

::: {.definition #def:two-elementary-isotropic-types title="Primitive isotropic-vector types" defines="$j_L$; r-l|$r_L$; characteristic isotropic vector; ordinary isotropic vector; odd isotropic vector; even ordinary; even characteristic; characteristic-isotropic-vectors|characteristic isotropic vectors; characteristic; ordinary; odd; even; initial-odd|Odd; initial-even-ordinary|Even ordinary; initial-even-characteristic|Even characteristic"}

Let $L$ be an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice}.
For a @{term:def:saturation/primitive-vector} $v$, set $d=\divisibility_L(v)$. The class of $v/d$ in the @{term:def:metric-dual/discriminant-group} has order $d$ by primitivity. Thus $d\mid 2$. We call $v$ @{term:def:two-elementary-isotropic-types/odd} if $d=1$ and @{term:def:two-elementary-isotropic-types/even} if $d=2$. This terminology also applies to the @{term:def:group-orbit/orbits} of such vectors.
Since multiplication by $2$ annihilates $A_L^\sharp$, one has $N_b(L)\mid2$.
Hence the bilinear value module admits the [canonical]{.other-sense} monomorphism
$$
j_L\colon
\tfrac1{N_b(L)}\bZ/\bZ
\injects
\tfrac12\bZ/\bZ.
$$
Let
$$
r_L\colon
\tfrac2{N_q(L)}\bZ/2\bZ
\too
\tfrac12\bZ/\bZ
$$
be the restriction of the [canonical]{.other-sense} quotient $\bQ/2\bZ\to\bQ/\bZ$.

A class $c\in A_L^\sharp$ is @{term:def:two-elementary-isotropic-types/characteristic} if
$$
r_L\qty{q_L(x)}
=
j_L\qty{\bar{\beta}_L(c,x)}
\qquad
\text{for every }x\in A_L^\sharp.
$$
There is exactly one such $c$. Indeed, the left side is additive in $x$
because its cross term $2\bar{\beta}_L(x,y)$ vanishes modulo $\bZ$
by @prop:discriminant-nondegenerate. The pairing of
@thm:metric-discriminant-perfect-linking identifies $A_L^\sharp$ with
$\Hom(A_L^\sharp,\bQ/\bZ)$, and every such homomorphism takes values in
$\tfrac12\bZ/\bZ$.

For $v$ with $\divisibility_L(v)=2$, compare its
@{term:def:lattice-discriminant-class/discriminant-class} $[v^*]$ with $c$.
We call $v^*$ @{term:def:two-elementary-isotropic-types/characteristic}
when $[v^*]=c$ and @{term:def:two-elementary-isotropic-types/ordinary} otherwise.

For $e\in L^{\mathrm{prim}}[0]$, define its type by

1. @{term:def:two-elementary-isotropic-types/odd} when $\divisibility_L(e)=1$;

2. @{term:def:two-elementary-isotropic-types/even-ordinary} when $\divisibility_L(e)=2$ and $e^*$ is @{term:def:two-elementary-isotropic-types/ordinary};

3. @{term:def:two-elementary-isotropic-types/even-characteristic} when $\divisibility_L(e)=2$ and $e^*$ is @{term:def:two-elementary-isotropic-types/characteristic}.
:::

::: {.theorem #thm:two-elementary-genus title="Genus of an even 2-elementary lattice"}
Let $L$ be an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} (@def:p-elementary, @def:even-lattice). Its genus is determined by its @{term:def:signature} $(p,q)$, the @{term:def:coble-discriminant-forms} $a$ of its @{term:def:metric-dual/discriminant-group}, and its @{term:def:lattice-coparity} @{term:def:lattice-coparity/delta-l}.
:::

::: {.proof proves="thm:two-elementary-genus"}
The four invariants agree with those in [@Nik80, Thm. 3.6.2, p. 144]. In particular, Nikulin's [even]{.other-sense} discriminant form is precisely the condition that the @{term:def:discquad} takes integral values modulo $2\ZZ$. This is the genus assertion of that theorem, which does not require indefiniteness.
:::

::: {.theorem #thm:two-elementary-classification title="Nikulin's classification of indefinite even $2$-elementary lattices"}

Let $L$ be an @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice}.
Set $r\definedas\rank_\bZ L$ and $a\definedas\dim_{\bF_2}(A_L^\sharp)$.
Write $\delta(L)$ for the @{term:def:lattice-coparity}.

The integral isometry class of $L$ is determined by its @{term:def:signature} $(p,q)$, @{term:def:coble-discriminant-forms} (@def:p-elementary) $a$, and @{term:def:lattice-coparity} $\delta(L)$. Conversely, for integers $p,q\ge1$, $a\ge0$, and $\delta\in\{0,1\}$, an @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} with these invariants exists exactly when
$$
\begin{aligned}
&a\le p+q,\qquad p+q+a\equiv0\pmod2,\\
&\delta=0\ \Longrightarrow\ p-q\equiv0\pmod4,\\
&a=0\ \Longrightarrow\ \delta=0,\ p-q\equiv0\pmod8,\\
&a=1\ \Longrightarrow\ p-q\equiv\pm1\pmod8,\\
&a=2,\ p-q\equiv4\pmod8\ \Longrightarrow\ \delta=0,\\
&\delta=0,\ a=p+q\ \Longrightarrow\ p-q\equiv0\pmod8.
\end{aligned}
$$
This is the existence and uniqueness classification [@Nik80, Thm. 3.6.2].
:::

::: {.proof proves="thm:two-elementary-classification"}

This is [@Nik80, Thm. 3.6.2].
:::

::: {.theorem #thm:two-elementary-surjectivity title="Nikulin's surjectivity theorem"}
Let $L$ be an @{term:def:even-lattice/even} @{term:def:definiteness/indefinite} @{term:def:polarization/nondegenerate} $2$-elementary @{term:def:lattice/lattice}. Its @{term:def:discriminant-rep/quadratic-discriminant-representation} is surjective; thus its @{term:def:discriminant-rep/discriminant-kernel} fits into the @{term:def:exact-complex/exact} sequence of @{term:def:group/groups}
$$
1\too\widetilde\Orth(L)\too\Orth(L)
\xrightarrow{\rho_{L,q}}\Orth(A_{L,q})\too1.
$$
This is [@Nik80, Thm. 3.6.3].
:::

::: {.proof proves="thm:two-elementary-surjectivity"}

This is [@Nik80, Thm. 3.6.3].
:::

::: {.corollary #cor:twoelementary-complement-lifting title="Extension of isometries across a $2$-elementary complement"}
Let $L$ be @{term:def:even-lattice/even} unimodular, let $\iota_S\colon S\injects L$ be a @{term:def:primitive-embedding} of @{term:def:polarization/nondegenerate} @{term:def:lattice/lattices}, and let $T=S^{\perp_L}$ be @{term:def:definiteness/indefinite} and $2$-elementary. Every $\varphi\in\Orth(S)$ extends to an isometry of $L$ preserving the embedded sublattice $S$.

Writing $\Stab_{\Orth(L)}(S)$ for the @{term:def:group-orbit/stabilizer} of $\iota_S(S)$, the restriction and extension @{term:def:cells/morphisms} give the @{term:def:exact-pair/exact} @{term:def:group/group} sequence
$$
1\too\widetilde\Orth(T)
\longrightarrow\Stab_{\Orth(L)}(S)
\xrightarrow{\operatorname{res}_S}\Orth(S)\too1.
$$
:::

::: {.proof proves="cor:twoelementary-complement-lifting"}
Let $\gamma_q\colon A_{S,q}\xrightarrow{\sim}A_{T,q}(-1)$ be the discriminant anti-isometry of @thm:nikulin-gluing. For $\varphi\in\Orth(S)$, the discriminant isometry $\gamma_q\circ\rho_{S,q}(\varphi)\circ\gamma_q^{-1}$ is realized by some $\psi\in\Orth(T)$, by surjectivity in @thm:two-elementary-surjectivity. The compatibility equation of @cor:lifting-unimodular then extends $\varphi\perp\psi$ to $L$. The @{term:def:kernel-cokernel} of the restriction consists of those $\psi\in\Orth(T)$ inducing the identity on $A_{T,q}$, namely $\widetilde\Orth(T)$; its extension to $L$ fixes $S$ pointwise.
:::

::: {.corollary #cor:twoelementary-mm-obstructions title="Vanishing of the Miranda–Morrison obstruction"}
For an @{term:def:even-lattice/even} @{term:def:definiteness/indefinite} $2$-elementary @{term:def:lattice/lattice} $L$ of @{term:def:rank-of-free-module/rank} at least $3$, the Miranda–Morrison obstruction and @{term:def:mm-genus-group/genus-groups} of @def:mm-obstruction-group and @def:mm-genus-group are trivial:
$$
\operatorname{MM}(L)=0,\qquad g(L)=1.
$$
:::

::: {.proof proves="cor:twoelementary-mm-obstructions"}
Nikulin's @{term:def:definiteness/indefinite} classification @thm:two-elementary-classification makes the genus of $L$ a single integral isometry class, so $g(L)=1$. By @thm:two-elementary-surjectivity, the @{term:def:discriminant-rep/discriminant-representation} is onto. Exactness of the full Miranda–Morrison sequence of @thm:miranda-morrison then gives $\operatorname{MM}(L)=0$.
:::


::: {.theorem #thm:isotropic-trichotomy title="Primitive isotropic vectors in an indefinite $2$-elementary lattice"}

Let $S$ be an @{term:def:even-lattice/even} @{term:def:definiteness/indefinite} $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(n_+,n_-)$ with invariants $(r,a,\delta)$, and let $v\in S^{\mathrm{prim}}[0]$.
Let $\kappa_v\colon v^{\perp_S}\injects S$ be the right orthogonal-complement @{term:def:kernel-cokernel} of $\iota_v\colon\generators{v}_{\bZ}\injects S$ from @def:orthogonal-complement. By @prop:primitive-isotropic-complement its @{term:def:nondegenerate-reduction/nondegenerate-reduction} is $\qty{v^{\perp_S}}^{\mathrm{nd}}$.

Then exactly one of the following holds [@AE22, Prop. 5.5]:

1. If $v$ is @{term:def:two-elementary-isotropic-types/odd}, $S\isoto U\perp\qty{v^{\perp_S}}^{\mathrm{nd}}$, and $\qty{v^{\perp_S}}^{\mathrm{nd}}$ has invariants $(r-2,a,\delta)$.

2. If $v$ is @{term:def:two-elementary-isotropic-types/even-ordinary}, $S\isoto U(2)\perp\qty{v^{\perp_S}}^{\mathrm{nd}}$, and $\qty{v^{\perp_S}}^{\mathrm{nd}}$ has invariants $(r-2,a-2,\delta)$.

3. If $v$ is @{term:def:two-elementary-isotropic-types/even-characteristic}, $S\isoto\latI_{1,1}(2)\perp\qty{v^{\perp_S}}^{\mathrm{nd}}$, necessarily $\delta=1$, and $\qty{v^{\perp_S}}^{\mathrm{nd}}$ has invariants $(r-2,a-2,0)$.

Conversely, a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of a given one of the three types exists in $S$ if and only if an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} with the corresponding invariants and @{term:def:signature} $(n_+-1,n_--1)$ exists [@AE22, Prop. 5.5].
Two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} $v_1,v_2$ of the same type lie in one $\Orth(S)$-orbit if and only if $\qty{v_1^{\perp_S}}^{\mathrm{nd}}\cong\qty{v_2^{\perp_S}}^{\mathrm{nd}}$.
If $n_+\geq2$ and $n_-\geq2$, the vectors of each type form a single $\Orth(S)$-orbit.

In every case $\qty{v^{\perp_S}}^{\mathrm{nd}}$ is @{term:def:even-lattice/even} of @{term:def:rank-of-free-module/rank} $r-2$ and @{term:def:signature} $(n_+-1,n_--1)$, in particular @{term:def:definiteness/negative-definite} when $S$ is @{term:def:definiteness/hyperbolic}.
:::

::: {.proof proves="thm:isotropic-trichotomy"}

The splittings and the existence statement are [@AE22, Prop. 5.5].
If $g\in\Orth(S)$ maps $v_1$ to $v_2$, then $g$ maps $v_1^{\perp_S}$ onto $v_2^{\perp_S}$ and $\generators{v_1}_{\bZ}$ onto $\generators{v_2}_{\bZ}$, so it induces an isometry of the @{term:def:nondegenerate-reduction/nondegenerate-reductions}.
Conversely, write $S=H_i\perp K_i$ with $v_i\in H_i$ and $K_i\cong\qty{v_i^{\perp_S}}^{\mathrm{nd}}$, where $H_1\cong H_2$ is $U$, $U(2)$ or $\latI_{1,1}(2)$ according to the common type.
The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of each of these three rank-$2$ @{term:def:lattice/lattices} form one @{term:def:group-orbit/orbit} under its @{term:def:lattice-isometries/orthogonal} @{term:def:group/group}, so an isometry $H_1\to H_2$ mapping $v_1$ to $v_2$ and an isometry $K_1\to K_2$ combine to an element of $\Orth(S)$ mapping $v_1$ to $v_2$ [@AE22, proof of Prop. 5.5].
If $n_+\geq2$ and $n_-\geq2$, the two reductions are @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattices} with the same @{term:def:signature} and invariants, so they are isometric by @thm:two-elementary-classification.
:::
