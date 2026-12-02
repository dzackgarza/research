# Coble logarithmic deformations and the local one-smooth-boundary germ

**Status: PROVED (with source and proof-status limitations stated below).**

The repaired argument establishes:

- `H^2(S,Theta_S)=0`, `h^1(S,Theta_S)=12`, and a smooth twelve-dimensional versal `Def(S)`;
- the invariant logarithmic-tangent identification and an injective pair-to-surface differential;
- the short exact sequence with tangent dimensions `9 -> 12 -> 3` and the three-dimensional normal obstruction;
- a closed smooth nine-dimensional section-zero scheme in the versal base, whose open one-smooth-boundary neighbourhood has relative effective Cartier smooth connected boundary, `|-K|=empty`, and the unique anti-bicanonical branch;
- the converse factorization for based smooth-branch deformations, proving the local codimension-three embedded germ independently of dimension counting.

## Gate result

`PROVED #6. The argument was checked by: model.`

- `self`: complete reading of `checks/4-read.md`;
- `model`: m1 retracted its earlier section-splitting diagnosis and verified the section-lifting equivalence and full germ argument;
- `model`: m2 verified the exact Cynk--van Straten and Stacks hypotheses and the corrected citation scope.

The old proof entry was retracted after the sequence, complexification and citation-scope defects were confirmed. The defects and their repairs are in `checks/3-model.md`. m3's branch-sequence correction and m1's later retraction are also retained.

## Independent review history

The independent reports are in `.ultramath/smx6hsqq0/m1/review.md` and `m2/review.md`, with m3's correction in `m3/review.md`. m1's initial error and its retraction are both retained. No report is used as a substitute for the argument itself.

## Sources checked

- Cynk--van Straten, equation (2.1), Proposition 2.2(a)--(b), with the actual smooth double-cover hypotheses checked at the K3 cover; Proposition 2.2(b) is used only at first order.
- Stacks Lemma 36.30.4(2), Tag `0B91`;
- Stacks Lemma 31.19.9, Tag `062Y`;
- Stacks Lemmas 29.35.10 and 29.35.14(2), Tag `01V4`;
- Stacks Lemma 36.31.1, Tag `0BDI`;
- Stacks Theorem 99.14.15, Tag `0D4X`, used for algebraicity of the polarized-proper stack only.

## Checks deliberately not made

No executable computation, test suite, documentation checker, or render was run: this is a mathematical-prose assignment that did not authorize those actions. `checks/4-recompute.md` instead gives direct arithmetic verification of the load-bearing dimensions. Lean was not used; no Lean statement was supplied. Two terminology-only Ultramath runs (`smx6j5txb`, `smx6j8n7x`) ended without submissions, and the priming file's symlink target was absent, so no independent terminology verdict is claimed; the general source/scope review is documented separately instead. No global Coble moduli equivalence is asserted, and the larger fibrewise essential-image problem remains open deliberately.

## Artifact

The complete argument read by the reviewers, followed by the subsequent minor `h^0(2K_S)=0` clarification, is in `checks/4-proof.md`. Its current mathematical content is also in the book pages listed by the commit report for research#820.
