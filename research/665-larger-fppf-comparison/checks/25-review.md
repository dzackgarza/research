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
