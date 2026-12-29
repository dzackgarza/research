# Module pairings and perfect duality {#sec-module-pairings}

Fix a @{term:def:operation-axioms/commutative} ring $R$. The tensor product, @{term:def:closed-monoidal/internal-hom-ce95993}, and duality of $R\text{-}\mathbf{Mod}$ are those of @def:closed-monoidal and @def:dualizable-object.

## Pairings of two modules {#sec-general-pairings}

::: {.definition #def:module-pairing title="Bilinear pairings with general source and value modules" defines="$R$-bilinear pairing; pair-r-w-a-b|$\operatorname{Pair}_{R,W}(A,B)$; category of pairings; pair-r-w|$\mathbf{Pair}_{R,W}$"}
For $A,B,W\in R\text{-}\mathbf{Mod}$, an @{term:def:module-pairing} of $A$ and $B$ with values in $W$ is a @{term:def:cells/morphism}
$$
b\colon A\tensor_R B\longrightarrow W
$$
in $R\text{-}\mathbf{Mod}$. Such pairings form the $R$-module
$$
\operatorname{Pair}_{R,W}(A,B)
\definedas
\Hom_R(A\tensor_RB,W).
$$
Precomposition with $f\tensor_Rg$ for $f\colon A'\too A$ and $g\colon B'\too B$ makes $\operatorname{Pair}_{R,W}$ a contravariant functor on $R\text{-}\mathbf{Mod}\times R\text{-}\mathbf{Mod}$.

The fixed-value @{term:def:module-pairing/category-of-pairings} $\mathbf{Pair}_{R,W}$ has objects $(A,B,b)$ and @{term:def:cells/morphisms}
$$
(f,g)\colon(A,B,b)\too(A',B',b')
$$
satisfying $b=b'\circ(f\tensor_Rg)$. @{term:def:pullback-square/initial-pullback} along the diagonal (@def:diagonal-morphism) $M\mapsto(M,M)$ gives the bilinear-form presheaf $\Bil_{R,W}$ of @def:form-presheaves. A pairing of two possibly different modules does not require symmetry or a choice of identification between them.
:::

::: {.definition #def:pairing-adjoints title="The adjoints and their exact sequences" defines="left adjoint; right adjoint; b-ell|$b^\ell$; b-r|$b^r$; left radical; right radical; radic-ell-b|$\radic_\ell(b)$; radic-r-b|$\radic_r(b)$; left coradical; right coradical; corad-ell-b|$\operatorname{corad}_\ell(b)$; corad-r-b|$\operatorname{corad}_r(b)$; left nondegenerate pairing; right nondegenerate pairing; nondegenerate pairing; perfect pairing; radicals; coradical; nondegenerate; perfect; radical; right radicals; adjoint; adjoints; right adjoints"}
For $b\colon A\tensor_RB\too W$, the tensor–Hom @{term:def:adjunction} gives the @{term:def:pairing-adjoints} $b^\ell$ and the @{term:def:pairing-adjoints/right-adjoint} $b^r$
$$
\begin{aligned}
b^\ell\colon A&\longrightarrow\Hom_R(B,W),
&x&\longmapsto(y\mapsto b(x,y)),\\
b^r\colon B&\longrightarrow\Hom_R(A,W),
&y&\longmapsto(x\mapsto b(x,y)).
\end{aligned}
$$
The @term:def:pairing-adjoints/left-radical, @term:def:pairing-adjoints/right-radical, @term:def:pairing-adjoints/left-coradical, and @term:def:pairing-adjoints/right-coradical are the @{term:def:kernel-cokernel/kernels} and @{term:def:kernel-cokernel/cokernels} in the @{term:def:exact-pair/exact-sequences} in $R\text{-}\mathbf{Mod}$
$$
\begin{aligned}
0&\too\radic_\ell(b)\too A\xrightarrow{b^\ell}\Hom_R(B,W)
\twoheadrightarrow\operatorname{corad}_\ell(b)\too0,\\
0&\too\radic_r(b)\too B\xrightarrow{b^r}\Hom_R(A,W)
\twoheadrightarrow\operatorname{corad}_r(b)\too0.
\end{aligned}
$$
The pairing is a @{term:def:pairing-adjoints/left-nondegenerate-pairing} when $\radic_\ell(b)=0$, a @{term:def:pairing-adjoints/right-nondegenerate-pairing} when $\radic_r(b)=0$, and a @{term:def:pairing-adjoints/nondegenerate-pairing} when both @{term:def:pairing-adjoints/radicals} vanish. It is a @{term:def:pairing-adjoints/perfect-pairing} when $b^\ell$ and $b^r$ are @{term:def:isomorphism-of-objects/isomorphisms}, equivalently when all four @{term:def:kernel-cokernel} and @{term:def:kernel-cokernel/cokernel} obstructions vanish.
:::

::: {.proposition #prop:perfect-pairing-projective title="Perfectness on finitely generated projective modules"}
Suppose $A$ and $B$ are @{term:def:finitely-generated-projective-module} and $W=R$. Then $b^\ell$ is an @{term:def:isomorphism-of-objects/isomorphism} if and only if $b^r$ is an @{term:def:isomorphism-of-objects/isomorphism}; either condition is equivalent to perfectness.

The @{term:def:dualizable-object/evaluation} pairing
$$
\operatorname{ev}_A\colon A^\vee\tensor_RA\longrightarrow R,
\qquad A^\vee\definedas\Hom_R(A,R),
$$
is a @{term:def:pairing-adjoints/perfect-pairing} for every @{term:def:finitely-generated-projective-module} $A$.
:::

::: {.proof}
@{term:def:finitely-generated-projective-module/initial-finitely-generated-projective} modules are @{term:def:dualizable-object}, and the biduality @{term:def:cells/morphism} $B\longrightarrow B^{\vee\vee}$ is an @{term:def:isomorphism-of-objects/isomorphism} by @prop:projective-dualizable. The @{term:def:pairing-adjoints/right-adjoint} is the composite
$$
B\xrightarrow{\sim}B^{\vee\vee}
\xrightarrow{(b^\ell)^\vee}A^\vee.
$$
Thus $b^\ell$ is @{term:def:equivalence-of-categories/invertible} precisely when $b^r$ is. For $b=\operatorname{ev}_A$, the @{term:def:pairing-adjoints} is $\id_{A^\vee}$ and the @{term:def:pairing-adjoints/right-adjoint} is the biduality @{term:def:isomorphism-of-objects/isomorphism} $A\xrightarrow{\sim}A^{\vee\vee}$.
:::

## Orthogonality for pairings {#sec-pairing-orthogonality}

::: {.definition #def:general-pairing-orthogonals title="The two orthogonal-complement functors" defines="right orthogonal complement of a pairing; left orthogonal complement of a pairing; right-orthogonal-complement|right orthogonal complement; left-orthogonal-complement|left orthogonal complement"}
Fix $b\colon A\tensor_RB\too W$. For a monomorphism $i\colon S\injects A$, the @{term:def:general-pairing-orthogonals/right-orthogonal-complement} is the @{term:def:kernel-cokernel} of
$$
B\xrightarrow{b^r}\Hom_R(A,W)
\xrightarrow{\Hom_R(i,W)}\Hom_R(S,W).
$$
For a monomorphism $j\colon T\injects B$, the @{term:def:general-pairing-orthogonals/left-orthogonal-complement} is the @{term:def:kernel-cokernel} of
$$
A\xrightarrow{b^\ell}\Hom_R(B,W)
\xrightarrow{\Hom_R(j,W)}\Hom_R(T,W).
$$
These yield order-reversing functors between the two module-subobject @{term:def:preorder-category/posets} of @def:subobject-relation. They satisfy the @{term:def:galois-connection/galois-connection}
$$
S\subseteq{}^{\perp_A}T
\quad\Longleftrightarrow\quad
T\subseteq S^{\perp_B}.
$$
For $A=B=M$ and $b$ @{term:def:form-axioms/symmetric}, the two constructions agree with the orthogonal-complement functor of @prop:orthogonal-galois-connection.
:::

::: {.proposition #prop:pairing-duality-base-change title="Flat base change of adjoints and radicals"}
Let $\varphi\colon R\too S$ be a homomorphism of @{term:def:operation-axioms/commutative} rings and suppose $A,B$ are @{term:def:finitely-generated-projective-module} $R$-modules. The base-changed pairing
$$
b_S\colon(S\tensor_RA)\tensor_S(S\tensor_RB)
\longrightarrow S\tensor_RW
$$
has @{term:def:pairing-adjoints/adjoints} canonically isomorphic to $S\tensor_Rb^\ell$ and $S\tensor_Rb^r$. If $S$ is [flat]{.other-sense} over $R$, the two @{term:def:exact-pair/exact-sequences} of @def:pairing-adjoints remain @{term:def:exact-pair/exact} after @{term:def:module-base-change/base-change}, so their @{term:def:kernel-cokernel/kernels} and @{term:def:kernel-cokernel/cokernels} commute with scalar extension. If $S$ is faithfully [flat]{.other-sense}, $b$ is a @{term:def:pairing-adjoints/nondegenerate-pairing}, respectively a @{term:def:pairing-adjoints/perfect-pairing}, if and only if $b_S$ is.
:::

::: {.proof}
Dualizability gives natural @{term:def:isomorphism-of-objects/isomorphisms}
$$
S\tensor_R\Hom_R(A,W)
\xrightarrow{\sim}
\Hom_S(S\tensor_RA,S\tensor_RW)
$$
and the corresponding @{term:def:isomorphism-of-objects/isomorphisms} with $B$. They identify the @{term:def:pairing-adjoints/adjoints} after @{term:def:extension-of-scalars} with the stated tensor products. Flatness @{term:def:preserve-reflect-create/preserves} @{term:def:kernel-cokernel/kernels} and @{term:def:kernel-cokernel/cokernels} of the two [complete]{.other-sense} @{term:def:exact-pair/exact-sequences}. Faithfully [flat]{.other-sense} scalar extension also [reflects]{.other-sense} zero modules, yielding the last [equivalences]{.other-sense}.
:::

## Distributional kernels and pairings {#sec-distributional-kernel-pairings}

::: {.definition #def:distribution-dual title="The space of distributions" defines="distribution; d-prime-u|$\mathcal D'(U)$"}
For an open set $U\subseteq\RR^d$, let $\mathcal D(U)=C_c^\infty(U,\RR)$ with its usual test-function topology. A @{term:def:distribution-dual} on $U$ is a continuous linear functional on $\mathcal D(U)$. Write $\mathcal D'(U)$ for this @{term:def:dualizable-object/dual}. @{term:def:dualizable-object/initial-evaluation} is the pairing $\mathcal D'(U)\times\mathcal D(U)\to\RR$, $(u,f)\mapsto u(f)$ [@Fol99, §9.1].
:::

::: {.construction #cons:kernel-pairing title="The pairing associated to a distributional kernel" defines="pairing associated to a distributional kernel"}
Write $\mu_\RR\colon\RR\times\RR\to\RR$ for multiplication. For $K\in\mathcal D'(U\times U)$ (@def:distribution-dual), define the @{term:cons:kernel-pairing} by
$$
b_K(f,g)=K(f\otimes g),\qquad
(f\otimes g)(x,y)=\mu_\RR(f(x),g(y)),\qquad
(T_K g)(f)=b_K(f,g).
$$
The map $T_K\colon\mathcal D(U)\to\mathcal D'(U)$ is the @{term:def:pairing-adjoints/right-adjoint} of the pairing (@def:pairing-adjoints), with values in the continuous @{term:def:dualizable-object/dual} (@def:distribution-dual). For fixed $g$, the map $f\mapsto f\otimes g$ is continuous: on test functions supported in a fixed compact set, each derivative of $f\otimes g$ is a product of derivatives of $f$ and $g$. Thus $T_Kg$ lies in $\mathcal D'(U)$. The first argument tests the output, and the second is the input (compare [@Kna17, Ch. VIII, §7]).
:::

::: {.example #ex:scalar-kernel-multiplication title="Scalar multiplication inside an integral kernel"}
Fixing $a\in\RR$ in $\mu_\RR$ gives the linear map $M_a=\mu_\RR(a,-)\colon\RR\to\RR$. Let $K\in C_c^\infty(U\times U,\RR)$. For fixed $x,y$, the coefficient $K(x,y)$ is a real number and $M_{K(x,y)}$ acts on the value $g(y)$. The integral operator and its bilinear form are
$$
(A_Kg)(x)=\int_U M_{K(x,y)}(g(y))\,dy,\qquad
b_K(f,g)=\iint_{U\times U}
  \mu_\RR\!\qty{f(x),\mu_\RR(K(x,y),g(y))}\,dx\,dy .
$$
With $(f,h)_{L^2}=\int_U\mu_\RR(f(x),h(x))\,dx$, the distributional operator of @cons:kernel-pairing satisfies $(T_Kg)(f)=(f,A_Kg)_{L^2}$ for the @{term:def:distribution-dual} defined by $K$. Moving $M_{K(x,y)}$ between the two scalar arguments uses commutativity and associativity of $\mu_\RR$. Taking the @{term:def:pairing-adjoints/adjoint} of $A_K$ also exchanges $x$ and $y$. Interchanging integration variables gives $(f,A_Kg)_{L^2}=(A_{K^\top}f,g)_{L^2}$ with $K^\top(x,y)=K(y,x)$.
:::

::: {.question #qst:gram-operator-kernel title="How does a Gram operator generalize to a distributional or algebra-valued kernel?"}
In @cons:kernel-pairing, where does a reference pairing enter if the @{term:def:kernel-cokernel} is to act on functions? Let $\mathcal D(U)$ embed continuously and densely in a real Hilbert space $H$, and let $J\colon H\to H'$ be the Riesz map $Jg(f)=(f,g)_H$. For which $g\in\mathcal D(U)$ is $T_Kg$ continuous for the $H$-norm, and hence the restriction of a unique $Ju$ with $u\in H$?

For an @{term:def:operation-axioms} real algebra $A$ with multiplication $\mu_A$, fixing $a\in A$ gives two operators on $A$, $L_a=\mu_A(a,-)$ and $R_a=\mu_A(-,a)$. For test functions with values in modules over $A$, what replaces the integrand $\mu_\RR(f(x),M_{K(x,y)}(g(y)))$ of @ex:scalar-kernel-multiplication? For $K(x,y)\in A$, which pairing lets the left action on the input move across as a right action on the output test function? If the @{term:def:kernel-cokernel} takes values in a bimodule instead, which map sends its value to an operator between the coefficient modules? Which transpose or @{term:def:ring-with-involution/involution} enters the integral @{term:def:pairing-adjoints/adjoint}?

Research question: [research#880](https://github.com/dzackgarza/research/issues/880).
:::

## Perfectness depends on the value module {#sec-value-module-duality}

::: {.example #ex:pairing-nondegenerate-not-perfect title="Nondegenerate and perfect are distinct"}
The pairing $b\colon\bZ\tensor_\bZ\bZ\too\bZ$ with $b(x,y)=2xy$ has zero left and @{term:def:pairing-adjoints/right-radicals}. Each @{term:def:pairing-adjoints/adjoint} is multiplication by $2$, with nonzero @{term:def:pairing-adjoints/coradical} $\bZ/2\bZ$. Thus it is @{term:def:pairing-adjoints/nondegenerate} but not @{term:def:pairing-adjoints/perfect}.

For the finite module $C_2\definedas\bZ/2\bZ$, the pairing
$$
C_2\tensor_\bZ C_2\too\bQ/\bZ,
\qquad
(\bar a,\bar b)\longmapsto \tfrac{ab}{2}+\bZ
$$
is @{term:def:pairing-adjoints/perfect}: its @{term:def:pairing-adjoints/adjoints} are @{term:def:isomorphism-of-objects/isomorphisms} $C_2\xrightarrow{\sim}\Hom_\bZ(C_2,\bQ/\bZ)$. Hence perfectness is a condition on the two @{term:def:pairing-adjoints/adjoints} with their specified value module, not a freeness condition on the @{term:def:globular-boundary} modules.
:::
