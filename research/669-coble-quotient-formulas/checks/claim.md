# Branch, conductor and discrepancy calculations for a regular Coble quotient

## 1. The norm formula with common components

Work over $\mathbb C$. Let $q:X\to V$ be the quotient of a normal variety by an involution. We allow divisorial ramification. Write $E=\operatorname{Ram}_q$ for its reduced divisorial ramification and $C=q(E)_{\mathrm{red}}$. Let $D$ be an invariant reduced Weil divisor on $X$, and let $P$ be an invariant $\mathbb Q$-Cartier divisor. Define
$$
\Delta_V=\frac12q_*(D+E),\qquad P_V=\frac12q_*P.
$$
Here pushforward and pullback are cycle/Weil-divisor operations in codimension one. For every invariant prime divisor $A$ on $X$ one has
$$
q^*\Bigl(\frac12q_*A\Bigr)=A.
$$
This is true both on an unramified orbit (the two primes occur with coefficient $1/2$ downstairs) and on a ramified prime (the reduced image has coefficient $1/2$ and ramification index two). Consequently
$$
\boxed{\ q^*(K_V+\Delta_V+\varepsilon P_V)=K_X+D+\varepsilon P.\ }
\tag{1}
$$
Indeed the Riemann--Hurwitz term $E$ cancels against the $E$ in $\Delta_V$. No disjointness of $D,E,P$ is required. In particular, if $D$ contains ramification primes, their total coefficient downstairs is $1$, not $3/2$.

Suppose $E\not\subset D$ and put $C=q(E)$ and $D_V=q(D)_{\mathrm{red}}$. Then $\Delta_V=D_V+C/2$. If $P-E=R$ is effective and invariant, put $W=\frac12q_*R$, so $P_V=W+C/2$. Formula (1) becomes
$$
\boxed{\ q^*\Bigl(K_V+D_V+\frac{1+\varepsilon}{2}C+
       \varepsilon W\Bigr)=K_X+D+\varepsilon P.\ }
\tag{2}
$$
The divisor $W$ is the image/norm of $R$, **not** generally $P_V$. The extra $C/2$ in $P_V$ is essential whenever $P$ contains a ramified component. This is the corrected interpretation of the direct Coble quotient pair.

## 2. Conductor on a normal-crossings central fibre

Let $\mathcal X\to A$ be a Kulikov family over a trait: the total space is smooth, $\mathcal X_0$ is reduced SNC, and $K_{\mathcal X/A}\sim0$. Let $\iota$ be an involution over $A$ acting by $-1$ on a generator of $\omega_{\mathcal X/A}$. Assume $\iota$ preserves an effective Cartier divisor $\mathcal P$, flat over $A$, with $\mathcal R=\mathcal P-\mathcal E$ effective, where $\mathcal E=\operatorname{Ram}_\iota$. Put $\mathcal V=\mathcal X/\iota$ and use the divisors of Section 1 on the total threefold.

Because $\iota^*\mathcal V_0=\mathcal X_0$ schematically, $\mathcal V_0$ is reduced. Let $Z=\mathcal V_0$, $X=\mathcal X_0$, and let $\nu_X:\widetilde X\to X$ and $\nu_Z:\widetilde Z\to Z$ be the normalizations. Finite-group invariants are exact in characteristic zero and commute with base change. Hence the induced quotient $\widetilde q:\widetilde X\to\widetilde Z$ is finite and
$$
\nu_Z^*(\widetilde q_*\mathcal O_{\widetilde X})^\iota
=(q_*\nu_{X,*}\mathcal O_{\widetilde X})^\iota.
$$
Thus the normalizing cover is obtained by taking invariants in the fibre-product description of the SNC surface.

