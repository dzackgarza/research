# research-665: presentation identification, now decided on complex points

Run `66ee7d70`, work unit `research-665-presentation-identification`. The determination is
**essential surjectivity is false already on complex points**, by
`thm:presentation-fails-on-complex-points` on
`writing/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md`. The invariant
and every clause check are on the page; this file only records what the checks did.

## Real objects and invariants

On $W=\mathbb P^1_x\times\mathbb P^1_y$, set
$$f=x^2+y^2+x^4+y^4+x^4y^4,$$
and let $X^\sharp$ be the $A_1$ double cover with $z^2=f$. Let $c:X\to X^\sharp$ be the minimal
resolution, $\iota:(x,y,z)\mapsto(-x,-y,-z)$, and $k:(x,y,z)\mapsto(-x,y,z)$.

The proof on the page checks:

1. $f_x=2x(1+2x^2+2x^2y^4)$, $f_y=2y(1+2y^2+2x^4y^2)$ and the origin's Hessian
   $(f_{xx},f_{yy},f_{xy})=(2,2,0)$. With $v=x^{-1}$, $w=y^{-1}$, the boundary forms are
   $$v^4f(v^{-1},y)=1+y^4+v^2+v^4(y^2+y^4),\qquad w^4f(x,w^{-1})=1+x^4+w^2+w^4(x^2+x^4),$$
   and
   $$v^4w^4f(v^{-1},w^{-1})=1+v^4+w^4+v^2w^4+v^4w^2.$$
   Their fourth derivatives are nonzero on their zeros; the last expression has value $1$ at $(0,0)$.
   This proves exactly one ordinary node at $(0,0)$, and the other three sign-fixed corners off the
   branch.
2. $k\iota=\iota k$, the action descends through the same $A_1$ contraction, it preserves
   $h=c^*A$ by the section-ring description, and preserves $h_S$ via relative Picard injectivity.
   The fixed base loci $x=0$ and $x=\infty$ provide nonempty smooth divisorial fixed loci, whose
   local $(+1,-1)$ tangents make $k$ antisymplectic; no free/empty fixed-locus issue arises.
3. Quotient algebra: with $u=x^2$ and $Q=\mathbb P^1_u\times\mathbb P^1_y$,
   $F=u+y^2+u^2+y^4+u^2y^4$, the invariant algebra is
   $\mathcal O_Q[z]/(z^2-F)=\mathcal O_Q\oplus\mathcal O_Q(-1,-2)$.
   This gives $Z_k=\operatorname{Spec}(\mathcal O_Q\oplus\mathcal O_Q(-1,-2))$, so
   $K_{Z_k}=\pi^*(K_Q\otimes\mathcal O_Q(1,2))=\pi^*\mathcal O_Q(-1,0)$ and
   $\boxed{K_{Z_k}^2=0}$.
4. Presented del Pezzo quotients have canonical square $8$. A complete-tuple isomorphism would
   identify that quotient square, so this is impossible, also after any nonempty fppf base change.

The proof also checks the quotient branch's smoothness: at $(0,0)$, $F_u=1$; at $y=0$, $F=u(1+u)$
with nonzero derivative at either zero; for $y\ne0$, $F_y=2y(1+2y^2+2u^2y^2)$ and the other
derivative force $u(1+y^4)=y^2(1+u^2)=-1/2$. With $a=u$ and $b=y^2$, the alternatives
$ab=1$ give $F=-5/4\neq0$, while $a=b$ gives $F=a(a+3/2)\neq0$ (because $a=-3/2$ violates
$a^3+a=-1/2$). The same boundary normals are used and have simple zeros.

## What this does and does not change

The labelled reconstruction, marked transfer and full-arrow comparison all remain unchanged:
those choose or compare presented objects. The example adds an *enhancement* admitted by
`def:resolved-coble-cover-tuple` without being in the presented image, so essential surjectivity is
properly false. It is not offered as a counterexample to the marked transfer: that transfer never
claimed every tuple was its own presentation. The extra second involution is not identified by the
assumed standard $\tau$, as the quotient canonical square shows.

