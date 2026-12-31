# Integral line and plane lifting for the Coble lattice {#sec-o2-lifting}



## The lattice, the two object types, and the four groups {#sec-o2-groups}

Let $B\definedas\latI_{2,9}$ and $T_\Co\definedas B(2)$, so that $T_\Co=\generators{2}\oplus E_{10}(2)$ with $E_{10}=U\oplus E_8$ and $E_8$ @{term:def:definiteness/negative-definite} (@prop:tco-as-twist). This is the @{term:def:lattice/lattice} $N=\generators{2}\oplus E(2)$ of [@DK13, (3.6)], whose classical Coble @{term:def:hsd-period-domain/period} locus is an open subset of $\bD(N)/\Orth(N)$ [@DK13, Proposition 3.2]. In particular, $N$ is the @{term:def:orthogonal-complement/orthogonal-complement} of a $(-2)$-vector in $U\oplus E(2)$, and $N$ is @{term:def:even-lattice/even}, of @{term:def:signature} $(2,9)$ and $2$-elementary with $A_N\cong(\bZ/2)^{11}$ — which is @prop:coble-discriminant-group, $B(2)$ being @{term:def:even-lattice/even} because $B$ is integral. Write $\rho\definedas\rho_{T_\Co}\colon\Orth(T_\Co)\too\Orth(q_{T_\Co})$ for the @{term:def:discriminant-rep/discriminant-representation}, $q\definedas q_{T_\Co}$, $A\definedas A_{T_\Co}=B/2B$, and
$$\mathcal C\definedas\theset{c\in A : q(c)=0,\ c\neq0},$$
the set of $527$ nonzero @{term:def:descent-class/isotropic-classes} (@lem:isotropic-classes-lift(2)). The two object types are the set $\mathcal L$ of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $T_\Co$ and the set $\mathcal P$ of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes (@def:isotropic-subspace); a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line is a $0$-cusp of a quotient of $\bD(T_\Co)$ and a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane a $1$-cusp, so the @{term:def:group-orbit/orbit} counts below are cusp counts, and each names its @{term:def:group/group} (@def:gamma-co-groups); a plane contains @{term:def:saturation/primitive} lines of each of the three nonzero classes of its order-four subgroup $J(P)\leq A$ (@prop:coble-planecusp-finite(1)).

::: {.definition #def:o2-groups title="Four arithmetic groups" defines="$O$; widetilde-o|$\widetilde O$; widetilde-o-plus|$\widetilde O^+$; r-gamma|$R_\Gamma$"}
Let $\bar\rho$ be the @{term:def:discriminant-rep/discriminant-representation} of $T_\Co$ and $P\leq\Orth(q_{T_\Co})$ the @{term:def:group-orbit/stabilizer} of the decomposition $[h/2]^{\perp}=A_{U(2)}\oplus A_{E_8(2)}$ (@prop:gamma-co-images(3)). Put
$$
O\definedas\Orth(T_\Co),\qquad
\widetilde O\definedas\ker\rho,\qquad
\widetilde O^+\definedas\widetilde O\intersect\Orth^+(T_\Co),
$$
where @{term:def:o2-groups/widetilde-o} is the @{term:def:discriminant-rep/discriminant-kernel} and $\widetilde O^+$ its spinor-positive part, $\Orth^+$ being the @{term:def:kernel-cokernel} of the normalized real spinor @{term:def:spinor-norm/norm} (@conv:spinor-positive-subgroup);
and let $R_\Gamma\definedas\bar\rho^{-1}(P)$ be the restricted @{term:def:group-orbit/stabilizer} of @def:gamma-co-groups(4), that is the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\delta)$ in $\Orth(\delta^{\perp T_\En})=\Orth(T_\Co)$ (@prop:gamma-co-images(3)). The four @{term:def:group/groups} of this section are $O$, $\widetilde O$, $\widetilde O^+$ and $R_\Gamma$. They satisfy
$$
\widetilde O^+\leq\widetilde O\leq O,\qquad
\widetilde O^+\leq R_\Gamma\leq O,\qquad
[\widetilde O:\widetilde O^+]=2,\qquad
[O:R_\Gamma]=2^7\cdot17\cdot31=67\,456,
$$
the last by @prop:gamma-co-images(3). The @{term:def:group/groups} $\widetilde O$ and $\widetilde O^+$ have finite @{term:def:index} in $O$: $A=B/2B$ is finite, so $\rho$ has finite @{term:def:codomain-of-a-map/image} and
$$
[O:\widetilde O]=\abs{\im\rho}<\infty,\qquad [O:\widetilde O^+]=2\abs{\im\rho}<\infty .
$$
$\rho(R_\Gamma)=P\neq1$ by @prop:gamma-co-images(3), whereas $\rho(\widetilde O)=\rho(\widetilde O^+)=1$, so $R_\Gamma$ is distinct from both @{term:conv:stable-subgroup/stable} @{term:def:group/groups}. In addition $R_\Gamma$ is not contained in $\Orth^+(T_\Co)$: in $B=U_1\perp U_2\perp\generators{-1}^7$, the element $-\id_{U_2}\perp\id_{U_1\perp\generators{-1}^7}$ is the identity modulo two and has normalized real spinor @{term:def:spinor-norm/norm} $-1$.
:::

