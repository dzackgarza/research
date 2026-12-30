# Chain complexes, forms, and derived functors {#sec-chain-complexes}

Let $\mca$ be an @{term:def:preadditive/additive-category}, let $R$ be a @{term:def:operation-axioms/commutative} ring, and let $W$ be an $R$-module.
@{term:def:chain-complexes/initial-chain-complexes} in $\mca$, @{term:def:chain-complexes/chain-maps}, and the @{term:def:preadditive/additive-category} $\mathbf{Ch}(\mca)$ are @def:chain-complexes; @{term:def:abelian-category/abelian-categories} are @def:abelian-category.
Write $d^C_n\colon C_n\to C_{n-1}$ for the differentials of $C$.

## The category of chain complexes {#sec-chain-complex-category}

The object $C_n$ is the @{term:def:codomain-of-a-map/domain} of $d^C_n$ and the @{term:def:codomain-of-a-map/codomain} of $d^C_{n+1}$, so the differentials determine the objects.
A @{term:def:chain-complexes} is therefore the same datum as a family of @{term:def:cells/morphisms} $(d_n)_{n\in\bZ}$ of $\mca$ in which the @{term:def:codomain-of-a-map/codomain} of $d_{n+1}$ is the @{term:def:codomain-of-a-map/domain} of $d_n$ and every composite $d_nd_{n+1}$ vanishes.

An additive functor $F\colon\mca\to\mathcal B$ induces $\mathbf{Ch}(F)\colon\mathbf{Ch}(\mca)\to\mathbf{Ch}(\mathcal B)$ with $\mathbf{Ch}(F)(C)_n=F(C_n)$ and differentials $F(d^C_n)$, and this assignment respects composition of additive functors.

