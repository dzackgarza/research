# Notes

The accepted extra-node argument is retained without review. This goal enlarges its normal irreducible vertical-one-prime/single-Wahl mechanism to arbitrary additional Du Val points. The new necessary input is not another numerical null-set bound: a simultaneous Du Val resolution and specialization of the actual integral degree-two class.

Artin, *Algebraic construction of Brieskorn's resolutions*, Theorem 2, supplies the simultaneous RDP resolution after finite extension, possibly as a regular proper algebraic space. Liedtke--Matsumoto, Proposition 3.1, reads and applies that exact theorem; no projectivity of the simultaneous resolution is required. The original arXiv:1411.4797v3 source is in `../coble-resolved-contracted-fibres/work/sources/`.

Forward and reverse are distinct: forward begins with the actual stable resolved family and identifies its increased-weight relative log canonical model; reverse extracts the persistent Wahl section in the actual contracted family and then uses specialization to prove stability of the extracted pair. Neither argument claims stability from the isolated central surface.

Success requires the explicit polarization class, not separate nullity. Let $X_0\to Z_0$ extract the quarter point, and let $\nu:P_0\to X_0$ resolve the remaining Du Val points. If $H_0$ is the specialized integral degree-two class, then $2H_0=\nu^*\mu_0^*\bar W_0$ in $\operatorname{Pic}(P_0)\otimes\mathbb Q$, with $H_0$ nef and null exactly the quarter and ADE curves. The proof then checks positivity of $2H_0-C/2$ on every curve. Arbitrary coefficient-changing specialization still uses an actual high-degree Veronese, not a claim about all reflexive pluricanonical powers.

Type II/III and wholly different non-Gorenstein singularities are outside this goal: multiple vertical primes need not be principal, and arbitrary central singularities need not admit this simultaneous resolution.

## High-weight repair

The increased-coefficient class is null on the retained $(-4)$-curve, so ample Serre vanishing is invalid for it. Prove a general trait lemma: from fibrewise $g_t:X_t\to Z_t$ with $L_t=g_t^*M_t$, $M_t$ ample, and $Rg_{t*}\mathcal O=\mathcal O$, obtain vanishing after pushforward, finite-free positive graded pieces with arbitrary base change, finite generation, flat relative Proj, and both expected fibre contractions. Apply it to high weight after proving the quarter-germ higher-direct-image vanishing using $0\to\mathcal O_C(4n)\to\mathcal O_{(n+1)C}\to\mathcal O_{nC}\to0$ and formal functions. Integral intersections are asserted only for integral Cartier classes; $H_0=r_*H_S$ is integral Weil, hence Cartier on the smooth $P_0$. The cyclic index-cover total family is flat over the trait, not flat of rank two over the singular surface.

## Independent acceptance of the repair

`smx74se42` accepted all three reports: m1 trait/base change and actual stable reductions, m2 quarter germ/integral/cover, and m3 finite fibres/common open/scope. The old gate is retracted. New cohomological evidence comes from the proof itself, not from `13-repair-computation.out`, which checks only arithmetic/text guards. The pinned base defect is gone; the source check has no new finding on the touched page beyond the old line-672 URL. No zero-degree or normal-klt/Type I theorem was attempted.
