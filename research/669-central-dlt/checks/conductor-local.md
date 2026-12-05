# Two exact local counterexamples to conductor and ramification transport

## Result and scope

This note does **not** construct the accepted marked cusp-245 adapted/dlt model.
It proves two scoped counterexamples relevant to the proposed construction.

1. A regular non-symplectic involution on a smooth threefold with reduced SNC
   central fibre need not satisfy the normalized conductor formula printed as
   `(4.1)` in `central-ramification-proof.md` when distinct meeting central
   components are exchanged. The flat limit of the old branch carries a
   nonreduced correction that is invisible in the ramification of the normalized
   central cover. Thus `(4.2)` is not unconditional either.
2. A regular involution on a smooth total space can acquire a pointwise-fixed
   exceptional curve after minimal resolution of a central $A_1$. I compute the
   complete resolution, second quotient, branch multiplicity and discrepancies.
   The correction on the resolved quotient is obligatory, while no branch
   divisor passes through the contracted $1/4(1,1)$ point.

The first chart is an affine local model, not a proper marked K3 family. It is
excluded by the adapted-divisor hypothesis of `qst:coble-global-dlt-realization`,
and also violates its sufficient condition (A). It is therefore **not** a
counterexample to the original question with all of its hypotheses. It is a
counterexample to using regularity, smoothness and
reduced SNC alone to justify the conductor/branch formula on an unadapted
section-ring or root-retaining model. The second example likewise does not
refute the restricted no-jump theorem: its central fibre is not SNC.

No global marking, regular action, effective root, or the accepted
$A.\alpha=2$ noncontraction statement is revisited here. No retracted arc is
used. In particular, the $A_1$ component below has its exceptional root
contracted by its polarization; it is not offered as the accepted cusp-245
component or as evidence that the accepted noncontracted root must contract.

All varieties below are over $\mathbf C$.

## 1. The exchanged-branch chart

### 1.1 Total quotient and fixed locus

Put
$$
\mathfrak X=\mathbf A^3_{x,y,z},\qquad t=yz,\qquad
\sigma(x,y,z)=(x,z,y).
$$
The total space is smooth, $t=0$ is reduced SNC, and $\sigma$ is regular over
the base. It negates the logarithmic canonical generator:
$$
\sigma^*\left(\frac{dx\wedge dy\wedge dz}{yz}\right)
=-\frac{dx\wedge dy\wedge dz}{yz}.
$$
Fundamental invariants for the transposition give
$$
\mathfrak V=\mathfrak X/\sigma
 =\operatorname{Spec}\mathbf C[x,a,b],\qquad
 a=y+z,\quad b=yz,\quad t=b.
$$
Taking invariants commutes with base change by the Reynolds projector.
Consequently
$$
Z:=\mathfrak V_0=\mathbf A^2_{x,a}
$$
is a **smooth, normal** central fibre.

The total fixed surface and its branch image are
$$
\mathfrak F=(y=z),\qquad
\mathfrak C=(a^2-4b=0),\qquad
 q^*\mathfrak C=(y-z)^2=2\mathfrak F.
$$
For $t\ne0$, $\mathfrak F_t$ consists of the two curves
$y=z=\pm\sqrt t$. On $t=0$, however, $t|_{\mathfrak F}=y^2$, so the fixed
surface's central fibre is nonreduced and its reduced support is the double
curve $y=z=0$.

### 1.2 The normalized central cover has no ramification but has a conductor upstairs

Upstairs,
$$
X_0=(yz=0),\qquad
\nu_X:\widetilde X=\mathbf A^2_{x,y}\sqcup\mathbf A^2_{x,z}\longrightarrow X_0.
$$
The first displayed plane is the normalization of $z=0$, and the second is the
normalization of $y=0$. Since $Z$ is already normal, $\nu_Z$ is the identity.
On the two planes the normalized cover is respectively
$$
(x,y)\longmapsto(x,y),\qquad (x,z)\longmapsto(x,z),\qquad a=y\ \text{or}\ a=z.
$$
Both maps are isomorphisms. There is no divisorial ramification on the
normalized central cover, so in the notation of the cited note
$E_0=C_0=0$. This is consistent with its no-new-ramification support lemma.

