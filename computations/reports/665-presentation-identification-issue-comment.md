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

### Boundary and fibre corrections (issue comment 7412057625)

The counterexample and its canonical-square obstruction stay intact. The normalized equations are in
the verified form
$$v^4f(v^{-1},y)=1+y^4+v^2+v^4(y^2+y^4),\qquad
w^4f(x,w^{-1})=1+x^4+w^2+w^4(x^2+x^4),$$
and for the quotient branch
$$v^2F(v^{-1},y)=1+y^4+v+v^2(y^2+y^4),\qquad
w^4F(u,w^{-1})=1+u^2+w^2+w^4(u+u^2),$$
together with the two simultaneous-infinity formulas published in the checks record. These were
expanded directly from $f$ and $F$ and verify $1+y^4$, $1+x^4$, $1+u^2$ with simple zeros on the
relevant boundaries, and value $1$ at the double-infinity corner.

The fibre statements are also narrowed honestly to the *presented enhancement component*, never to a
complete enhancement classification. In particular there are at least two non-isomorphic enhancements
over one $Y$, with quotient squares $8$ and $0$, so the complete fibre need not be connected; $T(Y)$ is
only the presented subset and $|T|$ is not a count of all enrichments. `prop:enriched-forgetful-two-fibres`,
`prop:enriched-essential-image-sections(3)`, `prop:enriched-two-fibres-over-a-base(1)` and
`thm:unmarked-essential-image-and-two-fibres` now say exactly that, retaining the accepted
presented-component automorphism and index calculations while putting the broader stabilizers back
among the open obligations.

### Residual repairs on issue comment 7412800068

The simultaneous-infinity normalization in the proof is now the verified
$$v^4w^4f(v^{-1},w^{-1})=1+v^4+w^4+v^2w^4+v^4w^2$$
rather than the earlier form $1+v^2w^2+v^2w^4+v^4w^4$; the report has the same corrected identity.
The origin node and $K_{Z_k}^2=0$ are unchanged.

The stabilizer calculation now distinguishes an index in the underlying automorphism group from a
count of enhancements. Only in the presented one-node component:
$$[\Aut(Y_b):\im(\Aut(\xi_b)\to\Aut(Y_b))]=|T(Y_b)|,\qquad
|\im(\Aut(\xi_b)\to\Aut(Y_b))|={|\Aut(Y_b)|\over|T(Y_b)|}.$$
This is an index/order of a subgroup, not an index in the set of enhancements. The displayed proof
also gives the reason any full-lifting assertion would be false: $\sigma(x,y,z)=(y,x,z)$ preserves the
underlying cover but sends $k=(-x,y,z)$ to $(x,-y,z)\neq k$, although $|T(Y)|=1$ by
`prop:second-involution-fibre(3)`. Hence that $\sigma$ does not lift to the $k$-tuple, and full
lifting or global stabilizer formulas for nonpresented enhancements are not claimed.

Finally `prop:general-base-local-objects` now states exactly
$T(Y_b)=\mathcal J_{Y,\mathrm{pres}}(b)\subseteq\mathcal J_Y(b)$, with the narrower subfunctor
$\mathcal J_{Y,\mathrm{pres}}$ identified by name. It does not equate $\mathcal J_Y(b)$, which
quantifies over every enhancement in `def:resolved-coble-cover-tuple`, with the presented subset's $T$.

Checks: two touched pages render with `Output created`, exit 0 and no math error; `docs_check --source`
is verbatim identical to the clean base at `37624460` after sorting.
