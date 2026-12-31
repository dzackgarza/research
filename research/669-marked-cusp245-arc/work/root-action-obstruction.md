# Cusp 245: a transport obstruction and the correct local placement of the Coble branch

**Status.** I did not construct the genuine modified marked divisor model required by
`prob:cusp2-equivariant-contraction`. I prove two precise statements about the only
explicit fixed-root equations presently supplied:

1. their displayed one-parameter family and involution cannot be promoted, by finite
   base change and simultaneous resolution, to the required direct one-node Coble
   family with a relative fixed exceptional root;
2. after contraction to the $\frac14(1,1)$ model, no branch divisor passes through
   the image of the fixed root. The branch curve lives on the resolution and is
   contracted. A literal requirement of a branch/conductor curve through the quarter
   point is false; the global conductor has to be specified separately.

These are countermodels to particular proposed completion methods, not a proof that no
other modified cusp-245 model can exist. They do not close research #669.

All source references below are to the assigned worktree at HEAD
`637d550c782a2c629b52314caff7c80e104f3efa`.

## 1. The exact geometric input being tested

The equations are those of
`research/669-fixed-root-central-model/checks/component.md`, Sections 1--5, and its
companion `checks/gluing.md`. They are not being used as a cusp-245 smoothing. Put
$Y=\mathbf F_4$, let $C$ be its negative section, and put $M=C+6F$. On $Y-C$ the
double cover is

$$
S_t:\qquad z^2=a(x)w^2+c_t(x),
$$

where

$$
a=x^4+1,\qquad q=1+x^2+x^4+x^6+x^8+x^{10},
$$
$$
c_t=q\big((x-1)^2+t(x+1)^2\big),
$$

with reciprocal transitions $x'=x^{-1}$, $w'=w/x^4$, $z'=z/x^6$. The two regular
commuting involutions are

$$
\delta(x,w,z)=(x,w,-z),\qquad
\sigma(x,w,z)=(x^{-1},-w/x^4,-z/x^6).
$$

After shrinking the base, $S_t$ is smooth for $t\ne0$, and $S_0$ has exactly one
singularity, an $A_1$ point at $p=(1,0,0)$. Its minimal resolution is $\nu:V\to S_0$,
with exceptional $(-2)$-curve $E_0$. The lift of $\sigma$ fixes $E_0$ pointwise. On
$V$, $H=\nu^*\pi_0^*M$ is big and nef, and

$$
H^2=16,\quad H\cdot E=4,\quad H\cdot E_0=0,\quad E^2=-8,\quad E_0^2=-2,
$$

where $E$ is the elliptic anticanonical boundary. The quotient resolution has branch
curve $C_0=\psi(E_0)$, with $\psi^*C_0=2E_0$ and $C_0^2=-4$. Contracting $E_0$ and
$C_0$ gives the local $\frac14(1,1)$ model.

The direct one-node source requires a different kind of relative input. In
`writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group/the-one-node-direct-projective-construction.md`:

* `prop:del-pezzo-type-on-the-resolution(1)` says that the Coble lift fixes each
  exceptional $(-2)$-curve pointwise;
* `prop:one-node-family(1)--(4)` says that these curves form the exceptional divisor
  $\mathcal D$ of a smooth proper equivariant family, that
  $\mathcal D_b^2=-2$, $\mathcal H_b\cdot\mathcal D_b=0$, and that their classes are
  Gauss--Manin-flat;
* `prop:tuple-of-the-construction(1)--(3)` identifies that relative effective curve
  with the label $\alpha$.

Thus, for the *same* regular involution in a degeneration of direct one-node covers,
the fixed root is relative data over the punctured base. It is not merely a curve
appearing on an unrelated central equation. The family-level statement also agrees
with `thm:coble-equivariant-one-node-boundary` in
`writing/coble/lattices-and-moduli/moduli-construction/the-moduli-functor.md`:
its boundary contraction/resolution
constructions, including the fixed section and exceptional divisor, commute with
arbitrary base change.

## 2. Fixed-locus computation for the displayed family

### Proposition (fixed-locus jump)

For every $t\ne0$ in the shrunken base, $\operatorname{Fix}(\sigma_t)$ consists of
four points on the elliptic boundary $E$ and has no divisorial component. On the
minimal resolution $V$ of $S_0$, it consists of the same four boundary points
together with the pointwise-fixed curve $E_0$.

In particular, no finite base change followed by simultaneous resolution can give
this family a relative, $\sigma$-fixed effective $(-2)$-divisor over the punctured
base specializing to $E_0$.

### Proof

Work first in the finite $(x,w,z)$ chart, away from $w=\infty$. Fixedness under
$\sigma$ gives

$$
x^2=1,\qquad w=-w/x^4=-w,\qquad z=-z/x^6=-z,
$$

so $w=z=0$. Substitution into the cover equation gives $c_t(x)=0$. But direct
expansion gives the exact identities

$$
c_t(1)=24t,\qquad c_t(-1)=24.
$$

