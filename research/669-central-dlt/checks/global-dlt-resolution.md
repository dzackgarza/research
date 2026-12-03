# The original global dlt question: the Enriques exception and the fixed-root repair

## Scope and conclusion

This note treats exactly `qst:coble-global-dlt-realization` at fixed revision
`82660b1eafa1416543349291b2be089df496e4e6`. It does **not** review the fixed
global marking, regular actions, effective root, or the value `A.alpha=2`, and
it does not claim an adapted model at cusp 245.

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

I also use the elementary **swapped-branch fixed-point observation**. At a
fixed point $p$ the tangent action is diagonalizable. Since $p$ lies in a
divisorial, not isolated, fixed locus, its eigenvalues on the smooth threefold
are $(1,1,-1)$. If the involution exchanges two local central branches, choose
equivariant regular parameters so that those branches are $x=0$ and $y=0$ and
$t=xy$. The swap has one positive and one negative eigenvalue, so the remaining
coordinate is invariant. The fixed surface is locally $x=y$, and its
intersection with the central fibre is the double stratum $x=y=0$. That entire
local double stratum is therefore fixed. By irreducibility of a compact double
curve $D$, one such fixed point on $D$ gives
$D\subset\mathcal E\subseteq\mathcal P$, contrary to the hypothesis that
$\mathcal P$ contains no central stratum. So no point of a double curve whose
two branches are exchanged can be fixed.

## 2. Proof that failure of (A) forces $\mathcal E=\varnothing$

### Type I and Type III

Type I has only one central component, so (A) is immediate.

Suppose that (A) fails in Type III. There are distinct components $X_i$ and
$X_j=\iota(X_i)$ meeting along an irreducible double curve $D$. Every Type III
double curve is rational. The involution preserves $D$ setwise, and every
automorphism of order at most two of $\mathbb P^1$ has a fixed point (already
apparent from $z\mapsto z$ and $z\mapsto az+b$ in affine coordinates, with the
point at infinity handled separately). At that fixed point the two central
branches are exchanged. The swapped-branch observation then gives
$D\subset\mathcal P$, a contradiction. Therefore (A) always holds in Type III.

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

The only nontrivial combinatorial formula used in the proof is (3). The small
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

## Exact acceptance scope

For the literal question as printed, the counterexample is complete and asks
for the additional clause $\mathcal E\neq\varnothing$ (or condition (A), or
exclusion of the Enriques case). For the fixed-root Coble/cusp-245 objective,
that additional nonemptiness is already geometrically motivated; under the
same original Kulikov/divisor hypotheses, the positive theorem above supplies
(A) and hence global dlt. This note supplies no cusp-245 smoothing, no adapted
or stable model, no quarter-cover discrepancy calculation, and no conductor or
branch-point coordinates. Those remain independent obligations on the other
research directions.
