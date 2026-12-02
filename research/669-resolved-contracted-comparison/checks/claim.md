# Resolved versus contracted degree-two Coble pairs: the critical coefficient and the common-cover comparison

## Standing objects

Work over $\mathbb C$, and fix the same sufficiently small positive rational $\varepsilon<1$ in the two degree-two Coble stable-pair constructions. Put
$$b=\frac12,\qquad a=\frac{1+\varepsilon}{2}.$$

On the dense numerical degree-two Coble locus, let $S$ be the smooth resolved Coble surface, $C$ its anti-bicanonical curve, and $W$ the divisorial fixed locus of the degree-two deck transformation. After shrinking to an irreducible étale chart $B$, these form a family $(\mathcal S;\mathcal C,\mathcal W)$ with $C+W$ simple normal crossing. The contraction $\mu:S\to Z$ of $C$ gives the other generic pair, with $\bar W=\mu_*W$. As in `qst:coble-resolved-contracted-ksba-comparison`, $Y_{\rm res}$ and $Y_{\rm con}$ are the normalizations of the reduced coarse KSBA closures of $(S,\frac12C+\varepsilon W)$ and $(Z,\varepsilon\bar W)$, each in its own numerical stable-pair space.

The results below do not assume a marked cusp-245 model, a regular direct Coble involution on a degeneration, or any Type II/III component classification.

## 1. Exact generic log-model calculation

The Wahl-resolution formulas are
$$K_S=\mu^*K_Z-\frac12C,\qquad \mu^*\bar W=W+\frac12C,\qquad K_S+\frac12C\sim_{\mathbb Q}0,$$
and the intersection numbers are
$$C^2=-4,\qquad W^2=7,\qquad W\cdot C=2.$$
For $L_c=K_S+cC+\varepsilon W$, these give
$$\mu^*(K_Z+\varepsilon\bar W)=L_a,\qquad L_b=\varepsilon W,\qquad L_c\cdot C=-4(c-a).$$
Indeed the last expression is $(c-\frac12)(-4)+2\varepsilon$.

Thus $a$ is exactly the generic critical coefficient. The divisor $L_a$ is the pullback of an ample divisor, hence big and nef. Connectedness of the fibres of $\mu$ and normality of $Z$ identify its pluricanonical section ring with that of $K_Z+\varepsilon\bar W$, so its log canonical model is $Z$. At $b$, $L_b$ is ample, so the resolved pair is its own stable model. At any $c\in[b,a]$, $L_c=L_b+(c-b)C$ is big.

Projection formula gives the two different volumes
$$L_b^2=7\varepsilon^2,\qquad L_a^2=(K_Z+\varepsilon\bar W)^2=\varepsilon^2(W+\tfrac12C)^2=8\varepsilon^2.$$
Consequently there is no literal identification of the two closures inside one KSBA functor with fixed coefficients and fixed log volume. Also, the operation is not contraction of the unchanged resolved log pair: the coefficient of $C$ first increases by $\varepsilon/2$.

## 2. A common proper cover with both stable families

**Theorem (common-cover and valuative comparison).** After replacing $B$ by a generically finite cover, there are a proper normal base $\bar B$ and stable families
$$(\bar{\mathcal Z}_a,a\bar\Delta_a)\longrightarrow\bar B,\qquad
(\bar{\mathcal Z}_b,b\bar\Delta_b)\longrightarrow\bar B$$
extending the contracted and resolved generic pairs. They are respectively the relative log canonical models at coefficient vectors $(a,\varepsilon)$ and $(b,\varepsilon)$ of a common locally stable marked model extending a log resolution of $(\mathcal S;\mathcal C,\mathcal W)$, with the reduced log-resolution exceptional and conductor boundaries required by Meng–Zhuang Remark 3.8. Their proper classifying maps factor through the coarse closures underlying $Y_{\rm con}$ and $Y_{\rm res}$ and have dense images.

In particular, let $\Gamma$ be the normalization of the closure of the diagonal Coble locus in $Y_{\rm con}\times Y_{\rm res}$. Then $\Gamma$ has a proper normal generically finite cover over which both stable families and their common log-model parent exist. Every one-parameter stable reduction, after a common finite base change, is obtained by restricting such a construction; its two coarse central classes are independent of the chosen extension or modification.

### Proof

For every $c\in[b,a]$, the original marked family on $B$ is locally stable: the fibres are smooth SNC, the coefficients are less than one, and the log divisor is $\mathbb Q$-Cartier. Its generic fibre is normal and has a log canonical model by the calculation in §1 and the surface log MMP.

