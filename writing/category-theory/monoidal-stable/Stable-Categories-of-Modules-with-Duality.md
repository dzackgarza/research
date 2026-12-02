# Stable categories of modules with duality {#sec-stable-duality}

## Rings with involution and duality {#sec-ring-with-involution}

::: {.definition #def:ring-with-involution title="Involutions and the duality functor" defines="ring with involution; $\bar a$; duality functor; $(-)^{*}$; $f^{*}$; $\operatorname{can}_M$"}

An *involution* on a ring $A$ is a ring isomorphism (@def:isomorphism-of-objects) $A\to A^{\opop}$, written $a\mapsto\bar a$, with $\overline{\bar a}=a$ for every $a\in A$.
It defines the *duality functor*
$$
(-)^{*}\colon A\text{-}\mathbf{Mod}\too A\text{-}\mathbf{Mod},
\qquad
M^{*}=\Hom_A(M,A),
$$
where $M^{*}$ is an $A$-module by $(a\cdot f)(x)=f(x)\,\bar a$, and where the dual of $f\colon M\to N$ is $f^{*}\colon N^{*}\to M^{*}$, $g\mapsto g\circ f$.
For a finitely generated projective (@def:finitely-generated-projective-module) $A$-module $M$ the map
$$
\operatorname{can}_M\colon M\too M^{**},
\qquad
\operatorname{can}_M(x)(f)=\overline{f(x)},
$$
is an isomorphism [@Ran98, §20A, paragraph before Def. 20.1].
:::

::: {.definition #def:epsilon-symmetric-form title="$\epsilon$-symmetric and $\epsilon$-quadratic forms" defines="$\epsilon$-symmetric form; nonsingular $\epsilon$-symmetric form; $\epsilon$-quadratic form; $\epsilon$-symmetrization"}

Let $\epsilon\in A$ be a central unit with $\bar\epsilon=\epsilon^{-1}$.
An *$\epsilon$-symmetric form* $(M,\phi)$ is a finitely generated projective (@def:finitely-generated-projective-module) $A$-module $M$ together with an $A$-module morphism $\phi\colon M\to M^{*}$ making the triangle

\begin{tikzcd}
M
  \arrow[r,"\operatorname{can}_M"]
  \arrow[dr,"\phi"']
&
M^{**} \arrow[d,"\epsilon\,\phi^{*}"]
\\
& M^{*}
\end{tikzcd}

commute.
The form is *nonsingular* if $\phi$ is an isomorphism (@def:isomorphism-of-objects).
An *$\epsilon$-quadratic form* $(M,\psi)$ is a finitely generated projective $A$-module $M$ together with a class of morphisms $\psi\colon M\to M^{*}$ modulo the relation $\psi\sim\psi+\chi-\epsilon\chi^{*}$ for $\chi\in\Hom_A(M,M^{*})$; its *$\epsilon$-symmetrization* is $(M,\psi+\epsilon\psi^{*})$ [@Ran98, Def. 20.1].
In both formulas the dual $\chi^{*}\colon M^{**}\to M^{*}$ of a morphism $M\to M^{*}$ is precomposed with $\operatorname{can}_M$, as in the triangle above.
:::

Take $A=R$ commutative with the identity involution and $\epsilon=1$.
Then a $1$-symmetric form on $M$ is the adjoint map $b^{\sharp}$ of a symmetric $R$-bilinear form $b\colon M\times M\to R$ (@def:form-axioms, @def:polarization), and nonsingularity is the perfectness of @def:polarization.
For $M$ finitely generated projective, the hyperbolic form of @def:hyperbolic-form is a nonsingular $1$-symmetric form by @prop:hyperbolic-adjoint, and $0\oplus M^{*}$ is a lagrangian in the sense of @def:lagrangian by @prop:hyperbolic-metabolic.

## Complexes, duality, and $L$-groups {#sec-poincare-complexes}

::: {.definition #def:chain-complexes title="Chain complexes in an additive category" defines="chain complex; chain map; $\mathbf{Ch}(\mca)$"}

Let $\mca$ be an additive category (@def:preadditive).
A *chain complex* in $\mca$ is a family of objects $C_n$ together with morphisms $d_n\colon C_n\to C_{n-1}$ satisfying $d_{n-1}d_n=0$.
Chain maps are the degreewise morphisms commuting with the differentials, and $\mathbf{Ch}(\mca)$ is again additive [@Wei94, §1.1–1.2].
:::

::: {.theorem #thm:dold-kan title="The Dold–Kan correspondence"}

Let $\mca$ be an abelian category (@def:abelian-category) and let $X$ be a simplicial object of $\mca$, with face maps $d_i$.
The *normalized chain complex (@def:chain-complexes)* has
$$
N(X)_n=\bigcap_{i=1}^{n}\ker\bigl(d_i\colon X_n\to X_{n-1}\bigr)
$$
and differential induced by $d_0$.
Then $N$ is an equivalence (@def:equivalence-of-objects) between the category of simplicial objects of $\mca$ and $\mathbf{Ch}_{\geq0}(\mca)$ [@Wei94, Thm. 8.4.1].
:::

::: {.proof}

This is [@Wei94, Thm. 8.4.1].
Normalization throws away the degenerate (@def:definiteness) simplices: the quotient of $X_n$ by the subspace spanned by the images of the degeneracy maps is canonically $N(X)_n$, so $N$ keeps exactly the information $d_0$ needs and no more [@Wei94, §8.3].
Enough projectives (@def:module-subcategories) is not used; the statement is for any abelian $\mca$.
:::

::: {.definition #def:comonad-resolution title="Comonad resolutions and the bar construction" defines="comonad resolution; $\bot$; bar resolution"}

Let $F\colon\mcc\to\mca$ be left adjoint (@def:pairing-adjoints) to $U\colon\mca\to\mcc$.
The composite $\bot=FU$, with counit $\eps\colon\bot\Rightarrow\id_{\mca}$ and comultiplication built from the unit, is a comonad on $\mca$ [@Wei94, Def. 8.6.1, Main Application 8.6.2].
For an object $X$ of $\mca$, the associated augmented simplicial object has $\bot^{\,n+1}X$ in degree (@def:graded-object) $n$, with faces and degeneracies induced by $\eps$ and the unit [@Wei94, 8.6.4].
If $\mca$ is abelian, its alternating-face chain complex (@def:chain-complexes) is defined, but *need not be an exact resolution of $X$*.
The general result is that the augmented simplicial object becomes left contractible *after applying $U$* [@Wei94, Prop. 8.6.10]; exactness of the augmented chain complex in $\mca$ follows, for example, when $X$ is $\bot$-projective [@Wei94, Prop. 8.6.8].
For a counterexample to unconditional exactness, take $\mcc=\mca=\mathbf{Ab}$, $F(V)=(\bZ/2)\tensor_{\bZ}V$, $U(M)=\Hom_{\bZ}(\bZ/2,M)$, and $X=\bZ$. The tensor–Hom adjunction gives $\bot X=0$, so the augmented complex $0\to X\to0$ is not exact.

There are two distinct module specializations.
For a ring homomorphism $k\to R$, the forgetful functor $U:R\text{-}\mathbf{Mod}\to k\text{-}\mathbf{Mod}$ with left adjoint $F(V)=R\tensor_kV$ yields the *relative bar resolution*: its degree-$n$ term is $R^{\tensor_k(n+1)}\tensor_kM$, and the augmented complex is exact over $R$ and split exact over $k$; its terms need not be projective $R$-modules [@Wei94, 8.6.12].
In contrast, for $U:R\text{-}\mathbf{Mod}\to\mathbf{Sets}$ and its free-module left adjoint $F(S)=R^{(S)}$, the cotriple yields an *ordinary free resolution* of every $R$-module, suitable for computing ordinary left-derived functors of additive functors [@Wei94, 8.6.14].
The two cotriples must not be identified.
:::

::: {.definition #def:n-dual-complex title="The $n$-dual of a complex" defines="$C^{r}$; $n$-dual"}

Let $A$ be a ring with involution (@def:ring-with-involution) and $C$ an $A$-module chain complex (@def:chain-complexes), and write $C^{r}=(C_r)^{*}$.
The *$n$-dual* $C^{n-*}$ is the $A$-module chain complex with
$$
(C^{n-*})_r=C^{\,n-r},
\qquad
d_{C^{n-*}}=(-1)^{r}(d_C)^{*},
$$
[@Ran98, §20A, paragraph after Def. 20.1].
:::

::: {.definition #def:poincare-complex title="Algebraic Poincaré complexes and decorated $L$-groups" defines="$n$-dimensional $\epsilon$-symmetric Poincaré complex; $\epsilon$-transposition involution; $T_{\epsilon}$; $L^n_U(A,\epsilon)$; $L^U_n(A,\epsilon)$"}

Let $C$ be a bounded complex of finitely generated projective $A$-modules. The involution on $A$ makes the first factor of $C\tensor_A C$ a right module; its $\epsilon$-transposition is
$$T_\epsilon(x\tensor y)=(-1)^{pq}\epsilon\,y\tensor x
\quad(x\in C_p,\ y\in C_q).$$
For a free resolution $W\to\ZZ$ over $\ZZ[\ZZ/2]$, an $n$-dimensional symmetric structure is a degree-$n$ cycle in $\Hom_{\ZZ[\ZZ/2]}(W,C\tensor_A C)$; a quadratic structure is a degree-$n$ cycle in $W\tensor_{\ZZ[\ZZ/2]}(C\tensor_A C)$, with the total-complex conventions of [@Ran98, Def. 20.2, pp. 209–210]. Thus the structure includes its higher components.

The symmetric complex $(C,\phi)$ is *Poincaré* when $\phi_0:C^{n-*}\to C$ is a chain homotopy equivalence (@def:chain-homotopy-equivalence); the quadratic condition uses $(1+T_\epsilon)\psi_0$. For a duality-invariant subgroup $U\subseteq\widetilde K_0(A)$, the groups $L^n_U(A,\epsilon)$ and $L^U_n(A,\epsilon)$ use these Poincaré complexes with Euler class $[C]\in U$, and the correspondingly decorated cobordisms [@Ran98, Def. 20.10, pp. 213–214]. The choice $U=\widetilde K_0(A)$ is the unrestricted projective decoration. Decorations imposing freeness or a Whitehead-torsion condition are different data and are not dropped on passing to dimension zero.
:::

::: {.theorem #thm:l-zero-is-witt title="The zero-dimensional projective $L$-group"}
For $U=\widetilde K_0(A)$, the symmetric group $L^0_U(A,\epsilon)$ is the Witt group of nonsingular $\epsilon$-symmetric forms on finitely generated projective $A$-modules. The quadratic group $L^U_0(A,\epsilon)$ uses nonsingular $\epsilon$-quadratic forms and their quadratic lagrangians. A form with a lagrangian in the corresponding theory is zero. For a proper subgroup $U$, both the allowed Euler classes and the decorated cobordism relation of @def:poincare-complex must be retained.
:::

::: {.proof}
In degree zero, a chain homotopy equivalence is an isomorphism of the single module. The symmetric and quadratic structures therefore give the respective nonsingular forms. The identification of their projective Poincaré cobordisms with the corresponding Witt relations is [@Ran98, Ex. 20.11, p. 214]. The restriction on $U$ records exactly the data in Definition 20.10; it does not identify all decorations with the unrestricted projective group.
:::

For a commutative Dedekind domain $R$, identity involution and $\epsilon=1$, this is the classical Witt group of **symmetric** unimodular forms. Hyperbolic forms are zero by their displayed lagrangians (@prop:hyperbolic-metabolic). It makes no classification claim for the larger category of nonsymmetric bilinear forms.


## Model presentation {#sec-model-presentation}

::: {.definition #def:model-category title="Model categories" defines="model category; homotopy category"}

A *model category* is a category together with three classes of maps in it, the fibrations, the cofibrations, and the weak equivalences (@def:equivalence-of-objects), satisfying the axioms of [@Qui67, Ch. I §1, Def. 1].
Its *homotopy category* is the localization at the weak equivalences [@Qui67, Ch. I §1, Def. 6].
:::

::: {.theorem #thm:projective-model-structure title="The projective model structure on complexes"}

Let $\mca$ be an abelian category (@def:abelian-category) with enough projectives (@def:module-subcategories) and let $C_{+}(\mca)$ be the category of chain complexes (@def:chain-complexes) in $\mca$ that are bounded below.
Then $C_{+}(\mca)$ is a model category (@def:model-category) in which

- the weak equivalences (@def:equivalence-of-objects) are the maps inducing isomorphisms (@def:isomorphism-of-objects) on homology (@def:homology),

- the fibrations are the epimorphisms, and

- the cofibrations are the injective maps (@def:injective-map) $i$ for which $\coker i$ has a projective object of $\mca$ in each degree (@def:graded-object)

[@Qui67, Ch. I §1, Ex. B].
The cofibrant replacement of an object of $\mca$ concentrated in degree $0$ is a projective resolution (@def:resolution) of that object.
:::

::: {.proof}

The model structure is [@Qui67, Ch. I §1, Ex. B]; the axioms are checked there for the three classes named.

A cofibrant object is one for which $\varnothing\to C$ is a cofibration, that is, injective (@def:injective-map) with a projective cokernel (@def:kernel-cokernel) in each degree; a complex concentrated in degree $0$ in $\mca$ is not cofibrant in general, because its cokernel is the object itself and need not be projective.
A cofibrant replacement $P\to A$ is a degreewise map from such a $P$ to $A$ in degree $0$ and to $0$ elsewhere, a weak equivalence by hypothesis; being a degreewise epimorphism with projective terms it is a projective resolution of $A$, and exactness of the augmented complex is the vanishing of homology above degree $0$ required by the weak equivalence.
:::

In a pointed model category the loop and suspension functors and the fibration and cofibration sequences are constructed on the homotopy category [@Qui67, Ch. I §§2–3].
The corresponding $\infty$-categorical constructions are @def:loops-suspension, and their adjunction is @sec-adjunctions.

## Stabilization {#sec-stabilization-of-modules}

::: {.definition #def:stable-infinity-category title="Stable $\infty$-categories" defines="stable $\infty$-category; fiber; cofiber; exact triangle; coexact triangle"}

Here all universal properties are homotopy coherent. A zero object $0$ is both initial and terminal, so every mapping space to or from it is contractible. For $f:X\to Y$, its fiber is the pullback $X\times_Y0$, and its cofiber is the pushout $Y\amalg_X0$. In particular the fiber represents
$$
T\longmapsto\operatorname{Map}(T,X)
 \times^h_{\operatorname{Map}(T,Y)}*.
$$
These are not ordinary kernels and cokernels in the homotopy category.

A triangle is a coherent square with vertices $X,Y,0,Z$ and maps $X\to Y\to Z$, including the nullhomotopy of the composite. It is *exact* when that square is a pullback and *coexact* when it is a pushout. An $\infty$-category is *stable* when it has a zero object, every morphism has a fiber and cofiber, and these two classes of triangles coincide [@Lur09, Defs. 2.1, 2.4, 2.6, 2.9 and Rmk. 2.5, pp. 3–5].

Its homotopy category is triangulated, it admits finite limits and colimits, and suspension and loops are inverse equivalences [@Lur09, Thm. 3.11 and Prop. 4.4]. The equivalent suspension criterion requires a pointed category with the indicated cofibers and suspension an equivalence [@Lur09, Rmk. 3.12].
:::

For a pointed $\infty$-category $\mcc$ admitting the relevant finite limits and colimits, @sec-adjunctions gives
$$
\adj{\mcc}{\mcc}{\Sigma}{\Omega},
\qquad \Sigma\dashv\Omega.
$$
A pointed $\mcc$ is stable if and only if it admits finite limits and colimits and a square in $\mcc$ is a pushout if and only if it is a pullback [@Lur09, Prop. 4.4].

::: {.definition #def:prespectrum title="Prespectrum and spectrum objects" defines="prespectrum object; $E_n$; structure map; $\sigma_n$; $\eps_n$; spectrum object; $\mathrm{Sp}(\mcc)$"}

Let $\mcc$ be an $\infty$-category.
A *prespectrum object* of $\mcc$ is a functor $X\colon\mathrm N(\mathbf Z\times\mathbf Z)\to\mcc$ whose value $X(i,j)$ is a zero object (@def:preadditive) of $\mcc$ whenever $i\neq j$; write $E_n=X(n,n)$ [@Lur09, Def. 8.1, Rmk. 8.3].
The square of $X$ on the corners $(n,n)$, $(n,n+1)$, $(n+1,n)$, $(n+1,n+1)$ is

\begin{tikzcd}
E_n
  \arrow[r]
  \arrow[d]
&
0 \arrow[d]
\\
0 \arrow[r] & E_{n+1}
\end{tikzcd}

By @def:loops-suspension the pushout (@def:pullback-square) of the span $0\from E_n\to0$ is $\Sigma E_n$, and the pullback (@def:pullback-square) of the cospan $0\to E_{n+1}\from0$ is $\Omega E_{n+1}$, so the square determines the *structure maps*
$$
\sigma_n\colon\Sigma E_n\too E_{n+1},
\qquad
\eps_n\colon E_n\too\Omega E_{n+1},
$$
which correspond to one another under $\Sigma\dashv\Omega$.
The prespectrum is a *spectrum object* when every $\eps_n$ is an equivalence (@def:equivalence-of-objects); the spectrum objects span a full subcategory (@def:subcategory) $\mathrm{Sp}(\mcc)\iscontainedin\mathrm{PSp}(\mcc)$ [@Lur09, Def. 8.4].
:::

::: {.theorem #thm:stabilization-universal title="The universal property of the stabilization"}

For an $\infty$-category $\mcc$ admitting finite limits, the stabilization $\mathrm{Stab}(\mcc)$ satisfies the following universal property [@Lur09, Prop. 10.12]: for every pointed $\infty$-category $\mathcal A$ admitting finite colimits, composition with the canonical functor $\mathrm{Stab}(\mcc)\to\mcc$ induces an equivalence
\[
\mathrm{Exc}(\mathcal A,\mathrm{Stab}(\mcc))\simeq\mathrm{Exc}(\mathcal A,\mcc),
\]
where $\mathrm{Exc}$ denotes the $\infty$-category of excisive functors.
The $\infty$-category of spectra is $\mathrm{Sp}=\mathrm{Sp}(\mcs_{*})=\mathrm{Stab}(\mcs)$ [@Lur09, Def. 9.1], and it is freely generated under colimits (@def:limit), as a stable $\infty$-category, by the sphere (@def:spheres) spectrum [@Lur09, Cor. 15.6].
:::

::: {.proof}

$\mathrm{Stab}(\mcc)=\mathrm{Sp}(\mcc_{*})$ is [@Lur09, Def. 8.4].
$\mathrm{Sp}=\mathrm{Sp}(\mcs_*)=\mathrm{Stab}(\mcs)$ follows directly by applying [@Lur09, Def. 8.4] to $\mcs$ and using [@Lur09, Def. 9.1]. **No equivalence $\mcs_*\simeq\mcs$ is used:** $\mcs_*$ has a zero object, while $\mcs$ has distinct initial and terminal objects $\varnothing$ and $*$. The trivial-fibration statement of [@Lur09, Rem. 8.5] applies only when its input $\infty$-category is already pointed.
The displayed equivalence of excisive-functor $\infty$-categories is exactly [@Lur09, Prop. 10.12], with its hypotheses: the source $\mathcal A$ is pointed with finite colimits, and the target $\mcc$ has finite limits.
Free (@def:free-module) generation by the sphere spectrum is [@Lur09, Cor. 15.6]: evaluation (@def:dualizable-object) on the sphere spectrum induces $\operatorname{Pr}^{\mathrm L}(\mathrm{Sp},\mathcal{D})\simeq\mathcal{D}$ for stable presentable $\mathcal{D}$.
:::

::: {.theorem #thm:derived-category-heart title="The derived $\infty$-category"}

Let $\mca$ be an abelian category (@def:abelian-category) with enough projectives (@def:module-subcategories).
Then $\mcd^{-}(\mca)$ is a stable $\infty$-category, the subcategories of complexes with vanishing homology (@def:homology) in negative and in positive degrees (@def:graded-object) determine a $t$-structure on it, and its heart is equivalent to the nerve of $\mca$ [@Lur09, Prop. 13.10].
:::

::: {.proof}

The three clauses are the three numbered parts of [@Lur09, Prop. 13.10]: stability, the $t$-structure given by the vanishing conditions on homology in negative and positive degrees, and the identification of the heart with the nerve of $\mca$.
:::

::: {.proposition #prop:perfect-derived-duality title="The duality lives on perfect complexes"}
For a ring $A$ with involution, the bounded finite-projective complexes of @def:poincare-complex define the perfect derived category $\operatorname{Perf}(A)$. The signed dual $D(C)=C^{0-*}$ gives an exact contravariant equivalence on this category, with signed bidual evaluation an equivalence. This assertion is about the perfect subcategory, not an involutive endofunctor of all $\mcd^{-}(A\text{-}\mathbf{Mod})$.
:::

::: {.proof}
The dual of a finite projective module is finite projective: exhibit it as a direct summand of a finite free module and dualize the splitting. A quasi-isomorphism between bounded projective complexes is a chain homotopy equivalence by @prop:projective-quasi-isomorphism-homotopy, and dualizing preserves a chain homotopy inverse. Thus this chain dual descends to the perfect derived category. Its bidual evaluation is an isomorphism degreewise by @def:ring-with-involution; the sign $(-1)^r$ in degree $r$ makes it commute with the double-dual differential. Duality takes cone triangles to the reversed cone triangles, with the usual shifts, so is exact as a functor to the opposite stable category.

The unrestricted assertions fail even over $\ZZ$. The ordinary dual of $\ZZ/2$ is zero, whereas dualizing its two-term free resolution gives nonzero $\operatorname{Ext}^1_{\ZZ}(\ZZ/2,\ZZ)=\ZZ/2$. Hence termwise duality does not preserve arbitrary quasi-isomorphisms. Even derived duality changes boundedness: in cohomological grading let $C^i=\ZZ$ for all $i\leq0$, zero for $i>0$, and all differentials zero. It is bounded above and projective, so its derived dual is represented by its ordinary Hom complex, with $\ZZ$ in every degree $i\geq0$. That is not bounded above. These examples do not affect the bounded finite-projective assertion.
:::

## Ring spectra and trace invariants {#sec-ring-spectra-trace}

::: {.definition #def:ring-spectrum title="Ring spectra and their modules" defines="$B$-algebra; module spectrum; enveloping $B$-algebra; $A^{e}$"}

Let $B$ be a commutative (@def:operation-axioms) $S$-algebra.
A *$B$-algebra* is a monoid (@def:semigroup-monoid) in the symmetric monoidal category (@def:braided-symmetric) of $B$-modules under $\wedge_B$, and a module spectrum over it is a module for that monoid [@EKMM07, Def. VII.1.1].
The *enveloping $B$-algebra* of a $B$-algebra $A$ is $A^{e}=A\wedge_B A^{\opop}$.
:::

::: {.definition #def:thh title="Topological Hochschild homology" defines="topological Hochschild homology; $THH^{B}(A;M)$"}

For a $B$-algebra $A$ and an $(A,A)$-bimodule $M$, the *topological Hochschild homology* of $A$ with coefficients in $M$ is the derived smash product
$$
THH^{B}(A;M)=M\wedge_{A^{e}}A
$$
[@EKMM07, Def. IX.1.1].
When $B$ is a discrete commutative (@def:operation-axioms) ring and $A$ is a $B$-algebra that is flat as a $B$-module, $\pi_n THH^{B}(A;M)\cong HH^{B}_n(A;M)$ [@EKMM07, Thm. IX.1.7].
The simplicial construction of $THH^{B}(A)$ is cyclic, and $THH^{B}(A)$ is an $S^{1}$-equivariant $B$-module [@EKMM07, Rem. IX.3.9].
:::

Algebraic $K$-theory of a ring and of an exact category, and the groups $K_n(A)=\pi_nK(A)$, are those of [@Wei13].

## Open statements {#sec-open-statements}

A stabilization of $\mathbf{Lat}_R$ by an endofunctor $F_M$ of @def:hyperbolic-stabilization is asked to do two things at once: to become invertible, so that it presents a stable category, and to move the Witt class, so that it shifts an invariant.
@thm:invertible-summand shows that on $\mathbf{Lat}_R$ these two demands are incompatible: an $M$ with $[M]\neq0$ has $b_M\neq0$ and so $F_M$ is not an equivalence, while an $M$ for which $F_M$ is an equivalence has $[M]=0$ and induces the identity on $W(R)$.

::: {#qst:stable-infinity-category-of-lattices .question}
Let $R$ be a Dedekind domain with $4\cdot1_R\neq0$ and let $S=F_{H(R)}$ be the hyperbolic stabilization of $\mathbf{Lat}_R$ (@def:hyperbolic-stabilization).
Is there a pointed $\infty$-category $\mcc$, a functor $\iota\colon\mathbf{Lat}_R^{\simeq}\to\mcc^{\simeq}$, and an equivalence $\iota\circ S\simeq\Sigma\circ\iota$ with $\Sigma$ the suspension of @def:loops-suspension?
:::

The literal existence question has a trivial affirmative answer: choose the zero object in any stable category and send every lattice and isometry to it and its identity, respectively. The suspension of zero is zero. Thus the equation alone expresses no nontrivial stabilization of lattices.

Requiring this particular functor to be fully faithful would instead be impossible in a stable target. Indeed, suspension is an equivalence there, so the displayed equivalence would force $S$ to be fully faithful on the core of lattices: full faithfulness of $\iota$ identifies the mapping spaces between $L,L'$ and between $S(L),S(L')$ with those between their images, which suspension identifies. But $S$ is not full, since the zero lattice has trivial automorphism group, and $S(0)=H(R)$ has the nonidentity isometry $-\id$ (the assumption $4\cdot1_R\ne0$ implies $2\cdot1_R\ne0$).

::: {.question #qst:stable-realization-of-hyperbolic-localization title="Nontrivial stable realization of hyperbolic localization"}

Form the sequential homotopy colimit of cores of lattices under $S$ in the category of spaces. The shift induced by $S$ on this colimit is invertible: deleting the first term gives a cofinal subsequence. Can this stabilized groupoid be identified with a full replete sub-groupoid of the core of a stable infinity-category, closed under suspension and desuspension, with the shift corresponding to suspension? Determine which lattice isometries and which Witt invariants survive the passage to the colimit and the proposed realization. The question is about a specified stabilization retaining morphism information, not existence of an arbitrary functor satisfying a shift identity. It is a separate strengthened formulation of the preceding question, and no dependence of the Coble stable-limit theorem on it is asserted.
:::

::: {#qst:invertible-lattice-nonzero-witt-class .question}
Is there a symmetric monoidal structure on a category built from $\mathbf{Lat}_R$, other than the orthogonal sum of @def:orthogonal-sum, with an invertible object $M$ whose class in $W(R)$ is nonzero?
@thm:invertible-summand answers this for $(\mathbf{Lat}_R,\perp,0)$ itself.
:::

::: {#qst:discriminant-through-poincare-complexes .question}
Does the discriminant construction of @sec-lattices-discriminant factor through the $\epsilon$-quadratic Poincaré complexes of @def:poincare-complex over $\bZ$, and through which functor?
:::
