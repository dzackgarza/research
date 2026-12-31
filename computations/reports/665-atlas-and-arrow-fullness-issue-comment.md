Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-atlas-and-arrow-fullness`: arrow fullness proved, smoothness subordinated, essential surjectivity isolated

Native run `4dd78d22`. New `thm:atlas-inputs-for-the-presented-locus` on the direct-geometry page,
with the aligned statements in `thm:all-isomorphism-target(2)` and `(5)`,
`thm:presented-family-representability(8)`, `thm:presented-tuple-automorphism-sheaf(4)`, the
coverage scope remark and both coverage rows.

1. **Arrow fullness: proved, at both ends.** Let $\sigma:B_f\to B_{f'}$ be an isomorphism of
   presented packages. By `thm:presented-tuple-automorphism-sheaf(1)` it is a covering arrow
   $(g,t)$, and $g$ carries $h=c^*\mathcal O_{X^\sharp}(1)$ to $h$ because the class is a
   construction from the package. Then
   $q^*(\sigma_S^*h_{S,2})=\sigma_X^*q^*h_{S,2}=\sigma_X^*h_2=h_1=q^*h_{S,1}$, and $q^*$ is
   injective on relative Picard classes since $q_*q^*=2\,\mathrm{id}$; so
   $\sigma_S^*h_{S,2}=h_{S,1}$ and $\sigma$ is an isomorphism of complete tuples. Hence
   $\mathcal P(f,f')\to\operatorname{Isom}_{\mathfrak F_{\mathrm{all}}}(B_f,B_{f'})$ is an
   isomorphism, $\underline{\operatorname{Aut}}_{\mathfrak F_{\mathrm{all}}}(B_f)=
   \operatorname{Stab}_{\widetilde G}(f)$, and the earlier inclusion is an equality. The
   class-preserving condition that `thm:presented-tuple-automorphism-sheaf(3)` reserved is thus
   *supplied*, not borrowed. Consequently $\mathcal P\to\mathfrak F_{\mathrm{all}}$ is fully
   faithful and its image is the full subcategory on the presented objects.
2. **Smoothness is not an independent input.** A fully faithful morphism of fppf stacks is a
   monomorphism, and a smooth monomorphism of locally Noetherian algebraic stacks is an open
   immersion. So if the map is smooth it is an open immersion, and it is an atlas only when it is an
   isomorphism — i.e. only when every object of $\mathfrak F_{\mathrm{all}}$ is presented.
   Smoothness therefore cannot compensate for missing objects, and the third atlas input of
   `thm:all-isomorphism-target(5)` is subordinated to the first.
3. **Essential surjectivity: the only remaining input, and it is the presentation question.** It asks
   whether every tuple admits the plane invariant $(4,4)$ presentation. At geometric points this is
   decided affirmatively: the intrinsic reconstruction of `thm:direct-projective-essential-image(1)`
   recovers $X^\sharp$, $c$, $Y$, $\pi$ and the branch section, and a single node of a
   $\tau$-invariant branch curve is fixed by $\tau$, hence a corner. Relatively the section ring and
   the Stein factorisation are base-change compatible and stop at one named point: relative
   generation of the degree-one part of the section ring, so that $\pi$ exists as a morphism over the
   base. That is not proved on the page and is not implied by the geometric-point reconstruction; no
   counterexample is produced either.

**Not substituted, not borrowed.** The accepted marked transfer and the unmarked essential image are
not used to infer item 3, being statements about the enriched and unmarked targets and about marking
covers. No coarse or ordinary centralizer quotient, normalized arithmetic restriction or
contracted/non-stack problem replaces the intrinsic stack; the excluded walls and the larger fppf
comparison are separate.

**Remaining obligations.** Essential surjectivity, precisely as the relative generation stated in
item 3 — hence the atlas and algebraicity of $\mathfrak F_{\mathrm{all}}$; the arrow-class comparison
behind $T(Y)$ as a statement about *objects* (how many tuple structures a fixed $Y$ carries), which
fullness does not decide; the larger fppf comparison; and the excluded walls. research#665 is not
closed.

Checks, in `computations/reports/665-atlas-and-arrow-fullness-checks-run.txt`: `docs_check --source`
gives 45 findings, identical after sorting to a clean worktree at `7ce66bdb`; all three touched pages
render with `Output created` and no diagnostic; the new theorem renders as one ordered list of five
items.
