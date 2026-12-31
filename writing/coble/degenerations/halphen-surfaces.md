# Halphen surfaces {#sec-halphen-surfaces}

Here an [elliptic]{.other-sense} fibration means a genus-one fibration; a section is not
part of the data. A fibration with a section is called Jacobian.

::: {.proposition #prop:halphen-surface-fibres title="Fibres of Halphen surfaces"}

A @{term:def:relatively-minimal-fibration/relatively-minimal} @{term:def:halphen-surface-index} $V$ is a Halphen surface of @{term:def:halphen-surface-index/index} $n$ if the class of its @{term:def:base-scheme/fibre} is $-nK_V$.
Every @{term:def:relatively-minimal-fibration/relatively-minimal} @{term:def:halphen-surface-index} is a Halphen surface of some @{term:def:halphen-surface-index/index} $n$.

1. A Halphen surface of @{term:def:halphen-surface-index/index} $1$ is a Jacobian @{term:def:halphen-surface-index}: its fibration has no @{term:def:multiple-fibre/multiple-fibres}, equivalently it has a section.

2. A Halphen surface of @{term:def:halphen-surface-index/index} $n\geq2$ has a unique @{term:def:multiple-fibre} $nF_1'$, of multiplicity $n$, and $\abs{-iK_V} = \theset{iF_1'}$ for $1\leq i\leq n-1$

[@DZ99, §2.4].
:::

::: {.proof proves="prop:halphen-surface-fibres"}
The @{term:def:canonical-bundle} formula for a @{term:def:relatively-minimal-fibration/relatively-minimal} rational genus-one fibration gives the Halphen description and the multiple-fibre alternatives of [@DZ99, §2.4].
If $n=1$, a $(-1)$-curve meets $-K_V$ once by @{term:not:divisor-adjunction/adjunction}, hence is a section.
A section precludes a @{term:def:multiple-fibre} since the @{term:def:intersection-number-divisor-curve/intersection-number} with a @{term:def:multiple-fibre} is divisible by its multiplicity.
For $n>1$ the unique @{term:def:multiple-fibre} is $nF_1'$ with $F_1'\sim-K_V$.
For $0<i<n$ multiplication by the section of $(n-i)F_1'$ embeds the sections of $-iK_V$ into the pencil of $-nK_V$.
Only the @{term:def:base-scheme/fibre} $nF_1'$ in that pencil contains $F_1'$, so $\abs{-iK_V}$ has just the stated member.
:::

## Genus-one pencils on Enriques surfaces

::: {.proposition #prop:enriques-elliptic-half-fibres title="The two half-fibres of an Enriques pencil"}
Let $Z$ be a complex @{term:def:enriques-surface} and let $|E|$ be an [elliptic]{.other-sense} pencil:
a one-dimensional @{term:def:complete-linear-system} whose general member is a smooth
curve of genus one. The pencil is basepoint-free and defines a genus-one
fibration $Z\to\PP^1$. It has exactly two @{term:def:multiple-fibre/multiple-fibres}, both of
multiplicity $2$. Write them as $2F_1$ and $2F_2$, where $F_i$ is the
reduced half-fibre. Then
$$
|E|=|2F_1|=|2F_2|,
\qquad
F_2\sim F_1+K_Z
$$
after interchanging the half-fibres if necessary [@CD89].
:::

::: {.proof proves="prop:enriques-elliptic-half-fibres"}
@{term:not:divisor-adjunction/initial-adjunction} and numerical triviality of $K_Z$ give $E^2=0$.
Distinct smooth integral members have no common component, so their zero @{term:def:intersection-number-divisor-curve/intersection-number} rules out @{term:def:base-point-linear-system/base-points}.
The general member is connected, hence the pencil gives a genus-one fibration.
Over $\CC$ the surface is classical and [@CDL25, Proposition 2.2.8 and Corollary 2.2.9] give exactly two double @{term:def:base-scheme/fibres}.
Since $2F_1\sim2F_2$, the difference is @{term:def:torsion-module/torsion}.
The half-fibres are distinct and each has a zero-dimensional @{term:def:linear-system-divisors/linear-system}, so the difference is nonzero.
The only such @{term:def:torsion-module/torsion} class is $K_Z$ by @prop:enriques-cohomology.
:::

## Singular fibres and local monodromy {#sec-kodaira-fibres-monodromy}

For a @{term:def:relatively-minimal-fibration/relatively-minimal} complex [elliptic]{.other-sense} surface with section, choose a
@{term:def:based-module} of the first @{term:def:homology/homology} of a nearby smooth @{term:def:base-scheme/fibre}. The local monodromy
around a singular @{term:def:base-scheme/fibre} is then an $\mathrm{SL}_2(\bZ)$ conjugacy class.
Representatives and the corresponding affine Dynkin types of reducible
@{term:def:base-scheme/fibres} are as follows [@Mir89, Lecture II, Table (II.3.1), and Lecture VI,
Table (VI.2.1)].

| @{term:def:base-scheme/initial-fibre} | Monodromy representative | Reducible-fibre diagram |
| --- | --- | --- |
| $I_0$ | $\qty{\begin{smallmatrix}1&0\\0&1\end{smallmatrix}}$ | smooth [elliptic]{.other-sense} curve |
| $I_n$, $n\geq1$ | $\qty{\begin{smallmatrix}1&n\\0&1\end{smallmatrix}}$ | $\widetilde A_{n-1}$ for $n\geq2$ |
| $II$ | $\qty{\begin{smallmatrix}1&1\\-1&0\end{smallmatrix}}$ | cuspidal @{term:def:irreducible-closed-subset/irreducible} curve |
| $III$ | $\qty{\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}}$ | $\widetilde A_1$ |
| $IV$ | $\qty{\begin{smallmatrix}0&1\\-1&-1\end{smallmatrix}}$ | $\widetilde A_2$ |
| $I_n^*$, $n\geq0$ | $\qty{\begin{smallmatrix}-1&-n\\0&-1\end{smallmatrix}}$ | $\widetilde D_{n+4}$ |
| $IV^*$ | $\qty{\begin{smallmatrix}-1&-1\\1&0\end{smallmatrix}}$ | $\widetilde E_6$ |
| $III^*$ | $\qty{\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}}$ | $\widetilde E_7$ |
| $II^*$ | $\qty{\begin{smallmatrix}0&-1\\1&1\end{smallmatrix}}$ | $\widetilde E_8$ |

