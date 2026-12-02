---
title: "Research Statement"
abstract: "The search for geometrically meaningful compactifications of moduli spaces of algebraic varieties is a central problem in algebraic geometry. My research focuses on explicitly and effectively classifying boundary strata of stable pair compactifications of Enriques and Coble surfaces."
---

# Overview

My research is in algebraic geometry, particularly in explicit combinatorial techniques for compactifying moduli spaces of algebraic surfaces over \( {\mathbf{C}} \) and classifying their boundaries.
For a given moduli space, there are often many choices of compactifications, leading to a need to study comparisons between them and their relative advantages and disadvantages.
In particular, a natural question to ask is whether or not the boundaries have geometric and modular meanings, exhibited as degenerating limits of smooth surfaces.
Toward this end, we turn to the **stable pair compactifications** of [@KS88; @Ale96; @Kol23a].

The KSBA compactification generalizes the Deligne-Mumford compactification \( \overline{{ \mathcal{M}_{g, n} }} \) [@DM69] of \( { \mathcal{M}_{g, n} } \), the moduli space of genus \( g \) curves with \( n \) marked points, to higher-dimensional varieties.
By [@MFK94; @Nam76; @AN99; @Ale02], a similarly modular compactification \( \overline{{\Ag}} \) of the moduli space \( {\Ag} \) of principally polarized abelian varieties via stable pairs exists.
The normalization of \( \overline{{\Ag}} \) coincides with a particular choice of toroidal [@AMRT10] compactification by the work of [@KS88] and [@Ale96].

More recently, similar compactifications have been constructed for moduli spaces of K3 surfaces.
[@AET23] addresses \( F_2 \), the moduli space of degree 2 primitively polarized K3 surfaces, and [@ABE22] studies \( F_{\mathrm{ell}} \), the moduli space of elliptic K3 surfaces, which embeds into \( F_2 \). [@AE23] addresses \( F_{2d} \), polarized K3 surfaces of degree \( 2d \) for \( d\geq 1 \), developing the theory of *recognizable divisors*, which gives comparison morphisms between KSBA and semitoroidal compactifications.
[@AEH24; @AE22] extend the theory further to K3 surfaces with nonsymplectic automorphisms and nonsymplectic involutions respectively.

In [@AEGS25], we built upon these ideas to describe the stable pair compactification of \( F_{\En, 2} \), the moduli space of degree 2 numerically polarized Enriques surfaces, leveraging the theory of ADE surfaces developed in [@AT17].
In my current project, I extend these ideas to \( \fco \), the moduli space of Coble surfaces, regarded as a divisor in \( F_{\En} \), the moduli space of unpolarized Enriques surfaces.

## Compactifications

My work builds on the theory of compactifications of K3 surfaces.
In compactification problems, one allows smooth surfaces to degenerate into surfaces with controllable and well-understood singularities.
Our primary choices of compactifications include the following:

- The Baily-Borel compactification [@BB66], which is amenable to lattice theory.
  However, surfaces on the boundary lack clear interpretations as limits of smooth surfaces.
  These compactifications are generally "small", since they involve adjoining finitely many components of dimension at most two, and thus the boundary is comprised of points and modular curves with various level structures.
  In favorable cases, the number of boundary cusps and their incidence relations can be concretely computed, and thus the boundary can be encoded in an incidence diagram.

- Toroidal compactifications, which can be studied using toric geometry.
  These are determined by the data of a collection of fans ranging over the Baily-Borel cusps.
  However, there are infinitely many choices of such data, and it is often unclear which choices (if any) lead to modular compactifications.
  Again in favorable cases, these fans can be described explicitly.

- The semitoroidal compactifications of [@Loo02] which simultaneously generalize both of the above.
  They are similarly specified by a collection of infinite-type "semifans", of which there is not an *a priori* distinguished choice.
  However, the boundary strata can be studied using tools from Hodge theory, Picard-Lefschetz theory, lattice-theoretic techniques, and the rich combinatorial structures of Coxeter groups and integral affine geometry.

- The KSBA stable pair compactifications.
  An alternative from the log minimal model program, this yields a moduli space whose boundary strata admit strong geometric interpretations as limiting surfaces with controlled singularities.
  However, this comes at a cost -- it is generally very difficult to classify or describe the boundary.

A central theme in my research is to construct KSBA compactifications and classify their boundary strata by relating them to particular choices of semitoroidal compactifications.
In this way, one can construct compactifications that are simultaneously modular and amenable to explicit computations.
In [@AEGS25], we prove the following:

