Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-local-objects-and-induced-2fibres`: item 3 corrected to a conditional statement

The review of `7969326047bec3ee7c4182660712a7efbffea72f` found one blocking defect: item 3 inferred
$(S\to B,q,\iota,h_S)\in\mathcal K_2(B)$ from $q^*h_S=h$ and the degree-two conditions, whereas
`def:coble-family-degree-two` also requires $S\to B\in\mathcal C(B)$ with the Coble-family and
relative canonical conditions, the finite locally free double-cover structure, and the numerical
conditions on that actual family. A categorical quotient and the relation supply none of those. The
conditional route is taken.

**What item 3 now says.**

- *Necessary.* Every object of $\mathfrak R_2$ whose underlying surface family is the constructed $X$
  has an underlying $\mathcal K_2$-object $Y=(S\to B,q,\iota,h_S)$, and by
  `def:resolved-coble-cover-tuple` its class $h$ equals $q^*h_S$; so a class $h_S$ with $q^*h_S=h$ is
  necessary. Necessity is all that this gives.
- *What would be sufficient, and is not proved.* Hypotheses (i) $S\to B$ a Coble family in the sense
  of `def:coble-surface-family` — smooth, proper, of finite presentation, with the relative canonical
  conditions; (ii) $q:X\to S$ finite locally free of degree two; (iii) $h_S$ with $q^*h_S=h$, nef
  fibrewise, $h_b^2=2$, $h_b\cdot K_{S_b}=0$. Under (i)–(iii) the quotient data is an object of
  $\mathcal K_2(B)$ and $(Y,j,c)$ one of $\mathfrak R_2$ over it.
- *Not established.* None of (i)–(iii) holds for the constructed quotient: item 4 of
  `thm:presented-universal-family` does not prove the descent of $h$, item 7 lists flatness and
  projectivity of $S\to V^\circ$ among the unproved statements, and neither the finite locally free
  structure of $q$ over a general base nor the Coble-family conditions for $S\to B$ is established.
- *Consequence.* The relation is necessary, not sufficient: it yields neither the target object nor
  the local object, and reduces no general-base obligation by itself. What is missing is the
  conjunction (i)–(iii), of which the descent of $h$ is only the Picard-theoretic part.

Item 4 now states that item 3 is conditional throughout and claims neither an equivalence, nor that
the descent of $h$ is the whole of what is missing, nor any part of the essential image. The four
scope sentences are updated to the same effect.

Retained as accepted: the section automorphism computation with its index, the Isom torsors between
sections, and the rest of the section criterion of `prop:enriched-essential-image-sections` — all
unchanged. All larger obligations stay open, and no gerbe, cohomological, atlas, quotient or wall
statement is made.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic.
