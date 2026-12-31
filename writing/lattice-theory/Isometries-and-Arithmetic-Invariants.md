# Isometries and arithmetic invariants {#sec-isometry}

## Isometries and automorphism groups {#sec-isometry-groups}

::: {.definition #def:lattice-isometries title="Isometries and the orthogonal group" defines="orthogonal group; orthogonal groups; orthogonal; initial-orthogonal|Orthogonal; initial-orthogonal-groups|Orthogonal groups"}
Let $\mathbf{Lat}_R^{\simeq}$ be the @{term:def:core/core} of the category of $R$-lattices.
Its @{term:def:cells/morphisms} are isometries.
For @{term:def:lattice/lattices} $L$ and $M$,
$$
\operatorname{Iso}(L,M)
=\Hom_{\mathbf{Lat}_R^{\simeq}}(L,M),
\qquad
O(L)=\Aut(L).
$$
For a @{term:def:form-axioms/symmetric} @{term:def:lattice/lattice} $L$, $O(L)$ is its @{term:def:lattice-isometries}.
:::

When nonempty, $\operatorname{Iso}(L,M)$ is an $(O(M),O(L))$-bitorsor: $O(M)$ acts on the left by postcomposition and $O(L)$ acts on the right by precomposition.

::: {.definition #def:discriminant-rep title="Bilinear and quadratic discriminant representations" defines="$\bar\varphi$; bilinear discriminant representation; rho-l|$\rho_L$; widetilde-orth-l|$\widetilde\Orth(L)$; i-l|$I_L$; quadratic discriminant representation; rho-l-q|$\rho_{L,q}$; j-q|$j_q$; i-l-q|$I_{L,q}$; discriminant-representation|discriminant representation; discriminant kernel; discriminant representations; representation"}

Let $L\in\mathbf{Lat}_{\bZ}^{\mathrm{nd}}$ and $\varphi\in\Orth(L)$.
Scalar extension gives $\varphi_\QQ\in\Orth(L_\QQ)$.
Since $\varphi_\QQ$ @{term:def:group-orbit/preserves} $L^\#$, it induces
$$
\bar{\varphi}\colon A_L\isoto A_L,
\qquad
\bar{\varphi}([x])=[\varphi_\QQ(x)].
$$
The @{term:def:discriminant-rep/bilinear-discriminant-representation} is $\rho_L\colon\Orth(L)\too\Orth(A_L)$, $\varphi\longmapsto\bar{\varphi}$.
Define the @{term:def:discriminant-rep/discriminant-kernel} $\widetilde\Orth(L)$ by the @{term:def:pullback-square}

\begin{tikzcd}
\widetilde\Orth(L) \arrow[r] \arrow[d] & \Orth(L) \arrow[d,"\rho_L"] \\
1 \arrow[r] & \Orth(A_L).
\end{tikzcd}

Let $I_L\injects\Orth(A_L)$ be the @{term:def:abelian-category/image} @{term:def:subobject-relation}.
Then
$$
1
\too
\widetilde\Orth(L)
\too
\Orth(L)
\xrightarrow{\rho_L}
I_L
\too
1
$$
is @{term:def:exact-pair/exact}.

If $L$ is @{term:def:even-lattice/even}, $\bar{\varphi}$ @{term:def:group-orbit/preserves} $A_{L,q}$ and defines $\rho_{L,q}\colon\Orth(L)\too\Orth(A_{L,q})$.
The forgetful monomorphism $j_q\colon\Orth(A_{L,q})\injects\Orth(A_L)$ satisfies $\rho_L=j_q\circ\rho_{L,q}$.
Let $I_{L,q}\injects\Orth(A_{L,q})$ be the @{term:def:abelian-category/image} @{term:def:subobject-relation}.
Since $j_q$ is monic,
$$
1
\too
\widetilde\Orth(L)
\too
\Orth(L)
\xrightarrow{\rho_{L,q}}
I_{L,q}
\too
1
$$
is @{term:def:exact-pair/exact}.
:::

::: {.convention #conv:stable-subgroup title="Stable subgroups" defines="stable subgroup; widetilde-g|$\widetilde G$; stable subgroups; stable; initial-stable|Stable; discriminant kernel"}

For a subgroup $G\le\Orth(L)$, define @{term:conv:stable-subgroup/widetilde-g} by the @{term:def:pullback-square}

\begin{tikzcd}
\widetilde G \arrow[r] \arrow[d] \arrow[dr,phantom,very near start,"\lrcorner"] & G \arrow[d] \\
\widetilde\Orth(L) \arrow[r] & \Orth(L).
\end{tikzcd}

:::

::: {.proposition #prop:lattice-morphisms-monic title="Lattice morphisms are monomorphisms"}

Every @{term:def:cells/morphism} $f\colon L\to M$ of $\mathbf{Lat}_R^{\mathrm{nd}}$ has underlying monomorphism $U f\colon U L\injects U M$ in $R\text{-}\mathbf{Mod}$.
For fixed $L,M\in\mathbf{Lat}_R^{\mathrm{nd}}$, the forgetful functions
$$
j_{L,M}\colon\operatorname{PrimEmb}(L,M)\injects\Hom_{\mathbf{Lat}_R}(L,M),
\qquad
U_{L,M}\colon\Hom_{\mathbf{Lat}_R}(L,M)\injects\Hom_{R\text{-}\mathbf{Mod}}(U L,U M)
$$
are monomorphisms in $\mathbf{Set}$.
:::

::: {.proof proves="prop:lattice-morphisms-monic"}
For a @{term:def:cells/morphism} $f\colon L\to M$ in $\mathbf{Lat}_R^{\mathrm{nd}}$, applying $U\colon\mathbf{Lat}_R\too R\text{-}\mathbf{Mod}$ gives the @{term:def:kernel-cokernel} sequence
$$
0\too\ker(Uf)\too U L\xrightarrow{Uf}U M.
$$
If $x\in\ker(Uf)$, then $b_L(x,y)=b_M(fx,fy)=0$ for every $y\in L$.
Hence the @{term:def:kernel-cokernel} monomorphism induces the unique @{term:def:cells/morphism} $k_f\colon\ker(Uf)\too\radic(L)$ with $\rho_L\circ k_f=\ker(Uf)\injects U L$.
For $L\in\mathbf{Lat}_R^{\mathrm{nd}}$, $\radic(L)=0$; hence $\ker(Uf)=0$ and $Uf$ is monic.
Faithfulness of the forgetful functor gives the monomorphism $U_{L,M}$, while $j_{L,M}$ is the defining inclusion of the primitive-embedding @{term:def:subobject-relation}.
:::

::: {.definition #def:saturation title="Saturation" defines="saturation; saturated; sat-l-iota|$\Sat_L(\iota)$; saturations|saturations; primitive; primitive vector; primitive sublattice; initial-primitive|Primitive; primitive sublattices; primitive vectors; initial-saturation|Saturation"}

Let $\iota\colon S\injects L$ be a @{term:def:cells/morphism} of @{term:def:lattice/lattices}, let
$\iota_\QQ\colon S_\QQ\injects L_\QQ$ be its @{term:def:module-base-change/base-change} along $\ZZ\to\QQ$, and let
$j_L\colon L\to L_\QQ$ be the [canonical]{.other-sense} map.
The @{term:def:saturation} of $\iota$ is the @{term:def:pullback-square} in $\ZZ\text{-}\mathbf{Mod}$

\begin{tikzcd}
\Sat_L(\iota) \arrow[r] \arrow[d] & S_\QQ \arrow[d,"\iota_\QQ"] \\
L \arrow[r,"j_L"'] & L_\QQ
\end{tikzcd}

The maps $S\to S_\QQ$ and $\iota\colon S\to L$ induce a [canonical]{.other-sense} @{term:def:cells/morphism}
$S\to\Sat_L(\iota)$.
The embedding $\iota$ is @{term:def:saturation/saturated} when this @{term:def:cells/morphism} is an @{term:def:isomorphism-of-objects/isomorphism}.

For integral @{term:def:lattice/lattices} this condition says that $L/\iota S$ is @{term:def:torsion-free-module/torsion-free}.
Indeed, a class in this quotient is @{term:def:torsion-module/torsion} exactly when a nonzero integer multiple of a representative belongs to $\iota S$, or equivalently when the representative belongs to $L\cap\iota_\QQ S_\QQ$ in $L_\QQ$.
We call $\iota S$ a @{term:def:saturation/primitive-sublattice} in this case. A @{term:def:saturation/primitive-vector} is a nonzero $v\in L$ for which $\ZZ v$ is @{term:def:saturation/primitive}. These definitions apply also when the restricted form vanishes.
:::

::: {.definition #def:primitive-embedding title="Primitive embeddings" defines="primitive embedding; prim-emb-l-m|$\operatorname{PrimEmb}(L,M)$; primitive embedding; primitive|primitive; primitive-embeddings|primitive embeddings; initial-primitive-embeddings|Primitive embeddings; initial-primitive-embedding|Primitive embedding"}

A @{term:def:cells/morphism} $f\colon L\to M$ of $\mathbf{Lat}_R^{\mathrm{nd}}$ is a @{term:def:primitive-embedding/primitive-embedding} when the @{term:def:kernel-cokernel/cokernel} sequence of $U(f)$ in $R\text{-}\mathbf{Mod}$
$$
0
\too
U L
\xrightarrow{U f}
U M
\too
Q_f
\too
0
$$
in $R\text{-}\mathbf{Mod}$ has @{term:def:torsion-free-module/torsion-free} $Q_f$.
Write $\operatorname{PrimEmb}(L,M)$ for the set of @{term:def:cells/morphisms} satisfying this condition.
A @{term:def:subobject-relation} of $M$ (@def:subobject-relation) is @{term:def:primitive-embedding/primitive} when any representing monomorphism has this property.

Identities are @{term:def:primitive-embedding/primitive}, and primitivity is @{term:def:closed-under-composition/closed-under-composition}.
For @{term:def:primitive-embedding/primitive} $f\colon L\to M$ and $g\colon M\to P$, the [canonical]{.other-sense} @{term:def:kernel-cokernel/cokernel} maps fit into the @{term:def:exact-pair/short-exact-sequence}
$$
0\too Q_f\too Q_{gf}\too Q_g\too0.
$$
Since $Q_f$ and $Q_g$ are @{term:def:torsion-free-module/torsion-free}, so is $Q_{gf}$.
Hence the @{term:def:primitive-embedding/primitive-embeddings} form a subcategory of $\mathbf{Lat}_R$ with the same objects.
:::

::: {.example #ex:primitive-and-scaled title="Primitive and nonprimitive embeddings"}
Let $U$ be the @{term:def:hyperbolic-plane} of @def:hyperbolic-plane on $e,f$, let $\langle1\rangle$ be the @{term:def:rank-of-free-module/rank} one @{term:def:lattice/lattice} on $w$ with $b(w,w)=1$, and let $M=U\perp\langle1\rangle$.
Define
$$
\iota\colon U\too M,
\qquad
\iota(e)=e,
\qquad
\iota(f)=f.
$$
This is a @{term:def:cells/morphism} of $\mathbf{Lat}_{\bZ}$ with @{term:def:kernel-cokernel/cokernel} sequence
$$
0\too U\xrightarrow{\iota}M\too\bZ w\too0.
$$
Hence $\iota$ is @{term:def:saturation/primitive}.
Define
$$
\jmath\colon U(4)\too M,
\qquad
\jmath(e)=2e,
\qquad
\jmath(f)=2f.
$$
Since $\jmath^*\beta_M=4\beta_U$, this is a @{term:def:cells/morphism} $U(4)\to M$ in $\mathbf{Lat}_{\bZ}$.
Its @{term:def:kernel-cokernel/cokernel} sequence is
$$
0\too U(4)\xrightarrow{\jmath}M\too \bZ w\oplus(\bZ/2\bZ)^2\too0,
$$
so $Q_{\jmath}$ has nonzero $2$-torsion and $\jmath\notin\operatorname{PrimEmb}(U(4),M)$.
:::

## Index

::: {.definition #def:index title="Index of a subgroup" defines="index; g-h|$[G:H]$; initial-index|Index"}
For a subgroup $H\le G$, the @{term:def:index} $[G:H]$ is the cardinality of the set of left cosets $G/H$.
If $G$ is finite, $[G:H]=\cardinality{G}/\cardinality{H}$.
:::

## Stabilizer generators

::: {.lemma #lem:schreier-stabilizer title="Schreier generators for the stabilizer of a point"}

Let a @{term:def:group/group} $G$ act on a set $\Sigma$, let $S\subseteq G$ satisfy $G=\generators{S}$ and $S^{-1}=S$, let $\alpha\in\Sigma$, and for each $\beta$ in the @{term:def:group-orbit/orbit} $G\alpha$ choose $t_\beta\in G$ with $t_\beta\alpha=\beta$ and $t_\alpha=\id$.
Then
$$ \Stab_G(\alpha)=\generators{t_{s\beta}^{-1}\,s\,t_\beta\st s\in S,\ \beta\in G\alpha}. $$
:::

::: {.proof proves="lem:schreier-stabilizer"}

Each $t_{s\beta}^{-1}st_\beta$ carries $\alpha$ to $t_{s\beta}^{-1}(s\beta)=\alpha$, so the right-hand @{term:def:group/group} lies in $\Stab_G(\alpha)$.

Conversely let $g\in\Stab_G(\alpha)$.
Since $S^{-1}=S$ and $G=\generators{S}$, write $g$ as a word in the letters of $S$ and write it in decreasing @{term:def:index} order,
$$ g=s_r\,s_{r-1}\cdots s_1,\qquad s_i\in S; $$
put $g_0\definedas\id$, $g_i\definedas s_i g_{i-1}=s_i\,s_{i-1}\cdots s_1$ and $\beta_i\definedas g_i\alpha$, so that each $g_i$ is an initial segment of the word for $g$ read from the right.
Then
$$ s_i\beta_{i-1}=s_i\,g_{i-1}\alpha=g_i\alpha=\beta_i=t_{\beta_i}\alpha, $$
so $k_i\definedas t_{\beta_i}^{-1}s_it_{\beta_{i-1}}$ is one of the displayed elements.
The product taken in decreasing [index]{.other-sense} order telescopes,
$$ k_r\,k_{r-1}\cdots k_1=\qty(t_{\beta_r}^{-1}s_rt_{\beta_{r-1}})\qty(t_{\beta_{r-1}}^{-1}s_{r-1}t_{\beta_{r-2}})\cdots\qty(t_{\beta_1}^{-1}s_1t_{\beta_0})=t_{\beta_r}^{-1}\,s_r s_{r-1}\cdots s_1\,t_{\beta_0}=t_{\beta_r}^{-1}\,g\,t_{\beta_0}, $$
and $\beta_r=g\alpha=\alpha$ because $g\in\Stab_G(\alpha)$, so $t_{\beta_r}=t_\alpha=\id$ and $t_{\beta_0}=t_\alpha=\id$; hence $k_r\cdots k_1=g$.
So $g$ lies in the displayed subgroup.
:::

## Adjoints, similarities and the index of an embedding {#sec-adjoint-similarity}

::: {.definition #def:adjoint-morphism title="The adjoint of a module morphism" defines="$f^\vee$; adjoint; f-star|$f^*$; adjoints|adjoints"}

Let $(M,b_M),(N,b_N)\in\mathcal B_{R,W}$ and let $f\in\Hom_{R\text{-}\mathbf{Mod}}(M,N)$.
Write
$$
f^\vee\definedas\Hom_{R\text{-}\mathbf{Mod}}(f,W)\colon
\Hom_{R\text{-}\mathbf{Mod}}(N,W)\too\Hom_{R\text{-}\mathbf{Mod}}(M,W).
$$
An @{term:def:adjoint-morphism/adjoint} of $f$ is a @{term:def:cells/morphism} $f^*\in\Hom_{R\text{-}\mathbf{Mod}}(N,M)$ making the square

\begin{tikzcd}
N \arrow[r,"f^*"] \arrow[d,"b_N^\sharp"'] & M \arrow[d,"b_M^\sharp"] \\
\Hom_{R\text{-}\mathbf{Mod}}(N,W) \arrow[r,"f^\vee"'] & \Hom_{R\text{-}\mathbf{Mod}}(M,W)
\end{tikzcd}

commute.
If $b_M$ is @{term:def:polarization/nondegenerate}, such an @{term:def:adjoint-morphism/adjoint} is unique when it exists.
If $b_M$ is @{term:def:polarization/perfect}, it exists and equals $(b_M^\sharp)^{-1}\circ f^\vee\circ b_N^\sharp$.
:::

::: {.proposition #prop:adjoint-matrix title="The adjoint in coordinates"}

Let $(M,b_M),(N,b_N)\in\mathcal B_{R,R}$ have finite @{term:def:free-module/free} underlying $R$-modules.
Choose ordered @{term:def:based-module/bases} $B_M,B_N$ and write
$$
G_M\definedas[b_M]_{B_M},\qquad G_N\definedas[b_N]_{B_N},\qquad
A\definedas[f]_{B_N\leftarrow B_M}.
$$
If $b_M$ is @{term:def:polarization/perfect}, then $[f^*]_{B_M\leftarrow B_N}=(G_M^{\mathsf T})^{-1}A^{\mathsf T}G_N^{\mathsf T}$. For @{term:def:form-axioms/symmetric-forms} this is $G_M^{-1}A^{\mathsf T}G_N$.
When $M=N$, $B_M=B_N=B$, and $f\in\operatorname{End}_{R\text{-}\mathbf{Mod}}(M)$, one has $f\in O(M)$ exactly when $A\in\GL_n(R)$ and $A^{\mathsf T}G_MA=G_M$. If $b_M$ is @{term:def:polarization/perfect}, the matrix equation alone implies invertibility, with $A^{-1}=G_M^{-1}A^{\mathsf T}G_M$.
:::

::: {.proof proves="prop:adjoint-matrix"}

Let $x\in M$ and $y\in N$ have coordinate columns $u,v$, and let $B$ be the matrix of $f^*$. By @def:polarization, $b_M^\sharp(x)=b_M(x,-)$, so its matrix in the @{term:def:metric-dual/dual} @{term:def:based-module} is $G_M^{\mathsf T}$. The square in @def:adjoint-morphism is therefore
$$
G_M^{\mathsf T}B=A^{\mathsf T}G_N^{\mathsf T}.
$$
Equivalently, $b_M(f^*y,x)=b_N(y,fx)$. Perfectness makes $G_M^{\mathsf T}$ @{term:def:equivalence-of-categories/invertible} and gives the stated formula.

An @{term:def:equivalence-of-categories/invertible} $f$ @{term:def:form-categories/preserves} the form exactly when $(Au)^{\mathsf T}G_M(Av)=u^{\mathsf T}G_Mv$ for all $u,v$, which is $A^{\mathsf T}G_MA=G_M$. If $G_M$ is @{term:def:equivalence-of-categories/invertible}, this equation gives $(G_M^{-1}A^{\mathsf T}G_M)A=I$. Taking determinants shows that $\det A$ is a unit, so $A$ is [invertible]{.other-sense} and its inverse is the displayed left inverse.
:::

::: {.definition #def:similarity title="Similarity morphisms" defines="$\operatorname{Sim}_\lambda(M,N)$; similarity-morphism-of-multiplier-lambda|similarity morphism of multiplier $\lambda$"}

For $(M,b_M),(N,b_N)\in\mathcal B_{R,W}$ and $\lambda\in R$, define
$$
\operatorname{Sim}_\lambda(M,N)
\definedas
\Hom_{\mathcal B_{R,W}}\qty{M(\lambda),N},
$$
where $M(\lambda)$ is the @{term:def:form-twist} of @def:form-twist.
An element of this Hom-set is a @{term:def:similarity/similarity-morphism-of-multiplier-lambda}. For $W=R$, finite @{term:def:free-module/free} $M,N$, and chosen @{term:def:based-module/bases} $B_M,B_N$, a @{term:def:cells/morphism} $f\in\operatorname{Sim}_\lambda(M,N)$ with matrix $A=[f]_{B_N\leftarrow B_M}$ satisfies $A^{\mathsf T}G_NA=\lambda G_M$.
If $M$ and $N$ have equal @{term:def:rank-of-free-module/rank} $n$, then $\det(A)^2\det(G_N)=\lambda^n\det(G_M)$.
:::

::: {.proposition #prop:embedding-index title="The index of an embedding"}

Let $f\colon L\to M$ be a @{term:def:cells/morphism} of $\mathbf{Lat}_{\bZ}$ with @{term:def:injective-map/injective} underlying module map, between @{term:def:lattice/lattices} of the same @{term:def:rank-of-free-module/rank} $n$.
Then its @{term:def:kernel-cokernel/cokernel} sequence
$$
0\too L\xrightarrow{f}M\too Q_f\too0
$$
has a @{term:def:module-subcategories} @{term:def:torsion-module/torsion} $\bZ$-module $Q_f$.
Its cardinality is the @{term:def:index} $[M:f(L)]$ of @def:index, and $\det(b_L)=[M:f(L)]^{2}\det(b_M)$.
Choose ordered @{term:def:based-module/bases} $B_L,B_M$ and write $G_L=[b_L]_{B_L}$, $G_M=[b_M]_{B_M}$, and $A=[f]_{B_M\leftarrow B_L}$.
Then $G_L=A^{\mathsf T}G_MA$ and $\abs{\det A}=[M:f(L)]$.
@{term:def:index/initial-index} $1$ holds exactly for the isometries.
:::

::: {.proof proves="prop:embedding-index"}

$Q_f$ is @{term:def:module-subcategories} because $M$ is, and @{term:def:torsion-module/torsion} because $f$ is @{term:def:injective-map/injective} with $L,M$ of equal @{term:def:rank-of-free-module/rank}, so $\rank Q_f=0$ over the [domain]{.other-sense} $\bZ$.

The identity $G_L=A^{\mathsf T}G_MA$ is the coordinate form of $b_M(fx,fy)=b_L(x,y)$, the condition for $f$ to be a @{term:def:cells/morphism} of $\mathbf{Lat}_\bZ$.
Then $\det G_L=\det(A)^{2}\det G_M$, and by @def:determinant-class $\det b_L$ and $\det b_M$ are the classes of these determinants up to squares of units, so $\det(b_L)=\det(b_M)[M:f(L)]^{2}$ once $\abs{\det A}=[M:f(L)]$ is known.
That last equality is the @{term:def:index} formula for a map of @{term:def:free-module/free} $\bZ$-modules of equal @{term:def:rank-of-free-module/rank}: $Q_f\cong\bZ^{n}/A\bZ^{n}$, of order $\abs{\det A}$.

@{term:def:index/initial-index} $1$ is $\abs{\det A}=1$, that is $A\in\GL_n(\bZ)$, that is $A$ @{term:def:equivalence-of-categories/invertible} over $\bZ$; and $G_L=A^{\mathsf T}G_MA$ with $A$ @{term:def:equivalence-of-categories/invertible} is exactly the condition that $f$ be an isometry $L\to M$.
:::

## Matrix realizations

::: {.proposition #prop:matrix-realizations title="Matrix realizations of isometry and automorphism groups"}
Let $L\in\mathbf{Lat}_R$ with $U(L)$ @{term:def:free-module/free} of @{term:def:rank-of-free-module/rank} $n$.
Choose an ordered @{term:def:based-module} $B_L$, let $c_{B_L}\colon U(L)\isoto R^n$ be the coordinate @{term:def:isomorphism-of-objects/isomorphism}, and write $G_L=[b_L]_{B_L}$.
Conjugation by $c_{B_L}$ gives
$$
O(L)\isoto\theset{A\in\operatorname{GL}_n(R)\st A^{\mathsf T}G_LA=G_L}.
$$
Changing the @{term:def:based-module} conjugates this subgroup.
For a @{term:def:module-subcategories} @{term:def:torsion-module/torsion} $\bZ$-module $A$, choose an invariant-factor decomposition $A\isoto\bigoplus_{i=1}^r\bZ/d_i\bZ$.
An element of $\operatorname{End}_{\bZ\text{-}\mathbf{Mod}}(A)$ is [represented]{.other-sense} by a matrix $(a_{ij})$ whose entry $a_{ij}$ represents a @{term:def:cells/morphism} $\bZ/d_j\bZ\to\bZ/d_i\bZ$, equivalently $d_j a_{ij}=0$ in $\bZ/d_i\bZ$; the automorphisms are the units of this endomorphism ring.
In the homocyclic case this gives
$$
\Aut\qty{(\bZ/d\bZ)^n}
\cong\GL_n(\bZ/d\bZ).
$$
:::

::: {.proof proves="prop:matrix-realizations"}

Conjugation by the coordinate @{term:def:isomorphism-of-objects/isomorphism} is an @{term:def:isomorphism-of-objects/isomorphism} of @{term:def:group/groups}, and it carries $f$ to a matrix $A$; $f$ @{term:def:group-orbit/preserves} $b_L$ exactly when $A^{\mathsf T}G_LA=G_L$ by @prop:adjoint-matrix, and $f$ @{term:def:equivalence-of-categories/invertible} exactly when $A\in\GL_n(R)$.
Changing the @{term:def:based-module} replaces $G_L$ by $P^{\mathsf T}G_LP$ for $P$ the change-of-basis matrix, by @prop:gram-congruence, so the subgroup is carried to a conjugate one.

For the endomorphism ring, $\Hom_\bZ(\bZ/d_j\bZ,\bZ/d_i\bZ)\cong\{a\in\bZ/d_i\bZ:d_ja=0\}$ with the @{term:def:cells/morphism} determined by the @{term:def:codomain-of-a-map/image} of $1$, which must be killed by $d_j$; that is the condition $d_j a_{ij}=0$ in $\bZ/d_i\bZ$, and composition is matrix multiplication under it.
The automorphisms of a finite module are the units of its endomorphism ring, and for a product of copies of one $\bZ/d\bZ$ the endomorphism ring is $M_n(\bZ/d\bZ)$, whose units are by definition $\GL_n(\bZ/d\bZ)$.
:::

## Isometries of a degenerate form {#sec-degenerate-isometries}

::: {.proposition #prop:orthogonal-group-degenerate title="The orthogonal group of a degenerate form"}

Let $R$ be a Dedekind [domain]{.other-sense} and let $b$ be a @{term:def:form-axioms/symmetric} $R$-valued bilinear form on a @{term:def:finitely-generated-projective-module} $R$-module $M$.
Choose a section $s_M\colon M^{\mathrm{nd}}\to M$ of the @{term:def:kernel-cokernel/cokernel} $q_M\colon M\to M^{\mathrm{nd}}$ from @thm:radical-splits, and identify $M$ through the isometry $\rho_M\perp s_M\colon\radic(M)\perp M^{\mathrm{nd}}\isoto M$.
Every isometry @{term:def:group-orbit/preserves} $\radic(M)$, so in this decomposition it has the unique block form
$$
\begin{pmatrix}a&\varphi\\0&d\end{pmatrix},
\qquad
a\in\Aut_{R\text{-}\mathbf{Mod}}(\radic(M)),\quad
\varphi\in\Hom_{R\text{-}\mathbf{Mod}}\qty{M^{\mathrm{nd}},\radic(M)},\quad
d\in\Orth(M^{\mathrm{nd}}).
$$
Conversely every such block matrix is an isometry because all pairings involving $\radic(M)$ vanish.
Hence
$$
\Orth(M)\isoto\Hom_{R\text{-}\mathbf{Mod}}\qty{M^{\mathrm{nd}},\radic(M)}
\rtimes\qty{\Aut_{R\text{-}\mathbf{Mod}}(\radic(M))\times\Orth(M^{\mathrm{nd}})}.
$$
The subgroup fixing $\radic(M)$ pointwise is the @{term:def:codomain-of-a-map/inverse-image} of $\{\id_{\radic(M)}\}\times\Orth(M^{\mathrm{nd}})$ under the projection to $\Aut_{R\text{-}\mathbf{Mod}}(\radic(M))\times\Orth(M^{\mathrm{nd}})$.
:::

::: {.proof proves="prop:orthogonal-group-degenerate"}

$M^{\mathrm{nd}}$ is the @{term:def:kernel-cokernel/cokernel} of the @{term:def:two-witnesses} and $s_M$ a section of it, by @def:nondegenerate-reduction and @thm:radical-splits; that $\rho_M\perp s_M$ is an isometry is the vanishing of every pairing involving $\radic(M)$ in @def:polarization.

An isometry $g$ @{term:def:group-orbit/preserves} the @{term:def:two-witnesses}: if $x\in\radic(M)$ then $b(gx,y)=b(x,g^{-1}y)=0$ for all $y$, so $gx\in\radic(M)$.
In the decomposition its matrix is therefore block upper triangular with entries $a=g|_{\radic(M)}$, $d$ the induced map on $M^{\mathrm{nd}}$ and $\varphi$ the remaining block, and $a$ is @{term:def:equivalence-of-categories/invertible} because $g$ is.

Conversely a block $\begin{pmatrix}a&\varphi\\0&d\end{pmatrix}$ with $a,d$ @{term:def:equivalence-of-categories/invertible} @{term:def:form-categories/preserves} the form: on a pair of vectors in $\radic(M)\perp M^{\mathrm{nd}}$ the cross terms vanish and the @{term:def:two-witnesses} component is @{term:def:orthogonal-complement/isotropic}, so only $d$ is tested, and $d\in\Orth(M^{\mathrm{nd}})$ is the hypothesis.
The multiplication law of block upper triangular matrices is $(\varphi,a,d)(\varphi',a',d')=(a\varphi'+\varphi d',\,aa',\,dd')$, which exhibits the semidirect product with the normal subgroup of those with $a=\id$ and $d=\id$, isomorphic to $\Hom_R(M^{\mathrm{nd}},\radic(M))$ additively.

Fixing $\radic(M)$ pointwise is $a=\id$, and fixing it also as a set is what the block form already encodes; so the subgroup in question is the @{term:def:codomain-of-a-map/inverse-image} stated, which is $\Hom(M^{\mathrm{nd}},\radic(M))\rtimes\Orth(M^{\mathrm{nd}})$.
:::

## The genus

::: {.definition #def:genus title="Genus and class set" defines="genus groupoid; gen-l|$\operatorname{Gen}(L)$; class set; cl-l|$\Cl(L)$; class number; cl-l-2|$\cl(L)$; class-numbers|class numbers; initial-class-numbers|Class numbers"}

Let $R$ be the ring of integers of a global field $K$ (with a choice of places at infinity in the function-field case), and let $L\in\mathbf{Lat}_R^{\mathrm{nd}}$.
For a place $v$ corresponding to a nonzero prime $\mathfrak p_v$ of $R$, write $R_v=\widehat{R_{\mathfrak p_v}}$ for the completed local integer ring and $K_v$ for its fraction field.
The @{term:def:genus} $\operatorname{Gen}(L)\hookrightarrow\mathbf{Lat}_R^{\mathrm{nd},\simeq}$ is the full subgroupoid on @{term:def:lattice/lattices} $M$ satisfying
$$
M\otimes_R R_v\isoto L\otimes_R R_v
\quad\text{at every prime of }R,
\qquad
M\otimes_R K_v\isoto L\otimes_R K_v
\quad\text{at every remaining place of }K.
$$
The first @{term:def:isomorphism-of-objects/isomorphisms} are $R_v$-linear and preserve the pairing; the second are $K_v$-linear isometries. In particular, at a finite place of a number field the integral @{term:def:lattice/lattice}, not merely its rational span, is retained.
Its @{term:def:genus/class-set} and @{term:def:genus/class-number} are
$$
\begin{aligned}
\Cl(L)&\definedas\pi_0\operatorname{Gen}(L)
=\operatorname{Gen}(L)/{\cong},\\
\cl(L)&\definedas\cardinality{\Cl(L)}.
\end{aligned}
$$
:::

::: {.remark #rmk:integral-local-isometry-cannot-be-replaced-by-rational-local-isometry title="Integral local isometry cannot be replaced by rational local isometry"}
Over $\bZ$, let $L$ have @{term:def:rank-of-free-module/rank} $r>0$ and [nonsingular]{.other-sense} Gram matrix $B$. For $m>1$, the @{term:def:lattice/lattice} $mL$ has Gram matrix $m^2B$ in its scaled @{term:def:based-module}, so its determinant is $m^{2r}\det B$. It cannot lie in $\operatorname{Gen}(L)$: at a prime $p\mid m$, an integral local isometry changes the Gram determinant by the square of a $\bZ_p^\times$-unit, preserving its valuation, whereas the scaled determinant has valuation greater by $2r\operatorname{ord}_p(m)$. Nevertheless $mL$ and $L$ span the same rational space and hence have isometric fraction-field extensions at every place. Thus the fraction-field-only condition would give infinitely many different integral classes [even]{.other-sense} for a positive-definite @{term:def:lattice/lattice}.
:::
