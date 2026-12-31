# Research #841: red counterexample and local-cover calculation

**Subsequent remediation readback.** The review history below records the separate #841 contribution through 950b198d83. In the subsequent definitions-and-goals remediation, the independent mathematical reader directly read Kollár–Mori, Theorem 3.3 (p. 75) and Proposition 4.18 (p. 121), in the primary book. Their earlier access limitation is therefore resolved for this contribution. The current source retains the explicit Hirzebruch–Jung quotient type, proves klt using the crepant pullback to the actual klt pair $(X,D/2)$, and defines exact global index by the order of the reflexive canonical class; its failure to be Cartier on the rational locus is proved rather than included as a substitute definition. The minimal-resolution-to-Coble implication does not assume the resolution is already Coble. Zhang1991 remains unread and unused. The original report and its session-specific evidence follow unchanged.

**Status: final precision repair on the independently reviewed base `5141e25be7991e92d66d013d09cf39a23d11a4d5`.** The historical red checkpoint below was verified against unfixed `636df34ecb4db8953e09126538369bb541bb9680`. The global and local/consumer reviewers independently confirmed the mathematical repair at `5141e25be7991e`; this revision closes their remaining citation-scope and report-accounting findings. The primary-source access limitations for Kollár–Mori and Zhang 1991 remain explicit below.

Owner-sdd run: `9d7534f3`, work unit `dzackgarza/research#841`. The worktree is `.scratch/issue841`; the shared root checkout was left untouched because it is behind remote `main` and contains other workers' edits. The red evidence was published as `a44c429a3feb7716d51ddc9ba17bcd4ea71e4ba0`, and the first complete theorem/consumer repair as `82f1fb50ef9d`.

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

The historical red checkpoint `a44c429a3feb` established only:

1. the literal local-only implication is false;
2. the exact discrepancy and local canonical-cover type used to expose it;
3. the need for the global relation $2K_Y\sim0$ in the repaired implication;
4. the need to distinguish global canonical torsion from local Cartier index and quasi-étale from étale.

It established none of the stronger negative-definite/path, projective-contraction, or $n+a\le10$ results and no moduli/stable-limit classification. Those results were subsequently proved in `thm:coble-log-enriques-resolution` at `82f1fb50ef9d`; they are not inferred from this counterexample.

## Focused repair and acceptance plan

1. Repair `thm:coble-log-enriques-resolution` without weakening its original general statement. Prove the negative-definite/path equivalence and uniqueness directly; construct the projective contraction through the klt basepoint-free theorem and Zariski connectedness; separate the noncrepant boundary from additional crepant ADE configurations. Retain the global relation $2K_Y\sim0$ throughout and specialize to the full anti-bicanonical boundary in the terminal case.
2. Check the length-$r$ Hirzebruch–Jung chain from its negative continued fraction. Compute its determinant-kernel invariants to identify the index-one $A_{2r-1}$ cover and the residual fixed-point locus. Do not call this cover étale.
3. Include $n+a\le10$ only after constructing the terminalization, its K3 cover, the orthogonal invariant/anti-invariant sublattices, and the rank inequality. Record that this is a necessary condition, not existence or a moduli classification.
4. In the dissertation preserve the valid étale special case but reject the unrestricted empty-boundary inference. Use the explicit quasi-étale $A_1$ example and remove any implication that local cover type alone determines a stable stratum or moduli functor.
5. In the moduli pages preserve the separate resolved-cover and singular-pair objects. Replace qualitative canonical statements by the exact relation $2K_{V^\sharp}\sim0$ and the full-boundary pullback formulas. Keep the already explicit global family hypotheses, distinguish additional Du Val contractions from the noncrepant boundary, and leave `prob:cover-singular-equivalence` open in families.
6. Verify every implication against DZ Lemmas 1.4 and 6.2 and Proposition 6.4, an accessible Zhang cover-classification source, Reid's Hirzebruch–Jung theorem, and the quoted klt/basepoint-free hypotheses. Read each edited page back and record source/citation and consumer coverage in this report.
7. Publish the theorem-and-consumer repair as a substantive checkpoint, then obtain an independent mathematical review tied to its exact revision. Acceptance requires that review to check the counterexample, all contraction and cover implications, every affected consumer, and the unresolved family question. A counterexample alone is not acceptance, and #669's higher-stratum construction is not part of this work.

