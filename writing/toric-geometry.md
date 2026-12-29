---
unit: method
---

# Toric geometry from cones and polytopes {#sec-toric-geometry}

## Affine semigroup charts

All @{term:def:closed-cone/cones} in a fan below are rational and strongly convex.

::: {.definition #def:toric-lattice title="Lattices in toric geometry" defines="lattice; dual lattice; dual; lattices"}
In toric geometry a @{term:def:toric-lattice} is a @{term:def:free-module/free} abelian @{term:def:group/group} $N\simeq\mathbb Z^n$ of finite @{term:def:rank-of-free-module/rank}. Its @{term:def:toric-lattice/dual-lattice} is $M=\operatorname{Hom}(N,\mathbb Z)$, with the pairing $\langle\ ,\ \rangle:M\times N\to\mathbb Z$.
:::

For a rational polyhedral @{term:def:closed-cone/cone} $\sigma\subset N_{\mathbb R}$, put
$$
\sigma^\vee=\{m\in M_{\mathbb R}:\langle m,u\rangle\geq0\text{ for all }u\in\sigma\},
\qquad S_\sigma=\sigma^\vee\cap M,
\qquad U_\sigma=\operatorname{Spec}\mathbb C[S_\sigma].
$$
Gordan's lemma makes $S_\sigma$ @{term:def:module-subcategories}. The monomial $\chi^m$ corresponds to $m\in S_\sigma$, with $\chi^m\chi^{m'}=\chi^{m+m'}$ [@Ful93, §1.2, Prop. 1; @CLS11, Prop. 1.2.17 and Thm. 1.2.18]. A face $\tau=\sigma\cap m^\perp$, with $m\in S_\sigma$, gives the open immersion $U_\tau\simeq (U_\sigma)_{\chi^m}\hookrightarrow U_\sigma$. For a fan $\Sigma$, glue its $U_\sigma$ along these face opens. The result $X_\Sigma$ is a normal toric variety, and its dense @{term:def:split-torus/torus} is $\operatorname{Spec}\mathbb C[M]$ [@Ful93, §1.4 and §2.1].

::: {.definition #def:maximal-cone-of-fan title="Maximal cone of a fan" defines="maximal cone of a fan; maximal cone; maximal-cones|maximal cones"}
Let $\Sigma$ be a fan in $N_{\mathbb R}$. A @{term:def:closed-cone/cone} $\sigma\in\Sigma$ is a @{term:def:maximal-cone-of-fan/maximal-cone} of $\Sigma$ when it is not a proper subset of another @{term:def:closed-cone/cone} of $\Sigma$. Equivalently, $\sigma$ is not a face of another @{term:def:closed-cone/cone} of $\Sigma$, because every face of a @{term:def:closed-cone/cone} of $\Sigma$ is a @{term:def:closed-cone/cone} of $\Sigma$ and a @{term:def:closed-cone/cone} contained in another @{term:def:closed-cone/cone} of $\Sigma$ is a face of it [@CLS11, §4.2, before Prop. 4.2.2].
:::

::: {.definition #def:refinement-coarsening-of-fan title="Refinement and coarsening of a fan" defines="refinement of a fan; coarsening of a fan; strict coarsening; refines|refines; coarsening|coarsening; strict|strict; initial-coarsening|Coarsening; coarsenings"}
Let $\Sigma$ be a fan in $N_{\mathbb R}$. A fan $\Sigma'$ @{term:def:refinement-coarsening-of-fan/refines} $\Sigma$ when every @{term:def:closed-cone/cone} of $\Sigma'$ is contained in a @{term:def:closed-cone/cone} of $\Sigma$ and $|\Sigma'|=|\Sigma|$. Then every @{term:def:closed-cone/cone} of $\Sigma$ is a union of @{term:def:closed-cone/cones} of $\Sigma'$, and $\Sigma$ is a @{term:def:refinement-coarsening-of-fan/coarsening} of $\Sigma'$; the @{term:def:refinement-coarsening-of-fan/coarsening} is @{term:def:refinement-coarsening-of-fan/strict} when $\Sigma\neq\Sigma'$ [@CLS11, §3.3, "Refinements of Fans and Blowups"].
:::

::: {.definition #def:complete-toric-variety title="Complete fan and complete toric variety" defines="complete fan; complete toric variety; complete-toric-varieties|complete toric varieties; complete"}
A fan $\Sigma$ in $N_{\mathbb R}$ is @{term:def:complete-toric-variety/complete} when its support $|\Sigma|=\bigcup_{\sigma\in\Sigma}\sigma$ is all of $N_{\mathbb R}$. A @{term:def:complete-toric-variety/complete-toric-variety} is a toric variety $X_\Sigma$ whose fan $\Sigma$ is @{term:def:complete-toric-variety/complete}. Completeness of $\Sigma$ is equivalent to compactness of $X_\Sigma$ in the classical topology [@CLS11, Def. 3.1.18(c) and Thm. 3.1.19(c); @Ful93, §2.4].
:::

A @{term:def:closed-cone/cone} is *strongly convex* when $\sigma\cap(-\sigma)=\{0\}$. This condition makes $\sigma^\vee$ full dimensional. A @{term:def:closed-cone/cone} is *simplicial* when its rays are linearly independent. It is *[regular]{.other-sense}* when its @{term:def:saturation/primitive} ray generators extend to a @{term:def:based-module} of $N$; the affine toric chart is smooth exactly in this case. Thus full dimension of the @{term:def:toric-lattice/dual} tests strong convexity, while regularity tests smoothness [@CLS11, §§1.2, 3.1].

For a full-dimensional two-dimensional @{term:def:closed-cone/cone} $\sigma=\operatorname{Cone}(v_1,v_2)$, the rows of the inverse of the matrix with columns $v_1,v_2$ give real generators of $\sigma^\vee$ up to positive scale. One must clear denominators and divide each generator to its @{term:def:saturation/primitive} @{term:def:toric-lattice} vector. For example,
$$
\sigma=\operatorname{Cone}((0,1),(2,-1)),\qquad
\sigma^\vee=\operatorname{Cone}((1,2),(1,0)).
$$
For $\sigma=\operatorname{Cone}((0,1),(2,-1))$, the @{term:cons:chamber-integral-data/hilbert-basis} is $(1,0),(1,1),(1,2)$. Hence
$$
\mathbb C[S_\sigma]\simeq\mathbb C[x,y,z]/(y^2-xz).
$$
The surface has an $A_1$ singularity. The @{term:def:toric-lattice/dual} rays alone do not generate this @{term:def:semigroup-monoid}: the interior @{term:def:toric-lattice} point $(1,1)$ is essential. In higher dimension the @{term:def:semigroup-monoid} generators must likewise be found in $\sigma^\vee\cap M$, rather than read only from its extremal rays.

The zero @{term:def:closed-cone/cone} gives the @{term:def:split-torus/torus} $\operatorname{Spec}\mathbb C[M]$. If $\sigma$ is generated by the first $r$ members of a @{term:def:based-module} of $N$, then $U_\sigma\simeq\mathbb A^r\times(\mathbb G_m)^{n-r}$. The open @{term:def:split-torus/torus} of $\mathbb A^1$ is $\operatorname{Spec}\mathbb C[t,t^{-1}]$. The formal disc and its punctured generic @{term:def:base-scheme/fiber} instead use $\operatorname{Spf}\mathbb C[[t]]$ and $\operatorname{Spec}\mathbb C((t))$; these are formal analogues of the affine line and its open @{term:def:split-torus/torus}, with different local geometry.

The ray through $(1,0)$ subdivides the $A_1$ @{term:def:closed-cone/cone} into two [regular]{.other-sense} @{term:def:closed-cone/cones}. Its toric @{term:def:cells/morphism} is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution}.

The three-dimensional @{term:def:closed-cone/cone}
$$
\operatorname{Cone}(e_1,e_2,e_3,e_1+e_2-e_3)
$$
has @{term:def:toric-lattice/dual} @{term:def:semigroup-monoid} generated by $(1,0,0)$, $(0,1,0)$, $(1,0,1)$, and $(0,1,1)$. Their one relation gives the affine quadric threefold
$$
U_\sigma\simeq\operatorname{Spec}\mathbb C[x,y,z,w]/(xw-yz).
$$
This @{term:def:closed-cone/cone} is not simplicial: it has four extremal rays in dimension three. By contrast, every strongly convex two-dimensional @{term:def:closed-cone/cone} is simplicial, though it need not be [regular]{.other-sense}; the resulting affine toric surface singularity is a [cyclic]{.other-sense} quotient singularity [@CLS11, §§1.3, 3.1].

The @{term:def:semigroup-monoid} of $C=\operatorname{Cone}((1,0),(1,4))\subset M_{\mathbb R}$ has @{term:cons:chamber-integral-data/hilbert-basis} $(1,k)$ for $0\leq k\leq4$. Its algebra therefore needs the five monomials $x,xy,xy^2,xy^3,xy^4$. For $C'=\operatorname{Cone}((-2,3),(1,0))$, the @{term:cons:chamber-integral-data/hilbert-basis} is $(-2,3),(-1,2),(0,1),(1,0)$. Consecutive vectors in this list have determinant of absolute value $1$, giving a [regular]{.other-sense} subdivision of the @{term:def:closed-cone/cone}. These examples show why extremal rays alone can miss @{term:def:semigroup-monoid} generators.

## Normalization and finite maps

A @{term:def:cells/morphism} $f:Y\to X$ is *finite* when each affine open $\operatorname{Spec}A\subset X$ has affine @{term:def:codomain-of-a-map/inverse-image} $\operatorname{Spec}B$ with $B$ a finite $A$-module. Having finite @{term:def:base-scheme/fibers} is necessary but insufficient: the open immersion $\mathbb G_m\hookrightarrow\mathbb A^1$ has @{term:def:base-scheme/fibers} of size at most one, yet is not finite. For an @{term:def:irreducible-closed-subset/irreducible} affine variety $X=\operatorname{Spec}A$, its normalization is $\operatorname{Spec}\overline A\to X$, where $\overline A$ is the integral closure of $A$ in its function field. Over $\mathbb C$ this @{term:def:cells/morphism} is finite and birational [@CLS11, §1.3].

For an affine @{term:def:semigroup-monoid} $S$, the normalization of $\mathbb C[S]$ is $\mathbb C[\overline S]$, where $\overline S=\operatorname{Cone}(S)\cap\operatorname{gp}(S)$ is its @{term:def:saturation}. The @{term:def:semigroup-monoid} $S_\sigma=\sigma^\vee\cap M$ is already @{term:def:saturation/saturated}, which explains the normality of the toric charts above. The $A_1$ ring $\mathbb C[x,y,z]/(y^2-xz)$ is normal despite being singular: normalization and resolution perform different operations [@CLS11, §1.3].

## Fans, divisors, and blowups

The torus-invariant prime divisors of a normal toric variety correspond to rays $\rho\in\Sigma(1)$. If $u_\rho$ is the @{term:def:saturation/primitive} generator, the invariant Weil divisor $D=\sum_\rho a_\rho D_\rho$ has associated polyhedron
$$
P_D=\{m\in M_{\mathbb R}:\langle m,u_\rho\rangle\geq-a_\rho\text{ for all }\rho\}.
$$
Its @{term:def:toric-lattice} points @{term:def:index} a @{term:def:based-module} $\{\chi^m:m\in P_D\cap M\}$ of $H^0(X_\Sigma,\mathcal O(D))$ when $D$ is Cartier. A compatible integral linear function on each @{term:def:closed-cone/cone} is the Cartier condition. Set $\psi_D(u_\rho)=-a_\rho$. For a @{term:def:complete-toric-variety}, $D$ is basepoint [free]{.other-sense} exactly when $\psi_D$ is the [minimum]{.other-sense} of its linear pieces, and @{term:def:ample-line-bundle} exactly when this [minimum]{.other-sense} is strictly piecewise linear across every @{term:not:coxeter-polytope-faces}. This is concavity in the usual analytic convention; toric references call it *upper convexity*. Thus arbitrary @{term:def:facet-maximal-face/facet} coefficients do not by themselves make a divisor Cartier or @{term:def:ample-line-bundle} (see [@CLS11, §§4.2, 6.1]).

For any normal toric variety, the invariant divisors present its class @{term:def:group/group}:
$$
M\longrightarrow\operatorname{Div}_T(X_\Sigma)
=\bigoplus_{\rho\in\Sigma(1)}\mathbb ZD_\rho
\longrightarrow\operatorname{Cl}(X_\Sigma)\longrightarrow0,
\qquad m\longmapsto\operatorname{div}(\chi^m)
=\sum_{\rho\in\Sigma(1)}\langle m,u_\rho\rangle D_\rho.
$$
The first map is @{term:def:injective-map/injective} when the ray generators span $N_{\mathbb R}$; otherwise a character can be [invertible]{.other-sense} on all of $X_\Sigma$ and have zero divisor. The matrix of @{term:def:saturation/primitive} ray generators therefore computes the class @{term:def:group/group}, including its @{term:def:torsion-module/torsion} (see [@CLS11, §4.1]).

::: {.definition #def:facet-maximal-face title="Facet of a polytope" defines="maximal face of a polytope; maximal face; facet; facets|facets; edge; edges; initial-facets|Facets"}
Let $P$ be a polytope. A face of $P$ is a set $P\cap\{x:cx=c_0\}$ for a valid inequality $cx\leq c_0$ of $P$; it is proper when it differs from $P$. A @{term:def:facet-maximal-face/maximal-face} of $P$ is a proper face not contained in another proper face. Such a face is a @{term:def:facet-maximal-face/facet}, and the @{term:def:facet-maximal-face/facets} of $P$ are exactly its faces of dimension $\dim P-1$ [@Zie95, §2.1].
A one-dimensional face is an @{term:def:facet-maximal-face/edge}.
:::

For a smooth @{term:def:complete-toric-variety/complete} $n$-dimensional toric variety, the divisor sequence gives
$$
0\longrightarrow M\longrightarrow\mathbb Z^{\Sigma(1)}
\longrightarrow\operatorname{Pic}(X_\Sigma)\longrightarrow0,
\qquad \operatorname{rank}\operatorname{Pic}(X_\Sigma)=|\Sigma(1)|-n.
$$
For a full-dimensional polytope with this normal fan, its rays correspond to the @{term:def:facet-maximal-face/facets} of the polytope. The number of vertices need not equal the number of rays [@Ful93, §1.5 and §3.4; @CLS11, §4.2].

A subdivision of a fan gives a proper toric birational @{term:def:cells/morphism}. In a smooth surface @{term:def:closed-cone/cone} $\operatorname{Cone}(u_1,u_2)$, inserting the ray through $u_1+u_2$ is the [ordinary]{.other-sense} blowup of the torus-fixed point. Inserting the @{term:def:saturation/primitive} ray through a general $a u_1+b u_2$ instead gives a toric weighted blowup, possibly with quotient singularities; it is not generally the [ordinary]{.other-sense} blowup of an ideal written $(x^a,y^b)$ [@CLS11, §3.3]. A @{term:def:complete-toric-variety} is polytopal exactly when it admits a strictly concave integral piecewise-linear support function. Completeness alone does not ensure projectivity in dimensions at least three [@CLS11, §6.1].

For a smooth @{term:def:projective-variety/projective} toric variety with a torus-invariant Kähler form whose cohomology class is integral, the moment-map @{term:def:codomain-of-a-map/image} is a polytope in $M_{\mathbb R}$; after fixing the moment-map translation and prequantum line bundle, this is the polytope of the associated @{term:def:ample-line-bundle/ample-line-bundle}. Its normal fan recovers the toric variety. This gives the symplectic reading of the same polytope used in the integral affine construction (@sec-lagrangian-affine) [@Ful93, §4.2; @CLS11, §12.3].

## Polytopes and polar duality

Let $P\subset M_{\mathbb R}$ be a full-dimensional @{term:def:toric-lattice} polytope. Its *inward* normal @{term:def:closed-cone/cone} at a face $F$ consists of $u\in N_{\mathbb R}$ for which $\langle m,u\rangle$ is minimized on $F$. These @{term:def:closed-cone/cones} form the @{term:def:complete-toric-variety/complete} normal fan $\Sigma_P$. When $0$ lies in the interior, the normal fan is also the fan of @{term:def:closed-cone/cones} over faces of the polar $P^\circ$ defined below. The construction $P\mapsto(X_{\Sigma_P},L_P)$ produces a @{term:def:projective-variety/projective} toric variety with an @{term:def:ample-line-bundle/ample-line-bundle}. Conversely, an @{term:def:ample-line-bundle} invariant Cartier divisor determines a @{term:def:toric-lattice} polytope up to translation [@Ful93, §1.5 and §3.4; @CLS11, Prop. 6.1.10].

The normalized @{term:def:toric-lattice} volume is $\operatorname{Vol}_M(P)=n!\operatorname{vol}_{\mathrm{Eucl}}(P)$, where a fundamental @{term:def:toric-lattice} parallelepiped has @{term:def:euclidean-structure/euclidean} volume $1$. The @{term:def:intersection-number-divisor-curve/intersection-number} is $L_P^n=\operatorname{Vol}_M(P)$ [@Ful93, §5.3]. For $\mathbb P^2$, the standard simplex $\Delta_2=\operatorname{Conv}(0,e_1,e_2)$ has normalized area $1$ and gives $\mathcal O(1)$. Its dilation $3\Delta_2$ has normalized area $9$ and gives $\mathcal O(3)=-K_{\mathbb P^2}$.

The square polytope of $(\PP^1\times\PP^1,\OO(1,1))$ gives a simple toric degeneration. In $\PP^3\times\AA^1$ take the family
$$
\mathcal Q=\{xy=tzw\},
$$
with $t$ the coordinate on $\AA^1$. For $t\ne0$ this is a smooth quadric, hence $\PP^1\times\PP^1$ with its Segre @{term:def:numerical-polarization/polarization}. At $t=0$ it is the union of the planes $\{x=0\}$ and $\{y=0\}$, meeting along the line $\{x=y=0\}$. Cutting the square along the diagonal joining the @{term:def:toric-lattice} points for $z$ and $w$ gives two unit triangles, the polytopes of the two polarized plane components. The common diagonal records their double line.

Assume $0\in\operatorname{int}(P)$. Our polar convention is
$$
P^\circ=\{u\in N_{\mathbb R}:\langle m,u\rangle\geq-1
\text{ for every }m\in P\}.
$$
The polytope $P$ is *reflexive* if $P^\circ$ is a @{term:def:toric-lattice} polytope. Equivalently, every @{term:def:facet-maximal-face/facet} has equation $\langle m,u_F\rangle=-1$ for a @{term:def:saturation/primitive} inward normal $u_F\in N$, and $P^\circ=\operatorname{Conv}\{u_F\}$. A face $F$ of dimension $i$ corresponds to a face of $P^\circ$ of dimension $n-1-i$. The origin is the unique interior @{term:def:toric-lattice} point of a reflexive polytope [@CLS11, §8.3].

The anticanonical divisor on $X_\Sigma$ is $-K_X=\sum_{\rho\in\Sigma(1)}D_\rho$. Therefore $X$ is Gorenstein Fano exactly when its anticanonical polytope $P_{-K_X}$ is reflexive and $\Sigma$ is its normal fan [@CLS11, Thm. 8.3.4]. Smoothness is a separate condition: every @{term:def:maximal-cone-of-fan/maximal-cone} of $\Sigma$ must be [regular]{.other-sense}. There are sixteen reflexive polygons up to @{term:def:toric-lattice} [equivalence]{.other-sense}, and five give smooth toric @{term:def:degree-of-del-pezzo-surface/del-pezzo-surfaces}: $\mathbb P^2$, $\mathbb P^1\times\mathbb P^1$, and blowups of $\mathbb P^2$ at one, two, or three torus-fixed points [@CLS11, §8.3].

The Batyrev–Borisov construction extends reflexive-polytope duality
from anticanonical hypersurfaces to certain Calabi–Yau @{term:def:complete-intersection-variety/complete-intersections} in Gorenstein toric Fano varieties. A @{term:def:nef-cone/nef} partition
decomposes the anticanonical divisor into @{term:def:nef-cone/nef} summands; the @{term:def:toric-lattice/dual}
partition defines the [mirror]{.other-sense} family. The [mirror]{.other-sense} relation exchanges
appropriate @{term:def:polarized-integral-vhs/hodge-numbers}, with stringy @{term:def:polarized-integral-vhs/hodge-numbers} used when the
ambient or complete-intersection models are singular. In Calabi–Yau
dimension $d$ the expected smooth relation is
$h^{p,q}(X)=h^{d-p,q}(X^\vee)$. This is a statement about paired
families and @{term:def:polarized-integral-vhs/hodge-numbers}, rather than a [canonical]{.other-sense} @{term:def:isomorphism-of-objects/isomorphism}
between the deformation spaces of two specified varieties [@BN07].

For $\mathbb P^n$, the anticanonical polytope is $(n+1)\Delta_n-\sum_{i=1}^n e_i$. Its normal fan gives $\mathbb P^n$. In dimension four, a general anticanonical hypersurface is a quintic Calabi–Yau threefold. In dimension two, the polytope is the triangle $3\Delta_2-e_1-e_2$, with polar $\operatorname{Conv}(e_1,e_2,-e_1-e_2)$ after a suitable identification of the @{term:def:toric-lattice/dual-lattice}. For a smooth degree-$d$ hypersurface $D\subset\mathbb P^n$, @{term:not:divisor-adjunction/adjunction} gives $K_D=(d-n-1)H|_D$; hence $-K_D$ is @{term:def:ample-line-bundle} when $d<n+1$, while $d=n+1$ gives trivial @{term:def:canonical-bundle}. For $n\geq2$ this is the Calabi–Yau [degree]{.other-sense}.

The triangle $\operatorname{Conv}((0,1),(1,0),(-1,-1))$ is reflexive. Replacing $(0,1)$ by $(0,2)$ gives a @{term:def:toric-lattice} triangle with the origin still interior but with a @{term:def:facet-maximal-face/facet} at @{term:def:toric-lattice} distance $2$; its polar has a nonintegral vertex, so it is not reflexive. Reflexivity does not imply smoothness: for $P=\operatorname{Conv}((-1,-1),(-1,1),(1,0))$, the @{term:def:saturation/primitive} inward @{term:def:facet-maximal-face/facet} normals are $(1,0),(-1,-2),(-1,2)$. The two normals meeting at $(1,0)$ have determinant of absolute value $4$, so that toric affine chart is singular. A @{term:def:toric-lattice} point in the interior of a polytope @{term:def:facet-maximal-face/edge} alone is not a smoothness test [@CLS11, §§2.4, 8.3].

The anticanonical polytope of $\mathbb P^2$ and its reflexive polar are the triangle $3\Delta_2-e_1-e_2$ and $\operatorname{Conv}(e_1,e_2,-e_1-e_2)$ described above.

A normal toric variety is *Gorenstein* exactly when its @{term:def:canonical-bundle/canonical-divisor} $K_X$ is Cartier. A Fano variety has @{term:def:ample-line-bundle} $-K_X$. A smooth Fano curve is $\mathbb P^1$. In dimension three there are eighteen smooth toric Fano varieties up to @{term:def:isomorphism-of-objects/isomorphism}, as classified by [@Bat82]. The Mori program studies the contractions and flips detected by $K_X$ and its intersections with curves; in the toric setting, these operations can be read from changes to the fan [@CLS11, Ch. 15].

For the reflexive square $P=[-1,1]^2$, the polar is the diamond $P^\circ=\operatorname{Conv}((1,0),(0,1),(-1,0),(0,-1))$. More generally, for a face $F\subset P$ its inward normal @{term:def:closed-cone/cone} is
$$
\sigma_F=\operatorname{Cone}\{p-f:p\in P,\ f\in F\}^{\vee}.
$$
This is the @{term:def:toric-lattice/dual} of the @{term:def:closed-cone/cone} of directions from $F$ into $P$.

## Toric models of anticanonical pairs

::: {.definition #def:maximally-degenerate-family title="Maximally degenerate family" defines="maximally degenerate family; maximally degenerate; maximal degeneration"}
Let $\pi:X\to\Delta$ be a degeneration of $d$-dimensional varieties with unipotent monodromy $T$ on the @{term:def:fiber-cofiber} cohomology $H^d(X_s;\mathbb Q)$, and put $N=\log T$. The monodromy weight filtration of $N$ is the weight filtration of the limit mixed Hodge structure, and $N^{d+1}=0$. The family is @{term:def:maximally-degenerate-family/maximally-degenerate} when this filtration has [maximal]{.other-sense} [length]{.other-sense}, that is, when $N^d\neq0$ [@CK99, §5.2, remarks after Def. 5.2.2]. For a degeneration of @{term:def:k3-surface/k3-surfaces} ($d=2$), this is Type III: $N^2\neq0$ and $H^2=W_4\supset W_2\supset W_0$ with $W_0=\operatorname{Im}N^2$ of dimension one [@FS86, §1]. For a degeneration of principally polarized abelian varieties, it is the condition $W_{-2}=W_{-1}$ on the limit mixed Hodge structure [@EFS25, Def. 2.13].
:::

A Type III Kulikov component is an @{term:def:anticanonical-pair} $(V,D)$: $K_V+D\sim0$. A @{term:def:toric-model-anticanonical} is a span
$$
(V,D)\longleftarrow(V',D')\longrightarrow(\bar V,\bar D),
$$
with corner blowups on the left and interior blowups from a toric boundary on the right (@def:toric-model-anticanonical). A corner blowup at a boundary node has $K_{V'}=\pi^*K_V+E$ and reduced boundary $D'=\pi^*D-E$, since the @{term:def:strict-transform} is $\pi^*D-2E$ and the exceptional curve joins the cycle. An interior blowup at a smooth boundary point has the same @{term:def:canonical-bundle/canonical} formula and @{term:def:strict-transform/strict} boundary $D'=\pi^*D-E$. In both cases $K_{V'}+D'=\pi^*(K_V+D)$. The interior blowup adds one unit of @{term:def:charge}; the corner blowup [preserves]{.other-sense} it (@prop:charge-under-blowup). These operations supply the local pieces of the @{term:def:singular-integral-affine-surface/integral-affine-sphere} in @sec-integral-affine-geometry.

A [regular]{.other-sense} @{term:def:lagrangian/initial-lagrangian} @{term:def:base-scheme/fiber} of the corresponding almost toric fibration is a two-torus; a simple focus-focus @{term:def:base-scheme/fiber} is a pinched [torus]{.other-sense} (@sec-lagrangian-affine). On the [mirror]{.other-sense} side, the @{term:def:dual-complex} of a Type III Kulikov @{term:def:base-scheme/fiber} is an @{term:def:singular-integral-affine-surface/integral-affine-sphere} of total @{term:def:charge} $24$ (@sec-type-iii-ias). The affine @{term:def:singular-integral-affine-surface/sphere} also records the global gluing of the anticanonical components.