Neither vanishes for $t\ne0$. The reciprocal chart has the same formulas after
replacing $(x,w,z)$ by $(x',w',z')$, so it adds no finite fixed point.

Near $C$, put $u=w^{-1}$ and $s=z/w$. Then $E=(u=0,\ s^2=a(x))$ and

$$
\sigma|_E(x,s)=(x^{-1},s/x^2).
$$

Its fixed points lie over $x=\pm1$. Since $a(1)=a(-1)=2$, there are two points over
each of those values. These four points are distinct from the ramification points
of $E\to C$, which lie over the four roots of $a$. There is no fixed boundary curve:
the two points over each $x=\pm1$ are exchanged by the deck involution, not collapsed
into a pointwise-fixed copy of $E$. This proves the noncentral assertion.

At $t=0$, there is one additional fixed point $p$. On the coordinates
$(x-1,w,z)$, $d\sigma_p=-\mathrm{id}$. In the standard smooth two-to-one presentation
of the $A_1$ germ its lift to $V$ is multiplication by $i$, so the exceptional conic
is fixed pointwise. The four boundary fixed points persist. This proves the central
assertion.

Finally, a finite substitution $t=s^r$ changes none of the preceding fixed-point
computations on any fibre with $s\ne0$. Simultaneous resolution is an isomorphism on
the already smooth noncentral fibres, so it creates no fixed divisor there. If a
relative effective divisor $\mathcal D$ over the punctured base satisfied
$\mathcal D_b\subseteq\operatorname{Fix}(\sigma_b)$ for every $b$, every
$\mathcal D_b$ would be a divisorial component of that fixed locus, contradicting the
computation. This rules out the asserted base-change/resolution repair. $\square$

The jump is compatible with no-jump criteria which assume a regular action on a
smooth total semistable family: that is not the object displayed here. Its central
component acquires the $A_1$ singularity, and the resolution introduces the new
central fixed curve.

### The other displayed involution is not a relabelling escape

For $t\ne0$, the divisorial fixed locus of the deck involution $\delta$ is the
ramification curve $R_t$. Since $R_t\sim\pi_t^*M=:H_t$ and $K_{S_t}=-E$,

$$
R_t^2=16,\qquad R_t\cdot E=4,\qquad
2g(R_t)-2=R_t\cdot(R_t+K_{S_t})=16-4=12.
$$

Thus $R_t$ has genus seven, rather than being a smooth rational $(-2)$-curve. The
central pointwise-fixed rational curve cannot be obtained just by exchanging the
names of $\delta$ and $\sigma$.

### Consequence for marked transport

With its own $t$-parameter and its own involution $\sigma$, this family cannot supply
the relative $\alpha_{10}$-root of a direct one-node Coble family. The obstruction is
visible before any monodromy calculation: there is no generic fixed root to mark.
Finite base change does not change that fact. The gluing companion likewise builds
$X_t=S_t\cup_E W$ as a reducible Type-II-shaped surface for every $t$; it is not a
punctured family of smooth K3 surfaces.

This does **not** preclude the central scheme $V$ from occurring in some other, as
yet unconstructed, family. That alternative would have to supply independently:

1. an actual smooth proper family of resolved one-node K3 covers over the punctured
   branch, with its relative $\sigma$-fixed exceptional divisor;
2. the regular global Coble and del Pezzo lifts and the prescribed polarization;
3. a modification/gluing map to the displayed central equations;
4. specialization of the Gauss--Manin-flat root class to $\pm\alpha_{10}$, together
   with the Type II period, elliptic modulus and marked conductor.

An isomorphism of central equations, or the name $E_0$, supplies none of these items.
This is sharper than the scope disclaimer in the old report: the specific displayed
family fails a necessary relative fixed-locus condition, not merely an unstated
realization hypothesis.

## 3. What the null-curve restriction actually decides on these equations

The available file `computations/reports/669-stable-conductor-null-restrictions.md`
proves only a conditional proposition: on a smooth rational end with $K_V=-E$ and a
big nef class, any null curve other than $E$ is a $(-1)$-curve meeting $E$ once or a
$(-2)$-curve disjoint from $E$; the whole null span is negative definite. The file
named in the task, `computations/reports/669-cusp245-effective-null-alternatives.md`,
is absent both from the assigned worktree and from its `omm/main` tree. I therefore
do not attribute any additional conclusion to that filename.

For the explicit $V$ here, a complete null configuration can in fact be proved from
$H=\nu^*A$, with $A=\pi_0^*M$ ample on $S_0$. If $H\cdot D=0$ for an integral curve
$D$, then $A\cdot\nu_*D=0$, so $\nu_*D=0$. The only exceptional curve of the minimal
resolution $\nu$ is $E_0$. Hence

$$
\{D:H\cdot D=0\}=\{E_0\},\qquad H\cdot E=4>0.
$$

So the semiample contraction on this retained end contracts exactly the root and not
its elliptic boundary. It does not reveal the $(C_9,C_{10},C_{11})$ configuration or
an $\alpha_{10}$-marking. On the other, zero-polarization end of the companion model
the polarization is not big, so the cited big-nef null proposition has no application
there; the explicit Ferrand pushout, not that proposition, computes its contraction.

## 4. The quarter point cannot carry the contracted branch divisor

The old component report correctly computes the local singularity. Its conclusion
that no branch divisor passes through that point is a general local fact, and it
forces a correction to any literal contrary wording in
`prob:cusp2-equivariant-contraction(3)--(4)`.

At the $A_1$ germ use

$$
\mathbf A^2_{u,v}/(u,v)\sim(-u,-v)
 \simeq (xy-z^2=0),\qquad (x,y,z)=(u^2,v^2,uv).
$$

The lift of $\sigma$ is $(u,v)\mapsto(iu,iv)$. Together with the presentation
involution this is the group $\mu_4$ acting diagonally with weights $(1,1)$; hence the
quotient is $\frac14(1,1)$. Every nonidentity element of that diagonal group fixes
only the origin in codimension at least two. Therefore the quotient map
$\mathbf A^2\to\mathbf A^2/\mu_4$ is unramified in codimension one. In particular
there is no branch divisor through the image of the origin.

Equivalently, in the resolved picture, the pointwise-fixed curve $E_0$ produces the
ramification divisor $C_0$ on $W=V/\sigma$. But $C_0$ is exceptional for the
contraction $\mu:W\to Q$. It cannot descend to a branch curve through $q=\mu(C_0)$.
The old equations explicitly confirm this conclusion.

Thus:

* the valid local statement is “the fixed root gives a branch curve on the crepant
  resolution, and its equivariant contraction yields a $\frac14(1,1)$ point”;
* it is false to require a quotient branch divisor through that contracted point;
* if “conductor” in clause (4) means a one-dimensional nonnormal double locus at the
  image of the root, that literal requirement is also impossible, since the image is
  a point. If it means the conductor of the entire glued central surface, that is a
  separate global datum and is not determined by the root quotient.

No branch coefficient should be inserted at $q$. The resolution calculations which
matter are instead $\psi^*C_0=2E_0$, $C_0^2=-4$, and the discrepancy corrections
recorded in `component.md`, Section 4.

An exact replacement for the local part of the still-open problem is therefore:
“on the crepant resolution, identify the transported fixed curve and its class, and
prove that its quotient branch is the effective curve contracted over the quarter
point; after contraction, compute the global conductor and log pair separately,
without adding a branch divisor through that point.” This retains, rather than
removes, the required global conductor and marking obligations.

## 5. Why the remaining prescribed action is still not obtained

On any smooth model actually carrying irreducible $C_9,C_{10},C_{11}$ with the
stated classes, the existing proof at `thm:cusp2-no-regular-coble-involution` is
correct and applies verbatim. Indeed

$$
w_{\alpha_{10}}(\alpha_9)=\alpha_9+\alpha_{10},\qquad
(\alpha_9+\alpha_{10})\cdot\alpha_9=-2+1=-1,
$$

whereas two distinct irreducible curves meet nonnegatively. The same reflection also
sends the effective $\alpha_{10}$-class to its negative. Consequently the required
modification cannot be an assertion that the reflection itself is regular on such an
unchanged model.

Nor is contracting just $C_9\cup C_{10}\cup C_{11}$ an equivariance proof: the two
formal actions send their classes outside that triple. At the null point, the actual
curves and their specialization must first be supplied. The explicit $V$ above has
null configuration $\{E_0\}$, but no identification of $E_0$ with a marked
$\alpha_{10}$ and no regular Enriques involution satisfying the prescribed operator
identity. On $V$, if both $\sigma$ and a commuting Enriques involution were regular
and satisfied $I_{\rm Co}=w_{\alpha_{10}}I_{\rm En}$, their composition would make
$w_{\alpha_{10}}$ regular too, contrary to the effectivity argument. Thus a solution
must use a genuinely different model or a precisely described birational/contracted
action, not just rename $\sigma$.

## 6. Exact residual and no-overclaim boundary

A complete solution of direction (5) would have to repair the generic one-node family
or supply another genuine family, construct the equivariant modified model over it,
prove the operator identity on the relevant cohomology/marking, and then compute the
actual global component/conductor gluing and stable contraction. The old local
quarter quotient, the complete null set $\{E_0\}$ on $V$, and the companion Ferrand
pushout remain valid bounded local results. They do not satisfy these global inputs.

Accordingly this note proves the failure of two specific shortcuts and gives the
corrected local branch statement. It does not assert a universal nonexistence theorem
at cusp 245, a cusp-245 realization, or a Type II/III exhaustion theorem.

## 7. Independent computation

`verify_fixed_root_transport.py` uses only exact SymPy arithmetic. It checks the
reciprocal transitions, $c_t(1)=24t$, $c_t(-1)=24$, the central gcd and node equations,
an explicit smooth transverse noncentral witness $t=1/10$, the genus-seven deck fixed
curve, and the central intersection/quotient numbers. Run with bytecode writing
disabled:

```
PYTHONDONTWRITEBYTECODE=1 python3 verify_fixed_root_transport.py
```

The successful output is retained in `verify_fixed_root_transport.out`.
