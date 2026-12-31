# Source route at cusp 245: an algebraic order-one period branch, and the remaining family gap

## Status and scope

This report proves the contact-order and generic-period-open part of the cusp-245 arc problem on the **arithmetic Coble local system** associated with the actual degree-two monodromy group. It uses only the normalized arithmetic/stable-pair closure documented at the assigned revision. The branch is an integral algebraic curve with prescribed nonzero tangent, not an assertion that a random hyperplane section is transverse.

The conclusion is deliberately divided into two statements:

* **Proved below.** A suitable very general analytic point $p$ of the prescribed Type II stratum has an integral algebraic local branch through $p$, with contact order one with the Type II discriminant and generic point in any preassigned nonempty Zariski-open subspace $V$ of the actual direct period locus. The oriented logarithm of the arithmetic Coble local system on the quotient stack, restricted to this branch, is the displayed $N$ (after choosing its orientation), not $kN$ for an unknown $k>1$.
* **Not proved.** This is not a lift of the punctured branch to a one-node Horikawa family or to the genuine algebraic marked Coble stack. It therefore does not feed an actual K3 family into AE23, does not repair the generic-fibre gap, and proves no modified central model, ramification theorem, stable contraction, exhaustion theorem, or other clause of full research #669.

All repository statements are read at revision `637d550c782a2c629b52314caff7c80e104f3efa`. The current public issue body was also read from the GitHub API on 2026-12-02. Primary external versions read are AE23 (`2101.12186v3`), AET23 (`1903.09742v3`), AEGS (the local `AEGS23.pdf`, arXiv version used at the assigned revision), and Ascher--Bejleri--Inchiostro--Patakfalvi (`2108.07402v2`).

## Notation and the documented cusp data

Write

$$
\lambda=\alpha_1+\alpha_3+2(\alpha_4+\cdots+\alpha_{16})
      +\alpha_{17}+\alpha_{19},
$$

and

$$
Nx=(x,\lambda)\delta-(x,\delta)\lambda .
$$

The assigned source `prop:cusp2-root-wall-stable-type` computes

$$
\delta^2=\lambda^2=(\delta,\lambda)=0,\qquad
\ell_i=(\lambda,\alpha_i),\qquad
\ell=(0,1,0^7,0,0^7,1,0).
$$

In particular $\ell_2=(\lambda,\alpha_2)=1$. If $\lambda=k\mu$ in the integral cusp quotient, then $1=k(\mu,\alpha_2)$, so $k=1$: $\lambda$ is primitive. The assigned `prop:cusp2-245-typeii-model` repeats why this primitivity, via AE23 Theorem 3.13, corresponds to one double curve for a Kulikov model *if such a model is supplied*. That last conditional is not used to produce a model here.

The same source identifies the zero diagram as $\widetilde D_{16}$ and the associated Enriques one-cusp as $245$. More importantly for this report, `thm:coble-pair-semifan(3)` says that the restricted Coble collection is a fan at cusp $2$ and that its displayed chamber has exactly one ideal extreme ray, with no Type II contraction from an infinite effective irrelevant parabolic group. `cor:coble-polarized-semitoroidal-closures` identifies the normalized numerical degree-two Coble stable-pair closure with this restricted semitoroidal compactification. These are the chart and normalization inputs used below, not a fan-label substitute for a geometric degeneration.

`prop:coble-polarized-actual-period-loci` states both needed qualifications about the interior:

1. the normalized closure contains the full arithmetic interior, and also contains the actual direct period spaces as dense open loci;
2. extra arithmetic interior points need not all be actual smooth Coble objects.

Thus one may prescribe a nonempty Zariski-open $V$ consisting of actual direct periods, but one may not turn the whole arithmetic interior into an actual family by definition.

## The integral monodromy operator belongs to the actual restricted group

There is a small but necessary group-membership check before a transverse normal loop can be assigned $N$. I record it explicitly because passing from an ambient Enriques chart to a restricted Coble group can otherwise silently change a normal generator by an index.

Use the unscaled model from `thm:plane-transitivity-tco`: $T_{\mathrm{Co}}=B(2)$, where $B=U_1\perp U_2\perp\langle-1\rangle^7$ is unimodular. Let $\beta$ be the form on $B$, so the form on $T_{\mathrm{Co}}$ is $2\beta$. With $\delta,\lambda$ transported to the direct lattice as in the cusp datum, $N$ is integral because all its coefficients and output vectors are integral. Moreover,

