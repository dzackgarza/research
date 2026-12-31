# Surfaces: K3, Enriques, and rational

All surfaces are over $\CC$.

::: {.definition #def:canonical-bundle title="Canonical bundle and canonical class" defines="canonical bundle; canonical sheaf; canonical divisor; canonical class; canonical line bundle; canonical; canonical divisors; canonical classes"}
For a smooth integral variety $X$ of dimension $n$ over $k$, its @{term:def:canonical-bundle}, also called its @{term:def:canonical-bundle/canonical-sheaf}, is $\omega_X=\bigwedge^n\Omega^1_{X/k}$. A nonzero rational section of $\omega_X$ determines a @{term:def:canonical-bundle/canonical-divisor} $K_X$. Changing the section multiplies it by a rational function, so all these divisors represent the same @{term:def:canonical-bundle/canonical-class} (see [@Har77, Ch. II, §8]).
For a normal integral variety over a [perfect]{.other-sense} field, take the closure of such a divisor from the smooth locus. Normality gives @{term:def:regular-scheme/regular} local rings in codimension one, and regularity here implies smoothness. Thus every prime divisor meets this locus, and a change by a principal divisor on the locus changes the closure by the same principal divisor on $X$ [@Har77, Ch. II, §§6, 8].
:::

::: {.definition #def:smooth-projective-surface title="Smooth projective surface" defines="smooth projective surface; nonsingular projective surface; smooth-projective-surfaces|smooth projective surfaces"}

A @{term:def:smooth-projective-surface} is a [nonsingular]{.other-sense} @{term:def:projective-variety} of dimension $2$ over $\CC$ [@Har77, Ch. V, Sect. 1].
:::

::: {.definition #def:complete-linear-system title="Complete linear system" defines="complete linear system; complete-linear-systems|complete linear systems"}

Let $X$ be a smooth @{term:def:projective-variety} and $D_0$ a divisor on $X$.
The @{term:def:complete-linear-system} $|D_0|$ is the set of all effective divisors linearly equivalent to $D_0$ [@Har77, Ch. II, Sect. 7, definition before Lem. 7.8].
:::

::: {.definition #def:linear-system-divisors title="Linear system of divisors" defines="linear system of divisors; linear system; initial-linear-system|Linear system; linear systems"}
A @{term:def:linear-system-divisors/linear-system} on a smooth @{term:def:projective-variety} $X$ is a @{term:def:projective-action/projective} linear subspace of a @{term:def:complete-linear-system}. Its members are the zero divisors of nonzero sections in a fixed vector subspace of $H^0(X,\OO_X(D_0))$, up to scalar [@Har77, Ch. II, Sect. 7, linear systems].
:::

::: {.definition #def:base-point-linear-system title="Base point of a linear system" defines="base point of a linear system; base-point|base point; base-points|base points"}
A @{term:def:base-point-linear-system/base-point} of a @{term:def:linear-system-divisors/linear-system} on $X$ is a point $P\in X$ in the support of every divisor of the system [@Har77, Ch. II, Sect. 7, Lem. 7.8].
:::

::: {.definition #def:base-point-free-linear-system title="Base-point-free linear system" defines="base-point-free linear system; base-point-free|base-point-free"}
A @{term:def:linear-system-divisors/linear-system} is @{term:def:base-point-free-linear-system/base-point-free} if it has no @{term:def:base-point-linear-system/base-point} (see [@Har77, Ch. II, Sect. 7, Lem. 7.8]).
:::

::: {.definition #def:pullback-of-divisor title="Pullback of a divisor" defines="pullback of a divisor; inverse image of a divisor; pullback|pullback; pullbacks; initial-pullback|Pullback"}

Let $f\colon S\to X$ be a @{term:def:cells/morphism} of smooth varieties.
The @{term:def:codomain-of-a-map/inverse-image} of an @{term:def:finite-locally-free-module/invertible-sheaf} gives a homomorphism $f^*\colon\Pic X\to\Pic S$.
If $f$ is surjective, the @{term:def:pullback-of-divisor/pullback} $f^*D$ of a divisor $D$ on $X$ is the divisor on $S$ with $f^*\OO_X(D)=\OO_S(f^*D)$ [@Bea96, Fact I.1].
:::

::: {.definition #def:degree-line-bundle-curve title="Degrees on curves and projective varieties" defines="degree of a line bundle on a proper curve; degree|degree; initial-degree|Degree; degrees; projective degree"}
For a proper curve $C$ over a field and an @{term:def:finite-locally-free-module/invertible-sheaf} $L$ on $C$, its @{term:def:degree-line-bundle-curve/degree} is $\deg L=\chi(C,L)-\chi(C,\OO_C)$ [@stacks-0AYR].

For a proper $d$-dimensional @{term:def:scheme-as-lrs/scheme} $Z$ over a field
and an @{term:def:ample-line-bundle/ample-line-bundle} $L$, the
@{term:def:degree-line-bundle-curve/degree} of $Z$ with respect to $L$ is
$$
\deg_L Z=(L^d\cdot Z)=d!\,[n^d]\,\chi(Z,L^{\otimes n}),
$$
where $[n^d]$ extracts the coefficient of $n^d$ in the Hilbert polynomial
[@stacks-0BEW]. For $Z\subseteq\PP^N$ we use $L=\OO_Z(1)$ and call this
number the @{term:def:degree-line-bundle-curve/projective-degree}.
For a @{term:def:locally-closed-subset/locally-closed} variety in $\PP^N$ we take the
@{term:def:degree-line-bundle-curve/projective-degree} of its closure.
:::

::: {.definition #def:intersection-number-divisor-curve title="Intersection number of a divisor and a curve" defines="intersection number of a divisor and a curve; d-cdot-c|$D\cdot C$; intersection-number|intersection number; intersection numbers; initial-intersection-numbers|Intersection numbers"}

Let $S$ be a @{term:def:smooth-projective-surface}, $C\subset S$ a [nonsingular]{.other-sense} @{term:def:irreducible-closed-subset/irreducible} curve, and $D$ a divisor on $S$.
The @{term:def:intersection-number-divisor-curve/intersection-number} $D\cdot C$ is the @{term:def:degree-line-bundle-curve/degree} of the restriction of the line bundle $\OO_S(D)$ to $C$:
$$
D\cdot C=\deg\qty{\OO_S(D)|_C}
$$
[@Bea96, Lem. I.6; @Har77, Ch. V, Lem. 1.3].
:::

::: {.notation #not:divisor-adjunction title="Adjunction for a divisor" defines="adjunction formula; adjunction; initial-adjunction|Adjunction"}

For a smooth divisor $D$ in a smooth variety $X$, the @{term:not:divisor-adjunction} is
$$
\omega_D\simeq(\omega_X\otimes\mathcal O_X(D))|_D
$$
[@Har77, Ch. II, Proposition 8.20]. For an integral curve $C$ on a @{term:def:smooth-projective-surface} the numerical form of @{term:not:divisor-adjunction/adjunction} is
$$
2p_a(C)-2=(K_X+C)\cdot C
$$
[@Har77, Ch. V, Proposition 1.5].
:::

::: {.lemma #lem:intersection-linear-equivalence title="Intersection with a curve respects linear equivalence"}
On a @{term:def:smooth-projective-surface}, linearly equivalent divisors $D$ and $D'$ have equal @{term:def:intersection-number-divisor-curve/intersection-numbers} with any [nonsingular]{.other-sense} @{term:def:irreducible-closed-subset/irreducible} curve $C$.
:::

::: {.proof proves="lem:intersection-linear-equivalence"}
Linear [equivalence]{.other-sense} gives $\OO_S(D)\cong\OO_S(D')$ [@Har77, Ch. II, Prop. 6.13]. Their restrictions to $C$ are isomorphic and hence have the same @{term:def:degree-line-bundle-curve/degree}. Apply @def:intersection-number-divisor-curve.
:::

::: {.lemma #lem:intersection-additive-divisor title="Additivity in the divisor"}
Fix a [nonsingular]{.other-sense} @{term:def:irreducible-closed-subset/irreducible} curve $C$ on a @{term:def:smooth-projective-surface} $S$. The map $D\mapsto D\cdot C$ (@def:intersection-number-divisor-curve) is a homomorphism from the divisor @{term:def:group/group} of $S$ to $\ZZ$.
:::

::: {.proof proves="lem:intersection-additive-divisor"}
The identity $\OO_S(D+E)\cong\OO_S(D)\otimes\OO_S(E)$ [@Har77, Ch. II, Prop. 6.13] persists after restriction to $C$. @{term:def:degree-line-bundle-curve/initial-degree} is additive on tensor products of @{term:def:finite-locally-free-module/invertible} sheaves [@stacks-0AYX]. Apply @def:intersection-number-divisor-curve.
:::

::: {.lemma #lem:intersection-disjoint-curves title="Intersection of disjoint curves"}
Let $B,C$ be disjoint [nonsingular]{.other-sense} @{term:def:irreducible-closed-subset/irreducible} curves on a @{term:def:smooth-projective-surface} $S$. Then $B\cdot C=0$ (@def:intersection-number-divisor-curve).
:::

::: {.proof proves="lem:intersection-disjoint-curves"}
The [canonical]{.other-sense} section of $\OO_S(B)$ vanishes precisely on $B$ [@stacks-01X0], so its restriction to $C$ trivializes $\OO_S(B)|_C$. The trivial line bundle has @{term:def:degree-line-bundle-curve/degree} zero by @def:degree-line-bundle-curve. Apply @def:intersection-number-divisor-curve.
:::

::: {.definition #def:strict-transform title="Strict transform" defines="strict transform; proper transform; strict transforms; proper transforms; strict"}

Let $\pi\colon\widetilde X\to X$ be the blow-up of $X$ along a @{term:def:closed-subscheme} with exceptional locus $E$, and let $Y\subset X$ be a @{term:def:closed-subvariety}.
The @{term:def:strict-transform} $\widetilde Y$ of $Y$ is the closure of $\pi^{-1}(Y\setminus\pi(E))$ in $\widetilde X$ [@Har77, Ch. II, Sect. 7, Def. 7.15 and Ex. 7.15.1].
:::

::: {.definition #def:resolution-of-base-points-of-a-pencil title="Resolution of the base points of a pencil" defines="resolution of base points of a pencil; elimination of indeterminacy; resolution-of-the-base-points|resolution of the base points"}

Let $P$ be a pencil on a @{term:def:smooth-projective-surface}, that is, a @{term:def:linear-system-divisors/linear-system} of dimension $1$ with no fixed component, defining a rational map $\varphi\colon S\dashrightarrow\PP^1$.
A @{term:def:resolution-of-base-points-of-a-pencil/resolution-of-the-base-points} of the @{term:def:base-point-linear-system/base-points}* of $P$ is a composite $\eta\colon S'\to S$ of finitely many blow-ups at @{term:def:base-point-linear-system/base-points}, together with a @{term:def:cells/morphism} $f\colon S'\to\PP^1$ such that $f=\varphi\circ\eta$ [@Bea96, Thm. II.7].
:::

::: {.definition #def:degree-of-plane-pencil title="Degree of a pencil of plane curves" defines="degree of a pencil of curves; degree|degree; pencil-of-plane-curves-of-degree-d|pencil of plane curves of degree $d$; degrees; initial-degrees|Degrees"}

For a plane curve defined by a homogeneous equation $F=0$, the @{term:def:degree-line-bundle-curve/degree} of the curve is the @{term:def:degree-of-polynomial/degree} of $F$.
A @{term:def:degree-of-plane-pencil/pencil-of-plane-curves-of-degree-d} is a pencil (@def:resolution-of-base-points-of-a-pencil) in $\PP^2$ of curves $\lambda F+\mu G=0$ with $F,G$ forms of @{term:def:degree-of-polynomial/degree} $d$; the integer $d$ is its @{term:def:degree-of-plane-pencil/degree}, as in [@CD89, §5.6, on Halphen pencils].
:::

::: {.definition #def:cremona-equivalence-of-sextics title="Cremona equivalence of nodal sextics" defines="Cremona equivalence of plane models; Cremona equivalent; Cremona equivalence class"}

Two @{term:def:irreducible-closed-subset/irreducible} sextic curves $C$ and $C'$ in $\PP^2$ with nodes are @{term:def:cremona-equivalence-of-sextics/cremona-equivalent} if there is a Cremona transformation $T$ whose fundamental points are among the nodes of $C$ such that $T(C)=C'$ [@MS87, §7].
:::

::: {.definition #def:relatively-minimal-fibration title="Relatively minimal fibration" defines="relatively minimal fibration; relatively-minimal|relatively minimal"}

A fibration $f\colon X\to B$ from a smooth surface is @{term:def:relatively-minimal-fibration/relatively-minimal} if no @{term:def:base-scheme/fibre} contains a $(-1)$-curve [@BHPV04, Ch. III, Sect. 8].
:::

::: {.definition #def:multiple-fibre title="Multiple fibre" defines="multiple fibre; multiple fibre of an elliptic fibration; multiple-fibres|multiple fibres"}

Let $f\colon X\to B$ be a fibration from a smooth surface.
A singular @{term:def:base-scheme/fibre} $X_s=\sum n_iC_i$ is a @{term:def:multiple-fibre} of multiplicity $n$ if $n=\gcd\{n_i\}>1$.
Then $X_s=n\cdot F$ for an effective divisor $F$ [@BHPV04, Ch. III, Sect. 8].
:::

::: {#def:halphen-surface-index .definition title="Index, Halphen pencil, Halphen surface" defines="rational elliptic surface; rational genus-one surface; Halphen index; rational-elliptic-surfaces|rational elliptic surfaces; halphen-pencil-of-index-m|Halphen pencil of index $m$; halphen-surface-of-index-m|Halphen surface of index $m$; index; initial-index|Index"}

A @{term:def:halphen-surface-index/rational-genus-one-surface} is a smooth @{term:def:projective-variety/projective} rational surface $Y$ with a @{term:def:relatively-minimal-fibration} $\pi: Y\to\PP^1$ whose generic [fiber]{.other-sense} is a smooth geometrically integral curve of genus one. The term @{term:def:halphen-surface-index} is also used here without requiring a section; a section makes the fibration Jacobian.
Its @{term:def:halphen-surface-index/index} is the [minimal]{.other-sense} $m$ with $\pi$ given by $|-mK_Y|$.
A @{term:def:halphen-surface-index/halphen-pencil-of-index-m} is the plane pencil associated with such a fibration by a blowdown to $\PP^2$: its members have @{term:def:degree-of-plane-pencil/degree} $3m$ and nine, possibly infinitely near, @{term:def:base-point-linear-system/base-points} of multiplicity $m$ [@MZ21, §1]. Its resolved @{term:def:halphen-surface-index/rational-genus-one-surface} is a @{term:def:halphen-surface-index/halphen-surface-of-index-m}. The minimality of $m$ is part of the @{term:def:halphen-surface-index/index} condition.
:::

::: {.definition #def:nodal-curve title="Ordinary nodes of a curve" defines="ordinary node; ordinary double point; nodal; nodal curve; initial-nodal|Nodal; ordinary double points; nodal curves; ordinary nodes; dual graph; dual graphs"}
Let $C$ be a curve over a field $k$. A @{term:def:closed-subset/closed} point $p$ is an @{term:def:nodal-curve}, or an @{term:def:nodal-curve/ordinary-double-point}, if at a point $\bar p$ above it over $\bar k$ the completed local ring is
$$
\widehat{\mathcal O}_{C_{\bar k},\bar p}\cong\bar k[[u,v]]/(uv).
$$
A @{term:def:nodal-curve/nodal-curve} has only these singularities [@stacks-0C46].

The @{term:def:nodal-curve/dual-graph} has a vertex for each @{term:def:irreducible-closed-subset/irreducible} component and one [edge]{.other-sense} for each node. The two branches determine the endpoints. A node on a single component gives a @{term:def:free-category/loop}.
:::

::: {.definition #def:ordinary-double-point title="Ordinary double point" defines="ordinary double point; node of a surface; a-1-singularity|$A_1$ singularity; ordinary-double-points|ordinary double points"}

An @{term:def:ordinary-double-point} of a surface is the singularity of type $A_1$, with local equation
$$
x^2+y^2+z^2=0
$$
[@Dol12, Thm. 8.2.28 for $n=1$; @BHPV04, Ch. VIII, Sect. 16].
:::

::: {.definition #def:minimal-resolution-of-surface-singularity title="Minimal resolution of a surface singularity" defines="minimal resolution of a surface singularity; minimal resolution; minimal|minimal; minimal resolutions; initial-minimal-resolutions|Minimal resolutions"}

A resolution of singularities $\pi\colon Y\to X$ of a normal surface $X$ is @{term:def:minimal-resolution-of-surface-singularity/minimal} if $\pi$ contracts no $(-1)$-curve of $Y$; every normal surface has a unique @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} (see [@BHPV04, Ch. III, Sect. 6, Thm. 6.2]).
:::

::: {.definition #def:degree-of-del-pezzo-surface title="Degree of a del Pezzo surface" defines="degree of a del Pezzo surface; del Pezzo surface; del-pezzo-surfaces|del Pezzo surfaces; degree|degree"}

A @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} is a normal surface $S$ whose @{term:def:canonical-bundle/canonical-sheaf} $\omega_S$ is @{term:def:finite-locally-free-module/invertible}, with $\omega_S^{-1}$ @{term:def:ample-line-bundle} and all singularities rational double points [@Dol12, Def. 8.1.12].
Its @{term:def:degree-of-del-pezzo-surface/degree} is the self-intersection number $d=K_S^2$ [@Dol12, Def. 8.1.16].
:::

## Singularities in the minimal model program

::: {.definition #def:discrepancy defines="discrepancy; a-e-x-d|$a(E, X, D)$; discrep-x-d|$\operatorname{discrep}(X, D)$" title="Discrepancies"}

Let $(X, D)$ be a normal pair with $K_X + D$ $\QQ$-Cartier, and let $f\colon Y \to X$ be a birational @{term:def:cells/morphism} from a normal variety $Y$.
The @{term:def:discrepancy} $a(E, X, D)$ of an $f$-exceptional prime divisor $E$ is defined by
$$
K_Y + D_Y = f^*(K_X + D) + \Sum_E a(E, X, D)\, E
,
$$
where $D_Y = f_*^{-1}D$ is the birational transform of $D$ [@KM98, Def. 2.25].
The @{term:def:discrepancy} of $(X, D)$ is
$$
\operatorname{discrep}(X, D) \definedas \inf_E \theset{a(E, X, D) \mid E \text{ is an exceptional divisor over } X}
$$
[@KM98, Def. 2.28].
:::

::: {.definition #def:mmp-singularities defines="terminal pair; canonical pair; kawamata-log-terminal-klt-pair|Kawamata log terminal (klt) pair; purely-log-terminal-plt-pair|purely log terminal (plt) pair; log-canonical-lc-pair|log canonical (lc) pair; canonical|canonical; kawamata-log-terminal-klt|Kawamata log terminal (klt); purely-log-terminal-plt|purely log terminal (plt); terminal; log-canonical-lc|log canonical (lc)" title="Singularities of pairs"}

With discrepancies as in @def:discrepancy, write $D = \Sum_i a_i D_i$ with distinct prime divisors $D_i$.
The pair $(X, D)$ is

- @{term:def:mmp-singularities/terminal} if $\operatorname{discrep}(X, D) > 0$;

- @{term:def:mmp-singularities/canonical} if $\operatorname{discrep}(X, D) \geq 0$;

- @{term:def:mmp-singularities/kawamata-log-terminal-klt} if $\operatorname{discrep}(X, D) > -1$ and $\lfloor D\rfloor\leq0$;

- @{term:def:mmp-singularities/purely-log-terminal-plt} if $\operatorname{discrep}(X, D) > -1$;

- @{term:def:mmp-singularities/log-canonical-lc} if $\operatorname{discrep}(X, D) \geq -1$

[@KM98, Def. 2.34].
:::

::: {.definition #def:divisorial-log-terminal title="Divisorial log terminal pairs" defines="divisorial log terminal (dlt) pair; divisorial-log-terminal|divisorial log terminal"}

Let $X$ be a normal variety and let $D = \Sum_i a_i D_i$ be a sum of distinct prime divisors with $0\leq a_i\leq1$, such that $m(K_X + D)$ is Cartier for some $m > 0$.
The pair $(X, D)$ is @{term:def:divisorial-log-terminal/divisorial-log-terminal} (dlt)* if there is a @{term:def:closed-subset} $Z\subset X$ such that:

1. $X\sm Z$ is smooth and $D|_{X\sm Z}$ is an snc divisor;

2. if $f\colon Y\to X$ is birational and $E\subset Y$ is an @{term:def:irreducible-closed-subset/irreducible} divisor with $\operatorname{center}_X E\subset Z$, then $a(E, X, D) > -1$

[@KM98, Def. 2.37].
:::

::: {.definition #def:demi-normal-slc defines="demi-normal scheme; semi-log-canonical-slc-pair|semi-log canonical (slc) pair; demi-normal|demi-normal; semi-log-canonical-slc|semi-log canonical (slc)" title="Demi-normality and semi-log-canonicity"}

- A @{term:def:scheme-as-lrs/scheme} $X$ is @{term:def:demi-normal-slc/demi-normal} if it satisfies Serre's condition $S_2$ and each of its codimension-$1$ points is a @{term:def:regular-scheme/regular} point or a node [@Kol23a, Def. 11.10].

- Let $X$ be @{term:def:demi-normal-slc/demi-normal}, with normalization $\pi\colon\bar X\to X$ and conductors $\Sigma\subset X$ and $\bar\Sigma\subset\bar X$.
  Let $D$ be an effective $\RR$-divisor on $X$ whose support contains no @{term:def:irreducible-closed-subset/irreducible} component of $\Sigma$, and let $\bar D$ be the divisorial part of $\pi^{-1}(D)$.
  The pair $(X, D)$ is @{term:def:demi-normal-slc/semi-log-canonical-slc} if $K_X + D$ is $\RR$-Cartier and $(\bar X, \bar\Sigma + \bar D)$ is log @{term:def:mmp-singularities/canonical} (see [@Kol23a, Def. 11.11]).
:::

::: {.definition #def:index-of-log-del-pezzo-surface title="Index of a log del Pezzo surface" defines="index of a log del Pezzo surface; log del Pezzo surface; log-del-pezzo-surface-of-index-leq-2|log del Pezzo surface of index $\leq 2$; index; log del Pezzo surfaces"}

A [complete]{.other-sense} algebraic surface $Z$ with log @{term:def:mmp-singularities/terminal} singularities is a @{term:def:index-of-log-del-pezzo-surface/log-del-pezzo-surface} if its anticanonical divisor $-K_Z$ is @{term:def:ample-line-bundle}. The @{term:def:index-of-log-del-pezzo-surface/index} of a point $z\in Z$ is the [minimal]{.other-sense} positive integer $i$ for which $iK_Z$ is a Cartier divisor in a neighbourhood of $z$ [@AN06, §0.1]. For a resolution of singularities $\pi\colon Y\to Z$ with $K_Y=\pi^*K_Z+\sum\alpha_iF_i$, the least common multiple of the denominators of the $\alpha_i$ is the @{term:def:index-of-log-del-pezzo-surface/index} of $Z$ [@AN06, §1.1].
:::

::: {.definition #def:log-del-pezzo-pair-index-two title="Log del Pezzo pair of index at most two" defines="log del Pezzo pair of index at most two; log-del-pezzo-pair-of-index-2|log del Pezzo pair of index $2$; del-pezzo-surface-with-boundary-of-index-leq-2|del Pezzo surface with boundary of index $\leq 2$"}

Let $Y$ be a normal @{term:def:projective-variety/projective} surface and $C$ a reduced effective Weil divisor. The pair $(Y,C)$ is a @term:def:log-del-pezzo-pair-index-two if it is log @{term:def:mmp-singularities/canonical} and $-2(K_Y+C)$ is an @{term:def:ample-line-bundle} Cartier divisor [@AT17, Lem. 2.3 and Def. 3.1]. The phrase @{term:def:index-of-log-del-pezzo-surface/index} two in [@AT17, Def. 3.1] uses this convention; the least Cartier @{term:def:index-of-log-del-pezzo-surface/index} of $K_Y+C$ may be one. The absolute surface @{term:def:index-of-log-del-pezzo-surface/index} of @def:index-of-log-del-pezzo-surface concerns $K_Y$ alone.
:::

::: {.definition #def:index-of-calabi-yau-pair title="Index of a Calabi–Yau pair" defines="index of a Calabi–Yau pair; index of a CY pair; index of an anticanonical pair; calabi-yau-pair|Calabi–Yau pair; CY pair; CY; index; calabi-yau-pairs|Calabi–Yau pairs"}

A @{term:def:projective-variety/projective} slc pair (@def:demi-normal-slc) $(X,\Delta)$ is @{term:def:index-of-calabi-yau-pair/cy} if $K_X+\Delta\sim_{\mathbb Q}0$. The @{term:def:index-of-calabi-yau-pair/index} of a @{term:def:index-of-calabi-yau-pair/cy-pair} $(X,\Delta)$ is the smallest positive integer $N$ such that $N(K_X+\Delta)\sim0$ [@ABB+23, Def. 2.1].
:::

::: {.definition #def:complete-intersection-variety title="Complete intersection" defines="complete intersection; strict complete intersection; complete intersections"}

A variety $Y\subset\PP^n$ of dimension $r$ is a ([strict]{.other-sense}) @{term:def:complete-intersection-variety} if its homogeneous ideal $I(Y)$ can be generated by $n-r$ elements, the codimension of $Y$ [@Har77, Ch. I, Ex. 2.17].
:::

::: {.definition #def:nondegenerate-projective-variety title="Nondegenerate projective variety" defines="nondegenerate projective variety; nondegenerate variety; nondegenerate|nondegenerate"}

A variety $X\subset\PP^n$ is @{term:def:nondegenerate-projective-variety/nondegenerate} if it spans $\PP^n$, that is, if $X$ is contained in no hyperplane [@Har92, Lecture 11].
:::

## Kodaira dimension and minimal surfaces

For a @{term:def:smooth-projective-surface} $S$, put $P_m(S)=h^0(S,mK_S)$.
Its Kodaira dimension is the largest dimension of the @{term:def:codomain-of-a-map/image} of a
pluricanonical rational map $\varphi_{|mK_S|}$, or $-\infty$ if all
$P_m$ vanish [@Bea96, Definition VII.1]. Equivalently it measures the
growth of the nonzero plurigenera. The growth must be taken along
sufficiently divisible @{term:def:numerical-polarization/degrees}: on an @{term:def:enriques-surface} $P_m$ is zero
for [odd]{.other-sense} $m$ and one for [even]{.other-sense} $m$.

The [minimal]{.other-sense} @{term:def:smooth-projective-surface/smooth-projective-surfaces} fall into the following classes
[@Bea96, Chapters III, VII–X].

| Kodaira dimension | [Minimal]{.other-sense} models |
| --- | --- |
| $-\infty$ | $\PP^2$ and [minimal]{.other-sense} ruled surfaces $\PP_C(E)$, excluding $\mathbb F_1$ |
| $0$ | Abelian, K3, Enriques, and bielliptic surfaces |
| $1$ | Properly [elliptic]{.other-sense} surfaces |
| $2$ | Surfaces of general type |

Here a ruled surface is birational to $C\times\PP^1$; the rational
case has $C\cong\PP^1$. Among ruled surfaces, $\mathbb F_1$ is not
[minimal]{.other-sense}. A @{term:def:smooth-projective-surface} is ruled if and only if $P_{12}=0$;
in particular, $p_g=0$ and $q\geq2$ imply ruledness
[@Bea96, Chapters V–VI]. Classification by Kodaira dimension separates
birational types; it does not determine an individual surface or its
moduli. For curves the corresponding distinction is genus: $\mathcal M_g$
has dimension $3g-3$ for $g\geq2$, whereas the coarse spaces
$\mathcal M_0$ and $\mathcal M_1$ have dimensions zero and one.

For compact complex surfaces the classification is broader. There are
nonprojective complex tori and @{term:def:k3-surface/k3-surfaces}, non-Kähler Kodaira surfaces
of Kodaira dimension zero, and class VII surfaces of Kodaira dimension
$-\infty$ [@BHPV04, Chapter VI].

Kodaira dimension one does not prevent endomorphisms of @{term:def:degree-of-finite-morphism/degree} greater
than one. If $E$ is an [elliptic]{.other-sense} curve and $C$ has genus at least two,
then $E\times C$ has Kodaira dimension one and
$[n]\times\operatorname{id}_C$ has @{term:def:degree-of-finite-morphism/degree} $n^2$ for $n>1$.

::: {.example #ex:clebsch-cubic title="The Clebsch cubic"}
The equations
$$
\sum_{i=0}^4 x_i=0,\qquad \sum_{i=0}^4 x_i^3=0
$$
define a smooth cubic surface in a hyperplane $\PP^3\subset\PP^4$.
At a putative singular point all $x_i^2$ would be equal. Five numbers
each equal to $a$ or $-a$ cannot sum to zero unless $a=0$, which gives
no @{term:def:projective-morphism-of-schemes/projective} point. Like every smooth cubic surface over $\CC$, it has
twenty-seven lines [@Bea96, Chapter IV]: in the plane blowup model these
are the six exceptional curves, the fifteen transforms of lines through
pairs of the six points, and the six transforms of conics through five
points. Smoothness is essential to this line count.
:::

## $K3$ surfaces

::: {.definition #def:k3-surface title="K3 surface" defines="$K3$ surface; q-x|$q(X)$; k3-surface|K3 surface; K3 surfaces; k3-surfaces-2|K3 Surfaces"}

A @{term:def:k3-surface} is a smooth, @{term:def:projective-variety/projective}, geometrically integral surface $X$ over $k = \CC$ such that its @{term:def:canonical-bundle} is trivial,
$$
\omega_X \cong \OO_X
\qquad\text{(equivalently } K_X\sim 0\text{)},
$$
and its irregularity vanishes,
$$
q(X) \definedas h^{0,1}(X) = h^1(X, \OO_X) = 0
.
$$
:::

::: {.definition #def:nodal-k3-surface title="Nodal K3 surface" defines="nodal K3 surface; nodal-k3-surface-2|nodal $K3$ surface; nodal-k3-surfaces|nodal K3 surfaces; nodal"}

A @{term:def:nodal-k3-surface} is a normal surface whose only singularity is an @{term:def:ordinary-double-point} of type $A_1$ and whose @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} is a @{term:def:k3-surface/k3-surface}. The exceptional curve over the node is a smooth rational curve of self-intersection $-2$, as in [@Mez21, Rem. 4.3.9 and §4.5].
:::

::: {.definition #def:ample-cone title="Ample cone" defines="ample cone; a-x|$A(X)$; ample-cones|ample cones"}

Let $X$ be a @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surface} with Picard @{term:def:lattice/lattice} $S_X$.
The @{term:def:ample-cone} $A(X)\iscontainedin S_X\tensor_\ZZ\RR$ is the set of @{term:def:ample-line-bundle/ample-classes}.
It is one connected component of
$$
\theset{ x\in S_X\tensor_\ZZ\RR \;\middle|\; x^2 > 0,\ x\cdot d \neq 0 \text{ for every short root } d \text{ of } S_X }
,
$$
that is, one chamber (@def:weyl-chamber) of the complement of the @{term:not:hyperbolic-polytope-setting/mirrors} of the roots inside the @{term:not:reflection-groups-sign-convention/positive-cone}, in the sense of @def:weyl-chamber.
:::

::: {.definition #def:nef-cone title="Nef cone" defines="nef cone; nef-x|$\operatorname{Nef}(X)$; nef class; nef-classes|nef classes; nef-cones|nef cones; nef; initial-nef|Nef"}

Let $X$ be a @{term:def:smooth-projective-surface}.
A class $\alpha\in\operatorname{NS}(X)_{\bR}$ is @{term:def:nef-cone/nef} if $(\alpha\cdot C)\ge0$ for every curve $C\subset X$.
The @{term:def:nef-cone} $\operatorname{Nef}(X)\subseteq\operatorname{NS}(X)_{\bR}$ is the @{term:def:closed-cone/cone} of @{term:def:nef-cone/nef-classes}; it is convex and is the closure of the @{term:def:ample-cone} (see [@Huy16, Ch. 8, Def. 1.1; @Laz04, Def. 1.4.20]).
For a @{term:def:k3-surface/k3-surface} the @{term:def:ample-cone} is that of @def:ample-cone.
More generally, a $\QQ$-Cartier divisor on a proper variety is @{term:def:nef-cone/nef} when it has nonnegative intersection with every integral curve [@KM98, Notation 0.4(3)]. Over a @{term:def:base-scheme/base} one tests the curves contracted by the structure @{term:def:cells/morphism}.
:::

Terminology for Calabi–Yau varieties varies. In the convention used
here, *weak Calabi–Yau* means smooth and @{term:def:projective-variety/projective} with
$\omega_X\simeq\mathcal O_X$; the *strong* condition also asks for
$H^i(X,\mathcal O_X)=0$ for $0<i<\dim X$ and trivial fundamental
@{term:def:group/group}. In dimension two, an abelian surface meets the weak condition,
whereas a @{term:def:k3-surface/k3-surface} meets the strong one.

::: {.proposition #prop:k3-lattice title="The K3 lattice"}

Let $X$ be a $K3$ surface.
With its cup-product pairing, $H^2(X;\ZZ)$ is isometric to the $K3$ @{term:def:lattice/lattice}
$$
\lkt = U^3 \oplus E_8^{2} = \latII_{3, 19}
,
$$
the @{term:def:orthogonal-sum/orthogonal} direct sum of three @{term:def:hyperbolic-plane/hyperbolic-planes} and two copies of the negative-definite $E_8$ @{term:def:lattice/lattice} of @def:lattice-En.
It is @{term:def:even-lattice/even}, unimodular, of @{term:def:signature} $(3, 19)$ [@Huy16, Prop. 1.3.5].
:::

::: {.proof proves="prop:k3-lattice"}
Simple connectivity and the universal coefficient theorem give @{term:def:torsion-free-module/torsion-free} $H^2(X;\ZZ)$, and [Poincaré]{.other-sense} duality makes its pairing unimodular.
The second Stiefel--Whitney class vanishes because $K_X$ is trivial, so Wu's formula makes the pairing @{term:def:even-bilinear-form/even}.
Noether's formula gives $c_2(X)=12\chi(\OO_X)=24$, hence $b_2=22$.
The real and imaginary parts of a holomorphic two-form and a Kähler class span the positive directions by the Hodge [index]{.other-sense} theorem.
Thus there are three positive and nineteen negative directions.
The classification of @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattices} gives the displayed decomposition, as in [@Huy16, Proposition 1.3.5].
:::

::: {#not:k3-lattice-e8-sign .notation title="Sign of $E_8$ in the K3 lattice" defines="$E_8(-1)$"}

If $E_8$ denotes the positive-definite root @{term:def:lattice/lattice}, write @{term:not:k3-lattice-e8-sign} for its negative. The K3 @{term:def:lattice/lattice} is then $U^3\oplus E_8(-1)^2$.
:::

::: {.definition #def:marked-k3-surface title="Marked K3 surface" defines="marked $K3$ surface"}

A @{term:def:marked-k3-surface} is a pair $(X, \varphi)$ of a $K3$ surface $X$ and an isometry
$$
\varphi\colon H^2(X; \ZZ) \iso \lkt
$$
[@Huy16, Sec. 6.3.3].
:::

### Markings and periods

::: {.definition #def:period-map title="Period matrix and period map" defines="period matrix; pi-t|$\Pi(t)$; period map; p|$\mathcal P$; omega-i|$\omega_i$; p-x|$P_X$; omega|$\omega$; projective period map; period-maps|period maps; period; period point; periods; initial-period|Period; period points; initial-periods|Periods"}

Let $\pi\colon\mathcal X\to M$ be a smooth @{term:def:projective-morphism-of-schemes/projective} family of complex $m$-folds (or a smooth proper Kähler family) over a connected complex manifold $M$ or a connected complex quasi-projective [base]{.other-sense} taken in the analytic topology. Fix a reference @{term:def:fiber-over-point/fibre} $X=X_{t_0}$ and a @{term:def:based-module} $\Sigma_0,\ldots,\Sigma_{k-1}$ of $H_m(X,\ZZ)/\mathrm{tors}$. @{term:def:transport-and-monodromy/initial-parallel-transport} along a @{term:def:path-connectedness} from $t_0$ to $t$ gives cycles $\Sigma_i(t)$ on $X_t$. Integration identifies the de Rham class of an $m$-form $\Omega$ with $d\Omega=0$ with the functional
$$
H_m(X_t,\ZZ)/\mathrm{tors}\longrightarrow\CC,\qquad
\Sigma\longmapsto\int_\Sigma\Omega.
$$
Indeed integration on cycles gives the de Rham [comparison]{.other-sense} with singular cohomology, and [evaluation]{.other-sense} on integral @{term:def:homology/homology} identifies $H^m(X_t,\CC)$ with this space of functionals. For a @{term:def:cells/morphism} $f\colon Y\to X_t$, the [comparison]{.other-sense} is natural because $\int_\gamma f^*\Omega=\int_{f_*\gamma}\Omega$.

In a local holomorphic frame $\omega_1(t),\ldots,\omega_p(t)$ of $F^m_t=H^{m,0}(X_t)$, the @{term:def:period-map} is
$$
\Pi(t)_{ji}=\int_{\Sigma_i(t)}\omega_j(t).
$$
Its rows are the coordinates of these classes in the cohomology @{term:def:based-module} [dual]{.other-sense} to the transported cycles. Replacing the frame by $\omega'_j=\sum_l C_{jl}\omega_l$ and the cycles by $\Sigma'_i=\sum_l\Sigma_l B_{li}$ gives $\Pi'=C\Pi B$. Left multiplication by the change of frame leaves the row space unchanged. Right multiplication expresses that same subspace in the new coordinates.

Transport on the universal cover $\widetilde M$ therefore gives a @{term:def:calculus-holomorphic-map/holomorphic-map} to $\Gr(p,H^m(X,\CC))$. For a polarized variation the full Hodge filtration gives the @{term:def:period-map/period-map} $\mathcal P\colon M\to\mathcal D/\Gamma$, where $\mathcal D$ classifies filtrations of the prescribed @{term:def:polarized-integral-vhs/hodge-numbers} satisfying the Hodge--Riemann relations and $\Gamma$ is the @{term:def:transport-and-monodromy/monodromy-group}. The row space above records its top filtration piece.

When $p=1$, as for a @{term:def:k3-surface/k3-surface}, choose a local generator $\Omega_t$ of the Hodge line and put $\omega_i(t)=\int_{\Sigma_i(t)}\Omega_t$. The @{term:def:period-map/projective-period-map} in a @{term:def:calculus-horizontal-section/flat} marking is
$$
\omega\colon\widetilde M\to\PP(H^m(X,\CC)),\qquad
\tilde t\longmapsto P_{X_t,\tilde t}=[\omega_0(t):\cdots:\omega_{k-1}(t)].
$$
For a marked @{term:def:k3-surface/k3-surface} with marking $\varphi\colon H^2(X_t,\ZZ)\isoto\lkt$, the @{term:def:period-map/period-point} is the line $\varphi_{\CC}(H^{2,0}(X_t))\subset\lkt\otimes\CC$. Rescaling $\Omega_t$ fixes the point. A deck transformation acts on it by @{term:def:projective-action/projective-monodromy}. Over $M$ the Hodge line defines a section of the projectivized cohomology bundle, and the marked @{term:def:period-map/period} descends to the quotient by $\Gamma$. A global @{term:def:calculus-horizontal-section/flat} marking gives a map to the fixed @{term:def:projective-morphism-of-schemes} itself.
:::

::: {.proposition #prop:k3-hodge-diamond title="Hodge diamond of a K3 surface"}

The @{term:def:polarized-integral-vhs/hodge-numbers} of a $K3$ surface are
$$
h^{0,0} = h^{2,2} = 1,
\qquad
h^{1,1} = 20,
\qquad
h^{2,0} = h^{0,2} = 1,
$$
and all other @{term:def:polarized-integral-vhs/hodge-numbers} vanish [@Huy16, Sec. 1.2, (2.7)].
So the Hodge diamond is
$$
\begin{matrix}
 &  & 1 &  & \\
 & 0 &  & 0 & \\
1 &  & 20 &  & 1 \\
 & 0 &  & 0 & \\
 &  & 1 &  &
\end{matrix}
$$
and the second Betti number is $b_2(X)=1+20+1=22$.
In particular $\chi(\OO_X)=1-0+1=2$ and
$e(X)=1+22+1=24$. Noether's formula gives
$c_2(X)=12\chi(\OO_X)-K_X^2=24$.
The intersection form has @{term:def:signature} $3-19=-16$.
:::

::: {.proof proves="prop:k3-hodge-diamond"}

For a complex @{term:def:k3-surface/k3-surface} $X$, connectedness gives $h^{0,0}=1$, triviality of $K_X$ gives $h^{2,0}=1$, and simple connectedness gives $b_1=0$. Hodge decomposition and symmetry yield $h^{1,0}=h^{0,1}=0$; Serre duality determines the complementary entries. Thus $\chi(\mathcal O_X)=2$ and Noether's formula, using $K_X=0$, gives $c_2(X)=24$. By the topological Gauss--Bonnet theorem $e(X)=24$. [Poincaré]{.other-sense} duality gives $b_3=b_1=0$ and $b_4=b_0=1$, so $b_2=22$ and $h^{1,1}=20$. The @{term:def:maximal-positive-definite-subspace/positive-index} of the intersection form of a Kähler surface is $1+2h^{2,0}=3$ by the Hodge--Riemann bilinear relations, leaving @{term:def:negative-index/negative-index} $19$.
:::

The nowhere-vanishing holomorphic two-form on a @{term:def:k3-surface/k3-surface} is
symplectic and contracts @{term:def:calculus-tangent/vector-fields} to one-forms, giving
$T_X\simeq\Omega_X^1$. Since $h^{1,0}(X)=0$, it follows that
$H^0(X,T_X)=0$: there are no holomorphic infinitesimal
automorphisms. A complex @{term:def:k3-surface/k3-surface} is simply connected
[@Huy16, §§1.1–1.3]. There is also a direct algebraic obstruction to
a nontrivial connected finite étale cover $\pi:Y\to X$: its @{term:def:canonical-bundle} is trivial, while étale Riemann–Roch gives
$\chi(\mathcal O_Y)=\deg(\pi)\chi(\mathcal O_X)=2\deg(\pi)$.
But $Y$ is connected and proper, so Serre duality gives
$\chi(\mathcal O_Y)=2-h^1(\mathcal O_Y)\leq2$; hence
$\deg(\pi)=1$. Thus the étale fundamental @{term:def:group/group} is trivial.

::: {.example #ex:k3-projective-models title="Projective models of K3 surfaces"}

@{term:not:divisor-adjunction/initial-adjunction} gives $K_X\sim0$ for a smooth quartic $X\subset\PP^3$,
a smooth intersection of a quadric and a cubic in $\PP^4$, and a
smooth intersection of three quadrics in $\PP^5$: in each case the
sum of the defining @{term:def:degree-of-polynomial/degrees} equals the dimension of the ambient
@{term:def:projective-morphism-of-schemes} plus one. The standard cohomology sequence for a
@{term:def:complete-intersection-variety} gives $H^1(X,\OO_X)=0$, so each is a @{term:def:k3-surface/k3-surface} (see [@Huy16, §1.2]). Their @{term:def:coble-polarization-classes/hyperplane-classes} have squares $4$, $6$ and
$8$, respectively.
A quartic equation in four variables has
$h^0(\PP^3,\OO(4))=\binom{7}{4}=35$ coefficients. Projectivizing and
dividing by the $15$-dimensional @{term:def:group/group} $\PGL_4$ gives the expected
$34-15=19$ moduli dimensions for smooth quartics. This count agrees
with the degree-$4$ polarized K3 @{term:def:hsd-period-domain/period-domain}, but describes the
quartic model locus rather than every degree-$4$ polarized model.

If $B\subset\PP^2$ is a smooth sextic, its double cover $X\to\PP^2$
is also K3. Indeed $\pi_*\OO_X=\OO_{\PP^2}\oplus\OO_{\PP^2}(-3)$,
so $H^1(\OO_X)=0$, and the double-cover @{term:def:canonical-bundle/canonical} formula
@prop:double-cover-canonical-bundle gives
$K_X=\pi^*(K_{\PP^2}+\OO_{\PP^2}(3))\sim0$.
The @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the quotient of an abelian surface by
$a\mapsto-a$ is a Kummer @{term:def:k3-surface/k3-surface} (see [@Huy16, §1.2]).

For a quartic $X\subset\PP^3$ containing a line $R$, let $H$ be its
@{term:def:coble-polarization-classes} and $E=H-R$. The plane sections through $R$ give a
genus-one pencil $|E|$: $H^2=4$, $R^2=-2$, $H\cdot R=1$, hence
$E^2=0$ and $H\cdot E=3$. The classes
$L_k=H+(k-1)E$ then have
$L_k^2=6k-2$. They are @{term:def:saturation/primitive} since
$L_k\cdot E=3$ and $L_k\cdot R=3k-2$ are coprime. This supplies
explicit K3 @{term:def:numerical-polarization/polarizations} of genera
$3k$ for $k\geq1$; it is a family of @{term:def:numerical-polarization/degrees}, while nonemptiness of
the polarized K3 moduli space holds for every positive @{term:def:numerical-polarization/degree}
$2d$ [@Huy16, Chs. 2, 6].
The same construction gives unbounded @{term:def:saturation/primitive} @{term:def:numerical-polarization/polarization} @{term:def:numerical-polarization/degrees}
over a finite field: over $\mathbb F_{17}$, the smooth Fermat quartic
contains the line $x_0=\zeta x_1,\ x_2=\zeta x_3$ for an element
$\zeta$ of order eight. Its classes $L_k$ are defined over
$\mathbb F_{17}$ and have squares $6k-2$. Thus a fixed finite [base]{.other-sense}
field does not impose a bound on @{term:def:numerical-polarization/polarization} @{term:def:numerical-polarization/degree}.

For an @{term:def:ample-line-bundle/ample-line-bundle} $L$ on a @{term:def:k3-surface/k3-surface}, Riemann--Roch and
Kodaira vanishing give
$$
h^0(X,L)=\chi(X,L)=2+\frac{L^2}{2}.
$$
Thus $|L|$, when basepoint-free, maps to
$\PP^{\,1+L^2/2}$. In @{term:def:degree-line-bundle-curve/degree} $4$ the map can be hyperelliptic,
of @{term:def:degree-of-finite-morphism/degree} two onto a quadric, or birational onto a quartic surface;
the @{term:def:numerical-polarization/degree} alone does not choose the model
[@Huy16, §2.1; @Sai74, Thm. 5.2].
:::

::: {.proposition #prop:k3-elliptic-isotropic title="Isotropic classes and genus-one fibrations"}
A @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surface} $X$ admits a genus-one fibration
$X\to\PP^1$ if and only if $\NS(X)$ contains a nonzero class $v$
with $v^2=0$.
With a section, the genus-one fibration is Jacobian.
:::

::: {.proof proves="prop:k3-elliptic-isotropic"}
Distinct @{term:def:base-scheme/fibres} are disjoint and linearly equivalent, and an @{term:def:ample-line-bundle} divisor meets a @{term:def:base-scheme/fibre} positively.
Thus the @{term:def:base-scheme/fibre} class is nonzero and has square zero.

Conversely, take the generator $D$ of the @{term:def:saturation} of $\ZZ v$ with positive @{term:def:degree-line-bundle-curve/degree} against an @{term:def:ample-line-bundle/ample-class} $H$.
Riemann--Roch and Serre duality give $h^0(D)+h^0(-D)\geq 2$, and $-D$ has negative @{term:def:degree-line-bundle-curve/degree}, so $D$ is effective.
If $D\cdot C<0$ for an @{term:def:irreducible-closed-subset/irreducible} curve $C$, it is a component of $D$ with negative square, hence $C^2=-2$ by @{term:not:divisor-adjunction/adjunction}.
@{term:def:reflection-in-a-vector/initial-reflection} replaces $D$ by $D+(D\cdot C)C$.
It @{term:def:group-orbit/preserves} the chosen component of the @{term:not:reflection-groups-sign-convention/positive-cone} and its closure, since it fixes the positive vector $H+(H\cdot C)C/2$.
The new class therefore still has positive $H$-degree, and that integer has strictly decreased.
It remains @{term:def:saturation/primitive} of square zero, so the same Riemann--Roch argument applies.
After finitely many steps the class is @{term:def:nef-cone/nef}.
Its @{term:def:complete-linear-system} is a basepoint-free pencil of curves of genus one by [@Huy16, Proposition 11.1.3 and Remark 8.2.13].
:::

### Linear systems, curves, and positivity

For a line bundle $L$ on a @{term:def:projective-variety} $X$, the @{term:def:base-scheme} of
$|L|$ is cut out by the @{term:def:codomain-of-a-map/image} of the @{term:def:relative-evaluation}
$H^0(X,L)\otimes\mathcal O_X\to L$. Its support is the intersection of
the zero sets of all sections. Sections define a rational map
$X\dashrightarrow\mathbb P(H^0(X,L)^\vee)$ wherever they do not vanish
simultaneously. When $|L|$ is basepoint-free, its @{term:def:relative-evaluation}
defines a @{term:def:cells/morphism} on all of $X$. A rational map may also extend after
removing a fixed divisor, so regularity of the rational map alone is
not a basepoint-freeness test. A basepoint-free *multiple* of $L$
means that $L$ is semiample [@Huy16, §2.3].
For a smooth complex @{term:def:projective-variety} in a @{term:def:projective-morphism-of-schemes/projective} embedding,
Bertini's theorem makes a general hyperplane section smooth; for a
basepoint-free @{term:def:linear-system-divisors/linear-system} the general member is smooth under the
usual separability hypotheses [@Huy16, §2.3].

For a reduced, @{term:def:irreducible-closed-subset/irreducible} @{term:def:projective-variety/projective} curve $C$, let
$\nu:\widetilde C\to C$ be its normalization. Its geometric genus is
$g(\widetilde C)$, whereas $p_a(C)=1-\chi(\mathcal O_C)$. The normalization
sequence gives
$$
p_a(C)-g(\widetilde C)
=h^0(C,\nu_*\mathcal O_{\widetilde C}/\mathcal O_C)
=\sum_{p\in C_{\mathrm{sing}}}\delta_p.
$$
On a @{term:def:k3-surface/k3-surface}, @{term:not:divisor-adjunction/adjunction} gives $p_a(C)=1+C^2/2$. Hence an
@{term:def:irreducible-closed-subset/irreducible} curve has $C^2\geq-2$, and an @{term:def:irreducible-closed-subset/irreducible} curve of square
$-2$ is smooth and rational. If $C$ is smooth of genus $g\geq1$, the restriction
sequence and $K_X=0$ give $h^0(X,\mathcal O_X(C))=g+1$
[@Huy16, §§2.1–2.2].

An unpointed [stable]{.other-sense} curve of genus at least two is a connected,
[complete]{.other-sense} @{term:def:nodal-curve/nodal-curve} with finite @{term:def:endomorphism-monoid/automorphism-group}. Its nodes have
completed local ring $\mathbb C[[x,y]]/(xy)$. A smooth proper genus-one
curve over a @{term:def:base-scheme} becomes an [elliptic]{.other-sense} curve when supplied with
a section; the section is its @{term:def:group/group} identity. This distinction also
applies to the generic @{term:def:base-scheme/fibers} of genus-one fibrations on surfaces.

A line bundle is @{term:def:nef-cone/nef} when its intersection with every integral curve
is nonnegative. On a @{term:def:smooth-projective-surface}, a @{term:def:nef-cone/nef} line bundle is
big exactly when its square is positive. The @{term:def:ample-cone} is the
interior of the @{term:def:nef-cone}; on a K3 it is the component of the @{term:not:reflection-groups-sign-convention/positive-cone} cut out by positive intersection with every smooth rational
$(-2)$-curve. Thus a @{term:def:nef-cone/nef} and big class may lie on a @{term:not:coxeter-polytope-faces} and need not
be @{term:def:ample-line-bundle}. [Even]{.other-sense} on a K3, $|L|$ itself need not be basepoint-free for a
@{term:def:nef-cone/nef} and big $L$; the fixed-part alternatives are described by
Saint-Donat [@Sai74; @Huy16, §2.3]. Kleiman's criterion concerns
[strict]{.other-sense} positivity on the @{term:def:closed-cone/closed-cone} of curves, rather than merely
nonnegative intersection with each curve.
The @{term:def:closed-cone/cone} of effective curves $\mathrm{NE}(X)\subset N_1(X)_{\mathbb R}$
is generated by classes of integral curves with nonnegative real
coefficients. Its closure $\overline{\mathrm{NE}}(X)$ is the @{term:def:closed-subset/closed}
Mori @{term:def:closed-cone/cone}; the @{term:def:nef-cone} in $N^1(X)_{\mathbb R}$ is its @{term:def:dualizable-object/dual} under
intersection.

In @{term:def:characteristic-of-field/characteristic} zero, Kawamata–Viehweg vanishing on a @{term:def:smooth-projective-surface} gives $H^i(X,K_X+L)=0$ for $i>0$ when $L$ is @{term:def:nef-cone/nef}
and big. This statement fails in general in positive @{term:def:characteristic-of-field/characteristic}.
For @{term:def:k3-surface/k3-surfaces}, the corresponding $H^1(X,L)=0$ for @{term:def:nef-cone/nef} and big $L$
holds in every @{term:def:characteristic-of-field/characteristic} by the surface argument in
[@Huy16, §3.1].
The numerical bound $\rho(X)\leq22$ also holds in positive
@{term:def:characteristic-of-field/characteristic}: for a prime $\ell$ different from the @{term:def:characteristic-of-field/characteristic},
the Kummer sequence injects $\mathrm{NS}(X)\otimes\mathbb Q_\ell$
into $H^2_{\mathrm{\acute et}}(X,\mathbb Q_\ell(1))$, whose dimension is
$22$ [@Huy16, §§1.3, 3.2]. In contrast, over $\mathbb C$ the Hodge
bound is $\rho(X)\leq h^{1,1}(X)=20$.

### Nonsymplectic automorphisms

::: {.proposition #prop:nonsymplectic-k3-projective title="Nonsymplectic finite-order automorphisms force projectivity"}
Let $X$ be a compact complex @{term:def:k3-surface/k3-surface} and $g$ a finite-order
automorphism whose action on $H^{2,0}(X)$ is nontrivial. Then $X$ is
@{term:def:projective-variety/projective}.
:::

::: {.proof proves="prop:nonsymplectic-k3-projective"}
Average a Kähler class over $\langle g\rangle$. The invariant real
subspace of $H^2(X,\RR)$ is of type $(1,1)$, since the invariant
subspaces of $H^{2,0}$ and $H^{0,2}$ vanish. The invariant subspace is
defined over $\QQ$, so it contains a rational class arbitrarily close
to the averaged Kähler class. Openness of the Kähler @{term:def:closed-cone/cone} makes that
rational class Kähler. An integral multiple is the first Chern class
of a positive line bundle $L$ by the Lefschetz $(1,1)$ theorem.
Then $c_1(L)^2>0$, so $X$ is @{term:def:projective-variety/projective} (see [@BHPV04, Ch. IV, Thm. 6.2]).
:::

## Enriques surfaces

::: {.definition #def:enriques-surface title="Enriques surface" defines="Enriques surface; Enriques involution; enriques-surfaces|Enriques surfaces; enriques-involutions|Enriques involutions; enriques-surfaces-2|Enriques Surfaces"}

An @{term:def:enriques-surface} is a non-rational algebraic surface $Z$ of Kodaira dimension $\kappa(Z) = 0$ for which
$$
h^1(\OO_Z) = h^2(\OO_Z) = 0
$$
and the @{term:def:canonical-bundle/canonical-class} $K_Z$ is a nontrivial $2$-torsion element of $\Pic(Z)$.

Equivalently, $Z=X/\langle\iota\rangle$ for a $K3$ surface $X$ and a fixed-point-free @{term:def:endomorphism-monoid/involution} $\iota$, called an @{term:def:enriques-surface/enriques-involution}.
:::

::: {#def:nodal-enriques-surface .definition title="Nodal and unnodal" defines="nodal Enriques surface; unnodal Enriques surface; nodal-enriques-surfaces|nodal Enriques surfaces; nodal|nodal; unnodal|unnodal; initial-nodal|Nodal; initial-nodal-enriques-surfaces|Nodal Enriques surfaces"}

An @{term:def:enriques-surface} $Y$ is @{term:def:nodal-enriques-surface/nodal} if it contains a smooth rational $(-2)$-curve, and @{term:def:nodal-enriques-surface/unnodal} otherwise [@CDL25, §5.6].
:::

::: {.definition #def:numerical-polarization title="Numerical polarization" defines="numerical polarization; degree of a numerical polarization; degree|degree; polarization|polarization; degree of the numerical polarization; degrees; polarizations; initial-degree|Degree; Numerical polarizations; numerical-polarizations-2|numerical polarizations; initial-numerical-polarization|Numerical polarization; polarizing; initial-polarizations|Polarizations"}

A @{term:def:numerical-polarization} $[h]$ on an algebraic surface $Z$ --- for instance an @{term:def:enriques-surface} --- is the numerical class of $h \definedas c_1(\mcl)$ for an @{term:def:ample-line-bundle/ample-line-bundle} $\mcl\in\Pic(Z)$, often written $[\mcl]$.
The @{term:def:numerical-polarization/degree-of-the-numerical-polarization} is its self-intersection $h^2$, computed in $\Num(Z)$.

A @{term:def:numerical-polarization/polarizing} divisor represents the prescribed @{term:def:numerical-polarization/polarization} class. In a quasi-polarized problem we use the prescribed big and @{term:def:nef-cone/nef-class} instead.
:::

::: {.proposition #prop:enriques-minimal title="Enriques surfaces are minimal"}

An @{term:def:enriques-surface} contains no smooth rational curve of square $-1$.
:::

::: {.proof proves="prop:enriques-minimal"}

Let $Z$ be an @{term:def:enriques-surface} and let $E\subset Z$ be a smooth rational curve with $E^2 = -1$.
By @{term:not:divisor-adjunction/adjunction}, $K_Z\cdot E = 2g(E) - 2 - E^2 = -2 + 1 = -1$.
By @def:enriques-surface, $2K_Z\sim 0$, so $2(K_Z\cdot E) = 0$ and $K_Z\cdot E = 0$.
This is a contradiction.
:::

::: {.proposition #prop:enriques-universal-cover title="The K3 cover of an Enriques surface"}

Let $Z$ be an @{term:def:enriques-surface}.
Then $\pi_1(Z)\cong\ZZ/2\ZZ$, and the universal covering $X\to Z$ is a $K3$ surface [@BHPV04, Lemma VIII.15.1(ii)].
Its deck @{term:def:group/group} is $\langle\iota\rangle\cong\ZZ/2\ZZ$, where $\iota$ is the @{term:def:enriques-surface/enriques-involution} of @def:enriques-surface.
:::

::: {.proof proves="prop:enriques-universal-cover"}

The @{term:def:enriques-surface} in @def:enriques-surface is the quotient of a @{term:def:k3-surface/k3-surface} $X$ by its fixed-point-free @{term:def:endomorphism-monoid/involution} $\iota$. Over $\CC$ the quotient map is a connected two-sheeted topological covering. The @{term:def:k3-surface/k3-surface} is simply connected, so this covering is universal, and its deck transformations are the identity and $\iota$. The fundamental @{term:def:group/group} of the quotient is isomorphic to this deck @{term:def:group/group}.
:::

::: {.proposition #prop:enriques-cohomology title="Hodge numbers and cohomology of an Enriques surface"}

Let $Z$ be an @{term:def:enriques-surface}.
Then
$$
h^{1,0}(Z) = h^{0,1}(Z) = h^{2,0}(Z) = h^{0,2}(Z) = 0,
\qquad
h^{1,1}(Z) = 10
$$
[@BHPV04, Lemma VIII.15.1(i)], and $h^{0,0}(Z)=h^{2,2}(Z)=1$.
The first Chern class is an @{term:def:isomorphism-of-objects/isomorphism}
$$
c_1\colon\Pic(Z) \iso H^2(Z; \ZZ) \cong \ZZ^{10}\oplus \ZZ/2\ZZ
$$
[@BHPV04, Prop. VIII.15.2].
The intersection form on the @{term:def:torsion-free-module/torsion-free} quotient of $H^2(Z;\ZZ)$ is isometric to the @{term:def:enriques-lattice} $E_{10}=U\oplus E_8\iso\latII_{1,9}$, of @{term:def:signature} $(1,9)$, of @def:enriques-lattice [@BHPV04, Lemma VIII.15.1(iii)].
:::

::: {.proof proves="prop:enriques-cohomology"}
The vanishing of $H^1(Z,\OO_Z)$ and $H^2(Z,\OO_Z)$ gives the indicated zeros by Hodge symmetry and makes $c_1$ bijective by the exponential sequence.
Connectedness and duality give the two outer @{term:def:polarized-integral-vhs/hodge-numbers}.
As $K_Z$ is @{term:def:torsion-module/torsion}, Noether's formula gives $e(Z)=12$, whence $b_2=h^{1,1}=10$.
The universal cover has @{term:def:degree-of-finite-morphism/degree} two and is simply connected by @prop:enriques-universal-cover.
Thus $H_1(Z;\ZZ)=\ZZ/2\ZZ$, giving the @{term:def:torsion-module/torsion} summand by universal coefficients.
On the @{term:def:free-module/free} quotient, [Poincaré]{.other-sense} duality gives unimodularity and the Hodge [index]{.other-sense} theorem gives @{term:def:signature} $(1,9)$.
Riemann--Roch makes every divisor square [even]{.other-sense} since $K_Z$ is numerically trivial.
The classification of @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattices} gives $U\oplus E_8$, in agreement with [@BHPV04, Lemma VIII.15.1(iii)].
:::

::: {.remark #rmk:enriques-even-lattice-not-spin title="An even free intersection lattice does not make an Enriques surface spin"}
The @{term:def:free-module/free} @{term:def:lattice/lattice} $H^2(Z,\ZZ)/\mathrm{tors}\cong U\oplus E_8$ is
@{term:def:even-lattice/even}, but $Z$ is not spin. For a complex surface,
$w_2(TZ)$ is the reduction of $c_1(TZ)=-c_1(K_Z)$ modulo $2$.
The @{term:def:canonical-bundle/canonical-class} is the nonzero element of the $\ZZ/2$ summand of
$H^2(Z,\ZZ)$ in @prop:enriques-cohomology, and its reduction remains
nonzero. Thus $w_2(TZ)\neq0$.
The @{term:def:signature} is $1-9=-8$, so Rokhlin's divisibility-by-$16$
theorem for @{term:def:closed-subset/closed} smooth spin four-manifolds does not apply.
:::

## Coble surfaces and their boundaries

::: {.definition #def:coble-surface title="Coble surface" defines="Coble surface; coble-surfaces|Coble surfaces"}

A @{term:def:coble-surface} is a @{term:def:smooth-projective-surface} $S$ that is rational and whose @{term:def:complete-linear-system/complete-linear-systems} satisfy $\abs{-K_S} = \varnothing$ and $\abs{-2K_S} \neq \varnothing$ [@DZ99, Introduction, opening paragraph; @DM20, Sec. 5.1; @DK25, Sec. 9.1].
:::

::: {#def:terminal-coble-surface .definition title="Terminal" defines="terminal Coble surface; terminal|terminal; terminal-coble-surfaces|terminal Coble surfaces; initial-terminal|Terminal"}

A @{term:def:coble-surface} is @{term:def:terminal-coble-surface/terminal} when it is not the @{term:def:codomain-of-a-map/image} of any birational but not biregular @{term:def:cells/morphism} from another @{term:def:coble-surface} (see [@DZ99, §1.1]).
:::

::: {.definition #def:terminal-coble-k3-type title="Terminal of K3 type" defines="terminal of K3 type; terminal-coble-surface-of-k3-type|terminal Coble surface of K3 type"}
A @{term:def:coble-surface} $S$ is @{term:def:terminal-coble-k3-type} when $\abs{-2K_S}$ contains a smooth divisor [@DM20, Sec. 5.1].
:::

::: {.lemma #lem:coble-boundary-unique title="Uniqueness of the bi-anticanonical divisor"}
If $S$ is @{term:def:terminal-coble-k3-type}, then $\abs{-2K_S}$ consists of a single divisor $C$ [@DM20, Sec. 5.1; @DZ99, Prop. 6.4(2)].
:::

::: {.proof proves="lem:coble-boundary-unique"}
Choose a smooth member $C$ by @def:terminal-coble-k3-type.
@{term:not:divisor-adjunction/initial-adjunction} gives the sequence
$$
0\longrightarrow\omega_S\longrightarrow\OO_S(-K_S)
\longrightarrow\omega_C\longrightarrow0.
$$
The middle sheaf has no sections and $H^1(S,\omega_S)=0$ by rationality and duality, so $H^0(C,\omega_C)=0$.
Each connected component $C_i$ is therefore a smooth curve of genus zero.
Disjointness and $C\sim-2K_S$ give $K_S\cdot C_i=-C_i^2/2$.
@{term:not:divisor-adjunction/initial-adjunction} on $C_i$ now gives $C_i^2=-4$.
Every member of the same system has negative intersection with each $C_i$, hence contains all of $C$.
The residual effective divisor is linearly trivial and must vanish.
:::

::: {.definition #def:coble-boundary-component title="Boundary component of a Coble surface" defines="Coble boundary component; boundary component of a Coble surface; boundary-components|boundary components; boundary-component|boundary component; Coble boundary components"}
For $S$ @{term:def:terminal-coble-k3-type}, a @{term:def:coble-boundary-component/boundary-component} is an @{term:def:irreducible-closed-subset/irreducible} component of the unique divisor $C$ of @lem:coble-boundary-unique.
:::

::: {.lemma #lem:coble-boundary-disjoint title="Disjointness of the boundary curves"}
Distinct @{term:def:coble-boundary-component/boundary-components} of a @{term:def:coble-surface} @{term:def:terminal-coble-k3-type} are disjoint.
:::

::: {.proof proves="lem:coble-boundary-disjoint"}
The divisor of @lem:coble-boundary-unique is smooth by @def:terminal-coble-k3-type. Its local rings are @{term:def:regular-scheme/regular} local rings, hence [domains]{.other-sense} [@stacks-00NP]. Thus no point lies on two @{term:def:irreducible-closed-subset/irreducible} components.
:::

::: {.lemma #lem:coble-boundary-rational title="Rationality of the boundary curves"}
Each @{term:def:coble-boundary-component/boundary-component} of a @{term:def:coble-surface} @{term:def:terminal-coble-k3-type} is a smooth rational curve [@DM20, Sec. 5.1; @DZ99, Prop. 6.4(2)].
:::

::: {.proof proves="lem:coble-boundary-rational"}
In the @{term:not:divisor-adjunction/adjunction} sequence of @lem:coble-boundary-unique the space $H^0(C,\omega_C)$ vanishes.
By @lem:coble-boundary-disjoint each smooth component is open and @{term:def:closed-subset/closed} in $C$.
Its [regular]{.other-sense} differentials therefore vanish too.
Over the @{term:def:algebraically-closed-field/algebraically-closed} ground field this smooth @{term:def:projective-variety/projective} curve of genus zero is rational.
:::

::: {.lemma #lem:coble-boundary-self-intersection title="Self-intersection of a boundary curve"}
Each @{term:def:coble-boundary-component/boundary-component} $C_i$ of a @{term:def:coble-surface} @{term:def:terminal-coble-k3-type} has self-intersection $C_i^2=-4$ [@DM20, Sec. 5.1; @DZ99, Prop. 6.4(2)].
:::

::: {.proof proves="lem:coble-boundary-self-intersection"}
By @lem:coble-boundary-disjoint and $C\sim-2K_S$ we have $C_i^2=C_i\cdot C=-2K_S\cdot C_i$.
By @lem:coble-boundary-rational the @{term:not:divisor-adjunction} reads $-2=C_i^2+K_S\cdot C_i=C_i^2/2$.
:::

## $ADE$ and $BC$ surfaces

::: {#not:surface-root-lattice-sign .notation title="Sign convention for root lattices" defines="negative definite root lattice; negative definite root lattices"}

The root @{term:def:lattice/lattices} $A_n$, $D_n$ and $E_n$ here are @{term:not:surface-root-lattice-sign/negative-definite-root-lattices}, with roots of square $-2$; see @def:root-lattice and @def:lattice-En.
:::

::: {.definition #def:priming title="Priming" defines="priming; primings; initial-priming|Priming"}

Let $(Y, C)$ be an $ADE$ surface, let $P_1, \dots, P_k$ be distinct points of $C$ that are @{term:def:regular-scheme/nonsingular} on $Y$ and on $C$, and choose ideals $I_i \simeq (y, x^2)$ supported at $P_i$ and transverse to $C$.
Let $Y'\to Y$ be the weighted blowup at $\prod_i I_i$, let $C'$ be the @{term:def:strict-transform} of $C$, and let $L_0 = -2(K_{Y'} + C')$.
Assume that $L_0$ is big, @{term:def:nef-cone/nef} and semiample.
The @{term:def:priming} of $(Y, C)$ is the pair obtained by composing the blowup with the contraction given by $\abs{N L_0}$ for $N\gg 0$, with boundary the @{term:def:strict-transform} of $C$ [@AT17, Def. 3.13].
:::

::: {.definition #def:ade-surface title="ADE surface" defines="$ADE$ surface"}

An @{term:def:ade-surface} is a normal surface $(Y, C)$ with reduced boundary $C$ given by one of the explicit constructions of [@AT17, Sec. 3, Def. 3.1].

1. The $ADE$ surfaces of pure shape are toric. They are defined by the polytopes of [@AT17, Sec. 3A, Def. 3.5, Table 1].
2. The $ADE$ surfaces of primed shape are obtained from surfaces of pure shape by @{term:def:priming} (@def:priming; [@AT17, Sec. 3C, Def. 3.15]).

Each $ADE$ surface $(Y,C)$ is a @term:def:log-del-pezzo-pair-index-two: the pair is log @{term:def:mmp-singularities/canonical}, and $-2(K_Y+C)$ is Cartier and @{term:def:ample-line-bundle} (see [@AT17, Def. 3.1]).
The $ADE$ surfaces are of type III in the sense of [@AT17, Lem. 2.5], so the pair $(Y, C)$ is not klt [@AT17, Def. 3.1, Lem. 2.5].
The construction associates to each $ADE$ surface a shape: a decorated $ADE$ Dynkin diagram, and the $ADE$ root @{term:def:lattice/lattice} obtained by deleting the decorations [@AT17, Sec. 3].
:::

::: {.definition #def:folding-bc title="Folding" defines="folding; foldings|foldings; initial-folding|Folding"}

A @{term:def:folding-bc} passes from a simply-laced $ADE$ diagram to a non-simply-laced $BC$ diagram by taking the quotient by a diagram automorphism $\tau$ [@AT17; @AET23].
:::

## The base surface $\PP^1\times\PP^1$

::: {.definition #def:p1xp1 title="The base surface" defines="$Y$; ell-1|$\ell_1$; ell-2|$\ell_2$"}

Let @{term:def:p1xp1} be $\PP^1\times\PP^1$ over $\CC$.
The Picard @{term:def:group/group} $\Pic(Y)\cong\ZZ^2$ is freely generated by the @{term:def:pullback-of-divisor/pullbacks} of hyperplanes $\ell_1, \ell_2$ from the two factors.
The @{term:def:intersection-number-divisor-curve/intersection-numbers} are
$$
\ell_1^2 = \ell_2^2 = 0,
\qquad
\ell_1\cdot\ell_2 = 1
,
$$
yielding the @{term:def:lattice/lattice} isometry
$$
(\Pic(Y), \cdot) \iso
\qty{ \ZZ^2,\ \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} }
= U
.
$$
The @{term:def:canonical-bundle/canonical-divisor} is $K_Y = -2\ell_1 - 2\ell_2$, of self-intersection
$$
K_Y^2 = (-2\ell_1 - 2\ell_2)^2 = 8\,(\ell_1\cdot\ell_2) = 8
,
$$
so that $Y$ is a @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} of @{term:def:degree-of-del-pezzo-surface/degree} $8$ (@def:degree-of-del-pezzo-surface).
:::
