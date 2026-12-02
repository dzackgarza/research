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

::: {.definition #def:hdm-nefmodel title="Nef model of a K3 degeneration"}
For a quasipolarized K3 family $(\mathcal X^*,\mathcal L^*)\to C^*$, a nef model is a Kulikov extension $\mathcal X\to C$ equipped with a relatively nef extension $\mathcal L$ of $\mathcal L^*$ [@AE23, Def. 3.10]. The polarization is relatively big because its square on the general fibre is positive.
:::

::: {.definition #def:hdm-divmodel title="Divisor model"}
Suppose additionally that $R^*$ is the divisor of a section of $\mathcal L^*$, with no vertical components. A divisor model is a nef model carrying an effective Cartier extension $\mathcal R\in|\mathcal L|$ such that $\mathcal R_0$ contains no stratum of the normal-crossing central fibre [@AE23, Def. 3.11]. This is a K3 degeneration construction, not a definition of an arbitrary stable pair.
:::

::: {.proposition #prop:hdm-exuniq-prop title="Stable model of a K3 divisor model"}
After finite base change, the polarized K3 degeneration with divisor in the preceding definition admits a divisor model. Its stable model is
$$\overline{\mathcal X}=\operatorname{Proj}_C\bigoplus_{m\ge0}f_*\OO_{\mathcal X}(m\mathcal R),$$
with the image divisor, and gives the unique KSBA limit for sufficiently small positive coefficient. This is [@AET23, Thm. 3.12] and [@AE23, Def. 3.12 and the discussion following it]. The relative section algebra is the contraction of the constructed divisor model; its existence does not replace the integral-affine and dlt construction needed to determine its components and gluing.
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

#### The exact $K$-trivial surface functor

Distinguish $\omega_X\simeq\OO_X$, $K_X\sim_\QQ0$, and $K_X\equiv0$. A complex Enriques surface has nontrivial two-torsion canonical bundle and so does not satisfy the first condition. Numerical triviality makes $K_X+\varepsilon R$ ample when $R$ is ample, but does not by itself imply that $(X,\varepsilon R)$ is slc. Coefficient one is not intrinsically unstable: a smooth K3 surface with a smooth ample divisor $R$ gives a log smooth pair $(X,R)$ with ample $K_X+R$.

::: {.definition #def:stable-k-trivial-pair title="Stable $K$-trivial surface pair"}
For fixed $e>0$ and rational $0<\varepsilon\le1$, use [@AE23, Def. 6.4]: $X$ is a projective Gorenstein surface with $\omega_X\simeq\OO_X$, $R$ is an effective ample Cartier divisor with $R^2=e$, and $(X,\varepsilon R)$ is slc.
:::

::: {.definition #def:ktriv-moduli-functor title="Families of exact $K$-trivial pairs"}
A family is a flat projective morphism $f:(\mathcal X,\varepsilon\mathcal R)\to S$ with $\omega_{\mathcal X/S}\simeq\OO_{\mathcal X}$ locally on the base, a relative effective Cartier divisor $\mathcal R$, and fibres as in the preceding definition. Morphisms are $S$-isomorphisms preserving the divisor; no choice of trivialization of the relative canonical bundle is added. This is [@AE23, Def. 6.5], not merely a fibrewise definition. The Gorenstein and relative Cartier hypotheses make the relevant powers invertible and compatible with base change.
:::

::: {.lemma #lem:ktriv-eps-independence title="Small coefficient for this precise surface functor"}
For fixed $e$ there is $\varepsilon_0(e)>0$ for which these functors agree for $0<\varepsilon\le\varepsilon_0$ [@AET23, Lem. 3.6; @AE23, Def. 6.6]. The resulting stack is Deligne--Mumford [@AE23, Prop. 6.7].
:::

For a polarized K3 surface and $R\in|NL|$, with $L$ primitive of square $2d$, the degree is $e=2dN^2$. The relevant compactification is the closure of this specified locus, as in [@AE23, Definitions 6.8--6.11]; its projectivity is Theorem 6.13 there. A canonical choice of $R$ gives a different locus from allowing every divisor in $|NL|$. We do not deduce that the condition $\omega_X\simeq\OO_X$ alone cuts out a proper closed substack of every stable-pair moduli problem. The Enriques functor and its ramification divisor are defined separately in @def:fent and @def:cpt-fent.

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