$$
N^2x=(Nx,\lambda)\delta-(Nx,\delta)\lambda=0.
$$

Indeed $Nx\in\mathbb Z\delta+\mathbb Z\lambda$, and both $\delta$ and $\lambda$ are isotropic and mutually orthogonal. Also

$$
(Nx,y)+(x,Ny)=0,\qquad (Nx,Ny)=0,
$$

so $\exp(sN)=1+sN$ is an isometry for every real $s$. The continuous path $s\mapsto\exp(sN)$ from $1$ to $\exp N$ shows that $\exp N$ preserves the period component.

It remains to compute its discriminant action. On the underlying abelian group $B$,

$$
Nx=2\bigl(\beta(x,\lambda)\delta-\beta(x,\delta)\lambda\bigr)
       \in 2B.
$$

Since $T_{\mathrm{Co}}^\vee=\tfrac12B$ and $A_{T_{\mathrm{Co}}}=T_{\mathrm{Co}}^\vee/T_{\mathrm{Co}}\cong B/2B$, this says precisely that $\exp N$ acts trivially on the discriminant group. Consequently

$$
\exp N\in\widetilde O^+(T_{\mathrm{Co}})
       \subseteq R_{\mathrm{gent}}\cap O^+(T_{\mathrm{Co}})
       =\Gamma_{\mathrm{Co},2},
$$

using the standard inclusion of the discriminant-kernel positive group in $R_{\mathrm{gent}}$ and the actual monodromy identification `thm:gamma-co-is-the-stack-monodromy`.

Primitivity of $\lambda$ excludes a smaller integral normal generator in this one-parameter unipotent direction. An integral operator $\exp(aN)$ with $0<a<1$ would give the integral logarithm $aN$, contrary to primitivity of the monodromy invariant in $\delta^\perp/\delta$. Integrality of $\exp N$ itself excludes a larger positive integer as the minimal generator once the Type II disk coordinate is normalized by the central unipotent group. Thus the arithmetic normal generator is $\exp N$, up to the orientation sign, not $\exp(kN)$ with $k>1$.

This argument proves group membership and normalization only. It does not assert that an actual geometric family with this monodromy has already been constructed.

As a hand-check, take $B=U_1\perp U_2$, $\delta=e_1$ and $\lambda=e_2$. Then $N(f_1)=-2e_2$, $N(f_2)=2e_1$, and $N$ kills $e_1,e_2$. Hence $N^2=0$, while $\exp(N)(f_1/2)=f_1/2-e_2$ and $\exp(N)(f_2/2)=f_2/2+e_1$, so its discriminant action is trivial. The exact matrix and isometry check is in `check_source_route.py`, with output `check_source_route.out`. An initial one-hyperbolic-plane test using the nonorthogonal pair $e,f$ was rejected: it cannot model the totally isotropic span required here.

## What AE23 actually supplies

The following numbered statements were read at their exact hypotheses in AE23 v3.

* **Theorem 3.13.** For a Kulikov model, $N=\log T$ is integral and has the form $Nx=(x,\lambda)\delta-(x,\delta)\lambda$, with $\delta$ primitive isotropic and $\lambda^2$ equal to the number of triple points. In Type II, $\lambda^2=0$ and the imprimitivity of $\lambda$ is the number of double curves. This is a statement after a Kulikov model has been given.
* **Proposition 4.13 and Definition 4.14.** In Type II the unipotent quotient embeds in a punctured holomorphic disk bundle, and the enlargement fills the disk bundle. Proposition 4.13 explicitly describes the central $\mathbb Z$ used to pass from the upper-half-plane bundle to the punctured disk bundle.
* **Theorem 4.16.** For a mixed marked family of admissible surfaces over a smooth base with smooth discriminant divisor, the period map extends to the enlargement, sending the discriminant to the boundary and restricting there to the period map of the marked Kulikov family. Its proof invokes the nilpotent orbit theorem. The hypotheses include a *family*, not merely an arithmetic coarse point.
* **Construction 5.10.** The Type II compactification is obtained from the closure in this disk bundle, followed by the residual quotient. Theorems 5.4--5.6 concern the Baily--Borel quotient and identify the limiting one-cusp and elliptic modulus. They do not themselves assign monodromy to an arbitrary hyperplane branch.
* **Proposition 8.1.** In a quasipolarized $\lambda$-family, a transverse arc has monodromy invariant $\lambda$, and an arc of intersection multiplicity $k$ with the discriminant has monodromy invariant $k\lambda$. This is the clean direct confirmation that contact order is the missing numerical condition. It is not, by itself, an algebraic branch existence theorem on the Coble closure, nor a Horikawa-family lift.

