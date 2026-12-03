# A compatible full K3 marking at the cusp-245 Type II arc

## Result and scope

I construct an actual unramified punctured one-node K3-cover degeneration over
an analytic disc, with both regular involutions, the degree-four polarization,
and the relative pointwise-fixed exceptional curve.  Its normal monodromy is
exactly the displayed operator (not an unknown integral multiple), and its full
integral K3 local system carries one marking satisfying all the requested root,
commutation, Hodge and orthogonality conditions.

The argument differs from the failed coarse-lifting proof in two essential
ways.

* It uses the **fine marked one-node period theorem** (B24--B25), whose fine
  space has a universal actual equivariant family over an explicit dense open
  period subset.  It does not lift a preselected coarse KSBA curve by dominance.
* It uses Sterk's common root lift $\delta=e-f$.  At cusp 2, label 10 is this
  $\pm\delta$, and it descends to the $\{2,4,5\}$ plane.  It does not use the
  incompatible vector $w_9=e_3-e_2$.

For the central-fibre statement, unipotence of the *presented* family's
monodromy gives a Kulikov model over the same completed base, without changing
its logarithm.  The closure of the horizontal fixed effective divisor gives an
effective central cycle.  I make no purity or irreducibility assertion for that
cycle, and no assertion about a central dlt quotient, conductor, section ring,
or regularity of the involutions on a different central model.  The regularity
asserted here is on every fibre of the actual punctured degeneration and on its
punctured total space.

## 1. Lattice and root conventions

Use
$$T_{\mathrm{En}}=U\perp U(2)\perp E_8(2)$$
with basis $(e,f,e',f',a_1,\ldots,a_8)$.  The pairings in the first two
blocks are
$$(e,e)=(f,f)=0,\quad(e,f)=1,\qquad
(e',e')=(f',f')=0,\quad(e',f')=2,$$
and $(a_1,\ldots,a_8)$ has Gram matrix $-2C(E_8)$.  Put
$$\delta=e-f,\qquad \zeta=e+f,\qquad
T_{\mathrm{Co}}=\delta^{\perp T_{\mathrm{En}}}
=\mathbb Z\zeta\perp U(2)\perp E_8(2).$$
Then $\delta^2=-2$ and $\zeta^2=2$.

The standard full K3 marking identifies the actual Heegner node class with
this $\delta$, and writes
$$L_{K3}=S_{\mathrm{Co}}\perp_{\mathrm{glue}}T_{\mathrm{Co}},\qquad
I_{\mathrm{Co}}=\operatorname{id}_{S_{\mathrm{Co}}}\oplus
(-\operatorname{id}_{T_{\mathrm{Co}}}).$$
In the usual $U^3\perp E_8^2$ coordinates this is the statement that
$\delta=e_0-e_1$ and $H=e_2+e_3+e_4+e_5$; in particular
$H\cdot\delta=0$ and $H^2=4$.

**Actual geometry used.**  Theorems B24--B25 of
`writing/coble/heegner-report/coble-heegner-research-report/proof-strategies-and-research-programs.md`
have the following precise input/output.  For the actual chamber-free one-node
cover labels $(I_{\mathrm{Co}},I_{\mathrm{dP}},H,\alpha)$, the fine fully
marked one-node cover-tuple space is an explicit connected dense invariant open
$$O\subset D(T_{\mathrm{Co}}).$$
It has a universal actual family over $O$: every fibre is a resolved one-node
Horikawa K3 cover, with both regular involutions, the polarization, and the
actual rational effective $(-2)$-curve which is pointwise fixed by
$I_{\mathrm{Co}}$.  The class of this curve is $\alpha=\delta$, and
$A=2H-\alpha$ is ample.  Nothing in what follows invokes a general inverse
reconstruction from a bare KSBA pair.  The del Pezzo label here is the actual
reflected one-node label of `thm:reflected-pair-integral-gluing`, not the
unreflected rank-two $S_{\mathrm{dP}}$ displayed in `thm:chain-matrices`.
No rank-two-to-rank-three transport is used or assumed.

