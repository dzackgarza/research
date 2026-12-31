# Singular and non-normal arcs at cusp 245: exact scope and countermodels

**Direction (2), restricted to singularity, normalization, signs and ramified base change.**
**Verdict.** There is no general singularity obstruction to the *existence* of a contact-one algebraic normalized germ: a constructive smooth-point theorem gives one, with generic point in any prescribed dense open. But an arbitrary integral algebraic curve through the point need not have such a germ, even when the ambient point and the reduced discriminant are smooth. A non-normal curve also has no single branch-independent `intersection multiplicity k': each point of its normalization over the centre has its own order. I give explicit irreducible nodal examples with orders `(1,2)` and `(2,2)`. These refute any universal normalization/selection inference, not the existence assertion itself and not research #669.

The argument does **not** supply a genuine marked K3-cover family, a Kulikov model, a dlt quotient, or a stable limit. The remaining cusp-245 chart and monodromy identifications are stated separately below.

## 1. What was read, and the point of departure

I read the current public issue #669 body (updated 2026-12-02), the assigned revision `637d550c782a2c629b52314caff7c80e104f3efa`, and the uncommitted arc files requested in the task, especially:

* `research/669-marked-cusp245-arc/work/contact-order-one.md`;
* `research/669-marked-cusp245-arc/checks/5-period-review-corrected.md`;
* `research/669-full-degeneration/problem.md` and `proof.md`;
* the retracted `.ultramath/smx6h9o3i/m6/marked-cusp245.md`, solely as an adverse source.

The fixed target on the genuine marked Coble local system is the oriented logarithm

$$
N(x)=(x\cdot\lambda)\delta-(x\cdot\delta)\lambda,
$$

where

$$
\lambda=\alpha_1+\alpha_3+2(\alpha_4+\cdots+\alpha_{16})
       +\alpha_{17}+\alpha_{19}.
$$

The null/root calculation in the assigned sources gives $\lambda^2=0$, $N^2=0\ne N$, and $(\lambda,\alpha_2)=1$. Consequently $\lambda$ is primitive in the stated cusp quotient: $\lambda=kv$ and integrality of $(v,\alpha_2)$ force $k=1$ up to sign. This arithmetic does not identify the logarithm of any selected arc. Also $N\alpha_{10}=0$ for every scalar multiple of the displayed $N$, so that invariance cannot distinguish $N$ from $kN$.

The retracted argument computes the invariant for a transverse germ, then chooses an arbitrary integral hyperplane-section curve and normalizes it. The present work accepts all three recorded retraction gaps. It does not reuse the retracted proof, its claimed generic-fibre lift, or its central ramification formula.

Two distinctions are essential.

* A **single analytic or normalized local branch** includes a choice of a point $\widetilde p$ over the centre. It has one contact order.
* An **integral algebraic curve germ** can be non-normal and can have several normalization points over the same central point. The curve alone chooses none of them and has no single branch contact order.

This is additional to the previously recorded failure to prove $k=1$ for one chosen branch.

## 2. The exact normalization and ramification calculus

Let $q$ be a normal coordinate on a punctured local period chart, let the basic positively oriented $q$-loop have unipotent logarithm $N$, and let

$$\gamma:(\Delta,0)\longrightarrow (Y,p)$$

be one normalized analytic germ with $\gamma^*q\not\equiv0$. Write

$$\gamma^*q=t^k u(t),\qquad k=\operatorname{ord}_0(\gamma^*q)\ge1,
\quad u(0)\ne0.$$

After a local holomorphic change of the coordinate $t$, this is $q(\gamma(t))=t^k$. The positively oriented $t$-loop therefore pulls back to a loop of winding number $k$ about $q=0$; holomorphic change of coordinate preserves orientation. Hence

$$\log T_\gamma=kN.$$

Normalization does not change $k$: it is the valuation of $q$ in the chosen normal local ring of the branch. A further ramified substitution $t=s^r$ gives $q=t^k=s^{rk}u(s^r)$ and therefore

$$kN\longmapsto rkN.$$

In particular, if $k>1$, no further finite base change of degree $r\ge1$ yields the displayed $N$. On the monodromy-invariant vector this is $\lambda\mapsto k\lambda\mapsto rk\lambda$. Since the displayed $\lambda$ is primitive, equality with $\lambda$ also forces the coefficient to be one. Reversing the convention for the basic oriented loop changes every $N$ to $-N$ simultaneously; it supplies no additional normalization freedom.

### Non-normal curves

Suppose now that $C$ is integral but $\nu:\widetilde C\to C$ identifies distinct points $\widetilde p_1,\ldots,\widetilde p_m$ over $p$. Put

$$k_i=\operatorname{ord}_{\widetilde p_i}(\nu^*q).$$

The local punctured germs are different domains for the pulled-back local system. Their oriented logarithms are

$$k_1N,\ldots,k_mN.$$

There is no canonical sum or average giving `the logarithm of $C$ at $p$.' If one wants one such logarithm, one must specify $\widetilde p_i$.

