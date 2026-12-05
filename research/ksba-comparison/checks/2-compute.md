> **Scope correction (2026-12-02).** The arithmetic run description below is retained verbatim. Its discriminant projections, folded lengths and pairings do not establish the withdrawn geometric remarking conclusion. The current deduction is **prop:coble-root-orbits-cusp-five**, together with the marking comparison **prop:coble-ambient-marking-comparison** in [ksba.md](../../../writing/coble/stable-limits/ksba.md). The current goals retain original #760's common-cusp equivalence, including its converse without fixing the other degeneration data, and #759's separate "differ only in their marked root" recovery assertion. The explicit fixed monodromy/IAS/limiting-Hodge/gluing formulation is a constrained variant. See [proof.md](../proof.md).

---

# Recomputation of the finite witness

Command:

```
/opt/math/bin/python computations/reports/coble_650-cusp-five-marking-audit.py > computations/reports/coble_650-cusp-five-marking-audit-run.txt 2>&1
```

Exit status: 0. Sage import: `/opt/math/lib/python3.12/site-packages/sage/__init__.py`.

The run independently verifies:

- the original non-$\Gamma_{\mathrm{En},2}$ matrix's form, fixed vectors and root swap, and rejects it as a relative degree-two marking after finding defects in both discriminant summands; the identity passes the same test. This negative test is not used by the replacement proof;
- $q_W=1,0,0$ for $r_{12},r_{13},r_{14}$ and zero projection for $\eta_5$, distinguishing $r_{12}$ from the other two even after signs and cusp translations;
- raw K3-node lengths $(0,0,0,2)$ at $16,17,18,19$, hence folded-label lengths $(0,0,0,2)$ at $11,12,13,14$; only labels $12$ and $13$ are used and both vanish;
- all square and orthogonality checks for $\delta,r_{12},r_{13},r_{14},\eta_5$.

The earlier discarded direct-index output $(1,0,0,0)$ was a code error, not evidence. The corrected mapping is read from `coble_irrelevant-marking-face-run.txt` and independently checked. No capped orbit search is used for nonexistence: the distinguishing invariant applies to every element of $R_{\mathrm{gent}}$, hence to its positive subgroup.
