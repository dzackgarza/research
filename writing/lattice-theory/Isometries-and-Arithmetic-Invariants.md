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
is @{term:def:exact-complex/exact}.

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

::: {.convention #conv:stable-subgroup title="Stable subgroups" defines="stable subgroup; widetilde-g|$\widetilde G$; stable subgroups; stable; initial-stable|Stable"}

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

::: {.proof}
For a @{term:def:cells/morphism} $f\colon L\to M$ in $\mathbf{Lat}_R^{\mathrm{nd}}$, applying $U\colon\mathbf{Lat}_R\too R\text{-}\mathbf{Mod}$ gives the @{term:def:kernel-cokernel} sequence
$$
0\too\ker(Uf)\too U L\xrightarrow{Uf}U M.
$$
If $x\in\ker(Uf)$, then $b_L(x,y)=b_M(fx,fy)=0$ for every $y\in L$.
Hence the @{term:def:kernel-cokernel} monomorphism induces the unique @{term:def:cells/morphism} $k_f\colon\ker(Uf)\too\radic(L)$ with $\rho_L\circ k_f=\ker(Uf)\injects U L$.
For $L\in\mathbf{Lat}_R^{\mathrm{nd}}$, $\radic(L)=0$; hence $\ker(Uf)=0$ and $Uf$ is monic.
Faithfulness of the forgetful functor gives the monomorphism $U_{L,M}$, while $j_{L,M}$ is the defining inclusion of the primitive-embedding @{term:def:subobject-relation}.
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
For @{term:def:primitive-embedding/primitive} $f\colon L\to M$ and $g\colon M\to P$, the [canonical]{.other-sense} @{term:def:kernel-cokernel/cokernel} maps fit into the @{term:def:exact-complex/short-exact-sequence}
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

::: {.proof}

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

::: {.proof}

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

::: {.proof}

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

::: {.proof}

$M^{\mathrm{nd}}$ is the @{term:def:kernel-cokernel/cokernel} of the @{term:def:two-witnesses} and $s_M$ a section of it, by @def:nondegenerate-reduction and @thm:radical-splits; that $\rho_M\perp s_M$ is an isometry is the vanishing of every pairing involving $\radic(M)$ in @def:polarization.

An isometry $g$ @{term:def:group-orbit/preserves} the @{term:def:two-witnesses}: if $x\in\radic(M)$ then $b(gx,y)=b(x,g^{-1}y)=0$ for all $y$, so $gx\in\radic(M)$.
In the decomposition its matrix is therefore block upper triangular with entries $a=g|_{\radic(M)}$, $d$ the induced map on $M^{\mathrm{nd}}$ and $\varphi$ the remaining block, and $a$ is @{term:def:equivalence-of-categories/invertible} because $g$ is.

Conversely a block $\begin{pmatrix}a&\varphi\\0&d\end{pmatrix}$ with $a,d$ @{term:def:equivalence-of-categories/invertible} @{term:def:form-categories/preserves} the form: on a pair of vectors in $\radic(M)\perp M^{\mathrm{nd}}$ the cross terms vanish and the @{term:def:two-witnesses} component is @{term:def:orthogonal-complement/isotropic}, so only $d$ is tested, and $d\in\Orth(M^{\mathrm{nd}})$ is the hypothesis.
The multiplication law of block upper triangular matrices is $(\varphi,a,d)(\varphi',a',d')=(a\varphi'+\varphi d',\,aa',\,dd')$, which exhibits the semidirect product with the normal subgroup of those with $a=\id$ and $d=\id$, isomorphic to $\Hom_R(M^{\mathrm{nd}},\radic(M))$ additively.

Fixing $\radic(M)$ pointwise is $a=\id$, and fixing it also as a set is what the block form already encodes; so the subgroup in question is the @{term:def:codomain-of-a-map/inverse-image} stated, which is $\Hom(M^{\mathrm{nd}},\radic(M))\rtimes\Orth(M^{\mathrm{nd}})$.
:::

## Index

::: {.definition #def:index title="Index of a subgroup" defines="index; g-h|$[G:H]$; initial-index|Index"}
For a subgroup $H\le G$, the @{term:def:index} $[G:H]$ is the cardinality of the set of left cosets $G/H$.
If $G$ is finite, $[G:H]=\cardinality{G}/\cardinality{H}$.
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


## Local integral Hermitian isometries {#sec-local-hermitian-isometries}

For the @{term:def:ring-with-involution/hermitian} version of @def:genus, the completions must be taken at the places of the specified fixed field. Let $K$ be a characteristic-zero nonarchimedean local field with integer ring $R$, [maximal]{.other-sense} ideal $\mathfrak p$, and residue cardinality $q$. Let $E/K$ be quadratic étale with its nontrivial $K$-involution $\sigma$, and let $B$ be the [maximal]{.other-sense} order of $E$. Write $I$ for the [maximal]{.other-sense} ideal if $E$ is a field, and $I=\mathfrak p B$ if $E=K\times K$. In the latter case $\sigma$ exchanges the factors; neither individual factor with the identity @{term:def:endomorphism-monoid/involution} models this @{term:def:ring-with-involution/hermitian} problem. Put $P^*=\sigma(P)^{\mathsf T}$ and use the conjugate-linear-first convention, so the transporter from a Gram matrix $H$ to a Gram matrix $G$ satisfies $P^*GP=H$. For the linear-first convention conjugate both Gram matrices. In every quotient $B/I^k$ the @{term:def:endomorphism-monoid/involution} is induced by the actual $\sigma$, [even]{.other-sense} when its action on $B/I$ is trivial.

The local @{term:def:lattice/lattice} @{term:def:based-module/bases} used below are @{term:def:based-module/bases} of the completed @{term:def:lattice/lattice}, including its fractional-ideal coefficients, not merely @{term:def:based-module/bases} of its scalar extension to $E$.

### An unweighted finite precision criterion

The correction method below is the @{term:def:ring-with-involution/hermitian} version of the linear Gram-error correction used for quadratic forms by Simon Brandhorst and Davide Cesare Veniani, [*Hensel lifting algorithms for quadratic forms*, §4, Algorithm 1 and its proof](https://arxiv.org/pdf/2303.11981v2#page=13). Their result concerns @{term:def:form-axioms/symmetric-forms} over the $p$-adic integers; the relative trace-one factor and the precision bound below are the corresponding @{term:def:ring-with-involution/hermitian} argument.

::: {.proposition #prop:hermitian-unweighted-lift title="Finite precision criterion for an integral Hermitian transporter"}
Let $G,H$ be [nonsingular]{.other-sense} integral @{term:def:ring-with-involution/hermitian} Gram matrices of equal @{term:def:rank-of-free-module/rank}. Choose integers $b,a\geq0$ such that $I^b G^{-1}\subseteq\operatorname{Mat}_n(B)$ and some $t\in I^{-a}$ satisfies $t+\sigma(t)=1$. For $k\geq1$ put
$$
N=\max(b+2a+1,b+a+k).
$$
The @{term:def:codomain-of-a-map/image} modulo $I^k$ of the [exact]{.other-sense} integral transporter is the projection of
$$
\{P\in\operatorname{GL}_n(B/I^N):P^*GP=H\bmod I^N\}.
$$
:::

::: {.proof}
An @{term:def:equivalence-of-categories/invertible} matrix over $B/I^N$ has an integral @{term:def:equivalence-of-categories/invertible} representative $P$. Put $A=P^*GP$, $D=H-A$ and $Z=tA^{-1}D$. Since $I^b A^{-1}$ is integral, $Z$ has entries in $I^{N-b-a}\subseteq I^k$. The replacement $P(1+Z)$ is @{term:def:equivalence-of-categories/invertible}, agrees with $P$ modulo $I^k$, and has error
$$
(1+Z)^*A(1+Z)-H=Z^*AZ
=\sigma(t)tDA^{-1}D\in I^{2N-b-2a}\operatorname{Mat}_n(B).
$$
Iterating at error depths $N_{j+1}=2N_j-b-2a$ gives depths tending to infinity; the inverse bound remains $b$ because all matrices $P$ remain integral @{term:def:equivalence-of-categories/invertible}. Completeness gives the required limit, still @{term:def:equivalence-of-categories/invertible} modulo $I$. Conversely an [exact]{.other-sense} transporter reduces to a solution at depth $N$. The [split]{.other-sense} case uses the same calculation componentwise.
:::

The choice $t=1/2$ always exists. At an unramified field place the residue trace is surjective, so the trace of an integral element can be a unit; dividing by that trace gives $a=0$. The same bound holds at a nondyadic place, and at a [split]{.other-sense} place use $t=(1,0)$. Thus for a unimodular Gram matrix at these places every @{term:def:equivalence-of-categories/invertible} Gram solution lifts at its original positive depth.

::: {.example #ex:hermitian-dyadic-gram-image title="A unimodular dyadic Gram image need not lift"}
Over $B=\mathbb Z_2[\pi]$ with $\pi^2=-2$ and $\sigma(\pi)=-\pi$, take $H=\bqty{\begin{smallmatrix}4&1\\1&4\end{smallmatrix}}$. This Gram matrix is unimodular at $2$ and defines a positive-definite form over $\mathbb Q(\sqrt{-2})$. Its residue matrix is @{term:def:alternating-form/alternating}, so the residue Gram @{term:def:group/group} over $\mathbb F_2$ has order six. However, for $x=a+b\pi$ and $y=c+d\pi$, the divided @{term:not:lattice-basic-invariants} is
$$
\frac{h((x,y),(x,y))}{2}=2(x\sigma(x)+y\sigma(y))+ac+2bd.
$$
Consequently an integral isometry must preserve $ac$ on $\mathbb F_2^2$. It can only fix or exchange the two nonzero @{term:def:isotropic-subspace/isotropic-vectors}, and both permutations lift as integral isometries. The true @{term:def:codomain-of-a-map/image} therefore has order two, not six. In particular the upper triangular shear with off-diagonal entry $1$ does not lift. Its anisotropic residue column has @{term:not:lattice-basic-invariants} $2$ modulo $4$, whereas each column must have @{term:not:lattice-basic-invariants} $4$. The raw Gram congruence modulo $I^4=(4)$ already detects this obstruction.
:::

### Direct lifting from ordinary residue matrices in Jordan bases

By Ronald Jacobowitz, “@{term:def:ring-with-involution/hermitian} forms over local fields” (1962), Proposition 4.3, as cited in Markus Kirschmer, “Determinant @{term:def:group/groups} of @{term:def:ring-with-involution/hermitian-2} @{term:def:lattice/lattices} over local fields”, [Definition 2.1 and Proposition 3.2](https://arxiv.org/pdf/1904.04518v1#page=3), the local @{term:def:lattice/lattice} admits an @{term:def:orthogonal-sum/orthogonal} decomposition into modular summands. @{term:def:group/initial-group} the summands by their scale $I^i$. A Gram block $H_i$ of an $I^i$-modular summand has entries in $I^i$, with inverse entries in $I^{-i}$. In particular these are [ordinary]{.other-sense} @{term:def:lattice/lattice} @{term:def:based-module/bases}, including in the ramified dyadic case. Equality of @{term:not:jordan-scales} multiplicities for two isometric @{term:def:lattice/lattices} is necessary: the elementary divisors of their Gram maps agree under @{term:def:equivalence-of-categories/invertible} left and right transformations (in the [split]{.other-sense} case use either factor). The following criterion decides liftability of a specified residue matrix; the determinant-group classification in Kirschmer's Theorem 3.7 alone does not decide it. Brandhorst–Veniani, [§4, Definitions 4.1–4.2, equations (11)–(13), and Algorithms 2–3 with their proofs](https://arxiv.org/pdf/2303.11981v2#page=13), already use the corresponding scale-weighted matrix and Gram-error conditions for quadratic forms, with the transposed matrix convention. The argument below treats the @{term:def:ring-with-involution/hermitian} case using conjugate transpose, the relative trace ideal in place of diagonal halving, and inverse-transporter reconstruction from [ordinary]{.other-sense} residue data. The quadratic algorithms do not themselves establish this @{term:def:ring-with-involution/hermitian} criterion.

The following trace-ideal identity is a direct consequence of the standard inverse-different definition, recalled in [Kirschmer, §2, p. 2](https://arxiv.org/pdf/1904.04518v1#page=2).

::: {.lemma #lem:hermitian-trace-ideal title="Relative different and trace of a fractional ideal"}
In the field case write $e=e(E/K)$ and $\mathfrak D_{E/K}=I^d$. Put $c=\max(0,d-e+1)$. In the [split]{.other-sense} case put $e=1$, $d=c=0$. For every integer $m$ the trace ideal $T_m=\operatorname{Tr}_{E/K}(I^m)$ satisfies
$$
T_m=\mathfrak p^{\lfloor(m+d)/e\rfloor},
\qquad
K\cap I^{m+c}\subseteq T_m.
$$
Here $K$ is embedded diagonally in the [split]{.other-sense} case.
:::

::: {.proof}
In the field case $\operatorname{Tr}(I^m)\subseteq\mathfrak p^a$ holds precisely when $\operatorname{Tr}(\mathfrak p^{-a}I^m)\subseteq R$. Since $\mathfrak p^{-a}I^m$ is a $B$-ideal this is equivalent to its containment in the inverse different $I^{-d}=\{x:\operatorname{Tr}(xB)\subseteq R\}$. Thus $m-ea\geq-d$, which proves the trace-ideal formula. Also $K\cap I^{m+c}=\mathfrak p^{\lceil(m+c)/e\rceil}$ and $\lceil(m+d-e+1)/e\rceil=\lfloor(m+d)/e\rfloor$. Increasing $c$ only decreases the ideal on the left. In the [split]{.other-sense} case trace is addition of the two coordinates and the formula follows directly.
:::

::: {.theorem #thm:hermitian-direct-residue-lifting title="Direct Hermitian residue lifting above the relative different threshold"}
Let $G=\bigoplus_iG_i$ and $H=\bigoplus_iH_i$ be [nonsingular]{.other-sense} @{term:def:ring-with-involution/hermitian} Gram matrices in local Jordan @{term:def:based-module/bases}, with matching multiplicities $n_i$ of their scales $I^i$; the block entries and their inverses satisfy the bounds above. A common nonzero fixed-field scalar may first be used to make both matrices integral. Let $c$ be as in @lem:hermitian-trace-ideal and $k>c$.

For $U\in\operatorname{GL}_n(B/I^k)$ compute $Y=U^{-1}$ in that quotient. Construct an integral matrix $X$ in blocks as follows. For $i\geq j$ choose any lift of $U_{ij}$ modulo $I^k$. For $i<j$, choose
$$
X_{ij}\equiv G_i^{-1}(Y_{ji})^*H_j\pmod{I^{k+j-i}},
$$
using any integral lift of $Y_{ji}$; reject if the resulting block does not reduce to $U_{ij}$ modulo $I^k$. In the absence of rejection, put $D=X^*GX-H$.

Then $U$ is the reduction of an [exact]{.other-sense} integral transporter if and only if, for every block and every individual diagonal entry,
$$
D_{ij}\in I^{k+\max(i,j)}\operatorname{Mat}_{n_i,n_j}(B),
\qquad
(D_{ii})_{aa}\in T_{k+i}.
$$
There is no search over extensions of $U$ to higher residue depth. The threshold on $k$ does not depend on the largest @{term:not:jordan-scales}.
:::

::: {.proof}
Define the order $\mathcal A$ of block matrices $Z$ with $Z_{ij}$ in $I^{\max(0,j-i)}$. It is [closed]{.other-sense} under multiplication since $\max(0,j-i)\leq\max(0,h-i)+\max(0,j-h)$. It is [stable]{.other-sense} under each @{term:def:endomorphism-monoid/involution} $Z\mapsto H^{-1}Z^*H$ and $Z\mapsto G^{-1}Z^*G$: on block $(i,j)$ the latter operations change the lower bound to $-i+\max(0,i-j)+j=\max(0,j-i)$. Every integral @{term:def:equivalence-of-categories/invertible} element of $\mathcal A$ has inverse in $\mathcal A$ by Cayley–Hamilton and the unit determinant.

For any $l\geq0$, let $\mathcal M_l=H I^l\mathcal A=G I^l\mathcal A$. These equalities follow from the modular block bounds: $\mathcal M_l$ consists precisely of matrices with block $(i,j)$ in $I^{l+\max(i,j)}$. In particular it is [stable]{.other-sense} under [star]{.other-sense}. Multiplication on the right by $I^s\mathcal A$ or on the left by $(I^s\mathcal A)^*$ takes $\mathcal M_l$ into $\mathcal M_{l+s}$. The ideal $I^l\mathcal A$ is defined entrywise, so no choice of generator of $I$ enters these assertions.

An [exact]{.other-sense} transporter $P$ satisfies $P=G^{-1}(P^{-1})^*H$. Since $P^{-1}$ is integral, $P\in\mathcal A$ and the formula determines its upper blocks modulo $I^{k+j-i}$ from its [ordinary]{.other-sense} residue inverse. Thus reconstruction does not reject and $X-P\in I^k\mathcal A$. Conversely the reconstruction, whenever it does not reject, produces an element $X\in\mathcal A\cap\operatorname{GL}_n(B)$, since its upper blocks have the required @{term:def:lattice-divisibility/divisibility} and $X\bmod I=U\bmod I$ is @{term:def:equivalence-of-categories/invertible}.

Let $\mathcal W_l$ be the @{term:def:ring-with-involution/hermitian} elements of $\mathcal M_l$ with each individual diagonal entry in block $i$ belonging to $T_{l+i}$. The linear map
$$
I^l\mathcal A\longrightarrow\mathcal W_l,\qquad
Z\longmapsto HZ+Z^*H
$$
is surjective. Indeed, for a prescribed $D'\in\mathcal W_l$, choose $C\in\mathcal M_l$ above the individual matrix diagonal equal to the corresponding entries of $D'$, below it equal to zero, and on it with trace equal to the corresponding entries of $D'$. This is possible by the definition of $T_{l+i}$. Then $C+C^*=D'$ and $Z=H^{-1}C\in I^l\mathcal A$. This argument does not require diagonalizing the @{term:def:ring-with-involution/hermitian} form within its modular blocks.

For necessity write $X=P+F$, where $F\in I^k\mathcal A$. Then $P^*GF\in\mathcal M_k$, so $P^*GF+F^*GP\in\mathcal W_k$. The remaining term $F^*GF$ is @{term:def:ring-with-involution/hermitian} in $\mathcal M_{2k}$; its individual diagonal entry in block $i$ lies in $K\cap I^{2k+i}\subseteq T_{k+i}$ by @lem:hermitian-trace-ideal and $k\geq c$. Hence $X^*GX-H\in\mathcal W_k$.

For sufficiency start with $D\in\mathcal W_k$ and solve $HZ+Z^*H=-D$ with $Z\in I^k\mathcal A$. The new matrix $X(1+Z)$ is integral @{term:def:equivalence-of-categories/invertible} and has the same [ordinary]{.other-sense} residue. Its error is
$$
DZ+Z^*D+Z^*(H+D)Z.
$$
This is @{term:def:ring-with-involution/hermitian} and belongs to $\mathcal M_{2k}$. Its individual diagonal entry in block $i$ lies in $K\cap I^{2k+i}\subseteq T_{2k-c+i}$, so the entire error belongs to $\mathcal W_{2k-c}$. Repeat at depths $k_{t+1}=2k_t-c$. Since $k>c$, the depths tend to infinity and every correction is in $I^k\mathcal A$. Completeness and the polynomial Gram equation give the [exact]{.other-sense} integral transporter in the prescribed residue. Necessity and sufficiency for arbitrary choices of representatives also prove that the verdict is independent of those choices.
:::

::: {.corollary #cor:hermitian-arbitrary-depth-image title="Finite local images and discriminant actions"}
To compute the full @{term:def:codomain-of-a-map/image} of the integral transporter at any depth $k\geq1$, use @thm:hermitian-direct-residue-lifting at depth $\max(k,c+1)$ and project the accepted [ordinary]{.other-sense} residues modulo $I^k$. In particular nonemptiness decides integral local isometry after [comparison]{.other-sense} of the Jordan types. This computes a matrix @{term:def:codomain-of-a-map/image}, not merely the determinant @{term:def:group/group}. The construction remains valid for a transporter between different @{term:def:lattice/lattices}; matching scale multiplicities alone does not assert that such a transporter exists.

For $G=H$, choose $b$ with $I^b H^{-1}$ integral. Then $L^\#\subseteq I^{-b}L$, where $L^\#$ is the @{term:def:ring-with-involution/hermitian} @{term:def:metric-dual/dual-lattice}. At depth $k\geq\max(1,b)$, two [exact]{.other-sense} automorphisms with the same [ordinary]{.other-sense} residue differ on $L^\#$ by a map into $L$, hence act identically on $L^\#/L$. The accepted residues therefore determine the full local @{term:def:codomain-of-a-map/image} on this quotient. For finite congruence markings on a global @{term:def:ring-with-involution/hermitian} @{term:def:lattice/lattice} one must still impose the simultaneous global determinant obstruction; local @{term:def:codomain-of-a-map/images} alone need not be the global @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:codomain-of-a-map/image}.
:::

::: {.proof}
Write $d=\max(k,c+1)$.
For each [exact]{.other-sense} transporter its reduction at $d$ passes the criterion of @thm:hermitian-direct-residue-lifting.
Conversely that theorem lifts every accepted residue at $d$ to an [exact]{.other-sense} transporter.
Reduction from $d$ to $k$ therefore gives both inclusions in the claimed @{term:def:codomain-of-a-map/image}, [even]{.other-sense} when $k\leq c$.
This argument uses both forms and never identifies their @{term:def:lattice/lattices} in advance.

In the automorphism case $L^\#=H^{-1}L$ in integral coordinates, so $I^bL^\#\subseteq L$.
For congruent lifts $u,v$ the map $u-v$ takes $L$ into $I^kL$, hence takes $L^\#$ into $I^{k-b}L\subseteq L$.
Consequently the discriminant action factors through precisely the computed residue @{term:def:codomain-of-a-map/image} at any such depth.
The projection argument treats a single completion and supplies no simultaneous global determinant.
:::

### Congruence subgroups and exact layer orders

::: {.theorem #thm:hermitian-congruence-layer-orders title="Orders of the successive Hermitian congruence quotients"}
Let $G=H$, let $P_k$ be the @{term:def:kernel-cokernel} of [ordinary]{.other-sense} reduction of the integral unitary @{term:def:group/group} modulo $I^k$, and put $n=\sum_i n_i$, $Q=|B/I|$. For $k>c$ set
$$
\delta_i(k)=
\floor{\frac{k+i+1+d}{e}}-
\floor{\frac{k+i+d}{e}}.
$$
Then
$$
[P_k:P_{k+1}]
=Q^{n(n+1)/2}q^{-\sum_i n_i\delta_i(k)}.
$$
For [split]{.other-sense} or unramified $E/K$ this is $q^{n^2}$ at every positive depth. For ramified $E/K$ it gives $[P_k:P_{k+2}]=q^{n^2}$ for $k>c$.
:::

::: {.proof}
Use the order and modules $\mathcal A$, $\mathcal M_l$, $\mathcal W_l$ from the proof of @thm:hermitian-direct-residue-lifting. The inverse reconstruction identity for an [exact]{.other-sense} isometry implies
$$
P_k=U(H)\cap(1+I^k\mathcal A)
$$
for every positive $k$: if its [ordinary]{.other-sense} residue is $1$, so is the residue of its inverse, which forces the additional upper-block @{term:def:lattice-divisibility/divisibility}. Conversely weighted congruence implies [ordinary]{.other-sense} congruence.

The quotient of $1+I^k\mathcal A$ by $1+I^{k+1}\mathcal A$ is additive, identified with $I^k\mathcal A/I^{k+1}\mathcal A$, since $2k\geq k+1$. A class $Z$ in the latter quotient has an [exact]{.other-sense} isometry representative $1+Z\bmod I^{k+1}\mathcal A$ precisely when the linear defect $HZ+Z^*H$ vanishes in $\mathcal W_k/\mathcal W_{k+1}$. For necessity expand around an [exact]{.other-sense} isometry. For sufficiency the quadratic defect $Z^*HZ$ belongs to $\mathcal W_{2k-c}\subseteq\mathcal W_{k+1}$ by the trace inclusion and $k>c$; apply the correction argument at depth $k+1$ to $1+Z$. The @{term:def:kernel-cokernel} of the surjective linear defect map on these quotients therefore identifies with $P_k/P_{k+1}$.

The @{term:def:codomain-of-a-map/source} has order $Q^{n^2}$. In the @{term:def:codomain-of-a-map/target} each unordered pair of different individual coordinates contributes one copy of $B/I$, and each individual diagonal coordinate in block $i$ contributes $T_{k+i}/T_{k+i+1}$ of order $q^{\delta_i(k)}$, by @lem:hermitian-trace-ideal. Dividing gives the formula. When $e=1$ we have $d=0$, $Q=q^2$ and every $\delta_i(k)=1$. When $e=2$, $Q=q$ and $\delta_i(k)+\delta_i(k+1)=1$, giving the two-step formula.
:::

::: {.example #ex:hermitian-separated-jordan-scales title="Ramified dyadic congruence images at separated scales"}
Take $E=\mathbb Q_2(\pi)$ with $\pi^2=-2$ and $H=\operatorname{diag}(1,2^m)$ for any $m\geq1$. The polynomial is Eisenstein, the [maximal]{.other-sense} order is $\mathbb Z_2[\pi]$, and its relative different is $(2\pi)=I^3$ (Kirschmer, Lemma 3.1). Thus $e=2$, $d=3$, $c=2$, with occupied scales $0,2m$. The successive indices at [odd]{.other-sense} $k\geq3$ and [even]{.other-sense} $k\geq4$ are respectively $8$ and $2$, and the two-step @{term:def:index} is $16$. For @{term:def:rank-of-free-module/rank} one with $H=[1]$ the corresponding one-step indices are $2$ and $1$. In an unramified quadratic rank-two example the one-step @{term:def:index} is $16$ at every positive depth over $\mathbb Q_2$.

There is an independent finite calculation for this family using the unweighted cutoff @prop:hermitian-unweighted-lift. Put $\lambda=2^m$. Every [exact]{.other-sense} isometry has the form
$$
P=\begin{pmatrix}a&-\lambda\sigma(z)u\\ z&\sigma(a)u\end{pmatrix},
\quad a\sigma(a)+\lambda z\sigma(z)=1,\quad u\sigma(u)=1.
$$
Indeed $u=\det P$ has @{term:not:lattice-basic-invariants} one, and comparing the adjugate formula for $P^{-1}$ with $H^{-1}P^*H$ gives the second column. Conversely the two scalar [norm]{.other-sense} equations give $P^*HP=H$ directly.

To enumerate the [exact]{.other-sense} @{term:def:codomain-of-a-map/image} modulo $I^k$, take $N=\max(2m+5,2m+2+k)$, enumerate $a,z,u$ in $B/I^N$ satisfying these scalar equations modulo $I^N$, form $P$, and project modulo $I^k$. Every such matrix has unit determinant and satisfies the raw Gram equation modulo $I^N$, hence lifts by @prop:hermitian-unweighted-lift; every [exact]{.other-sense} matrix occurs. This gives a distinct finite oracle for the direct criterion. Represent an element of $B/I^r$ by $a+b\pi$ with $0\leq a<2^{\lceil r/2\rceil}$ and $0\leq b<2^{\lfloor r/2\rfloor}$, multiplying by $\pi^2=-2$ and taking the @{term:not:lattice-basic-invariants} $a^2+2b^2$. For the direct test enumerate the [ordinary]{.other-sense} @{term:def:equivalence-of-categories/invertible} residues at depth $k$, reconstruct their upper block using the inverse, and check the weighted entry and trace ideals. [Exact]{.other-sense} integer enumeration of the two sets, not just their cardinalities, gives the same @{term:def:codomain-of-a-map/images} for the following parameters:

| $m$ | Depth $3$ | Depth $4$ | Depth $5$ |
| ---: | ---: | ---: | ---: |
| $1$ | $16$ | $128$ | $256$ |
| $2$ | $16$ | $128$ | $256$ |
| $4$ | $32$ | $256$ | $512$ |

The @{term:def:codomain-of-a-map/image} sizes need not agree across scales at the initial depth; the successive layer ratios do agree. The enumeration is an independent check on the proof, not a claim about a Sage or [Magma]{.other-sense} implementation.
:::

The repository-specific @{term:def:ring-with-involution/hermitian} arguments and the displayed divided-norm calculation are recorded in the investigation [research#962](https://github.com/dzackgarza/research/issues/962), specifically the [unweighted cutoff](https://github.com/dzackgarza/research/issues/962#issuecomment-7663684498) and [Jordan-weighted lifting and layer computation](https://github.com/dzackgarza/research/issues/962#issuecomment-7680635389). They are separate from quadratic spinor-norm lifting ([research#916](https://github.com/dzackgarza/research/issues/916)) and genus normalization ([research#894](https://github.com/dzackgarza/research/issues/894)). They use the actual coefficient @{term:def:endomorphism-monoid/involution} and the relative different; substituting the identity @{term:def:endomorphism-monoid/involution} at a ramified place or an absolute different of the coefficient field changes the problem.
