# The original global dlt question: the Enriques exception and the fixed-root repair

## Scope and conclusion

This note treats the hypotheses of
`qst:coble-global-dlt-realization` at the recorded revision
`82660b1eafa1416543349291b2be089df496e4e6`.
It assumes the actual adapted Kulikov family in that question.
Neither an analytic period arc nor the existence of a stable
completion constructs that model. The Type III proof below
allows several irreducible double curves between two components.

Let the Kulikov family and the notation be those of that question. Thus
$\iota=\iota_{\mathrm{Co}}$ negates a relative canonical generator, every fixed
point lies in the reduced divisorial fixed locus $\mathcal E$, and
$\mathcal P\geq\mathcal E$ is invariant, effective Cartier, flat, relatively
big and nef, and contains no central stratum. There are two conclusions.

1. **Fixed-root repair.** If $\mathcal E_\eta\neq\varnothing$, then condition
   (A) is automatic. Consequently the already established quotient calculation
   proves that the unmodified quotient pair is globally dlt for sufficiently
   small $\epsilon$. More precisely, the hypotheses imply
   $$\neg(\mathrm A)\quad\Longrightarrow\quad \mathcal E=\varnothing.$$
   In the exceptional case the action is fixed-point free on the whole total
   family and the generic quotient is Enriques.
2. **A proper counterexample to the literal assertion allowing
   $\mathcal E=\varnothing$.** AEGS Example 4.16, together with Proposition
   4.8, gives a genuine marked Type II Enriques-K3 divisor model satisfying
   every stated hypothesis with $\mathcal E=\varnothing$, but its unmodified
   pair with the reduced central fibre adjoined is not globally dlt.

The exact false literal clause is **“the actual, unmodified quotient pair is
globally dlt”**. Relative positivity, adaptedness of $\mathcal P$, and slc of
the central fibre do not fail in this example. If the phrase “prescribed root”
is intended to include nonemptiness of the fixed divisor, then the
counterexample is outside that intended scope, and conclusion (1), rather than
the counterexample, applies.

## 1. Two preliminary facts about the fixed divisor

Write $q:\mathcal X\to\mathcal V$ and $Z=V_0$. Since $q^*t=t$ and quotient
commutes with base change for this finite group, $q^*Z=X_0$ as reduced Cartier
divisors. A vertical ramification prime would have ramification index two and
would therefore occur with multiplicity at least two in $q^*Z$, contradicting
reducedness of $X_0$. Hence
$$\mathcal E\ \text{has no vertical prime component}. \tag{1}$$

The fixed locus of a finite automorphism of a smooth complex variety is
smooth. Every component of $\mathcal E$ is therefore a regular horizontal
surface. Restriction of the uniformizer $t$ is nonzero on each such component
and hence is a nonzerodivisor in its regular local rings. This proves flatness
of $\mathcal E/A$. It is proper because it is closed in $\mathcal X$. In
particular,
$$\mathcal E_\eta\neq\varnothing
  \quad\Longrightarrow\quad \mathcal E_0\neq\varnothing. \tag{2}$$

I also use the **swapped-branch fixed-point observation**. Let
\(D\) be a smooth irreducible double curve preserved by the
involution, with its two incident central components exchanged.
At a fixed point \(p\in D\), the smooth divisorial fixed locus
gives tangent eigenvalues \((1,1,-1)\) on the threefold. The
two exchanged normal directions to \(D\) contribute eigenvalues
\((1,-1)\). Hence the derivative on \(T_pD\) is \(+1\).
A finite-order automorphism of a smooth curve is locally
linearizable: averaging a local coordinate over its finite
group with the derivative character gives an equivariant
coordinate. Thus its restriction to \(D\) is the identity
near \(p\), and consequently on all of \(D\).
It follows that
\[
 D\subset\mathcal E\subseteq\mathcal P,
\]
contrary to the hypothesis that \(\mathcal P\) contains no
central stratum. This argument includes fixed triple points;
it does not require a two-branch equation \(t=xy\) at \(p\).

## 2. Proof that failure of (A) forces \(\mathcal E=\varnothing\)