::: {.theorem #thm:aegs-normalization-comparison-morphism title="Normalization comparison for degree-two Enriques moduli"}
There is an isomorphism
\[
\qty{ \overline{F_{\En, 2}} }^\nu \cong \overline{F_{\En, 2}}^{{\mcf}}
\]
between the normalization of the KSBA compactification of \( F_{\En, 2} \), the moduli space of degree two numerically polarized Enriques surfaces, and a semitoroidal compactification associated to an explicit collection of semifans \( {\mcf} \).

The semifan data \( {\mcf} \) can be combinatorially described in terms of tilings of hyperbolic spaces by polytopes, Coxeter diagrams, and integral affine spheres with involutions.
There is a complete classification of KSBA stable limits of such Enriques surfaces in terms of ADE+BC surfaces.
Furthermore, the structure of \( \del \overline{F_{\mathrm{En}, 2}} \) can be read off of Coxeter diagrams in a straightforward manner.
:::

## Past Work

### Compact moduli spaces of Enriques surfaces

An **Enriques surface** is a non-rational minimal algebraic surface \( Y \) of Kodaira dimension \( \kappa(Y) = 0 \) for which \( h^1({\mathcal{O}}_Y) = h^2({\mathcal{O}}_Y) = 0 \) and \( K_Y \) is nontrivial 2-torsion.
[@Enr07] originally constructed such surfaces, motivated by relating the rationality of a surface to its irregularity \( q_Y \definedas h^1({\mathcal{O}}_Y) \). There has been a resurgence of interest in moduli spaces of Enriques surfaces, c.f. [@Vie95; @Lie13; @GH15; @CDGK18; @Knu20; @CDL25; @For20].

Away from characteristic 2, deformations of (numerically polarized) Enriques surfaces are unobstructed by [@Ill79; @Lan83], yielding a quasi-separated 10-dimensional Artin stack of finite type over \( {\mathbf{C}} \) by [@CDL25, Thm. 5.11.6].
By [@Kon94], the coarse moduli space is known to be rational.
As for K3 surfaces, Enriques surfaces admit a global Torelli theorem and thus a coarse space \( F_{\En} \) of unpolarized surfaces birational to a Shimura variety \( D/\Gamma \) of orthogonal type, yielding a type IV Hermitian symmetric domain.
Fixing a numerical polarization of degree \( 2d \) yields a quasiprojective, non-proper moduli space \( F_{\En, 2d} \).

Every Enriques surface can be obtained as a quotient \( X/\iota \) of a K3 surface \( X \) by a nonsymplectic fixed-point-free involution \( \iota \). Thus the moduli space of Enriques surfaces can be related to moduli of K3 surfaces with nonsymplectic involutions, allowing us to leverage the theory of [@AE22] to describe compactifications \( \overline{F_{\En}} \) and \( \overline{F_{\En, 2}} \) and arrive at @thm:aegs-normalization-comparison-morphism.
A key insight in this paper is that the Coxeter diagrams for \( F_{\En, 2} \) can be obtained as quotients by involutions of the diagrams for K3 surfaces.
Leveraging and extending the theory of ADE surfaces in [@AT17] to Dynkin diagrams of types \( B \) and \( C \), we arrive at a description of the irreducible components of KSBA degenerations which is largely in terms of explicit toric varieties.

## Current Work

### Compact moduli spaces of Coble surfaces

::: {.remark #rmk:researchstatement}
A Coble surface is a smooth projective rational surface \( S \) with \( {\left\lvert {-K_S} \right\rvert} = \emptyset \) but \( {\left\lvert {-2K_X} \right\rvert}\neq \emptyset \). Such surfaces arise from the work of [@Cob19] and [@Cob29] on Cremona transformations of \( {\PP}^2 \) preserving an irreducible rational sextic \( C \) with ten nodal singularities.
The blowup \( S \) of these nodes yields a Coble surface.
Coble surfaces occur as degenerations of Enriques surfaces and were ultimately classified in [@DZ99].
As such, they are closely tied to the theory of algebraic K3 surfaces with nonsymplectic involutions, which were classified by [@Nik79].
For a reduced sextic \( C \), the double cover of \( S \) branched along the proper transform of \( C \) is a K3 surface \( X \) which can be realized as a degeneration of the universal double cover of an Enriques surface, where \( X \) is allowed to acquire an \( A_1 \) singularity fixed by the Enriques involution.

Denote by \( F_{\Co, n} \) the moduli space of Coble surfaces with \( n \) boundary components.
It is well-known that \( 1\leq n\leq 10 \), and the case \( n=1 \) corresponds to the surfaces originally studied by Coble.
By [@DK13], the moduli space \( \fco \definedas F_{\Co, 1} \) is known to be rational, but very little else is known about these moduli spaces.
In particular, compactifications of \( F_{\Co, n} \) have not yet appeared in the literature, despite their close relation to Enriques surfaces.
:::

::: {#rmk:divisors-for-coble-compactification .remark}
Towards constructing such a KSBA compactification, one can form a period domain for \( \fco \) and study (semi)toroidal compactifications as an intermediate step.
Note that the blowup of a rational plane sextic \( C \) along its ten nodes yields a Coble surface \( S \) with \( n=1 \) boundary components.
The double cover of \( S \) branched along \( C \) is a K3 surface \( X \) containing divisors \( e_0,\cdots, e_{10} \) where \( e_0 \) is the preimage of the pullback of a hyperplane class in \( {\PP}^2 \) and \( e_1,\cdots, e_{10} \) are preimages of the exceptional divisors over the nodes of \( C \).

These divisors in \( X \) generate a sublattice \( S_{\Co} \) of \( \Pic(X) \) with orthogonal complement \( T_{\Co} \), which can be shown to be isometric to the following:
\[
S_{\Co} ={\rm{I}}_{1, 10}(2) \cong \left\langle{-2}\right\rangle \oplus E_{10}(2), \qquad T_{\Co}\cong \left\langle{2}\right\rangle \oplus E_{10}(2)
\]
where \( E_{10} \definedas U \oplus E_8 \) with \( U \) the hyperbolic lattice and \( E_8 \) the lattice associated to the \( E_8 \) Dynkin diagram.
I construct the period domain
\[
\fco \definedas D_{T_\Co}/{\Orth}(T_\Co),\qquad D_{T_\Co} \iscontainedin \left\{{ [\sigma] \in {\mathbf{P}}\qty{T_{\Co}\otimes_{{\mathbf{Z}}} {\mathbf{C}}} {~\mathrel{\Big\vert}~}\sigma^2 = 0,\, \sigma\overline{\sigma }>0 }\right\}
,\]
which is birational to the moduli space of Coble surfaces with \(n=1\) boundary component. Plane models instead give the nine-dimensional locus of ten-point configurations arising as the nodes of an integral rational plane sextic, modulo \(\PGL_3\); this is a proper sublocus of the twelve-dimensional unrestricted quotient \((\PP^2)^{10}//\PGL_3\). Forgetting the plane model is a separate generically finite map, of degree \(12{,}951{,}552\) for the unlabelled generic plane model by the plane-model stabilizer calculation, and is not a birational presentation of \(\fco\). See the plane-model distinction in [the Coble moduli construction](../coble/lattices-and-moduli/moduli-construction.md) and [the degree and stabilizer calculation](../coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group.md). The moduli space \( \fco \) is an arithmetic quotient of a Hermitian symmetric domain of Type IV, and thus admits semitoroidal compactifications, including the canonically defined Baily-Borel compactification \( \overline{ F_{\Co} }^{\operatorname{BB}} \).
:::

::: {.remark #rmk:researchstatement-2}
In my current single-author project, I have studied the boundary \( \del \overline{ F_{\Co} }^{\operatorname{BB}} \) of the Baily--Borel compactification of the Coble arithmetic period quotient. The orthogonal inclusion \(T_{\Co}=\delta^\perp\subset T_{\En}\), for \(\delta^2=-2\), induces a morphism to the ambient unpolarized Enriques arithmetic quotient
\[
F^K_{\En}:=\bD(T_{\En})/\Orth(T_{\En}).
\]
Its image is the \((-2)\)-Heegner divisor. The smooth Enriques moduli space is the complement \((\bD(T_{\En})\setminus\mathcal H_{-2})/\Orth(T_{\En})\), so this is not a morphism to that smooth-surface moduli space [@DK13, §3] (@prop:enriques-nodal-coble-heegner). The group restriction is \(R_{\Gamma^K_{\En}}=\Orth(T_{\Co})\) by @prop:gamma-co-images(2); on connected domains use the positive-component subgroups. The induced finite arithmetic morphism extends to
\[
\eta:\overline{F_{\Co}}^{\operatorname{BB}}\longrightarrow\overline{F^K_{\En}}^{\operatorname{BB}}
\]
by @cons:coble-embedding-extensions and the minimal-extension argument in @thm:coble-semitoroidal-normalized-closure. This specifies the arithmetic target without asserting that the Heegner image is embedded or normal before normalization.
To determine the stratification of \( \overline{ F_{\Co} }^{\operatorname{BB}} \), I apply the *mirror moves* of [@AE22], which are encoded in @fig:mirror-moves-coble-simplified-tikz.

:::
::: {#fig:mirror-moves-coble-simplified-tikz .figure}
\begin{tikzpicture}
\pic {object=mirror-moves/coble};
\end{tikzpicture}

Application of the mirror move algorithm to $S_{\Co} = (11, 11, 1)_1$.
:::
Using this, I have constructed the incidence diagram that represents \( \del \overline{ F_{\Co} }^{\operatorname{BB}} \), which is shown in @fig:coble-cusp-diagram-detailed.
Using lattice theoretic techniques, and in particular an invariant called the *divisibility*, I have determined that \( \eta \) induces the correspondence \( \del \overline{ F_{\Co} }^{\operatorname{BB}}\to \del \overline{ F_{\En} }^{\operatorname{BB}} \) depicted in @fig:enriques-coble-correspondence, which has allowed me to determine that Coble degenerations are *\( \Dc^2 \)-type*, as opposed to *\( {\RP}^2 \)-type*, an essential ingredient for later constructing the correct divisorial log terminal (dlt) models of KSBA degenerations.

::: {#fig:coble-cusp-diagram-detailed .figure}
\input{tikz/fig_Cusp_Diagram_Co.tex}

The boundary of the Baily-Borel compactification of $\fco$.
Rounded nodes indicate points added in the boundary of the compactification $\overline{ F_{\Co} }^{\operatorname{BB}}$, and rectangles indicate modular curves.
Solid arrows $A\to B$ indicate that a point $A$ is contained in the closure of a curve $B$.
:::

::: {#fig:enriques-coble-correspondence .figure}
\input{tikz/fig_Cusp_Correspondence_Co_En.tex}

The cusp correspondence $\eta: \overline{  F_{\Co} }^{\operatorname{BB}} \to \overline{  F_{\En}  }^{\operatorname{BB}}$.
Dotted arrows indicate the boundary correspondence under $\eta$.
:::


::: {.remark #rmk:researchstatement-3}
For the degree-two Coble arithmetic quotient \(F_{\Co,2}\), the root-stabilizer inclusion and the degree-two Enriques-to-del-Pezzo map give
\[
\tilde\eta:\overline{F_{\Co,2}}^{\operatorname{BB}}\longrightarrow\overline{F_{(2,2,0)}}^{\operatorname{BB}},
\]
with the component-preserving groups of @def:gamma-co-groups and [prop:500-nikulin-theory-4](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/1-part-combinatorial/2-chapter-lattice-theory/500-nikulin-theory.md#prop:500-nikulin-theory-4). The latter proposition proves that the intermediate extension image is exactly the degree-two Enriques group, not the full unpolarized group. Thus this arrow belongs to the degree-two cover of the unpolarized Coble period quotient, rather than being an extension from all of \(F_{\Co}\). Its target is the ambient arithmetic compactification used in [@AEGS25], whose geometric K3 locus has its own period exclusions. Of its four zero-dimensional Coble cusps, the one over Sterk’s cusp $2$ maps to the cusp with boundary lattice $U\oplus E_8^2=(18,0,0)_1$, while those over cusps $3,4,5$ map to the $(18,2,0)_1$ cusp (@thm:coble-k3-cusp-target-images). The failure of this assignment to descend to the unpolarized quotient is proved in @prop:unpolarized-coble-k3-cusp-nondescend, and @prop:coble-k3-cusp-descent-group identifies the largest allowed arithmetic group.
Using our previous work in [@AEGS25], I am working on a correspondence between \( \fco \) and \( F_{\En, 2} \) in order to construct KSBA degenerations.
The cusp diagram for \( F_{\En, 2} \) was first given by [@Ste91], and I have computed the diagram over it: for the lattice group \( R_{\gent} = \bar\rho^{-1}(P) \) there are four 0-cusps of \( D(T_{\Co})/R_{\gent} \), one over each of Sterk's cusps 2, 3, 4 and 5, so that a Coble \( 0 \)-cusp does not sit over a single one of Sterk's cusps, seven 1-cusps in all, none over the four types containing cusp 1 and respectively one, one, two, one and two over his 1-cusp types \( \{2,4,5\} \), \( \{4,5\} \), \( \{3,5\} \), \( \{3,4\} \), \( \{5,5\} \), with thirteen incidence edges and incidence \( 0_k \rightsquigarrow T \) exactly when \( k \in T \) [@thm:cusp-diagram-tco]; these are first arithmetic counts for \( R_{\gent} \), which is not itself the actual degree-two monodromy group. By @thm:gamma-co-is-the-stack-monodromy the universal monodromy groups of the unpolarized and classical degree-two cover stacks (@def:gamma-co-groups(1), @def:gamma-co-groups(5)) are \( \Gamma_{\Co}=\Orth^+(T_{\Co}) \) and \( \Gamma_{\Co,2}=R_{\gent}\intersect\Orth^+(T_{\Co}) \). By @thm:o2-positive-parabolic-families the latter and \( R_{\gent} \) have identical line, plane and flag orbit sets, with the same endpoint incidence, so the preceding diagram also applies to the arithmetic quotient for the actual \( \Gamma_{\Co,2} \). The stable positive group belongs to the separate moduli problem of @cor:coble-invariant-marking-monodromy and is not used for the unmarked stack.
The corresponding unpolarized period quotient is \(D^+_{T_{\Co}}/\Gamma_{\Co}\), where \(\Gamma_{\Co}\) is the monodromy of the integral anti-invariant VHS of the universal K3 family over the cover stack \(\mathcal K^{\mathrm{an}}\) (@def:gamma-co-groups(1)). Its single orbit of primitive isotropic lines and single orbit of primitive isotropic planes are established in @thm:unpolarized-cusps and @thm:plane-transitivity-tco.

Toward this end, I have been working on adapting the techniques of [@Ste91] and [@Sca87] to new lattices.
This has involved a careful study of the discriminant groups \( A_{T_{\Co}} \) and \( A_{T_{\En}} \) of the Coble and Enriques lattices, and finding techniques to reduce classification of orbits of isotropic vectors in \( T_{\Co} \) to finite, computable problems in \( A_{T_{\Co}} \). This has also involved explicit constructions of *Eichler transformations* which prove that vectors satisfying certain numerical properties are in the same \( \Gamma_{\Co} \)-orbit.
Conjecturally, this will suffice to produce a complete cusp diagram for \( D_{\Co}/\Gamma_{\Co} \), which I can then put in correspondence with the cusps of \( F_{\En, 2} \).

Ultimately, this chain of correspondences will allow me to leverage [@AEGS25], [@AT17], and [@AE22] to construct integral affine structures and dlt models of KSBA-stable Coble surfaces in terms of those for K3 and Enriques surfaces.
From these data, in an in-progress paper which will comprise the majority of my dissertation, I am working on constructing the KSBA stable limits of Coble surfaces as special cases of limits of Enriques surfaces satisfying a certain linear relation, yielding a geometrically meaningful, explicit, combinatorial description of the KSBA stable pair compactification \( \overline{F_{\Co}} \) and its boundary \( \del \overline{F_{\Co}} \).

:::
::: {#fig:220-cusps-diagram .figure}
\begin{tikzpicture}
\pic {object=bb-cusps/f220};
\end{tikzpicture}

The boundary cusp diagram of $\fttz$, the moduli space of quartic hyperelliptic K3 surfaces.
:::

::: {#fig:sterk-cusp-diagram .figure}
\begin{tikzpicture}
\pic {object=bb-cusps/fen2};
\end{tikzpicture}

The boundary cusp diagram of $F_{\En, 2}$, the moduli space of degree 2 numerically polarized Enriques surfaces.
:::

## Future Work

### Coble surfaces with \( 1\leq n\leq 10 \) boundary components {#coble-surfaces-with-1leq-nleq-10-boundary-components}

::: {.remark #rmk:researchstatement-4}
For $S$ a Coble surface of *K3 type*, one can write $\abs{-2K_S}=\{C\}$ where $C = C_1 + \cdots + C_n$, with each $C_i$ an irreducible curve on $S$. The $C_i$ are referred to as *boundary components*, and it is known that $1\leq n \leq 10$. The moduli spaces $F_{\Co, n}$ for $n\geq 2$ have not yet appeared in the literature, but are amenable to a similar study as the $n=1$ case. Let $\Sigma$ be a general *Coble set* of points in ${\PP^2}$, so that the blowup $S$ of ${\PP^2}$ along the points of $\Sigma$ is a Coble surface double covered by a K3 surface $X$ branched along $C$. Following a similar construction as that described in @rmk:divisors-for-coble-compactification yields eleven invariant-lattice types $L_{n,\delta}$, primitively embedded in $\Pic(X)$: one for each $1\le n\le10$ except for the two types $(n,\delta)=(8,0),(8,1)$. These are 2-elementary lattices with invariants $(r=10+n, a=12-n,\delta)$, described in [@CDL25, Table 5.1, p. 553] and reproduced in @fig:coble-boundary-components-table.

| $n$ | $\abs{\Sigma}$ | $K_{\mathrm{V}}^{2}$ | $M = (r, a, \delta)$ | 2-elementary lattice $M$ | $N=M^{\perp}$ |
|---:|---:|---:|:---:|:---|:---|
| 1 | 10 | -1 | $(11,11,1)$ | $\left\langle{-2}\right\rangle \oplus \mathrm{II}_{1,9}(2)$ | $\mathrm{I}_{2,9}(2)$ |
| 2 | 11 | -2 | $(12,10,1)$ | $\left\langle{-2}\right\rangle^{\oplus 2} \oplus \mathrm{II}_{1,1} \oplus \mathrm{E}_{8}(2)$ | $\mathrm{I}_{2,8}(2)$ |
| 3 | 12 | -3 | $(13,9,1)$ | $\left\langle{-2}\right\rangle^{\oplus 7} \oplus \mathrm{II}_{1,1} \oplus \mathrm{D}_{4}$ | $\mathrm{I}_{2,7}(2)$ |
| 4 | 13 | -4 | $(14,8,1)$ | $\left\langle{-2}\right\rangle^{\oplus 5} \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{7}$ | $\mathrm{I}_{2,6}(2)$ |
| 5 | 14 | -5 | $(15,7,1)$ | $\left\langle{-2}\right\rangle^{\oplus 5} \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{8}$ | $\mathrm{I}_{2,5}(2)$ |
| 6 | 15 | -6 | $(16,6,1)$ | $\left\langle{-2}\right\rangle^{\oplus 6} \oplus \mathrm{II}_{1,9}$ | $\mathrm{I}_{2,4}(2)$ |
| 7 | 16 | -7 | $(17,5,1)$ | $\left\langle{-2}\right\rangle \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{7}^{\oplus 2}$ | $\mathrm{I}_{2,3}(2)$ |
| 8 | 17 | -8 | $(18,4,0)$ | $\mathrm{II}_{1,1}(2) \oplus \mathrm{D}_{8} \oplus \mathrm{E}_{8}$ | $\mathrm{II}_{1,1}(2)^{\oplus 2}$ |
| 8 | 17 | -8 | $(18,4,1)$ | $\left\langle{-2}\right\rangle \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{7} \oplus \mathrm{E}_{8}$ | $\mathrm{I}_{2,2}(2)$ |
| 9 | 18 | -9 | $(19,3,1)$ | $\left\langle{-2}\right\rangle \oplus \mathrm{II}_{1,1}(2) \oplus \mathrm{E}_{8}^{\oplus 2}$ | $\mathrm{I}_{2,1}(2)$ |
| 10 | 19 | -10 | $(20,2,1)$ | $\left\langle{-2}\right\rangle^{\oplus 2} \oplus \mathrm{II}_{1,17}$ | $\langle 2\rangle^{\oplus 2}$ |

: Eleven irreducible families of K3 surfaces corresponding to Coble surfaces with $1\leq n\leq 10$ boundary components, with two components for $n=8$. {#fig:coble-boundary-components-table}
:::

::: {.remark #rmk:researchstatement-5}
This collection coincides precisely with the \( g=0 \) line of Nikulin's triangular table of 2-elementary lattices [@AE22, Fig. 1], and applying the period-domain construction to these lattices yields eleven componentwise period quotients \(F_{\Co,n,\delta}\), with two types at \(n=8\). The notation \(F_{\Co,n}\) retains both types when \(n=8\). The \( n=1 \) case is the subject of my current work.

I conjecture that the moduli spaces and the boundaries of their compactifications for the cases \( 2\leq n \leq 10 \) can be described using similar techniques, which would be the first explicit study of their boundaries in the literature.
Most immediately, I have computed several of the boundary incidence diagrams of their Baily-Borel compactifications using algorithms described in [@AE22], and the remaining ones are similarly computable.
:::

::: {.remark #rmk:researchstatement-6}
The ramification locus of the K3 cover of \( S \) is described in [@CDL25, Eqn. 5.3.1] -- I conjecture that the corresponding involutions are nonsymplectic and that a component of the ramification locus forms a **recognizable divisor** c.f. [@AE23; @AEH24].
Under this assumption, [@AEH24, Thm. 3.24] can be applied to identify the KSBA compactification with a semitoroidal compactification for a specific choice of semifans.
I conjecture that these semifans are either refinements or coarsenings of the canonical Coxeter fans at the Baily-Borel cusps, and can be described in an explicit way, using an extension of the theory of ADE surfaces developed in [@AT17].

Moreover, from this data one can extract a classification of dlt models for KSBA stable limits of such surfaces, giving a first description of \( \del \overline{F_{\Co, n}} \), as our previous paper [@AEGS25] did for numerically polarized Enriques surfaces.
Finally, the lattice comparison of [@CDL25, Prop. 5.4.6] motivates the componentwise period correspondence with \(E_{10}(2)\)-polarized K3 surfaces. Any resulting map for \(F_{\Co,n,\delta}\) must use its actual integral stabilizer and distinguish the ambient Enriques arithmetic quotient \(F^K_{\En}\) from its smooth Enriques moduli open. Establishing the componentwise family maps, their exact images and the induced group restrictions is @qst:coble-n-moduli-comparison. The intended integral-affine, dlt and stable-model comparison is the restriction programme of @qst:coble-n-semifan-identification using the K3 boundary data of [@AE22].
:::

### Nodal Enriques surfaces

An Enriques surface \( Y \) is called **nodal** if \( Y \) contains a rational \( (-2) \)-curve, and **unnodal** otherwise.
Let \( F_{\En, \Nod} \) be the moduli space of nodal Enriques surfaces.
Such surfaces have received a great deal of attention in recent years, c.f.

- [@CD85] describes the automorphism group of a generic point of \( F_{\En, \Nod} \) using non-transcendental methods, showing it is equal to a normal subgroup of the Weyl group \( W(T_{2,4,6}) \) containing its 2-congruence subgroup.
  They further show that up to \( \mathop{\mathrm{Aut}}(S) \), there is a unique smooth rational curve on such a surface.
  Combined with the work of [@BP83] on unnodal surfaces, this gives a description of the automorphism group at a generic point of \( F_{\En} \).

- [@IK15] studies semiorthogonal decompositions of the derived categories \( D^b(Y) \) of nodal Enriques surfaces, as progress toward answering similar questions for general Enriques surfaces.

- [@MMV24] shows that an arbitrary (not just generic) nodal Enriques surface \( Y \) is a *Reye congruence*: letting \( F_{i}^{\pm} \) be the multiple fibers of the 10 elliptic pencils on \( Y \), the image of the Fano model of \( Y \) defined by \( {\left\lvert {{1\over 3} \sum F_i^+} \right\rvert} \) is contained in a quadric.

- [@DK13] shows that $F_{\En, \Nod}$ is rational.

By [@CDL25, §5.6], the moduli space $F_{\Nod}$ can be constructed using the period domain $F_S$ of lattice-polarized K3 surfaces where
$$
S_{\Nod} = \left\langle{-4}\right\rangle \oplus U \oplus E_8(2)
$$
is the generic Picard lattice of the K3 cover \( X \) of \( Y \) and
$$
T_{\Nod} \definedas S^{\perp} \cong \left\langle{4}\right\rangle \oplus U \oplus E_8(2)
$$
is its transcendental lattice.
It is known that $F_{\En, \Nod}$ forms an irreducible hypersurface in $F_{\En}$, and that a generic Enriques surface is unnodal.
Similar to the case of Coble surfaces, \( F_{\Nod} \) can also be realized as a divisor \( \mch_{-4}/{\Orth}(T_{\En}) \), yielding an 9-dimensional irreducible quasiprojective variety.
By [@CDL25, Def. 5.6.3], there is a primitive embedding of lattices
\[
\begin{aligned} S_{\En} \definedas E_{10}(2) \definedas U(2) \oplus E_8(2) &\to S_{\Nod} \definedas\left\langle{-4}\right\rangle \oplus U \oplus E_8(2) \\ ((e_1, f_1), x) &\mapsto (f_2, 2e_2 + f_2 + h , x)  \end{aligned}
\]
(where \( h \) is a generator of \( \left\langle{-4}\right\rangle \)) which exhibits \( F_{\Nod}\hookrightarrow F_{\En} \) as a divisor in the moduli space of unpolarized Enriques surfaces.

This yields a similar setup to \( \fco \), and I conjecture that the Baily-Borel compactification can be studied using similar techniques.
In particular, I conjecture that orbits under \( {\Orth}(T_{\Nod}) \) of isotropic vectors and planes can be classified, yielding a boundary incidence diagram, and that the above lattice embedding will allow leveraging [@AEGS25] to construct the KSBA compactification.
I similarly conjecture that the work in [@AEGS25] can be used to construct dlt models and integral affine structures that classify KSBA stable limits of nodal Enriques surfaces.
However, new techniques will have to be developed, since \( T_{\Nod} \) is not a 2-elementary lattice.

### Halphen and rational elliptic surfaces

Following [@MZ21], a **rational elliptic surface** is a smooth, projective, rational surface \( Y \) which admits a relatively minimal fibration \( \pi: Y\to {\PP}^1 \) where the generic fiber is a smooth elliptic curve.
Given a rational elliptic surface, the **index** of \( Y \) is the minimal \( m \) such that \( \pi \) corresponds to the anti-pluricanonical linear system \( {\left\lvert {-mK_Y} \right\rvert} \). A **Halphen pencil of index \( m \)** is a pencil of curves of degree \( 3m \) in \( {\PP}^2 \) with 9 basepoints.
A rational surface obtained by minimally resolving the base points of a Halphen pencil of index \( m \) is called a **Halphen surface of index \( m \)**. Equivalently, by [@Gri18, Def. 3.18] they are rational surfaces \( Y \) such that \( {\left\lvert {-mK_Y} \right\rvert} \) is of dimension 1, has no fixed part, and defines a basepoint-free pencil.

By [@CDL25, Rmk. 4.9.4], the set of Halphen pencils in \( {\PP}^2 \) up to Cremona equivalence is in bijection with the set of rational surfaces with genus 1 fibrations.
Indeed, and by [@DZ99, Rmk. 2.4] and [@Gri18, §3.3.3], any relatively minimal rational elliptic surface \( Y \) is a Halphen surface of some index \( m \), realized as the blowup of \( {\PP}^2 \) along the 9 basepoints of a Halphen pencil,

By [@CD12, Rmk. 2.8], Halphen surfaces of index 1 are parameterized by an open subset of the Grassmannian \( {\Gr}*2(10) \) of pencils of plane cubic curves, and their moduli space \( M*{H, 1} \) is an irreducible variety of dimension 8. Moreover, there are moduli spaces \( M_{H, m} \) of Halphen surfaces of index \( m \) for \( m\geq 2 \) which are fibrations over \( M_{H, 1} \) with 1-dimensional fibers, and are conjectured to be irreducible varieties of dimension 9. Equivalently, these are moduli spaces of rational elliptic surfaces of index \( m \).

By [@DK25, Prop. 9.1.4], any terminal Coble surface of K3 type is isomorphic to a blowup of a Halphen surface of index 1 or 2 at either 2 or 1 simple reduced fibers.
In particular, [@DZ99] shows that blowing down any \( (-1) \)-curve on an unnodal Coble surface \( S \) yields a Halphen surface \( Y \) of index 2. Conversely, by [@DM20], any such Coble surface \( S \) is obtained by blowing up the singular point of a non-multiple irreducible fiber of a Halphen surface \( Y \). Due to this close geometric relationship between Coble surfaces and Halphen surfaces of index 1 and 2, I conjecture that there is a relationship between \( \fco \) and the moduli spaces \( M_{H, 1} \) and \( M_{H, 2} \).

Open subsets of these moduli spaces are referenced in the literature, e.g. in [@DLPU20, Rmk. 5.4] and [@Gri18, §3.3.3].
[@Mir81] constructs a projective compactification of \( M_{H, 1} \) via GIT applied to the Weierstrass models of such surfaces.
[@MZ21, Theorem 1.1] constructs a nine-dimensional toric moduli space of smooth marked pairs \( (Y,\theta) \), where \( \theta \) is a chosen rational bisection (@def:halphen-marked-res). Its comparison with the unmarked Halphen problem \( M_{H,2} \) must account for forgetting \( \theta \), as in @qst:halphen-family-period-comparison. [@Zan23] studies the separate GIT problem of index-two plane Halphen pencils, whose comparison with the surface moduli problem also forgets presentation data.

Halphen surfaces of index 2 are special classes of elliptic surfaces without a global section, and are double-covered by K3 surfaces cf. [@Kim18].
[@ABE22] and [@AT17] introduce stable pair compactifications for special classes of elliptic fibrations.
In particular, there is a starting point for this study provided by [@AE22], for which the case \( S = (10, 10, 1) \) corresponds to K3 surfaces \( X \) with nonsymplectic involution \( \iota \) such that \( Y \definedas X/\iota \) is an index 2 Halphen pencil.
More generally, by [@AE22, §4C], the lattices \( S = (10+n, 12-n, \delta) \) for \( 1\leq n\leq 9 \) yield index 2 Halphen K3 surfaces \( X \) with \( I_{2k} \) fiber, and the surfaces \( \overline{Y} \) obtained from contracting the \( (-1) \)-curves in the special fiber are index 2 Halphen pencils with an \( I_k \) fiber.

In particular, these are precisely the lattices that appear in @fig:coble-boundary-components-table.
I conjecture that these lattices can be used to construct period domains of such pencils, yielding moduli spaces \( M_{H, 2, k} \) of Halphen surfaces of index 2 with an \( I_{2k} \) fiber, and that the matching of these lattices arises from a geometric comparison to Coble surfaces.
Consequently, their KSBA compactifications can be studied, much as was done for \( F_{\En, 2} \) and \( \fco \) in our previous and current work, and I conjecture that the boundary strata of \( M_{H, 2, k} \) can be classified in a similar way.
In particular, I conjecture that the normalizations of the stable pair compactifications \( \overline{M_{H, 2, k}}^R \) are isomorphic to semitoroidal compactifications of the corresponding period domains, where \( R \) is a suitably canonical choice of divisor.
In particular, a Halphen surface of index \( m\geq 2 \) has a unique multiple fiber of multiplicity \( m \), and I conjecture that such a fiber can be used to construct a recognizable divisor \( R \).

As a starting point, the Coxeter diagram for \( S \definedas(10, 10, 1) \) is well-known, and the moduli theory for the corresponding K3 surfaces is well-developed.
Further study would include

- Constructing the period domain \( F_{S} \),

- Constructing Baily-Borel compactification \( \overline{F_{S}}^{\operatorname{BB}} \),

- Studying \( {\Orth}(S) \)-orbits of isotropic vectors \( e_i \) in \( S \),

- Using lattice-theoretic techniques to determine the cusp diagram of \( \del \overline{ F_{S}}^{\operatorname{BB}} \),

- Computing \( e_i^\perp/\left\langle{e_i}\right\rangle \) and the Coxeter diagrams at the corresponding 0-cusps,

- Finding an appropriate recognizable divisor \( R \) and constructing the stable pair compactification \( \overline{F_S}^R \), and

- Leveraging [@AE22] to construct dlt models and integral affine structures classifying \( \del\overline{F_S}^R \).

This would open an avenue of research comparing GIT compactifications to KSBA compactifications, and generalizing these techniques to compactifications \( \overline{M_{H, m}}^R \) for \( m > 2 \) to construct new moduli spaces of general rational elliptic surfaces (with no restrictions on the fiber type).
