# Recomputation (kind: compute)

Command, from this research directory:

```sh
python3 checks/d7_compute.py > checks/d7_compute.out 2>&1
```

Exit status: `0`.

The fresh exact-rational program checks $H^2=4$, $s^2=t^2=-4$, $H.s=0$, primitivity of $t$, the discriminant value $-1\equiv1\pmod{2\mathbb Z}$ in both $U(2)$ blocks, splitting at the standard discriminant-gluing class, and orthogonality to $H$ and to the independent $(-2)$-summand $\alpha$. It explicitly sums the norms in the two **orthogonal** blocks to get $r^2=-2$ (rather than accidentally pairing them), and checks $(2H-\alpha).r=0$.

The hyperplane-distinctness assertion is completed by proof, not sampling: $t$ is primitive in a basis of $U(2)$; if a pure $(-2)$-vector $\delta$ and $t$ span the same rational line, then $\delta=\pm t$, incompatible with their norms. Therefore each root-wall intersection with $W_t$ is proper.

Covered numerical and algebraic claims: all wall input intersections, primitivity, discriminant values and integral gluing. The existence of actual Coble objects on the dense complement is a separate source-read theorem (AEH 2.7 and `lem:d2-degree-two-base`), not claimed to be computed here. The program does not address stable-limit realization.
