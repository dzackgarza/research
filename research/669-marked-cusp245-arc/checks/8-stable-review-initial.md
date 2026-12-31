# Publication review, direction 3: weighted stable completion and section rings

**Historical review superseded on the central quotient and stable-image purity/genus assertions.** The initial positive conclusions below were withdrawn in the [central quotient and stable-image gap report](9-stable-quotient-gap.md), including §3. They establish neither absence of extra central ramification nor purity and genus zero of the stable image. The correcting report distinguishes the proved adapted-model and cycle statements from the exact remaining stable-scheme question. The marked arc itself remains subject to the [period](5-period-review-corrected.md) and [generic lifting](7-lifting-gap.md) gaps.

## Verdict and scope

**No gap found in the assigned portion.** More precisely, conditional on the arc, its two marked divisors and involutions, and the AE23 divisor model asserted earlier in `marked-cusp245.md`, I find that the arguments beginning with “The elementary stability calculation” and continuing through Theorem A(4)–(5) and “Central section-ring comparison and retention of the root” prove the stated bounded conclusions. This is **not** a judgment on period selection, production of the displayed initial monodromy, or the separately reviewed existence and component count of the Kulikov model.

I reviewed the actual files in `.ultramath/smx6h9o3i/m6/`, the current definitions at worktree revision `57a72ee5a6d73d35393b5d82e6a048d4e0caf9e7`, ABI(P) arXiv:2108.07402v2 Definitions 2.11–2.12 and Theorem 2.13, AE23 Definitions 3.10–3.12, and Fujino’s primary text for *Fundamental theorems for semi log canonical pairs*, Theorem 1.10. No repository or worktree file was changed.

## 1. Generic positivity and the stable input

Theorem A assumes the standard general resolved one-node numerics
\[
R^2=14,\quad R E=2,\quad E^2=-2,\quad R+E=2H,\quad H^2=4,\quad H E=0.
\]
The current source `the-resolved-surface-and-the-stable-divisor.md` also states that on a general one-node member $H$ is big and nef and its only null curve is $E$. The proof’s use of this hypothesis is legitimate: an integral positive-square curve on a smooth K3 is big and nef, so $R$ is big and nef, and $R+E=2H$ is big and nef. For an integral curve $D\ne E$,
\[
B_\kappa D=(1-\kappa)RD+2\kappa HD>0,
\]
while $B_\kappa E=2(1-\kappa)>0$. Thus $B_\kappa$ is ample for every fixed $0<\kappa<1$. The displayed identities
\[
B_\kappa^2=14+4\kappa-2\kappa^2,\qquad B_\kappa E=2(1-\kappa)
\]
are correct. After clearing the rational denominator of $\kappa$, one obtains a Cartier multiple suitable for AE23. On the general locus $R,E$ are smooth and meet transversely, so for sufficiently small positive $\epsilon$ the two-boundary pair is klt; its log canonical divisor is $\epsilon B_\kappa$, hence ample. Its dimension and volume used in the moduli functor are fixed at $d=2$ and $v=\epsilon^2B_\kappa^2$.

## 2. ABI(P): the actual labeled functor and base change

ABI(P) Definition 2.11 requires each $(X,D_i)\to S$ separately to be a family of pairs in Definition 2.7, with $X\to S$ flat and with connected S2 fibres. Definition 2.12 then requires relative Q-Cartierness and stable fibres at the fixed coefficient vector. Theorem 2.13 gives a proper DM stack representing these stable families over seminormal bases once $d$, $v$, and the positive rational coefficient vector are fixed.

Here $a=(\epsilon,\kappa\epsilon)$ lies in $(0,1]^2$ for small $\epsilon$, and the smooth one-node input satisfies all the relative-divisor conditions. Consequently proper valuative stable completion, after any necessary finite base change, is applicable to the **two separately labeled** divisors $R,E$; the citations are not limited to an unlabeled sum. A DVR and its finite ramified covers are seminormal. Stable fibres yield the asserted central semi-log-canonical pair with ample log canonical divisor. ABI(P)’s marked-family pullback supplies the claimed compatibility with base change; it does not assume reducedness or irreducibility of a central labeled curve.

