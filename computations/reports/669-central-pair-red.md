# Cusp 245: central-pair regression at e83f0a3417

Accepted central facts: $K_Z+D\equiv 0$ and $\deg(L|_D)>0$.
The published proof at e83f0a3417 asserts $K_Z\equiv 0$ in step <1>1 of
`prop:cusp2-245-central-section-ring`. These classes would give

$$D=(K_Z+D)-K_Z\equiv 0.$$

Restriction to the conductor then gives $0=\deg(L|_D)>0$, a contradiction.
This is the mathematical red proof against the unmodified published text; no
source edits or computational substitutions are used.

A further citation-scope check is also recorded. Fujino, Definition 2.3, requires
that the support of the boundary divisor contain no irreducible component of the
conductor. Thus $(Z,D)$ itself cannot be used as the input pair. The repaired
argument must work on the total klt quotient and then restrict it to the central
fibre.
