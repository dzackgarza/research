# Central ramification and conductors for a direct Coble degeneration

## Status and scope

This note proves a sharp **no-new-central-ramification criterion** for a regular
non-symplectic involution on a smooth semistable (Kulikov) total space, computes
all the fixed local charts, and gives the resulting normalized quotient formula.
It also identifies two ways in which the criterion fails after contraction or
central resolution.  It does **not** construct the marked cusp-245 model, the
regular action $w_{\alpha_{10}}\iota_{\rm En}$, or any Type II/III realization
or exhaustion theorem.  The retracted arc is not revived.

The assigned repository revision is
`637d550c782a2c629b52314caff7c80e104f3efa`.  “Kulikov model” below has the
meaning in `writing/coble/degenerations/kulikov-models.md`,
Definition `def:kulikov-model`: a smooth complex threefold, reduced SNC central
fibre, and trivial relative dualizing sheaf.  The results are local and apply
to Type II and Type III alike.  They also apply to a smooth semistable divisor
model with the same regularity and log-residue hypotheses.

## 1. Setup

Let $A$ be a complex analytic disc (or the spectrum of a complete equicharacteristic
zero DVR), with parameter $t$.  Let $\mathfrak X\to A$ be proper, with $\mathfrak X$
smooth of dimension three and $X=\mathfrak X_0$ reduced SNC.  Suppose
$\omega_{\mathfrak X/A}\simeq\mathcal O$ and that $\iota$ is a **regular** involution
over $A$ satisfying
$$\iota^*\Omega=-\Omega$$
for a generator $\Omega$ of $\omega_{\mathfrak X/A}$.  Put
$\mathfrak V=\mathfrak X/\iota$, $Z=V=\mathfrak V_0$, and write
$\nu_X:\widetilde X\to X$ and $\nu_Z:\widetilde Z\to Z$ for the normalizations.
The induced normalized cover is denoted $\widetilde q$.

Since $t$ is invariant, invariant theory in characteristic zero gives
$$\mathcal O_{\mathfrak V_0}
 =(\mathcal O_{\mathfrak X}/t\mathcal O_{\mathfrak X})^\iota
 =\mathcal O_{\mathfrak V}/t\mathcal O_{\mathfrak V}.$$
Indeed, taking invariants is exact: the Reynolds projector is
$f\mapsto(f+\iota^*f)/2$.  The same projector in the fibre-product description
of the SNC surface shows that the normalized cover is obtained by taking
$\iota$-invariants and then normalizing.  In particular an exchanged pair of
central components maps isomorphically to one component downstairs and has no
ramification on that pair.

On a Kulikov model there is a natural local identification
$$\omega_{\mathfrak X}(\log X)
 =\omega_{\mathfrak X}(X)\simeq\omega_{\mathfrak X/A},$$
because $X=(t)$ is principal and the base is a disc.  Thus $\iota$ acts by $-1$
on the local logarithmic generator.  Its residue acts by $-1$ on the
logarithmic canonical generator of every preserved normalized central component.
This is the only sense in which “non-symplectic on the central components” is
used below; it is proved here by residue, not assumed from a fan label.

## 2. The no-jump lemma at smooth points of the central fibre

**Lemma 2.1.**  Let $p\in X$ be a smooth point of the reduced central fibre and
suppose $\iota(p)=p$.  Every component $F$ of the fixed scheme
$\mathfrak F=\mathfrak X^\iota$ through $p$ is smooth at $p$, and $t|_F$ is a
submersion at $p$.  Consequently $F$ has fixed points in every sufficiently
nearby fibre and
$$\dim_p(F\cap X)=\dim_pF-1.$$

