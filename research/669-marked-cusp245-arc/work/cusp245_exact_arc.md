# Exact unramified marked degeneration at cusp 245

## Statement

I construct an actual punctured degeneration of resolved one-node Horikawa
K3 covers over an analytic disc, and its Kulikov/stable completion over the
**same** completed base. It carries one full K3 marking $m$, the two regular
commuting involutions, the degree-four polarization, and the flat effective
pointwise-fixed exceptional curve. The logarithm is exactly $N_0$ displayed in
(2.1): no $N_0/2$ alternative and no hidden ramification multiple occurs.

The actual cusp root is Sterk's common integral lift $\delta=u-v$, not the old
vector $w_9=e_3-e_2$. On every punctured fibre the marked curve is the real
exceptional $(-2)$-curve of the covering involution. Its central specialization
is an effective fixed cycle of positive log-polarization degree. I do not claim
purity or irreducibility of every such cycle, a central conductor formula, or
regularity on an unchanged root-effective $C_9,C_{10},C_{11}$ model.

The no-further-base-change statement has two ingredients that must not be
conflated. First, descent of the actual family is performed with the explicit
full K3 isometry $\operatorname{id}_S\oplus\exp(N_{0,T})$, so its full
monodromy—not just its $T_{\mathrm{Co}}$ part—is unipotent. Second, the
unipotent Kulikov and canonical stable-model constructions preserve this base;
no valuative-criterion reparametrization is inserted afterwards.

## 1. One root-and-plane dictionary

Write
$$T_{\mathrm{En}}=U\oplus U(2)\oplus E_8(2)$$
with bases $(u,v)$, $(A,B)$ and $(c_1,\dots,c_8)$, where
$u^2=v^2=0$, $uv=1$, $A^2=B^2=0$, $AB=2$, and the last block is twice the
negative $E_8$ form. Set
$$\delta=u-v,\qquad \zeta=u+v.$$
Then $\delta^2=-2$ and
$$T_{\mathrm{Co}}=\delta^{\perp T_{\mathrm{En}}}
 =\mathbb Z\zeta\oplus U(2)\oplus E_8(2).$$

The corrected theorem `thm:coble-cusp-admissibility`(2),(4) says that Sterk's
cusp-2 white root 10 is $\pm\delta$, and that this same lift descends along the
incidence to the $\{2,4,5\}$ parabolic plane. This is a vector statement in
$T_{\mathrm{En}}$, not a fixed-node statement in the old $W$-diagram. Sterk's
root-orbit theorem (`thm:coble-root-orbit-uniqueness-published`) gives one
polarized $\Gamma_{\mathrm{En},2}$-orbit of $(-2)$-vectors, so the dictionary
uses the correct degree-two group.

Let $D$ be the actual exceptional curve on a one-node Horikawa resolved cover.
It is the whole divisorial fixed locus of $\iota_{\mathrm{Co}}$, is preserved
by $\iota_{\mathrm{dP}}$, and has $D^2=-2$ and $HD=0$. The full reflected-pair
integral-marking theorem (`thm:reflected-pair-integral-gluing`) sends
$$[D]\longmapsto\delta,$$
takes $H$ to its standard class, and intertwines both actual involutions with
the reflected pair. The underlying del Pezzo fixed lattice has rank three; no
transport from the inconsistent unreflected rank-two presentation is used.
This full marking includes the unimodular K3 gluing, not just an isometry on
$T_{\mathrm{Co}}$.

Now choose two orthogonal $E_8$ roots $c_1,c_2$ and put
$$
\lambda=2A+B+c_1+c_2,\qquad
\delta_N=-2\zeta+2A-B,\qquad
w_N=\delta_N-\lambda .
$$
Expansion in the displayed Gram blocks gives
$$
\lambda^2=\delta_N^2=w_N^2=0,\qquad
(\lambda,\delta_N)=(\lambda,w_N)=(\delta_N,w_N)=0.
$$
All three vectors are primitive and span a primitive totally isotropic plane
$J=\mathbb Z\lambda+\mathbb Z\delta_N$. In the published rank-12 coordinates
these generators are
$$
\lambda=(0,0,2,1,1,1,0^6),\qquad
w_N=(-2,-2,0,-2,-1,-1,0^6).
$$
Their sum $\delta_N$ has divided discriminant class supported in the $U(2)$
block, hence is the Sterk-2/$S_1$ line. The three lines have types $2,4,5$, so
this is the unique degree-two decorated plane for cusp 245. Furthermore
$\delta\perp J$, hence $J\subset T_{\mathrm{Co}}$. The root and plane are thus
transported by one common dictionary.

## 2. The integral full-K3 operator and its normalization