Under the usual finite-intersection and Cohen--Macaulay hypotheses, the total local intersection length is $\sum_i k_i$. For example, this follows from the snake lemma for multiplication by $q$ on

$$0\longrightarrow\mathcal O_{C,p}\longrightarrow
 \nu_*\mathcal O_{\widetilde C,\nu^{-1}(p)}
 \longrightarrow Q\longrightarrow0,$$

because $Q$ has finite length and $\ker(q|_Q)$ and $\operatorname{coker}(q|_Q)$ have the same length. This total length is **not** a substitute for any one $k_i$ in the monodromy formula.

Thus, for a fixed integral curve in a fixed monodromy chart, an exact-$N$ normalized germ exists **if and only if at least one $k_i$ equals one**. If no $k_i$ is one, no base change $t=s^r$ can repair that curve. If several $k_i$ equal one, each corresponding normalization point supplies a possibly distinct germ and must be specified when later lifting a family.

AE23 v3, proof of Proposition 8.1, is consistent with this branch-local reading: it passes from an arc with intersection multiplicity $k$ to a **chosen** germ $(C^\nu,0)$ and a local parameter at that point, and then obtains monodromy invariant $k\lambda$. It does not make an unnormalized integral curve with several central branches have one global $k$.

## 3. First countermodel: one $N$ branch and one $2N$ branch

Work in $\mathbb A^2_{X,Y}$ and let the integral curve $C$ be

$$F(X,Y)=X^3-XY-Y^2=0,
\qquad p=(0,0),\qquad q=Y.$$

The ambient point and the reduced discriminant $\{Y=0\}$ are smooth. The map

$$\nu(t)=\bigl(X(t),Y(t)\bigr)
 =\bigl(t(t-1),\,t(t-1)^2\bigr)$$

satisfies $F(\nu(t))=0$ by direct substitution:
$X^3=t^3(t-1)^3$ and
$XY+Y^2=t^2(t-1)^3[1+(t-1)]=t^3(t-1)^3$.
It is birational: away from $X=0$,

$$t=\frac{Y}{X}+1.$$

Thus the image is integral, and the parametrization extends to the normalization $\mathbb P^1$ of its projective closure. Exactly $t=0,1$ map to $p$. Their derivatives are respectively $(-1,1)$ and $(1,0)$, so the two branches are smooth with distinct tangent lines; the plane cubic has an ordinary node at $p$.

The two contact orders are

$$
\begin{aligned}
 t=0:&\quad Y(t)=-t+2t^2-t^3, &&k_0=1,\\
 t=1,\ s=t-1:&\quad Y(1+s)=s^2+s^3, &&k_1=2.
\end{aligned}
$$

Meanwhile $F(X,0)=X^3$, so the total intersection length with $\{Y=0\}$ at $p$ is $3=1+2$.

The generic point of $C$ lies in $V=\{Y\ne0\}$. Pull back any local system on $V$ whose positive normal-loop logarithm is $N$. The two normalized central germs have logarithms $N$ and $2N$. Therefore:

1. an integral algebraic curve with generic point in the good open need not have one well-defined contact order;
2. its total intersection length $3$ is not the monodromy coefficient of either branch;
3. naming an order-one normalized branch requires naming $t=0$, not merely normalizing $C$.

This is an actual algebraic normalization model compatible with the standard normal-loop calculation. It is not asserted to be a realization inside the direct Coble moduli space.

## 4. Second countermodel: no contact-one normalized branch at all

The failure is not repaired by hoping that every integral curve has at least one branch of order one. Let coordinates on $\mathbb A^3$ be $(X,Q,Z)$, and take the integral algebraic curve $C$ parametrized birationally by

$$
X=t(t-1),\qquad Q=t^2(t-1)^2=X^2,
\qquad Z=t(t-1)(t-2).
$$

Indeed $t=Z/X+2$ away from $X=0$, so the parametrization is birational. Eliminating $t$ gives the additional equation

$$G(X,Z)=X^3-2X^2-3XZ-Z^2=0.$$

Both $Q-X^2$ and $G$ vanish on the parametrization. Conversely, away from $X=0$ these equations recover $t=Z/X+2$, while at $X=0$ they give $Q=Z=0$. Thus they describe the same integral curve (the plane cubic $G=0$, with $Q$ adjoined as $X^2$). Irreducibility over $\mathbb C$ can also be checked directly: as a quadratic in $Z$, the discriminant of $G$ is $X^2(1+4X)$, which is not a square in $\mathbb C(X)$.

Exactly $t=0,1$ map to $p=(0,0,0)$. The tangent vectors there are

$$\nu'(0)=(-1,0,2),\qquad \nu'(1)=(1,0,-1),$$

which are nonproportional. So $p$ is again an ordinary node with two smooth branches. But

$$Q=t^2(t-1)^2$$

has order two at both normalization points. Its total local intersection length is $4=2+2$.

Take the **reduced smooth** ambient discriminant $\{Q=0\}$ and $V=\{Q\ne0\}$. The generic point of $C$ is in $V$. For a normal-loop system with logarithm $N$, both normalized central germs have logarithm $2N$. No normalized branch of this integral algebraic curve has the displayed $N$; any later degree-$r$ base change gives $2rN$.

This example has a smooth ambient point, a smooth reduced discriminant, an integral algebraic curve, and generic membership in the punctured good locus. It rules out every universal assertion of the form `such an integral curve must have an exact-$N$ normalized branch.' It does not rule out choosing a different curve.

## 5. A constructive algebraic contact-one branch at a smooth point

For completeness I record the positive counterpart. M1 independently posted the same general branch lemma as direction d1/finding f2 while this work was in progress; I do not claim priority for it. The following étale-line formulation also makes the required hypotheses and the simultaneous open condition explicit.

### Lemma (algebraic curve with prescribed first jet and generic point in $V$)

Let $Y$ be an integral algebraic $\mathbb C$-variety, $p\in Y$ a regular point, and $V\subset Y$ a dense Zariski open. Let $q\in\mathcal O_{Y,p}$ be regular at $p$ with $q(p)=0$ and $dq_p\ne0$. Then there are an integral algebraic curve $Z\subset Y$ and a point $\widetilde p$ of its normalization over $p$ such that:

1. $Z$ is smooth at $p$ and has generic point in $V$;
2. $\operatorname{ord}_{\widetilde p}(q|_Z)=1$.

Consequently, if a normal-loop system on the punctured $q$-chart has logarithm $N$, this normalized germ has logarithm $N$.

### Proof

Shrink $Y$ to an affine neighbourhood and put $d=\dim Y$. By the étale-coordinate form of smoothness, after further shrinking there are regular functions $x_2,\ldots,x_d$ vanishing at $p$ such that

$$\phi=(q,x_2,\ldots,x_d):Y\longrightarrow\mathbb A^d$$

is étale. For $a=(a_2,\ldots,a_d)\in\mathbb A^{d-1}$, let $L_a$ be the line

$$x_i=a_iq\quad(2\le i\le d),$$

with coordinate $q$, and set $C_a=\phi^{-1}(L_a)$ scheme-theoretically. Base change preserves étaleness, so $C_a\to L_a\cong\mathbb A^1$ is étale. Hence $C_a$ is smooth, and $q$ is an étale coordinate on every component. It contains $p$ for every $a$. If $Z_a$ is the irreducible component through $p$, then $Z_a$ is smooth there and $q$ has order one there.

It remains to choose $a$ with $Z_a\not\subset Y\setminus V$. Suppose this failed for every $a$ in a small Euclidean neighbourhood of some $a_0$. Shrink analytically so that $\phi$ is an isomorphism onto a coordinate neighbourhood of the origin, and write $W'$ there for the image of $Y\setminus V$; it is a proper closed analytic subset. Then, for all sufficiently small $q$ and all $a$ near $a_0$, the entire germ

$$(q,a_2q,\ldots,a_dq)$$

would lie in $W'$. For $q\ne0$, these points contain an open subset of the smooth $d$-dimensional germ: the map $(q,a)\mapsto(q,aq)$ has nonzero Jacobian in the $a$-directions. A closed analytic set containing that open subset would fill the smooth irreducible local germ. Algebraicity (or density of $V$) then contradicts $Y\setminus V\ne Y$. Therefore some $Z_a$ is not contained in the complement; being irreducible, its generic point lies in $V$. This proves both assertions. $\square$

No Artin approximation and no appeal to a `generic typical branch' is being used. The equations $x_i-a_iq=0$ define an actual algebraic curve.

