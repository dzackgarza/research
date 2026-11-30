# Modules and base change {#sec-module-categories}

Fix a commutative ring $R$.

::: {.definition #def:modules-over-ring title="Left modules" defines="$A\text{-}\mathbf{Mod}$; left $A$-module"}
For a ring $A$, a *left $A$-module* is an abelian group (@def:group) $M$ with an action $A\times M\to M$ satisfying the distributive laws in both variables, $(ab)x=a(bx)$, and $1x=x$. Write $A\text{-}\mathbf{Mod}$ for the category of these modules and action-preserving additive maps.
:::

::: {.definition #def:right-module title="Right modules" defines="right module"}
A *right $A$-module* is a left module over the opposite ring $A^{\opop}$ (@def:modules-over-ring).
:::

::: {.definition #def:bimodule title="Bimodules" defines="$(A,B)$-bimodule"}
For rings $A,B$, an *$(A,B)$-bimodule* is a left $A$-module (@def:modules-over-ring) and right $B$-module (@def:right-module) on the same abelian group (@def:group), with $(ax)b=a(xb)$. Denote their category with maps linear for both actions by ${}_A\mathbf{Bimod}_B$.
:::

Forgetting one action yields $A\text{-}\mathbf{Mod}\longleftarrow{}_A\mathbf{Bimod}_B\too B^{\opop}\text{-}\mathbf{Mod}$. If $A$ is commutative (@def:operation-axioms), the identity $A=A^{\opop}$ identifies left and right module categories.

::: {.definition #def:extension-of-scalars title="Extension of scalars" defines="extension of scalars"}
Let $\varphi\colon A\to B$ be a homomorphism of commutative (@def:operation-axioms) rings. The *extension of scalars* is the functor $B\tensor_A-\colon A\text{-}\mathbf{Mod}\to B\text{-}\mathbf{Mod}$.
:::

::: {.proposition #prop:extension-restriction-adjunction title="Extension and restriction of scalars"}
Extension of scalars (@def:extension-of-scalars) is left adjoint to restriction of scalars:
$$
\adj{A\text{-}\mathbf{Mod}}{B\text{-}\mathbf{Mod}}{B\tensor_A-}{\Res_{\varphi}}.
$$
:::

::: {.proof}
For $M\in A\text{-}\mathbf{Mod}$ and $N\in B\text{-}\mathbf{Mod}$, a $B$-linear map $g\colon B\tensor_A M\to N$ gives the $A$-linear map $m\mapsto g(1\tensor m)$ into $\Res_\varphi N$. Conversely an $A$-linear map $h\colon M\to\Res_\varphi N$ gives $b\tensor m\mapsto bh(m)$ by the balanced tensor-product property. The constructions are inverse and natural in $M,N$.
:::

::: {.definition #def:module-base-change title="Base change of a bilinear map" defines="base change of a bilinear map; $b_B$"}
Let $\varphi\colon A\to B$ be a homomorphism of commutative rings and $b\colon M\tensor_A M\to W$ an $A$-linear map. The *base change* $b_B$ is the composite
$$
(B\tensor_A M)\tensor_B(B\tensor_A M)
\xrightarrow{\ \sim\ }B\tensor_A(M\tensor_A M)
\xrightarrow{B\tensor_A b}B\tensor_A W.
$$
The first map is the canonical tensor comparison for extension of scalars (@def:extension-of-scalars).
:::

On pure tensors the comparison sends $(c\tensor_A x)\tensor_B(d\tensor_A y)$ to $cd\tensor_A(x\tensor_A y)$. Thus $b_B(c\tensor_A x,d\tensor_A y)=cd\tensor_A b(x,y)$. For $W=A$, the isomorphism (@def:isomorphism-of-objects) $B\tensor_AA\cong B$ gives $cd\,\varphi(b(x,y))$.

## Module properties {#sec-module-properties}

::: {.definition #def:module-subcategories title="Finitely generated modules" defines="finitely generated"}
An $R$-module $M$ is *finitely generated* if there is a surjective homomorphism $R^n\twoheadrightarrow M$ for some $n\geq0$.
:::

::: {.definition #def:free-module title="Free modules" defines="free module"}
An $R$-module $M$ is *free* if $M\cong R^{(I)}$ for a set $I$.
:::

::: {.definition #def:projective-module title="Projective modules" defines="projective module"}
An $R$-module $M$ is *projective* if it is a direct summand of a free module (@def:free-module).
:::

::: {.definition #def:finitely-generated-projective-module title="Finitely generated projective modules" defines="finitely generated projective"}
An $R$-module is *finitely generated projective* if it is finitely generated (@def:module-subcategories) and projective (@def:projective-module).
:::

::: {.definition #def:torsion-module title="Torsion modules over an integral domain" defines="torsion module"}
Suppose $R$ is an integral domain. An $R$-module is *torsion* if each of its elements is annihilated by some nonzero element of $R$.
:::

::: {.definition #def:torsion-free-module title="Torsion-free modules over an integral domain" defines="torsion-free module"}
Suppose $R$ is an integral domain. An $R$-module is *torsion-free* if multiplication by each nonzero element of $R$ is injective (@def:injective-map).
:::

Each property is invariant under module isomorphisms and hence specifies a replete full subcategory (@def:subcategory). For a general ring, a torsion subcategory requires a specified torsion theory.

::: {.definition #def:based-module title="Bases" defines="basis; based module; $\operatorname{Bas}_I(M)$; $R\text{-}\mathbf{Mod}^{\mathrm{bas}}_I$; $U_{\mathrm{bas}}$"}

Fix a set $I$.
A *basis* of an $R$-module $M$ indexed by $I$ is an isomorphism (@def:isomorphism-of-objects) $e\colon R^{(I)}\xrightarrow{\ \sim\ }M$, and a *based* module is a pair $(M,e)$.
Write $\operatorname{Bas}_I(M)$ for the set of such isomorphisms.

The group (@def:group) $\Aut_R(R^{(I)})$ acts on $\operatorname{Bas}_I(M)$ by precomposition, and the action is simply transitive whenever the set is nonempty: for $e,e'\in\operatorname{Bas}_I(M)$ the automorphism $e^{-1}e'$ is the unique one taking $e$ to $e'$.
So $\operatorname{Bas}_I(M)$ is either empty or a torsor under $\Aut_R(R^{(I)})$, and it is nonempty exactly when $M\cong R^{(I)}$.

Let $R\text{-}\mathbf{Mod}^{\mathrm{bas}}_I$ be the category whose objects are based modules $(M,e)$ with index (@def:index) set $I$ and whose morphisms $(M,e)\to(N,f)$ are the $R$-linear maps $u\colon M\to N$ satisfying $ue=f$.
Since $e$ and $f$ are isomorphisms, such a $u$ both exists and is forced to be $fe^{-1}$, so every hom-set is a singleton and the category is equivalent to the terminal (@def:initial-terminal) category.
The forgetful functor
$$
U_{\mathrm{bas}}\colon R\text{-}\mathbf{Mod}^{\mathrm{bas}}_I\too R\text{-}\mathbf{Mod}
$$
is faithful.
It is not full: the hom-set from $(R,\id)$ to itself is $\{\operatorname{id}\}$, while $\Hom_R(R,R)=R$.
:::

::: {.proposition #prop:basis-is-structure title="A basis is structure"}

The fibre of $U_{\mathrm{bas}}$ over $M$ is the discrete category on $\operatorname{Bas}_I(M)$.

An object of that fibre is a pair $\bigl((N,f),\varphi\bigr)$ with $\varphi\colon N\xrightarrow{\ \sim\ }M$, and a morphism to $\bigl((N',f'),\varphi'\bigr)$ is a morphism $u$ of $R\text{-}\mathbf{Mod}^{\mathrm{bas}}_I$ with $\varphi'u=\varphi$.
Sending $\bigl((N,f),\varphi\bigr)$ to the basis (@def:based-module) $\varphi f\in\operatorname{Bas}_I(M)$ identifies the objects of the fibre with $\operatorname{Bas}_I(M)$, and the condition $\varphi'u=\varphi$ together with $u=f'f^{-1}$ reads $\varphi'f'=\varphi f$, so a morphism of the fibre exists exactly between objects with equal associated basis, and is then unique.

By @def:property-structure-stuff a faithful functor with discrete fibres presents structure: a basis is a chosen object of the fibre, while freeness of @def:module-subcategories is the property that the fibre be nonempty for some $I$.
The simply transitive $\Aut_R(R^{(I)})$-action above is the action on that fibre, and a construction defined on a based module (@def:based-module) is stated together with its transformation rule under that action.

Dropping the requirement that $e$ be an isomorphism (@def:isomorphism-of-objects) and asking only that it be surjective gives the generating frames of @def:generating-frame, for which the same argument runs and reaches the same conclusion by @prop:generating-frame-is-structure.
A basis is the case of a generating frame whose structure map (@def:prespectrum) is an isomorphism.
:::

::: {.proof}

A basis is structure and not a property: two bases (@def:based-module) of one module are related by an element of GL_n, which is a torsor and not a truth value. The proof is the argument of @def:property-structure-stuff applied to the forgetful functor from modules-with-basis.
:::

::: {.definition #def:free-module-orientation title="Orientation of a free module" defines="$\det(M)$; orientation; orientation modulo $U$"}

Let $R$ be a commutative (@def:operation-axioms) ring and let $M$ be a free (@def:free-module) $R$-module of finite rank $n$.
The top exterior power $\det(M)\definedas\bigwedge^n M$ is a free $R$-module of rank $1$.
An *orientation* of $M$ is an isomorphism (@def:isomorphism-of-objects) of $R$-modules
$$
\omega\colon R\xrightarrow{\ \sim\ }\det(M).
$$
Fix a subgroup of units $U\le R^\times$.
An *orientation modulo $U$* is an orbit (@def:group-orbit) of such isomorphisms under the action of $U$ by scalar multiplication.
Two ordered bases (@def:based-module) $(e_1,\dots,e_n)$ and $(f_1,\dots,f_n)$ of $M$ determine the same orientation modulo $U$ if and only if the change-of-basis matrix $A\in\GL_n(R)$, defined by $f_j=\Sum_{i=1}^n A_{ij}e_i$, satisfies $\det(A)\in U$.
:::
