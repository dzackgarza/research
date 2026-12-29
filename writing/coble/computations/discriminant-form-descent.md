---
title: Discriminant-form descent
unit: method
status: reusable
tags:
  - discriminant-form
  - descent
  - isotropic-orbits
  - cusps
  - method
notes: |-
  Provenance: the invariant-orbit statements of [@AE22] and [@GHS08] as used by the Coble chapter; the
  failure entries are the records named in the register, each of which was run at the provider pin it
  names.
---

# Discriminant-form descent {#sec-discriminant-descent}


A counting problem about @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of an @{term:def:definiteness/indefinite} @{term:def:lattice/lattice} is often attacked by passing to the @{term:def:metric-dual/discriminant-group}, where the set of classes is finite and the isometries act through the @{term:def:discriminant-rep/representation} $\rho_{L,q}$.

## The mechanism {#sec-descent-mechanism}

::: {.definition #def:descent-class title="The descent class of a primitive vector" defines="descent class; v-star|$v^*$; isotropic class; c-l|$\mathcal C(L)$; isotropic-classes|isotropic classes"}

Let $L$ be an @{term:def:even-lattice/even} @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice} with discriminant @{term:def:group/group} $A_L=L^\sharp/L$ and discriminant form $q_L$.
For a nonzero $v\in L$ the @{term:def:lattice-divisibility/divisibility} $\divisibility_L(v)$ of @def:lattice-divisibility is a positive integer, and
$$
v^* \definedas \frac{v}{\divisibility_L(v)} \in A_L
$$
is its @{term:def:descent-class}.
Write
$$
\mathcal C(L) \definedas \theset{c \in A_L \st q_L(c) = 0}
$$
for the set of @{term:def:descent-class/isotropic-classes}, the zero class included.
:::

::: {.lemma #lem:descent-well-defined title="The descent class is isotropic and equivariant"}

Let $v \in L^{\mathrm{prim}}[0]$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vector.
Then $q_L(v^*) = 0$, so $v^* \in \mathcal C(L)$; and for every $g \in \Orth(L)$ one has $(gv)^* = \rho_{L,q}(g)(v^*)$, where $\rho_{L,q}$ is the @{term:def:discriminant-rep/quadratic-discriminant-representation} of $\Orth(L)$ on $A_L$.
:::

::: {.proof}

$v$ @{term:def:saturation/primitive} means $v/\divisibility_L(v) \in L^\sharp$, so $v^*$ is a class, and $q_L(v^*) = (v^*)^2 \bmod 2\bZ = v^2/\divisibility_L(v)^2 = 0$ because $v$ is @{term:def:isotropic-subspace/isotropic}.
An isometry @{term:def:form-categories/preserves} $\beta$, hence $\divisibility_L(gv) = \divisibility_L(v)$, and it passes to $A_L$ because it maps $L$ to $L$; so $(gv)^* = \rho_{L,q}(g)(v^*)$.
:::

Define the attained subset
$$ \mathcal C_{\mathrm{prim}}(L) \definedas \theset{[v/\divisibility_L(v)]\in\mathcal C(L)\st v\in L^{\mathrm{prim}}[0]}. $$
By @lem:descent-well-defined the invariant of a $\Gamma$-orbit, for $\Gamma\leq\Orth(L)$, is the $\rho_{L,q}(\Gamma)$-orbit of its class, not necessarily the class itself. The induced map from $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} onto $\rho_{L,q}(\Gamma)$-orbits in $\mathcal C_{\mathrm{prim}}(L)$ is surjective by the definition of the attained subset. For example, in $L=U\perp U\perp U(2)$, swapping the two @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors of the last summand is an integral isometry but interchanges their distinct divided classes.

## The integral orbit-fibre formula {#sec-descent-fibre}

For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $P\subset L$, define its discriminant @{term:def:codomain-of-a-map/image} intrinsically by
$$ D(P)\definedas\im\qty{(P_{\QQ}\cap L^\sharp)\to A_L}. $$
For a flag $x=(X_1\subsetneq\cdots\subsetneq X_r)$ of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} sublattices, put $D(x)=(D(X_1),\dots,D(X_r))$.

- for a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $v$, $D(v)=[v/\divisibility_L(v)]$ is one class, with the point @{term:def:group-orbit/stabilizer} $\Stab_Q(D(v))$;
- for an unoriented line $X=\ZZ v$, $D(X)=\langle[v/\divisibility_L(v)]\rangle$ is a @{term:def:group/cyclic} subgroup. Its @{term:def:group-orbit/stabilizer} contains the point @{term:def:group-orbit/stabilizer}:
  $$ \Stab_Q(D(v))\leq\Stab_Q(D(X)). $$
  Outside the two-torsion case the larger @{term:def:group/group} typically also contains automorphisms sending $D(v)$ to $-D(v)$; for example, when $A_L$ has an element of order three [represented]{.other-sense} by $c$, multiplication by $-1$ stabilizes $\langle c\rangle$ but not $c$;
- for a plane, $D(P)$ is the @{term:def:discriminant/isotropic-subgroup} displayed above and need not be @{term:def:group/cyclic};
- for a flag, $D(x)$ is the chain of those discriminant subgroups, again with the @{term:def:group-orbit/stabilizer} of the chain.

::: {.lemma #lem:descent-subobject-data title="The subobject data are well defined and equivariant"}
For every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} sublattice $X\leq L$, the subgroup $D(X)$ is @{term:def:isotropic-subspace/isotropic}. If $X=\ZZ v$ is @{term:def:saturation/primitive}, then
$$ X_\QQ\cap L^\sharp=\ZZ\cdot\frac{v}{\divisibility_L(v)},\qquad D(X)=\langle[v/\divisibility_L(v)]\rangle. $$
For every $g\in\Orth(L)$,
$$ D(gX)=\rho_{L,q}(g)(D(X)), $$
and consequently $D(gx)=\rho_{L,q}(g)(D(x))$ for each object type above.
:::

::: {.proof}
If $x\in X_\QQ\cap L^\sharp$, then $x\in X_\QQ$ and $X$ is @{term:def:isotropic-subspace/totally-isotropic}, so $q_L(x)=0$; hence every class in the @{term:def:codomain-of-a-map/image} is @{term:def:isotropic-subspace/isotropic}. For $X=\ZZ v$, an element $av\in L^\sharp$ is determined by the least positive denominator of $a$, namely $1/\divisibility_L(v)$, so the displayed intersection is the @{term:def:cyclic-module} generated by $v/\divisibility_L(v)$.

An isometry $g$ @{term:def:group-orbit/preserves} $L^\sharp$ and carries $X_\QQ$ to $(gX)_\QQ$, so it carries the intersection to the corresponding intersection for $gX$. Passing to $A_L$ gives the displayed equivariance; for a flag it is applied term by term.
:::

