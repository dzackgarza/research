# Direction (7): realization and exhaustion after the affine sources

## Verdict

I do **not** prove or refute full research #669. The model-by-model route
“use #785/#655, then quote AEGS realization and exhaustion” is not presently
a valid proof. There are two independent, proved obstructions to that
shortcut.

1. **Object exhaustion is false for bare affine combinatorics.** Already in
   the published Enriques theory, one Picard–Lefschetz transformation admits
   the same divisor-model data $(\Gamma(X_0),R_{\mathrm{IA}})$ and the same
   stable combinatorial type for non-isomorphic Type II stable limits. The
   component periods and gluing parameters in #669 are essential data, not a
   preference for a more explicit proof.
2. **The prescribed Coble action cannot simply be substituted for the
   Enriques action on the AEGS model at 245.** On a root-effective model
   carrying the stated $C_9,C_{10},C_{11}$, the lattice action has no regular
   representative for an elementary effectivity reason. A modified algebraic
   model is therefore unavoidable. An affine triangulation or fan label does
   not construct it.

There is also a positive result in the current #655 discussion: after
sufficiently divisible base change, an equivariant unimodular triangulation
subordinate to prescribed rational affine graphs exists under explicit
finite-cellulation hypotheses. I reproduce and check that argument below.
It solves only the combinatorial triangulation step. The live #785 and #655
issues remain open, and the missing input is the actual Coble root-to-affine
construction, followed by algebraic realization and period/gluing coverage.
Nothing here revives the retracted 245 arc or claims that a different local
central equation is a smoothing of genuine marked Coble data.

## 1. What is actually available now

I read the live GitHub issue bodies and all comments on 2026-12-02:

* **#785** is open. Its required object includes the actual Coble cusp and
  polarization data, component line bundles, singularities and surgeries,
  collisions/nodal slides/pumpkin models, the affine involution and marked
  root, and their relation to chamber regions. The latest comment explicitly
  calls for a Coble-compatible affine model and its realization. The
  published AEGS construction at the five Enriques cusps is available, but a
  completed Coble analogue is not presented in the issue or the assigned
  source tree.
* **#655** is open. Its 2026-11-24 comment contains a correct conditional
  combinatorial triangulation argument after dilation and an elementary
  fixed-scale counterexample. Its latest comment correctly distinguishes
  that combinatorics from a realizable marked Type III model and compatible
  involution. The root-to-graph and algebraic-extension problems remain.

At the assigned revision `637d550c782a2c629b52314caff7c80e104f3efa`,
`writing/coble/stable-limits/ias.md` likewise ends
`qst:equivariant_triangulation`, while
`prob:affine-realization` and `prob:algebraic-extension` explicitly retain
component periods, gluing, and the exceptional root. The local `omm/main`
inspected at `5141e25be7991e92d66d013d09cf39a23d11a4d5` does not change the
relevant stable-limit or direct-moduli files. The live issue status, rather
than the word “open” alone, agrees with the mathematical gap found below.

## 2. Exact scope of the published realization statements

### 2.1 Central fibres, smoothing, and equivariant smoothing are different

ABE22, Theorem 5.16 (`thm:ias-to-kulikov` in the deposited
`2002.07127` source) says that a triangulated IAS sphere with singularities at
vertices determines a Type III central fibre **uniquely up to topologically
trivial deformations**. Its proof glues anticanonical pairs and expressly
leaves their gluings ambiguous. It does not assert a smoothing, a choice of
period, a divisor extension, or an algebraic action.

AE22, Theorem 8.3 (`smoothable` in `2208.10383v2`) has more input: a mirror
move $S\leadsto\bar T\simeq\widehat S$, an ample $L$, its Symington polytope,
and an involution-invariant triangulation containing the equator. It produces
a Type III $X_0$ with an involution and, **after choosing the period
appropriately**, a smoothing with general fibre in the specified $F_S$ and
monodromy invariant $\lambda$. Its proof uses anti-invariant period
conditions. It is not a theorem that an arbitrary decorated sphere has a
smoothing in a different, Coble-marked moduli problem.

