# Coble surfaces moduli: annotated bibliography {#sec-coble-annotated-bibliography}

## Integral comparisons and source hypotheses {#sec-cited-input-comparison-mechanisms}

The integral extension and orbit-transport results are proved in @sec-lattice-comparison-hypotheses.

### Integral glue, orbit transport, and exhaustive constructions

Suppose $P\subset L\subset P^\#$ is an @{term:def:even-lattice/even} @{term:def:overlattice}. Its datum is the embedded @{term:def:discriminant/isotropic-subgroup} $H=L/P\subset A_P$, and $q_L=H^\perp/H$ [@Nik80, Proposition 1.4.1]. An isometry of $P$ extends to $L$ if and only if its discriminant action @{term:def:group-orbit/preserves} $H$: this follows because $L$ is exactly the @{term:def:codomain-of-a-map/inverse-image} of $H$ in $P^\#$. Likewise, the quotient by a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} is computed from the @{term:def:saturation/saturated} integral @{term:def:orthogonal-complement/orthogonal} @{term:def:kernel-cokernel}; a rational @{term:def:kernel-cokernel} @{term:def:based-module} without its @{term:def:saturation} need not give the quotient @{term:def:lattice/lattice}.

An integral module @{term:def:isomorphism-of-objects/isomorphism} $\phi:L\to L'$ with $b'(\phi x,\phi y)=c\,b(x,y)$ for a fixed $c\ne0$ transports @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, planes, incidence and @{term:def:group-orbit/stabilizers}. The acting subgroup transports to exactly $\phi\Gamma\phi^{-1}$; a separately defined @{term:def:discriminant-rep/discriminant-kernel} requires a further proof. This is @lem:orbit-transport-under-integral-identification. If the positive @{term:def:hsd-period-domain/period} component is fixed, that condition is part of the @{term:def:group/group} throughout. An @{term:def:group-orbit/orbit} computation is exhaustive only after a theorem identifies the integral @{term:def:group-orbit/orbits} with the finite calculation being performed.