**Proof.**  First recall the short proof of finite-order linearization.  If
$\varphi^N=\mathrm{id}$ and $L=d\varphi_p$, then near $p$ the map
$$h=\frac1N\sum_{j=0}^{N-1}L^{-j}\varphi^j$$
satisfies $dh_p=\mathrm{id}$ and $h\circ\varphi=L\circ h$.  It is therefore
a convergent local linearizing coordinate change.  (The same formula proves the
statement on the completed regular local ring in the algebraic setting.)
Hence $\mathfrak F$ is smooth: in eigencoordinates it is obtained by setting
the anti-invariant coordinates to zero, and $T_pF$ is the $(+1)$-eigenspace
of $d\iota$.  Because $p$ is a smooth point of
the reduced fibre, $t$ is part of a regular system of parameters at $p$, so
$dt_p\ne0$.  Also $\iota^*t=t$, hence $dt_p$ is invariant.  It therefore
vanishes on every $(-1)$-eigenvector.  If it vanished on the whole
$(+1)$-eigenspace it would be zero, a contradiction.  Thus $dt_p|_{T_pF}\ne0$,
which is precisely the asserted submersion.  The dimension and nearby-fibre
statements follow. $\square$

The reduced-fibre and smooth-central-point hypotheses are essential.  At
$t=yz=0$ the differential $dt=z\,dy+y\,dz$ vanishes, and at a central $A_1$
point the total-space parameter can be a quadratic form with $dt_p=0$.

**Theorem 2.2 (no new ramification on component interiors).**  In the setup of
Section 1, let $G\subset\widetilde X$ be a divisorial ramification component of
$\widetilde q$ whose generic point lies over a smooth point of $X$.  Then $G$
lies in the restriction of a two-dimensional component of $\mathfrak F$.
That fixed surface has nonempty generic-fibre fixed divisor.  In particular,
no divisorial ramification component appears centrally on a component interior
unless it already occurs on the generic fibre.

**Proof.**  Apply Lemma 2.1 at a general point of $G$.  Since $F\cap X$ has
dimension one there, $\dim F=2$.  Submersion supplies nearby generic-fibre fixed
curves.  On a smooth generic fibre the non-symplectic involution has no isolated
fixed points: eigenvalues $(-1,-1)$ would preserve, rather than anti-preserve,
its two-form.  Hence the generic fixed locus on this fixed surface is a divisor,
and it is ramification for the double quotient. $\square$

**Lemma 2.3.**  Non-symplecticity excludes a pointwise-fixed whole central
component and a pointwise-fixed conductor component on a preserved normalized
component.  Consequently the conductor is not a divisorial ramification locus.

**Proof.**  If a whole central component were pointwise fixed, its residue
logarithmic two-form would be fixed, contradicting its $-1$ eigenvalue.  For a
conductor curve $D$, choose local coordinates on the smooth normalized component
with $D=(y=0)$.  Pointwise fixation gives
$\iota(x,y)=(x,a(x)y+\cdots)$ along $D$.  The logarithmic generator has the form
$$u(x,y)\,dx\wedge dy/y,\qquad u(0,0)\ne0,$$
and its pullback at $y=0$ is the same generator.  Again this contradicts the
required $-1$ eigenvalue. $\square$

**Corollary 2.4 (central support criterion).**  On the normalized central fibre,
every new ramification curve has its generic point either over a smooth point
of $X$ or over its conductor.  The former is excluded by Theorem 2.2 and the
latter by Lemma 2.3.  Hence
$$\operatorname{Supp}\operatorname{Ram}(\widetilde q)
 \subseteq \operatorname{Supp}(\mathfrak F^{(2)}|_{\widetilde X}),$$
where $\mathfrak F^{(2)}$ is the union of fixed surfaces.  Every such fixed
surface has generic-fibre ramification.  Thus **there is no unrecorded new
central branch divisor** on a smooth SNC Kulikov model with regular
non-symplectic action.

This is a support statement, not a claim that every old component retains its
expected central multiplicity.  Inclusion of old ramification limits in double
curves or triple points can make the displayed inclusion proper on exchanged
components.  The adapted-divisor condition of [@AE22, arXiv:2208.10383v2, the paragraph following Problem 1.3] excludes exactly such limits
in singular strata.  Accordingly, equality with the reduced specialization of
the generic ramification is used below only when that adaptedness (or an
explicit chart computation) is supplied.

## 3. Complete fixed SNC charts

