---
title: "K3 moduli: families, periods, and canonical divisors"
author:
  - name: D. Zack Garza
date: December 2026
lang: en
link-citations: true
colorlinks: true
abstract: |
  We develop a connected account of K3 moduli beginning with families, their classifying objects, and the Grothendieck construction.
  Hodge structures provide the linear comparison, while the full K3 period domain requires a deliberate relaxation of positivity on the middle Hodge summand.
  Markings, Kähler chambers, polarization classes, lattice embeddings, and group actions refine the family problem in different ways.
  We then formulate relative divisor and stable-pair problems over a general universal family and specialize to canonical divisors on polarized K3 surfaces.
  The rational-curve divisor connects reduced curve counts and recognizability under Kulikov degeneration to a projective stable-pair compactification with semitoroidal normalization.
---

# Families, classifying objects, and Hodge data

A *moduli problem* organizes geometric objects over varying bases, together with their isomorphisms and their behaviour under pullback.
This organization is what makes a family into a map to a moduli object.
Cohomology supplies a second moduli problem, consisting of local systems with Hodge structures, and a period map compares the two.
The distinction between the geometric family and its cohomological image will determine which additional data must be retained.

## Families as a moduli functor

Fix a base scheme $S_0$ and a class $\mathcal V$ of geometric objects.
Assume that membership in $\mathcal V$ is invariant under isomorphism and extension of algebraically closed fields.
Taking $S_0=\operatorname{Spec}\ZZ$ permits a single formulation before restricting the characteristic; taking $S_0=\operatorname{Spec}\CC$ gives the algebraic setting for comparison with complex analytic geometry.

