# Modules and base change {#sec-module-categories}

## Additive and abelian categories {#sec-abelian}

::: {.definition #def:preadditive title="Preadditive and additive categories" defines="preadditive category; zero morphisms; zero object; biproduct diagram; biproduct; a-oplus-b|$a\oplus b$; additive category; biproducts|biproducts; zero-objects|zero objects"}

A @{term:def:preadditive}, or $\mathbf{Ab}$-category, is a category $\mca$ in which each $\Hom_{\mca}(b,c)$ is an abelian @{term:def:group/group} and composition is bilinear.
Its zero elements are the @{term:def:preadditive/zero-morphisms} $0\colon b\to c$, and a composite with a zero @{term:def:cells/morphism} is zero.

In a @{term:def:preadditive} an object $z$ is initial exactly when it is @{term:def:initial-terminal/terminal}, exactly when $1_z=0$, and exactly when $\Hom_{\mca}(z,z)$ is the zero @{term:def:group/group}; such a $z$ is a @{term:def:preadditive/zero-object}, as in [@Mac98, §VIII.2, Proposition 1].

A @{term:def:preadditive/biproduct-diagram} for $a,b\in\mca$ consists of an object $c$ and @{term:def:cells/morphisms}
$$
i_1\colon a\to c,\quad i_2\colon b\to c,\quad p_1\colon c\to a,\quad p_2\colon c\to b
$$
satisfying
$$
p_1i_1=1_a,\qquad p_2i_2=1_b,\qquad i_1p_1+i_2p_2=1_c.
$$
Two objects of $\mca$ have a product exactly when they have a @{term:def:preadditive/biproduct}, exactly when they have a coproduct; the @{term:def:preadditive/biproduct} object with $p_1,p_2$ is their product and with $i_1,i_2$ their coproduct, and it is written $a\oplus b$ [@Mac98, §VIII.2, Theorem 2].

An @{term:def:preadditive/additive-category} is a @{term:def:preadditive} with a @{term:def:preadditive/zero-object} and a @{term:def:preadditive/biproduct} for each pair of objects [@Mac98, §VIII.2].
:::

::: {.definition #def:kernel-cokernel title="Kernels and cokernels" defines="kernel; cokernel; initial-kernel|Kernel; kernels|kernels; cokernels|cokernels; initial-kernels|Kernels; initial-cokernels|Cokernels"}

In a category with a @{term:def:preadditive/zero-object}, the @{term:def:kernel-cokernel} of $f\colon a\to b$ is the equalizer of the pair $f,0\colon a\to b$: a @{term:def:cells/morphism} $k\colon s\to a$ with $fk=0$ through which every $h$ with $fh=0$ factors uniquely.
The @{term:def:kernel-cokernel/cokernel} is the coequalizer of the same pair [@Mac98, §VIII.1].
For a homomorphism of @{term:def:group/groups} the equalizer consists of the elements sent to the identity. In a module category it is the submodule sent to zero.
:::

::: {.definition #def:characteristic-of-field title="Characteristic of a field" defines="characteristic of a field; characteristic|characteristic; initial-characteristic|Characteristic"}

Let $K$ be a field.
The ring homomorphism $\mathbb Z\to K$, $n\mapsto n\cdot1$, has @{term:def:kernel-cokernel} $n_0\mathbb Z$ for a unique integer $n_0\ge0$.
The @{term:def:characteristic-of-field/characteristic} of $K$ is $n_0$: the least $n>0$ with $n\cdot1=0$ in $K$ if such $n$ exists, and $0$ otherwise.
It is $0$ or a prime number $p$ [@Lan05, Ch. II, §1].
:::

::: {.definition #def:abelian-category title="Abelian categories" defines="abelian category; abelian-categories|abelian categories; image; images"}

An @{term:def:abelian-category} is an @{term:def:preadditive/additive-category} in which every @{term:def:cells/morphism} has a @{term:def:kernel-cokernel} and a @{term:def:kernel-cokernel/cokernel} and, for every @{term:def:cells/morphism} $f$, the [canonical]{.other-sense} map
$$
\operatorname{Coim}(f)\too\operatorname{Im}(f)
$$
is an @{term:def:isomorphism-of-objects/isomorphism} (see [@The25, Tag 0109]).
Here the @{term:def:abelian-category/image} of $f$ is $\ker(\operatorname{coker} f)$, and its coimage is $\operatorname{coker}(\ker f)$.
In an @{term:def:abelian-category}, a @{term:def:cells/morphism} is monic exactly when its @{term:def:kernel-cokernel} is zero and epic exactly when its @{term:def:kernel-cokernel/cokernel} is zero.

An equivalent axiomatization asks for a @{term:def:preadditive/zero-object}, binary @{term:def:preadditive/biproducts}, @{term:def:kernel-cokernel/kernels} and @{term:def:kernel-cokernel/cokernels} of every @{term:def:cells/morphism}, and that every monomorphism be a @{term:def:kernel-cokernel} and every epimorphism a @{term:def:kernel-cokernel/cokernel} (see [@Mac98, §VIII.3]).
@{term:def:kernel-cokernel/initial-kernels} and @{term:def:kernel-cokernel/cokernels} then supply the remaining finite limits and @{term:def:limit/colimits}: the equalizer of $f,g$ is the @{term:def:kernel-cokernel} of $f-g$, and @{term:def:preadditive/biproducts} are the finite products, so an @{term:def:abelian-category} is @{term:def:complete/finitely-complete} and @{term:def:complete/finitely-cocomplete} (see [@Mac98, §VIII.3]).
:::

::: {.theorem #thm:canonical-factorization title="The canonical factorization"}

In an @{term:def:abelian-category} every @{term:def:cells/morphism} $f$ factors as $f=me$ with $m$ monic and $e$ epic, where
$$
m=\ker(\coker f),
\qquad
e=\coker(\ker f),
$$
and the factorization is functorial: a @{term:def:commutative-diagram/commutative} square from $f$ to $f'$ induces a unique @{term:def:cells/morphism} between the two factorizations commuting with both halves.
The object $\operatorname{Im}(f)$ is the @{term:def:codomain-of-a-map/domain} of $m$ and $\operatorname{Coim}(f)$ the @{term:def:codomain-of-a-map/codomain} of $e$ [@Mac98, §VIII.3, Proposition 1].
:::

::: {.proof proves="thm:canonical-factorization"}

This is [@Mac98, §VIII.3, Proposition 1].
:::

::: {.definition #def:exact-pair title="Exactness of a sequence" defines="exact sequence; exact; short exact sequence; left exact; right exact; short-exact-sequences|short exact sequences; exact sequences; pointed set; base point; pointed sets"}

In an @{term:def:abelian-category}, $A\xrightarrow{f}B\xrightarrow{g}C$ is @{term:def:exact-pair/exact} at $B$ when $gf=0$ and the monomorphisms $\operatorname{Im}(f)\to B$ and $\ker(g)\to B$ represent the same @{term:def:subobject-relation} of $B$. An @{term:def:exact-pair} has this property at each term between two arrows. If $0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$ is @{term:def:exact-pair/exact}, we call it a @{term:def:exact-pair/short-exact-sequence}. For modules these conditions say that $f$ is @{term:def:injective-map/injective}, $g$ is surjective and $f(A)=\ker(g)$ [@DF04, §10.5].

A sequence $A\to B\to C$ is @{term:def:exact-pair/left-exact} if prefixing $0\to A$ gives an @{term:def:exact-pair}. It is @{term:def:exact-pair/right-exact} if appending $C\to0$ does so. An additive functor is @{term:def:exact-pair/left-exact}, @{term:def:exact-pair/right-exact} or @{term:def:exact-pair/exact} if it sends every @{term:def:exact-pair/short-exact-sequence} to a sequence with the corresponding exactness, retaining respectively the first zero, the last zero or both.

For @{term:def:group/groups} we use $1$ for the trivial @{term:def:group/group} and impose $\operatorname{im}(f)=\ker(g)$ at each intermediate term. A @{term:def:exact-pair/pointed-set} is a set with a distinguished element, its @{term:def:exact-pair/base-point}. The same definition works for maps of @{term:def:exact-pair/pointed-sets} preserving these elements, with $\ker(g)$ the preimage of the @{term:def:exact-pair/base-point}.
:::

::: {.theorem #thm:diagram-lemmas title="Diagram lemmas"}

Let $\mca$ be abelian.
For a @{term:def:cells/morphism} $\langle f,g,h\rangle$ of @{term:def:exact-pair/short-exact-sequences}: if $f$ and $h$ are monic then $g$ is monic, and if $f$ and $h$ are epic then $g$ is epic (short five lemma); there is a connecting @{term:def:cells/morphism} $\delta\colon\ker h\to\coker f$ making
$$
\ker f\to\ker g\to\ker h
\xrightarrow{\;\delta\;}
\coker f\to\coker g\to\coker h
$$
@{term:def:exact-pair/exact} (snake lemma).
In a @{term:def:commutative-diagram} with @{term:def:exact-pair/exact} rows and five vertical @{term:def:cells/morphisms}, if the four outer ones are @{term:def:isomorphism-of-objects/isomorphisms} then so is the middle one (five lemma) [@Mac98, §VIII.4, Lemmas 1, 4, and 5].
:::

::: {.proof proves="thm:diagram-lemmas"}

This is [@Mac98, §VIII.4, Lemmas 1, 4 and 5].
:::

::: {.definition #def:graded-object title="Graded objects" defines="graded object; degree; graded-objects|graded objects; degrees|degrees"}

Let $\mathcal A$ be an @{term:def:preadditive/additive-category}.
A @{term:def:graded-object} of $\mathcal A$ is a family $A=(A^i)_{i\in\bZ}$ of objects of $\mathcal A$; the [index]{.other-sense} $i$ is the @{term:def:graded-object/degree} of the component $A^i$.
A @{term:def:cells/morphism} $A\to B$ of @{term:def:graded-object/graded-objects} is a family of @{term:def:cells/morphisms} $f^i\colon A^i\to B^i$ of $\mathcal A$ [@The25, Tag 0125].
:::

## Modules over a ring

Fix a @{term:def:operation-axioms/commutative} ring $R$.

::: {.definition #def:modules-over-ring title="Left modules" defines="$A\text{-}\mathbf{Mod}$; left-a--module|left $A$-module"}
For a ring $A$, a @{term:def:modules-over-ring/left-a--module} is an abelian @{term:def:group/group} $M$ with an action $A\times M\to M$ satisfying the distributive laws in both variables, $(ab)x=a(bx)$, and $1x=x$. Write $A\text{-}\mathbf{Mod}$ for the category of these modules and action-preserving additive maps.
:::

::: {.definition #def:split-short-exact-sequence title="Split short exact sequence" defines="split short exact sequence; split exact sequence; split|split; splits"}

Let $0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$ be a @{term:def:exact-pair/short-exact-sequence} of modules (@def:modules-over-ring).
The sequence is @{term:def:split-short-exact-sequence/split} if there is a homomorphism $\varphi\colon C\to B$ with $g\circ\varphi=\mathrm{id}_C$.
In that case $B=\operatorname{Im}f\oplus\operatorname{Im}\varphi$ and $B\cong A\oplus C$ [@Lan05, Ch. III, §3, Prop. 3.2].
Equivalently, $B=f(A)\oplus C'$ for the submodule $C'=\operatorname{Im}\varphi\cong C$.
:::

::: {.definition #def:module-of-finite-length title="Module of finite length" defines="module of finite length; length of a module; of-finite-length|of finite length; length|length; lengths"}

A module $M$ over a ring is @{term:def:module-of-finite-length/of-finite-length} if $M=0$ or $M$ admits a finite filtration $M=M_1\supset M_2\supset\cdots\supset M_r=0$ in which each quotient $M_i/M_{i+1}$ is simple, meaning nonzero with no submodules other than $0$ and itself.
By the Jordan–Hölder theorem the number of simple factors in such a filtration is uniquely determined by $M$; it is the @{term:def:module-of-finite-length/length} of $M$ [@Lan05, Ch. III, §8].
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

::: {.proof proves="prop:extension-restriction-adjunction"}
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

## Bases and rank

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

::: {.definition #def:rank-of-free-module title="Rank of a free module" defines="rank of a free module; rank|rank; ranks; initial-rank|Rank; initial-ranks|Ranks"}

Let $R$ be a nonzero @{term:def:operation-axioms/commutative} ring with identity.
Any two @{term:def:based-module/bases} of a @{term:def:free-module/free} $R$-module have the same cardinality [@Hun74, Ch. IV, Cor. 2.12].
This cardinality is the @{term:def:rank-of-free-module/rank} of the @{term:def:free-module} (see [@Hun74, Ch. IV, Def. 2.8]).
For the zero ring, $R^{(I)}=0$ for every set $I$, so the cardinality of a chosen @{term:def:based-module} is not an invariant of the underlying module.
:::

::: {.proposition #prop:projective-dualizable title="Finitely generated projective modules are dualizable"}

Let $R$ be a @{term:def:operation-axioms/commutative} ring, let $A$ be a @{term:def:finitely-generated-projective-module} $R$-module, and put $A^\vee\definedas\Hom_R(A,R)$.
Then $A$ is @{term:def:dualizable-object} in $(R\text{-}\mathbf{Mod},\tensor_R,R)$ with @{term:def:dualizable-object/dual} $A^\vee$ and @{term:def:dualizable-object/evaluation} $\operatorname{ev}_A(f\tensor a)=f(a)$.
The biduality @{term:def:cells/morphism}
$$
\varepsilon_A\colon A\too A^{\vee\vee},
\qquad
\varepsilon_A(a)(f)=f(a),
$$
is an @{term:def:isomorphism-of-objects/isomorphism} by [@Lam99, (2.9) and (2.11)].
:::

::: {.proof proves="prop:projective-dualizable"}

By the @{term:def:dualizable-object/dual} @{term:def:based-module} lemma for a @{term:def:finitely-generated-projective-module} module [@Lam99, (2.9) and (2.11)], there are $a_1,\dots,a_n\in A$ and $f_1,\dots,f_n\in A^\vee$ with
$$
a=\sum_{i=1}^n a_i\,f_i(a)
\qquad\text{for all }a\in A.
$$
Define $\operatorname{coev}_A\colon R\too A\tensor_RA^\vee$ by $1\mapsto\sum_i a_i\tensor f_i$.

For $f\in A^\vee$ and $a\in A$, applying $f$ to the displayed equation gives $f(a)=\sum_i f(a_i)f_i(a)$, so
$$
f=\sum_{i=1}^n f(a_i)\,f_i .
$$

The first triangle identity sends $a$ to $\sum_i a_i\tensor f_i\tensor a$ and then to $\sum_i a_if_i(a)=a$.
The second sends $f$ to $\sum_i f\tensor a_i\tensor f_i$ and then to $\sum_i f(a_i)f_i=f$.
Thus $(A^\vee,\operatorname{coev}_A,\operatorname{ev}_A)$ exhibits $A$ as @{term:def:dualizable-object}.

If $\varepsilon_A(a)=0$, then $f_i(a)=0$ for every $i$, so $a=\sum_i a_if_i(a)=0$.
Given $\varphi\in A^{\vee\vee}$, put $a\definedas\sum_i a_i\,\varphi(f_i)$.
For every $f\in A^\vee$,
$$
\varepsilon_A(a)(f)=\sum_{i=1}^n f(a_i)\,\varphi(f_i)=\varphi\qty{\sum_{i=1}^n f(a_i)f_i}=\varphi(f),
$$
so $\varepsilon_A(a)=\varphi$.
Hence the $R$-linear map $\varepsilon_A$ is bijective, and so an @{term:def:isomorphism-of-objects/isomorphism}.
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