No software test, document render, or corpus-wide source audit is authorized by this writing-only assignment; exact algebraic computations and direct source readings are the verification route. Any unproved original statement remains identified rather than silently deleted.

## Source and proof-dependency ledger

| Obligation | Direct evidence actually read or computed | Status in this revision |
| --- | --- | --- |
| Local-only failure | The $\mathbb P(1,1,4)$ charts, $\mathbb F_4$ basis $(s,f)$, and $K=-2s-6f$ above. Directly $h^0(\mathcal O_Y(2K_Y))=h^0(\mathcal O_Y(-12))=0\neq1=h^0(\mathcal O_Y)$, so the Cartier line bundle $\mathcal O_Y(2K_Y)$ is nontrivial without using the local $\mathbb Z/4$ class group. | Checked against the unfixed statement and rechecked independently. |
| DZ hypotheses | DZ Lemma 1.4 and its proof (forest by excluding loops), Lemma 6.2, Proposition 6.4(1)–(4) and its proof, especially the use of (1) in (3) and the unique-divisor converse. | Read from the arXiv primary text. The repaired statement does not quote the false displayed implication. |
| Graph equivalence and uniqueness | The adjunction identity $C_i^2=d_i-4$, the quadratic form $Q$, the path endpoint argument, cycle value $Q(1,\ldots,1)=0$, and the fork vector $(3,1,1,1)$. | Re-derived; no graph-classification citation is needed. |
| Projective contraction | Nonnegativity of the solved coefficients, $L=H+\sum a_iC_i$ nef and big, klt of $(X,D/2)$, generic finiteness from bigness, and one-point general Stein fibres in characteristic zero. | Re-derived; this supplies the actual birational map, not merely an analytic or numerical contraction. |
| Global two-torsion and ADE split | $2K_X+D$ pushed to $2K_Y$, nonintegral discrepancies forcing local non-Cartier index, and $b_i\in\{0,-1/2\}$ from klt and negative definiteness. | Re-derived; additional crepant ADE graphs are disjoint from the noncrepant boundary. |
| Quotient type and canonical cover | The negative-continued-fraction rule read in Reid, *Surface cyclic quotient singularities and Hirzebruch–Jung resolutions*, Theorem 3.2 and Remark 3.3; direct evaluation $[3,2^{r-2},3]=4r/(2r-1)$ and direct determinant-kernel invariants $A=u^{2r}$, $B=v^{2r}$, $C=uv$ with $AB=C^{2r}$. | The Hirzebruch–Jung convention was read from the author's text. The $A_{2r-1}$ type and residual quasi-étale action were computed independently. |
| Rank bound | Terminalization by blowing up all nodes, $D'\sim-2K_{X'}$, $K_{X'}^2=-n$, $\rho(X')=10+n$, then the invariant pullback and anti-invariant ADE-difference sublattices in the K3 cover. | Re-derived. $20\ge\rho(S)\ge10+n+a$ is necessary only, with no realizability or moduli converse. |
| Numerically trivial versus two-torsion canonical class | Minimal partial resolutions of Du Val points and global canonical covers in Oguiso–Zhang, *On the complete classification of extremal log Enriques surfaces*, Introduction and Notation, and its index-two canonical-cover analysis. | Used only as a cross-check. Zhang's 1991 *Logarithmic Enriques surfaces* itself was not read: Project Euclid returned bot protection and ResearchGate a CAPTCHA. No statement is attributed to that unread text. |

The klt basepoint-free input is cited as [@KM98, Thm. 3.3]. KM98 itself was not readable through the available library route in this session; that theorem's hypotheses and numbering were checked only through corroborating literature. The final proof no longer uses Proposition 4.18: quotient singularities follow directly from the Hirzebruch–Jung calculation, not from the discrepancies of one log-resolution model. The source-access limitation for Theorem 3.3 remains open and is not converted into a claim of direct primary-source verification.

## Consumer coverage after independent review