AEGS25, Theorem 4.4 (published p. 601) realizes the particular spheres built
in its Section 4.2 after triangulation. Remark 4.2 records the possible
additional even-divisibility requirement. Thus its input is not a schematic
Coble tuple with an undefined $E_{\mathrm{IA}}$: it is the already constructed
polarized sphere and its component divisor data.

### 2.2 The AEGS exhaustion and regularity statements concern Enriques objects

Proposition 4.5 (published pp. 601–603) begins with a Type III divisor model
whose general fibre is an **Enriques K3 surface**. It characterizes the dual
complexes of those models by the folding symmetry, with the collision
conditions at cusps 3 and 5. This does not literally cover a family whose
smooth general fibre is a ramified Coble K3 cover. Connecting the two uses
the singular one-node Enriques-cover object and its resolution; that is an
additional object-transport theorem, not a change of notation.

Theorem 4.6 (p. 603) extends $\iota_{\mathrm{En}}$ on the **general divisor
model** with a fixed $\lambda\in C^J$, preserving $R$. Its proof imposes
anti-invariance of the period and uses genericity to apply AE22 to the del
Pezzo ramification. Proposition 4.8 (pp. 603–604) handles Type II by the limit
of these models, again for general degenerations to the specified Enriques
Type II boundary divisor. Remark 4.11 (p. 605) states precisely the remaining
limitation: regular half-divisor models have only been proved for generic
degenerations with a given Picard–Lefschetz transform; in general the action
can be birational and ADE indeterminacy configurations must be contracted.

Corollary 4.9 (p. 605) computes the Enriques stable limit from such a
half-divisor model. Theorem 5.9 (pp. 611–612) proves that the normalization
of the degree-two **Enriques** KSBA compactification is the stated
semitoroidal compactification. Its proof uses the universal stable K3
family over the closure $B$, extends $\iota_{\mathrm{En}}$ to that family,
and shows finiteness of the classifying map. In particular, its exhaustion
theorem is not a classification of direct resolved Coble pairs or of the
separate contracted-pair space by mere restriction of a fan diagram.

### 2.3 Stable strata are not stable points

AE23 v3, Definition 8.12 (p. 28) defines stable combinatorial type by
quasipolarized minimal-resolution deformation types and the singular-stratum
combinatorics. Corollary 8.13 says that, for a recognizable divisor, this
combinatorial type depends only on the projective monodromy class.
Theorem 9.3 then constructs cones from these constancy loci. Neither says
that a cone determines an isomorphism class of stable pair.

AEGS Section 4.1 (published pp. 598–599) is more explicit: after fixing one
Kulikov model, models with the same Picard–Lefschetz transformation are
obtained by deforming the moduli of components and their gluings; by
AE23 8.11(5), $(\Gamma(X_0),R_{\mathrm{IA}})$ can be chosen the same for all
of them. The realization theorem therefore comes with a period/gluing family,
not with a single canonical stable object.

## 3. A same-combinatorics counterexample to object-level exhaustion

The following proposition rules out the assertion that choosing one affine
model for each monodromy ray exhausts stable objects, already before the
extra Coble root is introduced.

**Proposition 3.1.** In the degree-two Enriques stable-pair theory there are
non-isomorphic Type II stable limits for which the same Picard–Lefschetz
transformation can be used and for which the AEGS divisor-model combinatorics
$(\Gamma(X_0),R_{\mathrm{IA}})$ and the stable combinatorial type can be
chosen identically. Consequently an enumeration of monodromy invariants and
finite affine decoration types is not an exhaustion of stable-limit
isomorphism classes.

**Proof.** Work on the normalized closure $B^\nu$ in the proof of AEGS
Theorem 5.9. It carries the induced universal family of stable K3 pairs and
has a finite classifying map to the Enriques stable-pair compactification;
the proof also constructs its map to Baily–Borel. Take a one-dimensional
Type II Baily–Borel boundary component. Such a component is a modular curve:
a finite-index subgroup of $\mathrm{SL}_2(\mathbb Z)$ acts on the upper-half
plane, so the classical nonconstant modular $j$-function descends to it.
Choose uncountably many points of $B^\nu$ over that boundary component with
pairwise different $j$-invariants and restrict the universal stable K3 pair
to them.

