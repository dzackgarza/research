# Research #841: red counterexample and local-cover calculation

**Status: RED against `636df34ecb4db8953e09126538369bb541bb9680`.** This report checks the unfixed statement in `thm:coble-log-enriques-resolution(3)` and does not amend it. Independent mathematical review remains required.

Owner-sdd run: `9d7534f3`, work unit `dzackgarza/research#841`. The worktree is `.scratch/issue841`; the shared root checkout was left untouched because it is behind remote `main` and contains other workers' edits. No source file carrying the theorem has been changed in this checkpoint.

## The defect and the primary-source scope

Dolgachev–Zhang, *Coble rational surfaces*, Proposition 6.4(1), begins with a **rational log Enriques surface**. Its definition immediately before the proposition requires a normal rational surface $\bar X$ with at worst quotient singularities and

$$
\mathcal O_{\bar X}(-2K_{\bar X})\simeq\mathcal O_{\bar X}.
$$

The first part of Proposition 6.4(1) is attributed to D.-Q. Zhang. The proof of Proposition 6.4(3) says that its first implication follows “by the proof of (1)”, but its displayed hypothesis retains only rational normality and the local $1/4(1,1)$ condition. The displayed implication is false, as the following calculation shows. Proposition 6.4(3)'s converse explicitly contracts **the unique divisor** of Proposition 6.4(2), not an arbitrary subset of it.

## $\mathbb P(1,1,4)$ satisfies the local hypothesis but not the conclusion

Put $Y=\mathbb P(1,1,4)=\operatorname{Proj}\mathbb C[x,y,z]$ with $\deg x=\deg y=1$ and $\deg z=4$. The charts $x\ne0$ and $y\ne0$ are affine planes. At $z\ne0$, the invariants are

$$
\mathbb C[u,v]^{\mu_4}
 =\mathbb C[u^4,u^3v,u^2v^2,uv^3,v^4],
$$

where $\mu_4$ acts by $\zeta\cdot(u,v)=(\zeta u,\zeta v)$. This is the cone over the degree-four rational normal curve. Hence $Y$ is a normal projective rational surface with precisely one singular point, of type $1/4(1,1)$.

Reid, *Surface cyclic quotient singularities and Hirzebruch–Jung resolutions*, Example 3.1, resolves this cone as the line bundle $\mathcal O_{\mathbb P^1}(-4)$. Globalizing over the two smooth charts gives the Hirzebruch surface $\mathbb F_4$ as the minimal resolution $\pi:X\to Y$. Its only exceptional curve is the negative section $s$, with

$$
s^2=-4,\qquad f^2=0,\qquad s\cdot f=1
$$

for a ruling fibre $f$. Adjunction gives $K_X\cdot f=-2$ and $K_X\cdot s=2$, so in the Picard basis $(s,f)$

$$
K_X=-2s-6f.
$$

Therefore $-K_X=2s+6f$ is effective, while a Coble surface must have $|-K_X|=\varnothing$. Moreover

$$
K_X^2=4s^2+24s\cdot f=8.
$$

A terminal Coble surface with one boundary component instead has $K_X^2=-1$. Thus the asserted implication fails even with one singular point of exact local canonical index two.

Write $K_X=\pi^*K_Y+a s$. Since $\pi^*K_Y\cdot s=0$ and $K_X\cdot s=2$, the equation $-4a=2$ gives the exact discrepancy

$$
a=-\frac12.
$$

So the singularity is not canonical. Also, scalar $\mu_4$ multiplies a holomorphic two-form by $\zeta^2$, so $2K_Y$ is locally Cartier. In the weighted-projective notation $\mathcal O_Y(2K_Y)\simeq\mathcal O_Y(-12)\not\simeq\mathcal O_Y$: the local Cartier-index condition holds, but the global two-torsion condition does not. This is the missing global hypothesis, not a defect in the local singularity calculation.

## The index-one canonical cover is quasi-étale, not étale

Inside the same $\mu_4$ action, the determinant character on a two-form is $\zeta^2$, whose kernel is $\mu_2$. The corresponding index-one cover is

$$
\mathbb A^2/\mu_2\longrightarrow\mathbb A^2/\mu_4.
$$

Its invariant ring is

$$
\mathbb C[u^2,uv,v^2]\cong\mathbb C[a,b,c]/(ac-b^2),
$$

so the cover is an $A_1$ point. The residual involution is

$$
(a,b,c)\longmapsto(-a,-b,-c).
$$

It fixes the singular origin and acts freely at every other point. The canonical index-one cover is therefore **quasi-étale, not étale**. In particular, an empty divisorial reduced preimage or empty divisorial branch locus does not by itself imply that a finite cover is étale.

## Checkpoint boundary

This checkpoint establishes only:

1. the literal local-only implication is false;
2. the exact discrepancy and local canonical-cover type used to expose it;
3. the need for the global relation $2K_Y\sim0$ in the repaired implication;
4. the need to distinguish global canonical torsion from local Cartier index and quasi-étale from étale.

It does not establish any stronger negative-definite/path criterion, any projective contraction claim, any $n+a\le10$ assertion, or any moduli/stable-limit classification. Those require separate proofs and review.

## Focused repair and acceptance plan

1. Repair `thm:coble-log-enriques-resolution` without weakening its original general statement. Prove the negative-definite/path equivalence and uniqueness directly; construct the projective contraction through the klt basepoint-free theorem and Zariski connectedness; separate the noncrepant boundary from additional crepant ADE configurations. Retain the global relation $2K_Y\sim0$ throughout and specialize to the full anti-bicanonical boundary in the terminal case.
2. Check the length-$r$ Hirzebruch–Jung chain from its negative continued fraction. Compute its determinant-kernel invariants to identify the index-one $A_{2r-1}$ cover and the residual fixed-point locus. Do not call this cover étale.
3. Include $n+a\le10$ only after constructing the terminalization, its K3 cover, the orthogonal invariant/anti-invariant sublattices, and the rank inequality. Record that this is a necessary condition, not existence or a moduli classification.
4. In the dissertation preserve the valid étale special case but reject the unrestricted empty-boundary inference. Use the explicit quasi-étale $A_1$ example and remove any implication that local cover type alone determines a stable stratum or moduli functor.
5. In the moduli pages preserve the separate resolved-cover and singular-pair objects. Replace qualitative canonical statements by the exact relation $2K_{V^\sharp}\sim0$ and the full-boundary pullback formulas. Keep the already explicit global family hypotheses, distinguish additional Du Val contractions from the noncrepant boundary, and leave `prob:cover-singular-equivalence` open in families.
6. Verify every implication against DZ Lemmas 1.4 and 6.2 and Proposition 6.4, an accessible Zhang cover-classification source, Reid's Hirzebruch–Jung theorem, and the quoted klt/basepoint-free hypotheses. Read each edited page back and record source/citation and consumer coverage in this report.
7. Publish the theorem-and-consumer repair as a substantive checkpoint, then obtain an independent mathematical review tied to its exact revision. Acceptance requires that review to check the counterexample, all contraction and cover implications, every affected consumer, and the unresolved family question. A counterexample alone is not acceptance, and #669's higher-stratum construction is not part of this work.

No software test, document render, or corpus-wide source audit is authorized by this writing-only assignment; exact algebraic computations and direct source readings are the verification route. Any unproved original statement remains identified rather than silently deleted.
