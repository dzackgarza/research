# A compatible full K3 marking at the cusp-245 Type II arc

## Result and scope

The original transported cusp vector and exceptional root admit an
analytic punctured one-node K3 family with exact oriented logarithm \(N\).
The arc has contact one with the zero section of the partial toroidal
disk bundle before its residual arithmetic quotient. Descent uses the
explicit full lift \(\operatorname{id}_S\oplus\exp N_T\) and the unique
marked Torelli isomorphisms, so the full monodromy is unipotent.
A marking is based on one fibre and transported equivariantly on the
universal cover.

The algebraic finite-base-change construction and completion of the
prescribed pair are separate steps, proved in
[corrected-cusp245-marking.md](corrected-cusp245-marking.md).
Its final logarithm is \(mN\), with its central index, contact, and
all local ramification factors recorded. No algebraization or adapted
completion of the analytic contact-one family over the same trait is
inferred from the chart argument. The effective genus-zero stable root,
the full quotient/conductor formula, and the comparisons required in
[problem.md](../problem.md) remain the original target.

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

Define \(N\) on the full K3 lattice by this same pairing formula.
It is integral because \(\eta,\lambda\in L_{K3}\), and it vanishes
on \(S_{\mathrm{Co}}\). Thus
\[
 N=0_{S_{\mathrm{Co}}}\oplus N_T,\qquad
 N\delta=NH=0,\qquad [N,I_{\mathrm{Co}}]=[N,I_{\mathrm{dP}}]=0 .
\]
For either involution the last equality follows from
\(I\eta=-\eta\), \(I\lambda=-\lambda\), and the isometry property.
The corresponding full isometry \(\exp N=1+N\), rather than an
unspecified lift of its restriction, will be used for descent.

At an actual K3 period \(F^2=\mathbb C\omega\), \(F^1=\omega^\perp\),
skewness gives \((N\omega,\omega)=0\). Hence \(NF^2\subset F^1\);
all other inclusions \(NF^p\subset F^{p-1}\) follow from \(F^0=L_\mathbb C\).
This proves the Hodge-filtration shift without identifying an arbitrary
period map with a nilpotent orbit. The following exact orbit is a
separate certificate for the same operator.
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
$\operatorname{id}_S\oplus\exp N_T$ is an integral isometry of the unimodular K3 lattice.

## 4. A transverse toroidal chart arc and cyclic descent

### 4.1. The divisor and its central translation lattice