The published proof of Theorem 5.9 recovers this modulus from the Enriques
quotient of the stable pair: either from an elliptic double curve, or from
the double cover of $\mathbb P^1$ branched at the four distinguished $A_1$
points on a rational double curve. Their Enriques stable limits are therefore
pairwise non-isomorphic.

For each chosen point, arc selection inside $B^\nu$ gives a curve through it
whose punctured part lies in the interior. Restricting the universal K3
family to that curve supplies an actual degeneration with the chosen stable
limit; no dominance or generic-fibre lifting assertion is used here. After
finite base change, take a divisor model and a marking. Its
Picard–Lefschetz transformation is an integral operator on the fixed K3
lattice. There are only countably many such operators. Hence one operator
occurs for two chosen limits with different $j$. Their monodromy invariants
therefore have the same projective class, and their degenerations are Type
II.

AEGS Section 4.1, citing AE23 Theorem 8.11(5), allows
$(\Gamma(X_0),R_{\mathrm{IA}})$ to be chosen identically for all models with
this fixed transformation. AE23 Corollary 8.13 also gives the same stable
combinatorial type, in the precise sense of Definition 8.12. Yet AEGS
Theorem 5.9 recovers different $j$-invariants, so the two stable pairs are
not isomorphic. QED.

This is a countermodel to the proposed use of the published source theorem as
an object-exhaustion theorem; it is not a counterexample to #669 itself or to
a future Coble tuple that includes full period and gluing data.

This is consistent with semitoroidal exhaustion: a cone indexes a stratum,
and the map from that stratum to stable combinatorial types can be constant
while its points vary. It is incompatible with deleting the component period
and gluing parameters from #669. Adding a finite list of schematic Coble
root decorations does not remedy this argument; only data capable of
recording the actual continuous periods and gluings can do so.

For Type III, ABE22 Theorem 5.16 already explains the parallel local issue:
the triangulated sphere determines a central fibre only up to topologically
trivial deformations. Proposition 3.1 is the stronger global Type II fact:
even the stable combinatorial type can be equal while the stable objects are
unequal.

## 4. The 245 action obstruction is not repaired by triangulation

At the displayed null invariant
$$
\lambda=\alpha_1+\alpha_3+2(\alpha_4+\cdots+\alpha_{16})
       +\alpha_{17}+\alpha_{19},
$$
the accepted arithmetic gives $\lambda^2=0$ and hence Type II. I use that
arithmetic only to identify the type; I do not use the retracted marked arc.
The relevant direct action is written
$\iota_{\mathrm{Co}}=w_{\alpha_{10}}\iota_{\mathrm{En}}$, where
$w_{\alpha_{10}}$ is the reflection in a $(-2)$-class.

**Proposition 4.1.** Let $X$ be a smooth projective surface carrying
irreducible curves $C_9,C_{10},C_{11}$ with classes
$\alpha_9,\alpha_{10},\alpha_{11}$ such that
$$
\alpha_9^2=\alpha_{10}^2=\alpha_{11}^2=-2,\qquad
(\alpha_9,\alpha_{10})=(\alpha_{10},\alpha_{11})=1,
\qquad (\alpha_9,\alpha_{11})=0.
$$
Then no automorphism acts as $w_{\alpha_{10}}$, and, with the AEGS sign
convention $\iota_{\mathrm{En}}=-J$, no automorphism acts as
$w_{\alpha_{10}}\iota_{\mathrm{En}}$. The same composite is excluded under
the opposite sign convention. Thus a root-effective AEGS model cannot simply
be declared to carry the regular direct Coble involution as well as the
regular Enriques involution.

**Proof.** Since $\alpha_{10}^2=-2$,
$$
w_{\alpha_{10}}(\alpha_9)=\alpha_9+\alpha_{10},\qquad
(\alpha_9+\alpha_{10},\alpha_9)=-2+1=-1.
$$
A regular automorphism would send $C_9$ to an irreducible curve of class
$\alpha_9+\alpha_{10}$, distinct from $C_9$ because the classes differ. Two
distinct irreducible curves on a smooth projective surface meet
nonnegatively, a contradiction.

