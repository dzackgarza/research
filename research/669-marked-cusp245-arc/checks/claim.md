# A root-retaining marked degeneration at cusp 245

**Historical claim; not an accepted marked degeneration theorem.** The original Theorem A is retained below as the object reviewed. Its specified initial monodromy/contact order is not proved ([corrected period review](5-period-review-corrected.md)); dominance does not supply the claimed generic family lift ([lifting gap](7-lifting-gap.md)); the unconditional central quotient formula omits possible new ramification; and stable-image purity/genus zero does not follow from the given marking or flatness argument ([central quotient and stable-image gap](9-stable-quotient-gap.md), especially §3). The current disposition is the retraction recorded in [the ledger](../ledger.md). No fixed-N, unconditional stable-quotient, or stable-image purity/genus conclusion below is current acceptance.

## Result

Fix a rational number $0<\kappa<1$ and a sufficiently small rational $\epsilon>0$.
The notation $R,E,H$ below is the standard one on a generic resolved one-node
Coble cover: $R$ is the strict del Pezzo ramification divisor, $E$ the fixed
exceptional root, and
$$R^2=14,\quad R\cdot E=2,\quad E^2=-2,\quad R+E=2H,\quad H^2=4,\quad H\cdot E=0.$$
On the Coble quotient their images are denoted by $W,C$.

**Theorem A.** After a finite base change there is a genuine direct degeneration
$(\mathcal X^*,\mathcal R^*,\mathcal E^*,\iota_{\rm Co},\iota_{\rm dP},H)$
of resolved one-node Coble K3 covers over a punctured disk, with the following
properties.

1. Its integral monodromy is $T=\exp N$, where
   $$Nx=(x\cdot\lambda)\delta-(x\cdot\delta)\lambda,$$
   $\delta$ is the marked primitive isotropic vector of the cusp, and
   $$\lambda=\alpha_1+\alpha_3+2(\alpha_4+\cdots+\alpha_{16})
              +\alpha_{17}+\alpha_{19}.$$
   In particular $\lambda^2=\delta^2=\lambda\cdot\delta=0$, $N^2=0$, and the
   root coordinates are
   $$\ell=(0,1,0^7,0,0^7,1,0),\qquad
          \ell_i=(\lambda,\alpha_i).$$
   The primitive isotropic plane used for this limit is the prescribed
   cusp-245 plane, and $\lambda$ is primitive since
   $(\lambda,\alpha_2)=1$.
2. The transported marked class $\alpha_{10}$ satisfies
   $N\alpha_{10}=0$ and $I_{\rm Co}\alpha_{10}=\alpha_{10}$. The relative cycle
   $\mathcal E^*$ is not a root assigned after the fact: on every punctured
   fibre it is the actual fixed $(-2)$-curve of the regular covering
   involution, with the standard polarization and del Pezzo data.
3. There is a smooth-total-space Kulikov divisor model of this degeneration.
   More precisely, keep track of the degree $m$ of every subsequent ramified
   reparametrization: on it the invariant is $m\lambda$, and the central fibre
   has $m$ double curves and $m+1$ components in a Type II chain. Its adapted
   polarizing divisor contains no singular central-fibre strata. The initial
   branch has $m=1$; no primitivity claim is made after a nontrivial base
   change.
4. The labeled two-boundary stable completion at weights
   $(\epsilon,\kappa\epsilon)$ has regular extensions of
   $\iota_{\rm Co}$ and $\iota_{\rm dP}$. Its central pair is semi-log
   canonical, with ample log canonical divisor, compatible with base change.
   The labeled central cycle $E_0$ is effective, is the specialization of the
   generic fixed root, and is contained in the fixed locus of the regular
   central $\iota_{\rm Co}$. It is not contracted. Its marked transported
   class is $\alpha_{10}$, and on the adapted model its normal degree is $-2$.
   Precisely, this is a marked effective genus-zero root cycle; inspection of
   its components is separated below from the existence theorem. No
   irreducibility assertion at an arbitrary degenerate stratum is hidden in
   the word "root".
5. If $q:\bar{\mathcal X}\to\bar{\mathcal V}$ is the stable Coble quotient,
   with labeled images $W,C$, then on normalization (and in codimension one on
   the slc models)
   $$\boxed{K_{\bar{\mathcal X}}+\epsilon(\bar{\mathcal R}
                  +\kappa\bar{\mathcal E})
   =q^*\!\left(K_{\bar{\mathcal V}}+\epsilon\bar{\mathcal W}
                  +\frac{1+\epsilon\kappa}{2}\bar{\mathcal C}\right).}$$
   The quotient pair is slc and its own stable pair. The root is retained as
   actual branch geometry.

Theorem A is deliberately not the original $\kappa=1$ stable-functor
completion. At $\kappa=1$ the generic root has degree zero and a new stable
completion is required; no identification of central models is made. Nor does
Theorem A assert regularity of the original Enriques involution on this model,
an effective $C_9,C_{10},C_{11}$ dictionary, the retained $\widetilde D_{16}$
stable component, the original Type II/III exhaustion theorem, or the
resolved/contracted moduli comparison.

