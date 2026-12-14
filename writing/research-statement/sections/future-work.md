## Future Work

### Coble surfaces with \( 1\leq n\leq 10 \) boundary components {#coble-surfaces-with-1leq-nleq-10-boundary-components}

::: {.remark #rmk:researchstatement-4}
For $S$ a Coble surface of *K3 type*, one can write $\abs{-2K_S}=\{C\}$ where $C = C_1 + \cdots + C_n$, with each $C_i$ an irreducible curve on $S$. The $C_i$ are referred to as *boundary components*, and it is known that $1\leq n \leq 10$. The moduli spaces $F_{\Co, n}$ for $n\geq 2$ have not yet appeared in the literature, but are amenable to a similar study as the $n=1$ case. Let $\Sigma$ be a general *Coble set* of points in ${\PP^2}$, so that the blowup $S$ of ${\PP^2}$ along the points of $\Sigma$ is a Coble surface double covered by a K3 surface $X$ branched along $C$. Following a construction similar to the one described in @rmk:divisors-for-coble-compactification yields eleven invariant-lattice types $L_{n,\delta}$, primitively embedded in $\Pic(X)$: one for each $1\le n\le10$ except for the two types $(n,\delta)=(8,0),(8,1)$. These are 2-elementary lattices with invariants $(r=10+n, a=12-n,\delta)$, described in [@CDL25, Table 5.1, p. 553] and reproduced in @fig:coble-boundary-components-table.

| $n$ | $\abs{\Sigma}$ | $K_{\mathrm{V}}^{2}$ | $(r, a, \delta)$ | $S$ | $T=S^{\perp}$ |
|---:|---:|---:|:---:|:---|:---|
| 1 | 10 | -1 | $(11,11,1)$ | $\mathrm{II}_{1,9}(2) \oplus \mathrm{I}_{0,1}(2)$ | $\mathrm{I}_{2,9}(2)$ |
| 2 | 11 | -2 | $(12,10,1)$ | $\mathrm{II}_{1,1} \oplus \mathrm{I}_{0,2}(2) \oplus \mathrm{E}_{8}(2)$ | $\mathrm{I}_{2,8}(2)$ |
| 3 | 12 | -3 | $(13,9,1)$ | $\mathrm{II}_{1,1} \oplus \mathrm{I}_{0,7}(2) \oplus \mathrm{D}_{4}$ | $\mathrm{I}_{2,7}(2)$ |
| 4 | 13 | -4 | $(14,8,1)$ | $\mathrm{II}_{1,1}(2) \oplus \mathrm{I}_{0,5}(2) \oplus \mathrm{E}_{7}$ | $\mathrm{I}_{2,6}(2)$ |
| 5 | 14 | -5 | $(15,7,1)$ | $\mathrm{II}_{1,1}(2) \oplus \mathrm{I}_{0,5}(2) \oplus \mathrm{E}_{8}$ | $\mathrm{I}_{2,5}(2)$ |
| 6 | 15 | -6 | $(16,6,1)$ | $\mathrm{II}_{1,9} \oplus \mathrm{I}_{0,6}(2)$ | $\mathrm{I}_{2,4}(2)$ |
| 7 | 16 | -7 | $(17,5,1)$ | $\mathrm{II}_{1,1}(2) \oplus \mathrm{I}_{0,1}(2) \oplus \mathrm{E}_{7}^{\oplus 2}$ | $\mathrm{I}_{2,3}(2)$ |
| 8 | 17 | -8 | $(18,4,0)$ | $\mathrm{II}_{1,1}(2) \oplus \mathrm{D}_{8} \oplus \mathrm{E}_{8}$ | $\mathrm{II}_{1,1}(2)^{\oplus 2}$ |
| 8 | 17 | -8 | $(18,4,1)$ | $\mathrm{II}_{1,1}(2) \oplus \mathrm{I}_{0,1}(2) \oplus \mathrm{E}_{7} \oplus \mathrm{E}_{8}$ | $\mathrm{I}_{2,2}(2)$ |
| 9 | 18 | -9 | $(19,3,1)$ | $\mathrm{II}_{1,1}(2) \oplus \mathrm{I}_{0,1}(2) \oplus \mathrm{E}_{8}^{\oplus 2}$ | $\mathrm{I}_{2,1}(2)$ |
| 10 | 19 | -10 | $(20,2,1)$ | $\mathrm{II}_{1,17} \oplus \mathrm{I}_{0,2}(2)$ | $\mathrm{I}_{2,0}(2)$ |

: Eleven irreducible families of K3 surfaces corresponding to Coble surfaces with $1\leq n\leq 10$ boundary components, with two components for $n=8$. Here $S$ is the algebraic lattice and $T$ is the transcendental lattice. {#fig:coble-boundary-components-table}
:::

::: {.remark #rmk:researchstatement-5}
This collection coincides precisely with the \( g=0 \) line of Nikulin's triangular table of 2-elementary lattices [@AE22, Fig. 1], and applying the period-domain construction to these lattices yields eleven componentwise period quotients \(F_{\Co,n,\delta}\), with two types at \(n=8\). The notation \(F_{\Co,n}\) retains both types when \(n=8\). The \( n=1 \) case is the subject of my current work.

I conjecture that the moduli spaces and the boundaries of their compactifications for the cases \( 2\leq n \leq 10 \) can be described using similar techniques, which would be the first explicit study of their boundaries in the literature.
Most immediately, I have computed several of the boundary incidence diagrams of their Baily-Borel compactifications using algorithms described in [@AE22], and the remaining ones are similarly computable.
:::

::: {.remark #rmk:researchstatement-6}
The ramification locus of the K3 cover of \( S \) is described in [@CDL25, Eqn. 5.3.1] -- I conjecture that the corresponding involutions are nonsymplectic and that a component of the ramification locus forms a **recognizable divisor**; cf. [@AE23; @AEH24].
Under this assumption, [@AEH24, Thm. 3.24] can be applied to identify the KSBA compactification with a semitoroidal compactification for a specific choice of semifans.
I conjecture that these semifans are either refinements or coarsenings of the canonical Coxeter fans at the Baily-Borel cusps, and can be described in an explicit way, using an extension of the theory of ADE surfaces developed in [@AT17].

Moreover, from this data one can extract a classification of dlt models for KSBA stable limits of such surfaces, giving a first description of \( \del \overline{F_{\Co, n}} \), as our previous paper [@AEGS25] did for numerically polarized Enriques surfaces.
Finally, by [@CDL25, Prop. 5.4.6], for each lattice of rank \( 10+n \) in @fig:coble-boundary-components-table, there is an embedding \( F_{\Co, n}\hookrightarrow F_{\En} \) into the moduli space of Enriques surfaces as constructed from \( E_{10}(2) \)-polarized K3 surfaces.`\todoinline{The marked moduli identification is for \(n=1\) \autocite[Prop.~5.4.6]{CDL25}. For every row the period locus is open in an irreducible closed subset of codimension \(n-1\) in \(\Gamma_{\mathrm{Enr}}^\sharp\backslash\mathcal H(-2)\) \autocite[p.~554, paragraph following Prop.~5.4.6]{CDL25}. The \href{https://dzackgarza.github.io/research/coble/coble-moduli/coble-families-research-program.html\#qst:coble-n-moduli-comparison}{image and integral stabilizer of each surface family} remain open.}`{=latex}
Thus the data of integral affine structures, and hence dlt and stable models, can be understood by studying restrictions of the K3 boundary data described in [@AE22].`\todoinline{Which \href{https://dzackgarza.github.io/research/coble/coble-moduli/coble-families-research-program.html\#qst:coble-n-semifan-identification}{restrictions of the K3 boundary data} recover the dlt models and stable pairs \autocite{AE22}?}`{=latex}

:::

### Nodal Enriques surfaces

An Enriques surface \( Y \) is called **nodal** if \( Y \) contains a rational \( (-2) \)-curve, and **unnodal** otherwise.
Let \( F_{\En, \Nod} \) be the moduli space of nodal Enriques surfaces.
Such surfaces have received a great deal of attention in recent years. For example:

- [@CD85] describes the automorphism group of a generic point of \( F_{\En, \Nod} \) using non-transcendental methods, showing it is equal to a normal subgroup of the Weyl group \( W(T_{2,4,6}) \) containing its 2-congruence subgroup.
  They further show that up to \( \mathop{\mathrm{Aut}}(Y) \), there is a unique smooth rational curve on such a surface.
  Combined with the work of [@BP83] on unnodal surfaces, this gives a description of the automorphism group at a generic point of \( F_{\En} \).

- [@IK15] studies semiorthogonal decompositions of the derived categories \( D^b(Y) \) of nodal Enriques surfaces, as progress toward answering similar questions for general Enriques surfaces.

- [@MMV24] shows that an arbitrary (not just generic) nodal Enriques surface \( Y \) is a *Reye congruence*: letting \( F_{i}^{\pm} \) be the multiple fibers of the 10 elliptic pencils on \( Y \), the image of the Fano model of \( Y \) defined by \( {\left\lvert {{1\over 3} \sum F_i^+} \right\rvert} \) is contained in a quadric.

- [@DK13] shows that $F_{\En, \Nod}$ is rational.

By [@CDL25, §5.6], the moduli space $F_{\Nod}$ can be constructed using the period domain $F_S$ of lattice-polarized K3 surfaces where
$$
S_{\Nod} = \mathrm{I}_{0,1}(4) \oplus U \oplus E_8(2)
$$
is the generic Picard lattice of the K3 cover \( X \) of \( Y \) and
$$
T_{\Nod} \definedas S_{\Nod}^{\perp} \cong \mathrm{I}_{1,0}(4) \oplus U \oplus E_8(2)
$$
is its transcendental lattice.
It is known that $F_{\En, \Nod}$ forms an irreducible hypersurface in $F_{\En}$, and that a generic Enriques surface is unnodal.
Similar to the case of Coble surfaces, \( F_{\Nod} \) can also be realized as a divisor \( \mch_{-4}/{\Orth}(T_{\En}) \), yielding a 9-dimensional irreducible quasiprojective variety.
By [@CDL25, Def. 5.6.3], there is a primitive embedding of lattices
\[
\begin{aligned} S_{\En} \definedas E_{10}(2) \definedas U(2) \oplus E_8(2) &\to S_{\Nod} \definedas\mathrm{I}_{0,1}(4) \oplus U \oplus E_8(2) \\ ((e_1, f_1), x) &\mapsto (f_2, 2e_2 + f_2 + h , x)  \end{aligned}
\]
(where \( h \) is a generator of \( \mathrm{I}_{0,1}(4) \)) which exhibits \( F_{\Nod}\hookrightarrow F_{\En} \) as a divisor in the moduli space of unpolarized Enriques surfaces.

This yields a similar setup to \( \fco \), and I conjecture that the Baily-Borel compactification can be studied using similar techniques.
In particular, I conjecture that orbits under \( {\Orth}(T_{\Nod}) \) of isotropic vectors and planes can be classified, yielding a boundary incidence diagram, and that the above lattice embedding will allow leveraging [@AEGS25] to construct the KSBA compactification.
I similarly conjecture that the work in [@AEGS25] can be used to construct dlt models and integral affine structures that classify KSBA stable limits of nodal Enriques surfaces.
However, new techniques will have to be developed, since \( T_{\Nod} \) is not a 2-elementary lattice.

### Halphen and rational elliptic surfaces

Following [@MZ21], a **rational elliptic surface** is a smooth, projective, rational surface \( Y \) which admits a relatively minimal fibration \( \pi: Y\to {\PP}^1 \) where the generic fiber is a smooth elliptic curve.
Given a rational elliptic surface, the **index** of \( Y \) is the minimal \( m \) such that \( \pi \) corresponds to the anti-pluricanonical linear system \( {\left\lvert {-mK_Y} \right\rvert} \). A **Halphen pencil of index \( m \)** is a pencil of curves of degree \( 3m \) in \( {\PP}^2 \) with 9 basepoints.
A rational surface obtained by minimally resolving the base points of a Halphen pencil of index \( m \) is called a **Halphen surface of index \( m \)**. Equivalently, by [@Gri18, Def. 3.18] they are rational surfaces \( Y \) such that \( {\left\lvert {-mK_Y} \right\rvert} \) is of dimension 1, has no fixed part, and defines a basepoint-free pencil.

By [@CDL25, Rmk. 4.9.4], the set of Halphen pencils in \( {\PP}^2 \) up to Cremona equivalence is in bijection with the set of rational surfaces with genus 1 fibrations.
Indeed, and by [@DZ99, Rmk. 2.4] and [@Gri18, §3.3.3], any relatively minimal rational elliptic surface \( Y \) is a Halphen surface of some index \( m \), realized as the blowup of \( {\PP}^2 \) along the 9 basepoints of a Halphen pencil.

By [@CD12, Rmk. 2.8], Halphen surfaces of index 1 are parameterized by an open subset of the Grassmannian \( {\Gr}_2(10) \) of pencils of plane cubic curves, and their moduli space \( M_{H, 1} \) is an irreducible variety of dimension 8. Moreover, there are moduli spaces \( M_{H, m} \) of Halphen surfaces of index \( m \) for \( m\geq 2 \) which are fibrations over \( M_{H, 1} \) with 1-dimensional fibers, and are conjectured to be irreducible varieties of dimension 9. Equivalently, these are moduli spaces of rational elliptic surfaces of index \( m \).

By [@DK25, Prop. 9.1.4], any terminal Coble surface of K3 type is isomorphic to a blowup of a Halphen surface of index 1 or 2 at either 2 or 1 simple reduced fibers.
In particular, [@DZ99] shows that blowing down any \( (-1) \)-curve on an unnodal Coble surface \( S \) yields a Halphen surface \( Y \) of index 2. Conversely, by [@DM20], any such Coble surface \( S \) is obtained by blowing up the singular point of a non-multiple irreducible fiber of a Halphen surface \( Y \). Due to this close geometric relationship between Coble surfaces and Halphen surfaces of index 1 and 2, I conjecture that there is a relationship between \( \fco \) and the moduli spaces \( M_{H, 1} \) and \( M_{H, 2} \).

Open subsets of these moduli spaces are referenced in the literature, e.g. in [@DLPU20, Rmk. 5.4] and [@Gri18, §3.3.3].
[@Mir81] constructs a projective compactification of \( M_{H, 1} \) via GIT applied to the Weierstrass models of such surfaces.
Miranda--Zanardini [@MZ21, §1 and Thm. 1.1] construct a nine-dimensional toric moduli space for index-two pairs \( (\bar Y,\theta) \), where \( \theta \) is a chosen rational bisection and \( \bar Y \) is obtained by contracting fibre components disjoint from it. Their theorem does not identify this space with the unmarked \( M_{H,2} \). [@Zan23] studies GIT stability of index-two Halphen pencils in \( {\PP}^2 \).`\todoinline{Toricity is proved for \href{https://dzackgarza.github.io/research/coble/adjacent-programs/halphen-index-2-moduli-program.html\#def:halphen-marked-res}{contracted pairs \((\bar Y,\theta)\) with a chosen rational bisection} \autocite[Thm.~1.1]{MZ21}. The GIT quotient retains the plane pencil \autocite{Zan23}. The relative comparison with smooth marked families, and the \href{https://dzackgarza.github.io/research/coble/adjacent-programs/halphen-index-2-moduli-program.html\#qst:halphen-family-period-comparison}{comparison with the unmarked surface quotient} are open.}`{=latex}


Halphen surfaces of index 2 are special classes of elliptic surfaces without a global section, and are double-covered by K3 surfaces; cf. [@Kim18].
[@ABE22] and [@AT17] introduce stable pair compactifications for special classes of elliptic fibrations.
In particular, there is a starting point for this study provided by [@AE22], for which the case \( S = (10, 10, 1) \) corresponds to K3 surfaces \( X \) with nonsymplectic involution \( \iota \) such that \( Y \definedas X/\iota \) is an index 2 Halphen pencil.
More generally, by [@AE22, §4C], the lattices \( S = (10+k, 12-k, \delta) \) for \( 1\leq k\leq 9 \) yield index 2 Halphen K3 surfaces \( X \) with \( I_{2k} \) fiber, and the surfaces \( \overline{Y} \) obtained from contracting the \( (-1) \)-curves in the special fiber are index 2 Halphen pencils with an \( I_k \) fiber.

In particular, these are precisely the lattices that appear in @fig:coble-boundary-components-table.
I conjecture that these lattices can be used to construct period domains of such pencils, yielding moduli spaces \( M_{H, 2, k} \) of Halphen surfaces of index 2 with a simple \( I_k \) fiber, and that the matching of these lattices arises from a geometric comparison to Coble surfaces.
Consequently, their KSBA compactifications can be studied, much as was done for \( F_{\En, 2} \) and \( \fco \) in our previous and current work, and I conjecture that the boundary strata of \( M_{H, 2, k} \) can be classified in a similar way.
In particular, I conjecture that the normalizations of the stable pair compactifications \( \overline{M_{H, 2, k}}^R \) are isomorphic to semitoroidal compactifications of the corresponding period domains, where \( R \) is a suitably canonical choice of divisor.
In particular, a Halphen surface of index \( m\geq 2 \) has a unique multiple fiber of multiplicity \( m \), and I conjecture that such a fiber can be used to construct a recognizable divisor \( R \).

As a starting point, the Coxeter diagram for \( S \definedas(10, 10, 1) \) is well-known, and the moduli theory for the corresponding K3 surfaces is well-developed.
Further study would include

- Constructing the period domain \( F_{S} \),

- Constructing Baily-Borel compactification \( \overline{F_{S}}^{\operatorname{BB}} \),

- Studying orbits of primitive isotropic vectors \( e_i \) in the period lattice \( T=S^\perp\subset L_{K3} \) under the arithmetic group of the chosen moduli problem (the full \( {\Orth}(T) \) in the unmarked involution period space of [@AE22, §5]),

- Using lattice-theoretic techniques to determine the cusp diagram of \( \del \overline{ F_{S}}^{\operatorname{BB}} \),

- Computing \( e_i^\perp/\left\langle{e_i}\right\rangle \) and the Coxeter diagrams at the corresponding 0-cusps,

- Finding an appropriate recognizable divisor \( R \) and constructing the stable pair compactification \( \overline{F_S}^R \), and

- Leveraging [@AE22] to construct dlt models and integral affine structures classifying \( \del\overline{F_S}^R \).

This would open an avenue of research comparing GIT compactifications to KSBA compactifications, and generalizing these techniques to compactifications \( \overline{M_{H, m}}^R \) for \( m > 2 \) to construct new moduli spaces of general rational elliptic surfaces (with no restrictions on the fiber type).
