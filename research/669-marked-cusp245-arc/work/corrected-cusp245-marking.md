# A compatible cusp-245 marking: fold first, then restrict

## Result and normalization

I prove the following finite-base-change statement.  There is an actual
one-node K3-cover degeneration over a punctured disk, approaching the
prescribed open cusp-245 Type II curve, with both regular involutions, the
degree-four polarization and the relative effective fixed curve.  On its full
integral K3 local system there is one marking $m$ such that

* $m([D])=\delta=e-f$, where $D$ is the actual exceptional fixed curve, and
  this $\delta$ is the cusp-2 root $\alpha_{10}$ **after the cusp involution
  has first been applied to the root diagram**;
* the oriented logarithm of Gauss--Manin monodromy is $N=rN_0$ for a positive
  integer $r$ (the ramification index at the completed arc), where $N_0$ is
  displayed in (2) below;
* $N$ is integral, nonzero, skew, has rank two and satisfies $N^2=0$ and
  $N(F^p)\subseteq F^{p-1}$;
* $N$ commutes with both flat involutions, $N\delta=N H=0$, and
  $\delta^2=-2$, $H\cdot\delta=0$;
* the completed stable family has regular extensions of both involutions and
  an effective specialization of $D$, contained in the fixed locus of the
  covering involution.  No smoothness or irreducibility assertion is needed
  for that specialization.

The initial order-one arithmetic branch has logarithm $N_0$.  A degree-$r$
base change at its center has logarithm $rN_0$.  Thus the stronger assertion
with logarithm exactly $N_0$ is precisely the case $r=1$; it is not asserted
unconditionally here.  This distinction does not alter the cusp, the root
marking, or any of the displayed commutation and orthogonality identities.

The argument does **not** identify $\alpha_{10}$ with the unfolded vector
$w_9=e_3-e_2$.  That was the error in the old dictionary.  The corrected
cusp root is obtained by folding first.  Nor does the argument assert
nonexistence of other arcs, an adapted central model, or any conductor
formula.

## 1. The one-node del Pezzo slot is reflected, not unreflected

Let $\widehat X_b$ be a resolved one-node Horikawa cover, with exceptional
curve $D_b$, polarization $H_b$ and commuting involutions
$\iota_{\mathrm{Co},b},\iota_{\mathrm{dP},b}$.  Its del Pezzo invariant
lattice is

$$
S_{\mathrm{dP},b}=\pi^*\operatorname{Pic}(Y)\perp\mathbb Z[D_b],
\qquad \operatorname{rk}S_{\mathrm{dP},b}=3.
$$

Indeed the first summand is $U(2)$ and the second is $\langle-2\rangle$.
Full rank follows from the Lefschetz fixed-locus computation in
`prop:del-pezzo-type-on-the-resolution` and saturation in
`prop:det-saturation-del-pezzo`.  Hence the rank-two formula

$$
S_{\mathrm{dP}}^{\mathrm{unref}}=\Delta(U_2,U_3)\cong U(2)
$$

of `thm:chain-matrices` cannot be conjugate to this one-node slot.

The correction is not a change of root name.  Compose **both** AEGS
involutions by reflection in the root $\delta$, where $\delta^2=-2$:

$$
J_{\mathrm{Co}}=s_\delta I_{\mathrm{En}},\qquad
J_{\mathrm{dP}}=s_\delta I_{\mathrm{dP}},
\qquad s_\delta(x)=x+(x,\delta)\delta .
$$

In the reflected model displayed in
`thm:reflected-pair-integral-gluing`,

$$
J_{\mathrm{Co}}(\delta)=J_{\mathrm{dP}}(\delta)=\delta,
\qquad
S_{\mathrm{dP}}=\Delta U(2)\perp\mathbb Z\delta,
$$