Use Abramovich–Karu weak semistable reduction in the form used by Meng–Zhuang in the proof of their Theorem 6.2. After a generically finite cover of $B$ and a normal proper compactification $\bar B$ of the cover, a log resolution $\mathcal Y$ of the original marked family extends to a locally stable marked model with normal generic fibre. By Remark 3.8, using strict transforms and the reduced exceptional/conductor boundary, the log canonical models of the original family and of $\mathcal Y$ agree at the two coefficient vectors.

Meng–Zhuang, arXiv:2311.01319v1, Theorem 4.10 (with Remark 4.12) now applies at $(a,\varepsilon)$ and at $(b,\varepsilon)$: a locally stable family over a normal base has a relative (semi-)log canonical model whenever its generic fibre has one, and the resulting stable family is unique. This produces $\bar{\mathcal Z}_a$ and $\bar{\mathcal Z}_b$. On the generic Coble locus their fibres are $Z$ and $S$ respectively, by §1. In the high-weight model the divisorial pushforward of $C$ is zero; no branch divisor is inserted through the $\frac14(1,1)$ point.

Since $\bar B$ is proper, each classifying image is closed and contains the dense generic Coble image. It is therefore precisely the corresponding coarse closure. To lift a dominant generically finite map from the normal proper $\bar B$ to the normalization, pull the normalization back: the graph of the rational lift is finite and birational over $\bar B$, hence isomorphic to $\bar B$ by normality. This gives both lifts to $Y_{\rm con}$ and $Y_{\rm res}$. Applying the same argument in the product of the two coarse closures identifies the common image with the diagonal graph and gives the asserted proper generically finite cover of $\Gamma$.

For a curve germ, properness of the two KSBA stacks supplies the same stable extensions after finite base change. Separatedness identifies the resulting central classes with those obtained from any other extension. This proves the final independence assertion. It does not identify normalization components or conductor schemes on the central fibres. $\square$

## 3. A canonical intermediate-weight moduli cover of the graph

The common cover can itself be chosen to be a KSBA-normalized closure, not merely an abstract weak semistable base.

For $c\in[b,a]$, write $\lambda=(c-b)/(a-b)$, so that
$$L_c=(1-\lambda)L_b+\lambda L_a.$$
Since $L_b$ is ample and $L_a$ is nef, $L_c$ is ample for every $c<a$. Thus the original generic marked pair on $S$ is stable throughout $[b,a)$ and has log canonical model $Z$ at $a$.

Apply Meng–Zhuang Theorem 6.2 to the one-parameter coefficient polytope $b\le c\le a$. Its chamber decomposition has a top cell whose closure contains $a$. Choose $c<a$ in the interior of that cell. Let $\mathcal N_c$ be the normalization of the reduced closure of the chart's image in the $(c,\varepsilon)$-weighted KSBA Deligne--Mumford stack, and let $N_c$ be its coarse space. The coarse space is the normalization of the corresponding reduced coarse closure: normalization is finite and birational here, and in characteristic zero a coarse chart of a normal Deligne--Mumford stack has a normal invariant ring. Apply the stable-family constructions on $\mathcal N_c$ (or its étale charts), where the universal marked family exists, and descend the resulting morphisms to coarse spaces. Meng--Zhuang Theorem 2.19 supplies the stack framework; no universal family on $N_c$ is asserted. Then:

1. Theorem 6.2(1) gives a canonical proper birational **reduction**
   $$r_{c,b}:N_c\longrightarrow Y_{\rm res}.$$
   It is induced on coarse spaces by taking the relative log canonical model at $b$ of the universal $c$-stable family on $\mathcal N_c$, compatibly with every étale chart. Uniqueness of the relative model makes the constructions commute with the chart identifications. The resulting stack morphism induces the displayed coarse morphism by the coarse universal property. Its generic value is the original resolved pair on $S$.

2. Theorem 6.2(3), applied to the top chamber and its face $a$, gives a canonical proper birational **log-model map**
   $$\alpha_{c,a}:N_c\longrightarrow Y_{\rm con}.$$
   On the original chart it takes the log canonical model at $a$; uniqueness again glues the stack morphism, whose induced coarse morphism is the displayed map. Its generic value is the contracted pair on $Z$.