The $I_1$ @{term:def:base-scheme/fibre} is an @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-curve/nodal-curve}; $I_n$ for $n\geq2$ is a
cycle of $n$ rational curves, with $I_2$ having two intersection points.
The $III$ @{term:def:injective-map/fibre} has two tangent components and the $IV$ @{term:def:base-scheme/fibre} has three
components meeting at one point [@Mir89, Lecture II, Table (II.3.1)].
Changing the @{term:def:homology/homology} @{term:def:based-module} conjugates every displayed matrix.

::: {.question #qst:genus-one-monodromy-types title="How does the genus-one degeneration classification read directly from $M\in\mathrm{SL}_2(\ZZ)$?"}
Let $M\in\mathrm{SL}_2(\ZZ)$ be the local monodromy around the puncture. After a @{term:def:base-scheme/base-change} $t=u^e$ making $M^e$ unipotent, what is the @{term:def:nilpotency-index} of $N=\log(M^e)$? Within each resulting type, which powers of the modular generators $S$, $ST$, or $T$, with which central sign, represent the integral conjugacy class of the original $M$?
:::

::: {.example #ex:genus-one-monodromy-powers title="The Kodaira matrices as powers of modular generators"}
Use the @{term:def:homology/homology} @{term:def:based-module} and @{term:def:based-loop} [orientation]{.other-sense} of the Kodaira table above. Put
$$
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
R=ST=\begin{pmatrix}0&-1\\1&1\end{pmatrix}.
$$
Multiplication gives $S^2=R^3=-I$ and $R^{-1}=\qty{\begin{smallmatrix}1&1\\-1&0\end{smallmatrix}}$. Substitution in the Kodaira table gives the following representatives on the first @{term:def:homology/homology} of the [elliptic]{.other-sense} @{term:def:base-scheme/fibre}. For [comparison]{.other-sense}, in a Kulikov degeneration of @{term:def:k3-surface/k3-surfaces} the @{term:def:nilpotency-index/nilpotency-indices} one and two on second cohomology characterize Types I and II, respectively (@def:kulikov-types).

| @{term:def:nilpotency-index/initial-nilpotency-index} of $N$ | Representative of $M$ | Kodaira @{term:def:base-scheme/fibre}, in the same order |
| --- | --- | --- |
| $1$ | $I,\ -I$ | $I_0,\ I_0^*$ |
| $1$ | $S^{-1},\ S$ | $III,\ III^*$ |
| $1$ | $R^{-1},\ R$ | $II,\ II^*$ |
| $1$ | $R^{-2},\ R^2$ | $IV,\ IV^*$ |
| $2$ | $T^n,\ -T^n$ for $n>0$ | $I_n,\ I_n^*$ |

For finite-order $M$, take $e$ equal to its order. Then $N=0$ has @{term:def:nilpotency-index} one. For $M=\pm T^n$, write $E=T-I$. Since $E^2=0$, one has $\log(T^n)=nE$ and $\log((-T^n)^2)=2nE$. Both have @{term:def:nilpotency-index} two. Before @{term:def:base-scheme/base-change}, the trace distinguishes the signs. The @{term:def:index} of $(M\mp I)\ZZ^2$ in its @{term:def:saturation} is $n$ for $M=\pm T^n$, so integral conjugacy also @{term:def:group-orbit/preserves} the shear parameter.
:::

::: {.proposition #prop:terminal-coble-halphen-blowup title="Terminal Coble surfaces as blowups of Halphen surfaces"}

Let $V$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type).
Then $V$ is isomorphic to one of the following:

1. the blowup of a Halphen surface of @{term:def:index} $1$ at singular points of two simple reduced @{term:def:base-scheme/fibres};

2. the blowup of a Halphen surface of @{term:def:halphen-surface-index/index} $2$ at singular points of one simple reduced @{term:def:base-scheme/fibre}.

If the @{term:def:base-scheme/fibre} is of type $\tilde A_1^*$ or $\tilde A_2^*$, the blowup is done twice or four times, respectively [@DK25, Prop. 9.1.4].
In case 2 the @{term:def:base-scheme/fibre} is of type $\tilde A_k$ with $k\leq8$, and in case 1 the two @{term:def:base-scheme/fibres} are of types $\tilde A_k$ and $\tilde A_m$, or their degenerations $\tilde A_k^*$ and $\tilde A_m^*$, with $k + m\leq8$ [@DK25, proof of Cor. 9.1.5].
:::

::: {.proof proves="prop:terminal-coble-halphen-blowup"}
The plane contraction and the genus-one pencil of [@DK25, Proposition 9.1.4] give precisely the two alternatives.
In @{term:def:halphen-surface-index/index} one each @{term:def:base-scheme/fibre} represents $-K$ and two @{term:def:base-scheme/fibres} are needed, whereas in @{term:def:index} two a single simple @{term:def:base-scheme/fibre} represents $-2K$.
At a tangency of two smooth branches the first blowup makes them transverse and a second separates them.
At an [ordinary]{.other-sense} triple point the exceptional divisor occurs once in the transformed anti-bicanonical member.
It meets the three separated branches at distinct points, requiring three further blowups.
This explains the counts two and four.
The fibre-component root @{term:def:lattice/lattices} lie in the rank-eight @{term:def:definiteness/negative-definite} quotient of the @{term:def:base-scheme/fibre} perpendicular by the @{term:def:base-scheme/fibre} direction.
The bounds on their total @{term:def:rank-of-free-module/rank} and the allowed @{term:def:base-scheme/fibre} types are those in [@DK25, proof of Corollary 9.1.5].
:::

::: {.proposition #prop:coble-sextic-halphen-pencil title="The Halphen pencil of a Coble sextic"}

Let $V$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with $n = 1$, and let $W = V(F_6)$ be the @{term:def:irreducible-closed-subset/irreducible} plane sextic of @prop:coble-sextic-model, with $10$ @{term:def:nodal-curve/ordinary-nodes} or cusps, possibly infinitely near.
Choose $9$ of the $10$ double points of $W$, taking each infinitely near centre after its predecessors.
Then a plane cubic $V(F_3)$ passes through them, and the pencil $V(\lambda F_6 + \mu F_3^2)$ is a Halphen pencil of @{term:def:index} $2$.
The @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of its @{term:def:base-point-linear-system/base-points} is a Halphen surface of @{term:def:halphen-surface-index/index} $2$, and $V$ is the blowup of a singular point of an @{term:def:irreducible-closed-subset/irreducible} simple @{term:def:base-scheme/fibre} of this pencil.

Let $F$ be a reduced reducible simple @{term:def:base-scheme/fibre} of the pencil with @{term:def:nodal-curve/ordinary-nodes}.
The blowup of a singular point of $F$ is a non-terminal @{term:def:coble-surface} of K3 type with $K^2=-1$, whose anti-bicanonical curve is the @{term:def:strict-transform/proper-transform} of $F$.
The blowup of the singular points of this curve is a @{term:def:terminal-coble-surface} of K3 type whose number $n$ of @{term:def:coble-boundary-component/boundary-components} is the number of components of $F$ [@DK25, Ex. 9.1.7].
:::

::: {.proof proves="prop:coble-sextic-halphen-pencil"}
On the blowup of the nine chosen centres the @{term:def:strict-transform} of the sextic has class $-2K$ and square zero.
Nine linear conditions on the ten cubic coefficients leave a nonzero cubic.
Its double and the @{term:def:irreducible-closed-subset/irreducible} sextic have no common component and zero intersection after resolving the nine @{term:def:base-point-linear-system/base-points}.
They therefore generate a pencil without residual @{term:def:base-point-linear-system/base-points}.
There cannot be two independent cubics through the nine centres, since a linear combination could then pass through the tenth as well, contrary to the empty anticanonical system on $V$.
This proves minimality of the @{term:def:index} two pencil of [@DK25, Example 9.1.7].
The omitted centre lies on the @{term:def:irreducible-closed-subset/irreducible} simple @{term:def:base-scheme/fibre} and blowing it up recovers $V$.

At a double point of a reduced reducible @{term:def:base-scheme/fibre} the total transform less twice the exceptional divisor is its @{term:def:strict-transform}.
The unique anticanonical divisor on the Halphen surface is supported on the @{term:def:multiple-fibre} by @prop:halphen-surface-fibres, so the blowup has no anticanonical member.
The anti-bicanonical member still has crossings.
Blowing these up separates the components without introducing new branch components, by @prop:coble-k3-type-snc.
Thus the number of final @{term:def:coble-boundary-component/boundary-components} is the original number of components of $F$.
:::

::: {.proposition #prop:terminal-coble-deformations title="Deformations of terminal Coble surfaces"}

Let $k$ be the [base]{.other-sense} field, of @{term:def:characteristic-of-field/characteristic} $p\neq2$.
Let $V$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with $K_V^2 = -n$ and anti-bicanonical curve $C$.
Then
$$
h^i(\Theta_{V/k}) = \begin{cases} 10 + 2n & i = 1, \\ 0 & \text{otherwise} \end{cases}
$$
[@DK25, Prop. 9.1.8].
The number of moduli of @{term:def:coble-surface/coble-surfaces} with $n$ @{term:def:coble-boundary-component/boundary-components} is
$$
h^1(\Theta_{V/k}(-\log C)) = 10 - n
.
$$
For $n = 1$ it is $9$, the number of moduli of general Halphen surfaces of @{term:def:index} $2$ [@DK25, Rem. 9.1.9].
:::

::: {.proof proves="prop:terminal-coble-deformations"}
The vanishings in @{term:def:graded-object/degrees} zero and two are [@DK25, Proposition 9.1.8].
Riemann--Roch gives $\chi(\Theta_{V/k})=2K_V^2-10\chi(\OO_V)=-2n-10$, giving the remaining dimension.
For deformations preserving the branch divisor use the logarithmic tangent sequence
$$
0\longrightarrow\Theta_{V/k}(-\log C)\longrightarrow\Theta_{V/k}
\longrightarrow\bigoplus_{i=1}^n\OO_{C_i}(C_i)\longrightarrow0.
$$
The first term is the invariant direct [image]{.other-sense} of the tangent sheaf of the smooth K3 cover, as seen from the equation $z^2=x$.
Its second cohomology vanishes by the vanishing on the K3 cover and the splitting into eigensheaves in @{term:def:characteristic-of-field/characteristic} different from two.
Each normal bundle is $\OO_{\PP^1}(-4)$ with $h^0=0$ and $h^1=3$.
The long @{term:def:exact-pair} therefore subtracts $3n$ from $10+2n$, leaving $10-n$ as in [@DK25, Remark 9.1.9].
For one component this is nine.
:::

::: {.lemma #lem:coble_halphen_blowdown title="Cobles to Halphens"}

Let $X$ be a smooth rational surface with $\abs{-K_X} = \varnothing$, $K_X^2 = -1$, and $\abs{-2K_X} = \theset{C}$ with $C$ an @{term:def:irreducible-closed-subset/irreducible} curve.
Let $\pi_{E}\colon X \to Y$ be the blowing down of a $(-1)$-curve $E$.
Then

- $Y$ is a Halphen surface of @{term:def:index} 2;

- $C$ is the @{term:def:strict-transform/proper-transform} of the @{term:def:base-scheme/fiber} $F$ containing $y_{0}=\pi_{E}(E)$;

- the @{term:def:base-scheme/fiber} $F$ is @{term:def:irreducible-closed-subset/irreducible}, and $y_{0}$ is its unique singular point.

Conversely, the blow-up of a singular point of an @{term:def:irreducible-closed-subset/irreducible} non-multiple @{term:def:base-scheme/fiber} of a Halphen surface of @{term:def:halphen-surface-index/index} 2 is a surface $X$ with these properties [@CD12, Prop. 3.1].
:::

::: {.proof proves="lem:coble_halphen_blowdown"}

The proof follows [@CD12, §3.1 and proof of Prop. 3.1].

By @{term:not:divisor-adjunction/adjunction}, $p_a(C) = 1 + \tfrac12(C^2 + C\cdot K_X) = 1 + K_X^2 = 0$.
So $C$ is a smooth rational curve with $C^2 = 4K_X^2 = -4$.

Since $K_X^2 = -1$, $K_Y^2 = 0$.
Let $F = \pi_E(C)$.
Since $C$ is @{term:def:irreducible-closed-subset/irreducible}, so is $F$.
Since $C\cdot E = -2K_X\cdot E = 2$, the curve $F$ is singular at $y_0$, and $\pi_E^*(F) = C + 2E$.
From $K_X = \pi_E^*K_Y + E$ and $C\sim-2K_X$,
$$
\pi_E^*(F) = C + 2E \sim -2\pi_E^*K_Y
,
$$
so $F$ is an @{term:def:irreducible-closed-subset/irreducible} curve in $\abs{-2K_Y}$.
In particular $F^2 = 4K_Y^2 = 0$, and $-K_Y$ is @{term:def:nef-cone/nef}.
The @{term:def:cells/morphism} $\pi_E$ is an @{term:def:isomorphism-of-objects/isomorphism} away from $E$, and $C$ is smooth, so $y_0$ is the unique singular point of $F$.

By Riemann--Roch, $h^0(-K_Y) > 0$.
If $h^0(-K_Y) > 1$, there is a curve $G\in\abs{-K_Y}$ through $y_0$.
Then $\pi_E^*(G) - E$ is effective and lies in $\abs{-K_X}$, which contradicts $\abs{-K_X} = \varnothing$.
Thus $h^0(-K_Y) = 1$, and the unique effective divisor $F_0\in\abs{-K_Y}$ does not pass through $y_0$.
So $\abs{-2K_Y}$ contains the two linearly independent divisors $2F_0$ and $F$, and $h^0(-2K_Y)\geq2$.
Since $K_Y^2 = 0$, the divisors $2F_0$ and $F$ are disjoint, and $\abs{-2K_Y}$ has no fixed components.
It contains the reduced @{term:def:irreducible-closed-subset/irreducible} curve $F$, so it is an @{term:def:irreducible-closed-subset/irreducible} pencil.
Thus $Y$ is a Halphen surface of @{term:def:halphen-surface-index/index} $2$, $F$ is a @{term:def:base-scheme/fibre} of its Halphen fibration through $y_0$, and $C$ is the @{term:def:strict-transform/proper-transform} of $F$.

Conversely, let $Y$ be a Halphen surface of @{term:def:halphen-surface-index/index} $2$, let $F$ be an @{term:def:irreducible-closed-subset/irreducible} non-multiple @{term:def:base-scheme/fibre}, let $y_0$ be a singular point of $F$, and let $\pi_E\colon X\to Y$ be the blowup of $y_0$.
Then $K_X^2 = K_Y^2 - 1 = -1$.
Since $F\in\abs{-2K_Y}$ and its singular point is blown up, $\abs{-2K_X}$ is not empty and contains the @{term:def:strict-transform/proper-transform} $C$ of $F$, which is a smooth rational curve.
Since $C$ is @{term:def:irreducible-closed-subset/irreducible} and $C^2 = 4K_X^2 = -4 < 0$, every $D\in\abs{-2K_X}$ satisfies $D\cdot C = C^2 < 0$, so $C$ is a component of $D$ and $D - C\sim 0$ is effective; thus $\abs{-2K_X} = \theset{C}$.
The @{term:def:linear-system-divisors/linear-system} $\abs{-K_X}$ is empty, because $\abs{-K_Y}$ consists of the unique @{term:def:multiple-fibre} $F_0$ of $Y$, and $F_0$ does not pass through $y_0$.
:::

::: {.conjecture #conj:coble-halphen-moduli-correspondence title="Coble and Halphen moduli"}

The constructions of @lem:coble_halphen_blowdown and @prop:terminal-coble-halphen-blowup give a correspondence between the moduli spaces of @{term:def:coble-surface/coble-surfaces} with $n$ @{term:def:coble-boundary-component/boundary-components} and the moduli spaces of @{term:def:index} $2$ Halphen pencils on the $g=0$ line of Nikulin's diagram of $2$-elementary @{term:def:lattice/lattices}, whose vertices are the triples $(r, a, \delta)$.
Under this correspondence the cusp diagrams of the two moduli spaces coincide.
:::
