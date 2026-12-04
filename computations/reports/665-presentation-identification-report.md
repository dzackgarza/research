# research-665: presentation identification -- an intrinsic invariant, and why it does not yet decide

Run `66ee7d70`, work unit `research-665-presentation-identification`. **No determination of essential
surjectivity**, and I am not going to present one that I cannot check. What follows is one new,
checkable computation that turns the question into a comparison of intrinsic invariants, plus the
exact existence question that decides it.

## What a presented tuple forces: the type of $\Fix(j)$

In the presented model $j$ is the deck involution of the del Pezzo cover $X^\sharp\to Y$ with
$Y=\PP^1\times\PP^1$ and $B\in|\OO(4,4)|$ (`thm:presented-tuple-automorphism-sheaf(2)`). Then
$\Fix(j)=\pi^{-1}(B)\cong B$, because a double cover is unramified at the branch points' preimages
only off $B$, so the fixed locus is exactly the preimage of the branch and $\pi$ maps it
isomorphically. Since $K_Y=-2C_0-2f$ and $B=4C_0+4f$ in $\mathrm{Pic}(Y)=\ZZ C_0\oplus\ZZ f$ with
$C_0^2=f^2=0$, $C_0\cdot f=1$, one gets
$$B^2=32,\qquad B\cdot K_Y=-16,\qquad p_a(B)=1+\tfrac{B^2+B\cdot K_Y}{2}=1+8=9 .$$
So **every presented tuple has $\Fix(j)$ connected of arithmetic genus nine, with one node and one
further section point over the node** -- the node of $B$ is where $X^\sharp$ acquires its $A_1$ point.

## What the definition permits

`def:resolved-coble-cover-tuple` clause 1 requires only that $j$ commute with $\iota$, act by $-1$ on
the two-form and satisfy $j^*h=h$, and that the divisorial fixed locus $R_X=\Fix(j)$ be a relative
effective Cartier divisor flat over the base. It constrains neither the number of components of
$R_X$ nor its genus, and no clause relates $R_X$ to the class $h$ beyond $j^*h=h$. Clause 4 concerns
the induced involution on $S$ and its branch divisor, again not $R_X$'s type.

So the two sides are separated by an invariant the definition does not control: a tuple whose
$\Fix(j)$ is disconnected, or of arithmetic genus $\ne9$, or with two nodes, satisfies every clause
as far as the definition goes and cannot be presented, since a presentation forces the type computed
above.

## The exact missing step

To convert that into a determination one must exhibit a tuple in which the type differs *and* the
rest of the structure is present: the Coble involution $\iota$ with its one-node properties, the
class $h_S$ with $q^*h_S=h$, and $h=c^*A$ with $A$ relatively ample. The preliminary obstruction is
the type of $\Fix(j)$ alone; the real question is whether the pair $(\iota,j)$ with
$\Fix(j)$ of the wrong type can coexist with the Coble structure. Nonsymplectic involutions of $K3$
surfaces do come with many fixed-locus types, so such pairs exist as K3 data; whether they carry the
Coble class with $h=c^*A$ is what I have not been able to settle, and I have not manufactured the
example.

## Why not the earlier routes

No fibre value of $K_Y^2$, no minimality statement, no geometric-point Torelli and no coarse quotient
is used here: $K^2=8$ holds for every Hirzebruch surface and cannot separate $\PP^1\times\PP^1$ from
$\mathbb F_1$ (see the correction in `665-relative-essential-surjectivity-report.md`), and Torelli
concerns the unmarked target. What is used is the presented model's own branch geometry, which is a
statement about the tuple's $\Fix(j)$.

## Checks

Documentation workflow after `5bef128329`: the focused render of
`direct-coble-geometry.md` exits 0 with `docs-terms: 1482 term forms; 42 references verified`, and
`docs_check --source` on this revision carries no finding on any touched page. This report touches no
page text, so no render of it is required.