::: {.definition #def:family-moduli-functor title="The groupoid of families"}

For an $S_0$-scheme $T$, let $\mathscr F_{\mathcal V}(T)$ be the groupoid whose objects are morphisms $f:X\to T$ of algebraic spaces that are proper, flat and of finite presentation, with $X_{\bar t}\in\mathcal V$ for every geometric point $\bar t\to T$.
Its morphisms are isomorphisms over $T$.
Thus

\begin{align*}
\mathscr F_{\mathcal V}(T)
&=\{X\to T\text{ proper, flat and finitely presented};\ X_{\bar t}\in\mathcal V\}^{\simeq}.
\end{align*}

The superscript $\simeq$ denotes the *core*: all objects are retained, and only equivalences are retained as arrows.

:::

For $u:T'\to T$, base change assigns $X\times_TT'\to T'$ to $X\to T$.
The canonical identifications between iterated fibre products make this a contravariant pseudofunctor to groupoids, or equivalently a functor

\begin{align*}
\mathscr F_{\mathcal V}:(\mathrm{Sch}/S_0)^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_{\infty}.
\end{align*}

The classical values are $1$-truncated spaces, but the space-valued formulation also accommodates higher moduli problems.
A family has automorphisms, so its value is generally a groupoid rather than a set.
Passing to isomorphism classes is a further operation.

Other classes of morphisms give related family problems.
One can require separatedness, flatness and finite presentation without requiring properness.
In complex analytic geometry, one can take smooth proper holomorphic maps with fibres in a specified class of compact complex manifolds.
These choices specify which families the moduli object classifies.

### Descent and the choice of geometric category

A descent datum for a cover $\{T_i\to T\}$ consists of families $X_i\to T_i$ and isomorphisms between their pullbacks to $T_i\times_TT_j$, satisfying the cocycle condition on triple overlaps.
Effective descent asks that such data arise from a family over $T$, uniquely up to the appropriate isomorphism.
Descent for arrows asks that compatible local isomorphisms glue uniquely.

For algebraic spaces, fppf descent is effective, and properness, flatness and finite presentation descend.
Consequently the groupoid of proper flat finitely presented algebraic spaces is an fppf stack [@stacks-0D1D, Lemma 99.13.3].
The geometric-fibre condition defining $\mathcal V$ restricts this stack whenever that condition is preserved and detected after the geometric base changes occurring in the cover.
The role of algebraic spaces here is precise: the descended object remains in the chosen geometric category.

More generally, let $\mathscr A$ be a stack of geometric objects, and let $P$ be a condition on its objects that is invariant under equivalence, preserved by pullback, and local on the base.
The full subfunctor $\mathscr A_P$ is a stack.
Indeed, descent in $\mathscr A$ produces the global object from a compatible local family; locality of $P$ places that object in $\mathscr A_P$.
Fullness of the inclusion gives descent for arrows.
This argument applies equally to groupoid-valued and space-valued stacks.

### Derived families

The same construction can be made on a chosen site of derived schemes.
Let $\mathscr A^{\mathrm{der}}(T)$ be the $\infty$-category of derived geometric objects over $T$ in a category with effective descent.
Take the core of the full subcategory satisfying the chosen derived flatness, finite-presentation and properness conditions, together with the prescribed condition on geometric fibres.
This defines

\begin{align*}
\mathscr F^{\mathrm{der}}_{\mathcal V}(T)
&=\bigl(\mathscr A^{\mathrm{der}}_{\mathcal V}(T)\bigr)^{\simeq}.
\end{align*}

Its pullbacks are derived fibre products.
The fibre condition is imposed after pullback to a geometric point and passage to the specified classical truncation.
Ampleness of a derived line bundle is likewise tested on its underlying classical line bundle.
When the defining conditions are local on the chosen derived site, the preceding full-substack argument proves descent.
Representability by an algebraic or derived geometric stack is a separate geometric theorem, beyond this construction of the moduli functor.

## The Grothendieck construction and its variance

The category-of-elements construction packages an indexed collection of spaces as one object over the indexing category.
Its general form does not require the indexing objects to be varieties.

::: {.definition #def:general-grothendieck-construction title="A Grothendieck construction with a chosen test object"}

Let $F:\mathcal C\to\mathcal D$ be a functor of $\infty$-categories and let $y\in\mathcal D$.
Define the space-valued functor

\begin{align*}
\Phi_y(c)&=\operatorname{Map}_{\mathcal D}(y,F(c)).
\end{align*}

Its *category of elements*, denoted $\int_{\mathcal C}^{y}F$, is a left fibration over $\mathcal C$ with fibre $\Phi_y(c)$ over $c$.
Equivalently, it is the pullback

\begin{align*}
\int_{\mathcal C}^{y}F
&\simeq\mathcal C\times_{\mathcal D}\mathcal D_{y/},
\end{align*}

where $\mathcal D_{y/}\to\mathcal D$ sends an arrow out of $y$ to its target.

:::

An object is a pair $(c,p)$ with $p:y\to F(c)$.
Over an arrow $u:c\to c'$, its transport is the composite $F(u)\circ p$.
A morphism to $(c',p')$ includes an identification of this composite with $p'$, with higher coherences supplied by the $\infty$-categorical construction.
The projection is a left fibration precisely because its transport is covariant.
This is the category-of-elements construction for $\Phi_y$ [@Lur18c, Definition 5.6.2.1 and Example 5.6.2.9].

The choice $y=*$ is particularly useful when $\mathcal D=\operatorname{Cat}_{\infty}$.
A functor $*\to F(c)$ selects an object of $F(c)$, and equivalences between such functors are equivalences of the selected objects.
Therefore

\begin{align*}
\operatorname{Map}_{\operatorname{Cat}_{\infty}}(*,F(c))
&\simeq F(c)^{\simeq}.
\end{align*}

For a moduli functor $\mathscr F:\mathcal B^{\mathrm{op}}\to\operatorname{Grpd}_{\infty}$, the corresponding object is a right fibration over $\mathcal B$.
This is the contravariant form of the same construction.
In the classical groupoid-valued case, its objects are pairs $(T,x)$ with $x\in\mathscr F(T)$, and an arrow from $(T',x')$ to $(T,x)$ consists of a map $u:T'\to T$ and an isomorphism $x'\simeq u^*x$.
Its fibre over $T$ is exactly $\mathscr F(T)$.

Thus the moduli functor and its category fibred in groupoids are two descriptions of the same pullback data.
The general space-valued version is the right-fibration formulation of straightening and unstraightening.
Covariant transport and category-of-elements presentations are discussed in [@Lur18c, §7.4.2]; passage to opposites gives the contravariant version.

## Yoneda and the universal family

Let $\mathcal P(\mathcal B)=\operatorname{Fun}(\mathcal B^{\mathrm{op}},\operatorname{Grpd}_{\infty})$, and write

\begin{align*}
h_T&=\operatorname{Map}_{\mathcal B}(-,T).
\end{align*}

On a subcanonical site, $h_T$ is also a sheaf.
The *classifying object* associated with a moduli functor is the presheaf or stack $\mathcal M=\mathscr F$ itself.
The notation $B\mathscr F$ can be used for this classifying object, with the category of elements as its right-fibration presentation.
Representability by an object of $\mathcal B$ is an additional property.

::: {.theorem #thm:moduli-yoneda title="Yoneda for the moduli functor"}

Evaluation at the identity gives a natural equivalence

\begin{align*}
\operatorname{Map}_{\mathcal P(\mathcal B)}(h_T,\mathscr F)
&\simeq\mathscr F(T).
\end{align*}

Equivalently, maps over $\mathcal B$ from the right fibration $\mathcal B_{/T}$ to the right fibration presenting $\mathscr F$ form the space $\mathscr F(T)$.

:::

::: {.proof title="Proof"}

A natural transformation $\alpha:h_T\to\mathscr F$ determines $x=\alpha_T(\mathrm{id}_T)$.
Conversely, an object $x\in\mathscr F(T)$ determines a transformation by

\begin{align*}
u:S\to T&\longmapsto u^*x.
\end{align*}

The pullback coherences make this natural.
Evaluating this transformation at $\mathrm{id}_T$ recovers $x$.
Starting with $\alpha$, naturality along $u$ identifies $\alpha_S(u)$ with $u^*\alpha_T(\mathrm{id}_T)$, recovering $\alpha$.
The construction also transports isomorphisms and their coherences, giving an equivalence of spaces rather than merely a bijection of object classes.
This is the space-valued Yoneda lemma [@Lur18c, Proposition 8.3.1.3].

:::

Suppose now that $\mathscr F$ classifies geometric families $X\to T$.
Define $\mathcal E(T)$ to be the groupoid of a family together with a section.
In the derived formulation, take the corresponding space of sections.
In either case this is the indexed sum

\begin{align*}
\mathcal E(T)
&=\int_{x\in\mathscr F(T)}\operatorname{Map}_{/T}(T,X_x).
\end{align*}

Forgetting the section gives $\pi:\mathcal E\to\mathcal M$.
This second Grothendieck construction integrates the functors of points of the families already indexed by $\mathcal M$.

::: {.theorem #thm:universal-family-pullback title="The universal-family identity"}

If $p:T\to\mathcal M$ corresponds to the family $X_p\to T$, then

\begin{align*}
X_p&\simeq T\times_{\mathcal M}\mathcal E.
\end{align*}

:::

::: {.proof title="Proof"}

For a test object $S$ with a map $u:S\to T$, an $S$-point of the pullback is a section of the family classified by $p\circ u$.
That family is $X_p\times_TS\to S$.
A section of it is precisely a map $S\to X_p$ over $T$.
This identification is natural in $S$ and respects all isomorphisms, so Yoneda identifies the pullback with $X_p$.

:::

The identity is expressed by the Cartesian square

\begin{center}
\input{figures/universal-family.tikz}
\end{center}

The universal object lives over the moduli stack.
Its existence in this form follows from the family problem itself; it does not assert the existence of a universal family over a coarse space of isomorphism classes.

## Torsors and quotient stacks

Let $G$ be a sheaf of groups on the chosen site.
A *left $G$-torsor* $P\to T$ is locally isomorphic to $G\times T\to T$, with $G$ acting by left translation.
Equivalently, it is locally inhabited and the map $G\times P\to P\times_TP$ given by $(g,p)\mapsto(gp,p)$ is an isomorphism.
In an $\infty$-topos this definition uses an effective epimorphism and an equivalence in the same formula, for a group object $G$.

::: {.definition #def:quotient-stack-functor title="The quotient stack"}

For a left $G$-space $Y$, the *quotient stack* is given by

\begin{align*}
[Y/G](T)
&=\{P\to T\text{ a }G\text{-torsor},\ \phi:P\to Y\text{ equivariant}\}^{\simeq}.
\end{align*}

An arrow is an equivariant isomorphism of torsors compatible with their maps to $Y$.
In particular, $BG=[*/G]$ is the stack of $G$-torsors.

:::

This description is the descent completion of the action groupoid.
To see it, trivialize $P$ on a cover $\{T_i\to T\}$.
The equivariant map is then described by local maps $y_i:T_i\to Y$.
On overlaps the trivializations differ by transition functions in $G$, and equivariance identifies $y_i$ with the corresponding translate of $y_j$.
The transition functions satisfy the cocycle relation on triple overlaps.
Conversely such data glue the trivial torsors to $P$ and the local maps to an equivariant $\phi$.
Compatible local arrows glue in the same way, proving the quotient formula at the level of groupoids [@stacks-036Z] [@stacks-044Q].

For $Y=*$ this reduces to the familiar moduli functor $T\mapsto\operatorname{Bun}_G(T)$ of torsors on the varying base.
For an object of $[Y/G](T)$ represented by a trivial torsor and a section $y$, its automorphisms are the sections of $G$ that fix $y$.
Stabilizers are therefore intrinsic to the quotient stack.
Over a nontrivial base, torsors also retain the possibility of locally defined objects glued by the group action.

This has a useful converse.
If a moduli problem admits a sheaf of markings that is a $G$-torsor over every family, let $\mathcal M^{\mathrm{mark}}$ be its marked version.
Local markings identify an unmarked family with an equivariant map from its marking torsor to $\mathcal M^{\mathrm{mark}}$.
The preceding descent argument gives

\begin{align*}
\mathcal M&\simeq[\mathcal M^{\mathrm{mark}}/G].
\end{align*}

The quotient is determined by the actual marking torsor and its descent data.
Replacing marked objects by a simpler invariant requires a further analysis of the fibres and morphisms of that invariant.

## Elliptic curves as a complete example

### Uniformization and the upper half-plane

An *elliptic curve* is a smooth genus-one curve with a distinguished origin.
Complex uniformization identifies it with $(\CC/\Lambda,0)$ for a lattice $\Lambda\subset\CC$ of rank two [@Sil09, Chapter VI, §5].
Choose an oriented basis $(\omega_1,\omega_2)$ of $\Lambda$ and divide by $\omega_1$.
The resulting parameter $\tau=\omega_2/\omega_1$ lies in the *upper half-plane*

\begin{align*}
\mathfrak H&=\{\tau\in\CC:\operatorname{Im}\tau>0\},
\qquad E_\tau=\CC/(\ZZ+\tau\ZZ).
\end{align*}

A change of oriented integral basis acts by

\begin{align*}
\gamma\tau&=\frac{a\tau+b}{c\tau+d},
\qquad\gamma\in\operatorname{SL}_2(\ZZ).
\end{align*}

Multiplication by $(c\tau+d)^{-1}$ identifies the two quotient tori.
Conversely an origin-preserving isomorphism of complex tori lifts to multiplication by a nonzero complex scalar carrying one lattice to the other, and hence arises from this change-of-basis relation.

The same fractional-linear action of $\operatorname{SL}_2(\RR)$ is transitive on $\mathfrak H$.
For $\tau=x+iy$, a matrix with entries $a=\sqrt y$, $b=x/\sqrt y$, $c=0$ and $d=1/\sqrt y$ sends $i$ to $\tau$.
A determinant-one real matrix fixes $i$ exactly when $a=d$, $b=-c$ and $a^2+c^2=1$.
Its stabilizer is therefore $\operatorname{SO}_2(\RR)$, proving

\begin{align*}
\mathfrak H&\simeq\operatorname{SL}_2(\RR)/\operatorname{SO}_2(\RR).
\end{align*}

The weight-one Hodge description gives the same domain.
Let $L=\ZZ e\oplus\ZZ f$ with skew form $B(e,f)=-1$.
For $v_\tau=\tau e+f$,

\begin{align*}
iB(v_\tau,\overline{v_\tau})&=2\operatorname{Im}\tau.
\end{align*}

Any positive line has nonzero $f$-coordinate, so it has this normalized form for a unique $\tau\in\mathfrak H$.
Its conjugate is the complementary Hodge line.
Thus the upper half-plane parametrizes the marked positive weight-one Hodge structures on this skew lattice.

### Differentiable markings of the torus

For the oriented smooth torus $M=T^2$, let $\mathcal J(M)$ be the complex structures compatible with its orientation.
Its *Teichmüller space* and *mapping-class group* are

\begin{align*}
\operatorname{Teich}(T^2)&=\mathcal J(T^2)/\operatorname{Diff}_0(T^2)\simeq\mathfrak H,
\\
\operatorname{MCG}(T^2)  &=\operatorname{Diff}^+(T^2)/\operatorname{Diff}_0(T^2)\simeq\operatorname{SL}_2(\ZZ).
\end{align*}

The second isomorphism is induced by the action on $H_1(T^2,\ZZ)$ [@FM12, Theorem 2.5].
Surjectivity is already visible from linear maps of $\RR^2$ preserving $\ZZ^2$; the theorem identifies its kernel with the diffeomorphisms isotopic to the identity.
Fixing an oriented homology basis, the normalized period above gives the first identification [@FM12, §10.2].
Every $\tau\in\mathfrak H$ is realized by the corresponding complex torus.
If two marked complex structures have the same normalized period, uniformization gives a biholomorphism inducing the identity on the chosen homology, hence isotopic to the identity by the mapping-class statement.
The holomorphic period coordinate identifies this parameter space with $\mathfrak H$, and the residual mapping-class action is the displayed fractional-linear action.

These are identifications of marking spaces and component groups.
Translations are isotopic to the identity on the torus, so they disappear from the mapping-class group even though they remain automorphisms of an unpointed genus-one curve.
The family stack $\mathcal M_{1,1}$ below retains an origin; that pointedness is required for its particular quotient-stack presentation.

### The quotient classifies families

The family $E_\tau$ is obtained from $\CC\times\mathfrak H$ by the translations $(z,\tau)\mapsto(z+m+n\tau,\tau)$, for $(m,n)\in\ZZ^2$.
The transformations

\begin{align*}
(z,\tau)&\longmapsto
\left(\frac{z}{c\tau+d},\frac{a\tau+b}{c\tau+d}\right)
\end{align*}

descend to the changes of marking of this universal family.
A smooth proper genus-one family with a section has, locally on its analytic base, a marking of its integral first homology and a nonzero relative holomorphic one-form.
Integrating that form along the marked cycles gives holomorphic periods; their ratio maps the base to $\mathfrak H$.
Integration from the section identifies the family with the pullback of the displayed torus family.
Changing the marked cycles gives the $\operatorname{SL}_2(\ZZ)$ transition functions.
The torsor description of quotient stacks therefore gives

\begin{align*}
\mathcal M_{1,1}^{\mathrm{an}}
&\simeq[\mathfrak H/\operatorname{SL}_2(\ZZ)].
\end{align*}

The coarse orbit space classifies elliptic curves up to isomorphism, while the quotient stack retains their origin-preserving automorphisms.
For example, $-I$ fixes every point of $\mathfrak H$ and acts on the corresponding curve as $[-1]$.

### Smooth plane cubics and the choice of origin

A smooth plane cubic gives a genus-one curve with the degree-three line-bundle class $L=\mathcal O_C(1)$.
Its quotient by projective changes of coordinates retains this class and the associated projective embedding.
This is a different decoration from an origin.

For a pointed elliptic curve $(E,0)$, consider the embedding by $L=\mathcal O_E(3\cdot0)$.
Translation by $p$ preserves $L$ precisely when $3p=0$: under the identification $E\simeq\operatorname{Pic}^0(E)$, the class of $t_p^*L\otimes L^{-1}$ is $-3p$.
Such a translation acts on the complete linear system and extends to a projective automorphism of the embedded cubic.
It need not fix the origin.
Indeed,

\begin{align*}
1\longrightarrow E[3]\longrightarrow\operatorname{Aut}(E,L)
&\longrightarrow\operatorname{Aut}(E,0)\longrightarrow1
\end{align*}

is split by the origin-preserving automorphisms.
Every automorphism of $E$ is a translation followed by an origin-preserving automorphism, which proves this description.
Uniformization gives $E[3]\simeq(\ZZ/3\ZZ)^2$.

The difference is already visible at a parameter $\tau$ that is not quadratic over $\QQ$.
A matrix fixing $\tau$ satisfies $c\tau^2+(d-a)\tau-b=0$, so it is $\pm I$.
The pointed automorphism group then has order two, while the embedded cubic has eighteen automorphisms preserving its degree-three class.
The stacks consequently retain different data even though their coarse one-parameter classification agrees: multiplication by three on $E$ is surjective, so translations identify any degree-three class with one of the form $\mathcal O_E(3\cdot0)$ after a choice of origin.

## Line bundles, relative Picard classes, and ampleness

The stack $B\mathbb G_m$ classifies line bundles.
A line bundle has a torsor of frames, and a $\mathbb G_m$-torsor produces a line bundle by the standard one-dimensional representation.
Local trivializations identify both constructions with gluing by invertible functions, proving they are inverse.

For a family $f:X\to S$, this gives the *relative line-bundle stack*

\begin{align*}
\mathscr{Pic}_{X/S}(T)
&=\operatorname{Map}_{/T}(X_T,B\mathbb G_{m,T}).
\end{align*}

Its objects are line bundles on $X_T$ and its arrows are their isomorphisms.
In the derived setting the same mapping object describes degree-zero derived line bundles and retains their higher automorphism data.
Its ample subfunctor is defined by ampleness on the underlying classical family.

The *relative Picard sheaf* instead is the fppf sheafification of

\begin{align*}
T&\longmapsto
\operatorname{Pic}(X_T)/\operatorname{im}\bigl(\operatorname{Pic}(T)\to\operatorname{Pic}(X_T)\bigr).
\end{align*}

A section of this sheaf is a relative class, locally represented by a line bundle.
A global line bundle representing it is additional information.
If $f_*\mathcal O_X=\mathcal O_S$ universally, the scalar automorphisms of a line bundle on $X_T$ form $\mathbb G_m(T)$.
Those scalars remain in $\mathscr{Pic}_{X/S}$, whereas a polarization specified as a relative Picard class does not retain a chosen scalar identification of a representative.

For a proper finitely presented family, relative ampleness is a property of a line bundle local on the base, and can be checked on its geometric fibres in this setting [@stacks-01VG] [@stacks-0D2S].
Accordingly a polarized family problem can specify a relatively ample class, together with whatever numerical or primitivity conditions are part of the geometric question.
Specifying an actual line bundle with its isomorphisms and specifying its relative class produce related but distinct moduli groupoids.

## Analytification, realization fibres, and cofibres

Over $\CC$, analytification compares different test categories.
The natural comparison has the form

\begin{align*}
\mathscr F^{\mathrm{alg}}(T)
&\longrightarrow\mathscr F^{\mathrm{an}}(T^{\mathrm{an}}).
\end{align*}

It is therefore a transformation to the pullback of the analytic moduli functor along the analytification functor on bases.
The essential image asks which analytic objects or families admit algebraizations.

For a proper complex algebraic variety $X$, coherent GAGA gives an equivalence $\operatorname{Coh}(X)\simeq\operatorname{Coh}(X^{\mathrm{an}})$ [@Huy16, Chapter 1, §3.1].
It implies full faithfulness of analytification on proper varieties.
Indeed, the graph of a holomorphic map $X^{\mathrm{an}}\to Y^{\mathrm{an}}$ is a closed analytic subspace of $(X\times Y)^{\mathrm{an}}$.
Its coherent ideal algebraizes, together with its inclusion in the structure sheaf, to a closed subspace $\Gamma\subset X\times Y$.
The projection $\Gamma\to X$ is proper and has zero-dimensional fibres, hence is finite.
Its analytification is an isomorphism; the finite structure-algebra map is consequently an isomorphism by the faithful coherent comparison.
Thus $\Gamma\to X$ is an isomorphism, and the other projection gives the unique algebraic map.
The consequence for a fixed analytic object can now be expressed while retaining its automorphisms.

::: {.proposition #prop:algebraization-fibre title="The groupoid of algebraizations of a fixed object"}

Let $A:\mathcal G\to\mathcal H$ be a fully faithful functor of groupoids.
For $Y\in\mathcal H$, the homotopy fibre of $A$ over $Y$ is empty if $Y$ is outside the essential image, and contractible otherwise.

:::

::: {.proof title="Proof"}

An object of the fibre is $(X,\phi)$ with $X\in\mathcal G$ and an isomorphism $\phi:A(X)\to Y$.
Given $(X,\phi)$ and $(X',\phi')$, full faithfulness gives a unique arrow $u:X\to X'$ satisfying $A(u)=(\phi')^{-1}\phi$.
Thus any two objects are uniquely isomorphic and every automorphism is the identity.
A nonempty fibre is consequently equivalent to the terminal groupoid.

:::

Applied to proper GAGA, this says that the groupoid of algebraizations together with an identification of their analytifications with a fixed analytic object is empty or contractible.
It isolates existence from uniqueness.
An object can have many automorphisms in its moduli groupoid, while its groupoid of algebraizations with a fixed identification is still contractible.

Relative comparison requires the hypotheses of the relevant relative algebraization theorem.
Fibrewise algebraicity alone does not replace them.
For example, the trivial family $\PP^1\times\mathbb A^1\to\mathbb A^1$ is proper over its base, but its analytification has the relative automorphism $(z,t)\mapsto(e^t z,t)$.
This is not algebraic: evaluating on the section $z=1$ would make $e^t$ a regular function on $\mathbb A^1$, hence a polynomial, whereas a nonconstant polynomial over $\CC$ has a zero and $e^t$ does not.
Properness over the base is different from properness of the total space over $\CC$.

The same fibre language applies to a period map $p:\mathcal M\to\mathcal H$.
After choosing an ambient $\infty$-topos of moduli sheaves and an object $\eta:T\to\mathcal H$, define

\begin{align*}
\operatorname{fib}_{\eta}(p)
&=T\times_{\mathcal H}\mathcal M.
\end{align*}

It classifies geometric families together with an identification of their cohomological image with the prescribed datum $\eta$.
This formulation retains both the existence problem and the morphisms among realizations.

The formal cofiber appearing alongside this fibre has an equally precise meaning once the ambient category is fixed:

\begin{align*}
\operatorname{cofib}(p)
&=\mathcal H\amalg_{\mathcal M}*.
\end{align*}

This is a homotopy pushout.
In presheaves it is computed objectwise; in sheaves the result is sheafified.
It records an attachment in the ambient homotopy theory, rather than the complement of the essential image.
For instance, the cofiber of an identity is a point, while the complement of its image is empty.
Realization and algebraization are therefore expressed directly by the essential image and these homotopy fibres.
A modular compactification asks a further geometric question: whether the chosen moduli problem embeds densely and openly into a proper moduli object with specified boundary families.

## Hodge structures in arbitrary weight

The linear data attached to a smooth proper complex family can be organized by the same methods.
For middle cohomology in real dimension $2w$, the cup-product pairing has symmetry $(-1)^w$ by graded commutativity.
After removing torsion, it is an integral bilinear pairing; markings identify its local-system fibres with a fixed lattice.
The variation of the Hodge decomposition then supplies the period data.

### Decompositions and polarization

Fix a finite-rank free lattice $L$, a nondegenerate integral bilinear form $B$, a nonnegative weight $w$, and Hodge numbers $\mathbf a=(a_0,\ldots,a_w)$ with $a_p=a_{w-p}$ and $\sum_pa_p=\operatorname{rank}L$.
The form is required to satisfy $B(y,x)=(-1)^wB(x,y)$.
These indices describe effective Hodge structures; allowing finitely many nonzero $a_p$ with $p\in\ZZ$ gives the identical definition without effectiveness.

::: {.definition #def:hodge-data-general title="Hodge data and the Hodge–Riemann condition"}

A *Hodge decomposition* of type $(w,\mathbf a)$ is a direct sum satisfying

\begin{align*}
L_{\CC}           &=\bigoplus_{p+q=w}H^{p,q},
\qquad\dim_{\CC}H^{p,w-p}=a_p,
\\
\overline{H^{p,q}}&=H^{q,p}.
\end{align*}

Compatibility with $B$ requires

\begin{align*}
B(H^{p,q},H^{r,s})&=0
\quad\text{unless }(p+r,q+s)=(w,w).
\end{align*}

With the cup-product sign convention, the *polarization condition* is

\begin{align*}
(-1)^{w(w-1)/2}i^{p-q}B(v,\bar v)&>0
\qquad(0\ne v\in H^{p,q}).
\end{align*}

:::

These are the standard pure Hodge and polarization conditions, with the sign factor displayed explicitly [@Huy16, Chapter 3, §1].
Equivalently, the *Weil operator* $C$ acts on $H^{p,q}$ by $i^{p-q}$, and $(-1)^{w(w-1)/2}B(Cv,\bar v)$ is positive for every nonzero $v$.
Orthogonality makes this Hermitian form a direct sum of its restrictions to the Hodge summands.

For fixed $(L,B,w,\mathbf a)$, the decompositions form a marked parameter space.
Allowing integral isometries preserving the decomposition as arrows gives the corresponding Hodge moduli groupoid, denoted $\operatorname{Hodge}(L,w,\mathbf a)$.
Its marked parameter space carries the action of

\begin{align*}
\Gamma_L&=\operatorname{Aut}(L,B),
\end{align*}

and the unmarked family problem is the associated quotient stack.
As the lattice varies through its groupoid of isometries, transport of structure makes the construction functorial.
This separates the parameter space of decompositions on one marked lattice from the groupoid in which markings may change.

### Filtrations and the compact dual

Set $F^p=\bigoplus_{r\ge p}H^{r,w-r}$.
The decomposition conditions are equivalently expressed by a decreasing filtration with

\begin{align*}
\dim F^p        &=\sum_{r\ge p}a_r,
\\
L_{\CC}         &=F^p\oplus\overline{F^{w-p+1}},
\\
B(F^p,F^{w-p+1})&=0.
\end{align*}

The middle identity is *opposedness*.
Starting with the decomposition, its two summands consist of the indices $r\ge p$ and $r<p$.
Conversely opposedness recovers

\begin{align*}
H^{p,q}&=F^p\cap\overline{F^q}
\qquad(p+q=w).
\end{align*}

To see the dimension statement in this direction, opposedness at $p+1$ gives $L_{\CC}=F^{p+1}\oplus\overline{F^{w-p}}$.
Restricting the projection along $F^{p+1}$ to $F^p$ identifies its image with $F^p\cap\overline{F^{w-p}}$, so that intersection has dimension $\dim F^p-\dim F^{p+1}=a_p$.
These intersections reconstruct the filtration, and conjugation exchanges complementary indices.
The filtration orthogonality condition then gives the decomposition-level bilinear orthogonality.

The increasing convention $F_p=\bigoplus_{j\le p}H^{j,w-j}$ encodes the same data, with opposedness $L_{\CC}=F_p\oplus\overline{F_{w-p-1}}$.
The choice of indexing does not change the moduli problem.

Let $G=\operatorname{Aut}(L_{\QQ},B)$.
Choose an admissible reference flag with the prescribed dimensions and bilinear orthogonality, and let $P\subset G_{\CC}$ be its stabilizer.
Extending bases adapted to isotropic flags to bases adapted to $B$ shows that $G(\CC)$ acts transitively on these flags.
The full *compact dual* is

\begin{align*}
\check D&=G(\CC)/P.
\end{align*}

It can be disconnected when $G$ is orthogonal.
If $G_{\CC}^{\circ}$ denotes the identity component and $P^{\circ}=P\cap G_{\CC}^{\circ}$, the component containing the reference flag is $G_{\CC}^{\circ}/P^{\circ}$; here $P^{\circ}$ is a parabolic subgroup, the stabilizer of the specified isotropic partial flag.

Opposedness and the Hodge–Riemann inequalities select the period domain inside this compact dual.
Each connected component is an open orbit of $G(\RR)^{\circ}$ with compact stabilizer.
Transitivity follows by choosing bases orthonormal for the positive Hodge Hermitian form in each summand and matching their conjugate bases; the resulting real map preserves $B$.
The stabilizer is compact because an isometry preserving the decomposition preserves this positive Hermitian form.
The real inequalities are the geometric distinction between the compact flag variety and the period domain [@Huy16, Chapters 3 and 6].
A general period domain need not be Hermitian symmetric.

### The relaxed middle-positivity construction

::: {.definition #def:hodge-prime-general title="Relaxing positivity on the middle Hodge summand"}

For even weight $w=2m$, define $\operatorname{Hodge}'(L,w,\mathbf a)$ by retaining the decomposition, dimensions, conjugation and bilinear orthogonality conditions, and requiring the Hodge–Riemann inequality only on the summands $H^{p,q}$ with $p\ne q$.
No positivity condition is imposed on $H^{m,m}$.

:::

This construction retains all the nonmiddle Hodge positivity while allowing a different signature on the middle real subspace.
For odd weight there is no middle summand, so the same prescription agrees with the ordinary polarized condition.
The filtration, opposedness and compact-dual description remain available; the admissible real locus is selected by the reduced collection of inequalities.

The distinction is particularly transparent in weight two.
For a generator $\omega=u+iv$ of $H^{2,0}$, orthogonality and nonmiddle positivity say

\begin{align*}
B(\omega,\omega)    &=0,
\\
B(\omega,\bar\omega)&>0.
\end{align*}

Expanding the first equation gives $B(u,u)=B(v,v)$ and $B(u,v)=0$; the second gives $2B(u,u)>0$.
Thus $\RR u\oplus\RR v$ is a positive real plane.
Its orthogonal is the real middle Hodge subspace.
The ordinary polarized condition would force that orthogonal to be negative definite.
The relaxed condition leaves its remaining signature determined by the ambient form.

Conversely a complex line satisfying the two displayed equations determines $H^{2,0}=\CC\omega$, $H^{0,2}=\CC\bar\omega$ and $H^{1,1}=(\CC\omega\oplus\CC\bar\omega)^\perp$.
The two lines are independent because their pairing is positive.
This gives a complete reconstruction of the weight-two decomposition from its period line under the relaxed condition.
It is the linear construction needed before deciding which additional geometric classes and positivity data a surface moduli problem should retain.

# K3 surfaces, periods, and decorations {#sec:k3}

## The full cohomology lattice

A *complex K3 surface* is a smooth compact complex surface $X$ with $K_X\simeq\OO_X$ and $H^1(X,\OO_X)=0$.
Every such surface is Kähler.
Its second integral cohomology, equipped with cup product, is the even unimodular lattice

\begin{align*}
H^2(X,\ZZ)                  &\simeq\Lambda:=U^{\oplus3}\oplus E_8(-1)^{\oplus2},
\\
\operatorname{sign}(\Lambda)&=(3,19).
\end{align*}

Here $U$ is the hyperbolic plane and $E_8$ denotes the positive definite root lattice.
The Hodge decomposition has dimensions $(1,20,1)$.
These statements, including the independence of the oriented differentiable type from the complex structure, are reviewed in [@Huy16, Chapter 1, §3; @AE25, §§2–3].
We write $(\alpha,\beta)=\int_X\alpha\smile\beta$ for the pairing, extending it bilinearly to complex cohomology.

The full cohomology lattice illustrates why the distinction between $\operatorname{Hodge}$ and $\operatorname{Hodge}'$ matters.
The surface supplies an integral Hodge structure on $H^2$; the cup-product form is not a polarization on this entire Hodge structure.
With the sign convention of the preceding section, ordinary weight-two positivity would require $H^{1,1}_{\RR}$ to be negative definite.
For a K3 surface it instead has signature $(1,19)$: its positive direction includes every Kähler class.
Removing positivity only on the middle summand retains the actual geometric data.

::: {#prop:k3-relaxed-periods .proposition title="The full K3 period domain"}
For the fixed lattice $\Lambda$, the space of decompositions underlying $\operatorname{Hodge}'(\Lambda,2,(1,20,1))$ is

\begin{align*}
\mathbb D_{\Lambda}&=\{[\omega]\in\PP(\Lambda_{\CC}):(\omega,\omega)=0,\ (\omega,\bar\omega)>0\}.
\end{align*}

It is an open subset of a smooth quadric of complex dimension $20$.
The corresponding space satisfying ordinary positivity on every summand is empty.
:::

::: {.proof title="Proof"}
Write $\omega=u+iv$ with $u,v\in\Lambda_{\RR}$.
The two period conditions give

\begin{align*}
(u,u)&=(v,v)>0,
\\
(u,v)&=0.
\end{align*}

Thus $P_{\omega}=\RR u\oplus\RR v$ is a positive real plane.
Its orthogonal has signature $(1,19)$.
The assignments

\begin{align*}
H^{2,0}&=\CC\omega,
\\
H^{0,2}&=\CC\bar\omega,
\\
H^{1,1}&=(\CC\omega\oplus\CC\bar\omega)^{\perp}
\end{align*}

therefore satisfy the prescribed dimensions, conjugation, orthogonality, and positivity on the two nonmiddle summands.
Conversely, those conditions recover exactly these equations and this decomposition.
Full middle positivity would require signature $(2,20)$ on the total real space, contradicting $(3,19)$.
Finally, nondegeneracy of the form makes its projective quadric smooth; its dimension is $22-2=20$, and the strict inequality defines an analytic open subset.
:::

This identification is at the level of the parameter space with a fixed lattice.
Allowing changes of marking gives its action groupoid under $O(\Lambda)$.
A geometric period functor must still distinguish which integral Hodge isometries arise from isomorphisms of surfaces.

Two further descriptions clarify the geometry.
Let $Q\subset\PP(\Lambda_{\CC})$ be the isotropic quadric.
Differentiating the equation $(\omega,\omega)=0$ in a direction $v$ gives $2(\omega,v)=0$.
Since a projective tangent vector is a map from the line $\CC\omega$ to its quotient, this yields

\begin{align*}
T_{[\omega]}Q&=\operatorname{Hom}_{\CC}(\CC\omega,\omega^{\perp}/\CC\omega).
\end{align*}

Its embedded projective tangent hyperplane is $\PP(\omega^{\perp})$.
The quotient in the intrinsic tangent formula is essential: the line itself accounts for rescaling the homogeneous representative.

For comparison, choose an orthogonal real decomposition $\Lambda_{\RR}\simeq\RR^3\oplus\RR^{19}$ in which the quadratic form is $\lVert x\rVert^2-\lVert y\rVert^2$.
Its nonzero real null cone is

\begin{align*}
\mathcal N\setminus\{0\}&\simeq(0,\infty)\times S^2\times S^{18},
\\
(r,a,b)                 &\longmapsto(ra,rb).
\end{align*}

Projectivizing removes $r$ and identifies $(a,b)$ with $(-a,-b)$.
This real null cone is distinct from $\mathbb D_\Lambda$, whose point is a complex null line giving an oriented positive real two-plane.

The cone's saddle geometry can also be made precise.
For $q(z)=B(z,z)$ and a nonzero null vector $z$, the differential $dq_z=2B(z,-)$ is nonzero, so the cone is smooth there with tangent space $z^\perp$.
Choose a null vector $z'$ with $B(z,z')=1$; together they span a hyperbolic plane.
Its orthogonal has signature $(2,18)$, and $z^\perp$ is the direct sum of that orthogonal with the radical $\RR z$.
The restriction of the Hessian $2B$ to the tangent space therefore has two positive, eighteen negative, and one zero direction.
Up to a nonzero scalar, it is the second fundamental form of the cone, so the nonzero cone has mixed curvature and a flat radial direction.
The origin is instead a singular point of the cone.
As a critical point of the function $q$ on the ambient vector space, it is a nondegenerate saddle of Morse index $19$; the nonzero cone points are not critical points of $q$.

The unpolarized domain is not a Hermitian symmetric domain of noncompact type.
Indeed, if $W\subset\Lambda_{\RR}$ is a positive definite three-plane, the nonsingular conic

\begin{align*}
C_W&=\{[\omega]\in\PP(W_{\CC}):(\omega,\omega)=0\}\simeq\PP^1
\end{align*}

lies entirely inside $\mathbb D_\Lambda$: for nonzero $u+iv$ in $W_{\CC}$ satisfying the null equation, positivity of $W$ gives $(\omega,\bar\omega)>0$.
A bounded realization of a Hermitian symmetric domain of noncompact type admits no nonconstant holomorphic map from $\PP^1$, since each coordinate function on $\PP^1$ is constant.
When $W$ is spanned by the real and imaginary parts of a K3 holomorphic two-form together with an actual Kähler class, $C_W$ is the period image of the associated twistor family [@Huy16, Chapter 6, §1; Chapter 7, §3].
The type-IV symmetric domain will appear only after removing one positive direction through a polarization.

## Cohomological decorations in families

Before specializing further, consider a locally trivial family of closed oriented real $2n$-manifolds with a fixed differentiable type.
Its torsion-free middle cohomology is a local system

\begin{align*}
\mathbb V_X&=R^nf_*\underline{\ZZ}/\mathrm{torsion}.
\end{align*}

Cup product followed by the orientation trace equips it with a nondegenerate integral pairing.
On a fibre, graded commutativity gives $(\alpha,\beta)=(-1)^n(\beta,\alpha)$; Poincaré duality gives unimodularity after quotienting torsion.
Parallel transport preserves the pairing.
For a smooth proper holomorphic family over a smooth analytic base, differentiable local triviality supplies this construction [@Huy16, Chapter 6, §2].
For more general analytic bases one uses the resulting cohomology local system in local deformation charts.

When $n$ is odd, this unimodular middle pairing is alternating.
Its rank is even, say $2g$, and it admits an integral symplectic basis $e_1,\ldots,e_g,f_1,\ldots,f_g$ with

\begin{align*}
B(e_i,e_j)&=B(f_i,f_j)=0,
\\
B(e_i,f_j)&=\delta_{ij}.
\end{align*}

For a nonzero lattice, choose a primitive vector $e_1$.
Unimodularity supplies $f_1$ with $B(e_1,f_1)=1$, and their span splits off orthogonally as a unimodular alternating plane.
Induction gives the asserted basis and even rank.
In that basis, $\operatorname{Aut}(L,B)\simeq\operatorname{Sp}_{2g}(\ZZ)$ by the defining form-preservation equations.
Thus a notation such as $O(L,B)$ for the full group of form-preserving maps denotes a symplectic group in odd middle degree.
The unimodularity hypothesis comes from Poincaré duality here; an arbitrary integral alternating lattice need not have this standard unimodular form.

Let $\mathcal F_{\mathcal C}$ denote a family problem with this cohomology local system, and fix a free lattice $S$ whose pairing has the same symmetry.
The source's lattice-decoration construction is the groupoid-valued functor

\begin{align*}
\mathcal F_{\mathcal C,S}^{\mathrm{coh}}(T)
&=\{(X/T,j):j:\underline S_T\hookrightarrow\mathbb V_X\text{ a primitive isometric embedding}\}^{\simeq}.
\end{align*}

*Primitivity* means that the cokernel is torsion-free on each fibre.
An arrow is an isomorphism of families whose induced map on cohomology intertwines the embeddings.
Pullback defines the functor on bases, and forgetting $j$ gives a natural transformation to $\mathcal F_{\mathcal C}$.
Its homotopy fibre over a specified family is the sheaf of primitive isometric embeddings into that family's local system: fixing the identification with the underlying family removes further geometric automorphisms.

This formulation separates three useful choices.
For $S=0$ there is a unique decoration, so the forgetful map is an equivalence.
If $S=L$ is the full reference cohomology lattice, a primitive embedding of equal ranks is an isomorphism, hence a *full marking*.
Its choices form an $\operatorname{Aut}(L,B)$-torsor; they are additional data, not an undecorated object.
For intermediate $S$, a partial cohomology marking need neither trivialize the whole local system nor arise from algebraic classes.

A lift through the first Chern class makes sense in degree two.
In the middle-cohomology construction this requires $n=2$; in other dimensions one may instead formulate a separate decoration of $R^2f_*\ZZ$.
Write $\operatorname{Pic}_{X/T}$ for the relative Picard sheaf.
A *Picard lift* is an additive map

\begin{align*}
\widetilde j:\underline S_T&\longrightarrow\operatorname{Pic}_{X/T},
\\
c_1\circ\widetilde j       &=j.
\end{align*}

It is a further condition and datum in general.
A cohomology class must first have the required Hodge type; global lifting in families also involves the relative Picard problem.
The Picard sheaf records relative line-bundle classes.
Requiring actual line bundles and their isomorphisms would instead use the Picard stack and retain scalar automorphisms.

For a K3 family $\pi:\mathcal X\to T$, the pairing takes the concrete form

\begin{align*}
\mathbb V\otimes\mathbb V
&\xrightarrow{\smile}R^4\pi_*\underline{\ZZ}
\xrightarrow{\operatorname{tr}}\underline{\ZZ},
\qquad\mathbb V=R^2\pi_*\underline{\ZZ}.
\end{align*}

A *full marking* is an isometry $\mu:\mathbb V\xrightarrow{\sim}\underline\Lambda_T$.
It converts the Hodge line subbundle into a holomorphic period map $t\mapsto\mu(H^{2,0}(X_t))$ to a fixed $\mathbb D_\Lambda$.
A marking at one point extends uniquely on a simply connected base; on a connected locally contractible base, global existence is equivalent to trivial monodromy [@AE25, Definitions 3.6–3.8].

::: {#prop:marking-torsor .proposition title="Forgetting a full marking"}
The sheaf $\operatorname{Isom}(R^2\pi_*\ZZ,\underline\Lambda_T)$ is an $O(\Lambda)$-torsor.
Consequently the analytic moduli problems satisfy

\begin{align*}
\mathcal F_{K3}^{\mathrm{an}}&\simeq[\mathcal F_{K3}^{\mathrm{mk}}/O(\Lambda)].
\end{align*}

The following square is homotopy Cartesian; its lower arrow classifies the cohomology local system.

\begin{center}
\input{figures/marking-torsor.tikz}
\end{center}
:::

::: {.proof title="Proof"}
Local triviality gives local markings.
Two markings differ by a unique isometry of $\Lambda$, acting by postcomposition.
This is precisely the torsor condition.
Conversely an equivariant map from such a torsor to the marked family problem supplies local marked families with compatible underlying identifications on overlaps.
Descent glues their underlying families.
These constructions are inverse, including arrows, and prove both the quotient presentation and the Cartesian square.
:::

## Torelli, chambers, and differentiable markings

The strong Torelli theorem supplies the geometric information missing from a Hodge decomposition.
If $\mathcal K_X\subset H^{1,1}(X,\RR)$ denotes the *Kähler cone*, then an integral Hodge isometry $i:H^2(Y,\ZZ)\to H^2(X,\ZZ)$ is the pullback of a unique isomorphism $X\to Y$ exactly when

\begin{align*}
i(\mathcal K_Y)&=\mathcal K_X.
\end{align*}

In particular, a K3 automorphism acting trivially on $H^2$ is the identity [@Huy16, Chapter 7; @AE25, Theorem 3.4].
Full cohomological markings therefore eliminate stabilizers.
The marked family problem is represented by a smooth nonseparated complex analytic space of dimension $20$, with a universal family and a surjective period map that is locally an isomorphism [@AE25, Theorems 3.11–3.12].

The nonseparatedness is visible in the Kähler cone.
An *algebraic root* is a class $\delta\in\operatorname{NS}(X)$ with $\delta^2=-2$.
Its reflection is

\begin{align*}
s_\delta(v)&=v+(v,\delta)\delta.
\end{align*}

These reflections generate the *Weyl group* $W_X$.
In the component of positive-square $(1,1)$ classes containing a Kähler class, the root hyperplanes cut out chambers; the Kähler cone is one chamber.
The root reflections preserve the Hodge line but need not preserve that chamber [@Huy16, Chapter 8; @AE25, Definition 3.1 and Theorem 3.4].

\begin{center}
\input{figures/kaehler-chambers.tikz}
\end{center}

The figure is a schematic real slice of the positive cone.
A wall records an algebraic root, and the labelled chambers have the same period.
For a concrete obstruction to fullness of the Hodge functor, $-1$ preserves every Hodge decomposition but sends a Kähler class to its negative, which cannot be Kähler because its pairing with the original class is negative.
Restricting to positive-orientation isometries does not remove every obstruction.
On a smooth quartic containing a line, that line gives an effective root $\delta$; its reflection preserves the orientation of positive three-planes and sends $\delta$ to $-\delta$.
A surface automorphism cannot do so, since pullback preserves effectivity and $-\delta$ has negative intersection with an ample class.

At a period $x$, let $W_x$ be generated by the roots in $\Lambda\cap x^\perp$.
The period fibre is a torsor under $\{\pm1\}\times W_x$, and the marked space has two components, interchanged by changing the sign of the marking [@AE25, Corollary 3.13].
On each component, identifying the inseparable points gives the period domain as the Hausdorff reduction [@Huy16, Chapter 7, §§2 and 5].
Thus the period map supplies local coordinates and an orbit classification, while the family problem retains the chamber information governing gluing and isomorphisms.

On isomorphism classes, Torelli and surjectivity do give an unpolarized classification:

\begin{align*}
\{\text{complex analytic K3 surfaces}\}/\simeq
&\xrightarrow{\sim}O(\Lambda)\backslash\mathbb D_\Lambda.
\end{align*}

Changing a marking does not change the orbit.
Surjectivity realizes every period, and two periods in the same integral-isometry orbit give Hodge-isometric K3 surfaces, which are isomorphic by Torelli after adjusting the isometry by a sign and Weyl element [@AE25, Theorems 3.4 and 3.12].
This is a bijection of isomorphism classes.
The larger Hodge stabilizers described above prevent it from giving the corresponding quotient-stack equivalence.

There is also a differentiable formulation.
Fix the oriented smooth K3 manifold $M$, and let $\mathcal J_{K3}(M)$ be its integrable complex structures giving K3 surfaces and the chosen orientation.
Define

\begin{align*}
\operatorname{Teich}(M)&=\mathcal J_{K3}(M)/\operatorname{Diff}_0(M),
\\
\operatorname{MCG}(M)  &=\operatorname{Diff}^+(M)/\operatorname{Diff}_0(M).
\end{align*}

An isotopy acts trivially on cohomology, so a fixed identification $H^2(M,\ZZ)\simeq\Lambda$ makes the period construction descend to $\operatorname{Teich}(M)$.
The mapping class group acts on this space and on cohomology, compatibly with periods.
A differentiable marking up to isotopy contains more information than its induced cohomology isometry unless the kernel of the mapping-class representation has been accounted for.
Accordingly, these definitions do not identify $\operatorname{MCG}(M)$ with $O(\Lambda)$ or identify the differentiably marked quotient with the cohomologically marked family problem.
The latter is the problem used in the torsor and Torelli statements above.

The differentiable quotients nevertheless give an exact classification on orbit sets:

\begin{align*}
\mathcal J_{K3}(M)/\operatorname{Diff}^+(M)
&\simeq\operatorname{Teich}(M)/\operatorname{MCG}(M)
\\
&\simeq\{\text{complex analytic K3 surfaces}\}/\simeq.
\end{align*}

The first bijection is the quotient by the normal subgroup $\operatorname{Diff}_0(M)$ followed by the quotient by its component group.
The second uses the common oriented differentiable type of K3 surfaces: an orientation-preserving diffeomorphism intertwining their complex structures is exactly a biholomorphism.
Thus the differentiable and cohomological constructions yield compatible orbit classifications without identifying their groups of markings.

Define the *algebraic complex-structure locus* and its Teichmüller quotient by

\begin{align*}
\mathcal J_{K3}^{\mathrm{alg}}(M)
&=\{J\in\mathcal J_{K3}(M):(M,J)\text{ is projective}\},
\\
\operatorname{Teich}^{\mathrm{alg}}(M)
&=\mathcal J_{K3}^{\mathrm{alg}}(M)/\operatorname{Diff}_0(M).
\end{align*}

Both loci are invariant under the indicated changes of differentiable marking.
Their orbit quotient $\operatorname{Teich}^{\mathrm{alg}}(M)/\operatorname{MCG}(M)$ classifies projective K3 surfaces up to isomorphism.
If $P:\operatorname{Teich}(M)\to\mathbb D_\Lambda$ is the period map, the projectivity criterion below identifies $\operatorname{Teich}^{\mathrm{alg}}(M)$ with $P^{-1}(\mathbb D_{\mathrm{alg}})$.
The corresponding statement on $\mathcal J_{K3}(M)$ is its pullback along the quotient map to Teichmüller space.
These are locus and orbit statements; an algebraization theorem for varying analytic families is additional to them.
The remaining comparison question is which analytic families in this projective locus come from algebraic families, and how the algebraic family functor relates to the loci just defined.
The pointwise orbit identifications do not settle that family-level question.

## Projectivity and primitive polarization

For a complex K3 surface, projectivity has equivalent formulations:

\begin{align*}
X\text{ is projective}
&\Longleftrightarrow\mathcal K_X\cap H^2(X,\ZZ)\ne\varnothing
\\
&\Longleftrightarrow\text{there exists }h\in\operatorname{NS}(X)\text{ with }h^2>0.
\end{align*}

The first equivalence is the integral Kähler criterion for projectivity; the second is the K3 projectivity criterion [@Huy16, Chapter 1, §3; Chapter 17, §1].
The positive integral class in the last condition need not itself be ample.
By the Lefschetz $(1,1)$ theorem, a marked surface of period $[\omega]$ has $\operatorname{NS}(X)=\Lambda\cap\omega^\perp$.
Consequently the pointwise projective period locus is

\begin{align*}
\mathbb D_{\mathrm{alg}}
&=\bigcup_{\substack{
h\in\Lambda
\\
h^2>0
}}\bigl(\mathbb D_\Lambda\cap\PP(h^\perp_{\CC})\bigr).
\end{align*}

\begin{center}
\input{figures/projective-locus.tikz}
\end{center}

The figure displays three of the countably many integral hyperplane sections in a schematic slice.
Each section has dimension $19$, because $h^\perp$ has signature $(2,19)$.
The complement consists of nonprojective periods.
Integrality cannot be replaced by a real condition: the real $(1,1)$ space always has a positive direction, even for a nonprojective K3.
A countable union of these proper closed hypersurfaces contains no open subset of the period domain, by the Baire theorem applied in a coordinate ball.
This is not a description of the unpolarized algebraic moduli functor as a complex manifold.
The relevant dimensions are the $20$ parameters of analytic K3 deformation and the $19$ parameters remaining when a polarization is retained [@Huy16, Chapter 6, §§1–2].

The algebraic unpolarized problem also has a precise formal dimension.
For an algebraic K3 surface $X/\CC$, define its *algebraic deformation functor* on Artinian local $\CC$-algebras $A$ with residue field $\CC$ by taking isomorphism classes of flat proper $A$-schemes $\mathcal X$ with an identification $\mathcal X\otimes_A\CC\simeq X$.
It is prorepresented by a smooth formal scheme

\begin{align*}
\operatorname{Def}^{\mathrm{alg}}(X)&\simeq\operatorname{Spf}\CC[[t_1,\ldots,t_{20}]].
\end{align*}

The tangent space is $H^1(X,T_X)$ of dimension $20$, while $H^0(X,T_X)=H^2(X,T_X)=0$ gives the absence of infinitesimal automorphisms and obstruction classes [@Huy16, Chapter 9, §5, Proposition 5.2].
This gives the source's algebraic dimension-$20$ label its formal-deformation meaning: these are infinitesimal deformations as proper schemes without a retained ample class.
The formal base, the analytic deformation space, and the pointwise projective period locus are three different objects.
Retaining an ample line bundle $L$ requires $c_1(L)$ to remain of type $(1,1)$; under the local period isomorphism this cuts a smooth hypersurface and gives a $19$-dimensional formal deformation space for the polarized problem [@Huy16, Chapter 6, §2].

The *everywhere-nonprojective family problem* is the full subfunctor

\begin{align*}
\mathcal F_{K3}^{\mathrm{nonproj}}(T)
&=\{X/T\in\mathcal F_{K3}^{\mathrm{an}}(T):
\mathcal K_{X_t}\cap H^2(X_t,\ZZ)=\varnothing\text{ for every }t\in T\}^{\simeq}.
\end{align*}

For a marked family, this is precisely the condition that its period image lie in $\mathbb D_\Lambda\setminus\mathbb D_{\mathrm{alg}}$.
It is preserved by pullback and detected locally on the base.
Its definition is a condition on every fibre, not a claim that this locus is an analytic open substack.

The same incidence description records the Picard-rank strata.
Define $\rho([\omega])=\operatorname{rank}(\Lambda\cap\omega^\perp)$ and $\mathbb D(h)=\mathbb D_\Lambda\cap\PP(h^\perp_{\CC})$.
Then

\begin{align*}
\mathbb D_{\rho=0}
&=\mathbb D_\Lambda\setminus\bigcup_{0\ne v\in\Lambda}\mathbb D(v).
\end{align*}

For a primitive nonzero $h\in\Lambda$, the periods with exactly $\operatorname{NS}(X)=\ZZ h$ form

\begin{align*}
\mathbb D(h)^{\mathrm{exact}}
&=\mathbb D(h)\setminus
\bigcup_{v\in\Lambda\setminus\QQ h}\bigl(\mathbb D(h)\cap\mathbb D(v)\bigr).
\end{align*}

These formulas follow directly from the Lefschetz $(1,1)$ identification.
Each additional integral class cuts a proper hyperplane section: when $v\notin\QQ h$, the linear forms defined by $v$ and $h$ are independent, and the period quadric in $\PP(h^\perp_{\CC})$ is not contained in the further hyperplane.
Baire's theorem therefore shows that a very general unpolarized period has $\rho=0$, while a very general degree-$2d$ polarized period has $\operatorname{NS}(X)=\ZZ h$ and $\rho=1$.
Here very general means outside the stated countable union of proper analytic subvarieties.
For a rank-one Picard lattice $\ZZ h$, projectivity is equivalent to $h^2>0$ by the projectivity criterion; rank one alone is insufficient.
These strata also specify the generic setting for the rational-curve construction below.

Choose now a primitive ample class $h$ of square $2d$, with $d$ a positive integer.
Its *primitive cohomology* is $T_{2d}=h^\perp$.
The Hodge index theorem makes the $(1,1)$ part of $T_{2d,\RR}$ negative definite, so the cup product is a polarization on this Hodge structure, with Hodge numbers $(1,19,1)$ and signature $(2,19)$.
Its lattice is

\begin{align*}
T_{2d}&\simeq U^{\oplus2}\oplus E_8(-1)^{\oplus2}\oplus\langle-2d\rangle.
\end{align*}

To see the model, take $h=e+df$ in one hyperbolic plane; the orthogonal vector $e-df$ has square $-2d$.
Primitive vectors of a fixed positive square in $\Lambda$ lie in one isometry orbit [@Huy16, Chapter 14, Corollary 1.10].

::: {#prop:primitive-gluing .proposition title="The integral gluing index"}
There is an orthogonal rational decomposition $\Lambda_{\QQ}=\QQ h\oplus T_{2d,\QQ}$, but

\begin{align*}
[\Lambda:\ZZ h\oplus T_{2d}]&=2d.
\end{align*}

In particular, the displayed rational splitting is not an integral splitting.
:::

::: {.proof title="Proof"}
Unimodularity identifies $\Lambda$ with its integral dual.
Since $h$ is primitive, the homomorphism $x\mapsto(x,h)$ has image $\ZZ$ and kernel $h^\perp$.
The inverse image of $2d\ZZ$ is $\ZZ h+h^\perp$: if $(x,h)=2dk$, then $x-kh\in h^\perp$.
The quotient is therefore $\ZZ/(2d)$.
Orthogonality and $h^2\ne0$ give the rational direct sum.
:::

## Polarized moduli and its arithmetic period space

The *smooth degree-$2d$ functor* assigns to a base $T$ the groupoid of smooth proper K3 families together with a relative Picard class $\lambda\in\operatorname{Pic}_{X/T}(T)$ that is fibrewise primitive, ample, and of square $2d$.
An arrow is an isomorphism of families pulling the target class back to the source class [@Huy16, Chapter 5, §1].
Choosing a relative class avoids the extra $\mathbb G_m$ stabilizers of a chosen line bundle with chosen isomorphisms; the class can be represented locally on the base, although a global representative is additional data.

Forgetting the class gives

\begin{align*}
\coprod_{d>0}\mathcal F_{2d}^{\mathrm{sm}}&\longrightarrow\mathcal F_{K3}.
\end{align*}

Its image on complex points is exactly the projective locus.
Indeed, every projective K3 has an ample integral class; dividing it by its maximal integral factor gives a primitive ample class, because a line bundle with an ample positive power is ample.
The homotopy fibre over a specified surface with a fixed identification is its set of primitive ample classes.
Without that identification, $\operatorname{Aut}(X)$ acts on these choices.
A union of polarized moduli problems therefore retains more information than the unpolarized problem.

Fix a component $\mathbb D_h^+$ of $\mathbb D_\Lambda\cap\PP(h^\perp_{\CC})$, and define

\begin{align*}
\mathbb D_h^\circ
&=\mathbb D_h^+\setminus\bigcup_{\substack{
\delta\in h^\perp
\\
\delta^2=-2
}}\delta^\perp,
\\
\Gamma_h
&=\{g\in O(\Lambda):g(h)=h,\ g(\mathbb D_h^+)=\mathbb D_h^+\}.
\end{align*}

Polarized Torelli and period surjectivity give the analytic stack presentation

\begin{align*}
\mathcal F_{2d}^{\mathrm{sm,an}}&\simeq[\mathbb D_h^\circ/\Gamma_h].
\end{align*}

The underlying coarse period description is [@Huy16, Chapter 6, Theorem 3.4 and Remark 3.7]; the stack statement follows by descending the marked polarized universal family and applying strong Torelli to its stabilizers.
If a Hodge isometry fixes an ample class, it carries the Kähler chamber containing that class to itself, hence is geometric.
The restriction of $\Gamma_h$ to $h^\perp$ is the component-preserving discriminant kernel, rather than an arbitrary full orthogonal group: fixing $h$ requires preservation of the integral gluing in the preceding proposition [@Huy16, Chapter 6, §3; Chapter 14].

The removal of roots has a direct geometric explanation.
For an integral $(1,1)$ class $\delta$ with square $-2$, K3 Riemann–Roch gives $\chi(\OO_X(\delta))=1$.
Serre duality then gives $h^0(\delta)+h^0(-\delta)\ge1$, so one sign is effective.
An ample class cannot have zero intersection with a nonzero effective divisor.
Conversely the polarized period theorem supplies a marked ample-polarized surface for every point off these root hyperplanes.

Allowing a big and nef class permits contraction of the orthogonal rational curves to rational double points.
The resulting ample-polarized ADE models have coarse moduli space

\begin{align*}
F_{2d}&=\Gamma_h\backslash\mathbb D_h^+.
\end{align*}

This full coarse quotient must not be substituted for the smooth ample locus, nor does its arithmetic quotient stack equal the ADE moduli stack at the root hyperplanes.
At a period $x$, root reflections give a Weyl subgroup $W_x(h^\perp)$ of the arithmetic stabilizer $\Gamma_x$; the ADE surface has stabilizer $\Gamma_x/W_x(h^\perp)$ [@AE23b, Theorem 2.11 and Remark 2.12].
The distinction is precisely relevant when discussing a universal family or a stable-pair compactification.

## Lattice polarizations

The general decoration functor has an algebraic specialization.
Fix a primitive embedding $J:S\hookrightarrow\Lambda$ of a nondegenerate hyperbolic lattice of rank $r$ and signature $(1,r-1)$.
A *Picard lattice decoration* is a primitive embedding $j:S\hookrightarrow\operatorname{NS}(X)$.
A compatible full marking satisfies $\mu\circ j=J$.
The period lies in

\begin{align*}
\mathbb D_{S^\perp}&=\{[\omega]\in\PP(S^\perp_{\CC}):(\omega,\omega)=0,\ (\omega,\bar\omega)>0\}.
\end{align*}

Its lattice has signature $(2,20-r)$, and the same quadric calculation gives dimension $20-r$.
The embedding $J$, not merely the abstract isometry type of $S$, is part of this moduli specification.

Positivity needs its own datum.
Following the corrected formulation in [@AE25, Definitions 4.1–4.4], fix a positive vector $h\in S_{\RR}$ lying in no proper rational subspace.
Require $j(h)$ to be a Kähler class for the polarized problem, or to be big and nef for the quasipolarized problem.
Such an $h$ is called *very irrational*.
It fixes the relevant positive cone and chamber behavior even where the Picard rank jumps.
The formulation that merely asks for some vector of a prescribed Weyl chamber of $S$ to become big and nef defines a different problem at some special periods [@AE25, Remark 4.3].
With the stated datum, the marked quasipolarized moduli space is smooth, possibly nonseparated, of dimension $20-r$, with an étale period map [@AE25, Theorem 4.7].

For $S=\langle2d\rangle$ this recovers a degree-$2d$ polarization or quasipolarization.
Its orthogonal $T_{2d}$ is the period lattice; it is not the algebraic lattice being embedded into $\operatorname{NS}(X)$.
Nor can $S=\Lambda$ be used in this Picard specialization: $\Lambda$ has rank $22$ and three positive directions, whereas $\operatorname{NS}(X)$ has rank at most $20$.
The valid full-lattice construction is the cohomological marking functor above, with its torsor of choices and subsequent descent.

## Group actions and eigenspace periods

A second decoration is an actual group action $a:G\to\operatorname{Aut}(X)$.
Since pullback reverses composition, fix the left cohomological representation

\begin{align*}
\rho_a(g)&=(a(g^{-1}))^*.
\end{align*}

The line $H^{2,0}(X)$ is stable, giving a character $\chi_a:G\to\CC^*$.
The subgroup acting symplectically is its kernel, and hence

\begin{align*}
1\longrightarrow G_{\mathrm{symp}}
&\longrightarrow G\xrightarrow{\chi_a}\chi_a(G)\longrightarrow1.
\end{align*}

If the image is finite, it is $\mu_m$ for its order $m$: every element is an $m$th root of unity and there are exactly $m$ such roots.
In particular this applies to finite $G$.
A *nonsymplectic action* has nontrivial character; a *purely nonsymplectic cyclic action* has faithful character.
Inverting pullback inverts the usual character without changing its kernel or faithfulness [@Huy16, Chapter 15, §1].

For a prescribed character $\chi$, the family functor has objects $(X/T,a)$ with an action over $T$ inducing $\chi$ on every Hodge line; arrows intertwine the labelled $G$-actions.
A character is a constraint on this geometric action, not a replacement for it.
To prescribe an integral representation $\rho:G\to O(\Lambda)$, add a full marking and require

\begin{align*}
\mu\rho_a(g)\mu^{-1}&=\rho(g)\qquad(g\in G).
\end{align*}

The period lies in the projectivized $\chi$-eigenspace, intersected with $\mathbb D_\Lambda$.
Markings satisfying this same labelled representation differ by the centralizer of $\rho(G)$ in $O(\Lambda)$; if the group itself is allowed to be relabelled, that is a different equivalence relation.
Thus the prescribed-action functor, its representation constraint, and its period image are three distinct objects.

::: {#prop:involution-lattice .proposition title="The lattice of a nonsymplectic involution"}
Let $\iota$ be a nonsymplectic involution on a K3 surface.
Its invariant lattice $S=H^2(X,\ZZ)^\iota$ is primitive, lies in $\operatorname{NS}(X)$, and has signature $(1,r-1)$, where $r=\operatorname{rank}S$.
The surface is projective and its period lies in $\mathbb D_{S^\perp}$.
:::

::: {.proof title="Proof"}
The involution acts as $-1$ on $H^{2,0}$.
For an invariant integral class $s$,

\begin{align*}
(s,\omega)&=(\iota s,\iota\omega)=-(s,\omega),
\end{align*}

so $s$ is orthogonal to the Hodge line and, being real, also to its conjugate.
The Lefschetz $(1,1)$ theorem gives $s\in\operatorname{NS}(X)$.
If a nonzero integer multiple of an integral class is invariant, torsion-freeness shows the class itself is invariant; this proves primitivity.
The two rational eigenspaces are orthogonal and nondegenerate because the involution is an isometry and the total pairing is nondegenerate.
Averaging a Kähler class with its pullback gives an invariant Kähler class.
The invariant real subspace therefore has a positive direction; inside the $(1,19)$ real $(1,1)$ space, it has signature $(1,r-1)$.
Rational positive vectors are dense in its nonempty positive cone.
Scaling one gives a positive integral $(1,1)$ class, so the projectivity criterion applies.
Finally $S\perp H^{2,0}$ gives the asserted period condition.
:::

Polarization classes, Picard lattice embeddings, and group actions thus give related but different refinements of a family problem.
They constrain its period image and its automorphisms.
To pass from such a moduli problem to stable pairs, one needs an additional geometric construction in the universal family: a divisor chosen compatibly with those data.

# Canonical divisors and compactifications

The period construction associates linear data to a family of varieties.
A geometric compactification requires an additional choice: which objects should occur when the original family degenerates?
For varieties with trivial canonical class, a distinguished effective divisor supplies a natural way to ask this question.
One first constructs the relative divisor problem over the moduli stack, then imposes the stable-pair conditions, and finally takes the closure of a canonically selected family of pairs.
The relative construction makes sense before specializing to K3 surfaces.

## Relative divisors over a general moduli stack

Let $\mathcal C$ be a class of varieties, let $\mathcal M_{\mathcal C}$ denote its stack of families, and suppose that its universal family is

\begin{align*}
\pi:\mathcal E_{\mathcal C}&\longrightarrow\mathcal M_{\mathcal C}.
\end{align*}

For a generalized point $u:T\to\mathcal M_{\mathcal C}$, write $X_u=T\times_{\mathcal M_{\mathcal C}}\mathcal E_{\mathcal C}$.
Assume the families under consideration are flat, proper, and of finite presentation.
All relative constructions below are made over the stack, so that they retain automorphisms and pullback identifications.

First consider the unrestricted *relative Cartier-divisor functor* $\operatorname{CDiv}_{\pi}$.
For $u:T\to\mathcal M_{\mathcal C}$, its objects are relative Cartier divisors on $X_u$, with no effectivity requirement.
Here a relative Cartier divisor is locally on $X_u$ a difference of effective Cartier divisors flat over $T$; local presentations are identified when they define the same Cartier divisor.
Equivalently, one takes the group completion of the sheaf of relative effective Cartier divisors on $X_u$ and then its global sections.
This local definition retains Cartier divisors that need not have a chosen global presentation as a difference.
Over a field it is the usual group of Cartier divisors, described locally by units in the *total quotient sheaf* modulo regular units [@stacks-02AQ, Definition 111.49.1(6)–(7)].
Indeed, a unit in that sheaf has, locally on a scheme chart, a presentation $f=a/b$ with both $a$ and $b$ nonzerodivisors.
It defines the difference $V(a)-V(b)$ of effective Cartier divisors, and changing $f$ by a regular unit does not change the Cartier divisor.
Conversely such a local difference defines the unit $a/b$ modulo regular units.
Every scheme over a field is flat, so the relative flatness requirement imposes no additional restriction on these effective divisors.
Sheafifying these mutually inverse local constructions gives the asserted identification without requiring a global difference presentation.
Pullback acts on the local differences and respects their equalities, by the base-change property proved below, so these assignments form a relative functor over the family stack.
Arrows in its total category are isomorphisms of families preserving the divisor.

::: {.definition #def:relative-cartier-divisor-problem title="The relative effective Cartier-divisor problem"}

The relative functor $\operatorname{CDiv}^{+}_{\pi}$ assigns to $u:T\to\mathcal M_{\mathcal C}$ the effective Cartier divisors $D\subset X_u$ that are flat over $T$.
An arrow over $T'\to T$ is the corresponding pullback identification.
Its total category therefore has objects $(X\to T,D)$, with the isomorphisms of families that preserve the divisor. [@stacks-056P]

:::

The flatness condition ensures that arbitrary base change preserves the Cartier property.
Locally, if $D$ is cut out by a nonzerodivisor $a\in B$ over a ring $A$, the relevant sequence is

\begin{align*}
0&\longrightarrow B\xrightarrow{\ a\ }B\longrightarrow B/aB\longrightarrow0.
\end{align*}

Since $B/aB$ is $A$-flat, tensoring with an $A$-algebra preserves injectivity on the left.
Thus the pullback equation is still a nonzerodivisor.
Effective Cartier divisors and their defining invertible ideal sheaves descend, so this construction is compatible with the descent already present in $\mathcal M_{\mathcal C}$.

Let $\mathcal{P}\!ic_{\pi}$ be the *relative Picard stack*: its fiber at $u$ is the groupoid of invertible sheaves on $X_u$.
Every Cartier divisor determines an invertible sheaf, giving a morphism

\begin{align*}
\operatorname{CDiv}_{\pi}&\longrightarrow\mathcal{P}\!ic_{\pi},
\qquad D\longmapsto\OO_{X_u}(D).
\end{align*}

For an effective divisor, this line bundle also has its canonical regular section, whose zero scheme is the divisor.
For a general Cartier divisor, the distinguished section is meromorphic.
Explicitly, choose local Cartier equations $f_i$ on scheme charts $U_i$, with $f_i/f_j$ a regular unit on every overlap.
The invertible submodules $f_i^{-1}\OO_{U_i}$ of the total quotient sheaf agree on overlaps and glue to $\OO_{X_u}(D)$.
The meromorphic section $1$ has coefficient $f_i$ in the local frame $f_i^{-1}$.
When $D$ is effective, $f_i$ is a regular nonzerodivisor, so this section is regular and its zero scheme is exactly $D$.
Multiplying equations gives the tensor-product rule for addition of divisors; pulling back the equations gives compatibility with every allowed base change.
This also recovers the invertible-ideal-sheaf construction and its canonical section [@stacks-0C4S, Definition 31.15.1 and Lemmas 31.15.4–5 and 31.15.10].
Thus $\operatorname{CDiv}^{+}_{\pi}$ is an effective subproblem of $\operatorname{CDiv}_{\pi}$; selecting effective and ample divisors is a subsequent restriction.

The *relative Picard sheaf* $\operatorname{Pic}_{\pi}$ is obtained by fppf sheafifying the presheaf of isomorphism classes.
In particular, line bundles pulled back from the base become trivial in this sheaf.
A section of the relative Picard sheaf need not be represented by a global line bundle without further descent information.
The stack and the sheaf should therefore be distinguished when formulating a canonical construction. [@stacks-0B9K] [@stacks-0DMD]

Write $\mathcal{P}\!ic^{\mathrm{amp}}_{\pi}$ for the full substack of relatively ample invertible sheaves, and write $\operatorname{CDiv}^{+,\mathrm{amp}}_{\pi}$ for its inverse image under $D\mapsto\OO(D)$.
A section of this latter problem chooses an effective ample divisor on every family, compatibly with isomorphisms and base change.
Such a section carries more information than a polarization class: it chooses a member of the corresponding linear system.

The categorical formulation is the same as for the universal family itself.
Over an object $(T,u)$ of the category of elements of $\mathcal M_{\mathcal C}$, place the relative divisor functor of $X_u/T$; its Grothendieck construction is the stack of pairs $(X\to T,D)$.
A section over an open substack $U\subset\mathcal M_{\mathcal C}$ is consequently a functorial rule $X\mapsto D_X$ on that open subproblem.
A rule on geometric isomorphism classes alone does not provide this family-level datum.

## The general KSBA divisor subfunctor

The ordinary divisor-to-line-bundle map must be modified when the stability condition concerns $K_X+\epsilon D$.
Fix a rational number

\begin{align*}
\epsilon&=p/q,\qquad p,q\in\ZZ_{>0},\qquad\gcd(p,q)=1.
\end{align*}

Restrict to the part of the family problem on which relative log canonical sheaves are defined and satisfy the required base-change conditions.
Concretely, assume the geometric fibers are reduced, equidimensional, $S_2$, and have only ordinary double crossings in codimension one; the relative dualizing sheaf is rank-one reflexive; the divisor avoids the generic points of the nonnormal locus; and the relevant reflexive log powers satisfy the Kollár base-change condition.
Choose a positive integer $m$ divisible by $q$ for which $m(K_{X/T}+\epsilon D)$ is Cartier and its associated invertible sheaf commutes with arbitrary base change on the family under consideration.
These are hypotheses of the relative construction, not consequences of checking only the closed fibers.
In particular, for the positive integers $r$ clearing the prescribed coefficient denominators, require the relative reflexive log sheaves to be flat over the base and the natural comparison under every base change $g:T'\to T$ to be an isomorphism:

\begin{align*}
g_X^*\bigl(\omega_{X/T}^{[r]}\otimes\OO_X(r\epsilon D)\bigr)
&\simeq\omega_{X_{T'}/T'}^{[r]}\otimes\OO_{X_{T'}}(r\epsilon D_{T'}).
\end{align*}

Here $g_X:X_{T'}\to X$ is the induced map.
We work in the fixed-index admissible subproblem where these conditions hold and one such power, indexed by $m$, is invertible.
Any additional family conditions in the chosen stable-pair moduli functor remain part of the admissible subproblem.

For a Cartier divisor $D$, define the *log canonical line bundle* by

\begin{align*}
\mathcal L_{\epsilon,m}(D)&=
\omega_{X/T}^{[m]}\otimes\OO_X(m\epsilon D),
\end{align*}

where $\omega^{[m]}=(\omega^{\otimes m})^{**}$.
The choice of $m$ makes $m\epsilon=mp/q$ integral and the displayed sheaf invertible.
Under the stated base-change hypothesis it defines a morphism to $\mathcal{P}\!ic_{\pi}$.
If $qK_{X/T}$ is already Cartier with the required compatibility, one may take $m=q$ and obtain the shorter formula $\omega_{X/T}^{[q]}\otimes\OO_X(pD)$.
That shorter expression is not justified by the denominator of $\epsilon$ alone.

::: {.definition #def:ksba-divisor-subfunctor title="The KSBA divisor subfunctor"}

Let $\mathcal D^{\mathrm{slc}}_{\epsilon,m}\subset\operatorname{CDiv}^{+}_{\pi}$ be the subfunctor consisting of the admissible families just described for which every geometric fiber $(X_t,\epsilon D_t)$ is semi-log-canonical.
Define $\mathcal D^{\mathrm{KSBA}}_{\epsilon,m}$ by requiring, in addition, that $\mathcal L_{\epsilon,m}(D)$ be relatively ample.
Thus its geometric objects are *stable pairs*: the log canonical divisor is $\QQ$-Cartier and ample, and the pair is semi-log-canonical. [@AE23b, Section 6B]

:::

For a demi-normal fiber, the *semi-log-canonical* condition can be expressed on its normalization $\nu:X^{\nu}\to X$.
If $B^{\nu}$ is the conductor divisor and $D^{\nu}$ is the pullback of $D$, the normalization pair $(X^{\nu},B^{\nu}+\epsilon D^{\nu})$ must be log canonical, and $K_X+\epsilon D$ must be $\QQ$-Cartier.
The condition controls the singularities; it is logically separate from ampleness.

The definition gives the Cartesian square represented below.
Its right-hand upper vertex already includes the semi-log-canonical and family-admissibility conditions.

\begin{center}
\input{figures/ksba-divisors.tikz}
\end{center}

In formulas, the square asserts

\begin{align*}
\mathcal D^{\mathrm{KSBA}}_{\epsilon,m}&=
\mathcal D^{\mathrm{slc}}_{\epsilon,m}
\times_{\mathcal{P}\!ic_{\pi}}
\mathcal{P}\!ic^{\mathrm{amp}}_{\pi}.
\end{align*}

Both vertical maps in the square are $\mathcal L_{\epsilon,m}$.
Replacing the upper-right vertex by all effective Cartier divisors would retain a commutative square, but it would lose this Cartesian description: the inverse image of the ample Picard locus does not impose semi-log-canonicity.
The same construction may be expressed using the Picard sheaf when one only needs the line-bundle class and relative ampleness; the stack formulation records the actual invertible sheaf and its isomorphisms.

Replacing $m$ by a sufficiently divisible multiple does not change the stability condition.
The corresponding log canonical line bundle is a positive tensor power of $\mathcal L_{\epsilon,m}(D)$, and an invertible sheaf is relatively ample if and only if a positive tensor power is.
If the intended divisor problem also requires $D$ itself to be ample, intersect these subfunctors with $\operatorname{CDiv}^{+,\mathrm{amp}}_{\pi}$.
For a general variety, ampleness of $D$ and ampleness of $K_X+\epsilon D$ are different requirements.
For a K3 surface, the triviality of $K_X$ relates them directly.

A canonical section of this stable-pair problem over an open substack $U$ produces a morphism from $U$ to the relevant stable-pair moduli stack.
Taking its closure is a candidate geometric compactification.
This formal description does not itself prove boundedness, properness, or projectivity for an arbitrary class $\mathcal C$; those properties require an applicable stable-pair moduli theorem.
The K3 construction below supplies such a theorem in a fixed numerical problem.

## The fixed-degree K3 problem

Fix $d\in\ZZ_{>0}$.
Let $\mathcal F_{2d}^{\mathrm{sm}}$ denote smooth K3 surfaces with a primitive ample polarization of square $2d$, and let $\mathcal F_{2d}$ denote the corresponding stack of ample-polarized K3 surfaces with at worst ADE singularities.
Let $\mathcal F_{2d}^{q}$ denote the smooth quasipolarized version, with primitive big and nef polarization.
We use roman $F$ for their coarse spaces.

The smooth quasipolarized surface and its ADE contraction have the same period, but their family problems differ: the former is nonseparated, while the latter is separated.
The preceding section identifies the coarse ADE space with $F_{2d}=\Gamma_h\backslash\mathbb D_h^+$ and its smooth ample locus with the complement of the root hyperplanes.
Here the universal family and divisor constructions are made over the actual moduli stacks; the final arithmetic comparison will concern coarse spaces [@AE25, Section 2; @AE23b, Theorem 2.11 and Remark 2.12].

### Canonical polarizing divisors

Fix an integer $N\in\ZZ_{>0}$.
For a polarized surface $(X,L)$, a divisor $R\in|NL|$ has square $2dN^2$.
Over smooth quasipolarized moduli, the relative linear system has fibers $|NL|$.
For a smooth K3 with $L$ big and nef, vanishing and Riemann--Roch give

\begin{align*}
h^0(X,NL)&=dN^2+2,
\qquad |NL|\simeq\PP^{dN^2+1}.
\end{align*}

The relative pushforward is locally free with this rank.
Although a universal polarization may be defined only up to tensoring by a line bundle from the base, the associated projectivized linear system is unaffected by that ambiguity. [@AE23b, Section 6A]

::: {.definition #def:canonical-polarizing-divisor title="A canonical polarizing divisor"}

A *canonical choice of polarizing divisor* is a rational section of the relative linear system of $NL$.
Its domain is a dense open substack $U$ of the relevant K3 moduli problem, and its value is a divisor $R_X\in|NL|$, compatible with isomorphisms and base change. [@AE23b, Definition 6.1]

:::

The word "rational" is necessary: regular extension across special surfaces has not yet been proved.
Canonicity also requires automorphism invariance.
If an automorphism of $(X,L)$ changes the chosen divisor, the rule cannot define a section over the moduli stack.

Over the common smooth ample open $U$, write $\mathcal P_{N,2d}|_U$ for this relative linear system and $s_R$ for its chosen section.
The left-hand universal family contains the chosen divisors; the right-hand relative linear system parametrizes their choices.

\begin{center}
\input{figures/canonical-divisor.tikz}
\end{center}

For a smooth K3 surface and an effective ample divisor $R$, one has

\begin{align*}
K_X+\epsilon R&\sim_{\QQ}\epsilon R.
\end{align*}

Thus log ampleness follows from ampleness of $R$.
For any fixed pair, a sufficiently small positive coefficient gives the required singularity bound.
In the bounded-degree K3 moduli problem, one uses a single rational coefficient $0<\epsilon\leq\epsilon_0(2dN^2)$ valid for the moduli construction, rather than choosing unrelated coefficients on different fibers.
The resulting stable K-trivial pairs have Gorenstein surface $X$ with $\omega_X\simeq\OO_X$, an effective ample Cartier divisor $R$ of fixed square, and semi-log-canonical pair $(X,\epsilon R)$.
The family definition includes the relative Cartier and relative dualizing-sheaf conditions. [@AE23b, Definitions 6.4--6.6]

## The rational-curve divisor

The rational curves in the polarization class provide a canonical generic divisor.
On a suitable dense open $U\subset\mathcal F_{2d}^{q}$, all rational curves in $|L|$ are irreducible and nodal, and there are finitely many of them.
Define

\begin{align*}
R_X^{\mathrm{rc}}&=
\sum_{G\in|L|,\ G\ \mathrm{rational}}G.
\end{align*}

Every automorphism of $(X,L)$ permutes this finite set of curves, hence fixes its sum.
The generic count and its behavior in families give a canonical choice of divisor in a fixed multiple of $L$. [@AE23b, Theorem 10.2 and Definition 10.3]

Here "rational" refers to geometric genus.
By adjunction, any integral member of $|L|$ has arithmetic genus

\begin{align*}
p_a(G)&=1+\frac{L^2}{2}=d+1.
\end{align*}

Consequently a nodal rational member has $d+1$ nodes.
Rationality does not mean that the curve is a smooth $\PP^1$ embedded with self-intersection $2d$.

### The primitive curve-counting formula

::: {.theorem #thm:primitive-rational-curve-count title="The primitive rational-curve count"}

For the degree convention $L^2=2d$, the number $n_d$ of rational curves on the generic locus is

\begin{align*}
n_d           &=[q^d]\,\Delta(q)^{-1},
\\
\Delta(q)^{-1}&=q^{-1}\prod_{k\geq1}(1-q^k)^{-24}
=\eta(\tau)^{-24},\qquad q=e^{2\pi i\tau}.
\end{align*}

In particular,

\begin{align*}
\Delta(q)^{-1}   &=q^{-1}+24+324q+3200q^2+\cdots,
\\
R_X^{\mathrm{rc}}&\in|n_dL|,
\qquad n_1=324,\qquad n_2=3200.
\end{align*}

[@BL00, Theorem 1.1, pp. 371--372; @AE23b, Theorem 10.2]

:::

The indexing agrees directly with the published convention

\begin{align*}
F_g(q)&=\sum_{n\geq0}N_g(n)q^{g+n-1}.
\end{align*}

For genus zero and square $2d$, the relation $d=g+n-1$ gives $n=d+1$, so $F_0=\Delta^{-1}$ and $n_d=[q^d]F_0$.
The terms $q^{-1}$ and $24$ correspond to square $-2$ and square $0$ in the extended series; they are not the count for an ample degree-two polarization.
The formula here concerns primitive classes.
No statement about arbitrary imprimitive multiple-cover invariants is required. [@BL00, Theorem 1.1, pp. 371--372]

### Specialization and reduced virtual multiplicities

The generic sum must be modified on special surfaces.
Curves can merge, split into several components, or acquire component multiplicities.
Let $\overline{\mathcal M}_{0,0}(X,L)$ be the proper Deligne--Mumford stack of stable maps $f:T\to X$ from connected nodal curves of arithmetic genus zero with $f_*[T]=c_1(L)$.
Such a domain is a tree of rational components.
Its image is an effective cycle whose components are rational; that cycle need not be irreducible or reduced.

The ordinary expected dimension is

\begin{align*}
\operatorname{vdim}\overline{\mathcal M}_{0,0}(X,L)
&=(\dim X-3)(1-0)+c_1(T_X)\cdot L=-1.
\end{align*}

It therefore cannot give the nonzero degree required by the curve count.
The reduced obstruction theory removes the one-dimensional obstruction associated with the K3 holomorphic two-form and provides a virtual class of dimension zero.
The construction is applied within the polarized deformation problem, where the class remains algebraic. [@AE23b, Section 10A]

::: {.lemma #lem:stable-map-image-rigidity title="Rigidity of the image cycle"}

The image cycle of a genus-zero stable map to a fixed smooth K3 surface is constant on each connected component of the stable-map space. [@AE23b, Lemma 10.5]

:::

::: {.proof title="Proof"}

If the image cycle moved, some irreducible rational component would sweep out the surface.
After restricting to a curve in the parameter space and normalizing the relevant family, this would yield a generically finite dominant map from a ruled surface to the K3 surface.
In characteristic zero, the pullback of the nonzero holomorphic two-form would be nonzero.
A ruled surface has no such form: locally over its base, a two-form would require a holomorphic one-form along the $\PP^1$ fibers, which does not exist.
This contradiction shows that the image cycle cannot move.
The same argument applies after passing to a local parameter space for stable maps, so the cycle is constant on connected components.

:::

For an effective rational cycle $G\in|L|$, let $\mathcal M_G(X)$ denote the union of connected components having image cycle $G$.
Define

\begin{align*}
n_G&=\deg_{\mathcal M_G(X)}
[\overline{\mathcal M}_{0,0}(X,L)]^{\mathrm{vir,red}}.
\end{align*}

The degree is a priori rational because it is taken on a stack.
The following result identifies it with the required specialization multiplicity.

::: {.theorem #thm:rational-curve-divisor-specialization title="The rational-curve divisor on special fibers"}

For a smooth primitively quasipolarized K3 surface $(X,L)$, the canonical rational-curve divisor extends by

\begin{align*}
R_X^{\mathrm{rc}}&=\sum_G n_GG,
\\
n_G              &\in\ZZ_{\geq0},
\qquad \sum_Gn_G=n_d,
\qquad R_X^{\mathrm{rc}}\in|n_dL|.
\end{align*}

The sum is over rational image cycles in $|L|$.
On the generic locus these cycles are irreducible and nodal and their weights equal one.
Some possible cycles on a special surface can have weight zero. [@AE23b, Definition 10.6, Proposition 10.7, and Remark 10.8]

:::

The comparison uses a polarized one-parameter deformation to a generic surface and the relative reduced obstruction theory.
Rigidity makes the decomposition according to image cycles meaningful; the relative virtual class identifies the special contribution with the total contributions of the generic curves specializing to it.
Nonnegative integrality here is part of the theorem, rather than a general property of virtual degrees.

Three objects must therefore be kept separate: a stable map, its image cycle, and the reduced virtual contribution of the components with that image.
Replacing the weighted divisor by the reduced union of all rational components visible on a special K3 would generally change its class and would not describe the specialization of the generic divisor.

## Recognizability and Kulikov degenerations

Extension over smooth quasipolarized surfaces does not yet control all boundary degenerations.
A *Kulikov model* $\mathcal X\to(C,0)$ has smooth total space, trivial relative canonical class, and reduced normal-crossings central fiber with Kähler components.
*Type I* has a smooth central K3; *Type II* has double curves but no triple points; *Type III* has triple points.
Such models provide an auxiliary setting for analyzing a degeneration before taking its stable-pair model. [@AE23b, Definition 3.1 and Theorem 3.2]

The definition below also applies to a lattice-polarized moduli problem, with the ambient lattice embedding and positivity datum fixed as in the preceding sections.
Let $U$ be the domain of a canonical generic divisor $R$.

::: {.definition #def:recognizable-divisor title="Recognizability"}

The divisor choice $R$ is *recognizable* if, for every quasipolarized Kulikov central fiber $X_0$ of Type I, II, or III in the specified moduli problem, there is a divisor $R_0\subset X_0$ such that every compatible quasipolarized Kulikov smoothing $\mathcal X\to(C,0)$ with punctured base mapping to $U$ satisfies

\begin{align*}
\lim_{t\to0}R_{X_t}&\in\operatorname{Aut}^{0}(X_0)\cdot R_0,
\end{align*}

where the limit is the flat limit on that model. [@AE23b, Definition 6.2]

:::

The quantifiers distinguish recognizability from the existence of a limit along one chosen degeneration.
For each fixed central fiber, one orbit of divisors must work for every allowed smoothing.
The connected automorphism group remains part of the condition.
Recognizability is therefore a statement about the dependence of the limit on the central fiber and its prescribed polarization data.

Type I recognizability already extends the rational section to the smooth quasipolarized moduli problem.
One tests it on curves through a missing point and uses uniqueness of the limiting divisor together with normality to extend the section.
Types II and III supply the additional control required at degenerate central fibers. [@AE23b, Proposition 6.3]

### Limiting rational cycles

A flat limit of a generic irreducible rational curve is described by stable maps, rather than assumed to remain irreducible.
Begin with a Kulikov family and a flat family of irreducible rational curves on its punctured fibers.
Suppose the central image cycle contains no singular strata.
After the finite base change and resolution required by the degeneration construction, the central cycle has the form

\begin{align*}
G_0&=f_*[T],\qquad f:T\longrightarrow X_0,
\end{align*}

where $T$ is a tree of rational curves and $f$ is a *predeformable stable map*.
At a node mapping to a double curve, the branches lying on opposite components have equal contact orders.
The definition also excludes components contracted into the double locus.
These hypotheses are part of the limiting-map statement; it does not assert that every rational cycle on an arbitrary normal-crossings surface occurs in this way. [@AE23b, Lemma 10.12 and Definition 10.13]

For a family of these maps on a fixed Kulikov surface with fixed combinatorial type, the image cycle is constant.
This is the degeneration counterpart of image rigidity on a smooth K3.
The argument accounts for the normal-crossings geometry and matching contacts; it is the main geometric input to the following theorem. [@AE23b, Lemma 10.14]

::: {.theorem #thm:rational-curve-recognizability title="Recognizability of the rational-curve divisor"}

For every $d>0$, the canonical rational-curve divisor on the degree-$2d$ K3 moduli problem is recognizable. [@AE23b, Theorem 10.11]

:::

The proof passes to models where individual generic rational curves can be followed, describes their limits by the predeformable maps above, and applies rigidity of their image cycles.
Together with the comparison of models in the recognizability criterion, this proves the smoothing-independence required by the definition.
This theorem supplies the missing boundary statement; it is stronger than constancy of the total reduced curve count.

## The stable-pair closure and its period description

A canonical divisor $R\in|NL|$ on an open $U$ gives a morphism to the bounded stable-pair problem with degree $e=2dN^2$ and the fixed small coefficient $\epsilon$.
Let $\mathcal P_{N,2d}$ denote the stack of pairs $(X,R)$ with $X$ an ample-polarized ADE K3 and $R\in|NL|$.
Let $\overline{\mathcal P}_{N,2d}$ denote its closure in the corresponding stable K-trivial pair stack.
Define

\begin{align*}
\overline{\mathcal F}_{2d}^{\,R}&=
\overline{\operatorname{im}(U\longrightarrow\mathcal P_{N,2d})}
\ \subset\ \overline{\mathcal P}_{N,2d}.
\end{align*}

The section must be defined on an open avoiding the nonseparated ambiguity of the smooth quasipolarized problem.
Equivalently, one uses its corresponding open in the ADE stack.
The resulting closure is a stack; write $\overline F_{2d}^{\,R}$ for its coarse space. [@AE23b, Definitions 6.8--6.11 and Remark 6.10]

::: {.theorem #thm:ksba-compactification-k3 title="The canonical stable-pair compactification"}

If $R$ is recognizable, $\overline{\mathcal F}_{2d}^{\,R}$ contains $\mathcal F_{2d}$ as an open substack, and $\overline F_{2d}^{\,R}$ is projective. [@AE23b, Proposition 6.12 and Theorem 6.13]

:::

The open substack includes the ADE models, not only the smooth ample-polarized surfaces.
The additional boundary points are stable pairs with genuinely degenerate surfaces, possibly reducible or nonnormal.
The universal family is a family over the stable-pair stack; no descent of a universal surface to the coarse space is asserted.
Likewise, there is no general forgetful morphism from all boundary objects back to smooth K3 moduli: those objects were added precisely because a smooth K3 family need not extend as a smooth family.

The period comparison concerns the coarse compactification after normalization.

### Semifans and semitoroidal compactifications

Set $T=T_{2d}$, $D=\mathbb D_h^+$, $\Gamma=\Gamma_h$, and $F=\Gamma\backslash D$.
More generally, the same construction applies to the selected type-IV component for a lattice of signature $(2,n)$.
Rational boundary components correspond to primitive isotropic sublattices: a rank-one lattice $I=\ZZ\delta$ gives a Type III boundary point, and a rank-two lattice $J$ gives a Type II upper half-plane.
Their arithmetic quotients are respectively the zero-dimensional cusps and modular-curve cusps of the Baily--Borel compactification $\overline F^{\mathrm{BB}}$. [@AE23b, Definitions 5.3 and 5.5 and Theorem 5.4]

For $I=\ZZ\delta$, put $K_\delta=I^\perp/I$, of signature $(1,n-1)$.
The chosen component $D$ determines a positive cone $C_\delta\subset K_{\delta,\RR}$.
Its *rational closure* $C_\delta^+$ consists of $C_\delta$, the rational isotropic boundary rays, and the origin.
A *$\Gamma$-admissible fan* assigns a rational polyhedral fan $\Psi_\delta$ with support $C_\delta^+$ to every such cusp.
The collection is $\Gamma$-invariant, has finitely many $\Gamma$-orbits of cones, is closed under faces and intersections, and is locally finite inside $C_\delta$.
Local finiteness at the isotropic boundary rays is not required. [@AE23b, Definitions 5.8--5.9]

A *semifan* $\Phi$ retains these incidence, support, invariance, and finiteness conditions, but allows cones that are only rationally polyhedral locally in $C_\delta$, rather than globally finitely generated.
There is an additional compatibility condition at every Type II cusp.
Write $J=\ZZ\delta\oplus\ZZ\lambda$.
The cones incident to the ray $\RR_{\geq0}\lambda$ induce a periodic polyhedral tiling $\Phi_{\delta,J}$ of $(J^\perp/J)_\RR$, obtained on a horosphere at that ray in $\PP C_\delta$.
Its tiles must be inverse images of bounded polytopes under

\begin{align*}
(J^\perp/J)_\RR&\longrightarrow
(J^\perp/J)_\RR/H_{J,\delta,\RR},
\end{align*}

where $H_{J,\delta}\subset J^\perp/J$ is primitive.
Compatibility requires a single $H_J=H_{J,\delta}$ independent of the primitive vector $\delta\in J$.
This is the condition that the adjacent Type III descriptions contract the same directions at their common Type II cusp. [@AE23b, Construction 5.10 and Definition 5.11]

The compactification can be constructed using a $\Gamma$-admissible rational polyhedral refinement $\Psi$ of $\Phi$.
First construct $\overline F^{\,\Psi}$ toroidally.
For a sufficiently small punctured horoball neighborhood $N_I$ of a cusp, quotient by the integral unipotent subgroup $U_I$ of its stabilizer.
At a rank-one cusp this embeds in a torus; take its closure in the toric variety specified by $\Psi_\delta$, and then quotient by the residual arithmetic stabilizer.
At a rank-two cusp, fill the punctured disk bundle over the corresponding family of abelian varieties.
Glue these charts to $F$ along their common open subsets.
The periodic horospherical tilings give the Mumford degenerations identifying the Type II and III charts on their overlaps. [@AE23b, Theorem 5.7 and Construction 5.10]

To pass to $\overline F^{\,\Phi}$, coarsen the toroidal boundary by the quotient maps prescribed by $\Phi$.
For a cone $\sigma\subset C_\delta^+$ meeting $C_\delta$, write

\begin{align*}
K_{\delta,\sigma}&=
K_\delta/(K_\delta\cap\operatorname{span}_{\RR}\sigma).
\end{align*}

Its Type III stratum is a finite quotient of $K_{\delta,\sigma}\otimes\CC^*$.
For a refining cone $\tau\in\Psi_\delta$ meeting $C_\delta$, let $\sigma$ be the smallest cone of $\Phi_\delta$ containing $\tau$.
The $\tau$-stratum then maps to the $\sigma$-stratum through the natural quotient $K_{\delta,\tau}\to K_{\delta,\sigma}$ [@Loo02, Lemma 6.6].
At a Type II cusp $J$, the boundary over an elliptic curve $E$ is obtained by contracting the abelian subgroup $H_J\otimes E$ of $(J^\perp/J)\otimes E$, followed by the finite arithmetic quotient.
These contractions are glued using the same cusp charts; independence of $H_J$ makes their Type II and III restrictions agree.
The semitoroidal construction proves that this quotient exists as a normal compactification, is independent of the chosen refinement, and has these boundary strata and morphisms. [@AE23b, Theorem 5.13]

Thus refinement gives morphisms restricting to the identity on $F$,

\begin{align*}
\overline F^{\,\Psi}&\longrightarrow
\overline F^{\,\Phi}\longrightarrow\overline F^{\mathrm{BB}}.
\end{align*}

Ordinary fans have $H_J=0$ and recover toroidal compactifications.
The coarsest decomposition has $H_J=J^\perp/J$ and recovers Baily--Borel.
Conversely, every normal compactification between some toroidal compactification and Baily--Borel is semitoroidal. [@AE23b, Example 5.12 and Theorem 5.14]

::: {.theorem #thm:semitoroidal-normalization title="Semitoroidal normalization"}

A recognizable divisor determines a unique semifan $\Phi_R$ for which

\begin{align*}
\bigl(\overline F_{2d}^{\,R}\bigr)^{\nu}
&\simeq\overline F_{2d}^{\,\Phi_R},
\end{align*}

where the left side is the normalization of the coarse stable-pair compactification and the right side is the corresponding semitoroidal compactification of the arithmetic period space.
The result also applies to the specified lattice-polarized moduli problems. [@AE23b, Theorem 9.1]

:::

\begin{center}
\input{figures/compactification.tikz}
\end{center}

The right-hand arrow is the normalization morphism, and both paths from $F_{2d}$ restrict to the same inclusion of the original coarse moduli space.

Combining this theorem with recognizability of $R^{\mathrm{rc}}$ yields a geometric compactification in every positive degree whose normalization has an arithmetic period description.
Normalization is an essential qualification: the theorem does not identify the original coarse stable-pair space, or its stack, with an arithmetic quotient stack.
Its assertion also does not itself provide an explicit list of cones of the rational-curve semifan in every degree.

The construction explains the role of the additional divisor.
The initial period quotient records a polarized K3 through its cohomological data.
The canonical divisor selects a stable-pair moduli problem over the same open locus.
Recognizability then makes the degeneration data sufficiently intrinsic for the normalization of that geometric closure to admit the asserted semitoroidal description.

## Factorization and further canonical divisors

The original geometric question can now be stated precisely.
Suppose a moduli problem $\mathcal M_{\mathcal C}$ carries a functorial construction of K3 surfaces.
Does its classifying map factor through fixed-degree moduli, or through a specified lattice-polarized problem?
If it does, can its geometry supply an effective ample divisor whose limits are recognizable?

The first question requires actual classes and descent data, rather than only a pointwise lower bound on Picard rank.

::: {.proposition #prop:factorization-by-relative-line-bundles title="A sufficient condition for lattice factorization"}

Let $X\to S$ be a smooth K3 family with relative line bundles $L_1,\ldots,L_r$.
Suppose their fiberwise intersection matrix is a fixed nondegenerate hyperbolic lattice $M$; their classes give a primitive rank-$r$ embedding on every geometric fiber; and their embedding into the K3 lattice has the fixed ambient embedding type $J$ after local markings.
Fix a very irrational positive vector $a\in M_{\RR}$ and assume its image is ample on every fiber, or big and nef for the quasipolarized problem.
Then these data define an $M$-polarized or $M$-quasipolarized family with that fixed positivity datum.

If, in addition, a primitive $h\in M$ with $h^2=2d$ is represented by a relatively ample tensor product of the $L_i$, the family also defines a morphism to $\mathcal F_{2d}^{\mathrm{sm}}$. [@AE25, Definitions 4.1--4.4]

:::

::: {.proof title="Proof"}

Sending a basis of the free lattice $M$ to the classes of the $L_i$ defines a homomorphism from the constant lattice to $\operatorname{Pic}_{X/S}$; integer combinations are represented by tensor products and duals.
The intersection condition makes it isometric, and fiberwise primitiveness gives precisely the required primitive lattice embedding.
The specified ambient type and positivity vector supply the remaining data of the moduli definition.
Because the line bundles are given on the family, their pullbacks provide the compatibility under base change.
Hence the family is an object of the corresponding moduli stack, and its classifying morphism is furnished by Yoneda.

For the last assertion, a primitive vector of $M$ remains primitive in the ambient integral cohomology because $M$ is a primitive sublattice.
Its representing relative line bundle is ample by hypothesis and has square $2d$, so it is a degree-$2d$ primitive polarization.

:::

For a construction on an entire moduli stack, the same assignments must respect isomorphisms and base change for every family.
Fiberwise existence of suitable divisor classes, without monodromy invariance or descent, does not provide this factorization.
The choice of a fixed very irrational vector, or the corresponding small-cone datum, is also retained; merely asking that some vector of a lattice Weyl chamber become nef describes a different moduli problem at special periods. [@AE25, Remark 4.3 and Definition 4.9]

There is a similarly concrete sufficient condition for constructing a generic canonical divisor, although it does not by itself prove recognizability.

::: {.proposition #prop:canonical-sum-finite-enumeration title="A divisor from a finite enumerative family"}

Let $U$ be an open substack of polarized K3 moduli.
Suppose a finite étale cover $Z\to U$ parametrizes relative effective Cartier curves in the polarization class, with nonnegative integral weights that are locally constant on $Z$.
Assume the entire construction respects isomorphisms and base change, and the total weight is the positive integer $N$.
Then the weighted sum defines a canonical effective divisor in $|NL|$ over $U$.

:::

::: {.proof title="Proof"}

Étale locally on $U$, the cover splits into finitely many sections, and the associated curves give relative effective Cartier divisors $C_1,\ldots,C_k$.
The weighted sum $\sum_iw_iC_i$ is again a relative effective Cartier divisor.
Each summand has polarization class $L$, so its line-bundle class is $NL$.
On overlaps, the transition data permute the curves while preserving their weights; the sum therefore descends.
Functoriality makes the descended divisor invariant under automorphisms and compatible with base change.
Since $L$ is ample and $N>0$, the resulting divisor is ample.

:::

This proposition explains why a finite collection of curves can yield a canonical divisor even when no curve can be selected individually.
It also identifies the additional work required for another geometric construction: prove that the generic curve assignment is finite and functorial, determine its weighted class, and then establish the quantified smoothing-independence in recognizability.
A moving positive-genus linear system cannot be treated as a finite collection of curves and summed without further construction.

Thus the broader divisor question remains a mathematical question about the specified geometric class.
The rational-curve divisor supplies one completed instance, with its generic class, specialization multiplicities, and degeneration behavior all established.
A proposed replacement must supply the corresponding geometric arguments before the same compactification theorem applies.
