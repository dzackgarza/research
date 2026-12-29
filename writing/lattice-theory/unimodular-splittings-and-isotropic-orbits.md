# Unimodular splittings and orbits of primitive isotropic sublattices {#sec-unimodular-splittings-isotropic-orbits}

## Splitting of unimodular sublattices

::: {.definition #def:lattice-split title="Orthogonal splitting" defines="orthogonal splitting; splits; Split; split-2|split"}

Let $\iota_S:S\hookrightarrow L$ and $\iota_T:T\hookrightarrow L$ be embeddings of bilinear @{term:def:lattice/lattices}. They give an $R$-linear map
$$
j:S\oplus T\longrightarrow L,\qquad (s,t)\longmapsto\iota_S(s)+\iota_T(t).
$$
They give an @{term:def:lattice-split} when this map is an isometry $S\perp T\simeq L$. Equivalently, $j$ is an @{term:def:isomorphism-of-objects/isomorphism} of modules and both mixed pairings $\beta_L(\iota_S S,\iota_T T)$ and $\beta_L(\iota_T T,\iota_S S)$ vanish.
:::

::: {.proposition #prop:unimodular-splits title="Unimodular sublattices and their two orthogonal complements"}

Let $R$ be a Dedekind [domain]{.other-sense} and $\iota:S\hookrightarrow L$ an isometric embedding of $R$-lattices with $S$ unimodular. With the two @{term:def:pairing-adjoints/adjoints} and restriction maps of @def:polarization and @def:orthogonal-complement, put
$$
r_{\mathrm L}=(\beta_S^\sharp)^{-1}\lambda_\iota^{\mathrm L},
\qquad
r_{\mathrm R}=({}^\sharp\beta_S)^{-1}\lambda_\iota^{\mathrm R}.
$$
Both are retractions of $\iota$. Their @{term:def:kernel-cokernel/kernels} are respectively ${}^{\perp_{\beta_L}}S$ and $S^{\perp_{\beta_L}}$, and each gives a direct-sum decomposition of the underlying module of $L$. In particular $\iota$ is @{term:def:saturation/primitive}.

The following conditions are equivalent:
$$
r_{\mathrm L}=r_{\mathrm R}
\quad\Longleftrightarrow\quad
{}^{\perp_{\beta_L}}S=S^{\perp_{\beta_L}}
\quad\Longleftrightarrow\quad
S\perp{}^{\perp_{\beta_L}}S\xrightarrow{\ \iota+\mathrm{incl}\ }L
\text{ is an isometry}.
$$
They hold whenever $\beta_L$ is @{term:def:form-axioms/symmetric}. If $L$ is @{term:def:polarization/nondegenerate}, the restricted forms on both @{term:def:kernel-cokernel/kernels} are @{term:def:polarization/nondegenerate}. If $L$ is unimodular, both @{term:def:kernel-cokernel/kernels} are unimodular, including in the nonsymmetric case.
:::

::: {.proof}
The two @{term:def:pairing-adjoints/adjoints} of the finite @{term:def:projective-module/projective} unimodular module $S$ are @{term:def:isomorphism-of-objects/isomorphisms}: locally they are [represented]{.other-sense} by an @{term:def:equivalence-of-categories/invertible} matrix and its transpose. Preservation of the restricted form gives
$r_{\mathrm L}\iota=r_{\mathrm R}\iota=\mathrm{id}_S$.
Their @{term:def:kernel-cokernel/kernels} are the stated annihilators by definition, so each sequence
$$
0\longrightarrow\ker r_\bullet\longrightarrow L
\xrightarrow{r_\bullet}S\longrightarrow0
$$
@{term:def:lattice-split/splits} by $\iota$. The @{term:def:kernel-cokernel/kernels} are finite @{term:def:projective-module/projective}; hence $L/\iota S$ is @{term:def:torsion-free-module/torsion-free}.

Two retractions with this common section are equal exactly when their @{term:def:kernel-cokernel/kernels} agree. If they agree, both mixed pairings between $\iota S$ and their common @{term:def:kernel-cokernel} vanish, so the module decomposition is @{term:def:orthogonal-complement/orthogonal}. Conversely, an @{term:def:orthogonal-sum/orthogonal} decomposition with the left @{term:def:kernel-cokernel} makes every vector of that @{term:def:kernel-cokernel} right-orthogonal too. If $x=\iota s+k$ is right-orthogonal, with $k$ in the left @{term:def:kernel-cokernel}, then $\beta_S(S,s)=0$ and unimodularity gives $s=0$. Thus the two @{term:def:kernel-cokernel/kernels} agree. Symmetry identifies the two @{term:def:pairing-adjoints/adjoints} and restriction maps, proving that special case.

Locally on $\operatorname{Spec}R$, the module decomposition by the left @{term:def:kernel-cokernel} writes the Gram matrix as
$$
\begin{pmatrix}A&B\\0&C\end{pmatrix},
$$
where $A$ is @{term:def:equivalence-of-categories/invertible} over $R$. Its determinant is $\det A\det C$. Nondegeneracy over the fraction field, or unimodularity over $R$, therefore passes from $L$ to the restricted form $C$. The right @{term:def:kernel-cokernel} gives the transposed block pattern and the same conclusion.
:::

::: {.example #ex:nonsymmetric-unimodular-splitting title="Unimodularity does not force a two-sided splitting"}
Take $R=\ZZ$, $L=\ZZ^2$ with Gram matrix
$$
\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad S=\ZZ e_1.
$$
Both $L$ and $S$ are unimodular. Here $r_{\mathrm L}(a,b)=a$ and $r_{\mathrm R}(a,b)=a+b$, so the two complements are $\ZZ e_2$ and $\ZZ(e_2-e_1)$. Since $\beta_L(e_1,e_2)=1$, the module splitting by the left complement is not @{term:def:orthogonal-complement/orthogonal}.
:::

::: {.lemma #lem:unimodular-divisibility title="Divisibility of isotropic vectors in unimodular lattices"}

Let $L$ be a @{term:def:polarization/nondegenerate} unimodular $\ZZ$-lattice and let $v\in L$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vector.
Then there exists $w\in L$ with $\beta_L(v, w) = 1$.
In particular $\divisibility_L(v) = 1$ for every @{term:def:saturation/primitive-vector} $v\in L$.
:::

::: {.proof}

The @{term:def:isomorphism-of-objects/isomorphism} $\beta_L^\sharp:L\simeq L^\vee$ sends the @{term:def:saturation/primitive-vector} $v$ to a @{term:def:saturation/primitive} integral functional. In a $\ZZ$-basis, primitivity of a functional means that its coefficients have greatest common divisor one, equivalently that its @{term:def:codomain-of-a-map/image} is $\ZZ$. Therefore some $w\in L$ satisfies $\beta_L(v,w)=1$, and $\beta_L(v,L)=\ZZ$. This argument uses no symmetry and does not require $v$ to be @{term:def:isotropic-subspace/isotropic}.
:::

Assume henceforth that the integral @{term:def:lattice/lattices} have @{term:def:form-axioms/symmetric} pairing.

::: {.corollary #cor:hyperbolic-splitting title="Hyperbolic splitting of unimodular lattices"}

Let $L$ be a @{term:def:polarization/nondegenerate} @{term:def:unimodular/unimodular-lattice} containing a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vector.
Then $L$ @{term:def:lattice-split/splits} (@def:hyperbolic-plane) off a rank-$2$ unimodular @{term:def:hyperbolic-plane}:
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

Let $e\in L$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector}.
By @lem:unimodular-divisibility choose $w\in L$ with $\beta_L(e, w) = 1$, and set $k\definedas w^2$.
The sublattice $P\definedas\generators{e, w}$ has Gram matrix $\begin{bmatrix}0 & 1\\ 1 & k\end{bmatrix}$ of determinant $-1$, hence $P$ is a rank-$2$ unimodular sublattice, and it is @{term:def:saturation/primitive} since a unimodular sublattice is @{term:def:saturation/saturated} by the primitive-sublattice characterization (@prop:primitive-characterization).
The isometry type of $P$ is governed by the parity of $k = w^2$: the Gram matrix $\begin{bmatrix}0 & 1\\ 1 & k\end{bmatrix}$ gives $P\cong U$ when $k$ is [even]{.other-sense} and $P\cong\latI_{1, 1}$ (the [odd]{.other-sense} rank-$2$ unimodular @{term:not:reflection-groups-sign-convention}) when $k$ is [odd]{.other-sense}.
We adjust $w$ within its coset to realize the parity dictated by $L$; note that adding to $w$ any vector of $\generators{e}^{\perp L}$ @{term:def:form-categories/preserves} $\beta_L(e, w) = 1$.

If $L$ is @{term:def:even-bilinear-form/even} then $k = w^2$ is [even]{.other-sense}; replacing $w$ by $w - \tfrac{k}{2}e$ (and $e\in\generators{e}^{\perp L}$ since $e^2 = 0$) leaves $\beta_L(e, w) = 1$ unchanged and makes $w^2 = 0$, so $P\cong U$.

If $L$ is @{term:def:odd-lattice/odd} we arrange $w^2$ to be [odd]{.other-sense}, so that $P\cong\latI_{1, 1}$.
Every $x\in L$ satisfies $x - \beta_L(e, x)\,w\in\generators{e}^{\perp L}$, so $L = \generators{e}^{\perp L} + \ZZ w$.
Were $\generators{e}^{\perp L}$ to consist entirely of even-norm (@not:lattice-basic-invariants) vectors and $w^2$ [even]{.other-sense}, every $x = y + mw$ ($y\in\generators{e}^{\perp L}$) would have $x^2 = y^2 + 2m\,\beta_L(y, w) + m^2 w^2$ [even]{.other-sense}, forcing $L$ @{term:def:even-lattice/even} --- contrary to hypothesis.
Hence either $w^2$ is already [odd]{.other-sense}, or $\generators{e}^{\perp L}$ contains a vector $u$ of [odd]{.other-sense} @{term:not:lattice-basic-invariants}; in the latter case replace $w$ by $w + u$, which @{term:def:form-categories/preserves} $\beta_L(e, w) = 1$ and gives $(w + u)^2 = w^2 + 2\beta_L(w, u) + u^2$ [odd]{.other-sense}.
Either way $k = w^2$ is [odd]{.other-sense} and $P\cong\latI_{1, 1}$.

Since $P$ is unimodular, @prop:unimodular-splits gives $L\cong P\oplus P^{\perp L}$.
:::

## Maximal and split maximal lattices

::: {.definition #def:maximal-lattice title="Maximal lattices" defines="maximal lattice; maximal overlattice; maximal"}

An @{term:def:even-lattice/even} @{term:def:lattice/lattice} $L'$ is @{term:def:maximal-lattice/maximal} if $A_{L',q}$ has no nonzero @{term:def:isotropic-subspace/isotropic} quadratic @{term:def:subobject-relation}
$(H,0)\injects A_{L',q}$.
A @{term:def:maximal-lattice/maximal-overlattice} (@def:overlattice) of $L$ is an @{term:def:even-lattice/even} @{term:def:overlattice} @{term:def:cells/morphism}
$\iota\colon L\injects L'$ whose @{term:def:codomain-of-a-map/target} is [maximal]{.other-sense}.
:::

::: {.lemma #lem:maximal-overlattice-exists title="Existence of maximal overlattices"}

Every @{term:def:even-lattice/even} @{term:def:lattice/lattice} admits a @{term:def:maximal-lattice/maximal} @{term:def:overlattice}.
A @{term:def:unimodular/unimodular-lattice} is [maximal]{.other-sense}.
:::

::: {.proof}

By @thm:nikulin-gluing,
$$
\operatorname{Over}^{\mathrm{ev}}(L)
\isoto
\operatorname{IsoSub}(A_{L,q})
$$
as @{term:def:preorder-category/posets}, with @{term:def:overlattice/overlattices} ordered by @{term:def:cells/morphisms} over $L$ and @{term:def:isotropic-subspace/isotropic} quadratic @{term:def:subobject-relation/subobjects} ordered by factorization.
The discriminant module $A_L^\sharp$ has finite @{term:def:module-of-finite-length/length}, so $\operatorname{IsoSub}(A_{L,q})$ is a finite @{term:def:preorder-category/poset} and has a [maximal]{.other-sense} element.
Its corresponding @{term:def:even-lattice/even} @{term:def:overlattice} admits no proper @{term:def:even-lattice/even} @{term:def:overlattice}, hence is [maximal]{.other-sense}.
For a @{term:def:unimodular/unimodular-lattice} $A_{L,q}=0$, so the zero @{term:def:subobject-relation} is [maximal]{.other-sense}.
:::

::: {.definition #def:split-maximal title="Maximal lattices with two hyperbolic summands" defines="split maximal; u-oplus2-decomposable|$U^{\oplus2}$-decomposable"}

A @{term:def:maximal-lattice/maximal} @{term:def:lattice/lattice} $L'$ of @{term:def:signature} $(2,n)$ is @{term:def:split-maximal/u-oplus2-decomposable} if
$U^{\oplus2}\oplus L_0\isoto L'$ for some @{term:def:lattice/lattice} $L_0$.
Dawes uses the term @{term:def:split-maximal} for this decomposition hypothesis [@Daw22 §3.1].
:::

::: {.theorem #thm:maximal-splits-for-large-n title="Maximal lattices of signature $(2,n)$ are $U^{\oplus2}$-decomposable for $n\geq5$"}

Every @{term:def:maximal-lattice/maximal} @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$ with $n\geq5$ is $U^{\oplus2}$-decomposable.
:::

::: {.proof}

This is the decomposition result recorded in [@Daw22 §3.1], where it is attributed to
Attwell-Duval; for smaller $n$, see also [@Nik80 Cor. 1.13.5].
:::

::: {.theorem #thm:split-maximal-isotropic-transitivity title="Isotropic transitivity for an even maximal $U^{\oplus2}$-decomposable lattice"}

Let $L'$ be an @{term:def:even-lattice/even} (@def:form-axioms) @{term:def:maximal-lattice/maximal} $U^{\oplus2}$-decomposable @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$.

1. For any $x,y\in L'^{\mathrm{prim}}[0]$ there exists
   $\tau(x,y)\in\Orth^+(L')$ with $\tau(x,y)x=y$; hence $\Orth^+(L')$ acts
   transitively on $L'^{\mathrm{prim}}[0]$.

2. Two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} (@def:orthogonal-complement) embeddings
   $\iota_i\colon E_i\injects L'$ lie in the same $\Orth^+(L')$-orbit if and only if
   $E_1^{\perp L'}/E_1\cong E_2^{\perp L'}/E_2$.
:::

::: {.proof}

Both statements are in [@Daw22 §3.1]: Algorithm 3.3 constructs $\tau(x,y)$ from the
two displayed @{term:def:hyperbolic-plane/hyperbolic} summands, and the Attwell-Duval criterion gives the second
@{term:def:group-orbit/orbit} statement.
:::

## Primitive isotropic sublattices of odd unimodular lattices

::: {.definition #def:characteristic-vector title="Characteristic vectors" defines="characteristic vector; characteristic; characteristic vectors"}

A vector $c$ of a @{term:def:unimodular/unimodular-lattice} $L$ is @{term:def:characteristic-vector/characteristic} if $c\cdot x\equiv x^2\pmod 2$ for every
$x\in L$.
:::

::: {.lemma #lem:characteristic-vectors-of-Ipq title="Characteristic vectors of $\latI_{p,q}$"}

Every @{term:def:characteristic-vector} of $\latI_{p,q}$ has square $\equiv p-q\pmod 8$. Hence, if
$p-q\not\equiv0\pmod 8$, no @{term:def:isotropic-subspace/isotropic} vector of $\latI_{p,q}$ is @{term:def:characteristic-of-field/characteristic}.
:::

::: {.proof}

Let $e_1,\dots,e_{p+q}$ be the standard @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module}, with $e_i^2=1$ for $i\leq p$ and $e_i^2=-1$ for
$i>p$, and let $c=\sum_ic_ie_i$ be @{term:def:characteristic-of-field/characteristic}. For $x=e_i$ the condition reads $\pm c_i\equiv\pm1\pmod 2$,
so every $c_i$ is [odd]{.other-sense} and $c_i^2\equiv1\pmod 8$. Hence
$c^2=\sum_{i\leq p}c_i^2-\sum_{i>p}c_i^2\equiv p-q\pmod 8$; this is the case $L=\latI_{p,q}$ of van der
Blij's congruence $c^2\equiv\sigma(L)\pmod 8$ [@Nik80, §1.9]. An @{term:def:isotropic-subspace/isotropic-vector} has square $0$, so it is
not @{term:def:characteristic-of-field/characteristic} when $p-q\not\equiv0\pmod 8$.
:::

::: {.proposition #prop:odd-unimodular-rank-one-transitivity title="The odd lattice $B = \latI_{2,9}$: primitive isotropic vectors, full orthogonal group"}

$\Orth(\latI_{2,9})$ acts transitively on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vectors of $\latI_{2,9}$.
:::

::: {.proof}

James' integral Witt theorem [@Jam68, Theorem, p. 303]: for $L$ unimodular, an isometry between @{term:def:saturation/primitive-sublattices} $J$, $K$ with $r(L)-\abs{\fs(L)}\geq2(r(J)+1)$ extends to an isometry of $L$ if and only
if it carries @{term:def:characteristic-vector/characteristic-vectors} to @{term:def:characteristic-vector/characteristic-vectors}. For $B=\latI_{2,9}$ one has
$r-\abs{\fs}=11-7=4=2(1+1)$, so the inequality holds for a @{term:def:saturation/primitive} rank-one $J$ with equality, and
it is the only hypothesis besides the @{term:def:characteristic-of-field/characteristic} clause. Given two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} $v$,
$w$, the isometry $\langle v\rangle\to\langle w\rangle$, $v\mapsto w$, therefore extends provided
neither line is @{term:def:characteristic-of-field/characteristic}. Neither is, by @lem:characteristic-vectors-of-Ipq, since
$2-9=-7\not\equiv0\pmod 8$; so the clause is vacuous and the isometry extends.
:::

::: {.example #ex:I22-two-isotropic-orbits title="Two orbits of primitive isotropic vectors of $\latI_{2,2}$"}

The @{term:def:lattice/lattice} $\latI_{2,2}$ has $r-\abs{\fs}=4-0=4$, and $2-2\equiv0\pmod 8$. The vectors $c=(1,1,1,1)$ and
$v=(1,0,1,0)$ are @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic}. The vector $c$ is @{term:def:characteristic-vector/characteristic}, since
$c\cdot x=x_1+x_2-x_3-x_4\equiv x^2\pmod 2$ for every $x$; the vector $v$ is not, since $v\cdot e_2=0$
and $e_2^2=1$. An isometry @{term:def:group-orbit/preserves} the [characteristic]{.other-sense} condition, so no isometry carries $c$ to $v$, and
$\Orth(\latI_{2,2})$ is not transitive on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}.
:::

::: {.theorem #thm:stable-roots-of-doubled-unimodular-summand title="Root stabilizers and stable transitivity in $U\perp E(2)$"}

Let $E$ be @{term:def:even-lattice/even} unimodular of @{term:def:signature} $(p,q)$ with $q>0$, and let $L=U\perp E(2)$. Write $\widetilde\Orth$ for the @{term:def:kernel-cokernel} of the @{term:def:discriminant-rep/quadratic-discriminant-representation}. For every $r\in L$ with $r^2=-2$, put $N_r=r^{\perp L}$. Then
$$
\begin{gathered}
N_r\cong\langle2\rangle\perp E(2)\cong I_{p+1,q}(2),\\
\Stab_{\Orth(L)}(r)\xrightarrow[\sim]{\ \mathrm{res}\ }\Orth(N_r),\qquad
\Stab_{\widetilde\Orth(L)}(r)\xrightarrow[\sim]{\ \mathrm{res}\ }\widetilde\Orth(N_r).
\end{gathered}
$$
The @{term:def:group/group} $\widetilde\Orth(L)$ is transitive on the vectors of square $-2$.

:::

::: {.proof}

Give $L_\QQ$ half its form, and write $e,f$ for the @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} of $U$. In the rescaled space put
$$
B=\ZZ(e+f)\perp\ZZ(e-f)\perp E\cong I_{1,1}\perp E.
$$
This is the @{term:def:odd-lattice/odd} unimodular realization of [@All99, Lemma 1, manuscript p. 2]. In fact the @{term:def:even-lattice/even} sublattice of $B$ is $B_{\mathrm{ev}}=2\ZZ e+2\ZZ f+E$, whose @{term:def:metric-dual/dual} for the half-form is $L$. In the other direction the @{term:def:metric-dual/dual} of $L$ for this half-form is $B_{\mathrm{ev}}$; its three index-two unimodular extensions are $B$ and the two @{term:def:even-lattice/even} extensions obtained by adjoining $e$ or $f$. The three exhaust the possibilities because $B_{\mathrm{ev}}^\vee/B_{\mathrm{ev}}\cong(\ZZ/2)^2$. Thus $B$ is intrinsic, and $\Orth(B)=\Orth(L)$ in the common rational space.

Writing a root as $r=ae+bf+y$ gives $2ab+2y^2_E=-2$. Since $E$ is @{term:def:even-lattice/even}, $a,b$ are [odd]{.other-sense}, so $r\in B$ and its half-norm is $-1$. Conversely every vector of half-norm $-1$ in $B$ lies in $L$ and is a root. Each @{term:def:lattice-split/splits} off a unimodular summand of $B$, leaving an odd-rank @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(p+1,q)$. It is @{term:def:odd-lattice/odd}, since an @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} has [even]{.other-sense} @{term:def:rank-of-free-module/rank}, and @{term:def:definiteness/indefinite} by hypothesis. By the @{term:def:definiteness/indefinite} unimodular classification [@Ser73, Ch. V, Thm. 6; @MH73, Ch. II, Thm. 5.3] all these complements are isometric. Pairing an isometry of complements with the isometry of the distinguished negative unit vectors gives a transporter in $\Orth(B)=\Orth(L)$. This is Allcock's argument for Corollary 3 (loc. cit., p. 2), applied to the stated general @{term:def:signature}.

It suffices therefore to compute the root @{term:def:group-orbit/stabilizer} at $r_0=e-f$. Its perpendicular in $L$ is $N=\ZZ h\perp E(2)$, where $h=e+f$, $h^2=2$. The @{term:def:even-lattice} $L$ is obtained from $\ZZ r_0\perp N$ by adjoining $(h+r_0)/2=e$, so the gluing subgroup of the discriminant form is generated by $([r_0/2],k)$ with $k=[h/2]\in A_N$. Write $b_N$ for the @{term:def:discbil}, valued in $\QQ/\ZZ$, and $q_N$ for the quadratic form, valued in $\QQ/2\ZZ$. The class $k$ is intrinsic:
$$
b_N(x,k)=q_N(x)\pmod{\ZZ}\quad (x\in A_N).
$$
Indeed $A_N=\langle k\rangle\perp A_{E(2)}$, $b_N(k,k)=q_N(k)=1/2$ modulo $\ZZ$, and $q_{E(2)}$ takes integral values by evenness and unimodularity of $E$. Nondegeneracy makes $k$ unique. Therefore every isometry of $N$ fixes $k$ on the @{term:def:metric-dual/discriminant-group}, and the gluing criterion [@Nik80, Prop. 1.4.1, Cor. 1.5.2] extends it, with the identity on $r_0$, uniquely to $L$. This gives the first restriction @{term:def:isomorphism-of-objects/isomorphism}.

The @{term:def:isotropic-subspace/isotropic} gluing subgroup has perpendicular quotient canonically isometric to $k^\perp=A_{E(2)}$ in $A_N$: each class of the perpendicular modulo the gluing subgroup has a unique representative of the form $(0,x)$ with $x\in k^\perp$. Thus its discriminant action is precisely the restriction of the action on $A_N$ to $k^\perp$. Every isometry of $A_N$ fixes $k$, so restriction induces $\Orth(A_N)\cong\Orth(A_L)$, with inverse extension by the identity on $\langle k\rangle$. Since $N$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary, Nikulin's Theorem 3.6.3 [@Nik80, printed pp. 144--145] gives surjectivity of $\Orth(N)\to\Orth(A_N)$. Consequently the root @{term:def:group-orbit/stabilizer} surjects onto $\Orth(A_L)$, and its @{term:def:discriminant-rep/discriminant-kernel} is exactly the @{term:def:codomain-of-a-map/inverse-image} of $\widetilde\Orth(N)$ under restriction. Given a transporter $g$ with $gr_0=r$, choose $h_0\in\Stab_{\Orth(L)}(r_0)$ of the same discriminant action; then $gh_0^{-1}\in\widetilde\Orth(L)$ sends $r_0$ to $r$. Conjugating the two @{term:def:group-orbit/stabilizer} @{term:def:isomorphism-of-objects/isomorphisms} by a transporter gives the result at every root.

:::

::: {.lemma #lem:odd-unimodular-isotropic-splitting title="Splitting an odd unimodular lattice at a primitive isotropic line"}

Let $L$ be an @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(p,q)$ and let $l$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of $L$.
Then $L=P\perp M$ with $l\subset P\cong\latI_{1,1}$ and $M$ unimodular of @{term:def:signature} $(p-1,q-1)$, and
$l^{\perp L}=l\perp M$, so $l^{\perp L}/l\cong M$. Moreover:

1. if $L=\latI_{2,9}$, then $M\cong\latI_{1,8}$;
2. if $L=\latI_{1,8}$, then $M\cong\latI_{0,7}$.
:::

::: {.proof}

By @cor:hyperbolic-splitting, $L$ being @{term:def:odd-lattice/odd}, $L=P\perp M$ with $l\subset P\cong\latI_{1,1}$, and $M$ is
unimodular of @{term:def:signature} $(p-1,q-1)$ because $P$ is unimodular of @{term:def:signature} $(1,1)$. Let $e,f$ be an
@{term:def:orthogonal-complement/orthogonal} @{term:def:based-module} of $P$ with $e^2=1$, $f^2=-1$. The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $P$ are $\pm(e\pm f)$,
so after replacing $f$ by $-f$ one has $l=\ZZ(e+f)$. An element $ae+bf+m$ with $m\in M$ is @{term:def:orthogonal-complement/orthogonal} to
$l$ exactly when $a=b$, so $l^{\perp L}=l\perp M$.

(1) An @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} has @{term:def:signature} $\equiv0\pmod 8$, and $1-8\not\equiv0\pmod 8$, so $M$ is @{term:def:odd-lattice/odd}
and @{term:def:definiteness/indefinite} of @{term:def:signature} $(1,8)$, and $M\cong\latI_{1,8}$ by @thm:indefinite-unimodular-classification.

(2) An @{term:def:even-lattice/even} unimodular @{term:def:definiteness/definite} @{term:def:lattice/lattice} has @{term:def:rank-of-free-module/rank} divisible by $8$, so $M$, of @{term:def:rank-of-free-module/rank} $7$, is @{term:def:odd-lattice/odd}. The @{term:def:odd-lattice/odd}
@{term:def:definiteness/definite} @{term:def:unimodular/unimodular-lattice} of @{term:def:rank-of-free-module/rank} $7$ is unique by @thm:definite-unimodular-class-numbers and the first
row of @tbl-unimodular-definite-class-numbers, for the negative-definite sign by the @{term:def:sign-twist-equivalence/sign-twist} that theorem
records. So $M\cong\latI_{0,7}$.
:::

::: {.lemma #lem:odd-rank-scaled-unimodular-line-transitivity title="Primitive isotropic lines of odd-rank scaled unimodular lattices"}

Let $B$ be a @{term:def:polarization/nondegenerate} integral @{term:def:unimodular/unimodular-lattice} of [odd]{.other-sense} @{term:def:rank-of-free-module/rank} and @{term:def:signature} $(p,q)$, with $p,q\geq2$, and let $L=B(d)$ for a positive integer $d$. Then $\Orth(L)$ is transitive on its @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}, hence on its @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines. In particular the set of $\Orth(L)$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines has exactly one element.

:::

::: {.proof}

The form of $B$ is @{term:def:odd-lattice/odd} because an @{term:def:even-lattice/even} unimodular integral @{term:def:lattice/lattice} has [even]{.other-sense} @{term:def:rank-of-free-module/rank} (its reduction modulo $2$ is @{term:def:polarization/nondegenerate} @{term:def:alternating-form/alternating}). By the @{term:def:definiteness/indefinite} unimodular classification, $B\cong\latI_{p,q}$ [@PS24, Theorem 2.3.1, p. 62]. In particular $B$ has a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector}, the sum of a positive and a negative unit vector. In that diagonal model every @{term:def:characteristic-vector} has all coordinates [odd]{.other-sense}, and its square is congruent to $p-q$ modulo $8$ by @lem:characteristic-vectors-of-Ipq. Since the @{term:def:rank-of-free-module/rank} is [odd]{.other-sense}, $p-q$ is [odd]{.other-sense}; no @{term:def:isotropic-subspace/isotropic-vector} is @{term:def:characteristic-of-field/characteristic}.

For an arbitrary @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$, choose $w$ with $(v,w)=1$ using unimodularity. If $w^2$ is [odd]{.other-sense}, there is an element $z\in v^\perp$ of [odd]{.other-sense} square: otherwise, writing every $x\in B$ as $(v,x)w+z_x$ with $z_x\in v^\perp$ gives $x^2\equiv (v,x)\pmod 2$ and makes $v$ @{term:def:characteristic-of-field/characteristic}. Replace $w$ by $w+z$ in this case, so in either case $w$ has [even]{.other-sense} square and $(v,w)=1$. Then $f=w-(w^2/2)v$ satisfies $f^2=0$, $(v,f)=1$. The span $\ZZ v+\ZZ f$ is unimodular, hence @{term:def:lattice-split/splits} off orthogonally. Its complement is unimodular of @{term:def:signature} $(p-1,q-1)$, of [odd]{.other-sense} @{term:def:rank-of-free-module/rank}, hence @{term:def:odd-lattice/odd} and @{term:def:definiteness/indefinite}. Again the @{term:def:definiteness/indefinite} unimodular classification identifies the complement with $\latI_{p-1,q-1}$. For two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} choose these splittings; mapping the marked @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-bases} and any isometry between the two complements gives an integral isometry carrying the first vector to the second.

Scaling the form by $d$ does not change its integral @{term:def:lattice-isometries}, @{term:def:saturation/primitive-vectors}, or @{term:def:isotropic-subspace/isotropic-vectors}, so the result follows for $L$.

:::

::: {.proposition #prop:rank-nine-line-transitivity title="Primitive isotropic lines of $\latI_{1,8}$ and of its twist"}

Let $L$ be $\latI_{1,8}$ or its @{term:def:form-twist} $\latI_{1,8}(2)$, of @{term:def:rank-of-free-module/rank} $9$ and @{term:def:signature} $(1,8)$. Then $\Orth(L)$
and $\Orth^+(L)$ both act transitively on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $L$.
:::

::: {.proof}

Twisting by $2$ @{term:def:group-orbit/preserves} the module, the isometry @{term:def:group/group} as a subgroup of $\GL_9(\ZZ)$ and isotropy, so it
suffices to treat $L=\latI_{1,8}$.

Let $\ZZ v$ and $\ZZ v'$ be @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines. By @lem:odd-unimodular-isotropic-splitting(2),
$L=P\perp M=P'\perp M'$ with $v\in P$, $v'\in P'$, $P\cong P'\cong\latI_{1,1}$ and $M\cong M'\cong\latI_{0,7}$,
and $v=\pm(e+f)$, $v'=\pm(e'+f')$ in @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module/bases} of $P$ and $P'$ as there. The isometry $P\to P'$ with
$e\mapsto e'$, $f\mapsto f'$ and an isometry $M\to M'$ together give $g\in\Orth(L)$ with $g(\ZZ v)=\ZZ v'$.
So $\Orth(L)$ is transitive on lines.

By @lem:minus-identity-spinor-norm, $-\id_L\notin\Orth^+(L)$, since the @{term:def:maximal-positive-definite-subspace/positive-index} is $1$, and
$\Orth^+(L)$ has @{term:def:index} $2$ in $\Orth(L)$. Hence for $g$ carrying $\ZZ v$ to $\ZZ v'$, either $g$ or $-g$ lies
in $\Orth^+(L)$, and $-g$ also carries $\ZZ v$ to $\ZZ v'$. So $\Orth^+(L)$ is transitive on lines too.
:::

::: {.proposition #prop:rank-nine-vector-transitivity title="Primitive isotropic vectors of $\latI_{1,8}$ and of its twist"}

Let $L$ be $\latI_{1,8}$ or $\latI_{1,8}(2)$, of @{term:def:signature} $(1,8)$, and fix a component $C^+$ of the @{term:not:reflection-groups-sign-convention/positive-cone} $\theset{x\in L\otimes\bR\st x^2>0}$.
For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v\in L$ the sign of $\beta_\bR(v,e)$ is independent of the choice of $e\in C^+$, because $\beta_\bR(v,-)$ has no zero on $C^+$ --- a zero would put the @{term:def:isotropic-subspace/isotropic} $v$ in the @{term:def:definiteness/negative-definite} hyperplane $e^{\perp}$ --- and $C^+$ is connected; call that sign the side of $v$.
Then

1. $\Orth(L)$ acts transitively on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $L$;

2. $\Orth^+(L)$ has exactly two @{term:def:group-orbit/orbits} on them, the vectors of side $+1$ and the vectors of side $-1$; $-\id_L$ lies in $\Orth(L)\setminus\Orth^+(L)$ and exchanges the two;

3. every $g\in\Orth(L)$ carrying a vector of side $+1$ to a vector of side $+1$ lies in $\Orth^+(L)$.

:::

::: {.proof}

Twisting by $2$ @{term:def:group-orbit/preserves} the module, the isometry @{term:def:group/group} as a subgroup of $\GL_9(\bZ)$ and isotropy, as in @prop:rank-nine-line-transitivity, so it suffices to treat $L=\latI_{1,8}$.

(1) By @prop:rank-nine-line-transitivity there is $g\in\Orth(L)$ with $g(\bZ v)=\bZ v'$, that is $g(v)=\pm v'$; composing with $-\id_L$, which lies in $\Orth(L)$, gives the sign.

(2) By @lem:minus-identity-spinor-norm, $\spinornorm_\bR(-\id_L)=[(-1)^1]=-1$ because the @{term:def:maximal-positive-definite-subspace/positive-index} is $1$, so $-\id_L\notin\Orth^+(L)$ and $\Orth(L)=\Orth^+(L)\cup(-\id_L)\Orth^+(L)$.
Hence $\Orth(L)\cdot v=\Orth^+(L)\cdot v\cup\Orth^+(L)\cdot(-v)$, and by (1) there are at most two $\Orth^+(L)$-orbits.
There are at least two: $\Orth^+(L)$ @{term:def:group-orbit/preserves} each component of $C^+$ by @prop:spinor-plus-cone-components, so for $g\in\Orth^+(L)$ and $e\in C^+$ one has $ge\in C^+$ and
$$
\operatorname{sign}\beta_\bR(gv,e)=\operatorname{sign}\beta_\bR(v,g^{-1}e)=\operatorname{sign}\beta_\bR(v,e),
$$
the middle step by invariance of $\beta_\bR$ and the last by $g^{-1}e\in C^+$; so the side is constant on an $\Orth^+(L)$-orbit, while $\operatorname{side}(-v)=-\operatorname{side}(v)$.
So the two @{term:def:group-orbit/orbits} are the two sides.

(3) Let $g\in\Orth(L)$ with $\operatorname{side}(gv)=\operatorname{side}(v)$. If $g$ exchanged the components of $C(L)$ then $ge\in-C^+$ for $e\in C^+$, and $\beta_\bR(gv,ge)=\beta_\bR(v,e)$ together with $\operatorname{sign}\beta_\bR(gv,-C^+)=-\operatorname{side}(gv)$ would give $-\operatorname{side}(gv)=\operatorname{side}(v)$, contradicting the hypothesis. So $g$ @{term:def:group-orbit/preserves} the components, that is $g\in\Orth^+(L)$ by @prop:spinor-plus-cone-components.
:::

::: {.lemma #lem:split-isometry-spinor-norm title="Spinor norm of an isometry fixing a summand"}

Let $B=P\perp M$ be an @{term:def:lattice-split} of a @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice} and let $\varphi\in\Orth(M)$. Then
$\spinornorm_\bR(\id_P\perp\varphi)=\spinornorm_\bR(\varphi)$, so $\id_P\perp\varphi\in\Orth^+(B)$ exactly
when $\varphi\in\Orth^+(M)$.
:::

::: {.proof}

By the Cartan--Dieudonné theorem write $\varphi\otimes\bR=s_{u_1}\cdots s_{u_k}$ with anisotropic
$u_i\in M\otimes\bR$. Each @{term:def:reflection-in-a-vector/reflection} $s_{u_i}$ of $B\otimes\bR$ fixes $P\otimes\bR$ pointwise and restricts
to the @{term:def:reflection-in-a-vector/reflection} $s_{u_i}$ of $M\otimes\bR$, so $\id_P\perp\varphi=s_{u_1}\cdots s_{u_k}$ in
$\Orth(B\otimes\bR)$, and the two spinor @{term:def:spinor-norm/norms} agree by @def:spinor-norm. The @{term:def:group/group} $\Orth^+$ is the @{term:def:kernel-cokernel}
of the real spinor @{term:def:spinor-norm/norm}.
:::

::: {.lemma #lem:I29-plus-line-transitivity title="$\Orth^+(\latI_{2,9})$ on primitive isotropic lines and vectors"}

$\Orth^+(\latI_{2,9})$ acts transitively on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $\latI_{2,9}$.
:::

::: {.proof}

Let $B=\latI_{2,9}$ and let $l,l'$ be @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines. By
@lem:odd-unimodular-isotropic-splitting(1), $B=P\perp M=P'\perp M'$ with $l=\ZZ(e+f)\subset P$,
$l'=\ZZ(e'+f')\subset P'$ and $M\cong M'\cong\latI_{1,8}$. The isometry $\psi\colon P\to P'$ with
$e\mapsto e'$, $f\mapsto f'$ and an isometry $\vartheta\colon M\to M'$ give $g=\psi\perp\vartheta\in\Orth(B)$
with $g(l)=l'$. Put $\sigma'=\id_{P'}\perp(-\id_{M'})$. It fixes $l'$, and $\sigma'\notin\Orth^+(B)$ by
@lem:split-isometry-spinor-norm, since $-\id_{M'}\notin\Orth^+(M')$ by @lem:minus-identity-spinor-norm.
As $\Orth^+(B)$ has @{term:def:index} $2$ in $\Orth(B)$, one of $g$ and $\sigma'g$ lies in $\Orth^+(B)$ and carries $l$
to $l'$.

For @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} $v,v'$, an element $g\in\Orth^+(B)$ with $g(\ZZ v)=\ZZ v'$ has $g(v)=\pm v'$,
and $-\id_B\in\Orth^+(B)$ by @lem:minus-identity-spinor-norm, since the @{term:def:maximal-positive-definite-subspace/positive-index} is $2$.
:::

::: {.theorem #thm:plane-transitivity-tco title="Primitive isotropic planes of $T_\Co$"}

$\Orth^+(T_\Co)$ acts transitively on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes of $T_\Co$.
:::

::: {.proof}

By @prop:tco-as-twist $T_\Co=B(2)$ with $B=\latI_{2,9}$. Twisting by $2$ @{term:def:group-orbit/preserves} the module, isometries,
orthogonality and isotropy, so $\Orth^+(T_\Co)=\Orth^+(B)$ as subgroups of $\GL(B)$, and the @{term:def:saturation/primitive}
@{term:def:isotropic-subspace/isotropic} planes of the two @{term:def:lattice/lattices} are the same set.

Let $J,J'$ be @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes of $B$, and choose @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines $l\subset J$ and
$l'\subset J'$; a @{term:def:saturation/primitive-vector} of a @{term:def:saturation/primitive-sublattice} is @{term:def:saturation/primitive} in $B$. By
@lem:I29-plus-line-transitivity some $g\in\Orth^+(B)$ carries $l$ to $l'$. [Split]{.other-sense} $B=P'\perp M'$ at $l'$ by
@lem:odd-unimodular-isotropic-splitting(1), so $l'^{\perp B}=l'\perp M'$ with $M'\cong\latI_{1,8}$. An
@{term:def:isotropic-subspace/isotropic} plane $K\supset l'$ lies in $l'^{\perp B}$, and $K=l'\oplus(K\cap M')$ with $K\cap M'$ a @{term:def:saturation/primitive}
@{term:def:isotropic-subspace/isotropic} line of $M'$, because the $M'$-component of an element of $K$ lies in $K$. Apply this to $K=g(J)$
and $K=J'$. By @prop:rank-nine-line-transitivity some $\varphi\in\Orth^+(M')$ carries $g(J)\cap M'$ to
$J'\cap M'$. Then $\id_{P'}\perp\varphi\in\Orth^+(B)$ by @lem:split-isometry-spinor-norm, it fixes $l'$, and it
carries $g(J)$ to $J'$. So $(\id_{P'}\perp\varphi)\circ g\in\Orth^+(B)$ carries $J$ to $J'$.
:::

::: {.corollary #cor:tco-isotropic-splitting title="Isotropic quotients of $T_\Co$"}

Let $l$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line and $J$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane of $T_\Co$. Then
$T_\Co=\latI_{1,1}(2)\perp\latI_{1,8}(2)$ with $l\subset\latI_{1,1}(2)$, and
$$
l^{\perp T_\Co}/l\cong\latI_{1,8}(2),\qquad J^{\perp T_\Co}/J\cong\latI_{0,7}(2).
$$
Moreover $T_\Co\cong U(2)\perp U(2)\perp\latI_{0,7}(2)$.
:::

::: {.proof}

By @prop:tco-as-twist, $T_\Co=B(2)$ with $B=\latI_{2,9}$. Twisting by $2$ @{term:def:group-orbit/preserves} the underlying module,
orthogonality and isotropy, so it suffices to prove the untwisted statements for $B$ and @{term:def:form-twist} the result.
The splitting and $l^{\perp B}/l\cong\latI_{1,8}$ are @lem:odd-unimodular-isotropic-splitting(1).

For $J$, choose a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $l\subset J$ and @{term:def:split-form/split} $B=P\perp M$ at $l$. As in the proof of
@thm:plane-transitivity-tco, $J=l\oplus\ZZ m$ with $\ZZ m$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of
$M\cong\latI_{1,8}$. Then $J^{\perp B}=\theset{x\in l\perp M\st x\cdot m=0}=l\perp m^{\perp M}$, and
$m^{\perp M}=\ZZ m\perp N$ with $N\cong\latI_{0,7}$ by @lem:odd-unimodular-isotropic-splitting(2). Hence
$J^{\perp B}=J\perp N$ and $J^{\perp B}/J\cong\latI_{0,7}$.

The @{term:def:lattice/lattice} $U\perp U\perp\latI_{0,7}$ is @{term:def:odd-lattice/odd}, unimodular and @{term:def:definiteness/indefinite} of @{term:def:signature} $(2,9)$, so it is
isometric to $B$ by @thm:indefinite-unimodular-classification.
:::