Under $J(\alpha_k)=\alpha_{20-k}$ and $\iota_{\mathrm{En}}=-J$,
$$
(w_{\alpha_{10}}\iota_{\mathrm{En}})(\alpha_9)
 =-w_{\alpha_{10}}(\alpha_{11})
 =-(\alpha_{10}+\alpha_{11}).
$$
An automorphism would map the effective curve $C_9$ to an effective curve in
the negative of a nonzero effective class; intersection with an ample divisor
makes this impossible. Under the opposite convention
$\iota_{\mathrm{En}}=J$, the same composite sends $\alpha_{10}$ to
$-\alpha_{10}$, giving the same effectivity contradiction. QED.

This proposition is conditional only on the explicitly stated effective
curves, not on a chamber or on a global smoothing realization. It does not
prove that no modified model exists. It proves that #669 must construct the
appropriate contracted/dlt modification and then transport the action,
polarization, fixed locus and conductor. A symmetric picture of
$B(\lambda)$ has no bearing on the intersection-number contradiction.

## 5. What the #655 triangulation argument does prove

The following is a checked restatement of the conditional proposition posted
in the #655 discussion; it is not a published Coble realization theorem.

**Proposition 5.1.** Let $B$ be a compact singular integral-affine surface
presented by a finite rational affine triangulation, with singularities at
vertices. Let a finite group $G$ act by rational integral-affine
automorphisms preserving the singular sector data, and let $Z$ be a finite
$G$-invariant rational piecewise-affine graph having a finite rational
polygonal common subdivision with the triangulation. After sufficiently
divisible dilation, $B$ has a $G$-invariant triangulation into unimodular
lattice triangles having the dilated graph in its one-skeleton.

**Proof.** Overlay the triangulation, its finitely many translates, and $Z$.
The hypothesis gives a $G$-invariant rational polygonal cellulation. Take a
barycentric subdivision. Barycentres are affine-invariant, and a simplex is a
flag of cells of different dimensions, so an element stabilizing a simplex
fixes each of its vertices. It then fixes that simplex pointwise.

Choose a dilation clearing the finitely many denominators of all vertices and
of the translations in the finitely many charts and group elements. Insert
all lattice points on every edge, in their affine order. This is invariant
and agrees along glued edges. In one triangle of each $G$-orbit, insert all
interior lattice points and triangulate the resulting finite point
configuration without adding vertices. Transport it by $G$; pointwise
stabilizers make this well-defined, and the common edges already agree.

Every resulting triangle is empty of nonvertex lattice points. If its
vertices are $0,u,v$ and $|\det(u,v)|>1$, a nonzero lattice point has a
representative $au+bv$ with $0\le a,b<1$. If $a+b\le1$ it lies in the
triangle; if $a+b\ge1$, then $u+v-(au+bv)$ does. It is not a vertex,
contradicting emptiness. Hence $|\det(u,v)|=1$, as required. QED.

For a ray-based degeneration, the permitted dilation is compatible with
finite base change: $t=s^m$ replaces $N=\log T$ by $mN$ and $\lambda$ by
$m\lambda$. AEGS Remark 4.2 and the proof of Proposition 4.8 similarly allow
additional divisibility to place a fixed circle in the skeleton.

The missing hypothesis is exactly the mathematical heart of #655: construct
from the Coble root a rational affine representative (or collision with full
component data), identify its class and the cusp stabilizer action, and prove
that it is realized by the intended degeneration. Proposition 5.1 does not
construct that graph, a smoothing, a line bundle, a root-effective algebraic
curve, or an involution. It also gives no object-exhaustion statement; the
counterexample in Proposition 3.1 explains why.

The posted fixed-scale square example is independently correct: for
$[0,1]^2$ with $(x,y)\mapsto(1-x,y)$, the only two diagonal triangulations
are exchanged, and the fixed line $x=1/2$ contains no lattice edge. Thus
some dilation or subdivision genuinely is necessary in general; this example
is not asserted to be a Sterk or Coble sphere.

## 6. The global closure alternative and its exact limitation

