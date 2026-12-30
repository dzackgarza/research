# K3 and Enriques lattice examples {#sec-k3-enriques-lattice-examples}

## The Enriques lattice $E_{10}$ and its twist

::: {.definition #def:enriques-lattice title="The Enriques lattice" defines="Enriques lattice; e-10|$E_{10}$; enriques-lattices|Enriques lattices"}

The @{term:def:enriques-lattice} is
$$
E_{10} \definedas U\oplus E_8 \iso \latII_{1, 9}
,
$$
the @{term:def:orthogonal-sum/orthogonal} direct sum of the @{term:def:hyperbolic-plane} and the negative-definite $E_8$ @{term:def:lattice/lattice}.
It is @{term:def:even-bilinear-form/even}, unimodular, of @{term:def:signature} $(1,9)$, and is the unique @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of that @{term:def:signature} up to isometry.
:::

::: {.proposition #prop:doubled-enriques-lattice title="The doubled Enriques lattice"}

Its @{term:def:form-twist}
$$
E_{10}(2)=U(2)\oplus E_8(2)
$$
is @{term:def:even-bilinear-form/even} of @{term:def:signature} $(1,9)$ and, because $E_{10}$ is unimodular of @{term:def:rank-of-free-module/rank} $10$, the scaled-discriminant @{term:def:exact-pair} (@prop:scaled-discriminant-ses) gives
$$
A_{E_{10}(2)}\cong E_{10}/2E_{10}\cong(\ZZ/2\ZZ)^{10}.
$$
Thus $E_{10}(2)$ is $2$-elementary of type $(r,a,\delta)=\EnriquesInvariants$.
:::

::: {.proof proves="prop:doubled-enriques-lattice"}

The invariants of the @{term:def:form-twist} E_10(2) follow from the scaled-discriminant sequence of @prop:scaled-discriminant-ses applied to the unimodular rank-10 @{term:def:lattice/lattice} E_10: its @{term:def:metric-dual/discriminant-group} is 0, so the discriminant of the @{term:def:form-twist} is E_10/2E_10, of order 2^10 and @{term:def:exponent-of-abelian-group/exponent} 2.
:::

## Degree $2d$ K3 lattices

::: {.definition #def:degree-2d-k3-lattice title="Degree $2d$ K3 lattices" defines="$L_{\Kthree,2d}^{(m)}$; l-kthree-2d|$L_{\Kthree,2d}$; degree-2d-k3-lattice|degree $2d$ K3 lattice"}

For a positive integer $d$ and an integer $m\geq0$, define
$$
L_{\Kthree,2d}^{(m)}\definedas\generators{-2d}\oplus U^2\oplus E_8^m,
\qquad
L_{\Kthree,2d}\definedas L_{\Kthree,2d}^{(2)}.
$$
The distinguished case $m=2$ has @{term:def:signature} $(2,19)$ and is called the @{term:def:degree-2d-k3-lattice/degree-2d-k3-lattice}.
:::

::: {.proposition #prop:degree-2d-k3-complement title="The degree-$2d$ orthogonal complement"}

Let
$$
\lkt=U^3\oplus E_8^2=\latII_{3,19}
$$
and let $h=e+df$ be a @{term:def:saturation/primitive} vector in one @{term:def:hyperbolic-plane/hyperbolic} summand $U=\generators{e,f}$, so $h^2=2d$.
Then
$$
h^{\perp\lkt}\cong \generators{-2d}\oplus U^2\oplus E_8^2=L_{\Kthree,2d}.
$$
:::

::: {.proof proves="prop:degree-2d-k3-complement"}
The vector $e-df$ spans $h^{\perp U}$ and has square $-2d$.
Taking the @{term:def:orthogonal-complement/orthogonal-complement} in the remaining two copies of $U$ and two copies of $E_8$ gives the displayed decomposition.
:::

## K3-embeddable $2$-elementary building blocks

::: {.example #ex:2elementary-k3-building-blocks title="K3-embeddable $2$-elementary building blocks"}
Nikulin's theory of @{term:def:even-lattice/even} $2$-elementary @{term:not:reflection-groups-sign-convention/hyperbolic-lattices} with @{term:def:primitive-embedding/primitive-embeddings} into $\lkt$ includes the basic summands
$$
A_1,\quad D_4,\quad D_6,\quad D_8,\quad E_7,\quad E_8,\quad E_8(2),\quad
\generators{2},\quad U,\quad U(2).
$$
These are representative building blocks rather than an exhaustive classification [@Nik80].
:::
