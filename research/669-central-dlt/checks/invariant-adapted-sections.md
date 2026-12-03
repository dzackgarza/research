# Invariant adapted sections and the remaining base-index-one input

## Outcome

I prove a divisor-only reduction for the accepted cusp-245 family.  It does not
require an effective adapted divisor in advance.  On a same-base smooth
Kulikov model with regular commuting involutions, a relatively basepoint-free
positive multiple of an invariant nef/big extension of $B_\kappa$ automatically
gives an **invariant effective adapted divisor** in the class of a further
positive multiple.  The horizontal ramification and covering-fixed exceptional
divisors still close to effective central cycles, and the generic marked family
and monodromy are untouched.

Consequently the single input missing on this route is the following precise
hypothesis, rather than any stable-Proj assertion.

> **(GBP: a $G$-regular basepoint-free polarized chamber).**  For the
> accepted punctured family, among the same-base Shepherd--Barron
> nef/semiample Kulikov chambers extending a positive integral class
> $dB_\kappa^*$ (with $d$ clearing the denominator of
> $\kappa\in\mathbf Q\cap(0,1)$), there is one chamber on which
> $G=\langle\iota_{\rm dP},\iota_{\rm Co}\rangle\simeq(\mathbf Z/2)^2$
> acts regularly.

Concretely, (GBP) gives a regular smooth proper flat $K$-trivial reduced-SNC
Kulikov model $\mathscr X/A$ over the same trait
$A=\operatorname{Spec}\mathbf C[[t]]$, a relatively nef/big extension
$\mathscr L$ of $\mathcal O(dB_\kappa^*)$, and a relatively basepoint-free
power $\mathscr M=\mathscr L^{\otimes n}$, all with regular $G$-action.
These are precisely the inputs used below.

The Shepherd--Barron step itself requires no base change, so the additional
content of (GBP) is regularity of both induced actions on one terminal chamber.
The four accepted inputs do not establish that fixed-chamber property.  I do
not claim that (GBP) is false.

## 1. The section theorem

Work over a complete affine local trait $A$ with algebraically closed residue
field $\mathbf C$.  Relative basepoint-freeness below means that the canonical
map $\pi^*\pi_*\mathscr M\to\mathscr M$ is surjective (as follows from a
relatively semiample model after increasing the power).  In particular,
central points are included.

**Theorem 1.1 (invariant adapted product section).**  Assume (GBP).  After
replacing $\mathscr M$ by a power if necessary, there is an effective Cartier
divisor $\mathscr D\subset\mathscr X$, invariant under both involutions, with
the following properties.

1. $\mathscr D$ is the zero divisor of a $G$-invariant section of
   $\mathscr Q=\bigotimes_{g\in G}g^*\mathscr M$.  On the punctured family its
   class is $4nd\,B_\kappa^*$; hence $\mathscr Q$ is relatively big and nef.
2. $\mathscr D_0$ contains no irreducible component or double curve of
   $\mathscr X_0$ and passes through no triple point of $\mathscr X_0$.
3. The flat closures $\overline{\mathscr R^*}$ and
   $\overline{\mathscr E^*}$ remain effective.  In particular
   $[\overline{\mathscr E^*}_0]_1$ is a nonzero effective cycle, pointwise
   fixed by $\iota_{\rm Co}$ and preserved by the other involution.

**Proof.**  Let $S$ consist of one arbitrarily chosen point of every
irreducible component of $\mathscr X_0$, one point of every irreducible double
curve, and every triple point.  This is a finite set.  Replace it by its finite
$G$-orbit.

Put $V=H^0(\mathscr X,\mathscr M)\otimes_{\mathbf C[[t]]}\mathbf C$.  Coherence
and properness make $V$ finite-dimensional over $\mathbf C$.  Relative
basepoint-freeness implies that for every $p\in S$ the central evaluation map
$$V\longrightarrow \mathscr M_0(p)$$
is surjective (the target is one-dimensional).  A general $s_0\in V$ is thus
nonzero at every point of $S$, since it avoids finitely many proper
hyperplanes.  Lift $s_0$ to a global section $s\in H^0(\mathscr X,\mathscr M)$.
In particular $s$ is not identically zero.