::: {.theorem #thm:chain-complexes-abelian title="Complexes over an abelian category"}

If $\mca$ is abelian, then $\mathbf{Ch}(\mca)$ is abelian. A sequence
$$
0\to A\to B\to C\to0
$$
in $\mathbf{Ch}(\mca)$ is @{term:def:exact-complex/exact} if and only if, for every $n$, the sequence
$$
0\to A_n\to B_n\to C_n\to0
$$
is @{term:def:exact-pair/exact} in $\mca$ [@Wei94, Thm. 1.2.3, Ex. 1.2.4].
:::

::: {.proof}

This is [@Wei94, Thm. 1.2.3 and Ex. 1.2.4].
@{term:def:kernel-cokernel/initial-kernels} and @{term:def:kernel-cokernel/cokernels} of a @{term:def:chain-complexes/chain-map} are taken in each @{term:def:graded-object/degree} with the restricted differentials, which are well defined because $f$ intertwines them, and $\operatorname{Coim}\to\operatorname{Im}$ is degreewise the @{term:def:isomorphism-of-objects/isomorphism} of the abelian [base]{.other-sense} (@def:abelian-category) and hence, by the degreewise criterion for a @{term:def:chain-complexes/chain-map} to be an @{term:def:isomorphism-of-objects/isomorphism}, one of complexes.
Since @{term:def:kernel-cokernel/kernels} and @{term:def:kernel-cokernel/cokernels} are degreewise, monic, epic and exactness are checked in each @{term:def:graded-object/degree}, which is the second assertion.
:::

## Homology and exactness {#sec-homology-and-exactness}

Assume $\mca$ abelian for the remainder of the chapter.

::: {.definition #def:homology title="Cycles, boundaries, and homology" defines="$n$-cycle; n-boundary|$n$-boundary; homology; z-n-c|$Z_n(C)$; b-n-c|$B_n(C)$; h-n-c|$H_n(C)$; n--cycles|$n$-cycles; n--boundaries|$n$-boundaries; singular homology"}

The @{term:def:homology/n--cycles} and @{term:def:homology/n--boundaries} of $C\in\mathbf{Ch}(\mca)$ are
$$
Z_n(C)=\ker d^C_n,
\qquad
B_n(C)=\im d^C_{n+1},
$$
and $d^C_nd^C_{n+1}=0$ gives $B_n(C)\iscontainedin Z_n(C)\iscontainedin C_n$.
The @{term:def:homology/homology} functor of @def:chain-complexes takes the value
$$
H_n(C)=Z_n(C)/B_n(C)
$$
[@Wei94, Def. 1.1.1]; a @{term:def:chain-complexes/chain-map} sends cycles to cycles and boundaries to boundaries, which is what makes $H_n$ a functor [@Wei94, Ex. 1.1.2].

For a space $X$ the @{term:def:homology/singular-homology} with integral coefficients is the @{term:def:homology/homology} of the complex whose @{term:def:graded-object/degree} $n$ term is @{term:def:free-module/free} abelian on continuous maps $\Delta^n\to X$, with differential the [alternating]{.other-sense} sum of face restrictions [@Hat02, §2.1].
:::

::: {.definition #def:exact-complex title="Exactness" defines="exact at $n$; exact; short exact sequence; short-exact-sequences|short exact sequences"}

A complex $C$ is @{term:def:exact-complex} if $H_n(C)=0$, and @{term:def:exact-complex/exact} if it is @{term:def:exact-complex/exact} at every @{term:def:graded-object/degree}.
Exactness at $n$ and exactness are isomorphism-invariant properties of objects of $\mathbf{Ch}(\mca)$ and therefore define @{term:def:replete-subcategory/replete} @{term:def:subcategory/full-subcategories}, the second being the intersection over $n\in\bZ$ of the first.

A @{term:def:exact-complex/short-exact-sequence}
$$
0\to A\xrightarrow{\,i\,}B\xrightarrow{\,p\,}C\to0
$$
is the complex concentrated in @{term:def:graded-object/degrees} $2,1,0$ with $d_2=i$ and $d_1=p$, together with the assertion that this complex is @{term:def:exact-complex/exact}: exactness at $2$ says $i$ is monic, exactness at $1$ says $\im i$ and $\ker p$ are the same @{term:def:subobject-relation} of $B$, and exactness at $0$ says $p$ is epic.
:::

::: {.definition #def:quasi-isomorphism title="Quasi-isomorphisms" defines="quasi-isomorphism; quasi-isomorphisms"}

A @{term:def:chain-complexes/chain-map} $u\colon C\to D$ is a @{term:def:quasi-isomorphism} if $H_n(u)$ is an @{term:def:isomorphism-of-objects/isomorphism} for every $n$ [@Wei94, Def. 1.1.2].
:::

::: {.theorem #thm:homology-les title="The long exact homology sequence"}

Let
$$
0\to A\xrightarrow{\,f\,}B\xrightarrow{\,g\,}C\to0
$$
be a @{term:def:exact-complex/short-exact-sequence} in $\mathbf{Ch}(\mca)$.
There are natural connecting @{term:def:cells/morphisms} $\del\colon H_n(C)\to H_{n-1}(A)$ for which
$$
\cdots\too H_n(A)\xrightarrow{\,H_n(f)\,}H_n(B)\xrightarrow{\,H_n(g)\,}H_n(C)
\xrightarrow{\ \del\ }H_{n-1}(A)\too\cdots
$$
is @{term:def:exact-pair/exact} (see [@Wei94, Thm. 1.3.1]).
:::

::: {.proof}

This is [@Wei94, Thm. 1.3.1], and the proof is the snake lemma applied to

\begin{tikzcd}
A_n/B_n(A) \arrow[r] \arrow[d, "d^A"] &
B_n/B_n(B) \arrow[r] \arrow[d, "d^B"] &
C_n/B_n(C) \arrow[r] \arrow[d, "d^C"] & 0 \\
Z_{n-1}(A) \arrow[r] &
Z_{n-1}(B) \arrow[r] &
Z_{n-1}(C) & {}
\end{tikzcd}

The top row is @{term:def:exact-pair/right-exact}, and the bottom row becomes @{term:def:exact-pair/left-exact} after inserting $0\to Z_{n-1}(A)$; neither is asserted short @{term:def:exact-pair/exact}. To check the top middle term for modules, if $b$ maps to a boundary $d_Cc'$, lift $c'$ to $b'$ and replace $b$ by $b-d_Bb'$; it then lies in the @{term:def:abelian-category/image} of $A_n$. Surjectivity at the final top term follows from degreewise surjectivity. The bottom assertion follows from left exactness of @{term:def:kernel-cokernel/kernels} applied to the degreewise @{term:def:exact-pair}. These statements and the snake-lemma diagram hold in any @{term:def:abelian-category}, as in [@Wei94, proof of Thm. 1.3.1, pp. 13–14].

The vertical @{term:def:kernel-cokernel/kernels} are $H_n(A),H_n(B),H_n(C)$ and their @{term:def:kernel-cokernel/cokernels} are $H_{n-1}(A),H_{n-1}(B),H_{n-1}(C)$. The snake lemma in its right-exact-top/left-exact-bottom form gives those six terms. For modules the connecting map sends a cycle $c$ to the class of $a$ with $f(a)=d_Bb$, where $g(b)=c$; different choices change $a$ by a boundary. Applying the construction in each @{term:def:graded-object/degree} gives the full long @{term:def:exact-pair}, with naturality inherited from the snake lemma.
:::

::: {.definition #def:chain-homotopy-equivalence title="Chain homotopies and chain equivalences" defines="chain homotopy; chain homotopy equivalence; chain equivalence; contractible complex; contractible; chain equivalences"}

For @{term:def:chain-complexes/chain-maps} $f,g:C\to D$, a @{term:def:chain-homotopy-equivalence} from $g$ to $f$ is a family $h_n:C_n\to D_{n+1}$ with
$$ f_n-g_n=d^D_{n+1}h_n+h_{n-1}d^C_n. $$
A @{term:def:chain-homotopy-equivalence/chain-equivalence} means a @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence}: a @{term:def:chain-complexes/chain-map} $f$ admitting a @{term:def:chain-complexes/chain-map} $g$ in the reverse direction for which $gf$ and $fg$ are chain homotopic to the respective identities. A complex is @{term:def:chain-homotopy-equivalence/contractible} if its identity is chain homotopic to zero [@Wei94, §1.4].
:::

::: {.proposition #prop:projective-quasi-isomorphism-homotopy title="When a quasi-isomorphism is a chain equivalence"}
Every @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence} is a @{term:def:quasi-isomorphism}. Conversely, a @{term:def:quasi-isomorphism} between bounded-below complexes of @{term:def:projective-module/projective-modules} is a @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence}.
:::

::: {.proof}
Homotopic maps induce the same map on @{term:def:homology/homology}, proving the first assertion. For the converse, the @{term:def:mapping-cone} of a @{term:def:quasi-isomorphism} is acyclic by @def:mapping-cone and remains bounded below and degreewise @{term:def:projective-module/projective}. Every such acyclic complex $E$ is @{term:def:chain-homotopy-equivalence/contractible}: starting at its lowest @{term:def:graded-object/degree}, [split]{.other-sense}
$$0\to Z_n(E)\to E_n\to Z_{n-1}(E)\to0$$
inductively. The first cycle module is @{term:def:projective-module/projective}; each succeeding one is a direct summand of a @{term:def:projective-module}. In the resulting coordinates $E_n=Z_n(E)\oplus Z_{n-1}(E)$ the differential is $(x,y)\mapsto(y,0)$, and $(x,y)\mapsto(0,x)$ is a contracting homotopy. For the sign convention of @def:mapping-cone, the negative of the upper-right block of a contracting homotopy of $\cone(f)$ is a @{term:def:chain-complexes/chain-map} $g:D\to C$; the two diagonal equations in $dh+hd=1$ say $gf\simeq1_C$ and $fg\simeq1_D$. Thus $f$ is a @{term:def:chain-homotopy-equivalence/chain-equivalence}.
:::

::: {.example #ex:acyclic-noncontractible-complex title="A quasi-isomorphism without a chain homotopy inverse"}
The complex
$$
0\to\ZZ/2\xrightarrow{\,1\mapsto2\,}\ZZ/4
 \xrightarrow{\ \mathrm{mod}\,2\ }\ZZ/2\to0
$$
is acyclic. A contracting homotopy would give a section of its final quotient map, but every homomorphism $\ZZ/2\to\ZZ/4$ has @{term:def:abelian-category/image} in $\{0,2\}$ and composes with that quotient to zero. Therefore its map to the zero complex is a @{term:def:quasi-isomorphism} but not a @{term:def:chain-homotopy-equivalence/chain-equivalence}. The two-term complex $\ZZ/4\xrightarrow{2}\ZZ/4$ is not acyclic: it has $\ZZ/2$ @{term:def:homology/homology} at both ends.
:::

## Translation, truncation, and the mapping cone {#sec-translation-cone}

::: {.definition #def:translation title="Translation" defines="$p$th translate; c-p|$C[p]$"}

For $p\in\bZ$ the @{term:def:translation} $C[p]$ of $C$ has $C[p]_n=C_{n+p}$ with differential $(-1)^pd^C$.
Setting $f[p]_n=f_{n+p}$ on @{term:def:chain-complexes/chain-maps} makes $[p]$ an @{term:def:isomorphism-of-objects/isomorphism} of categories $\mathbf{Ch}(\mca)\to\mathbf{Ch}(\mca)$ with inverse $[-p]$, and
$$
H_n(C[p])=H_{n+p}(C)
$$
[@Wei94, 1.2.8].
:::

::: {.definition #def:good-truncation title="Good truncation" defines="good truncation; tau-n-c|$\tau_{<n}C$; tau-ge-n-c|$\tau_{\ge n}C$"}

For $n\in\bZ$ let @{term:def:good-truncation/tau-ge-n-c} be the subcomplex of $C$ with
$$
(\tau_{\ge n}C)_i=
\begin{cases}
0,& i<n,\\
Z_n(C),& i=n,\\
C_i,& i>n,
\end{cases}
$$
and let $\tau_{<n}C=C/\tau_{\ge n}C$.
Then $H_i(\tau_{\ge n}C)=H_i(C)$ for $i\ge n$ and vanishes for $i<n$, while $H_i(\tau_{<n}C)=H_i(C)$ for $i<n$ and vanishes for $i\ge n$ [@Wei94, 1.2.7].
:::

::: {.definition #def:mapping-cone title="The mapping cone" defines="mapping cone; cone-f|$\cone(f)$; cone"}

Let $f\colon B\to C$ be a @{term:def:chain-complexes/chain-map}.
The @{term:def:mapping-cone} of $f$ is the complex with
$$
\cone(f)_n=B_{n-1}\oplus C_n,
\qquad
d(b,c)=\qty{-d^Bb,\;d^Cc-f(b)}
$$
[@Wei94, 1.5.1].
The inclusion of $C$ and the projection onto $B[-1]$ form a @{term:def:exact-complex/short-exact-sequence}
$$
0\too C\too\cone(f)\too B[-1]\too0,
$$
and $f$ is a @{term:def:quasi-isomorphism} if and only if $\cone(f)$ is @{term:def:exact-complex/exact} (see [@Wei94, Cor. 1.5.4]).
:::

## Forms on a chain complex {#sec-complex-forms}

Work in $\mathbf{Ch}(R\text{-}\mathbf{Mod})$.
A $W$-valued bilinear form on an $R$-module $M$ is an element of $\Hom_R(M\tensor_RM,W)$ (@def:module-bilinear-form), and the form categories $\mathcal B_{R,W}$ of @def:form-categories are the categories of elements of the presheaves so obtained.

::: {.definition #def:complex-tensor-product title="The tensor product of complexes" defines="tensor product complex; c-tensor-rd|$C\tensor_RD$"}

For $C,D\in\mathbf{Ch}(R\text{-}\mathbf{Mod})$ the @{term:def:complex-tensor-product} $C\tensor_RD$ has
$$
(C\tensor_RD)_n=\bigoplus_{p+q=n}C_p\tensor_RD_q,
\qquad
d(x\tensor_R y)=d^Cx\tensor_R y+(-1)^p\,x\tensor_R d^Dy
$$
for $x\in C_p$ and $y\in D_q$ [@Wei94, 2.7.1, Thm. 3.6.3].

The transposition
$$
\tau\colon C\tensor_RD\too D\tensor_RC,
\qquad
\tau(x\tensor_R y)=(-1)^{pq}\,y\tensor_R x,
$$
@{term:def:commutative-diagram/commutes} with the two differentials and is an @{term:def:isomorphism-of-objects/isomorphism} of complexes; it is the symmetry of @def:braided-symmetric for this tensor product.
:::

::: {.definition #def:value-complex title="Value complexes" defines="value complex; w-langle-n-rangle|$W\langle n\rangle$"}

Regard $W$ as the complex concentrated in @{term:def:graded-object/degree} zero. For $n\in\bZ$ define $W\langle n\rangle:=W[-n]$, using @def:translation; thus @{term:def:value-complex/w-langle-n-rangle} has $W$ in @{term:def:graded-object/degree} $n$, zero modules elsewhere, and zero differentials. This placement notation is distinct from the translate $W[n]$, which is concentrated in @{term:def:graded-object/degree} $-n$.
:::

::: {.definition #def:complex-form title="Bilinear forms on a complex" defines="$W$-valued bilinear form of degree $n$ on $C$; symmetric"}

Let $C\in\mathbf{Ch}(R\text{-}\mathbf{Mod})$.
A @{term:def:complex-form} (@def:graded-object) is a @{term:def:chain-complexes/chain-map}
$$
\beta\colon C\tensor_RC\too W\langle n\rangle.
$$

Since $W\langle n\rangle$ vanishes outside @{term:def:graded-object/degree} $n$, such a @{term:def:chain-complexes/chain-map} is one $R$-linear map
$$
\beta_n\colon\bigoplus_{p+q=n}C_p\tensor_RC_q\too W,
$$
equivalently a family of $R$-bilinear maps $\beta_{p,q}\colon C_p\times C_q\to W$ indexed by the pairs with $p+q=n$.
The differentials of $W\langle n\rangle$ are zero, so the condition that $\beta$ be a @{term:def:chain-complexes/chain-map} is $\beta_n\circ d_{n+1}=0$, which reads
$$
\beta_{p-1,q}(d^Cx,y)+(-1)^p\beta_{p,q-1}(x,d^Cy)=0
\qquad(x\in C_p,\ y\in C_q,\ p+q=n+1).
$$
This is the compatibility of the form with the differential.

The form is @{term:def:complex-form/symmetric} if $\beta\circ\tau=\beta$, that is if
$$
\beta_{q,p}(y,x)=(-1)^{pq}\beta_{p,q}(x,y)
\qquad(x\in C_p,\ y\in C_q,\ p+q=n).
$$
:::

::: {.proposition #prop:complex-form-adjoint title="The adjoint chain map and the $n$-dual"}

Let $W=R$ with the identity @{term:def:ring-with-involution/involution}, and let $C^{n-*}$ be the $n$-dual complex of @def:n-dual-complex, so that $(C^{n-*})_r=\Hom_R(C_{n-r},R)$ with differential $(-1)^r(d^C)^{*}$.
For a bilinear form $\beta$ of @{term:def:graded-object/degree} (@def:complex-form) $n$ on $C$ set
$$
\beta^{\sharp}_r\colon C_r\too(C^{n-*})_r,
\qquad
\beta^{\sharp}_r(x)=(-1)^{r}\,\beta_{r,n-r}(x,-).
$$
Then $\beta\mapsto\beta^{\sharp}$ is a bijection from the bilinear forms of @{term:def:graded-object/degree} $n$ on $C$ to the @{term:def:chain-complexes/chain-maps} $C\to C^{n-*}$.

The nondegeneracy condition for this [strict]{.other-sense} form is that $\beta^\sharp$ be a @{term:def:chain-homotopy-equivalence/chain-homotopy-equivalence}. A @{term:def:poincare-complex/poincare} complex in @def:poincare-complex additionally includes its specified @{term:def:complex-form/symmetric} or quadratic structure; the leading [equivalence]{.other-sense} alone does not supply those coherence data.
:::

::: {.proof}

For each $r$, an $R$-bilinear map $C_r\times C_{n-r}\to R$ is the same as an $R$-linear map $C_r\to\Hom_R(C_{n-r},R)$, by the universal property of the hom module, and the sign $(-1)^r$ is a bijection of each such set with itself, so the two families correspond.

For $x\in C_r$ and $y\in C_{n-r+1}$,
$$
\beta^{\sharp}_{r-1}(d^Cx)(y)=(-1)^{r-1}\beta_{r-1,n-r+1}(d^Cx,y),
\qquad
\qty{(-1)^r(d^C)^{*}\beta^{\sharp}_r(x)}(y)=(-1)^{2r}\beta_{r,n-r}(x,d^Cy),
$$
the second because the differential of the $n$-dual is $(-1)^r(d^C)^{*}$ by @def:n-dual-complex, and because $(-1)^r\beta^\sharp_r(x)$ evaluates at $y$ as $(-1)^r$ times $\beta^{\sharp}_r(x)(d^Cy)=(-1)^r\beta_{r,n-r}(x,d^Cy)$.
So $\beta^{\sharp}$ @{term:def:commutative-diagram/commutes} with the differentials exactly when
$$
(-1)^{r-1}\beta_{r-1,n-r+1}(d^Cx,y)=(-1)^{2r}\beta_{r,n-r}(x,d^Cy),
$$
that is, multiplying by $(-1)^{r-1}$, exactly when $\beta_{r-1,n-r+1}(d^Cx,y)+(-1)^{r}\beta_{r,n-r}(x,d^Cy)=0$ for all $r$, which is the condition of @def:complex-form with $p=r$ and $q=n+1-r$.

If $C$ is bounded and degreewise @{term:def:finitely-generated-projective-module}, then so is $C^{n-*}$; @prop:projective-quasi-isomorphism-homotopy makes @{term:def:quasi-isomorphism} and @{term:def:chain-homotopy-equivalence/chain-equivalence} equivalent for $\beta^\sharp$. No such implication is asserted for the arbitrary module complexes in the first part of the proposition; @ex:acyclic-noncontractible-complex shows why that restriction is necessary.
:::

::: {.proposition #prop:form-on-homology title="The induced pairing on homology"}

Let $\beta$ be a $W$-valued bilinear form of @{term:def:graded-object/degree} (@def:complex-form) $n$ on $C$ and let $p+q=n$.
The assignment
$$
\bar\beta_{p,q}\qty{[x],[y]}=\beta_{p,q}(x,y)
\qquad(x\in Z_p(C),\ y\in Z_q(C))
$$
is a well-defined $R$-bilinear map $H_p(C)\times H_q(C)\to W$.
Put $T=C\tensor_RC$ and denote its differential by $d_n^T\colon T_n\to T_{n-1}$. If $\beta_n=\gamma\circ d_n^T$ for an $R$-linear $\gamma\colon T_{n-1}\to W$, then $\bar\beta_{p,q}=0$.
:::

::: {.proof}

Let $x\in Z_p(C)$ and $y\in C_{q+1}$.
In $(C\tensor_RC)_{n+1}$ one has $d(x\tensor_R y)=d^Cx\tensor_R y+(-1)^px\tensor_R d^Cy=(-1)^px\tensor_R d^Cy$, because $x$ is a cycle; so $0=\beta_n\qty{d(x\tensor_R y)}=(-1)^p\beta_{p,q}(x,d^Cy)$, since $\beta$ is a @{term:def:chain-complexes/chain-map} into a complex with zero differentials, and hence $\beta_{p,q}(x,d^Cy)=0$.
Similarly, for $x'\in C_{p+1}$ and $y\in Z_q(C)$ one has $d(x'\tensor_R y)=d^Cx'\tensor_R y$, so $\beta_{p,q}(d^Cx',y)=0$.
Thus $\beta_{p,q}$ annihilates $Z_p(C)\times B_q(C)$ and $B_p(C)\times Z_q(C)$, and $B_p\subseteq Z_p$ makes it descend to a pairing $H_p(C)\times H_q(C)\to W$, which is the assignment displayed.

If $\beta_n=\gamma\circ d_n^T$ and $x,y$ are cycles with $p+q=n$, then $d_n^T(x\tensor_R y)=d^Cx\tensor_R y+(-1)^px\tensor_R d^Cy=0$. Hence $\beta_{p,q}(x,y)=\gamma\qty{d_n^T(x\tensor_R y)}=0$.
:::

::: {.proposition #prop:degreewise-isometry title="Degreewise isometries"}

Let $C\in\mathbf{Ch}(R\text{-}\mathbf{Mod})$ and let $b_p\colon C_p\times C_p\to W$ be $R$-bilinear for every $p\in\bZ$.
Suppose every differential of $C$ @{term:def:form-categories/preserves} these forms:
$$
b_{p-1}(d^Cx,d^Cy)=b_p(x,y)
\qquad(x,y\in C_p,\ p\in\bZ).
$$
Then $b_p=0$ for every $p$.
:::

::: {.proof}

Apply the hypothesis in @{term:def:graded-object/degree} $p$, then in @{term:def:graded-object/degree} $p-1$ to the vectors $d^Cx,d^Cy\in C_{p-1}$, which is where that instance of the hypothesis lives; for $x,y\in C_p$,
$$
b_p(x,y)=b_{p-1}(d^Cx,d^Cy)=b_{p-2}\qty{(d^C)^2x,(d^C)^2y}=b_{p-2}(0,0)=0,
$$
the last step because $(d^C)^2=0$ and a bilinear form vanishes on a pair with a zero entry.
:::

::: {.proposition #prop:complex-form-degree-2m title="Forms of degree $2m$"}

Let $C\in\mathbf{Ch}(R\text{-}\mathbf{Mod})$ and let $n=2m$.

1. If $C$ is concentrated in @{term:def:graded-object/degree} $m$, then $(C\tensor_RC)_n=C_m\tensor_RC_m$, the compatibility condition of @def:complex-form is vacuous, and a $W$-valued bilinear form of @{term:def:graded-object/degree} $n$ on $C$ is a $W$-valued bilinear form on the module $C_m$ in the sense of @def:form-presheaves.

2. For every $C$, a @{term:def:form-axioms} $\beta$ of @{term:def:graded-object/degree} $n$ induces on $H_m(C)$ a pairing satisfying
$$
\bar\beta_{m,m}(\eta,\xi)=(-1)^m\,\bar\beta_{m,m}(\xi,\eta),
$$
so that pairing is @{term:def:form-axioms/symmetric} for [even]{.other-sense} $m$ and @{term:def:skew-symmetric-form/skew-symmetric} for [odd]{.other-sense} $m$.
:::

::: {.proof}

For (1), $C_p=0$ for $p\neq m$, so the only summand $C_p\tensor_RC_q$ of $(C\tensor_RC)_n$ that can be nonzero is $C_m\tensor_RC_m$.
In the compatibility condition of @def:complex-form, $p+q=2m+1$, so $p\neq m$ or $q\neq m$; then $x=0$ or $y=0$, and both terms vanish.
A form of @{term:def:graded-object/degree} $n$ is therefore one $R$-linear map $C_m\tensor_RC_m\to W$, that is, an element of $\Bil_{R,W}(C_m)$ of @def:form-presheaves.

For (2), the pairing $\bar\beta_{m,m}$ on $H_m(C)$ is well defined and $R$-bilinear by @prop:form-on-homology.
The symmetry condition of @def:complex-form with $p=q=m$ gives $\beta_{m,m}(y,x)=(-1)^{m^2}\beta_{m,m}(x,y)$ for $x,y\in C_m$, and $(-1)^{m^2}=(-1)^m$.
For cycles $x,y$ with $\xi=[x]$ and $\eta=[y]$, this is the displayed identity.
:::

## Resolutions {#sec-resolutions}

::: {.definition #def:resolution title="Augmented complexes and resolutions" defines="left resolution; projective resolution; free resolution; projective-resolutions|projective resolutions"}

Let $M$ be an object of $\mca$.
A @{term:def:resolution} of $M$ is a complex $P$ with $P_i=0$ for $i<0$ together with a @{term:def:cells/morphism} $\epsilon\colon P_0\to M$ for which the augmented complex
$$
\cdots\too P_2\xrightarrow{\ d_2\ }P_1\xrightarrow{\ d_1\ }P_0
\xrightarrow{\ \epsilon\ }M\too0
$$
is @{term:def:exact-complex/exact}.
It is a @{term:def:resolution/projective-resolution} if every $P_i$ is @{term:def:projective-module/projective} and a @{term:def:resolution/free-resolution} if every $P_i$ is @{term:def:free-module/free} (see [@Wei94, Def. 2.2.4]).
Every $R$-module has a @{term:def:resolution/projective-resolution}, and every object of an @{term:def:abelian-category} with enough @{term:def:projective-module/projectives} has one [@Wei94, Lem. 2.2.5].
A @{term:def:resolution/projective-resolution} of $M$ is a cofibrant replacement of $M$ in the @{term:def:projective-module/projective} model structure on bounded-below complexes.
:::

::: {.theorem #thm:resolution-comparison title="Comparison of resolutions"}

Let $\epsilon\colon P\to M$ be a @{term:def:resolution/projective-resolution} and let $\eta\colon Q\to N$ be a resolution.
Every @{term:def:cells/morphism} $f'\colon M\to N$ lifts to a @{term:def:chain-complexes/chain-map} $f\colon P\to Q$ with $\eta f_0=f'\epsilon$, and any two such lifts are chain homotopic [@Wei94, Thm. 2.2.6].
:::

::: {.proof}

This is [@Wei94, Thm. 2.2.6].
The lift is built @{term:def:graded-object/degree} by @{term:def:graded-object/degree}: $f_0$ lifts $f'\epsilon$ along the epimorphism $\eta$ because $P_0$ is @{term:def:projective-module/projective}, and $f_n$ lifts $f_{n-1}d^P_n$ along $Q_n\twoheadrightarrow\operatorname{im}d^Q_n$ for the same reason, the composite landing in $\ker d^Q_{n-1}=\operatorname{im}d^Q_n$ by exactness of $Q$ and $d^Pd^P=0$.
The homotopy is built by the same induction, from the observation that $d^Q_n\qty{f_n-g_n-s_{n-1}d^P_n}=0$, so the difference lifts again.
Only projectivity of the $P_n$, exactness of both augmented complexes and additivity are used; the $Q_n$ need not be @{term:def:projective-module/projective}.
:::

::: {.proposition #prop:presentation-lifts-homotopic title="Two lifts of one map are chain homotopic"}

Let $(A_1,A_0)$ and $(A_1',A_0')$ be @{term:def:cells/morphisms} of $\operatorname{FinPres}(R)$ between the same two @{term:def:finite-presentation/finite-presentations}, both over $f\colon M\to N$.
Extend the presentation of $M$ to a @{term:def:resolution/projective-resolution} $P$ of $M$ with $P_1\to P_0$ equal to $d_M$, and the presentation of $N$ to a resolution $Q$ of $N$ with $Q_1\to Q_0$ equal to $d_N$.
Then each of the two @{term:def:cells/morphisms} extends to a @{term:def:chain-complexes/chain-map} $P\to Q$ over $f$, and any two such @{term:def:chain-complexes/chain-maps} are chain homotopic.
In particular $A_0-A_0'=d_Nh_0$ for some $R$-linear map $h_0\colon R^{n}\to R^{m'}$.
:::

::: {.proof}

The extensions exist: by @def:resolution the modules $\ker d_M$ and $\ker d_N$ have @{term:def:resolution/projective-resolutions}, and splicing them onto the presentations gives $P$ and $Q$.
The pair $(A_1,A_0)$ is a @{term:def:chain-complexes/chain-map} $P\to Q$ in @{term:def:graded-object/degrees} (@def:chain-complexes) $0$ and $1$ over $f$, because the two squares of @def:presentation-category commute.
For @{term:def:graded-object/degree} $2$, the composite $A_1d^P_2$ satisfies $d_NA_1d^P_2=A_0d_Md^P_2=0$, so it @{term:def:landing-factorization/lands-in} $\ker d_N=\im d^Q_2$, by exactness of $Q$.
Since $P_2$ is @{term:def:projective-module/projective}, it lifts along $Q_2\twoheadrightarrow\im d^Q_2$ to $f_2$ with $d^Q_2f_2=A_1d^P_2$.
The higher @{term:def:graded-object/degrees} follow by the same induction as in the proof of @thm:resolution-comparison.
The same argument extends $(A_1',A_0')$.
Both @{term:def:chain-complexes/chain-maps} lift $f$, so they are chain homotopic by @thm:resolution-comparison.
A @{term:def:chain-homotopy-equivalence} $s$ satisfies $f_0-f_0'=d^Q_1s_0$ in @{term:def:graded-object/degree} $0$, because $P_{-1}=0$, and this is the last assertion with $h_0=s_0$.
:::

::: {.definition #def:fp-n title="Modules of type $FP_n$" defines="type $FP_n$"}

For $n\ge0$, an $R$-module $M$ is of @{term:def:fp-n} if it admits a @{term:def:resolution/projective-resolution}
$$
\cdots\too P_1\too P_0\too M\too0
$$
in which $P_i$ is @{term:def:module-subcategories} for $0\le i\le n$.
Type $FP_0$ is finite generation and type $FP_1$ is @{term:def:finite-presentation}.
A chosen partial resolution @{term:def:module-subcategories} through @{term:def:graded-object/degree} (@def:resolution) $n$ is structure on $M$; type $FP_n$ is the property asserting that one exists.
:::

::: {.definition #def:syzygy title="Syzygies" defines="$i$th syzygy module"}

Let
$$
\cdots\too F_2\xrightarrow{\ \varphi_2\ }F_1\xrightarrow{\ \varphi_1\ }F_0
$$
be a @{term:def:resolution/free-resolution} of an $R$-module $M$, so that $\coker\varphi_1=M$.
The @{term:def:syzygy} of $M$ is $\im\varphi_i$ [@Eis95, §1.10].

A surjection $F_0\twoheadrightarrow M$ determines its @{term:def:kernel-cokernel}; a @{term:def:free-module/free} module surjecting onto that @{term:def:kernel-cokernel} is a further choice, and the resolution records the whole sequence of such choices together with the chosen @{term:def:generating-frame/generating-family} of each syzygy module.
:::

::: {.theorem #thm:hilbert-syzygy title="The Hilbert syzygy theorem"}

Let $k$ be a field and $R=k[x_1,\dots,x_r]$.
Every @{term:def:module-subcategories} graded $R$-module has a graded @{term:def:resolution/free-resolution} of [length]{.other-sense} at most $r$ by @{term:def:module-subcategories} @{term:def:free-module/free} modules [@Eis95, Thm. 1.13].
:::

::: {.proof}

This is [@Eis95, Thm. 1.13].
The proof uses exactness of the Koszul complex $K(x_1,\dots,x_r)$ on a [regular]{.other-sense} sequence, which makes it a @{term:def:resolution/free-resolution} of $k$ of [length]{.other-sense} $r$ [@Eis95, Cor. 17.5], and the coincidence of the @{term:def:minimal-resolution/minimal} resolution with the computation of Tor [@Eis95, Cor. 19.5].
With those, the bound is $\Tor^R_i(M,k)\cong F_i\tensor_Rk$ for the @{term:def:minimal-resolution/minimal-resolution} $F$ of $M$ supplied by @thm:minimal-free-resolution-existence-splitting, which vanishes for $i>r$ because $K(x)$ does, so $F_i=0$ for $i>r$.
:::

::: {.definition #def:minimal-resolution title="Minimal free resolutions" defines="minimal free resolution; minimal|minimal; minimal resolution"}

Let $(R,\mathfrak m)$ be a @{term:def:operation-axioms/commutative} local ring, or a nonnegatively graded @{term:def:operation-axioms/commutative} algebra over a field $k$ with $R_0=k$ and $\mathfrak m=R_{>0}$ (in the latter case all modules and maps in the resolution are graded).
A @{term:def:resolution/free-resolution} $F$ of $M$ is @{term:def:minimal-resolution/minimal} if $\im\varphi_n\iscontainedin\mathfrak mF_{n-1}$ for every $n\geq1$, equivalently if every differential of the unaugmented complex $F\tensor_R R/\mathfrak m$ is zero [@Eis95, §19.1, Definition before Lem. 19.4, pp. 472–473].

:::

::: {.theorem #thm:minimal-free-resolution-existence-splitting title="Existence, uniqueness, and splitting of finite-term minimal free resolutions"}

Let $(R,\mathfrak m)$ be a @{term:def:operation-axioms/commutative} Noetherian local ring and $M$ a @{term:def:module-subcategories} $R$-module. There exists a @{term:def:minimal-resolution} $F\to M$ with every $F_i$ finite @{term:def:free-module/free}. More generally, the construction works over an arbitrary @{term:def:operation-axioms/commutative} local ring whenever $M$ and all successive @{term:def:kernel-cokernel/kernels} in the construction are @{term:def:module-subcategories}.

The same existence statement holds in the graded category when $R$ is a Noetherian nonnegatively graded @{term:def:operation-axioms/commutative} $k$-algebra, $R_0=k$ is a field, $\mathfrak m=R_{>0}$, and $M$ is @{term:def:module-subcategories} as a graded module.

In either the local or graded setting, if $M$ admits a degreewise finite @{term:def:free-module/free} @{term:def:minimal-resolution/minimal-resolution} $F\to M$, then every @{term:def:resolution/free-resolution} $G\to M$ (with no finite-rank requirement on $G_i$) is isomorphic, as an augmented complex, to $F\oplus C$, where $C$ is a @{term:def:chain-homotopy-equivalence/contractible-complex} of @{term:def:free-module/free-modules} resolving zero. Every @{term:def:minimal-resolution} is therefore isomorphic to $F$. This is the conditional splitting principle of [@Eis95, Thm. 20.2, p. 491]; the finiteness condition on $F_i$ is part of the argument.

:::

::: {.proof}

Write $K_0=M$. In the local case, choose lifts of a @{term:def:based-module} of the finite-dimensional residue vector space $K_i/\mathfrak m K_i$ and let $F_i\to K_i$ be the map from the @{term:def:free-module} on those lifts. Nakayama's lemma ([@stacks-00DV]) proves that the map is onto when $K_i$ is @{term:def:module-subcategories}. Since the induced residue-space map is an @{term:def:isomorphism-of-objects/isomorphism}, its @{term:def:kernel-cokernel} $K_{i+1}$ is contained in $\mathfrak m F_i$. Noetherianity ensures that $K_{i+1}$ is @{term:def:module-subcategories}. Iterating, and composing $F_{i+1}\to K_{i+1}$ with the inclusion in $F_i$, gives the required @{term:def:exact-complex/exact} @{term:def:minimal-resolution/minimal} complex. The same induction proves the stated more general sufficient condition. In the graded case choose homogeneous residue-space @{term:def:based-module/bases} and give each [free]{.other-sense} generator the @{term:def:graded-object/degree} of its lift. Each finite graded module over a nonnegatively graded ring is bounded below in internal @{term:def:graded-object/degree}; if a bounded-below graded module $N$ satisfies $N=R_{>0}N$, its least nonzero homogeneous @{term:def:degree-of-polynomial/degree} would be strictly greater than itself. Thus $N=0$, giving graded Nakayama and the same induction in graded modules. Noetherianity again ensures that each @{term:def:kernel-cokernel} is finite.

For splitting, use @thm:resolution-comparison to choose @{term:def:chain-complexes/chain-maps} $a:F\to G$ and $b:G\to F$ lifting the identity of $M$, in the indicated category. Their composite $ba$ is chain homotopic to $\id_F$. Minimality implies $(ba)_i\equiv\id_{F_i}\pmod{\mathfrak m}$, since both terms of the homotopy formula contain a differential of $F$. In the local case the determinant of $(ba)_i$ is a unit (finite freeness is essential here). In the graded case its @{term:def:kernel-cokernel/cokernel} is a bounded-below graded module and is zero by graded Nakayama, so $(ba)_i$ is surjective; since $F_i$ is finite @{term:def:free-module/free}, a right inverse gives a unit determinant and hence invertibility. Its inverse is graded since the map is graded and bijective. Thus $ba$ is a chain automorphism, and replacing $b$ by $(ba)^{-1}b$ makes $ba=\id_F$. In particular $a$ identifies $F$ with a direct summand complex of $G$, with complementary complex $C=\ker b$.

A @{term:def:split-short-exact-sequence/split} injection $F_i\to G_i$ remains @{term:def:injective-map/injective} modulo $\mathfrak m$. The @{term:def:abelian-category/images} of a finite @{term:def:based-module} of $F_i$ have finite support in a @{term:def:based-module} of $G_i$, and some square minor of size $\operatorname{rank}F_i$ is @{term:def:equivalence-of-categories/invertible} modulo $\mathfrak m$. In the local case this minor has unit determinant. In the graded case choose the minor separately for each residue-space @{term:def:degree-of-polynomial/degree}, with homogeneous coordinates of the same @{term:def:degree-of-polynomial/degrees} as the @{term:def:globular-boundary} generators; the selected @{term:def:free-module/free} summand then has the same multiset of generator @{term:def:graded-object/degrees} as $F_i$. Its projection matrix has determinant of @{term:def:graded-object/degree} zero, nonzero modulo $R_{>0}$, so its determinant is a unit in $k$. The projection of $a(F_i)$ to that selected @{term:def:free-module/free} summand is therefore an @{term:def:isomorphism-of-objects/isomorphism}. In the decomposition of $G_i$ into the selected summand and the span of the remaining @{term:def:based-module} vectors, $a(F_i)$ is the graph of a linear map out of the selected summand. The quotient $G_i/a(F_i)$ is isomorphic to the span of the remaining @{term:def:based-module} vectors, so is @{term:def:free-module/free} (graded @{term:def:free-module/free} in the graded case). Since $C_i\simeq G_i/a(F_i)$, this proves freeness without a finite-rank assumption on $G_i$.

The augmentations of $F$ and $G$ agree under $a$, hence $C$ is @{term:def:exact-complex/exact}, with zero augmentation. A bounded-below @{term:def:exact-complex/exact} complex of @{term:def:projective-module/projective-modules} is @{term:def:chain-homotopy-equivalence/contractible}: writing $Z_i=\ker(d_i:C_i\to C_{i-1})$ with $C_{-1}=0$, the @{term:def:exact-pair/exact-sequences} $0\to Z_i\to C_i\to Z_{i-1}\to0$ @{term:def:split-short-exact-sequence/split} inductively starting at $Z_0=C_0$, since each previous $Z_{i-1}$ is @{term:def:projective-module/projective} and then $Z_i$ is a direct summand of $C_i$. The splittings provide the contracting homotopy; this argument also works in graded modules. Finally if $G$ is [minimal]{.other-sense}, its direct summand $C$ is [minimal]{.other-sense}. Exactness and minimality give $C_0=\mathfrak m C_0$, which forces $C_0=0$ because a nonzero @{term:def:free-module}, of any @{term:def:rank-of-free-module/rank}, has nonzero residue vector space. Inductively $C_{i-1}=0$ gives $C_i=\im d_{i+1}\subseteq\mathfrak m C_i$, so $C_i=0$. Thus $C=0$ and the @{term:def:minimal-resolution/minimal-resolution} is unique up to @{term:def:isomorphism-of-objects/isomorphism}.

:::

::: {.example #ex:minimal-resolution-nonexistence-idempotent-maximal-ideal title="Failure of minimal free resolutions over a non-Noetherian local domain"}

For a field $k$, take the compatible union
$$
R=\bigcup_{j\geq0}k[[t^{1/2^j}]],\qquad
\mathfrak m=\bigcup_{j\geq0}t^{1/2^j}k[[t^{1/2^j}]]
$$
inside the union of the corresponding Laurent-series fields, with $t^{1/2^j}=(t^{1/2^{j+1}})^2$. Then $R$ is a local @{term:def:codomain-of-a-map/domain} with residue field $k$ and nonzero idempotent [maximal]{.other-sense} ideal $\mathfrak m^2=\mathfrak m$. The @{term:def:cyclic-module} $k=R/\mathfrak m$ admits no @{term:def:minimal-resolution}, [even]{.other-sense} allowing infinite @{term:def:free-module/free} @{term:def:rank-of-free-module/ranks}.

Indeed the compatible constant-term maps have @{term:def:kernel-cokernel} $\mathfrak m$ and every element outside it is already a unit in one of the power-series rings. If $x=t^{1/2^j}u\in\mathfrak m$, it is the product of $t^{1/2^{j+1}}$ and $t^{1/2^{j+1}}u$, both in $\mathfrak m$; hence $\mathfrak m^2=\mathfrak m\ne0$. Suppose a @{term:def:minimal-resolution} $F\to k$ exists. Then
$$
\mathfrak m F_0\subseteq\ker\epsilon=\im d_1\subseteq\mathfrak m F_0,
$$
so $F_0/\mathfrak m F_0\cong k$. Since $F_0$ is @{term:def:free-module/free} it has @{term:def:rank-of-free-module/rank} one, and under a @{term:def:based-module} whose @{term:def:abelian-category/image} in $k$ is $1$, $\epsilon:R\to k$ is the residue map. Now $d_1(F_1)=\mathfrak m$, and
$$ d_1(\mathfrak m F_1)=\mathfrak m d_1(F_1)=\mathfrak m^2=\mathfrak m. $$
Given $x\in F_1$, choose $y\in\mathfrak m F_1$ with $d_1(y)=d_1(x)$. Then $x-y\in\ker d_1=\im d_2\subseteq\mathfrak m F_1$, so $F_1=\mathfrak m F_1$. A @{term:def:free-module} of arbitrary @{term:def:rank-of-free-module/rank} reduces to a direct sum of copies of the residue field, one per @{term:def:based-module} element; thus $F_1=0$, contrary to $d_1(F_1)=\mathfrak m\ne0$.

:::

## Derived functors, Ext, and Tor {#sec-derived-functors}

::: {.definition #def:derived-functor title="Left and right derived functors" defines="left derived functors; l-i-f|$L_iF$; right derived functors; r-i-f|$R^iF$"}

Let $F\colon\mca\to\mathcal B$ be a @{term:def:exact-pair/right-exact} functor of @{term:def:abelian-category/abelian-categories} and let $\mca$ have enough @{term:def:projective-module/projectives} (@def:module-subcategories).
For $A\in\mca$ choose a @{term:def:resolution/projective-resolution} $P\to A$ and set
$$
L_iF(A)=H_i\qty{F(P)}.
$$
A second @{term:def:resolution/projective-resolution} gives a canonically isomorphic object, and the lift of @thm:resolution-comparison makes each $L_iF$ a functor $\mca\to\mathcal B$ [@Wei94, §2.4, Lem. 2.4.1, Lem. 2.4.4].
For a @{term:def:exact-pair/left-exact} $F$ and an $\mca$ with enough @{term:def:injective-map/injectives}, the @{term:def:derived-functor/right-derived-functors} $R^iF$ are defined dually from [injective]{.other-sense} resolutions [@Wei94, §2.5].
:::

::: {.definition #def:ext-tor title="Ext and Tor" defines="Ext; ext-i-r|$\Ext^i_R$; Tor; tor-r-n|$\Tor^R_n$"}

For $R$-modules $A$ and $B$, define @{term:def:ext-tor} and @{term:def:ext-tor/tor} by
$$
\Ext^i_R(A,B)=R^i\Hom_R(A,-)(B),
\qquad
\Tor^R_n(A,B)=L_n(-\tensor_RB)(A)
$$
[@Wei94, Def. 2.5.2, Def. 2.6.4].
Then $\Ext^0_R(A,B)=\Hom_R(A,B)$ and $\Tor^R_0(A,B)\cong A\tensor_RB$, and $\Tor^R_n(A,B)=H_n(P\tensor_RB)$ for a @{term:def:resolution/projective-resolution} $P\to A$ [@Wei94, §2.6].
Resolving either variable gives the same result:
$$
L_*(A\tensor_R-)(B)\cong L_*(-\tensor_RB)(A)
$$
[@Wei94, §2.7].
For @{term:def:projective-module/projective} $A$, $\Tor^R_n(A,B)=0$ for $n\ne0$ [@Wei94, §2.6] and $\Ext^i_R(A,B)=0$ for $i\ne0$ [@Wei94, §2.5].

For a @{term:def:lattice/lattice} $L$, projectivity kills $\Tor^R_1(L,K/R)$ and keeps $\Hom_R(L,-)$ @{term:def:exact-complex/exact} on the coefficient sequence
$$
0\to R\to K\to K/R\to0.
$$
:::
