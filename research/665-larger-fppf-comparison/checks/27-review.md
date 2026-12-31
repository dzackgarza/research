# Independent review of a34fb4d3ee — direction A

**Verdict: MET.** I reviewed the literal definition, the full replacement theorem and proof, and the complete `ee6dc73b6a..a34fb4d3ee` diff under `writing/`. No source files were changed.

Let `F` denote `writing/coble/heegner-report/coble-heegner-research-report/direct-moduli-functors-arithmetic-groups-and-period-spaces.md` in the candidate worktree.

## (1) Canonical algebraic presentation: MET

The section-module calculation is internally consistent: `F:230-247` derives the ranks from the presented algebra; `F:249-260` uses maximal minors, not merely constant fibre rank, to obtain the split kernel/cokernel and the relative quadric. The fixed-section/blowup identity is proved scheme-theoretically at `F:264-284`. The normalized trace decomposition gives the canonical deck involution and contraction at `F:284-307`.

At `F:299-312`, the degree-one charts cover because their omitted locus is closed and is fibrewise empty for the presented section ring; on those charts degree-one sections trivialize $\mathcal O(1)$, and the finite map to $Q$ gives relative ampleness. This uses only the displayed fibrewise presentation and base change.

The nilpotent-sensitive steps are explicit: the trace-deck sign is exact by `F:313-317`; the fixed scheme is exactly the node section by `F:319-326`; the lift sign is exact by `F:328-337`; and the incidence $f(a)=0$ is in the base ring by `F:339-347`. Most importantly, `F:349-366` does **not** equate $X$ with the nonnormal raw fibre product: it proves the trace-zero line twist and identifies $X$ with the normalized pullback algebra. Base change and every underlying arrow are covered by `F:368-371`.

The literal $j=\iota$ case is retained and scoped at `F:198-204`; it is the $\tau$-summand at `F:421-438`, and the $j\ne\iota$ modification is stated explicitly.

## (2) Full enhancement scheme, fibres, arrows, centralizers: MET

`F:375-379` removes the contraction using its intrinsic section algebra. `F:381-407` normalizes the atlas and its arrows; `F:409-448` gives the complete equalizer model, including the fixed-divisor check and the converse for every allowed $j$. Descent and finiteness/unramifiedness are proved at `F:450-457`.

The framed 2-fibre is exactly the setoid at `F:459-466`. The arrow-lift condition is conjugation transport at `F:468-475`, and the enhanced automorphism sheaf is precisely the underlying centralizer at `F:477-491`. The fibre-count distinction for $C_2,C_2^2,C_4,D_8$ at `F:493-505` agrees with direct enumeration of square-one elements: $2,4,2,6$, including $\iota$.

## (3) Essential image and clopen component: MET

`F:509-514` proves both inclusions for the exact essential image. The explicit family at `F:516-539` shows why the full scheme need not be flat and independently retains a nonpresented enhancement. `F:541-547` uses separated + unramified to make the canonical section open and closed, without asserting flatness, connectedness, or exhaustiveness of the presented component. The downstream formulation in `writing/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md:455-490` says atlas only of that component, not of $\mathfrak F_{\mathrm{all}}$.

## (4) Downstream open-status scope: MET

The changed pages no longer call the solved on-locus items open, while preserving the excluded-wall/off-locus/further-forgetful problems: `direct-coble-geometry.md:540-556`, `proof-strategies-and-research-programs.md:104-116` (same report subdirectory), and `writing/open-questions.md:51`. `F:18`, `F:31-33`, and `F:64-65` likewise preserve the further comparisons. No changed page claims all enhancements are presented or that the complete enhancement scheme is flat/connected.
# Second-pass review: exact-image converse and repair

## Literal `a34fb4d3ee`: NOT MET on acceptance item (3) only

My first-pass MET verdict on item (3) is withdrawn. The first precise gap is `writing/coble/heegner-report/coble-heegner-research-report/direct-moduli-functors-arithmetic-groups-and-period-spaces.md:511-514` at `a34fb4d3ee`. It starts with *any* literal allowed enhancement and cites `thm:direct-projective-essential-image(1)` to put its underlying fibre in $O$. But `direct-coble-geometry.md:172-187` defines the source of that theorem using resolved one-node invariant $(4,4)$ tuples, and its proof chooses such a tuple only after assuming period $O$. It therefore supplies the forward inclusion, not the converse for an arbitrary nonpresented $j$ or for $j=\iota$. The same unsupported converse was repeated at `a34` lines 26, 30, 41 and 611.

