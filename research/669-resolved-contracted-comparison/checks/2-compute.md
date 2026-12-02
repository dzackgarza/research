# Recomputation (kind: compute)

Command from this research directory:

```sh
python3 checks/d2_compute.py > checks/d2_compute.out 2>&1
```

Exit status: `0`.

For two independent positive rational $\varepsilon$ values, the fresh exact-rational computation verifies
$$L_c\cdot C=-4(c-a),\qquad b=(a+b)/2<c=a,$$
and the intermediate log volume formula
$$7\varepsilon^2+4\varepsilon(c-b)-4(c-b)^2.$$
It verifies the two endpoints $7\varepsilon^2$ and $8\varepsilon^2$, strict intermediate values between them, and $a-b=\varepsilon/2$.

The common log-model construction and the wall-crossing maps were checked directly against Theorem 4.10, Remark 4.12 and Theorem 6.2 in the downloaded Meng–Zhuang source, not by a computation. Their generic stable-resolution/stability hypotheses and the top-cell endpoint are part of the reading.

The program does not check arbitrary stable boundaries; separatedness covers only independence in the same proper KSBA stack. No direct global reduction, normal-compactification isomorphism, conductor identification or Type II/III realization is claimed.
