# Generating families, presentations, and finiteness {#sec-generators-presentations}

Fix a @{term:def:operation-axioms/commutative} ring $R$.

## Generating frames {#sec-generating-frames}

::: {.definition #def:generating-frame title="Generating frames" defines="$\operatorname{GenFrame}_I(R)$; generating frame; generating family; generating-frames|generating frames; initial-generating-frames|Generating frames"}

Fix a set $I$ and write $R^{(I)}$ for the @{term:def:free-module/free} $R$-module on $I$.
The under-category (@def:comma-category) $\qty{R^{(I)}\downarrow R\text{-}\mathbf{Mod}}$ has objects the pairs $(M,s)$ with $s\colon R^{(I)}\to M$ an $R$-linear map, and a @{term:def:cells/morphism} $(M,s)\to(N,t)$ is an $R$-linear map $f\colon M\to N$ satisfying $fs=t$ [@stacks-001H].
Let
$$
\operatorname{GenFrame}_I(R)\iscontainedin\qty{R^{(I)}\downarrow R\text{-}\mathbf{Mod}}
$$
be the @{term:def:subcategory} on the pairs with $s$ surjective.
A @{term:def:generating-frame/generating-frame} on $M$ indexed by $I$ is an object $(M,s)$ of this category; the @{term:def:codomain-of-a-map/image} $s(e_i)$ of the $i$th standard generator is the $i$th member of the @{term:def:generating-frame/generating-family}.
:::

::: {.proposition #prop:generating-frame-homsets title="Hom-sets of $\operatorname{GenFrame}
_I(R)$"}

For objects $(M,s)$ and $(N,t)$ there is a @{term:def:cells/morphism} $(M,s)\to(N,t)$ exactly when $\ker s\iscontainedin\ker t$, and it is then the only one.
So $\operatorname{GenFrame}_I(R)$ is a @{term:def:preorder-category}.
For $R=\bZ$ and $I=\{1,2\}$, some pairs of its objects admit no @{term:def:cells/morphism} in either direction.
:::

::: {.proof}
An $f$ with $fs=t$ is unique because $s$ is epic.
One exists exactly when $t$ factors through $s$, and since $s$ induces $R^{(I)}/\ker s\xrightarrow{\ \sim\ }M$ that happens exactly when $\ker s\iscontainedin\ker t$.
For emptiness take $R=\bZ$, $I=\{1,2\}$, $M=N=\bZ$, $s(a,b)=a$ and $t(a,b)=b$: both are surjective, $\ker s=0\oplus\bZ$ and $\ker t=\bZ\oplus0$, and neither contains the other, so both hom-sets between $(M,s)$ and $(N,t)$ are empty.
:::

::: {.proposition #prop:generating-frame-is-structure title="A generating frame is chosen structure"}
Write $U_I\colon\operatorname{GenFrame}_I(R)\to R\text{-}\mathbf{Mod}$ for the comma-category projection $(M,s)\mapsto M$.
Then $U_I$ is @{term:def:faithful-functor/faithful}, and its homotopy @{term:def:fiber-over-point/fibre} over $M$ is equivalent to the discrete category on the set of surjections $R^{(I)}\twoheadrightarrow M$.
Moreover, $U_I$ is not full if $I\neq\varnothing$ and $R\neq0$; it is full if $I=\varnothing$ or $R=0$.
Hence a @{term:def:generating-frame/generating-frame} is a chosen object of a @{term:def:fiber-over-point/fibre} of $U_I$, and $M$ admits one exactly when that set is nonempty.
:::

::: {.proof}
A @{term:def:cells/morphism} of $\operatorname{GenFrame}_I(R)$ is an $R$-linear map subject to a condition, so $U_I$ is @{term:def:injective-map/injective} on @{term:def:cells/morphisms} and @{term:def:faithful-functor/faithful}.
Suppose $I\neq\varnothing$ and $R\neq0$. Choose $i\in I$ and let $s=t\colon R^{(I)}\twoheadrightarrow R$ be projection onto the $i$th coordinate. The zero $R$-linear endomorphism of $R$ is not a @{term:def:cells/morphism} $(R,s)\to(R,t)$, since $0\circ s\neq t$; hence $U_I$ is not full.
If $I=\varnothing$, any surjection $R^{(I)}=0\twoheadrightarrow M$ forces $M=0$. If $R=0$, every $R$-module is zero. In either case all @{term:def:cells/morphisms} between the available framed objects are the unique zero-module @{term:def:cells/morphisms}, so $U_I$ is full.
An object of the homotopy @{term:def:fiber-over-point/fibre} is $((N,t),\varphi)$ with $\varphi\colon N\xrightarrow{\sim}M$. Send it to the surjection $\varphi t\colon R^{(I)}\twoheadrightarrow M$. A @{term:def:cells/morphism} to $((N',t'),\varphi')$ is a map $f$ with $ft=t'$ and $\varphi'f=\varphi$. The second equality forces $f=(\varphi')^{-1}\varphi$, and the first then holds exactly when $\varphi t=\varphi't'$. Every surjection $s$ is the @{term:def:codomain-of-a-map/image} of $((M,s),\id_M)$, so this is an @{term:def:equivalence-of-objects} with the discrete category of surjections. The [strict]{.other-sense} @{term:def:fiber-over-point/fibre} consists of these representatives and their identity @{term:def:cells/morphisms}.
:::

::: {.definition #def:coordinatized-module title="The two morphism conventions" defines="$\operatorname{Coord}_I(R)$"}

Let @{term:def:coordinatized-module} be the category with the same objects as $\operatorname{GenFrame}_I(R)$ in which a @{term:def:cells/morphism} $(M,s)\to(N,t)$ is an arbitrary $R$-linear map $M\to N$.
Its projection to $R\text{-}\mathbf{Mod}$ is @{term:def:faithful-functor/fully-faithful}, so it is an @{term:def:equivalence-of-objects} onto the @{term:def:property-structure-stuff/replete-full-subcategory} of modules admitting an $I$-indexed @{term:def:generating-frame/generating-frame}, and by @def:property-structure-stuff it describes a property.
The identity on objects and the inclusion on @{term:def:cells/morphisms} give a @{term:def:faithful-functor}
$$
\operatorname{GenFrame}_I(R)\too\operatorname{Coord}_I(R).
$$

The frame-preserving one classifies a chosen frame as structure, by @prop:generating-frame-is-structure.
The @{term:def:based-module} case of the pair is @def:based-module and @prop:basis-is-structure.
:::

::: {.proposition #prop:generating-frame-matrix-lifts title="Matrix lifts and change of generating frame"}

Let $(M,s)$ and $(N,t)$ be objects of $\operatorname{Coord}_I(R)$.
Every @{term:def:cells/morphism} $f\colon(M,s)\to(N,t)$ admits a lift $A\colon R^{(I)}\to R^{(I)}$ satisfying $tA=fs$.
In the standard @{term:def:based-module}, $A$ is a matrix whose columns have finite support.
Two lifts of $f$ differ by a map with @{term:def:codomain-of-a-map/image} in $\ker t$.
If $s$ and $t$ are @{term:def:isomorphism-of-objects/isomorphisms}, the lift is unique and equals $t^{-1}fs$.

Let $b$ be an $R$-valued bilinear form on $M$.
The @{term:def:pullback-square} $s^*b$ has Gram matrix $G_s=(b(s(e_i),s(e_j)))_{i,j\in I}$.
For $u\in\Aut_R(R^{(I)})$ with matrix $P$, the @{term:def:generating-frame/generating-frame} $su$ satisfies
$$
G_{su}=P^{\mathsf T}G_sP.
$$
:::

::: {.proof}

Projectivity of $R^{(I)}$ lifts $fs$ through the surjection $t$; in the finite case this is [@stacks-07JX]. Each $A(e_i)$ has finite support, giving the stated matrix. For two lifts, $t(A-A')=0$, so $A-A'$ factors uniquely through $\ker t$. If $t$ is @{term:def:equivalence-of-categories/invertible}, $A=t^{-1}fs$ is forced.

For nonuniqueness take $R\ne0$, $I=\{1,2\}$, $M=N=R$, $s=t\colon(a,b)\mapsto a$, and $f=\id_R$. Both $A=\id_{R^2}$ and $A'=\operatorname{diag}(1,0)$ lift $f$.
For the Gram identity, bilinearity gives $b(su(e_i),su(e_j))=\sum_{k,l}P_{ki}G_{s,kl}P_{lj}$. Each sum is finite because the $i$th and $j$th columns of $P$ have finite support. Thus the identity holds for arbitrary $I$; its finite case is @prop:gram-congruence.
@{term:def:generating-frame/initial-generating-frames} need not lie in one $\Aut_R(R^{(I)})$-orbit: for $R=\bZ$, $I=\{1\}$ and $M=\bZ/5\bZ$, the surjections $s(1)=\bar1$ and $s'(1)=\bar2$ cannot satisfy $s'=su$, since $u=\pm1$.
:::

::: {.definition #def:cyclic-module title="Cyclic and finitely generated modules" defines="cyclic module; finitely generated module; cyclic-modules|cyclic modules; finitely-generated-modules|finitely generated modules; cyclic; finitely generated"}

An $R$-module $M$ is @{term:def:cyclic-module/cyclic} if it admits a @{term:def:generating-frame/generating-frame} indexed by a one-element set, and @{term:def:cyclic-module/finitely-generated} if it admits one indexed by a finite set.
A @{term:def:cyclic-module} is isomorphic to $R/\Ann_R(x)$ for the @{term:def:codomain-of-a-map/image} $x$ of the standard generator, and the @{term:def:cyclic-module/cyclic-modules} form a @{term:def:property-structure-stuff/replete-full-subcategory} of the @{term:def:module-subcategories} ones.
Finite generation is the property of @def:module-subcategories that asserts that the set of finite @{term:def:generating-frame/generating-frames} on $M$ is nonempty.
:::

::: {.definition #def:finite-module title="Finiteness of the underlying set" defines="finite underlying set"}

Finiteness of the @{term:def:concrete-category/underlying-set} is a @{term:def:property-structure-stuff} of objects (@def:property-structure-stuff) of $\mathbf{Set}$; the modules with @{term:def:finite-module} are its @{term:def:pullback-square} along the underlying-set functor $R\text{-}\mathbf{Mod}\to\mathbf{Set}$ in the sense of @def:axiom-through-functor.
A module with @{term:def:finite-module} is @{term:def:module-subcategories}: its entire @{term:def:concrete-category/underlying-set} is a finite generating set. The converse fails.
Over $R=\bZ$: the module $\bZ$ is @{term:def:module-subcategories} and has infinite @{term:def:concrete-category/underlying-set}, $\bQ/\bZ$ has infinite @{term:def:concrete-category/underlying-set} and admits no finite @{term:def:generating-frame/generating-frame}, and $\bZ/n\bZ$ has both properties.
:::

## Presentations {#sec-presentations}

::: {.definition #def:finite-presentation title="Finite presentations" defines="finite presentation; finitely presented; finite-presentations|finite presentations; locally of finite presentation"}

A @{term:def:finite-presentation} of an $R$-module $M$ is an @{term:def:exact-complex/exact} sequence
$$
R^{m}\xrightarrow{\ d_M\ }R^{n}\xrightarrow{\ q_M\ }M\too0
$$
with $m,n$ finite [@Wei94, §3.3].
It consists of a finite @{term:def:generating-frame/generating-frame} $q_M$ together with a finite @{term:def:generating-frame/generating-frame} for the module of relations $\ker q_M$.
The module $M$ is @{term:def:finite-presentation/finitely-presented} if it admits a @{term:def:finite-presentation}.
:::

::: {.definition #def:presentation-category title="The category of finite presentations" defines="category of finite presentations; operatorname-finpres-r|$\operatorname{FinPres}(R)$"}

Let @{term:def:presentation-category/operatorname-finpres-r} be the category whose objects are the @{term:def:finite-presentation/finite-presentations} of @def:finite-presentation and whose @{term:def:cells/morphisms} are the @{term:def:commutative-diagram/commutative-diagrams}

\begin{tikzcd}
R^{m} \arrow[r,"d_M"] \arrow[d,"A_1"'] &
R^{n} \arrow[r,"q_M"] \arrow[d,"A_0"'] &
M \arrow[r] \arrow[d,"f"] &
0\\
R^{m'} \arrow[r,"d_N"'] &
R^{n'} \arrow[r,"q_N"'] &
N \arrow[r] &
0
\end{tikzcd}

so the datum of a @{term:def:cells/morphism} includes the pair $(A_1,A_0)$ of maps of @{term:def:free-module/free} modules.
Relative to the standard @{term:def:based-module/bases}, $A_1$ and $A_0$ are matrices over $R$, and $f$ is the $R$-linear map they present.
The projection $\operatorname{FinPres}(R)\to R\text{-}\mathbf{Mod}$ sends the diagram to $f$.
:::

::: {.proposition #prop:presentation-lift title="Lifting a morphism to presentations"}
Let @{term:def:finite-presentation/finite-presentations} of $M$ and $N$ be given.
Every $R$-linear map $f\colon M\to N$ is the @{term:def:codomain-of-a-map/image} of a @{term:def:cells/morphism} of $\operatorname{FinPres}(R)$.
:::

::: {.proof}
Since $R^{n}$ is @{term:def:projective-module/projective} and $q_N$ is surjective, $fq_M\colon R^{n}\to N$ factors as $q_NA_0$ for some $A_0\colon R^{n}\to R^{n'}$.
Then $q_NA_0d_M=fq_Md_M=0$, so $A_0d_M$ @{term:def:landing-factorization/lands-in} $\ker q_N=\im d_N$; since $R^{m}$ is @{term:def:projective-module/projective} and $R^{m'}\to\im d_N$ is surjective, $A_0d_M$ factors as $d_NA_1$ for some $A_1\colon R^{m}\to R^{m'}$.
:::

::: {.example #ex:presentation-lift-not-unique title="Lifts to presentations are not unique"}

Let $R\neq0$.
Take the @{term:def:finite-presentation} $R\xrightarrow{\ \id\ }R\too0\too0$ of the zero module, with $m=n=1$, as both @{term:def:globular-boundary} and @{term:def:globular-boundary/target}, and let $f=0$.
For every $r\in R$ the pair $(A_1,A_0)=(r,r)$ is a @{term:def:cells/morphism} of $\operatorname{FinPres}(R)$ over $f$.
The left square @{term:def:commutative-diagram/commutes} because $\id\circ r=r\circ\id$, and the right square @{term:def:commutative-diagram/commutes} because both composites $R\to0$ are zero.
Since $0\neq1$ in $R$, the pairs $(0,0)$ and $(1,1)$ are two different lifts of $f$.
So the pair $(A_1,A_0)$ of @prop:presentation-lift is not determined by $f$.
:::

::: {.proposition #prop:presentation-lifts-homotopic title="Two lifts of one map are chain homotopic"}

Let $(A_1,A_0)$ and $(A_1',A_0')$ be @{term:def:cells/morphisms} of $\operatorname{FinPres}(R)$ between the same two @{term:def:finite-presentation/finite-presentations}, both over $f\colon M\to N$.
Extend the presentation of $M$ to a @{term:def:resolution/projective-resolution} $P$ of $M$ with $P_1\to P_0$ equal to $d_M$, and the presentation of $N$ to a resolution $Q$ of $N$ with $Q_1\to Q_0$ equal to $d_N$.
Then each of the two @{term:def:cells/morphisms} extends to a @{term:def:chain-complexes/chain-map} $P\to Q$ over $f$, and any two such @{term:def:chain-complexes/chain-maps} are chain homotopic.
In particular $A_0-A_0'=d_Nh_0$ for some $R$-linear map $h_0\colon R^{n}\to R^{m'}$.
:::

::: {.proof}

The extensions exist: by @def:resolution the modules $\ker d_M$ and $\ker d_N$ have @{term:def:resolution/projective-resolutions}, and splicing them onto the presentations gives $P$ and $Q$.
The pair $(A_1,A_0)$ is a @{term:def:chain-complexes/chain-map} $P\to Q$ in @{term:def:graded-object/degrees} (@def:chain-complexes) $0$ and $1$ over $f$, because the two squares of @def:presentation-category commute.
For @{term:def:graded-object/degree} $2$, the composite $A_1d^P_2$ satisfies $d_NA_1d^P_2=A_0d_Md^P_2=0$, so it @{term:def:landing-factorization/lands-in} $\ker d_N=\im d^Q_2$, by exactness of $Q$.
Since $P_2$ is @{term:def:projective-module/projective}, it lifts along $Q_2\twoheadrightarrow\im d^Q_2$ to $f_2$ with $d^Q_2f_2=A_1d^P_2$.
The higher @{term:def:graded-object/degrees} follow by the same induction as in the proof of @thm:resolution-comparison.
The same argument extends $(A_1',A_0')$.
Both @{term:def:chain-complexes/chain-maps} lift $f$, so they are chain homotopic by @thm:resolution-comparison.
A @{term:def:chain-homotopy-equivalence} $s$ satisfies $f_0-f_0'=d^Q_1s_0$ in @{term:def:graded-object/degree} $0$, because $P_{-1}=0$, and this is the last assertion with $h_0=s_0$.
:::

::: {.definition #def:fp-n title="Modules of type $FP_n$" defines="type $FP_n$"}

For $n\ge0$, an $R$-module $M$ is of @{term:def:fp-n} if it admits a @{term:def:resolution/projective-resolution}
$$
\cdots\too P_1\too P_0\too M\too0
$$
in which $P_i$ is @{term:def:module-subcategories} for $0\le i\le n$.
Type $FP_0$ is finite generation and type $FP_1$ is @{term:def:finite-presentation}.
A chosen partial resolution @{term:def:module-subcategories} through @{term:def:graded-object/degree} (@def:resolution) $n$ is structure on $M$; type $FP_n$ is the property asserting that one exists.
:::

## Finite presentations over the integers: mixed modules and selected maps {#sec-integral-presentation-examples}

::: {.example #ex:mixed-integral-presentation title="A mixed free and torsion module"}
Let $F=\bZ^3$, $T=\bZ/2\bZ$, and $M=F\oplus T$, presented by the single relation $2e_4$ in $\bZ^4$. The @{term:def:torsion-module/torsion} submodule is the @{term:def:kernel-cokernel} of the projection $M\to F$, and has two elements. The @{term:def:free-module/free} @{term:def:rank-of-free-module/rank} of $M$ is three. The nonunit, nonzero @{term:def:torsion-module/torsion} invariant factor is $2$; a Smith presentation padded to four diagonal entries has one $2$ and three zeros, not three units. Indeed a unit diagonal relation kills its generator and a zero relation leaves it @{term:def:free-module/free}.

The quotient $M/T$ is canonically identified with $F$ using the displayed projection. The choice of a section of the quotient is additional data: in general sections of $M\to M/T$ form a torsor under $\operatorname{Hom}_{\bZ}(M/T,T)$ when nonempty. In this example both $(x_1,x_2,x_3)\mapsto(x_1,x_2,x_3,0)$ and $(x_1,x_2,x_3)\mapsto(x_1,x_2,x_3,\bar x_1)$ are sections, since both are linear and compose with the quotient to the identity. Their @{term:def:codomain-of-a-map/images} differ.

Writing $k=\bZ/2\bZ$, the tensor products and @{term:def:dualizable-object/dual} with respect to the displayed splitting are
$$
 M\otimes_{\bZ} k\simeq k^4,\qquad
 M\otimes_{\bZ}M\simeq\bZ^9\oplus k^7,\qquad
 \operatorname{Hom}_{\bZ}(M,\bZ)\simeq\bZ^3.
$$
For the first identity, tensor the displayed direct sum with $k$ and use $k\otimes_{\bZ}k\simeq k$ by multiplication, whose inverse sends $\bar a$ to $\bar a\otimes1$. For the second, distribute tensor over both direct sums: the four terms have @{term:def:rank-of-free-module/ranks} or $k$-dimensions $9,3,3,1$. For the last, a map from $T$ to $\bZ$ vanishes since the @{term:def:codomain-of-a-map/image} of every element is annihilated by $2$. [Evaluation]{.other-sense} of the three @{term:def:dualizable-object/dual} coordinate maps on the four generators consequently has matrix $[I_3\mid0]$.
:::

::: {.example #ex:integral-morphism-two-choices title="Two distinct integral maps and their subquotients"}
Let $A=\bZ a_1\oplus\bZ a_2$ and $B=\bZ b_1\oplus\bZ b_2$ be separately specified @{term:def:based-module/based-modules}. The assignment $f(a_1)=b_1$, $f(a_2)=2b_1$ has matrix $\qty{\begin{smallmatrix}1&2\\0&0\end{smallmatrix}}$ in these @{term:def:based-module/bases}. Direct [evaluation]{.other-sense} gives
$$
 \ker f=\bZ(a_2-2a_1),\qquad \im f=\bZ b_1,\qquad
 \operatorname{coker} f\simeq\bZ b_2.
$$
In contrast $g(a_1)=b_1$, $g(a_2)=2b_2$ has matrix $\operatorname{diag}(1,2)$, is @{term:def:injective-map/injective}, and has @{term:def:abelian-category/image} $\bZ b_1\oplus2\bZ b_2$. This @{term:def:abelian-category/image} is @{term:def:free-module/free} of @{term:def:rank-of-free-module/rank} two. Its inclusion in $B$ has @{term:def:index} two, and its @{term:def:kernel-cokernel/cokernel} is $\bZ/2\bZ$, with quotient map $u b_1+v b_2\mapsto\bar v$. These statements follow from the coordinate formulas, which also supply the @{term:def:kernel-cokernel} inclusion, @{term:def:abelian-category/image} inclusion, and quotient maps.

For $A=B=\bZ$, multiplication by $2$ is an endomorphism but not an automorphism: its @{term:def:abelian-category/image} omits $1$.
:::

::: {.example #ex:integral-submodules-invariants title="Submodule inclusions and invariants versus coinvariants"}
Inside $N=\bZ^2$, the subset $E=\{(x,y):x+y\in2\bZ\}$ contains $(1,-1)$ and $(1,1)$; its @{term:def:based-module} $(1,1),(0,2)$ follows from $(x,y)=x(1,1)+\frac{y-x}{2}(0,2)$. Its quotient is $\bZ/2\bZ$ under $(x,y)\mapsto\overline{x+y}$, so its @{term:def:index} is two and its @{term:def:saturation} is $N$. For the element-swap @{term:def:endomorphism-monoid/involution} $s(a)=b$, $s(b)=a$ on $N=\bZ a\oplus\bZ b$, the invariant submodule is $\bZ(a+b)$, while the coinvariant quotient is $N/\bZ(a-b)$, with $a,b$ mapping to the same generator. The map from invariants to coinvariants sends $a+b$ to twice that generator and is not an @{term:def:isomorphism-of-objects/isomorphism} over $\bZ$. Indeed the equal-coordinate equations give the invariants, and $(s-1)N=\bZ(a-b)$ gives the coinvariants.

For submodules $2\bZ,3\bZ\subset\bZ$, their intersection is $6\bZ$ and their sum inside the ambient module is $\bZ$ by $3-2=1$. The abstract direct sum is instead a @{term:def:free-module} of @{term:def:rank-of-free-module/rank} two; the addition map from it has nonzero @{term:def:kernel-cokernel} generated by $(6,-6)$.
:::

## Automorphisms acting on frames {#sec-frames-and-automorphisms}

::: {.proposition #prop:automorphisms-act-on-frames title="The action on the fibre"}
Let $I$ be a set and let $M$ be an $R$-module.
Precomposition, $(M,s)\cdot u=(M,su)$ for $u$ in the @{term:def:endomorphism-monoid/automorphism-group} $\Aut_R\qty{R^{(I)}}$ of @def:endomorphism-monoid, is a right action on the set of surjections $R^{(I)}\twoheadrightarrow M$, which is the discrete model of the @{term:def:fiber-over-point/fibre} $U_I^{-1}(M)$ in @prop:generating-frame-is-structure.
The @{term:def:group-orbit/stabilizer} of $(M,s)$ is the subgroup of those $u$ with $(u-\id)\qty{R^{(I)}}\subseteq\ker s$.
If $s$ and $s'$ are both @{term:def:isomorphism-of-objects/isomorphisms}, then $u=s^{-1}s'$ is the unique element with $su=s'$.
:::

::: {.proof}
The assignment is a right action because composition is @{term:def:operation-axioms}, and $su$ is surjective when $s$ is.
The equation $su=s$ holds if and only if $s\circ(u-\id)=0$, that is, if and only if the @{term:def:codomain-of-a-map/image} of $u-\id$ lies in $\ker s$.
For $s,s'$ @{term:def:isomorphism-of-objects/isomorphisms}, $s^{-1}s'$ is an automorphism of $R^{(I)}$ with $s(s^{-1}s')=s'$.
If also $su=s'$, then $u=s^{-1}s'$, because $s$ is monic.
:::

::: {.example #ex:frame-stabilizer-nontrivial title="A frame with a nontrivial stabilizer"}
Let $R\neq0$, let $I=\{1,2\}$, let $M=R$ and let $s\colon R^2\to R$ be $s(a,b)=a$.
The map $u(a,b)=(a,a+b)$ is an automorphism of $R^2$ with inverse $(a,b)\mapsto(a,b-a)$, and $u\neq\id$.
Since $su(a,b)=a=s(a,b)$, the element $u$ fixes $(M,s)$, so the action of @prop:automorphisms-act-on-frames is not @{term:def:free-module/free}.
:::

## The free module functor {#sec-free-module-functor}

::: {.definition #def:free-module-functor title="Free modules on a set" defines="$R^{(-)}$; eta-i|$\eta_I$"}

Sending a set $I$ to $R^{(I)}$ and a function $\varphi\colon I\to J$ to the $R$-linear map $e_i\mapsto e_{\varphi(i)}$ defines the functor @{term:def:free-module-functor} from $\mathbf{Set}$ to $R\text{-}\mathbf{Mod}$. It is @{term:def:adjunction/left-adjoint} to the underlying-set functor $U$.
$$
\adj{\mathbf{Set}}{R\text{-}\mathbf{Mod}}{R^{(-)}}{U},
\qquad
R^{(-)}\dashv U.
$$
The unit $\eta_I\colon I\to U\qty{R^{(I)}}$ sends $i$ to $e_i$, and the @{term:def:adjunction} states that composition with $\eta_I$ is a bijection
$$
\Hom_{R\text{-}\mathbf{Mod}}\qty{R^{(I)},M}
\xrightarrow{\ \sim\ }
\Hom_{\mathbf{Set}}\qty{I,U(M)}.
$$
Under this bijection a @{term:def:generating-frame/generating-frame} indexed by $I$ (@def:generating-frame) is a family $(x_i)_{i\in I}$ of elements of $M$ whose associated $R$-linear map is surjective.
:::
