# Calculus on Schemes {#sec-calculus-on-schemes}

We formulate connections, curvature, complex structures, and metrics as maps of sheaves. Much of the material can be found in [@Ram04, Chapters 1, 2, 5–7; @Huy05, §§1.2, 2.6, 3.1, 4.2 and Appendix 4.A]. Relative algebraic differentials are as in [@stacks-08RL].

We use ordinary tensor products and classical schemes. A @{term:def:smooth-manifold/smooth-manifold} $M$ is regarded as the locally ringed space $(M,C^\infty_M)$; manifolds are Hausdorff and second countable. Algebraic base change and smooth complexification are specified separately below.

## Preliminary notions {#sec-calculus-preliminaries}

::: {.definition #def:closed-subset title="Closed subset" defines="closed subset; closed set; closed-sets|closed sets; closed-subsets|closed subsets; closed|closed"}
A subset $A$ of a topological space $X$ is @{term:def:closed-subset/closed} if $X-A$ is open [@Mun00, §17].
:::

::: {.definition #def:locally-closed-subset title="Locally closed subset" defines="locally closed subset; locally closed"}
A subset of a topological space is @{term:def:locally-closed-subset/locally-closed} if it is an open subset of its closure, or, equivalently, if it is the intersection of an open set with a @{term:def:closed-subset/closed-set}&#32;[@Har77, Chapter I, Ex. 3.10].
:::

::: {.definition #def:irreducible-closed-subset title="Irreducible closed subset" defines="irreducible closed subset; irreducible subset"}
A nonempty subset $Y$ of a topological space $X$ is *irreducible* if it cannot be expressed as the union $Y=Y_1\cup Y_2$ of two proper subsets, each one of which is closed in $Y$. The empty set is not irreducible [@Har77, Chapter I, §1]. An @{term:def:irreducible-closed-subset} of $X$ is a @{term:def:closed-subset} of $X$ that is irreducible.
:::

::: {.definition #def:closed-analytic-subset title="Closed analytic subset" defines="closed analytic subset; analytic subset; closed-analytic-subsets|closed analytic subsets; analytic-subsets|analytic subsets"}
Let $X$ be a complex manifold and let $Z\subset X$ be a @{term:def:closed-subset}. Then $Z$ is an @{term:def:closed-analytic-subset/analytic-subset} of $X$ if $X$ admits a covering by open sets $U\subset X$ such that $U\cap Z$ is the zero locus of holomorphic functions $f_1,\dots,f_N\in\Gamma(U,\mathcal O_U)$ [@Voi07a, §11.1.1, Def. 11.2].
:::

::: {.definition #def:closed-subscheme title="Closed immersion and closed subscheme" defines="closed subscheme; closed immersion; closed-immersions|closed immersions"}
A @{term:def:closed-subscheme/closed-immersion} is a morphism $f\colon Y\to X$ of @{term:def:scheme-as-lrs/schemes} such that $f$ induces a homeomorphism of $\operatorname{sp}(Y)$ onto a @{term:def:closed-subset} of $\operatorname{sp}(X)$, and the induced map $f^\#\colon\mathcal O_X\to f_*\mathcal O_Y$ of sheaves on $X$ is surjective. A @{term:def:closed-subscheme} of a scheme $X$ is an @{term:def:equivalence-relation/equivalence-class} of @{term:def:closed-subscheme/closed-immersions}, where $f\colon Y\to X$ and $f'\colon Y'\to X$ are equivalent if there is an isomorphism $i\colon Y'\to Y$ with $f'=f\circ i$ [@Har77, Chapter II, §3].
:::

::: {.definition #def:base-scheme title="Scheme over a base scheme" defines="base scheme; scheme over $S$; $S$-morphism; scheme-over-s|scheme over $S$; s--morphism|$S$-morphism"}
Let $S$ be a fixed @{term:def:scheme-as-lrs/scheme}. A @{term:def:base-scheme/scheme-over-s} is a scheme $X$ together with a morphism $X\to S$. If $X$ and $Y$ are schemes over $S$, a morphism of $X$ to $Y$ as schemes over $S$, also called an @{term:def:base-scheme/s--morphism}, is a morphism $f\colon X\to Y$ compatible with the given morphisms to $S$ [@Har77, Chapter II, §3]. The scheme $S$ is then a @{term:def:base-scheme}: one is interested in the category of schemes over $S$ [@Har77, Chapter II, §3, base extension].
:::

::: {.definition #def:regular-scheme title="Regular scheme" defines="regular scheme; regular|regular"}
A @{term:def:scheme-as-lrs/scheme} is @{term:def:regular-scheme/regular} if all of its local rings are regular local rings [@Har77, Chapter II, Rem. 6.11.1A].
:::

::: {.definition #def:projective-variety title="Projective variety" defines="projective variety; projective algebraic variety; quasi-projective variety; quasiprojective variety; abstract variety; abstract-varieties|abstract varieties; projective-varieties|projective varieties; quasi-projective-varieties|quasi-projective varieties"}
Let $k$ be an @{term:def:algebraically-closed-field}. A @{term:def:projective-variety} is an irreducible (@def:irreducible-closed-subset) algebraic set in $\mathbf P^n$, with the induced topology. An open subset of a @{term:def:projective-variety} is a @{term:def:projective-variety/quasi-projective-variety}&#32;[@Har77, Chapter I, §2]. An @{term:def:projective-variety/abstract-variety} is an integral separated @{term:def:scheme-as-lrs/scheme} of finite type over $k$. The varieties of Chapter I of [@Har77] are identified with their associated schemes, which are @{term:def:projective-variety/abstract-varieties}&#32;[@Har77, Chapter II, §4, Def. and Rem. 4.10.1].
:::

::: {.definition #def:closed-subvariety title="Closed subvariety" defines="closed subvariety; subvariety"}
If $X$ is a @{term:def:projective-variety/quasi-projective-variety} and $Y\subset X$ is an irreducible @{term:def:locally-closed-subset}, then $Y$ with the induced structure is a @{term:def:closed-subvariety/subvariety} of $X$ [@Har77, Chapter I, Ex. 3.10]. It is a @{term:def:closed-subvariety} if $Y$ is a @{term:def:closed-subset} of $X$. For a closed subset $Y$ of a scheme $X$, the smallest of the @{term:def:closed-subscheme} structures on $Y$ is the *reduced induced closed subscheme structure* [@Har77, Chapter II, Example 3.2.6].
:::

::: {.definition #def:finite-locally-free-module title="Locally free and finite locally free module" defines="finite locally free module; finite locally free; locally free module; locally free sheaf; finite-locally-free-modules|finite locally free modules"}
Let $(X,\mathcal O_X)$ be a ringed space and let $\mathcal F$ be a sheaf of $\mathcal O_X$-modules. Then $\mathcal F$ is *locally free* if for every point $x\in X$ there exist a set $I$ and an open neighbourhood $x\in U\subset X$ such that $\mathcal F|_U$ is isomorphic to $\bigoplus_{i\in I}\mathcal O_X|_U$ as an $\mathcal O_X|_U$-module. It is @{term:def:finite-locally-free-module/finite-locally-free} if the @{term:def:index} sets $I$ can be chosen finite [@The25, Definition 17.14.1, Tag 01C6].
:::

::: {.definition #def:orbifold-quotient-structure title="Quotient orbifold structure" defines="orbifold quotient structure; quotient orbifold structure; quotient orbifold"}
Let $M$ be a manifold and let $\Gamma$ be a @{term:def:group/group} acting properly discontinuously on $M$. The @{term:def:orbifold-quotient-structure/quotient-orbifold-structure} on $M/\Gamma$ has the following charts. For $x\in M/\Gamma$, choose $\tilde x\in M$ over $x$, let $I_x$ be the isotropy group of $\tilde x$, and choose a neighbourhood $\widetilde U_x$ of $\tilde x$ invariant by $I_x$ and disjoint from its translates by the elements of $\Gamma$ not in $I_x$. The projection of $U_x=\widetilde U_x/I_x$ to $M/\Gamma$ is a homeomorphism onto its image. The cover $\{U_x\}$, augmented by its finite intersections, gives $M/\Gamma$ the structure of an orbifold [@Thu79, Prop. 13.2.1].
:::

::: {.definition #def:path-connectedness title="Path and path-connectedness" defines="path; path-connectedness; path connected; path-connected; paths|paths; path-connected-00cc88d|path connected; path-connected-c65bf67|path-connected"}
A @{term:def:path-connectedness} in a topological space $X$ from $p$ to $q$ is a continuous map $f\colon[0,1]\to X$ with $f(0)=p$ and $f(1)=q$. The space $X$ is @{term:def:path-connectedness/path-connected-00cc88d} if for all $p,q\in X$ there is a path in $X$ from $p$ to $q$ [@Lee11, Chapter 4].
:::

::: {.definition #def:based-loop title="Loop and base point" defines="loop; based loop; base point of a loop; loops|loops"}
A @{term:def:based-loop} in a topological space $X$ is a @{term:def:path-connectedness} $f\colon[0,1]\to X$ with $f(0)=f(1)=x_0$. The common endpoint $x_0$ is its *base point*, and $f$ is a *loop based at $x_0$*. The set of homotopy classes, relative to the endpoints, of loops based at $x_0$ is the fundamental @{term:def:group/group} $\pi_1(X,x_0)$ [@Hat02, Chapter 1, §1.1].
:::

::: {.definition #def:projective-morphism-of-schemes title="Projective space and projective morphism" defines="projective space; projective $n$-space; projective morphism of schemes; projective morphism; projective-spaces|projective spaces; projective-n--space-over-y|projective $n$-space over $Y$; projective|projective"}
For a @{term:def:scheme-as-lrs/scheme} $Y$, @{term:def:projective-morphism-of-schemes/projective-n--space-over-y} is $\mathbf P^n_Y=\mathbf P^n_{\mathbf Z}\times_{\operatorname{Spec}\mathbf Z}Y$. A morphism $f\colon X\to Y$ of schemes is @{term:def:projective-morphism-of-schemes/projective} if it factors as a @{term:def:closed-subscheme/closed-immersion} $X\to\mathbf P^n_Y$ for some $n$ followed by the projection $\mathbf P^n_Y\to Y$ [@Har77, Chapter II, §4].
:::

::: {.definition #def:degree-of-finite-morphism title="Degree of a finite morphism of curves" defines="degree of a finite morphism; degree of a finite morphism of curves; degree|degree"}
Let $f\colon X\to Y$ be a finite dominant morphism of integral curves and $K(X),K(Y)$ their function fields. The @{term:def:degree-of-finite-morphism/degree} of $f$ is the field-extension degree $[K(X):K(Y)]$ (@def:degree-of-field-extension) [@Har77, Chapter II, §6].
:::

::: {.definition #def:regular-singular-point title="Linear ordinary differential equation and regular singular point" defines="ordinary differential equation; linear ordinary differential equation; regular singular point; regular singularity; linear-ordinary-differential-equations|linear ordinary differential equations"}
Let $U$ be an open neighbourhood of $0$ in $\mathbf C$. A @{term:def:regular-singular-point/linear-ordinary-differential-equation} of order $n$ with coefficients holomorphic on $U-\{0\}$ is an equation
$$y^{(n)}+\sum_{i=0}^{n-1}a_i(x)\,y^{(i)}=0,$$
with each $a_i$ holomorphic on $U-\{0\}$. The point $0$ is a @{term:def:regular-singular-point/regular-singular-point} of the equation if the functions $x^{n-i}a_i(x)$ are holomorphic at $0$. Equivalently, after multiplication by $x^n$ the equation takes the form $(x\tfrac{d}{dx})^ny+\sum_{i=0}^{n-1}b_i(x)(x\tfrac{d}{dx})^iy=0$ with every $b_i$ holomorphic at $0$ [@Del70, Chapter II, §1, 1.1].
:::

::: {.definition #def:algebraic-monodromy-group title="Algebraic monodromy group" defines="algebraic monodromy group"}
For a family of polarized K3 surfaces over $S$ with @{term:def:transport-and-monodromy/monodromy-representation} $\rho\colon\pi_1(S,t)\to\mathrm O(H^2(X_t,\mathbb Q))$, the @{term:def:algebraic-monodromy-group} is the Zariski closure $\overline{\mathrm{Im}(\rho)}\subset\mathrm O(H^2(X_t,\mathbb Q))$ [@Huy16, Chapter 4, §4.3].
:::

::: {.definition #def:pullback-of-local-system title="Inverse image of a sheaf and pullback of a local system" defines="inverse image sheaf; pullback of a sheaf; pullback of a local system; initial-pullback-of-a-local-system|Pullback of a local system; inverse-image|inverse image"}
Let $\pi\colon X\to Y$ be a continuous map and $\mathcal F$ a sheaf on $Y$. The @{term:def:pullback-of-local-system/inverse-image} (@{term:def:pullback-square}) $\pi^{-1}\mathcal F$ is the sheaf on $X$ with $\pi^{-1}\mathcal F(U)=\varinjlim_{\pi(U)\subset V}\mathcal F(V)$, the limit over open $V\subset Y$ containing $\pi(U)$ [@Voi07a, §5.3.2]. Its stalk at $x\in X$ is the @{term:def:stalk/stalk} $\mathcal F_{\pi(x)}$. For a local system $\mathcal F$ on $Y$, locally isomorphic to a constant sheaf of stalk $G$ [@Voi07a, Definition 9.8], the *pullback* $\pi^{-1}\mathcal F$ is again a local system of stalk $G$: if $\mathcal F|_V\cong\underline G_V$, then $\pi^{-1}\mathcal F|_{\pi^{-1}V}\cong\underline G_{\pi^{-1}V}$, since $\pi^{-1}$ takes the constant sheaf to the constant sheaf.
:::

::: {.definition #def:primitive-cohomology title="Primitive cohomology" defines="primitive cohomology; primitive cohomology of a Kähler manifold"}
Let $X$ be a compact Kähler manifold (@def:calculus-kahler) of complex dimension $n$, and let $L\colon H^k(X,\mathbb R)\to H^{k+2}(X,\mathbb R)$ be the Lefschetz operator, cup product with the class of the Kähler form. For $k\le n$ the @{term:def:primitive-cohomology} is
$$H^k(X,\mathbb R)_{\mathrm{prim}}=\operatorname{Ker}\bigl(L^{n-k+1}\colon H^k(X,\mathbb R)\to H^{2n-k+2}(X,\mathbb R)\bigr)$$
[@Voi07a, §6.2.3]. For a smooth @{term:def:projective-variety} $X$ the Kähler class is the class of a hyperplane section, and for $n=2$, $k=2$ the @{term:def:primitive-cohomology} is the orthogonal complement of the @{term:def:coble-polarization-classes} for the intersection form.
:::

::: {.definition #def:split-torus title="Split torus" defines="split torus; $F$-split torus; torus; f--split|$F$-split"}
Let $F$ be a subfield of the @{term:def:algebraically-closed-field} $k$. An $F$-torus is an $F$-group that is a torus, that is, isomorphic over $k$ to a product $\mathbf G_m^n$. An $F$-torus $T$ that is $F$-isomorphic to some @{term:def:group/group} $\mathbf D_n$ of invertible diagonal $n\times n$ matrices, that is, to $\mathbf G_m^n$, is @{term:def:split-torus/f--split}&#32;[@Spr09, §3.2, paragraph preceding Proposition 3.2.12]. Equivalently, all characters of $T$ are defined over $F$ [@Spr09, Proposition 3.2.12 (i)].
:::

## Differentials and tangent sheaves {#sec-calculus-differentials}

Let $f:X\to S$ be a morphism of schemes. Write $\mathcal A=\mathcal O_X$ and $\mathcal R=f^{-1}\mathcal O_S$, with its structural homomorphism to $\mathcal A$. Sections in a formula are taken over a common open subset of $X$. For an $\mathcal A$-module $\mathcal E$, write $\mathcal E_x$ for its stalk and $\mathcal E(x)=\mathcal E_x\otimes_{\mathcal O_{X,x}}\kappa(x)$ for its fiber.

:::{.definition #def:calculus-derivation title="Relative derivation" defines="derivation; relative-derivation|$\mathcal R$-derivation"}
An @{term:def:calculus-derivation/relative-derivation} into an $\mathcal A$-module $\mathcal E$ is an additive sheaf map $D:\mathcal A\to\mathcal E$ that vanishes on the image of $\mathcal R$ and satisfies $D(ab)=aD(b)+bD(a)$.
:::

:::{.definition #def:calculus-differentials title="Relative differentials" defines="sheaf of relative differentials; $\Omega^1_{X/S}$; $d$"}
The @{term:def:calculus-differentials} is the $\mathcal A$-module $\Omega^1_{X/S}$ with a @{term:def:calculus-derivation} $d:\mathcal A\to\Omega^1_{X/S}$ representing derivations:

\begin{align*}
\mathcal H om_{\mathcal A}(\Omega^1_{X/S},\mathcal E)
&\xrightarrow{\ \sim\ }\mathcal D er_{\mathcal R}(\mathcal A,\mathcal E),\qquad \varphi\longmapsto\varphi\circ d.
\end{align*}

The @{term:def:isomorphism-of-objects/isomorphism} is natural in $\mathcal E$. Here the right-hand side denotes the sheaf of derivations, obtained by applying the definition on open subsets.
:::

:::{.proposition #prop:calculus-universal-differentials title="Construction of relative differentials"}
The object in @def:calculus-differentials exists. Locally it is generated by symbols $da$, for sections $a$ of $\mathcal A$, with relations $d(a+b)=da+db$, $d(ab)=a\,db+b\,da$, and $dr=0$ for sections in the image of $\mathcal R$ [@stacks-08RL, Lemma 17.28.2].
:::

:::{.proof title="Universal property"}

Form the @{term:def:free-module/free} $\mathcal A$-module sheaf on the sheaf of sections of $\mathcal A$, and quotient by the indicated relations. The assignment $a\mapsto da$ is a @{term:def:calculus-derivation} by those relations.

A derivation $D$ determines an $\mathcal A$-linear map by $da\mapsto D(a)$. The derivation identities make this assignment descend through the quotient.

This map is unique because the sections $da$ generate locally. Restriction and composition commute with the assignment, giving the sheaf @{term:def:isomorphism-of-objects/isomorphism} and its naturality. $\square$
:::

:::{.definition #def:calculus-tangent title="Tangent sheaf" defines="relative tangent sheaf; $\mathcal T_{X/S}$; vector field; vector-fields|vector fields"}
The @{term:def:calculus-tangent} is $\mathcal T_{X/S}=\mathcal H om_{\mathcal A}(\Omega^1_{X/S},\mathcal A)$. A @{term:def:calculus-tangent/vector-field} on an open subset $U$ is a section $v\in\mathcal T_{X/S}(U)$. Its @{term:def:calculus-derivation} is $a\mapsto v(a):=da(v)$.
:::

:::{.remark #rmk:calculus-duality title="Duality hypotheses"}
If $X\to S$ is smooth, $\Omega^1_{X/S}$ is @{term:def:finite-locally-free-module/finite-locally-free}&#32;[@stacks-02G1]. Consequently evaluation identifies $\Omega^1_{X/S}$ with $\mathcal T_{X/S}^{\vee}$, where $\mathcal F^{\vee}=\mathcal H om_{\mathcal A}(\mathcal F,\mathcal A)$. For @{term:def:finite-locally-free-module/finite-locally-free} $\mathcal E,\mathcal F$, the map $\lambda\otimes t\mapsto(s\mapsto\lambda(s)t)$ identifies $\mathcal E^{\vee}\otimes\mathcal F$ with $\mathcal H om_{\mathcal A}(\mathcal E,\mathcal F)$. In a local basis these maps send dual basis tensors to matrix units, which proves the identifications. They are used below only under these hypotheses.
:::

::: {.question #qst:tangent-slice-first-order title="How does the categorical tangent construction recover an ordinary tangent vector?"}

Let $x\colon A\to k$ be a $k$-point of an affine scheme over a field $k$. A tangent vector at $x$ lifts the point to the dual numbers. On algebras the lift is $a\mapsto x(a)+\epsilon D(a)$ with $\epsilon^2=0$. Multiplication gives $D(ab)=x(a)D(b)+x(b)D(a)$. Thus $D$ is a $k$-derivation into $k$ with its $A$-action through $x$. The value of $df$ at $x$ is a covector. It evaluates to $D(f)$ on this tangent vector. On the affine line, $df=f'(z)\,dz$ and $D(f)=f'(x(z))D(z)$ [@stacks-0B28].

Where does this particular lift appear in the stabilization of a slice? Regard $k$ and $A$ as discrete commutative ring spectra, and work in commutative $k$-algebras over $A$. A pointed object of this slice is an augmented $A$-algebra $A\to B\to A$ with composite the identity. Stabilizing these pointed objects gives $\operatorname{Mod}_A$. Its zeroth-space functor sends a module $M$ to the split square-zero algebra $A\oplus M\to A$. The relative cotangent complex $L_{A/k}$ represents sections of this projection **as $k$-algebra maps**: their space is $\operatorname{Map}_{\operatorname{Mod}_A}(L_{A/k},M)$ [@Lur09b, §§1.4–1.5, Thm. 1.5.14 and Rmk. 1.5.16].

Set $M=k$ with action through $x$. The following square is a pullback of $k$-algebras.

\begin{tikzcd}
A\oplus k \arrow[r,"{(a,m)\mapsto x(a)+\epsilon m}"] \arrow[d,swap,"\mathrm{pr}_A"] \arrow[dr,phantom,very near start,"\lrcorner"]
& k[\epsilon]/(\epsilon^2) \arrow[d,"\epsilon\mapsto0"] \\
A \arrow[r,swap,"x"] & k
\end{tikzcd}

A section over $A$ therefore gives exactly a lift of $x$. By extension and restriction of scalars its component is an element of
$$
\pi_0\operatorname{Map}_{\operatorname{Mod}_k}
   (k\otimes_A^{\mathbf L} L_{A/k},k).
$$
Both algebras in the section calculation are discrete, so these components are precisely the classical derivations $D$ above. This identifies the object that represents first-order variation and the operation that recovers the given vector.
:::

:::{.definition #def:calculus-de-rham title="Relative de Rham forms" defines="$\Omega^p_{X/S}$; relative de Rham differential"}
Set $\Omega^p_{X/S}=\bigwedge^p_{\mathcal A}\Omega^1_{X/S}$ for $p\geq0$, with $\Omega^0_{X/S}=\mathcal A$. The @{term:def:calculus-de-rham/relative-de-rham-differential} extends $d$ by

\begin{align*}
d(a_0\,da_1\wedge\cdots\wedge da_p)
&=da_0\wedge da_1\wedge\cdots\wedge da_p.
\end{align*}

It is an $\mathcal R$-linear graded @{term:def:calculus-derivation} with $d^2=0$ [@The25, Definition 17.30.1, Tag 0FKM].
:::

:::{.definition #def:calculus-closed-form title="Degree and closedness of a differential form" defines="degree of a differential form; closed differential form; closed form; degree|degree; closed|closed"}
A section of $\bigwedge^kT^*M$ over a smooth manifold (@def:smooth-manifold) $M$ is a *differential $k$-form*, and the integer $k$ is its @{term:def:calculus-closed-form/degree}. A smooth differential form $\omega$ is @{term:def:calculus-closed-form/closed} if $d\omega=0$ [@Lee13, Chapter 14, §Differential Forms on Manifolds]. For the @{term:def:calculus-de-rham/relative-de-rham-differential} $d$ of @def:calculus-de-rham, a section of $\Omega^p_{X/S}$ has degree $p$ and is closed if $d\omega=0$.
:::

:::{.definition #def:calculus-valued-forms title="Module-valued forms" defines="$\mathcal E$-valued $p$-forms; $\Omega^p(\mathcal E)$"}
For an $\mathcal A$-module $\mathcal E$, its sheaf of @{term:def:calculus-valued-forms} is $\Omega^p(\mathcal E)=\Omega^p_{X/S}\otimes_{\mathcal A}\mathcal E$. If $\Omega^1_{X/S}$ is @{term:def:finite-locally-free-module/finite-locally-free}, @{term:def:dualizable-object/evaluation} gives $\Omega^p(\mathcal E)\cong\mathcal H om_{\mathcal A}(\bigwedge^p\mathcal T_{X/S},\mathcal E)$, by the local dual-basis calculation of @rmk:calculus-duality.
:::

### Smooth and holomorphic differentials

For a smooth real manifold $M$, put $\mathcal A_M=C^\infty_M(\mathbb R)$ and let $\mathcal A_M^p$ denote its sheaf of smooth real differential $p$-forms. For a complex manifold $Z$, write $\mathcal O_Z$ for holomorphic functions and $\Omega_Z^p$ for holomorphic differential forms. Their local differentials satisfy the smooth or holomorphic chain rule, respectively [@Ram04, Chapter 2, §§1–2; @Huy05, §§1.3, 2.2].

The calculus below applies in each setting with its specified differential forms. In the smooth setting, these are smooth differentials, with the smooth chain-rule relations; they are not defined by merely forgetting to sheaves of abstract $\mathbb R$-algebras and taking unrestricted algebraic Kähler differentials. This choice fixes what a differential and a @{term:def:calculus-tangent/vector-field} mean.

:::{.remark #rmk:calculus-directional-derivative title="Directional derivatives"}
Concretely, in smooth local coordinates $x^1,\ldots,x^n$, write $V=\sum_j V(x^j)\partial_{x^j}$. Then

\begin{align*}
df(V)&=\left(\sum_j\frac{\partial f}{\partial x^j}\,dx^j\right)(V)
=\sum_j V(x^j)\frac{\partial f}{\partial x^j},\\
df_x(V_x)&=\sum_j v^j\frac{\partial f}{\partial x^j}(x),\qquad v^j=V(x^j)(x).
\end{align*}

Thus we recover the directional derivative of $f$ in the direction $V_x$. Here $V$ acts on the coordinate function before evaluation at $x$.
:::

## Connections as sheaf maps {#sec-calculus-connections}

For this section, $(\mathcal A,\Omega^\bullet,d)$ denotes the algebraic relative de Rham algebra above, the smooth de Rham algebra, or the holomorphic de Rham algebra. The base scalar sheaf $\mathcal R$ is $f^{-1}\mathcal O_S$ in the algebraic setting and the constant real or complex scalars in the manifold settings. Its image in $\mathcal A$ is annihilated by $d$.

:::{.definition #def:calculus-connection title="Connection" defines="connection; connections|connections"}
A @{term:def:calculus-connection} on an $\mathcal A$-module $\mathcal E$ is an $\mathcal R$-linear sheaf map $\nabla:\mathcal E\to\Omega^1\otimes_{\mathcal A}\mathcal E$ satisfying

\begin{align*}
\nabla(as)&=da\otimes s+a\nabla s.
\end{align*}

This is the Leibniz formulation of [@Ram04, Ch. 5, 1.4; @Huy05, Definition 4.2.1].
:::

:::{.definition #def:calculus-horizontal-morphism title="Morphisms of connections" defines="morphism of connections"}
A @{term:def:calculus-horizontal-morphism} $(\mathcal E,\nabla^{\mathcal E})\to(\mathcal F,\nabla^{\mathcal F})$ is an $\mathcal A$-linear sheaf map $u:\mathcal E\to\mathcal F$ satisfying $\nabla^{\mathcal F}\circ u=(1\otimes u)\circ\nabla^{\mathcal E}$. Such objects and morphisms form the category of modules with connection (@def:calculus-connection) for the chosen differential algebra; composition is composition of sheaf maps.
:::

:::{.definition #def:calculus-horizontal-section title="Horizontal sections" defines="horizontal section; $\mathcal E^\nabla$; horizontal-sections|horizontal sections"}
The sheaf of @{term:def:calculus-horizontal-section/horizontal-sections} is $\mathcal E^\nabla=\ker(\nabla)$, with the @{term:def:kernel-cokernel} taken in sheaves of $\mathcal R$-modules. Its sections are also called parallel or covariantly constant. It is a module over the sheaf of rings $\ker(d:\mathcal A\to\Omega^1)$, since $\nabla(as)=0$ whenever $da=0$ and $\nabla s=0$.
:::

:::{.proposition #prop:calculus-covariant title="Covariant derivatives"}
Suppose $\Omega^1$ is @{term:def:finite-locally-free-module/finite-locally-free} and put $\mathcal T=(\Omega^1)^\vee$. A connection determines operators $\nabla_v s=(\operatorname{ev}_v\otimes1)(\nabla s)$ satisfying

\begin{align*}
\nabla_{av+bw}s&=a\nabla_v s+b\nabla_w s,\\
\nabla_v(as)&=v(a)s+a\nabla_v s.
\end{align*}

Conversely, a family of $\mathcal R$-linear operators satisfying these identities and commuting with restriction determines a connection. A section is horizontal exactly when all its covariant derivatives vanish.
:::

:::{.proof title="Evaluation and duality"}

Contracting the Leibniz identity in @def:calculus-connection with $v$ gives the second identity. Linearity of contraction gives the first.

Conversely, $v\mapsto\nabla_v s$ is $\mathcal A$-linear. The @{term:def:isomorphism-of-objects/isomorphism} $\Omega^1\otimes\mathcal E\cong\mathcal H om_{\mathcal A}(\mathcal T,\mathcal E)$ therefore recovers a unique $\nabla s$.

@{term:def:dualizable-object/initial-evaluation} detects equality under this isomorphism. It proves the Leibniz identity for the recovered map, the inverse relationship, and the assertion about @{term:def:calculus-horizontal-section/horizontal-sections}. $\square$
:::

:::{.proposition #prop:calculus-connection-difference title="Differences of connections"}
If $\nabla$ and $\nabla'$ are @{term:def:calculus-connection/connections} on $\mathcal E$, then $\nabla'-\nabla$ is $\mathcal A$-linear. Conversely, adding any $\mathcal A$-linear map $B:\mathcal E\to\Omega^1\otimes\mathcal E$ to a connection gives a connection. Thus, when nonempty, the set of connections on $\mathcal E$ is a torsor under $\operatorname{Hom}_{\mathcal A}(\mathcal E,\Omega^1\otimes\mathcal E)$ [@Huy05, Proposition 4.2.3].
:::

:::{.proof title="Cancellation of the symbol"}
Subtracting the two Leibniz identities cancels $da\otimes s$ and gives $(\nabla'-\nabla)(as)=a(\nabla'-\nabla)(s)$. Adding an $\mathcal A$-linear map preserves that identity. The action is free and transitive because the difference is uniquely determined. $\square$
:::

:::{.construction #cons:calculus-induced-connections title="Tensor, dual, and pullback connections" defines="induced connection; pullback connection; induced-connections|induced connections"}
For @{term:def:finite-locally-free-module/finite-locally-free-modules} (@def:module-subcategories) with connection (@def:calculus-connection), the @{term:cons:calculus-induced-connections/induced-connections} are determined by

\begin{align*}
\nabla^{\mathcal E\otimes\mathcal F}(s\otimes t)
&=\nabla^{\mathcal E}s\otimes t+s\otimes\nabla^{\mathcal F}t,\\
(\nabla^{\mathcal E^\vee}_v\lambda)(s)
&=v(\lambda(s))-\lambda(\nabla^{\mathcal E}_v s),\\
(\nabla^{\mathcal H om(\mathcal E,\mathcal F)}_v u)(s)
&=\nabla^{\mathcal F}_v(u(s))-u(\nabla^{\mathcal E}_v s).
\end{align*}

For a morphism $q:Y\to X$ in the chosen geometric category, over the same base in the relative case, use $dq:q^*\Omega_X^1\to\Omega_Y^1$ to define

\begin{align*}
(q^*\nabla)(a\otimes s)&=da\otimes s+a\,(dq\otimes1)(q^*(\nabla s)).
\end{align*}

Here $q^*\mathcal E=\mathcal O_Y\otimes_{q^{-1}\mathcal O_X}q^{-1}\mathcal E$. These formulas descend through the tensor-product relations because the Leibniz terms on both representatives of $as\otimes t=s\otimes at$ agree. They commute with restriction and satisfy the connection Leibniz rule [@Huy05, Examples 4.2.6; @Ram04, Ch. 5, 1.13].
:::

## Curvature and flatness {#sec-calculus-curvature}

:::{.construction #cons:calculus-exterior-connection title="Exterior covariant derivative" defines="exterior covariant derivative; $d_\nabla$"}
A connection (@def:calculus-connection) extends to the @{term:cons:calculus-exterior-connection}, consisting of $\mathcal R$-linear maps $d_\nabla:\Omega^p(\mathcal E)\to\Omega^{p+1}(\mathcal E)$ by

\begin{align*}
d_\nabla(\alpha\otimes s)&=d\alpha\otimes s+(-1)^p\alpha\wedge\nabla s.
\end{align*}

To check balancing, expand $d(a\alpha)=da\wedge\alpha+a\,d\alpha$ and $\nabla(as)=da\otimes s+a\nabla s$. The relation $da\wedge\alpha=(-1)^p\alpha\wedge da$ identifies the two expansions. The extension is therefore well-defined [@Ram04, Ch. 5, Rem. 1.11].
:::

:::{.definition #def:calculus-curvature title="Curvature" defines="curvature; $F_\nabla$"}
The @{term:def:calculus-curvature} of $\nabla$ is $F_\nabla=d_\nabla\circ\nabla:\mathcal E\to\Omega^2\otimes_{\mathcal A}\mathcal E$.
:::

:::{.proposition #prop:calculus-curvature-tensor title="Tensoriality and the curvature formula"}
The map $F_\nabla$ is $\mathcal A$-linear. When $\mathcal E$ is @{term:def:finite-locally-free-module/finite-locally-free}, it is a global section of $\Omega^2\otimes\mathcal E nd_{\mathcal A}(\mathcal E)$. When $\Omega^1$ is also @{term:def:finite-locally-free-module/finite-locally-free}, its @{term:def:dualizable-object/evaluation} on @{term:def:calculus-tangent/vector-fields} is

\begin{align*}
F_\nabla(v,w)s&=\nabla_v\nabla_w s-\nabla_w\nabla_v s-\nabla_{[v,w]}s.
\end{align*}

Here $[v,w](a)=v(w(a))-w(v(a))$ is the commutator @{term:def:calculus-derivation}.
:::

:::{.proof title="Cancellation and evaluation"}

Applying $d_\nabla$ to $\nabla(as)$ gives

\begin{align*}
F_\nabla(as)&=-da\wedge\nabla s+da\wedge\nabla s+aF_\nabla(s)=aF_\nabla(s).
\end{align*}

Thus $F_\nabla$ is $\mathcal A$-linear.

The identification with an endomorphism-valued form follows by the local dual-basis map of @rmk:calculus-duality.

For a one-form $\alpha$, $d\alpha(v,w)=v(\alpha(w))-w(\alpha(v))-\alpha([v,w])$. Apply this formula to the one-form component of each local term in $\nabla s$ and use @cons:calculus-exterior-connection. The resulting terms are the displayed commutator formula. $\square$
:::

:::{.proposition #prop:calculus-local-curvature title="Connection and curvature matrices"}
Choose a local frame $e=(e_1,\ldots,e_r)$ and write a section as $s=e\,u$, with $u$ a column. There is a matrix $A$ of one-forms such that $\nabla(eu)=e(du+Au)$. In this frame

\begin{align*}
F_\nabla&=dA+A\wedge A.
\end{align*}

Under the frame change $e'=eG$, the matrices transform as $A'=G^{-1}AG+G^{-1}dG$ and $F'=G^{-1}FG$.
:::

:::{.proof title="Change of frame"}

The columns of $A$ are the coefficients of $\nabla e_j$. Expanding $d_\nabla^2(eu)$ cancels the terms involving $du$ and leaves $e(dA+A\wedge A)u$.

Apply $\nabla$ to $eGu'$ and use the Leibniz rule. Its coefficients in $e'$ are $du'+(G^{-1}AG+G^{-1}dG)u'$.

Since $F_\nabla$ is $\mathcal A$-linear, its matrix in $eG$ is $G^{-1}FG$. $\square$
:::

:::{.definition #def:calculus-flat title="Flat connection" defines="flat connection; flat|flat"}
A connection (@def:calculus-connection) is @{term:def:calculus-flat/flat}, or integrable, if $F_\nabla=0$. Flatness here is a property of the connection, distinct from flatness of its underlying module over a ring.
:::

:::{.proposition #prop:calculus-flat-complex title="The de Rham complex with coefficients"}
For $\alpha\in\Omega^p$ and $s\in\mathcal E$, one has $d_\nabla^2(\alpha\otimes s)=\alpha\wedge F_\nabla(s)$. Hence $d_\nabla$ defines a complex $\mathcal E\to\Omega^1(\mathcal E)\to\Omega^2(\mathcal E)\to\cdots$ precisely when $\nabla$ is flat.
:::

:::{.proof title="The square of the extension"}
Apply @cons:calculus-exterior-connection twice. The term $d^2\alpha$ is zero; the coefficients of $d\alpha\wedge\nabla s$ are $(-1)^{p+1}$ and $(-1)^p$, so they cancel. The remaining term is $\alpha\wedge F_\nabla(s)$. Taking $p=0$ proves the converse. $\square$
:::

:::{.example #ex:calculus-line-curvature title="A connection on the trivial line"}
On $X=\operatorname{Spec}k[x,y]$, the connection $\nabla=d+x\,dy$ on $\mathcal O_X$ has curvature $dx\wedge dy$, by @prop:calculus-local-curvature. It is not flat. On the same trivial line, $d$ is flat. Thus the underlying sheaf alone does not determine the curvature.
:::

## Tangent connections and metrics {#sec-calculus-metrics}

For this section assume that $\Omega^1$ is @{term:def:finite-locally-free-module/finite-locally-free} and that $2$ is invertible. Write $\mathcal T=(\Omega^1)^\vee$. The bracket of @{term:def:calculus-tangent/vector-fields} is linear over the base scalars and satisfies $[v,aw]=v(a)w+a[v,w]$.

:::{.definition #def:calculus-torsion title="Torsion" defines="torsion of a connection; $T_\nabla$; torsion-free connection; torsion|torsion"}
A connection (@def:calculus-connection) on $\mathcal T$ is an affine connection. Its @{term:def:calculus-torsion/torsion} is

\begin{align*}
T_\nabla(v,w)&=\nabla_vw-\nabla_wv-[v,w].
\end{align*}

It is torsion-free if $T_\nabla=0$ [@Huy05, Definition 4.A.1].
:::

:::{.proposition #prop:calculus-torsion-tensor title="Torsion is a tensor"}
Torsion defines an $\mathcal A$-linear map $\bigwedge^2\mathcal T\to\mathcal T$.
:::

:::{.proof title="Cancellation of the derivative terms"}
The identities $\nabla_w(av)=w(a)v+a\nabla_wv$ and $[av,w]=a[v,w]-w(a)v$ give $T_\nabla(av,w)=aT_\nabla(v,w)$. Skew-symmetry gives linearity in the other variable, and $T_\nabla(v,v)=0$ gives the factorization through the exterior square. $\square$
:::

:::{.definition #def:calculus-perfect-metric title="Perfect symmetric pairing" defines="perfect symmetric pairing; $g^\flat$"}
For a @{term:def:finite-locally-free-module/finite-locally-free} $\mathcal A$-module $\mathcal E$, a symmetric pairing $g:\mathcal E\otimes\mathcal E\to\mathcal A$ is a @{term:def:calculus-perfect-metric} if its adjoint (@def:adjoint-morphism) $g^\flat:\mathcal E\to\mathcal E^\vee$, $s\mapsto g(s,-)$, is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

:::{.remark #rmk:calculus-pairing-adjoints title="The two adjoints of a pairing"}
A pairing $b:\mathcal E\otimes\mathcal F\to\mathcal A$ induces maps

\begin{align*}
b_1:\mathcal E&\longrightarrow\mathcal F^\vee,&s&\longmapsto b(s,-),\\
b_2:\mathcal F&\longrightarrow\mathcal E^\vee,&t&\longmapsto b(-,t).
\end{align*}

For $\mathcal E=\mathcal F$, symmetry means $b_1=b_2$. For @{term:def:finite-locally-free-module/finite-locally-free-modules}, the tensor–Hom identifications also give

\begin{align*}
\mathcal E^\vee\otimes\mathcal F
&\cong\mathcal H om(\mathcal E,\mathcal F)
\cong\mathcal H om(\mathcal F^\vee,\mathcal E^\vee),\\
\mathcal E^\vee\otimes\mathcal F^\vee
&\cong\mathcal H om(\mathcal E,\mathcal F^\vee)
\cong\mathcal H om(\mathcal F,\mathcal E^\vee)
\cong(\mathcal E\otimes\mathcal F)^\vee.
\end{align*}

The first line uses the dual of a morphism; the second uses $b\mapsto(s\mapsto b(s,-))$ and interchange of the arguments. All maps are over $\mathcal A$.
:::

:::{.definition #def:calculus-real-positivity title="Positivity at real points" defines="positive semidefinite; nondegenerate at $p$"}
Let $X$ be an $\mathbb R$-scheme, $\mathcal E$ @{term:def:finite-locally-free-module/finite-locally-free}, and $g$ a symmetric pairing on $\mathcal E$. At a real point $p:\operatorname{Spec}\mathbb R\to X$, the pairing is @{term:def:calculus-real-positivity} if $(p^*g)(v,v)\geq0$ for every $v\in p^*\mathcal E$, and @{term:def:definiteness/positive-definite} if the inequality is strict for every nonzero $v$. It is positive semidefinite or @{term:def:definiteness/positive-definite} on the real locus if the corresponding condition holds at every real point. Nondegeneracy at $p$ means that the adjoint (@def:adjoint-morphism) of $p^*g$ is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

:::{.definition #def:calculus-isometric-endomorphism title="Endomorphisms compatible with a metric" defines="isometric endomorphism; compatible-with-g|compatible with $g$; isometric|isometric"}
Let $(\mathcal E,g)$ be a @{term:def:finite-locally-free-module} with @{term:def:calculus-perfect-metric}. An endomorphism $F$ is @{term:def:calculus-isometric-endomorphism/compatible-with-g}, or @{term:def:calculus-isometric-endomorphism/isometric}, if $g(Fs,Ft)=g(s,t)$ for all local sections. This identity makes $F$ an automorphism: in a frame, $F^{\mathsf t}GF=G$ implies that $\det F$ is a unit. In particular, $F$ induces isometries on all @{term:def:fiber-cofiber/fibers}. On a nonreduced @{term:def:scheme-as-lrs/scheme}, the fiber identities alone need not imply the sheaf identity, since residue fields do not detect nilpotents.
:::

:::{.definition #def:calculus-riemannian title="Riemannian metric" defines="Riemannian metric; pseudo-Riemannian metric"}
On a smooth real manifold $M$, a @{term:def:calculus-riemannian} is a smooth symmetric pairing $g$ on $\mathcal T_M$ whose value on each real tangent space is @{term:def:definiteness/positive-definite}. A smooth @{term:def:calculus-perfect-metric} without this positivity requirement is a @{term:def:calculus-riemannian/pseudo-riemannian-metric}.
:::

:::{.definition #def:calculus-pullback-metric title="Pullback of a Riemannian metric" defines="pullback of a Riemannian metric; pullback metric"}
Let $F\colon M\to N$ be a smooth map of @{term:def:smooth-manifold/smooth-manifolds} and $g$ a @{term:def:calculus-riemannian} on $N$. The pullback $F^*g$ is a smooth $2$-tensor field on $M$. If it is positive definite, it is a Riemannian metric on $M$, the @{term:def:calculus-pullback-metric/pullback-metric} determined by $F$ [@Lee13, Chapter 13, §Pullback Metrics].
:::

On an algebraic scheme, perfectness is expressed by $g^\flat$ being an isomorphism. Positivity requires ordered real fibers. In particular, positivity at real points of an $\mathbb R$-scheme does not replace perfectness on the scheme: the real locus can be empty. A fiberwise test for perfectness must concern every point, or must use hypotheses that justify a smaller test set.

:::{.definition #def:calculus-metric-connection title="Metric compatibility" defines="compatible with $g$"}
A connection (@def:calculus-connection) on $\mathcal E$ is @{term:def:calculus-metric-connection} if

\begin{align*}
v(g(s,t))&=g(\nabla_v s,t)+g(s,\nabla_v t)
\end{align*}

for all local sections. Equivalently, the @{term:cons:calculus-induced-connections} on $\mathcal E^\vee\otimes\mathcal E^\vee$ annihilates $g$, by the dual and tensor formulas of @cons:calculus-induced-connections.
:::

:::{.theorem #thm:calculus-levi-civita title="Levi-Civita connection"}
A @{term:def:calculus-perfect-metric} $g$ on $\mathcal T$ determines a unique @{term:def:calculus-torsion/torsion-free-connection} compatible with $g$. In the smooth real case this is the Levi-Civita connection (@def:calculus-connection) [@Huy05, Theorem 4.A.3; @Ram04, Ch. 7, Thm. 4.7]. Its defining formula is

\begin{align*}
2g(\nabla_u v,w)
&=u(g(v,w))+v(g(w,u))-w(g(u,v))\\
&\quad-g(u,[v,w])+g(v,[w,u])+g(w,[u,v]).
\end{align*}
:::

:::{.proof title="Koszul formula"}

Let $K(u,v,w)$ denote the right-hand side. Expanding brackets and derivatives gives

\begin{align*}
K(u,v,aw)&=aK(u,v,w),\\
K(au,v,w)&=aK(u,v,w),\\
K(u,av,w)&=aK(u,v,w)+2u(a)g(v,w).
\end{align*}

Thus $K(u,v,-)/2$ is a section of $\mathcal T^\vee$. Apply $(g^\flat)^{-1}$ to define $\nabla_u v$. The other two identities are its connection axioms.

Subtracting $K(v,u,w)$ from $K(u,v,w)$ yields $2g([u,v],w)$. Adding $K(u,w,v)$ to $K(u,v,w)$ yields $2u(g(v,w))$. Perfectness now gives torsion-freeness and compatibility.

Conversely, write compatibility for the triples $(u,v,w)$, $(v,w,u)$, and $(w,u,v)$. Add the first two equations and subtract the third; replacing differences of covariant derivatives by brackets gives the Koszul formula. Perfectness makes its solution unique. The local solutions therefore agree on overlaps. $\square$
:::

### Parallel transport and Riemannian curvature

Here $M$ is a @{term:def:smooth-manifold/smooth-manifold} and $E$ is a finite-rank smooth vector bundle with sheaf of sections $\mathcal E$ and connection $\nabla$.

:::{.construction #cons:calculus-transport title="Parallel transport" defines="parallel section; parallel transport; $P_\gamma$; initial-parallel-transport|Parallel transport"}
For a piecewise smooth @{term:def:path-connectedness} $\gamma:[a,b]\to M$, a section $s$ of $\gamma^*E$ is a @{term:cons:calculus-transport} if $(\gamma^*\nabla)_{\partial_t}s=0$. In a frame this is the @{term:def:regular-singular-point/linear-ordinary-differential-equation} $u'(t)+A(\dot\gamma(t))u(t)=0$. Existence and uniqueness for @{term:def:regular-singular-point/linear-ordinary-differential-equations} give an @{term:def:isomorphism-of-objects/isomorphism} $P_\gamma:E_{\gamma(a)}\to E_{\gamma(b)}$, sending the initial value to the final value [@Ram04, Ch. 5, Def. 7.1]. Reversing the path gives its inverse; solving consecutively gives composition under concatenation.
:::

:::{.theorem #thm:calculus-flat-local-system title="Flat connections and local systems"}
For a smooth real or complex vector bundle, flatness of $\nabla$ is equivalent to the existence of local parallel frames. It is also equivalent to invariance of $P_\gamma$ under homotopies with fixed endpoints. In this case $\mathcal E^\nabla$ is a local system, and multiplication induces an @{term:def:isomorphism-of-objects/isomorphism} $\mathcal A_M\otimes_{\underline{k}}\mathcal E^\nabla\cong\mathcal E$, with $k=\mathbb R$ or $\mathbb C$ as appropriate [@Ram04, Ch. 5, Thm. 5.12].
:::

:::{.proof title="Horizontal integral manifolds"}

On the frame bundle, @{term:def:calculus-curvature} is the vertical component, up to sign, of the bracket of horizontal lifts. Its vanishing makes the horizontal distribution involutive. Frobenius gives integral manifolds transverse to the @{term:def:fiber-cofiber/fibers}; their local sections provide parallel frames [@Ram04, Chapter 5, Prop. 5.8]. Conversely, a parallel frame has connection (@def:calculus-connection) matrix zero and hence curvature zero.

Transition matrices between parallel frames have derivative zero and are locally constant. @{term:cons:calculus-transport/initial-parallel-transport} in these frames is constant continuation. Subdividing a homotopy into frame neighborhoods proves homotopy invariance.

Conversely, on a sufficiently small coordinate ball, homotopy invariance makes transport from a fixed point independent of the @{term:def:path-connectedness}. Transporting a @{term:def:based-module} gives a parallel frame. In such a frame $\ker\nabla=\underline{k}^{r}$ and the asserted multiplication map is the identity on $\mathcal A_M^r$. These local descriptions prove the local-system and reconstruction statements. $\square$
:::

:::{.remark #rmk:calculus-small-loops title="Parallel transport around small loops"}
Equivalently, $\nabla$ is flat if every point has a neighborhood on which @{term:cons:calculus-transport/parallel-transport} around every loop is the identity. A local parallel frame gives this condition. Conversely, on a coordinate ball with this property, transporting a basis from a fixed point is independent of the path and gives a parallel frame, as in @thm:calculus-flat-local-system.
:::

:::{.corollary #cor:calculus-monodromy title="Monodromy representation"}
Let $M$ be connected, let $x\in M$, and let $\nabla$ be flat. @{term:cons:calculus-transport/initial-parallel-transport} defines $\rho_x:\pi_1(M,x)\to\operatorname{GL}_k(E_x)$, $[\gamma]\mapsto P_\gamma$, when the product $[\gamma_2][\gamma_1]$ means traversing $\gamma_1$ first and then $\gamma_2$. Changing a @{term:def:based-module} of $E_x$ conjugates its matrix representation.
:::

:::{.proof title="Composition of parallel transports"}
Theorem @thm:calculus-flat-local-system makes $P_\gamma$ depend only on $[\gamma]$. Uniqueness of the parallel solution gives $P_{\gamma_2\gamma_1}=P_{\gamma_2}P_{\gamma_1}$ and sends the constant loop (@def:based-loop) to the identity. Changing a basis conjugates each linear endomorphism by the same matrix. $\square$
:::

:::{.definition #def:calculus-geodesic title="Geodesic" defines="geodesic; geodesics|geodesics"}
For an affine connection (@def:calculus-connection) on $M$, a smooth curve $\gamma$ is a @{term:def:calculus-geodesic} if $(\gamma^*\nabla)_{\partial_t}\dot\gamma=0$.
:::

:::{.definition #def:calculus-geodesically-complete title="Geodesically complete Riemannian manifold" defines="geodesically complete Riemannian manifold; geodesically complete; complete Riemannian manifold"}
A Riemannian manifold $(M,g)$ is @{term:def:calculus-geodesically-complete/geodesically-complete} if every maximal @{term:def:calculus-geodesic} is defined for all $t\in\mathbb R$ [@Lee97, Chapter 5].
:::

:::{.definition #def:calculus-sectional title="Sectional curvature" defines="sectional curvature; $K_x$"}
For a @{term:def:calculus-riemannian} $g$ with Levi-Civita connection (@def:calculus-connection) and the @{term:def:calculus-curvature} sign convention of @prop:calculus-curvature-tensor, the @{term:def:calculus-sectional} of the plane spanned by linearly independent $u,v\in T_xM$ is

\begin{align*}
K_x(\langle u,v\rangle)&=\frac{g(F_\nabla(u,v)v,u)}{g(u,u)g(v,v)-g(u,v)^2}.
\end{align*}

Alternation in $u,v$ and skew-adjointness of $F_\nabla(u,v)$ make both numerator and denominator transform by the square of the determinant under a change of @{term:def:based-module} of the plane. Skew-adjointness follows by applying the induced curvature to the parallel tensor $g$. Hence the quotient is well-defined. This convention makes the unit round @{term:def:spheres} have curvature $+1$ [@Ram04, Ch. 7, 6.3, with the curvature sign fixed here].
:::

:::{.definition #def:calculus-constant-curvature title="Constant sectional curvature" defines="constant sectional curvature"}
A Riemannian manifold has @{term:def:calculus-constant-curvature} $\kappa$ if $K_x(P)=\kappa$ for every point $x$ and every two-plane $P\subset T_xM$.
:::

:::{.theorem #thm:calculus-space-forms title="Complete constant-curvature manifolds"}
Let $(M,g)$ be connected, complete, and of dimension $n\geq2$, with @{term:def:calculus-constant-curvature} $\kappa$. Its universal cover, with the @{term:def:calculus-pullback-metric/pullback-metric}, is isometric to the following model [@Car92, Chapter 8, Theorem 4.1]:

| Curvature (@def:calculus-curvature) | Simply connected model |
| --- | --- |
| $\kappa=0$ | $\mathbb R^n$ with the Euclidean metric. |
| $\kappa>0$ | $S^n$ with metric $\kappa^{-1}g_{\mathrm{round}}$, equivalently the round sphere (@def:spheres) of radius $\kappa^{-1/2}$. |
| $\kappa<0$ | $\mathbb H^n$ with metric $(-\kappa)^{-1}g_{\mathrm{hyp}}$, where $g_{\mathrm{hyp}}$ has curvature $-1$. |

The original manifold is the quotient of its model by its deck transformations, acting freely and properly discontinuously by isometries [@Car92, Chapter 8, Proposition 4.3].
:::

:::{.proof title="Normalization and the complete classification"}

A constant rescaling $g'=cg$, $c>0$, has the same Levi-Civita connection (@def:calculus-connection) by the Koszul formula. In @def:calculus-sectional the numerator scales by $c$ and the denominator by $c^2$, so $K_{g'}=c^{-1}K_g$.

For $\kappa\ne0$, take $c=|\kappa|$. The complete classification at curvature $+1$, $0$, and $-1$ is [@Car92, Chapter 8, Theorem 4.1], proved there using Cartan's local-isometry theorem and completeness. Applying it to the complete universal cover and undoing the rescaling gives the displayed models.

Deck transformations preserve the pulled-back metric. The quotient recovers $M$ and its metric by the covering construction [@Car92, Chapter 8, Proposition 4.3]. $\square$
:::

An open Euclidean ball has curvature zero but is incomplete, so its universal cover is that ball rather than all of @{term:def:euclidean-structure/initial-euclidean-space}. Completeness is essential to @thm:calculus-space-forms.

## Complex structures on modules {#sec-calculus-complex-modules}

Let $\mathcal A$ be a sheaf of commutative $\mathbb R$-algebras on a fixed space and put $\mathcal A_{\mathbb C}=\mathcal A\otimes_{\mathbb R}\mathbb C$. All constructions in this section take place on that same space.

:::{.definition #def:calculus-module-complex-structure title="Complex structure on a module" defines="complex structure"}
A @{term:def:calculus-module-complex-structure} on an $\mathcal A$-module $\mathcal E$ is an endomorphism $J\in\operatorname{End}_{\mathcal A}(\mathcal E)$ satisfying $J^2=-1$.
:::

:::{.proposition #prop:calculus-complex-scalar-action title="Complex scalar multiplication"}
A @{term:def:calculus-module-complex-structure} $J$ is equivalent to an $\mathcal A_{\mathbb C}$-module structure on the underlying $\mathcal A$-module $\mathcal E$, via $(a+ib)s=as+bJs$. Denote this module by $\mathcal E_J$. Morphisms are exactly the $\mathcal A$-linear maps commuting with $J$.
:::

:::{.proof title="The relation for multiplication by i"}
The presentation $\mathcal A_{\mathbb C}=\mathcal A[t]/(t^2+1)$ identifies an action with an endomorphism satisfying $J^2+1=0$. A module map respects the action precisely when it @{term:def:commutative-diagram/commutes} with the image of $t$. $\square$
:::

:::{.definition #def:calculus-conjugate title="Conjugate module" defines="conjugate module; $\overline{\mathcal F}$; conjugate-modules|conjugate modules"}
For an $\mathcal A_{\mathbb C}$-module $\mathcal F$, its @{term:def:calculus-conjugate} $\overline{\mathcal F}$ has sections written $\bar s$ and scalar action $a\cdot\bar s=\overline{\bar a s}$. The map $s\mapsto\bar s$ is conjugate-linear; double conjugation gives a canonical linear @{term:def:isomorphism-of-objects/isomorphism}. In the description of @prop:calculus-complex-scalar-action, conjugation replaces $(\mathcal E,J)$ by $(\mathcal E,-J)$ [@Huy05, Remark 2.6.6].
:::

:::{.proposition #prop:calculus-eigensheaves title="Complexification and eigensheaves"}
For $(\mathcal E,J)$, set $\mathcal E_{\mathbb C}=\mathcal E\otimes_{\mathbb R}\mathbb C$ and extend $J$ complex-linearly. The endomorphisms

\begin{align*}
P^{1,0}&=\tfrac12(1-iJ),& P^{0,1}&=\tfrac12(1+iJ)
\end{align*}

give a decomposition $\mathcal E_{\mathbb C}=\mathcal E^{1,0}\oplus\mathcal E^{0,1}$ into the $i$- and $-i$-eigensheaves. The maps $s\mapsto P^{1,0}s$ and $s\mapsto P^{0,1}s$ identify these with $\mathcal E_J$ and $\mathcal E_{-J}$, respectively. Conjugation interchanges the two eigensheaves [@Huy05, §1.2 and Proposition 2.6.4].
:::

:::{.proof title="Complementary projectors"}

Multiplication gives $(P^{1,0})^2=P^{1,0}$, $(P^{0,1})^2=P^{0,1}$, $P^{1,0}P^{0,1}=0$, and $P^{1,0}+P^{0,1}=1$. Also $JP^{1,0}=iP^{1,0}$ and $JP^{0,1}=-iP^{0,1}$.

If $z=a+ib$ is an $i$-eigenvector, comparison of real and imaginary parts gives $b=-Ja$, so $z=P^{1,0}(2a)$. Moreover $P^{1,0}(Js)=iP^{1,0}s$, proving the first linear identification. For a $-i$-eigenvector the equations give $b=Ja$ and $P^{0,1}(-Js)=iP^{0,1}s$, proving the second.

Coefficientwise conjugation sends $P^{1,0}$ to $P^{0,1}$, so it interchanges their images. $\square$
:::

### Real structures and algebraic base change

:::{.definition #def:calculus-real-structure title="Real structure on a complex module" defines="real structure; $\mathcal F^\rho$"}
A @{term:def:calculus-real-structure} on $\mathcal F$ is a conjugate-linear involution $\rho:\mathcal F\to\mathcal F$. Write $\mathcal F^\rho=\ker(\rho-1)$ as a sheaf of $\mathcal A$-modules.
:::

:::{.proposition #prop:calculus-module-descent title="Reconstruction from real sections"}
Multiplication gives an @{term:def:isomorphism-of-objects/isomorphism} $\mathcal A_{\mathbb C}\otimes_{\mathcal A}\mathcal F^\rho\to\mathcal F$. Its inverse sends a local section $s$ to

\begin{align*}
1\otimes\frac{s+\rho(s)}2+i\otimes\frac{s-\rho(s)}{2i}.
\end{align*}
:::

:::{.proof title="Real and imaginary parts"}
Both displayed components are fixed by $\rho$, by conjugate-linearity and $\rho^2=1$. Multiplying them in $\mathcal F$ gives $s$. Conversely, the same real and imaginary part formulas recover a tensor $1\otimes a+i\otimes b$ with $a,b\in\mathcal F^\rho$. These assignments commute with restriction. $\square$
:::

For an algebraic $\mathbb R$-scheme $X$, the base change $p:X_{\mathbb C}\to X$ is instead defined by the Cartesian square

\begin{tikzcd}
X_{\mathbb C} \arrow[r] \arrow[d,"p"'] \arrow[dr,phantom,"\lrcorner",very near start] & \operatorname{Spec}\mathbb C \arrow[d] \\
X \arrow[r] & \operatorname{Spec}\mathbb R.
\end{tikzcd}

Its conjugation $\sigma$ is an involution over $X$. Quasicoherent sheaves on $X$ correspond to quasicoherent sheaves $\mathcal F$ on $X_{\mathbb C}$ with descent isomorphism $\theta:\sigma^*\mathcal F\to\mathcal F$ satisfying $\theta\circ\sigma^*\theta=1$ [@stacks-023T]. Morphisms commute with $\theta$. This is descent along $p$. It is not reconstruction from a fixed-point subscheme: fixed complex-valued points recover $X(\mathbb R)$, while descent recovers the scheme and its sheaves. The fixed-section calculation in @prop:calculus-module-descent is the corresponding algebra calculation on affine opens.

:::{.definition #def:calculus-conjugate-scheme title="Conjugate scheme" defines="conjugate scheme; $\overline Y$"}
For a complex @{term:def:scheme-as-lrs/scheme} $Y\to\operatorname{Spec}\mathbb C$, its @{term:def:calculus-conjugate-scheme} is

\begin{align*}
\overline Y&=Y\times_{\operatorname{Spec}\mathbb C,c}\operatorname{Spec}\mathbb C,
\end{align*}

where $c$ is induced by complex conjugation, and the second projection is the @{term:def:calculus-module-complex-structure} morphism. This is the fiber-product construction of [@stacks-01JO]. For $Y=\operatorname{Spec}B$, its coordinate algebra is $B\otimes_{\mathbb C,c}\mathbb C$; for a module $N$, conjugate base change (@def:module-base-change) is $N\otimes_{\mathbb C,c}\mathbb C$. Double conjugation recovers $Y$ and $N$ canonically. A @{term:def:calculus-real-structure} supplies an identification between $Y$ and $\overline Y$ satisfying the involution condition; conjugate base change itself does not require a chosen @{term:def:calculus-real-structure}.
:::

:::{.remark #rmk:calculus-conjugate-descent title="Descent of a module and its conjugate"}
Given a quasicoherent module $\mathcal F$ on $X_{\mathbb C}$, set $\mathcal G=\mathcal F\oplus\sigma^*\mathcal F$. There is a descent isomorphism

\begin{align*}
\theta:\sigma^*\mathcal G
=\sigma^*\mathcal F\oplus\sigma^{*2}\mathcal F
&\longrightarrow\mathcal F\oplus\sigma^*\mathcal F,\\
(u,v)&\longmapsto(v,u),
\end{align*}

using the canonical identification $\sigma^{*2}\mathcal F\cong\mathcal F$. Swapping twice gives $\theta\circ\sigma^*\theta=1$. Thus $\mathcal G$ descends to a quasicoherent module $\mathcal F_{\mathbb R}$ on $X$, with $p^*\mathcal F_{\mathbb R}\cong\mathcal G$. On an affine open this is restriction of scalars along $A\to A\otimes_{\mathbb R}\mathbb C$, followed by the splitting after extension back to $\mathbb C$.
:::

## Almost complex structures and integrability {#sec-calculus-integrability}

Let $M$ be a smooth real manifold. Put $\mathcal B=C^\infty_M(\mathbb C)$, $\mathcal T_{\mathbb C}=\mathcal T_M\otimes_{\mathbb R}\mathbb C$, and $\mathcal A^p_{M,\mathbb C}=\mathcal A_M^p\otimes_{\mathbb R}\mathbb C$.

:::{.definition #def:calculus-almost-complex title="Almost complex structure" defines="almost complex structure"}
An @{term:def:calculus-almost-complex} on $M$ is an $\mathcal A_M$-linear endomorphism $J$ of $\mathcal T_M$ with $J^2=-1$ [@Huy05, Definition 2.6.1].
:::

:::{.construction #cons:calculus-types title="Forms of type (p,q)" defines="forms of type $(p,q)$; $\mathcal A^{1,0}$; $\mathcal A^{0,1}$; $\mathcal A^{p,q}$; $\partial$; $\bar\partial$; mathcal-a-1-0|$\mathcal A^{1,0}$"}
Apply @prop:calculus-eigensheaves to $\mathcal T_M$ to obtain $\mathcal T^{1,0}\oplus\mathcal T^{0,1}$. Let @{term:cons:calculus-types/mathcal-a-1-0} be the annihilator of $\mathcal T^{0,1}$ in $\mathcal A^1_{M,\mathbb C}$, and let $\mathcal A^{0,1}$ be the annihilator of $\mathcal T^{1,0}$. Set

\begin{align*}
\mathcal A^{p,q}&=\bigwedge^p_{\mathcal B}\mathcal A^{1,0}\otimes_{\mathcal B}\bigwedge^q_{\mathcal B}\mathcal A^{0,1},\\
\mathcal A^r_{M,\mathbb C}&=\bigoplus_{p+q=r}\mathcal A^{p,q}.
\end{align*}

The exterior-power decomposition follows by expanding wedges of the two summands. Define $\partial$ and $\bar\partial$ to be the $(p+1,q)$- and $(p,q+1)$-projections of $d$ on $\mathcal A^{p,q}$ [@Huy05, Definitions 2.6.7 and 2.6.9].
:::

:::{.remark #rmk:calculus-polyvector-types title="Types of multivector fields"}
Similarly, exterior powers of the complexified tangent sheaf split as

\begin{align*}
\bigwedge^r\mathcal T_{\mathbb C}
&=\bigoplus_{p+q=r}\mathcal T^{p,q},&
\mathcal T^{p,q}&=\bigwedge^p\mathcal T^{1,0}\otimes_{\mathcal B}\bigwedge^q\mathcal T^{0,1}.
\end{align*}

Conjugation interchanges $\mathcal T^{p,q}$ and $\mathcal T^{q,p}$, and likewise the form sheaves $\mathcal A^{p,q}$ and $\mathcal A^{q,p}$. These decompositions require only $J^2=-1$.
:::

:::{.definition #def:calculus-integrable title="Integrability" defines="integrable almost complex structure; integrable|integrable"}
An @{term:def:calculus-almost-complex} is @{term:def:calculus-integrable/integrable} if $[\mathcal T^{0,1},\mathcal T^{0,1}]\subseteq\mathcal T^{0,1}$. The bracket is that of smooth complex @{term:def:calculus-tangent/vector-fields}&#32;[@Huy05, Proposition 2.6.17].
:::

:::{.proposition #prop:calculus-integrability-differential title="Integrability and the exterior differential"}
Integrability is equivalent to $d=\partial+\bar\partial$ on all complex differential forms. Under these conditions $\partial^2=\bar\partial^2=0$ and $\partial\bar\partial+\bar\partial\partial=0$ [@Huy05, Propositions 2.6.15–2.6.17 and Corollary 2.6.18].
:::

:::{.proof title="The annihilator of the distribution"}

For $\alpha\in\mathcal A^{1,0}$ and $v,w\in\mathcal T^{0,1}$, the exterior derivative formula gives $d\alpha(v,w)=-\alpha([v,w])$. Thus bracket closure is equivalent to the vanishing of the $(0,2)$-component of $d\alpha$ for all such $\alpha$.

Complex conjugation gives the corresponding vanishing of the $(2,0)$-component on $\mathcal A^{0,1}$. Functions and one-forms generate the exterior algebra locally, so the graded Leibniz rule gives $d=\partial+\bar\partial$ in every degree (@def:graded-object). The converse follows by applying this equality to one-forms.

Separate the distinct bidegrees in $0=d^2=\partial^2+\partial\bar\partial+\bar\partial\partial+\bar\partial^2$. Each component vanishes. $\square$
:::

:::{.remark #rmk:calculus-nonintegrable-types title="The differential before integrability"}
For an arbitrary @{term:def:calculus-almost-complex}, $d$ can also have components of bidegrees $(2,-1)$ and $(-1,2)$. On functions these components vanish, so $df=\partial f+\bar\partial f$ always holds. On one-forms they are exactly the components tested in the proof of @prop:calculus-integrability-differential. It is therefore essential to impose integrability before using a Dolbeault complex.
:::

:::{.theorem #thm:calculus-newlander-nirenberg title="Newlander–Nirenberg"}
An integrable smooth @{term:def:calculus-almost-complex} is induced by a complex atlas [@Huy05, Theorem 2.6.19]. This is the analytic existence theorem used here.
:::

:::{.construction #cons:calculus-holomorphic-sheaves title="Holomorphic functions and forms" defines="$Z$; $\mathcal O_Z$; $\Omega_Z^p$"}
For an integrable $J$, write @{term:cons:calculus-holomorphic-sheaves} for $(M,J)$, the resulting complex manifold. Its sheaves of holomorphic functions and forms are

\begin{align*}
\mathcal O_Z&=\ker(\bar\partial:\mathcal B\to\mathcal A^{0,1}),\\
\Omega_Z^p&=\ker(\bar\partial:\mathcal A^{p,0}\to\mathcal A^{p,1}).
\end{align*}

Indeed, in complex coordinates $z^1,\ldots,z^n$, the equation $\bar\partial f=0$ is the Cauchy–Riemann equation, and $\bar\partial(\sum f_I\,dz^I)=0$ says that every coefficient $f_I$ is holomorphic [@Huy05, Proposition 2.6.11]. The smooth sheaf $\mathcal T^{1,0}$ is the @{term:def:extension-of-scalars} of the holomorphic tangent sheaf $\mathcal T_Z$: $\mathcal B\otimes_{\mathcal O_Z}\mathcal T_Z\cong\mathcal T^{1,0}$. In coordinates, both sides have the frame $\partial/\partial z^j$ with smooth complex coefficients.
:::

:::{.definition #def:calculus-holomorphic-map title="Maps preserving complex structures" defines="pseudoholomorphic map; pseudoholomorphic|pseudoholomorphic"}
A smooth map $q:(M,J_M)\to(N,J_N)$ is @{term:def:calculus-holomorphic-map/pseudoholomorphic} if $dq\circ J_M=(q^*J_N)\circ dq$. If the structures are integrable, this is the coordinate Cauchy–Riemann condition for a holomorphic map. @{term:def:pullback-square/initial-pullback} then gives $q^{-1}\mathcal O_{(N,J_N)}\to\mathcal O_{(M,J_M)}$.
:::

### The algebraic analogue

On a smooth $\mathbb R$-scheme $X$, one can likewise specify $J\in\operatorname{End}_{\mathcal O_X}(\mathcal T_{X/\mathbb R})$ with $J^2=-1$. On $X_{\mathbb C}$ its pullback has the two eigensubbundles of @prop:calculus-eigensheaves, and bracket closure is an algebraic condition on these distributions. Smooth base change identifies the pulled-back @{term:def:calculus-tangent} with $\mathcal T_{X_{\mathbb C}/\mathbb C}$ [@stacks-02G1; @stacks-01V0].

These data are an endomorphism and involutive distributions on an algebraic tangent sheaf. The Newlander–Nirenberg conclusion concerns @{term:def:smooth-manifold/smooth-manifolds}. In particular, replacing $\mathcal O_{X_{\mathbb C}}$ by a kernel of a projected derivation does not, by that theorem, produce an algebraic scheme. Algebraic base change and the recovery of holomorphic functions on a @{term:def:smooth-manifold/smooth-manifold} are different constructions.

## Holomorphic bundles and their connections {#sec-calculus-holomorphic-connections}

Let $Z$ be a complex manifold, $\mathcal B=C^\infty_Z(\mathbb C)$, and $\mathcal E$ a @{term:def:finite-locally-free-module/finite-locally-free} $\mathcal B$-module. Write $\mathcal A^{p,q}(\mathcal E)=\mathcal A^{p,q}\otimes_{\mathcal B}\mathcal E$.

:::{.definition #def:calculus-dolbeault-operator title="Dolbeault operator" defines="Dolbeault operator; integrable Dolbeault operator"}
A @{term:def:calculus-dolbeault-operator} on $\mathcal E$ is a $\mathbb C$-linear sheaf map $\bar\partial_{\mathcal E}:\mathcal E\to\mathcal A^{0,1}(\mathcal E)$ satisfying $\bar\partial_{\mathcal E}(as)=\bar\partial a\otimes s+a\bar\partial_{\mathcal E}s$. Extend it to forms by the graded Leibniz rule. It is integrable if $\bar\partial_{\mathcal E}^2=0$.
:::

:::{.theorem #thm:calculus-koszul-malgrange title="Holomorphic structures from Dolbeault operators"}
An @{term:def:calculus-dolbeault-operator/integrable-dolbeault-operator} determines a holomorphic vector bundle with sheaf of holomorphic sections $\mathcal E^{\mathrm{hol}}=\ker\bar\partial_{\mathcal E}$. This sheaf is locally free over $\mathcal O_Z$, and multiplication identifies $\mathcal B\otimes_{\mathcal O_Z}\mathcal E^{\mathrm{hol}}$ with $\mathcal E$. Conversely, each holomorphic vector bundle determines such an operator [@Huy05, Theorem 2.6.26]. The analytic local existence of holomorphic frames is the content of the theorem.
:::

:::{.definition #def:calculus-compatible-holomorphic title="Compatibility with a holomorphic structure" defines="compatible with the holomorphic structure"}
A smooth complex connection (@def:calculus-connection) $\nabla$ is @{term:def:calculus-compatible-holomorphic} if its $(0,1)$-part is $\bar\partial_{\mathcal E}$ [@Huy05, Definition 4.2.12].
:::

:::{.definition #def:calculus-holomorphic-connection title="Holomorphic connection" defines="holomorphic connection"}
A @{term:def:calculus-holomorphic-connection} on $\mathcal E^{\mathrm{hol}}$ is a $\mathbb C$-linear sheaf map $D:\mathcal E^{\mathrm{hol}}\to\Omega_Z^1\otimes_{\mathcal O_Z}\mathcal E^{\mathrm{hol}}$ satisfying $D(as)=da\otimes s+aDs$ for holomorphic $a,s$ [@Huy05, Definition 4.2.17].
:::

:::{.proposition #prop:calculus-curvature-types title="Curvature and the Dolbeault operator"}
For a smooth complex connection (@def:calculus-connection), $(\nabla^{0,1})^2=F_\nabla^{0,2}$. Thus $F_\nabla^{0,2}=0$ makes $\nabla^{0,1}$ a holomorphic structure by @thm:calculus-koszul-malgrange. If $\nabla$ is compatible with a fixed holomorphic structure, its $(1,0)$-part restricts to a @{term:def:calculus-holomorphic-connection} exactly when $F_\nabla^{1,1}=0$.
:::

:::{.proof title="Calculation in a holomorphic frame"}

In the expansion of $d_\nabla^2$, the $(0,2)$-component on sections is $(\nabla^{0,1})^2$, since $d$ has only the two integrable bidegrees.

For a compatible connection, choose a local holomorphic frame. Its connection matrix $A$ has type $(1,0)$, so $F^{1,1}=\bar\partial A$ by @prop:calculus-local-curvature.

Its $(1,0)$-part preserves holomorphic sections exactly when the coefficients of $A$ are holomorphic, which is equivalent to $\bar\partial A=0$. $\square$
:::

:::{.remark #rmk:calculus-holomorphic-versus-smooth title="Extension and flatness"}
Locally $D=\partial+A$ with $A$ a holomorphic matrix of one-forms. Its smooth extension, together with $\bar\partial_{\mathcal E}$, gives $\nabla=D+\bar\partial_{\mathcal E}$. It has curvature of type $(2,0)$, namely $\partial A+A\wedge A$. Thus a @{term:def:calculus-holomorphic-connection} need not be flat. Conversely, a flat smooth complex connection induces both a holomorphic structure and a @{term:def:calculus-holomorphic-connection}, by @prop:calculus-curvature-types. A real connection on a real bundle with $J$ must preserve $J$ before this conclusion can be applied to the associated complex bundle.
:::

## Hermitian metrics and the Chern connection {#sec-calculus-hermitian}

:::{.definition #def:calculus-sesquilinear title="Sesquilinear pairings" defines="sesquilinear pairing; parallel pairing; flat pairing"}
For smooth complex bundles $\mathcal E,\mathcal F$, a @{term:def:calculus-sesquilinear} is a $\mathcal B$-linear map $b:\mathcal E\otimes_{\mathcal B}\overline{\mathcal F}\to\mathcal B$. We write $b(s,t)$ for $b(s,\bar t)$. Thus $b(as,ct)=a\bar c\,b(s,t)$.

Given complex @{term:def:calculus-connection/connections} on the bundles, the pairing is *parallel* if

\begin{align*}
db(s,t)&=b(\nabla^{\mathcal E}s,t)+b(s,\nabla^{\mathcal F}t).
\end{align*}

Here forms in the second argument are conjugated. If the base is a complex manifold, the two type components of this identity are

\begin{align*}
\partial b(s,t)&=b(\nabla^{\mathcal E,1,0}s,t)+b(s,\nabla^{\mathcal F,0,1}t),\\
\bar\partial b(s,t)&=b(\nabla^{\mathcal E,0,1}s,t)+b(s,\nabla^{\mathcal F,1,0}t).
\end{align*}

This says that the @{term:cons:calculus-induced-connections} on $(\mathcal E\otimes\overline{\mathcal F})^\vee$ annihilates $b$. For flat bundles one also calls $b$ a @{term:def:calculus-sesquilinear/flat-pairing}. Neither positivity nor nondegeneracy is required.
:::

:::{.definition #def:calculus-hermitian-metric title="Hermitian metric" defines="Hermitian metric; hermitian-metrics|Hermitian metrics"}
A @{term:def:calculus-hermitian-metric} on a smooth complex vector bundle is a $\mathcal B$-linear pairing $h:\mathcal E\otimes_{\mathcal B}\overline{\mathcal E}\to\mathcal B$ with $h(s,\bar t)=\overline{h(t,\bar s)}$ and positive-definite values on each @{term:def:fiber-cofiber}. We abbreviate it to $h(s,t)$; it is linear in the first argument and conjugate-linear in the second.
:::

:::{.remark #rmk:calculus-hermitian-adjoints title="Hermitian symmetry as an equality of sheaf maps"}
The pairing $h$ induces two adjoints

\begin{align*}
h_1:\mathcal E&\longrightarrow(\overline{\mathcal E})^\vee,&
h_2:\overline{\mathcal E}&\longrightarrow\mathcal E^\vee.
\end{align*}

Conjugating $h_2$ and using double conjugation and the natural identification $\overline{\mathcal E^\vee}\cong(\overline{\mathcal E})^\vee$ gives another map with the source and target of $h_1$. Explicitly,

\begin{align*}
(\overline{h_2}(s))(\bar t)&=\overline{h(t,\bar s)}.
\end{align*}

Thus Hermitian symmetry is exactly $h_1=\overline{h_2}$. In the algebraic base-change setting, replace conjugation of modules by $\sigma^*$ and use the canonical identifications $\sigma^{*2}\mathcal E\cong\mathcal E$ and $\sigma^*(\mathcal E^\vee)\cong(\sigma^*\mathcal E)^\vee$. The same equality expresses conjugate symmetry of a pairing $\mathcal E\otimes\sigma^*\mathcal E\to\mathcal O_{X_{\mathbb C}}$.
:::

:::{.definition #def:calculus-hermitian-connection title="Hermitian connection" defines="Hermitian connection; hermitian|Hermitian"}
A smooth complex connection (@def:calculus-connection) is @{term:def:calculus-hermitian-connection/hermitian} if $dh(s,t)=h(\nabla s,t)+h(s,\nabla t)$. Forms in the second argument are conjugated: $h(s,\alpha\otimes t)=\bar\alpha h(s,t)$ [@Huy05, Definition 4.2.9].
:::

:::{.theorem #thm:calculus-chern title="Chern connection"}
For a holomorphic vector bundle with @{term:def:calculus-hermitian-metric} $h$, there is a unique @{term:def:calculus-hermitian-connection} $\nabla^{\mathrm{Ch}}$ whose $(0,1)$-part is $\bar\partial_{\mathcal E}$. Its @{term:def:calculus-curvature} has type $(1,1)$ [@Huy05, Proposition 4.2.14 and §4.3].
:::

:::{.proof title="The metric matrix in a holomorphic frame"}
In the frame convention of @prop:calculus-local-curvature, put $H_{ij}=h(e_i,e_j)$.

Compatibility with $\bar\partial_{\mathcal E}$ forces $A$ to have type $(1,0)$. Metric compatibility is $dH=A^{\mathsf t}H+H\bar A$. Its $(1,0)$-part gives $A^{\mathsf t}=(\partial H)H^{-1}$, or $A=(H^{\mathsf t})^{-1}\partial H^{\mathsf t}$.

This formula defines a local connection (@def:calculus-connection) satisfying both compatibility conditions: the $(0,1)$-part of the metric equation is the conjugate transpose of the $(1,0)$-part. Uniqueness makes these local connections agree on overlaps.

Put $K=H^{\mathsf t}$. Differentiating $K^{-1}K=1$ gives $\partial K^{-1}=-K^{-1}(\partial K)K^{-1}$, hence $\partial A+A\wedge A=0$. There is no $(0,2)$-component, and $F^{\mathrm{Ch}}=\bar\partial A$ has type $(1,1)$. $\square$
:::

:::{.example #ex:calculus-chern-line title="Chern curvature of a Hermitian line bundle"}
If $e$ is a holomorphic frame with $h(e,e)=e^{-\varphi}$ for a smooth real function $\varphi$, then $A=-\partial\varphi$ and $F^{\mathrm{Ch}}=\partial\bar\partial\varphi$. This follows directly from the proof of @thm:calculus-chern. The Chern connection is always @{term:def:calculus-compatible-holomorphic}; it is a @{term:def:calculus-holomorphic-connection} only if this curvature vanishes, by @prop:calculus-curvature-types.
:::

For a holomorphic line bundle $L$ on a compact complex manifold,
*positive* means that some @{term:def:calculus-hermitian-metric} has positive Chern
curvature $(i/2\pi)F^{\mathrm{Ch}}$. Kodaira's embedding theorem says
that such a line bundle is ample and makes the manifold projective;
conversely, an ample line bundle has a positive metric, obtained from
the Fubini–Study metric after a suitable tensor power. Thus the
curvature condition is an analytic criterion for algebraic
projectivity [@Huy05, §4.3; @Voi07].

## Kähler geometry {#sec-calculus-kahler}

:::{.definition #def:calculus-almost-hermitian title="Almost Hermitian structure" defines="almost Hermitian structure; Hermitian structure"}
An @{term:def:calculus-almost-hermitian} on a smooth real manifold is a pair $(J,g)$ consisting of an @{term:def:calculus-almost-complex} and a @{term:def:calculus-riemannian} with $g(Ju,Jv)=g(u,v)$. It is Hermitian when $J$ is integrable [@Huy05, Definition 3.1.1].
:::

:::{.proposition #prop:calculus-compatible-metric title="Constructing a compatible metric"}
For an @{term:def:calculus-almost-complex} $J$ and any @{term:def:calculus-riemannian} $g_0$, the formula $g(u,v)=\tfrac12(g_0(u,v)+g_0(Ju,Jv))$ defines a $J$-compatible @{term:def:calculus-riemannian}&#32;[@Huy05, Exercise 3.1.1].
:::

:::{.proof title="Averaging"}
The pairing is smooth and symmetric, and $g(u,u)>0$ for nonzero $u$ because $g_0(u,u)>0$. Substitution of $J^2=-1$ gives $g(Ju,Jv)=g(u,v)$. $\square$
:::

:::{.construction #cons:calculus-fundamental-form title="Fundamental two-form" defines="fundamental two-form; $\omega$; $h$; omega|$\omega$"}
For an @{term:def:calculus-almost-hermitian} define $\omega(u,v)=g(Ju,v)$ and $h(u,v)=g(u,v)-i\omega(u,v)$ on $(\mathcal T_M)_J$. Then

\begin{align*}
g(u,v)&=\omega(u,Jv),& g&=\operatorname{Re}h,& \omega&=-\operatorname{Im}h.
\end{align*}

The identity $g(Ju,v)=-g(u,Jv)$ proves that @{term:cons:calculus-fundamental-form/omega} is @{term:def:alternating-form/alternating}. Perfectness of $g$ and invertibility of $J$ prove that $\omega$ is @{term:def:polarization/nondegenerate}. Also $h(Ju,v)=ih(u,v)$, $h(v,u)=\overline{h(u,v)}$, and $h(u,u)=g(u,u)>0$ for nonzero tangent vectors. Thus $h$ is a @{term:def:calculus-hermitian-metric} with the convention of @def:calculus-hermitian-metric. Closure of $\omega$ is an additional differential condition [@Huy05, §1.2 and Definition 3.1.1].
:::

:::{.remark #rmk:calculus-hermitian-reconstruction title="Equivalent forms of a Hermitian metric"}
The same construction works for any real vector bundle with complex structure $J$. Conversely, a @{term:def:calculus-hermitian-metric} $h$ on $\mathcal E_J$ gives the $J$-invariant positive symmetric pairing $g=\operatorname{Re}h$ and the alternating pairing $\omega=-\operatorname{Im}h$. Starting instead with an alternating pairing satisfying

\begin{align*}
\omega(Ju,Jv)&=\omega(u,v),&\omega(u,Ju)&>0\quad(u\ne0),
\end{align*}

we recover $g(u,v)=\omega(u,Jv)$ and $h=g-i\omega$. Indeed,
$\omega(v,Ju)=-\omega(Ju,v)=\omega(u,Jv)$ proves symmetry, and the displayed conditions prove positivity and $J$-invariance. These constructions are inverse. On the tangent bundle, $\omega$ is symplectic precisely when it is also closed; compatibility and positivity alone give an @{term:def:calculus-almost-hermitian}.
:::

:::{.remark #rmk:calculus-hermitian-normalization title="Normalization on the i-eigensheaf"}
Let $g_{\mathbb C}$ be the complex-bilinear extension of $g$ and $\xi(u)=\tfrac12(u-iJu)$. Expanding gives $g_{\mathbb C}(\xi(u),\overline{\xi(v)})=\tfrac12h(u,v)$. Thus $h$ on $(\mathcal T_M)_J$ corresponds to twice this restricted pairing on $\mathcal T^{1,0}$. The factor does not change its Chern connection, because it is a positive constant [@Huy05, Lem. 1.2.17 and Prop. 4.2.14].
:::

:::{.definition #def:calculus-symplectic title="Symplectic form" defines="symplectic form"}
A @{term:def:calculus-symplectic} is a closed two-form $\omega$ whose adjoint (@def:adjoint-morphism) $\omega^\flat:\mathcal T\to\mathcal T^\vee$ is an @{term:def:isomorphism-of-objects/isomorphism}. This definition applies to @{term:def:smooth-manifold/smooth-manifolds} and to relative differential forms on smooth @{term:def:scheme-as-lrs/schemes}.
:::

:::{.definition #def:calculus-almost-kahler title="Almost Kähler structure" defines="almost Kähler structure; almost-k-hler|almost Kähler"}
An @{term:def:calculus-almost-hermitian} is @{term:def:calculus-almost-kahler/almost-k-hler} if its fundamental form is closed.
:::

:::{.definition #def:calculus-kahler title="Kähler structure" defines="Kähler structure"}
A @{term:def:calculus-kahler} is an integrable @{term:def:calculus-almost-hermitian} with $d\omega=0$ [@Huy05, Definition 3.1.6].
:::

:::{.theorem #thm:calculus-kahler-equivalences title="Parallel complex structures"}
For an almost Hermitian manifold $(M,J,g)$ with Levi-Civita connection (@def:calculus-connection) $\nabla$, the following are equivalent:

1. $(M,J,g)$ is Kähler.
2. $\nabla^{\operatorname{End}(\mathcal T_M)}J=0$.
3. $\nabla\omega=0$.

If these conditions hold, $\nabla$ induces the Chern connection on $\mathcal T^{1,0}$ [@Huy05, Propositions 4.A.7–4.A.9].
:::

:::{.proof title="Torsion, type, and the metric"}

Metric compatibility gives $(\nabla_u\omega)(v,w)=g((\nabla_uJ)v,w)$. Perfectness of $g$ proves the equivalence of conditions 2 and 3.

Assume condition 2. Complexifying $\nabla$ preserves both eigensubbundles. If $v,w$ have type $(0,1)$, torsion-freeness gives $[v,w]=\nabla_vw-\nabla_wv$ of type $(0,1)$, so $J$ is integrable. Moreover a parallel two-form for a @{term:def:calculus-torsion/torsion-free-connection} is closed: expanding the exterior differential gives $d\omega(u,v,w)=\sum_{\mathrm{cyc}}(\nabla_u\omega)(v,w)=0$. Thus condition 1 holds.

Assume condition 1 and choose holomorphic coordinates. Write $g_{j\bar k}=g_{\mathbb C}(\partial_{z^j},\partial_{\bar z^k})$. Closure of $\omega=i\sum g_{j\bar k}\,dz^j\wedge d\bar z^k$ gives $\partial_\ell g_{j\bar k}=\partial_j g_{\ell\bar k}$ and its conjugate. The Koszul formula then gives

\begin{align*}
g_{\mathbb C}(\nabla_{\partial_\ell}\partial_j,\partial_k)&=0,\\
2g_{\mathbb C}(\nabla_{\partial_{\bar\ell}}\partial_j,\partial_{\bar k})
&=\partial_{\bar\ell}g_{j\bar k}-\partial_{\bar k}g_{j\bar\ell}=0,\\
2g_{\mathbb C}(\nabla_{\partial_{\bar\ell}}\partial_j,\partial_k)
&=\partial_jg_{k\bar\ell}-\partial_kg_{j\bar\ell}=0.
\end{align*}

The pairing between the two tangent types is @{term:def:polarization/perfect}. The first equation makes $\nabla_{\partial_\ell}\partial_j$ of type $(1,0)$; the last two give $\nabla_{\partial_{\bar\ell}}\partial_j=0$. Conjugating proves preservation of the other type. Hence condition 2 holds.

The last computation gives $\nabla^{0,1}=\bar\partial$ on $\mathcal T^{1,0}$. Preservation of $g$ and $J$ gives Hermitian compatibility. The uniqueness in @thm:calculus-chern identifies the @{term:cons:calculus-induced-connections}. $\square$
:::

:::{.remark #rmk:calculus-parallel-J title="A parallel endomorphism on a general bundle"}
For a real bundle with connection and complex structure $J_{\mathcal E}$, the condition of preserving complex scalar multiplication is

\begin{align*}
\nabla^{\operatorname{End}(\mathcal E)}J_{\mathcal E}
&=\nabla\circ J_{\mathcal E}-(1\otimes J_{\mathcal E})\circ\nabla=0.
\end{align*}

The composite $\nabla\circ J_{\mathcal E}$ alone is not this induced covariant derivative. The Kähler criterion in @thm:calculus-kahler-equivalences uses the tangent bundle, the Levi-Civita connection, and its torsion-freeness. For a general bundle, the displayed equation means that its complex structure is parallel.
:::

:::{.example #ex:calculus-euclidean-kahler title="The standard affine example"}
On $\mathbb R^{2n}$, with coordinates $x^j,y^j$, set $J\partial_{x^j}=\partial_{y^j}$, $J\partial_{y^j}=-\partial_{x^j}$, and $g=\sum_j(dx^j\otimes dx^j+dy^j\otimes dy^j)$. Then $\omega=\sum_jdx^j\wedge dy^j$, the connection matrix in the coordinate frame is zero, and $\nabla J=0$. Theorem @thm:calculus-kahler-equivalences recovers the standard @{term:def:calculus-kahler} with coordinates $z^j=x^j+iy^j$. The same polynomial tensors exist on $\mathbb A^{2n}_{\mathbb R}$; their real-point realization is this manifold calculation.
:::

::: {.remark #rmk:calculus-frolicher title="From the sheaf of forms to Hodge cohomology"}
For a complex manifold $X$, the holomorphic de Rham complex
$\Omega_X^\bullet$ gives the Frölicher spectral sequence
$$
E_1^{p,q}=H^q(X,\Omega_X^p)
\Longrightarrow H^{p+q}(X,\CC).
$$
If $X$ is compact Kähler, it degenerates at $E_1$ and identifies
$H^q(X,\Omega_X^p)$ with the Hodge summand $H^{p,q}(X)$
[@Huy05, Cor. 3.2.12 and Ex. 3.2.14]. Thus the sheaf-theoretic differentials in this
chapter lead directly to the Hodge decomposition used in
@sec-hsd-hodge-structures.
:::

## Geometric fibers, étale maps, and analytification

A geometric point of $S$ is a map $\bar s:\operatorname{Spec}\Omega\to S$
with $\Omega$ algebraically closed. For $f:X\to S$, its geometric fiber
is $X_{\bar s}=X\times_S\operatorname{Spec}\Omega$. A scheme over a field
$k$ is geometrically integral when it remains integral after every
field extension of $k$; equivalently it is geometrically reduced and
geometrically irreducible. These conditions concern fibers after base
change, rather than only the underlying points of $X$
[@stacks-0366].

An étale morphism is smooth of relative dimension zero. Thus it is
flat and locally of finite presentation, and has vanishing relative
differentials $\Omega^1_{X/S}=0$. Conversely, a smooth map with
$\Omega^1_{X/S}=0$ is étale. On a chosen site, a $G$-torsor is a
sheaf with a $G$-action that is locally isomorphic to $G$ acting
on itself. When represented by a scheme, this gives a principal
homogeneous $G$-space over the base. The topology matters: a torsor
under a finite étale group is étale locally trivial, while a
$\mu_p$-torsor in characteristic $p$ may require an fppf cover
[@stacks-03PA; @stacks-0497].

For a projective complex scheme $X$, analytification carries coherent
algebraic sheaves to coherent analytic sheaves. GAGA identifies these
categories and their cohomology, so the algebraic and analytic de
Rham constructions can be compared through this functor. The
equivalence requires properness; an arbitrary finite-type complex
scheme has an analytification but does not satisfy this GAGA
equivalence [@Ser56].

## Comparing the geometric settings {#sec-calculus-comparison}

| Construction | Algebraic setting | Smooth or complex-analytic setting |
| --- | --- | --- |
| Differentials | $\Omega^1_{X/S}$ represents relative algebraic derivations. | Smooth or holomorphic differentials satisfy the corresponding chain rule. |
| Vector bundles | Finite locally free $\mathcal O_X$-modules. | Finite locally free modules over $C^\infty_M$ or $\mathcal O_Z$. |
| Connection | A relative sheaf map satisfying the Leibniz rule. | The same formula in the chosen smooth or holomorphic differential algebra. |
| Curvature | $F_\nabla=d_\nabla\nabla$ is $\mathcal O_X$-linear. | The same tensor also controls local parallel transport. |
| Complexification | Base change along $\operatorname{Spec}\mathbb C\to\operatorname{Spec}\mathbb R$. | Complexification of functions and bundles on a fixed manifold. |
| Integrability of $J$ | Bracket closure of the eigendistributions is an algebraic condition. | Newlander–Nirenberg yields complex charts and $\mathcal O_Z=\ker\bar\partial$. |
| Metric | A perfect symmetric pairing; positivity needs specified ordered fibers. | A Riemannian or Hermitian metric includes positivity on every real or complex tangent fiber. |
| Kähler condition | One can state the tensor equations for algebraic $J,g,\omega$. | The Kähler structure combines integrability, positivity, and $d\omega=0$. |

For a smooth separated finite-type $\mathbb R$-scheme, algebraic tangent tensors restrict to smooth tensors on its real-point manifold. Smooth local coordinates identify the algebraic and smooth tangent fibers there; the coordinate formulas for brackets and differentials agree. Thus an algebraic @{term:def:calculus-perfect-metric} that is @{term:def:definiteness/positive-definite} on real tangent fibers, together with a compatible algebraic $J$ satisfying $J^2=-1$ and bracket integrability, gives a @{term:def:calculus-kahler} on the real locus if its fundamental form is closed. This applies @thm:calculus-newlander-nirenberg and @def:calculus-kahler to the restricted tensors; it does not identify the algebraic scheme with that locus.

For a smooth complex algebraic variety, analytification gives a complex manifold with its canonical complex structure. An algebraic bundle or connection gives a holomorphic bundle or connection there. A @{term:def:calculus-hermitian-metric} is additional smooth data. In particular, the existence of an algebraic or @{term:def:calculus-holomorphic-connection} and the existence of a Chern connection are different assertions.

## Sources

The chapter synthesizes the calculus, Riemannian geometry, and Hermitian geometry passages of the *Hermitian Symmetric Domains* notes formerly at `~/notes/Class_Notes/2024/Dissertation/archive/unused_sections/140_HSD.md` and `~/notes/diss/archive/unused_sections/140_HSD.md`. Their homogeneous-space models, Grassmannians, @{term:def:hsd-symmetric-space/hermitian-symmetric} domains, and arithmetic compactifications are in @sec-symmetric-spaces-period-domains.

The archived attributions are Katz [@Kat70] and Ramanan [@Ram04] for connections; Hanselka–Kummer [@HK24] for real pairings and @{term:def:calculus-conjugate/conjugate-modules}; Narasimhan–Ramanan [@NR69] for holomorphic bundles; and Helgason [@Hel01, Chapter VIII] for Hermitian geometry. These record the sources named in the original notes. The references below give the specific treatments used for the statements and corrections in this chapter.

- [@Ram04, Chapters 1–2]: manifolds as spaces with function sheaves, tangent sheaves, and differential forms; Chapter 5: connections, @{term:cons:calculus-induced-connections/induced-connections}, curvature, and @{term:cons:calculus-transport/parallel-transport}; Chapters 6–7: torsion and Riemannian geometry.
- [@Huy05, §1.2]: complexification and Hermitian linear algebra; §2.6: integrability and holomorphic sheaves; §3.1: Kähler forms; §§4.2–4.3: compatible connections and Chern curvature; Appendix 4.A: the Levi-Civita comparison.
- [@Car92, Chapter 8, §4]: complete constant-curvature manifolds and their universal covers.
- [@The25, Section 17.28, Tag 08RL; Definition 17.30.1, Tag 0FKM]: relative differentials and their de Rham differential.
- [@stacks-023T]: effective descent of quasicoherent sheaves.
