# research#650: both marked-root implications refuted; direct residual open

The forward marked-root injection and the explicitly requested converse are both false at cusp five, on actual stable pairs.

Forward: one AEGS cusp-five degeneration has two permitted degree-two Enriques markings with exactly the same KSBA stable pair but marked roots $12$ and $13$ in different actual $\Gamma_{\mathrm{Co},2}$-orbits. The transporter lies in $\Gamma_{\mathrm{En},2}$ and preserves the literal cusp line, satisfying AEGS Definition 2.6. The inverse identity $h_1^{-1}(r_{13})=h_0^{-1}(r_{12})$ preserves the actual vanishing class, while $q_W(r_{12}/2)=1\ne0=q_W(r_{13}/2)$ obstructs every smaller-group transporter, even after signs and cusp translations.

Converse: two actual Type II stable degenerations have literally the same extra $r_{12}$ decoration, hence identity transport in $\Gamma_{\mathrm{Co},2}$, but nonisomorphic stable pairs. Explicit isotropic radicals and tube arcs in the actual degree-two Coble locus, followed by stable reduction, yield central stable pairs of component types $\widetilde C_6+\widetilde C_2$ and $\widetilde C_4+\widetilde C_4$. Their different component types prove nonisomorphism; no cone comparison or second persistent nodal class is used. The permanent audit `computations/reports/coble_650-cusp-five-typeii-rays.py` reproduces the independently reviewed ray audit byte-for-byte.

Substantive revision: `e7343d5503`.
- `ksba.md`: the accepted forward counterexample plus new `ex:coble-reverse-marked-root-fails` with tube-realization, stable-component proof and exact-citation chain.
- `open-questions.md`: both marked-root failures recorded; normalized restriction and direct residual kept distinct.
- `research/ksba-comparison/`: independent model/computation checks and gate entries `REFUTED #2` and `REFUTED #7`.
- Documentation: source checking exits 0 and all four edited book pages render without LaTeX or diagram errors (only expected one-page cross-reference warnings).

The normalized arithmetic restriction and normalized stable-pair closure are unchanged. The arithmetic orbit partition $\{12\},\{13,14\}$ remains valid, but not a stable-pair separation. The direct root-marked ADE/dlt resolution and component/conductor/gluing normal forms in `prob:restricted-semifan` are still open, independently checked in `.ultramath/smx624lfv/m4/F2-report.md`. #671 Target B and #669's direct degeneration work also remain open. #784, #860 and conditional cusp-245 material are not used as substitutes. Independent contribution reviews `.ultramath/smx63gsbj/m1/REVIEW.md` and `smx63gsbj/m2/REPORT.md` independently accept the F1 evidence and replay (byte-identical transcript with recorded SHA-256), and accept recovery of F3: source exit 0 and inspection of all four generated HTML pages. Both return `tasks_appended` for the full original request, identifying exactly the direct root-marked ADE/dlt resolution, prescribed regular actions, contractions and component/conductor/gluing normal forms as unresolved.

Therefore the current revision is not contribution-aligned for the full A7 request and is not a completed push candidate. These verdicts were reviewed and accepted by the coordinating referee; no workflow delivery, main integration or issue closure was performed.
