I found these likely semantic mixtures:

| Page | Why it looks mixed | Natural split |
|---|---|---|
| `coble/heegner-report/coble-heegner-research-report.md` | A 3,000-line research report combines terminology, literature background, definitions, proved results, computations, open problems, status ledgers, strategy proposals, and appendices. For example, background begins at lines 58–189, formal moduli results at 965–1229, target problems at 1933–2173, and strategy/status material at 2174–3163. | Separate reference/background, direct Coble geometry, arithmetic/cusps, stable-limit program, and research status. |
| `calculus-on-schemes.md` | The preliminary section mixes scheme theory, topology, complex analysis, monodromy, and algebraic groups (lines 7–92) before the calculus proper. Later sections combine algebraic differentials, smooth differential geometry, complex structures, holomorphic bundles, Hermitian metrics, and Kähler geometry. | Move general definitions to a foundations/reference page; retain differential calculus, complex structures, and Hermitian/Kähler geometry as separate pages. |
| `coble/lattices-and-moduli/moduli-construction.md` | It combines GIT and Horikawa constructions, period-domain definitions, sextic-family construction, moduli-stack semantics, quotient presentations, monodromy, and Torelli arguments. The quotient-stack/monodromy material begins only at line 2393. | Split geometric/moduli constructions from family bases and from stack/monodromy/Torelli results. |
| `symmetric-spaces-and-period-domains.md` | Classical groups, homogeneous spaces, Grassmannians, matrix models, Hermitian domains, Siegel space, Hodge structures, arithmetic quotients, Shimura data, and Dynkin diagrams are all collected together. | Split Lie-group/symmetric-space foundations from period domains and arithmetic boundary theory. This is broad but still reasonably coherent. |
| `coble/compactifications/toroidal-and-semitoroidal.md` | It covers toroidal, semitoroidal, Coxeter semifan, KSBA, Looijenga, and recognizable-divisor theories. | Probably split general compactification theory from recognizable divisors; the current page remains thematically related. |

**Strongest restructuring candidates:** the Heegner research report, `calculus-on-schemes.md`, and `moduli-construction.md`.

By contrast, `coble/computations/discriminant-form-descent.md` is heterogeneous in block type but semantically cohesive: its definitions, lemmas, orbit formulas, flag incidence, and congruence results all develop one descent mechanism.