A nonsymplectic involution has no conductor component in its divisorial ramification. To see this on a normal component, let $D_i$ be a conductor component and assume it pointwise fixed. At its generic point choose $(x,y)$ with $D_i=(y=0)$ and $\iota(x,y)=(x,a(x)y+\cdots)$. The logarithmic form has local expression $dx\wedge dy/y$, and its pullback is the same generator, not its negative, a contradiction. Consequently, if $D_X$ is the reduced conductor on $\widetilde X$ and $D_Z$ that on $\widetilde Z$, their reduced images satisfy
$$
\widetilde q^*D_Z=D_X,\qquad \widetilde q^*C_0=2E_0,
$$
where $C_0$ is the central branch divisor and $E_0$ its reduced ramification upstairs. There are no common components between $D_Z$ and $C_0$.

Writing $P_0=\mathcal P|_X$, $R_0=\mathcal R|_X$, and $W_0=\frac12\widetilde q_*R_0$, restriction of (2) to the central fibre gives
$$
\boxed{\ \widetilde q^*\Bigl(K_{\widetilde Z}+D_Z+
 \frac{1+\varepsilon}{2}C_0+\varepsilon W_0\Bigr)
 =K_{\widetilde X}+D_X+\varepsilon P_0.\ }
\tag{3}
$$
The formula holds componentwise after normalization, including components exchanged by the involution (where the cover is a disjoint union of two isomorphic components). This is the required finite-cover formula. It does not assert separate boundary and polarization pullbacks in the presence of ramification.

If $(\widetilde X,D_X+\varepsilon P_0)$ is log canonical, then the normalized quotient pair is log canonical by the normal finite-cover criterion (Kollár--Mori, Proposition 5.20), applied to each connected normal cover. Conversely, log canonicity upstairs follows from log canonicity downstairs. The upstairs $S_2$ property passes to the invariant direct summand, and the codimension-one generic quotient of the SNC double locus is again nodal, so $Z$ is demi-normal. The $\mathbb Q$-Cartier statement descends by taking an invariant sufficiently divisible power and reflexively extending across the isolated fixed points. Therefore
$$
(\widetilde X,D_X+\varepsilon P_0)\text{ lc}
\quad\Longrightarrow\quad
\Bigl(Z,\frac{1+\varepsilon}{2}C_0+\varepsilon W_0\Bigr)\text{ slc},
$$
where slc is understood in the normalization-and-conductor sense and the normalized pair is exactly the one in (3). This is the precontraction central quotient; deleting $C_0$ or replacing it by $W_0$ is only justified after a separately constructed stable contraction. The deduction uses the actual conductor once, not a pair obtained by adding the conductor twice.

## 3. Complete fixed-divisor local analysis on a smooth total space

Assume now that $\operatorname{Fix}(\iota)=\mathcal E$ is divisorial (in particular there are no additional isolated fixed points), and that $\mathcal P$ contains no log canonical centre of the dlt pair $(\mathcal X,\mathcal X_0)$. I determine the quotient at every fixed point.

At $p\in\mathcal E$, invariant submersion of $\mathcal E$ over $A$ gives linearized total-space eigenvalues $(-1,1,1)$: there is one anti-invariant fibre-normal direction, one fixed fibre-tangent direction, and an invariant lift of the base tangent. Write the coordinates as $(x,y,z)$ with $\iota(x,y,z)=(-x,y,z)$. Since $\iota$ preserves the reduced central equation $t$, that equation is independent of $x$ to first order. In suitable coordinates
$$
q(x,y,z)=(x^2,y,z)=(u,y,z),\qquad \mathcal E=(x=0),\qquad \mathcal C=(u=0).
$$
There are exactly two central-fibre cases:

1. **Smooth central point.** Here $t=y$, and the quotient chart is $(u,y,z)$ with $t=y$.
2. **Double point.** Here $t=yz$, and the quotient chart is $(u,y,z)$ with $t=yz$. Thus $Z$ has an ordinary double crossing, while $(u,y,z)$ are SNC coordinates for $\mathcal V_0=(yz=0)$ and $\mathcal C=(u=0)$.

A **triple point cannot lie on the fixed divisor**: its central equation would be $t=xyz$, anti-invariant under $(-x,y,z)$, contradicting invariance of the parameter over the base.

