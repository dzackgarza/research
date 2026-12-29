# Baily--Borel boundary and integral cusp problems {#sec-cusps}

## Standard cusp data {#sec-standard-cusps}

Let $T$ have @{term:def:signature} $(2,n)$ and let $\Gamma\subset O^+(T)$ be @{term:def:hsd-arithmetic-subgroup/arithmetic}.
A $0$-cusp is a $\Gamma$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines $\bZ e\subset T$.
Its @{term:def:definiteness/hyperbolic} cusp @{term:def:lattice/lattice} is $\oT_e:=e^\perp/\bZ e$.

A $1$-cusp is a $\Gamma$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes $J\subset T$.
Its negative-definite quotient is $K_J:=J^\perp/J$.

For a fixed @{term:def:saturation/primitive-vector} $e$, the @{term:def:group-orbit/stabilizer} has an @{term:def:exact-pair}

$$
1\too U_e
\too \Stab_\Gamma(e)
\too \Gamma_e
\too1,
$$

where $U_e$ is the intersection of $\Gamma$ with the unipotent [radical]{.other-sense} of the rational vector @{term:def:group-orbit/stabilizer}, and $\Gamma_e$ is its restriction @{term:def:codomain-of-a-map/image} on $\oT_e$.
The @{term:def:arithmetic-group} $\Gamma_e$, not the full @{term:def:lattice-isometries} of $\oT_e$, is the @{term:def:group/group} relevant to the cusp @{term:def:reflection-in-a-vector/reflection} problem.

## The unpolarized Coble boundary {#sec-unpolarized-cusps}

