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

## Retraction of the opposite-projection assertion

The earlier opposite-projection paragraph inferred that separatedness identified a second resolved stable
family merely from the intrinsic minimal resolution. That is not a valid inference from a central pair's
shape or its marked class. One must also construct that normalized stable family, identify its central
pair and stability, and prove coefficient-changing section-ring base change. Those steps were not proved.
For that reason the reverse-finiteness assertion in `9716b3343a` has been withdrawn. The intrinsic
quarter singularity and marking reconstruction is still correct, but by itself it does not establish
finiteness of the opposite projection.

The precise open family-level obstruction is now `qst:extra-node-reverse-fibre`: actual normalized stable
families through a graph point above the contracted endpoint, or distinguishing traits with equal
contracted but unequal normalized resolved classes. This affects no forward statement in
`thm:coble-extra-node-normalized-limits`, and no global Type II/III statement is made.
