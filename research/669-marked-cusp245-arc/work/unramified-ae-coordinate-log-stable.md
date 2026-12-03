# A compatible cusp-245 root and Type-II logarithm on an actual equivariant degeneration

## Result and scope

This note gives a corrected positive answer to the single compatible-marking question. The root is the *actual* Heegner root $\delta=e-f$, not the old vector $w_9=e_3-e_2$. With $u=e'$ and a primitive null vector $\lambda$ in $u^\perp/u$, the operator

$$
Nx=(x,\lambda)u-(x,u)\lambda
$$

is integral, skew and square-zero, commutes with the actual full K3 covering involution, and kills both the fixed exceptional root and the actual polarization. Its isotropic span is the cusp-245 plane.

The geometric input is not the old dominance argument. I use the fine analytic moduli of *fully marked one-node cover tuples*, whose period space was identified explicitly. Pulling back its universal family along the marking torsor of a contact-one branch produces an actual equivariant K3 degeneration without a ramified function-field extension. The monodromy is unipotent, so the Kulikov completion requires no further base change. This avoids the two ways in which the old argument changed or failed to produce $N$.

I do **not** prove the old $w_9$ dictionary, a $C_9,C_{10},C_{11}$ effective diagram, regularity of $w_{\alpha_{10}}\iota_{\rm En}$ on an unchanged effective model, the direct Coble quotient/conductor formula, or the stable-component classification. Those are separate geometric problems. The family constructed here uses the actual reflected second involution $J_{\rm dP}=w_\delta I_{\rm dP}$, not the unreflected rank-two representation noted in the question.

## 1. Coordinates and the corrected cusp dictionary

Use $L_{K3}=U_1\perp U_2\perp U_3\perp E_{8,1}\perp E_{8,2}$ with basis $e_0,\dots,e_{21}$ as in `thm:theta-co-coordinates`. Put

$$
\delta=e_0-e_1,\qquad \zeta=e_0+e_1,\qquad
u=e_2-e_4,\qquad f'=e_3-e_5,
$$

$$
D_i=e_{5+i}-e_{13+i}\quad(1\le i\le8).
$$

Here $T_{\rm Co}=\delta^\perp$ has integral basis $\zeta,u,f',D_1,\dots,D_8$, and $I_{\rm Co}=-\theta_{\rm Co}$ is $-1$ on this lattice. The actual polarization and exceptional class are

$$
H=e_2+e_3+e_4+e_5,\qquad \alpha=\delta=e_0-e_1.
$$

They are fixed by both actual involutions, with $H^2=4$, $\alpha^2=-2$ and $H.\alpha=0$.

Define the transported $D_{16}$ radical by

$$
\boxed{\lambda=2\zeta-4D_1-5D_2-7D_3-10D_4-8D_5-6D_6-4D_7-2D_8.}
$$

Equivalently, $\lambda=2(e+f)-4a_1-5a_2-7a_3-10a_4-8a_5-6a_6-4a_7-2a_8$ in the basis $(e,f,e',f',a_1,\dots,a_8)$. Direct substitution gives

$$
\delta.u=\delta.\lambda=0,\qquad
u^2=\lambda^2=u.\lambda=0.
$$

The radical and root have the following independently checked transports and source identifications:

1. The map $\psi$ sending $e_2\mapsto e_1$, $e_3\mapsto e_0$, the first $E_8$ identically and the second $E_8$ by $-\mathrm{id}$ is an isometry $U_2\perp E_8^2\to U_1\perp E_8^2$. Applying it to the nineteen displayed cusp roots sends the old central root to $\delta=e_0-e_1$, and sends the old displayed null vector precisely to the $\lambda$ above. Its coordinates remain $\ell=(0,1,0^7,0,0^7,1,0)$. The independent source theorem `thm:coble-cusp-admissibility(2),(4)` gives the same root identification directly: the Sterk cusp-2 white root 10 is $\pm\delta$ and descends to the $\{2,4,5\}$ incidence. It is not $w_9$.
2. The three primitive lines $\mathbb Z u$, $\mathbb Z\lambda$ and $\mathbb Z(u+\lambda)$ have Enriques cusp labels $2,5,4$, and the greatest common divisor of the plane's $2\times2$ coordinate minors is $1$. Hence the primitive isotropic plane $\langle u,\lambda\rangle$ is the $245$ plane. The one-cusp modular group is $\Gamma(2)$ and its degree is six. The non-$u$ coefficients have greatest common divisor one, certifying that $\lambda$ is primitive in $u^\perp/u$.

The explicit transport and all the $\ell$-coordinates are checked in `cusp245_exact.py`. No assertion is made that the old $w_9$ vector is fixed by $I_{\rm Co}$.

