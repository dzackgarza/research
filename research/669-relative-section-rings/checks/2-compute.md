# Recomputation (kind: compute)

Command from this research directory:

```sh
python3 checks/d6_compute.py > checks/d6_compute.out 2>&1
```

Exit status: `0`.

The fresh symbolic check substitutes $q^*K_V=K_X-E$, $q^*C=2E$ and $q^*W=P-E$ into the branch-corrected log pullback and finds $K_X+\varepsilon P$, with no residual ramification term. It checks $2rm-1\ge1$ for a representative grid, and immediately in general for integers $r,m\ge1$.

Exact rational calculations reproduce $P.E=0$, $P^2=16$, $P_V^2=8$, $C^2=-4$ and $W^2=7$ from $E^2=-2$, $R.E=2$, $R^2=14$ and the degree-two Cover pullback formulas.

Primary sources independently read live: Fujino Theorems 1.10 and 1.16 and Definition 2.7 on slc strata; Stacks Lemma 36.30.4 (0B91) for perfect/base-change pushforward. Their application has been verified rather than approximated by this algebra. No marked model or central log-bigness is asserted.
