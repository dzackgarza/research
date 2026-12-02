# research#650: marked-root Torelli refuted at cusp five

The remaining A7 marked-root injection is false. In the AEGS cusp-five degeneration, there are two permitted degree-two Enriques markings whose marked $T_{\mathrm{Co}}$-roots are labels $12$ and $13$, but whose KSBA stable pair is exactly the same. B2 and `thm:cusp-diagram-tco(1)` put the initial marking and transporter in $\Gamma_{\mathrm{En},2}$ and preserve the literal cusp line. Thus AEGS Definition 2.6 remains satisfied; the earlier non-$\Gamma_{\mathrm{En},2}$ shortcut is not used.

The vanishing representative is unchanged: $h_1^{-1}(r_{13})=h_0^{-1}(r_{12})$. The underlying K3 family, Enriques dlt quotient and stable pair are unchanged. Folded labels $12$ and $13$ both have zero monodromy coordinate, confirming compatibility with this actual model. Nonetheless $q_W(r_{12}/2)=1$ and $q_W(r_{13}/2)=0$ on $W=A_{U(2)}$, with $\eta_5/2$ projecting to zero. Every element of the actual $\Gamma_{\mathrm{Co},2}$ preserves this invariant, so no root transporter exists, even modulo signs and cusp translations. Hence the identity stable-pair isomorphism does not induce $\Gamma_{\mathrm{Co},2}$ transport. The explicit cusp comparison is answered by coincidence, not separation.

Changes on main candidate `a4b55b3d44`:
- `writing/coble/stable-limits/ksba.md`: the residual marked-root problem is replaced by `ex:coble-no-moduli-loss-counterexample` and its proof; the cusp-five question is answered by `rmk:cusp-five-stable-pairs`.
- `writing/open-questions.md`: the marked-root injection is marked refuted; Target B is kept open separately.
- `writing/coble/heegner-report/coble-heegner-research-report.md`: normalized closure stays independent of root separation, and direct comparison/Target B stay open.

Evidence: `/opt/math/bin/python computations/reports/coble_650-cusp-five-marking-audit.py` exits 0; an independent replay of `computations/reports/coble_759-cusp5-discriminant-and-orientation.py` passes. Two independent mathematical reviews, `smx60a6uy/m1/gent-counterexample.md` and `smx60a6uy/m2/REPORT-v2.md`, accept the result. The ledger gate is `REFUTED #2`. Acceptance details are in `computations/reports/650-acceptance-item-by-item.txt`.

Scope: the normalized arithmetic restriction and normalized stable-pair closure are unchanged. The arithmetic orbit partition and conditional decorated transport are unchanged. #671 Target B and the direct degeneration work remain open. #784 and #860 are not used, and cusp-245 is not substituted for regular realization. Documentation source checks show no findings on the touched pages; the one-page render fails on `withBinaryFile: does not exist`, so no render pass is claimed.
