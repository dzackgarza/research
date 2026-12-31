# Morphisms of form modules {#sec-form-morphisms}

Fix a @{term:def:operation-axioms/commutative} ring $R$ and an $R$-module $W$, and use the form category $\mathcal B_{R,W}$ of @def:form-categories.
A @{term:def:cells/morphism} $f\colon(M,b_M)\to(N,b_N)$ of $\mathcal B_{R,W}$ is an $R$-linear map with $f^{*}b_N=b_M$, that is,
$$
b_N\qty{f(x),f(y)}=b_M(x,y)
\qquad(x,y\in M).
$$
For $R$ a Dedekind [domain]{.other-sense}, the @{term:def:lattice/lattice} category $\mathbf{Lat}_R$ of @def:lattice is a @{term:def:property-structure-stuff/replete-full-subcategory} of $\mathcal B_{R,R}$, so its @{term:def:cells/morphisms} are these maps.

## Injectivity {#sec-form-morphisms-injective}

::: {.proposition #prop:form-morphism-injective title="Kernels of form-preserving maps"}

Let $f\colon(M,b_M)\to(N,b_N)$ be a @{term:def:cells/morphism} of $\mathcal B_{R,W}$.
Then $\ker f\iscontainedin\ker b_M^{\sharp}$, with $b_M^{\sharp}$ the @{term:def:pairing-adjoints/adjoint} map of @def:polarization.
If $b_M$ is @{term:def:polarization/nondegenerate} then $f$ is @{term:def:injective-map/injective}.
In particular every @{term:def:cells/morphism} of $\mathbf{Lat}_R^{\mathrm{nd}}$ is @{term:def:injective-map/injective}, hence a monomorphism.
:::

::: {.proof proves="prop:form-morphism-injective"}

For $x\in\ker f$ and every $y\in M$,
$$
b_M(x,y)=b_N\qty{f(x),f(y)}=b_N\qty{0,f(y)}=0,
$$
so $b_M^{\sharp}(x)=0$ and $\ker f\iscontainedin\ker b_M^{\sharp}$.
By @def:polarization, nondegeneracy of $b_M$ is the vanishing of $\ker b_M^{\sharp}$, so a @{term:def:polarization/nondegenerate} @{term:def:globular-boundary} has $\ker f=0$.

The restriction to @{term:def:polarization/nondegenerate} @{term:def:globular-boundary/sources} is necessary, and a @{term:def:lattice/lattice} of @def:lattice need not be one: on $(\bZ,0)$, the @{term:def:lattice/lattice} with zero form, the zero map to itself satisfies $0^{*}0=0$ and is a @{term:def:cells/morphism}, and it is not @{term:def:injective-map/injective}.
A @{term:def:cells/morphism} of $\mathbf{Lat}_R^{\mathrm{nd}}$ is monic in it because its underlying map is @{term:def:injective-map/injective} and the forgetful functor to $R\text{-}\mathbf{Mod}$ is @{term:def:faithful-functor/faithful}.
:::

## Pointwise sums {#sec-sums-of-form-morphisms}

::: {.proposition #prop:sum-of-form-morphisms title="The pullback of a form along a sum"}

Let $f,g\colon(M,b_M)\to(N,b_N)$ be @{term:def:cells/morphisms} of $\mathcal B_{R,W}$ and let $f+g$ be their sum in $\Hom_R(M,N)$.
Then
$$
(f+g)^{*}b_N(x,y)
=2\,b_M(x,y)+b_N\qty{f(x),g(y)}+b_N\qty{g(x),f(y)}.
$$
:::

::: {.proof proves="prop:sum-of-form-morphisms"}

Expanding by bilinearity,
$$
(f+g)^{*}b_N(x,y)=b_N\qty{f(x)+g(x),f(y)+g(y)}
=b_N(fx,fy)+b_N(fx,gy)+b_N(gx,fy)+b_N(gx,gy),
$$
and $b_N(fx,fy)=b_M(x,y)=b_N(gx,gy)$ because $f$ and $g$ are @{term:def:cells/morphisms}.
:::

::: {.example #ex:identity-plus-identity title="A sum of two isometries"}

Let $R=W=\bZ$ and let $(M,b_M)=(N,b_N)=(\bZ,b)$ with $b(x,y)=xy$.
Take $f=g=\id$.
Then $f+g$ is multiplication by $2$ and
$$
(f+g)^{*}b(1,1)=4,\qquad b(1,1)=1,
$$
so $f+g$ is not a @{term:def:cells/morphism} of $\mathcal B_{\bZ,\bZ}$.
:::

## Initial and terminal objects {#sec-form-initial-terminal}

::: {.proposition #prop:form-initial-object title="The zero form module is initial"}

The pair $(0,0)$, with $0$ the zero $R$-module and its unique bilinear form, is an @{term:def:initial-terminal/initial-object} of $\mathcal B_{R,W}$.
For an object $(M,b_M)$, the set $\Hom_{\mathcal B_{R,W}}\qty{(M,b_M),(0,0)}$ has one element if $b_M=0$ and is empty otherwise.
:::

::: {.proof proves="prop:form-initial-object"}

Let $j\colon 0\to M$ and $k\colon M\to0$ be the unique $R$-linear maps; there is exactly one of each, since the zero module is initial and @{term:def:initial-terminal/terminal} in $R\text{-}\mathbf{Mod}$.
The zero module carries exactly one bilinear form, so $j^{*}b_M$ is that form and $j$ is a @{term:def:cells/morphism} $(0,0)\to(M,b_M)$; being the only linear map $0\to M$, it is the only such @{term:def:cells/morphism}.
For the other direction, $k^{*}0=0$ by definition, and $0=b_M$ exactly when $b_M=0$.
So there is exactly one @{term:def:cells/morphism} out of $(0,0)$ into any object, and the pair is initial.
:::

::: {.proposition #prop:summand-functor-no-right-adjoint title="Adjoints of orthogonal sum with a fixed object"}

Let $M=(M,b_M)$ be an object of $\mathcal B_{R,W}$ with $b_M\neq0$ and let $F_M=-\perp M$ be the functor of @def:hyperbolic-stabilization.
Then $F_M$ does not preserve the @{term:def:initial-terminal/initial-object}, so $F_M$ is neither a @{term:def:adjunction/left-adjoint} nor an @{term:def:equivalence-of-objects}.
For $R$ a Dedekind [domain]{.other-sense} and $M$ an $R$-lattice the same holds for $F_M$ on $\mathbf{Lat}_R$; in particular the @{term:def:hyperbolic-stabilization/hyperbolic-stabilization} $S=F_{H(R)}$ has no @{term:def:adjunction/right-adjoint}.
:::

::: {.proof proves="prop:summand-functor-no-right-adjoint"}

By @prop:form-initial-object the pair $(0,0)$ is initial in $\mathcal B_{R,W}$, and it is an $R$-lattice, so it is initial in the @{term:def:subcategory} $\mathbf{Lat}_R$ as well: the unique @{term:def:cells/morphism} out of it is the same map.
Now $0\perp M\cong M$, and $\Hom\qty{M,(0,0)}$ is empty by @prop:form-initial-object, since $b_M\neq0$; an @{term:def:initial-terminal/initial-object} admits a @{term:def:cells/morphism} to every object, so $M$ is not initial, and $F_M$ carries an @{term:def:initial-terminal/initial-object} to a non-initial one.

A @{term:def:adjunction/left-adjoint} @{term:def:preserve-reflect-create/preserves} @{term:def:limit/colimits}, and the @{term:def:initial-terminal/initial-object} is the @{term:def:limit/colimit} of the empty diagram, so a @{term:def:adjunction/left-adjoint} @{term:def:preserve-reflect-create/preserves} @{term:def:initial-terminal/initial-objects}; an @{term:def:equivalence-of-objects} does too, being part of an @{term:def:adjunction/adjoint} @{term:def:equivalence-of-objects}.
Hence $F_M$ is neither.
A functor admits a @{term:def:adjunction/right-adjoint} exactly when it is a @{term:def:adjunction/left-adjoint}, so $F_M$ has no @{term:def:adjunction/right-adjoint} either.
For $S=F_{H(R)}$ the hypothesis is $h_R\neq0$, which holds by @ex:hyperbolic-plane, so $S$ has no @{term:def:adjunction/right-adjoint}.
:::

::: {.theorem #thm:invertible-summand title="Invertible summands and the Witt class"}

Let $R$ be a Dedekind [domain]{.other-sense}.
The zero @{term:def:lattice/lattice} lies in $\mathbf{Lat}_R$ and an @{term:def:orthogonal-sum} of $R$-lattices is an $R$-lattice, so the @{term:def:braided-symmetric/symmetric} monoidal structure of @def:orthogonal-sum restricts to $(\mathbf{Lat}_R,\perp,0)$.

1. The only @{term:def:equivalence-of-categories/invertible} object of $(\mathbf{Lat}_R,\perp,0)$ is the unit, and $[0]=0$ in $W(R)$.

2. If $M$ is a unimodular $R$-lattice with $b_M=0$, then $M=0$.

Consequently a unimodular $M$ with $[M]\neq0$ has $b_M\neq0$, so $F_M$ is not an @{term:def:equivalence-of-objects} of $\mathbf{Lat}_R$ by @prop:summand-functor-no-right-adjoint, while a unimodular $M$ for which $F_M$ is an @{term:def:equivalence-of-objects} has $[M]=0$ and induces the identity on $W(R)$ by @thm:witt-shift-by-summand.
:::

::: {.proof proves="thm:invertible-summand"}

The zero module is @{term:def:finitely-generated-projective-module}, so $(0,0)$ is an $R$-lattice and the unit of the monoidal structure lies in $\mathbf{Lat}_R$; the underlying module of $M\perp N$ is $M\oplus N$ by @def:orthogonal-sum, and a @{term:def:preadditive/biproduct} of @{term:def:finitely-generated-projective-module} modules is @{term:def:finitely-generated-projective-module}, so the @{term:def:orthogonal-sum} of @{term:def:lattice/lattices} is a @{term:def:lattice/lattice}.

For (1), an inverse of $M$ is a @{term:def:lattice/lattice} $N$ with $M\perp N\cong0$.
An @{term:def:isomorphism-of-objects/isomorphism} of @{term:def:lattice/lattices} is in particular an @{term:def:isomorphism-of-objects/isomorphism} of underlying modules, and $M\oplus N=0$ forces $M=0$.
The class of the zero @{term:def:lattice/lattice} is zero in $W(R)$ by @prop:metabolic-witt-trivial, its @{term:def:lagrangian/lagrangian} being $0$.

For (2), if $b_M=0$ then $b_M^{\sharp}=0$, and the zero map is @{term:def:injective-map/injective} only from the zero module, so $M=0$.
:::

::: {.theorem #thm:form-no-terminal title="Terminal objects"}

Suppose $4\cdot1_R\neq0$ in $R$.
Then $\mathcal B_{R,R}$ has no @{term:def:initial-terminal}.
If $R$ is in addition a Dedekind [domain]{.other-sense}, then $\mathbf{Lat}_R$ has no @{term:def:initial-terminal}.
:::

::: {.proof proves="thm:form-no-terminal"}

Write $\langle1\rangle$ for the object $(R,b)$ with $b(x,y)=xy$; it lies in $\mathcal B_{R,R}$, and in $\mathbf{Lat}_R$ when $R$ is a Dedekind [domain]{.other-sense}, $R$ being a @{term:def:finitely-generated-projective-module} module over itself.

An $R$-linear map $u\colon R\to P$ is determined by $p=u(1)$.
If $u$ is a @{term:def:cells/morphism} $\langle1\rangle\to(P,c)$ then $c(u x,u y)=xy$ for all $x,y$, and $x=y=1$ gives $c(p,p)=1$; conversely $c(px,py)=xy\,c(p,p)=xy$ when $c(p,p)=1$.
Hence
$$
\Hom\qty{\langle1\rangle,(P,c)}\;\cong\;\{p\in P\mid c(p,p)=1\},
$$
and this set is [stable]{.other-sense} under $p\mapsto-p$, since $c(-p,-p)=c(p,p)$.

If $(P,c)$ were @{term:def:initial-terminal/terminal}, this hom-set would be a singleton, and in particular nonempty; taking $p$ in it, $-p$ is in it too, so $p=-p$ and $2p=0$.
Then
$$
0=c(2p,2p)=4\,c(p,p)=4\cdot1_R
$$
by bilinearity, against the hypothesis.
For $R$ a Dedekind [domain]{.other-sense} the same argument runs in the @{term:def:subcategory} $\mathbf{Lat}_R$, since $\langle1\rangle$ lies there and a @{term:def:initial-terminal} of $\mathbf{Lat}_R$ would give a singleton hom-set from it.
:::

::: {.theorem #thm:form-not-additive title="Additivity of the form categories"}

Suppose $4\cdot1_R\neq0$.
Then $\mathcal B_{R,R}$ has no @{term:def:preadditive/zero-object}, so it is not additive, and by @def:abelian-category it is not abelian.
For $R$ a Dedekind [domain]{.other-sense} with $4\cdot1_R\neq0$ the same conclusions hold for $\mathbf{Lat}_R$.
:::

::: {.proof proves="thm:form-not-additive"}

An @{term:def:preadditive/additive-category} is an $\mathbf{Ab}$-category with a @{term:def:preadditive/zero-object} and finite products [@Wei94, §A.4, paragraph before Definition A.4.2].
A @{term:def:preadditive/zero-object} is an object that is both initial and @{term:def:initial-terminal/terminal}, so a category with no @{term:def:initial-terminal} has no @{term:def:preadditive/zero-object} and is not additive.
By @thm:form-no-terminal this applies to $\mathcal B_{R,R}$, and to $\mathbf{Lat}_R$ when $R$ is a Dedekind [domain]{.other-sense}, under the hypothesis $4\cdot1_R\neq0$.
An @{term:def:abelian-category} is additive by @def:abelian-category, so neither category is abelian.
:::

## Hypotheses of the homological constructions {#sec-additive-hypotheses}

A @{term:def:chain-complexes} is a family $C_n$ with $d_{n-1}d_n=0$, an equation naming the zero @{term:def:cells/morphism}; the category $\mathbf{Ch}(\mca)$ and its @{term:def:homology/homology} functors are built for $\mca$ additive (@def:preadditive).
Normalization is an intersection of @{term:def:kernel-cokernel/kernels} and the Dold–Kan correspondence is stated for $\mca$ abelian (@thm:dold-kan).
The @{term:def:comonad-resolution/bar-resolution} is the augmented simplicial object of the comonad of an @{term:def:adjunction}, in a module category, and it computes the derived functors of an additive functor out of that category (@def:comonad-resolution).
The @{term:def:projective-module/projective} model structure is stated for bounded-below complexes in an @{term:def:abelian-category} with enough @{term:def:projective-module/projectives} (@thm:projective-model-structure).
A @{term:def:stable-infinity-category/stable} $\infty$-category has a @{term:def:preadditive/zero-object}, and a @{term:def:prespectrum} is a diagram whose off-diagonal values are @{term:def:preadditive/zero-objects}.

::: {.theorem #thm:no-heart title="Hearts of $t$-structures"}

Let $\mcc$ be a @{term:def:stable-infinity-category/stable} $\infty$-category with a $t$-structure and let $\mcc^{\heartsuit}$ be its heart.
Then $\mcc^{\heartsuit}$ is equivalent to the nerve of its @{term:def:model-category/homotopy-category}, and that @{term:def:model-category/homotopy-category} is abelian [@Lur09, Def. 6.11 and Rmk. 6.12].
Consequently, for $R$ with $4\cdot1_R\neq0$, no $t$-structure on a @{term:def:stable-infinity-category/stable} $\infty$-category has heart equivalent to the nerve of $\mathcal B_{R,R}$, or of $\mathbf{Lat}_R$ when $R$ is a Dedekind [domain]{.other-sense}, by @thm:form-not-additive.
:::

::: {.proof proves="thm:no-heart"}

The first two clauses are the cited result [@Lur09, Def. 6.11 and Rmk. 6.12]: the heart of a $t$-structure is equivalent to the nerve of its @{term:def:model-category/homotopy-category}, and that @{term:def:model-category/homotopy-category} is abelian.
Suppose $\mcc^{\heartsuit}\simeq\mathrm N(\mcb)$ with $\mcb$ one of $\mathcal{B}_{R,R}$ or $\mathbf{Lat}_R$; by the first clause $\mcc^{\heartsuit}\simeq\mathrm N(\operatorname{Ho}\mcc^{\heartsuit})$ as well, so $\mathrm N(\mcb)$ is equivalent to the nerve of an @{term:def:abelian-category}.
The nerve is @{term:def:faithful-functor/fully-faithful} (see [@nlab:nerve]), so that @{term:def:equivalence-of-objects} is induced by one of [ordinary]{.other-sense} categories, giving $\mcb\simeq\operatorname{Ho}\mcc^{\heartsuit}$, and being abelian is invariant under @{term:def:equivalence-of-objects}.
Then $\mcb$ would be abelian, which @thm:form-not-additive forbids when $4\cdot1_R\neq0$.
:::

In @sec-stable-duality a form is a @{term:def:cells/morphism} of an @{term:def:preadditive/additive-category}, and the constructions above apply to that category.