For each $g\in G$, $g^*s$ is a section of $g^*\mathscr M$.  Put
$$\mathscr Q:=\bigotimes_{g\in G}g^*\mathscr M,\qquad
F:=\bigotimes_{g\in G}g^*s\in H^0(\mathscr X,\mathscr Q).$$
The permuted tensor-product action makes $\mathscr Q$ a $G$-linearized line
bundle and makes $F$ invariant: pulling back by an element of $G$ merely
permutes the four factors.  Thus $\mathscr D:=(F=0)$ is invariant under both
involutions.

At a point $p\in S$, every central section $g^*s$ is nonzero, because the
$G$-orbit of $p$ is contained in $S$ and $s_0$ is nonzero there.  Consequently
$F_0(p)\ne0$.  By the choice of $S$, $\mathscr D_0$ can contain no central
component or double curve and cannot contain a triple point.  This also rules
out vertical irreducible components of $\mathscr D$ supported on a whole
component of $\mathscr X_0$.

Each automorphism $g$ preserves relative nefness.  Therefore every
$g^*\mathscr M$ is relatively nef and $\mathscr Q$ is relatively nef.  On a
punctured K3 fibre, $\operatorname{Pic}^0=0$, and invariance of the flat class
$B_\kappa$ gives $g^*\mathscr M$ and $\mathscr M$ the same class on every
punctured fibre; hence $\mathscr Q$ has class $4nd\,B_\kappa^*$ there.
Since $B_\kappa^*$ is ample, $\mathscr Q$ is
relatively big as well as nef.  The generic marked K3 family is unchanged.
This proves parts (1) and (2).

For part (3), take the integral flat closure of either horizontal effective
divisor in the proper total model.  Its central one-dimensional fundamental
cycle is nonzero and effective.  The fixed scheme of a regular automorphism is
closed, so the closure of $\mathscr E^*$ remains in the covering fixed scheme;
it is preserved by the other involution because the generic divisor is.
Neither purity nor irreducibility of its central cycle is asserted.  The new
section $\mathscr D$ does not alter these closures or the generic marked pair.
$\square$

The same construction works for any finite group $G$ after replacing $4$ by
$|G|$.  It also avoids asking for $G$-linearizations of the separate bundles
$g^*\mathscr M$: only their symmetric tensor product is used.

## 2. Consequence for the exact cusp-245 requirements

If (GBP) is supplied for the accepted family, Theorem 1.1 supplies the required
invariant effective adapted polarizer over the same unramified trait.  It uses
only a positive multiple and a new section, a change expressly allowed in the
request.  All modifications occur before the section choice and no base change
is made in Theorem 1.1.  Hence the generic marked pair is still the accepted
one and the monodromy logarithm remains exactly $N_0$.  AE23 Theorem 3.13 then
reads: Type I has $N=0$, Type II has $N^2=0\ne N$, and Type III has
$N^3=0\ne N^2$.  The accepted $N_0^2=0\ne N_0$ therefore still gives Type II.
The actual reduced-SNC central fibre has no triple points for Type II, but
Theorem 1.1 deliberately handles them too.

If $\kappa$ is irrational, $B_\kappa$ is not the class of a line bundle and
(GBP) cannot be used literally.  The natural line-bundle formulation is for a
fixed rational $\kappa$; this caveat is independent of the geometric gap.

## 3. What remains after bypassing the prescribed-divisor base change

AE23 Definitions 3.10--3.11 define nef and divisor models; Definition 3.11
requires precisely that the central divisor contain no strata.  Definition
3.12 then forms a relative section ring.  AE23 cites Laza and AET for existence,
but those citations do not state an equivariant model or a base-index-one
adapted member for a prescribed divisor.

The primary AET text (arXiv:1903.09742v3, Theorem 3.14 and Claim 3.15; older
numbering is used in some citations) says the extension is "possibly after a
ramified base change".  Its condition $(*)$ is that the closure of the given
$R^*$ contain no double curves or triple points.  Claim 3.15 states:
> "For any Kulikov model $X\to C$ there exists a finite base change $C'\to C$
> and birational modification to a Kulikov model $X'\to C'$ ... satisfying
> $(*)$."

Its proof takes a ramified substitution $t=s^d$, computes a normal fan from
the Newton polyhedron of the divisor's equation, and uses sums of exponents to
choose $d$.  Shepherd-Barron's nef/semiample step, as recalled in AET Theorem
3.14 and in Hassett--Tschinkel's discussion of quasi-polarized models, occurs
over a fixed base, but it is applied **after** this preliminary divisor repair.
Neither text supplies the regular $G$-action on that modified smooth model.

