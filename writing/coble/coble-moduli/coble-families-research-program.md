---
unit: research-program
status: partial
tags:
- coble
- moduli
- ksba
- recognizable-divisor
notes: |-
  Provenance: `/home/dzack/gitclones/diss/100-corpus/100-data/dzg-research/research-statements/canonical/my_research_statement/ResearchStatement.md`, section "Future Work / Coble surfaces with $1\leq n\leq 10$ boundary components".
  Not in the dissertation.
  Lattice data: [the Coble lattice table](#sec-coble-lattice-table), from Cossec--Dolgachev--Liedtke, Enriques Surfaces I, Table 5.1, p. 553.
---

# The research program for $F_{\Co,n}$, $2 \leq n \leq 10$ {#sec-coble-families-research-program}

## Setting

::: {.definition #def:coble-boundary-family title="Families with $n$ Coble boundary components" defines="Coble family with $n$ boundary components; mc-m-co-n-bdry|$\mcM_{\Co,n}^{\mathrm{bdry}}$"}

Over a @{term:def:calculus-integrable/complex-scheme} $B$, a @term:def:coble-boundary-family is a smooth proper family of algebraic spaces $S\to B$ whose @{term:def:base-scheme/geometric-fibres} are @{term:def:terminal-coble-surface/terminal-coble-surfaces} of K3 type (@def:terminal-coble-k3-type) with exactly $n$ @{term:def:coble-boundary-component/boundary-components}. These families, with cartesian @{term:def:isomorphism-of-objects/isomorphisms}, define $\mcM_{\Co,n}^{\mathrm{bdry}}$ on the fppf site. An ordering of the @{term:def:coble-boundary-component/boundary-components}, a double cover, and a @{term:def:numerical-polarization/polarization} are separate extra data.
:::

Here $n$ in the [source]{.other-sense} programme's notation $F_{\Co,n}$ counts @{term:def:coble-boundary-component/boundary-components}; the subscript $2$ in the degree-two polarized space $F_{\Co,2}$ elsewhere in the book counts the @{term:def:numerical-polarization/degree} of a @{term:def:numerical-polarization/polarization}. We use $\mcM_{\Co,n}^{\mathrm{bdry}}$ for the surface-family problem and display the @{term:def:group/group} in each @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotient.

::: {#cons:coble-set-lattices .construction title="The lattices from a Coble set" defines="$M$; n|$N$"}

Let $S$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with $n$ @{term:def:coble-boundary-component/boundary-components}, and let $X$ be its @{term:not:coble-ten-point-blowup/k3-double-cover}, branched along $C = C_1 + \cdots + C_n$.
For a general such $S$, $\Pic(X)$ is the $2$-elementary @{term:def:lattice/lattice} @{term:cons:coble-set-lattices} of @tbl-coble-lattices with invariants $(r,a,\delta) = (10+n,\, 12-n,\, \delta)$.
The period-domain construction of @sec-moduli-construction applies to $N = M^{\perp\lkt}$. Its [comparison]{.other-sense} with $\mcM_{\Co,n}^{\mathrm{bdry}}$ is @qst:coble-n-moduli-comparison; the @{term:def:lattice/lattice} table alone does not specify the denominator @{term:def:group/group} or a moduli functor.
:::

::: {.corollary #cor:coble-lattices-genus-zero title="The Coble lattices have $g = 0$"}

For each @{term:def:lattice/lattice} $M$ of @tbl-coble-lattices, the invariant $g = \tfrac12(22-r-a)$ of @prop:nikulin-fixed-locus is $0$, and $k = \tfrac12(r-a) = n-1$.

:::

::: {.proof proves="cor:coble-lattices-genus-zero"}

By @prop:coble-table-invariants, $r = 10+n$ and $a = 12-n$, so $22-r-a = 0$ and $r-a = 2n-2$.

:::

::: {.proposition #prop:coble-families-in-enriques-moduli title="The lattice-polarized Coble loci in Enriques period space"}

In the notation of [@CDL25, §5.4], the @{term:def:ample-line-bundle} lattice-polarized K3 functor $\mathrm{K3}_{M_1}^{a}$ for $M_1=E_{10}(2)\oplus A_1$ embeds into $\mathrm{K3}_{E_{10}(2)}$; its @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} is open in $\mcm_{\mathrm{Coble}}$, and its coarse space parametrizes marked @{term:def:coble-surface/coble-surfaces} with $n=1$ [@CDL25, Proposition 5.4.6]. The following paragraph records the analogous @{term:def:period-map/period} loci for every row $M$ of @{term:def:rank-of-free-module/rank} $10+n$: they are open in @{term:def:irreducible-closed-subset/irreducible-closed-subsets} of codimension $n-1$ in $\Gamma^\sharp_{\mathrm{Enr}}\backslash\mch(-2)$.
:::

::: {.proof proves="prop:coble-families-in-enriques-moduli"}
For the first row the extra $A_1$ imposes a single root hyperplane in the $E_{10}(2)$ @{term:def:hsd-period-domain/period-domain}.
Restricting to the @{term:def:ample-line-bundle} locus gives the open @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} and the marked interpretation of [@CDL25, Proposition 5.4.6].
For the remaining rows apply the extension immediately after that proposition to the @{term:def:lattice/lattices} in [@CDL25, Table 5.1].
The @{term:def:period-map/period} dimension of a @{term:def:saturation/primitive} @{term:def:rank-of-free-module/rank} $10+n$ @{term:def:numerical-polarization/polarization} is $20-(10+n)=10-n$.
The enclosing root divisor has dimension nine, giving codimension $9-(10-n)=n-1$ there.
The irreducibility and openness refer to each row separately.
:::

::: {.question #qst:coble-n-moduli-comparison title="Surface families, K3 covers, and period quotients for every row"}


Research: [research#675](https://github.com/dzackgarza/research/issues/675), [research#870](https://github.com/dzackgarza/research/issues/870).

Established intrinsic @{term:def:period-map/period} [comparison]{.other-sense}. Dai--Yoshikawa [@DY22, Definition 2.6, equation (2.2), and Theorem 2.10] identify the @{term:def:isomorphism-of-objects/isomorphism} classes of good index-two log @{term:def:enriques-surface/enriques-surfaces} with $n$ singular points (and fixed parity at $n=8$) with the @{term:def:hsd-arithmetic-subgroup/arithmetic} open @{term:def:hsd-period-domain/period} locus. By @thm:coble-log-enriques-resolution(3), contracting exactly the entire boundary of a @{term:def:terminal-coble-k3-type/terminal-coble-surface-of-k3-type} gives such a surface, and @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} recovers it. Their proof uses the resolved [canonical]{.other-sense} K3 cover and the inverse construction by quotient and contraction, citing Zhang [@Zha98, Lemmas 1.4 and 2.1] and Yoshikawa [@Yos04, Theorem 1.8]. In the notation of @prop:coble-n-twist-form, their half-form @{term:def:lattice/lattice} is $B_n$ and their norm-minus-one arrangement is the norm-minus-two arrangement in $N_n=B_n(2)$. Thus the set of unlabelled, unpolarized complex @{term:def:isomorphism-of-objects/isomorphism} classes is identified with
$$
\Orth^+(N_n)\backslash\qty{\bD^+(N_n)\setminus\bigcup_{\substack{v\in N_n\\v^2=-2}}v^\perp},
$$
where $\bD^+(N_n)$ is one connected component and $\Orth^+(N_n)$ @{term:def:group-orbit/preserves} it. This includes both eight-boundary rows. The theorem also gives holomorphic @{term:def:period-map/period-maps} for holomorphic families of the contracted surfaces. For the smooth K3 pair moduli, Alexeev--Engel--Han, “Compact moduli of @{term:def:k3-surface/k3-surfaces} with a nonsymplectic automorphism”, [arXiv:2110.13834v2, Theorem 2.9 and Remark 2.11](https://arxiv.org/pdf/2110.13834v2#page=6), distinguish the bijective @{term:def:period-map/period-map} from the coarse space of the separated quotient. Neither identification by itself determines integral monodromy, a family-level @{term:def:equivalence-of-objects} for the @{term:def:coble-surface} functor, or the embedding-dependent and polarized @{term:def:group/groups}. The remaining [comparisons]{.other-sense} below are not a request to reprove the published pointwise @{term:def:period-map/period} theorem.

For every $n$, compare $\mcM_{\Co,n}^{\mathrm{bdry}}$ with the moduli problems retaining the K3 cover and @{term:def:endomorphism-monoid/involution}, an ordering of the @{term:def:coble-boundary-component/boundary-components}, an invariant-lattice marking, or a chosen @{term:def:numerical-polarization/polarization}. Construct the forgetful @{term:def:cells/morphisms} on families and determine their inertia and @{term:def:base-scheme/geometric-fibres}. In particular, establish formation of the relative anti-bicanonical divisor and its double cover under @{term:def:base-scheme/base-change}, and identify the descent obstruction for lifting a surface family to a cover family.

For each resulting connected component, determine the open @{term:def:hsd-period-domain/period} locus, the universal integral or @{term:def:projective-action/projective-monodromy} @{term:def:permutation-representation/representation} on the object on which it is defined, and its relation to the @{term:def:arithmetic-group} of @prop:coble-families-in-enriques-moduli. State separately any stack @{term:def:equivalence-of-objects}, rigidification, coarse-space identification, or normalization. At $n=8$, retain both coparities $(18,4,0)$ and $(18,4,1)$ and determine their geometric components. These [comparisons]{.other-sense} are prerequisites for assigning cusp counts or a compactification to the surface-family problem.
:::

## The row of Nikulin's triangle {#sec-coble-row}

The @{term:def:lattice/lattices} of @tbl-coble-lattices form the $g=0$ row of Nikulin's triangle.

::: {.notation #not:the-triangle-and-its-edge title="The triangle and its edge" defines="Nikulin triangle; r-a-delta|$(r, a, \delta)$; t-plus-t|$(t_+, t_-)$"}

For an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} $S$ write @{term:not:the-triangle-and-its-edge/r-a-delta} for the @{term:def:rank-of-free-module/rank}, the @{term:def:coble-discriminant-forms} $a(S)$ of @def:p-elementary and the @{term:def:lattice-coparity} $\delta_S$, and $(t_+, t_-)$ for its @{term:def:signature}; thus $r = t_+ + t_-$.
Nikulin's Theorem 3.6.2 [@Nik80, Thm. 3.6.2, printed pp. 144--145] gives the conditions for the existence of an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} with prescribed $(\delta; t_+, t_-, a)$, and it determines the @{term:def:lattice/lattice} up to isometry once $t_+ > 0$ and $t_- > 0$.
The two conditions used below read $a \leq t_+ + t_-$ and $t_+ + t_- + a \equiv 0 \pmod 2$.

On the rows of @tbl-coble-lattices the @{term:def:lattice/lattice} $M$ is $\Pic(X)$ of the K3 cover, so it contains the @{term:def:ample-line-bundle/ample-class} of @prop:nikulin-fixed-locus and lies in $H^{1,1}(X)$ of @{term:def:signature} $(1,19)$; hence $t_+ = 1$ and $t_- = r - 1$.
With $t_+ = 1$ the two conditions become $a \leq r$ and $r + a \equiv 0 \pmod 2$, and the fixed-locus formula $g = \tfrac12(22 - r - a)$, $k = \tfrac12(r - a)$ of @prop:nikulin-fixed-locus, whose $g$ is a genus and so is not negative, adds
$$
a \leq r, \qquad r + a \leq 22 .
$$
The region these bound in the $(r, a)$-plane is the triangle; its @{term:def:facet-maximal-face/edge} $r + a = 22$ is the $g = 0$ row, and every row of @tbl-coble-lattices satisfies $r + a = 22$ by @cor:coble-lattices-genus-zero.
:::

::: {.theorem #thm:coble-row-is-g-zero title="The $g = 0$ row, and the rows of the Coble table"}

Let $M$ be an @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattice} of @{term:def:signature} $(1, r-1)$ with invariants $(r, a, \delta)$ and $r + a = 22$, and suppose $M = \Pic(X)$ for a @{term:def:k3-surface/k3-surface} $X$ with a non-symplectic @{term:def:endomorphism-monoid/involution} acting as $-\id$ on $T(X)$ (@prop:nikulin-fixed-locus).

1. Then either $\delta = 1$ and $2 \leq a \leq 11$, or $\delta = 0$ and $a = 4$.
2. The eleven triples so obtained are $(11,11,1)$, $(12,10,1)$, $(13,9,1)$, $(14,8,1)$, $(15,7,1)$, $(16,6,1)$, $(17,5,1)$, $(18,4,0)$, $(18,4,1)$, $(19,3,1)$ and $(20,2,1)$, and each is the invariant data of exactly one isometry class.
3. They are the rows of @tbl-coble-lattices.
:::

::: {.proof proves="thm:coble-row-is-g-zero"}

$M$ is @{term:def:even-lattice/even} and @{term:def:saturation/primitive} in $\lkt$ of @{term:def:rank-of-free-module/rank} $r$, so $N \definedas M^{\perp\lkt}$ is @{term:def:even-lattice/even} of @{term:def:rank-of-free-module/rank} $22 - r = a$ and @{term:def:signature} $(2,\, 19 - (r-1)) = (2,\, a-2)$, and its discriminant form is $q_N \cong -q_M$ [@Nik80, Cor. 1.6.2, printed p. 112].
So $N$ is $2$-elementary with $a(N) = a$ and $\delta(N) = \delta$, and two applications of @thm:two-elementary-classification are needed: one to $M$, with $(\delta; t_+, t_-, a) = (\delta; 1, 21-a, a)$, and one to $N$, with $(\delta; 2, a-2, a)$.

*On $M$.* The condition $a \leq t_+ + t_-$ reads $a \leq 22 - a$, and the parity condition reads $22 \equiv 0$.
The conditions attached to $a = 0$ and to $a = 1$ exclude both: at $a = 0$ the condition is $\delta = 0$ with $t_+ - t_- \equiv 0 \pmod 8$, but $1 - 21 = -20 \equiv 4 \pmod 8$; at $a = 1$ it is $t_+ - t_- \equiv \pm 1 \pmod 8$, but $1 - 20 = -19 \equiv 5 \pmod 8$.
For $\delta = 0$ the condition $t_+ - t_- \equiv 0 \pmod 4$ reads $a - 20 \equiv 0 \pmod 4$, which at $a = 11$, the only $a$ with $a = t_+ + t_-$, fails; so no $\delta = 0$ row has $a = 11$.

*On $N$.* The condition $a \leq t_+ + t_-$ is an equality, $a \leq 2 + (a-2)$, and the parity condition is $2a \equiv 0$.
The condition attached to $a = t_+ + t_-$ therefore holds identically on $N$, and for $\delta = 0$ the two conditions read $2 - (a-2) = 4 - a \equiv 0 \pmod 8$, that one, and $4 - a \equiv 0 \pmod 4$.
Since $N$ is a @{term:def:lattice/lattice} of @{term:def:signature} $(2, a-2)$, one has $a \geq 2$, which excludes $a = 0$ and $a = 1$ a second time.

So $\delta = 1$ gives $2 \leq a \leq 11$, that is the ten triples $(22-a,\, a,\, 1)$; and $\delta = 0$ gives $a \equiv 0 \pmod 4$ from $M$ and $a \equiv 4 \pmod 8$ from $N$, hence $a = 4$ and $r = 18$, the single triple $(18,4,0)$.
Uniqueness is the uniqueness clause of @thm:two-elementary-classification, applicable to $M$ because $t_- = 21 - a \geq 10 > 0$.
Each triple is a row of @tbl-coble-lattices by @prop:coble-table-invariants.
:::

::: {.corollary #cor:coble-row-ten-and-eleven title="Ten values of $n$, eleven lattices"}

Write $n \definedas 12 - a$. The ten triples with $\delta = 1$ are the @{term:def:lattice/lattices} $(10+n,\, 12-n,\, 1)$ for $n = 1, \dots, 10$, and the eleventh is $(18,4,0)$, which has $n = 8$.
Hence @tbl-coble-lattices has one row for each $n$ from $1$ to $10$ and two rows at $n = 8$, the family $(10+n,\, 12-n,\, \delta)$ is a family of ten values of $n$ and eleven @{term:def:lattice/lattices}, and the "ten @{term:def:lattice/lattices}" of the programme's organizing observation counts $n$ and not @{term:def:lattice/lattices}.
@sec-coble-two-rows-at-eight gives the @{term:def:lattice/lattice} and geometric reasons for the two rows at $n = 8$.
The triple $(14,8,0)$ lies on the @{term:def:facet-maximal-face/edge} and is a @{term:def:lattice/lattice}, but it is not one of the eleven: by (2) of the proof the complement $N$ of $(14,8,0)$ would be an @{term:def:even-lattice} of @{term:def:signature} $(2,6)$ with $(\delta; t_+, t_-, a) = (0; 2, 6, 8)$, and the condition attached to $a = t_+ + t_-$, which holds there with equality, requires $2 - 6 = -4 \equiv 0 \pmod 8$, which fails.
:::

::: {.proof proves="cor:coble-row-ten-and-eleven"}

The substitution $n = 12 - a$ bijects $\{2, \dots, 11\}$ with $\{10, \dots, 1\}$ and carries $(22-a, a, 1)$ to $(10+n, 12-n, 1)$; $a = 4$ is $n = 8$.
The exclusion of $(14,8,0)$ is the computation of the proof of @thm:coble-row-is-g-zero read at its complement.
:::

::: {.remark #rmk:coble-row-forces-the-cdl-corrections title="The row forces the two corrections to the published table"}

The two entries of [@CDL25, Table 5.1, p. 553] that @prop:coble-table-cdl-corrections corrects are forced by @thm:coble-row-is-g-zero rather than independent repairs: at $n = 2$ the row carries $a = 10$, so the @{term:def:lattice/lattice} $\mathrm{E}_{10}(2)\oplus \mathrm{A}_1^{\oplus 2}$ of @{term:def:coble-discriminant-forms} $12$ that the proposition rules out cannot be its entry, and at $n = 10$ the row carries $a = 2$ and hence $r = 20$, so the number of blown-up points is $19$ and not the $20$ that the table prints.
:::

## Boundary classification, polarizing divisors, and compactifications

### The Baily--Borel boundaries {#sec-coble-n-boundaries}

::: {.proposition #prop:coble-n-twist-form title="The period lattice of every Coble family is a twist of a unimodular lattice"}

For each row of @tbl-coble-lattices let $M_n$ be the @{term:def:lattice/lattice} $M$ and $N_n = M_n^{\perp\lkt}$ its @{term:def:orthogonal-complement/orthogonal-complement} (@prop:coble-table-invariants).
Then $N_n = B_n(2)$ with $B_n$ unimodular of @{term:def:signature} $(2,\, 10-n)$: $B_n = \latI_{2,10-n}$ in the ten rows with $\delta = 1$ and $B_n = U^{\oplus 2}$ in the row $(18,4,0)$.
Consequently:

1. $A_{N_n} \cong B_n/2B_n$, and under this identification the @{term:def:discquad}, in the square-norm convention with values in $\QQ/2\ZZ$, is $q_{N_n}([x/2]) = \tfrac12 b_{B_n}(x,x) \bmod 2\ZZ$ and the @{term:def:discriminant-rep/discriminant-representation} is reduction modulo $2$;
2. every @{term:def:saturation/primitive-vector} $v\in N_n$ has @{term:def:lattice-divisibility/divisibility} exactly $2$ in $N_n$, so the class $[v/2]\in A_{N_n}$ is defined and nonzero;
3. $\bD(N_n)$ has complex dimension $10 - n$.
:::

::: {.proof proves="prop:coble-n-twist-form"}

The complement column of @tbl-coble-lattices is @prop:coble-table-invariants, namely $N_n = \latI_{2,10-n}(2)$ in the ten rows with $\delta = 1$, and $N_n = U(2)^{\oplus 2} = (U^{\oplus 2})(2)$ in the row $(18,4,0)$, whose @{term:def:negative-index/negative-index} is $10 - 8 = 2$.
The @{term:def:lattice/lattice} $\latI_{2,10-n}$ is @{term:def:odd-lattice/odd} unimodular of @{term:def:signature} $(2, 10-n)$ and $U^{\oplus 2}$ is @{term:def:even-bilinear-form/even} unimodular of @{term:def:signature} $(2,2)$, so in each row $N_n = B_n(2)$ with $B_n$ unimodular of that @{term:def:signature}.

(1) For a unimodular $B$ the @{term:def:dualizable-object/dual} of $T = B(2)$ is $\tfrac12 B$: the form of $T$ is $2b_B$, its inverse form is $\tfrac12 b_B^{-1}$, and in a @{term:def:based-module} of $B$ the matrix of $b_B^{-1}$ is unimodular; so
$$
A_T = (\tfrac12 B)/B \cong B/2B .
$$
For $x\in B$ one has $(x/2,x/2)_T = \tfrac14\cdot 2b_B(x,x) = \tfrac12 b_B(x,x)$, which gives the stated quadratic form modulo $2\ZZ$.
An isometry of $T$ is an isometry of $B$, because the two forms differ by the scalar $2$, and it carries $\tfrac12 v$ to $\tfrac12 gv$; so its action on $A_T$ is its own reduction modulo $2$.
(2) A @{term:def:saturation/primitive} $v\in T$ is @{term:def:saturation/primitive} in $B$, the two @{term:def:lattice/lattices} having the same underlying abelian @{term:def:group/group}; so $(v,B) = \ZZ$ and $(v,T) = 2\,(v,B) = 2\ZZ$, that is $\divisibility_T(v) = 2$, and $[v/2]\neq 0$ because $v\notin 2B$.
(3) $\rank N_n = 12-n$ and the @{term:def:signature} of $N_n$ is $(2,\,10-n) = (2,\,(12-n)-2)$, so @prop:type-iv-dimension gives $\dim_\CC\bD(N_n) = (12-n)-2 = 10-n$.
:::

::: {.theorem #thm:coble-n-boundaries-verdict title="Arithmetic input and the low-dimensional endpoints"}

1. Every row has the discriminant description and period-domain dimension of @prop:coble-n-twist-form.
2. For $n=9$, $N_9=\latI_{2,1}(2)$ contains @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and no @{term:def:isotropic-subspace/totally-isotropic} plane. Its @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotients therefore have only zero-dimensional Baily--Borel @{term:def:hsd-boundary-component/boundary-components}.
3. For $n=10$, $N_{10}=\latI_{2,0}(2)$ is @{term:def:definiteness/positive-definite}. A chosen component of its @{term:def:hsd-period-domain/period-domain} is a point and has no Baily--Borel boundary.
4. For the @{term:def:invariant_coinvariant_lattices/invariant-lattices} $M=(17,5,1),(18,4,1),(19,3,1)$, $W_r(M)$ has infinite @{term:def:index} in $\Orth(M)$. Its fundamental chamber and @{term:def:reflection-in-a-vector/reflection} @{term:def:semitoroidal-compactification/semifan} still exist; this @{term:def:semitoroidal-compactification/semifan} is not a fan.
:::

::: {.proof proves="thm:coble-n-boundaries-verdict"}

(1) is @prop:coble-n-twist-form. For (2), the vector $(1,0,1)$ is @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic} in the diagonal form $\operatorname{diag}(2,2,-2)$; the @{term:def:negative-index/negative-index} bounds the dimension of a @{term:def:isotropic-subspace/totally-isotropic-subspace} by one. The boundary interpretation is the isotropic-subspace description of Baily--Borel @{term:def:hsd-boundary-component/boundary-components}. For (3), a @{term:def:definiteness/positive-definite} @{term:def:lattice/lattice} has no nonzero @{term:def:isotropic-subspace/isotropic-vector}; its two oriented positive-plane components are points. For (4), use @thm:nonreflective-r-plus-a-22 and the fundamental-chamber and reflection-semifan definitions [@AE22, §3A and Definition 3.5]. Infinite @{term:def:covolume} excludes the fan property, not the chamber.
:::

::: {.question #qst:coble-n-boundary-classification title="Complete cusp orbits and incidence for all Coble rows"}


Research: [research#675](https://github.com/dzackgarza/research/issues/675), [research#870](https://github.com/dzackgarza/research/issues/870).

For each @{term:def:group/group} determined in @qst:coble-n-moduli-comparison, classify its @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, planes, and incident flags in $N$, with integral representatives, @{term:def:group-orbit/stabilizers}, and the resulting Baily--Borel incidence. Prove the required transitivity and stabilizer-image statements for each $B_n$, as in @lem:I29-plus-line-transitivity and @lem:cusp-vector-stabilizer-image for $\latI_{2,9}$. Include both $n=8$ rows and the endpoint conclusions of @thm:coble-n-boundaries-verdict.

At each @{term:def:isotropic-subspace/isotropic} line $I$, compute the @{term:not:reflection-groups-sign-convention} $I^{\perp N}/I$, its @{term:def:reflection/reflection-group}, and the chamber or @{term:def:semitoroidal-compactification/semifan} needed for its degeneration geometry. Compare with the mirror-move boundary @{term:def:lattice/lattices} in @prop:coble-table-cusp-boundary-lattices and determine the additional @{term:def:group-orbit/orbit} data required for each moduli @{term:def:group/group}.
:::

### The ramification divisor {#sec-coble-n-recognizable}

::: {.lemma #lem:coble-cover-involution-nonsymplectic title="The covering involution is non-symplectic"}

For every $n$ the covering @{term:def:endomorphism-monoid/involution} $\sigma$ of the K3 cover $f\colon X\to S$ of @prop:coble-k3-cover is non-symplectic.
:::

::: {.proof proves="lem:coble-cover-involution-nonsymplectic"}

At a smooth point of the branch divisor $C_i\subset S$ the map $f$ is, in suitable coordinates, $(u,v)\mapsto (u,v^2)$, so $\sigma(u,w) = (u,-w)$ and $\sigma^*(\dd u\wedge \dd w) = -\dd u\wedge \dd w$.
Over $\CC$, a nonzero global holomorphic two-form on the @{term:def:k3-surface/k3-surface} is nowhere vanishing and spans $H^0(X,\Omega_X^2)$. Its [pullback]{.other-sense} by $\sigma$ is therefore a scalar multiple. At a point of the branch curve the induced action on the cotangent determinant sends $\dd u\wedge\dd w$ to its negative; evaluating the global form at that fixed point forces the scalar to be $-1$. Thus the covering @{term:def:endomorphism-monoid/involution} is nonsymplectic.
:::

::: {.theorem #thm:coble-n-recognizable-verdict title="The fixed divisor alone does not polarize the $g=0$ rows"}

The ramification divisor $R=X^\sigma=\sum_{i=1}^n\bar C_i$ is a disjoint union of smooth rational $(-2)$-curves. For every $\eps>0$,
$$
(K_X+\eps R)\cdot\bar C_i=-2\eps<0.
$$
Moreover, $\abs{mR}=\{mR\}$ for every positive integer $m$, so $R$ is not big. Thus the fixed divisor alone does not give the @{term:def:numerical-polarization/polarizing} divisor required for the stable-pair construction.
:::

::: {.proof proves="thm:coble-n-recognizable-verdict"}

The description of $R$ is @prop:coble-k3-cover(3); disjointness and $K_X=0$ give the intersection formula. If $D\sim mR$ is effective and $a_i$ is its multiplicity along $\bar C_i$, then
$$
-2m=D\cdot\bar C_i=-2a_i+(D-a_i\bar C_i)\cdot\bar C_i\geq-2a_i.
$$
Hence $a_i\geq m$ for every $i$. The effective divisor $D-mR$ is linearly trivial, so intersecting it with an @{term:def:ample-line-bundle} divisor shows it is zero. Thus $h^0(X,\mathcal O_X(mR))=1$ for all $m>0$, proving that $R$ is not big. The KSBA ampleness condition is @def:ksba-compactification.
:::

::: {.remark #rmk:coble-g-zero-outside-ae22 title="The genus hypothesis in the ramification-divisor construction"}
The identification of the @{term:def:ksba-compactification/ksba-compactification} of a family of @{term:def:k3-surface/k3-surfaces} with a non-symplectic @{term:def:endomorphism-monoid/involution} with a semitoroidal one is recorded for the families on which the fixed locus has a component of genus at least $2$, by the ramification-divisor @{term:def:semitoroidal-compactification/semifan} (see [@AE22, Thm. 9.10, printed p. 56]); the rows of @tbl-coble-lattices have $g = 0$. The same restriction is recorded in @qst:coble-nonreflective-semifans, with the reading [@AE22, §4C, printed pp. 16--17] of the ramification divisor on the line $g = 0$: there the ramification divisor is "the union of the $n$ curves $E_{2i}$", a union of rational curves and not a positive-genus component, and the recognizability theorem recorded for the fixed curve is [@AEH24, Thm. 3.24, p. 12], stated for the fixed curve of genus at least two.
:::

::: {.question #qst:coble-n-polarizing-divisor title="A polarizing divisor for the $g = 0$ rows"}


Research: [research#675](https://github.com/dzackgarza/research/issues/675).

For each row, construct a moduli problem of polarized pairs and an effective relative divisor whose K3 @{term:def:pullback-of-divisor/pullback} is a @{term:def:recognizable-divisor/recognizable} @{term:def:numerical-polarization/polarizing} divisor in the sense of @def:recognizable-divisor. Specify whether the @{term:def:numerical-polarization/polarization} is a line bundle on the total space, a relative Picard class, or a numerical class, its @{term:def:numerical-polarization/degree} and positivity, and whether the @{term:def:ksba-compactification/stable-pair} is formed on the smooth surface or a contraction. Prove the [comparison]{.other-sense} with $\mcM_{\Co,n}^{\mathrm{bdry}}$ after forgetting these data; a chosen @{term:def:numerical-polarization/polarization} need not be invariant under every automorphism of the surface without that @{term:def:numerical-polarization/polarization}.

For a proposed divisor $R+a f^*H$, the projection formula gives
$$
(R+a f^*H)\cdot\bar C_i=-2+a(H\cdot C_i),
$$
because $f_*\bar C_i=C_i$. Choosing $a$ to make these intersections positive addresses these curves only. The construction must also establish the required global positivity, relative effective divisor, and recognizability. Then determine its @{term:def:ksba-compactification/stable} limits through the integral-affine and dlt constructions, including the relevant hypotheses of @rmk:coble-g-zero-outside-ae22.
:::

### The semifans and the Coxeter fans {#sec-coble-n-semifans}

::: {.theorem #thm:coble-n-semifan-verdict title="The generalized Coxeter construction is a coarsening"}

For a @{term:def:reflection-in-a-vector/reflection} chamber $C$ and a relevant/irrelevant-root partition satisfying the generalized Coxeter construction of @def:generalized-coxeter-semifan, the @{term:def:closed-cone/cone}
$$
C_{\mathrm{gen}}=\bigcup_{w\in W_{\mathrm{irr}}}wC
$$
and its translates coarsen the @{term:def:reflection-in-a-vector/reflection} chamber decomposition. If $W_{\mathrm{irr}}=\{1\}$, the two decompositions coincide.
:::

::: {.proof proves="thm:coble-n-semifan-verdict"}

Each generalized @{term:def:closed-cone/cone} is the indicated union of @{term:def:reflection-in-a-vector/reflection} chambers [@AE22, Definition 9.1; @AEGS25, §5.2, p. 610]. For the trivial subgroup this union is $C$ itself.
:::

::: {.question #qst:coble-n-semifan-identification title="The full stable-pair and semitoroidal comparison"}


Research: [research#675](https://github.com/dzackgarza/research/issues/675).

After the family and @{term:def:group/group} [comparisons]{.other-sense}, cusp classification, and polarizing-divisor construction above, identify the normalized KSBA closure for each row with a @{term:def:semitoroidal-compactification} of its specified @{term:def:hsd-period-domain/period} quotient. For each cusp and monodromy invariant $\lambda$, construct the polarized integral-affine @{term:def:singular-integral-affine-surface/sphere} or quotient, its Kulikov or @{term:def:dlt-model}, and the @{term:def:ksba-compactification/stable-pair}. Determine the regions on which the combinatorial type is constant and verify compatibility at @{term:def:isotropic-subspace/isotropic} planes and under the @{term:def:arithmetic-group}.

Compare this geometrically determined @{term:def:semitoroidal-compactification/semifan} with the Coxeter decomposition of the actual cusp @{term:def:lattice/lattice}: determine its @{term:def:generalized-coxeter-semifan/relevant-roots} and every refinement, @{term:def:refinement-coarsening-of-fan/coarsening}, or equality. Treat non-reflective cases with their @{term:def:reflection-in-a-vector/reflection} @{term:def:semitoroidal-compactification/semifans}; @thm:coble-n-boundaries-verdict(4) supplies no obstruction to the existence of a different polarized compactification. The compactification and boundary classification are required for all eleven rows, including the zero-dimensional endpoint. See also @qst:semifan-poset-position and @qst:coble-nonreflective-semifans.
:::

Related: The Coble cusp correspondence and the @{term:def:cells/morphism} chain (@sec-cusp-correspondence-morphism-chain), Moduli of @{term:def:halphen-surface-index/index} 2 Halphen and @{term:def:halphen-surface-index/rational-elliptic-surfaces} (@sec-halphen-index-2-moduli-program), The @{term:def:nodal-enriques-surface/nodal} Enriques moduli program (@sec-nodal-enriques-moduli-program).