| Cited input | Integral [comparison]{.other-sense} |
|:---|:---|
| Dawes' Example 2.2 and the @{term:def:group-orbit/orbit} method | @prop:dawes-example-22 proves the stated [equivalence]{.other-sense} in the specified $U\oplus A_3$ and @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} with the actual signs and integral data. @prop:dawes-orbit-decision distinguishes the definite-complement algorithm from the @{term:def:definiteness/indefinite} algorithm with its discriminant-surjectivity hypothesis; @cor:dawes-orbit-decision-two-elementary verifies that hypothesis for the Coble application. @prop:dawes-building-descent proves the subsequent finite-index building descent. |
| Scattone versus AET | @prop:eighteen-two-zero-vinberg-diagram proves the full $22$-root chamber for $(18,2,0)$. Its @{term:def:lattice/lattice}, the degree-two $(19,1,1)$ @{term:def:lattice/lattice} and the quartic @{term:def:lattice/lattice} $L_4=\langle-4\rangle\oplus U\oplus E_8^2$ have different integral forms. Scattone §6.3 distinguishes the square-$-2$ @{term:def:group/group} from all integral @{term:def:reflection-in-a-vector/reflections} and asserts a finite-volume six-root completion for the latter, while [@AEGS25, Remark 3.15, p. 598] calls $L_4$ nonreflective without naming the @{term:def:group/group} in that sentence. @lem:quartic-stable-reflections proves the @{term:conv:stable-subgroup/stable} and full @{term:def:reflection-in-a-vector/reflection} subgroups differ. @qst:scattone-quartic-reflection-comparison retains the actual cusp-group/projective-action [comparison]{.other-sense} and the integral root realization and completeness test. |
| Enriques cusp classification | The @{term:def:metric-dual/discriminant-group} is $A_{T_\En}\cong(\ZZ/2)^{10}$. By [the classification of its 0-cusps](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/1-part-combinatorial/3-chapter-enriques-k3/450-scattone.md#prop:fen-two-zero-cusps), the full Enriques quotient has two zero-dimensional cusps, [represented]{.other-sense} by divisibility-one and divisibility-two @{term:def:saturation/primitive-vectors}, with quotients $U(2)\oplus E_8(2)$ and $U\oplus E_8(2)$ respectively. |
| The two @{term:def:nodal-enriques-surface/nodal} Enriques embeddings | @prop:nodal-embedding-forms gives $j_2=\tau j_1\sigma$, where $\sigma$ swaps the @{term:def:based-module} of $U(2)$ and $\tau$ swaps the @{term:def:based-module} of $U$; the displayed integral minor also proves primitivity. This proves [equivalence]{.other-sense} of the two embeddings. @prop:nodal-two-elementary-arithmetic-model separately transports the full integral @{term:def:lattice-isometries} through the scaled @{term:def:metric-dual/dual}. The discriminant of $T_\Nod$ retains a $\ZZ/4$ factor. |
| The nine $D_{17}$-genus @{term:def:lattice/lattices} | [The explicit gluing theorem](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/1-part-combinatorial/3-chapter-enriques-k3/450-scattone.md#thm:d17-genus-explicit-gluings) constructs every row, including the extra rank-one factors when the root part has @{term:def:rank-of-free-module/rank} $16$. For each embedded @{term:def:isotropic-subspace/isotropic} glue it computes the actual @{term:def:index}, the @{term:def:discquad} and the [complete]{.other-sense} root part. The exhaustion is the nine-class genus classification of [@LO21, Appendix A, Theorem A.6(9) and Remark A.8]; the cusp interpretation uses the primitive-embedding results in that appendix. |

### Exactness, degree conventions, and categories of forms

* **Connecting maps.** For a @{term:def:exact-complex/short-exact-sequence} of @{term:def:chain-complexes/chain-complexes} in an @{term:def:abelian-category}, @thm:homology-les constructs the natural long @{term:def:exact-pair/exact} @{term:def:homology/homology} sequence [@Wei94, Theorem 1.3.1]. In the module case a cycle in the quotient is lifted, its differential is lifted through the subcomplex, and the resulting @{term:def:homology/homology} class is independent of both choices: changing the first lift adds a differential from the subcomplex, and changing the representative adds a boundary. The proof uses the right-exact quotient row and left-exact cycle row.

* A form of @{term:def:graded-object/degree} $n$. With $C[p]_i=C_{i+p}$ and differential $(-1)^p d$, a value module in homological @{term:def:graded-object/degree} $n$ is $W\langle n\rangle=W[-n]$, not $W[n]$ (@def:translation and @def:value-complex). A form is a @{term:def:chain-complexes/chain-map} $\beta:C\otimes C\to W\langle n\rangle$ (@def:complex-form). Its only nonzero components have $p+q=n$, and the chain-map equation is
  $$
  \beta_{p-1,q}(dx,y)+(-1)^p\beta_{p,q-1}(x,dy)=0
  \qquad(p+q=n+1).
  $$
  Consequently boundaries pair trivially with cycles, so the form descends to $H_p(C)\otimes H_q(C)\to W$; @prop:form-on-homology proves this and the vanishing of a null-homotopic form.

* **Cotriple resolutions.** An @{term:def:adjunction} $F\dashv U$ produces an augmented simplicial object from $G=FU$, but does not by itself give an [exact]{.other-sense} or @{term:def:resolution/projective-resolution} (@def:comonad-resolution). The augmentation is @{term:def:path-connectedness/contractible} after $U$ under the stated cotriple construction [@Wei94, Proposition 8.6.10], and the applicable relative projectivity and exactness hypotheses must be checked [@Wei94, Proposition 8.6.8]. For $F=(\ZZ/2)\otimes-$ and $U=\operatorname{Hom}(\ZZ/2,-)$ on abelian @{term:def:group/groups}, $G(\ZZ)=0$, so the augmentation to $\ZZ$ is not [exact]{.other-sense}. The @{term:def:comonad-resolution/relative-bar-resolution} is [split]{.other-sense} over the [base]{.other-sense} ring; its terms need not be @{term:def:projective-morphism-of-schemes/projective} over the @{term:def:codomain-of-a-map/target} ring [@Wei94, §8.6.12]. The free-on-sets example has the additional freeness required for an [ordinary]{.other-sense} @{term:def:resolution/free-resolution} (see [@Wei94, §8.6.14]).

* @{term:def:stabilization/initial-stabilization}. If $\mcc$ has finite limits and $\mca$ is pointed with finite @{term:def:limit/colimits}, [evaluation]{.other-sense} induces the stated @{term:def:equivalence-of-objects} between excisive functors $\mca\to\operatorname{Stab}(\mcc)$ and $\mca\to\mcc$ (@thm:stabilization-universal; [@Lur09, Proposition 10.12]). Spectra are formed from pointed spaces; the [equivalence]{.other-sense} with the @{term:def:stabilization} of spaces is supplied by the pointed-object construction [@Lur09, Definition 9.1 and Corollary 15.6].

* **Variable-value forms.** For $(f,u):(M,W,b)\to(N,V,c)$, @prop:bilmod-cokernels proves the @{term:def:kernel-cokernel/cokernel} is
  $$
  \qty{N/fM,\;V/J,\;\bar c},\qquad
  J=\operatorname{im}u+
  \langle c(fM,N),c(N,fM)\rangle.
  $$
  Every @{term:def:cells/morphism} annihilating $(f,u)$ kills both mixed-pairing submodules, so it factors uniquely through this quotient; conversely the displayed quotient annihilates the @{term:def:cells/morphism} and its form is well defined. The category is not additive or abelian. The embedding, discriminant, [twist]{.other-sense} and orthogonal-complement arguments therefore use their actual universal properties. In particular a [twist]{.other-sense} retains the whole @{term:def:kernel-cokernel} of multiplication on the value module, rather than replacing it by the @{term:def:codomain-of-a-map/image} of the displayed pairings.

The affine realization and stable-pair [comparisons]{.other-sense} are @qst:ias-model-correspondence and @qst:coble-stable-pair. The general root-transfer and geometric-lifting problems are @prob:C2 and @prob:C4.

## AD18

Daniel Allcock, Igor Dolgachev. “The Tetrahedron and automorphisms of Enriques and @{term:def:coble-surface/coble-surfaces} of Hessian Type” (2018). [@AD18] [Open in Zotero](zotero://select/library/items/9H4ZV2VK).

- [Lem. 2.2, PDF p. 6](<file:///home/dzack/Zotero/storage/ZB73RI2S/%5BAllcock%202018%5D%20The%20tetrahedron%20and%20automorphisms%20of%20Enriques%20and%20Coble%20surfaces%20of%20Hessian%20type.pdf#page=6>) — For the desingularized Hessian, distinguishes the Enriques quotient when there are no new nodes from the Coble quotient when new nodes occur. In the latter case the branch curve is the unique effective divisor in $\lvert-2K_S\rvert$.
- For Sylvester parameters $(1,1,1,1,t)$, generates the @{term:def:endomorphism-monoid/automorphism-group} by the ten @{term:def:endomorphism-monoid/involutions} $g_{ab}$. For $t\ne1$, identifies it as $(C_2*C_2*C_2*C_2)\rtimes S_4$. Thms. 4.2 and 4.4.

## AE22

Valery Alexeev, Philip Engel. “Compactifications of moduli spaces of @{term:def:k3-surface/k3-surfaces} with a nonsymplectic @{term:def:endomorphism-monoid/involution}” (2022). [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).

- Def. 3.5, p. 10 (arXiv:2208.10383v2) — Defines the @{term:def:reflection-in-a-vector/reflection} @{term:def:semitoroidal-compactification/semifan} by taking the chamber, all its faces, and their $W$-translates. It is a fan precisely when $W$ has finite @{term:def:covolume}.
- §4C, pp. 16--17 (arXiv:2208.10383v2) — For $S$ on the $g=0$ line, identifies the ramification divisor of the double cover $\pi:X\to Y$ with the union of the $n$ curves $E_{2i}$.
- [§4F, PDF p. 19](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=19>) — Relates the @{term:def:period-map/periods} for adjacent @{term:def:invariant_coinvariant_lattices/invariant-lattices} by the Heegner divisors obtained when the Picard @{term:def:lattice/lattice} acquires an additional class.
- [Def. 5.1, PDF p. 21](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=21>) — $v^*$ @{term:def:two-elementary-isotropic-types/characteristic} iff $q(x)=(x,v^*)\bmod\mathbf Z$.
- [Prop. 5.5, PDF p. 22](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=22>) — [Splits]{.other-sense} an @{term:def:even-lattice/even} @{term:def:definiteness/indefinite} 2-elementary @{term:def:lattice/lattice} at a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $e$ as $H\oplus(e^\perp/e)$, with the rank-two summand $H$ determined by the @{term:def:isotropic-subspace/isotropic} type.
- [Def. 5.3, PDF p. 22](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=22>) — Distinguishes @{term:def:two-elementary-isotropic-types/odd}, @{term:def:two-elementary-isotropic-types/even-ordinary}, and @{term:def:two-elementary-isotropic-types/even-characteristic} @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} using @{term:def:lattice-divisibility/divisibility} and the @{term:def:two-elementary-isotropic-types/characteristic} element of the discriminant form.
- [Lem. 5.9 and Theorem 5.10, PDF p. 23](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=23>) — Computes the invariants of $J^\perp/J$ for an @{term:def:isotropic-subspace/isotropic} plane $J$ by a @{term:def:mirror-move} followed by a second @{term:def:lattice/lattice} move.
- [Def. 5.6 and Theorem 5.8, PDF p. 23](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=23>) — Encodes the passage from $S$ to $e^\perp/e$ by a @{term:def:mirror-move} and proves uniqueness of the zero-cusp of each allowed type in the full @{term:def:lattice-isometries/orthogonal} quotient.
- [Thm. 5.11, PDF p. 25](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=25>) — Lists the negative-definite 2-elementary @{term:def:lattice/lattices} that can occur as $J^\perp/J$ at one-cusps; see Table 2 with Thm. 5.11.
- [Prop. 5.13, PDF p. 25](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=25>) — Identifies the one-cusp modular curve as $\mathbb H/\mathrm{SL}_2(\mathbf Z)$ or $\mathbb H/\Gamma_0(2)$ according as it meets one or two zero-cusps.
- [Thm. 5.16, PDF p. 27](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=27>) — Index-one or index-two sublattices of the integral-affine @{term:def:lattice/lattice} classify mirror-move [sources]{.other-sense}.
- [§8, PDF p. 41](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=41>) — Constructs Type III Kulikov surfaces with @{term:def:endomorphism-monoid/involution} realizing the prescribed monodromy ray at a zero-cusp.
- [§9, opening paragraph, PDF p. 53](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=53>) — The system $\lvert m C_g\rvert$ contracts curves @{term:def:orthogonal-complement/orthogonal} to the positive-genus component. Its @{term:def:codomain-of-a-map/image} is an @{term:def:ample-line-bundle} Cartier divisor on the contracted @{term:def:k3-surface/k3-surface} and gives a @{term:def:ksba-compactification/stable-pair} for $0<\epsilon\ll1$.
- Thm. 9.10, p. 56 (arXiv:2208.10383v2) — In the 50 cases with $g\geq 2$ the normalization of $\overline{F_S}$ is semitoroidal, its ramification @{term:def:semitoroidal-compactification/semifan} a @{term:def:refinement-coarsening-of-fan/coarsening} of the Coxeter fan of $W_2$, which coarsens that of $W_r$.
- At a zero-cusp $e$, constructs an adapted @{term:def:kulikov-model} for a given monodromy invariant in $e^\perp/e$. Prop. 8.1 distinguishes the adapted-model assertion from the @{term:def:ksba-compactification/stable} stratum function for $g\ge2,\ S\ne(10,8,0)$.

## AE23

Valery Alexeev, Philip Engel. “Compact moduli of @{term:def:k3-surface/k3-surfaces}” (2023). [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).

- [Def. 4.14, PDF p. 12](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=12>) — Enlarges the @{term:def:hsd-period-domain/period-domain} along $\lambda$ using the toric ray $\mathbf R_{\ge0}\lambda$ in Type III and the disk bundle extending the punctured disk bundle in Type II.
- [Prop. 8.1, PDF p. 25](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=25>) — For @{term:def:recognizable-divisor/recognizable} $R$, proves its closure is a @{term:def:flat-morphism/flat} family of curves over an $M$-quasipolarized $\lambda$-family; gives the converse flat-extension criterion.
- [Def. 8.3, PDF p. 26](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=26>) — $\lambda$-recognizable means @{term:def:flat-morphism/flat} extension over every $\lambda$-family.
- [Prop. 8.5, PDF p. 26](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=26>) — Proves that weak $\lambda$-recognizability implies $\lambda$-recognizability by passing between $\lambda$-families through GM modifications.
- [Prop. 8.9, PDF p. 27](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=27>) — Tests recognizability in a family of smoothings with constant Kulikov central @{term:def:base-scheme/fiber} by comparing the limiting curves inside that fixed surface.
- [Thm. 8.11, PDF p. 28](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=28>) — Characterizes recognizability by constancy of the limiting curve, up to $\operatorname{Aut}^0(X_0)$, under deformations of a @{term:def:coble-divisor-model} with fixed central surface.
- [Def. 8.12, PDF p. 28](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=28>) — slc type = resolved component types + singular-strata incidence.
- [Cor. 8.13, PDF p. 29](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=29>) — For @{term:def:recognizable-divisor/recognizable} $R$, proves that the slc combinatorial type of the @{term:def:ksba-compactification/stable} limit depends only on the positive ray $[\lambda]$.
- [Thm. 9.1, PDF p. 29](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=29>) — For @{term:def:recognizable-divisor/recognizable} $R$, identifies the normalization of the KSBA closure with the @{term:def:semitoroidal-compactification} for a unique @{term:def:semitoroidal-compactification/semifan}.
- [Thm. 9.3, PDF p. 30](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=30>) — Recovers the @{term:def:maximal-cone-of-fan/maximal-cones} from regions whose integral interior points have constant slc combinatorial type.
- [Prop. 9.4, PDF p. 30](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=30>) — If $M\subset M'$, a @{term:def:recognizable-divisor} restricts to a @{term:def:recognizable-divisor} on the $M'$-quasipolarized locus. Its @{term:def:semitoroidal-compactification/semifan} is the intersection of the original @{term:def:semitoroidal-compactification/semifan} with the smaller cusp spaces.
- [Def. 9.5 and Theorem 9.8, PDF p. 31](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=31>) — Defines the @{term:def:period-map/period} of an oriented, @{term:def:anticanonical-pair/labeled-anticanonical-pair} by restricting classes @{term:def:orthogonal-complement/orthogonal} to its boundary to $\operatorname{Pic}^0(D)$. Thm. 9.8 restates Friedman’s Torelli theorem [@Fri15, Thm. 8.7].
- At a cusp with $p^*(\delta)=1$, identifies the restriction of the rational-curve @{term:def:semitoroidal-compactification/semifan} to a unigonal hyperplane as a fan and proves that the hyperplane is a union of its @{term:def:closed-cone/cones}. Thm. 10.16.

## AE25

Valery Alexeev, Philip Engel. “On Lattice-Polarized @{term:def:k3-surface/k3-surfaces-2}” (2025). [@AE25] [Open in Zotero](zotero://select/library/items/WKIE5K7X).

- [§4, PDF p. 5](<file:///home/dzack/Zotero/storage/JKI4QZJB/%5BAlexeev%202025%5D%20On%20lattice-polarized%20K3%20surfaces.pdf#page=5>) — Fixes a very irrational positive vector $h\in\Lambda_{\mathbf R}$ and requires $j(h)$ to be big and @{term:def:nef-cone/nef} for the @{term:def:primitive-embedding} $j\colon\Lambda\hookrightarrow\operatorname{NS}(X)$. Def. 4.2 and Thm. 4.7 give an étale @{term:def:period-map/period-map} whose @{term:def:base-scheme/fiber} at $x$ is a torsor under $W_x(\Lambda^\perp)$.
- [§5, PDF p. 11](<file:///home/dzack/Zotero/storage/JKI4QZJB/%5BAlexeev%202025%5D%20On%20lattice-polarized%20K3%20surfaces.pdf#page=11>) — ADE model = @{term:def:ample-line-bundle} model of quasipolarized K3.
- Constructs the fine analytic moduli space of marked @{term:def:k3-surface/k3-surfaces} as a non-Hausdorff complex manifold of dimension twenty with étale @{term:def:period-map/period-map}. Thm. 3.11.

## AEGS25

Valery Alexeev, Philip Engel, D. Zack Garza, Luca Schaffler. “Compact moduli of @{term:def:enriques-surface/enriques-surfaces} of @{term:def:numerical-polarization/degree} 2” (2025). [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).

- [Def. 2.3, PDF p. 6](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=6>) — Writes the del Pezzo and Enriques actions explicitly on the summands of the K3 @{term:def:lattice/lattice} and defines the Nikulin action as their product.
- [Lem. 2.4, PDF p. 6](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=6>) — Proves uniqueness up to $O(L)$ of the @{term:def:primitive-embedding} chain from the Enriques @{term:not:k3-automorphism-data/transcendental-lattice} through the del Pezzo @{term:not:k3-automorphism-data/transcendental-lattice} into the K3 @{term:def:lattice/lattice} $L$.
- [Defs. 2.6–2.7, PDF p. 7](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=7>) — $\Gamma_{\mathrm{En},2}=\Gamma_{\mathrm{En}}\cap\Gamma_{\mathrm{dP}}$.
- [Lem. 3.2 and Figure 4, PDF p. 10](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=10>) — Extends the two maps out of $F_{\mathrm{En},2}$ over the Baily–Borel boundary. Fig. 4 gives the @{term:def:codomain-of-a-map/image} of every zero- and one-cusp in both @{term:def:codomain-of-a-map/target} spaces.
- [Def. 3.3 and Lemma 3.4, PDF p. 12](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=12>) — Folds a root fixed by $I$ to itself and a nonfixed root to $\alpha+I\alpha$; tests when the folded vector defines a root in the @{term:def:invariant_coinvariant_lattices/invariant-lattice}.
- [Def. 3.7 and Lemma 3.8, PDF p. 13](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=13>) — Retains folded vectors that are roots of the @{term:def:invariant_coinvariant_lattices/invariant-lattice}. A maximal-dimensional chamber intersection with the invariant subspace is a fundamental chamber of the Enriques cusp @{term:def:reflection/reflection-group}.
- [Lemmas 3.9–3.10, PDF p. 14](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=14>) — Lists the diagram @{term:def:endomorphism-monoid/involutions} used at the five Enriques zero-cusps, including the vertical @{term:def:reflection-in-a-vector/reflection} $\alpha_k\mapsto\alpha_{20-k}$ at $(18,0,0)_1$.
- [Cor. 3.12, PDF p. 15](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=15>) — Proves the five folded diagrams exhaust the @{term:def:reflection-in-a-vector/reflection} diagrams for @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines modulo the degree-two Enriques @{term:def:group/group}.
- [Lem. 3.13, PDF p. 16](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=16>) — One-cusps from invariant @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams}.
- [Def. 4.1, PDF p. 19](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=19>) — Sets $\ell_i=\lambda\cdot\alpha_i$ for the roots in Fig. 5 at the two zero-cusps of $F_{(2,2,0)}$.
- [Prop. 4.5, PDF p. 21](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=21>) — Characterizes the Enriques divisor-model @{term:def:dual-complex/dual-complexes} by the additional @{term:def:folding-bc} symmetry on the polarized integral-affine @{term:def:singular-integral-affine-surface/sphere} $B(\ell)$, including the marked-node conditions at cusps 3 and 5.
- [Thm. 4.4, PDF p. 21](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=21>) — Realizes the triangulated polarized @{term:def:singular-integral-affine-surface/sphere} $(B(\ell),R_{\rm IA})$ as the @{term:def:dual-complex} of a @{term:def:coble-divisor-model} of the pair.
- [Thm. 4.6, PDF p. 23](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=23>) — For $\lambda\in C^J$, extends the @{term:def:enriques-surface/enriques-involution} to the general @{term:def:coble-divisor-model} with invariant $\lambda$, preserving the divisor $R$.
- [Def. 4.7; Prop. 4.8, PDF p. 23](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=23>) — Enriques quotient has slc @{term:def:base-scheme/fibers} and $K_Z+\varepsilon R_Z$ big and @{term:def:nef-cone/nef}.
- [Cor. 4.9, PDF p. 25](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=25>) — @{term:def:ksba-compactification/initial-stable} limit = $\operatorname{Proj}_C\bigoplus_n H^0(Z,nR_Z)$.
- [Lem. 5.2, PDF p. 30](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=30>) — Counts nine Type II and fifty-six Type III boundary divisors by enumerating [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} and @{term:def:elliptic-subdiagram/elliptic-subdiagrams}.
- [Lemmas 5.6–5.7, PDF p. 31](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=31>) — Proves toroidality over zero-cusps 2 and 4, their adjacent one-cusps, and one-cusp 35; determines where the local @{term:def:closed-cone/cones} have infinitely many generators.
- [Lem. 5.8, PDF p. 31](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=31>) — Discards subgraphs having a component entirely of irrelevant vertices and counts six Type II and twenty-one Type III boundary divisors.
- [Def. 5.4 and Lemma 5.5, PDF p. 31](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=31>) — Marks @{term:def:folded-root/folded-roots} descending from @{term:def:generalized-coxeter-semifan/irrelevant-roots} in Fig. 5 and uses the subgroup they generate to form the generalized Coxeter @{term:def:closed-cone/cones}.
- [Thm. 5.9, PDF p. 31](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=31>) — Identifies the normalization of the stable-pair closure of $F_{\mathrm{En},2}$ with the compactification defined by the five folded @{term:def:semitoroidal-compactification/semifans}.
- [§6, PDF p. 32](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=32>) — Constructs the type $B$ and $C$ component surfaces as @{term:def:endomorphism-monoid/involution} quotients of @{term:def:ade-surfaces/ade-surfaces}, corresponding to @{term:def:folding-bc/foldings} of their Dynkin diagrams. See §6, opening and §6.2.
- [§7.1, PDF p. 39](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=39>) — Describes the Type III K3 models at the two zero-cusps of $F_{(2,2,0)}$ before taking Enriques quotients.
- For a generic degeneration with prescribed Picard–Lefschetz invariant $\lambda$, constructs the @{term:def:dlt-model/half-divisor-model}; Rem. 4.11 explains the obstruction to extending the @{term:def:endomorphism-monoid/involution} on a general model when a component acquires a $(-2)$-curve.

## AEH24

Valery Alexeev, Philip Engel, Changho Han. “Compact moduli of @{term:def:k3-surface/k3-surfaces} with a nonsymplectic automorphism” (2024). [@AEH24] [Open in Zotero](zotero://select/library/items/JMUYJJ7Q).

**Version note.** The numbered PDF locators below follow [arXiv:2110.13834v1](https://arxiv.org/pdf/2110.13834v1) (26 October 2021). The fixed-$j$ proof uses the [author manuscript dated 13 September 2022](https://hanchangho.github.io/Papers/nonsympK3.pdf): v1 Theorem 3.24, p. 12, corresponds to Theorem 3.26, p. 15; v1 Theorem 3.23, p. 11, corresponds to Theorem 3.24, p. 13. Definition 3.7, p. 9, in the author manuscript defines the normalized stable-pair compactification.

- [Def. 3.1, PDF p. 6](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=6>) — @{term:def:ksba-compactification/initial-stable} K3 pair requires $\omega_S\cong\mathcal O_S$, @{term:def:ample-line-bundle} $D$, and no log centers in $D$.
- [Definitions 3.17–3.18, PDF p. 9](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=9>) — For @{term:def:endomorphism-monoid/involutions}, tests compatibility at an @{term:def:isotropic-subspace/isotropic} plane $J'$ by checking that the sublattice cut out in $(J')^\perp/J'$ is independent of the @{term:def:isotropic-subspace/isotropic} line $J\subset J'$ used to compute it.
- [Def. 3.22 and Theorem 3.23, PDF p. 11](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=11>) — If $R$ is @{term:def:recognizable-divisor/recognizable}, identifies the stable-pair compactification of $F_\rho$ with the @{term:def:semitoroidal-compactification} for a unique @{term:def:semitoroidal-compactification/semifan} $\mathfrak F_R$.
- [Thm. 3.24, PDF p. 12](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=12>) — Takes the fixed curve $C_1$ of genus at least two as $R$ and proves it is @{term:def:recognizable-divisor/recognizable} on $F_\rho$.
- [Prop. 3.25, PDF p. 13](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=13>) — Extends the automorphism to the slc K3 model, identifies its fixed divisor, and determines its character on $H^0(\omega)$.
- [§4, PDF p. 13](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=13>) — Thm. 4.2 constructs the quotient $Y=X/\mu_n$ with branch divisor $B$ satisfying $nK_Y+(n-1)B\sim0$. The index-one cover recovers the @{term:def:ksba-compactification/stable-pair} $(X,\epsilon R)$.
- [Cor. 4.3, PDF p. 14](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=14>) — Identifies the coarse stable-pair space for $F_\rho$ with the normalization of the KSBA component of quotient pairs $(Y,\frac{n-1+\epsilon}{n}B)$. The K3 stack is a $\mu_n$-gerbe over the quotient stack.
- For the fixed curve $C_1$ of genus at least two, proves recognizability on $F_\rho$ by controlling the fixed locus on @{term:def:kulikov-model/kulikov-models}. Thm. 3.24 and its proof.

## AET23

Valery Alexeev, Philip Engel, Alan Thompson. “@{term:def:ksba-compactification/stable-pair-2} compactification of moduli of @{term:def:k3-surface/k3-surfaces} of @{term:def:numerical-polarization/initial-degree} 2” (2023). [@AET23] [Open in Zotero](zotero://select/library/items/WF4TTBF2).

- [Introduction, PDF p. 5](<file:///home/dzack/Zotero/storage/CU5QMF4K/%5BAlexeev%202023%5D%20Stable%20pair%20compactification%20of%20moduli%20of%20K3%20surfaces%20of%20degree%202.pdf#page=5>) — The Coxeter decomposition records the combinatorial type of the polarized integral-affine @{term:def:singular-integral-affine-surface/sphere}; integral parameters satisfying the parity condition admit the triangulation used for the @{term:def:kulikov-model}.
- [Proof of Thm. 3.17, PDF p. 21](<file:///home/dzack/Zotero/storage/CU5QMF4K/%5BAlexeev%202023%5D%20Stable%20pair%20compactification%20of%20moduli%20of%20K3%20surfaces%20of%20degree%202.pdf#page=21>) — Recovers the Baily–Borel type from the @{term:def:ksba-compactification/stable} central @{term:def:base-scheme/fiber}. In Type II the [elliptic]{.other-sense} double curve or the exceptional curve resolving an [elliptic]{.other-sense} singularity supplies the $j$-invariant.
- [§6, PDF p. 30](<file:///home/dzack/Zotero/storage/CU5QMF4K/%5BAlexeev%202023%5D%20Stable%20pair%20compactification%20of%20moduli%20of%20K3%20surfaces%20of%20degree%202.pdf#page=30>) — The Coxeter fan parametrizes polarized integral-affine @{term:def:singular-integral-affine-surface/spheres} with fixed combinatorial type.
- [Proof immediately preceding §7, PDF p. 46](<file:///home/dzack/Zotero/storage/CU5QMF4K/%5BAlexeev%202023%5D%20Stable%20pair%20compactification%20of%20moduli%20of%20K3%20surfaces%20of%20degree%202.pdf#page=46>) — Uses negative definiteness of the equatorial $(-2)$-curves to show that their correction coefficients in the limiting ramification divisor vanish.
- Describes the @{term:def:irreducible-closed-subset/irreducible} pieces of the @{term:def:ksba-compactification/stable} degree-two K3 pairs from the [elliptic]{.other-sense} or @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams}. Def. 7.3 and Thm. 7.5.

## Ale22

Valery Alexeev. “@{term:def:reflective-lattice/initial-reflective} @{term:def:definiteness/hyperbolic} 2-Elementary @{term:def:lattice/initial-lattices}, @{term:def:k3-surface/k3-surfaces} and Hyperkahler varieties” (2022). [@Ale22] [Open in Zotero](zotero://select/library/items/A93AVF5X).

- [§2, PDF p. 6](<file:///home/dzack/Zotero/storage/7F7RU87H/%5BAlexeev%202022%5D%20Reflective%20hyperbolic%202-elementary%20lattices,%20K3%20surfaces%20and%20hyperkahler%20varieties.pdf#page=6>) — For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $e$ in a @{term:def:hyperbolic-model/hyperbolic} $2$-elementary @{term:def:lattice/lattice}, distinguishes the @{term:def:two-elementary-isotropic-types/odd}, @{term:def:two-elementary-isotropic-types/even-ordinary} and @{term:def:two-elementary-isotropic-types/even-characteristic} splittings and gives the invariants of $e^\perp/\mathbf Ze$ in each case.
- Proves nonreflectivity for $(17,5,1),(18,4,1),(19,3,1)$. For $n=3,4,5,6$, constructs the @{term:def:coxeter-diagram} for $(10+n,12-n,1)$ from the [complete]{.other-sense} graph on $n$ vertices. Thms. 1.1 and 1.4.

## AMRT10

Avner Ash, David Mumford, Michael Rapoport, Yung-Sheng Tai. “Smooth compactifications of locally @{term:def:hsd-symmetric-space/symmetric} varieties” (2010). [@AMRT10] [Open in Zotero](zotero://select/library/items/HLAKVB4J).

- [PDF p. 109](<file:///home/dzack/Zotero/storage/4EKT3T4B/local-write-api-1781947941203-zotero_attach_AB3STGX5.pdf#page=109>) — For the @{term:def:hsd-tube-type} $N_{\mathbf R}+iC$ in the rank-one case of Ch. III, §1, contracts the compact toric boundary $E$ to a cusp point in the quotient. Prop. 1.5 and Thm. 1.7.
- Works out the @{term:def:split-torus/torus} embedding at a modular cusp for the universal [elliptic]{.other-sense} curve and describes the family representing the compactified moduli functor. Ch. I, §4, Thm. 4.3.

## AN06

Valery Alexeev, Viačeslav Valentinovič Nikulin. “Del Pezzo and @{term:def:k3-surface/k3-surfaces}” (2006). [@AN06] [Open in Zotero](zotero://select/library/items/RYAAK5WJ).

- [§2.3, PDF p. 43](<file:///home/dzack/Zotero/storage/NSGWX3VG/Del%20Pezzo%20and%20K3%20Surfaces%20-%20Valery%20Alexeev.pdf#page=43>) — $H^2(X,\mathbf Z)^\theta\subset\operatorname{Pic}(X)$.
- [§2.6, PDF p. 57](<file:///home/dzack/Zotero/storage/NSGWX3VG/Del%20Pezzo%20and%20K3%20Surfaces%20-%20Valery%20Alexeev.pdf#page=57>) — Uses chamber deformation to determine the fixed-curve classes $P(X)_{+I}$. For fixed $(r,a,\delta)$, these classes persist as the root invariant varies.
- [§2.8, PDF p. 62](<file:///home/dzack/Zotero/storage/NSGWX3VG/Del%20Pezzo%20and%20K3%20Surfaces%20-%20Valery%20Alexeev.pdf#page=62>) — Separates [elliptic]{.other-sense}, @{term:def:hsd-parabolic-subgroup/parabolic}, and @{term:def:definiteness/hyperbolic} types by the fixed curves. The @{term:def:coble-elliptic-rational-type/elliptic-type} has a component of genus at least two, the @{term:def:hsd-parabolic-subgroup/parabolic} type has an [elliptic]{.other-sense} component, and the @{term:def:definiteness/hyperbolic} type has only rational components or empty fixed locus.
- Tabulates the [elliptic]{.other-sense} @{term:def:reflection-in-a-vector/reflection} diagrams used to classify index-two @{term:def:index-of-log-del-pezzo-surface/log-del-pezzo-surfaces} via the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of the K3 cover. Ch. 3, Table 1; the passage to a DPN surface is in §1.5.

## AT17

Valery Alexeev, Alan Thompson. “@{term:def:ade-surfaces/ade-surfaces} and Their moduli” (2017). [@AT17] [Open in Zotero](zotero://select/library/items/5FL98PR8).

- [Theorem C, PDF p. 5](<file:///home/dzack/Zotero/storage/SWZZXUS2/%5BAlexeev%202017%5D%20ADE%20surfaces%20and%20their%20moduli.pdf#page=5>) — @{term:def:ksba-compactification/initial-stable} ADE-pair moduli are proper and their normalized pure-shape loci are toric Weyl quotients.
- [Thm. 4.10, PDF p. 24](<file:///home/dzack/Zotero/storage/SWZZXUS2/%5BAlexeev%202017%5D%20ADE%20surfaces%20and%20their%20moduli.pdf#page=24>) — Index-two genus-one log del Pezzo pairs reduce to specified ADE shapes by allowable @{term:def:priming/primings}.
- [§6A, PDF p. 29](<file:///home/dzack/Zotero/storage/SWZZXUS2/%5BAlexeev%202017%5D%20ADE%20surfaces%20and%20their%20moduli.pdf#page=29>) — @{term:def:ksba-compactification/initial-stable} ADE pairs satisfy the semi-log-canonical conditions used in their moduli problem.
- [Thm. 6.38, PDF p. 37](<file:///home/dzack/Zotero/storage/SWZZXUS2/%5BAlexeev%202017%5D%20ADE%20surfaces%20and%20their%20moduli.pdf#page=37>) — Identifies the normalized stable-pair moduli for a fixed ADE shape with a Weyl-group quotient of the toric variety of the generalized Coxeter fan.
- Classifies log @{term:def:mmp-singularities/canonical}, non-klt del Pezzo pairs with reduced boundary and $2(K_Y+C)$ Cartier by pure or primed ADE and affine ADE shapes. Thm. A.

## BB66

W. L. Baily Jr., A. Borel. “Compactification of @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients of Bounded @{term:def:hsd-symmetric-space/symmetric} [Domains]{.other-sense}” (1966). [@BB66] [Open in Zotero](zotero://select/library/items/Z9PM5MMD).

- [§3.1, PDF p. 29](<file:///home/dzack/Zotero/storage/DEJ8UBVN/%5BBaily,%20Jr.%201966%5D%20Compactification%20of%20arithmetic%20quotients%20of%20bounded%20symmetric%20domains.pdf#page=29>) — @{term:def:hsd-arithmetic-subgroup/initial-arithmetic-subgroups} remain @{term:def:hsd-arithmetic-subgroup/arithmetic} under surjective rational-group @{term:def:cells/morphisms}.
- [§10, PDF p. 79](<file:///home/dzack/Zotero/storage/DEJ8UBVN/%5BBaily,%20Jr.%201966%5D%20Compactification%20of%20arithmetic%20quotients%20of%20bounded%20symmetric%20domains.pdf#page=79>) — Constructs the normal analytic structure on the compactification in (10.4), then proves [projective]{.other-sense} normality for an embedding given by automorphic forms in (10.11).

## CD12

Serge Cantat, Igor Dolgachev. “Rational surfaces with a Large @{term:def:group/group} of automorphisms” (2012). [@CD12] [Open in Zotero](zotero://select/library/items/PMC33V8M).

- [§2, PDF p. 6](<file:///home/dzack/Zotero/storage/NHGMTEJQ/%5BCantat%202012%5D%20Rational%20surfaces%20with%20a%20large%20group%20of%20automorphisms.pdf#page=6>) — @{term:def:unnodal-coble-point-set/initial-unnodal} Halphen point sets are @{term:def:cremona-special/cremona-special}.
- [Prop. 3.1, PDF p. 15](<file:///home/dzack/Zotero/storage/NHGMTEJQ/%5BCantat%202012%5D%20Rational%20surfaces%20with%20a%20large%20group%20of%20automorphisms.pdf#page=15>) — Blowing down a $(-1)$-curve on a @{term:def:coble-surface} in the authors’ convention produces an index-two Halphen surface. Conversely, blowing up a singular point of an @{term:def:irreducible-closed-subset/irreducible} nonmultiple @{term:def:base-scheme/fiber} gives a @{term:def:coble-surface}.
- Determines the translations on the Picard @{term:def:lattice/lattice} furnished by automorphisms of an @{term:def:unnodal-coble-point-set/unnodal} Halphen surface of @{term:def:halphen-surface-index/index} $m$: the @{term:def:codomain-of-a-map/image} contains the translations by $mE_8$. Thm. 2.10.

## CDL25

François Cossec, Igor Dolgachev, Christian Liedtke. “@{term:def:enriques-surface/enriques-surfaces-2} I” (2025). [@CDL25] [Open in Zotero](zotero://select/library/items/V69CMFHT).

- [§5.4, PDF p. 566](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=566>) — K3-type Coble moduli sit on the $(-2)$ Heegner divisor of the Enriques @{term:def:hsd-period-domain/period} quotient.
- [Cor. 5.4.2, PDF p. 567](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=567>) — Deduces irreducibility of the marked Coble Heegner divisor from transitivity on the roots in $E_{10}(2)\oplus U$.
- [Lem. 5.4.1, PDF p. 567](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=567>) — For @{term:def:even-lattice/even} unimodular $M$, constructs an @{term:def:odd-lattice} in the same real quadratic space as $M(2)\oplus U$ and identifies $O(M(2)\oplus U)\cong O(M\oplus I_{1,1})$.
- [Def. 5.4.3, PDF p. 568](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=568>) — Defines a @{term:def:coble-surface} by $\lvert-K_V\rvert=\varnothing$ and $\lvert-2K_V\rvert\ne\varnothing$; the discussion after the definition describes the branched cover in @{term:def:characteristic-of-field/characteristic} different from two.
- [Table 5.1, PDF p. 569](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=569>) — Tabulates the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of the K3 cover by the number $n$ of @{term:def:coble-boundary-component/coble-boundary-components}, with two parities when $n=8$.
- [Prop. 5.4.6, PDF p. 570](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=570>) — Embeds the @{term:def:ample-line-bundle} $M_1$-polarized locus for the first @{term:def:lattice/lattice} of Table 5.1 in the $E_{10}(2)$-polarized locus, with @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} open in Coble moduli.
- Constructs explicit Coble examples starting on the degree-five @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface}, where $\lvert-2K\rvert$ is [represented]{.other-sense} by plane sextics with assigned double points at four blowup centers. Ex. 5.4.4, following Table 5.1.

## Daw22

Matthew Dawes. “@{term:def:group-orbit/initial-orbits} in @{term:def:lattice/initial-lattices}” (2022). [@Daw22] [Open in Zotero](zotero://select/library/items/VBE8HB99).

- [§2, PDF p. 5](<file:///home/dzack/Zotero/storage/JVD9AUQ5/%5BDawes%202022%5D%20Orbits%20in%20lattices.pdf#page=5>) — Alg. 2.1 tests whether two nonisotropic vectors with @{term:def:definiteness/definite} @{term:def:orthogonal-complement/orthogonal-complements} are in the same $\Gamma$-orbit. It compares @{term:not:lattice-basic-invariants/norms} and denominators and tests whether an isometry between their integral complements extends to an element of $\Gamma$.
- [§3, PDF p. 10](<file:///home/dzack/Zotero/storage/JVD9AUQ5/%5BDawes%202022%5D%20Orbits%20in%20lattices.pdf#page=10>) — @{term:def:isotropic-subspace/initial-isotropic} line/plane @{term:def:group-orbit/orbit} algorithm for @{term:def:signature-two-tits-building/tits-buildings}.
- [§3.2, PDF p. 13](<file:///home/dzack/Zotero/storage/JVD9AUQ5/%5BDawes%202022%5D%20Orbits%20in%20lattices.pdf#page=13>) — Constructs generators of $O^+(L')$ for the @{term:def:maximal-lattice} and of its isotropic-line and isotropic-plane @{term:def:group-orbit/stabilizers}, for the coset computations in Algorithm 3.1.
- Given the @{term:def:signature-two-tits-building} for a larger @{term:def:arithmetic-group}, [splits]{.other-sense} its line, plane, and flag @{term:def:group-orbit/orbits} to compute the building of a finite-index subgroup. Algorithm 3.1.

## DK13

I. Dolgachev, S. Kondo. “The Rationality of the moduli spaces of @{term:def:coble-surface/coble-surfaces} and of @{term:def:nodal-enriques-surface/initial-nodal-enriques-surfaces}” (2013). [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).

- [Prop. 3.1, PDF p. 4](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=4>) — Gives a birational @{term:def:period-map/period} model $D(N)/O(N)$ with $N=U\oplus\langle4\rangle\oplus E_8(2)$.
- [Prop. 3.2, PDF p. 5](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=5>) — Identifies Coble moduli with an open subset of $D(N)/O(N)$ for $N=\langle2\rangle\oplus E_{10}(2)$.
- [Thm. 4.1, PDF p. 5](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=5>) — Proves rationality and dimension nine for the two marked cuspidal-quintic spaces $\mathcal M_{5,\mathrm{cusp}}^\prime,\mathcal M_{5,\mathrm{cusp}}^{\prime\prime}$.
- [Thm. 5.2, PDF p. 8](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=8>) — Realizes $\mathcal M'_{5,\mathrm{cusp}}$ as an open subset of the @{term:def:hsd-period-domain/period} quotient for $\langle4\rangle\oplus U\oplus E_8$.
- [Thm. 5.4, PDF p. 9](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=9>) — Realizes $\mathcal M''_{5,\mathrm{cusp}}$ as an open subset of the @{term:def:hsd-period-domain/period} quotient for $\langle2\rangle\oplus U(2)\oplus E_8$.
- [Thm. 6.3, PDF p. 10](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=10>) — Birational [comparison]{.other-sense} of Coble and @{term:def:nodal-enriques-surface/nodal} Enriques moduli with quintic spaces.
- [Thm. 6.4, PDF p. 10](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=10>) — Rationality of Coble and @{term:def:nodal-enriques-surface/nodal} Enriques moduli.
- [§8, PDF p. 13](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=13>) — For an @{term:def:unnodal-coble-point-set/unnodal-coble-surface} with degree-two @{term:def:numerical-polarization/polarization} $h=[F_1+F_2]$, maps the surface by $\lvert 2h\rvert$ to a four-nodal quartic @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} in $\mathbf P^4$. The deck @{term:def:endomorphism-monoid/involution} fixes a genus-four curve and three isolated points.
- Constructs the birational correspondence with cuspidal plane quintics via their associated @{term:def:k3-surface/k3-surfaces}. Thm. 6.3 distinguishes the three quintic spaces for Enriques, Coble, and @{term:def:nodal-enriques-surface/nodal-enriques-surfaces}; §8 gives the geometric map in the Coble case.

## DK25

Igor Dolgachev, Shigeyuki Kondō. “@{term:def:enriques-surface/enriques-surfaces-2} II” (2025). [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).

- [Prop. 9.1.1, PDF p. 294](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=294>) — Proves that the [canonical]{.other-sense} double cover of a @{term:def:terminal-coble-k3-type/terminal-coble-surface-of-k3-type} is a @{term:def:k3-surface/k3-surface}. In @{term:def:characteristic-of-field/characteristic} different from two it is smooth, branched along the disjoint boundary curves, and has Euler number $24$.
- [Prop. 9.1.3, PDF p. 294](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=294>) — Proves that a @{term:def:terminal-coble-k3-type/terminal-coble-surface-of-k3-type} is a basic rational surface and describes the plane @{term:def:codomain-of-a-map/image} of its anti-bicanonical curve.
- [Prop. 9.1.4, PDF p. 295](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=295>) — Recovers every @{term:def:terminal-coble-k3-type/terminal-coble-surface-of-k3-type} by blowing up singular points of two simple reduced @{term:def:base-scheme/fibers} in @{term:def:index} one or one such @{term:def:base-scheme/fiber} in @{term:def:index} two.
- [Cor. 9.1.5, PDF p. 296](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=296>) — Bounds $K_V^2$ below by $-10$; a @{term:def:terminal-coble-k3-type/terminal-coble-surface-of-k3-type} has at most ten @{term:def:coble-boundary-component/boundary-components}.
- [Prop. 9.1.8, PDF p. 297](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=297>) — For a @{term:def:terminal-coble-k3-type/terminal-coble-surface-of-k3-type} with $K_V^2=-n$ in @{term:def:characteristic-of-field/characteristic} different from two, computes $h^1(V,\Theta_V)=10+2n$ and $h^0=h^2=0$.
- [Cor. 9.1.11, PDF p. 300](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=300>) — In @{term:def:characteristic-of-field/characteristic} different from two, constructs a @{term:def:projective-morphism-of-schemes/projective} @{term:def:flat-morphism/flat} family over a smooth curve whose special @{term:def:base-scheme/fiber} is the contraction of the @{term:def:coble-boundary-component/boundary-components} of a @{term:def:coble-surface} of K3 type and whose general @{term:def:base-scheme/fiber} is Enriques.
- [§9.2, PDF p. 302](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=302>) — Coble–Mukai @{term:def:effective-irreducible-root/effective-roots} replace Enriques $(-2)$-curves.
- [Lem. 9.2.1, PDF p. 303](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=303>) — Identifies the two possibilities: the class of a $(-2)$-curve or $2[E]+([C_j]+[C_k])/2$ for a $(-1)$-curve meeting distinct @{term:def:coble-boundary-component/boundary-components}.
- [Prop. 9.2.3, PDF p. 304](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=304>) — Proves unnodality for a surface of K3 type is equivalent to having a single @{term:def:coble-boundary-component/boundary-component} and no $(-2)$-curves.
- [Prop. 9.2.2, PDF p. 304](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=304>) — For $x$ in the @{term:not:reflection-groups-sign-convention/positive-cone} of the Coble–Mukai @{term:def:lattice/lattice}, characterizes nefness by $x\cdot r\ge0$ for every @{term:def:effective-irreducible-root/effective-root}.
- [Thm. 9.2.14, PDF p. 312](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=312>) — Proves $\mathrm{CM}(V)\cong E_{10}$ for a complex @{term:def:coble-surface} $V$.
- [Thm. 9.6.1, PDF p. 343](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=343>) — For @{term:def:nodal-enriques-surface/unnodal} $V$, the action on $\mathrm{CM}(V)$ is @{term:def:permutation-representation/faithful} and its @{term:def:codomain-of-a-map/image} contains $W(E_{10})(2)$.
- Thm. 10.1.6 classifies @{term:def:even-lattice/even} @{term:def:definiteness/hyperbolic} $p$-elementary @{term:def:lattice/lattices} by @{term:def:rank-of-free-module/rank} and @{term:def:metric-dual/discriminant-group} for [odd]{.other-sense} $p$ and @{term:def:rank-of-free-module/rank} $n>2$. For $p=2$ and $n>4$, the type of the @{term:def:discquad} is the additional invariant.

## Dol96

I. V. Dolgachev. “[Mirror]{.other-sense} symmetry for @{term:def:lattice/initial-lattice} polarized @{term:def:k3-surface/k3-surfaces}” (1996). [@Dol96] [Open in Zotero](zotero://select/library/items/H9FAN5IT).

- [§1, PDF p. 3](<file:///home/dzack/Zotero/storage/XMHCVQDH/%5BDolgachev%201996%5D%20Mirror%20symmetry%20for%20lattice%20polarized%20K3%20surfaces.pdf#page=3>) — Quartic K3 @{term:not:hyperbolic-polytope-setting/mirror} from a $(\mathbf Z/4)^2$ quotient.
- [§3, PDF p. 8](<file:///home/dzack/Zotero/storage/XMHCVQDH/%5BDolgachev%201996%5D%20Mirror%20symmetry%20for%20lattice%20polarized%20K3%20surfaces.pdf#page=8>) — The @{term:def:period-map/period} of an $M$-polarized @{term:def:k3-surface/k3-surface} lies in the type-IV @{term:def:hsd-period-domain/domain} of $M^{\perp}$.
- [§4, PDF p. 12](<file:///home/dzack/Zotero/storage/XMHCVQDH/%5BDolgachev%201996%5D%20Mirror%20symmetry%20for%20lattice%20polarized%20K3%20surfaces.pdf#page=12>) — @{term:def:hsd-tube-type/initial-tube-domain} realization of the @{term:def:hsd-period-domain/period} space.
- Thm. 3.1 asserts a Weyl-group torsor description for @{term:def:period-map/period} @{term:def:injective-map/fibers}. With the original pseudo-ample condition the @{term:def:base-scheme/fiber} can be infinite. See the counterexample in [@AE25, Rem. 4.22] and the fixed-$h$ theorem there, Thm. 4.7.

## DZ99

I. Dolgachev, D. -Q. Zhang. *Coble Rational Surfaces* (1999). [@DZ99] [Open in Zotero](zotero://select/library/items/TWQ9Q6JS).

- [Lem. 1.4, PDF p. 3](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=3>) — Shows that every member of $\lvert-2K_X\rvert$ on a @{term:def:coble-surface} has simple normal crossings and smooth rational components.
- [§2.1, PDF p. 5](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=5>) — For the moving part $\lvert M\rvert$ of $\lvert-2K_X+2E\rvert$, distinguishes @{term:def:coble-elliptic-rational-type/elliptic-type} relative to $E$ by $p_a(M)=1$ and @{term:def:coble-elliptic-rational-type/rational-type} by $p_a(M)=0$. Ex. 2.11 gives different types on the same surface as $E$ varies.
- [Lem. 1.10, PDF p. 5](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=5>) — Constructs a sequence of blowdowns from $X$ through @{term:def:coble-surface/coble-surfaces} to a non-Coble surface. The penultimate surface is @{term:def:minimal-coble-surface/minimal} Coble.
- [Lemmas 2.2–2.3, PDF p. 6](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=6>) — For the contraction of $E$ in §2.1, [splits]{.other-sense} $\lvert-2K_X+2E\rvert=\lvert M\rvert+P$. Both parts pull back from the contraction, and some member of $\lvert M\rvert$ contains $2E$.
- [Thm. 2.5, PDF p. 7](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=7>) — For a @{term:def:minimal-coble-surface} with $p_a(M)=1$ and $M^2=0$ for the moving part of $\lvert-2K_X+2E\rvert$, constructs $X$ by blowing up a singular point of a nonmultiple @{term:def:base-scheme/fiber} on an index-two Halphen surface.
- [Thm. 5.4, PDF p. 19](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=19>) — Plane-sextic configurations for basic @{term:def:coble-surface/coble-surfaces} of @{term:def:coble-elliptic-rational-type/rational-type}.
- Prop. 6.4(2) characterizes @{term:def:terminal-coble-surface/terminal-coble-surfaces} by a unique anti-bicanonical divisor which is a reduced disjoint union of $(-4)$-curves.
- Prop. 6.14(3) gives $\kappa(-K_X)=2$ when $(p_a(M),M^2)=(1,6)$ or when $p_a(M)=0$ and $M^2\ge4$, with $M$ the moving part of Lem. 2.2.

## EF21

Philip Engel, Robert Friedman. *Smoothings and rational double point adjacencies for cusp singularities* (2021). [@EF21] [Open in Zotero](zotero://select/library/items/TJKX8XQG).

- [Def. 2.1, PDF p. 15](<file:///home/dzack/Zotero/storage/GDDUCP98/%5BEngel%202021%5D%20Smoothings%20and%20rational%20double%20point%20adjacencies%20for%20cusp%20singularities.pdf#page=15>) — In a Type III degeneration of @{term:def:anticanonical-pair/anticanonical-pairs}, the component $V_0$ is a Hirzebruch–Inoue surface. One cycle is the limit of the locally trivial boundary, and the @{term:def:dualizable-object/dual} cycle is the double locus on $V_0$.
- [§3.1, PDF p. 30](<file:///home/dzack/Zotero/storage/GDDUCP98/%5BEngel%202021%5D%20Smoothings%20and%20rational%20double%20point%20adjacencies%20for%20cusp%20singularities.pdf#page=30>) — Triple-point tori give a common @{term:def:homology/homology} class used to compute Type-III monodromy.
- [Thm. 5.9, PDF p. 53](<file:///home/dzack/Zotero/storage/GDDUCP98/%5BEngel%202021%5D%20Smoothings%20and%20rational%20double%20point%20adjacencies%20for%20cusp%20singularities.pdf#page=53>) — Realizes every $\lambda\in B_{\mathrm{gen}}\cap\Lambda$ as the monodromy invariant of a Type III degeneration of @{term:def:anticanonical-pair/anticanonical-pairs}.
- Constructs a smoothing component of a cusp singularity for each deformation type of @{term:def:anticanonical-pair} carrying its @{term:def:dualizable-object/dual} cycle. Thm. 0.2 gives the resulting lower bound on the number of components.

## Eng18

Philip Engel. *Looijenga’s Conjecture via Integral-affine Geometry* (2018). [@Eng18] [Open in Zotero](zotero://select/library/items/3UYEAB3U).

- [Prop. 2.11, PDF p. 8](<file:///home/dzack/Zotero/storage/XBI79KM3/%5BEngel%202014%5D%20Looijenga's%20conjecture%20via%20integral-affine%20geometry.pdf#page=8>) — The components of a Type-III @{term:def:anticanonical-pair} have total @{term:def:charge} $24$.
- [§4, PDF p. 13](<file:///home/dzack/Zotero/storage/XBI79KM3/%5BEngel%202014%5D%20Looijenga's%20conjecture%20via%20integral-affine%20geometry.pdf#page=13>) — Constructs the integral-affine surgeries corresponding to internal blowups and node smoothings of an anticanonical cycle.
- Realizes node smoothings and internal blowups of @{term:def:anticanonical-pair/anticanonical-pairs} by integral-affine surgeries and uses them to prove smoothability of the @{term:def:dualizable-object/dual} cusp when the cycle occurs as an anticanonical divisor on a rational surface. §§4–5, proof of Looijenga's conjecture.

## Fri15

Robert Friedman. “On the geometry of @{term:def:anticanonical-pair/anticanonical-pairs-2}” (2015). [@Fri15] [Open in Zotero](zotero://select/library/items/D96WVF2E).

- [§3, PDF p. 17](<file:///home/dzack/Zotero/storage/JWKCB2V5/%5BFriedman%202015%5D%20On%20the%20geometry%20of%20anticanonical%20pairs.pdf#page=17>) — Families of @{term:def:anticanonical-pair/anticanonical-pairs} keep the boundary divisor locally trivial and carry an @{term:def:orientation-classes/orientation}.
- [Prop. 4.2, PDF p. 26](<file:///home/dzack/Zotero/storage/JWKCB2V5/%5BFriedman%202015%5D%20On%20the%20geometry%20of%20anticanonical%20pairs.pdf#page=26>) — Negative-definite curve sets are exposed by @{term:def:nef-cone/nef} and big divisors.
- Reconstructs a @{term:def:anticanonical-pair/labeled-anticanonical-pair} from an admissible isometry preserving the boundary classes, @{term:def:closed-subset/closed} @{term:def:ample-cone}, and @{term:def:period-map/period} homomorphism. Thm. 8.5.

## FS86

Robert Friedman, Francesco Scattone. “Type III degenerations of @{term:def:k3-surface/k3-surfaces}” (1986). [@FS86] [Open in Zotero](zotero://select/library/items/SJ4KSYF7).

- [§1, PDF p. 15](<file:///home/dzack/Zotero/storage/2C5KR524/Friedman%20and%20Scattone%20-%201986%20-%20Type%20Iii%20Degenerations%20Of%20K3%20Surfaces.pdf#page=15>) — Type-III monodromy: $W_0=\operatorname{im}N^2$, $W_2=\ker N^2$.
- [Prop. 3.1, PDF p. 25](<file:///home/dzack/Zotero/storage/2C5KR524/Friedman%20and%20Scattone%20-%201986%20-%20Type%20Iii%20Degenerations%20Of%20K3%20Surfaces.pdf#page=25>) — For $h\in L$ with $\psi(h)=1$, proves there is a unique Cartier divisor class $H\in\operatorname{Pic}(X_0)$ inducing $h$.
- [Lems. (5.1)–(5.2), PDF pp. 35–36](<file:///home/dzack/Zotero/storage/2C5KR524/Friedman%20and%20Scattone%20-%201986%20-%20Type%20Iii%20Degenerations%20Of%20K3%20Surfaces.pdf#page=35>) — Restricts Type III monodromy to the @{term:def:saturation/primitive} @{term:def:lattice/lattice} $h^\perp$. Lem. (5.1) tests $N(h)=0$ by $h\in W_2$ and $h\cdot\delta=0$. Lem. (5.2) identifies the filtrations giving mixed Hodge structures with the $\exp(\mathbf C N)$-saturation of the @{term:def:hsd-period-domain/period-domain}.
- Realizes every positive [even]{.other-sense} triple-point count $t$ by a @{term:def:saturation/primitive} Type III degeneration. For @{term:def:saturation/primitive} $d$-semistable @{term:def:k3-surface/k3-surfaces} with the same $t$, relates the central @{term:def:base-scheme/fibers} by a locally trivial deformation and abstract Type I and II modifications. Thm. (0.6).

## Gar24

D. Zack Garza. “[Complete]{.other-sense} moduli spaces of @{term:def:coble-surface/coble-surfaces}” (2024). [@Gar24] [Open in Zotero](zotero://select/library/items/9YBRZ6AU).

- [§2A, PDF p. 4](<file:///home/dzack/Zotero/storage/9UWFSMEY/local-write-api-1782660084230-9YBRZ6AU-CoblePaper_v2024-07-18.pdf#page=4>) — Distinguishes @{term:def:coble-surface/coble-surfaces} of K3 type by their unique smooth anti-bicanonical divisor $C_1+\cdots+C_n$, whose components are disjoint rational curves with $C_i^2=-4$.
- [Rem. 2.2, PDF p. 5](<file:///home/dzack/Zotero/storage/9UWFSMEY/local-write-api-1782660084230-9YBRZ6AU-CoblePaper_v2024-07-18.pdf#page=5>) — $S_{\mathrm{Co}}\cong I_{1,10}(2)$; $\operatorname{sig}T_{\mathrm{Co}}=(2,9)$.
- [§4A, PDF p. 11](<file:///home/dzack/Zotero/storage/9UWFSMEY/local-write-api-1782660084230-9YBRZ6AU-CoblePaper_v2024-07-18.pdf#page=11>) — @{term:def:mirror-move/initial-mirror-moves} on the Coble 2-elementary @{term:def:lattice/lattice} classify its zero- and one-dimensional cusps.
- [Lem. 4.14, PDF p. 18](<file:///home/dzack/Zotero/storage/9UWFSMEY/local-write-api-1782660084230-9YBRZ6AU-CoblePaper_v2024-07-18.pdf#page=18>) — The Coble one-cusp $(7,7,1)_0$ maps to the Enriques one-cusp $(8,6,0)_0$.
- Computes the @{term:def:codomain-of-a-map/image} of the Coble zero-cusp $(9,9,1)_1$ in unpolarized Enriques moduli by taking the @{term:def:lattice-isometries/orthogonal} quotient of its @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} in the @{term:def:codomain-of-a-map/target} @{term:def:lattice/lattice}. Lem. 4.13 gives $(10,8,0)_1$.

## GH15

Valery Gritsenko, Klaus Hulek. “Moduli of polarized @{term:def:enriques-surface/enriques-surfaces}” (2015). [@GH15] [Open in Zotero](zotero://select/library/items/XBLLVN35).

- [§3, PDF p. 6](<file:///home/dzack/Zotero/storage/85R28K3T/%5BGritsenko%202015%5D%20Moduli%20of%20polarized%20Enriques%20surfaces.pdf#page=6>) — @{term:def:numerical-polarization/numerical-polarizations} of @{term:def:enriques-surface/enriques-surfaces} give ten-dimensional @{term:def:hsd-orthogonal-modular-form/orthogonal} modular varieties.
- [Cor. 3.5, PDF p. 11](<file:///home/dzack/Zotero/storage/85R28K3T/%5BGritsenko%202015%5D%20Moduli%20of%20polarized%20Enriques%20surfaces.pdf#page=11>) — Proves finiteness of the @{term:def:isomorphism-of-objects/isomorphism} classes of polarized Enriques moduli spaces as the @{term:def:numerical-polarization/polarization} varies.
- Uses automorphic forms to obtain negative Kodaira dimension for moduli of numerically polarized @{term:def:enriques-surface/enriques-surfaces} when $h^2\le32$. Cor. 5.6.

## GHS08

V. Gritsenko, K. Hulek, G. K. Sankaran. “Abelianisation of @{term:def:lattice-isometries/initial-orthogonal-groups} and the fundamental @{term:def:group/group} of modular varieties” (2008). [@GHS08] [Open in Zotero](zotero://select/library/items/54HAA4WC).

- [§3.1, eqs. (4)–(8) and (10), PDF pp. 8–9](<file:///home/dzack/Zotero/storage/MPUIXKPU/%5BGritsenko%202008%5D%20Abelianisation%20of%20orthogonal%20groups%20and%20the%20fundamental%20group%20of%20modular%20varieties.pdf#page=8>) — Defines the Eichler transvection $t(e,a)$ for @{term:def:isotropic-subspace/isotropic} $e$ and $a\in e^\perp$, derives the composition identities, and proves integrality when $e,a\in L$ in eq. (10).
- [§3.2, eqs. (11)–(12), PDF p. 10](<file:///home/dzack/Zotero/storage/MPUIXKPU/%5BGritsenko%202008%5D%20Abelianisation%20of%20orthogonal%20groups%20and%20the%20fundamental%20group%20of%20modular%20varieties.pdf#page=10>) — Generates the Jacobi @{term:def:group/group} by Eichler transvections and identifies $t(e,e_1)=[0,0;1]$ as a generator of the center of its Heisenberg @{term:def:group/group}.
- For $L=2U\oplus L_0$, takes @{term:def:saturation/primitive-vectors} of the same @{term:not:lattice-basic-invariants} and @{term:def:lattice-discriminant-class/discriminant-class} to one another by Eichler transvections. Prop. 3.3(i).

## KK72

Peter Kiernan, Shoshichi Kobayashi. *Satake compactification and Extension of Holomorphic Mappings* (1972). [@KK72] [Open in Zotero](zotero://select/library/items/TCZ83KBC).

- [Thm. 1, PDF p. 9](<file:///home/dzack/Zotero/storage/RJTDSW4G/%5BKiernan%201972%5D%20Satake%20compactification%20and%20extension%20of%20holomorphic%20mappings.pdf#page=9>) — For a bounded @{term:def:hsd-symmetric-space/symmetric} [domain]{.other-sense} $D$ and an @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} $\Gamma\subset\operatorname{Aut}(D)^0$, extends every @{term:def:calculus-holomorphic-map/holomorphic-map} $D/\Gamma\to M$ over the Satake compactification with values in $Y$ when $M$ is hyperbolically embedded in $Y$.
- Bounds the Kobayashi distance between nested cylindrical sets approaching a @{term:def:hsd-boundary-component} of a Siegel [domain]{.other-sense}. §4, Lem. 4.5, used in the extension argument in §5.

## KM98

János Kollár, Shigefumi Mori. *Birational Geometry of Algebraic Varieties* (1998). [@KM98] [Open in Zotero](zotero://select/library/items/HK4YINH2).

- [§2.3, PDF p. 58](<file:///home/dzack/Zotero/storage/D3SS5USG/%5BKoll%C3%A1r%201998%5D%20Birational%20Geometry%20of%20Algebraic%20Varieties.pdf#page=58>) — Defines the @{term:def:discrepancy} conditions for pairs on a log resolution and distinguishes klt, log @{term:def:mmp-singularities/canonical}, @{term:def:mmp-singularities/canonical}, and @{term:def:mmp-singularities/terminal} singularities.
- [§4.1, PDF p. 122](<file:///home/dzack/Zotero/storage/D3SS5USG/%5BKoll%C3%A1r%201998%5D%20Birational%20Geometry%20of%20Algebraic%20Varieties.pdf#page=122>) — Exceptional-curve negativity determines discrepancies.
- Classifies log @{term:def:mmp-singularities/canonical} surface singularities by resolving the pair and computing discrepancies on the exceptional curves. Ch. 4, §4.1.

## Kol23a

János Kollár. *Families of varieties of general Type* (2023). [@Kol23a] [Open in Zotero](zotero://select/library/items/MP8BN2QR).

- [Thm. 2.4, PDF pp. 68–69](<file:///home/dzack/Zotero/storage/SIYEIMZQ/Families%20of%20Varieties%20of%20General%20Type%20-%20Kollar.pdf#page=68>) — For a family of pairs over a smooth characteristic-zero curve with effective $\Delta$, tests local stability at $p\in X_c$ by requiring $K_{X/C}+\Delta$ to be $\mathbf R$-Cartier at $p$ and $(X_c,\Delta_c)$ to be slc near $p$. The third criterion uses the normalization of the @{term:def:base-scheme/fiber} and the different.
- [Ex. 2.43, PDF p. 92](<file:///home/dzack/Zotero/storage/SIYEIMZQ/Families%20of%20Varieties%20of%20General%20Type%20-%20Kollar.pdf#page=92>) — Constructs a @{term:def:flat-morphism/flat} family of normal varieties whose special @{term:def:base-scheme/fiber} has @{term:def:finite-locally-free-module/locally-free} dualizing sheaf [even]{.other-sense} though the relative dualizing sheaf fails to be @{term:def:finite-locally-free-module/locally-free} along that @{term:def:base-scheme/fiber}.
- Formulates @{term:def:ksba-compactification/stable} reduction and singles out the resulting @{term:def:base-scheme/fibers} by semi-log-canonical singularities and @{term:def:ample-line-bundle} dualizing class. §1.15, especially (1.15.1) and Principle 1.15.3.

## Kul77

Vik. S. Kulikov. “Degenerations of @{term:def:k3-surface/k3-surfaces} and @{term:def:enriques-surface/enriques-surfaces}” (1977). [@Kul77] [Open in Zotero](zotero://select/library/items/RLBWHHMT).

- [§3, PDF p. 10](<file:///home/dzack/Zotero/storage/RAVU7VWH/local-write-api-1781870775597-RLBWHHMT.pdf#page=10>) — Classifies the possible central @{term:def:base-scheme/fibers} after modification; for @{term:def:k3-surface/k3-surfaces} distinguishes a smooth @{term:def:base-scheme/fiber}, an [elliptic]{.other-sense} chain, and a rational union with [spherical]{.other-sense} @{term:def:dual-complex}.
- Produces a good modification with $mK_{X'}$ trivial for good @{term:def:projective-variety/projective} degenerations of @{term:def:k3-surface/k3-surfaces} ($m=1$) and @{term:def:enriques-surface/enriques-surfaces} ($m=2$). Thm. I; §4 gives the proof.

## Loo02

Eduard Looijenga. “Compactifications Defined by Arrangements II: Locally @{term:def:hsd-symmetric-space/symmetric} varieties of Type IV” (2002). [@Loo02] [Open in Zotero](zotero://select/library/items/YEMF8DMJ).

- [§1A, PDF p. 7](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=7>) — Homogeneous functions on the type-IV @{term:def:period-map/period} @{term:def:closed-cone/cone} give sections of automorphic line bundles.
- [§1B, PDF p. 8](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=8>) — The @{term:def:group-orbit/stabilizer} of an @{term:def:isotropic-subspace/isotropic} plane has a Heisenberg unipotent [radical]{.other-sense}.
- [End of §3, PDF p. 16](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=16>) — A @{term:def:saturation/primitive} degree-$2g-2$ vector has @{term:def:orthogonal-complement/orthogonal} @{term:def:lattice/lattice} $E_8(-1)^2\oplus U^2\oplus\langle 2-2g\rangle$.
- [Prop. 5.11, PDF p. 28](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=28>) — For a [reflective]{.other-sense} arrangement, the closure of $D$ in $Z^{\mathrm{bb}}$ supports an effective Cartier divisor precisely when each chamber $\sigma$ admits a nonzero rational vector $v_\sigma\in\sigma$ off all arrangement hyperplanes, chosen $\Gamma$-equivariantly.
- [Thm. 9.3, PDF p. 42](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=42>) — Identifies the GIT quotient for the Enriques model with the compactified arrangement complement by the refined @{term:def:period-map/period-map}. @{term:def:pullback-square/initial-pullback} identifies its graded ring of invariants with the ring of automorphic forms on the complement.
- Identifies the refined Enriques @{term:def:period-map/period-map} with an @{term:def:isomorphism-of-objects/isomorphism} from a @{term:def:projective-variety/projective} GIT quotient onto the arrangement compactification, together with the corresponding @{term:def:isomorphism-of-objects/isomorphism} of graded rings. Thm. 9.3.

## Loo85

Eduard Looijenga. *Semi-toric partial compactifications I* (1985). [@Loo85] [Open in Zotero](zotero://select/library/items/QUCV2EVG).

- Ex. 3.5, quoted in [@Ste95a, (2.6b)]: a $\Gamma_J$-invariant family of rational hyperplanes meeting $C$, with finitely many @{term:def:group-orbit/orbits}, cuts $C_+$ into a locally rational polyhedral decomposition.
- Lem. 5.1, quoted in [@Ste95a, (2.4)]: for $\sigma\subset\tau$ with $\operatorname{relint}(\tau)\subset C$, the common zero set of rational linear forms vanishing on $\sigma$ and nonnegative on $\tau$ is independent of $\tau$. Sterk uses this subspace as the @{term:def:kernel-cokernel} of the projection defining the stratum of $\sigma$.

## Mor81

David R. Morrison. “@{term:def:kulikov-model/initial-semistable} degenerations of Enriques’ and Hyperelliptic surfaces” (1981). [@Mor81] [Open in Zotero](zotero://select/library/items/Y4SDD52V).

- [§3, PDF p. 10](<file:///home/dzack/Zotero/storage/I3UT2AJN/%5BMorrison%201981%5D%20Semistable%20degenerations%20of%20Enriques%E2%80%99%20and%20hyperelliptic%20surfaces.pdf#page=10>) — Writes $2K_X=\sum_\alpha r_\alpha V_\alpha$ and computes $-2K_{\widetilde V_\alpha}=\sum_\beta(2-r_\beta+r_\alpha)C_{\alpha\beta}$. Thus the anticanonical double class on a component is effective when its coefficient is [maximal]{.other-sense} or one below the maximum. See the opening of §3.
- [§5, PDF p. 28](<file:///home/dzack/Zotero/storage/I3UT2AJN/%5BMorrison%201981%5D%20Semistable%20degenerations%20of%20Enriques%E2%80%99%20and%20hyperelliptic%20surfaces.pdf#page=28>) — Classifies @{term:def:kulikov-model/semistable} degenerations with $2K_{X_t}\sim0$ up to birational modification. In the polyhedral-with-boundary case, deleting @{term:def:flower-pot-degeneration/flowers}, @{term:def:stalk/stalks} and corbels leaves a triangulated compact surface whose boundary vertices correspond to quasi-polygonal components. See the classification theorem and Fig. 5.1.
- [§6, PDF p. 33](<file:///home/dzack/Zotero/storage/I3UT2AJN/%5BMorrison%201981%5D%20Semistable%20degenerations%20of%20Enriques%E2%80%99%20and%20hyperelliptic%20surfaces.pdf#page=33>) — Constructs the double cover from a divisor in $\lvert2K_X\rvert$. Each corbel occurs once, and a @{term:def:stalk/stalk} of [length]{.other-sense} $k$ contributes $kV_1+(k-1)V_2+\cdots+V_k$. Thm. 6.1 gives the resulting degeneration after normalization and modification.
- In the classification of double covers of the special @{term:def:base-scheme/fiber}, distinguishes a disk whose double is $S^2$ from the case with @{term:def:dual-complex} $\mathbf{RP}^2$. See the application of Thm. 1.10 in §6.

## Nik80

V. V. Nikulin. “Integral @{term:def:form-axioms/symmetric} Bilinear forms and some of Their applications” (1980). [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).

- [Prop. 1.4.1, PDF p. 9](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=9>) — Bijection between @{term:def:even-lattice/even} @{term:def:overlattice/overlattices} of $S$ and @{term:def:isotropic-subspace/isotropic} $H\subset A_S$; the new discriminant form is induced on $H^\perp/H$.
- [Prop. 1.4.2, PDF p. 9](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=9>) — Determines when two @{term:def:overlattice/overlattices} of $S$ are isomorphic as extensions: their @{term:def:discriminant/isotropic-subgroups} must lie in the same $O(S)$-orbit.
- [§1, 5°–6°, PDF p. 10](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=10>) — Prop. 1.5.1 encodes a @{term:def:primitive-embedding} with complement $K$ by an anti-isometric injection $H\hookrightarrow A_K$ from a subgroup of $A_S$. Cor. 1.5.2 tests extension of an isometry of @{term:def:saturation/primitive-sublattices} by compatibility of the complement isometry with this gluing.
- [Thm. 1.9.5, PDF p. 15](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=15>) — For isomorphic $p$-adic @{term:def:lattice/lattices}, [even]{.other-sense} at $p=2$, lifts a prescribed @{term:def:isomorphism-of-objects/isomorphism} of their discriminant forms to a @{term:def:lattice/lattice} isometry.
- [§1, 14°, PDF p. 23](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=23>) — Thm. 1.14.4 gives local @{term:def:rank-of-free-module/rank} and discriminant-form conditions under which an @{term:def:even-lattice} has a unique @{term:def:primitive-embedding} in a specified @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice}.
- [Prop. 1.15.1, PDF p. 27](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=27>) — Classifies @{term:def:primitive-embedding/primitive-embeddings} into @{term:def:even-lattice/plural} with prescribed @{term:def:signature} and discriminant form $q$ by the @{term:cons:embedding-gluing-data} $(H_S,H_q,\gamma)$, a complement $K$, and the identification of its discriminant form.
- [Cor. 1.15.2, PDF p. 28](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=28>) — For a fixed @{term:def:codomain-of-a-map/target} @{term:def:signature} and discriminant form $q$, the $O(q)$-orbit of $(H_S,H_q,\gamma)$ specifies the genus of the @{term:def:primitive-embedding}. Allowing $O(q_S)$ on the @{term:def:codomain-of-a-map/source} gives the genus of the @{term:def:saturation/primitive-sublattice}.
- [§3, 6°, PDF p. 42](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=42>) — Thm. 3.6.2 gives the existence conditions for an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(t_+,t_-)$, discriminant @{term:def:coble-discriminant-forms/length} $a$, and parity $\delta$. These invariants determine its genus and, when $t_+t_->0$, its isometry class.
- Under the local @{term:def:rank-of-free-module/rank} and discriminant-form hypotheses of Thm. 1.14.2, proves that an @{term:def:even-lattice/even} @{term:def:definiteness/indefinite} @{term:def:lattice/lattice} is unique in its genus and $O(T)\to O(q_T)$ is surjective.

## Ols04

Martin C Olsson. “@{term:def:kulikov-model/initial-semistable} degenerations and @{term:def:hsd-period-domain/initial-period} spaces for polarized @{term:def:k3-surface/k3-surfaces}” (2004). [@Ols04] [Open in Zotero](zotero://select/library/items/B99KVK3J).

- [Thm. 2.5 and Rem. 2.6, PDF p. 9](<file:///home/dzack/Zotero/storage/J4UA3DYD/local-write-api-1782469131861-B99KVK3J.pdf#page=9>) — Represents the functor of [semistable]{.other-sense} log structures on a given family by a log @{term:def:scheme-as-lrs/scheme} whose underlying map to the @{term:def:base-scheme/base} is a finite-type monomorphism. Over an @{term:def:algebraically-closed-field} it is nonempty precisely when the @{term:def:base-scheme/fiber} is $d$-semistable.
- [§4, PDF p. 18](<file:///home/dzack/Zotero/storage/J4UA3DYD/local-write-api-1782469131861-B99KVK3J.pdf#page=18>) — Def. 4.5 and Cor. 4.6 give the log Picard functor and its algebraic-space representability under logarithmic cohomological flatness in dimension zero.

## PP81

Ulf Persson, Henry Pinkham. “Degeneration of surfaces with trivial @{term:def:canonical-bundle}” (1981). [@PP81] [Open in Zotero](zotero://select/library/items/44X5RP5M).

- [§1, PDF p. 7](<file:///home/dzack/Zotero/storage/MCV6ZYPY/local-write-api-1781872721563-44X5RP5M.pdf#page=7>) — Gives a criterion to contract a ruled component onto a curve while preserving smoothness of the threefold and normal crossings of the central @{term:def:base-scheme/fiber}.
- [§6, PDF p. 20](<file:///home/dzack/Zotero/storage/MCV6ZYPY/local-write-api-1781872721563-44X5RP5M.pdf#page=20>) — Type-I/II modifications trivialize the three-form.
- For a @{term:def:kulikov-model/semistable} degeneration with generic @{term:def:base-scheme/fiber} of trivial @{term:def:canonical-bundle/canonical-class} and algebraic components in the special @{term:def:base-scheme/fiber}, constructs a @{term:def:kulikov-model/semistable} modification with trivial @{term:def:canonical-bundle/canonical-class} on the total space. Main theorem, proof in §6.

## PS20

Chris Peters, Hans Sterk. “On K3 Double Planes Covering @{term:def:enriques-surface/enriques-surfaces-2}” (2020). [@PS20] [Open in Zotero](zotero://select/library/items/R7C9C75I).

- [§2.2, PDF p. 6](<file:///home/dzack/Zotero/storage/JUN7Z2SD/local-write-api-1781873239211-R7C9C75I.pdf#page=6>) — Computes the integral @{term:def:endomorphism-monoid/involution} invariants $(t_+,t_-,t_{\rm sw})$ on the K3 @{term:def:lattice/lattice} for the Enriques, Nikulin and del Pezzo @{term:def:endomorphism-monoid/involutions}. The triples are $(0,2,10)$, $(6,0,8)$ and $(0,14,4)$, respectively.
- [§2.4, PDF p. 7](<file:///home/dzack/Zotero/storage/JUN7Z2SD/local-write-api-1781873239211-R7C9C75I.pdf#page=7>) — A @{term:def:nodal-curve/nodal-curve} on an @{term:def:enriques-surface} lifts to two disjoint @{term:def:nodal-curve/nodal-curves} on its K3 cover.
- [Cor. 3.7, PDF p. 14](<file:///home/dzack/Zotero/storage/JUN7Z2SD/local-write-api-1781873239211-R7C9C75I.pdf#page=14>) — Three surface @{term:def:endomorphism-monoid/involutions} and their @{term:def:lattice/lattice} isometries.
- Lifts the standard Cremona @{term:def:endomorphism-monoid/involution} to a fixed-point-free @{term:def:endomorphism-monoid/involution} of the resolved double plane for the invariant sextics in Thm. 1. The resulting nine-parameter family has general member a general @{term:def:nodal-enriques-surface}.

## Sca87

Francesco Scattone. “On the compactification of moduli spaces for algebraic @{term:def:k3-surface/k3-surfaces}” (1987). [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).

- [§2.1, PDF p. 24](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=24>) — Describes the boundary strata for degree-$2k$ K3 @{term:def:period-map/periods} in terms of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and planes for the polarized @{term:def:lattice/lattice}.
- [Thm. 4.0.1, PDF p. 70](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=70>) — For @{term:def:saturation/primitive} @{term:def:numerical-polarization/polarization} of @{term:def:numerical-polarization/degree} $2k$, writes $k=\tilde kN^2$ with $\tilde k$ squarefree and obtains $\lfloor(N+2)/2\rfloor$ zero-cusps.
- [Lemmas 4.1.1–4.1.2, PDF p. 71](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=71>) — If $L$ contains $U$, every @{term:def:discriminant/isotropic-class} of $A_L$ lifts to $v/\operatorname{div}(v)+L$ for a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$. If $L$ contains $2U$, the class determines the @{term:def:group-orbit/orbit} under the elementary isometry @{term:def:group/group}.
- [Prop. 4.1.3, PDF p. 72](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=72>) — If $L$ contains $2U$ and $\Gamma$ contains the elementary isometries, classifies $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:discriminant/isotropic} lines by @{term:def:discriminant/isotropic} elements of $A_L$ modulo $\{\pm1\}\operatorname{im}(\Gamma\to O(A_L))$.
- [Theorems 5.0.2–5.0.3, PDF p. 80](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=80>) — For squarefree $k$, identifies the boundary curves of the full $O_-(L_k)$ quotient with the isometry classes of the boundary genus $G(k)$; treats the general @{term:def:group-orbit/orbit} count separately.
- [Lem. 5.1.3, PDF p. 83](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=83>) — For a plane of type $e$ in $L_k$, computes the discriminant form of $E^\perp/E$ as that of $\langle-2k/e^2\rangle$.
- [Lem. 5.2.1, PDF p. 84](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=84>) — When $\gcd(e,2k/e^2)=1$, gives a @{term:def:based-module} adapted to $E\subset E^\perp\subset L_k$ and a block Gram matrix in that @{term:def:based-module}.
- [Prop. 5.4.7, PDF p. 93](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=93>) — For planes of type $e=1$, proves that $E\mapsto E^\perp/E$ induces a bijection from $O(L_k)$-orbits to classes in $G(k)$.
- [Prop. 5.5.3, PDF p. 96](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=96>) — For a plane of type $e$ with $\gcd(e,2k/e^2)=1$, computes the induced action of the @{term:conv:stable-subgroup/stable} @{term:def:lattice-isometries/orthogonal} @{term:def:group-orbit/stabilizer} on the plane as $\Gamma^1(e)$. Its boundary curve is $Y_1(e)$.
- §6.3, Figures 6.3.1–6.3.2, dissertation microfilm printed p. 101 (PDF p. 116) — Distinguishes the square-$-2$ and full integral-reflection @{term:def:group/groups} of the quartic cusp @{term:def:lattice/lattice}. The asserted six-root finite-volume completion must be compared with the actual @{term:def:group/group} intended by AEGS Remark 3.15; @qst:scattone-quartic-reflection-comparison records the [exact]{.other-sense} unresolved [comparison]{.other-sense}. These page locators refer to the attached dissertation version, not the pagination of the published memoir.
- Works out the Baily–Borel compactifications in @{term:def:numerical-polarization/degrees} two and four. In each case one cusp point lies on all boundary curves; the curves are indexed by isometry classes in the boundary-lattice genus. §6, applying Thms. 4.0.1 and 5.0.2.

## SH23

Mathieu Dutour Sikirić, Klaus Hulek. “Moduli of polarized @{term:def:enriques-surface/enriques-surfaces} – Computational Aspects” (2023). [@SH23] [Open in Zotero](zotero://select/library/items/XTGTS8ZT).

- [§3.6, PDF p. 22](<file:///home/dzack/Zotero/storage/ZQ6EXCC6/%5BSikiri%C4%87%202023%5D%20Moduli%20of%20polarized%20Enriques%20surfaces%20%E2%80%93%20computational%20aspects.pdf#page=22>) — @{term:def:signature-two-tits-building} = @{term:def:isotropic-subspace/isotropic} line–plane incidence.
- [§3.7.1, PDF p. 23](<file:///home/dzack/Zotero/storage/ZQ6EXCC6/%5BSikiri%C4%87%202023%5D%20Moduli%20of%20polarized%20Enriques%20surfaces%20%E2%80%93%20computational%20aspects.pdf#page=23>) — A finite orthogonal-group quotient reduces degree-two cusp-orbit splitting to double cosets.
- [§4, PDF p. 26](<file:///home/dzack/Zotero/storage/ZQ6EXCC6/%5BSikiri%C4%87%202023%5D%20Moduli%20of%20polarized%20Enriques%20surfaces%20%E2%80%93%20computational%20aspects.pdf#page=26>) — Compute $O(A)$, form [equivalence]{.other-sense}, and fixed-norm vector @{term:def:group-orbit/orbits}.
- Tabulates, for each @{term:def:numerical-polarization/polarization} @{term:def:group/group} $\Gamma_h$, the @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, planes, and incident flags, together with the smallest realizing [degree]{.other-sense}. Table 1.

## Ste91

Hans Sterk. “Compactifications of the @{term:def:hsd-period-domain/initial-period} space of @{term:def:enriques-surface/enriques-surfaces}. I” (1991). [@Ste91] [Open in Zotero](zotero://select/library/items/SW47ULJ5).

- [§3, PDF p. 8](<file:///home/dzack/Zotero/storage/USRNMNIP/%5BSterk%201991%5D%20Compactifications%20of%20the%20period%20space%20of%20Enriques%20surfaces.%20I.pdf#page=8>) — $(-2)$-root hyperplanes give one @{term:def:group-orbit/orbit} and an @{term:def:irreducible-closed-subset/irreducible} divisor.
- [§4.2, PDF p. 15](<file:///home/dzack/Zotero/storage/USRNMNIP/%5BSterk%201991%5D%20Compactifications%20of%20the%20period%20space%20of%20Enriques%20surfaces.%20I.pdf#page=15>) — @{term:def:hsd-boundary-component/initial-boundary-components} from @{term:def:hsd-parabolic-subgroup/rational-parabolic} subgroups.
- [§4.3, PDF p. 17](<file:///home/dzack/Zotero/storage/USRNMNIP/%5BSterk%201991%5D%20Compactifications%20of%20the%20period%20space%20of%20Enriques%20surfaces.%20I.pdf#page=17>) — One-cusps = @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes.
- Lists representatives of the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines in Prop. 4.2.3; Rem. 4.2.4 counts five cusps. §5 matches the @{term:def:period-map/period} boundary with Shah's @{term:def:projective-variety/projective} degenerations.

## Vin72

È. B. Vinberg. “The @{term:def:group/groups} of Units of certain Quadratic forms” (1972). [@Vin72] [Open in Zotero](zotero://select/library/items/73KFL5DK).

- [§2, PDF p. 7](<file:///home/dzack/Zotero/storage/V5ABHR58/local-write-api-1782642386837-GroupsUnits.pdf#page=7>) — Recovers a discrete @{term:def:hyperbolic-model/hyperbolic} @{term:def:reflection/reflection-group} from a fundamental polyhedron and the @{term:def:reflection-in-a-vector/reflections} in its @{term:not:coxeter-polytope-faces/walls}.
- [§3, PDF p. 11](<file:///home/dzack/Zotero/storage/V5ABHR58/local-write-api-1782642386837-GroupsUnits.pdf#page=11>) — Constructs the subgroup generated by all @{term:def:reflection-in-a-vector/reflections} inside a given discrete @{term:def:group/group} and determines its fundamental polyhedron.
- Gives the algorithm for the fundamental polyhedron of the @{term:def:reflection-in-a-vector/reflection} subgroup in §3.2, then applies it to the unit @{term:def:group/groups} of quadratic forms (1) and (3) in §4. Tables 4–7 record the outputs.

## Vin85

È. B. Vinberg. “@{term:def:definiteness/initial-hyperbolic} @{term:def:group/groups} of @{term:def:reflection-in-a-vector/reflections}” (1985). [@Vin85] [Open in Zotero](zotero://select/library/items/PRDFGNMI).

- [PDF p. 17](<file:///home/dzack/Zotero/storage/F8KDYEYJ/Vinberg%20-%201985%20-%20Hyperbolic%20groups%20of%20reflections.pdf#page=17>) — Ch. I, Thm. 3.1 recovers the faces of an acute-angled @{term:def:hyperbolic-polyhedron/hyperbolic-polytope} from its Gram matrix $G$. @{term:def:facet-maximal-face/initial-facets} indexed by $J$ meet in a face of codimension $\lvert J\rvert$ precisely when $G_J$ is @{term:def:definiteness/positive-definite}.
- [PDF p. 25](<file:///home/dzack/Zotero/storage/F8KDYEYJ/Vinberg%20-%201985%20-%20Hyperbolic%20groups%20of%20reflections.pdf#page=25>) — Ch. I, Thm. 4.1 tests the critical subsets of the Gram matrix for boundedness. Finite volume allows a further case in which the critical @{term:def:hsd-parabolic-subgroup/parabolic} submatrix extends as a direct summand of a @{term:def:hsd-parabolic-subgroup/parabolic} submatrix of @{term:def:rank-of-free-module/rank} $n-1$, giving an ideal vertex in dimension $n$.
- Ch. I, Thm. 2.1 constructs the @{term:def:hyperbolic-polyhedron/hyperbolic-polytope} from an indecomposable @{term:def:form-axioms/symmetric} Gram matrix of @{term:def:signature} $(n,1)$ with unit diagonal and nonpositive off-diagonal entries, and proves uniqueness up to isometry.

## YZZ25

Chenglong Yu, Zhiwei Zheng, Yiming Zhong. *Moduli spaces of sextic curves with simple singularities and their compactifications* (2025). [@YZZ25] [Open in Zotero](zotero://select/library/items/AHHQ9LS5).

- [§2, PDF p. 4](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=4>) — Generic Picard @{term:def:lattice/lattice} = @{term:def:saturation/primitive} hull of @{term:def:numerical-polarization/polarization} and roots.
- [§2.3, PDF p. 6](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=6>) — Resolving the double cover of a plane sextic with ADE singularities gives a smooth @{term:def:k3-surface/k3-surface}.
- [Cor. 3.9, PDF p. 11](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=11>) — The generic K3 cover of a sextic of type $T$ has Picard @{term:def:lattice/lattice} $P_F$.
- [§5.1, PDF p. 15](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=15>) — The branch components enter the calculation of the invariant cohomology @{term:def:lattice/lattice} of a double cover.
- [§7.1, PDF p. 26](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=26>) — A sextic [split]{.other-sense} into a smooth quintic and a line gives a five-node period-map example.
- For a fixed ADE singularity type of plane sextics, proves that the occult @{term:def:period-map/period-map} identifies the moduli space with an arrangement complement and extends to an @{term:def:isomorphism-of-objects/isomorphism} of the GIT and arrangement compactifications. Thm. 1.1.

## Zan20

Aline Zanardini. *Explicit constructions of Halphen Pencils* (2020). [@Zan20] [Open in Zotero](zotero://select/library/items/ITQLJ6QL).

- [§3.1, PDF p. 7](<file:///home/dzack/Zotero/storage/SMAI4P9V/%5BZanardini%202020%5D%20Explicit%20constructions%20of%20Halphen%20pencils.pdf#page=7>) — Describes an index-$m$ pencil by degree-$3m$ plane curves and the nine @{term:def:base-point-linear-system/base-points} of multiplicity $m$, allowing infinitely near points.
- [Thm. 5.17, PDF p. 25](<file:///home/dzack/Zotero/storage/SMAI4P9V/%5BZanardini%202020%5D%20Explicit%20constructions%20of%20Halphen%20pencils.pdf#page=25>) — Lists twelve possibilities for the plane sextic $B$ in an index-two Halphen pencil when its corresponding nonmultiple @{term:def:base-scheme/fiber} has type $\mathrm{IV}^*$.
- Constructs examples realizing the twelve plane configurations for an $\mathrm{IV}^*$ @{term:def:base-scheme/fiber} in an index-two pencil; they range from a double conic plus a conic to a triple line plus a cubic. §7, Exs. 7.33–7.44.

## Zan23

Aline Zanardini. “Stability of Pencils of plane Sextics and Halphen Pencils of @{term:def:halphen-surface-index/initial-index} two” (2023). [@Zan23] [Open in Zotero](zotero://select/library/items/TQLWSKLG).

- [§2, PDF p. 3](<file:///home/dzack/Zotero/storage/5ERJNJUQ/%5BZanardini%202023%5D%20Stability%20of%20pencils%20of%20plane%20sextics%20and%20Halphen%20pencils%20of%20index%20two.pdf#page=3>) — Applies the numerical criterion to a pencil via the Plücker coordinates of its two sextic generators.
- [Prop. 4.9, PDF p. 14](<file:///home/dzack/Zotero/storage/5ERJNJUQ/%5BZanardini%202023%5D%20Stability%20of%20pencils%20of%20plane%20sextics%20and%20Halphen%20pencils%20of%20index%20two.pdf#page=14>) — Prop. 4.9 proves that if the index-two Halphen pencil fails to be GIT [stable]{.other-sense}, its @{term:def:halphen-surface-index} has a nonreduced @{term:def:base-scheme/fiber}. From $\operatorname{lct}(\mathbf P^2,2C)=1/2$, Lem. 4.5 gives a member $B$ with $\operatorname{lct}(\mathbf P^2,B)\le1/2$. Lem. 4.1(i) then gives a nonreduced @{term:def:base-scheme/fiber}.
- Gives separate GIT stability criteria for index-two pencils according as the cubic of the double member is smooth or singular. Thms. 1.4–1.5 express the criteria in terms of the @{term:def:base-scheme/fiber} types and simultaneous destabilization of the plane members.

## The literature tree behind AEGS {#sec-coble-literature-tree}

The root of this tree is the identification of the normalized
stable-pair compactification of numerically degree-two polarized
@{term:def:enriques-surface/enriques-surfaces} in [@AEGS25, Theorem 5.9]. Its construction joins
@{term:def:period-map/periods}, integral-affine geometry, equivariant degenerations, and
@{term:def:recognizable-divisor/recognizable-divisors}.

- Objects, markings, and @{term:def:period-map/period} quotients (@sec-coble-literature-objects).
  AEGS §2 uses the Enriques @{term:def:period-map/period} and @{term:def:numerical-polarization/polarization} framework of
  [@Ste91; @GH15]. The later [@AE25] supplies the corrected
  lattice-quasipolarized and ADE stack constructions needed when
  interpreting quotient presentations.
- **[Integral-affine and equivariant models](#sec-coble-literature-affine).**
  AEGS §4 uses the @{term:not:hyperbolic-polytope-setting/mirror} and @{term:def:endomorphism-monoid/involution} construction of [@AE22, §§6--8]
  and the degree-two construction of [@AET23, §6].
  - The singularity and divisor data are developed in [@ABE22, §5];
    Symington surgery comes from [@Sym03], with algebraic realization
    and monodromy [comparisons]{.other-sense} in [@Eng18; @EF21].
  - The underlying Kulikov and @{term:def:coble-divisor-model/divisor-models} use [@Kul77; @PP81;
    @She83; @FS86], through [@AE23, §§3--4] and
    [@AET23, §3]. Their Enriques quotients are the
    dlt and @{term:def:dlt-model/half-divisor-models} (@sec-divisor-dlt-models).
- @{term:def:ksba-compactification/initial-stable} combinatorial types and @{term:def:semitoroidal-compactification/semifans} (@sec-coble-literature-semifans).
  AEGS §4.1 invokes recognizability from [@AEH24] and the
  compactification and combinatorial-type theorems of [@AE23].
  - The @{term:def:hsd-arithmetic-subgroup/arithmetic} compactification is the type-IV construction of
    [@Loo02]. The explicit @{term:def:refinement-coarsening-of-fan/coarsening} of Coxeter chambers uses
    [@AE22, §9] and AEGS §5.
  - The [local component models](#sec-coble-literature-components)
    in AEGS §§6--7 use [@AT17], building on the index-two surface
    geometry of [@AN06].
- @{term:def:period-map/initial-periods}, gluings, and geometric monodromy (@sec-coble-literature-pairs).
  The anticanonical component pairs are governed by [@GHK12; @Fri15];
  their @{term:def:toric-model-anticanonical/toric-models} also enter [@GHK15]. These [sources]{.other-sense} separate
  lattice-admissible isometries, geometric monodromy, marked moduli,
  and family @{term:def:isomorphism-of-objects/isomorphisms}.
- **[Foundations and adjacent Alexeev developments](#sec-coble-literature-foundations).**
  Stable-pair foundations run through [@Ale94; @Ale96; @Ale08].
  The related semiabelian, cover, polarizing-divisor, higher-order
  automorphism, and log Calabi--Yau constructions are recorded below
  with their own hypotheses [@Ale02; @AP12; @AP13; @AE23a; @ADH24;
  @AAB24a]. They provide additional methods and [comparisons]{.other-sense}, rather
  than unnamed replacements for the AEGS construction.

### Source versions and theorem numbers

The annotations use the published AEGS numbering. For the following
papers, the numbered statements were checked in the indicated
versions. A citation number inside an older paper need not agree with
the current [source]{.other-sense}.

| [Source]{.other-sense} | Version used for locators | Relevant distinction |
|---|---|---|
| [@AEGS25] | Published Nagoya Mathematical Journal article, 2025 | The proof of Theorem 5.9 includes recovery of the Type II [elliptic]{.other-sense} $j$-invariant; this paragraph is absent from 2312.03638v2. |
| [@AE23] | 2101.12186v3 | The intermediate-compactification theorem is Theorem 5.14; older references to Theorem 7.18 refer to an earlier numbering. |
| [@AET23] | 1903.09742v3 | Extension to divisor and @{term:def:ksba-compactification/stable} models is Theorem 3.14; AEGS cites an earlier Theorem 3.12. |
| [@AE22] | 2208.10383v2 | Construction 6.16 is the Symington construction; Theorems 7.4 and 8.3 supply the equivariant @{term:not:hyperbolic-polytope-setting/mirror} and Kulikov constructions. |
| [@AEH24] | arXiv:2110.13834v1 for the bibliography's PDF locators; author manuscript dated 13 September 2022 for the fixed-$j$ proof | Fixed-curve recognizability is v1 Theorem 3.24, p. 12, and author-manuscript Theorem 3.26, p. 15. The general semitoroidal theorem is respectively Theorem 3.23, p. 11, and Theorem 3.24, p. 13. The fixed-$j$ proof also uses author-manuscript Definition 3.7, p. 9. |
| [@EF21] | 1609.08031v2 | The almost-toric existence statement is Theorem 5.4, cited with the earlier number 5.3 in AE22. |
| [@ABE22] | 2002.07127v5 | Definitions 5.9--5.11 retain local singularity data; Definitions 5.17--5.21 specify divisors and compatible triangulations. |
| [@AE25] | 2505.22557v4 | The correction in [@AE25, Remark 5.11] concerns the stack assertion in [@AE23, Theorem 2.11]. |

In this bibliography, `Loo02` is *Compactifications defined by
arrangements II*, the type-IV paper. `Loo03` is the different first
paper on ball quotients. The keys `AT17`, `Ale22`, and `AAB24a` retain
their preprint-year form; the annotations identify the work by title
and mathematical content.

## Objects and period presentations {#sec-coble-literature-objects}

Enriques @{term:def:numerical-polarization/polarizations} and @{term:def:period-map/periods}. Gritsenko--Hulek,
“Moduli of polarized @{term:def:enriques-surface/enriques-surfaces}”, distinguishes @{term:def:numerical-polarization/polarizations}
from @{term:def:numerical-polarization/numerical-polarizations-2} and constructs the corresponding
@{term:def:hsd-arithmetic-subgroup/arithmetic} quotients [@GH15, §§2--3]. Sterk supplies the @{term:def:hsd-boundary-component/boundary-components} and @{term:def:hsd-arithmetic-subgroup/arithmetic} cusp analysis [@Ste91, §§3--4]. Together
with AEGS §2, these feed the
[moduli construction](#sec-moduli-construction),
[quotient presentations](#sec-quotient-stack-presentations), and
[Enriques--Coble correspondence](#sec-enriques-coble-correspondence).

**Lattice-polarized K3 stacks.** Alexeev--Engel,
“On lattice-polarized @{term:def:k3-surface/k3-surfaces}”, treats the small-cone dependence
of quasipolarized families, the marked and unmarked moduli stacks,
and the ADE contraction [@AE25, Propositions 4.17--4.18, Definition
4.21, and Theorem 4.22]. The separated ADE stack uses the modified
Weyl-group quotient of Theorem 5.5; @{term:not:coxeter-polytope-faces} @{term:def:numerical-polarization/polarizations} require the
partial-resolution data of Definition 5.8 and Theorem 5.9. Remark
5.11 expressly corrects the earlier stack claim in “Compact moduli of
@{term:def:k3-surface/k3-surfaces}”. This is the [source]{.other-sense} for distinguishing a coarse [domain]{.other-sense}
quotient from the stack that carries the @{term:def:classifying-object/universal-family}; see
K3 @{term:def:period-map/periods} and monodromy (@sec-k3-periods-monodromy) and
@{term:def:marked-coble-cover/marked-coble-covers} (@sec-marked-coble-period).

## Integral-affine geometry and equivariant degeneration {#sec-coble-literature-affine}

**Symplectic surgery.** Symington, *Four dimensions from two in
symplectic topology*, develops almost-toric fibrations, affine and
topological monodromy, and @{term:def:nodal-curve/nodal} slides and trades [@Sym03, §§2, 4--6].
These operations construct a @term:def:symington_polytope from a
@{term:def:toric-model-anticanonical}. The book's
[affine atlases](#sec-affine-atlases) and
[surgeries](#sec-integral-affine-surgeries) precede the
[chosen toric-model construction](#sec-symington-polytopes).

**Passage to algebraic degenerations.** Engel,
*Looijenga's conjecture via integral-affine geometry*, identifies the
@{term:def:ias-pseudofan} and dual-complex structures and translates internal
blow-ups and node smoothings into affine surgeries
[@Eng18, Proposition 3.10 and Propositions 3.12--3.13].
Engel--Friedman, *Smoothings and rational double point adjacencies for
cusp singularities*, compares the symplectic class with the monodromy
invariant and proves realization results under the generic-ample-cone
hypotheses [@EF21, Proposition 3.14 and Theorems 5.4 and 5.9]. These
are the algebraic inputs to the
[Type III construction](#sec-type-iii-ias) and
[monodromy [comparison]{.other-sense}](#sec-ias-monodromy-volume).

The local data carried by the @{term:def:path-connectedness/sphere}. Alexeev--Brunyate--Engel,
“Compactifications of moduli of [elliptic]{.other-sense} @{term:def:k3-surface/k3-surfaces}: @{term:def:ksba-compactification/stable-pair} and
toroidal”, defines the refined singularity datum, the polarized
integral-affine @{term:def:singular-integral-affine-surface/sphere}, and its realization up to topologically
trivial deformation [@ABE22, Definitions 5.9--5.11 and Theorem 5.16].
An @{term:def:integral-affine-divisor} includes line bundles on local component
models; the weighted-graph description simplifies only in the
specified generic situation [@ABE22, Definitions 5.17--5.21 and
Remark 5.20]. The corresponding definitions are in
[Singularities and divisor data](#sec-ias-singularities-divisors).

**The degree-two construction.** Alexeev--Engel--Thompson,
“@{term:def:ksba-compactification/initial-stable-pair} compactification of moduli of @{term:def:k3-surface/k3-surfaces} of @{term:def:numerical-polarization/degree} 2”,
constructs the @{term:def:path-connectedness/spheres}, singularity collisions, @{term:def:numerical-polarization/polarizations}, and
Type II limits in §§6A--6G. Theorem 2.43 compares visible classes and
monodromy, Theorems 6.27 and 6.29 control the monodromy calculation
and nongeneric collisions, and Theorem 6.35 supplies the realization
of degenerations after @{term:def:base-scheme/base-change} (see [@AET23]). These results connect
[monodromy](#sec-ias-monodromy-volume) to the
@{term:def:ksba-compactification/stable} models (@sec-ksba).

@{term:def:endomorphism-monoid/initial-involutions} and pumpkin models. Alexeev--Engel,
“Compactifications of moduli spaces of @{term:def:k3-surface/k3-surfaces} with a
nonsymplectic @{term:def:endomorphism-monoid/involution}”, constructs the @{term:not:hyperbolic-polytope-setting/mirror} @{term:def:singular-integral-affine-surface/spheres} from
@{term:def:symington_polytope/symington-polytopes}, relates @{term:def:nodal-curve/nodal} slides to modifications, and
builds equivariant @{term:def:kulikov-model/kulikov-models} (see [@AE22, Construction 6.16, Theorem
7.4, and Theorem 8.3]). Definition 9.8, Figure 15, and Theorem 9.9
organize the pumpkin and smashed-pumpkin @{term:def:ksba-compactification/stable} models. The book
uses this branch in the
[mirror-lattice and half-twist discussion](#sec-mirror-lattices-half-twist)
and nonsymplectic K3 @{term:def:ksba-compactification/stable} models (@sec-nonsymplectic-k3-models).

**The Enriques quotient.** AEGS Theorem 4.6 extends the second
@{term:def:endomorphism-monoid/involution} on the general @{term:def:coble-divisor-model}; Definition 4.7 forms the
dlt and half-divisor quotients. Proposition 4.8 proves the required
singularity and positivity properties, and Corollary 4.9 takes the
@{term:def:ksba-compactification/stable} contraction [@AEGS25]. The regularity issue on nongeneric
models is treated in Remark 4.11. This is the construction used in
@{term:def:coble-divisor-model/initial-divisor-models} and dlt degenerations (@sec-divisor-dlt-models).

## Recognizability, hyperbolic regions, and KSBA strata {#sec-coble-literature-semifans}

**The general compactification theorem.** Alexeev--Engel,
“Compact moduli of @{term:def:k3-surface/k3-surfaces}”, defines a [canonical]{.other-sense} choice of @{term:def:numerical-polarization/polarizing} divisor on a
polarized moduli problem and its recognizability under degeneration
[@AE23, Definitions 6.1--6.2]. Theorem 8.11 and Corollary 8.13 connect
recognizability to @{term:def:ksba-compactification/stable} combinatorial type; Theorem 9.3 recovers
@{term:def:semitoroidal-compactification/semifan} regions from that type. Definition 8.12 specifies the type in
terms of resolved component pairs and singular-strata incidence.
Theorem 9.12 describes the @{term:def:hsd-period-domain/period} quotients of polarized ADE component
triples, and Remark 9.15 records the remaining component and [gluing data]{.other-sense}. Thus the regions of
monodromy space [index]{.other-sense} geometric strata while gluing and @{term:def:period-map/period}
parameters describe points within them; see
@thm:ia-data-verdict and
Toroidal and @{term:def:semitoroidal-compactification/semitoroidal-compactifications} (@sec-toroidal-and-semitoroidal).

The @{term:def:recognizable-divisor} used for @{term:def:endomorphism-monoid/involutions}.
Alexeev--Engel--Han, “Compact moduli of @{term:def:k3-surface/k3-surfaces} with a
nonsymplectic automorphism”, proves recognizability for the fixed
curve of genus at least two [@AEH24, Theorem 3.24, arXiv:2110.13834v1, p. 12; Theorem 3.26, author manuscript dated 13 September 2022, p. 15]. Its quotient-pair
construction appears in §4. The genus hypothesis is part of the
result; applying it to a rational fixed curve would require a
separate argument. This is a specific input to AEGS §4.1 and to the
[Coble polarizing-divisor problem](#sec-coble-polarizing-divisors).

@{term:def:hsd-arithmetic-subgroup/initial-arithmetic} and the final [comparison]{.other-sense}. Looijenga,
*Compactifications defined by arrangements II*, develops the
semitoric type-IV construction [@Loo02, §6, Lemma 6.6, and Theorem
6.7]. AEGS §5 determines the relevant @{term:def:refinement-coarsening-of-fan/coarsening} of the folded
Coxeter decomposition. The proof of its Theorem 5.9 uses recovery of
the Type II [elliptic]{.other-sense} parameter and the @{term:def:ksba-compactification/stable} component geometry to
exclude an additional @{term:def:refinement-coarsening-of-fan/coarsening} (see [@AEGS25]). The
[KSBA discussion](#sec-ksba) uses this [comparison]{.other-sense} after the models
have been constructed.

## Component surfaces and reflection data {#sec-coble-literature-components}

**Index-two surface geometry.** Alexeev--Nikulin,
“Del Pezzo and @{term:def:k3-surface/k3-surfaces}”, develops the index-at-most-two log del
Pezzo classification through K3 covers, @{term:def:endomorphism-monoid/involution} @{term:def:lattice/lattices}, and
@{term:def:reflection-in-a-vector/reflection} data [@AN06]. Alexeev's “@{term:def:reflective-lattice/initial-reflective} @{term:def:definiteness/hyperbolic}
2-elementary @{term:def:lattice/lattices}, @{term:def:k3-surface/k3-surfaces} and hyperkähler varieties”
provides the reflective-lattice and Coxeter-diagram classification
[@Ale22]. These feed
@{term:def:reflective-lattice/reflective} two-elementary @{term:def:lattice/lattices} (@sec-reflective-two-elementary)
and K3 covers and @{term:def:endomorphism-monoid/involutions} (@sec-k3-covers-involutions).

Local @{term:def:ksba-compactification/stable-pairs}. Alexeev--Thompson, “@{term:def:ade-surfaces/ade-surfaces} and their
moduli”, classifies the specified log @{term:def:mmp-singularities/canonical}, non-klt index-at-most-two
log del Pezzo pairs and develops their stable-pair moduli
[@AT17, Theorem A and §6]. The named ADE shapes carry boundary and
branch data; the name does not designate every surface with ADE
singularities. AEGS §6 uses these pairs and their quotients to give
its component dictionary. This branch is developed in
[ADE and folded components](#sec-abcde-surfaces), then assembled in
nonsymplectic K3 @{term:def:ksba-compactification/stable} models (@sec-nonsymplectic-k3-models).

## Anticanonical pairs, families, and monodromy {#sec-coble-literature-pairs}

@{term:def:toric-model-anticanonical/initial-toric-models} and [mirrors]{.other-sense}. Gross--Hacking--Keel,
*[Mirror]{.other-sense} symmetry for log Calabi--Yau surfaces I*, supplies @{term:def:toric-model-anticanonical/toric-models} of @{term:def:anticanonical-pair/anticanonical-pairs} after corner blow-ups
[@GHK15, Proposition 1.3]. Their *Moduli of surfaces with an
anti-canonical cycle* treats @{term:def:period-map/periods}, Torelli, and marked moduli
[@GHK12, Theorems 1.8 and 6.1]. These explain the component and
gluing parameters that remain after an affine @{term:def:singular-integral-affine-surface/sphere} has been
chosen; see [Gluing and triangulation](#sec-ias-gluing).

@{term:def:lattice/initial-lattice} admissibility versus geometric monodromy. In [@GHK12],
Definition 4.2 defines the admissible @{term:def:group/group} using @{term:def:lattice/lattice} and @{term:def:closed-cone/cone}
data. Theorem 5.15 proves both the containment of family monodromy
in that @{term:def:group/group} and its realization as the monodromy of an analytic
family with smooth @{term:def:base-scheme/base}. Theorem 6.1 separately describes marked,
unmarked, and rigidified moduli presentations. These are distinct
statements with geometric hypotheses. Their role here is a model
for the [comparisons]{.other-sense} required in
[global monodromy constraints](#sec-global-monodromy-constraints);
they do not identify a Coble @{term:def:transport-and-monodromy/monodromy-group} without a Coble-specific
argument.

**Fiberwise and relative Torelli.** Friedman, “On the geometry of
@{term:def:anticanonical-pair/anticanonical-pairs}”, develops @{term:def:period-map/periods}, @{term:def:ample-cone/ample-cones}, roots, and
Torelli in §§3--8 [@Fri15]. Theorem 8.13 describes the nonseparated
marked moduli space. The discussion preceding Corollary 8.16
explains how [twists]{.other-sense} by principal automorphism-kernel bundles can
obstruct a family @{term:def:isomorphism-of-objects/isomorphism} [even]{.other-sense} when the fiberwise Torelli data
agree; Corollary 8.16 gives the rigidified family statement under
its hypotheses. These distinctions enter
[cohomology of families](#sec-cohomology-of-families-monodromy) and
[quotient-stack presentations](#sec-quotient-stack-presentations).

## Stable-pair foundations and related Alexeev constructions {#sec-coble-literature-foundations}

| Work | Mathematical content and relation to this project |
|---|---|
| Alexeev, *Boundedness and $K^2$ for log surfaces* [@Ale94] | Boundedness results for log surfaces; part of the foundation for algebraic stable-pair moduli. |
| Alexeev, “Log @{term:def:mmp-singularities/canonical} singularities and [complete]{.other-sense} moduli of @{term:def:ksba-compactification/stable-pairs}” [@Ale96], and “Limits of @{term:def:ksba-compactification/stable-pairs}” [@Ale08] | Stable-pair moduli and limiting-pair constructions, underlying the [KSBA setup](#sec-ksba). |
| Alexeev, “[Complete]{.other-sense} moduli in the presence of semiabelian @{term:def:group-orbit}” [@Ale02] | [Complete]{.other-sense} moduli of varieties with semiabelian action; a related toric and semiabelic compactification framework. |
| Alexeev--Pardini, *Non-normal abelian covers* [@AP12] | Cover data and singularities for nonnormal covers; relevant to extending [cover constructions](#sec-k3-covers-involutions) across the boundary. |
| Alexeev--Pardini, *On the existence of ramified abelian covers* [@AP13] | Existence conditions for prescribed ramification data; use the corrected version 1210.6174v3. This supplies a cover-existence input, with family descent still a separate [comparison]{.other-sense}. |
| Alexeev--Engel, “The flex divisor of a @{term:def:k3-surface/k3-surface}” [@AE23a] | A geometric construction of a canonically chosen @{term:def:numerical-polarization/polarizing} divisor on @{term:def:k3-surface/k3-surfaces}, relevant to the choice of @{term:def:numerical-polarization/polarizing} divisor (@sec-coble-polarizing-divisors). |
| Alexeev--Deopurkar--Han, “Compactifications of moduli spaces of @{term:def:k3-surface/k3-surfaces} with a higher-order nonsymplectic automorphism” [@ADH24] | An extension to higher-order automorphisms, alongside the @{term:def:endomorphism-monoid/involution} branch developed here. |
| Alexeev--Argüz--Bousseau, “The KSBA moduli space of @{term:def:ksba-compactification/stable} log Calabi--Yau surfaces” [@AAB24a] | @{term:def:symington_polytope/symington-polytopes}, open @{term:def:kulikov-model/kulikov-models}, @{term:not:hyperbolic-polytope-setting/mirror} families, and the secondary-fan construction; Theorem 8.13 gives the toric finite-cover result in the setting of the paper. |

For the last row, §1.1 of version 2402.15117v3 assumes a [maximal]{.other-sense}
log @{term:def:index-of-calabi-yau-pair/calabi-yau-pair} with reduced, nonempty singular
anticanonical boundary $D$ and an @{term:def:ample-line-bundle/ample-line-bundle} $L$; its @{term:def:ksba-compactification/stable-pairs} have boundary $D+\epsilon C$ with $C\in|L|$. A proposed Coble
pair with fractional boundary $\tfrac12 C$ does not satisfy that
stated hypothesis. An application therefore requires a [comparison]{.other-sense} with that pair type [@AAB24a, §1.1 and Theorem 8.13].

## Application to the Coble comparisons {#sec-coble-literature-coble-comparisons}

The [research goals](#sec-coble-goals-and-dependencies) begin with the
objects and their @{term:def:cells/morphisms}: the family-theoretic Coble stack, the
cover-with-involution stack, the contracted quotient surfaces, and
their @{term:def:numerical-polarization/polarization} data. The literature branches above supply inputs
to these [comparisons]{.other-sense} in the following order.

1. The [moduli functor](#sec-coble-moduli-functor) and
   marked-cover @{term:def:period-map/period} construction (@sec-marked-coble-period)
   specify the objects before a quotient denominator is identified.
   The AE25 and GHK distinctions above separate the stack, its coarse
   quotient, the @{term:def:hsd-arithmetic-subgroup/arithmetic} candidate, and geometric monodromy.
2. A @{term:def:numerical-polarization/polarizing} divisor (@sec-coble-polarizing-divisors) is chosen on
   that fixed moduli problem. A [canonical]{.other-sense} choice of @{term:def:numerical-polarization/polarizing} divisor in the sense of
   [@AE23, Definition 6.1] is attached to polarized objects; this
   does not impose invariance under every automorphism of an
   unpolarized surface.
3. The [integral-affine construction](#sec-ias-degenerations)
   uses the resulting [mirror]{.other-sense} @{term:def:lattice/lattice}, chamber, and divisor data to
   build components and gluings. Equivariance and the @{term:def:period-map/period} condition
   enter the [dlt quotient](#sec-divisor-dlt-models), before its @{term:def:ksba-compactification/stable}
   contraction.
4. The [compactification [comparison]{.other-sense}](#sec-toroidal-and-semitoroidal)
   identifies which regions of monodromy space have constant @{term:def:ksba-compactification/stable}
   type and then compares their moduli strata. A @{term:def:lattice/lattice} calculation
   contributes to this argument through a specified @{term:def:group/group}, chamber,
   realization, or stratum [comparison]{.other-sense}.

- []{#sec-coble-bibliography-geometry}Coble geometry and moduli — [DK25](#dk25), [CD12](#cd12), [Gar24](#gar24), [CDL25](#cdl25), [DZ99](#dz99), [AD18](#ad18), [DK13](#dk13), [PS20](#ps20), [GH15](#gh15).
- []{#sec-coble-bibliography-lattices}@{term:def:lattice/initial-lattices}, @{term:def:period-map/periods}, and @{term:def:endomorphism-monoid/involutions} — [Nik80](#nik80), [AN06](#an06), [AE25](#ae25), [AE22](#ae22), [Dol96](#dol96), [Gar24](#gar24), [PS20](#ps20), [GHS08](#ghs08).
- []{#sec-coble-bibliography-cusps}Cusps, @{term:def:arithmetic-group/arithmetic-groups}, and @{term:def:reflection-in-a-vector/reflection} diagrams — [AE22](#ae22), [Sca87](#sca87), [Gar24](#gar24), [Ste91](#ste91), [Vin85](#vin85), [Ale22](#ale22), [Vin72](#vin72), [SH23](#sh23), [Daw22](#daw22).
- []{#sec-coble-bibliography-compactifications}Compactifications and @{term:def:ksba-compactification/stable-pairs} — [Loo85](#loo85), [BB66](#bb66), [Loo02](#loo02), [AE23](#ae23), [AMRT10](#amrt10), [AE22](#ae22), [KK72](#kk72), [AET23](#aet23), [AEGS25](#aegs25), [AEH24](#aeh24), [Kol23a](#kol23a).
- []{#sec-coble-bibliography-degenerations}Degenerations and integral-affine geometry — [FS86](#fs86), [Kul77](#kul77), [Mor81](#mor81), [EF21](#ef21), [AE22](#ae22), [AET23](#aet23), [Eng18](#eng18), [Ols04](#ols04), [KM98](#km98), [AT17](#at17), [PP81](#pp81), [Fri15](#fri15), [DK25](#dk25).
- []{#sec-coble-bibliography-sextics}Sextics, Halphen pencils, and adjacent moduli problems — [YZZ25](#yzz25), [Zan23](#zan23), [Zan20](#zan20).
