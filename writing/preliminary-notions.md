# Preliminary notions {#sec-preliminary-notions}

::: {.definition #def:closed-subset title="Closed subset" defines="closed subset; closed set; closed subsets; closed; closed sets"}
A subset $A$ of a topological space $X$ is @{term:def:closed-subset/closed} if $X-A$ is open [@Mun00, §17].
:::

::: {.definition #def:locally-closed-subset title="Locally closed subset" defines="locally closed subset; locally closed"}
A subset of a topological space is @{term:def:locally-closed-subset/locally-closed} if it is an open subset of its closure, or, equivalently, if it is the intersection of an open set with a @{term:def:closed-subset/closed-set} (see [@Har77, Chapter I, Ex. 3.10]).
:::

::: {.definition #def:irreducible-closed-subset title="Irreducible closed subset" defines="irreducible closed subset; irreducible subset; irreducible; irreducible closed subsets"}
A nonempty subset $Y$ of a topological space $X$ is @{term:def:irreducible-closed-subset/irreducible} if it cannot be expressed as the union $Y=Y_1\cup Y_2$ of two proper subsets, each one of which is @{term:def:closed-subset/closed} in $Y$. The empty set is not @{term:def:irreducible-closed-subset/irreducible} (see [@Har77, Chapter I, §1]). An @{term:def:irreducible-closed-subset} of $X$ is a @{term:def:closed-subset} of $X$ that is @{term:def:irreducible-closed-subset/irreducible}.
:::

::: {.definition #def:closed-analytic-subset title="Closed analytic subset" defines="closed analytic subset; analytic subset; closed analytic subsets; analytic subsets"}
Let $X$ be a complex manifold and let $Z\subset X$ be a @{term:def:closed-subset}. Then $Z$ is an @{term:def:closed-analytic-subset/analytic-subset} of $X$ if $X$ admits a covering by open sets $U\subset X$ such that $U\cap Z$ is the zero locus of holomorphic functions $f_1,\dots,f_N\in\Gamma(U,\mathcal O_U)$ [@Voi07a, §11.1.1, Def. 11.2].
:::

::: {.definition #def:closed-subscheme title="Closed immersion and closed subscheme" defines="closed subscheme; closed immersion; closed immersions"}
A @{term:def:closed-subscheme/closed-immersion} is a @{term:def:cells/morphism} $f\colon Y\to X$ of @{term:def:scheme-as-lrs/schemes} such that $f$ induces a homeomorphism of $\operatorname{sp}(Y)$ onto a @{term:def:closed-subset} of $\operatorname{sp}(X)$, and the induced map $f^\#\colon\mathcal O_X\to f_*\mathcal O_Y$ of sheaves on $X$ is surjective. A @{term:def:closed-subscheme} of a @{term:def:scheme-as-lrs/scheme} $X$ is an @{term:def:equivalence-relation/equivalence-class} of @{term:def:closed-subscheme/closed-immersions}, where $f\colon Y\to X$ and $f'\colon Y'\to X$ are equivalent if there is an @{term:def:isomorphism-of-objects/isomorphism} $i\colon Y'\to Y$ with $f'=f\circ i$ [@Har77, Chapter II, §3].
:::

::: {.definition #def:base-scheme title="Scheme over a base scheme" defines="base scheme; scheme-over-s|scheme over $S$; s-morphism|$S$-morphism; base; base change; fibre; fiber; geometric fibre; geometric fiber; fibre product; fiber product; fibers; fibres; fibre products; initial-fibre|Fibre; base changes; geometric fibres; bases; initial-base-change|Base change; base schemes; horizontal; structure map; horizontal sections; initial-fibres|Fibres"}
Let $S$ be a fixed @{term:def:scheme-as-lrs/scheme}. A @{term:def:base-scheme/scheme-over-s} is a @{term:def:scheme-as-lrs/scheme} $X$ together with a @{term:def:cells/morphism} $X\to S$. If $X$ and $Y$ are @{term:def:scheme-as-lrs/schemes} over $S$, a @{term:def:cells/morphism} of $X$ to $Y$ as @{term:def:scheme-as-lrs/schemes} over $S$, also called an @{term:def:base-scheme/s-morphism}, is a @{term:def:cells/morphism} $f\colon X\to Y$ compatible with the given @{term:def:cells/morphisms} to $S$ [@Har77, Chapter II, §3]. The @{term:def:scheme-as-lrs/scheme} $S$ is the @{term:def:base-scheme}, as in [@Har77, Chapter II, §3, base extension].

For $S'\to S$, the @{term:def:base-scheme/base-change} of $X$ to $S'$ is the @{term:def:base-scheme/fibre-product} $X\times_S S'\to S'$ of @def:pullback-square.
For $s\in S$ take $S'=\Spec\kappa(s)$ to obtain the @{term:def:base-scheme/fibre} $X_s$. Taking $S'$ to be the spectrum of an @{term:def:algebraically-closed-field/algebraically-closed} extension of $\kappa(s)$ gives a @{term:def:base-scheme/geometric-fibre} over $s$, as in [@Har77, Ch. II, §3].

For $X\to S$ with $S$ integral, an @{term:def:irreducible-closed-subset/irreducible} component of a divisor on $X$ is @{term:def:base-scheme/horizontal} if it dominates $S$. A divisor is @{term:def:base-scheme/horizontal} if all its components are @{term:def:base-scheme/horizontal}.
:::

::: {.definition #def:flat-morphism title="Flatness over a base" defines="flat morphism; flat; initial-flat|Flat"}
Let $f\colon X\to S$ be a @{term:def:cells/morphism} of @{term:def:scheme-as-lrs/schemes}. A quasi-coherent sheaf $\mathcal F$ on $X$ is @{term:def:flat-morphism/flat} over $S$ if, for each $x\in X$, tensoring with $\mathcal F_x$ over $\mathcal O_{S,f(x)}$ [preserves]{.other-sense} injections. The map $f$ is a @{term:def:flat-morphism} if $\mathcal O_X$ has this property [@stacks-01U3]. For a @{term:def:cells/morphism} of algebraic spaces, test flatness on étale charts of the @{term:def:codomain-of-a-map/source} and @{term:def:codomain-of-a-map/target} (see [@stacks-03MK]).
:::

::: {.definition #def:finite-presentation-of-morphism title="Finite presentation over a base" defines="finite presentation; locally of finite presentation; finitely presented; initial-finite-presentation|Finite presentation"}
A @{term:def:cells/morphism} $f\colon X\to S$ of @{term:def:scheme-as-lrs/schemes} is @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation} if every $x\in X$ has an affine neighbourhood $\Spec A$ mapping into an affine open $\Spec R\subseteq S$ such that $A$ has finitely many generators and relations as an $R$-algebra. For algebraic spaces one tests this condition on étale charts. In either case $f$ is @{term:def:finite-presentation-of-morphism/finitely-presented}, or of @{term:def:finite-presentation-of-morphism}, if it also satisfies quasi-compactness and quasi-separatedness [@stacks-01TP; @stacks-03XP].
:::

::: {.definition #def:regular-scheme title="Regular scheme" defines="regular scheme; regular; nonsingular"}
A @{term:def:scheme-as-lrs/scheme} is @{term:def:regular-scheme/regular} if all of its local rings are @{term:def:regular-scheme/regular} local rings [@Har77, Chapter II, Rem. 6.11.1A].
:::

::: {.definition #def:projective-variety title="Projective variety" defines="projective variety; projective algebraic variety; quasi-projective variety; quasiprojective variety; abstract variety; quasi-projective varieties; projective; initial-projective|Projective"}
Let $k$ be an @{term:def:algebraically-closed-field}. A @{term:def:projective-variety} is an @{term:def:irreducible-closed-subset/irreducible} algebraic set in $\mathbf P^n$, with the induced topology. An open subset of a @{term:def:projective-variety} is a @{term:def:projective-variety/quasi-projective-variety}, as in [@Har77, Chapter I, §2]. An @{term:def:projective-variety/abstract-variety} is an integral separated @{term:def:scheme-as-lrs/scheme} of finite type over $k$. The varieties of Chapter I of [@Har77] are identified with their associated @{term:def:scheme-as-lrs/schemes}, which are abstract varieties [@Har77, Chapter II, §4, Def. and Rem. 4.10.1].
:::

::: {.definition #def:closed-subvariety title="Closed subvariety" defines="closed subvariety; subvariety; reduced induced closed subscheme structure"}
If $X$ is a @{term:def:projective-variety/quasi-projective-variety} and $Y\subset X$ is an @{term:def:irreducible-closed-subset/irreducible} @{term:def:locally-closed-subset}, then $Y$ with the induced structure is a @{term:def:closed-subvariety/subvariety} of $X$ [@Har77, Chapter I, Ex. 3.10]. It is a @{term:def:closed-subvariety} if $Y$ is a @{term:def:closed-subset} of $X$. For a @{term:def:closed-subset} $Y$ of a @{term:def:scheme-as-lrs/scheme} $X$, the smallest of the @{term:def:closed-subscheme} structures on $Y$ is the @{term:def:closed-subvariety/reduced-induced-closed-subscheme-structure}, as in [@Har77, Chapter II, Example 3.2.6].
:::

::: {.definition #def:relative-evaluation title="Evaluation and base change of sections" defines="evaluation map; evaluation; commutes; initial-evaluation|Evaluation"}

For a @{term:def:cells/morphism} $f\colon X\to S$ of ringed spaces and an $\mathcal O_X$-module $\mathcal F$, the @{term:def:relative-evaluation} is the counit
$$
f^*f_*\mathcal F\longrightarrow\mathcal F
$$
of the @{term:def:adjunction} $f^*\dashv f_*$. It sends $a\otimes s$ locally to $a\,s$. On a variety over a field this evaluates global sections.

For a @{term:def:base-scheme/base-change} $g\colon S'\to S$ write $X'=X\times_S S'$ with projections $g'\colon X'\to X$ and $f'\colon X'\to S'$. Pulling back @{term:def:relative-evaluation/evaluation} along $g'$ and taking its @{term:def:adjunction/adjoint} gives
$$
g^* f_*\mathcal F\longrightarrow f'_*g'^*\mathcal F.
$$
We say that formation of $f_*\mathcal F$ @{term:def:relative-evaluation/commutes} with this @{term:def:base-scheme/base-change} if the displayed map is an @{term:def:isomorphism-of-objects/isomorphism}. For other constructions the same phrase means that the natural map comparing the two orders of construction and @{term:def:base-scheme/base-change} is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.definition #def:finite-locally-free-module title="Locally free and finite locally free module" defines="finite locally free module; finite locally free; locally free module; locally free sheaf; locally free; invertible sheaf; invertible; rank; fiber; fibers; fibre; ranks"}
Let $(X,\mathcal O_X)$ be a ringed space and let $\mathcal F$ be a sheaf of $\mathcal O_X$-modules. Then $\mathcal F$ is @{term:def:finite-locally-free-module/locally-free} if for every point $x\in X$ there exist a set $I$ and an open neighbourhood $x\in U\subset X$ such that $\mathcal F|_U$ is isomorphic to $\bigoplus_{i\in I}\mathcal O_X|_U$ as an $\mathcal O_X|_U$-module. It is @{term:def:finite-locally-free-module/finite-locally-free} if the [index]{.other-sense} sets $I$ can be chosen finite [@The25, Definition 17.14.1, Tag 01C6].
For a @{term:def:finite-locally-free-module/locally-free} $\mathcal O_X$-module on a @{term:def:scheme-as-lrs/scheme}, the @{term:def:finite-locally-free-module/rank} at $x$ is the dimension of its @{term:def:base-scheme/fibre} over $\kappa(x)$. This is the size of a local @{term:def:based-module} at $x$. A @{term:def:finite-locally-free-module/locally-free-module} of @{term:def:finite-locally-free-module/rank} one is an @{term:def:finite-locally-free-module/invertible-sheaf} or line bundle.
:::

::: {.definition #def:ample-line-bundle title="Ample and relatively ample line bundles" defines="ample; relatively ample; very ample; ample line bundle; ample class; initial-very-ample|Very ample; ample classes; initial-ample|Ample"}
A line bundle $L$ on a @{term:def:scheme-as-lrs/scheme} $X$ is @{term:def:ample-line-bundle} if $X$ is quasi-compact and admits a cover by affine opens $X_s$ on which a section $s$ of some $L^{\otimes n}$, $n>0$, does not vanish. Here $X_s$ is the entire nonvanishing locus of $s\in\Gamma(X,L^{\otimes n})$ [@stacks-01PS]. A Cartier divisor is @{term:def:ample-line-bundle} when its associated line bundle is @{term:def:ample-line-bundle}. Its numerical class is then an @{term:def:ample-line-bundle/ample-class}.

For $f\colon X\to S$, call $L$ @{term:def:ample-line-bundle/relatively-ample} if $f$ is quasi-compact and $L$ is @{term:def:ample-line-bundle} over every affine open of $S$. It is @{term:def:ample-line-bundle/very-ample} over $S$ if an immersion $i\colon X\to\mathbf P_S(\mathcal E)$ over $S$ for some quasi-coherent $\mathcal E$ gives $L\simeq i^*\mathcal O(1)$ [@stacks-01VH; @stacks-01VM]. For algebraic spaces, relative ampleness requires that $f$ be @{term:def:representable-morphism/representable} by @{term:def:scheme-as-lrs/schemes} and that the line bundle be @{term:def:ample-line-bundle/relatively-ample} after every @{term:def:base-scheme/base-change} by a @{term:def:scheme-as-lrs/scheme} (see [@stacks-0D30]).
:::

::: {.definition #def:orbifold-quotient-structure title="Quotient orbifold structure" defines="orbifold quotient structure; quotient orbifold structure; quotient orbifold"}
Let $M$ be a manifold and let $\Gamma$ be a @{term:def:group/group} acting properly discontinuously on $M$. The @{term:def:orbifold-quotient-structure/quotient-orbifold-structure} on $M/\Gamma$ has the following charts. For $x\in M/\Gamma$, choose $\tilde x\in M$ over $x$, let $I_x$ be the isotropy @{term:def:group/group} of $\tilde x$, and choose a neighbourhood $\widetilde U_x$ of $\tilde x$ invariant by $I_x$ and disjoint from its translates by the elements of $\Gamma$ not in $I_x$. The projection of $U_x=\widetilde U_x/I_x$ to $M/\Gamma$ is a homeomorphism onto its @{term:def:codomain-of-a-map/image}. The cover $\{U_x\}$, augmented by its finite intersections, gives $M/\Gamma$ the structure of an orbifold [@Thu79, Prop. 13.2.1].
:::

::: {.definition #def:path-connectedness title="Path and path-connectedness" defines="path; path-connectedness; unhyphenated|path connected; path-connected; contractible; sphere; paths; spheres; initial-path|Path"}
A @{term:def:path-connectedness} in a topological space $X$ from $p$ to $q$ is a continuous map $f\colon[0,1]\to X$ with $f(0)=p$ and $f(1)=q$. The space $X$ is @{term:def:path-connectedness/unhyphenated} if for all $p,q\in X$ there is a @{term:def:path-connectedness} in $X$ from $p$ to $q$ [@Lee11, Chapter 4].

A space $X$ is @{term:def:path-connectedness/contractible} if the identity map is homotopic to a constant map. An $n$-dimensional @{term:def:path-connectedness/sphere} is a space homeomorphic to $\{x\in\mathbb R^{n+1}:\sum_i x_i^2=1\}$.
:::

For $n\geq1$ the two hemispheres are the [cones]{.other-sense} on the equator, giving the suspension description of @def:spheres.

::: {.definition #def:based-loop title="Loop and base point" defines="loop; based loop; base point of a loop; loops; based; base point; loop-based-at-x-0|loop based at $x_0$"}
A @{term:def:based-loop} in a topological space $X$ is a @{term:def:path-connectedness} $f\colon[0,1]\to X$ with $f(0)=f(1)=x_0$. The common endpoint $x_0$ is its @{term:def:based-loop/base-point}, and $f$ is a @{term:def:based-loop/loop-based-at-x-0}. The set of homotopy classes, relative to the endpoints, of @{term:def:based-loop/loops} @{term:def:based-loop/based} at $x_0$ is the fundamental @{term:def:group/group} $\pi_1(X,x_0)$ [@Hat02, Chapter 1, §1.1].
:::

::: {.definition #def:projective-morphism-of-schemes title="Projective space and projective morphism" defines="projective space; projective-n-space|projective $n$-space; projective morphism of schemes; projective morphism; projective-n-space-over-y|projective $n$-space over $Y$; projective; projective spaces"}
For a @{term:def:scheme-as-lrs/scheme} $Y$, @{term:def:projective-morphism-of-schemes/projective-n-space-over-y} is $\mathbf P^n_Y=\mathbf P^n_{\mathbf Z}\times_{\operatorname{Spec}\mathbf Z}Y$. A @{term:def:cells/morphism} $f\colon X\to Y$ of @{term:def:scheme-as-lrs/schemes} is @{term:def:projective-morphism-of-schemes/projective} if it factors as a @{term:def:closed-subscheme/closed-immersion} $X\to\mathbf P^n_Y$ for some $n$ followed by the projection $\mathbf P^n_Y\to Y$ [@Har77, Chapter II, §4].
:::

::: {.definition #def:projective-action title="The projective action of a linear group" defines="projective action; projective image; projective kernel; projective monodromy; projective"}
A linear @{term:def:permutation-representation/representation} $\rho\colon G\to\GL(V)$ on a nonzero finite-dimensional vector space induces a @{term:def:projective-action} on $\PP(V)$ by $g[v]=[\rho(g)v]$. Its @{term:def:projective-action/projective-image} and @{term:def:projective-action/projective-kernel} are the @{term:def:codomain-of-a-map/image} and @{term:def:kernel-cokernel} of the composite $G\to\GL(V)\to\PGL(V)$. The @{term:def:kernel-cokernel} consists of those $g$ for which $\rho(g)$ is scalar. For a @{term:def:transport-and-monodromy/monodromy-representation} the induced action is its @{term:def:projective-action/projective-monodromy}.
:::

::: {.definition #def:degree-of-finite-morphism title="Degree of a finite morphism of curves" defines="degree of a finite morphism; degree of a finite morphism of curves; degree; degrees; initial-degree|Degree"}
Let $f\colon X\to Y$ be a finite dominant @{term:def:cells/morphism} of integral curves and $K(X),K(Y)$ their function fields. The @{term:def:degree-of-finite-morphism/degree} of $f$ is the field-extension @{term:def:degree-of-finite-morphism/degree} $[K(X):K(Y)]$ (@def:degree-of-field-extension) [@Har77, Chapter II, §6].
More generally, for a dominant @{term:def:cells/morphism} of integral @{term:def:scheme-as-lrs/schemes} locally of finite type with finite extension of function fields, we use the same formula for the generic @{term:def:degree-of-finite-morphism/degree} (see [@stacks-02NV, Definition 29.52.8]). For a @{term:def:finite-locally-free-module/finite-locally-free} @{term:def:cells/morphism} the @{term:def:degree-of-finite-morphism/degree} is the @{term:def:finite-locally-free-module/rank} of $f_*\mathcal O_X$ when this @{term:def:finite-locally-free-module/rank} is constant [@stacks-02K9, Definition 29.49.1].
:::

::: {.definition #def:regular-singular-point title="Linear ordinary differential equation and regular singular point" defines="ordinary differential equation; linear ordinary differential equation; regular singular point; regular singularity"}
Let $U$ be an open neighbourhood of $0$ in $\mathbf C$. A @{term:def:regular-singular-point/linear-ordinary-differential-equation} of order $n$ with coefficients holomorphic on $U-\{0\}$ is an equation
$$y^{(n)}+\sum_{i=0}^{n-1}a_i(x)\,y^{(i)}=0,$$
with each $a_i$ holomorphic on $U-\{0\}$. The point $0$ is a @{term:def:regular-singular-point/regular-singular-point} of the equation if the functions $x^{n-i}a_i(x)$ are holomorphic at $0$. Equivalently, after multiplication by $x^n$ the equation takes the form $(x\tfrac{d}{dx})^ny+\sum_{i=0}^{n-1}b_i(x)(x\tfrac{d}{dx})^iy=0$ with every $b_i$ holomorphic at $0$ [@Del70, Chapter II, §1, 1.1].
:::

::: {.definition #def:algebraic-monodromy-group title="Algebraic monodromy group" defines="algebraic monodromy group"}
For a family of polarized @{term:def:k3-surface/k3-surfaces} over $S$ with @{term:def:transport-and-monodromy/monodromy-representation} $\rho\colon\pi_1(S,t)\to\mathrm O(H^2(X_t,\mathbb Q))$, the @{term:def:algebraic-monodromy-group} is the Zariski closure $\overline{\mathrm{Im}(\rho)}\subset\mathrm O(H^2(X_t,\mathbb Q))$ [@Huy16, Chapter 4, §4.3].
:::

::: {.definition #def:pullback-of-local-system title="Inverse image of a sheaf and pullback of a local system" defines="inverse image sheaf; pullback of a sheaf; pullback of a local system; inverse image; pullback; initial-pullback|Pullback; initial-pullback-of-a-local-system|Pullback of a local system"}
Let $\pi\colon X\to Y$ be a continuous map and $\mathcal F$ a sheaf on $Y$. The @{term:def:pullback-of-local-system/inverse-image} (@{term:def:pullback-square}) $\pi^{-1}\mathcal F$ is the sheaf associated to the presheaf $U\mapsto\varinjlim_{\pi(U)\subset V}\mathcal F(V)$, with the @{term:def:limit/colimit} taken over open $V\subset Y$ containing $\pi(U)$ [@Voi07a, §5.3.2]. Its @{term:def:stalk/stalk} at $x\in X$ is the @{term:def:stalk/stalk} $\mathcal F_{\pi(x)}$. For a local system $\mathcal F$ on $Y$, locally isomorphic to a constant sheaf of @{term:def:stalk/stalk} $G$ [@Voi07a, Definition 9.8], the @{term:def:pullback-of-local-system/pullback} $\pi^{-1}\mathcal F$ is again a local system of @{term:def:stalk/stalk} $G$: if $\mathcal F|_V\cong\underline G_V$, then $\pi^{-1}\mathcal F|_{\pi^{-1}V}\cong\underline G_{\pi^{-1}V}$, since $\pi^{-1}$ takes the constant sheaf to the constant sheaf.
:::

::: {.definition #def:primitive-cohomology title="Primitive cohomology" defines="primitive cohomology; primitive-cohomology-of-a-kahler-manifold|primitive cohomology of a Kähler manifold; primitive"}
Let $X$ be a compact Kähler manifold (@def:calculus-kahler) of complex dimension $n$, and let $L\colon H^k(X,\mathbb R)\to H^{k+2}(X,\mathbb R)$ be the Lefschetz operator, cup product with the class of the Kähler form. For $k\le n$ the @{term:def:primitive-cohomology} is
$$H^k(X,\mathbb R)_{\mathrm{prim}}=\operatorname{Ker}\qty{L^{n-k+1}\colon H^k(X,\mathbb R)\to H^{2n-k+2}(X,\mathbb R)}$$
[@Voi07a, §6.2.3]. For a smooth complex @{term:def:projective-variety} with a chosen embedding $j:X\hookrightarrow\PP^N$, one may take the Kähler class to be the hyperplane class $h=c_1(j^*\mathcal O_{\PP^N}(1))$. With this choice, for $n=2$ and $k=2$, @{term:def:primitive-cohomology} is the @{term:def:orthogonal-complement/orthogonal-complement} of $h$ for the intersection form.
:::

::: {.definition #def:split-torus title="Split torus" defines="split torus; f-split-torus|$F$-split torus; torus; f-split|$F$-split"}
Let $F$ be a subfield of the @{term:def:algebraically-closed-field} $k$. An $F$-torus is an $F$-group that is a @{term:def:split-torus/torus}, that is, isomorphic over $k$ to a product $\mathbf G_m^n$. An $F$-torus $T$ that is $F$-isomorphic to some @{term:def:group/group} $\mathbf D_n$ of [invertible]{.other-sense} diagonal $n\times n$ matrices, that is, to $\mathbf G_m^n$, is @{term:def:split-torus/f-split}, as in [@Spr09, §3.2, paragraph preceding Proposition 3.2.12]. Equivalently, all characters of $T$ are defined over $F$ [@Spr09, Proposition 3.2.12 (i)].
:::
