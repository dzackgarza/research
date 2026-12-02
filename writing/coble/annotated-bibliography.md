# Coble surfaces moduli: annotated bibliography {#sec-coble-annotated-bibliography}

## The literature tree behind AEGS {#sec-coble-literature-tree}

The root of this tree is the identification of the normalized
stable-pair compactification of numerically degree-two polarized
Enriques surfaces in [@AEGS25, Theorem 5.9]. Its construction joins
periods, integral-affine geometry, equivariant degenerations, and
recognizable divisors. The branches below record those dependencies;
the subsequent annotations give the hypotheses and the corresponding
locations in this book.

- **[Objects, markings, and period quotients](#sec-coble-literature-objects).**
  AEGS §2 uses the Enriques period and polarization framework of
  [@Ste91; @GH15]. The later [@AE25] supplies the corrected
  lattice-quasipolarized and ADE stack constructions needed when
  interpreting quotient presentations.
- **[Integral-affine and equivariant models](#sec-coble-literature-affine).**
  AEGS §4 uses the mirror and involution construction of [@AE22, §§6--8]
  and the degree-two construction of [@AET23, §6].
  - The singularity and divisor data are developed in [@ABE22, §5];
    Symington surgery comes from [@Sym03], with algebraic realization
    and monodromy comparisons in [@Eng18; @EF21].
  - The underlying Kulikov and divisor models use [@Kul77; @PP81;
    @She83; @FS86], through [@AE23, §§3--4] and
    [@AET23, §3]. Their Enriques quotients are the
    [dlt and half-divisor models](#sec-divisor-dlt-models).
- **[Stable combinatorial types and semifans](#sec-coble-literature-semifans).**
  AEGS §4.1 invokes recognizability from [@AEH24] and the
  compactification and combinatorial-type theorems of [@AE23].
  - The arithmetic compactification is the type-IV construction of
    [@Loo02]. The explicit coarsening of Coxeter chambers uses
    [@AE22, §9] and AEGS §5.
  - The [local component models](#sec-coble-literature-components)
    in AEGS §§6--7 use [@AT17], building on the index-two surface
    geometry of [@AN06].
- **[Periods, gluings, and geometric monodromy](#sec-coble-literature-pairs).**
  The anticanonical component pairs are governed by [@GHK12; @Fri15];
  their toric models also enter [@GHK15]. These sources separate
  lattice-admissible isometries, geometric monodromy, marked moduli,
  and family isomorphisms.
- **[Foundations and adjacent Alexeev developments](#sec-coble-literature-foundations).**
  Stable-pair foundations run through [@Ale94; @Ale96; @Ale08].
  The related semiabelian, cover, polarizing-divisor, higher-order
  automorphism, and log Calabi--Yau constructions are recorded below
  with their own hypotheses [@Ale02; @AP12; @AP13; @AE23a; @ADH24;
  @AAB24a]. They provide additional methods and comparisons, rather
  than unnamed replacements for the AEGS construction.

### Source versions and theorem numbers

The annotations use the published AEGS numbering. For the following
papers, the numbered statements were checked in the indicated arXiv
versions. A citation number inside an older paper need not agree with
the current source.

| Source | Version used for locators | Relevant distinction |
|---|---|---|
| [@AEGS25] | Published Nagoya Mathematical Journal article, 2025 | The proof of Theorem 5.9 includes recovery of the Type II elliptic $j$-invariant; this paragraph is absent from 2312.03638v2. |
| [@AE23] | 2101.12186v3 | The intermediate-compactification theorem is Theorem 5.14; older references to Theorem 7.18 refer to an earlier numbering. |
| [@AET23] | 1903.09742v3 | Extension to divisor and stable models is Theorem 3.14; AEGS cites an earlier Theorem 3.12. |
| [@AE22] | 2208.10383v2 | Construction 6.16 is the Symington construction; Theorems 7.4 and 8.3 supply the equivariant mirror and Kulikov constructions. |
| [@EF21] | 1609.08031v2 | The almost-toric existence statement is Theorem 5.4, cited with the earlier number 5.3 in AE22. |
| [@ABE22] | 2002.07127v5 | Definitions 5.9--5.11 retain local singularity data; Definitions 5.17--5.21 specify divisors and compatible triangulations. |
| [@AE25] | 2505.22557v4 | Remark 5.11 corrects the stack assertion of AE23, Theorem 2.11. |

In this bibliography, `Loo02` is *Compactifications defined by
arrangements II*, the type-IV paper. `Loo03` is the different first
paper on ball quotients. The keys `AT17`, `Ale22`, and `AAB24a` retain
their preprint-year form; the annotations identify the work by title
and mathematical content.

## Objects and period presentations {#sec-coble-literature-objects}

**Enriques polarizations and periods.** Gritsenko--Hulek,
*Moduli of polarized Enriques surfaces*, distinguishes polarizations
from numerical polarizations and constructs the corresponding
arithmetic quotients [@GH15, §§2--3]. Sterk supplies the boundary
components and arithmetic cusp analysis [@Ste91, §§3--4]. Together
with AEGS §2, these feed the
[moduli construction](#sec-moduli-construction),
[quotient presentations](#sec-quotient-stack-presentations), and
[Enriques--Coble correspondence](#sec-enriques-coble-correspondence).

**Lattice-polarized K3 stacks.** Alexeev--Engel,
*On lattice-polarized K3 surfaces*, treats the small-cone dependence
of quasipolarized families, the marked and unmarked moduli stacks,
and the ADE contraction [@AE25, Propositions 4.17--4.18, Definition
4.21, and Theorem 4.22]. The separated ADE stack uses the modified
Weyl-group quotient of Theorem 5.5; wall polarizations require the
partial-resolution data of Definition 5.8 and Theorem 5.9. Remark
5.11 expressly corrects the earlier stack claim in *Compact moduli of
K3 surfaces*. This is the source for distinguishing a coarse domain
quotient from the stack that carries the universal family; see
[K3 periods and monodromy](#sec-k3-periods-monodromy) and
[marked Coble covers](#sec-marked-coble-period).

## Integral-affine geometry and equivariant degeneration {#sec-coble-literature-affine}

**Symplectic surgery.** Symington, *Four dimensions from two in
symplectic topology*, develops almost-toric fibrations, affine and
topological monodromy, and nodal slides and trades [@Sym03, §§2, 4--6].
These operations construct a @term:def:symington_polytope from a
toric model. The book's
[affine atlases](#sec-affine-atlases) and
[surgeries](#sec-integral-affine-surgeries) precede the
[chosen toric-model construction](#sec-symington-polytopes).

**Passage to algebraic degenerations.** Engel,
*Looijenga's conjecture via integral-affine geometry*, identifies the
pseudofan and dual-complex structures and translates internal
blow-ups and node smoothings into affine surgeries
[@Eng18, Proposition 3.10 and Propositions 3.12--3.13].
Engel--Friedman, *Smoothings and rational double point adjacencies for
cusp singularities*, compares the symplectic class with the monodromy
invariant and proves realization results under the generic-ample-cone
hypotheses [@EF21, Proposition 3.14 and Theorems 5.4 and 5.9]. These
are the algebraic inputs to the
[Type III construction](#sec-type-iii-ias) and
[monodromy comparison](#sec-ias-monodromy-volume).

**The local data carried by the sphere.** Alexeev--Brunyate--Engel,
*Compactifications of moduli of elliptic K3 surfaces: stable pair and
toroidal*, defines the refined singularity datum, the polarized
integral-affine sphere, and its realization up to topologically
trivial deformation [@ABE22, Definitions 5.9--5.11 and Theorem 5.16].
An integral-affine divisor includes line bundles on local component
models; the weighted-graph description simplifies only in the
specified generic situation [@ABE22, Definitions 5.17--5.21 and
Remark 5.20]. The corresponding definitions are in
[Singularities and divisor data](#sec-ias-singularities-divisors).

**The degree-two construction.** Alexeev--Engel--Thompson,
*Stable pair compactification of moduli of K3 surfaces of degree 2*,
constructs the spheres, singularity collisions, polarizations, and
Type II limits in §§6A--6G. Theorem 2.43 compares visible classes and
monodromy, Theorems 6.27 and 6.29 control the monodromy calculation
and nongeneric collisions, and Theorem 6.35 supplies the realization
of degenerations after base change [@AET23]. These results connect
[monodromy](#sec-ias-monodromy-volume) to the
[stable models](#sec-ksba).

**Involutions and pumpkin models.** Alexeev--Engel,
*Compactifications of moduli spaces of K3 surfaces with a
nonsymplectic involution*, constructs the mirror spheres from
Symington polytopes, relates nodal slides to modifications, and
builds equivariant Kulikov models [@AE22, Construction 6.16, Theorem
7.4, and Theorem 8.3]. Definition 9.8, Figure 15, and Theorem 9.9
organize the pumpkin and smashed-pumpkin stable models. The book
uses this branch in the
[mirror-lattice and half-twist discussion](#sec-mirror-lattices-half-twist)
and [nonsymplectic K3 stable models](#sec-nonsymplectic-k3-models).

**The Enriques quotient.** AEGS Theorem 4.6 extends the second
involution on the general divisor model; Definition 4.7 forms the
dlt and half-divisor quotients. Proposition 4.8 proves the required
singularity and positivity properties, and Corollary 4.9 takes the
stable contraction [@AEGS25]. The regularity issue on nongeneric
models is treated in Remark 4.11. This is the construction used in
[Divisor models and dlt degenerations](#sec-divisor-dlt-models).

## Recognizability, hyperbolic regions, and KSBA strata {#sec-coble-literature-semifans}

**The general compactification theorem.** Alexeev--Engel,
*Compact moduli of K3 surfaces*, defines a canonical choice of polarizing divisor on a
polarized moduli problem and its recognizability under degeneration
[@AE23, Definitions 6.1--6.2]. Theorem 8.11 and Corollary 8.13 connect
recognizability to stable combinatorial type; Theorem 9.3 recovers
semifan regions from that type. Definition 8.12 specifies the type in
terms of resolved component pairs and singular-strata incidence.
Theorem 9.12 describes the period quotients of polarized ADE component
triples, and Remark 9.15 records the remaining component and gluing
data. Thus the regions of
monodromy space index geometric strata while gluing and period
parameters describe points within them; see
@thm:ia-data-verdict and
[Toroidal and semitoroidal compactifications](#sec-toroidal-and-semitoroidal).

**The recognizable divisor used for involutions.**
Alexeev--Engel--Han, *Compact moduli of K3 surfaces with a
nonsymplectic automorphism*, proves recognizability for the fixed
curve of genus at least two [@AEH24, Theorem 3.24]. Its quotient-pair
construction appears in §4. The genus hypothesis is part of the
result; applying it to a rational fixed curve would require a
separate argument. This is a specific input to AEGS §4.1 and to the
[Coble polarizing-divisor problem](#sec-coble-polarizing-divisors).

**Arithmetic and the final comparison.** Looijenga,
*Compactifications defined by arrangements II*, develops the
semitoric type-IV construction [@Loo02, §6, Lemma 6.6, and Theorem
6.7]. AEGS §5 determines the relevant coarsening of the folded
Coxeter decomposition. The proof of its Theorem 5.9 uses recovery of
the Type II elliptic parameter and the stable component geometry to
exclude an additional coarsening [@AEGS25]. The
[KSBA discussion](#sec-ksba) uses this comparison after the models
have been constructed.

## Component surfaces and reflection data {#sec-coble-literature-components}

**Index-two surface geometry.** Alexeev--Nikulin,
*Del Pezzo and K3 surfaces*, develops the index-at-most-two log del
Pezzo classification through K3 covers, involution lattices, and
reflection data [@AN06]. Alexeev's *Reflective hyperbolic
2-elementary lattices, K3 surfaces and hyperkähler varieties*
provides the reflective-lattice and Coxeter-diagram classification
[@Ale22]. These feed
[reflective two-elementary lattices](#sec-reflective-two-elementary)
and [K3 covers and involutions](#sec-k3-covers-involutions).

**Local stable pairs.** Alexeev--Thompson, *ADE surfaces and their
moduli*, classifies the specified log canonical, non-klt index-at-most-two
log del Pezzo pairs and develops their stable-pair moduli
[@AT17, Theorem A and §6]. The named ADE shapes carry boundary and
branch data; the name does not designate every surface with ADE
singularities. AEGS §6 uses these pairs and their quotients to give
its component dictionary. This branch is developed in
[ADE and folded components](#sec-abcde-surfaces), then assembled in
[nonsymplectic K3 stable models](#sec-nonsymplectic-k3-models).

## Anticanonical pairs, families, and monodromy {#sec-coble-literature-pairs}

**Toric models and mirrors.** Gross--Hacking--Keel,
*Mirror symmetry for log Calabi--Yau surfaces I*, supplies toric
models of anticanonical pairs after corner blow-ups
[@GHK15, Proposition 1.3]. Their *Moduli of surfaces with an
anti-canonical cycle* treats periods, Torelli, and marked moduli
[@GHK12, Theorems 1.8 and 6.1]. These explain the component and
gluing parameters that remain after an affine sphere has been
chosen; see [Gluing and triangulation](#sec-ias-gluing).

**Lattice admissibility versus geometric monodromy.** In [@GHK12],
Definition 4.2 defines the admissible group using lattice and cone
data. Theorem 5.15 proves both the containment of family monodromy
in that group and its realization as the monodromy of an analytic
family with smooth base. Theorem 6.1 separately describes marked,
unmarked, and rigidified moduli presentations. These are distinct
statements with geometric hypotheses. Their role here is a model
for the comparisons required in
[global monodromy constraints](#sec-global-monodromy-constraints);
they do not identify a Coble monodromy group without a Coble-specific
argument.

**Fiberwise and relative Torelli.** Friedman, *On the geometry of
anticanonical pairs*, develops periods, ample cones, roots, and
Torelli in §§3--8 [@Fri15]. Theorem 8.13 describes the nonseparated
marked moduli space. The discussion preceding Corollary 8.16
explains how twists by principal automorphism-kernel bundles can
obstruct a family isomorphism even when the fiberwise Torelli data
agree; Corollary 8.16 gives the rigidified family statement under
its hypotheses. These distinctions enter
[cohomology of families](#sec-cohomology-of-families-monodromy) and
[quotient-stack presentations](#sec-quotient-stack-presentations).

## Stable-pair foundations and related Alexeev constructions {#sec-coble-literature-foundations}

The following works are related branches of the construction. Their
scope records which additional input a proposed application would
need.

| Work | Mathematical content and relation to this project |
|---|---|
| Alexeev, *Boundedness and $K^2$ for log surfaces* [@Ale94] | Boundedness results for log surfaces; part of the foundation for algebraic stable-pair moduli. |
| Alexeev, *Log canonical singularities and complete moduli of stable pairs* [@Ale96], and *Limits of stable pairs* [@Ale08] | Stable-pair moduli and limiting-pair constructions, underlying the [KSBA setup](#sec-ksba). |
| Alexeev, *Complete moduli in the presence of semiabelian group action* [@Ale02] | Complete moduli of varieties with semiabelian action; a related toric and semiabelic compactification framework. |
| Alexeev--Pardini, *Non-normal abelian covers* [@AP12] | Cover data and singularities for nonnormal covers; relevant to extending [cover constructions](#sec-k3-covers-involutions) across the boundary. |
| Alexeev--Pardini, *On the existence of ramified abelian covers* [@AP13] | Existence conditions for prescribed ramification data; use the corrected version 1210.6174v3. This supplies a cover-existence input, with family descent still a separate comparison. |
| Alexeev--Engel, *The flex divisor of a K3 surface* [@AE23a] | A geometric construction of a canonically chosen polarizing divisor on K3 surfaces, relevant to the [choice of polarizing divisor](#sec-coble-polarizing-divisors). |
| Alexeev--Deopurkar--Han, *Compactifications of moduli spaces of K3 surfaces with a higher-order nonsymplectic automorphism* [@ADH24] | An extension to higher-order automorphisms, alongside the involution branch developed here. |
| Alexeev--Argüz--Bousseau, *The KSBA moduli space of stable log Calabi--Yau surfaces* [@AAB24a] | Symington polytopes, open Kulikov models, mirror families, and the secondary-fan construction; Theorem 8.13 gives the toric finite-cover result in the setting of the paper. |

For the last row, §1.1 of version 2402.15117v3 assumes a maximal
log Calabi--Yau pair with **reduced**, nonempty singular
anticanonical boundary $D$ and an ample line bundle $L$; its stable
pairs have boundary $D+\epsilon C$ with $C\in|L|$. A proposed Coble
pair with fractional boundary $\tfrac12 C$ does not satisfy that
stated hypothesis. Using this construction requires an explicit
comparison of pair types, rather than changing the boundary
coefficient in the theorem [@AAB24a, §1.1 and Theorem 8.13].

## Application to the Coble comparisons {#sec-coble-literature-coble-comparisons}

The [research goals](#sec-coble-goals-and-dependencies) begin with the
objects and their morphisms: the family-theoretic Coble stack, the
cover-with-involution stack, the contracted quotient surfaces, and
their polarization data. The literature branches above supply inputs
to these comparisons in the following order.

1. The [moduli functor](#sec-coble-moduli-functor) and
   [marked-cover period construction](#sec-marked-coble-period)
   specify the objects before a quotient denominator is identified.
   The AE25 and GHK distinctions above separate the stack, its coarse
   quotient, the arithmetic candidate, and geometric monodromy.
2. A [polarizing divisor](#sec-coble-polarizing-divisors) is chosen on
   that fixed moduli problem. A canonical choice of polarizing divisor in the sense of
   [@AE23, Definition 6.1] is attached to polarized objects; this
   does not impose invariance under every automorphism of an
   unpolarized surface.
3. The [integral-affine construction](#sec-ias-degenerations)
   uses the resulting mirror lattice, chamber, and divisor data to
   build components and gluings. Equivariance and the period condition
   enter the [dlt quotient](#sec-divisor-dlt-models), before its stable
   contraction.
4. The [compactification comparison](#sec-toroidal-and-semitoroidal)
   identifies which regions of monodromy space have constant stable
   type and then compares their moduli strata. A lattice calculation
   contributes to this argument through a specified group, chamber,
   realization, or stratum comparison.

The detailed source index below preserves page-level references for
these branches.

## Coble geometry and moduli {#sec-coble-bibliography-geometry}

### Coble surfaces, covers, and boundary

- [Corollary 9.1.5, p. 296: Bounds on the number of boundary components](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=296>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Proposition 9.1.1, p. 294: Canonical K3 cover of a terminal Coble surface of K3 type](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=294>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Prop. 3.1, p. 15: Coble surfaces ↔ singular fibers of index-2 Halphen surfaces](<file:///home/dzack/Zotero/storage/NHGMTEJQ/%5BCantat%202012%5D%20Rational%20surfaces%20with%20a%20large%20group%20of%20automorphisms.pdf#page=15>) [@CD12] [Open in Zotero](zotero://select/library/items/PMC33V8M).
- [§2A, p. 4: $|-2K_S|=\{C_1+\cdots+C_n\}$; disjoint $C_i^2=-4$](<file:///home/dzack/Zotero/storage/9UWFSMEY/local-write-api-1782660084230-9YBRZ6AU-CoblePaper_v2024-07-18.pdf#page=4>) [@Gar24] [Open in Zotero](zotero://select/library/items/9YBRZ6AU).
- [Def. 5.4.3, p. 568: K3 cover has $\rho=10+n$, discriminant length $12-n$](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=568>) [@CDL25] [Open in Zotero](zotero://select/library/items/V69CMFHT).
- [Table 5.1, p. 569: Coble types and invariant lattices by number of boundary components](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=569>) [@CDL25] [Open in Zotero](zotero://select/library/items/V69CMFHT).
- [Lemma 1.4, p. 3: Components and normal crossings of anti-bicanonical divisors](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=3>) [@DZ99] [Open in Zotero](zotero://select/library/items/TWQ9Q6JS).
- [§2.1, p. 5: Elliptic and rational type relative to a chosen exceptional curve](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=5>) [@DZ99] [Open in Zotero](zotero://select/library/items/TWQ9Q6JS).
- [Lemma 2.2, p. 6: New nodes give a Coble quotient with unique $|-2K_S|$](<file:///home/dzack/Zotero/storage/ZB73RI2S/%5BAllcock%202018%5D%20The%20tetrahedron%20and%20automorphisms%20of%20Enriques%20and%20Coble%20surfaces%20of%20Hessian%20type.pdf#page=6>) [@AD18] [Open in Zotero](zotero://select/library/items/9H4ZV2VK).
- [Lemmas 2.2–2.3, p. 6: Mobile and fixed parts after contracting an exceptional curve](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=6>) [@DZ99] [Open in Zotero](zotero://select/library/items/TWQ9Q6JS).
- [Lemma 1.10, p. 5: Reduction to a minimal Coble surface by blowing down](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=5>) [@DZ99] [Open in Zotero](zotero://select/library/items/TWQ9Q6JS).

### Coble–Mukai lattices and automorphisms

- [Thm. 9.6.1, p. 343: $\operatorname{Aut}(V)\hookrightarrow O(\operatorname{CM}(V))$; image contains $W(E_{10})(2)$](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=343>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [§9.2, p. 302: Coble–Mukai effective roots replace Enriques $(-2)$-curves](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=302>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Proposition 9.2.3, p. 304: Criterion for an unnodal Coble surface](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=304>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Lemma 9.2.1, p. 303: Effective irreducible roots of the Coble–Mukai lattice](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=303>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Theorem 9.2.14, p. 312: Identification of the complex Coble–Mukai lattice with the Enriques lattice](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=312>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Corollary 5.4.2, p. 567: Irreducibility of the Coble Heegner divisor](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=567>) [@CDL25] [Open in Zotero](zotero://select/library/items/V69CMFHT).
- [Proposition 9.2.2, p. 304: Nef cone as a reflection-group chamber](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=304>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Lemma 5.4.1, p. 567: Odd-lattice model for the Enriques orthogonal group](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=567>) [@CDL25] [Open in Zotero](zotero://select/library/items/V69CMFHT).

### Moduli and periods

- [Theorem 6.3, p. 10: Birational comparison of Coble and nodal Enriques moduli with quintic spaces](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=10>) [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).
- [Proposition 3.2, p. 5: Coble moduli as an arithmetic period quotient](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=5>) [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).
- [§5.4, p. 566: K3-type Coble moduli sit on the $(-2)$ Heegner divisor of the Enriques period quotient](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=566>) [@CDL25] [Open in Zotero](zotero://select/library/items/V69CMFHT).
- [Proposition 5.4.6, p. 570: Marked Coble moduli from lattice-polarized K3 periods](<file:///home/dzack/Zotero/storage/IPZVZIB4/%5BCossec%202024%5D%20Enriques%20surfaces%20I.pdf#page=570>) [@CDL25] [Open in Zotero](zotero://select/library/items/V69CMFHT).
- [§2.4, p. 7: A nodal curve on an Enriques surface lifts to two disjoint nodal curves on its K3 cover](<file:///home/dzack/Zotero/storage/JUN7Z2SD/local-write-api-1781873239211-R7C9C75I.pdf#page=7>) [@PS20] [Open in Zotero](zotero://select/library/items/R7C9C75I).
- [§3, p. 6: Numerical polarizations of Enriques surfaces give ten-dimensional orthogonal modular varieties](<file:///home/dzack/Zotero/storage/85R28K3T/%5BGritsenko%202015%5D%20Moduli%20of%20polarized%20Enriques%20surfaces.pdf#page=6>) [@GH15] [Open in Zotero](zotero://select/library/items/XBLLVN35).
- [Cor. 3.5, p. 11: Finitely many polarized Enriques moduli types](<file:///home/dzack/Zotero/storage/85R28K3T/%5BGritsenko%202015%5D%20Moduli%20of%20polarized%20Enriques%20surfaces.pdf#page=11>) [@GH15] [Open in Zotero](zotero://select/library/items/XBLLVN35).
- [Proposition 3.1, p. 4: Nodal Enriques moduli as an arithmetic period quotient](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=4>) [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).
- [Theorem 5.2, p. 8: Period quotient for the first cuspidal-quintic model](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=8>) [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).
- [Theorem 5.4, p. 9: Period quotient for the second cuspidal-quintic model](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=9>) [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).
- [Theorem 6.4, p. 10: Rationality of Coble and nodal Enriques moduli](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=10>) [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).

### Plane sextics and Halphen constructions

- [Proposition 9.1.4, p. 295: Coble surfaces from singular fibers of Halphen surfaces](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=295>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [§8, p. 13: Geometric construction of the Coble–quintic correspondence](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=13>) [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).
- [§2, p. 6: Unnodal Halphen point sets are Cremona special](<file:///home/dzack/Zotero/storage/NHGMTEJQ/%5BCantat%202012%5D%20Rational%20surfaces%20with%20a%20large%20group%20of%20automorphisms.pdf#page=6>) [@CD12] [Open in Zotero](zotero://select/library/items/PMC33V8M).
- [Theorem 2.5, p. 7: Minimal Coble surfaces from a singular nonmultiple fiber of an index-two Halphen surface](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=7>) [@DZ99] [Open in Zotero](zotero://select/library/items/TWQ9Q6JS).
- [Theorem 5.4, p. 19: Plane-sextic configurations for basic Coble surfaces of rational type](<file:///home/dzack/Zotero/storage/JJQ3M4P9/%5BDolgachev%201999%5D%20Coble%20rational%20surfaces.pdf#page=19>) [@DZ99] [Open in Zotero](zotero://select/library/items/TWQ9Q6JS).
- [Proposition 9.1.3, p. 294: Plane-sextic models of Coble surfaces](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=294>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Theorem 4.1, p. 5: Rationality of the cuspidal-quintic parameter spaces](<file:///home/dzack/Zotero/storage/SQFRQXB8/%5BDolgachev%202013%5D%20The%20rationality%20of%20the%20moduli%20spaces%20of%20Coble%20surfaces%20and%20of%20nodal%20Enriques%20surfaces.pdf#page=5>) [@DK13] [Open in Zotero](zotero://select/library/items/I6FFLGJU).

## Lattices, periods, and involutions {#sec-coble-bibliography-lattices}

### Discriminant forms and lattice embeddings

- [§3, 6°, p. 42: Classification of two-elementary even lattices](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=42>) [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).
- [Proposition 1.4.1, p. 9: Even overlattices from isotropic subgroups of the discriminant form](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=9>) [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).
- [§1, 5°–6°, p. 10: Extensions of isometries and primitive embeddings](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=10>) [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).
- [Corollary 1.15.2, p. 28: Genus data for primitive embeddings](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=28>) [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).
- [Proposition 1.4.2, p. 9: Isomorphism classes of overlattices](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=9>) [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).
- [Theorem 1.9.5, p. 15: Lifting local discriminant-form isomorphisms to p-adic lattices](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=15>) [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).
- [Proposition 1.15.1, p. 27: Primitive embeddings in nonunimodular lattices via gluing data](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=27>) [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).
- [§2.3, p. 43: $H^2(X,\mathbf Z)^\theta\subset\operatorname{Pic}(X)$](<file:///home/dzack/Zotero/storage/NSGWX3VG/Del%20Pezzo%20and%20K3%20Surfaces%20-%20Valery%20Alexeev.pdf#page=43>) [@AN06] [Open in Zotero](zotero://select/library/items/RYAAK5WJ).
- [§1, 14°, p. 23: Uniqueness and lifting in the unimodular case](<file:///home/dzack/Zotero/storage/ZDV4WZ5M/%5BNikulin%201980%5D%20INTEGRAL%20SYMMETRIC%20BILINEAR%20FORMS%20AND%20SOME%20OF%20THEIR%20APPLICATIONS.pdf#page=23>) [@Nik80] [Open in Zotero](zotero://select/library/items/TTY9FFJS).

### Polarized K3 periods and moduli

- [§5, p. 11: ADE model = ample model of quasipolarized K3](<file:///home/dzack/Zotero/storage/JKI4QZJB/%5BAlexeev%202025%5D%20On%20lattice-polarized%20K3%20surfaces.pdf#page=11>) [@AE25] [Open in Zotero](zotero://select/library/items/WKIE5K7X).
- [§4F, p. 19: Heegner relations between involution moduli spaces](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=19>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [§1, p. 3: Quartic K3 mirror from a $(\mathbf Z/4)^2$ quotient](<file:///home/dzack/Zotero/storage/XMHCVQDH/%5BDolgachev%201996%5D%20Mirror%20symmetry%20for%20lattice%20polarized%20K3%20surfaces.pdf#page=3>) [@Dol96] [Open in Zotero](zotero://select/library/items/H9FAN5IT).
- [Remark 2.2, p. 5: $S_{\mathrm{Co}}\cong I_{1,10}(2)$; $\operatorname{sig}T_{\mathrm{Co}}=(2,9)$](<file:///home/dzack/Zotero/storage/9UWFSMEY/local-write-api-1782660084230-9YBRZ6AU-CoblePaper_v2024-07-18.pdf#page=5>) [@Gar24] [Open in Zotero](zotero://select/library/items/9YBRZ6AU).
- [§4, p. 5: Lattice quasipolarizations extend marked K3 moduli to prescribed lattice embeddings](<file:///home/dzack/Zotero/storage/JKI4QZJB/%5BAlexeev%202025%5D%20On%20lattice-polarized%20K3%20surfaces.pdf#page=5>) [@AE25] [Open in Zotero](zotero://select/library/items/WKIE5K7X).
- [§3, p. 8: The period of an $M$-polarized K3 surface lies in the type-IV domain of $M^{\perp}$](<file:///home/dzack/Zotero/storage/XMHCVQDH/%5BDolgachev%201996%5D%20Mirror%20symmetry%20for%20lattice%20polarized%20K3%20surfaces.pdf#page=8>) [@Dol96] [Open in Zotero](zotero://select/library/items/H9FAN5IT).
- [§4, p. 12: Tube domain realization of the period space](<file:///home/dzack/Zotero/storage/XMHCVQDH/%5BDolgachev%201996%5D%20Mirror%20symmetry%20for%20lattice%20polarized%20K3%20surfaces.pdf#page=12>) [@Dol96] [Open in Zotero](zotero://select/library/items/H9FAN5IT).

### Involutions and fixed loci

- [§4C, pp. 16--17: Surfaces for $S$ on the $g = 0$ line, and the sentence that the ramification divisor of $\pi\colon X\to Y$ is the union of the $n$ curves $E_{2i}$. arXiv:2208.10383v2] [@AE22].
- [Cor. 3.7, p. 14: Three surface involutions and their lattice isometries](<file:///home/dzack/Zotero/storage/JUN7Z2SD/local-write-api-1781873239211-R7C9C75I.pdf#page=14>) [@PS20] [Open in Zotero](zotero://select/library/items/R7C9C75I).
- [§2.6, p. 57: Root invariants and chamber deformations determine divisor classes in the involution fixed locus](<file:///home/dzack/Zotero/storage/NSGWX3VG/Del%20Pezzo%20and%20K3%20Surfaces%20-%20Valery%20Alexeev.pdf#page=57>) [@AN06] [Open in Zotero](zotero://select/library/items/RYAAK5WJ).
- [§2.2, p. 5: Involutions on K3 surfaces and on the K3 lattice](<file:///home/dzack/Zotero/storage/JUN7Z2SD/local-write-api-1781873239211-R7C9C75I.pdf#page=5>) [@PS20] [Open in Zotero](zotero://select/library/items/R7C9C75I).
- [§2.8, p. 62: Three types of nonsymplectic involutions](<file:///home/dzack/Zotero/storage/NSGWX3VG/Del%20Pezzo%20and%20K3%20Surfaces%20-%20Valery%20Alexeev.pdf#page=62>) [@AN06] [Open in Zotero](zotero://select/library/items/RYAAK5WJ).

### Orthogonal transvections

- [§3.1, p. 8: Eichler transvections](<file:///home/dzack/Zotero/storage/MPUIXKPU/%5BGritsenko%202008%5D%20Abelianisation%20of%20orthogonal%20groups%20and%20the%20fundamental%20group%20of%20modular%20varieties.pdf#page=8>) [@GHS08] [Open in Zotero](zotero://select/library/items/54HAA4WC).
- [§3.3, p. 10: Jacobi generators and the central transvection](<file:///home/dzack/Zotero/storage/MPUIXKPU/%5BGritsenko%202008%5D%20Abelianisation%20of%20orthogonal%20groups%20and%20the%20fundamental%20group%20of%20modular%20varieties.pdf#page=10>) [@GHS08] [Open in Zotero](zotero://select/library/items/54HAA4WC).

## Cusps, arithmetic groups, and reflection diagrams {#sec-coble-bibliography-cusps}

### Isotropic vectors, planes, and cusp lattices

- [Def. 5.1, p. 21: $v^*$ characteristic iff $q(x)=(x,v^*)\bmod\mathbf Z$](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=21>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [Lemma 5.1.3, p. 83: Discriminant form of the quotient at an isotropic plane](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=83>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [Proposition 4.1.3, p. 72: Isotropic-line orbits from the action on the discriminant group](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=72>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [Proposition 5.4.7, p. 93: Isotropic-plane orbits and quotient-lattice genera](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=93>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [Proposition 5.5, p. 22: Lattice splitting at a primitive isotropic line](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=22>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [Theorem 5.11, p. 25: Negative-definite quotient lattices at one-cusps](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=25>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [Lemma 5.2.1, p. 84: Normal form for the lattice at an isotropic plane](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=84>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [Lemma 5.9 and Theorem 5.10, p. 23: Primitive isotropic planes and one-cusp lattice moves](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=23>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [Lemmas 4.1.1–4.1.2, p. 71: Primitive isotropic vectors and isotropic discriminant classes](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=71>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [Def. 5.3, p. 22: Isotropic types by divisibility and characteristic class](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=22>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [Definition 5.6 and Theorem 5.8, p. 23: Zero-cusp classification by mirror moves](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=23>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).

### Boundary components and cusp incidence

- [Proposition 5.5.3, p. 96: Arithmetic stabilizer of a boundary curve](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=96>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [§2.1, p. 24: Baily–Borel boundary components for polarized K3 periods](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=24>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [Theorems 5.0.2–5.0.3, p. 80: Boundary curves and genera of negative-definite lattices](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=80>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [§4A, p. 11: Mirror moves on the Coble 2-elementary lattice classify its zero- and one-dimensional cusps](<file:///home/dzack/Zotero/storage/9UWFSMEY/local-write-api-1782660084230-9YBRZ6AU-CoblePaper_v2024-07-18.pdf#page=11>) [@Gar24] [Open in Zotero](zotero://select/library/items/9YBRZ6AU).
- [Lemma 4.14, p. 18: The Coble one-cusp $(7,7,1)_0$ maps to the Enriques one-cusp $(8,6,0)_0$](<file:///home/dzack/Zotero/storage/9UWFSMEY/local-write-api-1782660084230-9YBRZ6AU-CoblePaper_v2024-07-18.pdf#page=18>) [@Gar24] [Open in Zotero](zotero://select/library/items/9YBRZ6AU).
- [Theorem 4.0.1, p. 70: Number of zero-dimensional cusps for polarized K3 moduli](<file:///home/dzack/Zotero/storage/D7P5WW7M/local-write-api-1782660352223-RXX9TQMQ-ON_THE_COMPACTIFICATION_OF_MOD_microfilm.pdf#page=70>) [@Sca87] [Open in Zotero](zotero://select/library/items/SF7T3C8G).
- [Proposition 5.13, p. 25: One-cusp modular curves and their zero-cusp incidence](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=25>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [§4.3, p. 17: One-cusps = orbits of primitive isotropic planes](<file:///home/dzack/Zotero/storage/USRNMNIP/%5BSterk%201991%5D%20Compactifications%20of%20the%20period%20space%20of%20Enriques%20surfaces.%20I.pdf#page=17>) [@Ste91] [Open in Zotero](zotero://select/library/items/SW47ULJ5).
- [§4.2, p. 15: Boundary components from rational parabolic subgroups](<file:///home/dzack/Zotero/storage/USRNMNIP/%5BSterk%201991%5D%20Compactifications%20of%20the%20period%20space%20of%20Enriques%20surfaces.%20I.pdf#page=15>) [@Ste91] [Open in Zotero](zotero://select/library/items/SW47ULJ5).

### Reflection groups, Coxeter diagrams, and Tits buildings

- [Definition 3.5, p. 10: The Coxeter semifan of a chamber has, modulo $W$, the chamber, its faces and their $W$-translates, and it is a fan iff $W$ has finite covolume. arXiv:2208.10383v2] [@AE22].
- [p. 17: Chapter I, §3, Combinatorial structure from the Gram matrix](<file:///home/dzack/Zotero/storage/F8KDYEYJ/Vinberg%20-%201985%20-%20Hyperbolic%20groups%20of%20reflections.pdf#page=17>) [@Vin85] [Open in Zotero](zotero://select/library/items/PRDFGNMI).
- [p. 21: Chapter I, §4, Boundedness and finite-volume criteria](<file:///home/dzack/Zotero/storage/F8KDYEYJ/Vinberg%20-%201985%20-%20Hyperbolic%20groups%20of%20reflections.pdf#page=21>) [@Vin85] [Open in Zotero](zotero://select/library/items/PRDFGNMI).
- [§3, p. 6: Isotropic types: odd, even ordinary, even characteristic](<file:///home/dzack/Zotero/storage/7F7RU87H/%5BAlexeev%202022%5D%20Reflective%20hyperbolic%202-elementary%20lattices,%20K3%20surfaces%20and%20hyperkahler%20varieties.pdf#page=6>) [@Ale22] [Open in Zotero](zotero://select/library/items/A93AVF5X).
- [§2, p. 7: Discrete groups generated by reflections](<file:///home/dzack/Zotero/storage/V5ABHR58/local-write-api-1782642386837-GroupsUnits.pdf#page=7>) [@Vin72] [Open in Zotero](zotero://select/library/items/73KFL5DK).
- [§3, p. 11: Maximum subgroups generated by reflections](<file:///home/dzack/Zotero/storage/V5ABHR58/local-write-api-1782642386837-GroupsUnits.pdf#page=11>) [@Vin72] [Open in Zotero](zotero://select/library/items/73KFL5DK).
- [§3.7.1, p. 23: A finite orthogonal-group quotient reduces degree-two cusp-orbit splitting to double cosets](<file:///home/dzack/Zotero/storage/ZQ6EXCC6/%5BSikiri%C4%87%202023%5D%20Moduli%20of%20polarized%20Enriques%20surfaces%20%E2%80%93%20computational%20aspects.pdf#page=23>) [@SH23] [Open in Zotero](zotero://select/library/items/XTGTS8ZT).
- [§3.6, p. 22: Tits building = isotropic line–plane incidence](<file:///home/dzack/Zotero/storage/ZQ6EXCC6/%5BSikiri%C4%87%202023%5D%20Moduli%20of%20polarized%20Enriques%20surfaces%20%E2%80%93%20computational%20aspects.pdf#page=22>) [@SH23] [Open in Zotero](zotero://select/library/items/XTGTS8ZT).

### Arithmetic algorithms and orbit computation

- [§3, p. 10: Isotropic line/plane orbit algorithm for Tits buildings](<file:///home/dzack/Zotero/storage/JVD9AUQ5/%5BDawes%202022%5D%20Orbits%20in%20lattices.pdf#page=10>) [@Daw22] [Open in Zotero](zotero://select/library/items/VBE8HB99).
- [§4, p. 26: Compute $O(A)$, form equivalence, and fixed-norm vector orbits](<file:///home/dzack/Zotero/storage/ZQ6EXCC6/%5BSikiri%C4%87%202023%5D%20Moduli%20of%20polarized%20Enriques%20surfaces%20%E2%80%93%20computational%20aspects.pdf#page=26>) [@SH23] [Open in Zotero](zotero://select/library/items/XTGTS8ZT).
- [§3, p. 8: $(-2)$-root hyperplanes give one orbit and an irreducible divisor](<file:///home/dzack/Zotero/storage/USRNMNIP/%5BSterk%201991%5D%20Compactifications%20of%20the%20period%20space%20of%20Enriques%20surfaces.%20I.pdf#page=8>) [@Ste91] [Open in Zotero](zotero://select/library/items/SW47ULJ5).
- [§3.2, p. 13: Generators and cosets](<file:///home/dzack/Zotero/storage/JVD9AUQ5/%5BDawes%202022%5D%20Orbits%20in%20lattices.pdf#page=13>) [@Daw22] [Open in Zotero](zotero://select/library/items/VBE8HB99).
- [§2, p. 5: Vector orbits via primitive sublattices and discriminant gluing](<file:///home/dzack/Zotero/storage/JVD9AUQ5/%5BDawes%202022%5D%20Orbits%20in%20lattices.pdf#page=5>) [@Daw22] [Open in Zotero](zotero://select/library/items/VBE8HB99).

## Compactifications and stable pairs {#sec-coble-bibliography-compactifications}

### Arithmetic and semitoric compactifications

- [@Loo85] [Open in Zotero](zotero://select/library/items/QUCV2EVG).
- [§10, p. 79: Analytic structure and projective embeddings of the compactification](<file:///home/dzack/Zotero/storage/DEJ8UBVN/%5BBaily,%20Jr.%201966%5D%20Compactification%20of%20arithmetic%20quotients%20of%20bounded%20symmetric%20domains.pdf#page=79>) [@BB66] [Open in Zotero](zotero://select/library/items/Z9PM5MMD).
- [§9, p. 40: Application to moduli of general Enriques surfaces](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=40>) [@Loo02] [Open in Zotero](zotero://select/library/items/YEMF8DMJ).
- [Def. 4.14, p. 12: Type III: one-ray toric fan; Type II: disk bundle](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=12>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [p. 109: Chapter III, §1, Tube domains and compactification of their cusps](<file:///home/dzack/Zotero/storage/4EKT3T4B/local-write-api-1781947941203-zotero_attach_AB3STGX5.pdf#page=109>) [@AMRT10] [Open in Zotero](zotero://select/library/items/HLAKVB4J).
- [§9, p. 53: The ample model defined by the positive-genus fixed curve gives a stable KSBA pair](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=53>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [Thm. 1, p. 9: Holomorphic-map extension across Satake boundary](<file:///home/dzack/Zotero/storage/RJTDSW4G/%5BKiernan%201972%5D%20Satake%20compactification%20and%20extension%20of%20holomorphic%20mappings.pdf#page=9>) [@KK72] [Open in Zotero](zotero://select/library/items/TCZ83KBC).
- [§1A, p. 7: Homogeneous functions on the type-IV period cone give sections of automorphic line bundles](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=7>) [@Loo02] [Open in Zotero](zotero://select/library/items/YEMF8DMJ).
- [§1B, p. 8: The stabilizer of an isotropic plane has a Heisenberg unipotent radical](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=8>) [@Loo02] [Open in Zotero](zotero://select/library/items/YEMF8DMJ).
- [§3.1, p. 29: Arithmetic subgroups remain arithmetic under surjective rational-group morphisms](<file:///home/dzack/Zotero/storage/DEJ8UBVN/%5BBaily,%20Jr.%201966%5D%20Compactification%20of%20arithmetic%20quotients%20of%20bounded%20symmetric%20domains.pdf#page=29>) [@BB66] [Open in Zotero](zotero://select/library/items/Z9PM5MMD).
- [Prop. 5.11, p. 28: Cartier divisor iff equivariant rational chamber vectors exist](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=28>) [@Loo02] [Open in Zotero](zotero://select/library/items/YEMF8DMJ).
- [§4, p. 16: A primitive degree-$2g-2$ vector has orthogonal lattice $E_8(-1)^2\oplus U^2\oplus\langle 2-2g\rangle$](<file:///home/dzack/Zotero/storage/BC55UPDX/%5BLooijenga%202002%5D%20Compactifications%20defined%20by%20arrangements%20II%20-%20locally%20symmetric%20varieties%20of%20type%20IV.pdf#page=16>) [@Loo02] [Open in Zotero](zotero://select/library/items/YEMF8DMJ).
- [§4, p. 21: Stable fiber determines Type II/III limit and Type-II $j$](<file:///home/dzack/Zotero/storage/CU5QMF4K/%5BAlexeev%202023%5D%20Stable%20pair%20compactification%20of%20moduli%20of%20K3%20surfaces%20of%20degree%202.pdf#page=21>) [@AET23] [Open in Zotero](zotero://select/library/items/WF4TTBF2).
- [Lemmas 5.6–5.7, p. 31: Which cusps are toroidal and which are strictly semitoroidal](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=31>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).

### Recognizable divisors and semifans

- [Theorem 9.10, p. 56: In the 50 cases with $g\geq 2$ the normalization of $\overline{F_S}$ is semitoroidal, its ramification semifan a coarsening of the Coxeter fan of $W_2$, which coarsens that of $W_r$. arXiv:2208.10383v2] [@AE22].
- [Definitions 3.17–3.18, p. 9: Admissible semifans and compatibility at isotropic planes](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=9>) [@AEH24] [Open in Zotero](zotero://select/library/items/JMUYJJ7Q).
- [Lemma 5.2, p. 30: Boundary divisors of the Coxeter toroidal compactification](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=30>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Lemma 5.8, p. 31: Boundary divisors of the semitoroidal compactification](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=31>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Def. 8.3, p. 26: $\lambda$-recognizable means flat extension over every $\lambda$-family](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=26>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Theorem 8.11, p. 28: Equivalent criteria for recognizability](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=28>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Definition 5.4 and Lemma 5.5, p. 31: Generalized Coxeter semifans and their irrelevant roots](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=31>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Proposition 8.9, p. 27: Independence of the limiting divisor from the smoothing](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=27>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Proposition 8.1, p. 25: Recognizability and extension in monodromy families](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=25>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Definition 3.22 and Theorem 3.23, p. 11: Recognizability and the semitoroidal compactification theorem](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=11>) [@AEH24] [Open in Zotero](zotero://select/library/items/JMUYJJ7Q).
- [Theorem 3.24, p. 12: Recognizability of the fixed curve of genus at least two](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=12>) [@AEH24] [Open in Zotero](zotero://select/library/items/JMUYJJ7Q).
- [Theorem 9.3, p. 30: Recovering semifan cones from constant slc combinatorial type](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=30>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Proposition 9.4, p. 30: Restriction of recognizable divisors and semifans to lattice-polarized subspaces](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=30>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Corollary 8.13, p. 29: Stable-limit combinatorial type from projective monodromy](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=29>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Proposition 8.5, p. 26: Testing recognizability on one monodromy family](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=26>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).

### Degree-two Enriques boundary and Coxeter geometry

- [Defs. 2.6–2.7, p. 7: $\Gamma_{\mathrm{En},2}=\Gamma_{\mathrm{En}}\cap\Gamma_{\mathrm{dP}}$](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=7>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Corollary 3.12, p. 15: Completeness of the five folded zero-cusp diagrams](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=15>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Definition 4.1, p. 19: Edge lengths from the monodromy vector](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=19>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Definition 2.3, p. 6: Enriques, del Pezzo, and Nikulin lattice involutions](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=6>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Definition 3.7 and Lemma 3.8, p. 13: Folded Coxeter diagram and invariant chamber](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=13>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Definition 3.3 and Lemma 3.4, p. 12: Folded roots and their possible types](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=12>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Lemmas 3.9–3.10, p. 14: Folding involutions at zero-cusps](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=14>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Proposition 4.5, p. 21: Folding symmetry and Enriques dual complexes](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=21>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Lemma 3.2 and Figure 4, p. 10: Maps between cusp sets and boundary incidence](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=10>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Lemma 3.13, p. 16: One-cusps from invariant maximal parabolic subdiagrams](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=16>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Definition 9.5 and Theorem 9.8, p. 31: Periods and Torelli for anticanonical pairs](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=31>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Lemma 2.4, p. 6: Primitive embedding chain for the period construction](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=6>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).

### Stable pairs, models, and limits

- [§6, p. 32: Stable Enriques pairs from the K3 involution quotient](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=32>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Def. 8.12, p. 28: slc type = resolved component types + singular-strata incidence](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=28>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [§7, p. 46: The ramification divisor has no equatorial $(-2)$-curve contribution in the stable limit](<file:///home/dzack/Zotero/storage/CU5QMF4K/%5BAlexeev%202023%5D%20Stable%20pair%20compactification%20of%20moduli%20of%20K3%20surfaces%20of%20degree%202.pdf#page=46>) [@AET23] [Open in Zotero](zotero://select/library/items/WF4TTBF2).
- [§7.1, p. 39: Type-III models at the two Enriques zero-cusps](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=39>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Proposition 3.25, p. 13: Extension of the automorphism to the stable limit](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=13>) [@AEH24] [Open in Zotero](zotero://select/library/items/JMUYJJ7Q).
- [Theorem 4.6, p. 23: Extension of the Enriques involution to a divisor model](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=23>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [§2.1, p. 67: Two definitions of locally stable families agree in characteristic zero](<file:///home/dzack/Zotero/storage/SIYEIMZQ/Families%20of%20Varieties%20of%20General%20Type%20-%20Kollar.pdf#page=67>) [@Kol23a] [Open in Zotero](zotero://select/library/items/MP8BN2QR).
- [§4, p. 13: Automorphism extends; limit divisor is its fixed locus](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=13>) [@AEH24] [Open in Zotero](zotero://select/library/items/JMUYJJ7Q).
- [Corollary 4.3, p. 14: Normalization of the quotient-pair KSBA moduli space](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=14>) [@AEH24] [Open in Zotero](zotero://select/library/items/JMUYJJ7Q).
- [Def. 4.7; Prop. 4.8, p. 23: Enriques quotient has slc fibers and $K_Z+\varepsilon R_Z$ big and nef](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=23>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Theorem 4.4, p. 21: Realization of integral-affine data by divisor models](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=21>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Theorem 5.9, p. 31: Semitoroidal normalization of degree-two Enriques stable-pair moduli](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=31>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Theorem 9.1, p. 29: Semitoroidal normalization of stable-pair moduli](<file:///home/dzack/Zotero/storage/WW77H8QS/%5BAlexeev%202023%5D%20Compact%20moduli%20of%20K3%20surfaces.pdf#page=29>) [@AE23] [Open in Zotero](zotero://select/library/items/Y7U29DDU).
- [Ex. 2.43, p. 92: Fiberwise free $\omega$ need not give relative free $\omega$](<file:///home/dzack/Zotero/storage/SIYEIMZQ/Families%20of%20Varieties%20of%20General%20Type%20-%20Kollar.pdf#page=92>) [@Kol23a] [Open in Zotero](zotero://select/library/items/MP8BN2QR).
- [Cor. 4.9, p. 25: Stable limit = $\operatorname{Proj}_C\bigoplus_n H^0(Z,nR_Z)$](<file:///home/dzack/Zotero/storage/JB2YRBN3/Alexeev%20et%20al.%20-%202025%20-%20Compact%20moduli%20of%20Enriques%20surfaces%20of%20degree%202.pdf#page=25>) [@AEGS25] [Open in Zotero](zotero://select/library/items/HZHBPI5W).
- [Def. 3.1, p. 6: Stable K3 pair requires $\omega_S\cong\mathcal O_S$, ample $D$, and no log centers in $D$](<file:///home/dzack/Zotero/storage/URNR4MW8/local-write-api-1782660018609-78ZHA45V-2110.13834.pdf#page=6>) [@AEH24] [Open in Zotero](zotero://select/library/items/JMUYJJ7Q).

## Degenerations and integral-affine geometry {#sec-coble-bibliography-degenerations}

### Type III, Kulikov, and mixed Hodge structures

- [§1, p. 15: Type-III monodromy: $W_0=\operatorname{im}N^2$, $W_2=\ker N^2$](<file:///home/dzack/Zotero/storage/2C5KR524/Friedman%20and%20Scattone%20-%201986%20-%20Type%20Iii%20Degenerations%20Of%20K3%20Surfaces.pdf#page=15>) [@FS86] [Open in Zotero](zotero://select/library/items/SJ4KSYF7).
- [§3, p. 10: Degenerations of K3 and Enriques surfaces](<file:///home/dzack/Zotero/storage/RAVU7VWH/local-write-api-1781870775597-RLBWHHMT.pdf#page=10>) [@Kul77] [Open in Zotero](zotero://select/library/items/RLBWHHMT).
- [§5, p. 28: $2K\sim0$ degenerations: smooth, cycle, chain, or polyhedral models](<file:///home/dzack/Zotero/storage/I3UT2AJN/%5BMorrison%201981%5D%20Semistable%20degenerations%20of%20Enriques%E2%80%99%20and%20hyperelliptic%20surfaces.pdf#page=28>) [@Mor81] [Open in Zotero](zotero://select/library/items/Y4SDD52V).
- [§5.1, p. 47: Integral points in the generic monodromy cone are realized by Type-III degenerations](<file:///home/dzack/Zotero/storage/GDDUCP98/%5BEngel%202021%5D%20Smoothings%20and%20rational%20double%20point%20adjacencies%20for%20cusp%20singularities.pdf#page=47>) [@EF21] [Open in Zotero](zotero://select/library/items/TJKX8XQG).
- [Theorem 5.16, p. 27: Index-one or index-two sublattices of the integral-affine lattice classify mirror-move sources](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=27>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [§8, p. 41: Kulikov models with involution](<file:///home/dzack/Zotero/storage/94VRWP8H/%5BAlexeev%202022%5D%20Compactifications%20of%20moduli%20spaces%20of%20K3%20surfaces%20with%20a%20nonsymplectic%20involution.pdf#page=41>) [@AE22] [Open in Zotero](zotero://select/library/items/NJUBQSDQ).
- [§3.1, p. 30: Triple-point tori give a common homology class used to compute Type-III monodromy](<file:///home/dzack/Zotero/storage/GDDUCP98/%5BEngel%202021%5D%20Smoothings%20and%20rational%20double%20point%20adjacencies%20for%20cusp%20singularities.pdf#page=30>) [@EF21] [Open in Zotero](zotero://select/library/items/TJKX8XQG).
- [§5, p. 35: Polarized mixed Hodge structures](<file:///home/dzack/Zotero/storage/2C5KR524/Friedman%20and%20Scattone%20-%201986%20-%20Type%20Iii%20Degenerations%20Of%20K3%20Surfaces.pdf#page=35>) [@FS86] [Open in Zotero](zotero://select/library/items/SJ4KSYF7).
- [Prop. 3.1, p. 25: $\psi(h)=1$ iff $h$ lifts to a unique Cartier divisor](<file:///home/dzack/Zotero/storage/2C5KR524/Friedman%20and%20Scattone%20-%201986%20-%20Type%20Iii%20Degenerations%20Of%20K3%20Surfaces.pdf#page=25>) [@FS86] [Open in Zotero](zotero://select/library/items/SJ4KSYF7).
- [Def. 2.1, p. 15: Type-III pair = normal-crossing fiber + locally trivial boundary](<file:///home/dzack/Zotero/storage/GDDUCP98/%5BEngel%202021%5D%20Smoothings%20and%20rational%20double%20point%20adjacencies%20for%20cusp%20singularities.pdf#page=15>) [@EF21] [Open in Zotero](zotero://select/library/items/TJKX8XQG).

### Integral-affine surfaces

- [§6, p. 30: The Coxeter fan parametrizes polarized integral-affine spheres with fixed combinatorial type](<file:///home/dzack/Zotero/storage/CU5QMF4K/%5BAlexeev%202023%5D%20Stable%20pair%20compactification%20of%20moduli%20of%20K3%20surfaces%20of%20degree%202.pdf#page=30>) [@AET23] [Open in Zotero](zotero://select/library/items/WF4TTBF2).
- [Proposition 2.11, p. 8: The components of a Type-III anticanonical pair have total charge $24$](<file:///home/dzack/Zotero/storage/XBI79KM3/%5BEngel%202014%5D%20Looijenga's%20conjecture%20via%20integral-affine%20geometry.pdf#page=8>) [@Eng18] [Open in Zotero](zotero://select/library/items/3UYEAB3U).
- [§2, p. 5: Coxeter cones fix IAS subdivision; integral vectors give Kulikov models](<file:///home/dzack/Zotero/storage/CU5QMF4K/%5BAlexeev%202023%5D%20Stable%20pair%20compactification%20of%20moduli%20of%20K3%20surfaces%20of%20degree%202.pdf#page=5>) [@AET23] [Open in Zotero](zotero://select/library/items/WF4TTBF2).
- [§4, p. 13: Integral-affine surgeries for Type-III pairs](<file:///home/dzack/Zotero/storage/XBI79KM3/%5BEngel%202014%5D%20Looijenga's%20conjecture%20via%20integral-affine%20geometry.pdf#page=13>) [@Eng18] [Open in Zotero](zotero://select/library/items/3UYEAB3U).

### Log structures and singularities

- [§2, p. 8: Canonical log structures on semistable schemes](<file:///home/dzack/Zotero/storage/J4UA3DYD/local-write-api-1782469131861-B99KVK3J.pdf#page=8>) [@Ols04] [Open in Zotero](zotero://select/library/items/B99KVK3J).
- [§4.1, p. 122: Exceptional-curve negativity determines discrepancies](<file:///home/dzack/Zotero/storage/D3SS5USG/%5BKoll%C3%A1r%201998%5D%20Birational%20Geometry%20of%20Algebraic%20Varieties.pdf#page=122>) [@KM98] [Open in Zotero](zotero://select/library/items/HK4YINH2).
- [Theorem C, p. 5: Stable ADE-pair moduli are proper and their normalized pure-shape loci are toric Weyl quotients](<file:///home/dzack/Zotero/storage/SWZZXUS2/%5BAlexeev%202017%5D%20ADE%20surfaces%20and%20their%20moduli.pdf#page=5>) [@AT17] [Open in Zotero](zotero://select/library/items/5FL98PR8).
- [§1, p. 7: Preliminaries and the contraction criterion](<file:///home/dzack/Zotero/storage/MCV6ZYPY/local-write-api-1781872721563-44X5RP5M.pdf#page=7>) [@PP81] [Open in Zotero](zotero://select/library/items/44X5RP5M).
- [§2.3, p. 58: Singularities in the minimal model program](<file:///home/dzack/Zotero/storage/D3SS5USG/%5BKoll%C3%A1r%201998%5D%20Birational%20Geometry%20of%20Algebraic%20Varieties.pdf#page=58>) [@KM98] [Open in Zotero](zotero://select/library/items/HK4YINH2).
- [§3, p. 10: Surfaces with an effective anti-bicanonical divisor](<file:///home/dzack/Zotero/storage/I3UT2AJN/%5BMorrison%201981%5D%20Semistable%20degenerations%20of%20Enriques%E2%80%99%20and%20hyperelliptic%20surfaces.pdf#page=10>) [@Mor81] [Open in Zotero](zotero://select/library/items/Y4SDD52V).
- [§4, p. 17: Relative log Picard functor is an algebraic space](<file:///home/dzack/Zotero/storage/J4UA3DYD/local-write-api-1782469131861-B99KVK3J.pdf#page=17>) [@Ols04] [Open in Zotero](zotero://select/library/items/B99KVK3J).
- [§6, p. 20: Type-I/II modifications trivialize the three-form](<file:///home/dzack/Zotero/storage/MCV6ZYPY/local-write-api-1781872721563-44X5RP5M.pdf#page=20>) [@PP81] [Open in Zotero](zotero://select/library/items/44X5RP5M).

### Deformations and moduli of pairs

- [Thm. 6.38, p. 37: Stable ADE moduli = generalized-Coxeter toric Weyl quotient](<file:///home/dzack/Zotero/storage/SWZZXUS2/%5BAlexeev%202017%5D%20ADE%20surfaces%20and%20their%20moduli.pdf#page=37>) [@AT17] [Open in Zotero](zotero://select/library/items/5FL98PR8).
- [§6A, p. 29: Stable ADE pairs satisfy the semi-log-canonical conditions used in their moduli problem](<file:///home/dzack/Zotero/storage/SWZZXUS2/%5BAlexeev%202017%5D%20ADE%20surfaces%20and%20their%20moduli.pdf#page=29>) [@AT17] [Open in Zotero](zotero://select/library/items/5FL98PR8).
- [§6, p. 33: Enriques double cover branched over stalks and corbels](<file:///home/dzack/Zotero/storage/I3UT2AJN/%5BMorrison%201981%5D%20Semistable%20degenerations%20of%20Enriques%E2%80%99%20and%20hyperelliptic%20surfaces.pdf#page=33>) [@Mor81] [Open in Zotero](zotero://select/library/items/Y4SDD52V).
- [Theorem 4.10, p. 24: Index-two genus-one log del Pezzo pairs reduce to specified ADE shapes by allowable primings](<file:///home/dzack/Zotero/storage/SWZZXUS2/%5BAlexeev%202017%5D%20ADE%20surfaces%20and%20their%20moduli.pdf#page=24>) [@AT17] [Open in Zotero](zotero://select/library/items/5FL98PR8).
- [§3, p. 17: Families of anticanonical pairs keep the boundary divisor locally trivial and carry an orientation](<file:///home/dzack/Zotero/storage/JWKCB2V5/%5BFriedman%202015%5D%20On%20the%20geometry%20of%20anticanonical%20pairs.pdf#page=17>) [@Fri15] [Open in Zotero](zotero://select/library/items/D96WVF2E).
- [Corollary 9.1.11, p. 300: Smoothing a contracted Coble boundary to an Enriques surface](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=300>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Proposition 9.1.8, p. 297: Tangent-sheaf cohomology and deformations of Coble surfaces](<file:///home/dzack/Zotero/storage/V3WS4ENC/%5BDolgachev%202024%5D%20Enriques%20Surfaces%20II.pdf#page=297>) [@DK25] [Open in Zotero](zotero://select/library/items/8ER9XSAF).
- [Prop. 4.2, p. 26: Negative-definite curve sets are exposed by nef and big divisors](<file:///home/dzack/Zotero/storage/JWKCB2V5/%5BFriedman%202015%5D%20On%20the%20geometry%20of%20anticanonical%20pairs.pdf#page=26>) [@Fri15] [Open in Zotero](zotero://select/library/items/D96WVF2E).

## Sextics, Halphen pencils, and adjacent moduli problems {#sec-coble-bibliography-sextics}

### Plane sextics and K3 periods

- [§2, p. 4: Generic Picard lattice = primitive hull of polarization and roots](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=4>) [@YZZ25] [Open in Zotero](zotero://select/library/items/AHHQ9LS5).
- [§7.1, p. 26: A sextic split into a smooth quintic and a line gives a five-node period-map example](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=26>) [@YZZ25] [Open in Zotero](zotero://select/library/items/AHHQ9LS5).
- [Corollary 3.9, p. 11: The generic K3 cover of a sextic of type $T$ has Picard lattice $P_F$](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=11>) [@YZZ25] [Open in Zotero](zotero://select/library/items/AHHQ9LS5).
- [§5.1, p. 15: The branch components enter the calculation of the invariant cohomology lattice of a double cover](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=15>) [@YZZ25] [Open in Zotero](zotero://select/library/items/AHHQ9LS5).
- [§2.3, p. 6: Resolving the double cover of a plane sextic with ADE singularities gives a smooth K3 surface](<file:///home/dzack/Zotero/storage/GCXFSSRK/Yu%20et%20al.%20-%202025%20-%20Moduli%20spaces%20of%20sextic%20curves%20with%20simple%20singularities%20and%20their%20compactifications.pdf#page=6>) [@YZZ25] [Open in Zotero](zotero://select/library/items/AHHQ9LS5).
- [§2, p. 3: Stability of pencils of plane sextics](<file:///home/dzack/Zotero/storage/5ERJNJUQ/%5BZanardini%202023%5D%20Stability%20of%20pencils%20of%20plane%20sextics%20and%20Halphen%20pencils%20of%20index%20two.pdf#page=3>) [@Zan23] [Open in Zotero](zotero://select/library/items/TQLWSKLG).

### Halphen pencils

- [Theorem 5.17, p. 25: A type-$\mathrm{IV}^*$ fiber admits twelve listed branch-curve configurations in an index-two Halphen pencil](<file:///home/dzack/Zotero/storage/SMAI4P9V/%5BZanardini%202020%5D%20Explicit%20constructions%20of%20Halphen%20pencils.pdf#page=25>) [@Zan20] [Open in Zotero](zotero://select/library/items/ITQLJ6QL).
- [§3.1, p. 7: Halphen pencils](<file:///home/dzack/Zotero/storage/SMAI4P9V/%5BZanardini%202020%5D%20Explicit%20constructions%20of%20Halphen%20pencils.pdf#page=7>) [@Zan20] [Open in Zotero](zotero://select/library/items/ITQLJ6QL).
- [§4, p. 12: Stability of Halphen pencils of index two](<file:///home/dzack/Zotero/storage/5ERJNJUQ/%5BZanardini%202023%5D%20Stability%20of%20pencils%20of%20plane%20sextics%20and%20Halphen%20pencils%20of%20index%20two.pdf#page=12>) [@Zan23] [Open in Zotero](zotero://select/library/items/TQLWSKLG).
