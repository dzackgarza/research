# Embeddings, overlattices, and gluing {#sec-embeddings-overlattices}

The [comparison of hypotheses](#sec-lattice-comparison-hypotheses) relates this chapter’s integral, categorical and geometric comparison problems to their exact source theorems.


Throughout, $S$, $T$, and $L$ denote symmetric nondegenerate integral lattices. Unqualified exact sequences of their underlying abelian groups are taken in $\mathbb Z$-modules. Form-category cokernels, when asserted, use @prop:bilmod-cokernels with their value maps stated explicitly. The notation $A_L$ always denotes the bilinear discriminant form of @def:discriminant; when $L$ is even, $A_{L,q}$ denotes its quadratic discriminant refinement.

## Primitive and saturated sublattices

::: {.definition #def:saturation title="Saturation" defines="saturation; saturated; $\Sat_L(\iota)$"}

Let $\iota\colon S\injects L$ be a morphism of lattices, let
$\iota_\QQ\colon S_\QQ\injects L_\QQ$ be its base change (@def:module-base-change) along $\ZZ\to\QQ$, and let
$j_L\colon L\to L_\QQ$ be the canonical map.
The *saturation* of $\iota$ is the pullback (@def:pullback-square) in $\ZZ\text{-}\mathbf{Mod}$

\begin{tikzcd}
\Sat_L(\iota) \arrow[r] \arrow[d] & S_\QQ \arrow[d,"\iota_\QQ"] \\
L \arrow[r,"j_L"'] & L_\QQ
\end{tikzcd}

The maps $S\to S_\QQ$ and $\iota\colon S\to L$ induce a canonical morphism
$S\to\Sat_L(\iota)$.
The embedding $\iota$ is *saturated* when this morphism is an isomorphism (@def:isomorphism-of-objects).
:::

::: {.proposition #prop:primitive-characterization title="Characterization of primitive embeddings"}

Let $\iota\colon S\injects L$ be a morphism of lattices, and let
$$
0\too S\xrightarrow{\iota}L\xrightarrow{q}Q_\iota\too0
$$
be its cokernel (@def:kernel-cokernel) sequence.
The following conditions are equivalent.

1. $Q_\iota$ is torsion-free (@def:free-module).

2. The canonical comparison $S\to\Sat_L(\iota)$ of @def:saturation is an isomorphism (@def:isomorphism-of-objects).

3. There exists a $\ZZ$-linear retraction $r\colon L\to S$ with $r\circ\iota=\id_S$.

4. Every $\ZZ$-basis (@def:based-module) of $S$ extends along $\iota$ to a $\ZZ$-basis of $L$.

5. The restriction morphism $\iota^\vee\colon\Hom_\ZZ(L,\ZZ)\twoheadrightarrow\Hom_\ZZ(S,\ZZ)$ is an epimorphism in $\bZ\text{-}\mathbf{Mod}$.

6. The canonical morphism $S\to(S^{\perp L})^{\perp L}$ is an isomorphism.

A morphism satisfying these conditions is a **primitive embedding** (@def:primitive-embedding).
:::

::: {.proof}

Tensor the cokernel sequence with $\QQ$.
The universal property of @def:saturation gives
$\Sat_L(\iota)\isoto\ker\qty{L\too L_\QQ\too(Q_\iota)_\QQ}$.
The induced sequence
$$
0\too S\too\Sat_L(\iota)
\too\ker\qty{Q_\iota\to(Q_\iota)_\QQ}
\too0
$$
is exact (@def:exact-complex).
The last term is the torsion subgroup of the finitely generated (@def:module-subcategories) $\ZZ$-module $Q_\iota$, proving $(1)\Longleftrightarrow(2)$.

A finitely generated torsion-free $\ZZ$-module is free.
Hence $(1)$ implies that the cokernel sequence splits, producing the retraction in $(3)$.
Conversely, a retraction gives $L\cong S\oplus\ker r$, so $Q_\iota\cong\ker r$ is free.
Thus $(1)\Longleftrightarrow(3)$.

A splitting $L\cong S\oplus\ker r$ extends every basis of $S$ to a basis of $L$, so $(3)\Longrightarrow(4)$.
Condition $(4)$ implies $(5)$ by extending the values of a functional on an extended basis.
For $(5)\Longrightarrow(1)$, the Smith normal form of $\iota$ shows that a nonzero torsion invariant factor in $Q_\iota$ would obstruct surjectivity of $\iota^\vee$.
Hence $Q_\iota$ is torsion-free.

Over $\QQ$, nondegeneracy gives
$\qty{(S_\QQ)^{\perp L_\QQ}}^{\perp L_\QQ}=S_\QQ$.
Pulling this identity back along $L\to L_\QQ$ gives the canonical isomorphism
$(S^{\perp L})^{\perp L}\isoto\Sat_L(\iota)$.
Hence $(2)\Longleftrightarrow(6)$.
:::

## Primitive-embedding groupoid and orbit sets

::: {.definition #def:coble-embedding-equivalence title="The groupoid of primitive embeddings" defines="groupoid of primitive embeddings; $\mathbf{PrimEmb}_S$; $\Emb(S,L)$; fixed-target isomorphism classes; primitive-subobject orbit set"}

Fix a lattice $S$.
Let $\mathbf{PrimEmb}_S$ be the core (@def:core) of the full subcategory (@def:subcategory) of the undercategory
$S/\mathbf{Lat}_\ZZ$ on primitive (@def:primitive-embedding) morphisms.
Thus its objects are primitive embeddings (@def:primitive-embedding) $\iota\colon S\injects M$, and a morphism
from $\iota_1\colon S\injects M_1$ to $\iota_2\colon S\injects M_2$ is an isometry
$\varphi\colon M_1\isoto M_2$ for which the triangle

\begin{tikzcd}
& S \arrow[dl,"\iota_1"'] \arrow[dr,"\iota_2"] & \\
M_1 \arrow[rr,"\varphi"'] && M_2
\end{tikzcd}

commutes.

For a fixed target (@def:codomain-of-a-map) $L$, write
$\Emb(S,L)\definedas\operatorname{PrimEmb}(S,L)$ for the set of primitive embedding morphisms.
Postcomposition by $\Orth(L)$ gives the fixed-target isomorphism (@def:isomorphism-of-objects) classes
$\Orth(L)\backslash\Emb(S,L)$.
The commuting right action of $\Orth(S)$ gives the primitive-subobject (@def:subobject-relation) orbit (@def:group-orbit) set
$\Orth(L)\backslash\Emb(S,L)/\Orth(S)$.

Nikulin's primitive-embedding classification [@Nik80 Prop. 1.15.1] classifies the
fixed-source isomorphism classes $\Orth(L)\backslash\Emb(S,L)$ by the corresponding
gluing data (@cons:embedding-gluing-data); passing to primitive subobjects introduces the additional right
$\Orth(S)$-action.
:::

## Overlattices and gluing

::: {.definition #def:overlattice title="Overlattices and their discriminant subobjects" defines="overlattice; $H_\iota$"}

An *overlattice* of a lattice $S$ is a lattice morphism
$\iota\colon S\injects L$ whose cokernel (@def:kernel-cokernel) $H_\iota$ is finite length, with exact (@def:exact-complex) sequence
$$
0\too S\xrightarrow{\iota}L\xrightarrow{c_\iota}H_\iota\too0.
$$
Since $\iota_\QQ\colon S_\QQ\isoto L_\QQ$, its inverse induces
$\lambda_\iota\colon L\injects S^\#$ with $\lambda_\iota\circ\iota=\iota_S$.
The inclusion $L\subset S^\#$ gives the module injection $H_\iota=L/S\hookrightarrow A_S^\sharp$. Its pairing is zero modulo $\mathbb Z$ because $L$ is integral, so it defines the form morphism $\bar\lambda_\iota:(H_\iota,0,0)\hookrightarrow A_S$. This is a direct quotient calculation, not an appeal to abelianness of the form category.
If $S$ is even (@def:even-bilinear-form), $L$ is even exactly when this refines to
$\bar{\lambda}_{\iota,q}\colon(H_\iota,0)\injects A_{S,q}$.
:::

::: {.theorem #thm:nikulin-gluing title="Nikulin's gluing correspondence"}

Let $S$ be an even (@def:even-lattice) lattice.
Let $\operatorname{Over}^{\mathrm{ev}}(S)$ be the poset (@def:preorder-category) of even overlattice (@def:overlattice) morphisms $S\injects L$, ordered by morphisms over $S$.
Let $\operatorname{IsoSub}(A_{S,q})$ be the poset of isotropic (@def:orthogonal-complement) quadratic subobjects (@def:subobject-relation)
$h_q\colon(H,0)\injects A_{S,q}$, ordered by factorization.
Then
$$
\operatorname{Over}^{\mathrm{ev}}(S)
\isoto
\operatorname{IsoSub}(A_{S,q})
$$
as posets [@Nik80, §1.4].

For $h_q$ with bilinear monomorphism $h\colon H\injects A_S^\sharp$, let
$\pi_S\colon S^\#\twoheadrightarrow A_S^\sharp$ be the cokernel (@def:kernel-cokernel) morphism.
The corresponding overlattice is the pullback (@def:pullback-square) in $\bZ\text{-}\mathbf{Mod}$

\begin{tikzcd}
L_h \arrow[r] \arrow[d] & S^\# \arrow[d,"\pi_S"] \\
H \arrow[r,hook,"h"'] & A_S^\sharp .
\end{tikzcd}

It fits into
$$
0\too S\too L_h\too H\too0.
$$

Let
$$
\kappa_h\colon
H^{\perp_{A_S}}
\injects
A_S
$$
be the right orthogonal-complement kernel (@def:kernel-cokernel) of the underlying isotropic bilinear subobject $h\colon(H,0)\injects A_S$.
Since $h$ is isotropic, the universal property of the orthogonal-complement kernel gives the unique monomorphism
$$
\lambda_h\colon(H,0)\injects H^{\perp_{A_S}},
\qquad
\kappa_h\circ\lambda_h=h.
$$
The underlying quotient is $H^\perp/H\simeq A_{L_h}^\sharp$, with its induced bilinear and quadratic forms. The coefficient module must also be specified. Write $W_b(S)=\frac1{N_b(S)}\mathbb Z/\mathbb Z$ and let
$j:W_b(L_h)\hookrightarrow W_b(S)$ be the inclusion. With $H^\perp$ retaining the inherited value module $W_b(S)$, the actual categorical statement is
\[
\operatorname{coker}_{\mathbf{BilMod}_{\mathbb Z}}(\lambda_h)
 \simeq j_*A_{L_h}.
\]
Recover $A_{L_h}$ by restricting the descended pairing to the submodule generated by its values, namely $W_b(L_h)$. Likewise the usual quadratic quotient has the inherited coefficient module before restricting to the values of $A_{L_h,q}$; this is not an implicit identification of distinct variable-value objects.
Moreover,
$$
[L_h:S]=\cardinality{H},
\qquad
\disc{L_h}=\frac{\disc{S}}{\cardinality{H}^2}.
$$
The natural $\Orth(S)$-actions on the two posets are intertwined by this correspondence.
:::

::: {.proof}

For an overlattice $\iota\colon S\injects L$, the morphism $\bar{\lambda}_\iota\colon H_\iota\injects A_S$ is isotropic precisely because the rational extension of the form on $S$ restricts to an even integral form on $L$.
If $S\xrightarrow{\iota_1}L_1\xrightarrow{f}L_2$ is a morphism of overlattices, functoriality of cokernels gives the unique morphism
$\bar{f}\colon H_{\iota_1}\too H_{\iota_2}$ satisfying
$\bar{\lambda}_{\iota_2}\circ\bar{f}=\bar{\lambda}_{\iota_1}$.
Thus the construction is order-preserving.

Conversely, the displayed pullback defining $L_h$ has kernel $S$ and cokernel $H$.
Isotropy of $h$ is exactly the condition that the rational extension of the form on $S$ restrict to an even integral form on $L_h$.
The two constructions are inverse by the universal properties of the cokernel and pullback.

The preimage of $H^\perp$ in $S^\#$ is exactly $L_h^\#$: pairing integrally with $L_h$ is the annihilator condition on $H=L_h/S$. Therefore $H^\perp/H=L_h^\#/L_h$ with the same rational pairing modulo $\mathbb Z$. The mixed pairings of $H$ with $H^\perp$ vanish, so @prop:bilmod-cokernels gives the cokernel with unchanged value module $W_b(S)$, namely $j_*A_{L_h}$. The projection has module kernel $H$ and zero value kernel; hence $(H,0,0)$ is its actual categorical kernel. This proves the kernel–cokernel assertion directly. Perfectness of $A_{L_h}$ shows its pairing values generate $W_b(L_h)$: the annihilator of their subgroup would otherwise annihilate a nonzero element of the dual. Equivalently, a finite perfect pairing has value denominator equal to the exponent of its group. The quadratic quotient descends because $q(H)=0$ and the mixed polar terms vanish. A quadratic morphism killing $H$ factors uniquely through $H^\perp/H$, which is the corresponding universal property with the stated coefficient module.

For example, an even unimodular overlattice of a lattice with nonzero discriminant has $A_{L_h}=(0,0,0)$, whereas the inherited-value cokernel is $(0,W_b(S),0)$. Omitting the coefficient pushforward would falsely identify these different objects.
The index (@def:index) equality follows from the exact (@def:exact-complex) sequence
$$
0\to S\to L_h\to H\to0,
$$
and
$\abs{\disc{S}}=[L_h:S]^2\abs{\disc{L_h}}$.
Equivariance under $\Orth(S)$ follows from functoriality of $S\mapsto(S^\#,A_S,q_S)$.
:::

::: {.construction #cons:embedding-gluing-data title="Gluing data of a primitive embedding" defines="gluing data; $h_{S,q}$; $h_{T,q}$; $\gamma_q$"}

Let $\iota_S\colon S\injects L$ be a primitive embedding (@def:primitive-embedding) of even (@def:even-bilinear-form) lattices with $L$ even, and let
$\iota_T\colon T\injects L$ represent its orthogonal complement.
Then $j\definedas\iota_S\perp\iota_T\colon S\perp T\injects L$ is an even overlattice (@def:overlattice), with cokernel (@def:kernel-cokernel) sequence
$$
0\too S\perp T\xrightarrow{j}L\too H_j\too0.
$$
Let $h_{j,q}\colon(H_j,0)\injects A_{S,q}\perp A_{T,q}$ be its isotropic (@def:orthogonal-complement) quadratic subobject (@def:subobject-relation) from @thm:nikulin-gluing.

Primitivity implies that the two projections of $h_{j,q}$ are monomorphisms.
Write the induced quadratic subobjects as
$$
h_{S,q}\colon H_{S,q}\injects A_{S,q},
\qquad
h_{T,q}\colon H_{T,q}\injects A_{T,q}.
$$
Then there is a unique isometry $\gamma_q\colon H_{S,q}\isoto H_{T,q}(-1)$ whose graph is $h_{j,q}$.
Thus the gluing construction attached to $\iota$ is $(h_{S,q},h_{T,q},\gamma_q)$.

The index (@def:index)/discriminant relation gives
$$
\abs{\disc{T}}
=
\frac{\abs{\disc{L}}\,\cardinality{H_j}^2}{\abs{\disc{S}}}.
$$
If $L$ is unimodular, the two projections are isomorphisms (@def:isomorphism-of-objects) and $A_{S,q}\isoto A_{T,q}(-1)$.
This is the primitive-embedding gluing construction of [@Nik80, §1.4--1.5].
:::

## Finite-index sublattices and their characters {#sec-sublattice-characters}

::: {.proposition #prop:sublattice-gluing-character-pairing title="The characters and the gluing subgroup of a finite-index inclusion"}

Let $S\subset T$ have finite index, where $T$ is a nondegenerate integral lattice and $S$ has the restricted form. Put $H=T/S$. With $T$ fixed, $S$ determines the finite subgroup of $\operatorname{Hom}(T,\QQ/\ZZ)$ consisting of characters vanishing on $S$. With $S$ fixed, $T$ determines the subgroup $H\subset A_S=S^\sharp/S$ by @def:overlattice. It is isotropic for the discriminant bilinear form and, if $T$ is even, for the quadratic refinement. The two classifying subgroups are in perfect duality by
$$
(S^\sharp/T^\sharp)\times(T/S)\longrightarrow\QQ/\ZZ,
\qquad ([x],[t])\longmapsto (x,t)\bmod\ZZ.
$$
:::

::: {.proof}

Pullback along $T\to H$ identifies $H^\dagger=\operatorname{Hom}(H,\QQ/\ZZ)$ with the characters of $T$ that vanish on $S$. Evaluation recovers $S$ as their common kernel by finite biduality (@prop:torsion-duality-exact). Conversely a finite subgroup $D\subset\operatorname{Hom}(T,\QQ/\ZZ)$ is the full character subgroup of its common kernel: choose $n$ annihilating $D$ and apply finite biduality and exactness to $D\subset(T/nT)^\dagger$. This gives an inclusion-reversing correspondence and uses only the additive group of $T$.

The rational pairing identifies $T_\QQ$ with its linear dual. Every character of $H$ pulls back to a character of $T$ and lifts, on a basis of $T$, to a rational linear functional. Its representing vector belongs to $S^\sharp$ because the character vanishes on $S$. Two such vectors represent the same character precisely when their difference belongs to $T^\sharp$. Thus $[x]$ represents the character $[t]\mapsto(x,t)\bmod\ZZ$. Under an isometry $u\colon(T,S)\to(T',S')$, its image $[u(x)]$ represents the character carried to $T'/S'$ by composition with the inverse of the induced isomorphism $T/S\to T'/S'$. This follows from $(u(x),u(t))=(x,t)$. On the gluing side, it is the discriminant pairing of $A_S$ against $H$: its annihilator in $A_S$ is $H^\perp=T^\sharp/S$. Thus $A_S/H^\perp\cong H^\dagger$ while $H^\perp/H\cong A_T$ by the gluing correspondence (@thm:nikulin-gluing in the even case).

For a chain $S\subset T\subset L$ of finite-index inclusions of integral lattices, $T/S\subset L/S\subset A_S$ is a flag of bilinearly isotropic subgroups. Dualizing $0\to T/S\to L/S\to L/T\to0$ gives
$$
0\to T^\sharp/L^\sharp\to S^\sharp/L^\sharp\to S^\sharp/T^\sharp\to0.
$$
The last arrow restricts characters from $L/S$ to $T/S$. In particular the two descriptions commute with passage to an intermediate lattice.
:::

## Integral lattice squares and their zeroth groups

All objects in the following squares constructions are nondegenerate even symmetric integral $\ZZ$-lattices, including zero. This is a specified subcategory of the bilinear categories used earlier in the chapter.

::: {.definition #def:lattice-square-models title="Rational and integral orthogonal square models"}

For a commutative square of isometric embeddings with corners
$$
\begin{matrix}
A&\longrightarrow&B\\
\downarrow&&\downarrow\\
C&\longrightarrow&D,
\end{matrix}
$$
identify the images in $D_{\QQ}$. In the *rational orthogonal model* the distinguished squares satisfy
$$
D_{\QQ}=A_{\QQ}\perp(B_{\QQ}\ominus A_{\QQ})
                  \perp(C_{\QQ}\ominus A_{\QQ}),
$$
where $\ominus$ means the orthogonal complement of the indicated nondegenerate subspace. The *integral orthogonal pushout model* additionally requires $B\cap C=A$ and $B+C=D$ as abelian groups. Both directions of arrows may be arbitrary isometric embeddings; the *primitive integral model* restricts every arrow to a primitive isometric embedding. Denote their zeroth squares groups by $K_0^{\square,\mathrm{rat}}$, $K_0^{\square,\mathrm{int}}$ and $K_0^{\square,\mathrm{prim}}$.
:::

These are squares categories in the sense of [@CKMZ26, Definitions 1.1 and 1.3]. For example, pasting along $A\subset B\subset E$ successively adds the orthogonal complements $B_{\QQ}\ominus A_{\QQ}$ and $E_{\QQ}\ominus B_{\QQ}$; their sum is $E_{\QQ}\ominus A_{\QQ}$. The other direction is identical. Integral pushouts are closed under pasting, primitive embeddings under composition, and all three conditions under orthogonal sum. Zero is initial in both arrow categories. The two ordinary orthogonal-sum squares with bottom-right corner $X\perp Y$ satisfy the additional hypothesis of that paper's Theorem 3.1. Thus these groups have generators $[L]$ and relations
$$
[0]=0,\qquad [A]+[D]=[B]+[C].
$$
In particular $[X\perp Y]=[X]+[Y]$. Orthogonal sum is not being asserted to be a categorical coproduct.

::: {.proposition #prop:lattice-squares-rationalization-index title="Rationalization and the exact integral index defect"}

Let $\operatorname{GW}_{\perp}(\QQ)$ denote the group completion of rational nondegenerate symmetric forms under orthogonal sum, before taking the Witt quotient. Then
$$
K_0^{\square,\mathrm{rat}}\cong\operatorname{GW}_{\perp}(\QQ).
$$
For any rational distinguished square put $A'=B\cap C$, $D'=B+C$, and
$\delta_p(L)=v_p(|\det L|)$. Then
$$
\delta_p(B)+\delta_p(C)-\delta_p(A)-\delta_p(D)
=2\ell_p(D/D')-2\ell_p(A'/A),
$$
where $\ell_p(F)=v_p(|F|)$. Thus $\delta_p$ is additive on the integral models.
:::

::: {.proof}

Rationalization respects the displayed square relation by orthogonal decomposition. A finite-index inclusion $P\subset L$ occurs in the rational distinguished square $(0,P,0,L)$, so $[P]=[L]$. Two even lattices in one rational formed space have a common finite-index sublattice, their intersection. Every rational formed space admits an even lattice, by multiplying a rational basis by a sufficiently divisible even integer. Choosing any such lattice gives a well-defined additive inverse to rationalization.

For the defect formula, the sequence
$$
0\longrightarrow A'\xrightarrow{(i,-j)}B\oplus C
\longrightarrow D'\longrightarrow0
$$
is exact in free abelian groups. In rational bases $a,b,c$ for the three orthogonal pieces, the determinant-line isomorphism uses kernel basis $(a,-a)$ and target lifts $(a,0),(b,0),(0,c)$. Its determinant is $\pm1$; the Gram products on both sides have the $a$-block twice and the other two blocks once. Passing to integral bases preserves this equality, because the exact sequence splits as abelian groups. Hence
$$
|\det B|\,|\det C|=|\det A'|\,|\det D'|.
$$
The index-squared determinant formulas for $A\subset A'$ and $D'\subset D$ give the asserted signs and coefficients.
:::

Thus $U$ and $U(2)$ coincide in the rational model despite discriminant orders one and four. Conversely an arbitrary module pushout need not be a rational orthogonal square: the two coordinate lines in the Gram matrix $\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$ give determinant three, while their orthogonal sum has determinant four.

::: {.example #ex:primitive-glue-discriminant-loss title="Primitive cuts with the same pieces and abstract glue"}

Set $S=U(4)\perp U(2)$, $T=U(4)$, and $P=S\perp T$, with hyperbolic bases $e_i,f_i$. The even index-two overlattices
$$
L_1=P+\ZZ(e_1+e_3)/2,\qquad
L_2=P+\ZZ(e_2+e_3)/2
$$
have the same abstract glue group $\ZZ/2$. In both, $S,T$ are primitive mutual orthogonal complements: the two projections of the glue subgroup to $A_S,A_T$ are injective.

In the four affected coordinates the cross-pairing matrix is
$\left(\begin{smallmatrix}a/2&2\\0&4\end{smallmatrix}\right)$, for $a=4,2$ respectively. Its Smith factors are $(2,4)$ and $(1,4)$; independent changes of the two isotropic bases therefore give
$$
L_1\cong U(2)\perp U(4)\perp U(2),\qquad
L_2\cong U\perp U(4)\perp U(4).
$$
Their discriminant groups are $(\ZZ/2)^4\oplus(\ZZ/4)^2$ and $(\ZZ/4)^4$, although both determinants are $-256$. Thus the embedded isotropic subgroup $H\hookrightarrow q_S\perp q_T$, whose reduction is $H^\perp/H$, is necessary to recover the glued discriminant form; the abstract group $H$ is insufficient. This uses the even symmetric gluing convention of [@Nik80, Prop. 1.4.1 and §1.5].
:::

::: {.lemma #lem:even-genus-hyperbolic-stability title="One hyperbolic plane removes an even genus ambiguity"}

If two even integral lattices have equal ordered signatures and isomorphic discriminant quadratic forms, then their orthogonal sums with $U$ are integrally isometric.
:::

::: {.proof}

The hypotheses determine the genus [@Nik80, Cor. 1.9.4]. If the common rank is $r$, each primary discriminant group has at most $r$ generators, being a cokernel of an $r$-by-$r$ Gram matrix. Adding $U$ makes the lattices indefinite of rank $r+2$ without changing their discriminant form. Nikulin's Theorem 1.14.2 applies: the odd-prime rank bounds hold and its exceptional rank-equals-length case at two does not occur. The genus is therefore a single isometry class. This also covers lattices already known to be in the same genus.
:::

::: {.theorem #thm:integral-lattice-squares-k0 title="The full global group, for arbitrary and primitive arrows"}

Put $\mathcal V=\bigoplus_{p\ \mathrm{prime}}\ZZ$, let
$d(L)=(\delta_p(L))_p$, and let
$\bar d:\operatorname{GW}_{\perp}(\QQ)\to\mathcal V/2\mathcal V$ be determinant-valuation parity. Then rationalization and exact determinant valuations induce canonical isomorphisms
$$
K_0^{\square,\mathrm{prim}}
\cong K_0^{\square,\mathrm{int}}
\cong
\operatorname{GW}_{\perp}(\QQ)\times_{\mathcal V/2\mathcal V}\mathcal V.
$$
:::

::: {.proof}

First work in the primitive model. For a pair $X=(L,\phi)$ with $\phi:L\twoheadrightarrow\mathbf F_p$, set
$f(X)=[\ker\phi]-[L]$, and write $X+Y$ for orthogonal sum with the sum of the characters. For three pairs $X,Y,Z$, the coordinate inclusions form a distinguished primitive square with corners
$$
\ker\phi,\quad\ker(\phi+\psi),\quad
\ker(\phi+\chi),\quad\ker(\phi+\psi+\chi).
$$
Every inclusion is primitive as the kernel of a coordinate projection onto a free group. The intersection is $\ker\phi$. For a vector $(l,m,n)$ in the last kernel, choose $l_1$ with $\phi(l_1)=-\psi(m)$ and write it as $(l_1,m,0)+(l-l_1,0,n)$; this proves the pushout condition. Rationally the orthogonal complements are the separate coordinate spaces. Subtracting the ambient orthogonal-sum relations gives
$$
f(X+Y+Z)+f(X)=f(X+Y)+f(X+Z). \tag{*}
$$

For any fixed $Y=(M,\psi)$, choose $X=(\langle a\rangle,\phi)$ with $a=2p^N$ and $\phi(e)=1$, for sufficiently large $N$. We claim $f(X+Y)=f(X)$. Over $\ZZ_p$, lift $\psi$ to $\lambda:M_p\to\ZZ_p$, and let $v\in M_{\QQ_p}$ be its metric dual; put $c=v^2$. Choose $N$ so that $av\in p^3M_p$, hence $ac\in p^3\ZZ_p$. With
$$
w=e-\tfrac a2v,\qquad u=1+\tfrac a4c
$$
one has $w\equiv e\pmod p$, $u\equiv1\pmod p$, and $w^2=au$. Reflection in $w$ satisfies
$$
r_w(e)=e-\frac2u w,\qquad r_w(y)=y+\frac{\lambda(y)}u w.
$$
These formulas and $r_w^2=1$ show it is integral, including at $p=2$. The isometry $r_wr_e$ sends $e$ to $e$ and $y$ to $y+\lambda(y)e$ modulo $p$. It identifies the completed kernels of $\phi+\psi$ and $\phi$. Hence $\ker(\phi+\psi)$ and $(\ker\phi)\perp M$ are in the same global genus: at all other primes their index-$p$ kernels are the full modules, and their real spaces agree. By @lem:even-genus-hyperbolic-stability they become integrally isometric after adding $U$, proving the claim. One sufficiently large $N$ works simultaneously for finitely many pairs.

Choose such $X$ for $Y$ and $2Y$. Applying (*) with base $Y$ and other terms $X,Y$ gives $f(2Y)=f(Y)$. Applying (*) next with bases $X$ and $Y$ gives
$$
f(2X+Y)+f(X)=f(2X)+f(X+Y),\qquad
f(2X+Y)+f(Y)=2f(X+Y).
$$
Thus $f(X+Y)=f(Y)$, and symmetry gives $f(X)=f(Y)$. Denote the universal class by
$$
\eta_p=[\langle2p^2\rangle]-[\langle2\rangle].
$$
A composition series of $L/P$ now gives, for every finite-index inclusion,
$$
[P]-[L]=\sum_p v_p([L:P])\eta_p. \tag{**}
$$
This is an equality of object classes derived using primitive squares; the finite-index inclusions themselves are not being called primitive arrows.

The displayed map in the theorem is well-defined by @prop:lattice-squares-rationalization-index, with $\eta_p\mapsto(0,2e_p)$. If $[L]-[M]$ maps to zero, equality in rational group completion permits a common rational orthogonal stabilizer. Choose an even lattice in it, add that lattice to both sides, and transport the resulting lattices into one rational formed space. Their intersection $P$ has finite index in both. Equal determinant valuations give equal prime valuations of these indices by the index-squared formula; (**) proves equality of their classes. This proves injectivity in the primitive model. Surjectivity follows by choosing even lattices for a difference of rational forms and correcting its determinant vector by a finite sum of the $\eta_p$; parity makes the correction integral.

All primitive distinguished squares are also distinguished in the arbitrary-arrow model. The same invariant is defined there, and the preceding isomorphism factors through its natural surjective map on zeroth groups. Both maps must therefore be isomorphisms.
:::

In particular lattices in one genus have the same squares class, and the two lattices of @ex:primitive-glue-discriminant-loss coincide in both integral models. The loss of their discriminant groups is not removed by restricting the arrows to primitive embeddings.

::: {.question #qst:lattice-scissors-squares title="Which enhanced cuts retain embedded integral glue?"}

The two square constructions, their index defect and their full zeroth groups are determined in @prop:lattice-squares-rationalization-index and @thm:integral-lattice-squares-k0. A primitive orthogonal cut $S\perp S^\perp\subset L$ can still have finite glue; retaining only its index or abstract glue group cannot recover the discriminant form by @ex:primitive-glue-discriminant-loss.

Construct and analyze a square or correspondence category that retains the embedded isotropic discriminant subgroup and the compatibility of this embedding under successive cuts. Specify its objects, horizontal and vertical maps, distinguished squares, and the pullbacks expressing common refinements. Determine its comparison with isotropic reduction of linking forms and with local Jordan data. In particular identify exactly which retained data survive the proposed relations and group completion; the unweighted integral relations already computed above cannot retain the full constituent polynomial. The separate obstruction from orthogonal-sum stabilization in @prop:integral-form-monoidal-k0 must also be addressed, rather than identifying an actual discriminant form with its group-completed class.
:::

## Jordan constituents and higher Grothendieck--Witt groups {#sec-jordan-higher-gw}

::: {.notation #not:jordan-scales defines="Jordan scale; J(L)" title="Odd-prime Jordan constituents"}

For an odd prime $p$, write a Jordan decomposition of a nondegenerate integral symmetric $\ZZ_p$-lattice as
$$
L\cong\mathop{\perp}_{j\ge0}U_j(p^j).
$$
Only finitely many unimodular constituents $U_j$ are nonzero. Put $r_j=\operatorname{rk}U_j$ and $(-1)^{e_j}=(\det U_j/p)$, with $e_j=0$ if $r_j=0$. The local isometry class is determined by $(r_j,e_j)_j$ [@CS10, Chapter 15, §7, Theorem 9]. Its orthogonal-sum group completion is
$$
\ZZ[t]\oplus\mathbf F_2[t],\qquad
L\longmapsto(R(t),E(t))=\left(\sum r_jt^j,\sum e_jt^j\right).
$$
Equivalently $J(L)=\sum[U_j]t^j$ has coefficients in the isometry-class monoid of unimodular forms. This includes the original $p=3$ question. The construction on objects does not choose functorial summands.
:::

::: {.theorem #thm:odd-jordan-square-quotient title="Exactly which odd-prime constituents survive the integral squares"}

Fix odd $p$. The universal additive quotient of the full local isometry class compatible with either integral square model is $\ZZ^2\oplus(\ZZ/2)^2$. An explicit quotient map is
$$
(R,E)\longmapsto
\left(
R(1),R'(1),E(1),
\frac{R(p)-R(1)-(p-1)R'(1)}4+\sum_{j\ \mathrm{odd}}e_j\bmod2
\right).
$$
The quotient depending only on Jordan ranks is
$\ZZ[t]/(t-1)^2\cong\ZZ^2$, detected by rank and determinant valuation.
:::

::: {.proof}

Every local class is realized by global even rank-one summands with unit coefficients representing the two residue square classes. Thus the asserted local group completion is generated by actual global classes. The division by four is integral since $p^j\equiv1+j(p-1)\pmod4$. The first two coordinates are additive on integral squares. The third is the unit determinant square class. The last follows from the additive rational invariant
$$
\operatorname{excess}_p(L)
=R(p)-R(1)+4\sum_{j\ \mathrm{odd}}e_j\pmod8
$$
[@CS10, Chapter 15, §§5.1--6.2], together with additivity of $(p-1)R'(1)$. Rational square relations give the required rational isometry.

To prove that these are all surviving invariants, use the primitive coordinate square $A=\ZZ a$, $B=\ZZ a+\ZZ b$, $C=\ZZ a+\ZZ c$, with ambient Gram matrix
$$
G_p=\begin{pmatrix}
2p^2&2p&2p\\
2p&2(p-1)&2\\
2p&2&2(p-1)
\end{pmatrix}.
$$
In the rational basis $a,b-a/p,c-a/p$ it is $\operatorname{diag}(2p^2,2(p-2),2(p-2))$, so the square is positive definite and rationally orthogonal; its coordinate modules give the primitive integral pushout. Its Jordan rank polynomials are
$$
R_A=t^2,\quad R_B=R_C=1+t^2,\quad R_D=1+2t.
$$
Indeed $B,C$ have determinant valuation two and rank one modulo $p$; $D$ has determinant $8p^2(p-2)^2$ and rank one modulo $p$, so the remaining two valuations are one each. Hence its full difference is $h=(-(t-1)^2,F)$ for a sign polynomial $F$.

Scaling the square by $p^m$ gives $t^mh$. Scaling it by a nonsquare unit changes $(R,E)$ to $(R,E+\bar R)$; subtracting gives $(0,1+t^2)$, and all its shifts. Every element in the kernel of the displayed quotient map has $R=(t-1)^2g$. Subtract shifts of $h$ to reduce it to $(0,E')$. The remaining conditions say that the sums of the even and odd coefficients of $E'$ both vanish, exactly divisibility by $1+t^2$. The shifts just constructed therefore generate the full kernel. The quotient map is onto using $(1,0),(t-1,0),(0,1),(0,t)$. For ranks alone the same square and its shifts generate $(t-1)^2\ZZ[t]$, while rank and determinant valuation show no larger relation subgroup is possible.
:::

::: {.example #ex:dyadic-jordan-symbol-isometry title="A scale-wise constituent polynomial is not invariant at two"}

For $A=\operatorname{diag}(1,2)$ and
$P=\left(\begin{smallmatrix}1&-2\\1&1\end{smallmatrix}\right)$,
one has $P^{\mathsf T}AP=\operatorname{diag}(3,6)$ and $\det P=3\in\ZZ_2^\times$. Multiplying by two gives even lattices
$$
2\langle1\rangle\perp4\langle1\rangle
\cong2\langle3\rangle\perp4\langle3\rangle.
$$
The displayed unimodular rank-one constituents are not isometric, since $3$ is not a dyadic unit square. Their group-completed classes still differ, detected by determinant square class. Thus the raw scale-wise polynomial is not well-defined at two even before imposing square relations.
:::

::: {.theorem #thm:dyadic-jordan-square-quotient title="The full dyadic local quotient"}

The universal additive quotient of the full dyadic isometry class under the integral square relations, with either arrow convention, is
$$
Q_2^\square\cong\ZZ^2\oplus\ZZ/4\oplus\ZZ/2.
$$
It is detected by rank, exact determinant valuation, the unit determinant modulo eight, and the rational $2$-signature. The quotient depending only on Jordan ranks and types I/II is $\ZZ^2$, detected by rank and determinant valuation.
:::

::: {.proof}

Write $H=U$, $V_2=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$ and
$x_{j,u}=[\langle2^ju\rangle]$, $x_j=x_{j,1}$, for $j\ge1$ and $u=1,3,5,7$ modulo eight. Dyadic block decomposition and adjoining an odd rank-one block to diagonalize a positive-scale even unimodular block show that $[H],[V_2],x_{j,u}$ generate the local group completion [@AGM20, Lemmas 3.1 and 4.1].

Put $a_j=x_{j,3}-x_j$, $b_j=x_{j,5}-x_j$, $c_j=x_{j,7}-x_j$. Splitting the unit vector $e+2f$ in $\langle u,v\rangle$ gives the unit classes $u+4,v+4$ modulo eight, hence $2b_j=0$ and $c_j=a_j+b_j$. Unimodular classification gives $\langle1,1,1,1\rangle\cong\langle3,3,3,3\rangle$ (equal rank, type, determinant and oddity), so $4a_j=0$. The integral dyadic basis
$$
e+f,\quad(-2ve+uf)/(u+2v)
$$
in $\langle2^ju,2^{j+1}v\rangle$ has determinant one and norms
$2^j(u+2v),2^{j+1}uv/(u+2v)$. Taking $(u,v)=(1,1),(1,3)$ gives
$$
a_{j+1}=-a_j,\qquad b_{j+1}=b_j+2a_j.
$$
Thus all unit differences are generated by $a=a_1$, $b=b_1$, with $4a=2b=0$.

Use the primitive coordinate squares with ambient matrices
$$
G_1=\begin{pmatrix}4&2&2\\2&2&1\\2&1&2\end{pmatrix},
\qquad
G_2=2\begin{pmatrix}4&2&2\\2&3&1\\2&1&3\end{pmatrix}.
$$
In the basis $a_0,b_0-a_0/2,c_0-a_0/2$ they are respectively
$\operatorname{diag}(4,1,1)$ and $\operatorname{diag}(8,4,4)$, verifying rational orthogonality and positivity. Their Smith valuations are

| Square | $A$ | $B,C$ | $D$ |
|---|---|---|---|
| $G_1$ | $(2)$ | $(1,1)$ | $(0,0,2)$ |
| $G_2$ | $(3)$ | $(1,4)$ | $(1,3,3)$ |

These follow from determinants and the gcds of entries and two-by-two minors. Their rank differences are
$f_1=2(t-1)^2$ and $f_2=-t(2t+1)(t-1)^2$.
Scaling and using $f_2+t^2f_1=-t(t-1)^2$ expresses every $x_j$ in the subgroup generated by $x_1,x_2,a,b$. In the first square $B,C\cong\langle2,2\rangle$ and
$D_{\ZZ_2}\cong V_2\perp\langle4/3\rangle\cong V_2\perp\langle12\rangle$, so
$$
[V_2]=4x_1-2x_2-a_2.
$$
In $H\perp\langle2\rangle$, the span of $e+z,f+z$ has Gram matrix
$\left(\begin{smallmatrix}2&3\\3&2\end{smallmatrix}\right)$, isometric to $V_2$; its orthogonal line has square class $10$. Hence $[H]=[V_2]+b$. This proves a surjection
$\ZZ\langle x_1,x_2\rangle\oplus(\ZZ/4)\langle a\rangle\oplus(\ZZ/2)\langle b\rangle\to Q_2^\square$.

For injectivity use $(r,d,u,\sigma_2)$, where $\det L=2^du$, $u\in(\ZZ/8)^\times$, and $\sigma_2$ is computed in a rational diagonalization by summing the odd parts and adding four for each coefficient $2^ku$ with odd $k$ and $u\equiv\pm3\pmod8$. This rational invariant is additive [@AGM20, §3]; it is not the oddity of a chosen Jordan symbol. Rational isometry and the integral determinant identity show all four coordinates descend. The free coordinates of $x_1,x_2$ are $(1,1),(1,2)$. On the torsion generators,
$$
(u(a),\sigma_2(a))=(3,6),\qquad
(u(b),\sigma_2(b))=(5,0).
$$
Thus $6i=0\pmod8$ forces the coefficient of $a$ to vanish modulo four, and $5^j=1\pmod8$ forces that of $b$ to vanish modulo two. The surjection is injective.

For the rank-only assertion, the realizable rank-polynomial group is
$P_2=2\ZZ\oplus t\ZZ[t]$: the scale-zero constituent of an even lattice is even unimodular. The relations just displayed and their shifts generate
$(t-1)^2P_2$, exactly the kernel of $f\mapsto(f(1),f'(1))$. This map is onto using $2t-t^2$ and $t^2-t$. Types add no further group-valued invariant: adding an odd rank-one constituent at every occupied positive scale makes both lattices with a fixed rank polynomial type I at those scales; scale zero is already type II. Cancellation in the target group therefore removes dependence on type. Every square used here has primitive arrows, whereas the detecting invariants hold for all integral squares, proving the assertion for both conventions.
:::

### A canonical graded functor and a finite-congruence higher theorem

::: {.definition #def:orthogonal-sum-spectrum title="The orthogonal-sum group-completion spectrum"}

For a symmetric monoidal isometry groupoid $\mathcal C$, let $E^\perp(\mathcal C)$ be the connective spectrum associated to the group completion of the $E_\infty$-space $B\mathcal C$ under orthogonal sum. This construction retains all isometries before group completion. It is not an unspecified exact-category Grothendieck--Witt theory for forms whose adjoints fail to be integral isomorphisms.
:::

For odd $p$, let $\mathcal C$ be the groupoid of finite free $\ZZ_p$-modules with integral symmetric form nonsingular over $\QQ_p$ and all integral isometries. Let $\mathcal D$ be the groupoid of finite-support sequences of nondegenerate symmetric $\mathbf F_p$-spaces, with componentwise isometries.

::: {.proposition #prop:canonical-jordan-graded-functor title="Intrinsic Jordan graded spaces and the exact congruence kernels"}

The formulas
$$
L(i)=\{x\in L:b(x,L)\subset p^i\ZZ_p\},\quad
F_i=(L(i)+pL)/pL,\quad V_i=F_i/F_{i+1},
$$
with
$$
\beta_i(\bar x,\bar y)=p^{-i}b(x,y)\bmod p
\quad(x,y\in L(i))
$$
define a symmetric monoidal functor $J_{\rm gr}:\mathcal C\to\mathcal D$, inducing a bijection on isometry-class monoids.

For $G_n(L)=\operatorname{im}(O(L)\to GL(L/p^nL))$, the induced sequence
$$
1\longrightarrow N_n(L)\longrightarrow G_n(L)
\longrightarrow\prod_i O(V_i,\beta_i)\longrightarrow1
$$
is exact, with $N_n(L)$ a finite $p$-group. These are reductions of actual isometries, not all solutions of a degenerate Gram equation modulo $p^n$.
:::

::: {.proof}

Changing a lift by an element of $pL\cap L(i)$ changes the scaled pairing by a multiple of $p$, since the other argument belongs to $L(i)$; a change in $L(i+1)$ does so by definition. This proves well-definedness. In any Jordan decomposition,
$$
L(i)=\bigoplus_a p^{\max(0,i-a)}U_a,\quad
F_i=\bigoplus_{a\ge i}U_a/pU_a,\quad
(V_i,\beta_i)\cong(U_i/pU_i,\bar b_i).
$$
Thus the forms are nonsingular. The construction uses only the pairing, so is natural under every isometry and under orthogonal sum. Odd-prime constituent classification gives the bijection on isometry classes; any finite list of residue forms lifts by lifting symmetric Gram matrices with unit determinants.

Every residue isometry of a unimodular Gram matrix lifts integrally. Indeed, if $P_m^{\mathsf T}AP_m=A+p^mE$, replace $P_m$ by $P_m(I+p^mX)$ with
$X=-\tfrac12A^{-1}E\bmod p$; this corrects the error modulo $p^{m+1}$. The compatible corrections converge in $\ZZ_p$. Apply this blockwise in a chosen Jordan decomposition to prove surjectivity on automorphism groups.

At level one, an isometry in the kernel preserves $F_\bullet$ and acts identically on every graded quotient. In a filtration-adapted basis it belongs to a finite unitriangular $p$-group. For general $n$, the kernel of $GL(L/p^nL)\to GL(L/pL)$ has a filtration by additive matrix groups over $\mathbf F_p$. Combining the two observations gives the asserted finite $p$-kernel. The full integral kernel is their inverse limit as a profinite group, because the integral isometry group is closed in $GL(L)$.
:::

::: {.example #ex:jordan-summands-not-functorial title="An isometry moves every choice of a Jordan complement"}

For $L=\langle1\rangle\perp\langle p\rangle$, choose $u\in\ZZ_p$ with $u^2=1-p$ and $u\equiv1\pmod p$, using Hensel's lemma. Then
$$
g=\begin{pmatrix}u&-p\\1&u\end{pmatrix},\qquad
g^{\mathsf T}\operatorname{diag}(1,p)g=\operatorname{diag}(1,p).
$$
It is trivial on the two graded forms but sends the line spanned by $e_1+ce_2$ modulo $p$ to the line spanned by $e_1+(c+1)e_2$. Hence no complement to $F_1=\mathbf F_pe_2$ is invariant under all isometries, and no Jordan splitting can be chosen naturally on this groupoid. More generally $u^2=1-pv^2$ realizes each lower unipotent matrix modulo $p$. Together with the independent sign changes, this gives $|G_1(L)|=4p$, whereas the product of the two residue orthogonal groups has order four.
:::

::: {.theorem #thm:jordan-finite-congruence-higher title="All degrees away from $p$ for each finite congruence model"}

Let $\mathcal C_n$ have the same objects as $\mathcal C$ and morphisms given by reductions modulo $p^n$ of actual isometries. For every $n\ge1$,
$$
E^\perp(\mathcal C_n)[1/p]\simeq
\bigoplus_{i\ge0}
E^\perp(\operatorname{Quad}_{\mathrm{nd}}^\simeq(\mathbf F_p))[1/p].
$$
The localization inverts multiplication by $p$; it is not $p$-completion.
:::

::: {.proof}

On each component, @prop:canonical-jordan-graded-functor gives
$BN_n\to BG_n\to B\prod_iO(V_i)$. For a finite $p$-group, positive-degree homology over $\ZZ[1/p]$ vanishes: averaging by $|N_n|^{-1}\sum_{g\in N_n}g$ splits the augmentation, making the trivial group-ring module projective. The group-extension homology spectral sequence therefore shows that $BJ_n$ is a $\ZZ[1/p]$-homology equivalence. It is also a bijection on components.

The group-completion theorem localizes homology at the component monoid; its centrality condition holds for symmetric monoidal groupoids [@MS76, Proposition 1]. Thus the group-completed spaces still have the same $\ZZ[1/p]$-homology. Their iterated bar deloopings do as well, by Künneth and the realization spectral sequence. The associated connective spectra therefore have identical stable ordinary homology after inverting $p$. A nonzero connective cofiber would have a first nonzero homotopy group, detected by stable Hurewicz in that degree, a contradiction. This proves the equivalence with $E^\perp(\mathcal D)[1/p]$. Finally $\mathcal D$ is the filtered union of finite products of the residue-form groupoid. Group completion commutes with these filtered colimits and finite products, giving the displayed coproduct of spectra.
:::

::: {.question #qst:jordan-higher-gw title="The integral higher comparison beyond finite congruence quotients"}

The canonical functor, its exact finite kernels and the all-degrees comparison after inverting $p$ at each finite congruence level are proved in @prop:canonical-jordan-graded-functor and @thm:jordan-finite-congruence-higher. The full constituent polynomial is $\pi_0E^\perp(\mathcal C)$, whereas imposing the integral square relations gives the smaller quotient in @thm:odd-jordan-square-quotient.

Determine the positive-degree groups of the original orthogonal-sum spectrum $E^\perp(\mathcal C)$, with integral isometry groups treated as discrete, and its comparison with full unimodular $\ZZ_p$ Grothendieck--Witt spectra indexed by scale. Determine the $p$-primary congruence contribution and whether a valuation filtration splits or has nontrivial extension data. A discrete group underlying an inverse limit of finite $p$-groups cannot be substituted into the finite-group homology proof, and group completion has not been shown to commute with that inverse limit. Any proposed splitting must account for the moving-summand isometries in @ex:jordan-summands-not-functorial and for the separate relations of the proposed square or enhanced-glue category.
:::

### Orthogonal-sum group completion over the integers

::: {.proposition #prop:integral-form-monoidal-k0 title="The exact integral orthogonal-sum group completion"}

Let $\mathcal M_{\rm ev}$ be the monoid of isometry classes of nondegenerate even integral lattices of arbitrary signature, and $\mathcal Q_{\rm fin}$ the monoid of nondegenerate finite homogeneous quadratic forms with values in $\QQ/2\ZZ$. Write $\mathcal Q_{\rm fin}^{\rm gp}$ for its monoidal group completion and $\operatorname{Br}$ for the additive Brown invariant. There is a canonical isomorphism
$$
\mathcal M_{\rm ev}^{\rm gp}\cong
\{(a,b,d)\in\ZZ^2\times\mathcal Q_{\rm fin}^{\rm gp}:
a-b\equiv\operatorname{Br}(d)\pmod8\},
$$
sending $L$ to $(n_+(L),n_-(L),[q_L])$.

This computes $\pi_0$ of the integral orthogonal-sum spectrum before imposing nonsplit square relations. Equality of the discriminant forms after group completion suffices; equality of the actual discriminant forms is not necessary.
:::

::: {.proof}

Additivity and the signature congruence make the map well-defined. For injectivity, suppose $L,M$ have equal ordered signatures and $[q_L]=[q_M]$ in $\mathcal Q_{\rm fin}^{\rm gp}$. By the definition of monoid group completion, some finite form $q$ satisfies $q_L\perp q\cong q_M\perp q$. Realize $q$ by an even integral lattice $N$: choose a sufficiently large nonnegative signature with difference $\operatorname{Br}(q)$ modulo eight and apply Nikulin's existence Corollary 1.10.2. Then @lem:even-genus-hyperbolic-stability gives
$L\perp N\perp U\cong M\perp N\perp U$, proving equality in the group completion.

For surjectivity write $d=[q_1]-[q_2]$. Choose $s_+,s_-\ge0$ with difference $\operatorname{Br}(q_2)$ modulo eight, then increase both enough that $(s_++a,s_-+b)$ is nonnegative and both total ranks exceed the lengths of the corresponding finite forms. The displayed congruence supplies the condition for $q_1$. The same existence theorem gives lattices of these two signatures and discriminant forms; their difference maps to $(a,b,d)$. The required signature congruence and existence statements are [@Nik80, Thm. 1.3.3 and Cor. 1.10.2].
:::

::: {.example #ex:integral-form-group-completion-loses-genus title="Even local genera can merge under orthogonal-sum stabilization"}

Let $L=U(2)$, $M=\langle2\rangle\perp\langle-2\rangle$, and $C=\langle2\rangle$. Their dyadic genera differ: $L_{\ZZ_2}$ has all norms in $4\ZZ_2$, while $M_{\ZZ_2}$ represents two. Nevertheless
$$
P=\begin{pmatrix}1&0&1\\0&-1&-1\\1&1&1\end{pmatrix},
\quad \det P=1,\quad
P^{\mathsf T}
\begin{pmatrix}0&2&0\\2&0&0\\0&0&2\end{pmatrix}P
=\operatorname{diag}(2,2,-2)
$$
proves $L\perp C\cong M\perp C$. Their actual discriminant refinements differ, but their monoidal classes agree. Thus a group-valued additive invariant of these same objects cannot faithfully retain every integral genus or every actual discriminant form. The fixed-genus groupoid, its individual classes and its stabilizers remain distinct from its group-completed components.
:::

## Gluing integral forms over the finite adèles

::: {.construction #cons:adelic-gluing-genus defines="adelic gluing" title="Adelic gluing in a fixed genus"}

Let $R=\mathcal O_K$ be the ring of integers of a number field. Write $\widehat R=\prod_{v\nmid\infty}R_v$ for the product of its completed local rings, and $\mathbb A_{K,f}=\prod'_{v\nmid\infty}K_v$ for the restricted product with respect to $R_v$. The square of inclusions

\begin{tikzcd}
R \arrow[r] \arrow[d] \arrow[dr,phantom,very near start,"\lrcorner"] & \widehat R \arrow[d] \\
K \arrow[r] & \mathbb A_{K,f}
\end{tikzcd}

is a pullback of commutative rings (@def:pullback-square). Indeed an element of $K$ is integral at every finite place exactly when it lies in $R$. For an integral lattice $L$ whose pairing is nonsingular over $K$, put $V=L\otimes_R K$ and $\widehat L=L\otimes_R\widehat R$. Write $G$ for the orthogonal group of $V$ over $K$. Each $g\in G(\mathbb A_{K,f})$ gives the integral lattice
$$
L_g=V\cap g\widehat L\ \subset V\otimes_K\mathbb A_{K,f}.
$$
Its completion is $g\widehat L$. To see this, choose $0\ne a\in R$ such that $a\widehat L\subset g\widehat L\subset a^{-1}\widehat L$. The finite module $a^{-1}L/aL$ is the product of its localizations at the primes dividing $a$. The submodule specified by $g\widehat L/a\widehat L$ therefore lifts uniquely between $aL$ and $a^{-1}L$. This lift is $L_g$.

A change of integral frames multiplies $g$ on the right by $\Orth(\widehat L)$. A rational isometry multiplies it on the left by an element of $G(K)$. Conversely, an integral isometry between two glued lattices extends over $K$ and identifies their completions. Thus the isometry classes in the genus in $V$ are the double cosets
$$
G(K)\backslash G(\mathbb A_{K,f})/\Orth(\widehat L),
\qquad
\Orth(L_g)=G(K)\cap g\Orth(\widehat L)g^{-1}.
$$
These double cosets describe precisely the classes of @def:genus whose fraction-field pairing is isometric to $V$: the converse follows by identifying the rational spaces, using the local integral isometries at the finitely many places where the lattices differ, and using the identity elsewhere. For nonsingular symmetric pairings the local isometries at all places imply the rational isometry by Hasse--Minkowski, as in @def:spinor-genus-partition, so in that case their number is the class number. When this class set is finite and its stabilizers are finite, their reciprocal orders sum to the mass (@def:mass). For instance $E_8^{\perp2}$ and $D_{16}^+$ are different global classes with the same local isometry types (@ex:rank16-genus-spinor-partition).
:::

::: {.definition #def:adelic-form-groupoids title="The four actual adelic form groupoids"}

Let $R=\mathcal O_K$, $S=R\setminus\{0\}$, $B=\prod_{v<\infty}R_v$ and
$A=\mathbb A_{K,f}=S^{-1}B$. For $C=R,B,K,A$, let $\mathcal F(C)$ be the isometry groupoid of finite projective $C$-modules with symmetric pairing whose adjoint becomes invertible over $S^{-1}C$. At $K,A$ it must already be invertible; at $R,B$ it need not be. One may instead impose $b(x,x)\in2C$ throughout. Use orthogonal sum as monoidal operation.
:::

The equality $A=S^{-1}B$ follows because an adele has nonintegral coordinates at finitely many places, and a nonzero element of the product of the requisite denominator ideals clears them. This is a finite-support condition, not merely invertibility of each separate local adjoint.

::: {.theorem #thm:adelic-form-groupoid-descent title="Exact descent of the isometry groupoids and discriminant modules"}

There is a symmetric monoidal equivalence
$$
\mathcal F(R)\simeq
\mathcal F(K)\times^h_{\mathcal F(A)}\mathcal F(B).
$$
It gives a homotopy pullback on classifying spaces. A common-rank family of local integral nonsingular forms belongs to the $B$-corner precisely when it is unimodular at almost every finite place. For the descended lattice, the actual discriminant module and its linking pairing are the direct sums of their local primary counterparts.
:::

::: {.proof}

An object on the right consists of a rational formed space $V$, a formed finite projective $B$-module $P$, and an adelic isometry $\alpha:P_A\to V_A$. The module $P$ is free of rank $\dim_KV$: present it by an idempotent in $M_m(B)$, choose bases for its image and complementary image at each place, and take the product of those invertible local matrices. The adelic identification forces the same image rank everywhere.

Choose a full reference lattice $L_0\subset V$. Clearing the denominators of matrices of $\alpha$ and $\alpha^{-1}$ gives $0\ne a\in R$ with
$$
a\widehat L_0\subset\alpha P\subset a^{-1}\widehat L_0.
$$
The finite module $a^{-1}L_0/aL_0$ is the product of its local primary modules at primes dividing $a$. Its submodules satisfy the same Chinese-remainder decomposition. Hence $\alpha P/a\widehat L_0$ descends uniquely to a submodule, whose inverse image is
$$
L=V\cap\alpha P.
$$
It is a finite torsion-free module over the Dedekind ring $R$, hence projective, with generic fiber $V$ and completion $\alpha P$. Pairing values belong to $K\cap B=R$; for evenness apply the same statement to $b(x,x)/2$. The rational adjoint is invertible.

A compatible rational and integral-adelic isometry preserves these intersections, and its inverse does also. Conversely an integral isometry extends uniquely to the compatible pair. The construction recovers every original lattice and commutes with orthogonal sums. This proves the equivalence on objects and all morphisms.

For a common-rank local family with Gram matrix in $M_n(B)$, its inverse belongs to $M_n(A)$ exactly when the local inverse is integral almost everywhere. This is equivalent to local unimodularity almost everywhere. For example, the family $\langle p\rangle$ at every rational prime is nonsingular at each $\QQ_p$, but its inverse tuple $(1/p)_p$ is not an adele, so it is not an object of the required $B$-corner.

Finally the cokernel of $L\to L^\vee$ is finite torsion. Duals of finite projectives commute with completion, so its localizations are the local discriminant modules. Its description as $L^\#/L$ identifies the pairings. The value-module isomorphism
$$
K/R\cong\bigoplus_{v<\infty}K_v/R_v
$$
follows on the subgroups killed by each $a\in S$ from Chinese remainders for $a^{-1}R/R$, and then by their union. Distinct primary parts pair to zero because their annihilator ideals are coprime. This proves the linking-pairing assertion.
:::

The intersection proof extends @cons:adelic-gluing-genus from one fixed genus to all compatible formed objects; fixing the two isometry types recovers its double-coset groupoid and stabilizers. It is compatible with general adelic descent for perfect complexes [@Gro17, Theorem 3.1 and Corollaries 3.38--3.39], but the proof here treats the non-unimodular pairing as a morphism and states its localization condition explicitly.

::: {.theorem #thm:adelic-form-spectral-pi0 title="The nonpositive-degree comparison after orthogonal-sum group completion"}

Put $E(C)=E^\perp(\mathcal F(C))$ and
$$
P_E=E(K)\times^h_{E(A)}E(B).
$$
For either the even or unrestricted symmetric convention:

1. $E(B)\to E(A)$ is surjective on $\pi_0$ and $\pi_1$.
2. $P_E$ is connective,
   $$
   \pi_0P_E=\pi_0E(K)\times_{\pi_0E(A)}\pi_0E(B),
   $$
   and $\pi_0E(R)\to\pi_0P_E$ is surjective.
3. For $R=\ZZ$, that comparison is an isomorphism.

These assertions concern the actual homotopy pullback of spectra, including the possible connecting contribution from $\pi_1E(A)$.
:::

::: {.proof}

**Integralization and loops.** Every formed finite projective over $A$ has a formed $B$-lattice. Present the module by an idempotent in $M_m(A)$. Outside finitely many places the idempotent, pairing and inverse pairing are integral, giving unimodular local lattices. At the other places choose full lattices in the local formed spaces. Their product is finite projective over $B$: the bounded local ranks define a diagonal idempotent in $M_m(B)$. A single nonzero scalar in $R$ clears the finitely many pairing denominators; an additional factor of two enforces evenness. This proves surjectivity on components.

An adelic isometry $g$ is a product of a uniformly bounded number of involutive adelic isometries, each integral outside a finite set. To see this, at a good place of odd residue characteristic use a vector $e$ of unit norm in the unimodular lattice and put $w=g(e)$. Since
$$
(w-e)^2+(w+e)^2=4e^2
$$
is a unit, reflection in $w-e$, or reflection in $w+e$ followed by reflection in $e$, sends $w$ to $e$ integrally. Restrict to $e^\perp$ and induct. At the finitely many other places use the same argument over the field, choosing nonzero norms. At most $2m$ reflections suffice; pad with identities and assemble the factors across places. Each factor is an adelic involution.

Each such involution $h$ preserves a $B$-lattice: start with $Q$ and take $Q+hQ$, which differs from it at only finitely many places. Scale it to make the pairing integral and, if required, even. No common lattice for all involutions or for $g$ itself is asserted. The group-completion homology theorem says that degree-one homology is generated by translated automorphism classes of actual objects: before completion the space is a disjoint union of classifying spaces, and completion localizes at its components. The identity component is an infinite loop space, so its $\pi_1$ is abelian and equals $H_1$. A product of automorphisms gives the sum of its loop classes. The involution factorization therefore lifts every generator of $\pi_1E(A)$ to $\pi_1E(B)$. The homology theorem used here is [@MS76, Proposition 1].

The fiber sequence
$P_E\to E(K)\oplus E(B)\to E(A)$ now proves connectivity and the stated formula for $\pi_0P_E$.

**Surjectivity from the number ring.** Let $x=[V]-[W]$ and $y=[Q]-[T]$ have equal images over $A$. For a formed projective $T$ over $B$, choose a complement of local ranks $n-\operatorname{rk}T_v$, with Gram matrix $2I$ on each local summand. It is finite projective and nonsingular after localization. Thus $T'=T\perp C$ has constant rank and is free over $B$. Its generic extension satisfies
$$
T'_A\perp(-T'_A)\cong H_A^n,
$$
by the complementary diagonal and antidiagonal isotropic summands; two is invertible in $A$. The same device applies to formed $A$-projectives after integralization.

First add $C$ and then $-T'$ to both numerator and denominator of $y$. Its denominator is now hyperbolic over $A$. Add $-W$ to both terms of $x$ and add hyperbolic planes to both terms on whichever side has smaller denominator rank. The denominators now match by an actual adelic isometry. Equality of the two virtual numerator classes implies an actual common formed $A$-stabilizer $Z$. Enlarge it by the preceding device to a hyperbolic formed space, so the same stabilizer is available over both $K$ and $B$. After adding it to both numerators and denominators, there are actual adelic identifications of both pairs. Apply @thm:adelic-form-groupoid-descent separately to these two pairs. The difference of their descended $R$-lattices maps to $(x,y)$.

**Injectivity over $\ZZ$.** If $[L]-[M]$ maps to zero, its rational vanishing gives equal ordered real signatures. Its vanishing over $B$ gives an actual formed $B$-stabilizer $T$ with $L_B\perp T\cong M_B\perp T$. Enlarge $T$ to a formed $T''$ whose generic extension is hyperbolic, and descend the compatible rational hyperbolic space and $T''$ to a global lattice $N$. Then $L\perp N$ and $M\perp N$ are in the same genus.

In the even convention, adding $U$ gives an integral isometry by @lem:even-genus-hyperbolic-stability. In the unrestricted symmetric convention, add $\langle1\rangle\perp U$ to both. They become odd indefinite, with rank at least two greater than each odd-primary discriminant length and at least three greater than the dyadic length. [@Nik80, Thm. 1.16.10, p. 132] gives uniqueness in that genus, hence an integral isometry. Cancelling the common summands in group completion proves injectivity in both conventions.
:::

::: {.question #qst:adelic-descent-nonunimodular-forms title="Higher adelic descent for a specified non-unimodular form spectrum"}

The actual isometry groupoids, their finite-support condition and their discriminant linking modules satisfy the descent theorem @thm:adelic-form-groupoid-descent. For their orthogonal-sum spectra, @thm:adelic-form-spectral-pi0 proves the comparison on nonpositive degrees over $\ZZ$ and surjectivity on $\pi_0$ over every number ring. These are established comparisons, not open hypotheses.

Determine whether
$$
E(R)\longrightarrow E(K)\times^h_{E(\mathbb A_{K,f})}E(\widehat R)
$$
is an equivalence in positive degrees for the specified even or unrestricted symmetric groupoid model. Resolve the remaining $\pi_0$ injectivity over general number rings and the higher connecting maps, beginning with $\pi_2E(\mathbb A_{K,f})$. For a different enhanced square or form spectrum, define its objects and relations first and prove its own comparison; categorical descent alone does not show that group completion preserves the pullback.

The individual genus classes and stabilizers of @cons:adelic-gluing-genus are retained by its groupoid. Their separate mass contributions cannot be recovered from the group-completed component alone: @prop:integral-form-monoidal-k0 and @ex:integral-form-group-completion-loses-genus give the precise failure already over $\ZZ$. Determine how the proposed higher or enriched construction compares with that groupoid and its stabilizers, without conflating a monoidal class with an individual integral form.
:::

## Splitting of unimodular sublattices

::: {.definition #def:lattice-split title="Orthogonal splitting" defines="orthogonal splitting"}

Let $\iota_S\colon S\injects L$ be a primitive embedding (@def:primitive-embedding), and let
$\iota_T\colon T\injects L$ represent its orthogonal-complement subobject (@def:subobject-relation).
The pair induces the orthogonal-sum morphism
$$
j_{\iota_S}\colon S\oplus T\too L,
\qquad
(s,t)\longmapsto\iota_S(s)+\iota_T(t).
$$
The embedding $\iota$ *splits (@def:lattice-split)* when $j_\iota$ is an isomorphism (@def:isomorphism-of-objects).
:::

::: {.proposition #prop:unimodular-splits title="Unimodular sublattices split"}

Let $\iota\colon S\injects L$ be a primitive embedding (@def:primitive-embedding) with $S$ unimodular and $L$ nondegenerate (@def:polarization).
Then the orthogonal-sum morphism of @def:lattice-split is an isometry
$j_\iota\colon S\oplus S^{\perp L}\isoto L$.
If $L$ is unimodular, then $S^{\perp L}$ is unimodular.
:::

::: {.proof}

Let $\beta_S^\sharp\colon S\isoto S^\vee$ be the adjoint (@def:adjoint-morphism) isomorphism (@def:isomorphism-of-objects) of the unimodular lattice (@def:unimodular) $S$, and let
$\iota^\vee\colon L^\vee\to S^\vee$ be restriction along $\iota$.
Define
$$
r\definedas
(\beta_S^\sharp)^{-1}
\circ\iota^\vee
\circ\beta_L^\sharp
\colon L\too S.
$$
Since $\iota$ preserves the bilinear forms, $r\circ\iota=\id_S$.
Moreover, $\ker r$ is exactly the orthogonal-complement subobject (@def:subobject-relation) $S^{\perp L}\injects L$.
Hence
$$
0\too S^{\perp L}\too L\xrightarrow{r}S\too0
$$
is split by $\iota$, and
$j_\iota\colon S\oplus S^{\perp L}\isoto L$ is an isometry.

If $L$ is unimodular, additivity of the discriminant functor gives
$A_L\isoto A_S\perp A_{S^{\perp L}}$.
Since $A_L=0=A_S$, one has $A_{S^{\perp L}}=0$.
Thus $S^{\perp L}$ is unimodular.
:::

::: {.lemma #lem:unimodular-divisibility title="Divisibility of isotropic vectors in unimodular lattices"}

Let $L$ be a nondegenerate (@def:polarization) unimodular lattice (@def:unimodular) and let $v\in L$ be a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) vector.
Then there exists $w\in L$ with $\beta_L(v, w) = 1$.
In particular $\divisibility_L(v) = 1$ for every primitive vector $v\in L$.
:::

::: {.proof}

Since $L$ is unimodular, the canonical map $L\to \dualof{L}$ is an isomorphism (@def:isomorphism-of-objects), so every functional in $\dualof{L} = \Hom_\ZZ(L, \ZZ)$ has the form $\beta_L(u,\,\cdot\,)$ for a unique $u\in L$.
Because $v$ is primitive, by the primitive-sublattice characterization (@prop:primitive-characterization) it extends to a $\ZZ$-basis $e_1 = v, e_2,\ldots,e_n$ of $L$.
Let $\varphi\colon L\to\ZZ$ be the dual-basis functional with $\varphi(v) = 1$ and $\varphi(e_j) = 0$ for $j > 1$.
Writing $\varphi = \beta_L(w,\,\cdot\,)$ for the corresponding $w\in L$ and using symmetry gives $\beta_L(v, w) = \beta_L(w, v) = \varphi(v) = 1$.
For the divisibility (@def:lattice-divisibility) statement, the image $\beta_L(v, L) = \divisibility_L(v)\ZZ$ contains $\beta_L(v, w) = 1$, so $\divisibility_L(v) = 1$.
:::

::: {.corollary #cor:hyperbolic-splitting title="Hyperbolic splitting of unimodular lattices"}

Let $L$ be a nondegenerate (@def:polarization) unimodular lattice (@def:unimodular) containing a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) vector.
Then $L$ splits (@def:hyperbolic-plane) off a rank-$2$ unimodular hyperbolic plane (@def:hyperbolic-plane):
$$
L \cong P\oplus P^{\perp L},
\qquad
P \cong
\begin{cases}
U, & L \text{ even},\\
\latI_{1, 1}, & L \text{ odd}.
\end{cases}
$$
:::

::: {.proof}

Let $e\in L$ be a primitive isotropic vector (@def:isotropic-subspace).
By @lem:unimodular-divisibility choose $w\in L$ with $\beta_L(e, w) = 1$, and set $k\definedas w^2$.
The sublattice $P\definedas\generators{e, w}$ has Gram matrix $\begin{bmatrix}0 & 1\\ 1 & k\end{bmatrix}$ of determinant $-1$, hence $P$ is a rank-$2$ unimodular sublattice, and it is primitive since a unimodular sublattice is saturated by the primitive-sublattice characterization (@prop:primitive-characterization).
The isometry type of $P$ is governed by the parity of $k = w^2$: the Gram matrix $\begin{bmatrix}0 & 1\\ 1 & k\end{bmatrix}$ gives $P\cong U$ when $k$ is even and $P\cong\latI_{1, 1}$ (the odd rank-$2$ unimodular hyperbolic lattice (@not:reflection-groups-sign-convention)) when $k$ is odd.
We adjust $w$ within its coset to realize the parity dictated by $L$; note that adding to $w$ any vector of $\generators{e}^{\perp L}$ preserves $\beta_L(e, w) = 1$.

If $L$ is even (@def:even-bilinear-form) then $k = w^2$ is even; replacing $w$ by $w - \tfrac{k}{2}e$ (and $e\in\generators{e}^{\perp L}$ since $e^2 = 0$) leaves $\beta_L(e, w) = 1$ unchanged and makes $w^2 = 0$, so $P\cong U$.

If $L$ is odd we arrange $w^2$ to be odd, so that $P\cong\latI_{1, 1}$.
Every $x\in L$ satisfies $x - \beta_L(e, x)\,w\in\generators{e}^{\perp L}$, so $L = \generators{e}^{\perp L} + \ZZ w$.
Were $\generators{e}^{\perp L}$ to consist entirely of even-norm (@not:lattice-basic-invariants) vectors and $w^2$ even, every $x = y + mw$ ($y\in\generators{e}^{\perp L}$) would have $x^2 = y^2 + 2m\,\beta_L(y, w) + m^2 w^2$ even, forcing $L$ even --- contrary to hypothesis.
Hence either $w^2$ is already odd, or $\generators{e}^{\perp L}$ contains a vector $u$ of odd norm; in the latter case replace $w$ by $w + u$, which preserves $\beta_L(e, w) = 1$ and gives $(w + u)^2 = w^2 + 2\beta_L(w, u) + u^2$ odd.
Either way $k = w^2$ is odd and $P\cong\latI_{1, 1}$.

Since $P$ is unimodular, @prop:unimodular-splits gives $L\cong P\oplus P^{\perp L}$.
:::

## Maximal and split maximal lattices

::: {.definition #def:maximal-lattice title="Maximal lattices" defines="maximal lattice; maximal overlattice"}

An even (@def:even-lattice) lattice $L'$ is *maximal* if $A_{L',q}$ has no nonzero isotropic (@def:orthogonal-complement) quadratic subobject (@def:subobject-relation)
$(H,0)\injects A_{L',q}$.
A maximal overlattice (@def:overlattice) of $L$ is an even overlattice morphism
$\iota\colon L\injects L'$ whose target (@def:codomain-of-a-map) is maximal.
:::

::: {.lemma #lem:maximal-overlattice-exists}

Every even (@def:even-lattice) lattice admits a maximal (@def:maximal-lattice) overlattice (@def:overlattice).
A unimodular lattice (@def:unimodular) is maximal.
:::

::: {.proof}

By @thm:nikulin-gluing,
$$
\operatorname{Over}^{\mathrm{ev}}(L)
\isoto
\operatorname{IsoSub}(A_{L,q})
$$
as posets (@def:preorder-category), with overlattices ordered by morphisms over $L$ and isotropic (@def:orthogonal-complement) quadratic subobjects (@def:subobject-relation) ordered by factorization.
The discriminant module $A_L^\sharp$ has finite length, so $\operatorname{IsoSub}(A_{L,q})$ is a finite poset and has a maximal element.
Its corresponding even overlattice admits no proper even overlattice, hence is maximal.
For a unimodular lattice $A_{L,q}=0$, so the zero subobject is maximal.
:::

::: {.definition #def:split-maximal title="Maximal lattices with two hyperbolic summands" defines="split maximal; $U^{\oplus2}$-decomposable"}

A maximal (@def:maximal-lattice) lattice $L'$ of signature (@def:signature) $(2,n)$ is *$U^{\oplus2}$-decomposable* if
$U^{\oplus2}\oplus L_0\isoto L'$ for some lattice $L_0$.
Dawes uses the term *split maximal* for this decomposition hypothesis [@Daw22 §3.1].
:::

::: {.theorem #thm:maximal-splits-for-large-n title="Maximal lattices of signature $(2,n)$ are $U^{\oplus2}$-decomposable for $n\geq5$"}

Every maximal (@def:maximal-lattice) lattice of signature (@def:signature) $(2,n)$ with $n\geq5$ is $U^{\oplus2}$-decomposable.
:::

::: {.proof}

This is the decomposition result recorded in [@Daw22 §3.1], where it is attributed to
Attwell-Duval; for smaller $n$, see also [@Nik80 Cor. 1.13.5].
:::

::: {.theorem #thm:split-maximal-isotropic-transitivity title="Isotropic transitivity for an even maximal $U^{\oplus2}$-decomposable lattice"}

Let $L'$ be an *even* (@def:form-axioms) maximal (@def:maximal-lattice) $U^{\oplus2}$-decomposable lattice of signature (@def:signature) $(2,n)$.

1. For any $x,y\in L'^{\mathrm{prim}}[0]$ there exists
   $\tau(x,y)\in\Orth^+(L')$ with $\tau(x,y)x=y$; hence $\Orth^+(L')$ acts
   transitively on $L'^{\mathrm{prim}}[0]$.

2. Two primitive (@def:primitive-embedding) totally isotropic (@def:orthogonal-complement) embeddings
   $\iota_i\colon E_i\injects L'$ lie in the same $\Orth^+(L')$-orbit if and only if
   $E_1^{\perp L'}/E_1\cong E_2^{\perp L'}/E_2$.
:::

::: {.proof}

Both statements are in [@Daw22 §3.1]: Algorithm 3.3 constructs $\tau(x,y)$ from the
two displayed hyperbolic (@def:hyperbolic-plane) summands, and the Attwell-Duval criterion gives the second
orbit (@def:group-orbit) statement.
:::

::: {.definition #def:characteristic-vector title="Characteristic vectors" defines="characteristic vector"}

A vector $c$ of a unimodular lattice (@def:unimodular) $L$ is *characteristic* if $c\cdot x\equiv x^2\pmod 2$ for every
$x\in L$.
:::

::: {.lemma #lem:characteristic-vectors-of-Ipq title="Characteristic vectors of $\latI_{p,q}$"}

Every characteristic vector (@def:characteristic-vector) of $\latI_{p,q}$ has square $\equiv p-q\pmod 8$. Hence, if
$p-q\not\equiv0\pmod 8$, no isotropic (@def:orthogonal-complement) vector of $\latI_{p,q}$ is characteristic.
:::

::: {.proof}

Let $e_1,\dots,e_{p+q}$ be the standard orthogonal basis (@def:based-module), with $e_i^2=1$ for $i\leq p$ and $e_i^2=-1$ for
$i>p$, and let $c=\sum_ic_ie_i$ be characteristic. For $x=e_i$ the condition reads $\pm c_i\equiv\pm1\pmod 2$,
so every $c_i$ is odd and $c_i^2\equiv1\pmod 8$. Hence
$c^2=\sum_{i\leq p}c_i^2-\sum_{i>p}c_i^2\equiv p-q\pmod 8$; this is the case $L=\latI_{p,q}$ of van der
Blij's congruence $c^2\equiv\sigma(L)\pmod 8$ [@Nik80, §1.9]. An isotropic vector (@def:isotropic-subspace) has square $0$, so it is
not characteristic when $p-q\not\equiv0\pmod 8$.
:::

::: {.proposition #prop:odd-unimodular-rank-one-transitivity title="The odd lattice $B = \latI_{2,9}$: primitive isotropic vectors, full orthogonal group"}

$\Orth(\latI_{2,9})$ acts transitively on the primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) vectors of $\latI_{2,9}$.
:::

::: {.proof}

James' integral Witt theorem [@Jam68, Theorem, p. 303]: for $L$ unimodular, an isometry between primitive
sublattices $J$, $K$ with $r(L)-\abs{\fs(L)}\geq2(r(J)+1)$ extends to an isometry of $L$ if and only
if it carries characteristic vectors (@def:characteristic-vector) to characteristic vectors. For $B=\latI_{2,9}$ one has
$r-\abs{\fs}=11-7=4=2(1+1)$, so the inequality holds for a primitive rank-one $J$ with equality, and
it is the only hypothesis besides the characteristic clause. Given two primitive isotropic vectors (@def:isotropic-subspace) $v$,
$w$, the isometry $\langle v\rangle\to\langle w\rangle$, $v\mapsto w$, therefore extends provided
neither line is characteristic. Neither is, by @lem:characteristic-vectors-of-Ipq, since
$2-9=-7\not\equiv0\pmod 8$; so the clause is vacuous and the isometry extends.
:::

::: {.example #ex:I22-two-isotropic-orbits title="Two orbits of primitive isotropic vectors of $\latI_{2,2}$"}

The lattice $\latI_{2,2}$ has $r-\abs{\fs}=4-0=4$, and $2-2\equiv0\pmod 8$. The vectors $c=(1,1,1,1)$ and
$v=(1,0,1,0)$ are primitive and isotropic. The vector $c$ is characteristic, since
$c\cdot x=x_1+x_2-x_3-x_4\equiv x^2\pmod 2$ for every $x$; the vector $v$ is not, since $v\cdot e_2=0$
and $e_2^2=1$. An isometry preserves the characteristic condition, so no isometry carries $c$ to $v$, and
$\Orth(\latI_{2,2})$ is not transitive on primitive isotropic vectors.
:::

::: {.theorem #thm:stable-roots-of-doubled-unimodular-summand title="Root stabilizers and stable transitivity in $U\perp E(2)$"}

Let $E$ be even unimodular of signature $(p,q)$ with $q>0$, and let $L=U\perp E(2)$. Write $\widetilde\Orth$ for the kernel of the quadratic discriminant representation. For every $r\in L$ with $r^2=-2$, put $N_r=r^{\perp L}$. Then
$$
\begin{gathered}
N_r\cong\langle2\rangle\perp E(2)\cong I_{p+1,q}(2),\\
\Stab_{\Orth(L)}(r)\xrightarrow[\sim]{\ \mathrm{res}\ }\Orth(N_r),\qquad
\Stab_{\widetilde\Orth(L)}(r)\xrightarrow[\sim]{\ \mathrm{res}\ }\widetilde\Orth(N_r).
\end{gathered}
$$
The group $\widetilde\Orth(L)$ is transitive on the vectors of square $-2$.

:::

::: {.proof}

Give $L_\QQ$ half its form, and write $e,f$ for the hyperbolic basis of $U$. In the rescaled space put
$$
B=\ZZ(e+f)\perp\ZZ(e-f)\perp E\cong I_{1,1}\perp E.
$$
This is the odd unimodular realization of [@All99, Lemma 1, manuscript p. 2]. In fact the even sublattice of $B$ is $B_{\mathrm{ev}}=2\ZZ e+2\ZZ f+E$, whose dual for the half-form is $L$. In the other direction the dual of $L$ for this half-form is $B_{\mathrm{ev}}$; its three index-two unimodular extensions are $B$ and the two even extensions obtained by adjoining $e$ or $f$. The three exhaust the possibilities because $B_{\mathrm{ev}}^\vee/B_{\mathrm{ev}}\cong(\ZZ/2)^2$. Thus $B$ is intrinsic, and $\Orth(B)=\Orth(L)$ in the common rational space.

Writing a root as $r=ae+bf+y$ gives $2ab+2y^2_E=-2$. Since $E$ is even, $a,b$ are odd, so $r\in B$ and its half-norm is $-1$. Conversely every vector of half-norm $-1$ in $B$ lies in $L$ and is a root. Each splits off a unimodular summand of $B$, leaving an odd-rank unimodular lattice of signature $(p+1,q)$. It is odd, since an even unimodular lattice has even rank, and indefinite by hypothesis. By the indefinite unimodular classification [@Ser73, Ch. V, Thm. 6; @MH73, Ch. II, Thm. 5.3] all these complements are isometric. Pairing an isometry of complements with the isometry of the distinguished negative unit vectors gives a transporter in $\Orth(B)=\Orth(L)$. This is Allcock's argument for Corollary 3 (loc. cit., p. 2), applied to the stated general signature.

It suffices therefore to compute the root stabilizer at $r_0=e-f$. Its perpendicular in $L$ is $N=\ZZ h\perp E(2)$, where $h=e+f$, $h^2=2$. The even lattice $L$ is obtained from $\ZZ r_0\perp N$ by adjoining $(h+r_0)/2=e$, so the gluing subgroup of the discriminant form is generated by $([r_0/2],k)$ with $k=[h/2]\in A_N$. Write $b_N$ for the discriminant bilinear form, valued in $\QQ/\ZZ$, and $q_N$ for the quadratic form, valued in $\QQ/2\ZZ$. The class $k$ is intrinsic:
$$
b_N(x,k)=q_N(x)\pmod{\ZZ}\quad (x\in A_N).
$$
Indeed $A_N=\langle k\rangle\perp A_{E(2)}$, $b_N(k,k)=q_N(k)=1/2$ modulo $\ZZ$, and $q_{E(2)}$ takes integral values by evenness and unimodularity of $E$. Nondegeneracy makes $k$ unique. Therefore every isometry of $N$ fixes $k$ on the discriminant group, and the gluing criterion [@Nik80, Prop. 1.4.1, Cor. 1.5.2] extends it, with the identity on $r_0$, uniquely to $L$. This gives the first restriction isomorphism.

The isotropic gluing subgroup has perpendicular quotient canonically isometric to $k^\perp=A_{E(2)}$ in $A_N$: each class of the perpendicular modulo the gluing subgroup has a unique representative of the form $(0,x)$ with $x\in k^\perp$. Thus its discriminant action is precisely the restriction of the action on $A_N$ to $k^\perp$. Every isometry of $A_N$ fixes $k$, so restriction induces $\Orth(A_N)\cong\Orth(A_L)$, with inverse extension by the identity on $\langle k\rangle$. Since $N$ is even, indefinite and $2$-elementary, Nikulin's Theorem 3.6.3 [@Nik80, printed pp. 144--145] gives surjectivity of $\Orth(N)\to\Orth(A_N)$. Consequently the root stabilizer surjects onto $\Orth(A_L)$, and its discriminant kernel is exactly the inverse image of $\widetilde\Orth(N)$ under restriction. Given a transporter $g$ with $gr_0=r$, choose $h_0\in\Stab_{\Orth(L)}(r_0)$ of the same discriminant action; then $gh_0^{-1}\in\widetilde\Orth(L)$ sends $r_0$ to $r$. Conjugating the two stabilizer isomorphisms by a transporter gives the result at every root.

:::

::: {.lemma #lem:odd-unimodular-isotropic-splitting title="Splitting an odd unimodular lattice at a primitive isotropic line"}

Let $L$ be an odd unimodular lattice (@def:unimodular) of signature $(p,q)$ and let $l$ be a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) line of $L$.
Then $L=P\perp M$ with $l\subset P\cong\latI_{1,1}$ and $M$ unimodular of signature $(p-1,q-1)$, and
$l^{\perp L}=l\perp M$, so $l^{\perp L}/l\cong M$. Moreover:

1. if $L=\latI_{2,9}$, then $M\cong\latI_{1,8}$;
2. if $L=\latI_{1,8}$, then $M\cong\latI_{0,7}$.
:::

::: {.proof}

By @cor:hyperbolic-splitting, $L$ being odd, $L=P\perp M$ with $l\subset P\cong\latI_{1,1}$, and $M$ is
unimodular of signature $(p-1,q-1)$ because $P$ is unimodular of signature $(1,1)$. Let $e,f$ be an
orthogonal basis (@def:based-module) of $P$ with $e^2=1$, $f^2=-1$. The primitive isotropic vectors (@def:isotropic-subspace) of $P$ are $\pm(e\pm f)$,
so after replacing $f$ by $-f$ one has $l=\ZZ(e+f)$. An element $ae+bf+m$ with $m\in M$ is orthogonal to
$l$ exactly when $a=b$, so $l^{\perp L}=l\perp M$.

(1) An even (@def:even-lattice) unimodular lattice has signature $\equiv0\pmod 8$, and $1-8\not\equiv0\pmod 8$, so $M$ is odd
and indefinite (@def:definiteness) of signature $(1,8)$, and $M\cong\latI_{1,8}$ by @thm:indefinite-unimodular-classification.

(2) An even unimodular definite (@def:definiteness) lattice has rank divisible by $8$, so $M$, of rank $7$, is odd. The odd
definite unimodular lattice of rank $7$ is unique by @thm:definite-unimodular-class-numbers and the first
row of @tbl-unimodular-definite-class-numbers, for the negative-definite sign by the sign twist (@def:sign-twist-equivalence) that theorem
records. So $M\cong\latI_{0,7}$.
:::

::: {.lemma #lem:odd-rank-scaled-unimodular-line-transitivity title="Primitive isotropic lines of odd-rank scaled unimodular lattices"}

Let $B$ be a nondegenerate integral unimodular lattice of odd rank and signature $(p,q)$, with $p,q\geq2$, and let $L=B(d)$ for a positive integer $d$. Then $\Orth(L)$ is transitive on its primitive isotropic vectors, hence on its primitive isotropic lines. In particular the set of $\Orth(L)$-orbits of primitive isotropic lines has exactly one element.

:::

::: {.proof}

The form of $B$ is odd because an even unimodular integral lattice has even rank (its reduction modulo $2$ is nondegenerate alternating). By the indefinite unimodular classification, $B\cong\latI_{p,q}$ [@PS24, Theorem 2.3.1, p. 62]. In particular $B$ has a primitive isotropic vector, the sum of a positive and a negative unit vector. In that diagonal model every characteristic vector has all coordinates odd, and its square is congruent to $p-q$ modulo $8$ by @lem:characteristic-vectors-of-Ipq. Since the rank is odd, $p-q$ is odd; no isotropic vector is characteristic.

For an arbitrary primitive isotropic $v$, choose $w$ with $(v,w)=1$ using unimodularity. If $w^2$ is odd, there is an element $z\in v^\perp$ of odd square: otherwise, writing every $x\in B$ as $(v,x)w+z_x$ with $z_x\in v^\perp$ gives $x^2\equiv (v,x)\pmod 2$ and makes $v$ characteristic. Replace $w$ by $w+z$ in this case, so in either case $w$ has even square and $(v,w)=1$. Then $f=w-(w^2/2)v$ satisfies $f^2=0$, $(v,f)=1$. The span $\ZZ v+\ZZ f$ is unimodular, hence splits off orthogonally. Its complement is unimodular of signature $(p-1,q-1)$, of odd rank, hence odd and indefinite. Again the indefinite unimodular classification identifies the complement with $\latI_{p-1,q-1}$. For two primitive isotropic vectors choose these splittings; mapping the marked hyperbolic bases and any isometry between the two complements gives an integral isometry carrying the first vector to the second.

Scaling the form by $d$ does not change its integral orthogonal group, primitive vectors, or isotropic vectors, so the result follows for $L$. This argument does not classify characteristic isotropic vectors in even rank, or definite complements when one signature index is one. It proves the ambient orbit assertion independently of any discriminant-image or stabilizer-image computation.

:::

::: {.proposition #prop:rank-nine-line-transitivity title="Primitive isotropic lines of $\latI_{1,8}$ and of its twist"}

Let $L$ be $\latI_{1,8}$ or its twist $\latI_{1,8}(2)$, of rank $9$ and signature $(1,8)$. Then $\Orth(L)$
and $\Orth^+(L)$ both act transitively on the primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) **lines** of $L$.
:::

::: {.proof}

Twisting by $2$ preserves the module, the isometry group (@def:group) as a subgroup of $\GL_9(\ZZ)$ and isotropy, so it
suffices to treat $L=\latI_{1,8}$.

Let $\ZZ v$ and $\ZZ v'$ be primitive isotropic lines. By @lem:odd-unimodular-isotropic-splitting(2),
$L=P\perp M=P'\perp M'$ with $v\in P$, $v'\in P'$, $P\cong P'\cong\latI_{1,1}$ and $M\cong M'\cong\latI_{0,7}$,
and $v=\pm(e+f)$, $v'=\pm(e'+f')$ in orthogonal bases of $P$ and $P'$ as there. The isometry $P\to P'$ with
$e\mapsto e'$, $f\mapsto f'$ and an isometry $M\to M'$ together give $g\in\Orth(L)$ with $g(\ZZ v)=\ZZ v'$.
So $\Orth(L)$ is transitive on lines.

By @lem:minus-identity-spinor-norm, $-\id_L\notin\Orth^+(L)$, since the positive index (@def:maximal-positive-definite-subspace) is $1$, and
$\Orth^+(L)$ has index (@def:index) $2$ in $\Orth(L)$. Hence for $g$ carrying $\ZZ v$ to $\ZZ v'$, either $g$ or $-g$ lies
in $\Orth^+(L)$, and $-g$ also carries $\ZZ v$ to $\ZZ v'$. So $\Orth^+(L)$ is transitive on lines too.
:::

::: {.proposition #prop:rank-nine-vector-transitivity title="Primitive isotropic vectors of $\latI_{1,8}$ and of its twist"}

Let $L$ be $\latI_{1,8}$ or $\latI_{1,8}(2)$, of signature $(1,8)$, and fix a component $C^+$ of the positive cone (@not:reflection-groups-sign-convention) $\theset{x\in L\otimes\bR\st x^2>0}$.
For a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) $v\in L$ the sign of $\beta_\bR(v,e)$ is independent of the choice of $e\in C^+$, because $\beta_\bR(v,-)$ has no zero on $C^+$ --- a zero would put the isotropic $v$ in the negative definite (@def:definiteness) hyperplane $e^{\perp}$ --- and $C^+$ is connected; call that sign the **side** of $v$.
Then

1. $\Orth(L)$ acts transitively on the primitive isotropic vectors (@def:isotropic-subspace) of $L$;

2. $\Orth^+(L)$ has exactly two orbits (@def:group-orbit) on them, the vectors of side $+1$ and the vectors of side $-1$; $-\id_L$ lies in $\Orth(L)\setminus\Orth^+(L)$ and exchanges the two;

3. every $g\in\Orth(L)$ carrying a vector of side $+1$ to a vector of side $+1$ lies in $\Orth^+(L)$.

:::

::: {.proof}

Twisting by $2$ preserves the module, the isometry group (@def:group) as a subgroup of $\GL_9(\bZ)$ and isotropy, as in @prop:rank-nine-line-transitivity, so it suffices to treat $L=\latI_{1,8}$.

(1) By @prop:rank-nine-line-transitivity there is $g\in\Orth(L)$ with $g(\bZ v)=\bZ v'$, that is $g(v)=\pm v'$; composing with $-\id_L$, which lies in $\Orth(L)$, gives the sign.

(2) By @lem:minus-identity-spinor-norm, $\spinornorm_\bR(-\id_L)=[(-1)^1]=-1$ because the positive index (@def:maximal-positive-definite-subspace) is $1$, so $-\id_L\notin\Orth^+(L)$ and $\Orth(L)=\Orth^+(L)\cup(-\id_L)\Orth^+(L)$.
Hence $\Orth(L)\cdot v=\Orth^+(L)\cdot v\cup\Orth^+(L)\cdot(-v)$, and by (1) there are at most two $\Orth^+(L)$-orbits.
There are at least two: $\Orth^+(L)$ preserves each component of $C^+$ by @prop:spinor-plus-cone-components, so for $g\in\Orth^+(L)$ and $e\in C^+$ one has $ge\in C^+$ and
$$
\operatorname{sign}\beta_\bR(gv,e)=\operatorname{sign}\beta_\bR(v,g^{-1}e)=\operatorname{sign}\beta_\bR(v,e),
$$
the middle step by invariance of $\beta_\bR$ and the last by $g^{-1}e\in C^+$; so the side is constant on an $\Orth^+(L)$-orbit, while $\operatorname{side}(-v)=-\operatorname{side}(v)$.
So the two orbits are the two sides.

(3) Let $g\in\Orth(L)$ with $\operatorname{side}(gv)=\operatorname{side}(v)$. If $g$ exchanged the components of $C(L)$ then $ge\in-C^+$ for $e\in C^+$, and $\beta_\bR(gv,ge)=\beta_\bR(v,e)$ together with $\operatorname{sign}\beta_\bR(gv,-C^+)=-\operatorname{side}(gv)$ would give $-\operatorname{side}(gv)=\operatorname{side}(v)$, contradicting the hypothesis. So $g$ preserves the components, that is $g\in\Orth^+(L)$ by @prop:spinor-plus-cone-components.
:::

::: {.lemma #lem:split-isometry-spinor-norm title="Spinor norm of an isometry fixing a summand"}

Let $B=P\perp M$ be an orthogonal splitting (@def:lattice-split) of a nondegenerate (@def:polarization) lattice and let $\varphi\in\Orth(M)$. Then
$\spinornorm_\bR(\id_P\perp\varphi)=\spinornorm_\bR(\varphi)$, so $\id_P\perp\varphi\in\Orth^+(B)$ exactly
when $\varphi\in\Orth^+(M)$.
:::

::: {.proof}

By the Cartan--Dieudonné theorem write $\varphi\otimes\bR=s_{u_1}\cdots s_{u_k}$ with anisotropic
$u_i\in M\otimes\bR$. Each reflection $s_{u_i}$ of $B\otimes\bR$ fixes $P\otimes\bR$ pointwise and restricts
to the reflection $s_{u_i}$ of $M\otimes\bR$, so $\id_P\perp\varphi=s_{u_1}\cdots s_{u_k}$ in
$\Orth(B\otimes\bR)$, and the two spinor norms (@not:lattice-basic-invariants) agree by @def:spinor-norm. The group (@def:group) $\Orth^+$ is the kernel (@def:kernel-cokernel)
of the real spinor norm.
:::

::: {.lemma #lem:I29-plus-line-transitivity title="$\Orth^+(\latI_{2,9})$ on primitive isotropic lines and vectors"}

$\Orth^+(\latI_{2,9})$ acts transitively on the primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) lines and on the primitive isotropic
vectors of $\latI_{2,9}$.
:::

::: {.proof}

Let $B=\latI_{2,9}$ and let $l,l'$ be primitive isotropic lines. By
@lem:odd-unimodular-isotropic-splitting(1), $B=P\perp M=P'\perp M'$ with $l=\ZZ(e+f)\subset P$,
$l'=\ZZ(e'+f')\subset P'$ and $M\cong M'\cong\latI_{1,8}$. The isometry $\psi\colon P\to P'$ with
$e\mapsto e'$, $f\mapsto f'$ and an isometry $\vartheta\colon M\to M'$ give $g=\psi\perp\vartheta\in\Orth(B)$
with $g(l)=l'$. Put $\sigma'=\id_{P'}\perp(-\id_{M'})$. It fixes $l'$, and $\sigma'\notin\Orth^+(B)$ by
@lem:split-isometry-spinor-norm, since $-\id_{M'}\notin\Orth^+(M')$ by @lem:minus-identity-spinor-norm.
As $\Orth^+(B)$ has index (@def:index) $2$ in $\Orth(B)$, one of $g$ and $\sigma'g$ lies in $\Orth^+(B)$ and carries $l$
to $l'$.

For primitive isotropic vectors (@def:isotropic-subspace) $v,v'$, an element $g\in\Orth^+(B)$ with $g(\ZZ v)=\ZZ v'$ has $g(v)=\pm v'$,
and $-\id_B\in\Orth^+(B)$ by @lem:minus-identity-spinor-norm, since the positive index (@def:maximal-positive-definite-subspace) is $2$.
:::

::: {.theorem #thm:plane-transitivity-tco title="Primitive isotropic planes of $T_\Co$"}

$\Orth^+(T_\Co)$ acts transitively on the primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) planes of $T_\Co$.
:::

::: {.proof}

By @prop:tco-as-twist $T_\Co=B(2)$ with $B=\latI_{2,9}$. Twisting by $2$ preserves the module, isometries,
orthogonality and isotropy, so $\Orth^+(T_\Co)=\Orth^+(B)$ as subgroups of $\GL(B)$, and the primitive
isotropic planes of the two lattices are the same set.

Let $J,J'$ be primitive isotropic planes of $B$, and choose primitive isotropic lines $l\subset J$ and
$l'\subset J'$; a primitive vector of a primitive sublattice is primitive in $B$. By
@lem:I29-plus-line-transitivity some $g\in\Orth^+(B)$ carries $l$ to $l'$. Split $B=P'\perp M'$ at $l'$ by
@lem:odd-unimodular-isotropic-splitting(1), so $l'^{\perp B}=l'\perp M'$ with $M'\cong\latI_{1,8}$. An
isotropic plane $K\supset l'$ lies in $l'^{\perp B}$, and $K=l'\oplus(K\cap M')$ with $K\cap M'$ a primitive
isotropic line of $M'$, because the $M'$-component of an element of $K$ lies in $K$. Apply this to $K=g(J)$
and $K=J'$. By @prop:rank-nine-line-transitivity some $\varphi\in\Orth^+(M')$ carries $g(J)\cap M'$ to
$J'\cap M'$. Then $\id_{P'}\perp\varphi\in\Orth^+(B)$ by @lem:split-isometry-spinor-norm, it fixes $l'$, and it
carries $g(J)$ to $J'$. So $(\id_{P'}\perp\varphi)\circ g\in\Orth^+(B)$ carries $J$ to $J'$.
:::

::: {.corollary #cor:tco-isotropic-splitting title="Isotropic quotients of $T_\Co$"}

Let $l$ be a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) line and $J$ a primitive isotropic plane of $T_\Co$. Then
$T_\Co=\latI_{1,1}(2)\perp\latI_{1,8}(2)$ with $l\subset\latI_{1,1}(2)$, and
$$
l^{\perp T_\Co}/l\cong\latI_{1,8}(2),\qquad J^{\perp T_\Co}/J\cong\latI_{0,7}(2).
$$
Moreover $T_\Co\cong U(2)\perp U(2)\perp\latI_{0,7}(2)$.
:::

::: {.proof}

By @prop:tco-as-twist, $T_\Co=B(2)$ with $B=\latI_{2,9}$. Twisting by $2$ preserves the underlying module,
orthogonality and isotropy, so it suffices to prove the untwisted statements for $B$ and twist the result.
The splitting and $l^{\perp B}/l\cong\latI_{1,8}$ are @lem:odd-unimodular-isotropic-splitting(1).

For $J$, choose a primitive isotropic line $l\subset J$ and split (@def:split-form) $B=P\perp M$ at $l$. As in the proof of
@thm:plane-transitivity-tco, $J=l\oplus\ZZ m$ with $\ZZ m$ a primitive isotropic line of
$M\cong\latI_{1,8}$. Then $J^{\perp B}=\theset{x\in l\perp M\st x\cdot m=0}=l\perp m^{\perp M}$, and
$m^{\perp M}=\ZZ m\perp N$ with $N\cong\latI_{0,7}$ by @lem:odd-unimodular-isotropic-splitting(2). Hence
$J^{\perp B}=J\perp N$ and $J^{\perp B}/J\cong\latI_{0,7}$.

The lattice $U\perp U\perp\latI_{0,7}$ is odd, unimodular and indefinite (@def:definiteness) of signature $(2,9)$, so it is
isometric to $B$ by @thm:indefinite-unimodular-classification.
:::

## Finiteness of embedding orbits

::: {.proposition #prop:embedding-finiteness title="Finiteness of primitive-embedding orbits into an even unimodular lattice"}

Let $S$ and $L$ be even lattices (@def:even-lattice) with $L$ unimodular.
Then $\Orth(L)\backslash\Emb(S,L)$ is finite.
:::

::: {.proof}

Fix $\iota\colon S\injects L$ and put $T\definedas S^{\perp L}$.
Unimodularity of $L$ gives an isometry $A_{S,q}\isoto A_{T,q}(-1)$.
The signature (@def:signature) of $T$ together with $A_{T,q}$ is therefore fixed, so $T$ belongs to a fixed genus; that genus contains finitely many integral isometry classes.

For each such $T$, the set $\operatorname{Iso}\qty{A_{S,q},A_{T,q}(-1)}$ is finite because the discriminant modules $A_S^\sharp$ and $A_T^\sharp$ have finite cardinality.
Nikulin's equivalence relation (@def:equivalence-relation) on these gluing data (@cons:embedding-gluing-data) is induced by isometries of the target (@def:codomain-of-a-map) and complement [@Nik80, Prop. 1.15.1].
Hence only finitely many $\Orth(L)$-orbits of primitive embeddings (@def:primitive-embedding) occur.
:::

::: {.proposition #prop:fixed-norm-orbit-finiteness title="Finiteness of fixed-square vector orbits"}

Let $L$ be a nondegenerate integral lattice and let $n\in\bZ$.
There are finitely many $\Orth(L)$-orbits of primitive vectors of square $n$.
If $n\ne0$, there are also finitely many orbits of all vectors of square $n$.
If $L$ contains a nonzero isotropic vector, the set of all vectors of square zero has infinitely many orbits.
:::

::: {.proof}

Use the classical finiteness of integral isometry classes of nondegenerate forms of fixed rank and determinant (for example, *Quantitative Reduction Theory and Unlikely Intersections*, IMRN 2022, [Lemma 2.4](https://academic.oup.com/imrn/article/2022/20/16138/6322312)). The determinant of a rank-zero lattice is taken to be one.

First suppose $v$ is primitive and $v^2=n\ne0$. Write $d>0$ for the positive generator of $(v,L)$ and set $K=v^{\perp_L}$. The homomorphism $(v,-)/d\colon L\to\bZ$ is onto, has kernel $K$, and maps $\bZ v$ onto $(n/d)\bZ$. Therefore
$$
[L:\bZ v\perp K]=|n|/d,\qquad
|\det K|=\frac{|n|}{d^2}|\det L|.
$$
The number of possible $d$ is finite since $d\mid n$. For each $d$ the rank and absolute determinant of $K$ are fixed, so there are finitely many possibilities for its isometry class. Fix one representative $K$ and a generator $e$ of the rank-one lattice $[n]$ of square $n$. Every such marked pair $(L,v)$ arises from an integral overlattice of $M=\bZ e\perp K$ inside $M^\vee$, with $v$ identified with $e$. There are finitely many intermediate lattices since $M^\vee/M$ is finite. Equal intermediate lattices give isometric marked pairs, hence one $\Orth(L)$-orbit when the underlying lattice is $L$.

Now suppose $v$ is primitive and isotropic. The class of $v/d$ in $L^\vee/L$ has order $d$, by primitivity, so $d\mid|\det L|$. Choose $w\in L$ with $(v,w)=d$. The map $(v,-)/d$ exhibits $L=v^\perp\oplus\bZ w$ as abelian groups. The quotient $K=v^\perp/\bZ v$ is free (because $v$ is primitive) and nondegenerate: over $\bQ$, the radical of $v^\perp$ is precisely $\bQ v$. Lifting a basis of $K$ gives an integral basis of $L$ together with $v,w$. In this ordered basis the Gram matrix is
$$
\begin{pmatrix}
0&0&d\\
0&G_K&b\\
d&b^\mathsf{T}&c
\end{pmatrix},
\qquad
\det L=-d^2\det K.
$$
Again there are finitely many $d$ and possible isometry classes of $K$. Choose one basis for each class. Adding multiples of $v$ to its lifted basis vectors changes the entries of $b$ by arbitrary multiples of $d$ without changing $G_K$; replacing $w$ by $w+kv$ changes $c$ by $2kd$ and leaves $b$ unchanged. Thus all marked Gram matrices have representatives with $0\le b_i<d$ and $0\le c<2d$. There are only finitely many such matrices. Equality of two marked Gram matrices gives an integral isometry mapping their first basis vector to the other, proving the primitive assertion.

For nonzero square $n$, each nonprimitive vector is $m v$ with $v$ primitive and $m>0$ satisfying $m^2\mid n$. This is a finite union of images of finite primitive orbit sets. For square zero, choose any nonzero primitive isotropic $v$; the multiples $mv$ for positive integers $m$ have distinct contents in the underlying free abelian group, which are invariant under every integral automorphism. They are therefore in distinct orbits.
:::

The last assertion is essential when interpreting representation-counting
results. Ratcliffe–Tschantz, [@RT97],
counts nonzero-square representations in a Euclidean ball. Lauret,
[@Lau13], treats a fixed negative
value for forms of signature $(n,1)$. Gorodnik–Nevo,
[@GN09], concerns
quantitative counting in lattice orbits under stated regularity and
ergodic hypotheses. None of these assertions, as stated, removes the
primitive restriction at square zero.

::: {.proposition #prop:scaled-discriminant-ses title="Bilinear discriminant form of a scaled lattice"}

Let $L$ be an integral lattice and let $m>0$.
Define the finite-length value module
$$
W_m(L)
\definedas
\ker\!\left([m]:W_b(L(m))\longrightarrow W_b(L)\right),
$$
and define the bilinear module
$$
K_m(L)
\definedas
\qty{
L/mL,
W_m(L),
\kappa_m
},
\qquad
\kappa_m(\bar{x},\bar{y})
=
\frac{\beta_L(x,y)}{m}+\bZ.
$$
Then the following is a kernel–cokernel sequence in $\mathbf{BilMod}_{\bZ}$, and its underlying module sequence is short exact:
$$
0
\too
K_m(L)
\too
A_{L(m)}
\xrightarrow{F_m}
A_L
\too
0.
$$
If $L$ is unimodular, then $A_{L(m)}\isoto K_m(L)$ and $A_{L(m)}^\sharp\isoto L/mL\isoto(\bZ/m\bZ)^{\rank L}$.
:::

::: {.proof}

The metric dual of the twist (@def:form-twist) is
$$
L(m)^\#
\isoto
\tfrac1mL^\#.
$$
Multiplication by $m$ on $L_\QQ$ induces $U(F_m)\colon A_{L(m)}^\sharp\too A_L^\sharp$, characterized by
$$
U(F_m)\circ\pi_{L(m)}
=
\pi_L\circ[m]_{L_\QQ}.
$$
Together with multiplication by $m$ on the value modules, this defines
$F_m\colon A_{L(m)}\too A_L$ in $\mathbf{BilMod}_{\bZ}$, because
$$
\bar{\beta}_L(mx,my)
=
m\,\bar{\beta}_{L(m)}(x,y).
$$

The module kernel of $F_m$ is $(\frac1mL)/L\simeq L/mL$ and its value kernel is precisely $W_m(L)$; restricting the pairing gives $\kappa_m$. Thus @prop:bilmod-cokernels gives $\ker F_m=K_m(L)$. Both components of $F_m$ are onto. For the value map, the Smith factors of a nonzero-rank Gram matrix are multiplied by $m$ on twisting, so $N_b(L(m))=|m|N_b(L)$; in rank zero both value modules vanish. The mixed pairings with the module kernel lie in the value kernel because $F_m$ preserves the form. Applying the cokernel formula therefore recovers $A_L$, proving the full kernel–cokernel assertion. If $L$ is unimodular, its discriminant object is zero and this yields $A_{L(m)}\simeq K_m(L)$.

The value kernel cannot be replaced by the image of $\kappa_m$. For $L=\langle2\rangle$ and $m=2$, the latter image is zero while $W_m(L)=\frac12\mathbb Z/\mathbb Z$. The category retains the entire value module even when the restricted form does not generate it.
:::

::: {.definition #def:simultaneous-discriminant-spinor-kernel title="Simultaneous discriminant and spinor kernel" defines="simultaneous discriminant and spinor kernel; $\widetilde\Orth^+(L)$"}
Let $\Orth^+(L)\injects\Orth(L)$ be the spinor kernel of @def:lattice-spinor-kernels. Define $\widetilde\Orth^+(L)$ by the pullback (@def:pullback-square)

\begin{tikzcd}
\widetilde\Orth^+(L) \arrow[r] \arrow[d] & \widetilde\Orth(L) \arrow[d] \\
\Orth^+(L) \arrow[r] & \Orth(L).
\end{tikzcd}

:::
