# A compatible cusp-245 root and Type-II logarithm on an actual equivariant degeneration

## Result and scope

The original transported vector \(\lambda\), root \(\delta=e-f\),
and full logarithm
\[
 Nx=(x,\lambda)u-(x,u)\lambda
\]
are the ones used in the corrected cusp-245 construction. Sections
1--2 retain their lattice and discriminant calculation. The actual
chart arc and cyclic descent are proved before the residual toroidal
quotient; the algebraic stable completion of the prescribed
\(R+\kappa E\) pair is obtained after the finite covers recorded in
[corrected-cusp245-marking.md](corrected-cusp245-marking.md).
Its full logarithm is \(mN\). The genus-zero stable-root and complete
central quotient/conductor requirements of the original problem
remain in force.

## 1. Coordinates and the corrected cusp dictionary

Use $L_{K3}=U_1\perp U_2\perp U_3\perp E_{8,1}\perp E_{8,2}$ with basis $e_0,\dots,e_{21}$ as in `thm:theta-co-coordinates`. Put

$$
\delta=e_0-e_1,\qquad \zeta=e_0+e_1,\qquad
u=e_2-e_4,\qquad f'=e_3-e_5,
$$

$$
D_i=e_{5+i}-e_{13+i}\quad(1\le i\le8).
$$

Here $T_{\rm Co}=\delta^{\perp T_{\rm En}}$ has integral basis $\zeta,u,f',D_1,\dots,D_8$, and $I_{\rm Co}=-\theta_{\rm Co}$ is $-1$ on this lattice. The actual polarization and exceptional class are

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
5. $\exp(N/2)$ is integral on $T_{\rm Co}$, but its discriminant action is not in $P=O(q_{U(2)})\times O(q_{E_8(2)})$; hence it is not in $R_{\rm gent}$.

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

