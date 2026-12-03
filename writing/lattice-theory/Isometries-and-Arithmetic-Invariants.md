# Isometries and arithmetic invariants {#sec-isometry}

## Isometries and automorphism groups {#sec-isometry-groups}

Let $\mathbf{Lat}_R^{\simeq}$ be the core of the category of $R$-lattices.
Its morphisms are isometries.
For lattices $L$ and $M$,
$$
\operatorname{Iso}(L,M)
=\Hom_{\mathbf{Lat}_R^{\simeq}}(L,M),
\qquad
O(L)=\Aut(L).
$$
When nonempty, $\operatorname{Iso}(L,M)$ is an $(O(M),O(L))$-bitorsor: $O(M)$ acts on the left by postcomposition and $O(L)$ acts on the right by precomposition.

::: {.definition #def:discriminant-rep title="Bilinear and quadratic discriminant representations" defines="$\bar\varphi$; bilinear discriminant representation; $\rho_L$; $\widetilde\Orth(L)$; $I_L$; quadratic discriminant representation; $\rho_{L,q}$; $j_q$; $I_{L,q}$"}

Let $L\in\mathbf{Lat}_{\bZ}^{\mathrm{nd}}$ and $\varphi\in\Orth(L)$.
Scalar extension gives $\varphi_\QQ\in\Orth(L_\QQ)$.
Since $\varphi_\QQ$ preserves $L^\#$, it induces
$$
\bar{\varphi}\colon A_L\isoto A_L,
\qquad
\bar{\varphi}([x])=[\varphi_\QQ(x)].
$$
The *bilinear discriminant representation* is $\rho_L\colon\Orth(L)\too\Orth(A_L)$, $\varphi\longmapsto\bar{\varphi}$.
Define $\widetilde\Orth(L)$ by the pullback

\begin{tikzcd}
\widetilde\Orth(L) \arrow[r] \arrow[d] & \Orth(L) \arrow[d,"\rho_L"] \\
1 \arrow[r] & \Orth(A_L).
\end{tikzcd}

Let $I_L\injects\Orth(A_L)$ be the image subobject (@def:subobject-relation).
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
is exact (@def:exact-complex).

If $L$ is even (@def:even-bilinear-form), $\bar{\varphi}$ preserves $A_{L,q}$ and defines $\rho_{L,q}\colon\Orth(L)\too\Orth(A_{L,q})$.
The forgetful monomorphism $j_q\colon\Orth(A_{L,q})\injects\Orth(A_L)$ satisfies $\rho_L=j_q\circ\rho_{L,q}$.
Let $I_{L,q}\injects\Orth(A_{L,q})$ be the image subobject.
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
is exact.
:::

::: {.convention #conv:stable-subgroup title="Stable subgroups" defines="stable subgroup; $\widetilde G$"}

For a subgroup $G\le\Orth(L)$, define $\widetilde G$ by the pullback (@def:pullback-square)

\begin{tikzcd}
\widetilde G \arrow[r] \arrow[d] \arrow[dr,phantom,very near start,"\lrcorner"] & G \arrow[d] \\
\widetilde\Orth(L) \arrow[r] & \Orth(L).
\end{tikzcd}

:::

::: {.proposition #prop:lattice-morphisms-monic title="Lattice morphisms are monomorphisms"}

Every morphism $f\colon L\to M$ of $\mathbf{Lat}_R^{\mathrm{nd}}$ has underlying monomorphism $U f\colon U L\injects U M$ in $R\text{-}\mathbf{Mod}$.
For fixed $L,M\in\mathbf{Lat}_R^{\mathrm{nd}}$, the forgetful functions
$$
j_{L,M}\colon\operatorname{PrimEmb}(L,M)\injects\Hom_{\mathbf{Lat}_R}(L,M),
\qquad
U_{L,M}\colon\Hom_{\mathbf{Lat}_R}(L,M)\injects\Hom_{R\text{-}\mathbf{Mod}}(U L,U M)
$$
are monomorphisms in $\mathbf{Set}$.
:::

::: {.proof}
For a morphism $f\colon L\to M$ in $\mathbf{Lat}_R^{\mathrm{nd}}$, applying $U\colon\mathbf{Lat}_R\too R\text{-}\mathbf{Mod}$ gives the kernel (@def:kernel-cokernel) sequence
$$
0\too\ker(Uf)\too U L\xrightarrow{Uf}U M.
$$
If $x\in\ker(Uf)$, then $b_L(x,y)=b_M(fx,fy)=0$ for every $y\in L$.
Hence the kernel monomorphism induces the unique morphism $k_f\colon\ker(Uf)\too\radic(L)$ with $\rho_L\circ k_f=\ker(Uf)\injects U L$.
For $L\in\mathbf{Lat}_R^{\mathrm{nd}}$, $\radic(L)=0$; hence $\ker(Uf)=0$ and $Uf$ is monic.
Faithfulness of the forgetful functor gives the monomorphism $U_{L,M}$, while $j_{L,M}$ is the defining inclusion of the primitive-embedding subobject (@def:subobject-relation).
:::

::: {.definition #def:primitive-embedding title="Primitive embeddings" defines="primitive embedding; $\operatorname{PrimEmb}(L,M)$; primitive embedding"}

A morphism $f\colon L\to M$ of $\mathbf{Lat}_R^{\mathrm{nd}}$ is a *primitive embedding* when the cokernel (@def:kernel-cokernel) sequence of $U(f)$ in $R\text{-}\mathbf{Mod}$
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
in $R\text{-}\mathbf{Mod}$ has torsion-free $Q_f$.
Write $\operatorname{PrimEmb}(L,M)$ for the set of morphisms satisfying this condition.
A subobject of $M$ (@def:subobject-relation) is *primitive* when any representing monomorphism has this property.

Identities are primitive, and primitivity is closed under composition (@def:closed-under-composition).
For primitive $f\colon L\to M$ and $g\colon M\to P$, the canonical cokernel maps fit into the short exact sequence (@def:exact-complex)
$$
0\too Q_f\too Q_{gf}\too Q_g\too0.
$$
Since $Q_f$ and $Q_g$ are torsion-free, so is $Q_{gf}$.
Hence the primitive embeddings form a subcategory of $\mathbf{Lat}_R$ with the same objects.
:::

::: {.example #ex:primitive-and-scaled title="Primitive and nonprimitive embeddings"}
Let $U$ be the hyperbolic plane of @def:hyperbolic-plane on $e,f$, let $\langle1\rangle$ be the rank one lattice on $w$ with $b(w,w)=1$, and let $M=U\perp\langle1\rangle$.
Define
$$
\iota\colon U\too M,
\qquad
\iota(e)=e,
\qquad
\iota(f)=f.
$$
This is a morphism of $\mathbf{Lat}_{\bZ}$ with cokernel sequence
$$
0\too U\xrightarrow{\iota}M\too\bZ w\too0.
$$
Hence $\iota$ is primitive.
Define
$$
\jmath\colon U(4)\too M,
\qquad
\jmath(e)=2e,
\qquad
\jmath(f)=2f.
$$
Since $\jmath^*\beta_M=4\beta_U$, this is a morphism $U(4)\to M$ in $\mathbf{Lat}_{\bZ}$.
Its cokernel sequence is
$$
0\too U(4)\xrightarrow{\jmath}M\too \bZ w\oplus(\bZ/2\bZ)^2\too0,
$$
so $Q_{\jmath}$ has nonzero $2$-torsion and $\jmath\notin\operatorname{PrimEmb}(U(4),M)$.
:::

## Adjoints, similarities and the index of an embedding {#sec-adjoint-similarity}

::: {.definition #def:adjoint-morphism title="The adjoint of a module morphism" defines="$f^\vee$; adjoint; $f^*$"}

Let $(M,b_M),(N,b_N)\in\mathcal B_{R,W}$ and let $f\in\Hom_{R\text{-}\mathbf{Mod}}(M,N)$.
Write
$$
f^\vee\definedas\Hom_{R\text{-}\mathbf{Mod}}(f,W)\colon
\Hom_{R\text{-}\mathbf{Mod}}(N,W)\too\Hom_{R\text{-}\mathbf{Mod}}(M,W).
$$
An *adjoint* of $f$ is a morphism $f^*\in\Hom_{R\text{-}\mathbf{Mod}}(N,M)$ making the square

\begin{tikzcd}
N \arrow[r,"f^*"] \arrow[d,"b_N^\sharp"'] & M \arrow[d,"b_M^\sharp"] \\
\Hom_{R\text{-}\mathbf{Mod}}(N,W) \arrow[r,"f^\vee"'] & \Hom_{R\text{-}\mathbf{Mod}}(M,W)
\end{tikzcd}

commute.
If $b_M$ is nondegenerate (@def:polarization), such an adjoint is unique when it exists.
If $b_M$ is perfect (@def:polarization), it exists and equals $(b_M^\sharp)^{-1}\circ f^\vee\circ b_N^\sharp$.
:::

::: {.proposition #prop:adjoint-matrix title="The adjoint in coordinates"}

Let $(M,b_M),(N,b_N)\in\mathcal B_{R,R}$ have finite free (@def:free-module) underlying $R$-modules.
Choose ordered bases $B_M,B_N$ and write
$$
G_M\definedas[b_M]_{B_M},\qquad G_N\definedas[b_N]_{B_N},\qquad
A\definedas[f]_{B_N\leftarrow B_M}.
$$
If $b_M$ is perfect (@def:polarization), then $[f^*]_{B_M\leftarrow B_N}=(G_M^{\mathsf T})^{-1}A^{\mathsf T}G_N^{\mathsf T}$. For symmetric forms this is $G_M^{-1}A^{\mathsf T}G_N$.
When $M=N$, $B_M=B_N=B$, and $f\in\operatorname{End}_{R\text{-}\mathbf{Mod}}(M)$, one has $f\in O(M)$ exactly when $A\in\GL_n(R)$ and $A^{\mathsf T}G_MA=G_M$. If $b_M$ is perfect, the matrix equation alone implies invertibility, with $A^{-1}=G_M^{-1}A^{\mathsf T}G_M$.
:::

::: {.proof}

Let $x\in M$ and $y\in N$ have coordinate columns $u,v$, and let $B$ be the matrix of $f^*$. By @def:polarization, $b_M^\sharp(x)=b_M(x,-)$, so its matrix in the dual basis is $G_M^{\mathsf T}$. The square in @def:adjoint-morphism is therefore
$$
G_M^{\mathsf T}B=A^{\mathsf T}G_N^{\mathsf T}.
$$
Equivalently, $b_M(f^*y,x)=b_N(y,fx)$. Perfectness makes $G_M^{\mathsf T}$ invertible and gives the stated formula.

An invertible $f$ preserves the form exactly when $(Au)^{\mathsf T}G_M(Av)=u^{\mathsf T}G_Mv$ for all $u,v$, which is $A^{\mathsf T}G_MA=G_M$. If $G_M$ is invertible, this equation gives $(G_M^{-1}A^{\mathsf T}G_M)A=I$. Taking determinants shows that $\det A$ is a unit, so $A$ is invertible and its inverse is the displayed left inverse.
:::

::: {.definition #def:similarity title="Similarity morphisms" defines="$\operatorname{Sim}_\lambda(M,N)$; similarity morphism of multiplier $\lambda$"}

For $(M,b_M),(N,b_N)\in\mathcal B_{R,W}$ and $\lambda\in R$, define
$$
\operatorname{Sim}_\lambda(M,N)
\definedas
\Hom_{\mathcal B_{R,W}}\qty{M(\lambda),N},
$$
where $M(\lambda)$ is the twist of @def:form-twist.
An element of this Hom-set is a *similarity morphism of multiplier $\lambda$*. For $W=R$, finite free (@def:free-module) $M,N$, and chosen bases $B_M,B_N$, a morphism $f\in\operatorname{Sim}_\lambda(M,N)$ with matrix $A=[f]_{B_N\leftarrow B_M}$ satisfies $A^{\mathsf T}G_NA=\lambda G_M$.
If $M$ and $N$ have equal rank $n$, then $\det(A)^2\det(G_N)=\lambda^n\det(G_M)$.
:::

::: {.proposition #prop:embedding-index title="The index of an embedding"}

Let $f\colon L\to M$ be a morphism of $\mathbf{Lat}_{\bZ}$ with injective underlying module map, between lattices of the same rank $n$.
Then its cokernel (@def:kernel-cokernel) sequence
$$
0\too L\xrightarrow{f}M\too Q_f\too0
$$
has a finitely generated (@def:module-subcategories) torsion $\bZ$-module $Q_f$.
Its cardinality is the index $[M:f(L)]$ of @def:index, and $\det(b_L)=[M:f(L)]^{2}\det(b_M)$.
Choose ordered bases $B_L,B_M$ and write $G_L=[b_L]_{B_L}$, $G_M=[b_M]_{B_M}$, and $A=[f]_{B_M\leftarrow B_L}$.
Then $G_L=A^{\mathsf T}G_MA$ and $\abs{\det A}=[M:f(L)]$.
Index $1$ holds exactly for the isometries.
:::

::: {.proof}

$Q_f$ is finitely generated because $M$ is, and torsion because $f$ is injective (@def:injective-map) with $L,M$ of equal rank, so $\rank Q_f=0$ over the domain $\bZ$.

The identity $G_L=A^{\mathsf T}G_MA$ is the coordinate form of $b_M(fx,fy)=b_L(x,y)$, the condition for $f$ to be a morphism of $\mathbf{Lat}_\bZ$.
Then $\det G_L=\det(A)^{2}\det G_M$, and by @def:determinant-class $\det b_L$ and $\det b_M$ are the classes of these determinants up to squares of units, so $\det(b_L)=\det(b_M)[M:f(L)]^{2}$ once $\abs{\det A}=[M:f(L)]$ is known.
That last equality is the index formula for a map of free (@def:free-module) $\bZ$-modules of equal rank: $Q_f\cong\bZ^{n}/A\bZ^{n}$, of order $\abs{\det A}$.

Index $1$ is $\abs{\det A}=1$, that is $A\in\GL_n(\bZ)$, that is $A$ invertible over $\bZ$; and $G_L=A^{\mathsf T}G_MA$ with $A$ invertible is exactly the condition that $f$ be an isometry $L\to M$.
:::

## Matrix realizations

::: {.proposition #prop:matrix-realizations title="Matrix realizations of isometry and automorphism groups"}
Let $L\in\mathbf{Lat}_R$ with $U(L)$ free (@def:free-module) of rank $n$.
Choose an ordered basis (@def:based-module) $B_L$, let $c_{B_L}\colon U(L)\isoto R^n$ be the coordinate isomorphism (@def:isomorphism-of-objects), and write $G_L=[b_L]_{B_L}$.
Conjugation by $c_{B_L}$ gives
$$
O(L)\isoto\theset{A\in\operatorname{GL}_n(R)\st A^{\mathsf T}G_LA=G_L}.
$$
Changing the basis conjugates this subgroup.
For a finitely generated (@def:module-subcategories) torsion $\bZ$-module $A$, choose an invariant-factor decomposition $A\isoto\bigoplus_{i=1}^r\bZ/d_i\bZ$.
An element of $\operatorname{End}_{\bZ\text{-}\mathbf{Mod}}(A)$ is represented by a matrix $(a_{ij})$ whose entry $a_{ij}$ represents a morphism $\bZ/d_j\bZ\to\bZ/d_i\bZ$, equivalently $d_j a_{ij}=0$ in $\bZ/d_i\bZ$; the automorphisms are the units of this endomorphism ring.
In the homocyclic case this gives
$$
\Aut\qty{(\bZ/d\bZ)^n}
\cong\GL_n(\bZ/d\bZ).
$$
:::

::: {.proof}

Conjugation by the coordinate isomorphism is an isomorphism of groups (@def:group), and it carries $f$ to a matrix $A$; $f$ preserves $b_L$ exactly when $A^{\mathsf T}G_LA=G_L$ by @prop:adjoint-matrix, and $f$ invertible exactly when $A\in\GL_n(R)$.
Changing the basis replaces $G_L$ by $P^{\mathsf T}G_LP$ for $P$ the change-of-basis matrix, by @prop:gram-congruence, so the subgroup is carried to a conjugate one.

For the endomorphism ring, $\Hom_\bZ(\bZ/d_j\bZ,\bZ/d_i\bZ)\cong\{a\in\bZ/d_i\bZ:d_ja=0\}$ with the morphism determined by the image of $1$, which must be killed by $d_j$; that is the condition $d_j a_{ij}=0$ in $\bZ/d_i\bZ$, and composition is matrix multiplication under it.
The automorphisms of a finite module are the units of its endomorphism ring, and for a product of copies of one $\bZ/d\bZ$ the endomorphism ring is $M_n(\bZ/d\bZ)$, whose units are by definition $\GL_n(\bZ/d\bZ)$.
:::

## Isometries of a degenerate form {#sec-degenerate-isometries}

::: {.proposition #prop:orthogonal-group-degenerate title="The orthogonal group of a degenerate form"}

Let $R$ be a Dedekind domain and let $b$ be a symmetric $R$-valued bilinear form on a finitely generated projective (@def:finitely-generated-projective-module) $R$-module $M$.
Choose a section $s_M\colon M^{\mathrm{nd}}\to M$ of the cokernel (@def:kernel-cokernel) $q_M\colon M\to M^{\mathrm{nd}}$ from @thm:radical-splits, and identify $M$ through the isometry $\rho_M\perp s_M\colon\radic(M)\perp M^{\mathrm{nd}}\isoto M$.
Every isometry preserves $\radic(M)$, so in this decomposition it has the unique block form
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
The subgroup fixing $\radic(M)$ pointwise is the inverse image of $\{\id_{\radic(M)}\}\times\Orth(M^{\mathrm{nd}})$ under the projection to $\Aut_{R\text{-}\mathbf{Mod}}(\radic(M))\times\Orth(M^{\mathrm{nd}})$.
:::

::: {.proof}

$M^{\mathrm{nd}}$ is the cokernel of the radical (@def:two-witnesses) and $s_M$ a section of it, by @def:nondegenerate-reduction and @thm:radical-splits; that $\rho_M\perp s_M$ is an isometry is the vanishing of every pairing involving $\radic(M)$ in @def:polarization.

An isometry $g$ preserves the radical: if $x\in\radic(M)$ then $b(gx,y)=b(x,g^{-1}y)=0$ for all $y$, so $gx\in\radic(M)$.
In the decomposition its matrix is therefore block upper triangular with entries $a=g|_{\radic(M)}$, $d$ the induced map on $M^{\mathrm{nd}}$ and $\varphi$ the remaining block, and $a$ is invertible because $g$ is.

Conversely a block $\begin{pmatrix}a&\varphi\\0&d\end{pmatrix}$ with $a,d$ invertible preserves the form: on a pair of vectors in $\radic(M)\perp M^{\mathrm{nd}}$ the cross terms vanish and the radical component is isotropic (@def:orthogonal-complement), so only $d$ is tested, and $d\in\Orth(M^{\mathrm{nd}})$ is the hypothesis.
The multiplication law of block upper triangular matrices is $(\varphi,a,d)(\varphi',a',d')=(a\varphi'+\varphi d',\,aa',\,dd')$, which exhibits the semidirect product with the normal subgroup of those with $a=\id$ and $d=\id$, isomorphic to $\Hom_R(M^{\mathrm{nd}},\radic(M))$ additively.

Fixing $\radic(M)$ pointwise is $a=\id$, and fixing it also as a set is what the block form already encodes; so the subgroup in question is the inverse image stated, which is $\Hom(M^{\mathrm{nd}},\radic(M))\rtimes\Orth(M^{\mathrm{nd}})$.
:::

## Index

::: {.definition #def:index title="Index of a subgroup" defines="index; $[G:H]$"}
For a subgroup $H\le G$, the *index* $[G:H]$ is the cardinality of the set of left cosets $G/H$.
If $G$ is finite, $[G:H]=\cardinality{G}/\cardinality{H}$.
:::

## The genus

::: {.definition #def:genus title="Genus and class set" defines="genus groupoid; $\operatorname{Gen}(L)$; class set; $\Cl(L)$; class number; $\cl(L)$"}

Let $R$ be the ring of integers of a global field $K$ (with a choice of places at infinity in the function-field case), and let $L\in\mathbf{Lat}_R^{\mathrm{nd}}$.
For a place $v$ corresponding to a nonzero prime $\mathfrak p_v$ of $R$, write $R_v=\widehat{R_{\mathfrak p_v}}$ for the completed local integer ring and $K_v$ for its fraction field.
The *genus groupoid* $\operatorname{Gen}(L)\hookrightarrow\mathbf{Lat}_R^{\mathrm{nd},\simeq}$ is the full subgroupoid on lattices $M$ satisfying
$$
M\otimes_R R_v\isoto L\otimes_R R_v
\quad\text{at every prime of }R,
\qquad
M\otimes_R K_v\isoto L\otimes_R K_v
\quad\text{at every remaining place of }K.
$$
The first isomorphisms are $R_v$-linear and preserve the pairing; the second are $K_v$-linear isometries. In particular, at a finite place of a number field the integral lattice, not merely its rational span, is retained.
Its *class set* and *class number* are
$$
\begin{aligned}
\Cl(L)&\definedas\pi_0\operatorname{Gen}(L)
=\operatorname{Gen}(L)/{\cong},\\
\cl(L)&\definedas\cardinality{\Cl(L)}.
\end{aligned}
$$
:::

::: {.remark #rmk:integral-local-isometry-cannot-be-replaced-by-rational-local-isometry title="Integral local isometry cannot be replaced by rational local isometry"}
Over $\bZ$, let $L$ have rank $r>0$ and nonsingular Gram matrix $B$. For $m>1$, the lattice $mL$ has Gram matrix $m^2B$ in its scaled basis, so its determinant is $m^{2r}\det B$. It cannot lie in $\operatorname{Gen}(L)$: at a prime $p\mid m$, an integral local isometry changes the Gram determinant by the square of a $\bZ_p^\times$-unit, preserving its valuation, whereas the scaled determinant has valuation greater by $2r\operatorname{ord}_p(m)$. Nevertheless $mL$ and $L$ span the same rational space and hence have isometric fraction-field extensions at every place. Thus the fraction-field-only condition would give infinitely many different integral classes even for a positive-definite lattice.
:::
