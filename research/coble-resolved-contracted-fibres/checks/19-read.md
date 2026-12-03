# Self-reading of the revised finite-fibre proof

Candidate: `checks/18-proof.md`. Kind: `self`; this is not independent of the writer.

## Same statement and quantifiers

The statement concerns only the two fixed normalized coarse endpoints coming from the explicit pencil. For every closed graph point over either one, the other *unnormalized* closed stable class is the other explicit pair. Both normalized projection fibres are then finite. There is no assertion that the opposite normalized coordinate is unique, no normalization injectivity, no global comparison and no higher-stratum result. Section 1 starts with closed points, and Section 4 explains why closed points suffice. These match the intended finite-fibre question.

## Step audit

1. **Trait realization.** The unnormalized graph point lifts first to the high-weight coarse model by its proper surjection to the normalized graph and the finite normalization map. An atlas yields a genuine stable marked family over a generic-$U$ trait, not only an isomorphism class. Separatedness identifies closed reductions. The subsequent arguments apply in both orientations.
2. **Forward.** The changed class is $D=K+c_1C+\varepsilon W$ and differs from the old stable class by $\varepsilon C/2$. The special singularity checks apply at the four $A_1$ points and along $C$, not at a quarter point of $F_0$. With $\varepsilon$ sufficiently small, klt and nef/bigness hold on generic and special fibres. Fujino is used fibrewise after a common Cartier multiple. Higher vanishing plus 0B91 and degree-zero assumptions give arbitrary base change, and the central section ring has exactly C as null curve. A common log resolution gives the same model as the actual contracted stable reduction, with effective exceptional differences and the generic crepant input already proved.
3. **Reverse normality and Q-Gorenstein.** Both special surfaces are integral and normal, hence total normality follows by flatness plus the local DVR argument. Generic $2K\sim0$ comes from the proved contracted Coble resolution formula. $2K_{\mathcal Z/T}$ is an integral Weil divisor, so after extending a rational equation the sole vertical prime contributes an integral principal twist and the divisor is Cartier. The relative dualizing module commutes with base change for the flat CM family. The non-Gorenstein locus has one point in each fibre; after finite base change it has a section.
4. **Index-one cover and versality.** A local trivialization of the Cartier divisor $2K$ gives a rank-two finite-flat cyclic algebra. The cover and its dualizing module are flat and base-change compatible. Its special multiplication agrees with the canonical cover away from the isolated point and extends by $S_2$. Hence Hacking's Q-Gorenstein versal family applies. Fixed points lie above $s(t)=0$; the horizontal section forces $s\equiv0$ and makes the completed germ a product.
5. **Extraction.** The fourth-Veronese cone computation is fibrewise and extends over the completed trait, giving the $O(-4)$ total space on two charts. Faithfully flat descent proves algebraic flatness and both fibres; there is no exceptional vertical surface. The result is a normal projective family with connected reduced fibres.
6. **Marking.** The complete pullback has exceptional coefficient $a_t$ obtained by $0=(W_t+a_tE_t)\cdot E_t=W_t\cdot E_t-4a_t$, not by equating the pullback's self-intersection directly with $a_t$. On the special fibre $W_D.C=2$ gives $a_0=1/2$, and the product germ makes the coefficient constant. Then $K_{\widehat S/T}=\mu^*K-\mathcal E/2$. Generic and special log pairs are the already proved stable ones; separatedness plus the common-resolution ring comparison identifies the actual resolved reduction.
7. **Finite normalized fibres.** Only unnormalized opposite classes are used. Containment in a normalization preimage therefore suffices; no branch equality is inferred. Finite normalization gives a finite set of candidate second coordinates. The graph fibres are finite-type C-schemes, so infinitely many points would give infinitely many closed C-points, contradicting these containments. This proves $\pi_0^{-1}(y)$ and $\pi_1^{-1}(z)$ finite as sets and does not claim reducedness.

## Citation scope

* Hacking, equation (2.1) and the paragraph following Remark 2.1: used only for the versal Q-Gorenstein deformation, after proving that exact hypothesis.
* Fujino, Theorems 1.10 and 1.16: used on klt surfaces with positive multiples of nef big divisors.
* Stacks Project 0B91 and 0C0Z: used respectively for perfect/direct-image base change and flat-CM relative dualizing theory.
* ABIP normalized marked-family definitions and reductions: only as used by the previously established common high-weight model.
* The common-resolution identity: used exactly as already formulated in `thm:coble-two-pair-arcwise-models`, including coefficient one on vertical and generic-exceptional primes; no stability increase on an arbitrary special fibre is asserted.

No skipped case was found in this reading in the stated two-endpoint scope.
