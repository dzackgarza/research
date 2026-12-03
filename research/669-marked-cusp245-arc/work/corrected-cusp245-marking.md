# A compatible cusp-245 marking: fold first, then restrict

## Result and normalization

For the original null invariant
\(\ell=(0,1,0^7,0,0^7,1,0)\), there is an actual algebraic one-node
Horikawa K3-cover degeneration approaching the 245 Type II curve.
After the finite covers specified in Section 4, a reference-fibre
integral marking \(\mathfrak m\) identifies the actual root with
\(\delta=\alpha_{10}=e-f\), the polarization with \(H\), and both
involutions with the reflected labels. Its full oriented logarithm is
\[
 N_{\mathrm{final}}=mN_0,\qquad m=dk\prod_i r_i>0,
\]
where \(d\) is the central index of the chosen neat period cover,
\(k\) is the normal contact of the selected algebraic branch, and
the \(r_i\) are every subsequent local ramification index. The
integral operator \(N_0\) in (2), denoted \(N\) in the companion
chart notes, is skew, has rank two, satisfies
\(N_0^2=0\), commutes with both involutions, and kills \(\delta,H\).

For rational \(0<\kappa<1\), Sections 5--6 construct the completion
of the actual two labeled divisors \(R,D\), extend both involutions
regularly on the stable family, retain a nonzero effective fixed
root cycle, and prove its plurilog total-to-central section-ring
comparison. Adaptation uses the prescribed section of an integral
multiple of \(R+\kappa D\), with its further base-change degree
included in \(m\).

The original [problem](../problem.md) also requires a genus-zero
root with the claimed scheme comparison and the complete central
quotient/conductor equation on the required model. Those
requirements are retained in Section 7. This theorem does not
declare the original problem complete. A marking is based on one
fibre and transported equivariantly on the universal cover; it is
not a global flat trivialization on the punctured disk.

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
parallel transport extends the reference-fibre marking equivariantly
on the universal cover of the pulled-back arc.  This resolves the rank discrepancy and fixes the actual root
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
r_9=-\bar a_8+2f,\qquad r_{10}=\delta=e-f,\qquad r_{10}^2=-2.
$$

Every other $r_i$ has square $-4$.  Also $e'\cdot r_{10}=0$, so
$r_{10}$ descends to the cusp quotient and lifts the same class.  It is the
unique white Heegner root of the folded cusp-2 diagram.  Since
`prop:cusp2-typeii-coble-root` identifies the central cusp root $\alpha_{10}$
with that Coble/Heegner root, the folded cusp marking gives