## The elementary stability calculation

On a smooth K3 surface every effective irreducible curve of positive square is
big and nef: it has positive intersection with itself and nonnegative
intersection with every other integral curve. Apply this to $R$; also
$R+E=2H$ is big and nef. For $0<\kappa<1$ write
$$B_\kappa=R+\kappa E=(1-\kappa)R+\kappa(R+E).$$
The second expression is a convex combination of big nef divisors, hence is
big and nef. The generic one-node polarization has no null curve besides $E$.
Consequently
$$B_\kappa\cdot C>0\quad(C\ne E),\qquad
  B_\kappa\cdot E=2(1-\kappa)>0.$$
Thus $B_\kappa$ is ample. The relevant numerical identities are
$$B_\kappa^2=14+4\kappa-2\kappa^2,\qquad
  B_\kappa\cdot E=2(1-\kappa).$$
For small $\epsilon$, the pair $(X,\epsilon R+\kappa\epsilon E)$ has simple
normal crossings boundary and ample log canonical divisor, so it is already a
stable pair with two labeled divisors. Moreover the root is not null:
$2H$ loses this positivity only at $\kappa=1$.

The quotient equation is a direct finite-cover calculation. If $q:X\to V$,
$q^*W=R$, $q^*C=2E$, and $K_X=q^*(K_V+C/2)$, then
$$K_X+\epsilon B_\kappa
 =q^*\Bigl(K_V+\epsilon W+\frac{1+\epsilon\kappa}{2}C\Bigr).$$
For $\kappa=1$ this is precisely the usual formula with coefficient
$(1+\epsilon)/2$ on $C$. Finite pullback of an ample divisor is ample, so the
quotient stable-pair assertion follows as well.

## Why an actual marked arc exists

This is the only period-theoretic input in the proof. It does not use an
unspecified regular Enriques model as a substitute for the Coble family.

The cusp roots have square $-2$, with chain
$\alpha_2-\alpha_3-\cdots-\alpha_{18}$ and leaves $\alpha_1$ at $\alpha_4$,
$\alpha_{19}$ at $\alpha_{16}$. Direct substitution gives the displayed
$\ell$, $\lambda^2=0$, and $(\lambda,\alpha_2)=1$. The prescribed Type II
plane is integral and isotropic and lies in the direct anti-invariant local
system. Both $\delta$ and $\lambda$ are orthogonal to $\alpha_{10}$, hence
$N\alpha_{10}=0$. The displayed formula yields $N^2=0$ and $N\ne0$.

The covering involution is central on this local system, so $N$ commutes with
its prescribed labeled action. The marked Type II reduction is the even
unimodular $D_{16}^{+}$ lattice, exactly the period datum of the cusp labeled
245 in the AEGS table.

The actual arc is obtained by algebraic curve selection, not by postulating a
regular end or simultaneously resolving a transcendental nilpotent orbit. The
normalized contracted-pair closure has a proper, surjective extension to the
Baily--Borel compactification (@prop:ksba-period-extension-normalized-closure).
Choose a point $p$ of that closure over the open 245 Type II boundary curve.
The open Type II cone fixes the monodromy plane; the local toric description
of the Type II extension identifies the logarithm of monodromy on a branch
transverse to the discriminant with the displayed $N$, up to the harmless
monodromy sign determined by orientation and to a finite base change.

There is a dense algebraic open $U$ in this closure consisting of the actual
contracted pairs of the classical non-unigonal Horikawa construction. Through
$p$ choose an integral curve whose generic point lies in $U$ (hyperplane
sections in a projective embedding provide one) and normalize it. The open
finite-type parameter family of one-node $\tau$-invariant $(4,4)$ sections
dominates $U$: vanishing at a prescribed $\tau$-fixed point, with an ordinary
node there and no other singularity. Therefore, after a finite extension of
the function field of the chosen local branch, the actual K3 cover, both
regular involutions, exceptional root, resolution, and polarization lift to
points of this parameter family and spread out over the punctured curve.
This is the same construction used to produce actual Type II Coble stable
pairs in @prop:coble-type-ii-root-does-not-determine-pair; here it is applied
at the prescribed 245 boundary point, not to an arbitrary Enriques cusp.
The transported branch is the chosen local Heegner branch, so the marked
$\alpha_{10}$ is retained by the spread-out family.

AE23, Definition-Theorem 3.12 then gives a divisor model, possibly after a
finite base change and simultaneous resolution: its total space is smooth and
K-trivial, its central fibre reduced SNC, and its adapted divisor avoids
singular strata. If the final reparametrization is $t=s^m$, its monodromy
invariant is $m\lambda$. AE23, Theorem 3.13 states that Type II imprimitivity
is the number of double curves. The resulting central chain therefore has $m$
double curves and $m+1$ components. In particular the initial unramified
branch has invariant $\lambda$ and, by $(\lambda,\alpha_2)=1$, imprimitivity
one; no unproved assertion that all later constructions preserve that
imprimitivity is being used. AE23, Proposition 3.3 identifies the rational end
components and the elliptic double curves. Stable marked-pair properness gives
the algebraic local model for the same punctured family and its two labeled
divisors, with the two actions extended by separatedness.

