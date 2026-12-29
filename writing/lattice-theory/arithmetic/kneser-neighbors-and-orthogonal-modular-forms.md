# Kneser neighbors and orthogonal modular forms {#sec-kneser-neighbors}

## Cusps and positive-definite lattices

Let $L=II_{n,2}$, with $n>2$, and let $\Gamma$ be its integral @{term:def:orthogonal-complement/orthogonal}
or special @{term:def:lattice-isometries}. The @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient

$$
X_\Gamma=\Gamma\backslash\operatorname{O}_{n,2}(\mathbb R)
/\qty{\operatorname{O}_n(\mathbb R)\times
\operatorname{O}_2(\mathbb R)}
$$

is noncompact. Its Baily–Borel compactification adds finitely many @{term:def:hsd-boundary-component/boundary-components} of complex dimension zero or one. These cusps correspond to
$\Gamma$-orbits of rational @{term:def:isotropic-subspace/isotropic} lines and planes, respectively.

For a rational @{term:def:isotropic-subspace/isotropic} plane $U\subset L\otimes\mathbb Q$, put
$I=U\cap L$. This is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} sublattice of @{term:def:rank-of-free-module/rank} two. The
induced form on

$$
D_I=I^\perp/I
$$

is @{term:def:definiteness/positive-definite}, @{term:def:even-lattice/even}, and unimodular, of @{term:def:rank-of-free-module/rank} $n-2$. For the @{term:def:lattice-isometries}, the isometry classes in the genus $II_{n-2,0}$ parameterize the
one-dimensional cusps. The genus here means the collection of classes,
not a single positive-definite @{term:def:lattice/lattice}. For the special @{term:def:lattice-isometries},
one retains proper isometry classes and the corresponding @{term:def:orientation-classes/orientation} data;
this is the distinction [represented]{.other-sense} by the oriented class space in the [source]{.other-sense}.

The cusp-restriction map $\Phi$ takes values in the tensor product of [elliptic]{.other-sense} modular forms with the vector space of positive-definite @{term:def:lattice/lattice} classes indexing the @{term:def:hsd-boundary-component/boundary-components} (see [@MS26, §§1 and 5]).

## Genus classes and enumeration

For $n>2$ and $n\equiv2\pmod8$, uniqueness of the @{term:def:definiteness/indefinite} @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} gives

$$
\operatorname{Cl}(II_{n,2})=\{[II_{n,2}]\},\qquad
\operatorname{cl}(II_{n,2})=1.
$$

Here $\operatorname{Cl}(L)$ means the isometry classes in the genus of $L$,
and $\operatorname{cl}(L)$ is its cardinality. The uniqueness statement is
recalled in [@MS26, §5].
It does not imply that the positive-definite genus $II_{n-2,0}$ has one class.
Distinct positive-definite complements can give the same @{term:def:definiteness/indefinite} @{term:def:lattice/lattice}
after adjoining two @{term:def:hyperbolic-plane/hyperbolic-planes}.

For an @{term:def:definiteness/indefinite} @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} at least three, each improper @{term:def:spinor-genus-partition/spinor-genus} consists of one isometry class by @prop:eichler-spinor-class. For a positive-definite @{term:def:lattice/lattice} $D$, the genus @{term:def:mass/mass} is the weighted sum
$$
m(D)=\sum_{[D']\in\operatorname{Cl}(D)}\frac1{|O(D')|}
$$
of @def:mass. It need not equal the @{term:def:genus/class-number}.

## The eigenvalue identity

Let $II_{n,2}$ be an @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(n,2)$, with
$n>2$ and $n\equiv2\pmod8$. Put $k=n/2-1$ and
$\Gamma_n=\operatorname{O}^{+}(II_{n,2})$. Use the character
$\chi\in\{1,\det\}$ and the corresponding space
$\mathbb C[II_{n-2,0}^{\chi}]$ of @{term:def:lattice/lattice} classes from the [source]{.other-sense}.

Müller–Scheithauer prove the following identity [@MS26, Theorem 5.4]. Suppose
$F\in M_k(\Gamma_n,\chi)$ has cusp restriction $\Phi(F)=f\otimes v$, where
$f\in M_k(\operatorname{SL}_2(\mathbb Z))$, $c_f(1)=1$, and
$v\in\mathbb C[II_{n-2,0}^{\chi}]$. For each prime $p$,

$$
T_{\mathbb Z/p\mathbb Z}v
=c_f(p)\frac{p^k-1}{p-1}v.
$$

The determinant-character space retains differences of the two @{term:def:orientation-classes/orientations}
of chiral @{term:def:lattice/lattice} classes.

The paper's broader existence and classification results invoke hypothesis
(H1), a weighted fundamental lemma, where stated. The displayed theorem has
no such assumption.

[Source]{.other-sense}: [@MS26, §§2 and 5; version 1].

## Neighbor matrices

For @{term:def:lattice/lattices} in a common rational quadratic space, a $p$-neighbor has an
intersection of @{term:def:index} $p$ in each @{term:def:lattice/lattice}. Passing to isometry classes converts
this relation into a finite counting operator in the positive-definite setting
used here. Multiplicities matter: distinct neighbors can belong to the same
isometry class.

For a @{term:def:based-module} indexed by the relevant classes, fix the convention
$(Nv)_i=\sum_jN_{ij}v_j$. The theorem then prescribes the equation

$$
Nv=c_f(p)(1+p+\cdots+p^{k-1})v.
$$

The finite geometric sum makes the scalar factor [exact]{.other-sense}. If the coefficients
lie in a number field, both sides can be compared in that [exact]{.other-sense} field.

## Strength and limits of the assertion

The equation constrains the action on the span of $v$. If an error matrix $E$
satisfies $Ev=0$, then $N+E$ satisfies the same equation. Therefore this relation
alone cannot determine the whole neighbor matrix.

The signed action on @{term:def:orientation-classes/orientation} differences differs from the unsigned neighbor-counting operator.

See also [Modular forms, Hecke operators and L-functions](#sec-modular-forms-hecke)
and the [integral-lattice overview](#sec-computational-integral-lattices).