The conductor is nevertheless different upstairs and downstairs. For
$S=\mathbf C[x,y,z]/(yz)$, normalization and its conductor are
$$
S\hookrightarrow \mathbf C[x,y]\times\mathbf C[x,z],
\qquad \mathfrak C_{S/\widetilde S}=(y,z).
$$
On the two normalization components the reduced conductors are respectively
$(y=0)$ and $(z=0)$. Write their disjoint union as $D_X$. Since $Z$ is normal,
its conductor satisfies
$$
D_Z=\varnothing.
$$
Hence
$$
\boxed{\widetilde q^{\,*}D_Z=0\quad\text{but}\quad D_X\ne0.}
$$
This directly contradicts the literal unrestricted identity
$\widetilde q^{\,*}D_Z=D_X$ asserted before `(4.1)` in
`central-ramification-proof.md`. Furthermore,
$$
K_{\widetilde X}+D_X
\ne \widetilde q^{\,*}(K_Z+D_Z+\tfrac12 C_0)
=\widetilde q^{\,*}K_Z,
$$
so `(4.1)` and the claimed unconditional specialization of `(4.2)` cannot be
used in this chart. The failure is in conductor and multiplicity transport, not
in the theorem ruling out a new ramification curve on a component interior.

### 1.3 The exact flat-limit correction

Let $L=(a=0)\subset Z$. The flat central restriction of the total branch
divisor is
$$
\mathfrak C|_{t=0}=(a^2=0)=2L,
$$
which is nonreduced. On either normalization component upstairs,
$\widetilde q^{\,*}L$ is precisely its conductor line. The correct central
log-crepant identity in this chart is therefore
$$
\boxed{K_{\widetilde X}+D_X
 =\widetilde q^{\,*}(K_Z+L)
 =\widetilde q^{\,*}\left(K_Z+D_Z+\tfrac12(2L)\right).}
$$
Thus retaining only the reduced normalized-cover branch $C_0=0$ loses exactly
$D_X$. One must either retain the full schematic flat limit of the old branch
or make an equivariant modification that excludes this chart.

Here is the independent hand check at a general point of $L$: on the component
$z=0$, $a=y$, so $L$ pulls back to $y=0$, exactly the conductor. The second
component is identical after replacing $y$ by $z$. No calculation based on a
fan or component label enters this argument.

Finally, $\mathfrak F$ contains the central double curve $y=z=0$. Every
$\mathfrak P\ge\mathfrak F$ therefore contains a central stratum. The two
central components meet but are exchanged, so condition (A) also fails. This
chart cannot occur under the original adapted-$\mathfrak P$ hypotheses. Its
purpose is to identify the missing condition, not to violate hypotheses that
explicitly exclude it.

## 2. A central $A_1$ and ramification after resolution

### 2.1 An actual family and its projective realization

A completely explicit local model is
$$
\mathfrak T:\quad XY-Z^2=t\subset\mathbf A^4_{X,Y,Z,t},
\qquad \sigma(X,Y,Z,t)=(-X,-Y,-Z,t).
$$
The total space is smooth because $\partial(XY-Z^2-t)/\partial t=-1$. The
fibres over $t\ne0$ are smooth, the central fibre has one $A_1$ point, and the
only fixed point of $\sigma$ in this affine model is the central singular
point. It also negates the relative logarithmic canonical generator: the
residue form $(dX\wedge dY)/(2Z)$ is anti-invariant. In particular there is no
divisorial fixed locus before resolution.

The projective family in `research/669-fixed-root-central-model/checks/component.md`
realizes the same local phenomenon. For independent reference, its equation is
$$
z^2=(x^4+1)w^2+q(x)\big((x-1)^2+t(x+1)^2\big),
\qquad q=\sum_{j=0}^5x^{2j},
$$
a double cover of $\mathbf F_4$, with
$$
\sigma(x,w,z)=(x^{-1},-w/x^4,-z/x^6).
$$
At $p=(1,0,0,0)$ its gradient is
$$
(F_x,F_w,F_z,F_t)=(0,0,0,-24),
$$
and its central quadratic part is
$$
z^2-2w^2-6(x-1)^2.
$$
Thus the total space is regular at $p$ and the central singularity is $A_1$.
Also $d\sigma_p=-\mathrm{id}$ on its Zariski tangent space. The values
$c_t(1)=24t$ and $c_t(-1)=24$ independently show that the possible off-boundary
fixed points at $x=\pm1$ occur only at $p$ in the central fibre. The exact
algebraic calculations below can be read either in the model $\mathfrak T$ or
at $p$ in this projective family.

### 2.2 The minimal resolution and the lifted fixed curve