**Cusp dictionary used.**  Theorem `thm:coble-cusp-admissibility` in
`writing/coble/stable-limits/ksba.md`, parts (2) and (4), states that the
unique white node at Sterk's cusp 2, his root 10, is $\pm\delta$, and that the
same common lift marks the $\{2,4,5\}$ incidence.  This is a statement about a
common integral lift in $T_{\mathrm{En}}$, not about a fixed node label.  The
source computation `computations/reports/coble_cusp-admissibility-run.txt`
records respectively `is +-delta: True` and `white nodes ... [10]` for this
plane.  Consequently a full K3 marking carrying the actual fixed curve to
$\delta$ also carries its transported cusp class to the required $\alpha_{10}$.

This comparison makes no identification of the actual K3 covering involution
with the separate cusp-lattice operator $w_{\alpha_{10}}I_{\mathrm{En}}$.

## 2. The cusp-245 plane and explicit logarithm

At cusp 2 the isotropic line is $\eta=e'$.  Take the radical of the maximal
parabolic subdiagram on Sterk roots $2,\ldots,10$.  Direct integral elimination
gives
$$\lambda=2\zeta-4a_1-5a_2-7a_3-10a_4-8a_5-6a_6-4a_7-2a_8.$$
Thus
$$\eta^2=\lambda^2=(\eta,\lambda)=(\eta,\delta)=(\lambda,\delta)=0,$$
and $\eta,\lambda$ lie in $T_{\mathrm{Co}}$.  Their three primitive nonzero
lines have Enriques cusp labels
$$[\mathbb Z\eta]=2,\qquad [\mathbb Z\lambda]=5,\qquad
[\mathbb Z(\eta+\lambda)]=4.$$
The greatest common divisor of the $2\times2$ minors of their coordinate
matrix is $1$, so they span a primitive isotropic plane.  Hence this is the
$\{2,4,5\}$ plane, i.e. the 245 plane.  On $T_{\mathrm{Co}}$ define
$$\boxed{\;Nx=(x,\lambda)\eta-(x,\eta)\lambda.\;}$$
Then $N$ is integral, skew, has rank $2$, and $N^2=0$, while
$N\eta=N\lambda=0$.

The full K3 extension is not an extra arbitrary choice.  Flatness of $H$ gives
$NH=0$.  On $S_{\mathrm{Co}}$, which has signature $(1,10)$ and contains the
positive class $H$, skewness gives
$$\operatorname{im}(N|_S)\subset H^\perp,$$
and $N^2=0$ gives $(Nx,Ny)=-(x,N^2y)=0$.  But $H^\perp\cap S$ is negative
definite, so $N|_S=0$.  Therefore on the full lattice
$$\boxed{\;N=0_{S_{\mathrm{Co}}}\oplus N_T.\;}$$
It follows immediately that
$$NI_{\mathrm{Co}}=I_{\mathrm{Co}}N,\qquad N\alpha=0,$$
because $\alpha=\delta\in S_{\mathrm{Co}}$.  The covering involution in the
actual family is flat, so its action also commutes with Gauss--Manin parallel
transport and $\exp N$, consistently with this calculation.

The actual logarithm of monodromy decreases the Hodge filtration because it is
the logarithm of Gauss--Manin monodromy for this variation.  Independently, the
same lattice has the following explicit Type II nilpotent-orbit certificate.
Put
$$\Omega=f'+\frac12e'-i\zeta,\qquad v=N\Omega=-4i\eta-2\lambda.$$
Then
$$\Omega^2=\Omega\cdot v=v^2=0,\qquad \Omega\cdot\bar\Omega=4,
\qquad v\cdot\bar\Omega=-16i,$$
and, for $\Omega(z)=\Omega+zv=\exp(zN)\Omega$,
$$\Omega(z)^2=0,\qquad
\Omega(z)\cdot\overline{\Omega(z)}=4+32\,\operatorname{Im}z.$$
This exhibits the Hodge-theoretic Type II orbit with this logarithm, rather
than merely an endomorphism of square zero.

## 3. Discriminant and normal-generator comparison

