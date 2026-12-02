---
title: "Degree-2 Coble Surfaces and the Coble Heegner Divisor"
subtitle: "A mathematical research report on the established framework, precise constructions, open comparison problems, and proof strategies"
author: "Working research report"
date: "2026-07-23"
lang: en
toc: true
toc-depth: 4
number-sections: true
link-citations: true
citeproc: true
crossrefYaml: pandoc-crossref.yaml
header-includes:
  - |
    \usepackage{amsmath,amssymb,amsthm,mathtools}
    \usepackage{tikz-cd}
    \usepackage{booktabs,longtable}
    \newtheorem{theorem}{Theorem}[section]
    \newtheorem{proposition}[theorem]{Proposition}
    \newtheorem{lemma}[theorem]{Lemma}
    \newtheorem{corollary}[theorem]{Corollary}
    \theoremstyle{definition}
    \newtheorem{definition}[theorem]{Definition}
    \newtheorem{construction}[theorem]{Construction}
    \newtheorem{problem}[theorem]{Problem}
    \theoremstyle{remark}
    \newtheorem{remark}[theorem]{Remark}
    \newtheorem{warning}[theorem]{Warning}
---

# Degree-2 Coble surfaces and the Coble Heegner divisor {#sec-coble-heegner-report}

## Introduction {#sec-introduction}

### Central compactification problem {#sec-central-problem}

Let $T_{\mathrm{En}} \cong U\oplus U(2)\oplus E_8(2)$ be the Enriques anti-invariant lattice in the AEGS degree-$2$ construction, and let $\alpha\in T_{\mathrm{En}}$ be a primitive vector with $\alpha^2=-2$.
The hyperplane $\bD(T_{\mathrm{En}})\intersect\alpha^\perp$ is the period domain of the Coble Heegner locus.
The final problem is to identify the normalization of the KSBA closure of that locus as an explicit semitoroidal compactification, including the arithmetic group, all Baily--Borel cusps, the cusp reflection chambers, the integral-affine and dlt models, the relevant semifans, and the toroidal versus strictly semitoroidal locus.

### Principal distinction between the two strategies {#sec-two-strategies}

There are two conceptually different ways to organize the proof.

1. **Heegner-restriction strategy.** Begin with the AEGS Enriques moduli problem and regard the Coble locus as the normalization of a fixed $(-2)$-Heegner component.
   The principal new work is to justify passage to arithmetic quotients, normalize the boundary restriction, solve the cusp lifting problem, identify the restricted semifans, and prove that the resulting KSBA family loses no moduli.

2. **Autonomous Coble strategy.** Define a direct moduli problem of K3 covers with a Coble involution, a commuting del Pezzo involution, a degree-$4$ class, and a distinguished exceptional root.
   Reproduce direct analogues of the AEGS period, cusp, Vinberg, integral-affine, dlt, recognizable-divisor, and semitoroidal theorems.
   Only after this independent theory is complete does one prove that it agrees with the Enriques Heegner construction.

The second strategy avoids using the Enriques compactification as a black box, but it creates a separate comparison theorem at the end.

The del Pezzo involution of the second strategy is an involution of the surface.
On the covers of the direct projective construction it exists and commutes with the Coble involution (@prop:tuple-of-the-construction).
On the covers of [@DK13, section 3], the isometry of $H^2(X,\ZZ)$ defined by the two isotropic summands of the polarization is not the action of an automorphism in the marking of the construction (@cor:no-del-pezzo-involution-coble-cover).

The first strategy uses more existing geometry, but it requires careful normalization and monodromy arguments that cannot be replaced by the phrase “restrict the semifan.”

## Terminology, notation, and standard background {#sec-terminology}

### General conventions {#sec-general-conventions}

The ground field is $\bC$.
All lattices are free abelian groups of finite rank equipped with a nondegenerate symmetric bilinear form.
The K3 lattice is $L_{K3}=II_{3,19}\cong U^3\oplus E_8^2$, where $E_8$ is negative definite.
If $M$ is a lattice, then $M(n)$ denotes the same abelian group with its bilinear form multiplied by $n$.
The orthogonal group preserving a chosen component of the positive cone is denoted $O^+(M)$.

For an even lattice $M$, its discriminant group and discriminant quadratic form are $A_M=M^*/M$ and $q_M:A_M\too \bQ/2\bZ$.

A primitive embedding is an embedding whose cokernel is torsion free.
The classification and gluing theory of even $2$-elementary lattices are used in the sense of Nikulin [@Nik80].

### Surface singularities and covers {#sec-surface-terminology}

A **rational double point** or **ADE singularity** is a Du Val surface singularity.
An **$A_1$-singularity** is analytically $\{xy-z^2=0\}\subset\bA^3$.

The cyclic quotient singularity

\[
\frac{1}{4}(1,1)
  =\bA^2_{u,v}/\mu_4,
\qquad
\zeta\cdot(u,v)=(\zeta u,\zeta v),
\]

has quotient group of order $4$ and canonical index $2$.
Its canonical index-one cover is the $A_1$-singularity $\bA^2/\{\pm1\}$, not the smooth plane.
The smooth plane is the canonical degree-$4$ quasi-\'etale cover.

A normal surface is $R_1$ and $S_2$.
In particular, the $\frac{1}{4}(1,1)$-singularity is normal.
Nonnormal surfaces can nevertheless occur at the KSBA boundary through conductor self-gluings; this phenomenon is logically separate from the local quotient singularity.

The terms **index-one cover**, **reflexive power**, **deminormal**, **semi-log-canonical**, and **divisorially log terminal** are used in the standard MMP sense [@KM98; @Kol23a; @Stacks].
In particular, an slc pair is tested by requiring the normalized pair with conductor to be log canonical, not klt.

### K3, Enriques, and Coble terminology {#sec-surface-classes}

A K3 surface is a smooth projective surface $X$ with $K_X\sim0$ and $H^1(X,\mathcal O_X)=0$.
An Enriques surface is a smooth projective surface $Z$ with $2K_Z\sim0$, $K_Z\not\sim0$, and $q(Z)=0$; see [@CD89; @CDL25].

The word **Coble surface** is used in two closely related senses in the literature.
To remove ambiguity, this report uses the following notation.

::: {.definition #def:singular-coble title="singular Coble quotient" defines="singular Coble quotient"}
A *singular Coble quotient* is a normal rational surface $V^\sharp$ obtained as the quotient of a K3 surface $X^\sharp$ with one $A_1$-singularity by a nonsymplectic involution that fixes the singular point and is otherwise free in codimension one.
The quotient has one singularity of type $\frac{1}{4}(1,1)$.
:::

::: {.definition #def:resolved-coble title="resolved Coble surface" defines="resolved Coble surface; $\wV$"}
The *resolved Coble surface* (@def:coble-surface) $\wV$ is the minimal resolution (@def:minimal-resolution-of-surface-singularity) of $V^\sharp$.
It is a smooth rational surface satisfying

\[
|-K_{\wV}|=\varnothing,
\qquad
|-2K_{\wV}|\ne\varnothing
\]

on the classical one-node locus.
:::

The smooth one-boundary Coble class and the classical locus are distinct: in the terminology of @rmk:coble-class-smooth-antinbicanonical, the latter consists of those surfaces admitting a plane presentation by ten distinct nodes. That additional condition is not part of the preceding singular-quotient definition.
The singular quotient is the natural $K$-trivial object for the small-coefficient KSBA problem.

### Polarizations {#sec-polarization-terminology}

A **quasipolarization** is a nef and big line bundle.
A polarization is ample.
In the Coble setting, the natural class on $\wV$ is orthogonal to the anti-bicanonical $(-4)$-curve and is therefore not ample.
It becomes ample after contracting the complete null locus.

### Period domains and Heegner divisors {#sec-period-terminology}

For a lattice $T$ of signature $(2,n)$, a connected type-IV domain is

\[
\bD(T)
 =\left\{
 [\omega]\in\bP(T\otimes_\ZZ\bC)
 : (\omega,\omega)=0,
   (\omega,\overline\omega)>0
 \right\}^{+}.
\]

If $\Gamma\subset O^+(T)$ is arithmetic, the quotient $\Gamma\backslash\bD(T)$ is a quasi-projective orthogonal modular variety.
For a negative vector $r\in T$, the image of $\bD(T)\intersect r^\perp$ is a **Heegner divisor** or arrangement divisor.
See [@BB66; @Loo02] for the compactification theory and [@Nik80; @Nam85] for the relevant Enriques lattice geometry.

A primitive isotropic line in $T$ determines a zero-dimensional Baily--Borel boundary component, called a **$0$-cusp**. A primitive isotropic plane determines a one-dimensional boundary component, called a **$1$-cusp**. The arithmetic orbit, not merely the rational isotropic subspace, is part of the cusp datum.

### Reflection theory {#sec-reflection-terminology}

Let $M$ be hyperbolic.
For a negative vector $r\in M$, the reflection is

\[
w_r(x)=x-\frac{2(x,r)}{r^2}r.
\]

The vector $r$ is a **root** if $w_r\in O(M)$; equivalently, $2\divisibility(r)\in r^2\bZ$.

A **Coxeter chamber** is a fundamental chamber for a reflection group acting on the positive cone.
Its codimension-one walls are perpendicular to simple roots.
A maximal parabolic subdiagram determines an isotropic ray and hence a Type II direction.
An elliptic subdiagram determines a Type III cone.
The terminology and algorithms are those of Vinberg [@Vin72; @Vin75].

### Degenerations and integral-affine structures {#sec-degeneration-terminology}

A **Kulikov model** is a semistable $K$-trivial model of a degeneration of K3 surfaces [@Kul77; @PP81].
Type II degenerations have dual complex a segment; Type III degenerations have dual complex a $2$-sphere.
Type III dual complexes carry canonical integral-affine structures with singularities [@Eng18; @EF21; @GHK15a].

A **divisor model** is a Kulikov or dlt model carrying a nef extension of the distinguished divisor.
Its integral-affine polarization is a weighted balanced graph on the dual complex [@ABE22; @AE22].
A **visible curve** is a curve class represented by a path joining affine singularities with parallel monodromy.
Collapsing such a path can merge two $I_1$ affine singularities into an $I_2$ singularity.

### KSBA and semitoroidal compactifications {#sec-compactification-terminology}

A KSBA stable pair $(X,B)$ is a projective deminormal pair such that $(X,B)$ is slc and $K_X+B$ is ample and $\bQ$-Cartier [@Kol23a].
For small-coefficient polarized Calabi--Yau pairs, boundedness and independence of sufficiently small $\epsilon$ are used in the form of [@KX20; @Bir23].

A toroidal compactification is defined by compatible rational polyhedral fans at the rational boundary components.
A semitoroidal compactification is defined by compatible semifans; cones may have infinitely many rational generators [@Loo02; @AE23].
A generalized Coxeter semifan is obtained from a Coxeter fan by removing the walls generated entirely by roots that do not occur in the stable-pair combinatorics [@AET23; @AEGS25].

## The AEGS framework {#sec-aegs-framework}

### The projective Klein-four diagram {#sec-aegs-projective}

Let $Y=\bP^1\cross\bP^1$ and $\tau(x,y)=(-x,-y)$ on the dense torus.
Let $B\in|-2K_Y|=|\mathcal O_Y(4,4)|$ be $\tau$-invariant, with at worst ADE singularities, and assume that $B$ avoids the four fixed points of $\tau$.
The double cover $\pi:X\too Y$ branched along $B$ is a K3 surface with at worst ADE singularities.
Writing $X$ as $z^2+f(x,y)=0$, one has three commuting involutions

\[
\iota_{\mathrm{dP}}(x,y,z)=(x,y,-z),
\]

\[
\iota_{\mathrm{En}}(x,y,z)=(-x,-y,-z),
\]

\[
\iota_{\mathrm{Nik}}(x,y,z)=(-x,-y,z)
  =\iota_{\mathrm{dP}}\iota_{\mathrm{En}}.
\]

The first two are nonsymplectic and the product is symplectic.
The quotient $Z=X/\iota_{\mathrm{En}}$ is generically Enriques, while $X/\iota_{\mathrm{Nik}}$ is a K3 surface with eight $A_1$ singularities.
The ramification divisor used in the AEGS stable-pair problem is the ramification of the **del Pezzo involution**, not the fixed locus of the Enriques involution.

### Lattice conventions of AEGS {#sec-aegs-lattices}

The involutions act on $L_{K3}=U^3\oplus E_8^2$ with eigenspaces

\[
S_{\mathrm{dP}}\cong U(2),
\qquad
T_{\mathrm{dP}}\cong U\oplus U(2)\oplus E_8^2,
\]

\[
S_{\mathrm{En}}\cong U(2)\oplus E_8(2),
\qquad
T_{\mathrm{En}}\cong U\oplus U(2)\oplus E_8(2).
\]

The degree-$4$ K3 polarization is a vector $H\in S_{\mathrm{dP}}\subset S_{\mathrm{En}}$ with $H^2=4$.

::: {.theorem #thm:aegs-rigidity title="AEGS embedding rigidity"}
The primitive embedding (@def:primitive-embedding) chain

\[
T_{\mathrm{En}}\embeds T_{\mathrm{dP}}
  \embeds L_{K3}
\]

is unique up to $O(L_{K3})$.
:::

::: {.proof}

This is [@AEGS25, Lem. 2.4].

Uniqueness up to $O(L_{K3})$ means that every embedding of $T_{\mathrm{En}}$ into $L_{K3}$ extending the chosen one differs by an isometry of $L_{K3}$, so no construction built from the chain can depend on a choice of primitive (@def:primitive-embedding) complement.
:::

### AEGS arithmetic groups and period maps {#sec-aegs-groups}

AEGS define

\[
\Gamma_{\mathrm{En},2}
 =\im\left(
   \{g\in O(L_{K3}):gI_{\mathrm{En}}=I_{\mathrm{En}}g,
                         \ g(H)=H\}
   \too O(T_{\mathrm{En}})
  \right).
\]

They prove that this is the stabilizer of the Enriques period subdomain inside the del Pezzo arithmetic quotient.
Consequently the period-domain inclusion gives a finite generically injective map $\mcf_{\mathrm{En},2} \too \mcf_{(2,2,0)}$.

The group definition is geometric: it is taken from the common K3 lattice, the involution, and the polarization.
This is the standard that any direct Coble group must meet.

::: {.proposition #prop:coble-and-unigonal-heegner-divisors title="The Coble divisor and the unigonal divisor"}
Let $\Gamma^K_{\mathrm{En}}=O(T_{\mathrm{En}})$, so that $\mcf_{(10,10,0)}=\bD(T_{\mathrm{En}})/\Gamma^K_{\mathrm{En}}$.

1. Up to $\Gamma^K_{\mathrm{En}}$ there is a unique $(-2)$-vector $\alpha\in T_{\mathrm{En}}$. The discriminant divisor $\Delta=\alpha^\perp\subset\bD(T_{\mathrm{En}})/\Gamma^K_{\mathrm{En}}$ parameterizes quotients of nodal K3 surfaces (@def:nodal-k3-surface) by an involution that fixes a node. These quotients are rational Coble surfaces (@def:coble-surface) with a $\frac{1}{4}(1,1)$ singularity.

2. There are two $\Gamma^K_{\mathrm{En}}$-orbits of $(-4)$-vectors $\beta\in T_{\mathrm{En}}$. The divisor of the vector with $\beta^\perp\cong\langle4\rangle\oplus U\oplus E_8(2)$ parameterizes nodal Enriques surfaces (@def:nodal-enriques-surface) (@def:enriques-surface). The divisor of the other orbit (@def:group-orbit) parameterizes the unigonal Enriques surfaces, which are double covers of $\bP(1,1,2)$.

3. On the unigonal Heegner divisor of $\mcf_{\mathrm{En},2}$, the projective diagram of @sec-aegs-projective is replaced by the diagram with $(Y,L)=(\bP(1,1,2),\mathcal O(4))$, a singular quadric.

Items 1 and 2 are [@AEGS25, §2.3]. Item 3 is [@AEGS25, §2.2].
:::

### The AEGS compactification theorem {#sec-aegs-main-theorem}

AEGS define stable pairs $(Z,\epsilon R_Z)$, where $R_Z$ is the divisorial ramification of the descended del Pezzo involution.
Their main theorem identifies the normalization of the KSBA closure with a semitoroidal compactification described by five explicit semifans.
The proof has the following indispensable stages.

1. classify the Baily--Borel cusps;

2. compute the reflective cusp lattices;

3. prove a root-folding theorem with a converse;

4. prove that chamber intersection gives a fundamental chamber;

5. lift the cusp involutions through the discriminant gluing to the full period lattice;

6. realize monodromy by integral-affine divisor models;

7. extend the involution algebraically;

8. take dlt quotients and the relative Proj;

9. identify the generalized Coxeter semifans; and

10. prove that the classifying map is finite and that no further coarsening occurs.

## Direct Coble geometry from invariant $(4,4)$ curves {#sec-projective-coble}

### The invariant linear system {#sec-invariant-system}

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

### Toric interpretation {#sec-coble-toric-model}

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

### The nodal K3 cover and the Coble quotient {#sec-cover-quotient}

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

### Equivariant smoothing {#sec-equivariant-smoothing}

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

### Dimension and coverage {#sec-projective-coverage}

The projective invariant linear system has dimension $12$.
Imposing $a_{00}=0$ gives a hyperplane, and the connected centralizer of $\tau$ in $\Aut(Y)$ has dimension $2$.
Thus the expected moduli dimension is $12-1-2=9$.

The finite symmetry group permutes the four fixed points.

::: {.problem #prob:projective-coverage title="Which degree-two Coble data admit the direct invariant $(4,4)$ presentation?"}
Given a generic degree-two Coble pair, how can one reconstruct the quadric, its involution $\tau$, and the branch curve from the pair? Do the resulting presentations, with isomorphisms in the full centralizer of $\tau$, give an equivalence from the quotient of the open nodal invariant $(4,4)$ locus to the direct moduli stack? The direct one-node construction misses every root divisor of $T_\Co$ (@thm:direct-period-misses-root-walls). Which points of the classical polarized period image $D_{\mathrm{cl}}/H$ of @lem:d2-degree-two-base admit this presentation?
:::

## Coble lattice conventions {#sec-coble-lattices}

### The orthogonal complement lattice {#sec-orthogonal-complement}

Write $T_{\mathrm{En}} \cong U\oplus E(2)$ and $E=U\oplus E_8$.

Choose a standard basis $e,f$ of the first copy of $U$, and define $\alpha=e-f$ and $\eta=e+f$.

Then $\alpha^2=-2$, $\eta^2=2$, and $(\alpha,\eta)=0$.

::: {.proposition #prop:coble-transcendental title="Coble anti-invariant lattice"}
The orthogonal complement of $\alpha$ in $T_{\mathrm{En}}$ is

\[
T_{\Co}
 :=\alpha^\perp_{T_{\mathrm{En}}}
 \cong \langle2\rangle\oplus U(2)\oplus E_8(2).
\]

It has signature $(2,9)$, rank $11$, discriminant group $(\bZ/2)^{11}$, and $2$-elementary invariant $\delta=1$.
Equivalently, $T_{\Co}\cong I_{2,9}(2)$.
:::

::: {.proof}

*The complement inside the first copy of $U$.*
Write the first summand $U=\bZ e\oplus\bZ f$ with $e^2=f^2=0$ and $e\cdot f=1$, and put $\alpha=e-f$, $\eta=e+f$.
Then
$$
\alpha^2=-2,\qquad \eta^2=2,\qquad \alpha\cdot\eta=(e-f)\cdot(e+f)=e^2-f^2+e\cdot f-f\cdot e=0,
$$
and $e=\tfrac12(\eta+\alpha)$, $f=\tfrac12(\eta-\alpha)$, so $\bZ\alpha\oplus\bZ\eta$ is the sublattice of $U$ of index (@def:index) $2$ with Gram matrix $\operatorname{diag}(-2,2)$.
An element $x=ae+bf$ satisfies $x\cdot\alpha=(ae+bf)\cdot(e-f)=-a+b$, so $x\in\alpha^{\perp}$ exactly when $a=b$, that is $\alpha^{\perp}\cap U=\bZ\eta=\langle2\rangle$.
Since $U=(\bZ\alpha\oplus\bZ\eta)\otimes$ nothing else in the summand, and $E(2)$ is orthogonal to $U$, the complement is
$$
T_{\Co}=\alpha^{\perp}_{T_{\mathrm{En}}}=\bZ\eta\oplus E(2)\cong\langle2\rangle\oplus U(2)\oplus E_8(2).
$$

*Rank and signature.*
$\langle2\rangle$ contributes $(1,0)$, $U(2)$ contributes $(1,1)$ because the isotropic (@def:orthogonal-complement) basis (@def:based-module) $e,f$ of $U$ survives the twist (@def:form-twist), and $E_8(2)$ is negative definite (@def:definiteness) of rank $8$; by @def:signature signatures add over an orthogonal sum of nondegenerate (@def:polarization) summands, so $\signature(T_{\Co})=(2,1+8)=(2,9)$ and the rank is $1+2+8=11$.

*Discriminant group.*
Each summand has determinant a power of $2$, so $T_{\Co}$ is integral and its discriminant is a $2$-group; by @prop:discriminant-orthogonal-sum the discriminant of an orthogonal sum is the orthogonal sum of the discriminants, and here
$$
\abs{A_{\langle2\rangle}}=2,\qquad \abs{A_{U(2)}}=4=2^2,\qquad \abs{A_{E_8(2)}}=2^8,
$$
the first because $\langle2\rangle$ is rank one with Gram $(2)$, the second because $\det U(2)=(-2)^2=4$, the third because $\det E_8=1$ makes $\det E_8(2)=2^8$.
So $\abs{A_{T_{\Co}}}=2^{1+2+8}=2^{11}$, and since $2T_{\Co}^{\#}\subseteq T_{\Co}$ the group is $(\bZ/2)^{11}$.

*The invariant $\delta$.*
By @def:two-elementary-isotropic-types and the criterion of @thm:two-elementary-classification, $\delta(T_{\Co})=0$ exactly when the quadratic form $q_L$ takes values in $\bZ/2\bZ\subseteq\bQ/2\bZ$.
For the $\langle2\rangle$ summand with generator $\eta$ of square $2$, the dual vector is $\eta/2$ and
$$
q(\eta/2)=\tfrac{1}{4}\,\eta^2=\tfrac12.
$$
For $\delta$ one has $\delta(T_{\Co}) = 0$ exactly when the image of $q$ lies in $\bZ/2\bZ\subseteq\bQ/2\bZ$, and in that quotient the canonical $\bZ/2\bZ$ is $\set{[0], [1]}$. The $\langle2\rangle$ summand gives $q(\eta/2) = [\tfrac12]$, and $[\tfrac12]\ne[0]$ and $[\tfrac12]\ne[1]$ in $\bQ/2\bZ$, so it alone gives $\delta = 1$. The $U(2)$ summand gives $q\bigl((e+f)/2\bigr) = \tfrac14(e+f)^2 = 1$, i.e. the class $[1]$, which lies in $\bZ/2\bZ$ and so does not change the verdict. Hence $\delta(T_{\Co})=1$.

Finally $T_{\Co}$ is even: every vector of $\langle2\rangle\perp U(2)\perp E_8(2)$ has even square, $\eta^2 = 2$ being even in $\bZ$. An even $2$-elementary lattice of rank $11$ with $A=(\bZ/2)^{11}$ and $\delta=1$ is unique, and this one is $I_{2,9}(2)$ in the notation of @sec-unimodular-lattice-classification.
:::

### The invariant lattice and the composite involution $I_{\Co}=w_\alpha I_{\mathrm{En}}$ {#sec-coble-involution}

Let $I_{\mathrm{En}}$ be the Enriques involution on the K3 lattice, acting as $+1$ on $S_{\mathrm{En}}$ and as $-1$ on $T_{\mathrm{En}}$.
Let $w_\alpha$ be the reflection in the root $\alpha$.

::: {.construction #cons:coble-involution title="The composite involution $I_{\Co}=w_\alpha I_{\mathrm{En}}$" defines="$I_{\Co}$"}
Define

\[
I_{\Co}:=w_\alpha I_{\mathrm{En}}.
\]
:::

Since $I_{\mathrm{En}}(\alpha)=-\alpha$, the two factors commute.

::: {.proposition #prop:coble-eigenspaces title="Eigenspaces of the composite involution $I_{\Co}$"}
One has

\[
L_{K3}^{I_{\Co}=1}
  =S_{\mathrm{En}}\oplus\bZ\alpha
  \cong U(2)\oplus E_8(2)\oplus\langle-2\rangle,
\]

and

\[
L_{K3}^{I_{\Co}=-1}
  =\alpha^\perp_{T_{\mathrm{En}}}
  =T_{\Co}.
\]

Thus the invariant lattice (@def:invariant_coinvariant_lattices) is

\[
S_{\Co}
 \cong U(2)\oplus E_8(2)\oplus\langle-2\rangle
 \cong I_{1,10}(2).
\]
:::

::: {.proof}

*The eigenspaces over* $\bQ$. The involution $I_{\mathrm{En}}$ acts as $+1$ on $S_{\mathrm{En}}$ and as $-1$ on $T_{\mathrm{En}}$, and $w_\alpha$ fixes $\alpha^\perp$ and sends $\alpha\mapsto-\alpha$, so over $\bQ$ the composite $I_\Co = w_\alpha I_{\mathrm{En}}$ acts as $+1$ on $S_{\mathrm{En}}\oplus\bZ\alpha$ and as $-1$ on $\alpha^{\perp T_{\mathrm{En}}} = T_\Co$.

*The gluing, and the extension of the factors.* $S_\En\oplus T_\En\subseteq\lkt$ has index (@def:index) $2^{10}$ with the full graph gluing of its two discriminant forms; $I_\En$ acts trivially on $A_{S_\En}\oplus A_{T_\En}$ because the forms are $2$-elementary and $-\id$ is the identity there, so the gluing subgroup is preserved and $I_\En$ extends to an integral isometry of $\lkt$. And $w_\alpha(x) = x+(x\cdot\alpha)\alpha$ is integral on $\lkt$ because $x\cdot\alpha\in\bZ$ for $x\in\lkt$. Hence $I_\Co = w_\alpha I_\En\in\Orth(\lkt)$.

*The invariant lattice.* Write $y\in\lkt^{I_\Co}$ as $y = y_S+y_T$ over $\bQ$ with $y_S\in S_\En^\#$ and $y_T\in T_\En^\#$, possible because $S_\En$ is primitive (@def:primitive-embedding). Then
$$I_\Co y = y_S - w_\alpha(y_T) = y_S - y_T - (y_T\cdot\alpha)\,\alpha,$$
so $y = I_\Co y$ forces $2y_T = -(y_T\cdot\alpha)\alpha$. Writing $y_T = q\alpha + r$ with $r$ in the $\alpha$-orthogonal part of $T_\En^\#$ gives $2r = 0$ and hence $r = 0$, so $y_T = q\alpha$; and testing $q\alpha\in T_\En^\#$ against the generator $e$ of the summand $U$ of $T_\En$ gives $q\,(\alpha\cdot e) = -q\in\bZ$, so $q\in\bZ$. Therefore
$$L_{K3}^{I_\Co = 1} = S_\En\oplus\bZ\alpha,$$
and the $(-1)$-eigenspace is $T_\Co$ by the same computation with the sign reversed.

*The type.* The summands $S_\En\cong U(2)\oplus E_8(2)$ and $\bZ\alpha\cong\langle-2\rangle$ are orthogonal, so the invariant lattice is $U(2)\oplus E_8(2)\oplus\langle-2\rangle$, of signature (@def:signature) $(1,\ 1+8+1) = (1,10)$ (summing to the rank $11$), determinant $(-2)\det S_\En = 2048$ and discriminant group $(\bZ/2)^{11}$: the even (@def:even-lattice) $2$-elementary lattice $I_{1,10}(2)$. The invariant lattice and $T_\Co$ are mutually orthogonal complements in $\lkt$ of ranks $11+11 = 22$, and $S_\Co\oplus T_\Co$ has index $2^{11}$ there.

:::

::: {.example #ex:roots-of-t-en-outside-u title="roots of $T_\En$ outside $U$"}
Let $e,f$ be the isotropic basis of the summand $U$ of $T_\En = U\oplus U(2)\oplus E_8(2)$, with $e\cdot f = 1$, so that $\alpha = e-f$.
Since $E_8$ is negative definite, the vectors of square $-4$ in $E_8(2)$ are the $240$ roots of $E_8$.
For each such $v$ the vector $\beta = (e+f)+v$ has $\beta^2 = 2-4 = -2$, and $\beta\notin U$.
So $T_\En$ has vectors of square $-2$ outside $U$, and @cons:coble-involution depends on the choice of $\alpha$.
:::

::: {.proposition #qst:coble-involution-conjugacy title="Conjugacy of the composite involutions"}
For every $\beta\in T_\En$ with $\beta^2=-2$, the pair $(I_\En,w_\beta I_\En)$ is conjugate to $(I_\En,w_\alpha I_\En)$ by an integral isometry of $\lkt$ commuting with $I_\En$.
:::

::: {.proof}
By @thm:coble-root-orbit-uniqueness-published, there is $g\in\gent$ carrying $\beta$ to $\alpha$. By the definition of $\gent$ as the restriction image of the degree-two K3-lattice centralizer, verified in @prop:sterk-group-identification, lift $g$ to $\widetilde g\in\Orth(\lkt)$ commuting with $I_\En$. Reflections commute with transport by an isometry: $\widetilde g w_\beta\widetilde g^{-1}=w_{\widetilde g\beta}=w_\alpha$. Consequently $\widetilde g(w_\beta I_\En)\widetilde g^{-1}=w_\alpha I_\En$, while $\widetilde gI_\En\widetilde g^{-1}=I_\En$. This is an integral conjugacy of the specified pair, not an assertion that either involution is geometrically realized on every K3 surface with that cohomology marking.
:::

### The local geometric meaning of the root {#sec-root-geometry}

Let $\wX\too X^\sharp$ be the minimal resolution of the $A_1$-point, and let $E\subset\wX$ be the exceptional $(-2)$-curve.
In the explicit local model, the lift of $\iota_{\Co}$ fixes $E$ pointwise, while the lift of $\iota_{\mathrm{dP}}$ acts nontrivially on $E$ with two fixed points.
The cohomology class $[E]$ is the geometric realization of $\alpha$ after a choice of marking.

The involution $I_{\Co}$ is therefore the expected cohomological involution on the resolved cover.
Turning this expectation into a global statement in families requires a simultaneous resolution and a rigidity theorem; see @sec-labeled-lattice-data.

### Labeled lattice data {#sec-labeled-lattice-data}

The abstract isomorphism type of $T_{\Co}$ does not determine the geometric moduli problem.
The relevant datum is a labeled tuple

\[
\mathfrak L_{\Co,2}
 =\bigl(
 L_{K3},
 I_{\Co},
 I_{\mathrm{dP}},
 H,
 \alpha,
 \mcc
 \bigr),
\]

where

- $I_{\Co}$ and $I_{\mathrm{dP}}$ are commuting nonsymplectic involutions;

- $H^2=4$ is fixed by both involutions;

- $\alpha^2=-2$, $H\cdot\alpha=0$, and $\alpha$ is fixed by $I_{\Co}$;

- $\mcc$ is the chosen positive/nef chamber in which $\alpha$ is effective and $H$ is nef and big;

- the product $I_{\Co}I_{\mathrm{dP}}$ has the required symplectic character.

::: {.remark #prob:coble-rigidity title="The original labelled rigidity assertion and its counterexamples"}
The assertion that any two tuples $\mathfrak L_{\Co,2}$ arising from the direct projective construction are conjugate by an element of $O(L_{K3})$ preserving the labels, the degree-$4$ class, the effective root, and the chosen chamber is false. On the one-node locus the chamber-free labels are conjugate by @thm:a21-labels, but @thm:chamber-clause-fails gives two actual one-node members for which no label-preserving isometry identifies their chambers. Independently, @prop:node-count-invariant proves that the invariant rank of $I_{\mathrm{dP}}$ is $k+2$, and exhibits both one-node and two-node members, so their tuples cannot be conjugate even after omitting the chamber. These decide the original quantifiers; the uniform group used in @thm:B25 is the chamber-free labelled group, not the varying memberwise chamber subgroup of @thm:chamber-subscript-image.
:::

This is stronger than uniqueness of a primitive embedding of $S_{\Co}$ into $L_{K3}$.
It is the Coble analogue of the AEGS embedding-rigidity lemma and is needed before any direct period quotient can be declared coordinate independent.

The tuple of the direct projective construction is @prop:tuple-of-the-construction.

The problem above is **false as stated**, and it fails in two independent ways, both decided here rather than deferred.
On the one-node locus the labels, the degree-$4$ class and the root are conjugate (@thm:a21-labels), and the chamber clause nevertheless fails: @thm:chamber-clause-fails exhibits two one-node members whose tuples satisfy all five conditions above and whose labels are conjugate, but which no isometry carrying the labels carries one chamber onto the other.
Independently of any chamber, @prop:node-count-invariant shows that one-node and two-node members of the construction both occur and that no isometry of $\lkt$ carries the tuple of one to the tuple of the other, since the invariant lattice of $I_{\mathrm{dP}}$ has rank $k+2$; so the blanket quantifier over tuples of the construction fails at the one-node/two-node boundary before the chamber is reached.

For the Coble-to-Enriques instance of A20 item 2, @prop:coble-enriques-ambient-isometry constructs the isometry in the abstract AEGS marking. @thm:reflected-pair-integral-gluing additionally proves that the actual one-node geometric involutions, specified polarization and effective root match the reflected AEGS labels in the entire integral K3 lattice. The uniform chamber-inclusive comparison is nevertheless false: at the explicit split-fibre member the restriction image of its chamber stabilizer is strictly smaller than the Heegner image (@thm:chamber-subscript-image), not merely a smaller ambient centralizer.

::: {.lemma #lem:one-node-picard-rank title="the invariant lattices of a one-node member"}
Let $b$ be a one-node member of @prop:one-node-family.
Then
$$S_{\mathrm{dP},b}\subseteq S_{\Co,b}\subseteq\Pic(\widehat X_b),\qquad \rank S_{\mathrm{dP},b} = 3,\qquad \rank S_{\Co,b} = 11,$$
and in particular $\rank\Pic(\widehat X_b)\ge11$.
Moreover $S_{\Co,b}$ is an even $2$-elementary lattice of signature (@def:signature) $(1,10)$ with invariants $(r,a,\delta) = (11,11,1)$, so $S_{\Co,b}\cong\latI_{1,10}(2)\cong S_\Co$.
:::

::: {.proof}
The ranks are part (5) of @prop:tuple-of-the-construction with $k=1$.
By part (4) of the same proposition $I_{\Co,b}$ is nonsymplectic, so it acts by $-1$ on $H^{2,0}(\widehat X_b)$ and on $H^{0,2}(\widehat X_b)$.
An $I_{\Co,b}$-invariant integral class is therefore orthogonal to $H^{2,0}\oplus H^{0,2}$, hence of type $(1,1)$, hence in $\Pic(\widehat X_b)$ by the Lefschetz $(1,1)$ theorem.
This gives $S_{\Co,b}\subseteq\Pic(\widehat X_b)$.

By @prop:det-saturation-del-pezzo, $S_{\mathrm{dP},b} = \langle e_b,f_b,[D_b]\rangle$, where $e_b$ and $f_b$ are the pullbacks of the two ruling classes of $Y=\PP^1\times\PP^1$.
The involution $\iota_\Co$ covers $\tau$, and $\tau$ acts by $[-1]$ on each factor, so $\tau$ fixes each ruling class and $I_{\Co,b}$ fixes $e_b$ and $f_b$.
The class $[D_b]=\alpha_b$ is fixed by $I_{\Co,b}$ by part (2) of @prop:tuple-of-the-construction.
Hence $S_{\mathrm{dP},b}\subseteq S_{\Co,b}$.

*The isometry class.*
$T(\widehat X_b) = \Pic(\widehat X_b)^\perp$ lies in $S_{\Co,b}^\perp$, on which $I_{\Co,b}$ acts by $-1$, and $\Pic(\widehat X_b)^{I_{\Co,b}} = S_{\Co,b}$ because $S_{\Co,b}\subseteq\Pic(\widehat X_b)$.
So @prop:nikulin-fixed-locus applies to $\widehat\iota_{\Co,b}$ with $M = S_{\Co,b}$: this lattice is $2$-elementary, and $r = 11$.
Its signature is $(1,10)$, because it contains $H_b$ with $H_b^2 = 4$ and lies in $\Pic(\widehat X_b)$, which is hyperbolic (@def:definiteness) by the Hodge index theorem.
The fixed locus of $\widehat\iota_{\Co,b}$ is the single $(-2)$-curve $D_b$ (proof of part (5) of @prop:tuple-of-the-construction, with $k = 1$).
Since $r = 11$, the invariants are neither $(10,10,0)$ nor $(10,8,0)$, so @prop:nikulin-fixed-locus writes the fixed locus as $C^{(g)}+\Sum_{i=1}^{k'}R_i$; a single smooth rational curve forces $g = 0$ and $k' = 0$, that is $22-r-a = 0$ and $r = a$, so $a = 11$.
The coparity is $\delta = 1$, because $\delta = 0$ requires $p-q\equiv0\pmod4$ and here $p-q = -9$ (@thm:two-elementary-classification).
The lattice $\latI_{1,10}(2) = S_\Co$ is even and $2$-elementary with the same signature and invariants $(11,11,1)$ (@prop:coble-invariant-lattice), and both lattices are indefinite (@def:definiteness), so @thm:two-elementary-classification gives $S_{\Co,b}\cong S_\Co$.
:::

::: {.proposition #prop:one-node-period-image title="the period map of the one-node family"}
Let $B$ be the one-node locus of @prop:one-node-family.
Let $\Gamma_{\mathrm{lab}}\subseteq\Orth(T_\Co)$ be the image of the stabilizer (@def:group-orbit) in $\Orth(\lkt)$ of the labels $(S_\Co,S_{\mathrm{dP}},H,\alpha)$, and let
$$\mathcal P\colon B\too\Gamma_{\mathrm{lab}}\backslash\bD(T_\Co)$$
be the period map (@def:period-map) of the family.
Let $G$ be the stabilizer of the point $p$ of @prop:one-node-family in the centralizer of $\tau$ in $\Aut(Y)$.
Then:

1. the fibres of $\mathcal P$ are the $G$-orbits in $B$;
2. the image of $\mathcal P$ contains a nonempty Zariski-open subset of a component of $\Gamma_{\mathrm{lab}}\backslash\bD(T_\Co)$, and the differential of $\mathcal P$ has rank $9$ on a dense open subset of $B$;
3. $\Pic(\widehat X_b) = S_{\Co,b}$ for a very general $b\in B$.
:::

::: {.proof}
*The map.* By part (4) of @prop:tuple-of-the-construction, $I_{\Co,b}$ is nonsymplectic, so $H^{2,0}(\widehat X_b)\subseteq T_{\Co,b}\otimes\bC$.
By @cor:construction-monodromy the monodromy of the family preserves the labels, so a marking that carries the labels of $\widehat X_b$ to $(S_\Co,S_{\mathrm{dP}},H,\alpha)$ is defined up to the stabilizer of the labels, and the period of $\widehat X_b$ is a point of $\bD(T_\Co)$ defined up to $\Gamma_{\mathrm{lab}}$.
The family is smooth and proper over the smooth quasi-projective variety (@def:projective-variety) $B$, so $\mathcal P$ is holomorphic and lifts locally to $\bD(T_\Co)$.
The group $\Gamma_{\mathrm{lab}}$ is arithmetic, being the image of the stabilizer of lattice data, so $\Gamma_{\mathrm{lab}}\backslash\bD(T_\Co)$ is quasi-projective.
After passage to a neat subgroup of finite index and the corresponding finite étale cover of $B$, Borel's extension theorem [@Bor72, Thm. 3.10] makes $\mathcal P$ algebraic.

*The fibres.* Let $b,b'\in B$ with $\mathcal P(b) = \mathcal P(b')$.
Then there is a Hodge isometry $g\colon H^2(\widehat X_b,\bZ)\to H^2(\widehat X_{b'},\bZ)$ that carries the labels of $b$ to the labels of $b'$.
Each involution acts by $+1$ on its invariant lattice and by $-1$ on the orthogonal complement, so $g$ intertwines the involutions of $b$ and $b'$.
Let $\sigma\colon\widehat Y=\Bl_{p_0}Y\to Y$ be the blow-up and $e$ its exceptional curve.
By part (1) of @lem:face-at-H, $\alpha_b = \widehat\pi_b^*e$, and $H_b = \widehat\pi_b^*\sigma^*\OO_Y(1,1)$, so
$$2H_b-\alpha_b = \widehat\pi_b^*\bigl(\sigma^*\OO_Y(2,2)-e\bigr) = \widehat\pi_b^*(-K_{\widehat Y}).$$
The surface $\widehat Y$ is a del Pezzo surface (@def:degree-of-del-pezzo-surface) of degree (@def:graded-object) $7$, so $-K_{\widehat Y}$ is ample, and $\widehat\pi_b$ is finite, so $2H_b-\alpha_b$ is ample.
The isometry $g$ carries $2H_b-\alpha_b$ to the ample class $2H_{b'}-\alpha_{b'}$, so by the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] $g = \varphi^*$ for an isomorphism $\varphi\colon\widehat X_{b'}\to\widehat X_b$.
The action of the automorphism group (@def:endomorphism-monoid) of a K3 surface on its second cohomology is faithful, so $\varphi$ conjugates $\widehat\iota_{\mathrm{dP},b'}$ to $\widehat\iota_{\mathrm{dP},b}$ and $\widehat\iota_{\Co,b'}$ to $\widehat\iota_{\Co,b}$.
So $\varphi$ descends to an automorphism of $\widehat X_b/\widehat\iota_{\mathrm{dP},b} = \widehat Y$ that commutes (@def:commutative-diagram) with $\tau$, carries the branch curve of $b'$ to the branch curve of $b$, and preserves $e$ because $g(\alpha_b)=\alpha_{b'}$.
It therefore descends to an element of $G$ that carries $b'$ to $b$.
Conversely, an element of $G$ that carries $b'$ to $b$ lifts to an isomorphism $\widehat X_{b'}\to\widehat X_b$ that commutes with both involutions and preserves $H$ and $\alpha$, so $\mathcal P(b) = \mathcal P(b')$.
This proves (1).

*The image.* The identity component of the centralizer of $\tau$ in $\Aut(Y)$ is the product of the diagonal tori of the two factors $\mathrm{PGL}_2$, which fixes each $\tau$-fixed point.
So $\dim G = 2$, and by (1) every fibre of $\mathcal P$ has dimension at most $2$.
By @prop:one-node-connected, $B$ is a nonempty open subset of a projective space (@def:projective-morphism-of-schemes) of dimension $11$, so the closure of the image of $\mathcal P$ has dimension at least $11-2 = 9$.
The target has dimension $\rank T_\Co-2 = 9$, so the closure of the image is a component of the target.
By Chevalley's theorem the image is constructible, so it contains a nonempty Zariski-open subset of that component.
By generic smoothness in characteristic $0$, the differential of $\mathcal P$ has rank $9$ on a dense open subset of $B$.
This proves (2).

*The very general member.* Let $v\in T_\Co$ be nonzero.
The set $\bD(T_\Co)\cap v^\perp$ has dimension $8$, so by (2) the set of $b\in B$ whose period is orthogonal to a $\Gamma_{\mathrm{lab}}$-translate of $v$ is a proper closed analytic subset (@def:closed-analytic-subset) of the irreducible variety $B$.
There are countably many $v$, so a very general $b$ lies in none of these subsets, and for such $b$ no nonzero class of $T_{\Co,b}$ is orthogonal to $H^{2,0}(\widehat X_b)$, that is, $T_{\Co,b}\cap\Pic(\widehat X_b) = 0$.
Let $x\in\Pic(\widehat X_b)$.
The automorphism $\widehat\iota_{\Co,b}$ preserves $\Pic(\widehat X_b)$, so $x-I_{\Co,b}x$ lies in $T_{\Co,b}\cap\Pic(\widehat X_b) = 0$, and $x\in S_{\Co,b}$.
With @lem:one-node-picard-rank this gives $\Pic(\widehat X_b) = S_{\Co,b}$.
This proves (3).
:::

::: {.theorem #thm:chamber-clause-fails title="the chamber clause of labeled Coble rigidity fails on the one-node locus"}
There are one-node members $b_0$ and $b_\star$ of the direct projective construction whose tuples satisfy all five conditions of @sec-labeled-lattice-data, whose labels, degree-$4$ class and root are conjugate (@thm:a21-labels), and for which no isometry $\gamma\in\Orth(\lkt)$ with $\gamma H_{b_0}=H_{b_\star}$ and $\gamma\alpha_{b_0}=\alpha_{b_\star}$ that conjugates the two pairs of involutions carries the chamber of the tuple at $b_0$ to the chamber of the tuple at $b_\star$.
Hence the chamber clause of @prob:coble-rigidity is false, and that problem with it.
:::

::: {.proof}
*The chamber, in the corpus's definition.*
By @def:coble-kahler-chamber, the chamber of a member is the component of $\mathcal C_b\setminus\bigcup_{\delta\in\Delta_b}\delta^\perp$ containing the ample cone, inside $\Pic(\widehat X_b)\tensor\RR$, where $\Delta_b$ is the set of effective classes of square $-2$.
So $\mathfrak c_b$ is open in $\Pic(\widehat X_b)\tensor\RR$ and every facet (@def:facet-maximal-face) of it lies in $\delta^\perp$ for some $\delta\in\Delta_b$, with normal $\pm\delta$: two primitive classes defining the same hyperplane are proportional.
An isometry $\gamma$ with $\gamma\mathfrak c_{b_0}=\mathfrak c_{b_\star}$ therefore has $\gamma(\Pic(\widehat X_{b_0})\tensor\RR)=\Pic(\widehat X_{b_\star})\tensor\RR$, a chamber being open in its own linear span.

*The invariant.*
Put
$$\nu(b)\definedas\cardinality{\set{\delta\in\Pic(\widehat X_b):\ \delta^2=-2,\ \delta\cdot H_b=1}}.$$
For $\delta$ with $\delta^2=-2$, Riemann–Roch gives $h^0(\delta)+h^0(-\delta)\ge1$, and $H_b$ is nef (@prop:tuple-of-the-construction, part 3) with $H_b\cdot(-\delta)=-1<0$, so $-\delta$ is not effective and $\delta$ is.
Write $k\definedas\delta\cdot e_b$ and $m\definedas\delta\cdot f_b$; both are $\ge0$ because $e_b=\widehat\pi_b^*h_1$ and $f_b=\widehat\pi_b^*h_2$ are nef and $\delta$ is effective, and $k+m=\delta\cdot H_b=1$.
So $(k,m)$ is $(1,0)$ or $(0,1)$, and every component of $\delta$ is contracted by one and the same of the two ruling fibrations, hence lies in a fibre of it; no component is a whole fibre, because $H_b$ of a fibre is $2$.
Components in different fibres are disjoint and a fibre with two components has negative semidefinite intersection matrix, so a $\delta$ of square $-2$ is supported on a single reducible fibre, where it is a proper sub-divisor.
Conversely a component of a reducible ruling fibre of $H_b$-degree $1$ is such a class, components of reducible fibres of a genus-one fibration of a K3 surface being $(-2)$-curves.
So $\nu(b)$ is the number of components of $H_b$-degree $1$ in the reducible fibres of the two fibrations, and an isometry with $\gamma H_{b_0}=H_{b_\star}$ and $\gamma(\Pic(\widehat X_{b_0})\tensor\RR)=\Pic(\widehat X_{b_\star})\tensor\RR$ carries the set counted for $b_0$ onto the set counted for $b_\star$. Hence $\nu(b_0)=\nu(b_\star)$.

*The two members.*
Take
$$f_0=5x^4y^4-2x^4y^2+3x^4+x^3y^3-4x^3y+2x^2y^4+x^2y^2+2x^2-3xy^3+7xy-y^4-5y^2,$$
$$f_\star=8x^4y^4+7x^4y^2+6x^4+5x^3y^3+4x^3y+3x^2y^4+2x^2y^2+3x^2-13xy^3-28xy-10y^4+13y^2.$$
Both are $\tau$-invariant, both vanish at $p$ with nondegenerate (@def:polarization) quadratic part, $2x^2+7xy-5y^2$ and $3x^2-28xy+13y^2$, and both branch curves are smooth away from $p$: the Jacobian ideal (@cons:pf-from-jacobian) is $\generators{x,y}$ in the chart at $p$ and the unit ideal in each of the other three charts of $\PP^1\times\PP^1$.
So both are members of @prop:one-node-family and the tuples attached to them by @prop:tuple-of-the-construction satisfy the five conditions.

For $b_0$ the $y$-discriminant of $f_0$ is $x^2$ times a squarefree polynomial of degree (@def:graded-object) $22$ coprime to $x^2-1$, the $x$-discriminant is $y^2$ times a squarefree polynomial of degree $22$, and the leading $x$-coefficient is the squarefree $5y^4-2y^2+3$.
A ruling whose fibre is not reduced gives a multiple root of the relevant discriminant, and a simple root of a discriminant which is otherwise squarefree means exactly one double point, that is a nodal fibre; so every ruling of either fibration away from the node's has an irreducible nodal fibre.
The ruling through $p$ is $F_1=\set{x=0}$, and its strict transform (@def:strict-transform) $\widetilde F_1$ in $\Bl_pY$ satisfies $h_1=[\widetilde F_1]+[e]$; applying $\widehat\pi_b^*$ and using $\widehat\pi_b^*e=D_b$ (@lem:face-at-H, part 1) gives $L_1=\widehat\pi_b^*\widetilde F_1+D_b$, so that fibre is $\widehat\pi_b^*F_1=(L_1-D_b)+D_b$, with $H_b$-degrees $2$ and $0$, and the fibres at $x=\infty$ and at $y=\infty$ are smooth elliptic.
None of those fibres contributes a component of $H_b$-degree $1$, so $\nu(b_0)=0$.

For $b_\star$ the $y$-discriminant is $x^2(x-1)^2(x+1)^2$ times a squarefree polynomial of degree $18$ that does not vanish at $x=0,1,-1$, the $x$-discriminant is $y^2$ times a squarefree polynomial of degree $22$, the leading $x$-coefficient is the squarefree $8y^4+7y^2+6$, and $f_\star(1,y)=(y-1)^2(y-3)^2$ and $f_\star(-1,y)=(y+1)^2(y+3)^2$.
So $\set{x=1}$ and $\set{x=-1}$ are the only reducible fibres away from the node's, and over each the fibre is $\widehat\pi_b^*h_1=C_++C_-$ with $C_\pm$ smooth rational, $C_\pm\cdot \widehat\pi_b^*h_1=0$ and $C_+\cdot C_-=2$, whence $C_\pm^2=-2$ and $C_\pm\cdot H_{b_\star}=C_\pm\cdot\widehat\pi_b^*h_2=1$.
On such a fibre a class $aC_++bC_-$ has square $-2(a-b)^2$ and $H_{b_\star}$-degree $a+b$, so the classes of square $-2$ and $H$-degree $1$ there are exactly $(a,b)=(1,0)$ and $(0,1)$, the two components; and on the node's fibre, whose two components have $H$-degrees $0$ and $2$, the same computation gives none.
So $\nu(b_\star)=2+2=4$.

Thus $\nu(b_0)=0\ne4=\nu(b_\star)$, and no isometry with the stated properties exists.
The two members and the two counts are checked by `computations/reports/coble_a21_chamber_fails.py`, whose transcript `computations/reports/coble_a21_chamber_fails-run.txt` prints the Gröbner bases, the two discriminants with the degrees and squarefreeness of their squarefree parts, the restrictions $f_\star(\pm1,y)$, the fibre at infinity and the within-fibre class count on both fibre types.
:::

::: {.remark #rmk:the-reading-under-which-the-fourth-bullet-is-a-theorem-and-why-it-is-not-the-one-in-force title="the reading under which the fourth bullet is a theorem, and why it is not the one in force"}
If the fourth bullet is read as asking only for a chamber of the arrangement cut by the labels' *own* lattice $\generators{e_b,f_b,\alpha_b}$, then the chamber is a function of $H$ and $\alpha$ and is transported by every label-preserving isometry, so the clause holds — and constrains no member beyond what the second and third bullets already say.
That is not the reading of @def:coble-kahler-chamber, which cuts the chamber by the member's own effective classes and is what "the chamber in which $\alpha$ is effective and $H$ is nef and big" refers to; under it the clause is false, by the theorem above.
The theorem is therefore a refutation of @prob:coble-rigidity and not a weakening of it: the labels are conjugate, and what fails is the chamber.
:::

::: {.proposition #qst:del-pezzo-saturation-higher-k title="The del Pezzo invariant lattice for several fixed nodes"}
Let a reduced $\tau$-invariant curve $B\subset Y=\PP^1\times\PP^1$ of bidegree $(4,4)$ have $k\ge2$ ordinary nodes at distinct $\tau$-fixed corners and be smooth elsewhere. Then $2\le k\le4$, $B$ is integral, and on the minimal resolution $X$ of its double cover the deck-invariant lattice is exactly
\[
S_{\mathrm{dP}}=\pi^*\Pic(Y)\perp\bigoplus_{i=1}^k\ZZ D_i
\cong U(2)\perp A_1^{\oplus k},
\]
where the $D_i$ are the exceptional $(-2)$-curves. In particular this displayed lattice is already saturated in the full integral invariant lattice, for every member satisfying these hypotheses.
:::

::: {.proof}
There are four fixed corners, so $k\le4$. If $B$ were reducible, choose a nonempty proper union of components of bidegree $(a,b)$; its complementary union has bidegree $(4-a,4-b)$. Their total intersection is $4a+4b-2ab$. Every such intersection is one of the ordinary nodes, with multiplicity one and no triple branch. For integral $0\le a,b\le4$, excluding $(0,0),(4,4)$, the intersection is at least four, with equality only at $(1,0),(0,1),(3,4),(4,3)$. This follows by minimizing the linear expression in $a$ for each $b=0,1,2,3,4$. Reducibility would therefore force $k=4$ and a ruling component meeting the complement at four distinct fixed corners. A ruling contains at most two fixed corners, a contradiction. Thus $B$ is integral and its normalization has genus $(4-1)(4-1)-k=9-k$.

Blow up the $k$ nodes of $Y$. The smooth branch strict transform is anti-bicanonical on the blown-up surface, so its double cover is the minimal K3 resolution $X$. The exceptional curve of each blowup meets the branch in two distinct points; its inverse image $D_i$ is a smooth rational double cover branched at those two points. The deck involution preserves $D_i$ but does not fix it pointwise. Its entire fixed locus is therefore the genus-$(9-k)$ ramification curve. The fixed-locus formula @prop:nikulin-fixed-locus gives $r-a=0$ and $r+a=22-2(9-k)$, hence $r=a=k+2$ and $|\det S_{\mathrm{dP}}|=2^{k+2}$.

The two pullback ruling classes have intersection matrix $U(2)$, each $D_i$ has square $-2$, and they are mutually orthogonal because the $D_i$ are contracted to distinct points of $Y$. All these classes are invariant. Their direct sum has full rank $k+2$ and determinant of absolute value $4\cdot2^k=2^{k+2}$. The square of its index in $S_{\mathrm{dP}}$ is the ratio of the two determinants, namely one. This proves the claimed integral equality, not just an equality of rational eigenspaces. The broader multiple-boundary family and quotient comparisons remain research#675; this saturation statement is a proved input.
:::

::: {.proposition #prop:twist-pair-not-construction-pair title="the pair $\{I_\En,I_\Co\}$ is not the pair of a one-node member"}
Let $b$ be a one-node member.
No isometry of $\lkt$ conjugates the set $\{I_\En,I_\Co\}$ of @cons:coble-involution to the set $\{I_{\Co,b},I_{\mathrm{dP},b}\}$.
:::

::: {.proof}
For commuting involutions $A,A'$ of $\lkt$ and signs $\epsilon,\epsilon'\in\{\pm1\}$, let $r_{\epsilon\epsilon'}(A,A')$ be the rank of the subspace of $\lkt\otimes\bQ$ on which $A$ acts by $\epsilon$ and $A'$ acts by $\epsilon'$.
A conjugation preserves these four ranks, and exchanging $A$ and $A'$ exchanges $r_{+-}$ and $r_{-+}$.
So the multiset of the four ranks is an invariant of the set $\{A,A'\}$ under conjugation.

The involutions $I_\Co$ and $I_\En$ commute, because $I_\En(\alpha) = -\alpha$.
By @prop:coble-eigenspaces, over $\bQ$ the involution $I_\Co$ acts by $+1$ on $S_\En\oplus\bZ\alpha$ and by $-1$ on $T_\Co$, and $I_\En$ acts by $+1$ on $S_\En$ and by $-1$ on $\bZ\alpha\oplus T_\Co\subseteq T_\En$.
So
$$\bigl(r_{++},r_{+-},r_{-+},r_{--}\bigr)(I_\Co,I_\En) = (10,1,0,11).$$

For the member $b$, @lem:one-node-picard-rank gives $\rank S_{\mathrm{dP},b} = 3$, $\rank S_{\Co,b} = 11$ and $S_{\mathrm{dP},b}\subseteq S_{\Co,b}$.
So $r_{++} = \rank S_{\mathrm{dP},b} = 3$, $r_{+-} = 11-3 = 8$, $r_{-+} = 0$ because the $(+1)$-eigenspace of $I_{\mathrm{dP},b}$ lies in that of $I_{\Co,b}$, and $r_{--} = 22-11 = 11$:
$$\bigl(r_{++},r_{+-},r_{-+},r_{--}\bigr)(I_{\Co,b},I_{\mathrm{dP},b}) = (3,8,0,11).$$
The multisets $\{10,1,0,11\}$ and $\{3,8,0,11\}$ differ.
:::

::: {.proposition #prop:reflected-pair-conjugacy title="The reflected pair is integrally conjugate, including the effective root"}
Let $I_{\mathrm{dP}}$ and $I_\En$ be the AEGS involutions [@AEGS25, Def. 2.3, p. 586]. For every one-node member $b$ there is $g\in\Orth(\lkt)$ with
$$g\,(w_\alpha I_\En)\,g^{-1} = I_{\Co,b},\qquad g\,(w_\alpha I_{\mathrm{dP}})\,g^{-1} = I_{\mathrm{dP},b},\qquad g(H) = H_b,\qquad g(\alpha) = \alpha_b.$$
The two reflected involutions commute. This is @thm:reflected-pair-integral-gluing, applied in the inverse direction. Its proof uses the actual invariant lattice, its characteristic ramification root, the specified ruling classes and the full graph of the gluing anti-isometry. It is not an assertion of conjugacy with the unreflected AEGS pair (which has different invariant ranks), nor of chamber conjugacy.
:::

### The embedded comparison chain {#sec-embedded-chain}

The Heegner strategy uses the chain

\[
T_{\Co}
  =\alpha^\perp_{T_{\mathrm{En}}}
  \embeds T_{\mathrm{En}}
  \embeds T_{\mathrm{dP}}
  \embeds L_{K3}.
\]

The autonomous strategy begins with the leftmost lattice as the anti-invariant lattice of $I_{\Co}$ and must later construct and identify the two larger lattices.
The comparison theorem must show that the two chains are conjugate as **labeled embedded chains**, not merely termwise isometric.
For the Coble-to-Enriques pair of chains that comparison is now an object rather than a requirement: @prop:coble-enriques-ambient-isometry exhibits the isometry of $L_{K3}$ and its action on the labels.

## The resolved surface, the quasipolarization, and the stable divisor {#sec-surface-divisors}

### The resolved quotient diagram {#sec-resolved-diagram}

Let $\psi:\wX\too\wV$ be the quotient of the resolved K3 cover by $\iota_{\Co}$.
Let $E\subset\wX$ be the fixed exceptional curve and let $C:=\psi(E)\subset\wV$.

Then $\psi^*C=2E$.

Let $H=\pi^*\mathcal O_Y(1,1)$ on $\wX$.
The class $H$ satisfies $H^2=4$ and $H\cdot E=0$.

With the natural descent linearization, there is a class $L\in\Pic(\wV)$ such that $\psi^*L=H$.

::: {.proposition #prop:quasipolarization title="degree-$2$ quasipolarization"}
The class $L$ satisfies $L^2=2$ and $L\cdot C=0$.

Hence $L$ is not ample on $\wV$.
On a general one-node member it is nef and big and its only null curve is $C$.
After contracting the full $L$-null configuration, its descent is ample.
:::

::: {.proof}

Against the fixed curve: $\psi^*L=H$ and $\psi^*C=2E$, so $2\,L\cdot C=\psi^*L\cdot\psi^*C=H\cdot(2E)=2\,H\cdot E=0$, whence $L\cdot C=0$; and $H^2 = (\psi^*L)^2 = \deg\psi\cdot L^2 = 2\,L^2$ (pullback (@def:pullback-square) by a finite morphism of degree (@def:graded-object) (@def:numerical-polarization) $\deg\psi$ scales squares by $\deg\psi$, and here $H^2 = 4$), so $L^2 = H^2/\deg\psi = 2$, using that $\psi$ has degree $2$, being the quotient by the involution $\iota_{\Co}$.

Not ample: an ample class meets every curve positively, and $L\cdot C=0$ with $C$ a curve.

Nef and big on a general one-node member: nef means $L\cdot D\geq0$ for every curve $D$, which holds because $L$ is pulled back from a polarization (@def:numerical-polarization) by the construction of $H=\pi^*\OO_Y(1,1)$ and $H^2=4>0$ makes it big.
That $C$ is the only null curve is the content of the one-node computation and is where the hypothesis "general" is spent: the null curves of $L$ are the curves contracted by the linear system, and on the general member those are exactly the fibres over the node.

Ampleness after contraction: a nef and big class whose null curves are all contracted is ample on the contraction, by the Nakai--Moishezon criterion applied to the pullback.
:::

The final sentence must be interpreted with care on intersections with other Heegner divisors: additional curves can become $L$-trivial.

### The anti-bicanonical curve {#sec-anti-bicanonical}

Riemann--Hurwitz for the double cover $\psi$ gives

\[
K_{\wX}
 =\psi^*\left(K_{\wV}+\frac12C\right).
\]

Since $K_{\wX}\sim0$ and $\wV$ is rational, $C\sim-2K_{\wV}$.

Moreover, $2C^2=(2E)^2=-8$ and $C^2=-4$.

::: {.proposition #prop:antibicanonical-system title="anti-bicanonical system on the one-node locus"}
For the resolved one-node Coble surface (@def:coble-surface),

\[
|-K_{\wV}|=\varnothing,
\qquad
|-2K_{\wV}|=\{C\}.
\]
:::

::: {.proof}
If $D\in|-2K_{\wV}|$, then $\psi^*D\in|2E|$.
Since $E^2=-2$, every effective divisor linearly equivalent to $2E$ contains $E$; iterating gives $|2E|=\{2E\}$.
Thus $D=C$.
If $D\in|-K_{\wV}|$, then $\psi^*D\in|E|=\{E\}$.
The pullback of a divisor (@def:pullback-of-divisor) from the quotient has even (@def:even-bilinear-form) multiplicity along a branch component, so this is impossible.

If the invariant branch curve has ordinary nodes at $k$ distinct fixed points, the same argument gives $|-2K_{\wV}| =\{C_1+\cdots+C_k\}$, where the $C_i$ are disjoint rational $(-4)$-curves.
Thus $n=1$ on the generic Heegner divisor but not on its higher-codimension multiple-node loci.
:::

### The del Pezzo ramification divisor {#sec-ramification-divisor}

Let $\wR\subset\wX$ be the strict transform of the fixed curve of $\iota_{\mathrm{dP}}$.
At the node, the total ramification divisor contains the exceptional curve with multiplicity one, and $\wR+E\sim2H$.

Let $R_{\wV}$ be the quotient divisor on $\wV$.
Then $\psi^*R_{\wV}=\wR$.

::: {.proposition #prop:ramification-numerics title="ramification class and numerical invariants"}
One has

\[
R_{\wV}\sim2L+K_{\wV},
\]

and

\[
R_{\wV}^2=7,
\qquad
R_{\wV}\cdot C=2,
\qquad
K_{\wV}\cdot R_{\wV}=-1,
\qquad
p_a(R_{\wV})=4.
\]
:::

::: {.proof}
Pulling back $2L+K_{\wV}$ gives $2H-E=\wR$, and $R_{\wV}=\psi_*\wR$ is the divisor on $\wV$ whose pullback (@def:pullback-square) is that class.

For the self-intersection, $H=\pi^*\OO_Y(1,1)$ and $H\cdot E=0$ because $E$ is the exceptional curve of the minimal resolution (@def:minimal-resolution-of-surface-singularity) of the $A_1$ point, hence contracts to a point of $Y$, so $\pi_*E=0$ and $H\cdot E=\OO_Y(1,1)\cdot\pi_*E=0$.
So
$$
\wR^2=(2H-E)^2=4H^2-4\,H\cdot E+E^2=4\cdot4-0+E^2 .
$$
And $E^2=-2$ because $E$ is the exceptional curve of a minimal resolution of a node, so the calculation is $\wR^2=16-0-2=14$.
Then $R_{\wV}^2=\wR^2/\deg\psi=14/2=7$, because $\psi$ is $2$-to-$1$ and self-intersections of divisors pulled back along a finite map of degree (@def:graded-object) $d$ scale by $d$.

For the remaining numbers: $C=\psi(E)$ has pullback $2E$, so $C^2=(2E)^2/2=4\cdot(-2)/2=-4$, consistent with $C=-2K_{\wV}$; and $R_{\wV}\cdot C=\wR\cdot\psi^*C/2=\wR\cdot2E/2=(2H-E)\cdot E=-E^2=2$.
Adjunction on $C\cong\PP^1$ then gives $K_{\wV}\cdot C=-2-C^2=-2+4=2$, consistent with $C=-2K_{\wV}$; and since $C=-2K_{\wV}$ the canonical class against $R_{\wV}$ is
$$
K_{\wV}\cdot R_{\wV}=-\tfrac12\,C\cdot R_{\wV}=-\tfrac12\cdot2=-1 .
$$
Adjunction for $R_{\wV}$ gives
$$
2p_a(R_{\wV})-2=R_{\wV}^2+K_{\wV}\cdot R_{\wV}=7-1=6,
\qquad\text{so } p_a(R_{\wV})=4.
$$

The divisor $R_{\wV}$ is not the anti-bicanonical curve $C$.
It is the divisor relevant to the KSBA polarization (@def:numerical-polarization).
:::

::: {.corollary #cor:resolved-coble-canonical-not-torsion title="The canonical class of $\wV$ is not torsion"}
The canonical class $K_{\wV}$ is not a torsion class in $\Pic(\wV)$.
:::

::: {.proof}
By @prop:ramification-numerics, $K_{\wV}\cdot R_{\wV}=-1$.
A torsion class is numerically trivial, so its intersection number with every divisor is $0$.
:::

### Contraction to the singular Coble surface {#sec-canonical-contraction}

Let $\mu:\wV\too V^\sharp$ contract $C$.
The discrepancy formula is

\[
K_{\wV}
 =\mu^*K_{V^\sharp}-\frac12C.
\]

Consequently $K_{V^\sharp}\sim_{\bQ}0$.

Let $R^\sharp=\mu_*R_{\wV}$.
Then

\[
\mu^*R^\sharp
 =R_{\wV}+\frac12C
 =2L.
\]

It follows that $(R^\sharp)^2=8$.

Locally, $R^\sharp$ is the image of the union of the coordinate axes $(uv=0)$ in the quotient singularity $\frac{1}{4}(1,1)$.
Its local class is $2$ in $\operatorname{Cl}(\frac{1}{4}(1,1))\cong\bZ/4$, so it is $\bQ$-Cartier of index $2$.

::: {.definition #def:open-stable-coble-pair title="open stable Coble pair" defines="open degree-$2$ stable Coble pair"}
An open degree-$2$ stable Coble pair is

\[
(V^\sharp,\epsilon R^\sharp),
\qquad
0<\epsilon\ll1,
\]

where $V^\sharp$ is the singular canonical contraction and $R^\sharp$ is the divisorial ramification of the descended del Pezzo involution.
:::

The log-crepant pullback is

\[
\mu^*(K_{V^\sharp}+\epsilon R^\sharp)
 =K_{\wV}
  +\frac{1+\epsilon}{2}C
  +\epsilon R_{\wV}.
\]

For a general member, $C+R_{\wV}$ is simple normal crossing and the coefficients are less than one when $0<\epsilon<1$.
Thus the resolved pair is klt, and so is the singular pair.
If the descent of $L$ is ample, then $K_{V^\sharp}+\epsilon R^\sharp$ is ample.

## Direct moduli functors, arithmetic groups, and period spaces {#sec-moduli-groups}

### The resolved-cover moduli problem {#sec-cover-moduli}

The surface target is the functor of @def:coble-surface-family, with the chosen degree-two variant of @def:coble-family-degree-two where stated. The auxiliary direct construction retains further cover and involution data. The next two definitions fix those data on the one-node open locus over locally Noetherian complex schemes; they do not define all smooth Coble surfaces, and their relationship is @prob:cover-singular-equivalence.

::: {.definition #def:resolved-coble-cover-tuple title="Coble K3 covers with a second involution and a contraction" defines="$\mathfrak R_2$"}
Consider the groupoid over $B$ whose objects consist of an object $(q:X\to S,h_S)$ of $\mathcal K_2(B)$, a second involution $j\in\operatorname{Aut}_B(X)$, and a projective contraction $c:X\to X^\sharp$ over $B$ with the following properties. Write $\iota=\iota_{\Co}$ for the cover involution, $E$ for its ramification divisor and $h=q^*h_S$.

1. $X\to B$ is a smooth proper K3 family. The involutions $j$ and $\iota$ commute, $j^*$ is $-1$ on each fibre's holomorphic two-form, and $j^*h=h$. The divisorial fixed locus $R_X$ of $j$ is a relative effective Cartier divisor flat over $B$.
2. $X^\sharp\to B$ is flat and projective. On every geometric fibre, $c$ is the contraction of $E$ to one $A_1$ point and is an isomorphism elsewhere; no other ADE singularities are included in this definition.
3. The morphism $c$ is equivariant for both involutions, and $h$ is the pullback of a relatively ample class in $\operatorname{Pic}_{X^\sharp/B}(B)$. Thus the prescribed contraction exists in the family, rather than being inferred from fibrewise intersection numbers.
4. The induced involution on $S=X/\langle\iota\rangle$ preserves $h_S$ and its branch divisor.

Arrows are Cartesian isomorphisms of the families commuting with $q$, $c$, $\iota$ and $j$ and carrying $h_S$ and the indicated divisors to their counterparts. Pullback gives the functor on bases. A relative Picard class is the chosen polarization datum; a representing line bundle is additional data. Let $\mathfrak R_2$ denote the fppf stackification of this groupoid.
:::

The symbols $\iota_{\mathrm{dP}}$ and $\mch$ in the calculations below refer to $j$ and $h$. A marked object's chamber $\mcc$ is the image of its actual ample cone under that marking; its closure is the marked nef cone. This chamber is determined by the surface and the marking. Extra markings are defined in @def:coble-marking-change-group. Forgetting $j$, $c$ and a marking gives maps to the corresponding cover problem, whose essential images must be determined. In particular, an integral lattice involution need not be induced by an automorphism of a given surface (@cor:no-del-pezzo-involution-coble-cover).

### The singular-pair moduli problem {#sec-singular-moduli}

::: {.definition #def:coble-contracted-polarized-family title="Contracted Coble surfaces with an ample relative class" defines="$\mathcal V_2$; $\mathcal V_2^{\mathrm{one}}$"}

Over locally Noetherian complex schemes, let $\mathcal V_2$ be the fppf stackification of the following groupoid. An object over $B$ is $(g:Z\to B,a^\sharp)$, where $g$ is flat and projective with normal rational geometric fibres. Each fibre has exactly one singularity of type $\frac14(1,1)$, may have additional Du Val singularities, and is smooth elsewhere. Require the relative reflexive canonical powers to be flat over $B$ and to commute with arbitrary base change, require $\omega_{Z/B}^{[2]}$ to be invertible, and require $\omega_{Z_b}^{[2]}\simeq\mathcal O_{Z_b}$ for every geometric $b$. The datum
$$
a^\sharp\in\operatorname{Pic}_{Z/B}(B)
$$
is relatively ample, in the sense of @def:coble-ample-family, and has square two on every geometric fibre. Arrows are Cartesian isomorphisms preserving the relative Picard class; pullback is base change.

The subfunctor $\mathcal V_2^{\mathrm{one}}$ permits no additional Du Val singularities. Neither functor retains an involution, a fixed-locus divisor, a canonical cover, a simultaneous resolution, a marking, a line-bundle representative, or a trivialization of $\omega^{[2]}$. These are the bare polarized targets underlying the next pair definition. The global canonical-power and family conditions are imposed explicitly; they are not consequences of the local $\frac14(1,1)$ singularity (research#841).
:::

::: {.definition #def:singular-coble-pair-tuple title="Polarized log Enriques pairs with an involution" defines="$\mathfrak S_2$"}
Consider the groupoid over $B$ whose objects are $(g:V^\sharp\to B,h^\sharp,\tau,R^\sharp)$ with the following properties.

1. The polarized family $(g,h^\sharp)$ is an object of $\mathcal V_2^{\mathrm{one}}$ of @def:coble-contracted-polarized-family.
2. In particular $h^\sharp$ is a relatively ample relative Picard section of square two. It need not have a chosen representative on the total space.
3. The element $\tau\in\operatorname{Aut}_B(V^\sharp)$ is an involution preserving $h^\sharp$. Its divisorial fixed locus $R^\sharp$ is a relative effective $\mathbb Q$-Cartier divisor, flat over $B$, relatively ample, with $(R_b^\sharp)^2=8$.
4. For a fixed sufficiently small rational $\epsilon>0$, the pair $(V^\sharp,\epsilon R^\sharp)$ is a family of KSBA stable pairs: the geometric fibres are klt and $K_{V^\sharp/B}+\epsilon R^\sharp$ is relatively ample, with the reflexive log-canonical powers satisfying the Kollár base-change condition.

Arrows are Cartesian isomorphisms preserving the class, involution and divisor. Let $\mathfrak S_2$ denote the fppf stackification. A global canonical cover, its deck automorphism, a simultaneous resolution, a marking and a trivialization of $\omega^{[2]}$ are not part of this datum.

Forgetting $\tau$ and $R^\sharp$ defines $\mathfrak S_2\to\mathcal V_2^{\mathrm{one}}$. Its image and fibres are part of @prob:cover-singular-equivalence; the extra data are not presumed to exist or to be recoverable on every bare polarized surface.
:::

::: {.definition #def:coble-resolution-correspondence title="The smooth and contracted polarization correspondence" defines="$\mathfrak{Res}_2$"}

Let $\mathfrak{Res}_2$ be the fppf stackification of the groupoid whose objects over $B$ are $(S,h)\in\mathcal C_2(B)$, $(Z,a^\sharp)\in\mathcal V_2(B)$, and a projective $B$-morphism $\mu:S\to Z$ whose geometric fibres are minimal resolutions and for which $h=\mu^*a^\sharp$ in $\operatorname{Pic}_{S/B}(B)$. Arrows are pairs of isomorphisms preserving both relative classes and commuting with $\mu$; pullback is Cartesian base change. Forgetting one side gives
$$
\mathcal C_2\longleftarrow\mathfrak{Res}_2\longrightarrow\mathcal V_2.
$$
The endpoint definitions do not impose existence of a correspondence object. @thm:coble-relative-degree-two-contraction proves that the projection to $\mathcal C_2$ is an equivalence and that the projection to $\mathcal V_2$ is an equivalence on geometric-point groupoids. The relative simultaneous-resolution question for the latter remains @qst:coble-relative-degree-two-polarization and @prob:cover-singular-equivalence.
:::

::: {.theorem #thm:coble-relative-degree-two-contraction title="The degree-two contraction and the resolution correspondence"}
Over locally Noetherian complex schemes the left projection
$$
\mathfrak{Res}_2\longrightarrow\mathcal C_2
$$
of @def:coble-resolution-correspondence is an equivalence, compatible with arbitrary base change and isomorphism sheaves. The contraction is
$$
S\longrightarrow Z=\operatorname{Proj}_B\bigoplus_{m\ge0}f_*L_h^m,
$$
using the representative of @thm:coble-branch-normalized-picard; its descended $\OO_Z(1)$ is an actual relatively ample line of square two, with pullback $L_h$. It contracts the entire branch and exactly the additional $h$-null ADE configurations. The target satisfies the relative reflexive-canonical-power conditions of $\mathcal V_2$.

The right projection $\mathfrak{Res}_2\to\mathcal V_2$ is an equivalence on groupoids over algebraically closed complex fields. Over general bases its essential image is the polarized families admitting the specified simultaneous minimal resolution, and its fibres retain that resolution data. This theorem does not assert existence or uniqueness of a simultaneous resolution over an arbitrary target base, nor the auxiliary involution and fixed divisor of $\mathfrak S_2$.
:::

::: {.proof}

**1. Relative section ring and descent of the actual degree-one line.** Use the branch-normalized representative of @thm:coble-branch-normalized-picard; the following construction and verification may be made fppf locally on the locally Noetherian complex base \(B\), with a smooth K3 double cover \(p:X\to S\). Write \(f:S\to B\). The geometric fibres of \(S\) are rational, and \(p_b^*L_b\) is nef and big on the smooth K3. Kawamata–Viehweg vanishing for \(m p_b^*L_b\), \(m>0\), and the trace summand \(\mathcal O_{S_b}\subset (p_b)_*\mathcal O_{X_b}\) give \(H^i(S_b,L_b^m)=0\) for \(i>0\); rationality gives the same for \(m=0\). Thus \(f_*L^m\) is locally free and commutes with arbitrary base change, including nonreduced bases, by perfect cohomology and base change (Stacks Lemma 36.32.4 [@stacks-0D4E], together with the derived fibre test for the vanishing of the positive cohomology). Riemann–Roch gives its rank \(1+m^2\).

On a geometric fibre the pair \((S_b,C_b/2)\) is klt (smooth surface and smooth boundary of coefficient \(1/2\)), and \(K_{S_b}+C_b/2\sim_{\mathbb Q}0\). Since \(L_b\) is nef and big, the actual basepoint-free theorem applies to this pair: [Kollár–Mori, *Birational Geometry of Algebraic Varieties*, Theorem 3.3, p. 75](https://www.cambridge.org/core/books/abs/birational-geometry-of-algebraic-varieties/cone-theorems/709F6311379EA9A5E6EAF73AD4B7FB09) asserts generation for **every sufficiently large integer**, not just sufficiently divisible integers. In particular choose consecutive \(n,n+1>0\) generated on a given fibre. By the preceding base change, Nakayama and properness (the image of each evaluation cokernel's support is closed), both powers are relatively generated near that base point. This argument uses only fibrewise characteristic-zero vanishing and BPF; it does not apply a relative MMP to a nonreduced total space.

Set
\[
A=\bigoplus_{m\ge0}f_*L^m,\qquad Z=\operatorname{Proj}_B A,\qquad \mu:S\to Z.
\]
The algebra is locally finitely generated: a generated power \(L^n\) defines a proper morphism to a projective space, and the residue-class graded modules \(\bigoplus_{k\ge0}f_*L^{kn+j}\) for \(0\le j<n\) are finite over its polynomial coordinate algebra by the coherent direct images of \(L^j\) and Serre's theorem for projective space. The standard section-ring morphism is Stacks §27.14 [@stacks-01NJ]. Formation of Proj commutes with base change; each degree-zero localization is a filtered colimit of flat graded pieces, so \(Z\to B\) is flat. On each geometric fibre this is the normal birational Stein contraction: the ring of a semiample line is the section ring of the ample line on its Stein target by projection formula, and bigness gives birationality. Hence \(\mu\) is surjective, also after base change.

There is a small but important integral descent argument. The opens \(D_+(s)\) for sections \(s\) of degree \(n\) cover \(Z\) by surjectivity and generation; the analogous degree-\(n+1\) opens cover it as well. On their common refinements both \(s\) and \(t\) (of degree \(n+1\)) are invertible homogeneous elements, so \(t/s\) is a unit of degree one in the graded localization. Consequently \(\mathcal O_Z(1)\) is an invertible sheaf, and the natural comparison identifies \(\mu^*\mathcal O_Z(1)\simeq L\), not just a power thereof. A sufficiently divisible positive power is relatively ample by Proj, so the line itself is relatively ample. Its square on every fibre is two.

Moreover \(\mu_*\mathcal O_S=\mathcal O_Z\) universally: on each standard open this is precisely the localization identity of Stacks Lemma 28.18.2 [@stacks-01PW], applied to the section ring after the specified base change. It follows by projection formula that pullback of line bundles from \(Z\) is fully faithful. Twisting \(L\) by a line from \(B\) twists each graded piece by its corresponding power, leaves Proj unchanged canonically, and twists \(\mathcal O_Z(1)\) by that base line. Thus the construction is intrinsic to the relative Picard section. On the actual one-boundary source the representative exists canonically by @thm:coble-branch-normalized-picard. The two \(\mathbb G_m\)-gerbes of actual representatives of \(h\) and \(a^\sharp\) are equivalent: locally the constructed line is a preimage and any two representatives differ fppf locally by base pullbacks, while the Hom comparison follows from universal \(\mu_*\mathcal O_S=\mathcal O_Z\). In particular the obstruction to a global line-bundle representative is exactly the same on the two sides; both obstructions vanish on this image, and contraction introduces no new Cartier-index or Brauer obstruction.

**2. Exact exceptional configurations.** Fix a geometric fibre and an irreducible null curve \(D\ne C\). The Hodge index theorem gives \(D^2<0\). As \(K_S=-C/2\) numerically, \(K_SD\le0\), and adjunction forces either \(D^2=-2,\ K_SD=0\), or \(D^2=-1,\ K_SD=-1\), with \(D\) smooth rational in either case. The latter is impossible: \((D-K_S)^2=0\), \(h(D-K_S)=0\) and \(K_S^2=-1\), so Hodge index forces \(D-K_S=0\) numerically, contradicting the negative ample pairing of \(K_S\). All the other null curves are thus disjoint from \(C\) and are \((-2)\)-curves. The negative-definite exceptional matrix (for the birational surface contraction) makes their connected configurations ADE: two vertices cannot intersect twice, and the graph has positive-definite simply-laced Cartan matrix. The lone boundary \(C\) has square \(-4\), so its contraction is \(1/4(1,1)\); the additional trees contract to rational double points. These conclusions follow from the minimal resolution classification, or from the K3 cover construction below. No \((-1)\)-curve is contracted, hence \(\mu_b\) is the minimal resolution. This is exactly the singularity allowance in \(\mathcal V_2\), not only \(\mathcal V_2^{\rm one}\).

**3. The relative canonical-power condition, including at moving ADE walls.** Locally take the actual smooth double cover \(p:X\to S\). Repeat the section-ring construction with \(p^*L\), using K3 vanishing in positive degrees (and universal \(H^0(\mathcal O_X)=\mathcal O_B\) in degree zero). The resulting flat projective \(W\to B\) has normal K3 fibres with only rational double points: the null curves upstairs are the ramification \((-2)\)-curve and two disjoint copies of each downstairs ADE tree, because the cover is étale along those trees and an étale double cover of a tree of projective lines is split. Its fibre contractions are crepant. The degree-one descent argument applies here too, using BPF for the smooth K3. The invariant section ring is exactly \(A\) by projection formula and the degree-two Reynolds projector. The finite graded invariant-ring quotient therefore gives \(q:W\to Z\), commuting with arbitrary base change. For instance on invariant principal Proj charts the map is the finite affine invariant-ring quotient, and such charts cover by taking products of translates of nonvanishing sections (after a common degree and choosing a section nonzero at each point of the finite orbit).

Here is a way of checking the Kollár powers without requiring the singular locus to be a disjoint union of sections. \(W/B\) is Gorenstein, \(Z/B\) is Cohen–Macaulay (all geometric fibres have the indicated singularities); use relative duality, Stacks Lemmas 48.23.3 [@stacks-0C0Z] and 48.25.10 [@stacks-0C08]. The invertible relative dualizing sheaf of \(W/B\) is \(w^*\lambda\), where \(w:W\to B\) and \(\lambda=w_*\omega_{W/B}\) is a line: each fibre has trivial dualizing line and \(H^1(\omega)=0\), so cohomology and base change plus fibrewise evaluation give this assertion even on nilpotents. Deck acts on \(\lambda\) by \(-1\) (on the dense smooth cover it negates the two-form); the identity holds over nonreduced bases since an involution on a line is a unit squaring to one and 2 is invertible.

Write \(q_*\mathcal O_W=\mathcal O_Z\oplus M\), the positive and negative summands. Both summands are \(B\)-flat and commute with base change. Put \(j:U\hookrightarrow Z\) for the relative smooth locus. Over \(U\) the cover is an étale double torsor and \(M|_U\) is its order-two associated line. The canonical descent of the negative two-form gives \(\omega_{U/B}\simeq M|_U\otimes g^*\lambda\). Both sides extend uniquely across the relative finite singular set. In detail, \(M\) has depth two on the geometric fibres at the omitted points: a local system of parameters on the downstairs normal surface is also a system of parameters in the finite upstairs Cohen–Macaulay semilocal algebra; it is a regular sequence there and hence on the direct summands. The relative dualizing module is also fibrewise maximal Cohen–Macaulay. For a base-flat module, the depth formula Stacks Lemma 10.163.1 [@stacks-0338] gives depth at least two on the total space at these points, also after each locally Noetherian base change. The depth-two Hartogs criterion identifies each module with the pushforward of its restriction to \(U\). The same applies to \(\mathcal O_Z\). Therefore double duals of tensor powers are the unique extensions of the corresponding line powers on \(U\): indeed \(\mathcal O_Z=j_*\mathcal O_U\) implies by Hom adjunction that double duals of any sheaf locally invertible on \(U\) are \(j_*\) of that line. We obtain
\[
\omega_{Z/B}^{[m]}\ \simeq\
g^*\lambda^{\otimes m}\otimes
\begin{cases}\mathcal O_Z&m\text{ even},\\ M&m\text{ odd}.\end{cases}
\]
This proves flatness and the required base-change identities for all the reflexive powers in the stated category, not just fibrewise numerical triviality of \(2K\). In particular \(\omega_{Z/B}^{[2]}\simeq g^*\lambda^2\) is invertible and its geometric restrictions are trivial. The local index at the quarter point is exactly two. No trivialization of the base line is asserted. Since these properties are local in the fppf topology, the verification is independent of the chosen cover and line representative.

**4. Uniqueness on families and the image on geometric objects.** For any object of the stipulated \(\mathfrak{Res}_2\) above \((S,h)\), write its morphism as \(\nu:S\to Z'\). The fibre morphisms are minimal resolutions of quotient (hence rational) singularities, so \(R\nu_{b*}\mathcal O_{S_b}=\mathcal O_{Z'_b}\). This gives the same assertion relatively and after base change: both families are flat over \(B\), so the derived base change to a fibre for this square is Tor-independent (or compute with a finite affine Čech complex on the inverse image of an affine in \(Z'\), with terms flat over \(B\)). The cone of the unit is bounded coherent by properness; derived Nakayama on its highest nonzero cohomology shows it vanishes. The same proof applies after base change. Choose local representatives of the classes with \(L=\nu^*L'\), absorbing a base twist if necessary. Projection formula identifies their section rings, and relative ampleness recovers \(Z'\) as the Proj of its full section ring. This identifies \(\nu\) uniquely with the constructed contraction, functorially on isomorphism sheaves. Thus the left projection \(\mathfrak{Res}_2\to\mathcal C_2\) is an equivalence, including on automorphisms, not simply surjective on closed points.

Conversely over an algebraically closed complex field, every object of \(\mathcal V_2\) has a unique minimal resolution. The quarter point contributes the unique exceptional \((-4)\)-curve \(C\); the ADE part is crepant. Adjunction gives discrepancy \(-1/2\) at \(C\), and the imposed global second-canonical triviality gives \(2K_S+C\sim0\). Negativity and reducedness give \(|-2K_S|=\{C\}\) and \(|-K_S|=\varnothing\), as in @thm:coble-log-enriques-resolution. The resolution is rational. The pullback of its ample line is nef, square two, and perpendicular to \(K_S\). Uniqueness of minimal resolution lifts every geometric isomorphism, so the right projection is an equivalence on geometric-point groupoids, with the same statement on the sole-null-curve locus for \(\mathcal V_2^{\rm one}\). This does **not** imply an equivalence over bases: the simultaneous-resolution problem and its Weyl ambiguity remain, and the bare target must not be confused with a choice of simultaneous resolution. Nor does this prove existence/descent of the auxiliary involution or the actual ramification divisor in \(\mathfrak S_2\), or the KSBA boundary comparison.

:::

::: {.problem #prob:cover-singular-equivalence title="The resolved-cover and contracted-pair comparison in families"}
Construct the contraction-and-quotient map on the locus of $\mathfrak R_2$ whose quotient has the properties of $\mathfrak S_2$. Determine its essential image, prove the required relative contraction and canonical-cover statements, and identify the inverse construction with its precise gerbe and simultaneous-resolution data. In particular, determine whether deck rigidification of this locus is equivalent to $\mathfrak S_2$, or what additional data and locus restrictions are necessary. The comparison must respect arbitrary base change and isomorphism sheaves, including stabilizers.

Then compare these functors with $\mathcal C_2$ and $\mathcal K_2$: characterize exactly when the auxiliary involution and contraction exist, and determine their forgetting maps. The fibrewise local $\frac14(1,1)$ calculation supplies none of these family assertions. A raw equivalence that forgets the cover's deck subgroup cannot be fully faithful, since that nontrivial automorphism maps to the identity; @prop:coble-cover-root-gerbe gives the corresponding rigidification for the smooth branch-pair problem. These are the original geometric comparison obligations of research#666, with the necessary inertia correction made explicit.

For the bare target, use the relative contraction and Cartier descent of @thm:coble-relative-degree-two-contraction. Determine the essential image and fibres of $\mathfrak{Res}_2\to\mathcal V_2$ over arbitrary bases: characterize simultaneous resolutions, the necessary base changes and Weyl data, and their isomorphism sheaves. The geometric-point equivalence does not answer this relative question. Determine separately the image and fibres of $\mathfrak S_2\to\mathcal V_2^{\mathrm{one}}$: when do the auxiliary involution and fixed divisor exist, and when can they be recovered from $(Z,a^\sharp)$? Compare the one-node locus with the wider $\mathcal V_2$ admitting additional Du Val points, and determine their actual geometric period images. Neither the direct one-node construction nor its arithmetic group may redefine the full target.
:::

### Four arithmetic groups that must not be conflated {#sec-four-groups}

Fix an embedded root $\alpha\in T_{\mathrm{En}}$ and put $T_{\Co}=\alpha^\perp$.
There are at least four natural groups.

::: {.definition #def:unpolarized-centralizer-image title="The image of the unpolarized centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co}^{\mathrm{dir}}$"}
Dropping the degree-$4$ polarization (@def:numerical-polarization) and the del Pezzo involution from the labeled datum gives the image

\[
\Gamma_{\Co}^{\mathrm{dir}}
 :=\im\left(
 Z_{O(L_{K3})}(I_{\Co})_{\alpha,\mcc}
 \too O^+(T_{\Co})
 \right).
\]

The chamber in this displayed group belongs to a specified marked member. The universal group $\Gamma_\Co$ is instead the monodromy of the anti-invariant integral VHS on the universal K3 family over the cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)); it equals $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. That theorem realizes the full ambient restriction image by paths of actual marked families. It does not identify a chamber stabilizer at every special member with the universal image.

The labelled plane-presentation group $\Gamma_\Co(B)$ is separately defined in @def:coble-family-unpolarized(3) and lies in $\widetilde\Orth^+(T_\Co)$; its specified integral lift has the residual central-sign question @qst:gamma-co-sign-is-realised. Neither this presentation group nor the memberwise group in the display is a definition of $\Gamma_\Co$. The integral anti-invariant VHS does not descend to the surface stack (@prop:coble-cover-vhs-rigidification).
:::

::: {.definition #def:heegner-stabilizer-image title="The image of the Heegner stabilizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{Hdg}}$"}

\[
\Gamma_{\Co,2}^{\mathrm{Hdg}}
 :=\im\left(
   \Stab_{\Gamma_{\mathrm{En},2}}(\bZ\alpha)
   \too O(T_{\Co})
  \right)\cap O^+(T_{\Co}).
\]
:::

This image is the natural group of a fixed normalized Heegner component once the Enriques construction has been fixed.

::: {.definition #def:labeled-centralizer-image title="The image of the labeled centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{dir}}$"}

\[
\Gamma_{\Co,2}^{\mathrm{dir}}
 :=\im\left(
 Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha,\mcc}
 \too O^+(T_{\Co})
 \right).
\]
:::

::: {.remark #rmk:labeled-centralizer-chamber title="The chamber in the datum of the labeled centralizer"}

The chamber $\mcc$ is part of the datum of @def:labeled-centralizer-image. It is not an extra label at a member whose Picard lattice is the invariant lattice $S_{\Co,b}$: there the chamber is a function of $H$ and $\alpha$, so every element of the centralizer $Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha}$ preserves it and the group above is the one @prop:direct-eq-heegner computes, $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$. At a member whose Picard lattice is larger the chamber is cut finer and the subscript is a genuine condition on the centralizer (@rmk:chamber-pinned-scope, and @thm:chamber-subscript-is-a-condition for the element that witnesses it); it is not one on the elements that preserve the member's period, which preserve its chamber at every member (@lem:chamber-preserved-on-period). So the group below is the group of a member and not of the labels, and @thm:chamber-subscript-image proves that it changes the full image at $b_\star$: the restriction image is the Heegner group intersected with the stabilizer of $\Pic(\widehat X_b)\cap T_\Co$.
:::

This is the arithmetic group naturally attached to the autonomous lattice datum, provided the labeled rigidity theorem holds.

::: {.definition #def:geometric-monodromy title="geometric monodromy group" defines="geometric monodromy group; $\Gamma_{\Co,2}^{\mathrm{geom}}$"}
Let $\mathfrak R_2^{\mathrm{node}}$ be the full analytic substack of $\mathfrak R_2$ whose geometric objects are the one-node Horikawa cover tuples of @prop:one-node-family and @prop:tuple-of-the-construction, with the labelled conjugacy type of @thm:reflected-pair-integral-gluing and a chosen period component. Its arrows are all isomorphisms of those tuples, not only changes of plane coordinates. It retains the actual cover, both involutions, the relative Picard class and the contraction. The local marked families and connectedness are proved in @thm:B25.

Define $\Gamma_{\Co,2}^{\mathrm{geom}}$ to be the image of the fundamental group of this analytic stack on the universal anti-invariant integral local system $\mathbf T$. A base object and marking identify the image with a subgroup of $\Orth(T_\Co)$, determined up to conjugacy. This is universal monodromy for this specified auxiliary cover-tuple problem. It is distinct by definition from the image of a particular parameter family, from a member's chamber stabilizer, and from the universal image on the intrinsic $\mathcal K_2$ before their comparisons are proved.
:::

Finally, the degree-$2$ marking gives an orthogonal decomposition $A_{T_{\mathrm{En}}} \cong A_{U(2)}\perp A_{E_8(2)}$, and hence the finite subgroup $P:=O(q_{U(2)})\cross O(q_{E_8(2)})$.

Using the characteristic class $\eta/2$ to identify the remaining finite quadratic space with the Enriques discriminant space, discriminant gluing suggests the congruence subgroup

\[
\Gamma_{\Co,2}^{\mathrm{cong}}
 :=\rho_{T_{\Co}}^{-1}(P).
\]

::: {.problem #prob:group-identification title="Arithmetic comparisons and their geometric consequences"}

The universal image of @def:geometric-monodromy, the chamber-preserving image of @def:labeled-centralizer-image, the Heegner image of @def:heegner-stabilizer-image and the preceding congruence group have different definitions. Their established comparison on the one-node cover-tuple stack is
\[
\Gamma_{\Co,2}^{\mathrm{geom}}
 =\Gamma_{\mathrm{lab}}
 =\Gamma_{\Co,2}^{\mathrm{Hdg}}
 =\Gamma_{\Co,2}^{\mathrm{cong}}\cap\Orth^+(T_{\Co}),
\]
where $\Gamma_{\mathrm{lab}}$ is the four-label restriction image of @thm:B25. The universal geometric equality is @thm:B25; the labelled embedding and discriminant-gluing equalities are @thm:reflected-pair-integral-gluing and @cor:gamma-hdg-is-congruence.

Write $\Gamma_{\Co,2}^{\mathrm{dir}}(b)$ for the chamber-preserving group of @def:labeled-centralizer-image at a specified marked member $b$. It equals the Heegner group when $\Pic(\widehat X_b)=S_{\Co,b}$ (@prop:direct-eq-heegner), but is strictly smaller at the member of @thm:chamber-subscript-image. The full congruence group also contains the component-reversing $s_\zeta$-coset. Thus the former unconditional four-group equality is false: neither the chamber condition nor component preservation can be suppressed.

The remaining geometric comparison is to determine the consequences of these independently defined groups for the actual functors. Under the forgetful, contraction and quotient constructions of @prob:cover-singular-equivalence, determine the essential images, allowed marking changes and induced period maps for $\mathfrak R_2^{\mathrm{node}}$, $\mathcal K_2$, $\mathcal C_2$, $\mathcal V_2$ and $\mathfrak S_2$. Compare the universal integral local systems on the cover stacks, their projective systems after deck rigidification, and the resulting stack and coarse period maps. Prove their compatibility with the Enriques restriction in @prob:comparison-theorem. Equality of restriction images on $T_{\Co}$ does not establish any of these equivalences of functors, descent statements or identifications of geometric period loci.

With $\alpha=\delta$ of @lem:coble-heegner-vector, the Heegner group here is the positive restriction group of @prop:gamma-co-in-heegner-group. Its discriminant image and index over $\widetilde\Orth^+(T_{\Co})$ are computed in @prop:gamma-cong-eq-heegner.
:::

### A lattice-theoretic stabilizer sequence {#sec-stabilizer-sequence}

There is a useful pure lattice calculation.
Let $L_0=\bZ\alpha\oplus T_{\Co}$.

The lattice $T_{\mathrm{En}}$ is an index-$2$ overlattice of $L_0$, obtained by adjoining $(\alpha+\eta)/2$.
The gluing subgroup in $A_{\bZ\alpha}\oplus A_{T_{\Co}}$ is generated by

\[
\left(\frac\alpha2,\frac\eta2\right).
\]

The class $\eta/2$ is the characteristic element of the discriminant form of $T_{\Co}\cong I_{2,9}(2)$ and is fixed by every isometry.

::: {.lemma #lem:full-stabilizer title="full orthogonal stabilizer"}
Restriction gives an exact sequence

\[
1\too\langle w_\alpha\rangle
\too
\Stab_{O^+(T_{\mathrm{En}})}(\bZ\alpha)
\too
O^+(T_{\Co})
\too1.
\]
:::

::: {.proof}

The exact sequence is the one relating the two orthogonal groups through the index-$2$ overlattice: $T_{\En}$ contains $\bZ\alpha\oplus T_{\Co}$ as an overlattice of index $2$, with $T_{\Co}=\alpha^{\perp}_{T_{\En}}$, so restriction of an isometry of $T_{\En}$ preserving $\bZ\alpha$ gives one of $T_{\Co}$.

*Surjectivity.*
An isometry $g\in O^+(T_{\Co})$ preserves the discriminant form $q_{T_{\Co}}$, since $A_{T_{\Co}}$ is computed from $T_{\Co}$ alone.
To extend it must also fix the gluing class $[\eta/2]$, and it does: by @prop:coble-discriminant-group the discriminant representation (@def:discriminant-rep) of $\Orth(T_{\Co})$ factors through the isomorphism $\Orth(A_{T_{\Co}}, q_{T_{\Co}})\iso\Orth(A^0, q_{T_{\Co}}|_{A^0})$, where $A^0$ is the index-$2$ subgroup carrying the classes of integral $q$-value, and injectivity of that restriction together with the orthogonality of the decomposition $A_{T_{\Co}} = \ZZ\overline{h}\perp A^0$ forces the image of $\overline{h} = [\eta/2]$ to be $\overline{h}$ itself.
The classes of $q$-value $\tfrac12$ modulo $\ZZ$ form the coset $\overline{h} + A^0$, of order $2^{10}$, so the value of $q$ alone does not determine $\overline{h}$.
So $g$ preserves the gluing subgroup $H$ of @thm:nikulin-gluing determined by the primitive (@def:primitive-embedding) vector $\eta$, and hence extends to the overlattice: by the gluing criterion, isometries of the two summands preserving $H$ glue to an isometry of the overlattice.
The two choices of sign of the action on the line $\ZZ\alpha$ are the two extensions, and both lie in $O^+(T_{\En})$ because $\alpha$ is negative and the positive plane is untouched.

*The kernel.*
The kernel of the restriction is the subgroup of $\Stab_{O^+(T_{\En})}(\bZ\alpha)$ acting trivially on $\alpha^{\perp}$.
Such an isometry preserves $\alpha$ (the stabilizer (@def:group-orbit) condition) and the whole of $T_{\Co}$, and acts trivially there; it therefore acts by a scalar on the rank-one complement $\bZ\alpha$, and being an isometry with $\alpha^2=-2$ the only scalars are $\pm1$.
The scalar $+1$ is the identity, and the scalar $-1$ is the reflection $w_\alpha$ in the root $\alpha$.
So the kernel is $\langle w_\alpha\rangle$, of order $2$.
:::

### Period domains {#sec-coble-period-domains}

Define $\bD_{\Co}:=\bD(T_{\Co})$.

The unpolarized Hodge quotient is naturally

\[
\mcf_{\Co}^{\mathrm{Hdg}}
 :=O^+(T_{\Co})\backslash\bD_{\Co}.
\]

For the fixed one-node cover-tuple stack of @thm:B25, write
\[
\Gamma_{\mathrm{lab}}=\Gamma^{\mathrm{lab}}_{\Co,2}
 :=\Gamma^{\mathrm{geom}}_{\Co,2}
 =\Gamma^{\mathrm{Hdg}}_{\Co,2}
 =\Gamma^{\mathrm{cong}}_{\Co,2}\cap O^+(T_\Co),
\qquad
F^{\mathrm{lab,arith}}_{\Co,2}:=\Gamma_{\mathrm{lab}}\backslash\bD_\Co.
\]
This arithmetic quotient uses a single group. The chamber-preserving group $\Gamma^{\mathrm{dir}}_{\Co,2}(b)$ of @def:labeled-centralizer-image depends on a member and cannot serve as its global denominator. A period statement for another functor must name that functor's universal local system and its monodromy, and construct the comparison map to this quotient.

The classical Coble period theorem [@DK13, Proposition 3.2] and the degree-two cover-tuple image concern specified open loci. The comparisons with the intrinsic surface, added-structure, ample, coarse and contracted moduli functors are @prob:cover-singular-equivalence and @prob:period-diagram. Equality of the fixed arithmetic groups does not identify all these moduli problems.

### The required diagram of period quotients {#sec-period-diagram}

At the level of fixed embedded period domains, one has inclusions

\[
\bD(T_{\Co})
 \subset\bD(T_{\mathrm{En}})
 \subset\bD(T_{\mathrm{dP}}).
\]

The desired quotient diagram is

\[
\begin{tikzcd}[column sep=large,row sep=large]
\mcf_{\Co,2}
  \arrow[r]
  \arrow[d]
& \mcf_{\mathrm{En},2}
  \arrow[r]
  \arrow[d]
& \mcf_{(2,2,0)}
  \arrow[r]
& \mcf_4\\
\mcf_{\Co}
  \arrow[r]
& \mcf_{\mathrm{En}}.
\end{tikzcd}
\]

A diagram of rational domains is not automatically a diagram of arithmetic quotients.
To construct each arrow, one must prove that the relevant group acts through a compatible subgroup of a common $O(L_{K3})$, and one must identify the image group.
The direct arrow to $\mcf_{(2,2,0)}$ must later be shown to factor through the Enriques Heegner component.

::: {.problem #prob:period-diagram title="Required theorem (commuting period diagram)"}
The direct and Heegner arithmetic groups are compatible with the common labeled embedding chain; all arrows in the displayed diagram are well defined on quotients; and the direct Coble construction factors through the normalized $(-2)$-Heegner divisor in $\mcf_{\mathrm{En},2}$.
:::

## Baily--Borel boundary and integral cusp problems {#sec-cusps}

### Standard cusp data {#sec-standard-cusps}

Let $T$ have signature $(2,n)$ and let $\Gamma\subset O^+(T)$ be arithmetic.
A $0$-cusp is a $\Gamma$-orbit of primitive isotropic lines $\bZ e\subset T$.
Its hyperbolic cusp lattice is $\oT_e:=e^\perp/\bZ e$.

A $1$-cusp is a $\Gamma$-orbit of primitive isotropic planes $J\subset T$.
Its negative-definite quotient is $K_J:=J^\perp/J$.

For a fixed line $e$, the stabilizer has an exact sequence

\[
1\too U_e
\too \Stab_\Gamma(e)
\too \Gamma_e
\too1,
\]

where $U_e$ is the unipotent radical and $\Gamma_e$ acts on $\oT_e$.
The arithmetic group $\Gamma_e$, not the full orthogonal group of $\oT_e$, is the group relevant to the cusp reflection problem.

### The unpolarized Coble boundary {#sec-unpolarized-cusps}

::: {.theorem #thm:unpolarized-cusps title="unpolarized Coble cusps"}
The quotient $O^+(T_{\Co})\backslash\bD_{\Co}$ has one orbit (@def:group-orbit) of primitive isotropic lines and one orbit of primitive isotropic planes.
For representatives $e$ and $J$,

\[
e^\perp/e\cong I_{1,8}(2),
\qquad
J^\perp/J\cong I_{0,7}(2).
\]

:::

::: {.proof}
By @prop:tco-as-twist, $T_\Co=I_{2,9}(2)$, so $O^+(T_\Co)=O^+(I_{2,9})$ and the two lattices have the same
primitive isotropic lines and planes. Transitivity on lines is @lem:I29-plus-line-transitivity, and on
planes it is @thm:plane-transitivity-tco. The quotients are given by @cor:tco-isotropic-splitting.
:::

### Reduction to the discriminant form {#sec-finite-shadow}

For a $2$-elementary lattice, a primitive isotropic vector of divisibility $2$ determines a nonzero isotropic class in the discriminant group.
Write $R_{\gent}$ for the image of $\Stab_{\gent}(\delta)$ in $\Orth(T_\Co)$ (@prop:gamma-co-images(3)), the arithmetic group that the computations of this section use; the actual monodromy group of @def:coble-family-degree-two is its positive subgroup $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, not the whole two-component group $R_{\gent}$ (@thm:coble-monodromy-versus-enriques).
Thus reduction modulo the lattice gives maps

\[
\left\{
R_{\gent}\text{-orbits of primitive isotropic lines}
\right\}
\too
\left\{
\rho(R_{\gent})\text{-orbits of singular classes in }A_T
\right\},
\]

and analogous maps for isotropic planes and incident flags.

### Orbits in the finite quadratic space {#sec-finite-orbits}

::: {.example #ex:gco-finite-orbits title="Orbits of $G_\Co$ on singular vectors and totally singular planes"}
By @lem:gco-orbit-transfer, the isotropic classes of $A_{T_\Co}$ are those of the summand $A_{S_\En} = A_{U(2)}\perp A_{E_8(2)}$, and by @thm:coble-heegner-finite-orbits the group $G_\Co$ acts there as $P = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$.
Write a class as $(a,y)$ with $a\in A_{U(2)} = \{0,[u_0/2],[w_0/2],[h/2]\}$ and $y\in E_8/2E_8$, and identify the values $0,\tfrac12$ of the bilinear form with $\bF_2$.
The form $q_{U(2)}$ takes the values $0,0,1$ on $[u_0/2],[w_0/2],[h/2]$, and two distinct nonzero classes of $A_{U(2)}$ pair to $1$.
The form $q_{E_8(2)}$ is a nondegenerate plus-type form on the $8$-dimensional space $E_8/2E_8$, with $135$ nonzero singular vectors and $120$ nonsingular vectors.

*Vectors.* By part (2) of @thm:coble-heegner-finite-orbits, the nonzero isotropic classes fall into four $P$-orbits:

- type $A$: $(0,s)$ with $s$ nonzero singular, $135$ classes;
- type $B$: $([u_0/2],0)$ and $([w_0/2],0)$, $2$ classes;
- type $C$: $([u_0/2],s)$ and $([w_0/2],s)$ with $s$ nonzero singular, $270$ classes;
- type $D$: $([h/2],t)$ with $t$ nonsingular, $120$ classes.

*Planes.* The type of an order-$4$ isotropic subgroup lists the types of its three nonzero classes.
Two classes of type $B$ pair to $1$, and so do a class of type $B$ and a class of type $C$ or $D$ with a different $U(2)$-coordinate.
A sum of two classes of type $C$ with the same $U(2)$-coordinate has type $A$, and with different $U(2)$-coordinates has type $D$; a sum of two classes of type $D$ has type $A$.
So the possible types are $AAA$, $ABC$, $ACC$, $ADD$ and $CCD$.
For a nonzero singular $s\in E_8/2E_8$, the space $s^\perp/\bF_2s$ is a nondegenerate plus-type space of dimension $6$, with $36$ singular and $28$ nonsingular vectors; so $s^\perp$ contains $72$ singular and $56$ nonsingular vectors, and $136-72 = 64$ nonzero singular vectors $t$ have $b(s,t) = 1$.
The counts are:

- $AAA$: totally singular planes of $E_8/2E_8$; there are $135\cdot70$ ordered pairs $(s,t)$ of distinct nonzero orthogonal singular vectors, and each plane has $6$ ordered bases, so there are $1575$;
- $ABC$: $\{([u_0/2],0),(0,s),([u_0/2],s)\}$ and its image under $u_0\leftrightarrow w_0$, so $2\cdot135 = 270$;
- $ACC$: $\{(0,s),(a,t),(a,s+t)\}$ with $a\in\{[u_0/2],[w_0/2]\}$ and $\langle s,t\rangle$ totally singular, determined by $a$, the plane $\langle s,t\rangle$ and the element $s$ of it, so $2\cdot1575\cdot3 = 9450$;
- $ADD$: $\{(0,s),([h/2],t),([h/2],s+t)\}$ with $s$ nonzero singular and $t\in s^\perp$ nonsingular, so $135\cdot56/2 = 3780$;
- $CCD$: $\{([u_0/2],s),([w_0/2],t),([h/2],s+t)\}$ with $s,t$ singular and $b(s,t) = 1$, so $135\cdot64 = 8640$.

The sum is $23\,715$, the number of order-$4$ isotropic subgroups of @prop:coble-planecusp-finite.
Within each type, Witt's extension theorem for $q_{E_8(2)}$, together with the swap $u_0\leftrightarrow w_0$ in $\Orth(q_{U(2)})$, makes $P$ transitive, so each type is one orbit.
The sizes are @tbl-finite-vector-orbits and @tbl-finite-plane-orbits.
:::

| Finite vector type | Orbit size |
| :--- | ---: |
| $A$ | $135$ |
| $B$ | $2$ |
| $C$ | $270$ |
| $D$ | $120$ |

: Finite singular-vector orbits. {#tbl-finite-vector-orbits}

| Finite plane type | Orbit size |
| :--- | ---: |
| $AAA$ | $1575$ |
| $ABC$ | $270$ |
| $ACC$ | $9450$ |
| $ADD$ | $3780$ |
| $CCD$ | $8640$ |

: Finite totally singular plane orbits. {#tbl-finite-plane-orbits}

::: {.definition #def:plane-star title="Stars of an order-$4$ isotropic subgroup" defines="star"}
Let $J\leq A_{T_\Co}$ be an order-$4$ isotropic (@def:orthogonal-complement) subgroup. Put $A^0=[h/2]^\perp\subset A_{T_\Co}$ and $V=(J^\perp\cap A^0)/J$. Every isotropic class lies in $A^0$; under the identification of @lem:gco-orbit-transfer this is exactly the quotient $J^\perp/J$ formed in $A_{S_\En}$, with its $\bF_2$-valued quadratic form.
A *star* of $J$ is a set of seven nonsingular vectors of $V$ that are pairwise non-orthogonal.
:::

::: {.lemma #lem:plane-stars title="Stars and the plane orbits over $J$"}
Let $J$ be an order-$4$ isotropic subgroup and $F = \Stab_{\Orth(q)}(J)$.

1. $J$ has eight stars (@def:plane-star), and $F$ permutes them transitively.
2. For a primitive isotropic plane $P$ with $J(P) = J$, the group $\rho(\Stab_{\Orth(B)}(P))$ is the stabilizer (@def:group-orbit) in $F$ of exactly one star $s(P)$, and $s(gP) = \rho(g)\,s(P)$ for $g\in\Orth(B)$.
3. The map $P\mapsto s(P)$ induces a bijection from the eight $\ker\rho$-orbits of primitive isotropic planes over $J$ onto the eight stars of $J$.
:::

::: {.proof}
In the coordinates of @thm:coble-plane-stabilizer-image(4), $V$ is the six-dimensional plus-type space $V_6$ of even-weight classes $\sum c_i\bar d_i$, and $\beta(x,y)$ is the parity of the number of common coordinates.
The nonsingular vectors of $V_6$ are the $21$ classes of weight $2$ and the $7$ classes of weight $6$. Label them by the $28$ two-element subsets of $\{1,\dots,8\}$: the weight-$2$ class $\bar d_i+\bar d_j$ corresponds to $\{i,j\}$, and the weight-$6$ class missing $\bar d_i$ corresponds to $\{i,8\}$. Directly from the common-coordinate formula for $\beta$, two distinct nonsingular vectors have $\beta=1$ exactly when their two-element labels intersect. Thus a star is a collection of seven pairwise intersecting two-element subsets of an eight-element set. Such a collection must be the seven pairs containing a fixed label: indeed, if it contains $\{i,j\}$ and $\{i,k\}$ but not every pair contains $i$, a pair meeting both must be $\{j,k\}$, after which every pair meeting all three is one of these three. Hence there are exactly eight stars $s_i$, one for each label $i=1,\dots,8$.

The stabilizer $F=\Stab_{\Orth(q)}(J)$ acts on $V_6$ through its full Levi quotient $\Orth^+(6,2)$ (@thm:coble-plane-stabilizer-image(4)). Each isometry preserves $\beta$ and hence permutes the eight maximal seven-cliques, giving a homomorphism $\Orth^+(6,2)\to S_8$. This homomorphism is injective (@def:injective-map): every nonsingular vector is the unique intersection of the two distinct stars indexed by its pair label, so an isometry fixing all stars fixes all $28$ nonsingular vectors; the weight-$2$ vectors span $V_6$, so it is the identity. Since $\abs{\Orth^+(6,2)}=8!$ by the exceptional isomorphism in @thm:coble-plane-stabilizer-image(4), the homomorphism is onto $S_8$. In particular $F$ acts transitively on the eight stars.

The image $S=\rho(\Stab_{\Orth(B)}(P))$ of the standard plane acts on $V_6$ through the coordinate permutations $S_7$, because its unipotent radical acts trivially on $J^{\perp}/J$; this is precisely the subgroup fixing label $8$ and permuting labels $1,\dots,7$. Since $S$ contains the full unipotent radical of $F$ and its Levi image is $S_3\times S_7$ (@thm:coble-plane-stabilizer-image(3), (4)), it equals the full stabilizer of $s_8$ in $F$.
So each primitive isotropic plane $P$ determines one star $s(P)$ of $J(P)$, the star fixed by $\rho(\Stab_{\Orth(B)}(P))$, and $s(gP) = \rho(g)\,s(P)$.
Over each $J$, the map $P\mapsto s(P)$ is a bijection from the eight $\ker\rho$-orbits of planes (@thm:coble-plane-stabilizer-image(5)) onto the eight stars: if $s(gP) = s(P)$ with $\rho(g)\in F$, then $\rho(g) = \rho(h)$ for some $h\in\Stab_{\Orth(B)}(P)$, and $gP = (gh^{-1})P$ with $gh^{-1}\in\ker\rho$.

There is also an **intrinsic integral construction** of $s(P)$, without choosing a conjugating isometry $g$. The saturated negative-definite quotient $D_P=P^{\perp B}/P$ is isometric to $\generators{-1}^{7}$ by @thm:plane-transitivity-tco. Its norm-$-1$ vectors are exactly $\pm d_1,\dots,\pm d_7$ for any orthogonal norm-$-1$ basis. For each $i$, take $w_i=\sum_{j\ne i}d_j$ and map it into $J(P)^\perp/J(P)$ by reducing any lift in $P^{\perp B}$ modulo $2B$ and then modulo $J(P)$. This map is well-defined: changing a lift by an element of $P$ changes its reduction by an element of $J(P)$, and changing signs of the $d_j$ changes nothing modulo $2B$. The seven resulting nonsingular classes are pairwise nonorthogonal, because $w_i^2=-6$ and $(w_i,w_k)=-5$ for $i\ne k$; they therefore constitute one of the eight stars. In the standard decomposition $B=U_1\perp U_2\perp\generators{-1}^{7}$, these are exactly the seven weight-$6$ classes of $s_0$. By integral isometry equivariance and transitivity on primitive isotropic planes, this intrinsic construction equals the stabilizer-defined $s(P)$ for every $P$. Thus the finite star can be computed from an actual integral plane by a saturated orthogonal quotient and seven norm-$-1$ vectors; the result is independent of the choice of basis and of the quotient lifts.
:::

::: {.lemma #lem:coble-full-finite-image-root-lifts title="Explicit integral reflection lifts of the full Coble discriminant group"}
For $T_\Co=B(2)$ with $B\cong\latI_{2,9}$, the finite discriminant image $\rho(\Orth(B))=\Orth(q)$ is generated by the reductions of integral reflections in vectors of square $\pm2$ in $B$. One may construct $496$ such roots, one in each nonsingular class of the ten-dimensional even-norm subspace $V\subset B/2B$. Their action on the $527$ nonzero isotropic classes (@def:descent-class) is faithful and generates a group (@def:group) of order $46\,998\,591\,897\,600=\abs{\Orth(q)}$.
:::

::: {.proof}
The identification $B\cong\latI_{2,9}$ is @prop:tco-as-twist. In its diagonal basis $B=\generators{1}^{\oplus2}\perp\generators{-1}^{\oplus9}$, the characteristic vector (@def:characteristic-vector) $w=(1,\ldots,1)\bmod2$ is fixed by every integral isometry. The even-norm hyperplane $V=w^\perp\subset B/2B$ has dimension ten; the discriminant quadratic form (@def:discquad) restricts to $q(x)=(x,x)_B/2\bmod2$ on $V$. Since $w\notin V$, the decomposition $B/2B=V\oplus\generators{w}$ and the orthogonality of $w$ to $V$ identify $\Orth(q)$ with the orthogonal group of this ten-dimensional plus-type form. The latter has $527$ nonzero singular and $496$ nonsingular vectors and order
\[
2\cdot2^{20}(2^5-1)\prod_{i=1}^{4}(2^{2i}-1)=46\,998\,591\,897\,600.
\]
For a nonsingular class $x\in V$, take its coordinate vector $v\in\{0,1\}^{11}$. Because $v^2\equiv2\pmod4$ and $-9\leq v^2\leq2$, its square is $-6,-2$, or $2$. In the last two cases it is already a root. If $v^2=-6$ and one of the first two coordinates is zero, replace that coordinate by $2$, increasing the square by $4$ to $-2$; otherwise both positive coordinates are $1$, and replacing the first by $3$ increases the square by $8$ to $2$. In every case the parity class is unchanged and the integral reflection $s_v(y)=y-2(y,v)v/v^2$ preserves $B$. Its reduction on $V$ is the orthogonal symmetry $y\mapsto y+(y,x)x$.

The executable certificate `computations/reports/coble_full_discriminant_root_lifts.py` constructs all $496$ roots, verifies the Gram identity and determinant of every integral reflection, and checks its reduction on all eleven coordinate basis vectors. It also supplies an explicit integral unimodular matrix $M$ of determinant $-1$ with $M\,\operatorname{diag}(1,1,-1,\ldots,-1)M^T=\langle1
angle\oplus U\oplus E_8(-1)$, thereby transporting **every** root and reflection to the actual standard $T_\Co$ basis and verifying their integral Gram identities there. Finally it verifies that the $527$ nonzero singular classes span $V$ and computes the generated permutation group's order by Schreier--Sims. The returned order equals the full orthogonal-group order above, so these reflections generate the entire finite discriminant image. In fact, the certificate also checks that the ten parity masks $(1836,269,54,418,354,390,649,562,650,957)$ already generate the same group through their explicitly constructed integral root reflections. Thus these ten integral reflections suffice for every finite-image word lift; this asserts no generation of the integral discriminant kernel (@def:mm-integral-spinor-data). The executed output is `computations/reports/coble_full_discriminant_root_lifts-run.txt`. This constructs lifts of the *finite image*, not generators of $\ker\rho$.

The same executable constructs a Schreier orbit (@def:group-orbit) tree on all $527$ nonzero singular discriminant classes using only these ten integral reflections. Starting from a primitive isotropic basis (@def:isotropic-basis-hyperbolic-plane) vector of $U$, each tree path (@def:path-connectedness) gives a product of explicit standard-basis integral reflection matrices carrying it to a primitive integral isotropic vector (@def:isotropic-subspace) in the prescribed discriminant class. All $527$ resulting integral vectors are checked for exact norm zero, primitivity, and reduction modulo $2$; a sample word is checked by multiplying the integral matrices and verifying exact equality of its image with the constructed vector. The complete machine-readable certificate `computations/reports/coble_singular_integral_representatives.json` records the standard Gram matrix, ten integral generator roots, and for every class its integral vector and generator word. An independent pure-integer replay checked all $527$ word products and their norm and primitivity. Thus every nonzero singular discriminant class has a constructively certified primitive integral isotropic representative. This does not supply transporters between arbitrary prescribed integral isotropic vectors or flags: the latter additionally requires the stabilizer-fibre theorem and its integral witnesses.
:::

::: {.lemma #lem:coble-explicit-vector-parabolic-image title="Explicit integral root section of the isotropic-vector parabolic image"}
Let $B=\latI_{2,9}$ and $u=e_0+e_2$, with $e_0^2=1$ and $e_2^2=-1$. Write $c=u\bmod2\in V$. Every one of the $240$ nonsingular $x\in V\intersect c^\perp$ admits an integral norm-$\pm2$ lift $r_x\in u^\perp$ in its parity class. The integral reflections $s_{r_x}$ fix $u$ *exactly*, and their finite reductions generate the entire stabilizer (@def:group-orbit) $\Stab_{\Orth(q)}(c)$ of order $89\,181\,388\,800$. In particular,
\[
\rho(\Stab_{\Orth(B)}(u))=\Stab_{\Orth(q)}(c).
\]
In fact, the ten root parity classes $(1919,215,58,359,311,335,591,538,2016,594)$ already generate this full finite stabilizer image, as the same exact Schreier--Sims computation verifies. The construction supplies a ten-generator finite-image word section using actual integral isometries that fix the prescribed primitive isotropic vector (@def:isotropic-subspace). As an executable word-lifting witness, the certificate factors an additional stabilizer symmetry through these ten generators using the exact permutation-group word problem, multiplies the corresponding integral reflection matrices, checks that the resulting matrix fixes $u$ exactly, and verifies its reduction on every singular discriminant class. The independent integer regression verifies the complete reduced matrix on an integral basis and exact vector fixing.
:::

::: {.proof}
Represent $x$ by its zero-one coordinate vector $r$. The condition $(x,c)=0$ gives $r_0=r_2$, so $r\in u^\perp$ integrally. Its norm is $r_1^2-\sum_{j=3}^{10}r_j^2$, congruent to $2$ modulo $4$ and lying between $-8$ and $1$; hence it is $-6$ or $-2$. If it is $-6$, replace $r_1=0$ by $2$, increasing the norm by $4$, or replace $r_1=1$ by $3$, increasing the norm by $8$. This produces a root of norm $-2$ or $2$ in the same parity class, still orthogonal to $u$. Each root reflection is integral, fixes $u$, and reduces to the nonsingular symmetry $s_x$ on $V$. The exact certificate `computations/reports/coble_full_discriminant_root_lifts.py` enumerates these classes, verifies every root's norm, parity, and orthogonality to $u$, and computes the generated permutation group (@def:group) on the $527$ singular vectors by Schreier--Sims. Its order is $89\,181\,388\,800$, exactly $\abs{\Orth(q)}/527$. The full orthogonal group is transitive on the $527$ nonzero singular vectors, so this is the order of $\Stab_{\Orth(q)}(c)$. Containment and equality of orders prove the assertion. Conjugation by the integral reflection-word transporters of @lem:coble-full-finite-image-root-lifts gives the corresponding explicit section for any nonzero singular discriminant class and its constructed primitive integral representative.
:::

::: {.lemma #lem:coble-eight-integral-plane-seeds title="Eight explicit integral plane lifts over every finite Coble plane"}
Write $B=U_1\oplus U_2\oplus\generators{-1}^{7}$, with hyperbolic bases $(e_1,f_1)$, $(e_2,f_2)$ and orthogonal norm-$-1$ vectors $d_1,\ldots,d_7$. Put $P_0=\ZZ e_1+\ZZ e_2$ and, for $1\leq i\leq7$, put
\[
r_i=2(e_1+f_1)+\sum_{j\ne i}d_j,\qquad P_i=s_{r_i}(P_0).
\]
These eight primitive integral isotropic planes have the same order-four discriminant subgroup $J_0=P_0/2P_0\subset B/2B$, and represent the eight distinct $\ker\rho$-orbits above $J_0$. Products of the ten integral reflections of @lem:coble-full-finite-image-root-lifts transport this list to eight primitive integral planes over each of the $23\,715$ finite isotropic planes. Hence they construct representatives of all $189\,720$ integral plane classes of $\ker\rho$, without enumerating the infinite orthogonal group. In each transported plane $\ZZ a+\ZZ b$, the three primitive lines generated by $a$, $b$, and $a+b$ likewise construct all $569\,160$ integral flag classes.
:::

::: {.proof}
Each $r_i$ has square $8-6=2$, so its reflection is integral. Its mod-two class is $w_i=\sum_{j\ne i}d_j$, orthogonal to $J_0$; thus $s_{r_i}$ fixes $J_0$ modulo two. The planes $P_i$ are primitive and isotropic because they are images of $P_0$ under integral isometries. In $J_0^\perp/J_0$, the intrinsic star (@def:plane-star) of $P_0$ is $s_0=\{w_1,\ldots,w_7\}$ (@lem:plane-stars). The image star $s_i=s_{w_i}(s_0)$ consists of $w_i$ and the six classes $w_i+w_j=d_i+d_j$ for $j\ne i$. Thus $s_i$ has exactly one weight-six class, namely $w_i$, while $s_0$ has seven; the eight stars are pairwise distinct. By @lem:plane-stars(3), they exhaust the eight integral $\ker\rho$-orbits above $J_0$. The ten reflections generate the full finite orthogonal image by @lem:coble-full-finite-image-root-lifts; this group acts transitively on the $23\,715$ totally singular two-planes, and its finite Schreier orbit (@def:group-orbit) tree is explicitly computed in `computations/reports/coble_plane_integral_star_section.py`. Transporting each of the eight seed planes along its tree words preserves primitivity, isotropy, and distinctness of the intrinsic stars. In each primitive rank-two plane, $a,b,a+b$ are primitive and represent the three nonzero discriminant classes; by @thm:cusp-lifting(3), their flags exhaust the three distinct stable-kernel flag orbits above the plane class. The compact certificate `computations/reports/coble_plane_integral_star_section.json` records the eight standard-basis seed planes, their eight distinct finite stars, a word for every finite plane, and the three line coefficients. Its independent integer replay checks all $23\,715$ words and their integral isotropic images, verifies eight pairwise distinct transported finite stars over **each** of the $23\,715$ finite planes, and checks the primitive isotropic seed flags.
:::

::: {.lemma #lem:coble-explicit-plane-parabolic-image title="Twenty-one integral generators for the complete Coble plane-parabolic image"}
In the decomposition $B=U_1\oplus U_2\oplus\generators{-1}^{7}$ of @lem:coble-eight-integral-plane-seeds, the finite image of the integral stabilizer (@def:group-orbit) of $P_0=\ZZ e_1+\ZZ e_2$ is generated by the reductions of the following $21$ explicitly integral isometries: twelve Eichler transvections $t(e_k,d_j+d_7)$ ($k=1,2$, $j=1,\ldots,6$), the central shear $x\mapsto x+(x,e_1)e_2-(x,e_2)e_1$, six reflections $s_{d_j-d_{j+1}}$ ($j=1,\ldots,6$), and the two isometries extending the elementary interchange and shear of the $\ZZ$-basis $(e_1,e_2)$ by the inverse-transpose action on $(f_1,f_2)$. Their reductions generate a group of order
\[
247\,726\,080=\frac{\abs{\Orth(q)}}{23\,715\cdot8}
=\abs{\rho(\Stab_{\Orth(B)}(P_0))}.
\]
Consequently they provide an explicit integral generating section for the full finite stabilizer of the decorated plane $(J(P_0),s(P_0))$. Conjugating by the certified finite-plane Schreier words supplies such a section for every constructed primitive integral plane representative.
:::

::: {.proof}
The Eichler formula $t(e,a)(x)=x+(x,e)a-(x,a)e-\tfrac12(a,a)(x,e)e$ is integral for $a=d_j+d_7$ of square $-2$, and it fixes $P_0$ pointwise. The central shear is integral, fixes $P_0$ pointwise, and preserves the form by its alternating rank-two operator. The six norm-$-2$ reflections interchange adjacent negative basis vectors and fix $P_0$ pointwise. The final two generators act on $P_0$ by elementary matrices in $\GL_2(\ZZ)$ and preserve the hyperbolic pairing through the inverse-transpose dual action. Thus all $21$ matrices lie in $\Stab_{\Orth(B)}(P_0)$. The executable `computations/reports/coble_plane_integral_star_section.py` constructs every matrix in the diagonal integral basis, verifies its exact Gram identity and integral plane preservation, and transports it to the standard $\generators{1}\oplus U\oplus E_8(-1)$ basis. Its faithful permutation action on the $527$ nonzero singular classes has Schreier--Sims order $247\,726\,080$, independently reproduced by `tests/engineering/test_coble_integral_plane_star_section.py`. By @lem:plane-stars and @thm:coble-plane-stabilizer-image, the full decorated-plane stabilizer has the displayed index $23\,715\cdot8$ in $\Orth(q)$. Equality of orders proves that the explicit integral generators exhaust its finite image. The conjugation assertion follows from the already verified integral Schreier transporters of @lem:coble-eight-integral-plane-seeds.
:::

The $21$ matrices generate the **finite image**, not the full integral plane stabilizer: the latter also needs the seven norm-$-1$ sign reflections of $\Orth(\generators{-1}^{7})$, giving the complete $28$-generator family of @thm:coble-plane-stabilizer-image. Its level-two kernel has the minimal $26$-generator family of @prop:coble-level-two-plane-parabolic. The $56$ exact integral conjugates of @cor:coble-level-four-normal-span generate the finite quotient $\Gamma(2)/\Gamma(4)$; they are not asserted to generate the full infinite $\Gamma(2)$. The separate source-hashed certificates distinguish these three group-generation claims.

::: {.proposition #prop:coble-explicit-kernel-flag-transport title="Constructive integral discriminant-kernel transporter for every Coble cusp flag"}
Fix the integral line representatives $u_c$ and the integral plane representatives $P_{J,s}$ constructed by @lem:coble-full-finite-image-root-lifts and @lem:coble-eight-integral-plane-seeds. For each $c\in J\setminus\{0\}$, let $v_{J,s,c}$ be the corresponding primitive integral line vector in $P_{J,s}$, obtained by transporting one of $e_1,e_2,e_1+e_2$. There is an explicit finite-word construction of an integral isometry
\[
k_{J,s,c}\in\ker\rho_{T_\Co},\qquad k_{J,s,c}(u_c)=v_{J,s,c}.
\]
It uses only the ten integral generators of the full finite discriminant image, the ten integral generators of the vector-parabolic image, and the integral seed-plane and flag maps; it does not enumerate the infinite orthogonal group or its cosets. For $\widetilde\Orth^+(T_\Co)$, the same flag transport can be chosen in the real-spinor-positive subgroup using the integral spinor-negative flag-stabilizer witness of @thm:cusp-lifting.
:::

::: {.proof}
Let $W_J$ be the integral reflection word transporting the base finite plane to $J$, let $s_i$ transport the base integral plane to the seed of the required star (@def:plane-star), and let $h_t$ be the integral $\GL_2$ extension carrying $e_1$ to the selected one of $e_1,e_2,e_1+e_2$. Let $W_c$ be the integral reflection word carrying the base primitive isotropic vector (@def:isotropic-subspace) $e_1$ to $u_c$. Then
\[
g=W_Js_ih_tW_c^{-1}\in\Orth(B),\qquad g(u_c)=v_{J,s,c}.
\]
Since both vectors have discriminant class $c$, the finite element $\rho(g)$ fixes $c$. Conjugating by $W_c$ identifies this finite stabilizer (@def:group-orbit) with the stabilizer of the base class. By @lem:coble-explicit-vector-parabolic-image, its full image is generated by ten explicit integral reflections fixing $e_1$ exactly. Factor $\rho(W_c^{-1}gW_c)$ as a word in these ten finite generators, replace each by its integral reflection, and conjugate the resulting integral matrix by $W_c$. This gives $h\in\Stab_{\Orth(B)}(u_c)$ with $\rho(h)=\rho(g)$. Therefore $k=gh^{-1}$ is integral, has trivial discriminant action, and maps $u_c$ to $v_{J,s,c}$. If the normalized real spinor sign is negative, multiply $k$ on the left by the established spinor-negative element of $\ker\rho\intersect\Stab(v_{J,s,c})$ to obtain the positive-sign transporter. The executable `computations/reports/coble_plane_integral_star_section.py` constructs and checks a nontrivial sample of both $g$ and $k$, including the finite stabilizer word, exact integral Gram identities, equality $k(u_c)=v_{J,s,c}$, and the identity reduction of the full $11\times11$ matrix modulo $2$. The independent permanent regression reconstructs these matrices from the recorded generator words and verifies the same assertions.
The same executable accepts three positional indices selecting any of the $569\,160$ constructed flags, and returns its exact integral kernel transporter without overwriting the canonical certificate. The finite word is obtained directly from GAP's free-group epimorphism as an integer-pair sequence; parsing the displayed word would be invalid because it can contain parenthesized subwords and powers. The permanent regression also executes a distinct nondefault flag request and verifies that its kernel matrix fixes the discriminant group pointwise. This is an executable construction of the transporter for arbitrary requested indices, not a precomputed table of all transporter matrices. For the spinor-positive refinement, start with $\tau_0=-\id_{U_2}\oplus\id_{U_1\perp D}$, which fixes $e_1$, reduces to the identity modulo $2$, and reverses the orientation (@def:orientation-classes) of the positive two-plane. Conjugate $\tau_0$ by $W_Js_ih_t$ to obtain an integral kernel element $\tau_{J,s,c}$ fixing the selected flag vector. The normalized real spinor sign of any integral isometry of $I_{2,9}$ is the sign of the determinant of the upper-left $2\times2$ block in diagonal coordinates: projection of an oriented positive two-plane to the fixed positive coordinate plane is invertible. Thus the executable decides the sign of $k$ exactly and returns either $k$ or $\tau_{J,s,c}k$, verifying that the selected kernel transporter has positive real spinor sign, preserves the full integral Gram, reduces to the identity modulo $2$, and sends $u_c$ to $v_{J,s,c}$.
:::

::: {.theorem #thm:cusp-lifting title="Integral cusp lifting"}
Let $\Gamma$ be a group with $\widetilde\Orth^+(T_\Co)\subseteq\Gamma\subseteq\Orth(T_\Co)$, and let $H = \rho_{T_\Co}(\Gamma)$.

1. The map $\Gamma v\mapsto H\cdot[v/2]$ is a bijection from the $\Gamma$-orbits of primitive isotropic vectors (@def:isotropic-subspace) of $T_\Co$, which are also its orbits (@def:group-orbit) of primitive isotropic lines, onto the $H$-orbits of nonzero isotropic classes of $A_{T_\Co}$.
2. The map $\Gamma P\mapsto H\cdot(J(P),s(P))$ is a bijection from the $\Gamma$-orbits of primitive isotropic planes onto the $H$-orbits of pairs $(J,s)$ of an order-$4$ isotropic subgroup $J$ and a star (@def:plane-star) $s$ of $J$.
3. The map $\Gamma(L\subset P)\mapsto H\cdot(J(P),s(P),[v_L/2])$, with $v_L$ a primitive vector of $L$, is a bijection from the $\Gamma$-orbits of flags of a primitive isotropic line in a primitive isotropic plane onto the $H$-orbits of triples $(J,s,c)$ with $c$ a nonzero element of $J$.
4. Parts 1–3 hold with $\Gamma\intersect\Orth^+(T_\Co)$ in place of $\Gamma$, using its own finite image $H^+\definedas\rho(\Gamma\intersect\Orth^+(T_\Co))$. If $\ker\rho\subseteq\Gamma$, then $H^+=H$.

For $\widetilde\Orth^+(T_\Co) = \ker\rho_{T_\Co}\intersect\Orth^+(T_\Co)$ the three counts are $527$ (@thm:coble-zero-cusp-count(2)), $8\cdot 23\,715 = 189\,720$ and $3\cdot 189\,720 = 569\,160$.
For $\rho_{T_\Co}^{-1}(G_\Co)$ they are $4$, $7$ and $13$.
:::

::: {.proof}
The $\widetilde\Orth^+(T_\Co)$-orbits on vectors, planes and flags coincide with the $\ker\rho$-orbits by the spinor-negative stabilizer (@def:group-orbit) witnesses below. Since $\widetilde\Orth^+(T_\Co)\subseteq\Gamma$, each part therefore reduces to the $\ker\rho$-orbits over a fixed finite datum, even when $\Gamma$ does not contain $\ker\rho$.
Part 1: every nonzero isotropic class is $[v/2]$ for a primitive isotropic $v$, the zero class is not, and $\rho(\Stab_{\Orth(B)}(v)) = \Stab_{\Orth(q)}([v/2])$ (@lem:isotropic-classes-lift, @lem:cusp-vector-stabilizer-image(1)), so each fibre is one $\ker\rho$-orbit. Since $-\id\in\ker\rho$ and its normalized real spinor norm on $B$ of signature $(2,9)$ is $(-1)^2=1$ (write $-\id$ as the product of reflections in an orthogonal basis, with two positive and nine negative vectors), vector orbits are line orbits also for $\widetilde\Orth^+(T_\Co)$.
Part 2 is @lem:plane-stars(3).
Part 3: two flags with the same triple lie on planes in one $\widetilde\Orth^+(T_\Co)$-orbit by part 2 and the spinor stabilizer witness below, and with the plane fixed, the line action of $\Stab_{\widetilde\Orth^+(T_\Co)}(P)$ in the proof of @prop:coble-arithmetic-flag-incidence carries one line of class $c$ to the other.
Part 4: the spinor witnesses of @lem:cusp-vector-stabilizer-image(2) and @thm:coble-plane-stabilizer-image(5) lie in $\ker\rho$, lie outside $\Orth^+(T_\Co)$, and stabilize the vector and the plane, respectively. For flags, use the standard plane $P=\generators{e_1,e_2}$ and the line $L=\ZZ e_2$. The element $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ of the proof of @thm:coble-plane-stabilizer-image(5) fixes $e_2$, preserves $P$, belongs to $\ker\rho$ and has spinor norm $-1$. The integral Levi $GL_2(\ZZ)$ in @thm:coble-plane-stabilizer-image(1) acts transitively on primitive lines of $P$, and @thm:plane-transitivity-tco carries every primitive isotropic plane to $P$. Conjugating $\tau$ therefore supplies a spinor-negative element of $\ker\rho$ stabilizing each flag. Consequently no $\ker\rho$-orbit of vectors, planes or flags splits on intersection with $\Orth^+(T_\Co)$. The subgroup $\Gamma^+=\Gamma\intersect\Orth^+(T_\Co)$ contains $\widetilde\Orth^+(T_\Co)$, so parts 1–3 apply to it with image $H^+$. When $\ker\rho\subseteq\Gamma$, the fixed spinor-negative element $\tau\in\ker\rho\subseteq\Gamma$ implies $H^+=H$: for any $g\in\Gamma$ of negative spinor norm, $g\tau\in\Gamma^+$ and $\rho(g\tau)=\rho(g)$. Without this additional containment, equality of $H^+$ and $H$ is not asserted.
For $\widetilde\Orth^+(T_\Co)$ the group $H$ is trivial.
For $\rho^{-1}(G_\Co)$ the vector count is @tbl-finite-vector-orbits. The finite $G_\Co$-action on pairs $(J,s)$ has seven orbits of sizes $2160, 3150, 7560, 9450, 22680, 69120, 75600$; its action on triples $(J,s,c)$ has thirteen orbits of sizes $2160, 2160, 2160, 7560, 9450, 15120, 22680, 28350, 45360, 69120, 75600, 138240, 151200$. The independent enumeration in `computations/reports/coble_gco_plane-orbits.py`, with its output in `computations/reports/coble_gco_plane-orbits-run.txt`, constructs the $G_\Co$-generators as reductions of the nine root reflections, enumerates the $23715$ totally singular planes and eight stars of each plane, and computes these two orbit decompositions. The sums $189720$ and $569160$ independently check the cardinalities of the pair and triple sets. Independently of orbit enumeration, the same script constructs the permutation group generated by these nine reflections on the $527$ nonzero isotropic vectors. The vectors span the full ten-dimensional space over $\bF_2$ (checked by exact rank), so this permutation representation (@def:permutation-representation) is faithful; its Schreier--Sims order is $696\,729\,600$. All four orbit families (vectors, undecorated planes, decorated planes, flags) have orbit lengths dividing that computed group order, as checked by the script. This independently certifies the order of the *generated* finite action, rather than inferring it from the observed orbit partitions, and agrees with the independently proved order and generator identification of $G_\Co$ in @thm:coble-heegner-finite-orbits(1), (2). These are finite-action records, not an assertion that the public integral-lattice entry point or the lattice-database card has returned the corresponding cusp representatives.
:::

::: {.remark #rmk:cusp-lifting-context title="The double-quotient form of cusp lifting"}

The double-quotient form of parts 1--3, with the spinor hypothesis of part 4 separated from the kernel containment $\ker\rho\iscontainedin\Gamma$, is @thm:coble-integral-lifting-fibre, whose item 4 states the counts for the three subgroups above.
:::

### Necessary restrictions on maps to Enriques cusps {#sec-possible-cusp-images}

::: {.proposition #prop:possible-cusp-images title="Enriques cusps that can contain Coble cusps"}
Let $e$ be a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) line and $J$ a primitive isotropic plane of $T_\Co = \alpha^{\perp}_{T_\En}$, viewed in $T_\En$.

1. The lattice $e^{\perp T_\En}/e$ has a vector of square $-2$. So in the AEGS numbering the Enriques $0$-cusp of $e$ is not cusp $1$, and it is one of $2,3,4,5$.
2. The lattice $J^{\perp T_\En}/J$ has a vector of square $-2$. So the Enriques $1$-cusp of $J$ is not one of the double-rectangle cusps $12,\ 13,\ 14,\ 15$, and it is one of $34,\ 35,\ 45,\ 55,\ 245$.
:::

::: {.proof}
The sublattice $T_\Co$ is primitive in $T_\En$, being an orthogonal complement, so $e$ and $J$ are primitive and isotropic in $T_\En$. Since $e, J\subset\alpha^{\perp}$, the root $\alpha$ lies in $e^{\perp T_\En}$ and in $J^{\perp T_\En}$. Adding an isotropic vector (@def:isotropic-subspace) orthogonal to $\alpha$ does not change $\alpha^2$, so the class of $\alpha$ in each quotient has square $-2$.
The hyperbolic lattice (@not:reflection-groups-sign-convention) of the Enriques $0$-cusp $1$ has all norms (@not:lattice-basic-invariants) divisible by $4$, so it has no vector of square $-2$.
The double-rectangle cusps $12,\ 13,\ 14,\ 15$ lie over the segment-flipping $1$-cusp, whose negative quotient is $E_8(2)$ [@AEGS25, Fig. 4], and $E_8(2)$ has all norms divisible by $4$. Figure 4 draws $245$ with a single rectangle, so the root-square obstruction does not exclude it. This proves only the displayed necessary candidate set, not that every candidate is realized.
:::

## Reflection theory and Coxeter data {#sec-coxeter}

### The unpolarized cusp chamber {#sec-unpolarized-coxeter}

Write

\[
I_{1,8}(2)
 =\bZ H_0\oplus\bigoplus_{i=1}^8\bZ E_i,
\qquad
H_0^2=2,
\qquad
E_i^2=-2.
\]

Define

\[
r_0=H_0-E_1-E_2-E_3,
\]

\[
r_i=E_i-E_{i+1}\quad(1\le i\le7),
\qquad
r_8=E_8.
\]

Then

\[
r_0^2=\cdots=r_7^2=-4,
\qquad
r_8^2=-2.
\]

::: {.theorem #thm:unpolarized-coxeter title="unpolarized Coble Coxeter chamber"}
A fundamental chamber (@cons:chamber-cone) for the reflection group (@def:reflection-group) (@def:group) of $I_{1,8}(2)$ is defined, for

\[
x=aH_0-\Sum_{i=1}^8b_iE_i,
\]

by

\[
b_1\ge b_2\ge\cdots\ge b_8\ge0,
\qquad
 a\ge b_1+b_2+b_3.
\]

The simple roots are $r_0,\ldots,r_8$.
The diagram is the chain

\[
r_1-r_2-r_3-r_4-r_5-r_6-r_7\dto r_8
\]

with $r_0$ attached to $r_3$ by a single edge.
:::

::: {.proof}
Signed permutations of the $E_i$ reduce to the ordered region, and the Cremona reflection in $r_0$ reduces the final inequality.
This is the standard Vinberg chamber for $I_{1,8}$, with the form scaled by $2$.

The unique maximal parabolic subdiagram (@def:parabolic-subdiagram) is obtained by deleting $r_1$ and has type $\widetilde B_7$.
The rank-$8$ elliptic subdiagrams (@def:elliptic-subdiagram) are listed in @tbl-unpolarized-elliptic.

| Deleted node | Elliptic type |
| :--- | :--- |
| $r_0$ | $B_8$ |
| $r_2$ | $A_1+B_7$ |
| $r_3$ | $A_1+A_2+B_5$ |
| $r_4$ | $A_4+B_4$ |
| $r_5$ | $D_5+B_3$ |
| $r_6$ | $E_6+B_2$ |
| $r_7$ | $E_7+A_1$ |
| $r_8$ | $E_8$ |

: Rank-$8$ elliptic subdiagrams of the unpolarized chamber. {#tbl-unpolarized-elliptic}
:::

### Orthogonal wall links {#sec-orthogonal-link}

Let $a$ be a $(-2)$ root in a hyperbolic lattice $M$, and let $b$ be another negative wall normal.
The normal inside $a^\perp$ to the intersection $b^\perp\intersect a^\perp$ is the primitive vector proportional to the orthogonal projection of $b$ to $a^\perp$.

::: {.construction #cons:wall-link title="orthogonal wall link" defines="orthogonal wall link; $b_{\operatorname{link}}$"}
Define

\[
b_{\operatorname{link}}
 :=\operatorname{prim}\bigl(2b+(b,a)a\bigr).
\]
:::

The formula is integral and defines the correct hyperplane in $a^\perp$.
It does not imply that $b_{\operatorname{link}}$ is a root of the orthogonal lattice.

### The composite involution at a cusp {#sec-cusp-coble-involution}

At the full K3-lattice level one has the composite involution $I_{\Co}=w_\alpha I_{\mathrm{En}}$.
If a primitive isotropic line $e$ is orthogonal to $\alpha$, the involutions induce actions on the cusp quotient $e^\perp/e$.
This suggests the cusp-level candidate $J_{\Co}=w_{\bar\alpha}J_{\mathrm{En}}$, where $\bar\alpha$ is the image of $\alpha$ in the cusp lattice.

This formula is not yet a direct folding theorem.
One must prove that the cusp action lifts through the full discriminant gluing and corresponds to the geometric involution, just as AEGS separately prove their lifting lemma.

### Gram data of the square K3 cusp diagram {#sec-gram-correction}

In the square K3 cusp diagram of AEGS, the two black roots $\alpha_{20}$ and $\alpha_{21}$ both have square $-4$.
The edge joining them is thick.
Therefore $(\alpha_{20},\alpha_{21})=4$.

The value $2$ gives a Gram matrix of rank $20$, incompatible with the rank-$18$ cusp lattice.
The value $4$ gives the correct rank $18$.

### Candidate wall-slice diagrams {#sec-wall-slices}

With the Gram entry of @sec-gram-correction, intersect selected Enriques chambers with selected white-root hyperplanes.
This produces four explicit hyperplane arrangements, denoted

\[
G_{\mathrm{slice}}^2,
\quad
G_{\mathrm{slice}}^3,
\quad
G_{\mathrm{slice}}^4,
\quad
G_{\mathrm{slice}}^5.
\]

The chosen roots are $\alpha_{10}$, $\alpha_0$, $\alpha_6$, and $\alpha_{16}$, respectively.
Whether the displayed walls form a complete simple system is @prob:coxeter-completeness.

::: {.theorem #thm:one-cusp-lattice title="one cusp lattice for every $0$-cusp of $\bD(T_\Co)$"}
Let $\Gamma\le\Orth(T_\Co)$ be any arithmetic subgroup (@def:hsd-arithmetic-subgroup) and let $e$ be a primitive isotropic vector (@def:isotropic-subspace) of $T_\Co$ whose line is a $0$-cusp of $\bD(T_\Co)/\Gamma$.
Then
$$e^{\perp}/\bZ e\cong I_{1,8}(2).$$
In particular the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$ and the one $0$-cusp of $F^{\mathrm{un}}_{\Co}$ have one and the same cusp lattice, and the Coxeter data by which they differ are the images $\Gamma_e\le\Orth(I_{1,8}(2))$ of their stabilizers (@def:group-orbit), not the lattice.
:::

::: {.proof}
By @prop:tco-as-twist, $T_\Co=I_{2,9}(2)$, and $O^+(T_\Co)$ is transitive on the primitive isotropic vectors of $T_\Co$ (@thm:unpolarized-cusps, whose proof is @lem:I29-plus-line-transitivity).
So there is an isometry $g$ of $T_\Co$ with $g(e)=e_0$ for the representative $e_0$ of @thm:unpolarized-cusps; it carries $\bZ e$ onto $\bZ e_0$ and hence induces an isometry $e^{\perp}/\bZ e\to e_0^{\perp}/\bZ e_0$, which is $I_{1,8}(2)$ by that theorem.
The cusp lattice therefore depends on no orbit (@def:group-orbit), and in particular on no arithmetic group (@def:arithmetic-group).
:::

::: {.remark #rmk:what-this-fixes-in-prob-coxeter-completeness-and-what-it-leaves title="The lattice, parabolic image and chamber are different inputs"}
All four arithmetic cusps have the lattice $K_v=v^\perp/\bZ v\cong I_{1,8}(2)$ by @thm:one-cusp-lattice. Their stabilizer images need not coincide. The finite datum to reduce is the entire decomposition $A_{T_\Co}=\langle c\rangle\perp H\perp V$ preserved by $P=O(H)\times O(V)$, where $c=[h/2]$, $H=A_{U(2)}$ and $V=A_{E_8(-2)}$. The characteristic class $c$ alone cannot distinguish the four images: every discriminant isometry fixes it.

Use $R=\rho_{T_\Co}^{-1}(P)$ for the full congruence group in the following arithmetic statements. For the connected type-IV domain the fixed group is $\Gamma^{\mathrm{lab}}_{\Co,2}=R\cap O^+(T_\Co)$ of @thm:B25; this concerns that theorem's cover-tuple stack, with the comparison to other surface functors stated separately. It is not the member-dependent chamber group $\Gamma^{\mathrm{dir}}_{\Co,2,b}$.
:::

::: {.lemma #lem:cusp-image-is-finite title="Exact integral parabolic image from the finite quadratic datum"}
Fix a primitive isotropic vector $v\in T_\Co$, put $x=[v/2]\in A_{T_\Co}$, $K_v=v^\perp/\bZ v$, and $P_x=\Stab_P(x)$. The identification
\[
A_{K_v}\cong x^\perp/\langle x\rangle
\]
uses orthogonality for the discriminant bilinear form. Then
\[
G_v:=\operatorname{im}\bigl(\Stab_R(v)\longrightarrow O(K_v)\bigr)
 =\rho_{K_v}^{-1}\!\left(\operatorname{im}\bigl(P_x\longrightarrow O(x^\perp/\langle x\rangle)\bigr)\right).
\]
The integral parabolic kernel is infinite. Its image on the finite discriminant group is the finite kernel needed to correct a block lift; finiteness of the discriminant datum is not finiteness of that integral kernel.

Choose a positive-cone sheet of $K_v\otimes\bR$ compatible with the domain component and the oriented ray $\bR_{>0}v$. The image of $\Stab_{\Gamma^{\mathrm{lab}}_{\Co,2}}(v)$ is $G_v^+=G_v\cap O^+(K_v)$. An unoriented line stabilizer and its projective action must retain the central sign separately.
:::

::: {.proof}
Split $T_\Co=U(2)\perp K_v$ with $U(2)=\langle v,w\rangle$, $(v,w)=2$, as in @thm:one-cusp-lattice and @prop:cusp-stabilizer-orthogonal-coble. The kernel of $\Stab_{O(T_\Co)}(v)\to O(K_v)$ consists exactly of the isometries
\[
u_t(v)=v,\qquad u_t(z)=z-\frac{(z,t)}2v,\qquad
u_t(w)=w+t-\frac{t^2}{4}v,
\quad z\in K_v,\quad t\in K_v,\quad t^2\in4\bZ.
\]
Indeed, the $K_v$ component of the image of $w$ determines $t$, and preservation of its square and all pairings determines the remaining coefficients. The displayed formula is integral, preserves the form and has inverse $u_{-t}$. Taking nonzero $t$ in $2K_v$ proves that this kernel is infinite.

Write $y=[w/2]$ and $a=[t/2]$. Its discriminant action is
\[
x\mapsto x,\qquad y\mapsto y+a-q(a)x,\qquad
z\mapsto z-2b(z,a)x\quad(z\in A_{K_v}),
\]
where $q(a)$ is integral modulo $2$. Every such $a$ has a representative $t/2$ with $t^2\in4\bZ$. Conversely, a discriminant isometry fixing $x$ and acting trivially on $x^\perp/\langle x\rangle$ must send $y$ to $y+a+\lambda x$; its square forces $\lambda=q(a)$ and integral $q(a)$, and its pairings with $y$ force the displayed action on $A_{K_v}$. Thus the integral unipotents surject onto this finite parabolic kernel.

For $g\in O(K_v)$, the block lift $1_{U(2)}\perp g$ can therefore be corrected by an integral $u_t$ to have discriminant action $p\in P_x$ exactly when $\rho_{K_v}(g)$ is the action induced by $p$. This proves both inclusions in the formula. The block lift preserves the type-IV component exactly when $g$ preserves the chosen positive-cone sheet, and the unipotents preserve that component, proving the assertion for $G_v^+$.
:::

::: {.lemma #lem:root-reflections-in-the-labelled-cusp title="Short reflections belong to every congruence cusp image"}
Every $(-2)$-reflection of $K_v$ belongs to $G_v^+$.
:::

::: {.proof}
For $r^2=-2$, $s_r(z)=z+(z,r)r$. For $z\in K_v^*$ the coefficient $(z,r)$ is integral, so $s_r$ is trivial on $A_{K_v}$. The inverse-image formula of @lem:cusp-image-is-finite places it in $G_v$, and reflection in a negative vector preserves the positive-cone sheet. This proof applies to every finite subgroup of the discriminant isometry group containing the identity.
:::

::: {.lemma #lem:cusp-image-is-the-stabilizer-of-a-class title="The characteristic-class description at the pure hyperbolic cusp"}
For the representative $v=e$ of the displayed $U(2)$ summand, corresponding to cusp $2$, the quotient is $K=\langle h\rangle\perp E_8(-2)$ and
\[
G_v=\rho_K^{-1}\bigl(O(A_K)\bigr)=O(K)
 =\rho_K^{-1}\bigl(\Stab_{O(A_K)}([h/2])\bigr).
\]
This single-class formula is special to this representative; it is not the formula for the other three cusps.
:::

::: {.proof}
Here $x=[e/2]\in H$ is nonzero singular and $x^\perp/\langle x\rangle=\langle c\rangle\perp V$. Reduction of $P_x$ gives all of $O(V)$. Every isometry of $A_K$ fixes its characteristic class $c=[h/2]$ and restricts to an arbitrary isometry of $V=c^\perp$, so this is all of $O(A_K)$. Apply @lem:cusp-image-is-finite.
:::

::: {.theorem #thm:labelled-chamber-is-the-unpolarized-chamber title="The cusp-2 chamber is the full nine-wall chamber"}
At the representative of @lem:cusp-image-is-the-stabilizer-of-a-class, $G_v^+=O^+(K)$ and its reflection subgroup is $W^{(2,4)}(K)$. Its chamber is the nine-wall chamber of @thm:unpolarized-coxeter. The other three degree-two cusps have the different groups and chambers of @thm:coble-four-arithmetic-cusp-groups.
:::

::: {.proof}
The equality of groups is the preceding lemma. The full reflection chamber for the lattice with invariants $(r,a,\delta)=(9,9,1)$ is [@AN06, §7.1, Table 1 and §9.4.5, case 10a], also recorded in @thm:unpolarized-coxeter.
:::

::: {.theorem #thm:coble-four-arithmetic-cusp-groups title="The four arithmetic cusp images and their full reflection chambers"}
Let $Q=(x^\perp\cap c^\perp)/\langle x\rangle$, an eight-dimensional plus-type binary quadratic space. Write $x=(a,b)\in H\perp V$, let $D_x$ be the image of $P_x$ on $Q$, and let $\widetilde D_x$ be its inverse image in $W(E_8)\to O(Q)$. Put $N=W^{(-2)}(K)$, and let $W_v$ be generated by all integral hyperplane reflections belonging to $G_v^+$. Then
\[
G_v^+=N\rtimes\widetilde D_x,\qquad W_v=N\rtimes W(R_x),
\qquad G_v^+=W_v\rtimes S_v^+,
\]
where $S_v^+$ is the stabilizer of a chosen chamber and the data are as follows.

| Cusp | Type of $(a,b)$ | $D_x\le O(Q)$ | $R_x$ | AN chamber | Walls | $[O(Q):D_x]$ | $|S_v^+|$ |
|---|---|---|---|---|---:|---:|---:|
| $2$ | nonzero singular, $0$ | $O(Q)$ | $E_8$ | $10a$ | $9$ | $1$ | $1$ |
| $3$ | both anisotropic | stabilizer of the anisotropic class $[a]=[b]$ | $E_7+A_1$ | $10i$ | $11$ | $120$ | $1$ |
| $4$ | both nonzero singular | stabilizer of the nonzero singular class $[a]=[b]$ | $D_8$ | $10f$ | $10$ | $135$ | $1$ |
| $5$ | $0$, nonzero singular | $O(H)\times O^+(6,2)$ | $A_7+A_1$ | $10c$ | $13$ | $4320$ | $2$ |

All four chambers have finite hyperbolic volume. For the full group defined using $R$ one has
\[
G_v=\{\pm1_K\}\times G_v^+.
\]
The finite faithful action on inward facet normals is an action of $S_v^+$; the central sign must be removed before making the corresponding projective statement.
:::

::: {.proof}
For cusp $2$, parabolic reduction retains $V$. At cusps $3$ and $4$, it fixes $[a]=[b]$. An element of $P_x$ acting trivially on $Q$ fixes $b^\perp\subset V$ pointwise, because its $H$ component is zero there, whereas a nonzero multiple of $x$ has nonzero $H$ component. Such an isometry is the identity, or the transvection in $b$ when $b$ is anisotropic. In case $3$ the kernel is the order-two pair of transvections in $a,b$; in case $4$ it is trivial. Comparing stabilizer orders in the isometric plus spaces $V,Q$ gives the full stabilizers stated. In case $5$, splitting a hyperbolic plane through $b$ realizes every isometry of $b^\perp/\langle b\rangle$, giving the displayed product. The first three indices count the appropriate vector orbits. The last counts hyperbolic planes: $135$ nonzero singular vectors, $64$ singular partners pairing to $1$, and two ordered hyperbolic bases per plane give $135\cdot64/2=4320$.

The lattice result used next is [@AN06, §7.1 and the proof of Lemma 7.12, case $N=10$]:
\[
O^+(K)=W^{(2,4)}(K)=N\rtimes W(E_8),\qquad
W(E_8)\twoheadrightarrow O(Q),\quad\ker=\{\pm1_{E_8}\}.
\]
Short reflections act trivially on the discriminant, so the inverse-image formula gives $G_v^+=N\rtimes\widetilde D_x$. The long reflections are the $N$-conjugates of finite $E_8$ root reflections. Those lying in $G_v^+$ are exactly the ones whose anisotropic transvections belong to $D_x$.

These finite root subsystems can be checked in the unscaled positive $E_8$. Opposite root pairs represent the $120$ anisotropic classes bijectively: two distinct nonopposite congruent roots would have a half-difference of positive even norm less than $2$. Fixing an anisotropic class gives its perpendicular $E_7$ and its own $A_1$. For the singular class represented by $2e_1$, exactly the integral roots $\pm e_i\pm e_j$ pair evenly, giving $D_8$. For a hyperbolic plane choose the singular classes represented by
\[
X=2e_1,\qquad Y=(3/2,-1/2,1/2,\ldots,1/2).
\]
Their norms are $4$ and their mutual pairing is odd. The plane's anisotropic root is $X-Y$; the roots in its orthogonal complement modulo $2$ form $A_7$, orthogonal to that root. This gives $A_7+A_1$. Hence $W_v=N\rtimes W(R_x)$.

The chamber construction and its wall vectors are [@AN06, Theorem 6.4 and §9.4.5, cases $10a,10i,10f,10c$]. The normal reflection subgroup acts simply transitively on its chambers, so every element of $G_v^+$ has a unique product of an element of $W_v$ and a chamber stabilizer. The walls span $K_\bR$, so a stabilizer fixing their primitive inward normals is the identity. The orders follow from $|W(E_8)|=696729600$, $|W(E_7+A_1)|=5806080$, $|W(D_8)|=2^7\,8!$, $|W(A_7+A_1)|=2\,8!$ and the finite indices above. Each $W_v$ has finite index in $O^+(K)$, proving finite volume. Finally $1_{U(2)}\perp(-1_K)$ has trivial discriminant action and reverses the positive-cone sheet, proving the central-sign decomposition.
:::

::: {.proposition #prop:coble-recorded-facets-are-arithmetic-chambers title="The recorded Sterk facets give the actual four chambers"}
For the four embeddings and root lists used in @thm:coble-pair-semifan, the distinct projected walls are the walls of a fundamental chamber of the actual group $W_v$ of @thm:coble-four-arithmetic-cusp-groups. Equality of diagrams alone is not the assertion: the inclusion of the recorded reflection group in that specific subgroup is part of the proof.
:::

::: {.proof}
Use $p=\alpha+(\alpha,\delta)\delta/2$ for each non-cut root. The integral vectors are those in \texttt{computations/reports/coble\_enriques-white-root-facets.py}; the complete square, integrality and proportional-hyperplane tests are also the inputs to @thm:coble-pair-semifan. There are $9,11,10,13$ distinct primitive normals, all integral in $K_v$, with squares $-2$ or $-4$.

Here is the finite discriminant membership check for all the long normals. Number the input roots by the one-based \texttt{ROOTS} lists in that file, not by a different figure convention. Let $i$ denote the $i$th simple-root class in $V$, and put $I=2+5+7$ in the binary space. In every row the $h$ coordinate of $p$ is even.

| Cusp | Long-normal indices | Classes of $p/2$ |
|---|---|---|
| $2$ | $1,\ldots,8$ | $1,\ldots,8$ in $V$ |
| $3$ | $1,\ldots,7,9$ | $1,\ldots,7,I$ in $V$ |
| $4$ | $1,\ldots,7,9$ | $2,\ldots,8,I$ in $V$ |
| $5$ | $1,\ldots,8$ | $2,3,4,5,6,7$ in $V$, $[(e'+f')/2]$ in $H$, $I$ in $V$ |

The formula for a long reflection induces the orthogonal transvection in $[p/2]$. Each displayed class lies entirely in $H$ or $V$, so that transvection preserves the decomposition and belongs to $P$. Short reflections have trivial discriminant action. The integral reflections therefore belong to $R$, fix $v$ and preserve the positive sheet. This proves $W_{\mathrm{facet}}\subseteq W_v$.

For the exact Gram comparison, the AN normal order in [@AN06, §9.4.5] maps to these original facet-node labels:

| Cusp | AN order mapped to the facet labels | AN basis indices of Gram determinant absolute value $512$ |
|---|---|---|
| $2$ | $3,4,2,1,5,6,7,8,9$ | $1,2,3,4,5,6,7,8,9$ |
| $3$ | $3,12,2,1,6,7,8,10,9,4,11$ | $1,2,3,4,5,6,7,9,10$ |
| $4$ | $10,6,1,2,3,4,5,11,8,7$ | $1,2,3,4,5,6,7,9,10$ |
| $5$ | $14,2,1,8,7,6,5,4,9,3,13,12,10$ | $1,2,3,4,5,6,7,9,11$ |

The entries are obtained by $(p_i,p_j)=(\alpha_i,\alpha_j)+(\alpha_i,\delta)(\alpha_j,\delta)/2$ and the published AN coordinate vectors; thus this is an equality of Gram matrices including norms and all pairings. Each indicated subset is an integral basis, because its determinant equals $|\det K_v|=512$. The resulting integral isometry carries the entire AN inward-wall set to the facet normals. The facet reflection group and $W_v$ consequently have equal finite covolume. Together with the proved inclusion, the index/covolume formula gives $W_{\mathrm{facet}}=W_v$.

The numerical equality of these Gram entries is finite substitution in the displayed coordinate lists, not a search conjectured to be exhaustive. Completeness comes from the published fundamental chamber and the inclusion-plus-covolume argument. This certifies the specified integral transcription; a different transcription must pass the same membership and Gram comparison.
:::

::: {.proposition #prop:coble-cusp-root-orbits title="Root-line orbits for the four actual cusp images"}
For either length, the orbits of all root lines under $G_v^+$ are the $D_x$-orbits on the $120$ anisotropic classes of $Q$. The two lengths are not identified with each other.

| Cusp | Short-root-line orbits | All long-root-line orbits | Finite class-orbit sizes | Long-root orbits whose reflections belong to $G_v$ |
|---|---:|---:|---|---|
| $2$ | $1$ | $1$ | $120$ | $120$ |
| $3$ | $3$ | $3$ | $1,63,56$ | $1,63$ |
| $4$ | $2$ | $2$ | $56,64$ | $56$ |
| $5$ | $4$ | $4$ | $1,28,35,56$ | $1,28$ |

The sizes count finite discriminant classes, not lattice vectors. For signed roots the same counts hold under the full group $G_v$, which contains $-1_K$.
:::

::: {.proof}
The short-root chamber of $N$ is the union of the full chambers under $W(E_8)$; its $240$ inward wall normals are $h+\beta$, with $\beta$ a root of $E_8(-2)$ [@AN06, §9.4.5]. Distinct such walls have nonnegative even pairings, so their Coxeter graph has no odd finite edge. Each gives a different conjugacy class of simple reflections in $N$: odd-edge components classify such classes, since odd dihedral relations give conjugacy while the Coxeter abelianization distinguishes the components. As $G_v^+=N\rtimes\widetilde D_x$ and $-1_{E_8}\in\widetilde D_x$, its orbits correspond exactly to $D_x$-orbits on the $120$ opposite root pairs.

Every long reflection is an $N$-conjugate of a finite $E_8$ root reflection. This follows from the full chamber and $O^+(K)=N\rtimes W(E_8)$. Distinct finite reflections have different projections to $W(E_8)$, which conjugation by $N$ cannot change. Their $G_v^+$-orbits therefore give the same finite $D_x$-orbits, including the long reflections excluded from $G_v$.

At cusp $3$, the invariants are equality with the distinguished anisotropic class, orthogonality without equality, and nonorthogonality. At cusp $4$, they are orthogonality or nonorthogonality to the distinguished nonzero singular class. Witt extension gives transitivity on each of these sets. At cusp $5$, write $Q=H\perp Q_6$; the four types are
\[
(\text{anisotropic},0),\quad(0,\text{anisotropic}),\quad
(\text{anisotropic},\text{nonzero singular}),\quad
(\text{nonzero singular},\text{anisotropic}).
\]
Their sizes are $1,28,35,2\cdot28$. The sizes in the other rows are obtained from the plus-type binary quadratic forms, or directly by substituting the $256$ vectors into $q(z)=z_1z_2+z_3z_4+z_5z_6+z_7z_8$ and the stated equality/orthogonality tests. The transitivity proof is what turns that finite count into an orbit count. Finally the admitted transvections are exactly those in the finite reflection subsystems of @thm:coble-four-arithmetic-cusp-groups, giving the last column.
:::

::: {.remark #rmk:what-this-withdraws-and-why-the-earlier-census-differed title="Two distinct errors in the earlier single-class criterion"}
The coordinate classes $[H_0/2]$ and $[h/2]$ in $I_{1,8}(2)$ are different: the former has perpendicular lattice $\langle-2\rangle^8$, the latter $E_8(-2)$. Correcting that confusion establishes the full chamber at cusp $2$. It does not establish the same chamber at cusps $3,4,5$. Transport to another cusp must conjugate the whole subgroup $P$ and reduce its stabilizer of $[v/2]$, as in @lem:cusp-image-is-finite. Transporting only the characteristic class loses exactly the data distinguishing the other three rows.
:::

::: {.remark #rmk:the-lifting-theory-the-earlier-form-of-this-section-said-was-needed title="What the parabolic computation supplies to the geometric programme"}
The integral lift correction is supplied explicitly by the unipotents in @lem:cusp-image-is-finite; it is not an assertion that the integral parabolic kernel is finite. The four arithmetic reflection groups are supplied by @thm:coble-four-arithmetic-cusp-groups. Their actual recorded Sterk facets, including the integral membership of each projected reflection and the exact chamber comparison, are recorded with the corrected wall and vertex calculations in @thm:coble-pair-semifan and [research#781, comments 7151596522 and 7151621337](https://github.com/dzackgarza/research/issues/781#issuecomment-7151621337). The facet inclusion and equality of finite covolumes prove that these are chambers of the actual reflection subgroups, not merely isometric diagrams.

Neither that arithmetic theorem nor finite volume identifies a root with an effective component curve, chooses its relevance marking, constructs a Coble degeneration, or identifies its KSBA contraction. Those are the geometric comparisons in @warn:coble-marking, @prob:affine-realization, @prob:algebraic-extension and @prob:component-classification. The chamber theorem is their arithmetic input.

For root-orbit computations, first take connected components of the graph of odd finite Coxeter edges and then chamber-stabilizer orbits of those components. Individual wall orbits under $S_v^+$ alone are not root orbits: generators on an odd Coxeter edge are conjugate, while Coxeter abelianization distinguishes different odd-edge components. This describes roots whose reflections belong to $G_v$; roots whose reflections are excluded require their own $D_x$-orbit calculation.
:::

::: {.problem #prob:coxeter-completeness title="Required theorem (Coble Vinberg and root completeness)"}
For every polarized Coble $0$-cusp:

1. determine the arithmetic cusp lattice and the image of its stabilizer;

2. run Vinberg's algorithm or prove a two-sided root-link theorem;

3. prove that the resulting simple roots define a fundamental chamber;

4. compute the chamber automorphism group and reflection index; and

5. enumerate all maximal parabolic and elliptic subdiagrams modulo the full arithmetic group.
:::

The reflections of $T_\Co$ that lie in $\widetilde\Orth^+(T_\Co)$ are given by @prop:gamma-co-reflective-set, and the index in $\widetilde\Orth^+(T_\Co)$ of the group they generate is @qst:gamma-co-generators.

## Integral-affine structures, dlt quotients, and stable models {#sec-integral-affine}

### Correspondence between the degeneration data of AEGS {#sec-aegs-correspondence}

AEGS relate five forms of degeneration data:

\[
\text{period and monodromy}
\longleftrightarrow
\text{Coxeter chamber}
\longleftrightarrow
\text{integral-affine dual complex}
\longleftrightarrow
\text{dlt quotient}
\longleftrightarrow
\text{KSBA stable pair}.
\]

For a primitive isotropic line $e$, a Type III monodromy invariant is a vector $\lambda\in\oT_e\tensor_\ZZ\bR$ in the closure of a positive chamber.
If $\{r_i\}$ is a simple-root system, the root coordinates are $\ell_i=(\lambda,r_i)\ge0$.

They become edge lengths, internal blowup parameters, and nodal-surgery sizes in a moment or Symington polygon.
A zero coordinate places the monodromy on a wall.
If the wall corresponds to a visible curve, the zero can collapse a path joining two focus-focus singularities.

The direct Coble theory should preserve this correspondence but must add the data of the fixed exceptional root and its quotient branch curve.

### The tuple of integral-affine data {#sec-coble-integral-affine-tuple}

::: {.definition #def:coble-integral-affine-tuple title="The tuple $(B(\lambda),R_{\IA},E_{\IA},\iota_{\Co,IA},\iota_{\mathrm{dP,IA}})$" defines="$B(\lambda)$; $R_{\IA}$; $E_{\IA}$; $\iota_{\Co,IA}$; $\iota_{\mathrm{dP,IA}}$"}
Consider the tuple

\[
\bigl(B(\lambda),R_{\IA},E_{\IA},
      \iota_{\Co,IA},\iota_{\mathrm{dP,IA}}\bigr)
\]

where

1. $B(\lambda)$ is the integral-affine dual sphere (@def:spheres) (@def:singular-integral-affine-surface) or Type II segment of a K3 divisor model;

2. $R_{\IA}$ is the weighted balanced graph recording the del Pezzo ramification divisor;

3. $E_{\IA}$ records the visible class, collapsed path (@def:path-connectedness), or marked affine stratum associated with the exceptional root $\alpha$;

4. the two affine involutions commute and preserve all five entries of this tuple;

5. the quotient data predicts the branch curve $C$ and the divisor $R_{\wV}$ on a Coble dlt model (@def:dlt-model).
:::

The notation $E_{\IA}$ is schematic.
Depending on the cusp, the exceptional root can be represented by a visible path, a collapsed edge, an $I_2$ affine singularity, or equivalent marked data in the triangulation.
A direct theory must specify the correct object cusp by cusp.

### Heegner-wall specialization of an AEGS integral-affine model {#sec-heegner-affine-specialization}

Suppose a degeneration lies in the $\alpha$-Heegner locus and approaches a Type III cusp represented by $e$.
After a suitable marking and base change, one expects $(\alpha,e)=0$ and $(\alpha,\lambda)=0$.

If $\alpha$ is represented by a visible path in the chosen integral-affine model, the second equation says that the path has zero affine length.
The corresponding pair of parallel $I_1$ singularities coalesces to an $I_2$ singularity.
This is the same local operation used by AEGS for crossed nodes, but in the Coble problem it records the persistent $A_1$ singularity of the K3 cover.

::: {.proposition #prop:cusp2-root-wall-stable-type title="The stable type at the cusp-$2$ root wall"}
Specialize AEGS Example 4.15 from $\ell_{10}=2$ to $\ell_{10}=0$, retaining its other coordinates, so that $\ell=(0,1,0^7,0,0^7,1,0)$. The monodromy invariant is the null vector
\[
\lambda=\alpha_1+\alpha_3+2(\alpha_4+\cdots+\alpha_{16})+\alpha_{17}+\alpha_{19},
\qquad
\lambda^2=0,
\]
whose root coordinates are $\ell$. The point is a Type II ray of the cusp-$2$ Coxeter fan. The subdiagram $G=\{i:\ell_i=0\}$ is the maximal parabolic $17$-node diagram, and $\Gamma(X_0)$ is a segment. There is no Type III component at this point: neither the ${}^{\prime}A'_{15}$ configuration nor its folded label ${}_2'B'_8$ occurs here, and the fixed-curve and quotient data at this point are not determined by this proposition.
:::

::: {.proof}
- **<1>1.** The Gram matrix of [@AEGS25, Figure 5] for the cusp lattice $(18,0,0)_1$ is the chain $\alpha_2-\cdots-\alpha_{18}$ with $\alpha_1$ attached to $\alpha_4$ and $\alpha_{19}$ attached to $\alpha_{16}$, all roots of square $-2$. With it, $\lambda\cdot\alpha_i=\ell_i$ for every $i=1,\ldots,19$, and $\lambda^2=0$; the computation is `computations/reports/coble_cusp2-wall-null.py`, and its run is recorded beside it.
- **<1>2.** [@AEGS25, Definition 5.1] names the "Type II rays $R_{\ge0}v$ generated by vectors with $v^2=0$ on the boundary of $C_\QQ$" and states that "[t]hese are in bijection with the maximal parabolic subdiagrams of $G$"; [@AEGS25, §4.2] states that "for Type II degenerations $\Gamma(X_0)$ is a segment". So the zero-square invariant of <1>1 is a Type II ray, and $\Gamma(X_0)$ is a segment.
- **<1>3.** $G$ is the $17$-node diagram $\{\alpha_1,\alpha_3,\ldots,\alpha_{17},\alpha_{19}\}$: the chain $\alpha_3-\cdots-\alpha_{17}$ with the two leaves $\alpha_1$ at $\alpha_4$ and $\alpha_{19}$ at $\alpha_{16}$. Its Gram matrix has rank $16$ and the positive null vector $\lambda$; it is the affine two-forked $\widetilde D_{16}$ diagram of [@AEGS25, §6.4]. It is maximal parabolic: adjoining $\alpha_2$ or $\alpha_{18}$ gives an $18$-node diagram of rank $18$, and an $18$-node parabolic diagram would have rank $17$. So $\Gamma(X_0)$ is a segment.
- **<1>4.** Q.E.D. [Steps <1>1–<1>3 give the invariant, the Type II ray and the parabolic diagram.]
:::

::: {.proposition #prop:cusp2-typeii-normalization title="The normalized Type II boundary at the null point"}
At the null point $\ell_{10}=0$, the normalized K3 stable component is the retained $\widetilde D_{16}$ component, namely the $1$-cusp $245$ of AEGS Figure 9. Because $245$ is a single rectangle, [@AEGS25, Proposition 4.8] preserves every component of the Type II half-divisor central fibre. On every elliptic double curve the involution has exactly four fixed points, and there are no other fixed points on that fibre.

Suppose that a regular half-divisor model in the scope of Proposition 4.8 realizes the primitive length-one invariant of @prop:cusp2-245-typeii-model, so that $X_0=V_1\cup_E V_2$. This is a hypothesis for the local computation, not a new assertion that every regular Kulikov model at this ray admits such a globally regular involution. Write $\sigma_i=\iota_{\mathrm{En}}|_{V_i}$, $W_i=V_i/\langle\sigma_i\rangle$, and $D_i=E/\langle\sigma_i|_E\rangle$. Then:
1. the nonnormal quotient $Z_0=X_0/\iota_{\mathrm{En}}$ has normalization $W_1\sqcup W_2$, with the two boundary curves $D_1,D_2$ identified to its reduced conductor $D\cong\mathbb P^1$;
2. each $W_i$ has four $A_1$ singularities on $D_i$, at the images of the four fixed points on $E$, and $D_i$ is a smooth Weil divisor which is not Cartier at those points;
3. $K_{W_i}+D_i$ has local Cartier index exactly $2$ at each of those points, and the dualizing sheaf of $Z_0$ has local Cartier index exactly $2$ at each image of a fixed point;
4. the four distinguished branch points on $D$ recover the isomorphism class of $E$, hence $j(E)$, before any subsequent stable contraction. There is no quotient by a nonzero $2$-torsion translation, no isogeny and no elliptic self-gluing here.

Separately, the retained stable Enriques component has index-two type ${}_2\widetilde B_8$ in the classification of [@AEGS25, §7.4 and Lemma 6.5(3)]. With $n=4$, that lemma gives
\[
\widetilde D_{16}:2={}_2\widetilde B_8\subset\widetilde D_{10}''.
\]
This is the actual retained-component classification, not just a fan label. Proposition 6.1 is applied on one anticanonical component, so an objection based on exchanging the ends has no scope there. In the notation of [@AEGS25, §6.5], under which $\alpha:2={}_2\beta\subset\gamma$ records the type $\alpha$ of $X\to Y$, the type ${}_2\beta$ of the index-two cover $Z\to W$ and the type $\gamma$ of the index-one cover $Z'\to W$, the third entry $\widetilde D_{10}''$ is the type of $Z'$ and is not a del Pezzo quotient or a direct Coble quotient: the del Pezzo quotient of $X$ is the different surface $Y=X/\iota_{\mathrm{dP}}$.

On the corresponding normalized index-two-cover pair $(Z,D_Z)$, [@AEGS25, Proposition 6.1(6)] gives the exact order-two assertion $2(K_Z+D_Z)\sim0$ and $K_Z+D_Z\not\sim0$. This is a statement about the retained normalized pair, distinct from the local indices on $W_i$ above. Moreover, the proof of [@AEGS25, Theorem 5.9] recovers the Enriques Baily--Borel modulus from the stable pair itself: for an elliptic double curve it is the curve's $j$-invariant, and for a $\mathbb P^1$ double curve with four distinguished $A_1$ points on a component containing it, it is the $j$-invariant of the double cover of $\mathbb P^1$ branched at those four points. The single-rectangle action selects the second alternative here. Thus the correct Enriques modulus is recovered from the four branch points, with no isogeny and no ambiguity between the two rectangle cases. The fan alone does not name the coordinate of a fourth branch point for a chosen degeneration.

What remains is to identify which $W_i$ becomes the retained component for a chosen realization, to compute its explicit retained total gluing and branch-point coordinates, and to construct a regular direct Coble action. The component type, retained normalized log index and recovery of the Enriques modulus do not supply those separate obligations.
:::

::: {.proof}
- **<1>1.** The zero diagram is $\widetilde D_{16}$, with its positive null monodromy vector. Figure 9 identifies this maximal-parabolic diagram as $1$-cusp $245$. [@AEGS25, §7.2] says to discard the irrelevant connected components of the maximal-parabolic diagram; this leaves the $\widetilde D_{16}$ normalized K3 component and says nothing about component counts in an arbitrary precontraction divisor model. [@AEGS25, Figure 9 and §7.2.]
- **<1>2.** Figure 4 draws $245$ with one rectangular border; the double rectangles in that figure are $12,13,14,15$. Figure 3 and the paragraph following it associate the single rectangle with $(8,6,0)_0$, whose Type II segment is fixed, and distinguish it from the segment-flipping case $(8,8,0)_0$. Proposition 4.8 then gives component preservation, four fixed points on every elliptic double curve, and no other fixed points on $X_0$. [@AEGS25, Figures 3--4 and Proposition 4.8.]
- **<1>3.** Apply <1>2 to the assumed length-one half-divisor model. Each $V_i$ is preserved, not exchanged. The quotient map $E\to D_i$ has degree two, with exactly four simple branch points, and Riemann--Hurwitz reads
  \[
  0=2g(E)-2=2(2g(D_i)-2)+4,
  \]
  so $g(D_i)=0$. The two $D_i$ are identified by the same quotient of the original gluing involution on $E$, giving the common reduced conductor $D\cong\mathbb P^1$. Equation (6) of Proposition 4.8 describes the local quotient at a fixed point; restricting it to either branch of $xz=0$ gives $\mathbb A^2/(x,y)\mapsto(-x,-y)$, an $A_1$ singularity. Thus each $W_i$ has exactly four such singularities on $D_i$, and the normalization of the fibre product is $W_1\sqcup W_2$ as claimed. [@AEGS25, Proposition 4.8 and the proof of its equation (6).]
- **<1>4.** On one branch, put $a=x^2$, $b=xy$, and $c=y^2$. The completed invariant ring is
  \[
  \mathbb C[[a,b,c]]/(ac-b^2).
  \]
  This is an $A_1$ surface. The conductor on it is $(a,b)$, parametrized by $c$, whereas $(a)=2D_i$ as divisors. The ideal $(a,b)$ needs two generators modulo the maximal ideal, so $D_i$ is not Cartier there, while $2D_i$ is Cartier. The $A_1$ surface is Gorenstein; consequently $K_{W_i}+D_i$ has exact local Cartier index $2$.
  For the nonnormal central quotient, the dualizing generator obtained from equation (6) is the residue of $dx\wedge dy\wedge dz$ divided by $d(xz)$. Simultaneous negation of $x,y,z$ sends $dx\wedge dy\wedge dz$ to its negative and preserves $xz$, so this residue is anti-invariant. Its square descends. A locally Cartier canonical generator would pull back to an invariant unit multiple of an anti-invariant generator on the covering side, where the dualizing sheaf is trivial. That unit would take a nonzero value at the fixed point and hence could not change sign. The central dualizing class therefore has exact local Cartier index $2$ as well. This conductor calculation does not add $D$ a second time to $K_{Z_0}$.
- **<1>5.** Send three of the four branch points on $D\cong\mathbb P^1$ to $0,1,\infty$ by a Möbius transformation, and let $\lambda$ be the fourth. The smooth projective model of
  \[
  y^2=x(x-1)(x-\lambda)
  \]
  is the double cover of $D$ branched at precisely those four points. Hence $E$ is recovered up to isomorphism from the marked conductor, and no claim of invariance under an isogeny is used. This is a computation before stable contraction, not yet the Baily--Borel comparison of @prob:cusp2-245-stable-conductor-comparison.
- **<1>6.** [@AEGS25, §7.4] says that the folded Type II surfaces are described in §6.5 for cusp $5$ and in §6.6 for cusps $2,3,4$. Therefore the relevant Type II surface at cusp $245$ is in the scope of [@AEGS25, Lemma 6.5 and Proposition 6.1]. Lemma 6.5(3) at $n=4$ supplies the displayed formula. Proposition 6.1(6) places ${}_2\widetilde B_8$ on the index-two cover and Proposition 6.1(4) places $\widetilde D_{10}''$ on the index-one cover $Z'$. Corollary 4.9 permits taking the stable model of the anticanonical component before quotienting, so this is a stable-component classification rather than an assertion about the index of either precontraction pair $(W_i,D_i)$. None of these statements supplies a direct Coble involution or its fixed curve.
- **<1>7.** For the retained normalized pair of Proposition 6.1, its clause (6) gives $2(K_Z+D_Z)\sim0$ but $K_Z+D_Z\not\sim0$, i.e. order two. This is neither an index-one claim nor a transfer of the local index from an arbitrary $W_i$.
  The proof of Theorem 5.9 states exactly two Type II recovery possibilities: an elliptic double curve, or a $\mathbb P^1$ double curve with four distinguished $A_1$ points on a component containing it. In the second case, it identifies the corresponding $j$-invariant with that of the double cover of $\mathbb P^1$ branched over these four points. Because <1>2 places 245 in the component-preserving single-rectangle case, the retained stable pair belongs to this four-point alternative. That proves recovery of the Enriques Baily--Borel modulus from the stable pair, not from a hypothetical isogeny. No numerical fourth coordinate is assigned from the diagram alone.
- **<1>8.** Q.E.D. [Steps <1>1--<1>7 identify the single-rectangle action, the normalization and conductor, their local singularities and indices, the published stable-component types, the retained normalized log index, and recovery of the Enriques Baily--Borel modulus.]
:::

::: {.proposition #prop:cusp2-245-typeii-model title="The end components and primitive monodromy of the Type II fibre at 245"}
Let $X\to(C,0)$ be a Kulikov model of the cusp-$2$ Type II degeneration at $\ell=(0,1,0^7,0,0^7,1,0)$, so that $X$ is smooth, $K_X\sim0$ and $X_0$ has reduced normal crossings. Then:

1. $X_0=V_1\cup_E V_2$ has exactly one elliptic double curve and two end components. On each end $K_{V_i}=-E$ by [@AE23, Proposition 3.3(1)], and the two normal degrees satisfy
   \[
   E^2|_{V_1}+E^2|_{V_2}=0.
   \]
   No equality of those two individual degrees, and consequently no common value of $E^2|_{V_i}$ or $K_{V_i}^2$, follows from component preservation.
2. The monodromy invariant $\lambda$ is primitive in $\delta^\perp/\delta$. This arithmetic conclusion is the one used in <1>3 below; it is not obtained from the former incorrect rectangle case.
3. If the model is moreover a regular half-divisor model in the scope of [@AEGS25, Proposition 4.8], each $V_i$ is preserved by the Enriques involution.

The $17$-node $\widetilde D_{16}$ of [@AEGS25, Figure 9] remains the maximal parabolic subdiagram of the cusp fan, with roots realized as visible curves on the mirror K3 of [@AEGS25, §4.3], not as a claimed configuration on one end $V_i$. The two-component Kulikov central fibre and the retained KSBA stable fibre are different objects.
:::

::: {.proof}
- **<1>1.** At $\lambda^2=0$ the number of double curves is the imprimitivity of $\lambda\in\delta^\perp/\delta$, with $\delta$ primitive isotropic, by [@AE23, Theorem 3.13] and its notation. These two objects are the same under the marked cusp identification $e\leftrightarrow\delta$: [@AEGS25, Definition 3.5 and §3.1] identify $\overline T_{\mathrm{dP}}=e^\perp/e$ with $U\oplus E_8^2$, and [@AEGS25, §4.1 and Theorem 4.4] use $\lambda$ in that lattice as the monodromy invariant of the Kulikov divisor model. Thus primitivity in the AEGS model transfers through the identification rather than by a match of notation.
  The primitive argument is a single pairing: $\ell_2=(\lambda,\alpha_2)=1$ by [@AEGS25, Definition 4.1], so if $\lambda=kv$ in the cusp lattice then $1=k(v,\alpha_2)$ and $k=1$. Independently, in the explicit unimodular basis of the cusp coordinate model, the recorded coordinates include odd entries, again showing $\lambda\notin2(U\oplus E_8^2)$ (`computations/reports/coble_cusp2-quotient-imprimitivity.py`). [@AE23, Theorem 3.13] therefore gives the stated two ends. [@AEGS25, Example 4.16] is a different degeneration at cusp $41$.
- **<1>2.** [@AE23, Proposition 3.3(2)] gives $E^2|_{V_1}+E^2|_{V_2}=2g(E)-2=0$. Proposition 3.3(1) gives $K_{V_i}=-E$ at an end. Component preservation gives no isomorphism between $(V_1,E)$ and $(V_2,E)$, so their two normal degrees need not be equal. The statement therefore retains only the displayed sum, not a numerical value of $E^2|_{V_i}$ or $K_{V_i}^2$ and no derived Picard rank.
- **<1>3.** Because $245$ is single-rectangled, [@AEGS25, Proposition 4.8] preserves every component under the regular half-divisor hypothesis. This supplies no identification of the quotient with a retained stable component; that comparison is addressed separately.
- **<1>4.** Q.E.D. [Steps <1>1--<1>3 preserve the primitive/two-component arithmetic, retain the d-semistability sum, and delete the false equal-normal-degrees inference and its consequences.]
:::

Neither @thm:cusp2-no-regular-coble-involution nor @cons:coble-involution produces a model on which $\iota_{\mathrm{Co}}$ is regular: the first is a conditional on a smooth model carrying three curve classes, and the second asserts an isometry of the K3 lattice. In particular the dlt model of [@AEGS25, Remark 4.11] is a dlt model for a birational Enriques involution and is not by itself a regular Coble action, a conductor identification or a stable Coble contraction. That model is @prob:cusp2-equivariant-contraction.

::: {.remark #rmk:cusp2-245-three-objects title="Three objects at 245"}
Three objects have to be kept apart here.
(i) The *Kulikov half-divisor central fibre* $X_0=V_1\cup_E V_2$ of @prop:cusp2-245-typeii-model, under the regular-model hypothesis: one elliptic double curve and two preserved end components.
(ii) Its *nonnormal Enriques quotient* $Z_0=X_0/\iota_{\mathrm{En}}$, with normalization $W_1\sqcup W_2$, rational conductor $D$, four $A_1$ points on each normalized end, and the local indices proved in @prop:cusp2-typeii-normalization. [@AEGS25, Proposition 4.8] states for the total family that $K_{\mathcal Z}+\epsilon\mathcal R_{\mathcal Z}$ is relatively big and nef over $C$ and that $\mathcal R_{\mathcal Z}$ contains no log canonical centre.
(iii) The *retained stable output* of [@AEGS25, Corollary 4.9], namely the central fibre of $\operatorname{Proj}_C\bigoplus_{n\ge0}H^0(\mathcal Z,n\mathcal R_{\mathcal Z})$, whose normalized Enriques stable-component type is supplied by @prop:cusp2-typeii-normalization from §7.4 and Lemma 6.5(3), not by identifying it with an end of (ii).
:::

::: {.proposition #prop:cusp2-245-central-section-ring title="The central section ring at 245"}
Let $A=\mathcal O_{C,0}$, and let $(\mathcal Z,\mathcal R_{\mathcal Z})$ be a regular half-divisor model as above, after shrinking $C$ if necessary.
Put $Z=Z_0$, and let $\mathcal L=\mathcal O_{\mathcal Z}(r\mathcal R_{\mathcal Z})$ and $L=\mathcal O_Z(rR_{Z_0})$ for a positive Cartier multiple $r$.
Then:
1. $H^i(Z,L^{\otimes m})=0$ for every $i>0$ and $m>0$;
2. if $t$ is a uniformizer of $A$, restriction gives a graded isomorphism
   \[
   \left(\bigoplus_{m\ge0}H^0(\mathcal Z,\mathcal L^{\otimes m})\right)\otimes_A A/(t)
   \xrightarrow{\sim}
   \bigoplus_{m\ge0}H^0(Z,L^{\otimes m});
   \]
   consequently the central fibre of the output of [@AEGS25, Corollary 4.9] is $\operatorname{Proj}\bigoplus_{m\ge0}H^0(Z,L^{\otimes m})$;
3. $L$ is semiample.
No single normalization, an elliptic conductor, or a formula for $\deg(L|_D)$ is used in these assertions.
::::

::: {.proof}
- **<1>1.** The finite quotient of the smooth total space $\mathcal X$ by $\iota_{\mathrm{En}}$ is klt by the finite-cover criterion [@KM98, Proposition 5.20].
  Work with the pair $(\mathcal Z,0)$. By [@AEGS25, Proposition 4.8 and its proof], $K_{\mathcal Z}$ is numerically trivial and $K_{\mathcal Z}+\epsilon\mathcal R_{\mathcal Z}$ is relatively big and nef over $C$.
  Hence $\mathcal R_{\mathcal Z}$ is relatively big and nef. For every $m>0$, $m\mathcal L-K_{\mathcal Z}$ is relatively nef and log big over $C$.
  Fujino's relative vanishing theorem gives
  \[
  R^if_*\mathcal O_{\mathcal Z}(m\mathcal L)=0,\qquad i>0,
  \]
  and hence $H^i(\mathcal Z,\mathcal L^{\otimes m})=0$ over the affine local base [@Fuj14, Theorem 1.10].
  This argument uses the total zero boundary. It does not assert numerical triviality for the central $K_Z$ and does not substitute a pair whose boundary contains the conductor into Fujino's Definition 2.3.
- **<1>2.** For $m>0$, flatness gives the exact sequence
  \[
  0\to\mathcal L^{\otimes m}\xrightarrow{t}\mathcal L^{\otimes m}\to L^{\otimes m}\to0.
  \]
  Its long exact sequence, together with <1>1, gives both $H^i(Z,L^{\otimes m})=0$ for $i>0$ and the required restriction isomorphism in degree $m$.
  In degree zero, proper flatness and the connected integral generic fibre give $H^0(\mathcal Z,\mathcal O_{\mathcal Z})=A$, while connectedness, reducedness and projectivity of $Z$ give $H^0(Z,\mathcal O_Z)=\bC$.
  Restriction identifies these unit components and preserves multiplication. Taking a Veronese does not change relative Proj, and relative Proj commutes with this base change, proving the second assertion.
- **<1>3.** Apply Fujino's relative basepoint-free theorem to $(\mathcal Z,0)$ with $\mathcal L$ and real coefficient $a=1$: $\mathcal L$ is relatively nef and $\mathcal L-K_{\mathcal Z}$ is relatively nef and log big over $C$.
  Consequently $\mathcal O_{\mathcal Z}(m\mathcal L)$ is relatively generated for $m\gg0$ [@Fuj14, Theorem 1.16], so its central restriction $L$ is semiample.
  The computation is entirely on the total family and is independent of whether the rectangle case fixes or flips the Type II segment.
- **<1>4.** Q.E.D. [<1>1 gives total vanishing, <1>2 gives central vanishing and the total-to-central comparison, and <1>3 gives semiampleness. No conclusion about a particular effective null curve or the conductor degree follows.]
::::

::: {.proposition #prop:cusp2-245-null-curves-on-positive-ends title="Null curves on a positive smooth rational end"}
Let $V$ be a smooth projective rational surface with $K_V=-E$ for an integral elliptic curve $E$, and let $H$ be a big, nef divisor class on $V$. Every integral curve $C\subset V$ with $C\ne E$ and $H\cdot C=0$ is smooth rational and has exactly one of
\[
(C^2,E\cdot C)=(-1,1)\qquad\text{or}\qquad(-2,0).
\]
Their full intersection matrix is negative definite. If $\sigma\in\operatorname{Aut}(V)$ preserves $H$ and $E$, it preserves this null-curve set and its intersections.
In particular, this applies to a smooth preserved end of a Kulikov model only after its positive big nef restriction has been identified; it does not produce that restriction or say which end is retained. It says nothing about whether $E$ itself is null, which must be decided from $E^2$ and $H\cdot E$ in the realized model.
:::

::: {.proof}
- **<1>1.** Since $H$ is big, Hodge index gives $C^2<0$. Since $C\ne E$ and $E$ is integral, $E\cdot C\ge0$. Adjunction with $K_V=-E$ reads
  \[
  C^2-E\cdot C=2p_a(C)-2.
  \]
  The left side is at most $-1$, while the right side is at least $-2$. Hence the two displayed solutions are the only integer possibilities, and in either case $p_a(C)=0$. An integral curve of arithmetic genus zero is a smooth rational curve.
- **<1>2.** Every numerical linear combination of these null classes lies in $H^\perp$. Hodge index for a big line bundle makes the intersection form on that orthogonal complement negative definite, so the full intersection matrix is negative definite. No claim is made here about finiteness of a family of numerical classes until an actual configuration is supplied. The invariance under $\sigma$ follows from $\sigma(H)=H$ and $\sigma(E)=E$, together with functoriality of intersections under automorphisms.
- **<1>3.** For $C=E$, the comparison $E\cdot C\ge0$ becomes the potentially negative number $E^2$, so <1>1 supplies no null-curve alternative. Knowledge of $E^2$ and of $H\cdot E$ in the actual model is therefore indispensable for deciding whether the conductor contracts. This is why neither positivity nor non-contraction of the conductor is asserted without that geometric input, and no formula $E^2=0$ is assumed.
- **<1>4.** Q.E.D. [Steps <1>1--<1>2 give the two alternatives and negative definiteness; <1>3 separates the boundary curve and excludes the positivity inference used in the withdrawn exchanged-end model.]
:::

::: {.problem #prob:cusp2-245-stable-conductor-comparison title="Required explicit retained conductor at 245"}
For a chosen realization of the Type II degeneration, identify the normalized map from the nonnormal central quotient $Z_0$ of @prop:cusp2-typeii-normalization to the central stable fibre of @prop:cusp2-245-central-section-ring. State which curves and conductor strata are contracted, how the resulting normalized component is identified with the index-two ${}_2\widetilde B_8$ surface of [@AEGS25, §7.4 and Lemma 6.5(3)], and give the retained total double boundary, the gluing parameters and the four branch-point coordinates explicitly.
The component type, exact order-two retained normalized log class, and recovery of the Enriques Baily--Borel modulus through [@AEGS25, Theorem 5.9] are already supplied by @prop:cusp2-typeii-normalization. The remaining modulus datum for this specialized degeneration is the explicit marked four-point set, not another proof that its branched double cover recovers $j(E)$. Do not infer that marked set from the bare Type II ray, or use the hypothetical exchanged-end branch family as if it were a cusp-$245$ smoothing. The type $\widetilde D_{10}''$ belongs to the index-one cover $Z'$.
The component classification does not require the former exchanged-end branch-family calculation. Those alternate end models were not cusp-$245$ smoothings and are withdrawn as evidence about this problem. No regular model with $\iota_{\mathrm{Co}}=w_{\alpha_{10}}\iota_{\mathrm{En}}$, fixed curve, conductor or direct Coble stable pair follows from this Enriques stable-component type; @prob:cusp2-equivariant-contraction, @prob:algebraic-extension, @prob:dlt-quotient, @prob:stable-proj and @prob:component-classification remain separately open in full generality.
@prop:cusp2-245-null-curves-on-positive-ends separates the arithmetic restriction from the missing geometric input. To apply it, one must provide all of the following for a **genuine realization** of the marked family: actual component effective polarization classes and the positive restriction; the complete effective null configurations and their boundary intersections; the normalized contraction and the induced conductor pushout; and the explicit gluing parameters and four-point coordinates of the chosen realization. The sources read here do not supply that realization by merely giving a $\widetilde D_{16}$ diagram, its central section ring, a Baily--Borel curve, or a different central-fibre example.
If regular Coble compatibility is used, the realization must additionally furnish a regular $\iota_{\mathrm{Co}}$ with prescribed lattice action, effective fixed curve and preserved ramification. A reflection of the transcendental lattice does not by itself establish this. On a smooth model carrying actual curves $C_9,C_{10},C_{11}$ of @thm:cusp2-no-regular-coble-involution, $w_{\alpha_{10}}$ sends an effective component to a class with negative intersection with $C_9$, so one must construct the appropriate contracted/dlt model before claiming the third regular action. The missing construction is consequently the root-effective marked divisor model with explicit component periods, gluing and any contraction on which all required regular involutions commute, not another theorem of rectangle-independent cohomology or of abstract $\widetilde D_{16}$ component types.
::::
::: {.proposition #prop:cusp2-typeii-coble-root title="The Coble root at the null point is the hyperbolic-plane root $\alpha_{10}$"}
At the null point of @prop:cusp2-root-wall-stable-type the class $\alpha_{10}$ is a $(-2)$-vector of $\overline T_{\mathrm{En}}$ and a root of a hyperbolic plane. Let $v$ be the left side of the printed relation of [@AEGS25, (3.3)] and $K$ the right side minus the left side, so that $K$ generates the kernel of the Gram matrix of [@AEGS25, Figure 5]. Then
\[
v^2=0,\qquad (v,\alpha_{10})=1,\qquad J(v)-v=-K,
\]
so $v$ is $J$-invariant modulo (3.3); with $e=\alpha_{10}+v$ and $f=v$ one has $e^2=f^2=0$, $e\cdot f=1$ and $\alpha_{10}=e-f$. The class $\alpha_{10}$ is therefore the Coble root of @prop:coble-and-unigonal-heegner-divisors(1).
The Enriques involution acts on $T_{\mathrm{dP}}$ as $-I$, where $I$ is the lift of the folding $J$ to an involution of $T_{\mathrm{dP}}$ with $T_{\mathrm{dP}}^{I=1}=T_{\mathrm{En}}$ [@AEGS25, Lemma 3.11], and $\overline I_{\mathrm{En}}=-J$ is the same relation on the quotient $\overline T_{\mathrm{dP}}$ [@AEGS25, Lemma 3.4 and Definition 3.5]. Since $\alpha_{10}\in T_{\mathrm{dP}}$ is $I$-fixed, $I_{\mathrm{En}}(\alpha_{10})=-\alpha_{10}$: the sign is forced by $T_{\mathrm{dP}}^{I=1}=T_{\mathrm{En}}$ on one lattice, not compared across the quotient. Hence the composite $I_{\mathrm{Co}}=w_{\alpha_{10}}I_{\mathrm{En}}$ fixes $\alpha_{10}$, and modulo (3.3) the classes $\pm\alpha_{10}$ are the only $(-2)$-classes it fixes. This identifies fixed $(-2)$-vectors in this cusp-lattice representation. Identifying one of them with a fixed effective curve on a component of a degeneration requires the specialization and action comparison of @prob:cusp2-primed-marking-dictionary; it does not follow from this lattice calculation.
:::

::: {.proof}
- **<1>1.** The three identities hold for $v=3\alpha_1+2\alpha_2+4\alpha_3+6\alpha_4+5\alpha_5+4\alpha_6+3\alpha_7+2\alpha_8+\alpha_9$ and $K$ the difference of the two sides of [@AEGS25, (3.3)]; $K$ generates the kernel because the Gram matrix of the $19$ roots has rank $18$. Expanding then gives $e^2=f^2=0$, $e\cdot f=(v,\alpha_{10})+v^2=1$ and $e-f=\alpha_{10}$, and $\alpha_{10}\in\overline T_{\mathrm{En}}$ because $J$ fixes it. [Computation `computations/reports/coble_cusp2-typeii-coble-root.py`, run recorded beside it; @prop:coble-and-unigonal-heegner-divisors(1) identifies the Coble root with the $(-2)$-vector of $T_{\mathrm{En}}$.]
- **<1>2.** $I_{\mathrm{En}}=-I$ with $T_{\mathrm{dP}}^{I=1}=T_{\mathrm{En}}$ is [@AEGS25, Lemma 3.11], and its quotient form $\overline I_{\mathrm{En}}=-J$ is [@AEGS25, Lemma 3.4 and Definition 3.5]; since $\alpha_{10}\in T_{\mathrm{En}}$ is $I$-fixed, $I_{\mathrm{En}}(\alpha_{10})=-\alpha_{10}$ and $I_{\mathrm{Co}}(\alpha_{10})=\alpha_{10}$, and $I_{\mathrm{Co}}$ commutes with $I_{\mathrm{Nik}}=J$ (@cons:coble-involution). On the span of the $19$ roots its $(+1)$-eigenspace is spanned by $\alpha_{10}$ and the nine differences $\alpha_{20-k}-\alpha_k$, which are orthogonal to $\alpha_{10}$ and of square $-4$, with radical generated by $K$; a fixed vector is therefore $x=a\alpha_{10}+y$ with $y$ in the difference lattice, so $x^2=-2a^2+y^2$ with $y^2\le0$ and $y^2=0$ only for $y\in\bZ K$. Then $x^2=-2$ forces $a=\pm1$ and $x=\pm\alpha_{10}$ modulo (3.3).
- **<1>3.** Q.E.D. [Steps <1>1–<1>2 identify the Coble root and the signs and fixed vectors of the specified lattice actions; they do not identify a component Picard action.]
:::

::: {.theorem #thm:cusp2-no-regular-coble-involution title="Conditional effectivity obstruction on one smooth surface"}
Let $X$ be a smooth projective surface with irreducible curves $C_9,C_{10},C_{11}$ and classes $\alpha_9,\alpha_{10},\alpha_{11}\in\mathrm{NS}(X)$ satisfying $\alpha_{10}^2=-2$, $(\alpha_{10},\alpha_9)=(\alpha_{10},\alpha_{11})=1$, and $(\alpha_9,\alpha_{11})=0$. Suppose $J$ is a specified lattice isometry on their span fixing $\alpha_{10}$ and exchanging $\alpha_9,\alpha_{11}$. Then no automorphism of $X$ acts on these classes as $w_{\alpha_{10}}$, $w_{\alpha_{10}}J$ or $-w_{\alpha_{10}}J$. In particular, two regular automorphisms of this one surface cannot have quotient action $w_{\alpha_{10}}$ on these classes.

The hypotheses concern actual effective classes in $\mathrm{NS}(X)$. A period-lattice action, a cusp-quotient action or a mirror visible-cycle action satisfies them only after an explicit comparison with this Néron–Severi representation.
:::

::: {.proof}
The first and second proposed actions send $\alpha_{10}$ to $-\alpha_{10}$. The third sends $\alpha_9$ to $-(\alpha_{11}+\alpha_{10})$. Each target has negative degree against an ample divisor on $X$, whereas an automorphism takes a nonzero effective divisor to a nonzero effective divisor. Thus none is induced by an automorphism. Alternatively $w_{\alpha_{10}}(\alpha_9)=\alpha_9+\alpha_{10}$ has intersection $-1$ with $C_9$, although it would have to be the class of a distinct irreducible curve. If two regular automorphisms had quotient action $w_{\alpha_{10}}$, their composition would contradict the first assertion.
:::

This theorem tests a proposed identification of the lattice action with a geometric action on a fixed smooth model. It does not prove that no genuine cusp-$245$ Coble model exists, or that resolving, blowing up, flopping or contracting cannot change the relevant effective classes and their specialization. Those operations must be followed through the comparison maps; preservation of the displayed hypotheses cannot be assumed.

::: {.problem #prob:cusp2-equivariant-contraction title="Realize the Coble involution and its stable quotient at the Type II null point"}
Construct the genuine marked cusp-$2$ Type II degeneration at $\ell=(0,1,0^7,0,0^7,1,0)$ with its direct Coble involution. After the permitted base change and modifications, prove regularity on the chosen model and construct the projective equivariant contraction, crepant for the specified log pair, whose quotient has the required $\frac14(1,1)$ local model and agrees with the KSBA limit as the Heegner parameter tends to zero.

Determine the actual contracted configuration, the fixed divisor and the conductor on the normalized stable quotient. In particular establish the proposed identification of the fixed curve with the period/cusp class $\pm\alpha_{10}$ through the maps of @prob:cusp2-primed-marking-dictionary, and decide whether its image is the conductor, branch divisor, or a distinct locus in the relevant model. These are distinct geometric assertions, not consequences of the same diagram label. A negative answer to a proposed identification must concern this actual family and comparison, and must lead to the corrected construction of its stable limit.

The full target includes compatibility of both involutions, the exceptional-root data and the limiting polarization with the contraction. The local quotient formula @prop:local-quarter and the Enriques component type @prop:cusp2-typeii-normalization are inputs; they do not supply the required global realization.
:::

The displayed $A_3$ pairing of $\alpha_9,\alpha_{10},\alpha_{11}$ does not by itself supply a contractible equivariant curve configuration. If these are identified with the actual effective classes and actions of @thm:cusp2-no-regular-coble-involution, the effectivity obstruction must be resolved in the choice of model or the action comparison. A calculation in the period or cusp lattice alone neither constructs that configuration nor rules out all genuine models.

::: {.remark #rmk:cusp2-delpezzo-negates title="Period anti-invariance is not an action on effective component curves"}
On the period lattice $T_{\mathrm{dP}}$, [@AEGS25, Lemmas 3.4 and 3.11] give $I_{\mathrm{dP}}=-\mathrm{id}$ and $I_{\mathrm{En}}=-I$, with $T_{\mathrm{dP}}^{I=1}=T_{\mathrm{En}}$. These are statements about that representation and its induced cusp quotient. They do not say that the del Pezzo involution negates effective curve classes on the components of a divisor model. Identifying a cusp root with a mirror visible cycle or an actual component curve requires specifying the different lattices, specialization maps and equivariance; the signs need not be transferred by using the same symbol $\alpha_i$.

In [@AEGS25, Theorem 4.6] the regular involutions of the general divisor model act on the threefold over the base. Their restrictions to its invariant central fibre are regular: base change of an automorphism and of its inverse again gives inverse morphisms. Thus a regular threefold involution cannot become only birational upon restriction to that central fibre. The birational actions on more general models discussed in [@AEGS25, Remark 4.11] concern a different model and require the stated modifications. Neither assertion constructs the additional Coble involution sought here.
:::

::: {.warning #warn:cusp2-wall-typeII title="The earlier Type III ${}^{\prime}A'_{15}$ reading of this wall is a departure"}
An earlier form of @prop:cusp2-root-wall-stable-type asserted that the same specialization is Type III with relevant elliptic diagram ${}^{\prime}A'_{15}$ and folded Enriques stable label ${}_2'B'_8$. That assertion is refuted by the identity $\lambda^2=0$ of <1>1: [@AEGS25, Definition 5.1] calls the "rays $R_{\ge0}v$ generated by vectors with $v^2=0$ on the boundary of $C_\QQ$" the Type II rays, so the point is not in a Type III cone and the diagram of [@AEGS25, Figure 18] is not its diagram. The earlier reading came from the folded Enriques diagram: the folded root $\alpha_2+\alpha_{18}$ is indeed relevant [@AEGS25, Definition 5.4], but relevance of a folded root does not make the unfolded subdiagram elliptic. The wall $\ell_{10}=0$ does carry Type III points, and exactly two $J$-stable zero sets consist solely of a $15$-node path: $\ell_1=\ell_2=\ell_{18}=\ell_{19}=1$ with $\ell_3=\cdots=\ell_{17}=0$ gives $\lambda^2=6$ and the equatorial chain $\alpha_3,\ldots,\alpha_{17}$, while $\ell_2=\ell_3=\ell_{17}=\ell_{18}=1$ gives $\lambda^2=8$ and the chain $\alpha_1,\alpha_4,\ldots,\alpha_{16},\alpha_{19}$, whose two off-equator vertices are the ends and which is the primed configuration ${}^{\prime}A'_{15}$; on that chain the Coble root $\alpha_{10}$ is the middle vertex. Larger zero sets also carry the primed $15$-node path: at $\ell_3=\ell_{17}=1$ the invariant has $\lambda^2=4$ and $G=\{\alpha_2\}\sqcup\{\alpha_{18}\}\sqcup\{\alpha_1,\alpha_4,\ldots,\alpha_{16},\alpha_{19}\}$, the disjoint union $2A_1\sqcup{}^{\prime}A'_{15}$, so the count above is of the pure $15$-node zero sets, not of every stratum carrying that subdiagram. The primed point, not the null point, is where the direct Coble normalization of @prob:component-classification can be posed.
:::

This proposition places the named point on the Type II boundary of the cusp-$2$ fan, so it gives no Type III component at which the direct Coble normalization in @prob:component-classification could be read; Type II dual complexes still carry double curves, and the fixed-curve and quotient data at this point remain undetermined. At the primed Type III point $\ell_2=\ell_3=\ell_{17}=\ell_{18}=1$ the relevant component is ${}^{\prime}A'_{15}$, and the direct problem there still requires the fixed $(-2)$-curve in an explicit ${}^{\prime}A'_{15}$ configuration, the induced involution on that configuration, and the double-curve identifications giving the conductor.

### The Coble marking at the primed Type III point {#sec-primed-marking}

::: {.proposition #prop:cusp2-primed-coble-marking title="Conditional curve location in the primed ${}^{\prime}A'_{15}$ configuration"}
Let $\ell_2=\ell_3=\ell_{17}=\ell_{18}=1$ and all other $\ell_i=0$, so that $G=\{\alpha_1,\alpha_4,\ldots,\alpha_{16},\alpha_{19}\}$ is the fifteen-node path $\alpha_1-\alpha_4-\cdots-\alpha_{16}-\alpha_{19}$. Then, modulo the curve-level visible-curve dictionary of @prob:cusp2-primed-marking-dictionary, the class $\alpha_{10}$ is the class of the middle $(-2)$-curve $C_{10}$ of the ${}^{\prime}A'_{15}$ configuration of the central fibre: $C_{10}$ is an interior curve of that component, it meets the curves $C_9$ and $C_{11}$ once each and no other curve of the configuration, and it is the unique curve of the configuration with class $\alpha_{10}$.
:::

::: {.proof}
- **<1>1.** $G$ is the path above and $\alpha_{10}$ is its eighth vertex; its only neighbours in $G$ are $\alpha_9$ and $\alpha_{11}$, with $(\alpha_{10},\alpha_9)=(\alpha_{10},\alpha_{11})=1$ and $(\alpha_{10},\alpha_i)=0$ for the remaining $i\in G$; $J$ fixes $\alpha_{10}$ and swaps the two halves. [Computation `computations/reports/coble_cusp2-primed-marking.py`.]
- **<1>2.** Perturb $\ell_{10}=\varepsilon>0$ with the other coordinates fixed. What the sources give is the *class-level* statement, not a surface: $\alpha_{10}$ is a root of the cusp lattice, so $\alpha_{10}^2=-2$ [@AEGS25, Figure 5]; $\ell_{10}=\lambda\cdot\alpha_{10}$ [@AEGS25, Definition 4.1]; and under the mirror identification $\varphi_*[\omega]=\lambda$ [@AET23, Theorem 2.43], $[\omega]\cdot\alpha_{10}=\ell_{10}=\varepsilon$, so the symplectic area tends to $0$ as $\varepsilon\to0$. The generic visible-surface construction is not available at this edge: [@AET23, Construction 2.39] starts from a generic $IAS^2$ and [@AET23, Example 2.41] computes the square $-2$ from two nodal fibres, whereas the two ends of the $\alpha_{10}$ edge at Example 4.15 are the charge-$10$ $D_8$ components, of type $I(2,2,6)$ [@AET23, Table 2]. Their total monodromy is a product $M_u^2M_v^2M_w^6$ of unit shears along the three rays: for $u=(1,0)$, $v=(0,1)$, $w=(-1,-1)$ the unit shears $M_u=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $M_v=\begin{pmatrix}1&0\\-1&1\end{pmatrix}$, $M_w=\begin{pmatrix}0&1\\-1&2\end{pmatrix}$ give $M_u^2M_v^2M_w^6=\begin{pmatrix}3&-4\\4&-5\end{pmatrix}$ with $\det(M-\mathrm{id})=4\ne0$, so there is no nonzero invariant vector and no constant field along the edge satisfies the boundary condition of Construction 2.39. The class-level statement is therefore the whole of what the sources supply here; realizing it as a curve is the dictionary of @prob:cusp2-primed-marking-dictionary.
- **<1>3.** Assume the curve-level dictionary stipulated in the proposition: the selected root lattice maps isometrically to the classes of the actual exceptional curves in the specified component, with the decorations and boundary intersections stated in @prob:cusp2-primed-marking-dictionary. Under this hypothesis $\alpha_{10}$ maps to the middle curve $C_{10}$. The diagram-level descriptions in [@AE22, §§"Colliding singularities and non-generic type III models", "Visible curves on IAS"] motivate that comparison; they do not supply the missing specialization map or its compatibility with the Coble involution in this collision.
- **<1>4.** Two distinct irreducible curves cannot share a $(-2)$-class: their intersection would equal $-2$. The classes of the configuration's curves are the root basis of the $A_{15}$ lattice, so the curve of class $\alpha_{10}$ is the vertex $\alpha_{10}$ of the path.
- **<1>5.** That curve is interior to the component and meets only $C_9$ and $C_{11}$: the chain curves are the exceptional curves of the resolution of the component's canonical model, and adjunction with $K_V=-D$ gives $-2=E_i^2+K_V\cdot E_i=E_i^2-D\cdot E_i$, that is $E_i\cdot D=2+E_i^2=0$, for each of them, so the chain is disjoint from the anticanonical cycle $D$; and $(E_i,E_j)$ is the $A_{15}$ Cartan pairing, so $C_{10}$ meets exactly its two neighbours, once each.
- **<1>6.** Q.E.D.
:::

The marking therefore does not rest on the position of $\alpha_{10}$ in a Dynkin diagram: what places the curve is its class $\alpha_{10}$, identified through the curve-level dictionary of @prob:cusp2-primed-marking-dictionary, and <1>5 says what kind of curve it is. If $\iota_{\mathrm{Co}}$ fixes $C_{10}$ pointwise then its image is the branch curve $C=\psi(C_{10})$, with $\psi^*C=2C_{10}$ and $C^2=2C_{10}^2=-4$ [@prop:quasipolarization, @prop:antibicanonical-system]. The pointwise fixation is *not* proved here, and neither is the action of $\iota_{\mathrm{Co}}$ on the double curves or the conductor: those are @prob:algebraic-extension together with @prob:dlt-quotient. What the construction does give on the double curves is their indexing by the remaining roots and the *Enriques* folding $J:\alpha_k\mapsto\alpha_{20-k}$ on them [@AEGS25, Proposition 4.5], which is not the Coble involution.

One labelling the sources do not fix: the two ends of the chain are labelled by $\alpha_1$ and $\alpha_{19}$ only up to the folding $J$, which fixes $\alpha_{10}$ and exchanges them. Every datum recorded at this point — the Gram matrix of Figure 5, $\ell$, the polarized $IAS^2$, the induced action on visible classes, the zero set, the charge data of Example 4.15 and the folded label ${}_2'B'_8$ — is $J$-invariant, so no argument from the sources distinguishes the end $C_1$ from the end $C_{19}$. The marking of $\alpha_{10}$ is unaffected, since $J$ fixes it.

The charge bookkeeping is consistent with this and does not enter the proof. At Example 4.15 the two ends of the $\alpha_{10}$ path are the two charge-$10$ components; that is not read off the figure but follows from [@AE22, `def:charge` and `thm:friedman-miranda`] together with the component list of [@AEGS25, §4.4]: $(V_1,D_1)$ and $(V_4,D_4)$ are toric, so $Q=0$; $(V_2,D_2)\cong(\mathbb F_1,\hat L+C)$ has $\hat L^2=1$, $C^2=3$ and $Q=12+(-1-3)+(-3-3)=2$, and its two copies contribute $4$; the two copies of $V_3$ are isomorphic and share $24-4=20$, so each has charge $10$. At the primed point no component list is given, so the analogous corner-by-corner split is not an independent input; what the sources give is the component's charge, $n+3=18$ for the $(1+1)$ shape ${}^{\prime}A'_n$ [@AE22, Table "Types of $ADE$ surfaces"], together with the total $24$, and $J$ would split whatever charge sits at the vertex evenly between the two ends of the collapsed path. No step of the marking uses either count.

::: {.problem #prob:cusp2-primed-marking-dictionary title="Specialization, visible cycles and effective component curves"}
For the actual null Type II and primed Type III realizations, construct and compare all maps needed to pass from a period root to the proposed effective curve and involution action. Keep distinct:

1. the full K3 cohomology/period-lattice representation and its isotropic cusp quotient;
2. the mirror homology class and visible-cycle realization on the integral-affine model, including the singularity collision;
3. the root lattice of the actual $ADE$ configuration in $\mathrm{NS}(V^\nu)$ of a specified normalized central component;
4. the restrictions of the regular or birational algebraic involutions on the chosen divisor model, its contractions and its normalized quotient.

Specify the domain on which each specialization or mirror map is defined, its kernel and any saturation, its pairing and sign convention, and its compatibility with the relevant involution. In particular, do not posit a map from every period class to an effective component divisor. For the selected vanishing roots, prove the required bijection with actual $(-2)$-curves, preservation of intersection numbers, boundary/disjointness and priming decorations, and the uniqueness up to the stated decorated-diagram automorphisms. Determine which curves are fixed pointwise, exchanged or contracted, and identify their branch and conductor images separately.

The area identity $\lambda\cdot\alpha_i=\ell_i$, a collision graph and a cusp-lattice fixed-vector calculation do not supply those comparisons. The full dictionary is needed for the unconditional marking in @prop:cusp2-primed-coble-marking and for the actual contraction in @prob:cusp2-equivariant-contraction. Its general Coble realization is part of @prob:affine-realization and @prob:algebraic-extension, with the actual affine construction and compatible triangulation as inputs.
:::

### Required realization theorem {#sec-affine-realization}

::: {.problem #prob:affine-realization title="Which marked integral-affine spheres occur as actual Coble degenerations?"}
For every sufficiently divisible monodromy invariant in each direct Coble cusp chamber, is there a K3 divisor model $(\mcx,\mcr,\mce)\too(C,0)$ realizing the prescribed marked sphere as its dual complex? Which choices of component periods and gluing parameters realize its markings and extend its affine symmetries to the algebraic involutions of @prob:algebraic-extension? Conversely, does every direct Coble degeneration admit such a model after finite base change and an allowed dlt modification?
:::

The proof must include polygon closure, parity and divisibility conditions, triangulation, component periods, gluing parameters, and the realization of the exceptional class as a Cartier divisor or contractible ADE configuration.

## Required algebraic extension theorem {#sec-algebraic-extension}

An affine symmetry is not automatically an algebraic involution.
AEGS use limiting-period conditions and invariant component/gluing parameters to extend their involution over a general divisor model.
The Coble version must also retain the exceptional root.

::: {.problem #prob:algebraic-extension title="Required theorem (algebraic extension of the tuple of integral-affine data)"}
A general divisor model with direct Coble monodromy admits commuting regular involutions $\iota_{\Co}$ and $\iota_{\mathrm{dP}}$ such that

\[
\iota_{\Co}(\mce)=\mce,
\qquad
\iota_{\Co}(\mcr)=\mcr.
\]

The cohomological action is the prescribed labeled lattice action, the involutions commute on the total space, and equivariant simultaneous resolution and contraction are compatible with the family.
:::

A proof must not infer regularity solely from the action on the dual complex.
For special degenerations the initial action can be birational and may require contraction of ADE configurations before it becomes regular.

## The direct dlt Coble model {#sec-coble-dlt}

Assume the algebraic extension theorem.
Form the quotient $\widetilde{\mcv}:=\mcx/\iota_{\Co}$.

Let $\mcc$ be the divisorial branch locus descending from $\mce$, and let $\mcr_{\wV}$ be the quotient of the del Pezzo ramification divisor.
The natural crepant pair is

\[
\left(
\widetilde{\mcv},
\frac{1+\epsilon}{2}\mcc
 +\epsilon\mcr_{\wV}
\right).
\]

::: {.problem #prob:dlt-quotient title="Required theorem (direct dlt quotient)"}
After the prescribed dlt modification, the above pair is dlt over the base; its fibers are slc; the boundary contains no prohibited log canonical center; and

\[
K_{\widetilde{\mcv}}
 +\frac{1+\epsilon}{2}\mcc
 +\epsilon\mcr_{\wV}
\]

is relatively big and nef.
:::

The local analysis differs from the Enriques case because the Coble involution has a divisorial fixed locus on the resolved K3 model.
One must analyze fixed components, fixed double curves, triple points, and the interaction between $\mcc$ and the conductor.

## The stable contraction from the dlt model {#sec-relative-proj}

For an actual dlt family $f:\widetilde{\mathcal V}\to B$ constructed in @sec-coble-dlt, put
\[
D=K_{\widetilde{\mathcal V}/B}
  +\frac{1+\epsilon}{2}\mathcal C
  +\epsilon\mathcal R_{\widetilde{\mathcal V}}.
\]
For a positive integer $\ell$ clearing the Cartier indices, its relative log canonical algebra is
\[
\bigoplus_{m\ge0}f_*\mathcal O_{\widetilde{\mathcal V}}(m\ell D).
\]
Where finite generation, base change and the stable-pair hypotheses have been established, its relative Proj is the candidate stable contraction. This formula is not a construction of the central fibre or a classification of its components.

The geometric input is the decorated integral-affine sphere, its surgery and collision data, the associated divisor model, and the dlt quotient. Apply the construction and stable-contraction steps of [@AEGS25, §4.4, §4.6, Definition 4.7, Proposition 4.8 and Corollary 4.9], with the Coble hypotheses proved, and compare the resulting component types and gluing with [@AEGS25, §§6--7]. The regions in which stable combinatorial type is constant must then be related to the proposed semifan using [@AE23, Theorem 9.3] and the geometric argument of [@AEGS25, Theorem 5.9]. The [literature tree](#sec-coble-annotated-bibliography) identifies the upstream realization, surgery and divisor theorems.

::: {.problem #prob:stable-proj title="The stable contraction and its geometric classification"}
For every admissible Type II and Type III Coble degeneration constructed from the specified affine data, determine which curves, components and conductor strata the above log canonical model contracts. Prove the required relative generation and base change, identify the surviving component pairs and their gluing, and prove that the output is the stable family with the prescribed generic pair. Compare this family with $(V^\sharp,\epsilon R^\sharp)$ only after proving the resolved-to-contracted comparison of @qst:coble-resolved-contracted-ksba-comparison. Show that the construction realizes all the boundary types claimed in @prob:component-classification. These are the geometric obligations of research#669 and #740.
:::

## Component classification problem {#sec-component-classification}

The direct Coble quotient can produce surface components with branch boundary $C$, conductor boundary $D$, and ramification divisor $R$.
The appropriate normalized component datum is

\[
\left(
V,
D+\frac{1+\epsilon}{2}C+\epsilon R
\right).
\]

::: {.problem #prob:component-classification title="Which component pairs actually occur on the KSBA boundary?"}
Which finite Type III and affine Type II component pairs arise in direct Coble stable limits? For each type, what are its equations or toric model, involution, quotient singularities, branch divisors, decorations, and stable contraction? Which degeneration realizes each type, and why does every component of a direct stable limit occur in the classification?
:::

This is the Coble analogue of the AEGS ABCDE surface classification.
It cannot be obtained merely by replacing the Enriques involution in the existing tables: the resolved Coble involution has a fixed curve.

## Adapting AEGS examples {#sec-example-status}

::: {.proposition #prop:aegs-nonsimple-mirror-bottom-edge title="The non-simple mirror cusp $(18,0,0)_1$"}
The $0$-cusp $(18,0,0)_1$ of $\mcf_{(2,2,0)}$ corresponds to a non-simple mirror (@not:hyperbolic-polytope-setting) of $\mcf_{(2,2,0)}$.
At this cusp the integral-affine polarization $R_{\IA}\subset B(\ell)$ has no support on the bottom edge of the Symington polytope (@def:symington_polytope) $P(\ell)$, and the ramification divisor $R_0$ is empty on the corresponding components of the central fiber (@def:fiber-cofiber) $X_0$ [@AEGS25, §4.2].
:::

Three recipes adapt AEGS examples:

- start with the AEGS cusp-$3$ integral-affine model and impose one additional Coble-root equation;

- start with the cusp-$5$ model, where several crossed-root coordinates already vanish, and impose an independent Coble-root condition;

- start with the non-simple cusp-$2$ model and impose the appropriate white-root wall while retaining @prop:aegs-nonsimple-mirror-bottom-edge.

An example must specify the integral root, the visible path, the compatible triangulation, the component periods and gluings, the two algebraic involutions, all quotient singularities, and the final $R^\sharp$-trivial contraction.

## Fans, semifans, and semitoroidal compactifications {#sec-semifans}

### Coxeter fans and generalized Coxeter semifans {#sec-generalized-coxeter}

Let $M$ be a hyperbolic cusp lattice, $W$ a reflection group, and $C$ a fundamental chamber.
The Coxeter fan consists of the $W$-translates of $C$ in the rational closure of the positive cone.
If the chamber has finite volume, this is a rational polyhedral fan.

Suppose the simple roots are partitioned into relevant and irrelevant roots.
Let $W_{\mathrm{irr}}$ be generated by the irrelevant reflections.
The generalized chamber is

\[
C_{\mathrm{gen}}
 =\Union_{w\in W_{\mathrm{irr}}}wC.
\]

Its $W$-translates form the generalized Coxeter semifan.
Geometrically, a root is relevant only if crossing its wall changes the stable pair after the relative Proj.

### Direct Coble semifans {#sec-direct-semifans}

Assume that the direct cusp groups and Coxeter chambers have been computed.
For each direct Coble $0$-cusp, define a root to be relevant if a general crossing of its wall changes at least one of the following stable data:

1. the support or degree distribution of $R^\sharp$;

2. the branch curve or exceptional-root contraction;

3. the normalization components or conductor gluing;

4. the number of surviving double curves or components; or

5. the isomorphism class of the relative Proj.

::: {.problem #prob:direct-semifan title="Required theorem (direct Coble semifan)"}
The maximal regions of combinatorial constancy of direct Coble stable pairs are exactly the cones of the generalized Coxeter semifan obtained from the direct Coble Coxeter diagram of @prob:coxeter-completeness and the intrinsic relevance marking.
:::

At the four arithmetic $0$-cusps of $\bD(T_\Co)/R_{\gent}$, @thm:coble-pair-semifan determines the **restricted Enriques semifans**, with the effective marking supplied by @thm:semifan-restriction. The group and non-splitting theorems identify these four arithmetic cusp orbits. This proves the cone calculation and the normalized arithmetic Heegner restriction; it does not prove @prob:direct-semifan for the independently defined direct Coble stable pairs.

For the direct problem, construct the actual degenerations and recover their divisor, component, branch and conductor data (@prob:algebraic-extension and @prob:component-classification; research#669/#740). Then prove constancy and separation on the claimed maximal convex cones (research#768). At the unpolarized arithmetic cusp, @thm:coble-coxeter-semifan supplies the Coxeter fan with one Type II ray, while @warn:coble-marking asks for the intrinsic root-to-curve dictionary. Neither quotient choice eliminates these geometric requirements.

The theorem must determine cusp by cusp whether the irrelevant reflection group is finite, whether the semifan is an actual fan, and whether any Type II parabolic component consists entirely of irrelevant roots.

### Normalized closure of a subtorus {#sec-subtorus-lemma}

The Heegner-restriction strategy uses the following standard toric fact.

::: {.lemma #lem:subtorus-normalization title="normalization of a subtorus closure"}
Let $N\subset M$ be a saturated (@def:saturation) sublattice of cocharacter lattices, let $T_N\subset T_M$ be the corresponding subtorus, and let $X_\torfan$ be a toric variety for a fan $\torfan\subset M_\bR$.
The normalization of the closure of $T_N$ in $X_\torfan$ is the toric variety associated with the induced fan $\torfan|_{N_\bR} =\{\sigma\intersect N_\bR:\sigma\in\torfan\}$, with the induced lattices saturated.
:::

::: {.proof}

This is standard in toric geometry; the saturation (@def:saturation) hypothesis enters in the last step.

The $T_M$-orbits of $X_\torfan$ correspond to the cones (@def:closed-cone) of $\torfan$, and the closure of $T_N$ meets exactly those orbits (@def:group-orbit) whose cone meets $N_\bR$ in a full-dimensional subset — that is, the closure is the union of the $T_N$-orbits indexed by the intersections $\sigma\cap N_\bR$.
Each such intersection is a cone in $N_\bR$ because $\sigma$ is a cone and $N_\bR\subseteq M_\bR$ is a linear subspace, and the intersections are closed under taking faces, so they form the fan $\torfan|_{N_\bR}$.
The toric variety of that fan is normal by construction, and it is the closure up to normalization; the two agree because $N$ is saturated in $M$, which is what makes $M/N$ torsion-free so that the intersections above are the faces of a genuine fan with saturated cones rather than only a rational polyhedral subdivision.
:::

This lemma is local and toric.
It does not by itself identify the normalized closure of a Heegner divisor in a semitoroidal arithmetic quotient.

### Semitoroidal normalization after the semifan theorem {#sec-semitoroidal-after-restriction}

@thm:semifan-restriction is a statement about cone complexes and markings, not about the normalization of a Heegner closure. Its hypotheses are the conditions that must be checked to identify a restricted generalized Coxeter semifan; the assertions about branch saturation, arithmetic compatibility, normalization, and nonidentification of Coble branches are not consequences of it. By contrast, the saturation, arithmetic compatibility, and normalized-closure inputs are supplied by separate arithmetic theorems; nonidentification of unnormalized Coble branches is neither proved nor required. In particular @thm:coble-semitoroidal-normalized-closure and @cor:coble-polarized-semitoroidal-closures prove the arithmetic restriction required by research#739; @thm:coble-restricted-semifan and @thm:coble-pair-semifan identify the resulting cone complexes.

::: {.remark #rmk:coble-arithmetic-restriction-normalization title="Hypotheses and normal form of the arithmetic Heegner restriction"}
The restriction theorem has the following exact scope.

1. It starts with a rational nondegenerate type-IV subdomain $V$ of signature $(2,n)$, $n\ge3$, in $V'$ of signature $(2,n')$, an integral congruence arithmetic group $G'$ on $V'$, and the **full image $H$ of the setwise subdomain stabilizer** on $V$. The source and target use compatible connected domain components, and $X=\bD(V)/H\to Y=\bD(V')/G'$ is required to be generically injective. A smaller level or geometric monodromy group cannot be substituted for $H$ without another argument. At a Coble root $\delta$, $V=\delta^\perp$ and $V'=T_\En\otimes\QQ$. The discriminant kernel supplies the required congruence property, and reflection in $\delta$ makes the full setwise stabilizer image $R_\gent$ (@cor:coble-polarized-semitoroidal-closures).
2. The object determined by the theorem is the **normalization** $Z$ of the reduced closure, not necessarily the reduced closure itself. It follows by using the AEGS normalization $(\overline{F}_{\En,2}^{\mathcal F}\to\overline{F}_{\En,2}$) and @cor:coble-degree-two-ksba-normalization that the same $Z$ is obtained from either the closure $W_\Delta$ in the AEGS semitoroidal compactification or its image $\bar\Delta$ in the KSBA compactification. Finiteness of the normalization map is used; boundary Torelli or nonidentification of marked roots is not.
3. The maximal cones are precisely the full-dimensional intersections of the ambient semifan cones with the Coble cusp subspaces, after saturated intersection; faces and rank-two collapsing data are induced as well. Merging across a codimension-one face of a common toroidal refinement is detected by contraction of the corresponding torus orbit, not by an arbitrary list of sliced chamber walls. At the Coble instance these are $\mathcal F^k\cap\delta^\perp$ for $k=2,3,4,5$, with the effective relevance markings and rank-two contraction subgroups computed in @thm:coble-pair-semifan. The resulting collection is toroidal at the first three and strictly semitoroidal at the fourth.
4. The actual degree-two monodromy group is $H^{+}=R_\gent\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, not $R_\gent$. The positive-parabolic correction @thm:o2-positive-parabolic-families proves that the four zero-cusp line orbits do not split. Thus the compactification just described also applies to the arithmetic quotient for the actual degree-two group on the chosen component. This does not identify every arithmetic interior point with a smooth degree-two Coble object; @lem:d2-degree-two-base supplies the precise classical locus and its counterexamples.
:::

The literal irrelevance criterion that used to accompany this section is false. At cusp $3$ the projected wall coming from the ambient irrelevant node $11$ is relevant: deleting that wall alone does not join the two opposite half-rays of the normal slice. The replacement is the dihedral rule @thm:semifan-restriction(3), followed by the explicit effective marks in @thm:coble-pair-semifan. This is why the restricted Enriques group can be infinite while the effective cusp-$3$ group is finite. The correct computation must intersect the **semifan**, including faces containing the subspace, rather than calling every intersection of a raw Coxeter wall with $\delta^\perp$ a new wall.

The failures and the replacements actually used are as follows.

| Incorrect or insufficient step | Evidence and replacement in use |
| :--- | :--- |
| Deduce the global arithmetic conclusion from the local subtorus lemma @lem:subtorus-normalization. | The lemma supplies only a toric chart. Use @thm:coble-semitoroidal-normalized-closure for the global toroidal-to-semitoroidal sandwich and for the contraction argument. |
| Replace the full induced setwise stabilizer by an arbitrary smaller level or by $R_\gent$ without the positive-component condition. | The normalized theorem requires the full setwise stabilizer. The actual degree-two application then uses @thm:gamma-co-is-the-stack-monodromy and the line-orbit correction @thm:o2-positive-parabolic-families separately. |
| Drop the normalization, or impose marked-root separation as a prerequisite for it. | Only the normalized closure is identified by @cor:coble-polarized-semitoroidal-closures. The geometric marked-root comparison remains @qst:cusp-five-stable-pairs and @conj:no_moduli_loss; it was never used by the normalized restriction. Re-marking a fixed Enriques pair changes the chosen Coble complement unless that datum is transported as well. No separation of decorated roots is inferred from equal or different cones. |
| Inherit every ambient relevant mark, or every ambient irrelevant mark, literally. | This fails at cusp $3$ node $11$; slicing already amalgamated chambers can also create a full-dimensional region rather than a wall. Intersect the semifan and apply @thm:semifan-restriction(3). @thm:coble-pair-semifan gives fans at cusps $2,3,4$, a nonfan at cusp $5$, and there two raw ideal-ray incidences with infinite effective irrelevant parabolic subgroup in the displayed chamber, before arithmetic orbit identification. |
| Include Sterk's cusp $1$, or descend the degree-two collection unchanged to the unpolarized stack. | The Coble root gives four arithmetic cusps over Sterk's cusps $2,3,4,5$, not cusp $1$. The degree-two collection is not $\Orth(T_\Co)$-invariant (@prop:coble-degree-two-semifan-not-invariant). @thm:coble-symmetrized-compactification gives the common-refinement arithmetic replacement; it is not an unpolarized KSBA moduli space, and the intrinsic marking at the unpolarized cusp remains open (@warn:coble-marking). |
| Read a Type II ray as the whole boundary modulus, or a point of the modular curve as a bare isotropic ray. | @thm:ia-data-verdict proves that the integral-affine data determine the stratum, not its point. Type II period and modulus data remain necessary even after the restricted cone and its rank-two contraction data are known. |
| Infer a regular direct Coble action on special models from AEGS Remark 4.11, or from @prop:cusp2-245-central-section-ring. | AEGS Remark 4.11 is a generic-model statement, and the section-ring result is only base change under a regular half-divisor model. Neither is required by the normalized arithmetic restriction. The Type II Enriques component/index/modulus recovery is separate; @prob:algebraic-extension, @prob:dlt-quotient, @prob:stable-proj and the full dlt/classification obligations of research#669 remain open in their original scope. #784's C1--C5 are a different folding problem and #860's class/lifting counts are not evidence for this mechanism. |

::: {.problem #prob:restricted-semifan title="Residual stable-pair constancy after arithmetic restriction"}
The normalized arithmetic restriction above does not settle the second assertion that used to be bundled here: identify the induced semitoroidal contractions with combinatorial constancy for a **specified direct Coble stable-pair family**. To state that comparison, one must name the regular action and stable divisor of that family and prove the required Heegner-specialization and normal-form identities. The marked-root comparison is @qst:cusp-five-stable-pairs: the arithmetic root must be realized as a defined decoration of actual Coble stable limits, with the same ambient marking convention and the same remaining degeneration data. A re-marking of one Enriques pair does not establish this comparison, and vanishing monodromy lengths do not by themselves impose the Coble Heegner equation on the punctured family. The direct comparison and #671's Target B remain open; neither follows from equality of arithmetic groups, nor from the section-ring base-change lemma.
:::

## The KSBA moduli space and the two target theorems {#sec-ksba-targets}

### The open KSBA moduli functor {#sec-open-ksba}

Let $\mathfrak M_{\Co,2}^{\circ}$ denote the image of $\mathfrak S_2$ in the KSBA stack of pairs after forgetting the auxiliary involution and polarization class, on the component under consideration. Determine this image as part of @prob:cover-singular-equivalence; it is not asserted to retain all the original data. Define $\overline{\mathfrak M}_{\Co,2}\uksba$ as its reduced closure with the fixed coefficient, volume and other numerical invariants of those pairs. Distinguish this stable-pair image from both $\mathfrak S_2$ and its cover presentation.

The divisor $R^\sharp$ must be defined universally as the divisorial fixed locus of the descended del Pezzo involution.
Choosing a divisor separately on each fiber does not define a moduli problem.

### Autonomous target theorem {#sec-autonomous-target}

::: {.problem #prob:autonomous-theorem title="Target theorem A: autonomous Coble compactification"}
For the specified direct degree-two functor, determine its open period image and prove a coarse period isomorphism with the quotient of that image by its universal geometric monodromy group. Determine the corresponding stack presentation separately, retaining or rigidifying the stated inertia and resolving the chamber ambiguity. The group cannot be defined as the denominator that makes the desired comparison work.

Construct the direct KSBA compactification and prove that its normalization is the semitoroidal compactification for the explicit direct Coble semifans. Determine all cusps, stabilizer chambers, Type II and Type III stable component pairs and their gluing, and the fan-versus-semifan loci. Prove the geometric realization and completeness of the boundary classification.

Complete the original unpolarized objective as well: construct the compactification and moduli interpretation of @qst:coble-unpolarized-compactification and prove its relationship to the degree-two and plane-presentation constructions. A theorem for one chosen polarization does not by itself supply this last assertion. Research#671 owns these complete targets.
:::

This theorem is logically independent of the Enriques Heegner comparison.
It requires direct analogues of the entire AEGS proof architecture.

::: {.theorem #thm:direct-period-misses-root-walls title="no period of the direct construction lies on a root divisor of $T_\Co$"}
Let $X$ be a projective K3 surface, $\iota$ a nonsymplectic involution of $X$, $h$ an ample class fixed by $\iota^*$, and $T\subset H^2(X,\ZZ)$ the $(-1)$-eigenspace of $\iota^*$.
Then $T\intersect\Pic(X)$ contains no class of square $-2$.

Consequently at every member $b$ of the direct one-node construction (@prop:one-node-family), with its Coble involution $\widehat\iota_{\Co,b}$, its invariant lattice $S_{\Co,b}$, its anti-invariant lattice $T_{\Co,b}=S_{\Co,b}^{\perp}$ and $A_b=2H_b-\alpha_b$, the lattice $T_{\Co,b}\intersect\Pic(\widehat X_b)$ contains no class of square $-2$.
Equivalently, the period of $\widehat X_b$ is orthogonal to no $(-2)$-vector of $T_{\Co,b}$: the image of the direct period map (@def:period-map) is disjoint from the $(-2)$-Heegner divisor of $T_\Co$.
:::

::: {.proof}
Let $\delta\in T\intersect\Pic(X)$ with $\delta^2=-2$.

*The ample class is orthogonal to $\delta$.*
The action $\iota^*$ is an isometry fixing $h$ and negating $\delta$, so
$$h\cdot\delta=(\iota^*h)\cdot(\iota^*\delta)=-h\cdot\delta,$$
an equality in $\ZZ$, hence $h\cdot\delta=0$.
At a member, $A_b$ is fixed by $\widehat\iota_{\Co,b}$, because $H_b$ and $\alpha_b$ are fixed by both involutions of the tuple (@sec-labeled-lattice-data, and @prop:tuple-of-the-construction for the members of the construction).
So $A_b\in S_{\Co,b}$, which is orthogonal to $T_{\Co,b}$: these are the two eigenspaces of an isometry, and for $s\in S_{\Co,b}$ and $t\in T_{\Co,b}$ one has $s\cdot t=(\widehat\iota_{\Co,b}^*s)\cdot(\widehat\iota_{\Co,b}^*t)=-s\cdot t$.
And $A_b$ is ample: $2H_b-\alpha_b=\widehat\pi_b^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ ample and $\widehat\pi_b$ finite (@prop:one-node-period-image).

*The class is effective up to sign.*
Riemann–Roch on a K3 surface reads [@AN06, display (11)]
$$l(\delta)+l(-\delta)=h^1(\delta)+\tfrac12\delta^2+2\ge\tfrac12\delta^2+2=1,$$
so one of $\pm\delta$ is effective.
The same step is stated as a necessary condition on the period of a polarized K3 surface in [@Nik80], and it is the observation of [@DK13] that the period point of a marked K3 surface lies on the $(-2)$-Heegner divisor of the complement lattice exactly when the image of a $(-2)$-vector is an effective class orthogonal to every class of the polarized lattice.

*The contradiction.*
Let $D\ne0$ be an effective divisor whose class is $\pm\delta$, so that $h\cdot D=0$.
An ample class meets every curve positively, this being the Nakai--Moishezon criterion in the form used in [@AN06], where ampleness is decided by $A^2>0$ and $A\cdot C>0$ for every curve $C$; it therefore meets every nonzero effective divisor positively.
So $h\cdot D>0$, a contradiction.

*From algebraicity to the period.*
A class of $T_{\Co,b}$ is orthogonal to the period $\omega_b$ exactly when it lies in $H^{1,1}(\widehat X_b)$, and on a K3 surface the integral classes of type $(1,1)$ are exactly the classes of divisors; this is the equivalence by which [@DK13] reads membership of the period point in a Heegner divisor as the existence of the corresponding class in $\Pic$.
So no $(-2)$-vector of $T_{\Co,b}$ is orthogonal to $\omega_b$.
:::

::: {.remark #rmk:where-the-argument-stops-and-what-it-leaves-to-the-discriminant-form title="Root effectivity and the additional ample-class obstruction"}
The Riemann--Roch argument above excludes all roots of $T_\Co$ and says nothing by itself about square $-4$ classes, which can be ineffective in both signs. The additional excluded divisors are determined by @thm:B24: project all roots of the full K3 lattice orthogonal to the actual ample class $A=2H-\alpha$ through the fixed primitive gluing. This gives precisely the square-$-4$ vectors whose half-classes belong to the explicitly defined $121$-element subset $\mathcal B$ of $\{q_T=1\}$. The full level set has $496$ elements. The bound on projected norms follows from the negative definiteness of $A^\perp$ on the invariant side; a finite search without that reduction would not prove completeness.
:::

**What this proves for @prob:autonomous-theorem.** The exact period image of the actual auxiliary one-node cover-tuple stack is now @thm:B24, and its universal denominator is the chamber-free $\Gamma_{\mathrm{lab}}$ of @thm:B25. The memberwise chamber subgroup is a different, varying group. The unpolarized classical Coble period description is [@DK13, Proposition 3.2], with its independently proved universal cover monodromy @thm:gamma-co-is-the-stack-monodromy. Comparing these actual functors, their precise essential images and their relative divisors remains @prob:projective-coverage and @prob:cover-singular-equivalence; the one-node period theorem does not identify them by definition.

The whole root arrangement is excluded, while the actual split-fibre member in @thm:direct-period-meets-minus-four realizes a square-$-4$ hyperplane outside the excluded $121$-class set. Thus the excluded arrangement is a proper, nonempty part of the negative Heegner arrangement. The remaining autonomous compactification and stable-boundary assertions retain their full scope in research#661 and research#671.::: {.remark #rmk:coble-discriminant-levels title="Discriminant values, divided vectors and the 121 excluded classes"}
For $q_L([x])=x^2\bmod2\ZZ$, the numbers of classes at the four possible values are

| lattice | $q=0$ | $q=\frac12$ | $q=1$ | $q=\frac32$ |
|:--|--:|--:|--:|--:|
| $S_\Co=I_{1,10}(2)$ | $528$ | $496$ | $496$ | $528$ |
| $T_\Co=I_{2,9}(2)$ | $528$ | $528$ | $496$ | $496$ |

These counts follow directly from parity vectors: a vector with $p$ odd positive coordinates and $q$ odd negative coordinates has value $(p-q)/2\bmod2$. Equivalently, reduce $(1+z)(1+z^3)^{10}$ and $(1+z)^2(1+z^3)^9$ modulo $z^4-1$ and read the coefficients of $1,z,z^2,z^3$. The explicit count $120+240+136=496$ at value one is proved in @thm:B24.

The integral vector and its divided discriminant class must be distinguished. For a primitive $v\in T_\Co$, divisibility is two and $q_T([v/2])=v^2/4\bmod2$; hence squares $-2,-4,-6,-8$ give values $\frac32,1,\frac12,0$, respectively. The class $[v]$ itself is zero. The $121$ classes in @thm:B24 are the images of the $242$ roots of $A^{\perp I_{1,10}}=E_8(-1)\perp Q$, modulo sign, under the specified primitive gluing. They are a proper subset of the $496$ value-one classes. Their geometric exclusion and the absence of further excluded divisors are proved by the ample-class reconstruction, not by identifying $121$ with a complete discriminant level.
:::

::: {.theorem #thm:direct-period-meets-minus-four title="the direct period image meets a $(-4)$-Heegner divisor"}
Let $b_\star$ be the one-node member of @prop:one-node-family exhibited in @thm:chamber-clause-fails, whose branch curve is bitangent to the two ruling fibres $\set{x=1}$ and $\set{x=-1}$.
Then $T_{\Co,b_\star}\intersect\Pic(\widehat X_{b_\star})$ contains a primitive class of square $-4$, and the period of $b_\star$ lies on the $(-4)$-Heegner divisor of $T_\Co$ that this class defines.
Together with @thm:direct-period-misses-root-walls this says that the excluded locus of the direct period map (@def:period-map) is a proper, nonempty subarrangement of the negative Heegner arrangement of $T_\Co$: it contains every $(-2)$-divisor and does not contain this $(-4)$-divisor.
:::

::: {.proof}
*The two split fibres.*
At $b_\star$ the restrictions of the branch curve to the two ruling fibres are
$$f_\star(1,y)=(y-3)^2(y-1)^2,\qquad f_\star(-1,y)=(y+1)^2(y+3)^2,$$
so each fibre meets the branch curve in two points of multiplicity two and nowhere else away from the node's own fibre $x=0$ (@thm:chamber-clause-fails, and its record `computations/reports/coble_a21_chamber_fails-run.txt`, which prints these two factorisations and $\gcd(q,q')=x^2-1$ for the $x$-discriminant).
Over such a fibre $F$ the covering surface is $z^2=\prod_i(y-a_i)^2$, which is the union of the two curves $z=\pm\prod_i(y-a_i)$: two smooth rational curves meeting in the two points $y=a_i$, so $\widehat\pi_b^{-1}(F)=D_+ + D_-$ with $D_+\cdot D_- = 2$.
Each component is rational, so $D_\pm^2 = 2p_a-2 = -2$ by the genus formula [@AN06, display (10)].

*The involution exchanges the two fibres.*
$\widehat\iota_{\Co,b_\star}$ covers $\tau$ (@prop:tuple-of-the-construction), and $\tau$ carries $\set{x=c}$ to $\set{x=-c}$; the point $p=(0,0)$ lies on neither of the fibres $c=\pm1$, so on them $\tau$ acts as on $Y$.
Hence $\widehat\iota_{\Co,b_\star}$ maps the two components over $x=1$ bijectively onto the two components over $x=-1$.
Write $D_{1,\pm}$ for the components over $x=1$ and put $D_{-1,\pm}\definedas\widehat\iota_{\Co,b_\star}(D_{1,\pm})$.

*The class.*
$v\definedas D_{1,+}-D_{-1,+}$ is nonzero, and
$$\widehat\iota_{\Co,b_\star}v=D_{-1,+}-D_{1,+}=-v,$$
so $v\in T_{\Co,b_\star}$, and it is the class of a difference of curves, so $v\in\Pic(\widehat X_{b_\star})$.
The two ruling fibres are disjoint, so $D_{1,+}\cdot D_{-1,+}=0$, and with $D_{1,+}^2=D_{-1,+}^2=-2$ the class has
$$v^2=-2-2-2\cdot0=-4.$$
It is primitive: $v=2w$ with $w\in T_{\Co,b_\star}$ would give $w^2=-1$, and $T_\Co$ is even (@prop:coble-transcendental).
So the period of $b_\star$ is orthogonal to a primitive class of square $-4$ of $T_{\Co,b_\star}$, that is, it lies on the corresponding $(-4)$-Heegner divisor of $T_\Co$; that divisor is not one of the root divisors of @thm:direct-period-misses-root-walls, which are the divisors of classes of square $-2$.
:::

::: {.remark #rmk:what-this-fixes-in-the-complement-and-what-it-leaves title="The exact arrangement and the split-fibre member"}
The actual member $b_\star$ meets the square-$-4$ hyperplane just constructed and meets no root hyperplane. Theorem @thm:B24 determines the complete excluded arrangement: the root hyperplanes and exactly the square-$-4$ hyperplanes with half-class in $\mathcal B$. Consequently the half-class of this primitive square-$-4$ vector is outside $\mathcal B$; the integral class $[v]$ is zero but the relevant half-class $[v/2]$ is not. This reconciles the actual included divisor with the excluded $121$ classes without conflating integral and divided vectors. The comparison of the auxiliary one-node functor with the intrinsic surface and contracted-pair functors remains the separate research#665/#666 problem.
:::

**Clauses two and three are not established, so this problem is not settled, and this page claims no more than @tbl-status-ledger records.**
What clause three has is a computation of the cusps and of one cusp lattice at all four of them — $I_{1,8}(2)$, at the four public representatives (`computations/reports/coble_671-four-cusps-run.txt`, which also states that the identification rests on the computed invariants and [@Nik80, Thm. 3.6.2] and not on a library call).
The actual integral cusp images, full arithmetic reflection chambers and chamber symmetries are @lem:cusp-image-is-finite, @thm:coble-four-arithmetic-cusp-groups and @prop:coble-recorded-facets-are-arithmetic-chambers. They use the whole transported discriminant decomposition and the integral unipotent kernel; transporting one characteristic class is insufficient. The remaining work matches these walls with actual effective curves, the direct relevance marking and the stable contractions of a genuine Coble degeneration (@warn:coble-marking). Arithmetic finite volume and the restricted Enriques semifan do not supply that geometric comparison.
Clause two, the semitoroidal identification of the normalized KSBA closure, waits on the direct dlt and stable-model theorem of @sec-coble-dlt, marked open, and on those diagrams.

### Heegner comparison target {#sec-heegner-target}

Let $\discriminant_\alpha$ be the $(-2)$-Heegner divisor in the degree-$2$ Enriques period quotient, defined using a fixed embedded root.

::: {.problem #prob:comparison-theorem title="Target theorem B: the Enriques Heegner comparison"}
Identify the actual direct degree-two period image with the corresponding geometric open locus in the normalization of the Enriques Heegner divisor $\discriminant_\alpha$. The full arithmetic normalization and the smooth geometric open are distinct (@lem:d2-degree-two-base). Prove all of the following comparisons on their specified domains.

1. Identify the universal geometric monodromy group of the direct functor and compare it with the restricted Enriques stabilizer. The chamber-free arithmetic equality is @cor:four-groups-decided; the memberwise chamber-inclusive equality fails at the member of @thm:chamber-subscript-image. Determine the actual geometric consequence without changing either definition.
2. Construct the maps to $\mathcal F_{\mathrm{En}}$, $\mathcal F_{\mathrm{En},2}$, $\mathcal F_{(2,2,0)}$ and $\mathcal F_4$ with their necessary added structure, and prove that the period diagram commutes.
3. Prove that the direct projective construction and the Heegner specialization yield the compared geometric objects in families, on exactly the loci where this holds.
4. Identify the direct integral cusps, their stabilizers and chambers with the corresponding Enriques and K3 data.
5. Compare the actual relative stable divisor with the AEGS ramification divisor $R_Z$, including its extension and contraction in degeneration.
6. Identify the normalization of the direct KSBA closure with the normalized Heegner closure in the AEGS compactification. Determine separately any stronger claim about the closure before normalization, boundary identifications or decorated-root separation.

The arithmetic restriction theorem @thm:coble-semitoroidal-normalized-closure is an input to the sixth assertion. It is not a replacement for the family, divisor and stable-limit comparisons. Research#650 and #671 own this comparison with Target A.
:::

## Proof strategies and research programs {#sec-strategies}

### Strategy A: normalize the Heegner closure inside the AEGS compactification {#sec-strategy-heegner}

#### Outline {#sec-strategy-heegner-outline}

Fix a root $\alpha\in T_{\mathrm{En}}$ and let $\discriminant_\alpha$ be the corresponding degree-$2$ Heegner component.
Let

\[
\nu_{\mathrm{En}}:
\mcf_{\mathrm{En},2}^{\torfan_{\mathrm{En}}}
\too
\overline{\mcf}_{\mathrm{En},2}\uksba
\]

be the AEGS normalization map.
Take the normalization $H_\alpha$ of the closure of $\discriminant_\alpha$ in the source.
The strategy is to identify $H_\alpha$ with the normalization of the Coble KSBA closure and compute its local semitoroidal structure.

#### Required chain of results {#sec-strategy-heegner-chain}

The strategy requires the following sequence.

::: {.remark #prob:A1 title="A1. The root orbit and embedded component are determined"}
The relevant $(-2)$ roots of $T_\En$ form one $\gent$-orbit by @thm:coble-root-orbit-uniqueness-published (Sterk's statements 2.10 and 3.6, with the exact degree-two group checked). The restriction image is $R_{\gent}=\bar\rho^{-1}(P)$ by @prop:gamma-co-images(3). On a connected period domain its positive-component subgroup is the actual universal classical degree-two cover monodromy by @thm:gamma-co-is-the-stack-monodromy. The root-stabilizer kernel and compatibility at all cusp flags are @prob:A5. These are proved inputs to Strategy A; they do not identify every auxiliary surface or contracted-pair functor.
:::

::: {.problem #prob:A2 title="A2. Root-marked universal-family lemma"}
Over the stack-theoretic normalization of the Heegner component, there is a universal family in which the fixed $A_1$ point, its simultaneous resolution after the required Weyl cover, the exceptional root, and the ramification divisor of the del Pezzo involution are compatible with base change.
:::

::: {.problem #prob:A3 title="A3. Coble-pair identification lemma"}
The restriction of the AEGS stable pair to the generic Heegner point is precisely $(V^\sharp,\epsilon R^\sharp)$ of @sec-canonical-contraction, with the same universal divisor.
:::

::: {.problem #prob:A4 title="A4. Generic reconstruction and its family-level extension"}
On the common dense locus of contracted degree-two pairs $(Z,\eps\bar W)$, the pair recovers its minimal resolution $S$, exceptional curve $C$, strict transform $W$, and numerical class $h$ from $2h=W-K_S$; this is @cor:coble-degree-two-ksba-normalization. The canonical-cover root gerbe must be retained when comparing groupoids, rather than declaring a unique cover object over an arbitrary base.

For the independently specified auxiliary direct functors, prove that the cover, auxiliary involution, divisor and contraction data are recovered on the asserted locus, and determine their isomorphism sheaves and exact essential images (@prob:projective-coverage and @prob:cover-singular-equivalence). The reflected three-label comparison supplies the geometric auxiliary involution on its stated domain; the unreflected cohomological representative excluded in @cor:no-del-pezzo-involution-coble-cover is a different choice and is not a general obstruction. Prove the resulting generic reconstruction and its compatibility in families with the fixed functors. The finite birational coarse comparison already proved for the contracted closure is an input, not the stack-level reconstruction theorem.
:::

::: {.theorem #prob:A5 title="A5. Equivariant integral restriction at every cusp flag"}
Fix the embedded root $\alpha\in T_\En$, $T_\Co=\alpha^\perp$, the positive-component group $\Gamma_{\En,2}$, and the fixed group $\Gamma_{\mathrm{lab}}$ of @thm:B25. For every primitive isotropic line, plane or flag $F$ in $T_\Co$, restriction gives
\[
1\longrightarrow\langle s_\alpha\rangle
\longrightarrow\Stab_{\Gamma_{\En,2}}(\bZ\alpha,F)
\longrightarrow\Stab_{\Gamma_{\mathrm{lab}}}(F)
\longrightarrow1.
\]
Here the first stabilizer fixes the root line and every sublattice of the flag setwise. Requiring the vector $\alpha$ itself to be fixed removes the order-two kernel and gives an isomorphism. The restriction maps commute with inclusions and forgetful maps of flags and with the induced actions on their orthogonal quotients. The map of cusp orbits is consequently equivariant for these actual integral stabilizers.

The Enriques group in the middle is the stabilizer of the pair $(\bZ\alpha,F)$, not the entire parabolic stabilizer of $F$. Its kernel here is the root reflection; the additional unipotent kernels arising on passage to a cusp quotient are those of @lem:cusp-image-is-finite.
:::

::: {.proof}
The image of $\Stab_{\Gamma_{\En,2}}(\bZ\alpha)$ on $T_\Co$ is $\Gamma_{\mathrm{lab}}$ by the restriction-image calculation and @thm:B25, with the component convention fixed. The kernel is $\langle s_\alpha\rangle$ by @lem:full-stabilizer. The reflection belongs to $\Gamma_{\En,2}$: for $\alpha^2=-2$, $s_\alpha(z)-z=(z,\alpha)\alpha$ is integral and acts trivially on the discriminant group, and a negative-root reflection preserves the type-IV component.

Every lift of an element fixing $F$ setwise fixes the same sublattices in $T_\En$, since its restriction to $T_\Co$ is that element. Thus restriction of the global surjection to the pair stabilizer is still onto, with the same kernel. Multiplying a lift by $s_\alpha$ changes its action on $\alpha$ and changes nothing on $T_\Co$, giving the unique vector-fixing lift. Restriction is an actual lattice homomorphism, so it commutes with the flag inclusions and orthogonal-quotient maps. Finally, conjugating a pair $(\alpha,F)$ by an element of $\Gamma_{\En,2}$ transports these exact sequences. The single orbit of the Coble roots (@thm:coble-root-orbit-uniqueness-published) gives the usual orbit correspondence with pairs over the Enriques cusps.

Primitivity of an isotropic sublattice is preserved in this comparison because $T_\Co$ is primitive in $T_\En$; saturation of a sublattice of $T_\Co$ in $T_\En$ lies in the same rational subspace and hence in $T_\Co$. The complete integral orbit and stabilizer data are @thm:o2-orbit-fibres and @thm:o2-positive-parabolic-families. This is the arithmetic restriction theorem needed by the geometric degeneration comparison; it does not itself construct a stable family.
:::

::: {.corollary #prob:A6 title="A6. The normalized arithmetic toroidal closure"}
For the specified Coble Heegner subdomain and its actual stabilizer image, the normalization of the closure in an induced toroidal chart is the toroidal chart for the Coble unipotent-center lattice and the intersected cones, with its induced arithmetic action. The character monoids are saturated in the actual source character lattice. This is the local toroidal input of @thm:coble-semitoroidal-normalized-closure, whose proof checks the congruence levels, finite maps, group descent and rank-two cusp data using [@Lan22, Proposition 3.4(1)--(5)]. Saturation describes normalization; it is not a claim that the unnormalized image has no branch identifications.
:::

::: {.proof}
At a neat level the torus map and induced cones are those of the cited proposition. For an affine source torus chart, the normalization of a monoid algebra replaces its image monoid by its saturation in the group of source characters; the latter is the toric chart of the intersected cone. The source group is the actual induced cusp lattice, including any finite lattice index. The finite level quotient descends this chart with the arithmetic action, as in the proof of @thm:coble-semitoroidal-normalized-closure. Thus the assertion concerns the normalized chart and does not identify distinct branches before normalization.
:::

::: {.corollary #prob:A7 title="A7. Arithmetic semitoroidal compatibility"}
For the normalized arithmetic Coble Heegner closure, the local toroidal closures of @prob:A6 glue with the rank-two (Type II) boundary data and the AEGS semitoroidal contractions. Their resulting semifan has the full-dimensional intersections of the ambient semifan with the Coble cusp subspaces as its maximal cones. This is @thm:coble-semitoroidal-normalized-closure and its application @cor:coble-polarized-semitoroidal-closures, using [@AE23, Theorem 5.14] and [@AEGS25, Theorem 5.9]. The separate comparison with the independently defined direct Coble stable families remains @prob:ksba_semitoroidal_comparison_residual and research#650.
:::

::: {.problem #prob:A8 title="A8. No-further-coarsening theorem"}
Every wall retained by the induced Coble semifan changes the Coble stable pair; equivalently, the classifying map from the normalized Heegner closure to the Coble KSBA closure is finite and has no positive-dimensional fibers.
:::

With A1--A8, the conclusion follows by normality and finite birationality.

#### Available ingredients {#sec-strategy-heegner-worked}

The following ingredients are available.

- The root complement $T_{\Co}$ and the composite involution are explicit.

- The open local Coble quotient and stable divisor are explicit.

- The parent AEGS normalization is already finite.

- The normalization of a saturated subtorus closure in an ordinary toric chart is understood.

- Parent charts that are honest fans remain rational polyhedral after intersection with a rational subspace.

#### Invalid inferences {#sec-strategy-heegner-failed}

A restriction argument must not make the following inferences.

1. The stabilizer-image group equals geometric monodromy.

2. An inclusion of rational domains gives a quotient map, without a proof of group compatibility.

3. Generic index-one-cover reconstruction recovers the degree-$4$ projective model and the labeled lattice tuple, without a proof.

4. An $O(A)$ computation solves the integral cusp problem.

5. Hyperplane slices are Coxeter diagrams, without a root-completeness theorem.

6. Normalization of a toric subtorus closure survives arithmetic quotienting and semitoroidal contraction.

Each of these steps requires a proof; the chain A1--A8 states the required lemmas.

### Strategy B: autonomous Coble theory in the style of AEGS {#sec-strategy-autonomous}

#### Autonomous outline {#sec-strategy-autonomous-outline}

This strategy never defines the direct Coble objects as a locus in Enriques moduli.
It begins with the tuple of K3-cover data of @def:resolved-coble-cover-tuple, computes its period theory, and reproduces Coble analogues of the AEGS constructions.
Only after the autonomous compactification theorem is proved does one compare it with the Heegner divisor.

#### Open moduli and periods {#sec-strategy-B-section2}

The following results are required in order.

::: {.problem #prob:B21 title="B2.1. Direct projective-model theorem"}
The nodal invariant $(4,4)$ construction defines the complete generic direct Coble family and its universal divisors.
:::

::: {.problem #prob:B22 title="B2.2. Intrinsic reconstruction theorem"}
The singular Coble pair recovers the quartic del Pezzo quotient, the two double-cover algebras, the nodal K3 cover, both involutions, and the degree-$4$ class.
:::

::: {.remark #prob:B23 title="B2.3. The labelled lattice calculation and the failed chamber rigidity"}
The simultaneous eigenspaces, primitive closures and marked integral gluing of the one-node construction are computed in @prop:tuple-of-the-construction, @prop:one-node-saturation and @thm:reflected-pair-integral-gluing. The one-node chamber-free labels are conjugate by @thm:a21-labels. The stronger original rigidity assertion @prob:coble-rigidity is false, by the actual one-node counterexample @thm:chamber-clause-fails; allowing different numbers of nodes also fails by @prop:node-count-invariant. These are decided results, not an unresolved request to prove a false blanket rigidity statement. The exact higher-node del Pezzo saturation is @qst:del-pezzo-saturation-higher-k.
:::

::: {.theorem #thm:B24 title="B2.4. The exact period image of the one-node cover tuples"}
Fix the actual chamber-free one-node labels $(I_\Co,I_{\mathrm{dP}},H,\alpha)$ in $L=\lkt$ and a connected component $D\subset\bD(T_\Co)$. Write $S=S_\Co$, $T=S^\perp$ and $A=2H-\alpha$. In the marking of @prop:coble-cover-marking,
\[
S=I_{1,10}(2),\quad
H=6e_0-2\sum_{i=1}^8e_i-e_9-e_{10},\quad
\alpha=3e_0-\sum_{i=1}^{10}e_i,\quad
A=9e_0-3\sum_{i=1}^8e_i-e_9-e_{10},\quad A^2=14.
\]
Let $L_0=I_{1,10}$ denote the same underlying group with half the pairing, and put $K=A^{\perp L_0}$. Let $\gamma:A_S\to A_T$ be the anti-isometry defining the primitive unimodular gluing in $L$, and set
\[
\mathcal B=\{\gamma([a/2]):a\in K,\ a^2_{L_0}=-2\}\subset A_T.
\]
Then $\mathcal B$ consists of exactly $121$ distinct classes of value $q_T=1$, among the $496$ classes at that value. The fine analytic space of fully marked one-node cover tuples is exactly
\[
O=D\setminus\left(
\bigcup_{\substack{t\in T\\t^2=-2}}t^\perp
\ \cup\!
\bigcup_{\substack{v\in T\\v^2=-4\\[v/2]\in\mathcal B}}v^\perp
\right).
\]
Every class in $\mathcal B$ has a vector $v$ occurring in the second union. This arrangement is nonempty and locally finite, and $O$ is connected and dense. The unmarked period image is $O/\Gamma_{\mathrm{lab}}$, with the chamber-free positive-component group of @thm:B25. A quotient presentation of the unmarked stack must retain the kernel of the ambient label action, rather than replacing that ambient group by its image on $T$ without checking inertia.

This is the period theorem for the actual auxiliary one-node cover tuples. Its comparison with the independently defined intrinsic Coble, contracted-pair and broader ADE functors remains @prob:projective-coverage and @prob:cover-singular-equivalence.
:::

::: {.proof}
**The ample class and its exact root obstruction.** On an actual one-node member, the quotient by $I_{\mathrm{dP}}$ is $Y=\operatorname{Bl}_p(\PP^1\times\PP^1)$ and $A=\pi^*(-K_Y)$, hence $A$ is ample (@prop:one-node-period-image). In particular no root of $L$ perpendicular to $A$ is algebraic on such a member. Conversely the period theorem for a primitively polarized K3 surface identifies the marked $A$-ample locus with the complement of the hyperplanes of all $d\in L$ satisfying $d^2=-2$ and $(d,A)=0. See Huybrechts, *Lectures on K3 surfaces*, Chapter 6, Theorem 3.4 and Remark 3.7, [author's draft, pp. 113--114](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=113). The argument is surjectivity of the K3 period map, followed by root reflections to place $A$ in the ample chamber; a perpendicular root is precisely the obstruction. Restrict this locus to $D$, where every vector of $S$ is of type $(1,1)$.

**The lattice calculation.** In $L_0$ put $k=3e_0-\sum_{i=1}^8e_i$, so $k^2=1$. The rank-nine summand spanned by $e_0,\ldots,e_8$ splits integrally as $\ZZ k\perp E_8(-1)$: $k$ is characteristic of norm one, so its perpendicular is even negative definite unimodular of rank eight. Equivalently, its standard roots $e_i-e_{i+1}$ and $e_0-e_1-e_2-e_3$ give the $E_8$ Gram matrix of determinant one. Thus
\[
L_0=E_8(-1)\perp\langle k,e_9,e_{10}\rangle,
\qquad A=3k-e_9-e_{10}.
\]
The perpendicular of $A$ in the last summand has basis
\[
u=e_9-e_{10},\qquad w=k-2e_9-e_{10},
\]
with Gram matrix $\left(\begin{smallmatrix}-2&1\\1&-4\end{smallmatrix}\right)$. These generate the full perpendicular: its integral coordinates satisfy $3x+y+z=0$, and every solution is $xw+(y+2x)u$. Consequently
\[
K=E_8(-1)\perp Q,
\qquad Q=\left(\begin{smallmatrix}-2&1\\1&-4\end{smallmatrix}\right).
\]
The only roots of $Q$ are $\pm u$, because a vector $mu+nw$ has square $-2(m^2-mn+2n^2)$ and $m^2-mn+2n^2=1$ forces $n=0$, $m=\pm1$. The $E_8$ factor has $240$ roots: in its Euclidean model they are the $112$ vectors with two entries $\pm1$ and the $128$ vectors with all entries $\pm\frac12$ and even sign parity. Since both factors are negative definite, $K$ has $242$ roots in total.

Now decompose an obstructing K3 root $d=s+t$ in $S^\vee\oplus T^\vee$. Since $S=L_0(2)$, write $s=a/2$ with $a\in L_0$. Orthogonality to $A$ gives $a\in K$. The case $t=0$ cannot occur: then $d\in S\cap A^\perp=K(2)$, whose norms are divisible by four. For nonzero $t$, its hyperplane meets $D$ only if $t^2<0$, since a positive two-plane has negative definite perpendicular in $T_\RR$; in particular a nonzero isotropic $t$ contributes no such hyperplane. As $d^2=-2$, this gives $s^2>-2$. The even negative definite lattice $K$ therefore allows exactly two cases:

- $a=0$, so $s=0$ and $t\in T$ with $t^2=-2$;
- $a^2_{L_0}=-2$, so $s^2=-1$, $t^2=-1$ and $[t]=\gamma([a/2])$.

In the second case $v=2t\in T$ has square $-4$; it is primitive because a nontrivial multiple would contradict the evenness of $T$. Conversely, each displayed $t$ or $v/2$ together with its indicated $s$ belongs to $L$ by the gluing condition, and is a root perpendicular to $A$. Thus these are exactly the restrictions of the polarized K3 root obstruction, not merely some low-norm tests.

Opposite roots of $K$ give the same class $[a/2]\in A_S$, and no others do. Indeed if $a-b=2x\in2L_0$ for roots $a,b\in K$, then $x\in K$. The lattice $K$ is even, so $(a-b)^2=4x^2$ is divisible by eight. For two roots in a negative definite lattice it lies between $-8$ and $0$, with endpoints exactly $b=-a$ and $b=a$. This proves $|\mathcal B|=242/2=121$; anti-isometry gives $q_T=1$ on these classes.

For comparison, write $T=I_{2,9}(2)$. A discriminant class is a parity vector with $p$ positive and $q$ negative odd coordinates, and its quadratic value is $(p-q)/2\bmod2$. There are
\[
\binom92+\binom96
+2\left(\binom93+\binom97\right)
+\binom90+\binom94+\binom98
=120+240+136=496
\]
classes of value one. Each has a representative $v\in I_{2,9}$ of norm $-2$, hence of norm $-4$ in $T$. Start with its zero-one parity representative, whose norm is $2,-2$ or $-6$. Norm $-2$ already works. At norm $2$ add $2$ in an even negative coordinate. At norm $-6$ add $2$ in an even positive coordinate if one exists. Otherwise both positive coordinates are odd and eight negative coordinates are odd; changing one positive entry from $1$ to $3$ and the remaining even negative entry from $0$ to $2$ changes the norm by $8-4=4$. These operations preserve the class and give norm $-2$. This proves the asserted existence for all $121$ chosen classes.

The finite set of $s$ above bounds $t^2$ to $-1$ or $-2$. The corresponding hyperplanes are locally finite: at a period in a compact subset, an orthogonal vector of either fixed negative norm lies in a uniformly bounded subset for any auxiliary Euclidean norm, and $T^\vee$ is discrete. The complement of a locally finite union of complex hypersurfaces in the connected complex manifold $D$ is connected and dense; a path can be perturbed locally to avoid real-codimension-two hypersurfaces. Thus $O$ is connected.

**Geometric reconstruction on the whole complement.** On each marked $A$-ample K3 surface over $O$, both fixed integral involutions are Hodge isometries preserving $A$. Strong Torelli realizes them by unique automorphisms. They commute because their cohomological actions commute and the action of K3 automorphisms on $H^2$ is faithful. They act in the fine local families by the finite-group marked-moduli theorem [@AEH24, Theorem 5.5(1)] used in @thm:B25.

The fixed loci of each involution in these smooth local families are smooth and proper over the base: in characteristic zero a finite-order action is locally linearizable, and the fixed tangent space is the invariant direct summand. Hence their curve classes are locally constant in the full marking. The fixed-locus formula @prop:nikulin-fixed-locus says that $I_\Co$ has one rational fixed curve and $I_{\mathrm{dP}}$ has one genus-eight fixed curve. Since $O$ is connected and contains an actual one-node member, their classes everywhere are respectively $\alpha$ and $A$, as on that member.

The quotient $\pi:X\to Y=X/I_{\mathrm{dP}}$ is smooth: near its fixed curve the local action is $(z_1,z_2)\mapsto(-z_1,z_2)$ and elsewhere it is free. The double-cover canonical formula gives $\pi^*(-K_Y)=A$, so $Y$ is a smooth del Pezzo surface of degree $A^2/2=7$. Its classification is the blowup of the plane at two distinct points; see Dolgachev, *Classical Algebraic Geometry*, §§8.1.3 and 8.4.1, [publisher's chapter](https://doi.org/10.1017/CBO9781139084437.009). The rational fixed curve of $I_\Co$ is preserved by $I_{\mathrm{dP}}$, which acts on it nontrivially: otherwise it would be a component of the latter's irreducible genus-eight fixed curve. Its image $e\subset Y$ is a smooth rational curve with $\pi^*e=\alpha$, hence $e^2=-1$.

Moreover $\pi^*\Pic(Y)=S_{\mathrm{dP}}$. Both have rank three and determinant eight: $\Pic(Y)$ is unimodular and the pullback doubles its pairing, while $S_{\mathrm{dP}}=U(2)\perp\ZZ\alpha$ is the actual invariant lattice of the labels. Equality follows by the index formula. Therefore $e^\perp\subset\Pic(Y)$ is $U$, and contracting $e$ gives the degree-eight del Pezzo surface with even Picard lattice, namely $Q=\PP^1\times\PP^1$, rather than the odd-lattice Hirzebruch surface $\mathbb F_1$.

The branch curve on $Y$ is smooth. It meets $e$ in two distinct transverse points: the involution on the rational curve of class $\alpha$ has exactly two fixed points, with tangent eigenvalue $-1$, whereas the fixed genus-eight curve has tangent eigenvalue $+1$. Thus these curves intersect transversely upstairs, and the induced degree-two branch divisor on $e$ is reduced. Blowing down $e$ consequently gives a $(4,4)$ curve on $Q$ with exactly one ordinary node and no other singularity.

Finally $I_\Co$ induces an involution $\tau$ of $Q$ with no fixed curve. Before contraction its only fixed curve on $Y$ is $e$: a fixed curve lifts either to a fixed curve of $I_\Co$ or to one of the product $I_\Co I_{\mathrm{dP}}$, and the latter is a nonidentity symplectic involution and has no fixed curve. Indeed along such a curve its tangent eigenvalue is one, preservation of the holomorphic two-form forces the other eigenvalue to be one, and finite-order linearization would make it the identity. An involution of $\PP^1\times\PP^1$ with no fixed curve preserves the two rulings and acts nontrivially on both; an involution exchanging the rulings has a graph as fixed curve. Thus $\tau$ is conjugate to $(x,y)\mapsto(-x,-y)$. Its node is a fixed corner. The other corners are off the branch curve, since any branch point there would lift to an additional fixed point of $I_\Co$, outside its sole fixed curve. This reconstructs exactly an actual one-node member, with the prescribed two involutions, root and polarization.

Every period of $O$ is therefore realized, and every member has $A$ ample and hence belongs to $O$. Marked Torelli makes the reconstruction unique as a fully marked tuple, and the local period charts identify the fine marked space with $O$. Forgetting markings gives the asserted period image and retains, on the stack, the actual label-action inertia. No assertion about an independently defined intrinsic Coble functor is used in this proof.
:::

::: {.lemma #lem:chamber-from-marked-period title="The chamber is a function of the marked period"}

In the situation of @prop:one-node-family, let $(X_b,\psi_b)$ and $(X_{b'},\psi_{b'})$ be marked tuples of the construction whose periods agree as points of $\bD(T_\Co)$ after transport by the markings. Then the two marked tuples are isomorphic, and their chambers — the nef cones (@def:nef-cone) of the two surfaces, transported by the markings — coincide.
:::

::: {.proof}

The transition isometry $g = \psi_{b'}^{-1}\psi_b\colon H^2(X_b,\ZZ)\iso H^2(X_{b'},\ZZ)$ is a Hodge isometry, the periods agreeing. The class $A = 2H-\alpha\in\lkt$ is ample on every member of the construction: $H$ is nef and big and $\alpha$ is effective by @prop:tuple-of-the-construction, part 3, and in the model $2H_b-\alpha_b = \widehat\pi_b^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ ample and $\widehat\pi_b$ finite, as in the proof of @prop:one-node-period-image. So $g$ carries the ample class $\psi_b^{-1}A$ to the ample class $\psi_{b'}^{-1}A$, and the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] makes $g$ the pullback of an isomorphism $\varphi\colon X_{b'}\to X_b$, that is $g = \varphi^*$. Hence $\psi_{b'}^{-1}\psi_b = \varphi^*$ and $\psi_{b'} = \psi_b(\varphi^*)^{-1}$, so the two marked tuples agree and their chambers correspond.

This is not in conflict with @thm:chamber-clause-fails: that theorem compares two members with different periods that share their labels, and shows that the labels alone do not determine the chamber. The chamber is a function of the marked period — the datum the moduli stack carries — and not of the labels alone.
:::

::: {.lemma #lem:minus-id-in-labeled-centralizer title="the label centralizer contains $-\id_{T_\Co}$, and its image lies in $\Orth^+$"}

Let $b$ be a one-node member of @prop:one-node-family with $\Pic(\widehat X_b) = S_{\Co,b}$, and let $Z=Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc}$ be the centralizer of @def:labeled-centralizer-image at that member.
Then

1. $g\definedas\id_{S_\Co}\oplus(-\id_{T_\Co})$ is an isometry of $\lkt$ lying in $Z$, so its image $-\id_{T_\Co}$ lies in $\Gamma^{\mathrm{dir}}_{\Co,2}$;

2. $-\id_{T_\Co}\in\Orth^+(T_\Co)$, so the image of $Z$ lies in $\rho_{T_\Co}^{-1}(P)\intersect\Orth^+(T_\Co)$, which is $\Gamma^{\mathrm{dir}}_{\Co,2}$ by @prop:direct-eq-heegner, and the target $O^+(T_\Co)$ of @def:labeled-centralizer-image is the correct one.
:::

::: {.proof}
*The isometry.*
$g$ preserves $S_\Co$ and $T_\Co$ and is an isometry of each.
The lattice $\lkt$ is an overlattice of $S_\Co\oplus T_\Co$ glued along a subgroup of $A_{S_\Co}\oplus A_{T_\Co}$, and an isometry of the two summands extends to the overlattice exactly when it preserves that subgroup (@thm:nikulin-gluing; [@Nik80, Prop. 1.4.1]).
Both discriminant groups are $2$-torsion: $A_{T_\Co}\cong(\bZ/2)^{11}$ by @prop:coble-transcendental, and $A_{S_\Co}\cong(\bZ/2)^{11}$ because $S_\Co\cong\latI_{1,10}(2)$ (@prop:coble-invariant-lattice) is the lattice of [@DK13, §3], whose discriminant group is stated there to be $(\bZ/2\bZ)^{11}$.
So $g$ acts on $A_{S_\Co}\oplus A_{T_\Co}$ as $(-\id,\id)=(\id,\id)$, that is trivially, and hence preserves every subgroup; so $g\in\Orth(\lkt)$.

*The labels.*
$I_\Co$ acts by $+\id$ on $S_\Co$ and by $-\id$ on $T_\Co$ (@cons:coble-involution, @prop:coble-transcendental), and $g$ acts by the same two scalars, so $gI_\Co=I_\Co g$.
$I_{\mathrm{dP}}$ commutes (@def:commutative-diagram) with $I_\Co$, hence preserves each of the two lattices, and $g$ is a scalar on each, so $gI_{\mathrm{dP}}=I_{\mathrm{dP}}g$.
$H$ and $\alpha$ lie in $S_\Co$, both being fixed by $I_\Co$ (@sec-labeled-lattice-data), and $g$ is the identity on $S_\Co$, so $gH=H$ and $g\alpha=\alpha$.
For the chamber: at this member $\Delta_b\subseteq S_{\Co,b}$ and $\mcc_b$ is cut out of $\mathcal C_b$ by the sign conditions of @thm:chamber-pinned-by-labels, parts (1) and (2), and $g$ is the identity on $S_{\Co,b}$, hence on $\mathcal C_b\subseteq\Pic(\widehat X_b)\otimes\RR$, so it preserves $\mcc_b$; that is part (3) of the same theorem applied to $\id\in\Orth(S_{\Co,b})$, whose hypothesis at $H_b$ and $\alpha_b$ it meets.
So $g\in Z$, and its image in $\Orth(T_\Co)$ is $-\id_{T_\Co}$.

*The spinor sign.*
By @lem:minus-identity-spinor-norm, $\spinornorm_\bR(-\id_L) = [(-1)^p]$ for a lattice of signature $(p,q)$, so $-\id_L\in\Orth^+(L)$ exactly when $p$ is even.
Here $T_\Co$ has signature $(2,9)$ (@prop:coble-transcendental), so $p = 2$ and $-\id_{T_\Co}\in\Theta_\bR(T_\Co) = \Orth^+(T_\Co)$ (@def:lattice-spinor-kernels).
The same conclusion reads off the orientation (@def:orientation-classes) classes, without the spinor norm: on a positive definite $2$-plane $W$ the isometry $-\id$ has $\det(-\id|_W) = (-1)^2 = 1 > 0$, so it preserves the positive orientation classes (@def:orientation-classes), which is $\Orth^+$ by @prop:spinor-norm-orientation-classes(4).
The criterion by cone (@def:closed-cone) components must not be transported here: [@AEGS25, §5.1] defines $O^+(\Lambda)$ for a hyperbolic lattice of rank $r$ and signature $(1,r-1)$, where $C$ is one of the two halves of $\set{v\in\Lambda_\RR: v^2>0}$, and @prop:spinor-plus-cone-components proves the agreement of that reading with $\Theta_\bR$ for signature $(1,n)$ only.
For signature $(2,9)$ the set $\set{v: v^2>0}$ is connected — $t\mapsto(\cos t,\sin t,0,\dots,0)$ joins a vector of square $1$ to its negative inside it — so there are no two halves for $-\id$ to exchange, and the cone reading has no content here.
:::

::: {.warning #warn:labeled-centralizer-orth-plus title="Withdrawn orientation warning: the labelled group lies in $\Orth^+$"}
This warning recorded three landed statements as unable to stand, on the ground that $-\id_{T_\Co}$ lies outside $\Orth^+(T_\Co)$. It does not, and the ground is a definition read outside its hypothesis.

$\Orth^+(L)$ is $\Theta_\bR(L)$, the kernel of the real spinor norm (@def:lattice-spinor-kernels), and $\spinornorm_\bR(-\id_L) = [(-1)^p]$ on a lattice of signature $(p,q)$, so $-\id_L\in\Orth^+(L)$ exactly when $p$ is even (@lem:minus-identity-spinor-norm). Here $p = 2$. The reading the warning used is [@AEGS25, §5.1], which defines $O^+(\Lambda)$ for a hyperbolic lattice of signature $(1,r-1)$, where the positive cone is one of the two halves of $\set{v: v^2>0}$; for signature $(2,9)$ that set is connected, and the corpus's identification of the two readings is @prop:spinor-plus-cone-components, stated for signature $(1,n)$. The element $s_\zeta$, on the other hand, is outside $\Orth^+(T_\Co)$ under the corpus's definition, $\spinornorm_\bR(s_\zeta) = [-\tfrac12\cdot 2] = [-1]$, which is what carries the $s_\zeta$-coset of @cor:four-groups-decided.

So the three statements stand as written:

1. The target of @def:labeled-centralizer-image, $O^+(T_\Co)$, is the correct one, and the image of the centralizer lies in it (@lem:minus-id-in-labeled-centralizer(2)).

2. @prop:direct-eq-heegner, the paragraph resolving @prob:group-identification, and @cor:four-groups-decided: $\Gamma^{\mathrm{dir}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ holds at a generic member with $\Pic=S_\Co$, and not memberwise (@thm:chamber-subscript-image).

3. $-\id_{T_\Co}$ lies in $\Gamma^{\mathrm{cong}}_{\Co,2}$ and in its $\Orth^+$-half, so it forces no identification of the two halves and no equality $\Gamma^{\mathrm{dir}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}$; the excess is the $s_\zeta$-coset. Since $s_\zeta$ has negative orientation character and $-\id_T$ has positive character, they are not equal modulo $\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co)$.

What that unit owed was @qst:b25-sign-holonomy, since answered by @thm:no-loop-carries-the-sign and @thm:sign-is-isotropy; the three statements above are not repaired by that answer.
:::

::: {.lemma #lem:b25-O-connected title="The actual marked one-node period image is connected"}
The exact open set $O$ of @thm:B24 is connected, dense in the chosen component of $\bD(T_\Co)$, and $\Gamma_{\mathrm{lab}}$-invariant.
:::

::: {.proof}
Theorem @thm:B24 proves that the excluded hyperplanes are exactly the restrictions of K3 roots orthogonal to the invariant ample class $A=2H-\alpha$, and proves their local finiteness and the connectedness of their complement. A label-preserving ambient isometry fixes $A$ and permutes those roots, so its restriction preserves $O$. This uses the complete ample-class reconstruction and integral gluing calculation of that theorem, not an inference from a finite low-norm table alone.
:::

::: {.theorem #thm:B25 title="B2.5. Universal monodromy of the one-node cover-tuple stack"}

Let $\mathfrak R_2^{\mathrm{node}}$ be the analytic stack in @def:geometric-monodromy, and let $\Gamma_{\mathrm{lab}}\subset\Orth^+(T_\Co)$ be the restriction image of the ambient isometries preserving $(I_\Co,I_{\mathrm{dP}},H,\alpha)$ and the chosen period component. Then its universal anti-invariant integral local system has monodromy
$$
\Gamma^{\mathrm{geom}}_{\Co,2}
=\Gamma_{\mathrm{lab}}
=\Gamma^{\mathrm{Hdg}}_{\Co,2}
=\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co).
$$
At a member with $\Pic=S_\Co$, this group also equals $\Gamma^{\mathrm{dir}}_{\Co,2}$; the memberwise equality fails at the special member of @thm:chamber-subscript-image. The integral local system belongs to the cover-tuple stack. Projectivizing it gives the image $P\Gamma_{\mathrm{lab}}=\Gamma_{\mathrm{lab}}/\{\pm\id_T\}$. These are not two monodromy representations of an integral local system on the coarse surface space.
:::

::: {.proof}

Let $N_{\mathrm{lab}}$ be the fine analytic space of the tuples in $\mathfrak R_2^{\mathrm{node}}$ with a full integral K3 marking carrying their labels to the fixed ones. Full markings remove automorphisms because the action of K3 automorphisms on $H^2$ is faithful. The required local families with both involutions are supplied by the finite-group version of the marked moduli theorem [@AEH24, arXiv:2110.13834v2, Theorem 5.5(1), manuscript pp. 16--17], together with marked local Torelli [@AE25, Theorems 3.9 and 3.11]. Here the group is $\langle I_\Co,I_{\mathrm{dP}}\rangle\cong(\ZZ/2)^2$, and its Hodge character sends each indicated generator to $-1$. The simultaneous eigenspace is $T_\Co\otimes\CC$, since $T_\Co\subset T_{\mathrm{dP}}$ in the labelled construction. The class $A=2H-\alpha$ is invariant under both involutions and ample on every one-node member, so the actual chamber meets the invariant lattice. Restrict the resulting fine local families to the open locus where $A$ remains ample and the one-node Horikawa model is defined. The prescribed relative contraction and quotient there are those of @prop:tuple-of-the-construction; the labels and the action are retained in the family. This uses the fine-space and étale-period assertion of the cited theorem, not a separated arithmetic-quotient assertion.

The period map from $N_{\mathrm{lab}}$ is injective by @lem:chamber-from-marked-period: $A$ is ample on every member, so a period-preserving label isometry preserves an ample class and is induced by a unique isomorphism of tuples. Its image is exactly the open set $O$ proved in @thm:B24 by the invariant ample-class period theorem, the full $121$-class gluing calculation and geometric reconstruction of the one-node quotient. The local period charts therefore identify $N_{\mathrm{lab}}$ with $O$ as a fine marked analytic space. In particular genuine local families cover paths in $O$. This assertion concerns the full marked objects; it does not identify the unmarked cover stack with a quotient by a restriction image on $T$.

Every loop in the cover-tuple stack preserves the four labels and the period component, so its anti-invariant transport lies in $\Gamma_{\mathrm{lab}}$. Conversely choose $g\in\Gamma_{\mathrm{lab}}$ and an ambient label-preserving lift $\gamma$. Starting from a marked tuple with period $x\in O$, re-marking by $\gamma$ gives another marked tuple with period $gx\in O$. Since $O$ is connected and open in a complex manifold (@lem:b25-O-connected), choose a path from $x$ to $gx$. Lift it through the marked local families. Its endpoint is the re-marked starting tuple by the injectivity just proved. Forgetting the marking and using that endpoint identification closes the path in the actual stack. Its anti-invariant transport is $g$ or $g^{-1}$, according to the endpoint convention. This proves the reverse inclusion. In particular the argument also applies to an element acting trivially on projective periods: the endpoint isomorphism, not a nontrivial path in the period domain, records its action on the integral fibre.

The equality of $\Gamma_{\mathrm{lab}}$ with the Heegner group is the four-label calculation @thm:reflected-pair-integral-gluing; its identification with the positive half of the congruence group is @cor:gamma-hdg-is-congruence. The comparison with the generic and special chamber-preserving images is @prop:direct-eq-heegner and @thm:chamber-subscript-image. Projectivization composes the integral representation with $\Orth(T)\to P\Orth(T)$. Its scalar kernel is $\{\pm\id_T\}$, and the deck involution realizes $-\id_T$ (@thm:sign-is-isotropy), which gives the stated projective image.
:::

::: {.question #qst:b25-sign-holonomy title="Sign holonomy for the cover stack and for a chosen presentation"}

For the actual one-node cover-tuple stack, the sign $\iota=\id_{S_\Co}\oplus(-\id_{T_\Co})$ is both deck inertia and transport around an actual family over $\CC^*$ (@thm:sign-is-isotropy; @thm:no-loop-carries-the-sign). The universal question is therefore decided affirmatively. The earlier assertion that no loop realizes it was false.

For the particular effective labelled plane-presentation family $B$ with its specified integral lift, the distinct question is @qst:gamma-co-sign-is-realised. Its projective image does not determine whether that lift contains $-\id_T$. The scalar-twist family need not factor through this specified presentation family.

The reflection-word calculation is also distinct. The Picard--Lefschetz reflections of the walls actually met by a chosen family belong to its monodromy, but this does not place every lattice reflection in that family's image. The nodal-pair transformations of square $-4$ can act nontrivially on the discriminant group, whereas $\iota$ acts trivially. Any expression for $\iota$ using them must therefore have trivial total discriminant action. The lattice-word problem is answered by @thm:coble-block-sign-in-w and @cor:coble-rel-section; using such a word to answer the presentation-family question additionally requires every factor to be realized in that family's specified integral representation.

The square obstruction recorded in the earlier argument remains valid, but is irrelevant to existence of that loop. If $u^2=\iota$ in $\Orth(\lkt)$, then $u$ commutes with $\iota$ and preserves its anti-invariant lattice $T_\Co$. Since $\rank T_\Co=11$,
$$
\det(u|_{T_\Co})^2=\det(-\id_{T_\Co})=-1,
$$
which is impossible over $\RR$. Thus $\iota$ is not the square of an ambient real isometry; it can nevertheless occur directly as order-two inertia and as family monodromy.

For an actual Enriques K3 cover, the analogous deck involution acts by $-\id$ on its anti-invariant lattice $T_\En$, by definition of that eigensublattice. This is a statement on the separate Enriques cover stack. It neither constructs an Enriques involution on the Coble K3 cover nor supplies an integral local system on a coarse Enriques space.

:::

::: {.theorem #thm:no-loop-carries-the-sign title="The deck sign in integral and projective monodromy"}

On $\mathfrak R_2^{\mathrm{node}}$, the universal anti-invariant integral local system has a loop with transport $-\id_T$, represented by an actual family over $\CC^*$ whose underlying Coble surface family is constant. This integral local system does not descend to the stack obtained by forgetting the cover's deck subgroup, or to the coarse moduli space. Its projective frame system does descend through deck rigidification. Descent of that projective system to a coarse space requires the remaining inertia to act trivially and is not asserted here.
:::

::: {.proof}

Fix a tuple $(X\to S,h_S,j,c)$ in $\mathfrak R_2^{\mathrm{node}}$. Pull it back to the double cover $\CC^*\to\CC^*$ given by $z\mapsto t=z^2$, and descend by the action
$$
(x,z)\longmapsto(\iota_\Co x,-z).
$$
All tuple data descend: $j$ commutes with $\iota_\Co$, the polarization is invariant, and the contraction is equivariant. This is finite étale descent in the defined stack. On the quotient surface $S$ the deck involution is the identity, so its descended family is $S\times\CC^*$. Lifting a loop of winding number one in the $t$-line interchanges $z$ and $-z$; the descent isomorphism is $\iota_\Co$, whose action on $T$ is $-\id_T$. This is also the scalar-branch twist of @rmk:d2b-sign-is-a-loop-of-a-family.

A local system pulled back along a morphism of stacks has trivial action by an automorphism mapped to the identity. Here the deck involution maps to the identity after forgetting its subgroup and on the coarse space, but acts by $-\id_T\ne\id_T$. Thus the integral system cannot descend. Projectivizing kills this scalar action, and the descent argument of @prop:coble-cover-vhs-rigidification applies with the retained auxiliary labels. Other inertia can still act projectively, so this proves descent through deck rigidification, not through an arbitrary coarse-space morphism.
:::

::: {.theorem #thm:sign-is-isotropy title="Deck inertia and the integral monodromy image"}

Every one-node cover tuple has the automorphisms
$$
\{\id,I_\Co,I_{\mathrm{dP}},I_\Co I_{\mathrm{dP}}\}\cong(\ZZ/2)^2.
$$
Its deck element $I_\Co$ acts by $-\id_T$ on the universal anti-invariant integral local system. The monodromy representation therefore contains that sign. The full image is $\Gamma_{\mathrm{lab}}$ by the marked-family argument in @thm:B25; containment of the sign alone would not prove that equality.
:::

::: {.proof}

The two involutions are the commuting automorphisms of @prop:tuple-of-the-construction. They preserve the class, the exceptional curve, the prescribed contraction, and each other's labels. Their distinct cohomological actions make the four displayed automorphisms distinct. By the definition of the anti-invariant lattice, $I_\Co$ restricts to $-\id_T$. A local system on the analytic stack assigns an automorphism of its fibre to each isotropy arrow, so this action is in its fundamental-group monodromy. The full-image statement uses @thm:B25, not a supposed integral local system on the coarse space.
:::

::: {.remark #rmk:the-dichotomy-of-prob-b25-is-the-coarse-versus-stacky-distinction-and-both-branches-are-compute title="Integral and projective monodromy have different coefficient objects"}

For the one-node cover-tuple stack, the integral image is $\Gamma_{\mathrm{lab}}$ and the projective image is $P\Gamma_{\mathrm{lab}}$. The latter kills deck inertia. It is not the monodromy of a descended integral lattice local system on the coarse moduli space, and the quotient map from a period domain to its coarse arithmetic quotient need not be an ordinary covering when stabilizers remain.

For the intrinsic cover stacks, the independently defined universal images are @thm:gamma-co-is-the-stack-monodromy. Comparing the auxiliary functor $\mathfrak R_2$ with those intrinsic stacks or with the contracted-pair functor still requires @prob:cover-singular-equivalence; equality of restriction images on $T$ does not prove an equivalence of stacks.
:::

::: {.warning #warn:no-word-for-the-sign title="withdrawn: no word in the reflection group gives the sign"}
This corollary is false and is withdrawn. It concluded $\epsilon\notin W(T_\Co)$ from $W(T_\Co)\subseteq H$, where $H$ was a subgroup of the holonomies of loops over the coarse moduli space with $H\cap\{\pm\id\}=\{\id\}$ and $H\{\pm\id\}=\Gamma^{\mathrm{dir}}_{\Co,2}$.

That premise has no source. @thm:no-loop-carries-the-sign proves that the integral system does not descend to the coarse space and that an actual cover family realizes $-\id_T$. Projectivization gives a quotient of an integral image, not a subgroup splitting it. Thus no subgroup $H\subseteq\Gamma_{\mathrm{lab}}$ with the stated properties is produced, and $W(T_\Co)\subseteq H$ was a statement about an unconstructed choice. `computations/reports/smwo_direct-period.md`, Theorem E, item 3, gives only the Picard--Lefschetz reflections of the walls the discriminant meets, and (D1) is decided false (@thm:d1-minus-four-half, @cor:d1-minus-two-half).

The conclusion is also false: $-\id_{T_\Co}$, $\delta_{E_8}$ and $\epsilon$ all lie in $W(T_\Co)$ (@thm:coble-block-sign-in-w).
:::

::: {.warning #warn:block-signs-not-both-in-w title="withdrawn: at most one of the two block signs is a word in the reflections"}
This lemma is false and is withdrawn. It defined the two block signs
$$\delta_{E_8}\definedas\id_{\langle2\rangle\perp U(2)}\oplus(-\id_{E_8(2)}),\qquad
\epsilon'\definedas(-\id_{\langle2\rangle\perp U(2)})\oplus\id_{E_8(2)},$$
which are both isometries of $T_\Co$ acting trivially on $A_{T_\Co}$ and satisfying $\delta_{E_8}\epsilon'=-\id_{T_\Co}$; those clauses stand. What fails is the conclusion that they are not both in $W(T_\Co)$: both are, by @thm:coble-block-sign-in-w, as is their product $-\id_{T_\Co}$. The conclusion rested on @warn:no-word-for-the-sign, which is withdrawn.
:::

::: {.lemma #lem:sign-reduces-to-positive-plane title="The sign element is nine sign changes composed with $-1$ on a positive plane"}

Let $B\cong\latI_{2,9}$ be the unimodular lattice with $T_\Co = B(2)$ (@prop:tco-as-twist), and write
$$B = \langle u_1,u_2\rangle\perp\langle c_1,\dots,c_9\rangle,\qquad u_i^2 = 1,\quad c_j^2 = -1,$$
the orthogonal normal form of $\latI_{2,9}$. Then $c_1,\dots,c_9$ are pairwise orthogonal vectors of square $-2$ in $T_\Co$, the nine reflections $s_{c_j}$ lie in $W(T_\Co)$, and
$$\iota = -\id_{T_\Co} = \epsilon\cdot s_{c_1}\cdots s_{c_9},\qquad
\epsilon\definedas -\id_{\langle u_1,u_2\rangle}\oplus\id_{\langle c_1,\dots,c_9\rangle}.$$
So $\iota\in W(T_\Co)$ if and only if $\epsilon\in W(T_\Co)$.

Consequently the lattice reflection-word question reduces to membership of the element negating this positive definite $2$-plane. This reduction does not identify a reflection group with the monodromy of a chosen family: the separate presentation question in @qst:b25-sign-holonomy still requires its reflection factors to occur in that specified integral representation.
:::

::: {.proof}

$T_\Co = B(2)$ means $\beta_{T_\Co} = 2b_B$, so a $B$-basis vector of square $-1$ has $T_\Co$-square $-2$, and the displayed orthogonal decomposition is a $\ZZ$-basis of pairwise orthogonal vectors. The reflection of $T_\Co$ in $c_j$ is $x\mapsto x + \beta(x,c_j)c_j = x + 2b_B(x,c_j)c_j$, integral because $\beta(c_j,T_\Co)\subseteq 2\ZZ$, so $s_{c_j}\in W(T_\Co)$ by @prop:gamma-co-reflective-set, part 1.
Their product is $-1$ on $\langle c_1,\dots,c_9\rangle$ and $+1$ on its orthogonal complement, and composing with $\epsilon$ gives $-\id_{T_\Co}$ on both pieces.
Multiplication by an element of $W(T_\Co)$ is a bijection of $\Orth(T_\Co)$, so $\iota\in W(T_\Co)$ exactly when $\epsilon\in W(T_\Co)$.
:::

::: {.remark #rmk:sign-plane-answered title="The positive-plane question is answered"}

The question of @lem:sign-reduces-to-positive-plane is answered affirmatively: $\epsilon$ and $\iota$ are words in the lattice reflections (@thm:coble-block-sign-in-w). Independently, the scalar-twist family realizes $\iota$ as integral monodromy on the cover-tuple stack (@thm:no-loop-carries-the-sign). Neither assertion decides the integral lift of the particular effective plane-presentation family.
:::

::: {.corollary #cor:four-groups-decided title="The four arithmetic groups and the memberwise chamber obstruction"}

The Heegner group equals $\Gamma^\theta_\Co=\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$, and the congruence group is the union of this half with its $s_\zeta$-coset. The actual chamber-preserving $\Gamma^{\mathrm{dir}}_{\Co,2}$ equals the Heegner group at a member with $\Pic=S_\Co$, but is strictly smaller at $b_\star$ (@thm:chamber-subscript-image). The universal cover-tuple monodromy of @thm:B25 is the four-label group (the generic chamber group); the original memberwise comparison is false.
:::

::: {.proof}

The block-compatible identification and the equality of the four-label and generic chamber-preserving group with the Heegner group are @prop:direct-eq-heegner and @thm:reflected-pair-integral-gluing. The real spinor character is a homomorphism to $\{\pm1\}$; the reflection $s_\zeta$ lies in the congruence group and has negative real spinor character. Its kernel is the Heegner group, so the congruence group is the disjoint union of that subgroup and its $s_\zeta$-coset. The strict inclusion at $b_\star$ is @thm:chamber-subscript-image. The monodromy comparison concerns the four-label group rather than the smaller memberwise group, so equality of those groups at every member is ruled out by that strict inclusion.
:::

::: {.corollary #cor:g3-g4-decided title="The Heegner and congruence entries versus the member's direct entry"}

With the notation $G_1=\Gamma^{\mathrm{geom}}_{\Co,2}$, $G_2=\Gamma^{\mathrm{dir}}_{\Co,2}$, $G_3=\Gamma^{\mathrm{Hdg}}_{\Co,2}$, $G_4=\Gamma^{\mathrm{cong}}_{\Co,2}$, we have $G_2=G_3$ at a member with $\Pic=S_\Co$ and $G_2\subsetneq G_3$ at $b_\star$. The inclusion $G_3\subsetneq G_4$ holds, of index two, independently of the chamber. In particular there is no identification $G_1=G_2=G_3$ uniform over all one-node members, even though the monodromy group of a connected family is independent of the chosen basepoint up to parallel transport.
:::

::: {.proof}

The first assertions are @thm:reflected-pair-integral-gluing and @thm:chamber-subscript-image. The index-two assertion follows from @cor:gamma-hdg-is-congruence and the positive-root reflection $s_\zeta\in G_4\setminus\Orth^+(T_\Co)$. These conclusions do not require asserting a new monodromy theorem.
:::

::: {.problem #prob:B26 title="B2.6. Direct stable-pair theorem"}
The universal divisor $R^\sharp$ is flat, uniformly $\bQ$-Cartier and ample, and the pairs $(V^\sharp,\epsilon R^\sharp)$ define a separated bounded KSBA moduli problem for $0<\epsilon\ll1$.
:::

#### Cusps and reflection chambers {#sec-strategy-B-section3}

::: {.problem #prob:B31 title="B3.1. Fixed-group integral boundary classification and geometric comparison"}
Use the fixed positive-component group $\Gamma_{\mathrm{lab}}$ of @thm:B25, rather than the memberwise $\Gamma^{\mathrm{dir}}_{\Co,2}(b)$. The integral line, plane and flag classification and complete stabilizer families are @thm:o2-orbit-fibres and @thm:o2-positive-parabolic-families; the degree-two row has four lines, seven planes and thirteen incident-flag orbits. Their arithmetic correspondence with Enriques cusp pairs is @prob:A5, and their actual zero-cusp images and chambers are @thm:coble-four-arithmetic-cusp-groups.

Complete the geometric interpretation for the specified functor: determine the realized boundary objects and relate the invariant-lattice genus-one pencils to degenerations in the anti-invariant period lattice as asked in @qst:distinguished-elliptic-fibration. The two isotropic fibre types on one smooth cover do not by themselves select one period cusp. The stable-marked counts belong to a different arithmetic group. The remaining geometric comparisons are owned by research#789, with the actual realization and reconstruction of research#669/#740 as inputs; they do not block reuse of the already proved arithmetic classification.
:::

::: {.problem #prob:B32 title="B3.2. Actual cusp reflection chambers and geometric wall comparison"}
At each zero-cusp, distinguish the full integral parabolic, its image $G_v^+$ on $K_v$, its subgroup $W_v$ generated by all integral hyperplane reflections in that image, and its chamber stabilizer. The arithmetic determination, complete walls and finite chamber symmetries are @thm:coble-four-arithmetic-cusp-groups and @prop:coble-recorded-facets-are-arithmetic-chambers. The root-orbit inference is @prop:coble-cusp-root-orbits, not the set of individual wall orbits under the chamber stabilizer.

The remaining direct comparison identifies these arithmetic walls with the actual marked curves and stable contractions, and proves which walls preserve or change the stable pair (@prob:B52 and @prob:B53). The normalized restricted Enriques semifan is a proved arithmetic input; equality with an intrinsic Coble stable-pair decomposition requires the realization and reconstruction theorems.
:::

::: {.problem #prob:B33 title="B3.3. Full-lattice lift theorem"}
Lift every cusp-lattice involution or description as a composite with a root reflection through the discriminant gluing to the labeled K3 lattice datum.
:::

::: {.problem #prob:B34 title="B3.4. Parabolic and elliptic exhaustion theorem"}
Enumerate all maximal parabolic and relevant elliptic subdiagrams modulo the arithmetic chamber automorphism group and verify agreement with the independently computed isotropic-plane orbits.
:::

#### Integral-affine and dlt models {#sec-strategy-B-section4}

::: {.problem #prob:B41 title="B4.1. Mirror and polygon theorem"}
Construct, for every direct Coble cusp, the mirror anticanonical pair, moment polygons, Symington surgeries, and root-coordinate formulas.
:::

::: {.problem #prob:B42 title="B4.2. Integral-affine realization theorem"}
Realize every sufficiently divisible chamber point by a divisor model carrying the entire tuple of integral-affine data.
:::

::: {.problem #prob:B43 title="B4.3. Affine-symmetry characterization theorem"}
Characterize the direct Coble period locus exactly by the presence of the prescribed affine involutions and exceptional-root data.
:::

::: {.problem #prob:B44 title="B4.4. Algebraic involution theorem"}
Promote the affine symmetries to commuting regular involutions on general divisor models and control the birational-to-regular modification for special models.
:::

::: {.problem #prob:B45 title="B4.5. dlt quotient and relative-Proj theorem"}
Prove the dlt and slc properties, canonical bundle formula, positivity, and exact stable contractions.
:::

#### Sections 5--7 analogues: semifans and boundary classification {#sec-strategy-B-section5}

::: {.problem #prob:B51 title="B5.1. Coble recognizability theorem"}
Prove that the divisor data of a direct Coble stable pair are recognizable from limiting Hodge and combinatorial data in the sense required by the Alexeev--Engel compactification theory.
:::

::: {.problem #prob:B52 title="B5.2. Geometric relevance theorem"}
Determine exactly which direct Coxeter walls change the stable pair and hence which roots are relevant.
:::

::: {.problem #prob:B53 title="B5.3. Generalized Coxeter semifan theorem"}
Prove that the direct regions of combinatorial constancy are the generalized Coxeter semifans of the direct chambers of @prob:B32.
:::

::: {.problem #prob:B54 title="B5.4. Direct KSBA normalization theorem"}
Construct the classifying map, prove properness, finiteness, generic injectivity, and absence of further coarsening.
:::

::: {.problem #prob:B61 title="B6.1. Coble component classification"}
Classify all finite and affine component pairs, including equations, quotient involutions, branch curves, ramification divisors, and contractions.
:::

::: {.problem #prob:B71 title="B7.1. Complete boundary theorem"}
List every Type II and Type III stable Coble surface and prove compatibility with the Baily--Borel and semitoroidal incidence diagrams.
:::

#### Advantages and principal difficulties {#sec-strategy-B-assessment}

The autonomous strategy has three advantages.

1. The arithmetic group is defined geometrically rather than inherited.

2. Relevance and the stable divisor are intrinsic to Coble pairs.

3. The final comparison with Enriques moduli becomes a discrete rigidity theorem rather than part of every local construction.

Its principal difficulties are equally clear: direct monodromy, complete Vinberg calculations, algebraic realization of the fixed exceptional curve in degenerations, and a Coble-specific recognizable-divisor theorem.

### Strategy C: direct K3-to-Coble folding or composition with a root reflection {#sec-strategy-folding}

#### Candidate mechanism {#sec-strategy-C-mechanism}

The identity $I_{\Co}=w_\alpha I_{\mathrm{En}}$ suggests that the Coble theory can be obtained from the K3 involution space $\mcf_{(2,2,0)}$ by direct composition with a root reflection, rather than by first folding to Enriques and then slicing by $\alpha^\perp$.

At a cusp, the candidate operation is $J_{\Co}=w_{\bar\alpha}J_{\mathrm{En}}$.

#### Required chain {#sec-strategy-C-chain}

::: {.problem #prob:C1 title="C1. Classification of admissible involutions of the K3 cusp lattices"}
Classify the admissible involutions of the two reflective K3 cusp lattices, together with their integral embeddings and lifts preserving the fixed labelled Coble datum. Identify the resulting fixed lattice, the image of the centralizer and its kernel, and the independently defined arithmetic cusp group $G_v^+$ of @thm:coble-four-arithmetic-cusp-groups. An abstract isometry of fixed lattices is not an identification of those groups.
:::

::: {.problem #prob:C2 title="C2. Direct root-folding theorem"}
For the admissible direct Coble involutions of @prob:C1, classify the root orbits and determine the primitive integral representatives of the nonzero restricted normals. Establish the forward root/reflection membership and the full converse for the roots whose reflections belong to the specified target group $W_v$; compare separately with all roots of $K_v$. Retain the full general transfer theorem of @qst:fixed-lattice-chamber-comparison, including its lattice, integrality, divisibility, group-membership and chamber hypotheses. Arbitrary root-set symmetries need not preserve a simple system, and an orbit sum need not be primitive or a root.
:::

::: {.problem #prob:C3 title="C3. Chamber-intersection theorem"}
Prove that the appropriately chosen Coxeter chamber intersects the direct Coble fixed subspace in a fundamental chamber for the independently specified arithmetic reflection group $W_v$. Identify the centralizer restriction image and kernel, prove equality of all relevant mirrors and the group-generation statement, and compare the actual embedding with the chambers in @prop:coble-recorded-facets-are-arithmetic-chambers. The full theorem of @qst:fixed-lattice-chamber-comparison includes non-diagram actions and the extra arithmetic hypotheses; the abstract fixed-Coxeter-subgroup theorem alone does not settle it.
:::

::: {.problem #prob:C4 title="C4. Full-lattice and geometric realization theorem"}
Lift the cusp action to $L_{K3}$ and identify it with the geometric pair of involutions on divisor models.
:::

::: {.problem #prob:C5 title="C5. Comparison with the wall-link construction"}
Prove that the direct folded chamber agrees with the orthogonal link of the corresponding Enriques root wall after the comparison of labeled embeddings.
:::

#### Projection formula versus Coxeter diagram {#sec-strategy-C-failure}

The orthogonal-projection formula for selected walls does not prove the root converse, chamber completeness, or full-lattice lifting.
It gives wall-slice diagrams, not Coxeter diagrams.
Strategy C succeeds only if C1--C5 are proved.

### Strategy D: computation-first arithmetic and Vinberg analysis {#sec-strategy-computational}

#### Legitimate uses {#sec-strategy-D-legitimate}

Computation is well suited to the following tasks.

- verifying lattice signatures, discriminant groups, and primitive closures;

- computing centralizers of explicit lattice involutions;

- enumerating finite discriminant-form orbits once the integral stabilizer images are known;

- running Vinberg's algorithm in explicit cusp lattices;

- enumerating the parabolic and elliptic subdiagrams of an explicit diagram exhaustively;

- checking integral-affine polygon closure and involution symmetry;

- computing local invariant rings, divisor classes, and intersection numbers.

#### Invalid substitutions {#sec-strategy-D-invalid}

Computation does not replace the following parametric statements.

- A finite $O(A)$ orbit computation does not identify integral cusps.

- A Gram matrix does not prove that a root list is a complete simple system.

- A finite list of monodromy vectors does not prove an integral-affine realization theorem.

- A family of explicit curves does not prove coverage of the moduli space.

- A local quotient calculation does not identify the universal KSBA divisor.

### Strategy E: hybrid direct-open and inherited-boundary approach {#sec-strategy-hybrid}

A potentially efficient hybrid is to prove the direct open period and monodromy theorem first, then use the AEGS stable family only to construct boundary models.
The comparison with the Heegner divisor is made at the open level before the boundary is analyzed.

The required chain is:

1. direct projective coverage and labeled rigidity;

2. equality of direct monodromy with the Heegner stabilizer group;

3. open-period factorization through $\mcf_{\mathrm{En},2}$;

4. restriction of the AEGS family to the direct period space identified in steps 1--3;

5. integral cusp and Vinberg calculations for the image of the labeled centralizer;

6. normalized toroidal restriction and semitoroidal compatibility;

7. generic reconstruction/no-further-coarsening.

This strategy reduces duplication of integral-affine existence theorems but still requires all arithmetic and comparison steps.
It is not equivalent to simply declaring the Coble compactification to be a closed subspace of the AEGS compactification.

## Restriction of a generalized Coxeter semifan {#sec-semifan-restriction}

::: {.theorem #thm:semifan-restriction title="Restriction of a generalized Coxeter semifan to a $(-2)$-Heegner sublattice"}

Let $T$ be an even lattice, $e\in T$ primitive isotropic, $\bar T=e^\perp/\ZZ e$, and $\delta\in T$ primitive with $\delta^2=-2$ and $(e,\delta)=0$. Put $H=\bar\delta^\perp$ and $\bar S=H\cap\bar T$. Let $W$ be an integral hyperbolic reflection group with chamber $C$ and generalized Coxeter semifan $\F^{\mathrm{gen}}(I\sqcup J)$, where $J$ is the set of irrelevant simple walls, as in [@AEGS25, §5.2]. Let $C_\delta=C\cap H_\RR$, assumed full dimensional in the positive cone of $\bar S$, and let $W_\delta$ be generated by reflections in its actual bounding walls.

**Case A.** If $\bar\delta$ is not a mirror of $W$, assume that the actual bounding walls of $C_\delta$ are integral reflective mirrors, their intersecting angles are submultiples of $\pi$, and walls of different relevance do not coincide upon restriction.

**Case B.** Assume:

- (B1) $\bar\delta$ is a simple mirror of $C$; it can be relevant or irrelevant.
- (B2) at each actual bounding wall of $C_\delta$, the ambient simple wall $\alpha$ makes an angle $\pi/(2k)$ with $\bar\delta$, $k\ge1$;
- (B3) the projected mirror is integral reflective in $\bar S$;
- (B4) the induced chamber has Coxeter dihedral angles;
- (B5) at a general positive point of each bounding wall of $C_\delta$, the only ambient walls of $C$ through that point are $\bar\delta^\perp$ and $\alpha^\perp$. In particular this holds when each other ambient simple wall restricts to a distinct actual facet of $C_\delta$.

Then in either case:

1. Every bounding wall is a trace $\alpha^\perp\cap H_\RR$ of an ambient wall.
2. $C_\delta$ is a fundamental chamber for $W_\delta$ on the positive cone of $\bar S$.

In Case B there are the following additional conclusions.

3. The restriction $\F^{\mathrm{gen}}(I\sqcup J)\cap H_\RR$ is the generalized Coxeter semifan of $C_\delta$ for the **effective** irrelevant set
$$
J_\delta=\{\alpha|_H:\alpha\in J,\quad (\alpha,\bar\delta)=0\ \text{or}\ \bar\delta\in J\}.
$$
Here $\alpha|_H$ denotes the mirror cut out by the orthogonal projection of $\alpha$, not the original root. In particular, if the cut mirror is relevant, an irrelevant ambient wall meeting it nonorthogonally becomes relevant in the restricted arrangement. Literal inheritance is valid if all the irrelevant bounding walls are orthogonal to the relevant cut mirror. If the cut mirror is irrelevant, all the remaining marks descend under the stated hypotheses.
4. If the original restricted Coxeter chamber is rational polyhedral with all its extreme rays in the rational closure of the positive cone, the ideal rays are the Type II rays of the restricted *Coxeter* fan. At an ideal ray, the actual generalized semifan is toroidal over the associated rank-two cusp exactly when the subgroup generated by the effective irrelevant walls through that ray is finite. Equivalently, the Gram matrix on those walls is negative definite (the empty collection is allowed). An isolated finite irrelevant component does not force a Type II contraction.

:::

::: {.proof}

Every ambient wall distinct from $H$ restricts by orthogonal projection of its normal. This proves (1). In Case A, the integral reflection and angle assumptions give (2) by Vinberg's polyhedral chamber criterion [@Vin67, §1]; there is no assertion in that case that the entire ambient tessellation restricts to the tessellation generated by the facet reflections.

In Case B the reflections of the facet are induced by integral ambient isometries preserving $H$. If $\alpha\perp\bar\delta$, use $s_\alpha$. Otherwise, on the negative definite plane spanned by $\alpha,\bar\delta$, the product $s_{\bar\delta}s_\alpha$ is rotation through $\pi/k$. Its $k$-th power is minus the identity on this plane and the identity on its perpendicular. It preserves $H$ and induces the required reflection there. The reflection group $W_\delta$ has $C_\delta$ as fundamental chamber by (B3), (B4) and Vinberg's criterion. The induced ambient isometries preserve the entire ambient chamber arrangement, and a point in the relative interior of $C_\delta$ has only $H$ as an ambient mirror through it. Thus no other ambient mirror cuts the relative interior of any $W_\delta$-translate of $C_\delta$. Conversely these translates tile the positive cone. A full-dimensional ambient chamber trace cannot cross a wall of this tiling: that wall is the trace of an actual ambient mirror, and an ambient chamber lies on one side of that mirror. Consequently the full-dimensional traces of the ambient Coxeter chambers are exactly the $W_\delta$-chambers, with their faces.

We determine which adjacent chambers are joined in the actual restricted generalized semifan. Take a positive point in the relative interior of their common wall. By (B5), in the two-dimensional transverse normal plane the ambient arrangement is the finite dihedral arrangement of $\bar\delta,\alpha$, with $2m$ sectors of angle $\pi/m$, $m=2k$. Its walls bounding consecutive sectors have alternating simple types $\bar\delta$ and $\alpha$. This is the local chamber description of the rank-two parabolic subgroup. Under the coarsening of [@AEGS25, §5.2] a sector can join its neighbor across a wall precisely when its simple type is in $J$. Locally, the connected components of the sector adjacency graph with these deletions are the traces of the ambient generalized chambers. Indeed each generalized chamber is a union of chambers joined across the deleted walls, is convex by [@AET23, §4D], and its intersection with a sufficiently small normal disk is convex. Hence sectors in that intersection can be joined locally through adjacent sectors in it; a route outside the disk cannot create a further identification of disconnected sectors inside the disk.

The restricted line is $H$ in this normal plane. Its two opposite half-rays belong to the same generalized cone precisely when a connected block of merged sectors meets both half-rays in their relative interiors. If $m=2$, this holds exactly when the wall of type $\alpha$ is deleted, independently of whether the $\bar\delta$-wall is deleted. If $m>2$, deleting only one simple type joins at most two consecutive sectors, whose angular width $2\pi/m$ is strictly less than $\pi$; such a block cannot contain the opposite half-rays. Deleting both types joins all sectors, and deleting neither joins none. This proves the effective marking formula in (3).

The rule is the same at every translated facet wall, since the facet reflection lifts to the ambient group and its generalized semifan is $W$-invariant. Each full-dimensional intersection of an ambient generalized chamber with $H$ is convex. Any two interior chambers of the restricted tiling in such an intersection can be joined by a path in the intersection and inside the positive cone crossing codimension-one walls only; local finiteness makes the crossing sequence finite. The preceding local criterion therefore identifies precisely the maximal cones of the trace with the unions of $W_\delta$-chambers joined across walls in $J_\delta$. Taking faces and rational closure gives (3). This argument does not use a literal projection of the ambient set of marks when the cut wall is nonorthogonal to a deleted wall.

For (4), a rational polyhedral cone contained in the closure of the Lorentzian positive cone has its nonzero isotropic rays among its extreme rays: a sum of two nonproportional vectors of the closed positive cone has positive square. At an ideal ray $u$, the hyperbolic chamber induces a bounded Euclidean Coxeter tile on a horosphere centered at $u$. Reflections in the walls through $u$ preserve that horosphere and act on it as Euclidean affine reflections. The tile of the restricted generalized semifan is the union of these tiles under the subgroup generated by the effective irrelevant walls through $u$. To see that this is the whole tile, use the local Euclidean chamber adjacency graph at $u$: a path in the horospherical section of a generalized cone stays in that section by convexity, so all its chamber crossings are through the deleted walls of the parabolic arrangement. A finite subgroup gives a bounded union. An infinite discrete Euclidean reflection subgroup has an unbounded orbit (a discrete group of Euclidean isometries with a bounded orbit is finite), hence gives an unbounded tile. By [@AE23, Construction 5.10, Def. 5.11, Ex. 5.12] the Type II contraction is zero precisely for bounded tiles. In an affine Coxeter arrangement the subgroup generated by a subset of the simple reflections is finite precisely when its root Gram matrix is negative definite; one can see this by its decomposition into finite and affine connected Coxeter components. A connected singular negative semidefinite Gram block has a positive null relation in the Euclidean normal directions and is an affine component; a finite negative definite block is not. This proves (4), including the distinction between finite irrelevant components and affine irrelevant components.

:::

::: {.proposition #prop:semifan-restriction-obstruction title="The hypothesis of Case A is not automatic"}
Let $\bar T = U\oplus A_3$ with simple roots $\alpha_1,\alpha_2,\alpha_3$ of the $A_3$ summand, and $\bar\delta = \alpha_2$. Then $\bar S = U\oplus\langle\alpha_1-\alpha_3,\ \alpha_2+2\alpha_3\rangle$ has signature (@def:signature) $(1,2)$, and the wall (@not:coxeter-polytope-faces) cut by $\alpha_1$ is not reflective (@def:reflective-lattice) in $\bar S$: no multiple of the projection $\alpha_1+\tfrac12\alpha_2$ that lies in $\bar S$ has an integral reflection there. So the reflectivity condition (A1) fails and the restricted cone (@def:closed-cone) is not cut out by reflections of $\bar S$.

The example $U\oplus A_2$ with $\bar\delta = \alpha_1$ does **not** obstruct: the projection of $\alpha_2$ is $\tfrac12 v$ with $v = \alpha_1+2\alpha_2$ of square $-6$, the two have the same wall $v^{\perp}$ in $\bar S = U\oplus\ZZ v$, and $v\cdot\bar S = 6\ZZ$ makes $s_v(x) = x+\tfrac13(x\cdot v)v$ integral. That is why (H1) is a condition on walls and not on the vectors themselves.
:::

::: {.proof}
In $\bar T = U\oplus A_3$ the projection of $\alpha_1$ along $\bar\delta = \alpha_2$ is $\alpha_0 = \alpha_1+\tfrac12\alpha_2$: it has $(\alpha_0,\alpha_2) = 0$ and $\alpha_0 - \alpha_1\in\QQ\alpha_2$. Its square is $-2+1-\tfrac12 = -\tfrac32$. The vectors of the line $\QQ\alpha_0\cap\bar S$ are the multiples $m(2\alpha_0) = m(2\alpha_1+\alpha_2)$: since $\bar S$ is generated by $U$, $\alpha_1-\alpha_3$ and $\alpha_2+2\alpha_3$, one checks $2\alpha_0 = 2(\alpha_1-\alpha_3)+(\alpha_2+2\alpha_3)\in\bar S$ is primitive (@def:primitive-embedding) there, and $\alpha_0\notin\bar S$. For $w = m(2\alpha_0)$ the reflection is integral on $\bar S$ only if $w^2 = -6m^2$ divides $2(x,w) = 4m\,(x,\alpha_0)$ for all $x\in\bar S$, and $(x,\alpha_0)$ takes the value $1$ on $x = \alpha_2+2\alpha_3$; so $6m^2\mid 4m$, which has no positive solution. Hence the wall carries no integral reflection of $\bar S$.

For the second paragraph: $v = \alpha_1+2\alpha_2$ has $v^2 = -6$, its orthogonal complement in $\bar S$ is the same hyperplane as $\alpha_0^{\perp}$ because $\alpha_0 = \tfrac12v$, and $v\cdot\bar S\subseteq 6\ZZ$ since $v\cdot U = 0$, $v\cdot v = -6$ and $v\cdot(\alpha_1+2\alpha_2) = -6$; so $x\mapsto x+\tfrac13(x\cdot v)v$ is an integral reflection of $\bar S$ with mirror (@not:hyperbolic-polytope-setting) $v^{\perp}$. Here (A1) holds although $\alpha_0\notin\bar S$.
:::

::: {.proposition #prop:facet-angles-aegs title="The induced facet angles at every white node of the AEGS cusp diagrams"}
Read the nodes of [@AEGS25, Fig. 7; @AEGS25, Fig. 8], using its definition in §3.4: for simple roots $\alpha_i$,
$$
g_{ij}=\frac{(\alpha_i,\alpha_j)}{\sqrt{\alpha_i^2\alpha_j^2}},
$$
and a single, double, thick, or dotted bond records respectively $g_{ij}=\tfrac12$, $g_{ij}=\tfrac1{\sqrt2}$, $g_{ij}=1$, or $g_{ij}>1$. The same paragraph states that white nodes are $(-2)$-roots and black nodes $(-4)$-roots. The five diagrams have respectively $12,10,12,11,14$ nodes; the white ones are
$$
\begin{array}{c|c|c}
\text{cusp}&\text{figure node}&\text{printed root in the Sterk transcription}\\ \hline
2&10&r_{10}\\
3&5,9&r_8,r_{12}\\
4&7,9&r_{10},r_8\\
5&9,10,11,12&r_{14},r_{12},r_{11},r_{13}.
\end{array}
$$
Cusp $1$ has no white node. The node order at each cusp, the coloured bond lists, the exact integral root representatives, and the resulting integral wall (@not:coxeter-polytope-faces) Gram matrices are printed in `computations/reports/coble_enriques-white-root-facets-run.txt`; the coloured graph match to Figures 7--8 is checked entry by entry in `computations/reports/coble_enriques-white-root-facets.py`.

Let $\delta$ be a white node and let $i,j$ range over **every** pair of distinct walls other than $\delta^\perp$, including walls orthogonal to $\delta$. Put $\theta_{ij}=\arccos g_{ij}$ and define $\phi_{ij}$ by
$$
\cos\phi_{ij}
 =\frac{g_{ij}+g_{\delta i}g_{\delta j}}
 {\sqrt{(1-g_{\delta i}^2)(1-g_{\delta j}^2)}}.
$$
The value $1$ denotes a parallel pair and a value $>1$ a pair that does not meet. The complete tables of these values have the following multisets.
$$
\begin{array}{c|c|c|r|r|r|r|r}
\text{cusp}&\delta&\text{remaining walls}&\pi/2&\pi/3&\pi/4&
 \text{parallel}&\text{no intersection}\\ \hline
2&10& 9&28&7&1&0&0\\
3& 5&11&44&6&3&1&1\\
3& 9&11&44&6&3&1&1\\
4& 7&10&36&7&2&0&0\\
4& 9&10&36&7&2&0&0\\
5& 9&13&62&6&7&2&1\\
5&10&13&62&6&7&2&1\\
5&11&13&62&6&7&2&1\\
5&12&13&62&6&7&2&1
\end{array}
$$
Thus every intersecting pair of induced walls has angle $\pi/2$, $\pi/3$, or $\pi/4$. Exactly one of the nine facets (@def:facet-maximal-face) is the nine-wall chamber of @thm:coble-cusp-chamber: the facet at node $10$ of cusp $2$. Its bonds are
$$
1-2,\quad 2-3,\quad 1-4,\quad 1-5,\quad 5-6,\quad 6-7,\quad 7-8,\quad 8-9,
$$
with $8-9$ double and all others single.
:::

::: {.proof}
The integral wall Gram matrices in the record are computed from the printed root representatives, and their normalized off-diagonal entries reproduce the coloured bond lists of the printed figures. This verifies the input before any facet is taken. The full pair-by-pair angle tables are in the transcript beside its code.

All nine white nodes have only double incident bonds. If $i,j$ are both orthogonal to $\delta$, then $\phi_{ij}=\theta_{ij}$. If $i$ is joined to $\delta$ by a double bond and $j$ is orthogonal to $\delta$, then $\cos\phi_{ij}=\sqrt2\,g_{ij}$; hence a single, double, or thick bond $i-j$ becomes respectively double, thick, or non-intersecting. If both $i$ and $j$ are double-bonded to $\delta$, then $\cos\phi_{ij}=2g_{ij}+1$; in each printed case $i$ and $j$ are nonadjacent, so the induced bond is single. The remaining pairs are orthogonal. These substitutions give every entry of the table, including the parallel and non-intersecting pairs. In particular, none of the earlier values $\arccos(1/3)$ or $\arccos(1/\sqrt3)$ occurs at a white node, and the deleted angle-sum argument was not a valid test of the spherical link.

At cusp $2$, deletion of the white node $10$ changes the bond $8-9$ from single to double and leaves the displayed nine-wall diagram. The transcript checks this bond list against @thm:coble-cusp-chamber. The other facets have $11$, $10$, or $13$ induced wall restrictions. Even if each listed parallel pair identified two restrictions, the totals would remain at least $10$, $10$, and $11$ respectively, so they cannot produce the nine-wall diagram.
:::

::: {.lemma #lem:cusp-root-lift-independence title="Lift independence of the perpendicular discriminant form at a white cusp root"}
Let $\eta\in T_{\En}$ be primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) and let $\delta\in\eta^\perp$ satisfy $\gcd((\delta,\eta^\perp))=1$. For every $k\in\ZZ$ there is an integral isometry $u_k$ that fixes $\eta$, acts trivially on $\eta^\perp/\ZZ\eta$, and satisfies $u_k(\delta)=\delta-k\eta$. Consequently the lattices $\delta^\perp$ and $(\delta+k\eta)^\perp$ are isometric and have the same discriminant quadratic form (@def:discquad).
:::

::: {.proof}
Choose $a\in\eta^\perp$ with $(a,\delta)=1$. In the version actually read, arXiv:0810.1614v1, §3.1, Lemma 3.1 and formula (4) give precisely the Eichler transvection displayed next, and the integrality assertion following equation (10) of that version, applies because $\eta$ and $a$ are integral vectors with $a^2$ even (@def:even-bilinear-form). The *J. Algebra* record cited by the bibliography supplies publication data only. Explicitly,
$$
E_{\eta,a}(x)=x+(x,\eta)a-(x,a)\eta-\frac{a^2}{2}(x,\eta)\eta
$$
and it is integral on $T_{\En}$. Direct expansion gives $E_{\eta,a}(\eta)=\eta$ and $E_{\eta,a}(\delta)=\delta-\eta$. Moreover, for $x\in\eta^\perp$,
$$
E_{\eta,a}(x)-x=-(x,a)\eta,
$$
so $E_{\eta,a}$ acts trivially on $\eta^\perp/\ZZ\eta$. Take $u_k=E_{\eta,a}^k$. An isometry $u$ identifies $\delta^\perp$ with $u(\delta)^\perp$, which proves the last assertion.
:::

::: {.proposition #prop:cusp-white-root-complements title="The perpendicular lattices of the nine white cusp-diagram roots"}
For each of the nine white roots in @prop:facet-angles-aegs, and for every lift $\delta$ of that root to $\eta^\perp\subset T_{\En}$, the perpendicular $\delta^\perp$ is isometric to
$$
T_{\Co}=\langle2\rangle\oplus E(2)
 =\langle2\rangle\oplus U(2)\oplus E_8(2),
$$
the lattice of [@DK13, (3.6)]. Its discriminant group is $(\ZZ/2\ZZ)^{11}$, and the normal form of its discriminant quadratic form (@def:discquad) is
$$
\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix}^{\oplus 5}
  \oplus(1/2),
$$
with values in $\QQ/2\ZZ$.
:::

::: {.proof}
The exact representatives of the nine roots satisfy $\delta^2=-2$ and $\gcd((\delta,\eta^\perp))=1$, as the transcript prints next to each candidate. By @lem:cusp-root-lift-independence it therefore suffices to compute on those representatives.

For each representative the record prints a $\ZZ$-basis $B$ of $\delta^\perp$ and the Gram matrix $H_\delta=BGB^{\mathit T}$. Every $H_\delta$ has rank $11$ and determinant $-2048$. The same owner call
`IntegralLattice(H).discriminant_group().normal_form()`
on each $H_\delta$ and on the displayed model $T_{\Co}$ returns identical value modules, invariants, quadratic matrices, and bilinear matrices; the common output is the normal form in the statement. The nine triples (cusp, figure node, printed root) are listed at the end of the transcript, which terminates with `PYEXIT=0`; their matrices and full normal forms appear in the per-candidate sections.

The perpendicular is even because $T_{\En}$ is even, and it has signature $(p,q)=(2,9)$ because $\delta^2<0$. Its discriminant group has order $2^{11}$, and the final $(1/2)$-summand distinguishes the $2$-elementary invariant $\delta=1$. Thus $a=p+q=11$ and its invariants are $(11,11,1)$. The existence hypotheses of @thm:two-elementary-classification hold directly: $p,q\ge1$, $a=p+q$, $p+q+a=22$ is even, and the further listed conditions impose nothing when $\delta=1$, $a\ne0,1,2$. Its uniqueness clause ([@Nik80, Thm. 3.6.2]), rather than @prop:coble-transcendental, gives $\delta^\perp\cong T_{\Co}$.
:::

::: {.theorem #thm:coble-restricted-semifan title="The restricted Coxeter semifan at cusp 2 is the marked Coble semifan"}
Let $\eta$ be the cusp-$2$ isotropic vector (@def:isotropic-subspace), let $\delta=r_{10}$, let $C_\delta$ be the facet (@def:facet-maximal-face) of the AEGS cusp-$2$ chamber computed in @prop:facet-angles-aegs, and put
$$
\bar S=(\delta^\perp\cap\eta^\perp)/\ZZ\eta .
$$
Then $\bar S\cong\langle2\rangle\oplus E_8(2)$ and:

1. $C_\delta$ is a fundamental chamber of the full reflection group (@def:reflection) $W^{(2,4)}(\bar S)$, generated by all $(-2)$-roots and all $(-4)$-roots of divisibility $2$ in the sense of [@AN06, Thm. 3.1], and it is the chamber of [@AN06, Table 1], entry $(9,9,1)$;
2. intersection with $\bar\delta^\perp$ identifies the AEGS semifan (@def:semitoroidal-compactification) $\mathcal F^2$ of [@AEGS25, Defs. 5.3 and 5.4], with the generalized Coxeter semifan (@def:generalized-coxeter-semifan) of $C_\delta$ whose irrelevant set is the single interior spur, in the manuscript's current wall labels $\{4\}$; and
3. after reordering the walls as
$$
(v_1,v_2,v_3,v_4,v_5,v_6,v_7,v_8,v_9)
 =(3,2,1,5,6,7,8,9,4),
$$
the irrelevant root is $v_9$ and the restricted irrelevant group is $\langle s_{v_9}\rangle\cong S_2$, while $v_1,\dots,v_8$ are relevant.

Cusp $2$ is the one cusp of $\fentwo$ at which this chamber occurs: at cusps $3$, $4$ and $5$ the facet of a white node has $11$, $10$ and $13$ distinct walls, and all four cusps carry Coble $0$-cusps with boundary lattice $(9,9,1)_1$, so the boundary lattice alone does not locate the chamber.
:::

::: {.proof}
The exact representatives give $\bar S=\ZZ(e+f)\oplus E_8(2)$ in the basis used for Figure 7. For $i<10$, the projected normals are $w_i=r_i+\tfrac12(r_i,\delta)\delta$, integral vectors of $\bar S$; only $w_9=r_9+\delta$ differs from $r_i$. The record `computations/reports/coble_cusp2-restricted-semifan.py` and its transcript print these coordinates and verify $w_9^2=-2$, $w_i^2=-4$ for $i<9$, and the divisibility required for each reflection to be integral (divisibility $2$ at $w_9$ and at the eight $(-4)$-vectors). The nine hyperplanes are distinct because their Gram matrix is nonsingular.

All hypotheses of Case B of @thm:semifan-restriction hold. The mirror (@not:hyperbolic-polytope-setting) $r_{10}$ is on the boundary of AEGS Figure 7's folded triangle, hence relevant by Definition 5.4. Its only nonorthogonal incidence is the double bond $9-10$, which has the even label $4$. The projected roots are reflective (@def:reflective-lattice) by the preceding paragraph. @prop:facet-angles-aegs gives only $\pi/2,\pi/3,\pi/4$ as intersecting induced angles, with no parallel pair at this candidate. Relevance is collision-free because the nine restricted hyperplanes are distinct, and the sole irrelevant wall (the spur) is orthogonal to the cut mirror, so the effective marking is the literal inherited one by part 3. Therefore $C_\delta$ is a fundamental chamber of $W_\delta$, and intersection is the generalized Coxeter semifan with the inherited marking.

Now let $W_\delta$ be generated by these nine projected reflections. Their Gram matrix in the displayed AN order is exactly that of @thm:coble-cusp-chamber, namely a chain $v_1-\cdots-v_8$ with $v_7-v_8$ double and $v_8$ open, and the additional $v_9$ attached to $v_3$. Mapping the nine projected normals to the corresponding normals of the AN chamber preserves all pairings; it therefore induces an isometry between their real spans and identifies the two simplicial chamber cones (@def:closed-cone). In particular, $C_\delta$ and the AN chamber have the same finite hyperbolic volume (@def:hyperbolic-volume), the AN chamber being of finite volume by @thm:coble-cusp-chamber's source in [@AN06, Table 1]. Also $W_\delta\subseteq W^{(2,4)}(\bar S)$ by the checked squares and divisibilities. The fundamental-covolumes of the two groups are the volumes of these chambers, so
$$
[W^{(2,4)}(\bar S):W_\delta]
 =\frac{\operatorname{vol}(C_\delta)}
        {\operatorname{vol}(C_{\mathrm{AN}})}=1 .
$$
The groups are equal and $C_\delta$ is a fundamental chamber of the full group, proving (1).

The marking is AEGS Definition 5.4: roots on the folded triangle's boundary are relevant, and Figure 7's interior spur is the only irrelevant root. Lemma 5.5 attaches that marking to $\mathcal F^2$. It descends unchanged by @thm:semifan-restriction, while @thm:semifan-restriction(3) supplies the generalized fan identification. The only irrelevant reflection is integral and of order $2$, so its group is $S_2$, in agreement with AEGS Lemma 5.6. Current node $4$ is named $v_9$ by the displayed reordering, proving (2) and (3).
:::

::: {#rmk:mirror-case-parity-hypothesis .remark title="Why the mirror case has a parity hypothesis"}
In Case B, (B3) is used to make each induced wall reflection integral on $\bar S$, and (B4) is used to make $C_\delta$ a Vinberg chamber. The additional even-incidence condition (B2) serves a different purpose: it supplies the element of $\Stab_W(H_\RR)$ inducing that reflection, hence it makes the $W_\delta$-chambers coincide with the restriction of the original chamber decomposition. Without this compatibility, proving that one facet has Coxeter angles would not prove equality of the two semifans.
:::

## Dependency graph for further work {#sec-dependency-graph}

The [goal and dependency table](#sec-coble-goals-and-dependencies) is the common order for this chapter and the GitHub tree. Its first input is the actual surface, cover, polarization and contracted-pair functors. Two branches then supply the stable-model construction:

- Geometric comparison supplies the relative divisor, involutions, contractions and the relation to the intended Coble objects (@prob:projective-coverage, @prob:cover-singular-equivalence, @prob:period-diagram).
- Integral cusp classification supplies the acting group, cusp stabilizer images and complete chambers; those supply the affine data, surgeries and compatible triangulations (@prob:coxeter-completeness, @prob:affine-realization).

The branches meet at equivariant Kulikov and divisor models, the dlt quotient and the stable contraction (@prob:algebraic-extension, @prob:dlt-quotient, @prob:stable-proj). Their component classification and geometric constancy statements then supply the direct semifan and KSBA comparison (@prob:component-classification, @prob:direct-semifan, @prob:autonomous-theorem, @prob:comparison-theorem). The final comparison cannot be a prerequisite of the degeneration construction that it uses.

The normalized arithmetic Heegner restriction is already proved. Decorated-root boundary Torelli and normality before normalization are additional geometric questions, with their own specified targets. Alternative strategies in @sec-strategies are alternatives: using one does not make every lemma of every other strategy necessary. Independent finite-order lifting computations require their own consumer and do not enter this chain merely because they involve the same lattice.

## Summary of results {#sec-status-ledger}

The table lists each statement, whether it is proved, and the section that proves or states it.

| Statement | Status | Section |
| :--- | :--- | :--- |
| Local invariant $(4,4)$ node construction | established | @sec-invariant-system |
| Local $\frac{1}{4}(1,1)$ quotient | established | @sec-cover-quotient |
| Explicit equivariant smoothing | established for the projective family | @sec-equivariant-smoothing |
| Coverage of the complete Coble locus | required theorem | @sec-projective-coverage |
| The direct period image misses every $(-2)$-Heegner divisor of $T_\Co$ | proved | @thm:direct-period-misses-root-walls |
| Target theorem A, first clause | the cover-stack universal monodromy and smooth period loci are established in @thm:gamma-co-is-the-stack-monodromy and @lem:d2-degree-two-base; the auxiliary direct functor, its coarse image and stack comparison remain @prob:cover-singular-equivalence and @prob:period-diagram | @sec-autonomous-target |
| Target theorem A, clause three, the cusps | the cusp lattice is one lattice at every cusp (@thm:one-cusp-lattice), computed at the four public representatives: rank $9$, determinant $512$, signature $(1,8)$, $2$-elementary with $a=9$, $\delta=1$, that is $I_{1,8}(2)$ (`computations/reports/coble_671-four-cusps-run.txt`); the cusps themselves are four $0$-cusps and seven $1$-cusps (@prop:coble-cong-point-stabilizer(3), @cor:coble-heegner-integral-plane-descent), and the semifans at the four $0$-cusps are @thm:coble-pair-semifan | @sec-autonomous-target |
| Target theorem A, clause three, the diagrams | The four arithmetic stabilizer images and complete reflection chambers are proved in @thm:coble-four-arithmetic-cusp-groups and @prop:coble-recorded-facets-are-arithmetic-chambers: AN types $10a,10i,10f,10c$, with $9,11,10,13$ walls. The nine-wall unpolarized chamber is the degree-two cusp-$2$ case only. The exact root orbits are @prop:coble-cusp-root-orbits. The open geometric target is the actual marked-curve and stable-contraction comparison, including direct relevance and complete Type II/III realization; it is not another finite arithmetic census. | @sec-coxeter; @warn:coble-marking |
| Target theorem A, clause two | not established; it waits on @sec-coble-dlt and on the diagrams above | @sec-autonomous-target |
| Integral and projective sign holonomy | The scalar-twist family realizes $-\id_T$ on the cover stack; deck inertia prevents integral descent to the surface or coarse space. Projective data descend through deck rigidification. The specified effective plane-presentation lift retains its separate sign question. | @thm:no-loop-carries-the-sign; @qst:gamma-co-sign-is-realised |
| The level sets of the discriminant forms of $S_\Co$ and $T_\Co$ | computed exactly: $528$, $496$, $496$, $528$ and $528$, $528$, $496$, $496$ over the $2048$ classes | @rmk:coble-discriminant-levels |
| A primitive $(-4)$-class in $T_{\Co,b}\intersect\Pic$ at the member $b_\star$ | proved, with the class $D_{1,+}-\widehat\iota_{\Co,b_\star}(D_{1,+})$ of two components of split ruling fibres | @thm:direct-period-meets-minus-four |
| $T_{\Co}\cong\langle2\rangle\oplus U(2)\oplus E_8(2)$ | established | @sec-orthogonal-complement |
| $S_{\Co}$ and the composite involution | established as lattice calculations | @sec-coble-involution |
| Labeled embedding uniqueness | required theorem | @sec-labeled-lattice-data |
| Degree-$2$ class is quasipolarized on $\wV$ | established | @sec-resolved-diagram |
| $\lvert-2K_{\widetilde V}\rvert=\{C\}$ generically | established | @sec-anti-bicanonical |
| Stable divisor $R^\sharp$ and numerical formulas | established on the projective one-node locus | @sec-ramification-divisor |
| Open KSBA pair $(V^\sharp,\epsilon R^\sharp)$ | established fiberwise on the general locus | @sec-canonical-contraction |
| Direct moduli equivalence in families | required theorem | @sec-singular-moduli |
| Comparison of the four groups | the four-label image equals the Heegner group and the positive half of the congruence group; the latter inclusion has index two. The member's chamber group equals that positive half generically and is strictly smaller at the stated special member (@cor:four-groups-decided; @cor:g3-g4-decided); the memberwise chamber condition differs at @thm:chamber-subscript-image. No equivalence of geometric functors follows from this equality alone | @sec-four-groups |
| Full orthogonal stabilizer exact sequence | established lattice lemma | @sec-stabilizer-sequence |
| Unpolarized cusp count | established with standard lattice input | @sec-unpolarized-cusps |
| Stable cusp count: $527$ $0$-cusps and $189\,720$ $1$-cusps | established; the $0$-cusp count is @thm:coble-zero-cusp-count(2) | @sec-finite-orbits |
| Finite $O(A)$ orbit tables | established computation | @sec-finite-orbits |
| Unpolarized Coxeter chamber | established | @sec-unpolarized-coxeter |
| Polarized wall-slice arrangements | established computations | @sec-wall-slices |
| Polarized Coble Coxeter diagrams | the lattice is one, $I_{1,8}(2)$, at every cusp (@thm:one-cusp-lattice); the folded diagrams at the four stabilizer images are not established | @sec-coxeter |
| The tuple of integral-affine data | defined; realization open | @sec-coble-integral-affine-tuple |
| Direct dlt and stable-model theorem | open | @sec-coble-dlt |
| Exact Coble semifans | established at the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$ by restriction, with the effective marking given by @thm:semifan-restriction (the actual group is determined by @thm:gamma-co-is-the-stack-monodromy, and @thm:o2-positive-parabolic-families proves that no line orbit splits); no marking at the one $0$-cusp of $F^{\mathrm{un}}_\Co$ | @sec-direct-semifans, @sec-coble-pair-semifan |
| Normalized arithmetic Heegner restriction | proved by @thm:coble-semitoroidal-normalized-closure and @cor:coble-polarized-semitoroidal-closures; direct stable-family identification and any comparison before normalization remain separate | @sec-heegner-target |
| Target theorem B | its arithmetic group and normalization inputs are stated above; the geometric family, divisor, stable-limit and boundary comparisons remain the precisely scoped assertions of @prob:comparison-theorem | @sec-heegner-target |

: Statements of the report and the sections that prove or state them. {#tbl-status-ledger}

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

## Appendix: candidate wall-slice arrangements {#sec-appendix-wall-slices}

This appendix gives the finite arrangements obtained by slicing selected AEGS Enriques chambers by selected white-root hyperplanes, with the Gram entry of @sec-gram-correction.
Whether each is a complete Coxeter diagram is @prob:coxeter-completeness.

White vertices below have square $-2$ and black vertices have square $-4$.
A double arrow denotes the non-simply-laced Coxeter edge between roots of unequal length; $==$ denotes a thick edge; and $\cdots$ denotes a dotted edge.

### Slice over the triangular AEGS cusp {#sec-slice-2}

The arrangement $G_{\mathrm{slice}}^2$ has nine vertices.
The vertices $c_0,\ldots,c_7$ are black and $c_8$ is white.
Its edges are

\[
c_0-c_3,
\qquad
c_1-c_2-c_3-c_4-c_5-c_6-c_7\dto c_8.
\]

This arrangement agrees with the standard unpolarized chamber after a relabelling.

### First square-cusp slice {#sec-slice-3}

The white vertices are $c_0,c_7,c_8$ and the black vertices are $c_1,\ldots,c_6,c_9,c_{10}$.
The nonzero edges are

\[
c_0\dto c_1,
\qquad
c_0==c_8,
\]

\[
c_1-c_2-c_3-c_4-c_5-c_6\dto c_7,
\]

\[
c_3-c_9,
\qquad
c_7\dto c_{10},
\qquad
c_8\cdots c_{10}.
\]

### Second square-cusp slice {#sec-slice-4}

The white vertices are $c_5,c_7$ and all other displayed vertices are black.
The edges are

\[
c_0-c_1-c_2-c_3-c_4\dto c_5,
\]

\[
c_0-c_6\dto c_7,
\qquad
c_0-c_8,
\qquad
c_4-c_9.
\]

### Third square-cusp slice {#sec-slice-5}

The white vertices are $c_0,c_8,c_9,c_{10},c_{11}$ and the black vertices are $c_1,\ldots,c_7,c_{12}$.
The edges are

\[
c_0\dto c_1,
\qquad
c_0\dto c_7,
\qquad
c_0==c_{11},
\]

\[
c_1-c_2-c_3-c_4-c_5-c_6-c_7,
\]

\[
c_2\dto c_8,
\qquad
c_4\dto c_9,
\qquad
c_6\dto c_{10},
\]

\[
c_8\dto c_{12},
\qquad
c_{10}\dto c_{12},
\qquad
c_9==c_{11},
\qquad
c_{11}\cdots c_{12}.
\]

## Residual open points {#sec-residual-open-points}

1. The descent category of the degree-$2$ class on the singular Coble model---Cartier line bundle, reflexive sheaf, or numerical class in special families---is open and must be fixed as part of the direct moduli theorem.
   The generic projective model supports the stated numerical and ampleness properties.

2. The family-theoretic construction of the canonical cover and simultaneous resolution is the cover--singular equivalence theorem (@prob:cover-singular-equivalence) together with the root-marked universal-family lemma of Strategy A (@prob:A2).

## Source map {#sec-source-map}

The following references indicate where the standard theories used in this report may be consulted.

- AEGS [@AEGS25] is the controlling model for the projective diagram, unique embedding chain, cusp folding, integral-affine quotient models, generalized Coxeter semifans, and the finite/no-further-coarsening step.

- Nikulin [@Nik80] is the primary source for even $2$-elementary lattices, discriminant forms, and primitive embeddings.

- Namikawa [@Nam85] and Sterk [@Ste91] control the Enriques period and cusp theory used in the Heegner strategy.

- Dolgachev--Kond\=o [@DK13] treat orthogonal modular descriptions of classical Coble surfaces.

- Vinberg [@Vin72; @Vin75] supplies the reflection-group algorithms and Coxeter theory.

- Alexeev--Engel and related work [@AE22; @AE23; @AEH21; @AET23; @ABE22] supplies recognizable divisors, integral-affine models, and semitoroidal normalizations of K3 moduli.

- Koll\'ar, Koll\'ar--Mori, Koll\'ar--Xu, and Birkar [@KM98; @Kol23a; @KX20; @Bir23] supply the MMP and KSBA framework.

- Kulikov, Persson--Pinkham, Friedman--Scattone, Gross--Hacking--Keel, Engel, and Engel--Friedman [@Kul77; @PP81; @FS86; @GHK15a; @GHK15b; @Eng18; @EF21] supply the degeneration and integral-affine background.

- The Stacks Project [@Stacks] is a general reference for relative spectra, finite morphisms, normalization, descent, and family-theoretic language.

## The acceptance items, item by item {#sec-a20-status}

The issue's acceptance is a list, and this section holds it in one place: each entry, whether it is settled, and the statement that settles it. A settled entry cites the block or the record that decides it; an open one names the input it waits on. Nothing here is new mathematics, and no entry is claimed settled without the statement beside it.

| entry | status | decided by, or waiting on |
|:---|:---|:---|
| A20 1(a) | met | `computations/reports/coble_a20-owner-capabilities-run.txt`, lines 7 and 23: $T_\Co$ of determinant $-2048$ and signature $(2,9)$, and `discriminant_representation_is_surjective()` returning `True` |
| A20 1(b) | met | the same transcript, lines 15 and 17--18: the typed isometry to $A_{T_\En}(-1)$, the twisted identity on all $1024$ classes, $1024$ distinct images |
| A20 1 | decided at the Heegner/congruence reading; direct memberwise equality refuted | $\Gamma^{\mathrm{Hdg}}_{\Co,2}=\Gamma^\theta_\Co=\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$; generic direct equality and special-member strictness are @cor:four-groups-decided |
| A20 2 | decided: reflected labels conjugate, chamber-inclusive equality refuted | @thm:reflected-pair-integral-gluing for the actual integral reflected pair and @thm:chamber-subscript-image for the missing restriction at $b_\star$; the exact Picard rank is irrelevant to this counterexample |
| A20 3 | met | @thm:no-loop-carries-the-sign and @thm:sign-is-isotropy, with @thm:coble-block-sign-in-w for the word; the reduction to the block sign is @lem:sign-reduces-to-positive-plane |
| #720 (D1) | met, decided false | @cor:d1-minus-two-half for the $(-2)$ half, @thm:d1-minus-four-half for the $(-4)$ half with @cor:d1-concrete-witness, and the record `computations/reports/coble_663-d1-level-orbits-run.txt` |
| #720 (RI) | met, decided false | @prop:kernel-exceeds-short-roots; the surviving index is @qst:gamma-co-reflection-index |
| #720 (REL) | met | the block sign and $-\id_{T_\Co}$ lie in $W(T_\Co)$ (@thm:coble-block-sign-in-w, with the $2$-adic computation @lem:coble-2adic-closure-short-roots the odd-local coinvariant record `computations/reports/coble_663-rel-odd-local-perfection-run.txt`, and the spin-lift record `computations/reports/coble_663-rel-spin-lifts-run.txt`), so the block-diagonal section exists (@cor:coble-rel-section); the reduction to the explicit $k\in\Gamma(4)$ (@lem:block-sign-reduces-to-gamma-four) is no longer needed |
| #720 (INV) | met, decided false | @thm:chamber-subscript-is-a-condition; the part that holds is @lem:chamber-preserved-on-period |
| #720 $G_3$ | generic direct equality; memberwise identification refuted | @cor:g3-g4-decided; the chamber obstruction is @thm:chamber-subscript-image |
| #720 $G_4$ | strictly larger than $G_3$ | @cor:g3-g4-decided |

The precise labelled extension question is decided by @thm:reflected-pair-integral-gluing and the full memberwise equality is refuted by @thm:chamber-subscript-image. Neither conclusion depends on the Picard rank of $b_\star$. (REL) holds by @thm:coble-block-sign-in-w and @cor:coble-rel-section.

## Conclusion {#sec-conclusion}

The open geometry of the Coble compactification problem is governed by invariant nodal $(4,4)$ curves, a nodal K3 cover with two commuting involutions, the lattice $T_{\mathrm{Co}} \cong \langle2\rangle\oplus U(2)\oplus E_8(2)$, and the singular stable pair $(V^\sharp,\epsilon R^\sharp)$.

On the resolution, the degree-$2$ class is a quasipolarization, $|-2K|$ consists generically of one rational $(-4)$-curve, and the crepant dlt boundary is

\[
\frac{1+\epsilon}{2}C+\epsilon R_{\wV}.
\]

The open problems are the labeled embedding rigidity, complete Vinberg chambers, algebraic realization of this tuple of integral-affine data, intrinsic relevance of walls, and the comparison between the autonomous compactification and the normalized Enriques Heegner closure; the universal integral monodromy of the specified one-node cover-tuple stack is the four-label group by the marked-family proof of @thm:B25. Its sign is realized by the scalar-twist family, and the integral system does not descend to the coarse space (@thm:no-loop-carries-the-sign). The auxiliary-to-intrinsic functor comparison remains @prob:cover-singular-equivalence.

The autonomous strategy organizes these issues into direct Coble analogues of the AEGS theorem chain.
The Heegner strategy organizes them into arithmetic normalization, universal-family, and no-further-coarsening statements.
A complete proof may combine the two, but it must eventually identify their lattices, groups, divisors, cusp structures, semifans, and KSBA families as the same mathematical objects.

## References {.unnumbered}

::: {#refs}
:::