- `thm:coble-log-enriques-resolution` retains the global exact-index definition, the full negative-definite/path criterion, the full terminal boundary, and a separate necessary rank bound. Cycle exclusion is now stated explicitly and attributed to DZ Lemma 1.4's proof.
- `900-ade-surfaces.md` preserves the genuinely étale flat branched-double-cover example while distinguishing the wider generically $2:1$, quasi-étale $A_1$ map, whose vertex fibre has length $4$. It no longer asserts uniqueness from $(Y,C)$ or classifies KSBA/toroidal stable strata from local configurations.
- `terminology-notation-and-standard-background.md` distinguishes the degree-four smooth-plane cover from the degree-two index-one $A_1$ cover, and records $2K_{V^\sharp}\sim0$ only on the specified one-node locus.
- `the-resolved-surface-and-the-stable-divisor.md` retains the singular pair $(V^\sharp,\epsilon R^\sharp)$ separately from its resolved cover, with the full-curve contraction and $\mu^*(2K_{V^\sharp})=2K_{\wV}+C\sim0$.
- `direct-moduli-functors-arithmetic-groups-and-period-spaces.md` keeps the global reflexive-family and base-change hypotheses explicit, separates the noncrepant boundary from crepant ADE curves, and leaves the essential images and family inverse construction open.
- `quotient-stack-presentations-and-monodromy.md` states the corrected contraction comparison and explicitly disclaims a stable/moduli classification from local quotient type.
- `stable-limits/ksba.md` uses $2K_{\wV}+C=\mu^*(2K_{\bar S})$ to obtain $2K_{\bar S}\sim0$ for the singular pair only.
- The same search found no additional consumer of item (3), and no site-by-item-number dependence that the added item could break. #666 remains open and #669 was not taken over.

## Independent-review status

The consumer reviewer returned correction-needed for the retained uniqueness and KSBA overreach and for the earlier evidence wording; the corresponding text is corrected here. The global reviewer independently confirmed the contraction, canonical-index, crepant, and partial-contraction arguments and required the full terminal forward proof, now supplied. It also required an explicit Cartier multiple and Noether's formula, now present. The local reviewer independently recomputed the weighted-projective/canonical-cover identifications, chain classes, and rank bound and noted the fork and $D_0$ justifications, now supplied.

Both reviewers questioned whether negative definiteness applies to the remainder in the uniqueness argument. The proof now states that, for the common part $F$, the remainder is $A=D-F$, not $E-F$, so support inside the negative-definite span is explicit. The published proposition $D=D_0$ follows by exactly that argument; no numerical count substitutes for it. The local reviewer did not independently settle DZ Proposition 6.4(2) in the two-component case, so the terminal criterion is used as the directly read numbered statement it is, not as an independently re-proved two-component lemma.

The second and global independent reviews independently confirmed the counterexample, local cover, numerical bound, changed consumers, and contraction theorem, while requiring exact applications of the semiampleness and uniqueness statements, the flat-cover distinction, smoothness of the K3 cover, and explicit exact-index and terminality inputs. Those inputs are now present: $2A=E$ uses the proved linear-system equality, the K3 cover is smooth because $D'$ has disjoint smooth components, $D_0$ is the negative-definite role in uniqueness, and DZ Lemma 1.9(1) rules out a nontrivial blowdown by producing a singular anti-bicanonical image. The flat/finite-$2:1$ distinction and the direct negative-degree section count $h^0(\mathcal O_Y(-12))=0$ are included.

At `5141e25be7991e92d66d013d09cf39a23d11a4d5`, the final global reviewer independently re-derived the contraction, uniqueness, exact-index, terminality, crepant-splitting, and necessary rank-bound arguments and found no mathematical correction. The final local/consumer reviewer independently confirmed the weighted-projective counterexample, all chain and canonical-cover computations, the length-$4$ vertex fibre, and every changed consumer, also with no mathematical correction. Their remaining findings are closed in this precision revision: the exact-global-index clause is identified as this document's terminology rather than attributed verbatim to DZ; the displayed proof derives quotient singularities directly from its Hirzebruch–Jung calculation instead of inferring klt from one log-resolution model and citing KM98 Proposition 4.18; and this report's reviewed-base line is corrected.

KM98 Theorem 3.3 and Proposition 4.18 were not read in the primary book; after this revision only Theorem 3.3 remains a cited external input, for the further semiampleness multiple. Its application and hypotheses were checked, but its primary statement remains unverified. Zhang 1991 also remains unread and unused. These access limitations are not converted into claims of direct primary-source verification.