$$
\mathfrak m([D])=\delta=r_{10}=\alpha_{10}.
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
for $N=mN_0$ when $m\in\mathbb Z_{>0}$.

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
$R_{\mathrm{gent}}=\rho^{-1}(P)$.  This identifies the primitive generator of the restricted central
translation subgroup as $\exp N_0$, not $\exp(N_0/2)$.
There is no smaller integral scalar left unchecked: if $aN_0$ is integral,
then $N_0(f')=-2\lambda$ and primitivity of $\lambda$ force $2a\in\mathbb Z$.
Thus $0<a<1$ leaves only $a=1/2$, which was excluded by the discriminant
computation.  A branch of contact $k$ with the disk coordinate for this subgroup
has logarithm $kN_0$; a subsequent local degree-$r$ cover multiplies
it by $r$. The algebraic branch and every such index are constructed
in Section 4.

All of these computations, including every basis-vector commutation, are
reproduced exactly by `cusp245_folded_check.py`; its output is in
`cusp245_folded_check.out`.

## 4. An algebraic branch carrying the actual tuple

Let \(\widehat\Gamma\) be the full integral group preserving the two
involution labels, \(H\), \(\delta\), and the ample class
\(A=2H-\delta\), and let \(\Gamma_{\mathrm{lab}}\) be its restriction
image on \(T_{\mathrm{Co}}\). We use a cover of the actual parameter
family to choose the full monodromy; a cover of the coarse period space
alone would not do this.

**Construction.**

1. **Actual parameter locus and finite level.** Let \(P\) be an irreducible
   component of the forward one-node Horikawa parameter space whose
   period map is dominant. The forward dominance argument is in
   [generic-fibre-dominance-completion.md](generic-fibre-dominance-completion.md).
   Shrink \(P\) so that the actual divisors \(R,D\) are smooth, \(R\) is irreducible, and they meet
   transversely. The family over \(P\) already carries both involutions,
   \(\mathcal H\), and \(\mathcal D\); it is not reconstructed from an
   arbitrarily chosen coarse pair.

   Take a sufficiently deep full \(H^2(-,\mathbb Z/\ell)\)-level cover of
   this family, using the ample polarization \(A\). Such covers and their algebraic universal families are
   constructed in Huybrechts, *Lectures on K3 Surfaces*, Section 6.4.2
   and Remark 5.4.8. Refine by the inverse image of a neat finite-index
   subgroup
   \[
    \Gamma'\subset
    \Gamma_{\mathrm{lab}}\cap\ker\bigl(O(T_{\mathrm{Co}})\to O(A_T)\bigr)
   \]
   and trivialize the finite monodromy on \(S_{\mathrm{Co}}\).
   This last monodromy is finite because it fixes \(A\), while
   \(A^\perp\cap S_{\mathrm{Co}}\) is negative definite: integral
   isometries of that lattice form a finite group. Each refinement is a
   finite étale cover of the actual parameter family. Equivalently,
   take the corresponding finite level component before the period
   quotient.

   The ambient restriction kernel is finite by the same argument.
   Full level removes it and the possible projective scalar ambiguity.
   Thus the actual full monodromy is
   \(\operatorname{id}_S\oplus\gamma'\), with
   \(\gamma'\in\Gamma'\), rather than an unspecified lift of an element
   of the restriction image. Write \(P'\) for a connected component
   with dominant period map to \(F'=\Gamma'\backslash D(T_{\mathrm{Co}})\).
   Dominance follows because the finite map \(F'\to
   \Gamma_{\mathrm{lab}}\backslash D(T_{\mathrm{Co}})\) preserves
   dimension and the original image is dense. Algebraicity of the
   period morphism is Borel algebraicity, in the form used in
   Huybrechts, Section 6.4.1, Theorem 4.1.

2. **A proper graph over the toroidal boundary.** Choose a projective
   toroidal compactification \(Y'\) of \(F'\) and the Type II divisor
   associated to the original plane
   \(J=\mathbb Z\eta+\mathbb Z\lambda\).
   Existence of a projective toroidal compactification and a neat
   finite-index cover is [@GHS13, arXiv:1012.4155v2, Theorem 5.6
   and its proof], following AMRT,
   Chapter IV, Section 2. Near the open Type II divisor its local
   form is the disk bundle of AE23 v3, Proposition 4.13,
   Definition 4.14 and Construction 5.10.

   Compactify \(P'\), and let \(Z\) be the closure of its graph in
   \(\overline P'\times Y'\). The projection \(Z\to Y'\) is proper
   and has dense image, so it is surjective. Choose a point \(p\)
   of the open Type II divisor above the prescribed 245 curve and
   \(z\in Z\) over \(p\).

3. **Curve selection inside the actual graph.** There is an integral
   algebraic curve through \(z\) whose generic point lies in \(P'\).
   Here is a curve-selection proof that does not require smoothness of
   \(Z\) at \(z\). Choose an integral affine neighborhood \(W\) of \(z\),
   and a finite Noether normalization \(W\to\mathbb A^n\).
   The image of the closed proper subset \(W\setminus P'\) is closed
   and proper. Choose a line through the image of \(z\) not contained
   in that subset. Every one-dimensional component of its inverse
   image through \(z\) dominates the line, hence has generic point
   in \(P'\). Such a component exists: the inverse image is cut out
   locally by \(n-1\) equations in the \(n\)-dimensional local variety,
   and the finite map bounds its dimension by one. Normalize that
   component and choose a point over \(z\).

   The resulting punctured curve carries the pullback of the actual
   Horikawa family. Its generic fibre is nonempty because the curve
   was selected in the graph of the parameter family. This does not
   infer coverage of a preselected curve from dominance.

4. **Contact and all subsequent ramification.** The central subgroup
   for \(\Gamma'\) has a well-defined finite index \(d>0\):
   \[
    \Gamma'\cap\exp(\mathbb RN_0)
      =\langle\exp(dN_0)\rangle .
   \]
   On a small simply connected chart of the Type II boundary base,
   let \(q'\) be the disk coordinate for this subgroup. If \(t\) is
   a local parameter on the normalized curve, then
   \[
    q'(t)=t^ku(t),\qquad k>0,\quad u(0)\ne0.
   \]
   The boundary-base loop contracts, and the normal loop winds \(k\)
   times. Therefore the actual full logarithm on this algebraic
   branch is \(dkN_0\). This uses the actual level structure of
   step 1, not only the projective period map.

   If the selected branch is subsequently replaced by finite covers
   with local ramification indices \(r_1,\ldots,r_s\), put
   \[
    \boxed{m=dk\prod_{i=1}^s r_i,\qquad N_{\mathrm{final}}=mN_0.}     \tag{3}
   \]
   A local equation \(t=s^{r_i}v(s)\), with \(v(0)\ne0\), multiplies
   the winding by \(r_i\). The global degrees of parameter-space
   covers are not substituted for these local indices. In particular
   neither \(k=1\) nor \(m=1\) has been asserted for this algebraic
   branch.

Choose a reference-fibre full marking \(\mathfrak m\) given by Section 1
and transport it equivariantly on the universal cover. Formula (3)
then holds in the same marking as
\(\mathfrak m[D]=\delta\) and \(\mathfrak mH=H\).
Because \(N_0\) is skew and the K3 filtration has
\(F^2=\mathbb C\omega\), \(F^1=\omega^\perp\), we have
\[
 (N_0\omega,\omega)=-(\omega,N_0\omega)=0,\qquad N_0F^2\subset F^1.
\]
The remaining inclusions \(N_0F^p\subset F^{p-1}\) are automatic.
This verifies the filtration assertion at the actual period without
asserting that the actual period map is an exact nilpotent orbit.
The explicit orbit in [global-marking.md](global-marking.md) is a
separate certificate.

## 5. Completion of the prescribed two-divisor pair

Fix rational \(0<\kappa<1\). On the actual generic one-node fibre,
\[
 R=2H-D,\qquad R^2=14,\quad RD=2,\quad D^2=-2,\quad HD=0.
\]
The divisor \(R\) is nef: its intersection with a different irreducible
curve is nonnegative, and \(R^2>0\). It is big, and \(H\) is nef with
\(D\) its only null curve. Consequently
\[
 B_\kappa=R+\kappa D=(1-\kappa)R+2\kappa H,\qquad
 B_\kappa^2=14+4\kappa-2\kappa^2,\qquad
 B_\kappa D=2(1-\kappa)>0.
\]
For an irreducible curve \(C\ne D\), \(HC>0\), so \(B_\kappa C>0\).
Nakai--Moishezon proves that \(B_\kappa\) is ample. Choose a positive
rational \(\epsilon\) small enough that
\(\epsilon,\kappa\epsilon<1\). The actual smooth transverse pair
\((X,\epsilon R+\kappa\epsilon D)\) is klt and stable, with dimension
two and fixed volume
\[
 v=\epsilon^2(14+4\kappa-2\kappa^2).
\]

### 5.1. Adapt the given section

Choose \(a>0\) with \(a\kappa\in\mathbb Z\), and choose
\(\epsilon\) so that \(\epsilon/a\) is within the stable range
for this fixed-degree divisor in AET23, Theorem 3.14. The input to the
divisor-model construction is the actual line bundle and section
\[
 \mathcal M^*=\mathcal O(a(R+\kappa D)),\qquad
 S^*=aR+a\kappa D.
\]
AE23, Section 3B, and AET23, Theorem 3.14 and Claim 3.15, produce,
after finite base change, a regular Kulikov divisor model for this
specified section, with \(\mathcal M\) relatively nef and the central
divisor containing no central component, double curve, or triple point.
The proof of Claim 3.15 is precisely the step where further base
change may be needed to adapt a specified divisor. Its index enters
(3). No general member of \(|\mathcal M^{\otimes b}|\) replaces \(S^*\).

On this regular total space the separate horizontal closures
\(\mathcal R^{\mathrm{ad}}\) and \(\mathcal D^{\mathrm{ad}}\) are Cartier.
Thus
\[
 \mathcal H^{\mathrm{ad}}_{\mathbb Q}
   =\tfrac12(\mathcal R^{\mathrm{ad}}+\mathcal D^{\mathrm{ad}})
\]
is a \(\mathbb Q\)-Cartier extension of the generic polarization on
this model. This proves the separate extension assertion on the
regular adapted model; it does not infer separate
\(\mathbb Q\)-Cartierness on a later stable contraction.

Hassett--Tschinkel, arXiv:1411.6259v2, Theorem 35, supplies same-trait
Kulikov existence once full monodromy is unipotent. Its proof uses
auxiliary semistable reduction and returns to the original trait.
Neither that theorem nor the nef-line-bundle step eliminates the
additional adaptation degree for \(S^*\), and neither supplies regular
actions on the chosen adapted model.

### 5.2. Labeled stable completion and regular actions

Ascher--Bejleri--Inchiostro--Patakfalvi,
arXiv:2108.07402v2, Definitions 2.7, 2.11, 2.12 and Theorem 2.13,
apply with weight vector \((\epsilon,\kappa\epsilon)\), dimension two,
and volume \(v\). The generic divisors are effective Cartier divisors
on a smooth family, so all the relative-Mumford-divisor hypotheses
hold. A DVR and its finite extensions are normal and hence
seminormal. Properness therefore supplies, after a finite extension,
a stable family
\[
 f:(\mathcal X^{\mathrm{st}};
       \mathcal R^{\mathrm{st}},\mathcal D^{\mathrm{st}})
       \longrightarrow\operatorname{Spec}A
\]
with these two labels and this same generic pair. Include the local
ramification of this extension in (3). One may take a common finite
extension with the divisor model in Section 5.1; uniqueness of the
stable model of the prescribed weighted pair identifies their
stable weighted models. This uniqueness would not identify the stable
model of a different general section.

Let \(G=\langle\iota_{\mathrm{Co}},\iota_{\mathrm{dP}}\rangle\).
Both generators preserve the actual generic \(R,D\). The stack in
Theorem 2.13 is proper and Deligne--Mumford, so its diagonal is proper
and separated. The isomorphism space between the stable family and
itself is its base change. Each given generic automorphism therefore
extends uniquely over \(A\) by the valuative criterion. The extensions
of the inverse, square, and two possible composites have the same
generic restrictions as the corresponding identities. Uniqueness
gives
\[
 \iota_{\mathrm{Co}}^2=\iota_{\mathrm{dP}}^2=1,\qquad
 \iota_{\mathrm{Co}}\iota_{\mathrm{dP}}
   =\iota_{\mathrm{dP}}\iota_{\mathrm{Co}}
\]
on the whole stable family. This proves existence as well as
uniqueness of its regular finite-group action.

### 5.3. The root scheme, its cycle, and the remaining genus assertion

Let \(\overline{\mathcal D}\subset\mathcal X^{\mathrm{st}}\) be the
scheme-theoretic closure of the generic smooth rational root, and
put \(F=\overline{\mathcal D}_0\). The closure is integral and
horizontal, hence its structure sheaf is torsion-free over the DVR
and is flat. Proper flatness gives
\[
 \chi(\mathcal O_F)=1 .
\]
The fixed scheme of \(\iota_{\mathrm{Co}}\) is closed and contains
the generic root. The definition of scheme-theoretic closure
therefore gives
\[
 \overline{\mathcal D}\subset\operatorname{Fix}(\iota_{\mathrm{Co}}),
 \qquad F\subset\operatorname{Fix}(\iota_{\mathrm{Co},0}).
\]
The second involution preserves the closure.

Let \(\mathcal L=\mathcal O(b(K_{\mathcal X^{\mathrm{st}}/A}
 +\epsilon\mathcal R^{\mathrm{st}}
 +\kappa\epsilon\mathcal D^{\mathrm{st}}))\) be an invertible
relatively ample multiple. Constancy of the Hilbert polynomial of
the proper flat root closure gives
\[
 \deg_{\mathcal L_0}[F]_1
   =\deg_{\mathcal L_\eta}D
   =2b\epsilon(1-\kappa)>0.
\]
Thus \([F]_1\) is a nonzero effective fixed cycle. The Euler
characteristic and Hilbert-polynomial assertions use Stacks Project,
Lemma 36.32.2, Tag 0B9T, applied also after twisting by powers of
\(\mathcal L\).

On the regular adapted model, the root closure is Cartier, and its
ordinary central fibre is cut out by a regular sequence consisting of
its local equation and the trait parameter. It is therefore a pure
one-dimensional Cohen--Macaulay scheme of arithmetic genus zero.
This conclusion concerns that adapted fibre. On the stable model,
if \(T_0\subset\mathcal O_F\) is the maximal zero-dimensional
subsheaf and \(\ell=\operatorname{length}T_0\), then
\[
 \chi(\mathcal O_{F^{\mathrm{pur}}})=1-\ell,\qquad
 p_a(F^{\mathrm{pur}})=\ell,\qquad
 [F^{\mathrm{pur}}]_1=[F]_1 .
\]
Accordingly \(\ell=0\), and the comparison with the relative-Mumford
label and the scheme-theoretic central image, are necessary parts of
the original stable genus-zero requirement. They are not consequences
of flatness. The precise existing question is
`qst:coble-stable-root-purity-and-genus`; the K3 countermodel in
[the central-dlt note](../../669-central-dlt/checks/root-purity-k3-countermodel.md)
shows why flatness alone cannot replace it.

ABIP's labeled divisor is Cartier and flat near the generic points
of its fibre support; it is not asserted to be a Cartier divisor
everywhere. In particular the identity
\[
 2\kappa H=B_\kappa-(1-\kappa)R
\]
does not prove separate \(\mathbb Q\)-Cartierness of \(R\), \(D\), or
\(H\) on \(\mathcal X^{\mathrm{st}}\). Determining those separate
extensions on the same root-retaining stable model remains part of
the stated problem.

## 6. Total-to-central sections on the actual stable family

Put
\[
 L_{\log}=K_{\mathcal X^{\mathrm{st}}/A}
       +\epsilon\mathcal R^{\mathrm{st}}
       +\kappa\epsilon\mathcal D^{\mathrm{st}} .
\]
Choose \(b\) so that \(\mathcal L=\mathcal O(bL_{\log})\) is invertible
and relatively ample. Relative Serre vanishing permits replacing \(b\)
by a multiple such that
\(R^if_*\mathcal L^{\otimes n}=0\) for every \(i>0,n>0\);
see Stacks Project, Lemma 30.16.2, Tag 02O1.
The generic and closed fibres have no higher cohomology for these
powers: on the closed fibre this also follows from the multiplication-by-
\(t\) exact sequence and the vanishing just stated. The sheaves
\(\mathcal L^{\otimes n}\) are flat over \(A\), so
cohomology and base change makes \(f_*\mathcal L^{\otimes n}\)
finite locally free and compatible with arbitrary base change
(Stacks Project, Lemma 36.32.4). In degree zero the same statement
is \(f_*\mathcal O=\mathcal O_A\), because the stable fibres are
geometrically reduced and connected (Lemma 36.32.6, Tag 0E0L).
Hence the graded algebra
\[
 S=\bigoplus_{n\ge0}H^0(\mathcal X^{\mathrm{st}},
                         \mathcal L^{\otimes n})
\]
satisfies, with its multiplication maps,
\[
 \boxed{S\otimes_A k
   \simeq\bigoplus_{n\ge0}
          H^0(X_0^{\mathrm{st}},\mathcal L_0^{\otimes n}).}          \tag{4}
\]
It is a finitely generated section algebra and its relative Proj
is \(\mathcal X^{\mathrm{st}}\), since \(\mathcal L\) is relatively
ample.

The regular \(G\)-action preserves each boundary label. The
plurilog canonical sheaf therefore has its natural \(G\)-linearization;
after increasing \(b\), this gives an action on the integral algebra
\(S\). The Reynolds operator
\[
 \frac1{|G|}\sum_{g\in G}g
\]
is an \(A\)-linear idempotent, so invariants commute with any base
change. In particular
\[
 S^G\otimes_A k\simeq(S\otimes_A k)^G.                              \tag{5}
\]
The detailed finite invariant-Proj consequence is
[stable_proj.md](../../669-central-dlt/checks/stable_proj.md).
Equations (4)--(5) use the actual stable log line bundle and the
already extended actions. They do not infer that a generic action
preserves an arbitrarily chosen integral section algebra of
\(A=2H-\delta\), nor do they identify that different contraction with
this stable model.

## 7. Original target and source record

The original question in [problem.md](../problem.md) still requires
the genus-zero root scheme on the same required stable model and the
complete quotient equation, including its conductor. On a smooth
generic fibre,
\[
 q^*W=R,\qquad q^*C=2D,\qquad
 K_X=q^*(K_V+\tfrac12 C),
\]
so
\[
 K_X+\epsilon R+\kappa\epsilon D
 =q^*\!\left(K_V+\epsilon W
              +\frac{1+\kappa\epsilon}{2}C\right).                 \tag{6}
\]
For a normalized central component with an additional branch prime
\(F_j\), where \(q_0^*F_j=2G_j\), Riemann--Hurwitz adds
\(\tfrac12F_j\) to the downstairs boundary. Normalization also
requires the actual conductor with its actual transport; an exchanged
double curve need not remain a conductor downstairs. Thus extending
(6) without a correction requires a proof that the full branch and
conductor calculation has no omitted term. The existing questions
`prob:cusp2-equivariant-contraction`,
`prob:cusp2-245-stable-conductor-comparison`, and
`qst:coble-stable-root-purity-and-genus`
retain these requirements. Regularity, fixed-locus inclusion, and (4)
do not imply them.

The full problem is therefore not declared complete. The
same-trait adapted completion of the particular analytic contact-one
arc is a stronger question than the permitted finite-base-change
construction (3), and is also not supplied by HT Theorem 35.

The retained arithmetic files `cusp245_folded_check.py` and
`cusp245_folded_check.out` concern the displayed lattice identities.
They do not prove curve selection, descent, divisor adaptation, or
central purity. The corrections above use the actual prescribed
\(\ell\)-vector throughout.

Primary sources for the geometric steps are Huybrechts, Sections
6.4.1--6.4.2; [@GHS13, arXiv:1012.4155v2, Theorem 5.6];
AE23 v3, Section 3B, Proposition 4.13, Definition 4.14,
Construction 5.10 and Theorem 3.13; AET23, Theorem 3.14 and
Claim 3.15; Hassett--Tschinkel, arXiv:1411.6259v2, Theorem 35;
Ascher--Bejleri--Inchiostro--Patakfalvi, arXiv:2108.07402v2,
Definitions 2.7, 2.11, 2.12 and Theorem 2.13; and the Stacks
Project lemmas cited in Sections 5--6.
