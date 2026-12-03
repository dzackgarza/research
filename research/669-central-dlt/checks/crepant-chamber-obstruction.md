# Equivariant modified-Kulikov audit for the accepted cusp-245 arc

## Outcome

I do **not** obtain the requested model, and I do not assert that it cannot exist.
The single failed hypothesis is the following concrete **fixed-chamber selection
lemma**, denoted (FC).

> **(FC)** For the accepted punctured family, with
> $G=\langle\iota_{\rm dP},\iota_{\rm Co}\rangle\simeq(\mathbf Z/2)^2$,
> there is, over the **same** unramified trait $A$, one member
> $(\mathscr X,\mathscr D)$ of the nef/divisor-model modification construction
> for a positive multiple of $B_\kappa$ such that
> 1. $\mathscr X$ is a smooth $K$-trivial reduced-SNC Kulikov model;
> 2. both generic involutions act regularly on $\mathscr X$; and
> 3. $\mathscr D$ is effective and relatively nef/big, has horizontal class a
>    positive multiple of $B_\kappa$, and $\mathscr D_0$ contains no component,
>    double curve, or triple point.

No $G$-invariance of $\mathscr D$ itself is needed in (FC): Section 1 below
supplies it by symmetrization.  The missing issue is therefore not another
section-ring argument.  It is the selection of a **$G$-fixed Kulikov/divisor
chamber**, equivalently compatible $G$-equivariant crepant choices at the small
contractions of the stable model.  At a $G$-fixed small-contraction stratum,
the concrete local input is that its stabilizer fix at least one Kulikov
small-resolution chamber, rather than interchange the available sides.
The accepted inputs do not prove (FC), and there is a genuine local obstruction
to inferring it from separatedness or from regularization alone.

## 1. Why (FC) is exactly sufficient for all the remaining output

Assume (FC), and put $\mathscr B=\mathcal O(\mathscr D)$.  Let
$\mathscr D'=\sum_{g\in G}g^*\mathscr D$ (equivalently, use the product of the
four sections).  Each $g$ preserves the central fibre and permutes its zero-,
one-, and two-dimensional strata.  If a stratum $S$ were contained in
$(g^*\mathscr D)_0$, then $g^{-1}S$ would be a stratum contained in
$\mathscr D_0$, contrary to (FC)(3).  Thus $\mathscr D'_0$ contains no such
stratum.  It is $G$-invariant, effective, relatively nef/big, and represents the
corresponding positive multiple of $B_\kappa$, since that class is invariant
and ample on the punctured fibres.  This proves the requested invariant adapted
polarizer, allowing precisely the stated positive multiple/section change.

Let $\mathscr E$ be the closure of the horizontal covering-fixed exceptional
family in $\mathscr X$.  It is integral and dominates the DVR, hence is flat;
its central one-dimensional fundamental cycle is nonzero and effective.
Closedness of the fixed scheme shows that it is pointwise fixed by
$\iota_{\rm Co}$ and preserved by the other involution.  Thus root effectivity
is preserved.  No purity, irreducibility, genus, or double-curve purity of
$\mathscr E_0$ is being asserted.

The generic marked pair is unchanged by the modifications.  The two regular
actions commute because they commute on the dense punctured family.  Since no
base change is made, the monodromy logarithm is still exactly the accepted
$N_0$.  AE23 Theorem 3.13 then gives Type II from $N_0^2=0\ne N_0$.  Hence (FC)
would give the entire bounded prerequisite, without invoking any further base
change.

## 2. What the accepted constructions actually supply

Hassett--Tschinkel Theorem 35 states that a K3 surface over
$\mathbf C((t))$ has a Kulikov model iff its monodromy is unipotent.  This
applies here without further ramification, but its statement has no group and
no divisors.  AE23 Definitions 3.10--3.12 subsequently supply nef, divisor,
and stable models.  In particular, Definition 3.11 requires exactly that the
central divisor contain no strata, and Definition 3.12 forms a relative section
ring.  Neither stated result says that the Kulikov/divisor model can be chosen
equivariantly.

The accepted fixed-root note correctly obtains regular actions on the
quasi-polarized section-ring model $Z$ by extending the invariant section
algebra.  If $c:\mathscr X\to Z$ is the quasi-polarized crepant contraction,
the lift of each $g\in G$ to $\mathscr X$ is defined on $c^{-1}(U)$ whenever
$g$ preserves $U\subset Z$ and $c$ is an isomorphism over $U$.  Consequently,
all remaining indeterminacy is over the small central exceptional locus of
$c$.  This localizes (FC) to the crepant chambers; it does not solve it.

The separate fibre-product/equivariant-resolution regularization in the
accepted unramified-product note also cannot close the gap.  It produces a
regular $G$-action, but gives neither discrepancy control nor reduced-SNC
control.  For example, even blowing up one smooth closed point of a smooth
$K$-trivial threefold with exceptional divisor $F$ gives
$K_{\widetilde X}=\pi^*K_X+2F$; hence generic equivariant resolution cannot be
asserted $K$-trivial.  Its central fibre likewise need not be reduced SNC.
Combining this model with stable separatedness does not produce (FC).

## 3. The mathematical obstruction to an automatic equivariant crepant choice

Regularity on the section-ring/stable model does not in general imply a regular
lift to a smooth crepant resolution.  Here is the standard local mechanism,
included to make the failure of that implication explicit rather than merely
bibliographic.