Write $T_{\mathrm{Co}}=B(2)$ with $B$ unimodular.  Since every entry of $N$ in
the displayed basis is even, $(\exp N-1)(T_{\mathrm{Co}}^\vee)\subset
T_{\mathrm{Co}}$, and $\exp N$ is trivial on
$A_{T_{\mathrm{Co}}}=T_{\mathrm{Co}}^\vee/T_{\mathrm{Co}}$.  In the basis
$(\zeta,e',f',a_1,\ldots,a_8)$ the matrix of $N$ is
$$\begin{pmatrix}
0&0&-4&0&0&0&0&0&0&0&0\\
4&0&0&2&0&0&0&0&0&0&0\\
0&0&0&0&0&0&0&0&0&0&0\\
0&0&8&0&0&0&0&0&0&0&0\\
0&0&10&0&0&0&0&0&0&0&0\\
0&0&14&0&0&0&0&0&0&0&0\\
0&0&20&0&0&0&0&0&0&0&0\\
0&0&16&0&0&0&0&0&0&0&0\\
0&0&12&0&0&0&0&0&0&0&0\\
0&0&8&0&0&0&0&0&0&0&0\\
0&0&4&0&0&0&0&0&0&0&0
\end{pmatrix}.$$
Also $\exp(sN)$ is a continuous path from the identity preserving the period
component.  Hence $\exp N$ lies in the discriminant-kernel positive subgroup,
and in particular in $\Gamma_{\mathrm{lab}}$.

The half transvection $\exp(N/2)$ is integral, but it is **not** in the
restricted degree-two group $R_{\mathrm{gent}}$.  Explicitly, its correction
on $f'/2$ is
$$-\zeta+2a_1+\frac52a_2+\frac72a_3+5a_4+4a_5+3a_6+2a_7+a_8,$$
up to integral vectors.  Thus its nonzero mod-2 $E_8(2)$ part is
$a_2/2+a_3/2$.  It therefore maps the $U(2)$ discriminant summand to a
class with a nonzero $E_8(2)$ component.  This proves both that
$\exp(N/2)\notin\ker\rho$ and that it does not preserve the two blocks defining
$R_{\mathrm{gent}}$.  The primitive normal generator available in the actual
degree-two Coble monodromy group in this unipotent direction is therefore
$\exp N$, not $\exp(N/2)$.  Unit normal winding, not primitivity of $\lambda$
alone, is what will identify it with the arc's logarithm.

The full $S\perp_{\mathrm{glue}}T$ discriminant-gluing presentation shows that
$0_S\oplus\exp N_T$ is an integral isometry of the unimodular K3 lattice.

## 4. Realization by an unramified actual family

### 4.1. The Type II disk coordinate and its restricted index

I first fix the normal coordinate, rather than assigning monodromy to an
arbitrary reduced boundary divisor.  AE23, Proposition 4.13 (arXiv:2101.12186v3)
provides the following Type II construction: the unipotent-quotient period
space embeds in an upper-half-plane bundle, a central
$\mathbb Z$ acts by fibrewise translation, and the quotient is an open subset
of a punctured holomorphic disk bundle.  Its Definition 4.14 fills that
punctured disk bundle by the zero section.  Thus the exponential of a suitably
oriented fibre coordinate is a holomorphic normal coordinate, with the zero
section as the boundary.

