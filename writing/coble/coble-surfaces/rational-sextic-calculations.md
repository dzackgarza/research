# Rational Sextic Calculations

::: {.lemma #lem:rational_sextic_ten_nodes title="The ten nodes of a rational sextic"}

Let $C \subset \PP^2$ be an @{term:def:irreducible-closed-subset/irreducible} sextic curve with at worst $A_1$ singularities.
Then $C$ is a rational curve if and only if it has exactly ten $A_1$ singularities.
:::

::: {.proof proves="lem:rational_sextic_ten_nodes"}

Let $\nu\colon\widetilde C\to C$ be the normalization. For an integral plane curve of @{term:def:degree-of-plane-pencil/degree} $d$, the plane genus formula gives $p_a(C)=(d-1)(d-2)/2$. The @{term:def:kernel-cokernel/cokernel} of $\OO_C\to\nu_*\OO_{\widetilde C}$ has [length]{.other-sense} $\delta_p$ at each singular point $p$. Taking Euler [characteristics]{.other-sense} gives
$$
g(\widetilde C)=p_a(C)-\sum_{p\in C^{\rm sing}}\delta_p.
$$
A node contributes one. Thus a sextic with $n$ nodes and no other singularities has [arithmetic]{.other-sense} genus $10$ and normalization of genus $10-n$. Over $\CC$ the normalization is rational exactly when this genus is zero [@stacks-0CE0].
:::

::: {.proposition #prop:coble-canonical-class title="Canonical class of the blowup of the ten nodes"}

Let $W\subset \PP^2$ be an @{term:def:irreducible-closed-subset/irreducible} sextic whose singular points are exactly ten $A_1$ singularities $p_1, \ldots, p_{10}$.
Let $\pi\colon S\to\PP^2$ be the blowup of $p_1, \ldots, p_{10}$, with geometric @{term:def:based-module} $e_0, \ldots, e_{10}$ as in @prop:blowup-geometric-basis, and let $C$ be the @{term:def:strict-transform/proper-transform} of $W$.
Then
$$
K_S = -3e_0 + \Sum_{k=1}^{10} e_k,
\qquad
K_S^2 = -1,
\qquad
C \sim 6e_0 - 2\Sum_{k=1}^{10} e_k = -2K_S
.
$$
The surface $S$ is a @{term:def:coble-surface} (see [@DK13, §3]).
Coble studied the sets of ten nodes of rational sextics in [@Cob19].

:::

::: {.proof proves="prop:coble-canonical-class"}

The formula for $K_S$ is @prop:blowup-geometric-basis (2).
By @prop:blowup-geometric-basis (1),
$$
K_S^2 = 9e_0^2 + \Sum_{k=1}^{10} e_k^2 = 9 - 10 = -1
.
$$
An $A_1$ singularity of a plane curve is a double point, so $W$ has multiplicity $2$ at each $p_k$.
The points $p_k$ are distinct points of $\PP^2$, so each blowup is an @{term:def:isomorphism-of-objects/isomorphism} near the other points, and the @{term:def:strict-transform/proper-transform} of $W$ still has multiplicity $2$ at each point blown up later.
By [@Har77, V.3.6], the @{term:def:pullback-square} of a curve under the blowup of a point of multiplicity $r$ on it is its @{term:def:strict-transform/proper-transform} plus $r$ times the exceptional curve.
Applied ten times, with $W\sim 6h$ for the class $h$ of a line [@Har77, II.6.4], this gives $6e_0 = C + 2\Sum_{k=1}^{10} e_k$ in $\Pic(S)$, so $C \sim 6e_0 - 2\Sum_k e_k = -2K_S$.

:::

::: {.proposition #prop:antibicanonical-curve title="Invariants of an antibicanonical curve"}

Let $S$ be a @{term:def:coble-surface} of K3 type with $K_S^2 = -1$, and let $C\in\abs{-2K_S}$ be an integral curve.
Then $C$ is a smooth rational curve and $C^2 = -4$.

:::

::: {.proof proves="prop:antibicanonical-curve"}

By [@Har77, V Ex. 1.3(a)], $2p_a(C) - 2 = C\cdot(C + K_S)$.
With $C \sim -2K_S$ this gives
$$
p_{a}(C)=1+\frac{1}{2}\qty{ C^{2}+C \cdot K_{S} } = 1 + \frac12\qty{4K_S^2 - 2K_S^2} = 1+K_{S}^{2}=0
.
$$
An integral @{term:def:projective-variety/projective} curve with $p_a = 0$ is [nonsingular]{.other-sense} and isomorphic to $\PP^1$ [@Har77, IV Ex. 1.8(b)].
Finally $C^2 = 4K_S^2 = -4$.

:::

::: {.proposition #prop:coble-period-domain title="The period domain of Coble surfaces"}

Let $C\iscontainedin\PP^2$ be an @{term:def:irreducible-closed-subset/irreducible} plane sextic with ten nodes $p_1, \ldots, p_{10}$, let $S$ be the blowup of $\PP^2$ at $p_1, \ldots, p_{10}$, and let $X$ be the double cover of $S$ branched along the @{term:def:strict-transform/proper-transform} of $C$.
Let $E_0$ be the @{term:def:pullback-of-divisor/pullback} to $X$ of a line in $\PP^2$, and let $E_1, \ldots, E_{10}$ be the @{term:def:codomain-of-a-map/inverse-images} in $X$ of the exceptional curves over $p_1, \ldots, p_{10}$.

1. $X$ is a @{term:def:k3-surface/k3-surface}, and the classes $e_0, e_1, \ldots, e_{10}$ of $E_0, E_1, \ldots, E_{10}$ span a sublattice of $\Pic(X)$ isometric to
$$
S_\Co \definedas \generators{2}\oplus \generators{-2}^{10} = \latI_{1, 10}(2) = (11, 11, 1)_1 \cong \generators{-2} \oplus E_{10}(2)
.
$$
The @{term:def:lattice/lattice} $S_\Co$ is $2$-elementary of @{term:def:signature} $(1, 10)$ with $A_{S_\Co}\cong(\bZ/2\bZ)^{11}$ [@DK13, §3].
2. The @{term:def:orthogonal-complement/orthogonal-complement} of this sublattice in $H^2(X,\ZZ)\cong\lkt$ is a $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(2, 9)$ with discriminant form $-q_{S_\Co}$ [@DK13, §3; @Nik80, Cor. 1.6.2, printed p. 112]. Its @{term:def:isomorphism-of-objects/isomorphism} class is determined by $-q_{S_\Co}$ [@DK13, §3; @Nik80, Thm. 3.6.2, printed p. 144], so
$$
T_\Co \definedas S_\Co^{\perp \lkt} = (11, 11, 1)_2 \cong \generators{2} \oplus E_{10}(2)
.
$$
:::

::: {.proof proves="prop:coble-period-domain"}
The @{term:def:strict-transform/proper-transform} of the sextic is a smooth rational member of $\abs{-2K_S}$.
There is no cubic through the ten nodes by Bézout, and the negative square of the @{term:def:strict-transform} makes it the unique anti-bicanonical member.
Thus @prop:coble-canonical-cover gives the @{term:def:k3-surface/k3-surface}.
@{term:def:pullback-of-divisor/initial-pullback} doubles the diagonal intersection matrix of the line and the ten exceptional classes, so the @{term:def:metric-dual/discriminant-group} and @{term:def:signature} follow immediately.
Before scaling, the @{term:def:characteristic-vector} $K_S$ has square $-1$ and @{term:def:lattice-split/splits} off with @{term:def:even-lattice/even} unimodular complement $E_{10}$.

The invariant integral @{term:def:lattice/lattice} of this @{term:def:endomorphism-monoid/involution} is @{term:def:saturation/primitive}.
It is algebraic since the holomorphic two-form is anti-invariant.
Its one fixed rational curve gives $r=a=11$ by @prop:nikulin-fixed-locus.
It contains $S_\Co$ of the same @{term:def:rank-of-free-module/rank} and discriminant order, so equality holds.
Its perpendicular thus has opposite discriminant form by [@Nik80, Corollary 1.6.2].
The @{term:def:signature} is $(2,9)$ and the parity invariant is one.
The @{term:def:definiteness/indefinite} $2$-elementary classification [@Nik80, Theorem 3.6.2] identifies it with $\generators{2}\oplus E_{10}(2)$, which has exactly these invariants.
:::

::: {.example #ex:explicit-ten-nodal-sextic title="An explicit ten-nodal sextic and its K3 cover"}

Over $\CC$, consider the @{term:def:codomain-of-a-map/image} of $\PP^1$ under the degree-six forms
$$
\begin{aligned}
f_0&=s^6+s^5t+2s^4t^2+3s^3t^3+2s^2t^4+st^5+t^6,\\
f_1&=2s^6+3s^5t+s^4t^2+2s^3t^3+3s^2t^4+st^5+2t^6,\\
f_2&=3s^6+2s^5t+3s^4t^2+s^3t^3+2s^2t^4+3st^5+t^6.
\end{aligned}
$$
:::

::: {.proposition #prop:explicit-sextic-nodes-and-k3-cover title="The ten nodes and the lattices of the double cover"}
The reduced @{term:def:codomain-of-a-map/image} $W$ of the parametrization in @ex:explicit-ten-nodal-sextic is an @{term:def:irreducible-closed-subset/irreducible} rational sextic with exactly ten @{term:def:nodal-curve/ordinary-nodes}. Its equation is $F=\sum_{i+j+k=6}a_{ijk}x^iy^jz^k$, where for $k=0,\ldots,6$ the following rows give $a_{6-k-j,j,k}$ in increasing order of $j$:
$$
\begin{array}{c|rrrrrrr}
k&\multicolumn{7}{c}{a_{6-k-j,j,k}}\\\hline
0&19783&-277523&1236290&-1155576&608968&-195808&26447\\
1&205052&-1702068&1686557&-1099558&366024&-45478\\
2&584140&-622975&609573&-130204&8334\\
3&3528&-73520&-118908&15408\\
4&-16747&89450&2144\\
5&-14520&-9276\\
6&2732
\end{array}
$$
The @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} $X$ of the double plane $w^2=F(x,y,z)$ is a @{term:def:k3-surface/k3-surface}. The @{term:def:pullback-of-divisor/pullbacks} of a line and the ten exceptional curves on the blowup of the nodes span a @{term:def:saturation/primitive} @{term:def:lattice/lattice} in $\Pic(X)$ isometric to
$S_\Co\cong\generators{-2}\oplus E_{10}(2)$, whose @{term:def:orthogonal-complement/orthogonal-complement} in $H^2(X,\bZ)$ is $T_\Co\cong\generators{2}\oplus E_{10}(2)$.

:::

::: {.proof proves="prop:explicit-sextic-nodes-and-k3-cover"}

First work over $\bZ_{(101)}$. The following [exact]{.other-sense} computations, reproduced by [the [arithmetic]{.other-sense} verification script](../scripts/certificates/rational_sextic_example.py), use only polynomial substitution, polynomial gcd, linear algebra and Gröbner [bases]{.other-sense}.

1. Substitution gives $F(f_0,f_1,f_2)=0$ in $\bZ[s,t]$.
2. Over $\bF_{101}$, the gcd of $f_i(u,1)$ is $1$, and the forms do not vanish simultaneously at $[1:0]$. Thus the common-zero subscheme in the @{term:def:projective-morphism-of-schemes/projective} line has empty special @{term:def:base-scheme/fibre}. By properness over $\bZ_{(101)}$, its generic @{term:def:base-scheme/fibre} is empty as well: the @{term:def:closed-subset/closed} [image]{.other-sense} of a nonempty generic @{term:def:base-scheme/fibre} would contain the @{term:def:closed-subset/closed} point. The characteristic-zero forms are base-point [free]{.other-sense}.
3. Over $\bF_{101}$ the $31\times21$ matrix whose columns are the coefficients of $f_0(u,1)^if_1(u,1)^jf_2(u,1)^l$, for $i+j+l=5$, has @{term:def:rank-of-free-module/rank} $21$. A nonzero [maximal]{.other-sense} minor therefore also gives @{term:def:rank-of-free-module/rank} $21$ in @{term:def:characteristic-of-field/characteristic} zero. There is no nonzero homogeneous relation of @{term:def:degree-of-polynomial/degree} five, hence none of smaller @{term:def:degree-of-polynomial/degree} (multiply by a monomial to get @{term:def:degree-of-polynomial/degree} five).
4. In each of the three affine coordinate charts of $\PP^2_{\bF_{101}}$, write $h(a,b)$ for the dehomogenization of $F$. In all three charts the ideal
$$
 (h,h_a,h_b,h_{aa}h_{bb}-h_{ab}^2)
$$
has reduced Gröbner [basis]{.other-sense} $[1]$. Thus the special @{term:def:base-scheme/fibre} has no singular point with @{term:def:definiteness} quadratic part.

The @{term:def:codomain-of-a-map/image} in @{term:def:characteristic-of-field/characteristic} zero is integral, since it is the reduced @{term:def:codomain-of-a-map/image} of the integral @{term:def:projective-morphism-of-schemes/projective} line. The parametrization is nonconstant by the absence of degree-one relations. Let $d$ be its @{term:def:degree-of-finite-morphism/degree} onto its @{term:def:codomain-of-a-map/image} and let $e$ be the @{term:def:degree-of-plane-pencil/degree} of that @{term:def:codomain-of-a-map/image}. A general line pulls back to a divisor of @{term:def:degree-line-bundle-curve/degree} six because the forms have @{term:def:degree-of-polynomial/degree} six and no common zero. Hence $de=6$. By (3), $e\geq6$, so $e=6$ and $d=1$. The @{term:def:codomain-of-a-map/image} is consequently rational, and the nonzero degree-six relation in (1) is its defining equation up to scalar.

For nodality, the bad singular-point @{term:def:scheme-as-lrs/scheme} is @{term:def:closed-subset/closed} in $\PP^2_{\bZ_{(101)}}$: it is given by $F$, its first partials and all the $2\times2$ minors of its homogeneous Hessian. At a singular point with representative $p$, the Hessian annihilates $p$ by the differentiated homogeneous Euler identity. On a chart with one coordinate of $p$ normalized to $1$, the two other coordinate directions and $p$ form a @{term:def:based-module}, and the Hessian has the chart Hessian as its upper $2\times2$ block and a zero last row and column. Thus the rank-at-most-one condition is precisely the vanishing in (4). The bad @{term:def:scheme-as-lrs/scheme} has empty special @{term:def:base-scheme/fibre} by (4), so its generic @{term:def:base-scheme/fibre} is empty by properness. Since the @{term:def:characteristic-of-field/characteristic} is zero, a singular plane-curve point with @{term:def:polarization/nondegenerate} quadratic part is an @{term:def:nodal-curve}. Now @lem:rational_sextic_ten_nodes gives exactly ten nodes.

Let $S$ be the blowup at these nodes and $B$ the @{term:def:strict-transform} of $W$. The local ordinary-node calculation shows that $B$ is smooth, and the blowup formula gives $B\sim-2K_S$ and $B^2=-4$ by @prop:coble-canonical-class and @prop:antibicanonical-curve. If another effective divisor is linearly equivalent to $B$, its intersection with $B$ is $-4$, so it must contain $B$; the effective difference is linearly equivalent to zero and hence zero on the @{term:def:projective-variety/projective} surface. Thus $\abs{-2K_S}=\{B\}$ and $\abs{-K_S}=\varnothing$ (otherwise twice an effective anticanonical divisor would equal the reduced @{term:def:irreducible-closed-subset/irreducible} $B$). This is the @{term:def:terminal-coble-surface} with a single branch component.

The double cover $f:X\to S$ branched along $B$ is smooth and is a @{term:def:k3-surface/k3-surface} by @prop:double-cover-is-k3. It resolves the double plane: the @{term:def:pullback-of-divisor/pullback} of $W$ to $S$ is $B+2\sum_i E_i$, so normalization of the pulled-back double plane is the double cover branched along $B$, defined by the line bundle $\OO_S(3H-\sum_i E_i)=\OO_S(-K_S)$. This gives a proper birational @{term:def:cells/morphism} to the double plane that is an @{term:def:isomorphism-of-objects/isomorphism} off the ten nodes. Smoothness of $X$ gives a resolution, and @{term:not:divisor-adjunction/adjunction} with $K_X=0$ excludes exceptional $(-1)$-curves, so the resolution is @{term:def:minimal-resolution-of-surface-singularity/minimal}.

Finally @prop:coble-invariant-lattice applies to this particular one-component cover, identifying the @{term:def:lattice/lattice} generated by $f^*H,f^*E_1,\ldots,f^*E_{10}$ with the @{term:def:saturation/primitive} @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_\Co$, with Gram matrix $\operatorname{diag}(2,-2,\ldots,-2)$. The complement in the unimodular K3 @{term:def:lattice/lattice} is the anti-invariant @{term:def:lattice/lattice} of @{term:def:signature} $(2,9)$, with discriminant form the negative of that of $S_\Co$. Its invariants are therefore $(11,11,1)_2$, which identify it with $\generators{2}\oplus E_{10}(2)$ by [@Nik80, Thm. 3.6.2], as in @prop:coble-period-domain.

:::

::: {.example #ex:two-more-explicit-ten-nodal-sextics title="Two further explicit ten-nodal sextics"}

Two further parametrizations have the coefficient rows in the ordered monomials $(s^6,s^5t,\ldots,t^6)$:
$$
\begin{pmatrix}
1&2&-1&3&1&-2&1\\
2&-1&3&2&-1&3&2\\
3&1&2&-1&3&1&1
\end{pmatrix},
\qquad
\begin{pmatrix}
1&3&2&-1&1&2&1\\
2&1&3&2&-1&1&3\\
1&-1&1&3&2&-1&2
\end{pmatrix}.
$$
:::

::: {.lemma #lem:two-further-ten-nodal-images title="Nodality of the two further sextics"}
Each @{term:def:codomain-of-a-map/image} in @ex:two-more-explicit-ten-nodal-sextics is an @{term:def:irreducible-closed-subset/irreducible} rational plane sextic with ten @{term:def:nodal-curve/ordinary-nodes}, and hence each supplies a @{term:def:coble-surface} and K3 cover with the @{term:def:lattice/lattices} of @prop:explicit-sextic-nodes-and-k3-cover.

:::

::: {.proof proves="lem:two-further-ten-nodal-images"}
The equation for each was recovered independently by finding the one-dimensional @{term:def:kernel-cokernel} of degree-six substitution over $\bQ$ and clearing denominators; both [exact]{.other-sense} equations are recorded in [the [arithmetic]{.other-sense} script](../scripts/certificates/rational_sextic_example.py). For each, direct substitution gives zero over $\bZ$; at the same prime $101$ the base-point gcd is $1$, at least one leading coefficient is nonzero, the degree-five substitution matrix has @{term:def:rank-of-free-module/rank} $21$, and the bad singularity ideals have Gröbner [basis]{.other-sense} $[1]$ in all three affine charts. The proof of @prop:explicit-sextic-nodes-and-k3-cover applies without change. Whether the three parametrizations give distinct moduli points remains undetermined.
:::

::: {.remark #rmk:thas-desargues-source title="Thas's Desargues construction"}
The primary [source]{.other-sense} is C. Thas ([Charles Thas in the Ghent University bibliography](https://biblio.ugent.be/publication/199127)), *A rational sextic associated with a Desargues configuration*, Geometriae Dedicata 51 (1994), 163--180, [@Tha94], §3, pp. 167--170. Its configuration consists of ten distinct points and ten distinct lines arising from perspective triangles, with exactly three configuration points on each configuration line and three configuration lines through each point. The projectivity-locus construction yields the configuration conic and a rational sextic with the ten prescribed nodes. Uniqueness among integral sextics follows separately from Bézout, since ten shared singular points would contribute at least forty intersections to two sextics, exceeding thirty-six.

Thas's §5 treats [degenerate]{.other-sense} incidences with four points on a line and lower-degree components. Such a case cannot give an integral sextic with all four as nodes: its intersection with that line would be at least eight, exceeding six.
:::

::: {.example #ex:thas-desargues-sextic title="A ten-nodal sextic with a Desargues configuration"}

Specialize Charles Thas's parametrization in [@Tha94, §3, pp. 167–170] to $(a,b,c)=(2,2,3)$. Homogenize the three affine polynomials
$$
\begin{aligned}
X(t)&=6t^6+8t^4-10t^2-4,\\
Y(t)&=-16t^5+116t^4-40t^3-8t,\\
Z(t)&=12t^5+32t^3-116t^2+20t
\end{aligned}
$$
to common @{term:def:degree-of-polynomial/degree} six.

:::

::: {.proposition #prop:thas-desargues-nodes-and-lines title="Nodes and line classes of the Thas sextic"}
The reduced plane @{term:def:codomain-of-a-map/image} of the parametrization in @ex:thas-desargues-sextic is an @{term:def:irreducible-closed-subset/irreducible} rational sextic with ten rational nodes, indexed by $0,\ldots,9$:
$$
\begin{array}{c|rrr@{\qquad}c|rrr}
0&1&0&0&5&-1&-8&4\\
1&2&1&1&6&2&-4&12\\
2&14&4&-2&7&0&1&-1\\
3&14&-1&3&8&0&2&1\\
4&2&28&28&9&0&1&3
\end{array}
$$
Its implicit equation has coefficient rows in the monomials $x^{6-j-h}y^jz^h$ for $h=0,\ldots,6$, $j=0,\ldots,6-h$:
$$
\begin{array}{c|rrrrrrr}
0&0&0&240&-696&96&0&9\\
1&0&416&-928&8&348&-24\\
2&128&-1160&3268&-464&-14\\
3&-464&136&-580&52\\
4&80&232&9\\
5&0&-20\\
6&4
\end{array}
$$
The configuration lines are indexed by
$$
\mathcal T=\{014,025,036,129,138,237,459,468,567,789\},
$$
where $014$ denotes the line through points $0,1,4$.

Let $S$ be the blowup of these points and $B$ the @{term:def:strict-transform} of the sextic. Then $S$ is a @{term:def:coble-surface}. The @{term:def:strict-transform/strict-transforms} of the ten configuration lines are smooth rational $(-2)$-curves disjoint from $B$, whose classes generate a sublattice of [index]{.other-sense} $16$ in $K_S^\perp$.

:::

::: {.proof proves="prop:thas-desargues-nodes-and-lines"}

The [[exact]{.other-sense} [arithmetic]{.other-sense} script](../scripts/certificates/desargues_sextic.py) verifies that the parametrization is base-point [free]{.other-sense}: the three affine polynomials have gcd one and the leading coefficient of $X$ is nonzero. Substitution into the displayed sextic gives zero, and the degree-five substitution matrix has @{term:def:rank-of-free-module/rank} $21$. Thus there is no relation of @{term:def:degree-of-polynomial/degree} five or lower. As in @prop:explicit-sextic-nodes-and-k3-cover, the @{term:def:codomain-of-a-map/image} @{term:def:degree-of-plane-pencil/degree} times the generic mapping @{term:def:degree-of-finite-morphism/degree} is six, forcing the @{term:def:codomain-of-a-map/image} @{term:def:degree-of-plane-pencil/degree} to be six and the map to be birational.

The script verifies pairwise @{term:def:projective-variety/projective} distinctness of the ten points, vanishing of the equation and all first derivatives, and homogeneous Hessian @{term:def:rank-of-free-module/rank} two at every point. The Hessian argument of @prop:explicit-sextic-nodes-and-k3-cover identifies each as an @{term:def:nodal-curve}; the genus formula excludes any further singularities. Checking all $\binom{10}{3}=120$ determinants gives exactly the ten triples displayed above. No four points are collinear, and every point belongs to three lines.

The configuration conic $x^2-yz=0$ satisfies
$$
X(t)^2-Y(t)Z(t)=4(3t^6+12t^4-58t^3+15t^2+2)^2.
$$
None of the ten nodes lies on this conic.

Write $H$ for the @{term:def:pullback-of-divisor/pullback} of a line and $E_i$ for the exceptional divisors. The argument of @prop:explicit-sextic-nodes-and-k3-cover gives the @{term:def:coble-surface} and its K3 cover. The @{term:def:strict-transform} of the line indexed by $I$ has class $C_I=H-\sum_{i\in I}E_i$. By @prop:blowup-geometric-basis, $C_I^2=-2$, $K_S\cdot C_I=0$ and $B\cdot C_I=0$. The latter vanishing gives disjointness since the effective curves have no common component. The Gram matrix in the displayed order is $G_{IJ}=1-|I\cap J|$. Its determinant is $-256$, with [characteristic]{.other-sense} polynomial $(\lambda-1)(\lambda+1)^5(\lambda+4)^4$. These ten classes therefore span a rank-ten sublattice of $K_S^\perp$. Since $K_S^2=-1$ and the blowup @{term:def:lattice/lattice} is unimodular, it @{term:def:lattice-split/splits} integrally as $\bZ K_S\perp K_S^\perp$ and $K_S^\perp$ is unimodular. The sublattice [index]{.other-sense} is $\sqrt{256}=16$.

:::

The different affine coordinate @{term:def:degree-of-polynomial/degrees} of Thas's parametrization and the three examples in @ex:explicit-ten-nodal-sextic and @ex:two-more-explicit-ten-nodal-sextics do not prove @{term:def:projective-action/projective} inequivalence. Such a [comparison]{.other-sense} requires a @{term:def:projective-action/projective} invariant, for instance the incidence of the nodes.

::: {.proposition #prop:generic-nine-nodes-twelve-completions title="Nine prescribed nodes do not determine the tenth node"}

Let $E\subset\PP^2_\CC$ be a general smooth cubic with a flex as origin, and choose a nonzero $\tau\in E[2]$. For a general choice of eight ordered points $p_1,\ldots,p_8$ on $E$, put $p_9=\tau-\sum_{i=1}^8p_i$. The @{term:def:complete-linear-system} of sextics double at the nine distinct points is a Halphen pencil of [index]{.other-sense} two, whose twelve integral rational members have exactly ten @{term:def:nodal-curve/ordinary-nodes} each. Their tenth nodes are pairwise distinct.

:::

::: {.proof proves="prop:generic-nine-nodes-twelve-completions"}

Let $Y$ be the blowup at the nine points, and $D$ the @{term:def:strict-transform} of $E$. Then $D=-K_Y$, $D^2=0$, and its normal bundle $N=\OO_D(D)$ is the nontrivial order-two line bundle corresponding to $-\tau$. In particular the @{term:def:exact-pair} for $D$ gives $h^0(D)=1$, since $h^0(N)=0$. Riemann--Roch gives $\chi(\OO_Y(D))=1$, and Serre duality gives $h^2(D)=h^0(-2D)=0$ by negative plane @{term:def:degree-of-plane-pencil/degree}. Consequently $h^1(D)=0$. The restriction sequence
$$
0\too\OO_Y(D)\too\OO_Y(2D)\too N^{\otimes2}\too0
$$
gives $h^0(2D)=2$ and a section nonvanishing on $D$. Together with the section of divisor $2D$, it gives a @{term:def:base-point-free-linear-system/base-point-free} pencil.

For general choices, every member other than $2D$ is integral. Indeed any component of another @{term:def:base-scheme/fibre} is disjoint from $D$ and cannot be an exceptional curve since $D\cdot E_i=1$. Its plane @{term:def:codomain-of-a-map/image} has @{term:def:degree-of-plane-pencil/degree} $d>0$ and multiplicities $0\le m_i\le2$ at the nine points, with $d\le6$ and $\sum m_i=3d$. The intersection divisor with $E$ forces $\sum m_i p_i=0$ in the [elliptic]{.other-sense} @{term:def:group/group}. If the $m_i$ are not all equal, substituting for $p_9$ gives a proper @{term:def:closed-subset/closed} condition on the eight freely varying points: some coefficient $m_i-m_9$ is nonzero, and multiplication by a nonzero integer on $E$ is surjective. General choices avoid the finitely many such conditions. If every $m_i=m$, then $d=3m$ and $m\tau=0$, whence $m=2,d=6$ and the component is the whole member. This excludes both reducible and additional nonreduced @{term:def:base-scheme/fibres}. The generic @{term:def:base-scheme/fibre} is smooth by generic smoothness and has [arithmetic]{.other-sense} genus one by @{term:not:divisor-adjunction/adjunction}.

The general admissible nine-point configuration has dimension $9+8=17$ (the cubic is uniquely determined by the points). In contrast, integral rational plane sextics having a nonnodal singularity form a locus of dimension at most $16$: the @{term:def:base-point-free-linear-system/base-point-free} birational parametrizations form an open parameter space in $\PP^{20}$, with @{term:def:base-scheme/fibres} of dimension three over their implicit equations (reparametrizations of the normalization). The nonnodal locus is a proper @{term:def:closed-subset/closed} condition relative to the integral rational locus by the singular-Hessian criterion and projectivity, and generic projection gives rational sextics with only nodes. Marking nine distinct singular points has finite @{term:def:base-scheme/fibres} over this locus, so its @{term:def:codomain-of-a-map/image} among nine-point configurations has dimension at most $16$. A general admissible configuration avoids that @{term:def:codomain-of-a-map/image}.

A singular integral @{term:def:base-scheme/fibre} of the pencil has [arithmetic]{.other-sense} genus one and rational normalization, so its plane @{term:def:codomain-of-a-map/image} is an integral rational sextic. By the dimension argument it is @{term:def:nodal-curve/nodal}, with exactly ten nodes by the genus formula. Its @{term:def:strict-transform} is a @{term:def:nodal-curve/nodal} rational curve with Euler [characteristic]{.other-sense} one. Every smooth @{term:def:base-scheme/fibre} and the support of the @{term:def:multiple-fibre} has Euler [characteristic]{.other-sense} zero. Additivity of Euler [characteristic]{.other-sense} for the fibration and $e(Y)=3+9=12$ give exactly twelve singular integral @{term:def:base-scheme/fibres}. Their remaining nodes lie off the nine exceptional curves and are on different @{term:def:base-scheme/fibres}, hence have distinct plane @{term:def:codomain-of-a-map/images}.

:::

The classical [source]{.other-sense} is [G. Halphen, *Sur les courbes planes du sixième degré à neuf points doubles*, Bull. Soc. Math. France 10 (1882), 162–172, §5 and §7](https://www.numdam.org/item/10.24033/bsmf.243.pdf). In §7 Halphen also gives a special pencil with four reducible members each containing three conics; the generic count of twelve distinct integral rational members is not universal. Compare [M. H. Gizatullin, *Rational G-surfaces*, Math. USSR Izv. 16 (1981), pp. 132–133 before Proposition 10](https://www.mathnet.ru/links/a7899a47f74a771cdf3e747ab009360a/im1634_eng.pdf).

Coolidge, [*A Treatise on Algebraic Plane Curves* (1931), Book IV, Ch. I, §5, Theorems 27–28, pp. 391–392](https://djvu.online/file/Ys5R0JnJqxogX), concerns a condition on every nine-element subset of a specified ten-point configuration. It does not assert uniqueness of a tenth point given nine. In the nonreduced interpretation the unrestricted implication is false: any nine points lie on a cubic and hence on its square, whereas ten general points do not admit a sextic singular at all ten. On the other hand, two different integral sextics cannot share ten distinct nodes, since Bézout gives total @{term:def:intersection-number-divisor-curve/intersection-number} $36$ and each shared node contributes at least four. The integral statement @thm:sextic-all-nine-subsets includes the exceptional configurations. Coolidge's Theorem 28 reads:

> A necessary and sufficient condition that 10 points should be singular points of a sextic is that each set of 9 should be so.

The surrounding discussion excludes the square of a cubic; the precise integral and ordinary-node meanings are separated below. The generic twelve-completion theorem above concerns one nine-point set and is compatible with this all-subsets criterion.

::: {.theorem #thm:sextic-all-nine-subsets title="The integral all-nine-subsets criterion"}
Let $Z=\{p_1,\ldots,p_{10}\}$ be ten distinct points of $\mathbb P^2_{\mathbb C}$. The following conditions are equivalent:

1. For each $i$, there is an integral plane sextic singular at every point of $Z\setminus\{p_i\}$.
2. There is an integral plane sextic singular at every point of $Z$.

In (2) the sextic is unique, rational, and its singularities are precisely the ten specified points, each an @{term:def:nodal-curve} or [ordinary]{.other-sense} cusp. Condition (1) can equivalently require the nine prescribed singularities on its respective sextic to be @{term:def:nodal-curve/ordinary-nodes}. But requiring ten @{term:def:nodal-curve/ordinary-nodes} in (2) is false.
:::

::: {.proof proves="thm:sextic-all-nine-subsets"}
**Proof of (1) implies (2).**

Write $F_i$ for an equation of the integral sextic in (1).

**Step 1: cubic interpolation is [nonsingular]{.other-sense}.** No four points of $Z$ are collinear and no seven lie on a conic: choose an omitted point outside a subset of four or seven offending points and apply Bézout to $F_i$ and the line or conic. The local intersection bound is at least twice the multiplicity of that line or conic at each prescribed point, exceeding the total @{term:def:intersection-number-divisor-curve/intersection-number} 6 or 12. In particular a reducible or nonreduced cubic cannot contain all ten: a line contains at most three and an integral conic at most six.

Suppose an integral cubic $E$ contains $Z$. For every $i$, Bézout gives $18=E\cdot F_i$, all consumed by intersection multiplicity at least two at the nine prescribed points. Any singular point of $E$ in $Z$ would contribute at least four for some $i$, a contradiction. Thus all $p_j$ are smooth points of $E$, and the divisor of the restricted sextic is exactly $2\sum_{j\ne i}p_j$. Comparing the restrictions gives $2p_i\sim 2p_j$ on $E$ for all $i,j$.

This is impossible [even]{.other-sense} for a singular integral cubic. Its [arithmetic]{.other-sense} genus is one and it is Gorenstein. For $M=\mathcal O_E(2p_1)$, Riemann–Roch and duality give $h^0(M)=2$ because $\deg\omega_E=0$ and the @{term:def:dualizable-object/dual} term has negative @{term:def:degree-line-bundle-curve/degree} (Stacks Project, Lemma 53.5.2, Tag 0BS6 [@stacks-0BS6]). The sections with divisors $2p_1,2p_2$ have disjoint supports, so $|M|$ is base-point [free]{.other-sense} and defines a degree-two @{term:def:cells/morphism} to $\mathbb P^1$. On the normalization, of genus at most one, every $p_i$ gives a distinct ramification point since $2p_i$ is a @{term:def:base-scheme/fibre}. Riemann–Hurwitz in @{term:def:characteristic-of-field/characteristic} zero bounds the number of such points by four (Stacks Project, §53.12, Tag 0C1B [@stacks-0C1B]). Contradiction.

Consequently @{term:def:relative-evaluation/evaluation} on $Z$ is an @{term:def:isomorphism-of-objects/isomorphism} from the ten-dimensional space of cubics to the ten values (trivialize in a common affine chart). Let $f_j$ be the resulting Lagrange cubics, $f_j(p_i)=\delta_{ij}$.

**Step 2: first-jet linear algebra forces a common sextic.** Work in that affine chart, viewing forms as polynomials of total @{term:def:degree-of-polynomial/degree} at most their @{term:def:degree-of-polynomial/degree}. Let $W=I_Z(6)$ be the vector space of sextic equations vanishing at all ten points (not yet required to be singular there). Since the $f_i^2$ independently interpolate the ten values, $\dim W=28-10=18$. Consider

$$
J:W\longrightarrow\bigoplus_{i=1}^{10}T^*_{p_i}\mathbb A^2,\qquad H\longmapsto(dH(p_i))_i.
$$

Suppose $\ker J=0$. The annihilator $R=J(W)^\perp\subset\bigoplus_i T_{p_i}\mathbb A^2$ then has dimension two.

For each $i$, the polynomial $H_i=F_i-F_i(p_i)f_i^2$ belongs to $W$ and has zero differential at every $p_j$ except possibly $p_i$. It is nonzero since $F_i$ is integral and is not a multiple of a cubic square. By injectivity, $dH_i(p_i)\ne0$. Therefore the projection of $R$ to each tangent space has @{term:def:rank-of-free-module/rank} at most one, as every projected vector annihilates $dH_i(p_i)$.

Choose independent $v,w\in R$, taking $v_i\ne0$ at every active [index]{.other-sense} $i$ (one at which the projection is nonzero). Such a choice avoids finitely many proper linear subspaces of $R$. Write $w_i=\lambda_i v_i$ at the active indices. The scalars $\lambda_i$ are not all equal, since $v,w$ are independent. Partition the active indices into their equal-$\lambda$ classes.

For $i\ne j$, $f_i f_j\in W$; the annihilator equations for $v,w$ are

$$
df_j(p_i)(v_i)+df_i(p_j)(v_j)=0,\qquad
df_j(p_i)(w_i)+df_i(p_j)(w_j)=0.
$$

If $i,j$ are in different active classes, elimination gives $df_j(p_i)(v_i)=0$. The same vanishing holds for active $i$ and inactive $j$, directly from the first equation.

Choose a smallest active class $A$, so $1\le |A|\le5$, and $i\in A$. The cubics vanishing at all $p_j$ with $j\in A$ are exactly the span of $f_j$ with $j\notin A$. The preceding equations therefore imply that the differential at $p_i$ of every such cubic annihilates $v_i$.

But a product of three lines contradicts this. Choose one line through $p_i$ whose differential does not annihilate $v_i$. Cover the at most four other points of $A$ by two lines not through $p_i$. This is possible: each direction from $p_i$ contains at most two of the other points because no four of $Z$ are collinear; for four points, pair them across distinct directions; for three choose one cross-direction pair and a separate line through the singleton; for two in the same direction use two singleton lines; unused factors can be any lines avoiding $p_i$. The product vanishes at every point of $A$, but its differential at $p_i$ is the differential of the first line multiplied by the two nonzero remaining line values. It does not annihilate $v_i$. Contradiction.

Thus $\ker J\ne0$, yielding a sextic $F$ singular at all ten points.

**Step 3: integrality.** Suppose $F$ is not integral. Every integral sextic $F_i$ is then coprime to $F$. Write $F=\prod_\alpha C_\alpha^{n_\alpha}$, with distinct @{term:def:irreducible-closed-subset/irreducible} plane forms of @{term:def:degree-of-polynomial/degrees} $d_\alpha$. Put $m_{\alpha j}=\operatorname{mult}_{p_j}C_\alpha$. For every $i,\alpha$, Bézout gives

$$
6d_\alpha\ge 2\sum_{j\ne i}m_{\alpha j}.
$$

Multiply by $n_\alpha$ and sum in $\alpha$. The left is 36 and the right is at least 36, since $F$ is singular at all nine points. Therefore every individual inequality is an equality, for every $i,\alpha$. Varying $i$ shows all ten $m_{\alpha j}$ are equal to an integer $m_\alpha$, and $6d_\alpha=18m_\alpha$. Since $1\le d_\alpha<6$, necessarily $d_\alpha=3$ and $m_\alpha=1$. Such a component is a cubic through all ten points, excluded by Step 1. Thus $F$ is integral.

Two distinct integral sextics cannot share ten singular points by Bézout (at least 40 intersections, exceeding 36), proving uniqueness. The normalization genus formula gives $10-\sum_p\delta_p\ge0$; each of the ten points contributes at least one. Hence the genus is zero, no further singularities occur, and all ten have $\delta=1$, i.e. nodes or [ordinary]{.other-sense} cusps over $\mathbb C$.

The converse, with prescribed @{term:def:nodal-curve/ordinary-nodes}.

Let $F$ be the integral sextic singular at all ten. For a specified subset of nine choose any nonzero cubic $G$ through them (dimension count). By Bézout with $F$, all 18 intersections occur at those nine with multiplicity exactly two. Thus $G$ is smooth at each of the nine and its tangent is not a tangent of $F$ there. The pencil $F+tG^2$ is singular at the nine for every $t$. At an [ordinary]{.other-sense} cusp of $F$ the quadratic term is the square of a linear form, and adding a nonzero multiple of the square of a transverse linear form makes that quadratic term @{term:def:polarization/nondegenerate}. At an @{term:def:nodal-curve} nondegeneracy is already true for $t=0$ and hence for general $t$. Integrality is an open condition on degree-six equations and holds at $t=0$. For general $t$ all nine prescribed points are @{term:def:nodal-curve/ordinary-nodes} of an integral member. This proves the stated [equivalence]{.other-sense}, with no assumption that the nine chosen sextics themselves are rational.

**The stronger ordinary-node conclusion fails.**

E. Shustin, [*Enumeration of non-nodal real plane rational curves*, Math. Z. 307 (2024), art. 80, Lemma 12(1) and its proof](https://arxiv.org/pdf/2209.05932), proves nonemptiness of the integral rational nodal-cuspidal locus with $k+l=(d-1)(d-2)/2$ and $l\le 3d/2-3$. In particular $d=6,k=9,l=1$ satisfies these hypotheses. Take the ten distinct singular points of such a sextic. By the converse just proved, every nine are @{term:def:nodal-curve/ordinary-nodes} of some integral sextic. Yet the unique integral sextic singular at all ten has a cusp, not ten @{term:def:nodal-curve/ordinary-nodes}. This is a counterexample over $\mathbb C$ to precisely the stronger modern reading of “node”; it does not contradict Coolidge's statement about singular points.


:::

::: {.proposition #prop:rational-sextic-severi title="The Severi variety of rational sextics"}

1. Let $S_{6,0}\iscontainedin\PP^{27}$ be the Severi variety of rational plane sextics. It is @{term:def:irreducible-closed-subset/irreducible} of dimension $17$ and @{term:def:degree-line-bundle-curve/degree} $26312976$. Its general member has exactly $10$ nodes, and the set of these $10$ nodes determines the curve [@BHO+12, §4, proof of Thm. 2].
2. There is a rational cuspidal plane sextic over $\CC$ whose only singular point is a cusp with multiplicity sequence $[5]$ [@GK20, Thm. 1.1, Thm. 3.1]. It does not have ten $A_1$ singularities.
:::

::: {.proof proves="prop:rational-sextic-severi"}
A parametrization uses a triple of binary sextics, up to a common scalar and reparametrization of $\PP^1$.
The open locus of basepoint-free birational parametrizations is @{term:def:irreducible-closed-subset/irreducible}, with general @{term:def:base-scheme/fibres} over the @{term:def:codomain-of-a-map/image} curves the three-dimensional @{term:def:group-orbit/orbits} of $\PGL_2$.
Thus the dimension is $3\cdot7-1-3=17$.
The @{term:def:degree-line-bundle-curve/degree} and generic nodality are the Severi calculation in [@BHO+12, Theorem 2 and its proof].
The genus formula gives $(6-1)(6-2)/2=10$ nodes.
Two distinct such sextics with those nodes in common would have @{term:def:intersection-number-divisor-curve/intersection-number} at least $4\cdot10>36$, contrary to Bézout.

For the second assertion take $y^5z=x^6$, parametrized by $[s:t]\mapsto[s^5t:s^6:t^6]$.
The partial derivatives vanish simultaneously only at $[0:0:1]$.
There the branch has parametrization $(s^5,s^6)$, of multiplicity five.
After one blowup it has parametrization $(s^5,s)$ and is smooth, giving the sequence $[5]$.
:::

::: {.remark #rmk:sextic-moduli-maps title="Plane sextics and their paired normalizations"}

Fix an @{term:def:irreducible-closed-subset/irreducible} plane sextic with $n$ @{term:def:nodal-curve/ordinary-nodes} and no other singularities, and put $g=10-n$. Forgetting the plane gives a [stable]{.other-sense} curve in $\overline{\mathcal M}_{10}$. Normalizing gives a smooth curve of genus $g$ with $n$ unordered pairs of distinct branch points. On the equinodal locus, label the nodes and order their branches étale locally. Changing these choices gives the action of $G_n=(\mathfrak S_2)^n\rtimes\mathfrak S_n$ on the markings. The two constructions fit into
$$
[\text{equinodal sextics}/\mathrm{PGL}_3]\longrightarrow
[\mathcal M_{g,2n}/G_n]\xrightarrow{\ \mathrm{glue\ the\ pairs}\ }
\overline{\mathcal M}_{10}.
$$
Gluing recovers the original abstract @{term:def:nodal-curve/nodal-curve}. By @prop:sextic-plane-recovery, every abstract @{term:def:isomorphism-of-objects/isomorphism} of integral @{term:def:nodal-curve/nodal} plane sextics extends uniquely to the plane, including on families over nonreduced @{term:def:base-scheme/bases}, so the map is @{term:def:faithful-functor/fully-faithful} and each @{term:def:base-scheme/geometric-fibre} is empty or a single plane presentation up to unique compatible @{term:def:isomorphism-of-objects/isomorphism}. The existence locus is the @{term:def:locally-closed-subset/locally-closed} substack constructed scheme-theoretically in @prop:sextic-plane-locus-immersion. This is plane-presentation recovery; forgetting a blowdown presentation of an abstract @{term:def:coble-surface} remains the different map of @prop:coble-plane-model-comparison.
:::

::: {.proposition #prop:sextic-plane-recovery title="Recovery of the plane of a nodal sextic from its canonical curve"}

Over $\CC$, every @{term:def:isomorphism-of-objects/isomorphism} of abstract integral plane sextics extends uniquely to an @{term:def:isomorphism-of-objects/isomorphism} of their ambient @{term:def:projective-morphism-of-schemes/projective} planes. More generally, for families of integral @{term:def:nodal-curve/nodal} plane sextics (allowing the ambient planes to be forms of $\PP^2$ over the @{term:def:base-scheme/base}), the forgetful @{term:def:cells/morphism} from the plane-sextic quotient stack to $\overline{\mathcal M}_{10}$ is a monomorphism. In particular the same holds on each equinodal substack. The @{term:def:base-scheme/geometric-fibre} over an abstract curve or a paired pointed normalization in @rmk:sextic-moduli-maps is empty or consists of a single plane model with no relative automorphisms.

:::

::: {.proof proves="prop:sextic-plane-recovery"}

For a plane sextic $C=V(F)$, @{term:not:divisor-adjunction/adjunction} for the Cartier divisor gives $\omega_C=\OO_C(3)$: this follows by applying the dualizing-sheaf Ext construction to $0\to\OO_{\PP^2}(-6)\to\OO_{\PP^2}\to\OO_C\to0$ with $\omega_{\PP^2}=\OO_{\PP^2}(-3)$. The argument applies also at nodes. Restriction identifies $H^0(\PP^2,\OO(3))$ with $H^0(C,\omega_C)$ since $H^0(\OO(-3))=H^1(\OO(-3))=0$. Thus the [complete]{.other-sense} [canonical]{.other-sense} embedding of $C$ in $\PP^9$ is its inclusion in the cubic Veronese surface $V=v_3(\PP^2)$.

Write $A=\operatorname{Sym} H^0(C,\omega_C)$ for the polynomial coordinate ring of that [canonical]{.other-sense} ambient space, and $I_C,I_V\subset A$ for the homogeneous ideals. The quadratic restriction $A_2\to H^0(\PP^2,\OO(6))$ is surjective by factoring monomials. Hence
$$
(I_C)_2=(I_V)_2\oplus\CC Q,
$$
where $Q$ is any quadratic lift of the sextic equation $F$. Consider the intrinsic vector space of linear syzygies
$$
K_C=\ker\qty{A_1\otimes (I_C)_2\longrightarrow A_3}.
$$
Reducing any such syzygy modulo $I_V$ gives $L F=0$ in the polynomial ring on the plane, with $L$ a cubic. Since $F\ne0$, $L=0$; the restriction on linear forms is an @{term:def:isomorphism-of-objects/isomorphism}. Therefore $K_C=K_V$ inside $A_1\otimes(I_C)_2$.

Let $W_C$ be the @{term:def:codomain-of-a-map/image} of $A_1^\vee\otimes K_C\to(I_C)_2$ by contraction. Then $W_C=(I_V)_2$. Indeed the cubic Veronese of the smooth @{term:def:projective-morphism-of-schemes/projective} plane in @{term:def:characteristic-of-field/characteristic} zero satisfies property $N_2$ by Ottaviani--Paoletti, [@OP01, Theorem 3.1, Proposition 3.2 and Definition 1.3, pp. 33–36] (take $d=3$, $p=2$). This says exactly that its homogeneous ideal is generated by quadrics and the module of relations among these quadrics is generated by linear syzygies. If their coefficient span were proper, choose a @{term:def:based-module} of $(I_V)_2$ extending a @{term:def:based-module} of that span and let $q$ be an omitted @{term:def:based-module} element. All relations generated by the linear ones would then have zero $q$-coordinate. For any other @{term:def:based-module} element $q'$, the Koszul relation $q'e_q-qe_{q'}$ has nonzero $q$-coordinate, a contradiction. (There are $55-28=27$ independent quadrics.) Thus the ideal generated by $W_C$ is precisely $I_V$.

It follows that the [canonical]{.other-sense} curve determines its surrounding Veronese surface scheme-theoretically. An @{term:def:isomorphism-of-objects/isomorphism} of curves induces an @{term:def:isomorphism-of-objects/isomorphism} of their [canonical]{.other-sense} ambient spaces carrying this intrinsic ideal to itself and hence carrying their Veronese surfaces to one another. Inverting the Veronese embeddings gives the desired plane @{term:def:isomorphism-of-objects/isomorphism}. It is unique: a plane @{term:def:isomorphism-of-objects/isomorphism} restricting to the identity on $C$ induces the identity on the [canonical]{.other-sense} @{term:def:projective-morphism-of-schemes}, because the restriction of cubics is an @{term:def:isomorphism-of-objects/isomorphism} (the scalar in the @{term:not:divisor-adjunction/adjunction} identification is projectively immaterial).

For the family assertion this same construction works fppf locally on any @{term:def:base-scheme/base} $T$ over $\CC$, including nonreduced [bases]{.other-sense}. Trivialize the ambient plane and the [base]{.other-sense} line of the sextic equation, and work over an affine [base]{.other-sense} ring $R$. Relative @{term:not:divisor-adjunction/adjunction} and the same cohomology of [twists]{.other-sense} on the relative @{term:def:projective-morphism-of-schemes/projective} plane give the [canonical]{.other-sense} space and relative cubic Veronese as above; the equation is $F\in R[x_0,x_1,x_2]_6$ nonzero on every residue-field @{term:def:base-scheme/fibre}. The quadratic multiplication onto $R[x_0,x_1,x_2]_6$ is @{term:def:split-short-exact-sequence/split} surjective; the equations of the [canonical]{.other-sense} curve in @{term:def:graded-object/degree} two are the @{term:def:codomain-of-a-map/inverse-image} of $RF$, so the decomposition with a lift $Q$ still holds. Multiplication by $F$ from $R[x_0,x_1,x_2]_3$ to $R[x_0,x_1,x_2]_9$ is @{term:def:injective-map/injective}: at every residue field it has full column @{term:def:rank-of-free-module/rank}, and locally a [maximal]{.other-sense} minor is a unit. The syzygy argument therefore identifies $K_C$ with the linear syzygies of the relative Veronese, which are obtained by scalar extension from $\CC$ (the defining linear maps are between finite-dimensional $\CC$-vector spaces). Contraction likewise recovers the @{term:def:base-scheme/base} extension of the Veronese quadratic ideal, with no reducedness assumption on $R$. These intrinsic constructions commute with the local identifications of the [canonical]{.other-sense} spaces. Any @{term:def:isomorphism-of-objects/isomorphism} of abstract families consequently extends uniquely fppf locally to the plane families and the extensions agree on overlaps by uniqueness, hence descend. This proves full faithfulness on every @{term:def:base-scheme/base} and thus a monomorphism of stacks [@stacks-04ZZ].

Finally a paired smooth normalization determines the abstract @{term:def:nodal-curve/nodal-curve} by gluing the marked pairs, so the @{term:def:base-scheme/geometric-fibre} over it also has the asserted uniqueness, including for the degree-six series on a rational normalization. Existence in either @{term:def:base-scheme/fibre} is equivalent to admitting the specified plane model; for a geometric pointed curve the recovered plane's line bundle of lines pulls back along its normalization to the unique plane series up to change of plane coordinates.

:::

::: {.proposition #prop:sextic-plane-locus-immersion title="The integral nodal plane-sextic locus is locally closed in stable curve moduli"}

Over $\CC$, the @{term:def:cells/morphism} in @prop:sextic-plane-recovery from the stack of integral plane sextics with at worst nodes (including smooth sextics) to $\overline{\mathcal M}_{10}$ is a @{term:def:locally-closed-subset/locally-closed} immersion. Its @{term:def:codomain-of-a-map/image} has a scheme-theoretic description by [canonical]{.other-sense} multiplication maps and the @{term:def:group-orbit/orbit} of the cubic Veronese quadratic ideal.

:::

::: {.proof proves="prop:sextic-plane-locus-immersion"}

Work on the open substack of $\overline{\mathcal M}_{10}$ where the @{term:def:base-scheme/geometric-fibres} are integral and the dualizing sheaf is @{term:def:ample-line-bundle/very-ample}. For the universal curve $\pi$, write $E=\pi_*\omega_\pi$ and $A_j=\operatorname{Sym}^j E$. Relative duality and cohomology and @{term:def:base-scheme/base-change} give vector bundles $E$ and $\pi_*\omega_\pi^j$ compatible with @{term:def:base-scheme/base-change}, of @{term:def:rank-of-free-module/ranks} $10$ and $9(2j-1)$ for $j\geq2$ (on a @{term:def:base-scheme/geometric-fibre}, $H^1(\omega^j)=H^0(\omega^{1-j})^\vee=0$ and Riemann--Roch applies). On the open locus where $A_2\to\pi_*\omega_\pi^2$ is surjective, let $I_2$ denote its rank-$28$ @{term:def:kernel-cokernel}. Take the scheme-theoretic rank-$175$ stratum of
$$
E\otimes I_2\longrightarrow A_3.
$$
On it the @{term:def:kernel-cokernel} $K$ is a vector bundle of @{term:def:finite-locally-free-module/rank} $280-175=105$. Take in turn the scheme-theoretic rank-$27$ stratum of the contraction $E^\vee\otimes K\to I_2$. On this stratum its @{term:def:codomain-of-a-map/image} $W$ is a rank-$27$ subbundle of $A_2$. Here [exact]{.other-sense} @{term:def:finite-locally-free-module/rank} $r$ means the @{term:def:closed-subset/closed} condition of vanishing $(r+1)$-minors intersected with the open locus where the $r$-minors generate the unit ideal; it implies local [split]{.other-sense} @{term:def:codomain-of-a-map/image} and @{term:def:kernel-cokernel}, not just constant @{term:def:finite-locally-free-module/rank} on geometric points.

Trivialize $E$ locally. Then $W$ defines a map to $\operatorname{Gr}(27,\operatorname{Sym}^2\CC^{10})$. Require this map to factor through the reduced $\operatorname{GL}_{10}$-orbit $\mathcal O$ of the quadratic ideal space of the cubic Veronese surface. This is a @{term:def:locally-closed-subset/locally-closed} condition: the @{term:def:group-orbit/orbit} is @{term:def:locally-closed-subset/locally-closed} and its @{term:def:group-orbit/orbit} map from $\operatorname{GL}_{10}$ is faithfully @{term:def:flat-morphism/flat} and of @{term:def:finite-presentation-of-morphism} by [@Mil17, Propositions 1.65 and 7.4, §7c]. In particular the condition descends under changes of frame and is imposed as a subscheme, not merely on geometric points. The successive open and @{term:def:locally-closed-subset/locally-closed} conditions thus define a @{term:def:locally-closed-subset/locally-closed} substack.

Every integral @{term:def:nodal-curve/nodal} plane sextic family factors through it. Indeed in the notation of @prop:sextic-plane-recovery, the @{term:def:canonical-bundle/canonical} ring in @{term:def:graded-object/degrees} two and three is obtained by taking plane polynomials of @{term:def:degree-of-polynomial/degrees} six and nine modulo the multiples of $F$. Both multiplication maps onto $\pi_*\omega_\pi^j$, $j=2,3$, are surjective by monomial factorization and restriction. Their @{term:def:kernel-cokernel/kernels} have @{term:def:rank-of-free-module/ranks} $55-27=28$ and $220-45=175$. Moreover the whole [canonical]{.other-sense} ideal is generated by the Veronese quadrics and the lift $Q$ of $F$: in @{term:def:graded-object/degree} $j$ the additional equations modulo the Veronese ideal are exactly $F$ times plane forms of @{term:def:degree-of-polynomial/degree} $3j-6$, and those forms are @{term:def:codomain-of-a-map/images} of $A_{j-2}$. Consequently $E\otimes I_2$ surjects onto the degree-three ideal bundle. This verifies the first @{term:def:finite-locally-free-module/rank} condition as a bundle map, also over nonreduced @{term:def:base-scheme/bases}. The contraction has [split]{.other-sense} @{term:def:codomain-of-a-map/image} equal to the @{term:def:base-scheme/base} extension of the Veronese quadratic ideal by @prop:sextic-plane-recovery, so the second @{term:def:rank-of-free-module/rank} condition and the @{term:def:group-orbit/orbit} condition hold scheme-theoretically as well.

Conversely, for any family in the specified @{term:def:locally-closed-subset/locally-closed} substack, the faithfully @{term:def:flat-morphism/flat} @{term:def:group-orbit/orbit} map permits an fppf-local change of frame carrying $W$ to the constant Veronese quadratic ideal space. Its common zero @{term:def:scheme-as-lrs/scheme} $V$ in the [canonical]{.other-sense} [projective]{.other-sense} bundle is therefore fppf locally the cubic Veronese plane, and $C\subset V$ scheme-theoretically since $W\subset I_2$. On every @{term:def:base-scheme/geometric-fibre} the integral curve in this plane has @{term:def:degree-of-plane-pencil/degree} six: its @{term:def:degree-line-bundle-curve/degree} in the [canonical]{.other-sense} embedding is $2\cdot10-2=18$, and the Veronese hyperplane bundle is the cube of the plane line bundle. The @{term:def:base-scheme/fibre} inclusion is an effective Cartier divisor in the smooth plane. Since the curve and plane families are @{term:def:flat-morphism/flat} and @{term:def:finite-presentation-of-morphism/locally-of-finite-presentation} over the @{term:def:base-scheme/base}, the inclusion is a relative effective Cartier divisor by [@stacks-062Y]. Hence this is a family of degree-six plane divisors, with integral @{term:def:nodal-curve/nodal} @{term:def:base-scheme/geometric-fibres}, giving the required plane presentation locally. The intrinsic zero @{term:def:scheme-as-lrs/scheme} of $W$ supplies the ambient plane form globally; the curve and the extensions of its @{term:def:isomorphism-of-objects/isomorphisms} descend by @prop:sextic-plane-recovery. The two constructions are inverse on arbitrary @{term:def:base-scheme/base-schemes}, proving the @{term:def:locally-closed-subset/locally-closed} immersion.

:::

For [comparison]{.other-sense}, [@Lan26, Theorems 1.1 and 4.3] proves the @{term:def:locally-closed-subset/locally-closed} embedding for smooth plane curves of every @{term:def:degree-of-plane-pencil/degree} at least four. His smoothness hypothesis does not directly cover integral @{term:def:nodal-curve/nodal} sextics; the preceding argument gives the @{term:def:nodal-curve/nodal} degree-six statement using the [canonical]{.other-sense} syzygies rather than a uniqueness theorem for linear series on smooth curves. The @{term:def:nodal-curve/nodal} @{term:def:codomain-of-a-map/image} is smooth of dimension $19$, since the integral at-worst-nodal locus is open in the @{term:def:projective-morphism-of-schemes} $\PP^{27}$ of sextic equations and the smooth @{term:def:group/group} $\mathrm{PGL}_3$ has dimension eight. For a fixed number of nodes one can restrict to the corresponding scheme-theoretic equisingular stratum; over nonreduced @{term:def:base-scheme/bases} the number of geometric nodes alone is not a simultaneous-normalization condition (the local family $xy=\epsilon$ over $\CC[\epsilon]/(\epsilon^2)$ has a @{term:def:nodal-curve/nodal} @{term:def:base-scheme/geometric-fibre} but a nonzero smoothing parameter).

## The configuration constraint on the ten nodes

::: {.proposition #prop:sextic-node-conditions title="Ten nodes impose more conditions than the linear system has"}

The space of plane sextics is
$$
\dim_\CC H^0\qty{\PP^2, \OO_{\PP^2}(6)} = \binom{8}{2} = 28
,
$$
so sextic curves form a $\PP^{27}$.
Requiring a singular point at a prescribed $p\in\PP^2$ imposes at most three linear conditions on this space.
A sextic singular at all of $p_1, \ldots, p_{10}$ exists if and only if the resulting thirty conditions have @{term:def:rank-of-free-module/rank} at most $27$.
There is a nonempty Zariski-open subset $\mathcal U\iscontainedin(\PP^2)^{10}$ such that for $(p_1, \ldots, p_{10})\in\mathcal U$ the thirty conditions have @{term:def:rank-of-free-module/rank} $28$, and no sextic is singular at all ten points.
:::

::: {.proof proves="prop:sextic-node-conditions"}

The monomials $x^iy^jz^k$ with $i+j+k=6$ number $\binom{6+2}{2} = 28$, giving the stated dimension.
For a fixed $p$, singularity of $\theset{F = 0}$ at $p$ is the vanishing of the three partial derivatives $\del_x F(p)$, $\del_y F(p)$, $\del_z F(p)$; each is a linear condition on the coefficients of $F$, and $F(p) = 0$ follows from Euler's identity $\Sum_i x_i\,\del_i F = 6F$.
Choose representatives $\tilde p_i\in\CC^3\setminus\theset{0}$ of the points $p_i$.
The thirty conditions form the linear map $M(\tilde p_1, \ldots, \tilde p_{10})\colon H^0\qty{\PP^2, \OO_{\PP^2}(6)}\cong\CC^{28}\to\CC^{30}$ that sends $F$ to the values of $\del_x F$, $\del_y F$, $\del_z F$ at the $\tilde p_i$.
A sextic singular at all ten points is a nonzero vector of its @{term:def:kernel-cokernel}, and the @{term:def:kernel-cokernel} is nonzero if and only if the @{term:def:rank-of-free-module/rank} is at most $27$.

The partial derivatives are homogeneous of @{term:def:degree-of-polynomial/degree} $5$, so replacing $\tilde p_i$ by $\lambda\tilde p_i$ multiplies three rows by $\lambda^5$ and does not change the @{term:def:rank-of-free-module/rank}.
The locus where the @{term:def:rank-of-free-module/rank} is $28$ is the complement of the common zero set of the $28\times 28$ minors, which are polynomials in the coordinates of the $\tilde p_i$; it therefore descends to a Zariski-open subset $\mathcal U\iscontainedin(\PP^2)^{10}$.
The subset $\mathcal U$ is nonempty by @ex:sextic-node-conditions-rank.
:::

::: {.example #ex:sextic-node-conditions-rank title="Ten points at which the node conditions have full rank"}

For the ten points
$$
(1:0:0),\ (0:1:0),\ (0:0:1),\ (1:1:1),\ (1:2:3),\ (1:-1:2),\ (2:1:-1),\ (1:3:-2),\ (3:-2:1),\ (1:4:5)
$$
the $30\times 28$ matrix over $\QQ$ of the map $M$ of @prop:sextic-node-conditions, in the monomial @{term:def:based-module} $x^iy^jz^{6-i-j}$, has @{term:def:rank-of-free-module/rank} $28$.
This is a computation in SageMath with [exact]{.other-sense} rational [arithmetic]{.other-sense}.
:::

## Moduli of singular sextics

::: {.notation #not:sextic-singular-type title="Moduli of sextics of a fixed singular type" defines="$\mcv_T$; mcm-t|$\mcm_T$; wh-x|$\wh X$; x|$X$; h|$H$; l|$L$; delta|$\Delta$; p|$P$; q|$Q$; singular type; singular types"}

For an ADE root @{term:def:lattice/lattice} $R$, a @{term:not:sextic-singular-type/singular-type} $T$ is a chosen @{term:def:irreducible-closed-subset/irreducible} component of the stratum of reduced sextics whose singularities have root @{term:def:lattice/lattice} $R$, as in [@YZZ25, Introduction and §2.1]. Write $\mcv_T$ for the corresponding sextic forms, so $\PP\mcv_T$ is that component, and
$$
\mcm_T \definedas \PP\mcv_T \modmod \SL_3
$$
for the moduli space of such curves, the quotient being taken in the sense of geometric invariant theory [@YZZ25 §2.1].
Let $\wh X$ be the double cover of $\PP^2$ branched along $Z$, let $X$ be its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} --- a @{term:def:k3-surface/k3-surface} --- and let $H\in\Pic(X)$ be the @{term:def:pullback-of-divisor/pullback} of the line class, so $H^2 = 2$.
The exceptional curves of $X\to\wh X$ span a copy $L\iscontainedin\Pic(X)$ of the root @{term:def:lattice/lattice} $R$, with the exceptional classes as a @{term:def:root-system-base/base} $\Delta$.
Write $P$ for the @{term:def:saturation/primitive} hull of $\generators H\oplus L$ in $H^2(X;\ZZ)$ and $Q \definedas P^{\perp H^2(X;\ZZ)}$, of @{term:def:signature/signatures} $(1,\rank R)$ and $(2, 19 - \rank R)$ [@YZZ25 §2.3].
For a general member of $\mcv_T$ one has $\Pic(X) = P$ [@YZZ25 §3.3].

For $R=A_1^{\oplus10}$, let $T_{\mathrm{irr}}$ denote the type with integral rational branch sextic. Throughout the one-boundary Coble @{term:def:period-map/period} and GIT constructions the older symbols $\Gamma_{10A_1}$, $\Sigma_{10A_1}$ and $\mathcal H_{10A_1}^*$ mean the @{term:def:group/group}, stratum and arrangement for this specified $T_{\mathrm{irr}}$.
:::

::: {.proposition #prop:sextic-equisingular-dimension title="Dimension of the space of sextics of a fixed singular type"}

Let $Z$ be a reduced plane sextic with only simple singularities, with root @{term:def:lattice/lattices} $R_1, \ldots, R_m$, and let $T$ be its @{term:not:sextic-singular-type/singular-type}.
Then $\PP\mcv_T$ (@not:sextic-singular-type) is a smooth @{term:def:irreducible-closed-subset/irreducible} @{term:def:projective-variety/quasi-projective-variety} of the expected dimension
$$
\binom{6+2}{2} - 1 - \Sum_{i=1}^m \rank(R_i) = 27 - \Sum_{i=1}^m \rank(R_i)
,
$$
and its points are [stable]{.other-sense} for the action of $\SL_3$ on $\qty{\PP H^0(\PP^2, \OO_{\PP^2}(6)), \OO(1)}$ [@YZZ25, §2.1].
:::

::: {.proof proves="prop:sextic-equisingular-dimension"}
The stratum for a fixed root @{term:def:lattice/lattice} may have several components.
By @not:sextic-singular-type, $T$ selects one of them.
The equisingular smoothness and expected-codimension theorem recalled in [@YZZ25, §2.1] applies because all singularities are simple.
Each local codimension is the Milnor number, which for an ADE singularity is the @{term:def:rank-of-free-module/rank} of its root @{term:def:lattice/lattice}.
Subtract their sum from the dimension of the @{term:def:projective-morphism-of-schemes} of ternary sextics.
The locus is @{term:def:locally-closed-subset/locally-closed} there, hence quasi-projective.
The stability assertion is Shah's criterion for simple sextics as applied in [@YZZ25, §2.1].
:::

::: {.corollary #cor:ten-nodal-sextic-dimension title="Dimension of the space of ten-nodal sextics"}

For a @{term:not:sextic-singular-type/singular-type} $T$ with root @{term:def:lattice/lattice} $A_1^{\oplus 10}$, $\dim\PP\mcv_T = 17$.
Only the component $T_{\mathrm{irr}}$ with integral sextic is the rational @{term:def:nodal-curve/nodal} Severi locus of @prop:rational-sextic-severi.

:::

::: {.proof proves="cor:ten-nodal-sextic-dimension"}

Each $A_1$ has @{term:def:rank-of-free-module/rank} $1$, so $\Sum_i\rank(R_i) = 10$, and @prop:sextic-equisingular-dimension gives $27 - 10 = 17$.
The second statement is @prop:rational-sextic-severi (1).

:::

## A criterion for a node of a plane curve

::: {.proposition #prop:hessian-rank-at-singular-point title="Hessian rank at a singular point"}

Let $k$ be a field, let $F\in k[x_0, x_1, x_2]$ be homogeneous of @{term:def:degree-of-polynomial/degree} $n$, and let $p\in k^3$ be nonzero with
$$
\del_j F(p) = 0
\qquad\text{for } j = 0, 1, 2
.
$$
Then the Hessian matrix $H(F)(p) = \qty{\del_i\del_j F(p)}_{ij}$ satisfies $H(F)(p)\cdot p = 0$, and hence
$$
\rank H(F)(p) \leq 2
.
$$
:::

::: {.proof proves="prop:hessian-rank-at-singular-point"}

Euler's identity for a homogeneous polynomial of @{term:def:degree-of-polynomial/degree} $n$ reads $\Sum_i x_i\,\del_i F = n F$.
Differentiating it by $\del_j$ gives the polynomial identity
$$
\Sum_i x_i\,\del_j\del_i F \;+\; \del_j F \;=\; n\,\del_j F
,
$$
that is $\Sum_i x_i\,\del_i\del_j F = (n-1)\,\del_j F$.
Evaluating at $p$, where every first partial vanishes, gives $H(F)(p)\cdot p = 0$.
Since $p\neq 0$ the @{term:def:kernel-cokernel} of $H(F)(p)$ is nonzero, so by rank-nullity in dimension $3$ the @{term:def:rank-of-free-module/rank} is at most $2$.
:::
