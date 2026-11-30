### Semitoroidal Compactifications {#setion-5-3}

Throughout this section, let $T$ be an even lattice of signature $(2, n)$, $\bdlattice{T}{\eta} \definedas  \bdlattice{T}{\eta} = \eta^{\perp T} / \langle \eta \rangle$ be the boundary lattice of signature $(1, n-1)$ at a $0$-cusp $\eta \in T$, and let $\Gamma\leq \Orth(T)$ be a neat arithmetic subgroup, and let $\eta \in T$ denote a primitive isotropic line in $T$ and $I\iscontainedin T$ a primitive isotropic plane, corresponding to a 0-cusp of $\bbcpt{\FG}$ and a 1-cusp respectively.
Let $W \definedas  W(\Gamma_\eta)$ denote the stable reflection group acting on $\bdlattice{T}{\eta}$.
Let $\thecone{C} = \thecone{C}(\Gamma_\eta)$ be a fixed fundamental chamber for $W$ defined by the inequalities $(v, \alpha) \ge 0$ for all $\alpha \in \Phi(\Gamma\eta)$.
Let $G(\Gamma_\eta)$ be the associated Coxeter diagram and $\Phi(\Gamma_\eta)$ be the set of simple roots for $W(\Gamma_\eta)$.
**Semitoroidal compactifications** ([@Loo85; @Loo03]) $\semitorcpt{\FG}$ generalize the construction of toroidal compactifications $\torcpt{\FG}$ by replacing each polyhedral fan $\Sigma_I$ with a $\Gamma$-admissible **semifan**. The local models are toroidal embeddings attached to semifans, compatibly glued over all cusps.
This section formalizes semifans and semitoroidal compactifications, describes admissibility and compatibility, and relates semitoroidal, toroidal, and Baily–Borel compactifications via a tower of birational morphisms:
$$
\bbcpt{\FG} \longleftarrow \semitorcpt{\FG} \longleftarrow \torcpt{\FG}
.$$
More precisely,