Neither fact asserts an effective curve configuration on a central component. The effectiveness used below comes instead from the universal one-node family.

## 2. Exact operator and discriminant comparison

Define $N$ on the full K3 lattice by the displayed formula above.

**Proposition 2.1.** The following hold.

1. $N\ne0$, $N^2=0$ and $N$ is skew-adjoint.
2. $N\alpha=N H=0$ and $N\lambda=Nu=0$.
3. If $I$ is either actual involution, then $[N,I]=0$.
4. $\exp N\in\ker\rho\subset\widetilde O^+(T_{\rm Co})\subset\Gamma_{{\rm Co},2}$, where $\rho$ is the discriminant representation.
5. $\exp(N/2)$ is integral but is not in the block-stabilizing group $P=O(q_{U(2)})\times O(q_{E_8(2)})$, hence is not in $R_{\rm gent}$.

**Proof.** Assertions (1) and (2) follow from the mutual isotropy and the displayed orthogonality. For (3), each actual $I$ fixes $\alpha,H$ and negates $u,\lambda$. For every $x$,

$$
NIx=(x,I\lambda)u-(x,Iu)\lambda=-Nx,
$$

while $INx=-Nx$ because $\operatorname{im}N\subset T_{\rm Co}$. This is a direct full-lattice computation, not an assertion that the involution is central. The actual covering operator is $I_{\rm Co}=w_\delta I_{\rm En}=-\theta_{\rm Co}$; the second is $J_{\rm dP}=w_\delta I_{\rm dP}$.

Write $B$ for the underlying integral module of $T_{\rm Co}$ with its unscaled form. The nonvanishing rules are

$$
N\zeta=4u,\qquad Nf'=-2\lambda,\qquad Nu=0,
$$

and the other nonzero values are multiples of $u$ coming from the $D_i$. In particular $N(B)\subset 2B$. Since $T_{\rm Co}^\vee/B\cong B/2B$, $\exp N=1+N$ is discriminant-trivial. It is joined to the identity by $\exp(sN)$, so is in the stable positive subgroup. On the other hand

