> **Correction (2026-12-02).** The review text below is preserved verbatim as a historical record. Its acceptance of the ambient-remarking counterexample is superseded by **prop:coble-ambient-marking-comparison** in [ksba.md](../../../writing/coble/stable-limits/ksba.md): transporting the Heegner normal also transports its perpendicular lattice and conjugates the stabilizer; the simultaneous pairs form one ambient marking orbit. The discriminant orbit calculation remains valid, but zero monodromy lengths do not supply geometric root realization. The open goals retain original #760's common-cusp equivalence and converse without fixing the other degeneration data, and #759's separate "differ only in their marked root" recovery assertion. The explicit fixed monodromy/IAS/limiting-Hodge/gluing formulation is a constrained variant. See [proof.md](../proof.md).

---

# Reading of the clean counterexample

Result: no gap found in the allowed-group formulation.

- The statement is the original marked-root injection: an isomorphism of actual stable pairs should force transport of the extra root by the actual $\Gamma_{\mathrm{Co},2}$. No normalized-closure or #671 claim is used.
- `thm:b2-zero-cusps` and `thm:cusp-diagram-tco(1)` supply a single $\Gamma_{\mathrm{En},2}$-orbit for $(\eta_5,\delta)$, $(\eta_5,r_{12})$ and $(\eta_5,r_{13})$. Therefore the initial marking and transporter can be chosen with the required actions while fixing the cusp line.
- AEGS Definition 2.6 is the exact degree-two compatibility condition: the transporter preserves it by belonging to $\Gamma_{\mathrm{En},2}$. This answers the first independent review's relative-marking objection to the discarded non-$\Gamma_{\mathrm{En},2}$ matrix.
- AEGS Example 4.14 supplies a real Kulikov/dlt/stable model. The folded-label map sends $12$ and $13$ to K3 nodes $17$ and $18$, whose lengths are zero. Label $14$ maps to node $19$ with length two and is not claimed zero.
- The inverse identity $h_1^{-1}(r_{13})=h_0^{-1}(r_{12})$ preserves the actual vanishing representative. The same actual family and stable pair therefore remain, with no second smoothing inferred from a cone.
- Projection to $W=A_{U(2)}$ yields $q_W(r_{12}/2)=1$, $q_W(r_{13}/2)=0$, and $\eta_5/2\mapsto0$. The actual subgroup preserves this invariant, so signs and cusp translations cannot identify the roots. This verifies every case needed for the counterexample and does not overstate what a cone proves.
- The result is confined to refuting the forward marked-root Torelli assertion and answering the cusp-five comparison by coincidence. The normalized arithmetic restriction, the decorated orbit theorem, the conditional transport lemma and #671 Target B remain outside its conclusion.
- Every open form at the base was checked. `conj:no_moduli_loss` is replaced by the example, the residual problem and cusp-five question by their answers, `writing/open-questions.md` by the refutation, and the Heegner report by the exact scope. The direct stable-pair constancy and Target B statements stay open.