It follows that $\mathcal V$ is smooth at every point of $\mathcal C$ (and étale-smooth outside it), and $(\mathcal V_0,\mathcal C)$ has the local SNC form just described. If $(\mathcal X,\mathcal X_0+\varepsilon\mathcal P)$ is dlt and $\mathcal P$ contains no log canonical centre, then the quotient total pair
$$
\Bigl(\mathcal V,\mathcal V_0+\frac{1+\varepsilon}{2}\mathcal C+
       \varepsilon\mathcal W\Bigr)
$$
is dlt in these charts, and its central fibre is slc by Section 2. For $0<\varepsilon<1$, a log canonical centre in these SNC charts must be a stratum of coefficient-one components of $\mathcal V_0$: neither $\mathcal C$ nor $\mathcal W$ has coefficient one. If such a stratum were contained in $\mathcal W$, its inverse image would be a log canonical stratum of $(\mathcal X,\mathcal X_0)$ contained in $\mathcal R\subseteq\mathcal P$, contrary to hypothesis. Thus $\mathcal W$ contains no prohibited log canonical centre; the same local coefficient calculation shows that $\mathcal C$ itself is not one. Moreover (2) gives
$$
q^*\Delta_{\mathcal V/A}=K_{\mathcal X/A}+\varepsilon\mathcal P
$$
for $\Delta_{\mathcal V/A}=K_{\mathcal V/A}+(1+\varepsilon)\mathcal C/2+\varepsilon\mathcal W$. If $K_{\mathcal X/A}\equiv0$ and $\mathcal P$ is relatively big and nef, then $\Delta_{\mathcal V/A}$ is relatively big and nef, because finite surjective pullback detects both properties. This proves all the positivity and singularity clauses from actual geometric hypotheses; it does not manufacture the marked family or $\mathcal P$.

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

The same sign conventions resolve the scalar $A_1$ chart. Eliminate $t$ from $xy=z^2-t$, so $\mathcal X=A^3_{x,y,z}$ with $\iota(x,y,z)=(-x,-y,-z)$ and $t=z^2-xy$. Blowing up the origin, the exceptional discrepancy upstairs is $2F$. The quotient of the blowup has ramification $F$ and reduced exceptional image $\bar F$, with $q^*\bar F=2F$. Riemann--Hurwitz therefore yields
$$
K_{\mathrm{Bl}}=q^*K_{\mathcal Y}+F,
\qquad 2F+q^*K_{\mathcal X}=q^*K_{\mathcal Y}+F,
$$
hence $K_{\mathcal Y}=\pi^*K_{A^3/\iota}+\frac12\bar F$. Since $t$ pulls back to the reduced central fibre, the same coefficient $1/2$ holds after adding reduced central boundaries. This is the positive discrepancy of the new extraction, not a crepant modification. On the chart $x=a,y=av,z=aw$, $A=a^2$, one has $t=A(w^2-v)$, proving that the central fibre is reduced; along $w^2-v=0$ the two reduced components meet in a conic.

## 7. Exact residual at cusp 245

Sections 2--6 do not assert existence of the marked cusp-245 model. To apply them there one still must construct, over the actual cusp arc:
$$
\mathcal X,\quad \iota_{\rm Co},\quad
\mathcal E=[\alpha_{10}]\ \text{effective and fixed},\quad
\mathcal R,\quad \mathcal P=\mathcal R+\mathcal E
$$
with $\mathcal P$ invariant and relatively big and nef, together with the required monodromy, component periods and polarization. Once those objects are supplied, (2)--(3) determine the quotient boundary and the normalized slc test, and Section 3 proves dlt locally in the fixed-divisor-only smooth-total-space case. The effective-root realization, its birational indeterminacy after specialization, all extra isolated fixed points, and the retained conductor after stable contraction remain separate obligations. No AEGS Enriques end is silently identified with this required marked Coble realization.