At a fixed point, apply the linearization displayed above.  The linear action
preserves the set of coordinate hyperplanes given by the central branches.
Averaging an invariant branch equation under the involution, or taking the
pair of equations in a two-cycle, therefore gives semilinear branch coordinates;
scaling them puts their product in the invariant form $t$.  These standard
equivariant-SNC coordinate changes yield the following exact local monomial
forms.  Only their codimension-one and quotient consequences are used globally.

### 3.1 Smooth central point: $t=y$

Write $\mathfrak X$ locally as $\mathbb A^3_{x,y,z}$ with $t=y$.  Invariance of
$t$ makes $y$ fixed.  If $x,z$ have tangent eigenvalues $a,c$, then
$$\Theta=dx\wedge dy\wedge dz/y$$
has eigenvalue $ac$.  Non-symplecticity gives $ac=-1$.  Thus, after exchanging
$x$ and $z$,
$$\boxed{\iota(x,y,z)=(-x,y,z).}$$
The fixed locus is the horizontal fixed surface $(x=0)$, and its central
restriction is a fixed curve.  The quotient coordinates are $(u,y,z)=(x^2,y,z)$,
with branch $(u=0)$ and central equation $t=y$.

### 3.2 Double point: $t=yz$

There are two possibilities for the local branches.

**(D1) The branches are preserved.**  Write the tangent action as
$(x,y,z)\mapsto(ax,by,cz)$.  Invariance of $t$ gives $bc=1$, and
$$\Theta=dx\wedge dy\wedge dz/(yz)$$
has eigenvalue $a$.  Thus $a=-1$.  Since $b,c\in\{\pm1\}$, there are exactly two
cases:

* $(b,c)=(1,1)$:
  $$\boxed{\iota(x,y,z)=(-x,y,z).}$$
  This is a fixed-surface chart.  The quotient is $(u,y,z)=(x^2,y,z)$ with
  $t=yz$ and branch $(u=0)$.  On each central component the fixed curve is
  transverse to, rather than equal to, the conductor.

* $(b,c)=(-1,-1)$:
  $$\boxed{\iota(x,y,z)=(-x,-y,-z).}$$
  The total fixed locus is the isolated point $p$.  On the component $y=0$, for
  example, $(x,z)\mapsto(-x,-z)$ and the conductor is $z=0$.  The normalized
  quotient is an $A_1$ point on its conductor.  There is no branch divisor in
  this chart.

**(D2) The branches are exchanged.**  After scaling the coordinates,
non-symplecticity forces
$$\boxed{\iota(x,y,z)=(x,z,y).}$$
Indeed, the log eigenvalue is $-a$ for $(x,y,z)\mapsto(ax,z,y)$.  Here the two
central branches are exchanged, so their normalized cover is locally two copies
mapping isomorphically downstairs.  It has no ramification.  The fixed surface
$(y=z)$ satisfies $t=y^2$; this is an explicit example in which restriction to
the fixed surface is not a submersion at the double point.  The nearby generic
fibres of this fixed surface do contain fixed curves.  Consequently this whole
chart is excluded on a model adapted to the **full** generic ramification: its
old local ramification has collapsed into the conductor.  Adaptedness to only a
proper subset of the fixed curves does not justify deleting the chart from a
complete fixed-locus computation.

This exhausts the $t=y$ and $t=yz$ fixed charts.  Thus all Type II fixed
points are accounted for, including fixed points that are not on a total fixed
divisor.

### 3.3 Triple point: $t=xyz$

If all three branches are preserved, the product of the three tangent scalars is
$1$ by invariance of $t$, and
$$\Theta=dx\wedge dy\wedge dz/(xyz)$$
has eigenvalue $+1$.  More generally, permuting the three branches multiplies
this log generator by the sign of the permutation.  A three-cycle is also
symplectic.  Therefore a fixed triple point occurs in the non-symplectic case
**only when two branches are transposed**.  Up to permutation the unique form is
$$\boxed{\iota(x,y,z)=(x,z,y).}$$

