# Discriminant orbits of the Coble lattice {#sec-discriminant-orbits}

## The orthogonal complement lattice {#sec-orthogonal-complement}

Write $T_{\mathrm{En}} \cong U\oplus E(2)$ and $E=U\oplus E_8$.

Choose a standard @{term:def:based-module} $e,f$ of the first copy of $U$, and define $\alpha=e-f$ and $\eta=e+f$.

Then $\alpha^2=-2$, $\eta^2=2$, and $(\alpha,\eta)=0$.

::: {.proposition #prop:coble-transcendental title="Coble anti-invariant lattice"}
The @{term:def:orthogonal-complement/orthogonal-complement} of $\alpha$ in $T_{\mathrm{En}}$ is

$$
T_{\Co}
 :=\alpha^\perp_{T_{\mathrm{En}}}
 \cong \langle2\rangle\oplus U(2)\oplus E_8(2).
$$

It has @{term:def:signature} $(2,9)$, @{term:def:rank-of-free-module/rank} $11$, @{term:def:metric-dual/discriminant-group} $(\bZ/2)^{11}$, and $2$-elementary invariant $\delta=1$.
Equivalently, $T_{\Co}\cong I_{2,9}(2)$.
:::

::: {.proof proves="prop:coble-transcendental"}

*The complement inside the first copy of $U$.*
Write the first summand $U=\bZ e\oplus\bZ f$ with $e^2=f^2=0$ and $e\cdot f=1$, and put $\alpha=e-f$, $\eta=e+f$.
Then
$$
\alpha^2=-2,\qquad \eta^2=2,\qquad \alpha\cdot\eta=(e-f)\cdot(e+f)=e^2-f^2+e\cdot f-f\cdot e=0,
$$
and $e=\tfrac12(\eta+\alpha)$, $f=\tfrac12(\eta-\alpha)$, so $\bZ\alpha\oplus\bZ\eta$ is the sublattice of $U$ of @{term:def:index} $2$ with Gram matrix $\operatorname{diag}(-2,2)$.
An element $x=ae+bf$ satisfies $x\cdot\alpha=(ae+bf)\cdot(e-f)=-a+b$, so $x\in\alpha^{\perp}$ exactly when $a=b$, that is $\alpha^{\perp}\cap U=\bZ\eta=\langle2\rangle$.
Since $E(2)$ is @{term:def:orthogonal-complement/orthogonal} to $U$, the complement is
$$
T_{\Co}=\alpha^{\perp}_{T_{\mathrm{En}}}=\bZ\eta\oplus E(2)\cong\langle2\rangle\oplus U(2)\oplus E_8(2).
$$

@{term:def:rank-of-free-module/initial-rank} and @{term:def:signature}.
$\langle2\rangle$ contributes $(1,0)$, $U(2)$ contributes $(1,1)$ because the @{term:def:isotropic-subspace/isotropic} @{term:def:based-module} $e,f$ of $U$ survives the @{term:def:form-twist}, and $E_8(2)$ is @{term:def:definiteness/negative-definite} of @{term:def:rank-of-free-module/rank} $8$; by @def:signature @{term:def:signature/signatures} add over an @{term:def:orthogonal-sum} of @{term:def:polarization/nondegenerate} summands, so $\signature(T_{\Co})=(2,1+8)=(2,9)$ and the @{term:def:rank-of-free-module/rank} is $1+2+8=11$.

@{term:def:metric-dual/initial-discriminant-group}.
Each summand has determinant a power of $2$, so $T_{\Co}$ is integral and its discriminant is a $2$-group; by @prop:discriminant-orthogonal-sum the discriminant of an @{term:def:orthogonal-sum} is the @{term:def:orthogonal-sum} of the discriminants, and here
$$
\abs{A_{\langle2\rangle}}=2,\qquad \abs{A_{U(2)}}=4=2^2,\qquad \abs{A_{E_8(2)}}=2^8,
$$
the first because $\langle2\rangle$ is @{term:def:rank-of-free-module/rank} one with Gram $(2)$, the second because $\det U(2)=-4$, the third because $\det E_8=1$ makes $\det E_8(2)=2^8$.
So $\abs{A_{T_{\Co}}}=2^{1+2+8}=2^{11}$, and since $2T_{\Co}^{\#}\subseteq T_{\Co}$ the @{term:def:group/group} is $(\bZ/2)^{11}$.

*The invariant $\delta$.*
By @def:two-elementary-isotropic-types and the criterion of @thm:two-elementary-classification, $\delta(T_{\Co})=0$ exactly when the quadratic form $q_L$ takes values in $\bZ/2\bZ\subseteq\bQ/2\bZ$.
For the $\langle2\rangle$ summand with generator $\eta$ of square $2$, the @{term:def:lattice-discriminant-class} is $\eta/2$ and
$$
q(\eta/2)=\tfrac{1}{4}\,\eta^2=\tfrac12.
$$
The class $[\tfrac12]$ lies outside $\bZ/2\bZ$, so $\delta(T_{\Co})=1$. In the $U(2)$ summand, by contrast, $q((e+f)/2)=1$ lies in $\bZ/2\bZ$.

Finally $T_{\Co}$ is @{term:def:even-lattice/even}: every vector of $\langle2\rangle\perp U(2)\perp E_8(2)$ has [even]{.other-sense} square, $\eta^2 = 2$ being [even]{.other-sense} in $\bZ$. An @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(2,9)$ with $A=(\bZ/2)^{11}$ and $\delta=1$ is unique by @thm:two-elementary-classification, and this one is $I_{2,9}(2)$ in the notation of @sec-unimodular-lattice-classification.
:::

## The Coble lattice as a twist

::: {.proposition #prop:tco-as-twist title="$T_\Co$ is a twisted odd unimodular lattice"}

Set
$$
B \definedas \generators{1}\oplus E_{10} = \generators{1}\oplus U\oplus E_8
.
$$
Then $B$ is @{term:def:odd-lattice/odd} and unimodular of @{term:def:signature} $(2,9)$, so $B\cong\latI_{2,9}$, and
$$
T_\Co = \generators{2}\oplus E_{10}(2) = B(2) \cong \latI_{2,9}(2)
.
$$
Consequently $\Orth(T_\Co) = \Orth(B)$ as subgroups of $\GL(B)$, and a vector of $T_\Co$ is @{term:def:orthogonal-complement/isotropic}, respectively @{term:def:saturation/primitive}, exactly when it is @{term:def:isotropic-subspace/isotropic}, respectively @{term:def:saturation/primitive}, as a vector of $B$.
:::

::: {.proof proves="prop:tco-as-twist"}

By @def:enriques-lattice, the @{term:def:lattice/lattice} $E_{10} = U\oplus E_8$ is @{term:def:even-bilinear-form/even} and unimodular of @{term:def:signature} $(1,9)$, so $B = \generators{1}\oplus E_{10}$ is unimodular of @{term:def:signature} $(2,9)$ and is @{term:def:odd-lattice/odd} because the @{term:def:based-module} vector of $\generators{1}$ has @{term:not:lattice-basic-invariants} $1$.
By @thm:indefinite-unimodular-classification, an @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(2,9)$ is isometric to $\latI_{2,9}$.
Twisting distributes over @{term:def:orthogonal-sum/orthogonal} direct sums and $\generators{1}(2) = \generators{2}$, whence $B(2) = \generators{2}\oplus E_{10}(2) = T_\Co$.

A @{term:def:form-twist} leaves the underlying $\ZZ$-module unchanged and multiplies the form by a nonzero scalar, so an automorphism of the module @{term:def:form-categories/preserves} $\beta_B$ if and only if it @{term:def:form-categories/preserves} $2\beta_B = \beta_{B(2)}$; this gives $\Orth(T_\Co) = \Orth(B)$.
The same scaling shows $\beta_{T_\Co}(v,v) = 2\beta_B(v,v)$ vanishes exactly when $\beta_B(v,v)$ does, and primitivity is a property of the module alone.
:::

::: {.lemma #lem:divisibilityAlwaysTwoTco title="Even divisibility in the Coble lattice"}

Every $v\in T_\Co$ has $\divisibility_{T_\Co}(v)$ [even]{.other-sense}; and $\divisibility_{T_\Co}(v) = 2$ exactly when $\divisibility_L(v) = 1$ for $L=\generators{1}\oplus E_{10}$, that is when $v$ is @{term:def:saturation/primitive} in $L$, equivalently when its coordinates in a $\ZZ$-basis of $L$ have no common divisor.
:::

::: {.proof proves="lem:divisibilityAlwaysTwoTco"}

Write $T_\Co=L(2)$ for $L\definedas\generators{1}\oplus E_{10}$, which is unimodular: this is the identity
$$
T_\Co=\generators{2}\oplus E_{10}(2)=\qty{\generators{1}\oplus E_{10}}(2)
$$
of @prop:coble-transcendental. Rescaling the bilinear form does not change the underlying module.
So $T_\Co$ and $L$ have the same underlying $\bZ$-module and $\beta_{T_\Co}=2\,\beta_L$.

For $v,x\in T_\Co$ then $\beta_{T_\Co}(v,x)=2\beta_L(v,x)$, so every value is [even]{.other-sense}, whether or not $v$ pairs nontrivially with something: $\divisibility_{T_\Co}(v)$ is [even]{.other-sense} for every $v$.

For the second, $\divisibility_{T_\Co}(v)=2\divisibility_L(v)$, so $\divisibility_{T_\Co}(v)=2$ exactly when $\divisibility_L(v)=1$, that is when no integer $m>1$ divides every value $\beta_L(v,x)$.
Because $L$ is unimodular, $\beta_L^{\sharp}\colon L\to L^{*}$ is an @{term:def:isomorphism-of-objects/isomorphism}, and $\beta_L(v,-)$ is divisible by $m$ exactly when $v\in mL$; so $\divisibility_L(v)=1$ is the indivisibility of the functional $\beta_L(v,-)$, equivalently the primitivity of $v$ in $L$, and in coordinates it is the statement that the gcd of the coordinates of $v$ is one.
Evaluated in a $\ZZ$-basis with Gram matrix $G$, the @{term:def:lattice-divisibility/divisibility} is the gcd of the entries of $Gv$, which is the gcd of the coordinates of $v$ exactly when $G$ is unimodular; the two gcds are then related by the adjugate, whose entries are integral.
The gcd of the coordinates is itself basis-independent, since one $\ZZ$-basis of $L$ changes to another by a unimodular matrix.
@{term:def:lattice-divisibility/initial-divisibility} one implies primitivity in every integral @{term:def:lattice/lattice}: if $v=mw$ with $m>1$, then every pairing $(v,x)=m(w,x)$ is divisible by $m$. The converse can fail in a nonunimodular @{term:def:lattice/lattice}; the generator of $\generators{2}$ is @{term:def:saturation/primitive} and has @{term:def:lattice-divisibility/divisibility} $2$.
:::

::: {.proposition #prop:tco-split-maximal title="$T_\Co$ is a twist with two hyperbolic summands"}

The @{term:def:lattice/lattice} $B\cong\latI_{2,9}$ of @prop:tco-as-twist has no proper integral @{term:def:overlattice} and has two @{term:def:hyperbolic-plane/hyperbolic} summands:
$$
B \cong U\oplus U\oplus\latI_{0,7},
\qquad\text{hence}\qquad
T_\Co \cong U(2)^{\oplus 2}\oplus\latI_{0,7}(2) = U(2)^{\oplus 2}\oplus A_1^{\oplus 7}
.
$$
In a decomposition $T_\Co = B(2)$ with $B = U\oplus U\oplus\latI_{0,7}$, an @{term:def:isotropic-subspace/isotropic} @{term:def:based-module} vector $e$ of one @{term:def:hyperbolic-plane/hyperbolic} summand and the plane $J$ spanned by @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors of both have
$$
e^{\perp}/e \cong \latI_{1,8}(2) = (9,9,1)_1,
\qquad
J^{\perp}/J \cong \latI_{0,7}(2) \cong A_1^{\oplus 7} = (7,7,1)_0
.
$$
:::

::: {.proof proves="prop:tco-split-maximal"}

$B$ is unimodular. Any integral @{term:def:overlattice} $B'$ in $B_\QQ$ satisfies $B\subseteq B'\subseteq B^\vee=B$, since every element of $B'$ pairs integrally with $B$; hence $B'=B$.
The @{term:def:lattice/lattice} $U\oplus U\oplus\latI_{0,7}$ is unimodular of @{term:def:signature} $(2,9)$ and @{term:def:odd-lattice/odd}, because $\latI_{0,7}$ is, so it is isometric to $\latI_{2,9}\cong B$ by @thm:indefinite-unimodular-classification.
Twisting this isometry by $2$ gives the decomposition of $T_\Co = B(2)$, with $\latI_{0,7}(2) = \generators{-2}^{\oplus 7} = A_1^{\oplus 7}$.
For the quotients, take $e$ to be an @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vector of the first @{term:def:hyperbolic-plane/hyperbolic} summand of $B\cong U\oplus U\oplus\latI_{0,7}$; then $e^{\perp B} = \ZZ e\oplus U\oplus\latI_{0,7}$ and $e^{\perp}/e\cong U\oplus\latI_{0,7}\cong\latI_{1,8}$, which is @{term:def:odd-lattice/odd} unimodular of @{term:def:signature} $(1,8)$.
Taking $J$ to be spanned by @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors of the two @{term:def:hyperbolic-plane/hyperbolic} summands gives $J^{\perp B} = J\oplus\latI_{0,7}$ and $J^{\perp}/J\cong\latI_{0,7}$.
Twisting by $2$ and reading off invariants gives $\latI_{1,8}(2) = (9,9,1)$ of @{term:def:signature} $(1,8)$ and $\latI_{0,7}(2) = \generators{-2}^{\oplus 7} = (7,7,1)$ of @{term:def:signature} $(0,7)$.
:::

## Primitive isotropic planes and lines

::: {.theorem #thm:plane-transitivity-tco title="Primitive isotropic planes of $T_\Co$"}

$\Orth^+(T_\Co)$ acts transitively on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes of $T_\Co$.
:::

::: {.proof proves="thm:plane-transitivity-tco"}

By @prop:tco-as-twist $T_\Co=B(2)$ with $B=\latI_{2,9}$. Twisting by $2$ @{term:def:group-orbit/preserves} the module, isometries,
orthogonality and isotropy, so $\Orth^+(T_\Co)=\Orth^+(B)$ as subgroups of $\GL(B)$, and the @{term:def:saturation/primitive}
@{term:def:isotropic-subspace/isotropic} planes of the two @{term:def:lattice/lattices} are the same set.

Let $J,J'$ be @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes of $B$, and choose @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines $l\subset J$ and
$l'\subset J'$; a @{term:def:saturation/primitive-vector} of a @{term:def:saturation/primitive-sublattice} is @{term:def:saturation/primitive} in $B$. By
@lem:I29-plus-line-transitivity some $g\in\Orth^+(B)$ carries $l$ to $l'$. [Split]{.other-sense} $B=P'\perp M'$ at $l'$ by
@lem:odd-unimodular-isotropic-splitting(1), so $l'^{\perp B}=l'\perp M'$ with $M'\cong\latI_{1,8}$. An
@{term:def:isotropic-subspace/isotropic} plane $K\supset l'$ lies in $l'^{\perp B}$, and $K=l'\oplus(K\cap M')$ with $K\cap M'$ a @{term:def:saturation/primitive}
@{term:def:isotropic-subspace/isotropic} line of $M'$, because the $M'$-component of an element of $K$ lies in $K$. Apply this to $K=g(J)$
and $K=J'$. By @prop:rank-nine-line-transitivity some $\varphi\in\Orth^+(M')$ carries $g(J)\cap M'$ to
$J'\cap M'$. Then $\id_{P'}\perp\varphi\in\Orth^+(B)$ by @lem:split-isometry-spinor-norm, it fixes $l'$, and it
carries $g(J)$ to $J'$. So $(\id_{P'}\perp\varphi)\circ g\in\Orth^+(B)$ carries $J$ to $J'$.
:::

::: {.corollary #cor:tco-isotropic-splitting title="Isotropic quotients of $T_\Co$"}

Let $l$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line and $J$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane of $T_\Co$. Then
$T_\Co=\latI_{1,1}(2)\perp\latI_{1,8}(2)$ with $l\subset\latI_{1,1}(2)$, and
$$
l^{\perp T_\Co}/l\cong\latI_{1,8}(2),\qquad J^{\perp T_\Co}/J\cong\latI_{0,7}(2).
$$
Moreover $T_\Co\cong U(2)\perp U(2)\perp\latI_{0,7}(2)$.
:::

::: {.proof proves="cor:tco-isotropic-splitting"}

By @prop:tco-as-twist, $T_\Co=B(2)$ with $B=\latI_{2,9}$. Twisting by $2$ @{term:def:group-orbit/preserves} the underlying module,
orthogonality and isotropy, so it suffices to prove the untwisted statements for $B$ and @{term:def:form-twist} the result.
The splitting and $l^{\perp B}/l\cong\latI_{1,8}$ are @lem:odd-unimodular-isotropic-splitting(1).

For $J$, choose a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $l\subset J$ and @{term:def:split-form/split} $B=P\perp M$ at $l$. As in the proof of
@thm:plane-transitivity-tco, $J=l\oplus\ZZ m$ with $\ZZ m$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of
$M\cong\latI_{1,8}$. Then $J^{\perp B}=\theset{x\in l\perp M\st x\cdot m=0}=l\perp m^{\perp M}$, and
$m^{\perp M}=\ZZ m\perp N$ with $N\cong\latI_{0,7}$ by @lem:odd-unimodular-isotropic-splitting(2). Hence
$J^{\perp B}=J\perp N$ and $J^{\perp B}/J\cong\latI_{0,7}$.

The @{term:def:lattice/lattice} $U\perp U\perp\latI_{0,7}$ is @{term:def:odd-lattice/odd}, unimodular and @{term:def:definiteness/indefinite} of @{term:def:signature} $(2,9)$, so it is
isometric to $B$ by @thm:indefinite-unimodular-classification.
:::

## The unpolarized Coble boundary {#sec-unpolarized-cusps}

::: {.theorem #thm:unpolarized-cusps title="unpolarized Coble cusps"}
The quotient $O^+(T_{\Co})\backslash\bD_{\Co}$ has one @{term:def:group-orbit/orbit} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and one @{term:def:group-orbit/orbit} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes.
For representatives $e$ and $J$,

$$
e^\perp/e\cong I_{1,8}(2),
\qquad
J^\perp/J\cong I_{0,7}(2).
$$

:::

::: {.proof proves="thm:unpolarized-cusps"}
By @prop:tco-as-twist, $T_\Co=I_{2,9}(2)$, so $O^+(T_\Co)=O^+(I_{2,9})$ and the two @{term:def:lattice/lattices} have the same
@{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and planes. Transitivity on lines is @lem:I29-plus-line-transitivity, and on
planes it is @thm:plane-transitivity-tco. The quotients are given by @cor:tco-isotropic-splitting.
:::

## The discriminant form of $T_\Co$

::: {.definition #def:coble-mod-four-form title="The mod-$4$ norm on $B/2B$" defines="mod-$4$ norm; q|$Q$"}

For $B = \generators{1}\oplus E_{10}$ as in @prop:tco-as-twist, define the @{term:def:coble-mod-four-form} by
$$
\begin{aligned}
Q: B/2B &\to \ZZ/4\ZZ \\
x + 2B &\mapsto \beta_B(x, x) \bmod 4
.
\end{aligned}
$$
This is well defined, since $\beta_B(x + 2z, x + 2z) = \beta_B(x,x) + 4\beta_B(x,z) + 4\beta_B(z,z)$.
:::

::: {.lemma #lem:coble-discriminant-form title="The discriminant form of $T_\Co$ is half the mod-$4$ norm"}

The map $x\mapsto\pi_{T_\Co}(x/2)$ induces an @{term:def:isomorphism-of-objects/isomorphism} $B/2B\isoto A_{T_\Co}\cong(\ZZ/2\ZZ)^{11}$, under which
$$
q_{T_\Co}\qty{\pi_{T_\Co}(x/2)} = \tfrac12 Q(x+2B)\in\tfrac12\ZZ/2\ZZ
.
$$
Hence:

1. the class $\pi_{T_\Co}(x/2)$ is @{term:def:orthogonal-complement/isotropic} if and only if $\beta_B(x,x)\in4\ZZ$;
2. a @{term:def:group/group} automorphism of $A_{T_\Co}$ @{term:def:form-categories/preserves} $q_{T_\Co}$ if and only if, transported to $B/2B$, it maps each of the four @{term:def:fiber-cofiber/fibers} $\inverseof{Q}(0),\dots,\inverseof{Q}(3)$ to itself.
:::

::: {.proof proves="lem:coble-discriminant-form"}

$B$ is unimodular of @{term:def:rank-of-free-module/rank} $11$ and $T_\Co = B(2)$ (@prop:tco-as-twist), so @prop:twisted-unimodular-discriminant gives the @{term:def:isomorphism-of-objects/isomorphism} and the formula $q_{T_\Co}(\pi(x/2)) = \tfrac12\beta_B(x,x)+2\ZZ$, which is $\tfrac12 Q(x+2B)$.
Multiplication by $\tfrac12$ is a bijection $\ZZ/4\ZZ\isoto\tfrac12\ZZ/2\ZZ$, so $q_{T_\Co}$ and $Q$ have the same @{term:def:injective-map/fibers}.
Part 1 is the @{term:def:injective-map/fiber} over $0$.
For part 2, a @{term:def:group/group} automorphism $g$ @{term:def:form-categories/preserves} $q_{T_\Co}$ exactly when $Q\circ g = Q$, which is the condition that $g$ maps each @{term:def:injective-map/fiber} of $Q$ to itself.
:::

::: {.lemma #lem:f2-quadratic-gauss-sum title="The sign of the Gauss sum of a quadratic form over $\bF_2$"}

Let $V$ be an $\bF_2$-vector space of dimension $2m$ with a quadratic form $\bar q\colon V\to\bF_2$ whose polar form is @{term:def:polarization/nondegenerate}, and put
$$
\Sigma(\bar q)\definedas\sum_{x\in V}(-1)^{\bar q(x)} = \#\inverseof{\bar q}(0) - \#\inverseof{\bar q}(1)
.
$$
Then $\Sigma(\bar q) = 2^m$ if $\bar q$ is of plus type and $\Sigma(\bar q) = -2^m$ if $\bar q$ is of minus type, in the sense of [@CCN+85, Tables 2 and 6]: of @{term:def:witt-index} $m$, respectively $m-1$.
Hence
$$
\#\inverseof{\bar q}(0) = 2^{2m-1} + \tfrac12\Sigma(\bar q)
,
$$
and $\bar q$ is of plus type if and only if it has $2^{2m-1}+2^{m-1}$ zeros.
:::

::: {.proof proves="lem:f2-quadratic-gauss-sum"}

Write $b$ for the polar form, $b(x,y) = \bar q(x+y)-\bar q(x)-\bar q(y)$.
Let $W\subseteq V$ be a totally singular subspace of [maximal]{.other-sense} dimension $k$, the @{term:def:witt-index}.
For $x\in W^{\perp}$ and $w\in W$, $\bar q(x+w) = \bar q(x) + b(x,w) + \bar q(w) = \bar q(x)$, so $\bar q$ descends to a quadratic form on $W^{\perp}/W$.
For $x\notin W^{\perp}$, the map $w\mapsto b(x,w)$ is a nonzero linear functional on $W$, and $\bar q(x+w) = \bar q(x)+b(x,w)$, so $\bar q$ takes each value on exactly half of the coset $x+W$ and the coset contributes $0$ to $\Sigma(\bar q)$.
Hence
$$
\Sigma(\bar q) = \sum_{x\in W^{\perp}}(-1)^{\bar q(x)} = \abs{W}\cdot\Sigma\qty{\bar q|_{W^{\perp}/W}}
.
$$
Since $b$ is @{term:def:polarization/nondegenerate}, $\dim W^{\perp} = 2m-k$, so $W^{\perp}/W$ has dimension $2m-2k$; the polar form it induces is @{term:def:polarization/nondegenerate}, and by maximality of $W$ the induced form has no nonzero singular vector.
So $2m-2k\leq2$: in dimension at least $3$, a nonzero $x$ and some $x'\in x^{\perp}\sm\generators{x}$ give $x+x'\neq0$ with $\bar q(x+x') = \bar q(x)+\bar q(x')+b(x,x') = 1+1+0 = 0$.
If $k = m$ then $W^{\perp} = W$ and $\Sigma(\bar q) = 2^m$.
If $k = m-1$ then $W^{\perp}/W$ is a plane on which $\bar q$ takes the value $1$ at its three nonzero vectors, so $\Sigma\qty{\bar q|_{W^{\perp}/W}} = 1-3 = -2$ and $\Sigma(\bar q) = -2^m$.
The zero count follows from $\#\inverseof{\bar q}(0)+\#\inverseof{\bar q}(1) = 2^{2m}$.
:::

::: {.lemma #lem:even-unimodular-mod-two-form title="The mod-$2$ form of an even unimodular lattice"}

Let $M$ be an @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of @{term:def:rank-of-free-module/rank} $2m$, and define $\bar q_M\colon M/2M\to\bF_2$ by $\bar q_M(x+2M) = \tfrac12\beta_M(x,x)\bmod 2$.
Then $\bar q_M$ is a quadratic form with @{term:def:polarization/nondegenerate} polar form, it is of plus type, and it has $2^{2m-1}+2^{m-1}$ zeros.
In particular $\bar q_{U}$, $\bar q_{E_8}$ and $\bar q_{E_{10}}$ have $3$, $136$ and $528$ zeros.
:::

::: {.proof proves="lem:even-unimodular-mod-two-form"}

By @prop:twisted-unimodular-discriminant, $x\mapsto\pi_{M(2)}(x/2)$ identifies $M/2M$ with $A_{M(2)}$, and $q_{M(2)}(\pi(x/2)) = \tfrac12\beta_M(x,x)+2\ZZ$, which lies in $\ZZ/2\ZZ$ because $M$ is @{term:def:even-lattice/even}; so $q_{M(2)}$ is $\bar q_M$ under the identification $\ZZ/2\ZZ = \bF_2$.
Its polar form is $\beta_M\bmod 2$, which is @{term:def:polarization/nondegenerate} because the Gram matrix of $M$ has determinant $\pm1$.

Let $(n_+,n_-)$ be the @{term:def:signature} of $M$.
The finite quadratic module $A_M$ is zero, so @thm:milgram applied to $M$ gives $n_+-n_-\equiv0\pmod 8$.
The @{term:def:lattice/lattice} $M(2)$ is @{term:def:even-lattice/even} of the same @{term:def:signature}, so @thm:milgram applied to $M(2)$ gives $\operatorname{Br}(A_{M(2)}) = 0$, that is, $\gamma(A_{M(2)}) = 1$ in @def:brown-invariant.
Since $\exp(\pi i\,q_{M(2)}) = (-1)^{\bar q_M}$ and $\#A_{M(2)} = 2^{2m}$, this says $\Sigma(\bar q_M) = 2^m$.
By @lem:f2-quadratic-gauss-sum, $\bar q_M$ is of plus type with $2^{2m-1}+2^{m-1}$ zeros.
For $U$, $E_8$ and $E_{10}$ the @{term:def:rank-of-free-module/rank} is $2$, $8$ and $10$, which gives $3$, $136$ and $528$.
:::

::: {.lemma #lem:weyl-E8-mod-two title="The reduction of $W(E_8)$ modulo $2$"}

Reduction modulo $2$ is a surjective homomorphism from $W(E_8)$ onto the isometry @{term:def:group/group} $\operatorname{GO}^+_8(2)$ of $(E_8/2E_8,\bar q_{E_8})$, with @{term:def:kernel-cokernel} $\theset{\pm\id_{E_8}}$.
In particular $\abs{\operatorname{GO}^+_8(2)} = \tfrac12\abs{W(E_8)} = 348\,364\,800$.
:::

::: {.proof proves="lem:weyl-E8-mod-two"}

An isometry $w$ of $E_8$ satisfies $\beta(wx,wx) = \beta(x,x)$ and $w(2E_8) = 2E_8$, so its reduction $\bar w$ is an isometry of $\bar q_{E_8}$, and $w\mapsto\bar w$ is a homomorphism.
The roots $e_1\pm e_2$, $e_3\pm e_4$, $e_5\pm e_6$, $e_7\pm e_8$ of @ex:E8-roots are pairwise @{term:def:orthogonal-complement/orthogonal} and span $E_8\tensor\QQ$, so the product of their @{term:def:reflection-in-a-vector/reflections} is $-\id_{E_8}$; it lies in $W(E_8)$ and reduces to the identity.

Let $\bar w = \id$ and let $r$ be a root, so $r^2 = -2$ and $w(r)-r\in 2E_8$.
A nonzero $x = 2y\in 2E_8$ has $x^2 = 4y^2\leq -8$, because $E_8$ is @{term:def:even-lattice/even} and @{term:def:definiteness/negative-definite} (@thm:E8-characterization).
By the Cauchy--Schwarz inequality for the positive-definite form $-\beta$, $\abs{\beta(w(r),r)}\leq 2$, with $\beta(w(r),r) = 2$ only for $w(r) = -r$.
So $(w(r)-r)^2 = -4-2\beta(w(r),r)\geq -8$, with equality only for $w(r) = -r$, and therefore $w(r) = \pm r$.
If two simple roots $r_i$, $r_j$ are joined in the Dynkin diagram, then $r_i+r_j$ has square $-2$ and is a root, so $w(r_i+r_j) = \pm(r_i+r_j)$ forces the signs of $r_i$ and $r_j$ to agree.
The Dynkin diagram of $E_8$ is connected and the simple roots form a @{term:def:based-module} of $E_8$, so $w = \pm\id_{E_8}$.
Hence the @{term:def:kernel-cokernel} is $\theset{\pm\id_{E_8}}$, and the @{term:def:codomain-of-a-map/image} has order $\tfrac12\abs{W(E_8)} = 348\,364\,800$.

By @lem:even-unimodular-mod-two-form, $\bar q_{E_8}$ is a quadratic form of plus type on $\bF_2^8$ with @{term:def:polarization/nondegenerate} polar form, so its isometry @{term:def:group/group} is $\operatorname{GO}^+_8(2)$.
Its order is $348\,364\,800$, by a full @{term:def:group/group} construction from the Gram matrix of $E_8$ in `computations/reports/coble_orthogonal_group_orders.g`: the @{term:def:group/group} is generated by the @{term:def:orthogonal-complement/orthogonal} transvections $\tau_a(x)=x+b(x,a)a$ for the $120$ classes with $q(a)=1$, every generator is checked to preserve $q$, and a @{term:def:based-module} is followed through an @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} chain in which the @{term:def:group-orbit/orbit} of each @{term:def:based-module} vector under its current @{term:def:group-orbit/stabilizer} is compared with the set of all vectors satisfying the same Gram data and independent of the preceding ones; `computations/reports/coble_orthogonal_group_orders-run.txt` records the order, the $136$ zeros of $\bar q_{E_8}$ and four @{term:def:orthogonal-complement/orthogonal} @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-pairs}. It agrees with the order formula $\abs{\operatorname{GO}^+_{2m}(q)} = 2N$, $N = q^{m(m-1)}(q^m-1)\prod_{i=1}^{m-1}(q^{2i}-1)$, at $q = 2$, $m = 4$ [@CCN+85, Tables 2 and 6]: $2\cdot2^{12}\cdot15\cdot3\cdot15\cdot63 = 348\,364\,800$.
So the @{term:def:codomain-of-a-map/image}, of order $\tfrac12\abs{W(E_8)} = 348\,364\,800$, is all of $\operatorname{GO}^+_8(2)$.
:::

::: {.proposition #prop:coble-odd-block-integral-lifts title="Odd block actions lift with their exact order"}

Write $T_\Co = \generators{2}\perp U(2)\perp E_8(2)$ and let
$$
P = \Orth(A_{U(2)},q)\times\Orth(A_{E_8(2)},q)
$$
be the block-preserving subgroup of the @{term:def:orthogonal-complement/orthogonal-complement} of the @{term:def:two-elementary-isotropic-types/characteristic} class, as in `computations/reports/coble_860-binary-models.py` (part E).
Every $P$-class $C$ of [odd]{.other-sense} order $n$ contains $\bar g\in C$ having a representative $\widehat g\in \Orth(T_\Co)$ such that $\widehat g^n = 1$ and $\rho_{T_\Co}(\widehat g) = \bar g$.
For $G = \Orth(A^0,q)$, each of the twelve odd-order $G$-conjugacy classes meeting $P$ likewise contains an element of $P$ having a same-order integral lift.
:::

::: {.proof proves="prop:coble-odd-block-integral-lifts"}

In the two-dimensional @{term:def:hyperbolic-plane} $A_{U(2)}$, let $u,v$ be the two nonzero classes of $q$-value zero; then $u+v$ has $q$-value one.
A nonidentity isometry must exchange $u$ and $v$ and fix $u+v$, so it has order two.
Hence an [odd]{.other-sense} block action is $\id_{A_{U(2)}}\perp\bar w$ for some $\bar w$ of [odd]{.other-sense} order $n$ in $\operatorname{GO}^+_8(2)$.

By @lem:weyl-E8-mod-two, choose $w\in W(E_8)$ reducing to $\bar w$.
Then $w^n = \pm\id_{E_8}$. Put $\widetilde w = w^{n+1}$.
Because $n$ is [odd]{.other-sense}, $n+1$ is [even]{.other-sense} and
$$
\widetilde w^n = (w^n)^{n+1} = \id_{E_8},
\qquad
\overline{\widetilde w} = \bar w^{n+1} = \bar w.
$$
The order of $\widetilde w$ is exactly $n$: its reduction already has order $n$.
Finally, $\widehat g = \id_{\generators{2}}\perp\id_{U(2)}\perp\widetilde w$ is an integral Gram-preserving action with $q$-refined reduction $\id_{A_{U(2)}}\perp\bar w$, hence with reduction the given block class.
Part E of `computations/reports/coble_860-binary-models.py` proves that these reductions represent the twelve odd-order classes meeting $P$, so each of the twelve odd-order classes has a lift.
:::

::: {.proposition #prop:coble-q-fibers title="The fibers of $Q$"}

The four @{term:def:fiber-cofiber/fibers} of $Q$ on the $2^{11} = 2048$ classes of $B/2B$ have cardinalities
$$
\abs{\inverseof{Q}(0)} = 528,\quad
\abs{\inverseof{Q}(1)} = 528,\quad
\abs{\inverseof{Q}(2)} = 496,\quad
\abs{\inverseof{Q}(3)} = 496
.
$$
In particular $A_{T_\Co}$ contains exactly $528$ @{term:def:descent-class/isotropic-classes}, of which $527$ are nonzero.
:::

::: {.proof proves="prop:coble-q-fibers"}

Write $B = \generators{v}\oplus E_{10}$ with $v^2 = 1$ and let $x = \varepsilon v + y$ represent a class of $B/2B$, with $\varepsilon\in\theset{0,1}$ and $y$ ranging over $E_{10}/2E_{10}$.
Then $\beta_B(x,x) = \varepsilon + \beta_{E_{10}}(y,y)$, and $\beta_{E_{10}}(y,y)\equiv 2\bar q_{E_{10}}(y)\pmod 4$ with $\bar q_{E_{10}}$ as in @lem:even-unimodular-mod-two-form.
Hence $Q(x) = \varepsilon + 2\bar q_{E_{10}}(y)$: the classes with $Q = 0$ and those with $Q = 1$ are each in bijection with the zeros of $\bar q_{E_{10}}$, and the classes with $Q = 2$ and those with $Q = 3$ are each in bijection with its non-zeros.
By @lem:even-unimodular-mod-two-form, $\bar q_{E_{10}}$ has $528$ zeros and $2^{10}-528 = 496$ non-zeros.
The @{term:def:descent-class/isotropic-classes} are the @{term:def:injective-map/fiber} $\inverseof{Q}(0)$ by @lem:coble-discriminant-form(1), and the zero class is one of them.
:::

## The isometry group of the discriminant form

::: {.proposition #prop:coble-discriminant-group title="$\Orth(q_{T_\Co})$ is the discriminant group of $E_{10}(2)$"}

Restriction to the subgroup
$$
A^0 \definedas \theset{ x\in A_{T_\Co} \mid q_{T_\Co}(x)\in\ZZ/2\ZZ } \cong A_{E_{10}(2)}
$$
of @{term:def:index} $2$ induces an @{term:def:isomorphism-of-objects/isomorphism}
$$
\Orth(A_{T_\Co}, q_{T_\Co}) \iso \Orth(A_{E_{10}(2)}, q_{E_{10}(2)}) \cong \operatorname{GO}^+_{10}(2)
,
$$
and hence
$$
\abs{\Orth(A_{T_\Co}, q_{T_\Co})} = 2^{21}\cdot 3^5\cdot 5^2\cdot 7\cdot 17\cdot 31
= 46\,998\,591\,897\,600
.
$$
:::

::: {.proof proves="prop:coble-discriminant-group"}

Write $A_{T_\Co} = \generators{\bar h}\oplus A_{E_{10}(2)}$ with $\bar h$ the class of $\tfrac12 h$ for $h$ the @{term:def:based-module} vector of $\generators{2}$, so that $q_{T_\Co}(\bar h) = \tfrac12$ and $\bar h$ is @{term:def:orthogonal-complement/orthogonal} to $A_{E_{10}(2)}$ for the @{term:def:discbil}.
Since $q_{E_{10}(2)}$ is $\ZZ/2\ZZ$-valued, $A^0 = A_{E_{10}(2)}$, and $A^0$ is intrinsically defined by $q_{T_\Co}$, hence preserved by every isometry.
Restriction therefore gives a homomorphism $\rho\colon\Orth(A_{T_\Co}, q_{T_\Co})\to\Orth(A^0, q_{T_\Co}|_{A^0})$.

$\rho$ is @{term:def:injective-map/injective}.
If $g$ restricts to the identity on $A^0$ then $g(\bar h) = \bar h + z$ for some $z\in A^0$, and preservation of the bilinear form gives $b(z, y) = b(g\bar h, y) - b(\bar h, y) = 0$ for every $y\in A^0$; by @prop:discriminant-nondegenerate, the form $q_{E_{10}(2)}$ is @{term:def:polarization/nondegenerate}, so $z = 0$.

$\rho$ is surjective.
Given $g_0\in\Orth(A^0)$, extend it by $\bar h\mapsto\bar h$; the extension @{term:def:form-categories/preserves} $q_{T_\Co}$ because the decomposition $A_{T_\Co} = \generators{\bar h}\perp A^0$ is @{term:def:orthogonal-complement/orthogonal}.

By @lem:even-unimodular-mod-two-form, $(A_{E_{10}(2)}, q_{E_{10}(2)})$ is the $10$-dimensional $\bF_2$-space $E_{10}/2E_{10}$ with the plus-type form $\bar q_{E_{10}}$, so its isometry @{term:def:group/group} is $\operatorname{GO}^+_{10}(2)$.
For $n = 2m$ and $q$ a prime power, $\abs{\operatorname{GO}^+_{2m}(q)} = 2N$ with $N = q^{m(m-1)}(q^m-1)\prod_{i=1}^{m-1}(q^{2i}-1)$ [@CCN+85, Tables 2 and 6]; at $q = 2$, $m = 5$ this is the order below.
Its order is $46\,998\,591\,897\,600$, by the same full @{term:def:group/group} construction in `computations/reports/coble_orthogonal_group_orders.g`: the $496$ @{term:def:orthogonal-complement/orthogonal} transvections $\tau_a$ with $q(a)=1$ generate the @{term:def:group/group}, each is checked to preserve $q$, and the @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} chain verifies the generation level by level on a [basis]{.other-sense} of $E_{10}/2E_{10}$; the transcript `computations/reports/coble_orthogonal_group_orders-run.txt` records the product of the @{term:def:group-orbit/orbit} [lengths]{.other-sense}
$$
2^{21}\cdot 3^5\cdot 5^2\cdot 7\cdot 17\cdot 31 = 46\,998\,591\,897\,600
,
$$
and the order of the isometry @{term:def:group/group} of the $\ZZ/4\ZZ$-valued form on all of $B/2B$, which is the same number by the restriction @{term:def:isomorphism-of-objects/isomorphism} above.
:::

::: {.theorem #thm:coble-isotropic-class-orbits title="Two orbits of isotropic classes"}

The @{term:def:group/group} $\Orth(A_{T_\Co}, q_{T_\Co})$ has exactly two @{term:def:group-orbit/orbits} on the $528$ @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$: the zero class, and the set of all $527$ nonzero @{term:def:descent-class/isotropic-classes}.
:::

::: {.proof proves="thm:coble-isotropic-class-orbits"}

An @{term:def:descent-class/isotropic-class} lies in $A^0$, so by @prop:coble-discriminant-group the action is that of $\Orth(A_{E_{10}(2)}, q_{E_{10}(2)})$ on the singular vectors of the @{term:def:polarization/nondegenerate} quadratic form $\bar q_{E_{10}}$ on the $10$-dimensional $\bF_2$-space $E_{10}/2E_{10}$ (@lem:even-unimodular-mod-two-form).
Witt's extension theorem for @{term:def:polarization/nondegenerate} quadratic forms over a field states that an isometry between subspaces extends to the whole space; applied to the lines spanned by two nonzero singular vectors it shows that the @{term:def:lattice-isometries} is transitive on nonzero singular vectors.
The zero class is fixed, and by @prop:coble-q-fibers there are $528 - 1 = 527$ nonzero singular vectors.
:::

## Finite-order integral lifting and finite automorphisms

::: {.question #qst:coble-exact-order-discriminant-lifts title="Which finite discriminant actions lift with their exact order?"}


Research: [research#860](https://github.com/dzackgarza/research/issues/860).

Let $T=T_\Co$ and $\rho=\rho_{T_\Co}\colon\Orth(T)\to\Orth(q_T)$, with the finite @{term:def:codomain-of-a-map/target} identified in @prop:coble-discriminant-group. For $G=\Orth(T)$ or $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T)$, write $Q_G=\rho(G)$. For each conjugacy class $C$ in $Q_G$, determine
$$
m_G(C)=\min\{\operatorname{ord}(u):u\in G,\ \operatorname{ord}(u)<\infty,\ \rho(u)\in C\},
$$
with the [minimum]{.other-sense} of the empty set defined as infinity. In particular, determine when $m_G(C)=\operatorname{ord}(c)$ for $c\in C$, and give integral witnesses or impossibility proofs for the remaining cases. Conjugacy in $Q_G$ makes the [minimum]{.other-sense} independent of the representative, since every conjugating element of $Q_G$ has a lift in $G$. For the degree-$2$ @{term:def:group/group}, distinguish conjugacy in the block subgroup from conjugacy in the full finite @{term:def:lattice-isometries}. Component preservation is an additional condition on even-order lifts.

The odd-order block classes are covered by @prop:coble-odd-block-integral-lifts. The dimension-ten plus-type table in [the odd-order computation](https://github.com/dzackgarza/research/blob/ce4e620171f974bc373a79effd92a3c9819ac1c5/computations/reports/860-binary-table.md) has 24 rows; [the integral gluing report](https://github.com/dzackgarza/research/blob/ce4e620171f974bc373a79effd92a3c9819ac1c5/computations/reports/860-coble-nonblock-integral-lifts.md) records 17 exact-order constructions and seven exclusions, the latter by the following @{term:def:rank-of-free-module/rank} obstruction. If a prime $p$ divides the order $N$ of a finite-order rational linear automorphism, its $(N/p)$-th power has order $p$, so its [minimal]{.other-sense} polynomial is divisible by the @{term:def:irreducible-closed-subset/irreducible} cyclotomic polynomial $\Phi_p$ of @{term:def:degree-of-polynomial/degree} $p-1$. Here $\rank T=11$, which rules out orders divisible by $17$ or $31$ and in particular the seven indicated rows, [even]{.other-sense} if a larger finite lifting order is allowed. The report supplies the explicit matrices and quadratic-refinement checks for the five non-block lifts; the mixed and [even]{.other-sense} orders remain unclassified.

Surjectivity of $\rho$ neither ensures a finite-order preimage nor ensures one of the same order.
:::

::: {.question #qst:coble-finite-automorphism-realization title="Which finite actions on the Coble period lattice occur geometrically?"}


Research: [research#860](https://github.com/dzackgarza/research/issues/860).

For the degree-$2$ family of covers of @thm:coble-chamber-stack-presentations, let $H$ be a finite @{term:def:group/group} with a specified @{term:def:permutation-representation/representation} $a:H\to\Orth(T_\Co)$. Determine whether there exist a member $(S,\pi:X\to S,\iota,h)$, a compatible marking, and a homomorphism $H\to\operatorname{Aut}(X,\iota,\pi^*h)$ inducing $a$ on $T_\Co$. For @{term:def:permutation-representation/faithful} geometric actions, determine the possible @{term:def:kernel-cokernel} of the action on $T_\Co$ as well. Specify whether the action is on the cover or on the quotient surface.

The integral gluing must extend the action to the full K3 @{term:def:lattice/lattice} compatibly with the invariant-lattice action, the @{term:def:endomorphism-monoid/involution} and the @{term:def:numerical-polarization/polarization}. The @{term:def:hsd-period-domain/period} line must be invariant under the extended action and lie in the actual @{term:def:period-map/period} @{term:def:codomain-of-a-map/image}, and the extensions must preserve an actual Kähler chamber. These are separate requirements of the strong Torelli theorem used in @thm:gamma-co-is-the-stack-monodromy. A lift of an individual discriminant action of [exact]{.other-sense} order is an [arithmetic]{.other-sense} input to this question, not sufficient for a Hodge-theoretic realization, and a @{term:def:permutation-representation/faithful} action on $X$ need not be @{term:def:permutation-representation/faithful} on $T_\Co$. [Even]{.other-sense} a collection of individual lifts need not define a homomorphism for a prescribed noncyclic @{term:def:group/group}.

No reduction of @prob:component-classification or @prob:comparison-theorem to this finite-action classification is known.
:::

## From discriminant classes to lattice vectors

::: {.proposition #prop:coble-primitive-isotropic-classes title="Primitive isotropic vectors and their discriminant classes"}

Every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v\in T_\Co$ has $\divisibility_{T_\Co}(v) = 2$, and its associated class
$$
v^* \definedas \tfrac{1}{2}v + T_\Co \in A_{T_\Co}
$$
is a nonzero @{term:def:descent-class/isotropic-class}.
By @thm:coble-isotropic-class-orbits, all such classes lie in the single nonzero @{term:def:group-orbit/orbit}.
:::

::: {.proof proves="prop:coble-primitive-isotropic-classes"}

By @lem:divisibilityAlwaysTwoTco, $\divisibility_{T_\Co}(v)=2$. By @def:coble-discriminant-forms and the @{term:def:lattice-divisibility/divisibility} conventions of the @{term:def:lattice/initial-lattice} Theory section, $v^*$ therefore has order $2$ in $A_{T_\Co}$, so $v^*\neq0$.
Writing $v\in B$ and using $\beta_{T_\Co} = 2\beta_B$, isotropy of $v$ gives $\beta_B(v,v) = 0$, hence $q_{T_\Co}(v^*) = 0$ by @lem:coble-discriminant-form(1).
By @thm:coble-isotropic-class-orbits, the nonzero @{term:def:descent-class/isotropic-classes} form a single @{term:def:group-orbit/orbit}.
:::

::: {.lemma #lem:stable-orthogonal-not-transitive title="The stable orthogonal group is not transitive on isotropic lines"}

Let $B = U\oplus U\oplus\latI_{0,7}$ and $T_\Co = B(2)$ as in @prop:tco-split-maximal, and let $e, f$ be the @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} (@def:based-module) vectors of the first @{term:def:hyperbolic-plane/hyperbolic} summand of $B$, so that in $T_\Co$ they are @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} with $e\cdot f = 2$.
Then no $g\in\widetilde\Orth^+(T_\Co)$ satisfies $g(\ZZ e) = \ZZ f$.
So $\Orth^+(T_\Co)$ is transitive on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $T_\Co$ (@thm:unpolarized-cusps), and it is transitive on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes by @thm:plane-transitivity-tco. The universal @{term:def:transport-and-monodromy/monodromy-group} of the unmarked cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)) is $\Gamma_\Co=\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, so the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient for that @{term:def:group/group} has one $0$-cusp and one $1$-cusp. The @{term:conv:stable-subgroup/stable} @{term:def:group/group} $\widetilde\Orth^+(T_\Co)$ is different: $\ZZ e$ and $\ZZ f$ lie in distinct @{term:conv:stable-subgroup/stable} @{term:def:group-orbit/orbits}, and all its line @{term:def:group-orbit/orbits} are indexed by the $527$ nonzero @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$ (@thm:coble-zero-cusp-count(2)), with one @{term:def:group-orbit/orbit} over each class (@thm:coble-integral-lifting-fibre(1), (2)). These @{term:conv:stable-subgroup/stable} counts belong to the moduli problem of @cor:coble-invariant-marking-monodromy, not to the unmarked stack.

Put $R=\bar\rho^{-1}(P)$. Then $R$ has four line @{term:def:group-orbit/orbits} (@thm:four-r-orbits), one over each of Sterk's cusps $2,3,4,5$, so $\bD(T_\Co)/R$ has four $0$-cusps (@thm:cusp-fibres-four), and its $1$-cusps and incidence are @thm:cusp-diagram-tco. The actual degree-two @{term:def:transport-and-monodromy/monodromy-group} of @def:coble-family-degree-two is $\Gamma_{\Co,2}=R\intersect\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. @thm:o2-positive-parabolic-families proves that $R$ and $\Gamma_{\Co,2}$ have identical line, plane and flag @{term:def:group-orbit/orbit} sets and endpoint incidence, so the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient for the actual $\Gamma_{\Co,2}$ has four $0$-cusps, seven $1$-cusps and the same incidence.
:::

::: {.proof proves="lem:stable-orthogonal-not-transitive"}

By definition of the @{term:conv:stable-subgroup/stable} @{term:def:lattice-isometries}, $g$ acts trivially on $A_{T_\Co}$; and the identification $A_{T_\Co}\cong B/2B$ of @prop:twisted-unimodular-discriminant is $\Orth(B)$-equivariant, $g$ sending the class of $\tfrac12 x$ to the class of $\tfrac12 g(x)$ for $x\in B$.

Suppose $g(\ZZ e) = \ZZ f$, so $g(e) = m f$ for some $m\in\ZZ$. Because $e$ is @{term:def:saturation/primitive} and $g$ is an isometry, $g(e)$ is @{term:def:saturation/primitive}, so $m = \pm1$.
Now $\tfrac12 e\in T_\Co^*$, because $\beta_{T_\Co}\qty{\tfrac12 e, B} = \beta_{B}(e,B)\subseteq\ZZ$; hence $g(\tfrac12 e) = \pm\tfrac12 f$ is again in $T_\Co^*$, and applying $g$ to the class of $\tfrac12 e$ gives the class of $\pm\tfrac12 f$.
That class is the class of $\tfrac12 e$, since $g$ fixes every class, so $\tfrac12(e\mp f)\in T_\Co = B$, that is $e\mp f\in 2B$.
But $e$ and $f$ are two elements of a $\ZZ$-basis of $B$, and the coordinates of $e - f$ on $e$ and $f$ are $1$ and $-1$, so $e\mp f\notin 2B$. Contradiction.
:::

::: {.lemma #lem:character-kernel-orbits title="Orbits of a group and of the kernel of a character"}

Let a @{term:def:group/group} $G$ act on a set $X$, let $\chi\colon G\to\{\pm1\}$ be a surjective homomorphism and $H=\ker\chi$. Then for $x\in X$
$$
Hx = Gx \quad\Longleftrightarrow\quad \Stab_G(x)\not\subseteq H,
$$
and therefore
$$
\#(H\backslash X) \;=\; \#(G\backslash X) \;+\; \#\Bqty{G\text{-orbits } O : \Stab_G(x)\subseteq H \text{ for } x\in O},
$$
the added term counting the $G$-orbits that are unions of exactly two $H$-orbits.
:::

::: {.proof proves="lem:character-kernel-orbits"}

The @{term:def:codomain-of-a-map/target} of $\chi$ is abelian, so $\chi$ is constant on conjugacy classes, conjugates of $\Stab_G(x)$ have the same @{term:def:codomain-of-a-map/image}, and "$\Stab_G(x)\subseteq H$" is a property of the @{term:def:group-orbit/orbit}.

Since $\chi$ is surjective, choose $\sigma\in G$ with $\chi(\sigma)=-1$; then $G = H\cup\sigma H$.
Suppose first that $s\in\Stab_G(x)$ has $\chi(s)=-1$; then $\chi(\sigma s^{-1}) = (-1)(-1) = +1$, so $\sigma s^{-1}\in H$ and $\sigma x = (\sigma s^{-1})sx = (\sigma s^{-1})x\in Hx$, whence $Gx = Hx\cup H\sigma x = Hx$. Conversely if $Gx = Hx$ then $\sigma x\in Hx$, say $\sigma x = hx$ with $h\in H$, and $h^{-1}\sigma\in\Stab_G(x)$ has $\chi = (+1)(-1) = -1$.

Every $G$-orbit is $Hx\cup H\sigma x$, and these two are either equal or disjoint: one or two $H$-orbits. It is one exactly when $\Stab_G(x)\not\subseteq H$. Summing the number of $H$-orbits over the $G$-orbits gives the displayed identity.
:::

::: {.proposition #prop:discriminant-kernel-orbits title="The discriminant kernel and the stable group have the same isotropic orbits"}

Let $B=\latI_{2,9}$, $T_\Co=B(2)$, let $K=\discriminantkernel{T_\Co}$ be the @{term:def:discriminant-rep/discriminant-kernel} and $\widetilde\Orth^+(T_\Co)=\Orth^+(T_\Co)\intersect K$. Then

1. $K\neq\widetilde\Orth^+(T_\Co)$, and $[K:\widetilde\Orth^+(T_\Co)]=2$;
2. $K$ and $\widetilde\Orth^+(T_\Co)$ have the same @{term:def:group-orbit/orbits} on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vectors of $T_\Co$, and the same @{term:def:group-orbit/orbits} on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines.
:::

::: {.proof proves="prop:discriminant-kernel-orbits"}

The @{term:def:group/groups} differ. $B$ is @{term:def:odd-lattice/odd}, so it has a unit vector $v$ with $v^2=1$, and the @{term:def:reflection-in-a-vector/reflection} $s_v(x) = x-2(x,v)v$ is integral and @{term:def:orthogonal-complement/orthogonal}. Modulo $2B$ it is the identity, so $s_v\in K$; and by the @{term:def:reflection-in-a-vector/reflection} computation of @prop:period-spinor-character, $\chi_{\mathrm{per}}(s_v) = \operatorname{sgn}(-q(v)) = -1$, because $q(v) = \tfrac12 > 0$ and $v$ is a positive vector. So $\chi_{\mathrm{per}}$ is nontrivial on $K$, which is therefore not contained in $\Orth^+$, and $[K:\widetilde\Orth^+(T_\Co)]=2$ since $\chi_{\mathrm{per}}$ takes values in $\{\pm1\}$.

The @{term:def:group-orbit/orbits} agree. By @lem:character-kernel-orbits, applied to the restriction of $\chi_{\mathrm{per}}$ to $K$, which is surjective by the first part, it is enough to find, for each @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $x$, an element of $\Stab_K(x)$ with character $-1$.
By @thm:unpolarized-cusps there is $g\in\Orth(B)$ with $g(\ZZ e) = \ZZ x$ for the vector $e$ of @prop:tco-split-maximal, and $e^{\perp B} = \ZZ e\oplus M_0$ with $M_0 = U\oplus\latI_{0,7}\cong\latI_{1,8}$; so $x^{\perp B} = \ZZ x\oplus M$ with $M = g(M_0)\cong\latI_{1,8}$.
Now $\latI_{1,8}$ has a unit vector $v$, and $v\perp x$, so $s_v$ fixes $x$ while lying in $K$ with $\chi_{\mathrm{per}}(s_v)=-1$ by the computation above. Hence every $K$-orbit is $\widetilde\Orth^+(T_\Co)$-stable and the two partitions coincide.

*Vectors and lines.* The map from vector-orbits to line-orbits is surjective always, and @{term:def:injective-map/injective} here because $-\id\in\widetilde\Orth^+(T_\Co)$: it acts trivially on $A_{T_\Co}$, which is $2$-torsion, and $\chi_{\mathrm{per}}(-\id)=+1$, its determinant on the positive plane being $(-1)^2$. So each line-orbit carries exactly one vector-orbit for either @{term:def:group/group}.
:::

## The Eichler criterion and its hypothesis

::: {.proposition #prop:tco-no-hyperbolic-plane title="$T_\Co$ contains no copy of $U$"}

For $x,y\in T_\Co$, the pairing $\beta_{T_\Co}(x,y)$ lies in $2\ZZ$. Hence $T_\Co$ contains no sublattice isometric to $U$, and
@thm:eichler-criterion does not apply to $T_\Co$: the @{term:def:lattice/lattice} is @{term:def:even-lattice/even}, so the evenness hypothesis of that criterion holds, and what fails is its splitting hypothesis.
:::

::: {.proof proves="prop:tco-no-hyperbolic-plane"}

By @prop:tco-as-twist, $T_\Co=B(2)$, so $\beta_{T_\Co}=2\beta_B$ takes [even]{.other-sense} values. A sublattice isometric
to $U$ contains two vectors with pairing $1$.
:::

::: {.proposition #prop:ten-no-second-plane title="$\ten$ does not split off two hyperbolic planes"}

There is no @{term:def:lattice-split} $\ten = U\perp U_1\perp L_0$ with $U_1$ isometric to $U$. Hence @thm:eichler-criterion does not apply to $\ten$ either.
:::

::: {.proof proves="prop:ten-no-second-plane"}

Write $\ten = U\oplus B_0(2)$ with $B_0(2) = U(2)\oplus E_8(2)$ [@AEGS25, Def. 2.3]. A vector of $\ten$ @{term:def:orthogonal-complement/orthogonal} to both @{term:def:based-module} vectors of the $U$ summand has zero components there, so $U^{\perp\ten} = B_0(2)$. Every value of $\beta_\ten$ on $B_0(2)$ is @{term:def:even-lattice/even}, because that @{term:def:lattice/lattice} is doubled, and a sublattice isometric to $U$ needs two vectors with pairing $1$; so $B_0(2)$ contains no copy of $U$, and a second @{term:def:hyperbolic-plane} @{term:def:orthogonal-complement/orthogonal} to the first does not exist.


:::

## The two $0$-cusp lattices {#sec-zero-cusp-lattices}

::: {.proposition #prop:zero-cusp-lattices title="The $0$-cusp lattices of $\fen$ and of $\fco$"}

Let $T$ be $T_\En = U\perp U(2)\perp E_8(2)$ or $T_\Co = B(2)$ with $B = U\perp U\perp \I_{0,7}$, and let $v$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vector: the @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} (@def:based-module) vector of a @{term:def:hyperbolic-plane/hyperbolic} summand in either case.
Then the cusp @{term:def:lattice/lattice} $v^{\perp T}/\generators{v}$ is

1. for $T_\En$, $U(2)\oplus E_8(2)$: @{term:def:rank-of-free-module/rank} $10$, determinant $-2^{10}$, @{term:def:signature} $(1,9)$, @{term:def:even-lattice/even} $2$-elementary with invariants $(r,a,\delta) = (10,10,0)$;
2. for $T_\Co$, $U(2)\oplus\generators{-2}^{7} = \I_{1,8}(2)$: @{term:def:rank-of-free-module/rank} $9$, determinant $2^{9}$, @{term:def:signature} $(1,8)$, @{term:def:even-lattice/even} $2$-elementary with invariants $(r,a,\delta) = (9,9,1)$.
:::

::: {.proof proves="prop:zero-cusp-lattices"}

In both cases $v$ spans a @{term:def:hyperbolic-plane/hyperbolic} summand and is @{term:def:orthogonal-complement/orthogonal} to the rest, so $v^{\perp T} = \generators{v}\perp (\text{the remaining summand})$ and the quotient by $\generators{v}$ drops the @{term:def:definiteness/hyperbolic} direction: for $T_\En = U\perp U(2)\perp E_8(2)$ this leaves $U(2)\oplus E_8(2)$, and for $T_\Co = U(2)\oplus U(2)\oplus\I_{0,7}(2)$ from the splitting of @prop:tco-split-maximal it leaves $U(2)\oplus\I_{0,7}(2) = U(2)\oplus\generators{-2}^{7}$, which is $\I_{1,8}(2)$ because $U\oplus\generators{-1}^{7}$ is the @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(1,8)$.

Both @{term:def:lattice/lattices} are @{term:def:form-twist/twists} $M(2)$ of a @{term:def:unimodular/unimodular-lattice} $M$: $U(2)\oplus E_8(2) = (U\oplus E_8)(2)$ with $M = U\oplus E_8$ @{term:def:even-lattice/even} of @{term:def:rank-of-free-module/rank} $10$, and $\I_{1,8}(2)$ with $M = \I_{1,8}$ @{term:def:odd-lattice/odd} of @{term:def:rank-of-free-module/rank} $9$.
Twisting @{term:def:group-orbit/preserves} the @{term:def:signature}, so the @{term:def:signature/signatures} are $(1,9)$ and $(1,8)$, and $\det M(2) = 2^{\rank M}\det M$ gives $2^{10}\cdot(-1) = -2^{10}$ and $2^{9}\cdot 1 = 2^9$.
By @prop:twisted-unimodular-discriminant, $A_{M(2)}\cong(\ZZ/2\ZZ)^{\rank M}$, so both are $2$-elementary with $a = r$, that is $a = 10$ and $a = 9$, and the quadratic value module is $\ZZ/2\ZZ$ for $M$ @{term:def:even-lattice/even} and $\tfrac12\ZZ/2\ZZ$ for $M$ @{term:def:odd-lattice/odd}.
So $q$ is integral on $A_{(U\oplus E_8)(2)}$, giving $\delta = 0$, and takes the non-integral value $\tfrac12$ on the class of $\tfrac12 u$ for a unit vector $u$ of $\I_{1,8}$, giving $\delta = 1$.
:::

::: {.theorem #thm:zero-cusp-chambers title="The chambers of the two $0$-cusp lattices"}

Let $K_\Co = \I_{1,8}(2)$ and $K_\En = U(2)\oplus E_8(2)$ be the cusp @{term:def:lattice/lattices} of @prop:zero-cusp-lattices, halves $K'_\Co = \I_{1,8}$ and $K'_\En = U\oplus E_8$, and let $K(2)$ denote $K$ with the form doubled.
Then

1. $\Orth(K(2)) = \Orth(K)$, and the @{term:def:reflection-in-a-vector/reflection} $s_r$ of @def:spinor-norm is unchanged when the form is scaled, so the Coxeter chamber (@cons:chamber-cone) of $K(2)$ is the chamber of $K$ with every root @{term:not:lattice-basic-invariants} doubled;

2. the chamber of $K_\En = \eta_1^{\perp}/\eta_1$ has ten @{term:not:coxeter-polytope-faces/walls}, with @{term:def:coxeter-vinberg-diagram} $T_{2,3,7}$, all of whose @{term:def:coxeter-diagram-edge/edges} have label $3$, one ideal vertex, and its ten @{term:not:coxeter-polytope-faces/walls} are the roots
$$
-\eps_3,\ \dots,\ -\eps_{10},\qquad \eps_1-\eps_2,\qquad \eps_2+2\eps_3+3\eps_4+4\eps_5+6\eps_6+5\eps_7+4\eps_8+3\eps_9+2\eps_{10}
$$
in the @{term:def:based-module} $\eps_1,\dots,\eps_{10}$ of @sec-sterk-root-counts-and-computed-chambers, the coefficients $(2,3,4,6,5,4,3,2)$ being the marks of the highest root of $E_8$;

3. the chamber of $K_\Co$ has nine @{term:not:coxeter-polytope-faces/walls}: in the negative-square convention a chain of eight nodes of @{term:not:lattice-basic-invariants/norms} $(-2,\dots,-2,-1)$ with seven label-$3$ @{term:def:coxeter-diagram-edge/edges} and one label-$4$ @{term:def:coxeter-diagram-edge/edge} at the end, and a ninth node of @{term:not:lattice-basic-invariants} $-2$ joined to the third node of the chain by a label-$3$ @{term:def:coxeter-diagram-edge/edge} --- the chain with a leaf at node $3$, which is the row $5\leq n\leq 9$ of [@Vin72, Table 5, article p. 31] at $n = 8$, and the Gram field is $\QQ[\sqrt2]$;

4. the chamber of the second Enriques $0$-cusp @{term:def:lattice/lattice} $U\oplus E_8(2) = \eta_2^{\perp}/\eta_2$ has ten @{term:not:coxeter-polytope-faces/walls}: the list of item 2 with the coefficient of $\eps_2$ in the last root equal to $2$. Nine of them have @{term:not:lattice-basic-invariants} $-4$ and $\eps_1-\eps_2$ has @{term:not:lattice-basic-invariants} $-2$ and meets the last root with label $4$; the chamber has two ideal vertices and Gram field $\QQ[\sqrt2]$, and, like the chamber of item 2, it has the $f$-vector $(10,45,120,210,252,210,120,45,10,1)$ of a $9$-simplex and finite @{term:def:covolume}, so both Enriques $0$-cusp @{term:def:lattice/lattices} are @{term:def:reflective-lattice/reflective}.

:::

::: {.proof proves="thm:zero-cusp-chambers"}

*The scaling lemma.* The form of $K(2)$ is $2b_K$, so an endomorphism $g$ satisfies $2b_K(gx,gy) = 2b_K(x,y)$ for all $x,y$ exactly when it is an isometry of $K$: $\Orth(K(2)) = \Orth(K)$ as subgroups of $\GL(K)$. The @{term:def:reflection-in-a-vector/reflection} $s_r(x) = x - 2\frac{b(x,r)}{b(r,r)}r$ is unchanged when the form is multiplied by a nonzero scalar, so the @{term:def:reflection-in-a-vector/reflection} in $r$ is the same map for $K$ and for $K(2)$, and the @{term:not:coxeter-polytope-faces} it defines has @{term:not:lattice-basic-invariants} $r^2$ in $K$ and $2r^2$ in $K(2)$. Hence the chambers correspond @{term:not:coxeter-polytope-faces} by @{term:not:coxeter-polytope-faces}, with the @{term:not:lattice-basic-invariants/norms} doubled.

*The Enriques chambers.* The @{term:not:coxeter-polytope-faces/walls}, their @{term:not:lattice-basic-invariants/norms} and the @{term:def:coxeter-vinberg-diagram/coxeter--vinberg-diagrams} of items 2 and 4 are the simple roots of the two rank-$10$ quotient @{term:def:lattice/lattices} in @sec-sterk-root-counts-and-computed-chambers; the ideal vertices, Gram fields and $f$-vectors are those of the $(10,10,0)_1$ and $(10,8,0)_1$ rows of @sec-coxiter-results-for-cusp-lattices.

*The Coble chamber.* By item 1 it suffices to treat $K'_\Co = \I_{1,8}$, with @{term:def:based-module} $v_0,\dots,v_8$ of squares $(1,-1,\dots,-1)$.
Put $e_i = -v_i+v_{i+1}$ for $1\leq i\leq 7$, $e_8 = -v_8$ and $w = v_0+v_1+v_2+v_3$.
Then $e_i^2 = -2$ for $i\leq 7$, $e_8^2 = -1$ and $w^2 = 1-3 = -2$, so each @{term:def:reflection-in-a-vector/reflection} $x\mapsto x - 2\frac{(x,r)}{(r,r)}r$ is integral and these nine vectors are roots.
The pairings are $(e_i,e_{i+1}) = -(v_{i+1},v_{i+1}) = 1$ for $1\leq i\leq 7$, $(e_i,e_j) = 0$ for $\abs{i-j}\geq2$, $(w,e_3) = -(w,v_3)+(w,v_4) = 1$, and $(w,e_i) = 0$ for $i\neq3$, since $(w,v_0) = 1$, $(w,v_j) = -1$ for $1\leq j\leq3$ and $(w,v_j) = 0$ for $j\geq4$.
So the angle between $e_i$ and $e_{i+1}$ has cosine $\tfrac12$ for $i\leq6$ and $\tfrac1{\sqrt2}$ for $i = 7$, and the angle between $w$ and $e_3$ has cosine $\tfrac12$: the Gram matrix of these nine roots is the diagram of item 3, with Gram field $\QQ[\sqrt2]$.
Up to the sign of the form, $e_1,\dots,e_8$ are the initial vectors of Vinberg's algorithm for $\I_{1,8}$ and $w$ is the single further vector listed for $n = 8$ in [@Vin72, Table 4]; by [@Vin72, Table 5] and the finite-volume argument following it, the @{term:def:reflection-in-a-vector/reflections} in these nine roots generate the @{term:def:reflection-in-a-vector/reflection} subgroup of $\Orth(\I_{1,8})$ and the nine @{term:not:coxeter-polytope-faces/walls} bound its fundamental chamber.
:::