The checks for items (1), (2) and (4) in `review.md` stand. No counterexample to the desired implication is asserted; the defect is a missing proof.

## Smallest repair and independent verification

The repair now visible in the shared worktree (HEAD `4a0ef2ae1d2c`, with uncommitted changes, hence **not** part of `a34`) adds `lem:literal-tuple-underlying-presentation` at `direct-moduli-functors-arithmetic-groups-and-period-spaces.md:20-59` and uses it at lines 67, 71, 80, 89, 93, 552 and 650. I checked its argument independently. It is sufficient and closes exactly the missing implication.

1. **Complete system.** Let $H=q^*h_S$ on a complex fibre. The allowed contraction alone makes $H$ big and nef, of square four, with only $E=\Fix(\iota)$ as an $H$-null curve; no presentation property of $j$ is used. Big-and-nef vanishing and trace splitting give $\dim V_1=4$ and $\dim V_1^+=\dim V_1^-=2$. Saint-Donat's fixed-part theorem (Huybrechts, Ch. 2, Cor. 3.15(ii), checked against the author's text) otherwise gives $H=3F+\Gamma$ and $H\Gamma=1$. Since $\iota$ cannot fix $\Gamma$ pointwise, $q|_\Gamma$ has generic degree two, contradicting that $H\Gamma$ is even for a pullback. Thus $|H|$ is base-point free.

2. **Actual double quadric cover.** The six-dimensional invariant quadratic source mapping to the five-dimensional $V_2^+$ gives a quadratic equation for the nondegenerate image. Integrality and $H^2=4$ identify the image with a quadric $Q$ and give degree two. If $Q$ were a cone, the doubled ruling and sole contracted curve would give $H=2D+mE$, hence
   $$4=H^2=4D^2+2m^2,$$
   impossible modulo eight because $D^2$ is even. Therefore $Q$ is smooth. In the Stein factorization $X\to W\to Q$, the proper birational map contracts only $E$, so $W$ has one $A_1$ point, and $\pi:W\to Q$ is finite of degree two. It is flat by miracle flatness. Trace splitting and the crepant triviality of $\omega_W$ then give
   $$\pi_*\mathcal O_W=\mathcal O_Q\oplus M^{-1},\qquad M=\omega_Q^{-1}=\mathcal O_Q(2,2),$$
   so $W$ is a $(4,4)$ double cover with exactly one ordinary node; $X$ is its standard minimal resolution.

3. **Coble normalization.** The invariant quadric is block diagonal for the $2+2$ eigenspaces of $\iota$. Smoothness makes both binary blocks nondegenerate, so $\iota$ has four isolated fixed corners on $Q$, not a fixed ruling; it consequently preserves both rulings and is conjugate to $\tau(x,y)=(-x,-y)$. The unique node is a fixed corner, and $f$ cannot vanish at another corner, since $\tau$-invariance would then force another singular point. The given lift is the canonical negative Coble lift: the opposite lift would fix points over a non-nodal corner and would there have determinant $+1$ on the tangent/two-form action, contrary to the given non-symplectic Coble involution. The canonical contraction identifies $H$ with the presented $\mathcal O(1,1)$ class, and $h_S$ is then identified by $q^*$. This constructs an actual underlying presentation without using the arbitrary retained $j$ at all.

4. **Use in the theorem.** Replacing the `a34:511-514` citation by this lemma proves that every geometric fibre carrying any literal enhancement lies in the actual presentation locus. The forward direction of the narrower theorem then gives period $O$. Together with the already checked canonical section, this proves both essential-image inclusions; the new citations also repair the repetitions.

**Conclusion:** for the literal requested commit `a34fb4d3ee`, item (3) is NOT MET at the location above. The displayed lemma is a mathematically sufficient minimal repair; after its incorporation and replacement of the affected citations, item (3) becomes MET, with no counterexample and without changing the verified scope of items (1), (2) and (4).
