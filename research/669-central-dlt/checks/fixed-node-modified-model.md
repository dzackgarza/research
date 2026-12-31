# The actual arc after the fixed-node modification: exact actions and a relatively ample $B_\kappa$

Write \(\mu N_0\) for the logarithm of the supplied algebraic family, with
\(\mu=m\) the full multiplier recorded in
[typeii-central-constraint.md](typeii-central-constraint.md).

## Status and quantifiers

This is a construction on the **same normalized accepted cusp-245 family**, not a replacement family and not a central-type classification. It proves a bounded modification theorem and a positivity theorem. It does **not** compute the still-unsupplied $(v,\delta,f_0)$ and does **not** assert that the central fibre below is regular or SNC. In particular it is not a claim to have proved ARC-SEMISTABLE.

Put $R=\mathbf C[[t]]$ and $K=\mathbf C((t))$. Let
$$f\in H^0(Y,\mathcal O_Y(4,4))^\tau\otimes R,\qquad Y=\mathbf P^1\times\mathbf P^1,$$
be the actual normalized branch section, with $f(0)\neq0$, and let $\delta\in\{0,1\}$ be the actual parity. The input model is
$$\mathfrak C^\sharp_\delta=\underline{\operatorname{Spec}}_{Y_R}
 (\mathcal O_{Y_R}\oplus\mathcal O_Y(-2,-2)z),\qquad z^2=t^\delta f.$$
Theorem 1 of `checks/actual-arc-formal-double-cover.md` supplies exactly this model, its $K$-isomorphism to the accepted singular one-node cover, and both regular commuting involutions.

The actual direct family (`@prop:one-node-family`) has its unique generic node over a **constant $\tau$-fixed section** $p(R)$, and is otherwise smooth over the punctured trait. Vanishing at that section persists after integral normalization: $f|_{p(R)}=0$. In $\tau$-linearized affine coordinates $(x,y)$ at $p$, invariance and this vanishing give
$$f\in(x,y)^2R[[x,y]]\cap R[x,y],$$
and its quadratic Hessian is nonzero over $K$. The formula in `@prop:local-operators` is used throughout:
$$\iota_{\rm dP}(x,y,z)=(x,y,-z),\qquad
 \iota_{\rm Co}(x,y,z)=(-x,-y,-z).$$
No substitution $t=s^r$ occurs anywhere below.

## 1. The strict double cover

Let
$$b:\widetilde Y=\operatorname{Bl}_{p(R)}Y_R\longrightarrow Y_R$$
with exceptional section-divisor $\varepsilon\cong\mathbf P^1_R$. Since $f$ has order at least two along $p(R)$, there is an integral strict section
$$\overline f:=b^*f/\varepsilon^2
 \in H^0(\widetilde Y,b^*\mathcal O_Y(4,4)(-2\varepsilon)).$$
Its central restriction $\overline f_0$ is nonzero: otherwise $b^*f_0$ would be zero, contradicting $f_0\neq0$ and birationality of $b_0$.

Define
$$L=b^*\mathcal O_Y(2,2),\qquad M=L(-\varepsilon),$$
and the finite flat double cover
$$\boxed{\quad \mathfrak X_\delta=
 \underline{\operatorname{Spec}}_{\widetilde Y}
 (\mathcal O_{\widetilde Y}\oplus M^{-1}u),\qquad
 u^2=t^\delta\overline f,\quad
 \pi:\mathfrak X_\delta\to\widetilde Y.\quad}$$
Let $E=\pi^*\varepsilon$, $A=\pi^*M$, and
$$\mathcal H=(b\circ\pi)^*\mathcal O_Y(1,1),\qquad
 \mathcal R=A.$$
On the generic fibre $\mathcal R$ is the ramification divisor of the del Pezzo deck action, $E$ is the exceptional conic, and the definitions specialize to the accepted $R,A,H,E$. As line-bundle classes
$$2\mathcal H=\mathcal R+E,\qquad \mathcal R=2\mathcal H-E=A.$$
For fixed $0<\kappa<1$ set
$$\mathcal B_\kappa:=\mathcal R+\kappa E
 =(1-\kappa)A+2\kappa\mathcal H.$$

### Theorem A (actual integral node-resolved model)

For the actual pair $(f,\delta)$:

1. $\mathfrak X_\delta$ is projective and flat over $R$. Over $K$ it is the accepted resolved K3 fibre, with the same full marked local system and exact logarithm $\mu N_0$. Its central equation is $u^2=0$ if $\delta=1$, and $u^2=\overline f_0\neq0$ if $\delta=0$.
2. $\omega_{\mathfrak X_\delta/R}\simeq\mathcal O_{\mathfrak X_\delta}$. The modification is crepant with respect to the natural trivializing forms on $\mathfrak C^\sharp_\delta$ and $\mathfrak X_\delta$.
3. Both actual involutions extend regularly and commute. The del Pezzo action is $u\mapsto-u$ over $\operatorname{id}_{\widetilde Y}$. In the exceptional chart it is seen explicitly that the Coble action fixes $E$ pointwise.
4. The total space is regular over $R[1/t]$. For $\delta=0$ the central scheme $\mathfrak X_{\delta,0}$ is reduced (possibly reducible, nonnormal and highly singular); for $\delta=1$ it is nonreduced. No central SNC assertion is made.
5. $A_0$ is ample and $\mathcal H_0$ is nef. Consequently $\mathcal B_{\kappa,0}$ is ample for every real $0<\kappa<1$. For every rational such $\kappa$, a positive integral multiple of $\mathcal B_\kappa$ is relatively ample over the whole of $\operatorname{Spec}R$.
6. $E$ is an effective flat relative curve, and on every central one-cycle supported on it the numerical intersection formulae below remain valid:
   $$A.E=2,\quad \mathcal H.E=0,\quad E^2=-2,\quad
      \mathcal B_\kappa.E=2(1-\kappa)>0.$$
   Also $A^2=14,A.\mathcal H=8,\mathcal H^2=4$ and
   $\mathcal B_\kappa^2=14+4\kappa-2\kappa^2$.

## 2. Exact chart computation and proofs

### 2.1 Comparison with the fixed-node blow-up

In one blow-up chart write
$$y=xY,\qquad z=xu,\qquad
 f(x,xY,t)=x^2\Phi(x,Y,t),$$
so $\Phi$ is the local equation of $\overline f$. The strict equation is exactly
$$u^2=t^\delta\Phi(x,Y,t).\tag{2.1}$$
The other blow-up charts are analogous. These charts compare $\mathfrak X_\delta$ with the blow-up of $\mathfrak C^\sharp_\delta$ along its constant singular section $(x,y,z)=(0,0,0)$: the factor $x^2$ is removed and no ramified parameter appears. Away from that section, the generic branch has no singularity. Over $K$ the Hessian is nondegenerate, so this is the accepted minimal one-node resolution.

The natural relative three-form is unchanged, up to its constant normalization:
$$\frac{dx\wedge dy\wedge dt}{2z}
 =\frac{dx\wedge(x\,dY)\wedge dt}{2xu}
 =\frac{dx\wedge dY\wedge dt}{2u}.\tag{2.2}$$
The last form is the double-cover trivialization associated with (2.1). This proves crepancy locally; the global dualizing calculation below gives an independent line-bundle check.

The original involutions become
$$\iota_{\rm dP}:(x,Y,u,t)\longmapsto(x,Y,-u,t),\tag{2.3}$$
$$\iota_{\rm Co}:(x,Y,u,t)\longmapsto(-x,Y,u,t).\tag{2.4}$$
In particular the sign in (2.4) is essential: the original formula $(x,y,z)\mapsto(-x,-y,-z)$ does **not** become $u\mapsto-u$. On $E=\{x=0\}$ formula (2.4) fixes $(Y,u,t)$ pointwise, which is precisely the accepted fixed exceptional conic on the generic fibre. Formula (2.3) shows that $\{u=0\}$ is the del Pezzo ramification. These formulas preserve (2.1), commute, extend to the other charts, and leave $t$ unchanged.

### 2.2 Flatness, central reducedness and dualizing sheaf

The displayed algebra is locally free of rank two over $\widetilde Y$, hence finite flat over $R$, and projective because $\widetilde Y$ is projective over $R$. If $\delta=1$, substituting $t=0$ gives $u^2=0$.

