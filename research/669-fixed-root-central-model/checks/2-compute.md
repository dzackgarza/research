# Recomputation (kind: compute)

Command from this research directory:

```sh
python3 checks/d1_compute.py > checks/d1_compute.out 2>&1
```

Exit status: `0`.

Fresh exact polynomial arithmetic proves reciprocity of a and of c_t for general t, $\gcd(a,c_0)=1$, $\gcd(c_0,c_0')=x-1$, the node values $a(1)=2,c_0''(1)=12,c_0(-1)=24$, $c_t(1)=24t$, and the generic discriminant $-16t$. The two resultants specialize to 16 and 36 at t=0. These are the actual algebra needed for one isolated A_1 and a small punctured smooth family.

Fresh rational intersection calculations give $M^2=8,M.C=2$, $H^2=16,H.E=4,E^2=-8$, strict $R^2=14,R.E_0=2$, $C_0^2=-4,R_W^2=7,R_W.C_0=2$, and $(R_W+C_0/2)^2=8$, independently verifying Wahl coefficients $1/2$ and the 8-versus-7 volume distinction.

The second-end Ferrand pushout and its pinch/quotient local rings were checked by derivation in the reading; no computation certifies a cusp period, root marking, smoothing or stable classification.
