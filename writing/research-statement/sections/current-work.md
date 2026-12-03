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
which is birational to the moduli space of Coble surfaces with \(n=1\) boundary component. Plane models instead give the nine-dimensional locus of ten-point configurations arising as the nodes of an integral rational plane sextic, modulo \(\PGL_3\); this is a proper sublocus of the twelve-dimensional unrestricted quotient \((\PP^2)^{10}//\PGL_3\). Forgetting the plane model is a separate generically finite map, of degree \(12{,}951{,}552\) for the unlabelled generic plane model by the plane-model stabilizer calculation, and is not a birational presentation of \(\fco\). See the plane-model distinction in [the Coble moduli construction](https://dzackgarza.github.io/research/coble/lattices-and-moduli/moduli-construction/the-moduli-functor.html#prop:coble-plane-models-are-double-point-sextics) and [the degree and stabilizer calculation](https://dzackgarza.github.io/research/coble/lattices-and-moduli/lattices/monodromy-groups.html#thm:gamma-co-sextic-group). The moduli space \( \fco \) is an arithmetic quotient of a Hermitian symmetric domain of Type IV, and thus admits semitoroidal compactifications, including the canonically defined Baily-Borel compactification \( \overline{ F_{\Co} }^{\operatorname{BB}} \).
:::

::: {.remark #rmk:researchstatement-2}
In my current single-author project, I have studied the boundary \( \del \overline{ F_{\Co} }^{\operatorname{BB}} \) of the Baily--Borel compactification of the Coble arithmetic period quotient. The orthogonal inclusion \(T_{\Co}=\delta^\perp\subset T_{\En}\), for \(\delta^2=-2\), induces a morphism to the ambient unpolarized Enriques arithmetic quotient
\[
F^K_{\En}:=\bD(T_{\En})/\Orth(T_{\En}).
\]
Its image is the \((-2)\)-Heegner divisor. The smooth Enriques moduli space is the complement \((\bD(T_{\En})\setminus\mathcal H_{-2})/\Orth(T_{\En})\), so this is not a morphism to that smooth-surface moduli space [@DK13, §3] ([the Heegner divisor description](https://dzackgarza.github.io/research/coble/lattices-and-moduli/moduli-construction/constructions-of-the-moduli-space.html#prop:enriques-nodal-coble-heegner)). The group restriction is \(R_{\Gamma^K_{\En}}=\Orth(T_{\Co})\) by [the restricted stabilizer proposition](https://dzackgarza.github.io/research/coble/lattices-and-moduli/lattices/restricted-stabilizers-and-normalization.html#prop:gamma-co-images)(2); on connected domains use the positive-component subgroups. The induced finite arithmetic morphism extends to
\[
\eta:\overline{F_{\Co}}^{\operatorname{BB}}\longrightarrow\overline{F^K_{\En}}^{\operatorname{BB}}
\]
by [the Coble period embedding](https://dzackgarza.github.io/research/coble/coble-moduli/cusp-correspondence-morphism-chain.html#cons:coble-embedding-extensions) and the minimal-extension argument in [the normalization theorem](https://dzackgarza.github.io/research/coble/stable-limits/polarizing-divisors-for-coble-moduli.html#thm:coble-semitoroidal-normalized-closure). This specifies the arithmetic target without asserting that the Heegner image is embedded or normal before normalization.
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
with the component-preserving groups of [the definitions of the arithmetic and monodromy groups](https://dzackgarza.github.io/research/coble/lattices-and-moduli/lattices/period-domain-embeddings.html#def:gamma-co-groups) and [the morphisms of the degree-two Enriques period space](https://dzackgarza.github.io/research/coble/coble-moduli/cusp-correspondence-morphism-chain.html#prop:fen2-forgetful-maps). By [@AEGS25, Lem. 2.8], the intermediate extension image is exactly the degree-two Enriques group, not the full unpolarized group. Thus this arrow belongs to the degree-two cover of the unpolarized Coble period quotient, rather than being an extension from all of \(F_{\Co}\). Its target is the ambient arithmetic compactification used in [@AEGS25], whose geometric K3 locus has its own period exclusions. Of its four zero-dimensional Coble cusps, the one over Sterk’s cusp $2$ maps to the cusp with boundary lattice $U\oplus E_8^2=(18,0,0)_1$, while those over cusps $3,4,5$ map to the $(18,2,0)_1$ cusp ([the cusp image theorem](https://dzackgarza.github.io/research/coble/coble-moduli/cusp-correspondence-morphism-chain.html#thm:coble-k3-cusp-target-images)). The failure of this assignment to descend to the unpolarized quotient is proved in [the non-descent proposition](https://dzackgarza.github.io/research/coble/coble-moduli/cusp-correspondence-morphism-chain.html#prop:unpolarized-coble-k3-cusp-nondescend), and [the cusp descent proposition](https://dzackgarza.github.io/research/coble/coble-moduli/cusp-correspondence-morphism-chain.html#prop:coble-k3-cusp-descent-group) identifies the largest allowed arithmetic group.
Using our previous work in [@AEGS25], I am working on a correspondence between \( \fco \) and \( F_{\En, 2} \) in order to construct KSBA degenerations.
The cusp diagram for \( F_{\En, 2} \) was first given by [@Ste91], and I have computed the diagram over it: for the lattice group \( R_{\gent} = \bar\rho^{-1}(P) \) there are four 0-cusps of \( D(T_{\Co})/R_{\gent} \), one over each of Sterk's cusps 2, 3, 4 and 5, so that a Coble \( 0 \)-cusp does not sit over a single one of Sterk's cusps, seven 1-cusps in all, none over the four types containing cusp 1 and respectively one, one, two, one and two over his 1-cusp types \( \{2,4,5\} \), \( \{4,5\} \), \( \{3,5\} \), \( \{3,4\} \), \( \{5,5\} \), with thirteen incidence edges and incidence \( 0_k \rightsquigarrow T \) exactly when \( k \in T \) [[the Coble cusp diagram theorem](https://dzackgarza.github.io/research/coble/cusp-correspondence/cusps-over-sterk-cusps.html#thm:cusp-diagram-tco)]; these are first arithmetic counts for \( R_{\gent} \), which is not itself the actual degree-two monodromy group. By [the universal monodromy theorem](https://dzackgarza.github.io/research/coble/lattices-and-moduli/moduli-construction/quotient-stack-presentations-and-monodromy.html#thm:gamma-co-is-the-stack-monodromy) the universal monodromy groups of the unpolarized and classical degree-two cover stacks ([the definitions of the arithmetic and monodromy groups](https://dzackgarza.github.io/research/coble/lattices-and-moduli/lattices/period-domain-embeddings.html#def:gamma-co-groups)(1), [the definitions of the arithmetic and monodromy groups](https://dzackgarza.github.io/research/coble/lattices-and-moduli/lattices/period-domain-embeddings.html#def:gamma-co-groups)(5)) are \( \Gamma_{\Co}=\Orth^+(T_{\Co}) \) and \( \Gamma_{\Co,2}=R_{\gent}\intersect\Orth^+(T_{\Co}) \). By [the integral stabilizer theorem](https://dzackgarza.github.io/research/coble/lattices-and-moduli/integral-line-and-plane-lifting.html#thm:o2-positive-parabolic-families) the latter and \( R_{\gent} \) have identical line, plane and flag orbit sets, with the same endpoint incidence, so the preceding diagram also applies to the arithmetic quotient for the actual \( \Gamma_{\Co,2} \). The stable positive group belongs to the separate moduli problem of [the invariant-marked monodromy corollary](https://dzackgarza.github.io/research/coble/lattices-and-moduli/moduli-construction/quotient-stack-presentations-and-monodromy.html#cor:coble-invariant-marking-monodromy) and is not used for the unmarked stack.
The corresponding unpolarized period quotient is \(D^+_{T_{\Co}}/\Gamma_{\Co}\), where \(\Gamma_{\Co}\) is the monodromy of the integral anti-invariant VHS of the universal K3 family over the cover stack \(\mathcal K^{\mathrm{an}}\) ([the definitions of the arithmetic and monodromy groups](https://dzackgarza.github.io/research/coble/lattices-and-moduli/lattices/period-domain-embeddings.html#def:gamma-co-groups)(1)). Its single orbit of primitive isotropic lines and single orbit of primitive isotropic planes are established in [the unpolarized cusp theorem](https://dzackgarza.github.io/research/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.html#thm:unpolarized-cusps) and [the plane transitivity theorem](https://dzackgarza.github.io/research/lattice-theory/unimodular-splittings-and-isotropic-orbits.html#thm:plane-transitivity-tco).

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