Apply this disk-bundle construction to the direct Coble Type II subdomain and
its arithmetic local system.  The explicit orbit in Section 2 normalizes both
the translation and its restriction to the Coble group.  Put
$$u=2z,\qquad \Theta(u)=\Omega+\frac{u}{2}v=\exp(zN)\Omega.$$
Then $\Omega$ and $v$ are linearly independent, so $\Theta(u_1)$ and
$\Theta(u_2)$ are different projective points whenever $u_1\ne u_2$ in a small
fibre coordinate.  There is no hidden smaller translation acting as a scalar
on the period.  Moreover
$$\Theta(u+1)=\exp(N/2)\Theta(u),\qquad
\Theta(u+2)=\exp(N)\Theta(u).$$
In the Eichler description these are respectively
$E(\eta,-\lambda)$ and $E(\eta,-2\lambda)=E(\eta,-\lambda)^2$.  Since
$\lambda$ is a primitive integral vector of square zero, the first is the
primitive element in this one-parameter direction of the full Type II
unipotent radical.  Section 3 proves that only its square belongs to the
restricted degree-two group, whose intersection with this one-parameter
direction is consequently generated by the second.  Therefore, with the
orientation induced by increasing $u$,
$$q:=\exp(2\pi iu)$$
is the full-radical punctured-disk coordinate, and
$$Q:=\exp(\pi iu),\qquad q=Q^2,$$
is the coordinate for the restricted quotient.  Definition 4.14's zero
section is respectively $q=0$ and $Q=0$.  A positively oriented unit
$q$-loop lifts $u$ by $1$ and has action $\exp(N/2)$.  A positively oriented
unit $Q$-loop lifts $u$ by $2$ and has action exactly $\exp N$.  It cannot be
trivial or a higher power $mN$: those alternatives correspond respectively to
no lift of $u$ and to the wrong lift.  This computation is the consequence of
the quotient's fundamental translation, not of primitivity of a vector or of
the mere exclusion of $N/2$.

At a very general boundary point, residual elements with a nontrivial action
on the local chart have proper analytic fixed loci.  Choosing away from all of
them makes the remaining coarse quotient a local analytic isomorphism and
introduces no further winding factor.  Ineffective orbifold inertia does not
change the local-system calculation.

### 4.2. A branch having $Q$-contact one

Let $\Gamma=\Gamma_{\mathrm{lab}}$ and let $V=O/\Gamma$ be the actual marked
one-node period locus.  Take an algebraic semitoroidal/Baily--Borel
compactification $Y$ of its arithmetic period quotient and the prescribed 245
Type II boundary stratum.  Choose a very general point $p$ of the open Type II
curve which is regular on $Y$ and at which the residual quotient is a local
analytic isomorphism on underlying coarse spaces.  Such points exist by
normality in codimension one and the usual proper-fixed-locus argument.
Use the local restriction of $Q$ above, with the zero section identified with
the local boundary.

**Tangent-controlled branch.**  For a regular point $p$ of an integral variety
$Y$, a reduced principal boundary divisor $D$ and a nonempty Zariski-open $V$,
there is an algebraic curve germ $C$ through $p$ which is regular at $p$, has
$\operatorname{ord}_p(D|_C)=1$, and has generic point in $V$.  Choose a
tangent line outside both $T_pD$ and the tangent cone of $Y\setminus V$, and
cut it out locally by regular functions whose differentials are a basis of the
line's annihilator.  Smoothness and order one follow at once; membership in $V$
follows by comparing the leading restriction of a function vanishing on
$Y\setminus V$.  This is not an arbitrary hyperplane-section assertion.

Apply this with $V=O/\Gamma$ and, crucially, with $D=(Q=0)$, the Type II
zero-section coordinate from Section 4.1.  Delete the finitely many nonactual
points from the resulting punctured local branch $\Delta^*$.  Since
$\operatorname{ord}_p(Q|_C)=1$, after fixing a local parameter $t$ and
shrinking
$$Q\circ\gamma(t)=ct(1+O(t)),\qquad c\ne0.$$
The oriented unit $t$-loop therefore has unit $Q$-winding.  Section 4.1 now
gives logarithm exactly $N$: it is not $N/2$, it is not $mN$ for $m\ge2$, and
it is not zero.  No finite base change has been taken.

Now take the universal cover $\widetilde\Delta\to\Delta^*$ of this punctured
analytic branch and lift its period map to $D(T_{\mathrm{Co}})$.  By the
definition of $V$ as $O/\Gamma$, the lift lands in $O$.  Pull back the
universal actual one-node family over $O$ (Section 1).  The deck transformation
identifies the two endpoint families by the same monodromy as the arithmetic
local system, so the unmarked actual family and its integral local system
descend to $\Delta^*$.  Choosing one full K3 marking on the universal cover now
gives a single global marking $m$ on the whole marked local system.

