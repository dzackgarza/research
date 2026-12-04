Intended comment for research#665 (the issue connector is read-only; the orchestrator posts it).

## `research-665-presentation-identification`: essential surjectivity is false on complex points

Run `66ee7d70`. `thm:presentation-fails-on-complex-points` and its full proof are now on the page,
with the scope items aligned. The earlier proposed invariant reductions are withdrawn, not re-used.

The object is a genuine enrichment of a presented one-node family:

- on $W=\mathbb P^1_x\times\mathbb P^1_y$, $f=x^2+y^2+x^4+y^4+x^4y^4$ has exactly one ordinary
  node at $(0,0)$, so the model belongs to the displayed one-node family; the other corners are off
  the branch;
- with $\iota(x,y,z)=(-x,-y,-z)$ and $k(x,y,z)=(-x,y,z)$, the related cover has $k\iota=\iota k$,
  antisymplectic $k$ with nonempty smooth divisorial fixed locus, $k^*h=h$, the same equivariant
  $A_1$ contraction and branch/class preservation -- all clauses of `def:resolved-coble-cover-tuple`.
- the quotient is explicitly $Z_k=\operatorname{Spec}_Q(\mathcal O_Q\oplus\mathcal O_Q(-1,-2))$ on
  $Q=\mathbb P^1_u\times\mathbb P^1_y$, $u=x^2$, with branch $w^2=u+y^2+u^2+y^4+u^2y^4$ smooth in
  every chart. Therefore $K_{Z_k}=\pi^*\mathcal O_Q(-1,0)$ and $K_{Z_k}^2=0$, whereas presented del
  Pezzo quotients have canonical square 8. Complete-tuple isomorphisms preserve the quotient and its
  canonical square, so there is no presented isomorphism, including over any nonempty fppf cover.

The proof on the page contains the partial-derivative checks, elimination of the branch's other affine
singular solutions, and the three boundary normalizations, as well as the invariant module
$\mathcal O_Q[z]/(z^2-F)$ with $k=+1$ on its principal summand and $-1$ on the complementary one.

Consequences: the presented quotient can at most be an open presentation of its full subcategory if
smoothness is established; never an atlas of $\mathfrak F_{\mathrm{all}}$. $T(Y)$ denotes only the
presented one-node enhancements, not all enrichments allowed by `def:resolved-coble-cover-tuple`.
This is consistent with `thm:B24` and the accepted marked transfer: those results concern labelled or
chosen presented tuples, not arbitrary enrichments.

Checks (`computations/reports/665-presentation-identification-checks-run.txt`): `docs_check` has no
new findings on any touched page; all four touched pages render with exit 0 and no math error. Larger
fppf comparison, excluded walls and full research#665 remain open.
