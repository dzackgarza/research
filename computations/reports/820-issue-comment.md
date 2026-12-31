# Intended issue comment for the orchestrator (not posted by this session)

At `554fc7a40313424be2be153ae35d440481bf4a5e`, research#820 has a complete local proof and independently checked affected-consumer repairs.

The false cotangent pullback is gone. The invariant logarithmic-tangent calculation gives `H^2(S,Theta_S)=0`, `h^1(S,Theta_S)=12`, and the exact sequence `0 -> H^1(X,Theta_X)^iota -> H^1(S,Theta_S) -> H^1(C,N_{C/S}) -> 0` with dimensions `9 -> 12 -> 3`.

A separate proposition constructs the perfect-complex section-zero scheme, proves it smooth of codimension three, constructs its relative effective Cartier smooth branch, and proves converse factorization. The local one-smooth-boundary germ is therefore an embedded nine-dimensional germ inside the smooth twelve-dimensional versal surface germ. This is not a global moduli equivalence; the larger fibrewise essential-image question remains explicitly open on both open-question pages.

Independent review found and repaired three classes of defects:
- the branch-section sequence and obstruction target now use `i_*N_{C/S}` on `S`, with the initial cocycle in `H^1(S,L_b)`;
- `H^{1,1}(X,C)^-` is the complexification of the real nine-dimensional period complement;
- CvS Proposition 2.2(b) is limited to first-order content, while the germ assertion is proved by the explicit construction.

m1 initially proposed a derived-base-change objection, retracted it after checking the finite-free complex and connecting map, and accepted the final argument. m2 accepted the corrected citation audit. The adverse findings and that retraction remain in `research/coble-deformation-germ/checks/3-model.md` and `m1-rebuttal.md`. The proof-check gate is PROVED in `research/coble-deformation-germ/proof.md`.

The item-by-item acceptance record is `computations/reports/820-acceptance-item-by-item.txt`. No original mathematical acceptance item remains. No executable test, documentation checker, or render was run because the assignment did not authorize them.
