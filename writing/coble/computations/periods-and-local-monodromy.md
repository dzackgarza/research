---
unit: method
status: partial
tags:
  - periods
  - monodromy
  - picard-fuchs
  - hodge-theory
  - method
notes: |-
  Provenance: the hypersurface-family monodromy computation note, migrated 2026-08-20 from the lattice-research corpus, together with the two extraction specifications and the method-comparison notes.
---

# Periods, Picard--Fuchs operators, and local monodromy of a one-parameter family


## Periods and the period map

::: {.definition #def:period-map title="Period matrix and period map" defines="period matrix; pi-t|$\Pi(t)$; period map; p|$\mathcal P$; omega-i|$\omega_i$; p-x|$P_X$; omega|$\omega$; projective period map; period-maps|period maps; period; period point; periods; initial-period|Period; period points; initial-periods|Periods"}

Let $\pi\colon\mathcal X\to M$ be a smooth @{term:def:projective-morphism-of-schemes/projective} family of complex $m$-folds (or a smooth proper Kähler family) over a connected complex manifold $M$ or a connected complex quasi-projective [base]{.other-sense} taken in the analytic topology. Fix a reference @{term:def:fiber-over-point/fibre} $X=X_{t_0}$ and a @{term:def:based-module} $\Sigma_0,\ldots,\Sigma_{k-1}$ of $H_m(X,\ZZ)/\mathrm{tors}$. @{term:def:transport-and-monodromy/initial-parallel-transport} along a @{term:def:path-connectedness} from $t_0$ to $t$ gives cycles $\Sigma_i(t)$ on $X_t$. Integration identifies the de Rham class of a @{term:def:closed-subset/closed} $m$-form $\Omega$ with the functional
$$
H_m(X_t,\ZZ)/\mathrm{tors}\longrightarrow\CC,\qquad
\Sigma\longmapsto\int_\Sigma\Omega.
$$
Indeed integration on cycles gives the de Rham [comparison]{.other-sense} with singular cohomology, and [evaluation]{.other-sense} on integral @{term:def:homology/homology} identifies $H^m(X_t,\CC)$ with this space of functionals. For a @{term:def:cells/morphism} $f\colon Y\to X_t$, the [comparison]{.other-sense} respects @{term:def:pullback-square} because $\int_\gamma f^*\Omega=\int_{f_*\gamma}\Omega$.

In a local holomorphic frame $\omega_1(t),\ldots,\omega_p(t)$ of $F^m_t=H^{m,0}(X_t)$, the @{term:def:period-map} is
$$
\Pi(t)_{ji}=\int_{\Sigma_i(t)}\omega_j(t).
$$
Its rows are the coordinates of these classes in the cohomology @{term:def:based-module} [dual]{.other-sense} to the transported cycles. Replacing the frame by $\omega'_j=\sum_l C_{jl}\omega_l$ and the cycles by $\Sigma'_i=\sum_l\Sigma_l B_{li}$ gives $\Pi'=C\Pi B$. Left multiplication @{term:def:group-orbit/preserves} the row space. Right multiplication expresses that same subspace in the new coordinates.

Transport on the universal cover $\widetilde M$ therefore gives a @{term:def:calculus-holomorphic-map/holomorphic-map} to $\Gr(p,H^m(X,\CC))$. For a polarized variation the full Hodge filtration gives the @{term:def:period-map/period-map} $\mathcal P\colon M\to\mathcal D/\Gamma$, where $\mathcal D$ classifies filtrations of the prescribed @{term:def:polarized-integral-vhs/hodge-numbers} satisfying the Hodge--Riemann relations and $\Gamma$ is the @{term:def:transport-and-monodromy/monodromy-group}. The row space above records its top filtration piece.

When $p=1$, as for a @{term:def:k3-surface/k3-surface}, choose a local generator $\Omega_t$ of the Hodge line and put $\omega_i(t)=\int_{\Sigma_i(t)}\Omega_t$. The @{term:def:period-map/projective-period-map} in a @{term:def:calculus-horizontal-section/flat} marking is
$$
\omega\colon\widetilde M\to\PP(H^m(X,\CC)),\qquad
\tilde t\longmapsto P_{X_t,\tilde t}=[\omega_0(t):\cdots:\omega_{k-1}(t)].
$$
For a marked @{term:def:k3-surface/k3-surface} with marking $\varphi\colon H^2(X_t,\ZZ)\isoto\lkt$, the @{term:def:period-map/period-point} is the line $\varphi_{\CC}(H^{2,0}(X_t))\subset\lkt\otimes\CC$. Rescaling $\Omega_t$ fixes the point. A deck transformation acts on it by @{term:def:projective-action/projective-monodromy}. Over $M$ the Hodge line defines a section of the projectivized cohomology bundle, and the marked @{term:def:period-map/period} descends to the quotient by $\Gamma$. A global @{term:def:calculus-horizontal-section/flat} marking gives a map to the fixed @{term:def:projective-morphism-of-schemes} itself.
:::

## From the family equation to monodromy

::: {.question #qst:monodromy-from-family-equation title="Can one compute monodromy before classifying the singular fibre?"}

Given the equation of a family over a punctured disc, how can its monodromy be an output of the calculation? Which de Rham class supplies the @{term:def:period-map/period}, how does the Gauss--Manin @{term:def:calculus-connection} produce its differential equation, and when do the solutions detect the monodromy on the whole cohomology? A classification by singular @{term:def:base-scheme/fibres} can check such a computation once it has been made.
:::

::: {.construction #cons:pf-from-jacobian title="The differential equation of a specified class" defines="Picard--Fuchs operator"}

Let $X_t$ be a smooth @{term:def:projective-morphism-of-schemes/projective} family over an open subset of the complex $t$-line. On its generic @{term:def:base-scheme/fibre} take the finite-dimensional space $H=H^m_{\mathrm{dR}}(X_t/\CC(t))$ with Gauss--Manin @{term:def:calculus-connection} $\nabla_t$. Specify a nonzero class $\omega\in H$. For a smooth [projective]{.other-sense} hypersurface $f_t=0$, @{term:def:saturation/primitive} classes can be presented as residues of rational forms with poles along $f_t=0$. For such a form $\eta$, the @{term:def:period-map/period} of $\operatorname{Res}(\eta)$ over a middle-dimensional cycle $\gamma$ is $(2\pi i)^{-1}\int_{\operatorname{Tube}(\gamma)}\eta$, where the tube circles the hypersurface once in the positive normal direction. Reduction of differentiated forms modulo [exact]{.other-sense} forms uses the Jacobian ideal $J=(\partial_{x_i}f_t)_i$ [@Mor92, §3, eq. (6)].

Let $r$ be the first [index]{.other-sense} at which $\omega,\nabla_t\omega,\ldots,\nabla_t^r\omega$ become dependent. Write the first relation as $\sum_{i=0}^r a_i(t)\nabla_t^i\omega=0$, with $a_r=1$. For any @{term:def:calculus-flat/flat} cycle $\gamma(t)$, differentiation under the @{term:def:period-map/period} pairing gives
$$
\mathcal L\int_{\gamma(t)}\omega=0,\qquad
\mathcal L=\sum_{i=0}^r a_i(t)D_t^i,\qquad D_t a=aD_t+\partial_t a .
$$
The monic [minimal]{.other-sense} operator for this class is its @{term:cons:pf-from-jacobian}. Clearing denominators gives a polynomial-coefficient equation. Its @{term:def:rank-of-free-module/rank} is the dimension of the differential submodule generated by $\omega$. To recover the full local system when $r<\dim H$, compute the @{term:def:calculus-connection} on a [basis]{.other-sense} of $H$, including how it acts between the submodule and its quotient.

Continue a fundamental system of solutions around a positively oriented @{term:def:based-loop}. At a @{term:def:regular-singular-point/regular-singular-point}, Frobenius expansions do this locally by continuing $t^\alpha$ and $\log t$. The former acquires the factor $e^{2\pi i\alpha}$, and the latter acquires the summand $2\pi i$. Thus the indicial roots give the eigenvalues. The logarithmic terms determine additional entries of the continuation matrix. Identifying an integral @{term:def:lattice/lattice} in the solution space requires [comparison]{.other-sense} with @{term:def:period-map/periods} of integral cycles [@Mor92, §1, pp. 3–5].
:::

::: {.construction #cons:integral-monodromy-by-periods title="Monodromy in an integral basis of cycles" defines="integral monodromy from periods"}

To compute @{term:cons:integral-monodromy-by-periods} for the family of @cons:pf-from-jacobian, choose a @{term:def:based-module} $\omega_1,\ldots,\omega_n$ of the full degree-$m$ de Rham cohomology over $\CC(t)$. Fix a @{term:def:based-loop/base-point} $t_0$ and a @{term:def:based-loop} $\ell$ along which these classes are a frame. Transport an integral @{term:def:based-module} $\gamma_1,\ldots,\gamma_n$ of $H_m(X_{t_0},\ZZ)/\mathrm{tors}$ along $\ell$. Write
$$
\nabla_t\omega_i=\sum_k A_{ik}\omega_k,\qquad
P_{ij}(t)=\int_{\gamma_j(t)}\omega_i(t).
$$
Differentiating gives $P'=AP$, with forms indexing rows and cycles indexing columns [@Mov21, §13.5, Prop. 13.2]. The de Rham [comparison]{.other-sense} in @def:period-map makes $P(t_0)$ [invertible]{.other-sense}. After continuation around $\ell$, the de Rham @{term:def:based-module} returns to its original value because it is single-valued. The $j$th column of the continued matrix $P^\ell(t_0)$ therefore consists of integrals over the transported cycle $T_\ell\gamma_j$. With the @{term:def:codomain-of-a-map/images} of @{term:def:based-module} cycles written in columns, this gives
$$
P^\ell(t_0)=P(t_0)T_\ell,\qquad T_\ell=P(t_0)^{-1}P^\ell(t_0).
$$
This choice of @{term:def:period-map/periods} determines the integral matrix. An arbitrary fundamental matrix of the same system determines its complex conjugacy class. A single class $\omega$ supplies a frame by successive derivatives precisely when the order of its [minimal]{.other-sense} @{term:cons:pf-from-jacobian} equals $n$. If its order is smaller, its scalar equation describes the @{term:def:period-map/periods} restricted to the differential submodule it generates.
:::

::: {.question #qst:symbolic-family-monodromy title="What does the period of a single elliptic differential determine?"}

Let $E_t$ be the smooth @{term:def:projective-variety/projective} completion of $y^2=x^3-t$ for $t\ne0$. What is the [minimal]{.other-sense} differential equation for the @{term:def:period-map/periods} of $dx/y$? How can its solutions form a complex line when $H_1(E_t,\ZZ)$ has @{term:def:rank-of-free-module/rank} two? What determines the action of a positive @{term:def:based-loop} about $0$ on integral cycles?
:::

::: {.example #ex:elliptic-monodromy-from-equation title="Integral monodromy of the family $y^2=x^3-t$"}

Put $\omega=dx/y$ and $\eta=x\,dx/y$. Differentiation at fixed $x$ gives $\partial_t(1/y)=1/(2y^3)$. Using $2y\,d_xy=3x^2\,dx$ on the @{term:def:fiber-over-point/fibre} gives the [exact]{.other-sense} differentials
$$
(6t\partial_t+1)\omega=-2\,d_x(x/y),\qquad
(6t\partial_t-1)\eta=-2\,d_x(x^2/y).
$$
The classes of $\omega$ and $\eta$ form a @{term:def:based-module} of $H^1_{\mathrm{dR}}(E_t)$. Indeed, $\omega$ is holomorphic and nowhere zero. The only pole of $\eta$ is a double pole at infinity. Its residue is zero by the residue theorem, so its @{term:def:period-map/periods} descend to cycles on the [complete]{.other-sense} curve. If $\eta-c\omega$ were [exact]{.other-sense}, its meromorphic @{term:def:saturation/primitive} would have a single simple pole. It would give a degree-one map $E_t\to\PP^1$, which is impossible. The nonzero holomorphic form $\omega$ itself has no meromorphic @{term:def:saturation/primitive}, since such a @{term:def:saturation/primitive} would be holomorphic on the @{term:def:projective-variety/projective} curve. This proves independence in the two-dimensional cohomology.

Thus the @{term:def:calculus-connection} matrix in @cons:integral-monodromy-by-periods is $\frac{1}{6t}\operatorname{diag}(-1,1)$ in this @{term:def:based-module}. The [minimal]{.other-sense} operator for $\omega$ is $D_t+1/(6t)$. The @{term:def:period-map/periods} of $\omega$ are constant multiples of $t^{-1/6}$, and those of $\eta$ are constant multiples of $t^{1/6}$. The substitution $t=u^6$, $x=u^2X$, $y=u^3Y$ gives the same [exponents]{.other-sense} geometrically. The curve becomes $Y^2=X^3-1$, and the two forms become $u^{-1}dX/Y$ and $uX\,dX/Y$.[^elliptic-period-implementations]

Fix $t_0\ne0$ and write $\zeta=e^{2\pi i/6}$. Integration of $\omega$ identifies $H_1(E_{t_0},\ZZ)$ with its @{term:def:period-map/period} @{term:def:lattice/lattice} $\Lambda\subset\CC$ [@Sil09, VI, Prop. 5.2]. For a cycle with @{term:def:period-map/period} $p$, continuation of $t^{-1/6}$ around a positive @{term:def:based-loop} gives the @{term:def:period-map/period} $\zeta^{-1}p$. Thus multiplication by $\zeta^{-1}$ acts on $\Lambda$ as the monodromy. The @{term:def:period-map/periods} of two @{term:def:based-module} cycles are independent over $\RR$ [even]{.other-sense} though their @{term:def:period-map/period} functions are proportional over $\CC$.

Choose a shortest nonzero @{term:def:period-map/period} $\lambda$. Then $\lambda,\zeta\lambda$ belong to $\Lambda$ and form a positively oriented @{term:def:based-module} over $\RR$ of $\CC$. They also generate $\Lambda$ over $\ZZ$. Indeed, express any @{term:def:period-map/period} in this real @{term:def:based-module} and round each coefficient to the nearest integer. The remainder is a @{term:def:period-map/period} of [length]{.other-sense} at most $\sqrt{3}\,|\lambda|/2$, so it vanishes by minimality. Since $\zeta^{-1}=1-\zeta$, transport sends the cycle with @{term:def:period-map/period} $\lambda$ to the cycle with @{term:def:period-map/period} $\lambda-\zeta\lambda$, and the one with @{term:def:period-map/period} $\zeta\lambda$ to the one with @{term:def:period-map/period} $\lambda$. In that ordered integral @{term:def:based-module},
$$
T=\begin{pmatrix}1&1\\-1&0\end{pmatrix}.
$$
Its eigenvalues $\zeta^{-1},\zeta$ agree with the continuation factors for the two rows of the @{term:def:period-map}.
:::

[^elliptic-period-implementations]: For the scalar equation, see Lairez's [Magma]{.other-sense} package `periods` [@Lai15, §8] and Koutschan's `HolonomicFunctions`. An annihilating operator can have higher order than the [minimal]{.other-sense} operator derived here. For the @{term:def:calculus-connection} matrix, Movasati describes `gaussmaninmatrix` in the Singular library `foliation.lib` [@Mov21, §20.3]. Compare the result in the ordered @{term:def:based-module} $(\omega,\eta)$. Numerical continuation with `ore_algebra` starts from a supplied differential operator. [Comparison]{.other-sense} with integral cycles is a further step.

::: {.corollary #cor:pf-unipotent-monodromy title="Unipotence and the logarithm of monodromy"}

Let $T$ act on the solution space of a [regular]{.other-sense} singular equation at $0$ with indicial roots $\alpha_j$.

1. $T$ is unipotent if and only if every $\alpha_j$ is an integer.
2. If $T$ is unipotent, then $N=\log T=\sum_{k\ge1}(-1)^{k+1}(T-I)^k/k$ is a finite sum.
3. The Jordan type of $T$ and the @{term:def:nilpotency-index} of $N$, when defined, are invariant under change of @{term:def:based-module}. For a Kulikov degeneration the test in @def:kulikov-types applies to the action on the full $H^2$.
:::

::: {.proof}
The eigenvalues are $e^{2\pi i\alpha_j}$ by @cons:pf-from-jacobian. They all equal one precisely for integral [exponents]{.other-sense}. Then $T-I$ is @{term:def:nilpotency-index/nilpotent}. The logarithm is a polynomial in $T-I$, so conjugating $T$ conjugates $N$ by the same change of @{term:def:based-module}.
:::

The equations $y''=0$ and $t(1-t)y''+ty'-y=0$ have the same monic indicial polynomial $s(s-1)$ at zero. The first has solutions $1,t$. The second has solutions $t,1+t\log t$, as substitution shows. Continuation adds $2\pi i\,t$ to its second solution. The same indicial polynomial thus occurs with two different Jordan types.

## The Legendre family

::: {.example #ex:legendre-monodromy title="The logarithm in the periods of the Legendre family"}

Let $y^2=x(x-1)(x-t)$ and $\omega=dx/y$. Differentiating at fixed $x$ gives
$$
\qty{t(1-t)D_t^2+(1-2t)D_t-\tfrac14}\omega
=\tfrac12\,d_x\!\qty{\frac{x(x-1)}{(x-t)y}}.
$$
Hence the operator on the left annihilates the @{term:def:period-map/periods}. The classes of $\omega$ and $\nabla_t\omega$ span $H^1$. Indeed $\partial_t\omega=dx/(2(x-t)y)$ has a double pole at the ramification point over $x=t$ and is [regular]{.other-sense} elsewhere. If $\partial_t\omega-c\omega$ were [exact]{.other-sense} on a smooth @{term:def:base-scheme/fibre}, a meromorphic @{term:def:saturation/primitive} would have just one simple pole. It would define a degree-one map from that [elliptic]{.other-sense} curve to $\PP^1$, which is impossible.

At zero the holomorphic solution $y_1$ with $y_1(0)=1$ has coefficients $(n+1)^2a_{n+1}=(n+\tfrac12)^2a_n$. Reduction of order gives a second solution
$$
y_2=y_1\int\frac{dt}{t(1-t)y_1^2}.
$$
The integrand has residue one. Thus $y_2=y_1\log t+h(t)$ for a holomorphic $h$. Continuation fixes $y_1$ and sends $y_2$ to $y_2+2\pi i\,y_1$. In the ordered solution @{term:def:based-module} $(y_1,y_2)$ its matrix is
$$
T=\begin{pmatrix}1&2\pi i\\0&1\end{pmatrix}.
$$
Here $N\ne0$ and $N^2=0$. The logarithm in the solution exhibits the nonzero entry.
:::

::: {.proposition #prop:legendre-monodromy-basis-not-integral title="The Legendre monodromy is not written in an integral basis"}

The @{term:def:based-module} in which @ex:legendre-monodromy writes $T$ is not a $\ZZ$-basis of $H_1(X_t,\ZZ)$ or of $H^1(X_t,\ZZ)$.
The Jordan type of the monodromy in any @{term:def:based-module} of $H^1(X_t,\CC)$ is one Jordan block of size $2$.
:::

::: {.proof}

The monodromy is induced by @{term:def:transport-and-monodromy/parallel-transport} (@rmk:calculus-flat-analytic) along a @{term:def:based-loop} in the [base]{.other-sense}, which is a homeomorphism of the @{term:def:fiber-cofiber}.
It therefore @{term:def:group-orbit/preserves} $H_1(X_t,\ZZ)\cong\ZZ^2$ and $H^1(X_t,\ZZ)$, and its matrix in a $\ZZ$-basis of either lies in $\GL_2(\ZZ)$.
The matrix $T$ of @ex:legendre-monodromy has the entry $2\pi i\notin\ZZ$.
The second statement is @cor:pf-unipotent-monodromy(3) applied to the single Jordan block of $T$.
:::

## The topological construction

::: {.question #qst:braid-monodromy-on-homology title="How does a braid of branch values act on the homology of the covering curve?"}

Fix a projection $x\colon C_t\to\PP^1$ of a family of smooth connected @{term:def:projective-variety/projective} curves over a punctured disc. Suppose its @{term:def:degree-line-bundle-curve/degree} is constant and its distinct branch values move without collision. A positive @{term:def:based-loop} in the parameter traces a braid of branch values. Which braids lift to the reference cover? What determines the lift for the given family? From the lift, how can one compute an integral matrix on $H_1(C_{t_0},\ZZ)$ and its Jordan form over $\CC$, including for covers of @{term:def:degree-of-finite-morphism/degree} greater than two?
:::

::: {.construction #cons:branch-braid-lift title="Lifting the braid with its action on the sheets" defines="lift of a branch braid"}

To construct a @{term:cons:branch-braid-lift}, write $C=C_{t_0}$, let $B\subset\PP^1$ be the branch set (including infinity if it is branched), and choose a @{term:def:based-loop/base-point} $x_*$ away from the @{term:def:path-connectedness/paths} of the branch values. Number the $d$ points over $x_*$. @{term:def:path-connectedness/initial-path} lifting gives the @{term:def:permutation-representation/permutation-representation} $\theta\colon\pi_1(\PP^1\setminus B,x_*)\to\mathfrak S_d$. An isotopy moving the branch values along the braid and fixing $x_*$ ends at a homeomorphism $h$ of $(\PP^1,B)$. A lift $\widetilde h$ that induces the permutation $\sigma$ over $x_*$ must satisfy
$$
\theta(h_*\gamma)=\sigma\,\theta(\gamma)\,\sigma^{-1}
\qquad\text{for every }\gamma\in\pi_1(\PP^1\setminus B,x_*).
$$
Conversely, when this identity holds, send sheet $i$ to sheet $\sigma(i)$ and lift @{term:def:path-connectedness/paths} from $x_*$. The identity makes the endpoint independent of the chosen @{term:def:path-connectedness} representing a point upstairs. This gives the unique lift with that action on the sheets [@Hat02, §1.3]. Without $\sigma$, two lifts of the same $h$ can differ by a deck transformation. For a plane equation $f(x,y,t)=0$, take $x_*$ where $f(x_*,y,t)$ has $d$ distinct finite roots throughout the @{term:def:based-loop}. Continuing these roots in $t$ gives $\sigma$. Continuing the roots in $x$ around the individual branch values at fixed $t_0$ gives the permutations defining $\theta$.

For an integral matrix, choose a sheet $i$ and put $H_i=\theta^{-1}(\operatorname{Stab}(i))$. This is the fundamental @{term:def:group/group} of $C\setminus x^{-1}(B)$ @{term:def:based-loop/based} at that sheet. In $H_i^{\mathrm{ab}}$, kill the class of a small positive circle about each point of $x^{-1}(B)$ to obtain $H_1(C,\ZZ)$. A cycle of [length]{.other-sense} $e$ in a branch permutation contributes one such circle, obtained by lifting $e$ turns about the corresponding branch value. The lift extends over these punctures and permutes their circles [@Hat02, §1.3; @Hat02, §2.2]. Apply $h_*$ to @{term:def:based-loop/loops} and start their lifts at $\sigma(i)$. A @{term:def:path-connectedness} back to the original [base]{.other-sense} sheet identifies the two fundamental @{term:def:group/groups} up to inner automorphism, which acts trivially after abelianization. Express the resulting classes in an integral @{term:def:based-module} of the quotient. Their coordinates are the columns of the required matrix.
:::

::: {.example #ex:fixed-branch-values-moving-sheets title="A smooth plane quartic with stationary branch values"}

Take $C_t\colon y^3=t\,x(x-1)(x-2)(x-3)$, with $t\ne0$, and its smooth plane quartic completion. Projection to $x$ has @{term:def:degree-of-finite-morphism/degree} three. The finite branch values and infinity stay fixed, so the braid is the identity. Yet along $t=t_0 e^{2\pi i s}$ the maps $(x,y)\mapsto(x,e^{2\pi i s/3}y)$ identify the successive @{term:def:fiber-over-point/fibres}. At $s=1$ the three points over $x_*$ have undergone a $3$-cycle.

Put $\zeta=e^{2\pi i/3}$. A @{term:def:based-module} of holomorphic differentials is $dx/y,\,dx/y^2,\,x\,dx/y^2$. At each finite branch point $y$ is a parameter and $dx$ vanishes to order two. At infinity $x,y,dx$ have poles of orders three, four and four. Thus the three forms are [regular]{.other-sense}. They are independent because $y,1,x$ are independent, and a smooth plane quartic has genus three. Its plane embedding is [canonical]{.other-sense} by @{term:not:divisor-adjunction/adjunction}, so this curve is non-hyperelliptic. The deck transformation acts on these forms with eigenvalues $\zeta^{-1},\zeta,\zeta$. Their complex conjugates give the other half of $H^1(C,\CC)$. Hence the Jordan form on complex @{term:def:homology/homology} is diagonal with each of $\zeta,\zeta^{-1}$ occurring three times.

For the integral matrix, let $\zeta$ act on $H_1(C,\ZZ)$ by transport $T$. The relation $T^2+T+I=0$ follows from the eigenvalues and torsion-freeness. Every nonzero element of $\ZZ[\zeta]$ acts invertibly on rational @{term:def:homology/homology}. Thus $H_1(C,\ZZ)$ is @{term:def:torsion-free-module/torsion-free} of @{term:def:rank-of-free-module/rank} three over the [Euclidean]{.other-sense} ring $\ZZ[\zeta]$. Choose a @{term:def:based-module} $u_1,u_2,u_3$ over that ring. On each integral pair $(u_i,Tu_i)$ the matrix is $\qty{\begin{smallmatrix}0&-1\\1&-1\end{smallmatrix}}$. The constant family with this same reference cover has the same braid and acts as the identity on @{term:def:homology/homology}.
:::

## Plane-curve complements and numerical curve periods

The monodromy of a projection of a fixed plane curve and the fundamental @{term:def:group/group} of its ambient complement are different constructions from the integral local system of a family. For a plane curve defined over $\QQ$ or an embedded number field, the [Sage Zariski--van Kampen implementation](https://doc.sagemath.org/html/en/reference/curves/sage/schemes/curves/zariski_vankampen.html) computes braid monodromy for a projection and constructs a @{term:def:finite-presentation-of-morphism} of the affine or @{term:def:projective-variety/projective} complement @{term:def:group/group}. [SIROCCO2](https://github.com/miguelmarco/sirocco2) supplies certified root continuation along the @{term:def:path-connectedness/paths} used by Sage's `followstrand` and `braid_monodromy`; `fundamental_group_from_braid_mon` converts the braids to a presentation. The projection, geometric @{term:def:based-module} of @{term:def:based-loop/loops}, factor labels, vertical components and affine versus @{term:def:projective-variety/projective} ambient space are part of the input or output data, not interchangeable presentation choices.

For $f=x^2+y^3$, a positive @{term:def:based-loop} $x(t)=e^{2\pi it}$ about the origin moves the three roots by $y(t)=e^{4\pi it/3}y(0)$. Their braid is therefore conjugate to $(s_1s_0)^2$ in the three-strand braid @{term:def:group/group}. The [Sage documentation, `fundamental_group` examples](https://doc.sagemath.org/html/en/reference/curves/sage/schemes/curves/zariski_vankampen.html#sage.schemes.curves.zariski_vankampen.fundamental_group), gives the affine complement presentation
$$
\langle a,b\mid b^{-1}a^{-1}b^{-1}aba=1\rangle
=\langle a,b\mid aba=bab\rangle.
$$
The @{term:def:projective-variety/projective} completion has complement @{term:def:group/group} @{term:def:group/cyclic} of order three, as recorded in the linked Sage documentation. These are not isomorphic: abelianizing the affine presentation gives the single relation $a=b$ on two @{term:def:free-module/free} abelian generators, hence $\ZZ$.

For a smooth compact connected complex curve $C$, integration defines an embedding
$$
\Phi\colon H_1(C,\ZZ)\longrightarrow H^0(C,\Omega_C^1)^\vee,
\qquad
\Phi(\gamma)(\omega)=\int_\gamma\omega.
$$
Its @{term:def:codomain-of-a-map/image} $\Lambda_C$ is the integral @{term:def:period-map/period} @{term:def:lattice/lattice}, and the Jacobian is
$$
J(C)=H^0(C,\Omega_C^1)^\vee/\Lambda_C.
$$
For a degree-zero divisor $D=\sum_\nu(p_\nu-q_\nu)$, the functional $\omega\mapsto\sum_\nu\int_{q_\nu}^{p_\nu}\omega$ is independent of the chosen @{term:def:path-connectedness/paths} modulo $\Lambda_C$. This defines the Abel--Jacobi map; its @{term:def:kernel-cokernel} consists of principal divisors, and it induces $\Pic^0(C)\cong J(C)$ [@BL04, §11.1, Lemma 11.1.1 and Theorem 11.1.3, pp. 316--319]. For a disconnected curve, @{term:def:homology/homology} and holomorphic differentials decompose over the connected components, so $J(C)$ is the product of their Jacobians and the same construction applies to divisors of @{term:def:degree-line-bundle-curve/degree} zero on every component.

The [Sage RiemannSurface implementation](https://doc.sagemath.org/html/en/reference/curves/sage/schemes/riemann_surfaces/riemann_surface.html) supplies lifted @{term:def:homology/homology} from a plane model, holomorphic differentials, numerical @{term:def:period-map/period} integrals, and Abel--Jacobi [evaluation]{.other-sense}. Its numerical searches for endomorphisms, homomorphisms and symplectic @{term:def:isomorphism-of-objects/isomorphisms} of @{term:def:period-map/period} @{term:def:lattice/lattices} supply candidates; an [exact]{.other-sense} @{term:def:cells/morphism} or integral transport in a family requires an additional proof.

## Periods from Lefschetz pencils

::: {.construction #cons:lefschetz-periods title="Periods from a Lefschetz pencil" defines="vanishing cycle; delta-i|$\delta_i$; thimble; delta-i-2|$\Delta_i$; thimbles; vanishing cycles"}

For a smooth [projective]{.other-sense} hypersurface $X$, an iterated Lefschetz pencil $X\dashrightarrow\PP^1$ has critical values the roots of the discriminant of the pencil.
At each critical value there is a @{term:cons:lefschetz-periods} $\delta_i\in H_{n-1}(X_b)$ in the @{term:def:homology/homology} of a nearby @{term:def:fiber-cofiber}, and a @{term:cons:lefschetz-periods/thimble} $\Delta_i\in H_n(Y,Y_b)$ with $\partial\Delta_i = \delta_i$.
Integrating a @{term:def:based-module} of rational differential forms over the @{term:cons:lefschetz-periods/thimbles} gives the @{term:def:period-map}; a @{term:def:homology/homology} modification corrects $H_n(Y)$ to $H_n(X)$ across the blow-up.
The monodromy around a critical value is the Picard--Lefschetz transformation along the corresponding @{term:cons:lefschetz-periods}, and continuing the [periods]{.other-sense} numerically around each critical value returns the monodromy matrices on $H_{n-1}(X_b)$ in an explicit @{term:def:homology/homology} @{term:def:based-module}.
:::