The branches $y=0$ and $z=0$ are exchanged and contribute no normalized
ramification.  On the preserved component $x=0$, the central action is
$(y,z)\mapsto(z,y)$.  Its fixed diagonal is disjoint from the conductor except
at the origin.  In quotient coordinates $a=y+z$, $b=yz$, the conductor is
$(b=0)$ and pulls back to the reduced conductor $(yz=0)$.  The reduced branch
is $(a^2-4b=0)$, whose pullback is $2(y=z)$ as a Cartier divisor.  This gives a
complete triple-point computation.  A blanket assertion that no fixed triple
point can occur, even on some total fixed surface, would therefore be false.
On the other hand, the fixed plane $(y=z)$ is part of the generic ramification,
so this chart is prohibited **for a designated adapted ramification divisor**
whose extension is required to contain no triple point.  The chart still must
be retained when computing the full fixed locus of an unadapted action.

## 4. Exact normalized quotient coefficients and the no-jump test

In the adapted case excluding exchanged meeting central components, Lemma 2.3
and the remaining preserved charts give, with multiplicities as Weil divisors in
codimension one,
$$\widetilde q^*D_Z=D_X.$$

**Warning: this conductor identity is not unconditional.** In the exchanged
chart of D2, $t=yz$ and $\sigma(x,y,z)=(x,z,y)$, the normalized central cover
maps two components isomorphically downstairs and has no divisorial ramification.
The normalized downstairs fibre is however already smooth, so $D_Z=\varnothing$,
while the upstairs normalization has two conductor lines. The smooth fixed plane
$y=z$ has total quotient branch $(a^2-4b=0)$, and its flat central restriction is
$2L$ with $L=(a=0)$. In this chart the exact relation is
$$K_{\widetilde X}+D_X=\widetilde q^*(K_Z+L),$$
not the displayed formula with $C_0=D_Z=0$. The chart violates both adaptedness
of $\mathcal P$ and condition (A), so it does not supply a counterexample to the
fixed-root global-dlt theorem. It proves that any proposed application of (4.1)
or (4.2) outside that adapted setting must either eliminate this chart or retain
its full nonreduced flat-limit correction $2L$. Corollary 2.4's support result is
unaffected: this chart has no normalized-cover ramification divisor. The complete
independent chart proof is `research/669-central-dlt/checks/conductor-local.md`.
Let $E_0=\operatorname{Ram}(\widetilde q)$ be the reduced divisorial
ramification and $C_0=\widetilde q(E_0)_{\rm red}$.  Then componentwise
$$\widetilde q^*C_0=2E_0,\qquad
K_{\widetilde X}+D_X
 =\widetilde q^*\left(K_{\widetilde Z}+D_Z+\tfrac12C_0\right). \tag{4.1}$$

Suppose $P_0$ is an invariant $\mathbb Q$-Cartier divisor and
$$P_0=R_0+\kappa E_0$$
with $R_0$ effective and invariant, $0<\varepsilon$ sufficiently small, and
$0<\kappa\le1$.  Put
$W_0=\tfrac12\widetilde q_*R_0$.  The orbit calculation, including an unramified
two-component orbit, gives $\widetilde q^*W_0=R_0$.  Adding
$\varepsilon R_0+\varepsilon\kappa E_0$ to (4.1), after verifying the
adapted/conductor hypotheses above, yields the formula for the **actual** central
ramification:
$$\boxed{\begin{aligned}
\widetilde q^*\Bigl(K_{\widetilde Z}+D_Z
 &+\frac{1+\varepsilon\kappa}{2}C_0+\varepsilon W_0\Bigr)\\
 &=K_{\widetilde X}+D_X+
       \varepsilon R_0+\varepsilon\kappa E_0 .
\end{aligned}}\tag{4.2}$$
No disjointness of $R_0$ and $E_0$ is required if $W_0$ is defined by the norm;
on a common ramified prime the branch and polarization contributions must not
be counted as independent ramification terms.

For the direct cusp-245 notation, $P_0=R_0+\kappa E_0$ is the restriction of the
adapted divisor $\mathcal R+\kappa\mathcal E$.  Corollary 2.4 says that, **on an
actual smooth semistable model with the required regular action**, $E_0$ has no
extra component beyond those total fixed surfaces.  Adaptedness excludes
singular-stratum degeneration of the old adapted divisor.  Under those exact
hypotheses, (4.2) is the claimed central coefficient formula with no additional
correction $\Xi_0$.