so the invariant rank is three.  That theorem supplies an integral K3
marking of every actual one-node member which carries
$(\iota_{\mathrm{Co},b},\iota_{\mathrm{dP},b})$ to
$(J_{\mathrm{Co}},J_{\mathrm{dP}})$, $H_b$ to $H$, and $[D_b]$ to $\delta$.
Its proof uses the actual quotient and the discriminant-graph gluing, not a
formal lattice isometry alone.  The one-node family is smooth and proper,
its two actions are regular over the base, and $H_b,[D_b]$ are flat;
parallel transport therefore makes this one global marking on the pulled
back arc.  This resolves the rank discrepancy and fixes the actual root
simultaneously.

## 2. Fold-first cusp coordinates

Use the cusp-restriction basis of `coble_cusp2-restricted-semifan.py`:

$$
T_{\mathrm{En}}=U\perp U(2)\perp E_8(2),
$$

with basis $(e,f,e',f',a_1,\ldots,a_8)$.  Put $h=e+f$ and
$\bar a_8=2a_1+3a_2+4a_3+6a_4+5a_5+4a_6+3a_7+2a_8$.
The folded-root representatives used in that record are

$$
(r_1,r_2,r_3,r_4)=(a_4,a_3,a_1,a_2),\quad r_i=a_i\ (5\le i\le8),
$$

$$
r_9=\bar a_8+2f,\qquad r_{10}=\delta=e-f,\qquad r_{10}^2=-2.
$$

Every other $r_i$ have square $-4$.  Also $e'\cdot r_{10}=0$, so
$r_{10}$ descends to the cusp quotient and lifts the same class.  It is the
unique white Heegner root of the folded cusp-2 diagram.  Since
`prop:cusp2-typeii-coble-root` identifies the central cusp root $\alpha_{10}$
with that Coble/Heegner root, the folded cusp marking gives

$$
m([D])=\delta=r_{10}=\alpha_{10}.
$$

Moreover $w_\delta I_{\mathrm{En}}=J_{\mathrm{Co}}$ is now the **same**
operator on both the geometric and cusp sides.  This is the required action
comparison; it does not follow from, and does not use, the old unfolded
$w_9$ assignment.

The cusp line and folded null invariant are

$$
\eta=e',
$$

$$
\lambda=r_4+r_2+2(r_1+r_5+r_6+r_7+r_8+r_9)+2r_{10}
$$

$$
\boxed{\lambda=2(e+f)-4a_1-5a_2-7a_3-10a_4-8a_5-6a_6-4a_7-2a_8.}
\tag{1}
$$

Here $r_3$ is the folded pair $\{\alpha_2,\alpha_{18}\}$.  Direct evaluation
in the displayed Gram matrix gives

$$
\eta^2=\lambda^2=(\eta,\lambda)=0,
$$

$$
\lambda\cdot r_3=2,
\qquad \lambda\cdot r_i=0\quad(i\ne3),
$$

$$
\delta\cdot\eta=\delta\cdot\lambda=0,
\qquad \delta\cdot H=0.
$$

The pairing $2$ is the sum of the two original coordinates under folding.
The original null vector is $J$-invariant, and $r_3$ is the pair
$\{\alpha_2,\alpha_{18}\}$, so the two summands are equal.  Hence the
pair $2$ splits uniquely as $\ell_2=\ell_{18}=1$, while every other
pairing is zero.  Thus the original data really are
$\ell=(0,1,0^7,0,0^7,1,0)$, not just a relabelled null vector.  These are
exactly the folded null data at cusp 245.  The formula (1), rather than the
rank-18 unfolded lift, is the one used in the anti-invariant Coble lattice

$$
T_{\mathrm{Co}}=\delta^{\perp T_{\mathrm{En}}}
=\mathbb Zh\perp U(2)\perp E_8(2).
$$

The two involutions negate $\eta$ and $\lambda$: both vectors lie in
$T_{\mathrm{Co}}$, where $J_{\mathrm{Co}}$ and $J_{\mathrm{dP}}$ are $-1$.
They are consequently also anti-invariant for the covering and del Pezzo
actions on the full K3 lattice, while $\delta$ and $H$ are fixed.

