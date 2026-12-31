### Anticanonical Pairs and Kulikov Models

#### Charge

The components of certain singular fibers in degenerations are naturally described as log Calabi–Yau surfaces, also known as anticanonical pairs.

::: {.definition title="Anticanonical Pairs" #def:anticanonical-pairs}
Let $V$ be a smooth projective rational surface, and let $D = \sum_j D_j$ be a reduced divisor on $V$ that is either a smooth elliptic curve or a nodal cycle of rational curves (including an irreducible nodal rational curve).
The pair $(V, D)$ is called an *anticanonical pair* if the log canonical divisor is $\QQ$-linearly trivial:

\begin{align*}
K_V + D \sim_{\QQ} 0.
.\end{align*}

Such pairs are also called *log Calabi-Yau surfaces*. If $V$ is a toric surface and $D = \partial V$ is its toric boundary divisor, $(V, D)$ is called a *toric anticanonical pair*. Common examples include pairs where $D$ is a smooth elliptic curve, a cycle of $n \ge 2$ smooth rational curves, or an irreducible rational nodal curve.
For a classification of exceptional cases, see [@GHK15, Lem. 4.2].
The following is a numerical invariant that measures the deviation of an anticanonical pair from being toric.
:::

::: {.definition title="Charge of an Anticanonical Pair" #def:charge-anticanonical-pair}
Let $(V, D = \sum_j D_j)$ be an anticanonical pair.
For the complex rational pairs considered here, define the *charge* as the topological Euler characteristic of the complement. This extends the rational-cycle definition of Friedman and Miranda [@FM83, Def. 3.1] to the smooth elliptic boundary:

\begin{align*}
Q(V, D) \definedas \chi_{\mathrm{top}}(V\setminus D) = 12 - D^2 - \chi_{\mathrm{top}}(D).
.\end{align*}

The equality follows from additivity of the Euler characteristic and Noether's formula, since $V$ is rational and $D^2=K_V^2$. For a rational-cycle boundary, nonnegativity and the characterization of charge zero by toricity are [@FM83, Lem. 3.5; @Fri15, Lem. 2.7]. For a smooth elliptic boundary, $\chi_{\mathrm{top}}(D)=0$ and $K_V^2\leq 9$ (contract to a minimal rational surface), so the charge is at least $3$.
:::

The following formulas use $\chi_{\mathrm{top}}(D)=n$ for a cycle of $n$ rational curves (including the nodal one-component case), and $D^2=\sum_jD_j^2+2n$ for $n\geq2$.

::: {.definition title="Alternative Formulas for Charge" #def:charge-alt-formulas}
Let $(V, D)$ be an anticanonical pair.
If $D = \sum_j D_j$ is a nodal cycle of $n \ge 2$ rational components, the charge is $Q(V, D) = 12 + \sum_j (-D_j^2 - 3)$.
If $D$ is an irreducible nodal curve, the charge is $Q(V, D) = 11 - D^2$ [@FM83, Def. 3.1].
If $D$ is a smooth elliptic curve, the charge is $Q(V,D)=12-D^2$.
:::

#### Toric Models and Blowups

For rational-cycle anticanonical pairs, toric models use two fundamental types of birational modifications.

::: {.definition title="Corner and Interior Blowups" #def:corner-interior-blowups}
Let $(V, D)$ be an anticanonical pair.

- A *corner blowup* is the blowup of $V$ at a node of $D$.
  If $\pi: V' \to V$ is such a blowup and $D'$ is the reduced total transform of $D$, then $(V', D')$ is an anticanonical pair with its charge preserved: $Q(V', D') = Q(V, D)$.

- An *interior blowup* is the blowup of $V$ at a smooth point of a component of $D$.
  If $D''$ is the strict transform of $D$ (excluding the exceptional divisor), then $(V'', D'')$ is an anticanonical pair whose charge increases by one: $Q(V'', D'') = Q(V, D) + 1$. At a smooth boundary point, $K_{V''}=\pi^*K_V+E$ and $D''=\pi^*D-E$, so $K_{V''}+D''=\pi^*(K_V+D)$. Including $E$ would destroy this identity. The corresponding rational-cycle blowup formulas are [@FM83, Lem. 3.3].
:::

For a rational-cycle pair $(V,D)$, Gross, Hacking and Keel prove that after corner blowups $(V',D')\to(V,D)$ the resulting pair admits a toric model $(V',D')\to(\bar V,\bar D)$ contracting curves from interior blowups, with boundary isomorphism (Mirror symmetry for log Calabi–Yau surfaces I, [Prop. 1.3](https://arxiv.org/abs/1106.4977)). This is a two-arrow diagram, not a claim that $(V,D)$ itself is obtained from a toric pair by blowups alone. It does not apply to the smooth elliptic boundary.
For Type III K3 degenerations the rational-cycle charges satisfy the conservation law of Friedman and Miranda.

::: {.theorem title="Friedman–Miranda Charge Theorem for Type $\III$ Degenerations" #thm:friedman-morrison-charge}
Let $\mcx \to \Delta$ be a Type $\III$ Kulikov degeneration of K3 surfaces, with $\mcx_0 = \bigcup_{i=1}^n V_i$.
For each component $V_i$, let $\widetilde V_i$ be its normalization and $\widetilde D_i$ the reduced inverse image of the double locus on that normalization. Then $(\widetilde V_i,\widetilde D_i)$ is a rational-cycle anticanonical pair. In the simple normal crossings case these are the components and their double-curve boundaries themselves.
Then the sum of the charges of these pairs is constant:

\begin{align*}
\sum_{i=1}^n Q(\widetilde V_i, \widetilde D_i) = 24.
.\end{align*}

This imposes the constraint that at most 24 of the components $V_i$ can be non-toric, as toric pairs contribute zero to the sum.
This is Friedman–Miranda, [@FM83, Prop. 3.7, pp. 195–196].
:::

::: {.proof}

Friedman and Miranda prove the identity in [@FM83, Prop. 3.7], using the triple-point formula and the incidence and Euler relations on the dual sphere. By their Lemma 3.5 and [@Fri15, Lem. 2.7], the non-toric normalized pairs are exactly those with positive integer charge, hence there are at most $24$ of them.
:::

::: {.remark #rmk:400-acp-charge}
The conservation property constrains the possible combinatorial types of $\mcx_0$s and ensures that the total complexity of a degeneration, as measured by the charge, remains constant across the moduli space.
The charge identity alone does not establish a comparison of KSBA and Baily–Borel compactifications; such a comparison requires the geometric and period-map results of the subsequent construction.
:::
