# Classification of unimodular lattices {#sec-unimodular-lattice-classification}

## Indefinite unimodular lattices {#sec-indefinite-unimodular-classification}

::: {.theorem #thm:indefinite-unimodular-classification title="Classification of indefinite unimodular lattices"}
Let $L\in\mathbf{Unimod}_{\bZ}$ be @{term:def:definiteness/indefinite}, with $\operatorname{sig}(L)=(p,q)$, where $p,q>0$ in the convention of @def:signature.

If $L$ is an @term:def:odd-lattice, there is an isometry
$$
L\isoto\latI_{p,q}
\definedas\generators{1}^{\perp p}\perp\generators{-1}^{\perp q}.
$$
If $L$ is an @term:def:even-lattice, the @{term:def:brown-invariant/brown-invariant} of its @{term:def:discriminant/quadratic-discriminant-form} is zero, and by @thm:milgram this forces $\signature{L}\equiv0\pmod8$. There is then an isometry
$$
L\isoto\latII_{p,q},
\qquad
\latII_{p,q}\definedas
\begin{cases}
U^{\perp p}\perp E_8^{\perp(q-p)/8}, &p<q,\\
U^{\perp p},&p=q,\\
U^{\perp q}\perp E_8(-1)^{\perp(p-q)/8},&p>q.
\end{cases}
$$
For each @{term:def:signature} $(p,q)$ with $p,q>0$, there is exactly one @{term:def:odd-lattice/odd} unimodular isometry class; there is exactly one @{term:def:even-lattice/even} unimodular isometry class if $\signature{L}\equiv0\pmod8$, and none otherwise [@Ser73, Ch. V, Thm. 6; @MH73, Ch. II, Thm. 5.3].
:::

::: {.proof}
The formulas for $\latI_{p,q}$ and $\latII_{p,q}$ exhibit unimodular integral @{term:def:lattice/lattices} of the indicated @{term:def:signature} and parity. Their uniqueness is the @{term:def:definiteness/indefinite} unimodular classification of [@Ser73, Ch. V, Thm. 6]. In the @{term:def:even-lattice/even} case unimodularity gives $A_{L,q}=0$ by @def:discriminant, hence $\operatorname{Br}(A_{L,q})=0$ by @def:brown-invariant; applying @thm:milgram gives the asserted congruence. The displayed models realize every permitted @{term:def:signature}.
:::

## Definite unimodular lattices {#sec-definite-unimodular-classification}

::: {.theorem #thm:definite-unimodular-class-numbers title="Class numbers of definite unimodular lattices"}
For each $n\ge1$, the isometry classes of positive-definite unimodular @term:def:odd-lattice/plural of @{term:def:rank-of-free-module/rank} $n$ form the @{term:def:genus/class-set} $\Cl(\latI_{n,0})$ of @def:genus. Positive-definite unimodular @term:def:even-lattice/plural exist exactly when $8\mid n$; in @{term:def:rank-of-free-module/rank} $n=8k$ their isometry classes form $\Cl(E_8(-1)^{\perp k})$. The @{term:def:genus/class-numbers} in @{term:def:rank-of-free-module/ranks} at most $24$ are recorded in @tbl-unimodular-definite-class-numbers. The @{term:def:odd-lattice/odd}, @{term:def:even-lattice/even}, and total sequences are respectively [OEIS A054911](https://oeis.org/A054911), [OEIS A054909](https://oeis.org/A054909), and [OEIS A005134](https://oeis.org/A005134), in agreement with [@CS10, Table 2.2].


The rank-$8$ @term:def:even-lattice is $E_8(-1)$. In @{term:def:rank-of-free-module/rank} $16$ the @term:def:even-lattice/plural are $E_8(-1)^{\perp2}$ and $D_{16}^+(-1)$. In @{term:def:rank-of-free-module/rank} $24$ the @term:def:even-lattice/plural are the $24$ Niemeier @{term:def:lattice/lattices}, distinguished by their root @{term:def:lattice/lattices}, including the rootless Leech @{term:def:lattice/lattice} (see [@CS10, Table 2.2; @CS10, Ch. 16, Thm. 4]).

Twisting by $(-1)$ identifies the positive- and negative-definite isometry classes, so the table gives the counts in either @{term:def:definiteness/definite} sign by the @{term:def:sign-twist-equivalence/sign-twist-equivalence} of @def:form-twist.
:::

::: {.proof}
The class-set formulation is that of @def:genus: all positive-definite @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattices} of @{term:def:rank-of-free-module/rank} $n$ lie in the genus of $\latI_{n,0}$, and all positive-definite @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattices} of @{term:def:rank-of-free-module/rank} $8k$ lie in the genus of $E_8(-1)^{\perp k}$ [@CS10, Ch. 15, Thms. 9–10]. The @{term:def:lattice-divisibility/divisibility} $8\mid n$ follows from @thm:milgram; the classes in the table are the classical @{term:def:definiteness/definite} enumeration [@CS10, Table 2.2]. The [even]{.other-sense} rank-$24$ classification is due to Niemeier; its $24$ classes are characterized by their @{term:def:root-system-base/root-systems}&#32;[@CS10, Ch. 16, Thm. 4].
:::

## Niemeier root systems {#sec-niemeier-root-systems}

For an @{term:def:even-lattice/even} positive-definite @{term:def:unimodular/unimodular-lattice} $N$ of @{term:def:rank-of-free-module/rank} $24$, let $R(N)$
be its norm-$2$ @{term:def:root-system-base/root-system}. The $23$ nonempty possibilities below classify
the rooted Niemeier @{term:def:lattice/lattices}; $R(N)=\varnothing$ characterizes the Leech
@{term:def:lattice/lattice}. In the negative-definite convention of @def:root-lattice, replace
$N$ by $N(-1)$ and read the same list as its norm-$(-2)$ @{term:def:root-system-base/root-systems}&#32;
[@CS10, Ch. 16, Table 16.1].

| $R(N)$ | $R(N)$ | $R(N)$ | $R(N)$ |
| --- | --- | --- | --- |
| $E_8^3$ | $D_8^3$ | $D_5^2 A_7^2$ | $A_6^4$ |
| $E_8D_{16}$ | $D_9A_{15}$ | $A_8^3$ | $A_4^6$ |
| $E_7^2D_{10}$ | $E_6^4$ | $A_{24}$ | $A_3^8$ |
| $E_7A_{17}$ | $E_6D_7A_{11}$ | $A_{12}^2$ | $A_2^{12}$ |
| $D_{24}$ | $D_6^4$ | $D_4^6$ | $A_1^{24}$ |
| $D_{12}^2$ | $D_6A_9^2$ | $D_4A_5^4$ | — |

Juxtaposition denotes an @{term:def:orthogonal-sum} of @{term:def:root-system-base/root-systems}, not a direct-sum
decomposition of $N$: the roots generate a sublattice of finite @{term:def:index} in
$N$. The Leech @{term:def:lattice/lattice} is the remaining class and has no roots.

::: {#tbl-unimodular-definite-class-numbers}

| @{term:def:rank-of-free-module/initial-rank} $n$ | @{term:def:odd-lattice/initial-odd} classes | [Even]{.other-sense} classes | Total |
|:--|--:|--:|--:|
| $1\le n\le7$ | 1 | 0 | 1 |
| $8$ | 1 | 1 | 2 |
| $9\le n\le11$ | 2 | 0 | 2 |
| $12\le n\le13$ | 3 | 0 | 3 |
| $14$ | 4 | 0 | 4 |
| $15$ | 5 | 0 | 5 |
| $16$ | 6 | 2 | 8 |
| $17$ | 9 | 0 | 9 |
| $18$ | 13 | 0 | 13 |
| $19$ | 16 | 0 | 16 |
| $20$ | 28 | 0 | 28 |
| $21$ | 40 | 0 | 40 |
| $22$ | 68 | 0 | 68 |
| $23$ | 117 | 0 | 117 |
| $24$ | 273 | 24 | 297 |

Isometry-class numbers of positive-definite @{term:def:unimodular/unimodular-lattices}, including the combined total [@CS10, Table 2.2].

:::
