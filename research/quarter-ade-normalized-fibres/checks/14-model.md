# Independent review of the high-weight repair

The replacement review was `smx74se42` (`moonshotai/kimi-k3.1-pro`, three members, maximum reasoning). Every member supplied a complete report, independently read by the orchestrator before verdict. All three reports were accepted; aggregate `solved` is not used as the evidence.

## Direction (1): trait lemma and actual stable reductions — m1

File: `.ultramath/smx74se42/m1/audit-direction1.md`. The reviewer checked the fibre hypotheses, $Rg_{t*}\mathcal O=\mathcal O$ and projection/Leray, ample-target-only Serre vanishing, Stacks 0B91 and degree zero, special-ring generator lifting and per-degree Nakayama, total generation and flat homogeneous Proj charts, arbitrary base change, and common-log-resolution identification of the actual stable reductions. It reported no gap. I independently rechecked those steps and accepted m1 on 2026-12-03.

## Direction (2): quarter germ, integrality, cover and coefficients — m2

File: `.ultramath/smx74se42/m2/direction-2-audit.md`. The reviewer checked the trait-flat cover; $\mathcal O_C(-nC)=\mathcal O_C(4n)$ and $\mathfrak m^n/\mathfrak m^{n+1}$ thickening identification; induction in every positive cohomological degree; 02OC plus faithful flat completion; $Rg_*\mathcal O=\mathcal O$; integral Weil-hence-Cartier specialization and $4H_0^2$ from the two pullback identities; and both crepant coefficient identities. It reported no gap. I independently verified the sign and thickening-map comparisons and accepted m2 on 2026-12-03.

## Direction (3): finite fibres, common open comparison and scope — m3

File: `.ultramath/smx74se42/m3/review.md`. The reviewer checked actual trait realization in both directions, uniqueness only of opposite unnormalized classes, finite normalization and graph normalization, closed-point proof of finite scheme fibres, and direct verification of Stacks 0BFP(3): reduced Noetherian source, normal targets, finite fibres. It also checked the subtle matched-$y=\pi_0(g)$ quantifier, all branch/singularity limitations, and unchanged global #650/#671 prose. It reported no gap. I independently rechecked those statements and accepted m3 on 2026-12-03. This separate language/scope review covers the complete feature artifact; the mathematical-auditor-priming file named by policy was unavailable because the repository's `.agents` link is dangling in this VM, so no priming-file-specific audit is claimed.
