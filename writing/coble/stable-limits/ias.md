# Integral affine structures {#sec-ias-degenerations}

## Singularities and divisor data {#sec-ias-singularities-divisors}

The integral-affine @{term:def:singular-integral-affine-surface/spheres} are oriented: transition functions away from the singularities
belong to $\operatorname{SL}_2(\bZ)\ltimes\RR^2$
[@ABE22, Definition 5.1] (@def:singular-integral-affine-surface).

::: {.definition #def:singular_ias title="Integral-affine singularity" defines="integral-affine singularity"}

An @{term:def:singular_ias} is an integral-affine @{term:def:closed-cone/cone} germ modeled
by the @{term:def:ias-pseudofan} $\mathcal F(V,D)$ of an @{term:def:anticanonical-pair}
(@def:ias-pseudofan), together with the following ray data. Choose a
representative after corner blow-ups and a sequence of successively
[contractible]{.other-sense} $(-1)$-curves outside its boundary whose contraction gives
a toric pair. Record, with multiplicity, the rays corresponding to the
@{term:def:anticanonical-pair/boundary-components} meeting those exceptional curves. An @{term:def:isomorphism-of-objects/isomorphism}
of two such singularities is an affine @{term:def:isomorphism-of-objects/isomorphism} of the @{term:def:closed-cone/cone} germs
for which the transported and @{term:def:codomain-of-a-map/target} multisets of rays determine the
same deformation type of @{term:def:anticanonical-pair} after corner blow-ups
[@ABE22, Definitions 5.8--5.10].
:::

Thus an integral-affine @{term:def:singular-integral-affine-surface/sphere} in this chapter has both the underlying
structure of @def:singular-integral-affine-surface and the local
singularity data of @def:singular_ias [@ABE22, Definition 5.11]. A Type
III Kulikov central @{term:def:base-scheme/fiber} supplies these data through its component
@{term:def:anticanonical-pair/anticanonical-pairs}. Conversely, a unit-lattice-triangulated @{term:def:singular-integral-affine-surface/sphere}
determines the central @{term:def:base-scheme/fiber} only up to topologically trivial
deformations; the gluing parameters remain to be specified
[@ABE22, Theorem 5.16; @AE22, Construction 6.15]. The total singularity
@{term:def:charge} is $24$, independently of the number of singular points
[@AE23, Proposition 3.8]; see Type III @{term:def:singular-integral-affine-surface/spheres} (@sec-type-iii-ias).

::: {.definition #def:integral-affine-divisor title="Integral-affine divisor" defines="integral-affine divisor; unhyphenated|integral affine divisor; r-ia|$R_{\IA}$"}

Let $B$ be an integral-affine @{term:def:singular-integral-affine-surface/sphere} with the singularity data above.
An @{term:def:integral-affine-divisor} $R_{\IA}$ consists of:

1. A finite graph in $B$ with rational-slope line segments as @{term:def:facet-maximal-face/edges}
   $v_{ij}$ and an integer weight $n_{ij}$ on each @{term:def:facet-maximal-face/edge}.
2. At each vertex $v_i$, an @{term:def:anticanonical-pair} $(V_i,D_i)$ whose
   @{term:def:ias-pseudofan} models the local singularity and contains all incident
   @{term:def:facet-maximal-face/edge} rays, and a line bundle $L_i\in\operatorname{Pic}(V_i)$.
   If $D_{ij}$ corresponds to the @{term:def:facet-maximal-face/edge} $v_{ij}$, then
   $\deg(L_i|_{D_{ij}})=n_{ij}$; the @{term:def:degree-line-bundle-curve/degree} is zero on every other
   component of $D_i$.

This is the divisor datum of [@ABE22, Definition 5.17]. Compatibility
with a chosen triangulation means that each graph @{term:def:facet-maximal-face/edge} is a union of
@{term:def:facet-maximal-face/edges} of that triangulation [@ABE22, Definition 5.21].
:::

::: {.definition #def:polarizing-integral-affine-divisor title="Polarizing integral-affine divisor" defines="polarizing integral-affine divisor; polarizing"}

An @term:def:integral-affine-divisor is @{term:def:polarizing-integral-affine-divisor/polarizing} if every $L_i$ is
@{term:def:nef-cone/nef} and at least one $L_i$ is big [@ABE22, Definition 5.18].
:::

The weighted graph alone describes the divisor when $B$ is generic,
meaning that its singularities are $24$ distinct $I_1$ points. The
conditions on its @{term:def:saturation/primitive} incident vectors $e_{ij}$ are
$\sum_j n_{ij}e_{ij}=0$ at a smooth vertex and
$\sum_j n_{ij}e_{ij}\in\bZ e$ at an $I_1$ vertex whose monodromy-invariant
direction is $e$. In that case the weights determine the line bundles;
at general singularities the definition retains the $L_i$
[@ABE22, Definition 5.15 and Remark 5.20].

## Monodromy, fiber class, and affine volume {#sec-ias-monodromy-volume}

Let $B$ be a generic @{term:def:singular-integral-affine-surface/integral-affine-sphere} triangulated into @{term:def:lattice/lattice}
triangles of normalized volume $1$, and let
$\mu\colon(S,\omega)\to B$ be its @{term:def:lagrangian/initial-lagrangian} [torus]{.other-sense} fibration. The
class $f=[\mu^{-1}(p)]$ for a [regular]{.other-sense} point $p\in B$ is the @{term:def:base-scheme/fiber} class.
It is also [represented]{.other-sense} by a @{term:def:nodal-curve/nodal} $I_1$ @{term:def:base-scheme/fiber}, whose class is the
specialization of the nearby smooth @{term:def:base-scheme/fibers}. For a Type III Kulikov
degeneration with @{term:def:dual-complex} $B$, the diffeomorphism of
[@AET23, Theorem 2.43] carries $f$ to the @{term:cons:lefschetz-periods} $\delta$
and $[\omega]$ to the monodromy invariant $\lambda$ in
$\delta^\perp/\bZ\delta\otimes\RR$. Thus the @{term:def:base-scheme/fiber} class does not
depend on which $I_1$ point is used to represent it.

In this normalization,
$$
\lambda^2
=\#\{\text{triple points of }\mcx_0\}
=\operatorname{vol}(B)
=[\omega]^2
$$
[@AET23, proof of Theorem 2.43]. The volume is the sum of the
normalized volumes of the triangles in the chosen integral affine
triangulation. It varies with the degeneration and @{term:def:numerical-polarization/polarization}; the
fixed total singularity @{term:def:charge} $24$ is a different quantity.

For an @term:def:integral-affine-divisor on this generic $B$, the
weighted @{term:def:facet-maximal-face/edges} lift to [Lagrangian]{.other-sense} cylinders in the [torus]{.other-sense} fibration.
The local closing construction gives a @{term:def:lagrangian/initial-lagrangian} visible surface
$\Sigma_{R_{\mathrm{IA}}}$. The choice of closing chains changes its
@{term:def:homology/homology} class only by a multiple of $f$, so it defines a class in
$f^\perp/\bZ f$. If a line bundle $\mathcal L$ on the Kulikov family
induces $R_{\mathrm{IA}}$, the same diffeomorphism identifies this
visible-surface class with $c_1(\mathcal L_t)$ in
$\delta^\perp/\bZ\delta$ [@AET23, Definitions 2.40--2.42 and Theorem 2.43].

Near a Type III cusp, [@AET23, Proposition 3.2] says that the @{term:def:period-map/period-map}, after quotient by the cusp's unipotent @{term:def:group/group}, is asymptotic to a
translate of the cocharacter $t\mapsto t^\lambda$ in the boundary
[torus]{.other-sense} $(I^\perp/I)\otimes\CC^*$. In [torus]{.other-sense} coordinates this means a
leading term $c\,t^\lambda$ with a holomorphic correction tending to
the identity as $t\to0$. This is the [nilpotent]{.other-sense} @{term:def:group-orbit/orbit} approximation;
the translate $c$ records limiting @{term:def:period-map/period} data, and the cocharacter
$\lambda$ records the monodromy direction.

At Sterk cusp $1$, the @{term:def:enriques-surface/enriques-involution} acts freely on the Type III @{term:def:singular-integral-affine-surface/integral-affine-sphere} by the antipodal map [@AEGS25, Prop. 4.8]. Its quotient is an integral affine $\RP^2$. Each singularity downstairs has two lifts of the same @{term:def:charge} upstairs, so the quotient has total @{term:def:charge} $12$. This gives the charge-$12$ model sought by viewing an Enriques degeneration as the quotient of its charge-$24$ K3 cover. The equivariant divisor-model construction and smoothing, including its @{term:def:period-map/period} condition, are given in [@AEGS25, Thm. 4.6]; the @{term:def:ksba-compactification/stable-pair} follows by the descended ramification contraction [@AEGS25, Cor. 4.9].

## Symington polytopes and the mirror construction {#sec-symington-polytopes}

::: {.definition #def:symington_polytope title="Symington polytope" defines="Symington polytope; Symington polytopes"}

Fix an @{term:def:anticanonical-pair} $(\widehat V,\widehat D)$, a
@term:def:toric-model-anticanonical
$\widehat V\xleftarrow{f}\widehat V'\xrightarrow{g}\overline V$,
and a big and @{term:def:nef-cone/nef} line bundle $L$ on $\widehat V$. Here $f$ is a
sequence of corner blow-ups and $g$ contracts an exceptional collection
outside the boundary to the toric pair $(\overline V,\overline D)$.
Put $L'=f^*L$. In additive Picard-group notation write
$L'=g^*\overline L-\sum_{j,k}a_{jk}E_{jk}$, where
$\overline L\in\operatorname{Pic}(\overline V)$ and the $E_{jk}$ are
the total-transform exceptional classes; then $a_{jk}=L'\cdot E_{jk}$.
Let $\overline P$ be the moment polygon of
$(\overline V,\overline L)$.

Choose nonintersecting surgery triangles, with the charts and shears
of the [internal-blowup surgery](#sec-integral-affine-surgeries), on
the @{term:def:facet-maximal-face/edges} corresponding to the internal blow-ups of $g$. Their sizes
are the exceptional coefficients $a_{jk}$.
Remove each triangle and identify its remaining two sides by the unit
integral shear. The resulting integral-affine disc, with its surgery
singularities, is a @{term:def:symington_polytope} for these choices
[@AE22, Construction 6.16; @Sym03, §6].
:::

The existence of suitable @{term:def:toric-model-anticanonical/toric-models} and surgeries is addressed in
[@EF21, Theorem 5.4]. When the anticanonical boundary is smooth, the extension
of the construction uses a degeneration to a @{term:def:nodal-curve/nodal} boundary followed
by node-smoothing surgery [@AE22, Construction 6.16].

For the degree-two and @{term:def:endomorphism-monoid/involution} constructions, zero-length boundary
parameters are treated by the singularity-collision constructions of
[@AET23, §§6B--6D, especially Theorem 6.29; @AE22, §8D]. The local
data at a collision are the resulting @{term:def:singular_ias}
of @def:singular_ias, rather than a list of distinct $I_1$ points.

In the specific [mirror]{.other-sense} construction of [@AEGS25, §4.2], the chosen
[mirror]{.other-sense} @{term:def:lattice/lattice} and roots $\alpha_i$ give intersection coordinates
$\ell_i=\lambda\cdot\alpha_i$. The notation $P(\lambda)$ refers to
the @{term:def:symington_polytope} made from that [mirror]{.other-sense} surface and its chosen
@{term:def:toric-model-anticanonical}. The associated @{term:def:singular-integral-affine-surface/sphere} is obtained by the prescribed
boundary gluing
$$
B(\lambda)=P(\lambda)\union_{\varphi}P(\lambda)^{\opop}.
$$
Here $\varphi$ is the boundary identification in the construction;
both it and the divisor data $R_{\IA}$ must be specified. In the
ramification construction the equator supports the divisor, with
weights supplied by the @{term:def:numerical-polarization/polarization} (see [@AE22, §7; @AEGS25, §4.2]).
The equivariant Kulikov and @{term:def:coble-divisor-model/divisor-models} realizing these @{term:def:singular-integral-affine-surface/spheres}
use the realization and @{term:def:period-map/period} arguments of [@AE22, Theorem 8.3] and
[@AEGS25, Theorems 4.4 and 4.6]. The
[mirror-lattice [comparison]{.other-sense}](#sec-mirror-lattices-half-twist) below
records the additional half-twist in the Enriques construction.

::: {#fig-moduli-degeneration .figure}
\input{tikz/moduli_space_degeneration.tikz}

A one-parameter family $\mcx \to C$ of surfaces over a curve $C \iscontainedin \mcm$ in the moduli space, with @{term:def:base-scheme/fibers} $\mcx_0$ and $\mcx_t$ over interior points and the limit $\mcx_\infty$ over the boundary point $\infty$.
:::

::: {#fig-typeiikdg .figure}
\input{tikz/type_ii_kulikov_degeneration.tikz}

A Type II Kulikov degeneration.
:::

::: {#fig-triangulated-sphere-fan .figure}
\input{tikz/triangulated_sphere_fan.tikz}

A triangulated @{term:def:singular-integral-affine-surface/integral-affine-sphere}.
:::

::: {#fig-ias-sterk3-kulikov-model .figure}
\begin{tikzpicture}[scale=1.4]
\pic {object=ias/sterk3-kulikov};
\end{tikzpicture}

A combinatorial @{term:def:kulikov-model} whose @{term:def:dual-complex} is $B_3(\ell)$ at Sterk cusp $3$, $\ell = (2, 0^{15}, 2, 4, 6, 4, 0, 4)$ [@AEGS25, Ex. 4.13, Fig. 13].
:::

## The integral affine structure $B_3(\ell)$ at Sterk cusp 3

::: {#fig-sterk3-ias .figure}
\begin{tikzpicture}
\pic {object=ias/sterk3-ias};
\end{tikzpicture}

The integral affine structure $B_3(\ell)$ at Sterk cusp $3$, $\ell = (2, 0^{15}, 2, 4, 6, 4, 0, 4)$ [@AEGS25, Ex. 4.13, Fig. 13], drawn in the plane: five integral affine singularities are marked with their @{term:def:charge/charges}, solid segments are the @{term:def:facet-maximal-face/edges} of the triangulation of the shaded region, and dashed segments are the @{term:def:lattice/lattice} lines outside it.
:::

::: {#fig-ias2-disc-slice .figure}
\input{tikz/fig_ias2_construction.tex}

The integral affine disc $P(\lambda)$, one hemisphere of the @{term:def:singular-integral-affine-surface/sphere} $B(\lambda)$, with the outward rays at its boundary points.
:::

::: {#fig-ias2-disc .figure}
\input{tikz/fig_ias2_disc.tex}

The integral affine disc $\bD^2$.
:::

::: {#fig-geometric-degeneration .figure}
\input{tikz/fig_geometric_degeneration.tex}

A triangulated integral affine polytope with its @{term:def:charge} [distribution]{.other-sense}, in the directions $(2,2)$ and $(3,-3)$.
:::

::: {#fig-symington-16gon .figure}
\input{tikz/ias_eta3_polygon.tex}

The same polytope after Symington surgeries, marked in red along the boundary.
:::

::: {#fig-16gon-full .figure}
\begin{tikzpicture}[scale=0.8]
\pic[root labels=ell, parity marks=false] {object=coxeter/vinberg-18-2-0};
\end{tikzpicture}

The $16$-gon with its boundary lines $\ell_1, \ell_{16}, \dots, \ell_{21}$ labelled.
:::

## Symmetric parameters at the five Sterk cusps

The labels $\ell_i'$ on the integral affine polygons for the five Sterk cusps identify
@{term:def:group-orbit/orbits} of the indicated symmetry on the marked vertices. They are parameter
counts before any closure or realizability condition.

::: {#fig-ias-v3-st-1 .figure}
\input{tikz/fig_ias_v3_sterk_1.tex}

The rotational assignment for $(18,2,0)_1$: eight boundary @{term:def:group-orbit/orbits} and two
interior @{term:def:group-orbit/orbits} give ten labels. Central symmetry makes the vector closure
sum vanish.
:::

::: {#fig-ias-v3-st-2 .figure}
\input{tikz/fig_ias_v3_sterk_2.tex}

The [horizontal]{.other-sense} assignment for $(18,0,0)_1$ has ten labels and includes
the additional vector $w$ from the Heegner move used to close the polygon.
:::

::: {#fig-ias-v3-st-3 .figure}
\input{tikz/fig_ias_v3_sterk_3.tex}

The diagonal assignment for $(18,2,0)_1$ has twelve labels.
:::

::: {#fig-ias-v3-st-4 .figure}
\input{tikz/fig_ias_v3_sterk_4.tex}

The [horizontal]{.other-sense} assignment for $(18,2,0)_1$ has eleven @{term:def:group-orbit/orbits}: nine on the
outer cycle and two in the interior. Requiring the half-polygon's vector
sum to lie on the symmetry axis imposes one linear condition, giving a
ten-dimensional space of formal [length]{.other-sense} assignments. The drawing
records [alternating]{.other-sense} @{term:def:facet-maximal-face/edge} weights.
:::

::: {#fig-ias-v3-st-5 .figure}
\input{tikz/fig_ias_v3_sterk_5.tex}

A twelve-label assignment for cusp $5$. The drawing highlights the
even-numbered outer vertices and labels the odd-numbered ones; the
proposed @{term:def:lattice-involutions-k3} places the odd-numbered root vectors in
the negative eigenspace.
:::

::: {.question #qst:ias-sterk-symmetry-realization title="Realizing the symmetric IAS assignments"}

Research: [research#785](https://github.com/dzackgarza/research/issues/785).

Which closure and integrality conditions turn these formal assignments
into @{term:def:singular-integral-affine-surface/integral-affine-spheres} with an @{term:def:enriques-surface/enriques-involution}?

For cusp $2$, which choices of the additional vector $w$ from the
Heegner move close the polygon and satisfy the @{term:def:lattice/lattice} conditions?
For cusp $3$, what are the closure equations and the dimension of the
resulting family? For cusp $4$, are the [alternating]{.other-sense} @{term:def:facet-maximal-face/edge} weights
compatible with polygon closure and the @{term:def:enriques-surface/enriques-involution}, and
which of the ten-dimensional formal [length]{.other-sense} assignments admit
geometric realizations?

For cusp $5$, which marked vertices survive in the positive eigenspace
of the ambient @{term:def:lattice-involutions-k3}, and how do the highlighted
even-numbered and labelled odd-numbered vertices correspond to that
eigenspace?
:::

::: {.question #qst:ias-model-correspondence title="Recovering equivariant Kulikov models"}

Research: [research#740](https://github.com/dzackgarza/research/issues/740).

Given a Vinberg chamber at an Enriques zero-cusp and an invariant
monodromy vector, which additional affine, triangulation, and @{term:cons:embedding-gluing-data}
recover its Type III @{term:def:kulikov-model/kulikov-models} with both commuting @{term:def:endomorphism-monoid/involutions}?
Conversely, how does a chosen equivariant @{term:def:kulikov-model} determine the
chamber data? The constructions in @sec-type-iii-ias give the local
dictionary; the gluing @{term:def:period-map/periods} and changes of model must also be tracked.
:::

## Mirror lattices and the Enriques half-twist {#sec-mirror-lattices-half-twist}

::: {.definition #def:admissible-mirror-cusp title="An admissible isotropic vector" defines="$m$-admissible"}
Let $M\hookrightarrow\lkt$ be a @{term:def:saturation/primitive} @{term:not:reflection-groups-sign-convention} and put
$N=M^\perp$. A @{term:def:saturation/primitive} @{term:def:orthogonal-complement/isotropic} vector $f\in N$ is @{term:def:admissible-mirror-cusp}
if $\operatorname{div}_N(f)=m$ and there is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic}
$g\in N$ with $(f,g)=m$ and $\operatorname{div}_N(g)=m$
[@Dol96, §5, Definition preceding Lemma 5.4].
:::

::: {.proposition #prop:mirror-lattice-splitting title="The mirror lattice at an admissible cusp"}
For an $m$-admissible pair $f,g$,
$$
N=\langle f,g\rangle\oplus\check M
\cong U(m)\oplus\check M,
\qquad
\check M\cong f^\perp_N/\ZZ f.
$$
If $M$ has @{term:def:rank-of-free-module/rank} $r$, then $\check M$ has @{term:def:signature} $(1,19-r)$ and
@{term:def:rank-of-free-module/rank} $20-r$.
:::

::: {.proof proves="prop:mirror-lattice-splitting"}
For $x\in N$, @{term:def:lattice-divisibility/divisibility} makes both $(x,g)/m$ and $(x,f)/m$ integers,
and
$$
x-\frac{(x,g)}m f-\frac{(x,f)}m g
\in\langle f,g\rangle^\perp.
$$
Thus $\langle f,g\rangle$ @{term:def:lattice-split/splits} (@def:hyperbolic-plane) off integrally. In this decomposition,
$f^\perp_N=\ZZ f\oplus\check M$. Subtracting @{term:def:signature/signatures} from
$\operatorname{sig}(\lkt)=(3,19)$ gives the stated @{term:def:signature} and @{term:def:rank-of-free-module/rank} (see [@Dol96, Lemma 5.4 and §6]).
:::

After fixing this embedding and a positive chamber, Dolgachev's [mirror]{.other-sense}
moduli space is the moduli of $\check M$-polarized @{term:def:k3-surface/k3-surfaces} (see [@Dol96, §6]). The summand is the scaled @{term:def:hyperbolic-plane} $U(m)$.

For @{term:def:k3-surface/k3-surfaces} with a nonsymplectic @{term:def:endomorphism-monoid/involution}, the equivariant
@{term:def:lagrangian/initial-lagrangian} [torus]{.other-sense} fibrations of [@AE22, Theorem 7.4] use a [mirror]{.other-sense} @{term:def:invariant_coinvariant_lattices/invariant-lattice}
$$
\widehat S=(r,a,\delta)
=\qty{10+k-(g-1),\ 10-k-(g-1),\ \delta}
$$
and an @{term:def:ample-line-bundle} rational class $L\in\widehat S_\QQ$. Their [base]{.other-sense} is the
double of a Symington polygon $P$ for an anticanonical quotient pair,
with symplectic class $[L]$. For the Halphen and Enriques cases
$\widehat S=(10,10,1)$ and $(10,10,0)$, respectively, the equator is a
smooth integral affine circle and each hemisphere has twelve $I_1$
singularities. In the Halphen case the boundary identification is the
identity. In the Enriques case it is a half-twist; the resulting
@{term:def:endomorphism-monoid/involution} is @{term:def:free-group-action/free} and its quotient [base]{.other-sense} is $\mathbb{RP}^2$.

The half-twist has an algebraic counterpart. Let $Y$ be an index-two
Halphen surface with multiple @{term:def:base-scheme/fiber} $2D$, and put
$a=\OO_D(D)\in\Pic^0(D)[2]$. This is nontrivial. Glue two copies of
$Y$ along $D$ by translation by $a$. Exchanging the two components then
acts on their common [elliptic]{.other-sense} curve by the fixed-point-free translation
$t_a$. The normal bundles satisfy
$$
\OO_D(D)\otimes t_a^*\OO_D(D)\cong\OO_D,
$$
so the glued surface is $d$-semistable. In the smoothing construction
of [@AE22, Lemma 7.1], the invariant numerical @{term:def:lattice/lattice} before imposing
the @{term:def:period-map/period} is $E_8(2)\oplus\langle v,d\rangle$, with
$v^2=-2$, $d^2=0$, $(v,d)=1$. The @{term:def:period-map/period} sends both $v$ and $d$ to $a$,
so its @{term:def:kernel-cokernel} on this summand is
$$
\langle v+d,2d\rangle\cong U(2).
$$
The invariant Picard @{term:def:lattice/lattice} of a generic smoothing is therefore
$E_8(2)\oplus U(2)$, and the @{term:def:free-group-action/free} @{term:def:endomorphism-monoid/involution} extends to that smoothing.
On the integral affine [base]{.other-sense}, an [even]{.other-sense} equatorial @{term:def:lattice/lattice} [length]{.other-sense} permits
the half-twist to preserve the marking; replacing $L$ by $2L$ achieves
this condition [@AE22, §8E].

::: {.question #qst:mirror-comparisons title="Comparing mirror constructions"}

Research: [research#885](https://github.com/dzackgarza/research/issues/885).

How does the lattice-polarized K3 [mirror]{.other-sense} construction above compare with
SYZ [dual]{.other-sense} [torus]{.other-sense} fibrations, homological [mirror]{.other-sense} symmetry, Batyrev's toric
hypersurface construction, and Landau–Ginzburg [mirrors]{.other-sense}? In explicit toric
examples, beginning with $\PP^2$, what is the @{term:not:hyperbolic-polytope-setting/mirror} space and what
superpotential or categorical @{term:def:equivalence-of-objects} forms part of the answer?
:::

## Marked-root structures for the Coble locus

::: {.question #qst:equivariant_triangulation title="Triangulation equivariant for the full stabilizer of the cusp data"}

Research: [research#655](https://github.com/dzackgarza/research/issues/655).

Fix the polarized moduli functor and the @{term:def:group/group} $\Gamma\leq\Orth^+(T)$ used for its @{term:def:period-map/period} problem. A geometric assertion uses its universal @{term:def:transport-and-monodromy/monodromy-group}; replacing that @{term:def:group/group} by an @{term:def:hsd-arithmetic-subgroup/arithmetic} candidate requires the [comparison]{.other-sense} in @prob:group-identification. For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $e\in T$, put
$$
L_e=e^\perp/\ZZ e,\qquad
G_e=\operatorname{im}\qty{\operatorname{Stab}_\Gamma(e)\to\Orth(L_e)}.
$$
The @{term:def:numerical-polarization/polarization} and level conditions are already part of $\Gamma$. Fix the integral monodromy invariant $\lambda\in L_e$ and the additional @{term:def:coble-marked-root/marked-root} $r\in L_e$, with $\lambda\cdot r=0$, and define the full @{term:def:group-orbit/stabilizer} of these marked cusp data by
$$
G_{e,\lambda,r}=\{g\in G_e:g\lambda=\lambda,\ gr=r\}.
$$
These are vector @{term:def:group-orbit/stabilizers}. If a moduli problem forgets either sign or retains only a ray, state and compare its larger setwise @{term:def:group-orbit/stabilizer} explicitly.

For the Coble integral-affine model $B$ sought in @qst:ias-sterk-symmetry-realization, construct the action
$$
G_{e,\lambda,r}\longrightarrow
\operatorname{Aut}_{\mathrm{IA}}(B,R_{\mathrm{IA}},\mathcal G_r),
$$
where $R_{\mathrm{IA}}$ is the full divisor of @def:integral-affine-divisor and $\mathcal G_r$ is the support of the local-system-valued cycle in @def:coble-integral-affine-tuple, with its integer vector coefficients. The action must preserve the component line bundles, singularity charts and cycle coefficients, and transport its quotient marking and selected @{term:def:coble-integral-affine-tuple/full-lift} compatibly with the prescribed @{term:def:lattice/lattice} action. At a collision, use the specified regularization and its cycle transport. Prove that the resulting action agrees with the full @{term:def:group-orbit/stabilizer} action under the [mirror]{.other-sense} and specialization [comparisons]{.other-sense}. Determine its @{term:def:kernel-cokernel} and whether its @{term:def:codomain-of-a-map/image} is finite.

For every model in the stated Coble family, construct a unimodular triangulation invariant under this full action after the allowed integral dilation, finite @{term:def:base-scheme/base-change} and compatible refinements. Require $\mathcal G_r$ and the weighted divisor graph to be subcomplexes; retain the component line bundles and describe the action and triangulation at every singular vertex, including nonsimple singularities. Prove the hypotheses of the particular Kulikov/divisor-model realization theorem used in @qst:ias-model-correspondence.

An action preserving a finite triangulation permutes its finitely many vertices; an integral-affine automorphism in the @{term:def:kernel-cokernel} fixes each [regular]{.other-sense} triangle pointwise, hence fixes $B$ by continuity. Thus such an action has finite @{term:def:codomain-of-a-map/image}. If the proposed @{term:def:group-orbit/stabilizer} action has infinite @{term:def:codomain-of-a-map/image}, identify the obstruction and determine the appropriate model or precise equivariant replacement; restricting to an arbitrary finite subgroup does not answer this question.
:::