This family has, simultaneously, its resolved K3 covers, both regular
involutions, $H$, the ample class $A=2H-\alpha$, and the flat effective
pointwise-fixed $(-2)$-curve $\mathcal E^*$.  Gauss--Manin transport preserves
both actions, $H$, and $[\mathcal E^*]$.  The root identification in Section 1
and the full operator in Section 2 therefore hold on this one actual object,
not in three unrelated markings.  The period limit on $\Delta^*$ is the
prescribed Type II stratum attached to the 245 plane.  In particular this is a
genuine degeneration and not just an arithmetic branch.

No generic-fibre point over a preselected KSBA curve is inferred from
 dominance; all geometric families come from the universal fine family over
 $O$.

## 5. Effective specialization on the same completed base

The family is relatively projective (use a suitable multiple of the ample
class $A$), so its formal completion gives the underlying generic K3 surface
over $\mathbb C((t))$.  The full logarithm $N=0_S\oplus N_T$ is integral and
$\exp N$ is unipotent.  Hassett--Tschinkel, *Rational points on K3 surfaces and
derived equivalence*, Theorem 35 (arXiv:1411.6259v2), states for exactly such
a K3 surface over $\mathbb C((t))$ that a Kulikov model exists if and only if
the monodromy is unipotent.  Its proof uses no further ramified base change at
this final implication: it replaces a model over $\mathbb C[[t^e]]$ when
$T^e$ is unipotent.  Here $e=1$ from Section 4.  The polarization can be
extended in the usual quasi-polarized version of that construction.

Consequently the central completion preserves the same displayed logarithm;
it does not silently replace $N$ by a ramification multiple.  Take the closure
$\mathcal E$ of the horizontal effective divisor $\mathcal E^*$ in the
resulting proper total family.  It is integral, flat over the completed trait,
and its central one-dimensional fundamental cycle $[\mathcal E_0]_1$ is
effective.  This is the effective specialization of the actual invariant fixed
curve.  Its existence does not require identifying it with a visible curve on
an AEGS component, and no purity or genus assertion is needed here.

The requested simultaneous data are now as follows:

1. $m[\mathcal E_t]=\delta$, and its common cusp lift is Sterk's cusp-2 root
   10, descending to the 245 plane;
2. $N$ is integral, skew, rank-two Type II, with $N(F^p)\subset F^{p-1}$;
3. the actual covering action is flat and $[N,I_{\mathrm{Co}}]=0$;
4. $N\alpha=0$ and $H\cdot\alpha=0$;
5. the actual punctured degeneration carries both regular involutions, $H$, and
   $\mathcal E^*$, while its unramified Kulikov completion carries the
   effective specialization $[\mathcal E_0]_1$.

## 6. Exact computation

Source: `cusp245_exact.py` in this directory.  Command run:
```
python3 -u cusp245_exact.py
```
Output: `cusp245_exact.out`, exit status 0.  The script independently derives
the radical from the stated root Gram matrix, checks the three cusp labels and
plane saturation, verifies integral/skew/rank/$N^2$, checks $T_{\mathrm{Co}}
=\delta^\perp$, computes both discriminant actions, checks the block mixing of
$\exp(N/2)$, and verifies every Hodge-orbit identity above.  Its final two lines
are
```
nilpotent orbit: Omega(z)^2=0, Omega(z).conjugate(Omega(z))=4+32 Im(z): PASS
ALL EXACT ASSERTIONS PASSED
```

## 7. Deliberate exclusions

This is not a nonexistence theorem for old models, and it does not revive the
$w_9$ dictionary.  It does not claim that the cusp-lattice operator
$w_{\alpha_{10}}I_{\mathrm{En}}$ is the full K3 covering involution, that a
folded central node is a fixed vector, or that a central dlt quotient inherits
regularity automatically.  It also does not compute a central conductor, prove
purity or genus zero of the specialized cycle, or assert a stable section-ring
comparison.  Those are separate geometric questions, not inputs to the marking,
root, or monodromy conclusions proved above.