Write the central $A_1$ as
$$
S_0=(XY=Z^2)=\mathbf A^2_{U,V}/(U,V)\sim(-U,-V),
\qquad X=U^2,\quad Y=V^2,\quad Z=UV.
$$
Let $V=(\mathrm{Bl}_0\mathbf A^2)/\pm1$. In one chart put
$$
a=V/U,\qquad u=U^2.
$$
On the blowup chart $(a,U)$, the presentation involution sends $(a,U)$ to $(a,-U)$.
Its invariant coordinates are $(a,u)=(a,U^2)$, so the quotient is smooth. The map to $S_0$ is
$$
(X,Y,Z)=(u,a^2u,au).
$$
The other chart has coordinates $(b,v)=(U/V,V^2)$, with transition
$$
b=a^{-1},\qquad v=a^2u.
$$
Hence $V\to S_0$ is the crepant minimal resolution, with exceptional
$\Gamma=(u=0)\cong\mathbf P^1$ and $\Gamma^2=-2$.

The central action $(X,Y,Z)\mapsto(-X,-Y,-Z)$ is induced by
$(U,V)\mapsto i(U,V)$. On the resolution chart this is
$$
\sigma(a,u)=(a,-u).
$$
Therefore the lift is regular and
$$
\operatorname{Fix}(\sigma|_V)=\Gamma
$$
near the exceptional curve: $\Gamma$ is pointwise fixed, not merely invariant.
This is a divisorial ramification curve created by central resolution.

### 2.3 Exact quotient and discrepancies

Let $\psi:V\to W=V/\sigma$. The quotient has the smooth chart
$$
(a,r)=(a,u^2).
$$
Put $B=\psi(\Gamma)=(r=0)$. Then
$$
\boxed{\psi^*B=2\Gamma,\qquad B^2=-4,}
$$
because $(2\Gamma)^2=-8$ and $\psi$ has degree two. Riemann--Hurwitz gives
$$
K_V=\psi^*\left(K_W+\frac12B\right).
$$
If one omits $B/2$ on $W$, the pulled-back log divisor differs from the actual
one by exactly $-\Gamma$. This is not an optional branch term.

Since $B\cong\mathbf P^1$ lies on the smooth surface $W$, adjunction gives
$K_W.B=2$. Contracting it, $\mu:W\to Q=S_0/\sigma$, yields
$$
\boxed{K_W=\mu^*K_Q-\frac12B,}
$$
because $2=a(-4)$. The exceptional discrepancy is $-1/2$.

The contracted singularity is exactly $1/4(1,1)$: the original presentation
group $\pm1$ and the lift of $\sigma$ are generated by scalar multiplication by
$i$ on $\mathbf A^2_{U,V}$. Every nonidentity element of this $\mu_4(1,1)$
action fixes only the origin in codimension two. Thus **there is no divisorial
branch through the quarter point on $Q$**. The isolated fixed point on $S_0$,
the fixed curve $\Gamma$ on $V$, and the branch curve $B$ on $W$ are three
different objects on three different models.

For the log polarization comparison, suppose $R_W$ is a $\mathbf Q$-Cartier
branch/polarization divisor with $R_W.B=2$, and put $R_Q=\mu_*R_W$. Intersecting
with $B$ proves
$$
\mu^*R_Q=R_W+\frac12B.
$$
Consequently, for any reduced boundary $D$ disjoint from $B$,
$$
\boxed{
\mu^*\left(K_Q+D_Q+\varepsilon R_Q\right)
=K_W+D+\frac{1+\varepsilon}{2}B+\varepsilon R_W.}
$$
Using $1/2B$ instead of $(1+\varepsilon)B/2$ on the left side of the resolved
pair is not log-crepant with the contracted pair.

### 2.4 Scoped $k=1$/quarter comparison for the $\mathbf F_4$ component

For the explicit $\mathbf F_4$ component, the cited class $M=C_{-}+6F$ has
$M^2=8$. The double cover and crepant resolution therefore give
$H^2=16$ and $H.\Gamma=0$. With $R=H-\Gamma$ one obtains
$R^2=14$, $R.\Gamma=2$, and the corresponding $R_W.B=2$.
On that resolved component $K_V+D=0$, so the **quarter-crepant** log class from
Section 2.3, which has root weight $k=1$, pulls back to $\varepsilon H$.

This gives three independent checks concerning that particular $k=1$ boundary.