### Fixed-point and quotient qualifications

The lemma proves existence; it does not say that every regular point of a non-normal closure is available on a specified branch. At a fixed singular point, or if the discriminant is non-reduced, $dq_p$ can vanish and the lemma need not apply. At a finite quotient chart, one must distinguish the chart coordinate $\widetilde q$ from a coarse invariant such as $Q=\widetilde q^{\,r}$. Normalizing a lifted germ can turn $Q=t$ into $\widetilde q=s$, $Q=s^r$. Contact orders and local-system monodromy must then be computed in the same coordinate and on the same base; the letter $r$ alone decides nothing without that convention.

## 6. Conditional cusp-245 selection statement

The following is the precise positive statement supported by the local construction.

Assume that on the normalized genuine marked Coble compactification $Z$ there is a boundary divisor $D_\lambda$ attached to the **displayed primitive Type II ray**, and choose $p\in D_\lambda$ such that:

1. $p$ is a regular point of $Z$ and of the reduced discriminant, and maps to the designated open 245 Type II Baily--Borel curve;
2. the local reduced equation $q=0$ is the normal coordinate of the AE23 Type II enlargement associated with this ray;
3. on the genuine marked local system over the punctured $q$-chart, the positively oriented unit $q$-loop has the displayed logarithm $N$.

Let $V$ be the designated dense algebraic open of actual direct-period points. Then there is an integral algebraic curve through $p$, smooth at $p$ and with generic point in $V$, whose normalized germ at $p$ has contact order one and oriented logarithm exactly $N$. This follows immediately from the lemma and Section 2. Any subsequent degree-$r$ ramified base change must be recorded as changing it to $rN$.

This separates algebraic existence from the genuinely remaining period input. The general statements that a normalized closure is semitoroidal and maps to Baily--Borel do not, merely by their names, verify hypotheses (1)--(3) for the point and curve selected in the retracted argument. If one chooses a regular point on the correct $\lambda$-ray divisor and checks (2)--(3), the algebraic/transversality/open-locus part is then settled constructively. If $p$ or the algebraic curve is fixed in advance, the lemma gives no conclusion for that arbitrary choice.

## 7. Primary-source scope check

