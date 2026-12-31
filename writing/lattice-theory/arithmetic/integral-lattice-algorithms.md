# Computational integral lattices {#sec-computational-integral-lattices}

| Topic | [Source]{.other-sense} version | Mathematical contribution | Exposition |
| --- | --- | --- | --- |
| Trace @{term:def:lattice/lattices} | Zhang, 21 October 2026, v1 | Integral isometry classification for [cyclic]{.other-sense} number fields, including wild ramification | Trace @{term:def:lattice/lattices} (@sec-integral-trace-lattices) |
| Kneser neighbors | Müller–Scheithauer, 19 October 2026, v1 | An [exact]{.other-sense} eigenvalue identity from singular-weight @{term:def:hsd-orthogonal-modular-form/orthogonal} modular forms | [Neighbor operators](#sec-kneser-neighbors) |
| @{term:def:definiteness/initial-indefinite} binary forms | Diao, 20 October 2026, v1 | An upper bound for the sum of proper @{term:def:genus/class-numbers} | @{term:def:genus/initial-class-numbers} (@sec-indefinite-binary-class-numbers) |
| Finite @{term:def:endomorphism-monoid/automorphism-groups} | Drecun, 20 October 2026, v1 | A polynomial infeasibility criterion for completeness of graph automorphism generators | Finite @{term:def:endomorphism-monoid/automorphism-groups} (@sec-automorphism-certificates) |

## Distinct computational questions

For integral @{term:def:lattice/lattices} with Gram matrices $A,B$ of equal @{term:def:rank-of-free-module/rank} $r$, an integral
isometry is a matrix $P\in\operatorname{GL}_r(\mathbb Z)$ satisfying
$P^{\mathsf T}BP=A$. An isometry criterion decides whether such a matrix exists.
Constructing one is a separate computational task. A classification by [complete]{.other-sense}
invariants can solve the first task without supplying the second.

An @{term:def:group-orbit/orbit} problem requires a specified @{term:def:group/group} and its action. @{term:def:saturation/initial-primitive} @{term:def:isotropic-subspace/isotropic}
sublattices, @{term:def:isotropic-subspace/isotropic-vectors}, and @{term:def:isotropic-subspace/isotropic} planes give different sets on which
an @{term:def:lattice-isometries} acts. A result about the boundary values of modular forms
does not by itself enumerate these @{term:def:group-orbit/orbits}. Enumeration also needs a termination
argument, representatives, and a criterion for [equivalence]{.other-sense} under the specified
@{term:def:group/group}.

A @{term:def:genus/class-number} counts @{term:def:equivalence-relation/equivalence-classes}. An analytic bound on a sum of @{term:def:genus/class-numbers} constrains their collective growth. It does not produce the individual
classes. Likewise, an identity satisfied by a neighbor operator constrains that
operator but need not determine every entry of its matrix.
