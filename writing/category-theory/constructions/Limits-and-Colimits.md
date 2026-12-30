# Limits and colimits {#sec-limits-colimits}

Throughout, $\mcc$ is a category and $J$ is a small category, the *shape* of the diagrams considered.

## Diagrams and cones {#sec-diagrams-cones}

::: {.definition #def:diagram title="Diagrams and the diagonal functor" defines="diagram of shape $J$; constant functor; diagonal functor"}

A *diagram of shape $J$* in $\mcc$ is a functor $D\colon J\to\mcc$.
For an object $c\in\mcc$, the *constant functor* $\Delta c\colon J\to\mcc$ sends every object of $J$ to $c$ and every morphism of $J$ to $\id_c$.
The assignment $c\mapsto\Delta c$, together with the constant natural transformation on a morphism $f\colon c\to c'$, is the *diagonal functor*
$$
\Delta\colon\mcc\too\mcc^{J}
$$
[@Rie16, Definition 3.1.1].
:::

::: {.definition #def:cone title="Cones and cocones" defines="cone over $D$ with apex $c$; legs; cocone under $D$ with nadir $c$; category of cones over $D$"}

A *cone over $D$ with apex $c$* is a natural transformation $\lambda\colon\Delta c\Rightarrow D$.
Its components $\lambda_j\colon c\to D(j)$ are its *legs*, and naturality says that
$$
D(u)\circ\lambda_j=\lambda_k
\qquad\text{for every }u\colon j\to k\text{ in }J.
$$
A *cocone under $D$ with nadir $c$* is a natural transformation $\mu\colon D\Rightarrow\Delta c$, so that $\mu_k\circ D(u)=\mu_j$ for every $u\colon j\to k$ [@Rie16, Definition 3.1.2; @Mac98, §III.4].

Precomposition with $h\colon c'\to c$ sends a cone with apex $c$ to one with apex $c'$, so the cones over $D$ assemble into a presheaf
$$
\operatorname{Cone}(-,D)\colon\mcc^{\opop}\too\mathbf{Set},
$$
and dually the cocones under $D$ into a covariant functor $\operatorname{Cone}(D,-)$.
The category of elements $\int_{\mcc}\operatorname{Cone}(-,D)$ of @def:category-of-elements is the *category of cones over $D$*: its objects are the cones, and a morphism from $\lambda$ with apex $c$ to $\lambda'$ with apex $c'$ is a morphism $h\colon c\to c'$ with $\lambda'_j\circ h=\lambda_j$ for every $j$.
:::

## Limits {#sec-limits}

::: {.definition #def:limit title="Limits and colimits" defines="limit of $D$; limit cone; colimit"}

A *limit of $D$* is a representation of $\operatorname{Cone}(-,D)$ (@def:representable-presheaf): an object $\lim D$ together with a cone (@def:cone) $\lambda\colon\Delta\lim D\Rightarrow D$ inducing a natural isomorphism (@def:isomorphism-of-objects)
$$
\Hom_{\mcc}(-,\lim D)\;\cong\;\operatorname{Cone}(-,D).
$$
The cone $\lambda$ is the *limit cone*, and it is the universal element of the representation.
Equivalently, $\lambda$ is a terminal object (@def:initial-terminal) of the category of cones over $D$.
Dually, a *colimit* of $D$ is a representation of $\operatorname{Cone}(D,-)$, equivalently an initial object (@def:initial-terminal) of the category of cocones under $D$ [@Rie16, Definitions 3.1.5 and 3.1.6].

Limits of $D$ are unique up to a unique isomorphism compatible with the limit cones, since terminal objects are.
:::

::: {.question #qst:colimit-functor-model title="What turns objectwise universal constructions into one functor?"}

Fix the diagram shape $J$. Two constructions of the homotopy colimit agree up to equivalence on each diagram. What compares these choices as the diagram varies?

In an ordinary category, choose a universal cocone $\eta_D\colon D\to\Delta C_D$ for each $D$. A natural transformation $u\colon D\to E$ gives the cocone $\eta_Eu$. Universality gives a unique arrow $C_u\colon C_D\to C_E$ with $\Delta(C_u)\eta_D=\eta_Eu$. The identity and composition laws follow by applying the same uniqueness to $\eta_D$ and to $\eta_Fvu$. Two choices of universal cocones consequently give a unique natural isomorphism compatible with their legs.

In an $\infty$-category admitting $J$-shaped colimits, the corresponding structure is the adjunction
$
\adj{\operatorname{Fun}(J,\mcc)}{\mcc}{\operatorname{colim}_J}{\Delta}.
$
Its mapping-space equivalence is natural in both the diagram and the target [@Lur18c, Definition 7.1.1.18, Tag 05Q9]. The full subcategory of universal cocones is contractible: its objects are initial objects of the $\infty$-category of cocones under the fixed diagram, so [@Lur18c, Corollary 4.7.3.14, Tag 02HM] applies. To obtain a strict functor between specified categories presenting the homotopy theory, which representative of the induced map does the construction give for each arrow? How does it preserve composition on the nose, and how does its localization compare with the left adjoint?
:::


::: {.proposition #prop:strict-hocolimit-model title="Strict models of homotopy colimits"}
Let $J$ be a small ordinary category and $\mathcal M$ a cofibrantly generated model category. Equip $\mathcal M^J$ with the projective model structure (objectwise weak equivalences and fibrations), and choose a functorial cofibrant replacement $q\colon Q\Rightarrow\mathrm{id}_{\mathcal M^J}$, meaning that $QD$ is projectively cofibrant and $q_D$ is an objectwise weak equivalence for every $D$. Then
$$
\begin{aligned}
H_Q\colon\mathcal M^J&\to\mathcal M,\\
D&\mapsto\operatorname{colim}_J QD,\\
(u\colon D\to E)&\mapsto\bigl(\operatorname{colim}_J Q(u)\colon H_Q(D)\to H_Q(E)\bigr)
\end{aligned}
$$
is a strict functor preserving weak equivalences and computing the left-derived colimit. For any other functorial projective cofibrant replacement $q'\colon Q'\Rightarrow\mathrm{id}$, there is a zigzag of natural objectwise weak equivalences
$$
H_Q
\xleftarrow{\operatorname{colim}_J Qq'}
\operatorname{colim}_J QQ'
\xrightarrow{\operatorname{colim}_J qQ'}
H_{Q'}
$$
over $\operatorname{colim}_J$.
:::

::: {.proof}
For $i\in J$, evaluation at $i$ has a left adjoint $F_i$ given by $(F_i K)(j)=\coprod_{J(i,j)}K$. If $I$ and $A$ generate the cofibrations and trivial cofibrations of $\mathcal M$, use the sets $\{F_i f:i\in J,\ f\in I\}$ and $\{F_i f:i\in J,\ f\in A\}$ in the small object argument. The required smallness follows from the evaluation adjunction and pointwise colimits: evaluation sends a relative cell complex for either set to a relative cell complex for the corresponding generating set in $\mathcal M$ (coproducts of cells may be attached simultaneously). The right lifting classes are precisely the objectwise trivial fibrations and objectwise fibrations, respectively. Relative cell complexes for the second set are objectwise trivial cofibrations. In particular the two factorizations, the retract argument, and two-out-of-three give the projective model structure: a projective cofibration that is an objectwise weak equivalence is a retract of a cell complex for the second set, by factoring it through such a complex followed by an objectwise fibration, necessarily trivial. Conversely, a map with the left lifting property against all objectwise fibrations is a retract of a cell complex for the second set and hence a projective cofibration and an objectwise weak equivalence. The small object argument also gives functorial cofibrant replacement. In the simplicial case this is the projective model structure of [@GJ09, §II.6, Example 6.9].

The chosen ordinary colimit functor and $Q$ preserve identities and composition, so
$$
H_Q(\mathrm{id}_D)=\mathrm{id}_{H_Q(D)},\qquad
H_Q(v\circ u)=H_Q(v)\circ H_Q(u).
$$
For a weak equivalence $u\colon D\to E$, naturality gives the commutative square
\begin{tikzcd}
QD \arrow[r,"Q(u)"] \arrow[d,"q_D"'] & QE \arrow[d,"q_E"]\\
D \arrow[r,"u"'] & E
\end{tikzcd}
so $Q(u)$ is a weak equivalence by two-out-of-three. The adjunction
$
\adj{\mathcal M^J_{\mathrm{proj}}}{\mathcal M}{\operatorname{colim}_J}{\Delta}
$
is Quillen since $\Delta$ preserves fibrations and trivial fibrations objectwise.
A left Quillen functor $L$ preserves weak equivalences $f\colon X\to Y$ between cofibrant objects: factor $(f,\mathrm{id}_Y)\colon X\amalg Y\to Y$ as a cofibration $i\colon X\amalg Y\to T$ followed by a trivial fibration $p\colon T\to Y$. The restrictions $i_X,i_Y$ of $i$ to the summands are cofibrations and are weak equivalences by $pi_X=f$, $pi_Y=\mathrm{id}_Y$ and two-out-of-three. Hence $L(i_X)$ and $L(i_Y)$ are weak equivalences; $L(p)L(i_Y)=\mathrm{id}_{L(Y)}$ implies that $L(p)$ is a weak equivalence, and $L(f)=L(p)L(i_X)$ is one as well (Ken Brown's lemma). Thus $H_Q$ preserves weak equivalences and computes the left-derived colimit.

For the comparison, $Q(q'_D)$ and $q_{Q'D}$ are weak equivalences between projectively cofibrant diagrams. Applying $\operatorname{colim}_J$ yields the stated zigzag; naturality in $D$ follows from the natural transformations $Qq'$ and $qQ'$. Naturality of $q$ at $q'_D$ gives the commutative square
\begin{tikzcd}
QQ'D \arrow[r,"Q(q'_D)"] \arrow[d,"q_{Q'D}"'] & QD \arrow[d,"q_D"]\\
Q'D \arrow[r,"q'_D"'] & D
\end{tikzcd}
so the zigzag is over $\operatorname{colim}_J$.
:::

Objectwise equivalence alone does not imply natural equivalence. For example, the functors $B(\mathbb Z/2)\to\mathbf{Set}$ given by the trivial and transitive actions on a two-element set take isomorphic values at the unique object, but no bijection intertwines the two actions (their fixed-point sets have different cardinalities).

::: {.proposition #prop:bar-hocolimit-model title="The simplicial replacement"}
For $\mathcal M=\mathbf{sSet}$ with the Kan--Quillen model structure, define the bisimplicial set
$$
B_{p,q}(D)=\coprod_{j_0\to\cdots\to j_p}D(j_0)_q
$$
and put $H_{\mathrm{bar}}(D)=\operatorname{diag}B(D)$. There is a strict functor $H_{\mathrm{bar}}\colon\mathbf{sSet}^J\to\mathbf{sSet}$ whose action on a natural transformation $u\colon D\to E$ in degree $n$ is
$$
(j_0\to\cdots\to j_n,x)\longmapsto
(j_0\to\cdots\to j_n,u_{j_0}(x)).
$$
It computes the left-derived colimit and is naturally weakly equivalent by a zigzag to every model $H_Q$ in @prop:strict-hocolimit-model.
:::

::: {.proof}
In the horizontal simplicial direction, the first face applies $D(j_0\to j_1)$ to the simplex, the interior faces compose adjacent arrows, and the last face drops $j_p$; degeneracies insert identities. In the vertical direction, the operators act on the simplices of $D(j_0)$. The horizontal simplicial identities follow from associativity, identities and functoriality of $D$, and the two directions commute because the diagram maps are simplicial. The diagonal is the simplicial set with $n$-simplices $B_{n,n}(D)$ and with each operator the composite of its horizontal and vertical versions. Naturality of $u$ gives compatibility with the first horizontal face, and all other operators commute with the displayed map by its definition and the simpliciality of $u_{j_0}$. Identities and composition are preserved on each summand. This is the simplicial replacement construction [@GJ09, §IV.1, Example 1.8].

Define a bisimplicial diagram by
$$
C_{p,q}(D)(j)=\coprod_{j_0\to\cdots\to j_p\to j}D(j_0)_q,\qquad
(Q_{\mathrm{bar}}D)(j)=\operatorname{diag} C(D)(j).
$$
The operators are those of the simplicial replacement, except that the last horizontal face composes the last two arrows. For a morphism $j\to k$ of $J$, postcompose the final arrow $j_p\to j$ with $j\to k$. The augmentation $\epsilon_D\colon Q_{\mathrm{bar}}D\to D$ is induced by applying $D$ to the composite $j_0\to j$ on each simplex. This defines a natural transformation of functors on $\mathbf{sSet}^J$.

For fixed $j$ and $q$, the augmented horizontal simplicial set over the discrete set $D(j)_q$ has a section using the chains of identities at $j$. Each fiber over $y\in D(j)_q$ is the nerve of the category of pairs $(i\to j,x\in D(i)_q)$ with $D(i\to j)(x)=y$, whose morphisms $i\to i'$ commute with the maps to $j$ and send $x$ to $x'$. The object $(j\xrightarrow{\mathrm{id}}j,y)$ is terminal. Equivalently, appending this terminal object gives an extra last degeneracy of the augmented nerve, contracting the fiber. Hence the augmentation is a weak equivalence in the horizontal direction for each $q$, and the diagonal lemma [@GJ09, §IV.1, Proposition 1.7] implies that $\epsilon_D(j)$ is a weak equivalence.

It remains to show that $Q_{\mathrm{bar}}D$ is projectively cofibrant. Write $C_p(D)$ for the horizontal degree-$p$ simplicial diagram, a coproduct of $F_{j_p}(D(j_0))$ over chains $\sigma=(j_0\to\cdots\to j_p)$. The free-diagram functor $F_i$ is left Quillen, since evaluation is right Quillen for the projective structure. The horizontal latching object and its map are
$$
L_pC(D)\cong
\coprod_{\substack{\sigma=(j_0\to\cdots\to j_p)\\\sigma\ \mathrm{degenerate}}}
F_{j_p}(D(j_0))
\hookrightarrow
C_p(D).
$$
Here the chains in the indexing coproduct contain an identity among their first $p$ arrows. Horizontal degeneracies insert identities and are the identity on the corresponding free-diagram summands. Each degenerate chain is uniquely a degeneracy of the chain obtained by deleting all identity arrows; all degeneracy presentations of it are identified by the simplicial degeneracy identities in the latching colimit. Thus the latching map is the inclusion of precisely these summands. The complementary summands are projectively cofibrant because every simplicial set is cofibrant and $F_i$ is left Quillen. The inclusion is a projective cofibration, so $C_\bullet(D)$ is Reedy cofibrant.

The diagonal is the horizontal realization: in degree $n$ the coend identification is
$$
\int^{[p]\in\boldsymbol\Delta}\Delta[p]_n\times C_{p,n}(D)(j)
\cong C_{n,n}(D)(j)
$$
given by $[\alpha,x]\mapsto\alpha^*x$, where $\alpha\colon[n]\to[p]$ and $x\in C_{p,n}(D)(j)$; its inverse is $y\mapsto[\mathrm{id}_{[n]},y]$ by the coend relations. Filter this realization by horizontal skeleta $R_p$, with $R_{-1}=\varnothing$. Degenerate chain summands are already represented in lower degrees, by the latching-object description. For nondegenerate $\sigma$, the coend relations for the faces identify the boundaries with the lower skeleton. Thus the following square is a pushout, with the upper horizontal map induced by those face identifications (each coproduct runs over the nondegenerate chains of length $p$):
\begin{tikzcd}
\displaystyle\coprod_\sigma F_{j_p}\bigl(D(j_0)\times\partial\Delta[p]\bigr)
  \arrow[r] \arrow[d] & R_{p-1} \arrow[d]\\
\displaystyle\coprod_\sigma F_{j_p}\bigl(D(j_0)\times\Delta[p]\bigr)
  \arrow[r] & R_p
  \arrow[ul,phantom,very near end,"\ulcorner"]
\end{tikzcd}
The left map is a projective cofibration, since each boundary inclusion times a simplicial set is a monomorphism and $F_{j_p}$ is left Quillen. Starting with the initial diagram and taking the sequential colimit proves projective cofibrancy.

Finally, $\operatorname{colim}_J F_i K\cong K$ naturally, by the adjunctions with evaluation and with $\Delta$. Colimits of simplicial sets are degreewise, so this identification applied to every chain gives the natural isomorphism $\operatorname{colim}_J Q_{\mathrm{bar}}D\cong H_{\mathrm{bar}}(D)$, including the stated action on transformations. Apply @prop:strict-hocolimit-model to the functorial replacement $\epsilon$ to obtain both the derived colimit and the comparison zigzag.
:::

::: {.proposition #prop:hocolimit-localization title="Localization of a strict homotopy-colimit model"}
Suppose $\mathcal M$ is a combinatorial simplicial model category and $\mcc=\mathcal M[W^{-1}]$ is its $\infty$-categorical localization at the weak equivalences. Write $NJ$ for the nerve of $J$. Under the equivalence
$$
(\mathcal M^J_{\mathrm{proj}})[W_J^{-1}]
\simeq\operatorname{Fun}(NJ,\mcc),
$$
where $W_J$ consists of the objectwise weak equivalences, the localization of $H_Q$ is the left adjoint $\operatorname{colim}_{NJ}$ to the constant diagram functor. In particular its equivalence to this left adjoint is natural in the diagram, not merely objectwise.
:::

::: {.proof}
The diagram-localization equivalence is the rectification theorem [@Lur09a, Proposition 4.2.4.4 and Remark 4.2.4.5], applied to the simplicial category $J$ with discrete mapping spaces (equivalently use the counit $\mathfrak C[NJ]\to J$ of simplicial categorification and coherent nerve, with a universe enlargement as required). It identifies the localization of the constant diagram functor with the constant $NJ$-diagram functor. The projective model structure is simplicial, with pointwise tensors and cotensors: the pushout-product axiom follows by checking the free-diagram generating maps using the corresponding axiom in $\mathcal M$ and the preservation of colimits by $F_i$.

For $D\in\mathcal M^J$ and fibrant $Z\in\mathcal M$, the simplicial adjunction gives
$$
\operatorname{Map}_{\mathcal M}(\operatorname{colim}_J QD,Z)
\cong
\operatorname{Map}_{\mathcal M^J}(QD,\Delta Z).
$$
Both sides compute derived mapping spaces: $QD$ and its colimit are cofibrant, while $Z$ and $\Delta Z$ are fibrant. The derived adjunction of this simplicial Quillen adjunction is an adjunction of $\infty$-categories [@Lur09a, Proposition 5.2.4.6]; its left functor is the localization of $H_Q$ since $QD\to D$ is a natural weak equivalence, and its right functor is the localization of $\Delta$, which preserves all weak equivalences. Thus, after rectification, there is a natural equivalence
$$
\operatorname{Map}_{\mcc}(H_Q(D),Z)
\simeq
\operatorname{Map}_{\operatorname{Fun}(NJ,\mcc)}(D,\Delta Z),
$$
where the arguments now denote the localized objects. This is the colimit adjunction, so uniqueness of left adjoints identifies the localized functor with $\operatorname{colim}_{NJ}$, compatibly with the adjunction.
:::

## Named shapes {#sec-named-shapes}

Each standard construction is the limit or colimit of a diagram of a specific shape [@Rie16, Definitions 3.1.9–3.1.23; @Mac98, §III.3–4].

| Shape $J$ | Limit | Colimit |
| --- | --- | --- |
| empty | terminal object | initial object |
| discrete on a set $I$ | product $\prod_{i\in I}D_i$ | coproduct $\coprod_{i\in I}D_i$ |
| parallel pair $\bullet\rightrightarrows\bullet$ | equalizer | coequalizer |
| $\bullet\to\bullet\from\bullet$ | pullback | — |
| $\bullet\from\bullet\to\bullet$ | — | pushout |
| $\omega^{\opop}$ | inverse limit of a tower | — |
| $\omega$ | — | colimit of a sequence |

A cone over the empty diagram is an object with no further data, so the category of such cones is $\mcc$ itself and the limit is a terminal object of $\mcc$ [@Mac98, §III.4].
A cone over a parallel pair $f,g\colon A\to B$ is determined by a single morphism $a\colon C\to A$ with $fa=ga$, its leg at $B$ being the common composite [@Rie16, Definition 3.1.13].

::: {.definition #def:pullback-square title="Pullbacks" defines="pullback; $X\times_Z Y$; pushout; $X\amalg_Z Y$"}

For morphisms $f\colon X\to Z$ and $g\colon Y\to Z$, the limit of the diagram they form has apex written $X\times_ZY$ and legs (@def:cone) $p,q$, displayed by the cartesian square

\begin{tikzcd}
X\times_Z Y
  \arrow[r,"q"]
  \arrow[d,"p"']
  \arrow[dr,phantom,very near start,"\lrcorner"] &
Y \arrow[d,"g"]\\
X \arrow[r,"f"'] & Z
\end{tikzcd}

The leg at $Z$ is the common composite $fp=gq$, so a cone (@def:cone) with apex $W$ is a pair $(h\colon W\to X,\;k\colon W\to Y)$ with $fh=gk$, and the universal property is the bijection
$$
\Hom_{\mcc}(W,X\times_ZY)
\;\cong\;
\{(h,k)\;:\;fh=gk\},
$$
natural in $W$ [@Rie16, Definition 3.1.15].
The dual construction, the colimit (@def:limit) of $X\from Z\to Y$, is the pushout $X\amalg_ZY$, displayed by the cocartesian square

\begin{tikzcd}
Z \arrow[r,"g"] \arrow[d,"f"'] &
Y \arrow[d,"i_Y"]\\
X \arrow[r,"i_X"']
  \arrow[ur,phantom,very near end,"\ulcorner"] &
X\amalg_Z Y
\end{tikzcd}

:::

## Shape categories {#sec-shape-categories}

::: {.definition #def:preorder-category title="Preorders and thin categories" defines="preorder; poset"}

A *preorder* is a category $P$ with at most one morphism $p\to p'$ for each pair of objects.
Writing $p\leq p'$ when such a morphism exists gives a reflexive transitive relation on the objects, and every reflexive transitive relation arises this way from a unique preorder.
A preorder is a *poset* when the relation is antisymmetric, so that $p\leq p'$ and $p'\leq p$ imply $p=p'$ [@Mac98, §I.2].
:::


::: {.definition #def:galois-connection title="Antitone Galois connections" defines="antitone Galois connection; Galois connection"}
For posets (@def:preorder-category) $P,Q$, an *antitone Galois connection* consists of order-reversing maps $F\colon P\to Q$ and $G\colon Q\to P$ such that, for every $p\in P$ and $q\in Q$,
$$
q\leq F(p)\quad\Longleftrightarrow\quad p\leq G(q).
$$
Equivalently $F\colon P\to Q^{\opop}$ is left adjoint to $G\colon Q^{\opop}\to P$ [@Mac98, §IV.5, Thm. 1].
:::

The shapes for products, pullbacks, pushouts, and towers are posets.
The parallel pair is not a preorder, since it has two distinct morphisms between the same pair of objects; it is the free category on a graph with two parallel edges.

::: {.definition #def:free-category title="Free categories on graphs" defines="directed graph; underlying graph; free category; insertion"}

A *directed graph* $G$ consists of a set $O$ of vertices, a set $A$ of edges, and functions $\del_0,\del_1\colon A\to O$ assigning to each edge its source and target; a morphism of graphs is a pair of functions commuting with $\del_0$ and $\del_1$.
Every category $\mcc$ has an underlying graph $U\mcc$ with the same objects and morphisms, and this defines $U\colon\mathbf{Cat}\to\mathbf{Grph}$.

The *free category* $F(G)$ on a graph $G$ has the vertices of $G$ as objects and the finite paths (@def:path-connectedness) of $G$ as morphisms, with composition given by concatenation and the empty path at a vertex as its identity.
The insertion $\eta\colon G\to UF(G)$ is universal: every morphism of graphs $G\to U\mcc$ extends along $\eta$ to a unique functor $F(G)\to\mcc$, so that
$$
\adj{\mathbf{Grph}}{\mathbf{Cat}}{F}{U},
\qquad F\dashv U
$$
[@Mac98, §II.7].
:::

::: {.definition #def:presented-category title="Presented categories" defines="presented category"}

Let $G$ be a graph and let $R$ be a set of pairs of parallel paths (@def:path-connectedness) of $G$.
The category presented by $(G,R)$ is the quotient of $F(G)$ by the congruence generated by $R$: its morphisms are the classes of paths under the smallest equivalence (@def:equivalence-of-objects) relation containing $R$ and compatible with composition [@Mac98, §II.8].
A functor out of the presented category is a graph morphism $G\to U\mcc$ whose extension identifies the two sides of each pair in $R$.
:::

In $\mathbf{Cat}$ the walking arrow $[1]$ is the free category on the graph with two vertices and one edge, and the ordinal category $[n]$ of @def:walking-arrow is the free category on the linear graph with $n$ edges; the walking isomorphism is presented by two edges $f,g$ in opposite directions with the relations $gf=\id$ and $fg=\id$.
Each of these represents a functor on $\mathbf{Cat}$: $[0]$ represents the object functor, $[1]$ the morphism functor, and $[n]$ the functor sending a small category to its set of paths of $n$ composable morphisms [@Rie16, Example 2.1.5].
A commutative square is presented by the four-edge square graph with the relation identifying its two paths; the free category on that graph, without the relation, has two distinct morphisms between the opposite corners.

## Existence {#sec-completeness}

::: {.definition #def:complete title="Complete and cocomplete categories" defines="complete category; cocomplete category; bicomplete category; finitely complete; finitely cocomplete"}

$\mcc$ is *complete* when every diagram of small shape has a limit, *cocomplete* when every such diagram has a colimit (@def:limit), and *bicomplete* when both hold.
It is *finitely complete* when every diagram of finite shape has a limit, and *finitely cocomplete* dually.
:::

::: {.theorem #thm:limits-from-products-equalizers title="Limits from products and equalizers"}

Let $\mcc$ have equalizers of all parallel pairs and products indexed by $\operatorname{ob}J$ and $\operatorname{ar}J$.
Then every diagram $D\colon J\to\mcc$ has a limit, namely the equalizer of the two morphisms
$$
f,g\colon\prod_{j\in J}D_j\too\prod_{u\in\operatorname{ar}J}D_{\operatorname{cod}u},
\qquad
p_uf=p_{\operatorname{cod}u},
\quad
p_ug=D(u)\circ p_{\dom u},
$$
with limit cone (@def:limit) $\lambda_j=p_j\circ e$ for the equalizer $e$.
Consequently a category with equalizers and all small products is complete (@def:complete), and a category with a terminal object (@def:initial-terminal), binary products, and equalizers is finitely complete (@def:complete) [@Mac98, §V.2, Theorem 1 and Corollaries 1–2].
:::

::: {.proof}

This is [@Mac98, §V.2, Theorem 1 and Corollaries 1-2].
:::

A terminal object and pullbacks also suffice for finite completeness: the product $X\times Y$ is the pullback of $X\to *\from Y$, and the equalizer of $f,g\colon X\to Y$ is the pullback of $(\id,f)$ and $(\id,g)\colon X\to X\times Y$.
Completeness is a stronger hypothesis than finite completeness, and a small category that is complete is a preorder with all small meets [@Mac98, §V.2, Proposition 3].

## Preservation, reflection, and creation {#sec-preservation}

::: {.definition #def:preserve-reflect-create title="Preservation, reflection, and creation of limits" defines="preservation of limits; reflection of limits; creation of limits"}

Let $F\colon\mcc\to\mcd$ and fix a class of diagrams in $\mcc$.
$F$ *preserves* those limits when the image of a limit cone (@def:limit) over $K$ is a limit cone over $FK$.
$F$ *reflects* them when a cone (@def:cone) over $K$ whose image is a limit cone over $FK$ is already a limit cone.
$F$ *creates* them when, whenever $FK$ has a limit in $\mcd$, some limit cone over $FK$ lifts to a limit cone over $K$, and $F$ reflects those limits.
The dual conditions define preservation, reflection, and creation of colimits (@def:limit) [@Rie16, Definition 3.3.1].

If $F$ creates limits of a class of diagrams and $\mcd$ has those limits, then $\mcc$ has them and $F$ preserves them [@Rie16, Proposition 3.3.3].
:::

## Kan extensions {#sec-kan}

::: {.definition #def:kan-extension title="Right and left Kan extensions" defines="$\mca^{K}$; right Kan extension of $T$ along $K$; left Kan extension"}

Let $K\colon M\to\mcc$ and $T\colon M\to\mca$ be functors, and let $\mca^{K}\colon\mca^{\mcc}\to\mca^{M}$ be the functor given by precomposition with $K$.
A *right Kan extension of $T$ along $K$* is a pair
$$
\bigl(\operatorname{Ran}_KT\in\mca^{\mcc},\quad
\eps\colon(\operatorname{Ran}_KT)\circ K\Rightarrow T\bigr)
$$
that is universal among arrows from $\mca^{K}$ to $T$: every pair $(S,\sigma\colon S\circ K\Rightarrow T)$ factors as $\sigma=\eps\cdot(\alpha K)$ for a unique $\alpha\colon S\Rightarrow\operatorname{Ran}_KT$.
Dually, a *left Kan extension* is a pair $(\operatorname{Lan}_KT,\;\eta\colon T\Rightarrow(\operatorname{Lan}_KT)\circ K)$ universal among arrows from $T$ to $\mca^{K}$ [@Mac98, §X.3].
When these exist for every $T$, they are the adjoints of precomposition:
$$
\adj{\mca^{M}}{\mca^{\mcc}}{\operatorname{Lan}_K}{\mca^{K}},
\qquad
\adj{\mca^{\mcc}}{\mca^{M}}{\mca^{K}}{\operatorname{Ran}_K},
\qquad
\operatorname{Lan}_K\dashv\mca^{K}\dashv\operatorname{Ran}_K .
$$

When the relevant limits exist, the right Kan extension is computed pointwise as
$$
(\operatorname{Ran}_KT)(c)\;=\;\lim\bigl((c\downarrow K)\too M\xrightarrow{\;T\;}\mca\bigr),
$$
the limit over the comma category $(c\downarrow K)$ of @def:comma-category, and dually $(\operatorname{Lan}_KT)(c)$ is the colimit (@def:limit) over $(K\downarrow c)$ [@Mac98, §X.3, Theorem 1 and §X.5].
:::

::: {.theorem #thm:limits-as-kan title="Limits as Kan extensions"}

Let $!\colon J\to\mathbf 1$ be the unique functor to the terminal category (@def:terminal-category).
A functor $\mathbf 1\to\mca$ is an object of $\mca$, and a natural transformation $T\Rightarrow S\circ{!}$ is a cocone under $T$ with nadir the object $S$.
Hence the left Kan extension (@def:kan-extension) $\operatorname{Lan}_{!}T$ is the colimit (@def:limit) of $T$, with its universal transformation the colimit cocone, and dually $\operatorname{Ran}_{!}T$ is the limit of $T$ [@Mac98, §X.7].
:::

::: {.proof}

This is [@Mac98, §X.7].
:::
