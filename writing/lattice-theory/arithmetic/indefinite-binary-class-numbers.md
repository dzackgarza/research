# Class numbers of indefinite binary quadratic forms {#sec-indefinite-binary-class-numbers}

## The equivalence relation

Write a binary quadratic form as $q(x,y)=ax^2+bxy+cy^2$, with integral
coefficients and discriminant $D=b^2-4ac$. Primitivity means
$\gcd(a,b,c)=1$. Proper [equivalence]{.other-sense} uses changes of variables in
$\operatorname{SL}_2(\mathbb Z)$.

For positive nonsquare $D\equiv0,1\pmod4$, let $h^+(D)$ count these proper
@{term:def:equivalence-relation/equivalence-classes}. The discriminants in this definition include those of
nonmaximal quadratic orders.

## Average bound

Diao proves the following average bound for $X\geq3$ [@Dia26, Theorem 1.1]:

$$
\sum_{\substack{0<D<X\\D\text{ nonsquare}\\D\equiv0,1\pmod4}}
h^+(D)
\ll \frac{X^{3/2}\sqrt{\log\log X}}{(\log X)^{3/2}}.
$$

The proof uses bounds for the frequency of small fundamental solutions of
Pell equations. The [source]{.other-sense} relates the proper @{term:def:genus/class-number} to the least
totally positive unit $\eta_D^+$ of the order of discriminant $D$ by

$$
h^+(D)\log\eta_D^+=\sqrt D\,L(1,\chi_D),\qquad
\eta_D^+=\min_{\substack{t,u>0\\t^2-Du^2=4}}
\frac{t+u\sqrt D}{2},
$$

where $\chi_D$ is the Kronecker character [@Dia26, §1.1; version 1].

## Interpretation of the bound

The notation $\ll$ asserts an upper bound up to a constant independent of $X$.
Without an explicit usable constant, the displayed function is not a numerical
ceiling for a particular enumeration. [Even]{.other-sense} with such a constant, an upper bound
on a total does not prove that a returned list contains every class.

The class-number formula also explains the role of Pell equations: with $D$
and $L(1,\chi_D)$ fixed, a larger regulator $\log\eta_D^+$ gives a smaller
@{term:def:genus/class-number}. It does not turn a numerical approximation to the regulator or
the $L$-value into an [exact]{.other-sense} @{term:def:genus/class-number} without adequate error bounds.

## Proper classes and Gram matrices

Allowing changes of variables of determinant $-1$ enlarges proper [equivalence]{.other-sense} and can merge proper classes.

The associated @{term:def:even-bilinear-form/even} bilinear Gram matrix is
$\qty{\begin{smallmatrix}2a&b\\b&2c\end{smallmatrix}}$, whose determinant
is $-D$. The summation [domain]{.other-sense} includes nonfundamental order discriminants.

[Ordinary]{.other-sense} field class @{term:def:group/groups} also identify principal ideals using a different
positivity convention from narrow class @{term:def:group/groups}. Their orders cannot be
substituted for $h^+(D)$ without the corresponding @{term:def:hsd-arithmetic-subgroup/arithmetic} relation.

See Computational integral @{term:def:lattice/lattices} (@sec-computational-integral-lattices).