AET23 Proposition 2.29 independently says that an order-$N$ ramified base change multiplies the monodromy invariant by $N$. It supplies no initial order-one arc.

The local disk picture also gives the monodromy computation without pretending that Proposition 8.1 applies to our coarse branch. Let $Q$ be the Type II disk coordinate. If an analytic branch $\gamma(t)$ satisfies $Q\circ\gamma(t)=ct(1+O(t))$ with $c\ne0$, then $Q\circ\gamma$ has winding number $+1$ about $0$ as $t$ traverses a small positively oriented circle. A loop of unit winding lifts in the upper-half-plane model to translation by $+1$ in the central-$\mathbb Z$ coordinate. The corresponding unipotent transformation is the Type II normal Picard--Lefschetz operator of AE23 Theorem 3.13, namely $\exp N$ with the sign fixed by orientation. If $Q\circ\gamma(t)=ct^k(1+O(t))$, its winding number is $k$, yielding $\exp(kN)$. Any other local boundary equation $q$ differs from $Q$ by multiplication by a unit in the punctured analytic chart, so the same winding argument applies to contact order measured by any reduced local equation of the discriminant.

At the point chosen below the residual quotient is a local analytic isomorphism of underlying coarse spaces, so it introduces no difference between contact order on $Y$ and winding number of the disk coordinate. Generic ineffective orbifold inertia is allowed; no trivial-stabilizer assumption is made. The normal monodromy is then computed from the quotient-stack representation, not by asserting a lift of the coarse branch to an actual family.

## Algebraic curves with prescribed transversality and generic open membership

The curve-selection repair is elementary but needs a proof, not a genericity slogan.

### Lemma (tangent-controlled algebraic branch)

Let $Y$ be an integral complex variety of dimension $n\ge2$, let $p\in Y$ be a regular point, and let $D$ be a reduced effective divisor which is principal near $p$, with reduced local equation $q$. Let $V\subseteq Y$ be a nonempty Zariski-open subset. Then there is an integral algebraic curve $C\subseteq Y$ through $p$ such that:

1. $C$ is regular at $p$;
2. $q|_C$ has order exactly $1$ in $\mathcal O_{C,p}$;
3. the generic point of $C$ belongs to $V$.

**Proof.** Put $W=Y\setminus V$, a proper Zariski-closed subset. The tangent cone $C_pW$ has dimension at most $\dim W<n$, while $T_pD$ is a hyperplane in $T_pY$. Choose a line

$$
L\subset T_pY,\qquad L\nsubseteq T_pD,\qquad L\nsubseteq C_pW.
$$

Such a line exists over $\mathbb C$: the two forbidden projective subsets are proper.

Choose an affine neighborhood of $p$ and regular functions $f_1,\ldots,f_{n-1}$ vanishing at $p$ whose differentials at $p$ form a basis of the annihilator $L^\perp\subset T_p^*Y$. This is possible because $\mathfrak m_p\to\mathfrak m_p/\mathfrak m_p^2$ is surjective. Let $Z$ be their common zero scheme in that neighborhood. Independence of the differentials and the Jacobian criterion make $Z$ regular of dimension one at $p$, with $T_pZ=L$. Let $C$ be the global irreducible component of the closure of $Z$ whose germ contains this smooth local branch; only one component passes through this regular germ, so $C$ is integral and regular at $p$.

For the contact order, write $q|_C=u t^r$ in $\mathcal O_{C,p}\cong\mathbb C\{t\}$ with $u$ a unit. If $r>1$, then $d(q|_C)$ vanishes at $p$, contradicting $dq(L)\ne0$. Hence $r=1$ and $C$ is not contained in $D$; equivalently $q|_C$ is a local parameter.

It remains to prove that $C$ is not contained in $W$. By the choice of $L$ outside the tangent cone of $W$, there are $f$ in the ideal of $W$ near $p$ and an integer $s\ge0$ such that the initial form $\operatorname{in}_s(f)$ is nonzero on $L$. If $C$ were contained in $W$, then $f|_C=0$. But on the regular curve $C$ with tangent $L$, the expansion of $f$ would start with