::: {.definition #def:semifans title="Semifans"}
let $V$ be a real finite-dimensional vector space, and let $C \subset V$ be an open, nondegenerate convex cone.
A *semifan* $\mcf$ in $C$ is a collection of closed, convex, rational polyhedral cones $\sigma \subset \thecone{C}_{\QQ}$ such that:

- every face of every $\sigma \in \mcf$ belongs to $\mcf$;

- for any $\sigma, \tau \in \mcf$, the intersection $\sigma \cap \tau$ is a face of both $\sigma$ and $\tau$;

- the interiors of the cones in $\mcf$ are pairwise disjoint.

Unlike a fan, $\mcf$ is not required to be locally finite, nor to cover all of $C$.
In particular, $\mcf$ may be infinite and its support $\bigcup_{\sigma \in \mcf} \sigma$ may be a proper subset of $\thecone{C}_{\QQ}$.
This generalization allows, for example, arrangements arising from infinite or non-polyhedral wall structures, as well as dual complexes of degenerations; it thus extends the toroidal theory to situations where the properties of being globally polyhedral or locally finite fail.
:::

::: {.remark #rmk:300-semitoroidal}
Recall that the positive cone associated to a primitive isotropic sublattice and its rational closure define a real hyperbolic space by projectivization:
$$
\HH_I \definedas  \PP(\thecone{C}_{I}) \definedas \theset{
   \generators{v}_{\RR_{>0}} \subset \bdlattice{T}{I, \RR} \st v^2 > 0
}
.$$
A **tiling** $\tiling_I$ of $\HH_I$ is a locally finite collection of convex polyhedral subsets $\{\tau_\alpha\}_{\alpha \in A}$ such that $\HH_I = \bigcup_\alpha \tau_\alpha^\circ$ is disjoint union of the relative interiors of the tiles, and for each $\alpha$, there is a cone $\sigma \in \mcf_I$ with $\tau_\alpha = \PP(\sigma)$ where $\mcf_I$ is a semifan in $\thecone{C}_{I, \QQ}$.
If for every cone $\sigma \in \mcf_I$ there is a decomposition $\sigma = P \times H_{I, \RR}$ where $P \subset \bdlattice{T}{I, \RR}$ is a convex polytope and $H_{I, \RR} \subset \bdlattice{T}{I, \RR}$ is a fixed real linear subspace, then we say the lattice $H_I \definedas  H_{I, \RR} \cap \bdlattice{T}{I}$ is the **coning direction**, and the semifan (or equivalently the tiling) is **coned in the direction of $H_I$**.
:::

::: {.definition #def:gamma-admissible-semifans title="$\Gamma$-admissible semifans"}
Let $T$ be an even lattice of signature $(2, n)$ and $\Gamma \leq \Orth(T)$ a neat arithmetic group.
Let $\FG$ be the arithmetic quotient, and $\bbcpt{\FG}$ its Baily–Borel compactification.
Each cusp of $\bbcpt{\FG}$ corresponds to a primitive isotropic subspace $I \subset T$.
Let $\bdlattice{T}{I} = I^\perp / I$ be the associated boundary lattice and $\thecone{C}_{I, \QQ}$ the rational closure of the positive cone in $\bdlattice{T}{I, \RR}$.
A *$\Gamma$-admissible semifan at the cusp determined by $I$* is a semifan $\mcf_I$ in $\thecone{C}_{I, \QQ}$, invariant under $\Stab_\Gamma(I)$ with finitely many $\Stab_\Gamma(I)$-orbits of cones.
The support of $\mcf_I$ need not cover all of $\thecone{C}_{I, \QQ}$ nor be locally finite.
A *compatible system of $\Gamma$-admissible semifans* is a collection $\semitorfan$, one for each cusp $I$, such that for every inclusion of cusps $I \subset J$ (that is, for inclusions of the underlying isotropic subspaces), the natural projection $\pi_{IJ} \colon \bdlattice{T}{I, \RR} \to \bdlattice{T}{J, \RR}$ satisfies
$$
\mcf_J = \left\{ \pi_{IJ}(\sigma) \st \sigma \in \mcf_I,\, \pi_{IJ}(\sigma) \text{ a cone of positive dimension} \right\}
.$$
:::

As an example, any fan is a semifan, and if a semifan is not a fan, we say it is a **strict semifan**. In particular, the classical toroidal case is recovered by choosing for each $I$ a rational polyhedral fan $\Sigma_I$ supported on $\thecone{C}_{I, \QQ}$ and requiring $\Sigma_I$ to be invariant under $\Stab_\Gamma(I)$ with finitely many orbits.
The corresponding compactification is the toroidal compactification $\torcpt{\FG}$.
The "trivial" semifan consists of, for each $I$, the full positive cone $\thecone{C}_{I, \QQ}$ in $\bdlattice{T}{I, \RR}$, which yields $\bbcpt{\FG}$, and thus we will refer to this as the **Baily-Borel semifan** $\mcf^{\BB}$.
In this case each local model is essentially the "one-point" (or "one-orbit") compactification, and $\mcf^{\BB}$ is a fan in the toroidal sense.
Generalized Coxeter semifans, defined below, provide intermediate examples of strict semifans.
For instance, partial wall data associated to a set of relevant roots yields a semifan that is a coarsening of the Coxeter fan.
These may fail to be locally finite -- the boundary decomposition then glues together chambers along the omitted (irrelevant) walls.

* * *

#### Construction

::: {.theorem #thm:existence-of-semitoroidal-compactifications-loo03 title="Existence of semitoroidal compactifications [@Loo03]"}
Let $T$ be an even lattice of signature $(2, n)$, $\Gamma \leq \discriminantkernel{T}$ a neat arithmetic group, and $\FG$ the associated locally symmetric modular variety.
Let $\semitorfan$ be a compatible system of $\Gamma$-admissible semifans ranging over Baily-Borel cusps $I$ of $\bd\bbcpt{\FG}$, as defined above.
Then there exists a normal compactification $\semitorcpt{\FG}$ containing $\FG$ as an open dense subset, called the **semitoroidal compactification** associated to $\semitorfan$, with the following properties:

1. The boundary strata are in bijection with the set of $\Gamma$-orbits of pairs $(I, \sigma)$, where $I$ is a cusp and $\sigma$ is the class of a cone in $\mcf_I$, modulo the stabilizer in $\Gamma$.

2. If $\sigma \subset \mcf_\eta$ is a cone with $\eta$ an isotropic line corresponding to a Type $\III$ cusp, let $L_{\eta, \sigma} = \eta^{\perp T}/\generators{\eta, \sigma}$.
   Then the corresponding stratum is a finite quotient of $L_{\eta, \sigma, \CCstar}$.

3. If $\sigma \subset \mcf_I$ with $I$ an isotropic plane corresponding to a a Type $\II$ cusp, there is a subspace $H_I$ depending on $\sigma$ and an algebraic group $\mce$ defined in @Loo03. Let $L_{I, \sigma} \definedas I^{\perp}/\generators{I, H_I}$, then the corresponding stratum is a finite quotient of $L_{I, \sigma, \mce}$.

4. For any compatible system of semifans $\semifans{G}$ refining $\semitorfan$, there is a natural morphism $\semifancpt{\FG}{\semifans{G}} \to \semifancpt{\FG}{\semitorfan}$ which maps strata to strata according to inclusion of cones: for $\tau \subset \sigma$, the stratum indexed by $(I,\tau)$ maps to the stratum indexed by $(I,\sigma)$.

Note that unlike for fans, strata corresponding to Type $\III$ cones of a semifan may have infinite stabilizer in $\Stab_\Gamma(\eta)$ -- however, the stratum is still a finite quotient of $L_{\eta, \sigma, \CCstar}$.
:::

::: {.proof}

This is Looijenga's construction [@Loo03], stated in the form used here: the four properties are proved there for a compatible system of $\Gamma$-admissible semifans, and the closing note on Type $\III$ cones — that the stabilizer may be infinite while the stratum remains a finite quotient — is part of the statement.
:::

::: {.definition #def:semitoroidal-compactifications
    title="{ Semitoroidal compactifications}"
}
Given a compatible system $\semitorfan$ of $\Gamma$-admissible semifans, the local model of the semitoroidal compactification near the cusp associated to $I$ is a toroidal embedding constructed from $\mcf_I$, typically a finite quotient of a toric embedding $X(\semitorfan)$ associated with the semifan.
For $0$-cusps, the local neighborhood is modeled on such a quotient of a torus fibration, and the boundary strata correspond to cones of $\semitorfan$.
For higher rank cusps ($\rank(I) > 1$), the local model is, locally in the analytic or formal topology, a toric fibration over the boundary stratum corresponding to $I$, whose fibers are toroidal embeddings associated to semifans.
The boundary of $\semitorcpt{\FG}$ is stratified by the cones and faces of all semifans $\semitorfan$, with strata glued compatibly respecting the combinatorial morphisms given by face projections.
This local-to-global structure enables interpolation between the $\bbcpt{\FG}$ and the maximal $\torcpt{\FG}$ by allowing the semifans to vary from trivial to polyhedral and locally finite.
:::

::: {.theorem #thm:birational-tower-characterization-ae23-theorem-5-14 title="Birational tower characterization [@AE23, Theorem 5.14]"}
Let $\FG$ be a Type $\IV$ arithmetic quotient, and let $\cpt{\FG}$ be any normal compactification of $\FG$.
The following are equivalent:

1. There exist proper morphisms of normal compactifications
   $$
   \torcpt{\FG} \too \cpt{\FG} \too \bbcpt{\FG}
   $$
   where $\torcpt{\FG}$ is a toroidal compactification and $\bbcpt{\FG}$ is the Baily–Borel compactification.

2. There exists a collection of $\Gamma$-admissible semifans $\semitorfan$ such that $\semitorcpt{\FG} \iso \cpt{\FG}$.

:::

::: {.proof}

This is [@AE23, Thm. 5.14].
For $(2)\Rightarrow(1)$ refine the semifans to fans; for $(1)\Rightarrow(2)$ take the semifan whose cones are the images of the cones of maximal dimension of the toroidal fan.
:::

::: {.theorem #thm:recognition-theorem-for-ksba-compactifications-ae23-theorem-9-1 title="Recognition theorem for KSBA compactifications [@AE23, Theorem 9.1]"}
Let $R$ be a recognizable divisor in the moduli space of $S$-polarized K3 surfaces (in the sense of [@AE23]) corresponding to the moduli space $F_{\Gamma}$, where $\Gamma$ is the appropriate arithmetic subgroup of $\Orth(T)$ and $T\definedas S^{\perp \lkt}$.
Then there exists a unique semifan $\mcf_R$ such that the normalization morphism $\semifancpt{\FG}{\mcf_R} \to \ksbacpt{\FG}^R$ identifies $\semifancpt{F_M}{\mcf_R}$ as the normalization of the KSBA compactification $\ksbacpt{\FG}^R$ associated to $R$.
The cones of $\mcf_R$ are precisely the maximal subsets in which the combinatorial type of slc stable pairs is constant as a function of the *monodromy invariant* $\lambda$.
:::

::: {.proof}

This is the recognition theorem of [@AE23, Thm. 9.1], applied to the divisor $R$: recognizability is what makes the semifan unique, and the description of its cones by constancy of the combinatorial type of the stable pairs is part of the statement there.
:::

::: {.remark #rmk:300-semitoroidal-2}
For any recognizable divisor $R$ on $F_S$, the normalization of the KSBA compactification $\cpt{F}^R$ is a semitoroidal compactification, with the associated semifan $\mcf_R$ determined by $R$.
A fundamental example of a recognizable divisor is the **rational curves divisor** $R_{\rcop}$ for moduli of degree $2d$ K3 surfaces:

\begin{align*}
R_{\rcop} \definedas  \sum_{i=1}^{n_d} R_i \in |n_d L|
.\end{align*}

where $R_i$ runs over all irreducible rational curves in the linear system $|L|$ of the polarization and $n_d$ is given by the Yau–Zaslow formula ([@AE23, Thm. 10.2]). In @AE23, $R_{\rcop}$ is shown to be recognizable for all $d$, so there exists a canonical semifan $\mcf^{\rcop}$ with

\begin{align*}
\semitorcpt{F_{2d}} \cong \ksbacpt{F_{2d}}
.
.\end{align*}

In degree $2$ the semifan that is computed is the one attached to the ramification divisor $R_\iota \in |3L|$, and it is not a fan: it is the generalized Coxeter semifan for the split $I = \{0,\ldots,17\}$, $J = \{18,\ldots,23\}$ of the twenty-four roots of $\bar T = H \oplus E_8^2 \oplus A_1$ ([@AET23, §4D and Prop. 4.17, printed p. 27]), so it coarsens the Coxeter fan ([@AET23, Thm. 1.2, printed p. 3]; [@AET23, Thm. 8.2, printed p. 50]), and its maximal cone has infinitely many faces and an infinite stabilizer ([@AET23], printed p. 27).
For elliptic K3 surfaces with divisor $s + \Sum_{i=1}^{24} f_i$, the semifan is in fact a fan, which refines the Coxeter fan ([@ABE22], Intro., Thm. 1.2).
The semifan of a recognizable divisor is described, for every recognizable divisor, by the stratum function: its cones are the sets of monodromy invariants carrying a fixed combinatorial type, and the normalization of the KSBA compactification is the semitoroidal compactification for that semifan ([@AE23], Thm. 9.3 with Def. 8.12, and Cor. 8.13, quoted in the proof of [@AE22], Prop. 8.1, printed p. 41).
It is the generalized Coxeter semifan of the boundary diagram only under the further hypothesis that it coarsens the Coxeter semifan, which is the case in the three compactifications above: then its maximal cones are the $W$-translates of $L = \bigcup_{h \in W_J} h(\thecone{C})$, where $J$ is the set of irrelevant roots, its remaining cones are the images of the faces not cut out by irrelevant mirrors, and its cones are indexed by the relevant content ([@AET23], Def. 4.16 and Prop. 4.17, printed pp. 26--27, Cor. 4.18 and Rem. 4.19, printed p. 27; [@AE22], Def. 9.1 and Def. 9.3, printed p. 53, Def. 9.5, printed p. 54, Rem. 9.11, printed p. 57; [@AEGS25], §5.2, printed p. 610).
That hypothesis can fail: for $s + m\sum_{i=1}^{24} f_i$ the semifan is a strict refinement of the Coxeter fan, subdividing each Coxeter chamber by the hyperplanes $\beta_L^\perp, \gamma_L^\perp, \beta_R^\perp, \gamma_R^\perp$, and the four vectors have squares $\beta_L^2 \le -8$ and $\gamma_L^2 \in \{-4,-6\}$, so none is a multiple of a root ([@ABE22], Intro., Thm. 1.2 and §4C, printed p. 14). That divisor is not known to be recognizable, so this alone exhibits no recognizable divisor failing the coarsening hypothesis.
That a recognizable divisor does fail it is @lem:rcop-refinement-criterion: the rational-curve divisor $R_{\rcop}$ on $F_2$ is recognizable ([@AE23], Thm. 10.11, printed p. 36), and at the unique $0$-cusp of $F_2$ its semifan has a cone that is not a union of cones of the Coxeter semifan, because the restriction of the semifan to the unigonal hyperplane is the fan of [@ABE22], §4C, printed p. 14 ([@AE23], Thm. 10.16, printed p. 38), and neither of the two hyperplanes by which that fan cuts the chamber is a mirror trace. Consequently the universal family of stable pairs $(X,\epsilon R_{\rcop})$ does not extend over $\overline F_2^{\mcf^{\mathrm{cox}}}$ (@prop:semifan-coarsening-extension). For $d\ge2$ the explicit description is open in the literature: [@AE23, Intro., printed p. 3] states that "we have no explicit description, because the structure of a hypothetical 'tropical K3-rational curves pair' $(B,R^{\mathrm{rc}}_{\mathrm{trop}})$ is unknown", and calls such a description "an interesting open question"; what is known beyond $d=1$ is the constraint of @lem:generalized-unigonal-constraint, which by @lem:cusp-census and @lem:k-one-two-sharp forces its hypothesis $(\mathrm H_p)$ to fail at every cusp with $p_*>1$ except the unit classes of $F_{N^2}$ and $F_{2N^2}$, $N\ge2$, so that $(W)$ there is decided conditionally and open only at those classes; no cone of $\mcf_{\rcop}$ is recorded in any source read: [@AE22] computes the stable limits of the pairs $(X,\epsilon C_g)$ for the component $C_g$ of genus $g\ge2$ of the fixed locus, and [@AET23] those of the pairs $(X,\eps R)$ for the ramification divisor $R\in|3L|$; neither computes those of $(X,\epsilon R_{\rcop})$.
Our work in @AEGS25 relies on the fact that recognizability was proved for ramification loci of non-symplectic automorphisms in @AE22, and explicit constructions of the corresponding semifans are provided.
:::

#### Generalized Coxeter Semifans and Relevant Roots

::: {.definition #def:relevant-irrelevant title="Relevant and irrelevant roots"}
Let $\bdlattice{T}{\eta}$ be the boundary lattice of signature $(1, n-1)$ for a $0$-cusp $\eta$, with stable reflection group $W = W(\Gamma_\eta)$, simple root system $\Phi = \Phi(\Gamma_\eta)$, and fundamental chamber $\thecone{C} = \thecone{C}_\eta$.
The Coxeter diagram is $G = G(\Gamma_\eta)$.
A partition $\Phi = \Phi^{\relevant} \sqcup \Phi^{\irrelevant}$ into *relevant* and *irrelevant* simple roots is defined as follows:

- The roots in $\Phi^{\irrelevant}$ (the *irrelevant roots*) are those for which, in every Kulikov model over the cusp $\eta$, the faces of $\thecone{C}$ defined using only mirrors from $\Phi^{\irrelevant}$ correspond to strata that are contracted in the KSBA stable model over $\eta$.

- The *relevant roots* are those in $\Phi^{\relevant} = \Phi \sm \Phi^{\irrelevant}$.

:::

::: {.definition #def:generalized-coxeter-semifan-aet23-def-4-16 title="Generalized Coxeter Semifan [@AET23, Def. 4.16]"}
Fix a partition $\Phi = \Phi^{\irrelevant} \sqcup \Phi^{\relevant}$.
Let $W^{\irrelevant} = \langle w_\alpha \st \alpha \in \Phi^{\irrelevant} \rangle \subset W$ denote the reflection subgroup generated by reflections in the irrelevant roots.
The corresponding generalized chamber is
$$
\thecone{L} = \bigcup_{h \in W^{\irrelevant}} h(\thecone{C})
$$
The corresponding *generalized Coxeter semifan* $\mcf_{\generic}$ is the semifan whose maximal cones are $g(\thecone{C}_{\generic} )$ for $g \in W$, with faces given by all intersections of maximal cones not contained in any wall $\alpha^\perp$ for $\alpha \in \Phi^{\relevant}$.
:::

::: {.remark #rmk:300-semitoroidal-3}
Passing from the Coxeter fan to the generalized Coxeter semifan corresponds to deleting nodes of $G(\Gamma_\eta)$ representing the irrelevant roots: walls $\alpha^\perp$ for $\alpha \in \Phi^{\irrelevant}$ are omitted, so maximal cones become unions of Weyl chambers glued along these "inactive mirrors".
If $\Phi^{\irrelevant} = \varnothing$, this recovers the Coxeter fan, while if $\Phi^{\relevant} = \varnothing$, there is a single chamber and this recovers the Baily–Borel fan.
Moreover, if $|W^{\irrelevant}| = \infty$, the resulting semifan is not locally finite, and the compactification is strictly semitoroidal.
Crossing a relevant wall $\alpha^\perp$ corresponds to a birational transformation -- such as a flip, flop, or divisorial contraction -- between KSBA stable models.
The chambers cut out by relevant walls in $\thecone{C}$ correspond to regions where the combinatorial type of Kulikov (and hence stable) models remains constant.
:::

#### Generalized Coxeter compactifications

We thus obtain a natural, purely combinatorial way to interpolate between the maximal and minimal compactifications of $\FG$, which can be encoded in a single combinatorial object that we now describe.

::: {.definition #def:semifanposet title="{The semifan poset of a cone}"}
Let $V$ be a real finite-dimensional vector space and $\thecone{C} \subset V$ an open convex cone.
The *semifan poset* $\mathrm{SFan}(\thecone{C})$ is the set of all semifans in $\thecone{C}$, partially ordered by refinement: $\mcf \leq \mcf'$ if every cone of $\mcf$ is contained in a cone of $\mcf'$.
The maximal (finest) and minimal (coarsest) elements correspond to the finest locally polyhedral subdivision and the single full cone, respectively.
:::

::: {.definition #def:semitoroidalposet title="{The semitoroidal compactification poset}"}
The *semitoroidal compactification poset* $\theposet{S}_\Gamma$ of $\FG$ is the set of isomorphism classes of semitoroidal compactifications $\semitorcpt{\FG, \semitorfan}$ constructed from compatible systems of $\Gamma$-admissible semifans $\semitorfan$ ranging over the cusps $I$ of $\bbcpt{\FG}$.
$\theposet{S}_\Gamma$ is partially ordered: $\semifancpt{\FG}{ \semitorfan } \leq \semifancpt{\FG}{ \semifans{G} }$ if $\semifan{F}_I$ refines $\semifan{G}_I$ for all $I$.
This order is reversed under induced morphisms, i.e., coarser semifans yield "smaller" compactifications.
The maximal element corresponds to the maximal toroidal compactification; the minimal to the Baily–Borel compactification.
:::

::: {.definition #def:coxetersemiposet title="{The Coxeter semitoroidal compactification poset}"}
For each $0$-cusp $\eta$ of $\bbcpt{\FG}$, let $G(\Gamma_\eta)$ be the stable Coxeter diagram, and $\theposet{P}_{G(\Gamma_\eta)}$ the poset of subdiagrams under inclusion.
Define the *Coxeter semitoroidal compactification poset* of $\FG$ as the coproduct poset
$$
\theposet{P}_\Gamma \definedas  \coprod_{\eta \in \bd\bbcpt{\FG}} \theposet{P}_{G(\Gamma_\eta)}
.$$
An element $(D_\eta) \in \theposet{P}_\Gamma$ specifies, for each $0$-cusp, a subdiagram $D_\eta \subset G(\Gamma_\eta)$ and thus a set of irrelevant roots at each cusp.
:::

::: {.proposition #prop:coxsemiposetmap title="{Coxeter semifan system and main identification}"}
There is a canonical poset morphism $\Psi\colon \theposet{P}_\Gamma \too \theposet{S}_\Gamma$ which sends a tuple $(D_\eta)$ of subdiagrams, one for each $0$-cusp $\eta$, to the induced semitoroidal compactification, constructed by gluing together maximal cones of generalized Coxeter semifans (as in @def:coxetersemiposet) along all omitted walls, corresponding to the nodes omitted in $D_\eta$.
The maximal element of $\theposet{P}_\Gamma$, where no nodes are omitted, corresponds to the Coxeter fan and thus the toroidal compactification.
The minimal element, where all nodes are omitted at each cusp, corresponds to the Baily–Borel fan $\BBfan$ and thus $\bbcpt{\FG}$.
Morphisms in $\theposet{P}_\Gamma$ corresponding to deleting more nodes correspond to coarsenings of the semifans and thus to proper birational morphisms between the corresponding semitoroidal compactifications.
:::

::: {.proof}

Omitting walls from the Coxeter fan leaves the same data as a fan, with the cones that survive still meeting in common faces; what can fail after the omission is rational polyhedrality of the cones, and that is exactly what a semifan allows (@def:semitoroidal-compactification).
So a tuple $(D_\eta)$ determines a semifan $\semifan{F}(D)$ at each $0$-cusp, and these form a compatible system because they are cut out of one global fan.
Inclusion of subdiagrams corresponds to omitting fewer walls, hence to refinement of semifans, and refinement gives the morphisms of @prop:coxsemiposetmap's third sentence; the tuple with no node omitted reproduces the Coxeter fan, and the tuple with all nodes omitted gives the Baily--Borel fan $\BBfan$.
:::

::: {.remark #rmk:300-semitoroidal-4}
The poset $\theposet{S}_\Gamma$ of semitoroidal compactifications organizes all normal compactifications arising from systems of $\Gamma$-admissible semifans over the boundary strata of $\FG$.
The Coxeter semitoroidal subposet $\theposet{P}_\Gamma$ parameterizes those compactifications obtained as Coxeter-type (generalized Coxeter semifan) coarsenings of local reflection decompositions, and is canonically identified with the product of subdiagram posets at all $0$-cusps.
The product $\theposet{P}_\Gamma$ thus parameterizes exactly the semitoroidal compactifications of $\FG$ arising from generalized Coxeter semifans, distinguished in the full semitoroidal poset $\theposet{S}_\Gamma$.
Note that the latter may contain other compactifications, and the author is not aware of any choices of $\FG$ for which $\Psi$ is known to be surjective or bijective.
:::
