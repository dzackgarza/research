# KSBA stable limits {#sec-ksba}


## How a stable limit is obtained

::: {.construction #cons:degree-two-k3-affine-sphere title="The degree-two K3 affine sphere" defines="integral affine disc $P(\lambda)$; $B(\lambda)$; integral affine ramification divisor $R_{\mathrm{IA}}$; $a_i$; $b_i$"}

For the degree-two K3 moduli space $F_2$, let $K$ be a fundamental chamber (@def:coble-polarization-classes) of the Coxeter fan in $N=U\oplus E_8(-1)^2\oplus A_1(-1)$. A class $\lambda\in K$ determines a nef class (@def:nef-cone) $L$ on the rational surface $T$ used in [@AET23, §§5–6]. First take $\lambda$ in the open chamber, with all length parameters positive. Start with the moment polygon of a toric model (@def:toric-model-anticanonical) of $(T,L)$. It has eighteen sides, indexed $0,\ldots,17$. Perform Symington surgeries of positive sizes $b_{18},b_{19},b_{20}$ on sides $0,6,12$. The resulting integral affine disc $P(\lambda)$ has three interior $I_1$ singularities [@AET23, Construction 6.1].

The construction uses twenty-four nonnegative root pairings $a_i=\lambda\cdot r_i$, indexed $0,\ldots,23$. In the normalization of [@AET23, §6A], their associated length parameters $b_i$ satisfy $a_i=b_i$ for even (@def:even-bilinear-form) $0\leq i<18$ and $a_i=2b_i$ for the other indices. The roots span the rank-$19$ cusp lattice, so these numbers satisfy linear relations; arbitrary twenty-four positive parameters do not define a closed polygon. In particular, if $u_0,\ldots,u_{17}$ are the oriented primitive (@def:primitive-embedding) tangent vectors of its sides and $\ell_i$ their affine lengths, closure requires $\sum_{i=0}^{17}\ell_i u_i=0$. The first eighteen parameters control the equator. The three surgery sizes $b_{18},b_{19},b_{20}$ measure the distances of the interior singularities from sides $0,6,12$; $b_{21},b_{22},b_{23}$ measure the distances of those same singularities to the opposite sides $9,15,3$. Doubling copies the three singularities into the other hemisphere. Thus the six latter parameters describe three singularities from both sides of the same disc, subject to the rank-$19$ relations, rather than six independent surgery sizes [@AET23, Construction 6.1 and Remark 6.4].

::: {#fig-k3-coxeter-19-1-1 .figure}
\begin{tikzpicture}[scale=0.56]
\pic {object=coxeter/vinberg-19-1-1};
\end{tikzpicture}

The Coxeter--Vinberg diagram (@def:coxeter-vinberg-diagram) of the cusp lattice $U\oplus E_8(-1)^2\oplus A_1(-1)$; the full diagram also contains the four parabolic (@def:definiteness) types that label the degree-two K3 $1$-cusps [@AET23, §5A, Fig. 1 and §3B].
:::

The reflection group (@def:reflection-group) (@def:group) $W(N)$ acts on the positive cone (@not:reflection-groups-sign-convention), and the chamber $K$ is a fundamental domain (@def:fundamental-domain). Its diagram has an $S_3$ symmetry; more precisely $\operatorname O^+(N)=S_3\ltimes W(N)$ [@AET23, §4, Lemma 4.4]. Thus the four parabolic labels above are types modulo this symmetry, while individual parabolic subdiagrams (@def:elliptic-subdiagram) can occur more than once in the full diagram.

![The toric fan with eighteen rays used to form the starting polygon.](/rendered/toric18.jpg){#fig-k3-toric-eighteen}

![The starting eighteen-sided polygon.](/rendered/toric18polytope.jpg){#fig-k3-eighteen-gon}

![The polygon after three interior surgeries on sides $0,6,12$.](/rendered/toric18polytope2.jpg){#fig-k3-surgery-polygon}

Glue $P(\lambda)$ to an oppositely oriented copy along the boundary. The gluing has an $I_1$ singularity at each of the eighteen corners. Thus
$$
B(\lambda)=P(\lambda)\cup_{\partial P(\lambda)}P(\lambda)^{\mathrm{op}}
$$
is an integral affine sphere (@def:singular-integral-affine-surface) with twenty-four $I_1$ singularities when all length coordinates are positive. The involution exchanges its hemispheres. Its integral affine ramification divisor $R_{\mathrm{IA}}$ lies on the equator, with weight $2$ on even indexed sides and weight $1$ on odd (@def:two-elementary-isotropic-types) indexed sides [@AET23, Construction 6.1 and Def. 6.2]. A triangulation by unit lattice triangles, invariant under the involution and containing the equator, prescribes anticanonical components and their double-curve incidences through @prop:kulikov-ias-gluing [@AE22, §8.4].

![The doubled disc with its equator and the hemispherical singularities.](/rendered/IASPuPop.jpg){#fig-k3-doubled-disc}

![A schematic unit triangulation of one hemisphere.](/rendered/IAScompletetriang.jpg){#fig-k3-hemisphere-triangulation}

![The paired triangulations on the integral affine sphere.](/rendered/IASdoubletriang.jpg){#fig-k3-doubled-triangulation}
:::

When length coordinates reach zero, the singularities of $B(\lambda)$ can collide: a vertex of larger charge then corresponds to an anticanonical component with several interior blowups. On isotropic boundary rays the sphere can collapse to an interval. The Coxeter fan divides the positive cone by the combinatorial type of $(B(\lambda),R_{\mathrm{IA}})$ [@AET23, Intro. and §§6A–6B]. This construction supplies the combinatorial type of a Kulikov central fiber. Its stable pair is obtained by the subsequent contraction in [@AET23, §7].

The involution determines the ramification divisor in the generic equatorial components, but the flat limit $R_0$ need not equal the scheme-theoretic fixed locus $\operatorname{Fix}(\iota_0)$ on a nongeneric Kulikov central fiber. It is the Cartier divisor obtained by pulling back the fixed divisors from the stable equatorial models. Even when the involution extends only birationally across the total family, [@AET23, Remark 6.22, Lemma 6.34, and Theorem 6.35] proves that this $R_0$ is the flat limit of the ramification divisors. This is the precise recognizability statement used to identify the ramification semifan.

For $\lambda$ in the open Coxeter chamber, the degree-two K3 stable limit is the maximal degeneration made from eighteen copies of $(\PP^2,L+C)$, with a line $L$ and a conic $C$ on each. Successive gluings identify lines with lines and conics with conics, while the fixed lines form a Cartier ramification divisor [@AET23, Example 7.4]. On boundary rays, four Type II possibilities correspond to the $\widetilde A_{17}$, $\widetilde D_{10}\widetilde E_7$, $\widetilde E_8^2\widetilde A_1$, and $\widetilde D_{16}\widetilde A_1$ parabolic subdiagrams [@AET23, §3B and Thm. 7.5]. These are stable-pair types; a choice of Kulikov model can still change by flops before contraction.

For the $2$-elementary lattices $T=(10+k,10-k,\delta)$ with $1\leq k\leq9$, the equatorial cycle of the Coxeter diagram has $2k$ white vertices, alternating single and double circles. Each edge of the cycle gives a component $(\PP^2,D_1+D_2)$ with $D_1$ a line and $D_2$ a conic. An odd single-circle vertex gives the line side; an even double-circle vertex gives the conic side. If $\alpha_i$ is its root and $\lambda$ an integral class in the open chamber, the pairing $\ell_i=\lambda\cdot\alpha_i$ is the length of the corresponding equatorial chain. The odd-indexed chains are of toric involution type E1, with fixed locus a fiber and two points; the even-indexed chains are of type E2, with two fixed fibers. The remaining pairings locate the non-toric surfaces in the hemispheres, which contain $12-k$ exchanged pairs of single-blowup anticanonical components. The chosen invariant triangulation fixes the remaining toric components and their incidence data [@AE22, §8, Lemma on equatorial toric pairs and "Models for $T=(10+k,10-k,\delta)$"].

The unique limit asserted by separatedness of the stable-pair moduli problem is the stable pair after contraction, not a unique normal-crossings central fiber or smoothing family. The same integral affine triangulation permits different gluing data, and Kulikov models of a given punctured degeneration may differ by flops [@AE22, §6.2; @AET23, §§6–7]. The recognizable divisor controls the stable contraction across these choices.

For Enriques degenerations the quotient complexes are $\RP^2$ and a disc in Type III, and a segment in Type II (@prop:enriques-quotient-dual-complex). The degree-two Enriques stable-limit components are read from the folded Coxeter diagrams (@prop:fen2-stable-limit-strata). The arithmetic test for marked Coble roots is @thm:coble-cusp-admissibility.

For a K3 quotient $\pi\colon X\to Y$ by a nonsymplectic involution, the exceptional curves on $Y$ (irreducible curves of negative self-intersection) have square $-4$, $-2$, or $-1$. A $(-4)$-curve is the image of a pointwise fixed $(-2)$-curve on $X$ and lies in the branch divisor. A $(-2)$-curve lifts to two disjoint $(-2)$-curves exchanged by the involution and misses the branch divisor. A $(-1)$-curve has two possible lifts: one invariant curve meeting the ramification divisor twice, or two exchanged curves meeting once [@AE22, Lemma 4.2]. This distinction matters when a wall of the K3 nef cone descends to a wall of a quotient stable model.

The degree-two K3 model also gives concrete boundary questions for the Enriques and Coble loci. At each Enriques cusp, which folded Coxeter walls survive the quotient by the Enriques involution? Can the K3 integral affine sphere be quotiented to an integral affine $\RP^2$ while keeping the divisor that determines its stable pair? For the Coble locus, how do the commuting Enriques and covering involutions act on the affine complex, and how does the intersection of their ramification data mark the Coble root? Which collisions of affine singularities and equator edges change the stable surface, and which are changes of Kulikov model by flops? The folded Coxeter strata below answer the component question for degree-two Enriques surfaces, and @thm:coble-cusp-admissibility supplies the arithmetic marking test. The geometric contraction question for a specified stable-pair family remains part of @prob:restricted-semifan, rather than of the now-proved normalized arithmetic restriction. A triangulated affine complex alone does not determine a unique smoothing or stable contraction, by @def:d-semistability and [@AET23, §§6–7].

::: {.proposition #prop:fen2-limits-are-k3-quotients title="Enriques stable limits are quotients of K3 stable limits"}

Let $(Z, \eps R_Z)$, $0 < \eps \ll 1$, be the pair of a degree-$2$ numerically polarized Enriques surface (@def:enriques-surface) $Z \in \fentwo$.
Every KSBA stable limit of such pairs is the quotient of a KSBA stable limit of K3 pairs $(X, \eps R)$, $X \in \fttz$, by an Enriques involution [@AEGS25, §7.3].
:::

::: {.proposition #prop:fen2-stable-limit-strata title="Boundary strata of $\ksbacpt{\fentwo}$ from folded Coxeter--Vinberg diagrams"}

For $k = 1, \dots, 5$ let $G_k$ be the folded Coxeter--Vinberg diagram (@def:coxeter-vinberg-diagram) of the $0$-cusp $k$ of $\fentwo$.

1. The semifan (@def:semitoroidal-compactification) $\semifan{F}_k$ of the $0$-cusp $k$ is the generalized Coxeter semifan (@def:generalized-coxeter-semifan) of $G_k$, with irrelevant roots the foldings (@def:folding-bc) of the irrelevant roots of the K3 diagrams [@AEGS25, Def. 5.4 and Lemma 5.5, printed p. 611].

2. The faces of the Coxeter fan of $G_k$ are of two types: Type II rays, in bijection with the maximal parabolic subdiagrams (@def:parabolic-subdiagram) of $G_k$, and Type III cones (@def:closed-cone), in bijection with the elliptic subdiagrams (@def:elliptic-subdiagram) of $G_k$ [@AEGS25, §5.1].

3. For a Type III stable limit $Z = X/\ien$ at the $0$-cusp $k$, the largest irreducible components of $X$ and of $Z$ are described by the maximal (@def:maximal-lattice) connected elliptic subdiagrams of the Coxeter--Vinberg diagram at that cusp. Every other irreducible component corresponds to a subdiagram (@def:coxeter-subdiagram) of one of these that is preserved by the folding symmetry, and the components are glued according to the Coxeter--Vinberg diagram [@AEGS25, §7.3].

4. The irreducible components of a Type II stable limit are described by the relevant connected components of the maximal parabolic subdiagrams of $G_k$ [@AEGS25, §7.4].
:::

## Three Type III quotient models

Write $B_k(\ell)$ for a folding-symmetric polarized integral affine sphere
at the $k$-th Enriques $0$-cusp. In the following examples
$\widetilde V_i$ is a component of the K3 Kulikov central fiber,
$V_i$ its component in the Enriques dlt quotient, and $\overline V_i$
the component after stable contraction [@AEGS25, §4.4].

::: {.example #ex:ias-cusp-three-stable-limit title="The diagonal cusp-three model"}
At cusp $3$ take
$$
\ell=(2,0^{15},2,4,6,4,0,4)\in(\ZZ_{\geq0})^{22}.
$$
The moment polygon has successive edge vectors
$(3,-3),(2,2),(-3,3),(-2,-2)$; their sum is zero. Symington
surgeries of sizes $(1,2,3,2)$ on those edges give $P(\ell)$, and
$B_3(\ell)=P(\ell)\cup P(\ell)^{\mathrm{op}}$. Its five singularities
and the two involution equators are shown in @fig-sterk3-ias.
The del Pezzo equator has weight $2$ and gives $R_{\IA}$
[@AEGS25, Ex. 4.13].

![The cusp-three integral affine sphere, Kulikov central fiber, and Enriques dlt quotient [@AEGS25, Fig. 13].](/rendered/fig_ias_sterk3_models.png){#fig-ias-stk3-three-models}

The dlt quotient has eight components. In cyclic order along the
Enriques equator they are
$$
V_1,V_2,V_4,V_6,V_8,V_7,V_5,V_3.
$$
Each double curve along this cycle contains two $A_1$ points of the
adjacent quotient components.
The pairs $(\widetilde V_6,\widetilde D_6)$ and
$(\widetilde V_7,\widetilde D_7)$ are twofold corner blowups of
$\FF_6$; $(\widetilde V_1,\widetilde D_1)$ is the four-corner blowup
of the anticanonical square in $\PP^1\times\PP^1$.
The pairs $(\widetilde V_4,\widetilde D_4)$ and
$(\widetilde V_5,\widetilde D_5)$ are $\bF_2$.
The pair $(\widetilde V_8,\widetilde D_8)$ resolves an $A_{15}$
surface: it is the sixteenfold internal blowup of $\FF_8$ at
involution-symmetric points of a section of square $8$.

The pairs $(\widetilde V_2,\widetilde D_2)$ and
$(\widetilde V_3,\widetilde D_3)$ are internal blowups of opposite
sides of an anticanonical square in $\PP^1\times\PP^1$. For the
Enriques involution $(x,y)\mapsto(x^{-1},-y)$ to lift, the two
blowup points $p,q$ must be exchanged, so $y(p)=-y(q)$. This is
the anti-invariant period condition at the crossed node of cusp $3$.

The quotient ramification divisor is supported on
$V_1\cup_{D_{18}}V_8$, with $R\cdot D_{18}=1$,
$R_1^2=0$ and $R_8^2=8$; its K3 preimage on
$\widetilde V_8$ has square $16$.
Stable contraction sends $V_2,\ldots,V_7$ to points and contracts
$V_1$ along a ruling. The stable surface has one irreducible
component, with normalization $\overline V_8$ and anticanonical
boundary $\overline D_8\cong\PP^1$ self-glued by an involution
fixing $0$ and $\infty$ [@AEGS25, Ex. 4.13].
:::

::: {.example #ex:ias-cusp-five-stable-limit title="The cusp-five model"}
At cusp $5$ take
$$
\ell=(0,0,2,0^7,1,0^3,1,0,0,0,2,0,2,6)
\in(\ZZ_{\geq0})^{22}.
$$
The polygon has successive vectors $(2,0),(-1,1),(-1,0),(0,-1)$,
whose sum is zero. A surgery of size $1$ on the $(-1,1)$ edge
gives $P(\ell)$ and hence $B_5(\ell)$. All four components of the
Kulikov central fiber are preserved by the Enriques involution.

![The cusp-five integral affine sphere, Kulikov central fiber, and Enriques dlt quotient [@AEGS25, Fig. 14].](/rendered/fig_ias_sterk5_models.png){#fig-ias-stk5-three-models}

The pairs $(\widetilde V_3,\widetilde D_3)$ and
$(\widetilde V_4,\widetilde D_4)$ are corner blowups of $D_4$
involution pairs; $(\widetilde V_2,\widetilde D_2)$ is a corner
blowup of a $D_8$ pair. The pair
$(\widetilde V_1,\widetilde D_1)$ is an internal blowup of
opposite fibers of an anticanonical square in $\bF_2$, with
the blowup points exchanged by the involution.
The K3 ramification squares are
$$
\widetilde R_1^2=0,\qquad \widetilde R_2^2=8,\qquad
\widetilde R_3^2=\widetilde R_4^2=4.
$$
In the stable Enriques limit only $V_1$ is contracted, along
a ruling. The surviving $V_3,V_4$ have type
$D_4:2={}_2'B_2^-$ and $V_2$ has type
$D_8:2={}_2'B_4^-$ [@AEGS25, Ex. 4.14 and §6].
:::

::: {.example #ex:ias-cusp-two-stable-limit title="The non-simple cusp-two model"}
At cusp $2$ take
$$
\ell=(0,1,0^7,2,0^7,1,0)\in(\ZZ_{\geq0})^{19}.
$$
The successive vectors $(0,1),(-2,0),(0,-1)$ are closed by a
horizontal base of vector $(2,0)$; no positive-size Symington
surgery is needed. The central horizontal segment is fixed by
the del Pezzo affine involution but is outside the support of
$R_{\IA}$, as required by the non-simple mirror
[@AEGS25, §4.2 and Ex. 4.15].

![The cusp-two integral affine sphere, Kulikov central fiber, and Enriques dlt quotient [@AEGS25, Fig. 15].](/rendered/fig_ias_sterk2_models.png){#fig-ias-stk2-three-models}

The K3 preimages of $V_2$ and $V_3$ each have two components
exchanged by the Enriques involution, so their periods have no
involution constraint. The pair $(V_2,D_2)$ is
$(\FF_1,\widehat L+C)$, where $\widehat L$ is the strict transform
of a line in $\PP^2$ and $C$ is a conic. Up to two corner blowups,
$(V_3,D_3)$ is the $D_8$ pair of @ex:ias-cusp-five-stable-limit.
The other two quotient pairs are images of the Enriques equator
and are toric involution quotients for
$(x,y)\mapsto(x^{-1},-y)$.

Only $V_3$ survives the stable contraction. Its normalization has
double locus $\overline D_3\cong\PP^1\cup\PP^1$, a banana curve;
each component is self-glued by an involution fixing its two nodes.
The surviving ramification divisor has square $\overline R_3^2=8$
[@AEGS25, Ex. 4.15].
:::

## A worked integral affine structure

::: {.example #ex:type-ii-ias-41 title="The Type II ray at the $1$-cusp $41$"}

Take the monodromy invariant with barycentric coordinates
$$
\ell = (0^6, 1, 0^7, 1, 0^5, 2, 2)
$$
at $0$-cusp $4$.
The resulting integral affine sphere agrees with the one built at $0$-cusp $1$ from $(0, 0, 1, 0^7, 1, 0^9, 2, 2)$, which is what it means for this ray to be shared: it is the Type II ray corresponding to the $1$-cusp labelled $41$, and it occurs as a limit of $\ias$ at either of the two $0$-cusps it joins [@AEGS25 Ex. 4.16].

Being Type II, the dual complex $\Gamma(\mcx_0)$ is a segment rather than a sphere, here of length one, and the central fiber is
$$
\mcx_0 = \wV_1 \union_E \wV_2 ,
$$
two copies of the same $\wD_8$ involution pair glued along the elliptic curves $E \in \abs{-K_{\wV_1}}$ with a twist by $2$-torsion.

The Enriques involution flips the segment $\Gamma(\mcx_0)$, so the Enriques equator is not a subcomplex of $\Gamma(\mcx_0)$ [@AEGS25, Ex. 4.16].
The quotient central fiber $\mcz_0$ is nonnormal. Its normalization is
$(\wV_1,E)$, and the conductor curve $E$ is self-glued by translation
by the nonzero $2$-torsion point. In this example the dlt quotient is
already the stable model: $\overline{\mcz}_0=\mcz_0$
[@AEGS25, Ex. 4.16].
:::

## The polarized Coble locus

::: {.proposition #prop:gamma-co-2-line-stabilizer title="$\Gamma^{\mathrm{stab}}_{\Co, 2}$, the lattice stabilizer of the Heegner line"}

Let $\delta \in \ten$ be the $(-2)$ vector of @lem:coble-heegner-vector, so that $\delta^{\perp \ten} = T_\Co$, and let $\Gamma^{\mathrm{stab}}_{\Co, 2} \definedas \Stab_{\Orth(\ten)}(T_\Co)$ as in @sec-moduli-construction.
Then
$$
\Gamma^{\mathrm{stab}}_{\Co, 2} \;=\; \Stab_{\Orth(\ten)}(\ZZ\delta)
\;\containing\; \Stab_{\Orth(\ten)}(\delta) ,
$$
and the inclusion has index $2$.
The group $\Gamma_{\Co,2}$ is not this full stabilizer (@def:group-orbit): it is the monodromy group of the family of @def:coble-family-degree-two (@def:gamma-co-groups(5)), and @thm:gamma-co-is-the-stack-monodromy identifies it exactly with the positive part $R_{\gent}\cap\Orth^+(T_\Co)$. The full two-component stabilizer is not the monodromy group.
:::

::: {.proof}

Write $\ten = U \oplus U(2) \oplus E_8(2)$ with $U = \ZZ u \oplus \ZZ w$ as in @lem:coble-heegner-vector, so $\delta = u - w$ and $T_\Co = \ZZ\zeta \oplus U(2) \oplus E_8(2)$ with $\zeta = u + w$.
A vector $x = au + bw + y$ with $y \in U(2) \oplus E_8(2)$ is orthogonal to $T_\Co$ exactly when $x \cdot \zeta = a + b = 0$ and $y$ is orthogonal to $U(2) \oplus E_8(2)$.
That lattice is nondegenerate, so $y = 0$ and $x = a\delta$.
Hence $T_\Co^{\perp \ten} = \ZZ\delta$.

An isometry $g$ of $\ten$ with $g(\ZZ\delta) = \ZZ\delta$ preserves $\delta^{\perp \ten} = T_\Co$.
Conversely, if $g$ preserves $T_\Co$, then it preserves $T_\Co^{\perp \ten} = \ZZ\delta$.
So $\Stab_{\Orth(\ten)}(T_\Co) = \Stab_{\Orth(\ten)}(\ZZ\delta)$.

For $g$ in this group, $g(\delta) \in \ZZ\delta$ and $g(\delta)^2 = -2$, so $g(\delta) = \epsilon(g)\,\delta$ with $\epsilon(g) \in \theset{\pm 1}$.
The map $\epsilon$ is a homomorphism with kernel $\Stab_{\Orth(\ten)}(\delta)$.
It is surjective, since $-\id_{\ten}$ preserves $\ZZ\delta$ and $\epsilon(-\id_{\ten}) = -1$.
So the index is $2$.
:::

::: {.corollary #cor:coble-root-orbit-unique title="The $(-2)$ vectors of $\ten$ form one $\gent$-orbit"}

Let $\delta \in \ten$ be the $(-2)$ vector of @lem:coble-heegner-vector.

1. Every $(-2)$ vector of $\ten$ lies in the $\gent$-orbit of $\delta$.

2. The image in $\fentwo = \bD(\ten)/\gent$ of the union of the hyperplane sections $\bD(\alpha^{\perp})$ over all $(-2)$ vectors $\alpha \in \ten$ equals the image of $\bD(\delta^{\perp})$, and the map $\bD(\delta^{\perp}) \to \fentwo$ factors through $\bD(\delta^{\perp})/\Stab_{\gent}(\ZZ\delta)$.
:::

::: {.proof}

(1) Let $\alpha \in \ten$ have $\alpha^2 = -2$.
By @thm:coble-heegner-line-unique there is $g \in \gent$ with $g(\ZZ\delta) = \ZZ\alpha$, so $g(\delta) = \pm\alpha$.
The isometry $-\id$ of $\lkt$ preserves $\ten$ and $\tdp$, so it lies in $\gent = \Orth(\ten) \intersect \Orth(\tdp)$ (@sec-moduli-construction), and it acts on $\ten$ as $-\id_{\ten}$.
Replacing $g$ by $-g$ when $g(\delta) = -\alpha$ gives an element of $\gent$ that sends $\delta$ to $\alpha$.

(2) By (1), for each $\alpha$ there is $g \in \gent$ with $g(\bD(\delta^{\perp})) = \bD(\alpha^{\perp})$, so the two hyperplane sections have the same image in the quotient by $\gent$.
An element of $\Stab_{\gent}(\ZZ\delta)$ preserves $\delta^{\perp}$ and hence $\bD(\delta^{\perp})$, and it identifies points of $\bD(\delta^{\perp})$ that already have the same image in $\fentwo$.
So the map factors through the quotient by $\Stab_{\gent}(\ZZ\delta)$.
:::

## The KSBA stable pair

::: {.theorem #thm:fen2-ksba-pair title="The degree-$2$ Enriques stable pair"}

Let $Z$ be an Enriques surface (@def:enriques-surface) with ADE singularities and $[\mcl_Z] \in \Pic Z/\ZZ_2$ an ample numerical polarization (@def:numerical-polarization) of degree (@def:graded-object) $2$, and put $M = \mcl_Z^{\tensor 2}$.
The linear system $\abs{M}$ is base-point-free (@def:complete-linear-system) and defines a double cover $\rho \colon Z \to W$ of a quartic del Pezzo surface (@def:degree-of-del-pezzo-surface) with $4A_1$ or $A_3 + 2A_1$ singularities.
The ramification divisor $R_Z \in \abs{M}$ of $\rho$ is ample, and the pair $(Z, \eps R_Z)$ is log canonical for $0 < \eps \ll 1$.
Hence $\fentwo$ has a compactification $\ksbacpt{\fentwo}$ in the KSBA moduli space of pairs $(Z, \eps R_Z)$ with semi log canonical singularities, $K_Z \equiv 0$ and $R_Z$ an ample $\QQ$-Cartier divisor [@AEGS25, Def. 2.10].
:::

::: {.definition #def:coble-descended-ramification title="The descended ramification divisor $R_{\bar S}$ of a stable limit" defines="descended ramification divisor; $R_{\bar S}$"}

Let $(\bar S, \eps R_{\bar S})$, $0 < \eps \ll 1$, be a KSBA stable limit of the pairs $(Z, \eps R_Z)$ of @thm:fen2-ksba-pair, and let $\rho \colon \bar S \to W$ be the morphism to the quotient by the descended del Pezzo involution, so that $\bar S$ is the quotient of a K3 stable limit by the Enriques involution (@prop:fen2-limits-are-k3-quotients).
Then $R_{\bar S}$ is the divisorial part of the ramification divisor of $\rho$ that is not contained in the double locus of $\bar S$ [@AEGS25, §2.4, printed p. 588].
For the dlt models (@def:dlt-model) of @prop:fen2-stable-limit-strata(3), $R_{\bar S} = \tfrac{1}{2}\rho^*(B_W)$ is a reduced divisor and equals the image of the invariant ramification divisor of the K3 cover [@AEGS25, Prop. 6.1(2), printed p. 616].
On a Type III stable limit the boundary of the Coxeter diagram (@def:coxeter-diagram) of the cusp represents $R_{\bar S}$: a cycle at cusps $1$ and $5$, and a chain at cusps $2$, $3$ and $4$ [@AEGS25, §7.3, printed p. 622].
:::

::: {.question #qst:coble-stable-pair title="Is the descended Coble pair KSBA stable?"}

Let $\bar S$ be the stable quotient surface and $R_{\bar S}$ the divisor of @def:coble-descended-ramification, and consider the pair
$$
(\bar S, \eps R_{\bar S}), \qquad 0 < \eps \ll 1 .
$$
Is $R_{\bar S}$ $\QQ$-Cartier and ample, and is $(\bar S, \eps R_{\bar S})$ slc?
For ampleness, one route descends the ample ramification divisor from the K3 cover: $K_{\bar S} + \eps R_{\bar S}$ pulls back to $\eps R_X$, with $R_X$ coming from the $(2,2)$-divisor on $Y = \PP^1 \times \PP^1$.
For the slc condition, one route runs through the du Val singularities on the K3 cover and a finite quotient that is quasi-étale in codimension one.
:::

::: {.proposition #prop:coble-quarter-singularity title="The node fixed by the involution descends to a $\frac{1}{4}(1,1)$ point"}

Let $Y = \PP^1 \times \PP^1$ with $\tau(x,y) = (-x,-y)$, let $B = (f = 0)$ be a $\tau$-invariant curve of bidegree $(4,4)$, and let $X^\sharp = \theset{z^2 = f(x,y)}$ be the double cover of $Y$ branched along $B$ [@Hor77, p. 54].
Suppose that $B$ passes through exactly one $\tau$-fixed point $p$, that the quadratic term of $f$ at $p$ is nondegenerate (@def:polarization), and that $B$ is smooth away from $p$.
Let $\iota_{\Co}(x,y,z) = (-x,-y,-z)$; this is the formula of the Enriques involution $\ien$ (@def:enriques-surface) of @sec-aegs-projective.

1. The curve $B$ has an ordinary (@def:two-elementary-isotropic-types) node at $p$, and $X^\sharp$ has an $A_1$ singularity over $p$ that $\iota_{\Co}$ fixes.

2. The quotient $\bar S = X^\sharp/\iota_{\Co}$ has a cyclic quotient singularity of type $\frac{1}{4}(1,1)$ at the image of this $A_1$ point.

3. Let $r \colon \wX \to X^\sharp$ be the minimal resolution (@def:minimal-resolution-of-surface-singularity), with exceptional curve $E$, let $\psi \colon \wX \to \wV$ be the quotient by the lift of $\iota_{\Co}$, and let $C = \psi(E)$. Then $C^2 = -4$ and $\abs{-2K_{\wV}} = \theset{C}$. The morphism $\mu \colon \wV \to \bar S$ induced by $r$ contracts $C$ to the $\frac{1}{4}(1,1)$ point and is an isomorphism (@def:isomorphism-of-objects) over its complement.
:::

::: {.proof}

(1) The curve $B$ has an ordinary node at $p$ by @lem:node-condition.
By the proof of @prop:local-quarter, $X^\sharp$ is analytically $\theset{xy - z^2 = 0}$ over $p$, which is an $A_1$ singularity.
This point is $(p, 0)$, because $f(p) = 0$, and $\iota_{\Co}(p, 0) = (\tau(p), 0) = (p, 0)$.

(2) This is @prop:local-quarter.

(3) $C^2 = -4$ is computed in @sec-anti-bicanonical, and $\abs{-2K_{\wV}} = \theset{C}$ is @prop:antibicanonical-system.
Let $q \colon X^\sharp \to \bar S$ be the quotient map.
The resolution $r$ commutes (@def:commutative-diagram) with the two involutions, so it induces $\mu$ with $\mu \circ \psi = q \circ r$.
Hence $\mu(C) = q(r(E))$, which is the image of the $A_1$ point, and by (2) this is the $\frac{1}{4}(1,1)$ point.
The curve $E$ is $\iota_{\Co}$-invariant, so $\psi^{-1}(C) = E$.
Over the complement of the $A_1$ point, $r$ restricts to an equivariant isomorphism $\wX \setminus E \to X^\sharp \setminus r(E)$.
So $\mu$ restricts to an isomorphism $\wV \setminus C \to \bar S \setminus \mu(C)$.
:::

## The restricted ramification semifan

::: {.remark #rmk:restricted_ramification_semifan-status title="Normalized arithmetic restriction and the failed literal marking rule"}

The normalized arithmetic restriction is proved by @thm:coble-semitoroidal-normalized-closure and @cor:coble-polarized-semitoroidal-closures: the normalized closure of the degree-two Heegner locus is the semitoroidal compactification whose maximal cones are the full-dimensional intersections $\mathcal F^k\cap\delta^\perp$, $k=2,3,4,5$, with the induced faces and rank-two compatibility data. @thm:coble-pair-semifan computes those restricted generalized Coxeter semifans and their effective markings. The full setwise stabilizer and normalization hypotheses of @rmk:coble-arithmetic-restriction-normalization are part of the statement, and the actual degree-two group is handled by @thm:gamma-co-is-the-stack-monodromy and @thm:o2-positive-parabolic-families.

The former additional rule that a restricted Coble wall is irrelevant exactly when every Enriques wall restricting to it is irrelevant is false at cusp $3$ node $11$. The replacement is @thm:semifan-restriction(3): intersect the semifan rather than the raw chamber walls and compute the effective marks dihedrally. The arithmetic conclusions are fans at cusps $2,3,4$ and a nonfan at cusp $5$, with two raw ideal-ray incidences in the displayed cusp-$5$ chamber having infinite effective irrelevant parabolic subgroup before arithmetic orbit identification. No equal-cone assertion is a statement about stable-pair separation.
:::

## Comparison with the KSBA compactification

::: {.remark #rmk:ksba_semitoroidal_comparison_residual title="The residual marked-root assertion is false"}

The normalized polarized arithmetic closure is already identified by @cor:coble-polarized-semitoroidal-closures with the restricted semitoroidal compactification, through the normalization and stable-pair birationality inputs of @cor:coble-degree-two-ksba-normalization. This concerns the normalized closure, not the unnormalized boundary and not a universal stable-pair moduli space for the unpolarized stack.

Both directions of the marked-root boundary Torelli assertion are refuted. By @ex:coble-no-moduli-loss-counterexample, an isomorphism of stable pairs need not induce an element of $\Gamma_{\Co,2}$ carrying one marked root to the other. Conversely, @ex:coble-reverse-marked-root-fails gives two actual Type II degenerations with the same additional root $r_{12}$ but nonisomorphic stable pairs: identity transport of that root still need not give stable-pair isomorphism. Neither implication is a hypothesis of the normalized arithmetic restriction in research#739. The direct root-marked contraction and quotient-normal-form comparison in @prob:restricted-semifan, and #671's Target B with its direct projective comparison and all four period-map compatibilities, are separate unproved obligations.
:::

::: {.proposition #prop:ksba-period-extension-normalized-closure title="Period extension from normalized arithmetic restriction"}

The period map of the polarized Coble locus extends from the normalization of its KSBA compactification (@def:ksba-compactification) to the Baily--Borel compactification of its period quotient. No marked-root boundary Torelli assertion is needed.
:::

::: {.proof}

@cor:coble-polarized-semitoroidal-closures identifies the normalized closure with the semitoroidal compactification for the restricted semifans. Compose this existing identification with the semitoroidal morphism to the Baily--Borel compactification in @cor:toroidal-to-baily-borel. On the interior, the composite is the original period map.
:::


::: {.proposition #prop:marking-line-no-coble-lift title="The marking-line root of a marked cusp lies in no $\Gamma_{\Co,2}$-orbit"}

At each marked cusp $[I]$ among Sterk's cusps $3$, $4$ and $5$, with representative $\eta_I \in T_\Co = \delta^{\perp\ten}$ and boundary lattice $K_I = \eta_I^{\perp\ten}/\ZZ\eta_I$, the marking-line root $[\pm\delta] \in K_I$ has $\delta$-pairing $-\delta^2 = 2 \neq 0$.
Every lift $\pm\delta + k\eta_I$ with $k \in \ZZ$ pairs with $\delta$ as $\pm\delta^2 = \mp 2 \neq 0$, so no lift lies in $T_\Co = \delta^{\perp\ten}$, and the marking-line root lies in no $\Gamma_{\Co,2}$-orbit.
:::

::: {.proof}
At the marked cusps the representative is orthogonal to the Coble root, $\eta_I \cdot \delta = 0$ (`computations/reports/coble_cusp-admissibility-run.txt`), and every lift therefore pairs with $\delta$ as $\pm\delta^2 + k(\eta_I \cdot \delta) = \mp 2 + 0 \neq 0$.
A vector of $T_\Co = \delta^{\perp\ten}$ pairs trivially with $\delta$, so no lift lies in $T_\Co$, and $R_{\gent}$ is a subgroup of $\Orth(T_\Co)$ by @prop:gamma-co-images(3): the marking-line root is outside the domain of the group.
The white nodes certify which root is the marking line: at cusps $3$ and $4$ it is Sterk's label $8$, at cusp $5$ his label $11$, each certified ``is $\pm\delta$: True'', and the root vectors carry $U$-coordinates $(-1, 1)$, of $\delta$-pairing $2$, while the remaining admissible roots carry $U$-coordinates $(1, 1)$, of $\delta$-pairing $0$ (`computations/reports/coble_cusp-admissibility-run.txt`, `computations/reports/coble_enriques-white-root-facets-run.txt`).
:::

::: {.theorem #thm:face-irrelevant-marking title="Every admissible $T_\Co$-root at a marked cusp cuts the same cone of the restricted semifan"}

Let $[I]$ be a marked $0$-cusp among Sterk's cusps $3$, $4$ and $5$, with boundary lattice $K_I = \eta_I^{\perp\ten}/\ZZ\eta_I$, fundamental chamber $\mathfrak{C}_I$ of the reflection group (@def:reflection-group) of $K_I$, and restricted Enriques semifan $\semifan{F}_I$ whose irrelevant roots are the foldings (@def:folding-bc) of the irrelevant roots of the K3 diagram (@prop:fen2-stable-limit-strata(1)).
For a simple root $r$ of $K_I$, that is a vertex of the Coxeter diagram (@def:coxeter-diagram) $G_I$ of the cusp, let $\mathfrak{f}(r)$ be the cone (@def:closed-cone) of $\semifan{F}_I$ whose relative interior contains the relative interior of $r^{\perp}\intersect\mathfrak{C}_I$; it is unique, and one exists, because the relative interiors of the cones of $\semifan{F}_I$ partition its support. Of the two objects the question offers this is the smallest cone, and not the restricted fan: the fan $r^{\perp}\intersect\semifan{F}_I$ lies in a hyperplane that depends on $r$, so two of them are compared only after an identification is chosen, whereas $\mathfrak{f}(r)$ is a cone of the one semifan $\semifan{F}_I$ and is comparable without one. The restricted fan is not computed here.

1. If $r$ is relevant then $\mathfrak{f}(r)$ is the wall (@not:coxeter-polytope-faces) $r^{\perp}\intersect\overline{\mathfrak{C}_I}$, of codimension one in $\mathfrak{C}_I$. If $r$ is irrelevant then $\mathfrak{f}(r)$ is the maximal cone (@def:maximal-cone-of-fan) $\mathfrak{C}_I^{\mathrm{gen}} = \bigcup_{h\in W^{\mathrm{irr}}_I} h(\mathfrak{C}_I)$ of $\semifan{F}_I$, and that value does not depend on which irrelevant root $r$ is.

2. Every admissible $T_\Co$-root is irrelevant: at cusp $3$ Sterk's label $12$, at cusp $4$ his label $10$, at cusp $5$ his labels $12$, $13$ and $14$.

3. At cusp $5$ the three admissible $T_\Co$-roots lie in pairwise distinct classes of $K_5$ (`computations/reports/coble_coble-root-orbits-run.txt`), and
$$\mathfrak{f}(r_{12}) = \mathfrak{f}(r_{13}) = \mathfrak{f}(r_{14}) = \mathfrak{C}_5^{\mathrm{gen}} .$$

So a face of the restricted semifan cannot separate the three marked roots (@def:coble-marked-root) at cusp $5$: they cut one and the same cone. What a face could separate is a pair of roots of different $\Gamma_{\Co,2}$-orbits, and at the marked cusps every admissible $T_\Co$-root is irrelevant, so it is no face that separates them.
:::

::: {.proof}

**(1).** By @def:generalized-coxeter-semifan the maximal cones of $\semifan{F}_I$ are $\mathfrak{C}_I^{\mathrm{gen}}$ and its $W$-images, and by [@AEGS25, §5.2, printed p. 610] the semifan is the coarsening of the Coxeter fan obtained by removing the faces $\bigcap_j \alpha_j^{\perp} \intersect C$ in which all $\alpha_j$ are irrelevant roots. A point $x$ in the relative interior of $r^{\perp}\intersect\mathfrak{C}_I$ lies in the relative interior of the facet (@def:facet-maximal-face) $r^{\perp}\intersect\overline{\mathfrak{C}_I}$ of the chamber; that facet is the face $\bigcap_j \alpha_j^{\perp} \intersect C$ of the definition for the single root $r$, so it is removed exactly when $r$ is irrelevant. If $r$ is relevant the facet is not removed, it is a cone of $\semifan{F}_I$, and $\mathfrak{f}(r)$ is it. If $r$ is irrelevant the facet is removed: its two sides are the interiors of $\mathfrak{C}_I$ and of $s_r(\mathfrak{C}_I)$, and $s_r \in W^{\mathrm{irr}}_I$, so both chambers lie in the single maximal cone $\mathfrak{C}_I^{\mathrm{gen}}$, in whose relative interior $x$ then lies. The value depends on $\mathfrak{C}_I$ and on the set of irrelevant roots only, not on $r$; and if the face cut by $r^{\perp}$ is read instead as the unordered pair of maximal cones on its two sides, every irrelevant root gives the pair $(\mathfrak{C}_I^{\mathrm{gen}}, \mathfrak{C}_I^{\mathrm{gen}})$, again the same for all of them.
At cusps $3$ and $5$ the group $W^{\mathrm{irr}}_I$ is infinite, so $\mathfrak{C}_I^{\mathrm{gen}}$ is not finitely generated and $\semifan{F}_I$ is not a fan [@AEGS25, Lemma 5.6, printed p. 611]; the maximal cones are still the unions of chambers and their $W$-images [@AEGS25, §5.2, printed p. 610], which is all that the argument uses.

**(2).** Each printed root of Sterk's diagram is a folding of the K3 roots of [@AEGS25, Fig. 5, printed p. 592], and by [@AEGS25, Def. 5.4, printed p. 611] a folded root (@def:folded-root) is irrelevant exactly when the roots it folds are outside the boundary $0$--$15$ of the square, respectively $2$--$18$ of the triangle [@AEGS25, §5.2, printed p. 610]. `computations/reports/coble_irrelevant-marking-face-run.txt` prints the constituents of every folded root, asserts each against the library's own expression, and reads off: cusp $3$, label $12$ is the folding of the printed nodes $21$, $17$, $17$, and labels $10$ and $11$ of $16$, $18$ and $21$, $19$, $19$; cusp $4$, label $10$ is the folding of $16$, $19$ and label $11$ of $17$, $18$; cusp $5$, label $11$ is the folding of $16$ and labels $7$, $9$, $12$, $13$, $14$ of $20$, $21$, $17$, $18$, $19$. Every constituent lies in $16$--$21$, so each of the listed roots is irrelevant. At cusp $5$ the printed order and the library's vertex order differ, and the record enumerates all eight permutations of the library order that carry one labelled Gram matrix to the other, and obtains the same set of printed labels under each; at cusps $3$ and $4$ the two orders agree.
That no admissible root at cusp $5$ is relevant is consistent with the count of [@AEGS25, Lemma 5.8, printed p. 611]: the semitoroidal compactification has $3 + 0$ divisors at cusp $5$, so no Type III cone survives the coarsening there, and the wall of a relevant root is one.

**(3).** For two of the three root vectors $r_a$, $r_b$ the record computes the rank over $\QQ$ of the pair $(\eta_5, r_a - r_b)$ and obtains $2$ in all three cases. A difference in $\eta_5^{\perp\ten}$ that is not a rational multiple of $\eta_5$ is not a class difference in $K_5$, so the three classes are distinct. With (2) each of the three is irrelevant, so (1) gives the common value $\mathfrak{C}_5^{\mathrm{gen}}$; the fold data of `computations/reports/coble_irrelevant-marking-face-run.txt` print that value, and the same one at cusps $3$ and $4$, where the single admissible root leaves no pair to compare.

Distinct classes are not necessarily inequivalent. For the three indicated roots the orbit problem, including the reading in the cusp quotient, is decided by @prop:coble-root-orbits-cusp-five. That argument uses a discriminant-block invariant under the **whole** group $R_{\gent}$, not a negative search through a supplied stabilizer family. It also exhibits an integral orientation-preserving symmetry fixing the cusp and interchanging labels $13$ and $14$. Thus the orbit partition is $\{12\},\{13,14\}$ both for $R_{\gent}$ and, by @thm:gamma-co-is-the-stack-monodromy, for $\Gamma_{\Co,2}$. The assertion about the common cone does not identify these roots with curves of the KSBA stable pair.

:::

## The class of the contracted curve in the boundary lattice

::: {.definition #def:coble-marked-root title="The marked root of a degeneration at a marked cusp" defines="$K_I$; vanishing class; $\nu_\xi$; marked root; $\kappa_{[I]}(\xi)$"}

Let $[I]$ be a marked $0$-cusp, $\eta_I$ a representative of its isotropic line, and $K_I = \eta_I^{\perp\ten}/\ZZ\eta_I$; let $\delta$ be the Heegner vector of @lem:coble-heegner-vector, so that $\delta^{\perp\ten} = T_\Co$.
Let $\xi$ be a degeneration at $[I]$ whose general member is a smooth degree-two Enriques pair, whose K3 cover is $X$, whose KSBA limit is $(\bar S,\eps R_{\bar S})$, and which meets the Coble locus transversally at the parameter $0$, where the K3 cover acquires its ordinary (@def:two-elementary-isotropic-types) double point.
Let $\nu_\xi$ be the *vanishing class* of that double point: the class, up to sign, of the cycle that vanishes at the parameter, that is, the class of the local system $R^2$ of the family that is algebraic at $0$.
The *marked root* of $\xi$ is
$$
\kappa_{[I]}(\xi) \definedas [\,\nu_\xi\,] \;\in\; K_I ,
$$
the image in the boundary lattice of the vanishing class of the node.
:::

::: {.proposition #prop:coble-marking-class-is-heegner title="The vanishing class of the node is the Heegner vector"}

Let $(\bar S,\eps R_{\bar S})$ be a KSBA stable limit at a marked $0$-cusp $[I]$, let $C\subset\wV$ and $E\subset\wX$ be the curves of @prop:coble-quarter-singularity(3), and let $\xi$ be a degeneration to it as in @def:coble-marked-root.

1. The curves are functions of the limit: $|-2K_{\wV}| = \theset{C}$ is a single curve, $E = \psi^{-1}(C)$ is a single curve, and $E$ is the exceptional curve of the resolution of the unique node of the K3 cover, the node that the involution fixes.
2. The vanishing class is primitive of square $-2$ and satisfies $\iota^*\nu_\xi = -\nu_\xi$; hence $\nu_\xi\in T_\En$.
3. $\nu_\xi$ is orthogonal to $T_\Co$, and therefore $\nu_\xi = \pm\delta$; hence $\kappa_{[I]}(\xi) = [\pm\delta]$, which is a class of $K_I$, and it does not depend on the degeneration, the smoothing, the Kulikov model (@def:kulikov-model), or the marking of the Coble lattice, that is, on $\Gamma_{\Co,2}$. It does depend on a marking taken one level up: the markings modulo $\gent$ carry $\delta$ to the whole $\gent$-orbit of $\delta$, and by @thm:coble-cusp-admissibility(1) the classes so obtained are exactly the admissible roots of the cusp, so at cusp $5$ the four classes $11$, $12$, $13$, $14$ (@thm:coble-cusp-admissibility(2)). @rmk:coble-marking-conventions names the two conventions.
:::

::: {.proof}

**(1).** @prop:coble-quarter-singularity(1) and (3): the branch curve has exactly one node, at the $\tau$-fixed point, $X^\sharp$ has one $A_1$ singularity fixed by $\iota_\Co$, and the resolution contracts exactly $C$; @prop:coble-from-nodal-enriques-cover identifies the quotient of the nodal K3 cover with the Coble surface and $C$ with the proper transform (@def:strict-transform) of the sextic, the single curve of $\abs{-2K_{\wV}}$. The curve $E$ is the exceptional curve of that node, unique because the node is.

**(2).** The resolution of the node is smooth at $E$ and $E$ is a smooth rational curve with $E\cdot K = 0$ on a K3 surface, so $2g-2 = E^2+E\cdot K$ gives $\nu_\xi^2 = -2$; a $(-2)$-class is primitive.
For the sign of the involution: in the model of @prop:coble-quarter-singularity, $X^\sharp = \theset{z^2 = f(x,y)}$ and $\iota_\Co(x,y,z) = (-x,-y,-z)$, so on a smoothing $\theset{z^2 = f+\eps}$ of the node a fixed point of $\iota_\Co$ would need $x = y = z = 0$ and $\eps = 0$. So $\iota_\Co$ acts on the vanishing cycle (@cons:lefschetz-periods), a $2$-sphere, without fixed points; an involution of $S^2$ with no fixed point is the antipodal map, of degree (@def:graded-object) $-1$ on $H^2$, so $\iota^*\nu_\xi = -\nu_\xi$.
The anti-invariant lattice of the K3 cover of a degree-two Enriques surface is the orthogonal complement of $\pi^*H^2(Y)\cong S_\En = U(2)\oplus E_8(2)$ in $L = H^2(X_t)$; it is even and $2$-elementary of signature $(2,10)$, with $a = 10$ because $\det\pi^*H^2(Y) = 2^{10}$ and coparity $0$ because its discriminant form is the negative of that of $\pi^*H^2(Y)$ (@thm:nikulin-gluing), and an indefinite even $2$-elementary lattice is determined by those invariants [@AEGS25, §2.3, printed p. 586]; $T_\En = U\oplus U(2)\oplus E_8(2) = (12,10,0)_2$ is that lattice [@AEGS25, Lemma 2.4 and Definitions 2.5--2.7, printed pp. 586--587]. So $\nu_\xi\in T_\En$.

**(3).** At the parameter the class $\nu_\xi$ is that of the curve $E$, hence algebraic; and $T_\Co$ is the period lattice of the resolved K3 cover, namely $N = \generators{2}\oplus U(2)\oplus E_8(2)$ [@DK13, (3.6) and Prop. 3.2, printed p. 513], which is $\delta^{\perp\ten}$ [@lem:coble-heegner-vector]. Hence $\nu_\xi\perp\delta^{\perp\ten}$.
Since $\delta^2 = -2\ne0$, one has $\ten\otimes\QQ = \QQ\delta\perp(\delta^{\perp\ten}\otimes\QQ)$, so $\nu_\xi = a\delta$ with $a\in\QQ$; $\delta$ primitive and $\nu_\xi\in\ten$ give $a\in\ZZ$, and $\nu_\xi^2 = -2a^2 = -2$ gives $a = \pm1$, that is $\nu_\xi = \pm\delta$.
At a marked cusp $\delta\perp\eta_I$ (@thm:coble-cusp-admissibility(2)), so $[\pm\delta]\in K_I$ is defined; and nothing in (2) and (3) refers to the member, to the smoothing family, to a Kulikov model or to the marking.

**(The hyperplane of [@AEGS25].)** The two statements above do not use the vector $\alpha$ of [@AEGS25], and they identify it: $\Delta = \alpha^{\perp}$ parameterizes the quotients of nodal K3 surfaces (@def:nodal-k3-surface) by an involution fixing a node [@AEGS25, printed p. 587], and a member has that node only if the vanishing class is algebraic at it, so $\Delta\subseteq\nu_\xi^{\perp}$; both are hyperplanes in the same period domain, so $\alpha^{\perp} = \nu_\xi^{\perp}$ and, both vectors primitive of square $-2$, $\alpha = \pm\nu_\xi = \pm\delta$.
:::

::: {.remark #rmk:coble-marked-root-scope title="What this identification gives, and what it does not"}

Two readings, and it settles one of them.

**The contracted-curve reading is settled.** By @prop:coble-marking-class-is-heegner the class of the contracted anti-bicanonical curve at a marked cusp is $\pm\delta$ at every degeneration and every marking: it is one class, and a statement phrased as "two degenerations at $[I]$ whose marked roots are inequivalent are not identified in the KSBA boundary" has no instance when "marked root" means that class.
This is not the argument withdrawn in @warn:no-moduli-loss-vacuity: that one compared the three $T_\Co$-roots at cusp $5$ through two isometries of $\ten$ and turned on $\gent$-membership, while this one never mentions those roots.

**The $T_\Co$-root reading is not touched by it, and it is the decoration distinguished by the two permitted markings below.** A $T_\Co$-root is a class of $K_I$ with a lift $w\in T_\Co$ of square $-2$ (@thm:coble-cusp-admissibility(1), @thm:face-irrelevant-marking(2)); the contracted curve's class is $[\pm\delta]$ and $\delta\notin T_\Co = \delta^{\perp\ten}$, so the two sets of classes are disjoint and no identity between a $T_\Co$-root and the curve's class can be proved or refuted by this identification. At cusp $5$ the curve's class is Sterk's label $11$, which @prop:marking-line-no-coble-lift certifies to be $[\pm\delta]$, and the three $T_\Co$-roots are his labels $12$, $13$ and $14$; at cusps $3$ and $4$ the curve's class is label $8$ and the $T_\Co$-root is label $12$, respectively $10$ (@thm:coble-cusp-admissibility(2), @thm:face-irrelevant-marking(2)).
So a $T_\Co$-root is a class attached to the degeneration and its marking and not to the contracted curve, and the two-orbit computation of @prop:coble-root-orbits-cusp-five decides the $T_\Co$-root orbit question. The marked-root boundary Torelli assertion is refuted by @ex:coble-no-moduli-loss-counterexample, but this does not alter the settled contracted-curve question of @prop:coble-marking-class-is-heegner.
:::

::: {.remark #rmk:coble-marking-conventions title="Two marking conventions, and where the marked-root statement has content"}

The two readings of the preceding remark are two conventions for what a marking is, and each one leaves a different statement.

**The Coble convention.** A marking identifies the transcendental lattice of the resolved K3 cover with $T_\Co = \delta^{\perp\ten}$, and markings are considered modulo $R_{\gent}$: this is the full restricted stabilizer of @def:gamma-co-groups(4); its component-preserving subgroup is the actual degree-two monodromy by @thm:gamma-co-is-the-stack-monodromy. There the marked root is the single class $[\pm\delta]$ (@prop:coble-marking-class-is-heegner(3)), so the hypothesis of the marked-root statement is not met and the statement holds.

**The Enriques convention.** The marking is taken on the ambient Enriques lattice, so markings are considered modulo $\gent$; the marked root is then $[h\delta]$ for the marking $h$, and by @thm:coble-cusp-admissibility(1) the values at a marked cusp are exactly its admissible roots. On this convention the marked root is data of the marking, so the separation statement is a statement about the forgetful map from markings to stable pairs and not about curves on $\bar S$.

**Where the content is decided.** On the Coble convention the statement is a corollary of @prop:coble-marking-class-is-heegner and is settled. On the Enriques convention the semitoroidal compactification of $\bD(T_\Co)/\Gamma_{\Co,2}$ has boundary data determined by its semifan, so it does not follow merely from inequivalence of decorated roots that their images are distinct. The explicit @ex:coble-no-moduli-loss-counterexample now shows that the forgetful map from markings to stable pairs is not injective and that the marked-root boundary Torelli assertion is false. The normalized arithmetic restriction of research#739 is independent of that assertion.
What this page carries of the root comparison is the definition of the root (@def:coble-marked-root), the proof that it is $[\pm\delta]$ in the Coble convention (@prop:coble-marking-class-is-heegner), the exact orbit calculation of @prop:coble-root-orbits-cusp-five, and the stable-pair counterexample below.

:::

::: {.lemma #lem:coble-root-separation-transport title="Root separation transports along an identification that preserves the marked side"}

Let $\Gamma\definedas\Gamma_{\Co,2}$, $F\definedas\bD(T_\Co)/\Gamma$ (@def:gamma-co-groups(5)), and let $\semitorcpt{F}$ be a semitoroidal compactification of $F$ (@def:semitoroidal-compactification).
Let $\pi$ send a marked degeneration at a marked cusp to its boundary point in $\semitorcpt{F}$, and let $\pi^{K}$ send it to its point of the KSBA boundary.
Suppose:

1. $\pi$ is well defined, and two marked degenerations have the same image in $\semitorcpt{F}$ exactly when their markings differ by an element of $\Gamma$;
2. the marked root of a marked degeneration is a function of the marking modulo $\Gamma$ (@def:coble-marked-root);
3. after normalization of $\ksbacpt{\fco}$ there is an isomorphism $\varphi\colon\ksbacpt{\fco}\to\semitorcpt{F}$ with $\varphi\circ\pi^{K} = \pi$.

Then two marked degenerations at a marked cusp whose marked roots lie in different $\Gamma$-orbits are not identified in the KSBA boundary.
:::

::: {.proof}

By (2) the marked root is constant on the fibres of $\pi$, so marked roots in different $\Gamma$-orbits put the two degenerations in different fibres of $\pi$; by (1) their images in $\semitorcpt{F}$ differ; by (3), an isomorphism commuting with the forgetful maps, their images in $\ksbacpt{\fco}$ differ.
:::

::: {.remark #rmk:coble-transport-hypotheses title="The transport lemma's actual hypotheses"}

The transport lemma @lem:coble-root-separation-transport is conditional. Its hypothesis (1) is **not** a consequence of the construction of a semitoroidal compactification: the latter quotients boundary data determined by its semifan and does not a priori retain an independently chosen root decoration. In particular the Baily--Borel quotient has a single point for each isotropic-line orbit, and at the fixed cusp $\eta_5$ the two distinct marked-root orbits of @prop:coble-root-orbits-cusp-five map to the same unmarked zero-cusp. Distinct root orbits do not by themselves imply different points of a finer compactification either. The cone equality of @thm:face-irrelevant-marking(3) further shows why one cannot infer such separation from a face of the restricted semifan. One needs a construction of the decorated boundary map and a proof that its root datum is determined by its image. Hypothesis (2) holds for the root as a decoration on its own quotient; it does not assert that the unmarked KSBA object determines that decoration. Hypothesis (3) is the comparison of compactifications compatible with the actual families, not just an abstract isomorphism of spaces (research#650). Neither (1) nor (3) is supplied by the arithmetic monodromy theorem.
:::

::: {.remark #rmk:coble-transport-failure title="The unpolarized arithmetic quotient forgets the additional polarization data"}

The actual groups of @def:coble-family-unpolarized(3) and @def:coble-family-degree-two satisfy $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T)\subset\Gamma_\Co=\Orth^+(T)$ by @thm:gamma-co-is-the-stack-monodromy. Their arithmetic forgetful map has generic degree $67\,456$, and the four polarized zero-cusps map to the single unpolarized zero-cusp. This follows from the integral orbit theorems, not a claim about stable pairs. The transposition of the two roots in the full orthogonal group recorded in `computations/reports/coble_760-witness-12-13-run.txt` does not preserve the required marked discriminant blocks; it cannot be used to identify the polarized markings. No assertion that a particular KSBA compactification separates the two decorated root orbits is justified by either group identification.
:::


::: {.example #ex:coble-no-moduli-loss-counterexample title="One cusp-five stable pair has marked roots in different arithmetic orbits"}

Let $\xi$ be the AEGS cusp-five degeneration of @ex:ias-cusp-five-stable-limit, and choose an Enriques marking $h_0$ with $h_0\delta=r_{12}$. By @thm:b2-zero-cusps and @thm:cusp-diagram-tco(1), there is $a\in\Gamma_{\En,2}$ with $a r_{12}=r_{13}$, and both this transporter and $h_0$ may be chosen to preserve $\ZZ\eta_5$. Put $h_1=a\circ h_0$. The marked degenerations $(\xi,h_0)$ and $(\xi,h_1)$ have the same cusp and exactly the same KSBA stable pair, but their marked $T_\Co$-roots are $r_{12}$ and $r_{13}$, which lie in different $\Gamma_{\Co,2}$-orbits.

Consequently the identity isomorphism of stable pairs does not induce an element of $\Gamma_{\Co,2}$ carrying one marked root to the other. The stable-pair injection formerly asserted by `conj:no_moduli_loss` and the forward implication of its boundary Torelli formulation are false. A decorated comparison retaining these as distinct boundary data therefore cannot be identified with the unnormalized KSBA moduli boundary of stable pairs. This does not affect the normalized-closure theorem @cor:coble-polarized-semitoroidal-closures or address #671 Target B.
:::

::: {.proof}
- **<1>1. Both markings are legitimate.** The pair-normalization of @thm:b2-zero-cusps and the unique Coble $0$-cusp over Sterk's cusp five in @thm:cusp-diagram-tco(1) put $(\eta_5,\delta)$, $(\eta_5,r_{12})$ and $(\eta_5,r_{13})$ in one $\Gamma_{\En,2}$-orbit. Hence $h_0$ and $a$ can be chosen with the stated root actions and with both preserving $\ZZ\eta_5$. AEGS Definition 2.6 defines $\Gamma_{\En,2}$ precisely as the restrictions of K3 isometries commuting with the Enriques involution and fixing the degree-two polarization, so composition by $a$ preserves every degree-two marking compatibility condition. No isometry outside $\Gamma_{\En,2}$ is used, and no normalized-closure theorem is invoked.

- **<1>2. The underlying stable pair and vanishing class are unchanged.** AEGS Example 4.14 supplies the K3 Kulikov model, the Enriques dlt quotient and the stable contraction, as summarized by @ex:ias-cusp-five-stable-limit. The folded labels $12$ and $13$ both have zero monodromy coordinate, so both root conditions are compatible with that model. The second marked root is $h_1\delta=a(h_0\delta)=r_{13}$, and
  $$
  h_1^{-1}(r_{13})=(a\circ h_0)^{-1}(r_{13})=h_0^{-1}(r_{12}).
  $$
  Thus both markings represent the same actual vanishing class. The K3 family, Enriques dlt quotient and KSBA stable pair are unchanged; only the permitted target marking has changed.

- **<1>3. No element of the actual $\Gamma_{\Co,2}$ carries $r_{12}$ to $r_{13}$.** Projection to $W=A_{U(2)}$ gives
  $$
  q_W(r_{12}/2)=1,\qquad q_W(r_{13}/2)=0,\qquad (\eta_5/2)|_W=0.
  $$
  Here $q_W(x,y)=xy$ over $\mathbb F_2$. Every element of $R_{\gent}$ preserves $W$ and $q_W$, so the same is true for the actual $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$. Signs vanish in the exponent-two discriminant group, and cusp translations do not change the last displayed zero projection. Thus $r_{12}$ and $r_{13}$ have different $\Gamma_{\Co,2}$-orbits, as independently certified by exact computation in `computations/reports/coble_650-cusp-five-marking-audit.py` and by @prop:coble-root-orbits-cusp-five.

- **<1>4. Q.E.D.** Steps <1>1 and <1>2 give two permitted decorations with exactly the same stable pair, and <1>3 distinguishes their root orbits. The common cone @thm:face-irrelevant-marking(3) is not used as a substitute for the actual stable pair: it is unchanged along with the fibre itself.
:::

::: {.example #ex:coble-reverse-marked-root-fails title="Root transport does not imply stable-pair isomorphism"}
There are two actual Type II degenerations $\xi_A,\xi_B$ of degree-two Coble pairs in the marked cusp-five chart with the same additional $T_\Co$-root decoration $r_{12}$ -- literally, not merely in one $\Gamma_{\Co,2}$-orbit -- but with nonisomorphic stable pairs. Their stable component types are respectively $\widetilde C_6+\widetilde C_2$ and $\widetilde C_4+\widetilde C_4$. The identity of $\Gamma_{\Co,2}$ therefore transports the first marked root to the second without giving an isomorphism of the stable pairs. Thus the converse of the failed forward marked-root implication is also false at cusp $5$.
:::

::: {.proof}
- **<1>1. The two Type II directions.** Set $\eta=\eta_5$ and use the cusp-five roots of @prop:coble-root-orbits-cusp-five, with $r_{11}=-\delta$. The two primitive vectors
  $$
  \begin{aligned}
  \lambda_A&=r_1+r_2+r_3+r_4+r_{10}+r_{11}+r_{12},\\
  \lambda_B&=r_1+r_2+r_{10}+r_{11}+r_{14}
  \end{aligned}
  $$
  are the isotropic radicals of two maximal parabolic configurations. Their ordered pairings with $r_1,\ldots,r_{14}$ are respectively
  $$
  (0,0,0,0,2,0,0,2,4,0,0,0,0,2),\qquad
  (0,0,2,0,0,0,2,2,2,0,0,0,0,0).
  $$
  Hence each vector lies in $\delta^\perp\cap r_{12}^\perp$. The corresponding relevant affine components are
  $$
  \widetilde C_6[1,2,3,4,10,11,12]+\widetilde C_2[6,7,13],
  \qquad
  \widetilde C_4[1,2,10,11,14]+\widetilde C_4[4,5,6,12,13].
  $$
  Each component contains a relevant vertex, so both rays survive the coarsening determined by @prop:fen2-stable-limit-strata(1). All thirteen maximal parabolic subdiagrams and their survival counts are checked exactly in `computations/reports/coble_650-cusp-five-typeii-rays.py` and its committed run file.

- **<1>2. Actual stable degenerations.** Put
  $$
  f_0=\frac{e+f}{4}-\frac{\eta}{16},\qquad
  f_0^2=0,\quad (f_0,\eta)=1,\quad f_0\cdot\delta=0.
  $$
  For $*\in\{A,B\}$, choose a positive integer $m_*$ such that $m_*\lambda_*$ represents a class in the unipotent translation lattice at $\eta$, and take the tube period arc
  $$
  z_*(t)=z_*^0+\frac{\log t}{2\pi i}m_*\lambda_*,\qquad
  \Omega_*(t)=f_0+z_*(t)-\tfrac12(z_*(t),z_*(t))\eta .
  $$
  Choose $z_*^0$ generically with imaginary part in the open positive cone. Then $\Omega_*(t)^2=0$, $(\Omega_*(t),\eta)=1$, and $(\Omega_*(t),\overline{\Omega_*(t)})>0$ for all sufficiently small $t\ne0$, so this is a genuine period point. Its leading nilpotent direction is isotropic, and its limiting isotropic plane is $\langle\eta,\lambda_*\rangle$, not merely the original cusp line. A toroidal refinement therefore gives a limit in the open stratum of the corresponding Type II ray.

  The actual degree-two Coble period locus contains a dense algebraic open of the full Heegner quotient (@prop:coble-polarized-actual-period-loci), and its normalized closure is the restricted semitoroidal compactification (@cor:coble-polarized-semitoroidal-closures). The open choice of $z_*^0$ keeps the punctured arc in that actual locus and away from lower boundary strata. Stable reduction after a finite base change, or equivalently pullback of the AEGS stable family through this arc and separatedness, produces an actual degeneration $\xi_*$ with the central pair classified by that normalized boundary arc [@AEGS25, Thm. 5.9, printed pp. 611--612]. No direct regular Coble action or a normal form on a direct Coble Kulikov model is asserted.

- **<1>3. The same permitted decoration and the nonisomorphism.** The permitted marking $h_0$ with $h_0\delta=r_{12}$ of @ex:coble-no-moduli-loss-counterexample may be used unchanged on both degenerations, without altering either family or central pair. Both additional root decorations are the same class $r_{12}$, and both monodromy directions satisfy $\lambda_*\cdot r_{12}=0$. Thus $\operatorname{id}_{T_\Co}\in\Gamma_{\Co,2}$ transports one decoration to the other. This is boundary decoration and wall incidence, not a second persistent nodal class on a smooth Coble K3 cover.

  On the other hand, Type II divisor models carry the Enriques involution, their KSBA limits are computed by the relative Proj of the half-divisor model, and their actual component types are the relevant components of the maximal parabolic subdiagram [@AEGS25, Cor. 4.9 and §7.4, printed p. 622]. Hence $\xi_A$ has component types $\widetilde C_6,\widetilde C_2$, whereas $\xi_B$ has two components of type $\widetilde C_4$. The ABCDE surfaces distinguish these by their normalized components, their non-klt loci and their boundary and ramification configurations [@AEGS25, §7.4 and §6.5, printed pp. 617--618, 622]. Consequently the two actual central pairs are nonisomorphic.

- **<1>4. Q.E.D.** The identity transports the common $r_{12}$ decoration, but no isomorphism of stable pairs exists because the stable component types differ. Neither cone equality nor inequality of normalized coarse points substitutes for the componentwise comparison. This settles the reverse marked-root implication negatively; it does not affect the normalized restriction or supply the direct normal forms required by @prob:restricted-semifan.
:::

::: {.theorem #thm:no-moduli-loss title="The arithmetic marked-root quotient at the marked cusps"}

For the marked cusp $[I]$ use the admissible $T_\Co$-roots of @thm:face-irrelevant-marking(2), with their cusp-quotient classes, and the action of the stabilizer of its isotropic line in the actual degree-two monodromy group. At cusp $2$ no such root exists, the marking line being a different class. At cusps $3$ and $4$ there is one indicated root each. At cusp $5$ the three indicated roots give exactly two orbit classes $\{12\}$ and $\{13,14\}$. These are distinct elements of the quotient of the **decorated** cusp data, not distinct points of the unmarked Baily--Borel zero-cusp.

:::

::: {.proof}
The enumerated admissible roots are @prop:marking-line-no-coble-lift and @thm:face-irrelevant-marking(2). For the three at cusp $5$, @prop:coble-root-orbits-cusp-five proves the invariant and transporter even modulo cusp translations, and @thm:gamma-co-is-the-stack-monodromy identifies the acting group. The construction of the decorated orbit set is precisely the equivalence relation just calculated. Forgetting the root maps both classes to the fixed isotropic-line orbit, which is one Baily--Borel zero-cusp; a root decoration is not a coordinate on that zero-cusp.
:::

The arithmetic quotient theorem does not imply separation of stable pairs, and @ex:coble-no-moduli-loss-counterexample proves that the geometric conjecture is false. The contracted curve alone recovers $[\pm\delta]$, not either of the other root classes, by @prop:coble-marking-class-is-heegner. The identical cone in @thm:face-irrelevant-marking(3) is not an isomorphism of stable pairs; instead, the counterexample keeps one actual fibre and changes only its permitted marking.


::: {.remark #rmk:cusp-five-stable-pairs title="The decorated root orbits are not separated by the KSBA stable pair"}
The decorations $12$ and $13$ are realized by the two permitted markings of the AEGS cusp-five degeneration in @ex:coble-no-moduli-loss-counterexample. Their KSBA stable pairs are not merely isomorphic: they are exactly the same. The independence of the two arithmetic orbits in @prop:coble-root-orbits-cusp-five is therefore a distinction of decorations, not of KSBA points. Conversely, @ex:coble-reverse-marked-root-fails realizes the same $r_{12}$ decoration on two Type II pairs with different stable component types; even identity transport of the decoration does not recover stable-pair isomorphism. These are statements about actual stable pairs, not about the combinatorial instructions that may determine a common stratum.
:::

::: {.proposition #prop:coble-root-orbits-cusp-five title="The two marked cusp-five root orbits, by an invariant of the entire arithmetic group"}

Use the marked lattice of @prop:gamma-co-images(3), $T_\En=U\perp U(2)\perp E_8(2)$, with bases $e,f$, $e',f'$ and the numbered negative $E_8$ simple roots, in the Cartan convention of the root-vector calculation `computations/reports/coble_759-lift-1314.py` for [@Ste91, (4.3.9), printed p. 24, Fig. 12]. Set $\delta=e-f$, $T=T_\Co=\delta^\perp$, and let $\eta=\eta_5$ be the primitive cusp representative. On the three printed admissible $T$-roots $r_{12},r_{13},r_{14}$, the orbits for $R_{\gent}$ are $\{12\}$ and $\{13,14\}$, for exact vector transport as well as transport of their classes up to sign in $\eta^\perp/\ZZ\eta$ by the stabilizer of the cusp line. The same partition holds for $R_{\gent}\cap\Orth^+(T)$, hence for the actual $\Gamma_{\Co,2}$ by @thm:gamma-co-is-the-stack-monodromy.

:::

::: {.proof}

**The exact coordinates and the invariant.** In the above basis (column vectors), the cusp vector and the three root vectors are
$$
\begin{aligned}
\eta&=(2,2,0,0,-4,-5,-7,-10,-8,-6,-4,-2)^t,\\
r_{12}&=(1,1,3,3,-2,1,2,2,1,0,0,0)^t,\\
r_{13}&=(1,1,3,4,-2,2,3,4,3,2,1,0)^t,\\
r_{14}&=(1,1,2,3,-2,0,1,0,0,0,0,0)^t.
\end{aligned}
$$
These are the same marked coordinates as the earlier root calculation: writing $C$ for the $E_8$ Cartan matrix, $a_i$ for the simple-root columns and $\bar a_i=-\sum_j(C^{-1})_{ji}a_j$, one has $\eta=2e+2f+\bar a_1$. In the changed basis $\tilde e=e+e'+f'-a_1$, $\tilde f=f+e'+f'-a_1$, $\tilde a=(e'-f',a_2,f'+a_3,a_4,\ldots,a_8)$, the three roots are respectively $\tilde e+\tilde f+\overline{\tilde a}_6-\overline{\tilde a}_3$, $\tilde e+\tilde f+\overline{\tilde a}_1+\overline{\tilde a}_8-\overline{\tilde a}_3$, and $\tilde e+\tilde f+\tilde a_3$. Here $\overline{\tilde a}_i$ is twice the dual of $\tilde a_i$ for the restricted bilinear form (its sign agrees with the negative-definite Gram matrix). The coordinate equalities, primitivity, $\eta^2=0$, $r_j^2=-2$, and all pairings with $\delta$ and $\eta$ are checked by exact assertions in `computations/reports/coble_759-cusp5-discriminant-and-orientation.py`, with the passing output in `coble_759-cusp5-discriminant-and-orientation-run.txt`.

The lattice $T=\ZZ(e+f)\perp U(2)\perp E_8(2)$ is twice a unimodular integral lattice. Thus $v\mapsto[v/2]$ is defined for every $v\in T$, and the projection of this class to the marked summand $W=A_{U(2)}$ has coordinates $(v_{e'}\bmod2,v_{f'}\bmod2)$ in the basis $[e'/2],[f'/2]$. The quadratic form on $W$ is $q_W(x,y)=xy\in\mathbb F_2$. For an element of $R_{\gent}=\bar\rho^{-1}(P)$ the discriminant action preserves $W$ and its orthogonal complement by @prop:gamma-co-images(3); the projection commutes with this action, and $q_W$ is invariant. The four projection values for $\eta,r_{12},r_{13},r_{14}$ are $(0,0),(1,1),(1,0),(0,1)$, respectively. Hence $q_W$ is $1$ on $r_{12}/2$ and $0$ on both other divided root classes. This proves that **no** element of $R_{\gent}$ carries $r_{12}$ to $r_{13}$ or $r_{14}$. It proves more: even a target $\pm r_j+k\eta$ with $j\in\{13,14\}$ and any integer $k$ has the same singular projection, because signs disappear in the exponent-two discriminant group and $\eta/2$ projects to zero. This excludes every transporter of the cusp-quotient classes by an element preserving the cusp line. It does not need a generating set of an indefinite root stabilizer.

**The positive witness.** Use the following integral matrix $A$ in the same basis; the displayed rows are its rows, not its images of basis vectors:
$$
A=\begin{pmatrix}
1&0&0&0&0&0&0&0&0&0&0&0\\
0&1&0&0&0&0&0&0&0&0&0&0\\
0&0&4&3&6&-2&-2&0&0&0&0&0\\
0&0&3&4&6&-2&-2&0&0&0&0&0\\
0&0&0&0&1&0&0&0&0&0&0&0\\
0&0&6&6&12&-3&-4&0&0&0&0&0\\
0&0&6&6&12&-4&-3&0&0&0&0&0\\
0&0&10&10&20&-6&-6&0&0&0&0&1\\
0&0&8&8&16&-5&-5&0&0&0&1&0\\
0&0&6&6&12&-4&-4&0&0&1&0&0\\
0&0&4&4&8&-3&-3&0&1&0&0&0\\
0&0&2&2&4&-2&-2&1&0&0&0&0
\end{pmatrix}.
$$
With $G=U\perp 2U\perp(-2C)$, direct multiplication gives $A^tGA=G$, $A^2=1$, $A\delta=\delta$, $A\eta=\eta$, and $Ar_{13}=r_{14}$, $Ar_{14}=r_{13}$. These equalities are also asserted by the certificate above, which checks its action on all fourteen labelled roots. The matrix has zero entries modulo $2$ in both off-diagonal blocks connecting $U(2)$ and $E_8(2)$, and fixes $e,f$. Since $U$ is unimodular and the other summands are twice unimodular, their discriminant classes are the half-basis classes modulo the corresponding integral lattice. It follows that the discriminant action preserves both marked summands, so $A\in\gent$ by @prop:sterk-group-identification(2), and its restriction to $T$ lies in $R_{\gent}$.

The vectors $p=e+f$ and $q=(0,0,5,3,0,6,6,10,8,6,4,2)^t$ lie in $T$, have pairings $p^2=2$, $q^2=12$, $(p,q)=0$, and satisfy $Ap=p$, $Aq=q$ (again exact multiplication). The oriented positive plane they span is fixed pointwise. Therefore the restriction preserves each component of the type IV period domain: the period line spanned by $p/\sqrt{2}+iq/\sqrt{12}$, and its conjugate, are fixed. Thus $A|_T\in R_{\gent}\cap\Orth^+(T)$. This same witness fixes the cusp and interchanges the two exact vectors, hence also the cusp-quotient classes. Combined with the invariant this proves the complete stated partition. The equality with the actual polarized monodromy group uses @thm:gamma-co-is-the-stack-monodromy, not just the full arithmetic stabilizer.

This supersedes the negative searches in `coble_759-gamma-co-2-orbit-1213-run.txt` and `coble_759-class-reading-1213-run.txt` as proofs of separation: those searches required an independently complete provider stabilizer family (sage-extensions#603), whereas the invariant is preserved by the entire prescribed group. The exact positive witness is likewise independent of the provider. No conclusion about isomorphism of KSBA stable pairs follows from the root partition alone.
:::


::: {.warning #warn:no-moduli-loss-vacuity title="The withdrawn vacuity argument, and what became of it"}

An earlier version of this page carried, until `bdb78a77ce`, a theorem `thm:no-moduli-loss-vacuous` stating that the three admissible roots at cusp $5$ are pairwise $\Gamma_{\Co,2}$-equivalent and that @thm:no-moduli-loss therefore holds vacuously.
That argument is withdrawn.
It rested on two integral isometries of $\ten$ fixing $\delta$ and $\eta_5$, and being an isometry of $\ten$ is not the same as lying in $\gent$: $R_{\gent}$ is the image of $\Stab_{\gent}(\delta)$, and $\gent$ is the summand-preserving subgroup of $O(\ten)$ ([@AEGS25, Def. 2.6], [@Ste91, Prop. 2.7]), which the proof of @prop:gamma-co-images on this page states.
Of the two witnesses only the $13\leftrightarrow14$ one preserves the two summands of $A_{\ten}$; the $12\leftrightarrow13$ one does not, so it proves an $O(\ten)$-orbit and neither an $R_{\gent}$-orbit nor a $\Gamma_{\Co,2}$-orbit (`computations/reports/coble_760-gent-membership-run.txt`).
The pair $(12,13)$ is decided in the other direction: no element of $\Gamma_{\Co,2}$ carries $r_{12}$ to $r_{13}$ (@prop:coble-root-orbits-cusp-five), so the three roots are two $R_{\gent}$-orbits, and $12$ and $13$ are separated under $\Gamma_{\Co,2}$ as well (@prop:coble-root-orbits-cusp-five). The premise the withdrawn argument needed is therefore not merely unproved but false, and the hypothesis of @thm:no-moduli-loss is met at cusp $5$.
:::

## Boundary cusp data

::: {.proposition #prop:coble-isotropic-even-in-ten title="Isotropic vectors of $T_\Co$ have even divisibility in $\ten$"}

Let $\eta \colon T_\Co \injects \ten$ be the primitive embedding of @lem:primitive_embedding_eta.
For every isotropic $e \in T_\Co$, every value $\eta(e) \cdot x$ with $x \in \ten$ is even.
Hence, for $e$ primitive and nonzero, $\divisibility_{\ten}(\eta(e))$ is even, and the line $\ZZ\eta(e)$ lies in the $0$-cusp $(10,8,0)_1$ of $F^K_{\En}$.
:::

::: {.proof}

By @cor:eta-is-heegner-complement, $\eta(T_\Co) = \ZZ\zeta \oplus U(2) \oplus E_8(2)$ inside $\ten = U \oplus U(2) \oplus E_8(2)$, with $U = \ZZ u \oplus \ZZ w$ and $\zeta = u + w$.
Write $\eta(e) = a\zeta + y$ with $a \in \ZZ$ and $y \in U(2) \oplus E_8(2) = E_{10}(2)$.
The lattice $E_{10}$ is even, so $y^2 \in 4\ZZ$.
From $0 = \eta(e)^2 = 2a^2 + y^2$ it follows that $a^2$ is even, so $a$ is even.
Now $\eta(e) \cdot u = \eta(e) \cdot w = a$, and $\eta(e) \cdot z = y \cdot z \in 2\ZZ$ for $z \in E_{10}(2)$.
These vectors span $\ten$, so every value $\eta(e) \cdot x$ is even.

For $e$ primitive and nonzero, $\eta(e)$ is primitive and isotropic in $\ten$, and its divisibility is even.
The two $0$-cusps of $F^K_{\En}$ are distinguished by the divisibility $1$ or $2$ of a primitive isotropic vector (@def:isotropic-subspace) [@AEGS25, §3.2].
By @thm:cusp_correspondence the vector $\eta(v_1)$ has divisibility $2$ and boundary lattice $(10,8,0)_1$.
So the divisibility-two $0$-cusp is $(10,8,0)_1$, and $\ZZ\eta(e)$ lies in it.
:::

::: {.theorem #thm:coble-cusp-admissibility title="The admissibility test for Coble roots at a cusp"}

Let $\delta\in\ten$ be the $(-2)$ vector of @lem:coble-heegner-vector, so that $\delta^{\perp\ten} = T_\Co$.
For a primitive isotropic line $I = \ZZ e$ and a primitive totally isotropic plane $J$ of $\ten$, write $K_I = e^{\perp\ten}/\ZZ e$ and $K_J = J^{\perp\ten}/J$ for the boundary lattices of @prop:sterk-cusp-quotients.
A **marked $0$-cusp** is a $\gent$-orbit of a pair $(I, r)$ with $r$ a root of $K_I$; a **marked $1$-cusp** is a $\gent$-orbit of a pair $(J, r)$ with $r$ a root of $K_J$; $(I, r)$ is **incident** to $(J, r)$ when $I \subset J$ and the two roots have a common lift $\alpha\in J^{\perp\ten}$, whose images in $K_I$ and $K_J$ are the two roots.
Call the pair **admissible** when some lift of $r$ in $I^{\perp\ten}$, respectively $J^{\perp\ten}$, lies in the $\gent$-orbit of the Coble root $\delta$.

1. **The test.** $(I, r)$, respectively $(J, r)$, is admissible if and only if $r^2 = -2$.
   Then every lift is a $(-2)$ vector of $\ten$ orthogonal to $I$, respectively $J$, the reflection in every lift lies in $\gent$, and the pair is $\gent$-equivalent to one marked by $\delta$ itself.
2. **The $0$-cusps.** A $0$-cusp carries a marking if and only if its boundary lattice contains a class of square $-2$.
   The marked cusps are exactly Sterk's cusps $2,3,4,5$; his representatives $\eta_2,\dots,\eta_5$ are orthogonal to $\delta$, so $\delta$ itself is a lift at each of the four, and among his printed simple systems (@def:weyl-chamber) the admissible roots are exactly the white nodes: cusp $2$: his root $10$; cusp $3$: his roots $8$ and $12$; cusp $4$: his roots $8$ and $10$; cusp $5$: his roots $11$--$14$.
   His roots $10$, $8$, $8$ and $11$ are $\pm\delta$.
3. **The $1$-cusps.** A $1$-cusp carries a marking if and only if $J^{\perp\ten}$ contains a $(-2)$ vector of $\ten$, if and only if some $\gent$-translate of the plane lies in $T_\Co$.
   The four $1$-cusps whose closures contain cusp $1$ --- those of types $\{1,2\}$, $\{1,3\}$, $\{1,4\}$, $\{1,5\}$ in the type notation of [@Ste91, §4.3.15, printed p. 26] --- carry none; the remaining five, of types $\{2,4,5\}$, $\{3,4\}$, $\{3,5\}$, $\{4,5\}$ and $\{5,5\}$, each carry markings, and each has exactly $16$ classes of square $-2$ in its boundary lattice.
4. **Preservation along incidences.** If $(I, r)$ is incident to $(J, r)$, then $(I, r)$ is admissible exactly when $(J, r)$ is.
   An admissible pair at a $0$-cusp extends to an admissible pair at an incident $1$-cusp if and only if that $1$-cusp carries a marking, so the extension fails exactly along the four incidences from a marked cusp $x\in\{2,3,4,5\}$ to the $1$-cusp of type $\{1,x\}$.
   In particular the test is **not** preserved along the incidence at Sterk's cusp $3$ to the $1$-cusp $\{1,3\}$, and along the incidence at cusp $5$ to the $1$-cusp $\{1,5\}$.
:::

::: {.proof}

**(1).** Let $I = \ZZ e$ and let $\alpha\in e^{\perp\ten}$ be a lift of $r$.
Every lift is $\alpha + ke$ with $k\in\ZZ$, and $(\alpha + ke)^2 = \alpha^2$ because $\alpha\perp e$ and $e^2 = 0$; so the square of every lift equals $r^2$, and the same argument applies at a plane $J$, whose radical $J$ pairs trivially with $J^{\perp\ten}$.
If $r^2 = -2$, then $\alpha$ is a $(-2)$ vector of $\ten$, and by @cor:coble-root-orbit-unique(1) there is $g\in\gent$ with $g(\delta) = \alpha$, so some lift of $r$ lies in the $\gent$-orbit of $\delta$.
Conversely, if a lift equals $g(\delta)$, then $r^2 = \delta^2 = -2$.
For the reflection: a $(-2)$ vector $\alpha$ of $\ten$ has $s_\alpha(x) = x + (x, \alpha)\alpha$ for every $x$ of the dual lattice $\ten^*$, and $(x,\alpha)\in\ZZ$, so $s_\alpha$ maps every class of $A_{\ten} = \ten^*/\ten$ to itself; hence $s_\alpha$ lies in the discriminant kernel, which is contained in $\gent$ by @prop:sterk-group-identification(2).
This holds for every lift of $r$, each of which is again a $(-2)$ vector by the first paragraph; in contrast to the $(-4)$ roots, no discriminant condition on a lift intervenes (@lem:sterk-reflection-lift-criterion(3)).
Finally, if $g(\delta) = \alpha\perp e$, then $g^{-1}$ carries the pair $(I, r)$ to the pair $(\ZZ g^{-1}(e), \bar\delta)$, where $\bar\delta$ is the image of $\delta$ in $g^{-1}(e)^{\perp\ten}/\ZZ g^{-1}(e)$ and $g^{-1}(e)$ is an isotropic vector (@def:isotropic-subspace) of $T_\Co$.

**(2).** A $0$-cusp $[I]$ carries a marking exactly when some root $r$ of $K_I$ has $r^2 = -2$: such an $r$ is admissible by (1), and an admissible $r$ has that square.
For cusp $1$, @prop:sterk-cusp-quotients gives $K_{\eta_1} \cong U(2)\oplus E_8(2)$, in which every square is a multiple of $4$: a vector $ae'+bf'$ of the $U(2)$ summand has square $4ab$, and the $E_8(2)$ summand is twice an even lattice.
So cusp $1$ carries no marking.
For cusps $2$--$5$ the pairing $\delta\cdot\eta_j$ decides.
Write $\ten$ in the basis $e, f, e', f', \alpha_1,\dots,\alpha_8$ of @prop:sterk-cusp-quotients, so that $u = e$, $w = f$, $\delta = u - w$, and $\bar\alpha_i$ is the dual basis of the $E_8(2)$ summand.
Each of $\eta_2 = e'$, $\eta_3 = e'+f'+\bar\alpha_8$ and $\eta_4 = 2e'+f'+\bar\alpha_1$ lies in the $U(2)\oplus E_8(2)$ summand, on which $\delta$ vanishes, and $\eta_5 = 2e+2f+\bar\alpha_1$ has $U$-part $2u+2w$ with $\delta\cdot(2u+2w) = -2+2 = 0$ and $E_8(2)$-part on which $\delta$ vanishes.
So $\delta\perp\eta_j$ for $j = 2,\dots,5$, the image of $\delta$ in $K_{\eta_j}$ is a root of square $-2$, and $\delta$ itself marks the cusp; cusp $1$ is excluded by the lattice type just given, so the marked cusps are exactly $2,3,4,5$ [@Ste91, Prop. 4.2.3, printed p. 16].
The inventory of the admissible printed roots, with the identifications of the white nodes with $\pm\delta$, is the first half of `computations/reports/coble_cusp-admissibility-run.txt`, which also verifies that the reflection in every lift $r + k\eta_j$, $-6\leq k\leq 6$, of every white node lies in $\gent$.

**(3).** The first equivalence repeats the argument of (2) at a plane: a marking exists exactly when some root of $K_J$ has square $-2$, and the classes of square $-2$ of $K_J$ are exactly the images of the $(-2)$ vectors of $\ten$ in $J^{\perp\ten}$, because every lift of such a class lies in $J^{\perp\ten}$ with the same square.
For the second equivalence, if $[J]$ carries a marking with lift $\alpha = g(\delta)$, then $\delta\perp g(J)$, so the translate $g(J)$ lies in $\delta^{\perp\ten} = T_\Co$; conversely a translate contained in $T_\Co$ is orthogonal to $\delta$, and $\delta$ is a $(-2)$ vector.
For the exclusion of the four types containing $1$: if some translate $g(J)$ lies in $T_\Co$, then every primitive isotropic line of $g(J)$ lies in $T_\Co$ and has even divisibility in $\ten$ by @prop:coble-isotropic-even-in-ten, so no line of the plane represents cusp $1$, and the type of the plane in the notation of [@Ste91, §4.3.15, printed p. 26] avoids $1$.
The four $1$-cusps whose closures contain cusp $1$ are exactly the four of Sterk's first kind, built from two inequivalent isotropic vectors [@Ste91, §4.3.16, printed p. 27], and they are of types $\{1,2\}$, $\{1,3\}$, $\{1,4\}$, $\{1,5\}$: cusp $1$ is incident with four $1$-cusps [@AEGS25, Lemma 5.2, printed p. 610], all of the first kind, since none of the five remaining types listed at [@Ste91, §4.3.17, printed p. 28] contains $1$, and the four first-kind types are then forced by the incidence counts $4,2,3,4,5$.
The verdicts, the counts of $16$ classes of square $-2$, and explicit $(-2)$ vectors in $J^{\perp\ten}$ witnessing them, are the second half of `computations/reports/coble_cusp-admissibility-run.txt`: the maximal parabolic subdiagrams (@def:parabolic-subdiagram) of Sterk's five printed diagrams, with their radicals saturated to planes, realize exactly the nine $1$-cusps of the diagram of [@Ste91, §4.4, Fig. 14, printed p. 28], with the incidences that figure shows, and the count of square-$(-2)$ classes is the same for every representative of a given type.
At each of the five second-kind types the transcript exhibits a printed parabolic subdiagram (@def:elliptic-subdiagram) whose radical is orthogonal to $\delta$, so that the plane of Sterk's representative and that radical lies in $T_\Co$ and is marked by $\delta$ itself.

**(4).** If $(I, r)$ is incident to $(J, r)$ with common lift $\alpha$, then $(I, r)$ is admissible exactly when $r^2 = -2$ exactly when $(J, r)$ is, by (1).
For the extension statement, let $[I]$ be a marked $0$-cusp, so that after applying an element of $\gent$ the line is spanned by an isotropic vector $e$ of $T_\Co$ and the marking is by $\delta$; let $[J]$ be incident to $[I]$.
If some representative $J'$ of $[J]$ lies in $T_\Co$ and contains a vector of the class of $[I]$, then $I' \subset J' \subset T_\Co$ with $\delta\perp J'$, and the pair $(I', \bar\delta)$ is incident to the admissible pair $(J', \bar\delta)$.
Such a $J'$ exists exactly when $[J]$ carries a marking, by (3), and the class of $[I]$ occurs among the lines of $J'$ because the type of $J'$ is the type of $[J]$.
Conversely, if an admissible pair at $[I]$ is incident to a pair at $[J]$, then that pair is admissible by the first sentence, so $[J]$ carries a marking.
The four failures are read off the cusp diagram: each marked cusp $x\in\{2,3,4,5\}$ is incident with exactly one $1$-cusp of a type containing $1$ [@Ste91, §4.4, Fig. 14, printed p. 28], that $1$-cusp is unmarked by (3), and every other incidence from $x$ ends at a marked $1$-cusp.
:::

::: {.remark #rmk:cusp-admissibility-reflection title="Why no reflection data intervenes at cusps $3$ and $5$"}

The question asked whether additional reflection data intervenes at Sterk's cusps $3$ and $5$, where the folding involutions of [@AEGS25, Lemma 3.10, printed p. 594] are composed with lattice reflections.
For the admissible roots it does not: by @thm:coble-cusp-admissibility(1) the reflection in every lift of a square-$(-2)$ root lies in $\gent$ unconditionally, the discriminant image of a $(-2)$ reflection being trivial, so the lift-dependence that @lem:sterk-reflection-lift-criterion(3) records for the printed $(-4)$ roots at cusps $2$, $3$ and $4$ cannot arise for the marking.
What fails at cusps $3$ and $5$ --- as at cusps $2$ and $4$ --- is the cusp-level extension along the incidence to the $1$-cusp of type $\{1,3\}$, respectively $\{1,5\}$, which carries no marking at all.
The transcript `computations/reports/coble_cusp-admissibility-run.txt` also records, for every printed parabolic subdiagram, which white nodes descend along it; that datum is a datum of Sterk's frame rather than of the $\gent$-class, since it says only that the printed root is orthogonal to the printed radical.
:::