$$
\exp(N/2)(f'/2)-f'/2=-\lambda/2.
$$

Modulo $B$, the residual class has nonzero $E_8(2)$ component $(D_2+D_3)/2$ (up to sign). The full expression is $-\zeta+2D_1+\frac52D_2+\frac72D_3+5D_4+4D_5+3D_6+2D_7+D_8$. Thus $\exp(N/2)$ moves the dual class $f'/2$ of the $U(2)$ block out of that block, so it cannot stabilize the direct-sum decomposition defining $P$. The matrix and all these identities are checked in `cusp245_exact.py`. $\square$

For completeness, the independent exhaustive cusp computation was rerun as `coble_index_check_rerun.out`: on the cusp-2 $S_1$ stratum, $N_c\cap P=\{1\}$ and $[N_c:N_c\cap P]=256$. Consequently the primitive normal generator available to the actual degree-two monodromy group in this direction is $\exp N$, not $\exp(N/2)$. This is the normal/discriminant comparison omitted by the old argument; primitivity of $\lambda$ alone would not prove it.

There is also an explicit Hodge-orbit certificate. Put

$$
\Omega=f'+\frac12u-i\zeta,\qquad v=N\Omega=-4iu-2\lambda,
\qquad \Omega(z)=\Omega+zv=\exp(zN)\Omega.
$$

Directly, $\Omega^2=\Omega.v=v^2=0$, $\Omega.\bar\Omega=4$ and $v.\bar\Omega=-16i$. Hence

$$
\Omega(z)^2=0,\qquad
\Omega(z).\overline{\Omega(z)}=4+32\operatorname{Im}z.
$$

This is a positive Type II nilpotent orbit with the displayed logarithm, checked symbolically in `cusp245_exact.py`.

## 3. The actual one-node family over the contact-one branch

### 3.1 A branch whose generic periods are realized one-node tuples

Let $Y$ be the normalized contracted-pair semitoroidal closure and $D_{245}$ the boundary divisor attached to the above isotropic direction. Choose $p$ very generally on $D_{245}$: it lies over the open $245$ Baily--Borel curve, in the regular locus of $Y$ and the smooth locus of the reduced discriminant, and off the proper residual fixed loci.

The repaired forward Horikawa dominance argument gives a nonempty Zariski-open $V$ contained set-theoretically in its period image. The tangent-controlled curve lemma gives an integral algebraic curve $C$ through $p$, smooth at $p$, with $\operatorname{ord}_p(q|_C)=1$ for the reduced normal equation $q$, and with generic point in $V$. This is not an arbitrary hyperplane section. After removing finitely many other points, its punctured analytic germ $C^\circ$ therefore consists entirely of periods of actual one-node tuples.

### 3.1.1 The restricted AE23 Type II coordinate and its translation

I now identify the coefficient locally, rather than infer it from group inclusion.

AE23, Proposition 4.13 describes the Type II unipotent quotient as an open subset of a punctured holomorphic disk bundle. In the upper-half-plane model of that proposition, the central $\mathbb Z$ acts by translation $z\mapsto z+1$ on the fibre. Definition 4.14 adds the zero section of this bundle. Thus, in each smooth point of the added boundary, $q_{\rm AE}=e^{2\pi i z}$ is an analytic coordinate whose zero divisor is the Type II boundary divisor. A loop whose $q_{\rm AE}$-value has unit winding lifts precisely to the translation $z\mapsto z+1$.

For the direct Coble restriction in the ray $\mathbb R_{\ge0}\lambda$, the integral central translation is $\exp N$. Here is the complete scalar check. The content of the integral matrix $N$ is $2$: write $N=2M$ with $M$ primitive integral. If $\exp(rN)$ is integral for $r\in\mathbb Q$, then $2r\in\mathbb Z$, so $r=k/2$. The actual arithmetic subgroup is discrete, hence its elements in this one-parameter direction form $\exp(r_0\mathbb ZN)$. Section 2 proves that the case $r_0=1/2$ does not occur and that $1$ occurs. It follows that $r_0=1$. No other fractional coefficient remains. The independent $S_1$ calculation confirms the same conclusion without using the matrix-content shortcut: the full unipotent direction in $R_{\rm gent}$ meets the discriminant-block group only through $\exp(kN)$, $k\in\mathbb Z$.

The translation cannot be zero either: $\lambda\ne0$ gives $\operatorname{rank}N=2$, and AE23's Type II construction supplies an actual nontrivial disk coordinate at every point of the open boundary stratum. In other words, the restricted translation group is exactly
$$\{\exp(kN):k\in\mathbb Z\},$$
and its positive generator is $\exp N$.

Finally, $p$ was chosen with the residual Type II quotient a local analytic isomorphism. Therefore $q_{\rm AE}$ and the reduced normal equation $q$ used in the tangent construction have the same smooth zero divisor at $p$; their ratio is a nonvanishing analytic unit. The construction of $C$ proves not only $\operatorname{ord}_p(q|_C)=1$, but the required sharper statement
$$\boxed{\operatorname{ord}_p(q_{\rm AE}|_C)=1.}$$
Writing $t=t_0e^{2\pi i\theta}$ on a small positively oriented circle now gives $q_{\rm AE}$ winding number one. Lifting to AE23's upper-half-plane model produces $z\mapsto z+1$, i.e. exactly $\exp N$. A lift producing $\exp(mN)$ would have winding $m$, so $m=1$; a trivial lift would have winding zero. There is consequently no remaining local coefficient to absorb by base change, and no later base change is used.

### 3.2 Replacing the finite function-field lift by the genuine marked moduli torsor

Theorems `thm:B24` and `thm:B25` identify the fine analytic space $N_{\rm lab}$ of fully marked one-node cover tuples with their explicit period open $O$. The marked objects carry a smooth resolved K3 family, both regular involutions, the degree-four class $H$, the pointwise-cover-fixed exceptional divisor $E$, and the prescribed singular contraction. Full markings preserve all these labels.

The quotient construction is now essential. Over $C^\circ$, form the principal marking bundle $P$ associated with the arithmetic period quotient. It comes with a $\Gamma_{\rm lab}$-equivariant map $P\to O$: the generic point of $C$ was chosen precisely in the realized one-node image. Pull back the universal one-node family from $N_{\rm lab}\simeq O$ to $P$. An element of $\Gamma_{\rm lab}$ changes the full marking by the corresponding isometry of the tuple; marked Torelli makes the induced tuple isomorphisms unique. Consequently the family, both actions, $H$, $E$, and the contraction descend to a genuine analytic family over $C^\circ$.

This is a family of actual K3 covers, not merely the arithmetic local system on a quotient stack. It avoids the invalid inference that dominance supplies a parameter point over a preselected generic function field. It also avoids any finite extension $K'/K$ and hence any hidden ramification index at $p$.

Choose a reference fibre and its full K3 marking $m$ from this universal construction. Gauss--Manin transport gives the global marked local system. By `thm:coble-vhs-marking-cover`, its monodromy is computed by the same marking bundle used above. Hence the positively oriented loop has $\log T=N$ exactly. The involutions are flat automorphisms of this local system; their full cohomological actions are those verified in Section 2.

Griffiths transversality gives $N(F^p)\subset F^{p-1}$: $N$ is the nilpotent-orbit generator of the local period map, and $\exp(sN)$ is its nilpotent orbit. The fixed classes $H$ and $\alpha=[E]$ are horizontal, and the exact formula verifies once again that $N$ kills them. Finally, the coarse contracted-pair map of this descended family agrees with the original $C^\circ$, since it is the prescribed contraction of the same actual tuple and the actual contracted-pair period map is generically injective on this locus.

## 4. Completion and effective fixed-curve specialization

The monodromy on $C^\circ$ is integral unipotent $\exp N$. The unipotent case of Kulikov--Persson--Pinkham therefore gives a Kulikov model over the same disc, with modifications but no new base parameter. The precise no-further-base-change formulation is also stated directly in Hassett--Tschinkel, *Rational points on K3 surfaces and derived equivalence*, Theorem 35 and its proof ([arXiv:1411.6259v2](https://arxiv.org/html/1411.6259v2)). AE23, Theorem 3.13 gives the same formula for the logarithm, so $N^2=0$ makes this Type II. The displayed $\lambda$ is primitive in $u^\perp/u$, as recorded in `prop:cusp2-245-typeii-model`, so there is one elliptic double curve.

For the log-stable completion, fix $0<\kappa<1$ and $0<\epsilon\ll1$, and use the two marked divisors $R,E$ of the actual one-node family. On the punctured fibres $B_\kappa=R+\kappa E$ is ample and the small-coefficient pair is stable. Extend $B_\kappa$ to the adapted Kulikov/divisor model. AE23, Definition-Theorem 3.12 and the relative section-ring argument then give its marked log-stable model: $K$ is numerically trivial on the Kulikov model, and the relative Veronese section ring commutes with restriction to the central fibre. No additional ramified substitution is introduced at this step; the input to these constructions is the unramified Kulikov model just supplied. ABIP, Definitions 2.11--2.12 and Theorem 2.13 ([arXiv:2108.07402v2](https://arxiv.org/html/2108.07402v2)), is the fixed-dimension, fixed-volume, two-divisor properness/separatedness result for this supplied marked family, not a substitute for it.

The fixed group is finite. Pulling the resulting stable model back by either involution produces another stable completion with the same generic family. Separatedness identifies it with the original one and intertwines the involution. Thus **both** actions extend regularly to this chosen log-stable model; this is an equivariance check on actual stable models, not a claim that arbitrary birational actions on every modified Kulikov model are regular.

Now return to the regular adapted divisor model before any subsequent modification. Let $\mathscr E$ be the closure of the universal exceptional divisor $E$. It is an effective Cartier divisor, flat over the disc; its central effective cycle $\mathscr E_0$ is nonempty, and its numerical class is the specialization of the constant horizontal class $\alpha=\delta$. The adapted polarization extends $H$. No regularity of an induced birational action on this intermediate model is asserted. On the associated log-stable model, take the nonempty one-dimensional part of the marked central exceptional cycle. Separation supplies both actions there; the inclusion of the generic exceptional family in the covering fixed scheme is closed, so the marked central effective cycle is also pointwise fixed by the covering action and preserved by the other action. No purity, irreducibility or arithmetic-genus claim is needed. The forward contracted-pair germ has the original coarse limit on $D_{245}$ by the end of Section 3.

Thus the same genuine degeneration carries simultaneously: the global K3 marking; the effective exceptional root $\delta$ identified with the cusp-2 root; $N$ and its Hodge shift; both flat regular involutions; $H$ with $H.\delta=0$; and the effective fixed-curve specialization. These are exactly the links that the old $w_9$ transport and the finite function-field lifting argument failed to supply.

## 5. Verification record and exact limits

Commands run from this member directory:

```sh
python3 cusp245_exact.py > cusp245_exact.out 2>&1
python3 ../../../.scratch/issue669-rectangle-correction/research/669-marked-cusp245-arc/work/coble_index_check.py > coble_index_check_rerun.out 2>&1
```

Both exited zero. The first is independent integer arithmetic on the full 22-dimensional K3 lattice. It checks both actual actions, all pairings, $N^2=0$, skewness, both commutators, $N\alpha=NH=0$, isometry of $\exp N$, evenness on $B$, and the mixed-discriminant-block example. The second independently reproduces the $S_1$ index $256$ for the normal unipotent direction.

What remains outside this note is not another marking condition. It is the separate geometric analysis of the direct Coble quotient: the precise contracted configuration, global conductor and branch formula, the retained $\widetilde D_{16}$ normalization and stable-quotient component, and any proposed $C_9,C_{10},C_{11}$ effective dictionary. None is inferred from the present construction.