If $\delta=0$, work at a local ring of the regular scheme $\widetilde Y_0$. The nonzero $\overline f_0$ has nonzero quadratic discriminant $4\overline f_0$. If it is a square, $u^2-\overline f_0$ is the product of the two distinct factors $u\pm\sqrt{\overline f_0}$; otherwise it is irreducible. In either case the hypersurface has no repeated factor. Thus $\mathfrak X_{0,0}$ is reduced. This is a reduction statement only, not a smoothness or normality statement.

For a rank-two double cover with square root $M$, relative duality gives
$$\omega_{\mathfrak X_\delta/R}
 \simeq\pi^*(\omega_{\widetilde Y/R}\otimes M).$$
The blow-up adjunction formula is
$\omega_{\widetilde Y/R}=b^*\omega_{Y_R/R}(\varepsilon)=L^{-1}(\varepsilon)=M^{-1}$.
Therefore $\omega_{\mathfrak X_\delta/R}\simeq\mathcal O$, independently of $\delta$ and of the central singularities.

For $t\neq0$, (2.1) is smooth along $E$ because its exceptional conic has the nondegenerate Hessian of the generic node. Away from $E$ the original cover is smooth over the puncture. Hence the total space is regular over $R[1/t]$. Its $K$-fibre is exactly the accepted resolved K3 surface. Gauss--Manin cohomology and its global full marking are unchanged by this $K$-isomorphism, so the logarithm remains the supplied $\mu N_0$, with no additional multiplier.

### 2.3 Central positivity, with no Kulikov chamber hypothesis

Write $S=\widetilde Y_0=\operatorname{Bl}_{p_0}Y_0$. Then
$$M_0=-K_S,\qquad K_S^2=7,$$
and $A_0=\pi_0^*M_0$. The bundle $M_0$ is ample. For completeness, on $S$ the only exceptional intersection is $M_0.\varepsilon_0=1$; any other irreducible curve is the strict transform of a $(a,b)$-curve of multiplicity $m$ at $p_0$, and
$$M_0.C=2a+2b-m>0.$$
Indeed $m\leq a$ and $m\leq b$ after subtracting any ruling through $p_0$ contained in $C$, with equality in degree $1$ for those two strict rulings. Also $M_0^2=7>0$, so Nakai--Moishezon applies.

Two primary scheme-theoretic statements are used here, with their hypotheses checked:

* [Stacks, Lemma 29.38.7(2), Tag 0892](https://stacks.math.columbia.edu/tag/0892): if $\mathcal M$ is ample and $\varphi$ is quasi-affine, then $\varphi^*\mathcal M$ is ample. The central map $\pi_0$ is finite, hence affine and quasi-affine, so $A_0$ is ample.
* [Stacks, Lemma 32.11.4, Tag 09MW](https://stacks.math.columbia.edu/tag/09MW): on a closed immersion inducing a homeomorphism, a line bundle is ample upstairs exactly when its restriction is ample. This permits ampleness to be checked on $\mathfrak X_{0,0}^{\rm red}$ even when $\delta=1$.

Further, $\mathcal H_0$ is pulled back from the nef $\mathcal O(1,1)$ on $Y_0$, so it is nef. Kleiman's characterization of the ample cone (an $\mathbf R$-divisor is ample exactly when positive on every nonzero point of the closed cone of curves) therefore gives
$$(1-\kappa)A_0+2\kappa\mathcal H_0\quad\text{ample on the reduction}$$
for $0<\kappa<1$: the first summand has positive intersection with every irreducible curve, the second nonnegative intersection. This proves central ampleness; the reduction step is included only to make the odd-parity scheme-theoretic quantifier explicit.

For rational $\kappa$, clear denominators and use [Stacks, Lemma 74.13.2, Tag 0D3D](https://stacks.math.columbia.edu/tag/0D3D): for a proper morphism and a line bundle, the base points over whose base change it is relatively ample form an open locus. Here the locus contains the closed point of the local trait, hence is the whole trait. This is a positivity argument on the actual cover, not an assumed nef-Kulikov extension.

### 2.4 Exact root transport and intersection numbers

The exceptional divisor $\varepsilon$ is $\mathbf P^1_R$, and $\pi_E:E\to\varepsilon$ is finite flat of degree two. Thus $E$ is flat over $R$, even when its central scheme is singular or nonreduced. The canonical divisor identities on $\varepsilon$ are
$$M|_{\varepsilon}=\mathcal O_\varepsilon(-\varepsilon|_\varepsilon),
 \qquad \deg_t(M_t|_{\varepsilon_t})=1,$$
$$\mathcal O_E(E)|_E=\pi_E^*(\varepsilon|_\varepsilon),
 \qquad \deg_t(\varepsilon_t|_{\varepsilon_t})=-1.$$
Pullback by the degree-two $\pi_{E,t}$ gives $A_t.E_t=2$ and $E_t^2=-2$. Also $E$ maps to the constant point $p(R)$ under $b\circ\pi$, so $\mathcal H_t.E_t=0$. These equalities therefore hold centrally as degrees on the flat family, not merely on smooth fibres. Consequently
$$\mathcal B_{\kappa,t}.E_t=(1-\kappa)2+2\kappa0=2(1-\kappa).$$
Projection formula for the degree-two finite cover gives
$$A^2=2K_S^2=14,\quad A.\mathcal H=8,\quad \mathcal H^2=4.$$
Since $E=2\mathcal H-A$, the remaining formula is direct expansion. In particular the effective specialized root is not contracted by any eventual morphism induced by a basepoint-free positive multiple of $\mathcal B_\kappa$.

## 3. An invariant effective adapted section on this model

This subsection deliberately does not invoke a Kulikov model or a stable Proj.

Fix rational $0<\kappa<1$. By Theorem A(5), choose an integral $\mathcal L=d\mathcal B_\kappa$ which is relatively basepoint-free, after replacing $d$ by a positive multiple. Let $\mathscr S$ be any finite collection of central strata for which adaptedness is to be tested. In particular one may include every irreducible central surface component, every irreducible positive-dimensional component of the central singular locus, and any finite set of designated singular/triple points.

For every positive-dimensional member of $\mathscr S$ choose one closed point, and include each zero-dimensional member itself. Close this finite set of points under $G=\langle\iota_{\rm Co},\iota_{\rm dP}\rangle\cong(\mathbf Z/2)^2$, obtaining $P$. Relative basepoint-freeness gives, separately for each $p\in P$, a global section nonvanishing at $p$. A general $\mathbf C$-linear combination therefore gives $s\in H^0(\mathfrak X_\delta,\mathcal L)$ nonvanishing at every point of $P$. Using the natural actions on the invariant bundles $A$ and $\mathcal H$, form the norm section
$$\sigma=\prod_{g\in G}g^*s\in H^0(\mathfrak X_\delta,\mathcal L^{\otimes4}).$$
Then $\sigma$ is $G$-invariant and nonzero at every point of $P$, so $\operatorname{div}(\sigma)_0$ contains no member of $\mathscr S$. Its bundle is $4d\mathcal B_\kappa$, relatively ample, and its generic restriction lies in the linear system of the prescribed $B_\kappa$ class. This is a valid orbit-product argument now that the actual relatively ample extension has been supplied; it is not being used before a chamber exists.

## 4. Precise remaining central obstruction

The remaining problem is exactly the central geometry of (2.1), together with all singularities away from the fixed-node chart:

* if $\delta=0$, one has the explicit **reduced** central double cover $u^2=\overline f_0$ and must find a crepant, equivariant, reduced-SNC modification of it;
* if $\delta=1$, the central cover still has $u^2=0$ after the fixed-node resolution, so a further genuine central modification is indispensable.

Nothing in the contact-one period construction evaluates the leading coefficients of $f$ or the Hessian specialization $\Phi(0,0,Y)$. Thus this report does not assign $\delta$, $f_0$, component multiplicities, or central singularities. It also does not infer regularity of a future small resolution, nor SNC from relative ampleness.

What is gained on the actual arc is nevertheless unconditional for the normalized input: the fixed node has been resolved equivariantly over the whole trait; the dualizing sheaf is trivial; both actions are explicit; the generic marked pair and exact $\mu N_0$ are preserved with base index one; $B_\kappa$ has an actual relatively ample extension and effective $G$-invariant sections; and the effective fixed root has been retained with exact positive degree. ARC-SEMISTABLE is now a statement about further modifying the displayed central cover, not about finding the chamber or transporting $B_\kappa$ from an unidentified model.