`thm:atlas-inputs-for-the-presented-locus(4)` therefore says the presentation question is decided
negatively, and clarifies that relative generation was a condition of its particular section-ring
route, not a universal atlas prerequisite. The all-isomorphism target's presentation item is aligned
as well. On smoothness: if established, the map can at most be an open presentation of the full
presented subcategory, not an atlas of $\mathfrak F_{\mathrm{all}}$; a genuinely separate atlas of the
whole target would need a different construction, and none is asserted.

`T(Y)` in `prop:second-involution-fibre` stays exactly the presented one-node enhancements and is
not the set of all enrichments satisfying the broader tuple definition.

The withdrawn minimality reduction, Hirzebruch $K^2=8$ rank-two shortcut, genus-9 alternative and
disconnected-genus search are not reintroduced. Essential surjectivity over an arbitrary locally
Noetherian base is no longer open as stated: it is false even at a point.

## Focused check

`python3 scripts/docs_check.py --source` matches the sorted base worktree at `eceb9a8da6` except for
the line number of the pre-existing dangling `@prob:projective-coverage` reference; it introduces no
new finding. The four touched pages each render with exit 0, no undefined macro and no math input
error.


## Boundary and fibre corrections (issue comment 7412057625)

The counterexample, including $K_{Z_k}^2=0$ against the presented $8$, is retained. The boundary
forms are now the exact normalized equations checked in the checks record:
$$v^4f(v^{-1},y)=1+y^4+v^2+v^4(y^2+y^4),\quad
w^4f(x,w^{-1})=1+x^4+w^2+w^4(x^2+x^4),$$
and for the quotient
$$v^2F(v^{-1},y)=1+y^4+v+v^2(y^2+y^4),\quad
w^4F(u,w^{-1})=1+u^2+w^2+w^4(u+u^2).$$
The simultaneous-infinity forms are in the same file. Evaluating at the boundary gives $1+y^4$,
$1+x^4$ and $1+u^2$ with simple zeros, and value $1$ at the double-infinity corner; the origin's
ordinary $A_1$ node and the quotient computation are unchanged.

The explicit pointwise object now also proves that **two complete enhancements over one $Y$ can be
nonisomorphic**, with squares $0$ and $8$, so the complete fibre at that point need not be connected.
Accordingly the published propositions call the singleton criterion and the displayed index only
those of the *presented enhancement subset*. They do not assert a full count, full stabilizers or
connectedness of the wider set. `prop:enriched-essential-image-sections(3)` is explicitly
nonempty-but-not-connected, and the wider classification and stabilizers remain open obligations
rather than being suppressed to retain an old global index. The accepted marked transfer and
full-arrow comparison are not modified.

## Final residual corrections on subgroup indices and the fibre set

The simultaneous-infinity error in the proof is now corrected to
$$v^4w^4f(v^{-1},w^{-1})=1+v^4+w^4+v^2w^4+v^4w^2.$$
The same correction has been made in the body of this report, so the cited proof and recorded formula
agree. The node and canonical-square obstruction remain exactly as before.

For a presented one-node enhancement, the comparison calculation is an index **of a subgroup**:
$$[\Aut(Y_b):\im(\Aut(\xi_b)\to\Aut(Y_b))]=|T(Y_b)|,\qquad
|\im(\Aut(\xi_b)\to\Aut(Y_b))|={|\Aut(Y_b)|\over|T(Y_b)|}.$$
It is not an index "in the set of enhancements". Outside that component there is no claimed
complete classification or stabilizer formula. The explicit reason broader lifting fails is included
in the page proof: $\sigma=(y,x,z)$ preserves the symmetric base cover but
$\sigma k\sigma^{-1}=(x,-y,z)\neq k=(-x,y,z)$, even though $|T(Y)|=1$ by
`prop:second-involution-fibre(3)`. That $\sigma$ therefore does not lift to the $k$-tuple.

`prop:general-base-local-objects(4)` now also says only
$T(Y_b)=\mathcal J_{Y,\mathrm{pres}}(b)\subseteq\mathcal J_Y(b)$, introducing
$\mathcal J_{Y,\mathrm{pres}}$ by that name for the narrower presented subfunctor. Since
$\mathcal J_Y$ is defined by all pairs $(j,c)$ satisfying `def:resolved-coble-cover-tuple`, it can
contain more than the presented subset and is not identified with it.