$$
f|_C=\operatorname{in}_s(f)(L)t^s+O(t^{s+1}),
$$

whose leading coefficient is nonzero. This contradiction proves $C\nsubseteq W$. Since $C$ is irreducible, $C\cap W$ is a proper closed subset of $C$, and the generic point of $C$ lies in $V$. $\square$

The normalized algebraic local branch is simply the DVR of this regular local ring $\mathcal O_{C,p}$. Normalization elsewhere on a projective closure cannot alter its order of contact. This is stronger than selecting arbitrary hyperplane sections: the functions are chosen after a tangent line outside both $T_pD$ and the tangent cone of the forbidden closed complement has been fixed.

For a concrete example, take $Y=\mathbb A^2$, $D=\{x=0\}$ and $V=\mathbb A^2\setminus W$ with $W=\{y=x^2\}$, at $p=0$. The tangent cone of $W$ is $\{y=0\}$. The line $L=\{y=x\}$ is outside that cone and outside $T_0D$. The curve $C=\{y=x\}$ has $x|_C=t$ of order one and $(y-x^2)|_C=t-t^2\ne0$. By contrast the naive curve $\{y=x^2\}$ has contact order two and lies in the forbidden complement. These substitutions are also asserted by the small script and output named above; they illustrate the mechanism rather than proving existence.

## Application to the prescribed Type II stratum

Let $Y$ be the normalized numerical degree-two Coble closure and let $D_{245}$ be the Type II boundary component in the cusp-two restricted toroidal chart attached to the prescribed null vector $\lambda$. Its existence and chart are supplied by `thm:coble-pair-semifan(3)` and the normalized-closure identification above. The refinement morphism `cor:toroidal-to-baily-borel` sends it onto the Baily--Borel $245$ Type II curve.

Choose $p\in D_{245}$ satisfying all of the following open generic conditions:

1. the Baily--Borel image of $p$ lies in the open $245$ curve, not at a zero-cusp;
2. $p$ lies in the relative interior of the Type II stratum and in the regular locus of $Y$;
3. the residual quotient in the Type II arithmetic chart is a local analytic isomorphism of underlying coarse spaces near $p$ (ineffective orbifold inertia being allowed).

A normal variety is regular in codimension one, so its regular locus meets the generic part of every boundary divisor. The first two conditions remove proper Zariski-closed subsets of $D_{245}$. For the third, consider only residual elements acting nontrivially on the relevant connected chart, leaving ineffective inertia alone. Each has a proper analytic fixed locus there, and the countably many such loci cannot exhaust the stratum, by Baire. A very general analytic point $p$ avoiding them, while staying in the two open loci above, therefore exists; at such a point the underlying coarse quotient map is a local analytic isomorphism. No algebraic genericity of the residual fixed-locus complement is needed or claimed. Let $q$ be a reduced local equation of $D_{245}$ at $p$.

Apply the lemma to the preassigned nonempty Zariski-open $V$ in the actual direct period locus. The resulting integral $C$ has a smooth algebraic branch at $p$, generic point in $V$, and $\operatorname{ord}_p(q|_C)=1$.

Near $p$, use the arithmetic local system on the quotient stack $[D(T_{\mathrm{Co}})^+/\Gamma_{\mathrm{Co},2}]$ descended from $D(T_{\mathrm{Co}})^+\times T_{\mathrm{Co}}$. The nonfree action is no longer hidden: this is an orbifold local system, not an assertion that the representation descends to an ordinary sheaf on every coarse chart. On the punctured analytic branch near $p$, the local coarse chart gives the winding computation, while its integral monodromy is defined by the induced quotient-stack representation. By `thm:coble-vhs-marking-cover`, the universal actual anti-invariant VHS is the pullback of this arithmetic system along the genuine cover-stack period morphism. This is the precise sense in which the computation is for the marked Coble local system and not for an unrelated abstract lattice.

In the Type II enlargement of AE23 Proposition 4.13 and Definition 4.14, restricted to the direct arithmetic subdomain, $q$ again has vanishing order one on $C$. The winding computation above and the group-membership check therefore give

$$
\log T_C=N
$$

