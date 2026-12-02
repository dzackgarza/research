# Overview

::: {.theorem #thm:baily-borel-compactification title="The Baily--Borel compactification"}

Let $G$ be a connected semisimple $\QQ$-group with trivial center whose symmetric space (@def:hsd-symmetric-space) $X = K\backslash G_\RR$ is a bounded domain, and let $\Gamma$ be an arithmetic group (@def:arithmetic-group) (@def:group) of automorphisms of $X$.
Let $X^*$ be the union of the rational boundary components of $X$ with the Satake topology, and let $V^* = X^*/\Gamma$ be the compactification of $V = X/\Gamma$.
Then $V^*$ is the disjoint union of finitely many quotients $V_i = F_i/\Gamma(F_i)$ of rational boundary components $F_i$, with $F_0 = X$.
The space $V^*$ is an irreducible normal analytic space, in which each $V_i$ is a locally closed (@def:locally-closed-subset) analytic subspace [@BB66, 10.1, Thm. 10.4].
There are finitely many automorphic forms of one weight whose map $V^*\to\PP^N$ is an isomorphism (@def:isomorphism-of-objects) onto a normally projective subvariety (@def:closed-subvariety) of $\PP^N$ [@BB66, Thm. 10.11].

:::

::: {#fig-baily-borel-schematic .figure}
\input{tikz/baily_borel_schematic.tikz}

The Baily--Borel compactification of $F_{2d} = D_{L_{2d}}/\Gamma_{L_{2d}}$.
:::

::: {#fig-coxeter-fan-cone .figure}
\input{tikz/hyperbolic_cone_fundamental_domain.tikz}

A fundamental polyhedron $P$ for the Weyl group of a hyperbolic lattice acting on the positive cone $\mcc$, together with its images under the reflections in the walls of $P$; the Coxeter fan is the resulting decomposition of $\mcc$.
Such a polyhedron is computed by Vinberg's algorithm [@Vin75, §1.4].
:::

::: {.conjecture #conj:coble-ksba-semitoroidal-morphism title="The unpolarized Coble compactification and its semifan"}

Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

The original unpolarized goal is to construct a geometric compactification of the intrinsic Coble surface moduli, with its actual objects, isomorphisms and stable limits, and to compare it with the arithmetic period quotient $F_\Co$. A KSBA realization must specify the relative pair functor, divisor and coefficients and prove the independence or descent of any auxiliary polarization; the notation $\overline F_\Co^{\mathrm{KSBA}}$ does not define that missing datum. This is @qst:coble-unpolarized-compactification and research#671.

For that specified geometric compactification, the conjectural comparison is a morphism from its normalization to a semitoroidal compactification $\overline F_\Co^{\{\mathcal F_I\}}$, for a compatible collection of semifans at the zero-dimensional cusps. At a cusp represented by $v_1$, the relevant Coxeter fan is the fan in the hyperbolic cusp lattice $v_1^\perp/\ZZ v_1\cong I_{1,8}(2)$, not a hyperbolic fan of the signature-$(2,9)$ lattice $T_\Co$. The proposed refinement/coarsening and wall relevance must be established for the actual geometric stable divisor. The intended boundary description is by explicit stable component pairs, their conductor and gluing, constructed from the corresponding integral-affine and sub-Dynkin data.

The chosen degree-two and plane-presentation KSBA closures and their normalized arithmetic semitoroidal comparisons are already @cor:coble-polarized-semitoroidal-closures. They are inputs to the full comparison, not replacements for the unpolarized geometric goal. Research#650 owns the comparison, research#679 the actual divisor semifan, and research#669/#740 the stable constructions and constancy/reconstruction.
:::

## Acknowledgements
I would like to thank my advisor Valery Alexeev for his guidance and support throughout this project.
I thank Luca Schaffler and Philip Engel for many useful discussions.
I would also like to gratefully acknowledge financial support from the Office of the Graduate School of the University of Georgia and the Research and Training Group in Algebra, Algebraic Geometry, and Number Theory at the University of Georgia.
