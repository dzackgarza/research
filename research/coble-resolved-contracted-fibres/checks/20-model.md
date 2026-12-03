# Independent model checks of the revised finite-fibre proof

Kind: `model`. Candidate: `checks/18-proof.md`; the reviewers did not write it.

Three members of `smx6x2m4i`, running `moonshotai/kimi-k3.1-pro`, independently read all 62 lines of the revised candidate and reported no definite mathematical gap. The jury read their reports and the cited arguments before accepting them.

1. **Logic and normalized points** — `m1/report-18-logic.md`. The closed-C-point quantifier and the high-weight-family realization were checked. Both finiteness containments are understood through the finite graph normalization. No equality of opposite normalized coordinates, normalization injectivity, unibranching, or neighbourhood comparison is required.
2. **Forward ring and common resolution** — accepted submission on direction d2. The increased-weight class, nef/big and klt hypotheses, fibrewise Fujino applications, arbitrary-base-change hypotheses, coefficients on the common log resolution, and the zero contracted-side discrepancy difference were checked. The repaired marking coefficient follows from the projection formula, not from bare intersection of a pullback with the exceptional curve.
3. **Q-Gorenstein extraction and relative flatness** — accepted submission on direction d3. The generic relation and integral vertical twist, CM dualizing base change, Hacking equation (2.1) and Remark 2.1, persistent non-Gorenstein section, fourth-Veronese blowup, faithfully flat descent, marking, and actual-family identification were checked. Official Stacks 0C0Z and 0B91 were also checked.

Prior review `smx6wf2nc` used `deepseek/deepseek-v4.1-flash`. Its findings against `checks/17-proof.md` were bounded and incorporated before this final read: the optional endpoint-to-endpoint neighbourhood assertion was removed; trajectories are quantified over closed graph points; the marking coefficient is derived by $0=W_D.C+a_0C^2=2-4a_0$; singularity wording and discrepancy wording were corrected. The final reports above are checks of `checks/18-proof.md`, not merely repeats of the earlier round.

Verdict: PASS for the exact scoped statement that both normalized graph-projection fibres over the two explicit extra-node endpoints are finite. This is not independent verification of full #650, any global graph projection, unibranching, or higher-stratum comparison.
