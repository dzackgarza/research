# Exact checks retained for the final endpoint result

At the final worktree after the manuscript repair, both commands exited 0:

- `python3 computations/reports/coble_650-fixed-pencil-first.py`
- `python3 computations/reports/coble_650-fixed-pencil-charts.py`

`diff -u` against `computations/reports/coble_650-fixed-pencil-first-run.txt` and `coble_650-fixed-pencil-charts-run.txt` was empty in both cases. Final outputs are `checks/final-first.out` and `checks/final-charts.out`.

Independently of those renewed scripts, the final geometric review checked the decisive intersection computations rather than accepting a pattern: $C^2=-4$, $W_D.C=2$, $D_0.C=0$, $D_0^2=8\varepsilon^2$, the resolved square $7\varepsilon^2$, and $0=W_D.C+a_0C^2=2-4a_0$, so the exceptional marking coefficient is $a_0=1/2$. Hacking's specialization is $n=2,a=1$, with action $(-1,-1,-1)$ and fixed locus $\{x=y=z=0,s=0\}$. These calculations are in `smx6wf2nc/m3/checks-17-direction3.md` and the final accepted direction-d2 review.

No bounded enumeration, new numeric search, or swarm aggregate verdict substitutes for this exact computation. In particular, the earlier $2^{15}$ subset classification was not rerun and is not an input.
