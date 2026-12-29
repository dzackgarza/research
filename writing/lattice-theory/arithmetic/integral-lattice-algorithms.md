# Computational integral lattices {#sec-computational-integral-lattices}

| Topic | Source version | Mathematical contribution | Exposition |
| --- | --- | --- | --- |
| Trace @{term:def:lattice/lattices} | Zhang, 21 October 2026, v1 | Integral isometry classification for cyclic number fields, including wild ramification | [Trace lattices](#sec-integral-trace-lattices) |
| Kneser neighbors | Müller–Scheithauer, 19 October 2026, v1 | An exact eigenvalue identity from singular-weight orthogonal modular forms | [Neighbor operators](#sec-kneser-neighbors) |
| Indefinite binary forms | Diao, 20 October 2026, v1 | An upper bound for the sum of proper class numbers | [Class numbers](#sec-indefinite-binary-class-numbers) |
| Finite automorphism groups | Drecun, 20 October 2026, v1 | A polynomial infeasibility criterion for completeness of graph automorphism generators | [Finite automorphism groups](#sec-automorphism-certificates) |

## Distinct computational questions

For integral @{term:def:lattice/lattices} with Gram matrices $A,B$ of equal rank $r$, an integral
isometry is a matrix $P\in\operatorname{GL}_r(\mathbb Z)$ satisfying
$P^{\mathsf T}BP=A$. An isometry criterion decides whether such a matrix exists.
Constructing one is a separate computational task. A classification by complete
invariants can solve the first task without supplying the second.

An orbit problem requires a specified @{term:def:group/group} and its action. @{term:def:saturation/initial-primitive} isotropic
sublattices, isotropic vectors, and isotropic planes give different sets on which
an orthogonal group acts. A result about the boundary values of modular forms
does not by itself enumerate these orbits. Enumeration also needs a termination
argument, representatives, and a criterion for equivalence under the specified
@{term:def:group/group}.

A class number counts equivalence classes. An analytic bound on a sum of class
numbers constrains their collective growth. It does not produce the individual
classes. Likewise, an identity satisfied by a neighbor operator constrains that
operator but need not determine every entry of its matrix.