::: {.theorem #thm:descent-double-coset title="The orbit fibre over one discriminant datum: the actual double cosets"}
Let $L$ be @{term:def:even-lattice/even} and @{term:def:polarization/nondegenerate}, and let $Q=\rho_{L,q}(\Orth(L))$. Fix an actual integral object $x$ of one of the kinds above—@{term:def:primitive-embedding/primitive} vector, unoriented line, plane, or flag—and let $D(x)$ be its matching finite datum: a class for a vector, a @{term:def:group/cyclic} subgroup for a line, an @{term:def:orthogonal-complement/isotropic} subgroup for a plane, or a chain of @{term:def:discriminant/isotropic-subgroups} for a flag. Choose the full integral @{term:def:group-orbit/orbit} $\mathcal X=\Orth(L)\cdot x$, and put $D=D(x)$. Put
$$ F=\Stab_Q(D),\qquad \mathcal G_D=\rho_{L,q}^{-1}(F). $$
If the orbit-fibre $\mathcal F_{\mathcal X}(D)=\{y\in\mathcal X:D(y)=D\}$ is nonempty, then $\mathcal G_D$ acts transitively on it. Thus $\mathcal F_{\mathcal X}(D)$ is the single @{term:def:group-orbit/orbit} $\mathcal G_D\cdot x$, [even]{.other-sense} when several integral objects of this fixed type have the same finite datum.

For $\Gamma\leq\Orth(L)$, put $\Gamma_D=\Gamma\cap\mathcal G_D$ and write $\mathcal G_D(x)=\Stab_{\mathcal G_D}(x)$. The $\Gamma_D$-orbits in this @{term:def:injective-map/fibre} are exactly
$$ (\Gamma\cap\mathcal G_D)\backslash\mathcal G_D/\mathcal G_D(x). $$
In particular, if $K=\ker\rho_{L,q}\subseteq\Gamma$, set $H=\rho_{L,q}(\Gamma)$ and $S=\rho_{L,q}(\Stab_{\Orth(L)}(x))$. The @{term:def:group-orbit/orbit} count is
$$ (H\cap F)\backslash F/S. $$
For any translated datum $qD$ with $q\in Q$ and $\widetilde q\in\Orth(L)$ a lift of $q$, the @{term:def:injective-map/fibre} over $qD$ is $\widetilde q\,\mathcal F_{\mathcal X}(D)$ and, under the same @{term:def:kernel-cokernel} hypothesis, its $\Gamma_{qD}=\Gamma\cap\rho^{-1}(\Stab_Q(qD))$-orbits are
$$ (q^{-1}Hq\cap F)\backslash F/S. $$
:::

::: {.proof}
Let $y\in\mathcal F_{\mathcal X}(D)$. Since $\mathcal X$ is one $\Orth(L)$-orbit, some $g\in\Orth(L)$ satisfies $gx=y$. Equivariance gives $\rho_{L,q}(g)D=D$, hence $g\in\mathcal G_D$. Therefore $\mathcal G_D$ acts transitively on the @{term:def:injective-map/fibre}.

The full @{term:def:group/group} $\Gamma$ need not preserve the @{term:def:injective-map/fibre} over $D$. Its subgroup $\Gamma_D=\Gamma\cap\mathcal G_D$ does, and the transitive $\mathcal G_D$-action on that @{term:def:injective-map/fibre} has @{term:def:group-orbit/stabilizer} $\mathcal G_D(x)$. Thus the $\Gamma_D$-orbits are the displayed double cosets. If $K\subseteq\Gamma$, reduction modulo $K$ is @{term:def:permutation-representation/faithful} on these double cosets: the @{term:def:group/group} $\mathcal G_D$ is $\rho^{-1}(F)$, $\Gamma\cap\mathcal G_D$ is $\rho^{-1}(H\cap F)$, and $\mathcal G_D(x)$ maps to $S$. Conjugation by $\widetilde q$ identifies the new @{term:def:injective-map/fibre} with the old one and replaces $H$ by $q^{-1}Hq$; the order of a double-coset family is therefore independent of the chosen representative and lift. To classify the @{term:def:group-orbit/orbits} of the full $\Gamma$ on $\mathcal X$, take one datum from each $H$-orbit on the finite data attained by $\mathcal X$ and use the corresponding fibre-orbit sets.
:::

::: {.corollary #cor:descent-full-orbit-double-coset title="The full integral orbit is one finite double-coset set"}

Keep the notation of @thm:descent-double-coset and assume $K=\ker\rho_{L,q}\subseteq\Gamma$. Put
$$ H=\rho_{L,q}(\Gamma),\qquad S=\rho_{L,q}\qty{\Stab_{\Orth(L)}(x)}. $$
There is a bijection
$$ \Gamma\backslash\mathcal X\ \longleftrightarrow\ H\backslash Q/S,\qquad
\Gamma\cdot gx\ \longmapsto\ H\rho_{L,q}(g)S . $$
This holds for each of the stated object types: a @{term:def:saturation/primitive-vector}, an unoriented line, a plane, or a flag. In particular, the right-hand side uses the @{term:def:codomain-of-a-map/image} of the actual full integral @{term:def:group-orbit/stabilizer} of $x$; no identification of that @{term:def:codomain-of-a-map/image} with $F=\Stab_Q(D(x))$ is assumed.
:::

::: {.proof}
The map $g\mapsto gx$ identifies $\mathcal X$ with $\Orth(L)/\Stab_{\Orth(L)}(x)$, so its $\Gamma$-orbit set is $\Gamma\backslash\Orth(L)/\Stab_{\Orth(L)}(x)$. The normal subgroup $K$ is contained in the left subgroup $\Gamma$. Thus [@SH23, Lemma 3.6], with its normal subgroup $U=K$, its left subgroup $\Gamma$ and its right subgroup $\Stab_{\Orth(L)}(x)$, reduces these integral double cosets to $H\backslash Q/S$ without changing their [index]{.other-sense} set. The displayed bijection is the resulting map on representatives.
:::

::: {.corollary #cor:descent-finite-orbit-sum title="The sum over finite orbits"}
With $\mathcal X$ as above, let $\mathcal R$ be a set of representatives of the $H=\rho_{L,q}(\Gamma)$-orbits on the finite data attained by $\mathcal X$. If $K\subseteq\Gamma$, the total number of $\Gamma$-orbits in $\mathcal X$ is the sum over $D\in\mathcal R$ of the double-coset counts in @thm:descent-double-coset. No surjectivity assumption on $\rho_{L,q}(\Gamma)$ is used. Surjectivity of $\rho_{L,q}$ on $\Orth(L)$ is used only to choose an integral lift of any desired $q\in Q$.
:::

::: {.proof}

The data map is $\Gamma$-equivariant with the action through $H$. Its preimages of the distinct $H$-orbits are disjoint $\Gamma$-invariant subsets partitioning $\mathcal X$. Every $\Gamma$-orbit over an $H$-orbit meets the @{term:def:injective-map/fibre} over its chosen representative $D$, since the @{term:def:codomain-of-a-map/image} $H$ acts transitively on that @{term:def:group-orbit/orbit}. Two elements in the @{term:def:injective-map/fibre} are $\Gamma$-equivalent precisely when they are equivalent under the @{term:def:group-orbit/stabilizer} of $D$ in $\Gamma$. Applying @thm:descent-double-coset in each @{term:def:injective-map/fibre} and summing gives the result.
:::

Here $S\leq F$, because $\Stab_{\Orth(L)}(x)$ @{term:def:group-orbit/preserves} $D(x)$ by @lem:descent-subobject-data; the @{term:def:injective-map/fibre} over $D$ is one $\Gamma_D$-orbit exactly when $(H\cap F)S=F$. This is a transitivity criterion for the fibre-preserving subgroup $\Gamma_D$, not a claim that the full $\Gamma$ acts on the fixed @{term:def:injective-map/fibre}.

::: {.example #ex:proper-line-stabilizer-image title="Distinct discriminant-kernel orbits over the same divided class"}

Let $B=U\perp\langle-12\rangle$ with @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} $e,f$ and @{term:def:orthogonal-complement/orthogonal} generator $k$ of square $-12$. Put $L=B(2)$ and $\ell=\ZZ e$. Scaling the form @{term:def:group-orbit/preserves} the integral isometry @{term:def:group/group}, and $\divisibility_L(e)=2$. In this @{term:def:based-module} the matrix
$$
g=\begin{pmatrix}3&2&12\\32&27&144\\4&3&17\end{pmatrix}
$$
satisfies $g^t G g=G$ for $G=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-12\end{pmatrix}$ and has determinant $1$. Thus $g\in\Orth(L)$. Since $ge=3e+32f+4k\equiv e\pmod{2L}$, its discriminant action fixes $[e/2]$.

The inclusion $B^\sharp\subset L^\sharp=\tfrac12 B^\sharp$ identifies $A_B$ with an invariant subgroup of $A_L$ because $B$ and $L$ have the same underlying module. The class of $k/12$ generates $A_B\cong\ZZ/12$. The last column of $g$ gives $g[k/12]=17[k/12]=5[k/12]$. For $h\in\Stab_{\Orth(L)}(\ell)$ we have $h(k)\in\ell^{\perp B}=\ZZ e\oplus\ZZ k$. Its square in $B$ is $-12$, so $h(k)=ae\pm k$. Since $h(k/12)\in B^\sharp$, pairing with $f$ gives $12\mid a$. Thus $h$ acts on $A_B$ by $1$ or $-1$.

Consequently $\rho_{L,q}(g)\in F\setminus S$ in @thm:descent-double-coset. The lines $\ell$ and $g\ell$ have the same divided class and lie in the same $\Orth(L)$-orbit. If $u\in\ker\rho_{L,q}$ carried $\ell$ to $g\ell$, then $u^{-1}g$ would fix $\ell$ and act by $5$ on $A_B$, a contradiction.
:::

## Spinor restriction {#sec-descent-spinor}

::: {.proposition #prop:descent-spinor-fibre title="Orbit-by-orbit spinor restriction"}

Let $\Gamma\leq\Orth(L)$ and put $\Gamma^+=\Gamma\intersect\Orth^+(L)$, where $\Orth^+(L)$ is the normalized real spinor @{term:def:kernel-cokernel} (@def:lattice-spinor-kernels). Fix an integral object $x$ in a full orthogonal-group @{term:def:group-orbit/orbit} $\mathcal X$, and write $B_x=\Stab_\Gamma(x)$ and $\chi=\spinornorm_\bR|_\Gamma$. The number of $\Gamma^+$-orbits in the single $\Gamma$-orbit $\Gamma x$ is
$$ [\chi(\Gamma):\chi(B_x)]. $$
In particular, if $\chi(\Gamma)=\{\pm1\}$, that @{term:def:group-orbit/orbit} remains one @{term:def:group-orbit/orbit} exactly when its actual integral @{term:def:group-orbit/stabilizer} contains a spinor-negative element; otherwise it [splits]{.other-sense} into two. If $\chi$ is trivial on $\Gamma$, there is no splitting. No assumption that $\Gamma x$ lies in a fixed discriminant-datum @{term:def:injective-map/fibre} is made.

With the notation of @thm:descent-double-coset, the $\Gamma^+\cap\mathcal G_D$-orbits in the fixed-datum @{term:def:injective-map/fibre} $\mathcal G_D\cdot x$ are always computed by the unreduced double cosets
$$ (\Gamma^+\cap\mathcal G_D)\backslash\mathcal G_D/\Stab_{\mathcal G_D}(x). $$
The analogous @{term:def:index} formula holds within each $\Gamma\cap\mathcal G_D$-orbit in that @{term:def:injective-map/fibre}. If $K=\ker\rho_{L,q}\subseteq\Gamma^+$, these double cosets reduce to $(H^+\cap F)\backslash F/S$ with $H^+=\rho_{L,q}(\Gamma^+)$. This simplification is not allowed merely because $K\subseteq\Gamma$: $\Gamma^+$ need not contain $K$.


:::

::: {.proof}

The @{term:def:group-orbit/orbit} map identifies $\Gamma x$ with $\Gamma/B_x$. Hence its $\Gamma^+$-orbits are $\Gamma^+\backslash\Gamma/B_x$. As $\Gamma^+=\ker\chi$ is normal in $\Gamma$, the map $\Gamma^+gB_x\mapsto\chi(g)\chi(B_x)$ is bijective: equality of the @{term:def:codomain-of-a-map/image} cosets means $\chi(g')=\chi(g)\chi(b)$ for some $b\in B_x$, so $g'(gb)^{-1}\in\Gamma^+$ and $g'$ belongs to the same double coset. Surjectivity follows from the definition of $\chi(\Gamma)$. This proves the @{term:def:index} and both cases of the splitting assertion. Conjugation by any element of $\Gamma$ transports the @{term:def:group-orbit/stabilizer} and @{term:def:group-orbit/preserves} its spinor @{term:def:codomain-of-a-map/image}.

Apply this argument also to $\Gamma\cap\mathcal G_D$ and its normal spinor @{term:def:kernel-cokernel} $\Gamma^+\cap\mathcal G_D$. The unreduced fixed-fibre formula is @thm:descent-double-coset with $\Gamma^+$ substituted for $\Gamma$, since it is the fibre-preserving subgroup that acts on that @{term:def:injective-map/fibre}. Only when $K\subseteq\Gamma^+$ does the reduction of that theorem apply.

:::

A sign refinement is indexed at the @{term:def:group/group} that acts on the object and not at a larger one: @cor:sign-sensitive-splitting states the full-orbit and the fixed-datum cases separately, and @ex:sign-sensitive-splitting-u2 is a @{term:def:injective-map/fibre} on which the global @{term:def:index} is two and the @{term:def:index} at $\Gamma\cap\mathcal G_D$ is one.


## Flags {#sec-descent-flags}

Fix the full integral @{term:def:group-orbit/orbit} of the flag $x=(P,L)$ with $L\subset P$, and apply @thm:descent-double-coset on that @{term:def:group-orbit/orbit}. Set $J=D(P)$ and $C=D(L)$, both as @{term:def:discriminant/isotropic-subgroups} of $A_L$, and
$$ F_{J,C}=\Stab_Q(J)\cap\Stab_Q(C). $$
Within this full integral @{term:def:group-orbit/orbit}, the @{term:def:group-orbit/orbits} of flags over $(J,C)$ under the fibre-preserving subgroup are governed by
$$ (\Gamma\cap\rho^{-1}(F_{J,C}))\backslash\rho^{-1}(F_{J,C})/\Stab_{\rho^{-1}(F_{J,C})}(P,L). $$
If $K\subseteq\Gamma$, this reduces to the corresponding double coset with $H\cap F_{J,C}$ on the left and $\rho(\Stab_{\Orth(L)}(P)\cap\Stab_{\Orth(L)}(L))$ on the right.

::: {.proposition #prop:descent-flag-endpoints title="Endpoint maps on the actual finite double cosets"}

Let $G=\Orth(L)$, $K=\ker\rho_{L,q}$, $K\subseteq\Gamma\subseteq G$, $Q=\rho_{L,q}(G)$ and $H=\rho_{L,q}(\Gamma)$. Choose representatives $\ell_i$ and $P_j$ of the $G$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and planes, respectively, and put
$$
S_i=\rho_{L,q}(\Stab_G(\ell_i)),\qquad T_j=\rho_{L,q}(\Stab_G(P_j)).
$$
Choose a representative $x_r=(\ell_r'\subset P_r')$ of each $G$-orbit of flags and put $U_r=\rho_{L,q}(\Stab_G(x_r))$. For every $r$ choose the indices $i(r),j(r)$ and integral transporters $a_r,b_r\in G$ with $a_r\ell_{i(r)}=\ell_r'$ and $b_rP_{j(r)}=P_r'$.

The line, plane and flag $\Gamma$-orbit sets are respectively
$$
\bigsqcup_i H\backslash Q/S_i,\qquad
\bigsqcup_j H\backslash Q/T_j,\qquad
\bigsqcup_r H\backslash Q/U_r.
$$
The endpoint map on the $r$-th summand of the last set is
$$
HqU_r\ \longmapsto\
\qty{(i(r),Hq\rho_{L,q}(a_r)S_{i(r)}),\
(j(r),Hq\rho_{L,q}(b_r)T_{j(r)})}.
$$
Its @{term:def:codomain-of-a-map/image}, and not necessarily its [domain]{.other-sense}, is the incidence relation between line and plane @{term:def:group-orbit/orbits}. No equality of a flag @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image} with an intersection of the @{term:def:codomain-of-a-map/images} of its two endpoint @{term:def:group-orbit/stabilizers} is assumed.

:::

::: {.proof}

The three decompositions follow from @cor:descent-full-orbit-double-coset on each full $G$-orbit separately. Every element of $\Stab_G(x_r)$ fixes both endpoints of $x_r$, so
$$
U_r\subseteq\rho_{L,q}(a_r)S_{i(r)}\rho_{L,q}(a_r)^{-1},
\qquad
U_r\subseteq\rho_{L,q}(b_r)T_{j(r)}\rho_{L,q}(b_r)^{-1}.
$$
These inclusions give well-defined endpoint maps: replacing $q$ by $hqu$ with $h\in H$ and $u\in U_r$ leaves both endpoint double cosets unchanged. For $q=\rho_{L,q}(g)$ the pair displayed is precisely the @{term:def:group-orbit/orbit} of $g\ell_r'=ga_r\ell_{i(r)}$ and the @{term:def:group-orbit/orbit} of $gP_r'=gb_rP_{j(r)}$. This also proves independence of the chosen transporters: another transporter differs on the right by an integral @{term:def:group-orbit/stabilizer} of the chosen representative. Every flag lies in one of the full $G$-orbits and therefore produces such a pair. Conversely, every displayed pair is realized by a flag, since $q$ has an integral lift $g\in G$. This proves equality with the incidence relation.

The number of flag @{term:def:group-orbit/orbits} alone is not a certificate of the number of distinct endpoint pairs. With a joint character in place of $\rho_{L,q}$ and its @{term:def:kernel-cokernel} contained in $\Gamma$, the same proof applies to the joint @{term:def:codomain-of-a-map/image}. For a fixed discriminant chain the formula preceding this proposition is used separately on every full $G$-orbit attaining that chain.

:::



## Forgetting a flag, and the incidence bijections {#sec-descent-forget}

::: {.lemma #lem:flag-datum-compatibility title="The datum of a flag is the chain of the data of its components"}

Let $L$ be @{term:def:even-bilinear-form/even} and @{term:def:polarization/nondegenerate}, let $x=(\ell\subset P)$ be a flag with $\ell$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line and $P$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane, and put
$$ C\definedas D(\ell)\leq A_L,\qquad J\definedas D(P)\leq A_L, $$
so that $C$ is the @{term:def:group/cyclic} subgroup generated by the class of $v/\divisibility_L(v)$, for a generator $v$ of $\ell$, and $J$ is the @{term:def:discriminant/isotropic-subgroup} $\im(P_\QQ\cap L^\sharp\to A_L)$ of @sec-descent-fibre; the datum of the flag is the pair $D(x)=(C,J)$.
Then $C\subseteq J$, both are @{term:def:isotropic-subspace/isotropic}, and for every $g\in\Orth(L)$
$$ D(g\ell)=\rho_{L,q}(g)(C),\qquad D(gP)=\rho_{L,q}(g)(J). $$
So the forgetting maps $\pi_\ell\colon y\mapsto\ell$ and $\pi_P\colon y\mapsto P$ commute with the datum: the data of $\pi_\ell y$ and of $\pi_P y$ are the two components of $D(y)$, for every flag $y$.

Consequently $\pi_\ell$ and $\pi_P$ carry the full flag @{term:def:group-orbit/orbit} $\mathcal X_{\mathrm{fl}}=\Orth(L)\cdot x$ onto the line @{term:def:group-orbit/orbit} $\mathcal X_\ell=\Orth(L)\cdot\ell$ and the plane @{term:def:group-orbit/orbit} $\mathcal X_P=\Orth(L)\cdot P$ respectively, $\Orth(L)$-equivariantly, and their @{term:def:injective-map/fibres} over full-orbit points are
$$ \pi_\ell^{-1}(\ell')=\Stab_{\Orth(L)}(\ell')\cdot P',\qquad \pi_P^{-1}(P')=\Stab_{\Orth(L)}(P')\cdot\ell', $$
for any plane $P'$ with $(\ell'\subset P')\in\mathcal X_{\mathrm{fl}}$ and any line $\ell'$ with $(\ell'\subset P')\in\mathcal X_{\mathrm{fl}}$; that is, a @{term:def:injective-map/fibre} is one @{term:def:group-orbit/stabilizer} @{term:def:group-orbit/orbit} of incident objects occurring in the flag @{term:def:group-orbit/orbit}, not the set of all planes through $\ell'$ or all lines in $P'$.
So $\pi_\ell$ is @{term:def:injective-map/injective} exactly when those @{term:def:group-orbit/orbits} are singletons.

:::

::: {.proof}

For the containment, let $\ell=\ZZ v$ with $v$ @{term:def:saturation/primitive}.
The class of $v/\divisibility_L(v)$ generates $C$ by @lem:descent-subobject-data, and $v/\divisibility_L(v)\in P_\QQ$ because $v\in\ell\subset P$; so that class lies in the @{term:def:codomain-of-a-map/image} of $P_\QQ\cap L^\sharp\to A_L$, which is $J$, and therefore so does the subgroup it generates.
Isotropy of $J$ is @lem:descent-subobject-data, and $C\subseteq J$ inherits it.

The equivariance is @lem:descent-subobject-data applied to the line and to the plane, together with $D(x)=(D(\ell),D(P))$: the datum of a flag is the pair of component data, so forgetting carries it to its components.

Surjectivity on the full @{term:def:group-orbit/orbits}: a line of $\mathcal X_\ell$ is $g\ell$ and equals $\pi_\ell(gx)$ with $gx\in\mathcal X_{\mathrm{fl}}$, and likewise for planes.
For the @{term:def:injective-map/fibre} over $\ell'$, take $g\in\Orth(L)$ with $g\ell=\ell'$, so that $gx=(\ell'\subset gP)$ lies over $\ell'$; then $P'=gP$ and $\Stab_{\Orth(L)}(\ell')\cdot P'\subseteq\pi_\ell^{-1}(\ell')$.
Conversely let $(\ell'\subset P')\in\mathcal X_{\mathrm{fl}}$, say $P'=hP$ with $h\ell=\ell'$; then $h^{-1}g\ell=\ell$, and $hg^{-1}\in\Stab_{\Orth(L)}(\ell')$, so $P'=hg^{-1}gP$ lies in $\Stab_{\Orth(L)}(\ell')\cdot gP$.
The computation for $\pi_P$ is the same with the roles exchanged, and the injectivity criterion is immediate.

:::

::: {.lemma #lem:chain-stabilizer title="The group of a fixed chain, and the sets it acts on"}

Let $L$ be @{term:def:even-bilinear-form/even} and @{term:def:polarization/nondegenerate}, $\Gamma\leq\Orth(L)$, $Q=\rho_{L,q}(\Orth(L))$, and let $(C,J)$ be a chain of @{term:def:orthogonal-complement/isotropic} subgroups of $A_L$ with $C\subseteq J$.
Put
$$ F_{C,J}\definedas\Stab_Q(C)\intersect\Stab_Q(J),\qquad \Gamma_{(C,J)}\definedas\Gamma\intersect\rho_{L,q}^{-1}\qty(F_{C,J}), $$
and write
$$ \Phi(C,J)\definedas\theset{\text{primitive isotropic flags }(\ell\subset P)\st D(\ell)=C,\ D(P)=J}, $$
$$ \Sigma_2(J)\definedas\theset{\text{primitive isotropic planes }P\st D(P)=J},\qquad
   \Sigma_1(C)\definedas\theset{\text{primitive isotropic lines }\ell\st D(\ell)=C} $$
for the flags of datum $(C,J)$, the planes of datum $J$ and the lines of datum $C$, taken over *all* objects of the indicated @{term:def:rank-of-free-module/ranks} with that datum.
Then $\Gamma_{(C,J)}$ acts on each of these three sets, and for $\Gamma$ itself: if $\rho_{L,q}(\Gamma)\subseteq\Stab_Q(C)$ then $\Gamma$ @{term:def:group-orbit/preserves} $\Sigma_1(C)$; if $\rho_{L,q}(\Gamma)\subseteq\Stab_Q(J)$ then $\Gamma$ @{term:def:group-orbit/preserves} $\Sigma_2(J)$; and if $\rho_{L,q}(\Gamma)\subseteq F_{C,J}$ then $\Gamma$ @{term:def:group-orbit/preserves} all three, in particular $\Phi(C,J)$.
When the set in question is nonempty, each of these conditions is also necessary.
Moreover the forgetting maps of @lem:flag-datum-compatibility restrict to $\Gamma_{(C,J)}$-equivariant maps
$$ \Phi(C,J)\longrightarrow\Sigma_1(C),\qquad \Phi(C,J)\longrightarrow\Sigma_2(J). $$
:::

::: {.proof}

For $g\in\Gamma_{(C,J)}$ and a flag $y=(\ell\subset P)$ of datum $(C,J)$ one has $D(\ell)=C$ and $D(P)=J$, so by @lem:flag-datum-compatibility
$$ D(g\ell)=\rho_{L,q}(g)(C)=C,\qquad D(gP)=\rho_{L,q}(g)(J)=J, $$
because $\rho_{L,q}(g)\in F_{C,J}$; hence $g y\in\Phi(C,J)$.
The same two identities give the action on $\Sigma_2(J)$ and on $\Sigma_1(C)$.
For the separate conditions: by @lem:flag-datum-compatibility an element $g\in\Gamma$ carries a line of datum $C'$ to a line of datum $\rho_{L,q}(g)(C')$, a plane of datum $J'$ to a plane of datum $\rho_{L,q}(g)(J')$, and a flag of datum $(C',J')$ to a flag of datum $\qty(\rho_{L,q}(g)(C'),\rho_{L,q}(g)(J'))$.
So $\rho_{L,q}(g)$ stabilizing $C$ @{term:def:group-orbit/preserves} $\Sigma_1(C)$, stabilizing $J$ @{term:def:group-orbit/preserves} $\Sigma_2(J)$, and stabilizing both @{term:def:group-orbit/preserves} $\Phi(C,J)$; that gives the three sufficient conditions.
For the necessity under nonemptiness, let $\ell\in\Sigma_1(C)$; then $g\ell\in\Sigma_1(C)$ forces $\rho_{L,q}(g)(C)=D(g\ell)=C$, so $\rho_{L,q}(\Gamma)$ fixes $C$; the same argument with a plane in $\Sigma_2(J)$ gives the condition for $J$; and a flag in $\Phi(C,J)$ gives both at once.

For the restriction statement: by @lem:flag-datum-compatibility the forgetting maps commute with the datum and are $\Orth(L)$-equivariant, hence $\Gamma_{(C,J)}$-equivariant, and they carry $\Phi(C,J)$ into $\Sigma_1(C)$ and into $\Sigma_2(J)$ respectively.
:::

::: {.lemma #lem:zero-datum-divisibility title="Zero line datum and divisibility one"}

Let $L$ be integral and @{term:def:polarization/nondegenerate}, let $\ell=\ZZ v$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line with $v$ @{term:def:saturation/primitive}, and let $C=D(\ell)$.
Then
$$ C=0\quad\Longleftrightarrow\quad \divisibility_L(v)=1 . $$
Consequently a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $P$ realizes the zero line datum exactly when it contains a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of @{term:def:lattice-divisibility/divisibility} one, which is not implied by $0\subseteq D(P)$.
:::

::: {.proof}

Write $d\definedas\divisibility_L(v)$, so that the class generating $C$ is that of $v/d$.
If $d=1$ then $v/d=v\in L$, so its class in $A_L=L^\sharp/L$ is zero and $C=\langle 0\rangle=0$.
Conversely if $C=0$ then $v/d\in L$; since $v=d\cdot(v/d)$ is a multiple of a @{term:def:lattice/lattice} vector and $v$ is @{term:def:saturation/primitive}, $d=\pm1$, and $d>0$ gives $d=1$.

For the last sentence: $0\subseteq D(P)$ holds for every plane because $D(P)$ is a subgroup, whereas $P$ realizes the zero datum exactly when one of its @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines has @{term:def:lattice-divisibility/divisibility} one, and a plane all of whose @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} have @{term:def:lattice-divisibility/divisibility} two realizes no such line.
:::

::: {.lemma #lem:stabilizer-image-intersection title="An intersection of stabilizer images is the image of the intersection only under a lifting hypothesis"}

Let $A,B\leq\Orth(L)$ be subgroups with $\ker\rho_{L,q}\subseteq A$.
Then
$$ \rho_{L,q}(A\intersect B)=\rho_{L,q}(A)\intersect\rho_{L,q}(B). $$
In particular, for a flag $x=(\ell\subset P)$ the flag @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image}
$$ S_{C,J}\definedas\rho_{L,q}\qty(\Stab_{\Orth(L)}(P)\intersect\Stab_{\Orth(L)}(\ell)) $$
satisfies
$$ S_{C,J}\subseteq\rho_{L,q}\qty(\Stab_{\Orth(L)}(P))\intersect\rho_{L,q}\qty(\Stab_{\Orth(L)}(\ell)), $$
and this inclusion is an equality when $\ker\rho_{L,q}$ is contained in one of the two @{term:def:group-orbit/stabilizers}.
:::

::: {.proof}

The inclusion $\subseteq$ is clear.
For the converse let $h=\rho_{L,q}(a)=\rho_{L,q}(b)$ with $a\in A$ and $b\in B$; then $\rho_{L,q}(ab^{-1})=\id$, so $ab^{-1}\in\ker\rho_{L,q}\subseteq A$, hence $b=(ab^{-1})^{-1}a\in A$, and $b\in A\intersect B$ with $\rho_{L,q}(b)=h$.

The last sentence applies this to $A=\Stab_{\Orth(L)}(P)$ and $B=\Stab_{\Orth(L)}(\ell)$, whose intersection is the flag @{term:def:group-orbit/stabilizer}, and symmetrically with $A$ and $B$ exchanged.
:::

::: {.proposition #prop:flag-incidence-bijection title="Flags over a plane orbit, and the bijection over a fixed chain"}

Let $L$ be @{term:def:even-lattice/even} and @{term:def:polarization/nondegenerate}, $\Gamma\leq\Orth(L)$, and $P$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane with $J=D(P)$; let $\Pi_1(P)$ be the set of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines contained in $P$, and for $C\leq J$ let $\Pi_1^C(P)\definedas\theset{\ell\in\Pi_1(P)\st D(\ell)=C}$; dually, for a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell$ with $C=D(\ell)$, let $\Pi_2(\ell)$ be the set of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes containing $\ell$ and, for $J\geq C$, $\Pi_2^J(\ell)\definedas\theset{P\in\Pi_2(\ell)\st D(P)=J}$.

1. **Unrestricted.** The map
$$ \Gamma\backslash\theset{\text{flags }(\ell\subset P')\st P'\in\Gamma P}\ \longrightarrow\ \Stab_\Gamma(P)\backslash\Pi_1(P),\qquad
   \Gamma\cdot(\ell\subset P)\longmapsto\Stab_\Gamma(P)\cdot\ell $$
is a bijection of the $\Gamma$-orbit set of the flags over the plane @{term:def:group-orbit/orbit} with the $\Stab_\Gamma(P)$-orbit set of the lines of $P$.
2. **Over a fixed chain.** Let $(C,J)$ be a chain with $C\subseteq J$, and let $\Gamma_{(C,J)}$ be its @{term:def:group/group} of @lem:chain-stabilizer. Then $\Gamma_{(C,J)}$ acts on $\Phi(C,J)$ and on $\Sigma_2(J)$, and for the @{term:def:group-orbit/orbits} of planes in $\Sigma_2(J)$,
$$ \Gamma_{(C,J)}\backslash\Phi(C,J)\ \cong\ \bigsqcup_{\mathcal R\in\Gamma_{(C,J)}\backslash\Sigma_2(J)}\ \Gamma_{P_{\mathcal R},C}\backslash\Pi_1^{C}(P_{\mathcal R}), $$
where $P_{\mathcal R}\in\mathcal R$ is any representative and
$$ \Gamma_{P,C}\definedas\Stab_\Gamma(P)\intersect\rho_{L,q}^{-1}\qty(\Stab_Q(C)) $$
is exactly the @{term:def:group-orbit/stabilizer} $\Stab_{\Gamma_{(C,J)}}(P)$.
3. @{term:def:dualizable-object/initial-dual}. Interchanging line and plane, $\Gamma_{(C,J)}$ acts on $\Sigma_1(C)$, and
$$ \Gamma_{(C,J)}\backslash\Phi(C,J)\ \cong\ \bigsqcup_{\mathcal S\in\Gamma_{(C,J)}\backslash\Sigma_1(C)}\ \Gamma_{\ell_{\mathcal S},J}\backslash\Pi_2^{J}(\ell_{\mathcal S}),\qquad
   \Gamma_{\ell,J}\definedas\Stab_\Gamma(\ell)\intersect\rho_{L,q}^{-1}\qty(\Stab_Q(J)). $$
If moreover $\ker\rho_{L,q}\subseteq\Gamma$, then $\rho_{L,q}\qty(\Gamma_{P,C})=\rho_{L,q}\qty(\Stab_\Gamma(P))\intersect\Stab_Q(C)$.
:::

::: {.proof}

*Item 1.*
The flags whose plane lies in $\Gamma P$ are $\Gamma\cdot\theset{(\ell\subset P)\st\ell\in\Pi_1(P)}$, and every $\Gamma$-orbit in that set meets the displayed set, since a flag with plane $gP$ is the @{term:def:codomain-of-a-map/image} under $g$ of a flag over $P$.
Two members $(\ell\subset P)$ and $(\ell'\subset P)$ lie in one $\Gamma$-orbit exactly when some $g\in\Gamma$ satisfies $gP=P$ and $g\ell=\ell'$, that is $g\in\Stab_\Gamma(P)$; so the @{term:def:group-orbit/orbits} correspond to the $\Stab_\Gamma(P)$-orbits on $\Pi_1(P)$.

*Item 2.*
By @lem:chain-stabilizer the @{term:def:group/group} $\Gamma_{(C,J)}$ acts on $\Phi(C,J)$ and on $\Sigma_2(J)$, so both @{term:def:group-orbit/orbit} sets are defined, and the planes of $\Phi(C,J)$ lie in $\Sigma_2(J)$.
Fix $\mathcal R\in\Gamma_{(C,J)}\backslash\Sigma_2(J)$ and $P\in\mathcal R$; a flag of $\Phi(C,J)$ whose plane lies in $\mathcal R$ is $g(\ell\subset P)$ for some $g\in\Gamma_{(C,J)}$ and some $\ell\in\Pi_1^C(P)$, and two such flags $(\ell\subset P)$, $(\ell'\subset P)$ lie in one $\Gamma_{(C,J)}$-orbit exactly when some $g\in\Gamma_{(C,J)}$ satisfies $gP=P$ and $g\ell=\ell'$.
The elements of $\Gamma_{(C,J)}$ fixing $P$ are the elements of $\Gamma\cap\rho_{L,q}^{-1}(F_{C,J})$ fixing $P$, and for $g\in\Stab_\Gamma(P)$ one has $\rho_{L,q}(g)(J)=D(gP)=D(P)=J$ by @lem:flag-datum-compatibility, automatically; so that @{term:def:group-orbit/stabilizer} is $\Stab_\Gamma(P)\intersect\rho_{L,q}^{-1}(\Stab_Q(C))=\Gamma_{P,C}$, and its @{term:def:group-orbit/orbits} on $\Pi_1^C(P)$ are the pieces of the @{term:def:injective-map/fibre} over $\mathcal R$.
Distinct $\mathcal R$ give disjoint pieces because the plane of a flag determines its plane @{term:def:group-orbit/orbit}.

*Item 3.*
The same argument with line and plane exchanged, where now for $g\in\Stab_\Gamma(\ell)$ one has $\rho_{L,q}(g)(C)=D(g\ell)=D(\ell)=C$ automatically.

The @{term:def:codomain-of-a-map/image} statement is two applications of @lem:stabilizer-image-intersection: first to the pair $\rho_{L,q}^{-1}\qty(\Stab_Q(C))$, which contains $\ker\rho_{L,q}$, and $\Stab_{\Orth(L)}(P)$, giving
$$ \rho_{L,q}\qty(\rho_{L,q}^{-1}\qty(\Stab_Q(C))\intersect\Stab_{\Orth(L)}(P))=\Stab_Q(C)\intersect\rho_{L,q}\qty(\Stab_{\Orth(L)}(P)); $$
then to the pair $\Gamma$, which contains $\ker\rho_{L,q}$ by hypothesis, and that intersection.
:::

::: {.proposition #prop:line-plane-incidence title="The incidence criterion in data-orbit form"}

Let $\Gamma\leq\Orth(L)$, let $\mathcal P=\Gamma P_0$ be a $\Gamma$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes and $\mathcal L=\Gamma\ell_0$ a $\Gamma$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines; put $J\definedas D(P_0)$, $C\definedas D(\ell_0)$ and $\bar\rho\definedas\rho_{L,q}(\Gamma)$, and let $\bar C\definedas\bar\rho\cdot C$ be the @{term:def:group-orbit/orbit} of $C$ under $\bar\rho$ on the subgroups of $A_L$.
Say that $\mathcal P$ and $\mathcal L$ are incident when a plane of $\mathcal P$ contains a line of $\mathcal L$.

1. (Necessity.) If $\mathcal P$ and $\mathcal L$ are incident, then some $C'\in\bar C$ satisfies $C'\subseteq J$.
2. (Sufficiency.) Suppose that any two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines with the same datum are $\Gamma$-equivalent, in the sense that for subgroups $C'$ and @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines $\ell_1,\ell_2$ with $D(\ell_1)=D(\ell_2)=C'$ there is $g\in\Gamma$ with $g\ell_1=\ell_2$; equivalently, each attained datum @{term:def:injective-map/fibre} $\Sigma_1(C')$ lies in a single $\Gamma$-orbit.
If some @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell\subset P_0$ has $D(\ell)\in\bar C$, then $\mathcal P$ and $\mathcal L$ are incident.
3. (The zero datum.) For $C=0$ the second requirement of item 2 is the existence of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of @{term:def:lattice-divisibility/divisibility} one in $P_0$, by @lem:zero-datum-divisibility; the containment $0\subseteq J$, true for every plane, does not supply it.
:::

::: {.proof}

*Item 1.*
By transitivity of $\Gamma$ on $\mathcal P$, incidence is equivalent to the existence of a line of $\mathcal L$ contained in $P_0$.
Such a line is $h\ell_0$ for some $h\in\Gamma$, and
$$ D(h\ell_0)=\rho_{L,q}(h)(C)\in\bar C $$
by @lem:flag-datum-compatibility, with $D(h\ell_0)\subseteq D(P_0)=J$ by the containment of that lemma.
Take $C'=D(h\ell_0)$.

*Item 2.*
Let $\ell\subset P_0$ satisfy $D(\ell)=C'\in\bar C$; by definition of $\bar C$ there is $h\in\Gamma$ with $C'=\rho_{L,q}(h)(C)$, so $D(h^{-1}\ell)=\rho_{L,q}(h)^{-1}(C')=C$.
The lines $h^{-1}\ell$ and $\ell_0$ have the same datum $C$, so by the hypothesis there is $g\in\Gamma$ with $g(h^{-1}\ell)=\ell_0$, hence $\ell=hg^{-1}\ell_0$ lies in $\mathcal L$ and is contained in $P_0$.

*Item 3.*
That is @lem:zero-datum-divisibility, which identifies the datum $0$ with @{term:def:lattice-divisibility/divisibility} one for a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line.
:::

## The descent inputs at $T_\En$ and at $T_\Co$ {#sec-descent-hypotheses}

::: {.proposition #prop:descent-inputs-enriques-coble title="The stabilizer images and spinor witnesses at $T_\En$ and at $T_\Co$"}

1. Let $L=T_\En$ of @sec-lattices, $\Gamma=\Gamma_{\En,2}=\rho^{-1}(M)$ and $\Gamma^+=\Gamma\intersect\Orth^+(L)$. Then $Q=\Orth(A_L,q_L)$, $\ker\rho\subseteq\Gamma$, and:
   a. for a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell=\ZZ v$, $S=\rho(\Stab_{\Orth(L)}(\ell))=\Stab_Q(D(\ell))$;
   b. for every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $P$, $S=\rho(\Stab_{\Orth(L)}(P))=F=\Stab_Q(D(P))$, so the planes over each $M$-orbit of discriminant @{term:def:codomain-of-a-map/images} form one $\Gamma$-orbit;
   c. $\Gamma$ and $\Gamma^+$ have the same @{term:def:group-orbit/orbits} on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}, on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes and on flags;
   d. the divisibility-one line @{term:def:group-orbit/orbit} is incident exactly to the four plane @{term:def:group-orbit/orbits} with labels $\theset{1,t}$ for $t=2,3,4,5$ (the four planes of [@Ste91, §4.3.16]), although $0\subseteq D(P)$ for all nine plane @{term:def:group-orbit/orbits}.
2. Let $L=T_\Co=B(2)$ with $B=U_1\perp U_2\perp\generators{-1}^{7}$, $\Gamma=\ker\rho$ and $\Gamma^+=\widetilde\Orth^+(T_\Co)=\ker\rho\intersect\Orth^+(B)$. Then $Q=\Orth(q)$, and:
   a. $\rho(\Gamma^+)=\rho(\widetilde\Orth^+(T_\Co))=1$. Thus, when @lem:chain-stabilizer is applied to $\Gamma^+$, its chain @{term:def:group/group} is $(\Gamma^+)_{(C,J)}=\Gamma^+$ for every chain $(C,J)$; when it is applied to $\Gamma=\ker\rho$, the chain @{term:def:group/group} is instead $\Gamma_{(C,J)}=\Gamma$;
   b. for the standard plane $P=\generators{e_1,e_2}$ with $J=D(P)$, $[F:S]=8$, so the planes over $J$ form eight $\ker\rho$-orbits;
   c. $\ker\rho$ and $\widetilde\Orth^+(T_\Co)$ have the same @{term:def:group-orbit/orbits} on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}, on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes and on flags;
   d. for each $\widetilde\Orth^+(T_\Co)$-orbit of planes over $J$ and each nonzero $c\in J$, there is exactly one $\widetilde\Orth^+(T_\Co)$-orbit of flags $(\ell\subset P')$ with $P'$ in that @{term:def:group-orbit/orbit} and $D(\ell)=\generators{c}$.
:::

::: {.proof}

Part 1. The @{term:def:group/group} $Q$ is $\Orth(A_L,q_L)$ by @thm:two-elementary-surjectivity, and $\ker\rho\subseteq\Gamma$ is @prop:sterk-group-identification(2).
Item a is @lem:line-stabilizer-image; since $A_L$ has @{term:def:exponent-of-abelian-group/exponent} two, the @{term:def:group-orbit/stabilizer} of a class $c$ is the @{term:def:group-orbit/stabilizer} of the subgroup $\generators{c}$.
Item b is @thm:enriques-integral-plane-stabilizers, and the @{term:def:group-orbit/orbit} statement is then @thm:descent-double-coset with $(H\cap F)\backslash F/S=(H\cap F)\backslash F/F$, one double coset.
Item c is @thm:enriques-spinor-orbit-agreement, whose last sentence is the vector case: $-\id_N\in\ker\rho$, $A_L$ having [exponent]{.other-sense} two, and $\spinornorm_\bR(-\id_N)=[(-1)^2]=1$ at @{term:def:maximal-positive-definite-subspace/positive-index} two (@lem:minus-identity-spinor-norm), so $-\id_N\in\Gamma\cap\Gamma^+$ and the two generators of a line lie in one @{term:def:group-orbit/orbit} of both @{term:def:group/groups}.
For item d, @thm:sterk-line-fibres identifies the unique divisibility-one line @{term:def:group-orbit/orbit} with the zero @{term:def:lattice-discriminant-class/discriminant-class}. Incidence with a plane @{term:def:group-orbit/orbit} is equivalent to that plane containing a @{term:def:saturation/primitive} divisibility-one vector. By @prop:ten-plane-classes(1)--(3), this holds exactly when $D(P)$ has order two: such a plane is equivalent under the full integral @{term:def:group/group} to $\varPi_1=\generators{e,e'}$, which contains $e$ of @{term:def:lattice-divisibility/divisibility} one, whereas all @{term:def:saturation/primitive-vectors} of a plane of the other type have @{term:def:lattice-divisibility/divisibility} two. By @thm:enriques-integral-plane-stabilizers and @thm:enriques-degree-two-arithmetic(1)--(3), the planes with order-two datum correspond to the four $M$-orbits of nonzero @{term:def:descent-class/isotropic-classes}, of types $2,3,4,5$. Their incidence labels are therefore exactly $\theset{1,t}$ for those four $t$. The other five plane @{term:def:group-orbit/orbits} have order-four datum and cannot be incident to the zero-class line, notwithstanding the inclusion $0\subseteq D(P)$. This proves the incidence without using the modular-curve @{term:def:group-orbit/stabilizer} computations of item 4 of @thm:enriques-degree-two-arithmetic.

Part 2. The @{term:def:group/group} $Q$ is $\Orth(q)$ by @thm:two-elementary-surjectivity.
Item a holds because $\Gamma^+=\widetilde\Orth^+(T_\Co)\subseteq\ker\rho$, so $\rho(\Gamma^+)=1\leq F_{C,J}$. Hence $(\Gamma^+)_{(C,J)}=\Gamma^+\cap\rho^{-1}(F_{C,J})=\Gamma^+$; the same computation with $\Gamma=\ker\rho$ gives $\Gamma_{(C,J)}=\Gamma$.
Item b is item 4 of @thm:coble-plane-stabilizer-image, and the count is its item 5 with $H=1$: the double cosets $1\backslash F/S$ number $[F:S]=8$.
Item c has a direct proof that does not use the classification of finite data. On the standard plane $P_0=\generators{e_1,e_2}$, put $\tau=-\id_{U_1}\oplus\id_{U_2\perp\generators{-1}^{7}}$. It fixes $e_2$, @{term:def:group-orbit/preserves} $\ZZ e_2$ and $P_0$, and hence stabilizes the flag $\ZZ e_2\subset P_0$. It is the identity modulo $2B$, so lies in $K=\ker\rho$ (the @{term:def:dualizable-object/dual} of $B(2)$ is $\frac12 B$). Its normalized real spinor @{term:def:spinor-norm/norm} is $-1$: $U_1$ has @{term:def:maximal-positive-definite-subspace/positive-index} one and @lem:minus-identity-spinor-norm and @lem:split-isometry-spinor-norm apply. The full integral @{term:def:group/group} $\Orth(B)$ is transitive on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} by @lem:I29-plus-line-transitivity, and on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes by @thm:plane-transitivity-tco. It is also transitive on flags: after carrying a plane to $P_0$, its @{term:def:saturation/primitive} lines are carried to $\ZZ e_2$ by the integral Levi matrices $A\oplus(A^{-1})^T\oplus\id_D$, $A\in GL_2(\ZZ)$, of @thm:coble-plane-stabilizer-image(1). Such an $A$ exists by completing a @{term:def:saturation/primitive} generator to a unimodular @{term:def:based-module}. Conjugating $\tau$ by these integral isometries supplies a spinor-negative element of $K$ in the @{term:def:group-orbit/stabilizer} of every vector, line, plane and flag, since $K$ is normal and the spinor @{term:def:spinor-norm/norm} is a character. Now @prop:descent-spinor-fibre, at the @{term:def:group/group} $K$ itself, gives
$$
[\chi(K):\chi(\Stab_K(x))]=[\{\pm1\}:\{\pm1\}]=1
$$
for each of those objects. This proves the assertion for every individual $K$-orbit, independently of the description of its finite datum.

To compare with @thm:cusp-lifting, the finite invariants of the $K$-orbits are $[v/2]$ for vectors or lines, $(J(P),s(P))$ for planes, and $(J(P),s(P),[v_\ell/2])$ for flags. In particular the raw subgroup $D(P)=J(P)$ is not that [complete]{.other-sense} invariant, and neither is the raw chain $D(\ell\subset P)=(D(\ell),J(P))$. The eight-plane distinction in item b is not erased on imposing the spinor condition. Indeed, @lem:plane-stars identifies the eight $K$-orbits over $J$ with the eight @{term:def:plane-star/stars}: the @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image} of $P_0$ in $F$ is precisely the @{term:def:group-orbit/stabilizer} of its @{term:def:plane-star}, and equivariance transports this fact to every plane. The fixed-raw-datum @{term:def:injective-map/fibre} is the union of those eight distinct @{term:def:group-orbit/orbits} for each of $K$ and $\Gamma^+$, not a single @{term:def:group-orbit/orbit}.
Item d follows directly on the plane $P_0$. A @{term:def:saturation/primitive} line of $P_0$ is [represented]{.other-sense} by a @{term:def:saturation/primitive} column $v\in\ZZ^2$, and its @{term:def:lattice-discriminant-class/discriminant-class} is $v\bmod 2$, because $B$ is unimodular. For two @{term:def:saturation/primitive} columns $v,w$ in the same nonzero parity class, choose second columns $v',w'$ with $\det(v,v')=\det(w,w')=1$. Their reductions satisfy $\det(\bar v,\bar w'-\bar v')=0$ over $\bF_2$, so $\bar w'-\bar v'$ is a multiple of $\bar v=\bar w$. Subtracting the corresponding multiple of $w$ from $w'$ makes the two determinant-one matrices equal modulo $2$. Their quotient is a matrix $A\in SL_2(\ZZ)$ with $Av=w$ and $A\equiv I_2\pmod2$. Its integral Levi extension on $B$ is trivial modulo $2B$ and spinor-positive, the real extension lying in the @{term:def:codomain-of-a-map/image} of the connected @{term:def:group/group} $SL_2(\RR)$. Thus $\Stab_{\Gamma^+}(P_0)$ acts transitively on the @{term:def:saturation/primitive} lines in each of the three nonzero parity classes. Conjugation by an integral isometry carrying $P_0$ to another plane gives the same assertion there, since $\Gamma^+$ is normal. The unrestricted flag assembly in @prop:flag-incidence-bijection then gives exactly one flag @{term:def:group-orbit/orbit} for each plane @{term:def:group-orbit/orbit} and each of its three nonzero line classes. Over a fixed raw chain $(\generators c,J)$ with $c\ne0$ in $J$ there are therefore eight flag @{term:def:group-orbit/orbits}, one for each @{term:def:plane-star} of $J$; over $J$ there are twenty-four. This proves item d without assuming that the raw chain determines a flag @{term:def:group-orbit/orbit}.
:::

## The stabilizer's discriminant image is a congruence quotient {#sec-descent-congruence}

::: {.corollary #cor:coble-heegner-integral-plane-descent title="Integral plane and flag orbits for the Coble Heegner subgroup"}
Let $T_\Co=B(2)$ and let $G_\Co\leq\Orth(q_{T_\Co})$ be the finite @{term:def:codomain-of-a-map/image} of @thm:coble-heegner-finite-orbits. Put $\Gamma=\rho_{T_\Co}^{-1}(G_\Co)$. Then $\Gamma$ has seven @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes and thirteen @{term:def:group-orbit/orbits} of incident @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line-plane flags. The same numbers hold for $\Gamma\intersect\Orth^+(T_\Co)$.
:::

::: {.proof}
The @{term:def:kernel-cokernel} inclusion $\ker\rho_{T_\Co}\subseteq\Gamma$ is immediate from the definition of $\Gamma$, and with $\widetilde\Orth^+(T_\Co)\subseteq\ker\rho_{T_\Co}$ it gives the hypothesis $\widetilde\Orth^+(T_\Co)\subseteq\Gamma\subseteq\Orth(T_\Co)$ of @thm:cusp-lifting and of @thm:coble-integral-lifting-fibre; the discriminant @{term:def:codomain-of-a-map/image} is $\rho_{T_\Co}(\Gamma)=G_\Co$. By @thm:cusp-lifting(2), the integral plane @{term:def:group-orbit/orbits} are the $G_\Co$-orbits of pairs $(J,s)$ consisting of an order-$4$ @{term:def:discriminant/isotropic-subgroup} and one of its eight @{term:def:plane-star/stars}; by @thm:cusp-lifting(3), the flag @{term:def:group-orbit/orbits} are the $G_\Co$-orbits of triples $(J,s,c)$ with $0\neq c\in J$. The [exact]{.other-sense} finite enumeration in `computations/reports/coble_gco_plane-orbits.py` and `computations/reports/coble_gco_plane-orbits-run.txt`, cited in the proof of @thm:cusp-lifting, gives respectively seven and thirteen @{term:def:group-orbit/orbits}. The spinor-negative @{term:def:group-orbit/stabilizers} constructed in @thm:cusp-lifting(4) show that neither @{term:def:group-orbit/orbit} set [splits]{.other-sense} upon intersection with $\Orth^+(T_\Co)$. This is @thm:coble-integral-lifting-fibre(1) at $\Gamma=\rho^{-1}(G_\Co)$, and its item 2 is the step that lets the count be read off the finite $G_\Co$-orbits: the integral @{term:def:group-orbit/stabilizer} of a plane or of a flag realizes the whole finite @{term:def:group-orbit/stabilizer} of its datum, so the double quotient of the @{term:def:injective-map/fibre} is one point per datum.
:::

The five $G_\Co$-orbits of undecorated finite @{term:def:isotropic-subspace/isotropic} planes in @tbl-finite-plane-orbits lift to seven integral plane @{term:def:group-orbit/orbits}: each plane has eight @{term:def:plane-star} choices, with the @{term:def:group-orbit/stabilizer} action of @lem:plane-stars. The @{term:def:hsd-arithmetic-subgroup/arithmetic} preimage $\rho^{-1}(G_\Co)$ is $R_{\gent}$ by @prop:coble-cong-point-stabilizer. The universal @{term:def:transport-and-monodromy/monodromy-groups} of the unpolarized and classical degree-two cover stacks are, respectively,
$$\Gamma_\Co=\Orth^+(T_\Co),\qquad
\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$$
(@thm:gamma-co-is-the-stack-monodromy; @def:gamma-co-groups(1), (5)). The @{term:conv:stable-subgroup/stable} positive @{term:def:group/group} is the monodromy of the invariant-marked cover problem (@cor:coble-invariant-marking-monodromy); the labelled presentation's @{term:def:group/group} satisfies @thm:gamma-co-is-stable(1).

The [exact]{.other-sense} finite action also determines which of the five plane types [split]{.other-sense} into distinct integral plane @{term:def:group-orbit/orbits}. Forgetting the @{term:def:plane-star} gives the following @{term:def:injective-map/fibres}:

| Undecorated plane type | Finite @{term:def:group-orbit/orbit} size | Decorated-plane @{term:def:group-orbit/orbit} sizes | Number of integral plane @{term:def:group-orbit/orbits} |
| --- | ---: | --- | ---: |
| $ABC$ | $270$ | $2160$ | $1$ |
| $AAA$ | $1575$ | $3150,9450$ | $2$ |
| $ADD$ | $3780$ | $7560,22680$ | $2$ |
| $CCD$ | $8640$ | $69120$ | $1$ |
| $ACC$ | $9450$ | $75600$ | $1$ |

The action on the eight @{term:def:plane-star/stars} is transitive for $ABC$, $CCD$ and $ACC$, and has two @{term:def:group-orbit/orbits} for each of $AAA$ and $ADD$. The decorated-orbit sizes in each row sum to eight times the undecorated-orbit size. Thus the seven integral plane @{term:def:group-orbit/orbits} are distributed $1+2+2+1+1$ over these five types (`computations/reports/coble_gco_plane-orbits.py` and its run transcript).

The projection from integral flag @{term:def:group-orbit/orbits} to integral plane @{term:def:group-orbit/orbits} has the following @{term:def:injective-map/fibres}, computed by forgetting $c$ in the finite triples $(J,s,c)$. The entries in the last column are the sizes of the finite $G_\Co$-orbits of triples above the corresponding @{term:def:group-orbit/orbit} of pairs, not counts of integral flags.

| Size of the finite @{term:def:group-orbit/orbit} of $(J,s)$ | Number of flag @{term:def:group-orbit/orbits} above it | Sizes of the finite @{term:def:group-orbit/orbits} of $(J,s,c)$ |
| ---: | ---: | --- |
| $2160$ | $3$ | $2160,2160,2160$ |
| $3150$ | $1$ | $9450$ |
| $7560$ | $2$ | $7560,15120$ |
| $9450$ | $1$ | $28350$ |
| $22680$ | $2$ | $22680,45360$ |
| $69120$ | $2$ | $69120,138240$ |
| $75600$ | $2$ | $75600,151200$ |

Each $J$ has three nonzero elements, so the triple-orbit sizes in each row sum to three times the pair-orbit size. The number of flag @{term:def:group-orbit/orbits} is $3+1+2+1+2+2+2=13$ (`computations/reports/coble_gco_plane-orbits-run.txt`).

The same computation also projects each triple @{term:def:group-orbit/orbit} to the pair consisting of its decorated-plane @{term:def:group-orbit/orbit} and its nonzero-vector @{term:def:group-orbit/orbit}. Label the four nonzero-vector @{term:def:group-orbit/orbits} by their cardinalities $2,120,135,270$ from @tbl-finite-vector-orbits. The seven plane @{term:def:group-orbit/orbits}, ordered by their cardinalities in the first column above, are incident to the following vector-orbit types:

| Plane-orbit size | Incident vector-orbit sizes |
| ---: | --- |
| $2160$ | $2,135,270$ |
| $3150$ | $135$ |
| $7560$ | $120,135$ |
| $9450$ | $135$ |
| $22680$ | $120,135$ |
| $69120$ | $120,270$ |
| $75600$ | $135,270$ |

Each of the thirteen endpoint pairs is the @{term:def:codomain-of-a-map/image} of exactly one triple @{term:def:group-orbit/orbit}. Hence the forgetful map from integral flag @{term:def:group-orbit/orbits} to pairs of incident integral cusp @{term:def:group-orbit/orbits} is bijective for $R_{\gent}$. For a general @{term:def:arithmetic-group}, @prop:coble-flag-orbits-and-edges(3) gives only an inequality.

In the integral incidence graph of [sage-extensions run 43556671111](https://github.com/dzackgarza/sage-extensions/actions/runs/43556671111), the line indices $L0,L1,L2,L3$ correspond to vector-orbit sizes $2,120,135,270$, and the plane indices $P0,\ldots,P6$ correspond to decorated-plane-orbit sizes $2160,69120,75600,22680,9450,7560,3150$. This correspondence identifies all thirteen @{term:def:signature-two-tits-building/edges} with the finite endpoint pairs above. There are four abstract graph @{term:def:isomorphism-of-objects/isomorphisms}: the two one-edge plane vertices can be interchanged, as can the two vertices with the same pair of incident line types. Exactly one agrees with the quotient-star labels below (`computations/reports/coble_gco_public_incidence_compare.py` and its run transcript).

For each integral plane representative, reduce its two @{term:def:saturation/primitive} generators modulo $2$ and classify the three nonzero elements of their span by the $A,B,C,D$ vector types. In the @{term:def:based-module} $T_\Co=\langle2\rangle\perp U(2)\perp E_8(2)$, the $E_8$ contribution is computed with the negative @{term:def:cartan-matrix}. The resulting plane types are $ABC,CCD,ACC,ADD,AAA,ADD,AAA$; these agree under all four graph @{term:def:isomorphism-of-objects/isomorphisms}. The four integral line representatives have types $B,D,A,C$, respectively (`computations/reports/coble_gco_public_incidence_compare.py`).

The @{term:def:plane-star} of an integral plane. For each of the seven integral plane representatives $P$, form the @{term:def:saturation/saturated} @{term:def:lattice/lattice} $P^{\perp B}$ for $B=T_\Co(1/2)$ and its quotient $D_P=P^{\perp B}/P$. This quotient is @{term:def:definiteness/negative-definite} of @{term:def:rank-of-free-module/rank} seven and determinant $-1$. Choose lifts in $P^{\perp B}$ of an @{term:def:orthogonal-complement/orthogonal} norm-$-1$ @{term:def:based-module} $d_1,\ldots,d_7$ of $D_P$. Reducing the seven sums $\sum_{j\ne i}d_j$ modulo $2B$ and then modulo $J(P)=P/2P$ gives seven classes in
$$
V_P=(J(P)^\perp\cap A^0)/J(P),\qquad A^0=[h/2]^\perp\subset A_{T_\Co}.
$$
Changing a lift changes its reduction by an element of $J(P)$. Any other @{term:def:orthogonal-complement/orthogonal} norm-$-1$ @{term:def:based-module} differs by a signed permutation, since the only norm-$-1$ vectors of $D_P$ are the fourteen $\pm d_i$. Thus the seven quotient classes are independent of these choices. The sums have @{term:not:lattice-basic-invariants} $-6$ and pairwise pairing $-5$ in $B$, so their @{term:def:codomain-of-a-map/images} in $V_P$ are [nonsingular]{.other-sense} and pairwise nonorthogonal. These seven classes form the @{term:def:plane-star} $s(P)$ of @lem:plane-stars. Under the quotient map $J(P)^\perp\cap A^0\to V_P$, its @{term:def:codomain-of-a-map/inverse-image} consists of twenty-eight classes: the four translates by $J(P)$ of each chosen representative. The $G_\Co$-orbits of the pairs $(J(P),s(P))$, computed using these @{term:def:codomain-of-a-map/inverse-images}, give the following table (`computations/reports/coble_gco_plane-orbits-public-run.txt`).

| Public integral plane | Directly computed finite type | @{term:def:group-orbit/initial-orbit} size of its $(J(P),s(P))$ |
| --- | --- | ---: |
| $P0$ | $ABC$ | $2160$ |
| $P1$ | $CCD$ | $69120$ |
| $P2$ | $ACC$ | $75600$ |
| $P3$ | $ADD$ | $22680$ |
| $P4$ | $AAA$ | $9450$ |
| $P5$ | $ADD$ | $7560$ |
| $P6$ | $AAA$ | $3150$ |

Changing the @{term:def:saturation/primitive} @{term:def:based-module} of $P$ by a swap, shear or sign leaves $(J(P),s(P))$ unchanged. The integral norm-one @{term:def:reflection-in-a-vector/reflection} in $B=\langle1\rangle\perp U\perp E_8(-1)$ fixes this datum because it is trivial modulo $2B$. For the hyperbolic-basis swap and the eight simple-root @{term:def:reflection-in-a-vector/reflections} of $E_8(-1)$, the quotient-star construction satisfies
$$s(gP)=\rho(g)s(P).$$
These nine integral isometries induce the generators of $G_\Co$ in @thm:coble-heegner-finite-orbits(1), (2). Their reductions are computed on the $1024$ vectors of the ten-dimensional $\mathbb F_2$ model, distinct from the full $2^{11}$-element @{term:def:metric-dual/discriminant-group}. The seven @{term:def:group-orbit/orbit} sizes are pairwise distinct and exhaust the finite decorated-plane @{term:def:group-orbit/orbits}, so they distinguish the two integral @{term:def:group-orbit/orbits} over each of $AAA$ and $ADD$ (`computations/reports/coble_gco_plane-orbits-public-run.txt`).

Integral flag @{term:def:injective-map/fibres}. For each of the thirteen integral witnesses $(\ell\subset P)$, form $s(P)$ from the @{term:def:saturation/saturated} quotient and reduce a @{term:def:saturation/primitive} generator of $\ell$ to $0\ne c\in J(P)$. The triple $(J(P),s(P),c)$ has the indicated plane and line endpoints and the following finite-orbit size (`computations/reports/coble_gco_plane-orbits-public-run.txt`).

| Public plane vertex | Public line vertices | Sizes of the corresponding finite triple @{term:def:group-orbit/orbits}, in the displayed line order |
| --- | --- | --- |
| $P0$ | $L0,L3,L2$ | $2160,2160,2160$ |
| $P1$ | $L3,L1$ | $138240,69120$ |
| $P2$ | $L3,L2$ | $151200,75600$ |
| $P3$ | $L1,L2$ | $45360,22680$ |
| $P4$ | $L2$ | $28350$ |
| $P5$ | $L1,L2$ | $15120,7560$ |
| $P6$ | $L2$ | $9450$ |

The thirteen integral witness triples belong to distinct finite flag @{term:def:group-orbit/orbits} and exhaust them. Their plane and line labels agree with the corresponding endpoint representatives (`computations/reports/coble_gco_plane-orbits-public-run.txt`).

The integral representatives satisfy the following primitivity and incidence criteria. A line vector has square zero and coordinate gcd one. A plane has zero Gram matrix, and the gcd of the $2\times2$ minors of its two-by-eleven coordinate matrix is one; by Smith normal form this is equivalent to primitivity. For each flag, the $3\times3$ minors of the augmented three-by-eleven matrix vanish, so its line lies in the rational span of the plane. Since the plane is @{term:def:saturation/primitive}, its integral line generator lies in the plane itself. The same calculations apply to the separate representatives of all thirteen incidences (`computations/reports/coble_gco_public_incidence_compare.py`).

::: {.definition #def:stabilizer-congruence-data title="The congruence data of a lattice stabilizer" defines="$e_1$; e-2|$e_2$; pi-m|$\pi_m$; bar-l-m|$\bar L_m$; bar-k-m|$\bar K_m$; bar-h-m|$\bar H_m$"}

Let $V$ be a finite-dimensional vector space over $\bQ$ with a @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} bilinear form $\beta$.
Let $L\subseteq V$ be an integral @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice}, so $L\subseteq L^\sharp$, and let $M\subseteq V$ be a @{term:def:module-subcategories} full $\bZ$-submodule with $L\subseteq M$.
The form need not be integral on $M$, and $M$ need not be contained in $L^\sharp$; @ex:non-integral-invariant-module gives an example in which both fail.
Let $G\leq\Orth(V)$ be a subgroup preserving $M$, so $gM=M$ for every $g\in G$.
Since $M$ and $L^\sharp$ are @{term:def:module-subcategories} full $\bZ$-submodules of $V$, their intersection is full and of finite @{term:def:index} in each, so the two quotients
$$ M/L,\qquad L^\sharp/(L^\sharp\intersect M) $$
are finite abelian @{term:def:group/groups}; put
$$ e_1\definedas\exp(M/L),\qquad e_2\definedas\exp\qty(L^\sharp/(L^\sharp\intersect M)). $$
Then @{term:def:stabilizer-congruence-data} is the least positive integer with $e_1M\subseteq L$, and $e_2$ the least positive integer with $e_2L^\sharp\subseteq L^\sharp\intersect M$, equivalently with $e_2L^\sharp\subseteq M$.
Write $\pi_m\colon G\to\Aut_{\bZ}(M/mM)$ for the reduction modulo $mM$, and for $m$ with $mM\subseteq L$ write $\bar L_m\definedas L/mM$ for the @{term:def:codomain-of-a-map/image} of $L$ in $M/mM$ and put
$$ \bar K_m\definedas\ker\pi_m,\qquad \bar H_m\definedas\Stab_{\pi_m(G)}(\bar L_m). $$
The $\bZ$-module $L^\sharp/L=A_L$ has the @{term:def:discriminant/bilinear-discriminant-form} of @def:discriminant, and $\rho_L$ denotes the @{term:def:discriminant-rep/bilinear-discriminant-representation} of @def:discriminant-rep; if $L$ is @{term:def:even-lattice/even}, $A_L$ also has the quadratic refinement $q_L$ and $\rho_L=j_q\circ\rho_{L,q}$ is the composite of the quadratic @{term:def:discriminant-rep/representation} with the forgetful monomorphism.
:::

::: {.example #ex:non-integral-invariant-module title="The invariant module need not be integral, nor contained in the dual of $L$"}

Let $L=U=\bZ e\oplus\bZ f$ with $\beta(e,f)=1$, so that $L$ is unimodular and $L^\sharp=L$, and let $g$ be the rational map $g(e)=f/2$, $g(f)=2e$.
It is an isometry: $(f/2,f/2)=(2e,2e)=0$ and $(f/2,2e)=1=\beta(e,f)$, and $g^2=\id$.
Then
$$ M\definedas L+gL=\bZ e\oplus\bZ\qty(f/2) $$
is a @{term:def:module-subcategories} full $\bZ$-submodule containing $L$ with $gM=M$, and $M/L\cong\bZ/2$, so the triple $(G,M,L)$ with $G=\generators{g}$ satisfies the hypotheses of @def:stabilizer-congruence-data.
But $\beta(e,f/2)=1/2$, so $M$ is not integral, and $f/2\notin L=L^\sharp$, so $M$ is not contained in $L^\sharp$; a quotient of $L^\sharp$ by $M$ is therefore not defined, which is exactly the case that the @{term:def:exponent-of-abelian-group/exponent} $\exp(L^\sharp/(L^\sharp\intersect M))$ of @def:stabilizer-congruence-data covers.
The @{term:def:exponent-of-abelian-group/exponents} of the definition are $e_1=\exp(M/L)=2$ and $e_2=\exp\qty(L^\sharp/(L^\sharp\intersect M))=1$, the latter because $L^\sharp\intersect M=L\cap M=L$; the modulus condition $mM\subseteq e_2L=L$ holds for $m=2$.
:::

::: {.lemma #lem:orbit-permutation-not-module-action title="The action on the orbit of submodules is not the module action"}

Let $m\geq1$ with $mM\subseteq L$, let $\Sigma_m\definedas\pi_m(G)\bar L_m$ be the @{term:def:group-orbit/orbit} of $\bar L_m$ in $M/mM$ under the finite @{term:def:codomain-of-a-map/image} $\pi_m(G)$, and let
$$ \sigma_m\colon G\too\Sym(\Sigma_m) $$
be the action on that @{term:def:group-orbit/orbit}, with @{term:def:kernel-cokernel} $\kappa_m\definedas\ker\sigma_m$.
Then:

1. $\bar K_m\subseteq\kappa_m$;
2. if $L=M$, then $\bar L_m=M/mM$ is the whole module, $\Sigma_m$ is a single point, and $\kappa_m=G$ for every $m$, whereas $\bar K_m=\ker\pi_m$ is a proper subgroup of $G$ as soon as $\pi_m$ is nontrivial;
3. $\sigma_m$ neither proves $\bar K_m\subseteq\ker\rho_L$ nor defines a map to $\Orth(A_L)$.
:::

::: {.proof}

An element of $\bar K_m$ acts trivially on $M/mM$, hence fixes every element of $\Sigma_m$, which is item 1.

For item 2, if $L=M$ then $\bar L_m=L/mM=M/mM$ is the whole of $M/mM$, whose @{term:def:group-orbit/orbit} is itself; so $\Sigma_m$ is a single point, $\sigma_m$ is trivial, $\kappa_m=G$, and $\bar K_m$ is the congruence subgroup modulo $mM$, a proper subgroup of $G$ when $\pi_m$ is nontrivial.

Item 3 is then immediate in general and follows from an explicit element for the @{term:def:lattice/lattice} $T_\En = U\oplus E_{10}(2)$ of @sec-lattices: let $N=T_\En$, $L=M=N$ and $m=2$, so that $\kappa_2=\Orth(N)$ by item 2; the isometry interchanging $e'\leftrightarrow f'$ in the summand $U(2)$ and fixing $U\oplus E_8(2)$ is integral and carries the class of $e'/2$ to the class of $f'/2$, so it acts nontrivially on $A_N$ while lying in $\kappa_2$.
Hence an element of $\kappa_m$ need not act trivially on $A_L$, and passing to the permutation @{term:def:codomain-of-a-map/image} loses the module action that $\Phi_m$ is defined on.
:::

::: {.lemma #lem:congruence-stabilizer-preimage title="The integral stabilizer is an exact residue preimage"}

Let $m\geq1$ satisfy $mM\subseteq L$.
Then $\bar L_m$ is a submodule of $M/mM$, the finite @{term:def:group/group} $\pi_m(G)$ acts on $M/mM$, and
$$ \Stab_G(L)=G\intersect\pi_m^{-1}\qty{\bar H_m}. $$
:::

::: {.proof}

Since $mM\subseteq L\subseteq M$, the submodule $\bar L_m$ is defined.
If $gL=L$, then $\pi_m(g)\bar L_m=\overline{gL}=\bar L_m$, so $\Stab_G(L)\subseteq G\intersect\pi_m^{-1}(\bar H_m)$.

Conversely let $g\in G$ with $\pi_m(g)\bar L_m=\bar L_m$, that is $gL+mM=L$.
Since $mM\subseteq L$ one has $L+mM=L$, so the equality reads $gL\subseteq L$; and $gL\subseteq M$ because $gM=M$ and $L\subseteq M$.
A $\bQ$-linear automorphism of $V$ carries @{term:def:lattice/lattices} to @{term:def:lattice/lattices} of @{term:def:covolume} scaled by $\abs{\det g}$, and $\det g=\pm1$ for an isometry of a @{term:def:polarization/nondegenerate} form, so $[L:gL]=\abs{\det g}=1$ and $gL=L$.
:::

::: {.lemma #lem:congruence-kernel-discriminant title="The congruence kernel acts trivially on the dual lattice modulo the lattice"}

Let $m\geq1$ satisfy $mM\subseteq L$, and let $f\geq1$ satisfy $fL^\sharp\subseteq M$ and $\frac{m}{f}M\subseteq L$.
Then $\bar K_m\subseteq\ker\rho_L$.
:::

::: {.proof}

Let $g\in\bar K_m$ and let $\theta\definedas\frac{1}{m}\qty(g-\id)$ be the induced $\bQ$-linear endomorphism of $V$.
The congruence $g\equiv\id\pmod{mM}$ says $(g-\id)(M)\subseteq mM$, hence $\theta(M)\subseteq M$.

Let $y\in L^\sharp$.
Then $fy\in M$, so $\theta(fy)\in M$ and, by $\bQ$-linearity of $\theta$,
$$ \theta(y)=\frac{1}{f}\theta(fy)\in\frac{1}{f}M, $$
hence
$$ (g-\id)(y)=m\theta(y)\in\frac{m}{f}M\subseteq L. $$
So $g$ acts trivially on the classes of $L^\sharp$ modulo $L$.
It remains to see that $g$ acts on $A_L$ at all: by @lem:congruence-stabilizer-preimage (applied to $mM\subseteq L$) one has $gL=L$, and an isometry carrying $L$ to itself carries $L^\sharp=\theset{y\in V\st\beta(y,L)\subseteq\bZ}$ to itself; so $\rho_L(g)$ is defined and, by the display, equals the identity.
:::

::: {.corollary #cor:stabilizer-modulus title="A sufficient modulus, and the least one this argument gives"}

Let $m\geq1$ satisfy $mM\subseteq e_2L$.
Then $\bar K_m\subseteq\Stab_G(L)\intersect\ker\rho_L$.
The integers with $mM\subseteq e_2L$ are exactly the multiples of $\exp(M/e_2L)$, and $e_1e_2$ is one of them.
In particular, if $L=M$, then $e_1=1$ and the modulus $e_2=\exp(A_M)$ satisfies $e_2M\subseteq e_2L$; reduction modulo $\exp(A_M)\cdot M$ therefore determines the action of $\Orth(M)$ on the discriminant module $A_M$.
:::

::: {.proof}

By hypothesis $mM\subseteq e_2L\subseteq L$, so the first hypothesis of @lem:congruence-kernel-discriminant holds; the second is its hypothesis $e_2L^\sharp\subseteq M$, and the third is $\frac{m}{e_2}M\subseteq L$, which is $mM\subseteq e_2L$.
The set $\theset{m\geq1\st mM\subseteq N}$ for a @{term:def:lattice/lattice} $N$ with $N\subseteq M$ is the set of multiples of $\exp(M/N)$; take $N=e_2L$.
Finally $e_1e_2M=e_2\qty(e_1M)\subseteq e_2L$ because $e_1M\subseteq L$, and for $L=M$ one has $e_1=1$.
:::

::: {.theorem #thm:stabilizer-discriminant-image title="The discriminant image of an integral stabilizer, computed from one finite quotient"}

Let $m\geq1$ satisfy $mM\subseteq e_2L$, so that @cor:stabilizer-modulus gives $\bar K_m\subseteq\Stab_G(L)\intersect\ker\rho_L$.
Let $\bar H_m=\Stab_{\pi_m(G)}(\bar L_m)$ be the orbit-point @{term:def:group-orbit/stabilizer} of $\bar L_m$ inside the finite @{term:def:codomain-of-a-map/image} $\pi_m(G)\leq\Aut_{\bZ}(M/mM)$ of the module action: the @{term:def:group-orbit/stabilizer} is taken in that @{term:def:codomain-of-a-map/image}, not in $\Aut_{\bZ}(M/mM)$ and not in the permutation @{term:def:codomain-of-a-map/image} of $\pi_m(G)$ on the @{term:def:group-orbit/orbit} of $\bar L_m$.
Then:

1. $\Stab_G(L)=G\intersect\pi_m^{-1}(\bar H_m)$, so the integral @{term:def:group-orbit/stabilizer} is the [exact]{.other-sense} preimage of the finite orbit-point @{term:def:group-orbit/stabilizer};
2. the assignment
$$ \Phi_m\colon\bar H_m\too\Orth(A_L),\qquad \pi_m(g)\longmapsto\rho_L(g) $$
is a well-defined @{term:def:group/group} homomorphism, with @{term:def:kernel-cokernel} $\pi_m(\Stab_G(L)\intersect\ker\rho_L)$;
3. $\Phi_m(\bar H_m)=\rho_L(\Stab_G(L))$; and if $\bar h_1,\dots,\bar h_r$ generate $\bar H_m$ and $g_i\in G$ is any lift of $\bar h_i$, then
$$ \rho_L(\Stab_G(L))=\generators{\rho_L(g_1),\dots,\rho_L(g_r)}\leq\Orth(A_L); $$
4. every lift $g_i$ is an integral self-isometry of $L$, so the endomorphism case of the discriminant @{term:def:cells/morphism} applies to $\restrictionof{g_i}{L}\colon L\to L$.

If $L$ is @{term:def:even-lattice/even}, the same assignment @{term:def:landing-factorization/lands-in} $\Orth(A_{L,q})$: an isometry stabilizing $L$ @{term:def:form-categories/preserves} $\beta$ and hence the @{term:not:lattice-basic-invariants} of every element of $L^\sharp$, so it @{term:def:group-orbit/preserves} the quadratic refinement $q_L$, and $\Phi_m$ is $\Phi_{m,q}$ followed by the forgetful monomorphism of @def:discriminant-rep.
:::

::: {.proof}

Item 1 is @lem:congruence-stabilizer-preimage applied at the modulus $m$.

For item 2, let $g\in G$ with $\pi_m(g)\in\bar H_m$; by item 1 $g\in\Stab_G(L)$, so $\rho_L(g)$ is defined.
If $g'\in G$ is another lift of the same element, then $\pi_m(g^{-1}g')=\id$, that is $g^{-1}g'\in\bar K_m$, and $\bar K_m\subseteq\ker\rho_L$ by @cor:stabilizer-modulus, so $\rho_L(g)=\rho_L(g')$.
Multiplicativity of $\rho_L$ gives that of $\Phi_m$, and $\Phi_m(\bar h)=\id$ holds exactly when the coset $\pi_m^{-1}(\bar h)\intersect\Stab_G(L)$ meets $\ker\rho_L$, which is the displayed @{term:def:kernel-cokernel}.

Item 3 follows from item 1: $\rho_L(\Stab_G(L))=\rho_L(\pi_m^{-1}(\bar H_m)\intersect G)=\Phi_m(\bar H_m)$, and $\bar H_m$ is generated by the $\bar h_i$, so its @{term:def:codomain-of-a-map/image} is generated by the $\rho_L(g_i)$.

For item 4, use item 1: an element of $G$ preserving $L$ restricts to an isometry $L\to L$ of @{term:def:lattice/lattices}, and $\rho_L$ of @def:discriminant-rep is that restriction's discriminant @{term:def:cells/morphism}.
:::

::: {.theorem #thm:discriminant-transport-functor title="The discriminant isometries of the orbit lattices form a functor of the action groupoid"}

Let $\mathcal O=G\cdot L$ be the @{term:def:group-orbit/orbit} of $L$ under $G$, regarded as the object set of the translation groupoid $G\ltimes\mathcal O$, whose @{term:def:cells/morphisms} $L_0\to L_1$ are the elements $g\in G$ with $gL_0=L_1$.
For $g\in G$ and a full @{term:def:lattice/lattice} $L_0\subseteq V$:

1. $(gL_0)^\sharp=g\qty(L_0^\sharp)$, and
$$ \alpha_g(L_0)\colon A_{L_0}\isoto A_{gL_0},\qquad [y]\longmapsto[gy] $$
is a well-defined @{term:def:isomorphism-of-objects/isomorphism} of discriminant forms;
2. $\alpha_{\id}(L_0)=\id$ and $\alpha_{g_1g_2}(L_0)=\alpha_{g_1}(g_2L_0)\circ\alpha_{g_2}(L_0)$;
3. if $gL_0=L_0$, then $\alpha_g(L_0)=\rho_{L_0}(g)$;
4. $\alpha_g(L_0)$ is the discriminant @{term:def:cells/morphism} of the isometry of @{term:def:lattice/lattices} $g|_{L_0}\colon L_0\to gL_0$.

Hence $L_0\mapsto A_{L_0}$, $g\mapsto\alpha_g$ is a functor from $G\ltimes\mathcal O$ to the groupoid of discriminant forms with isometries, and the discriminant construction is natural in the @{term:def:lattice/lattice} variable, not only for self-isometries.
:::

::: {.proof}

For $y\in(gL_0)^\sharp$ one has $\beta(y,gL_0)\subseteq\bZ$, that is $\beta(g^{-1}y,L_0)\subseteq\bZ$, that is $g^{-1}y\in L_0^\sharp$; so $(gL_0)^\sharp=gL_0^\sharp$, and $gy$ depends only on the class of $y$ modulo $L_0$.
Form preservation $\beta(gy,gy')=\beta(y,y')$ gives that $\alpha_g(L_0)$ is an isometry of $A_{L_0}$ onto $A_{gL_0}$ for the bilinear forms, and $(gy)^2=y^2$ for the quadratic refinements of @def:discriminant.
Functoriality is immediate from $g_1(g_2y)=(g_1g_2)y$; for a self-isometry, $\alpha_g(L_0)$ is the map of @def:discriminant-rep; and the description $[y]\mapsto[gy]$ is the @{term:def:dualizable-object/dual} of the inverse of $g|_{L_0}$, which is the discriminant @{term:def:cells/morphism} of that isometry.
:::

::: {.corollary #cor:orbit-uniform-modulus title="One modulus serves the whole orbit, and the images are conjugate"}

For $L_0\in\mathcal O$ write $e_2(L_0)\definedas\exp\qty(L_0^\sharp/(L_0^\sharp\intersect M))$, so that $e_2=e_2(L)$. Let $m\geq1$ with $mM\subseteq e_2(L)L$. Then for every $L_0\in\mathcal O$:

1. $mM\subseteq e_2(L_0)L_0$, so $\bar K_m\subseteq\Stab_G(L_0)\intersect\ker\rho_{L_0}$ and @thm:stabilizer-discriminant-image applies at $L_0$;
2. $\rho_{L_0}(\Stab_G(L_0))=\Phi_{L_0,m}\qty{\Stab_{\pi_m(G)}(\bar L_{0,m})}$;
3. for $g\in G$, $\rho_{gL_0}(\Stab_G(gL_0))=\alpha_g(L_0)\rho_{L_0}(\Stab_G(L_0))\alpha_g(L_0)^{-1}$, and $\Stab_G(gL_0)=g\Stab_G(L_0)g^{-1}$.

In particular $e_2(L_0)=e_2(L)$ for every $L_0\in\mathcal O$, and the finite quotient $\pi_m(G)$ computes the discriminant @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} at every @{term:def:lattice/lattice} of the @{term:def:group-orbit/orbit} at once.
:::

::: {.proof}

Let $L_0=gL$. Then $L_0^\sharp=gL^\sharp$ and $g\qty(L^\sharp\intersect M)=gL^\sharp\intersect gM=L_0^\sharp\intersect M$, so $g$ induces an @{term:def:isomorphism-of-objects/isomorphism} $L^\sharp/(L^\sharp\intersect M)\cong L_0^\sharp/(L_0^\sharp\intersect M)$ and $e_2(L_0)=e_2(L)$.
Next $mM=gmM\subseteq g\qty(e_2(L)L)=e_2(L)L_0$, which is item 1; item 2 is @thm:stabilizer-discriminant-image at $L_0$.
For item 3, $\Stab_G(gL_0)=g\Stab_G(L_0)g^{-1}$ is immediate, and @thm:discriminant-transport-functor gives $\rho_{gL_0}(gkg^{-1})=\alpha_g(L_0)\rho_{L_0}(k)\alpha_g(L_0)^{-1}$ for $k\in\Stab_G(L_0)$, since $gkg^{-1}$ acts on $A_{gL_0}$ through $\alpha_g(L_0)$.
:::

::: {.lemma #lem:orbit-reduction-injective title="Reduction modulo $mM$ is injective on the orbit"}

Let $m\geq1$ with $mM\subseteq L$, and let $\mathcal O=G\cdot L$.
Then $mM\subseteq L_0$ for every $L_0\in\mathcal O$, and the map
$$ \mathcal O\too\qty{\text{submodules of }M/mM},\qquad L_0\longmapsto\bar L_{0,m}\definedas L_0/mM $$
is @{term:def:injective-map/injective}.
:::

::: {.proof}

For $L_0=gL$ one has $mM=gmM\subseteq gL=L_0$, so $\bar L_{0,m}$ is defined.
If $L_1,L_2\in\mathcal O$ have equal @{term:def:codomain-of-a-map/images}, then $L_1+mM=L_2+mM$, and $L_i+mM=L_i$ because $mM\subseteq L_i$; hence $L_1=L_2$.
:::

::: {.corollary #cor:transport-descends-mod-m title="The transport functor descends to the finite quotient"}

Let $m\geq1$ with $mM\subseteq e_2L$, let $L_0\in\mathcal O$, and let $g,g'\in G$ satisfy $\pi_m(g)=\pi_m(g')$.
Then $gL_0=g'L_0$ and $\alpha_g(L_0)=\alpha_{g'}(L_0)$.
Hence $L_0\mapsto A_{L_0}$, $\pi_m(g)\mapsto\alpha_g$ is a functor on the finite translation groupoid of $\pi_m(G)$ acting on the set $\theset{\bar L_{0,m}=L_0/mM\st L_0\in\mathcal O}$.
:::

::: {.proof}

Put $k\definedas g^{-1}g'$, so $\pi_m(k)=\id$ and $k\in\bar K_m$.
By item 1 of @cor:orbit-uniform-modulus, $k\in\Stab_G(L_0)\intersect\ker\rho_{L_0}$, so $kL_0=L_0$ and $g'L_0=gL_0$.
Items 2 and 3 of @thm:discriminant-transport-functor give $\alpha_{g'}(L_0)=\alpha_g(kL_0)\circ\alpha_k(L_0)=\alpha_g(L_0)\circ\rho_{L_0}(k)=\alpha_g(L_0)$.
Since $mM\subseteq e_2L\subseteq L$, @lem:orbit-reduction-injective identifies $\mathcal O$ with the set of the $\bar L_{0,m}$, and the first two statements make the assignment on @{term:def:cells/morphisms} well defined.
:::

::: {.lemma #lem:schreier-stabilizer title="Schreier generators for the stabilizer of a point"}

Let a @{term:def:group/group} $G$ act on a set $\Sigma$, let $S\subseteq G$ satisfy $G=\generators{S}$ and $S^{-1}=S$, let $\alpha\in\Sigma$, and for each $\beta$ in the @{term:def:group-orbit/orbit} $G\alpha$ choose $t_\beta\in G$ with $t_\beta\alpha=\beta$ and $t_\alpha=\id$.
Then
$$ \Stab_G(\alpha)=\generators{t_{s\beta}^{-1}\,s\,t_\beta\st s\in S,\ \beta\in G\alpha}. $$
:::

::: {.proof}

Each $t_{s\beta}^{-1}st_\beta$ carries $\alpha$ to $t_{s\beta}^{-1}(s\beta)=\alpha$, so the right-hand @{term:def:group/group} lies in $\Stab_G(\alpha)$.

Conversely let $g\in\Stab_G(\alpha)$.
Since $S^{-1}=S$ and $G=\generators{S}$, write $g$ as a word in the letters of $S$ and write it in decreasing @{term:def:index} order,
$$ g=s_r\,s_{r-1}\cdots s_1,\qquad s_i\in S; $$
put $g_0\definedas\id$, $g_i\definedas s_i g_{i-1}=s_i\,s_{i-1}\cdots s_1$ and $\beta_i\definedas g_i\alpha$, so that each $g_i$ is an initial segment of the word for $g$ read from the right.
Then
$$ s_i\beta_{i-1}=s_i\,g_{i-1}\alpha=g_i\alpha=\beta_i=t_{\beta_i}\alpha, $$
so $k_i\definedas t_{\beta_i}^{-1}s_it_{\beta_{i-1}}$ is one of the displayed elements.
The product taken in decreasing [index]{.other-sense} order telescopes,
$$ k_r\,k_{r-1}\cdots k_1=\qty(t_{\beta_r}^{-1}s_rt_{\beta_{r-1}})\qty(t_{\beta_{r-1}}^{-1}s_{r-1}t_{\beta_{r-2}})\cdots\qty(t_{\beta_1}^{-1}s_1t_{\beta_0})=t_{\beta_r}^{-1}\,s_r s_{r-1}\cdots s_1\,t_{\beta_0}=t_{\beta_r}^{-1}\,g\,t_{\beta_0}, $$
and $\beta_r=g\alpha=\alpha$ because $g\in\Stab_G(\alpha)$, so $t_{\beta_r}=t_\alpha=\id$ and $t_{\beta_0}=t_\alpha=\id$; hence $k_r\cdots k_1=g$.
So $g$ lies in the displayed subgroup.
:::


::: {.theorem #thm:integral-maximal-isotropic-stabilizer-family title="Complete integral generators for a maximal isotropic plane and its flags"}

Let $L$ be any @{term:def:even-lattice/even} integral @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$, let $P\subset L$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} plane, and let $x$ denote either $P$ or a flag $\ell\subset P$ of a @{term:def:saturation/primitive} line. Set $V=L\otimes\QQ$ and $D=(P^\perp\cap L)/P$. There is a finite, [exact]{.other-sense} construction of a @{term:def:group/generating-family} of the actual integral @{term:def:group/group} $\Stab_{\Orth(L)}(x)$ from these data, using integral linear algebra, a finite search in the @{term:def:definiteness/definite} @{term:def:lattice/lattice} $D$, and one finite lattice-orbit Schreier construction. For any specified subgroup of the finite @{term:def:metric-dual/discriminant-group} and any specified subgroup of the joint determinant and real spinor character @{term:def:codomain-of-a-map/image}, the same construction gives [complete]{.other-sense} integral generators of the intersection of this @{term:def:group-orbit/stabilizer} with their preimages. In particular this applies to every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane and flag of $T_\En$ and $T_\Co$, for the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:numerical-polarization/polarization} @{term:def:group/groups} and their @{term:conv:spinor-positive-subgroup/spinor-positive-subgroups}, without supposing that the discriminant datum is a [complete]{.other-sense} invariant.

:::

::: {.proof}

Choose a @{term:def:based-module} $p_1,p_2$ of $P$, with $p_1$ generating $\ell$ in the flag case. Rational linear algebra produces @{term:def:dualizable-object/dual} @{term:def:isotropic-subspace/isotropic-vectors} $q_1,q_2$ with $(p_i,q_j)=\delta_{ij}$ and $(q_i,q_j)=0$: start with any @{term:def:lattice-discriminant-class/dual-vectors} and subtract half their @{term:def:form-axioms/symmetric} Gram matrix times the $p_i$. Let $D_\QQ$ be the perpendicular to the resulting rational @{term:def:hyperbolic-model/hyperbolic} space. The projection of $P^\perp\cap L$ onto $D_\QQ$ along $P_\QQ$ identifies its @{term:def:codomain-of-a-map/image} integrally and isometrically with $D$. This is an @{term:def:even-lattice/even}, @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice}, including the zero @{term:def:lattice/lattice} if $n=2$. Write $D_0$ for its @{term:def:codomain-of-a-map/image} and put
$$
M_0=\bigoplus_i\ZZ p_i\;\oplus D_0\oplus\bigoplus_i\ZZ q_i .
$$
Choose an integer $a\geq1$ with $aM_0\subseteq L\subseteq a^{-1}M_0$; such an integer is obtained by clearing denominators of the two rational change-of-basis matrices.

We first construct a @{term:def:lattice-split/split-2} @{term:def:lattice/lattice} preserved by every member of the actual @{term:def:group-orbit/stabilizer}. In the ordered blocks $p,D_0,q$, an isometry $g$ preserving $P$ is block upper triangular because it @{term:def:group-orbit/preserves} $P_\QQ^\perp$. Its diagonal blocks are $A,C,A^{-t}$, where $A\in GL_2(\ZZ)$ is its action on $P$, and $C\in\Orth(D_0)$ is its induced action on $(P^\perp\cap L)/P$. The last block follows from the [dual]{.other-sense} pairings $(p_i,q_j)=\delta_{ij}$. If $gL=L$, then $g(aM_0)\subset L\subset a^{-1}M_0$, so every matrix entry in the three strictly upper blocks is in $a^{-2}\ZZ$. The same statement holds for $g^{-1}$. Consequently both preserve the @{term:def:lattice-split/split-2} @{term:def:lattice/lattice}
$$
M_1=\bigoplus_i\ZZ(p_i/a^4)\;\oplus a^{-2}D_0\oplus\bigoplus_i\ZZ q_i.
$$
Indeed the $p$ component of $g(a^{-2}D_0)$ is in $a^{-4}P$, the $D_0$ component of $g(q_i)$ is in $a^{-2}D_0$, and the $p$ component of $g(q_i)$ is in $a^{-2}P\subset a^{-4}P$. The diagonal actions preserve the respective blocks. Multiplying the bilinear form by $a^4$ identifies $M_1$ with $U\oplus U\oplus D$: the indicated @{term:def:lattice-discriminant-class/dual-vectors} now pair to one, and the $D$ Gram is unchanged. Scaling a form by a positive rational constant does not change its isometries or the component character. The enlargement is a rational calculation, not a substitution of the original integral @{term:def:group/group}.

Let $G$ be the @{term:def:group-orbit/stabilizer} in $\Orth(M_1)$ of the rational plane, and, in the flag case, also of the rational line. We give a finite integral @{term:def:group/generating-family} of $G$. In the [split]{.other-sense} @{term:def:based-module} write $u_i=p_i/a^4$, $v_i=q_i$, and use the scaled form in the following formulas. The Levi actions are
$$
A\oplus C\oplus A^{-t},\qquad C\in\Orth(D),\quad A\in GL_2(\ZZ).
$$
For the flag, $A$ is precisely upper triangular with diagonal entries $\pm1$. In the plane case take the swap of the two @{term:def:based-module} vectors, the upper unit shear, and one diagonal sign change as generators of $GL_2(\ZZ)$; @{term:def:euclidean-structure/euclidean} column reduction generates $SL_2(\ZZ)$ by the two unit shears, and the sign change supplies the other coset. In the flag case take the two diagonal sign changes and the upper unit shear. For $\Orth(D)$, enumerate, for each @{term:def:based-module} vector, all vectors of its prescribed @{term:not:lattice-basic-invariants} in the @{term:def:definiteness/negative-definite} integral @{term:def:lattice/lattice}, retain the tuples having the original pairwise Gram entries and determinant $\pm1$, and take that finite @{term:def:group/group} as the family. This enumeration terminates: the @{term:not:lattice-basic-invariants} bounds cut out bounded ellipsoids, with finitely many @{term:def:lattice/lattice} points. In @{term:def:rank-of-free-module/rank} zero use the identity.

For the unipotent [radical]{.other-sense} take, for each $i=1,2$ and each member $d$ of an integral @{term:def:based-module} of the @{term:def:even-lattice} $D$, the transvection $E_{u_i,d}$, given by
$$
E_{u_i,d}(v_i)=v_i+d-(d,d)u_i/2,\qquad
E_{u_i,d}(y)=y-(d,y)u_i\quad(y\in D)
$$
and the identity on $u_1,u_2,v_j$ for $j\ne i$. Also take the central shear $v_1\mapsto v_1+u_2$, $v_2\mapsto v_2-u_1$, fixing the other @{term:def:based-module} vectors. These are integral because $D$ is @{term:def:even-lattice/even}, and their form equations follow by pairing the indicated @{term:def:codomain-of-a-map/images}. To prove completeness, cancel the Levi part of any member of $G$. Its residual action fixes both $u_i$ and is the identity on the $D$ quotient. Each $v_i$ has a $D$ component $d_i\in D$. Transvections cancel these two components (they are additive in their $D$ parameter and the two cancellations do not change the other $D$ component). Orthogonality to the resulting @{term:def:codomain-of-a-map/images} of the $v_i$ forces the @{term:def:codomain-of-a-map/image} of each $D$ vector to be that vector. Finally $v_i\mapsto v_i+\sum_j c_{ji}u_j$, with $c_{ij}+c_{ji}=0$ by orthogonality; thus the remaining map is a power of the central shear. This proves generation for the plane and for the flag, with no additional [source]{.other-sense} theorem about their integral @{term:def:hsd-parabolic-subgroup/parabolics}.

The actual integral @{term:def:group-orbit/stabilizer} is now exactly
$$
\Stab_{\Orth(L)}(x)=\Stab_G(L).
$$
One inclusion was proved by constructing $M_1$; conversely a member of $G$ stabilizing $L$ restricts to an integral isometry of $L$ and @{term:def:group-orbit/preserves} $P=P_\QQ\cap L$ and, in the flag case, $\ell=\ell_\QQ\cap L$, by primitivity. Choose $b\geq1$ with $bM_1\subseteq L\subseteq b^{-1}M_1$. The ambient @{term:def:lattice/lattice} $M=b^{-1}M_1$ is preserved by $G$, and $b^2 M\subseteq L\subseteq M$. Apply @lem:congruence-stabilizer-preimage at modulus $b^2$ and @lem:schreier-stabilizer to the @{term:def:group-orbit/orbit} of $L/b^2M$ in $M/b^2M$. Enumerate this finite @{term:def:group-orbit/orbit} by the [symmetric]{.other-sense} @{term:def:group/generating-family} just proved, keeping integral word representatives $t_p$ of its points (integral on $M$, rational on $V$). For each directed generator @{term:def:signature-two-tits-building/edge} $p\mapsto sp$, form $t_{sp}^{-1}st_p$. By the Schreier telescoping identity these generate the entire @{term:def:group-orbit/stabilizer} of $L$, hence are integral on $L$ and generate precisely the required @{term:def:group/group}. The finite @{term:def:group-orbit/orbit}, unlike a list of elements of a discriminant @{term:def:group-orbit/stabilizer}, certifies completeness of the integral family.

Finally the @{term:def:discriminant-rep/quadratic-discriminant-representation} of the @{term:def:group/group} just constructed is computed on its actual generators, as in @thm:schreier-discriminant-image. Compute also their determinant and real component characters on the original @{term:def:lattice/lattice}. For any prescribed subgroup of the product of these finite [images]{.other-sense} take its [exact]{.other-sense} @{term:def:codomain-of-a-map/inverse-image}, again by finite-orbit Schreier generators (the action on cosets of that subgroup in the actual joint @{term:def:codomain-of-a-map/image}). In particular one can impose separately the discriminant block or @{term:def:numerical-polarization/polarization} condition, determinant, and spinor-positive condition. Neither of the two signs is inferred from the discriminant reduction. All the steps use [exact]{.other-sense} integer or rational linear algebra, @{term:def:definiteness/definite} bounded enumeration, and finite @{term:def:group-orbit/orbit} enumeration, so terminate. This gives the stated families; it does not assert that the size of this construction is suitable for every numerical computation, or that an existing software routine performs it.

:::

::: {.theorem #thm:smith-parabolic-block-decision title="Smith-coordinate lifting and the integral radical lattice"}

Let $P$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane in a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} $L$. [Complete]{.other-sense} @{term:def:base-scheme/bases} in the @{term:def:saturation/saturated} inclusions $P\subset P^\perp\cap L\subset L$, in the order complement, plane, reduction. Write the Gram matrix as
$$
G=\begin{pmatrix}H&J&K\\J^t&0&0\\K^t&0&A\end{pmatrix}.
$$
Here $J$ is [nonsingular]{.other-sense} of size two and $A$ is @{term:def:polarization/nondegenerate}. The integral lift of a prescribed plane action $B\in GL_2(\ZZ)$ and quotient action $C\in O(A)$ is decided by two integer congruence @{term:def:kernel-cokernel/kernels} and finite row residue tests. In particular, there is no requirement that the mixed block of a lift vanish. The integral translation-parameter @{term:def:lattice/lattice} of the unipotent [radical]{.other-sense} is computed by two linear congruence @{term:def:kernel-cokernel/kernels}, without enumerating its residue classes.

:::

::: {.proof}

In the row convention of [Dutour Sikirić--Hulek, arXiv:2302.01679v2, Theorem 4.9, pp. 33--34](https://arxiv.org/pdf/2302.01679v2), write a lift as
$$
g=\begin{pmatrix}U&X&Y\\0&B&0\\0&Z&C\end{pmatrix}.
$$
Expanding $gGg^t=G$ gives $U=JB^{-t}J^{-1}$ and
$$
MZ^t+YN=F,\quad MX^t+XM^t=R(Y),
$$
where $M=UJ$, $N=AC^t$, $F=K-UKC^t$, and
$$R(Y)=H-UHU^t-YAY^t-YK^tU^t-UKY^t.$$
Reject a nonintegral $U$. Otherwise $U$ is unimodular. Take a Smith form $SMT=D=\operatorname{diag}(d_1,d_2)$, $S,T$ unimodular and $d_i>0$. Put $V=SY$, $W=T^{-1}Z^t$, $X'=SXT^{-t}$, $F'=SF$, $H'=S(H-UHU^t)S^t$, $K'=SUK$. Then the equations are
$$
DW+VN=F',\quad DX'^t+X'D=H'-VAV^t-VK'^t-K'V^t.
$$
For row $v_i$ of $V$, solve $v_iN\equiv F'_i\pmod{d_i}$ by integer linear algebra, adjoining $d_i I$ to the coefficient system. Keep the residues modulo $m_i=d_i$ if $A$ is @{term:def:even-lattice/even} or $d_i$ is [even]{.other-sense}, and $m_i=2d_i$ otherwise. Enumerate the projected @{term:def:kernel-cokernel} of the augmented integer matrix on this finite residue module and translate by a particular solution. This gives exactly the allowable row classes. Impose
$$
H'_{ii}-v_i A v_i^t-2v_i K_i'^t\equiv0\pmod{2d_i}.
$$
Changing $v_i$ by $m_i z$ does not change this condition: its @{term:not:lattice-basic-invariants} changes by $2m_i v_i A z^t+m_i^2 z A z^t$, divisible by $2d_i$ by the definition of $m_i$. The linear term has the same @{term:def:lattice-divisibility/divisibility}. The only remaining condition is
$$
H'_{12}-v_1 A v_2^t-v_1K_2'^t-K_1'v_2^t\equiv0\pmod{\gcd(d_1,d_2)}.
$$
Both moduli $m_i$ are multiples of this gcd, so the condition is independent of representatives. These three divisibilities are necessary and sufficient for the integral [symmetric]{.other-sense} equation: the diagonal entries are twice $d_i$ times the respective unknowns, and the off-diagonal equation is a single Bézout equation in $d_1,d_2$. Recover $W=D^{-1}(F'-VN)$ and solve for $X'$, then reverse the unimodular transformations. All resulting blocks are integral, and $\det g=\det C=\pm1$. Failure on the full finite row sets proves absence of a lift. @{term:def:rank-of-free-module/initial-rank} zero for $A$ gives just the [symmetric]{.other-sense} equation.

For the @{term:def:two-witnesses} use column coordinates with identity diagonal blocks, translation parameter $c$ of size $(\operatorname{rank} A)\times2$, and the other blocks $a,\tau$. The equations are
$$
\tau=-J^{-1}c^t A,\qquad Ja+a^tJ^t=Q(c):=-(Kc+c^tK^t+c^tAc).
$$
First compute the @{term:def:lattice/lattice} $T_0$ of $c$ satisfying the linear congruence $\operatorname{adj}(J)c^t A\equiv0\pmod{|\det J|}$. Let $\Lambda$ be the rank-three @{term:def:codomain-of-a-map/image} of $a\mapsto Ja+a^tJ^t$ in $\operatorname{Sym}_2(\ZZ)$. On $T_0$ the map $Q$ modulo $\Lambda$ is additive. Indeed for $c,d\in T_0$ the cross term $c^t A d+d^t A c$ is $Jb+b^tJ^t$ with $b=J^{-1}c^t A d$ integral. Hence the parameter @{term:def:lattice/lattice} is the @{term:def:kernel-cokernel} of the linear homomorphism $T_0\to\operatorname{Sym}_2(\ZZ)/\Lambda$ specified by $Q$ on an integral @{term:def:based-module} of $T_0$. Both congruence @{term:def:kernel-cokernel/kernels} are obtained by adjoining the corresponding modulus times an identity matrix and projecting the integral @{term:def:kernel-cokernel}; the auxiliary coordinates are uniquely determined. Thus the projected integral @{term:def:based-module} is [complete]{.other-sense}. Each parameter @{term:def:based-module} vector lifts by the @{term:def:form-axioms/symmetric} linear equation, and after cancellation of the parameter the residual element belongs to the central skew @{term:def:kernel-cokernel}. Together with a @{term:def:based-module} of that @{term:def:kernel-cokernel} these lifts generate the whole @{term:def:two-witnesses}. This proves completeness without a bound on the number of residue classes.

For illustration, in the @{term:def:based-module} $(u,v,p,q,d)$ with $J=2I$, $H=0$, $K=(1,0)^t$, $A=(-4)$, the integral @{term:def:endomorphism-monoid/involution} sending $(u,v,p,q,d)$ to $(-u,v,-p,q,d-p)$ has the stated Gram matrix and fixes the plane. It has $B=\operatorname{diag}(-1,1)$, $C=1$, $Y=0$, $Z=(-1,0)$. Imposing $Z=0$ would instead require $Y=(-1/2,0)^t$. The quotient sign has another integral lift fixing $u,v,p,q$ and sending $d$ to $p-d$. These examples explain why a rational zero-mixed-block normalization is not a criterion for the integral Levi @{term:def:codomain-of-a-map/image}.

:::


::: {.corollary #cor:complete-integral-plane-parabolic title="The complete integral parabolic from its actual quotient image"}

For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/maximal} @{term:def:isotropic-subspace/isotropic} plane in an integral @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$, the quotient @{term:def:lattice/lattice} in @thm:smith-parabolic-block-decision is @{term:def:definiteness/negative-definite} or zero. The integral setwise @{term:def:group-orbit/stabilizer} admits the following [complete]{.other-sense} finite @{term:def:group/generating-family}: generators of its unipotent [radical]{.other-sense}, integral lifts of generators of the plane projection with quotient action identity, and integral lifts of generators of the actual quotient @{term:def:codomain-of-a-map/image}. Neither the plane projection nor the quotient @{term:def:codomain-of-a-map/image} is required to be surjective. The corresponding @{term:def:pointwise-stabilizer-of-sublattice} has a [complete]{.other-sense} @{term:def:group/generating-family} consisting of the same @{term:def:two-witnesses} generators and integral lifts of generators of its actual pointwise quotient @{term:def:codomain-of-a-map/image}. Both quotient-image indices are exactly computable, including when the @{term:def:codomain-of-a-map/images} are proper.

:::

::: {.proof}

Use the notation of @thm:smith-parabolic-block-decision and put $d=|\det J|$. For fixed $C$ and fixed determinant sign of $B$, liftability is constant on residue classes modulo $2d^2$. Indeed, if $B'\equiv B\pmod{2d^2}$, their inverse transposes differ by a multiple of $2d^2$ by the adjugate formula for two-by-two unimodular matrices of the same determinant. Hence $U'-U$ is divisible by $2d$, and integrality of $U$ and $U'$ is equivalent. The column @{term:def:lattice/lattices} of $M=UJ=JB^{-t}$ and $M'=U'J=JB'^{-t}$ both equal $J\ZZ^2$. Keeping $Y$ fixed, the change of $F=K-UKC^t$ is divisible by $2d$ and therefore lies in this column @{term:def:lattice/lattice}. The new mixed equation has integral solutions. The @{term:def:codomain-of-a-map/image} of the [symmetric]{.other-sense} equation is unchanged by unimodular column operations on $M$, and the change $\Delta R$ of its right-hand side is @{term:def:form-axioms/symmetric} and divisible by $2d$. The integral matrix $(\Delta R/2)M'^{-t}$ has @{term:def:form-axioms/symmetric} @{term:def:codomain-of-a-map/image} $\Delta R$. Applying the same argument in reverse proves [equivalence]{.other-sense}.

In particular the plane projection of the quotient @{term:def:kernel-cokernel} contains the principal congruence subgroup at level $2d^2$, and its membership is decided by the block equations. Enumerating its cosets in $SL_2(\ZZ)$ by the elementary shears terminates. Schreier generators of this finite-index subgroup, and one reversing lift if the reversing component is nonempty, generate the plane projection of the quotient @{term:def:kernel-cokernel}. For prescribed $C$, the liftable plane actions, if nonempty, constitute a coset of that projection (in the row-matrix convention). Testing representatives in both determinant components therefore decides whether $C$ lifts. The @{term:def:two-witnesses} generators are [complete]{.other-sense} by @thm:smith-parabolic-block-decision. Thus the first two families generate the entire @{term:def:kernel-cokernel} of the quotient action.

Write $F=O(A)$ and let $M\leq F$ be the actual @{term:def:codomain-of-a-map/image}. The preceding decision is a membership predicate for $M$. The @{term:def:group/group} $F$ is finite, since a @{term:def:definiteness/definite} @{term:def:lattice/lattice} has finitely many vectors of every fixed @{term:not:lattice-basic-invariants}, and its isometries are determined by @{term:def:codomain-of-a-map/images} of a @{term:def:based-module}. If every generator of $F$ lifts then $M=F$. Otherwise enumerate the finite coset space using this [exact]{.other-sense} membership predicate, and use a transversal and Schreier's lemma to obtain generators of $M$. Each of them has an integral lift. For any element of the original @{term:def:hsd-parabolic-subgroup/parabolic}, cancel its quotient action by a word in the lifted generators of $M$, then express the remainder by the first two families. This proves the claim without positing a splitting of the integral extension.

For the @{term:def:pointwise-stabilizer-of-sublattice}, put $B=I_2$ in @thm:smith-parabolic-block-decision. This is an [exact]{.other-sense} membership decision for its quotient @{term:def:codomain-of-a-map/image} $M_1\leq O(A)$: only the mixed and @{term:def:form-axioms/symmetric} integral equations remain, with $U=I_2$. The same finite coset construction in $O(A)$ produces [complete]{.other-sense} generators of $M_1$, and every selected generator admits an actual pointwise integral lift. The @{term:def:kernel-cokernel} of the pointwise quotient action is precisely the @{term:def:two-witnesses}. Hence its generators and those lifts generate the whole @{term:def:pointwise-stabilizer-of-sublattice} by cancellation. The indices $[O(A):M]$ and $[O(A):M_1]$ follow by counting these finite coset spaces, or by dividing the finite @{term:def:group/group} orders after computing their [complete]{.other-sense} generators. Filtering a @{term:def:group/generating-family} of the setwise @{term:def:group-orbit/stabilizer} by the pointwise condition does not in general generate the @{term:def:pointwise-stabilizer-of-sublattice}: a product of generators with nonidentity plane actions may have identity plane action. The fixed-$B$ construction avoids that inference.


For explicit proper and coupled @{term:def:codomain-of-a-map/images}, take $H=0$, $J=2I_2$, $A=-4I_2$. With $K=\operatorname{diag}(1,0)$, the mixed equation modulo two is $K=UKC^t$, with $U$ [invertible]{.other-sense}. Thus $C$ must preserve the @{term:def:kernel-cokernel} of $K$ modulo two; the permutation interchanging the two quotient directions is excluded. Both independent sign changes lift: in the @{term:def:based-module} $(u,v,p,q,d,f)$, one sends $d$ to $p-d$, the other sends $f$ to $-f$, fixing all remaining @{term:def:based-module} vectors. Consequently the quotient @{term:def:codomain-of-a-map/image} is the four-element diagonal sign @{term:def:group/group} in the eight-element signed permutation @{term:def:group/group}. With $K=I_2$ instead, the mixed equation modulo two forces $UC^t=I_2$. A quotient swap cannot lift with identity plane action, but simultaneously swapping $u,v$, $p,q$ and $d,f$ is an integral isometry. The independent quotient signs lift by $d\mapsto p-d$ and $f\mapsto q-f$ with all other @{term:def:based-module} vectors fixed. Thus the quotient @{term:def:codomain-of-a-map/image} is all eight elements, [even]{.other-sense} though the pointwise-plane @{term:def:codomain-of-a-map/image} is proper. These examples distinguish an [exact]{.other-sense} proper quotient @{term:def:codomain-of-a-map/image} and a coupled @{term:def:codomain-of-a-map/image} from an incomplete family of generators.

:::

::: {.theorem #thm:schreier-discriminant-image title="The Schreier elements give the discriminant image of the stabilizer"}

Take the data of @def:stabilizer-congruence-data with $m\geq1$ and $mM\subseteq L$, and let $S\subseteq G$ be a finite [symmetric]{.other-sense} generating set: $G=\generators{S}$, $S^{-1}=S$ and $\abs{S}<\infty$.
Let $\Sigma_m$ be the @{term:def:group-orbit/orbit} of $\bar L_m$ in the finite module $M/mM$ under $\pi_m(G)$.
For each $p\in\Sigma_m$ choose $t_p\in G$ with $\pi_m(t_p)\bar L_m=p$ and $t_{\bar L_m}=\id$, and put $L_p\definedas t_pL$; by @lem:orbit-reduction-injective the @{term:def:lattice/lattice} $L_p$ depends only on $p$.
For $s\in S$ and $p\in\Sigma_m$, with $sp$ denoting the @{term:def:codomain-of-a-map/image} of $p$ under $\pi_m(s)$, put
$$ k_{s,p}\definedas t_{sp}^{-1}\,s\,t_p. $$
Then:

1. $\pi_m(k_{s,p})$ fixes $\bar L_m$, so $k_{s,p}\in\Stab_G(L)$ by @lem:congruence-stabilizer-preimage, and $k_{s,p}$ is an integral self-isometry of $L$;
2. $\Stab_G(L)=\generators{k_{s,p}\st s\in S,\ p\in\Sigma_m}$;
3. with $L_{sp}\definedas sL_p$, one has $L_{sp}=t_{sp}L$, and
$$ \rho_L(\Stab_G(L))=\generators{\rho_L(k_{s,p})},\qquad \rho_L(k_{s,p})=\alpha_{t_{sp}}(L)^{-1}\circ\alpha_s(L_p)\circ\alpha_{t_p}(L), $$
a composite of discriminant isometries between integral @{term:def:lattice/lattices} of the @{term:def:group-orbit/orbit} $\mathcal O$.
:::

::: {.proof}

For item 1, $\pi_m(k_{s,p})$ carries $\bar L_m$ to $\pi_m(t_{sp})^{-1}\pi_m(s)p=\pi_m(t_{sp})^{-1}(sp)=\bar L_m$; so $k_{s,p}\in\Stab_G(\bar L_m)$, which is $\Stab_G(L)$ by @lem:congruence-stabilizer-preimage at the modulus $m$ with $mM\subseteq L$.

Item 2 is @lem:schreier-stabilizer applied to the action of $G$ on the @{term:def:group-orbit/orbit} $\Sigma_m$ of $\bar L_m$: the displayed elements there are exactly the $k_{s,p}$, the @{term:def:group-orbit/orbit} of $\bar L_m$ is $\Sigma_m$, and its @{term:def:group-orbit/stabilizer} is $\Stab_G(L)$ by item 1.

For item 3, the @{term:def:lattice/lattices} $L_{sp}=st_pL$ and $t_{sp}L$ lie in $\mathcal O$, so both contain $mM$ by @lem:orbit-reduction-injective, and both reduce to the submodule $sp$; that lemma then gives $L_{sp}=t_{sp}L$.
Since $k_{s,p}$ stabilizes $L$, $\rho_L(k_{s,p})=\alpha_{k_{s,p}}(L)$ by item 3 of @thm:discriminant-transport-functor, and functoriality of $\alpha$ along $L\xrightarrow{t_p}L_p\xrightarrow{s}L_{sp}\xrightarrow{t_{sp}^{-1}}L$ gives
$$ \alpha_{k_{s,p}}(L)=\alpha_{t_{sp}^{-1}}(L_{sp})\circ\alpha_s(L_p)\circ\alpha_{t_p}(L), $$
with $\alpha_{t_{sp}^{-1}}(L_{sp})=\alpha_{t_{sp}}(L)^{-1}$ because $\alpha_{t_{sp}^{-1}t_{sp}}(L)=\alpha_{\id}(L)=\id$.
The @{term:def:codomain-of-a-map/image} statement follows from item 2.
:::

::: {.proposition #prop:spinor-congruence-obstruction title="The real spinor character does not descend to the congruence quotient in general"}

Let $m\geq1$ with $mM\subseteq e_2L$ and let $\spinornorm_\bR\colon\Orth(V_\bR)\to\bR^\times/(\bR^\times)^2=\theset{\pm1}$ be the normalized real spinor @{term:def:spinor-norm/norm} of @def:spinor-norm, restricted to $G\leq\Orth(V)$.

1. The composite $\Stab_G(L)\to\theset{\pm1}$, $g\mapsto\spinornorm_\bR(g)$, factors through $\pi_m$ if and only if $\spinornorm_\bR$ is trivial on $\Stab_G(L)\intersect\bar K_m$.
2. The condition of item 1 fails in general, and it fails for the @{term:def:lattice/lattice} $T_\En = U\oplus E_{10}(2)$ of @sec-lattices at modulus $2$: with $N=T_\En$, $L=M=N$ and $m=2$, the isometry
$$ \sigma_U=-\id_U\oplus\id_{U(2)}\oplus\id_{E_8(2)}\in\Orth(N) $$
satisfies $\sigma_U\equiv\id\pmod{2N}$ and $\spinornorm_\bR(\sigma_U)=-1$.
Consequently two lifts of one element of $\bar H_2$ can carry opposite spinor signs, and no function of the congruence class alone returns the spinor @{term:def:spinor-norm/norm} of an element of $\Stab_G(L)$.
3. For every $\Gamma\leq\Orth(N)$ with $\ker\rho\subseteq\Gamma$, the @{term:def:group/groups} $\Gamma$ and $\Gamma^+=\Gamma\intersect\Orth^+(N)$ have the same @{term:def:group-orbit/orbits} on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes and on flags, and each such object has a spinor-negative element of $\ker\rho$ in its @{term:def:group-orbit/stabilizer}.
:::

::: {.proof}

Item 1 is the factorization criterion: $\spinornorm_\bR$ restricted to $\Stab_G(L)$ induces a map on the cosets of $\Stab_G(L)\intersect\bar K_m$ exactly when it is constant on each such coset, that is trivial on that @{term:def:kernel-cokernel}.

For item 2, $\sigma_U$ negates $U$ and fixes the other two summands, so $\sigma_U-\id$ is $-2$ on $U$ and zero elsewhere, and $(\sigma_U-\id)(N)\subseteq 2N$ because $2U\subseteq 2N$; that is $\sigma_U\in\bar K_2$.
Its spinor @{term:def:spinor-norm/norm} is $\spinornorm_\bR(-\id_U)=[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm, the summand $U$ having @{term:def:maximal-positive-definite-subspace/positive-index} one, and the spinor @{term:def:spinor-norm/norm} of an @{term:def:orthogonal-sum} is the product of those of the summands.
The choice $L=M=N$, $m=2$ satisfies $mM\subseteq e_2L$ because $e_2=\exp(N^\sharp/N)=2$ and $2N\subseteq 2N$.
At that modulus $\bar K_2$ meets $\Stab_G(L)$ whenever $\sigma_U\in G$, and $\sigma_U\in\Orth(N)$; so with $G=\Orth(N)$ the sign is not a function of $\pi_2(g)$, while $\rho_N$ is one by @cor:stabilizer-modulus.

Item 3 is @thm:enriques-spinor-orbit-agreement, whose proof gives the spinor-negative elements of $\ker\rho$.
:::

## The joint discriminant, determinant and spinor image {#sec-descent-joint}

::: {.definition #def:joint-character title="The joint discriminant, determinant and spinor character" defines="$\kappa_L$; kappa-l-q|$\kappa_{L,q}$; e-l|$E_L$; epsilon|$\epsilon$; k-gamma|$K_\Gamma$; sigma-gamma-kappa|$\Sigma_\Gamma(\kappa)$"}

Let $(V,\beta)$ be a finite-dimensional @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} bilinear space over $\bQ$ and let $L\subseteq V$ be an integral @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice}. Put
$$
\kappa_L\definedas\qty(\rho_L,\ \det,\ \spinornorm_\bR)\colon
\Orth(L)\too\Orth(A_L)\times\theset{\pm1}\times\theset{\pm1},
$$
and, when $L$ is @{term:def:even-lattice/even}, $\kappa_{L,q}\definedas(\rho_{L,q},\det,\spinornorm_\bR)\colon\Orth(L)\to\Orth(A_{L,q})\times\theset{\pm1}^2$, so that $\kappa_L=(j_q\times\id)\circ\kappa_{L,q}$ for the forgetful monomorphism $j_q$ of @def:discriminant-rep.

The three components have three different [domains]{.other-sense}:

- $\rho_L$, respectively $\rho_{L,q}$ when $L$ is @{term:def:even-lattice/even}, is defined on $\Orth(L)$ and on nothing larger: it needs an isometry carrying $L$ to itself;
- $\det$ is the determinant of the underlying $\bQ$-linear automorphism, defined on all of $\Orth(V)$;
- $\spinornorm_\bR$ is the normalized real spinor @{term:def:spinor-norm/norm} of @def:spinor-norm, a homomorphism $\Orth(V_\bR)\to\bR^\times/(\bR^\times)^2$ identified with $\theset{\pm1}$, defined on all of $\Orth(V_\bR)$ and so on all of $\Orth(V)$.

Each component is a homomorphism on its [domain]{.other-sense}, so @{term:def:joint-character} is a homomorphism, with @{term:def:kernel-cokernel}
$$
E_L\definedas\ker\rho_L\intersect\ker\det\intersect\ker\spinornorm_\bR\leq\Orth(L)
$$
and finite @{term:def:codomain-of-a-map/image}. Its projection to the first factor is the discriminant @{term:def:codomain-of-a-map/image} $\rho_L(\Orth(L))$, which @thm:stabilizer-discriminant-image computes from a finite quotient when the congruence data are present, and its projection to the two sign factors is $\epsilon(\Orth(L))$ for
$$
\epsilon\definedas(\det,\spinornorm_\bR)\colon\Orth(V)\too\theset{\pm1}^2 .
$$
The two projections are not independent in general: the joint @{term:def:codomain-of-a-map/image} of a subgroup of $\Orth(L)$ need not be the product of its two projections, and $\kappa_L(\Stab_G(L))$ at @ex:joint-character-sign-witness is an instance in which it is not.

For a subgroup $\Gamma\leq\Orth(L)$ write
$$
K_\Gamma\definedas\Gamma\intersect\ker\rho_L,
\qquad
\Sigma_\Gamma(\kappa)\definedas\epsilon\qty(K_\Gamma)\leq\theset{\pm1}^2
$$
for its @{term:def:mm-integral-spinor-data} and for the @{term:def:group/group} of sign values attained by its elements; the sign values attained in the @{term:def:mm-integral-spinor-data} of $\Gamma$ are the elements of $\Sigma_\Gamma(\kappa)$. When $L$ is @{term:def:even-lattice/even} there is a second, @{term:def:discriminant-rep/quadratic-discriminant-representation} $\rho_{L,q}$, and then $K_\Gamma=\Gamma\intersect\ker\rho_{L,q}$ as well, because $\rho_L=j_q\circ\rho_{L,q}$ with $j_q$ @{term:def:injective-map/injective}; for @{term:def:odd-lattice/odd} $L$ only the bilinear form is available, and $K_\Gamma$ is the displayed @{term:def:kernel-cokernel} of $\rho_L$.
:::

::: {.definition #def:graph-character title="Graph characters of congruence data" defines="$N_m$; graph character; graph-characters|graph characters; factor through the congruence data"}

Assume $m\geq1$ with $mM\subseteq L$, so that $\pi_m$ of @def:stabilizer-congruence-data is defined, and put $N_m\definedas\bar K_m\intersect\Stab_G(L)$ for the congruence @{term:def:kernel-cokernel} inside the @{term:def:group-orbit/stabilizer}. A @{term:def:group/group} homomorphism $\chi\colon\Stab_G(L)\to C$, for a @{term:def:group/group} $C$, is said here to @{term:def:graph-character/factor-through-the-congruence-data} at $m$ when $\chi(N_m)=\{1_C\}$. Equivalently it is constant on the cosets of $N_m$, or $\chi=\bar\chi\circ\pi_m$ on $\Stab_G(L)$ for a unique homomorphism $\bar\chi\colon\bar H_m\to C$, where $\bar H_m=\pi_m(\Stab_G(L))$. For the sign @{term:def:group/group} $C=\{\pm1\}$ such a character is called a @{term:def:graph-character/graph-character} of the data. The [equivalences]{.other-sense} follow from the first @{term:def:isomorphism-of-objects/isomorphism} theorem, since $N_m$ is precisely the @{term:def:kernel-cokernel} of the restricted congruence @{term:def:permutation-representation/representation}.

For $g\in\Stab_G(L)$, the @{term:def:group/group} element $\pi_m(g)\in\bar H_m$ satisfies $\pi_m(g)\bar L_m=\overline{gL}_m=\bar L_m$. Thus the @{term:def:group-orbit/orbit} map $g\mapsto\pi_m(g)\bar L_m$ is constant on $\Stab_G(L)$, [even]{.other-sense} when the @{term:def:permutation-representation/representation} $g\mapsto\pi_m(g)$ and the characters factoring through it are nonconstant.
:::

::: {.theorem #thm:schreier-joint-image title="The joint images of the Schreier generators generate the joint image"}

Take the data of @def:stabilizer-congruence-data with $m\geq1$ and $mM\subseteq L$, let $S\subseteq G$ be a finite [symmetric]{.other-sense} generating set, and let $\Sigma_m$, the transporters $t_p$ and the Schreier generators $k_{s,p}=t_{sp}^{-1}st_p$ be as in @thm:schreier-discriminant-image.

1. Every Schreier generator $k_{s,p}$ is an integral self-isometry of $L$ (@thm:schreier-discriminant-image(1)), so $\kappa_L(k_{s,p})$ is defined, and
$$
\kappa_L(k_{s,p})=\qty(
\alpha_{t_{sp}}(L)^{-1}\circ\alpha_s(L_p)\circ\alpha_{t_p}(L),\quad
\det(t_{sp})^{-1}\det(s)\det(t_p),\quad
\spinornorm_\bR(t_{sp})^{-1}\spinornorm_\bR(s)\spinornorm_\bR(t_p)
).
$$
The last two entries are values of characters at the three rational isometries $t_{sp},s,t_p\in G\leq\Orth(V)$, each taken in its own [domain]{.other-sense} $\Orth(V)$ and $\Orth(V_\bR)$. The first entry is a composite of the transports $\alpha$ of @thm:discriminant-transport-functor between the three @{term:def:lattice/lattices} $L$, $L_p=t_pL$ and $L_{sp}=t_{sp}L$ of the @{term:def:group-orbit/orbit}, its factors being isometries $A_L\to A_{L_p}$, $A_{L_p}\to A_{L_{sp}}$ and $A_{L_{sp}}\to A_L$ of distinct @{term:def:metric-dual/discriminant-groups}. No factor of that composite is $\rho_L$ of a rational transporter: $\rho_L(s)$ is defined only when $sL=L$ and $\rho_L(t_p)$ only when $t_pL=L$, and neither needs to hold. What a non-integral $g\in G$ has is the transport $\alpha_g(L)\colon A_L\to A_{gL}$ between two distinct discriminant modules, not an endomorphism of $A_L$.
2. $\kappa_L\qty(\Stab_G(L))=\generators{\kappa_L(k_{s,p})\st s\in S,\ p\in\Sigma_m}$: the joint @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} is generated by the joint @{term:def:codomain-of-a-map/images} of the Schreier generators.
3. For a word $k=k_{s_r,p_r}\cdots k_{s_1,p_1}$ in the Schreier generators, $\kappa_L(k)=\kappa_L(k_{s_r,p_r})\cdots\kappa_L(k_{s_1,p_1})$. In particular the sign part is multiplicative along words, and two Schreier generators with $\rho_L(k_1)\rho_L(k_2)=\id$ have $k_1k_2\in K_{\Stab_G(L)}$ with $\epsilon(k_1k_2)=\epsilon(k_1)\epsilon(k_2)$.
:::

::: {.proof}

*Item 1.* The Schreier generator $k_{s,p}=t_{sp}^{-1}st_p$ is a product of three elements of $G\leq\Orth(V)$, so its determinant and its spinor @{term:def:spinor-norm/norm} are the products of the three values, by multiplicativity of $\det$ on $\Orth(V)$ and of $\spinornorm_\bR$ on $\Orth(V_\bR)$ (@def:spinor-norm and @prop:spinor-norm-orientation-classes(3)); its discriminant entry is item 3 of @thm:schreier-discriminant-image. The exclusion of the individual factors is the [domain]{.other-sense} statement of @def:joint-character: for $g\notin\Orth(L)$ no $\rho_L(g)$ exists, whereas the transport $\alpha_g(L)$ does by @thm:discriminant-transport-functor(1).

*Item 2.* $\kappa_L$ is a homomorphism (@def:joint-character) and $\Stab_G(L)=\generators{k_{s,p}\st s\in S,\ p\in\Sigma_m}$ (@thm:schreier-discriminant-image(2)), so the @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} is generated by the @{term:def:codomain-of-a-map/images} of the Schreier generators.

*Item 3.* Multiplicativity of $\kappa_L$, and $\rho_L(k_1k_2)=\rho_L(k_1)\rho_L(k_2)$.
:::

::: {.proposition #prop:joint-character-congruence title="Factorization of the joint representation through congruence data"}

Assume $m\geq1$ with $mM\subseteq e_2L$, so that $N_m=\bar K_m\intersect\Stab_G(L)$ is contained in $\Stab_G(L)\intersect\ker\rho_L$ by @cor:stabilizer-modulus.

1. The discriminant component of $\kappa_L$ factors through the congruence data (@def:graph-character) at every modulus satisfying $mM\subseteq e_2L$: it is the homomorphism $\Phi_m$ of @thm:stabilizer-discriminant-image read on $\pi_m(g)$.
2. The whole character $\kappa_L$ is constant on the cosets of $N_m$ exactly when $\det$ and $\spinornorm_\bR$ are both trivial on $N_m$, and each sign can fail: at $N=T_\En$ with $m=2$ the spinor sign fails (@prop:spinor-congruence-obstruction(2)), and at the @{term:def:lattice/lattice} of @ex:joint-character-sign-witness with $M=L$, $m=2$ and the integral @{term:def:group/group} of that example both signs fail, the determinant on $s_a$ and the spinor @{term:def:spinor-norm/norm} on $\sigma$. At the finer modulus used in that example both signs are @{term:def:graph-character/graph-characters} instead; see @ex:joint-character-sign-witness.
3. Consequently the joint @{term:def:codomain-of-a-map/image} is a subgroup of $\Orth(A_L)\times\theset{\pm1}^2$ — and, when $L$ is @{term:def:even-lattice/even}, of $\Orth(A_{L,q})\times\theset{\pm1}^2$ by @def:joint-character — whose discriminant component always factors through the congruence data, whereas its sign characters need not be @{term:def:graph-character/graph-characters}, and @thm:joint-double-coset uses the joint @{term:def:codomain-of-a-map/image} rather than its first projection in order to keep the sign information that the graph does not determine.
:::

::: {.proof}

Item 1 is items 2 and 3 of @thm:stabilizer-discriminant-image: the assignment $\Phi_m$ is well defined on $\bar H_m$ precisely because the congruence @{term:def:kernel-cokernel} acts trivially on $A_L$.

For item 2, two elements $g,g'\in\Stab_G(L)$ have equal @{term:def:codomain-of-a-map/images} under $\pi_m$ exactly when $g^{-1}g'\in N_m$; their discriminant components agree by item 1, and their signs agree for all such pairs exactly when both signs are trivial on $N_m$. The two failures are the cited statements: $\sigma_U\in\bar K_2$ with $\spinornorm_\bR(\sigma_U)=-1$ at $T_\En$; and at the example with $L=M$, $m=2$ and $e_2=2$, in the integral @{term:def:group/group} $\widehat G=\generators{\tau,\tau',s_a}\leq\Orth(L)$ used there, the endomorphism $s_a-\id$ is $-2$ on $\bZ a$ and zero on $e,f,b$, while $\sigma-\id$ is $-2$ on $U$ and zero on $a,b$; so $s_a$ and $\sigma=\tau'\tau$ both lie in $\bar K_2\intersect\Stab_{\widehat G}(L)$, with $\det(s_a)=-1$ and $\spinornorm_\bR(\sigma)=-1$. That @{term:def:group/group} has to be chosen integral: the rational generator $g$ of the example does not preserve $M=L$, since $g(e)=f/2\notin L$, so it cannot be used at this modulus.

Item 3 is the definitions of $\kappa_L$ and of a @{term:def:graph-character/graph-character}.
:::

::: {.theorem #thm:kernel-sign-image title="The sign values attained in the discriminant kernel"}

Let $\Gamma\leq\Orth(L)$, let $K_\Gamma$ and $\Sigma_\Gamma(\kappa)$ be as in @def:joint-character, and let $\epsilon=(\det,\spinornorm_\bR)$.

1. The @{term:def:injective-map/fibre} of the joint @{term:def:codomain-of-a-map/image} over $\id\in\Orth(A_L)$ is
$$
\kappa_L(\Gamma)\intersect\qty(\theset{\id}\times\theset{\pm1}^2)=\kappa_L\qty(K_\Gamma)=\theset{\id}\times\Sigma_\Gamma(\kappa),
$$
and projection to the two sign coordinates induces an @{term:def:isomorphism-of-objects/isomorphism} $\kappa_L(K_\Gamma)\cong\Sigma_\Gamma(\kappa)$.
2. $\Sigma_\Gamma(\kappa)$ is one of the five subgroups $\theset{1}$, $\generators{(-1,1)}$, $\generators{(1,-1)}$, $\generators{(-1,-1)}$ and $\theset{\pm1}^2$ of $\theset{\pm1}^2$, with the readings:
   - $\Sigma_\Gamma(\kappa)=\theset{1}$: the @{term:def:mm-integral-spinor-data} of $\Gamma$ attains no nontrivial sign, so both signs are functions of the discriminant @{term:def:codomain-of-a-map/image} on all of $\Gamma$: equal discriminant @{term:def:codomain-of-a-map/images} differ by an element of $K_\Gamma$, whose sign pair is then $(1,1)$;
   - $\generators{(-1,1)}$: a @{term:def:kernel-cokernel} element of determinant $-1$ and positive spinor @{term:def:spinor-norm/norm}, such as a @{term:def:reflection-in-a-vector/reflection} $s_w$ in a vector $w\in L$ of negative square with $\rho_L(s_w)=\id$ (@ex:joint-character-sign-witness takes $w=a$);
   - $\generators{(1,-1)}$: a @{term:def:kernel-cokernel} element of determinant $1$ and negative spinor @{term:def:spinor-norm/norm}, such as $-\id$ on a unimodular @{term:def:hyperbolic-plane} summand $U$, of @{term:def:maximal-positive-definite-subspace/positive-index} one, with every other summand fixed (@lem:minus-identity-spinor-norm and @lem:split-isometry-spinor-norm), realized at $T_\En$ by $\sigma_U$ (@prop:spinor-congruence-obstruction(2)) and in @ex:joint-character-sign-witness by $\sigma=-\id_U$;
   - $\generators{(-1,-1)}$: a @{term:def:kernel-cokernel} element negative in both signs, as $s_a\sigma$ is in @ex:joint-character-sign-witness;
   - $\theset{\pm1}^2$: the two signs are independent on the @{term:def:mm-integral-spinor-data}, as they are for $\Gamma=\Orth(L)$ at $L=U\perp A_1\perp A_1$ (@ex:joint-character-sign-witness).
3. With the Schreier data of @thm:schreier-joint-image and $\Gamma=\Stab_G(L)$, the @{term:def:group/group} $\Sigma_\Gamma(\kappa)$ is not in general generated by the sign parts of the individual Schreier generators $k_{s,p}$; it is the set of sign parts of those words in the Schreier generators whose discriminant part is the identity, that is
$$
\Sigma_\Gamma(\kappa)=\theset{\epsilon(k)\st k\in\Gamma,\ \rho_L(k)=\id}.
$$
A product of two Schreier generators is a kernel-sign witness whose factors both lie outside $K_\Gamma$ exactly when the pair satisfies
$$
\rho_L(k_1)=\rho_L(k_2)^{-1}\neq\id,\qquad \epsilon(k_1)\neq\epsilon(k_2).
$$
The first condition says $k_1k_2\in K_\Gamma$ together with $k_1,k_2\notin K_\Gamma$, and the second says $\epsilon(k_1k_2)=\epsilon(k_1)\epsilon(k_2)\neq1$, because the elements of $\theset{\pm1}^2$ are their own inverses, so that $\epsilon(k_1)\epsilon(k_2)=1$ holds exactly when $\epsilon(k_1)=\epsilon(k_2)$. The requirement $\rho_L(k_1)\neq\id$ cannot be dropped. At the @{term:def:lattice/lattice} of @ex:joint-character-sign-witness with $M=L$, $m=2$ and $G_0=\generators{s_a,\sigma}$, both generators act trivially on $L/2L$, so the Schreier @{term:def:group-orbit/orbit} is one point and the Schreier generators are the three elements of the [symmetric]{.other-sense} set $\theset{s_a,\sigma,s_a\sigma}$; the pair $k_1=s_a$, $k_2=\sigma$ has $\rho_L(k_1)=\rho_L(k_2)=\id$, mutually inverse discriminant components, and different sign pairs, yet both factors already lie in the @{term:def:mm-integral-spinor-data}, so it exhibits no product phenomenon at all. Individual Schreier generators, and in particular the elements of the chosen generating set $S$, need not supply a witness; @ex:joint-character-sign-witness is an instance in which none of them does.
:::

::: {.proof}

*Item 1.* For $g\in\Gamma$ the first coordinate of $\kappa_L(g)$ is $\rho_L(g)$, which is $\id$ exactly when $g\in K_\Gamma$; so the intersection is $\kappa_L(K_\Gamma)$, and on it the first coordinate is constant, the two descriptions of $\Sigma_\Gamma$ agree, and the projection to the signs is @{term:def:injective-map/injective} and onto.

*Item 2.* A subgroup of $\theset{\pm1}^2$ is one of the five listed. The readings: the first is the definition; for the second, a @{term:def:reflection-in-a-vector/reflection} $s_w$ has $\det=-1$ and $\spinornorm_\bR(s_w)=[-\beta(w,w)/2]$ (@def:spinor-norm), which is $[1]$ for $w^2<0$; for the third, $-\id$ on a summand of @{term:def:signature} $(1,1)$ with the other summands fixed has determinant $(-1)^2=1$ and spinor @{term:def:spinor-norm/norm} $[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm for that summand and @lem:split-isometry-spinor-norm for the rest; the last two are computations of @ex:joint-character-sign-witness.

*Item 3.* By @thm:schreier-joint-image(2) the joint @{term:def:codomain-of-a-map/image} $\kappa_L(\Gamma)$ is generated by the $\kappa_L(k_{s,p})$ and by item 1 $\Sigma_\Gamma(\kappa)$ is the part of that @{term:def:codomain-of-a-map/image} with trivial first coordinate, that is the subgroup generated by the products of their @{term:def:codomain-of-a-map/images} whose first coordinates multiply to $\id$; by multiplicativity these are exactly the $\epsilon(k)$ for $k\in\Gamma$ with $\rho_L(k)=\id$. The statement about a pair of Schreier generators is @thm:schreier-joint-image(3).
:::

::: {.lemma #lem:joint-fibre-comparison title="When two subgroups have the same orbits"}

Let a @{term:def:group/group} $A$ act transitively on a set $\Omega$, let $\omega_0\in\Omega$ and $B\definedas\Stab_A(\omega_0)$, let $A'\leq A$ be a subgroup, and let $K$ be a normal subgroup of $A$.

1. Every $A'$-orbit is contained in an $A'K$-orbit, so the @{term:def:group-orbit/orbit} sets are related by a surjection $A'\backslash\Omega\twoheadrightarrow A'K\backslash\Omega$; under the identification $\Omega\cong A/B$ this is the [comparison]{.other-sense} of the double-coset families $A'\backslash A/B$ and $A'K\backslash A/B$.
2. That surjection is a bijection if and only if
$$
K\subseteq A'\cdot\Stab_A(\omega)\qquad\text{for every }\omega\in\Omega,
$$
equivalently $K\subseteq A'\qty(aBa^{-1})$ for every $a\in A$.
3. The condition $K\subseteq A'$ is sufficient for item 2, and it is not necessary for it.
:::

::: {.proof}

*Item 1.* An $A'$-orbit is $A'\omega$, and $A'\omega\subseteq A'K\omega$ because $A'\leq A'K$.

*Item 2.* Write $\omega=a\omega_0$; the action is transitive, so $a$ runs over $A$ as $\omega$ runs over $\Omega$. The $A'K$-orbit of $\omega$ is $A'K\omega=A'\qty(K\omega)$, and it equals the $A'$-orbit $A'\omega$ exactly when $K\omega\subseteq A'\omega$. Now $k\omega\in A'\omega$ means $ka\omega_0=a'a\omega_0$ for some $a'\in A'$, that is $a^{-1}a'^{-1}ka\in B$, that is
$$
k=a'\,a\,b\,a^{-1},\qquad b\definedas a^{-1}a'^{-1}ka\in B ,
$$
so $k\omega\in A'\omega$ holds exactly when $k\in A'\,aBa^{-1}$. Hence $K\omega\subseteq A'\omega$ holds exactly when $K\subseteq A'\,aBa^{-1}$, and quantifying over the points $\omega$ of $\Omega$ is quantifying over $a\in A$.

*Item 3.* If $K\subseteq A'$, then $k=k\,a\,\id\,a^{-1}\in A'\,aBa^{-1}$ for every $k\in K$ and every $a\in A$, so item 2 holds. @ex:joint-fibre-absorption is a case in which item 2 holds while $K\nsubseteq A'$.
:::

::: {.theorem #thm:joint-double-coset title="Joint-image double cosets, and when the discriminant cosets suffice"}

Let $L$ be @{term:def:even-lattice/even}, let $\Gamma_1\leq\Gamma\leq\Orth(L)$, and let $x$ be an object of one of the kinds of @sec-descent-fibre with datum $D=D(x)$ and nonempty @{term:def:injective-map/fibre} $\mathcal F_{\mathcal X}(D)$ inside $\mathcal X=\Orth(L)\cdot x$. Put $Q=\rho_{L,q}(\Orth(L))$, $F=\Stab_Q(D)$, $S=\rho_{L,q}(\Stab_{\Orth(L)}(x))$, and
$$
A\definedas\rho_{L,q}^{-1}(F),\qquad A_1\definedas\Gamma_1\intersect A,\qquad B\definedas\Stab_A(x),\qquad K\definedas\ker\rho_{L,q},
$$
so that $A$ acts transitively on $\mathcal F_{\mathcal X}(D)$ with point @{term:def:group-orbit/stabilizer} $B$, the @{term:def:injective-map/fibre} being in bijection with $A/B$ (@thm:descent-double-coset). Put
$$
J_1\definedas\kappa_{L,q}\qty(A_1),\qquad
J_D\definedas\kappa_{L,q}\qty(A),\qquad
J_x\definedas\kappa_{L,q}\qty(B),
$$
subgroups of $\Orth(A_{L,q})\times\theset{\pm1}^2$. Assume $E_L\subseteq\Gamma_1$; this holds in particular when $\ker\rho_{L,q}\subseteq\Gamma$ and $\Gamma_1=\theset{g\in\Gamma\st\beta(\epsilon(g))=1}$ for a character $\beta$ of $\theset{\pm1}^2$.

1. The three @{term:def:group/groups} are finite, and the $A_1$-orbits in $\mathcal F_{\mathcal X}(D)$, that is the @{term:def:group-orbit/orbits} of $\Gamma_1\intersect\rho_{L,q}^{-1}(F)$, are in bijection with the double cosets $J_1\backslash J_D/J_x$. These are the $\Gamma_1$-orbits of the @{term:def:injective-map/fibre} exactly when $\rho_{L,q}(\Gamma_1)\subseteq F$, that is when $\Gamma_1$ @{term:def:group-orbit/preserves} the @{term:def:injective-map/fibre}; otherwise $\Gamma_1$ carries the @{term:def:injective-map/fibre} to other @{term:def:injective-map/fibres} and only $A_1$ acts on this one (@rmk:descent-fibre-scope). This is the joint-image double-coset formula.
2. The projection $J_D\to F$, $\kappa_{L,q}(g)\mapsto\rho_{L,q}(g)$, is surjective with @{term:def:kernel-cokernel} $\theset{\id}\times\Sigma_{\Orth(L)}(\kappa)=\kappa_{L,q}(K)$, so the joint @{term:def:codomain-of-a-map/image} of one discriminant @{term:def:injective-map/fibre} is an extension
$$
1\too\theset{\id}\times\Sigma_{\Orth(L)}(\kappa)\too J_D\too F\too1
$$
of the discriminant @{term:def:group-orbit/stabilizer} by the signs in the @{term:def:discriminant-rep/discriminant-kernel}. This projection is @{term:def:injective-map/injective} exactly when that @{term:def:kernel-cokernel} is trivial, that is when no element of $\ker\rho_{L,q}$ has a nontrivial sign, so $J_D$ is not isomorphic to $F$ in general (@ex:joint-fibre-absorption); the same caveat applies to the projections of $J_1$ and $J_x$ onto the @{term:def:metric-dual/discriminant-groups}.
3. **When the discriminant double cosets suffice.** Suppose $\ker\rho_{L,q}\subseteq\Gamma_1$. Then $K\subseteq\Gamma_1\intersect A=A_1$, hence $\kappa_{L,q}(K)\subseteq J_1$; write $\Sigma\definedas\theset{\id}\times\Sigma_{\Orth(L)}(\kappa)=\kappa_{L,q}(K)$, a subgroup of the product $\Orth(A_{L,q})\times\theset{\pm1}^2$, and take every quotient in this item in that product. Reduction modulo $\Sigma$ is a bijection of double-coset sets
$$
J_1\backslash J_D/J_x\ \xrightarrow{\ \sim\ }\ (J_1/\Sigma)\backslash(J_D/\Sigma)/\qty(J_x\Sigma/\Sigma),
$$
and the three quotient @{term:def:group/groups} are the discriminant ones,
$$
J_1/\Sigma\cong\rho_{L,q}(\Gamma_1)\intersect F,\qquad J_D/\Sigma\cong F,\qquad (J_x\Sigma)/\Sigma\cong S ,
$$
so that under this hypothesis the joint formula of item 1 *is* the discriminant formula $\qty(\rho_{L,q}(\Gamma_1)\intersect F)\backslash F/S$ of @thm:descent-double-coset applied to $\Gamma_1$. The three statements of the second display are @{term:def:isomorphism-of-objects/isomorphisms} of the quotients by $\Sigma$; they are not @{term:def:isomorphism-of-objects/isomorphisms} $J_D\cong F$, $J_1\cong\rho_{L,q}(\Gamma_1)\intersect F$, $J_x\cong S$ of the unquotiented @{term:def:group/groups}, and @ex:joint-fibre-absorption shows the difference. When $\ker\rho_{L,q}\nsubseteq\Gamma_1$, the discriminant formula — which is the formula for the @{term:def:group/group} $A_1K\subseteq A$ containing the @{term:def:kernel-cokernel} — counts the @{term:def:group-orbit/orbits} of that larger @{term:def:group/group}; whether the two counts nevertheless agree at one fixed @{term:def:injective-map/fibre} is item 4.
4. **The fixed-fibre condition.** The family the discriminant formula computes is $A_1K\backslash A/B$, while the joint family is $A_1\backslash A/B$. By @lem:joint-fibre-comparison applied to $\Omega=\mathcal F_{\mathcal X}(D)\cong A/B$ and $B=\Stab_A(x)$, the [comparison]{.other-sense} map from the joint family to the discriminant family is a bijection if and only if
$$
K\subseteq A_1\qty(aBa^{-1})\qquad\text{for every }a\in A=\rho_{L,q}^{-1}(F),
$$
that is, if and only if at every point $y=ax$ of *this* @{term:def:injective-map/fibre} the @{term:def:kernel-cokernel} $K$ is contained in the product of $A_1$ with the @{term:def:group-orbit/stabilizer} $aBa^{-1}=\Stab_A(y)$ of that point. The quantifier runs over $a\in A$, hence over the points of the @{term:def:injective-map/fibre} over $D$ alone: the @{term:def:injective-map/fibre} over another datum $D'$ has its own $F'=\Stab_Q(D')$, its own preimage $\rho_{L,q}^{-1}(F')$ and its own point @{term:def:group-orbit/stabilizers}, and the criterion there is a separate statement. @{term:def:kernel-cokernel/initial-kernel} containment $K\subseteq A_1$, that is $\ker\rho_{L,q}\subseteq\Gamma_1$, is the sufficient condition of item 3, uniform in $(D,x)$; at one fixed @{term:def:injective-map/fibre} the criterion can hold without it, the part of $K$ missing from $A_1$ being absorbed by the @{term:def:group-orbit/stabilizer} of the point, and @ex:joint-fibre-absorption is such a @{term:def:injective-map/fibre}.
:::

::: {.proof}

*Item 1.* By @thm:descent-double-coset the @{term:def:group/group} $A$ acts transitively on $\mathcal F_{\mathcal X}(D)$, with $B$ the @{term:def:group-orbit/stabilizer} of $x$, so the $A_1$-orbits in it are the double cosets $A_1\backslash A/B$; these are the $\Gamma_1$-orbits only when $\Gamma_1\subseteq A$. The @{term:def:group/group} $E_L$ is the @{term:def:kernel-cokernel} of $\kappa_{L,q}$ on $\Orth(L)$, so it is normal in $A$ and is contained in $A_1$ by hypothesis; for a normal subgroup $E\subseteq A'$ of a @{term:def:group/group} $A$ acting on a set with point @{term:def:group-orbit/stabilizer} $B$, the @{term:def:group-orbit/orbits} of $A'$ on $A/B$ are the double cosets $(A'/E)\backslash(A/E)/(BE/E)$, the @{term:def:injective-map/fibres} of $A/B\to A/EB$ being single $E$-orbits. With $A'=A_1$ and $B=\Stab_A(x)$, the quotients $A_1/E_L$, $A/E_L$ and $BE_L/E_L$ are $J_1$, $J_D$ and $J_x$ by the definition of $\kappa_{L,q}$, and all three lie in the finite @{term:def:group/group} $\Orth(A_{L,q})\times\theset{\pm1}^2$.

*Item 2.* The composition $J_D\to F$ is surjective because $\rho_{L,q}(A)=F$, and its @{term:def:kernel-cokernel} is $\kappa_{L,q}\qty(\ker\rho_{L,q})=\theset{\id}\times\Sigma_{\Orth(L)}(\kappa)$ by @thm:kernel-sign-image(1). A surjection of @{term:def:group/groups} with that @{term:def:kernel-cokernel} is the displayed extension, and it is @{term:def:injective-map/injective} exactly when that @{term:def:kernel-cokernel} is trivial, that is when $\kappa_{L,q}(K)=\theset{\id}$: no element of the @{term:def:mm-integral-spinor-data} carries a nontrivial sign. Plain injectivity of $\kappa_{L,q}$ on $K$ is a different condition, independent of this one, asking instead that only $\id\in K$ be mapped to $\id$; it is the displayed @{term:def:kernel-cokernel}, and not that injectivity, that decides the projection.

*Item 3.* Under $K\subseteq\Gamma_1$ one has $K\subseteq A_1$, so $\Sigma=\kappa_{L,q}(K)\subseteq\kappa_{L,q}(A_1)=J_1$. Since $E_L$ is the @{term:def:kernel-cokernel} of $\kappa_{L,q}$ on $\Orth(L)$, the first @{term:def:isomorphism-of-objects/isomorphism} theorem gives $J_D\cong A/E_L$ and $\Sigma\cong K/E_L$, hence $J_D/\Sigma\cong A/K\cong\rho_{L,q}(A)=F$; on $A_1$ the same computation, with $K\subseteq A_1$, gives $J_1/\Sigma\cong A_1/K\cong\rho_{L,q}(A_1)$, and $\rho_{L,q}(A_1)=\rho_{L,q}(\Gamma_1)\intersect F$ because a class lying in $F$ and in the @{term:def:codomain-of-a-map/image} of $\Gamma_1$ is the @{term:def:codomain-of-a-map/image} of an element of $\Gamma_1$ that already lies in $\rho_{L,q}^{-1}(F)=A$. For the point @{term:def:group-orbit/stabilizer}, $B=A\intersect\Stab_{\Orth(L)}(x)$ has $\rho_{L,q}(B)=F\intersect S=S$ by @lem:stabilizer-image-intersection, applied to $\rho_{L,q}^{-1}(F)$ and $\Stab_{\Orth(L)}(x)$, whose @{term:def:codomain-of-a-map/image} in $Q$ is $F\intersect S=S$ because $S\leq F$ by @lem:descent-subobject-data; hence $J_x/(J_x\intersect\Sigma)\cong B/(B\intersect K)\cong S$ and $(J_x\Sigma)/\Sigma\cong S$. Finally, for a normal subgroup $\Sigma\subseteq J_1$ of $J_D$, the assignment $J_1gJ_x\mapsto(J_1/\Sigma)(g\Sigma)\qty(J_x\Sigma/\Sigma)$ is a bijection of double-coset sets: it is onto because every double coset of the three quotients is the @{term:def:codomain-of-a-map/image} of one of $J_D$, and @{term:def:injective-map/injective} because $J_1\Sigma=J_1$ gives $J_1gJ_x\Sigma=J_1gJ_x$, so that equal @{term:def:codomain-of-a-map/images} force equal double cosets. Composing the two bijections gives $J_1\backslash J_D/J_x\cong\qty(\rho_{L,q}(\Gamma_1)\intersect F)\backslash F/S$, which is the count @thm:descent-double-coset gives for $\Gamma_1$ itself under the same hypothesis.

*Item 4.* Apply @thm:descent-double-coset to $\Gamma_0\definedas A_1K$, which contains $K$: the @{term:def:group-orbit/orbits} of $\Gamma_0$ on the @{term:def:injective-map/fibre} are the double cosets $(\Gamma_0\intersect A)\backslash A/B=A_1K\backslash A/B$, and the count is $\qty(\rho_{L,q}(\Gamma_0)\intersect F)\backslash F/S$ with $\rho_{L,q}(\Gamma_0)=\rho_{L,q}(A_1)=\rho_{L,q}(\Gamma_1)\intersect F$. So the family and the count are those of the [ordinary]{.other-sense} discriminant formula, for every $\Gamma_1$ and not only under @{term:def:kernel-cokernel} containment. The identification $\mathcal F_{\mathcal X}(D)\cong A/B$ carries $y=ax$ to the coset $aB$, and the @{term:def:group-orbit/stabilizer} in $A$ of $y$ is $aBa^{-1}$; @lem:joint-fibre-comparison applied with $A'=A_1$ and this $K$ therefore gives the criterion, its quantifier over the points of $\Omega$ becoming the displayed quantifier over $a\in A$, and the sufficient condition is item 3 of that lemma.
:::

::: {.example #ex:joint-fibre-absorption title="The line stabilizer absorbs the missing sign, at $L=U$"}

Let $L=U=\bZ e\oplus\bZ f$ with $\beta(e,f)=1$. Then $L$ is unimodular and @{term:def:even-lattice/even}, $A_U=L^\sharp/L=0$, so $\Orth(A_U)$ and $\Orth(A_{U,q})$ are trivial, $Q=1$, and $\ker\rho_U=\Orth(U)$. Write $s\definedas s_{e-f}$ for the @{term:def:reflection-in-a-vector/reflection} interchanging $e$ and $f$, so that $\Orth(U)=\theset{\id,-\id_U,s,-s}$ and the sign pairs are

| $h$ | $\id$ | $-\id_U$ | $s$ | $-s$ |
| --- | --- | --- | --- | --- |
| $\epsilon(h)=(\det,\spinornorm_\bR)$ | $(1,1)$ | $(1,-1)$ | $(-1,1)$ | $(-1,-1)$ |

Here $s$ has determinant $-1$ and spinor @{term:def:spinor-norm/norm} $[-\beta(e-f,e-f)/2]=[1]=1$ because $(e-f)^2=-2$, and $-\id_U$ has determinant $(-1)^2=1$ and spinor @{term:def:spinor-norm/norm} $[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm, $U$ having @{term:def:maximal-positive-definite-subspace/positive-index} one. Hence $E_U=\ker\rho_U\intersect\ker\det\intersect\ker\spinornorm_\bR=\theset{\id}$.

A @{term:def:injective-map/fibre} on which both counts are one. The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $U$ are $\pm e,\pm f$, so the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines are $\bZ e$ and $\bZ f$, and $\Orth(U)\cdot\bZ e=\theset{\bZ e,\bZ f}$. Take $x\definedas\bZ e$, an unoriented line; its datum is $D(x)=\generators{[e/\divisibility_U(e)]}=0$, and the @{term:def:injective-map/fibre} over $0$ is the whole two-point @{term:def:group-orbit/orbit}. Take $\Gamma\definedas\Orth(U)$ and $\Gamma_1\definedas\generators{s}$. Then $F=\Stab_Q(0)=1$, $A=\rho_U^{-1}(F)=\Orth(U)$, $A_1=\Gamma_1\intersect A=\generators{s}$, $B=\Stab_A(x)=\theset{\id,-\id_U}$ and $K=\Orth(U)$, and $\ker\rho_U=\Orth(U)\nsubseteq\generators{s}=\Gamma_1$, so the sufficient condition of @thm:joint-double-coset(3) fails. Nevertheless the joint family is $A_1\backslash A/B$, and $A_1\,\id\,B=\theset{\id,s}\theset{\id,-\id_U}=A$ is a single double coset, while the discriminant family is $A_1K\backslash A/B=A\backslash A/B$, also a single double coset: both counts are one, and $s$ exchanges the two lines. The fixed-fibre criterion of @thm:joint-double-coset(4) is satisfied here: $B=\theset{\id,-\id_U}$ is central in $A$, and $A_1B=\theset{\id,s}\theset{\id,-\id_U}=A$, so $K=\Orth(U)\subseteq A_1\qty(aBa^{-1})$ for every $a\in A$. What makes the counts agree is the @{term:def:group-orbit/stabilizer} and not the @{term:def:kernel-cokernel}: the sign that $\Gamma_1$ omits is supplied by $-\id_U\in B$, which is spinor-negative. A sufficient condition that holds at every @{term:def:injective-map/fibre} is thus not a necessary condition for the equality of one pair of @{term:def:group-orbit/orbit} sets.

The @{term:def:group/groups} are not isomorphic [even]{.other-sense} when the @{term:def:kernel-cokernel} is contained. Take now $\Gamma=\Gamma_1=\Orth(U)$. Then $\ker\rho_U=\Orth(U)\subseteq\Gamma_1$, so the sufficient condition of @thm:joint-double-coset(3) holds and the two counts agree once more; but $J_D=\kappa_{U,q}\qty(\Orth(U))=\theset{\id}\times\Sigma_{\Orth(U)}(\kappa)=\theset{\id}\times\theset{\pm1}^2$ has four elements while $F=1$: the equality is between subgroups of the product $\Orth(A_{U,q})\times\theset{\pm1}^2$, in which the sign @{term:def:group/group} $\Sigma_{\Orth(U)}(\kappa)=\theset{\pm1}^2$ occupies the second factor. So the projection $J_D\to F$ has all of $J_D$ as its @{term:def:kernel-cokernel}, and $J_D$ is not isomorphic to $F$; the identification is $J_D/\Sigma\cong F=1$, that quotient being taken in the same product, after which the double-coset sets agree.
:::

::: {.lemma #lem:sign-kernel-orbits title="The orbits of the kernel of a sign character on a transitive orbit"}

Let a @{term:def:group/group} $A$ act transitively on a nonempty set $\Omega$, let $x\in\Omega$, put $B\definedas\Stab_A(x)$, and let $\chi\colon A\to\theset{\pm1}$ be a homomorphism with @{term:def:kernel-cokernel} $A^+\definedas\ker\chi$.
Then the number of $A^+$-orbits in $\Omega$ is
$$ [\chi(A):\chi(B)], $$
a divisor of $2$, and it is $2$ exactly when $\chi$ is onto and $\chi(B)=\theset{1}$, that is exactly when $\chi(A)=\theset{\pm1}$ and $B\subseteq A^+$; when $\chi(A)=\theset{1}$ there is one @{term:def:group-orbit/orbit}.
The formula is computed at the @{term:def:group-orbit/stabilizer} in the @{term:def:group/group} that acts: for any subgroup $A'\leq A$, put $A'^+=A'\cap\ker\chi$. On each $A'$-orbit $\Omega'=A'x'\subseteq\Omega$, the number of $A'^+$-orbits is $[\chi(A'):\chi(\Stab_{A'}(x'))]$, and this is not $[\chi(A):\chi(\Stab_A(x'))]$ in general (@ex:sign-sensitive-splitting-u2).
:::

::: {.proof}

The @{term:def:group-orbit/orbit} map $a\mapsto ax$ identifies $\Omega$ with $A/B$, and the $A^+$-orbits in $\Omega$ with the double cosets $A^+\backslash A/B$.
Since $A^+=\ker\chi$ is normal in $A$, the rule $A^+aB\mapsto\chi(a)\chi(B)$ is a well-defined map onto the coset set $\chi(A)/\chi(B)$: if $a'=uab$ with $u\in A^+$ and $b\in B$, then $\chi(a')\chi(B)=\chi(a)\chi(b)\chi(B)=\chi(a)\chi(B)$.
It is @{term:def:injective-map/injective}: if $\chi(a')\chi(B)=\chi(a)\chi(B)$, then $\chi(a'^{-1}a)\in\chi(B)$, say $\chi(a'^{-1}a)=\chi(b)$ with $b\in B$, and $u\definedas a'^{-1}ab^{-1}$ has $\chi(u)=1$, so $u\in A^+$ and $a'=ab^{-1}u^{-1}=(ab^{-1}u^{-1}ba^{-1})ab^{-1}\in A^+aB$ by normality.
It is surjective because $\chi(A)$ is the @{term:def:codomain-of-a-map/image} of $A$.
The cardinality of $\chi(A)/\chi(B)$ is $[\chi(A):\chi(B)]$, where $\chi(B)\leq\chi(A)\leq\theset{\pm1}$, and $\chi(B)=\theset{1}$ exactly when $B\subseteq\ker\chi=A^+$.
:::

::: {.corollary #cor:sign-sensitive-splitting title="Sign-sensitive splitting of a full orbit and of a fixed-datum fibre"}

Let $L$ be @{term:def:even-lattice/even}, let $\Gamma\leq\Orth(L)$ contain $\ker\rho_{L,q}$, and let $\beta$ be a character of $\theset{\pm1}^2$ with $\chi\definedas\beta\circ\epsilon$ surjective on $\Gamma$; put
$$ \Gamma_1\definedas\ker\chi=\theset{g\in\Gamma\st\beta(\epsilon(g))=1}, $$
of @{term:def:index} two in $\Gamma$.

1. A full @{term:def:group-orbit/orbit}. Let $x$ be an object of @sec-descent-fibre and $\mathcal O=\Gamma x'\subseteq\Orth(L)\cdot x$ a $\Gamma$-orbit. Then $\mathcal O$ is the union of $[\chi(\Gamma):\chi(\Stab_\Gamma(x'))]$ @{term:def:group-orbit/orbits} of $\Gamma_1$, that is of two exactly when $\Stab_\Gamma(x')\subseteq\Gamma_1$ and of one otherwise. Consequently the $\Gamma_1$-orbits in $\Orth(L)\cdot x$ number
$$ \#\theset{\Gamma\text{-orbits in }\Orth(L)\cdot x}+\#\theset{\mathcal O\subseteq\Orth(L)\cdot x:\ \Stab_\Gamma(x_{\mathcal O})\subseteq\Gamma_1}. $$
Equivalently, the splitting occurs exactly when no element of $\Stab_\Gamma(x')$ has $\chi=-1$; and because $\chi$ factors through the two sign coordinates of $\kappa_{L,q}$ via $\beta$, that test is decided on the finite @{term:def:group/group} $\kappa_{L,q}\qty(\Stab_\Gamma(x'))$.

2. A fixed-datum @{term:def:injective-map/fibre}. Let $D$ be a datum of @sec-descent-fibre with nonempty @{term:def:injective-map/fibre} $\mathcal F_{\mathcal X}(D)=\theset{y\in\mathcal X:\ D(y)=D}$, and put
$$ \Gamma_D\definedas\Gamma\intersect\rho_{L,q}^{-1}\qty(\Stab_Q(D)),\qquad \Gamma_D^+\definedas\Gamma_D\intersect\Gamma_1=\Gamma_D\intersect\ker\chi . $$
The full @{term:def:group/group} $\Gamma$ @{term:def:group-orbit/preserves} this @{term:def:injective-map/fibre} exactly when $\rho_{L,q}(\Gamma)\subseteq\Stab_Q(D)$, that is exactly when $\Gamma_D=\Gamma$; in general $g\in\Gamma$ carries the @{term:def:injective-map/fibre} to the @{term:def:injective-map/fibre} over $\rho_{L,q}(g)D$ and $\Gamma$ does not act on this one. The @{term:def:group/group} that acts on it is $\Gamma_D$ (@thm:descent-double-coset), and each $\Gamma_D$-orbit $\mathcal O$ in it [splits]{.other-sense} into
$$ [\chi(\Gamma_D):\chi(\Stab_{\Gamma_D}(x_{\mathcal O}))] $$
@{term:def:group-orbit/orbits} of $\Gamma_D^+$, an @{term:def:index} computed at $\Gamma_D$ and not at $\Gamma$. Writing $R_D$ for representatives of the $\Gamma_D$-orbits in the @{term:def:injective-map/fibre}, the count is
$ \#\qty(\Gamma_D^+\backslash\mathcal F_{\mathcal X}(D))
=\sum_{y\in R_D}[\chi(\Gamma_D):\chi(\Stab_{\Gamma_D}(y))]
=|R_D|+\#\theset{y\in R_D:\chi(\Gamma_D)=\theset{\pm1},\ \chi(\Stab_{\Gamma_D}(y))=\theset{1}}. $
If $\chi(\Gamma_D)=\theset{1}$ then the second term is zero, not $|R_D|$. When $\Gamma_D=\Gamma$ this is the count for the pair $(\Gamma,\Gamma_1)$ on that @{term:def:injective-map/fibre}.

3. **The two indices differ.** The @{term:def:index} of item 2 can be one while the @{term:def:index} of item 1 at the same object is two: @ex:sign-sensitive-splitting-u2 is such a @{term:def:injective-map/fibre}, with $L=U(2)$, $\chi=\det$ and $\Gamma=\Orth(L)$. What decides a @{term:def:injective-map/fibre} is the pair $(\Gamma_D,\Gamma_D^+)$: $\chi$ may be trivial on $\Gamma_D$ and nontrivial on $\Gamma$, and the sign that $\Gamma$ attains outside $\Gamma_D$ is then attained on the other @{term:def:injective-map/fibres}.

4. The spinor case, and which @{term:def:kernel-cokernel} does what. For the second-factor character $\beta(d,s)=s$ one has $\Gamma_1=\Gamma\intersect\ker\spinornorm_\bR$; item 1 is then the first paragraph of @prop:descent-spinor-fibre and item 2 its second paragraph. Under the hypothesis of this corollary $\ker\rho_{L,q}\subseteq\Gamma_D$, since $\ker\rho_{L,q}\subseteq\Gamma$ and $\ker\rho_{L,q}\subseteq\rho_{L,q}^{-1}\qty(\Stab_Q(D))$; so @thm:descent-double-coset at $\Gamma_D$ computes the $\Gamma_D$-orbits of item 2. The @{term:def:group/group} $\Gamma_D^+$ need not contain $\ker\rho_{L,q}$, but it does contain $E_L=\ker\rho_{L,q}\intersect\ker\det\intersect\ker\spinornorm_\bR$, because $E_L\subseteq\ker\epsilon$ and $\beta$ is a character; so the $\Gamma_D^+$-orbits of item 2 are the double cosets $J_1\backslash J_D/J_x$ of @thm:joint-double-coset(1) at the pair $(\Gamma_D,\Gamma_D^+)$, whose hypothesis $E_L\subseteq\Gamma_D^+$ is thus automatic here.
:::

::: {.proof}

Item 1 is @lem:sign-kernel-orbits applied to the @{term:def:group/group} $\Gamma$ acting transitively on the @{term:def:group-orbit/orbit} $\Gamma x'$, and the displayed sum is the sum of the indices over the $\Gamma$-orbits, each summand being $1$ or $2$ because $\chi$ takes values in $\theset{\pm1}$.

Item 2 is the same lemma applied to $\Gamma_D$ acting transitively on each $\Gamma_D$-orbit in the @{term:def:injective-map/fibre}. The whole @{term:def:injective-map/fibre}, not each of its $\Gamma_D$-orbits, is a single @{term:def:group-orbit/orbit} of $\rho_{L,q}^{-1}\qty(\Stab_Q(D))$ by @thm:descent-double-coset. The splitting is computed at $\Gamma_D$ because that is the @{term:def:group/group} whose @{term:def:group-orbit/orbits} are being [split]{.other-sense}, and $\Gamma_D^+=\ker\qty(\chi|_{\Gamma_D})$. Summing over $R_D$ gives the displayed identity: a summand is two precisely when the restricted character is surjective and its restriction to the point @{term:def:group-orbit/stabilizer} is trivial; otherwise it is one.

For the fibre-preservation assertion: by @lem:descent-subobject-data the datum is equivariant, $D(gy)=\rho_{L,q}(g)D(y)$ for $g\in\Orth(L)$, so $g$ carries the @{term:def:injective-map/fibre} over $D$ onto the @{term:def:injective-map/fibre} over $\rho_{L,q}(g)D$. It @{term:def:group-orbit/preserves} the @{term:def:injective-map/fibre} exactly when $\rho_{L,q}(g)D=D$ for every $g\in\Gamma$, that is when $\rho_{L,q}(\Gamma)\subseteq\Stab_Q(D)$, which by the definition of $\Gamma_D$ is the condition $\Gamma_D=\Gamma$.

Item 3 is @ex:sign-sensitive-splitting-u2. Item 4: the description of $\Gamma_1$ is the definition of $\chi$; the reduction of the fixed-fibre double cosets is the second paragraph of @prop:descent-spinor-fibre, whose @{term:def:kernel-cokernel} hypothesis is stated there; $\ker\rho_{L,q}\subseteq\Gamma_D$ because both containments displayed hold; and $E_L\subseteq\Gamma_D^+$ because every element of $E_L$ has $\epsilon=(1,1)$, on which $\beta$ is $1$.
:::

::: {.example #ex:sign-sensitive-splitting-u2 title="A fibre whose global index is two and whose restricted index is one: $L=U(2)$"}

Let $L=U(2)=\bZ e\oplus\bZ f$ with $\beta(e,f)=2$, so that $L$ is @{term:def:even-lattice/even}, of @{term:def:rank-of-free-module/rank} two and @{term:def:signature} $(1,1)$.
For $x=\tfrac a2e+\tfrac b2f$ one has $(x,e)=b$ and $(x,f)=a$, so $L^\sharp=\bZ\qty(\tfrac e2)\oplus\bZ\qty(\tfrac f2)$ and $A_L=(\bZ/2)^2$.
With the quadratic form of @def:discriminant,
$$ q_L\qty(\tfrac a2e+\tfrac b2f)=ab\bmod2\bZ,\qquad b_L\qty(\tfrac e2,\tfrac f2)=\tfrac12 , $$
so $q_L([e/2])=q_L([f/2])=0$ and $q_L([(e+f)/2])=1$; the @{term:def:descent-class/isotropic-classes} are $0$, $[e/2]$ and $[f/2]$.
The @{term:def:isotropic-subspace/isotropic-vectors} of $L_\bQ$ satisfy $(ae+bf)^2=4ab=0$, so the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} are $\pm e,\pm f$ and the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines are $\bZ e$ and $\bZ f$; and $(e,L)=(f,L)=2\bZ$, so
$$ D(\bZ e)=\generators{[e/2]}\ \neq\ \generators{[f/2]}=D(\bZ f), $$
two different subgroups of order two, each equal to its own negative because $A_L$ has @{term:def:exponent-of-abelian-group/exponent} two.

1. $\Orth(L)=\theset{\pm\id,\pm\sigma}$ for the swap $\sigma$ of $e$ and $f$. An isometry has a matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ with $2(ax+by)(cx+dy)=2xy$ for all $x,y$, that is $ac=bd=0$ and $ad+bc=1$; if $a=0$ then $bc=1$ and $d=0$, while if $a\neq0$ then $c=0$, $ad=1$ and $b=0$.
2. $\rho_{L,q}(\sigma)$ is the swap of $[e/2]$ and $[f/2]$, and $\rho_{L,q}(-\id)=\id$ because $A_L$ has [exponent]{.other-sense} two; so $\ker\rho_{L,q}=\theset{\pm\id}$ and $Q=\rho_{L,q}\qty(\Orth(L))=\Orth(A_{L,q})=\theset{\id,\text{swap}}$.
3. Take $\Gamma\definedas\Orth(L)$ and $\beta(d,s)\definedas d$, so that $\chi=\det$ and $\Gamma_1=\ker\det=\theset{\pm\id}$ is of @{term:def:index} two in $\Gamma$. The full @{term:def:group-orbit/orbit} of $x=\bZ e$ is $\mathcal X=\theset{\bZ e,\bZ f}$, and $\Stab_\Gamma(x)=\theset{\pm\id}=\Gamma_1$. By @lem:sign-kernel-orbits the $\Gamma_1$-orbits in $\mathcal X$ number $[\theset{\pm1}:\det(\theset{\pm\id})]=2$: each of the two lines is fixed by $\pm\id$.
4. The @{term:def:injective-map/fibre} over $D\definedas D(\bZ e)$ is $\mathcal F_{\mathcal X}(D)=\theset{\bZ e}$, a single point: $\sigma$ carries $x$ to $\bZ f$ and $\generators{[e/2]}$ to $\generators{[f/2]}\neq D$, so $\Stab_Q(D)=1$ and
$$ \Gamma_D=\Gamma\intersect\rho_{L,q}^{-1}\qty(\Stab_Q(D))=\ker\rho_{L,q}=\theset{\pm\id},\qquad \Gamma_D^+=\Gamma_D\intersect\Gamma_1=\Gamma_D . $$
The determinant of $-1$ in @{term:def:rank-of-free-module/rank} two is $+1$, so $\chi$ is trivial on $\Gamma_D$ and the @{term:def:index} of @cor:sign-sensitive-splitting(2) is $[\theset{1}:\theset{1}]=1$: the @{term:def:injective-map/fibre} does not [split]{.other-sense}, although the full @{term:def:group-orbit/orbit} does. In the sum of that corollary $R_D=\theset{\bZ e}$ and the second term is zero, since the restricted character is not surjective.
5. **The two counts are not interchangeable.** The $\Gamma_1$-orbits in the @{term:def:injective-map/fibre} number one, while no $\Gamma$-orbit is contained in the @{term:def:injective-map/fibre}, since $\Gamma\cdot\bZ e=\mathcal X$ and $\bZ f\notin\mathcal F_{\mathcal X}(D)$; so the number of $\Gamma_1$-orbits in a fixed @{term:def:injective-map/fibre} is not the number of $\Gamma$-orbits in that @{term:def:injective-map/fibre} plus a splitting term, and the two numbers are attached to different @{term:def:group/groups}. The pair $(\Gamma,\Gamma_D)$ also separates the two questions "is the datum fixed?" and "is the sign attained?": $\chi$ is trivial on $\Gamma_D$, the @{term:def:group-orbit/stabilizer} in $\Gamma$ of the datum, and nontrivial at $\sigma$, which moves that datum to $\generators{[f/2]}$.
:::

::: {.remark #rmk:descent-fibre-scope title="Which group acts: a full orbit, and one datum fibre"}

Two quotients occur on this page and they are taken at different @{term:def:group/groups}. A full @{term:def:group-orbit/orbit} is $\Orth(L)/\Stab_{\Orth(L)}(x)$; its $\Gamma$-orbit set is the double coset set $\Gamma\backslash\Orth(L)/\Stab_{\Orth(L)}(x)$, and the @{term:def:mm-integral-spinor-data} is divided out of the left subgroup only when it is contained in it (@cor:descent-full-orbit-double-coset). A @{term:def:injective-map/fibre} over one datum is $\mathcal G_D/\Stab_{\mathcal G_D}(x)$ for $\mathcal G_D=\rho_{L,q}^{-1}\qty(\Stab_Q(D))$, and the subgroup of $\Gamma$ that acts on that @{term:def:injective-map/fibre} is $\Gamma_D=\Gamma\intersect\mathcal G_D$: a $\Gamma$-orbit meets the @{term:def:injective-map/fibre} in a $\Gamma_D$-orbit or in nothing, so a statement about the @{term:def:group-orbit/orbits} of $\Gamma$ *in* a @{term:def:injective-map/fibre} is a statement about $\Gamma_D$, and the sign refinement of such a statement is taken at $\Gamma_D^+$ (@cor:sign-sensitive-splitting(2), @ex:sign-sensitive-splitting-u2). Under the equivariant map to finite data the @{term:def:injective-map/fibre} is transported to one datum representative, the @{term:def:group-orbit/stabilizer} $F=\Stab_Q(D)$ of that datum is what acts there (@thm:descent-double-coset), and the forgetting maps of @lem:flag-datum-compatibility commute with this reduction, which is what @prop:flag-incidence-bijection and @prop:line-plane-incidence use.
:::

::: {.example #ex:joint-character-sign-witness title="Signs in the discriminant kernel of $U\perp A_1\perp A_1$"}

Let $L=\generators{e,f,a,b}$ with $\beta(e,f)=1$, $\beta(a,a)=\beta(b,b)=-2$ and all other pairings zero, so $L\cong U\perp A_1\perp A_1$ is @{term:def:even-lattice/even} of @{term:def:rank-of-free-module/rank} $4$, determinant $-4$ and @{term:def:signature} $(1,3)$, and $L^\sharp=\generators{e,f,a/2,b/2}$ with $A_L=(\bZ/2)^2$ generated by the classes $\bar a=[a/2]$ and $\bar b=[b/2]$.

**The refinement is not the bilinear form.** One has $q_L(\bar a)=q_L(\bar b)=-1/2$ and $q_L(\bar a+\bar b)=-1$ in $\bQ/2\bZ$, while $b_L(\bar a,\bar a)=b_L(\bar b,\bar b)=1/2$ and $b_L(\bar a,\bar b)=0$. Here $\Orth(A_{L,q})=\theset{\id,\bar\tau}$ for the swap $\bar\tau$ of $\bar a$ and $\bar b$, and $\Orth(A_L)$ is the same two-element @{term:def:group/group}, the bilinear form of this @{term:def:lattice/lattice} being @{term:def:polarization/nondegenerate}. The two @{term:def:group/groups} separate on the smaller @{term:def:lattice/lattice} $L'=\generators{2}\perp\generators{-2}$, where $A_{L'}=(\bZ/2)^2$ with $q_{L'}(x)=(x_1-x_2)/2$: the swap is a bilinear isometry with $q_{L'}\circ\text{swap}=-q_{L'}\neq q_{L'}$, so $\Orth(A_{L'})=\theset{\id,\text{swap}}$ is of order $2$ and $\Orth(A_{L',q})=\theset{\id}$. A count stated in $\Orth(A_L)$ rather than in $\Orth(A_{L,q})$ therefore admits a @{term:def:graph-character/graph-character} that no isometry realizes, which is why @def:joint-character and @thm:joint-double-coset state the refinement throughout.

**The signs.** Let $\sigma\definedas-\id_U$, fixing $a,b$ and negating $e,f$; let $s_a$ be the @{term:def:reflection-in-a-vector/reflection} of @def:spinor-norm in $a$; let $\tau\definedas s_{a-b}$, which interchanges $a$ and $b$ and fixes $e,f$; and put $\tau'\definedas\sigma\tau$. Then

| isometry | $\det$ | $\spinornorm_\bR$ | $\rho_{L,q}$ |
| --- | --- | --- | --- |
| $s_a$ | $-1$ | $+1$ | $\id$ |
| $\sigma=-\id_U$ | $+1$ | $-1$ | $\id$ |
| $\tau=s_{a-b}$ | $-1$ | $+1$ | $\bar\tau$ |
| $\tau'=\sigma\tau$ | $-1$ | $-1$ | $\bar\tau$ |

The @{term:def:reflection-in-a-vector/reflections} $s_a$ and $s_{a-b}$ are in vectors of square $-2$ and $-4$, so their spinor @{term:def:spinor-norm/norms} are $[-(-2)/2]=[1]$ and $[-(-4)/2]=[2]$, and each has determinant $-1$; $\sigma$ has determinant $(-1)^2=1$ and spinor @{term:def:spinor-norm/norm} $[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm, since $U$ has @{term:def:maximal-positive-definite-subspace/positive-index} one and @lem:split-isometry-spinor-norm disposes of the other summands; $\tau'$ is the product of the commuting isometries $\sigma$ and $\tau$, so its two signs multiply. On the discriminant, $\sigma$ fixes $a/2$ and $b/2$, $s_a$ negates $a/2$ and fixes $b/2$, since $\beta(a,b)=0$, so it fixes both classes, that of $a/2$ because it is its own negative, and $\tau$ interchanges $a/2$ and $b/2$; hence $\rho_{L,q}(\sigma)=\rho_{L,q}(s_a)=\id$ and $\rho_{L,q}(\tau)=\rho_{L,q}(\tau')=\bar\tau\neq\id$. Moreover $\rho_{L,q}(\Orth(L))=\Orth(A_{L,q})$, since $\tau$ realizes the only nontrivial class.

Both $\sigma$ and $s_a$ therefore lie in the @{term:def:mm-integral-spinor-data} of $\Orth(L)$, and
$$
\Sigma_{\Orth(L)}(\kappa)=\theset{\pm1}^2:
$$
the element $(-1,1)$ is $s_a$, the element $(1,-1)$ is $\sigma$, the element $(-1,-1)$ is $s_a\sigma$, and $(1,1)$ is $\id$. This is the last case of @thm:kernel-sign-image(2): the two signs are independent on the @{term:def:mm-integral-spinor-data}.

**The Schreier data.** Put $M\definedas\generators{e,f/2,a,b}$, so $L\subseteq M$, $M/L\cong\bZ/2$ and $e_1=2$; and $L^\sharp\intersect M=L$, so $L^\sharp/(L^\sharp\intersect M)\cong A_L\cong(\bZ/2)^2$ and $e_2=2$ in the notation of @def:stabilizer-congruence-data. The multiples of $\exp(M/2L)=4$ are the admissible moduli; take $m=4$, so $4M\subseteq 2L=e_2L$. Let $G\definedas\generators{g,\tau,\tau'}\cong(\bZ/2)^3$ with $g(e)=f/2$, $g(f)=2e$, $g(a)=a$ and $g(b)=b$. Each of $g,\tau,\tau'$ @{term:def:group-orbit/preserves} $M$, and $g=s_{2e-f}$ is a @{term:def:reflection-in-a-vector/reflection} in a vector of square $-4$, so $\det g=-1$ and $\spinornorm_\bR(g)=+1$; and $g\notin\Orth(L)$, since $g(e)=f/2\notin L$, so $\rho_L(g)$ is undefined while these two signs are defined.

The @{term:def:group-orbit/orbit} of $\bar L_4$ in $M/4M$ is $\Sigma_4=\theset{p_0,p_1}$ with $p_0=\bar L_4$ and $p_1=\overline{gL}_4\neq p_0$: an element of $gL$ has $e$-coordinate divisible by $2$, an element of $4M$ has $e$-coordinate divisible by $4$, and $e$ has $e$-coordinate $1$, so no $v\in gL$ and $w\in M$ satisfy $v+4w=e$ and $\bar e\in\bar L_4$ is not in $\overline{gL}_4$. Take $t_{p_0}=\id$ and $t_{p_1}=g$. The Schreier generators are

| | $p_0$ | $p_1$ |
| --- | --- | --- |
| $s=g$ | $\id$ | $\id$ |
| $s=\tau$ | $\tau$ | $\tau$ |
| $s=\tau'$ | $\tau'$ | $\tau'$ |

the entries in the column $p_1$ using $g\tau=\tau g$ and $g\tau'=\tau'g$, both of which hold because $g$ fixes $a$ and $b$ and $\sigma$ is central. Hence $\Stab_G(L)=\generators{\tau,\tau'}$ is exactly the @{term:def:group/group} generated by the Schreier generators, which is @thm:schreier-joint-image(2) at these data. For the Schreier generator $k_{\tau,p_1}=g^{-1}\tau g$ the discriminant entry of @thm:schreier-joint-image(1) is the composite $\alpha_g(L)^{-1}\circ\alpha_\tau(gL)\circ\alpha_g(L)$: the two outer factors act as the identity on the classes $[a/2]$ and $[b/2]$ because $g$ fixes $a$ and $b$, and $\alpha_\tau(gL)$ interchanges them, so the composite is $\bar\tau$, as the table says.

**The verdict.** $\kappa_L\qty(\Stab_G(L))=\theset{(1,1,1),(\bar\tau,-1,1),(\bar\tau,-1,-1),(1,1,-1)}$, and the @{term:def:mm-integral-spinor-data} of the @{term:def:group-orbit/stabilizer} is $K_{\Stab_G(L)}=\theset{\id,\tau\tau'=\sigma}$ with
$$
\Sigma_{\Stab_G(L)}(\kappa)=\generators{(1,-1)}\cong\bZ/2.
$$
The joint @{term:def:codomain-of-a-map/image} here is not the product of its two projections: its projection to the discriminant is $\theset{\id,\bar\tau}$, of order $2$, and its projection to the signs is all of $\theset{\pm1}^2$, whereas the joint @{term:def:codomain-of-a-map/image} has four elements rather than eight. On this @{term:def:group-orbit/stabilizer} the determinant is a function of the @{term:def:lattice-discriminant-class/discriminant-class}, taking $-1$ on the two elements with $\rho_{L,q}\neq\id$, while the spinor sign takes both values on each of the two @{term:def:injective-map/fibres}, so the determinant is a function of the @{term:def:lattice-discriminant-class/discriminant-class} and the spinor sign is not. Both signs are @{term:def:graph-character/graph-characters} of the congruence data at this modulus, the @{term:def:group-orbit/stabilizer}'s congruence @{term:def:kernel-cokernel} $N_4$ being trivial as the next paragraph records, so what fails here is the factorization of the spinor sign through the discriminant @{term:def:codomain-of-a-map/image} $\rho_{L,q}$, and not its factorization through $\pi_4$. The witness is a product: no element of the chosen generating set $S=\theset{g,\tau,\tau'}$ lies in $K_{\Stab_G(L)}$ — $g$ is not @{term:def:even-lattice/even} integral, and $\rho_{L,q}(\tau)=\rho_{L,q}(\tau')=\bar\tau$ — and the only Schreier generators with trivial discriminant part are $k_{g,p_0}=k_{g,p_1}=\id$, which have the trivial sign; yet $\tau\tau'=\sigma$ lies in the @{term:def:kernel-cokernel} with spinor sign $-1$. This is the phenomenon of @thm:kernel-sign-image(3): the two Schreier generators $\tau$ and $\tau'$ have $\rho_{L,q}(\tau)=\rho_{L,q}(\tau')^{-1}=\bar\tau\neq\id$, with equal determinants and opposite spinor @{term:def:spinor-norm/norms}, so their product is a @{term:def:kernel-cokernel} witness with neither factor in the @{term:def:kernel-cokernel}, while a search over the chosen generating set or over the individual Schreier generators returns none.

The joint coset formula does not apply to a subgroup of this @{term:def:group-orbit/stabilizer}. Let $h\definedas s_{e-f}s_a$. The @{term:def:reflection-in-a-vector/reflection} $s_{e-f}$ interchanges $e$ and $f$ and fixes $a$ and $b$, while $s_a$ negates $a$ and fixes $e,f,b$; so $h$ interchanges $e$ and $f$, negates $a$ and fixes $b$, has $\rho_{L,q}(h)=\id$ because it negates $a/2$, a class equal to its own negative, and fixes $b/2$, and has $\det h=(-1)(-1)=1$ and $\spinornorm_\bR(h)=[1][1]=1$. Hence $h\in E_L$. On the other hand every element of $\Stab_G(L)=\theset{\id,\tau,\tau',\sigma}$ acts on $U=\generators{e,f}$ as $\pm\id_U$, whereas $h$ acts there as the @{term:def:reflection-in-a-vector/reflection} $s_{e-f}$; so $h\notin\Stab_G(L)$, and $E_L\nsubseteq\Gamma_1$ for every subgroup $\Gamma_1\leq\Stab_G(L)$. The hypothesis $E_L\subseteq\Gamma_1$ of @thm:joint-double-coset therefore fails for a sign-refined subgroup of this @{term:def:group-orbit/stabilizer}, and the joint double-coset formula is not available there. What the data above establish is the joint @{term:def:codomain-of-a-map/image}, its two projections, the sign @{term:def:group/group} $\Sigma_{\Stab_G(L)}(\kappa)=\generators{(1,-1)}$ of the @{term:def:mm-integral-spinor-data}, and the product witness. To invoke the theorem one takes a @{term:def:group/group} containing $\ker\rho_{L,q}$, for instance $\Gamma=\Orth(L)$, with the sign cutout $\Gamma_1=\Gamma\intersect\ker\beta$ of a character $\beta$ vanishing on $\Sigma_\Gamma(\kappa)$; for the spinor refinement $\Gamma_1=\Orth^+(L)$ at this @{term:def:lattice/lattice} the hypothesis $E_L\subseteq\Orth^+(L)$ holds, the discriminant formula there counts the @{term:def:group-orbit/orbits} of the larger @{term:def:group/group} $A_1K$ because $\ker\rho_{L,q}\nsubseteq\Orth^+(L)$, and whether its count agrees at a given @{term:def:injective-map/fibre} is the fixed-fibre criterion of @thm:joint-double-coset(4).

**Reduction modulo $2L$.** At $M=L$ the rational generator $g$ does not act: $g(e)=f/2\notin L=M$, so the @{term:def:group/group} $G=\generators{g,\tau,\tau'}$ of the Schreier data above is not a subgroup of $\Orth(M)$ and $\pi_2$ is not defined on it. Take instead $\widehat G\definedas\generators{\tau,\tau',s_a}\leq\Orth(L)$, which contains $\sigma=\tau'\tau$ and @{term:def:group-orbit/preserves} $M=L$. Then $e_2=\exp(A_L)=2$, so $m=2$ is admissible, and $N_2=\bar K_2\intersect\Stab_{\widehat G}(L)=\generators{s_a,s_b,\sigma}\cong(\bZ/2)^3$, where $s_b=\tau s_a\tau^{-1}$ negates $b$ and fixes the other @{term:def:based-module} vectors. Indeed, $\widehat G$ is the direct product of $\generators{\sigma}$ with the signed permutation @{term:def:group/group} $\generators{s_a,s_b,\tau}$ on $\bZ a\oplus\bZ b$: the two sign changes commute, and the swap conjugates one to the other. Reduction modulo $2L$ kills all three sign changes but detects the permutation of $a,b$, so its @{term:def:kernel-cokernel} is exactly the displayed subgroup. The three @{term:def:endomorphism-monoid/involutions} in the @{term:def:kernel-cokernel} commute and act on independent summands, hence generate $(\bZ/2)^3$. On $N_2$ the determinant is $-1$ at $s_a$ and the spinor @{term:def:spinor-norm/norm} is $-1$ at $\sigma$, so *both* signs fail to be @{term:def:graph-character/graph-characters} of these data (@prop:joint-character-congruence(2)). At the original data $M$, $m=4$, $G=\generators{g,\tau,\tau'}$ the opposite happens: $N_4=1$, because $\tau-\id$ and $\tau'-\id$ both carry $a$ to $b-a\notin4M$, while $(\sigma-\id)(e)=-2e\notin4M$; these computations exclude every nonidentity element of $\Stab_G(L)=\theset{\id,\tau,\tau',\sigma}$ from $\bar K_4$, so *both* signs are @{term:def:graph-character/graph-characters} there. The failure recorded by the table above is of a different kind, namely that the spinor sign is not a function of the discriminant component $\rho_{L,q}$, the elements $\tau$ and $\tau'$ sharing the class $\bar\tau$ and carrying opposite spinor @{term:def:spinor-norm/norms}. Whether a sign factors through the congruence @{term:def:discriminant-rep/representation} and whether it factors through the discriminant @{term:def:codomain-of-a-map/image} are two distinct questions, and this @{term:def:lattice/lattice} separates their answers.
:::

::: {.remark #rmk:discriminant-form-descent title="Descent to the discriminant form"}

At the @{term:def:enriques-lattice} the sufficient condition of @thm:joint-double-coset(3) fails for the spinor refinement, although the hypothesis $E_L\subseteq\Gamma_1$ of the theorem itself does hold for the pair considered there. With $N=T_\En$ the element $\sigma_U=-\id_U\oplus\id_{U(2)}\oplus\id_{E_8(2)}$ is trivial modulo $2N$, hence lies in $\ker\rho_N$ by @cor:stabilizer-modulus at $m=2$, and has determinant $(-1)^2=1$ and spinor @{term:def:spinor-norm/norm} $-1$ (@prop:spinor-congruence-obstruction(2)); so $\Sigma_{\Orth(N)}(\kappa)$ contains $(1,-1)$ and the spinor sign is not a @{term:def:graph-character/graph-character} at $T_\En$. For a @{term:def:group/group} $\Gamma\leq\Orth(N)$ containing $\ker\rho_N$ — for instance $\Gamma_{\En,2}=\rho^{-1}(M)$ of @prop:sterk-group-identification(2) — the subgroup $\Gamma^+=\Gamma\intersect\Orth^+(N)$ therefore does not contain $\ker\rho_N$, and item 3 does not apply to the pair $(\Gamma,\Gamma^+)$. That pair does satisfy $E_N\subseteq\Gamma^+$, because $E_N\subseteq\ker\spinornorm_\bR$, so the joint formula of item 1 applies; and whether the [ordinary]{.other-sense} discriminant count coincides with it at a given @{term:def:injective-map/fibre} is decided by the fixed-fibre criterion of item 4, whose mechanism is the one of @prop:descent-spinor-fibre: the missing sign is supplied by a spinor-negative element in the @{term:def:group-orbit/stabilizer} of the point, and not by the congruence quotient.
:::

## Supporting lift theorems {#sec-descent-eichler}

::: {.proposition #prop:descent-eichler title="Eichler filling"}
Let $L\cong U\perp U_1\perp L_0$ be an @{term:def:even-lattice}, with $U_1$ a second @{term:def:hyperbolic-plane}. If $v,v'\in L$ are @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} with $v^*=v'^*$ in $A_L$, then there is $g\in\widetilde{\SO}^+(L)$ with $g(v)=v'$. Consequently, for every $\Gamma\leq\Orth(L)$ with $\widetilde{\SO}^+(L)\subseteq\Gamma$, and every attained @{term:def:descent-class} $c$, the @{term:def:injective-map/fibre} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} with @{term:def:descent-class} $c$ is a single @{term:def:group-orbit/orbit} of $\Gamma_c=\Gamma\cap\rho_{L,q}^{-1}(\Stab_Q(c))$. More generally the $\Gamma$-orbits are precisely the @{term:def:codomain-of-a-map/inverse-images} of $\rho_{L,q}(\Gamma)$-orbits on the attained classes. A fixed-class @{term:def:injective-map/fibre} is itself a $\Gamma$-orbit exactly when $\rho_{L,q}(\Gamma)$ fixes its class.
:::

::: {.proof}
Apply @thm:eichler-criterion, whose hypothesis of evenness is that of @def:descent-class and of this proposition, to $v_1=v$ and $v_2=v'$: both squares are $0$, and $v_1^*=v_2^*$ by hypothesis. The resulting @{term:conv:stable-subgroup/stable} special isometry belongs to $\Gamma_c$ and carries any two vectors of the @{term:def:injective-map/fibre} to one another. The equivariance of the @{term:def:descent-class} shows that $\Gamma_c$ @{term:def:group-orbit/preserves} the @{term:def:injective-map/fibre}. If two attained classes are related by $\rho_{L,q}(\gamma)$ with $\gamma\in\Gamma$, apply $\gamma$ to a vector of the first class and then the @{term:conv:stable-subgroup/stable} special @{term:def:group/group} in the second @{term:def:injective-map/fibre}. This proves the assertion about whole $\Gamma$-orbits and the fixed-class criterion.
:::
