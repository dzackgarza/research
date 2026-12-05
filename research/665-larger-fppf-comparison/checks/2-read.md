# Independent reading: cohomological quadric and fixed section

Scope: the lemma in `2-proof.md`, not the later blow-up or enhancement claims.

- Verified the hypotheses against `def:resolved-coble-cover-tuple`, the branch-normalized representative in `thm:coble-branch-normalized-picard`, and the actual one-node cover algebra $\mathcal O_Q\oplus\mathcal O_Q(-2,-2)$.
- Recomputed the Künneth dimensions and the $(+,-,-,+)$ multiplication table: ranks $(2,2)$ and $(5,5)$, the 6-to-5 surjection with kernel $\langle ad-bc\rangle$, and the 4-to-5 injection are correct.
- The local unit/minor argument proves the vector-bundle kernel and cokernel and their arbitrary base change; it avoids a fibrewise-rank-only inference on nilpotent bases.
- Stacks Lemma 75.25.4 (0CTM) states perfectness and arbitrary base change for proper finite-presentation algebraic spaces with the flatness hypotheses used here. Its derived-fibre consequence gives the vector-bundle assertion because positive fibre cohomology vanishes. Stacks Lemma 31.19.9 (062Y) supplies the relative Cartier criterion used for the fibrewise Cartier quadric.
- The normalized restriction to $E$ is the pullback of the trivialization on the quotient branch, so it is compatible with the deck action. Base-point freeness makes the restriction rank one; faithfully flat descent along $E/B$ puts the section in $Q$.

No gap found in this limited claim. It deliberately leaves the ideal equality, blow-up, trace deck, and enhancement classification open.
