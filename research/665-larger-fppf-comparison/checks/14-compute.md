# Atlas recomputation

Command: `(cd research/665-larger-fppf-comparison/checks && python3 atlas_compute.py)`

Exit status: 0. Full output: `atlas_compute.out`.

The independent SymPy substitution over all 32 monomial/exchange labels gives $|P|=32$, $|\operatorname{Stab}(f_0)|=8$ and six square-one labels in the central fibre. Over the whole $t$-line it leaves $\{1,\tau,r,\tau r\}$, isomorphic to $C_2^2$, with four square-one labels. Both independent-sign equalizers are $-2txy$, so the extra labels are cut out scheme-theoretically by $t=0$. This checks the finite stabilizer/count and nonflatness claims only; it is not a proof of the geometric reconstruction.