Separatedness applies because both generic involutions preserve the labeled weighted object. The Coble involution preserves $R$ and fixes $E$; the del Pezzo involution preserves $R$ and, by the commuting one-node geometry, preserves the exceptional fixed curve $E$. Comparing a stable filling with its pullback by either involution therefore gives an extension as a regular automorphism of the whole stable family. This argument does not require the excluded Enriques involution.

## 3. Effective root, fixed locus, genus, marking, and degree

Effectivity of $E_0$ is part of the labeled divisor datum, not an inference from a cohomology class. Since the extended total stable family over the DVR is normal and the marked divisor is the divisorial closure of the punctured divisor, $\mathcal O_{\mathcal E}$ has no $t$-torsion; $\mathcal E\to\operatorname{Spec}A$ is flat and proper. Flat specialization therefore gives a pure effective one-dimensional central cycle. The closed inclusion of the generic root in $\operatorname{Fix}(\iota_{\rm Co})$ yields the corresponding central support inclusion. Neither assertion requires irreducibility, reducedness, or an identification of the whole central fixed locus.

Arithmetic genus is constant in this flat proper family of curves, including for a nonreduced or reducible central fibre. Thus the generic smooth rational root specializes to a cycle of arithmetic genus zero. This is not a claim that every component is a smooth rational curve.

For the normal-degree assertion on the **adapted** model, apply AE23 Definitions 3.10–3.12 to the line bundle associated with a positive Cartier multiple of $B_\kappa$ and to the section whose divisor is that multiple of $R+\kappa E$. The adapted divisor has no central component, double curve, or triple point in its support. The same is consequently true for every horizontal constituent of $R+\kappa E$, including the root closure. On this smooth total space $\mathcal O(\mathcal E)$ is invertible, so the degree of $\mathcal O(\mathcal E)|_{\mathcal E}$ is constant in the flat family and equals the generic $E^2=-2$. The proof states this degree on the adapted model, not on the singular stable model. This distinction is sufficient; no normal bundle on the singular stable central fibre is needed.

The generic marked class is transported by the actual family, and $N\alpha_{10}=0$ makes it compatible with the local degeneration. The central marking is understood through flat/adapted specialization, not through an unjustified constancy assertion for $H^2$ of singular stable fibres.

Finally, $B_\kappa$ is relatively nef on the adapted model. Flatness gives the same total degree $B_\kappa E_0=2(1-\kappa)>0$ centrally. Hence not all root components have degree zero, so the central section-ring morphism cannot collapse the whole labeled cycle to a point. The source asks only for noncontraction of the cycle as a whole and explicitly disclaims irreducibility; positivity need not imply that every component survives.

## 4. Coble quotient coefficient, slc, stability, and base change

The generic identities are also recorded in the current worktree:
\[
q^*W=R,\qquad q^*C=2E,\qquad K_X=q^*(K_V+C/2).
\]
Substitution gives
\[
K_X+\epsilon R+\kappa\epsilon E
=q^*\left(K_V+\epsilon W+\frac{1+\kappa\epsilon}{2}C\right),
\]
so the boxed coefficient is exact. The verifier’s check $2a-1=\epsilon\kappa$ is correct but is only an arithmetic confirmation, not the geometric proof.

The regular finite group quotient exists on the completed projective family and commutes with the base parameter. On normal total families the divisor identities extend in codimension one; restriction/adjunction then gives the corresponding central equation, with conductors included when one passes to normalizations for the slc criterion. Read literally as a formula for a normalized central canonical divisor with no conductor, the notation would be inadequate; in context the displayed equation is expressly codimension-one/on normalization and the proof explicitly invokes the reduced normalization and conductor. Under that stated interpretation there is no coefficient discrepancy.