Conversely, suppose a computation on a contracted/resolved model finds an
additional reduced central ramification curve $G_0$, with reduced downstairs
image $F_0$ and $q_0^*F_0=2G_0$, disjoint from the conductor.  If it is not
included in the chosen $P_0$, the central Riemann–Hurwitz formula requires
$+F_0/2$ downstairs.  Omitting it changes the pulled-back log divisor by
$-G_0$.  If it carries weight $\varepsilon\kappa$ in $P_0$, its total displayed
downstairs coefficient is $(1+\varepsilon\kappa)/2$ instead.  More generally,
the required correction $\Xi_0$ is obtained by applying (4.1)–(4.2) to **all**
components of the actual $E_0$ and retaining the conductor once.  Regular
extension on a normal stable total space, or reflexive extension of the generic
identity alone, does not prove $\Xi_0=0$; the regular-smooth-semistable
hypotheses of Corollary 2.4, or an explicit local fixed-locus computation, do.

## 5. Sharpness I: the published Heegner-move countermodel

[@AE22, arXiv:2208.10383v2, Lemma 4.10] considers a smooth
family of K3 surfaces over $(C,0)$ general in a Heegner divisor and a
$(+1,+1)$ or $(+1,-1)$ move.  Its proof states
$$\overline R_0=R_0\cup E\quad(+1,+1),\qquad
R_0=\overline R_0\sqcup E\quad(+1,-1),$$
where $\overline R_0$ is the flat limit of generic ramification.  In the latter
case the new $E\cong\mathbb P^1$ is pointwise fixed on the minimal central
resolution.  Its quotient therefore really is a new central branch curve.

The same proof says precisely why this does not contradict Corollary 2.4: the
involution equalling $\iota_t$ generically is **birational on the upstairs
total family $X$**, and becomes regular after a small contraction
$X\to\overline X$.  It is not a regular action on the smooth total space $X$.
The central surface after contraction has the corresponding ADE point.  Thus
Lemma 4.10 is both a rigorous counterexample to a general no-base-change claim
and a verification that regularity on the particular smooth model is the exact
missing hypothesis.  It does not prove regularity of the prescribed cusp-245
modified action.

## 6. Sharpness II: an explicit regular degeneration and the central $A_1$

The abstract model in
`research/669-fixed-root-central-model/checks/component.md` provides an exact
local complement.  On $Y=\mathbb F_4$ put
$$a=x^4+1,\qquad q=\sum_{j=0}^5x^{2j},\qquad
c_t=q\bigl((x-1)^2+t(x+1)^2\bigr),$$
and consider the reciprocal double-cover family
$$S_t:\quad z^2=a(x)w^2+c_t(x)$$
with deck involution $\delta(z)=-z$ and commuting involution
$$\sigma(x,w,z)=(x^{-1},-w/x^4,-z/x^6).$$
The computation in `verify.py` (output `verify.out`) independently checks the
reciprocity, branch GCDs and resultants.

For $t\ne0$, a fixed point off the boundary double cover of the negative section
would require $x=\pm1$, $w=z=0$ and $c_t(x)=0$.  But
$c_t(1)=24t$ and $c_t(-1)=24$, so there is none.  At $t=0$ the unique new fixed
point is $p=(1,0,0)$.  The quadratic branch form there is
$2w^2+6(x-1)^2$, so $S_0$ has an $A_1$ at $p$.  On $S_0$ itself this remains an
**isolated** fixed point, not a new branch divisor.

After the minimal central resolution $\nu:\widetilde S_0\to S_0$, write the
$A_1$ germ in the standard smoothing presentation
$$(U,V,W)=(A^2,B^2,AB).$$
The lift of ambient scalar $-1$ is $(A,B)\mapsto i(A,B)$.  It fixes the ratio
$A:B$, hence fixes the exceptional $(-2)$-curve $E_0$ pointwise.  Its quotient
is a new branch $C_0$ with $q_0^*C_0=2E_0$, and the contracted central point is
$1/4(1,1)$.  Thus a new resolved central ramification divisor is explicit, not
merely schematic.

