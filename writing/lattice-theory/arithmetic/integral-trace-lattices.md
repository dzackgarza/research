# Integral trace lattices of number fields {#sec-integral-trace-lattices}

## The lattice and its invariants

For a number field $K/\mathbb Q$, its ring of integers $\mathcal O_K$ is a @{term:def:free-module/free}
abelian @{term:def:group/group}. The trace pairing defines the integral @{term:def:lattice/lattice}

$$
T_K=(\mathcal O_K,B_K),\qquad
B_K(x,y)=\operatorname{Tr}_{K/\mathbb Q}(xy).
$$

With an integral @{term:def:based-module} $e_1,\ldots,e_r$, its Gram matrix has entries
$A_{ij}=\operatorname{Tr}_{K/\mathbb Q}(e_i e_j)$. Its determinant is the signed
field discriminant. Write $\operatorname{sig}(K)=(r_1,r_2)$, where $r_1$ counts
real embeddings and $r_2$ counts conjugate pairs of complex embeddings.

## Classification theorem

Zhang's classification [@Zha26, Theorem 1.1] says that for [cyclic]{.other-sense} extensions
$K,L$ of $\mathbb Q$,

$$
T_K\cong T_L
\quad\Longleftrightarrow\quad
([K:\mathbb Q],\operatorname{sig}(K),\operatorname{Disc}(K))
=([L:\mathbb Q],\operatorname{sig}(L),\operatorname{Disc}(L)).
$$

The theorem permits wild ramification. For finite abelian extensions, the paper
also gives a sufficient condition: an @{term:def:isomorphism-of-objects/isomorphism} between their Dirichlet
character @{term:def:group/groups} that @{term:def:group-orbit/preserves} the conductor and parity of each character
induces an integral trace-lattice isometry [@Zha26, Theorem 7.1]. Parity means the value at $-1$.

## Real signature

At a complex place, multiplication followed by trace gives
$2\operatorname{Re}(zw)$. In real coordinates this has matrix
$\operatorname{diag}(2,-2)$. Each real place contributes a positive square.
Consequently the trace pairing has @{term:def:signature} $(r_1+r_2,r_2)$.

Thus the trace @{term:def:lattice/lattice} is @{term:def:definiteness/indefinite} when $r_2>0$. The sign of its determinant
only records the parity of the @{term:def:negative-index/negative-index}; the full @{term:def:signature} records the
@{term:def:negative-index/negative-index} itself.

## Integral bases and isometries

A power @{term:def:based-module} of a defining polynomial need not be an integral
@{term:def:based-module} of the [maximal]{.other-sense} order. Its trace determinant can therefore describe a
different @{term:def:lattice/lattice}. If $\mathbb Z[\alpha]\subseteq\mathcal O_K$ has @{term:def:index} $m$,
the two trace determinants differ by the factor $m^2$, from the determinant
rule for a change of @{term:def:lattice/lattice} @{term:def:based-module}.

For [cyclic]{.other-sense} extensions, @{term:def:degree-of-finite-morphism/degree}, @{term:def:signature} and field discriminant therefore decide integral trace-lattice isometry.

In integral @{term:def:based-module/bases} with Gram matrices $A$ and $B$, an isometry is an integral matrix $P$ with

$$
\det(P)\in\{-1,1\},\qquad P^{\mathsf T}BP=A.
$$

Agreement of the invariant tuples answers existence under the theorem's
hypotheses; it does not itself specify $P$. For general abelian fields, preserving
the @{term:def:group/group} law and the conductor and parity functions is stronger than matching
an unordered list of conductor values.