I checked the following exact statements in Alexeev--Engel, *Compact moduli of K3 surfaces*, [arXiv:2101.12186v3](https://arxiv.org/html/2101.12186v3):

* **Proposition 4.13.** In Type II, the unipotent quotient embeds openly in a punctured holomorphic disk bundle.
* **Definition 4.14.** The Type II enlargement is the corresponding holomorphic disk bundle with its boundary divisor added. This supplies the meaning of the normal disk coordinate; it does not select an algebraic curve.
* **Definition 4.15 and Theorem 4.16.** For a mixed-marked family over a **smooth base** with a **smooth discriminant divisor**, the period map extends to that enlargement. These are additional hypotheses, not properties of an arbitrary non-normal moduli germ.
* **Proposition 8.1 and its proof.** A normalized germ with intersection multiplicity $k$ has monodromy invariant $k\lambda$; the base equations include $xy=t^k$ or $xyz=t^k$. The proof explicitly invokes $(C^\nu,0)$ and a local parameter at that chosen point. It supports Section 2, but does not prove that a preselected branch has $k=1$.
* **Theorem 5.13.** A semitoroidal compactification is normal and its boundary strata correspond to cone orbits. This is a compactification/stratum statement, not a transversality or integral-monodromy computation for an arbitrary arc.
* **Theorem 5.14.** The toroidal/BB sandwich characterizes semitoroidal compactifications. Again this supplies no contact-order assertion.

I also checked Alexeev--Engel--Thompson, *Stable pair compactification of moduli of K3 surfaces of degree 2*, arXiv:1903.09742v3, **Proposition 2.29**, whose final sentence records $\lambda\mapsto r\lambda$ under an order-$r$ ramified base change. It confirms the scaling; it does not turn $rk\lambda$ into $\lambda$ for $k>1$.

In the assigned repository sources I checked `cor:coble-polarized-semitoroidal-closures`, `prop:ksba-period-extension-normalized-closure`, and `prop:coble-type-ii-root-does-not-determine-pair`. The last chooses an integral curve and says that a local branch gives a DVR, but performs no contact or logarithm calculation. The other two identify/extend compactifications, not the missing $k=1$ assertion for the selected branch. These uses must not be silently upgraded.

## 8. Residual cusp-245 obligations, with no inferred family theorem

The present argument resolves the local singularity/normalization scope question, but it does **not** by itself complete `work/contact-order-one.md` on the genuine marked Coble system. To invoke Section 6 unconditionally one still has to exhibit, within the actual direct-period/semitoroidal comparison:

1. the selected 245 ray as the boundary divisor used there, including its survival under the relevant semifan restriction/coarsening;
2. a point over the required open 245 BB curve lying on that divisor and in the regular regime, or an argument covering a prescribed nonregular $p$;
3. the exact integral oriented monodromy of the normal loop on the **restricted genuine marked Coble local system**, including possible arithmetic-quotient or lattice-index factors, and its sign.

These are not replaced by abstract primitivity of $\lambda$ or by $N\alpha_{10}=0$. They are also distinct from the two later gaps: an algebraic map to a coarse closure does not by itself lift a generic marked K3-cover family, and reflexive extension does not exclude new central ramification. Nothing here repairs those gaps or realizes a Kulikov/dlt/stable-limit chain.

Accordingly, the defensible conclusion is:

* **No fundamental singularity/non-normal obstruction to existence has been found; a contact-one algebraic germ exists under explicit regular-chart hypotheses.**
* **The original arbitrary algebraic-curve selection is genuinely insufficient, including after normalization, even if its generic point lies in the designated open.**
* **A full genuine cusp-245 exact-$N$ arc is proved only after the three direct-period identifications above are supplied. They are not inferred in this report.**

After the first version of this file was written, direction d1/finding f6 posted `source-route-cusp245.md`, containing a proposed application that addresses these three direct-period inputs and gives a quotient-stack exact-$N$ argument. I read that proposal but do not adopt it as independently reviewed: the task expressly reserves independent review of a renewed arc to a later stage. Its proposed special transverse curve is compatible with the present countermodels, which concern only arbitrary integral-curve selection and non-normal branch bookkeeping.

The computational substitutions and irreducibility checks for Sections 3--4 are in `verify_models.py` and `verify_models.out`. They verify the small algebraic models only, not existence in Coble moduli.
