# Derivations, differentials and connections {#sec-calculus-differentials}

## The setting {#sec-calculus-setting}

::: {.convention #conv:calculus-setting title="The scheme $X$, its tangent sheaf and its differentials" defines="relative tangent sheaf; t-x-k|$\mathcal T_{X/k}$; sheaf of relative differentials; omega-x-k|$\Omega_{X/k}$"}
Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme} over $k$ with structure @{term:def:cells/morphism} $\pi\colon X\to\operatorname{Spec}k$. Typically we take $k=\mathbb C$. Let $E\in\mathsf{QCoh}(X)$ be a quasicoherent sheaf of $\mathcal O_X$-modules on $X$, e.g. the sheaf of sections of a vector bundle $E\to X$. Similarly, $\mathcal T_X:=\mathcal T_{X/k}$ denotes the @{term:conv:calculus-setting}, and
$$
\Omega_X:=\Omega_{X/k}:=\mathcal T_{X/k}^\vee:=\operatorname{Hom}_{\mathcal O_X}(\mathcal T_{X/k},\mathcal O_X)
$$
the @{term:conv:calculus-setting/sheaf-of-relative-differentials}. For an $\mathcal O_X$-module $F$, we let $F_x$ denote its @{term:def:stalk/stalk} at $x$, and $F(x):=F\otimes_{\mathcal O_{X,x}}\kappa(x)$ its @{term:def:finite-locally-free-module/fiber} over $x$, where $\kappa(x):=\mathcal O_{X,x}/\mathfrak m_x$ is the residue field at $x$.

Between sheaves, $\operatorname{Hom}$ and $\operatorname{End}$ denote the sheaves of homomorphisms and endomorphisms, and $F^\vee:=\operatorname{Hom}_{\mathcal O_X}(F,\mathcal O_X)$. A formula in sections $f\in\mathcal O_X$, $s\in E$, $v\in\mathcal T_{X/k}$ is a formula for sections over a common open subset of $X$.
:::

