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

`python3 scripts/docs_check.py --source` was run after supplying the shared BibTeX and MathJax assets from the existing local Pandoc paths. At the reverse-family update it exited 1 on unchanged findings in other pages and on the pre-existing inline-URL finding at `polarizing-divisors-for-coble-moduli.md:672`, outside the edited proof. It reported no missing block or bibliography entry for `prop:extra-node-reverse-fibre`, `@thm:coble-log-enriques-resolution`, or the two new Stacks references. No render, general engineering suite, CI gate, or broad mathematical review is claimed by this verification note. The complete latest output is `research/coble-resolved-contracted-fibres/checks/source-final.out`.

## Local model and boundary corrections retained

The initial argument replaced a fixed-node family by the smoothing A1 model and silently discarded an exceptional factor. It has been replaced by the actual base blowup and normalized double-cover construction with charts w=z/u, w^2=v and ξ=z/r, ξ^2=s. This gives E^2=-2, ψ^*C=2E, and C^2=-4. The total threefold is smooth along these charts. The eight remaining A1 singularities belong to the central fibre and are not singularities of that threefold. The branched branch multiplicity E_bl is 2, whereas the normalized cover branches along the strict branch; hence there is no additional central surface component.

The divisor W_D is the specialization of the degree-two deck transformation's actual ramification marking, not a freely chosen subsidiary branch divisor. Its complete pullback has each D_i exactly once and satisfies What=K+2h, square 7, and What+C/2=2h, square 8. Central positivity is proved separately by the curve-class computation, not inferred from nullity or merely from square 7. Relative log-ring base change uses the actual normalized family and positive log-class hypothesis, not just coarse separatedness or normality of a central fibre.

The normalized graph statements are restricted to finiteness of the specified resolved-point and contracted-point fibres. Neither identifies the opposite normalized coordinate or assumes unibranching. They make no global morphism, one-point-fibre, Type II/III, or A7-completion claim.

## Repair of the forward family argument

The former negative-divisor construction had two defects: it called the $(-4)$ normal degree positive, and it used $\operatorname{Proj}$ of negative powers of the marked curve, whose positive-degree direct images vanish on a proper generic fibre. The published proof now uses the increased-weight log class
\[
D=K_{\mathcal S/T}+\frac{1+\varepsilon}{2}\mathcal C+\varepsilon\mathcal W.
\]
Fujino's Theorems 1.10 and 1.16 apply fibrewise after clearing denominators, with positive multiples of $D$ nef and big. Stacks Lemma 36.30.4 and the reduced-connected-fibre degree-zero hypothesis give arbitrary base change for all graded pieces. The special Proj contracts exactly $C$. The common-log-resolution comparison identifies it with the actual contracted stable reduction.

## Construction of the reverse family and finite fibre

The earlier reverse assertion in `9716b3343a` was correctly retracted in `fb3b553a300d4bf75fd55392fa6ab38c37b4814e`: the intrinsic resolution supplied only a candidate, not a normalized family. The new `prop:extra-node-reverse-fibre` supplies the missing family on every generic-$U$ contracted stable trait through the explicit endpoint:

1. Integrality of the sole special component turns the generic relation $2K\sim0$ into principality of $2K_{\mathcal Z/T}$, so the underlying family is $\mathbb Q$-Gorenstein and its persistent non-Gorenstein locus extends to a section after finite base change.
2. Hacking's equation (2.1) and the paragraph following Remark 2.1 apply to this family. Its fixed locus lies over $s(t)=0$; persistence forces $s\equiv0$ and makes the completed local family a product of the $1/4(1,1)$ germ with the trait.
3. Blowing up that section gives a flat simultaneous Wahl extraction with no extra vertical surface. The complete-pullback coefficient is $1/2$ because the projection formula gives $0=W_D\cdot C+a_0C^2=2-4a_0$; the product germ makes it constant. This recovers $W_D$ and the resolved log class rather than merely the isolated central surface.
4. The generic and special pairs are stable and relatively ample, and the common-resolution section-ring identity identifies the actual resolved reduction. The normalized graph's opposite coordinate therefore lies over one fixed unnormalized coarse class. Finite normalization preimages make both endpoint graph fibres finite without any unibranching input.

For the graph normalization $\nu_G:G^\nu\to G$, the containments are read through $\nu_G$: above $z$ the possible points lie in $\nu_{\rm res}^{-1}([F_{\rm res}])\times\{z\}$, and above $y$ in $\{y\}\times\nu_{\rm con}^{-1}([F_{\rm con}])$. A positive-dimensional finite-type $\mathbb C$-fibre would have infinitely many closed $\mathbb C$-points, contradicting these containments. The stronger endpoint-to-endpoint neighbourhood comparison appearing in an earlier issue comment is not asserted here.

## Independent review

The clean proof is `research/coble-resolved-contracted-fibres/checks/18-proof.md`. Three members of `smx6wf2nc` reviewed its predecessor and found the neighbourhood overreach and a bad marking-coefficient derivation. After those corrections, three members of `smx6x2m4i` independently read all 62 lines of the final proof and returned no gap in the scoped finite-fibre statement. The jury checked and accepted all six reports. `research/coble-resolved-contracted-fibres/checks/20-model.md` records the final independent checks and `checks/19-read.md` records the self-reading. No swarm's aggregate status is used as proof.
