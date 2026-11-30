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


A counting problem about primitive @{term:def:isotropic-subspace/isotropic-vectors} of an indefinite lattice is often attacked by passing to the discriminant group, where the set of classes is finite and the isometries act through the representation $\rho_{L,q}$.

## The mechanism {#sec-descent-mechanism}

::: {.definition #def:descent-class title="The descent class of a primitive vector" defines="descent class; $v^*$; isotropic class; $\mathcal C(L)$; isotropic-classes|isotropic classes"}

Let $L$ be an @{term:def:even-lattice/even} @{term:def:polarization/nondegenerate} lattice with discriminant @{term:def:group/group} $A_L=L^\sharp/L$ and discriminant form $q_L$.
For a nonzero $v\in L$ the divisibility $\divisibility_L(v)$ of @def:lattice-divisibility is a positive integer, and
$$
v^* \definedas \frac{v}{\divisibility_L(v)} \in A_L
$$
is its @{term:def:descent-class}.
Write
$$
\mathcal C(L) \definedas \theset{c \in A_L \st q_L(c) = 0}
$$
for the set of isotropic classes, the zero class included.
:::

::: {.lemma #lem:descent-well-defined title="The descent class is isotropic and equivariant"}

Let $v \in L^{\mathrm{prim}}[0]$ be a @{term:def:primitive-embedding/primitive} @{term:def:orthogonal-complement/isotropic} vector.
Then $q_L(v^*) = 0$, so $v^* \in \mathcal C(L)$; and for every $g \in \Orth(L)$ one has $(gv)^* = \rho_{L,q}(g)(v^*)$, where $\rho_{L,q}$ is the @{term:def:discriminant-rep/quadratic-discriminant-representation} of $\Orth(L)$ on $A_L$.
:::

::: {.proof}

$v$ primitive means $v/\divisibility_L(v) \in L^\sharp$, so $v^*$ is a class, and $q_L(v^*) = (v^*)^2 \bmod 2\bZ = v^2/\divisibility_L(v)^2 = 0$ because $v$ is isotropic.
An isometry preserves $\beta$, hence $\divisibility_L(gv) = \divisibility_L(v)$, and it passes to $A_L$ because it maps $L$ to $L$; so $(gv)^* = \rho_{L,q}(g)(v^*)$.
:::

Define the attained subset
$$ \mathcal C_{\mathrm{prim}}(L) \definedas \theset{[v/\divisibility_L(v)]\in\mathcal C(L)\st v\in L^{\mathrm{prim}}[0]}. $$
By @lem:descent-well-defined the invariant of a $\Gamma$-orbit, for $\Gamma\leq\Orth(L)$, is the $\rho_{L,q}(\Gamma)$-orbit of its class, not necessarily the class itself. The induced map from $\Gamma$-orbits of primitive @{term:def:isotropic-subspace/isotropic-vectors} onto $\rho_{L,q}(\Gamma)$-orbits in $\mathcal C_{\mathrm{prim}}(L)$ is surjective by the definition of the attained subset. For example, in $L=U\perp U\perp U(2)$, swapping the two @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors of the last summand is an integral isometry but interchanges their distinct divided classes.

## The integral orbit-fibre formula {#sec-descent-fibre}

For a primitive isotropic plane $P\subset L$, define its discriminant image intrinsically by
$$ D(P)\definedas\im\bigl((P_{\QQ}\cap L^\sharp)\to A_L\bigr). $$
For a flag $x=(X_1\subsetneq\cdots\subsetneq X_r)$ of primitive isotropic sublattices, put $D(x)=(D(X_1),\dots,D(X_r))$. Keep the actual objects and their stabilizers distinct:

- for a primitive isotropic **vector** $v$, $D(v)=[v/\divisibility_L(v)]$ is one class, with the point stabilizer $\Stab_Q(D(v))$;
- for an unoriented **line** $X=\ZZ v$, $D(X)=\langle[v/\divisibility_L(v)]\rangle$ is a cyclic subgroup. Its stabilizer contains the point stabilizer:
  $$ \Stab_Q(D(v))\leq\Stab_Q(D(X)). $$
  Outside the two-torsion case the larger group typically also contains automorphisms sending $D(v)$ to $-D(v)$; for example, when $A_L$ has an element of order three represented by $c$, multiplication by $-1$ stabilizes $\langle c\rangle$ but not $c$;
- for a plane, $D(P)$ is the isotropic subgroup displayed above and need not be cyclic;
- for a flag, $D(x)$ is the chain of those discriminant subgroups, again with the stabilizer of the chain.

::: {.lemma #lem:descent-subobject-data title="The subobject data are well defined and equivariant"}
For every @{term:def:primitive-embedding/primitive} @{term:def:orthogonal-complement/isotropic} sublattice $X\leq L$, the subgroup $D(X)$ is isotropic. If $X=\ZZ v$ is primitive, then
$$ X_\QQ\cap L^\sharp=\ZZ\cdot\frac{v}{\divisibility_L(v)},\qquad D(X)=\langle[v/\divisibility_L(v)]\rangle. $$
For every $g\in\Orth(L)$,
$$ D(gX)=\rho_{L,q}(g)(D(X)), $$
and consequently $D(gx)=\rho_{L,q}(g)(D(x))$ for each object type above.
:::

::: {.proof}
If $x\in X_\QQ\cap L^\sharp$, then $x\in X_\QQ$ and $X$ is totally isotropic, so $q_L(x)=0$; hence every class in the image is isotropic. For $X=\ZZ v$, an element $av\in L^\sharp$ is determined by the least positive denominator of $a$, namely $1/\divisibility_L(v)$, so the displayed intersection is the @{term:def:cyclic-module} generated by $v/\divisibility_L(v)$.

An isometry $g$ preserves $L^\sharp$ and carries $X_\QQ$ to $(gX)_\QQ$, so it carries the intersection to the corresponding intersection for $gX$. Passing to $A_L$ gives the displayed equivariance; for a flag it is applied term by term.
:::

::: {.theorem #thm:descent-double-coset title="The orbit fibre over one discriminant datum: the actual double cosets"}
Let $L$ be even (@def:even-bilinear-form) and @{term:def:polarization/nondegenerate}, and let $Q=\rho_{L,q}(\Orth(L))$. Fix an actual integral object $x$ of one of the kinds above—@{term:def:primitive-embedding/primitive} vector, unoriented line, plane, or flag—and let $D(x)$ be its matching finite datum: a class for a vector, a cyclic subgroup for a line, an @{term:def:orthogonal-complement/isotropic} subgroup for a plane, or a chain of isotropic subgroups for a flag. Choose the full integral @{term:def:group-orbit/orbit} $\mathcal X=\Orth(L)\cdot x$, and put $D=D(x)$. Put
$$ F=\Stab_Q(D),\qquad \mathcal G_D=\rho_{L,q}^{-1}(F). $$
If the orbit-fibre $\mathcal F_{\mathcal X}(D)=\{y\in\mathcal X:D(y)=D\}$ is nonempty, then $\mathcal G_D$ acts transitively on it. Thus $\mathcal F_{\mathcal X}(D)$ is the single orbit $\mathcal G_D\cdot x$, even when several integral objects of this fixed type have the same finite datum.

For $\Gamma\leq\Orth(L)$, put $\Gamma_D=\Gamma\cap\mathcal G_D$ and write $\mathcal G_D(x)=\Stab_{\mathcal G_D}(x)$. The $\Gamma_D$-orbits in this fibre are exactly
$$ (\Gamma\cap\mathcal G_D)\bigl\backslash\mathcal G_D\bigr/\mathcal G_D(x). $$
In particular, if $K=\ker\rho_{L,q}\subseteq\Gamma$, set $H=\rho_{L,q}(\Gamma)$ and $S=\rho_{L,q}(\Stab_{\Orth(L)}(x))$. The orbit count is
$$ (H\cap F)\bigl\backslash F\bigl/S. $$
For any translated datum $qD$ with $q\in Q$ and $\widetilde q\in\Orth(L)$ a lift of $q$, the fibre over $qD$ is $\widetilde q\,\mathcal F_{\mathcal X}(D)$ and, under the same @{term:def:kernel-cokernel} hypothesis, its $\Gamma_{qD}=\Gamma\cap\rho^{-1}(\Stab_Q(qD))$-orbits are
$$ (q^{-1}Hq\cap F)\bigl\backslash F\bigl/S. $$
:::

::: {.proof}
Let $y\in\mathcal F_{\mathcal X}(D)$. Since $\mathcal X$ is one $\Orth(L)$-orbit, some $g\in\Orth(L)$ satisfies $gx=y$. Equivariance gives $\rho_{L,q}(g)D=D$, hence $g\in\mathcal G_D$. Therefore $\mathcal G_D$ acts transitively on the fibre.

The full @{term:def:group/group} $\Gamma$ need not preserve the fibre over $D$. Its subgroup $\Gamma_D=\Gamma\cap\mathcal G_D$ does, and the transitive $\mathcal G_D$-action on that fibre has @{term:def:group-orbit/stabilizer} $\mathcal G_D(x)$. Thus the $\Gamma_D$-orbits are the displayed double cosets. If $K\subseteq\Gamma$, reduction modulo $K$ is faithful on these double cosets: the group $\mathcal G_D$ is $\rho^{-1}(F)$, $\Gamma\cap\mathcal G_D$ is $\rho^{-1}(H\cap F)$, and $\mathcal G_D(x)$ maps to $S$. Conjugation by $\widetilde q$ identifies the new fibre with the old one and replaces $H$ by $q^{-1}Hq$; the order of a double-coset family is therefore independent of the chosen representative and lift. To classify the orbits of the **full** $\Gamma$ on $\mathcal X$, take one datum from each $H$-orbit on the finite data attained by $\mathcal X$ and use the corresponding fibre-orbit sets.
:::

::: {.corollary #cor:descent-full-orbit-double-coset title="The full integral orbit is one finite double-coset set"}

Keep the notation of @thm:descent-double-coset and assume $K=\ker\rho_{L,q}\subseteq\Gamma$. Put
$$ H=\rho_{L,q}(\Gamma),\qquad S=\rho_{L,q}\bigl(\Stab_{\Orth(L)}(x)\bigr). $$
There is a bijection
$$ \Gamma\bigl\backslash\mathcal X\bigr.\ \longleftrightarrow\ H\bigl\backslash Q\bigr/S,\qquad
\Gamma\cdot gx\ \longmapsto\ H\rho_{L,q}(g)S . $$
This holds for each of the stated object types: a primitive vector, an unoriented line, a plane, or a flag. In particular, the right-hand side uses the image of the actual full integral stabilizer of $x$; no identification of that image with $F=\Stab_Q(D(x))$ is assumed.
:::

::: {.proof}
The map $g\mapsto gx$ identifies $\mathcal X$ with $\Orth(L)/\Stab_{\Orth(L)}(x)$, so its $\Gamma$-orbit set is $\Gamma\backslash\Orth(L)/\Stab_{\Orth(L)}(x)$. The normal subgroup $K$ is contained in the left subgroup $\Gamma$. Thus [@SH23, Lemma 3.6], with its normal subgroup $U=K$, its left subgroup $\Gamma$ and its right subgroup $\Stab_{\Orth(L)}(x)$, reduces these integral double cosets to $H\backslash Q/S$ without changing their index set. The displayed bijection is the resulting map on representatives. This argument uses no transitivity theorem on discriminant data and no Eichler criterion.
:::

::: {.corollary #cor:descent-finite-orbit-sum title="The sum over finite orbits"}
With $\mathcal X$ as above, let $\mathcal R$ be a set of representatives of the $H=\rho_{L,q}(\Gamma)$-orbits on the finite data attained by $\mathcal X$. If $K\subseteq\Gamma$, the total number of $\Gamma$-orbits in $\mathcal X$ is the sum over $D\in\mathcal R$ of the double-coset counts in @thm:descent-double-coset. No surjectivity assumption on $\rho_{L,q}(\Gamma)$ is used. Surjectivity of $\rho_{L,q}$ on $\Orth(L)$ is used only to choose an integral lift of any desired $q\in Q$.
:::

::: {.proof}

The data map is $\Gamma$-equivariant with the action through $H$. Its preimages of the distinct $H$-orbits are disjoint $\Gamma$-invariant subsets partitioning $\mathcal X$. Every $\Gamma$-orbit over an $H$-orbit meets the fibre over its chosen representative $D$, since the image $H$ acts transitively on that orbit. Two elements in the fibre are $\Gamma$-equivalent precisely when they are equivalent under the stabilizer of $D$ in $\Gamma$. Applying @thm:descent-double-coset in each fibre and summing gives the result.
:::

Here $S\leq F$, because $\Stab_{\Orth(L)}(x)$ preserves $D(x)$ by @lem:descent-subobject-data; the fibre over $D$ is one $\Gamma_D$-orbit exactly when $(H\cap F)S=F$. This is a transitivity criterion for the **fibre-preserving** subgroup $\Gamma_D$, not a claim that the full $\Gamma$ acts on the fixed fibre.

::: {.example #ex:proper-line-stabilizer-image title="Distinct discriminant-kernel orbits over the same divided class"}

Let $B=U\perp\langle-12\rangle$ with hyperbolic basis $e,f$ and orthogonal generator $k$ of square $-12$. Put $L=B(2)$ and $\ell=\ZZ e$. Scaling the form preserves the integral isometry group, and $\divisibility_L(e)=2$. In this basis the matrix
$$
g=\begin{pmatrix}3&2&12\\32&27&144\\4&3&17\end{pmatrix}
$$
satisfies $g^t G g=G$ for $G=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-12\end{pmatrix}$ and has determinant $1$. Thus $g\in\Orth(L)$. Since $ge=3e+32f+4k\equiv e\pmod{2L}$, its discriminant action fixes $[e/2]$.

The inclusion $B^\sharp\subset L^\sharp=\tfrac12 B^\sharp$ identifies $A_B$ with an invariant subgroup of $A_L$ because $B$ and $L$ have the same underlying module. The class of $k/12$ generates $A_B\cong\ZZ/12$. The last column of $g$ gives $g[k/12]=17[k/12]=5[k/12]$. For $h\in\Stab_{\Orth(L)}(\ell)$ we have $h(k)\in\ell^{\perp B}=\ZZ e\oplus\ZZ k$. Its square in $B$ is $-12$, so $h(k)=ae\pm k$. Since $h(k/12)\in B^\sharp$, pairing with $f$ gives $12\mid a$. Thus $h$ acts on $A_B$ by $1$ or $-1$.

Consequently $\rho_{L,q}(g)\in F\setminus S$ in @thm:descent-double-coset. The lines $\ell$ and $g\ell$ have the same divided class and lie in the same $\Orth(L)$-orbit. If $u\in\ker\rho_{L,q}$ carried $\ell$ to $g\ell$, then $u^{-1}g$ would fix $\ell$ and act by $5$ on $A_B$, a contradiction.
:::

## Spinor restriction {#sec-descent-spinor}

::: {.proposition #prop:descent-spinor-fibre title="Orbit-by-orbit spinor restriction"}

Let $\Gamma\leq\Orth(L)$ and put $\Gamma^+=\Gamma\intersect\Orth^+(L)$, where $\Orth^+(L)$ is the normalized real spinor kernel (@def:lattice-spinor-kernels). Fix an integral object $x$ in a full orthogonal-group orbit $\mathcal X$, and write $B_x=\Stab_\Gamma(x)$ and $\chi=\spinornorm_\bR|_\Gamma$. The number of $\Gamma^+$-orbits in the single $\Gamma$-orbit $\Gamma x$ is
$$ [\chi(\Gamma):\chi(B_x)]. $$
In particular, if $\chi(\Gamma)=\{\pm1\}$, that orbit remains one orbit exactly when its actual integral stabilizer contains a spinor-negative element; otherwise it splits into two. If $\chi$ is trivial on $\Gamma$, there is no splitting. No assumption that $\Gamma x$ lies in a fixed discriminant-datum fibre is made.

With the notation of @thm:descent-double-coset, the $\Gamma^+\cap\mathcal G_D$-orbits in the fixed-datum fibre $\mathcal G_D\cdot x$ are always computed by the unreduced double cosets
$$ (\Gamma^+\cap\mathcal G_D)\bigl\backslash\mathcal G_D\bigl/\Stab_{\mathcal G_D}(x). $$
The analogous index formula holds within each $\Gamma\cap\mathcal G_D$-orbit in that fibre. If $K=\ker\rho_{L,q}\subseteq\Gamma^+$, these double cosets reduce to $(H^+\cap F)\backslash F/S$ with $H^+=\rho_{L,q}(\Gamma^+)$. This simplification is not allowed merely because $K\subseteq\Gamma$: $\Gamma^+$ need not contain $K$.


:::

::: {.proof}

The orbit map identifies $\Gamma x$ with $\Gamma/B_x$. Hence its $\Gamma^+$-orbits are $\Gamma^+\backslash\Gamma/B_x$. As $\Gamma^+=\ker\chi$ is normal in $\Gamma$, the map $\Gamma^+gB_x\mapsto\chi(g)\chi(B_x)$ is bijective: equality of the image cosets means $\chi(g')=\chi(g)\chi(b)$ for some $b\in B_x$, so $g'(gb)^{-1}\in\Gamma^+$ and $g'$ belongs to the same double coset. Surjectivity follows from the definition of $\chi(\Gamma)$. This proves the index and both cases of the splitting assertion. Conjugation by any element of $\Gamma$ transports the stabilizer and preserves its spinor image.

Apply this argument also to $\Gamma\cap\mathcal G_D$ and its normal spinor kernel $\Gamma^+\cap\mathcal G_D$. The unreduced fixed-fibre formula is @thm:descent-double-coset with $\Gamma^+$ substituted for $\Gamma$, since it is the fibre-preserving subgroup that acts on that fibre. Only when $K\subseteq\Gamma^+$ does the reduction of that theorem apply.

:::

A sign refinement is indexed at the group that acts on the object and not at a larger one: @cor:sign-sensitive-splitting states the full-orbit and the fixed-datum cases separately, and @ex:sign-sensitive-splitting-u2 is a fibre on which the global index is two and the index at $\Gamma\cap\mathcal G_D$ is one.


## Flags {#sec-descent-flags}

Fix the full integral orbit of the flag $x=(P,L)$ with $L\subset P$, and apply @thm:descent-double-coset on that orbit. Set $J=D(P)$ and $C=D(L)$, both as isotropic subgroups of $A_L$, and
$$ F_{J,C}=\Stab_Q(J)\cap\Stab_Q(C). $$
Within this full integral orbit, the orbits of flags over $(J,C)$ under the fibre-preserving subgroup are governed by
$$ (\Gamma\cap\rho^{-1}(F_{J,C}))\bigl\backslash\rho^{-1}(F_{J,C})\bigr/\Stab_{\rho^{-1}(F_{J,C})}(P,L). $$
If $K\subseteq\Gamma$, this reduces to the corresponding double coset with $H\cap F_{J,C}$ on the left and $\rho(\Stab_{\Orth(L)}(P)\cap\Stab_{\Orth(L)}(L))$ on the right.

::: {.proposition #prop:descent-flag-endpoints title="Endpoint maps on the actual finite double cosets"}

Let $G=\Orth(L)$, $K=\ker\rho_{L,q}$, $K\subseteq\Gamma\subseteq G$, $Q=\rho_{L,q}(G)$ and $H=\rho_{L,q}(\Gamma)$. Choose representatives $\ell_i$ and $P_j$ of the $G$-orbits of primitive isotropic lines and planes, respectively, and put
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
\bigl((i(r),Hq\rho_{L,q}(a_r)S_{i(r)}),\
(j(r),Hq\rho_{L,q}(b_r)T_{j(r)})\bigr).
$$
Its image, and not necessarily its domain, is the incidence relation between line and plane orbits. No equality of a flag stabilizer image with an intersection of the images of its two endpoint stabilizers is assumed.

:::

::: {.proof}

The three decompositions follow from @cor:descent-full-orbit-double-coset on each full $G$-orbit separately. Every element of $\Stab_G(x_r)$ fixes both endpoints of $x_r$, so
$$
U_r\subseteq\rho_{L,q}(a_r)S_{i(r)}\rho_{L,q}(a_r)^{-1},
\qquad
U_r\subseteq\rho_{L,q}(b_r)T_{j(r)}\rho_{L,q}(b_r)^{-1}.
$$
These inclusions give well-defined endpoint maps: replacing $q$ by $hqu$ with $h\in H$ and $u\in U_r$ leaves both endpoint double cosets unchanged. For $q=\rho_{L,q}(g)$ the pair displayed is precisely the orbit of $g\ell_r'=ga_r\ell_{i(r)}$ and the orbit of $gP_r'=gb_rP_{j(r)}$. This also proves independence of the chosen transporters: another transporter differs on the right by an integral stabilizer of the chosen representative. Every flag lies in one of the full $G$-orbits and therefore produces such a pair. Conversely, every displayed pair is realized by a flag, since $q$ has an integral lift $g\in G$. This proves equality with the incidence relation.

Thus a finite computation of the orbit graph needs complete full-orbit representatives, the actual images of their integral stabilizers, and the two integral endpoint transporters. The number of flag orbits alone is not a certificate of the number of distinct endpoint pairs. With a joint character in place of $\rho_{L,q}$ and its kernel contained in $\Gamma$, the same proof applies to the joint image. For a fixed discriminant chain the formula preceding this proposition is used separately on every full $G$-orbit attaining that chain.

:::



## Forgetting a flag, and the incidence bijections {#sec-descent-forget}

::: {.lemma #lem:flag-datum-compatibility title="The datum of a flag is the chain of the data of its components"}

Let $L$ be even (@def:even-bilinear-form) and @{term:def:polarization/nondegenerate}, let $x=(\ell\subset P)$ be a flag with $\ell$ a @{term:def:primitive-embedding/primitive} @{term:def:orthogonal-complement/isotropic} line and $P$ a primitive isotropic plane, and put
$$ C\definedas D(\ell)\leq A_L,\qquad J\definedas D(P)\leq A_L, $$
so that $C$ is the *cyclic subgroup* generated by the class of $v/\divisibility_L(v)$, for a generator $v$ of $\ell$, and $J$ is the isotropic subgroup $\im(P_\QQ\cap L^\sharp\to A_L)$ of @sec-descent-fibre; the datum of the flag is the pair $D(x)=(C,J)$.
Then $C\subseteq J$, both are isotropic, and for every $g\in\Orth(L)$
$$ D(g\ell)=\rho_{L,q}(g)(C),\qquad D(gP)=\rho_{L,q}(g)(J). $$
So the forgetting maps $\pi_\ell\colon y\mapsto\ell$ and $\pi_P\colon y\mapsto P$ commute with the datum: the data of $\pi_\ell y$ and of $\pi_P y$ are the two components of $D(y)$, for every flag $y$.

Consequently $\pi_\ell$ and $\pi_P$ carry the full flag @{term:def:group-orbit/orbit} $\mathcal X_{\mathrm{fl}}=\Orth(L)\cdot x$ onto the line orbit $\mathcal X_\ell=\Orth(L)\cdot\ell$ and the plane orbit $\mathcal X_P=\Orth(L)\cdot P$ respectively, $\Orth(L)$-equivariantly, and their fibres over full-orbit points are
$$ \pi_\ell^{-1}(\ell')=\Stab_{\Orth(L)}(\ell')\cdot P',\qquad \pi_P^{-1}(P')=\Stab_{\Orth(L)}(P')\cdot\ell', $$
for any plane $P'$ with $(\ell'\subset P')\in\mathcal X_{\mathrm{fl}}$ and any line $\ell'$ with $(\ell'\subset P')\in\mathcal X_{\mathrm{fl}}$; that is, a fibre is one @{term:def:group-orbit/stabilizer} orbit of incident objects occurring in the flag orbit, not the set of all planes through $\ell'$ or all lines in $P'$.
So $\pi_\ell$ is @{term:def:injective-map/injective} exactly when those orbits are singletons.

:::

::: {.proof}

For the containment, let $\ell=\ZZ v$ with $v$ primitive.
The class of $v/\divisibility_L(v)$ generates $C$ by @lem:descent-subobject-data, and $v/\divisibility_L(v)\in P_\QQ$ because $v\in\ell\subset P$; so that class lies in the image of $P_\QQ\cap L^\sharp\to A_L$, which is $J$, and therefore so does the subgroup it generates.
Isotropy of $J$ is @lem:descent-subobject-data, and $C\subseteq J$ inherits it.

The equivariance is @lem:descent-subobject-data applied to the line and to the plane, together with $D(x)=(D(\ell),D(P))$: the datum of a flag is the pair of component data, so forgetting carries it to its components.

Surjectivity on the full orbits: a line of $\mathcal X_\ell$ is $g\ell$ and equals $\pi_\ell(gx)$ with $gx\in\mathcal X_{\mathrm{fl}}$, and likewise for planes.
For the fibre over $\ell'$, take $g\in\Orth(L)$ with $g\ell=\ell'$, so that $gx=(\ell'\subset gP)$ lies over $\ell'$; then $P'=gP$ and $\Stab_{\Orth(L)}(\ell')\cdot P'\subseteq\pi_\ell^{-1}(\ell')$.
Conversely let $(\ell'\subset P')\in\mathcal X_{\mathrm{fl}}$, say $P'=hP$ with $h\ell=\ell'$; then $h^{-1}g\ell=\ell$, and $hg^{-1}\in\Stab_{\Orth(L)}(\ell')$, so $P'=hg^{-1}gP$ lies in $\Stab_{\Orth(L)}(\ell')\cdot gP$.
The computation for $\pi_P$ is the same with the roles exchanged, and the injectivity criterion is immediate.

:::

::: {.lemma #lem:chain-stabilizer title="The group of a fixed chain, and the sets it acts on"}

Let $L$ be even (@def:even-bilinear-form) and @{term:def:polarization/nondegenerate}, $\Gamma\leq\Orth(L)$, $Q=\rho_{L,q}(\Orth(L))$, and let $(C,J)$ be a chain of @{term:def:orthogonal-complement/isotropic} subgroups of $A_L$ with $C\subseteq J$.
Put
$$ F_{C,J}\definedas\Stab_Q(C)\intersect\Stab_Q(J),\qquad \Gamma_{(C,J)}\definedas\Gamma\intersect\rho_{L,q}^{-1}\qty(F_{C,J}), $$
and write
$$ \Phi(C,J)\definedas\theset{\text{primitive isotropic flags }(\ell\subset P)\st D(\ell)=C,\ D(P)=J}, $$
$$ \Sigma_2(J)\definedas\theset{\text{primitive isotropic planes }P\st D(P)=J},\qquad
   \Sigma_1(C)\definedas\theset{\text{primitive isotropic lines }\ell\st D(\ell)=C} $$
for the flags of datum $(C,J)$, the planes of datum $J$ and the lines of datum $C$, taken over *all* objects of the indicated ranks with that datum.
Then $\Gamma_{(C,J)}$ acts on each of these three sets, and for $\Gamma$ itself: if $\rho_{L,q}(\Gamma)\subseteq\Stab_Q(C)$ then $\Gamma$ preserves $\Sigma_1(C)$; if $\rho_{L,q}(\Gamma)\subseteq\Stab_Q(J)$ then $\Gamma$ preserves $\Sigma_2(J)$; and if $\rho_{L,q}(\Gamma)\subseteq F_{C,J}$ then $\Gamma$ preserves all three, in particular $\Phi(C,J)$.
When the set in question is nonempty, each of these conditions is also necessary.
Moreover the forgetting maps of @lem:flag-datum-compatibility restrict to $\Gamma_{(C,J)}$-equivariant maps
$$ \Phi(C,J)\longrightarrow\Sigma_1(C),\qquad \Phi(C,J)\longrightarrow\Sigma_2(J), $$
surjective onto their images; the first has image all of $\Sigma_1(C)$ exactly when every primitive isotropic line of datum $C$ occurs as the line component of a flag of datum $(C,J)$, which is an incidence statement, and dually for planes.
:::

::: {.proof}

For $g\in\Gamma_{(C,J)}$ and a flag $y=(\ell\subset P)$ of datum $(C,J)$ one has $D(\ell)=C$ and $D(P)=J$, so by @lem:flag-datum-compatibility
$$ D(g\ell)=\rho_{L,q}(g)(C)=C,\qquad D(gP)=\rho_{L,q}(g)(J)=J, $$
because $\rho_{L,q}(g)\in F_{C,J}$; hence $g y\in\Phi(C,J)$.
The same two identities give the action on $\Sigma_2(J)$ and on $\Sigma_1(C)$.
For the separate conditions: by @lem:flag-datum-compatibility an element $g\in\Gamma$ carries a line of datum $C'$ to a line of datum $\rho_{L,q}(g)(C')$, a plane of datum $J'$ to a plane of datum $\rho_{L,q}(g)(J')$, and a flag of datum $(C',J')$ to a flag of datum $\qty(\rho_{L,q}(g)(C'),\rho_{L,q}(g)(J'))$.
So $\rho_{L,q}(g)$ stabilizing $C$ preserves $\Sigma_1(C)$, stabilizing $J$ preserves $\Sigma_2(J)$, and stabilizing both preserves $\Phi(C,J)$; that gives the three sufficient conditions.
For the necessity under nonemptiness, let $\ell\in\Sigma_1(C)$; then $g\ell\in\Sigma_1(C)$ forces $\rho_{L,q}(g)(C)=D(g\ell)=C$, so $\rho_{L,q}(\Gamma)$ fixes $C$; the same argument with a plane in $\Sigma_2(J)$ gives the condition for $J$; and a flag in $\Phi(C,J)$ gives both at once.

For the restriction statement: by @lem:flag-datum-compatibility the forgetting maps commute with the datum and are $\Orth(L)$-equivariant, hence $\Gamma_{(C,J)}$-equivariant, and they carry $\Phi(C,J)$ into $\Sigma_1(C)$ and into $\Sigma_2(J)$ respectively.
:::

::: {.lemma #lem:zero-datum-divisibility title="The zero line datum is the divisibility-one condition, not a consequence of containment"}

Let $L$ be integral and @{term:def:polarization/nondegenerate}, let $\ell=\ZZ v$ be a @{term:def:primitive-embedding/primitive} @{term:def:orthogonal-complement/isotropic} line with $v$ primitive, and let $C=D(\ell)$.
Then
$$ C=0\quad\Longleftrightarrow\quad \divisibility_L(v)=1 . $$
Consequently a primitive isotropic plane $P$ realizes the zero line datum exactly when it contains a primitive @{term:def:isotropic-subspace/isotropic-vector} of @{term:def:lattice-divisibility/divisibility} one, which is not implied by $0\subseteq D(P)$.
:::

::: {.proof}

Write $d\definedas\divisibility_L(v)$, so that the class generating $C$ is that of $v/d$.
If $d=1$ then $v/d=v\in L$, so its class in $A_L=L^\sharp/L$ is zero and $C=\langle 0\rangle=0$.
Conversely if $C=0$ then $v/d\in L$; since $v=d\cdot(v/d)$ is a multiple of a lattice vector and $v$ is primitive, $d=\pm1$, and $d>0$ gives $d=1$.

For the last sentence: $0\subseteq D(P)$ holds for every plane because $D(P)$ is a subgroup, whereas $P$ realizes the zero datum exactly when one of its primitive isotropic lines has divisibility one, and a plane all of whose primitive @{term:def:isotropic-subspace/isotropic-vectors} have divisibility two realizes no such line.
:::

::: {.lemma #lem:stabilizer-image-intersection title="An intersection of stabilizer images is the image of the intersection only under a lifting hypothesis"}

Let $A,B\leq\Orth(L)$ be subgroups with $\ker\rho_{L,q}\subseteq A$.
Then
$$ \rho_{L,q}(A\intersect B)=\rho_{L,q}(A)\intersect\rho_{L,q}(B). $$
In particular, for a flag $x=(\ell\subset P)$ the flag @{term:def:group-orbit/stabilizer} image
$$ S_{C,J}\definedas\rho_{L,q}\qty(\Stab_{\Orth(L)}(P)\intersect\Stab_{\Orth(L)}(\ell)) $$
satisfies
$$ S_{C,J}\subseteq\rho_{L,q}\qty(\Stab_{\Orth(L)}(P))\intersect\rho_{L,q}\qty(\Stab_{\Orth(L)}(\ell)), $$
and this inclusion is an equality when $\ker\rho_{L,q}$ is contained in one of the two stabilizers.
:::

::: {.proof}

The inclusion $\subseteq$ is clear.
For the converse let $h=\rho_{L,q}(a)=\rho_{L,q}(b)$ with $a\in A$ and $b\in B$; then $\rho_{L,q}(ab^{-1})=\id$, so $ab^{-1}\in\ker\rho_{L,q}\subseteq A$, hence $b=(ab^{-1})^{-1}a\in A$, and $b\in A\intersect B$ with $\rho_{L,q}(b)=h$.

The last sentence applies this to $A=\Stab_{\Orth(L)}(P)$ and $B=\Stab_{\Orth(L)}(\ell)$, whose intersection is the flag stabilizer, and symmetrically with $A$ and $B$ exchanged.
:::

::: {.proposition #prop:flag-incidence-bijection title="Flags over a plane orbit, and the bijection over a fixed chain"}

Let $L$ be even (@def:even-bilinear-form) and @{term:def:polarization/nondegenerate}, $\Gamma\leq\Orth(L)$, and $P$ a @{term:def:primitive-embedding/primitive} @{term:def:orthogonal-complement/isotropic} plane with $J=D(P)$; let $\Pi_1(P)$ be the set of primitive isotropic lines contained in $P$, and for $C\leq J$ let $\Pi_1^C(P)\definedas\theset{\ell\in\Pi_1(P)\st D(\ell)=C}$; dually, for a primitive isotropic line $\ell$ with $C=D(\ell)$, let $\Pi_2(\ell)$ be the set of primitive isotropic planes containing $\ell$ and, for $J\geq C$, $\Pi_2^J(\ell)\definedas\theset{P\in\Pi_2(\ell)\st D(P)=J}$.

1. **Unrestricted.** The map
$$ \Gamma\backslash\theset{\text{flags }(\ell\subset P')\st P'\in\Gamma P}\ \longrightarrow\ \Stab_\Gamma(P)\backslash\Pi_1(P),\qquad
   \Gamma\cdot(\ell\subset P)\longmapsto\Stab_\Gamma(P)\cdot\ell $$
is a bijection of the $\Gamma$-orbit set of the flags over the plane orbit with the $\Stab_\Gamma(P)$-orbit set of the lines of $P$.
2. **Over a fixed chain.** Let $(C,J)$ be a chain with $C\subseteq J$, and let $\Gamma_{(C,J)}$ be its group of @lem:chain-stabilizer. Then $\Gamma_{(C,J)}$ acts on $\Phi(C,J)$ and on $\Sigma_2(J)$, and for the orbits of planes in $\Sigma_2(J)$,
$$ \Gamma_{(C,J)}\backslash\Phi(C,J)\ \cong\ \bigsqcup_{\mathcal R\in\Gamma_{(C,J)}\backslash\Sigma_2(J)}\ \Gamma_{P_{\mathcal R},C}\backslash\Pi_1^{C}(P_{\mathcal R}), $$
where $P_{\mathcal R}\in\mathcal R$ is any representative and
$$ \Gamma_{P,C}\definedas\Stab_\Gamma(P)\intersect\rho_{L,q}^{-1}\qty(\Stab_Q(C)) $$
is exactly the stabilizer $\Stab_{\Gamma_{(C,J)}}(P)$.
3. **Dual.** Interchanging line and plane, $\Gamma_{(C,J)}$ acts on $\Sigma_1(C)$, and
$$ \Gamma_{(C,J)}\backslash\Phi(C,J)\ \cong\ \bigsqcup_{\mathcal S\in\Gamma_{(C,J)}\backslash\Sigma_1(C)}\ \Gamma_{\ell_{\mathcal S},J}\backslash\Pi_2^{J}(\ell_{\mathcal S}),\qquad
   \Gamma_{\ell,J}\definedas\Stab_\Gamma(\ell)\intersect\rho_{L,q}^{-1}\qty(\Stab_Q(J)). $$
If moreover $\ker\rho_{L,q}\subseteq\Gamma$, then $\rho_{L,q}\qty(\Gamma_{P,C})=\rho_{L,q}\qty(\Stab_\Gamma(P))\intersect\Stab_Q(C)$.
:::

::: {.proof}

*Item 1.*
The flags whose plane lies in $\Gamma P$ are $\Gamma\cdot\theset{(\ell\subset P)\st\ell\in\Pi_1(P)}$, and every $\Gamma$-orbit in that set meets the displayed set, since a flag with plane $gP$ is the image under $g$ of a flag over $P$.
Two members $(\ell\subset P)$ and $(\ell'\subset P)$ lie in one $\Gamma$-orbit exactly when some $g\in\Gamma$ satisfies $gP=P$ and $g\ell=\ell'$, that is $g\in\Stab_\Gamma(P)$; so the @{term:def:group-orbit/orbits} correspond to the $\Stab_\Gamma(P)$-orbits on $\Pi_1(P)$.

*Item 2.*
By @lem:chain-stabilizer the @{term:def:group/group} $\Gamma_{(C,J)}$ acts on $\Phi(C,J)$ and on $\Sigma_2(J)$, so both orbit sets are defined, and the planes of $\Phi(C,J)$ lie in $\Sigma_2(J)$.
Fix $\mathcal R\in\Gamma_{(C,J)}\backslash\Sigma_2(J)$ and $P\in\mathcal R$; a flag of $\Phi(C,J)$ whose plane lies in $\mathcal R$ is $g(\ell\subset P)$ for some $g\in\Gamma_{(C,J)}$ and some $\ell\in\Pi_1^C(P)$, and two such flags $(\ell\subset P)$, $(\ell'\subset P)$ lie in one $\Gamma_{(C,J)}$-orbit exactly when some $g\in\Gamma_{(C,J)}$ satisfies $gP=P$ and $g\ell=\ell'$.
The elements of $\Gamma_{(C,J)}$ fixing $P$ are the elements of $\Gamma\cap\rho_{L,q}^{-1}(F_{C,J})$ fixing $P$, and for $g\in\Stab_\Gamma(P)$ one has $\rho_{L,q}(g)(J)=D(gP)=D(P)=J$ by @lem:flag-datum-compatibility, automatically; so that @{term:def:group-orbit/stabilizer} is $\Stab_\Gamma(P)\intersect\rho_{L,q}^{-1}(\Stab_Q(C))=\Gamma_{P,C}$, and its orbits on $\Pi_1^C(P)$ are the pieces of the fibre over $\mathcal R$.
Distinct $\mathcal R$ give disjoint pieces because the plane of a flag determines its plane orbit.

*Item 3.*
The same argument with line and plane exchanged, where now for $g\in\Stab_\Gamma(\ell)$ one has $\rho_{L,q}(g)(C)=D(g\ell)=D(\ell)=C$ automatically.

The image statement is two applications of @lem:stabilizer-image-intersection: first to the pair $\rho_{L,q}^{-1}\qty(\Stab_Q(C))$, which contains $\ker\rho_{L,q}$, and $\Stab_{\Orth(L)}(P)$, giving
$$ \rho_{L,q}\qty(\rho_{L,q}^{-1}\qty(\Stab_Q(C))\intersect\Stab_{\Orth(L)}(P))=\Stab_Q(C)\intersect\rho_{L,q}\qty(\Stab_{\Orth(L)}(P)); $$
then to the pair $\Gamma$, which contains $\ker\rho_{L,q}$ by hypothesis, and that intersection.
:::

::: {.proposition #prop:line-plane-incidence title="The incidence criterion in data-orbit form"}

Let $\Gamma\leq\Orth(L)$, let $\mathcal P=\Gamma P_0$ be a $\Gamma$-orbit of @{term:def:primitive-embedding/primitive} @{term:def:orthogonal-complement/isotropic} planes and $\mathcal L=\Gamma\ell_0$ a $\Gamma$-orbit of primitive isotropic lines; put $J\definedas D(P_0)$, $C\definedas D(\ell_0)$ and $\bar\rho\definedas\rho_{L,q}(\Gamma)$, and let $\bar C\definedas\bar\rho\cdot C$ be the @{term:def:group-orbit/orbit} of $C$ under $\bar\rho$ on the subgroups of $A_L$.
Say that $\mathcal P$ and $\mathcal L$ are **incident** when a plane of $\mathcal P$ contains a line of $\mathcal L$.

1. **(Necessity.)** If $\mathcal P$ and $\mathcal L$ are incident, then some $C'\in\bar C$ satisfies $C'\subseteq J$.
2. **(Sufficiency.)** Suppose that any two primitive isotropic lines with the same datum are $\Gamma$-equivalent, in the sense that for subgroups $C'$ and primitive isotropic lines $\ell_1,\ell_2$ with $D(\ell_1)=D(\ell_2)=C'$ there is $g\in\Gamma$ with $g\ell_1=\ell_2$; equivalently, each attained datum fibre $\Sigma_1(C')$ lies in a single $\Gamma$-orbit.
If some primitive isotropic line $\ell\subset P_0$ has $D(\ell)\in\bar C$, then $\mathcal P$ and $\mathcal L$ are incident.
3. **(The zero datum.)** For $C=0$ the second requirement of item 2 is the existence of a primitive @{term:def:isotropic-subspace/isotropic-vector} of @{term:def:lattice-divisibility/divisibility} one in $P_0$, by @lem:zero-datum-divisibility; the containment $0\subseteq J$, true for every plane, does not supply it.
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
That is @lem:zero-datum-divisibility, which identifies the datum $0$ with divisibility one for a primitive isotropic line.
:::

## The descent inputs at $T_\En$ and at $T_\Co$ {#sec-descent-hypotheses}

::: {.proposition #prop:descent-inputs-enriques-coble title="The stabilizer images and spinor witnesses at $T_\En$ and at $T_\Co$"}

1. Let $L=T_\En$ of @sec-lattices, $\Gamma=\Gamma_{\En,2}=\rho^{-1}(M)$ and $\Gamma^+=\Gamma\intersect\Orth^+(L)$. Then $Q=\Orth(A_L,q_L)$, $\ker\rho\subseteq\Gamma$, and:
   a. for a primitive isotropic line $\ell=\ZZ v$, $S=\rho(\Stab_{\Orth(L)}(\ell))=\Stab_Q(D(\ell))$;
   b. for every primitive isotropic plane $P$, $S=\rho(\Stab_{\Orth(L)}(P))=F=\Stab_Q(D(P))$, so the planes over each $M$-orbit of discriminant images form one $\Gamma$-orbit;
   c. $\Gamma$ and $\Gamma^+$ have the same @{term:def:group-orbit/orbits} on primitive @{term:def:isotropic-subspace/isotropic-vectors}, on primitive isotropic lines, on primitive isotropic planes and on flags;
   d. the divisibility-one line orbit is incident exactly to the four plane orbits with labels $\theset{1,t}$ for $t=2,3,4,5$ (the four planes of [@Ste91, §4.3.16]), although $0\subseteq D(P)$ for all nine plane orbits.
2. Let $L=T_\Co=B(2)$ with $B=U_1\perp U_2\perp\generators{-1}^{7}$, $\Gamma=\ker\rho$ and $\Gamma^+=\widetilde\Orth^+(T_\Co)=\ker\rho\intersect\Orth^+(B)$. Then $Q=\Orth(q)$, and:
   a. $\rho(\Gamma^+)=\rho(\widetilde\Orth^+(T_\Co))=1$. Thus, when @lem:chain-stabilizer is applied to $\Gamma^+$, its chain group is $(\Gamma^+)_{(C,J)}=\Gamma^+$ for every chain $(C,J)$; when it is applied to $\Gamma=\ker\rho$, the chain group is instead $\Gamma_{(C,J)}=\Gamma$;
   b. for the standard plane $P=\generators{e_1,e_2}$ with $J=D(P)$, $[F:S]=8$, so the planes over $J$ form eight $\ker\rho$-orbits;
   c. $\ker\rho$ and $\widetilde\Orth^+(T_\Co)$ have the same orbits on primitive @{term:def:isotropic-subspace/isotropic-vectors}, on primitive isotropic lines, on primitive isotropic planes and on flags;
   d. for each $\widetilde\Orth^+(T_\Co)$-orbit of planes over $J$ and each nonzero $c\in J$, there is exactly one $\widetilde\Orth^+(T_\Co)$-orbit of flags $(\ell\subset P')$ with $P'$ in that orbit and $D(\ell)=\generators{c}$.
:::

::: {.proof}

Part 1. The group $Q$ is $\Orth(A_L,q_L)$ by @thm:two-elementary-surjectivity, and $\ker\rho\subseteq\Gamma$ is @prop:sterk-group-identification(2).
Item a is @lem:line-stabilizer-image; since $A_L$ has exponent two, the @{term:def:group-orbit/stabilizer} of a class $c$ is the stabilizer of the subgroup $\generators{c}$.
Item b is @thm:enriques-integral-plane-stabilizers, and the orbit statement is then @thm:descent-double-coset with $(H\cap F)\backslash F/S=(H\cap F)\backslash F/F$, one double coset.
Item c is @thm:enriques-spinor-orbit-agreement, whose last sentence is the vector case: $-\id_N\in\ker\rho$, $A_L$ having exponent two, and $\spinornorm_\bR(-\id_N)=[(-1)^2]=1$ at positive index two (@lem:minus-identity-spinor-norm), so $-\id_N\in\Gamma\cap\Gamma^+$ and the two generators of a line lie in one orbit of both groups.
For item d, @thm:sterk-line-fibres identifies the unique divisibility-one line orbit with the zero @{term:def:lattice-discriminant-class/discriminant-class}. Incidence with a plane orbit is equivalent to that plane containing a primitive divisibility-one vector. By @prop:ten-plane-classes(1)--(3), this holds exactly when $D(P)$ has order two: such a plane is equivalent under the full integral group to $\varPi_1=\generators{e,e'}$, which contains $e$ of divisibility one, whereas all primitive vectors of a plane of the other type have divisibility two. By @thm:enriques-integral-plane-stabilizers and @thm:enriques-degree-two-arithmetic(1)--(3), the planes with order-two datum correspond to the four $M$-orbits of nonzero isotropic classes, of types $2,3,4,5$. Their incidence labels are therefore exactly $\theset{1,t}$ for those four $t$. The other five plane orbits have order-four datum and cannot be incident to the zero-class line, notwithstanding the inclusion $0\subseteq D(P)$. This proves the incidence without using the modular-curve stabilizer computations of item 4 of @thm:enriques-degree-two-arithmetic.

Part 2. The group $Q$ is $\Orth(q)$ by @thm:two-elementary-surjectivity.
Item a holds because $\Gamma^+=\widetilde\Orth^+(T_\Co)\subseteq\ker\rho$, so $\rho(\Gamma^+)=1\leq F_{C,J}$. Hence $(\Gamma^+)_{(C,J)}=\Gamma^+\cap\rho^{-1}(F_{C,J})=\Gamma^+$; the same computation with $\Gamma=\ker\rho$ gives $\Gamma_{(C,J)}=\Gamma$.
Item b is item 4 of @thm:coble-plane-stabilizer-image, and the count is its item 5 with $H=1$: the double cosets $1\backslash F/S$ number $[F:S]=8$.
Item c has a direct proof that does not use the classification of finite data. On the standard plane $P_0=\generators{e_1,e_2}$, put $\tau=-\id_{U_1}\oplus\id_{U_2\perp\generators{-1}^{7}}$. It fixes $e_2$, preserves $\ZZ e_2$ and $P_0$, and hence stabilizes the flag $\ZZ e_2\subset P_0$. It is the identity modulo $2B$, so lies in $K=\ker\rho$ (the dual of $B(2)$ is $\frac12 B$). Its normalized real spinor norm is $-1$: $U_1$ has positive index one and @lem:minus-identity-spinor-norm and @lem:split-isometry-spinor-norm apply. The full integral group $\Orth(B)$ is transitive on primitive @{term:def:isotropic-subspace/isotropic-vectors} by @lem:I29-plus-line-transitivity, and on primitive isotropic planes by @thm:plane-transitivity-tco. It is also transitive on flags: after carrying a plane to $P_0$, its primitive lines are carried to $\ZZ e_2$ by the integral Levi matrices $A\oplus(A^{-1})^T\oplus\id_D$, $A\in GL_2(\ZZ)$, of @thm:coble-plane-stabilizer-image(1). Such an $A$ exists by completing a primitive generator to a unimodular basis. Conjugating $\tau$ by these integral isometries supplies a spinor-negative element of $K$ in the stabilizer of every vector, line, plane and flag, since $K$ is normal and the spinor norm is a character. Now @prop:descent-spinor-fibre, at the group $K$ itself, gives
$$
[\chi(K):\chi(\Stab_K(x))]=[\{\pm1\}:\{\pm1\}]=1
$$
for each of those objects. This proves the assertion for every individual $K$-orbit, independently of the description of its finite datum.

To compare with @thm:cusp-lifting, the finite invariants of the $K$-orbits are $[v/2]$ for vectors or lines, $(J(P),s(P))$ for planes, and $(J(P),s(P),[v_\ell/2])$ for flags. In particular the raw subgroup $D(P)=J(P)$ is not that complete invariant, and neither is the raw chain $D(\ell\subset P)=(D(\ell),J(P))$. The eight-plane distinction in item b is not erased on imposing the spinor condition. Indeed, @lem:plane-stars identifies the eight $K$-orbits over $J$ with the eight stars: the stabilizer image of $P_0$ in $F$ is precisely the stabilizer of its star, and equivariance transports this fact to every plane. The fixed-raw-datum fibre is the union of those eight distinct orbits for each of $K$ and $\Gamma^+$, not a single orbit.
Item d follows directly on the plane $P_0$. A primitive line of $P_0$ is represented by a primitive column $v\in\ZZ^2$, and its @{term:def:lattice-discriminant-class/discriminant-class} is $v\bmod 2$, because $B$ is unimodular. For two primitive columns $v,w$ in the same nonzero parity class, choose second columns $v',w'$ with $\det(v,v')=\det(w,w')=1$. Their reductions satisfy $\det(\bar v,\bar w'-\bar v')=0$ over $\bF_2$, so $\bar w'-\bar v'$ is a multiple of $\bar v=\bar w$. Subtracting the corresponding multiple of $w$ from $w'$ makes the two determinant-one matrices equal modulo $2$. Their quotient is a matrix $A\in SL_2(\ZZ)$ with $Av=w$ and $A\equiv I_2\pmod2$. Its integral Levi extension on $B$ is trivial modulo $2B$ and spinor-positive, the real extension lying in the image of the connected group $SL_2(\RR)$. Thus $\Stab_{\Gamma^+}(P_0)$ acts transitively on the primitive lines in each of the three nonzero parity classes. Conjugation by an integral isometry carrying $P_0$ to another plane gives the same assertion there, since $\Gamma^+$ is normal. The unrestricted flag assembly in @prop:flag-incidence-bijection then gives exactly one flag orbit for each plane orbit and each of its three nonzero line classes. Over a fixed raw chain $(\generators c,J)$ with $c\ne0$ in $J$ there are therefore eight flag orbits, one for each star of $J$; over $J$ there are twenty-four. This proves item d without assuming that the raw chain determines a flag orbit.
:::

## The stabilizer's discriminant image is a congruence quotient {#sec-descent-congruence}

::: {.corollary #cor:coble-heegner-integral-plane-descent title="Integral plane and flag orbits for the Coble Heegner subgroup"}
Let $T_\Co=B(2)$ and let $G_\Co\leq\Orth(q_{T_\Co})$ be the finite image of @thm:coble-heegner-finite-orbits. Put $\Gamma=\rho_{T_\Co}^{-1}(G_\Co)$. Then $\Gamma$ has seven @{term:def:group-orbit/orbits} of primitive isotropic planes and thirteen orbits of incident primitive isotropic line-plane flags. The same numbers hold for $\Gamma\intersect\Orth^+(T_\Co)$.
:::

::: {.proof}
The kernel inclusion $\ker\rho_{T_\Co}\subseteq\Gamma$ is immediate from the definition of $\Gamma$, and with $\widetilde\Orth^+(T_\Co)\subseteq\ker\rho_{T_\Co}$ it gives the hypothesis $\widetilde\Orth^+(T_\Co)\subseteq\Gamma\subseteq\Orth(T_\Co)$ of @thm:cusp-lifting and of @thm:coble-integral-lifting-fibre; the discriminant image is $\rho_{T_\Co}(\Gamma)=G_\Co$. By @thm:cusp-lifting(2), the integral plane orbits are the $G_\Co$-orbits of pairs $(J,s)$ consisting of an order-$4$ isotropic subgroup and one of its eight @{term:def:plane-star/stars}; by @thm:cusp-lifting(3), the flag orbits are the $G_\Co$-orbits of triples $(J,s,c)$ with $0\neq c\in J$. The exact finite enumeration in `computations/reports/coble_gco_plane-orbits.py` and `computations/reports/coble_gco_plane-orbits-run.txt`, cited in the proof of @thm:cusp-lifting, gives respectively seven and thirteen orbits. The spinor-negative @{term:def:group-orbit/stabilizers} constructed in @thm:cusp-lifting(4) show that neither orbit set splits upon intersection with $\Orth^+(T_\Co)$. This is @thm:coble-integral-lifting-fibre(1) at $\Gamma=\rho^{-1}(G_\Co)$, and its item 2 is the step that lets the count be read off the finite $G_\Co$-orbits: the integral stabilizer of a plane or of a flag realizes the whole finite stabilizer of its datum, so the double quotient of the fibre is one point per datum.
:::

The five orbits of $G_\Co$ on *undecorated* finite isotropic planes in @tbl-finite-plane-orbits are not five integral plane orbits: the integral fibre over each finite plane has eight star choices by @lem:plane-stars, and the arithmetic group acts on those choices. In particular the seven integral plane orbits above do not follow from the five-row table without this stabilizer-image calculation. These statements concern $\rho^{-1}(G_\Co)$, identified with $R_{\gent}$ in @prop:coble-cong-point-stabilizer, and not the @{term:def:geometric-monodromy} @{term:def:gamma-co-groups/gamma-co}; the theorem proves only $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$ on the labelled presentation (@thm:gamma-co-is-stable(1)); equality for $\Gamma_\Co$ is @rmk:gamma-co-stable.

The exact finite action also determines which of the five plane types split into distinct integral plane orbits. Forgetting the star gives the following fibres:

| Undecorated plane type | Finite orbit size | Decorated-plane orbit sizes | Number of integral plane orbits |
| --- | ---: | --- | ---: |
| $ABC$ | $270$ | $2160$ | $1$ |
| $AAA$ | $1575$ | $3150,9450$ | $2$ |
| $ADD$ | $3780$ | $7560,22680$ | $2$ |
| $CCD$ | $8640$ | $69120$ | $1$ |
| $ACC$ | $9450$ | $75600$ | $1$ |

The action on the eight stars is transitive for types $ABC$, $CCD$ and $ACC$, and has two orbits for each of $AAA$ and $ADD$. For each row, the decorated-orbit sizes sum to eight times the undecorated-orbit size; this is asserted for all five rows by `computations/reports/coble_gco_plane-orbits.py` and recorded in its run transcript. In particular the seven integral plane orbits are distributed $1+2+2+1+1$ over the five finite-plane types, rather than being obtained by a uniform splitting factor.

The projection from integral flag orbits to integral plane orbits has the following fibres, computed by forgetting $c$ in the finite triples $(J,s,c)$. The entries in the last column are the sizes of the finite $G_\Co$-orbits of triples above the corresponding orbit of pairs, not counts of integral flags.

| Size of the finite orbit of $(J,s)$ | Number of flag orbits above it | Sizes of the finite orbits of $(J,s,c)$ |
| ---: | ---: | --- |
| $2160$ | $3$ | $2160,2160,2160$ |
| $3150$ | $1$ | $9450$ |
| $7560$ | $2$ | $7560,15120$ |
| $9450$ | $1$ | $28350$ |
| $22680$ | $2$ | $22680,45360$ |
| $69120$ | $2$ | $69120,138240$ |
| $75600$ | $2$ | $75600,151200$ |

For each row, the sizes of the triple orbits sum to three times the size of the pair orbit, since each $J$ has three nonzero elements. The computation `computations/reports/coble_gco_plane-orbits.py` now checks both that every triple orbit projects to one pair orbit and that this equality holds for each of the seven rows; the output is retained in `computations/reports/coble_gco_plane-orbits-run.txt`. Thus the flag-orbit count $3+1+2+1+2+2+2=13$ is verified fibre by fibre, independently of the public endpoint-incidence count.

The same computation also projects each triple orbit to the pair consisting of its decorated-plane orbit and its nonzero-vector orbit. Label the four nonzero-vector orbits by their cardinalities $2,120,135,270$ from @tbl-finite-vector-orbits. The seven plane orbits, ordered by their cardinalities in the first column above, are incident to the following vector-orbit types:

| Plane-orbit size | Incident vector-orbit sizes |
| ---: | --- |
| $2160$ | $2,135,270$ |
| $3150$ | $135$ |
| $7560$ | $120,135$ |
| $9450$ | $135$ |
| $22680$ | $120,135$ |
| $69120$ | $120,270$ |
| $75600$ | $135,270$ |

Every one of these thirteen endpoint pairs is the image of exactly one triple orbit, as verified by the projection and its multiplicity check in the finite enumeration. Therefore the forgetful map from the thirteen integral flag orbits to the thirteen pairs of incident integral cusp orbits is a bijection for $R_{\gent}$. This equality is special to this computed subgroup: the general inequality of @prop:coble-flag-orbits-and-edges(3) does not assert injectivity for arbitrary arithmetic groups.

The public integral computation supplies a separate check of the entire incidence *graph*, not merely its number of edges. The thirteen indexed edges `L0`–`L3` against `P0`–`P6` printed in [sage-extensions run 43556671111](https://github.com/dzackgarza/sage-extensions/actions/runs/43556671111), revision `3147ea330f1f91bef3ae20006210dcbdc4456323`, are compared with the thirteen finite endpoint pairs above by `computations/reports/coble_gco_public_incidence_compare.py` and its run transcript. The comparison run uses `--verify-public-source` to retrieve and parse all thirteen edges directly from the published workflow log, and separately parses the finite edges from the committed `coble_gco_plane-orbits-run.txt` transcript; both source edge sets are asserted equal to those used in the graph-isomorphism calculation. An explicit graph isomorphism identifies the public line indices $L0,L1,L2,L3$ with finite vector-orbit sizes $2,120,135,270$, respectively, and public plane indices $P0,\dots,P6$ with finite decorated-plane-orbit sizes $2160,69120,75600,22680,9450,7560,3150$. The latter correspondence is now **fixed by direct integral quotient-star calculations**, rather than by choosing an arbitrary graph isomorphism. The comparison verifies equality of all thirteen edges under this relabeling; four abstract graph isomorphisms exist because the two one-edge plane vertices and the two vertices with the same pair of incident line types can each be interchanged, but exactly one is compatible with the integral quotient-star computations below. This is a comparison of the public *integral* incidence output against the independently computed finite model; it does not certify the lattice-database card or the separate kernel-incidence jobs.

The four graph isomorphisms all induce the same *graph-inferred* undecorated finite-plane types on the public plane indices: $P0\mapsto ABC$, $P1\mapsto CCD$, $P2\mapsto ACC$, $P3\mapsto ADD$, $P4\mapsto AAA$, $P5\mapsto ADD$, $P6\mapsto AAA$. The comparison script checks that the set of type assignments across all four isomorphisms is a singleton. The computation now also **independently verifies this classification on the public integral plane representatives themselves**. With the public basis of $T_\Co=\generators{2}\perp U(2)\perp E_8(2)$, reduce the two primitive generators of each public plane modulo $2$; the three nonzero vectors of their span give three @{term:def:lattice-discriminant-class/discriminant-classes}. The $E_8$ quadratic value is computed from the standard negative @{term:def:cartan-matrix}, and the resulting $A,B,C,D$ vector types determine the plane type. The seven directly computed types are $ABC,CCD,ACC,ADD,AAA,ADD,AAA$, exactly those inferred from the incidence graph. The `--verify-public-source` mode extracts the actual eleven-coordinate plane generators from the public workflow log, computes these types and asserts equality with the graph-inferred assignment. The same check extracts the four public line representatives and independently verifies their discriminant vector types $B,D,A,C$, corresponding to finite vector-orbit sizes $2,120,135,270$ under the displayed graph isomorphism. Thus both sides of the incidence graph are now classified directly from integral representatives, not merely up to graph isomorphism.

**Direct integral determination of the star.** The undecorated finite-plane type alone does not distinguish the two integral orbits over $AAA$ or $ADD$. For each of the seven *actual public integral plane representatives* $P$, the optional `VERIFY_PUBLIC_PLANES` path of `computations/reports/coble_gco_plane-orbits.py` computes the saturated lattice $P^{\perp B}$, where $B=T_\Co(1/2)$, and then forms the integral quotient $D_P=P^{\perp B}/P$ using Smith normal form. The resulting rank-seven negative-definite quotient has determinant $-1$. Gram-matrix LLL produces seven orthogonal vectors $d_1,\dots,d_7$ of norm $-1$ whose classes form a basis of $D_P$. The seven classes of $\sum_{j\ne i}d_j$ modulo $2B$, each taken with its four translates by $J(P)=P/2P$, give the star $s(P)$ of @lem:plane-stars. This star is independent of the choice of orthogonal norm-$-1$ basis: the only norm-$-1$ vectors of $D_P\cong\generators{-1}^7$ are the fourteen $\pm d_i$, so any other such basis differs by a signed permutation, which preserves the seven six-term sums modulo $2$. Explicitly, these seven classes have norm $-6$ in $B$ and pairwise odd pairing $-5$, hence are nonsingular and pairwise nonorthogonal in $J(P)^\perp/J(P)$. The computation verifies that the resulting $28$ classes form one of the eight finite stars, and then determines its orbit under the exact $G_\Co$-action on decorated planes.

| Public integral plane | Directly computed finite type | Orbit size of its $(J(P),s(P))$ |
| --- | --- | ---: |
| $P0$ | $ABC$ | $2160$ |
| $P1$ | $CCD$ | $69120$ |
| $P2$ | $ACC$ | $75600$ |
| $P3$ | $ADD$ | $22680$ |
| $P4$ | $AAA$ | $9450$ |
| $P5$ | $ADD$ | $7560$ |
| $P6$ | $AAA$ | $3150$ |

The exact integral computation also checks basis independence on every one of the seven public plane representatives: replacing the two primitive generators by their swap, an elementary shear, or a sign change leaves the computed pair $(J(P),s(P))$ unchanged. These elementary changes generate $GL_2(\ZZ)$, so the executed tests exercise the generators of the full change-of-basis group. The same calculation applies the integral reflection in the norm-one generator of $B=\generators{1}\perp U\perp E_8(-1)$, which negates its first coordinate and acts trivially modulo $2B$, to each of the seven public planes. The canonical decorated-plane datum remains exactly unchanged, directly checking equivariance under a nontrivial discriminant-kernel isometry, not merely invariance under a different basis of the same plane. It also applies **all nine integral generators** of $G_\Co$—the swap of the hyperbolic basis and the eight simple-root reflections of $E_8(-1)$—to every public plane and checks the **equivariant** identity $s(gP)=\rho(g)s(P)$, with each $\rho(g)$ computed independently as its finite transvection. The computation first constructs each of the nine integer $11\times11$ matrices and checks that it is unimodular, preserves the exact Gram matrix of $B$, and reduces on **all $1024$ vectors of its ten-dimensional $\mathbb F_2$-model** to the independently constructed finite permutation; this is the model used by the script, not the full $2^{11}$-element discriminant group $A_{T_\Co}$. Because these nine elements generate $G_\Co$ by @thm:coble-heegner-finite-orbits(1), (2), the subsequent $63$ integral-plane star comparisons test compatibility with the complete generating action, rather than relying on an assumed identification of the integral and finite generators or checking only kernel invariance. The seven computed orbit sizes are pairwise distinct and exhaust the seven finite decorated-plane orbits. The full exact Sage output is `computations/reports/coble_gco_plane-orbits-public-run.txt`; it uses the public representative coordinates from [sage-extensions run 43556671111](https://github.com/dzackgarza/sage-extensions/actions/runs/43556671111). The graph-comparison script reads this result and verifies that **exactly one** of the four abstract incidence-graph isomorphisms agrees with these independently computed integral star labels. Thus the two $AAA$ and the two $ADD$ public integral cusp orbits are now distinguished by their actual integral parabolic quotient, not by arbitrary graph labeling.
The optional Sage run records the SHA-256 of its input workflow log, and `coble_gco_public_incidence_compare.py --verify-public-source` checks that digest against a fresh retrieval of the published workflow. This prevents a stale or substituted local log from supplying the integral star labels unnoticed.

**Direct integral determination of the flag fibres.** The same optional Sage calculation now also processes all thirteen *separately returned integral flag witnesses* in the public incidence row. For each witness $(\ell\subset P)$, it reconstructs the canonical star $s(P)$ from the saturated integral quotient as above, reduces a primitive generator of $\ell$ to its nonzero @{term:def:lattice-discriminant-class/discriminant-class} $c\in J(P)$, and locates the actual triple $(J(P),s(P),c)$ in the thirteen independently enumerated finite $G_\Co$-orbits. It verifies that the plane orbit agrees with the named public plane endpoint and that the vector orbit agrees with the named public line endpoint. The resulting complete correspondence is:

| Public plane vertex | Public line vertices | Sizes of the corresponding finite triple orbits, in the displayed line order |
| --- | --- | --- |
| $P0$ | $L0,L3,L2$ | $2160,2160,2160$ |
| $P1$ | $L3,L1$ | $138240,69120$ |
| $P2$ | $L3,L2$ | $151200,75600$ |
| $P3$ | $L1,L2$ | $45360,22680$ |
| $P4$ | $L2$ | $28350$ |
| $P5$ | $L1,L2$ | $15120,7560$ |
| $P6$ | $L2$ | $9450$ |

All thirteen public integral witness triples lie in **distinct** finite flag orbits, and together they exhaust the thirteen finite triple orbits. This is asserted in `computations/reports/coble_gco_plane-orbits.py` and recorded in `coble_gco_plane-orbits-public-run.txt`. Consequently the comparison between the public integral $R_{\gent}$ incidence witnesses and the integral cusp-lifting theorem is now verified at the level of the actual **flag orbits**, not merely at the level of endpoint graphs or finite plane types. It still does not certify the separate lattice-database card or the pending kernel-group public incidence rows.

The source-verification mode additionally checks the **integral** properties of all eleven public representatives: each line vector has square zero and coordinate gcd one; each plane has zero Gram matrix and its two-by-eleven coordinate matrix has gcd one among all $2\times2$ minors. The latter is equivalent, by Smith normal form, to primitivity of the rank-two sublattice. These are checks on the actual integral representatives returned by the public operation, rather than consequences inferred from their mod-two @{term:def:lattice-discriminant-class/discriminant-classes}.

For every one of the thirteen public incidence edges, the workflow also prints a separate *witness* line and plane. The comparison now parses these twenty-six witness objects, checks that each line is primitive isotropic and each plane is primitive totally isotropic, and verifies the line lies in the rational span of the plane by vanishing of every $3\times3$ minor of the augmented three-by-eleven coordinate matrix. Since the plane is primitive in $T_\Co$, rational-span membership of an integral vector is equivalent to membership in that plane. Thus the thirteen reported incidences are independently verified as actual integral line-in-plane inclusions, not only as an abstract graph or a relation of finite @{term:def:lattice-discriminant-class/discriminant-classes}.

The witness calculation also checks the discriminant labels of the *witness objects themselves* against those of both public orbit vertices named by each edge. For every edge $L_i<P_j$, the primitive witness line has the same $A,B,C,D$ type as the representative of $L_i$, and the witness plane has the same three-letter finite type as the representative of $P_j$. These checks use the actual coordinate rows in the workflow log; they do not identify the two distinct integral plane orbits of type $AAA$ or $ADD$ from the finite type alone. Their distinction is instead supplied by the public integral orbit computation and the separate decorated-plane graph comparison.

::: {.definition #def:stabilizer-congruence-data title="The congruence data of a lattice stabilizer" defines="$e_1$; $e_2$; $\pi_m$; $\bar L_m$; $\bar K_m$; $\bar H_m$"}

Let $V$ be a finite-dimensional vector space over $\bQ$ with a @{term:def:polarization/nondegenerate} symmetric bilinear form $\beta$.
Let $L\subseteq V$ be an integral nondegenerate lattice, so $L\subseteq L^\sharp$, and let $M\subseteq V$ be a @{term:def:module-subcategories} full $\bZ$-submodule with $L\subseteq M$.
The form need not be integral on $M$, and $M$ need not be contained in $L^\sharp$; @ex:non-integral-invariant-module is an instance of the commensurability contract in which both fail.
Let $G\leq\Orth(V)$ be a subgroup preserving $M$, so $gM=M$ for every $g\in G$.
Since $M$ and $L^\sharp$ are @{term:def:module-subcategories} full $\bZ$-submodules of $V$, their intersection is full and of finite @{term:def:index} in each, so the two quotients
$$ M/L,\qquad L^\sharp/(L^\sharp\intersect M) $$
are finite abelian @{term:def:group/groups}; put
$$ e_1\definedas\exp(M/L),\qquad e_2\definedas\exp\qty(L^\sharp/(L^\sharp\intersect M)). $$
Then @{term:def:stabilizer-congruence-data} is the least positive integer with $e_1M\subseteq L$, and $e_2$ the least positive integer with $e_2L^\sharp\subseteq L^\sharp\intersect M$, equivalently with $e_2L^\sharp\subseteq M$.
Write $\pi_m\colon G\to\Aut_{\bZ}(M/mM)$ for the reduction modulo $mM$, and for $m$ with $mM\subseteq L$ write $\bar L_m\definedas L/mM$ for the image of $L$ in $M/mM$ and put
$$ \bar K_m\definedas\ker\pi_m,\qquad \bar H_m\definedas\Stab_{\pi_m(G)}(\bar L_m). $$
The $\bZ$-module $L^\sharp/L=A_L$ has the @{term:def:discriminant/bilinear-discriminant-form} of @def:discriminant, and $\rho_L$ denotes the @{term:def:discriminant-rep/bilinear-discriminant-representation} of @def:discriminant-rep; if $L$ is even, $A_L$ also has the quadratic refinement $q_L$ and $\rho_L=j_q\circ\rho_{L,q}$ is the composite of the quadratic representation (@def:discriminant-rep) with the forgetful monomorphism.
:::

::: {.example #ex:non-integral-invariant-module title="The invariant module need not be integral, nor contained in the dual of $L$"}

Let $L=U=\bZ e\oplus\bZ f$ with $\beta(e,f)=1$, so that $L$ is unimodular and $L^\sharp=L$, and let $g$ be the rational map $g(e)=f/2$, $g(f)=2e$.
It is an isometry: $(f/2,f/2)=(2e,2e)=0$ and $(f/2,2e)=1=\beta(e,f)$, and $g^2=\id$.
Then
$$ M\definedas L+gL=\bZ e\oplus\bZ\qty(f/2) $$
is a @{term:def:module-subcategories} full $\bZ$-submodule containing $L$ with $gM=M$, and $M/L\cong\bZ/2$, so the triple $(G,M,L)$ with $G=\generators{g}$ satisfies the module contract of @def:stabilizer-congruence-data.
But $\beta(e,f/2)=1/2$, so $M$ is not integral, and $f/2\notin L=L^\sharp$, so $M$ is not contained in $L^\sharp$; a quotient of $L^\sharp$ by $M$ is therefore not defined, which is exactly the case that the exponent $\exp(L^\sharp/(L^\sharp\intersect M))$ of @def:stabilizer-congruence-data covers.
The exponents of the definition are $e_1=\exp(M/L)=2$ and $e_2=\exp\qty(L^\sharp/(L^\sharp\intersect M))=1$, the latter because $L^\sharp\intersect M=L\cap M=L$; the modulus condition $mM\subseteq e_2L=L$ holds for $m=2$.
:::

::: {.lemma #lem:orbit-permutation-not-module-action title="The action on the orbit of submodules is not the module action"}

Let $m\geq1$ with $mM\subseteq L$, let $\Sigma_m\definedas\pi_m(G)\bar L_m$ be the @{term:def:group-orbit/orbit} of $\bar L_m$ in $M/mM$ under the finite image $\pi_m(G)$, and let
$$ \sigma_m\colon G\too\Sym(\Sigma_m) $$
be the action on that orbit, with @{term:def:kernel-cokernel} $\kappa_m\definedas\ker\sigma_m$.
Then:

1. $\bar K_m\subseteq\kappa_m$;
2. if $L=M$, then $\bar L_m=M/mM$ is the whole module, $\Sigma_m$ is a single point, and $\kappa_m=G$ for every $m$, whereas $\bar K_m=\ker\pi_m$ is a proper subgroup of $G$ as soon as $\pi_m$ is nontrivial;
3. $\sigma_m$ neither proves $\bar K_m\subseteq\ker\rho_L$ nor defines a map to $\Orth(A_L)$.
:::

::: {.proof}

An element of $\bar K_m$ acts trivially on $M/mM$, hence fixes every element of $\Sigma_m$, which is item 1.

For item 2, if $L=M$ then $\bar L_m=L/mM=M/mM$ is the whole of $M/mM$, whose orbit is itself; so $\Sigma_m$ is a single point, $\sigma_m$ is trivial, $\kappa_m=G$, and $\bar K_m$ is the congruence subgroup modulo $mM$, a proper subgroup of $G$ when $\pi_m$ is nontrivial.

Item 3 is then immediate in general and follows from an explicit element for the lattice $T_\En = U\oplus E_{10}(2)$ of @sec-lattices: let $N=T_\En$, $L=M=N$ and $m=2$, so that $\kappa_2=\Orth(N)$ by item 2; the isometry interchanging $e'\leftrightarrow f'$ in the summand $U(2)$ and fixing $U\oplus E_8(2)$ is integral and carries the class of $e'/2$ to the class of $f'/2$, so it acts nontrivially on $A_N$ while lying in $\kappa_2$.
Hence an element of $\kappa_m$ need not act trivially on $A_L$, and passing to the permutation image loses the module action that $\Phi_m$ is defined on.
:::

::: {.lemma #lem:congruence-stabilizer-preimage title="The integral stabilizer is an exact residue preimage"}

Let $m\geq1$ satisfy $mM\subseteq L$.
Then $\bar L_m$ is a submodule of $M/mM$, the finite @{term:def:group/group} $\pi_m(G)$ acts on $M/mM$, and
$$ \Stab_G(L)=G\intersect\pi_m^{-1}\bigl(\bar H_m\bigr). $$
:::

::: {.proof}

Since $mM\subseteq L\subseteq M$, the submodule $\bar L_m$ is defined.
If $gL=L$, then $\pi_m(g)\bar L_m=\overline{gL}=\bar L_m$, so $\Stab_G(L)\subseteq G\intersect\pi_m^{-1}(\bar H_m)$.

Conversely let $g\in G$ with $\pi_m(g)\bar L_m=\bar L_m$, that is $gL+mM=L$.
Since $mM\subseteq L$ one has $L+mM=L$, so the equality reads $gL\subseteq L$; and $gL\subseteq M$ because $gM=M$ and $L\subseteq M$.
A $\bQ$-linear automorphism of $V$ carries lattices to lattices of @{term:def:covolume} scaled by $\abs{\det g}$, and $\det g=\pm1$ for an isometry of a @{term:def:polarization/nondegenerate} form, so $[L:gL]=\abs{\det g}=1$ and $gL=L$.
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
The set $\theset{m\geq1\st mM\subseteq N}$ for a lattice $N$ with $N\subseteq M$ is the set of multiples of $\exp(M/N)$; take $N=e_2L$.
Finally $e_1e_2M=e_2\qty(e_1M)\subseteq e_2L$ because $e_1M\subseteq L$, and for $L=M$ one has $e_1=1$.
:::

::: {.theorem #thm:stabilizer-discriminant-image title="The discriminant image of an integral stabilizer, computed from one finite quotient"}

Let $m\geq1$ satisfy $mM\subseteq e_2L$, so that @cor:stabilizer-modulus gives $\bar K_m\subseteq\Stab_G(L)\intersect\ker\rho_L$.
Let $\bar H_m=\Stab_{\pi_m(G)}(\bar L_m)$ be the orbit-point @{term:def:group-orbit/stabilizer} of $\bar L_m$ inside the finite image $\pi_m(G)\leq\Aut_{\bZ}(M/mM)$ of the module action: the stabilizer is taken in that image, not in $\Aut_{\bZ}(M/mM)$ and not in the permutation image of $\pi_m(G)$ on the @{term:def:group-orbit/orbit} of $\bar L_m$.
Then:

1. $\Stab_G(L)=G\intersect\pi_m^{-1}(\bar H_m)$, so the integral stabilizer is the exact preimage of the finite orbit-point stabilizer;
2. the assignment
$$ \Phi_m\colon\bar H_m\too\Orth(A_L),\qquad \pi_m(g)\longmapsto\rho_L(g) $$
is a well-defined @{term:def:group/group} homomorphism, with @{term:def:kernel-cokernel} $\pi_m(\Stab_G(L)\intersect\ker\rho_L)$;
3. $\Phi_m(\bar H_m)=\rho_L(\Stab_G(L))$; and if $\bar h_1,\dots,\bar h_r$ generate $\bar H_m$ and $g_i\in G$ is any lift of $\bar h_i$, then
$$ \rho_L(\Stab_G(L))=\generators{\rho_L(g_1),\dots,\rho_L(g_r)}\leq\Orth(A_L); $$
4. every lift $g_i$ is an integral self-isometry of $L$, so the endomorphism case of the discriminant morphism applies to $\restrictionof{g_i}{L}\colon L\to L$.

If $L$ is even, the same assignment lands in $\Orth(A_{L,q})$: an isometry stabilizing $L$ preserves $\beta$ and hence the @{term:not:lattice-basic-invariants} of every element of $L^\sharp$, so it preserves the quadratic refinement $q_L$, and $\Phi_m$ is $\Phi_{m,q}$ followed by the forgetful monomorphism of @def:discriminant-rep.
:::

::: {.proof}

Item 1 is @lem:congruence-stabilizer-preimage applied at the modulus $m$.

For item 2, let $g\in G$ with $\pi_m(g)\in\bar H_m$; by item 1 $g\in\Stab_G(L)$, so $\rho_L(g)$ is defined.
If $g'\in G$ is another lift of the same element, then $\pi_m(g^{-1}g')=\id$, that is $g^{-1}g'\in\bar K_m$, and $\bar K_m\subseteq\ker\rho_L$ by @cor:stabilizer-modulus, so $\rho_L(g)=\rho_L(g')$.
Multiplicativity of $\rho_L$ gives that of $\Phi_m$, and $\Phi_m(\bar h)=\id$ holds exactly when the coset $\pi_m^{-1}(\bar h)\intersect\Stab_G(L)$ meets $\ker\rho_L$, which is the displayed kernel.

Item 3 follows from item 1: $\rho_L(\Stab_G(L))=\rho_L(\pi_m^{-1}(\bar H_m)\intersect G)=\Phi_m(\bar H_m)$, and $\bar H_m$ is generated by the $\bar h_i$, so its image is generated by the $\rho_L(g_i)$.

For item 4, use item 1: an element of $G$ preserving $L$ restricts to an isometry $L\to L$ of lattices, and $\rho_L$ of @def:discriminant-rep is that restriction's discriminant morphism.
:::

::: {.theorem #thm:discriminant-transport-functor title="The discriminant isometries of the orbit lattices form a functor of the action groupoid"}

Let $\mathcal O=G\cdot L$ be the @{term:def:group-orbit/orbit} of $L$ under $G$, regarded as the object set of the translation groupoid $G\ltimes\mathcal O$, whose morphisms $L_0\to L_1$ are the elements $g\in G$ with $gL_0=L_1$.
For $g\in G$ and a full lattice $L_0\subseteq V$:

1. $(gL_0)^\sharp=g\qty(L_0^\sharp)$, and
$$ \alpha_g(L_0)\colon A_{L_0}\isoto A_{gL_0},\qquad [y]\longmapsto[gy] $$
is a well-defined @{term:def:isomorphism-of-objects/isomorphism} of discriminant forms;
2. $\alpha_{\id}(L_0)=\id$ and $\alpha_{g_1g_2}(L_0)=\alpha_{g_1}(g_2L_0)\circ\alpha_{g_2}(L_0)$;
3. if $gL_0=L_0$, then $\alpha_g(L_0)=\rho_{L_0}(g)$;
4. $\alpha_g(L_0)$ is the discriminant morphism of the isometry of lattices $g|_{L_0}\colon L_0\to gL_0$.

Hence $L_0\mapsto A_{L_0}$, $g\mapsto\alpha_g$ is a functor from $G\ltimes\mathcal O$ to the groupoid of discriminant forms with isometries, and the discriminant construction is natural in the lattice variable, not only for self-isometries.
:::

::: {.proof}

For $y\in(gL_0)^\sharp$ one has $\beta(y,gL_0)\subseteq\bZ$, that is $\beta(g^{-1}y,L_0)\subseteq\bZ$, that is $g^{-1}y\in L_0^\sharp$; so $(gL_0)^\sharp=gL_0^\sharp$, and $gy$ depends only on the class of $y$ modulo $L_0$.
Form preservation $\beta(gy,gy')=\beta(y,y')$ gives that $\alpha_g(L_0)$ is an isometry of $A_{L_0}$ onto $A_{gL_0}$ for the bilinear forms, and $(gy)^2=y^2$ for the quadratic refinements of @def:discriminant.
Functoriality is immediate from $g_1(g_2y)=(g_1g_2)y$; for a self-isometry, $\alpha_g(L_0)$ is the map of @def:discriminant-rep; and the description $[y]\mapsto[gy]$ is the dual of the inverse of $g|_{L_0}$, which is the discriminant morphism of that isometry.
:::

::: {.corollary #cor:orbit-uniform-modulus title="One modulus serves the whole orbit, and the images are conjugate"}

For $L_0\in\mathcal O$ write $e_2(L_0)\definedas\exp\qty(L_0^\sharp/(L_0^\sharp\intersect M))$, so that $e_2=e_2(L)$. Let $m\geq1$ with $mM\subseteq e_2(L)L$. Then for every $L_0\in\mathcal O$:

1. $mM\subseteq e_2(L_0)L_0$, so $\bar K_m\subseteq\Stab_G(L_0)\intersect\ker\rho_{L_0}$ and @thm:stabilizer-discriminant-image applies at $L_0$;
2. $\rho_{L_0}(\Stab_G(L_0))=\Phi_{L_0,m}\bigl(\Stab_{\pi_m(G)}(\bar L_{0,m})\bigr)$;
3. for $g\in G$, $\rho_{gL_0}(\Stab_G(gL_0))=\alpha_g(L_0)\rho_{L_0}(\Stab_G(L_0))\alpha_g(L_0)^{-1}$, and $\Stab_G(gL_0)=g\Stab_G(L_0)g^{-1}$.

In particular $e_2(L_0)=e_2(L)$ for every $L_0\in\mathcal O$, and the finite quotient $\pi_m(G)$ computes the discriminant image of the @{term:def:group-orbit/stabilizer} at every lattice of the @{term:def:group-orbit/orbit} at once.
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
If $L_1,L_2\in\mathcal O$ have equal images, then $L_1+mM=L_2+mM$, and $L_i+mM=L_i$ because $mM\subseteq L_i$; hence $L_1=L_2$.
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
Since $mM\subseteq e_2L\subseteq L$, @lem:orbit-reduction-injective identifies $\mathcal O$ with the set of the $\bar L_{0,m}$, and the first two statements make the assignment on morphisms well defined.
:::

::: {.lemma #lem:schreier-stabilizer title="Schreier generators for the stabilizer of a point"}

Let a @{term:def:group/group} $G$ act on a set $\Sigma$, let $S\subseteq G$ satisfy $G=\generators{S}$ and $S^{-1}=S$, let $\alpha\in\Sigma$, and for each $\beta$ in the @{term:def:group-orbit/orbit} $G\alpha$ choose $t_\beta\in G$ with $t_\beta\alpha=\beta$ and $t_\alpha=\id$.
Then
$$ \Stab_G(\alpha)=\generators{t_{s\beta}^{-1}\,s\,t_\beta\st s\in S,\ \beta\in G\alpha}. $$
:::

::: {.proof}

Each $t_{s\beta}^{-1}st_\beta$ carries $\alpha$ to $t_{s\beta}^{-1}(s\beta)=\alpha$, so the right-hand group lies in $\Stab_G(\alpha)$.

Conversely let $g\in\Stab_G(\alpha)$.
Since $S^{-1}=S$ and $G=\generators{S}$, write $g$ as a word in the letters of $S$ and write it in decreasing @{term:def:index} order,
$$ g=s_r\,s_{r-1}\cdots s_1,\qquad s_i\in S; $$
put $g_0\definedas\id$, $g_i\definedas s_i g_{i-1}=s_i\,s_{i-1}\cdots s_1$ and $\beta_i\definedas g_i\alpha$, so that each $g_i$ is an initial segment of the word for $g$ read from the right.
Then
$$ s_i\beta_{i-1}=s_i\,g_{i-1}\alpha=g_i\alpha=\beta_i=t_{\beta_i}\alpha, $$
so $k_i\definedas t_{\beta_i}^{-1}s_it_{\beta_{i-1}}$ is one of the displayed elements.
The product taken in decreasing index order telescopes,
$$ k_r\,k_{r-1}\cdots k_1=\qty(t_{\beta_r}^{-1}s_rt_{\beta_{r-1}})\qty(t_{\beta_{r-1}}^{-1}s_{r-1}t_{\beta_{r-2}})\cdots\qty(t_{\beta_1}^{-1}s_1t_{\beta_0})=t_{\beta_r}^{-1}\,s_r s_{r-1}\cdots s_1\,t_{\beta_0}=t_{\beta_r}^{-1}\,g\,t_{\beta_0}, $$
and $\beta_r=g\alpha=\alpha$ because $g\in\Stab_G(\alpha)$, so $t_{\beta_r}=t_\alpha=\id$ and $t_{\beta_0}=t_\alpha=\id$; hence $k_r\cdots k_1=g$.
So $g$ lies in the displayed subgroup.
:::


::: {.theorem #thm:integral-maximal-isotropic-stabilizer-family title="Complete integral generators for a maximal isotropic plane and its flags"}

Let $L$ be any even integral nondegenerate lattice of signature $(2,n)$, let $P\subset L$ be a primitive totally isotropic plane, and let $x$ denote either $P$ or a flag $\ell\subset P$ of a primitive line. Set $V=L\otimes\QQ$ and $D=(P^\perp\cap L)/P$. There is a finite, exact construction of a generating family of the actual integral group $\Stab_{\Orth(L)}(x)$ from these data, using integral linear algebra, a finite search in the definite lattice $D$, and one finite lattice-orbit Schreier construction. For any specified subgroup of the finite discriminant group and any specified subgroup of the joint determinant and real spinor character image, the same construction gives complete integral generators of the intersection of this stabilizer with their preimages. In particular this applies to every primitive isotropic plane and flag of $T_\En$ and $T_\Co$, for the arithmetic polarization groups and their @{term:conv:spinor-positive-subgroup/spinor-positive-subgroups}, without supposing that the discriminant datum is a complete invariant.

:::

::: {.proof}

Choose a basis $p_1,p_2$ of $P$, with $p_1$ generating $\ell$ in the flag case. Rational linear algebra produces dual @{term:def:isotropic-subspace/isotropic-vectors} $q_1,q_2$ with $(p_i,q_j)=\delta_{ij}$ and $(q_i,q_j)=0$: start with any @{term:def:lattice-discriminant-class/dual-vectors} and subtract half their symmetric Gram matrix times the $p_i$. Let $D_\QQ$ be the perpendicular to the resulting rational hyperbolic space. The projection of $P^\perp\cap L$ onto $D_\QQ$ along $P_\QQ$ identifies its image integrally and isometrically with $D$. This is an even, @{term:def:definiteness/negative-definite} lattice, including the zero lattice if $n=2$. Write $D_0$ for its image and put
$$
M_0=\bigoplus_i\ZZ p_i\;\oplus D_0\oplus\bigoplus_i\ZZ q_i .
$$
Choose an integer $a\geq1$ with $aM_0\subseteq L\subseteq a^{-1}M_0$; such an integer is obtained by clearing denominators of the two rational change-of-basis matrices.

We first construct a split lattice preserved by **every** member of the actual stabilizer. In the ordered blocks $p,D_0,q$, an isometry $g$ preserving $P$ is block upper triangular because it preserves $P_\QQ^\perp$. Its diagonal blocks are $A,C,A^{-t}$, where $A\in GL_2(\ZZ)$ is its action on $P$, and $C\in\Orth(D_0)$ is its induced action on $(P^\perp\cap L)/P$. The last block follows from the dual pairings $(p_i,q_j)=\delta_{ij}$. If $gL=L$, then $g(aM_0)\subset L\subset a^{-1}M_0$, so every matrix entry in the three strictly upper blocks is in $a^{-2}\ZZ$. The same statement holds for $g^{-1}$. Consequently both preserve the split lattice
$$
M_1=\bigoplus_i\ZZ(p_i/a^4)\;\oplus a^{-2}D_0\oplus\bigoplus_i\ZZ q_i.
$$
Indeed the $p$ component of $g(a^{-2}D_0)$ is in $a^{-4}P$, the $D_0$ component of $g(q_i)$ is in $a^{-2}D_0$, and the $p$ component of $g(q_i)$ is in $a^{-2}P\subset a^{-4}P$. The diagonal actions preserve the respective blocks. Multiplying the bilinear form by $a^4$ identifies $M_1$ with $U\oplus U\oplus D$: the indicated @{term:def:lattice-discriminant-class/dual-vectors} now pair to one, and the $D$ Gram is unchanged. Scaling a form by a positive rational constant does not change its isometries or the component character. The enlargement is a rational calculation, not a substitution of the original integral group.

Let $G$ be the stabilizer in $\Orth(M_1)$ of the rational plane, and, in the flag case, also of the rational line. We give a finite integral generating family of $G$. In the split basis write $u_i=p_i/a^4$, $v_i=q_i$, and use the scaled form in the following formulas. The Levi actions are
$$
A\oplus C\oplus A^{-t},\qquad C\in\Orth(D),\quad A\in GL_2(\ZZ).
$$
For the flag, $A$ is precisely upper triangular with diagonal entries $\pm1$. In the plane case take the swap of the two basis vectors, the upper unit shear, and one diagonal sign change as generators of $GL_2(\ZZ)$; Euclidean column reduction generates $SL_2(\ZZ)$ by the two unit shears, and the sign change supplies the other coset. In the flag case take the two diagonal sign changes and the upper unit shear. For $\Orth(D)$, enumerate, for each basis vector, all vectors of its prescribed norm in the @{term:def:definiteness/negative-definite} integral lattice, retain the tuples having the original pairwise Gram entries and determinant $\pm1$, and take that finite group as the family. This enumeration terminates: the norm bounds cut out bounded ellipsoids, with finitely many lattice points. In rank zero use the identity.

For the unipotent radical take, for each $i=1,2$ and each member $d$ of an integral basis of the @{term:def:even-lattice} $D$, the transvection $E_{u_i,d}$, given by
$$
E_{u_i,d}(v_i)=v_i+d-(d,d)u_i/2,\qquad
E_{u_i,d}(y)=y-(d,y)u_i\quad(y\in D)
$$
and the identity on $u_1,u_2,v_j$ for $j\ne i$. Also take the central shear $v_1\mapsto v_1+u_2$, $v_2\mapsto v_2-u_1$, fixing the other basis vectors. These are integral because $D$ is even, and their form equations follow by pairing the indicated images. To prove completeness, cancel the Levi part of any member of $G$. Its residual action fixes both $u_i$ and is the identity on the $D$ quotient. Each $v_i$ has a $D$ component $d_i\in D$. Transvections cancel these two components (they are additive in their $D$ parameter and the two cancellations do not change the other $D$ component). Orthogonality to the resulting images of the $v_i$ forces the image of each $D$ vector to be that vector. Finally $v_i\mapsto v_i+\sum_j c_{ji}u_j$, with $c_{ij}+c_{ji}=0$ by orthogonality; thus the remaining map is a power of the central shear. This proves generation for the plane and for the flag, with no additional source theorem about their integral parabolics.

The actual integral stabilizer is now exactly
$$
\Stab_{\Orth(L)}(x)=\Stab_G(L).
$$
One inclusion was proved by constructing $M_1$; conversely a member of $G$ stabilizing $L$ restricts to an integral isometry of $L$ and preserves $P=P_\QQ\cap L$ and, in the flag case, $\ell=\ell_\QQ\cap L$, by primitivity. Choose $b\geq1$ with $bM_1\subseteq L\subseteq b^{-1}M_1$. The ambient lattice $M=b^{-1}M_1$ is preserved by $G$, and $b^2 M\subseteq L\subseteq M$. Apply @lem:congruence-stabilizer-preimage at modulus $b^2$ and @lem:schreier-stabilizer to the orbit of $L/b^2M$ in $M/b^2M$. Enumerate this finite orbit by the symmetric generating family just proved, keeping integral word representatives $t_p$ of its points (integral on $M$, rational on $V$). For each directed generator edge $p\mapsto sp$, form $t_{sp}^{-1}st_p$. By the Schreier telescoping identity these generate the entire stabilizer of $L$, hence are integral on $L$ and generate precisely the required group. The finite orbit, unlike a list of elements of a discriminant stabilizer, certifies completeness of the integral family.

Finally the @{term:def:discriminant-rep/quadratic-discriminant-representation} of the group just constructed is computed on its actual generators, as in @thm:schreier-discriminant-image. Compute also their determinant and real component characters on the original lattice. For any prescribed subgroup of the product of these finite images take its exact inverse image, again by finite-orbit Schreier generators (the action on cosets of that subgroup in the actual joint image). In particular one can impose separately the discriminant block or polarization condition, determinant, and spinor-positive condition. Neither of the two signs is inferred from the discriminant reduction. All the steps use exact integer or rational linear algebra, definite bounded enumeration, and finite orbit enumeration, so terminate. This gives the stated families; it does not assert that the size of this construction is suitable for every numerical computation, or that an existing software routine performs it.

:::

::: {.theorem #thm:smith-parabolic-block-decision title="Smith-coordinate lifting and the integral radical lattice"}

Let $P$ be a primitive isotropic plane in a nondegenerate integral lattice $L$. Complete bases in the saturated inclusions $P\subset P^\perp\cap L\subset L$, in the order complement, plane, reduction. Write the Gram matrix as
$$
G=\begin{pmatrix}H&J&K\\J^t&0&0\\K^t&0&A\end{pmatrix}.
$$
Here $J$ is nonsingular of size two and $A$ is nondegenerate. The integral lift of a prescribed plane action $B\in GL_2(\ZZ)$ and quotient action $C\in O(A)$ is decided by two integer congruence kernels and finite row residue tests. In particular, there is no requirement that the mixed block of a lift vanish. The integral translation-parameter lattice of the unipotent radical is computed by two linear congruence kernels, without enumerating its residue classes.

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
For row $v_i$ of $V$, solve $v_iN\equiv F'_i\pmod{d_i}$ by integer linear algebra, adjoining $d_i I$ to the coefficient system. Keep the residues modulo $m_i=d_i$ if $A$ is even or $d_i$ is even, and $m_i=2d_i$ otherwise. Enumerate the projected kernel of the augmented integer matrix on this finite residue module and translate by a particular solution. This gives exactly the allowable row classes. Impose
$$
H'_{ii}-v_i A v_i^t-2v_i K_i'^t\equiv0\pmod{2d_i}.
$$
Changing $v_i$ by $m_i z$ does not change this condition: its norm changes by $2m_i v_i A z^t+m_i^2 z A z^t$, divisible by $2d_i$ by the definition of $m_i$. The linear term has the same divisibility. The only remaining condition is
$$
H'_{12}-v_1 A v_2^t-v_1K_2'^t-K_1'v_2^t\equiv0\pmod{\gcd(d_1,d_2)}.
$$
Both moduli $m_i$ are multiples of this gcd, so the condition is independent of representatives. These three divisibilities are necessary and sufficient for the integral symmetric equation: the diagonal entries are twice $d_i$ times the respective unknowns, and the off-diagonal equation is a single Bézout equation in $d_1,d_2$. Recover $W=D^{-1}(F'-VN)$ and solve for $X'$, then reverse the unimodular transformations. All resulting blocks are integral, and $\det g=\det C=\pm1$. Failure on the full finite row sets proves absence of a lift. Rank zero for $A$ gives just the symmetric equation.

For the radical use column coordinates with identity diagonal blocks, translation parameter $c$ of size $(\operatorname{rank} A)\times2$, and the other blocks $a,\tau$. The equations are
$$
\tau=-J^{-1}c^t A,\qquad Ja+a^tJ^t=Q(c):=-(Kc+c^tK^t+c^tAc).
$$
First compute the lattice $T_0$ of $c$ satisfying the linear congruence $\operatorname{adj}(J)c^t A\equiv0\pmod{|\det J|}$. Let $\Lambda$ be the rank-three image of $a\mapsto Ja+a^tJ^t$ in $\operatorname{Sym}_2(\ZZ)$. On $T_0$ the map $Q$ modulo $\Lambda$ is additive. Indeed for $c,d\in T_0$ the cross term $c^t A d+d^t A c$ is $Jb+b^tJ^t$ with $b=J^{-1}c^t A d$ integral. Hence the parameter lattice is the kernel of the linear homomorphism $T_0\to\operatorname{Sym}_2(\ZZ)/\Lambda$ specified by $Q$ on an integral basis of $T_0$. Both congruence kernels are obtained by adjoining the corresponding modulus times an identity matrix and projecting the integral kernel; the auxiliary coordinates are uniquely determined. Thus the projected integral basis is complete. Each parameter basis vector lifts by the symmetric linear equation, and after cancellation of the parameter the residual element belongs to the central skew kernel. Together with a basis of that kernel these lifts generate the whole radical. This proves completeness without a bound on the number of residue classes.

For illustration, in the basis $(u,v,p,q,d)$ with $J=2I$, $H=0$, $K=(1,0)^t$, $A=(-4)$, the integral involution sending $(u,v,p,q,d)$ to $(-u,v,-p,q,d-p)$ has the stated Gram matrix and fixes the plane. It has $B=\operatorname{diag}(-1,1)$, $C=1$, $Y=0$, $Z=(-1,0)$. Imposing $Z=0$ would instead require $Y=(-1/2,0)^t$. The quotient sign has another integral lift fixing $u,v,p,q$ and sending $d$ to $p-d$. These examples explain why a rational zero-mixed-block normalization is not a criterion for the integral Levi image.

:::


::: {.corollary #cor:complete-integral-plane-parabolic title="The complete integral parabolic from its actual quotient image"}

For a primitive maximal isotropic plane in an integral lattice of signature $(2,n)$, the quotient lattice in @thm:smith-parabolic-block-decision is @{term:def:definiteness/negative-definite} or zero. The integral setwise stabilizer admits the following complete finite generating family: generators of its unipotent radical, integral lifts of generators of the plane projection with quotient action identity, and integral lifts of generators of the actual quotient image. Neither the plane projection nor the quotient image is required to be surjective. The corresponding @{term:def:pointwise-stabilizer-of-sublattice} has a complete generating family consisting of the same radical generators and integral lifts of generators of its actual pointwise quotient image. Both quotient-image indices are exactly computable, including when the images are proper.

:::

::: {.proof}

Use the notation of @thm:smith-parabolic-block-decision and put $d=|\det J|$. For fixed $C$ and fixed determinant sign of $B$, liftability is constant on residue classes modulo $2d^2$. Indeed, if $B'\equiv B\pmod{2d^2}$, their inverse transposes differ by a multiple of $2d^2$ by the adjugate formula for two-by-two unimodular matrices of the same determinant. Hence $U'-U$ is divisible by $2d$, and integrality of $U$ and $U'$ is equivalent. The column lattices of $M=UJ=JB^{-t}$ and $M'=U'J=JB'^{-t}$ both equal $J\ZZ^2$. Keeping $Y$ fixed, the change of $F=K-UKC^t$ is divisible by $2d$ and therefore lies in this column lattice. The new mixed equation has integral solutions. The image of the symmetric equation is unchanged by unimodular column operations on $M$, and the change $\Delta R$ of its right-hand side is symmetric and divisible by $2d$. The integral matrix $(\Delta R/2)M'^{-t}$ has symmetric image $\Delta R$. Applying the same argument in reverse proves equivalence.

In particular the plane projection of the quotient kernel contains the principal congruence subgroup at level $2d^2$, and its membership is decided by the block equations. Enumerating its cosets in $SL_2(\ZZ)$ by the elementary shears terminates. Schreier generators of this finite-index subgroup, and one reversing lift if the reversing component is nonempty, generate the plane projection of the quotient kernel. For prescribed $C$, the liftable plane actions, if nonempty, constitute a coset of that projection (in the row-matrix convention). Testing representatives in both determinant components therefore decides whether $C$ lifts. The radical generators are complete by @thm:smith-parabolic-block-decision. Thus the first two families generate the entire kernel of the quotient action.

Write $F=O(A)$ and let $M\leq F$ be the actual image. The preceding decision is a membership predicate for $M$. The group $F$ is finite, since a definite lattice has finitely many vectors of every fixed norm, and its isometries are determined by images of a basis. If every generator of $F$ lifts then $M=F$. Otherwise enumerate the finite coset space using this exact membership predicate, and use a transversal and Schreier's lemma to obtain generators of $M$. Each of them has an integral lift. For any element of the original parabolic, cancel its quotient action by a word in the lifted generators of $M$, then express the remainder by the first two families. This proves the claim without positing a splitting of the integral extension.

For the @{term:def:pointwise-stabilizer-of-sublattice}, put $B=I_2$ in @thm:smith-parabolic-block-decision. This is an exact membership decision for its quotient image $M_1\leq O(A)$: only the mixed and symmetric integral equations remain, with $U=I_2$. The same finite coset construction in $O(A)$ produces complete generators of $M_1$, and every selected generator admits an actual pointwise integral lift. The kernel of the pointwise quotient action is precisely the radical. Hence its generators and those lifts generate the whole @{term:def:pointwise-stabilizer-of-sublattice} by cancellation. The indices $[O(A):M]$ and $[O(A):M_1]$ follow by counting these finite coset spaces, or by dividing the finite group orders after computing their complete generators. Filtering a generating family of the setwise stabilizer by the pointwise condition does not in general generate the @{term:def:pointwise-stabilizer-of-sublattice}: a product of generators with nonidentity plane actions may have identity plane action. The fixed-$B$ construction avoids that inference.


For explicit proper and coupled images, take $H=0$, $J=2I_2$, $A=-4I_2$. With $K=\operatorname{diag}(1,0)$, the mixed equation modulo two is $K=UKC^t$, with $U$ invertible. Thus $C$ must preserve the kernel of $K$ modulo two; the permutation interchanging the two quotient directions is excluded. Both independent sign changes lift: in the basis $(u,v,p,q,d,f)$, one sends $d$ to $p-d$, the other sends $f$ to $-f$, fixing all remaining basis vectors. Consequently the quotient image is the four-element diagonal sign group in the eight-element signed permutation group. With $K=I_2$ instead, the mixed equation modulo two forces $UC^t=I_2$. A quotient swap cannot lift with identity plane action, but simultaneously swapping $u,v$, $p,q$ and $d,f$ is an integral isometry. The independent quotient signs lift by $d\mapsto p-d$ and $f\mapsto q-f$ with all other basis vectors fixed. Thus the quotient image is all eight elements, even though the pointwise-plane image is proper. These examples distinguish an exact proper quotient image and a coupled image from an incomplete family of generators.

:::

::: {.theorem #thm:schreier-discriminant-image title="The Schreier elements give the discriminant image of the stabilizer"}

Take the data of @def:stabilizer-congruence-data with $m\geq1$ and $mM\subseteq L$, and let $S\subseteq G$ be a finite symmetric generating set: $G=\generators{S}$, $S^{-1}=S$ and $\abs{S}<\infty$.
Let $\Sigma_m$ be the @{term:def:group-orbit/orbit} of $\bar L_m$ in the finite module $M/mM$ under $\pi_m(G)$.
For each $p\in\Sigma_m$ choose $t_p\in G$ with $\pi_m(t_p)\bar L_m=p$ and $t_{\bar L_m}=\id$, and put $L_p\definedas t_pL$; by @lem:orbit-reduction-injective the lattice $L_p$ depends only on $p$.
For $s\in S$ and $p\in\Sigma_m$, with $sp$ denoting the image of $p$ under $\pi_m(s)$, put
$$ k_{s,p}\definedas t_{sp}^{-1}\,s\,t_p. $$
Then:

1. $\pi_m(k_{s,p})$ fixes $\bar L_m$, so $k_{s,p}\in\Stab_G(L)$ by @lem:congruence-stabilizer-preimage, and $k_{s,p}$ is an integral self-isometry of $L$;
2. $\Stab_G(L)=\generators{k_{s,p}\st s\in S,\ p\in\Sigma_m}$;
3. with $L_{sp}\definedas sL_p$, one has $L_{sp}=t_{sp}L$, and
$$ \rho_L(\Stab_G(L))=\generators{\rho_L(k_{s,p})},\qquad \rho_L(k_{s,p})=\alpha_{t_{sp}}(L)^{-1}\circ\alpha_s(L_p)\circ\alpha_{t_p}(L), $$
a composite of discriminant isometries between integral lattices of the orbit $\mathcal O$.
:::

::: {.proof}

For item 1, $\pi_m(k_{s,p})$ carries $\bar L_m$ to $\pi_m(t_{sp})^{-1}\pi_m(s)p=\pi_m(t_{sp})^{-1}(sp)=\bar L_m$; so $k_{s,p}\in\Stab_G(\bar L_m)$, which is $\Stab_G(L)$ by @lem:congruence-stabilizer-preimage at the modulus $m$ with $mM\subseteq L$.

Item 2 is @lem:schreier-stabilizer applied to the action of $G$ on the orbit $\Sigma_m$ of $\bar L_m$: the displayed elements there are exactly the $k_{s,p}$, the orbit of $\bar L_m$ is $\Sigma_m$, and its @{term:def:group-orbit/stabilizer} is $\Stab_G(L)$ by item 1.

For item 3, the lattices $L_{sp}=st_pL$ and $t_{sp}L$ lie in $\mathcal O$, so both contain $mM$ by @lem:orbit-reduction-injective, and both reduce to the submodule $sp$; that lemma then gives $L_{sp}=t_{sp}L$.
Since $k_{s,p}$ stabilizes $L$, $\rho_L(k_{s,p})=\alpha_{k_{s,p}}(L)$ by item 3 of @thm:discriminant-transport-functor, and functoriality of $\alpha$ along $L\xrightarrow{t_p}L_p\xrightarrow{s}L_{sp}\xrightarrow{t_{sp}^{-1}}L$ gives
$$ \alpha_{k_{s,p}}(L)=\alpha_{t_{sp}^{-1}}(L_{sp})\circ\alpha_s(L_p)\circ\alpha_{t_p}(L), $$
with $\alpha_{t_{sp}^{-1}}(L_{sp})=\alpha_{t_{sp}}(L)^{-1}$ because $\alpha_{t_{sp}^{-1}t_{sp}}(L)=\alpha_{\id}(L)=\id$.
The image statement follows from item 2.
:::

::: {.proposition #prop:spinor-congruence-obstruction title="The real spinor character does not descend to the congruence quotient in general"}

Let $m\geq1$ with $mM\subseteq e_2L$ and let $\spinornorm_\bR\colon\Orth(V_\bR)\to\bR^\times/(\bR^\times)^2=\theset{\pm1}$ be the normalized real spinor norm of @def:spinor-norm, restricted to $G\leq\Orth(V)$.

1. The composite $\Stab_G(L)\to\theset{\pm1}$, $g\mapsto\spinornorm_\bR(g)$, factors through $\pi_m$ if and only if $\spinornorm_\bR$ is trivial on $\Stab_G(L)\intersect\bar K_m$.
2. The condition of item 1 fails in general, and it fails for the lattice $T_\En = U\oplus E_{10}(2)$ of @sec-lattices at modulus $2$: with $N=T_\En$, $L=M=N$ and $m=2$, the isometry
$$ \sigma_U=-\id_U\oplus\id_{U(2)}\oplus\id_{E_8(2)}\in\Orth(N) $$
satisfies $\sigma_U\equiv\id\pmod{2N}$ and $\spinornorm_\bR(\sigma_U)=-1$.
Consequently two lifts of one element of $\bar H_2$ can carry opposite spinor signs, and no function of the congruence class alone returns the spinor norm of an element of $\Stab_G(L)$.
3. For every $\Gamma\leq\Orth(N)$ with $\ker\rho\subseteq\Gamma$, the groups $\Gamma$ and $\Gamma^+=\Gamma\intersect\Orth^+(N)$ have the same @{term:def:group-orbit/orbits} on primitive isotropic lines, on primitive isotropic planes and on flags, and each such object has a spinor-negative element of $\ker\rho$ in its @{term:def:group-orbit/stabilizer}.
:::

::: {.proof}

Item 1 is the factorization criterion: $\spinornorm_\bR$ restricted to $\Stab_G(L)$ induces a map on the cosets of $\Stab_G(L)\intersect\bar K_m$ exactly when it is constant on each such coset, that is trivial on that kernel.

For item 2, $\sigma_U$ negates $U$ and fixes the other two summands, so $\sigma_U-\id$ is $-2$ on $U$ and zero elsewhere, and $(\sigma_U-\id)(N)\subseteq 2N$ because $2U\subseteq 2N$; that is $\sigma_U\in\bar K_2$.
Its spinor norm is $\spinornorm_\bR(-\id_U)=[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm, the summand $U$ having @{term:def:maximal-positive-definite-subspace/positive-index} one, and the spinor norm of an @{term:def:orthogonal-sum} is the product of those of the summands.
The choice $L=M=N$, $m=2$ satisfies $mM\subseteq e_2L$ because $e_2=\exp(N^\sharp/N)=2$ and $2N\subseteq 2N$.
At that modulus $\bar K_2$ meets $\Stab_G(L)$ whenever $\sigma_U\in G$, and $\sigma_U\in\Orth(N)$; so with $G=\Orth(N)$ the sign is not a function of $\pi_2(g)$, while $\rho_N$ is one by @cor:stabilizer-modulus.

Item 3 is @thm:enriques-spinor-orbit-agreement, whose proof gives the spinor-negative elements of $\ker\rho$.
:::

## The joint discriminant, determinant and spinor image {#sec-descent-joint}

The discriminant image of @thm:stabilizer-discriminant-image is one of three characters that an integral stabilizer has. The determinant and the real spinor norm are the other two, and the second is what decides the orbit questions of @sec-descent-spinor, $\Orth^+(L)$ being its kernel (@def:lattice-spinor-kernels). By @prop:spinor-congruence-obstruction the spinor sign is not a function of the congruence class in general, and at the lattice of @ex:joint-character-sign-witness neither sign is a function of the discriminant image on the whole group $\Orth(L)$. This section computes the joint image of the three, the sign group that the @{term:def:mm-integral-spinor-data} contributes, and the double-coset count that replaces @thm:descent-double-coset when the signs are not @{term:def:graph-character/graph-characters} of the congruence data. The discriminant formula is always the formula for a group containing $\ker\rho_{L,q}$; @thm:joint-double-coset(3) states when its count is the count for $\Gamma_1$ itself, and @thm:joint-double-coset(4) states the fixed-fibre condition under which the two counts agree even when $\ker\rho_{L,q}\nsubseteq\Gamma_1$, as at @ex:joint-fibre-absorption.

::: {.definition #def:joint-character title="The joint discriminant, determinant and spinor character" defines="$\kappa_L$; $\kappa_{L,q}$; $E_L$; $\epsilon$; $K_\Gamma$; $\Sigma_\Gamma(\kappa)$"}

Let $(V,\beta)$ be a finite-dimensional nondegenerate symmetric bilinear space over $\bQ$ and let $L\subseteq V$ be an integral nondegenerate lattice. Put
$$
\kappa_L\definedas\qty(\rho_L,\ \det,\ \spinornorm_\bR)\colon
\Orth(L)\too\Orth(A_L)\times\theset{\pm1}\times\theset{\pm1},
$$
and, when $L$ is even, $\kappa_{L,q}\definedas(\rho_{L,q},\det,\spinornorm_\bR)\colon\Orth(L)\to\Orth(A_{L,q})\times\theset{\pm1}^2$, so that $\kappa_L=(j_q\times\id)\circ\kappa_{L,q}$ for the forgetful monomorphism $j_q$ of @def:discriminant-rep.

The three components have three different domains:

- $\rho_L$, respectively $\rho_{L,q}$ when $L$ is even, is defined on $\Orth(L)$ and on nothing larger: it needs an isometry carrying $L$ to itself;
- $\det$ is the determinant of the underlying $\bQ$-linear automorphism, defined on all of $\Orth(V)$;
- $\spinornorm_\bR$ is the normalized real spinor norm of @def:spinor-norm, a homomorphism $\Orth(V_\bR)\to\bR^\times/(\bR^\times)^2$ identified with $\theset{\pm1}$, defined on all of $\Orth(V_\bR)$ and so on all of $\Orth(V)$.

Each component is a homomorphism on its domain, so @{term:def:joint-character} is a homomorphism, with kernel
$$
E_L\definedas\ker\rho_L\intersect\ker\det\intersect\ker\spinornorm_\bR\leq\Orth(L)
$$
and finite image. Its projection to the first factor is the discriminant image $\rho_L(\Orth(L))$, which @thm:stabilizer-discriminant-image computes from a finite quotient when the congruence data are present, and its projection to the two sign factors is $\epsilon(\Orth(L))$ for
$$
\epsilon\definedas(\det,\spinornorm_\bR)\colon\Orth(V)\too\theset{\pm1}^2 .
$$
The two projections are not independent in general: the joint image of a subgroup of $\Orth(L)$ need not be the product of its two projections, and $\kappa_L(\Stab_G(L))$ at @ex:joint-character-sign-witness is an instance in which it is not.

For a subgroup $\Gamma\leq\Orth(L)$ write
$$
K_\Gamma\definedas\Gamma\intersect\ker\rho_L,
\qquad
\Sigma_\Gamma(\kappa)\definedas\epsilon\qty(K_\Gamma)\leq\theset{\pm1}^2
$$
for its @{term:def:mm-integral-spinor-data} and for the group of sign values attained by its elements; the sign values attained in the @{term:def:mm-integral-spinor-data} of $\Gamma$ are the elements of $\Sigma_\Gamma(\kappa)$. When $L$ is even there is a second, @{term:def:discriminant-rep/quadratic-discriminant-representation} $\rho_{L,q}$, and then $K_\Gamma=\Gamma\intersect\ker\rho_{L,q}$ as well, because $\rho_L=j_q\circ\rho_{L,q}$ with $j_q$ @{term:def:injective-map/injective}; for odd $L$ only the bilinear form is available, and $K_\Gamma$ is the displayed kernel of $\rho_L$.
:::

::: {.definition #def:graph-character title="Graph characters of congruence data" defines="$N_m$; graph character; graph-characters|graph characters"}

Assume $m\geq1$ with $mM\subseteq L$, so that $\pi_m$ of @def:stabilizer-congruence-data is defined, and put $N_m\definedas\bar K_m\intersect\Stab_G(L)$ for the congruence @{term:def:kernel-cokernel} inside the @{term:def:group-orbit/stabilizer}. A group homomorphism $\chi\colon\Stab_G(L)\to C$, for a group $C$, is said here to *factor through the congruence data* at $m$ when $\chi(N_m)=\{1_C\}$. Equivalently it is constant on the cosets of $N_m$, or $\chi=\bar\chi\circ\pi_m$ on $\Stab_G(L)$ for a unique homomorphism $\bar\chi\colon\bar H_m\to C$, where $\bar H_m=\pi_m(\Stab_G(L))$. For the sign group $C=\{\pm1\}$ such a character is called a @{term:def:graph-character/graph-character} of the data. The equivalences follow from the first isomorphism theorem, since $N_m$ is precisely the kernel of the restricted congruence representation.

Two objects are involved here and they must not be confused. The element $\pi_m(g)$ of $\bar H_m$ is a group element; the vertex $\pi_m(g)\bar L_m$ is a point of the finite action on $M/mM$. For $g\in\Stab_G(L)$ one has $gL=L$, hence $\pi_m(g)\bar L_m=\overline{gL}_m=\bar L_m$: the vertex is the constant $\bar L_m$ on the whole stabilizer, a function of the vertex alone is constant there, and the vertex records only the subgroup $\bar H_m$ that fixes it. A @{term:def:graph-character/graph-character} is a function of the group element $\pi_m(g)$, and its triviality on $N_m$ is a condition on that element.
:::

::: {.theorem #thm:schreier-joint-image title="The joint images of the Schreier generators generate the joint image"}

Take the data of @def:stabilizer-congruence-data with $m\geq1$ and $mM\subseteq L$, let $S\subseteq G$ be a finite symmetric generating set, and let $\Sigma_m$, the transporters $t_p$ and the Schreier generators $k_{s,p}=t_{sp}^{-1}st_p$ be as in @thm:schreier-discriminant-image.

1. Every Schreier generator $k_{s,p}$ is an integral self-isometry of $L$ (@thm:schreier-discriminant-image(1)), so $\kappa_L(k_{s,p})$ is defined, and
$$
\kappa_L(k_{s,p})=\qty(
\alpha_{t_{sp}}(L)^{-1}\circ\alpha_s(L_p)\circ\alpha_{t_p}(L),\quad
\det(t_{sp})^{-1}\det(s)\det(t_p),\quad
\spinornorm_\bR(t_{sp})^{-1}\spinornorm_\bR(s)\spinornorm_\bR(t_p)
).
$$
The last two entries are values of characters at the three rational isometries $t_{sp},s,t_p\in G\leq\Orth(V)$, each taken in its own domain $\Orth(V)$ and $\Orth(V_\bR)$. The first entry is a composite of the transports $\alpha$ of @thm:discriminant-transport-functor between the three lattices $L$, $L_p=t_pL$ and $L_{sp}=t_{sp}L$ of the @{term:def:group-orbit/orbit}, its factors being isometries $A_L\to A_{L_p}$, $A_{L_p}\to A_{L_{sp}}$ and $A_{L_{sp}}\to A_L$ of distinct discriminant groups. No factor of that composite is $\rho_L$ of a rational transporter: $\rho_L(s)$ is defined only when $sL=L$ and $\rho_L(t_p)$ only when $t_pL=L$, and neither needs to hold. What a non-integral $g\in G$ has is the transport $\alpha_g(L)\colon A_L\to A_{gL}$ between two distinct discriminant modules, not an endomorphism of $A_L$.
2. $\kappa_L\qty(\Stab_G(L))=\generators{\kappa_L(k_{s,p})\st s\in S,\ p\in\Sigma_m}$: the joint image of the @{term:def:group-orbit/stabilizer} is generated by the joint images of the Schreier generators.
3. For a word $k=k_{s_r,p_r}\cdots k_{s_1,p_1}$ in the Schreier generators, $\kappa_L(k)=\kappa_L(k_{s_r,p_r})\cdots\kappa_L(k_{s_1,p_1})$. In particular the sign part is multiplicative along words, and two Schreier generators with $\rho_L(k_1)\rho_L(k_2)=\id$ have $k_1k_2\in K_{\Stab_G(L)}$ with $\epsilon(k_1k_2)=\epsilon(k_1)\epsilon(k_2)$.
:::

::: {.proof}

*Item 1.* The Schreier generator $k_{s,p}=t_{sp}^{-1}st_p$ is a product of three elements of $G\leq\Orth(V)$, so its determinant and its spinor norm are the products of the three values, by multiplicativity of $\det$ on $\Orth(V)$ and of $\spinornorm_\bR$ on $\Orth(V_\bR)$ (@def:spinor-norm and @prop:spinor-norm-orientation-classes(3)); its discriminant entry is item 3 of @thm:schreier-discriminant-image. The exclusion of the individual factors is the domain statement of @def:joint-character: for $g\notin\Orth(L)$ no $\rho_L(g)$ exists, whereas the transport $\alpha_g(L)$ does by @thm:discriminant-transport-functor(1).

*Item 2.* $\kappa_L$ is a homomorphism (@def:joint-character) and $\Stab_G(L)=\generators{k_{s,p}\st s\in S,\ p\in\Sigma_m}$ (@thm:schreier-discriminant-image(2)), so the image of the stabilizer is generated by the images of the Schreier generators.

*Item 3.* Multiplicativity of $\kappa_L$, and $\rho_L(k_1k_2)=\rho_L(k_1)\rho_L(k_2)$.
:::

::: {.proposition #prop:joint-character-congruence title="Factorization of the joint representation through congruence data"}

Assume $m\geq1$ with $mM\subseteq e_2L$, so that $N_m=\bar K_m\intersect\Stab_G(L)$ is contained in $\Stab_G(L)\intersect\ker\rho_L$ by @cor:stabilizer-modulus.

1. The discriminant component of $\kappa_L$ factors through the congruence data (@def:graph-character) at every modulus satisfying $mM\subseteq e_2L$: it is the homomorphism $\Phi_m$ of @thm:stabilizer-discriminant-image read on $\pi_m(g)$.
2. The whole character $\kappa_L$ is constant on the cosets of $N_m$ exactly when $\det$ and $\spinornorm_\bR$ are both trivial on $N_m$, and each sign can fail: at $N=T_\En$ with $m=2$ the spinor sign fails (@prop:spinor-congruence-obstruction(2)), and at the lattice of @ex:joint-character-sign-witness with $M=L$, $m=2$ and the integral group of that example both signs fail, the determinant on $s_a$ and the spinor norm on $\sigma$. At the finer modulus used in that example both signs are @{term:def:graph-character/graph-characters} instead; see @ex:joint-character-sign-witness.
3. Consequently the joint image is a subgroup of $\Orth(A_L)\times\theset{\pm1}^2$ — and, when $L$ is even, of $\Orth(A_{L,q})\times\theset{\pm1}^2$ by @def:joint-character — whose discriminant component always factors through the congruence data, whereas its sign characters need not be @{term:def:graph-character/graph-characters}, and @thm:joint-double-coset uses the joint image rather than its first projection in order to keep the sign information that the graph does not determine.
:::

::: {.proof}

Item 1 is items 2 and 3 of @thm:stabilizer-discriminant-image: the assignment $\Phi_m$ is well defined on $\bar H_m$ precisely because the congruence kernel acts trivially on $A_L$.

For item 2, two elements $g,g'\in\Stab_G(L)$ have equal images under $\pi_m$ exactly when $g^{-1}g'\in N_m$; their discriminant components agree by item 1, and their signs agree for all such pairs exactly when both signs are trivial on $N_m$. The two failures are the cited statements: $\sigma_U\in\bar K_2$ with $\spinornorm_\bR(\sigma_U)=-1$ at $T_\En$; and at the example with $L=M$, $m=2$ and $e_2=2$, in the integral group $\widehat G=\generators{\tau,\tau',s_a}\leq\Orth(L)$ used there, the endomorphism $s_a-\id$ is $-2$ on $\bZ a$ and zero on $e,f,b$, while $\sigma-\id$ is $-2$ on $U$ and zero on $a,b$; so $s_a$ and $\sigma=\tau'\tau$ both lie in $\bar K_2\intersect\Stab_{\widehat G}(L)$, with $\det(s_a)=-1$ and $\spinornorm_\bR(\sigma)=-1$. That group has to be chosen integral: the rational generator $g$ of the example does not preserve $M=L$, since $g(e)=f/2\notin L$, so it cannot be used at this modulus.

Item 3 is the definitions of $\kappa_L$ and of a @{term:def:graph-character/graph-character}.
:::

::: {.theorem #thm:kernel-sign-image title="The sign values attained in the discriminant kernel"}

Let $\Gamma\leq\Orth(L)$, let $K_\Gamma$ and $\Sigma_\Gamma(\kappa)$ be as in @def:joint-character, and let $\epsilon=(\det,\spinornorm_\bR)$.

1. The identity-discriminant fibre of the joint image is the joint image of the @{term:def:mm-integral-spinor-data}, and the two occurrences of $\theset{\id}$ in the display below are the same object inside the @{term:def:codomain-of-a-map/codomain} $\Orth(A_L)\times\theset{\pm1}^2$:
$$
\kappa_L(\Gamma)\intersect\qty(\theset{\id}\times\theset{\pm1}^2)=\kappa_L\qty(K_\Gamma)=\theset{\id}\times\Sigma_\Gamma(\kappa),
$$
the last member being a subgroup of $\Orth(A_L)\times\theset{\pm1}^2$ and not a subgroup of $\theset{\pm1}^2$ alone. On it the first coordinate is constant, and the projection $\theset{\id}\times\Sigma_\Gamma(\kappa)\to\Sigma_\Gamma(\kappa)$ is a bijection onto the sign group.
2. $\Sigma_\Gamma(\kappa)$ is one of the five subgroups $\theset{1}$, $\generators{(-1,1)}$, $\generators{(1,-1)}$, $\generators{(-1,-1)}$ and $\theset{\pm1}^2$ of $\theset{\pm1}^2$, with the readings:
   - $\Sigma_\Gamma(\kappa)=\theset{1}$: the @{term:def:mm-integral-spinor-data} of $\Gamma$ attains no nontrivial sign, so both signs are functions of the discriminant image on all of $\Gamma$: equal discriminant images differ by an element of $K_\Gamma$, whose sign pair is then $(1,1)$;
   - $\generators{(-1,1)}$: a kernel element of determinant $-1$ and positive spinor norm, such as a reflection $s_w$ in a vector $w\in L$ of negative square with $\rho_L(s_w)=\id$ (@ex:joint-character-sign-witness takes $w=a$);
   - $\generators{(1,-1)}$: a kernel element of determinant $1$ and negative spinor norm, such as $-\id$ on a unimodular @{term:def:hyperbolic-plane} summand $U$, of @{term:def:maximal-positive-definite-subspace/positive-index} one, with every other summand fixed (@lem:minus-identity-spinor-norm and @lem:split-isometry-spinor-norm), realized at $T_\En$ by $\sigma_U$ (@prop:spinor-congruence-obstruction(2)) and in @ex:joint-character-sign-witness by $\sigma=-\id_U$;
   - $\generators{(-1,-1)}$: a kernel element negative in both signs, as $s_a\sigma$ is in @ex:joint-character-sign-witness;
   - $\theset{\pm1}^2$: the two signs are independent on the @{term:def:mm-integral-spinor-data}, as they are for $\Gamma=\Orth(L)$ at $L=U\perp A_1\perp A_1$ (@ex:joint-character-sign-witness).
3. With the Schreier data of @thm:schreier-joint-image and $\Gamma=\Stab_G(L)$, the group $\Sigma_\Gamma(\kappa)$ is not in general generated by the sign parts of the individual Schreier generators $k_{s,p}$; it is the set of sign parts of those words in the Schreier generators whose discriminant part is the identity, that is
$$
\Sigma_\Gamma(\kappa)=\theset{\epsilon(k)\st k\in\Gamma,\ \rho_L(k)=\id}.
$$
A product of two Schreier generators is a kernel-sign witness whose factors both lie outside $K_\Gamma$ exactly when the pair satisfies
$$
\rho_L(k_1)=\rho_L(k_2)^{-1}\neq\id,\qquad \epsilon(k_1)\neq\epsilon(k_2).
$$
The first condition says $k_1k_2\in K_\Gamma$ together with $k_1,k_2\notin K_\Gamma$, and the second says $\epsilon(k_1k_2)=\epsilon(k_1)\epsilon(k_2)\neq1$, because the elements of $\theset{\pm1}^2$ are their own inverses, so that $\epsilon(k_1)\epsilon(k_2)=1$ holds exactly when $\epsilon(k_1)=\epsilon(k_2)$. The requirement $\rho_L(k_1)\neq\id$ cannot be dropped. At the lattice of @ex:joint-character-sign-witness with $M=L$, $m=2$ and $G_0=\generators{s_a,\sigma}$, both generators act trivially on $L/2L$, so the Schreier @{term:def:group-orbit/orbit} is one point and the Schreier generators are the three elements of the symmetric set $\theset{s_a,\sigma,s_a\sigma}$; the pair $k_1=s_a$, $k_2=\sigma$ has $\rho_L(k_1)=\rho_L(k_2)=\id$, mutually inverse discriminant components, and different sign pairs, yet both factors already lie in the @{term:def:mm-integral-spinor-data}, so it exhibits no product phenomenon at all. Individual Schreier generators, and in particular the elements of the chosen generating set $S$, need not supply a witness; @ex:joint-character-sign-witness is an instance in which none of them does.
:::

::: {.proof}

*Item 1.* For $g\in\Gamma$ the first coordinate of $\kappa_L(g)$ is $\rho_L(g)$, which is $\id$ exactly when $g\in K_\Gamma$; so the intersection is $\kappa_L(K_\Gamma)$, and on it the first coordinate is constant, the two descriptions of $\Sigma_\Gamma$ agree, and the projection to the signs is @{term:def:injective-map/injective} and onto.

*Item 2.* A subgroup of $\theset{\pm1}^2$ is one of the five listed. The readings: the first is the definition; for the second, a reflection $s_w$ has $\det=-1$ and $\spinornorm_\bR(s_w)=[-\beta(w,w)/2]$ (@def:spinor-norm), which is $[1]$ for $w^2<0$; for the third, $-\id$ on a summand of signature $(1,1)$ with the other summands fixed has determinant $(-1)^2=1$ and spinor norm $[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm for that summand and @lem:split-isometry-spinor-norm for the rest; the last two are computations of @ex:joint-character-sign-witness.

*Item 3.* By @thm:schreier-joint-image(2) the joint image $\kappa_L(\Gamma)$ is generated by the $\kappa_L(k_{s,p})$ and by item 1 $\Sigma_\Gamma(\kappa)$ is the part of that image with trivial first coordinate, that is the subgroup generated by the products of their images whose first coordinates multiply to $\id$; by multiplicativity these are exactly the $\epsilon(k)$ for $k\in\Gamma$ with $\rho_L(k)=\id$. The statement about a pair of Schreier generators is @thm:schreier-joint-image(3).
:::

::: {.lemma #lem:joint-fibre-comparison title="When two subgroups have the same orbits"}

Let a group $A$ act transitively on a set $\Omega$, let $\omega_0\in\Omega$ and $B\definedas\Stab_A(\omega_0)$, let $A'\leq A$ be a subgroup, and let $K$ be a normal subgroup of $A$.

1. Every $A'$-orbit is contained in an $A'K$-orbit, so the @{term:def:group-orbit/orbit} sets are related by a surjection $A'\backslash\Omega\twoheadrightarrow A'K\backslash\Omega$; under the identification $\Omega\cong A/B$ this is the comparison of the double-coset families $A'\backslash A/B$ and $A'K\backslash A/B$.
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

Let $L$ be even, let $\Gamma_1\leq\Gamma\leq\Orth(L)$, and let $x$ be an object of one of the kinds of @sec-descent-fibre with datum $D=D(x)$ and nonempty fibre $\mathcal F_{\mathcal X}(D)$ inside $\mathcal X=\Orth(L)\cdot x$. Put $Q=\rho_{L,q}(\Orth(L))$, $F=\Stab_Q(D)$, $S=\rho_{L,q}(\Stab_{\Orth(L)}(x))$, and
$$
A\definedas\rho_{L,q}^{-1}(F),\qquad A_1\definedas\Gamma_1\intersect A,\qquad B\definedas\Stab_A(x),\qquad K\definedas\ker\rho_{L,q},
$$
so that $A$ acts transitively on $\mathcal F_{\mathcal X}(D)$ with point @{term:def:group-orbit/stabilizer} $B$, the fibre being in bijection with $A/B$ (@thm:descent-double-coset). Put
$$
J_1\definedas\kappa_{L,q}\qty(A_1),\qquad
J_D\definedas\kappa_{L,q}\qty(A),\qquad
J_x\definedas\kappa_{L,q}\qty(B),
$$
subgroups of $\Orth(A_{L,q})\times\theset{\pm1}^2$. Assume $E_L\subseteq\Gamma_1$; this holds in particular when $\ker\rho_{L,q}\subseteq\Gamma$ and $\Gamma_1=\theset{g\in\Gamma\st\beta(\epsilon(g))=1}$ for a character $\beta$ of $\theset{\pm1}^2$.

1. The three groups are finite, and the $A_1$-orbits in $\mathcal F_{\mathcal X}(D)$, that is the orbits of $\Gamma_1\intersect\rho_{L,q}^{-1}(F)$, are in bijection with the double cosets $J_1\backslash J_D/J_x$. These are the $\Gamma_1$-orbits of the fibre exactly when $\rho_{L,q}(\Gamma_1)\subseteq F$, that is when $\Gamma_1$ preserves the fibre; otherwise $\Gamma_1$ carries the fibre to other fibres and only $A_1$ acts on this one (@rmk:descent-fibre-scope). This is the **joint-image double-coset formula**.
2. The projection $J_D\to F$, $\kappa_{L,q}(g)\mapsto\rho_{L,q}(g)$, is surjective with kernel $\theset{\id}\times\Sigma_{\Orth(L)}(\kappa)=\kappa_{L,q}(K)$, so the joint image of one discriminant fibre is an extension
$$
1\too\theset{\id}\times\Sigma_{\Orth(L)}(\kappa)\too J_D\too F\too1
$$
of the discriminant stabilizer by the signs in the @{term:def:mm-integral-spinor-data}. This projection is @{term:def:injective-map/injective} exactly when that kernel is trivial, that is when no element of $\ker\rho_{L,q}$ has a nontrivial sign, so $J_D$ is not isomorphic to $F$ in general (@ex:joint-fibre-absorption); the same caveat applies to the projections of $J_1$ and $J_x$ onto the discriminant groups.
3. **When the discriminant double cosets suffice.** Suppose $\ker\rho_{L,q}\subseteq\Gamma_1$. Then $K\subseteq\Gamma_1\intersect A=A_1$, hence $\kappa_{L,q}(K)\subseteq J_1$; write $\Sigma\definedas\theset{\id}\times\Sigma_{\Orth(L)}(\kappa)=\kappa_{L,q}(K)$, a subgroup of the product $\Orth(A_{L,q})\times\theset{\pm1}^2$, and take every quotient in this item in that product. Reduction modulo $\Sigma$ is a bijection of double-coset sets
$$
J_1\backslash J_D/J_x\ \xrightarrow{\ \sim\ }\ (J_1/\Sigma)\backslash(J_D/\Sigma)\big/\qty(J_x\Sigma/\Sigma),
$$
and the three quotient groups are the discriminant ones,
$$
J_1/\Sigma\cong\rho_{L,q}(\Gamma_1)\intersect F,\qquad J_D/\Sigma\cong F,\qquad (J_x\Sigma)/\Sigma\cong S ,
$$
so that under this hypothesis the joint formula of item 1 *is* the discriminant formula $\qty(\rho_{L,q}(\Gamma_1)\intersect F)\backslash F/S$ of @thm:descent-double-coset applied to $\Gamma_1$. The three statements of the second display are isomorphisms of the quotients by $\Sigma$; they are not isomorphisms $J_D\cong F$, $J_1\cong\rho_{L,q}(\Gamma_1)\intersect F$, $J_x\cong S$ of the unquotiented groups, and @ex:joint-fibre-absorption shows the difference. When $\ker\rho_{L,q}\nsubseteq\Gamma_1$, the discriminant formula — which is the formula for the group $A_1K\subseteq A$ containing the kernel — counts the @{term:def:group-orbit/orbits} of that larger group; whether the two counts nevertheless agree at one fixed fibre is item 4.
4. **The fixed-fibre condition.** The family the discriminant formula computes is $A_1K\backslash A/B$, while the joint family is $A_1\backslash A/B$. By @lem:joint-fibre-comparison applied to $\Omega=\mathcal F_{\mathcal X}(D)\cong A/B$ and $B=\Stab_A(x)$, the comparison map from the joint family to the discriminant family is a bijection if and only if
$$
K\subseteq A_1\qty(aBa^{-1})\qquad\text{for every }a\in A=\rho_{L,q}^{-1}(F),
$$
that is, if and only if at every point $y=ax$ of *this* fibre the kernel $K$ is contained in the product of $A_1$ with the stabilizer $aBa^{-1}=\Stab_A(y)$ of that point. The quantifier runs over $a\in A$, hence over the points of the fibre over $D$ alone: the fibre over another datum $D'$ has its own $F'=\Stab_Q(D')$, its own preimage $\rho_{L,q}^{-1}(F')$ and its own point stabilizers, and the criterion there is a separate statement. Kernel containment $K\subseteq A_1$, that is $\ker\rho_{L,q}\subseteq\Gamma_1$, is the sufficient condition of item 3, uniform in $(D,x)$; at one fixed fibre the criterion can hold without it, the part of $K$ missing from $A_1$ being absorbed by the stabilizer of the point, and @ex:joint-fibre-absorption is such a fibre.
:::

::: {.proof}

*Item 1.* By @thm:descent-double-coset the group $A$ acts transitively on $\mathcal F_{\mathcal X}(D)$, with $B$ the stabilizer of $x$, so the $A_1$-orbits in it are the double cosets $A_1\backslash A/B$; these are the $\Gamma_1$-orbits only when $\Gamma_1\subseteq A$. The group $E_L$ is the kernel of $\kappa_{L,q}$ on $\Orth(L)$, so it is normal in $A$ and is contained in $A_1$ by hypothesis; for a normal subgroup $E\subseteq A'$ of a group $A$ acting on a set with point stabilizer $B$, the orbits of $A'$ on $A/B$ are the double cosets $(A'/E)\backslash(A/E)/(BE/E)$, the fibres of $A/B\to A/EB$ being single $E$-orbits. With $A'=A_1$ and $B=\Stab_A(x)$, the quotients $A_1/E_L$, $A/E_L$ and $BE_L/E_L$ are $J_1$, $J_D$ and $J_x$ by the definition of $\kappa_{L,q}$, and all three lie in the finite group $\Orth(A_{L,q})\times\theset{\pm1}^2$.

*Item 2.* The composition $J_D\to F$ is surjective because $\rho_{L,q}(A)=F$, and its kernel is $\kappa_{L,q}\qty(\ker\rho_{L,q})=\theset{\id}\times\Sigma_{\Orth(L)}(\kappa)$ by @thm:kernel-sign-image(1). A surjection of groups with that kernel is the displayed extension, and it is injective exactly when that kernel is trivial, that is when $\kappa_{L,q}(K)=\theset{\id}$: no element of the @{term:def:mm-integral-spinor-data} carries a nontrivial sign. Plain injectivity of $\kappa_{L,q}$ on $K$ is a different condition, independent of this one, asking instead that only $\id\in K$ be mapped to $\id$; it is the displayed kernel, and not that injectivity, that decides the projection.

*Item 3.* Under $K\subseteq\Gamma_1$ one has $K\subseteq A_1$, so $\Sigma=\kappa_{L,q}(K)\subseteq\kappa_{L,q}(A_1)=J_1$. Since $E_L$ is the kernel of $\kappa_{L,q}$ on $\Orth(L)$, the first isomorphism theorem gives $J_D\cong A/E_L$ and $\Sigma\cong K/E_L$, hence $J_D/\Sigma\cong A/K\cong\rho_{L,q}(A)=F$; on $A_1$ the same computation, with $K\subseteq A_1$, gives $J_1/\Sigma\cong A_1/K\cong\rho_{L,q}(A_1)$, and $\rho_{L,q}(A_1)=\rho_{L,q}(\Gamma_1)\intersect F$ because a class lying in $F$ and in the image of $\Gamma_1$ is the image of an element of $\Gamma_1$ that already lies in $\rho_{L,q}^{-1}(F)=A$. For the point stabilizer, $B=A\intersect\Stab_{\Orth(L)}(x)$ has $\rho_{L,q}(B)=F\intersect S=S$ by @lem:stabilizer-image-intersection, applied to $\rho_{L,q}^{-1}(F)$ and $\Stab_{\Orth(L)}(x)$, whose image in $Q$ is $F\intersect S=S$ because $S\leq F$ by @lem:descent-subobject-data; hence $J_x/(J_x\intersect\Sigma)\cong B/(B\intersect K)\cong S$ and $(J_x\Sigma)/\Sigma\cong S$. Finally, for a normal subgroup $\Sigma\subseteq J_1$ of $J_D$, the assignment $J_1gJ_x\mapsto(J_1/\Sigma)(g\Sigma)\qty(J_x\Sigma/\Sigma)$ is a bijection of double-coset sets: it is onto because every double coset of the three quotients is the image of one of $J_D$, and injective because $J_1\Sigma=J_1$ gives $J_1gJ_x\Sigma=J_1gJ_x$, so that equal images force equal double cosets. Composing the two bijections gives $J_1\backslash J_D/J_x\cong\qty(\rho_{L,q}(\Gamma_1)\intersect F)\backslash F/S$, which is the count @thm:descent-double-coset gives for $\Gamma_1$ itself under the same hypothesis.

*Item 4.* Apply @thm:descent-double-coset to $\Gamma_0\definedas A_1K$, which contains $K$: the orbits of $\Gamma_0$ on the fibre are the double cosets $(\Gamma_0\intersect A)\backslash A/B=A_1K\backslash A/B$, and the count is $\qty(\rho_{L,q}(\Gamma_0)\intersect F)\backslash F/S$ with $\rho_{L,q}(\Gamma_0)=\rho_{L,q}(A_1)=\rho_{L,q}(\Gamma_1)\intersect F$. So the family and the count are those of the ordinary discriminant formula, for every $\Gamma_1$ and not only under kernel containment. The identification $\mathcal F_{\mathcal X}(D)\cong A/B$ carries $y=ax$ to the coset $aB$, and the stabilizer in $A$ of $y$ is $aBa^{-1}$; @lem:joint-fibre-comparison applied with $A'=A_1$ and this $K$ therefore gives the criterion, its quantifier over the points of $\Omega$ becoming the displayed quantifier over $a\in A$, and the sufficient condition is item 3 of that lemma.
:::

::: {.example #ex:joint-fibre-absorption title="The line stabilizer absorbs the missing sign, at $L=U$"}

Let $L=U=\bZ e\oplus\bZ f$ with $\beta(e,f)=1$. Then $L$ is unimodular and even, $A_U=L^\sharp/L=0$, so $\Orth(A_U)$ and $\Orth(A_{U,q})$ are trivial, $Q=1$, and $\ker\rho_U=\Orth(U)$. Write $s\definedas s_{e-f}$ for the reflection interchanging $e$ and $f$, so that $\Orth(U)=\theset{\id,-\id_U,s,-s}$ and the sign pairs are

| $h$ | $\id$ | $-\id_U$ | $s$ | $-s$ |
| --- | --- | --- | --- | --- |
| $\epsilon(h)=(\det,\spinornorm_\bR)$ | $(1,1)$ | $(1,-1)$ | $(-1,1)$ | $(-1,-1)$ |

Here $s$ has determinant $-1$ and spinor norm $[-\beta(e-f,e-f)/2]=[1]=1$ because $(e-f)^2=-2$, and $-\id_U$ has determinant $(-1)^2=1$ and spinor norm $[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm, $U$ having positive index one. Hence $E_U=\ker\rho_U\intersect\ker\det\intersect\ker\spinornorm_\bR=\theset{\id}$.

**A fibre on which both counts are one.** The primitive @{term:def:isotropic-subspace/isotropic-vectors} of $U$ are $\pm e,\pm f$, so the primitive isotropic lines are $\bZ e$ and $\bZ f$, and $\Orth(U)\cdot\bZ e=\theset{\bZ e,\bZ f}$. Take $x\definedas\bZ e$, an unoriented line; its datum is $D(x)=\generators{[e/\divisibility_U(e)]}=0$, and the fibre over $0$ is the whole two-point orbit. Take $\Gamma\definedas\Orth(U)$ and $\Gamma_1\definedas\generators{s}$. Then $F=\Stab_Q(0)=1$, $A=\rho_U^{-1}(F)=\Orth(U)$, $A_1=\Gamma_1\intersect A=\generators{s}$, $B=\Stab_A(x)=\theset{\id,-\id_U}$ and $K=\Orth(U)$, and $\ker\rho_U=\Orth(U)\nsubseteq\generators{s}=\Gamma_1$, so the sufficient condition of @thm:joint-double-coset(3) fails. Nevertheless the joint family is $A_1\backslash A/B$, and $A_1\,\id\,B=\theset{\id,s}\theset{\id,-\id_U}=A$ is a single double coset, while the discriminant family is $A_1K\backslash A/B=A\backslash A/B$, also a single double coset: **both counts are one**, and $s$ exchanges the two lines. The fixed-fibre criterion of @thm:joint-double-coset(4) is satisfied here: $B=\theset{\id,-\id_U}$ is central in $A$, and $A_1B=\theset{\id,s}\theset{\id,-\id_U}=A$, so $K=\Orth(U)\subseteq A_1\qty(aBa^{-1})$ for every $a\in A$. What makes the counts agree is the stabilizer and not the kernel: the sign that $\Gamma_1$ omits is supplied by $-\id_U\in B$, which is spinor-negative. A sufficient condition that holds at every fibre is thus not a necessary condition for the equality of one pair of orbit sets.

**The groups are not isomorphic even when the kernel is contained.** Take now $\Gamma=\Gamma_1=\Orth(U)$. Then $\ker\rho_U=\Orth(U)\subseteq\Gamma_1$, so the sufficient condition of @thm:joint-double-coset(3) holds and the two counts agree once more; but $J_D=\kappa_{U,q}\qty(\Orth(U))=\theset{\id}\times\Sigma_{\Orth(U)}(\kappa)=\theset{\id}\times\theset{\pm1}^2$ has four elements while $F=1$: the equality is between subgroups of the product $\Orth(A_{U,q})\times\theset{\pm1}^2$, in which the sign group $\Sigma_{\Orth(U)}(\kappa)=\theset{\pm1}^2$ occupies the second factor. So the projection $J_D\to F$ has all of $J_D$ as its kernel, and $J_D$ is not isomorphic to $F$; the identification is $J_D/\Sigma\cong F=1$, that quotient being taken in the same product, after which the double-coset sets agree. This is why @thm:joint-double-coset(3) is stated with the quotients by $\Sigma$ and not with isomorphisms of the unquotiented groups.
:::

::: {.lemma #lem:sign-kernel-orbits title="The orbits of the kernel of a sign character on a transitive orbit"}

Let a group $A$ act transitively on a nonempty set $\Omega$, let $x\in\Omega$, put $B\definedas\Stab_A(x)$, and let $\chi\colon A\to\theset{\pm1}$ be a homomorphism with kernel $A^+\definedas\ker\chi$.
Then the number of $A^+$-orbits in $\Omega$ is
$$ [\chi(A):\chi(B)], $$
a divisor of $2$, and it is $2$ exactly when $\chi$ is onto and $\chi(B)=\theset{1}$, that is exactly when $\chi(A)=\theset{\pm1}$ and $B\subseteq A^+$; when $\chi(A)=\theset{1}$ there is one orbit.
The formula is computed at the stabilizer in the group that acts: for any subgroup $A'\leq A$, put $A'^+=A'\cap\ker\chi$. On each $A'$-orbit $\Omega'=A'x'\subseteq\Omega$, the number of $A'^+$-orbits is $[\chi(A'):\chi(\Stab_{A'}(x'))]$, and this is not $[\chi(A):\chi(\Stab_A(x'))]$ in general (@ex:sign-sensitive-splitting-u2).
:::

::: {.proof}

The orbit map $a\mapsto ax$ identifies $\Omega$ with $A/B$, and the $A^+$-orbits in $\Omega$ with the double cosets $A^+\backslash A/B$.
Since $A^+=\ker\chi$ is normal in $A$, the rule $A^+aB\mapsto\chi(a)\chi(B)$ is a well-defined map onto the coset set $\chi(A)/\chi(B)$: if $a'=uab$ with $u\in A^+$ and $b\in B$, then $\chi(a')\chi(B)=\chi(a)\chi(b)\chi(B)=\chi(a)\chi(B)$.
It is injective: if $\chi(a')\chi(B)=\chi(a)\chi(B)$, then $\chi(a'^{-1}a)\in\chi(B)$, say $\chi(a'^{-1}a)=\chi(b)$ with $b\in B$, and $u\definedas a'^{-1}ab^{-1}$ has $\chi(u)=1$, so $u\in A^+$ and $a'=ab^{-1}u^{-1}=(ab^{-1}u^{-1}ba^{-1})ab^{-1}\in A^+aB$ by normality.
It is surjective because $\chi(A)$ is the image of $A$.
The cardinality of $\chi(A)/\chi(B)$ is $[\chi(A):\chi(B)]$, where $\chi(B)\leq\chi(A)\leq\theset{\pm1}$, and $\chi(B)=\theset{1}$ exactly when $B\subseteq\ker\chi=A^+$.
:::

::: {.corollary #cor:sign-sensitive-splitting title="Sign-sensitive splitting of a full orbit and of a fixed-datum fibre"}

Let $L$ be even (@def:even-bilinear-form), let $\Gamma\leq\Orth(L)$ contain $\ker\rho_{L,q}$, and let $\beta$ be a character of $\theset{\pm1}^2$ with $\chi\definedas\beta\circ\epsilon$ surjective on $\Gamma$; put
$$ \Gamma_1\definedas\ker\chi=\theset{g\in\Gamma\st\beta(\epsilon(g))=1}, $$
of index two in $\Gamma$.

1. **A full orbit.** Let $x$ be an object of @sec-descent-fibre and $\mathcal O=\Gamma x'\subseteq\Orth(L)\cdot x$ a $\Gamma$-orbit. Then $\mathcal O$ is the union of $[\chi(\Gamma):\chi(\Stab_\Gamma(x'))]$ orbits of $\Gamma_1$, that is of two exactly when $\Stab_\Gamma(x')\subseteq\Gamma_1$ and of one otherwise. Consequently the $\Gamma_1$-orbits in $\Orth(L)\cdot x$ number
$$ \#\theset{\Gamma\text{-orbits in }\Orth(L)\cdot x}+\#\theset{\mathcal O\subseteq\Orth(L)\cdot x:\ \Stab_\Gamma(x_{\mathcal O})\subseteq\Gamma_1}. $$
Equivalently, the splitting occurs exactly when no element of $\Stab_\Gamma(x')$ has $\chi=-1$; and because $\chi$ factors through the two sign coordinates of $\kappa_{L,q}$ via $\beta$, that test is decided on the finite group $\kappa_{L,q}\qty(\Stab_\Gamma(x'))$.

2. **A fixed-datum fibre.** Let $D$ be a datum of @sec-descent-fibre with nonempty fibre $\mathcal F_{\mathcal X}(D)=\theset{y\in\mathcal X:\ D(y)=D}$, and put
$$ \Gamma_D\definedas\Gamma\intersect\rho_{L,q}^{-1}\qty(\Stab_Q(D)),\qquad \Gamma_D^+\definedas\Gamma_D\intersect\Gamma_1=\Gamma_D\intersect\ker\chi . $$
The full group $\Gamma$ preserves this fibre exactly when $\rho_{L,q}(\Gamma)\subseteq\Stab_Q(D)$, that is exactly when $\Gamma_D=\Gamma$; in general $g\in\Gamma$ carries the fibre to the fibre over $\rho_{L,q}(g)D$ and $\Gamma$ does not act on this one. The group that acts on it is $\Gamma_D$ (@thm:descent-double-coset), and each $\Gamma_D$-orbit $\mathcal O$ in it splits into
$$ [\chi(\Gamma_D):\chi(\Stab_{\Gamma_D}(x_{\mathcal O}))] $$
orbits of $\Gamma_D^+$, an index computed at $\Gamma_D$ and not at $\Gamma$. Writing $R_D$ for representatives of the $\Gamma_D$-orbits in the fibre, the count is
$ \#\qty(\Gamma_D^+\backslash\mathcal F_{\mathcal X}(D))
=\sum_{y\in R_D}[\chi(\Gamma_D):\chi(\Stab_{\Gamma_D}(y))]
=|R_D|+\#\theset{y\in R_D:\chi(\Gamma_D)=\theset{\pm1},\ \chi(\Stab_{\Gamma_D}(y))=\theset{1}}. $
If $\chi(\Gamma_D)=\theset{1}$ then the second term is zero, not $|R_D|$. When $\Gamma_D=\Gamma$ this is the count for the pair $(\Gamma,\Gamma_1)$ on that fibre.

3. **The two indices differ.** The index of item 2 can be one while the index of item 1 at the same object is two: @ex:sign-sensitive-splitting-u2 is such a fibre, with $L=U(2)$, $\chi=\det$ and $\Gamma=\Orth(L)$. What decides a fibre is the pair $(\Gamma_D,\Gamma_D^+)$: $\chi$ may be trivial on $\Gamma_D$ and nontrivial on $\Gamma$, and the sign that $\Gamma$ attains outside $\Gamma_D$ is then attained on the other fibres.

4. **The spinor case, and which kernel does what.** For the second-factor character $\beta(d,s)=s$ one has $\Gamma_1=\Gamma\intersect\ker\spinornorm_\bR$; item 1 is then the first paragraph of @prop:descent-spinor-fibre and item 2 its second paragraph. Under the hypothesis of this corollary $\ker\rho_{L,q}\subseteq\Gamma_D$, since $\ker\rho_{L,q}\subseteq\Gamma$ and $\ker\rho_{L,q}\subseteq\rho_{L,q}^{-1}\qty(\Stab_Q(D))$; so @thm:descent-double-coset at $\Gamma_D$ computes the $\Gamma_D$-orbits of item 2. The group $\Gamma_D^+$ need not contain $\ker\rho_{L,q}$, but it does contain $E_L=\ker\rho_{L,q}\intersect\ker\det\intersect\ker\spinornorm_\bR$, because $E_L\subseteq\ker\epsilon$ and $\beta$ is a character; so the $\Gamma_D^+$-orbits of item 2 are the double cosets $J_1\backslash J_D/J_x$ of @thm:joint-double-coset(1) at the pair $(\Gamma_D,\Gamma_D^+)$, whose hypothesis $E_L\subseteq\Gamma_D^+$ is thus automatic here.
:::

::: {.proof}

Item 1 is @lem:sign-kernel-orbits applied to the group $\Gamma$ acting transitively on the orbit $\Gamma x'$, and the displayed sum is the sum of the indices over the $\Gamma$-orbits, each summand being $1$ or $2$ because $\chi$ takes values in $\theset{\pm1}$.

Item 2 is the same lemma applied to $\Gamma_D$ acting transitively on each $\Gamma_D$-orbit in the fibre. The whole fibre, not each of its $\Gamma_D$-orbits, is a single orbit of $\rho_{L,q}^{-1}\qty(\Stab_Q(D))$ by @thm:descent-double-coset. The splitting is computed at $\Gamma_D$ because that is the group whose orbits are being split, and $\Gamma_D^+=\ker\qty(\chi|_{\Gamma_D})$. Summing over $R_D$ gives the displayed identity: a summand is two precisely when the restricted character is surjective and its restriction to the point stabilizer is trivial; otherwise it is one.

For the fibre-preservation assertion: by @lem:descent-subobject-data the datum is equivariant, $D(gy)=\rho_{L,q}(g)D(y)$ for $g\in\Orth(L)$, so $g$ carries the fibre over $D$ onto the fibre over $\rho_{L,q}(g)D$. It preserves the fibre exactly when $\rho_{L,q}(g)D=D$ for every $g\in\Gamma$, that is when $\rho_{L,q}(\Gamma)\subseteq\Stab_Q(D)$, which by the definition of $\Gamma_D$ is the condition $\Gamma_D=\Gamma$.

Item 3 is @ex:sign-sensitive-splitting-u2. Item 4: the description of $\Gamma_1$ is the definition of $\chi$; the reduction of the fixed-fibre double cosets is the second paragraph of @prop:descent-spinor-fibre, whose kernel hypothesis is stated there; $\ker\rho_{L,q}\subseteq\Gamma_D$ because both containments displayed hold; and $E_L\subseteq\Gamma_D^+$ because every element of $E_L$ has $\epsilon=(1,1)$, on which $\beta$ is $1$.
:::

::: {.example #ex:sign-sensitive-splitting-u2 title="A fibre whose global index is two and whose restricted index is one: $L=U(2)$"}

Let $L=U(2)=\bZ e\oplus\bZ f$ with $\beta(e,f)=2$, so that $L$ is even (@def:even-bilinear-form), of rank two and signature $(1,1)$.
For $x=\tfrac a2e+\tfrac b2f$ one has $(x,e)=b$ and $(x,f)=a$, so $L^\sharp=\bZ\qty(\tfrac e2)\oplus\bZ\qty(\tfrac f2)$ and $A_L=(\bZ/2)^2$.
With the quadratic form of @def:discriminant,
$$ q_L\qty(\tfrac a2e+\tfrac b2f)=ab\bmod2\bZ,\qquad b_L\qty(\tfrac e2,\tfrac f2)=\tfrac12 , $$
so $q_L([e/2])=q_L([f/2])=0$ and $q_L([(e+f)/2])=1$; the isotropic classes are $0$, $[e/2]$ and $[f/2]$.
The @{term:def:isotropic-subspace/isotropic-vectors} of $L_\bQ$ satisfy $(ae+bf)^2=4ab=0$, so the primitive @{term:def:isotropic-subspace/isotropic-vectors} are $\pm e,\pm f$ and the primitive isotropic lines are $\bZ e$ and $\bZ f$; and $(e,L)=(f,L)=2\bZ$, so
$$ D(\bZ e)=\generators{[e/2]}\ \neq\ \generators{[f/2]}=D(\bZ f), $$
two different subgroups of order two, each equal to its own negative because $A_L$ has exponent two.

1. $\Orth(L)=\theset{\pm\id,\pm\sigma}$ for the swap $\sigma$ of $e$ and $f$. An isometry has a matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ with $2(ax+by)(cx+dy)=2xy$ for all $x,y$, that is $ac=bd=0$ and $ad+bc=1$; if $a=0$ then $bc=1$ and $d=0$, while if $a\neq0$ then $c=0$, $ad=1$ and $b=0$.
2. $\rho_{L,q}(\sigma)$ is the swap of $[e/2]$ and $[f/2]$, and $\rho_{L,q}(-\id)=\id$ because $A_L$ has exponent two; so $\ker\rho_{L,q}=\theset{\pm\id}$ and $Q=\rho_{L,q}\qty(\Orth(L))=\Orth(A_{L,q})=\theset{\id,\text{swap}}$.
3. Take $\Gamma\definedas\Orth(L)$ and $\beta(d,s)\definedas d$, so that $\chi=\det$ and $\Gamma_1=\ker\det=\theset{\pm\id}$ is of index two in $\Gamma$. The full orbit of $x=\bZ e$ is $\mathcal X=\theset{\bZ e,\bZ f}$, and $\Stab_\Gamma(x)=\theset{\pm\id}=\Gamma_1$. By @lem:sign-kernel-orbits the $\Gamma_1$-orbits in $\mathcal X$ number $[\theset{\pm1}:\det(\theset{\pm\id})]=2$: each of the two lines is fixed by $\pm\id$.
4. The fibre over $D\definedas D(\bZ e)$ is $\mathcal F_{\mathcal X}(D)=\theset{\bZ e}$, a single point: $\sigma$ carries $x$ to $\bZ f$ and $\generators{[e/2]}$ to $\generators{[f/2]}\neq D$, so $\Stab_Q(D)=1$ and
$$ \Gamma_D=\Gamma\intersect\rho_{L,q}^{-1}\qty(\Stab_Q(D))=\ker\rho_{L,q}=\theset{\pm\id},\qquad \Gamma_D^+=\Gamma_D\intersect\Gamma_1=\Gamma_D . $$
The determinant of $-1$ in rank two is $+1$, so $\chi$ is trivial on $\Gamma_D$ and the index of @cor:sign-sensitive-splitting(2) is $[\theset{1}:\theset{1}]=1$: **the fibre does not split, although the full orbit does.** In the sum of that corollary $R_D=\theset{\bZ e}$ and the second term is zero, since the restricted character is not surjective.
5. **The two counts are not interchangeable.** The $\Gamma_1$-orbits in the fibre number one, while no $\Gamma$-orbit is contained in the fibre, since $\Gamma\cdot\bZ e=\mathcal X$ and $\bZ f\notin\mathcal F_{\mathcal X}(D)$; so the number of $\Gamma_1$-orbits in a fixed fibre is not the number of $\Gamma$-orbits in that fibre plus a splitting term, and the two numbers are attached to different groups. The pair $(\Gamma,\Gamma_D)$ also separates the two questions "is the datum fixed?" and "is the sign attained?": $\chi$ is trivial on $\Gamma_D$, the stabilizer in $\Gamma$ of the datum, and nontrivial at $\sigma$, which moves that datum to $\generators{[f/2]}$.
:::

::: {.remark #rmk:descent-fibre-scope title="Which group acts: a full orbit, and one datum fibre"}

Two quotients occur on this page and they are taken at different groups. A full orbit is $\Orth(L)/\Stab_{\Orth(L)}(x)$; its $\Gamma$-orbit set is the double coset set $\Gamma\backslash\Orth(L)/\Stab_{\Orth(L)}(x)$, and the @{term:def:mm-integral-spinor-data} is divided out of the left subgroup only when it is contained in it (@cor:descent-full-orbit-double-coset). A fibre over one datum is $\mathcal G_D/\Stab_{\mathcal G_D}(x)$ for $\mathcal G_D=\rho_{L,q}^{-1}\qty(\Stab_Q(D))$, and the subgroup of $\Gamma$ that acts on that fibre is $\Gamma_D=\Gamma\intersect\mathcal G_D$: a $\Gamma$-orbit meets the fibre in a $\Gamma_D$-orbit or in nothing, so a statement about the orbits of $\Gamma$ *in* a fibre is a statement about $\Gamma_D$, and the sign refinement of such a statement is taken at $\Gamma_D^+$ (@cor:sign-sensitive-splitting(2), @ex:sign-sensitive-splitting-u2). Under the equivariant map to finite data the fibre is transported to one datum representative, the stabilizer $F=\Stab_Q(D)$ of that datum is what acts there (@thm:descent-double-coset), and the forgetting maps of @lem:flag-datum-compatibility commute with this reduction, which is what @prop:flag-incidence-bijection and @prop:line-plane-incidence use.
:::

::: {.example #ex:joint-character-sign-witness title="Signs in the discriminant kernel of $U\perp A_1\perp A_1$"}

Let $L=\generators{e,f,a,b}$ with $\beta(e,f)=1$, $\beta(a,a)=\beta(b,b)=-2$ and all other pairings zero, so $L\cong U\perp A_1\perp A_1$ is even of rank $4$, determinant $-4$ and signature $(1,3)$, and $L^\sharp=\generators{e,f,a/2,b/2}$ with $A_L=(\bZ/2)^2$ generated by the classes $\bar a=[a/2]$ and $\bar b=[b/2]$.

**The refinement is not the bilinear form.** One has $q_L(\bar a)=q_L(\bar b)=-1/2$ and $q_L(\bar a+\bar b)=-1$ in $\bQ/2\bZ$, while $b_L(\bar a,\bar a)=b_L(\bar b,\bar b)=1/2$ and $b_L(\bar a,\bar b)=0$. Here $\Orth(A_{L,q})=\theset{\id,\bar\tau}$ for the swap $\bar\tau$ of $\bar a$ and $\bar b$, and $\Orth(A_L)$ is the same two-element group, the bilinear form of this lattice being nondegenerate. The two groups separate on the smaller lattice $L'=\generators{2}\perp\generators{-2}$, where $A_{L'}=(\bZ/2)^2$ with $q_{L'}(x)=(x_1-x_2)/2$: the swap is a bilinear isometry with $q_{L'}\circ\text{swap}=-q_{L'}\neq q_{L'}$, so $\Orth(A_{L'})=\theset{\id,\text{swap}}$ is of order $2$ and $\Orth(A_{L',q})=\theset{\id}$. A count stated in $\Orth(A_L)$ rather than in $\Orth(A_{L,q})$ therefore admits a @{term:def:graph-character/graph-character} that no isometry realizes, which is why @def:joint-character and @thm:joint-double-coset state the refinement throughout.

**The signs.** Let $\sigma\definedas-\id_U$, fixing $a,b$ and negating $e,f$; let $s_a$ be the reflection of @def:spinor-norm in $a$; let $\tau\definedas s_{a-b}$, which interchanges $a$ and $b$ and fixes $e,f$; and put $\tau'\definedas\sigma\tau$. Then

| isometry | $\det$ | $\spinornorm_\bR$ | $\rho_{L,q}$ |
| --- | --- | --- | --- |
| $s_a$ | $-1$ | $+1$ | $\id$ |
| $\sigma=-\id_U$ | $+1$ | $-1$ | $\id$ |
| $\tau=s_{a-b}$ | $-1$ | $+1$ | $\bar\tau$ |
| $\tau'=\sigma\tau$ | $-1$ | $-1$ | $\bar\tau$ |

The reflections $s_a$ and $s_{a-b}$ are in vectors of square $-2$ and $-4$, so their spinor norms are $[-(-2)/2]=[1]$ and $[-(-4)/2]=[2]$, and each has determinant $-1$; $\sigma$ has determinant $(-1)^2=1$ and spinor norm $[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm, since $U$ has positive index one and @lem:split-isometry-spinor-norm disposes of the other summands; $\tau'$ is the product of the commuting isometries $\sigma$ and $\tau$, so its two signs multiply. On the discriminant, $\sigma$ fixes $a/2$ and $b/2$, $s_a$ negates $a/2$ and fixes $b/2$, since $\beta(a,b)=0$, so it fixes both classes, that of $a/2$ because it is its own negative, and $\tau$ interchanges $a/2$ and $b/2$; hence $\rho_{L,q}(\sigma)=\rho_{L,q}(s_a)=\id$ and $\rho_{L,q}(\tau)=\rho_{L,q}(\tau')=\bar\tau\neq\id$. Moreover $\rho_{L,q}(\Orth(L))=\Orth(A_{L,q})$, since $\tau$ realizes the only nontrivial class.

Both $\sigma$ and $s_a$ therefore lie in the @{term:def:mm-integral-spinor-data} of $\Orth(L)$, and
$$
\Sigma_{\Orth(L)}(\kappa)=\theset{\pm1}^2:
$$
the element $(-1,1)$ is $s_a$, the element $(1,-1)$ is $\sigma$, the element $(-1,-1)$ is $s_a\sigma$, and $(1,1)$ is $\id$. This is the last case of @thm:kernel-sign-image(2): the two signs are independent on the @{term:def:mm-integral-spinor-data}.

**The Schreier data.** Put $M\definedas\generators{e,f/2,a,b}$, so $L\subseteq M$, $M/L\cong\bZ/2$ and $e_1=2$; and $L^\sharp\intersect M=L$, so $L^\sharp/(L^\sharp\intersect M)\cong A_L\cong(\bZ/2)^2$ and $e_2=2$ in the notation of @def:stabilizer-congruence-data. The multiples of $\exp(M/2L)=4$ are the admissible moduli; take $m=4$, so $4M\subseteq 2L=e_2L$. Let $G\definedas\generators{g,\tau,\tau'}\cong(\bZ/2)^3$ with $g(e)=f/2$, $g(f)=2e$, $g(a)=a$ and $g(b)=b$. Each of $g,\tau,\tau'$ preserves $M$, and $g=s_{2e-f}$ is a reflection in a vector of square $-4$, so $\det g=-1$ and $\spinornorm_\bR(g)=+1$; and $g\notin\Orth(L)$, since $g(e)=f/2\notin L$, so $\rho_L(g)$ is undefined while these two signs are defined.

The orbit of $\bar L_4$ in $M/4M$ is $\Sigma_4=\theset{p_0,p_1}$ with $p_0=\bar L_4$ and $p_1=\overline{gL}_4\neq p_0$: an element of $gL$ has $e$-coordinate divisible by $2$, an element of $4M$ has $e$-coordinate divisible by $4$, and $e$ has $e$-coordinate $1$, so no $v\in gL$ and $w\in M$ satisfy $v+4w=e$ and $\bar e\in\bar L_4$ is not in $\overline{gL}_4$. Take $t_{p_0}=\id$ and $t_{p_1}=g$. The Schreier generators are

| | $p_0$ | $p_1$ |
| --- | --- | --- |
| $s=g$ | $\id$ | $\id$ |
| $s=\tau$ | $\tau$ | $\tau$ |
| $s=\tau'$ | $\tau'$ | $\tau'$ |

the entries in the column $p_1$ using $g\tau=\tau g$ and $g\tau'=\tau'g$, both of which hold because $g$ fixes $a$ and $b$ and $\sigma$ is central. Hence $\Stab_G(L)=\generators{\tau,\tau'}$ is exactly the group generated by the Schreier generators, which is @thm:schreier-joint-image(2) at these data. For the Schreier generator $k_{\tau,p_1}=g^{-1}\tau g$ the discriminant entry of @thm:schreier-joint-image(1) is the composite $\alpha_g(L)^{-1}\circ\alpha_\tau(gL)\circ\alpha_g(L)$: the two outer factors act as the identity on the classes $[a/2]$ and $[b/2]$ because $g$ fixes $a$ and $b$, and $\alpha_\tau(gL)$ interchanges them, so the composite is $\bar\tau$, as the table says.

**The verdict.** $\kappa_L\qty(\Stab_G(L))=\theset{(1,1,1),(\bar\tau,-1,1),(\bar\tau,-1,-1),(1,1,-1)}$, and the @{term:def:mm-integral-spinor-data} of the stabilizer is $K_{\Stab_G(L)}=\theset{\id,\tau\tau'=\sigma}$ with
$$
\Sigma_{\Stab_G(L)}(\kappa)=\generators{(1,-1)}\cong\bZ/2.
$$
The joint image here is not the product of its two projections: its projection to the discriminant is $\theset{\id,\bar\tau}$, of order $2$, and its projection to the signs is all of $\theset{\pm1}^2$, whereas the joint image has four elements rather than eight. On this stabilizer the determinant is a function of the @{term:def:lattice-discriminant-class/discriminant-class}, taking $-1$ on the two elements with $\rho_{L,q}\neq\id$, while the spinor sign takes both values on each of the two fibres, so the determinant is a function of the @{term:def:lattice-discriminant-class/discriminant-class} and the spinor sign is not. Both signs are @{term:def:graph-character/graph-characters} of the congruence data at this modulus, the stabilizer's congruence kernel $N_4$ being trivial as the next paragraph records, so what fails here is the factorization of the spinor sign through the discriminant image $\rho_{L,q}$, and not its factorization through $\pi_4$. The witness is a product: no element of the chosen generating set $S=\theset{g,\tau,\tau'}$ lies in $K_{\Stab_G(L)}$ — $g$ is not even integral, and $\rho_{L,q}(\tau)=\rho_{L,q}(\tau')=\bar\tau$ — and the only Schreier generators with trivial discriminant part are $k_{g,p_0}=k_{g,p_1}=\id$, which have the trivial sign; yet $\tau\tau'=\sigma$ lies in the kernel with spinor sign $-1$. This is the phenomenon of @thm:kernel-sign-image(3): the two Schreier generators $\tau$ and $\tau'$ have $\rho_{L,q}(\tau)=\rho_{L,q}(\tau')^{-1}=\bar\tau\neq\id$, with equal determinants and opposite spinor norms, so their product is a kernel witness with neither factor in the kernel, while a search over the chosen generating set or over the individual Schreier generators returns none.

**The joint coset formula does not apply to a subgroup of this stabilizer.** Let $h\definedas s_{e-f}s_a$. The reflection $s_{e-f}$ interchanges $e$ and $f$ and fixes $a$ and $b$, while $s_a$ negates $a$ and fixes $e,f,b$; so $h$ interchanges $e$ and $f$, negates $a$ and fixes $b$, has $\rho_{L,q}(h)=\id$ because it negates $a/2$, a class equal to its own negative, and fixes $b/2$, and has $\det h=(-1)(-1)=1$ and $\spinornorm_\bR(h)=[1][1]=1$. Hence $h\in E_L$. On the other hand every element of $\Stab_G(L)=\theset{\id,\tau,\tau',\sigma}$ acts on $U=\generators{e,f}$ as $\pm\id_U$, whereas $h$ acts there as the reflection $s_{e-f}$; so $h\notin\Stab_G(L)$, and $E_L\nsubseteq\Gamma_1$ for every subgroup $\Gamma_1\leq\Stab_G(L)$. The hypothesis $E_L\subseteq\Gamma_1$ of @thm:joint-double-coset therefore fails for a sign-refined subgroup of this stabilizer, and the joint double-coset formula is not available there. What the data above establish is the joint image, its two projections, the sign group $\Sigma_{\Stab_G(L)}(\kappa)=\generators{(1,-1)}$ of the @{term:def:mm-integral-spinor-data}, and the product witness. To invoke the theorem one takes a group containing $\ker\rho_{L,q}$, for instance $\Gamma=\Orth(L)$, with the sign cutout $\Gamma_1=\Gamma\intersect\ker\beta$ of a character $\beta$ vanishing on $\Sigma_\Gamma(\kappa)$; for the spinor refinement $\Gamma_1=\Orth^+(L)$ at this lattice the hypothesis $E_L\subseteq\Orth^+(L)$ holds, the discriminant formula there counts the orbits of the larger group $A_1K$ because $\ker\rho_{L,q}\nsubseteq\Orth^+(L)$, and whether its count agrees at a given fibre is the fixed-fibre criterion of @thm:joint-double-coset(4).

**The coarser congruence data need an integral group.** At $M=L$ the rational generator $g$ does not act: $g(e)=f/2\notin L=M$, so the group $G=\generators{g,\tau,\tau'}$ of the Schreier data above is not a subgroup of $\Orth(M)$ and $\pi_2$ is not defined on it. Take instead $\widehat G\definedas\generators{\tau,\tau',s_a}\leq\Orth(L)$, which contains $\sigma=\tau'\tau$ and preserves $M=L$. Then $e_2=\exp(A_L)=2$, so $m=2$ is admissible, and $N_2=\bar K_2\intersect\Stab_{\widehat G}(L)=\generators{s_a,s_b,\sigma}\cong(\bZ/2)^3$, where $s_b=\tau s_a\tau^{-1}$ negates $b$ and fixes the other basis vectors. Indeed, $\widehat G$ is the direct product of $\generators{\sigma}$ with the signed permutation group $\generators{s_a,s_b,\tau}$ on $\bZ a\oplus\bZ b$: the two sign changes commute, and the swap conjugates one to the other. Reduction modulo $2L$ kills all three sign changes but detects the permutation of $a,b$, so its kernel is exactly the displayed subgroup. The three involutions in the kernel commute and act on independent summands, hence generate $(\bZ/2)^3$. On $N_2$ the determinant is $-1$ at $s_a$ and the spinor norm is $-1$ at $\sigma$, so *both* signs fail to be @{term:def:graph-character/graph-characters} of these data (@prop:joint-character-congruence(2)). At the original data $M$, $m=4$, $G=\generators{g,\tau,\tau'}$ the opposite happens: $N_4=1$, because $\tau-\id$ and $\tau'-\id$ both carry $a$ to $b-a\notin4M$, while $(\sigma-\id)(e)=-2e\notin4M$; these computations exclude every nonidentity element of $\Stab_G(L)=\theset{\id,\tau,\tau',\sigma}$ from $\bar K_4$, so *both* signs are @{term:def:graph-character/graph-characters} there. The failure recorded by the table above is of a different kind, namely that the spinor sign is not a function of the discriminant component $\rho_{L,q}$, the elements $\tau$ and $\tau'$ sharing the class $\bar\tau$ and carrying opposite spinor norms. Whether a sign factors through the congruence representation and whether it factors through the discriminant image are two distinct questions, and this lattice separates their answers.
:::

::: {.remark #rmk:discriminant-form-descent}

At the @{term:def:enriques-lattice} the sufficient condition of @thm:joint-double-coset(3) fails for the spinor refinement, although the hypothesis $E_L\subseteq\Gamma_1$ of the theorem itself does hold for the pair considered there. With $N=T_\En$ the element $\sigma_U=-\id_U\oplus\id_{U(2)}\oplus\id_{E_8(2)}$ is trivial modulo $2N$, hence lies in $\ker\rho_N$ by @cor:stabilizer-modulus at $m=2$, and has determinant $(-1)^2=1$ and spinor norm $-1$ (@prop:spinor-congruence-obstruction(2)); so $\Sigma_{\Orth(N)}(\kappa)$ contains $(1,-1)$ and the spinor sign is not a @{term:def:graph-character/graph-character} at $T_\En$. For a group $\Gamma\leq\Orth(N)$ containing $\ker\rho_N$ — for instance $\Gamma_{\En,2}=\rho^{-1}(M)$ of @prop:sterk-group-identification(2) — the subgroup $\Gamma^+=\Gamma\intersect\Orth^+(N)$ therefore does not contain $\ker\rho_N$, and item 3 does not apply to the pair $(\Gamma,\Gamma^+)$. That pair does satisfy $E_N\subseteq\Gamma^+$, because $E_N\subseteq\ker\spinornorm_\bR$, so the joint formula of item 1 applies; and whether the ordinary discriminant count coincides with it at a given fibre is decided by the fixed-fibre criterion of item 4, whose mechanism is the one of @prop:descent-spinor-fibre: the missing sign is supplied by a spinor-negative element in the stabilizer of the point, and not by the congruence quotient.
:::

## Supporting lift theorems {#sec-descent-eichler}

::: {.proposition #prop:descent-eichler title="Eichler filling"}
Let $L\cong U\perp U_1\perp L_0$ be an @{term:def:even-lattice}, with $U_1$ a second @{term:def:hyperbolic-plane}. If $v,v'\in L$ are @{term:def:primitive-embedding/primitive} @{term:def:orthogonal-complement/isotropic} with $v^*=v'^*$ in $A_L$, then there is $g\in\widetilde{\SO}^+(L)$ with $g(v)=v'$. Consequently, for every $\Gamma\leq\Orth(L)$ with $\widetilde{\SO}^+(L)\subseteq\Gamma$, and every attained descent class $c$, the fibre of primitive @{term:def:isotropic-subspace/isotropic-vectors} with descent class $c$ is a single orbit of $\Gamma_c=\Gamma\cap\rho_{L,q}^{-1}(\Stab_Q(c))$. More generally the $\Gamma$-orbits are precisely the inverse images of $\rho_{L,q}(\Gamma)$-orbits on the attained classes. A fixed-class fibre is itself a $\Gamma$-orbit exactly when $\rho_{L,q}(\Gamma)$ fixes its class.
:::

::: {.proof}
Apply @thm:eichler-criterion, whose hypothesis of evenness is that of @def:descent-class and of this proposition, to $v_1=v$ and $v_2=v'$: both squares are $0$, and $v_1^*=v_2^*$ by hypothesis. The resulting stable special isometry belongs to $\Gamma_c$ and carries any two vectors of the fibre to one another. The equivariance of the descent class shows that $\Gamma_c$ preserves the fibre. If two attained classes are related by $\rho_{L,q}(\gamma)$ with $\gamma\in\Gamma$, apply $\gamma$ to a vector of the first class and then the stable special group in the second fibre. This proves the assertion about whole $\Gamma$-orbits and the fixed-class criterion.
:::