The total equation $F=z^2-aw^2-c_t$ has gradient at $(x,w,z,t)=(1,0,0,0)$
$$(F_x,F_w,F_z,F_t)=(0,0,0,-24).$$
The total space is regular at $p$, but its tangent has $dt=0$ and the central
fibre is not SNC there.  Lemma 2.1 therefore does not apply.  This example also
clarifies the earlier adverse report: it is not evidence for an extra divisor
in codimension one on $S_0$ itself; the extra branch appears after the minimal
central resolution and is accompanied by the Wahl discrepancy on its quotient.

## 7. Consequence for the open #669 obligation

The central-ramification obligation is now split by model type, with no generic
shortcut hidden in the statement:

1. **Actual smooth SNC Kulikov/divisor model with the prescribed regular
   non-symplectic involution.**  Corollary 2.4 and Sections 3–4 exhaust component
   interiors, old and exchanged components, fixed double curves, isolated
   double-point $A_1$ quotients, and fixed triple points.  There is no new
   central branch support.  With the adapted-divisor hypothesis, (4.2) is the
   exact normalized coefficient formula.
2. **Only a stable/contracted normal model, or only a birational action on the
   smooth resolution.**  [@AE22, arXiv:2208.10383v2, Lemma 4.10] and the explicit $A_1$ model show that
   new resolved ramification can occur.  Every exceptional fixed curve and Wahl
   discrepancy must then be computed; generic reflexive extension is
   insufficient.
3. **The actual marked cusp-245 modified model.**  No such model with regular
   prescribed $w_{\alpha_{10}}\iota_{\rm En}$ has been supplied by this note.
   The separate $C_9$, $(C_9+C_{10})=-1$ regularity obstruction, effective root,
   polarization, marking, and smoothing obligations remain.  Therefore this
   note neither restores the withdrawn arc nor declares the original central
   coefficient true unconditionally on that model.

In particular, the useful repair is not “base change never jumps” and not
“ramification always jumps.”  It is the criterion: **regular + smooth total
space + reduced SNC central fibre + non-symplectic log residue**, together with
adaptedness for preservation of the old branch.  Outside those hypotheses the
actual central fixed locus and normalized conductor are mandatory inputs.

## Sources and checks actually read

* Assigned `writing/coble/degenerations/kulikov-models.md`,
  `def:kulikov-model`: smooth total space, reduced SNC central fibre, trivial
  relative dualizing sheaf.
* [@AE22, arXiv:2208.10383v2, Problem 1.3 and the following paragraph, Lemma 4.10 and its proof], local primary TeX `writing/coble/papers/AE22/2el.tex`, Problem
  `prob:kulikov-models` and the adapted-divisor definition immediately after it;
  the same file's `heegner-move-interp` proof.  The official arXiv HTML for
  **2208.10383v2** was checked to identify it as **Lemma 4.10** and to verify its
  exact birational/regular wording:
  https://arxiv.org/html/2208.10383v2#S4.SS6 .
* Assigned `research/669-coble-quotient-formulas/checks/claim.md`, especially
  its fixed-divisor-only $t=y$, $t=yz$ charts and conductor discussion.  What is
  new here is the smooth-central-point no-jump lemma, removal of the
  fixed-divisor-only assumption from the exhaustive double/triple chart list,
  the transposed-branch triple point, and the explicit regularity hypotheses.
* Assigned `research/669-fixed-root-central-model/checks/component.md` and its
  scope statement.  Its equations are used only as an abstract central model,
  not as a marked smoothing.  The relevant identities are independently rerun
  in `verify.py`; `python3 verify.py` exited 0 and produced `verify.out`.
* Assigned `research/669-marked-cusp245-arc/work/central-ramification.md` and
  `checks/9-stable-quotient-gap.md`.  Their warning remains valid outside the
  criterion above; no retracted conclusion is reused as an input.

No repository source was edited and no full #669 realization, stable-functor,
or exhaustion result is asserted.