There is a concrete local index obstruction for a prescribed section.  Near a
Type II double curve use the standard semistable local equation
$$xy=t,\qquad D=\{x=y=0\},$$
with the third coordinate transverse to $D$.  The horizontal divisor
$$\mathscr D^*:\quad x+y=0$$
is nonzero on every fibre with $t\ne0$, yet its central restriction contains
$D$.  In the two Newton variables $(x,y)$, the supporting diagonal normal ray
is $(1,1)$, with exponent sum $2$.  This is exactly the kind of additional ray
that the AET construction realizes after $t=s^2$.  At base index $1$ the dual
segment has no interior lattice point, so the stated toric refinement cannot
produce that ray without ramification.  This example is not claimed to be the
local equation of the accepted $B_\kappa$; it shows why existence after finite
base change cannot be specialized blindly to $d=1$ and why a section-change
lemma is needed.

For the present route there is no need to invoke that prescribed-divisor
repair at all.  Starting with the same-base unramified Kulikov model and the
nef/big line-bundle class $dB_\kappa^*$, use Shepherd--Barron's nef extension
followed by his higher-power contraction: both are quoted in AET Theorem 3.14
and the latter is also recorded in Hassett--Tschinkel's quasi-polarized
paragraph.  This produces a nef/semiample chamber without changing the base.
Theorem 1.1 then supplies a different section of a positive multiple and makes
it invariant.  Hence Claim 3.15 is not an unavoidable base-change step for
this route.

What the general line-bundle theorem does not provide is regularity of the two
induced birational involutions on its selected terminal chamber.  Stable or
quasi-polarized section-ring uniqueness gives regular actions on the
contracted target, not on every smooth small/crepant Kulikov model above it.
Choosing a section-ring model and resolving afterwards would reintroduce the
same fixed-chamber question.

The failure of automatic regular lifting is concrete.  On the local conifold
$$Z=\{xy=uv\}\subset\mathbf A^4,$$
the automorphism $\tau(x,y,u,v)=(x,y,v,u)$ swaps the two ideals
$I_1=(x,u)$ and $I_2=(x,v)$.  Their blowups are the two small crepant
resolutions of $Z$ (away from the vertex these ideals are locally principal,
and the exceptional locus is a $\mathbf P^1$).  Universality of blowup makes
$\tau$ interchange the two resolutions rather than act regularly on either
one.  This is only a local counterexample to the general inference, not an
assertion that this equation occurs on the accepted cusp-245 arc.

Thus **(GBP) is exactly the remaining missing lemma**, not relative generation
on a chamber already satisfying (GBP).
Theorem 1.1 proves that last step directly; it does not infer (GBP) from stable
Proj, flatness, or an effective closure.

## 4. Bounded conclusion

The four accepted notes establish the actual punctured family, exact $N_0$,
non-equivariant Kulikov existence and effective horizontal closures in their
stated scopes.  Same-base nef/semiample line-bundle extension supplies the
polarized chambers non-equivariantly.  None of these facts establishes (GBP):
regular actions on a stable or quasi-polarized section-ring model do not prove
regular actions on the selected smooth Kulikov chamber.  Therefore no genuine
adapted equivariant Kulikov/divisor model is hereby claimed.  The first missing
input for this divisor-only route is exactly **(GBP)**.  The old AET
finite-base-change repair is not needed for my section-change argument and is
not offered as an answer.

## Primary texts checked

- AE23, Definitions 3.10--3.12 and Theorem 3.13, plus its base-change formulas
  $xy=t^k$ and $xyz=t^k$.
- AET, arXiv:1903.09742v3, Theorem 3.14 and Claim 3.15, including the full
  Newton-polyhedron proof of Claim 3.15.
- Laza, arXiv:1205.3144v1 (published as 2016), Theorem 2.11 and Remark 2.12;
  both explicitly discuss finite base change and twists in the divisor repair.
- Hassett--Tschinkel, Theorem 35 proof and its paragraph on quasi-polarized
  Kulikov models: nef specialization and relative semiampleness, but no group
  action and no adapted effective section.
- The four accepted cusp-245 notes, especially their express exclusions of an
  adapted equivariant smooth Kulikov/divisor conclusion.