The nonzero matrix entries of \(N\) have gcd two:
\(Nf'=-2\lambda\), \(N\zeta=4u\), and \(ND_1=2u\).
If \(aN\) is integral, primitivity of \(\lambda\) forces
\(2a\in\mathbb Z\). The calculation above excludes the only
possible smaller positive scalar, \(a=1/2\), from the block
group. Since \(\exp N\) is a member, the restricted central
subgroup is exactly \(\{\exp(jN):j\in\mathbb Z\}\).
The retained S1 index computation is an independent arithmetic
comparison; contact of an actual arc is still a geometric step.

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

## 3. The chart arc, its full lift, and its marking

[@AE23, arXiv:2101.12186v3, Proposition 4.13 and Definition 4.14] adds the zero
section of a partial toroidal disk bundle. The Type II
Baily--Borel curve is its image, not its divisor. On a small
simply connected boundary-base chart, use the coordinate
\(Q=e^{2\pi iz}\) for the central subgroup just computed.
Its chosen unit meridian corresponds to \(\exp N\).

The chart-arc lemma in
[global-marking.md](global-marking.md), Section 4.2, chooses
\(Q=t\) and transverse base coordinates so that every sufficiently
small nonzero point lies in a genuine Zariski-open of the
Horikawa period image. Its proof restricts the first nonzero
homogeneous term of a local equation of the forbidden locus.
This gives contact one before the residual quotient. It neither
requires nor asserts that the residual quotient is locally
an isomorphism, or that its coarse image has contact one.

To descend the fine actual family, use
\[
 G=\operatorname{id}_{S_{\mathrm{Co}}}\oplus\exp N_T .
\]
This is an integral full K3 isometry fixing \(A,H,\delta\)
and commuting with both actual involutions. The restriction
image \(\Gamma_{\mathrm{lab}}\) alone does not select it.
Strong Torelli with the ample class \(A\) gives unique
endpoint isomorphisms; uniqueness identifies their composites
with the isomorphisms for the powers \(G^j\). This is the
cyclic cocycle required for descent. The proof, including
equivariance of both involutions and actual divisors, is in
global-marking.md, Section 4.3.

The descended punctured analytic family has full oriented
monodromy \(G\). Its marking is a reference-fibre marking
transported equivariantly on the universal cover. For its
actual K3 filtration, skewness gives
\[
 (N\omega,\omega)=0,\qquad
 F^2=\mathbb C\omega,\quad F^1=\omega^\perp,
 \quad NF^2\subset F^1.
\]
All remaining filtration inclusions are automatic. The exact
nilpotent orbit of Section 2 is a separate certificate;
Griffiths transversality does not identify the actual period
map with that orbit.

## 4. Prescribed completion after finite base change

The algebraic family used for completion is the curve in
the proper parameter-graph closure of
[corrected-cusp245-marking.md](corrected-cusp245-marking.md),
Section 4. The actual family is first given full level
structure; the neat toroidal cover has central generator
\(\exp(dN)\), and the normalized curve has contact \(k>0\).
Every further local ramification index \(r_i\) is included in
\[
 m=dk\prod_i r_i,\qquad \log T_{\mathrm{full}}=mN .
\]
This algebraic construction is separate from the analytic
contact-one chart arc. A punctured analytic family is not
formally completed to \(\mathbb C((t))\) merely because its
fibres are projective.

For an algebraic K3 surface with full unipotent monodromy,
[@HT17, arXiv:1411.6259v2, Theorem 35] gives
same-trait Kulikov existence. Its proof uses auxiliary
semistable base changes and returns to the starting trait.
It does not adapt the actual divisor or give regular actions
on a chosen Kulikov model.

For rational \(0<\kappa<1\), Section 5 of the corrected proof
uses the actual section \(aR+a\kappa E\). [@AE23, arXiv:2101.12186v3, Section 3B; @AET23, arXiv:1903.09742v3, Theorem 3.14 and Claim 3.15] allow further base
change for that section, whose local degree belongs to \(m\).
The root closure on the regular adapted model is Cartier,
and its central fibre is a pure genus-zero complete
intersection. Separate Cartier closures there supply a
\(\mathbb Q\)-Cartier \(H=(R+E)/2\) on that model.

For the stable model, [@ABIP23, arXiv:2108.07402v2, Definitions 2.7, 2.11, 2.12 and Theorem 2.13] supplies the completion of the two actual
labels. Its proper separated diagonal extends both generic
involutions uniquely and proves their relations. The
scheme-theoretic root closure stays in the covering fixed
scheme, and its central cycle has positive degree
\(2b\epsilon(1-\kappa)\) for the Cartier log multiple.
Section 6 proves the total-to-central stable plurilog
section-ring comparison.

Separate \(\mathbb Q\)-Cartierness on the stable model,
purity of its ordinary root fibre and identification with
the relative-Mumford label, and the complete central branch
and conductor equation remain requirements of
[problem.md](../problem.md). In particular the one-double-curve
conclusion for a primitive unramified logarithm cannot be
assigned to the final family without accounting for \(m\).
The present note does not eliminate that factor.

## 5. Verification record and exact limits

The retained arithmetic records give the following earlier commands:

```sh
python3 cusp245_exact.py > cusp245_exact.out 2>&1
python3 ../../../.scratch/issue669-rectangle-correction/research/669-marked-cusp245-arc/work/coble_index_check.py > coble_index_check_rerun.out 2>&1
```

Their saved outputs record exit status zero. The first is independent integer arithmetic on the full 22-dimensional K3 lattice. It checks both actual actions, all pairings, $N^2=0$, skewness, both commutators, $N\alpha=NH=0$, isometry of $\exp N$, evenness on $B$, and the mixed-discriminant-block example. The second independently reproduces the $S_1$ index $256$ for the normal unipotent direction.

The original question still requires the geometric analysis of the direct Coble quotient: the precise contracted configuration, global conductor and branch formula, the retained $\widetilde D_{16}$ normalization and stable-quotient component, and any proposed $C_9,C_{10},C_{11}$ effective dictionary. None is inferred from the present construction.
