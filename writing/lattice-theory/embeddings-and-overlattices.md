# Embeddings, overlattices, and gluing {#sec-embeddings-overlattices}

Throughout, $S$, $T$, and $L$ denote @{term:def:form-axioms/symmetric} @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattices}. Unqualified @{term:def:exact-pair/exact-sequences} of their underlying abelian @{term:def:group/groups} are taken in $\mathbb Z$-modules. @{term:def:kernel-cokernel/initial-cokernels} in the variable-value form category are those of @prop:bilmod-cokernels. The notation $A_L$ always denotes the @{term:def:discriminant/bilinear-discriminant-form} of @def:discriminant; when $L$ is @{term:def:even-lattice/even}, $A_{L,q}$ denotes its quadratic discriminant refinement.

## Primitive and saturated sublattices

::: {.proposition #prop:primitive-characterization title="Characterization of primitive embeddings"}

Let $\iota\colon S\injects L$ be a @{term:def:cells/morphism} of @{term:def:lattice/lattices}, and let
$$
0\too S\xrightarrow{\iota}L\xrightarrow{q}Q_\iota\too0
$$
be its @{term:def:kernel-cokernel/cokernel} sequence.
The following conditions are equivalent.

1. $Q_\iota$ is @{term:def:torsion-free-module/torsion-free} (@def:free-module).

2. The [canonical]{.other-sense} [comparison]{.other-sense} $S\to\Sat_L(\iota)$ of @def:saturation is an @{term:def:isomorphism-of-objects/isomorphism}.

3. There exists a $\ZZ$-linear retraction $r\colon L\to S$ with $r\circ\iota=\id_S$.

4. Every @{term:def:based-module} of $S$ over $\ZZ$ extends along $\iota$ to a @{term:def:based-module} of $L$ over $\ZZ$.

5. The restriction @{term:def:cells/morphism} $\iota^\vee\colon\Hom_\ZZ(L,\ZZ)\twoheadrightarrow\Hom_\ZZ(S,\ZZ)$ is an epimorphism in $\bZ\text{-}\mathbf{Mod}$.

6. The [canonical]{.other-sense} @{term:def:cells/morphism} $S\to(S^{\perp L})^{\perp L}$ is an @{term:def:isomorphism-of-objects/isomorphism}.

A @{term:def:cells/morphism} satisfying these conditions is a @{term:def:primitive-embedding/primitive-embedding}.
:::

::: {.proof proves="prop:primitive-characterization"}

Tensor the @{term:def:kernel-cokernel/cokernel} sequence with $\QQ$.
The universal property of @def:saturation gives
$\Sat_L(\iota)\isoto\ker\qty{L\too L_\QQ\too(Q_\iota)_\QQ}$.
The induced sequence
$$
0\too S\too\Sat_L(\iota)
\too\ker\qty{Q_\iota\to(Q_\iota)_\QQ}
\too0
$$
is @{term:def:exact-complex/exact}.
The last term is the @{term:def:torsion-module/torsion} subgroup of the @{term:def:module-subcategories} $\ZZ$-module $Q_\iota$, proving $(1)\Longleftrightarrow(2)$.

A @{term:def:module-subcategories} @{term:def:torsion-free-module/torsion-free} $\ZZ$-module is @{term:def:free-module/free}.
Hence $(1)$ implies that the @{term:def:kernel-cokernel/cokernel} sequence @{term:def:split-short-exact-sequence/splits}, producing the retraction in $(3)$.
Conversely, a retraction gives $L\cong S\oplus\ker r$, so $Q_\iota\cong\ker r$ is @{term:def:free-module/free}.
Thus $(1)\Longleftrightarrow(3)$.

A splitting $L\cong S\oplus\ker r$ extends every @{term:def:based-module} of $S$ to a @{term:def:based-module} of $L$, so $(3)\Longrightarrow(4)$.
Condition $(4)$ implies $(5)$ by extending the values of a functional on an extended @{term:def:based-module}.
For $(5)\Longrightarrow(1)$, the Smith normal form of $\iota$ shows that a nonzero @{term:def:torsion-module/torsion} invariant factor in $Q_\iota$ would obstruct surjectivity of $\iota^\vee$.
Hence $Q_\iota$ is @{term:def:torsion-free-module/torsion-free}.

Over $\QQ$, nondegeneracy gives
$\qty{(S_\QQ)^{\perp L_\QQ}}^{\perp L_\QQ}=S_\QQ$.
Pulling this identity back along $L\to L_\QQ$ gives the [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism}
$(S^{\perp L})^{\perp L}\isoto\Sat_L(\iota)$.
Hence $(2)\Longleftrightarrow(6)$.
:::

## Overlattices and gluing

::: {.definition #def:overlattice title="Overlattices and their discriminant subobjects" defines="overlattice; h-iota|$H_\iota$; overlattices"}

An @{term:def:overlattice} of a @{term:def:lattice/lattice} $S$ is a @{term:def:lattice/lattice} @{term:def:cells/morphism}
$\iota\colon S\injects L$ whose @{term:def:kernel-cokernel/cokernel} $H_\iota$ is finite @{term:def:module-of-finite-length/length}, with @{term:def:exact-complex/exact} sequence
$$
0\too S\xrightarrow{\iota}L\xrightarrow{c_\iota}H_\iota\too0.
$$
Since $\iota_\QQ\colon S_\QQ\isoto L_\QQ$, its inverse induces
$\lambda_\iota\colon L\injects S^\#$ with $\lambda_\iota\circ\iota=\iota_S$.
The inclusion $L\subset S^\#$ gives the module injection $H_\iota=L/S\hookrightarrow A_S^\sharp$. Its pairing is zero modulo $\mathbb Z$ because $L$ is integral, so it defines the form @{term:def:cells/morphism} $\bar\lambda_\iota:(H_\iota,0,0)\hookrightarrow A_S$.
If $S$ is @{term:def:even-lattice/even}, $L$ is @{term:def:even-lattice/even} exactly when this [refines]{.other-sense} to
$\bar{\lambda}_{\iota,q}\colon(H_\iota,0)\injects A_{S,q}$.
:::

::: {.theorem #thm:nikulin-gluing title="Nikulin's gluing correspondence"}

Let $S$ be an @{term:def:even-lattice/even} @{term:def:lattice/lattice}.
Let $\operatorname{Over}^{\mathrm{ev}}(S)$ be the @{term:def:preorder-category/poset} of @{term:def:even-lattice/even} @{term:def:overlattice} @{term:def:cells/morphisms} $S\injects L$, ordered by @{term:def:cells/morphisms} over $S$.
Let $\operatorname{IsoSub}(A_{S,q})$ be the @{term:def:preorder-category/poset} of @{term:def:orthogonal-complement/isotropic} quadratic @{term:def:subobject-relation/subobjects}
$h_q\colon(H,0)\injects A_{S,q}$, ordered by factorization.
Then
$$
\operatorname{Over}^{\mathrm{ev}}(S)
\isoto
\operatorname{IsoSub}(A_{S,q})
$$
as @{term:def:preorder-category/posets} (see [@Nik80, §1.4]).

For $h_q$ with bilinear monomorphism $h\colon H\injects A_S^\sharp$, let
$\pi_S\colon S^\#\twoheadrightarrow A_S^\sharp$ be the @{term:def:kernel-cokernel/cokernel} @{term:def:cells/morphism}.
The corresponding @{term:def:overlattice} is the @{term:def:pullback-square} in $\bZ\text{-}\mathbf{Mod}$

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
be the right orthogonal-complement @{term:def:kernel-cokernel} of the underlying @{term:def:isotropic-subspace/isotropic} bilinear @{term:def:subobject-relation} $h\colon(H,0)\injects A_S$.
Since $h$ is @{term:def:isotropic-subspace/isotropic}, the universal property of the orthogonal-complement @{term:def:kernel-cokernel} gives the unique monomorphism
$$
\lambda_h\colon(H,0)\injects H^{\perp_{A_S}},
\qquad
\kappa_h\circ\lambda_h=h.
$$
The underlying quotient is $H^\perp/H\simeq A_{L_h}^\sharp$, with its induced bilinear and quadratic forms. Write $W_b(S)=\frac1{N_b(S)}\mathbb Z/\mathbb Z$ and let
$j:W_b(L_h)\hookrightarrow W_b(S)$ be the inclusion. With $H^\perp$ carrying the inherited value module $W_b(S)$,
$$
\operatorname{coker}_{\mathbf{BilMod}_{\mathbb Z}}(\lambda_h)
 \simeq j_*A_{L_h}.
$$
Restriction of the descended pairing to its value span $W_b(L_h)$ gives $A_{L_h}$. Likewise, restricting the inherited coefficient module of the quadratic quotient to its value span gives $A_{L_h,q}$.
Moreover,
$$
[L_h:S]=\cardinality{H},
\qquad
\disc{L_h}=\frac{\disc{S}}{\cardinality{H}^2}.
$$
The natural $\Orth(S)$-actions on the two @{term:def:preorder-category/posets} are intertwined by this correspondence.
:::

::: {.proof proves="thm:nikulin-gluing"}

For an @{term:def:overlattice} $\iota\colon S\injects L$, the @{term:def:cells/morphism} $\bar{\lambda}_\iota\colon H_\iota\injects A_S$ is @{term:def:isotropic-subspace/isotropic} precisely because the rational extension of the form on $S$ restricts to an @{term:def:even-lattice/even} integral form on $L$.
If $S\xrightarrow{\iota_1}L_1\xrightarrow{f}L_2$ is a @{term:def:cells/morphism} of @{term:def:overlattice/overlattices}, functoriality of @{term:def:kernel-cokernel/cokernels} gives the unique @{term:def:cells/morphism}
$\bar{f}\colon H_{\iota_1}\too H_{\iota_2}$ satisfying
$\bar{\lambda}_{\iota_2}\circ\bar{f}=\bar{\lambda}_{\iota_1}$.
Thus the construction is order-preserving.

Conversely, the displayed @{term:def:pullback-square} defining $L_h$ has @{term:def:kernel-cokernel} $S$ and @{term:def:kernel-cokernel/cokernel} $H$.
Isotropy of $h$ is exactly the condition that the rational extension of the form on $S$ restrict to an @{term:def:even-lattice/even} integral form on $L_h$.
The two constructions are inverse by the universal properties of the @{term:def:kernel-cokernel/cokernel} and @{term:def:pullback-square}.

The preimage of $H^\perp$ in $S^\#$ is exactly $L_h^\#$: pairing integrally with $L_h$ is the annihilator condition on $H=L_h/S$. Therefore $H^\perp/H=L_h^\#/L_h$ with the same rational pairing modulo $\mathbb Z$. The mixed pairings of $H$ with $H^\perp$ vanish, so @prop:bilmod-cokernels gives the @{term:def:kernel-cokernel/cokernel} with unchanged value module $W_b(S)$, namely $j_*A_{L_h}$. The projection has module @{term:def:kernel-cokernel} $H$ and zero value @{term:def:kernel-cokernel}; hence $(H,0,0)$ is its categorical @{term:def:kernel-cokernel}. Perfectness of $A_{L_h}$ shows its pairing values generate $W_b(L_h)$: the annihilator of their subgroup would otherwise annihilate a nonzero element of the @{term:def:metric-dual/dual}. Equivalently, a finite @{term:def:pairing-adjoints/perfect-pairing} has value denominator equal to the @{term:def:exponent-of-abelian-group/exponent} of its @{term:def:group/group}. The quadratic quotient descends because $q(H)=0$ and the mixed polar terms vanish. A quadratic @{term:def:cells/morphism} killing $H$ factors uniquely through $H^\perp/H$, which is the corresponding universal property with the stated coefficient module.

For example, an @{term:def:even-lattice/even} unimodular @{term:def:overlattice} of a @{term:def:lattice/lattice} with nonzero discriminant has $A_{L_h}=(0,0,0)$, whereas the inherited-value @{term:def:kernel-cokernel/cokernel} is $(0,W_b(S),0)$.
The @{term:def:index} equality follows from the @{term:def:exact-complex/exact} sequence
$$
0\to S\to L_h\to H\to0,
$$
and
$\abs{\disc{S}}=[L_h:S]^2\abs{\disc{L_h}}$.
Equivariance under $\Orth(S)$ follows from functoriality of $S\mapsto(S^\#,A_S,q_S)$.
:::

::: {.construction #cons:embedding-gluing-data title="Gluing data of a primitive embedding" defines="gluing data; h-s-q|$h_{S,q}$; h-t-q|$h_{T,q}$; gamma-q|$\gamma_q$; gluing datum"}

Let $\iota_S\colon S\injects L$ be a @{term:def:primitive-embedding/primitive-embedding} of @{term:def:even-lattice/even} @{term:def:lattice/lattices} with $L$ @{term:def:even-lattice/even}, and let
$\iota_T\colon T\injects L$ represent its @{term:def:orthogonal-complement/orthogonal-complement}.
Then $j\definedas\iota_S\perp\iota_T\colon S\perp T\injects L$ is an @{term:def:even-lattice/even} @{term:def:overlattice}, with @{term:def:kernel-cokernel/cokernel} sequence
$$
0\too S\perp T\xrightarrow{j}L\too H_j\too0.
$$
For the @{term:cons:embedding-gluing-data}, let $h_{j,q}\colon(H_j,0)\injects A_{S,q}\perp A_{T,q}$ be its @{term:def:orthogonal-complement/isotropic} quadratic @{term:def:subobject-relation} from @thm:nikulin-gluing.

Primitivity implies that the two projections of $h_{j,q}$ are monomorphisms.
Write the induced quadratic @{term:def:subobject-relation/subobjects} as
$$
h_{S,q}\colon H_{S,q}\injects A_{S,q},
\qquad
h_{T,q}\colon H_{T,q}\injects A_{T,q}.
$$
Then there is a unique isometry $\gamma_q\colon H_{S,q}\isoto H_{T,q}(-1)$ whose graph is $h_{j,q}$.
Thus the gluing construction attached to $\iota$ is $(h_{S,q},h_{T,q},\gamma_q)$.

The @{term:def:index}/discriminant relation gives
$$
\abs{\disc{T}}
=
\frac{\abs{\disc{L}}\,\cardinality{H_j}^2}{\abs{\disc{S}}}.
$$
If $L$ is unimodular, the two projections are @{term:def:isomorphism-of-objects/isomorphisms} and $A_{S,q}\isoto A_{T,q}(-1)$.
This is the primitive-embedding gluing construction of [@Nik80, §1.4--1.5].
:::

## Primitive-embedding groupoid and orbit sets

::: {.definition #def:coble-embedding-equivalence title="The groupoid of primitive embeddings" defines="groupoid of primitive embeddings; emb-s-l|$\Emb(S,L)$; fixed-target isomorphism classes; primitive-subobject orbit set; mathbf-primemb-s|$\mathbf{PrimEmb}_S$"}

Fix a @{term:def:lattice/lattice} $S$.
Let @{term:def:coble-embedding-equivalence/mathbf-primemb-s} be the @{term:def:core/core} of the @{term:def:subcategory} of the undercategory
$S/\mathbf{Lat}_\ZZ$ on @{term:def:primitive-embedding/primitive} @{term:def:cells/morphisms}.
Thus its objects are @{term:def:primitive-embedding/primitive-embeddings} $\iota\colon S\injects M$, and a @{term:def:cells/morphism}
from $\iota_1\colon S\injects M_1$ to $\iota_2\colon S\injects M_2$ is an isometry
$\varphi\colon M_1\isoto M_2$ for which the triangle

\begin{tikzcd}
& S \arrow[dl,"\iota_1"'] \arrow[dr,"\iota_2"] & \\
M_1 \arrow[rr,"\varphi"'] && M_2
\end{tikzcd}

@{term:def:commutative-diagram/commutes}.

For a fixed @{term:def:codomain-of-a-map/target} $L$, write
$\Emb(S,L)\definedas\operatorname{PrimEmb}(S,L)$ for the set of @{term:def:primitive-embedding} @{term:def:cells/morphisms}.
Postcomposition by $\Orth(L)$ gives the fixed-target @{term:def:isomorphism-of-objects/isomorphism} classes
$\Orth(L)\backslash\Emb(S,L)$.
The commuting right action of $\Orth(S)$ gives the primitive-subobject (@def:subobject-relation) @{term:def:group-orbit/orbit} set
$\Orth(L)\backslash\Emb(S,L)/\Orth(S)$.

Nikulin's primitive-embedding classification [@Nik80 Prop. 1.15.1] classifies the
fixed-source @{term:def:isomorphism-of-objects/isomorphism} classes $\Orth(L)\backslash\Emb(S,L)$ by the corresponding
@{term:cons:embedding-gluing-data}; passing to @{term:def:saturation/primitive} @{term:def:subobject-relation/subobjects} introduces the additional right
$\Orth(S)$-action.
:::

::: {.corollary #cor:primitive-complement-signature title="Signature congruence for primitive complements"}

Let $\iota\colon S\injects\Lambda$ be a @{term:def:primitive-embedding} into an @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice}, and let $\kappa\colon T\injects\Lambda$ represent its @{term:def:orthogonal-complement/orthogonal-complement}.
The gluing construction of @cons:embedding-gluing-data gives an isometry $A_{S,q}\isoto A_{T,q}(-1)$.
Hence
$$
\operatorname{Br}(A_{S,q})
=
-\operatorname{Br}(A_{T,q})
\quad\text{in }\bZ/8\bZ,
$$
and @thm:milgram gives $\signature{S}+\signature{T}\equiv0\pmod8$.
:::

::: {.proof proves="cor:primitive-complement-signature"}

The restricted form on $S_{\bR}$ is @{term:def:polarization/nondegenerate}, hence @{term:def:polarization/perfect}. Applying @thm:orthogonal-decomposition after @{term:def:extension-of-scalars} gives $\Lambda_{\bR}\cong S_{\bR}\perp T_{\bR}$, so @{term:def:signature/signatures} add by @def:signature. The discriminant-form anti-isometry from @cons:embedding-gluing-data and @thm:milgram give the stated congruence.
:::

## Finite-index sublattices and their characters {#sec-sublattice-characters}

::: {.proposition #prop:sublattice-gluing-character-pairing title="The characters and the gluing subgroup of a finite-index inclusion"}

Let $S\subset T$ have finite @{term:def:index}, where $T$ is a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} and $S$ has the restricted form. Put $H=T/S$. With $T$ fixed, $S$ determines the finite subgroup of $\operatorname{Hom}(T,\QQ/\ZZ)$ consisting of characters vanishing on $S$. With $S$ fixed, $T$ determines the subgroup $H\subset A_S=S^\sharp/S$ by @def:overlattice. It is @{term:def:isotropic-subspace/isotropic} for the @{term:def:discbil} and, if $T$ is @{term:def:even-lattice/even}, for the quadratic refinement. The two classifying subgroups are in @{term:def:polarization/perfect} duality by
$$
(S^\sharp/T^\sharp)\times(T/S)\longrightarrow\QQ/\ZZ,
\qquad ([x],[t])\longmapsto (x,t)\bmod\ZZ.
$$
:::

::: {.proof proves="prop:sublattice-gluing-character-pairing"}

@{term:def:pullback-square/initial-pullback} along $T\to H$ identifies $H^\dagger=\operatorname{Hom}(H,\QQ/\ZZ)$ with the characters of $T$ that vanish on $S$. [Evaluation]{.other-sense} recovers $S$ as their common @{term:def:kernel-cokernel} by finite biduality (@prop:torsion-duality-exact). Conversely a finite subgroup $D\subset\operatorname{Hom}(T,\QQ/\ZZ)$ is the full character subgroup of its common @{term:def:kernel-cokernel}: choose $n$ annihilating $D$ and apply finite biduality and exactness to $D\subset(T/nT)^\dagger$. This gives an inclusion-reversing correspondence and uses only the additive @{term:def:group/group} of $T$.

The rational pairing identifies $T_\QQ$ with its linear @{term:def:dualizable-object/dual}. Every character of $H$ pulls back to a character of $T$ and lifts, on a [basis]{.other-sense} of $T$, to a rational linear functional. Its representing vector belongs to $S^\sharp$ because the character vanishes on $S$. Two such vectors represent the same character precisely when their difference belongs to $T^\sharp$. Thus $[x]$ represents the character $[t]\mapsto(x,t)\bmod\ZZ$. Under an isometry $u\colon(T,S)\to(T',S')$, its @{term:def:codomain-of-a-map/image} $[u(x)]$ represents the character carried to $T'/S'$ by composition with the inverse of the induced @{term:def:isomorphism-of-objects/isomorphism} $T/S\to T'/S'$. This follows from $(u(x),u(t))=(x,t)$. On the gluing side, it is the discriminant pairing of $A_S$ against $H$: its annihilator in $A_S$ is $H^\perp=T^\sharp/S$. Thus $A_S/H^\perp\cong H^\dagger$ while $H^\perp/H\cong A_T$ by the gluing correspondence (@thm:nikulin-gluing in the @{term:def:even-lattice/even} case).

For a chain $S\subset T\subset L$ of finite-index inclusions of integral @{term:def:lattice/lattices}, $T/S\subset L/S\subset A_S$ is a flag of bilinearly @{term:def:discriminant/isotropic-subgroups}. Dualizing $0\to T/S\to L/S\to L/T\to0$ gives
$$
0\to T^\sharp/L^\sharp\to S^\sharp/L^\sharp\to S^\sharp/T^\sharp\to0.
$$
The last arrow restricts characters from $L/S$ to $T/S$. In particular the two descriptions commute with passage to an intermediate @{term:def:lattice/lattice}.
:::

## Integral lattice squares and their zeroth groups

The @{term:def:orthogonal-complement/orthogonal} square models have @{term:def:polarization/nondegenerate} @{term:def:even-bilinear-form/even} @{term:def:form-axioms/symmetric} integral $\ZZ$-lattices as objects, including zero.

::: {.definition #def:lattice-square-models title="Rational and integral orthogonal square models" defines="rational orthogonal model; integral orthogonal pushout model; primitive integral model"}

For a @{term:def:commutative-diagram/commutative} square of isometric embeddings with corners
$$
\begin{matrix}
A&\longrightarrow&B\\
\downarrow&&\downarrow\\
C&\longrightarrow&D,
\end{matrix}
$$
identify the @{term:def:codomain-of-a-map/images} in $D_{\QQ}$. In the @{term:def:lattice-square-models} the distinguished squares satisfy
$$
D_{\QQ}=A_{\QQ}\perp(B_{\QQ}\ominus A_{\QQ})
                  \perp(C_{\QQ}\ominus A_{\QQ}),
$$
where $\ominus$ means the @{term:def:orthogonal-complement/orthogonal-complement} of the indicated @{term:def:polarization/nondegenerate} subspace. The @{term:def:lattice-square-models/integral-orthogonal-pushout-model} additionally requires $B\cap C=A$ and $B+C=D$ as abelian @{term:def:group/groups}. Both directions of arrows may be arbitrary isometric embeddings; the @{term:def:lattice-square-models/primitive-integral-model} restricts every arrow to a @{term:def:primitive-embedding/primitive} isometric embedding. Denote their zeroth squares @{term:def:group/groups} by $K_0^{\square,\mathrm{rat}}$, $K_0^{\square,\mathrm{int}}$ and $K_0^{\square,\mathrm{prim}}$.
:::

These are squares categories in the sense of [@CKMZ26, Definitions 1.1 and 1.3]. For example, pasting along $A\subset B\subset E$ successively adds the @{term:def:orthogonal-complement/orthogonal-complements} $B_{\QQ}\ominus A_{\QQ}$ and $E_{\QQ}\ominus B_{\QQ}$; their sum is $E_{\QQ}\ominus A_{\QQ}$. The other direction is identical. Integral @{term:def:pullback-square/pushouts} are [closed]{.other-sense} under pasting, @{term:def:primitive-embedding/primitive-embeddings} under composition, and all three conditions under @{term:def:orthogonal-sum}. Zero is initial in both arrow categories. The two [ordinary]{.other-sense} orthogonal-sum squares with bottom-right corner $X\perp Y$ satisfy the additional hypothesis of that paper's Theorem 3.1. Thus these @{term:def:group/groups} have generators $[L]$ and relations
$$
[0]=0,\qquad [A]+[D]=[B]+[C].
$$
In particular $[X\perp Y]=[X]+[Y]$.

::: {.proposition #prop:lattice-squares-rationalization-index title="Rationalization and the exact integral index defect"}

Let $\operatorname{GW}_{\perp}(\QQ)$ denote the @{term:def:group/group} completion of rational @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric-forms} under @{term:def:orthogonal-sum}, before taking the Witt quotient. Then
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

::: {.proof proves="prop:lattice-squares-rationalization-index"}

Rationalization respects the displayed square relation by @{term:def:orthogonal-sum/orthogonal} decomposition. A finite-index inclusion $P\subset L$ occurs in the rational distinguished square $(0,P,0,L)$, so $[P]=[L]$. Two @{term:def:even-lattice/plural} in one rational formed space have a common finite-index sublattice, their intersection. Every rational formed space admits an @{term:def:even-lattice}, by multiplying a rational @{term:def:based-module} by a sufficiently divisible [even]{.other-sense} integer. Choosing any such @{term:def:lattice/lattice} gives a well-defined additive inverse to rationalization.

For the defect formula, the sequence
$$
0\longrightarrow A'\xrightarrow{(i,-j)}B\oplus C
\longrightarrow D'\longrightarrow0
$$
is @{term:def:exact-pair/exact} in @{term:def:free-module/free} abelian @{term:def:group/groups}. In rational @{term:def:based-module/bases} $a,b,c$ for the three @{term:def:orthogonal-complement/orthogonal} pieces, the determinant-line @{term:def:isomorphism-of-objects/isomorphism} uses @{term:def:kernel-cokernel} @{term:def:based-module} $(a,-a)$ and @{term:def:codomain-of-a-map/target} lifts $(a,0),(b,0),(0,c)$. Its determinant is $\pm1$; the Gram products on both sides have the $a$-block twice and the other two blocks once. Passing to integral @{term:def:based-module/bases} @{term:def:group-orbit/preserves} this equality, because the @{term:def:exact-pair} @{term:def:split-short-exact-sequence/splits} as abelian @{term:def:group/groups}. Hence
$$
|\det B|\,|\det C|=|\det A'|\,|\det D'|.
$$
The index-squared determinant formulas for $A\subset A'$ and $D'\subset D$ give the asserted signs and coefficients.
:::

Thus $U$ and $U(2)$ coincide in the rational model despite discriminant orders one and four. Conversely an arbitrary module @{term:def:pullback-square/pushout} need not be a rational @{term:def:orthogonal-complement/orthogonal} square: the two coordinate lines in the Gram matrix $\qty{\begin{smallmatrix}2&1\\1&2\end{smallmatrix}}$ give determinant three, while their @{term:def:orthogonal-sum} has determinant four.

::: {.example #ex:primitive-glue-discriminant-loss title="Primitive embeddings and orthogonal complements with the same pieces and abstract glue"}

Set $S=U(4)\perp U(2)$, $T=U(4)$, and $P=S\perp T$, with @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-bases} $e_i,f_i$. The @{term:def:even-lattice/even} index-two @{term:def:overlattice/overlattices}
$$
L_1=P+\ZZ(e_1+e_3)/2,\qquad
L_2=P+\ZZ(e_2+e_3)/2
$$
have the same abstract glue @{term:def:group/group} $\ZZ/2$. In both, $S,T$ are @{term:def:saturation/primitive} mutual @{term:def:orthogonal-complement/orthogonal-complements}: the two projections of the glue subgroup to $A_S,A_T$ are @{term:def:injective-map/injective}.

In the four affected coordinates the cross-pairing matrix is
$\qty{\begin{smallmatrix}a/2&2\\0&4\end{smallmatrix}}$, for $a=4,2$ respectively. Its Smith factors are $(2,4)$ and $(1,4)$; independent changes of the two @{term:def:isotropic-basis-hyperbolic-plane/isotropic-bases} therefore give
$$
L_1\cong U(2)\perp U(4)\perp U(2),\qquad
L_2\cong U\perp U(4)\perp U(4).
$$
Their @{term:def:metric-dual/discriminant-groups} are $(\ZZ/2)^4\oplus(\ZZ/4)^2$ and $(\ZZ/4)^4$, although both determinants are $-256$. Thus the embedded @{term:def:discriminant/isotropic-subgroup} $H\hookrightarrow q_S\perp q_T$, whose reduction is $H^\perp/H$, is necessary to recover the glued discriminant form; the abstract @{term:def:group/group} $H$ is insufficient. This uses the @{term:def:even-bilinear-form/even} @{term:def:form-axioms/symmetric} gluing convention of [@Nik80, Prop. 1.4.1 and §1.5].
:::

::: {.lemma #lem:even-genus-hyperbolic-stability title="One hyperbolic plane removes an even genus ambiguity"}

If two @{term:def:even-lattice/even} integral @{term:def:lattice/lattices} have equal ordered @{term:def:signature/signatures} and isomorphic @{term:def:discquad/discriminant-quadratic-forms}, then their @{term:def:orthogonal-sum/orthogonal-sums} with $U$ are integrally isometric.
:::

::: {.proof proves="lem:even-genus-hyperbolic-stability"}

The hypotheses determine the genus [@Nik80, Cor. 1.9.4]. If the common @{term:def:rank-of-free-module/rank} is $r$, each primary @{term:def:metric-dual/discriminant-group} has at most $r$ generators, being a @{term:def:kernel-cokernel/cokernel} of an $r$-by-$r$ Gram matrix. Adding $U$ makes the @{term:def:lattice/lattices} @{term:def:definiteness/indefinite} of @{term:def:rank-of-free-module/rank} $r+2$ without changing their discriminant form. Nikulin's Theorem 1.14.2 applies: the odd-prime @{term:def:rank-of-free-module/rank} bounds hold and its exceptional rank-equals-length case at two does not occur. The genus is therefore a single isometry class. This also covers @{term:def:lattice/lattices} already known to be in the same genus.
:::

::: {.theorem #thm:integral-lattice-squares-k0 title="The full global group, for arbitrary and primitive arrows"}

Put $\mathcal V=\bigoplus_{p\ \mathrm{prime}}\ZZ$, let
$d(L)=(\delta_p(L))_p$, and let
$\bar d:\operatorname{GW}_{\perp}(\QQ)\to\mathcal V/2\mathcal V$ be determinant-valuation parity. Then rationalization and [exact]{.other-sense} determinant valuations induce [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphisms}
$$
K_0^{\square,\mathrm{prim}}
\cong K_0^{\square,\mathrm{int}}
\cong
\operatorname{GW}_{\perp}(\QQ)\times_{\mathcal V/2\mathcal V}\mathcal V.
$$
:::

::: {.proof proves="thm:integral-lattice-squares-k0"}

First work in the @{term:def:saturation/primitive} model. For a pair $X=(L,\phi)$ with $\phi:L\twoheadrightarrow\mathbf F_p$, set
$f(X)=[\ker\phi]-[L]$, and write $X+Y$ for @{term:def:orthogonal-sum} with the sum of the characters. For three pairs $X,Y,Z$, the coordinate inclusions form a distinguished @{term:def:saturation/primitive} square with corners
$$
\ker\phi,\quad\ker(\phi+\psi),\quad
\ker(\phi+\chi),\quad\ker(\phi+\psi+\chi).
$$
Every inclusion is @{term:def:saturation/primitive} as the @{term:def:kernel-cokernel} of a coordinate projection onto a [free]{.other-sense} @{term:def:group/group}. The intersection is $\ker\phi$. For a vector $(l,m,n)$ in the last @{term:def:kernel-cokernel}, choose $l_1$ with $\phi(l_1)=-\psi(m)$ and write it as $(l_1,m,0)+(l-l_1,0,n)$; this proves the @{term:def:pullback-square/pushout} condition. Rationally the @{term:def:orthogonal-complement/orthogonal-complements} are the separate coordinate spaces. Subtracting the ambient orthogonal-sum relations gives
$$
f(X+Y+Z)+f(X)=f(X+Y)+f(X+Z). \tag{*}
$$

For any fixed $Y=(M,\psi)$, choose $X=(\langle a\rangle,\phi)$ with $a=2p^N$ and $\phi(e)=1$, for sufficiently large $N$. We claim $f(X+Y)=f(X)$. Over $\ZZ_p$, lift $\psi$ to $\lambda:M_p\to\ZZ_p$, and let $v\in M_{\QQ_p}$ be its metric @{term:def:metric-dual/dual}; put $c=v^2$. Choose $N$ so that $av\in p^3M_p$, hence $ac\in p^3\ZZ_p$. With
$$
w=e-\tfrac a2v,\qquad u=1+\tfrac a4c
$$
one has $w\equiv e\pmod p$, $u\equiv1\pmod p$, and $w^2=au$. @{term:def:reflection-in-a-vector/initial-reflection} in $w$ satisfies
$$
r_w(e)=e-\frac2u w,\qquad r_w(y)=y+\frac{\lambda(y)}u w.
$$
These formulas and $r_w^2=1$ show it is integral, including at $p=2$. The isometry $r_wr_e$ sends $e$ to $e$ and $y$ to $y+\lambda(y)e$ modulo $p$. It identifies the completed @{term:def:kernel-cokernel/kernels} of $\phi+\psi$ and $\phi$. Hence $\ker(\phi+\psi)$ and $(\ker\phi)\perp M$ are in the same global genus: at all other primes their index-$p$ @{term:def:kernel-cokernel/kernels} are the full modules, and their real spaces agree. By @lem:even-genus-hyperbolic-stability they become integrally isometric after adding $U$, proving the claim. One sufficiently large $N$ works simultaneously for finitely many pairs.

Choose such $X$ for $Y$ and $2Y$. Applying (*) with [base]{.other-sense} $Y$ and other terms $X,Y$ gives $f(2Y)=f(Y)$. Applying (*) next with [bases]{.other-sense} $X$ and $Y$ gives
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
This is an equality of object classes derived using @{term:def:saturation/primitive} squares; the finite-index inclusions themselves are not being called @{term:def:saturation/primitive} arrows.

The displayed map in the theorem is well-defined by @prop:lattice-squares-rationalization-index, with $\eta_p\mapsto(0,2e_p)$. If $[L]-[M]$ maps to zero, equality in rational @{term:def:group/group} completion permits a common rational @{term:def:lattice-isometries/orthogonal} @{term:def:group-orbit/stabilizer}. Choose an @{term:def:even-lattice} in it, add that @{term:def:lattice/lattice} to both sides, and transport the resulting @{term:def:lattice/lattices} into one rational formed space. Their intersection $P$ has finite @{term:def:index} in both. Equal determinant valuations give equal prime valuations of these indices by the index-squared formula; (**) proves equality of their classes. This proves injectivity in the @{term:def:saturation/primitive} model. Surjectivity follows by choosing @{term:def:even-lattice/plural} for a difference of rational forms and correcting its determinant vector by a finite sum of the $\eta_p$; parity makes the correction integral.

All @{term:def:saturation/primitive} distinguished squares are also distinguished in the arbitrary-arrow model. The same invariant is defined there, and the preceding @{term:def:isomorphism-of-objects/isomorphism} factors through its natural surjective map on zeroth @{term:def:group/groups}. Both maps must therefore be @{term:def:isomorphism-of-objects/isomorphisms}.
:::

In particular @{term:def:lattice/lattices} in one genus have the same squares class, and the two @{term:def:lattice/lattices} of @ex:primitive-glue-discriminant-loss coincide in both integral models. The loss of their @{term:def:metric-dual/discriminant-groups} is not removed by restricting the arrows to @{term:def:primitive-embedding/primitive-embeddings}.

::: {.question #qst:lattice-scissors-squares title="Which square relations retain embedded integral glue?"}


Research: [research#850](https://github.com/dzackgarza/research/issues/850).

The two square constructions, their @{term:def:index} defect and their full zeroth @{term:def:group/groups} are determined in @prop:lattice-squares-rationalization-index and @thm:integral-lattice-squares-k0. For a @{term:def:primitive-embedding} $S\subset L$, the inclusion $S\perp S^\perp\subset L$ can still have a nontrivial finite @{term:def:kernel-cokernel/cokernel}; retaining only its @{term:def:index} or abstract glue @{term:def:group/group} cannot recover the discriminant form by @ex:primitive-glue-discriminant-loss.

Which square or correspondence category records the embedded @{term:def:discriminant/isotropic} discriminant subgroup compatibly with successive @{term:def:primitive-embedding/primitive-embeddings}? What are its objects, [horizontal]{.other-sense} and vertical maps, distinguished squares, and @{term:def:pullback-square/pullbacks} expressing common refinements? How does it compare with @{term:def:isotropic-subspace/isotropic} reduction of linking forms and with local Jordan data? Which data survive its relations and @{term:def:group/group} completion? The unweighted integral square relations do not preserve the full constituent polynomial, and orthogonal-sum [stabilization]{.other-sense} has the additional identifications of @prop:integral-form-monoidal-k0.
:::

## Jordan constituents and higher Grothendieck--Witt groups {#sec-jordan-higher-gw}

::: {.notation #not:jordan-scales defines="Jordan scale; j-l|J(L)" title="Odd-prime Jordan constituents"}

For an [odd]{.other-sense} prime $p$, write a Jordan decomposition of a @{term:def:polarization/nondegenerate} integral @{term:def:form-axioms/symmetric} $\ZZ_p$-lattice as
$$
L\cong\mathop{\perp}_{j\ge0}U_j(p^j).
$$
The @{term:def:exponent-of-abelian-group/exponent} $j$ of each nonzero constituent is its @{term:not:jordan-scales}. Only finitely many unimodular constituents $U_j$ are nonzero. Put $r_j=\operatorname{rk}U_j$ and $(-1)^{e_j}=(\det U_j/p)$, with $e_j=0$ if $r_j=0$. The local isometry class is determined by $(r_j,e_j)_j$ [@CS10, Chapter 15, §7, Theorem 9]. Its orthogonal-sum @{term:def:group/group} completion is
$$
\ZZ[t]\oplus\mathbf F_2[t],\qquad
L\longmapsto(R(t),E(t))=\qty{\sum r_jt^j,\sum e_jt^j}.
$$
Equivalently $J(L)=\sum[U_j]t^j$ has coefficients in the isometry-class @{term:def:semigroup-monoid/monoid} of unimodular forms. The construction on objects does not choose functorial summands.
:::

::: {.theorem #thm:odd-jordan-square-quotient title="Exactly which odd-prime constituents survive the integral squares"}

Fix [odd]{.other-sense} $p$. The universal additive quotient of the full local isometry class compatible with either integral square model is $\ZZ^2\oplus(\ZZ/2)^2$. An explicit quotient map is
$$
(R,E)\longmapsto
\qty{
R(1),R'(1),E(1),
\frac{R(p)-R(1)-(p-1)R'(1)}4+\sum_{j\ \mathrm{odd}}e_j\bmod2
}.
$$
The quotient depending only on Jordan @{term:def:rank-of-free-module/ranks} is
$\ZZ[t]/(t-1)^2\cong\ZZ^2$, detected by @{term:def:rank-of-free-module/rank} and determinant valuation.
:::

::: {.proof proves="thm:odd-jordan-square-quotient"}

Every local class is realized by global [even]{.other-sense} rank-one summands with unit coefficients representing the two residue square classes. Thus the asserted local @{term:def:group/group} completion is generated by actual global classes. The division by four is integral since $p^j\equiv1+j(p-1)\pmod4$. The first two coordinates are additive on integral squares. The third is the unit determinant square class. The last follows from the additive rational invariant
$$
\operatorname{excess}_p(L)
=R(p)-R(1)+4\sum_{j\ \mathrm{odd}}e_j\pmod8
$$
[@CS10, Chapter 15, §§5.1--6.2], together with additivity of $(p-1)R'(1)$. Rational square relations give the required rational isometry.

To prove that these are all surviving invariants, use the @{term:def:saturation/primitive} coordinate square $A=\ZZ a$, $B=\ZZ a+\ZZ b$, $C=\ZZ a+\ZZ c$, with ambient Gram matrix
$$
G_p=\begin{pmatrix}
2p^2&2p&2p\\
2p&2(p-1)&2\\
2p&2&2(p-1)
\end{pmatrix}.
$$
In the rational @{term:def:based-module} $a,b-a/p,c-a/p$ it is $\operatorname{diag}(2p^2,2(p-2),2(p-2))$, so the square is @{term:def:definiteness/positive-definite} and rationally @{term:def:orthogonal-complement/orthogonal}; its coordinate modules give the @{term:def:saturation/primitive} integral @{term:def:pullback-square/pushout}. Its Jordan @{term:def:rank-of-free-module/rank} polynomials are
$$
R_A=t^2,\quad R_B=R_C=1+t^2,\quad R_D=1+2t.
$$
Indeed $B,C$ have determinant valuation two and @{term:def:rank-of-free-module/rank} one modulo $p$; $D$ has determinant $8p^2(p-2)^2$ and @{term:def:rank-of-free-module/rank} one modulo $p$, so the remaining two valuations are one each. Hence its full difference is $h=(-(t-1)^2,F)$ for a sign polynomial $F$.

Scaling the square by $p^m$ gives $t^mh$. Scaling it by a nonsquare unit changes $(R,E)$ to $(R,E+\bar R)$; subtracting gives $(0,1+t^2)$, and all its shifts. Every element in the @{term:def:kernel-cokernel} of the displayed quotient map has $R=(t-1)^2g$. Subtract shifts of $h$ to reduce it to $(0,E')$. The remaining conditions say that the sums of the [even]{.other-sense} and [odd]{.other-sense} coefficients of $E'$ both vanish, exactly [divisibility]{.other-sense} by $1+t^2$. The shifts just constructed therefore generate the full @{term:def:kernel-cokernel}. The quotient map is onto using $(1,0),(t-1,0),(0,1),(0,t)$. For @{term:def:rank-of-free-module/ranks} alone the same square and its shifts generate $(t-1)^2\ZZ[t]$, while @{term:def:rank-of-free-module/rank} and determinant valuation show no larger relation subgroup is possible.
:::

::: {.example #ex:dyadic-jordan-symbol-isometry title="A scale-wise constituent polynomial is not invariant at two"}

For $A=\operatorname{diag}(1,2)$ and
$P=\qty{\begin{smallmatrix}1&-2\\1&1\end{smallmatrix}}$,
one has $P^{\mathsf T}AP=\operatorname{diag}(3,6)$ and $\det P=3\in\ZZ_2^\times$. Multiplying by two gives @{term:def:even-lattice/plural}
$$
2\langle1\rangle\perp4\langle1\rangle
\cong2\langle3\rangle\perp4\langle3\rangle.
$$
The displayed unimodular rank-one constituents are not isometric, since $3$ is not a dyadic unit square. Their group-completed classes still differ, detected by determinant square class. Thus the raw scale-wise polynomial is not well-defined at two [even]{.other-sense} before imposing square relations.
:::

::: {.theorem #thm:dyadic-jordan-square-quotient title="The full dyadic local quotient"}

The universal additive quotient of the full dyadic isometry class under the integral square relations, with either arrow convention, is
$$
Q_2^\square\cong\ZZ^2\oplus\ZZ/4\oplus\ZZ/2.
$$
It is detected by @{term:def:rank-of-free-module/rank}, [exact]{.other-sense} determinant valuation, the unit determinant modulo eight, and the rational $2$-signature. The quotient depending only on Jordan @{term:def:rank-of-free-module/ranks} and types I/II is $\ZZ^2$, detected by @{term:def:rank-of-free-module/rank} and determinant valuation.
:::

::: {.proof proves="thm:dyadic-jordan-square-quotient"}

Write $H=U$, $V_2=\qty{\begin{smallmatrix}2&1\\1&2\end{smallmatrix}}$ and
$x_{j,u}=[\langle2^ju\rangle]$, $x_j=x_{j,1}$, for $j\ge1$ and $u=1,3,5,7$ modulo eight. Dyadic block decomposition and adjoining an [odd]{.other-sense} rank-one block to diagonalize a positive-scale @{term:def:even-lattice/even} unimodular block show that $[H],[V_2],x_{j,u}$ generate the local @{term:def:group/group} completion [@AGM20, Lemmas 3.1 and 4.1].

Put $a_j=x_{j,3}-x_j$, $b_j=x_{j,5}-x_j$, $c_j=x_{j,7}-x_j$. Splitting the unit vector $e+2f$ in $\langle u,v\rangle$ gives the unit classes $u+4,v+4$ modulo eight, hence $2b_j=0$ and $c_j=a_j+b_j$. Unimodular classification gives $\langle1,1,1,1\rangle\cong\langle3,3,3,3\rangle$ (equal @{term:def:rank-of-free-module/rank}, type, determinant and oddity), so $4a_j=0$. The integral dyadic @{term:def:based-module}
$$
e+f,\quad(-2ve+uf)/(u+2v)
$$
in $\langle2^ju,2^{j+1}v\rangle$ has determinant one and @{term:not:lattice-basic-invariants/norms}
$2^j(u+2v),2^{j+1}uv/(u+2v)$. Taking $(u,v)=(1,1),(1,3)$ gives
$$
a_{j+1}=-a_j,\qquad b_{j+1}=b_j+2a_j.
$$
Thus all unit differences are generated by $a=a_1$, $b=b_1$, with $4a=2b=0$.

Use the @{term:def:saturation/primitive} coordinate squares with ambient matrices
$$
G_1=\begin{pmatrix}4&2&2\\2&2&1\\2&1&2\end{pmatrix},
\qquad
G_2=2\begin{pmatrix}4&2&2\\2&3&1\\2&1&3\end{pmatrix}.
$$
In the @{term:def:based-module} $a_0,b_0-a_0/2,c_0-a_0/2$ they are respectively
$\operatorname{diag}(4,1,1)$ and $\operatorname{diag}(8,4,4)$, verifying rational orthogonality and positivity. Their Smith valuations are

| Square | $A$ | $B,C$ | $D$ |
|---|---|---|---|
| $G_1$ | $(2)$ | $(1,1)$ | $(0,0,2)$ |
| $G_2$ | $(3)$ | $(1,4)$ | $(1,3,3)$ |

These follow from determinants and the gcds of entries and two-by-two minors. Their @{term:def:rank-of-free-module/rank} differences are
$f_1=2(t-1)^2$ and $f_2=-t(2t+1)(t-1)^2$.
Scaling and using $f_2+t^2f_1=-t(t-1)^2$ expresses every $x_j$ in the subgroup generated by $x_1,x_2,a,b$. In the first square $B,C\cong\langle2,2\rangle$ and
$D_{\ZZ_2}\cong V_2\perp\langle4/3\rangle\cong V_2\perp\langle12\rangle$, so
$$
[V_2]=4x_1-2x_2-a_2.
$$
In $H\perp\langle2\rangle$, the span of $e+z,f+z$ has Gram matrix
$\qty{\begin{smallmatrix}2&3\\3&2\end{smallmatrix}}$, isometric to $V_2$; its @{term:def:orthogonal-complement/orthogonal} line has square class $10$. Hence $[H]=[V_2]+b$. This proves a surjection
$\ZZ\langle x_1,x_2\rangle\oplus(\ZZ/4)\langle a\rangle\oplus(\ZZ/2)\langle b\rangle\to Q_2^\square$.

For injectivity use $(r,d,u,\sigma_2)$, where $\det L=2^du$, $u\in(\ZZ/8)^\times$, and $\sigma_2$ is computed in a rational diagonalization by summing the [odd parts]{.other-sense} and adding four for each coefficient $2^ku$ with [odd]{.other-sense} $k$ and $u\equiv\pm3\pmod8$. Concatenating diagonalizations proves additivity of this rational invariant. Its correction term distinguishes it from the oddity of a chosen Jordan symbol [@AGM20, §3, definition of the $2$-signature before Lemma 3.1, pp. 8--9]. Rational isometry and the integral determinant identity show all four coordinates descend. The @{term:def:free-module/free} coordinates of $x_1,x_2$ are $(1,1),(1,2)$. On the @{term:def:torsion-module/torsion} generators,
$$
(u(a),\sigma_2(a))=(3,6),\qquad
(u(b),\sigma_2(b))=(5,0).
$$
Thus $6i=0\pmod8$ forces the coefficient of $a$ to vanish modulo four, and $5^j=1\pmod8$ forces that of $b$ to vanish modulo two. The surjection is @{term:def:injective-map/injective}.

For the rank-only assertion, the realizable rank-polynomial @{term:def:group/group} is
$P_2=2\ZZ\oplus t\ZZ[t]$: the scale-zero constituent of an @{term:def:even-lattice} is @{term:def:even-lattice/even} unimodular. The relations just displayed and their shifts generate
$(t-1)^2P_2$, exactly the @{term:def:kernel-cokernel} of $f\mapsto(f(1),f'(1))$. This map is onto using $2t-t^2$ and $t^2-t$. Types add no further group-valued invariant: adding an [odd]{.other-sense} rank-one constituent at every occupied positive scale makes both @{term:def:lattice/lattices} with a fixed @{term:def:rank-of-free-module/rank} polynomial type I at those scales; scale zero is already type II. Cancellation in the @{term:def:codomain-of-a-map/target} @{term:def:group/group} therefore removes dependence on type. Every square used here has @{term:def:saturation/primitive} arrows, whereas the detecting invariants hold for all integral squares, proving the assertion for both conventions.
:::

### A canonical graded functor and a finite-congruence higher theorem

::: {.definition #def:orthogonal-sum-spectrum title="The orthogonal-sum group-completion spectrum" defines="$E^\perp(\mathcal C)$; orthogonal-sum group-completion spectrum"}

For a @{term:def:braided-symmetric/symmetric} monoidal isometry groupoid $\mathcal C$, let @{term:def:orthogonal-sum-spectrum} be the connective spectrum associated to the @{term:def:group/group} completion of the $E_\infty$-space $B\mathcal C$ under @{term:def:orthogonal-sum}.
:::

For [odd]{.other-sense} $p$, let $\mathcal C$ be the groupoid of finite @{term:def:free-module/free} $\ZZ_p$-modules with integral @{term:def:form-axioms} @{term:def:regular-scheme/nonsingular} over $\QQ_p$ and all integral isometries. Let $\mathcal D$ be the groupoid of finite-support sequences of @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} $\mathbf F_p$-spaces, with componentwise isometries.

::: {.proposition #prop:canonical-jordan-graded-functor title="Intrinsic Jordan graded spaces and the exact congruence kernels"}

The intrinsic graded spaces are those of Simon Brandhorst and Davide Cesare Veniani, [*Hensel lifting algorithms for quadratic forms*, arXiv:2303.11981v2, Definition 5.2 and Remark 5.3, p. 20](https://arxiv.org/pdf/2303.11981v2#page=20). In their notation $H_i=(p^iL^\vee\cap L)+pL=L(i)+pL$ and $\rho_i(L)=H_i/H_{i+1}=V_i$. Their Proposition 5.4 establishes surjectivity of the graded @{term:def:lattice-isometries/orthogonal} action; the congruence filtration on pp. 23–24 gives the finite $p$-group @{term:def:kernel-cokernel/kernels} below. We use these constructions in the @{term:def:braided-symmetric/symmetric} monoidal groupoid setting.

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
define a @{term:def:braided-symmetric/symmetric} monoidal functor $J_{\rm gr}:\mathcal C\to\mathcal D$, inducing a bijection on isometry-class @{term:def:semigroup-monoid/monoids}.

For $G_n(L)=\operatorname{im}(O(L)\to GL(L/p^nL))$, the induced sequence
$$
1\longrightarrow N_n(L)\longrightarrow G_n(L)
\longrightarrow\prod_i O(V_i,\beta_i)\longrightarrow1
$$
is @{term:def:exact-pair/exact}, with $N_n(L)$ a finite $p$-group. These are reductions of actual isometries, not all solutions of a @{term:def:definiteness} Gram equation modulo $p^n$.
:::

::: {.proof proves="prop:canonical-jordan-graded-functor"}

Changing a lift by an element of $pL\cap L(i)$ changes the scaled pairing by a multiple of $p$, since the other argument belongs to $L(i)$; a change in $L(i+1)$ does so by definition. This proves well-definedness. In any Jordan decomposition,
$$
L(i)=\bigoplus_a p^{\max(0,i-a)}U_a,\quad
F_i=\bigoplus_{a\ge i}U_a/pU_a,\quad
(V_i,\beta_i)\cong(U_i/pU_i,\bar b_i).
$$
Thus the forms are [nonsingular]{.other-sense}. The construction uses only the pairing, so is natural under every isometry and under @{term:def:orthogonal-sum}. Odd-prime constituent classification gives the bijection on isometry classes; any finite list of residue forms lifts by lifting @{term:def:form-axioms/symmetric} Gram matrices with unit determinants.

The lifting argument is the odd-prime unimodular Hensel correction of Brandhorst–Veniani, [Algorithm 1 and its proof, pp. 13–14](https://arxiv.org/pdf/2303.11981v2#page=13), here written with column vectors and a one-step precision increase. Every residue isometry of a unimodular Gram matrix lifts integrally. Indeed, if $P_m^{\mathsf T}AP_m=A+p^mE$, replace $P_m$ by $P_m(I+p^mX)$ with
$X=-\tfrac12A^{-1}E\bmod p$; this corrects the error modulo $p^{m+1}$. The compatible corrections converge in $\ZZ_p$. Apply this blockwise in a chosen Jordan decomposition to prove surjectivity on @{term:def:endomorphism-monoid/automorphism-groups}.

The following is the odd-prime specialization of the congruence filtration of Brandhorst–Veniani, [pp. 23–24](https://arxiv.org/pdf/2303.11981v2#page=23): their $K_0$ is the @{term:def:kernel-cokernel} of the graded action and their $K_n$ the @{term:def:kernel-cokernel} of reduction modulo $p^n$, so $N_n(L)=K_0/K_n$.

At level one, an isometry in the @{term:def:kernel-cokernel} @{term:def:group-orbit/preserves} $F_\bullet$ and acts identically on every graded quotient. In a filtration-adapted @{term:def:based-module} it belongs to a finite unitriangular $p$-group. For general $n$, the @{term:def:kernel-cokernel} of $GL(L/p^nL)\to GL(L/pL)$ has a filtration by additive matrix @{term:def:group/groups} over $\mathbf F_p$. Combining the two observations gives the asserted finite $p$-kernel. The full integral @{term:def:kernel-cokernel} is their inverse limit as a profinite @{term:def:group/group}, because the integral isometry @{term:def:group/group} is @{term:def:closed-subset/closed} in $GL(L)$.
:::

::: {.example #ex:jordan-summands-not-functorial title="An isometry moves every choice of a Jordan complement"}

For $L=\langle1\rangle\perp\langle p\rangle$, choose $u\in\ZZ_p$ with $u^2=1-p$ and $u\equiv1\pmod p$, using Hensel's lemma. Then
$$
g=\begin{pmatrix}u&-p\\1&u\end{pmatrix},\qquad
g^{\mathsf T}\operatorname{diag}(1,p)g=\operatorname{diag}(1,p).
$$
It is trivial on the two graded forms but sends the line spanned by $e_1+ce_2$ modulo $p$ to the line spanned by $e_1+(c+1)e_2$. Hence no complement to $F_1=\mathbf F_pe_2$ is invariant under all isometries, and no Jordan splitting can be chosen naturally on this groupoid. More generally $u^2=1-pv^2$ realizes each lower unipotent matrix modulo $p$. Together with the independent sign changes, this gives $|G_1(L)|=4p$, whereas the product of the two residue @{term:def:lattice-isometries/orthogonal-groups} has order four.
:::

::: {.theorem #thm:jordan-finite-congruence-higher title="All degrees away from $p$ for each finite congruence model"}

Let $\mathcal C_n$ have the same objects as $\mathcal C$ and @{term:def:cells/morphisms} given by reductions modulo $p^n$ of actual isometries. For every $n\ge1$,
$$
E^\perp(\mathcal C_n)[1/p]\simeq
\bigoplus_{i\ge0}
E^\perp(\operatorname{Quad}_{\mathrm{nd}}^\simeq(\mathbf F_p))[1/p].
$$
The localization inverts multiplication by $p$; it is not $p$-completion.
:::

::: {.proof proves="thm:jordan-finite-congruence-higher"}

Apply the finite-kernel result of Brandhorst–Veniani in @prop:canonical-jordan-graded-functor to the group-completion [comparison]{.other-sense}. On each component, @prop:canonical-jordan-graded-functor gives
$BN_n\to BG_n\to B\prod_iO(V_i)$. For a finite $p$-group, positive-degree @{term:def:homology/homology} over $\ZZ[1/p]$ vanishes: averaging by $|N_n|^{-1}\sum_{g\in N_n}g$ [splits]{.other-sense} the augmentation, making the trivial group-ring module @{term:def:projective-module/projective}. The group-extension @{term:def:homology/homology} spectral sequence therefore shows that $BJ_n$ is a $\ZZ[1/p]$-homology [equivalence]{.other-sense}. It is also a bijection on components.

The group-completion theorem localizes @{term:def:homology/homology} at the component @{term:def:semigroup-monoid/monoid}; its centrality condition holds for @{term:def:braided-symmetric/symmetric} monoidal groupoids [@MS76, Proposition 1]. Thus the group-completed spaces still have the same $\ZZ[1/p]$-homology. Their iterated bar deloopings do as well, by Künneth and the realization spectral sequence. The associated connective spectra therefore have identical [stable]{.other-sense} [ordinary]{.other-sense} @{term:def:homology/homology} after inverting $p$. A nonzero connective @{term:def:fiber-cofiber/cofiber} would have a first nonzero @{term:def:homotopy-groups}, detected by [stable]{.other-sense} Hurewicz in that @{term:def:graded-object/degree}, a contradiction. This proves the [equivalence]{.other-sense} with $E^\perp(\mathcal D)[1/p]$. Finally $\mathcal D$ is the filtered union of finite products of the residue-form groupoid. @{term:def:group/initial-group} completion [commutes]{.other-sense} with these filtered @{term:def:limit/colimits} and finite products, giving the displayed coproduct of spectra.
:::

::: {.question #qst:jordan-higher-gw title="The integral higher comparison beyond finite congruence quotients"}


Research: [research#850](https://github.com/dzackgarza/research/issues/850).

The [canonical]{.other-sense} functor, its [exact]{.other-sense} finite @{term:def:kernel-cokernel/kernels} and the all-degrees [comparison]{.other-sense} after inverting $p$ at each finite congruence level are proved in @prop:canonical-jordan-graded-functor and @thm:jordan-finite-congruence-higher. The full constituent polynomial is $\pi_0E^\perp(\mathcal C)$, whereas imposing the integral square relations gives the smaller quotient in @thm:odd-jordan-square-quotient.

What are the positive-degree @{term:def:group/groups} of $E^\perp(\mathcal C)$ when integral isometry @{term:def:group/groups} are treated as discrete? How do they compare with full unimodular $\ZZ_p$ Grothendieck--Witt spectra indexed by scale? What is the $p$-primary congruence contribution? Does a valuation filtration [split]{.other-sense}, or does it have nontrivial extension data? Does @{term:def:group/group} completion commute with the inverse limit of the finite congruence groupoids? The underlying discrete inverse-limit @{term:def:group/group} need not satisfy the finite-group @{term:def:homology/homology} argument. How do the moving-summand isometries of @ex:jordan-summands-not-functorial affect a splitting, and how do the relations of a square category or a category retaining embedded glue affect the [comparison]{.other-sense}?
:::

### Orthogonal-sum group completion over the integers

::: {.proposition #prop:integral-form-monoidal-k0 title="The exact integral orthogonal-sum group completion"}

Let $\mathcal M_{\rm ev}$ be the @{term:def:semigroup-monoid/monoid} of isometry classes of @{term:def:polarization/nondegenerate} @{term:def:even-lattice/even} integral @{term:def:lattice/lattices} of arbitrary @{term:def:signature}, and $\mathcal Q_{\rm fin}$ the @{term:def:semigroup-monoid/monoid} of @{term:def:polarization/nondegenerate} finite @{term:def:R-quadratic-maps/homogeneous-quadratic} forms with values in $\QQ/2\ZZ$. Write $\mathcal Q_{\rm fin}^{\rm gp}$ for its monoidal @{term:def:group/group} completion and $\operatorname{Br}$ for the additive @{term:def:brown-invariant/brown-invariant}. There is a [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism}
$$
\mathcal M_{\rm ev}^{\rm gp}\cong
\{(a,b,d)\in\ZZ^2\times\mathcal Q_{\rm fin}^{\rm gp}:
a-b\equiv\operatorname{Br}(d)\pmod8\},
$$
sending $L$ to $(n_+(L),n_-(L),[q_L])$.

This computes $\pi_0$ of the integral orthogonal-sum spectrum before imposing nonsplit square relations. Equality of the discriminant forms after @{term:def:group/group} completion suffices; equality of the actual discriminant forms is not necessary.
:::

::: {.proof proves="prop:integral-form-monoidal-k0"}

Additivity and the @{term:def:signature} congruence make the map well-defined. For injectivity, suppose $L,M$ have equal ordered @{term:def:signature/signatures} and $[q_L]=[q_M]$ in $\mathcal Q_{\rm fin}^{\rm gp}$. By the definition of @{term:def:semigroup-monoid/monoid} @{term:def:group/group} completion, some finite form $q$ satisfies $q_L\perp q\cong q_M\perp q$. Realize $q$ by an @{term:def:even-lattice/even} integral @{term:def:lattice/lattice} $N$: choose a sufficiently large nonnegative @{term:def:signature} with difference $\operatorname{Br}(q)$ modulo eight and apply Nikulin's existence Corollary 1.10.2. Then @lem:even-genus-hyperbolic-stability gives
$L\perp N\perp U\cong M\perp N\perp U$, proving equality in the @{term:def:group/group} completion.

For surjectivity write $d=[q_1]-[q_2]$. Choose $s_+,s_-\ge0$ with difference $\operatorname{Br}(q_2)$ modulo eight, then increase both enough that $(s_++a,s_-+b)$ is nonnegative and both total @{term:def:rank-of-free-module/ranks} exceed the @{term:def:module-of-finite-length/lengths} of the corresponding finite forms. The displayed congruence supplies the condition for $q_1$. The same existence theorem gives @{term:def:lattice/lattices} of these two @{term:def:signature/signatures} and discriminant forms; their difference maps to $(a,b,d)$. The required @{term:def:signature} congruence and existence statements are [@Nik80, Thm. 1.3.3 and Cor. 1.10.2].
:::

::: {.example #ex:integral-form-group-completion-loses-genus title="Even local genera can merge under orthogonal-sum stabilization"}

Let $L=U(2)$, $M=\langle2\rangle\perp\langle-2\rangle$, and $C=\langle2\rangle$. Their dyadic genera differ: $L_{\ZZ_2}$ has all @{term:not:lattice-basic-invariants/norms} in $4\ZZ_2$, while $M_{\ZZ_2}$ represents two. Nevertheless
$$
P=\begin{pmatrix}1&0&1\\0&-1&-1\\1&1&1\end{pmatrix},
\quad \det P=1,\quad
P^{\mathsf T}
\begin{pmatrix}0&2&0\\2&0&0\\0&0&2\end{pmatrix}P
=\operatorname{diag}(2,2,-2)
$$
proves $L\perp C\cong M\perp C$. Their actual discriminant refinements differ, but their monoidal classes agree. Thus a group-valued additive invariant of these same objects cannot faithfully retain every integral genus or every actual discriminant form. The fixed-genus groupoid, its individual classes and its @{term:def:group-orbit/stabilizers} remain distinct from its group-completed components.
:::

## Gluing integral forms over the finite adèles

::: {.construction #cons:adelic-gluing-genus defines="adelic gluing" title="Adelic gluing in a fixed genus"}

Let $R=\mathcal O_K$ be the ring of integers of a number field. Write $\widehat R=\prod_{v\nmid\infty}R_v$ for the product of its completed local rings, and $\mathbb A_{K,f}=\prod'_{v\nmid\infty}K_v$ for the restricted product with respect to $R_v$. The square of inclusions

\begin{tikzcd}
R \arrow[r] \arrow[d] \arrow[dr,phantom,very near start,"\lrcorner"] & \widehat R \arrow[d] \\
K \arrow[r] & \mathbb A_{K,f}
\end{tikzcd}

is a @{term:def:pullback-square} of @{term:def:operation-axioms/commutative} rings (@def:pullback-square). Indeed an element of $K$ is integral at every finite place exactly when it lies in $R$. For an integral @{term:def:lattice/lattice} $L$ whose pairing is @{term:def:epsilon-symmetric-form/nonsingular} over $K$, put $V=L\otimes_R K$ and $\widehat L=L\otimes_R\widehat R$. Write $G$ for the @{term:def:lattice-isometries} of $V$ over $K$. By @{term:cons:adelic-gluing-genus}, each $g\in G(\mathbb A_{K,f})$ gives the integral @{term:def:lattice/lattice}
$$
L_g=V\cap g\widehat L\ \subset V\otimes_K\mathbb A_{K,f}.
$$
Its completion is $g\widehat L$. To see this, choose $0\ne a\in R$ such that $a\widehat L\subset g\widehat L\subset a^{-1}\widehat L$. The finite module $a^{-1}L/aL$ is the product of its localizations at the primes dividing $a$. The submodule specified by $g\widehat L/a\widehat L$ therefore lifts uniquely between $aL$ and $a^{-1}L$. This lift is $L_g$.

A change of integral frames multiplies $g$ on the right by $\Orth(\widehat L)$. A rational isometry multiplies it on the left by an element of $G(K)$. Conversely, an integral isometry between two glued @{term:def:lattice/lattices} extends over $K$ and identifies their completions. Thus the isometry classes in the genus in $V$ are the double cosets
$$
G(K)\backslash G(\mathbb A_{K,f})/\Orth(\widehat L),
\qquad
\Orth(L_g)=G(K)\cap g\Orth(\widehat L)g^{-1}.
$$
These double cosets describe precisely the classes of @def:genus whose fraction-field pairing is isometric to $V$: the converse follows by identifying the rational spaces, using the local integral isometries at the finitely many places where the @{term:def:lattice/lattices} differ, and using the identity elsewhere. For @{term:def:epsilon-symmetric-form/nonsingular} @{term:def:form-axioms/symmetric} pairings the local isometries at all places imply the rational isometry by Hasse--Minkowski, as in @def:spinor-genus-partition, so in that case their number is the @{term:def:genus/class-number}. When this @{term:def:genus/class-set} is finite and its @{term:def:group-orbit/stabilizers} are finite, their reciprocal orders sum to the @{term:def:mass/mass}. For instance $E_8^{\perp2}$ and $D_{16}^+$ are different global classes with the same local isometry types (@ex:rank16-genus-spinor-partition).
:::

::: {.definition #def:adelic-form-groupoids title="Adelic form groupoids" defines="$\mathcal F(C)$; adelic form groupoids"}

Let $R=\mathcal O_K$, $S=R\setminus\{0\}$, $B=\prod_{v<\infty}R_v$ and
$A=\mathbb A_{K,f}=S^{-1}B$. For $C=R,B,K,A$, let @{term:def:adelic-form-groupoids} be the isometry groupoid of finite @{term:def:projective-module/projective} $C$-modules with @{term:def:form-axioms/symmetric} pairing whose @{term:def:pairing-adjoints/adjoint} becomes @{term:def:equivalence-of-categories/invertible} over $S^{-1}C$. At $K,A$ it must already be @{term:def:equivalence-of-categories/invertible}; at $R,B$ it need not be. One may instead impose $b(x,x)\in2C$ throughout. Use @{term:def:orthogonal-sum} as monoidal operation.
:::

The equality $A=S^{-1}B$ follows because an adele has nonintegral coordinates at finitely many places, and a nonzero element of the product of the requisite denominator ideals clears them. This is a finite-support condition, not merely invertibility of each separate local @{term:def:pairing-adjoints/adjoint}.

::: {.theorem #thm:adelic-form-groupoid-descent title="Exact descent of the isometry groupoids and discriminant modules"}

There is a @{term:def:braided-symmetric/symmetric} monoidal @{term:def:equivalence-of-objects}
$$
\mathcal F(R)\simeq
\mathcal F(K)\times^h_{\mathcal F(A)}\mathcal F(B).
$$
It gives a homotopy @{term:def:pullback-square} on classifying spaces. A common-rank family of local integral [nonsingular]{.other-sense} forms belongs to the $B$-corner precisely when it is unimodular at almost every finite place. For the descended @{term:def:lattice/lattice}, the actual discriminant module and its linking pairing are the direct sums of their local primary counterparts.
:::

::: {.proof proves="thm:adelic-form-groupoid-descent"}

An object on the right consists of a rational formed space $V$, a formed finite @{term:def:projective-module/projective} $B$-module $P$, and an adelic isometry $\alpha:P_A\to V_A$. The module $P$ is @{term:def:free-module/free} of @{term:def:rank-of-free-module/rank} $\dim_KV$: present it by an idempotent in $M_m(B)$, choose @{term:def:based-module/bases} for its @{term:def:codomain-of-a-map/image} and complementary @{term:def:codomain-of-a-map/image} at each place, and take the product of those @{term:def:equivalence-of-categories/invertible} local matrices. The adelic identification forces the same @{term:def:codomain-of-a-map/image} @{term:def:rank-of-free-module/rank} everywhere.

Choose a full reference @{term:def:lattice/lattice} $L_0\subset V$. Clearing the denominators of matrices of $\alpha$ and $\alpha^{-1}$ gives $0\ne a\in R$ with
$$
a\widehat L_0\subset\alpha P\subset a^{-1}\widehat L_0.
$$
The finite module $a^{-1}L_0/aL_0$ is the product of its local primary modules at primes dividing $a$. Its submodules satisfy the same Chinese-remainder decomposition. Hence $\alpha P/a\widehat L_0$ descends uniquely to a submodule, whose @{term:def:codomain-of-a-map/inverse-image} is
$$
L=V\cap\alpha P.
$$
It is a finite @{term:def:torsion-free-module} over the Dedekind ring $R$, hence @{term:def:projective-module/projective}, with generic @{term:def:base-scheme/fiber} $V$ and completion $\alpha P$. Pairing values belong to $K\cap B=R$; for evenness apply the same statement to $b(x,x)/2$. The rational @{term:def:pairing-adjoints/adjoint} is @{term:def:equivalence-of-categories/invertible}.

A compatible rational and integral-adelic isometry @{term:def:group-orbit/preserves} these intersections, and its inverse does also. Conversely an integral isometry extends uniquely to the compatible pair. The construction recovers every original @{term:def:lattice/lattice} and @{term:def:commutative-diagram/commutes} with @{term:def:orthogonal-sum/orthogonal-sums}. This proves the @{term:def:equivalence-of-objects} on objects and all @{term:def:cells/morphisms}.

For a common-rank local family with Gram matrix in $M_n(B)$, its inverse belongs to $M_n(A)$ exactly when the local inverse is integral almost everywhere. This is equivalent to local unimodularity almost everywhere. For example, the family $\langle p\rangle$ at every rational prime is @{term:def:regular-scheme/nonsingular} at each $\QQ_p$, but its inverse tuple $(1/p)_p$ is not an adele, so it is not an object of the required $B$-corner.

Finally the @{term:def:kernel-cokernel/cokernel} of $L\to L^\vee$ is finite @{term:def:torsion-module/torsion}. @{term:def:metric-dual/initial-duals} of finite @{term:def:projective-module/projectives} commute with completion, so its localizations are the local discriminant modules. Its description as $L^\#/L$ identifies the pairings. The value-module @{term:def:isomorphism-of-objects/isomorphism}
$$
K/R\cong\bigoplus_{v<\infty}K_v/R_v
$$
follows on the subgroups killed by each $a\in S$ from Chinese remainders for $a^{-1}R/R$, and then by their union. Distinct primary parts pair to zero because their annihilator ideals are coprime. This proves the linking-pairing assertion.
:::

The intersection proof extends @cons:adelic-gluing-genus from one fixed genus to all compatible formed objects; fixing the two isometry types recovers its double-coset groupoid and @{term:def:group-orbit/stabilizers}. For adelic descent of [perfect]{.other-sense} complexes, see [@Gro17, Theorem 3.1 and Corollaries 3.38--3.39].

::: {.theorem #thm:adelic-form-spectral-pi0 title="The nonpositive-degree comparison after orthogonal-sum group completion"}

Put $E(C)=E^\perp(\mathcal F(C))$ and
$$
P_E=E(K)\times^h_{E(A)}E(B).
$$
For either the @{term:def:even-lattice/even} or unrestricted @{term:def:form-axioms/symmetric} convention:

1. $E(B)\to E(A)$ is surjective on $\pi_0$ and $\pi_1$.
2. $P_E$ is connective,
   $$
   \pi_0P_E=\pi_0E(K)\times_{\pi_0E(A)}\pi_0E(B),
   $$
   and $\pi_0E(R)\to\pi_0P_E$ is surjective.
3. For $R=\ZZ$, that [comparison]{.other-sense} is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof proves="thm:adelic-form-spectral-pi0"}

Integralization and @{term:def:based-loop/loops}. Every formed finite @{term:def:projective-module/projective} over $A$ has a formed $B$-lattice. Present the module by an idempotent in $M_m(A)$. Outside finitely many places the idempotent, pairing and inverse pairing are integral, giving unimodular local @{term:def:lattice/lattices}. At the other places choose full @{term:def:lattice/lattices} in the local formed spaces. Their product is finite @{term:def:projective-module/projective} over $B$: the bounded local @{term:def:rank-of-free-module/ranks} define a diagonal idempotent in $M_m(B)$. A single nonzero scalar in $R$ clears the finitely many pairing denominators; an additional factor of two enforces evenness. This proves surjectivity on components.

An adelic isometry $g$ is a product of a uniformly bounded number of involutive adelic isometries, each integral outside a finite set. To see this, at a good place of [odd]{.other-sense} residue @{term:def:characteristic-of-field/characteristic} use a vector $e$ of unit @{term:not:lattice-basic-invariants} in the @{term:def:unimodular/unimodular-lattice} and put $w=g(e)$. Since
$$
(w-e)^2+(w+e)^2=4e^2
$$
is a unit, @{term:def:reflection-in-a-vector/reflection} in $w-e$, or @{term:def:reflection-in-a-vector/reflection} in $w+e$ followed by @{term:def:reflection-in-a-vector/reflection} in $e$, sends $w$ to $e$ integrally. Restrict to $e^\perp$ and induct. At the finitely many other places use the same argument over the field, choosing nonzero @{term:not:lattice-basic-invariants/norms}. At most $2m$ @{term:def:reflection-in-a-vector/reflections} suffice; pad with identities and assemble the factors across places. Each factor is an adelic @{term:def:endomorphism-monoid/involution}.

Each such @{term:def:endomorphism-monoid/involution} $h$ @{term:def:group-orbit/preserves} a $B$-lattice: start with $Q$ and take $Q+hQ$, which differs from it at only finitely many places. Scale it to make the pairing integral and, if required, @{term:def:even-lattice/even}. No common @{term:def:lattice/lattice} for all @{term:def:endomorphism-monoid/involutions} or for $g$ itself is asserted. The group-completion @{term:def:homology/homology} theorem says that degree-one @{term:def:homology/homology} is generated by translated automorphism classes of actual objects: before completion the space is a disjoint union of classifying spaces, and completion localizes at its components. The identity component is an infinite @{term:def:loops-suspension/loop} space, so its $\pi_1$ is abelian and equals $H_1$. A product of automorphisms gives the sum of its @{term:def:based-loop} classes. The @{term:def:endomorphism-monoid/involution} factorization therefore lifts every generator of $\pi_1E(A)$ to $\pi_1E(B)$. The @{term:def:homology/homology} theorem used here is [@MS76, Proposition 1].

The @{term:def:fiber-sequence}
$P_E\to E(K)\oplus E(B)\to E(A)$ now proves connectivity and the stated formula for $\pi_0P_E$.

**Surjectivity from the number ring.** Let $x=[V]-[W]$ and $y=[Q]-[T]$ have equal @{term:def:codomain-of-a-map/images} over $A$. For a formed @{term:def:projective-module/projective} $T$ over $B$, choose a complement of local @{term:def:rank-of-free-module/ranks} $n-\operatorname{rk}T_v$, with Gram matrix $2I$ on each local summand. It is finite @{term:def:projective-module/projective} and [nonsingular]{.other-sense} after localization. Thus $T'=T\perp C$ has constant @{term:def:finite-locally-free-module/rank} and is @{term:def:free-module/free} over $B$. Its generic extension satisfies
$$
T'_A\perp(-T'_A)\cong H_A^n,
$$
by the complementary diagonal and antidiagonal @{term:def:orthogonal-complement/isotropic} summands; two is @{term:def:equivalence-of-categories/invertible} in $A$. The same device applies to formed $A$-projectives after integralization.

First add $C$ and then $-T'$ to both numerator and denominator of $y$. Its denominator is now @{term:def:hyperbolic-form/hyperbolic} over $A$. Add $-W$ to both terms of $x$ and add @{term:def:hyperbolic-plane/hyperbolic-planes} to both terms on whichever side has smaller denominator @{term:def:rank-of-free-module/rank}. The denominators now match by an actual adelic isometry. Equality of the two virtual numerator classes implies an actual common formed $A$-stabilizer $Z$. Enlarge it by the preceding device to a @{term:def:hyperbolic-form/hyperbolic} formed space, so the same @{term:def:group-orbit/stabilizer} is available over both $K$ and $B$. After adding it to both numerators and denominators, there are actual adelic identifications of both pairs. Apply @thm:adelic-form-groupoid-descent separately to these two pairs. The difference of their descended $R$-lattices maps to $(x,y)$.

**Injectivity over $\ZZ$.** If $[L]-[M]$ maps to zero, its rational vanishing gives equal ordered real @{term:def:signature/signatures}. Its vanishing over $B$ gives an actual formed $B$-stabilizer $T$ with $L_B\perp T\cong M_B\perp T$. Enlarge $T$ to a formed $T''$ whose generic extension is @{term:def:hyperbolic-form/hyperbolic}, and descend the compatible rational @{term:def:hyperbolic-form/hyperbolic} space and $T''$ to a global @{term:def:lattice/lattice} $N$. Then $L\perp N$ and $M\perp N$ are in the same genus.

In the @{term:def:even-lattice/even} convention, adding $U$ gives an integral isometry by @lem:even-genus-hyperbolic-stability. In the unrestricted @{term:def:form-axioms/symmetric} convention, add $\langle1\rangle\perp U$ to both. They become @{term:def:odd-lattice/odd} @{term:def:definiteness/indefinite}, with @{term:def:rank-of-free-module/rank} at least two greater than each odd-primary discriminant @{term:def:coble-discriminant-forms/length} and at least three greater than the dyadic [length]{.other-sense}. [@Nik80, Thm. 1.16.10, p. 132] gives uniqueness in that genus, hence an integral isometry. Cancelling the common summands in @{term:def:group/group} completion proves injectivity in both conventions.
:::

::: {.question #qst:adelic-descent-nonunimodular-forms title="Higher adelic descent for a specified non-unimodular form spectrum"}


Research: [research#850](https://github.com/dzackgarza/research/issues/850).

The actual isometry groupoids, their finite-support condition and their discriminant linking modules satisfy the descent theorem @thm:adelic-form-groupoid-descent. For their orthogonal-sum spectra, @thm:adelic-form-spectral-pi0 proves the [comparison]{.other-sense} on nonpositive @{term:def:graded-object/degrees} over $\ZZ$ and surjectivity on $\pi_0$ over every number ring.

Is
$$
E(R)\longrightarrow E(K)\times^h_{E(\mathbb A_{K,f})}E(\widehat R)
$$
an @{term:def:equivalence-of-objects} in positive @{term:def:graded-object/degrees} for the @{term:def:even-lattice/even} or unrestricted @{term:def:form-axioms/symmetric} groupoid model of @def:adelic-form-groupoids? Is it @{term:def:injective-map/injective} on $\pi_0$ over general number rings? What are the higher connecting maps, beginning with $\pi_2E(\mathbb A_{K,f})$? For a square or form spectrum with additional data and relations, when does @{term:def:group/group} completion preserve the adelic @{term:def:pullback-square}?

The individual genus classes and @{term:def:group-orbit/stabilizers} of @cons:adelic-gluing-genus are retained by its groupoid. Their separate @{term:def:mass/mass} contributions cannot be recovered from the group-completed component alone: @prop:integral-form-monoidal-k0 and @ex:integral-form-group-completion-loses-genus give the precise failure already over $\ZZ$. How does a higher or enriched form construction compare with that groupoid and its @{term:def:group-orbit/stabilizers}?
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

::: {.proof proves="prop:hermitian-unweighted-lift"}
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

::: {.proof proves="lem:hermitian-trace-ideal"}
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

::: {.proof proves="thm:hermitian-direct-residue-lifting"}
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

For $G=H$, choose $b$ with $I^b H^{-1}$ integral. Then $L^\#\subseteq I^{-b}L$, where $L^\#$ is the @{term:def:ring-with-involution/hermitian} @{term:def:metric-dual/dual-lattice}. At depth $k\geq\max(1,b)$, two [exact]{.other-sense} automorphisms with the same [ordinary]{.other-sense} residue differ on $L^\#$ by a map into $L$, hence act identically on $L^\#/L$. The accepted residues therefore determine the full local @{term:def:codomain-of-a-map/image} on this quotient. For finite congruence markings on a global @{term:def:ring-with-involution/hermitian} @{term:def:lattice/lattice} one must still impose the simultaneous global determinant obstruction; local @{term:def:codomain-of-a-map/images} alone need not be the @{term:def:codomain-of-a-map/image} of the global @{term:def:group/group} of isometries.
:::

::: {.proof proves="cor:hermitian-arbitrary-depth-image"}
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

::: {.proof proves="thm:hermitian-congruence-layer-orders"}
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

## Finiteness of embedding orbits

::: {.proposition #prop:embedding-finiteness title="Finiteness of primitive-embedding orbits into an even unimodular lattice"}

Let $S$ and $L$ be @{term:def:even-lattice/plural} with $L$ unimodular.
Then $\Orth(L)\backslash\Emb(S,L)$ is finite.
:::

::: {.proof proves="prop:embedding-finiteness"}

Fix $\iota\colon S\injects L$ and put $T\definedas S^{\perp L}$.
Unimodularity of $L$ gives an isometry $A_{S,q}\isoto A_{T,q}(-1)$.
The @{term:def:signature} of $T$ together with $A_{T,q}$ is therefore fixed, so $T$ belongs to a fixed genus; that genus contains finitely many integral isometry classes.

For each such $T$, the set $\operatorname{Iso}\qty{A_{S,q},A_{T,q}(-1)}$ is finite because the discriminant modules $A_S^\sharp$ and $A_T^\sharp$ have finite cardinality.
Nikulin's @{term:def:equivalence-relation} on these @{term:cons:embedding-gluing-data} is induced by isometries of the @{term:def:codomain-of-a-map/target} and complement [@Nik80, Prop. 1.15.1].
Hence only finitely many $\Orth(L)$-orbits of @{term:def:primitive-embedding/primitive-embeddings} occur.
:::

::: {.proposition #prop:fixed-norm-orbit-finiteness title="Finiteness of fixed-square vector orbits"}

Let $L$ be a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} and let $n\in\bZ$.
There are finitely many $\Orth(L)$-orbits of @{term:def:saturation/primitive-vectors} of square $n$.
If $n\ne0$, there are also finitely many @{term:def:group-orbit/orbits} of all vectors of square $n$.
If $L$ contains a nonzero @{term:def:isotropic-subspace/isotropic-vector}, the set of all vectors of square zero has infinitely many @{term:def:group-orbit/orbits}.
:::

::: {.proof proves="prop:fixed-norm-orbit-finiteness"}

Use the classical finiteness of integral isometry classes of @{term:def:polarization/nondegenerate} forms of fixed @{term:def:rank-of-free-module/rank} and determinant (for example, *Quantitative Reduction Theory and Unlikely Intersections*, IMRN 2022, [Lemma 2.4](https://academic.oup.com/imrn/article/2022/20/16138/6322312)). The determinant of a rank-zero @{term:def:lattice/lattice} is taken to be one.

First suppose $v$ is @{term:def:saturation/primitive} and $v^2=n\ne0$. Write $d>0$ for the positive generator of $(v,L)$ and set $K=v^{\perp_L}$. The homomorphism $(v,-)/d\colon L\to\bZ$ is onto, has @{term:def:kernel-cokernel} $K$, and maps $\bZ v$ onto $(n/d)\bZ$. Therefore
$$
[L:\bZ v\perp K]=|n|/d,\qquad
|\det K|=\frac{|n|}{d^2}|\det L|.
$$
The number of possible $d$ is finite since $d\mid n$. For each $d$ the @{term:def:rank-of-free-module/rank} and absolute determinant of $K$ are fixed, so there are finitely many possibilities for its isometry class. Fix one representative $K$ and a generator $e$ of the rank-one @{term:def:lattice/lattice} $[n]$ of square $n$. Every such marked pair $(L,v)$ arises from an integral @{term:def:overlattice} of $M=\bZ e\perp K$ inside $M^\vee$, with $v$ identified with $e$. There are finitely many intermediate @{term:def:lattice/lattices} since $M^\vee/M$ is finite. Equal intermediate @{term:def:lattice/lattices} give isometric marked pairs, hence one $\Orth(L)$-orbit when the underlying @{term:def:lattice/lattice} is $L$.

Now suppose $v$ is @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic}. The class of $v/d$ in $L^\vee/L$ has order $d$, by primitivity, so $d\mid|\det L|$. Choose $w\in L$ with $(v,w)=d$. The map $(v,-)/d$ exhibits $L=v^\perp\oplus\bZ w$ as abelian @{term:def:group/groups}. The quotient $K=v^\perp/\bZ v$ is @{term:def:free-module/free} (because $v$ is @{term:def:saturation/primitive}) and @{term:def:polarization/nondegenerate}: over $\bQ$, the @{term:def:two-witnesses} of $v^\perp$ is precisely $\bQ v$. Lifting a @{term:def:based-module} of $K$ gives an integral @{term:def:based-module} of $L$ together with $v,w$. In this ordered @{term:def:based-module} the Gram matrix is
$$
\begin{pmatrix}
0&0&d\\
0&G_K&b\\
d&b^\mathsf{T}&c
\end{pmatrix},
\qquad
\det L=-d^2\det K.
$$
Again there are finitely many $d$ and possible isometry classes of $K$. Choose one @{term:def:based-module} for each class. Adding multiples of $v$ to its lifted @{term:def:based-module} vectors changes the entries of $b$ by arbitrary multiples of $d$ without changing $G_K$; replacing $w$ by $w+kv$ changes $c$ by $2kd$ and leaves $b$ unchanged. Thus all marked Gram matrices have representatives with $0\le b_i<d$ and $0\le c<2d$. There are only finitely many such matrices. Equality of two marked Gram matrices gives an integral isometry mapping their first @{term:def:based-module} vector to the other, proving the @{term:def:saturation/primitive} assertion.

For nonzero square $n$, each nonprimitive vector is $m v$ with $v$ @{term:def:saturation/primitive} and $m>0$ satisfying $m^2\mid n$. This is a finite union of @{term:def:codomain-of-a-map/images} of finite @{term:def:saturation/primitive} @{term:def:group-orbit/orbit} sets. For square zero, choose any nonzero @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$; the multiples $mv$ for positive integers $m$ have distinct contents in the underlying @{term:def:free-module/free} abelian @{term:def:group/group}, which are invariant under every integral automorphism. They are therefore in distinct @{term:def:group-orbit/orbits}.
:::

Ratcliffe–Tschantz [@RT97] counts nonzero-square [representations]{.other-sense} in a @{term:def:euclidean-structure/euclidean} ball. Lauret,
[@Lau13], treats a fixed negative
value for forms of @{term:def:signature} $(n,1)$. Gorodnik–Nevo,
[@GN09], concerns
quantitative counting in @{term:def:lattice/lattice} @{term:def:group-orbit/orbits} under stated regularity and
ergodic hypotheses.

::: {.proposition #prop:scaled-discriminant-ses title="Bilinear discriminant form of a scaled lattice"}

Let $L$ be an integral @{term:def:lattice/lattice} and let $m>0$.
Define the finite-length value module
$$
W_m(L)
\definedas
\ker\!\qty{[m]:W_b(L(m))\longrightarrow W_b(L)},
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
Then the following is a @{term:def:kernel-cokernel}–@{term:def:kernel-cokernel/cokernel} sequence in $\mathbf{BilMod}_{\bZ}$, and its underlying module sequence is short @{term:def:exact-pair/exact}:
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

::: {.proof proves="prop:scaled-discriminant-ses"}

The metric @{term:def:metric-dual/dual} of the @{term:def:form-twist} is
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

The module @{term:def:kernel-cokernel} of $F_m$ is $(\frac1mL)/L\simeq L/mL$ and its value @{term:def:kernel-cokernel} is precisely $W_m(L)$; restricting the pairing gives $\kappa_m$. Thus @prop:bilmod-cokernels gives $\ker F_m=K_m(L)$. Both components of $F_m$ are onto. For the value map, the Smith factors of a nonzero-rank Gram matrix are multiplied by $m$ on twisting, so $N_b(L(m))=|m|N_b(L)$; in @{term:def:rank-of-free-module/rank} zero both value modules vanish. The mixed pairings with the module @{term:def:kernel-cokernel} lie in the value @{term:def:kernel-cokernel} because $F_m$ @{term:def:form-categories/preserves} the form. Applying the @{term:def:kernel-cokernel/cokernel} formula therefore recovers $A_L$, proving the full @{term:def:kernel-cokernel}–@{term:def:kernel-cokernel/cokernel} assertion. If $L$ is unimodular, its discriminant object is zero and this yields $A_{L(m)}\simeq K_m(L)$.

The value @{term:def:kernel-cokernel} cannot be replaced by the @{term:def:codomain-of-a-map/image} of $\kappa_m$. For $L=\langle2\rangle$ and $m=2$, the latter @{term:def:codomain-of-a-map/image} is zero while $W_m(L)=\frac12\mathbb Z/\mathbb Z$. The category retains the entire value module [even]{.other-sense} when the restricted form does not generate it.
:::
