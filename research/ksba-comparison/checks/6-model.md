# Independent mathematical review of the reverse counterexample

Reviewer: `smx624lfv/m2`, `moonshotai/kimi-k3.1-pro`, direction d3, working independently of the initial Type II candidate.

The coordinating referee accepted `.ultramath/smx624lfv/m2/REPORT.md` after:

- reading it against AEGS Definition 5.1 and Lemma 5.8, Proposition 4.8 and Corollary 4.9, Theorem 5.9, and Section 7.4;
- rerunning `typeii_rays.py`, whose output reproduced the reviewed audit byte-for-byte;
- checking the explicit rational tube partner and the stable-reduction construction;
- checking that the common $r_{12}$ decoration is a boundary decoration, not a second persistent nodal class;
- checking that stable-surface component types distinguish the actual pairs, rather than merely distinguishing normalized boundary points.

Additional accepted reverse-direction reviews:

- `.ultramath/smx624lfv/m3/F1-report.md`: gives a fixed Picard--Lefschetz operator $N$ and admissible nilpotent-orbit arcs, with uncountably many pair-internal $j$ values over the modular boundary contradicting a single transform per $j$.
- `.ultramath/smx624lfv/m1/F1-report.md`: gives explicit positive tube coordinates, a plane-preserving permitted $r_{13}$ marking, and a one-component Type II pair against the three components of the accepted Type III pair.
- `.ultramath/smx624lfv/m6/F1-typeIII-report.md`: gives two Type III pairs with distinct retained ADE root configurations and the same $r_{12}$ decoration.

Three independent geometric realizations therefore supplement the accepted Type II--Type II counterexample. All four reverse results were accepted by the coordinating referee after reading their realization and nonisomorphism steps. They are consistent with one another, so the both-directions conclusion does not rest on any single realization route.

The accepted conclusion is limited to refuting the reverse marked-root implication. It does not claim direct regular Coble normal forms, `prob:restricted-semifan`, or #671 Target B.