### Type I and Type III

Type I has only one central component, so (A) is immediate.

For Type III, assume \(\mathcal E_\eta\ne\varnothing\) and
prove (A). Let \(\Gamma\) be the dual cell complex, with one
edge for each irreducible double curve, including multiple
edges between two vertices when they occur. The Type III
classification gives \(|\Gamma|\simeq S^2\), rational
components, and rational double curves; see AET23,
Section 2A, following Definition 2.2. No connectedness of
pairwise intersections is imposed.

1. The SNC Čech resolution is
   \[
    0\longrightarrow\mathcal O_{X_0}
     \longrightarrow\bigoplus_i\mathcal O_{X_i}
     \longrightarrow\bigoplus_\alpha\mathcal O_{D_\alpha}
     \longrightarrow\bigoplus_\beta\mathcal O_{p_\beta}
     \longrightarrow0.
   \]
   Here \(D_\alpha\) runs over all irreducible double curves
   and \(p_\beta\) over all triple points. The differentials
   have the usual incidence signs, so the resolution is
   equivariant. Every positive cohomology group of the
   rational strata vanishes. Its hypercohomology therefore
   identifies, equivariantly,
   \[
      H^2(X_0,\mathcal O_{X_0})
          \simeq H^2(|\Gamma|,\mathbb C).
   \]
2. Since \(X_0\) is a principal Cartier fibre in the smooth
   total space, adjunction gives the equivariant base-change
   identification
   \(\omega_{X_0}\simeq
     \omega_{\mathcal X/C}|_{X_0}\).
   The relative canonical generator restricts to a generator
   of \(\omega_{X_0}\) and is negated by the involution.
   The connected proper reduced fibre has
   \(H^0(\mathcal O_{X_0})=\mathbb C\), so
   \(H^0(\omega_{X_0})\) is one-dimensional with eigenvalue
   \(-1\). Equivariant Serre duality on this proper
   Gorenstein surface gives eigenvalue \(-1\) on
   \(H^2(\mathcal O_{X_0})\). Thus the induced involution of
   the sphere reverses orientation.
3. Properness and (2) provide a fixed point of \(X_0\).
   Its containing open stratum is preserved, so the
   corresponding cell has a fixed barycenter in
   \(|\Gamma|\). An orientation-reversing involution of
   \(S^2\) with a fixed point is topologically conjugate to
   reflection [@CK94, arXiv:math/0303256v1,
   Theorem 4.1 and its proof, pp. 6--7].
   Its fixed set is therefore a separating simple closed
   curve, and the two complementary disks are exchanged.
4. If an edge joins distinct vertices \(v\) and
   \(\iota(v)\), its endpoints lie in those opposite
   disks. The edge must meet the fixed circle in its
   interior. The edge and its image therefore share an
   interior point; distinct open cells are disjoint, so
   this edge is itself preserved. The corresponding
   double curve \(D_\alpha\simeq\mathbb P^1\) is
   preserved with its incident components exchanged.
   An involution of \(\mathbb P^1\) has a fixed point:
   it is represented by a complex \(2\)-by-\(2\) matrix,
   which has an eigenline. The swapped-branch observation
   then contradicts adaptedness.

Thus no two distinct exchanged components meet, proving (A).
This proof uses the nonempty fixed locus; it makes no assertion
that an empty-fixed-locus Type III action satisfies (A).
Its contrapositive is the required Type III implication
\(\neg(\mathrm A)\Rightarrow\mathcal E_\eta=\varnothing\).
By (1), this also gives \(\mathcal E=\varnothing\).

### Type II

The dual complex is a segment with vertices $0,\ldots,n$, where $n$ is the
number of double curves. Its simplicial automorphism group has only the identity
and the reversal $i\mapsto n-i$. Failure of (A) forces the reversal and an
$i$ for which $i$ and $n-i$ are adjacent. Such an $i$ satisfies
$$n-i=i+1,\qquad n=2i+1. \tag{3}$$
Thus $n$ is odd. There is then no preserved vertex: $i=n-i$ would require the
nonintegral value $i=n/2$. Every central component is exchanged with another
one. There is just one preserved double curve, the middle edge; all the other
edges are exchanged in pairs.