On $T_{\mathrm{Co}}$ define
$$\boxed{N_0(x)=(x,\lambda)\delta_N-(x,\delta_N)\lambda,}\tag{2.1}$$
and set $N_0=0$ on $S_{\mathrm{Co}}$. The full overlattice formula is checked
integrally in all 22 K3 coordinates. The isotropy equations imply
$$N_0^2=0,\qquad N_0\ \text{skew},\qquad \operatorname{rank}N_0=2.$$
Both $\lambda$ and $\delta_N$ are $I_{\mathrm{Co}}$-anti-invariant, whereas
$S_{\mathrm{Co}}$ is fixed. Therefore
$$[N_0,I_{\mathrm{Co}}]=0.$$
The same direct calculation applies to the reflected del Pezzo action. Since
$\delta,H\in S_{\mathrm{Co}}$,
$$N_0\delta=N_0H=0,\qquad \delta^2=-2,\qquad H\delta=0,\qquad H^2=4.$$
These formulas prove (a), (c) and (d) on the full marked lattice; the flat
covering involution gives the same commutation geometrically on Gauss--Manin
transport.

For the normal-generator comparison, write $T_{\mathrm{Co}}=B(2)$ with $B$
unimodular. The exact script enumerates all 2048 elements of $A_T=B/2B$ and
checks
$$\exp(N_0)=E(\delta_N,-2\lambda)\in\ker\rho.$$
The path $s\mapsto\exp(sN_0)$ proves preservation of the period component, so
$\exp(N_0)$ belongs to the actual positive discriminant-kernel subgroup, and
hence to $\Gamma_{\mathrm{lab}}$. In contrast,
$$\exp(N_0/2)=E(\delta_N,-\lambda)$$
moves 1536 discriminant classes and fails to preserve the $U(2)$ and $E_8(2)$
blocks. It is therefore outside $P$, $R_{\mathrm{gent}}$ and the required
degree-two labelled group. Moreover $N_0/2$ is not integral on the full K3
lattice. The primitive normal generator available in this unipotent direction
is consequently $\exp(N_0)$, not $\exp(N_0/2)$. This does not use primitivity
of $\lambda$ as a substitute for the discriminant computation.

The operator is Type II: it is nonzero, square-zero, and its saturated image
is the rank-two isotropic plane $J$. Once realized as Gauss--Manin logarithm
below, its own limiting mixed Hodge structure gives
$N_0(F^p)\subset F^{p-1}$. In particular this is not merely an abstract matrix
with a declared filtration.

## 3. Actual family with full monodromy $\exp N_0$

### 3.1 The restricted Type II coordinate and a contact-one branch

First identify the actual restricted tube coordinate, rather than naming an
arbitrary reduced boundary equation. Put
$$f_0=\frac14B,$$
which is isotropic and satisfies $(f_0,\delta_N)=1$ and
$(f_0,\lambda)=1$. Define
$$V=(\mathbb Q\delta_N+\mathbb Qf_0)^\perp\subset T_{\mathrm{Co},\mathbb Q},
\qquad \widehat\lambda=\lambda-(f_0,\lambda)\delta_N
 =2\zeta+2B+c_1+c_2.$$
Then $\widehat\lambda^2=0$ and $\widehat\lambda\in V$. In fact the
orthogonality equations give
$$V_{\mathbb R}=\mathbb R(\zeta+B)\oplus E_{8,\mathbb R}.$$
Write $\widetilde N=-N_0$. Direct substitution in (2.1) yields
$$\widetilde Nf_0=\widehat\lambda,\qquad
\widetilde Nv=-(v,\widehat\lambda)\delta_N\quad(v\in V),\qquad
\widetilde N\delta_N=0,\qquad \widetilde N^2=0. 	ag{3.1a}$$

For $z_0\in V\otimes\mathbb C$ and $\tau\in\mathbb C$, put
$$z(\tau)=z_0+\tau\widehat\lambda,\qquad
\Omega(\tau)=f_0+z(\tau)-\frac12(z(\tau),z(\tau))\delta_N.$$
These are periods in the prescribed restricted Type II tube chart:
$$\Omega(\tau)^2=0,$$
and (3.1a) is exactly the statement that translation of $\tau$ acts by
$$\Omega(\tau+1)=\exp(\widetilde N)\Omega(\tau). 	ag{3.1b}$$
Consequently the restricted punctured-disc coordinate is
$$q=\exp(2\pi i\tau),$$
and lapse $+1$ of translation, i.e. one counterclockwise unit $q$-loop, has
monodromy $\exp(\widetilde N)$. The opposite oriented unit loop therefore
has logarithm $N_0$. This proves both that the transformation is nontrivial
and that its exponent is one in this chart; it rules out $mN_0$ with $m\ge2$
as well as the identity. Section 2 separately rules out $N_0/2$ for the
labelled group.

