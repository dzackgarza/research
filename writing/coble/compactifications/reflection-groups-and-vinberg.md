# Reflection groups, chambers and diagrams {#sec-reflection-groups-and-vinberg}

## Hyperbolic lattices and their polytopes

::: {.definition #def:hyperbolic-model defines="unit hyperboloid model; bb-n-l|$\BB^n_L$; h-v|$H_v$; v-cdot-w|$v\cdot w$; projective-klein-model|projective (Klein) model; hh-n-l|$\HH^n_L$; projective; hyperbolic; initial-hyperbolic|Hyperbolic; hyperbolic plane; parallel; asymptotically parallel" title="The hyperboloid model"}

Let $L$ be a @{term:not:reflection-groups-sign-convention} and $C_L^+$ one connected component of its @{term:not:reflection-groups-sign-convention/positive-cone} $C_L$ (@not:reflection-groups-sign-convention).
The negative of the intersection pairing restricts to a @{term:def:definiteness/positive-definite} metric on the tangent spaces of the unit hyperboloid in $C_L^+$. The associated @{term:def:hyperbolic-model/hyperbolic} $n$-space $\HH^n_L$ admits two standard models.

- the @{term:def:hyperbolic-model}
  $$
  \HH^n_L \definedas \theset{ v\in L_\RR \mid v^2 = 1,\ v\in C_L^+ }
  ;
  $$

- the @{term:def:hyperbolic-model/projective-klein-model}
  $$
  \BB^n_L \definedas \PP(C_L) \subset \PP(L_\RR)
  ,
  $$
  the @{term:def:codomain-of-a-map/image} of the @{term:not:reflection-groups-sign-convention/positive-cone} in @{term:def:projective-morphism-of-schemes}.

In the @{term:def:projective-morphism-of-schemes/projective} model the boundary $\partial\HH^n_L$ is the @{term:def:codomain-of-a-map/image} $\PP(\theset{v\in L_\RR \mid v^2 = 0})$ of the @{term:def:isotropic-subspace/isotropic} @{term:def:closed-cone/cone}, and geodesics [@Car92, Chapter 3, Definition 2.1] are straight line segments.

The @{term:def:hyperbolic-model/hyperbolic} distance between points is recovered from the form: for $v, w\in C_L^+$,
$$
\cosh d\!\qty{[v],[w]} = \frac{\beta_L(v,w)}{\sqrt{v^2\,w^2}}
,
$$
the right-hand side being at least $1$ by the reverse Cauchy--Schwarz inequality on the @{term:not:reflection-groups-sign-convention/positive-cone}, with equality exactly when $[v] = [w]$.
On the unit hyperboloid, where $v^2 = w^2 = 1$, this reads $\cosh d(v,w) = \beta_L(v,w)$.

To a vector $v$ with $v^2 < 0$ we associate the hyperplane $H_v \definedas v^{\perp}\intersect \HH^n_L$.
For linearly independent unit normals $v,w$ (so $v^2=w^2=-1$), put $v\cdot w \definedas \beta_L(v,w)$. The relative position of the distinct hyperplanes is determined by $|v\cdot w|$ (cf. [@Bog23, §3.1], with the opposite sign of the form):

- $|v\cdot w| < 1$: the hyperplanes intersect in the interior of $\HH^n_L$; their smaller unoriented angle $\theta$ satisfies $\cos\theta=|v\cdot w|$;

- $|v\cdot w| = 1$: the hyperplanes are @{term:def:hyperbolic-model/asymptotically-parallel}, meeting at an ideal point of the boundary $\partial\HH^n_L$;

- $|v\cdot w| > 1$: the hyperplanes are ultraparallel (divergent), at distance $d$ with $\cosh d=|v\cdot w|$.
:::

::: {#fig-hyperbolic-parallelism-sketch .figure}
![](/rendered/ultraparallel.jpg){fig-alt="Two configurations of disjoint geodesics in the disc"}

Ultraparallel geodesics have a common perpendicular in the @{term:def:hyperbolic-model/hyperbolic-plane}; asymptotically @{term:def:coxeter-vinberg-diagram/parallel} geodesics meet only at an ideal point. The original sketch shows both in the disc and half-plane models.
:::

::: {#not:hyperbolic-polytope-setting .notation defines="$C_L^+$; hh-n-l|$\HH^n_L$; mirror; h-v|$H_v$; mirrors|mirrors" title="The ambient hyperbolic space and its walls"}

Throughout, $L$ is a @{term:not:reflection-groups-sign-convention} of @{term:def:signature} $(1,n)$, @{term:not:hyperbolic-polytope-setting} is a fixed component of its @{term:not:reflection-groups-sign-convention/positive-cone}, and $\HH^n_L$ is the associated @{term:def:hyperbolic-model/hyperbolic} $n$-space of @def:hyperbolic-model.
Roots are negative-definite directions, so a @{term:not:hyperbolic-polytope-setting/mirror} $H_v = v^{\perp}\intersect\HH^n_L$ is nonempty exactly when $v^2 < 0$.
:::

## Hyperplanes and reflections

::: {.definition #def:closed-half-space title="Closed half-space" defines="closed half-space; open half-space; closed-half-spaces|closed half-spaces"}

Let $V$ be a real vector space and $f\colon V\to\RR$ a nonzero linear functional.
The @{term:def:closed-half-space} of $f$ is $\theset{x\in V \mid f(x)\geq 0}$, and the @{term:def:closed-half-space/open-half-space} of $f$ is $\theset{x\in V\mid f(x)>0}$.
The @{term:def:closed-half-space} is the union of the @{term:def:closed-half-space/open-half-space} with the hyperplane $\ker f$.
On a @{term:def:euclidean-structure/euclidean-space} with $f=(\,\cdot\,,\alpha)$ for a nonzero $\alpha$, the @{term:def:closed-half-space} is the union $H_\alpha\union A_\alpha$ of the hyperplane $H_\alpha=\alpha^{\perp}$ with the @{term:def:closed-half-space/open-half-space} $A_\alpha=\theset{\lambda\mid(\lambda,\alpha)>0}$ [@Hum90, §1.12].
:::

::: {.definition #def:reflection-group title="Reflection group" defines="reflection group; reflection of a euclidean space; reflection-groups|reflection groups; reflection|reflection; reflections"}

Let $V$ be a @{term:def:euclidean-structure/euclidean-space}.
A @{term:def:reflection-group/reflection} of $V$ is a linear operator $s$ that sends some nonzero vector $\alpha$ to $-\alpha$ and fixes pointwise the hyperplane $H_\alpha$ @{term:def:orthogonal-complement/orthogonal} to $\alpha$ [@Hum90, §1.1].
A @{term:def:reflection-group} is a @{term:def:group/group} of isometries generated by @{term:def:reflection-group/reflections}.
In the @{term:def:hyperbolic-model/hyperbolic} space @{term:def:hyperbolic-model/hh-n-l} and in @{term:def:euclidean-structure/euclidean-space}, a @{term:def:reflection-group/reflection} is the @{term:def:reflection-group/reflection} in a hyperplane, and a discrete @{term:def:group/group} of motions generated by such @{term:def:reflection-group/reflections} is a discrete @{term:def:reflection-group}&#32;[@Vin67, §1].
:::

::: {.definition #def:complete-mirror-arrangement title="Complete mirror arrangement" defines="complete mirror arrangement; mirror of a reflection"}

Let $\Gamma$ be a @{term:def:reflection-group}.
The @{term:not:hyperbolic-polytope-setting/mirror} of a @{term:def:reflection-in-a-vector/reflection} in $\Gamma$ is the hyperplane that it fixes pointwise.
The @{term:def:complete-mirror-arrangement} of $\Gamma$ is the set of @{term:not:hyperbolic-polytope-setting/mirrors} of all @{term:def:reflection-in-a-vector/reflections} belonging to $\Gamma$ [@Vin75, §1].
:::

::: {.definition #def:fundamental-domain title="Fundamental domain" defines="fundamental domain; strict fundamental domain; fundamental-domains|fundamental domains"}

Let a @{term:def:group/group} $\Gamma$ act properly discontinuously on a metric space $X$.
A subset $R\subseteq X$ is a @{term:def:fundamental-domain} for $\Gamma$ if $\gamma R\intersect R=\emptyset$ for every $\gamma\neq\mathrm{id}$ in $\Gamma$, and $\Union_{\gamma\in\Gamma}\overline{\gamma R}=X$ [@Ser05, Definition 5.1].
Then the @{term:def:closed-subset/closed-set} $\overline{R}$ meets every $\Gamma$-orbit.
A @{term:def:closed-subset/closed-set} $D\subseteq X$ is a @{term:def:fundamental-domain/strict-fundamental-domain} when every $\Gamma$-orbit meets $D$ in exactly one point [@Hum90, §1.12].
:::

## Reflections in a lattice

::: {.definition #def:reflection title="The full integral reflection group" defines="full reflection group; w-r-l|$W_r(L)$; reflection group; reflection groups; full reflection groups; initial-reflection-groups|Reflection groups"}
For a @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} integral @{term:def:lattice/lattice} $L$, its @{term:def:reflection} is
$$
W_r(L)\definedas\generators{ s_v\mid v\in L,\ v^2<0,\ s_v\in\Orth(L)}\leq\Orth(L),
$$
where $s_v$ denotes the @{term:def:reflection-in-a-vector/reflection} of @def:reflection-in-a-vector restricted to $L$ when integral [@Ale22, §2].

More generally, a @{term:def:reflection/reflection-group} in $\Orth(L)$ is a subgroup generated by @{term:def:reflection-in-a-vector/reflections} in $\Orth(L)$. The choice of negative @{term:not:lattice-basic-invariants/norms} in $W_r(L)$ fixes which @{term:def:reflection-in-a-vector/reflections} enter that particular subgroup.
:::

::: {.proposition #prop:primitive-root-integrality title="Integrality of a reflection in a primitive vector"}
For a @{term:def:saturation/primitive} anisotropic vector $v$ of a @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} integral @{term:def:lattice/lattice} $L$,
$$
s_v\in\Orth(L)\quad\Longleftrightarrow\quad 2\beta_L(v,L)\subseteq v^2\ZZ.
$$
:::

::: {.proof proves="prop:primitive-root-integrality"}
Apply @prop:reflection-integrality with $R=\ZZ$. The @{term:def:codomain-of-a-map/image} of the linear functional $x\mapsto\beta_L(x,v)$ is precisely $\beta_L(v,L)$, and the primitive-vector hypothesis is the @{term:def:saturation/primitive} rank-one embedding hypothesis in that proposition.
:::

## Roots and $k$-roots

::: {.definition #def:k-root title="Roots of specified norm" defines="$(-k)$-root"}
For an integer $k>0$, a @{term:def:k-root} of a @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} integral @{term:def:lattice/lattice} $L$ is a @{term:def:saturation/primitive-vector} $v\in L$ with $v^2=-k$ and $s_v\in\Orth(L)$.
:::

::: {.definition #def:k-reflection-group title="The reflection group of a specified norm" defines="$k$-reflection group; w-k-l|$W^{(k)}(L)$"}
The @{term:def:k-reflection-group} $W^{(k)}(L)$ is the subgroup of $\Orth(L)$ generated by the @{term:def:reflection-in-a-vector/reflections} in the $(-k)$-roots of @def:k-root.
:::

::: {.proposition #prop:full-reflection-group-by-norm title="Generation by the norm-specific reflection groups"}
The full integral @{term:def:reflection-group} of @def:reflection is generated by the subgroups $W^{(k)}(L)$ for $k>0$.
:::

::: {.proof proves="prop:full-reflection-group-by-norm"}
Every nonzero negative-norm @{term:def:lattice/lattice} vector is an integer multiple of a @{term:def:saturation/primitive-vector} on the same rational line. The @{term:def:reflection-in-a-vector/reflection} formula of @def:reflection-in-a-vector is unchanged by nonzero scaling, so every integral negative-norm @{term:def:reflection-in-a-vector/reflection} is [represented]{.other-sense} by a @{term:def:saturation/primitive-vector} of some negative integral @{term:not:lattice-basic-invariants}. The reverse inclusion follows from the two definitions.
:::

::: {.definition #def:2elementary-roots title="Short roots of an even 2-elementary lattice" defines="short root; short-roots|short roots"}
For an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} $L$, a @{term:def:2elementary-roots} is a vector of square $-2$.
:::

::: {.definition #def:2elementary-long-root title="Long roots of an even 2-elementary lattice" defines="long root; long-roots|long roots"}
For an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} $L$, a @{term:def:2elementary-long-root} is a @{term:def:saturation/primitive-vector} $v$ with $v^2=-4$ and $\divisibility_L(v)=2$.
:::

Roots are negative-definite directions, a @{term:def:2elementary-roots} having @{term:not:lattice-basic-invariants} $v^2 = -2$ and a @{term:def:2elementary-long-root} (@def:2elementary-roots) @{term:not:lattice-basic-invariants} $v^2 = -4$.

::: {.proposition #prop:root-integrality title="Integrality of the two root types"}
Let $L$ be an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} and $v\in L$ a @{term:def:saturation/primitive-vector} with $v^2\in\{-2,-4\}$. Then $s_v$ is integral if and only if $v$ is a short or @{term:def:2elementary-long-root}. The corresponding formulas are $s_v(x)=x+\beta_L(v,x)v$ and $s_v(x)=x+\tfrac12\beta_L(v,x)v$, respectively.
:::

::: {.proof proves="prop:root-integrality"}
The formulas are those of @def:reflection-in-a-vector. By @prop:primitive-root-integrality, at @{term:not:lattice-basic-invariants} $-2$ integrality is automatic, and at @{term:not:lattice-basic-invariants} $-4$ it is equivalent to [even]{.other-sense} @{term:def:lattice-divisibility/divisibility}. If $d=\divisibility_L(v)$, then $v/d$ belongs to $L^\vee$ and its class in $A_L$ has order exactly $d$: primitivity implies $mv/d\in L$ only when $d\mid m$. Since the @{term:def:metric-dual/discriminant-group} has @{term:def:exponent-of-abelian-group/exponent} at most two, $d$ divides two. Thus [even]{.other-sense} @{term:def:lattice-divisibility/divisibility} is equivalent to $d=2$.
:::

::: {.theorem #thm:2elementary-roots-characterization title="The two root types exhaust the primitive negative roots"}
For an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} $L$ and @{term:def:saturation/primitive} $v\in L$ of negative square, $s_v$ is integral if and only if $v$ is a @{term:def:2elementary-roots} or a @{term:def:2elementary-long-root} (see [@Ale22, §2]).
:::

::: {.proof proves="thm:2elementary-roots-characterization"}
By the order calculation in the proof of @prop:root-integrality, $d=\divisibility_L(v)$ divides two. Integrality implies that $-v^2$ divides $2d$ by @prop:primitive-root-integrality. As $L$ is @{term:def:even-lattice/even} and $v^2<0$, the only possibilities are $v^2=-2$ or $v^2=-4$, the latter requiring $d=2$. The converse is @prop:root-integrality.
:::

## Coxeter matrices and diagrams

::: {.definition #def:coxeter-matrix title="Coxeter matrices" defines="Coxeter matrix; coxeter-matrices|Coxeter matrices"}

Let $S$ be a finite set.
A @{term:def:coxeter-matrix} on $S$ is a @{term:def:form-axioms/symmetric} matrix $M = (m_{st})_{s,t\in S}$ with
$$
m_{ss} = 1,
\qquad
m_{st} = m_{ts} \in \theset{2,3,4,\dots}\unioninfty
\quad (s\neq t)
.
$$
:::

::: {.definition #def:coxeter-diagram title="Coxeter diagrams" defines="Coxeter diagram; Coxeter graph; sigma-m|$\Sigma(M)$; coxeter-graphs|Coxeter graphs; coxeter-diagrams|Coxeter diagrams; irreducible; edge; edges"}
Let $M$ be a @{term:def:coxeter-matrix} on $S$. Its @{term:def:coxeter-diagram} $\Sigma(M)$ is the graph on the vertex set $S$ with an @{term:def:coxeter-diagram/edge} $\theset{s,t}$ whenever $m_{st}\geq 3$, labelled by $m_{st}$ when $m_{st}\geq 4$.

Call the diagram @{term:def:coxeter-diagram/irreducible} if it is connected. We use the same adjective for the associated system.
:::

::: {.definition #def:coxeter-diagram-edge title="Edge of a Coxeter diagram" defines="edge joining vertices of a Coxeter diagram; edge|edge; edges; initial-edges|Edges"}

Let $\Sigma(M)$ be the @{term:def:coxeter-diagram} of a @{term:def:coxeter-matrix} $M=(m_{st})$ on $S$.
For distinct $s,t\in S$, an @{term:def:coxeter-diagram-edge/edge} joins the vertices $s$ and $t$ exactly when $m_{st}>2$, and the @{term:def:coxeter-diagram-edge/edge} is labelled by $m_{st}$.
Vertices with $m_{st}=2$ are not joined [@Hum90, §2.1].
:::

::: {.example #ex:four-generator-coxeter-matrix title="Reading a four-generator Coxeter diagram"}

Let
$$
M=\begin{pmatrix}
1&3&2&4\\
3&1&7&3\\
2&7&1&2\\
4&3&2&1
\end{pmatrix}.
$$
Thus the @{term:def:coxeter-group} $W(M)$ of @def:coxeter-group has involutory generators $r_1,r_2,r_3,r_4$ and pairwise orders
$$
(r_1r_2)^3=(r_1r_3)^2=(r_1r_4)^4
=(r_2r_3)^7=(r_2r_4)^3=(r_3r_4)^2=e.
$$
The missing @{term:def:coxeter-diagram-edge/edges} $1$--$3$ and $3$--$4$ stand for order $2$.
:::

## Coxeter groups and Coxeter polytopes

::: {.definition #def:coxeter-group defines="Coxeter group; w-m|$W(M)$; Coxeter system; rank of a Coxeter system; coxeter-systems|Coxeter systems; coxeter-groups|Coxeter groups; rank; ranks" title="Coxeter groups"}

Let $M = (m_{ij})$ be a @{term:def:coxeter-matrix} on the finite set $S = \theset{s_1,\dots,s_n}$, so that $m_{ii} = 1$ and $m_{ij} = m_{ji}\in\theset{2,3,\dots}\union\theset{\infty}$ for $i\neq j$.
The @{term:def:coxeter-group} of $M$ is the @{term:def:group/group} given by the presentation
$$
W = W(M) = \generators{\, s_1,\dots,s_n \mid s_i^2 = e,\ (s_i s_j)^{m_{ij}} = e \,}
,
$$
the relation $(s_i s_j)^{m_{ij}} = e$ being imposed only when $m_{ij} < \infty$.
The pair $(W,S)$ is the associated @{term:def:coxeter-group/coxeter-system}, of @{term:def:coxeter-group/rank} $\abs{S}$, and $M$ is its @{term:def:coxeter-matrix}.
:::

::: {.definition #def:even-odd-part-reflection-group title="Even and odd parts of a reflection group" defines="even part of a reflection group; odd part of a reflection group; even part; odd part"}

Let $W$ be a finite @{term:def:reflection-group} acting on a real vector space.
The @{term:def:even-odd-part-reflection-group/even-part} $W^{+}$ is the @{term:def:kernel-cokernel} of the determinant: the normal subgroup of elements of determinant $1$ (the rotation subgroup), which are the products of an [even]{.other-sense} number of @{term:def:reflection-in-a-vector/reflections} (see [@Hum90, §2.12 and §5.2]).
If $W$ is nontrivial, $W^+$ has @{term:def:index} $2$ and the @{term:def:even-odd-part-reflection-group/odd-part} is the complementary coset $W\setminus W^{+}$ of elements of determinant $-1$, the products of an [odd]{.other-sense} number of @{term:def:reflection-in-a-vector/reflections}. If $W$ is trivial, its @{term:def:even-odd-part-reflection-group/odd-part} is empty.
:::

::: {.definition #def:coxeter-exponent title="Coxeter elements and exponents" defines="Coxeter element; Coxeter number; Coxeter exponent; exponents of a finite reflection group; coxeter-elements|Coxeter elements; coxeter-numbers|Coxeter numbers; exponents; Coxeter exponents"}

Let $W$ be an @{term:def:coxeter-diagram/irreducible} essential finite @{term:def:reflection-group} (@def:coxeter-group) with simple @{term:def:reflection-in-a-vector/reflections} $s_1,\ldots,s_n$.
A @{term:def:coxeter-exponent} is a product $s_1\cdots s_n$ in some order; all @{term:def:coxeter-exponent/coxeter-elements} are conjugate, and their common order is the @{term:def:coxeter-exponent/coxeter-number} $h$.
Set $\zeta_h=\exp(2\pi i/h)$. The eigenvalues of a @{term:def:coxeter-exponent} are $\zeta_h^{m_1},\ldots,\zeta_h^{m_n}$ with $1\le m_1\le\cdots\le m_n<h$.
The integers $m_i$ are the @{term:def:coxeter-exponent/exponents} of $W$ [@Hum90, §3.16, p. 75, as corrected in the second-printing errata; @Bou08, Ch. V, §6, no. 2, Def. 2].
For another @{term:def:primitive-root-of-unity/primitive} root $\eta=\zeta_h^a$ with $\gcd(a,h)=1$, the eigenvalue labels $r_i\in\{1,\ldots,h-1\}$ satisfying $\eta^{r_i}=\zeta_h^{m_i}$ obey $ar_i\equiv m_i\pmod h$; they need not be the @{term:def:coxeter-exponent/exponents}. Convert the labels to the displayed normalization before using them as @{term:def:coxeter-exponent/coxeter-exponents} or invariant @{term:def:degree-of-polynomial/degrees}.
For $I_2(5)$, the product of the two simple @{term:def:reflection-in-a-vector/reflections} in lines meeting at angle $\pi/5$ is a rotation through $\pm 2\pi/5$, with eigenvalues $\zeta_5,\zeta_5^{-1}$. Its @{term:def:coxeter-exponent/exponents} are $(1,4)$, whereas the increasing labels relative to $\zeta_5^2$ are $(2,3)$.
:::

::: {.definition #def:facet-maximal-face title="Facet of a polytope" defines="maximal face of a polytope; maximal face; facet; facets|facets; edge; edges; initial-facets|Facets"}
Let $P$ be a polytope. A face of $P$ is a set $P\cap\{x:cx=c_0\}$ for a valid inequality $cx\leq c_0$ of $P$; it is proper when it differs from $P$. A @{term:def:facet-maximal-face/maximal-face} of $P$ is a proper face not contained in another proper face. Such a face is a @{term:def:facet-maximal-face/facet}, and the @{term:def:facet-maximal-face/facets} of $P$ are exactly its faces of dimension $\dim P-1$ [@Zie95, §2.1].
A one-dimensional face is an @{term:def:facet-maximal-face/edge}.
:::

::: {.definition #def:coxeter-polytope defines="Coxeter polytope; h-i|$H_i$; Coxeter polytopes" title="Coxeter polytopes"}

A @{term:def:coxeter-polytope} $P$ in $X = \EE^n$, $S^n$, or $\HH^n$ is a polytope such that:

1. each face lies in a hyperplane $H_i \definedas \alpha_i^{\perp}$;

2. the dihedral angles between adjacent faces are $\pi/m_{ij}$ for integers $m_{ij}\geq 2$; and

3. the @{term:def:reflection-group} (@def:group) $W = \generators{ s_{\alpha_i} }$ acts properly discontinuously on $X$ with @{term:def:fundamental-domain} $P$.
:::

## The discriminant locus and Weyl chambers

::: {.definition #def:discriminant-locus defines="discriminant locus; delta-l|$\Delta(L)$; phi-2-l|$\Phi_2(L)$" title="The discriminant locus"}

The @{term:def:discriminant-locus} $\Delta(L)$ is the union of all @{term:not:hyperbolic-polytope-setting/mirrors}, i.e. the hyperplanes @{term:def:orthogonal-complement/orthogonal} to the @{term:def:2elementary-roots/short-roots} $\Phi_2(L) = \theset{ v\in L \mid v^2 = -2 }$:
$$
\Delta(L) \definedas \Union_{v\in\Phi_2(L)} v^{\perp L}
.
$$
:::

::: {.definition #def:weyl-chamber defines="Weyl chamber; simple system of a hyperbolic reflection group; c-l-circ|$C_L^{\circ}$; weyl-chambers|Weyl chambers; simple system; simple systems" title="Weyl chambers"}

The @{term:def:weyl-chamber/weyl-chambers} of $L$ are the connected components of
$$
C_L^{\circ} \definedas C_L \sm \Delta(L)
,
$$
where $C_L$ is the @{term:def:closed-cone/cone} of positive-norm vectors.
A @{term:def:weyl-chamber/simple-system} is a set of roots whose @{term:not:hyperbolic-polytope-setting/mirrors} form the bounding hyperplanes of a single @{term:def:weyl-chamber}, i.e. a @{term:def:fundamental-domain} for the action of the $2$-Weyl @{term:def:group/group} $W^2(L)$ generated by the $(-2)$-reflections.
:::

For a @{term:def:euclidean-structure/euclidean-space} and a @{term:def:weyl-chamber/simple-system} $\Delta$, the set $\theset{\lambda\mid(\lambda,\alpha)\geq 0 \text{ for all }\alpha\in\Delta}$, an intersection of @{term:def:closed-half-space/closed-half-spaces}, is a @{term:def:closed-subset/closed} convex @{term:def:closed-cone/cone} (see [@Hum90, §1.12]).

## Coxeter–Vinberg diagrams

::: {.definition #def:coxeter-vinberg-diagram defines="Coxeter--Vinberg diagram; g-ij|$g_{ij}$; coxeter--vinberg-diagrams|Coxeter--Vinberg diagrams; multiple-or-labeled-lines|multiple (or labeled) lines; thick-bold|thick / bold; dotted; white; black; initial-dotted|Dotted; parallel; initial-white|White; initial-black|Black" title="Coxeter–Vinberg diagrams"}

The @{term:def:coxeter-vinberg-diagram} of a @{term:def:hyperbolic-model/hyperbolic} @{term:def:coxeter-polytope} is a graph whose vertices correspond to the simple roots $r_i$ (equivalently, to the hyperplanes $H_i = r_i^{\perp}$ bounding the fundamental chamber (@def:weyl-chamber)), and whose @{term:def:coxeter-diagram-edge/edges} encode the relative position of the @{term:not:hyperbolic-polytope-setting/mirrors} $H_i, H_j$ through the normalized pairing
$$
g_{ij} \definedas \frac{r_i\cdot r_j}{\sqrt{r_i^2\, r_j^2}},
\qquad
g_{ii}=-1.
$$
With inward normals chosen so that the chamber is given by $r_i\cdot x\geq0$, the off-diagonal entries are nonnegative. Let $m_{ij}=\operatorname{ord}(s_{r_i}s_{r_j})$ be the Coxeter-matrix entries (@def:coxeter-matrix). For $i\neq j$,
$$
g_{ij}=
\begin{cases}
\cos(\pi/m_{ij}), & H_i,H_j\text{ intersect in }\HH^n_L,\\
1, & H_i,H_j\text{ are asymptotically parallel},\\
\cosh d(H_i,H_j), & H_i,H_j\text{ are ultraparallel},
\end{cases}
$$
where $d(H_i,H_j)>0$ in the last case is their distance. In both disjoint cases $m_{ij}=\infty$; the weighted @{term:def:coxeter-vinberg-diagram} retains the distance data absent from the [ordinary]{.other-sense} @{term:def:coxeter-matrix}.

@{term:def:coxeter-diagram-edge/initial-edges} between distinct vertices are drawn according to the following conventions:

- omitted if $m_{ij}=2$ (@{term:def:orthogonal-complement/orthogonal} @{term:not:hyperbolic-polytope-setting/mirrors});

- @{term:def:coxeter-vinberg-diagram/multiple-or-labeled-lines} if $3\leq m_{ij}<\infty$, when the @{term:not:hyperbolic-polytope-setting/mirrors} intersect in the interior of $\HH^n_L$;

- @{term:def:coxeter-vinberg-diagram/thick-bold} if $g_{ij}=1$ (@{term:def:hyperbolic-model/asymptotically-parallel} @{term:not:hyperbolic-polytope-setting/mirrors});

- @{term:def:coxeter-vinberg-diagram/dotted}, with weight $g_{ij}=\cosh d(H_i,H_j)>1$, for ultraparallel @{term:not:hyperbolic-polytope-setting/mirrors}.

For $2$-elementary @{term:def:lattice/lattices}, vertices are drawn @{term:def:coxeter-vinberg-diagram/white} for @{term:def:2elementary-roots/short-roots} ($v^2 = -2$, @def:2elementary-roots) and @{term:def:coxeter-vinberg-diagram/black} for @{term:def:2elementary-long-root/long-roots} ($v^2 = -4$).

Two disjoint @{term:not:hyperbolic-polytope-setting/mirrors} whose closures meet in a point at infinity are asymptotically @{term:def:coxeter-vinberg-diagram/parallel}. We also call the corresponding pair of vertices @{term:def:coxeter-vinberg-diagram/parallel}.
:::

For integral roots, @prop:bond-invariant-rational recovers the relative position of the @{term:not:hyperbolic-polytope-setting/mirrors} from the integer $t=4g_{ij}^2$.

::: {.definition #def:hyperbolic-volume title="Hyperbolic volume" defines="hyperbolic volume"}

The @{term:def:hyperbolic-model/hyperbolic} space @{term:def:hyperbolic-model/hh-n-l} is an oriented Riemannian $n$-manifold, with Riemannian volume form $dV_g$.
The @{term:def:hyperbolic-volume} of a region $\Omega\subseteq\HH^n_L$ with compact closure is $\vol(\Omega)=\int_\Omega dV_g$, the integral of the [characteristic]{.other-sense} function of $\Omega$ against $dV_g$ [@Lee97, Chapter 2, "The Volume Form and Integration"].
:::

::: {.definition #def:hyperbolic-polyhedron title="Hyperbolic polyhedron" defines="hyperbolic polyhedron; hyperbolic polytope"}

A @{term:def:hyperbolic-polyhedron} in @{term:def:hyperbolic-model/hh-n-l} is the intersection of finitely many @{term:def:closed-half-space/closed-half-spaces} of $\HH^n_L$, bounded by hyperplanes, that contains a nonempty open set [@Vin67, §1].
A @{term:def:hyperbolic-polyhedron} has finite @{term:def:hyperbolic-volume} if and only if it is the convex hull of finitely many points, proper or improper; a @{term:def:hyperbolic-polyhedron} of finite volume is a @{term:def:hyperbolic-polyhedron/hyperbolic-polytope}&#32;[@Vin75, §2, item 4].
:::