For the proper completion, Ascher--Bejleri--Inchiostro--Patakfalvi, *Wall
crossing for moduli of stable log pairs*, arXiv:2108.07402v2, Definitions
2.11--2.12 and Theorem 2.13 (quoting Kollár's Definition-Theorem 4.45, 4.70.3,
and Theorems 4.1, 4.8) supplies exactly the labeled multiple-divisor stable
functor used here, with proper valuative completion and base change. Applying
it to $\epsilon R+\kappa\epsilon E$ gives item 4. The two involutions extend
by comparing a stable limit with its pullback under each involution and using
separatedness, as in the involution step in the proof of AEGS, Theorem 5.9.
Effectivity of $E_0$ is part of the labeled divisor data, and the closed
inclusion $E\subset\operatorname{Fix}(\iota_{\rm Co})$ specializes to the
central fixed locus. The cohomological identification with $\alpha_{10}$ and
the normal degree $-2$ are fixed by the marked specialization and constancy
in the flat family.

Item 5 is the displayed quotient equation extended reflexively from the
smooth locus. The finite-cover slc criterion and separatedness of the labeled
stable moduli problem prove the remaining assertions.

## Central section-ring comparison and retention of the root

The same total-space vanishing argument used for regular half-divisor models
applies, without any Enriques-involution assumption, to the smooth Kulikov
total space $\mathcal X\to\operatorname{Spec}A$. Let $B=B_\kappa$ and let
$\mathcal L=\mathcal O_{\mathcal X}(r\mathcal B)$ for a positive Cartier
multiple $r$. Since $K_{\mathcal X}$ is numerically trivial and $B$ is
relatively big and nef, $m\mathcal L-K_{\mathcal X}$ is relatively nef and log
big over $A$. Fujino, *Fundamental theorems for semi log canonical pairs*,
Theorem 1.10, gives higher vanishing on the total space. Restricting
$\mathcal L^{\otimes m}$ to the central fibre and using its long exact
sequence gives central higher vanishing and the graded isomorphism
$$\Bigl(\bigoplus_{m\ge0}H^0(\mathcal X,\mathcal L^{\otimes m})\Bigr)
  \otimes_A A/(t)\;\simeq\;
  \bigoplus_{m\ge0}H^0(X_0,L^{\otimes m}).$$
Taking a Veronese does not change relative Proj, and relative Proj commutes
with base change. Thus the weighted stable model and its central fibre are
computed by the same central ring, not inferred from a generic section-ring
formula.

The central root has positive degree $2(1-\kappa)$ against $B$. Therefore the
morphism to this ring's Proj does not contract it. On the adapted model the
limit contains no singular strata of $X_0$. A degrees-and-genera
specialization of the generic smooth rational root gives an effective marked
genus-zero root cycle; its marked class and its fixed-locus inclusion are
retained on the regular weighted stable model. The theorem does not silently
replace this by a hypothetical middle vertex of a visible Dynkin diagram.

## Source and hypothesis audit

* AE23, Definition-Theorem 3.12: divisor models and their canonical stable
  models; no recognizable global moduli assertion is needed here.
* AE23, Theorem 3.13 and Proposition 3.3: Type II monodromy, imprimitivity,
  two rational end components, and the elliptic double curves.
* AE23, Sections 4C--4D, 7A, 7D: the actual Type II marked-period families
  and period covering.
* AEGS, proof of Theorem 5.9: uniqueness of KSBA stable limits extends the
  involution on the general fibre to the stable family. AEGS Remark 4.11 is
  not used as a regular direct Coble action.
* Ascher--Bejleri--Inchiostro--Patakfalvi, arXiv:2108.07402v2, Definition
  2.11--2.12 and Theorem 2.13: proper labeled multiple-divisor stable moduli.
* Kollár--Mori, Proposition 5.20: finite-cover criterion for log terminal and
  log canonical singularities, with the reduced normalization/conductor taken
  into account in the slc case.
* The direct $(4,4)$ local model is used only for the meaning of the actual
  fixed root and quotient branch. It is not used as an exhaustion or coverage
  theorem.

What remains outside this result is exactly the original, separate
$\kappa=1$ stable-functor problem and all global Type II/III, triangulation,
stable-component, gluing and resolved--contracted comparison clauses. Nothing
above is a solution of those clauses.

## The precise base-change qualification

The primitive vector $\lambda$ is used to select the initial branch. If no
further ramified reparametrization is required, item 3 immediately specializes
to the two-end, one-double-curve conclusion. Otherwise the proof keeps the
integer $m$ explicitly: component count must never be inferred from the
original $\ell$ after setting $t=s^m$. The effectiveness, fixed-locus and
quotient assertions are independent of $m$.