For an explicit positivity check, take
$$z_0=x_0+i(\zeta+B),\qquad x_0\in V_{\mathbb R}.$$
Since $(\zeta+B)^2=2$, $(\zeta+B,\widehat\lambda)=4$, and
$\widehat\lambda^2=0$, writing $s=\operatorname{Im}\tau$ gives
$$\Omega(\tau)\cdot\overline{\Omega(\tau)}
 =2\bigl((\zeta+B)+s\widehat\lambda\bigr)^2=4+16s.$$
So this is a genuine Type II nilpotent orbit for sufficiently large $s$, not
just a coordinate relabelling.

Use the normalized restricted semitoroidal identification to compare this
arithmetically defined Type II enlargement with the contracted-pair boundary.
Choose the dense open $V$ of actual one-node contracted-pair periods before
choosing the curve. The forward Horikawa construction supplies this open: the
actual-pair period map is generically injective only after recovering the
resolution, exceptional curve and polarization; the period of a
forward-transported pair is that of the same resolved cover; and the 11-to-2
period-fibre dimension count gives a nine-dimensional image containing an open
subset. Chevalley then permits shrinking $V$ to lie in the actual image. No
inverse reconstruction from an arbitrary contracted pair is invoked.

At a very general boundary point in this prescribed tube chart, also require
that the residual quotient is a local analytic isomorphism on underlying
coarse spaces. Now $q$ is a reduced normal coordinate with $dq_p\ne0$.
Complete it to étale coordinates
$(q,x_2,\dots,x_d)$ and take a component of
$$x_i=a_iq\qquad(i\ge2).$$
It is smooth at $p$, some choice has generic point in $V$, and its
normalization can be parametrized by $q=t$. Hence
$$\operatorname{ord}(q|_C)=1$$
by direct substitution, not merely by a tangency heuristic. The argument is a
tangent-controlled construction in the actual restricted Type II disk bundle,
not an arbitrary hyperplane/contact arc.

The continuous modulus is fixed independently of the affine labels. On the
single-rectangle Type II quotient, four conductor branch points normalized as
$0,1,\infty,a$ give
$$E_a:\ y^2=x(x-1)(x-a),\qquad
j(a)=256\frac{(a^2-a+1)^3}{a^2(a-1)^2}.\tag{3.1}$$
This is the same modulus recovered from the elliptic double curve or, when the
regular Enriques quotient model is in the scope of the single-rectangle
proposition, from its four-point quotient. For instance $a=3$ gives
$j=21952/9$. The Baily--Borel boundary object is specified by $J$ and this
modulus, not by the fan alone. No regular Enriques action on the modified
Coble model is being assumed merely to invoke this modular function.

### 3.2 Pull back the fine family and descend with a specified full lift

The fine marked one-node period theorem `thm:B24` gives an explicit connected
dense invariant open $O\subset D(T_{\mathrm{Co}})$. The theorem
`thm:B25` identifies the fine fully marked one-node space with $O$. Its
universal objects are genuine resolved one-node K3 covers with both regular
involutions, $H$, the contraction, and the actual fixed exceptional divisor.
The class $A=2H-\delta$ is ample. This is the actual-family input; it does not
infer a generic-fibre lift over a preselected curve from dominance.

Shrink the punctured branch so that its period puncture lies in $O/\Gamma$,
where $\Gamma=\Gamma_{\mathrm{lab}}$. On its universal cover
$\widetilde\Delta$, lift the period map to $O$ and pull back the universal
actual family. For the deck transformation, do **not** leave the full K3 lift
unspecified. Use
$$G_0=\operatorname{id}_{S_{\mathrm{Co}}}\oplus\exp(N_{0,T}). \tag{3.2}$$
It is integral on the unimodular overlattice, fixes $A$, $H$ and $\delta$, and
commutes with both involutions. It preserves $O$, and its restriction to
$T_{\mathrm{Co}}$ is the arithmetic loop $\exp N_0$. Strong marked Torelli,
with the ample class $A$ preserved, supplies the unique endpoint isomorphism
of actual tuples with cohomology $G_0$. Descending the relative family and its
data by that isomorphism therefore produces a genuine analytic family on the
original punctured disc, with full—not merely anti-invariant—loop transport
$G_0$.

In particular its full monodromy is unipotent and
$$\log G_0=N_0=0_S\oplus N_{0,T}.$$
No finite function-field extension was introduced. A reference-fibre instance
of the reflected-pair full marking extends by Gauss--Manin transport to one
global full K3 marking $m$ on the universal cover. It sends the actual flat
class $[D]$ to $\delta$. The two involutions are regular and flat, so their
commutation with $G_0$ proves the intrinsic condition $[N_0,I_{\mathrm{Co}}]=0$.

The forward contracted pair of this descended tuple has the period of the
original algebraic branch. On $V$, the recovered resolution and polarization
make that period map generically injective, so the two classifying maps agree
on the punctured branch. Their completed Baily--Borel limits consequently lie
above the selected $J$-boundary point and its modulus; the construction is not
merely an abstract family over an unrelated period arc.

