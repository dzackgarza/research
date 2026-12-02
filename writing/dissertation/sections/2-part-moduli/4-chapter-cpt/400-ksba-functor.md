### KSBA compactifications {#setion-5-3}

Throughout this section the ground field is $\CC$. A KSBA compactification concerns a specified **family functor of stable pairs** and the closure of a specified interior in its moduli stack. Its coarse space, the stack, and the normalization of either are distinct constructions. The family definition includes conditions on divisors and relative canonical powers; flatness with stable geometric fibres alone is insufficient [@Kol23a, §§8.1--8.2].

#### Singularities

::: {.definition #def:sing-s2 title="Serre's condition $S_2$"}
A Noetherian scheme $X$ is $S_2$ if $\operatorname{depth}\OO_{X,x}\ge\min(2,\dim\OO_{X,x})$ at every point $x$.
:::

::: {.definition #def:sing-deminormal title="Demi-normality"}
A variety is demi-normal if it is $S_2$ and has only ordinary double crossings in codimension one. We use reduced, pure-dimensional varieties. In the present characteristic-zero setting this is the convention of [@Kol23a, §11.3].
:::

::: {.definition #def:sing-snc title="Simple normal crossings"}
A divisor on a smooth variety has simple normal crossings if its components are smooth and, étale locally, its reduced equation is $x_1\cdots x_r=0$ in regular parameters. Ordinary normal crossings allow branches of one global component to meet; this distinction matters for dual complexes.
:::

::: {.definition #def:sing-gor-qgor title="Gorenstein and $\QQ$-Gorenstein"}
A scheme with dualizing sheaf is Gorenstein if it is Cohen--Macaulay and its dualizing sheaf is invertible. For a normal or demi-normal variety, $K_X$ is $\QQ$-Cartier if some reflexive power $\omega_X^{[m]}$ is invertible. Here the brackets mean the rank-one reflexive, or $S_2$, extension from the codimension-one locus; ordinary tensor powers need not have this property.
:::

::: {.definition #def:pairs-ade title="Du Val singularities"}
Over $\CC$ the Du Val surface singularities have analytic equations
$$
\begin{array}{ll}
A_n:&x^2+y^2+z^{n+1}=0,\\
D_n:&x^2+y^{n-1}+yz^2=0,\\
E_6:&x^2+y^3+z^4=0,\\
E_7:&x^2+y^3+yz^3=0,\\
E_8:&x^2+y^3+z^5=0.
\end{array}
$$
Their minimal resolutions are crepant and their exceptional intersection matrices are the negative ADE Cartan matrices; see [@KM98, §4.1]. These assertions do not extend to arbitrary quotient surface singularities.
:::

::: {.definition #def:sing-normalization title="Normalization"}
For a reduced variety $X$, its normalization $\nu:X^\nu\to X$ is obtained by integral closure in the product of the function fields of its irreducible components. It is finite. A dominant morphism from a normal variety factors uniquely through the appropriate component of $X^\nu$; a morphism whose image lies entirely in the nonnormal locus need not have such a unique lift.
:::

::: {.definition #def:the-conductor-subscheme-and-double-locus title="Conductor and double locus"}
The conductor is $\mathfrak c=\operatorname{Ann}_{\OO_X}(\nu_*\OO_{X^\nu}/\OO_X)$, viewed as an ideal on both $X$ and $X^\nu$. For a demi-normal variety its codimension-one inverse image defines the conductor divisor $D^\nu$. The conductor records the nonnormal locus and its gluing; it need not be a disjoint union of smooth curves, and normalization is not a resolution of the remaining normal singularities.
:::

::: {.theorem #thm:zariski-s-main-theorem-recognition-theorem-for-normalizations title="Finite normalization criterion"}
If $X$ is a reduced complex variety and $f:Y\to X$ is finite and birational with $Y$ normal, then $f$ is its normalization.
:::

::: {.proof}
On each affine open let $A\subseteq B\subseteq Q(A)$ be the corresponding finite extension in the total quotient ring. Every element of $B$ is integral over $A$. Conversely any element of $Q(A)$ integral over $A$ is integral over $B$, so belongs to $B$ because $B$ is integrally closed. Thus $B$ is the integral closure of $A$. No independent universality of a family over $X$ follows from this ring argument.
:::

::: {.definition #def:pairs-logpair title="Log pair"}
A log pair $(X,\Delta)$ consists of a normal variety and an effective rational Weil divisor such that $K_X+\Delta$ is $\QQ$-Cartier. Boundary coefficients will lie in $[0,1]$.
:::

::: {.definition #def:pairs-lc title="Log canonical pair"}
For a log resolution $g:Y\to X$, write $K_Y-g^*(K_X+\Delta)=\sum_Ea(E,X,\Delta)E$, including strict transforms of boundary components in the sum. The pair is log canonical if every divisorial valuation has discrepancy at least $-1$, and klt if all have discrepancy greater than $-1$. A log canonical centre is the image of a divisor of discrepancy $-1$. For canonical and terminal singularities with empty boundary, the respective conditions $a\ge0$ and $a>0$ are imposed on exceptional divisors. We do not infer $\QQ$-factoriality or arbitrary-dimensional abundance from these inequalities [@KM98, §2.3].
:::

::: {.definition #def:pairs-dlt title="Divisorial log terminal pair"}
A boundary pair $(X,\Delta)$ is dlt if it admits a log resolution for which every exceptional divisor has discrepancy greater than $-1$ [@KM98, Def. 2.37]. The coefficient-one part is allowed; its strata on the simple-normal-crossing locus describe the log canonical centres.
:::

::: {.definition #def:pairs-slc title="Semi-log-canonical pair"}
Let $X$ be demi-normal and let $\Delta$ be an effective rational divisor containing no component of the double locus. The pair is slc if $K_X+\Delta$ is $\QQ$-Cartier and $(X^\nu,D^\nu+\Delta^\nu)$ is log canonical, where $\Delta^\nu$ is the strict transform and $D^\nu$ the conductor divisor. This is the normalization criterion of [@Kol23a, §11.3]; an unspecified Weil divisor does not have an automatic Cartier pullback to the normalization.
:::

#### Polarizations and degeneration models

::: {.definition #def:pairs-qp-minimalres title="Quasipolarized resolution and deformation type"}
For a projective surface $X$ with Du Val singularities and an ample Cartier class $L$, its quasipolarized minimal resolution is $(\widetilde X,g^*L)$. The pullback is big and nef, and contracts exactly the exceptional curves. A deformation type means membership in a connected family with the indicated divisor and incidence data; it is not the isomorphism class of one resolved surface. For general quotient singularities the minimal resolution need not be crepant.
:::

::: {.definition #def:div-big-nef title="Big and nef"}
A rational Cartier divisor $L$ on a projective variety is nef if $L\cdot C\ge0$ for every curve, and big if $\limsup_m h^0(X,mL)/(m^{\dim X}/(\dim X)!)>0$, with $m$ divisible enough that $mL$ is integral.
:::

::: {.definition #def:div-polarization title="Polarization and quasipolarization"}
A polarization is an ample Cartier class; a quasipolarization is big and nef. Primitivity means indivisibility in the specified Picard or numerical lattice, which must be stated. An effective polarizing divisor is additional data to its class. Nefness does not imply smoothness, primitivity does not eliminate automorphisms, and ampleness of a class alone does not compactify its moduli functor.
:::

::: {.definition #def:hdm-nefmodel title="Nef model"}
Let $(C,0)$ be a pointed smooth curve, let $C^*=C\setminus\{0\}$, and let $f^*:\mathcal X^*\to C^*$ be a flat proper family of pure-dimensional varieties, equipped with a relatively nef and big line bundle $\mathcal L^*$. A nef model is a flat proper extension $f:\mathcal X\to C$, an identification $\mathcal X|_{C^*}\simeq\mathcal X^*$, and a line bundle $\mathcal L$ extending $\mathcal L^*$ such that $\mathcal L$ is relatively nef and big.

Here relative nefness means nonnegative degree on every complete curve contracted by $f$. Relative bigness means bigness on the geometric generic fibre, on each irreducible component if that fibre is reducible. It does not require bigness on every component of the special fibre: components may be contracted by a subsequent ample model. The same definition applies over an analytic disk in the proper analytic category. Semistability, the dlt condition, and the Kulikov condition are additional requirements on a model, not restrictions on the varieties to which this definition applies.
:::

::: {.definition #def:hdm-divmodel title="Divisor model relative to central strata"}
Let $f^*:\mathcal X^*\to C^*$ be as above and let $\mathcal R^*$ be an effective relative Cartier divisor. A divisor model consists of a flat proper extension $f:\mathcal X\to C$, an effective relative Cartier divisor $\mathcal R$ restricting to $\mathcal R^*$, and a specified collection $\mathscr S_0$ of strata of the central fibre, such that $\mathcal R$ is relatively nef and
$$
S\not\subseteq\operatorname{Supp}(\mathcal R_0)
\qquad\text{for every }S\in\mathscr S_0.
$$
If the input is a divisor in a relatively big and nef line bundle, one also requires $\mathcal O_{\mathcal X}(\mathcal R)$ to define a nef model of that line bundle. Bigness is otherwise an additional hypothesis, not part of the divisor-only definition.

For a normal-crossing central fibre, $\mathscr S_0$ consists of its components and the connected intersection strata of its local branches; the strata of the normalization are used when there are self-identifications. For a specified dlt pair $(\mathcal X,\mathcal X_0+\Delta)$, use the log canonical strata contained in $\mathcal X_0$. For another singularity class, $\mathscr S_0$ must be specified before the condition is used. Avoiding a stratum means not containing it, rather than being disjoint from every positive-dimensional stratum.

An effective $\QQ$-Cartier input is treated by specifying a positive integral multiple that is a relative effective Cartier divisor and imposing the same extension, nefness and support conditions on that multiple. The Cartier index and the permitted changes of multiple are then part of the model problem.
:::

These are definitions of extension data in arbitrary dimension. The line bundle, the effective divisor, and the chosen central strata are retained separately. In the K3 case, requiring the extension to be Kulikov gives the nef and divisor models of [@AE23, Definitions 3.10--3.11].

::: {.proposition #prop:hdm-exuniq-prop title="K3 specialization: divisor models and stable contraction"}
Let $(\mathcal X^*,\mathcal L^*)\to C^*$ be a family of smooth quasipolarized K3 surfaces and let $\mathcal R^*\in|\mathcal L^*|$ be an effective relative Cartier divisor with no vertical components. After finite base change, there is a Kulikov extension on which $\mathcal L^*$ extends to a relatively nef line bundle and $\mathcal R^*$ extends to an effective divisor containing no central stratum. The stable contraction is
$$
\overline{\mathcal X}
=\operatorname{Proj}_C\bigoplus_{m\ge0}
f_*\mathcal O_{\mathcal X}(m\mathcal R),
$$
with its image divisor $\overline{\mathcal R}$, and gives a family of stable pairs $(\overline{\mathcal X},\varepsilon\overline{\mathcal R})$ for sufficiently small positive $\varepsilon$. It is independent of the divisor model, up to the unique isomorphism extending a fixed generic isomorphism. If $\mathcal L^*$ is ample, it extends the original stable-pair family; for a quasipolarization it extends its stable contraction over $C^*$.

This is the nef/divisor-model existence and canonical-model statement of [@AE23, §3B, Definitions 3.10--3.12 and the following existence discussion; @AET23, §3]. A family of K3 surfaces with Du Val singularities is handled by simultaneous resolution after finite base change, as explained there. The section algebra is the final contraction of the divisor model; determining the components and gluing still uses the integral-affine and dlt geometry.
:::

No existence or stable-contraction theorem in arbitrary dimension is included in the two definitions. Even a constant divisor model need not be KSBA stable: for $(\mathcal X,\mathcal R)=(\mathbf P^1\times C,\{p\}\times C)$, the divisor is relatively ample and contains no central component, but
$$
\deg(K_{\mathbf P^1}+\varepsilon p)=-2+\varepsilon<0
\qquad(0<\varepsilon\le1).
$$
Thus positivity of $\mathcal R$ cannot replace positivity of the log canonical divisor.

::: {.question #qst:general-nef-divisor-models title="General existence and comparison of nef, divisor and stable models"}
Research: [research#886](https://github.com/dzackgarza/research/issues/886).

For flat proper punctured-curve families in arbitrary dimension, determine the hypotheses under which the prescribed line bundle or effective divisor admits a nef or divisor model after finite base change, with the requested semistable or dlt central-stratum structure. Determine the necessary birational modifications, Cartier indices, and extension data, and characterize the obstructions when such a model does not exist.

For families whose generic pairs are KSBA stable, stable reduction is already supplied by @thm:moduli-properness. The comparison problem is to prove when the relative line-bundle or divisor section algebra is finitely generated and its relative Proj equals that KSBA stable model. In general the relevant stable-model algebra is the relative log canonical algebra, using sufficiently divisible powers of $K_{\mathcal X/C}+\varepsilon\mathcal R$; identify the hypotheses under which it gives the same contraction as powers of $\mathcal R$. Prove independence of the intermediate models and compatibility with base change on the specified family functors. The target includes Calabi--Yau threefolds and higher-dimensional varieties, and is part of the full boundary-classification problem in @qst:higher-dimensional-ksba-boundaries.
:::

::: {.definition #def:hdm-halfdivisor title="Enriques half-divisor model"}
Take a K3 divisor model with a **regular** Enriques involution preserving $\mathcal R$. Its quotient $(\mathcal Z,\mathcal R_Z)=(\mathcal X,\mathcal R)/\iota_{\En}$ is a half-divisor model in the sense of [@AEGS25, Def. 4.7]. The involution is free on the general smooth K3 fibre but can have fixed points on the special fibre. The term does not mean $\iota_{\En}^*\mathcal R=-\mathcal R$, nor does it assert that every divisor on a smooth Enriques surface is half-Cartier.
:::

An effective nonzero divisor cannot be anti-invariant as a divisor: pullback preserves effectivity, whereas its negative has negative coefficients. On a smooth Enriques surface every Weil divisor is Cartier, since its local rings are regular. For the ramification divisor in the degree-two construction, $R=\psi^*R_Z$ and $\OO_Z(R_Z)=L_Z^{\otimes2}$ [@AEGS25, §2.1]. In a degeneration, quotient singularities and Cartier indices must instead be checked on the actual model. Proposition 4.8 and Corollary 4.9 of that paper prove the slc, positivity and stable-contraction assertions for its constructed half-divisor models. Remark 4.11 requires the appropriate ADE contractions for special degenerations where the involution is initially only birational. The Coble specialization must establish that additional geometry in its own family.

#### Stable families, stacks, and coarse spaces

::: {.definition #def:ksba-stable-pair title="KSBA stable pair"}
A marked rational pair $(X,\Delta=\sum_i a_iD_i)$ is stable if it is projective, slc, and $K_X+\Delta$ is ample. The effective integral divisors $D_i$ are retained as the boundary marking and do not contain the double locus; coefficients satisfy $0<a_i\le1$ and the resulting prime coefficients satisfy the slc condition. Finiteness of its automorphism group is a theorem for stable pairs, not a consequence of ampleness for an arbitrary reduced variety [@Kol23a, §§8.1--8.2]. Coefficient one is permitted.
:::

::: {.definition #def:moduli-functor title="The groupoid of KSBA families"}
Fix dimension $d$, a rational coefficient vector $\vec a$, and volume $v$. We use exactly the marked KSBA families of [@Kol23a, Definition 8.4 and (8.7)]. Thus $f:\mathcal X\to S$ is flat of finite type and pure relative dimension, each $D_i$ is a **K-flat relative Mumford integral divisor** as defined in [@Kol23a, Definition 7.1], the geometric fibres are slc, and the relative log canonical divisor is ample with $f$ proper. For every integer $m$ divisible by the coefficient denominator and every sum $B$ of marked coefficient-one divisors, the sheaf
$$\omega_{\mathcal X/S}^{[m]}(m\Delta-B)$$
is a flat family of divisorial sheaves in the sense of [@Kol23a, Definition 3.25], in particular with the specified divisorial pullback under arbitrary base change. These conditions, including infinitesimal base changes, are part of the family definition. They are not replaced by checking geometric fibres.

The fibre over $S$ of $\mathscr M^{\mathrm{KSBA}}_{d,\vec a,v}$ is the **groupoid** of these families and their $S$-isomorphisms preserving every marked divisor. Its set of isomorphism classes is a separate presheaf; calling that set-valued presheaf a Deligne--Mumford stack would discard inertia.
:::

::: {.definition #def:moduli-dmstack title="Moduli stack and coarse space"}
Write $\mathscr M^{\mathrm{KSBA}}_{d,\vec a,v}$ for this stack and $M^{\mathrm{KSBA}}_{d,\vec a,v}$ for its coarse moduli space. A tautological family belongs to the stack. A family on the coarse space requires a separate descent theorem, including the action of stabilizers on the fibres.
:::

::: {.theorem #thm:moduli-properness title="KSBA compactness for the specified family functor"}
In characteristic zero the fixed-data stack above is proper and Deligne--Mumford, and its coarse space is projective [@Kol23a, Thm. 8.1 and Thm. 8.9]. Over a punctured trait stable reduction may require a finite extension of the trait. After that extension a stable model exists, and a specified isomorphism of generic fibres extends uniquely. The closure of a chosen interior is its compactification; the entire ambient stack need not be the closure of smooth objects, and neither it nor that closure is automatically normal.
:::

#### The exact $K$-trivial pair functor in arbitrary dimension

For a $\QQ$-Cartier canonical divisor, distinguish the conditions
$$
\omega_X\simeq\mathcal O_X,\qquad K_X\sim_{\QQ}0,\qquad K_X\equiv0.
$$
The first requires an invertible, trivial dualizing sheaf. The second means that a positive Cartier multiple of $K_X$ is linearly trivial; the third means that its intersection with every complete curve is zero. A complex Enriques surface has a nontrivial two-torsion canonical bundle, so belongs to the latter two classes and not the first. Changing among these conditions changes the stated moduli problem unless an applicable comparison theorem is supplied. An additional trivialization of $\omega_X$ would also change the objects and their automorphisms.

Numerical triviality makes $K_X+\varepsilon R$ ample when $R$ is ample, but slc singularities remain a separate condition. Coefficient one is allowed: a smooth K3 surface and a smooth ample divisor $R$ give a log smooth stable pair $(X,R)$.

::: {.definition #def:stable-k-trivial-pair title="Stable exact $K$-trivial pair"}
Fix a dimension $d\ge1$, an integer $e>0$, and a rational coefficient $0<\varepsilon\le1$. A stable exact $K$-trivial pair of type $(d,e,\varepsilon)$ is a pair $(X,\varepsilon R)$ such that:

- $X$ is a projective, connected, reduced Gorenstein variety of pure dimension $d$ with $\omega_X\simeq\mathcal O_X$;
- $R$ is an effective ample Cartier divisor with top self-intersection $R^d=e$;
- $(X,\varepsilon R)$ is semi-log-canonical.

The divisor $R$, including its scheme structure and multiplicities, is part of the pair. The integer $e$ specifies its degree, not a primitive Picard or numerical class. Since $K_X+\varepsilon R\sim_{\QQ}\varepsilon R$ is ample, these conditions define a KSBA stable pair in the sense of @def:ksba-stable-pair; finiteness of its automorphism group follows from that theory. For $d=2$ this is the connected surface functor of [@AE23, Definition 6.4]. The definition itself has no surface restriction.
:::

::: {.definition #def:ktriv-moduli-functor title="Families of exact $K$-trivial pairs"}
For a locally Noetherian $\CC$-scheme $S$, an object of $\mathscr K^{\mathrm{ex}}_{d,e,\varepsilon}(S)$ consists of a flat projective Gorenstein morphism $f:\mathcal X\to S$ of pure relative dimension $d$, and a relative effective Cartier divisor $\mathcal R$ that is relatively ample, such that:

- every geometric fibre is a stable exact $K$-trivial pair of type $(d,e,\varepsilon)$;
- $\omega_{\mathcal X/S}$ is trivial locally on the base: there is an open cover $S=\bigcup S_i$ with $\omega_{\mathcal X/S}|_{\mathcal X_{S_i}}\simeq\mathcal O_{\mathcal X_{S_i}}$.

No trivialization is chosen as part of an object. Morphisms are $S$-isomorphisms preserving $\mathcal R$, and pullback gives a category fibred in groupoids. In the Gorenstein setting $\omega_{\mathcal X/S}$ is invertible and commutes with base change; the relative Cartier divisor also pulls back to a relative Cartier divisor. Consequently the divisible log canonical powers in @def:moduli-functor are line bundles with the required base-change property. These relative requirements apply to nonreduced bases as well; they are additional to the conditions on geometric fibres. In dimension two they recover [@AE23, Definition 6.5].

Forgetting the exact-triviality condition gives a morphism to the KSBA family stack with one marked divisor, coefficient $\varepsilon$, dimension $d$, and volume $v=\varepsilon^d e$. The functors with only $\QQ$-linear or numerical triviality must specify their own relative canonical/index conditions; they are not denoted by $\mathscr K^{\mathrm{ex}}_{d,e,\varepsilon}$.
:::

::: {.lemma #lem:ktriv-eps-independence title="The cited small-coefficient theorem for surfaces"}
For $d=2$ and fixed $e$ there is $\varepsilon_0(e)>0$ such that the surface functors above agree for $0<\varepsilon\le\varepsilon_0(e)$ [@AE23, Definitions 6.4--6.6 and the intervening small-coefficient statement]. Their moduli stack is Deligne--Mumford [@AE23, Proposition 6.7]. These citations concern surfaces.
:::

Higher-dimensional threshold and boundedness results are available separately. Apply [@Bir20, Theorem 1.7] with boundary zero and $N=R$. For the pairs in @def:stable-k-trivial-pair, the restriction of $R$ to each irreducible component is ample, and its degree is positive and at most the total degree $e$. The theorem therefore supplies a uniform positive coefficient depending on $(d,e)$ whenever $(X,uR)$ is slc for some $u>0$. Corollary 1.8 gives boundedness of the corresponding supports under its fixed-volume hypotheses. These are inputs to the higher-dimensional problem. The moduli discussion of that version of @Bir20, pp. 6--7, explicitly leaves the precise projective-moduli statement and proof to subsequent work; it is not a proof that the exact Gorenstein family locus defined here is closed or proper.

For polarized K3 surfaces, write $L^2=2h$ with $L$ primitive and $R\in|NL|$, so $e=2hN^2$. The compactification in [@AE23, Definitions 6.8--6.11] is the closure of this specified locus; its projectivity is Theorem 6.13 there. A canonical choice of $R$ gives a different locus from allowing all divisors in $|NL|$. This K3 theorem is kept separate from the arbitrary-dimensional definition and from the question whether a stable closure preserves its exact canonical and Gorenstein conditions. The Enriques functor and its ramification divisor are defined separately in @def:fent and @def:cpt-fent.

#### Combinatorial types and the semitoroidal theorem

::: {.definition #def:dual-complex-of-a-stable-degeneration title="Dual complex and conductor incidence"}
For a simple-normal-crossing degeneration the dual complex has a vertex for each component and a cell for each connected intersection stratum, with face maps induced by containment. In the normal-crossing case the resulting object may have self-identifications or multiple cells with the same vertices. For a dlt model use its log canonical strata. An arbitrary slc stable surface is instead described by its normalization, conductor and gluing data; a simplicial complex of distinct component intersections alone need not recover these data.
:::

::: {.definition #def:boundary-stratum title="Boundary and slc combinatorial type"}
The boundary is the complement of the **specified interior** in its stable-pair closure; the ADE interior need not be the smooth locus. For stable K3 pairs the slc combinatorial type is the deformation type of the polarized component resolutions with their conductor divisors, together with the incidence of singular strata [@AE23, Def. 8.12]. Fixing it defines the slc strata used below. This type is weaker than the isomorphism class of a stable pair.
:::

::: {.remark #rmk:boundary-organization-remark title="What the monodromy invariant controls"}
For a fixed lattice-polarized K3 problem and a fixed recognizable divisor, monodromy determines the slc **combinatorial type** as follows. It does not identify every pair in the corresponding stratum, nor automatically give the geometric boundary Torelli statement needed for Coble surfaces.
:::

::: {.theorem #boundary-monodromy-dependence title="Monodromy and slc type"}
For a recognizable polarizing divisor, the slc combinatorial type of the stable K3 limit depends only on the projective monodromy invariant $[\lambda]$ [@AE23, Cor. 8.13]. The invariant is taken in the actual cusp lattice for the fixed period problem; integral scalings correspond to the prescribed finite base changes.
:::

::: {.proposition #normalization-semitoroidal title="Normalization and constancy regions"}
For the same recognizable divisor $R$, a unique semifan $\mathfrak F_R$ gives a semitoroidal compactification whose map to the KSBA coarse closure is its normalization [@AE23, Thm. 9.1]. It sends semitoroidal strata to slc strata (Corollary 9.2). The maximal cones of the semifan are exactly the maximal convex cones whose integral interior monodromy invariants have constant slc type (Theorem 9.3). The stratum function can fail to be injective when normalization separates branches.
:::

The geometric route in this dissertation uses integral-affine surfaces, their Kulikov or dlt realizations, the nef ramification divisor, and the contraction to the stable pair. The section algebra in @prop:hdm-exuniq-prop is the final contraction in that route. To apply the semitoroidal theorem to a different Coble functor one must establish its recognizable divisor, actual monodromy group, stable components and gluing, and the comparison with the K3 or Enriques construction. The existing comparison questions retain those obligations.

#### Higher-dimensional boundary and comparison problems

The three directions below extend the geometric programme beyond the K3 and Enriques cases. Their inputs are specified families and moduli functors, so a comparison must identify the underlying varieties, boundary divisors, polarizations and relative canonical conditions before identifying compactifications. General KSBA properness is the established input in @thm:moduli-properness; the additional task is to construct and classify the actual stable limits and the maps relating them.

::: {.question #qst:higher-dimensional-ksba-boundaries title="Explicit boundaries for Calabi--Yau threefolds and higher-dimensional Fanos"}
Research: [research#886](https://github.com/dzackgarza/research/issues/886).

For polarized Calabi--Yau threefolds and higher-dimensional Fano varieties, develop explicit boundary classifications of the corresponding stable-pair compactifications as the fixed numerical and deformation data vary. Specify the interior family functor, the exact or torsion canonical condition in the Calabi--Yau case, and the added boundary and coefficient range that make $K_X+\Delta$ ample in the Fano case. If a Calabi--Yau threefold component is required to satisfy $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, retain this as an additional interior condition rather than folding it into the general $K$-trivial definition.

Use @qst:general-nef-divisor-models to determine the models realizing stable reduction. Classify the normalized components, their singularities and polarizations, conductor and gluing data, smoothing conditions, boundary strata and incidence relations. Prove which listed objects occur as limits of the stated interior, and establish completeness of the classification for the declared moduli classes. Determine when a stable closure preserves the Gorenstein and exact-triviality conditions of $\mathscr K^{\mathrm{ex}}_{d,e,\varepsilon}$ and when a larger indexed or $\QQ$-Gorenstein functor is required. Apply the established boundedness and threshold results with their hypotheses, including [@Bir20, Theorem 1.7 and Corollary 1.8]. The target is a theory and classifications for these higher-dimensional classes, not the treatment of a single degeneration.
:::

::: {.question #qst:higher-dimensional-period-compactifications title="Higher-dimensional period compactifications and stable models"}
Research: [research#887](https://github.com/dzackgarza/research/issues/887).

For the polarized higher-dimensional families in the preceding question, determine the variation of Hodge structure, period map, its actual monodromy group, and its fibres. Construct suitable compactifications of the period image and compare them with the stable-pair closures by defined maps. At the boundary, determine which limiting mixed Hodge structures, nilpotent cones and integral monodromy data are realized, what geometric components and gluing they recover, and what additional data are needed when periods do not distinguish stable models.

Prove the extension and descent properties of the comparison maps, identify their fibres and exceptional loci, and distinguish a stack comparison, a coarse-space comparison, and a normalization. Toroidal or semitoroidal models must be justified for the actual period target; a general Calabi--Yau period image is not assumed to have the locally symmetric form used in the K3 theorem. Use [@AE23, §§8--9] for the proved surface comparison and [@Oda22, §§1 and 3] for the relevant locally symmetric/log-minimal-model framework, then determine the hypotheses and constructions needed in higher dimensions. The problem includes Calabi--Yau threefolds and the higher-dimensional Fano classes with relevant Hodge-theoretic period maps, rather than only another surface example.
:::

::: {.question #qst:ksba-k-stability-comparison title="KSBA, $K$-stability and effective higher-dimensional compactifications"}
Research: [research#888](https://github.com/dzackgarza/research/issues/888).

For higher-dimensional Fano and Calabi--Yau moduli problems, determine the precise relation between the KSBA family functor, the relevant $K$-semistable and $K$-polystable functors, and their compactifications. Specify the polarization, boundary coefficients, allowed test configurations and equivalence relation in each problem. Construct the comparison or wall-crossing morphisms, with their domains, fibres, stabilizers and boundary effects, and determine the conditions under which they exist.

One comparison setting starts from a boundary-polarized Calabi--Yau pair $(X,\Delta)$, meaning an slc pair with $\Delta$ ample and $K_X+\Delta\sim_{\QQ}0$, and studies the coefficient variations $(X,(1-\delta)\Delta)$ and $(X,(1+\delta)\Delta)$. The Calabi--Yau wall in this construction concerns the pair $K_X+\Delta$, whereas @def:stable-k-trivial-pair concerns $K_X$ itself. Establish which coefficient ranges and singularities put these variations in the intended $K$-moduli and KSBA functors.

Develop effective criteria and algorithms for stability, the necessary birational modifications, boundary models and wall crossing, together with proofs of termination and completeness for their stated classes. Identify when dual complexes, polyhedral data or other finite combinatorial descriptions determine the result. The existing general valuative results for boundary-polarized Calabi--Yau pairs [@ABB+23, Theorem 1.1] and the projective wall-crossing construction for degenerations of plane-curve pairs [@ABB+23, Theorem 1.3] have different scopes; determine the additional boundedness, moduli and geometric inputs for the higher-dimensional targets. The goal includes the full comparison and effective construction, not merely a common terminology or isolated stability examples.
:::
