# Independent model check of the revised quarter+Du Val proof

Kind: `model`. Candidate after repairs: `checks/4-proof.md`. The reviewer did not write it.

The final numerical reviewer (`smx6zopmu/m1`, `audit.md`) independently checked the entire candidate after the minimal-resolution transfer was rewritten. It found no invalid inference in that construction or in the intersection and ampleness proof. It verified the numerical pushforward on Q-Cartier classes, integral intersections, exact ADE null locus, the negative-curvature adjunction branch, both signs of the nonnegative-curvature case, and numerical Nakai--Moishezon descent. County-specific criticisms under 2-proof and 3-proof were incorporated: there is no claim of D-positivity on ADE curves, no claim of minimality from Artin, and no sheaf pullback from Artin's special surface to an independently chosen minimal resolution.

The last projection display has been rewritten at source to avoid mixing intersection spaces:
$$2r_*H_S=r_*r^*(\lambda_0^*\bar W_0)\sim_{\rm num}\lambda_0^*\bar W_0.$$
Thus $2H_0=\lambda_0^*\bar W_0$ numerically in Pic(P0) tensor Q. The canonical relation is independently justified on the ordinary minimal resolution by the Wahl discrepancy and ADE crepancy.

The earlier independent direction-2 review in `smx6yomu8/m2/report.md` checked the extraction, simultaneous-RDP input, reverse stability, forward relative log canonical model, and traitwise Veronese base change, identifying only the ADE ampleness defect corrected above and the subsequently repaired minimality wording. Earlier reviewer scripts were rerun locally in `checks/intersection-repair.out`, covering exact intersection numbers, the ADE-null case, the rejected D.N=-3 example, and the repaired Hodge projection. All checks passed.

The final coverage is therefore: independent numerical and family arguments for this normal quarter+Du Val stratum, actual traitwise normalized stable families in both directions, the precise enclosed divisors including their stable boundaries, arbitrary-coefficient section-ring specialization after a high enough Veronese, and both finite normalized projections without unibranching. This is not verification of Type II/III or global #650.
