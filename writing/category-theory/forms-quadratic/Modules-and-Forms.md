# Modules and base change {#sec-module-categories}

Fix a @{term:def:operation-axioms/commutative} ring $R$.

::: {.definition #def:modules-over-ring title="Left modules" defines="$A\text{-}\mathbf{Mod}$; left-a--module|left $A$-module"}
For a ring $A$, a @{term:def:modules-over-ring/left-a--module} is an abelian @{term:def:group/group} $M$ with an action $A\times M\to M$ satisfying the distributive laws in both variables, $(ab)x=a(bx)$, and $1x=x$. Write $A\text{-}\mathbf{Mod}$ for the category of these modules and action-preserving additive maps.
:::

::: {.definition #def:right-module title="Right modules" defines="right module; right-a--module|right $A$-module; right modules"}
A @{term:def:right-module/right-a--module} is a left module over the opposite ring $A^{\opop}$ (@def:modules-over-ring).
:::

::: {.definition #def:bimodule title="Bimodules" defines="$(A,B)$-bimodule"}
For rings $A,B$, an @{term:def:bimodule} is a left $A$-module (@def:modules-over-ring) and right $B$-module (@def:right-module) on the same abelian @{term:def:group/group}, with $(ax)b=a(xb)$. Denote their category with maps linear for both actions by ${}_A\mathbf{Bimod}_B$.
:::

Forgetting one action yields $A\text{-}\mathbf{Mod}\longleftarrow{}_A\mathbf{Bimod}_B\too B^{\opop}\text{-}\mathbf{Mod}$. If $A$ is @{term:def:operation-axioms/commutative}, the identity $A=A^{\opop}$ identifies left and @{term:def:right-module} categories.

::: {.definition #def:extension-of-scalars title="Extension of scalars" defines="extension of scalars; initial-extension-of-scalars|Extension of scalars"}
Let $\varphi\colon A\to B$ be a homomorphism of @{term:def:operation-axioms/commutative} rings. The @{term:def:extension-of-scalars} is the functor $B\tensor_A-\colon A\text{-}\mathbf{Mod}\to B\text{-}\mathbf{Mod}$.
:::

::: {.proposition #prop:extension-restriction-adjunction title="Extension and restriction of scalars"}
@{term:def:extension-of-scalars/initial-extension-of-scalars} is @{term:def:adjunction/left-adjoint} to restriction of scalars:
$$
\adj{A\text{-}\mathbf{Mod}}{B\text{-}\mathbf{Mod}}{B\tensor_A-}{\Res_{\varphi}}.
$$
:::

::: {.proof}
For $M\in A\text{-}\mathbf{Mod}$ and $N\in B\text{-}\mathbf{Mod}$, a $B$-linear map $g\colon B\tensor_A M\to N$ gives the $A$-linear map $m\mapsto g(1\tensor m)$ into $\Res_\varphi N$. Conversely an $A$-linear map $h\colon M\to\Res_\varphi N$ gives $b\tensor m\mapsto bh(m)$ by the balanced tensor-product property. The constructions are inverse and natural in $M,N$.
:::

::: {.definition #def:module-base-change title="Base change of a bilinear map" defines="base change of a bilinear map; b-b|$b_B$; base-change|base change; initial-base-change|Base change"}
Let $\varphi\colon A\to B$ be a homomorphism of @{term:def:operation-axioms/commutative} rings and $b\colon M\tensor_A M\to W$ an $A$-linear map. The @{term:def:module-base-change/base-change} $b_B$ is the composite
$$
(B\tensor_A M)\tensor_B(B\tensor_A M)
\xrightarrow{\ \sim\ }B\tensor_A(M\tensor_A M)
\xrightarrow{B\tensor_A b}B\tensor_A W.
$$
The first map is the [canonical]{.other-sense} tensor @{term:def:functor-comparison/comparison} for @{term:def:extension-of-scalars}.
:::

On pure tensors the @{term:def:functor-comparison/comparison} sends $(c\tensor_A x)\tensor_B(d\tensor_A y)$ to $cd\tensor_A(x\tensor_A y)$. Thus $b_B(c\tensor_A x,d\tensor_A y)=cd\tensor_A b(x,y)$. For $W=A$, the @{term:def:isomorphism-of-objects/isomorphism} $B\tensor_AA\cong B$ gives $cd\,\varphi(b(x,y))$.

## Module properties {#sec-module-properties}

::: {.definition #def:module-subcategories title="Finitely generated modules" defines="finitely generated"}
An $R$-module $M$ is @{term:def:module-subcategories} if there is a surjective homomorphism $R^n\twoheadrightarrow M$ for some $n\geq0$.
:::

::: {.definition #def:free-module title="Free modules" defines="free module; free|free; free-modules|free modules; initial-free|Free"}
An $R$-module $M$ is @{term:def:free-module/free} if $M\cong R^{(I)}$ for a set $I$.
:::

::: {.definition #def:projective-module title="Projective modules" defines="projective module; projective|projective; projective-modules|projective modules; projectives"}
An $R$-module $M$ is @{term:def:projective-module/projective} if it is a direct summand of a @{term:def:free-module}.
:::

::: {.definition #def:finitely-generated-projective-module title="Finitely generated projective modules" defines="finitely generated projective; initial-finitely-generated-projective|Finitely generated projective"}
An $R$-module is @{term:def:finitely-generated-projective-module} if it is @{term:def:module-subcategories} and @{term:def:projective-module/projective}.
:::

::: {.definition #def:torsion-module title="Torsion modules over an integral domain" defines="torsion module; torsion|torsion; torsion element; initial-torsion|Torsion"}
Suppose $R$ is an integral [domain]{.other-sense}. An $R$-module is @{term:def:torsion-module/torsion} if each of its elements is annihilated by some nonzero element of $R$.

An element $m$ so annihilated is a @{term:def:torsion-module/torsion-element}. For abelian @{term:def:group/groups}, viewed as $\mathbb Z$-modules, these are the elements of finite order. In particular a line bundle is @{term:def:torsion-module/torsion} in the Picard @{term:def:group/group} if some positive tensor power is trivial.
:::

::: {.definition #def:torsion-free-module title="Torsion-free modules over an integral domain" defines="torsion-free module; torsion-free|torsion-free"}
Suppose $R$ is an integral [domain]{.other-sense}. An $R$-module is @{term:def:torsion-free-module/torsion-free} if multiplication by each nonzero element of $R$ is @{term:def:injective-map/injective}.
:::

Each property is invariant under module @{term:def:isomorphism-of-objects/isomorphisms} and hence specifies a @{term:def:replete-subcategory/replete} @{term:def:subcategory}. For a general ring, a @{term:def:torsion-module/torsion} subcategory requires a specified @{term:def:torsion-module/torsion} theory.

::: {.definition #def:based-module title="Bases" defines="basis; based module; bas-i-m|$\operatorname{Bas}_I(M)$; r-mod-bas-i|$R\text{-}\mathbf{Mod}^{\mathrm{bas}}_I$; u-bas|$U_{\mathrm{bas}}$; based-modules|based modules; bases|bases; based"}

Fix a set $I$.
A @{term:def:based-module} of an $R$-module $M$ indexed by $I$ is an @{term:def:isomorphism-of-objects/isomorphism} $e\colon R^{(I)}\xrightarrow{\ \sim\ }M$, and a @{term:def:based-module/based} module is a pair $(M,e)$.
Write $\operatorname{Bas}_I(M)$ for the set of such @{term:def:isomorphism-of-objects/isomorphisms}.

The @{term:def:group/group} $\Aut_R(R^{(I)})$ acts on $\operatorname{Bas}_I(M)$ by precomposition, and the action is simply transitive whenever the set is nonempty: for $e,e'\in\operatorname{Bas}_I(M)$ the automorphism $e^{-1}e'$ is the unique one taking $e$ to $e'$.
So $\operatorname{Bas}_I(M)$ is either empty or a torsor under $\Aut_R(R^{(I)})$, and it is nonempty exactly when $M\cong R^{(I)}$.

Let $R\text{-}\mathbf{Mod}^{\mathrm{bas}}_I$ be the category whose objects are @{term:def:based-module/based-modules} $(M,e)$ with [index]{.other-sense} set $I$ and whose @{term:def:cells/morphisms} $(M,e)\to(N,f)$ are the $R$-linear maps $u\colon M\to N$ satisfying $ue=f$.
Since $e$ and $f$ are @{term:def:isomorphism-of-objects/isomorphisms}, such a $u$ both exists and is forced to be $fe^{-1}$, so every hom-set is a singleton and the category is equivalent to the @{term:def:initial-terminal/terminal} category.
The forgetful functor
$$
U_{\mathrm{bas}}\colon R\text{-}\mathbf{Mod}^{\mathrm{bas}}_I\too R\text{-}\mathbf{Mod}
$$
is @{term:def:faithful-functor/faithful}.
If $R\ne0$ and $I\ne\varnothing$, it is not full: the endomorphism set of $(R^{(I)},\id)$ consists only of the identity, while the module also has a distinct zero endomorphism. If $R=0$ or $I=\varnothing$, every @{term:def:based-module/based-module} is zero and $U_{\mathrm{bas}}$ is full.
:::

::: {.proposition #prop:basis-is-structure title="A basis is structure"}

The @{term:def:fiber-over-point/fibre} of $U_{\mathrm{bas}}$ over $M$ is equivalent to the discrete category on $\operatorname{Bas}_I(M)$.

By @def:property-structure-stuff a @{term:def:faithful-functor} with discrete @{term:def:fiber-over-point/fibres} presents structure: a @{term:def:based-module} is a chosen object of the @{term:def:fiber-over-point/fibre}, while freeness of @def:free-module is the property that the @{term:def:fiber-over-point/fibre} be nonempty for some $I$.

A @{term:def:generating-frame/generating-frame} requires $e$ to be surjective; a @{term:def:based-module} requires it to be an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof}

An object of the @{term:def:fiber-over-point/fibre} is $((N,f),\varphi)$ with $\varphi:N\xrightarrow{\sim}M$. A @{term:def:cells/morphism} to $((N',f'),\varphi')$ is a basis-preserving map $u$ satisfying $\varphi'u=\varphi$. The map to $\operatorname{Bas}_I(M)$ sends this object to $\varphi f$. Each @{term:def:based-module} $e$ is the @{term:def:codomain-of-a-map/image} of $((M,e),\id_M)$. Since $u=f'f^{-1}$, the @{term:def:fiber-over-point/fibre} condition is equivalent to $\varphi'f'=\varphi f$. Two objects have the same @{term:def:codomain-of-a-map/image} exactly when there is a unique @{term:def:cells/morphism} between them, so this map is an @{term:def:equivalence-of-objects} with the discrete category on $\operatorname{Bas}_I(M)$.
:::

::: {.definition #def:free-module-orientation title="Orientation of a free module" defines="$\det(M)$; orientation; orientation-modulo-u|orientation modulo $U$"}

Let $R$ be a @{term:def:operation-axioms/commutative} ring and let $M$ be a @{term:def:free-module/free} $R$-module of finite @{term:def:rank-of-free-module/rank} $n$.
The top exterior power $\det(M)\definedas\bigwedge^n M$ is a @{term:def:free-module/free} $R$-module of @{term:def:rank-of-free-module/rank} $1$.
An @{term:def:free-module-orientation/orientation} of $M$ is an @{term:def:isomorphism-of-objects/isomorphism} of $R$-modules
$$
\omega\colon R\xrightarrow{\ \sim\ }\det(M).
$$
Fix a subgroup of units $U\le R^\times$.
An @{term:def:free-module-orientation/orientation-modulo-u} is an @{term:def:group-orbit/orbit} of such @{term:def:isomorphism-of-objects/isomorphisms} under the action of $U$ by scalar multiplication.
Two ordered @{term:def:based-module/bases} $(e_1,\dots,e_n)$ and $(f_1,\dots,f_n)$ of $M$ determine the same @{term:def:free-module-orientation/orientation} modulo $U$ if and only if the change-of-basis matrix $A\in\GL_n(R)$, defined by $f_j=\Sum_{i=1}^n A_{ij}e_i$, satisfies $\det(A)\in U$.
:::