This deck-lift choice is essential: deriving only $N_0|_S=0$ would not by
itself exclude an additional finite full-K3 factor on $S$ or justify the
unipotence hypothesis used next.

## 4. Completion over the same base and effective specialization

On the generic fibres let $R$ be the del Pezzo ramification divisor and, for
$0<\kappa<1$, put
$$B_\kappa=R+\kappa D=(1-\kappa)R+2\kappa H.$$
Since $R+D=2H$, $R^2=14$, $RD=2$ and $HD=0$, $B_\kappa$ is big nef and positive
on every curve, hence ample; in particular
$$B_\kappa D=2(1-\kappa)>0.$$

The family is relatively projective using a multiple of $A$, so its formal
completion is a projective K3 surface over $F=\mathbb C((t))$. By (3.2), its
full monodromy $G_0$ is unipotent. Hassett--Tschinkel,
*Rational points on K3 surfaces and derived equivalence*, Theorem 35
(arXiv:1411.6259v2), states that a K3 surface over $F$ has a Kulikov model if
and only if its monodromy is unipotent; its proof performs no new ramified
base change in this case. Type II follows from $(N_0)^2=0$ and the rank-two
isotropic image.

Apply the quasi-polarized form of that construction to a positive Cartier
multiple of $B_\kappa$. It gives a nef semiample extension over the same base.
Take a suitably high basepoint-free multiple and a general section avoiding
all central strata. This is a relatively nef adapted divisor model; its
existence needs no further reparametrization. The resulting relative log
section ring supplies the canonical stable model, which AE23, Definition 3.12,
proves unique and independent of the adapted choice.

Both involutions preserve $R,D,H$ and $B_\kappa$, and hence act on the same
canonical section ring. Pulling the stable model back by either involution
gives another stable model of the same generic pair; separatedness identifies
it with the original and makes the action regular on the total stable family.
No regularity is inferred from a fan or from reflexive ramification alone.

The closure $\mathcal D$ of the actual fixed divisor is effective and flat.
Its central cycle remains effective and lies in the central fixed scheme of
the extended covering involution, since the total fixed scheme is closed. It
is not wholly contracted because its degree against the central
log-polarization is the constant $2(1-\kappa)>0$. The other involution also
preserves it. The actual $\mathbb Q$-Cartier polarization class extends by
$$2\kappa H=B_\kappa-(1-\kappa)R.$$
The effective root, both regular involutions and the polarization therefore
coexist on the completed family over the original base. Its logarithm remains
exactly $N_0$.

## 5. Conditions (a)--(e), and limitations

* **(a)** $m[D]=\delta$, Sterk's cusp-2 Coble root 10, whose common lift
  descends to the $\{2,4,5\}$ incidence. No $w_9$ identification is used.
* **(b)** $N_0$ is integral, skew, nonzero and $N_0^2=0$, with Type II image
  plane $J$. The actual limiting VHS gives $N_0(F^p)\subset F^{p-1}$.
* **(c)** The actual regular covering involution is flat and commutes with
  $G_0$; equivalently $[N_0,I_{\mathrm{Co}}]=0$.
* **(d)** $N_0\delta=N_0H=0$ and $H\delta=0$.
* **(e)** Sections 3--4 give one actual K3-cover degeneration with both regular
  involutions, $H$, and the effective fixed specialization of $D$ over the
  same base, together with the prescribed modulus and monodromy.

The conclusion is a compatibility construction, not a nonexistence claim about
other arcs. It does not prove the old $W$-dictionary, identify the central
cycle with a visible folded node, compute a direct Coble conductor, classify
stable components, or prove genus zero/purity of every stable cycle.

## Exact computation

From this member directory run
```sh
python3 cusp245_arc_check.py
```
Exit status zero and `ALL EXACT CHECKS PASSED` are recorded in
`cusp245_arc_check.out`. The output contains the full matrix and verifies:
isotropy and cusp-line data; integrality on all 22 K3 coordinates; nilpotence,
skewness and commutation; triviality of $\exp N_0$ on all 2048 discriminant
classes; the 1536 classes moved by $\exp(N_0/2)$ and its block failure;
nonintegrality of $N_0/2$ on the full K3 lattice; the restricted-tube action
and positivity $4+16s$; $\delta^2=-2$, $H^2=4$, $H\delta=0$; and
$j(3)=21952/9$.

The primary no-further-base-change source was checked at Theorem 35 itself,
not just its title. AE23 Definition 3.12 is used only for uniqueness of the
stable section-ring model. The fine-family statements are used only for the
actual auxiliary one-node cover tuples; no inverse equivalence with arbitrary
bare contracted pairs is asserted.
