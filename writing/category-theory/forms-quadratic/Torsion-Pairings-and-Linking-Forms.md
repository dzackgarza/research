# Torsion pairings and linking forms {#sec-torsion-linking-forms}

Let $R$ be a Dedekind [domain]{.other-sense} with fraction field $K$.

## Torsion-valued pairings {#sec-torsion-pairings}

::: {.definition #def:torsion-pairing title="Pairings on finite-length modules" defines="$\mathcal B_{R,W}^{\mathrm{fl}}$; torsion linking pairing"}
For $W\in R\text{-}\mathbf{Mod}$, let $\mathcal B_{R,W}^{\mathrm{fl}}$ be the @{term:def:property-structure-stuff/replete-full-subcategory} of the fixed-value bilinear form category $\mathcal B_{R,W}$ of @def:form-categories on objects $(T,b)$ whose module component $T$ has finite @{term:def:module-of-finite-length/length} over $R$. No nondegeneracy or symmetry is assumed.

A @{term:def:torsion-pairing/torsion-linking-pairing} is a bilinear form
$$
b\colon T\tensor_RT\longrightarrow K/R
$$
with $T$ @{term:def:module-of-finite-length/of-finite-length}; equivalently, it is an object of $\mathcal B_{R,K/R}^{\mathrm{fl}}$. The left and @{term:def:pairing-adjoints/right-adjoints} and their [complete]{.other-sense} @{term:def:pairing-adjoints/radical}–@{term:def:pairing-adjoints/coradical} @{term:def:exact-pair/exact-sequences} are the restrictions of @def:pairing-adjoints.
:::

::: {.definition #def:torsion-Pontryagin-dual title="The dual of a finite torsion module" defines="torsion dual; t-dagger|$T^\dagger$; evaluation morphism; eta-t|$\eta_T$; dual; evaluation"}
For a finite-length $R$-module $T$, define the @{term:def:torsion-Pontryagin-dual} and its @{term:def:torsion-Pontryagin-dual/evaluation-morphism} by
$$
T^\dagger\definedas\Hom_R(T,K/R),
\qquad
\eta_T\colon T\longrightarrow T^{\dagger\dagger}.
$$
The @{term:def:cells/morphism} $\eta_T$ is induced by @{term:def:torsion-Pontryagin-dual/evaluation} $T\tensor_RT^\dagger\too K/R$, $x\tensor\varphi\mapsto\varphi(x)$, under the tensor–Hom @{term:def:adjunction} of @def:closed-monoidal.
:::

::: {.proposition #prop:torsion-duality-exact title="Exact self-duality of finite torsion modules"}
The contravariant functor $(-)^\dagger$ is @{term:def:exact-complex/exact} on the category of finite-length $R$-modules. The map $\eta_T$ is an @{term:def:isomorphism-of-objects/isomorphism} for every finite-length @{term:def:torsion-module} $T$. If $R$ is not a field, every finite-length module is @{term:def:torsion-module/torsion}; if $R=K$ is a field, then $T^\dagger=0$ and $\eta_T$ is an @{term:def:isomorphism-of-objects/isomorphism} exactly when $T=0$.

For a @{term:def:exact-complex/short-exact-sequence}
$$
0\too T_1\too T_2\too T_3\too0
$$
the @{term:def:torsion-Pontryagin-dual/dual} sequence
$$
0\too T_3^\dagger\too T_2^\dagger\too T_1^\dagger\too0
$$
is @{term:def:exact-pair/exact}, and $T^\dagger$ has the same finite @{term:def:module-of-finite-length/length} as $T$ at each nonzero prime of $R$.
:::

::: {.proof}
The module $K/R$ is @{term:def:injective-map/injective}. Indeed, every nonzero ideal $I$ is @{term:def:projective-module/projective} (see [@stacks-0AUW]), so a map $I\to K/R$ lifts to a map $g\colon I\to K$. Choose $0\ne a\in I$; linearity gives $a g(x)=x g(a)$ for $x\in I$, so $g(x)=cx$ with $c=g(a)/a\in K$. Multiplication by $c$ extends $g$ to $R$, and composition with $K\to K/R$ extends the original map. Baer's criterion [@stacks-0AVF] gives injectivity, hence exactness of $\Hom_R(-,K/R)$.

A finite-length @{term:def:torsion-module} is the direct sum of its primary components at nonzero primes. Over the discrete valuation ring $R_{\mathfrak p}$, choose a uniformizer $\pi$. The @{term:def:torsion-Pontryagin-dual/dual} of $R_{\mathfrak p}/\pi^eR_{\mathfrak p}$ is $\pi^{-e}R_{\mathfrak p}/R_{\mathfrak p}$, which has the same @{term:def:module-of-finite-length/length}. The @{term:def:torsion-Pontryagin-dual/evaluation} pairing is $([x],[y/\pi^e])\mapsto xy/\pi^e+R_{\mathfrak p}$, and it identifies the @{term:def:cyclic-module} with its double @{term:def:torsion-Pontryagin-dual/dual}. Finite direct sums give $\eta_T$ and the asserted local @{term:def:module-of-finite-length/lengths}.

If $R$ is not a field, every [maximal]{.other-sense} ideal is nonzero, so a composition series of a finite-length module has @{term:def:torsion-module/torsion} factors and the module is @{term:def:torsion-module/torsion}. If $R=K$, then $K/R=0$ and $\eta_T$ is the zero map $T\to0$, proving the remaining assertions.
:::

::: {.proposition #prop:torsion-perfectness title="Nondegenerate linking pairings are perfect"}
Let $b\colon T\tensor_RT\too K/R$ be a @{term:def:form-axioms/symmetric} pairing on a finite-length $R$-module $T$, with @{term:def:pairing-adjoints/adjoint} (@def:polarization)
$$
b^\sharp\colon T\longrightarrow T^\dagger.
$$
Then $\ker(b^\sharp)=0$ if and only if $b^\sharp$ is an @{term:def:isomorphism-of-objects/isomorphism}. If $T$ is @{term:def:torsion-module/torsion}, these conditions are also equivalent to $\operatorname{coker}(b^\sharp)=0$. Hence a @{term:def:form-axioms/symmetric} finite @{term:def:torsion-pairing/torsion-linking-pairing} is @{term:def:pairing-adjoints/nondegenerate} exactly when it is @{term:def:pairing-adjoints/perfect}.

The [complete]{.other-sense} @{term:def:exact-pair} is
$$
0\too\radic(b)\too T\xrightarrow{b^\sharp}T^\dagger
\twoheadrightarrow\operatorname{corad}(b)\too0.
$$
:::

::: {.proof}
For @{term:def:torsion-module/torsion} $T$, the modules $T$ and $T^\dagger$ have identical finite @{term:def:module-of-finite-length/lengths} at every prime by @prop:torsion-duality-exact. An @{term:def:injective-map/injective} @{term:def:cells/morphism} between them must have zero @{term:def:kernel-cokernel/cokernel}, and a surjective @{term:def:cells/morphism} must have zero @{term:def:kernel-cokernel}. Symmetry identifies the two @{term:def:pairing-adjoints/adjoints} of @def:pairing-adjoints, proving the [equivalence]{.other-sense} with nondegeneracy. The remaining case is $R=K$, when $b^\sharp\colon T\to0$ is @{term:def:injective-map/injective} exactly when $T=0$, equivalently when it is an @{term:def:isomorphism-of-objects/isomorphism}. Its @{term:def:kernel-cokernel/cokernel} is zero for every $T$, so @{term:def:kernel-cokernel/cokernel} vanishing alone is insufficient in this case.
:::

## Discriminant forms as categorical cokernels {#sec-torsion-discriminants}

::: {.theorem #thm:metric-discriminant-perfect-linking title="Metric-dual cokernels give perfect linking pairings"}
Let $L\in\mathbf{Lat}_R^{\mathrm{nd}}$ be a @{term:def:form-axioms/symmetric} integral @{term:def:lattice/lattice}. The metric @{term:def:torsion-Pontryagin-dual/dual} $L^\#=L^{\#R}$ of @def:metric-dual and its embedding $\iota_L\colon L\injects L^\#$ have the finite-length module @{term:def:kernel-cokernel/cokernel} sequence
$$
0\too L\xrightarrow{\iota_L}L^\#
\xrightarrow{\pi_L}A_L^\sharp\too0.
$$
The restricted bilinear form on $L^\#$ induces a pairing
$$
\begin{aligned}
\overline\beta_L\colon A_L^\sharp\tensor_R A_L^\sharp
&\longrightarrow K/R,\\
(\pi_L(x),\pi_L(y))&\longmapsto\beta_{L_K}(x,y)+R.
\end{aligned}
$$
This is a @{term:def:pairing-adjoints/perfect} @{term:def:form-axioms/symmetric} @{term:def:torsion-pairing/torsion-linking-pairing}. For $R=\bZ$, it is the composite of the @{term:def:discriminant/bilinear-discriminant-form} $A_L$ of @def:discriminant with the [canonical]{.other-sense} value-module inclusion $W_b(L)\injects\bQ/\bZ$.
:::

::: {.proof}
The formula descends along $\pi_L$ in both entries: $\beta_{L_K}(L,L^\#)\subseteq R$ by the metric-dual @{term:def:pullback-square}. If $x\in L^\#$ pairs integrally with every $y\in L^\#$, then $x\in(L^\#)^\#=L$ by @prop:metric-mixed-biduality, so the @{term:def:pairing-adjoints/adjoint} (@def:polarization) of $\overline\beta_L$ has zero @{term:def:kernel-cokernel}. By @prop:torsion-perfectness it is an @{term:def:isomorphism-of-objects/isomorphism}. The value-module [comparison]{.other-sense} for $R=\bZ$ is the universal property of the bilinear-module @{term:def:kernel-cokernel/cokernel} of @def:discriminant and the [canonical]{.other-sense} embedding of its value module in $\bQ/\bZ$.
:::

::: {.example #ex:rank-one-discriminant-linking title="The linking form of a rank-one lattice"}
For $R=\bZ$ and the integral rank-one @{term:def:lattice/lattice} $L=\generators{m}$ with $m>0$, the metric @{term:def:torsion-Pontryagin-dual/dual} is $L^\#=\tfrac1m\bZ$. Its @{term:def:kernel-cokernel/cokernel} $A_L^\sharp\isoto\bZ/m\bZ$ has @{term:def:pairing-adjoints/perfect} linking pairing
$$
\overline\beta_L(\bar a,\bar b)=\frac{ab}{m}+\bZ
\quad\text{in }\bQ/\bZ.
$$
If $m$ is [even]{.other-sense}, the corresponding quadratic discriminant refinement is $q_L(\bar a)=a^2/m+2\bZ$ in $\bQ/2\bZ$, with its natural value module as in @def:discriminant.
:::
