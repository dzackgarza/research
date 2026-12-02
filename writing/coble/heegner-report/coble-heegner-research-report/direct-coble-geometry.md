# Direct Coble geometry from invariant $(4,4)$ curves {#sec-projective-coble}

## The invariant linear system {#sec-invariant-system}

The vector space $H^0\bigl(Y,\mathcal O_Y(4,4)\bigr)^\tau$ has basis the monomials whose two affine exponents have even sum.
It has dimension $13$, so its projectivization is $\bP^{12}$.

Fix a $\tau$-fixed point $p\in Y$.
Choose local coordinates $(x,y)$ centered at $p$.
An invariant local equation has the form

\[
f(x,y)
 =a_{00}+a_{20}x^2+a_{11}xy+a_{02}y^2
  +\text{terms of degree at least }4.
\]

There are no linear terms.

::: {.lemma #lem:node-condition title="node condition"}
The curve $B=(f=0)$ has an ordinary node at $p$ if and only if $a_{00}=0$ and $a_{11}^2-4a_{20}a_{02}\ne0$.
:::

::: {.proof}
The first condition says that $p\in B$.
Invariance kills the linear part.
The second condition says that the quadratic tangent cone (@def:closed-cone) is nondegenerate (@def:polarization).
This is the analytic criterion for an ordinary plane node.
:::

## Toric interpretation {#sec-coble-toric-model}

Let $Q$ be the square polytope of $\mathcal O_Y(4,4)$.
The quotient $W=Y/\tau$ is the toric surface defined by the same rational polygon but with cocharacter lattice $\bZ^2_{\mathrm{ev}} =\{(a,b)\in\bZ^2:a+b\in2\bZ\}$.

The invariant monomials are precisely the lattice points of $Q$ in this even sublattice.
If $P$ is the pyramid over $Q$ with apex corresponding to $z^2$, the K3 hypersurface is defined in the toric threefold $V_P$.
The quotient by the sign involution uses the lattice

\[
\bZ^3_{\mathrm{ev}}
 =\{(a,b,c)\in\bZ^3:a+b+c\in2\bZ\}.
\]

Passing through a chosen torus-fixed point is the vanishing of the coefficient of the corresponding vertex monomial.
The nondegeneracy of the quadratic part is the local node condition of the preceding lemma.

## The nodal K3 cover and the Coble quotient {#sec-cover-quotient}

Let $X^\sharp=\{z^2=f(x,y)\}\too Y$.

Then $X^\sharp$ has an $A_1$-singularity over $p$.
The involutions

\[
\iota_{\mathrm{dP}}(x,y,z)=(x,y,-z),
\qquad
\iota_{\Co}(x,y,z)=(-x,-y,-z)
\]

commute.
The first is the del Pezzo deck involution.
The second fixes the $A_1$-point.

::: {.proposition #prop:local-quarter title="local Coble quotient"}
The quotient $X^\sharp/\iota_{\Co}$ has a singularity of type $\frac{1}{4}(1,1)$ at the image of the node.
:::

::: {.proof}

The node of the branch curve lifts to an $A_1$ singularity of the double cover, so
$$
X^\sharp_{\mathrm{an}}\cong\{xy-z^2=0\}\subseteq\bC^3
$$
at the preimage of the node.
The map $\bA^2_{u,v}\to\{xy-z^2=0\}$, $(u,v)\mapsto(u^2,v^2,uv)$, is surjective with fibres the orbits (@def:group-orbit) of $(u,v)\mapsto(-u,-v)$, so $\{xy-z^2=0\}\cong\bA^2_{u,v}/\{\pm1\}$.

The involution $\iota_{\Co}$ does not act here as the deck transformation $\iota_{\mathrm{dP}} = (x,y,-z)$ of the double cover, whose fixed locus through the node is the pair of branches $\{uv = 0\}$ of the branch curve, but as $(x,y,z)\mapsto(-x,-y,-z)$, which preserves $\{xy = z^2\}$ because $(-x)(-y) = (-z)^2$.
On $\bA^2_{u,v}$ this is $(u,v)\mapsto(iu,iv)$: the unique lift, since $z=uv$ must change sign while $x=u^2$ and $y=v^2$ are fixed, and $iu$ and $iv$ retain the correct squares.

Composing the two quotients gives $\bA^2/\mu_4$ acting by $(u,v)\mapsto(\zeta u,\zeta v)$ for $\zeta^4=1$, which is the cyclic quotient singularity $\frac14(1,1)$ of @def:coxeter-vinberg-diagram's notation for quotient weights.
So the quotient has a $\frac14(1,1)$ point at the image of the node, and that is the only singular point arising from the node because the action is free away from the origin of $\bA^2$.
:::

## Equivariant smoothing {#sec-equivariant-smoothing}

Vary the constant coefficient $a_{00}$ in a one-parameter family.
For $a_{00}\ne0$, the branch curve avoids the fixed point $p$, the K3 cover is smooth near the corresponding fiber, and the involution $\iota_{\Co}$ has no point over $p$.
If the branch curve avoids all four $\tau$-fixed points, then the same fixed-point calculation shows that $\iota_{\Co}$ is fixed-point free.
Its quotient is an Enriques surface.

::: {.proposition #prop:explicit-smoothing title="explicit Coble-to-Enriques smoothing"}
The invariant $(4,4)$ family obtained by varying $a_{00}$ gives an explicit equivariant smoothing of the singular Coble quotient (@def:singular-coble) to Enriques quotients.
:::

::: {.proof}

By @prop:local-quarter the singular quotient is $\bA^2/\mu_4$ of type $\frac14(1,1)$ at the image of the node, and the smoothing is the family obtained by restoring the constant term killed there.
For $a_{00}\ne0$ the branch curve misses the four $\tau$-fixed points, so the K3 cover is smooth over the corresponding fibre and the involution $\iota_{\Co}$ acts on it without fixed points; a fixed-point-free involution on a K3 surface is Enriques by definition, so the quotient is Enriques and the fibre is smooth.
Varying $a_{00}$ through $0$ gives a one-parameter family whose general fibre is that quotient and whose special fibre is the singular one, which is a smoothing, and the involution acts on the whole family, which is the equivariance.
:::

## Dimension and coverage {#sec-projective-coverage}

The projective invariant linear system has dimension $12$.
Imposing $a_{00}=0$ gives a hyperplane, and the connected centralizer of $\tau$ in $\Aut(Y)$ has dimension $2$.
Thus the expected moduli dimension is $12-1-2=9$.

The finite symmetry group permutes the four fixed points.

::: {.problem #prob:projective-coverage title="Which degree-two Coble data admit the direct invariant $(4,4)$ presentation?"}

Research: [research#665](https://github.com/dzackgarza/research/issues/665).

Given a generic degree-two Coble pair, how can one reconstruct the quadric, its involution $\tau$, and the branch curve from the pair? Do the resulting presentations, with isomorphisms in the full centralizer of $\tau$, give an equivalence from the quotient of the open nodal invariant $(4,4)$ locus to the direct moduli stack? The direct one-node construction misses every root divisor of $T_\Co$ (@thm:direct-period-misses-root-walls). Which points of the classical polarized period image $D_{\mathrm{cl}}/H$ of @lem:d2-degree-two-base admit this presentation?
:::

::: {.theorem #thm:one-node-44-wider-coverage-fails title="The one-node $(4,4)$ presentation does not cover the wider smooth locus"}
Work over $\bC$. Let
$$
Z_T=\bigcup_{\substack{\delta\in T_\Co\\\delta^2=-2}}
  (\delta^\perp\cap D^+),\qquad
\Gamma=R_{\mathrm{gent}}\cap\Orth^+(T_\Co),
$$
and let $\mathcal P_{\mathrm{dir}}\subset D^+$ be the periods of full integral markings of resolved one-node invariant $(4,4)$ tuples that carry the four labels to the standard model. Write $F$ for the forgetful construction from these tuples to their objects in the wider smooth nef-degree-two cover stack $\mathcal K_2^{\mathrm{an}}$ of @lem:d2-degree-two-base. There is a primitive vector $t\in T_\Co$ with $t^2=-4$ such that $W_t=t^\perp\cap D^+$ has the following properties.

1. $\mathcal P_{\mathrm{dir}}\cap W_t=\varnothing$.
2. $W_t\setminus Z_T$ is dense and open in $W_t$. Every $\Gamma$-orbit in it is the period of an actual object of $\mathcal K_2^{\mathrm{an}}$, and none of those objects is isomorphic, as a polarized Coble cover, to the underlying object of a one-node $(4,4)$ tuple.
3. Consequently $F$ is not essentially surjective, and the direct one-node period map is not onto $(D^+\setminus Z_T)/\Gamma$. In particular, the forgetful comparison cannot be an equivalence with the whole wider smooth stack or use its whole smooth period open.
4. The obstruction is special rather than generic. There is a nonempty Zariski-open subset $U$ of the relevant arithmetic period component such that every intrinsic smooth polarized object with period in $U$ is isomorphic to the underlying object of a one-node $(4,4)$ tuple. This pointwise assertion is compatible with (3) and asserts no equivalence of stacks or universal family over $U$.
:::

::: {.proof}
- **<1>1.** Construct an integral mixed root. Use the standard marked gluing of @prop:coble-enriques-ambient-isometry and @prop:coble-block-compatibility. In the $U(2)$ summand of $S_\Co$, let $e,f$ be isotropic with $e\cdot f=2$, and let $e',f'$ be such a basis in the $U(2)$ summand of $T_\Co$. Put
  $$
  H=e+f,\qquad s=e-f,\qquad t=e'-f',\qquad A=2H-\alpha.
  $$
  Here $\alpha$ is the additional $(-2)$-summand of $S_\Co$, orthogonal to the displayed $U(2)$. Thus $H^2=4$, $s^2=t^2=-4$, $t$ is primitive, and $H\cdot s=H\cdot t=\alpha\cdot s=\alpha\cdot t=0$. Each $U(2)$ discriminant block has exactly one class of quadratic value $1$ in $\bQ/2\bZ$: on the source it is $[s/2]=[H/2]$, and on the anti-invariant side it is $[t/2]=[(e'+f')/2]$. The block-compatible anti-isometry therefore identifies these two classes, so
  $$
  r:=\frac{s+t}{2}\in L_{K3},\qquad r^2=-2,\qquad
  H\cdot r=\alpha\cdot r=A\cdot r=0.
  $$
  Since $s$ is orthogonal to every anti-invariant period, $r^\perp\cap D^+=W_t$. The exact block computation is `research/669-coble-projective-coverage/checks/d7_compute.py`, with its transcript `d7_compute.out`; the displayed orthogonality to the additional $(-2)$-summand then gives $A\cdot r=0$.

- **<1>2.** Exclude every direct period from $W_t$. On a one-node model @prop:one-node-period-image identifies
  $$
  A=2H-\alpha=\widehat\pi^*(-K_{\widehat Y}),
  $$
  where $\widehat\pi$ is finite and $\widehat Y$ is the degree-seven del Pezzo obtained by blowing up $\bP^1\times\bP^1$ at the node. Hence $A$ is genuinely ample, not merely numerically nef. If $x\in\mathcal P_{\mathrm{dir}}\cap W_t$, then $r$ is orthogonal to $x$ and is algebraic on the corresponding marked K3 surface. Riemann--Roch gives
  $$
  h^0(r)+h^0(-r)=h^1(r)+\frac{r^2}{2}+2\ge1,
  $$
  so one of $r,-r$ is effective. Its intersection with the ample class $A$ would be positive, contradicting $A\cdot r=0$.

- **<1>3.** Realize the missing wider smooth objects. For any $(-2)$-root $\delta\in T_\Co$, equality $\delta^\perp\cap W_t=W_t$ would imply $\delta\in\bQ t\cap T_\Co=\bZ t$, impossible because $\delta^2=-2$ while $t^2=-4$. Thus every intersection $\delta^\perp\cap W_t$ is a proper closed analytic subset of $W_t$. Local finiteness and the Baire theorem make $W_t\setminus Z_T$ dense and open. @lem:d2-degree-two-base(2) realizes every $\Gamma$-orbit in it by an actual wider smooth polarized Coble cover with the prescribed integral ramification and numerical-polarization labels. Its proof applies Alexeev--Engel--Han Lemma 2.7(1) with both required inputs: avoidance of $Z_T$ and an invariant ample class.

  The common group is not a chamber-preserving subgroup. @prop:coble-cong-point-stabilizer(1) identifies $R_{\mathrm{gent}}$ with $\Gamma^{\mathrm{cong}}_{\Co,2}$; @thm:B25 then identifies $\Gamma$ with the restriction image of the ambient isometries preserving the four labels, so re-marking a direct tuple by such an isometry leaves its period in $\mathcal P_{\mathrm{dir}}$. This is precisely the $\Gamma$-invariance of $\mathcal P_{\mathrm{dir}}$, not an assertion that $W_t$ is $\Gamma$-invariant. If an object realized over $x\in W_t\setminus Z_T$ were isomorphic to $F(b)$, its period orbit would belong to $\mathcal P_{\mathrm{dir}}/\Gamma$. Choosing the representative of that same orbit over $x$ would then put $x$ in $\mathcal P_{\mathrm{dir}}\cap W_t$, contrary to <1>2. This proves (2), and (3) follows immediately.

- **<1>4.** Retain general-point coverage. @prop:one-node-period-image(2) supplies a nonempty Zariski-open subset of the direct period component. Every direct period avoids $Z_T$ by the same effective-root argument used in @thm:coble-period-surjectivity. If an intrinsic smooth polarized object has period in that open subset, choose a direct tuple with the same period after the common-group identification. @thm:coble-degree-two-torelli applies to these two actual nef-degree-two covers and gives the stated isomorphism respecting the covers and numerical classes. This proves (4), without making a claim about isomorphism sheaves or a universal family.
:::

::: {.remark #rmk:one-node-44-wider-coverage-scope title="Scope of the coverage obstruction"}
@thm:one-node-44-wider-coverage-fails leaves the smaller classical locus and the essential fibres of @prob:projective-coverage open: it does not assert that $W_t$ meets $D_{\mathrm{cl}}$. It does not refute the arithmetic normalization map $D^+/\Gamma\to\Delta_2$, a direct comparison on its actual image, or the normalized arithmetic Heegner restriction theorem. Neither does it concern a KSBA boundary point or supply a cusp-245 degeneration, a regular modified Enriques action, conductor or discrepancy data, stable contractions, Type II/III realization, or a resolved/contracted comparison.
:::

## Computations {#sec-computational-record}

### Explicit invariant branch curve {#sec-explicit-curve}

::: {.example #ex:one-node-branch-curve title="an invariant $(4,4)$ curve with one node"}
On the affine chart $x_0=y_0=1$ of $Y$, let

\[
\begin{aligned}
f(x,y)={}&29x^4y^4+23x^4y^2+19x^4
 +17x^3y^3+13x^3y\\
&+11x^2y^4+7x^2y^2+x^2
 +5xy^3+xy+3y^4+2y^2.
\end{aligned}
\]

Each monomial of $f$ has exponents at most $4$ in each variable and even total degree, so $f$ is a $\tau$-invariant section of $\mathcal O_Y(4,4)$.
The constant term of $f$ is $0$, and its quadratic part $x^2+xy+2y^2$ has discriminant $1-8=-7\ne0$.
So by @lem:node-condition the curve $B=(f=0)$ has an ordinary node at the $\tau$-fixed point $p=(0,0)$.

On the chart $(x,y)$ the ideal $(f,\partial_xf,\partial_yf)$ has reduced lexicographic Gröbner basis $\{x,y\}$.
On each of the other three standard affine charts of $Y=\bP^1\times\bP^1$, the ideal of the dehomogenized equation and its two partial derivatives has Gröbner basis $\{1\}$.
So $p$ is the only singular point of $B$.

Smoothness away from $p$ is a Zariski-open condition on the irreducible linear system of invariant curves through $p$, and $B$ satisfies it.
So a general invariant curve with an ordinary node at $p$ is smooth away from $p$.
:::
