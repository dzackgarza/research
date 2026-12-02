# Publication review, direction 3: weighted stable completion and section rings

## Verdict and scope

**First gap found in the assigned portion: Theorem A(5), the unconditional boxed central Coble quotient formula and the stability conclusion drawn from it.** The proof establishes the formula on the smooth generic fibres, but it does not prove that ramification of the central restricted double cover consists only of the specialization of the generic branch divisor. A central restricted involution can acquire a new fixed curve; fixed loci and ramification divisors do not in general commute with base change. In that case the displayed quotient coefficients need an additional central branch correction. The tangent argument in my previous draft excluded only ramification along a whole vertical divisor of the total space and did not address this central-fibre possibility.

Theorem A(4), including effectivity, fixed-locus inclusion, arithmetic genus zero without irreducibility, adapted normal degree, and noncontraction as a whole, is separately checked below and does not repair or depend on that omitted central ramification assertion. The Fujino total-to-central section-ring comparison is also independently valid when AE23's divisor-model construction is applied to the actual $B_\kappa$ extension, as detailed below. This report is **not** a judgment on period selection, production of the displayed initial monodromy, or the separately reviewed existence and component count of the Kulikov model.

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

## 4. First gap: the central Coble quotient coefficient and slc/stable inference

### Exact locations

The defect occurs in **Theorem A(5)**, which asserts unconditionally that, “on normalization (and in codimension one on the slc models),”
\[
K_{\bar{\mathcal X}}+\epsilon(\bar{\mathcal R}+\kappa\bar{\mathcal E})
=q^*\!\left(K_{\bar{\mathcal V}}+\epsilon\bar{\mathcal W}+
\frac{1+\epsilon\kappa}{2}\bar{\mathcal C}\right),
\]
and then concludes: “The quotient pair is slc and its own stable pair.” The same unsupported deduction occurs in the section **“Why an actual marked arc exists”**:
> “Item 5 is the displayed quotient equation extended reflexively from the smooth locus. The finite-cover slc criterion and separatedness of the labeled stable moduli problem prove the remaining assertions.”

The generic calculation is correct. The current worktree records
\[
q^*W=R,\qquad q^*C=2E,\qquad K_X=q^*(K_V+C/2),
\]
on a smooth general one-node fibre. Substitution gives the displayed coefficient, and the verifier correctly checks $2a-1=\epsilon\kappa$. But the boxed assertion is about the completed family and its central fibre, not merely the generic fibre.

### Missing hypothesis

What is needed, and is not proved, is that after restriction to the central fibre the covering involution has **no new divisorial fixed/ramification components** beyond those accounted for by the total labeled ramification (and the explicitly treated normalized conductors). Equivalently, the actual central ramification formula must have no correction beyond $q_0^*C_0/2$. The proof proves only
\[
E_0\subset\operatorname{Fix}(\iota_{\rm Co,0}),
\]
an inclusion, not exhaustion of the central divisorial fixed locus.

Regular extension of the involution, separatedness of the stable moduli problem, and reflexive extension of the generic canonical-divisor identity do not supply this hypothesis. For a finite double cover $q_0$ obtained by restricting a total-family cover, the central fixed scheme and the central ramification formula need not be the respective base changes of the generic ones. The extra ramification may be a curve lying inside the central surface, so an argument ruling out a whole vertical divisor of the three-dimensional total family does not address it.

### Why the displayed coefficient can fail

Consider the local normalized form of a double cover with the expected branch $C_0$ and one additional reduced central branch curve $F_0$, disjoint from the conductor for simplicity. Write
\[
q_0^*C_0=2E_0,\qquad q_0^*F_0=2G_0.
\]
Central Riemann–Hurwitz is
\[
K_{X_0}=q_0^*\left(K_{V_0}+\frac12C_0+\frac12F_0\right),
\]
not merely $q_0^*(K_{V_0}+C_0/2)$. Consequently
\[
\begin{aligned}
K_{X_0}+\epsilon R_0+\kappa\epsilon E_0
=q_0^*\biggl(&K_{V_0}+\epsilon W_0+
                 \frac{1+\epsilon\kappa}{2}C_0
                 +\frac12F_0\biggr).
\end{aligned}
\]
Omitting $F_0/2$ changes the pullback by $-G_0$. More generally, on each normalized double-cover component, if $F_{0,j}$ enumerates **all** additional central branch curves with $q_0^*F_{0,j}=2G_{0,j}$, then the proposed quotient boundary must include $\frac12\sum_jF_{0,j}$ (as well as any separate correction along conductors or old components). Writing $\Xi_0$ for the complete correction determined by the actual central ramification and normalization/conductor formula gives schematically
\[
K_{X_0}+\epsilon R_0+\kappa\epsilon E_0
=q_0^*\!\left(K_{V_0}+\epsilon W_0+
\frac{1+\epsilon\kappa}{2}C_0+\Xi_0\right).
\]
Neither the boxed coefficient nor the equivalent assertion $\Xi_0=0$ follows from generic reflexive extension.

This also blocks the stated slc/stable deduction. With the uncorrected quotient boundary, its pullback differs from the known upstairs log canonical divisor by the ramification correction. Thus the finite-cover criterion is not being applied to the actual ramification formula, and ampleness of the known upstairs log divisor does not establish ampleness of the uncorrected downstairs divisor. Separatedness may identify a quotient stable limit once the correct quotient boundary has been selected, but cannot prove that the uncorrected boundary is that limit.

