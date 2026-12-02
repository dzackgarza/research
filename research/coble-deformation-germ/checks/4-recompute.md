# Arithmetic recomputation for the repaired argument

No executable program was run: the repository's writing-only rule does not authorize a test or checker task. These are direct calculations from the stated hypotheses.

1. `K_S^2 = 9 - 10 = -1`.
2. Since `p^*C = 2R` and `R^2 = -2`, `2 C^2 = (2R)^2 = -8`, so `C^2 = -4`. Since `C ~= P^1`, `N_{C/S} = O(-4)`, whose cohomology dimensions are `(0,3,0)`.
3. Riemann--Roch for `L_b = -2K_S` gives
   `chi(L_b) = 1 + (-2K_S)(-3K_S)/2 = 1 + 3K_S^2 = -2`.
   Riemann--Roch was evaluated at the actual `S`, not substituted for a proof of the germ.
   With `h^0 = 1` and `h^2 = 0` this gives `h^1 = 3`.
4. The branch-section sequence has cohomology
   `0 = H^1(O_S) -> H^1(L_b) -> H^1(N_{C/S}) -> H^2(O_S) = 0`.
5. The real period complement has dimension `11 - 2 = 9`; complexification does not change dimension.
6. The logarithmic long exact sequence therefore has terms `9 -> 12 -> 3`. Together with `H^2(Theta_S(-log C)) = H^2(N_{C/S}) = 0`, it gives `H^2(Theta_S) = 0`.
7. The old false determinant assertion would force `p^*(3K_S) = O_X`, while their self-intersections would be `2*9*(-1) = -18` and `0`; this is the independent contradiction reproducing the original defect.