A new purely vertical ramification divisor on a normal total family cannot be silently omitted: at the generic point of a central component the total space is regular, and a base-trivial finite automorphism fixing that component pointwise would be tangent-trivial and hence trivial there. The horizontal generic ramification formula consequently has no unexamined component supported on a whole central component. After central adjunction, the finite-cover slc criterion applies to the normalized pairs with their reduced conductors. The quoted Kollár–Mori normal finite-cover statement is used together with, not instead of, this slc normalization step.

The quotient coefficients $\epsilon$ and $(1+\kappa\epsilon)/2$ are less than one for small $\epsilon$. Finite pullback of the ample upstairs log divisor makes the displayed downstairs divisor ample as well (a finite surjective pullback is ample exactly when the downstairs divisor is ample). Thus the quotient is itself a stable pair. Marked/finite-cover pullback under further finite base change does not change any of these coefficients.

## 5. Fujino 1.10 and the total-to-central ring

The primary statement of Fujino Theorem 1.10 is: for a projective $\pi:(X,\Delta)\to S$ from an slc pair and a Cartier $D$, if $D-(K_X+\Delta)$ is nef and log big over $S$, then $R^i\pi_*\mathcal O_X(D)=0$ for $i>0$. For a smooth pair, “log big” checks bigness on its slc strata; with zero boundary this poses no extra central-conductor hypothesis.

On the smooth Kulikov total space take $(\mathcal X,0)$, and apply the adapted-divisor construction to a positive Cartier multiple of $rB_\kappa$. Then $\mathcal L=\mathcal O(r\mathcal B)$ is Cartier, $K_{\mathcal X}\sim0$, and $m\mathcal L-K_{\mathcal X}$ is relatively nef and log big for every $m>0$. These are precisely Fujino’s hypotheses. No Enriques action or numerical triviality of a central canonical divisor is used.

Multiplication by $t$ gives
\[
0\to\mathcal L^{\otimes m}\xrightarrow{t}\mathcal L^{\otimes m}
\to L^{\otimes m}\to0,
\]
because $\mathcal O(-\mathcal X_0)=(t)$ is principal. Total higher vanishing therefore gives central higher vanishing and surjectivity of every positive-degree restriction map. Degree zero is identified separately from connectedness and the unit sections. Hence the graded tensor-product formula is valid in every degree. Relative Proj commutes with base change and is unchanged by passage to a Veronese. This establishes the claimed central section-ring comparison.

## 6. Effect of ramified degree $m$

The formulas checked here use only the flat generic pair, its labels, and the adapted line bundles. They do not divide by $m$, assume $m=1$, or infer primitivity after base change. Effectivity, genus, normal degree, noncontraction, quotient coefficients, slc/stable descent, and the section-ring argument are therefore independent of the separately tracked change $\lambda\mapsto m\lambda$ and of the $m$-fold double-curve/component counts.

## 7. Computational verification

I reran `verify_cusp245.py`. Its output reproduces `verify_cusp245.out` byte-for-byte. The checks of $\lambda$, $\ell$, rank, both numerical positivity identities, and $2a-1=\epsilon\kappa$ pass. My rerun is saved as `verify_cusp245.rerun.out`.

## Checked conclusion

Within direction (3), I checked generic ampleness; SNC/klt and stable input; fixed dimension, coefficients, and volume; ABI(P) multiple labels, properness, representability over the relevant bases, and marked base change; both involution extensions; effectivity and fixed-locus specialization; arithmetic genus without irreducibility; the adapted normal degree and marking; noncontraction as a whole; the exact quotient coefficient, normalized/conductor slc interpretation, quotient ampleness and base change; every hypothesis of Fujino 1.10; the restriction sequence, degree zero, Proj and Veronese steps; and independence from ramified degree $m$. I find no first genuine gap in this chain. Earlier period-selection and Kulikov-existence assertions remain outside this verdict.
