---
unit: research-program
status: proved
tags:
  - coble
  - cusps
  - baily-borel
  - morphisms
---

# The Coble cusp correspondence and the morphism chain {#sec-cusp-correspondence-morphism-chain}

## The chain of morphisms

::: {.proposition #prop:fen2-forgetful-maps title="The two morphisms out of $\fentwo$"}

Let $\fttz=\bD(\tdp)/\Gamma_\dP$ be the moduli space of K3 surfaces of degree (@def:graded-object) $4$ with a del Pezzo involution [@AEGS25, §1, Def. 2.7].

1. The inclusion $\bD(T_\En)\subset\bD(\tdp)$ induces a finite, generically injective (@def:injective-map) morphism $\fentwo\to\fttz$, and $\fentwo$ is the normalization of a closed subvariety (@def:closed-subvariety) of $\fttz$ [@AEGS25, Lemma 2.8].
2. The inclusion $\gent\subseteq\Gamma^K_\En$ of a subgroup of finite index (@def:index) induces a morphism $\fentwo\to F_{(10,10,0)}=\bD(T_\En)/\Gamma^K_\En$ of degree $2^7\cdot17\cdot31$ [@AEGS25, §2.3; @Ste91, Rem. 2.12].
:::

::: {#cons:coble-embedding-extensions .construction title="The Coble period mirror for the three Enriques arithmetic groups" defines="$\eta$; $\tilde\eta$"}

On a family of smooth Coble covers $(X\to S,\iota)$ the geometric map retains $(X,\iota)$. On its image the inverse takes the relative quotient $X/\langle\iota\rangle$, which commutes with base change (@prop:coble-enriques-maps-and-the-vhs(3)). The period of the cover is the Hodge line of its anti-invariant cohomology, transported using the marking torsor (@thm:coble-period-map-of-the-stack). For the singular-pair problem, taking the quotient after contraction and reconstructing a resolved family from the index-one cover are additional geometric operations. Their compatibility with base change and automorphisms is the equivalence asked for in @prob:cover-singular-equivalence.

On period domains the lattice embedding $\eta$ instead sends a line $[\omega]$ to $[\eta_\CC(\omega)]$ in the mirror of $\delta$. For each Enriques group $\Gamma$ of @def:gamma-co-groups its descent is
$$
f^\Gamma\colon\bD(T_\Co)/R_\Gamma\longrightarrow\bD(\ten)/\Gamma,
$$
where $R_\Gamma$ is the restriction of the stabilizer of $\ZZ\delta$. This map normalizes the Heegner divisor (@thm:normalization). Its Baily--Borel extension is $\overline f^\Gamma$ by @lem:locally_closed_embedding_BB. At degree two the further map $\tilde\eta$ is the composite of $\overline f^{\gent}$ with the Baily--Borel extension of $\fentwo\to\fttz$ from @prop:fen2-forgetful-maps(1) and [@AEGS25, Lem. 3.2]. Neither $\overline f^{\gent}$ nor $\tilde\eta$ uses a homomorphism into $\Orth(T_{\mathrm{dP}})$: the equivariance needed for the inclusion $T_\Co\subset\ten$ is that of the restriction isomorphism $\Stab_{\gent}(\delta)\iso R_{\gent}$ (@prop:gamma-co-images(3)), and the map out of a proper subgroup of $H$ is the composite with the finite quotient map. That composite is arithmetic: on $0$-cusps it sends exactly one of the four cusps of $\bD(T_\Co)/(R_{\gent}\cap\Orth^+(T_\Co))$ to the $(18,0,0)_1$ cusp of $\fttz$ and the other three to the $(18,2,0)_1$ cusp (@thm:coble-k3-cusp-target-images), while no such map exists out of the full quotient $\bD(T_\Co)/\Orth^+(T_\Co)$ (@prop:unpolarized-coble-k3-cusp-nondescend).

On the boundary, $\overline f^\Gamma$ sends the cusp indexed by $\ZZ v$ to the cusp indexed by $\ZZ\eta(v)$ (@lem:cusp-map-of-a-period-lattice-embedding). Its orbit depends on the target group (@prop:gamma-co-images).

| Target group | Source group $R_\Gamma$ | Image on zero-dimensional cusps |
|---|---|---|
| Stable $\Gamma_\En=\widetilde\Orth^+(\ten)$ | $\widetilde\Orth^+(T_\Co)$ | One cusp over each of the $527$ nonzero isotropic classes, giving all divisibility-two cusps (@prop:cusp-map-onto-criterion). |
| Unpolarized $\Gamma^K_\En=\Orth(\ten)$ | $\Orth(T_\Co)$ | One cusp, represented by a line of divisibility two [@Ste91, Prop. 4.5]. |
| Degree two $\gent$ | $R_{\gent}$ | The four cusps numbered $2$ through $5$ by Sterk (@thm:coble-zero-cusp-sterk-two). |

The quotient maps from the stable groups to the full groups commute with $f^\Gamma$. Both composites send $[\omega]$ to the full orbit of $[\eta_\CC(\omega)]$. At the boundary this sends the $527$ stable line classes to a single unpolarized cusp. On the full Coble quotient, the mirror moves for $(11,11,1)_1$ record the incidence of its unique zero-dimensional cusp with the one-dimensional boundary (@fig-mirror-moves-coble-simplified). For a geometric family the passage to any of these arithmetic quotients uses its actual marking data and monodromy (@prop:coble-enriques-maps-and-the-vhs).
:::

## The two cusp identifications

::: {.proposition #prop:fen2-zero-cusp-lattices title="The lattices of the five $0$-cusps of $\fentwo$"}

Let $e\in\ten$ be a primitive (@def:primitive-embedding) isotropic (@def:orthogonal-complement) vector, and number the $0$-cusps of $\fentwo$ as in [@Ste91].

1. The lattice $e^{\perp}/e$ is $U(2)\oplus E_8(2)=(10,10,0)_1$ when $e$ represents cusp $1$, and $U\oplus E_8(2)=(10,8,0)_1$ when $e$ represents one of cusps $2$ to $5$ [@AEGS25, Lemmas 3.9, 3.10].
2. The Coxeter--Vinberg diagram (@def:coxeter-vinberg-diagram) of cusp $2$ is the folding (@def:folding-bc) of the Coxeter--Vinberg diagram of $(18,0,0)_1$ by the reflection $\alpha_k\mapsto\alpha_{20-k}$ [@AEGS25, Lemma 3.9]. The Coxeter--Vinberg diagrams of cusps $1$, $3$, $4$ and $5$ are foldings of the Coxeter--Vinberg diagram of $(18,2,0)_1$ [@AEGS25, Lemma 3.10].
:::

::: {.corollary #cor:coble-zero-cusp-over-sterk-two-to-five title="The $0$-cusps of $\fentwo$ over the $0$-cusp $(9,9,1)_1$ of $F^{\mathrm{un}}_\Co$"}

Every $0$-cusp of $\fentwo$ over the image in $F^K_\En$ of the $0$-cusp $(9,9,1)_1$ of $F^{\mathrm{un}}_\Co$ is one of cusps $2$ to $5$. The reduced dual complex $\Gamma(\mcz_0)$ of each of these cusps is the disc $\Dc^2$.
:::

::: {.proof}

The morphism $\fentwo\to F^K_\En$ of @prop:fen2-forgetful-maps sends the $0$-cusp of a primitive (@def:primitive-embedding) isotropic vector (@def:isotropic-subspace) $e\in\ten$ to the $0$-cusp of the same vector $e$, so it preserves the lattice $e^{\perp}/e$. By @lem:w1_perp_calculation the image of $(9,9,1)_1$ is the $0$-cusp $(10,8,0)_1$ of $F^K_\En$. By @prop:fen2-zero-cusp-lattices the cusps of $\fentwo$ with $e^{\perp}/e=(10,8,0)_1$ are cusps $2$ to $5$. Their dual complexes are listed in @ex:fen2_five_cusps.
:::

::: {.lemma #lem:cusp-map-of-a-period-lattice-embedding title="The $0$-cusp of an isotropic line is the point that line names, and it is functorial"}

Let $\iota\colon T\injects T'$ be a primitive (@def:primitive-embedding) embedding of even lattices (@def:even-lattice) of signature (@def:signature) $(2,n)$ and $(2,n')$ with $n,n'\geq1$, let $v\in T$ be primitive isotropic (@def:orthogonal-complement) and $\ell=\ZZ v$. Let $\Gamma\subseteq\Orth^+(T)$ and $\Gamma'\subseteq\Orth^+(T')$ be arithmetic subgroups (@def:hsd-arithmetic-subgroup) such that for every $g\in\Gamma$ there is a $g'\in\Gamma'$ with $\iota\circ g=g'\circ\iota$ --- one such $g'$ for each $g$, no multiplicativity assumed --- and such that the morphism $\bD(T)/\Gamma\to\bD(T')/\Gamma'$ thereby induced extends to a morphism $\Phi$ of Baily--Borel compactifications.

1. The boundary component of $\bD(T)$ attached to $\ell$ is the singleton $\{[\ell]\}$ of $\PP(T_\CC)$.
2. $\Phi$ carries the $0$-cusp $[\ell]$ of $\bD(T)/\Gamma$ to the $0$-cusp $[\iota(\ell)]$ of $\bD(T')/\Gamma'$.
:::

::: {.proof}

Choose $u_0\in T_\QQ$ with $(v,u_0)=1$, possible because $v\neq0$ and the form is nondegenerate (@def:polarization) over $\QQ$, and replace it by $u=u_0-\tfrac12u_0^2\,v$: then $(v,u)=1$ and $u^2=u_0^2-(u_0,v)u_0^2=0$. Put $K=\generators{v,u}^{\perp T_\QQ}$ and $K'=\generators{\iota v,\iota u}^{\perp T'_\QQ}$. Then $K$ has signature $(1,n-1)$, $K'$ has signature $(1,n'-1)$ and $K\subset K'$. By @cons:hsd-tube-coordinates, applied to the hyperbolic plane (@def:hyperbolic-plane) $\generators{v,u}$,
$$\bD(T)=\{z\in K_\CC:\operatorname{Im}z\in C\},\qquad \bD(T')=\{z\in K'_\CC:\operatorname{Im}z\in C'\},$$
where $C$ is a component of $\{y\in K_\RR:y^2>0\}$ and $C'$ is a component of $\{y\in K'_\RR:y^2>0\}$ chosen so that $C=C'\intersect K_\RR$; the period of $z=x+iy$ is $[w(z)]$ with $w(z)=u+z-\tfrac12(z,z)v$. The projection $K\to\ell^{\perp T_\QQ}/\QQ v$ is an isomorphism (@def:isomorphism-of-objects), so $K$ is the cusp cone (@def:closed-cone) of $[\ell]$ in the sense of @rmk:hsd-toroidal and $C$ is one of its two positive cones (@not:reflection-groups-sign-convention).

For $y_0\in C$ and $t>0$ put $z_t=i t y_0$. Then $w(z_t)=u+i t y_0+\tfrac12t^2y_0^2\,v$, so $[w(z_t)]\to[v]$ in $\PP(T_\CC)$ as $t\to\infty$. The points $w(z_t)$ lie, for $t$ large, in a Siegel domain at $[\ell]$ and in one at $[\iota(\ell)]$, since $\operatorname{Im}z_t=t y_0\in C\subset C'$ and $(t y_0,w)\to\infty$ for $w$ in the interior of the cone; by [@BB66, Lemma 4.7; §4.8] they lie in the closure of a fundamental set for $\Gamma$, respectively for $\Gamma'$, and by [@BB66, Thm. 4.9(i); Prop. 4.10] the Satake topology agrees with the natural topology on that closure. Hence the images of $w(z_t)$ converge to the $0$-cusp $[\ell]$ in $\bbcpt{\bD(T)/\Gamma}$ and to the $0$-cusp $[\iota(\ell)]$ in $\bbcpt{\bD(T')/\Gamma'}$.

By [@Ste91, §4.1] the boundary components of $\bD(T)$ are the sets $F_I=\PP(I_\CC)\intersect\overline{\bD(T)}$ for the nonzero isotropic subspaces (@def:isotropic-subspace) $I\subset T_\RR$, and $F_I$ is a singleton when $\dim I=1$; by [@Ste91, §4.2] and [@AEGS25, Def. 2.9] the zero-dimensional boundary components of $\bD(T)/\Gamma$ are the $\Gamma$-orbits of primitive isotropic lines. The point $[v]$ lies in $\overline{\bD(T)}$ by the previous paragraph, so $F_\ell=\{[v]\}$: the $0$-cusp is the point that the line names. The lattice $\ell^{\perp T}/\ell$ has signature $(1,n-1)$, so it carries no positive $2$-plane at all; it is the cusp cone of the toroidal compactification (@def:toroidal-compactification) at $[\ell]$ (@rmk:hsd-toroidal), not a period domain, and in particular not the boundary component.

Finally, $\Phi$ is continuous and agrees with the inclusion on the dense open $\bD(T)/\Gamma$, so
$$\Phi([\ell])=\lim_{t\to\infty}\Phi([w(z_t)])=\lim_{t\to\infty}[w(z_t)]=[\iota(\ell)].$$
:::

::: {.proposition #prop:unpolarized-coble-k3-cusp-nondescend title="The degree-two cusp map does not factor through the unpolarized arithmetic quotient"}

Write $T=T_\Co=\langle2\rangle\oplus U(2)\oplus E_8(2)$ in the embedding of @lem:sequence_of_embeddings, and let $G=\Orth^+(T)$, $H=R_{\gent}\cap G$. Choose one component $D=\bD(T)$. The arithmetic morphism
$$
\overline{D/H}^{\mathrm{BB}}
\longrightarrow \overline{F_{\En,2}}^{\mathrm{BB}}
\longrightarrow \overline{F_{(2,2,0)}}^{\mathrm{BB}}
$$
of @cons:coble-embedding-extensions does not factor through the quotient map
$\overline{D/H}^{\mathrm{BB}}\to\overline{D/G}^{\mathrm{BB}}$.
In particular, the fixed period-lattice embedding does not define a map on zero-dimensional cusp orbits from the unpolarized arithmetic quotient to $F_{(2,2,0)}$. The analogous factorization with target $\overline{F_{\En,2}}^{\mathrm{BB}}$ does not exist either.

:::

::: {.proof}

Let $p,q$ be the isotropic basis of $U(2)$, with $(p,q)=2$, and let $r$ be the vector of $E_8(2)$ corresponding to a root $r_0\in E_8$, so $r^2=-4$. Put $b=q+r$. The reflection
$$
s_b(x)=x-2\frac{(x,b)}{(b,b)}b
=x+\frac{(x,b)}2 b
$$
is an integral isometry of $T$: all pairings in $T$ are even, and the reflection is its own inverse. Since $b^2=-4$, the real perpendicular $b^\perp$ has signature $(2,8)$; fixing an oriented positive plane there shows $s_b\in G$. Thus the primitive isotropic vectors
$$
p,\qquad p'=s_b(p)=p+q+r
$$
give the same $G$-orbit of primitive isotropic lines. Directly, $(p')^2=4-4=0$, and the coefficient of $p$ is one.

In $T_\En=U\oplus U(2)\oplus E_8(2)$, these vectors both have divisibility two: their pairings are even and their pairing with $q$ equals two. For $T_{\mathrm{dP}}=U\oplus U(2)\oplus E_8^{\oplus2}$, use the inclusion of [@AEGS25, Def. 2.3]: it sends $r$ to the anti-diagonal $(r_0,-r_0)$. The diagonal convention of @lem:sequence_of_embeddings is conjugate by negation in the second $E_8$ summand and has the same divisibilities. The root $r_0$ is primitive, since the square of a nontrivial integral multiple of a vector of the even lattice $E_8$ cannot be $-2$. Unimodularity gives an $x_0\in E_8$ with $(r_0,x_0)=1$. Consequently
$$
\operatorname{div}_{T_{\mathrm{dP}}}(p)=2,\qquad
\operatorname{div}_{T_{\mathrm{dP}}}(p')=1;
$$
the first equality follows from the orthogonal $U(2)$ summand, the second from the pairing with $x_0$ in the first $E_8$ summand. Both images are primitive because the inclusions are primitive ([@AEGS25, Lem. 2.4] and @lem:primitive_embedding_eta).

For each $h\in H$, choose $a\in\Stab_{\gent}(\delta)$ whose restriction to $T$ is $h$. By [@AEGS25, Lem. 2.8], choose an ambient isometry $\widetilde a\in\Stab_{\Gamma_\dP}(T_\En)$ restricting to $a$ on $T_\En$. Thus $\widetilde a(\iota v)=\iota(hv)$ for $v\in T$, so the displayed divisibilities are invariants of the $H$-orbits. This uses only existence of the individual ambient lifts, not a section of the restriction homomorphism. In particular the two $H$-cusps are distinct, with distinct images under the composite, by @lem:cusp-map-of-a-period-lattice-embedding and [@AEGS25, §3.1]. Their images are the $(18,0,0)_1$ and $(18,2,0)_1$ cusps respectively. By [@AEGS25, Lem. 3.2 and Fig. 4], the first line maps to Sterk cusp $2$. The second maps to one of cusps $3,4,5$: it has divisibility two in $T_\En$, excluding cusp $1$, and divisibility one in $T_{\mathrm{dP}}$, excluding cusp $2$. The quotient to $\overline{D/G}^{\mathrm{BB}}$ identifies the two $H$-cusps.

Let $\Psi\colon\overline{D/H}^{\mathrm{BB}}\to\bbcpt{\fttz}$ be the map induced by the period-lattice inclusion: the inverse of the restriction isomorphism $\Stab_{\gent}(\delta)\to R_{\gent}$, restricted to $H$, makes $\bD(T)/H\to\fentwo$ a morphism of arithmetic quotients, which extends to the Baily--Borel compactifications by @lem:locally_closed_embedding_BB, and [@AEGS25, Lem. 3.2] extends $\fentwo\to\fttz$. Let $q\colon\overline{D/H}^{\mathrm{BB}}\to\overline{D/G}^{\mathrm{BB}}$ be the quotient map, and suppose that $\Phi\colon\overline{D/G}^{\mathrm{BB}}\to\bbcpt{\fttz}$ were a morphism extending the map induced by the inclusion on $\bD(T)/G$. On the dense open $\bD(T)/H$ the morphisms $\Phi\circ q$ and $\Psi$ agree, both being induced by the period-lattice inclusion; $\bbcpt{\fttz}$ is separated, a Baily--Borel compactification being projective [@BB66], so $\Phi\circ q=\Psi$ on all of $\overline{D/H}^{\mathrm{BB}}$. But $q$ identifies the two $H$-cusps $[\ZZ p]$ and $[\ZZ p']$, since $p'=s_b(p)$ with $s_b\in G$, while $\Psi$ carries them to the two distinct cusps $(18,0,0)_1$ and $(18,2,0)_1$ displayed above. This is a contradiction, so no such $\Phi$ exists and neither morphism of the statement factors through $\overline{D/G}^{\mathrm{BB}}$. The argument refutes the descent of the cusp map; it neither asserts nor needs the nonexistence of a homomorphism $G\to\Gamma_\dP$, and it does not infer one from a morphism of compactifications.

:::

::: {.remark}

This obstruction is independent of the number of $H$-orbits and of the computation of the geometric monodromy group. The unpolarized arithmetic quotient and the quotient by $H$ have different cusp correspondences. In particular the degree-two map cannot be used as a morphism out of the unpolarized arithmetic quotient merely by identifying all of its source zero-cusps. A geometric statement about either moduli stack still requires its actual period map and monodromy.

:::

::: {.proposition #prop:coble-k3-cusp-descent-group title="The largest arithmetic subgroup admitting the degree-two K3 cusp map"}

Retain $T,G,H,D,p,q$ of @prop:unpolarized-coble-k3-cusp-nondescend. Write $\iota:T\injects T_{\mathrm{dP}}$ for the composite embedding of @lem:sequence_of_embeddings, and let $\rho$ be the discriminant representation of $T$ (@def:discriminant-rep). For a primitive isotropic line $\ell=\ZZ v$ of $T$ put
$$
d(\ell)=\operatorname{div}_{T_{\mathrm{dP}}}(\iota v),
\qquad c(\ell)=[v/2]\in A_T.
$$
These are independent of the choice of primitive generator. Then
$$
d(\ell)=2 \quad\Longleftrightarrow\quad
c(\ell)\in \{[p/2],[q/2]\},
$$
and the following subgroups of $G$ coincide:
$$
\begin{aligned}
H
&=\operatorname{Stab}_G(d)\\
&=\{g\in G:\rho(g)\{[p/2],[q/2]\}=\{[p/2],[q/2]\}\}\\
&=\operatorname{im}\bigl(\operatorname{Stab}_{\Orth^+(T_{\mathrm{dP}})}
                 (\iota T)\longrightarrow G\bigr).
\end{aligned}
$$
Here $\operatorname{Stab}_G(d)$ consists of the isometries preserving $d$ on every primitive isotropic line, and the last map is restriction along $\iota$.

For an arithmetic subgroup $J\leq G$, the assignment $\ell\mapsto[\iota\ell]$ to the two zero-cusps of $F_{(2,2,0)}$ is constant on $J$-orbits if and only if $J\leq H$. Equivalently, $H$ is the largest subgroup admitting this assignment, and the fixed embedding induces the corresponding arithmetic Baily--Borel morphism for every arithmetic $J\leq H$.

:::

::: {.proof}

Write $v=mh+ap+bq+y$ with $m,a,b\in\ZZ$ and $y\in E_8(2)$, and denote by $y_0$ the same vector in $E_8$. Isotropy gives
$$
m^2+2ab+y_0^2=0.
$$
Since $E_8$ is even, $m$ is even. In the embedding of [@AEGS25, Def. 2.3] and @lem:primitive_embedding_eta, the vector $\iota v$ has components $(m(e+f),ap+bq,y_0,-y_0)$. Its pairings with the two hyperbolic summands generate the ideal $(m,2a,2b)$; its pairings with the two $E_8$ summands are even exactly when $y_0\in 2E_8$, by unimodularity. So the divisibility of $\iota v$ is the generator of $(m,2a,2b,\operatorname{content}(y_0))$, where $\operatorname{content}(y_0)$ is the gcd of the coordinates in an $E_8$ basis. That generator is $1$ or $2$. It has no odd prime divisor: an odd $p$ dividing $m$, $2a$, $2b$ and $\operatorname{content}(y_0)$ divides $m,a,b$ and every coordinate of $y_0$, hence divides $v$, contrary to primitivity. And $4$ does not divide it: if $a$ is odd then $2a$ has exact $2$-adic valuation one, and the same holds for $b$; while if $a$ and $b$ are both even then $\operatorname{content}(y_0)$ is odd, since otherwise $2$ would divide $m,a,b,y_0$ and hence $v$. Thus $d(\ell)=2$ exactly when $y_0\in2E_8$: if $y_0\in2E_8$ then $\operatorname{content}(y_0)$ is even, so $a$ or $b$ is odd and the generator is even, hence $2$; conversely a generator $2$ forces $\operatorname{content}(y_0)$ even, that is, $y_0\in 2E_8$.

If $y_0\in 2E_8$, the isotropy equation modulo $4$ gives $ab\equiv0\pmod2$. At least one of $a,b$ is odd, by primitivity and the evenness of $m,y_0$. Exactly one is therefore odd. Hence $[v/2]$ equals $[p/2]$ or $[q/2]$. The converse follows by reading the $E_8(2)$ component of either class, which is zero.

If $g$ preserves $d$, apply the equivalence to the two lines $\ZZ p,\ZZ q$. Equivariance of $c$ and invertibility of $\rho(g)$ imply that $\rho(g)$ permutes their two classes. Conversely, any permutation of that pair preserves membership in the pair for every class, so preserves $d$. The two classes span $A_{U(2)}$, and are its only nonzero isotropic classes. Their setwise stabilizer in $\Orth(q_T)$ is therefore the stabilizer of $A_{U(2)}$. By @prop:coble-cong-point-stabilizer(1), the preimage of this stabilizer in $\Orth(T)$ is $R_{\gent}$; intersecting with $G$ proves the first three equalities.

An isometry of $T_{\mathrm{dP}}$ preserving $\iota T$ restricts to an isometry preserving $d$. If it is positive, its restriction is positive: the two components of the period domain of $T$ lie in the corresponding two components of that of $T_{\mathrm{dP}}$. Its restriction belongs to $H$. Conversely every $g\in H$ extends first to an element of $\gent$ fixing $\delta$, by the definition of the restricted stabilizer, and then to an isometry of $T_{\mathrm{dP}}$ preserving $T_\En$, by [@AEGS25, Lem. 2.8]. This extension preserves $\iota T$ and is positive because it sends a period in $D$ to a period in $D$. It is chosen separately for each $g$: it is not unique and no uniqueness is available or used, since $M/T_\En$ has rank eight, so the last equality is asserted for restrictions of actual elements and not through a homomorphic section. This proves the last equality.

By [@AEGS25, §3.1], two primitive isotropic lines of $T_{\mathrm{dP}}$ determine the same zero-cusp precisely when their divisibilities agree. Thus the cusp assignment on $J$-orbits exists exactly when $J$ preserves $d$, equivalently $J\leq H$. In that case the Baily--Borel quotient morphism $\overline{D/J}^{\mathrm{BB}}\to\overline{D/H}^{\mathrm{BB}}$ followed by @cons:coble-embedding-extensions gives the asserted extension. This argument concerns arithmetic groups and requires no identification with geometric monodromy.

:::

::: {.theorem #thm:coble-k3-cusp-target-images title="The four $0$-cusps over $\fttz$: one at $(18,0,0)_1$ and three at $(18,2,0)_1$"}

Retain $T=T_\Co$, $M=T_{\mathrm{dP}}$, the primitive embedding $\iota\colon T\injects M$, $G=\Orth^+(T)$ and $H=R_{\gent}\cap G$ of @prop:coble-k3-cusp-descent-group, and for a primitive isotropic line $\ell=\bZ v$ the invariants $c(\ell)=[v/2]\in A_T$ and $d(\ell)=\divisibility_{T_{\mathrm{dP}}}(\iota v)$ of that proposition. Write $A^0=[h/2]^{\perp}=A_{U(2)}\oplus A_{E_8(2)}$, with $u_1=[p/2]$ and $u_2=[q/2]$ the two nonzero isotropic classes of $A_{U(2)}$, $u_3=[(p+q)/2]$ its nonsingular class, and $E_0$, $E_1$ the $135$ nonzero singular and the $120$ nonsingular classes of $A_{E_8(2)}$.

1. **(The four $H$-orbits, integrally classified.)** $H$ has exactly four orbits on the primitive isotropic lines of $T$. The class map $\ell\mapsto c(\ell)$ identifies them with the orbits of $P=\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ on the $527$ nonzero isotropic classes $\mathcal C$ of $A^0$, and these are the four types of classes
$$
\begin{aligned}
(\text{nonzero singular},0) &= \theset{u_1,u_2} &&(2\text{ classes}),\\
(0,\text{nonzero singular}) &= \theset{(0,e):e\in E_0} &&(135\text{ classes}),\\
(\text{nonzero singular},\text{nonzero singular}) &= \theset{(u,e):u\in\theset{u_1,u_2},\ e\in E_0} &&(270\text{ classes}),\\
(\text{nonsingular},\text{nonsingular}) &= \theset{(u_3,e'):e'\in E_1} &&(120\text{ classes}).
\end{aligned}
$$
The cardinalities $2$, $135$, $270$, $120$ are those of the four $P$-orbits, that is, the numbers of classes; the corresponding $H$-orbits of lines are the full preimages of these sets, one $\widetilde\Orth^+$-fibre over each class (@lem:o2-line-classmap(3)).
2. **(Primitivity, and functoriality of the cusp map.)** $\iota v$ is primitive in $M$ for every primitive isotropic $v$ of $T$, so $\bZ\iota v$ is a primitive isotropic line and names a $0$-cusp of $\bbcpt{\fttz}$ (@lem:cusp-map-of-a-period-lattice-embedding(1)). Every $h\in H$ lifts to the element $\varphi(h)\in\gent$ with $\varphi(h)(\eta v)=\eta(hv)$ for the inclusion $\eta\colon T\injects\ten$, constructed below from the restriction isomorphism $\Stab_{\gent}(\delta)\iso R_{\gent}$, and the resulting morphism $\bD(T)/H\to\fentwo$, extended to the Baily--Borel compactifications, carries the $0$-cusp $[\ell]$ to $[\eta\ell]$ (@lem:cusp-map-of-a-period-lattice-embedding(2)); composing with $\fentwo\to\fttz$ [@AEGS25, Lem. 3.2] gives the cusp of $\bbcpt{\fttz}$ that $\iota\ell$ names. Hence the image cusp depends only on the $H$-orbit of $\ell$.
3. **(The target images, per orbit and per Sterk label.)** The invariant $d$ is constant on $H$-orbits and equals $2$ exactly on the first type of (1); on the other three types it is $1$. So exactly one $H$-orbit --- the one over the two-class type $\theset{u_1,u_2}$ --- has image the $(18,0,0)_1$ cusp of $\bbcpt{\fttz}$, whose boundary lattice is $U\oplus E_8^2$, and the other three have image the $(18,2,0)_1$ cusp, whose boundary lattice is $U(2)\oplus E_8^2$ [@AEGS25, §3.1]. Each of the four orbits has an explicit representative: in the marking of [@Ste91, (4.2.3)] the vectors $e'$, $e'+f'+\omega$, $e'+2f'+\alpha$ and $2e+2f+\alpha$, with $\omega^2=-4$ and $\alpha^2=-8$ in $E_8(2)$, have equal $e,f$ coefficients and so lie in $T=\delta^{\perp\ten}$; the first three are primitive because a $U(2)$ coordinate is $1$, and the fourth is primitive because its $h=e+f$ coordinate is $2$ and $\alpha\notin 2E_8(2)$. Indeed, if $z\in 2E_8(2)$ then $z=2w$ with $w\in E_8(2)$ and $z^2=4w^2\in16\ZZ$, since $E_8$ is even. Thus neither $\alpha^2=-8$ nor $\omega^2=-4$ is possible for a vector in $2E_8(2)$; and their divided classes $[v/2]\in A_T$ are of the four types of (1), respectively of sizes $2$, $120$, $270$ and $135$. By [@Ste91, Prop. 4.2.3 and Rem. 4.2.4] these four vectors are pairwise inequivalent modulo $\gent$, so their $0$-cusps of $\fentwo$ are four distinct ones, namely Sterk's cusps $2$, $3$, $4$ and $5$ in that order (@ex:sterk-isotropic-divisibilities). The map on $0$-cusps of $\fentwo\to\fttz$ is read off the divisibilities [@AEGS25, Lem. 3.2]. Among these four representatives, $d=2$ holds only for $e'$, by @prop:coble-k3-cusp-descent-group; Sterk cusp $1$ is represented by $e$ in the unscaled $U$ summand and has divisibility $1$ in $M$. Hence the orbit of $e'$ is the one over the two-class type, with image $(18,0,0)_1$, and the orbits of $e'+f'+\omega$, $e'+2f'+\alpha$ and $2e+2f+\alpha$ are the orbits over the class types of sizes $120$, $270$ and $135$, with image $(18,2,0)_1$, and are Sterk's cusps $3$, $4$ and $5$ respectively: exactly one $H$-orbit over each Sterk label $2$, $3$, $4$, $5$, with no chamber and no monodromy used.
4. **(The group hypothesis, and the full quotient.)** The assignment of (3) --- the map $\ell\mapsto[\iota\ell]$ on orbits --- is available for $H$ and for every arithmetic subgroup of $H$, and for no larger arithmetic subgroup of $G$ (@prop:coble-k3-cusp-descent-group). The numbers of cusps over the two images are not inherited by a proper subgroup: a proper subgroup can split an $H$-orbit, and for $\ker\rho\cap\Orth^+(T)$ it does, giving $527$ cusps, of which $2$ lie over $(18,0,0)_1$ and $525$ over $(18,2,0)_1$, its orbits being the fibres of $\ell$ (@lem:o2-line-classmap(3)); the one-versus-three distribution of (3) is the count for $H$. No such assignment exists on the orbits of $G$ itself: for the full positive group it is not well defined, and no morphism of $\overline{\bD(T)/G}^{\mathrm{BB}}\to\bbcpt{\fttz}$ extends the period-lattice inclusion (@prop:unpolarized-coble-k3-cusp-nondescend).
:::

::: {.proof}

*The class map and the four orbits.* $H=R_{\gent}\cap\Orth^+(T)$ contains $\widetilde\Orth^+(T)=\ker\rho\cap\Orth^+(T)$, because $\ker\rho\subseteq R_{\gent}$ (@prop:gamma-co-images(3)). By @lem:o2-line-classmap the assignment $\ell\mapsto[\ell/2]=[v/2]$ is well defined on primitive isotropic lines, is nonzero and isotropic, takes values in $\mathcal C$, is $\Orth(T)$-equivariant, and its fibres are single $\widetilde\Orth^+$-orbits; by @thm:o2-lines(1) with $\Gamma=H$ it therefore induces a bijection between the $H$-orbits of primitive isotropic lines and the orbits of $\rho(H)$ on $\mathcal C$. That $\rho(H)=P$ is the sign correction: $\rho(R_{\gent})=P$ (@prop:gamma-co-images(3)), and for $g\in R_{\gent}$ the reflection $s_\zeta$ in a primitive vector $\zeta$ of square $2$ lies in $\ker\rho\subseteq R_{\gent}$ and outside $\Orth^+(T)$ (@prop:gamma-co-reflective-set(2)), so $g$ or $gs_\zeta$ lies in $H$ and has the same image as $g$.

*The four types.* On $A_{U(2)}$ the three nonzero classes have $q(u_1)=q(u_2)=0$ and $q(u_3)=1$; on $A_{E_8(2)}$ the $135$ nonzero classes of value $0$ form one $\Orth(q_{E_8(2)})$-orbit and the $120$ of value $1$ form one (@lem:coble-discriminant-blocks(2), by Witt's extension theorem applied to the quadratic space $(A^0,q)$ over $\mathbf F_2$, whose polar form is nondegenerate because $A^0$ is an orthogonal summand of the nondegenerate discriminant form of $T_\Co$); and $P$ acts on the two blocks through the two factors (@lem:coble-discriminant-blocks(4)). Both blocks take their $q$-values in $\theset{0,1}\subset\tfrac12\bZ/2\bZ$, so an isotropic class of $A^0=A_{U(2)}\perp A_{E_8(2)}$ is one whose two values are equal, since $q=q_{U(2)}+q_{E_8(2)}$ on an orthogonal sum; these are exactly the four displayed types, and the $P$-orbits are the four displayed sets, of the four stated sizes, whose sum is $2+135+270+120=527$. This is @prop:coble-cong-point-stabilizer(2), read in the two block coordinates. The $527$ classes lie in $A^0$: writing $k=[h/2]$, one has $q_T(k+a)=\tfrac12+q_{A^0}(a)\neq0$ for $a\in A^0$, since $q_{A^0}$ takes only the values $0$ and $1$, so no isotropic class of $A_T$ involves $k$ (@lem:coble-discriminant-blocks(3)), and $\abs{\mathcal C}=527$ is @lem:isotropic-classes-lift(2). The record `computations/reports/coble_771-target-cusps-run.txt` reproduces the class count $527$, the four cardinalities and one divisibility value at each type exactly; it is a check of the numbers of this proof, not a substitute for it.

*Primitivity.* A primitive vector of $T$ stays primitive in $M$: if $v=kw$ with $w\in M$ and $k\geq2$, then $k[w]=[v]=0$ in the torsion-free quotient $M/\iota T$, so $w\in\iota T$, contrary to primitivity of $v$. The inclusion $\iota$ is primitive (@lem:primitive_embedding_eta and [@AEGS25, Lem. 2.4]). Hence $\bZ\iota v$ is a primitive isotropic line of $M$ and names a $0$-cusp of $\bbcpt{\fttz}$, and its boundary lattice is computed from $\divisibility_{T_{\mathrm{dP}}}$ as in [@AEGS25, §3.1].

*The map for $H$, and the restriction isomorphism.* Restriction is an isomorphism $\Stab_{\gent}(\delta)\to R_{\gent}$: it is injective because an isometry of $\ten$ fixing $\delta$ and acting trivially on $\delta^{\perp\ten}=T$ is the identity on $\ten\tensor_\ZZ\QQ$, and it is onto $R_{\gent}$ because $R_{\gent}$ is by definition the image of that stabilizer (@def:gamma-co-groups, @prop:gamma-co-images(3)). Let $\psi\colon R_{\gent}\to\Stab_{\gent}(\delta)$ be the inverse isomorphism and put $\varphi\definedas\psi|_H$, a homomorphism $H\to\gent$ with $\varphi(h)(\eta v)=\eta(hv)$ for $v\in T$, where $\eta\colon T\injects\ten$ denotes the first inclusion and $\iota$ the composite into $M$. If an oriented positive plane $P$ represents a point of the chosen component $\bD(T)$, then $hP$ belongs to that same component, since $h\in\Orth^+(T)$. The images of $P$ and $hP$ under $\eta$ lie in the same component of the Enriques period domain, and $\varphi(h)$ carries the first to the second. Hence $\varphi(h)\in\Orth^+(\ten)$ and $\varphi(h)$ preserves the image of $\bD(T)$. Thus $\eta$ is $H$-equivariant along the homomorphism $\varphi$, the map $\bD(T)/H\to\fentwo$ is a morphism of arithmetic quotients, and it extends to the Baily--Borel compactifications by @lem:locally_closed_embedding_BB; by @lem:cusp-map-of-a-period-lattice-embedding(2) that extension carries $[\ell]$ to $[\eta\ell]$, so the image depends only on the $H$-orbit. Composing with the published extension $\fentwo\to\fttz$ of [@AEGS25, Lem. 3.2] gives the degree-two map of @cons:coble-embedding-extensions restricted to $H$, and for an arithmetic subgroup $J\leq H$ the composite with the finite quotient map $\overline{\bD(T)/J}^{\mathrm{BB}}\to\overline{\bD(T)/H}^{\mathrm{BB}}$ gives the map for $J$.

No homomorphic choice of ambient lifts is required. The restriction from the positive ambient stabilizer of $\iota T$ has image $H$ by @prop:coble-k3-cusp-descent-group; its surjection onto $H$ need not be inverted in this argument. $\rank M=20$ and $\rank\ten=12$, so $M/\ten$ has rank eight and is not finite; and the negated swap $(x,y)\mapsto(-y,-x)$ of the two $E_8$ summands of $M$ fixes the anti-diagonal pointwise, negates the diagonal, fixes both hyperbolic summands, and is an integral positive isometry of $M$ acting trivially on $\ten$ --- a nonidentity ambient lift of the identity, so restriction to $\ten$ is not injective on $\Stab_{\Orth(M)}(\ten)$. What is used instead is the isomorphism $\Stab_{\gent}(\delta)\iso R_{\gent}$, whose inverse is a genuine homomorphism: per-element lifts into $\Orth(M)$ exist (@prop:coble-k3-cusp-descent-group). The nonidentity element of the restriction kernel proves nonuniqueness of ambient lifts, not nonsplitting of the surjection onto its image. The existence of a group-theoretic section of that surjection is not asserted or needed.

*The divisibility, and the target cusp.* By @prop:coble-k3-cusp-descent-group, $d(\ell)=2$ holds exactly for $c(\ell)\in\theset{u_1,u_2}$, which is the first type of (1); the other three types have $d=1$. By [@AEGS25, §3.1] the $0$-cusps of $\bbcpt{\fttz}$ are the primitive isotropic lines modulo $\Gamma_\dP$, there are two of them, they are distinguished by $\divisibility_{T_{\mathrm{dP}}}\in\theset{1,2}$, and the boundary lattices are $e^{\perp}/e\cong U\oplus E_8^2=(18,0,0)_1$ when the divisibility is $2$ and $U(2)\oplus E_8^2=(18,2,0)_1$ when it is $1$. So the first type alone has image $(18,0,0)_1$ and the other three have image $(18,2,0)_1$.

*The Sterk labels.* They are settled in (3): the four printed representatives of [@Ste91, (4.2.3)] are inequivalent modulo $\gent$ [@Ste91, Prop. 4.2.3 and Rem. 4.2.4], their divided classes separate the four types of (1), and the target divisibility of [@AEGS25, Lem. 3.2 and its proof] separates $(18,0,0)_1$ from $(18,2,0)_1$. Every one of Sterk's cusps $2$ to $5$ therefore carries exactly one $H$-orbit. An earlier form of this proof obtained only the weaker conclusion that the three divisibility-one orbits are among cusps $3,4,5$, from the exclusion of cusps $1$ and $2$; the representatives rule out that remaining ambiguity without a chamber, a monodromy group or an intersection-theoretic input.

*The full quotient.* For $G=\Orth^+(T)$ itself the assignment is not well defined: the reflection $s_b$ in $b=q+r$, $r$ a root of $E_8(2)$, lies in $G$ and carries $p$ to $p+q+r$, and the two images have divisibility $2$ and $1$ in $M$ and hence distinct target cusps (@prop:unpolarized-coble-k3-cusp-nondescend). Accordingly no morphism $\overline{\bD(T)/G}^{\mathrm{BB}}\to\bbcpt{\fttz}$ extends the period-lattice inclusion on $\bD(T)/G$: such a morphism, precomposed with $q\colon\overline{\bD(T)/H}^{\mathrm{BB}}\to\overline{\bD(T)/G}^{\mathrm{BB}}$, would agree with the $H$-map of the paragraph above on the dense open $\bD(T)/H$ and hence, the target being separated, on all of $\overline{\bD(T)/H}^{\mathrm{BB}}$; but $q$ identifies the two $H$-cusps $\bZ p$ and $\bZ(p+q+r)$, which that map carries to the distinct cusps $(18,0,0)_1$ and $(18,2,0)_1$. This is the non-descent of @prop:unpolarized-coble-k3-cusp-nondescend. It refutes the cusp map out of the full quotient; it does not assert the nonexistence of a homomorphism $G\to\Gamma_\dP$, which no step of the argument uses. In particular no extension whose zero-dimensional cusps all have image $(18,0,0)_1$ exists.
:::

::: {.remark #rmk:coble-k3-cusp-target-images title="What the one-versus-three count answers, and what it does not"}

The count is arithmetic and complete for the groups it names. For $H=R_{\gent}\cap\Orth^+(T_\Co)$ the four $0$-cusps of $\bD(T_\Co)/H$ are integrally classified by @thm:coble-k3-cusp-target-images(1), and exactly one of them lies over $(18,0,0)_1$ and three over $(18,2,0)_1$; that distribution is the count for $H$ and is not asserted for a proper subgroup, which can split the four orbits (as $\ker\rho\cap\Orth^+(T_\Co)$ does, with $527$ cusps). For $G=\Orth^+(T_\Co)$ no cusp assignment exists at all: the statement that the Coble cusps correspond to $U\oplus E_8^2$ is true of exactly one of the four arithmetic cusps of $H$, and for the full quotient it is not a statement about cusps, because no cusp map to $\fttz$ exists. The statement that one lies over $(18,0,0)_1$ and three over $(18,2,0)_1$ is the form that holds, and it is a statement about $H$; which of Sterk's four cusps each of the four is, is @thm:coble-k3-cusp-target-images(3). Nothing here identifies $H$ with the monodromy group $\Gamma_{\Co,2}$ of @def:gamma-co-groups(5) --- that is a separate statement about the stack, used nowhere in this theorem --- and nothing here identifies a cusp with a chamber or asserts a KSBA conclusion.
:::

::: {.proposition #prop:coble-boundary-modular-cover-degrees title="The degrees and cusp widths of the seven degree-two boundary curves"}

Retain $G=\Orth^+(T_\Co)$ and $H=R_{\gent}\cap G$ of @prop:coble-k3-cusp-descent-group. For a primitive isotropic plane $I$ of $T_\Co$, write
$$
\Lambda_I=\operatorname{im}\bigl(\operatorname{Stab}_H(I)\longrightarrow\operatorname{GL}(I)\bigr).
$$
Choose an oriented basis of $I$ compatible with the period component, so that $\operatorname{SL}(I)=\operatorname{SL}_2(\ZZ)$. The compactified modular curve of this boundary component is denoted by $X(\Lambda_I)$; the full modular curve is $X(1)=X(\operatorname{SL}_2(\ZZ))$. Put
$$
\Gamma(2)=\ker(\operatorname{SL}_2(\ZZ)\to\operatorname{SL}_2(\mathbf F_2)),
\qquad
\Gamma_0(2)=\{A\in\operatorname{SL}_2(\ZZ):A_{21}\equiv0\pmod2\}.
$$
The seven planes, indexed by the increasing marked-space orbit sizes of @thm:coble-integral-marked-flag-incidence(3), have the following boundary groups up to an oriented integral change of basis. The degrees are those of $X(\Lambda_I)\to X(1)$ induced on the normalized closures of the one-dimensional Baily--Borel strata by $\overline{D/H}^{\mathrm{BB}}\to\overline{D/G}^{\mathrm{BB}}$. The numbers in the final column are the ramification indices over the zero-cusp of $X(1)$, labelled by the source zero-cusps using their Sterk images.

| Plane index | Marked-space orbit size | $\Lambda_I$ | Degree | Sterk label : ramification index |
|---:|---:|:---|---:|:---|
| 0 | 768 | $\Gamma(2)$ | 6 | $2:2,\ 4:2,\ 5:2$ |
| 1 | 1120 | $\operatorname{SL}_2(\ZZ)$ | 1 | $5:1$ |
| 2 | 2688 | $\Gamma_0(2)$ | 3 | $5:1,\ 3:2$ |
| 3 | 3360 | $\operatorname{SL}_2(\ZZ)$ | 1 | $5:1$ |
| 4 | 8064 | $\Gamma_0(2)$ | 3 | $5:1,\ 3:2$ |
| 5 | 24576 | $\Gamma_0(2)$ | 3 | $3:1,\ 4:2$ |
| 6 | 26880 | $\Gamma_0(2)$ | 3 | $5:1,\ 4:2$ |

The full parabolic indices $[\operatorname{Stab}_G(I):\operatorname{Stab}_H(I)]$ are instead the marked-space orbit sizes in the second column.

:::

::: {.proof}

*The integral action on a boundary plane.* By @thm:plane-transitivity-tco, the underlying unscaled lattice is $B=U_1\perp U_2\perp K_0$, $K_0=\langle-1\rangle^7$, and one may transport $I$ to $I_0=\ZZ e_1+\ZZ e_2$ with the dual isotropic basis $f_1,f_2$. Transport the distinguished discriminant marking along this same isometry. In this split model each $A\in\operatorname{GL}_2(\ZZ)$ has the integral Levi extension $A\oplus A^{-t}\oplus\operatorname{id}_{K_0}$. The sign of the determinant on $I$ is the sign of the action on the two period components: for every oriented positive real two-plane $V$, the pairing map $V\to I_\RR^*$ is invertible since $I_\RR^\perp$ contains no positive vector. Its orientation sign distinguishes the two components, and under an isometry stabilizing $I$ it changes by the sign of the determinant on $I$. Consequently the positive full stabilizer induces precisely $\operatorname{SL}(I)$. The Levi extensions of the matrices congruent to the identity modulo two act trivially on $B/2B=A_{T_\Co}$, hence belong to $H$ by @prop:gamma-co-images(3). Thus $\Gamma(2)\leq\Lambda_I\leq\operatorname{SL}(I)$.

The rational boundary component is one of the two half-planes in $\PP(I_\CC)\setminus\PP(I_\RR)$; the action there factors through the projective action of the stabilizer on $I$ [@AEGS25, Def. 2.9, printed p. 588; @Ste91, §4.1]. Its quotient is the open modular curve. Compactifying it adds the orbits of rational lines in $I_\QQ$. The map from this compactified curve to the Baily--Borel closure is an isomorphism over the open stratum and identifies only cusps as prescribed by the integral incidence relation; this is the normalization of that closure. The finite-index quotient maps are induced by the identity on the half-plane and extend at the rational boundary points. In particular the curve degree is $[\operatorname{SL}(I):\Lambda_I]$ because $-\operatorname{id}_I\in\Gamma(2)$ and the generic projective stabilizer is trivial.

*The action on the three nonzero classes.* Let $J=I/2I\subset B/2B$ (equivalently, the subgroup of half-vector classes in $A_{T_\Co}$), and let $S_I$ be the reduction of $\Lambda_I$ in $\operatorname{SL}(J)\cong S_3$. The group $\Gamma(2)$ is transitive on the primitive lines with a given nonzero class in $J$: given primitive columns of the same parity, complete each to a determinant-one integral matrix and adjust the second columns by multiples of the first so their reductions agree. The quotient of the two matrices is then in $\Gamma(2)$. It follows that $\Lambda_I$ is the full inverse image of $S_I$, and its cusp set is the set of $S_I$-orbits on $J\setminus\{0\}$. These are precisely the integral flag orbits over $I$ for $H$. Their distinct endpoint labels and counts are @thm:coble-integral-marked-flag-incidence(3), with the positive-group comparison of @thm:o2-positive-parabolic-families(1). In particular three flags imply $S_I=1$, and two imply $S_I$ is an order-two stabilizer of one of the three classes.

*The one-flag case.* It remains to distinguish $S_I=S_3$ from a cyclic group of order three when there is just one flag. Write $W=A_{U(2)}$ for the distinguished nondegenerate hyperbolic discriminant plane, transported with $I$; its complement in the characteristic perpendicular is $A_{E_8(2)}$ (@prop:coble-cong-point-stabilizer(1)). In a one-flag case all three nonzero elements of $J$ are in the same orbit under the block stabilizer of $W$. Their projections to $W$ must all be zero: a rank-one projection would have both a zero and nonzero image among them, and a rank-two projection would have the two isotropic and the one anisotropic nonzero images of $W$. Each distinction is invariant under the block stabilizer. Hence $J\perp W$.

Now use the split model above and put $J=I_0/2I_0$. For the reduction of the unscaled pairing, $J^\perp=J\oplus(K_0/2K_0)$. Since the discriminant quadratic form is integral on $W$, its projection to $K_0/2K_0$ lies in the even-coordinate-sum hyperplane $V_0$. This hyperplane is nondegenerate for the reduced bilinear pairing: its perpendicular in the seven-dimensional coordinate space is the all-ones line, not contained in $V_0$. The projection $W\to V_0$ is injective since $W\cap J=0$ by nondegeneracy of $W$ and $W\perp J$. Thus $W$ is the graph of a linear map from a two-space $W_0\subset V_0$ to $J$.

For $z\in K_0$ of even square, the integral Eichler transvection $E_{e_i,z}$ fixes $I_0$ pointwise and acts on $J^\perp$ modulo two by
$$
x\longmapsto x-(x,z)_B e_i .
$$
This follows from the formula of @thm:coble-plane-stabilizer-image(2); integrality holds because $z^2/2\in\ZZ$. Each linear functional on $W_0$ is a pairing with an element of $V_0$ by nondegeneracy of $V_0$, and each such element has an integral lift of even square in $K_0$. Choose the two functionals to cancel the two graph coordinates. The product of the corresponding transvections therefore moves $W$ onto $W_0$ while fixing $I_0$ pointwise. Every Levi extension of $A\in\operatorname{SL}_2(\ZZ)$ fixes $W_0$ modulo two. Conjugating these extensions back by this product yields integral positive isometries preserving $W$ and $I_0$, inducing all of $\operatorname{SL}(I_0)$. They belong to $H$ by @prop:coble-cong-point-stabilizer(1). This excludes the cyclic order-three alternative. The three cases give the respective groups $\Gamma(2)$, a conjugate of $\Gamma_0(2)$, and the full modular group.

*Widths and labels.* At the rational line represented by a primitive column, choose a determinant-one matrix taking the first basis vector to that column. In the corresponding half-plane coordinate, the cusp stabilizer of the full group acts by integer translations and the least positive translation in the subgroup gives the ramification index, since the two local parameters are $\exp(2\pi i\tau/w)$ and $\exp(2\pi i\tau)$ for width $w$. Because $\Gamma(2)\leq\Lambda_I$, $w\in\{1,2\}$. Reduction of translation by one is the transposition of the other two nonzero classes fixing the given class. Thus in the trivial-image case all three widths are two; in the order-two case the fixed class has width one and the orbit of size two has width two; in the full-image case the width is one.

To identify the fixed classes in the order-two cases, use the complete orbit record computations/reports/coble_834_835_orbit_fibres_run.txt of @thm:coble-integral-marked-flag-incidence(3), not merely its count of edges. With $Q=\Orth(q_{T_\Co})$, $P=\operatorname{Stab}_Q(W)$, and $Q_I,Q_f$ the finite images of the full plane and incident flag stabilizers, one has $[Q_I:Q_f]=3$ by the integral Levi action and @thm:coble-integral-marked-flag-incidence(1). The size of the orbit of a flag under the marked plane stabilizer on its three classes is
$$
\frac{3\,(\text{flag marked-space orbit size})}
     {\text{plane marked-space orbit size}} .
$$
Indeed the numerator and denominator use the orbit sizes of $Q_f$ and $Q_I$ on the same $Q/P$ with stabilizers $Q_f\cap Q'$ and $Q_I\cap Q'$, for the conjugate $Q'$ of $P$ at that marked space. The displayed ratio is $[Q_I\cap Q':Q_f\cap Q']$. These are actual reduced integral stabilizers; the positive restriction has the same discriminant images by @thm:o2-positive-parabolic-families(1). The kernel of reduction on $\operatorname{Stab}_G(I)$ is contained in $\operatorname{Stab}_H(I)$, so the full parabolic index is $[Q_I:Q_I\cap Q']$, the marked-space orbit size of the plane.

Similarly the marked-space orbit size at a line is its $P$-orbit size among the nonzero isotropic classes multiplied by $|Q_\ell|/|P|=67456/527=128$, by orbit--stabilizer on the two corresponding double-coset actions. Hence the increasing line indices $0,1,2,3$ have Sterk labels $2,3,5,4$ by @thm:orbit-per-cusp. In the exact record the singleton and two-element class orbits for plane indices $2,4,5,6$ have flag marked-space sizes respectively $(896,1792)$, $(2688,5376)$, $(8192,16384)$ and $(8960,17920)$. Combining these with the endpoint indices in the record gives the table. The degrees follow from the subgroup indices $6,3,1$ in $\operatorname{SL}_2(\mathbf F_2)$. The degree sums over the cusp agree with the stated widths in every row.

:::

::: {.theorem #thm:coble-zero-cusp-sterk-two title="Which cusp of $\fentwo$ carries the Coble $0$-cusp: cusps $2$--$5$ for the boundary lattice, cusp $2$ for the chamber"}

Let $\delta = e-f$, $T_\Co = \delta^{\perp\ten}$, $R_{\gent}$ the image of $\Stab_{\gent}(\delta)$ in $\Orth(T_\Co)$ (@prop:gamma-co-images(3)) and $F_{\Co,2} = \bD(T_\Co)/\Gamma_{\Co,2}$ with $\Gamma_{\Co,2}$ the monodromy group (@def:transport-and-monodromy) of the family of @def:coble-family-degree-two (@def:gamma-co-groups), and let $\eta_1,\dots,\eta_5$ be Sterk's five cusp vectors in $\ten = U\oplus U(2)\oplus E_8(2)$, that is the vectors the lattice database returns as `Sterk.selected_isotropic_vectors()` [@Ste91, (4.2.2)--(4.2.3), printed p. 16], whose coordinates and divisibilities are tabulated in @ex:sterk-isotropic-divisibilities.
Then:

1. **Cusp $1$ carries no Coble $0$-cusp.** The pairing $(\eta_1,\delta)=-1$ gives $\eta_1$ divisibility one in $\ten$. Divisibility is constant on its orbit, and every primitive isotropic vector in $\eta(T_\Co)$ has divisibility two in $\ten$ (@prop:cusp-map-not-onto).
2. **Each of cusps $2$, $3$, $4$, $5$ carries one, and all four have the same boundary lattice.** For $k=2,3,4,5$ the vector $\eta_k$ is primitive (@def:primitive-embedding) and isotropic with $(\eta_k,\delta) = 0$ and $\divisibility_{\ten}(\eta_k) = 2$, and the lattice $\eta_k^{\perp T_\Co}/\ZZ\eta_k$ is even of rank $9$, determinant $2^9$, signature $(1,8)$ and invariants $(r,a,\delta) = (9,9,1)$, hence is $(9,9,1)_1$ (@thm:two-elementary-classification).
   So each of Sterk's cusps $2$ to $5$ carries a $0$-cusp of $\bD(T_\Co)/R_{\gent}$ with boundary lattice $(9,9,1)_1$, by @thm:coble-pair-semifan(0) and @lem:cusp-map-of-a-period-lattice-embedding --- these are exactly the four $0$-cusps of the arithmetic quotient for the group $R_{\gent}\cap\Orth^+(T_\Co)$, with no splitting by @thm:o2-positive-parabolic-families; and since $R_{\gent}\cap\Orth^+(T_\Co)\subseteq\Orth(T_\Co)$ and $\Orth(T_\Co)$ is transitive on primitive isotropic vectors (@def:isotropic-subspace) (@thm:unpolarized-cusps), the four sit over the one $0$-cusp $(9,9,1)_1$ of $F^{\mathrm{un}}_\Co$. Whether the arithmetic group $R_{\gent}\cap\Orth^+(T_\Co)$ is the monodromy group $\Gamma_{\Co,2}$ of @def:gamma-co-groups(5) is a separate statement about the stack; it is neither used nor asserted here.
   **The boundary lattice therefore singles out no cusp**: the identification of the Coble $0$-cusp with cusp $2$ alone is false in this reading.
3. **The chamber singles out cusp $2$.** Restricted to $\delta^\perp$, the facet (@def:facet-maximal-face) at Sterk cusp $2$ is the Coble chamber of @thm:coble-cusp-chamber: nine walls (@not:coxeter-polytope-faces) forming a tree with arms of lengths $1$, $2$ and $5$ at its branch vertex, eight walls of square $-4$ and one of square $-2$ at the end of the long arm, every bond of label $3$ except the last bond of the long arm, of label $4$.
   At cusps $3$, $4$ and $5$ the same construction gives $11$, $10$ and $13$ distinct walls, and at each of the three every one of them is a facet of the restricted chamber.
   Two cones (@def:closed-cone) with different numbers of facets are not isometric, so cusp $2$ is the unique cusp of $\fentwo$ whose local reflection data are the Coble $0$-cusp's, and this is the sense in which the Coble $0$-cusp is Sterk cusp $2$.
4. **Cusp $2$ is also the unique one of divisibility $2$ in $\tdp$.** $\divisibility_{\tdp}(\eta_2) = 2$ while $\divisibility_{\tdp}(\eta_k) = 1$ for $k = 3,4,5$, so cusp $2$ alone maps to the $(18,0,0)_1$ cusp of $\bbcpt{\fttz}$ and cusps $3$, $4$, $5$ to $(18,2,0)_1$ ([@AEGS25, §3.1, printed p. 589; Lem. 3.2, printed p. 590; §3.8 with Lems. 3.9--3.10, printed pp. 594--595]).
   Its vector is $\eta_2 = e' = v_1$ of @lem:divisibilityTcoOne, the $U(2)$ generator of $T_\Co$.
5. **The check proposed for the old form of the claim tests nothing.** All of cusps $2$ to $5$ have $\Gamma(\mcz_0) = \Dc^2$ (@ex:fen2_five_cusps, from [@AEGS25, Prop. 4.8(1)--(2), printed pp. 603--604]), so every Coble $0$-cusp is of $\Dc^2$-type; cusp $1$, the only $\RP^2$-type cusp, carries none by (1). The $\Dc^2$-type consistency check is a consequence of divisibility $2$ in $\ten$ and of (1), and it cannot distinguish cusp $2$ from cusps $3$, $4$, $5$.
:::

::: {.proof}

Items (1), (2) and (4), and the wall counts of (3), are the record `computations/reports/coble_672-zero-cusp-sterk-two-run.txt`, which works entirely in the lattice database: $T_\Co$, $\ten$ and $\tdp$ are its `NamedLattices.Tco`, `.TEn` and `.TdP`, each verified there to be isometric to the orthogonal sum (@def:orthogonal-sum) of its named summands, namely $\langle2\rangle\oplus U(2)\oplus E_8(2)$, $U\oplus U(2)\oplus E_8(2)$ and $U\oplus U(2)\oplus E_8^{\oplus2}$, and the five vectors are its own `Sterk.selected_isotropic_vectors()`.
No Gram matrix is typed in the record and no linear-algebra routine is written in it; the perpendiculars, quotients, radicals (@def:two-witnesses), discriminant forms and isometry decisions are the library's own operations, and each conclusion below is that library's verdict.

For (1) and the divisibility of (2): $\delta^2 = -2$ and $\divisibility_{\ten}(\delta) = 1$, and $\delta^{\perp\ten}$ — the perpendicular of the line $\ZZ\delta$ — is isometric to $T_\Co$, of rank $11$, determinant $-2048$ and signature $(2,9)$.
The pairing of $\eta_1$ with $\delta$ is $-1$, so $\eta_1$ is not a vector of $T_\Co$; for $k=2,3,4,5$ the pairing is $0$ and the divisibility ideal in $\ten$ is $2\ZZ$.

For (2): the primitive span of $\delta$ and $\eta_k$ has for its perpendicular the rank-$10$ lattice $M = T_\Co\intersect\eta_k^{\perp}$; since $\eta_k^2 = 0$ and $\eta_k\in M$, the line $\ZZ\eta_k$ is the radical of $M$, so $M/\rad M$ is $\eta_k^{\perp T_\Co}/\ZZ\eta_k$, and the library's radical quotient of $M$ returns it: rank $9$, determinant $2^9$, signature $(1,8)$, even, $2$-elementary with invariants $(9,9,1)$, and isometric to $\langle2\rangle\oplus E_8(2)$ — at each of the four cusps, so the four boundary lattices are one lattice $(9,9,1)_1$ (@thm:two-elementary-classification, whose uniqueness clause is [@Nik80, Thm. 3.6.2, printed p. 144]).
That each is a $0$-cusp of $\bD(T_\Co)/R_{\gent}$ over the cusp named by the same vector is @lem:cusp-map-of-a-period-lattice-embedding applied to $\bD(T_\Co)\subset\bD(\ten)$ with $R_{\gent}\subseteq\gent$; the equivariance it asks for is the definition of $R_\gent$ as the image of $\Stab_{\gent}(\delta)$ in $\Orth(T_\Co)$ (@def:gamma-co-groups).
Cusp $4$ has two printed representatives, (4.2.3)'s and the one its chamber is drawn at [@Ste91, Fig. 10, printed p. 23]; the record runs both, and both give the boundary lattice $(9,9,1)_1$ and divisibility $1$ in $\tdp$, so no clause here depends on the choice.

For (3), the walls of the five cusp chambers are not transcribed: they are the library's `Sterk.cusp_roots_in_TEn(name)`, whose docstring cites Sterk (1991) 4.3.1 and 4.3.6--4.3.9, whose diagrams are Figs. 6, 8, 10 and 12 on printed pp. 21, 22, 23 and 24 for cusps $2$, $3$, $4$ and $5$, together with card `029J`'s `cusp_chambers` row, and they are returned as vectors of $\ten$.
Writing $\bar\alpha = \alpha + \tfrac12(\alpha,\delta)\delta$ for the projection to $\delta^\perp$ — $\delta^2 = -2$, and every printed wall pairs $0$ or $\pm2$ with $\delta$, so the projection is again a vector of $\ten$ — the library's pairing gives $\bar\alpha^2 = \alpha^2 + \tfrac12(\alpha,\delta)^2$ and $(\bar\alpha,\bar\beta) = (\alpha,\beta) + \tfrac12(\alpha,\delta)(\beta,\delta)$.
At each of the four cusps exactly one printed wall is a multiple of $\delta$, the printed $(-2)$-vector $\gamma = e-f$, up to sign, and it projects to $0$, so it is dropped; a wall orthogonal to $\delta$ keeps its square, and a wall pairing $\pm2$ with $\delta$ becomes $\alpha\pm\delta$ of square $\alpha^2+2$. At cusp $2$ this leaves the eight walls of square $-4$ and the one of square $-2$ of item (3).
`CoxeterDiagrams().from_roots` then builds the diagram of the nine projected walls, and its `coxeter_entry` matrix is printed beside the bond list of @thm:coble-cusp-chamber ([@AN06, Table 1, entry $N = 10$, printed p. 52]) handed to the same constructor: the two agree entry by entry, the library reporting both hyperbolic with form rank $9$, so cusp $2$'s facet **is** the Coble chamber.
At cusps $3$, $4$ and $5$ the same calls give $11$, $10$ and $13$ distinct walls. **Two projected walls cut the same hyperplane of $\delta^\perp$ exactly when their projections are proportional**, and that is the only identification made: the record decides it by the rank over $\mathbb{Q}$ of the pair of projected coordinate vectors, and at none of the four cusps are two projections proportional. An earlier form of this count identified the pair whenever $b(x,y)^2 = q(x)q(y)$, which over an indefinite (@def:definiteness) form asserts only that the span of $x$ and $y$ is degenerate (@def:definiteness): at cusp $3$ a projected pair has $q(x) = q(y) = -2$ and $b(x,y) = 2$, and the two are linearly independent, while cusp $5$ has two such pairs, so that test merged walls that are distinct.
That each of the $11$, $10$ and $13$ walls is a facet, and not an inequality implied by the others, is the record's cone on the projected normals taken as an exact rational polyhedron, every one of whose extreme rays is one of them (`computations/reports/coble_672-zero-cusp-sterk-two-run.txt`).

For (4), the divisibility in $\tdp$ is that of the image under the library's $\ten\injects\tdp$ embedding, and its ideal is $2\ZZ$ for cusp $2$ and $\ZZ$ for cusps $1,3,4,5$; the record also reduces the image at each cusp and confirms by isometry that cusp $2$'s is $U\oplus E_8^{\oplus2}=(18,0,0)_1$ and cusps $1,3,4,5$'s are $U(2)\oplus E_8^{\oplus2}=(18,2,0)_1$.
The two $0$-cusps of $\bbcpt{\fttz}$ are distinguished by $\divisibility_{\tdp}\in\theset{1,2}$ [@AEGS25, §3.1, printed p. 589], and the map on $0$-cusps of $\fentwo\to\fttz$ reads off those divisibilities [@AEGS25, Lem. 3.2 and its proof, printed p. 590].

For (5), $\Gamma(\mcz_0)$ at each of cusps $2$ to $5$ is $\Dc^2$ and at cusp $1$ is $\RP^2$ (@ex:fen2_five_cusps, from [@AEGS25, Prop. 4.8(1)--(2), printed pp. 603--604]), and by (1) and (2) the Coble $0$-cusps are exactly those over cusps $2$ to $5$.
:::

::: {.remark #rmk:coble-zero-cusp-sterk-two title="What the earlier form of this page asserted, and what settles it"}

The claim used to stand here as a conjecture, on the strength of the $\Dc^2$-type check: cusp $1$ of $\fentwo$ is $\RP^2$-type and cusps $2$ to $5$ are $\Dc^2$-type, while Coble degenerations were asserted to be $\Dc^2$-type. Item (5) of @thm:coble-zero-cusp-sterk-two removes the check: it is satisfied by all four Coble $0$-cusps, and what it can see is already excluded by the divisibility $2$ in $\ten$ (@prop:cusp-map-not-onto).
What the claim got right is item (4): the Coble lattice's own isotropic generator $e'$ is Sterk's cusp-$2$ vector, and cusp $2$ is the unique one of the five whose image in $\bbcpt{\fttz}$ is the $(18,0,0)_1$ cusp.
The proof of @lem:cusp-map-of-a-period-lattice-embedding was rewritten as well: an earlier form identified the boundary component of an isotropic line $\ell$ with the period domain $\bD(\ell^{\perp}/\ell)$, but $\ell^{\perp}/\ell$ has signature $(1,n-1)$, so that $\bD(\ell^{\perp}/\ell)$ is empty, and it is the cusp cone of the toroidal compactification at the cusps it names (@rmk:hsd-toroidal), while the Baily--Borel component is the point $[\ell]$ itself ([@Ste91, §4.1, printed p. 15]).
What it got wrong is the uniqueness: the boundary lattice is $(9,9,1)_1$ at all four of cusps $2$ to $5$, and the only invariant that separates cusp $2$ from cusps $3$, $4$, $5$ at $\fentwo$ itself is the chamber, item (3), where the numbers of distinct walls at cusps $2$, $3$, $4$ and $5$ are $9$, $11$, $10$ and $13$ — a count of wall hyperplanes, decided by proportionality of the projected normals.
:::

## Terminal Coble surfaces

::: {#def:terminal-coble-surface .definition title="Terminal" defines="terminal Coble surface"}

A Coble surface (@def:coble-surface) is *terminal* when it is not the image of any birational but not biregular morphism from another Coble surface [@DZ99, §1.1].
:::

::: {.example #ex:terminal-coble-one-boundary title="The plane sextic with one boundary component"}
In the one-component case of @thm:coble-smooth-antibicanonical-is-a-plane-blowup, the surface is the blowup of the plane at the ten double points of a sextic, including infinitely near points when necessary. The unique smooth bi-anticanonical curve has square $-4$ by that theorem. The converse in [@DZ99, Prop. 6.4(2)] therefore gives terminality (@def:terminal-coble-surface).
:::