A fixed point cannot lie in the interior of a component, since no component is
preserved. It cannot lie on an exchanged double curve either. Hence it lies on
the middle double curve. Its two incident components are exchanged, and the
swapped-branch observation again puts the whole curve in $\mathcal P$, which
is forbidden. Therefore the central action has no fixed point at all.

By (1), a nonzero $\mathcal E$ would have a horizontal component, and by (2),
if $\mathcal E_\eta$ were nonempty then $\mathcal E_0$ would be nonempty,
giving a central fixed point. Both possibilities are excluded. This proves
$\mathcal E_\eta=\varnothing$ and then $\mathcal E=\varnothing$.

Conversely, when $\mathcal E=\varnothing$, the standing fixed-point hypothesis
says that $\iota$ is free on all of $\mathcal X$. In particular the generic
non-symplectic involution is fixed-point free, so the generic K3 surface is an
étale double cover of its Enriques quotient. This completes the dichotomy.

### Consequence for a fixed root

The corresponding live book statement is
`prop:coble-global-dlt-fixed-root`; the former question identifier
in the opening paragraph refers to its recorded earlier revision.

A prescribed effective pointwise-fixed root makes $\mathcal E_\eta$ nonempty.
The preceding argument therefore proves (A) without any extra combinatorial
assumption. With (A), Sections 1–3 of
`research/669-coble-quotient-formulas/checks/claim.md` at the fixed revision
supply the lc pullback, fixed-point SNC charts, lack of prohibited log
canonical centres, and relative big-and-nef statement. Adding condition (A)
was therefore redundant **only after imposing nonemptiness of the fixed
divisor**; before that correction, the existing local calculation does not
apply to exchanged components.

## 3. The literal $\mathcal E=\varnothing$ counterexample

Use Alexeev–Engel–Garza–Schaffler, *Compact moduli of Enriques surfaces of
degree 2*, Nagoya Math. J. 259 (2025), Theorem 4.6, Definition 4.7,
Proposition 4.8, and Example 4.16. Primary source:
<https://par.nsf.gov/servlets/purl/10642971>.

Example 4.16 is the marked Type II ray
$$B_4(0^6,1,0^7,1,0^5,2,2)
  =B_1(0,0,1,0^7,1,0^9,2,2),$$
corresponding to the 1-cusp 41. Its central fibre and action are
$$X_0=\widetilde V_1\cup_E\widetilde V_2,\qquad
  \iota(\widetilde V_1)=\widetilde V_2,$$
where the two components are copies of the same $\widetilde D_8$ involution
pair and are glued by a nonzero two-torsion twist on the anticanonical elliptic
curve $E$. Proposition 4.8 states that this double-rectangle involution has no
fixed point on $X_0$ and acts by a nontrivial two-torsion translation on a
preserved double curve. Example 4.16 explicitly identifies the quotient as a
nonnormal surface $Z_0$: its normalization is $(\widetilde V_1,E)$, and the
normalization map glues $E$ to itself by that two-torsion translation.

Make the following choices in the original question:
$$\mathcal E=\varnothing,\qquad
  \mathcal P=\mathcal R,\qquad
  \mathcal W=\tfrac12q_*\mathcal R=\mathcal R_Z.$$
All written hypotheses hold:

* The object is a genuine marked Kulikov/divisor model, not a local chart or a
  combinatorial dual complex.
* The generic Enriques involution is free and the central action is free, so
  the sentence “every fixed point belongs to $\mathcal E$” is true vacuously.
* Theorem 4.6 gives regularity of $\iota$ on $\mathcal X$ and
  $\iota(\mathcal R)=\mathcal R$.
* The divisor-model definition makes $\mathcal R$ effective Cartier, flat,
  with no central stratum, and relatively big and nef. Invariance under the
  Enriques involution was proved in Theorem 4.6. Since $\mathcal E=0$,
  $\mathcal R=\mathcal P-\mathcal E$.