## 3. The logarithm and the discriminant/normal-generator comparison

Define $N_0$ on the full marked K3 lattice by

$$
\boxed{N_0(x)=(x,\lambda)\eta-(x,\eta)\lambda.}
\tag{2}
$$

Since $\eta,\lambda\in L_{K3}$, every output on an integral vector is
integral.  Skewness is immediate, and total isotropy of their span gives
$N_0^2=0$.  More concretely,

$$
N_0(f')=-2\lambda,\qquad N_0(h)=4\eta,
$$

so $N_0$ is nonzero of rank two.  Also

$$
N_0(\delta)=N_0(H)=0.
$$

For either $J\in\{J_{\mathrm{Co}},J_{\mathrm{dP}}\}$, use that $J$ is an
involutive isometry and $J\eta=-\eta$, $J\lambda=-\lambda$:

$$
J(N_0x)=-N_0x,
$$

$$
N_0(Jx)=(Jx,\lambda)\eta-(Jx,\eta)\lambda
=(x,J\lambda)\eta-(x,J\eta)\lambda=-N_0x.
$$

Thus $[N_0,J_{\mathrm{Co}}]=[N_0,J_{\mathrm{dP}}]=0$ on the **full**
integral lattice, not merely on a subquotient.  The same assertions hold
for $N=rN_0$ when $r\in\mathbb Z_{>0}$.

For the discriminant comparison, write $T_{\mathrm{Co}}=B(2)$ with the
unimodular form $\beta$ on the underlying module $B$.  On $T_{\mathrm{Co}}$,

$$
N_0x=2\bigl(\beta(x,\lambda)\eta-\beta(x,\eta)\lambda\bigr).
$$

Every $b/2\in T_{\mathrm{Co}}^\vee$ therefore satisfies

$$
\exp(N_0)(b/2)=b/2+
\bigl(\beta(b,\lambda)\eta-\beta(b,\eta)\lambda\bigr)
\equiv b/2\pmod B.
$$

So $\exp(N_0)$ has trivial discriminant action.  The real path
$s\mapsto\exp(sN_0)$ shows that it preserves the period component, hence

$$
\exp(N_0)\in\widetilde O^+(T_{\mathrm{Co}})
\subseteq R_{\mathrm{gent}}.
$$

Here `thm:gamma-co-is-the-stack-monodromy` identifies the actual degree-two
monodromy group, in these compatible markings, with
$R_{\mathrm{gent}}\cap O^+(T_{\mathrm{Co}})$; this is not just membership
in an unrelated arithmetic group.  Moreover $[\eta/2]$ is the $U(2)$
discriminant-line class of the cusp-2 $S_1$ stratum used for 245.

By contrast, $\exp(N_0/2)$ induces on $B/2B$ the map
$[b]\mapsto[b+c(b)]$, with

$$
c(b)=\beta(b,\lambda)\eta-\beta(b,\eta)\lambda.
$$

At $b=a_1$ the exact Gram computation gives $\beta(a_1,\lambda)=1$ and
$\beta(a_1,\eta)=0$, so

$$
\exp(N_0/2)(a_1/2)\equiv a_1/2+\eta/2\pmod B.
$$

The added $\eta/2$ belongs to the $U(2)$ discriminant block, whereas $a_1/2$
belongs to the $E_8(2)$ block.  Consequently $\exp(N_0/2)$ does not preserve
the block decomposition defining $P$ and is not in
$R_{\mathrm{gent}}=\rho^{-1}(P)$.  This proves that the available primitive
normal logarithm on the initial order-one branch is $N_0$, not $N_0/2$.
There is no smaller integral scaler left unchecked: if $aN_0$ is integral,
then $N_0(f')=-2\lambda$ and primitivity of $\lambda$ force $2a\in\mathbb Z$.
Thus $0<a<1$ leaves only $a=1/2$, which was excluded by the discriminant
computation.  A unit loop on a degree-$r$ ramified cover has logarithm
$rN_0$ by winding;
that geometric contact computation is still required when $r$ is even, and
is not replaced by a primitivity argument.

All of these computations, including every basis-vector commutation, are
reproduced exactly by `cusp245_folded_check.py`; its output is in
`cusp245_folded_check.out`.

## 4. Realization by an actual family

I now specify the family-level steps and the exact input each uses.

1. **Order-one arithmetic branch.**  The normalized degree-two closure is
   identified with the restricted cusp-2 semitoroidal compactification.
   Choose a regular point $p$ of its 245 Type II boundary divisor, over the
   open Baily--Borel curve, with the reduced divisor smooth there, with the
   ambient closure regular there, and avoiding the countable locally finite
   collection of nontrivial residual-chart fixed loci.
   The restricted semifan supplies the Type II disk coordinate attached to
   $(\eta,\lambda)$.  The tangent-cone curve-selection lemma is explicit:
   for a line $L$ outside both the tangent hyperplane of the discriminant
   and the tangent cone of the complement of $V$, take a local complete
   intersection of functions whose differentials span $L^\perp$.  It is
   smooth of dimension one, has contact order one with the discriminant,
   and avoids the forbidden complement at its generic point.  Thus we get
   the integral algebraic local branch $C$ through $p$ with generic point
   in any preassigned nonempty open $V$.  Unit winding in the Type II disk
   coordinate and Section 3 give
   logarithm $N_0$ on the arithmetic local system.  This is a quotient-stack
   representation computation, not an inference from an arbitrary
   hyperplane arc.

2. **Choose the open before the curve.**  The forward Horikawa theorem gives
   a map $\Phi:B\to U$ from the actual one-node parameter space to actual
   contracted pairs.  Generic injectivity of the contracted-pair period map,
   compatibility $P_U\Phi=P$, and the dimension count $11-2=9$ show
   dominance.  Chevalley therefore supplies a nonempty open
   $V\subseteq\Phi(B)$.  From the outset, shrink $V$ so that $R=2H-D$ is
   irreducible and $R,D$ intersect transversely on these generic fibres.
   Select $C$ only after this $V$.  The reviewed
   generic-fibre lemma then gives a finite extension $K'/\mathbb C(C)$ and a
   genuine one-node Horikawa family over an open of the normalization $C'$.
   It includes both regular actions, the relative $H$ and $D$, and the
   integral local systems.  This is pointwise coverage at the generic point,
   not a dominance-only assertion.

3. **Monodromy and filtration after base change.**  Choose $q$ over $p$ and
   let $r_0$ be its ramification index.  The period map is unchanged on the
   punctured base, and the actual anti-invariant VHS is the pullback of the
   arithmetic one by `thm:coble-vhs-marking-cover`.  Thus its logarithm is
   $r_0N_0$ and it satisfies the Hodge shift.  Later reduction base changes
   multiply the index further; write $r$ for the final total index.  Pass to
   the finite base change making the full monodromy unipotent as well.
   Concretely, Alexeev--Engel v3 Definition 3.12 applies to the actual
   big-nef polarization and, after finite base change and simultaneous
   resolution, supplies a Kulikov model; Theorem 3.13 then gives integral
   unipotent monodromy.  That model is used only for this logarithm, not
   for any assertion about the fixed curve or the involutions on its
   central fibre.  All these base changes are included in $r$.

   There is no hidden term on the invariant side.  The full monodromy fixes
   the flat class $H$, and preserves $S_{\mathrm{Co}}$ because the covering
   involution is flat.  On $S_{\mathrm{Co}}$, of signature $(1,10)$,
   $H^2=4>0$ and $H^\perp\cap S_{\mathrm{Co}}$ is negative definite.  A
   unipotent orthogonal operator on a definite real form is the identity:
   its orthogonal group is compact.  Therefore the full logarithm vanishes
   on $S_{\mathrm{Co}}$ and is literally the full-lattice formula (2)
   multiplied by $r$, on $T_{\mathrm{Co}}$ as well as on $S_{\mathrm{Co}}$.
   It is not an arbitrarily chosen extension of the anti-invariant
   logarithm.

4. **Effective stable specialization and regular actions.**  The open $V$
   was chosen so that the del Pezzo ramification curve $R=2H-D$ is
   irreducible and transverse to $D$.  On the one-node fibres $R^2=14$, $R\cdot D=2$, $D^2=-2$ and
   $H\cdot D=0$.  Since $R$ is irreducible of positive square, it is big and
   nef; $R+D=2H$ is also big and nef.  For $0<\kappa<1$, write
   $R+\kappa D=(1-\kappa)R+\kappa(R+D)$.  It has positive square, and its
   degree on every irreducible curve is positive: for $C\ne D$ use
   $R\cdot C\ge0$, $H\cdot C>0$ and the displayed convex combination; for
   $C=D$ the degree is $2(1-\kappa)>0$.  Nakai--Moishezon makes
   $R+\kappa D$ ample.  For sufficiently
   small $\epsilon>0$, the generic pair with boundary
   $\epsilon R+\kappa\epsilon D$ is stable.  ABIP Definitions 2.11--2.12
   and Theorem 2.13 (checked in the primary v2 text) give properness of the
   two-marked stable-pair stack.  After finite base change this supplies a
   stable limit with flat effective marked divisors.  Each involution
   preserves $R,D$ and $H$; comparing the limit with its pullback under the
   involution and using separatedness extends both involutions regularly,
   with inverse extended in the same way.  The fixed-locus inclusion is
   closed, so the effective specialization of $D$ remains in the covering
   fixed locus.  Continuity of the extended period map fixes its Baily--Borel
   limit at the original cusp-245 point.

Finally, use Section 1 on the actual Horikawa family.  It gives the single
full integral marking with $m([D])=\delta$, $m(H)=H$ and the reflected pair
of involutions.  Sections 2--4 and the monodromy-flatness of those actions
then prove every property in the opening statement.  Type II is literal:
$N=rN_0\ne0$ and $N^2=0$, with the VHS filtration shift inherited from the
actual family.  The effective central marked divisor supplies the required
simultaneous specialization.

## 5. Exact verification and scope

Run, in this directory,

```sh
python3 cusp245_folded_check.py
```

It exits zero after checking the Gram matrix, formula (1), folded pairings,
integrality and skewness on every basis vector, $N_0^2=0$, the extra
index-two gluing vector, both reflected involutions, and the two distinct
discriminant actions.  The output is reproduced in
`cusp245_folded_check.out`.

The geometric inputs used above have deliberately limited scopes:
`thm:reflected-pair-integral-gluing` supplies an actual integral one-node
marking, not central effectivity; the forward Horikawa theorem supplies the
actual generic family after reordered selection, not the root dictionary or
contact order; ABIP supplies stable completion, not a Kulikov fan or a
component identification.  Alexeev--Engel v3 Theorem 3.13 separately gives
the standard characterization $N^2=0\ne N$ of Type II, and Proposition 8.1
records multiplication of the monodromy invariant by contact order.

This proves the finite-base-change compatible-marking statement with
$N=rN_0$.  It does not prove the unramified normalization $N=N_0$ when
$r>1$, does not resurrect the old $w_9$ dictionary, and does not settle the
separate adapted-model, global-dlt or conductor questions.

Primary external statements checked directly:
[Alexeev--Engel, arXiv:2101.12186v3](https://arxiv.org/abs/2101.12186v3),
Definition 3.12 and Theorem 3.13 (Kulikov models and their monodromy),
Proposition 8.1 (contact order); and
[Ascher--Bejleri--Inchiostro--Patakfalvi,
arXiv:2108.07402v2](https://arxiv.org/abs/2108.07402v2),
Definitions 2.11--2.12 and Theorem 2.13 (proper two-marked stable-pair
stack).  No other conclusion is attributed to those sources.