A different use of AEGS Theorem 5.9 avoids hand-selecting one Kulikov model
for each ray: restrict the stable K3 closure, extend the generic involution on
the universal stable family, and quotient. This is a legitimate exhaustion
mechanism **for the Enriques stable-pair compactification itself**. It does
not contradict Proposition 3.1, since that proposition concerns object labels
within a stratum.

For full direct #669, however, two further conclusions cannot be read out of
that proof:

1. The generic resolved/contracted Coble family maps, exact essential images,
   and isomorphism sheaves must be supplied before its set-theoretic stable
   closure is identified with the stated direct moduli problem. The current
   #666 body still asks for precisely these comparisons; the separate
   resolved and contracted log volumes are not interchangeable.
2. Even after such a map is supplied on a selected family, Theorem 5.9 does
   not by itself give the direct root-effective modified Kulikov/dlt model,
   its componentwise Coble-modified action, the branch/conductor
   computation, or the stable contraction. Proposition 4.1 shows why the
   necessary action step is nontrivial at 245, and Proposition 3.1 shows why
   a fan stratum does not identify the actual stable object.

Accordingly this note does not claim that the global closure strategy is
impossible. It says that invoking it as a substitute for the required
marked-family comparison and modified-action construction omits exactly the
uncheckable steps, rather than proving them.

## 7. Precise outcome and residual obligation

The sources reduce #655's purely combinatorial subdivision problem to
Proposition 5.1 once a genuine marked rational affine object is supplied.
They do not currently supply that object through #785. A future full proof
must therefore establish all three of the following non-interchangeable
steps:

* a genuine Coble-decorated affine object, including component line bundles,
  surgeries/collisions and a proved root representative, for every relevant
  Type II/III locus;
* its algebraic realization on a root-effective modified model with the
  prescribed regular Coble action and correct integral marking (the
  obstruction in Proposition 4.1 must be addressed rather than renamed);
* realization **and exhaustion with component periods and gluing**, followed
  by the direct dlt quotient and stable contraction (Proposition 3.1 shows
  that combinatorial constancy is insufficient for the last phrase).

No smaller polygon, chamber, fan, abstract central equation, or Enriques
quotient classification answers those steps. I make no novelty claim for
the already published AEGS/AE results or for the elementary effectivity and
subdivision calculations. What is new in this direction's audit is the
explicit separation of the conditional triangulation theorem from the still
missing Coble realization, together with the same-combinatorics
non-isomorphism argument and the root-action obstruction applied to the
proposed shortcut. Full #669 remains open.

## Primary sources checked

* AEGS (Alexeev–Engel–Garza–Schaffler), *Compact moduli of Enriques surfaces
  of degree 2*, Nagoya Math. J. 259 (2025), DOI `10.1017/nmj.2025.10`,
  publisher PDF: Sections 4.1–4.4, Theorem 4.4, Proposition 4.5,
  Theorem 4.6, Proposition 4.8, Corollary 4.9, Remark 4.11, and
  Theorem 5.9 including the published Type II modulus paragraph absent from
  arXiv v2.
* AE23, *Compact moduli of K3 surfaces*, arXiv:2101.12186v3: Theorem 8.11,
  Definition 8.12, Corollary 8.13, and Theorem 9.3 at their stated
  recognizability hypotheses.
* AE22, *Compactifications of moduli spaces of K3 surfaces with a
  nonsymplectic involution*, arXiv:2208.10383v2: Theorem 8.3 and its period
  proof; deposited TeX label `smoothable`.
* Alexeev–Brunyate–Engel (ABE22), *Compactifications of moduli of elliptic K3
  surfaces*, deposited source for Theorem 5.16 (`thm:ias-to-kulikov`).
* Live issues `#669`, `#785`, `#655`, and `#666`, including all #785/#655
  comments, read through the public GitHub API on 2026-12-02.
* Assigned worktree sources: `stable-limits/ias.md`,
  `degenerations/divisor-and-dlt-models.md`,
  `heegner-report/.../integral-affine-structures-dlt-quotients-and-stable-models.md`,
  `lattices-and-moduli/moduli-construction/the-moduli-functor.md`, and
  `research/669-full-degeneration/{problem,proof}.md`.