* The quotient is unramified, so the invariant-divisor norm identity is
  $q^*\mathcal R_Z=\mathcal R$.

The unmodified pair in the original question is consequently
$$\left(\mathcal V,Z_0+\epsilon\mathcal R_Z\right).$$
It is not dlt for any $\epsilon$. Indeed, its coefficient-one part is $Z_0$,
which has a nonnormal irreducible component: two exchanged central components
are identified, and the normalized conductor is self-glued by two-torsion.
For an lc pair, dlt requires all irreducible components of the coefficient-one
part to be normal. This is de Fernex–Kollár–Xu, *The dual complex of
singularities*, Definition 8(1), whose item (5) explicitly applies it to the
coefficient-one part of a dlt pair; see also the references there to Fujino
and Kollár. Primary source, arXiv:1212.1675v3:
<https://arxiv.org/pdf/1212.1675>.

Condition (A) itself visibly fails because
$\widetilde V_1\cap\iota(\widetilde V_1)=E\neq\varnothing$ but
$\iota(\widetilde V_1)=\widetilde V_2\neq\widetilde V_1$.
The nonnormal conductor is the normalized elliptic curve with the two-torsion
identification; it is not branch: the quotient has no ramification divisor.
This also explains why SNC-looking étale charts do not prove global dlt: dlt is
a Zariski-local condition on irreducible boundary components, and a global
self-identification is not repaired by an étale-local node.

Finally, Proposition 4.8 proves that the central fibres are slc and that
$K_{\mathcal V}+\epsilon\mathcal R_Z$ is relatively big and nef. Therefore the
counterexample isolates **global dlt with the coefficient-one central fibre**,
and does not contradict slc or relative log positivity.

## 4. Independent combinatorial check and a hand check

The retained calculation below checks the Type II parity formula (3).
The Type III sphere argument is proved separately in Section 2. The small
script `interval_check.py` independently enumerates the two interval
automorphisms, checks adjacency of exchanged vertices, the parity of $n$, and
the absence of preserved vertices whenever an exchanged pair meets. Run and
saved output:

```text
$ python3 interval_check.py
n=1  swapped-adjacent=True   fixed-vertices=[]  fixed-edges=[0]
n=2  swapped-adjacent=False  fixed-vertices=[1]  fixed-edges=[]
n=3  swapped-adjacent=True   fixed-vertices=[]  fixed-edges=[1]
n=4  swapped-adjacent=False  fixed-vertices=[2]  fixed-edges=[]
n=5  swapped-adjacent=True   fixed-vertices=[]  fixed-edges=[2]
n=6  swapped-adjacent=False  fixed-vertices=[3]  fixed-edges=[]
n=7  swapped-adjacent=True   fixed-vertices=[]  fixed-edges=[3]
n=8  swapped-adjacent=False  fixed-vertices=[4]  fixed-edges=[]
n=9  swapped-adjacent=True   fixed-vertices=[]  fixed-edges=[4]
all finite interval assertions passed
```

The hand case is Example 4.16 itself: $n=1$, reversal is
$0\leftrightarrow1$, there is no fixed vertex, and edge zero is the unique
fixed edge. Any central fixed point must lie on that edge, and the local
argument would force the whole elliptic double curve into $\mathcal P$,
contrary to adaptedness. Nonempty fixed divisor therefore rules out this
combinatorial pattern. In the Enriques case the fixed divisor is empty, so
there is no contradiction, and the published proper model realizes exactly
this pattern.

## Mathematical scope

For the literal question as printed, the counterexample is complete and asks
for the additional clause $\mathcal E\neq\varnothing$ (or condition (A), or
exclusion of the Enriques case). For the fixed-root Coble/cusp-245 objective,
that additional nonemptiness is already geometrically motivated; under the
same original Kulikov/divisor hypotheses, the positive theorem above supplies
(A) and hence global dlt. This note supplies no cusp-245 smoothing, no adapted
or stable model, no quarter-cover discrepancy calculation, and no conductor or
branch-point coordinates. They remain requirements of the original cusp-245 and full #669
problems. The recorded arithmetic scripts were not rerun during this
source correction.