* The unresolved $k=1$ log class has degree zero on $B$:
  $$
  2+\frac{1+\varepsilon}{2}(-4)+2\varepsilon=0.
  $$
  It is big and nef but not ample, so this unresolved quarter-crepant
  presentation is not yet a KSBA-stable pair; $B$ must be contracted for this
  boundary.
* Contracting $B$ gives normalized log volume $H^2\varepsilon^2/2
  =8\varepsilon^2$.
* Replacing $(1+\varepsilon)/2$ by $1/2$ pulls back to $\varepsilon R$ and
  gives the different naive volume $R^2\varepsilon^2/2=7\varepsilon^2$.

The nullity assertion is only for the $k=1$ quarter-crepant boundary. It is not
an assertion that every differently weighted root-retaining pair is non-ample;
such a pair must be tested with its own root weight $k$. All these statements
are scoped to the abstract $\mathbf F_4$ component. They neither identify its
period with cusp 245 nor override the accepted noncontraction $A.\alpha=2$ on
the actual section-ring family.

## 3. Exact acceptance-clause diagnosis

The counterexamples support the following precise conclusions.

1. **Literal formula that needs qualification.** The identity
   $\widetilde q^{\,*}D_Z=D_X$, and hence `(4.1)--(4.2)` of
   `central-ramification-proof.md`, is false without excluding exchanged
   meeting components or otherwise retaining their flat-limit correction.
   Section 1 is a complete counterexample. The restricted no-new-support result
   in Corollary 2.4 is not contradicted.
2. **Original global-dlt question.** No counterexample to
   `qst:coble-global-dlt-realization` with all its original hypotheses is
   claimed. Section 1 fails both its no-central-stratum condition on
   $\mathfrak P$ and condition (A). If a proposed model wants to apply that
   question or the normalized quotient calculation, it must prove those
   hypotheses on the actual model. Regularity of the involutions on the
   quasi-polarized section-ring model does not itself do so.
3. **Equivariant-contraction acceptance.** In
   `prob:cusp2-equivariant-contraction`, the unsupported step in a candidate
   that merely cites regular total actions and an effective old root is the
   assertion of the *full* Hurwitz boundary, conductor and log-crepant
   contracted comparison. Section 2 shows that after an arbitrary central
   resolution a new $\Gamma$ can occur; on its resolved quotient $B/2$ is
   mandatory, while inserting a branch divisor through the contracted quarter
   point would be wrong. Noncontraction of one old cycle does not exhaust the
   central fixed locus.
4. **Stable Proj acceptance.** For `prob:stable-proj`, relative Proj and
   regular separated extension do not establish stability without ampleness
   and base change on the correct log divisor. Section 2.4 is an explicit
   component in which the $k=1$, quarter-crepant unresolved class is null on
   $B$ and must be contracted for that boundary. It does not decide ampleness
   for a differently weighted root-retaining pair and is not a determination
   of which curves survive in the accepted cusp-245 model.

Accordingly, the fixed inputs do not, by the arguments tested here, prove the
required actual adapted/dlt or stable pair. A candidate that asserts
$\Xi_0=0$ and normalized conductor transport merely from regularity and the
old effective root is false as a general implication. Under the actual
smooth-semistable-adapted hypotheses, however, these counterexamples do not
apply. The remaining obligation is therefore an actual cusp-245 equivariant
adapted model and its complete fixed-locus/conductor computation; universal
nonexistence is not asserted.

## 4. Exact computation record

The independent script `verify_local.py` uses symbolic polynomial arithmetic
and the displayed intersection equations. It checks the symmetric invariants
through degree eight, the double fixed-plane pullback, the nonreduced central
branch, both reciprocity identities, the total gradient and quadratic terms of
the projective family, every resolution coordinate identity, the quarter-cover
action, both discrepancies, the log-crepant coefficient, and the stability and
volume arithmetic.

Command:
```sh
python3 -u verify_local.py > verify_local.out
```
It exited zero. The final lines of `verify_local.out` are:
```text
PASS contracting discrepancy is -1/2
PASS R_Q pullback correction is +B/2
PASS log-crepant branch coefficient is (1+epsilon)/2
PASS unresolved quarter-crepant k=1 log class is null on B
PASS scoped contracted and naive volumes are 8 and 7
ALL 34 EXACT CHECKS PASSED
```
The small hand checks are the direct substitutions in Sections 1.3 and 2.3:
$a=y$ identifies a conductor line with $L$, and $2-2(1+\varepsilon)+2\varepsilon=0$
is the null-curve equation. No repository source or other member directory was
modified.