3. Consequently $N_c$ dominates the normalized diagonal graph $\Gamma$. It is a normal projective compactification of the same Coble locus with two modular projections, not an identification of the two target functors. Another choice in the same open top chamber gives a canonically isomorphic $N_c$, and the diagrams commute by Theorem 6.2(2)–(3).

Properness follows because source and target are proper. Birationality follows on the dense Coble chart: the first map preserves the underlying resolved Coble data, and the second is inverted by the usual generic resolution/contraction correspondence. Thus the two projections are actual morphisms of compactifications, with stable-family constructions behind them.

This also explains the numerical role of the intermediate functor. If $\delta=c-b\ge0$, then $L_c=\varepsilon W+\delta C$ and
$$L_c^2=7\varepsilon^2+4\varepsilon\delta-4\delta^2.$$
At $\delta=a-b=\varepsilon/2$ this becomes $8\varepsilon^2$. The intermediate $N_c$ therefore has its own generic log volume and is not merely the resolved functor with a renamed coefficient.

## 4. The obstruction to invoking a direct global reduction morphism

One might try to obtain $Y_{\rm con}\to Y_{\rm res}$ by applying the reduction theorem directly to the universal high-weight family on the normalized high-weight KSBA stack (or a chart carrying that family). **That argument is invalid.**

At a generic high-weight point, the stable pair is $(Z,\varepsilon\bar W)$ with zero divisorial pushforward of $C$. Lowering the coefficient on that zero divisor and keeping the coefficient on $\bar W$ equal to $\varepsilon$ leaves the log divisor
$$K_Z+\varepsilon\bar W$$
unchanged. It is already ample, so the lower-coefficient log canonical model of the high-weight generic stable pair is again $Z$, not $S$.

The chart-specific reduction statement Meng–Zhuang Theorem 6.2(1) avoids this contradiction by requiring the *original* generic marked pair $(X,\mathbf aD)$ itself to be stable. Only then is its pullback from the normalized high-weight closure isomorphic to $X$. Our original pair on $S$ at $(a,\varepsilon)$ is not stable: $L_a\cdot C=0$. Thus that theorem cannot be used to identify the high-weight universal family on that stack with the original resolved marked family or to infer a morphism between $Y_{\rm con}$ and $Y_{\rm res}$. Theorem 1.1 proves relative log canonical models on the original chart, which is what §2 uses; it does not by itself supply the compactification morphism.

This is an obstruction to the proposed method, not a proof that no morphism exists.

## 5. Exact residual statement

Sections 2 and 3 establish common modular covers and the relative log canonical model comparison for actual one-parameter degenerations. In particular §3 gives an intermediate KSBA space with two explicit projections onto $Y_{\rm con}$ and $Y_{\rm res}$. It does not prove a direct morphism in either direction between those two spaces, nor that their birational correspondence is an isomorphism. Exceptional loci of these projections, the fibres over the Type II/III boundary, and explicit normalization/conductor changes still require actual stable Coble limits.

The log volumes obstruct a naive common KSBA functor, but they do not prove non-isomorphism of the two abstract normal compactifications. Likewise, the obstruction in §4 is not offered as a counterexample to the original geometric comparison question. The remaining part of `qst:coble-resolved-contracted-ksba-comparison` is precisely the global injectivity/morphism question and the central component analysis. No marked cusp-245 realization or original Type II/III exhaustion clause is discharged here.

## Sources and checks

* Current `polarizing-divisors-for-coble-moduli.md`, `prop:coble-two-pair-log-volumes` and `qst:coble-resolved-contracted-ksba-comparison`; current `the-resolved-surface-and-the-stable-divisor.md` for the generic Wahl and intersection formulas.
* Fanjun Meng and Ziquan Zhuang, arXiv:2311.01319v1: Theorem 4.10 and Remark 4.12 (relative models and uniqueness), Definitions 2.13–2.18 (marked and locally stable families), Theorem 6.2 and its proof (weak semistable compactification and the stability hypothesis for reduction morphisms), and §6.1. Downloaded source: `sources/meng-zhuang.html`.
* Alexeev–Engel, *Compact moduli of K3 surfaces*, arXiv v3, Definitions 3.10–3.12 and 6.4–6.11, for the distinct stable-pair functors.


## Merge-review clarification of the moduli objects

The earlier phrase "the universal c-stable family" immediately after defining a coarse normalized closure assigned a universal family to the wrong object. The corrected construction uses the normalized KSBA stack and then its induced coarse morphisms. Families on a coarse base require a suitable cover; the two coarse projections stated above do not require a universal family on either coarse compactification.
