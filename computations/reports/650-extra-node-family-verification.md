# Verification of the fixed-node family and its stable limits

## Exact singularity certificates

The explicit fixed pencil is
\[
F=x^2+xy+y^2+x^2y^2,\quad
G=1+x^2+2xy+3y^2+x^2y^2,
\]
\[
H=x^4+y^4+x^3y+xy^3+x^2y^2+x^2+xy+2y^2+x^2y^4+3x^4y^2.
\]
The polynomial text is identical to `research/coble-resolved-contracted-fibres/work/fixed-pencil-stable-limits.md` and to `thm:coble-extra-node-normalized-limits` at the time of writing. The checked quadratic equation at p is (1+t)x^2+(1+t)xy+(1+2t)y^2, with discriminant (1+t)(3+7t), so a fixed node persists away from the finitely many excluded parameter values. This made the smoothing model xy-z^2=t inapplicable; the replacement uses the base blowup in `thm:coble-extra-node-normalized-limits`.

Commands run:
\[
	ext{python3 computations/reports/coble_650-fixed-pencil-first.py}
\]
\[
	ext{python3 computations/reports/coble_650-fixed-pencil-charts.py}
\]

Both exits were 0. `diff -u` against the committed `*-run.txt` transcripts was empty in both cases, so the printed single-singularity claim has exact script output behind it. Base-1 outputs: F has one node at p, G is smooth, FG+H has only the fixed node. Base-2 outputs: nine explicit singular points at t=0 and one point at each of t=1,2,1/2, plus six affine F∩G points and the two at infinity; tangent cones are nondegenerate.

The earlier second harness stopped before computing, with `ValueError: not enough values to unpack (expected 4, got 2)`. Only the outer chart-loop unpacking was changed in `coble_650-fixed-pencil-charts.py`; no polynomial input or assertion was changed. The fixed-harness script and both byte-identical reruns are in this directory. No sampled or bounded search is used as a classifier. The eight F∩G points are also assembled explicitly by Bézout/intersection normals; this does not rely on the printed 29 chart duplicates in the first output.

## Documentation

`python3 scripts/docs_check.py --source` was run after supplying the shared BibTeX and MathJax assets from the existing local Pandoc paths. It exited 1 on six pre-existing `PTVV11` missing-bibliography findings in `hermitian-schemes.md`. No finding names the modified polarizing-divisors page or the new extra-node proof. No render, general engineering suite, CI gate, or broad mathematical review is claimed by this verification note.

## Local model and boundary corrections retained

The initial argument replaced a fixed-node family by the smoothing A1 model and silently discarded an exceptional factor. It has been replaced by the actual base blowup and normalized double-cover construction with charts w=z/u, w^2=v and ξ=z/r, ξ^2=s. This gives E^2=-2, ψ^*C=2E, and C^2=-4. The total threefold is smooth along these charts. The eight remaining A1 singularities belong to the central fibre and are not singularities of that threefold. The branched branch multiplicity E_bl is 2, whereas the normalized cover branches along the strict branch; hence there is no additional central surface component.

The divisor W_D is the specialization of the degree-two deck transformation's actual ramification marking, not a freely chosen subsidiary branch divisor. Its complete pullback has each D_i exactly once and satisfies What=K+2h, square 7, and What+C/2=2h, square 8. Central positivity is proved separately by the curve-class computation, not inferred from nullity or merely from square 7. Relative log-ring base change uses the actual normalized family and positive log-class hypothesis, not just coarse separatedness or normality of a central fibre.

The normalized graph statement is restricted to finiteness of the specified resolved-point fibre, with the normalized universal-marked-family construction and base-changing (-4)-contraction. It does not assert a global morphism, unibranching, one-point fibres, Type II/III finiteness, opposite-projection finiteness, or completion of A7.

## Opposite projection on the extra-node specimen

The forward result `thm:coble-extra-node-normalized-limits` concerns the first projection $\pi_0$. The added `prop:extra-node-reverse-finite-fibre` concerns $\pi_1$ on the same graph, so it is not a re-use of the earlier fibre statement.

The contracted model has exactly one $1/4(1,1)$ point among its singularities (the others are $A_1$).
Resolving that point recovers the normalized resolved surface. Its marking is recovered by the full Cartier formula
\[
\mu_C^*\bar W=W_D+C/2,\qquad W_D=\mu_C^*\bar W-C/2.
\]
The Wahl discrepancy is $-1/2$, and $K_{F_0}+C/2=0$, so torsion-free Pic recovers $h=(W_D+C/2)/2$. This
identifies a unique normalized resolved class. Every normalized graph point over the contracted point
comes from an actual generic-$U$ stable degeneration through the normalized marked stack; its resolved
class is therefore that same class. Normalization fibres are finite, hence $\pi_1^{-1}(z)$ is finite.
No unibranching is asserted. No new programor numerical search was used.
