# Branch, conductor and discrepancy calculations for a regular Coble quotient

## 1. The norm formula with common components

Work over $\mathbb C$. Let $q:X\to V$ be the generically degree-two quotient of a normal variety by an involution; the same argument applies orbitwise to a disjoint union of normal components. Write $E=\operatorname{Ram}_q$ for the reduced divisorial ramification and $C=q(E)_{\mathrm{red}}$. An invariant divisor has constant coefficient on every orbit of prime divisors: an exchanged pair is used as the **orbit sum** $A+A'$, not as one invariant prime. For any invariant $\mathbb Q$-Weil divisor $T$,
$$
N_q(T):=\tfrac12q_*T,\qquad q^*N_q(T)=T.
$$
Indeed, over a prime downstairs there are precisely the following cases. An exchanged unramified pair has $q_*(A+A')=2\bar A$, so its norm has coefficient **one** on $\bar A$ and pulls back to $A+A'$. An unramified setwise-invariant prime has residue-field degree two, hence $q_*A=2\bar A$ and again norm coefficient one. A ramified prime has ramification index two and residue degree one, so $N_q(A)=\bar A/2$ and $q^*(\bar A/2)=A$.

Let $D$ be an invariant reduced Weil divisor and $P$ an invariant $\mathbb Q$-Cartier divisor. With compatible canonical divisors put
$$
\Delta_V=\tfrac12q_*(D+E),\qquad P_V=\tfrac12q_*P.
$$
Riemann--Hurwitz, $K_X=q^*K_V+E$, and the norm identity give
$$
\boxed{\ q^*(K_V+\Delta_V+\varepsilon P_V)
       =K_X+D+\varepsilon P.\ }
\tag{1}
$$
This is initially an equality of $\mathbb Q$-Weil divisors in codimension one; it needs no disjointness assumption. If its upstairs log divisor is $\mathbb Q$-Cartier, the downstairs log divisor is $\mathbb Q$-Cartier as well: over a local base its Cartier pullback is principal on the finite semilocal cover, and the field norm of a local generator makes a degree-two multiple of the downstairs divisor principal.

Here is the exact correction when $D$ and $E$ share primes. Let $S$ be their reduced common prime-divisor part, let $C_D=q(S)_{\mathrm{red}}$, and put $D_V=q(D)_{\mathrm{red}}$. The coefficient calculation above gives
$$
\Delta_V=D_V+\tfrac12C-\tfrac12C_D.
$$
At a shared ramified prime the coefficient is $1/2+1/2=1$, not $3/2$. If $R=P-E$ is effective and invariant, define $W=N_q(R)$; then $P_V=W+C/2$ and
$$
\boxed{\ q^*\Bigl(K_V+D_V+\frac{1+\varepsilon}{2}C
       -\frac12C_D+\varepsilon W\Bigr)
       =K_X+D+\varepsilon P.\ }
\tag{2}
$$
The expression without $-C_D/2$ applies exactly when $D$ and $E$ have no common prime component. The condition $E\not\subset D$ is insufficient. The norm $W$ of $R$ is not generally $P_V$, and may itself contain a branch component if $P$ has higher multiplicity there.

## 2. Normalization, actual conductor, and folded boundary

Let $\mathcal X\to A$ be a Kulikov family over a complex trait: $\mathcal X$ is smooth, $X=\mathcal X_0$ is reduced SNC, and $K_{\mathcal X/A}\sim0$. Let $\iota$ act over $A$ and by $-1$ on a generator of $\omega_{\mathcal X/A}$. Assume $\iota$ preserves an effective Cartier divisor $\mathcal P$, flat over $A$, and that $\mathcal R=\mathcal P-\mathcal E$ is effective, where $\mathcal E$ is the reduced divisorial fixed locus. Put $q:\mathcal X\to\mathcal V=\mathcal X/\iota$, $Z=\mathcal V_0$, and $q_0:X\to Z$. Since the parameter is invariant, $q^*Z=X$ schematically; exactness of invariants identifies $\mathcal O_Z=(q_{0,*}\mathcal O_X)^\iota$, so $Z$ is reduced. The equality of the reduced Cartier fibres also gives ramification index one at every vertical prime, so $\mathcal E$ has no vertical prime component.

Let $\nu_X:\widetilde X\to X$ and $\nu_Z:\widetilde Z\to Z$ be the normalizations. Normalization commutes with this finite quotient: the invariant subring of the integral closure is normal and finite birational over the quotient. Thus $\widetilde Z=\widetilde X/\iota$, with induced map $\widetilde q$, and the correctly typed identity of sheaves **on $Z$** is
$$
\nu_{Z,*}\bigl((\widetilde q_*\mathcal O_{\widetilde X})^\iota\bigr)
 = (q_{0,*}\nu_{X,*}\mathcal O_{\widetilde X})^\iota.
$$
In particular the left side is $\nu_{Z,*}\mathcal O_{\widetilde Z}$; it is not a pullback by $\nu_Z$.

Write $D_X,D_Z$ for the reduced conductors on these normalizations, and write $E_\nu$ for the divisorial ramification of $\widetilde q$ and $B=\widetilde q(E_\nu)_{\mathrm{red}}$. These are distinct from specialization of the total fixed and branch divisors. A conductor prime cannot be ramified under a **component-preserving** normalized involution: at its generic point a pointwise-fixed conductor has local parameters $(a,b)$ with conductor $b=0$, and the residue of the logarithmic generator $da\wedge db/b$ is preserved. It cannot acquire the eigenvalue $-1$. Exchanged normal components instead map isomorphically to their image and also have no normalized ramification along that conductor. Thus $D_X$ and $E_\nu$ have no common prime.

This does **not** say that every image of $D_X$ is downstairs conductor. Define $F$ to be the reduced divisor on $\widetilde Z$ coming from those generic double curves whose inertia exchanges the two local branches. Such a quotient is smooth at the generic image point, so this image is a folded boundary, not $D_Z$. At every other generic double curve the quotient remains nodal. The resulting cycle identities are
$$
N_{\widetilde q}(D_X)=D_Z+F,\qquad
\widetilde q^*(D_Z+F)=D_X,\qquad
\widetilde q^*B=2E_\nu.
$$
Put $\widetilde P=\nu_X^*(\mathcal P|_X)$ and $\Pi=N_{\widetilde q}(\widetilde P)$. Formula (1) now gives the unconditional normalized log identity
$$
\boxed{\ \widetilde q^*\Bigl(K_{\widetilde Z}+D_Z+F+	frac12B
                 +\varepsilon\Pi\Bigr)
       =K_{\widetilde X}+D_X+\varepsilon\widetilde P.\ }
\tag{3a}
$$
The actual conductor is $D_Z$ and occurs once. $F$ is an additional boundary term.

**The branch-swap chart and its multiplicities.** Take $t=xy$ in the smooth total space with coordinates $(x,y,z)$, and $\iota(x,y,z)=(y,x,z)$. Its relative form $dx/x\wedge dz$ is anti-invariant. The invariant ring has coordinates
$$
s=x+y,\quad p=xy=t,\quad z,
$$
so the total quotient is smooth and its central fibre $t=0$ is smooth. Upstairs the two central branches are exchanged. Their conductor maps to $F=(s=0)$ in $Z$, whereas $D_Z=0$ and $E_\nu=B=0$. The total fixed divisor is $\mathcal E=(x-y=0)$, and the total reduced branch divisor is
$$
\mathcal C=(s^2-4t=0).
$$
Its restriction to $Z$ is the cycle $\mathcal C|_Z=2F$. Reducing this restriction would lose a coefficient essential to (3a). Similarly, $t=xyz$ with the same swap of $x,y$ preserves the parameter and negates the relative logarithmic two-form; the origin is a fixed triple point. Nonsymplecticity alone excludes neither branch swaps nor fixed triple points.

**Why the existing lc hypothesis excludes folding.** Suppose now that $(\widetilde X,D_X+\varepsilon\widetilde P)$ is lc for $\varepsilon>0$. At a generic folded double curve, the swapped normal directions have determinant $-1$. The anti-invariance of the relative form forces the tangent direction along the double curve to have eigenvalue $+1$. Equivariant local coordinates therefore give exactly the branch-swap chart above at its generic point. The fixed divisor contains the double stratum. Since $\mathcal P\ge\mathcal E$, its restriction to each normalized central branch contains that branch's conductor with positive multiplicity. The coefficient in $D_X+\varepsilon\widetilde P$ is then greater than one, contradicting lc. Hence **$F=0$ under this hypothesis**.

At a generic smooth point of a central component, an anti-invariant relative form makes a fixed curve the transverse intersection with a total fixed divisor. At a generic double point, the component-preserving residue calculation excludes ramification along conductor. Thus, once folding is excluded, restriction of the total branch divisor agrees in codimension one on $\widetilde Z$ with $B$, without taking an additional reduction. Denote this actual restricted branch cycle by $C_0$ and its pullback to $\widetilde Z$ by the same symbol. With $\widetilde R=\nu_X^*(\mathcal R|_X)$ and $W_0=N_{\widetilde q}(\widetilde R)$ one has
$$
\widetilde q^*D_Z=D_X,\quad
\widetilde q^*C_0=2E_\nu,\quad
\Pi=W_0+C_0/2,
$$
and (3a) becomes
$$
\boxed{\ \widetilde q^*\Bigl(K_{\widetilde Z}+D_Z+
            \frac{1+\varepsilon}{2}C_0+\varepsilon W_0\Bigr)
       =K_{\widetilde X}+D_X+\varepsilon\widetilde P.\ }
\tag{3}
$$
This applies orbitwise also when two global components are exchanged.

Kollár--Mori, *Birational Geometry of Algebraic Varieties*, Proposition 5.20, applies to this **normal** finite-cover identity: log discrepancies multiply by positive ramification indices, hence the normalized quotient pair is lc. The quotient of the SNC surface is $S_2$: a system of parameters for a local invariant ring is regular on its finite Cohen--Macaulay cover and therefore on the invariant direct summand. It is seminormal (the square/cube criterion for seminormality passes to invariants), and the generic codimension-one quotients are nodes or the smooth folded chart. Hence $Z$ is demi-normal. The total log divisor is $\mathbb Q$-Cartier by the norm argument in Section 1; Cartier-fibre adjunction descends its restriction to $Z$. Its normalization is exactly the log divisor in (3), with conductor once. Therefore the stated hypothesis proves
$$
(\widetilde X,D_X+\varepsilon\widetilde P)\ \text{lc}
\quad\Longrightarrow\quad
\Bigl(Z,\frac{1+\varepsilon}{2}C_0+\varepsilon W_0\Bigr)\ \text{slc}.
$$
The exclusion of $F$ was proved from lc and $\mathcal P\ge\mathcal E$, not assumed from nonsymplecticity. This is a precontraction quotient theorem; removing branch or conductor after contraction requires that actual contraction.

## 3. Fixed-divisor charts, dlt, and the global component condition

Assume in addition that every fixed point lies on the divisorial fixed locus $\mathcal E$ and that $\mathcal P$ contains no lc centre of the SNC pair $(\mathcal X,X)$. Thus its support contains no irreducible stratum of $X$. At a fixed point the linear action has exactly one negative eigenvalue: its fixed locus is smooth of codimension one in the smooth threefold. This follows from finite-order linearization; it does not assert that $\mathcal E\to A$ is a submersion.

First the involution preserves each central branch through that fixed point. Otherwise it transposes two branch ideals. Choose a generator $a$ of the first and $b=\iota^*a$ of the second; then $\iota^*b=a$. Their tangent action already supplies the unique negative eigenvalue, so a third independent coordinate can be chosen invariant. The fixed divisor contains $a=b=0$, an entire double stratum of $X$. Because $\mathcal E\subseteq\mathcal P$, this contradicts the no-lc-centre hypothesis.

For the preserved branch ideals choose eigen-generators $x_1,\ldots,x_r$, with $\iota^*x_i=\lambda_i x_i$, $\lambda_i\in\{\pm1\}$: averaging a branch generator with its required sign preserves its nonzero conormal class. Complete them to equivariant regular parameters. The central equation is $t=u\prod_i x_i$ for a unit $u$. Invariance of $t$ at the fixed point implies $\prod_i\lambda_i=1$; it then implies $\iota^*u=u$. Absorbing this invariant unit into one branch generator gives the exact equation $t=\prod_i x_i$ without changing the eigencharacters.

For $r=1$ its eigenvalue must be $+1$. For $r=2$ both eigenvalues are $+1$, since two negative eigenvalues would contradict the reflection action. For $r=3$ their product condition contradicts the unique negative eigenvalue, so a fixed triple point is impossible **after branch preservation has been established**. Thus the complete fixed-point charts are
$$
\iota(x,y,z)=(-x,y,z),\qquad
q(x,y,z)=(u=x^2,y,z),\qquad
\mathcal E=(x=0),\quad\mathcal C=(u=0),
$$
with $t=y$ at a smooth central point and $t=yz$ at a double point. In particular $\mathcal V$ is smooth at every fixed image, and the displayed central branches and branch divisor are SNC there. Outside the fixed locus the quotient is étale, so $\mathcal V$ is smooth there as well.

Choose rational $\varepsilon>0$ sufficiently small that $(\mathcal X,X+\varepsilon\mathcal P)$ is dlt and $\varepsilon\operatorname{mult}_A\mathcal P<1$ for every horizontal prime $A$. The latter condition is necessary when $\mathcal P$ has multiplicities; $\varepsilon<1$ alone is not sufficient. The quotient boundary
$$
\Delta=\mathcal V_0+\frac{1+\varepsilon}{2}\mathcal C
                     +\varepsilon\mathcal W,
\qquad \mathcal W=N_q(\mathcal R),
$$
has every horizontal coefficient below one. At a ramified prime with multiplicity $m$ in $\mathcal P$, the total coefficient is $(1+\varepsilon m)/2$; at an unramified prime it is $\varepsilon m$. Formula (2), with $D=X$ and no shared vertical ramification prime, and Kollár--Mori 5.20 give lc. Every downstairs lc centre lifts to an upstairs lc centre by the same discrepancy identity, so it is the image of a central stratum. At a fixed-point chart, these images are the displayed SNC strata, whose generic points avoid $\mathcal C+\mathcal W$ by the no-lc-centre hypothesis. Hence the quotient pair is dlt in these charts. The lc-centre characterization used here is [de Fernex--Kollár--Xu, *The dual complex of singularities*, arXiv:1212.1675v3, §1, item 6, pp. 4--5](https://arxiv.org/abs/1212.1675): an lc pair is dlt when every lc centre meets its SNC locus.

For a **global dlt conclusion**, one must also check that distinct meeting central components are not identified by the involution. A sufficient exact condition is
$$
X_i\cap\iota(X_i)\ne\varnothing\quad\Longrightarrow\quad\iota(X_i)=X_i.
\tag{A}
$$
Under (A), the quotient central components are normal, the charts above and the étale charts give an SNC central divisor without self-identification, and every lc centre meets its SNC locus. The same lc-centre criterion proves global dlt. The image of a central stratum cannot be contained in $\mathcal W$: its inverse-image stratum would be contained in $\mathcal R\subseteq\mathcal P$. Thus the claimed exclusion of prohibited lc centres also holds.

Condition (A) is distinct from exclusion of a **fixed** branch swap. Its necessity in the proposed local-to-global argument is visible already in the semistable local model $xy=t$ on $\mathbb A^2\times E$, with $E$ elliptic and involution $(x,y,z)\mapsto(y,x,z+\tau)$ for a nonzero two-torsion translation $\tau$. This action is free and negates $dx/x\wedge\eta_E$; an invariant divisor $x+y=a$, $a\ne0$, avoids the double stratum. The two meeting components are nevertheless identified, and their quotient is an irreducible nonnormal central component, so the global pair is not dlt. This local model is not asserted to be a proper K3 family. It proves that the chart and étale-descent argument alone does not establish (A) for the intended Kulikov family; that actual global component condition must be proved there. The global slc central-fibre result of Section 2 remains valid without (A).

Finally, for the exact relative log divisor
$$
\Delta_{\mathcal V/A}=K_{\mathcal V/A}
             +\frac{1+\varepsilon}{2}\mathcal C+\varepsilon\mathcal W,
$$
formula (2) gives $q^*\Delta_{\mathcal V/A}=K_{\mathcal X/A}+\varepsilon\mathcal P$. If $K_{\mathcal X/A}\equiv_A0$ and $\mathcal P$ is relatively big and nef, finite surjective pullback detects these properties, so $\Delta_{\mathcal V/A}$ is relatively big and nef. This proves the positivity, normalized slc and fixed-chart conclusions from their actual hypotheses and the global dlt conclusion under (A). It does not construct the marked family, its polarizer, or its global component action.

## 4. Universal contraction of an isolated fixed root

The preceding formulas specialize to a precise geometric contraction theorem. Let $(\widetilde X,D_X+\varepsilon P)$ be one normalized log Calabi--Yau component, with $K_{\widetilde X}+D_X\sim_{\mathbb Q}0$. Let $E$ be an interior smooth rational $(-2)$-curve, pointwise fixed by the nonsymplectic involution, disjoint from $D_X$, and suppose that $P.E=0$. Assume $R=P-E$ is effective, as in the divisor-model hypothesis. Assume moreover that $P$ is semiample and that its invariant contraction isolates $E$ over one point (other disjoint null configurations are immaterial here), and let $r:X\to\bar X$ be its crepant Stein contraction. Then $\bar X$ has an $A_1$ point at $r(E)$.

Write $C=q(E)$ and $W=\frac12q_*R$, and let $\mu:V\to\bar V$ be the quotient of $r$. The pointwise fixation on the exceptional curve selects the scalar lift of the involution on the minimal resolution of the $A_1$ chart. In the standard coordinates $(u,v)$ for the smooth cover of that chart, it is $(u,v)\mapsto(iu,iv)$, rather than $(u,v)\mapsto(u,-v)$, which acts nontrivially on the exceptional ratio $u:v$. Consequently the direct quotient has a $1/4(1,1)$ point at $\mu(C)$. Moreover
$$
\psi^*C=2E,\qquad C^2=-4,\qquad P.E=0,\qquad R.E=2.
$$
Using $K_X+D_X\sim_{\mathbb Q}0$ and disjointness from the conductor gives $(K_V+D_V).C=2$ and $\mu^*D_{\bar V}=D_V$ near $C$. The same two projection-formula equations as in the next section therefore give, without using a projective normal form,
$$
\boxed{\begin{aligned}
r^*K_{\bar X}&=K_X,\\
\mu^*K_{\bar V}&=K_V+\tfrac12C,\\
\mu^*\bar W&=W+\tfrac12C.
\end{aligned}}
\tag{4a}
$$
In particular the $A_1$ contraction is crepant for $K_X+D_X$, while the Wahl resolution has discrepancy $-1/2$ in $K_V-\mu^*(K_{\bar V}+D_{\bar V})$. Finally
$$
\mu^*\Bigl(K_{\bar V}+D_{\bar V}+\varepsilon\bar W\Bigr)
=K_V+D_V+\frac{1+\varepsilon}{2}C+\varepsilon W.
$$
No branch prime $C$ remains on $\bar V$ after its contraction. Hence the log volume is unchanged by the contraction. Since $K_V+D_V+C/2$ pulls back to $K_X+D_X\sim_{\mathbb Q}0$ under $\psi$, this volume is $\varepsilon^2P^2/2$, not $\varepsilon^2R^2/2$. If $P^2=16$ the common value is $8\varepsilon^2$. This identifies the actual modification needed for a marked root: it is not obtained from the strict ramification $R$ alone, and it is independent of any choice of a Wahl chart.

## 5. The resolved nodal $(4,4)$ model: every coefficient and discrepancy

The general formula can be checked independently on the actual global model. Let $Y=\mathbb P^1\times\mathbb P^1$, $\tau(x,y)=(-x,-y)$, and let $B=(f=0)$ be $\tau$-invariant of bidegree $(4,4)$, smooth away from one ordinary node at a $\tau$-fixed point $p$. A pencil $f_t=f_0+tg$ with invariant $g$ nonvanishing at all four $\tau$-fixed points gives an actual algebraic family. On
$$
\mathcal X^\sharp=(z^2=f_t),\qquad
\iota(x,y,z,t)=(-x,-y,-z,t),
$$
the generic member is an Enriques K3 cover and the central one has one $A_1$ point fixed by $\iota$. The quotient $\mathcal Z=\mathcal X^\sharp/\iota$ is flat and commutes with base change by the Reynolds projector. Its central point is $A^2/\mu_4$ with weights $(1,1)$: writing $X^\sharp_0$ locally as $(u,v)\mapsto(u^2,v^2,uv)$, the lifted involution is $(u,v)\mapsto(iu,iv)$.

Let $r:\widetilde X\to X^\sharp_0$ be the minimal resolution, with exceptional $E$, and let $\psi:\widetilde X\to S$ be the quotient by the lift. Put $C=\psi(E)$ and let $\mu:S\to Z=Z_0$ be the induced contraction. Then
$$
\psi^*C=2E,\qquad E^2=-2,\qquad C^2=-4.
$$
Write $W\subset S$ for the strict transform of the descended del Pezzo ramification and $\bar W=\mu_*W$. The global pair class computations are
$$
K_S\cdot C=2,\qquad W\cdot C=2,\qquad W^2=7.
$$
For rational numbers $a,b$, the relations $\mu^*K_Z=K_S+aC$ and $\mu^*\bar W=W+bC$ intersect $C$ trivially. Hence $2-4a=0$ and $2-4b=0$, so
$$
\boxed{\mu^*K_Z=K_S+\frac12C,\qquad
       \mu^*\bar W=W+\frac12C.}
\tag{4}
$$
Thus the exceptional discrepancy in $K_S-\mu^*K_Z$ is $-1/2$, as expected for the minimal resolution of $1/4(1,1)$. In particular
$$
\mu^*(K_Z+\varepsilon\bar W)=
K_S+\frac{1+\varepsilon}{2}C+\varepsilon W.
$$
The two stable log volumes are therefore
$$
\varepsilon^2(W+C/2)^2=8\varepsilon^2,
\qquad (K_S+C/2+\varepsilon W)^2=7\varepsilon^2.
$$

Now let $P=r^*R^\sharp$ be the pullback of the central big-nef K3 polarizing divisor, and let $R=P-E$. Then $R=\psi^*W$ is the strict del Pezzo ramification, while $P$ itself contains the exceptional component. Since $\psi^*P_V=P$ for $P_V=W+C/2$, formula (2) gives
$$
\psi^*\mu^*(K_Z+\varepsilon\bar W)=K_{\widetilde X}+\varepsilon P.
$$
Numerically the same model gives
$$
P^2=16,\quad P\cdot E=0,\quad R\cdot E=2,\quad R^2=14,
$$
which is compatible with $W^2=7$ and $\psi^*W=R$. This calculation shows exactly why the contracted-pair limit is governed by $P=R+E$, not by $R$: the $P$-null curve $E$ is contracted crepantly on the K3 side, and its Coble quotient gives the Wahl point. The $A_1$ resolution is crepant, whereas the Wahl contraction has the discrepancy displayed in (4); these are different maps.

## 6. Independent scalar threefold discrepancy check

The same sign conventions resolve the scalar $A_1$ chart. Eliminate $t$ from $xy=z^2-t$, so $\mathcal X=A^3_{x,y,z}$ with $\iota(x,y,z)=(-x,-y,-z)$ and $t=z^2-xy$. Let $b:\mathrm{Bl}_0\mathbb A^3\to\mathbb A^3$ be the blowup, $p:\mathbb A^3\to\mathbb A^3/\iota$ the original quotient, $q:\mathrm{Bl}_0\mathbb A^3\to\mathcal Y$ the quotient of the blowup, and $\pi:\mathcal Y\to\mathbb A^3/\iota$ the induced map. The exceptional discrepancy upstairs is $2F$. The map $q$ has ramification $F$ and reduced exceptional image $\bar F$, with $q^*\bar F=2F$; moreover $b^*K_{\mathbb A^3}=b^*p^*K_{\mathbb A^3/\iota}=q^*\pi^*K_{\mathbb A^3/\iota}$ because $p$ is unramified in codimension one. Riemann--Hurwitz therefore yields
$$
K_{\mathrm{Bl}}=q^*K_{\mathcal Y}+F,
\qquad 2F+b^*K_{\mathbb A^3}=q^*K_{\mathcal Y}+F,
$$
hence $K_{\mathcal Y}=\pi^*K_{A^3/\iota}+\frac12\bar F$. Since $t$ pulls back to the reduced central fibre, the same coefficient $1/2$ holds after adding reduced central boundaries. This is the positive discrepancy of the new extraction, not a crepant modification. On the chart $x=a,y=av,z=aw$, $A=a^2$, one has $t=A(w^2-v)$, proving that the central fibre is reduced; along $w^2-v=0$ the two reduced components meet in a conic.

## 7. Exact residual at cusp 245

Sections 2--6 do not assert existence of the marked cusp-245 model. To apply them there one still must construct, over the actual cusp arc:
$$
\mathcal X,\quad \iota_{\rm Co},\quad
\mathcal E=[\alpha_{10}]\ \text{effective and fixed},\quad
\mathcal R,\quad \mathcal P=\mathcal R+\mathcal E
$$
with $\mathcal P$ invariant and relatively big and nef, together with the required monodromy, component periods and polarization. Once those objects are supplied, (2) and (3a) give the full quotient and normalized log formulas. The upstairs lc hypothesis, together with $\mathcal P\ge\mathcal E$, excludes the folded boundary and yields the slc implication (3). Section 3 proves the fixed-point charts using the no-lc-centre hypothesis; a global dlt assertion also requires the actual no-identification condition (A), or another proof of normality and the required SNC locus of the quotient boundary components. The effective-root realization, its birational indeterminacy after specialization, all extra isolated fixed points, and the retained conductor after stable contraction remain separate obligations. No AEGS Enriques end is silently identified with this required marked Coble realization.