::: {.remark #rmk:o2-congruence title="The restricted congruence group"}
The restricted @{term:def:codomain-of-a-map/image} is $R_\Gamma=\rho_{T_\Co}^{-1}(P)=\Gamma^{\mathrm{cong}}_{\Co,2}$ by @prop:gamma-co-images(3) and @prop:coble-cong-point-stabilizer(1). The @{term:def:group-orbit/stabilizer} of $A_{U(2)}\perp A_{E_8(2)}$ @{term:def:group-orbit/preserves} each summand, since their orders $4$ and $256$ differ. Its [comparison]{.other-sense} with the degree-two datum is @prop:gamma-cong-eq-heegner and @prop:direct-eq-heegner. The universal @{term:def:transport-and-monodromy/monodromy-groups} are $O^+$ and $R_\Gamma\cap\Orth^+$ (@thm:gamma-co-is-the-stack-monodromy); their @{term:def:group-orbit/orbit} sets and integral @{term:def:group-orbit/stabilizer} families are given in @thm:o2-positive-parabolic-families.
:::

::: {.remark #rmk:o2-group-list title="Full, stable and restricted groups"}
Restriction from the three Enriques @{term:def:group/groups} gives $R_{\Gamma_\En}=\widetilde\Orth^+(T_\Co)$, $R_{\Gamma^K_\En}=\Orth(T_\Co)$ and $R_{\Gamma_{\En,2}}=R_\Gamma$ (@prop:gamma-co-images). Together with the full @{term:def:discriminant-rep/discriminant-kernel} $\widetilde O$, these are the four @{term:def:group/groups} of @def:o2-groups.
:::

## Integral orbit and stabilizer theorems {#sec-o2-ledger}



| | Statement | Reference |
| --- | --- | --- |
| (L1) | $\ell\mapsto[\ell/2]$, well defined on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, $\Gamma$-equivariant for $\widetilde O^+\leq\Gamma\leq O$, @{term:def:codomain-of-a-map/image} $\mathcal C$ | @lem:o2-line-classmap |
| (L2) | the @{term:def:injective-map/fibres} of (L1) are single $\widetilde O^+$-orbits | @lem:o2-line-classmap(3) |
| (L3) | hence $\Gamma$-orbits of lines $\leftrightarrow$ $\rho(\Gamma)$-orbits on $\mathcal C$, bijectively | @thm:o2-lines(1) |
| (L4) | the decorated pair $(J(P),s(P))$ classifies @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes equivariantly, and is attained | @thm:coble-integral-plane-lifting(1) |
| (L5) | the @{term:def:injective-map/fibres} of (L4) are single $\widetilde O^+$-orbits | @thm:coble-integral-plane-lifting(2) |
| (L6) | the double-coset reduction through the normal subgroup $\widetilde O$ | [@SH23, Lemma 3.6] for $\Gamma\supseteq\widetilde O$, hypotheses verified in @thm:o2-lines(2); for $\widetilde O^+$ the same formula follows directly from (L3), not from that lemma |
| (S1) | $\rho\qty{\Stab_\Gamma(\ell)}=\rho(\Gamma)\intersect\Stab_{\Orth(q)}([\ell/2])$ for lines | @lem:o2-line-stabilizer-image |
| (S2) | $\rho\qty{\Stab_\Gamma(P)}=\rho(\Gamma)\intersect S_{(J(P),s(P))}$ for planes | @lem:coble-plane-stabilizer-descends |
| (C1) | a [complete]{.other-sense} integral family for $\Stab_O(P_0)$ | @thm:o2-plane-family |
| (C2) | a [complete]{.other-sense} integral family for $\Stab_{\widetilde O}(P_0)$ and $\Stab_{\widetilde O^+}(P_0)$ | @thm:o2-plane-family-kernel |
| (C3) | a [complete]{.other-sense} integral family for $\Stab_O(\ell)$ | @thm:o2-line-family and @lem:o2-line-stabilizer-image(2) |
| (C3') | a [complete]{.other-sense} integral family for $\Stab_{\widetilde O}(\ell)$ and for its three character subgroups | @thm:o2-stable-line and @thm:o2-stable-level-two-generation |
| (C4) | a [complete]{.other-sense} integral family for $\Stab_{R_\Gamma}(P)$ | @thm:o2-congruence-family(2), with the transversal of @lem:o2-explicit-transversal |
| (C5) | a [complete]{.other-sense} integral family for $\Stab_{R_\Gamma}(\ell)$ | @thm:o2-congruence-family(1) |
| (U1) | a finite family of integral isometries generating $\Orth(\latI_{1,8})$ | @thm:o2-line-family |
| (U2) | the congruence condition of $R_\Gamma$ inside the line and plane @{term:def:hsd-parabolic-subgroup/parabolics}, generated | @thm:o2-congruence-family |

: Integral @{term:def:group-orbit/orbit} maps and @{term:def:group-orbit/stabilizer} generators. {#tbl-o2-ledger}

The plane @{term:def:hsd-parabolic-subgroup/parabolic} has a $\GL_2(\ZZ)$ Levi factor, whereas the line @{term:def:hsd-parabolic-subgroup/parabolic} has Levi factor $\Orth(\latI_{1,8})$ (@lem:o2-line-reduction). Their integral generating families are therefore given separately in @thm:o2-plane-family, @thm:o2-line-family and @thm:o2-stable-level-two-generation. For $R_\Gamma$, @lem:o2-explicit-transversal gives the Schreier matrices $t_Vft_{V'}^{-1}$: intersecting a @{term:def:group/generating-family} of $O$ with $\rho^{-1}(P)$ need not generate that @{term:def:codomain-of-a-map/inverse-image}. The $21/45$ level-four span is only a necessary condition for generation (@rmk:o2-stable-line-level-four).

::: {.remark #rmk:o2-bibliography title="Finite double-coset reduction"}
The double-coset reduction is [@SH23, Lemma 3.6], a statement about a @{term:def:group/group}, a normal subgroup and two subgroups. Its inclusion hypothesis is verified in @thm:o2-lines(2). The numerical tables of [@SH23] concern the @{term:def:enriques-lattice} $U\oplus U(2)\oplus E_8(-2)$.
:::

## Primitive isotropic lines: the lifting theorem {#sec-o2-lines}

::: {.lemma #lem:o2-line-classmap title="The divided class of a primitive isotropic line"}
Let $v\in T_\Co$ be @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic} and $\ell=\bZ v$.

1. The class $[\ell/2]\definedas[v/2]\in A$ is well defined by $\ell$ alone, nonzero, and @{term:def:isotropic-subspace/isotropic}; and $\rho(g)[\ell/2]=[g\ell/2]$ for every $g\in\Orth(T_\Co)$.
2. The @{term:def:codomain-of-a-map/image} of $\ell\mapsto[\ell/2]$ is $\mathcal C$, the $527$ nonzero @{term:def:descent-class/isotropic-classes}.
3. If $v,v'\in T_\Co$ are @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} with $[v'/2]=[v/2]$, then $kv=v'$ for some $k\in\widetilde O^+$. In particular two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines have the same class if and only if some element of $\widetilde O^+$ carries one to the other, and the @{term:def:injective-map/fibres} of $\ell\mapsto[\ell/2]$ are single $\widetilde O^+$-orbits.
:::

::: {.proof proves="lem:o2-line-classmap"}

(1) A @{term:def:saturation/primitive-vector} of $T_\Co$ has @{term:def:lattice-divisibility/divisibility} $2$ (@lem:divisibilityAlwaysTwoTco), so $v/2\notin B$ and $[v/2]\neq0$; $q([v/2])=v^2/4=0$; the other @{term:def:saturation/primitive-vector} of $\ell$ is $-v$ and $[-v/2]=[v/2]$ because $-v-v=-2v\in2B$; and $\rho(g)[v/2]=[gv/2]$ is the definition of $\rho$. All of this is @lem:isotropic-classes-lift(1).

(2) is @lem:isotropic-classes-lift(2).

(3) Let $v,v'$ be @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} with $[v'/2]=[v/2]$. The full @{term:def:group/group} $\Orth(T_\Co)$ is transitive on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines (@lem:I29-plus-line-transitivity, whose $\Orth^+(B)$ is $\Orth^+(T_\Co)$ by @prop:tco-as-twist), so $v'=\pm gv$ for some $g$; replacing $g$ by $-g$, which changes neither the line nor the class, take $v'=gv$. Then $\rho(g)\in\Stab_{\Orth(q)}([v/2])=\rho\qty{\Stab_{\Orth(B)}(v)}$ (@lem:cusp-vector-stabilizer-image(1)), so $\rho(g)=\rho(h)$ for some $h$ fixing $v$; hence $k\definedas gh^{-1}\in\widetilde O$ also carries $v$ to $v'$. Choose $\varepsilon\in\Stab_{\widetilde O}(v)$ with $\spinornorm_\bR(\varepsilon)=\spinornorm_\bR(k)$; this is possible because that @{term:def:group-orbit/stabilizer} contains an element of normalized real spinor @{term:def:spinor-norm/norm} $-1$ (@lem:cusp-vector-stabilizer-image(2)) together with the identity. Then $k\varepsilon^{-1}\in\widetilde O\intersect\Orth^+(T_\Co)=\widetilde O^+$ and $(k\varepsilon^{-1})v=v'$ because $\varepsilon v=v$. So the @{term:def:injective-map/fibre} is a single $\widetilde O^+$-orbit, and it is a single $\widetilde O$-orbit a fortiori.
:::

::: {.lemma #lem:o2-line-stabilizer-image title="The discriminant image of the stabilizer of a primitive isotropic line"}
Let $v$ be @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic}, $\ell=\bZ v$, $c=[\ell/2]$, and let $\Gamma$ be a subgroup with $\widetilde O^+\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$. Then

1. $\rho\qty{\Stab_\Gamma(v)}=\rho(\Gamma)\intersect\Stab_{\Orth(q)}(c)$;
2. $-\id\in\widetilde O\intersect\Orth^+(T_\Co)=\widetilde O^+\iscontainedin\Gamma$, so $\Stab_\Gamma(\ell)=\Stab_\Gamma(v)\cdot\generators{\pm1}$ and therefore $\rho\qty{\Stab_\Gamma(\ell)}$ is the same subgroup.

In particular the @{term:def:group-orbit/stabilizer} of a line has the same discriminant @{term:def:codomain-of-a-map/image} as the @{term:def:group-orbit/stabilizer} of either of its two vectors, and for $\Gamma=O$ that @{term:def:codomain-of-a-map/image} is all of $\Stab_{\Orth(q)}(c)$, of order $\abs{\Orth(q)}/527=89\,181\,388\,800$.
:::

::: {.proof proves="lem:o2-line-stabilizer-image"}

(1) The class of $gv$ is $\rho(g)c$ by @lem:o2-line-classmap(1), so an element of $\Stab_\Gamma(v)$ has its @{term:def:codomain-of-a-map/image} in the @{term:def:group-orbit/stabilizer} of $c$: the inclusion $\subseteq$. Conversely let $h\in\rho(\Gamma)\intersect\Stab_{\Orth(q)}(c)$ and $\gamma\in\Gamma$ with $\rho(\gamma)=h$. Then $[\gamma v/2]=\rho(\gamma)c=c=[v/2]$, so by @lem:o2-line-classmap(3) there is $k\in\widetilde O^+$ with $k\gamma v=v$. Now $k\gamma\in\Gamma$ because $\widetilde O^+\iscontainedin\Gamma$, it fixes $v$, and $\rho(k\gamma)=\rho(\gamma)=h$.

(2) $-\id$ acts trivially on $A=B/2B$, which is $2$-torsion, so $-\id\in\ker\rho$; and $-\id\in\Orth^+(T_\Co)$ because the @{term:def:maximal-positive-definite-subspace/positive-index} of $T_\Co$ is $2$ (@lem:minus-identity-spinor-norm), so $-\id\in\widetilde O^+$, and $\widetilde O^+\iscontainedin\Gamma$ puts it in $\Gamma$; and $\Stab_\Gamma(\ell)$ is the union of $\Stab_\Gamma(v)$ and $-\Stab_\Gamma(v)$, since $g\ell=\ell$ means $gv=\pm v$. The order is $\abs{\Stab_{\Orth(q)}(c)}=\abs{\Orth(q)}/527$ by @lem:cusp-vector-stabilizer-image(1) and the transitivity of @lem:isotropic-classes-lift(2).
:::

::: {.theorem #thm:o2-lines title="Integral line orbits for the four groups"}
Let $\Gamma$ be a subgroup with $\widetilde O^+\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$; fix a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell_0$ and put $\mathcal L_\Gamma\definedas\Gamma\backslash\mathcal L$.

1. (The lifting theorem.) The map $\ell\mapsto[\ell/2]$ induces a bijection $\mathcal L_\Gamma\isoto\rho(\Gamma)\backslash\mathcal C$ between the $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and the @{term:def:group-orbit/orbits} of $\rho(\Gamma)$ on the $527$ nonzero @{term:def:descent-class/isotropic-classes}.
2. (The double-coset form.) Equivalently,
$$\abs{\mathcal L_\Gamma}=\abs{\rho(\Gamma)\backslash\rho(\Orth(T_\Co))/\rho\qty{\Stab_{\Orth(T_\Co)}(\ell_0)}},$$
the double-coset decomposition of the finite @{term:def:group/group} $\Orth(q)$ by $(\rho(\Gamma),\rho(\Stab_{\Orth(T_\Co)}(\ell_0)))$. The formula follows directly from (1) for every $\Gamma$ in the theorem. When $\Gamma\supseteq\widetilde O$, it is also the reduction of the integral double cosets $\Gamma\backslash\Orth(T_\Co)/\Stab_{\Orth(T_\Co)}(\ell_0)$ through the normal subgroup $\widetilde O$ of [@SH23, Lemma 3.6], with $U=\widetilde O$, $K=\Gamma$ and $H=\Stab_{\Orth(T_\Co)}(\ell_0)$; in particular that citation is not applied to $\Gamma=\widetilde O^+$, which does not contain $\widetilde O$.
3. (The four @{term:def:group/groups}.) The number of @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines is
   a. $1$ for $\Gamma=O$;
   b. $527$ for $\Gamma=\widetilde O$ and for $\Gamma=\widetilde O^+$;
   c. $4$ for $\Gamma=R_\Gamma$, the @{term:def:group-orbit/orbits} being those of $P$ on $\mathcal C$, of sizes $2$, $135$, $270$ and $120$.
4. (The character subgroups.) The same numbers hold with $O$ replaced by $SO=\ker\det$, $O^+=\Orth^+(T_\Co)$ or $SO^+=SO\intersect O^+$, and with $\widetilde O$ replaced by $\widetilde O\intersect SO$, $\widetilde O\intersect O^+$ or $\widetilde O\intersect SO^+$.
5. The positive @{term:def:arithmetic-group/arithmetic-groups} $O^+$ and $R_\Gamma\cap O^+$ have one and four line @{term:def:group-orbit/orbits}, respectively. A subgroup of $\widetilde O^+$ with the same @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image} has $527$ line @{term:def:group-orbit/orbits}.
:::

::: {.proof proves="thm:o2-lines"}

(1) The map of @lem:o2-line-classmap is $\Gamma$-equivariant and onto $\mathcal C$; it is constant on $\Gamma$-orbits, so it induces a surjection $\mathcal L_\Gamma\to\rho(\Gamma)\backslash\mathcal C$, and it is @{term:def:injective-map/injective} on @{term:def:group-orbit/orbits} because the @{term:def:injective-map/fibre} over each class is a single $\widetilde O^+$-orbit (@lem:o2-line-classmap(3)) and $\widetilde O^+\iscontainedin\Gamma$.

(2) By (1), $\abs{\mathcal L_\Gamma}$ is the number of $\rho(\Gamma)$-orbits on $\mathcal C=\rho(\Orth(T_\Co))\cdot c_0$, which by @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} is the stated number of double cosets, with the @{term:def:group-orbit/stabilizer} computed by @lem:o2-line-stabilizer-image. If $\widetilde O\subseteq\Gamma$, then the $\Gamma$-orbits in the single $\Orth(T_\Co)$-orbit $\mathcal L$ are also the integral double cosets $\Gamma\backslash\Orth(T_\Co)/\Stab_{\Orth(T_\Co)}(\ell_0)$. Here $U=\widetilde O$ is normal and is contained in $K=\Gamma$, so [@SH23, Lemma 3.6] applies and carries this decomposition to the displayed finite double-coset decomposition. When $\widetilde O\not\subseteq\Gamma$, and in particular for $\widetilde O^+$, no such application is made: the first sentence of this proof, through (1), is the argument.

(3a) $\Orth^+(T_\Co)=\Orth^+(B)$ acts transitively on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $B$ (@lem:I29-plus-line-transitivity), and $\Orth^+(T_\Co)\subseteq O$, so $O$ does too.

(3b) $\rho(\widetilde O)=1$, so by (1) the @{term:def:group-orbit/orbits} are the elements of $\mathcal C$, of which there are $527$ by @lem:isotropic-classes-lift(2); and $\rho(\widetilde O^+)=1$ as well, so the @{term:def:injective-map/fibres} are still single @{term:def:group-orbit/orbits}.

(3c) $\rho(R_\Gamma)=P$ by @prop:gamma-co-images(3), so by (1) the $R_\Gamma$-orbits correspond to the $P$-orbits on $\mathcal C$, which are four, of sizes $2$, $135$, $270$, $120$, by @prop:coble-cong-point-stabilizer(2).

(4) It suffices to show that passing from $O$ to $SO$, $O^+$ or $SO^+$ does not [split]{.other-sense} an $O$-orbit, and that passing from $\widetilde O$ to one of its intersections with $SO$ or $O^+$ does not [split]{.other-sense} a $\widetilde O$-orbit. Fix the standard $v=e_1$ with $B=U_1\perp K$, $K=U_2\perp D$, $D=\generators{-1}^7$. Two elements of $\Stab_{\widetilde O}(v)$ with the four character values are available: the @{term:def:reflection-in-a-vector/reflection} $r_d$ in a vector $d\in K$ of square $-1$ (which fixes $U_1$ pointwise, hence $v$) has $r_d(x)=x+2(x,d)d\equiv x\pmod{2B}$, so $r_d\in\Stab_{\widetilde O}(v)$, and its characters are $(\det,\spinornorm_\bR)=(-1,+1)$ because a @{term:def:reflection-in-a-vector/reflection} in a negative vector has trivial normalized real spinor @{term:def:spinor-norm/norm}; while $h=\id_{U_1}\oplus(-\id_K)$ fixes $v$, is the identity modulo $2B$, and has $(\det,\spinornorm_\bR)=(-1,-1)$, since $\det(-\id_K)=(-1)^9$ and $\spinornorm_\bR(-\id_K)=-1$ by @lem:minus-identity-spinor-norm, $K$ having @{term:def:maximal-positive-definite-subspace/positive-index} one (@lem:split-isometry-spinor-norm). Given $g\in\widetilde O$ with $gv=v'$, multiply it on the right by the one of $\id,\ r_d,\ h,\ r_dh$ whose characters equal those of $g$: the product has trivial $\det$ and trivial spinor @{term:def:spinor-norm/norm}, lies in $\widetilde O\intersect SO^+$, and still carries $v$ to $v'$. The same adjustment applied to $g\in O$ carrying $\ell_0$ to $\ell$, with the witnesses transported along $g$ ($\widetilde O$ being normal in $\Orth(T_\Co)$), puts the transporter in $SO^+$. So the four counts of the full @{term:def:group/groups} agree and the four counts of the @{term:def:kernel-cokernel} subgroups agree.

(5) For the restricted @{term:def:group/group}, the witness $h$ of (4) lies in $\widetilde O\subset R_\Gamma$; conjugating it by a full integral transporter gives a spinor-negative element in the @{term:def:kernel-cokernel} stabilizing any given line. Hence if an element of $R_\Gamma$ carries one line to another with negative spinor sign, right multiplication by this witness makes its sign positive without changing the @{term:def:codomain-of-a-map/image} line. The full positive count is already (4). If $H\subseteq\widetilde O^+$ has the same @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image}, then $H\{\pm\id_B\}=\widetilde O^+$. Since the central sign fixes every unoriented line, the $H$-orbits are the $\widetilde O^+$-orbits.
:::

For the same character adjustment applied to the eight standard @{term:def:group/groups}, see @cor:coble-eight-standard-line-counts.

## Primitive isotropic planes: the lifting theorem {#sec-o2-planes}

For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $P$ let $J(P)\definedas\im(P/2)\leq A$, an @{term:def:discriminant/isotropic-subgroup} of order $4$ whose three nonzero elements are the classes of the @{term:def:saturation/primitive-vectors} of $P$, and let $s(P)$ be the @{term:def:plane-star} of $J(P)$ (@prop:coble-planecusp-finite(1), @def:plane-star). Let
$$\mathcal D\definedas\theset{(J,s) : J\leq A\ \text{isotropic of order }4,\ s\ \text{a star of } J}$$
be the set of decorated planes; $\abs{\mathcal D}=8\cdot23\,715=189\,720$ (@lem:plane-stars(1), @prop:coble-planecusp-finite(3)). For $(J,s)\in\mathcal D$ let $S_{(J,s)}\definedas\Stab_{\Stab_{\Orth(q)}(J)}(s)$.

::: {.theorem #thm:coble-integral-plane-lifting title="Integral plane lifting, and the fibre over one decorated plane"}

Let $B=\latI_{2,9}$, $T_\Co=B(2)$, $q=q_{T_\Co}$, $\rho=\rho_{T_\Co}\colon\Orth(T_\Co)\too\Orth(q)$, $K=\discriminantkernel{T_\Co}=\ker\rho$ and $\widetilde\Orth^+(T_\Co)=K\intersect\Orth^+(T_\Co)$ (@thm:coble-zero-cusp-count). Let $\mathcal P$ be the set of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes (@def:isotropic-subspace) of $T_\Co$; for $P\in\mathcal P$ let $J(P)\leq A_{T_\Co}$ be the order-$4$ @{term:def:discriminant/isotropic-subgroup} of @prop:coble-planecusp-finite(1) and $s(P)$ the @{term:def:plane-star} of $J(P)$ (@def:plane-star), and let
$$\mathcal D\definedas\theset{(J,s) : J\leq A_{T_\Co}\ \text{isotropic of order } 4,\ s\ \text{a star of}\ J}$$
be the set of decorated planes. Let $\Gamma$ be a subgroup with $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$ and put $H\definedas\rho(\Gamma)$.

1. (Equivariance and attainment.) $(J(gP),s(gP))=\rho(g)(J(P),s(P))$ for every $g\in\Orth(T_\Co)$ and $P\in\mathcal P$, and $P\mapsto(J(P),s(P))$ maps $\mathcal P$ onto $\mathcal D$; hence it induces a map $\Gamma\backslash\mathcal P\to H\backslash\mathcal D$ of @{term:def:group-orbit/orbit} sets (@def:group-orbit).
2. (@{term:def:injective-map/initial-fibres}.) That map is a bijection, and every @{term:def:injective-map/fibre} of the raw datum map is a single $\widetilde\Orth^+(T_\Co)$-orbit: two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes lie in one $\Gamma$-orbit if and only if their decorated pairs lie in one $H$-orbit. Consequently the number of $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes is the number of $H$-orbits on $\mathcal D$.
3. (The @{term:def:hsd-arithmetic-subgroup/arithmetic} rows.) Put $O=\Orth(T_\Co)$, $O^+=\ker\spinornorm_\bR$, $SO=\ker\det$ and $SO^+=SO\intersect O^+$. The number of @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes is
   a. $1$ for each of $\Gamma=O$, $SO$, $O^+$, $SO^+$, whose common discriminant @{term:def:codomain-of-a-map/image} is $\Orth(q)$;
   b. $189\,720=8\cdot 23\,715$ for each of $\Gamma=K$, $K\intersect SO$, $K\intersect O^+$, $K\intersect SO^+$, whose discriminant @{term:def:codomain-of-a-map/image} is trivial;
   c. $7$ for $\Gamma=R_{\gent}=\bar\rho^{-1}(P)$, whose discriminant @{term:def:codomain-of-a-map/image} is $P=\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ (@prop:coble-cong-point-stabilizer(1)); the seven are the $P$-orbits on $\mathcal D$ enumerated in @cor:coble-heegner-integral-plane-descent.

4. (Universal monodromy.) The @{term:def:group/groups} of the stacks are $\Gamma_\Co=\Orth^+(T_\Co)$ and $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The corresponding plane @{term:def:group-orbit/orbit} sets are exactly those of $O$ and $R_{\gent}$, respectively, so their @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients have one and seven plane @{term:def:group-orbit/orbits}.
:::

::: {.proof proves="thm:coble-integral-plane-lifting"}

*(1) Equivariance and attainment.* The subgroup half of the first display is @prop:coble-planecusp-finite(1) and the @{term:def:plane-star} half is @lem:plane-stars(2), which is the formula $s(gP)=\rho(g)s(P)$. For attainment let $(J,s)\in\mathcal D$: by @prop:coble-planecusp-finite(2) there is $P'\in\mathcal P$ with $J(P')=J$, and by @lem:plane-stars(1) the @{term:def:group/group} $F\definedas\Stab_{\Orth(q)}(J)$ is transitive on the eight @{term:def:plane-star/stars} of $J$, so $s=h\,s(P')$ for some $h\in F$; by the surjectivity of $\rho$ onto the @{term:def:lattice-isometries} of the full discriminant form (@thm:two-elementary-surjectivity) $h=\rho(g)$ for some $g\in\Orth(T_\Co)$, and then $(J(gP'),s(gP'))=\rho(g)\qty{J(P'),s(P')}=(J,s)$. An equivariant map carries $\Gamma$-orbits into $H$-orbits, which is the induced map of the statement.

(2) The @{term:def:injective-map/fibres}. Planes in one $\Gamma$-orbit have pairs in one $H$-orbit by (1). Conversely let $P,P'\in\mathcal P$ have $H$-related pairs, so that $(J(P'),s(P'))=\rho(g)(J(P),s(P))=(J(gP),s(gP))$ for some $g\in\Gamma$. Choose $h\in\Orth(T_\Co)$ with $hP=P'$ (@thm:plane-transitivity-tco). Then $\rho(g)$ and $\rho(h)$ carry $(J(P),s(P))$ to the same pair, so $\rho(g^{-1}h)$ lies in $\Stab_F(s(P))$ with $F=\Stab_{\Orth(q)}(J(P))$; by @lem:plane-stars(2) that @{term:def:group-orbit/stabilizer} is $\rho\qty{\Stab_{\Orth(B)}(P)}$, so $\rho(g^{-1}h)=\rho(h_0)$ for some $h_0\in\Stab_{\Orth(B)}(P)$. Then
$$k\definedas g^{-1}hh_0^{-1}\in\ker\rho=K,\qquad kP=g^{-1}hP=g^{-1}P' .$$
A plane @{term:def:group-orbit/stabilizer} contains an element of $K$ of spinor @{term:def:spinor-norm/norm} $-1$: for the standard plane that is $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ of @thm:coble-plane-stabilizer-image(5), which @{term:def:group-orbit/preserves} $P$ and has $\spinornorm_\bR(\tau)=-1$, and for an arbitrary plane it is a conjugate of $\tau$. Multiplying $k$ by that witness if need be, we may assume $k\in K\intersect\Orth^+(T_\Co)=\widetilde\Orth^+(T_\Co)$ without changing $kP$. Since $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$, the plane $g^{-1}P'=kP$ lies in the $\Gamma$-orbit of $P$, and so does $P'$. The same computation with $g=1$ shows that two planes with the same decorated pair are related by an element of $\widetilde\Orth^+(T_\Co)$, so every @{term:def:injective-map/fibre} is a single such @{term:def:group-orbit/orbit}; with (1) this is the bijection.

*(3) The rows.* (a) $\rho$ is onto $\Orth(q)$ (@thm:two-elementary-surjectivity) and $\Orth(q)$ is transitive on $\mathcal D$ by (1), so $O$ has one @{term:def:group-orbit/orbit}. For the three proper subgroups use the following two independent witnesses in the plane @{term:def:group-orbit/stabilizer}: $-\id_B$ has $(\det,\spinornorm_\bR)=(-1,+1)$ and $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ has $(+1,-1)$; both are the identity modulo $2B$ and preserve the standard plane. Their conjugates preserve any integral plane, by @thm:plane-transitivity-tco. Thus the joint character on $K$ and on its plane @{term:def:group-orbit/stabilizer} is onto, so $K\cdot SO=K\cdot O^+=K\cdot SO^+=\Orth(T_\Co)$ and the discriminant @{term:def:codomain-of-a-map/images} are $\Orth(q)$. The same @{term:def:group-orbit/stabilizer} corrections show directly that the full @{term:def:group-orbit/orbit} does not [split]{.other-sense}; this is necessary for $SO$ and $SO^+$ because neither contains $\widetilde\Orth^+(T_\Co)$.
(b) For $K$ and $K\intersect O^+$, $H=1$, so by (2) the @{term:def:group-orbit/orbits} are the elements of $\mathcal D$; the determinant-negative central element $-\id_B$ fixes every plane and belongs to $K\intersect O^+$, so intersecting either @{term:def:group/group} with $SO$ does not [split]{.other-sense} its plane @{term:def:group-orbit/orbits}. Thus $\abs{\mathcal D}=8\cdot 23\,715$ by @lem:plane-stars(1) and @prop:coble-planecusp-finite(3); the four @{term:def:group/groups} have the same @{term:def:codomain-of-a-map/image}, namely $1$.
(c) $H=P$ by @prop:coble-cong-point-stabilizer(1), so the count is the number of $P$-orbits on $\mathcal D$; the seven are the enumeration of @cor:coble-heegner-integral-plane-descent, reproduced by the public row of @rmk:coble-plane-incidence-rows.
(4) The actual stack monodromy theorem gives the two subgroups in the statement. The sign-negative witness from (2) lies in $K$ and stabilizes the @{term:def:codomain-of-a-map/source} plane. As $K\subseteq R_{\gent}\subseteq O$, right multiplication by this witness corrects the sign of every transporter in either @{term:def:group/group} without changing its @{term:def:codomain-of-a-map/image} plane. Thus the positive halves have precisely the @{term:def:group-orbit/orbit} sets computed in (3)(a) and (3)(c).
:::

::: {.lemma #lem:coble-plane-stabilizer-descends title="The stabilizer of a decorated plane inside $\Gamma$"}

In the notation of @thm:coble-integral-plane-lifting let $P\in\mathcal P$, $(J,s)=(J(P),s(P))$, $F=\Stab_{\Orth(q)}(J)$ and $S_{(J,s)}\definedas\Stab_F(s)$. Then
$$\rho\qty{\Stab_\Gamma(P)}=H\intersect S_{(J,s)},$$
that is, the discriminant @{term:def:codomain-of-a-map/image} of the $\Gamma$-stabilizer of $P$ is exactly the @{term:def:group-orbit/stabilizer} in $H$ of the decorated plane of $P$.
:::

::: {.proof proves="lem:coble-plane-stabilizer-descends"}
An element of $\Stab_\Gamma(P)$ fixes $(J,s)$ by the equivariance of @thm:coble-integral-plane-lifting(1) and has its @{term:def:codomain-of-a-map/image} in $H$, so $\rho\qty{\Stab_\Gamma(P)}\subseteq H\intersect S_{(J,s)}$. Conversely let $h\in H\intersect S_{(J,s)}$ and choose $\gamma\in\Gamma$ with $\rho(\gamma)=h$. The plane $\gamma P$ has decorated pair $\rho(\gamma)(J,s)=(J,s)=(J(P),s(P))$, so by the @{term:def:injective-map/fibre} statement of @thm:coble-integral-plane-lifting(2) there is $k\in\widetilde\Orth^+(T_\Co)$ with $k\gamma P=P$. Then $k\gamma\in\Gamma$ because $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$, it lies in $\Stab_\Gamma(P)$, and $\rho(k\gamma)=\rho(\gamma)=h$.
:::

::: {.theorem #thm:o2-planes title="Integral plane orbits for the four groups"}
Let $\Gamma$ be a subgroup with $\widetilde O^+\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$ and put $H\definedas\rho(\Gamma)$.

1. (The lifting theorem.) The map $P\mapsto(J(P),s(P))$ is $\rho$-equivariant and onto $\mathcal D$, and it induces a bijection $\Gamma\backslash\mathcal P\isoto H\backslash\mathcal D$; every @{term:def:injective-map/fibre} of the raw datum map is a single $\widetilde O^+$-orbit.
2. (The @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image}.) $\rho\qty{\Stab_\Gamma(P)}=H\intersect S_{(J(P),s(P))}$.
3. (The four @{term:def:group/groups}.) The number of @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes is
   a. $1$ for $\Gamma=O$, and the same for $SO$, $O^+$, $SO^+$;
   b. $189\,720=8\cdot23\,715$ for $\Gamma=\widetilde O$, and the same for $\widetilde O\intersect SO$, $\widetilde O\intersect O^+$, $\widetilde O\intersect SO^+$;
   c. $7$ for $\Gamma=R_\Gamma$, and the same for $R_\Gamma\intersect\Orth^+(T_\Co)$.
4. (Equality of the two @{term:def:group-orbit/orbit} sets.) The seven is the number of $P$-orbits on $\mathcal D$ (@cor:coble-heegner-integral-plane-descent), and it is the count for $R_\Gamma$ as well as for $R_\Gamma\intersect\Orth^+$ because a @{term:def:injective-map/fibre} is a single $\widetilde O^+$-orbit and $\widetilde O^+\subseteq R_\Gamma\intersect\Orth^+$: both @{term:def:group/groups} have the same @{term:def:group-orbit/orbits}, although $R_\Gamma\supsetneq R_\Gamma\intersect\Orth^+$ and although $\Stab_{\Orth(T_\Co)}(P_0)$ is *not* contained in $R_\Gamma$: its discriminant @{term:def:codomain-of-a-map/image} has Levi quotient $S_3\times S_7$ and a unipotent [radical]{.other-sense} of order $2^{13}$, so has order $247\,726\,080=2^{18}\cdot3^3\cdot5\cdot7$, which cannot divide the order $696\,729\,600=2^{14}\cdot3^5\cdot5^2\cdot7$ of $P$, so that @{term:def:codomain-of-a-map/image} is not a subgroup of $P$ (@thm:coble-plane-stabilizer-image(3), @prop:gamma-co-images(3)).
5. In particular $O^+$ and $R_\Gamma\cap O^+$ have respectively one and seven plane @{term:def:group-orbit/orbits}.
:::

::: {.proof proves="thm:o2-planes"}

(1) Equivariance, attainment and the @{term:def:injective-map/fibre} statement are @thm:coble-integral-plane-lifting(1) and (2), whose hypothesis is exactly $\widetilde O^+\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$ and whose proof uses the @{term:def:hsd-parabolic-subgroup/parabolic} decomposition of the plane @{term:def:group-orbit/stabilizer}, the surjectivity of $\rho$ onto $\Orth(q)$ ([@Nik80, Theorem 3.6.3], whose hypotheses are that $T_\Co$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary, all verified in @prop:coble-discriminant-group), and the spinor-negative witness $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$.

(2) is @lem:coble-plane-stabilizer-descends.

(3a) $\Orth^+(T_\Co)$ is transitive on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes of $T_\Co$ (@thm:plane-transitivity-tco), so $O$ is; and as in @thm:o2-lines(4), the @{term:def:group-orbit/stabilizer} of every plane contains witnesses of both characters, so $SO$, $O^+$ and $SO^+$ have the same single @{term:def:group-orbit/orbit}.

(3b) For $\widetilde O$ and $\widetilde O^+$, $H=1$, so by (1) the @{term:def:group-orbit/orbits} are the elements of $\mathcal D$, and $\abs{\mathcal D}=8\cdot23\,715$ by @lem:plane-stars(1) and @prop:coble-planecusp-finite(3); the four @{term:def:kernel-cokernel} subgroups have the same @{term:def:group-orbit/orbits} by the character adjustment of @thm:o2-lines(4), applied to the plane @{term:def:group-orbit/stabilizer}, which contains $\tau$ of spinor @{term:def:spinor-norm/norm} $-1$ and the @{term:def:reflection-in-a-vector/reflection} in a vector of square $-1$ @{term:def:orthogonal-complement/orthogonal} to $P$.

(3c) is @thm:coble-integral-plane-lifting(3)(c) with @cor:coble-heegner-integral-plane-descent.

(4) The @{term:def:codomain-of-a-map/image} of $\Stab_{\Orth(T_\Co)}(P_0)$ is of order $30240\cdot2^{13}=247\,726\,080=2^{18}\cdot3^3\cdot5\cdot7$ by @thm:coble-plane-stabilizer-image(3), while $\abs P=2\cdot348\,364\,800=696\,729\,600=2^{14}\cdot3^5\cdot5^2\cdot7$ by @prop:gamma-co-images(3)'s Step 6. The first order does not divide the second, $2^{18}\nmid2^{14}$, so $\rho\qty{\Stab_{\Orth(T_\Co)}(P_0)}$ is not a subgroup of $P$ and $\Stab_{\Orth(T_\Co)}(P_0)\not\subseteq R_\Gamma$. So $R_\Gamma$ does not contain the plane @{term:def:hsd-parabolic-subgroup/parabolic}, and the fact that both it and its spinor-positive half have seven plane @{term:def:group-orbit/orbits} is a statement about the @{term:def:group-orbit/orbits} on $\mathcal D$, not about containment of @{term:def:group-orbit/stabilizers}: a @{term:def:injective-map/fibre} is a single $\widetilde O^+$-orbit, and $\widetilde O^+$ lies in both @{term:def:group/groups}.
:::

::: {.remark #rmk:o2-plane-row-check title="Full and stable plane orbits"}
The plane counts in (3) also appear in @cor:coble-eight-standard-line-counts and @thm:coble-plane-orbit-counts. The seven $R_\Gamma$-orbits are described in @cor:coble-heegner-integral-plane-descent.
:::

## Complete integral stabilizer families {#sec-o2-families}

::: {.lemma #lem:o2-even-part title="The Schreier family of an index-two kernel"}
Let $G=\generators{F}$ with $F$ finite, let $\chi\colon G\too\generators{\pm1}$ be onto, and choose $t\in F$ with $\chi(t)=-1$. Then $\ker\chi$ is generated by
$$
\theset{f,\ tf t^{-1}:f\in F,\ \chi(f)=1}
\cup\theset{ft^{-1},\ tf:f\in F,\ \chi(f)=-1}.
$$
For a character $\chi\colon G\too Q$ onto a finite @{term:def:group/group} $Q$, the analogous finite family is supplied by the same Schreier construction with a right transversal of $\ker\chi$ in $G$.
:::

::: {.proof proves="lem:o2-even-part"}

Write $\bar x=1$ if $\chi(x)=1$ and $\bar x=t$ if $\chi(x)=-1$. Every element $s$ of the displayed set is $r f\,\overline{rf}^{\,-1}$ with $r\in\{1,t\}$ and $f\in F$, hence lies in $\ker\chi$. Conversely, write $g=f_1\cdots f_n\in\ker\chi$ with $f_i\in F\cup F^{-1}$, put $r_0=1$ and $r_i=\overline{r_{i-1}f_i}$. Since $r_n=1$,
$$g=\prod_{i=1}^n\qty{r_{i-1}f_i r_i^{-1}},$$
and each factor or its inverse belongs to the displayed set: for $f_i\in F^{-1}$, its inverse is the Schreier factor $r_i f_i^{-1}r_{i-1}^{-1}$ for $f_i^{-1}\in F$. This is the Schreier argument for the transversal $\{1,t\}$; the same calculation with any finite transversal proves the final assertion.
:::

::: {.theorem #thm:o2-plane-family title="A complete integral family for the plane stabilizer of $\Orth(T_\Co)$"}
In the standard model $B=U_1\perp U_2\perp D$ with $U_1=\generators{e_1,f_1}$, $U_2=\generators{e_2,f_2}$, $D=\generators{-1}^7$ with @{term:def:based-module} $d_1,\dots,d_7$, and $P_0=\generators{e_1,e_2}$, the @{term:def:group-orbit/stabilizer} $\Stab_{\Orth(B)}(P_0)$ is generated by the following integral isometries of $B$:

1. $W\colon e_1\leftrightarrow e_2$, $f_1\leftrightarrow f_2$, $d_i\mapsto d_i$ (the transposition of the two @{term:def:hyperbolic-plane/hyperbolic-planes});
2. $A=\gamma\oplus(\gamma^{-1})^{T}\oplus\id_D$ with $\gamma=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, that is $e_1\mapsto e_1$, $e_2\mapsto e_1+e_2$, $f_1\mapsto f_1-f_2$, $f_2\mapsto f_2$;
3. the six transpositions $d_j\leftrightarrow d_{j+1}$ and the seven sign changes $d_j\mapsto-d_j$;
4. the fourteen Eichler transvections $E_{e_i,d_j+d_7}$ ($i=1,2$, $1\leq j\leq 6$) and $E_{e_i,2d_7}$ ($i=1,2$);
5. the central shear $\sigma=E_{e_1,e_2}$, $x\mapsto x+(e_1,x)e_2-(e_2,x)e_1$.

In particular the discriminant @{term:def:codomain-of-a-map/image} is generated by the @{term:def:codomain-of-a-map/images} of these thirty elements and equals $\rho\qty{\Stab_{\Orth(B)}(P_0)}$ of order $30\,240\cdot2^{13}=247\,726\,080$.
:::

::: {.proof proves="thm:o2-plane-family"}

$\Stab_{\Orth(B)}(P_0)=L\ltimes U$ with $L\cong GL_2(\bZ)\times\Orth(D)$ and $U$ the @{term:def:kernel-cokernel} of the action on $P_0$ and on $P_0^{\perp B}/P_0$ (@thm:coble-plane-stabilizer-image(1)). The elements of (1)--(5) lie in $\Stab_{\Orth(B)}(P_0)$: those of (1)--(3) in $L$, those of (4)--(5) in $U$ by @thm:coble-plane-stabilizer-image(2), where the transvection formula is displayed and its integrality is the condition $k\in D^{\mathrm{ev}}$ (@prop:eichler-integrality-criterion, applied in the @{term:def:odd-lattice} $B$).

*$L$.* The elements of (1) and (2) act as $\gamma\oplus(\gamma^{-1})^{T}$ with $\gamma$ the transposition $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and the shear $\begin{pmatrix}1&1\\0&1\end{pmatrix}$; these two generate $GL_2(\bZ)$: writing $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ and $W=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, the lower shear is $C=WAW$, and $AC^{-1}A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ has square $-I_2$. Powers of the two shears reduce the @{term:def:saturation/primitive} first column of a determinant-one matrix to $(\pm1,0)^T$ by the integer [Euclidean]{.other-sense} algorithm; after the possible sign change $-I_2$, the remaining matrix is a power of $A$. Multiplying a determinant-minus-one matrix by $W$ reduces it to the determinant-one case. The elements of (3) generate the @{term:def:group/group} of signed permutation matrices of $D$, which is $\Orth(D)$ because the vectors of square $-1$ in $D$ are the $\pm d_i$ (@thm:definite-unimodular-class-numbers). So (1)--(3) generate $L$.

*$U$.* Let $u\in U$ and write $u(f_i)=f_i+w_i+p_i$ with $w_i\in D$, $p_i\in P_0$. Isotropy of $u(f_i)$ forces $w_i\in D^{\mathrm{ev}}$; composing with the inverses of $E_{e_1,w_1}$ and $E_{e_2,w_2}$, which lie in the @{term:def:group/group} generated by (4) because $E_{e_i,w+w'}=E_{e_i,w}E_{e_i,w'}$ ([@GHS08, §3.1, equation (5)]) and because $d_1+d_7,\dots,d_6+d_7,2d_7$ is a $\bZ$-basis of $D^{\mathrm{ev}}$ of determinant $2$ (checked exactly, `computations/reports/coble_833-line-parabolic-checks.py`, part 1), we reduce to an element $u'$ with $w_1=w_2=0$. The rest of the argument is @thm:coble-plane-stabilizer-image(1)'s: the $D$-component of $u'(d)-d$ must vanish, and the remaining datum is a skew matrix $C=(c_{ji})$ with $u'(f_i)=f_i+\sum_jc_{ji}e_j$, whose entries are arbitrary integers; and the map with a given skew $C$ is exactly $\sigma^{c}$ for $C=c\cdot\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, since $\sigma$ acts by $f_1\mapsto f_1+e_2$, $f_2\mapsto f_2-e_1$ and fixes $e_1,e_2,D$. Hence $U$ is generated by (4) and (5), and $\Stab_{\Orth(B)}(P_0)$ by (1)--(5).

The @{term:def:codomain-of-a-map/image}. The @{term:def:codomain-of-a-map/images} of (1)--(3) generate $GL(P_0/2P_0)\cong S_3$ and the coordinate permutations of the $\bar d_i$, that is $S_3\times S_7$, of order $30\,240$, and those of (4)--(5) generate the unipotent [radical]{.other-sense} of $\Stab_{\Orth(q)}(J_0)$, of order $2^{13}$ (@thm:coble-plane-stabilizer-image(2), (3)). Hence the @{term:def:codomain-of-a-map/images} of the family generate $\rho(\Stab_{\Orth(B)}(P_0))$, of the stated order. The full @{term:def:codomain-of-a-map/image} is an extension of $S_3\times S_7$ by the @{term:def:codomain-of-a-map/image} of the unipotent [radical]{.other-sense}, not the Levi quotient itself. The @{term:def:two-witnesses} is nonabelian: put $a=E_{e_1,d_1+d_7}$ and $b=E_{e_2,d_2+d_7}$. Direct substitution in the transvection formula gives $ab(f_2)=f_2+d_2+d_7+e_2+e_1$ and $ba(f_2)=f_2+d_2+d_7+e_2$, so their reductions do not commute. The @{term:def:two-witnesses} has order $2^{13}$ but is not an elementary abelian @{term:def:group/group}. In particular the @{term:def:codomain-of-a-map/images} of $a$ and $b$ have nonidentity commutator.
:::

::: {.remark #rmk:o2-family-versus-record title="The standard integral plane family"}
The file `computations/reports/coble_complete_plane_parabolic_generators.json` gives $28$ integral matrices of the shapes (1)--(5), including the seven sign @{term:def:reflection-in-a-vector/reflections} in (3). Their generation property follows from the @{term:def:hsd-parabolic-subgroup/parabolic} decomposition and the two generation lemmas above.
:::

::: {.theorem #thm:o2-plane-family-kernel title="Complete integral families for the plane stabilizers of $\widetilde O$ and $\widetilde O^+$"}
In the notation of @thm:o2-plane-family, put $\Gamma_{GL}(2)\definedas\ker\qty{GL_2(\bZ)\to GL_2(\bF_2)}$, $\Gamma_{SL}(2)\definedas\Gamma_{GL}(2)\intersect SL_2(\bZ)$, and
$$
X=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
Y=\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad
J=\begin{pmatrix}-1&0\\0&1\end{pmatrix}.
$$
Let $D[\pm1]\cong(\bZ/2)^7$ be the sign changes of $D$. Then

1. $\Stab_{\widetilde O}(P_0)=\qty{\Gamma_{GL}(2)\times D[\pm1]}\ltimes U_{\mathrm{ev}}$ has the following [complete]{.other-sense} family: the Levi lifts of $-I_2,X,Y,J$, the seven sign changes $r_{d_j}$, the fourteen transvections $E_{e_i,2d_j}$ ($i=1,2$, $j=1,\dots,7$), and $\sigma^2$;
2. $\Stab_{\widetilde O^+}(P_0)=\qty{\Gamma_{SL}(2)\times D[\pm1]}\ltimes U_{\mathrm{ev}}$ has the [complete]{.other-sense} family obtained from (1) by omitting $J$;
3. the discriminant @{term:def:codomain-of-a-map/images} of both @{term:def:group-orbit/stabilizers} are trivial.

Here $U_{\mathrm{ev}}=U\intersect\widetilde O$. The @{term:def:group/group} identities use the standard generations $\Gamma_{GL}(2)=\generators{-I_2,X,Y,J}$ and $\Gamma_{SL}(2)=\generators{-I_2,X,Y}$, proved below.
:::

::: {.proof proves="thm:o2-plane-family-kernel"}

First generate the two level-two matrix @{term:def:group/groups}. Write the @{term:def:saturation/primitive} first column of $g\in\Gamma_{SL}(2)$ as $(a,c)^T$, where $a$ is [odd]{.other-sense} and $c$ [even]{.other-sense}. Left multiplication by powers of $X$ and $Y$ adds an [even]{.other-sense} multiple of one entry to the other. If $c\ne0$, choose an [even]{.other-sense} multiple of the entry of smaller absolute value to subtract from the larger, so that the remainder has absolute value at most the smaller absolute value (round the quotient to a nearest [even]{.other-sense} integer). Equality is impossible because the two entries retain opposite parity. Thus $\max(|a|,|c|)$ strictly decreases. The [odd]{.other-sense} entry never vanishes; primitiveness gives the terminating column $(\pm1,0)^T$. Multiply by $-I_2$ if necessary. The remaining determinant-one matrix with first column $(1,0)^T$ and congruent to $I_2$ modulo two is a power of the upper shear $X$. Reversing the operations proves the $SL_2$ generation. Multiplication by $J$ makes determinant $+1$ in the other $GL_2$ coset, proving the $GL_2$ generation.

(1) An element of $L$ is $\gamma\oplus(\gamma^{-1})^T\oplus\delta$ with $\delta\in\Orth(D)$ a signed permutation. It is the identity modulo $2B$ exactly when $\gamma\equiv I_2\pmod 2$ and the underlying permutation of $\delta$ is trivial, signs acting by $\pm1\equiv1\pmod2$; that is $L\intersect\widetilde O=\Gamma_{GL}(2)\times D[\pm1]$. An element $E_{e_i,w}$ is congruent to the identity modulo $2B$ exactly when $w\in2D$: $w$ is the $D$-component of $E_{e_i,w}(f_i)-f_i$, and $(d,w)$ is [even]{.other-sense} for all $d\in D$ exactly when $w\in2D$, since $D$ is unimodular. The central shear $\sigma$ is not the identity modulo $2B$, so $\sigma\notin\widetilde O$. An element of $U$ is a product of the $E_{e_i,w}$ with the power $\sigma^c$, and it is the identity modulo $2B$ exactly when $w_1,w_2\in2D$ and $c$ is [even]{.other-sense}: $\sigma$ acts by $f_1\mapsto f_1+e_2$, $f_2\mapsto f_2-e_1$, so $\sigma^2$ is the first [even]{.other-sense} power and is the identity modulo $2B$, while $\sigma$ is not. Hence $U\intersect\widetilde O=\theset{E_{e_1,w_1}E_{e_2,w_2}\sigma^{2c}:w_1,w_2\in2D,\ c\in\bZ}$, generated by the fourteen $E_{e_i,2d_j}$ by additivity and by $\sigma^2$. If $g=\ell u$ is the decomposition of an element of $\Stab_{\widetilde O}(P_0)$, its induced actions on $P_0/2P_0$ and $D/2D$ are trivial. Those induced actions are precisely the $\gamma$ and $\delta$ components of $\ell$, so $\ell\in L\intersect\widetilde O$ by the preceding computation; consequently $u=\ell^{-1}g\in U\intersect\widetilde O$. Intersecting with $\widetilde O$ respects the displayed semidirect splitting, by these graded actions and not merely by normality, and the stated [complete]{.other-sense} family follows.

(2) The sign changes of the @{term:def:definiteness/negative-definite} summand $D$ are spinor-positive, and $U$ is spinor-positive because its real points form a connected unipotent @{term:def:group/group}. On the Levi factor the normalized real spinor @{term:def:spinor-norm/norm} is $\det\gamma$: determinant $+1$ follows from the connected $SL_2(\bR)$ action, and determinant $-1$ from the lift of $J$, namely $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$, whose spinor @{term:def:spinor-norm/norm} is $-1$ by @lem:split-isometry-spinor-norm and @lem:minus-identity-spinor-norm. Thus $\Stab_{\widetilde O^+}(P_0)$ is exactly the $\det\gamma=+1$ part of (1), and the [complete]{.other-sense} family is obtained by omitting $J$.

(3) $\widetilde O=\ker\rho$ by definition, and $\widetilde O^+\subseteq\widetilde O$.
:::

::: {.lemma #lem:o2-line-reduction title="A line family is a family for $\Orth(\latI_{1,8})$"}
Let $v$ be @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} in $B=\latI_{2,9}$, [split]{.other-sense} $B=P\perp K$ with $v\in P\cong\latI_{1,1}$ and $K\cong\latI_{1,8}$ (@lem:odd-unimodular-isotropic-splitting(1)), and put $U_v\definedas\ker\qty{\Stab_{\Orth(B)}(v)\too\Orth(K)}$, so that $\Stab_{\Orth(B)}(v)=\Orth(K)\ltimes U_v$ with $U_v=\theset{E(v,k) : k\in K_{\mathrm{ev}}}$ (@lem:cusp-vector-stabilizer-image' proof).

1. For every generating set $F$ of $\Stab_{\Orth(B)}(v)$, the @{term:def:codomain-of-a-map/image} of $F$ in $\Orth(K)=\Orth(v^{\perp B}/v)$ generates $\Orth(K)$.
2. Conversely, if $F_K$ generates $\Orth(K)$ and $\theset{k_1,\dots,k_9}$ is a $\bZ$-basis of $K_{\mathrm{ev}}$ (of @{term:def:rank-of-free-module/rank} $2+7=9$), then $F_K\cup\theset{E(v,k_i)}$ generates $\Stab_{\Orth(B)}(v)$.

So a [complete]{.other-sense} integral family for the @{term:def:group-orbit/stabilizer} of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line exists if and only if $\Orth(\latI_{1,8})$ admits one.
:::

::: {.proof proves="lem:o2-line-reduction"}

(1) The quotient map $\pi\colon\Stab_{\Orth(B)}(v)\too\Orth(K)$ is onto, so $\pi(\generators{F})=\generators{\pi(F)}=\Orth(K)$.

(2) $\Stab_{\Orth(B)}(v)=\Orth(K)\ltimes U_v$; $\generators{F_K}=\Orth(K)$ by hypothesis, and $\generators{E(v,k_i)}=U_v$ because $k\mapsto E(v,k)$ is an @{term:def:isomorphism-of-objects/isomorphism} of @{term:def:group/groups} from $K_{\mathrm{ev}}$ onto $U_v$ ([@GHS08, §3.1, equation (5)], @lem:cusp-vector-stabilizer-image' proof). A generating set of each factor of a semidirect product generates the product.
:::

::: {.lemma #lem:o2-line-kernel-infinite title="The finite image cannot decide a line family"}
Let $B=U_1\perp K$, $K=U_2\perp D$, $D=\generators{-1}^7$, $v=e_1$.

1. $\Stab_{\Orth(B)}(v)\intersect\ker\rho_{T_\Co}$ contains an element of infinite order:
$$s\definedas\id_{U_1}\perp t_K(e_2,2d_1),\qquad
t_K(e_2,2d_1)(x)=x-(x,2d_1)e_2+(x,e_2)\,2d_1+2(x,e_2)e_2 .$$
2. $K$ is unimodular, and for $\varphi\in\Orth(K)$ the @{term:def:codomain-of-a-map/image} $\rho(\id_{U_1}\perp\varphi)$ depends on $\varphi$ only modulo $2$, so the restriction of $\rho$ to $\Orth(K)$ factors through the finite @{term:def:group/group} $\GL(K/2K)$; its @{term:def:kernel-cokernel} is therefore infinite, containing $s$ of (1). Consequently the equality $\rho(\generators{F})=\rho(\Stab_{\Orth(B)}(v))$, for a finite $F\subset\Stab_{\Orth(B)}(v)$, is a necessary and not a sufficient condition for $\generators{F}=\Stab_{\Orth(B)}(v)$.
:::

::: {.proof proves="lem:o2-line-kernel-infinite"}

(1) $2d_1\in K_{\mathrm{ev}}$ because $(2d_1)^2=-4$, so $t_K(e_2,2d_1)$ is an integral isometry of $K$; it is the identity modulo $2K$ because its displacements are multiples of $2$; and $2K\subseteq2B$, so $s\in\ker\rho_{T_\Co}$. It fixes $e_1$, so $s\in\Stab_{\Orth(B)}(v)$. By the additive composition law of the transvections [@GHS08, §3.1, equation (5)], $s^m=\id_{U_1}\perp t_K(e_2,2md_1)$ for every integer $m$. In particular $s^m(f_2)=f_2+2md_1+2m^2e_2$, which differs from $f_2$ for every $m\neq0$. Thus $s$ has infinite order.

(2) $K=\latI_{1,8}$ is unimodular, so $A_K=K^*/K=0$. An isometry of $B$ fixing $v$ acts on $v^{\perp B}/v\cong K$, and on $A=B/2B$; the classes of $K$ generate $B/2B$ modulo those of $U_1$, so $\ker\rho$ meets $\Orth(K)$ in the isometries of $K$ that are trivial modulo $2K$. A proper subgroup with the same discriminant @{term:def:codomain-of-a-map/image} as the vector @{term:def:group-orbit/stabilizer} is $\Orth(K)\ltimes E(v,3K_{\mathrm{ev}})$: the sublattice $3K_{\mathrm{ev}}$ is invariant under $\Orth(K)$ and proper in $K_{\mathrm{ev}}$, and $E(v,3k)\equiv E(v,k)\pmod{2B}$ because $3k\equiv k\pmod{2K}$ and $9k^2/2\equiv k^2/2\pmod2$. This subgroup is @{term:def:module-subcategories}, by the [complete]{.other-sense} Levi family proved below and the nine transvections with parameters three times a @{term:def:based-module} of $K_{\mathrm{ev}}$. Thus [even]{.other-sense} for finite generating families, equality of the discriminant @{term:def:codomain-of-a-map/images} does not imply equality of the integral @{term:def:group/groups}.
:::

::: {.remark #rmk:o2-record-line title="The standard integral line families"}
The finite discriminant @{term:def:codomain-of-a-map/image} of the vector @{term:def:group-orbit/stabilizer} has order $89\,181\,388\,800$ (@lem:cusp-vector-stabilizer-image(1)). Explicit integral lifts are given by the nine transvections and the square-$\pm2$ @{term:def:reflection-in-a-vector/reflections} in `computations/reports/coble_vector_parabolic_generators.py`, and by the $240$ root @{term:def:reflection-in-a-vector/reflections} at $u=e_0+e_2$ in `computations/reports/coble_full_discriminant_root_lifts.py`. Integral generation additionally requires generation of the Levi factor $\Orth(\latI_{1,8})$ (@lem:o2-line-reduction).
:::

::: {.lemma #lem:o2-ert-hr-transport title="The integral transport to Heckman--Rieken and Everitt--Ratcliffe--Tschantz"}
Write $K=U_2\perp D$, with $U_2=\generators{e_2,f_2}$ and $D=\generators{d_1,\dots,d_7}$ as above. Put
$$
a=-2e_2-2f_2+\sum_{j=1}^7d_j,\qquad z=d_7-f_2,
$$
and define
$$
\beta_0=f_2-d_1-d_2,\qquad
\beta_1=-e_2-2f_2+\sum_{j=2}^7d_j,\qquad
\beta_i=d_{i-1}-d_i\quad(2\le i\le7).
$$
In the HR @{term:def:lattice/lattice} $\bZ^{8,1}$, with @{term:def:based-module} $\varepsilon_0,\dots,\varepsilon_8$, form $(\varepsilon_0)^2=-1$ and $(\varepsilon_i)^2=1$ for $i>0$, put $v_8=3\varepsilon_0-\sum_{i=1}^8\varepsilon_i$, and let $\alpha_0=\varepsilon_0-\varepsilon_1-\varepsilon_2-\varepsilon_3$, $\alpha_i=\varepsilon_i-\varepsilon_{i+1}$ for $1\le i\le7$. Then

1. The linear map $\Phi\colon-K\isoto\bZ^{8,1}$ determined by $a\mapsto v_8$, $\beta_i\mapsto\alpha_i$ ($0\le i\le7$) is an integral isometry with integral inverse, and $\Phi(z)=\varepsilon_8$.
2. If $M_8$ is the $9\times9$ matrix displayed in [@ERT10, §2, p. 7] in the $n=8$ special-case discussion, then, after moving its time coordinate to the front and reversing the signs of its eight spatial coordinates, $\Phi m\Phi^{-1}=M_8$, where $m=-r_a$ is the identity on $\bZ a$ and minus the identity on $a^{\perp K}$.
3. The @{term:def:projective-action/projective} classes in the $n=8$ construction of [@ERT10, §2, pp. 6--7] lift to integral time-oriented @{term:def:lattice-isometries/orthogonal-groups} without losing elements: a scalar real matrix $\lambda I$ is @{term:def:orthogonal-complement/orthogonal} only for $\lambda=\pm1$, and the time-oriented @{term:def:projective-action/projective} class has a unique integral representative.
:::

::: {.proof proves="lem:o2-ert-hr-transport"}
(1) Use the explicit coordinates $x=t e_2+s f_2+\sum_{j=1}^7 u_j d_j$ and $U=\sum_j u_j$. The map to the HR coordinates $(x_0,\ldots,x_8)$ is
$$
x_0=-4t-s-U,\qquad x_1=3t+s+U,\qquad x_{j+1}=t+u_j\quad(1\leq j\leq7).
$$
Its inverse is integral: $t=-(x_0+x_1)$, $u_j=x_{j+1}-t$, and $s=x_1-3t-\sum_j u_j$. Direct expansion gives $-x_0^2+x_1^2+\sum_{j=1}^7 x_{j+1}^2=-2ts+\sum_j u_j^2$, the negative of the form of $K$; @{term:def:numerical-polarization/polarization} gives the bilinear equality. Substitution gives $\Phi(a)=v_8$, $\Phi(\beta_i)=\alpha_i$ for every $0\leq i\leq7$, and $\Phi(z)=\varepsilon_8$. Thus this is an integral anti-isometry of forms, or equivalently the stated isometry of $-K$ onto the HR @{term:def:lattice/lattice}. The time coordinate $\varepsilon_0$ selects the negative-cone component, and the simple roots and vertex $v_8$ agree with the listed coordinates [@HR14, §2, Theorem 2.1 and adjacent coordinate lists, pp. 7--8]. The script `computations/reports/coble_833-ert-hr-transport.py` also checks the @{term:def:based-module} determinants and all these matrix identities.

(2) One checks directly that $a^2=1$ and $m=-r_a$; its matrix and $M_8$ are compared by the stated permutation in that script. ERT's matrix is Gram preserving in its own last-time-coordinate convention, and the permutation is the coordinate change to HR's first-time-coordinate convention.

(3) Two matrices in one @{term:def:projective-action/projective} @{term:def:orthogonal-complement/orthogonal} class differ by a scalar, hence by $\pm I$. The element $-I$ interchanges the two components of the negative light @{term:def:closed-cone/cone}, so each @{term:def:projective-action/projective} class acting on the chosen component has exactly one time-oriented representative. That representative is integral by ERT's construction of the @{term:def:definiteness/lorentzian} matrices.
:::

::: {.theorem #thm:o2-line-family title="Complete generating families for the full integral group and its line stabilizer"}
Retain @lem:o2-ert-hr-transport, and let $O^+_{\mathrm{time}}(K)$ be the time-oriented integral @{term:def:group/group} pulled back through $\Phi$ from $\Orth^+(\bZ^{8,1})$ in [@HR14, Theorem 2.1]. Then

1. $O^+_{\mathrm{time}}(K)=\generators{r_{\beta_0},\dots,r_{\beta_7},r_z}$.
2. $\Orth(K)=O^+_{\mathrm{time}}(K)\times\generators{-\id_K}$, so the nine @{term:def:reflection-in-a-vector/reflections} of (1) together with $-\id_K$ generate $\Orth(K)$.
3. For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $v\in B$ and $L=\bZ v$, the @{term:def:group/group} $\Stab_{\Orth(B)}(v)$ is generated by these ten isometries, extended by $\id_P$, together with the nine transvections $E(v,k)$ for $k$ in the $\bZ$-basis $e_2,f_2,d_1+d_7,\dots,d_6+d_7,2d_7$ of $K_{\mathrm{ev}}$. For the line @{term:def:group-orbit/stabilizer},
$$\Stab_{\Orth(B)}(L)=\Stab_{\Orth(B)}(v)\times\generators{-\id_B},$$
and adjoining $-\id_B$ therefore gives a [complete]{.other-sense} integral family.
:::

::: {.proof proves="thm:o2-line-family"}

(1) [@HR14, Theorem 2.1] states that $\Orth^+(\bZ^{8,1})$, the forward Lorentz @{term:def:group/group} preserving a component of the negative light @{term:def:closed-cone/cone}, is generated by @{term:def:reflection-in-a-vector/reflections} in its roots of @{term:not:lattice-basic-invariants/norms} $1$ and $2$, and displays the simple roots $\alpha_0,\dots,\alpha_8$ with $\alpha_8=\varepsilon_8$. A fundamental chamber's simple @{term:def:reflection-in-a-vector/reflections} generate the @{term:def:coxeter-group}, so the nine corresponding @{term:def:reflection-in-a-vector/reflections} generate the @{term:def:group/group}. Transport them by @lem:o2-ert-hr-transport: $\alpha_0,\dots,\alpha_7$ give $\beta_0,\dots,\beta_7$, and $\alpha_8$ gives $z$. These are integral @{term:def:reflection-in-a-vector/reflections} in vectors of @{term:def:saturation/primitive} squares $-2,-2$ and $-1$ on $K$. The superscript $+$ here is time @{term:def:orientation-classes/orientation}, not the normalized real spinor @{term:def:kernel-cokernel} of @conv:spinor-positive-subgroup.

(2) In the HR model, $-I$ interchanges the two components of the negative light @{term:def:closed-cone/cone}, @{term:def:commutative-diagram/commutes} with every isometry, and is not time-oriented. Every isometry either @{term:def:group-orbit/preserves} or interchanges those components, so multiplication by $-I$ as necessary gives the direct product. Transporting back proves the full integral generation.

(3) Apply @lem:o2-line-reduction with the @{term:def:group/generating-family} from (2); its nine transvections use exactly the displayed $\bZ$-basis of $K_{\mathrm{ev}}$. Finally, any isometry stabilizing $L$ sends $v$ to $\pm v$, and $-\id_B$ is central, belongs to no vector-fixing @{term:def:group/group} with $v\neq0$, and is already in $\Orth(B)$. This proves the direct product and [completes]{.other-sense} the line family.
:::

::: {.lemma #lem:o2-explicit-transversal title="A generating family from an enumerated transversal"}
Let $S$ be a @{term:def:group/group}, $F$ a finite [symmetric]{.other-sense} generating set of $S$, $\rho\colon S\too H$ a homomorphism into a finite @{term:def:group/group} acting on a set $\Omega$, $W\in\Omega$, $P\definedas\Stab_H(W)$ the @{term:def:group-orbit/stabilizer} of $W$, $K\definedas S\intersect\rho^{-1}(P)$, and
$$\mathcal W\definedas\theset{\rho(s)^{-1}W : s\in S},$$
the @{term:def:group-orbit/orbit} of $W$, a finite subset of $\Omega$. For $V\in\mathcal W$ choose $t_V\in S$ with $\rho(t_V)^{-1}W=V$, and put $t_W\definedas1$.

1. The map $Ks\mapsto\rho(s)^{-1}W$ is a bijection $K\backslash S\isto\mathcal W$; in particular the $t_V$ form a left transversal of $K$ in $S$.
2. For $V\in\mathcal W$ and $f\in F$ put $V'\definedas\rho(f)^{-1}V$. Then $t_Vft_{V'}^{-1}\in K$.
3. $K$ is generated by the finite set $\theset{t_Vft_{V'}^{-1} : V\in\mathcal W,\ f\in F}$.
:::

::: {.proof proves="lem:o2-explicit-transversal"}

(1) *Well defined.* For $k\in K$ one has $\rho(ks)^{-1}W=\rho(s)^{-1}\rho(k)^{-1}W=\rho(s)^{-1}W$, because $\rho(k)\in P$ stabilizes $W$. @{term:def:injective-map/initial-injective}. If $\rho(s)^{-1}W=\rho(s')^{-1}W$, then $\rho(s's^{-1})W=\rho(s')\rho(s)^{-1}W=\rho(s'){\rho(s')}^{-1}W=W$, so $\rho(s's^{-1})\in P$ and $s's^{-1}\in K$, that is $Ks=Ks'$. *Surjective.* Given $V=\rho(s)^{-1}W\in\mathcal W$, the element $t_V$ has the same property, so $Ks$ maps onto $V$ and every $V$ is attained.

(2) Put $g\definedas\rho(t_Vft_{V'}^{-1})=\rho(t_V)\rho(f)\rho(t_{V'})^{-1}$. Then
$$gW=\rho(t_V)\rho(f)\rho(t_{V'})^{-1}W=\rho(t_V)\rho(f)V'=\rho(t_V)\rho(f)\rho(f)^{-1}V=\rho(t_V)V=\rho(t_V)\rho(t_V)^{-1}W=W,$$
using $\rho(t_{V'})^{-1}W=V'$ and $\rho(t_V)^{-1}W=V$; so $g\in P$ and $t_Vft_{V'}^{-1}\in\rho^{-1}(P)\intersect S=K$.

(3) Let $k\in K$ and write $k=f_1\cdots f_m$ with $f_i\in F$, possible because $F$ generates $S$ and is @{term:def:form-axioms/symmetric}. Put $V_i\definedas\rho(f_1\cdots f_i)^{-1}W$; then $V_0=V_m=W$, since $\rho(k)\in P$, and $V_i=\rho(f_i)^{-1}V_{i-1}$, so each pair $(V_{i-1},f_i)$ is one of the pairs of (2) with $V_i$ in the role of $V'$. Every factor of the product $\prod_{i=1}^{m}t_{V_{i-1}}f_it_{V_i}^{-1}$ therefore lies in $K$ by (2), and the product telescopes:
$$\prod_{i=1}^{m}t_{V_{i-1}}f_it_{V_i}^{-1}=t_{V_0}\,f_1\cdots f_m\,t_{V_m}^{-1}=t_W\,k\,t_W^{-1}=k.$$
So $K=\generators{\theset{t_Vft_{V'}^{-1}}}$.
:::

Applying this Schreier construction to $S=\Stab_{\Orth(T_\Co)}(x)$ gives a finite integral @{term:def:group/generating-family} for the $R_\Gamma$-stabilizer: the transversal is finite because the @{term:def:group-orbit/orbit} $\mathcal W$ is finite.

::: {.lemma #lem:o2-marked-integral-isometry title="An integral isometry carrying the degree-two marked $U(2)$ block to the computational block"}
Take the *marked* decomposition of the Coble @{term:def:lattice/lattice}
$$
T_\Co^{\mathrm{src}}=\ZZ h\perp U(2)_{\mathrm{src}}\perp E_8(2),\qquad h^2=2
$$
of [@DK13, equation (3.6)], with negative-definite $E_8$ and with the $U(2)$ discriminant summand distinguished by [@Ste91, Proposition 2.7; @AEGS25, Definition 2.6]. On dividing the form by $2$, write $B_{\mathrm{src}}=\ZZ h\perp U_{\mathrm{src}}\perp E_8$ with $h^2=1$. In the computational @{term:def:lattice/lattice} $B=U_1\perp U_2\perp D$, where $D=\generators{-1}^7$ has @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module} $d_1,\ldots,d_7$, define in $U_2\perp D$
$$
\begin{aligned}
a&=-2e_2-2f_2+\sum_{j=1}^{7}d_j,\\
\beta_0&=f_2-d_1-d_2,\\
\beta_1&=-e_2-2f_2+\sum_{j=2}^{7}d_j,\\
\beta_i&=d_{i-1}-d_i\qquad(2\le i\le7).
\end{aligned}
$$
Choose simple roots $\alpha_0,\ldots,\alpha_7$ of the negative-definite @{term:def:codomain-of-a-map/source} $E_8$ whose Dynkin diagram has @{term:def:coxeter-diagram-edge/edges} $(0,3),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7)$. Then the map
$$
m:B_{\mathrm{src}}\too B,\qquad
h\longmapsto a,\quad
e_{\mathrm{src}}\longmapsto e_1,\quad
f_{\mathrm{src}}\longmapsto f_1,\quad
\alpha_i\longmapsto\beta_i
$$
is an integral @{term:def:lattice/lattice} isometry with integral inverse. After multiplying both forms by $2$, it identifies the distinguished $U(2)_{\mathrm{src}}$ with $2U_1$ and therefore identifies the specified discriminant block $A_{U(2)}$ with
$$W=\generators{[e_1/2],[f_1/2]}\leq A_{B(2)}=B/2B.$$
Consequently the subgroup $\rho^{-1}(\Stab_{\Orth(q)}(W))$ in the integral Schreier construction is the coordinate realization, through the explicit marked isometry $m$, of the *original* @{term:def:hsd-arithmetic-subgroup/arithmetic} $R_\Gamma$, rather than a subgroup inferred from the @{term:def:group-orbit/orbit} counts of an unspecified block.
:::

::: {.proof proves="lem:o2-marked-integral-isometry"}
In $U_2\perp D$ the bilinear form is determined by $(e_2,f_2)=1$, $e_2^2=f_2^2=0$, $d_i^2=-1$ and all other @{term:def:based-module} pairings zero. Direct expansion gives
$$
a^2=8-7=1,\qquad (a,\beta_i)=0,\qquad \beta_i^2=-2\quad(0\le i\le7).
$$
The only nonzero pairings $(\beta_i,\beta_j)$ for $i<j$ are $+1$ precisely at the seven displayed Dynkin @{term:def:coxeter-diagram-edge/edges}. Thus the $\beta_i$ have the negative $E_8$ simple-root Gram matrix, of determinant $1$. More strongly, the $9\times9$ integer matrix with *columns* $a,\beta_0,\ldots,\beta_7$ in the ordered @{term:def:based-module} $(e_2,f_2,d_1,\ldots,d_7)$ has determinant $-1$ (expansion of the displayed coordinates). Hence these nine vectors form a $\ZZ$-basis of $U_2\perp D$, not merely a finite-index or rational sublattice; their @{term:def:orthogonal-complement/orthogonal} Gram matrix is $\generators{1}\perp E_8$. Appending the unchanged @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} $(e_1,f_1)$ produces an integral Gram-preserving @{term:def:based-module} map $m$ of the whole $B_{\mathrm{src}}$, with determinant $\pm1$, so its inverse is integral. This simultaneously proves the @{term:def:lattice/lattice} @{term:def:isomorphism-of-objects/isomorphism} and its compatibility with the marked @{term:def:hyperbolic-plane/hyperbolic} summand. On scaling by $2$, the discriminant quotient of $2U_{\mathrm{src}}$ maps to that of $2U_1$ by the very same integral isometry.
:::

## The stable-group line stabilizer {#sec-o2-stable-line}

The @{term:conv:stable-subgroup/stable} level is $\widetilde O=\ker\rho=\Gamma_B(2)=\theset{g\in\Orth(T_\Co):g\equiv\id\bmod2B}$. Its three character @{term:def:kernel-cokernel/kernels} have indices $2,2,4$ (@thm:o2-stable-line); [complete]{.other-sense} integral families are given by @thm:o2-stable-level-two-generation.

Keep the notation of @lem:cusp-vector-stabilizer-image: $v$ is @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic}, $L=\bZ v$, $B=P\perp K$ with $P=\bZ v\oplus\bZ w\cong\latI_{1,1}$ and $K=v^{\perp B}/v\cong\latI_{1,8}$, $K_{\mathrm{ev}}=\theset{k\in K : k^2\in2\bZ}$, and
$$\Stab_{\Orth(B)}(v)=\Orth(K)\ltimes U_v,\qquad U_v=\theset{E(v,k) : k\in K_{\mathrm{ev}}},$$
the $\Orth(K)$ being the lift acting trivially on $P$. Write $\Gamma_K(2)\definedas\ker\qty{\Orth(K)\too\Orth(K/2K)}=\theset{\varphi : \varphi\equiv\id\pmod{2K}}$.

::: {.lemma #lem:o2-level-two-membership title="The level-two membership laws of the line parabolic"}
1. For $k\in K_{\mathrm{ev}}$ the transvection $E(v,k)$ lies in $\widetilde O$ if and only if $k\in2K$; hence $U_v\intersect\widetilde O=\theset{E(v,2k) : k\in K}$, a @{term:def:free-module/free} abelian @{term:def:group/group} of @{term:def:rank-of-free-module/rank} $9$, and $E(v,k)E(v,k')=E(v,k+k')$ makes $k\mapsto E(v,2k)$ an @{term:def:isomorphism-of-objects/isomorphism} onto it from $(K,+)$.
2. For $\varphi\in\Orth(K)$ the lift $\id_P\perp\varphi$ lies in $\widetilde O$ if and only if $\varphi\in\Gamma_K(2)$.
3. Consequently
$$\Stab_{\widetilde O}(v)=\qty{\id_P\perp\Gamma_K(2)}\ltimes\theset{E(v,2k) : k\in K},\qquad
\Stab_{\widetilde O}(L)=\Stab_{\widetilde O}(v)\times\generators{-\id_B}.$$
:::

::: {.proof proves="lem:o2-level-two-membership"}

(1) Recall $E(v,k)(x)=x-(x,k)v+(x,v)k-\tfrac12(k,k)(x,v)v$ and $E(v,k)(w)=w-\tfrac12(k,k)v+k$ (@lem:cusp-vector-stabilizer-image' proof). Modulo $2B$ the displacement of $w$ has $K$-component $k$, so $E(v,k)\equiv\id\pmod{2B}$ forces $k\in2K$; and $k\in2K$ forces $(x,k)\in2\bZ$ for all $x\in B$ ($K$ being unimodular, so $k=2k'$ gives $(x,k)=2(x,k')$), $\tfrac12(k,k)=2(k',k')\in2\bZ$, and $k\in2B$, so every displacement lies in $2B$. Since $\widetilde O=\theset{g\equiv\id\bmod2B}$ this is the stated membership law. The @{term:def:rank-of-free-module/rank} is $\rank K=9$, and additivity in the second argument is [@GHS08, §3.1, equation (5)], checked exactly together with the two boundary cases $k=d_1+d_2\notin2K$ and $k=2d_1\in2K$ in `computations/reports/coble_833-stable-line-level2.py`, part 1 and 3. The second case is also the warning that the parameter is a @{term:def:based-module} of $K$, not of $K_{\mathrm{ev}}$: $2d_1\notin2K_{\mathrm{ev}}$, because $d_1\notin K_{\mathrm{ev}}$, while $E(v,2d_1)\in\widetilde O$.

(2) $\id_P\perp\varphi$ is congruent to the identity modulo $2B$ if and only if $\varphi$ is congruent to the identity modulo $2K$, $P$ being unimodular and $B=P\perp K$.

(3) Let $g\in\Stab_{\Orth(B)}(v)$ and write $g=(\id_P\perp\varphi)u$ with $\varphi\in\Orth(K)$ and $u\in U_v$. Its induced isometry on $v^{\perp B}/v\cong K$ is $\varphi$. If $g\in\widetilde O$, that induced action is trivial on $K/2K$, so $\varphi\in\Gamma_K(2)$. By (2), $\id_P\perp\varphi\in\widetilde O$; consequently $u=(\id_P\perp\varphi)^{-1}g\in\widetilde O$ too, and (1) gives $u=E(v,2k)$ for some $k\in K$. The other inclusion is immediate from (1) and (2). This proves the vector-stabilizer decomposition directly from the induced $K$-action, without invoking normality. Now let $g\in\Stab_{\widetilde O}(L)$. Either $gv=v$ and $g\in\Stab_{\widetilde O}(v)$, or $gv=-v$ and $-g\in\Stab_{\widetilde O}(v)$. Since $-\id_B$ is central, lies in $\widetilde O$ because $(-I)-I=-2I$, and is not in the vector @{term:def:group-orbit/stabilizer}, the second stated direct product follows.
:::

::: {.theorem #thm:o2-stable-level-two-generation title="The complete integral level-two family for $\Orth(\latI_{1,8})$"}
In @lem:o2-ert-hr-transport, define the $240$ @{term:def:reflection-in-a-vector/reflections}
$$
\mathcal S\definedas\theset{r_{a+\zeta}:\zeta\in a^{\perp K},\ \zeta^2=-2},
\qquad m\definedas-r_a,
$$
and let $\Gamma_{K,\mathrm{time}}(2)\definedas\Gamma_K(2)\intersect O^+_{\mathrm{time}}(K)$. Then

1. $\Gamma_1\definedas\generators{\mathcal S}$ is the norm-one @{term:def:reflection-in-a-vector/reflection} subgroup in the HR convention, and $[\Gamma_{K,\mathrm{time}}(2):\Gamma_1]=2$;
2. $\Gamma_{K,\mathrm{time}}(2)=\generators{\Gamma_1,m}$ and
$$\Gamma_K(2)=\Gamma_{K,\mathrm{time}}(2)\times\generators{-\id_K},$$
so $\mathcal S\cup\theset{m,-\id_K}$ is a [complete]{.other-sense} integral @{term:def:group/generating-family} for $\Gamma_K(2)$;
3. the $35$-element family of @rmk:o2-stable-line-level-four does not generate $\Gamma_K(2)$.
:::

::: {.proof proves="thm:o2-stable-level-two-generation"}

(1) In the HR model, the proof of [@HR14, Theorem 2.2, p. 9] identifies $Q_0=v_8^{\perp}\intersect\bZ^{8,1}$ with the $E_8$ root @{term:def:lattice/lattice}. For each $E_8$ root $\eta$, the vector $\eta+v_8$ has @{term:not:lattice-basic-invariants} $1$ and is integral. There are $240$ such roots $\eta$; the long-simple-root @{term:def:weyl-group} $\Sigma^8=W(E_8)$ is transitive on them, and $\varepsilon_8=(\varepsilon_8-v_8)+v_8$ is one of these vectors. Hence these $240$ vectors are exactly the $\Sigma^8$-conjugates of the short simple root $\varepsilon_8$ and give the norm-one side @{term:def:reflection-in-a-vector/reflections} of the polytope $P$ in the $n=8$ construction of [@HR14, Theorem 2.2]. Transporting by @lem:o2-ert-hr-transport turns them into $\mathcal S$. By [@HR14, Theorem 2.2, p. 9], the norm-one @{term:def:reflection-in-a-vector/reflection} subgroup $\Gamma_1$ has @{term:def:index} $2$ in the time-oriented principal congruence subgroup at $n=8$. This is an application at @{term:def:rank-of-free-module/rank} $9$ and time @{term:def:orientation-classes/orientation}, not a Witt-index or spinor-kernel statement.

(2) The proof of [@HR14, Theorem 2.2] shows that $\Gamma_0\intersect\Gamma(2)=\{\pm1\}$ for $n=8$, where $\Gamma_0=W(E_8)$ fixes $v_8$ and acts on $Q_0=E_8$. Its nontrivial element is the longest element $-\id_{E_8}$. The same proof gives $\Gamma=\Gamma_1\rtimes\Gamma_0$, so $\Gamma_1\intersect\Gamma_0=1$. Under @lem:o2-ert-hr-transport the nontrivial element is $m=-r_a$, which is the identity on $\bZ a$ and minus the identity on $a^{\perp K}$; hence $m\notin\Gamma_1$. It is integral and $m\equiv\id\pmod{2K}$, since $r_a$ has displacement $2(x,a)a$ and $-I\equiv I\pmod2$. Thus it supplies the second coset. Finally, $-\id_K$ is congruent to the identity modulo $2K$ and interchanges the two time components; multiplication by it exactly as in @thm:o2-line-family gives the stated direct product and [completes]{.other-sense} the full integral level-two family.

(3) Every @{term:def:reflection-in-a-vector/reflection} $r_{d_j},r_{e_2+d_j},r_{f_2+d_j}$ in the $35$-element family has @{term:def:saturation/primitive} @{term:not:lattice-basic-invariants} $-1$, so lies in $\Gamma_1$. [Exact]{.other-sense} [evaluation]{.other-sense} gives
$$
t_K(e_2,2d_j)=r_{e_2+d_j}r_{d_j},\qquad
t_K(f_2,2d_j)=r_{f_2+d_j}r_{d_j}.
$$
All $35$ elements therefore lie in $\Gamma_1$ (the transvections add no new @{term:def:reflection-in-a-vector/reflection} subgroup), whereas $m\notin\Gamma_1$ by (2). This family cannot generate $\Gamma_K(2)$.

Put $w=e_2+f_2+d_1$, so $w^2=1$ and $r_w\in\Gamma_K(2)$. For a level-two isometry $g$, reduction of $(g-I)/2$ modulo $2$ gives an additive class. The $e_2$-coefficient of $(g(e_2)-e_2)/2$ is zero for all $35$ generators, but $r_w(e_2)=e_2-2w$, so that coefficient for $r_w$ is $-1\equiv1\pmod2$. Hence the class of $r_w$ is not in the subgroup generated by their classes, and $r_w$ is not in the @{term:def:group/group} generated by the $35$ elements.
:::

::: {.theorem #thm:o2-stable-line title="The structure and complete families of the four stable-group line stabilizers"}
Let $L$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of $T_\Co$, with $v$ a @{term:def:saturation/primitive} generator. In the unscaled @{term:def:unimodular/unimodular-lattice} $B$ put $K=L^{\perp B}/L\cong\latI_{1,8}$. The induced quotient in $T_\Co=B(2)$ is $L^{\perp T_\Co}/L=K(2)$; the integral @{term:def:hsd-parabolic-subgroup/parabolic} and primitive-norm formulas below use the unscaled form on $B$.

1. (Structure.) $\Stab_{\widetilde O}(v)=(\id_P\perp\Gamma_K(2))\ltimes\{E(v,2k):k\in K\}$ and $\Stab_{\widetilde O}(L)=\Stab_{\widetilde O}(v)\times\langle-\id_B\rangle$. Relative to the full vector @{term:def:hsd-parabolic-subgroup/parabolic}, the substitutions are precisely $U_v=\{E(v,k):k\in K_{\mathrm{ev}}\}\mapsto\{E(v,2k):k\in K\}$ and $\Orth(K)\mapsto\Gamma_K(2)$; the line has the further central $C_2$.
2. (The unipotent factor is generated.) The transvection factor is generated by the nine $E(v,2k_i)$ for any $\bZ$-basis $k_1,\dots,k_9$ of $K$, by @lem:o2-level-two-membership(1).
3. (The character subgroups.) $\Stab_{\widetilde O\intersect SO}(L)$ and $\Stab_{\widetilde O\intersect\Orth^+}(L)$ have @{term:def:index} exactly $2$ in $\Stab_{\widetilde O}(L)$, while $\Stab_{\widetilde O\intersect SO^+}(L)$, the joint @{term:def:kernel-cokernel} of $(\det,\spinornorm_\bR)$, has @{term:def:index} exactly $4$. Indeed all four character pairs are realized inside the vector @{term:def:group-orbit/stabilizer}: $\id_P\perp r_{d_1}$, $\id_P\perp(-\id_K)$ and their product have pairs $(-1,1)$, $(-1,-1)$ and $(1,-1)$, respectively, and the identity has $(1,1)$. These witnesses already fix $v$, so passing from $v$ to $L$ does not change the character @{term:def:codomain-of-a-map/image}.
4. (Discriminant @{term:def:codomain-of-a-map/images}.) $\rho\qty{\Stab_\Gamma(L)}=1$ for each of $\Gamma=\widetilde O$, $\widetilde O\intersect SO$, $\widetilde O\intersect\Orth^+$, $\widetilde O\intersect SO^+$; so for these four @{term:def:group/groups} the @{term:def:group-orbit/stabilizer}'s discriminant @{term:def:codomain-of-a-map/image} needs no @{term:def:group/generating-family} at all, because each is a subgroup of $\ker\rho$.
5. ([Complete]{.other-sense} integral families.) A [complete]{.other-sense} family for $\Stab_{\widetilde O}(v)$ consists of $\id_P\perp\mathcal S$, $\id_P\perp m$, $\id_P\perp(-\id_K)$ and the nine transvections $E(v,2k_i)$ from (2); adjoining $-\id_B$ gives $\Stab_{\widetilde O}(L)$. The three character @{term:def:group-orbit/stabilizers} have [complete]{.other-sense} families obtained from this line family by @lem:o2-even-part, after adjoining the [odd]{.other-sense} witness needed in each case to the displayed generating set: use $t:=r=\id_P\perp r_{d_1}$ for determinant, $t:=rh$ for spinor, and the transversal $\{1,r,h,rh\}$ for the joint quotient.
:::

::: {.proof proves="thm:o2-stable-line"}

(1), (2) are @lem:o2-level-two-membership(3) and (1).

(3) An element of $\Stab_{\widetilde O}(L)$ lies in $SO$ and $\Orth^+$ exactly when the corresponding characters are $+1$. The witnesses realize the full map $(\det,\spinornorm_\bR)$ onto $\{\pm1\}^2$: first, $\id_P\perp r_{d_1}$ with $r_{d_1}$ the @{term:def:reflection-in-a-vector/reflection} of $K$ in the vector $d_1$ of square $-1$: it is an integral isometry congruent to the identity modulo $2K$, and its characters are $(\det,\spinornorm_\bR)=(-1,+1)$ (@def:spinor-norm: a @{term:def:reflection-in-a-vector/reflection} in a negative vector has trivial normalized real spinor @{term:def:spinor-norm/norm}); $\id_P\perp(-\id_K)$ is congruent to the identity modulo $2K$ and has characters $(-1,-1)$ because $\det(-\id_K)=(-1)^9$ and $\spinornorm_\bR(-\id_K)=-1$ by @lem:minus-identity-spinor-norm with $K$ of @{term:def:maximal-positive-definite-subspace/positive-index} one; their product has $(+1,-1)$. All three lie in $\id_P\perp\Gamma_K(2)$ by @lem:o2-level-two-membership(2), hence already in $\Stab_{\widetilde O}(v)$. Surjectivity of $(\det,\spinornorm_\bR)$ gives indices $2$, $2$ and $4$ for its two coordinate @{term:def:kernel-cokernel/kernels} and its joint @{term:def:kernel-cokernel}, respectively.

(4) Every element of $\widetilde O$ is $\equiv\id\bmod2B$, hence acts trivially on $A=B/2B$; that is $\rho=1$ on all of $\widetilde O$, and the three other @{term:conv:stable-subgroup/stable} @{term:def:group/groups} are subgroups of it.

(5) The Levi factor is generated by @thm:o2-stable-level-two-generation(2), the unipotent factor by (2), and the central line factor by $-\id_B$. Adjoin $r$ and $rh$ to the displayed finite family if necessary. Then @lem:o2-even-part applies to the determinant character with $t=r$, to the spinor character with $t=r h$, and, by its final sentence, to the joint character with the transversal $\{1,r,h,rh\}$. The character values in (3) prove that these are transversals.
:::

::: {.remark #rmk:o2-primitive-reflections title="Which primitive reflections have level two"}
For a @{term:def:saturation/primitive} $w\in K$, unimodularity gives an $x$ with $(x,w)=1$. Integrality of $s_w(x)=x-2(x,w)w/w^2$ forces $w^2\mid2$, so @{term:def:saturation/primitive} square $\pm1,\pm2$ are the only possibilities. If $w^2=\pm2$, then $s_w(x)-x=\pm(x,w)w\notin2K$ for $x$ with [odd]{.other-sense} $(x,w)$, so $s_w\notin\Gamma_K(2)$; if $w^2=\pm1$, then $s_w(x)-x=\mp2(x,w)w\in2K$, so it does belong. This is stated only for @{term:def:saturation/primitive-vectors}: @{term:def:lattice-divisibility/divisibility} changes the @{term:def:reflection-in-a-vector/reflection} formula but not the underlying @{term:def:endomorphism-monoid/involution}, and for example $s_{2d_1}=s_{d_1}$ although $(2d_1)^2=-4$.
:::

::: {.remark #rmk:o2-stable-line-level-four title="The finite datum: the level-four classes"}
Any [complete]{.other-sense} family for $\Gamma_K(2)$ must have its classes in $\Gamma_K(2)/\Gamma_K(4)$ spanning the @{term:def:codomain-of-a-map/image} of $\Gamma_K(2)$ there. That @{term:def:codomain-of-a-map/image} lies in the space of $A\in\Mat_9(\bF_2)$ with $A^{t}\bar G+\bar GA=0$, $\bar G$ the reduction of the Gram matrix of $K$, of $\bF_2$-dimension $45$; and the $35$ elements $r_{d_j}$, $t_K(e,2d_j)$, $t_K(f,2d_j)$, $r_{e+d_j}$, $r_{f+d_j}$ ($1\le j\le7$) — all of them integral isometries congruent to the identity modulo $2K$, $21$ of them fixing the line $\bZ e$ — span $21$ dimensions there. The further element $r_{e+d_1+d_2}\,r_{e+d_1-d_2}$ of $\Gamma_K(2)$ has its class inside that $21$-dimensional span. So the level-four datum is a necessary condition only and proves no generation conclusion: neither the number $21/45$ nor the containment of the further element decides completeness. The [complete]{.other-sense} family and the failure of the $35$-element family are instead established by @thm:o2-stable-level-two-generation. The level-four classes are computed in `computations/reports/coble_833-stable-line-level2.py`, part 5.
:::

::: {.remark #rmk:o2-old-stable-family title="The $35$-element subgroup"}
The question whether the $35$ elements generate $\Gamma_K(2)$ is answered no by @thm:o2-stable-level-two-generation(3): they lie in the norm-one @{term:def:reflection-in-a-vector/reflection} subgroup $\Gamma_1$, while $m$ lies outside it. This does not assert the separate, unused question whether those $35$ elements generate all of $\Gamma_1$. The displayed [complete]{.other-sense} family in @thm:o2-stable-level-two-generation(2) is the one used here. No count of $\mathcal C$, $\mathcal D$, or cusps enters either assertion.
:::

## Congruence subgroups

::: {.theorem #thm:o2-congruence-family title="Complete integral families for the $R_\Gamma$ stabilizers at every representative"}
Keep the notation of @sec-o2-groups, with $B=\latI_{2,9}=U_1\perp U_2\perp D$, $T_\Co=B(2)$ and $\rho\definedas\rho_{T_\Co}$, so that $A=A_{T_\Co}=B/2B$. The two-dimensional subspace
$$W\definedas A_{U(2)}=\generators{[e_1/2],[f_1/2]}=\generators{e_1,f_1}\ \text{in}\ B/2B$$
is the @{term:def:codomain-of-a-map/image} of the $U(2)$ summand: $T_\Co=B(2)=U_1(2)\perp K(2)$ and $K(2)=\latI_{1,8}(2)$ is isometric to $\generators{2}\oplus E_8(2)$, so $U(2)=2U_1$ and its @{term:def:lattice-discriminant-class/discriminant-classes} are those of $e_1,f_1$ by the explicit integral marked isometry @lem:o2-marked-integral-isometry. Let $P=\Stab_{\Orth(q)}(W)$.

1. *(The line.)* Take $S=\Stab_{\Orth(T_\Co)}(e_1)$ and $F$ the symmetrization of the [complete]{.other-sense} family of @thm:o2-line-family — the same family with the inverse of each of its $19$ members adjoined, so a list of $38$ entries. Then $\mathcal W$ has exactly $256$ elements, and the family of @lem:o2-explicit-transversal has $256\cdot38=9728$ entries, of which $1306$ are the identity and $948$ are pairwise distinct integral matrices. It generates $\Stab_{R_\Gamma}(e_1)$, and together with $-\id_B$ it generates
$$\Stab_{R_\Gamma}(\bZ e_1)=\Stab_{R_\Gamma}(e_1)\times\generators{-\id_B}.$$
2. *(The plane.)* Take $S=\Stab_{\Orth(T_\Co)}(P_0)$ with $P_0=\generators{e_1,e_2}$ and $F$ the symmetrization of the [complete]{.other-sense} family of @thm:o2-plane-family, a list of $60$ entries. Then $\mathcal W$ has exactly $768$ elements, and the family has $768\cdot60=46\,080$ entries, of which $4130$ are the identity and $2957$ are pairwise distinct integral matrices. It generates $\Stab_{R_\Gamma}(P_0)$.
3. (Every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line and plane, with integral transport.) More generally, let $x$ be any @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line or plane, and let $x_0$ be the standard object of the same type. Full-$O$ transitivity supplies an integral $g_x\in O$ with $x=g_xx_0$. Let $F_{x_0}$ be the [complete]{.other-sense} integral family of @thm:o2-line-family(3) for the full line @{term:def:group-orbit/stabilizer} (including $-\id_B$) or of @thm:o2-plane-family for the plane, and put $F_x\definedas g_xF_{x_0}g_x^{-1}$, with inverses adjoined. Then $F_x$ generates $\Stab_O(x)=g_x\Stab_O(x_0)g_x^{-1}$. Applying @lem:o2-explicit-transversal to $F_x$, with the same fixed marked $W$, gives a [complete]{.other-sense} finite integral family $\operatorname{Sch}_W(F_x)$ of $\Stab_{R_\Gamma}(x)$, with its own Schreier @{term:def:group-orbit/orbit} $\mathcal W_x$. Different $P$-orbits and different representatives need not have isomorphic @{term:def:group-orbit/stabilizers} or equally large $\mathcal W_x$.
4. These are families of @{term:def:group-orbit/stabilizers} in the full @{term:def:arithmetic-group} $R_\Gamma=\rho^{-1}(P)$. For the positive subgroup, taking the @{term:def:kernel-cokernel} of the real spinor character in each @{term:def:group-orbit/stabilizer} gives the required subgroup; its generators are constructed by the two-coset Schreier procedure of @lem:o2-even-part.
:::

::: {.proof proves="thm:o2-congruence-family"}

Statements (1)--(2) follow from @lem:o2-explicit-transversal. The integral families $F$ are finite, @{term:def:form-axioms/symmetric} and generate the standard @{term:def:group-orbit/stabilizers} by @thm:o2-line-family and @thm:o2-plane-family. Breadth-first search along $V\mapsto\rho(f)^{-1}V$ gives $256$ and $768$ marked spaces, respectively. Storing the integral word $t_V$ at its first visit gives the Schreier elements $t_Vft_{\rho(f)^{-1}V}^{-1}$. Each @{term:def:form-categories/preserves} the [Gram form]{.other-sense}, fixes the specified line or plane and reduces to a @{term:def:group-orbit/stabilizer} of $W$. The telescoping identity in @lem:o2-explicit-transversal(3) proves generation. The table counts all entries, identities, and distinct nonidentity matrices; matrix equality determines the repetitions. Clause (1)'s direct product is @lem:o2-level-two-membership(3), and $\rho(-\id_B)=\id$ gives $-\id_B\in\rho^{-1}(P)$.

For (3), integral transitivity on the two object types is @lem:I29-plus-line-transitivity and @thm:plane-transitivity-tco. If $x=g_xx_0$, conjugation gives $\Stab_O(x)=g_x\Stab_O(x_0)g_x^{-1}$, and transport of a word proves that $F_x$ generates this @{term:def:group/group}; inverses are adjoined to meet the symmetric-family hypothesis. The @{term:def:group-orbit/stabilizer} $\Stab_{R_\Gamma}(x)$ is $\Stab_O(x)\intersect\rho^{-1}(P)$, so @lem:o2-explicit-transversal applies with $S=\Stab_O(x)$ and the unchanged $W$. Its telescoping identity generates the integral @{term:def:group-orbit/stabilizer}. The transporter $g_x$ is integral throughout; no element of a finite quotient is lifted, and $R_\Gamma$ is not conjugated to the @{term:def:group-orbit/stabilizer} of another block.

For the standard line, @prop:coble-cong-point-stabilizer(2) puts $c=[e_1/2]$ in the $P$-orbit of size $2$, so @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} gives $\abs{P\intersect\Stab_Q(c)}=\abs P/2=348\,364\,800$ and hence $|\mathcal W|=\abs{\Stab_Q(c)}/\abs{P\intersect\Stab_Q(c)}=89\,181\,388\,800/348\,364\,800=256$. For the standard decorated plane, @cor:coble-heegner-integral-plane-descent gives @{term:def:group-orbit/orbit} size $2160$, so $\abs{P\intersect S_{(J,s)}}=\abs P/2160=322\,560$ and $|\mathcal W|=247\,726\,080/322\,560=768$. Equivalently $[O:R_\Gamma]=[\Orth(q):P]=67\,456$ gives $|\mathcal W|=67\,456\cdot2/527=256$ and $67\,456\cdot2160/189\,720=768$.
:::

::: {.remark #rmk:o2-congruence-run title="Integral Schreier matrices"}
The file `computations/reports/coble_833-congruence-schreier.json` records the transversals of $256$ and $768$ integral matrices $t_V$, indexed by the three nonzero vectors of $V$. A pair consisting of a state $V$ and a generator $f$ specifies each Schreier matrix $t_Vft_{\rho(f)^{-1}V}^{-1}$. The two resulting lists have $9728$ and $46\,080$ entries; their generation property is @thm:o2-congruence-family.
:::

::: {.remark #rmk:o2-which-summand title="The marked hyperbolic summand"}
The model $B=\latI_{2,9}=U_1\perp U_2\perp D$, $T_\Co=B(2)$, carries two @{term:def:hyperbolic-plane/hyperbolic} summands $2U_1$ and $2U_2$, each isometric to $U(2)$, and the decomposition $T_\Co=\generators{h}\oplus E_{10}(2)$ does not by itself say which of them is the $U(2)$ block: since $2K=I_{1,8}(2)=U(2)\perp\generators{-2}^7$ is isometric to $\generators{2}\oplus E_8(2)$, either @{term:def:hyperbolic-plane} can be paired with a $\generators{2}$-direction inside the other to produce the stated decomposition. @lem:o2-marked-integral-isometry identifies the marked summand by an integral isometry $m$ carrying the original degree-two $U(2)$ summand to $2U_1$; @thm:o2-congruence-family consequently takes $W=\generators{[e_1/2],[f_1/2]}$ without any choice of a new unmarked @{term:def:group/group}. The $P$-orbits have [lengths]{.other-sense} $2$, $120$, $270$, $135$ on the $527$ @{term:def:descent-class/isotropic-classes}, with $[e_1/2]$ in the two-element @{term:def:group-orbit/orbit}. Conjugate choices of $W$ have the same orbit-size multiset, so these sizes do not determine the marked isometry.

For the other block $W'=\generators{[e_2/2],[f_2/2]}$, the Schreier @{term:def:group-orbit/orbit} has $17\,280$ states for the line $\ZZ e_1$, whose class then lies in the @{term:def:group-orbit/orbit} of size $135$, and $768$ states for $P_0$. The @{term:def:group/group} is the conjugate @{term:def:group-orbit/stabilizer} of $W'$. For the marked block $W$ of @lem:o2-marked-integral-isometry, @{term:def:saturation/primitive} @{term:def:descent-class/isotropic-classes} with zero $E_8(2)$-component lie in the two-element @{term:def:group-orbit/orbit}.
:::

## The orbit-fibre theorem, group by group {#sec-o2-orbit-fibres}

::: {.lemma #lem:o2-determinant-correction title="The determinant correction for unoriented primitive isotropic sublattices"}
Let $\Gamma$ be any subgroup with $\widetilde O^+\iscontainedin\Gamma\iscontainedin O$, put $SO\definedas\ker\det$ and $SO^+\definedas SO\intersect O^+$, and put $\Gamma_0\definedas\Gamma\intersect SO$. The element $-\id_B$ is central, lies in $\widetilde O^+$, and has determinant $-1$, so
$$\Gamma=\Gamma_0\times\generators{-\id_B}.$$
If $x$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line or plane, then $-\id_B(x)=x$ as a sublattice, and consequently
$$\Gamma_0\cdot x=\Gamma\cdot x,\qquad
\Stab_\Gamma(x)=\Stab_{\Gamma_0}(x)\times\generators{-\id_B},\qquad
\rho\qty{\Stab_{\Gamma_0}(x)}=\rho\qty{\Stab_\Gamma(x)}.$$
In particular, $SO$ has the same line and plane @{term:def:group-orbit/orbits} and @{term:def:group-orbit/stabilizer} discriminant @{term:def:codomain-of-a-map/images} as $O$, and $SO^+$ has those of $O^+$; similarly $\widetilde O\intersect SO$ has those of $\widetilde O$, and $\widetilde O^+\intersect SO$ has those of $\widetilde O^+$. This argument does not apply to @{term:def:group-orbit/orbits} of signed @{term:def:saturation/primitive-vectors}, because $-\id_B$ does not fix a nonzero vector.
:::

::: {.proof proves="lem:o2-determinant-correction"}
The class $A=B/2B$ has @{term:def:exponent-of-abelian-group/exponent} $2$, so $\rho(-\id_B)=1$. The @{term:def:maximal-positive-definite-subspace/positive-index} of $B$ is $2$, hence @lem:minus-identity-spinor-norm gives $\spinornorm_\bR(-\id_B)=+1$, while $\det(-\id_B)=(-1)^{11}=-1$. Thus $-\id_B\in\widetilde O^+\subseteq\Gamma$. Every $g\in\Gamma$ has a unique expression as $g_0$ or $g_0(-\id_B)$ with $g_0\in\Gamma_0$, according as $\det g=+1$ or $-1$, proving the direct product. Since $-\id_B$ @{term:def:group-orbit/preserves} every linear sublattice, it @{term:def:group-orbit/preserves} every line and plane; the first two displayed equations follow. The third follows from the second and $\rho(-\id_B)=1$. Apply the three equations with $\Gamma=O,O^+,\widetilde O,\widetilde O^+$ to obtain the four special cases.
:::

::: {.theorem #thm:o2-positive-parabolic-families title="Complete integral plane, line and flag stabilizers in the positive arithmetic groups"}

Put $O=\Orth(T_\Co)$, $K=\ker\rho$, $R=R_\Gamma$ of @def:o2-groups, and $G^+=G\cap\Orth^+(T_\Co)$ for $G\in\{O,K,R\}$. For every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line, plane or incident flag $x$ of $T_\Co$:

1. $\Stab_G(x)$ has a spinor-negative element $t_x$ in $K$. The @{term:def:group/groups} $G,G^+$ have identical @{term:def:group-orbit/orbits} on each of these three object types; their endpoint incidence relations, flag multiplicities and @{term:def:group-orbit/stabilizer} discriminant @{term:def:codomain-of-a-map/images} agree.
2. [Complete]{.other-sense} finite integral generating families for $\Stab_{G^+}(x)$ are obtained from [complete]{.other-sense} families $F$ of $\Stab_G(x)$ as follows: adjoin $t_x$ and its inverse and symmetrize $F$, then for $r\in\{1,t_x\}$ and $f\in F$ take
$$
r f\,\overline{rf}^{\,-1},\qquad
\overline{g}=\begin{cases}1&\text{if }\spinornorm_\bR(g)=1,\\t_x&\text{otherwise.}\end{cases}
$$
In the line and plane cases the [complete]{.other-sense} input families are those of @thm:o2-line-family, @thm:o2-plane-family, @thm:o2-plane-family-kernel, @thm:o2-stable-line and @thm:o2-congruence-family, transported integrally to $x$. In the flag case the full $O$ family is the family of @thm:o2-plane-family with its $GL_2(\ZZ)$ factor replaced by the upper triangular Levi family (two diagonal signs and the upper unit shear), in a @{term:def:based-module} adapted to the line. For $K$ and $R$ use the actual finite discriminant-image Schreier construction on that full family. The marked $U(2)$ block for $R$ is held fixed throughout.
3. In the compatible geometric marking of @thm:gamma-co-is-the-stack-monodromy, the universal @{term:def:transport-and-monodromy/monodromy-groups} of the unpolarized and classical degree-two cover stacks (@def:gamma-co-groups(1), @def:gamma-co-groups(5)) are $\Gamma_\Co=O^+$ and $\Gamma_{\Co,2}=R^+$. The @{term:def:hsd-arithmetic-subgroup/arithmetic} line, plane and flag counts in their @{term:def:hsd-period-domain/period} quotients are respectively $(1,1,1)$ and $(4,7,13)$; the @{term:conv:stable-subgroup/stable} @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient's counts are $(527,189720,569160)$. These are counts of the specified @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients, not a statement identifying the entire quotient with the smooth geometric @{term:def:period-map/period} @{term:def:codomain-of-a-map/image}. The effective labelled plane family's @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient has the same unoriented sublattice @{term:def:group-orbit/orbit} sets as the @{term:conv:stable-subgroup/stable} positive quotient, whether its integral monodromy contains $-\id$ or not.

:::

::: {.proof proves="thm:o2-positive-parabolic-families"}

For lines in $B=U_1\perp U_2\perp\langle-1\rangle^7$ choose the standard line $\ZZ e_1$; $-\id_{U_2}\oplus\id_{U_1\perp\langle-1\rangle^7}$ fixes it, acts trivially on $B/2B$ and is spinor-negative because it reverses the one positive direction of $U_2$. It also @{term:def:group-orbit/preserves} the standard plane $P_0=\ZZ e_1+\ZZ e_2$ and the flag $\ZZ e_1\subset P_0$. Full integral transitivity on lines and planes is proved in @lem:I29-plus-line-transitivity and @thm:plane-transitivity-tco. For flags, after transporting the plane to $P_0$, an integral unimodular change of its @{term:def:based-module} moves the @{term:def:saturation/primitive} generator of the line to $e_1$; the Levi extension $A\oplus A^{-t}\oplus\id$ is integral in the unscaled @{term:def:lattice-split/split-2} @{term:def:lattice/lattice}. Thus every flag is transported from the standard flag. Conjugation of the indicated sign witness by the actual integral transporter remains in the normal subgroup $K$, has the same real spinor character, and stabilizes the transported object. In particular it belongs to $R$ as well as $K$ and $O$.

If $gx=y$ for $g\in G$, either $g$ is positive or $gt_x$ is positive with the same @{term:def:codomain-of-a-map/image} of $x$. This proves @{term:def:group-orbit/orbit} agreement and @{term:def:group-orbit/preserves} both forgetful maps from flags to their line and plane @{term:def:group-orbit/orbits}; hence incidence and flag multiplicities agree. Likewise for any $g\in\Stab_G(x)$, the replacement $gt_x$ @{term:def:group-orbit/preserves} its discriminant @{term:def:codomain-of-a-map/image}, proving
$$\rho(\Stab_{G^+}(x))=\rho(\Stab_G(x)).$$
The sign witness proves @{term:def:index} exactly two in the actual @{term:def:group-orbit/stabilizer}. The family in (2) is precisely @lem:o2-even-part. For the claimed full flag family, the line @{term:def:group-orbit/stabilizer} of $\ZZ e_1$ inside $GL_2(\ZZ)$ is the upper triangular @{term:def:group/group} with unit diagonal entries up to sign, generated by the two signs and the upper shear. The other Levi and unipotent factors of the full plane @{term:def:group-orbit/stabilizer} preserve the plane pointwise and therefore preserve every flag in it. For $K$ and $R$, @lem:o2-explicit-transversal applied to the actual finite @{term:def:codomain-of-a-map/image} of the transported full flag generators and its action on the prescribed finite cosets gives [complete]{.other-sense} integral families. This is also a specialization of @thm:integral-maximal-isotropic-stabilizer-family (using its @{term:def:even-lattice/even} scaled form if desired; the @{term:def:odd-lattice/odd} unscaled model has the even-norm translation parameters of @thm:o2-plane-family). The sign adjustment is then applied to the actual integral @{term:def:group/group}, not to an arbitrary lift of an element of its discriminant @{term:def:codomain-of-a-map/image}.

For (3) the @{term:def:group/group} identifications are exactly @thm:gamma-co-is-the-stack-monodromy, not an identification of monodromy with the full two-component restricted @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/stabilizer}. The line and plane counts follow from @thm:o2-lines and @thm:o2-planes.
The transitivity argument in (1) gives one flag @{term:def:group-orbit/orbit} for $O$.
For $K$, @thm:cusp-lifting(3) gives three choices of $0\ne c\in J$ over each decorated plane $(J,s)$, hence $3\cdot189\,720=569\,160$ flag @{term:def:group-orbit/orbits}.
For $R$ the thirteen flag @{term:def:group-orbit/orbits} are counted in @cor:coble-heegner-integral-plane-descent.
By (1) all three counts pass to the positive subgroups. For the effective labelled @{term:def:base-scheme/base}, @thm:gamma-co-is-stable establishes the full @{term:def:projective-action/projective} @{term:def:codomain-of-a-map/image}: if its actual integral @{term:def:codomain-of-a-map/image} is $H\leq K^+$, then $H\{\pm I\}=K^+$. The central $-I$ fixes every unoriented linear sublattice, hence every flag, so $H$ and $K^+$ have exactly the same @{term:def:group-orbit/orbits} and induced endpoint relations. No choice of the central sign is needed for this conclusion. The smooth @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} and its classical restriction are those of @lem:d2-degree-two-base, and the latter also supplies a counterexample to the full Heegner-divisor @{term:def:codomain-of-a-map/image} assertion. None of the @{term:def:hsd-arithmetic-subgroup/arithmetic} boundary counts proves a KSBA identification.

:::

::: {.theorem #thm:o2-orbit-fibres title="The orbit fibres, the double-coset formula, and the stabilizer images at every representative"}
Keep the notation of @sec-o2-groups: $B=\latI_{2,9}$, $T_\Co=B(2)$, $q=q_{T_\Co}$, $\rho=\rho_{T_\Co}\colon O\definedas\Orth(T_\Co)\too Q\definedas\Orth(q)$, $\widetilde O\definedas\ker\rho$, $\widetilde O^+\definedas\widetilde O\intersect\Orth^+(T_\Co)$, and $R_\Gamma\definedas\rho^{-1}(P)$ (@def:o2-groups, @prop:coble-cong-point-stabilizer(1)). Here the fixed degree-two marking is $W\definedas A_{U(2)}$, and $P\definedas\Stab_Q(W)=\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ is its finite @{term:def:group-orbit/stabilizer}. Let $\mathcal X$ be the set of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines $\mathcal L$ or of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes $\mathcal P$ of $T_\Co$, let $\mathcal Y$ be the corresponding set of finite data — the $527$ nonzero @{term:def:descent-class/isotropic-classes} $\mathcal C$ (@lem:isotropic-classes-lift(2)) or the $189\,720=8\cdot23\,715$ decorated planes $\mathcal D$ (@lem:plane-stars(1), @prop:coble-planecusp-finite(3)) — and let $\Gamma$ be a subgroup with $\widetilde O^+\iscontainedin\Gamma\iscontainedin O$, $H\definedas\rho(\Gamma)$. For $x\in\mathcal X$ write $H_x\definedas\Stab_O(x)$, the full integral @{term:def:group-orbit/stabilizer} of $x$ in $O$, and $S_x\definedas\rho(H_x)=\Stab_Q(D(x))$, its finite @{term:def:codomain-of-a-map/image}.

1. (@{term:def:injective-map/initial-fibres}, for every @{term:def:group/group} between $\widetilde O^+$ and $O$.) The datum map $D\colon\mathcal X\too\mathcal Y$ — $\ell\mapsto[\ell/2]$ for lines (@lem:o2-line-classmap(1)) and $P\mapsto(J(P),s(P))$ for planes (@thm:coble-integral-plane-lifting(1)) — is $\rho$-equivariant, attains every element of $\mathcal Y$, and its @{term:def:injective-map/fibres} are single $\widetilde O^+$-orbits (@lem:o2-line-classmap(3), @thm:coble-integral-plane-lifting(2)). Hence $D$ induces a bijection
$$\Gamma\backslash\mathcal X\ \isoto\ H\backslash\mathcal Y,\qquad
\text{so}\qquad \abs{\Gamma\backslash\mathcal X}=\abs{\rho(\Gamma)\backslash\mathcal Y},$$
and for each $D_0\in\mathcal Y$ the discriminant @{term:def:codomain-of-a-map/image} of the integral @{term:def:group-orbit/stabilizer} of every object over $D_0$ is the whole finite @{term:def:group-orbit/stabilizer} of $D_0$ inside $H$:
$$\rho\qty{\Stab_\Gamma(x)}=H\intersect\Stab_Q(D_0)\qquad\text{for every }x\in\mathcal X\ \text{with}\ D(x)=D_0.$$
2. (The double-coset formula, where its published hypothesis holds.) Suppose in addition that $\widetilde O\iscontainedin\Gamma$; among the four @{term:def:group/groups} of @rmk:o2-group-list this holds for $O$, $\widetilde O$ and $R_\Gamma$. Then $O$ is transitive on $\mathcal X$ (@lem:I29-plus-line-transitivity for lines, @thm:plane-transitivity-tco for planes), so $\mathcal X=O/H_x$ and $\Gamma\backslash\mathcal X=\Gamma\backslash O/H_x$. The reduction of [@SH23, Lemma 3.6] with $G=O$, $U=\widetilde O$, $K=\Gamma$ and $H=H_x$ gives
$$\abs{\Gamma\backslash\mathcal X}=\#\qty{\Gamma\backslash O/H_x}=\#\qty{\rho(\Gamma)\backslash Q/\rho(H_x)}.$$
The inclusion hypothesis is $\widetilde O\subseteq\Gamma$.
3. (The four character restrictions, with separate spinor and determinant proofs.) Put $SO\definedas\ker\det$, $O^+\definedas\ker\spinornorm_\bR$ and $SO^+\definedas SO\intersect O^+$. Two different witnesses are required:
$$\eta\definedas-\id_B\in\widetilde O^+,\qquad \det\eta=-1,\quad \spinornorm_\bR(\eta)=+1,$$
and, in a splitting $B=P_\ell\perp K$ with $P_\ell\cong\latI_{1,1}$ and $K\cong\latI_{1,8}$,
$$h_\ell\definedas\id_{P_\ell}\perp(-\id_K)\in\widetilde O,\qquad \det h_\ell=-1,\quad \spinornorm_\bR(h_\ell)=-1.$$
   a. For $\widetilde O^+$ the theorem used in place of [@SH23, Lemma 3.6] is clause (1), proved by the real integral @{term:def:injective-map/fibre} argument: a transporter between two objects with the same datum is corrected by a spinor-negative element of the integral @{term:def:group-orbit/stabilizer}, $h_\ell$ for a line and $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ (or its conjugate) for a plane. The @{term:def:group/group} $O^+$ contains $\widetilde O^+$, so clause (1) applies directly to it as well. The witness $h_\ell$ proves $\widetilde O\not\subseteq O^+$; it, not $\eta$, is the spinor separating element.
   b. Neither $SO$ nor $SO^+$ contains $\widetilde O^+$: $\eta$ belongs to $\widetilde O^+$ but has determinant $-1$. Clause (1) therefore cannot be applied to these two @{term:def:group/groups}. The theorem used instead is @lem:o2-determinant-correction, with $\Gamma=O$ for $SO$ and $\Gamma=O^+$ for $SO^+$: intersecting with $SO$ changes neither the line or plane @{term:def:group-orbit/orbits} nor the @{term:def:group-orbit/stabilizer} discriminant @{term:def:codomain-of-a-map/images}.
4. (@{term:def:group-orbit/initial-stabilizer} @{term:def:codomain-of-a-map/images} and integral families.) For the four @{term:def:group/groups} of @rmk:o2-group-list, clause (1) and the integral family theorems give the following orbit-specific orders.

| $\Gamma$ | $\rho(\Gamma)$, order | lines: @{term:def:codomain-of-a-map/image} and order | planes: @{term:def:codomain-of-a-map/image} and order | [complete]{.other-sense} integral family |
| --- | ---: | --- | --- | --- |
| $O$ | $Q$, of order $46\,998\,591\,897\,600$ | $S_\ell=\Stab_Q([\ell/2])$, of order $89\,181\,388\,800$ | $S_P=S_{(J(P),s(P))}$, of order $247\,726\,080$ | line: @thm:o2-line-family(3), transported to $\ell$; plane: @thm:o2-plane-family, transported to $P$ |
| $\widetilde O$ | $1$ | $1$, of order $1$ | $1$, of order $1$ | line: @thm:o2-stable-line(5); plane: @thm:o2-plane-family-kernel(1) |
| $\widetilde O^+$ | $1$ | $1$, of order $1$ | $1$, of order $1$ | line: @thm:o2-stable-line(5); plane: @thm:o2-plane-family-kernel(2) |
| $R_\Gamma$ | $P$, of order $696\,729\,600$ | $P\intersect S_\ell$: four orders, below | $P\intersect S_P$: seven orders, below | @thm:o2-congruence-family(3), with the integral transporter and the same fixed $W$ at each representative |

For the @{term:def:group-orbit/orbit} tables, take the standard integral object $x_0$ and write $S=\rho(\Stab_O(x_0))$. Put $\Omega=Q\cdot W$. For each $S$-orbit in $\Omega$ choose its least representative $V$ in the binary coordinate ordering of the computation below, and an actual integral word $g_V$ with $\rho(g_V)^{-1}W=V$. Take $x_V=g_Vx_0$, and put $F_{x_V}=g_VF_{x_0}g_V^{-1}$ with inverses adjoined. By the marked-space double-coset bijection proved below these $x_V$ give one representative of every $R_\Gamma$-orbit. The [complete]{.other-sense} integral families and their @{term:def:codomain-of-a-map/images} are
$$\Stab_O(x_V)=\generators{F_{x_V}},\qquad
\Stab_{R_\Gamma}(x_V)=\generators{\operatorname{Sch}_W(F_{x_V})},\qquad
\rho(\Stab_{R_\Gamma}(x_V))=\rho(g_V)\Stab_S(V)\rho(g_V)^{-1}.$$
The tables give the [exact]{.other-sense} computed @{term:def:codomain-of-a-map/image} order and the number of Schreier states, indexed by the corresponding $P$-orbit size $n$ in the datum set. The equalities with $|P|/n$ are independent @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} checks, not the method of computing the @{term:def:codomain-of-a-map/image}. For lines take $x_0=\bZ e_1$ and the 20-element full line family of @thm:o2-line-family(3), including $-\id_B$; for planes take $x_0=P_0$ and the 30-element family of @thm:o2-plane-family. The integral transporter matrices, words, and object @{term:def:based-module/bases} are in `computations/reports/coble_834_835_orbit_fibre_representatives.json`; the finite generating matrices at each representative are in `coble_834_835_orbit_fibres_gap_run.txt` (rows give the @{term:def:codomain-of-a-map/images} of the coordinate @{term:def:based-module} vectors).

| line $P$-orbit size $n$ | $\abs{P\intersect\Stab_Q(d_n)}=\abs P/n$ | $\abs{\mathcal W_{x_n}}=\abs{S_{x_n}}\,n/\abs P=128n$ | [complete]{.other-sense} integral $R_\Gamma$-stabilizer family |
| ---: | ---: | ---: | --- |
| $2$ | $348\,364\,800=2^{13}3^55^27$ | $256$ | $\operatorname{Sch}_W(g_2F_{x_0}g_2^{-1})$ |
| $120$ | $5\,806\,080=2^{11}3^45\cdot7$ | $15\,360$ | $\operatorname{Sch}_W(g_{120}F_{x_0}g_{120}^{-1})$ |
| $135$ | $5\,160\,960=2^{14}3^25\cdot7$ | $17\,280$ | $\operatorname{Sch}_W(g_{135}F_{x_0}g_{135}^{-1})$ |
| $270$ | $2\,580\,480=2^{13}3^25\cdot7$ | $34\,560$ | $\operatorname{Sch}_W(g_{270}F_{x_0}g_{270}^{-1})$ |

| decorated-plane $P$-orbit size $n$ | $\abs{P\intersect\Stab_Q(d_n)}=\abs P/n$ | $\abs{\mathcal W_{x_n}}=\abs{S_{x_n}}\,n/\abs P=67\,456n/189\,720$ | [complete]{.other-sense} integral $R_\Gamma$-stabilizer family |
| ---: | ---: | ---: | --- |
| $2160$ | $322\,560=2^{10}3^25\cdot7$ | $768$ | $\operatorname{Sch}_W(g_{2160}F_{x_0}g_{2160}^{-1})$ |
| $3150$ | $221\,184=2^{13}3^3$ | $1120$ | $\operatorname{Sch}_W(g_{3150}F_{x_0}g_{3150}^{-1})$ |
| $7560$ | $92\,160=2^{11}3^25$ | $2688$ | $\operatorname{Sch}_W(g_{7560}F_{x_0}g_{7560}^{-1})$ |
| $9450$ | $73\,728=2^{13}3^2$ | $3360$ | $\operatorname{Sch}_W(g_{9450}F_{x_0}g_{9450}^{-1})$ |
| $22\,680$ | $30\,720=2^{11}3\cdot5$ | $8064$ | $\operatorname{Sch}_W(g_{22680}F_{x_0}g_{22680}^{-1})$ |
| $69\,120$ | $10\,080=2^53^25\cdot7$ | $24\,576$ | $\operatorname{Sch}_W(g_{69120}F_{x_0}g_{69120}^{-1})$ |
| $75\,600$ | $9216=2^{10}3^2$ | $26\,880$ | $\operatorname{Sch}_W(g_{75600}F_{x_0}g_{75600}^{-1})$ |

The four $P$-orbit sizes on lines are @prop:coble-cong-point-stabilizer(2), and the seven on decorated planes are @cor:coble-heegner-integral-plane-descent. The $O$ line and plane orders are @lem:cusp-vector-stabilizer-image(1) and @thm:coble-plane-stabilizer-image(3), respectively. Every $R_\Gamma$ order above is derived by @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} from the displayed verified value of $n$.
5. (The eight counts, each derived from its two @{term:def:codomain-of-a-map/images}.) The number of $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes is

| $\Gamma$ | lines $\abs{\Gamma\backslash\mathcal L}$ | planes $\abs{\Gamma\backslash\mathcal P}$ | [derivation]{.other-sense} |
| --- | ---: | ---: | --- |
| $O$ | $1$ | $1$ | transitivity of clause (2) with $H=Q$ |
| $\widetilde O$ | $527=17\cdot31$ | $189\,720=2^33^25\cdot17\cdot31$ | $\abs{Q}/\abs{\rho(H_x)}$ |
| $\widetilde O^+$ | $527$ | $189\,720$ | the real integral @{term:def:injective-map/fibre} argument of (3a) |
| $R_\Gamma$ | $4$ | $7$ | four $P$-orbits on $\mathcal C$ and seven on $\mathcal D$ |

For the @{term:conv:stable-subgroup/stable} rows, $527=\abs Q/\abs{\Stab_Q([\ell/2])}$ and $189\,720=\abs Q/\abs{S_{(J,s)}}=8\cdot23\,715$, with $23\,715=45\cdot527$. For $R_\Gamma$, the four line-orbit sizes satisfy $2+120+135+270=527$, and the seven decorated-plane @{term:def:group-orbit/orbit} sizes satisfy $2160+3150+7560+9450+22680+69120+75600=189\,720$. These are @{term:def:group-orbit/orbit} decompositions of the finite data, and clause (1) identifies their elements with the integral @{term:def:group-orbit/orbit} @{term:def:injective-map/fibres}. Each count is initially for the displayed @{term:def:arithmetic-group}; clause (6) gives the transfer to the positive @{term:def:group/groups}.
6. The [exact]{.other-sense} @{term:def:group-orbit/orbit} and @{term:def:group-orbit/stabilizer} [comparison]{.other-sense} for the actual positive @{term:def:group/groups} $O^+$ and $R_\Gamma\cap O^+$ and the effective labelled presentation is @thm:o2-positive-parabolic-families.
:::

::: {.proof proves="thm:o2-orbit-fibres"}

(1) The @{term:def:injective-map/fibres} and the @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/images}. Both datum maps are $\rho$-equivariant and onto by the statements cited in the clause: for lines @lem:o2-line-classmap(1), (2); for planes @thm:coble-integral-plane-lifting(1), whose attainment step uses @prop:coble-planecusp-finite(2) for the subgroup $J$ and the transitivity of $\Stab_Q(J)$ on the eight @{term:def:plane-star/stars} (@lem:plane-stars(1)) together with the surjectivity of $\rho$ onto $Q$ (@thm:two-elementary-surjectivity, [@Nik80, Theorem 3.6.3], its hypotheses verified in @prop:coble-discriminant-group). An equivariant map carries $\Gamma$-orbits into $H$-orbits, so $D$ induces a surjection of @{term:def:group-orbit/orbit} sets. It is @{term:def:injective-map/injective} because each @{term:def:injective-map/fibre} is a single $\widetilde O^+$-orbit and $\widetilde O^+\subseteq\Gamma$. For the @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image}, inclusion $\subseteq$ is equivariance. Conversely, if $h=\rho(\gamma)\in H\intersect\Stab_Q(D_0)$, then $D(\gamma x)=D_0$, so some $k\in\widetilde O^+$ has $k\gamma x=x$; then $k\gamma\in\Stab_\Gamma(x)$ and $\rho(k\gamma)=h$. This is @lem:o2-line-stabilizer-image(1) for lines and @lem:coble-plane-stabilizer-descends for planes. The equality $S_x=\Stab_Q(D(x))$ is the special case $\Gamma=O$.

*(2) The [source]{.other-sense}'s lemma and its hypothesis.* [@SH23, Lemma 3.6] assumes $U\subset K$. In its proof, this inclusion makes each $Kg_iH$ a union of left $U$-cosets, so its @{term:def:codomain-of-a-map/image} is the single finite double coset $(K/U)\overline{g_i}\,\overline H$ and distinct integral double cosets remain disjoint. Reducing a double-coset decomposition therefore gives a double-coset decomposition with the same [index]{.other-sense} set, not only a many-to-one map on elements. With $G=O$, $U=\widetilde O$, $K=\Gamma$ and $H=H_x$, one has $K/U=\rho(\Gamma)$ and $\overline H=\rho(H_x)$, proving the equality. The full integral $H_x$, rather than an arbitrary finite-image generating set, is what appears on both sides.

(3) Spinor @{term:def:injective-map/fibres} and determinant correction. The characters of $\eta$ follow from @{term:def:rank-of-free-module/rank} $11$, the exponent-two @{term:def:metric-dual/discriminant-group}, and @lem:minus-identity-spinor-norm at @{term:def:maximal-positive-definite-subspace/positive-index} $2$. Those of $h_\ell$ follow from @{term:def:rank-of-free-module/rank} $9$, @{term:def:maximal-positive-definite-subspace/positive-index} $1$ of $K$, @lem:minus-identity-spinor-norm and @lem:split-isometry-spinor-norm. For lines, @lem:o2-line-classmap(3)'s proof multiplies a level-two transporter by the element of $\{\id,h_\ell\}$ having the same spinor @{term:def:spinor-norm/norm}; for planes it uses $\tau$ in exactly the same way. This establishes the real integral @{term:def:injective-map/fibre} statement without reducing double cosets. Since $\eta\in\widetilde O^+\setminus SO$, the determinant restrictions do not satisfy clause (1)'s hypothesis. Instead @lem:o2-determinant-correction supplies the direct-product decomposition and proves the stated transfer independently. The lemma applies to unoriented sublattices precisely because $\eta$ fixes every line and plane.

(4) Integral generation, marked-space double cosets, and the actual finite @{term:def:codomain-of-a-map/images}. The full integral @{term:def:group-orbit/stabilizers} of the standard line and plane are generated by the families of @thm:o2-line-family(3) and @thm:o2-plane-family. The former uses [@HR14, Theorem 2.1] for the forward Lorentz @{term:def:group/group} of the @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(8,1)$, after the integral sign-reversing identification of @lem:o2-ert-hr-transport; the central $-\id_K$ accounts for the other time component. The unipotent parameters use the even-norm sublattice of the unscaled form, so [@GHS08, §3.1, equation (4)] gives integral matrices, with additivity from equation (5). The plane family follows from the integral @{term:def:hsd-parabolic-subgroup/parabolic} decomposition: the swap and shear generate $GL_2(\bZ)$, signed permutations generate $\Orth(\generators{-1}^{7})$, and the fourteen even-norm transvections and central shear generate its unipotent [radical]{.other-sense}. The @{term:conv:stable-subgroup/stable-subgroups} have trivial discriminant @{term:def:codomain-of-a-map/images} by definition; their [complete]{.other-sense} integral families are @thm:o2-stable-line and @thm:o2-plane-family-kernel. In the @{term:conv:stable-subgroup/stable} line case [@HR14, Theorem 2.2] gives the index-two norm-one @{term:def:reflection-in-a-vector/reflection} subgroup at $n=8$, and the corresponding @{term:def:split-short-exact-sequence/split} sequence and longest-element coset are the unnumbered $n=8$ special case in [@ERT10, §2, $n=8$ discussion immediately following Theorem 2.1, pp. 6--7]; the integral transport is verified in @lem:o2-ert-hr-transport.

For the restricted @{term:def:group/group}, the map
$$P\backslash Q/S\longrightarrow S\backslash\Omega,
\qquad PgS\longmapsto S\cdot(g^{-1}W)$$
is a bijection. Replacing $g$ by $pgs$ replaces $g^{-1}W$ by $s^{-1}g^{-1}W$; conversely if $g'^{-1}W=s^{-1}g^{-1}W$ then $g's^{-1}g^{-1}$ fixes $W$, hence belongs to $P$. Attainment follows from the definition $\Omega=QW$. By clause (2) this bijection is an integral @{term:def:group-orbit/orbit} classification, not merely a finite @{term:def:group-orbit/orbit} count. Choose $V$ in each $S$-orbit and its integral transporter $g_V$. The integral @{term:def:group-orbit/stabilizer} of $x_V$ is the conjugate of the standard integral @{term:def:group-orbit/stabilizer}. For any subgroup $H_0$ of $O$ and $P'\le Q$ one has $\rho(H_0\cap\rho^{-1}(P'))=\rho(H_0)\cap P'$: an element of the right side has a lift in $H_0$ whose reduction belongs to $P'$. Applying this identity to the conjugated @{term:def:group-orbit/stabilizer} proves the @{term:def:codomain-of-a-map/image} formula in (4). It requires no claim that arbitrary finite matrices admit lifts fixing the integral object. @lem:o2-explicit-transversal, applied to the [complete]{.other-sense} conjugated integral family and the fixed $W$, proves that the Schreier words generate the full restricted integral @{term:def:group-orbit/stabilizer}; any generator of the finite @{term:def:codomain-of-a-map/image} likewise has an integral lift in that family’s generated @{term:def:group/group}.

In the @{term:def:based-module} $(e_1,f_1,e_2,f_2,d_1,\dots,d_7)$ of $B$, use $q([x/2])=(x,x)_B/2\bmod2\bZ$. The set $\Omega$ consists of the unordered triples $\{a,b,a+b\}$ for nonzero singular $a,b$ with $(a,b)_B\equiv1\pmod2$. Every @{term:def:hyperbolic-model/hyperbolic} two-space has precisely its two nonzero singular vectors and their [nonsingular]{.other-sense} sum, so this enumeration neither omits nor repeats any such space. Each lies in the ten-dimensional even-norm @{term:def:characteristic-of-field/characteristic} complement; the finite form and order of $Q$ are those of @lem:coble-full-finite-image-root-lifts. Breadth-first search from $W$ under the reductions of the 21 integral ambient generators of @thm:coble-ambient-21-generators reaches exactly all 67,456 triples. Recording first-visit words in these integral isometries and their inverses gives words $h_V$ with $\rho(h_V)W=V$. Set $g_V=h_V^{-1}$; then $\rho(g_V)^{-1}W=V$, as required in (4).

The calculation in `computations/reports/coble_834_835_orbit_fibres.py` partitions the marked-space set under the reductions of the $20$ line-stabilizer and $30$ plane-stabilizer generators. Each component is [closed]{.other-sense} under these permutations, and disjoint removal proves exhaustiveness. The action of $Q$ on the $2\,047$ nonzero classes is @{term:def:permutation-representation/faithful}, since an element fixing those classes fixes a @{term:def:based-module}. Computation of $S$ and $\Stab_S(V)$ identifies each conjugate with $P\cap\rho(g_V)S\rho(g_V)^{-1}$. The standard @{term:def:codomain-of-a-map/image} orders are $89\,181\,388\,800$ and $247\,726\,080$, and the restricted orders are the eleven entries in (4). The component sizes in both rows sum to $67\,456$. For each component, @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} gives $|P|/|\rho(\Stab_{R_\Gamma}(x_V))|$, the first column of the table. The matrices and finite-group calculations are recorded in `coble_834_835_orbit_fibres_run.txt` and `coble_834_835_orbit_fibres_gap_run.txt`.

*(5) The counts.* For $\Gamma=O$ use integral transitivity. For $\widetilde O$ and $\widetilde O^+$ the finite @{term:def:codomain-of-a-map/image} is trivial, so clause (1) gives exactly the data. The two factorizations are the displayed divisions, with $\abs Q=2^{21}3^55^27\cdot17\cdot31$ (@lem:coble-full-finite-image-root-lifts), $\abs{\Stab_Q([\ell/2])}=\abs Q/527$, and $\abs{S_{(J,s)}}=2^{18}3^35\cdot7$. For $R_\Gamma$, $\rho(R_\Gamma)=P$, and the cited finite @{term:def:group-orbit/orbit} decompositions have four and seven elements. Clause (1) turns each finite @{term:def:group-orbit/orbit} into exactly one integral @{term:def:group-orbit/orbit}; the @{term:def:group-orbit/stabilizer} orders in (4) are not needed to infer the number of finite @{term:def:group-orbit/orbits} and are consistent with them by @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer}.

*(6)* follows from @thm:o2-positive-parabolic-families, which applies the actual sign-negative @{term:def:group-orbit/stabilizers} and the monodromy identification.
:::

::: {.lemma #lem:o2-marking-immaterial title="Which $U(2)$ block is marked, and what does not depend on it"}
Let $A\definedas A_{T_\Co}=B/2B$ with the discriminant form $q$, and let $k\definedas[h/2]$ be the @{term:def:two-elementary-isotropic-types/characteristic} class, so that $A=\generators{k}\perp A^0$ with $A^0=A_{U(2)}\perp A_{E_8(2)}$ and every isometry of $q$ fixes $k$ (@lem:coble-discriminant-blocks(3), @prop:gamma-co-images proof Step 1). Call a two-dimensional subspace $W\leq A^0$ a block when it is spanned by classes $x,y$ with $q(x)=q(y)=0$ and $b(x,y)=\tfrac12$ — that is $W\iso q_{U(2)}$ — and when $V_W\definedas W^{\perp}\intersect A^0$ is isometric to $q_{E_8(2)}$. Put $P_W\definedas\Stab_Q(W)$ and $R_W\definedas\rho^{-1}(P_W)$. Then

1. $P_W=\Stab_Q(W)\intersect\Stab_Q(V_W)$ is the @{term:def:group-orbit/stabilizer} of the decomposition $A^0=W\perp V_W$, and
$$P_W=\Orth(q|_W)\times\Orth(q|_{V_W}),\qquad
\abs{P_W}=2\cdot\abs{\Orth(q_{E_8(2)})}=2\cdot348\,364\,800=696\,729\,600=\abs{P},$$
where $\abs{\Orth(q|_W)}=2$ because among the three nonzero classes of $W$ exactly one has nonzero value, namely $x+y$, and every isometry of $W$ fixes it. So "the @{term:def:group-orbit/stabilizer} of the decomposition $[h/2]^{\perp}=A_{U(2)}\oplus A_{E_8(2)}$" of @prop:gamma-co-images(3) and "the @{term:def:group-orbit/stabilizer} of the block $A_{U(2)}$" are the same @{term:def:group/group}, and that @{term:def:group/group} is $P_{A_{U(2)}}$ of the statement: the decomposition contributes no datum beyond the block plus $k$, and $k$ is fixed by all of $Q$.
2. (The two blocks of the model are exchanged by an explicit integral isometry.) In $B=U_1\perp U_2\perp D$ put $W_1\definedas\generators{[e_1/2],[f_1/2]}=A_{2U_1}$ and $W_2\definedas\generators{[e_2/2],[f_2/2]}=A_{2U_2}$. Both are blocks, and the transposition $T$ of @thm:o2-plane-family(1) — $e_1\mapsto e_2$, $f_1\mapsto f_2$, $e_2\mapsto e_1$, $f_2\mapsto f_1$, $d_i\mapsto d_i$ — is a Gram-preserving integral automorphism of $B$, hence an element of $O=\Orth(T_\Co)$ because $T_\Co=B(2)$, with
$$\rho(T)W_1=W_2,\qquad \rho(T)k=k,\qquad\text{hence}\qquad T\,R_{W_1}\,T^{-1}=R_{W_2}.$$
$\rho(T)k=k$ holds because every isometry of $q$ fixes $k$ by (1).
3. (Conjugacy under a change of block.) Let $\sigma\in Q$ with $\sigma W=W'$ for two blocks, and choose $g\in O$ with $\rho(g)=\sigma$, which exists by @thm:two-elementary-surjectivity. Then $gR_Wg^{-1}=R_{W'}$, and $x\mapsto gx$ is a bijection carrying $R_W$-orbits onto $R_{W'}$-orbits and $\Stab_{R_W}(x)$ onto $\Stab_{R_{W'}}(gx)$. Consequently the two @{term:def:group-orbit/orbit} classifications and the two count tables are conjugate, and a model coordinate identification that picks another block cannot change the number of @{term:def:group-orbit/orbits}. This does not identify the @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image} at a fixed representative across different blocks, nor replace the fixed marked $W$ used in @thm:o2-orbit-fibres(4): those @{term:def:codomain-of-a-map/images} and Schreier families are computed @{term:def:group-orbit/orbit} by @{term:def:group-orbit/orbit} inside the one @{term:def:group/group} $R_\Gamma=R_W$.
4. (Dependence of the transversal on the block.) The left transversal of @lem:o2-explicit-transversal does depend on $W$, hence so does the family of @thm:o2-congruence-family: for $W_1$ and the class $[e_1/2]$ the @{term:def:group-orbit/orbit} $\mathcal W$ has $256$ elements, for $W_2$ it has $17\,280$. The @{term:def:group-orbit/orbit} count of $P$ on $\mathcal C$ is four for both blocks (@prop:coble-cong-point-stabilizer(2) for the one and (3) of this lemma for the other), while the class $[e_1/2]$ lies in a $P_{W_1}$-orbit of size $2$ and in a $P_{W_2}$-orbit of size $135$, the two indices being $\abs{\Stab_Q([e_1/2])}/\abs{P\cap\Stab_Q([e_1/2])}=89\,181\,388\,800/348\,364\,800=256$ for $W_1$ and $89\,181\,388\,800/(696\,729\,600/135)=17\,280$ for $W_2$. The family, unlike the @{term:def:group-orbit/orbit} count, is a statement about a subgroup of $O$ and not about its conjugacy class, and it is stated per marking: @thm:o2-congruence-family(3) transports a [complete]{.other-sense} integral family to each representative while keeping that marking fixed, and @rmk:o2-which-summand records the two marks of the model.
:::

::: {.proof proves="lem:o2-marking-immaterial"}

*(1)* Since $k$ is fixed by every isometry of $q$ (@lem:coble-discriminant-blocks(3)), an isometry stabilizing $W$ @{term:def:group-orbit/preserves} $W^{\perp}=\generators{k}\perp V_W$ and hence $V_W$; conversely an element of $\Orth(q|_W)\times\Orth(q|_{V_W})$, extended by $k\mapsto k$, stabilizes $W$. So $P_W=\Orth(q|_W)\times\Orth(q|_{V_W})$. On $W$ the form has $q(x)=q(y)=0$ and $q(x+y)=q(x)+q(y)+2b(x,y)=1$, so $x+y$ is the only class of $W\sm\generators{0}$ of value $1$ and every isometry of $W$ fixes it and permutes $\{x,y\}$: $\abs{\Orth(q|_W)}=2$. On $V_W$ the form is $q_{E_8(2)}$, of plus type, with $136$ classes of value $0$ and $120$ of value $1$ in the $\bZ/2$ normalisation of @lem:coble-discriminant-blocks(2), so $\Orth(q|_{V_W})\iso\operatorname{GO}^+_8(2)$ of order $348\,364\,800$ (@lem:weyl-E8-mod-two). The product is $2\cdot348\,364\,800=696\,729\,600$, which is the order @prop:coble-cong-point-stabilizer(1) gives $P$: the two computations agree, one from the splitting of the form and one from the identification $P=\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$.

*(2)* $T$ permutes the two @{term:def:hyperbolic-plane/hyperbolic} summands of $B$ and fixes $D$ pointwise, so it @{term:def:group-orbit/preserves} the Gram matrix of $B$ and is integral; $\Orth(B(2))=\Orth(B)$ as subgroups of $\GL_{11}(\bZ)$, so $T\in O$. For a @{term:def:saturation/primitive-vector} $v$ of $T_\Co$ one has $\rho(T)[v/2]=[Tv/2]$ (@lem:o2-line-classmap(1)), and $Te_1=e_2$, $Tf_1=f_2$, so $\rho(T)[e_1/2]=[e_2/2]$ and $\rho(T)[f_1/2]=[f_2/2]$, that is $\rho(T)W_1=W_2$. Conjugation by $T$ carries $\rho^{-1}(\Stab_Q(W_1))$ to $\rho^{-1}(\rho(T)\Stab_Q(W_1)\rho(T)^{-1})=\rho^{-1}(\Stab_Q(W_2))$. $T$ is one of the thirty generators of @thm:o2-plane-family. For admissibility of $W_2$: $T_\Co=2U_1\perp I_{1,8}(2)$ with $I_{1,8}(2)\iso\generators{2}\oplus E_8(2)$ (@thm:indefinite-unimodular-classification applied to $I_{1,8}\iso\generators{1}\oplus E_8(-1)$ and scaled by $2$), so taking $U(2)\definedas 2U_2$ inside $I_{1,8}(2)=2U_2\perp\generators{-2}^{7}$ exhibits $W_2$ as the $U(2)$ block of a second decomposition of the same @{term:def:lattice/lattice} — this is @rmk:o2-which-summand's sentence that either @{term:def:hyperbolic-plane/hyperbolic} summand can be the $U(2)$ block. Whether that second decomposition is the geometrically marked one is a question about the degree-two datum and not about $T_\Co$; (3) is the statement that no answer to it changes the @{term:def:group-orbit/orbit} theorems.

*(3)* $\rho(gR_Wg^{-1})=\rho(g)\Stab_Q(W)\rho(g)^{-1}=\Stab_Q(W')$, so $gR_Wg^{-1}=R_{W'}$. The map $x\mapsto gx$ is a bijection of $\mathcal X$ because $g\in O$ is [invertible]{.other-sense}, it carries $\Gamma$-orbits to $g\Gamma g^{-1}$-orbits and $\Stab_\Gamma(x)$ to $\Stab_{g\Gamma g^{-1}}(gx)$; applied to $\Gamma=R_W$ this gives conjugate classifications and identical numbers of @{term:def:group-orbit/orbits}. For the @{term:def:injective-map/fibres}, if $D(x)=D(y)$ and $y=kx$ with $k\in\widetilde O^+$, then $g(y)=(gkg^{-1})(gx)$ with $gkg^{-1}\in\widetilde O^+$, $\widetilde O^+$ being normal in $O$. This transport argument changes both the block and the representative; it does not assert that two different subgroups of $O$ have the same @{term:def:codomain-of-a-map/image} at one fixed $x$.

*(4)* The two standard transversal sizes are @thm:o2-congruence-family(1), (2). Indeed $\mathcal W$ of @lem:o2-explicit-transversal is the left transversal of $K=S\intersect\rho^{-1}(P)$ in $S=\Stab_O(x)$, so $\abs{\mathcal W}=\abs{\rho(S)}/\abs{\rho(S)\intersect P}$. At the standard line the $P$-orbit has size $2$, giving $\abs{P\cap\Stab_Q([e_1/2])}=\abs P/2$ and the @{term:def:index} $89\,181\,388\,800/348\,364\,800=256$; at the standard decorated plane the $P$-orbit has size $2160$, giving $\abs{P\cap S_{(J,s)}}=\abs P/2160=322\,560$ and the @{term:def:index} $247\,726\,080/322\,560=768$. These are specializations of @thm:o2-orbit-fibres(4), not formulas valid at every representative. For the other block the class $[e_1/2]$ lies in a $P_{W_2}$-orbit of size $135$, so $\abs{P_{W_2}\cap\Stab_Q([e_1/2])}=\abs P/135$ and the transversal of $\Stab_O(\bZ e_1)$ acquires $89\,181\,388\,800\cdot135/696\,729\,600=17\,280$ elements, as recorded there; the @{term:def:group-orbit/orbit} count of $P_{W_2}$ on $\mathcal C$ is still four, by (3).
:::

The full table of flag counts, including the endpoint relations, is given in @cor:coble-flag-counts-per-group.

## Orbit fibres, incidence and integral families {#sec-o2-consumers}

| Objects | @{term:def:group-orbit/initial-orbit} and @{term:def:group-orbit/stabilizer} results |
| --- | --- |
| Lines and decorated planes | @thm:o2-orbit-fibres gives the @{term:def:injective-map/fibre} bijections, double-coset formulas, @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/images} and orbit-specific orders. @thm:o2-congruence-family gives integral families with the marked block $W$ fixed. |
| Flags and endpoint pairs | @prop:coble-incidence-not-automatic distinguishes flag @{term:def:group-orbit/orbits} from endpoint pairs; eight flag @{term:def:group-orbit/orbits} can map to four @{term:def:signature-two-tits-building/edges}. |
| Positive @{term:def:arithmetic-group/arithmetic-groups} | @thm:o2-positive-parabolic-families gives [complete]{.other-sense} @{term:def:group-orbit/stabilizer} families and the [comparison]{.other-sense} with $\Gamma_\Co$ and $\Gamma_{\Co,2}$. |

: @{term:def:group-orbit/initial-orbit}, incidence and @{term:def:group-orbit/stabilizer} [comparisons]{.other-sense}. {#tbl-o2-consumers}

The double-coset reduction of [@SH23, Lemma 3.6] applies when $\widetilde O\subseteq\Gamma$. For $\widetilde O^+$ and $O^+$ the integral @{term:def:injective-map/fibre} argument is @thm:o2-orbit-fibres(3); the determinant correction for $SO$ and $SO^+$ is @lem:o2-determinant-correction. A change of marked block conjugates the classification, while the @{term:def:group-orbit/stabilizer} at a fixed representative depends on that block (@lem:o2-marking-immaterial).

## Hypotheses and geometric comparisons {#sec-o2-not-covered}

The universal positive @{term:def:group/groups} and their @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbit} counts are compared in @thm:o2-positive-parabolic-families. Their smooth @{term:def:period-map/period} @{term:def:codomain-of-a-map/images} are the loci of @lem:d2-degree-two-base; a KSBA identification requires a [comparison]{.other-sense} with the geometric compactification.
The @{term:def:lattice/lattice} $T_\Co$ has no summand $U\oplus U$, so the corresponding form of Eichler's criterion does not apply. The @{term:def:group-orbit/orbit} proof uses the @{term:def:hsd-parabolic-subgroup/parabolic} decompositions, surjectivity of $\rho$ ([@Nik80, Theorem 3.6.3]; @prop:coble-discriminant-group), and the spinor correction of @lem:o2-line-classmap(3).
[@DK13, (3.6)] is the @{term:def:lattice/lattice} and [@DK13, Proposition 3.2] the @{term:def:hsd-period-domain/period} quotient, hypotheses checked in @sec-o2-groups. [@Nik80, Theorem 3.6.3] is the surjectivity of $\rho$ for an @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite}, $2$-elementary @{term:def:lattice/lattice}, and $T_\Co$ is one, of @{term:def:signature} $(2,9)$ and with $\abs{A_{T_\Co}}=2^{11}$. [@GHS08, §3.1, equations (4) and (5)] supply only the transvection formula and additivity on the integral form, with the parity condition $k\in K_{\mathrm{ev}}$. [@SH23, Lemma 3.6] is used only for $\Gamma\supseteq\widetilde O$, where its inclusion hypothesis holds (@thm:o2-lines(2)). [@HR14, Theorem 2.1] applies in @{term:def:rank-of-free-module/rank} $9$ to the time-oriented integral @{term:def:group/group} of the @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattice}; [@HR14, Theorem 2.2] applies at $n=8$ and its proof identifies the index-two norm-one @{term:def:reflection-in-a-vector/reflection} subgroup and the nontrivial element of $\Gamma_0\cap\Gamma(2)$. The corresponding $n=8$ @{term:def:split-short-exact-sequence/split} sequence and explicit longest-element matrix are in the unnumbered special-case discussion of [@ERT10, §2, pp. 6--7], not in its Theorem 2.1. @lem:o2-ert-hr-transport verifies the integral @{term:def:based-module}, @{term:def:projective-variety/projective}/integral lift, sign and time-coordinate conventions, and the transported matrix before these inputs are used. No Kneser or GHS generation theorem requiring @{term:def:witt-index} at least $2$ is invoked: $K$ has @{term:def:witt-index} $1$, and $T_\Co$ does not contain $U\oplus U$.
For each @{term:def:saturation/primitive} line or plane $x$, @thm:o2-congruence-family gives an integral @{term:def:group/generating-family} of $\Stab_{R_\Gamma}(x)$ by transporting the standard family and retaining the fixed marked block $W$. The orbit-specific @{term:def:group-orbit/stabilizer} orders and Schreier-state counts are in @thm:o2-orbit-fibres(4); the values $256$ and $768$ concern the two standard representatives.

## Marked flags and incidence

::: {.theorem #thm:coble-integral-marked-flag-incidence title="Complete integral flag stabilizers and the marked incidence relation"}
Retain the unscaled model $B=U_1\perp U_2\perp\generators{-1}^7$, $T_\Co=B(2)$, the fixed marking $W$ and $R_\Gamma=\rho^{-1}(P)$ of @def:o2-groups, and the standard flag $\ell_0=\bZ e_1\subset P_0=\bZ e_1+\bZ e_2$. Write $S_\ell,S_p,S_f$ for its full integral line, plane and flag @{term:def:group-orbit/stabilizers}, and $H_i=\rho(S_i)$ for $i=\ell,p,f$.

1. The full flag @{term:def:group-orbit/stabilizer} is generated by the plane family of @thm:o2-plane-family with its @{term:def:definiteness/hyperbolic} swap removed and the two lifts of $\operatorname{diag}(-1,1)$ and $\operatorname{diag}(1,-1)$ on $P_0$ adjoined. This is a [complete]{.other-sense} 31-element integral family. The @{term:def:codomain-of-a-map/images} satisfy
$$H_f=\Stab_{H_p}([e_1/2])=H_\ell\cap H_p.$$
2. For $\Gamma=\ker\rho$ the incidence map identifies the flags $Q/H_f$ with their endpoint relation in $Q/H_\ell\times Q/H_p$. There are 569,160 distinct @{term:def:signature-two-tits-building/edges}. The same holds for the spinor-positive @{term:def:kernel-cokernel} and its determinant restrictions.
3. For $R_\Gamma$, enumerate the $H_\ell$- and $H_p$-orbits of the marked-space set $\Omega=QW$ in increasing order of component size, starting at @{term:def:index} zero. Their respective sizes are $(256,15360,17280,34560)$ and $(768,1120,2688,3360,8064,24576,26880)$. The integral endpoint relation is the following list of neighbours:

| line @{term:def:index} | incident plane indices |
| ---: | --- |
| 0 | 0 |
| 1 | 2, 4, 5 |
| 2 | 0, 1, 2, 3, 4, 6 |
| 3 | 0, 5, 6 |

There are exactly thirteen flag @{term:def:group-orbit/orbits}, each yielding one distinct listed @{term:def:signature-two-tits-building/edge}. These statements hold unchanged after intersecting $R_\Gamma$ with $O^+$, $SO$, or $SO^+$. For the four full @{term:def:group/groups} there is one @{term:def:signature-two-tits-building/edge}. By the independent monodromy identification @thm:gamma-co-is-the-stack-monodromy, these incidence relations give the @{term:def:hsd-arithmetic-subgroup/arithmetic} boundaries of the actual unpolarized and degree-two stack @{term:def:hsd-period-domain/period} quotients, respectively.
:::

::: {.proof proves="thm:coble-integral-marked-flag-incidence"}

(1) The full plane @{term:def:group-orbit/stabilizer} acts on the @{term:def:saturation/primitive} plane through $GL_2(\bZ)$ and has the [split]{.other-sense} @{term:def:hsd-parabolic-subgroup/parabolic} description of @thm:coble-plane-stabilizer-image(1). The @{term:def:group-orbit/stabilizer} of $\bZ e_1$ in this Levi factor consists exactly of triangular matrices $\qty{\begin{smallmatrix}\epsilon&n\\0&\delta\end{smallmatrix}}$ with $\epsilon,\delta\in\{\pm1\}$ and $n\in\bZ$. These are generated by the two diagonal signs and the upper unit shear, since after multiplication by the diagonal signs the remaining upper triangular matrix is a power of that shear. All other plane generators fix $P_0$ pointwise, so replacing the swap with the two signs gives the entire flag @{term:def:group-orbit/stabilizer}. Full integral plane transitivity (@thm:plane-transitivity-tco), followed by $GL_2(\bZ)$-transitivity on its @{term:def:saturation/primitive} lines (completion of a @{term:def:saturation/primitive} column by Bézout), proves full integral flag transitivity.

Clearly $H_f\subseteq\Stab_{H_p}([e_1/2])$. Conversely let $h\in H_p$ fix $[e_1/2]$, and take an integral lift in $S_p$. Its first column on $P_0$ is $(a,c)^t$ with $a$ [odd]{.other-sense}, $c$ [even]{.other-sense}, and $\gcd(a,c)=1$. [Complete]{.other-sense} this column to a matrix in $SL_2(\bZ)$: choose $b,d$ with $ad-bc=1$, whence $d$ is [odd]{.other-sense}, and change the second column by a multiple of $(a,c)^t$ to make $b$ [even]{.other-sense}. The resulting matrix is the identity modulo two and maps $e_1$ to that first column. Its plane Levi lift on $B$ is integral, fixes the plane, and is trivial modulo two. Composing the original lift on the left with the inverse of this lift gives a flag @{term:def:group-orbit/stabilizer} with the same reduction $h$. This proves the reverse inclusion. By @lem:cusp-vector-stabilizer-image(1) and the central sign of the full line @{term:def:group-orbit/stabilizer}, $H_\ell=\Stab_Q([e_1/2])$, so the second equality follows.

(2) The normal-kernel double-coset bijection of @thm:o2-orbit-fibres(2) gives the three homogeneous finite sets. The forgetful map sends $qH_f$ to $(qH_\ell,qH_p)$. If two flags have the same endpoints, the relative element belongs to $H_\ell\cap H_p=H_f$, so the flag cosets are equal. Every @{term:def:signature-two-tits-building/edge} has an integral flag by definition, and integral transitivity and the bijection account for all of them. The [complete]{.other-sense} integral family of (1), reduced and acted on all nonzero elements of $B/2B$ as in @thm:o2-orbit-fibres(4), gives $|H_f|=82\,575\,360$ by direct finite @{term:def:group/group} generation. Thus the @{term:def:index} is 569,160. Independently the [exact]{.other-sense} permutation calculation verifies the two @{term:def:group/group} equalities of (1).

For all the character restrictions, the witness $-\id_{U_1}\oplus\id_{U_2\perp D}$ is discriminant-trivial, spinor-negative and fixes the standard unoriented flag, with determinant $+1$; the central $-\id_B$ has trivial reduction, spinor sign $+1$, determinant $-1$, and fixes all unoriented @{term:def:subobject-relation/subobjects}. Conjugating the first witness by an integral flag transporter supplies both independent character signs in every flag @{term:def:group-orbit/stabilizer}. Right multiplication by the appropriate @{term:def:group-orbit/stabilizer} element corrects the character of a transporter without altering its @{term:def:codomain-of-a-map/image} flag. Since both witnesses lie in $\ker\rho$, the same argument applies to every @{term:def:group/group} containing the @{term:def:discriminant-rep/discriminant-kernel}, and to the line and plane endpoints. Hence all the stated restricted @{term:def:group-orbit/orbit} sets and their endpoint maps coincide with those for the corresponding @{term:def:group/group} without the character restrictions.

(3) The marked-space double-coset bijection of @thm:o2-orbit-fibres(4) applies to $H_f$ as well as to $H_\ell,H_p$. For each marked space $V=\rho(g)^{-1}W$, the $H_f$-orbit of $V$ projects to the unique $H_\ell$- and $H_p$-orbits containing $V$. This is the integral endpoint map, since the same integral transporter $g$ gives the flag $g\ell_0\subset gP_0$ and both endpoints. The $31$ integral flag-preserving generators in `computations/reports/coble_834_835_orbit_fibres.py` partition the $67\,456$ marked spaces into components of sizes
$$256,256,256,896,1120,1792,2688,3360,5376,8192,8960,16384,17920.$$
Their sum is $67\,456$, and the disjoint components exhaust the marked-space set. Their endpoint pairs are distinct and are the thirteen entries in the table. For each component, a transporter word in the ambient integral generators gives a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane and its incident @{term:def:saturation/primitive} line; the matrices and words are in `computations/reports/coble_834_835_flag_representatives.json`. The double-coset correspondence proves exhaustiveness of this integral flag list, and distinctness of the endpoint pairs proves injectivity. The character corrections in (2) give the same endpoint map for the stated intersections; full integral transitivity gives the one @{term:def:signature-two-tits-building/edge} for $O$ and its character restrictions.
:::

::: {.corollary #cor:coble-flag-counts-per-group title="Three flag counts: the stable group, the full orthogonal group, and the arithmetic group $R_{\gent}$"}
1. For $\Gamma = \widetilde\Orth^+(T_\Co)$ one has $H = H_0 = 1$, so the @{term:def:signature-two-tits-building/edges} and the flag @{term:def:group-orbit/orbits} both number $3\cdot 23\,715\cdot 8 = 569\,160$: this is the $24$ per $J$ of @prop:coble-arithmetic-flag-incidence read over the $23\,715$ subgroups of @prop:coble-planecusp-finite(3), and for the @{term:conv:stable-subgroup/stable} @{term:def:group/group} it is both the flag count and the @{term:def:signature-two-tits-building/edge} count.
2. For $\Gamma = \Orth(B)$ there is one plane @{term:def:group-orbit/orbit} (@thm:plane-transitivity-tco) and one line @{term:def:group-orbit/orbit} (@thm:unpolarized-cusps), so the endpoint relation is a single @{term:def:signature-two-tits-building/edge}; and $\rho\qty{\Stab_{\Orth(B)}(P)}= H_0$ acts on $J_0\sm\generators{0}$ through a @{term:def:group/group} containing $GL(J_0)\cong S_3$ (@thm:coble-plane-stabilizer-image(2)), so it is transitive there and there is one flag @{term:def:group-orbit/orbit} as well.
3. For $\Gamma=R_{\gent}$ there are four line @{term:def:group-orbit/orbits}, seven plane @{term:def:group-orbit/orbits}, thirteen flag @{term:def:group-orbit/orbits} and thirteen @{term:def:signature-two-tits-building/edges} by @thm:coble-integral-marked-flag-incidence. The actual degree-two @{term:def:transport-and-monodromy/monodromy-group} $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ has the same integral @{term:def:group-orbit/orbit} sets and endpoint relation by @thm:o2-positive-parabolic-families and @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.proof proves="cor:coble-flag-counts-per-group"}
(1) $\widetilde\Orth^+(T_\Co)\subseteq\ker\rho$ gives $H = 1$, hence $H_0 = 1$, so both sums are $\sum_{\mathcal P}3$ over the $189\,720$ plane @{term:def:group-orbit/orbits} of @thm:coble-plane-stabilizer-image(5)(c). (2) A @{term:def:group/group} acting on $J_0$ through a @{term:def:group/group} containing $GL(J_0)$ is transitive on $J_0\sm\generators{0}$, so the flag sum has the single term $1$; and $\Orth(q)$ is transitive on the $527$ nonzero @{term:def:descent-class/isotropic-classes} (@lem:coble-discriminant-blocks(2)), so $C(\mathcal P)$ is a single $H$-orbit and the @{term:def:signature-two-tits-building/edge} sum has the single term $1$. (3) The marked-space @{term:def:group-orbit/orbit} search under the [complete]{.other-sense} integral flag @{term:def:group-orbit/stabilizer} of @thm:coble-integral-marked-flag-incidence partitions all $67\,456$ marked spaces into thirteen @{term:def:group-orbit/orbits}; their endpoints are constant on each @{term:def:group-orbit/orbit} and distinct between the thirteen @{term:def:group-orbit/orbits}. The integral double-coset reduction and the common integral transporter give the actual flag and endpoint bijections. Thus ($\ast$) holds for $R_{\gent}$ independently of the public counts, and the sign correction proves the statement for its positive subgroup.
:::

::: {.theorem #thm:coble-integral-flag-lifting title="Integral flag lifting, and the class of the line adjoined to its plane"}

Let $B$, $T_\Co$, $q$, $\rho$, $K$, $\widetilde\Orth^+(T_\Co)$, $\mathcal D$ and $\Gamma$, $H$ be as in @thm:coble-integral-plane-lifting. Let $\mathcal F$ be the set of flags $L\subset P$ of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line (@def:isotropic-subspace) in a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane, and
$$\mathcal T\definedas\theset{(J,s,c) : (J,s)\in\mathcal D,\ c\in J\sm\generators{0}}$$
the set of decorated planes with one nonzero class of their subgroup adjoined. For a flag let $v_L$ be a @{term:def:saturation/primitive-vector} of $L$.

1. (Equivariance and attainment.) The class $[\ell/2]\definedas[v_L/2]$ does not depend on the choice of the @{term:def:saturation/primitive-vector} of the line, and $[gv_L/2]=\rho(g)[v_L/2]$; so $(L\subset P)\mapsto\qty{J(P),s(P),[L/2]}$ is $\rho$-equivariant and maps $\mathcal F$ onto $\mathcal T$, and induces a map $\Gamma\backslash\mathcal F\to H\backslash\mathcal T$ of @{term:def:group-orbit/orbit} sets (@def:group-orbit).
2. (@{term:def:injective-map/initial-fibres}.) That map is a bijection, and every @{term:def:injective-map/fibre} of the raw flag datum map is a single $\widetilde\Orth^+(T_\Co)$-orbit: two flags lie in one $\Gamma$-orbit if and only if their triples lie in one $H$-orbit.
3. (The spinor check.) The witness $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ fixes the standard flag $\ZZ e_2\subset\generators{e_1,e_2}$, lies in $K$, and has $\spinornorm_\bR(\tau)=-1$; its conjugates fix the flags of all planes. Hence the $\ker\rho$-orbits and the $\widetilde\Orth^+(T_\Co)$-orbits of flags coincide, so the flag counts of the two @{term:def:group/groups} agree.
4. (The @{term:def:hsd-arithmetic-subgroup/arithmetic} rows.) One flag @{term:def:group-orbit/orbit} for each of $O$, $SO$, $O^+$, $SO^+$; $569\,160=3\cdot 189\,720$ for each of $K$, $K\intersect SO$, $K\intersect O^+$, $K\intersect SO^+$; thirteen for $R_{\gent}$. For the actual @{term:def:transport-and-monodromy/monodromy-groups} $\Gamma_\Co=O^+$ and $\Gamma_{\Co,2}=R_{\gent}\cap O^+$ the flag counts are one and thirteen by @thm:o2-positive-parabolic-families and @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.proof proves="thm:coble-integral-flag-lifting"}

*(1) Equivariance and attainment.* Two @{term:def:saturation/primitive-vectors} of a line of $T_\Co$ are $\pm v_L$, and $[-v_L/2]=[v_L/2]$ because $-v_L-v_L=-2v_L\in 2B$; so the class is a function of the line. The equivariance is @lem:isotropic-classes-lift(1). For attainment let $(J,s,c)\in\mathcal T$: by @thm:coble-integral-plane-lifting(1) there is $P\in\mathcal P$ with $(J(P),s(P))=(J,s)$, and by @prop:coble-planecusp-finite(1) the three nonzero elements of $J(P)$ are the classes of the @{term:def:saturation/primitive-vectors} of $P$, so $c=[v_L/2]$ for a @{term:def:saturation/primitive} $v_L\in P$ and $L=\ZZ v_L$ is a @{term:def:saturation/primitive} line of $P$.

(2) The @{term:def:injective-map/fibres}. Let $(L\subset P)$ and $(L'\subset P')$ have the same triple. By @thm:coble-integral-plane-lifting(2) there is $k_1\in\widetilde\Orth^+(T_\Co)$ with $k_1P=P'$, and then $k_1L$ is a @{term:def:saturation/primitive} line of $P'$ with
$$\bqty{k_1L/2}=\rho(k_1)\bqty{L/2}=\bqty{L/2}=c=\bqty{L'/2},$$
since $\rho(k_1)=1$. The @{term:def:group-orbit/stabilizer} of a plane inside $\widetilde\Orth^+(T_\Co)$ is transitive on the @{term:def:saturation/primitive} lines of that plane in a fixed nonzero class: for the standard plane $P_0=\generators{e_1,e_2}$ this is @prop:coble-arithmetic-flag-incidence(1), (2), where the @{term:def:codomain-of-a-map/image} of $\Stab_{\widetilde\Orth^+(T_\Co)}(P_0)$ in $GL(P_0)$ is $\theset{A\in SL_2(\ZZ) : A\equiv I_2\pmod 2}$ and that @{term:def:group/group} carries a @{term:def:saturation/primitive-vector} to any other with the same reduction modulo $2$; for an arbitrary plane it follows by conjugating, $\widetilde\Orth^+(T_\Co)$ being normal in $\Orth(T_\Co)$. So there is $k_2\in\Stab_{\widetilde\Orth^+(T_\Co)}(P')$ with $k_2(k_1L)=L'$, and $k_2k_1\in\widetilde\Orth^+(T_\Co)$ carries $(L\subset P)$ to $(L'\subset P')$. Hence every @{term:def:injective-map/fibre} is a single $\widetilde\Orth^+(T_\Co)$-orbit, which together with (1) is the bijection.

*(3) The spinor check.* $\tau$ sends $e_1\mapsto-e_1$ and fixes $e_2$ and $D$, so it @{term:def:group-orbit/preserves} $P_0=\generators{e_1,e_2}$ and fixes the line $\ZZ e_2$; it fixes $\ZZ e_1$ as a line as well, so it fixes each standard flag whose line is generated by one of $e_1,e_2$. It is the identity modulo $2B$, hence lies in $K$, and $\spinornorm_\bR(-\id_{U_1})=[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm, $U_1$ having @{term:def:maximal-positive-definite-subspace/positive-index} one. For an arbitrary flag $(L\subset P)$: by @thm:plane-transitivity-tco choose $g_1\in\Orth(T_\Co)$ with $g_1P_0=P$, and by the Levi factor of @thm:coble-plane-stabilizer-image(1), which acts on $P_0$ through $GL_2(\ZZ)$, choose $g_2$ fixing $P$ and carrying $g_1(\ZZ e_2)$ to $L$; then $g=g_2g_1$ carries the standard flag to $(L\subset P)$, and $g\tau g^{-1}$ lies in $K$ because $K$ is normal, fixes that flag, and has spinor @{term:def:spinor-norm/norm} $-1$. So each $\ker\rho$-orbit of flags contains a spinor-negative element of $K$ in the @{term:def:group-orbit/stabilizer} of each of its points, and no $\ker\rho$-orbit [splits]{.other-sense} on intersection with $\Orth^+(T_\Co)$.

*(4) The rows.* For the four full @{term:def:group/groups}, the two independent character corrections of @thm:coble-integral-marked-flag-incidence(2) ensure that their discriminant @{term:def:codomain-of-a-map/images} equal $\Orth(q)$ and their integral flag @{term:def:group-orbit/orbits} coincide with those of $O$. The @{term:def:group/group} $H=\Orth(q)$ is transitive on $\mathcal D$ by @thm:coble-integral-plane-lifting(1), and at a decorated plane the @{term:def:group-orbit/stabilizer} acts on $J\sm\generators{0}$ through a @{term:def:group/group} containing $GL(J)\cong S_3$ — that is @thm:coble-plane-stabilizer-image(2), whose Levi @{term:def:codomain-of-a-map/image} is $S_3\times S_7$ with the $S_3$ factor mapping onto $GL(J)$ — so it is transitive there and $\Orth(q)$ is transitive on $\mathcal T$; one flag @{term:def:group-orbit/orbit}. For $K$ and $K\intersect O^+$, $H=1$, so by (2) the @{term:def:group-orbit/orbits} are the elements of $\mathcal T$; intersecting either with $SO$ changes none of these @{term:def:group-orbit/orbits} because $-\id_B$ is in $K\intersect O^+$, has determinant $-1$, and fixes every flag. Hence $\abs{\mathcal T}=3\cdot 189\,720=569\,160$ by @thm:coble-integral-plane-lifting(3)(b) and @prop:coble-planecusp-finite(1). For $R_{\gent}$ the count is the number of $P$-orbits on $\mathcal T$, which is thirteen by @cor:coble-flag-counts-per-group(3), the finite triple enumeration of @cor:coble-heegner-integral-plane-descent; and the actual degree-two @{term:def:transport-and-monodromy/monodromy-group} has the same @{term:def:group-orbit/orbit} set by the @{term:def:group-orbit/stabilizer} correction of @thm:o2-positive-parabolic-families.
:::

::: {.theorem #thm:coble-integral-incidence title="When the forgetful map from flag orbits to incidence edges is a bijection"}

Let $\Gamma$ be a subgroup with $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$, put $H=\rho(\Gamma)$, let $\mathcal F(\Gamma)$ be the set of $\Gamma$-orbits of flags (@thm:coble-integral-flag-lifting) and let
$$E(\Gamma)\definedas\theset{\qty{\Gamma L,\ \Gamma P} : L\subset P\ \text{a flag}}$$
be the endpoint relation, that is the incidence @{term:def:signature-two-tits-building/edges} of @prop:coble-flag-orbits-and-edges. The forgetful map
$$e\colon\mathcal F(\Gamma)\too E(\Gamma),\qquad \Gamma(L\subset P)\longmapsto\qty{\Gamma L,\ \Gamma P}$$
is well defined and onto, and it is @{term:def:injective-map/injective} — hence bijective — if and only if

($\ast$) for every decorated plane $(J,s)\in\mathcal D$ and every pair $c,c'\in J\sm\generators{0}$ that lies in one $H$-orbit there is $k\in H\intersect S_{(J,s)}$ with $kc=c'$; by @lem:coble-plane-stabilizer-descends this says that the partition of $J\sm\generators{0}$ into @{term:def:group-orbit/orbits} of the decorated-plane @{term:def:group-orbit/stabilizer} equals the restriction of the global $H$-orbit partition to those three classes. It does not require every permutation of the classes to lift.
:::

::: {.proof proves="thm:coble-integral-incidence"}
By @thm:coble-integral-flag-lifting the triples of $\mathcal T$ classify the $\Gamma$-orbits of flags, by @thm:coble-integral-plane-lifting the decorated pairs classify the plane @{term:def:group-orbit/orbits}, and by @thm:coble-integral-line-lifting the nonzero classes classify the line @{term:def:group-orbit/orbits}. Under these three bijections $e$ becomes the map
$$\bar e\colon H\backslash\mathcal T\longrightarrow H\backslash\mathcal D\times H\backslash\mathcal C,\qquad H\cdot(J,s,c)\longmapsto\qty{H\cdot(J,s),\ H\cdot c},$$
read on the @{term:def:codomain-of-a-map/image}; and $e$ is onto $E(\Gamma)$ because an @{term:def:signature-two-tits-building/edge} is by definition a pair of @{term:def:group-orbit/orbits} realized by a flag.

If ($\ast$) holds, then $\bar e$ is @{term:def:injective-map/injective}. Let two triples have the same @{term:def:codomain-of-a-map/image}: $(J',s')=h(J,s)$ and $c'=h'c$ with $h,h'\in H$. Replacing $(J',s',c')$ by its $h^{-1}$-image, which does not change its @{term:def:codomain-of-a-map/image} under $\bar e$, we may assume $(J',s')=(J,s)$; then $c,c'\in J\sm\generators{0}$ lie in one $H$-orbit, so by ($\ast$) there is $k\in H\intersect S_{(J,s)}$ with $kc=c'$, and $k(J,s,c)=(J,s,c')$. So the two triples are $H$-conjugate.

If ($\ast$) fails at $(J,s)$, then $\bar e$ is not @{term:def:injective-map/injective}. Let $c,c'\in J\sm\generators{0}$ lie in one $H$-orbit, say $c'=hc$ with $h\in H$, and let no element of $H\intersect S_{(J,s)}$ carry $c$ to $c'$. Then $(J,s,c)$ and $(J,s,c')$ have the same decorated pair and their classes lie in one $H$-orbit, while the two triples are not $H$-conjugate: an element carrying one to the other fixes $(J,s)$, hence lies in $H\intersect S_{(J,s)}$, and would carry $c$ to $c'$. So $\bar e$ identifies two distinct $\Gamma$-orbits of flags over one @{term:def:signature-two-tits-building/edge}.
:::

::: {.corollary #cor:coble-integral-incidence-rows title="The incidence bijection for the eight standard subgroups, and the condition the arithmetic row needs"}

1. For each of $\Gamma=K$, $K\intersect SO$, $K\intersect O^+$, $K\intersect SO^+$ one has $H=1$, the condition ($\ast$) of @thm:coble-integral-incidence is vacuous, and $e$ is a bijection: the flag @{term:def:group-orbit/orbits} are the @{term:def:signature-two-tits-building/edges}, they number $569\,160$ (@thm:coble-integral-flag-lifting(4)), and the incidence graph is $(1080,3)$-biregular, each nonzero class lying in $135$ subgroups $J$ (@cor:coble-zero-one-cusp-incidence) and each $J$ carrying eight @{term:def:plane-star/stars} (@lem:plane-stars(1)), so that $527\cdot 1080=189\,720\cdot 3=569\,160$.
2. For each of $\Gamma=O$, $SO$, $O^+$, $SO^+$ there is one line @{term:def:group-orbit/orbit}, one plane @{term:def:group-orbit/orbit} and one flag @{term:def:group-orbit/orbit} by @thm:coble-integral-flag-lifting(4), so $e$ is a bijection of single points.
3. For $\Gamma=R_{\gent}$ condition ($\ast$) holds: the map from integral flag @{term:def:group-orbit/orbits} to endpoint pairs is a bijection with thirteen @{term:def:signature-two-tits-building/edges}. This follows from the [complete]{.other-sense} integral flag @{term:def:group-orbit/stabilizer} and the exhaustive marked-space calculation in @thm:coble-integral-marked-flag-incidence, which gives the endpoint map. The same holds for $R_{\gent}\cap O^+$ by the spinor-negative flag witness.
:::

::: {.proof proves="cor:coble-integral-incidence-rows"}
For $K$ the global @{term:def:group-orbit/orbit} of a @{term:def:lattice-discriminant-class/discriminant-class} is a singleton, so the identity witnesses condition $(\ast)$ of @thm:coble-integral-incidence.
Each decorated plane supplies three choices of nonzero class.
Conversely each nonzero @{term:def:descent-class/isotropic-class} belongs to $135$ planes, with eight decorations apiece.
This gives valencies $3$ and $135\cdot8=1080$.
By @thm:coble-integral-marked-flag-incidence(2) the determinant and spinor restrictions retain all these endpoint pairs.
For the four full @{term:def:group/groups} the @{term:def:codomain-of-a-map/source} and @{term:def:codomain-of-a-map/target} are both singletons by @thm:coble-integral-flag-lifting(4).

For $R_{\gent}$ the four neighbourhoods in @thm:coble-integral-marked-flag-incidence(3) have respective sizes $1,3,6,3$.
They give thirteen distinct pairs, exhausting the thirteen flag @{term:def:group-orbit/orbits} by surjectivity.
The same theorem @{term:def:group-orbit/preserves} the pairs and flag @{term:def:group-orbit/orbits} under the spinor restriction.
The [equivalence]{.other-sense} of injectivity with $(\ast)$ gives the claimed condition.
:::

::: {.proposition #prop:coble-incidence-not-automatic title="Condition ($\ast$) is not automatic for a group containing $\widetilde\Orth^+(T_\Co)$"}

There is a subgroup $\Gamma$ with $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$ for which the forgetful map $e$ of @thm:coble-integral-incidence is not @{term:def:injective-map/injective}: over the standard order-$4$ subgroup $J_0$ it carries eight flag @{term:def:group-orbit/orbits} onto four @{term:def:signature-two-tits-building/edges}. So the bijectivity of $e$ does not follow from the containment $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$.
:::

::: {.proof proves="prop:coble-incidence-not-automatic"}
By @thm:coble-plane-stabilizer-image(4) the Levi factor of $F=\Stab_{\Orth(q)}(J_0)$ is $S_3\times\Orth^+(6,2)$, the first factor acting on $J_0$ through $GL(J_0)\cong S_3$ and the second on $V_6$, hence on the eight @{term:def:plane-star/stars}, through $\Orth^+(6,2)\cong S_8$ (@lem:plane-stars). Let $h\in F$ be the product of an element of order $3$ of the first factor and an element of order $3$ of the second whose cycle type on the eight @{term:def:plane-star/stars} is $(3)(3)(1)(1)$; such an element of $S_8$ exists and the @{term:def:isomorphism-of-objects/isomorphism} of @lem:plane-stars carries it to an isometry of $V_6$. Put $\Gamma\definedas\rho^{-1}\qty{\generators{h}}$: it contains $K=\ker\rho$, hence $\widetilde\Orth^+(T_\Co)$, and it lies in $\Orth(T_\Co)$.

Over $J_0$: the eight @{term:def:plane-star/stars} fall into four $\generators{h}$-orbits, two of size one and two of size three, so there are four $\Gamma$-orbits of planes over $J_0$; the three nonzero classes of $J_0$ are permuted cyclically, so they form one $\Gamma$-orbit of lines. The $24$ triples over $J_0$ fall into eight $\generators{h}$-orbits: for each of the two fixed @{term:def:plane-star/stars} the three classes give one @{term:def:group-orbit/orbit}, and for each of the two three-cycles of @{term:def:plane-star/stars} the nine triples give three @{term:def:group-orbit/orbits}. Each of the four plane @{term:def:group-orbit/orbits} is joined to the one line @{term:def:group-orbit/orbit}, because a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane contains @{term:def:saturation/primitive} lines of all three classes of its $J$ (@prop:coble-planecusp-finite(1)). So the eight flag @{term:def:group-orbit/orbits} over $J_0$ map onto four @{term:def:signature-two-tits-building/edges} and $e$ is not @{term:def:injective-map/injective}. Condition ($\ast$) fails at $(J_0,s)$ for each @{term:def:plane-star} $s$ moved by $h$: the three classes of $J_0$ lie in one $H$-orbit, while $H\intersect S_{(J_0,s)}=1$ for such a @{term:def:plane-star}, which is what @thm:coble-integral-incidence predicts.
:::

::: {.remark #rmk:coble-integral-lifting-status title="Finite invariants and integral orbit fibres"}

Let $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$. The equivariant finite invariants classify its line, plane and flag @{term:def:group-orbit/orbits} by @thm:coble-integral-line-lifting, @thm:coble-integral-plane-lifting(2) and @thm:coble-integral-flag-lifting(2). In each case every finite datum is attained, the integral @{term:def:group-orbit/stabilizer} has the full finite @{term:def:group-orbit/stabilizer} as its discriminant @{term:def:codomain-of-a-map/image}, and integral transitivity together with a spinor-negative @{term:def:group-orbit/stabilizer} element makes each @{term:def:injective-map/fibre} a single $\widetilde\Orth^+(T_\Co)$-orbit. For planes, the stabilizer-image equality is @lem:coble-plane-stabilizer-descends. The endpoint map is a bijection exactly when condition ($\ast$) of @thm:coble-integral-incidence holds. By @prop:coble-incidence-not-automatic this condition does not follow from the containment $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$.

The eight standard subgroups and $R_{\gent}$ satisfy ($\ast$), with incidence relations given by @cor:coble-integral-incidence-rows and @thm:coble-integral-marked-flag-incidence. By @thm:o2-positive-parabolic-families and @thm:gamma-co-is-the-stack-monodromy the unpolarized and degree-two stack @{term:def:hsd-period-domain/period} quotients have the incidence of $O^+$ and $R_{\gent}\cap O^+$, respectively.
:::

## The eight arithmetic subgroups

::: {.corollary #cor:coble-eight-standard-line-counts title="Line, plane and flag orbits for all eight standard orthogonal subgroups"}

Let $T=T_\Co=B(2)$, $O=\Orth(T)$, $K=\ker\rho_T$, and let $O^+=\ker\spinornorm_\bR$, $SO=\ker\det$, and $SO^+=SO\intersect O^+$. Then the numbers of @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes and incident line-plane flags are

| @{term:def:hsd-arithmetic-subgroup/initial-arithmetic-subgroup} of $\Orth(T)$ | Line @{term:def:group-orbit/orbits} | Plane @{term:def:group-orbit/orbits} | Flag @{term:def:group-orbit/orbits} | Incidence @{term:def:signature-two-tits-building/edges} |
| --- | ---: | ---: | ---: | ---: |
| $O$, $SO$, $O^+$, $SO^+$ | $1$ each | $1$ each | $1$ each | $1$ each |
| $K$, $K\intersect SO$, $K\intersect O^+$, $K\intersect SO^+$ | $527$ each | $189\,720$ each | $569\,160$ each | $569\,160$ each |

The line counts also hold for @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}.

:::

::: {.proof proves="cor:coble-eight-standard-line-counts"}

Fix a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $v\in B$. By @lem:odd-unimodular-isotropic-splitting(1), there is an integral @{term:def:orthogonal-sum/orthogonal} decomposition $B=U\perp M$ with $v\in U$ and $M\cong\latI_{1,8}$. Choose a vector $d$ of square $-1$ in the standard [diagonal]{.other-sense} @{term:def:based-module} of $M$. Its integral @{term:def:reflection-in-a-vector/reflection} $r_d$ fixes $U$ pointwise, so fixes $v$, and satisfies $r_d(x)=x+2(x,d)_B d\equiv x\pmod{2B}$ for every $x\in B$. Thus $r_d\in K\intersect\Stab_O(v)$, with $\det(r_d)=-1$ and normalized real spinor @{term:def:spinor-norm/norm} $+1$ (the @{term:def:reflection-in-a-vector/reflection} is in a negative vector; see @def:spinor-norm).

The isometry $h=\id_U\oplus(-\id_M)$ also fixes $v$ and belongs to $K$, since it is the identity modulo $2B$. It has $\det(h)=(-1)^9=-1$ and $\spinornorm_\bR(h)=-1$ by @lem:minus-identity-spinor-norm, since $M$ has @{term:def:maximal-positive-definite-subspace/positive-index} one. Hence the pairs $(\det,\spinornorm_\bR)$ of $r_d$ and $h$ are $(-1,+1)$ and $(-1,-1)$, which generate $\{\pm1\}^2$. Therefore the @{term:def:group-orbit/stabilizer} of every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} inside $K$ maps onto both determinant and normalized-spinor characters simultaneously: transport these two witnesses by an isometry of $B$, using transitivity from @lem:I29-plus-line-transitivity and normality of $K$.

If $G$ is any of $O,SO,O^+,SO^+$, every $O$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} is one $G$-orbit: for $g\in O$ sending $v$ to $v'$, multiply $g$ on the right by a suitable element of $\Stab_K(v)$ to make both required characters equal to $+1$, without changing $gv=v'$. Since $O$ is transitive, each of the four @{term:def:group/groups} has one @{term:def:group-orbit/orbit}. Likewise, every $K$-orbit is one @{term:def:group-orbit/orbit} for each of $K$, $K\intersect SO$, $K\intersect O^+$ and $K\intersect SO^+$, because the same adjustment can be made inside $K$. There are $527$ such $K$-orbits by @thm:coble-zero-cusp-count(1), (2). Finally, the vector-to-line map is a bijection on @{term:def:group-orbit/orbit} sets for each of the eight @{term:def:group/groups}: $O$ is transitive on @{term:def:saturation/primitive-vectors}, and for each $v$ the vectors $v$ and $-v$ are already in one $K\intersect SO^+$-orbit by the same character-adjustment argument applied to $-\id_B\in K$. Thus no further identification occurs upon passing to unoriented lines.

For planes and flags, take the standard @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $P=\generators{e_1,e_2}$ of the Witt decomposition $B=U_1\perp U_2\perp\generators{-1}^{7}$, and the line $\ell=\ZZ e_2\subset P$. @{term:def:reflection-in-a-vector/initial-reflection} in one of the seven negative norm-one @{term:def:based-module} vectors of $\generators{-1}^{7}$ fixes $P$ and $\ell$ pointwise, lies in $K$ and has $(\det,\spinornorm_\bR)=(-1,+1)$ by the same @{term:def:reflection-in-a-vector/reflection} formula as above. The isometry $\tau=-\id_{U_1}\oplus\id_{U_2\perp\generators{-1}^{7}}$ @{term:def:group-orbit/preserves} $P$, fixes $\ell$ pointwise, lies in $K$ and has $(\det,\spinornorm_\bR)=(+1,-1)$ by @thm:coble-plane-stabilizer-image(5). These two elements generate all four determinant/spinor character pairs inside the @{term:def:group-orbit/stabilizer} of the flag. By @thm:plane-transitivity-tco and the integral $GL_2(\ZZ)$ Levi action of @thm:coble-plane-stabilizer-image(1), $O$ is transitive on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} flags; conjugating the two witnesses gives full character @{term:def:codomain-of-a-map/image} in every flag @{term:def:group-orbit/stabilizer}, hence also every plane @{term:def:group-orbit/stabilizer}. The same character-adjustment argument shows that none of the three character restrictions [splits]{.other-sense} an $O$-orbit or a $K$-orbit of planes or flags. The full @{term:def:group/group} therefore has one plane @{term:def:group-orbit/orbit} and one flag @{term:def:group-orbit/orbit}; the @{term:def:kernel-cokernel} has $189\,720$ plane @{term:def:group-orbit/orbits} and $569\,160$ flag @{term:def:group-orbit/orbits} by @thm:coble-plane-stabilizer-image(5) and @thm:cusp-lifting(3), respectively. This proves the remaining columns.

For $K$, a line @{term:def:group-orbit/orbit} is specified by its nonzero @{term:def:lattice-discriminant-class/discriminant-class} $c$, and a plane @{term:def:group-orbit/orbit} by its pair $(J,s)$, by @thm:cusp-lifting(1), (2). A flag @{term:def:group-orbit/orbit} is specified by $(J,s,c)$ with $0\ne c\in J$, by @thm:cusp-lifting(3). Consequently the forgetful map from flag @{term:def:group-orbit/orbits} to incidence @{term:def:signature-two-tits-building/edges} is @{term:def:injective-map/injective}, hence bijective: it is the map $e$ of @thm:coble-integral-incidence at $H=1$, whose condition ($\ast$) is vacuous there (@cor:coble-integral-incidence-rows(1)). The three determinant/spinor restrictions of $K$ have exactly the same line, plane and flag @{term:def:group-orbit/orbits}, so the same @{term:def:signature-two-tits-building/edge} count $569\,160$ applies to them. Each full-group character restriction has just one line and one plane @{term:def:group-orbit/orbit} and a flag between them, so its incidence relation consists of one @{term:def:signature-two-tits-building/edge}. This proves the final column.

More precisely, the incidence graph of each of the four @{term:def:kernel-cokernel} character subgroups is $(1080,3)$-biregular: each of its $527$ line vertices $c$ belongs to $135$ @{term:def:discriminant/isotropic-subgroups} $J$ (@cor:coble-zero-one-cusp-incidence), and each $J$ has eight @{term:def:plane-star/stars} (@lem:plane-stars), so $c$ has $135\cdot8=1080$ neighboring plane vertices $(J,s)$. Each of its $189\,720$ plane vertices has exactly the three nonzero elements of $J$ as neighbors. Both sums of vertex [degrees]{.other-sense} give $527\cdot1080=189\,720\cdot3=569\,160$ @{term:def:signature-two-tits-building/edges}. This determines the [complete]{.other-sense} finite combinatorial incidence relation from the proved integral @{term:def:group-orbit/orbit} @{term:def:injective-map/fibres}. The enumeration is given in `computations/reports/coble_gco_plane-orbits.py`.

:::

::: {.theorem #thm:coble-plane-orbit-counts title="Primitive isotropic plane orbits"}
Let $B = \latI_{2,9}$, $T_\Co = B(2)$, $K = \ker\rho_{T_\Co}$, and in the notation of @cor:coble-eight-standard-line-counts let $O = \Orth(T_\Co)$, $O^+ = \ker\spinornorm_\bR$, $SO = \ker\det$ and $SO^+ = SO\intersect O^+$. Then the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes of $T_\Co$ fall into

1. one @{term:def:group-orbit/orbit} under each of $O$, $SO$, $O^+$ and $SO^+$;
2. $189\,720$ @{term:def:group-orbit/orbits} under $K$ and under each of $K\intersect SO$, $K\intersect O^+$ and $K\intersect SO^+$;
3. seven @{term:def:group-orbit/orbits} under $R_{\gent}\intersect\Orth^+(T_\Co)$; the actual degree-two @{term:def:group/group} is this positive subgroup by @thm:gamma-co-is-the-stack-monodromy;

The universal @{term:def:group/group} $\Gamma_\Co=\Orth^+(T_\Co)$ has one plane @{term:def:group-orbit/orbit} (@thm:gamma-co-is-the-stack-monodromy). For the invariant-marked @{term:def:base-scheme/base}, $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$ by @thm:gamma-co-is-stable(1), so $189\,720$ is a lower bound for its plane-orbit count.
:::

::: {.proof proves="thm:coble-plane-orbit-counts"}
Items 1 and 2 follow from @cor:coble-eight-standard-line-counts, and item 3 follows from @cor:coble-heegner-integral-plane-descent and @thm:o2-positive-parabolic-families. The character-adjustment argument of @cor:coble-eight-standard-line-counts identifies the plane @{term:def:group-orbit/orbits} of $K\cap SO$ and $K\cap SO^+$ with those of $K$. The statements about $\Gamma_\Co$ and $\Gamma_\Co(B)$ then follow from their displayed equality and containment.
:::

::: {.remark #rmk:coble-plane-incidence-rows title="Integral representatives and incidence multiplicities"}
Put $K=\ker\rho$, $K^+=K\cap\Orth^+(T_\Co)$, $Q=\Orth(q)$ and $R_{\gent}=\rho^{-1}(P)$. The @{term:def:group/groups} $K$ and $K^+$ have the same line, plane and flag @{term:def:group-orbit/orbit} sets. The universal unpolarized and degree-two @{term:def:transport-and-monodromy/monodromy-groups} are $\Orth^+(T_\Co)$ and $R_{\gent}\cap\Orth^+(T_\Co)$; their @{term:def:hsd-arithmetic-subgroup/arithmetic} incidence relations agree with those of $\Orth(T_\Co)$ and $R_{\gent}$ by @thm:o2-positive-parabolic-families.

For $F=\Stab_Q(J)$ and $S=\rho(\Stab_{\Orth(B)}(P))$, the number of @{term:conv:stable-subgroup/stable} plane @{term:def:group-orbit/orbits} is
$$
\frac{\abs Q}{\abs S}
=\frac{46\,998\,591\,897\,600}{247\,726\,080}
=189\,720
=\frac{\abs Q}{\abs F}\frac{\abs F}{\abs S}
=23\,715\cdot8.
$$
The eight elements of $F/S$ @{term:def:index} the integral lifts over each finite plane. The representative data in `computations/reports/coble_proper_plane_stabilizer_image.json` contain all $23\,715$ finite planes, their integral transport words, and the eight integral plane @{term:def:based-module/bases} over the standard finite plane. The line coefficients $(1,0),(0,1),(1,1)$ in each of the $189\,720$ plane @{term:def:based-module/bases} give all $569\,160$ integral incidence flags.

For each such flag, the archive [coble-integral-flags-v1](https://github.com/dzackgarza/research/releases/tag/coble-integral-flags-v1) gives an integral $11\times11$ transporter in $K$, a spinor-reversing flag @{term:def:group-orbit/stabilizer}, a spinor-positive transporter and its @{term:def:hsd-parabolic-subgroup/parabolic} correction word. These matrices establish the same @{term:def:group-orbit/orbit} and endpoint relation for $K^+$; the parameterized construction is @prop:coble-explicit-kernel-flag-transport.

Under the nine-generator finite action of $P$, these $569\,160$ integral flags form thirteen @{term:def:group-orbit/orbits} of cardinalities
$$
2160,\ 2160,\ 2160,\ 7560,\ 9450,\ 15120,\ 22680,\ 28350,\ 45360,\ 69120,\ 75600,\ 138240,\ 151200.
$$
Their thirteen pairs of line and plane @{term:def:group-orbit/orbit} endpoints are distinct. The [complete]{.other-sense} @{term:def:group-orbit/orbit} calculation is recorded in `computations/reports/coble_integral_flag_quotient-run.txt`.

The eight seed @{term:def:plane-star/stars} are obtained from integral negative quotient @{term:def:based-module/bases}. For each of the seven nontrivial seed @{term:def:reflection-in-a-vector/reflections}, reflecting the seven norm-$-1$ quotient vectors gives seven six-fold sum classes equal to the corresponding finite @{term:def:plane-star}. The identity seed uses the unreflected @{term:def:based-module}. Transport by the integral root words gives the @{term:def:plane-star/stars} over every finite plane; the calculation is in `computations/reports/coble_plane_integral_star_section.py`.

The line and plane representatives indexed in `computations/reports/coble_gco_public_incidence_source-run.log` have the following incidence multiplicities. Each weight is the number of @{term:conv:stable-subgroup/stable} integral flags in that $R_{\gent}$-orbit.

| @{term:def:signature-two-tits-building/initial-edge} | Integral flags | @{term:def:signature-two-tits-building/initial-edge} | Integral flags |
| --- | ---: | --- | ---: |
| $L_0<P_0$ | $2160$ | $L_1<P_1$ | $69120$ |
| $L_1<P_3$ | $45360$ | $L_1<P_5$ | $15120$ |
| $L_2<P_0$ | $2160$ | $L_2<P_2$ | $75600$ |
| $L_2<P_3$ | $22680$ | $L_2<P_4$ | $28350$ |
| $L_2<P_5$ | $7560$ | $L_2<P_6$ | $9450$ |
| $L_3<P_0$ | $2160$ | $L_3<P_1$ | $138240$ |
| $L_3<P_2$ | $151200$ | | |

The thirteen weights sum to $569\,160$. Their assignment to the @{term:def:signature-two-tits-building/edge} labels is recorded in `computations/reports/coble_integral_public_edge_multiplicities-run.txt`.

The $21$ matrices in `coble_plane_integral_star_section.json` generate the finite @{term:def:codomain-of-a-map/image} $S$, but omit the seven sign changes $d_i\mapsto-d_i$ in $\Orth(\generators{-1}^{7})$ and do not generate the integral @{term:def:group-orbit/stabilizer}. Adjoining these sign @{term:def:reflection-in-a-vector/reflections} gives $28$ integral @{term:def:hsd-parabolic-subgroup/parabolic} generators. Each new @{term:def:reflection-in-a-vector/reflection} is trivial modulo $2$, so the @{term:def:codomain-of-a-map/image} order remains $247\,726\,080$. Conjugating the twelve Eichler transvections by the sign changes supplies the vectors $d_i-d_7$ alongside $d_i+d_7$, $1\leq i\leq6$; these span $D^{\mathrm{ev}}$, of @{term:def:index} $2$ in $D$. Together with the central shear and the $GL_2(\ZZ)$ generators, they generate the [split]{.other-sense} @{term:def:hsd-parabolic-subgroup/parabolic} of @thm:coble-plane-stabilizer-image(1).

The calculation in `computations/reports/coble_proper_plane_stabilizer_image.py` realizes $Q$ on the $527$ singular classes, computes $F=\Stab_Q(J)$ and obtains $S$ from the $28$ integral @{term:def:hsd-parabolic-subgroup/parabolic} generators. It gives
$$
\abs Q=46\,998\,591\,897\,600,\qquad
\abs F=1\,981\,808\,640,\qquad
\abs S=247\,726\,080.
$$
Thus $[F:S]=8$ and $[Q:S]=189\,720$. On the ten-dimensional characteristic-perpendicular space, the $F$-orbit of the $28$ [nonsingular]{.other-sense} representatives of the standard @{term:def:plane-star} $\mathcal S_0$ consists of the eight integral @{term:def:plane-star/stars}. Every generator of $S$ fixes $\mathcal S_0$, and @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} gives $S=\Stab_F(\mathcal S_0)$. In the ordered finite @{term:def:group/generating-family} stored in `computations/reports/coble_proper_plane_stabilizer_image.json`, the coset representatives sending $\mathcal S_0$ to the eight @{term:def:plane-star/stars} are the words
$$
(),\ (9,6),\ (9),\ (9,12,4,5),\ (9,12,4),\ (9,7),\ (9,12),\ (0),
$$
with zero-based indices. The same file retains the ordered permutations, all finite-plane transport words, the ten integral @{term:def:reflection-in-a-vector/reflection} roots and standard Gram matrix, and the four line representatives, seven plane @{term:def:based-module/bases} and thirteen @{term:def:signature-two-tits-building/edges} for $R_{\gent}$. Each @{term:def:signature-two-tits-building/edge} has its own integral line-in-plane witness, which can differ from the standalone @{term:def:group-orbit/orbit} representatives.

The full archive contains $569\,160$ transporter records in $32$ compressed files. Their download locations and digests are listed in `computations/reports/coble_integral_flag_permanent_release.json` and `computations/reports/coble_integral_flag_certificate_manifest.json`. A @{term:def:kernel-cokernel} transporter carries its indexed @{term:def:saturation/primitive} line representative to the flag vector, @{term:def:form-categories/preserves} the integral [Gram form]{.other-sense} and acts trivially on $A_{T_\Co}$; for $K^+$ it also @{term:def:group-orbit/preserves} the chosen component of the positive two-plane [domain]{.other-sense}. These are the conditions verified by `computations/reports/coble_kernel_public_incidence_audit.py`.

:::

::: {.remark #rmk:coble-plane-incidence-row-provenance title="Sources for the integral representative data"}
The plane @{term:def:group-orbit/stabilizer} matrices are in `computations/reports/coble_complete_plane_parabolic_generators.json`; the finite cosets, integral plane @{term:def:based-module/bases} and @{term:def:reflection-in-a-vector/reflection} words are in `computations/reports/coble_proper_plane_stabilizer_image.json`. The full integral flag archive is indexed by `computations/reports/coble_integral_flag_certificate_manifest.json`. The weighted incidence relation is given in `computations/reports/coble_integral_public_edge_multiplicities-run.txt`.
:::