Let
$$Z=\{xy=uv\}\subset\mathbf A^4,\qquad
\tau(x,y,u,v)=(x,y,v,u).$$
The two conifold small crepant resolutions are the blowups governed by the two
non-Cartier Weil divisors
$$D_1=(x=u=0),\qquad D_2=(x=v=0),$$
respectively the blowups of $I_1=(x,u)$ and $I_2=(x,v)$.  Away from the vertex
each ideal is locally principal, so these blowups are isomorphisms there; over
the vertex each exceptional locus is a $\mathbf P^1$.  But
$\tau^*I_1=I_2$ and $\tau^*I_2=I_1$.  Universality of blowup therefore makes
$\tau$ interchange the two small resolutions rather than act on either one.
An ordinary point blowup is not a substitute: its exceptional divisor has
positive discrepancy, so it is not crepant.  This is the side-swap obstruction
to a fixed crepant chamber.  It is **not** being claimed that this particular
local equation occurs on the accepted arc; it disproves the general
crepant-resolution inference on which an argument from separatedness alone
would depend.

AE23 Definitions 7.15--7.19 describe M0/M1/M2 modifications and relate Kulikov
models by them, but do not assert a fixed point for a finite group permuting
those modifications.  Thus citing that theorem, or averaging after
equivariant resolution, cannot prove (FC).

## 4. Why the closest primary positive theorems do not prove (FC) here

### 4.1 AE22 Lemma 4.10 shows that the regularity issue is real for fixed roots

For a Heegner move, AE22 Lemma 4.10 considers an additional invariant
$(-2)$-curve, pointwise fixed in the $(+1,-1)$ case.  Its proof states:
> "The birational involution on $X$ equaling $\iota_t$ on the general fiber
> extends to a regular involution of $\overline X$"
after "the small contraction $X\to\overline X$".  In the $(+1,-1)$ case it
also records that $E$ is pointwise fixed by the central involution although it
is not in the flat limit of generic ramification.
Invariant cohomology and a pointwise-fixed horizontal root therefore do not
make the action regular on the smooth total space.  This does not prove
nonexistence for our 245 arc, but it rules out using AE22 Lemma 4.10 itself as
the regular smooth extension required by (FC).

### 4.2 AEGS Theorem 4.6 has a generic-model hypothesis and no tie to this arc

AEGS Theorem 4.6 states:
> "For all $\lambda\in C_J$, the general divisor model $(X,R)\to(C,0)$ with
> monodromy invariant $\lambda$ admits a second involution $\iota_{En}:X\to X$
> extending the Enriques involution on the general fiber ...".
Its proof uses anti-invariant central period points and constructs smoothings
keeping the corresponding polarization.  The statement concerns a **general
divisor model** with a monodromy invariant, not every tangent-selected arc in
the additional effective-root locus.  Equal $\lambda$ alone does not identify
the generic marked pair, the complete period map, or the effective horizontal
$\delta$.  The theorem supplies no central effective model of our exceptional
curve nor the two-divisor $B_\kappa$ adaptedness required by (FC).

AEGS Remark 4.11 makes the remaining regularity limitation explicit:
> "$\iota_{En}$ will in general be a birational involution. This issue arises
> even for Type I degenerations, when $X_0$ acquires a $(-2)$-curve."
The suggested contraction of central ADE configurations gives a contracted or
dlt model, not a proof that a smooth $K$-trivial SNC model remains.  Moreover,
AE22 Section 8H's existence of Type II models does not identify one with the
accepted full-lattice exact $N_0$ arc; monodromy-invariant vectors and the
normal monodromy coordinate must not be conflated.

Consequently neither AEGS Theorem 4.6 nor AE22 Section 8H can be quoted as the
missing fixed-chamber lemma for this specific one-node family without a new
one-node/effective-root deformation and selection argument.

## 5. Bounded conclusion

The accepted exact monodromy, unramified Kulikov existence, stable-model
regularity, and effective closure arguments stop at two different objects:
(i) a smooth Kulikov/divisor model on which the actions may only be birational,
and (ii) a regular $G$-equivariant section-ring or graph-closure model without
the required smooth $K$-trivial reduced-SNC conclusion.  The first precise
unproved hypothesis is **(FC): a $G$-fixed adapted Kulikov/divisor chamber on
the same trait**.  Side-swapping at small crepant contractions is a concrete
obstruction to deriving (FC) from invariant stable Proj or equivariant
resolution.  I therefore report failure of the construction, not a
nonexistence theorem for the accepted cusp-245 family.  No finite base change
is used or offered as an answer; in particular, a half-transvection or a
root-of-$t$ substitution would change the monodromy normalization and is
outside this base-index-one request.

## Primary texts read

- `.scratch/issue669-sources/ht.txt`, Theorem 35 and the surrounding proof.
- `.scratch/issue669-sources/ae23.txt`, Definitions 3.1, 3.10--3.12, Theorem
  3.13, and Definitions 7.15--7.19.
- `.scratch/issue669-sources/ae22.txt`, Lemma 4.10, Theorem 8.3 and Section 8H.
- `.scratch/issue669-sources/aegs-primary.txt`, Theorem 4.6 and Remark 4.11.
- The four accepted notes named in the task, especially their explicit scope
  exclusions in `global-marking.md` Section 7,
  `fixed-root-compatibility.md` Section 5, and
  `unramified-product-regularization.md` Section 1.