for the orientation induced by the central disk coordinate. Reversing the loop changes $N$ to $-N$, and choosing the allowed oriented sign gives the displayed $N$. There is no discarded normal-loop index left to repair by base change. A subsequent degree-$r$ substitution multiplies this logarithm by $r$, consistently with AET23 Proposition 2.29.

This completes the period/local-system contact-order statement in the first paragraph.

## Why the remaining full objective is still open

The proof above deliberately stops before the implication used in the retracted candidate. Let $P\to U$ be the stated finite-type one-node Horikawa parameter map. Putting the generic point of $C$ in the image open $V$ does **not** exhibit a point of $P_{\eta}$ over $\eta=\operatorname{Spec}\mathbb C(C)$. If $C$ maps to $U$ and the image contains $V$, one still needs either an open image statement for $P$ or a section after base change of the fibre over this particular generic point. Dominance and finite type alone do not give it, and an empty generic fibre remains empty over every finite field extension.

Consequently:

* AE23 Definitions 3.10--3.12 and Theorem 3.13 cannot yet be applied to a supplied K3 degeneration from this report. Their starting input is an actual family; simultaneous resolution and a further base change do not create that input.
* ABI(P) Definitions 2.11--2.12 concern $n$-marked families with flat connected $S_2$ fibres, $Q$-Cartier relative log canonical divisors and stable fibres; Theorem 2.13 gives a proper DM stack for fixed dimension, volume and coefficients over seminormal bases. That proves proper completion only after an actual stable generic family exists. It says nothing about contact order and does not produce $P_\eta$.
* AEGS Theorem 4.6 constructs an Enriques involution on a general divisor model, and Proposition 4.8 computes the half-divisor model's slc, positivity and Type II fixed-locus behavior. Remark 4.11 explicitly limits regularity to generic degenerations and otherwise gives only a birational involution/dlt framework. None of these statements supplies the prescribed regular direct Coble action $w_{\alpha_{10}}\iota_{\mathrm{En}}$ or its markings.
* Stacks 0B91 (perfect direct image and arbitrary base change for proper finite-presentation $f$ with a perfect flat complex or an $S$-flat finitely presented sheaf) and 0E25 (scheme pushout and its ring-sheaf fibre product) concern later section/gluing arguments. They do not provide the missing generic-fibre point or central fixed locus.

Thus none of the independently retracted candidate's three gaps is being denied: the present argument repairs only the contact-order selection at the arithmetic/local-system level. It does not repair generic-fibre lifting, and it says nothing against the possible appearance of extra central ramification $F_0$ with $q_0^*F_0=2G_0$. Full research #669 remains open.

## Source/verification inventory

* Current #669 body: GitHub API `repos/dzackgarza/research/issues/669`, read directly (six current required geometric clauses, including Type II/III realization/exhaustion).
* Assigned worktree: the four open work files and ledgers under `research/669-marked-cusp245-arc`, plus `research/669-full-degeneration/problem.md` and `proof.md`.
* Assigned Coble sources actually used: `thm:coble-pair-semifan`, `cor:coble-polarized-semitoroidal-closures`, `cor:toroidal-to-baily-borel`, `prop:coble-polarized-actual-period-loci`, `thm:gamma-co-is-the-stack-monodromy`, `thm:coble-vhs-marking-cover`, `thm:plane-transitivity-tco`, `prop:cusp2-root-wall-stable-type`, `prop:cusp2-245-typeii-model`, and the BB extension `prop:ksba-period-extension-normalized-closure`.
* Primary literature actually read: AE23 v3 Theorem 3.13, Proposition 4.13, Definition 4.14, Theorem 4.16, Theorems 5.4--5.6, Construction 5.10 and Proposition 8.1; AE23 Definitions 3.1, 3.10--3.12 and Proposition 3.3; AET23 Proposition 2.29; AEGS Theorems 4.4, 4.6, Proposition 4.8, Corollary 4.9, Remark 4.11, Lemma 5.7 and Theorem 5.9; ABI(P) Definitions 2.11--2.12 and Theorem 2.13; Stacks 0B91 and 0E25.
* What is new here: the tangent-cone construction of an *algebraic* order-one branch with arbitrary prescribed dense-open membership; the explicit discriminant-kernel/positive-group membership computation for $\exp N$ on $T_{\mathrm{Co}}=B(2)$; and the separation of the resulting exact arithmetic normal monodromy from the still-unproved actual family lift. No claimed source theorem by itself gave this combination.