::: {.theorem #thm:unpolarized-cusps title="unpolarized Coble cusps"}
The quotient $O^+(T_{\Co})\backslash\bD_{\Co}$ has one @{term:def:group-orbit/orbit} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and one @{term:def:group-orbit/orbit} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes.
For representatives $e$ and $J$,

$$
e^\perp/e\cong I_{1,8}(2),
\qquad
J^\perp/J\cong I_{0,7}(2).
$$

:::

::: {.proof}
By @prop:tco-as-twist, $T_\Co=I_{2,9}(2)$, so $O^+(T_\Co)=O^+(I_{2,9})$ and the two @{term:def:lattice/lattices} have the same
@{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and planes. Transitivity on lines is @lem:I29-plus-line-transitivity, and on
planes it is @thm:plane-transitivity-tco. The quotients are given by @cor:tco-isotropic-splitting.
:::

## Reduction to the discriminant form {#sec-finite-shadow}

For a $2$-elementary @{term:def:lattice/lattice}, a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of @{term:def:lattice-divisibility/divisibility} $2$ determines a nonzero @{term:def:descent-class/isotropic-class} in the @{term:def:metric-dual/discriminant-group}.
Write $R_{\gent}$ for the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\delta)$ in $\Orth(T_\Co)$ (@prop:gamma-co-images(3)), the @{term:def:arithmetic-group} that the computations of this section use; the actual @{term:def:transport-and-monodromy/monodromy-group} of @def:coble-family-degree-two is its positive subgroup $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, not the whole two-component @{term:def:group/group} $R_{\gent}$ (@thm:coble-monodromy-versus-enriques).
Thus reduction modulo the @{term:def:lattice/lattice} gives maps

$$
\Bqty{
R_{\gent}\text{-orbits of primitive isotropic lines}
}
\too
\Bqty{
\rho(R_{\gent})\text{-orbits of singular classes in }A_T
},
$$

and analogous maps for @{term:def:isotropic-subspace/isotropic} planes and incident flags.

## Orbits in the finite quadratic space {#sec-finite-orbits}

::: {.example #ex:gco-finite-orbits title="Orbits of $G_\Co$ on singular vectors and totally singular planes"}
By @lem:gco-orbit-transfer, the @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$ are those of the summand $A_{S_\En} = A_{U(2)}\perp A_{E_8(2)}$, and by @thm:coble-heegner-finite-orbits the @{term:def:group/group} $G_\Co$ acts there as $P = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$.
Write a class as $(a,y)$ with $a\in A_{U(2)} = \{0,[u_0/2],[w_0/2],[h/2]\}$ and $y\in E_8/2E_8$, and identify the values $0,\tfrac12$ of the bilinear form with $\bF_2$.
The form $q_{U(2)}$ takes the values $0,0,1$ on $[u_0/2],[w_0/2],[h/2]$, and two distinct nonzero classes of $A_{U(2)}$ pair to $1$.
The form $q_{E_8(2)}$ is a @{term:def:polarization/nondegenerate} plus-type form on the $8$-dimensional space $E_8/2E_8$, with $135$ nonzero singular vectors and $120$ [nonsingular]{.other-sense} vectors.

*Vectors.* By part (2) of @thm:coble-heegner-finite-orbits, the nonzero @{term:def:descent-class/isotropic-classes} fall into four $P$-orbits:

- type $A$: $(0,s)$ with $s$ nonzero singular, $135$ classes;
- type $B$: $([u_0/2],0)$ and $([w_0/2],0)$, $2$ classes;
- type $C$: $([u_0/2],s)$ and $([w_0/2],s)$ with $s$ nonzero singular, $270$ classes;
- type $D$: $([h/2],t)$ with $t$ [nonsingular]{.other-sense}, $120$ classes.

*Planes.* The type of an order-$4$ @{term:def:discriminant/isotropic-subgroup} lists the types of its three nonzero classes.
Two classes of type $B$ pair to $1$, and so do a class of type $B$ and a class of type $C$ or $D$ with a different $U(2)$-coordinate.
A sum of two classes of type $C$ with the same $U(2)$-coordinate has type $A$, and with different $U(2)$-coordinates has type $D$; a sum of two classes of type $D$ has type $A$.
So the possible types are $AAA$, $ABC$, $ACC$, $ADD$ and $CCD$.
For a nonzero singular $s\in E_8/2E_8$, the space $s^\perp/\bF_2s$ is a @{term:def:polarization/nondegenerate} plus-type space of dimension $6$, with $36$ singular and $28$ [nonsingular]{.other-sense} vectors; so $s^\perp$ contains $72$ singular and $56$ [nonsingular]{.other-sense} vectors, and $136-72 = 64$ nonzero singular vectors $t$ have $b(s,t) = 1$.
The counts are:

- $AAA$: totally singular planes of $E_8/2E_8$; there are $135\cdot70$ ordered pairs $(s,t)$ of distinct nonzero @{term:def:orthogonal-complement/orthogonal} singular vectors, and each plane has $6$ ordered @{term:def:based-module/bases}, so there are $1575$;
- $ABC$: $\{([u_0/2],0),(0,s),([u_0/2],s)\}$ and its @{term:def:codomain-of-a-map/image} under $u_0\leftrightarrow w_0$, so $2\cdot135 = 270$;
- $ACC$: $\{(0,s),(a,t),(a,s+t)\}$ with $a\in\{[u_0/2],[w_0/2]\}$ and $\langle s,t\rangle$ totally singular, determined by $a$, the plane $\langle s,t\rangle$ and the element $s$ of it, so $2\cdot1575\cdot3 = 9450$;
- $ADD$: $\{(0,s),([h/2],t),([h/2],s+t)\}$ with $s$ nonzero singular and $t\in s^\perp$ [nonsingular]{.other-sense}, so $135\cdot56/2 = 3780$;
- $CCD$: $\{([u_0/2],s),([w_0/2],t),([h/2],s+t)\}$ with $s,t$ singular and $b(s,t) = 1$, so $135\cdot64 = 8640$.

The sum is $23\,715$, the number of order-$4$ @{term:def:discriminant/isotropic-subgroups} of @prop:coble-planecusp-finite.
Within each type, Witt's extension theorem for $q_{E_8(2)}$, together with the swap $u_0\leftrightarrow w_0$ in $\Orth(q_{U(2)})$, makes $P$ transitive, so each type is one @{term:def:group-orbit/orbit}.
The sizes are @tbl-finite-vector-orbits and @tbl-finite-plane-orbits.
:::

| Finite vector type | @{term:def:group-orbit/initial-orbit} size |
| :--- | ---: |
| $A$ | $135$ |
| $B$ | $2$ |
| $C$ | $270$ |
| $D$ | $120$ |

: Finite singular-vector @{term:def:group-orbit/orbits}. {#tbl-finite-vector-orbits}

| Finite plane type | @{term:def:group-orbit/initial-orbit} size |
| :--- | ---: |
| $AAA$ | $1575$ |
| $ABC$ | $270$ |
| $ACC$ | $9450$ |
| $ADD$ | $3780$ |
| $CCD$ | $8640$ |

: Finite totally singular plane @{term:def:group-orbit/orbits}. {#tbl-finite-plane-orbits}

::: {.definition #def:plane-star title="Stars of an order-$4$ isotropic subgroup" defines="star; stars"}
Let $J\leq A_{T_\Co}$ be an order-$4$ @{term:def:discriminant/isotropic} subgroup. Put $A^0=[h/2]^\perp\subset A_{T_\Co}$ and $V=(J^\perp\cap A^0)/J$. Every @{term:def:descent-class/isotropic-class} lies in $A^0$; under the identification of @lem:gco-orbit-transfer this is exactly the quotient $J^\perp/J$ formed in $A_{S_\En}$, with its $\bF_2$-valued quadratic form.
A @{term:def:plane-star} of $J$ is a set of seven [nonsingular]{.other-sense} vectors of $V$ that are pairwise non-orthogonal.
:::

::: {.lemma #lem:plane-stars title="Stars and the plane orbits over $J$"}
Let $J$ be an order-$4$ @{term:def:discriminant/isotropic-subgroup} and $F = \Stab_{\Orth(q)}(J)$.

1. $J$ has eight @{term:def:plane-star/stars}, and $F$ permutes them transitively.
2. For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $P$ with $J(P) = J$, the @{term:def:group/group} $\rho(\Stab_{\Orth(B)}(P))$ is the @{term:def:group-orbit/stabilizer} in $F$ of exactly one @{term:def:plane-star} $s(P)$, and $s(gP) = \rho(g)\,s(P)$ for $g\in\Orth(B)$.
3. The map $P\mapsto s(P)$ induces a bijection from the eight $\ker\rho$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes over $J$ onto the eight @{term:def:plane-star/stars} of $J$.
:::

::: {.proof}
In the coordinates of @thm:coble-plane-stabilizer-image(4), $V$ is the six-dimensional plus-type space $V_6$ of even-weight classes $\sum c_i\bar d_i$, and $\beta(x,y)$ is the parity of the number of common coordinates.
The [nonsingular]{.other-sense} vectors of $V_6$ are the $21$ classes of weight $2$ and the $7$ classes of weight $6$. Label them by the $28$ two-element subsets of $\{1,\dots,8\}$: the weight-$2$ class $\bar d_i+\bar d_j$ corresponds to $\{i,j\}$, and the weight-$6$ class missing $\bar d_i$ corresponds to $\{i,8\}$. Directly from the common-coordinate formula for $\beta$, two distinct [nonsingular]{.other-sense} vectors have $\beta=1$ exactly when their two-element labels intersect. Thus a @{term:def:plane-star} is a collection of seven pairwise intersecting two-element subsets of an eight-element set. Such a collection must be the seven pairs containing a fixed label: indeed, if it contains $\{i,j\}$ and $\{i,k\}$ but not every pair contains $i$, a pair meeting both must be $\{j,k\}$, after which every pair meeting all three is one of these three. Hence there are exactly eight @{term:def:plane-star/stars} $s_i$, one for each label $i=1,\dots,8$.

The @{term:def:group-orbit/stabilizer} $F=\Stab_{\Orth(q)}(J)$ acts on $V_6$ through its full Levi quotient $\Orth^+(6,2)$ (@thm:coble-plane-stabilizer-image(4)). Each isometry @{term:def:form-categories/preserves} $\beta$ and hence permutes the eight [maximal]{.other-sense} seven-cliques, giving a homomorphism $\Orth^+(6,2)\to S_8$. This homomorphism is @{term:def:injective-map/injective}: every [nonsingular]{.other-sense} vector is the unique intersection of the two distinct @{term:def:plane-star/stars} indexed by its pair label, so an isometry fixing all @{term:def:plane-star/stars} fixes all $28$ [nonsingular]{.other-sense} vectors; the weight-$2$ vectors span $V_6$, so it is the identity. Since $\abs{\Orth^+(6,2)}=8!$ by the exceptional @{term:def:isomorphism-of-objects/isomorphism} in @thm:coble-plane-stabilizer-image(4), the homomorphism is onto $S_8$. In particular $F$ acts transitively on the eight @{term:def:plane-star/stars}.

The @{term:def:codomain-of-a-map/image} $S=\rho(\Stab_{\Orth(B)}(P))$ of the standard plane acts on $V_6$ through the coordinate permutations $S_7$, because its unipotent [radical]{.other-sense} acts trivially on $J^{\perp}/J$; this is precisely the subgroup fixing label $8$ and permuting labels $1,\dots,7$. Since $S$ contains the full unipotent [radical]{.other-sense} of $F$ and its Levi @{term:def:codomain-of-a-map/image} is $S_3\times S_7$ (@thm:coble-plane-stabilizer-image(3), (4)), it equals the full @{term:def:group-orbit/stabilizer} of $s_8$ in $F$.
So each @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $P$ determines one @{term:def:plane-star} $s(P)$ of $J(P)$, the @{term:def:plane-star} fixed by $\rho(\Stab_{\Orth(B)}(P))$, and $s(gP) = \rho(g)\,s(P)$.
Over each $J$, the map $P\mapsto s(P)$ is a bijection from the eight $\ker\rho$-orbits of planes (@thm:coble-plane-stabilizer-image(5)) onto the eight @{term:def:plane-star/stars}: if $s(gP) = s(P)$ with $\rho(g)\in F$, then $\rho(g) = \rho(h)$ for some $h\in\Stab_{\Orth(B)}(P)$, and $gP = (gh^{-1})P$ with $gh^{-1}\in\ker\rho$.

There is also an intrinsic integral construction of $s(P)$, without choosing a conjugating isometry $g$. The @{term:def:saturation/saturated} negative-definite quotient $D_P=P^{\perp B}/P$ is isometric to $\generators{-1}^{7}$ by @thm:plane-transitivity-tco. Its norm-$-1$ vectors are exactly $\pm d_1,\dots,\pm d_7$ for any @{term:def:orthogonal-complement/orthogonal} norm-$-1$ @{term:def:based-module}. For each $i$, take $w_i=\sum_{j\ne i}d_j$ and map it into $J(P)^\perp/J(P)$ by reducing any lift in $P^{\perp B}$ modulo $2B$ and then modulo $J(P)$. This map is well-defined: changing a lift by an element of $P$ changes its reduction by an element of $J(P)$, and changing signs of the $d_j$ changes nothing modulo $2B$. The seven resulting [nonsingular]{.other-sense} classes are pairwise nonorthogonal, because $w_i^2=-6$ and $(w_i,w_k)=-5$ for $i\ne k$; they therefore constitute one of the eight @{term:def:plane-star/stars}. In the standard decomposition $B=U_1\perp U_2\perp\generators{-1}^{7}$, these are exactly the seven weight-$6$ classes of $s_0$. By integral isometry equivariance and transitivity on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes, this intrinsic construction equals the stabilizer-defined $s(P)$ for every $P$. Thus the finite @{term:def:plane-star} can be computed from an actual integral plane by a @{term:def:saturation/saturated} @{term:def:lattice-isometries/orthogonal} quotient and seven norm-$-1$ vectors; the result is independent of the choice of @{term:def:based-module} and of the quotient lifts.
:::

::: {.lemma #lem:coble-full-finite-image-root-lifts title="Integral reflection lifts of the orthogonal group of the Coble discriminant form"}
For $T_\Co=B(2)$ with $B\cong\latI_{2,9}$, the finite discriminant @{term:def:codomain-of-a-map/image} $\rho(\Orth(B))=\Orth(q)$ is generated by the reductions of integral @{term:def:reflection-in-a-vector/reflections} in vectors of square $\pm2$ in $B$. One may construct $496$ such roots, one in each [nonsingular]{.other-sense} class of the ten-dimensional even-norm subspace $V\subset B/2B$. Their action on the $527$ nonzero @{term:def:descent-class/isotropic-classes} is @{term:def:permutation-representation/faithful} and generates a @{term:def:group/group} of order $46\,998\,591\,897\,600=\abs{\Orth(q)}$.
:::

::: {.proof}
The identification $B\cong\latI_{2,9}$ is @prop:tco-as-twist. In its diagonal @{term:def:based-module} $B=\generators{1}^{\oplus2}\perp\generators{-1}^{\oplus9}$, the @{term:def:characteristic-vector} $w=(1,\ldots,1)\bmod2$ is fixed by every integral isometry. The even-norm hyperplane $V=w^\perp\subset B/2B$ has dimension ten; the @{term:def:discquad} restricts to $q(x)=(x,x)_B/2\bmod2$ on $V$. Since $w\notin V$, the decomposition $B/2B=V\oplus\generators{w}$ and the orthogonality of $w$ to $V$ identify $\Orth(q)$ with the @{term:def:lattice-isometries} of this ten-dimensional plus-type form. The latter has $527$ nonzero singular and $496$ [nonsingular]{.other-sense} vectors and order
$$
2\cdot2^{20}(2^5-1)\prod_{i=1}^{4}(2^{2i}-1)=46\,998\,591\,897\,600.
$$
For a [nonsingular]{.other-sense} class $x\in V$, take its coordinate vector $v\in\{0,1\}^{11}$. Because $v^2\equiv2\pmod4$ and $-9\leq v^2\leq2$, its square is $-6,-2$, or $2$. In the last two cases it is already a root. If $v^2=-6$ and one of the first two coordinates is zero, replace that coordinate by $2$, increasing the square by $4$ to $-2$; otherwise both positive coordinates are $1$, and replacing the first by $3$ increases the square by $8$ to $2$. In every case the parity class is unchanged and the integral @{term:def:reflection-in-a-vector/reflection} $s_v(y)=y-2(y,v)v/v^2$ @{term:def:group-orbit/preserves} $B$. Its reduction on $V$ is the @{term:def:lattice-isometries/orthogonal} symmetry $y\mapsto y+(y,x)x$.

The @{term:def:reflection-in-a-vector/reflection} matrices and their finite permutation action are computed in `computations/reports/coble_full_discriminant_root_lifts.py`, with output in `computations/reports/coble_full_discriminant_root_lifts-run.txt`. An integral unimodular matrix $M$ of determinant $-1$ satisfies
$$
M\,\operatorname{diag}(1,1,-1,\ldots,-1)M^{\mathsf T}
 =\langle1\rangle\oplus U\oplus E_8(-1),
$$
so conjugation by $M$ gives the @{term:def:reflection-in-a-vector/reflection} matrices in the standard $T_\Co$ @{term:def:based-module}. The $527$ nonzero singular classes span $V$, making their @{term:def:permutation-representation/permutation-representation} @{term:def:permutation-representation/faithful}. Schreier--Sims gives the displayed full @{term:def:group/group} order. In fact, the ten parity masks
$$
(1836,269,54,418,354,390,649,562,650,957)
$$
already give that order, so the reductions of their ten integral @{term:def:reflection-in-a-vector/reflections} generate the finite discriminant @{term:def:codomain-of-a-map/image}.

A Schreier tree for their action on the $527$ singular classes yields @{term:def:saturation/primitive} integral @{term:def:isotropic-subspace/isotropic} representatives. Start with a @{term:def:saturation/primitive} @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vector of $U$ and apply the integral @{term:def:reflection-in-a-vector/reflection} word along each @{term:def:free-category/path}. Integral isometries preserve its @{term:not:lattice-basic-invariants} and primitivity, and the resulting reduction is the prescribed class. The vectors and words are recorded in `computations/reports/coble_singular_integral_representatives.json`.
:::

::: {.lemma #lem:coble-explicit-vector-parabolic-image title="Explicit integral root section of the isotropic-vector parabolic image"}
Let $B=\latI_{2,9}$ and $u=e_0+e_2$, with $e_0^2=1$ and $e_2^2=-1$. Write $c=u\bmod2\in V$. Every one of the $240$ [nonsingular]{.other-sense} $x\in V\intersect c^\perp$ admits an integral norm-$\pm2$ lift $r_x\in u^\perp$ in its parity class. The integral @{term:def:reflection-in-a-vector/reflections} $s_{r_x}$ fix $u$ *exactly*, and their finite reductions generate the entire @{term:def:group-orbit/stabilizer} $\Stab_{\Orth(q)}(c)$ of order $89\,181\,388\,800$. In particular,
$$
\rho(\Stab_{\Orth(B)}(u))=\Stab_{\Orth(q)}(c).
$$
The ten parity classes $(1919,215,58,359,311,335,591,538,2016,594)$ generate this finite @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image}. Replacing a word in their reductions by the corresponding integral @{term:def:reflection-in-a-vector/reflections} gives a set-theoretic section whose values fix $u$.
:::

::: {.proof}
Represent $x$ by its zero-one coordinate vector $r$. The condition $(x,c)=0$ gives $r_0=r_2$, so $r\in u^\perp$ integrally. Its @{term:not:lattice-basic-invariants} is $r_1^2-\sum_{j=3}^{10}r_j^2$, congruent to $2$ modulo $4$ and lying between $-8$ and $1$; hence it is $-6$ or $-2$. If it is $-6$, replace $r_1=0$ by $2$, increasing the @{term:not:lattice-basic-invariants} by $4$, or replace $r_1=1$ by $3$, increasing the @{term:not:lattice-basic-invariants} by $8$. This produces a root of @{term:not:lattice-basic-invariants} $-2$ or $2$ in the same parity class, still @{term:def:orthogonal-complement/orthogonal} to $u$. Each root @{term:def:reflection-in-a-vector/reflection} is integral, fixes $u$, and reduces to the [nonsingular]{.other-sense} symmetry $s_x$ on $V$. The [exact]{.other-sense} certificate `computations/reports/coble_full_discriminant_root_lifts.py` enumerates these classes, verifies every root's @{term:not:lattice-basic-invariants}, parity, and orthogonality to $u$, and computes the generated permutation @{term:def:group/group} on the $527$ singular vectors by Schreier--Sims. Its order is $89\,181\,388\,800$, exactly $\abs{\Orth(q)}/527$. The full @{term:def:lattice-isometries} is transitive on the $527$ nonzero singular vectors, so this is the order of $\Stab_{\Orth(q)}(c)$. Containment and equality of orders prove the assertion. Conjugation by the integral reflection-word transporters of @lem:coble-full-finite-image-root-lifts gives the corresponding explicit section for any nonzero singular @{term:def:lattice-discriminant-class/discriminant-class} and its constructed @{term:def:saturation/primitive} integral representative.
:::

::: {.lemma #lem:coble-eight-integral-plane-seeds title="Eight explicit integral plane lifts over every finite Coble plane"}
Write $B=U_1\oplus U_2\oplus\generators{-1}^{7}$, with @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-bases} $(e_1,f_1)$, $(e_2,f_2)$ and @{term:def:orthogonal-complement/orthogonal} norm-$-1$ vectors $d_1,\ldots,d_7$. Put $P_0=\ZZ e_1+\ZZ e_2$ and, for $1\leq i\leq7$, put
$$
r_i=2(e_1+f_1)+\sum_{j\ne i}d_j,\qquad P_i=s_{r_i}(P_0).
$$
These eight @{term:def:saturation/primitive} integral @{term:def:isotropic-subspace/isotropic} planes have the same order-four discriminant subgroup $J_0=P_0/2P_0\subset B/2B$, and represent the eight distinct $\ker\rho$-orbits above $J_0$. Products of the ten integral @{term:def:reflection-in-a-vector/reflections} of @lem:coble-full-finite-image-root-lifts transport this list to eight @{term:def:saturation/primitive} integral planes over each of the $23\,715$ finite @{term:def:isotropic-subspace/isotropic} planes. Hence they construct representatives of all $189\,720$ integral plane classes of $\ker\rho$, without enumerating the infinite @{term:def:lattice-isometries}. In each transported plane $\ZZ a+\ZZ b$, the three @{term:def:saturation/primitive} lines generated by $a$, $b$, and $a+b$ likewise construct all $569\,160$ integral flag classes.
:::

::: {.proof}
Each $r_i$ has square $8-6=2$, so its @{term:def:reflection-in-a-vector/reflection} is integral. Its mod-two class is $w_i=\sum_{j\ne i}d_j$, @{term:def:orthogonal-complement/orthogonal} to $J_0$; thus $s_{r_i}$ fixes $J_0$ modulo two. The planes $P_i$ are @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic} because they are @{term:def:codomain-of-a-map/images} of $P_0$ under integral isometries. In $J_0^\perp/J_0$, the intrinsic @{term:def:plane-star} of $P_0$ is $s_0=\{w_1,\ldots,w_7\}$ (@lem:plane-stars). The @{term:def:codomain-of-a-map/image} @{term:def:plane-star} $s_i=s_{w_i}(s_0)$ consists of $w_i$ and the six classes $w_i+w_j=d_i+d_j$ for $j\ne i$. Thus $s_i$ has exactly one weight-six class, namely $w_i$, while $s_0$ has seven; the eight @{term:def:plane-star/stars} are pairwise distinct. By @lem:plane-stars(3), they exhaust the eight integral $\ker\rho$-orbits above $J_0$. The ten @{term:def:reflection-in-a-vector/reflections} generate the full finite @{term:def:orthogonal-complement/orthogonal} @{term:def:codomain-of-a-map/image} by @lem:coble-full-finite-image-root-lifts; this @{term:def:group/group} acts transitively on the $23\,715$ totally singular two-planes, and its finite Schreier @{term:def:group-orbit/orbit} tree is explicitly computed in `computations/reports/coble_plane_integral_star_section.py`. Transporting each of the eight seed planes along its tree words @{term:def:group-orbit/preserves} primitivity, isotropy, and distinctness of the intrinsic @{term:def:plane-star/stars}. In each @{term:def:saturation/primitive} rank-two plane, $a,b,a+b$ are @{term:def:saturation/primitive} and represent the three nonzero @{term:def:lattice-discriminant-class/discriminant-classes}; by @thm:cusp-lifting(3), their flags exhaust the three distinct stable-kernel flag @{term:def:group-orbit/orbits} above the plane class. The compact certificate `computations/reports/coble_plane_integral_star_section.json` records the eight standard-basis seed planes, their eight distinct finite @{term:def:plane-star/stars}, a word for every finite plane, and the three line coefficients.
:::

::: {.lemma #lem:coble-explicit-plane-parabolic-image title="Twenty-one integral generators for the complete Coble plane-parabolic image"}
In the decomposition $B=U_1\oplus U_2\oplus\generators{-1}^{7}$ of @lem:coble-eight-integral-plane-seeds, the finite @{term:def:codomain-of-a-map/image} of the integral @{term:def:group-orbit/stabilizer} of $P_0=\ZZ e_1+\ZZ e_2$ is generated by the reductions of the following $21$ explicitly integral isometries: twelve Eichler transvections $t(e_k,d_j+d_7)$ ($k=1,2$, $j=1,\ldots,6$), the central shear $x\mapsto x+(x,e_1)e_2-(x,e_2)e_1$, six @{term:def:reflection-in-a-vector/reflections} $s_{d_j-d_{j+1}}$ ($j=1,\ldots,6$), and the two isometries extending the elementary interchange and shear of the $\ZZ$-basis $(e_1,e_2)$ by the inverse-transpose action on $(f_1,f_2)$. Their reductions generate a @{term:def:group/group} of order
$$
247\,726\,080=\frac{\abs{\Orth(q)}}{23\,715\cdot8}
=\abs{\rho(\Stab_{\Orth(B)}(P_0))}.
$$
Consequently they provide an explicit integral generating section for the full finite @{term:def:group-orbit/stabilizer} of the decorated plane $(J(P_0),s(P_0))$. Conjugating by the certified finite-plane Schreier words supplies such a section for every constructed @{term:def:saturation/primitive} integral plane representative.
:::

::: {.proof}
The Eichler formula $t(e,a)(x)=x+(x,e)a-(x,a)e-\tfrac12(a,a)(x,e)e$ is integral for $a=d_j+d_7$ of square $-2$, and it fixes $P_0$ pointwise. The central shear is integral, fixes $P_0$ pointwise, and @{term:def:form-categories/preserves} the form by its @{term:def:alternating-form/alternating} rank-two operator. The six norm-$-2$ @{term:def:reflection-in-a-vector/reflections} interchange adjacent negative @{term:def:based-module} vectors and fix $P_0$ pointwise. The final two generators act on $P_0$ by elementary matrices in $\GL_2(\ZZ)$ and preserve the @{term:def:hyperbolic-plane/hyperbolic} pairing through the inverse-transpose @{term:def:dualizable-object/dual} action. Thus all $21$ matrices lie in $\Stab_{\Orth(B)}(P_0)$. The executable `computations/reports/coble_plane_integral_star_section.py` constructs every matrix in the diagonal integral @{term:def:based-module}, verifies its [exact]{.other-sense} Gram identity and integral plane preservation, and transports it to the standard $\generators{1}\oplus U\oplus E_8(-1)$ @{term:def:based-module}. Its @{term:def:permutation-representation/faithful} permutation action on the $527$ nonzero singular classes has Schreier--Sims order $247\,726\,080$. By @lem:plane-stars and @thm:coble-plane-stabilizer-image, the full decorated-plane @{term:def:group-orbit/stabilizer} has the displayed @{term:def:index} $23\,715\cdot8$ in $\Orth(q)$. Equality of orders proves that the explicit integral generators exhaust its finite @{term:def:codomain-of-a-map/image}. The conjugation assertion follows from the already verified integral Schreier transporters of @lem:coble-eight-integral-plane-seeds.
:::

The $21$ matrices generate the finite @{term:def:codomain-of-a-map/image}, not the full integral plane @{term:def:group-orbit/stabilizer}: the latter also needs the seven norm-$-1$ sign @{term:def:reflection-in-a-vector/reflections} of $\Orth(\generators{-1}^{7})$, giving the [complete]{.other-sense} $28$-generator family of @thm:coble-plane-stabilizer-image. Its level-two @{term:def:kernel-cokernel} has the [minimal]{.other-sense} $26$-generator family of @prop:coble-level-two-plane-parabolic. The $56$ [exact]{.other-sense} integral conjugates of @cor:coble-level-four-normal-span generate the finite quotient $\Gamma(2)/\Gamma(4)$; they are not asserted to generate the full infinite $\Gamma(2)$.

::: {.proposition #prop:coble-explicit-kernel-flag-transport title="Constructive integral discriminant-kernel transporter for every Coble cusp flag"}
Fix the integral line representatives $u_c$ and the integral plane representatives $P_{J,s}$ constructed by @lem:coble-full-finite-image-root-lifts and @lem:coble-eight-integral-plane-seeds. For each $c\in J\setminus\{0\}$, let $v_{J,s,c}$ be the corresponding @{term:def:saturation/primitive} integral line vector in $P_{J,s}$, obtained by transporting one of $e_1,e_2,e_1+e_2$. There is an explicit finite-word construction of an integral isometry
$$
k_{J,s,c}\in\ker\rho_{T_\Co},\qquad k_{J,s,c}(u_c)=v_{J,s,c}.
$$
It uses only the ten integral generators of the full finite discriminant @{term:def:codomain-of-a-map/image}, the ten integral generators of the vector-parabolic @{term:def:codomain-of-a-map/image}, and the integral seed-plane and flag maps; the finite word problem supplies the required transporter. For $\widetilde\Orth^+(T_\Co)$, the same flag transport can be chosen in the real-spinor-positive subgroup using the integral spinor-negative flag-stabilizer witness of @thm:cusp-lifting.
:::

::: {.proof}
Let $W_J$ be the integral @{term:def:reflection-in-a-vector/reflection} word transporting the @{term:def:base-scheme/base} finite plane to $J$, let $s_i$ transport the @{term:def:base-scheme/base} integral plane to the seed of the required @{term:def:plane-star}, and let $h_t$ be the integral $\GL_2$ extension carrying $e_1$ to the selected one of $e_1,e_2,e_1+e_2$. Let $W_c$ be the integral @{term:def:reflection-in-a-vector/reflection} word carrying the @{term:def:base-scheme/base} @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $e_1$ to $u_c$. Then
$$
g=W_Js_ih_tW_c^{-1}\in\Orth(B),\qquad g(u_c)=v_{J,s,c}.
$$
Since both vectors have @{term:def:lattice-discriminant-class/discriminant-class} $c$, the finite element $\rho(g)$ fixes $c$. Conjugating by $W_c$ identifies this finite @{term:def:group-orbit/stabilizer} with the @{term:def:group-orbit/stabilizer} of the @{term:def:base-scheme/base} class. By @lem:coble-explicit-vector-parabolic-image, its full @{term:def:codomain-of-a-map/image} is generated by ten explicit integral @{term:def:reflection-in-a-vector/reflections} fixing $e_1$ exactly. Factor $\rho(W_c^{-1}gW_c)$ as a word in these ten finite generators, replace each by its integral @{term:def:reflection-in-a-vector/reflection}, and conjugate the resulting integral matrix by $W_c$. This gives $h\in\Stab_{\Orth(B)}(u_c)$ with $\rho(h)=\rho(g)$. Therefore $k=gh^{-1}$ is integral, has trivial discriminant action, and maps $u_c$ to $v_{J,s,c}$. If the normalized real spinor sign is negative, multiply $k$ on the left by the established spinor-negative element of $\ker\rho\intersect\Stab(v_{J,s,c})$ to obtain the positive-sign transporter. For the spinor-positive refinement, start with $\tau_0=-\id_{U_2}\oplus\id_{U_1\perp D}$, which fixes $e_1$, reduces to the identity modulo $2$, and reverses the @{term:def:orientation-classes/orientation} of the positive two-plane. Conjugate $\tau_0$ by $W_Js_ih_t$ to obtain an integral @{term:def:kernel-cokernel} element $\tau_{J,s,c}$ fixing the selected flag vector. The normalized real spinor sign of any integral isometry of $I_{2,9}$ is the sign of the determinant of the upper-left $2\times2$ block in diagonal coordinates: projection of an oriented positive two-plane to the fixed positive coordinate plane is [invertible]{.other-sense}. Choose $k$ or $\tau_{J,s,c}k$ according to this determinant sign. The resulting transporter lies in $\ker\rho\cap O^+(T_\Co)$ and sends $u_c$ to $v_{J,s,c}$. The finite words and integral matrices are implemented in `computations/reports/coble_plane_integral_star_section.py`.
:::

::: {.theorem #thm:cusp-lifting title="Integral cusp lifting"}
Let $\Gamma$ be a @{term:def:group/group} with $\widetilde\Orth^+(T_\Co)\subseteq\Gamma\subseteq\Orth(T_\Co)$, and let $H = \rho_{T_\Co}(\Gamma)$.

1. The map $\Gamma v\mapsto H\cdot[v/2]$ is a bijection from the $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $T_\Co$, which are also its @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, onto the $H$-orbits of nonzero @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$.
2. The map $\Gamma P\mapsto H\cdot(J(P),s(P))$ is a bijection from the $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes onto the $H$-orbits of pairs $(J,s)$ of an order-$4$ @{term:def:discriminant/isotropic-subgroup} $J$ and a @{term:def:plane-star} $s$ of $J$.
3. The map $\Gamma(L\subset P)\mapsto H\cdot(J(P),s(P),[v_L/2])$, with $v_L$ a @{term:def:saturation/primitive-vector} of $L$, is a bijection from the $\Gamma$-orbits of flags of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line in a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane onto the $H$-orbits of triples $(J,s,c)$ with $c$ a nonzero element of $J$.
4. Parts 1–3 hold with $\Gamma\intersect\Orth^+(T_\Co)$ in place of $\Gamma$, using its own finite @{term:def:codomain-of-a-map/image} $H^+\definedas\rho(\Gamma\intersect\Orth^+(T_\Co))$. If $\ker\rho\subseteq\Gamma$, then $H^+=H$.

For $\widetilde\Orth^+(T_\Co) = \ker\rho_{T_\Co}\intersect\Orth^+(T_\Co)$ the three counts are $527$ (@thm:coble-zero-cusp-count(2)), $8\cdot 23\,715 = 189\,720$ and $3\cdot 189\,720 = 569\,160$.
For $\rho_{T_\Co}^{-1}(G_\Co)$ they are $4$, $7$ and $13$.
:::

::: {.proof}
The $\widetilde\Orth^+(T_\Co)$-orbits on vectors, planes and flags coincide with the $\ker\rho$-orbits by the spinor-negative @{term:def:group-orbit/stabilizer} witnesses below. Since $\widetilde\Orth^+(T_\Co)\subseteq\Gamma$, each part therefore reduces to the $\ker\rho$-orbits over a fixed finite datum, [even]{.other-sense} when $\Gamma$ does not contain $\ker\rho$.
Part 1: every nonzero @{term:def:descent-class/isotropic-class} is $[v/2]$ for a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$, the zero class is not, and $\rho(\Stab_{\Orth(B)}(v)) = \Stab_{\Orth(q)}([v/2])$ (@lem:isotropic-classes-lift, @lem:cusp-vector-stabilizer-image(1)), so each @{term:def:injective-map/fibre} is one $\ker\rho$-orbit. Since $-\id\in\ker\rho$ and its normalized real spinor @{term:def:spinor-norm/norm} on $B$ of @{term:def:signature} $(2,9)$ is $(-1)^2=1$ (write $-\id$ as the product of @{term:def:reflection-in-a-vector/reflections} in an @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module}, with two positive and nine negative vectors), vector @{term:def:group-orbit/orbits} are line @{term:def:group-orbit/orbits} also for $\widetilde\Orth^+(T_\Co)$.
Part 2 is @lem:plane-stars(3).
Part 3: two flags with the same triple lie on planes in one $\widetilde\Orth^+(T_\Co)$-orbit by part 2 and the spinor @{term:def:group-orbit/stabilizer} witness below, and with the plane fixed, the line action of $\Stab_{\widetilde\Orth^+(T_\Co)}(P)$ in the proof of @prop:coble-arithmetic-flag-incidence carries one line of class $c$ to the other.
Part 4: the spinor witnesses of @lem:cusp-vector-stabilizer-image(2) and @thm:coble-plane-stabilizer-image(5) lie in $\ker\rho$, lie outside $\Orth^+(T_\Co)$, and stabilize the vector and the plane, respectively. For flags, use the standard plane $P=\generators{e_1,e_2}$ and the line $L=\ZZ e_2$. The element $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ of the proof of @thm:coble-plane-stabilizer-image(5) fixes $e_2$, @{term:def:group-orbit/preserves} $P$, belongs to $\ker\rho$ and has spinor @{term:def:spinor-norm/norm} $-1$. The integral Levi $GL_2(\ZZ)$ in @thm:coble-plane-stabilizer-image(1) acts transitively on @{term:def:saturation/primitive} lines of $P$, and @thm:plane-transitivity-tco carries every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane to $P$. Conjugating $\tau$ therefore supplies a spinor-negative element of $\ker\rho$ stabilizing each flag. Consequently no $\ker\rho$-orbit of vectors, planes or flags [splits]{.other-sense} on intersection with $\Orth^+(T_\Co)$. The subgroup $\Gamma^+=\Gamma\intersect\Orth^+(T_\Co)$ contains $\widetilde\Orth^+(T_\Co)$, so parts 1–3 apply to it with @{term:def:codomain-of-a-map/image} $H^+$. When $\ker\rho\subseteq\Gamma$, the fixed spinor-negative element $\tau\in\ker\rho\subseteq\Gamma$ implies $H^+=H$: for any $g\in\Gamma$ of negative spinor @{term:def:spinor-norm/norm}, $g\tau\in\Gamma^+$ and $\rho(g\tau)=\rho(g)$. Without this additional containment, equality of $H^+$ and $H$ is not asserted.
For $\widetilde\Orth^+(T_\Co)$ the @{term:def:group/group} $H$ is trivial.
For $\rho^{-1}(G_\Co)$ the vector count is @tbl-finite-vector-orbits. The finite $G_\Co$-action on pairs $(J,s)$ has seven @{term:def:group-orbit/orbits} of sizes $2160, 3150, 7560, 9450, 22680, 69120, 75600$; its action on triples $(J,s,c)$ has thirteen @{term:def:group-orbit/orbits} of sizes $2160, 2160, 2160, 7560, 9450, 15120, 22680, 28350, 45360, 69120, 75600, 138240, 151200$. These decompositions are computed in `computations/reports/coble_gco_plane-orbits.py`, with output `computations/reports/coble_gco_plane-orbits-run.txt`, by enumerating the $23\,715$ totally singular planes and their eight @{term:def:plane-star/stars}. The @{term:def:group-orbit/orbit} sizes sum to $189\,720$ and $569\,160$. The same nine generating @{term:def:reflection-in-a-vector/reflections} act faithfully on the $527$ nonzero singular vectors because those vectors span the ten-dimensional quadratic space. Schreier--Sims gives @{term:def:group/group} order $696\,729\,600$, agreeing with @thm:coble-heegner-finite-orbits.

:::

::: {.remark #rmk:cusp-lifting-context title="The double-quotient form of cusp lifting"}

The double-quotient form of parts 1--3, with the spinor hypothesis of part 4 separated from the @{term:def:kernel-cokernel} containment $\ker\rho\iscontainedin\Gamma$, is @thm:coble-integral-lifting-fibre, whose item 4 states the counts for the three subgroups above.
:::

## Necessary restrictions on maps to Enriques cusps {#sec-possible-cusp-images}

::: {.proposition #prop:possible-cusp-images title="Enriques cusps that can contain Coble cusps"}
Let $e$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line and $J$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane of $T_\Co = \alpha^{\perp}_{T_\En}$, viewed in $T_\En$.

1. The @{term:def:lattice/lattice} $e^{\perp T_\En}/e$ has a vector of square $-2$. So in the AEGS numbering the Enriques $0$-cusp of $e$ is not cusp $1$, and it is one of $2,3,4,5$.
2. The @{term:def:lattice/lattice} $J^{\perp T_\En}/J$ has a vector of square $-2$. So the Enriques $1$-cusp of $J$ is not one of the double-rectangle cusps $12,\ 13,\ 14,\ 15$, and it is one of $34,\ 35,\ 45,\ 55,\ 245$.
:::

::: {.proof}
The sublattice $T_\Co$ is @{term:def:saturation/primitive} in $T_\En$, being an @{term:def:orthogonal-complement/orthogonal-complement}, so $e$ and $J$ are @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic} in $T_\En$. Since $e, J\subset\alpha^{\perp}$, the root $\alpha$ lies in $e^{\perp T_\En}$ and in $J^{\perp T_\En}$. Adding an @{term:def:isotropic-subspace/isotropic-vector} @{term:def:orthogonal-complement/orthogonal} to $\alpha$ does not change $\alpha^2$, so the class of $\alpha$ in each quotient has square $-2$.
The @{term:not:reflection-groups-sign-convention} of the Enriques $0$-cusp $1$ has all @{term:not:lattice-basic-invariants/norms} divisible by $4$, so it has no vector of square $-2$.
The double-rectangle cusps $12,\ 13,\ 14,\ 15$ lie over the segment-flipping $1$-cusp, whose negative quotient is $E_8(2)$ [@AEGS25, Fig. 4], and $E_8(2)$ has all @{term:not:lattice-basic-invariants/norms} divisible by $4$. Figure 4 draws $245$ with a single rectangle, so the root-square obstruction does not exclude it. This proves only the displayed necessary candidate set, not that every candidate is realized.
:::
