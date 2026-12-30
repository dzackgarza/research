# Integral-affine structures, dlt quotients, and stable models {#sec-integral-affine}

## Correspondence between the degeneration data of AEGS {#sec-aegs-correspondence}

For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $e$, a Type III monodromy invariant is a vector $\lambda\in\oT_e\tensor_\ZZ\bR$ in the closure of a positive chamber.
If $\{r_i\}$ is a simple-root system, the root coordinates are $\ell_i=(\lambda,r_i)\ge0$ [@AEGS25, Definition 4.1].

They become @{term:def:facet-maximal-face/edge} [lengths]{.other-sense}, internal blowup parameters, and nodal-surgery sizes in a moment or Symington polygon.
A zero coordinate places the monodromy on a @{term:not:coxeter-polytope-faces}.
If the @{term:not:coxeter-polytope-faces} corresponds to a visible curve, the zero can collapse a @{term:def:free-category/path} joining two focus-focus singularities.


## The tuple of integral-affine data {#sec-coble-integral-affine-tuple}

::: {.definition #def:coble-integral-affine-tuple title="Marked integral-affine data for the Coble root" defines="$B(\lambda)$; r-ia|$R_{\IA}$; e-ia|$E_{\IA}$; iota-co-ia|$\iota_{\Co,IA}$; iota-d-p-ia|$\iota_{\mathrm{dP,IA}}$; full lift; full lifts; initial-full-lifts|Full lifts"}

Fix the K3 @{term:def:lattice/lattice} $\lkt$, a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $e\in\lkt$, a root $\alpha\in e^\perp$ and $\lambda\in(e^\perp/\ZZ e)_\RR$. Write $\bar\alpha$ for the @{term:def:codomain-of-a-map/image} of $\alpha$. A generic Type III tuple
$$
(B(\lambda),R_{\IA},E_{\IA},\iota_{\Co,IA},\iota_{\mathrm{dP,IA}})
$$
has the following data.

The @{term:def:singular-integral-affine-surface/sphere} $B(\lambda)$ has the singularity data of @def:singular_ias, $24$ distinct $I_1$ points, and a chosen triangulation by affine triangles with rational-slope @{term:def:facet-maximal-face/edges}. The divisor $R_{\IA}$ is the full datum of @def:integral-affine-divisor, compatible with this triangulation, including the component line bundles at its vertices. The two $\iota_{\bullet,IA}$ are commuting integral-affine @{term:def:endomorphism-monoid/involutions} preserving the singularity data, triangulation and $R_{\IA}$.

The data representing the root are
$$
E_{\IA}=(\mu:S\to B,\ \gamma,\ \chi),\qquad
\chi:H_2(S,\ZZ)\xrightarrow{\sim}\lkt,\qquad \chi(f)=e,
$$
where $\mu$ is a @{term:def:lagrangian/initial-lagrangian} [torus]{.other-sense} fibration of a symplectic @{term:def:k3-surface/k3-surface} $(S,\omega)$, $f$ is its @{term:def:base-scheme/fibre} class, and $\chi$ is an isometry. Here $\gamma=\sum_a(\gamma_a,v_a)$ is a local-system-valued one-cycle of [@AET23, Construction 2.39]: the $\gamma_a$ are oriented @{term:def:free-category/paths}, the $v_a$ are [parallel]{.other-sense} integral tangent vectors along them, their signed sum is zero at a [regular]{.other-sense} endpoint, and at an $I_1$ endpoint their sum belongs to the monodromy-invariant direction. The affine @{term:def:endomorphism-monoid/involutions} preserve this cycle, with their derivatives acting on its vector coefficients. The marking induces
$$
\bar\chi:f^\perp/\ZZ f\xrightarrow{\sim}e^\perp/\ZZ e,
\qquad
\bar\chi([\Sigma_\gamma])=\bar\alpha,
\qquad
\bar\chi([\omega])=\lambda,
$$
using [Poincaré]{.other-sense} duality for $[\omega]$. The class $[\Sigma_\gamma]$ is the visible-surface class modulo $f$ of [@AET23, Construction 2.39 and the paragraph after Example 2.41].

A @{term:def:coble-integral-affine-tuple/full-lift} of this datum additionally specifies the closing two-chains in the @{term:def:base-scheme/fibres} used to construct $\Sigma_\gamma$ and requires
$$
\chi([\Sigma_\gamma]_{\rm full})=\alpha\quad\text{in }\lkt.
$$
An @{term:def:isomorphism-of-objects/isomorphism} of generic tuples is an integral-affine @{term:def:isomorphism-of-objects/isomorphism} $a:B\to B'$ preserving the triangulation, singularity and divisor data, conjugating the two @{term:def:endomorphism-monoid/involutions} and carrying $\gamma$ to $\gamma'$, together with a fibre-preserving symplectomorphism $F:S\to S'$ over $a$ such that $\chi'F_*=\chi$. For @{term:def:coble-integral-affine-tuple/full-lifts} it also carries the specified closing chains to those of the @{term:def:codomain-of-a-map/target}. @{term:def:isomorphism-of-objects/initial-isomorphisms} of the divisor data include the component-pair and line-bundle @{term:def:isomorphism-of-objects/isomorphisms}.

For a non-generic Type III @{term:def:singular-integral-affine-surface/sphere} $B_0$, the datum includes a specified family $B_t$ for $0<t\leq1$ of generic tuples converging to $B_0$, and a specified family of @{term:def:nodal-curve/nodal} slides $B_t\to B'_t$ for which $B'_t$ remains generic at $t=0$. It includes the corresponding [torus]{.other-sense} fibrations, the @{term:def:transport-and-monodromy/parallel-transport} of the cycle and markings through the slides, and the limiting divisor and affine-involution data on $B_0$. @{term:def:coble-integral-affine-tuple/initial-full-lifts} include transport of their @{term:def:homology/homology} classes. @{term:def:isomorphism-of-objects/initial-isomorphisms} are germs of @{term:def:isomorphism-of-objects/isomorphisms} of these families preserving the slide and transport data.

For Type II, the limiting @{term:def:base-scheme/base} is a subdivided integral-affine interval $B_0=[0,m]$. The datum retains a specified collapsing family of Type III @{term:def:singular-integral-affine-surface/spheres} with their root cycles, markings, divisor data and affine @{term:def:endomorphism-monoid/involutions} for $t>0$, as well as the limiting weighted interval and its two commuting actions. @{term:def:isomorphism-of-objects/initial-isomorphisms} must extend over the interval and preserve the specified collapse and transport. The interval alone is not an $E_{\IA}$ datum.
:::

The choices of closing chains differ by multiples of $f$; thus the quotient marking does not select a full root lift [@AET23, paragraph after Example 2.41]. For a generic @{term:def:singular-integral-affine-surface/sphere} realized by a @{term:def:kulikov-model}, [@AET23, Theorem 2.43] identifies the @{term:def:base-scheme/fibre} with the @{term:cons:lefschetz-periods} and the symplectic class with the monodromy invariant in the cusp quotient. Its extension to the specified non-generic constructions uses the regularizing families and @{term:def:nodal-curve/nodal} slides of [@AET23, Theorem 6.29]; those slides can destroy the @{term:def:endomorphism-monoid/involution} symmetry. Type II component and gluing constructions are given in [@AET23, Construction 6.30], whereas Remark 6.31 proposes a general Type II monodromy analogue.

The realization problems @prob:affine-realization and @prob:cusp2-primed-marking-dictionary ask for an isometry from the marked @{term:not:hyperbolic-polytope-setting/mirror} @{term:def:homology/homology} to the cohomology of the nearby algebraic K3 @{term:def:base-scheme/fibre}, carrying the full chosen root to the prescribed divisor class and intertwining the @{term:def:endomorphism-monoid/involution} actions and component specializations.

## Heegner-wall specialization of an AEGS integral-affine model {#sec-heegner-affine-specialization}

Suppose a root-marked degeneration approaches a Type III cusp [represented]{.other-sense} by $e$, with monodromy logarithm
$$
N(x)=(x,e)\lambda-(x,\lambda)e.
$$
The @{term:def:coble-marked-root/marked-root} satisfies $N\alpha=0$. Since $e,\lambda$ are linearly independent, this implies $(\alpha,e)=(\alpha,\lambda)=0$; the monodromy formula is [@AE23, Theorem 3.13].

If $\alpha$ is [represented]{.other-sense} by a visible @{term:def:free-category/path} in the chosen integral-affine model, the second equation says that the @{term:def:free-category/path} has zero affine [length]{.other-sense}.
The corresponding pair of [parallel]{.other-sense} $I_1$ singularities coalesces to an $I_2$ singularity.
This is the same local operation used by AEGS for crossed nodes, but in the Coble problem it records the persistent $A_1$ singularity of the K3 cover.

::: {.proposition #prop:cusp2-root-wall-stable-type title="The stable type at the cusp-$2$ root wall"}
Specialize AEGS Example 4.15 from $\ell_{10}=2$ to $\ell_{10}=0$, retaining its other coordinates, so that $\ell=(0,1,0^7,0,0^7,1,0)$. The monodromy invariant is the null vector
$$
\lambda=\alpha_1+\alpha_3+2(\alpha_4+\cdots+\alpha_{16})+\alpha_{17}+\alpha_{19},
\qquad
\lambda^2=0,
$$
whose root coordinates are $\ell$. The point is a Type II ray of the cusp-$2$ Coxeter fan. The @{term:def:coxeter-subdiagram} $G=\{i:\ell_i=0\}$ is the [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} $17$-node diagram $\widetilde D_{16}$, and $\Gamma(X_0)$ is a segment. In particular, this point has Type II component type $\widetilde D_{16}$, whereas ${}^{\prime}A'_{15}$ and its folded label ${}_2'B'_8$ are Type III types.
:::

::: {.proof proves="prop:cusp2-root-wall-stable-type"}
- **<1>1.** The Gram matrix of [@AEGS25, Figure 5] for the cusp @{term:def:lattice/lattice} $(18,0,0)_1$ is the chain $\alpha_2-\cdots-\alpha_{18}$ with $\alpha_1$ attached to $\alpha_4$ and $\alpha_{19}$ attached to $\alpha_{16}$, all roots of square $-2$. With it, $\lambda\cdot\alpha_i=\ell_i$ for every $i=1,\ldots,19$, and $\lambda^2=0$; the computation is `computations/reports/coble_cusp2-wall-null.py`, and its run is recorded beside it.
- **<1>2.** [@AEGS25, Definition 5.1] names the "Type II rays $R_{\ge0}v$ generated by vectors with $v^2=0$ on the boundary of $C_\QQ$" and states that "[t]hese are in bijection with the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of $G$"; [@AEGS25, §4.2] states that "for Type II degenerations $\Gamma(X_0)$ is a segment". So the zero-square invariant of <1>1 is a Type II ray, and $\Gamma(X_0)$ is a segment.
- **<1>3.** $G$ is the $17$-node diagram $\{\alpha_1,\alpha_3,\ldots,\alpha_{17},\alpha_{19}\}$: the chain $\alpha_3-\cdots-\alpha_{17}$ with the two leaves $\alpha_1$ at $\alpha_4$ and $\alpha_{19}$ at $\alpha_{16}$. Its Gram matrix has @{term:def:rank-of-free-module/rank} $16$ and the positive null vector $\lambda$; it is the affine two-forked $\widetilde D_{16}$ diagram of [@AEGS25, §6.4]. It is [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic}: adjoining $\alpha_2$ or $\alpha_{18}$ gives an $18$-node diagram of @{term:def:coxeter-subdiagram/rank} $18$, and an $18$-node @{term:def:elliptic-subdiagram/parabolic} diagram would have @{term:def:coxeter-subdiagram/rank} $17$. So $\Gamma(X_0)$ is a segment.
- **<1>4.** Q.E.D.
:::

::: {.proposition #prop:cusp2-typeii-normalization title="The normalized Type II boundary at the null point"}
At the null point $\ell_{10}=0$, the normalized K3 @{term:def:ksba-compactification/stable} component is the retained $\widetilde D_{16}$ component, namely the $1$-cusp $245$ of AEGS Figure 9. Because $245$ is a single rectangle, [@AEGS25, Proposition 4.8] @{term:def:group-orbit/preserves} every component of the Type II half-divisor central @{term:def:base-scheme/fibre}. On every [elliptic]{.other-sense} double curve the @{term:def:endomorphism-monoid/involution} has exactly four fixed points, and there are no other fixed points on that @{term:def:base-scheme/fibre}.

Suppose that a [regular]{.other-sense} @{term:def:dlt-model/half-divisor-model} in the scope of Proposition 4.8 realizes the @{term:def:saturation/primitive} length-one invariant of @prop:cusp2-245-typeii-model, so that $X_0=V_1\cup_E V_2$. Write $\sigma_i=\iota_{\mathrm{En}}|_{V_i}$, $W_i=V_i/\langle\sigma_i\rangle$, and $D_i=E/\langle\sigma_i|_E\rangle$. Then:
1. the nonnormal quotient $Z_0=X_0/\iota_{\mathrm{En}}$ has normalization $W_1\sqcup W_2$, with the two boundary curves $D_1,D_2$ identified to its reduced conductor $D\cong\mathbb P^1$;
2. each $W_i$ has four $A_1$ singularities on $D_i$, at the @{term:def:codomain-of-a-map/images} of the four fixed points on $E$, and $D_i$ is a smooth Weil divisor which is not Cartier at those points;
3. $K_{W_i}+D_i$ has local Cartier @{term:def:index-of-log-del-pezzo-surface/index} exactly $2$ at each of those points, and the dualizing sheaf of $Z_0$ has local Cartier @{term:def:index-of-log-del-pezzo-surface/index} exactly $2$ at each @{term:def:codomain-of-a-map/image} of a fixed point;
4. the four distinguished branch points on $D$ recover the @{term:def:isomorphism-of-objects/isomorphism} class of $E$, hence $j(E)$, before any subsequent @{term:def:ksba-compactification/stable} contraction. There is no quotient by a nonzero $2$-torsion translation, no isogeny and no [elliptic]{.other-sense} self-gluing here.

Separately, the retained @{term:def:ksba-compactification/stable} Enriques component has index-two type ${}_2\widetilde B_8$ in the classification of [@AEGS25, §7.4 and Lemma 6.5(3)]. With $n=4$, that lemma gives
$$
\widetilde D_{16}:2={}_2\widetilde B_8\subset\widetilde D_{10}''.
$$
In the notation of [@AEGS25, §6.5], under which $\alpha:2={}_2\beta\subset\gamma$ records the type $\alpha$ of $X\to Y$, the type ${}_2\beta$ of the index-two cover $Z\to W$ and the type $\gamma$ of the index-one cover $Z'\to W$, the third entry $\widetilde D_{10}''$ is the type of $Z'$ and is not a del Pezzo quotient or a direct Coble quotient: the del Pezzo quotient of $X$ is the different surface $Y=X/\iota_{\mathrm{dP}}$.

On the corresponding normalized index-two-cover pair $(Z,D_Z)$, [@AEGS25, Proposition 6.1(6)] gives the [exact]{.other-sense} order-two assertion $2(K_Z+D_Z)\sim0$ and $K_Z+D_Z\not\sim0$. This is a statement about the retained normalized pair, distinct from the local indices on $W_i$ above. Moreover, the proof of [@AEGS25, Theorem 5.9] recovers the Enriques Baily--Borel modulus from the @{term:def:ksba-compactification/stable-pair} itself: for an [elliptic]{.other-sense} double curve it is the curve's $j$-invariant, and for a $\mathbb P^1$ double curve with four distinguished $A_1$ points on a component containing it, it is the $j$-invariant of the double cover of $\mathbb P^1$ branched at those four points. The single-rectangle action selects the second alternative here. Thus the Enriques modulus is the $j$-invariant of the double cover branched at the four distinguished points; their cross-ratio depends on the degeneration.

The retained component, its gluing and branch-point coordinates, and the direct Coble action for a chosen realization are the subject of @prob:cusp2-245-stable-conductor-comparison.
:::

::: {.proof proves="prop:cusp2-typeii-normalization"}
- **<1>1.** The zero diagram is $\widetilde D_{16}$, with its positive null monodromy vector. Figure 9 identifies this maximal-parabolic diagram as $1$-cusp $245$. Discarding the irrelevant connected components gives the normalized K3 stable-component type $\widetilde D_{16}$ [@AEGS25, Figure 9 and §7.2].
- **<1>2.** Figure 4 draws $245$ with one rectangular border; the double rectangles in that figure are $12,13,14,15$. Figure 3 and the paragraph following it associate the single rectangle with $(8,6,0)_0$, whose Type II segment is fixed, and distinguish it from the segment-flipping case $(8,8,0)_0$. Proposition 4.8 then gives component preservation, four fixed points on every [elliptic]{.other-sense} double curve, and no other fixed points on $X_0$. [@AEGS25, Figures 3--4 and Proposition 4.8.]
- **<1>3.** Apply <1>2 to the assumed length-one @{term:def:dlt-model/half-divisor-model}. Each $V_i$ is preserved, not exchanged. The quotient map $E\to D_i$ has @{term:def:degree-of-finite-morphism/degree} two, with exactly four simple branch points, and Riemann--Hurwitz reads
  $$
  0=2g(E)-2=2(2g(D_i)-2)+4,
  $$
  so $g(D_i)=0$. The two $D_i$ are identified by the same quotient of the original gluing @{term:def:endomorphism-monoid/involution} on $E$, giving the common reduced conductor $D\cong\mathbb P^1$. Equation (6) of Proposition 4.8 describes the local quotient at a fixed point; restricting it to either branch of $xz=0$ gives $\mathbb A^2/(x,y)\mapsto(-x,-y)$, an $A_1$ singularity. Thus each $W_i$ has exactly four such singularities on $D_i$, and the normalization of the @{term:def:base-scheme/fibre-product} is $W_1\sqcup W_2$ as claimed. [@AEGS25, Proposition 4.8 and the proof of its equation (6).]
- **<1>4.** On one branch, put $a=x^2$, $b=xy$, and $c=y^2$. The completed invariant ring is
  $$
  \mathbb C[[a,b,c]]/(ac-b^2).
  $$
  This is an $A_1$ surface. The conductor on it is $(a,b)$, parametrized by $c$, whereas $(a)=2D_i$ as divisors. The ideal $(a,b)$ needs two generators modulo the [maximal]{.other-sense} ideal, so $D_i$ is not Cartier there, while $2D_i$ is Cartier. The $A_1$ surface is Gorenstein; consequently $K_{W_i}+D_i$ has [exact]{.other-sense} local Cartier @{term:def:index-of-log-del-pezzo-surface/index} $2$.
  For the nonnormal central quotient, the dualizing generator obtained from equation (6) is the residue of $dx\wedge dy\wedge dz$ divided by $d(xz)$. Simultaneous negation of $x,y,z$ sends $dx\wedge dy\wedge dz$ to its negative and @{term:def:group-orbit/preserves} $xz$, so this residue is anti-invariant. Its square descends. A locally Cartier [canonical]{.other-sense} generator would pull back to an invariant unit multiple of an anti-invariant generator on the covering side, where the dualizing sheaf is trivial. That unit would take a nonzero value at the fixed point and hence could not change sign. The central dualizing class therefore has [exact]{.other-sense} local Cartier @{term:def:index-of-log-del-pezzo-surface/index} $2$ as well. This conductor calculation does not add $D$ a second time to $K_{Z_0}$.
- **<1>5.** Send three of the four branch points on $D\cong\mathbb P^1$ to $0,1,\infty$ by a Möbius transformation, and let $\lambda$ be the fourth. The smooth @{term:def:projective-variety/projective} model of
  $$
  y^2=x(x-1)(x-\lambda)
  $$
  is the double cover of $D$ branched at precisely those four points. Hence the four marked conductor points recover the precontraction [elliptic]{.other-sense} curve $E$ up to @{term:def:isomorphism-of-objects/isomorphism}.
- **<1>6.** [@AEGS25, §7.4] says that the folded Type II surfaces are described in §6.5 for cusp $5$ and in §6.6 for cusps $2,3,4$. Therefore the relevant Type II surface at cusp $245$ is in the scope of [@AEGS25, Lemma 6.5 and Proposition 6.1]. Lemma 6.5(3) at $n=4$ supplies the displayed formula. Proposition 6.1(6) places ${}_2\widetilde B_8$ on the index-two cover and Proposition 6.1(4) places $\widetilde D_{10}''$ on the index-one cover $Z'$. Corollary 4.9 permits taking the @{term:def:ksba-compactification/stable} model of the anticanonical component before quotienting, so this is a stable-component classification rather than an assertion about the @{term:def:index} of either precontraction pair $(W_i,D_i)$. None of these statements supplies a direct Coble @{term:def:endomorphism-monoid/involution} or its fixed curve.
- **<1>7.** For the retained normalized pair of Proposition 6.1, its clause (6) gives $2(K_Z+D_Z)\sim0$ but $K_Z+D_Z\not\sim0$, i.e. order two. This is neither an index-one claim nor a transfer of the local @{term:def:index-of-log-del-pezzo-surface/index} from an arbitrary $W_i$.
  The proof of Theorem 5.9 states exactly two Type II recovery possibilities: an [elliptic]{.other-sense} double curve, or a $\mathbb P^1$ double curve with four distinguished $A_1$ points on a component containing it. In the second case, it identifies the corresponding $j$-invariant with that of the double cover of $\mathbb P^1$ branched over these four points. Because <1>2 places 245 in the component-preserving single-rectangle case, the retained @{term:def:ksba-compactification/stable-pair} belongs to this four-point alternative. That proves recovery of the Enriques Baily--Borel modulus from the @{term:def:ksba-compactification/stable-pair}, not from a hypothetical isogeny. No numerical fourth coordinate is assigned from the diagram alone.
- **<1>8.** Q.E.D.
:::

::: {.proposition #prop:cusp2-245-typeii-model title="The end components and primitive monodromy of the Type II fibre at 245"}
Let $X\to(C,0)$ be a @{term:def:kulikov-model} of the cusp-$2$ Type II degeneration at $\ell=(0,1,0^7,0,0^7,1,0)$, so that $X$ is smooth, $K_X\sim0$ and $X_0$ has reduced normal crossings. Then:

1. $X_0=V_1\cup_E V_2$ has exactly one [elliptic]{.other-sense} double curve and two end components. On each end $K_{V_i}=-E$ by [@AE23, Proposition 3.3(1)], and the two normal @{term:def:degree-line-bundle-curve/degrees} satisfy
   $$
   E^2|_{V_1}+E^2|_{V_2}=0.
   $$
   No equality of those two individual @{term:def:degree-line-bundle-curve/degrees}, and consequently no common value of $E^2|_{V_i}$ or $K_{V_i}^2$, follows from component preservation.
2. The monodromy invariant $\lambda$ is @{term:def:saturation/primitive} in $\delta^\perp/\delta$.
3. If the model is moreover a [regular]{.other-sense} @{term:def:dlt-model/half-divisor-model} in the scope of [@AEGS25, Proposition 4.8], each $V_i$ is preserved by the @{term:def:enriques-surface/enriques-involution}.

The $17$-node $\widetilde D_{16}$ of [@AEGS25, Figure 9] remains the @{term:def:parabolic-subdiagram} of the cusp fan, with roots realized as visible curves on the [mirror]{.other-sense} K3 of [@AEGS25, §4.3], not as a claimed configuration on one end $V_i$. The two-component Kulikov central @{term:def:base-scheme/fibre} and the retained KSBA @{term:def:ksba-compactification/stable} @{term:def:base-scheme/fibre} are different objects.
:::

::: {.proof proves="prop:cusp2-245-typeii-model"}
- **<1>1.** At $\lambda^2=0$ the number of double curves is the imprimitivity of $\lambda\in\delta^\perp/\delta$, with $\delta$ @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic}, by [@AE23, Theorem 3.13] and its notation. These two objects are the same under the marked cusp identification $e\leftrightarrow\delta$: [@AEGS25, Definition 3.5 and §3.1] identify $\overline T_{\mathrm{dP}}=e^\perp/e$ with $U\oplus E_8^2$, and [@AEGS25, §4.1 and Theorem 4.4] use $\lambda$ in that @{term:def:lattice/lattice} as the monodromy invariant of the Kulikov @{term:def:coble-divisor-model}. Thus primitivity in the AEGS model transfers through the identification rather than by a match of notation.
  The @{term:def:saturation/primitive} argument is a single pairing: $\ell_2=(\lambda,\alpha_2)=1$ by [@AEGS25, Definition 4.1], so if $\lambda=kv$ in the cusp @{term:def:lattice/lattice} then $1=k(v,\alpha_2)$ and $k=1$. Independently, in the explicit unimodular @{term:def:based-module} of the cusp coordinate model, the recorded coordinates include [odd]{.other-sense} entries, again showing $\lambda\notin2(U\oplus E_8^2)$ (`computations/reports/coble_cusp2-quotient-imprimitivity.py`). [@AE23, Theorem 3.13] therefore gives the stated two ends. [@AEGS25, Example 4.16] is a different degeneration at cusp $41$.
- **<1>2.** [@AE23, Proposition 3.3(2)] gives $E^2|_{V_1}+E^2|_{V_2}=2g(E)-2=0$. Proposition 3.3(1) gives $K_{V_i}=-E$ at an end. Component preservation gives no @{term:def:isomorphism-of-objects/isomorphism} between $(V_1,E)$ and $(V_2,E)$, so their two normal @{term:def:degree-line-bundle-curve/degrees} need not be equal.
- **<1>3.** Because $245$ is single-rectangled, [@AEGS25, Proposition 4.8] @{term:def:group-orbit/preserves} every component under the [regular]{.other-sense} half-divisor hypothesis. This supplies no identification of the quotient with a retained @{term:def:ksba-compactification/stable} component; that [comparison]{.other-sense} is addressed separately.
- **<1>4.** Q.E.D.
:::

The [regular]{.other-sense} Coble action and its compatible dlt contraction are sought in @prob:cusp2-equivariant-contraction. The @{term:def:dlt-model} of [@AEGS25, Remark 4.11] concerns the birational @{term:def:enriques-surface/enriques-involution}, whereas @cons:coble-involution specifies an isometry of the K3 @{term:def:lattice/lattice} and @thm:cusp2-no-regular-coble-involution gives an obstruction on a smooth model carrying three specified curve classes.

::: {.remark #rmk:cusp2-245-three-objects title="Three objects at 245"}
(i) The Kulikov half-divisor central @{term:def:base-scheme/fibre} $X_0=V_1\cup_E V_2$ of @prop:cusp2-245-typeii-model, under the regular-model hypothesis: one [elliptic]{.other-sense} double curve and two preserved end components.
(ii) Its *nonnormal Enriques quotient* $Z_0=X_0/\iota_{\mathrm{En}}$, with normalization $W_1\sqcup W_2$, rational conductor $D$, four $A_1$ points on each normalized end, and the local indices proved in @prop:cusp2-typeii-normalization. [@AEGS25, Proposition 4.8] states for the total family that $K_{\mathcal Z}+\epsilon\mathcal R_{\mathcal Z}$ is relatively big and @{term:def:nef-cone/nef} over $C$ and that $\mathcal R_{\mathcal Z}$ contains no log @{term:def:mmp-singularities/canonical} centre.
(iii) The retained @{term:def:ksba-compactification/stable} output of [@AEGS25, Corollary 4.9], namely the central @{term:def:base-scheme/fibre} of $\operatorname{Proj}_C\bigoplus_{n\ge0}H^0(\mathcal Z,n\mathcal R_{\mathcal Z})$, whose normalized Enriques stable-component type is supplied by @prop:cusp2-typeii-normalization from §7.4 and Lemma 6.5(3), not by identifying it with an end of (ii).
:::

::: {.proposition #prop:cusp2-245-central-section-ring title="The central section ring at 245"}
Let $A=\mathcal O_{C,0}$, and let $(\mathcal Z,\mathcal R_{\mathcal Z})$ be a [regular]{.other-sense} @{term:def:dlt-model/half-divisor-model} as above, after shrinking $C$ if necessary.
Put $Z=Z_0$, and let $\mathcal L=\mathcal O_{\mathcal Z}(r\mathcal R_{\mathcal Z})$ and $L=\mathcal O_Z(rR_{Z_0})$ for a positive Cartier multiple $r$.
Then:
1. $H^i(Z,L^{\otimes m})=0$ for every $i>0$ and $m>0$;
2. if $t$ is a uniformizer of $A$, restriction gives a graded @{term:def:isomorphism-of-objects/isomorphism}
   $$
   \qty{\bigoplus_{m\ge0}H^0(\mathcal Z,\mathcal L^{\otimes m})}\otimes_A A/(t)
   \xrightarrow{\sim}
   \bigoplus_{m\ge0}H^0(Z,L^{\otimes m});
   $$
   consequently the central @{term:def:base-scheme/fibre} of the output of [@AEGS25, Corollary 4.9] is $\operatorname{Proj}\bigoplus_{m\ge0}H^0(Z,L^{\otimes m})$;
3. $L$ is semiample.
::::

::: {.proof proves="prop:cusp2-245-central-section-ring"}
- **<1>1.** The finite quotient of the smooth total space $\mathcal X$ by $\iota_{\mathrm{En}}$ is klt by the finite-cover criterion [@KM98, Proposition 5.20].
  Work with the pair $(\mathcal Z,0)$. By [@AEGS25, Proposition 4.8 and its proof], $K_{\mathcal Z}$ is numerically trivial and $K_{\mathcal Z}+\epsilon\mathcal R_{\mathcal Z}$ is relatively big and @{term:def:nef-cone/nef} over $C$.
  Hence $\mathcal R_{\mathcal Z}$ is relatively big and @{term:def:nef-cone/nef}. For every $m>0$, $m\mathcal L-K_{\mathcal Z}$ is relatively @{term:def:nef-cone/nef} and log big over $C$.
  Fujino's relative vanishing theorem gives
  $$
  R^if_*\mathcal O_{\mathcal Z}(m\mathcal L)=0,\qquad i>0,
  $$
  and hence $H^i(\mathcal Z,\mathcal L^{\otimes m})=0$ over the affine local @{term:def:base-scheme/base} (see [@Fuj14, Theorem 1.10]).
- **<1>2.** For $m>0$, flatness gives the @{term:def:exact-pair}
  $$
  0\to\mathcal L^{\otimes m}\xrightarrow{t}\mathcal L^{\otimes m}\to L^{\otimes m}\to0.
  $$
  Its long @{term:def:exact-pair}, together with <1>1, gives both $H^i(Z,L^{\otimes m})=0$ for $i>0$ and the required restriction @{term:def:isomorphism-of-objects/isomorphism} in @{term:def:graded-object/degree} $m$.
  In @{term:def:graded-object/degree} zero, proper flatness and the connected integral generic @{term:def:base-scheme/fibre} give $H^0(\mathcal Z,\mathcal O_{\mathcal Z})=A$, while connectedness, reducedness and projectivity of $Z$ give $H^0(Z,\mathcal O_Z)=\bC$.
  Restriction identifies these unit components and [preserves]{.other-sense} multiplication. Taking a Veronese does not change relative Proj, and relative Proj @{term:def:relative-evaluation/commutes} with this @{term:def:base-scheme/base-change}, proving the second assertion.
- **<1>3.** Apply Fujino's relative basepoint-free theorem to $(\mathcal Z,0)$ with $\mathcal L$ and real coefficient $a=1$: $\mathcal L$ is relatively @{term:def:nef-cone/nef} and $\mathcal L-K_{\mathcal Z}$ is relatively @{term:def:nef-cone/nef} and log big over $C$.
  Consequently $\mathcal O_{\mathcal Z}(m\mathcal L)$ is relatively generated for $m\gg0$ [@Fuj14, Theorem 1.16], so its central restriction $L$ is semiample.
- **<1>4.** Q.E.D.
::::

::: {.proposition #prop:cusp2-245-null-curves-on-positive-ends title="Null curves on a positive smooth rational end"}
Let $V$ be a smooth @{term:def:projective-variety/projective} rational surface with $K_V=-E$ for an integral [elliptic]{.other-sense} curve $E$, and let $H$ be a big, @{term:def:nef-cone/nef} divisor class on $V$. Every integral curve $C\subset V$ with $C\ne E$ and $H\cdot C=0$ is smooth rational and has exactly one of
$$
(C^2,E\cdot C)=(-1,1)\qquad\text{or}\qquad(-2,0).
$$
Their full intersection matrix is @{term:def:definiteness/negative-definite}. If $\sigma\in\operatorname{Aut}(V)$ @{term:def:group-orbit/preserves} $H$ and $E$, it @{term:def:group-orbit/preserves} this null-curve set and its intersections.
:::

::: {.proof proves="prop:cusp2-245-null-curves-on-positive-ends"}
- **<1>1.** Since $H$ is big, Hodge [index]{.other-sense} gives $C^2<0$. Since $C\ne E$ and $E$ is integral, $E\cdot C\ge0$. @{term:not:divisor-adjunction/initial-adjunction} with $K_V=-E$ reads
  $$
  C^2-E\cdot C=2p_a(C)-2.
  $$
  The left side is at most $-1$, while the right side is at least $-2$. Hence the two displayed solutions are the only integer possibilities, and in either case $p_a(C)=0$. An integral curve of [arithmetic]{.other-sense} genus zero is a smooth rational curve.
- **<1>2.** Every numerical linear combination of the null classes lies in $H^\perp$, on which the intersection form is @{term:def:definiteness/negative-definite} by Hodge [index]{.other-sense}. The curve classes are linearly independent: otherwise [split]{.other-sense} a nonzero real numerical relation into effective real divisors $A$ and $B$ with disjoint supports and $A\equiv B$. Both sides are nonzero, since an @{term:def:ample-line-bundle} divisor has positive @{term:def:degree-line-bundle-curve/degree} on every nonzero effective real divisor. Thus $A^2<0$, because $A$ is nonzero numerically and $H\cdot A=0$, but $A^2=A\cdot B\ge0$ because the supports are disjoint, a contradiction. The intersection matrix is therefore @{term:def:definiteness/negative-definite}. The invariance under $\sigma$ follows from $\sigma(H)=H$ and $\sigma(E)=E$, together with functoriality of intersections under automorphisms.
- **<1>3.** Q.E.D.
:::

::: {.problem #prob:cusp2-245-stable-conductor-comparison title="The retained conductor at 245"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

For a chosen realization of the Type II degeneration, identify the normalized map from the nonnormal central quotient $Z_0$ of @prop:cusp2-typeii-normalization to the central @{term:def:ksba-compactification/stable} @{term:def:injective-map/fibre} of @prop:cusp2-245-central-section-ring. State which curves and conductor strata are contracted, how the resulting normalized component is identified with the index-two ${}_2\widetilde B_8$ surface of [@AEGS25, §7.4 and Lemma 6.5(3)], and give the retained total double boundary, the gluing parameters and the four branch-point coordinates explicitly.
The retained normalized component has index-two type ${}_2\widetilde B_8$ and its four-point double cover recovers the Enriques Baily--Borel modulus by @prop:cusp2-typeii-normalization; $\widetilde D_{10}''$ is the type of the index-one cover $Z'$. Determine the marked four-point set for the chosen realization.

Construct the marked family with its component @{term:def:period-map/periods} and gluing, effective @{term:def:numerical-polarization/polarization} classes and positive restrictions, [complete]{.other-sense} effective null configurations and boundary intersections. Determine $E^2$ and $H\cdot E$ on each smooth preserved end, including whether the [elliptic]{.other-sense} conductor $E$ itself is null. Compute the normalized contraction and its conductor @{term:def:pullback-square/pushout}. If Coble compatibility is used, construct a [regular]{.other-sense} $\iota_{\mathrm{Co}}$ with the prescribed @{term:def:lattice/lattice} action, effective fixed curve and preserved ramification, commuting with the other required @{term:def:endomorphism-monoid/involution}. On a smooth model carrying the curves $C_9,C_{10},C_{11}$ of @thm:cusp2-no-regular-coble-involution, the @{term:def:reflection-in-a-vector/reflection} $w_{\alpha_{10}}$ negates the effective class of $C_{10}$; the contracted or @{term:def:dlt-model} must resolve that effectivity obstruction. The direct Coble fixed curve, conductor and @{term:def:ksba-compactification/stable-pair} are to be constructed as in @prob:cusp2-equivariant-contraction, @prob:algebraic-extension, @prob:dlt-quotient, @prob:stable-proj and @prob:component-classification.

::::

::: {.definition #def:coble-root-specialization-objects title="The root closure, central scheme, divisorial cycle, and component curves" defines="one-dimensional fundamental cycle; pure curve; root-closure|$\mathcal E^{\mathrm{ad}}$; stable-closure|$\mathcal E^{\mathrm{st}}$; pure-fibre|$F^{\mathrm{pur}}$"}
Assume an actual marked degeneration over a complex DVR $A$ with uniformizer $t$ has been constructed. Fix $\kappa\in\QQ$ with $0<\kappa<1$ and the generic smooth rational root $E_\eta$ of the resolved K3 cover, with $B_\kappa=R+\kappa E$ and $B_\kappa E_\eta=2(1-\kappa)>0$. Let
$$
f:\mathcal X^{\mathrm{ad}}\longrightarrow\mathcal X^{\mathrm{st}}
$$
be its actual @{term:def:ksba-compactification/stable} contraction from a [regular]{.other-sense} adapted @{term:def:coble-divisor-model} for a Cartier multiple of $B_\kappa$, an @{term:def:isomorphism-of-objects/isomorphism} on the generic @{term:def:ksba-compactification/stable-pair}.

Write @{term:def:coble-root-specialization-objects/root-closure} and $\mathcal E^{\mathrm{st}}$ for the scheme-theoretic closures of $E_\eta$ in these two total spaces.

1. $F^{\mathrm{ad}}=\mathcal E^{\mathrm{ad}}\times_A k$ and $F=\mathcal E^{\mathrm{st}}\times_A k$ are the [ordinary]{.other-sense} @{term:def:scheme-as-lrs/scheme} @{term:def:base-scheme/fibres}.
2. $Z=[F]_1$ is the @{term:def:coble-root-specialization-objects}, with multiplicities given by [lengths]{.other-sense} at the generic points of its curve components. It forgets all zero-dimensional embedded structure.
3. Let $T_0\subset\mathcal O_F$ be its largest subsheaf supported in dimension zero, and define the @{term:def:coble-root-specialization-objects/pure-curve} $F^{\mathrm{pur}}$ by $\mathcal O_{F^{\mathrm{pur}}}=\mathcal O_F/T_0$. This is a specified @{term:def:scheme-as-lrs/scheme} structure, not a construction from the cycle $Z$ alone.
4. The central relative-Mumford marking has its own divisorial @{term:def:pullback-of-divisor/pullback} and associated cycle. Its generic Cartier data agree with the closure's data; this does not identify its chosen @{term:def:scheme-as-lrs/scheme} extension with the [ordinary]{.other-sense} @{term:def:base-scheme/fibre} $F$.
5. The scheme-theoretic [image]{.other-sense} of $F^{\mathrm{ad}}\to X^{\mathrm{st}}_0$ is a further object. Formation of a scheme-theoretic [image]{.other-sense} is not being assumed to commute with passage to the central @{term:def:base-scheme/fibre}.
6. On the normalized @{term:def:ksba-compactification/stable} components $\nu:\coprod V_i\to X^{\mathrm{st}}_0$, the root's strict-transform divisorial data are obtained from its restriction away from the conductor. The component curves, their @{term:def:scheme-as-lrs/scheme} structures and their conductor identifications must be specified separately. They are not interchangeable with the single cycle $Z$.
:::

::: {.proposition #prop:coble-root-specialization-scheme-facts title="Flatness, genus and cycle pushforward for the root"}
Under @def:coble-root-specialization-objects, both total root closures are integral and @{term:def:flat-morphism/flat} over $A$, and
$$
\chi(\mathcal O_{F^{\mathrm{ad}}})=\chi(\mathcal O_F)=1.
$$
The adapted @{term:def:base-scheme/fibre} $F^{\mathrm{ad}}$ is a pure one-dimensional Cohen--Macaulay @{term:def:complete-intersection-variety}, with [arithmetic]{.other-sense} genus zero and
$$
\deg\qty{\mathcal O_{\mathcal X^{\mathrm{ad}}}
  (\mathcal E^{\mathrm{ad}})|_{F^{\mathrm{ad}}}}=-2.
$$
For the @{term:def:ksba-compactification/stable} @{term:def:base-scheme/fibre}, put $\ell=\operatorname{length}(T_0)$. Then
$$
[F^{\mathrm{pur}}]_1=Z,\qquad
\chi(\mathcal O_{F^{\mathrm{pur}}})=1-\ell,\qquad
p_a(F^{\mathrm{pur}})=\ell.
$$
In particular, flatness proves $p_a(F)=0$ for the possibly embedded-point @{term:def:scheme-as-lrs/scheme} $F$; it proves genus zero for the @{term:def:coble-root-specialization-objects/pure-curve} $F^{\mathrm{pur}}$ precisely when $\ell=0$.

The proper cycle pushforward satisfies
$$
f_{0,*}[F^{\mathrm{ad}}]_1=Z.
$$
For the semiample extension of $B_\kappa$ on the adapted model, its total @{term:def:degree-line-bundle-curve/degree} on $F^{\mathrm{ad}}$ is $2(1-\kappa)>0$. Hence the @{term:def:ksba-compactification/stable} contraction retains a component of this cycle. If the Coble @{term:def:endomorphism-monoid/involution} extends regularly on the @{term:def:ksba-compactification/stable} family and fixes $E_\eta$ pointwise, then $F$ is contained in its central fixed @{term:def:scheme-as-lrs/scheme}.
:::

::: {.proof proves="prop:coble-root-specialization-scheme-facts"}
The closure of the integral generic root is integral and dominates the trait. Thus multiplication by $t$ on each closure is @{term:def:injective-map/injective}, and torsion-freeness over a DVR proves flatness. Proper @{term:def:flat-morphism/flat} Euler-characteristic invariance gives the two equalities $\chi=1$, since $E_\eta$ is a smooth rational curve [@stacks-0B9T, Lemma 36.32.2].

On the [regular]{.other-sense} adapted threefold the [horizontal]{.other-sense} prime $\mathcal E^{\mathrm{ad}}$ is Cartier. If $s$ is its local equation, then $s,t$ is a [regular]{.other-sense} sequence: $s$ is a nonzerodivisor in the [regular]{.other-sense} ambient local ring and $t$ is a nonzerodivisor on the integral closure surface. Therefore $F^{\mathrm{ad}}$ is a Cohen--Macaulay @{term:def:complete-intersection-variety} of pure dimension one [@stacks-02JN, Lemma 10.104.2]. Its [arithmetic]{.other-sense} genus is consequently zero as an actual @{term:def:coble-root-specialization-objects/pure-curve}. Constancy of the Euler [characteristics]{.other-sense} after tensoring by the @{term:def:finite-locally-free-module/invertible-sheaf} $\mathcal O(\mathcal E^{\mathrm{ad}})$ proves constancy of its @{term:def:degree-line-bundle-curve/degree}, which is $E_\eta^2=-2$. The same argument for a Cartier multiple of $B_\kappa$ gives the stated positive @{term:def:degree-line-bundle-curve/degree}.

For $F$, the @{term:def:exact-pair}
$$
0\longrightarrow T_0\longrightarrow\mathcal O_F
 \longrightarrow\mathcal O_{F^{\mathrm{pur}}}\longrightarrow0
$$
gives the displayed Euler [characteristic]{.other-sense} and genus formulas. Removing $T_0$ changes neither generic multiplicities nor the one-dimensional cycle. The quotient has no zero-dimensional associated point, so it is Cohen--Macaulay as a pure one-dimensional @{term:def:scheme-as-lrs/scheme}.

The map $\mathcal E^{\mathrm{ad}}\to\mathcal E^{\mathrm{st}}$ is proper and birational. Apply the pushforward identity for the principal divisor of $t$; its field [norm]{.other-sense} is $t$ because the @{term:def:degree-line-bundle-curve/degree} is one. This gives the equality of central cycles, with their generic [lengths]{.other-sense} [@stacks-02RT, Lemma 42.18.1]. It does not identify central structure sheaves. Relative nefness makes every component @{term:def:degree-line-bundle-curve/degree} nonnegative, and the positive sum forces a component of positive @{term:def:degree-line-bundle-curve/degree}, which a semiample contraction does not contract. Finally the total fixed @{term:def:scheme-as-lrs/scheme} is @{term:def:closed-subset/closed}, so the scheme-theoretic closure of its generic root lies in it; @{term:def:base-scheme/base-change} gives the stated fixed-scheme inclusion.
:::

::: {.question #qst:coble-stable-root-purity-and-genus title="Purity and scheme comparison for the retained marked root"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

For the actual prescribed marked degenerations and the original two-labeled @{term:def:ksba-compactification/stable} completion at every stated rational $0<\kappa<1$, prove that the @{term:def:ksba-compactification/stable} root closure is Cohen--Macaulay along its central @{term:def:base-scheme/fibre}, equivalently that $T_0=0$ in @def:coble-root-specialization-objects, or determine the [exact]{.other-sense} failure in an actual family satisfying those hypotheses. Prove the corresponding [comparison]{.other-sense} with the relative-Mumford marking and determine the scheme-theoretic [image]{.other-sense} of the adapted central root, the divisorial cycle with its multiplicities, and the component curves and their gluing on the normalized @{term:def:ksba-compactification/stable} surfaces. Establish the intended pure-curve genus-zero assertion on the correct @{term:def:scheme-as-lrs/scheme}, with its marked specialization and fixed-locus inclusion.

By @prop:coble-root-specialization-scheme-facts, the numerical obstruction is
$$p_a(F^{\mathrm{pur}})=\operatorname{length}(T_0).$$
The question concerns the prescribed Coble action, cusp marking and two [labeled]{.other-sense} KSBA divisors at $0<\kappa<1$.
:::

::: {.example #ex:embedded-point-k3-root title="An embedded point in a positive-degree K3 root specialization"}
Over $\CC[[t]]$, let $\mathcal E\subset\PP^3_{\CC[[t]]}$ be the scheme-theoretic closure of the twisted cubic
$$
[u:v]\longmapsto[uv^2-u^3:v^3-u^2v:u^3:tu^2v].
$$
Writing $F=x^3+x^2z-y^2z$, its homogeneous ideal and central @{term:def:base-scheme/fibre} are
$$
\begin{aligned}
I&=(tyz-xw,\ F,\ tx(x+z)-yw,\ t^2z(x+z)-w^2),\\
I_0&=(F,xw,yw,w^2).
\end{aligned}
$$
The total closure is integral and therefore @{term:def:flat-morphism/flat} over the DVR. The pure central curve is the @{term:def:nodal-curve/nodal} plane cubic $D=(w=F=0)$. The @{term:def:kernel-cokernel} of $\mathcal O_{\mathcal E_0}\to\mathcal O_D$ is generated by $w$ and has [length]{.other-sense} one at $p=[0:0:1:0]$: in the chart $z=1$, its annihilator is $(x,y,w)$. Thus
$$
p_a(D)=1,\qquad \operatorname{length}(T_0)=1,\qquad
\chi(\mathcal O_{\mathcal E_0})=1.
$$

These curves lie in the quartic family $X_t=(Q_t=0)$, where
$$
Q_t=LF+U(tyz-xw)+V(tx(x+z)-yw)+W(t^2z(x+z)-w^2)
$$
and
$$
\begin{aligned}
L&=2x+3z-w,\\
U&=2x^2+2xz+2xw+y^2+yz+2yw-z^2-zw-w^2,\\
V&=-xy+2xz+2xw+yw+z^2+zw+w^2,\\
W&=2x^2-xz+2xw+2y^2+2yz+2yw+2z^2-zw+2w^2.
\end{aligned}
$$
The Jacobian ideal of $Q_1$ has no @{term:def:projective-variety/projective} zero. The Jacobian ideal of $Q_0$ has precisely $p$ and $p'=[0:1:0:0]$ as @{term:def:projective-variety/projective} zeros; the quadratic parts there have determinants $18$ and $3$, respectively. The ideal eliminations and Jacobian computations are recorded in `research/669-central-dlt/checks/root-purity-k3-countermodel.md` and its accompanying Singular output. Hence the generic surface is a smooth quartic K3, and $X_0$ is a normal quartic with two $A_1$ singularities. On the generic K3, @{term:not:divisor-adjunction/adjunction} gives $E_\eta^2=-2$, while $\mathcal O(1)E_\eta=3$. Thus a positive-degree @{term:def:flat-morphism/flat} root closure on a K3 family can have an embedded central point.
:::

::: {.proposition #prop:coble-global-dlt-fixed-root title="The global dlt quotient with a nonempty fixed root"}
Let $\mathcal X\to\operatorname{Spec}A$ be a proper Kulikov family over a complex DVR: $\mathcal X$ is smooth, $X_0$ is reduced simple normal crossing, and $K_{\mathcal X/A}\sim0$. Let $\iota$ be an @{term:def:endomorphism-monoid/involution} over $A$ negating a generator of $\omega_{\mathcal X/A}$. Assume that every fixed point belongs to the reduced divisorial fixed locus $\mathcal E$, and that $\mathcal E_\eta\ne\varnothing$. Let $\mathcal P\ge\mathcal E$ be an invariant effective Cartier divisor, @{term:def:flat-morphism/flat} over $A$, containing no central stratum and relatively big and @{term:def:nef-cone/nef}. Put
$$
q:\mathcal X\longrightarrow\mathcal V=\mathcal X/\iota,\qquad
\mathcal C=q(\mathcal E)_{\mathrm{red}},\qquad
\mathcal W=\tfrac12q_*(\mathcal P-\mathcal E).
$$
Then distinct exchanged central components are disjoint:
$$
X_i\cap\iota(X_i)\ne\varnothing
\quad\Longrightarrow\quad \iota(X_i)=X_i.
\tag{A}
$$
For all sufficiently small rational $\epsilon>0$, the pair
$$
\qty{\mathcal V,\,
V_0+\frac{1+\epsilon}{2}\mathcal C+\epsilon\mathcal W}
$$
is dlt, and
$$
q^*\qty{K_{\mathcal V/A}+V_0+
\frac{1+\epsilon}{2}\mathcal C+\epsilon\mathcal W}
=K_{\mathcal X/A}+X_0+\epsilon\mathcal P.
$$
:::

::: {.proof proves="prop:coble-global-dlt-fixed-root"}
The quotient @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change} by exactness of invariants, and $q^*V_0=X_0$ is reduced. Hence there is no vertical ramification prime. The fixed divisor $\mathcal E$ is smooth, [horizontal]{.other-sense}, proper and @{term:def:flat-morphism/flat} over $A$; in particular $\mathcal E_0\ne\varnothing$.

At a fixed point, the @{term:def:endomorphism-monoid/involution} on the smooth threefold has eigenvalues $(1,1,-1)$. Suppose that it exchanges two central branches along a preserved double curve $D$. The two normal directions to $D$ have eigenvalues $1,-1$, so the tangent eigenvalue along $D$ is $1$. A finite-order automorphism of a smooth curve fixing a point with derivative $1$ is locally the identity, by averaging a local parameter. It therefore fixes all of the @{term:def:irreducible-closed-subset/irreducible} curve $D$. This gives $D\subset\mathcal E\subset\mathcal P$, contrary to the exclusion of central strata. This argument also applies at a triple point.

In Type I, (A) is immediate. In Type II, the @{term:def:dualizable-object/dual} interval has vertices $0,\ldots,n$. Failure of (A) forces its reversal $i\mapsto n-i$ with $n$ [odd]{.other-sense}. There is no preserved component and only the middle double curve is preserved. Every central fixed point must lie on that curve, whose two branches are exchanged, contradicting the preceding paragraph and $\mathcal E_0\ne\varnothing$.

In Type III, let $\Gamma$ be the [dual]{.other-sense} cell complex, including a separate @{term:def:dual-complex/edge} for every @{term:def:irreducible-closed-subset/irreducible} double curve. Its underlying space is $S^2$, and its components and double curves are rational [@AET23, §2A, following Definition 2.2]. The equivariant SNC resolution
$$
0\longrightarrow\mathcal O_{X_0}
\longrightarrow\bigoplus_i\mathcal O_{X_i}
\longrightarrow\bigoplus_\alpha\mathcal O_{D_\alpha}
\longrightarrow\bigoplus_\beta\mathcal O_{p_\beta}
\longrightarrow0
$$
and vanishing of the higher cohomology of these rational strata identify
$$H^2(X_0,\mathcal O_{X_0})\cong H^2(|\Gamma|,\CC)$$
equivariantly. @{term:not:divisor-adjunction/initial-adjunction} identifies $\omega_{X_0}$ with $\omega_{\mathcal X/A}|_{X_0}$, whose generator is negated by $\iota$. Equivariant Serre duality therefore gives eigenvalue $-1$ on $H^2(|\Gamma|,\CC)$, so the @{term:def:dualizable-object/dual} action reverses [orientation]{.other-sense}. A central fixed point determines a preserved cell, hence a fixed barycenter. By the classification of periodic homeomorphisms of the @{term:def:singular-integral-affine-surface/sphere}, this @{term:def:endomorphism-monoid/involution} is conjugate to @{term:def:reflection-in-a-vector/reflection}; its fixed circle separates two exchanged open disks [@CK94, arXiv:math/0303256v1, Theorem 4.1, pp. 6--7].

If an @{term:def:facet-maximal-face/edge} joins distinct vertices $v,\iota(v)$, its endpoints lie in opposite disks, so its interior meets the fixed circle. It and its @{term:def:codomain-of-a-map/image} share an interior point and are therefore the same @{term:def:dual-complex/edge}. The corresponding rational double curve is preserved and has a fixed point, since a @{term:def:projective-action/projective} linear @{term:def:endomorphism-monoid/involution} of $\PP^1$ has an eigenline. Its two incident components are exchanged, contradicting the fixed-point argument. This proves (A) without requiring pairwise component intersections to be connected.

Choose $\epsilon$ small enough that $(\mathcal X,X_0+\epsilon\mathcal P)$ is dlt and $\epsilon\operatorname{mult}_H\mathcal P<1$ for each [horizontal]{.other-sense} prime $H$. Such a choice exists: on a log resolution of the SNC pair, $\mathcal P$ has multiplicity zero along every discrepancy-$-1$ stratum, and all remaining @{term:def:discrepancy} inequalities persist for sufficiently small $\epsilon$. The @{term:not:lattice-basic-invariants} identity $q^*(q_*\mathcal P/2)=\mathcal P$ and Hurwitz formula give the displayed log @{term:def:pullback-of-divisor/pullback}; log canonicity descends by [@KM98, Proposition 5.20].

At a fixed point, branch preservation and invariance of the parameter give equivariant coordinates with
$$
\iota(x,y,z)=(-x,y,z),\qquad q(x,y,z)=(x^2,y,z),
$$
and central equation $t=y$ or $t=yz$. A fixed triple point would require three preserved branch characters with product $1$, contradicting the unique negative eigenvalue. Thus the quotient is smooth along the fixed locus and its central branches are SNC there; elsewhere the quotient is étale. Condition (A) prevents self-identification of meeting central components. Every lc centre is the @{term:def:codomain-of-a-map/image} of a central stratum, and its generic point avoids the [horizontal]{.other-sense} boundary. It therefore meets the SNC locus. The lc-centre criterion for dlt proves the assertion [@dFKX17, §1, Notation 6, definition of dlt].
:::

::: {.example #ex:free-quotient-nonnormal-component title="A free quotient with a nonnormal central component"}
In [@AEGS25, Example 4.16 and Proposition 4.8], a Type II Kulikov @{term:def:base-scheme/fibre} has two exchanged components
$$X_0=\widetilde V_1\cup_E\widetilde V_2.$$
The action on the [elliptic]{.other-sense} double curve is translation by a nonzero two-torsion point. The quotient $V_0$ is @{term:def:irreducible-closed-subset/irreducible} and nonnormal: its normalization is $\widetilde V_1$, and its conductor is obtained by identifying points of $E$ under that translation. The [regular]{.other-sense} @{term:def:endomorphism-monoid/involution} is @{term:def:free-group-action/free}, so $\mathcal E=\varnothing$. The @{term:def:dlt-model/half-divisor-model} supplies an invariant @{term:def:flat-morphism/flat} big and @{term:def:nef-cone/nef} Cartier divisor avoiding the central strata [@AEGS25, Theorem 4.6 and Definition 4.7]. The coefficient-one boundary $V_0$ is nonnormal, so $(\mathcal V,V_0+\epsilon\mathcal W)$ is not dlt [@dFKX17, Definition 8(1)].
:::


::: {.proposition #prop:cusp2-typeii-coble-root title="The Coble root at the null point is the hyperbolic-plane root $\alpha_{10}$"}
At the null point of @prop:cusp2-root-wall-stable-type the class $\alpha_{10}$ is a $(-2)$-vector of $\overline T_{\mathrm{En}}$ and a root of a @{term:def:hyperbolic-plane}. Let $v$ be the left side of the printed relation of [@AEGS25, (3.3)] and $K$ the right side minus the left side, so that $K$ generates the @{term:def:kernel-cokernel} of the Gram matrix of [@AEGS25, Figure 5]. Then
$$
v^2=0,\qquad (v,\alpha_{10})=1,\qquad J(v)-v=-K,
$$
so $v$ is $J$-invariant modulo (3.3); with $e=\alpha_{10}+v$ and $f=v$ one has $e^2=f^2=0$, $e\cdot f=1$ and $\alpha_{10}=e-f$. The class $\alpha_{10}$ is therefore the Coble root of @prop:coble-and-unigonal-heegner-divisors(1).
The @{term:def:enriques-surface/enriques-involution} acts on $T_{\mathrm{dP}}$ as $-I$, where $I$ is the lift of the @{term:def:folding-bc} $J$ to an @{term:def:endomorphism-monoid/involution} of $T_{\mathrm{dP}}$ with $T_{\mathrm{dP}}^{I=1}=T_{\mathrm{En}}$ [@AEGS25, Lemma 3.11], and $\overline I_{\mathrm{En}}=-J$ is the same relation on the quotient $\overline T_{\mathrm{dP}}$ [@AEGS25, Lemma 3.4 and Definition 3.5]. Since $\alpha_{10}\in T_{\mathrm{dP}}$ is $I$-fixed, $I_{\mathrm{En}}(\alpha_{10})=-\alpha_{10}$: the sign is forced by $T_{\mathrm{dP}}^{I=1}=T_{\mathrm{En}}$ on one @{term:def:lattice/lattice}, not compared across the quotient. Hence the cusp-lattice operator $A_{\alpha_{10}}\definedas w_{\alpha_{10}}I_{\mathrm{En}}$ fixes $\alpha_{10}$, and modulo (3.3) the classes $\pm\alpha_{10}$ are the only $(-2)$-classes it fixes. This identifies fixed $(-2)$-vectors of $A_{\alpha_{10}}$ in this cusp-lattice @{term:def:permutation-representation/representation}.

In the standard marking the K3 covering @{term:def:endomorphism-monoid/involution} of @prop:coble-cover-marking is $I_\Co=-\theta_\Co=w_{e_0-e_1}I_\En$ (@thm:theta-co-coordinates). If the cusp root is transported to $w_9=e_3-e_2$ as in @thm:diagram-roots-coordinates, the corresponding composite $w_{w_9}I_\En$ satisfies $w_{w_9}I_\En(e_0)=-e_0$, whereas $I_\Co(e_0)=-e_1$, so these are different operators. Moreover both send $w_9$ to $w'_9=e_5-e_4$. Identifying a cusp class with a fixed effective curve on a component of a degeneration requires the specialization and action [comparison]{.other-sense} of @prob:cusp2-primed-marking-dictionary.
:::

::: {.proof proves="prop:cusp2-typeii-coble-root"}
- **<1>1.** The three identities hold for $v=3\alpha_1+2\alpha_2+4\alpha_3+6\alpha_4+5\alpha_5+4\alpha_6+3\alpha_7+2\alpha_8+\alpha_9$ and $K$ the difference of the two sides of [@AEGS25, (3.3)]; $K$ generates the @{term:def:kernel-cokernel} because the Gram matrix of the $19$ roots has @{term:def:rank-of-free-module/rank} $18$. Expanding then gives $e^2=f^2=0$, $e\cdot f=(v,\alpha_{10})+v^2=1$ and $e-f=\alpha_{10}$, and $\alpha_{10}\in\overline T_{\mathrm{En}}$ because $J$ fixes it. [Computation `computations/reports/coble_cusp2-typeii-coble-root.py`, run recorded beside it; @prop:coble-and-unigonal-heegner-divisors(1) identifies the Coble root with the $(-2)$-vector of $T_{\mathrm{En}}$.]
- **<1>2.** $I_{\mathrm{En}}=-I$ with $T_{\mathrm{dP}}^{I=1}=T_{\mathrm{En}}$ is [@AEGS25, Lemma 3.11], and its quotient form $\overline I_{\mathrm{En}}=-J$ is [@AEGS25, Lemma 3.4 and Definition 3.5]; since $\alpha_{10}\in T_{\mathrm{En}}$ is $I$-fixed, $I_{\mathrm{En}}(\alpha_{10})=-\alpha_{10}$ and $A_{\alpha_{10}}(\alpha_{10})=\alpha_{10}$, and $A_{\alpha_{10}}$ @{term:def:commutative-diagram/commutes} with $I_{\mathrm{Nik}}=J$ (@cons:coble-involution). On the span of the $19$ roots its $(+1)$-eigenspace is spanned by $\alpha_{10}$ and the nine differences $\alpha_{20-k}-\alpha_k$, which are @{term:def:orthogonal-complement/orthogonal} to $\alpha_{10}$ and of square $-4$, with @{term:def:two-witnesses} generated by $K$; a fixed vector is therefore $x=a\alpha_{10}+y$ with $y$ in the difference @{term:def:lattice/lattice}, so $x^2=-2a^2+y^2$ with $y^2\le0$ and $y^2=0$ only for $y\in\bZ K$. Then $x^2=-2$ forces $a=\pm1$ and $x=\pm\alpha_{10}$ modulo (3.3). The fixed-vector calculation is for $A_{\alpha_{10}}$ on this cusp @{term:def:permutation-representation/representation}, not for the distinct standard covering @{term:def:endomorphism-monoid/involution} $I_\Co=-\theta_\Co$ identified in the proposition.
- **<1>3.** Q.E.D.
:::

::: {.theorem #thm:cusp2-no-regular-coble-involution title="Conditional effectivity obstruction on one smooth surface"}
Let $X$ be a @{term:def:smooth-projective-surface} with @{term:def:irreducible-closed-subset/irreducible} curves $C_9,C_{10},C_{11}$ and classes $\alpha_9,\alpha_{10},\alpha_{11}\in\mathrm{NS}(X)$ satisfying $\alpha_{10}^2=-2$, $(\alpha_{10},\alpha_9)=(\alpha_{10},\alpha_{11})=1$, and $(\alpha_9,\alpha_{11})=0$. Suppose $J$ is a specified @{term:def:lattice/lattice} isometry on their span fixing $\alpha_{10}$ and exchanging $\alpha_9,\alpha_{11}$. Then no automorphism of $X$ acts on these classes as $w_{\alpha_{10}}$, $w_{\alpha_{10}}J$ or $-w_{\alpha_{10}}J$. In particular, two [regular]{.other-sense} automorphisms of this one surface cannot have quotient action $w_{\alpha_{10}}$ on these classes.

The hypotheses concern actual effective classes in $\mathrm{NS}(X)$. A period-lattice action, a cusp-quotient action or a @{term:not:hyperbolic-polytope-setting/mirror} visible-cycle action satisfies them only after an explicit [comparison]{.other-sense} with this Néron–Severi @{term:def:permutation-representation/representation}.
:::

::: {.proof proves="thm:cusp2-no-regular-coble-involution"}
The first and second proposed actions send $\alpha_{10}$ to $-\alpha_{10}$. The third sends $\alpha_9$ to $-(\alpha_{11}+\alpha_{10})$. Each @{term:def:codomain-of-a-map/target} has negative @{term:def:degree-line-bundle-curve/degree} against an @{term:def:ample-line-bundle} divisor on $X$, whereas an automorphism takes a nonzero effective divisor to a nonzero effective divisor. Thus none is induced by an automorphism. If two [regular]{.other-sense} automorphisms had quotient action $w_{\alpha_{10}}$, their composition would contradict the first assertion.
:::

Resolving, blowing up, flopping or contracting can change the effective classes to which the obstruction applies; a Coble degeneration therefore requires the action [comparison]{.other-sense} on the chosen model.

::: {.problem #prob:cusp2-equivariant-contraction title="Realize the Coble involution and its stable quotient at the Type II null point"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

Construct the genuine marked cusp-$2$ Type II degeneration at $\ell=(0,1,0^7,0,0^7,1,0)$ with its direct Coble @{term:def:endomorphism-monoid/involution}. After the permitted @{term:def:base-scheme/base-change} and modifications, prove regularity on the chosen model and construct the @{term:def:projective-variety/projective} equivariant contraction, crepant for the specified log pair, whose quotient has the required $\frac14(1,1)$ local model and agrees with the KSBA limit as the Heegner parameter tends to zero.

Determine the actual contracted configuration, the fixed divisor and the conductor on the normalized @{term:def:ksba-compactification/stable} quotient. In particular establish the proposed identification of the fixed curve with the @{term:def:period-map/period}/cusp class $\pm\alpha_{10}$ through the maps of @prob:cusp2-primed-marking-dictionary, and decide whether its @{term:def:codomain-of-a-map/image} is the conductor, branch divisor, or a distinct locus in the relevant model. A negative answer to a proposed identification must concern this actual family and [comparison]{.other-sense}, and must lead to the corrected construction of its @{term:def:ksba-compactification/stable} limit.

Retain the $\frac14(1,1)$ point, but do not insert a branch divisor through that contracted point: every nonidentity element of the local $\mu_4(1,1)$ action fixes only a codimension-two locus. Instead, on the crepant resolution identify the transported fixed curve $E_0$ and its quotient branch $C_0$, with $\psi^*C_0=2E_0$ and $C_0^2=-4$, and prove that $C_0$ is the curve contracted over the $\frac14(1,1)$ point. After contraction, compute the global conductor and log pair separately from this resolved branch calculation. In particular, the $\frac14(1,1)$ point itself is not a one-dimensional conductor and carries no new divisorial branch coefficient.

Require the contraction to intertwine both @{term:def:endomorphism-monoid/involutions} and to carry the exceptional-root marking and limiting @{term:def:numerical-polarization/polarization} to those of the @{term:def:ksba-compactification/stable} quotient.
:::


::: {.remark #rmk:cusp2-delpezzo-negates title="Period anti-invariance is not an action on effective component curves"}
On the @{term:def:period-map/period} @{term:def:lattice/lattice} $T_{\mathrm{dP}}$, [@AEGS25, Lemmas 3.4 and 3.11] give $I_{\mathrm{dP}}=-\mathrm{id}$ and $I_{\mathrm{En}}=-I$, with $T_{\mathrm{dP}}^{I=1}=T_{\mathrm{En}}$. These are statements about that @{term:def:permutation-representation/representation} and its induced cusp quotient. They do not say that the del Pezzo @{term:def:endomorphism-monoid/involution} negates effective curve classes on the components of a @{term:def:coble-divisor-model}. Identifying a cusp root with a @{term:not:hyperbolic-polytope-setting/mirror} visible cycle or an actual component curve requires specifying the different @{term:def:lattice/lattices}, specialization maps and equivariance; the signs need not be transferred by using the same symbol $\alpha_i$.

In [@AEGS25, Theorem 4.6] the [regular]{.other-sense} @{term:def:endomorphism-monoid/involutions} of the general @{term:def:coble-divisor-model} act on the threefold over the @{term:def:base-scheme/base}. Their restrictions to its invariant central @{term:def:base-scheme/fibre} are [regular]{.other-sense}: @{term:def:base-scheme/base-change} of an automorphism and of its inverse again gives inverse @{term:def:cells/morphisms}. Thus a [regular]{.other-sense} threefold @{term:def:endomorphism-monoid/involution} cannot become only birational upon restriction to that central @{term:def:base-scheme/fibre}. The birational actions on more general models discussed in [@AEGS25, Remark 4.11] concern a different model and require the stated modifications. Neither assertion constructs the additional Coble @{term:def:endomorphism-monoid/involution} sought here.
:::

::: {.warning #warn:cusp2-wall-typeII title="Type II and Type III points on the root wall"}
The identity $\lambda^2=0$ in @prop:cusp2-root-wall-stable-type puts that specialization on a Type II ray [@AEGS25, Definition 5.1]. It therefore has neither the Type III diagram ${}^{\prime}A'_{15}$ nor its folded Enriques @{term:def:ksba-compactification/stable} label ${}_2'B'_8$. Although the @{term:def:folded-root/folded-root} $\alpha_2+\alpha_{18}$ is relevant [@AEGS25, Definition 5.4], relevance does not imply that the unfolded zero diagram is @{term:def:elliptic-subdiagram/elliptic}. The @{term:not:coxeter-polytope-faces} $\ell_{10}=0$ does carry Type III points, and exactly two $J$-stable zero sets consist solely of a $15$-node @{term:def:free-category/path}: $\ell_1=\ell_2=\ell_{18}=\ell_{19}=1$ with $\ell_3=\cdots=\ell_{17}=0$ gives $\lambda^2=6$ and the equatorial chain $\alpha_3,\ldots,\alpha_{17}$, while $\ell_2=\ell_3=\ell_{17}=\ell_{18}=1$ gives $\lambda^2=8$ and the chain $\alpha_1,\alpha_4,\ldots,\alpha_{16},\alpha_{19}$, whose two off-equator vertices are the ends and which is the primed configuration ${}^{\prime}A'_{15}$; on that chain the Coble root $\alpha_{10}$ is the middle vertex. Larger zero sets also carry the primed $15$-node @{term:def:free-category/path}: at $\ell_3=\ell_{17}=1$ the invariant has $\lambda^2=4$ and $G=\{\alpha_2\}\sqcup\{\alpha_{18}\}\sqcup\{\alpha_1,\alpha_4,\ldots,\alpha_{16},\alpha_{19}\}$, the disjoint union $2A_1\sqcup{}^{\prime}A'_{15}$, so the count above is of the pure $15$-node zero sets, not of every stratum carrying that @{term:def:coxeter-subdiagram}. The primed point, not the null point, is where the direct Coble normalization of @prob:component-classification can be posed.
:::

At the primed Type III point $\ell_2=\ell_3=\ell_{17}=\ell_{18}=1$, identifying the direct Coble quotient requires the fixed $(-2)$-curve in the ${}^{\prime}A'_{15}$ configuration, the induced @{term:def:endomorphism-monoid/involution}, and the double-curve identifications defining the conductor.

### The Coble marking at the primed Type III point {#sec-primed-marking}

::: {.proposition #prop:cusp2-primed-coble-marking title="Conditional curve location in the primed ${}^{\prime}A'_{15}$ configuration"}
Let $\ell_2=\ell_3=\ell_{17}=\ell_{18}=1$ and all other $\ell_i=0$, so that $G=\{\alpha_1,\alpha_4,\ldots,\alpha_{16},\alpha_{19}\}$ is the fifteen-node @{term:def:free-category/path} $\alpha_1-\alpha_4-\cdots-\alpha_{16}-\alpha_{19}$. Assume that the selected root @{term:def:lattice/lattice} maps isometrically to the classes of the actual exceptional curves in the specified normalized central component, with the @{term:def:priming} decorations and boundary intersections of @prob:cusp2-primed-marking-dictionary. Then $\alpha_{10}$ is the class of the middle $(-2)$-curve $C_{10}$ of its ${}^{\prime}A'_{15}$ configuration: $C_{10}$ is an interior curve of that component, it meets the curves $C_9$ and $C_{11}$ once each and no other curve of the configuration, and it is the unique curve of the configuration with class $\alpha_{10}$.
:::

::: {.proof proves="prop:cusp2-primed-coble-marking"}
- **<1>1.** $G$ is the @{term:def:free-category/path} above and $\alpha_{10}$ is its eighth vertex; its only neighbours in $G$ are $\alpha_9$ and $\alpha_{11}$, with $(\alpha_{10},\alpha_9)=(\alpha_{10},\alpha_{11})=1$ and $(\alpha_{10},\alpha_i)=0$ for the remaining $i\in G$; $J$ fixes $\alpha_{10}$ and swaps the two halves. [Computation `computations/reports/coble_cusp2-primed-marking.py`.]
- **<1>2.** Perturb $\ell_{10}=\varepsilon>0$ with the other coordinates fixed. The cusp root satisfies $\alpha_{10}^2=-2$ [@AEGS25, Figure 5] and $\ell_{10}=\lambda\cdot\alpha_{10}$ [@AEGS25, Definition 4.1]. Under the @{term:not:hyperbolic-polytope-setting/mirror} identification $\varphi_*[\omega]=\lambda$ [@AET23, Theorem 2.43], this gives $[\omega]\cdot\alpha_{10}=\ell_{10}=\varepsilon$, so the symplectic area tends to $0$ as $\varepsilon\to0$. The visible-surface construction of [@AET23, Construction 2.39] starts from a generic $IAS^2$, and [@AET23, Example 2.41] computes the square $-2$ from two @{term:def:nodal-curve/nodal} @{term:def:base-scheme/fibres}. At Example 4.15 the two ends of the $\alpha_{10}$ @{term:def:facet-maximal-face/edge} are instead the charge-$10$ $D_8$ components, of type $I(2,2,6)$ [@AET23, Table 2]. Their total monodromy is a product of unit shears along three rays. For $u=(1,0)$, $v=(0,1)$ and $w=(-1,-1)$, the unit shears
  $$
  M_u=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
  M_v=\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad
  M_w=\begin{pmatrix}0&1\\-1&2\end{pmatrix}
  $$
  give
  $$
  M=M_u^2M_v^2M_w^6=\begin{pmatrix}3&-4\\4&-5\end{pmatrix},
  \qquad \det(M-\mathrm{id})=4\ne0.
  $$
  Thus the local monodromy has no nonzero invariant vector, and no nonzero constant field along the @{term:def:facet-maximal-face/edge} satisfies the boundary condition of Construction 2.39.
- **<1>3.** By the assumed curve [comparison]{.other-sense}, $\alpha_{10}$ maps to the middle curve $C_{10}$.
- **<1>4.** Two distinct @{term:def:irreducible-closed-subset/irreducible} curves cannot share a $(-2)$-class: their intersection would equal $-2$. The classes of the configuration's curves are the root @{term:def:based-module} of the $A_{15}$ @{term:def:lattice/lattice}, so the curve of class $\alpha_{10}$ is the vertex $\alpha_{10}$ of the @{term:def:free-category/path}.
- **<1>5.** That curve is interior to the component and meets only $C_9$ and $C_{11}$: the chain curves are the exceptional curves of the resolution of the component's [canonical]{.other-sense} model, and @{term:not:divisor-adjunction/adjunction} with $K_V=-D$ gives $-2=E_i^2+K_V\cdot E_i=E_i^2-D\cdot E_i$, that is $E_i\cdot D=2+E_i^2=0$, for each of them, so the chain is disjoint from the anticanonical cycle $D$; and $(E_i,E_j)$ is the $A_{15}$ Cartan pairing, so $C_{10}$ meets exactly its two neighbours, once each.
- **<1>6.** Q.E.D.
:::

If $\iota_{\mathrm{Co}}$ fixes $C_{10}$ pointwise, its @{term:def:codomain-of-a-map/image} is the branch curve $C=\psi(C_{10})$, with $\psi^*C=2C_{10}$ and $C^2=2C_{10}^2=-4$ [@prop:quasipolarization; @prop:antibicanonical-system]. The Enriques @{term:def:folding-bc} acts on the double-curve labels by $J:\alpha_k\mapsto\alpha_{20-k}$ [@AEGS25, Proposition 4.5].

The two ends of the chain are labelled by $\alpha_1$ and $\alpha_{19}$ only up to the @{term:def:folding-bc} $J$, which fixes $\alpha_{10}$ and exchanges them. The Gram matrix, $\ell$, the polarized $IAS^2$, the visible classes, the zero set, the @{term:def:charge} data and the folded label are $J$-invariant, so they do not distinguish $C_1$ from $C_{19}$. The marking of $\alpha_{10}$ is unaffected, since $J$ fixes it.

In Example 4.15 the two ends of the $\alpha_{10}$ @{term:def:free-category/path} are the two charge-$10$ components. By [@AE22, `def:charge` and `thm:friedman-miranda`] and the component list of [@AEGS25, §4.4], $(V_1,D_1)$ and $(V_4,D_4)$ are toric, so $Q=0$; $(V_2,D_2)\cong(\mathbb F_1,\hat L+C)$ has $\hat L^2=1$, $C^2=3$ and
$$
Q=12+(-1-3)+(-3-3)=2.
$$
Its two copies contribute $4$, and the two isomorphic copies of $V_3$ share $24-4=20$, so each has @{term:def:charge} $10$. The $(1+1)$ shape ${}^{\prime}A'_n$ has @{term:def:charge} $n+3$, which is $18$ for $n=15$ [@AE22, Table "Types of $ADE$ surfaces"]. If a collapsed vertex of @{term:def:charge} $Q$ [splits]{.other-sense} into two ends exchanged by $J$, their @{term:def:charge/charges} satisfy
$$
q_1=q_2,\qquad q_1+q_2=Q,\qquad q_1=q_2=Q/2.
$$
In particular a charge-$18$ vertex would @{term:def:lattice-split/split-2} as $9+9$ under this hypothesis.

::: {.problem #prob:cusp2-primed-marking-dictionary title="Specialization, visible cycles and effective component curves"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

For the actual null Type II and primed Type III realizations, construct and compare the maps from a @{term:def:period-map/period} root to the proposed effective curve and @{term:def:endomorphism-monoid/involution} action, using the collision and visible-curve constructions of [@AE22, §§"Colliding singularities and non-generic type III models", "Visible curves on IAS"]. Compare the following @{term:def:permutation-representation/representations}:

1. the full K3 cohomology/period-lattice @{term:def:permutation-representation/representation} and its @{term:def:isotropic-subspace/isotropic} cusp quotient;
2. the @{term:not:hyperbolic-polytope-setting/mirror} @{term:def:homology/homology} class and visible-cycle realization on the integral-affine model, including the singularity collision;
3. the root @{term:def:lattice/lattice} of the actual $ADE$ configuration in $\mathrm{NS}(V^\nu)$ of a specified normalized central component;
4. the restrictions of the [regular]{.other-sense} or birational algebraic @{term:def:endomorphism-monoid/involutions} on the chosen @{term:def:coble-divisor-model}, its contractions and its normalized quotient.

Specify the @{term:def:codomain-of-a-map/domain} on which each specialization or [mirror]{.other-sense} map is defined, its @{term:def:kernel-cokernel} and any @{term:def:saturation}, its pairing and sign convention, and its compatibility with the relevant @{term:def:endomorphism-monoid/involution}. Restrict the proposed correspondence with effective component curves to the selected vanishing roots. For these roots, prove the bijection with actual $(-2)$-curves, preservation of @{term:def:intersection-number-divisor-curve/intersection-numbers}, boundary/disjointness and @{term:def:priming} decorations, and uniqueness up to the stated decorated-diagram automorphisms. Determine which curves are fixed pointwise, exchanged or contracted, and identify their branch and conductor @{term:def:codomain-of-a-map/images} separately.

At the primed Type III point, what is the component list and the @{term:def:charge} at each corner before and after the $\alpha_{10}$ @{term:def:free-category/path} collapses? How is the total @{term:def:charge} $24$ distributed, and which collapsed vertex corresponds to the @{term:def:charge} $n+3=18$ of ${}^{\prime}A'_{15}$? Determine the two endpoint @{term:def:charge/charges} and whether the $J$-symmetric splitting above applies.

Construct these [comparisons]{.other-sense} compatibly with $\lambda\cdot\alpha_i=\ell_i$, the collision graph and the cusp-lattice fixed-vector calculation. Use them to realize the marking in @prop:cusp2-primed-coble-marking and the contraction in @prob:cusp2-equivariant-contraction, and extend them to the Coble models of @prob:affine-realization and @prob:algebraic-extension from their affine construction and compatible triangulation.
:::

## Realization of marked integral-affine models {#sec-affine-realization}

::: {.problem #prob:affine-realization title="Which marked integral-affine spheres occur as actual Coble degenerations?"}

Research: [research#785](https://github.com/dzackgarza/research/issues/785), [research#655](https://github.com/dzackgarza/research/issues/655).

For every sufficiently divisible monodromy invariant in each direct Coble cusp chamber, is there a K3 @{term:def:coble-divisor-model} $(\mcx,\mcr,\mce)\too(C,0)$ realizing the prescribed datum of @def:coble-integral-affine-tuple as its @{term:def:dual-complex}? Which polygon closure, parity and [divisibility]{.other-sense} conditions, integral dilation and unit-lattice triangulation permit the realization? Which choices of component @{term:def:period-map/periods} and gluing parameters realize its full root marking as a Cartier divisor or [contractible]{.other-sense} $ADE$ configuration, and extend its affine symmetries to the algebraic @{term:def:endomorphism-monoid/involutions} of @prob:algebraic-extension? Construct the @{term:not:hyperbolic-polytope-setting/mirror}, specialization and @{term:def:endomorphism-monoid/involution} [comparisons]{.other-sense} of @prob:cusp2-primed-marking-dictionary. For different regularizations and closing-chain lifts, determine precisely when their realizations give isomorphic marked @{term:def:ksba-compactification/stable-pairs}. Conversely, does every direct Coble degeneration admit such a model after finite @{term:def:base-scheme/base-change} and an allowed dlt modification?

Construct the following Coble-root specializations of the AEGS models:

- the cusp-$3$ integral-affine model with one additional Coble-root equation;
- the cusp-$5$ model with an independent Coble-root condition, retaining its already vanishing crossed-root coordinates;
- the non-simple cusp-$2$ model with the appropriate white-root @{term:not:coxeter-polytope-faces} and the empty bottom-edge ramification of @prop:aegs-nonsimple-mirror-bottom-edge.

For each specialization, determine the integral root, visible @{term:def:path-connectedness}, compatible triangulation, component @{term:def:period-map/periods} and gluings, two algebraic @{term:def:endomorphism-monoid/involutions}, quotient singularities, and final $R^\sharp$-trivial contraction.
:::

## Algebraic extension of the affine involutions {#sec-algebraic-extension}

AEGS extend their @{term:def:endomorphism-monoid/involution} over a general @{term:def:coble-divisor-model} using limiting-period conditions and invariant component and gluing parameters [@AEGS25, Theorem 4.6].

::: {.problem #prob:algebraic-extension title="Algebraic extension of the marked affine involutions"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

Determine the limiting-period conditions and invariant component and gluing parameters for the Coble construction. Construct commuting [regular]{.other-sense} @{term:def:endomorphism-monoid/involutions} $\iota_{\Co}$ and $\iota_{\mathrm{dP}}$ on a general @{term:def:coble-divisor-model} with direct Coble monodromy such that

$$
\iota_{\Co}(\mce)=\mce,
\qquad
\iota_{\Co}(\mcr)=\mcr.
$$

Realize the prescribed [labeled]{.other-sense} cohomological action, retain the exceptional-root marking, and construct equivariant simultaneous resolution and contraction compatibly with the family. At the primed Type III point, determine the Coble action on $C_{10}$ and on the double curves.

For special degenerations with initially birational actions, determine which $ADE$ configurations to contract to obtain [regular]{.other-sense} @{term:def:endomorphism-monoid/involutions} while retaining the root marking and limiting @{term:def:numerical-polarization/polarization}.
:::

## The direct dlt Coble model {#sec-coble-dlt}

Assume a family with the [regular]{.other-sense} @{term:def:endomorphism-monoid/involutions} of @prob:algebraic-extension.
Form the quotient $\widetilde{\mcv}:=\mcx/\iota_{\Co}$.

Let $\mcc$ be the divisorial branch locus descending from $\mce$, and let $\mcr_{\wV}$ be the quotient of the del Pezzo ramification divisor.
The natural crepant pair is

$$
\qty{
\widetilde{\mcv},
\frac{1+\epsilon}{2}\mcc
 +\epsilon\mcr_{\wV}
}.
$$

::: {.problem #prob:dlt-quotient title="The direct dlt quotient"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669).

After the prescribed dlt modification, the above pair is dlt over the @{term:def:base-scheme/base}; its @{term:def:base-scheme/fibers} are slc; the boundary contains no prohibited log @{term:def:mmp-singularities/canonical} center; and

$$
K_{\widetilde{\mcv}}
 +\frac{1+\epsilon}{2}\mcc
 +\epsilon\mcr_{\wV}
$$

is relatively big and @{term:def:nef-cone/nef}. Determine the fixed components, fixed double curves and fixed points at triple points, and identify the interaction between $\mcc$ and the conductor on the normalized quotient, including the @{term:def:codomain-of-a-map/image} of $C_{10}$ at the primed Type III point.

The Coble @{term:def:endomorphism-monoid/involution} has a divisorial fixed locus on the resolved K3 model; include its branch boundary in the quotient and compare the resulting local models with the Enriques quotient.
:::

## The stable contraction from the dlt model {#sec-relative-proj}

For an actual dlt family $f:\widetilde{\mathcal V}\to B$ constructed in @sec-coble-dlt, put
$$
D=K_{\widetilde{\mathcal V}/B}
  +\frac{1+\epsilon}{2}\mathcal C
  +\epsilon\mathcal R_{\widetilde{\mathcal V}}.
$$
For a positive integer $\ell$ clearing the Cartier indices, its relative log @{term:def:mmp-singularities/canonical} algebra is
$$
\bigoplus_{m\ge0}f_*\mathcal O_{\widetilde{\mathcal V}}(m\ell D).
$$
The proposed @{term:def:ksba-compactification/stable} contraction is the relative Proj of this algebra.

The geometric input is the decorated integral-affine @{term:def:singular-integral-affine-surface/sphere}, its surgery and collision data, the associated @{term:def:coble-divisor-model}, and the dlt quotient.

::: {.problem #prob:stable-proj title="The stable contraction and its geometric classification"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669), [research#740](https://github.com/dzackgarza/research/issues/740).

For every admissible Type II and Type III Coble degeneration constructed from the specified affine data, determine which curves, components and conductor strata the above log @{term:def:mmp-singularities/canonical} model contracts. Prove finite generation of the relative log @{term:def:mmp-singularities/canonical} algebra, the required relative generation and @{term:def:base-scheme/base-change}, identify the surviving component pairs and their gluing, and prove the stable-pair hypotheses and that the output is the @{term:def:ksba-compactification/stable} family with the prescribed generic pair. Prove the resolved-to-contracted [comparison]{.other-sense} of @qst:coble-resolved-contracted-ksba-comparison and use it to compare this family with $(V^\sharp,\epsilon R^\sharp)$. Show that the construction realizes all the boundary types claimed in @prob:component-classification.

Use the [realization, surgery and divisor constructions](#sec-coble-annotated-bibliography) to carry out the Coble analogues of [@AEGS25, §4.4, §4.6, Definition 4.7, Proposition 4.8 and Corollary 4.9], with their hypotheses. Compare the resulting component types and gluing with [@AEGS25, §§6--7]. Relate the regions of constant @{term:def:ksba-compactification/stable} combinatorial type to the proposed @{term:def:semitoroidal-compactification/semifan} through [@AE23, Theorem 9.3] and the geometric [comparison]{.other-sense} of [@AEGS25, Theorem 5.9].
:::

## Component classification problem {#sec-component-classification}

The direct Coble quotient can produce surface components with branch boundary $C$, conductor boundary $D$, and ramification divisor $R$.
The appropriate normalized component datum is

$$
\qty{
V,
D+\frac{1+\epsilon}{2}C+\epsilon R
}.
$$

::: {.problem #prob:component-classification title="Which component pairs actually occur on the KSBA boundary?"}

Research: [research#669](https://github.com/dzackgarza/research/issues/669), [research#740](https://github.com/dzackgarza/research/issues/740).

Which finite Type III and affine Type II component pairs arise in direct Coble @{term:def:ksba-compactification/stable} limits? For each type, what are its equations or @{term:def:toric-model-anticanonical}, @{term:def:endomorphism-monoid/involution}, quotient singularities, branch divisors, decorations, and @{term:def:ksba-compactification/stable} contraction? Which degeneration realizes each type, and why does every component of a direct @{term:def:ksba-compactification/stable} limit occur in the classification?
:::

The fixed curve of the resolved Coble @{term:def:endomorphism-monoid/involution} contributes the branch boundary $C$ in addition to the conductor and ramification data of the AEGS component pairs.

## The non-simple mirror cusp {#sec-example-status}

::: {.proposition #prop:aegs-nonsimple-mirror-bottom-edge title="The non-simple mirror cusp $(18,0,0)_1$"}
The $0$-cusp $(18,0,0)_1$ of $\mcf_{(2,2,0)}$ corresponds to a non-simple @{term:not:hyperbolic-polytope-setting/mirror} of $\mcf_{(2,2,0)}$.
At this cusp the integral-affine @{term:def:numerical-polarization/polarization} $R_{\IA}\subset B(\ell)$ has no support on the bottom @{term:def:facet-maximal-face/edge} of the @{term:def:symington_polytope} $P(\ell)$, and the ramification divisor $R_0$ is empty on the corresponding components of the central @{term:def:base-scheme/fiber} $X_0$ [@AEGS25, §4.2].
:::

::: {.proof proves="prop:aegs-nonsimple-mirror-bottom-edge"}
For $(18,0,0)_1$ use the $U\oplus E_8^{\oplus2}$ @{term:not:hyperbolic-polytope-setting/mirror} and the @{term:def:toric-model-anticanonical} on the right of [@AEGS25, Figure 17].
The non-simple [mirror]{.other-sense} construction in [@AEGS25, §4.2] places no @{term:def:numerical-polarization/polarization} segment on the bottom @{term:def:facet-maximal-face/edge}.
The ramification support on a component is given by the @{term:def:numerical-polarization/polarization} pieces over its cell.
Thus the cells along that @{term:def:facet-maximal-face/edge} give no ramification component, as asserted.
:::
