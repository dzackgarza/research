# Cusp diagrams of the Enriques, Coble and Sterk moduli spaces {#sec-cusp-diagrams-by-moduli-space}

The archived working picture @fig-archived-cusp-correspondence-sketch juxtaposes the Enriques and Sterk boundary curves and marks proposed correspondences between their labelled cusps. The maps and @{term:def:lattice/lattice} obstructions are given in @sec-enriques-coble-correspondence.

![An archived working diagram of cusp correspondences, including tentative identifications and symmetry checks.](/rendered/valery_colorful_diagram.png){#fig-archived-cusp-correspondence-sketch}

## The Enriques moduli space

@fig-enriques-cusps is the cusp diagram of the moduli space $\fen$ of unpolarized @{term:def:enriques-surface/enriques-surfaces} (see [@AEGS25, Fig. 3]), and @fig-enriques-coxeter-diagrams gives the corresponding @{term:def:coxeter-diagram/coxeter-diagrams}.

::: {#fig-enriques-cusps .figure}
\input{tikz/fig_Cusp_Diagram_En.tex}

Cusp diagram for $\fen = F_{\EnriquesInvariants}$ corresponding to $\ten = U \oplus E_{10}(2)$.
:::

The @{term:def:mirror-move/mirror-moves} of @sec-mirror-moves in @fig-mirror-moves-enriques-simplified give the same diagram.

::: {#fig-mirror-moves-enriques-simplified .figure}
\begin{tikzpicture}
\pic {object=mirror-moves/enriques};
\end{tikzpicture}

The @{term:def:mirror-move/mirror-moves} for $\sen = \EnriquesInvariants_1$.
:::

::: {#fig-enriques-coxeter-diagrams .figure}
\input{tikz/fig_Coxeter_Diagrams_En_10_10_0_10_8_0.tex}

@{term:def:coxeter-diagram/coxeter-diagrams} $G_{\EnriquesInvariants_1} = G_{E_{10}(2)}$ and $G_{(10, 8, 0)_1} = G_{U \oplus E_8(2)}$.
:::

For the upper diagram, number the ten vertices along its nine-vertex chain and its branch as in the archived $E_{10}$ drawing. Its @{term:def:cartan-matrix} is $A=2I_{10}-\operatorname{Adj}(T_{2,3,7})$, with @{term:def:signature-two-tits-building/edges}
$$
(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(7,10).
$$
Thus the Gram matrix of the norm-$-2$ roots of $E_{10}\cong\mathrm{II}_{1,9}$ in this @{term:def:weyl-chamber/simple-system} is $-A$, and the norm-$-4$ roots in $E_{10}(2)$ have Gram matrix $-2A$. These are the conventions of [@AE22, Fig. 3].

The @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} for $\EnriquesInvariants$ and $(10, 8, 0)$ are shown in @fig-enriques-maximal-parabolics-10-10-0 and @fig-enriques-maximal-parabolics-10-8-0 respectively.

::: {#fig-enriques-maximal-parabolics-10-10-0 .figure}
\input{tikz/fig_Maximal_Parabolic_E8_2_En_10_10_0.tex}

The unique [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} $\wE_8(2)$ in $\EnriquesInvariants_1$, corresponding to the one-cusp $(8, 8, 0)_0$ in $\fen$.
:::

::: {#fig-enriques-maximal-parabolics-10-8-0 .figure}
\input{tikz/fig_Maximal_Parabolics_E8_B8_En_10_8_0.tex}

The two [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolics} $\wE_8(2)$, $\wB_8(2)$ in $(10, 8, 0)_1$ corresponding to the 1-cusps $(8, 8, 0)_0$ and $(8, 6, 0)_0$ respectively.
:::

::: {.example #ex:enriques-10-8-0-parabolic-types title="The types of the maximal parabolics of $G_{(10,8,0)_1}$ and $G_{(9,9,1)_1}$"}

In @fig-enriques-coxeter-diagrams the diagram $G_{(10,8,0)_1}$ has nine roots of square $-4$, numbered $1,\ldots,9$ as the diagram $E_9$ in Bourbaki's numbering, and one root $10$ of square $-2$, joined to root $9$ by an @{term:def:signature-two-tits-building/edge} of weight $4$.
The diagram $G_{(9,9,1)_1}$ of @fig-coble-coxeter-diagrams has eight roots of square $-4$, numbered as $E_8$, and one root $9$ of square $-2$, joined to root $8$ by an @{term:def:signature-two-tits-building/edge} of weight $4$.
For roots $h_i$, $h_j$ joined by an @{term:def:signature-two-tits-building/edge} of weight $m$, $\abs{h_i\cdot h_j} = \sqrt{h_i^2h_j^2}\cos(\pi/m)$, so $h_i\cdot h_j = 2$ for each @{term:def:signature-two-tits-building/edge} of both diagrams.

1. On the vertex set $\theset{1,\ldots,9}$ of $G_{(10,8,0)_1}$, minus the Gram matrix of the roots is $2$ times the @{term:def:cartan-matrix} of $\wE_8$, so this @{term:def:elliptic-subdiagram/parabolic} is $\wE_8(2)$.
2. On the vertex set $\theset{2,\ldots,10}$ of $G_{(10,8,0)_1}$, minus the Gram matrix of the roots is $2$ times the Gram matrix of the simple roots $-(e_1+e_2), e_1-e_2, \ldots, e_7-e_8, e_8$ of $\wB_8$, whose @{term:def:2elementary-roots/short-roots} have square $1$ as in @def:root-system-Bn-Cn. So this @{term:def:elliptic-subdiagram/parabolic} is $\wB_8(2)$.
3. On the vertex set $\theset{2,\ldots,9}$ of $G_{(9,9,1)_1}$, the same [comparison]{.other-sense} with $\wB_7$ gives $\wB_7(2)$.

Each of these matrices is @{term:def:definiteness/positive-semidefinite} of @{term:def:rank-of-free-module/rank} $8$, $8$ and $7$ respectively.
This is a computation in SageMath with [exact]{.other-sense} rational [arithmetic]{.other-sense}.
:::

## The Coble moduli space

The same @{term:def:mirror-move/mirror-moves} give the cusp diagram of the quotient $F^{\mathrm{un}}_\Co = \bD(T_\Co)/\Orth(T_\Co)$ (@def:gamma-co-groups) in @fig-coble-cusps.

::: {#fig-coble-cusps .figure}
\input{tikz/fig_Cusp_Diagram_Co.tex}

Cusp diagram for $F^{\mathrm{un}}_\Co = F_{(11, 11, 1)}$ where $T_\Co = \generators{2} \oplus E_{10}(2)$.
:::

@fig-coble-coxeter-diagrams draws the @{term:def:coxeter-diagram} of $(9,9,1)_1$; @thm:coble-cusp-chamber states its bond list, its $f$-vector and its one ideal vertex. The Enriques-side diagrams are the folded diagrams of [@AEGS25, Fig. 7; @AEGS25, Fig. 8].
The 1-cusps are determined by the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of $(9, 9, 1)_1$, in @fig-coble-cusp-9-9-1-parabolics.

::: {#fig-coble-coxeter-diagrams .figure}
\begin{tikzpicture}
\pic {object=coxeter/vinberg-9-9-1};
\end{tikzpicture}

The @{term:def:coxeter-diagram} $G_{(9,9,1)_1} = G_{\generators{2} \oplus E_8(2)}$.
:::

::: {#fig-coble-cusp-9-9-1-parabolics .figure}
\input{tikz/fig_Maximal_Parabolic_B7_2_Co_9_9_1.tex}

The unique @{term:def:parabolic-subdiagram} $\wB_7(2)$ of $(9, 9, 1)_1$, corresponding to single one-cusp $(7, 7, 1)_0$ in $F^{\mathrm{un}}_\Co$.
:::

::: {.example #ex:coble-cusp-9-9-1-parabolic title="The 1-cusps adjacent to the 0-cusp of $F^{\mathrm{un}}_\Co$"}

By @thm:coble-cusp-chamber, exactly one of the nine one-node deletions of the @{term:def:coxeter-diagram} $G_{(9, 9, 1)_1}$ is @{term:def:elliptic-subdiagram/parabolic}, and it has type $\tilde B_7(2)$ (@fig-coble-cusp-9-9-1-parabolics).
So, for the @{term:def:group/group} $\Orth^+(T_\Co)$, the $0$-cusp [represented]{.other-sense} by $v_0$ is incident to exactly one $1$-cusp, and its boundary @{term:def:lattice/lattice} is $(7,7,1)_0$.
For the @{term:conv:stable-subgroup/stable} @{term:def:group/group} $\widetilde\Orth^+(T_\Co)$, the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $T_\Co$ form $527$ @{term:def:group-orbit/orbits}, one for each nonzero @{term:def:descent-class/isotropic-class} of $A_{T_\Co}$ (@thm:coble-zero-cusp-count(2), one @{term:def:group-orbit/orbit} per class by @thm:coble-integral-lifting-fibre(1), (2)).
At cusp $2$ of $\fentwo$, the @{term:def:facet-maximal-face/facet} of the unique @{term:def:coxeter-vinberg-diagram/white} node $r_{10}$ has the nine-wall diagram $G_{(9,9,1)_1}$ with the induced bond $8-9$ double (@prop:facet-angles-aegs), and all nine @{term:def:coxeter-vinberg-diagram/white} candidates of [@AEGS25, Fig. 7; @AEGS25, Fig. 8], have perpendicular @{term:def:lattice/lattice} $T_\Co$ (@prop:cusp-white-root-complements).

:::

## Sterk's moduli space and the K3 cusps

::: {#fig-sterk-cusp-diagram .figure}
\begin{tikzpicture}
\pic {object=bb-cusps/fen2};
\end{tikzpicture}

Sterk's cusp diagram for $\fentwo$.
:::

The one-cusps incident to a zero-cusp of $\fentwo$ are [represented]{.other-sense} by @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of the Vinberg diagram of $U\oplus E_8^2$ or $U(2)\oplus E_8^2$ that are invariant under the corresponding one of the five @{term:def:folding-bc} @{term:def:endomorphism-monoid/involutions}. At cusps $3$ and $5$, the diagram must also contain the roots in which the @{term:def:endomorphism-monoid/involution} includes @{term:def:reflection-in-a-vector/reflections}: $\alpha_{20}$ for cusp $3$, and $\alpha_1,\alpha_3,\ldots,\alpha_{15}$ for cusp $5$. Indeed, a one-cusp is an @{term:def:isotropic-subspace/isotropic} plane in the fixed @{term:def:lattice/lattice}, and an invariant [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} records its @{term:def:isotropic-subspace/isotropic} line in the boundary @{term:def:lattice/lattice} (see [@AEGS25, §3D]).

The blue @{term:def:coxeter-subdiagram} in each published panel is the invariant [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic}; the panel label identifies the incident one-cusp, and the adjacent folded diagram gives its Enriques @{term:def:elliptic-subdiagram/parabolic} type. Crosses mark @{term:def:reflection-in-a-vector/reflection} roots. The two degree-four K3 one-cusp types $E_8D_8$ and $D_{16}$ have no @{term:def:form-axioms/symmetric} [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} under these @{term:def:endomorphism-monoid/involutions}, so they have no preimage one-cusp in $\fentwo$ [@AEGS25, §3D].

The invariant [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolics} and their folded types appear in [@AEGS25, Figure 7, p. 594] for cusp $2$ and Figure 8, p. 595 for cusps $1,3,4,5$. Their folded diagrams are computed from the root data in @prop:facet-angles-aegs.

::: {#fig-k3-cusp-18-2-0-vinberg .figure}
\begin{tikzpicture}
\pic[root labels=index] {object=coxeter/vinberg-18-2-0};
\end{tikzpicture}

The $22$-node Vinberg diagram of $(18,2,0)_1$, with indices $1$ through $22$ used for its diagram automorphisms.
:::

In the [source]{.other-sense}'s root indexing $\alpha_0,\ldots,\alpha_{21}$, the $\widetilde E_7^2\widetilde C_2$ [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} supplies a relation between its two expressions for the same @{term:def:isotropic-subspace/isotropic-vector}:
$$
\alpha_{16}+\alpha_{20}+\alpha_{18}
=\alpha_1+2\alpha_2+3\alpha_3+4\alpha_4
+3\alpha_5+2\alpha_6+\alpha_7+2\alpha_{17}.
$$
The figure uses labels $1,\ldots,22$, so its displayed label $j$ denotes the [source]{.other-sense}'s $\alpha_{j-1}$ [@AEGS25, §3D].

The degree-four K3 cusp with boundary @{term:def:lattice/lattice} $(18,0,0)_1\cong U\oplus E_8^2$ has the following Vinberg diagram. Its two @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} have types $2\widetilde E_8$ and $\widetilde D_{16}$, giving the two one-cusp types adjacent to this zero-cusp.

::: {#fig-k3-cusp-18-0-0-vinberg .figure}
\begin{tikzpicture}
\pic {object=coxeter/vinberg-18-0-0};
\end{tikzpicture}

The [canonical]{.other-sense} Vinberg diagram of $(18,0,0)_1$.
:::

::: {#fig-k3-cusp-18-0-0-parabolics .figure}
\input{tikz/dissertation/coxeter_diagrams/18_0_0_Parabolic1.tikz}
\input{tikz/dissertation/coxeter_diagrams/18_0_0_Parabolic2.tikz}

The two @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} of $(18,0,0)_1$.
:::

The nineteen roots $\alpha_1,\ldots,\alpha_{19}$ in this diagram generate $U\oplus E_8^2$ and obey one relation. With the [source]{.other-sense}'s numbering, the null vector of either $\widetilde E_8$ component is
$$
3\alpha_1+2\alpha_2+4\alpha_3+6\alpha_4+5\alpha_5
+4\alpha_6+3\alpha_7+2\alpha_8+\alpha_9
=3\alpha_{19}+2\alpha_{18}+4\alpha_{17}+6\alpha_{16}
+5\alpha_{15}+4\alpha_{14}+3\alpha_{13}+2\alpha_{12}+\alpha_{11}.
$$
This equality is the @{term:def:lattice/lattice} relation behind the $2\widetilde E_8$ @{term:def:elliptic-subdiagram/parabolic} and its folded $\widetilde E_8$ type [@AEGS25, §3D].

::: {.example #ex:sterk-isotropic-divisibilities title="Divisibilities of the Sterk isotropic vectors"}

The @{term:def:isotropic-subspace/isotropic-vectors} that represent the cusps of @fig-sterk-cusp-diagram have the following divisibilities in $\ten$ and in $T_{\Kthree}$.

| Sterk Cusp | Vector, in the coordinates of $\ten = U\oplus U(2)\oplus E_8(2)$ | $\mathrm{div}_{\ten}$ | $\mathrm{div}_{T_{\Kthree}}$ |
| :--------- | :------------------------------- | :--------------------- | :------------------------------- |
| 1 | $e$ | 1 | 1 |
| 2 | $e'$ | 2 | 2 |
| 3 | $e' + f' + y_3$ | 2 | 1 |
| 4 | $2e' + f' + y_4$ | 2 | 1 |
| 5 | $2e + 2f + y_4$ | 2 | 1 |

with $y_3 = -(2\alpha_1+3\alpha_2+4\alpha_3+6\alpha_4+5\alpha_5+4\alpha_6+3\alpha_7+2\alpha_8)$, the negative of the highest root of $E_8$, and $y_4 = -(4\alpha_1+5\alpha_2+7\alpha_3+10\alpha_4+8\alpha_5+6\alpha_6+4\alpha_7+2\alpha_8)$.

: @{term:def:isotropic-subspace/initial-isotropic-vectors} in $\fentwo$ and their divisibilities.

The table represents the five classes of [@Ste91, Proposition 4.2.3, p. 16] in the @{term:def:based-module} $(a_1,\dots,a_8,e,e',f,f')$ of $\ten$, with the choices $y_3,y_4$ above. In $E_8$, these vectors have squares $-2$ and $-4$; their squares in $E_8(2)$ are therefore $-4$ and $-8$. Since $(e'+f')^2=4$ and $(2e'+f')^2=(2e+2f)^2=8$, the four vectors in rows $2$--$5$ are @{term:def:isotropic-subspace/isotropic}. For cusp $4$, Proposition 4.2.3 uses the form $e'+2f'+y_4$, whereas §4.3.8 uses $2e'+f'+y_4$. Exchanging $e'$ and $f'$ in the $U(2)$ summand identifies these representatives and their reductions. The two divisibilities and the reduction at each cusp are computed in `computations/reports/coble_672-zero-cusp-sterk-two-run.txt`.
:::

::: {#fig-220-cusp-diagram .figure}
\begin{tikzpicture}
\pic {object=bb-cusps/f220};
\end{tikzpicture}

Cusp diagram for $\fttz$.
:::

In @fig-220-cusp-diagram, a single arrow from a zero-cusp $[\ZZ e]$ to a one-cusp $[\Pi]$ means that the $2$-elementary discriminant @{term:def:rank-of-free-module/ranks} of $e^\perp/e$ and $\Pi^\perp/\Pi$ agree. A double arrow means that the @{term:def:rank-of-free-module/rank} drops by $2$ on passage to $\Pi^\perp/\Pi$ [@AE22, §§5C–5D]. This arrow convention records a discriminant change; Scattone's incidence multiplicity $\mu$ is defined separately in @sec-scattone-cusp-method.

Under $\fentwo\to\fen$, cusp $1$ maps to the $E_{10}(2)$ boundary @{term:def:lattice/lattice} and cusps $2$--$5$ map to $U\oplus E_8(2)$. Under $\fentwo\to\fttz$, cusp $2$ maps to $U\oplus E_8^2$ and cusps $1,3,4,5$ map to $U(2)\oplus E_8^2$ (@cons:fen2-cusp-involutions; @ex:sterk-isotropic-divisibilities).

::: {#fig-sterk-to-enriques-cusp-map .figure}
\input{tikz/dissertation/cusp_correspondence_one.tex}

The cusp diagram of $\fentwo$ above that of $\fen$ under the forgetful map.
:::

::: {#fig-sterk-to-k3-cusp-map .figure}
\input{tikz/dissertation/cusp_correspondence_two.tex}

The cusp diagram of $\fentwo$ above that of $\fttz$ under the forgetful map.
:::

The general polarized K3 moduli spaces of @{term:def:numerical-polarization/degrees} two and four have different Baily–Borel boundaries. In both cases there is one zero-cusp. The degree-two space has four one-cusps (@prop:scattone-niemeier-complements); the degree-four space has nine, with generalized complement types listed in @sec-scattone-cusp-method.

::: {#fig-degree-two-k3-cusp-diagram .figure}
\begin{tikzpicture}
\pic {object=bb-cusps/f2};
\end{tikzpicture}

The four one-cusps incident to the zero-cusp of the degree-two K3 moduli space.
:::

::: {#fig-degree-four-k3-cusp-diagram .figure}
\begin{tikzpicture}
\pic {object=bb-cusps/f4};
\end{tikzpicture}

The nine one-cusps incident to the zero-cusp of the degree-four K3 moduli space.
:::

::: {.remark #rmk:diagrams-use-the-mechanism title="Isotropic planes through a cusp"}
For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $I$, @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes containing $I$ correspond to @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines in $K_I=I^\perp/I$. Their $\Stab_\Gamma(I)$-equivalence classes are the @{term:def:group-orbit/orbits} under the @{term:def:codomain-of-a-map/image} of $\Stab_\Gamma(I)$ in $\Orth(K_I)$. Passing to the $\Gamma$-orbit of the plane gives the map from these flag classes to the incident $1$-cusps. The cusp @{term:def:codomain-of-a-map/images} and their @{term:def:reflection-in-a-vector/reflection} subgroups are given in @sec-reflection-data-and-replacements.
:::
