# Recomputation (kind: compute)

Command, from this research directory:

```sh
python3 checks/d3_compute.py > checks/d3_compute.out 2>&1
```

Exit status: `0`.

The fresh exact-rational program checks $P^2=16$, $E^2=-2$, $P.E=0$, hence $R^2=14$ and $R.E=2$; then $C^2=-4$, $W^2=7$, $W.C=2$, $K.C=2$ and both Wahl pullback coefficients $1/2$. It checks the critical-coefficient formula $L_c.C=-4(c-a)$ at several rational values, the two volume coefficients 7 and 8 for two independent positive $\varepsilon$ values, the shared ramification/boundary coefficient $1/2+1/2=1$ rather than $3/2$, and the scalar threefold extraction discrepancy $1/2$ after cancellation with Riemann–Hurwitz ramification.

The local dlt proof, fixed-divisor classification and conductor argument are source-read rather than numerical. The program does not construct or verify a marked family, effective $\alpha_{10}$, regular action, stable contraction or realization/exhaustion theorem.
