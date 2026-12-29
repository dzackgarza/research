# Diagrams

Conventions:

1. @{term:def:coxeter-vinberg-diagram/initial-white} vertices: $v^2 = -2$.

2. @{term:def:coxeter-vinberg-diagram/initial-black} vertices: $v^2 = -4$.

## Classical and affine Dynkin diagrams

{{< include ../tables/dynkin-diagrams.md >}}

### Mirror move algorithm

* * *

::: {#fig-appendix-1 .figure}
\input{tikz/fig_Coxeter_Diagram_L_Co_1.tex}

@{term:def:coxeter-diagram/coxeter-diagrams} for $T_\Co$ and $\ten$ @{term:def:elliptic-subdiagram/parabolics}.
:::

* * *

::: {#fig-appendix-mirror-moves-enriques .figure}
\begin{tikzpicture}
\pic {object=mirror-moves/enriques};
\end{tikzpicture}

@{term:def:mirror-move/initial-mirror-moves} for the @{term:def:enriques-lattice/enriques-lattices}.
:::

* * *

::: {#fig-appendix-2 .figure}
\begin{tikzpicture}
\pic[mirror targets=all] {object=mirror-moves/coble};
\end{tikzpicture}

Geometric cusp correspondence (Coble).
:::

* * *

::: {#fig-coxeter-diagrams .figure}
\input{tikz/fig_Coxeter_Diagram_L_Co_1.tex}

The @{term:def:coxeter-diagram} of $L_{\Co, 1} \definedas \generators{2} \oplus E_8(2)$.
:::
