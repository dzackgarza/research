# Reading of the m5 wider-coverage proof (kind: model)

I read the exact proof in `checks/claim.md` and separately checked each of its four logical steps against current source pages. The claim is restricted to wider smooth nef-degree-two covers, not the classical locus, KSBA boundary points, or the degeneration theorem.

1. **Objects and common group.** `def:geometric-monodromy` defines $\mathfrak R_2^{\rm node}$ as the full analytic substack of one-node Horikawa tuples, so essential surjectivity of the displayed tuples is indeed the question—not an assertion about a broader, arbitrary auxiliary contraction. `thm:B25` and `thm:reflected-pair-integral-gluing` identify the direct four-label group with the Heegner/positive congruence group; `lem:d2-degree-two-base(3)` identifies the intrinsic degree-two monodromy with that group. Their proofs were read at source, including the actual four-label restriction calculation.

2. **Integral root.** In the block-compatible gluing put $H=e+f$, $s=e-f$, $t=e'-f'$. The source and target $U(2)$ blocks have Gram $\bigl(\begin{smallmatrix}0&2\\2&0\end{smallmatrix}\bigr)$. Thus $H^2=4$, $H.s=0$, $s^2=t^2=-4$, and $t$ is primitive. Both $[s/2]$ and $[t/2]$ have discriminant quadratic value $-1\equiv1\pmod{2\mathbb Z}$; block compatibility puts $(s+t)/2$ in the unimodular overlattice. For $r=(s+t)/2$,
   $$r^2=-2,\quad H.r=0,\quad \alpha.r=0,\quad (2H-\alpha).r=0.$$
   Since $s\in S_{\rm Co}$, every period is orthogonal to $s$, so $r^\perp\cap D^+=t^\perp\cap D^+=W_t$.

3. **Direct exclusion.** `prop:one-node-period-image` proves $A=2H-\alpha$ is actually ample: it is the pullback of $-K_{\widehat Y}$ by a finite map, with $\widehat Y$ del Pezzo of degree seven. If a direct marked period is in $W_t$, then $r$ is algebraic; Riemann–Roch makes $\pm r$ effective, while $A.r=0$ contradicts ampleness. This uses no false Riemann–Roch effectivity assertion for $t$, whose square is $-4$.

4. **Realization of the missed objects.** Primitivity of $t$ and $t^2=-4$ show that each pure $(-2)$-root wall meets $W_t$ properly, not identically. Local finiteness and Baire give dense open complement in $W_t$. `lem:d2-degree-two-base(2)` realizes every such period by an actual wider smooth nef-degree-two object, with the same two labels; its proof was read at source. AEH Lemma 2.7(1) confirms its precise input: off the anti-invariant roots, an invariant **ample** class is constructed in an actual chamber, rather than a positive combination merely assumed to be ample.

5. **Forgetful and general-point consequences.** `thm:coble-degree-two-torelli` gives point-level Torelli on precisely that wider smooth locus, so any putative preimage would have a period in the direct image. Γ-invariance of the direct image is just re-marking a fixed tuple preserving its labels. Nonsurjectivity onto the period image and failure of essential surjectivity follow; no equality of stacks is inferred from equal period groups. Independently, `prop:one-node-period-image(2)` supplies nonempty Zariski-open direct coverage, and the same point-level Torelli theorem gives the stated general-point statement. The smaller classical locus is not claimed to meet $W_t$; the arithmetic normalization is not refuted.

6. **Unsupported alternatives checked.** The argument neither asserts density in the pure $(-2)$-arrangement, nor claims the $(4,4)$ locus fails to be generically dominant, nor treats a mixed $(-2)$ root as if it belonged to $T_{\rm Co}$, nor invokes a memberwise chamber equality. It does not construct a cusp degeneration, dlt model, stable contraction, or classification.

No gap was found in the claimed wider-coverage counterexample.