::: {.convention #conv:calculus-manifold-as-scheme title="Schemes and their local models" defines="smooth manifold regarded as a scheme"}
A @{term:def:scheme-as-lrs/scheme} of this part is a locally ringed space $X$ that admits an atlas $\coprod_{i\in I}L_i\to X$ by local models $L_i$, with open immersions as the @{term:def:grothendieck-topology-generalization/admissible-morphisms}. The local models $(\operatorname{Spec}A,\mathcal O_{\operatorname{Spec}A})$, for $A$ a @{term:def:operation-axioms/commutative} ring, give the @{term:def:scheme-as-lrs/schemes} of algebraic geometry (@def:scheme-as-lrs). The local models $(\mathbb R^n,C^\infty_{\mathbb R^n})$, with Hausdorffness and second countability imposed on $X$, give the @{term:def:smooth-manifold/smooth-manifolds}.

A @{term:conv:calculus-manifold-as-scheme} is the locally ringed space $(X,\mathcal O_X):=(X,C^\infty_X)$ over $k=\mathbb R$: it is a @{term:def:scheme-as-lrs/scheme} in this sense, with the second class of local models. The map $\pi\colon X\to\operatorname{Spec}\mathbb R$ is the @{term:def:cells/morphism} of locally ringed spaces that corresponds to the $\mathbb R$-algebra structure of $\mathcal O_X(X)$ [@stacks-01I1].

Here $\mathcal O_X(U)=C^\infty(U,\mathbb R)$. We use the sheaves
$$
\mathcal T_{X/\mathbb R}=\operatorname{Der}_{\pi^{-1}\mathcal O_{\mathbb R}}(\mathcal O_X,\mathcal O_X),\qquad
\Omega_{X/\mathbb R}=\mathcal T_{X/\mathbb R}^\vee,
$$
with $df(v)=v(f)$ [@Ram04, Chapter 2, Proposition 1.3 and Definition 1.4].
:::

## Derivations and differentials {#sec-calculus-derivations}

::: {.definition #def:calculus-derivation title="Derivations" defines="derivation; derivations"}
Let $\pi\colon X\to\operatorname{Spec}k$ be a $k$-scheme and let $E$ be an $\mathcal O_X$-module. A @{term:def:calculus-derivation} into $E$ is a @{term:def:cells/morphism} of $\pi^{-1}\mathcal O_k$-modules $D\colon\mathcal O_X\to E$ which

- is additive,
- annihilates the @{term:def:codomain-of-a-map/image} of the @{term:def:base-scheme/structure-map} $\pi^{-1}\mathcal O_k\to\mathcal O_X$, and
- satisfies the Leibniz rule
$$
D(f\cdot g)=f\cdot D(g)+D(f)\cdot g
$$
for all sections $f,g\in\mathcal O_X$.

We write $\operatorname{Der}_{\pi^{-1}\mathcal O_k}(\mathcal O_X,F)\subseteq\operatorname{Hom}_{\pi^{-1}\mathcal O_k}(\mathcal O_X,F)$ for the sheaf of @{term:def:calculus-derivation/derivations} into $F$ [@stacks-08RL, Definition 17.28.10].
:::

::: {.proposition #prop:calculus-universal-differentials title="The differentials represent derivations"}
Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme} over $k$ (@conv:calculus-setting), or a @{term:conv:calculus-manifold-as-scheme} over $\mathbb R$ (@conv:calculus-manifold-as-scheme).

1. $\mathcal T_{X/k}=\operatorname{Der}_{\pi^{-1}\mathcal O_k}(\mathcal O_X,\mathcal O_X)$, and $\mathcal T_{X/k}$ and $\Omega_{X/k}$ are @{term:def:finite-locally-free-module/finite-locally-free}.
2. The map $d\colon\mathcal O_X\to\Omega_{X/k}$ with $df(v):=v(f)$ is a @{term:def:calculus-derivation}, and each section of $\Omega_{X/k}$ is locally a finite sum $\sum_if_i\,dg_i$.
3. When $X$ is a smooth @{term:def:scheme-as-lrs/scheme}, the functor $F\mapsto\operatorname{Der}_{\pi^{-1}\mathcal O_k}(\mathcal O_X,F)$ is @{term:def:representable-morphism/representable} by the $\mathcal O_X$-module $\Omega_{X/k}$, and thus
$$
\operatorname{Der}_{\pi^{-1}\mathcal O_k}(\mathcal O_X,F)\cong\operatorname{Hom}_{\mathcal O_X}(\Omega_{X/k},F),\qquad\varphi\circ d\longleftrightarrow\varphi.
$$
When $X$ is a @{term:def:smooth-manifold/smooth-manifold}, the same map is an @{term:def:isomorphism-of-objects/isomorphism} for each @{term:def:finite-locally-free-module/finite-locally-free} $\mathcal O_X$-module $F$.
:::

::: {.proof proves="prop:calculus-universal-differentials"}
Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme}. Let $\Omega'$ be the module of differentials of $\mathcal O_X$ over $\pi^{-1}\mathcal O_k$, with its universal @{term:def:calculus-derivation} $d'$ [@stacks-08RL, Definition 17.28.10]. By its definition, $\varphi\mapsto\varphi\circ d'$ is a bijection from $\operatorname{Hom}_{\mathcal O_X}(\Omega',F)$ to the @{term:def:calculus-derivation/derivations} into $F$, for each $\mathcal O_X$-module $F$ [@stacks-08RL, Lemma 17.28.2]. The @{term:conv:calculus-setting} is $\operatorname{Hom}_{\mathcal O_X}(\Omega',\mathcal O_X)$, so the case $F=\mathcal O_X$ is the first statement of (1). The module $\Omega'$ is @{term:def:finite-locally-free-module/finite-locally-free} (see [@stacks-02G1, Lemma 29.35.12]). Hence $\mathcal T_{X/k}$ is @{term:def:finite-locally-free-module/finite-locally-free}, and the @{term:def:dualizable-object/evaluation-map} $\Omega'\to\mathcal T_{X/k}^\vee=\Omega_{X/k}$ is an @{term:def:isomorphism-of-objects/isomorphism}. It sends $d'f$ to $v\mapsto v(d'f)$, and the @{term:def:calculus-derivation} that corresponds to $v$ is $v\circ d'$, so it sends $d'f$ to $df$. Thus $(\Omega_{X/k},d)\cong(\Omega',d')$, which gives (3) and the first statement of (2). Let $G\subseteq\Omega'$ be the submodule that the sections $d'g$ generate, and let $q\colon\Omega'\to\Omega'/G$ be the quotient map. Then $q\circ d'=0=0\circ d'$, so $q=0$ by uniqueness, and $G=\Omega'$.

Let $X$ be a @{term:def:smooth-manifold/smooth-manifold}. The first statement of (1) is the definition in @conv:calculus-manifold-as-scheme. On a chart $U$ with coordinates $x_1,\ldots,x_n$, each @{term:def:calculus-derivation} of $\mathcal O_U$ is $\sum_i\varphi_i\,\partial/\partial x_i$ for unique functions $\varphi_i$ [@Ram04, Chapter 2, Proposition 1.3]. So $\mathcal T_{X/\mathbb R}|_U$ is @{term:def:free-group-action/free} on the $\partial/\partial x_i$, and $\Omega_{X/\mathbb R}|_U$ is @{term:def:free-module/free} on the @{term:def:dualizable-object/dual} @{term:def:based-module}. The map $d$ is additive and is zero on constants, and $d(fg)(v)=v(fg)=f\,v(g)+g\,v(f)$. Since $dx_i(\partial/\partial x_j)=\delta_{ij}$, the $dx_i$ are the @{term:def:dualizable-object/dual} @{term:def:based-module}, which gives (2). For (3), both sides commute with finite direct sums, so let $F=\mathcal O_X$. The map $v\mapsto\operatorname{ev}_v$ from $\mathcal T_{X/\mathbb R}$ to $\operatorname{Hom}_{\mathcal O_X}(\Omega_{X/\mathbb R},\mathcal O_X)$ is an @{term:def:isomorphism-of-objects/isomorphism}, because $\mathcal T_{X/\mathbb R}$ is @{term:def:finite-locally-free-module/finite-locally-free}. Its inverse is $\varphi\mapsto\varphi\circ d$, because $(\operatorname{ev}_v\circ d)(f)=df(v)=v(f)$. $\square$
:::

::: {.definition #def:calculus-tangent title="Vector fields on schemes" defines="vector field; partial-v|$\partial_v$; vector fields; vector-field-v-of-x|vector field $v$ of $X$"}
A @{term:def:calculus-tangent/vector-field-v-of-x} (relative to $k$) is a section $v\in\mathcal T_{X/k}$. Note that by the universal property of $\Omega_{X/k}$ (@prop:calculus-universal-differentials), we can equivalently regard
$$
v\in\mathcal T_{X/k}:=\Omega_{X/k}^\vee:=\operatorname{Hom}_{\mathcal O_X}(\Omega_{X/k},\mathcal O_X)\cong\operatorname{Der}_{\pi^{-1}\mathcal O_k}(\mathcal O_X,\mathcal O_X),
$$
and we denote the associated @{term:def:calculus-derivation} by $\partial_v$. Explicitly, it is given by the formula

\begin{align*}
\partial_v\colon\mathcal O_X&\to\mathcal O_X\\
f&\mapsto\partial_v(f):=df(v),
\end{align*}

where here we regard $df\in\Omega_{X/k}=\mathcal T_{X/k}^\vee=\operatorname{Hom}_{\mathcal O_X}(\mathcal T_{X/k},\mathcal O_X)$.
:::

::: {.remark #rmk:calculus-directional-derivative title="Directional derivatives"}
On a @{term:def:smooth-manifold/smooth-manifold} $X$, the action of @{term:def:calculus-tangent/vector-fields} on smooth functions is defined by the @{term:def:calculus-derivation}

\begin{align*}
\partial_V\colon C^\infty(X,\mathbb R)&\to C^\infty(X,\mathbb R)\\
f&\mapsto\qty{p\mapsto(df(V))_p}.
\end{align*}

Here $df=\sum_{i=1}^n\frac{\partial f}{\partial x_i}\,dx_i$, and we have the pairing

\begin{align*}
df(V)
=\qty{\sum_{i=1}^n\frac{\partial f}{\partial x_i}\,dx_i}(V)
=\sum_{i=1}^n\frac{\partial f}{\partial x_i}\,dx_i(V)
=\sum_{i=1}^nV(x_i)\cdot\frac{\partial f}{\partial x_i},
\end{align*}

where the $x_i\in C^\infty(X,\mathbb R)$ are coordinate functions on $X$. Thus if we set $(v_1,\ldots,v_n):=(V(x_1)(p),\ldots,V(x_n)(p))$, we obtain

\begin{align*}
(df(V))_p=\sum_{i=1}^nV(x_i)(p)\cdot\frac{\partial f}{\partial x_i}(p)=\sum_{i=1}^nv_i\cdot\frac{\partial f}{\partial x_i}(p),
\end{align*}

i.e. we recover the directional derivative of $f$ in the direction of $V(p)\in\mathcal T_{X,p}$.
:::

::: {.question #qst:tangent-slice-first-order title="How does the categorical tangent construction recover an ordinary tangent vector?"}

Let $x\colon A\to k$ be a $k$-point of an affine @{term:def:scheme-as-lrs/scheme} over a field $k$. A tangent vector at $x$ lifts the point to the [dual]{.other-sense} numbers. On algebras the lift is $a\mapsto x(a)+\epsilon D(a)$ with $\epsilon^2=0$. Multiplication gives $D(ab)=x(a)D(b)+x(b)D(a)$. Thus $D$ is a $k$-derivation into $k$ with its $A$-action through $x$. The value of $df$ at $x$ is a covector. It evaluates to $D(f)$ on this tangent vector. On the affine line, $df=f'(z)\,dz$ and $D(f)=f'(x(z))D(z)$ [@stacks-0B28].

Where does this particular lift appear in the @{term:def:stabilization} of a slice? Regard $k$ and $A$ as discrete @{term:def:operation-axioms/commutative} ring spectra, and work in @{term:def:operation-axioms/commutative} $k$-algebras over $A$. A pointed object of this slice is an augmented $A$-algebra $A\to B\to A$ with composite the identity. Stabilizing these pointed objects gives $\operatorname{Mod}_A$. Its zeroth-space functor sends a module $M$ to the [split]{.other-sense} square-zero algebra $A\oplus M\to A$. The relative cotangent complex $L_{A/k}$ represents sections of this projection as $k$-algebra maps: their space is $\operatorname{Map}_{\operatorname{Mod}_A}(L_{A/k},M)$ [@Lur09b, §§1.4–1.5, Thm. 1.5.14 and Rmk. 1.5.16].

Set $M=k$ with action through $x$. The following square is a [pullback]{.other-sense} of $k$-algebras.

\begin{tikzcd}
A\oplus k \arrow[r,"{(a,m)\mapsto x(a)+\epsilon m}"] \arrow[d,swap,"\mathrm{pr}_A"] \arrow[dr,phantom,very near start,"\lrcorner"]
& k[\epsilon]/(\epsilon^2) \arrow[d,"\epsilon\mapsto0"] \\
A \arrow[r,swap,"x"] & k
\end{tikzcd}

A section over $A$ therefore gives exactly a lift of $x$. By extension and restriction of scalars its component is an element of
$$
\pi_0\operatorname{Map}_{\operatorname{Mod}_k}
   (k\otimes_A^{\mathbf L} L_{A/k},k).
$$
Both algebras in the section calculation are discrete, so these components are precisely the classical @{term:def:calculus-derivation/derivations} $D$ above.
:::

::: {.definition #def:calculus-de-rham title="Forms and the exterior derivative" defines="$\Omega^p_{X/k}$; exterior derivative"}
Set $\Omega^p_{X/k}:=\bigwedge^p_{\mathcal O_X}\Omega_{X/k}$ for $p\geq0$, with $\Omega^0_{X/k}=\mathcal O_X$ and $\Omega^1_{X/k}=\Omega_{X/k}$. Since $\mathcal T_{X/k}$ is @{term:def:finite-locally-free-module/finite-locally-free} (@prop:calculus-universal-differentials), $\Omega^p_{X/k}\cong\operatorname{Hom}_{\mathcal O_X}(\bigwedge^p\mathcal T_{X/k},\mathcal O_X)$; in @{term:def:graded-object/degree} two the identification is $(\alpha\wedge\beta)(v,w)=\alpha(v)\beta(w)-\alpha(w)\beta(v)$. The @{term:def:calculus-de-rham/exterior-derivative} $d\colon\Omega^p_{X/k}\to\Omega^{p+1}_{X/k}$ is the differential of the de Rham complex of $X$ over $k$ [@The25, Definition 17.30.1, Tag 0FKM] when $X$ is a smooth @{term:def:scheme-as-lrs/scheme}, and the @{term:def:calculus-de-rham/exterior-derivative} of smooth forms [@Ram04, Chapter 2, Definition 6.1] when $X$ is a @{term:def:smooth-manifold/smooth-manifold}. In both cases it is $\pi^{-1}\mathcal O_k$-linear, it is $d\colon\mathcal O_X\to\Omega_{X/k}$ in @{term:def:graded-object/degree} zero, and it satisfies $d\circ d=0$ and $d(\alpha\wedge\beta)=d\alpha\wedge\beta+(-1)^p\alpha\wedge d\beta$ for $\alpha\in\Omega^p_{X/k}$ [@Ram04, Chapter 2, Proposition 6.7].
:::

Thus on a @{term:conv:calculus-manifold-as-scheme} the @{term:def:calculus-de-rham/exterior-derivative} on smooth forms extends the differential of a function, with $df(v)=v(f)$ for each of the smooth @{term:def:calculus-tangent/vector-fields} $v$. The definitions below apply to this model with these sheaves.

::: {.definition #def:calculus-valued-forms title="$E$-valued $p$-forms" defines="$E$-valued $p$-forms; omega-p-x-k-e|$\Omega^p_{X/k}(E)$; sheaf-of-e-valued-p-forms|sheaf of $E$-valued $p$-forms"}
For an $\mathcal O_X$-module $E$, define the @{term:def:calculus-valued-forms/sheaf-of-e-valued-p-forms} (relative to $k$) as
$$
\Omega^p_{X/k}(E):=\Omega^p_{X/k}\otimes_{\mathcal O_X}E.
$$
By convention, we define
$$
\Omega^0_{X/k}(E):=\Omega^0_{X/k}\otimes_{\mathcal O_X}E:=\mathcal O_X\otimes_{\mathcal O_X}E\cong E.
$$
We also note that
$$
\Omega^1_{X/k}(E):=\Omega^1_{X/k}\otimes_{\mathcal O_X}E\cong\operatorname{Hom}_{\mathcal O_X}(\mathcal T_{X/k},E),
$$
and in general
$$
\Omega^p_{X/k}(E)\cong\textstyle\bigwedge^p\mathcal T_{X/k}^\vee\otimes_{\mathcal O_X}E\cong\operatorname{Hom}_{\mathcal O_X}(\bigwedge^p\mathcal T_{X/k},E).
$$
The @{term:def:isomorphism-of-objects/isomorphisms} send $\lambda\otimes s$ to $u\mapsto\lambda(u)s$; in a local @{term:def:based-module} of $\mathcal T_{X/k}$ they send @{term:def:dualizable-object/dual} @{term:def:based-module} tensors to coordinate maps.
:::

::: {.remark #rmk:calculus-duality title="Properties of duals"}
For @{term:def:finite-locally-free-module/finite-locally-free} $\mathcal O_X$-modules $L_1,L_2,L$, with tensor products and homomorphisms over $R:=\mathcal O_X$,

- $L_1^\vee\otimes_RL_2=\operatorname{Hom}_R(L_1,L_2)=\operatorname{Hom}_R(L_2^\vee,L_1^\vee)$, so $L^\vee\otimes_RL=L\otimes_RL^\vee=\operatorname{End}_R(L)$,
- $L_1\otimes_RL_2^\vee=\operatorname{Hom}_R(L_2,L_1)=\operatorname{Hom}_R(L_1^\vee,L_2^\vee)$,
- $L_1^\vee\otimes_RL_2^\vee=\operatorname{Hom}_R(L_1,L_2^\vee)=\operatorname{Hom}_R(L_2,L_1^\vee)=(L_1\otimes_RL_2)^\vee$.

The map $\lambda\otimes t\mapsto(s\mapsto\lambda(s)t)$ gives the first identification. In a local @{term:def:based-module} it sends @{term:def:dualizable-object/dual} @{term:def:based-module} tensors to matrix units.
:::

## Connections {#sec-calculus-connections}

::: {.definition #def:calculus-connection title="Connections on quasicoherent sheaves" defines="connection; connection-on-e|connection on $E$; connections; parallel transport"}
Let $X/k$ be a @{term:def:scheme-as-lrs/scheme} and let $E$ be an $\mathcal O_X$-module. Let $d\colon\Omega^p_{X/k}\to\Omega^{p+1}_{X/k}$ be the @{term:def:calculus-de-rham/exterior-derivative}, so in particular $d\colon\mathcal O_X\to\Omega_{X/k}$. A @{term:def:calculus-connection/connection-on-e} (relative to $k$) is a @{term:def:cells/morphism}
$$
\nabla\in\operatorname{Hom}_{\pi^{-1}\mathcal O_k}(\Omega^0_{X/k}(E),\Omega^1_{X/k}(E)),
$$
which explicitly is a map of sheaves
$$
\nabla\colon E\to\Omega_{X/k}\otimes_{\mathcal O_X}E
$$
which is $\pi^{-1}\mathcal O_k$-linear and satisfies the Leibniz rule
$$
\nabla(f.s)=(df\otimes s)+(f.\nabla(s))\qquad\forall f\in\mathcal O_X,\ s\in E.
$$
[@Kat70; @Ram04, Ch. 5, 1.4; @Huy05, Definition 4.2.1].

For a smooth vector bundle, the @{term:def:calculus-connection/parallel-transport} along a smooth @{term:def:path-connectedness} $\gamma$ sends $v$ to $s(1)$, where $s$ solves $\nabla_{\dot\gamma}s=0$ along $\gamma$ with $s(0)=v$. In a local frame this is a linear [ordinary]{.other-sense} differential equation.
:::

::: {.definition #def:calculus-covariant-derivative title="Covariant derivatives on schemes" defines="covariant derivative; nabla-v|$\nabla_v$; covariant-derivative-of-s-along-v|covariant derivative of $s$ along $v$; covariant derivatives"}
Letting $v\in\mathcal T_{X/k}$ be a @{term:def:calculus-tangent} on $X$ and $\nabla$ a @{term:def:calculus-connection} on $E$, one can define a $\pi^{-1}\mathcal O_k$-linear composite map $\nabla_v\colon E\to E$ by
$$
\nabla_v\colon E\xrightarrow{\ \nabla\ }\Omega_X\otimes_{\mathcal O_X}E\xrightarrow{\ \sim\ }\operatorname{Hom}_{\mathcal O_X}(\mathcal T_{X/k},E)\xrightarrow{\ f\mapsto f(v)\ }E.
$$
This produces a map

\begin{align*}
\nabla\colon\mathcal T_{X/k}&\to\operatorname{End}_{\pi^{-1}\mathcal O_k}(E)\\
v&\mapsto\qty{\nabla_v\colon s\mapsto\nabla(s)(v)}.
\end{align*}

We call $\nabla_v(s)$ the @{term:def:calculus-covariant-derivative/covariant-derivative-of-s-along-v} with respect to $\nabla$.
:::

::: {.proposition #prop:calculus-covariant title="Covariant derivatives"}
The map $v\mapsto\nabla_v$ of @def:calculus-covariant-derivative is a @{term:def:cells/morphism} of $\mathcal O_X$-modules $\nabla\in\operatorname{Hom}_{\mathcal O_X}(\mathcal T_{X/k},\operatorname{End}_{\pi^{-1}\mathcal O_k}(E))$ which satisfies

1. $\mathcal O_X$-linearity of $\nabla$:
$$
\nabla_{f.v+g.w}=f.\nabla_v+g.\nabla_w\qquad\forall f,g\in\mathcal O_X,\ v,w\in\mathcal T_{X/k},
$$
and
2. the Leibniz rule for $\nabla_v$:
$$
\nabla_v(f.s)=\partial_v(f).s+f.\nabla_v(s)\qquad\forall f\in\mathcal O_X,\ v\in\mathcal T_{X/k},\ s\in E,
$$

where here we identify $v\in\mathcal T_{X/k}$ with $\partial_v\in\operatorname{Der}_{\pi^{-1}\mathcal O_k}(\mathcal O_X,\mathcal O_X)$. Conversely, a family of $\pi^{-1}\mathcal O_k$-linear operators $\nabla_v$ that satisfies these identities and @{term:def:commutative-diagram/commutes} with restriction determines a unique @{term:def:calculus-connection}.
:::

::: {.proof proves="prop:calculus-covariant"}
Contracting the Leibniz identity of @def:calculus-connection with $v$ gives the second identity, because $df(v)=\partial_v(f)$. Linearity of contraction gives the first.

Conversely, $v\mapsto\nabla_v(s)$ is $\mathcal O_X$-linear by the first identity. The @{term:def:isomorphism-of-objects/isomorphism} $\Omega_{X/k}\otimes_{\mathcal O_X}E\cong\operatorname{Hom}_{\mathcal O_X}(\mathcal T_{X/k},E)$ of @def:calculus-valued-forms therefore recovers a unique section $\nabla(s)$. Contraction with all $v$ detects equality under this @{term:def:isomorphism-of-objects/isomorphism}, so the second identity gives the Leibniz rule for $\nabla$. $\square$
:::

::: {.definition #def:calculus-horizontal-section title="Flat sections" defines="horizontal section; flat section; covariantly constant section; e-nabla|$E^\nabla$; flat; covariantly constant; horizontal; parallel; flat sections"}
Let $X/k$ be a @{term:def:scheme-as-lrs/scheme} and let $E$ be an $\mathcal O_X$-module with @{term:def:calculus-connection} $\nabla$. Any section $s\in E$ satisfying $\nabla(s)=0$ is said to be @{term:def:calculus-horizontal-section/flat}, @{term:def:calculus-horizontal-section/covariantly-constant}, @{term:def:calculus-horizontal-section/horizontal}, or @{term:def:calculus-horizontal-section/parallel}. Equivalently, by the @{term:def:isomorphism-of-objects/isomorphism} in @def:calculus-covariant-derivative, this holds if $\nabla_v(s)=0$ for all $v\in\mathcal T_{X/k}$. We write $E^\nabla:=\ker(\nabla)$ for the sheaf of @{term:def:calculus-horizontal-section/flat-sections}. It is a module over the sheaf of rings $\ker(d\colon\mathcal O_X\to\Omega_{X/k})$, since $\nabla(f.s)=0$ whenever $df=0$ and $\nabla(s)=0$.
:::

::: {.definition #def:calculus-connection-on-scheme title="Connections on schemes" defines="connection on a scheme; connection-on-x|connection on $X$"}
Let $X/k$ be a smooth @{term:def:scheme-as-lrs/scheme}. A @{term:def:calculus-connection-on-scheme/connection-on-x} is a @{term:def:calculus-connection} on $\mathcal T_{X/k}$ relative to $k$.
:::

::: {.construction #cons:calculus-induced-connections title="Tensor, dual, and pullback connections" defines="induced connection; pullback connection; tilde-nabla|$\tilde\nabla$; induced connections"}
For $\mathcal O_X$-modules $E$ and $F$ with @{term:def:calculus-connection/connections}, the @{term:cons:calculus-induced-connections/induced-connections} on $E\otimes_{\mathcal O_X}F$, on $E^\vee$ and on $\operatorname{Hom}_{\mathcal O_X}(E,F)$ are determined by

\begin{align*}
\nabla^{E\otimes F}(s\otimes t)
&=\nabla^E(s)\otimes t+s\otimes\nabla^F(t),\\
(\nabla^{E^\vee}_v\lambda)(s)
&=\partial_v(\lambda(s))-\lambda(\nabla^E_v(s)),\\
(\nabla^{\operatorname{Hom}(E,F)}_vu)(s)
&=\nabla^F_v(u(s))-u(\nabla^E_v(s)).
\end{align*}

The second and third lines define operators that satisfy the two identities of @prop:calculus-covariant, and so define @{term:def:calculus-connection/connections}. An @{term:cons:calculus-induced-connections} on a module built from $E$ by these operations is written $\tilde\nabla$. For a @{term:def:cells/morphism} $q\colon Y\to X$ of smooth @{term:def:scheme-as-lrs/schemes} over $k$, or a smooth map of manifolds, use $dq\colon q^*\Omega_X\to\Omega_Y$ to define

\begin{align*}
(q^*\nabla)(a\otimes s)&=da\otimes s+a\,(dq\otimes1)(q^*(\nabla(s))).
\end{align*}

Here $q^*E=\mathcal O_Y\otimes_{q^{-1}\mathcal O_X}q^{-1}E$. These formulas descend through the tensor-product relations because the Leibniz terms on both representatives of $f.s\otimes t=s\otimes f.t$ agree. They commute with restriction and satisfy the Leibniz rule [@Huy05, Examples 4.2.6; @Ram04, Ch. 5, 1.13].
:::

## Curvature and flatness {#sec-calculus-curvature}

::: {.definition #def:calculus-exterior-connection title="Exterior covariant derivative on a scheme" defines="exterior covariant derivative; nabla-n|$\nabla^n$; exterior-covariant-derivative-on-e-relative-to-nabla|exterior covariant derivative on $E$ relative to $\nabla$; exterior covariant derivatives"}
Let $\nabla\colon E\to\Omega_{X/k}\otimes_{\mathcal O_X}E$ be a @{term:def:calculus-connection} on $E$. Note that $\nabla$ can be extended to @{term:def:cells/morphisms}

\begin{align*}
\nabla^n\colon\Omega^n_{X/k}\otimes_{\mathcal O_X}E&\to\Omega^{n+1}_{X/k}\otimes_{\mathcal O_X}E\\
\alpha\otimes\beta&\mapsto(d\alpha\otimes\beta)+(-1)^n(\alpha\wedge\nabla(\beta)),
\end{align*}

the @{term:def:calculus-exterior-connection/exterior-covariant-derivative-on-e-relative-to-nabla}, where $\alpha\wedge\nabla(\beta)$ is defined to be the @{term:def:codomain-of-a-map/image} of $\alpha\otimes\nabla(\beta)$ under the map

\begin{align*}
\Omega^n_{X/k}\otimes_{\mathcal O_X}\qty{\Omega_{X/k}\otimes_{\mathcal O_X}E}&\to\Omega^{n+1}_{X/k}\otimes_{\mathcal O_X}E\\
\alpha\otimes\eta\otimes\beta&\mapsto(\alpha\wedge\eta)\otimes\beta.
\end{align*}
:::

::: {.lemma #lem:calculus-exterior-connection-defined title="The exterior covariant derivative is well defined"}
The formula of @def:calculus-exterior-connection has the same value on $f\alpha\otimes\beta$ and on $\alpha\otimes f\beta$, for $f\in\mathcal O_X$. Hence it defines a $\pi^{-1}\mathcal O_k$-linear map on $\Omega^n_{X/k}\otimes_{\mathcal O_X}E$ [@Ram04, Ch. 5, Rem. 1.11].
:::

::: {.proof proves="lem:calculus-exterior-connection-defined"}
Expand $d(f\alpha)=df\wedge\alpha+f\,d\alpha$ and $\nabla(f\beta)=df\otimes\beta+f\nabla(\beta)$. The two values differ by $df\wedge\alpha\otimes\beta-(-1)^n(\alpha\wedge df)\otimes\beta$, which is zero because $\alpha\wedge df=(-1)^n\,df\wedge\alpha$. $\square$
:::

::: {.definition #def:calculus-curvature title="Curvature of a connection on a scheme" defines="curvature; r-nabla|$R_\nabla$; curvature-of-nabla|curvature of $\nabla$"}
The @{term:def:calculus-curvature/curvature-of-nabla} is the composite @{term:def:cells/morphism}
$$
R_\nabla\colon E\xrightarrow{\ \nabla\ }\Omega_{X/k}\otimes_{\mathcal O_X}E\xrightarrow{\ \nabla^1\ }\Omega^2_{X/k}\otimes_{\mathcal O_X}E,
$$
where $\nabla$ is a @{term:def:calculus-connection} on $E$ and $\nabla^1$ is its @{term:def:calculus-exterior-connection}. This yields an $\mathcal O_X$-linear map
$$
R_\nabla\colon\Omega^0(E)\to\Omega^2(E).
$$
:::

::: {.proposition #prop:calculus-curvature-tensor title="The curvature is a 2-form with values in endomorphisms"}
The @{term:def:calculus-curvature} $R_\nabla\colon E\to\Omega^2_{X/k}\otimes_{\mathcal O_X}E$ is $\mathcal O_X$-linear. By tensoring on the left with $(\Omega^2_{X/k})^\vee=\bigwedge^2\mathcal T_{X/k}$, it can be regarded as
$$
R_\nabla\colon\textstyle\bigwedge^2\mathcal T_{X/k}\otimes_{\mathcal O_X}E\to E,
$$
and further as a map $R_\nabla\colon\bigwedge^2\mathcal T_{X/k}\to\operatorname{End}_{\mathcal O_X}(E)$. Thus
$$
R_\nabla\in\operatorname{Hom}_{\mathcal O_X}(\textstyle\bigwedge^2\mathcal T_{X/k},\operatorname{End}_{\mathcal O_X}(E))\cong\Omega^2_{X/k}(\operatorname{End}_{\mathcal O_X}(E))
$$
is an $\operatorname{End}_{\mathcal O_X}(E)$-valued $2$-form. When $E$ is @{term:def:finite-locally-free-module/finite-locally-free}, $\operatorname{End}_{\mathcal O_X}(E)\cong E\otimes_{\mathcal O_X}E^\vee$, and the second map is obtained from the first by tensoring on the right by $E^\vee$.
:::

::: {.proof proves="prop:calculus-curvature-tensor"}
For $\alpha\in\Omega_{X/k}$ and $t\in E$, the definition gives $\nabla^1(f.(\alpha\otimes t))=df\wedge(\alpha\otimes t)+f.\nabla^1(\alpha\otimes t)$. Hence

\begin{align*}
R_\nabla(f.s)=\nabla^1(df\otimes s)+\nabla^1(f.\nabla(s))=-df\wedge\nabla(s)+df\wedge\nabla(s)+f.R_\nabla(s)=f.R_\nabla(s).
\end{align*}

Since $\Omega^2_{X/k}$ is @{term:def:finite-locally-free-module/finite-locally-free}, $\operatorname{Hom}_{\mathcal O_X}(E,\Omega^2_{X/k}\otimes E)\cong\operatorname{Hom}_{\mathcal O_X}(E,\operatorname{Hom}(\bigwedge^2\mathcal T_{X/k},E))$ by @def:calculus-valued-forms. The tensor–Hom @{term:def:adjunction} identifies the last module with $\operatorname{Hom}_{\mathcal O_X}(\bigwedge^2\mathcal T_{X/k}\otimes E,E)$ and with $\operatorname{Hom}_{\mathcal O_X}(\bigwedge^2\mathcal T_{X/k},\operatorname{End}_{\mathcal O_X}(E))$, and @def:calculus-valued-forms identifies this with $\Omega^2_{X/k}(\operatorname{End}_{\mathcal O_X}(E))$. The @{term:def:isomorphism-of-objects/isomorphism} $E\otimes E^\vee\cong\operatorname{End}_{\mathcal O_X}(E)$ for @{term:def:finite-locally-free-module/finite-locally-free} $E$ is in @rmk:calculus-duality. $\square$
:::

::: {.definition #def:calculus-flat title="Flat connections" defines="flat connection; integrable connection; flat; integrable"}
A @{term:def:calculus-connection} $\nabla$ on $E$ is @{term:def:calculus-flat/flat} or @{term:def:calculus-flat/integrable} if $R_\nabla=0$ (@def:calculus-curvature). If $E$ admits a @{term:def:calculus-flat}, we say $E$ is @{term:def:calculus-flat/flat}.
:::

::: {.remark #rmk:calculus-flat-analytic title="Flat connections in the analytic category"}
In the analytic category, the following are equivalent:

1. $\nabla$ is @{term:def:calculus-flat/flat},
2. $R_\nabla=0$,
3. @{term:def:transport-and-monodromy/parallel-transport} along small @{term:def:based-loop/loops} in $X$ is the identity,
4. @{term:def:transport-and-monodromy/parallel-transport} along @{term:def:based-loop/loops} depends only on their homotopy class,
5. for each $x\in X$, @{term:def:transport-and-monodromy/parallel-transport} induces a @{term:def:permutation-representation/representation} $\rho\colon\pi_1(X,x)\to\operatorname{GL}(E(x))$.

@{term:def:transport-and-monodromy/initial-parallel-transport} is the transport along @{term:def:calculus-horizontal-section/horizontal} @{term:def:path-connectedness/paths} of [@Ram04, Ch. 5, §7], and the @{term:def:permutation-representation/representation} is that of [@Ram04, Ch. 5, Thm. 5.12].
:::

## Brackets and torsion {#sec-calculus-torsion}

::: {.definition #def:calculus-bracket title="Brackets of vector fields on schemes" defines="bracket of vector fields; v-w|$[v,w]$; bracket; brackets"}
Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme} over $k$ and recall that $\mathcal T_{X/k}\cong\operatorname{Der}_{\pi^{-1}\mathcal O_k}(\mathcal O_X,\mathcal O_X)$ (@prop:calculus-universal-differentials). The @{term:def:calculus-bracket/bracket} of two sections $v,w\in\mathcal T_{X/k}$ is defined as
$$
[v,w]:=\partial_v\circ\partial_w-\partial_w\circ\partial_v.
$$
This endows $\mathcal T_{X/k}$ with the structure of a sheaf of Lie algebras.
:::

::: {.lemma #lem:calculus-bracket-lie title="The bracket is a Lie bracket"}
The @{term:def:calculus-bracket/bracket} of two @{term:def:calculus-tangent/vector-fields} is a @{term:def:calculus-derivation} of $\mathcal O_X$. It is $\pi^{-1}\mathcal O_k$-bilinear and @{term:def:alternating-form/alternating}, it satisfies the Jacobi identity, and
$$
[v,f.w]=\partial_v(f).w+f.[v,w],\qquad[f.v,w]=f.[v,w]-\partial_w(f).v.
$$
For a one-form $\alpha\in\Omega_{X/k}$ and @{term:def:calculus-tangent/vector-fields} $v,w$,
$$
d\alpha(v,w)=\partial_v(\alpha(w))-\partial_w(\alpha(v))-\alpha([v,w]).
$$
:::

::: {.proof proves="lem:calculus-bracket-lie"}
Expanding $\partial_v\partial_w(fg)$ and $\partial_w\partial_v(fg)$ by the Leibniz rule, the terms $\partial_v(f)\partial_w(g)+\partial_w(f)\partial_v(g)$ occur in both, so $[v,w](fg)=f.[v,w](g)+g.[v,w](f)$. Bilinearity and alternation are clear, and the Jacobi identity holds for the commutator in the @{term:def:operation-axioms} algebra $\operatorname{End}_{\pi^{-1}\mathcal O_k}(\mathcal O_X)$. Since $\partial_{f.w}=f.\partial_w$, one has $[v,f.w](g)=\partial_v(f.\partial_w(g))-f.\partial_w\partial_v(g)=\partial_v(f)\partial_w(g)+f.[v,w](g)$; the second identity follows by alternation.

Both sides of the last formula are additive in $\alpha$, and $\alpha$ is locally a sum of forms $f\,dg$ (@prop:calculus-universal-differentials). For $\alpha=f\,dg$, the left side is $(df\wedge dg)(v,w)=\partial_v(f)\partial_w(g)-\partial_w(f)\partial_v(g)$. The right side is $\partial_v(f.\partial_w(g))-\partial_w(f.\partial_v(g))-f.[v,w](g)$, which has the same value. $\square$
:::

::: {.proposition #prop:calculus-curvature-formula title="The curvature in terms of covariant derivatives"}
For a @{term:def:calculus-connection} $\nabla$ on $E$, @{term:def:calculus-tangent/vector-fields} $v,w\in\mathcal T_{X/k}$ and $s\in E$, the @{term:def:calculus-curvature}, regarded as a map $\bigwedge^2\mathcal T_{X/k}\to\operatorname{End}_{\mathcal O_X}(E)$ (@prop:calculus-curvature-tensor), is

\begin{align*}
R_\nabla(v,w)(s)&=\nabla_v\nabla_w(s)-\nabla_w\nabla_v(s)-\nabla_{[v,w]}(s).
\end{align*}
:::

::: {.proof proves="prop:calculus-curvature-formula"}
Write locally $\nabla(s)=\sum_i\alpha_i\otimes s_i$, so that $\nabla_v(s)=\sum_i\alpha_i(v)s_i$. Then $R_\nabla(s)=\sum_i(d\alpha_i\otimes s_i-\alpha_i\wedge\nabla(s_i))$, and its value on $(v,w)$ is

\begin{align*}
\sum_i\qty{d\alpha_i(v,w)\,s_i-\alpha_i(v)\nabla_w(s_i)+\alpha_i(w)\nabla_v(s_i)}.
\end{align*}

By the Leibniz rule of @prop:calculus-covariant, $\nabla_v\nabla_w(s)=\sum_i\qty{\partial_v(\alpha_i(w))s_i+\alpha_i(w)\nabla_v(s_i)}$, and similarly for $\nabla_w\nabla_v(s)$, while $\nabla_{[v,w]}(s)=\sum_i\alpha_i([v,w])s_i$. The formula for $d\alpha_i(v,w)$ in @lem:calculus-bracket-lie identifies the two expressions. $\square$
:::

::: {.definition #def:calculus-torsion title="Torsion of connections on schemes" defines="torsion of a connection; t-nabla|$T_\nabla$; torsion-free connection; torsion-t-nabla-of-nabla|torsion $T_\nabla$ of $\nabla$; torsion-free; torsion"}
Let $X$ be a smooth @{term:def:scheme-as-lrs/scheme} with @{term:def:calculus-connection} $\nabla$ (@def:calculus-connection-on-scheme). The @{term:def:calculus-torsion/torsion-t-nabla-of-nabla} is defined on sections $v,w\in\mathcal T_{X/k}$ by

\begin{align*}
T_\nabla\colon\textstyle\bigwedge^2\mathcal T_{X/k}&\to\mathcal T_{X/k}\\
(v,w)&\mapsto T_\nabla(v,w)=\nabla_v(w)-\nabla_w(v)-[v,w],
\end{align*}

where we regard $\nabla_v(w)$, $\nabla_w(v)$, $[v,w]$ (@def:calculus-bracket) as sections of $\mathcal T_{X/k}$. The @{term:def:calculus-connection} is @{term:def:calculus-torsion/torsion-free} if $T_\nabla=0$ [@Huy05, Definition 4.A.1].
:::

::: {.proposition #prop:calculus-torsion-tensor title="Torsion is a tensor"}
The @{term:def:calculus-torsion/torsion} is $\mathcal O_X$-linear in each argument and @{term:def:alternating-form/alternating}. Thus $T_\nabla\in\Omega^2_{X/k}(\mathcal T_{X/k})$.
:::

::: {.proof proves="prop:calculus-torsion-tensor"}
The identities $\nabla_w(f.v)=\partial_w(f).v+f.\nabla_w(v)$ and $[f.v,w]=f.[v,w]-\partial_w(f).v$ (@lem:calculus-bracket-lie) give $T_\nabla(f.v,w)=f.T_\nabla(v,w)$. Skew-symmetry gives linearity in the other variable, and $T_\nabla(v,v)=0$ gives the factorization through the exterior square. The identification with a section of $\Omega^2_{X/k}(\mathcal T_{X/k})$ is in @def:calculus-valued-forms. $\square$
:::
