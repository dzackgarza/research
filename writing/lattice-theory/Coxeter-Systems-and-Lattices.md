# Coxeter systems and lattices {#sec-coxeter-systems}

Let $(W,S)$ be a @{term:def:coxeter-group/coxeter-system} with $S$ finite, presented by the orders $m(s,t)$ of the products $st$, and let $V$ be the real vector space with @{term:def:based-module} $\{\alpha_s\}_{s\in S}$.

## The canonical form {#sec-coxeter-form}

::: {.definition #def:coxeter-form title="The form of a Coxeter system" defines="canonical form; g|$G$; Coxeter graph; sigma-s|$\sigma_s$"}

The @{term:def:coxeter-form} of $(W,S)$ is the @{term:def:form-axioms/symmetric} bilinear form on $V$ with
$$
b(\alpha_s,\alpha_t)=2\cos\!\qty{\frac{\pi}{m(s,t)}},
$$
read as $-2$ when $s=t$ and as $2$ when $m(s,t)=\infty$.
Its Gram matrix in the @{term:def:based-module} $\{\alpha_s\}$ is $G$ with $G_{st}=2\cos(\pi/m(s,t))$, so the diagonal entries are $-2$ and the off-diagonal entries are nonnegative.

The [source]{.other-sense} [@Hum90, §5.3] uses $B(\alpha_s,\alpha_t)=-\cos(\pi/m(s,t))$, so $B(\alpha_s,\alpha_s)=1$ and $b=-2B$.
Every definiteness statement quoted from that [source]{.other-sense} is therefore read here with the sign reversed, in the convention of @def:definiteness.

The data are those of a @{term:def:coxeter-form/coxeter-graph}: a finite @{term:def:free-category/undirected-graph} on $S$ whose @{term:def:coxeter-diagram-edge/edges} are labelled by integers at least $3$ or by $\infty$, with $m(s,t)=2$ for distinct vertices joined by no @{term:def:coxeter-diagram-edge/edge} and $m(s,s)=1$ [@Hum90, §2.3].

For each $s$ the @{term:def:reflection-in-a-vector/reflection}
$$
\sigma_s(\lambda)=\lambda-\frac{2\,b(\alpha_s,\lambda)}{b(\alpha_s,\alpha_s)}\,\alpha_s
$$
has order $2$, fixes the hyperplane $b$-orthogonal to $\alpha_s$, sends $\alpha_s$ to $-\alpha_s$, and @{term:def:group-orbit/preserves} $b$; the assignment $s\mapsto\sigma_s$ extends to a homomorphism $W\to O(V,b)$ [@Hum90, §5.3].
:::

::: {.proposition #prop:canonical-form-cartan-matrix title="The canonical form and the Cartan matrix"}

The @{term:def:coxeter-form} of @def:coxeter-form has $b(\alpha_s,\alpha_s)=-2$ for every $s$, so in the notation of @def:cartan-matrix every $d_j$ equals $-1$ and
$$
A=-G
$$
unconditionally, with $A$ @{term:def:form-axioms/symmetric}.
:::

::: {.proof proves="prop:canonical-form-cartan-matrix"}

By @def:cartan-matrix, $A_{ij}=2b(\alpha_i,\alpha_j)/b(\alpha_j,\alpha_j)$, and the normalizing factor is $b(\alpha_j,\alpha_j)=-2$ for every $j$, whatever the off-diagonal entries are.
So $A_{ij}=-b(\alpha_i,\alpha_j)=-G_{ij}$, which is the displayed identity, and $A$ is @{term:def:form-axioms/symmetric} because $b$ is.
:::

::: {.theorem #thm:coxeter-signature-type title="Signature type of a connected diagram"}

Let $(W,S)$ be @{term:def:coxeter-diagram/irreducible}, so that its @{term:def:coxeter-diagram/coxeter-graph} is connected, and write $n=|S|$.

$W$ is finite if and only if $b$ is @{term:def:definiteness/negative-definite}, and in that case $W$ is a finite @{term:def:reflection-group} (see [@Hum90, §6.4]).
Such a system is @{term:def:coxeter-system-type/spherical} (@{term:def:coxeter-system-type/elliptic}), in the sense of @def:coxeter-system-type.

If $b$ is negative semidefinite and @{term:def:definiteness}, its @{term:def:two-witnesses} has @{term:def:rank-of-free-module/rank} exactly $1$ [@Hum90, §2.6], so the @{term:def:signature} is $(0,n-1,1)$ and $b$ is [parabolic]{.other-sense} in the sense of @def:definiteness.
Such a system is @{term:def:euclidean-structure/euclidean-2} (@{term:def:elliptic-subdiagram/parabolic}), in the sense of @def:euclidean-coxeter-system.

Otherwise $b$ takes both signs.
For $n=3$ the remaining possibility is @{term:def:signature} $(1,2,0)$ [@Hum90, §6.7].
:::

::: {.proof proves="thm:coxeter-signature-type"}

The finiteness criterion is [@Hum90, §6.4], with the sign reversed since $b=-2B$. For the semidefinite assertion, write $G=-2I+A$, with $A$ @{term:def:form-axioms/symmetric}, entrywise nonnegative and zero on the diagonal. The connected @{term:def:coxeter-form/coxeter-graph} makes $A$ @{term:def:coxeter-diagram/irreducible}. If $G$ is negative semidefinite and @{term:def:definiteness}, the largest eigenvalue of $A$ is $2$; its eigenspace is one-dimensional by the Perron--Frobenius theorem, so $G$ has @{term:def:signature} $(0,n-1,1)$. If $G$ is not negative semidefinite, it has a positive eigenvalue and a negative eigenvalue, the latter since each diagonal entry is negative. For $n=3$, whenever some $m(s,t)$ is finite, the corresponding principal two-by-two matrix is @{term:def:definiteness/negative-definite}, so $G$ has at least two negative eigenvalues. Together with its positive eigenvalue this gives @{term:def:signature} $(1,2,0)$. If every off-diagonal @{term:def:exponent-of-abelian-group/exponent} is infinite, $G=2J-4I$ with $J$ the all-ones matrix, and its eigenvalues are $2,-4,-4$.
:::

::: {.theorem #thm:parabolic-radical title="The radical of a parabolic system"}

Let $(W,S)$ be @{term:def:coxeter-diagram/irreducible} and @{term:def:euclidean-coxeter-system/parabolic} and let $n=|S|$.
Then $\radic(V)$ is spanned by a vector
$$
\delta=\sum_{s\in S}c_s\alpha_s
\qquad\text{with every }c_s>0,
$$
the quotient $V/\radic(V)$ is a @{term:def:definiteness/negative-definite} space of dimension $n-1$, and $W$ fixes $\delta$ [@Hum90, §§2.6, 6.5].
The action of $W$ on the affine hyperplane $\{f\in V^{*}\mid f(\delta)=1\}$ is @{term:def:permutation-representation/faithful} and realizes $W$ as a @{term:def:group/group} generated by affine [reflections]{.other-sense} of a @{term:def:euclidean-structure/euclidean-space} of dimension $n-1$ [@Hum90, §6.5].
:::

::: {.proof proves="thm:parabolic-radical"}

This is [@Hum90, §2.6] for the @{term:def:two-witnesses} and [@Hum90, §6.5] for the affine realization.

Since $b$ is negative semidefinite with @{term:def:two-witnesses} of @{term:def:rank-of-free-module/rank} $1$, the quotient $V/\radic(V)$ carries a well-defined form, which is @{term:def:polarization/nondegenerate} and still negative semidefinite, hence @{term:def:definiteness/negative-definite}, of dimension $n-1$.
Every simple @{term:def:reflection-in-a-vector/reflection} $\sigma_s$ fixes every $x\in\radic(V)$ because $b(x,\alpha_s)=0$ in the @{term:def:reflection-in-a-vector/reflection} formula of @def:coxeter-form. Since the simple @{term:def:reflection-in-a-vector/reflections} generate the action of $W$, the entire @{term:def:two-witnesses} is fixed pointwise.
:::

::: {.definition #def:hyperbolic-coxeter title="Hyperbolic Coxeter systems" defines="$C$; Lorentzian; hyperbolic Coxeter system; compact hyperbolic; hyperbolic-coxeter-systems|hyperbolic Coxeter systems; hyperbolic"}

Let $(W,S)$ be @{term:def:coxeter-diagram/irreducible} with $b$ @{term:def:polarization/nondegenerate}, and set
$$
C=\{\lambda\in V\mid b(\lambda,\alpha_s)<0\ \text{for all}\ s\in S\}.
$$

- The @{term:def:signature} condition. The form $b$ is @{term:def:hyperbolic-coxeter/hyperbolic}, equivalently of @{term:def:definiteness/lorentzian-signature}, when its @{term:def:signature} is $(1,n-1,0)$; this is @def:definiteness, and it is the condition under which a @{term:def:lattice/lattice} is called @{term:def:hyperbolic-coxeter/hyperbolic}.
  The term @{term:def:hyperbolic-coxeter/lorentzian} for a form with exactly one positive square is the usage of [@CS10, Ch. 27].

- The condition of [@Hum90, §6.8]. The system $(W,S)$ is a @{term:def:hyperbolic-coxeter/hyperbolic-coxeter-system} when $b$ has @{term:def:signature} $(1,n-1,0)$ and, in addition, $b(\lambda,\lambda)>0$ for every $\lambda\in C$.
  Equivalently: $b$ is @{term:def:polarization/nondegenerate} and not @{term:def:definiteness/negative-definite}, and for each $s\in S$ the @{term:def:coxeter-diagram/coxeter-graph} obtained by deleting $s$ has negative semidefinite form.

The system is @{term:def:hyperbolic-coxeter/compact-hyperbolic} when $b$ is @{term:def:polarization/nondegenerate} and not @{term:def:definiteness/negative-definite} and for each $s$ the graph obtained by deleting $s$ has @{term:def:definiteness/negative-definite} form; these are the systems classified by Lannér [@Hum90, §6.8].

A @{term:def:hyperbolic-coxeter/hyperbolic-coxeter-system} satisfies the @{term:def:signature} condition, by the first clause of its definition.
The condition on $C$ is a further restriction, and the two classes differ: @{term:def:hyperbolic-coxeter/hyperbolic-coxeter-systems} occur only in @{term:def:coxeter-group/ranks} $3$ to $10$, and only finitely many in each of the @{term:def:rank-of-free-module/ranks} $4$ to $10$ [@Hum90, §6.9], whereas the @{term:def:signature} condition is satisfiable at every @{term:def:rank-of-free-module/rank} $n\geq2$, by the @{term:def:orthogonal-sum} of the @{term:def:hyperbolic-plane} $U$ of @def:hyperbolic-plane with $n-2$ copies of $\langle-1\rangle$.
:::

::: {.proposition #prop:hyperbolic-covolume title="Covolume"}

Assume that $(W,S)$ is @{term:def:coxeter-diagram/irreducible} and $b$ is @{term:def:polarization/nondegenerate}. Give the homogeneous space $O(V,b)/W$ the measure induced by the Haar measure of the @{term:def:real-lie-group} $O(V,b)$.
That measure is finite exactly when $b$ is @{term:def:definiteness/negative-definite}, in which case $W$ is finite, or when $(W,S)$ is a @{term:def:hyperbolic-coxeter/hyperbolic-coxeter-system} in the sense of @def:hyperbolic-coxeter, the condition on the @{term:def:closed-cone/cone} $C$ included [@Hum90, §6.8].

When $b$ has @{term:def:signature} $(1,n-1,0)$, one component of $\{\lambda\in V\mid b(\lambda,\lambda)=2\}$ is a model of @{term:def:hyperbolic-coxeter/hyperbolic} space of dimension $n-1$ [@Hum90, §6.8].
:::

::: {.proof proves="prop:hyperbolic-covolume"}

The finiteness criterion is [@Hum90, §6.8]: the @{term:def:covolume} is finite exactly for the finite and the @{term:def:hyperbolic-coxeter/hyperbolic} systems, with the @{term:def:closed-cone/cone} condition of @def:hyperbolic-coxeter included, and not for the merely @{term:def:hyperbolic-coxeter/lorentzian} ones.

Choose coordinates in which $b(x,x)=x_0^2-x_1^2-\cdots-x_{n-1}^2$. A component $H$ of $\{x:b(x,x)=1\}$ is the hyperboloid model of @def:hyperbolic-model. At $x\in H$, differentiating the defining equation gives $T_xH=x^\perp$, on which $b$ is @{term:def:definiteness/negative-definite}; its Riemannian metric is $-b|_{T_xH}$. The map $x\mapsto\sqrt2x$ carries $H$ to a component of $\{b(x,x)=2\}$. It is an isometry when the latter has tangent metric $-\tfrac12b$. Both components have dimension $n-1$.
:::

## Coxeter systems in a lattice {#sec-coxeter-in-lattice}

::: {.definition #def:coxeter-system-in-lattice title="The category $\mathbf{Cox}_R$" defines="Coxeter system in a lattice; cox-r|$\mathbf{Cox}_R$"}

Let $R$ be a subring of $\mathbb R$ containing the entries $2\cos(\pi/m(s,t))$ of the Gram matrix of @def:coxeter-form, so that the @{term:def:coxeter-form} takes values in $R$.

A @{term:def:coxeter-system-in-lattice} (@def:coxeter-group) over $R$ is a triple $(\Phi,L,\iota)$ consisting of

- a finite set $\Phi=\{\alpha_s\}_{s\in S}$ of simple roots spanning a @{term:def:lattice/lattice} $\langle\Phi\rangle$ over $R$ with the form of @def:coxeter-form,

- a @{term:def:lattice/lattice} $L$ over $R$, and

- a @{term:def:primitive-embedding} $\iota\colon\langle\Phi\rangle\hookrightarrow L$ in the sense of @def:primitive-embedding.

A @{term:def:cells/morphism} $(\Phi_1,L_1,\iota_1)\to(\Phi_2,L_2,\iota_2)$ is a pair $(u,g)$ consisting of a @{term:def:cells/morphism} $u\colon\langle\Phi_1\rangle\to\langle\Phi_2\rangle$ of $\mathbf{Lat}_R$ sending $\Phi_1$ into $\Phi_2$ and a @{term:def:cells/morphism} $g\colon L_1\to L_2$ of $\mathbf{Lat}_R$, such that the square

\begin{tikzcd}
\langle\Phi_1\rangle \arrow[r,"u"] \arrow[d,hook,"\iota_1"'] &
\langle\Phi_2\rangle \arrow[d,hook,"\iota_2"] \\
L_1 \arrow[r,"g"'] & L_2
\end{tikzcd}

@{term:def:commutative-diagram/commutes}.
Composition is componentwise, so these triples and pairs form a category $\mathbf{Cox}_R$, and the two projections
$$
(\Phi,L,\iota)\longmapsto\langle\Phi\rangle,
\qquad
(\Phi,L,\iota)\longmapsto L
$$
are functors to $\mathbf{Lat}_R$.
:::

::: {.proposition #prop:coxeter-embedding-index title="The index of the root embedding"}

Let $\iota\colon\langle\Phi\rangle\to L$ be a @{term:def:cells/morphism} of $\mathbf{Lat}_R$ whose underlying module map is @{term:def:injective-map/injective}, with $R=\mathbb Z$ and with the two @{term:def:lattice/lattices} of equal @{term:def:rank-of-free-module/rank}.
Its @{term:def:index} $[L:\iota(\langle\Phi\rangle)]$ of @def:index satisfies
$$
\det\qty{b_{\langle\Phi\rangle}}=[L:\iota(\langle\Phi\rangle)]^{2}\det(b_L)
$$
by @prop:embedding-index, and equals $1$ exactly when $\iota$ is an isometry. If $\iota$ is @{term:def:saturation/primitive}, its @{term:def:index} is $1$.
:::

::: {.proof proves="prop:coxeter-embedding-index"}

The determinant formula and the criterion are @prop:embedding-index applied to $f=\iota$, with its injectivity and equal-rank hypotheses.

For @{term:def:saturation/primitive} $\iota$, let $Q\definedas L/\iota(\langle\Phi\rangle)$.
Primitivity of $\iota$ in the sense of @def:primitive-embedding is exactly that $Q$ is @{term:def:torsion-free-module/torsion-free}, and equal @{term:def:rank-of-free-module/ranks} give $\rank Q=\rank L-\rank\langle\Phi\rangle=0$, the @{term:def:rank-of-free-module/ranks} being additive in a @{term:def:exact-complex/short-exact-sequence} of @{term:def:cyclic-module/finitely-generated-modules} over the [domain]{.other-sense} $\ZZ$.
A @{term:def:group/finitely-generated} @{term:def:torsion-free-module} of @{term:def:rank-of-free-module/rank} $0$ is $0$, hence $Q=0$ and $\iota$ is surjective, so it is an isometry by the criterion above.
:::