Let \(J=\mathbb Z\eta+\mathbb Z\lambda\), and let \(Z_J(\mathbb R)\)
be the one-dimensional centre of the Type II unipotent radical in
\(O(T_{\mathrm{Co},\mathbb R})\). Its elements in the chosen orientation are
\(\exp(aN_T)=1+aN_T\). The calculation in Section 3 gives
\[
 Z_J(\mathbb R)\cap\Gamma_{\mathrm{lab}}
 =\{\exp(jN_T):j\in\mathbb Z\}.                                      \tag{3}
\]
Indeed, integrality on \(f'\) forces \(2a\in\mathbb Z\), and the
half-integral case fails the prescribed discriminant-block condition.
Conversely \(\exp N_T\) belongs to the group. Thus (3) determines the
central lattice, including its index in the larger integral \(O(T)\)
translation lattice.

[@AE23, arXiv:2101.12186v3, Proposition 4.13 and Definition 4.14] constructs a punctured
holomorphic disk bundle after the unipotent quotient and fills its zero
section. Applied to the restricted central lattice (3), and trivialized
over a small simply connected neighborhood \(U\) in its boundary base, this
is a chart
\[
 \mathscr B=U\times\Delta_Q,\qquad
 \mathscr B^\circ=U\times\Delta_Q^*,\qquad
 E_{\mathrm{tor}}=(Q=0).
\]
The base has dimension eight in the present nine-dimensional period space.
The divisor \(E_{\mathrm{tor}}\) maps to the one-dimensional Baily--Borel
245 boundary curve; its seven-dimensional abelian directions are not
coordinates on that curve. In particular the Baily--Borel curve is not the
principal divisor used here.

Normalize the upper-half-plane fibre by the orbit in Section 2:
\[
 \Theta(u)=\Omega+\frac u2v,\qquad
 \Theta(u+1)=\exp(N_T/2)\Theta(u),\qquad
 \Theta(u+2)=\exp(N_T)\Theta(u).
\]
Consequently
\[
 Q=e^{\pi i u}=e^{2\pi i z},\qquad u=2z,
\]
is the restricted central coordinate. We use the oriented monodromy
generator represented by \(z\mapsto z+1\), namely \(\exp N_T\);
reversing this generator replaces \(N\) by \(-N\). The auxiliary
\(O(T)\)-coordinate \(q=e^{2\pi iu}\) satisfies \(q=Q^2\). Its
half-translation is not an admissible full marked lift for this tuple.

The residual arithmetic quotient is taken only after this construction,
as in [@AE23, arXiv:2101.12186v3, Construction 5.10]. No assertion that it is locally an
isomorphism is needed. An element can fix the boundary base and rotate the
normal fibre, so removing proper fixed loci in the base would not prove
that assertion. Neither the subsequent residual quotient nor a
semitoroidal contraction is used to redefine \(Q\).

### 4.2. Contact one before the residual quotient

Choose a nonempty Zariski-open \(V_0\) contained in the actual forward
Horikawa period image, using `prop:one-node-period-image(2)`. The
analytic fine locus \(O\) itself is not being called Zariski-open. Take a
point of \(E_{\mathrm{tor}}\) above the open 245 curve and coordinates
\((Q,x_1,\ldots,x_8)\) centered there.

**Chart-arc lemma.** There is a holomorphic arc \(\gamma:\Delta\to
\mathscr B\) such that \(Q\circ\gamma=t\) and
\(\gamma(\Delta^*)\) maps into \(V_0\).

**Proof.**

1. Pull the closed complement of \(V_0\) back from an algebraic toroidal
   compactification to \(\mathscr B\). It is a proper analytic subset:
   \(V_0\) is dense, and the chart maps locally openly on the interior.
   Choose a nonzero holomorphic germ \(f\) vanishing on that subset.
2. Let \(f_e\) be the first nonzero homogeneous term of \(f\).
   The polynomial \(f_e(1,c_1,\ldots,c_8)\) is not identically zero;
   otherwise homogeneity would make \(f_e\) vanish on the dense set
   \(Q\ne0\). Choose \(c\) for which it is nonzero.
3. Set \(\gamma(t)=(t,c_1t,\ldots,c_8t)\). Then
   \(f(\gamma(t))=t^e(f_e(1,c)+O(t))\), which is nonzero on a sufficiently
   small punctured disk. Hence the punctured arc lies over \(V_0\), and
   \(\operatorname{ord}_0(Q\circ\gamma)=1\). \(\square\)

The base-coordinate loop lies in the simply connected \(U\). Its only
deck transport is therefore the single central translation (3). The
coarse image of this arc may have a different normal ramification index;
we make no contact-one claim on that image or on the Baily--Borel curve.

### 4.3. The explicit full lift and the cyclic cocycle

The restriction group \(\Gamma_{\mathrm{lab}}\subset O(T_{\mathrm{Co}})\)
is an image of a full label-preserving group on \(L_{K3}\). Its elements
do not canonically choose full lifts. For the generator just constructed
we choose the specific integral isometry
\[
 G=\exp N=\operatorname{id}_{S_{\mathrm{Co}}}\oplus\exp(N_T).
                                                                    \tag{4}
\]
Its integrality follows either from the full-lattice formula for \(N\) or
from the discriminant gluing. It fixes \(H,\delta\), and
\(A=2H-\delta\), commutes with both reflected involutions, and satisfies
\((G-1)^2=0\) on the full lattice.

Lift the chart arc to its universal cover and pull back the fine actual
family over \(O\). The period lift is equivariant for the central
translation. The full isometry (4), with source and target taken according
to that equivariance, is a Hodge isometry carrying the ample class \(A\)
to the ample class \(A\). Strong Torelli therefore gives a unique
isomorphism between the endpoint K3 surfaces. These isomorphisms vary
holomorphically: locally they are the isomorphisms between the same two
objects of the fine marked moduli space. The construction is the
polarized Torelli descent described in [@Huy16, Section 6.4.2], restricted to the cyclic subgroup generated by
the explicitly supplied full lift.

For integers \(a,b\), the composite endpoint isomorphism for \(a\) and
\(b\) induces the same full isometry as the one for \(a+b\), namely the
corresponding power of \(G\). Torelli uniqueness makes the two
isomorphisms equal. The power for zero is the identity, and the powers
for opposite integers are inverses. This proves the cyclic cocycle,
rather than assuming an action of the restriction image on the full
universal family.

Since \(G\) commutes with the two involution labels, conjugating either
endpoint isomorphism by those involutions gives the same full
cohomological map; uniqueness proves equivariance. The classes \(H\)
and \(\delta\), and the actual exceptional curve and del Pezzo
ramification divisor, are consequently preserved. For the exceptional
curve this also follows from uniqueness of the effective \(H\)-null
root. The quotient by the cyclic action is an actual punctured analytic
family of the prescribed tuples. Its full oriented monodromy is \(G\),
so its logarithm is the full operator \(N\), with no additional finite
action on \(S_{\mathrm{Co}}\).

A marking means a marking of one reference fibre and its equivariant
transport on the universal cover. It is not a single-valued flat
trivialization on \(\Delta^*\); such a trivialization would contradict
\(G\ne1\).

## 5. Algebraic and stable completion with the ramification recorded

The analytic chart construction in Section 4 does not by itself turn a
punctured analytic family into a K3 surface over \(\mathbb C((t))\).
The algebraic construction is given in
[corrected-cusp245-marking.md](corrected-cusp245-marking.md), Section 4:
it takes a finite level cover of the actual Horikawa family, a neat
algebraic toroidal period cover, and a curve in the proper closure of the
graph of that actual parameter map. Its generic point therefore carries
the supplied cover tuple. If the neat central subgroup is generated by
\(\exp(dN)\), the curve has contact \(k>0\) in its disk coordinate, and
subsequent covers have ramification indices \(r_1,\ldots,r_s\), the final
full logarithm is
\[
 N_{\mathrm{final}}=mN,\qquad m=dk\prod_{i=1}^s r_i.                 \tag{5}
\]
The indices in (5) concern the chosen local branches, not the global
degrees of parameter-space covers.

For an algebraic K3 surface over \(\mathbb C((t))\) with full unipotent
monodromy, [@HT17, arXiv:1411.6259v2, Theorem 35] gives a
Kulikov model over that same trait. Its proof uses auxiliary semistable
base changes and then returns to the original trait; it does not assert
that no intermediate base change occurs. It supplies neither regular
extensions of the given finite group on that Kulikov model nor
adaptation of the prescribed divisor.

For rational \(0<\kappa<1\), the actual divisor is
\(B_\kappa=R+\kappa D\). Apply the divisor-model theorem to an integral
multiple of this effective divisor, with its actual section. [@AE23, arXiv:2101.12186v3, Section 3B; @AET23, arXiv:1903.09742v3, Theorem 3.14 and Claim 3.15] allow further finite
base change to adapt that section. Those indices enter (5). Replacing
the section by a general member would change the prescribed pair and
is not part of this construction.

The two-marked stable completion, the extension of both involutions by
the proper separated diagonal, the effective fixed specialization,
and the stable plurilog section-ring comparison are proved in
[corrected-cusp245-marking.md](corrected-cusp245-marking.md),
Sections 5--6. Its stable root purity, genus-zero scheme comparison,
and full central quotient/conductor formula remain the original
requirements of [the problem](../problem.md). The stronger question
whether the particular contact-one analytic arc has an adapted completion
of the prescribed pair over the same trait also remains open here.

## 6. Exact computation

The retained arithmetic record is `cusp245_exact.py` with
`cusp245_exact.out`. Its earlier invocation was:
```
python3 -u cusp245_exact.py
```
The saved output records exit status 0. The script derives
the radical from the stated root Gram matrix, checks the three cusp labels and
plane saturation, verifies integral/skew/rank/$N^2$, checks $T_{\mathrm{Co}}
=\delta^\perp$, computes both discriminant actions, checks the block mixing of
$\exp(N/2)$, and verifies every Hodge-orbit identity above.  Its final two lines
are
```
nilpotent orbit: Omega(z)^2=0, Omega(z).conjugate(Omega(z))=4+32 Im(z): PASS
ALL EXACT ASSERTIONS PASSED
```

## 7. The remaining model comparison

The transported \(\ell\)-vector and actual exceptional root are fixed
throughout. To solve [problem.md](../problem.md), the effective stable
root must have the required pure genus-zero scheme structure, the
separate divisor extensions must exist on the claimed model, and the
full central branch and conductor equation must be proved there.
The analytic chart arc and the finite-base-change stable family do
not identify an effective \(C_9,C_{10},C_{11}\) configuration or a
retained \(D_{16}\) component. Those are the existing geometric
questions, with the original hypotheses and requested conclusions.
