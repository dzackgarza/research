# First reading of the repaired clean argument

The checked file is `checks/4-proof.md`, not the defective `checks/3-proof.md`.

- Lemma (1): the period complement is real in `(T_Co)_R`; only its complexification is identified with `H^{1,1}(X,C)^-`. The complex dimensions are nine and eleven as stated.
- Lemma (2): the explicit derivation calculation gives the invariant logarithmic tangent sheaf. Finite pushforward and averaging give its cohomology. The normal sequence yields the short exact sequence and does not invoke a cotangent pullback.
- Lemma (3): the same long exact sequence gives `H^2(Theta_S)=0`, dimension twelve, and the normal quotient of dimension three. No dimension-only germ assertion is used later.
- Anti-bicanonical cohomology: `h^0=1` is part of the central one-boundary hypothesis; `h^2=0` follows from Serre duality and the blow-down to `P^2`; Riemann--Roch gives `h^1=3`.
- Branch-section sequence: `i:C -> S`, all three sheaves are on `S`, and the map is `c_b`. Rationality gives the isomorphism from `H^1(S,L_b)` to `H^1(C,N_{C/S})`.
- Minimal complex and `Z`: Stacks 0B91 supplies perfect derived base change. Cancelling invertible differential blocks leaves ranks one and three. Factorization uses the pulled-back differential, not commuting its kernel with base change.
- Jacobian: the initial Cech class is in `H^1(S,L_b)`; only its image is the normal obstruction in `H^1(C,N_{C/S})`. Versality and the logarithmic long exact sequence give surjectivity, hence smoothness and codimension three.
- Cartier and smoothness: Stacks 062Y applies to a locally principal zero scheme with smooth Cartier central fibre. Stacks 01V4 supplies pointwise smoothness and universal openness. Properness supplies closed images.
- Open conditions: semicontinuity gives `h^0(-2K)=1`, `h^0(-K)=0`, vanishing irregularity and second plurigenus. Castelnuovo--Zariski gives rationality. Nonempty smooth proper fibres with `h^0(O)=1` are geometrically connected.
- Converse: the same perfect-complex reduction on `O(C_T) tensor omega_T^2` gives a pullback line from the base, hence factorization through `Z` after local trivialization. This proves the germ identification directly; CvS Proposition 2.2(b) supplies only first-order comparison.
- Consumers: both open-question pages preserve the larger essential-image problem. No global stack equivalence is asserted.

No remaining gap found in this reading. This is the writer's reading, not an independent proof review. The independent reports and their defects remain in `checks/3-model.md`.