The root-retention statement itself does not require exhaustion: the already established inclusion of $E_0$ in the central fixed locus still makes its labeled image actual branch geometry. What fails is the stronger claim that the original two coefficients give the complete central branch formula. Theorem A(5) therefore needs an independent proof that $\Xi_0=0$, or must be stated conditionally with every extra central branch/conductor correction retained. This is the first genuine gap in direction (3).

## 5. Fujino 1.10 and the total-to-central ring

The primary statement of Fujino Theorem 1.10 is: for a projective $\pi:(X,\Delta)\to S$ from an slc pair and a Cartier $D$, if $D-(K_X+\Delta)$ is nef and log big over $S$, then $R^i\pi_*\mathcal O_X(D)=0$ for $i>0$. For a smooth pair, “log big” checks bigness on its slc strata; with zero boundary this poses no extra central-conductor hypothesis.

The source of relative nefness must be stated precisely: it is **not generic ampleness alone**. Choose a positive integer $r$ for which $r\kappa$ is integral, and on the actual punctured degeneration put
\[
\mathcal M^*=\mathcal O(rB_\kappa^*),\qquad
S^*=r(\mathcal R^*+\kappa\mathcal E^*)\in|\mathcal M^*|.
\]
Generic ampleness makes this $\mathcal M^*$ relatively nef and big on the punctured fibres, and $S^*$ has no vertical components. AE23 Definitions 3.10–3.12, applied to this actual input, return a relatively nef extension $\mathcal M$ on the smooth Kulikov total space and an adapted section $S$ extending $S^*$ whose central restriction contains no singular stratum. Thus $\mathcal L=\mathcal M=\mathcal O(r\mathcal B)$ is Cartier, where $\mathcal B$ is the actual extension $S/r$. This divisor-model output, rather than the generic Nakai calculation, supplies relative nefness on curves in the central fibre.

Now take $(\mathcal X,0)$ in Fujino’s theorem. Since $K_{\mathcal X}\sim0$, the divisor $m\mathcal L-K_{\mathcal X}$ is the positive multiple $mr\mathcal B$ of the nef extension and is relatively nef for every $m>0$. It is log big over the local base because $\mathcal M^*$ is big on the general fibre and the zero-boundary smooth pair has no additional lower-dimensional slc stratum to check. These are precisely Fujino’s hypotheses. No Enriques action or numerical triviality of a central canonical divisor is used. The adapted model earlier in the proof must therefore be understood as this divisor model for $B_\kappa$, not merely as one for the original polarization $H$.

Multiplication by $t$ gives
\[
0\to\mathcal L^{\otimes m}\xrightarrow{t}\mathcal L^{\otimes m}
\to L^{\otimes m}\to0,
\]
because $\mathcal O(-\mathcal X_0)=(t)$ is principal. Total higher vanishing therefore gives central higher vanishing and surjectivity of every positive-degree restriction map. Degree zero is identified separately from connectedness and the unit sections. Hence the graded tensor-product formula is valid in every degree. Relative Proj commutes with base change and is unchanged by passage to a Veronese. This establishes the claimed central section-ring comparison.

## 6. Effect of ramified degree $m$

The flat-label and adapted-line-bundle arguments do not divide by $m$, assume $m=1$, or infer primitivity after base change. Effectivity, genus, normal degree, noncontraction, and the section-ring argument are therefore independent of the separately tracked change $\lambda\mapsto m\lambda$ and of the $m$-fold double-curve/component counts. The **generic** quotient coefficient is likewise unchanged. By contrast, the central absence-of-new-ramification hypothesis in Theorem A(5) must also be proved after each such base change; ramified base change cannot be invoked to eliminate the missing central correction.

## 7. Computational verification

I reran `verify_cusp245.py`. Its output reproduces `verify_cusp245.out` byte-for-byte. The checks of $\lambda$, $\ell$, rank, both numerical positivity identities, and $2a-1=\epsilon\kappa$ pass. My rerun is saved as `verify_cusp245.rerun.out`.

## Checked conclusion

Before the gap, I checked generic ampleness; SNC/klt and the stable input; fixed dimension, coefficients, and volume; ABI(P) multiple labels, properness, representability over the relevant bases, and marked base change; both involution extensions; effectivity and fixed-locus **inclusion**; arithmetic genus without irreducibility; the adapted normal degree and marking; and noncontraction of the root cycle as a whole. The generic quotient coefficient and verifier identity are correct, but their extension to the central quotient is unproved for the reason in Section 4.

Independently of the quotient gap, the section-ring conclusion survives: I checked the application of AE23 to the actual $\mathcal M^*=\mathcal O(rB_\kappa^*)$ extension, all hypotheses of Fujino 1.10, the $t$-restriction sequence, degree zero, Proj and Veronese, and independence of these arguments from ramified degree $m$. Earlier period-selection and Kulikov-existence assertions remain outside this verdict. The bounded item (4) and section-ring conclusions are not being rejected here; the unsupported unconditional quotient claim in item (5) is the reported first gap in this direction.
