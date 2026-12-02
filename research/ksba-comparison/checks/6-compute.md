> **Scope correction (2026-12-02).** The arithmetic replay description below is retained verbatim. The two rays, pairings and parabolic diagrams are the inputs of **ex:coble-cusp-five-type-ii-rays** in [ksba.md](../../../writing/coble/stable-limits/ksba.md). The tube-coordinate representatives are $\widehat\lambda_*=\lambda_*-\eta$. Neither the recorded output nor its cited ambient classification proves the required Coble Heegner/component-stratum intersection or a geometrically realized additional root; those remain **qst:cusp-five-stable-pairs**. Different rays or elliptic moduli are allowed in original #760's common-cusp converse. They exclude a candidate only from the explicit fixed monodromy/IAS/limiting-Hodge/gluing variant, which is separate from both original #760 and #759's "differ only in their marked root" recovery assertion. See [proof.md](../proof.md).

---

# Recomputation of the reverse marked-root certificate

Coordinating referee's command:

```text
cd .ultramath/smx624lfv/m2
/opt/math/bin/python typeii_rays.py > .scratch-typeii-replay.out 2>&1
```

Exit status: 0. The replay output was byte-identical to the reviewed `typeii_rays.out`.

The exact finite audit verifies all 13 maximal parabolic subdiagrams and their five signed-Gram orbits, with ten surviving subdiagrams in three orbits. In particular it computes:

- $\lambda_A=(2,2,7,7,-4,4,6,8,6,4,2,1)$, square $0$, and pairings $(0,0,0,0,2,0,0,2,4,0,0,0,0,2)$;
- $\lambda_B=(2,2,6,7,-4,3,5,6,4,3,2,1)$, square $0$, and pairings $(0,0,2,0,0,0,2,2,2,0,0,0,0,0)$;
- both vectors are primitive and orthogonal to $\eta_5,\delta,r_{12}$;
- the corresponding affine components are $\widetilde C_6+\widetilde C_2$ and $\widetilde C_4+\widetilde C_4$, with every component containing a relevant vertex;
- the rational tube partner satisfies $f_0^2=0$, $(f_0,\eta_5)=1$, and $f_0\cdot\delta=0$.

This is complete finite subset enumeration, not a sampled or coefficient-capped orbit search. The component-classification and stable-limit deductions use separately cited AEGS statements; no stable-pair identity is claimed from the arithmetic output.
