# Embeddings, overlattices, and gluing {#sec-embeddings-overlattices}


Throughout, $S$, $T$, and $L$ denote nondegenerate integral lattices. The notation $A_L$ always denotes the bilinear discriminant form of @def:discriminant; when $L$ is even, $A_{L,q}$ denotes its quadratic discriminant refinement.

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
Functoriality of the bilinear cokernel gives
$\bar{\lambda}_\iota\colon(H_\iota,0)\injects A_S$.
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
Then
$$
A_{L_h}
\isoto
\coker_{\mathbf{BilMod}_{\bZ}}(\lambda_h),
$$
while $A_{L_h,q}$ is the corresponding quadratic cokernel of the induced isotropic quadratic subobject.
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

The bilinear discriminant object is therefore the cokernel sequence
$$
0
\too
(H,0)
\xrightarrow{\lambda_h}
H^{\perp_{A_S}}
\too
A_{L_h}
\too
0
$$
in $\mathbf{BilMod}_{\bZ}$.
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

::: {.question #qst:lattice-scissors-squares title="Which cuts of an integral lattice give a scissors relation?"}

A Jordan decomposition over $\ZZ_p$ supplies local modular summands. Which inclusion, quotient and commutative square would justify cutting the original $\ZZ$-lattice into pieces? Even a primitive nondegenerate inclusion $S\subset L$ can leave finite glue between $S\perp S^\perp$ and $L$.

For example, give $L=\ZZ^2$ its usual dot product and take $S=\ZZ(1,1)$. Its orthogonal complement is $\ZZ(1,-1)$. Both lines are primitive, but their generators have determinant $-2$. The sum has index two, and $L/S$ has no pairing induced directly by the dot product: $0$ and $(1,1)$ represent the same coset and have different squares.

In a scissors construction based on squares, which squares are admissible, what are their horizontal and vertical maps, and which pullbacks express compatible refinements of two cuts? For an orthogonal splitting the relation $[L]=[S]+[S^\perp]$ follows from additivity under orthogonal sum. Should a finite-index decomposition impose this same relation, or should the embedding and its glue contribute a term? Which choice gives an invariant of integral lattices and recovers the proposed local relations after completion?
:::

## Jordan constituents and higher Grothendieck–Witt groups {#sec-jordan-higher-gw}

::: {.notation #not:jordan-scales defines="Jordan scale; J(L)" title="Scales in a Jordan decomposition"}
Write a Jordan decomposition of a nondegenerate integral symmetric lattice over $\ZZ_3$ as
$$
L\simeq\mathop{\perp}_{a\geq0} U_a(3^a).
$$
Here $U_a$ is unimodular (@def:unimodular), its pairing is multiplied by $3^a$, and only finitely many constituents have positive rank [@OM00, §91C]. Write $J(L)=\sum_a[U_a]t^a$ in the polynomial semiring over the isometry classes of unimodular $\ZZ_3$-lattices, with orthogonal sum and tensor product as the coefficient operations. The non-dyadic isometry criterion identifies the summands up to isometry at each scale [@OM00, Thm. 92:2].
:::

::: {.example #ex:dyadic-jordan-symbol-isometry title="Local isometry and noncanonical Jordan constituents at $2$"}
The integral Gram matrices $A=\operatorname{diag}(1,2)$ and
$B=\operatorname{diag}(3,6)$ define isometric lattices over $\ZZ_2$,
although their displayed diagonal Jordan constituents have different unit
coefficients. The explicit change of basis is
$$
M=\begin{pmatrix}1&-2\\1&1\end{pmatrix},
\qquad M^{\mathsf T}AM=B,
\qquad \det(M)=3\in\ZZ_2^\times.
$$
Thus equality of the raw constituent coefficient lists is not a necessary
condition for dyadic local isometry. This witness comes from the original
[local-isometry canonicalization specification](https://github.com/dzackgarza/research/blob/889f214f54198fb4e46fce69be1d80a84b062230/computations/scripts/lattice-research/specs/tests/test_local_isometry_canonicalization.py).
:::

::: {.question #qst:jordan-higher-gw title="What does Jordan decomposition over $\ZZ_3$ give in higher Grothendieck–Witt theory for non-unimodular forms?"}
Which spectrum for nondegenerate integral symmetric forms realizes the constituent calculation of @not:jordan-scales on $\pi_0$ after group completion? In positive degrees, does the valuation filtration give copies of the unimodular Grothendieck–Witt spectrum indexed by scale? If so, does it split, or does it recover the higher groups through extensions? In particular, how does the construction account for isometries of $L$ that move a chosen Jordan summand?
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

::: {.question #qst:adelic-descent-nonunimodular-forms title="Does adelic gluing extend to a spectrum for non-unimodular forms?"}

For a finite projective $R$-module $L$ with symmetric pairing, suppose $b^\sharp\colon L\to L^\vee$ becomes invertible over $K$. At each finite place $v$, the cokernel of $b_v^\sharp$ identifies with $L_v^\#/L_v$. On this finite module the extended form induces the linking pairing $(\bar x,\bar y)\mapsto b(x,y)\bmod R_v$ with values in $K_v/R_v$. Which category of forms and which relations retain these cokernels and the gluings of @qst:lattice-scissors-squares under extension of scalars? If $E$ denotes the spectrum obtained from such a construction, applying $E$ to the ring square of @cons:adelic-gluing-genus gives a commutative square of spectra

\begin{tikzcd}
E(R) \arrow[r] \arrow[d] & E(\widehat R) \arrow[d] \\
E(K) \arrow[r] & E(\mathbb A_{K,f})
\end{tikzcd}

Under which hypotheses is this square a pullback in spectra? Does the integral term retain the distinction between individual global classes in @cons:adelic-gluing-genus after group completion? How could one recover the automorphism groups or their contributions to the mass? The ordinary gluing construction gives both a class set and a stabilizer at each class against which to test the proposed spectrum.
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
\operatorname{im}\!\qty{
L\tensor_\bZ L
\xrightarrow{\ (x,y)\mapsto\beta_L(x,y)/m+\bZ\ }
\bQ/\bZ
},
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
Then there is a short exact (@def:exact-complex) sequence in $\mathbf{BilMod}_{\bZ}$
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

The forgetful functor gives
$$
U\qty{\ker_{\mathbf{BilMod}_{\bZ}}(F_m)}
\isoto
L/mL,
$$
and the induced pairing is $\kappa_m$ with value submodule $W_m(L)$.
Hence
$$
\ker_{\mathbf{BilMod}_{\bZ}}(F_m)
\isoto
K_m(L),
$$
which gives the displayed short exact sequence (@def:exact-complex).
If $L$ is unimodular, then $A_L=0$, so the exact sequence gives $A_{L(m)}\isoto K_m(L)$.
:::

::: {.definition #def:simultaneous-discriminant-spinor-kernel title="Simultaneous discriminant and spinor kernel" defines="simultaneous discriminant and spinor kernel; $\widetilde\Orth^+(L)$"}
Let $\Orth^+(L)\injects\Orth(L)$ be the spinor kernel of @def:lattice-spinor-kernels. Define $\widetilde\Orth^+(L)$ by the pullback (@def:pullback-square)

\begin{tikzcd}
\widetilde\Orth^+(L) \arrow[r] \arrow[d] & \widetilde\Orth(L) \arrow[d] \\
\Orth^+(L) \arrow[r] & \Orth(L).
\end{tikzcd}

:::
