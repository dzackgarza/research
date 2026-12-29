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

Let $\fttz=\bD(\tdp)/\Gamma_\dP$ be the moduli space of @{term:def:k3-surface/k3-surfaces} of [degree]{.other-sense} $4$ with a del Pezzo @{term:def:endomorphism-monoid/involution} (see [@AEGS25, §1, Def. 2.7]).

1. The inclusion $\bD(T_\En)\subset\bD(\tdp)$ induces a finite, generically @{term:def:injective-map/injective} @{term:def:cells/morphism} $\fentwo\to\fttz$, and $\fentwo$ is the normalization of a @{term:def:closed-subvariety} of $\fttz$ [@AEGS25, Lemma 2.8].
2. The inclusion $\gent\subseteq\Gamma^K_\En$ of a subgroup of finite @{term:def:index} induces a @{term:def:cells/morphism} $\fentwo\to F_{(10,10,0)}=\bD(T_\En)/\Gamma^K_\En$ of @{term:def:degree-of-finite-morphism/degree} $2^7\cdot17\cdot31$ [@AEGS25, §2.3; @Ste91, Rem. 2.12].
:::

::: {.proof}
By [@AEGS25, Lemma 2.8] the @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} of the Enriques subdomain in the del Pezzo @{term:def:arithmetic-group} is the @{term:def:group/group} defining $\fentwo$.
Thus the finite map to the @{term:def:codomain-of-a-map/image} has generic @{term:def:degree-of-finite-morphism/degree} one.
The @{term:def:codomain-of-a-map/source} is normal as an @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient, so this map is the normalization.
For the second map the two @{term:def:group/groups} act on the same @{term:def:codomain-of-a-map/domain}.
Away from the fixed loci of nonscalar elements its @{term:def:base-scheme/fibre} is the coset set of the effective @{term:def:group/groups}.
The scalar signs are common, and both descriptions use the same @{term:def:hsd-period-domain/period} component convention.
The @{term:def:index} calculation in [@Ste91, Remark 2.12] gives $2^7\cdot17\cdot31$.
:::

::: {#cons:coble-embedding-extensions .construction title="The Coble period mirror for the three Enriques arithmetic groups" defines="$\eta$; tilde-eta|$\tilde\eta$"}

On a family of smooth Coble covers $(X\to S,\iota)$ the geometric map retains $(X,\iota)$. On its @{term:def:codomain-of-a-map/image} the inverse takes the relative quotient $X/\langle\iota\rangle$, which @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change} (@prop:coble-enriques-maps-and-the-vhs(3)). The @{term:def:period-map/period} of the cover is the Hodge line of its anti-invariant cohomology, transported using the marking torsor (@thm:coble-period-map-of-the-stack). For the singular-pair problem, taking the quotient after contraction and reconstructing a resolved family from the index-one cover are additional geometric operations. Their compatibility with @{term:def:base-scheme/base-change} and automorphisms is the [equivalence]{.other-sense} asked for in @prob:cover-singular-equivalence.

On @{term:def:hsd-period-domain/period-domains} the @{term:def:lattice/lattice} embedding @{term:cons:coble-embedding-extensions} instead sends a line $[\omega]$ to $[\eta_\CC(\omega)]$ in the @{term:not:hyperbolic-polytope-setting/mirror} of $\delta$. For each Enriques @{term:def:group/group} $\Gamma$ of @def:gamma-co-groups its descent is
$$
f^\Gamma\colon\bD(T_\Co)/R_\Gamma\longrightarrow\bD(\ten)/\Gamma,
$$
where $R_\Gamma$ is the restriction of the @{term:def:group-orbit/stabilizer} of $\ZZ\delta$. This map normalizes the Heegner divisor (@thm:normalization). Its Baily--Borel extension is $\overline f^\Gamma$ by @lem:locally_closed_embedding_BB. At @{term:def:numerical-polarization/degree} two the further map $\tilde\eta$ is the composite of $\overline f^{\gent}$ with the Baily--Borel extension of $\fentwo\to\fttz$ from @prop:fen2-forgetful-maps(1) and [@AEGS25, Lem. 3.2]. Equivariance for $T_\Co\subset\ten$ follows from the restriction @{term:def:isomorphism-of-objects/isomorphism} $\Stab_{\gent}(\delta)\iso R_{\gent}$ (@prop:gamma-co-images(3)), and the map out of a proper subgroup of $H$ is the composite with the finite quotient map.

On the boundary, $\overline f^\Gamma$ sends the cusp indexed by $\ZZ v$ to the cusp indexed by $\ZZ\eta(v)$ (@lem:cusp-map-of-a-period-lattice-embedding). Its @{term:def:group-orbit/orbit} depends on the @{term:def:codomain-of-a-map/target} @{term:def:group/group} (@prop:gamma-co-images).


The quotient maps from the @{term:conv:stable-subgroup/stable} @{term:def:group/groups} to the full @{term:def:group/groups} commute with $f^\Gamma$. Both composites send $[\omega]$ to the full @{term:def:group-orbit/orbit} of $[\eta_\CC(\omega)]$. At the boundary this sends the $527$ @{term:def:ksba-compactification/stable} line classes to a single unpolarized cusp. On the full Coble quotient, the @{term:def:mirror-move/mirror-moves} for $(11,11,1)_1$ record the incidence of its unique zero-dimensional cusp with the one-dimensional boundary (@fig-mirror-moves-coble-simplified). For a geometric family the passage to any of these @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients uses its actual marking data and monodromy (@prop:coble-enriques-maps-and-the-vhs).
:::

| @{term:def:codomain-of-a-map/initial-target} @{term:def:group/group} | @{term:def:codomain-of-a-map/initial-source} @{term:def:group/group} $R_\Gamma$ | @{term:def:codomain-of-a-map/initial-image} on zero-dimensional cusps |
|---|---|---|
| @{term:conv:stable-subgroup/initial-stable} $\Gamma_\En=\widetilde\Orth^+(\ten)$ | $\widetilde\Orth^+(T_\Co)$ | One cusp over each of the $527$ nonzero @{term:def:descent-class/isotropic-classes}, giving all divisibility-two cusps (@prop:cusp-map-onto-criterion). |
| Unpolarized $\Gamma^K_\En=\Orth(\ten)$ | $\Orth(T_\Co)$ | One cusp, [represented]{.other-sense} by a line of @{term:def:lattice-divisibility/divisibility} two [@Ste91, Prop. 4.5]. |
| @{term:def:numerical-polarization/initial-degree} two $\gent$ | $R_{\gent}$ | The four cusps numbered $2$ through $5$ by Sterk (@thm:coble-zero-cusp-sterk-two). |



That composite is @{term:def:hsd-arithmetic-subgroup/arithmetic}: on $0$-cusps it sends exactly one of the four cusps of $\bD(T_\Co)/(R_{\gent}\cap\Orth^+(T_\Co))$ to the $(18,0,0)_1$ cusp of $\fttz$ and the other three to the $(18,2,0)_1$ cusp (@thm:coble-k3-cusp-target-images), while no such map exists out of the full quotient $\bD(T_\Co)/\Orth^+(T_\Co)$ (@prop:unpolarized-coble-k3-cusp-nondescend).


## The two cusp identifications

::: {.proposition #prop:fen2-zero-cusp-lattices title="The lattices of the five $0$-cusps of $\fentwo$"}

Let $e\in\ten$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} vector, and number the $0$-cusps of $\fentwo$ as in [@Ste91].

1. The @{term:def:lattice/lattice} $e^{\perp}/e$ is $U(2)\oplus E_8(2)=(10,10,0)_1$ when $e$ represents cusp $1$, and $U\oplus E_8(2)=(10,8,0)_1$ when $e$ represents one of cusps $2$ to $5$ [@AEGS25, Lemmas 3.9, 3.10].
2. The @{term:def:coxeter-vinberg-diagram} of cusp $2$ is the @{term:def:folding-bc} of the @{term:def:coxeter-vinberg-diagram} of $(18,0,0)_1$ by the @{term:def:reflection-in-a-vector/reflection} $\alpha_k\mapsto\alpha_{20-k}$ [@AEGS25, Lemma 3.9]. The @{term:def:coxeter-vinberg-diagram/coxeter--vinberg-diagrams} of cusps $1$, $3$, $4$ and $5$ are @{term:def:folding-bc/foldings} of the @{term:def:coxeter-vinberg-diagram} of $(18,2,0)_1$ [@AEGS25, Lemma 3.10].
:::

::: {.proof}
For cusp $2$ the fixed sublattice of the indicated @{term:def:reflection-in-a-vector/reflection} is generated by the eight paired sums $\alpha_k+\alpha_{20-k}$ for $1\leq k\leq8$ and the two generators of a @{term:def:hyperbolic-plane} described in [@AEGS25, Lemma 3.9].
The sums span $E_8(2)$ @{term:def:orthogonal-complement/orthogonal} to that plane.
For the other cusps use the four actions on $(18,2,0)_1$ in [@AEGS25, Lemma 3.10].
The half-turn gives $U(2)\oplus E_8(2)$ at cusp $1$, and the other three actions give $U\oplus E_8(2)$.
Restricting @{term:not:coxeter-polytope-faces/walls} to these fixed subspaces gives the @{term:def:folding-bc/foldings} in [@AEGS25, Figures 7 and 8].
:::

::: {.corollary #cor:coble-zero-cusp-over-sterk-two-to-five title="The $0$-cusps of $\fentwo$ over the $0$-cusp $(9,9,1)_1$ of $F^{\mathrm{un}}_\Co$"}

Every $0$-cusp of $\fentwo$ over the @{term:def:codomain-of-a-map/image} in $F^K_\En$ of the $0$-cusp $(9,9,1)_1$ of $F^{\mathrm{un}}_\Co$ is one of cusps $2$ to $5$. The Enriques dlt quotient constructed by AEGS at each of these @{term:def:codomain-of-a-map/image} cusps has reduced @{term:def:dual-complex} $\Gamma(\mcz_0)\cong\Dc^2$. Identifying that quotient with the specified direct Coble degeneration additionally requires the compatible family, root, @{term:def:endomorphism-monoid/involution} and divisor construction of @qst:coble-stable-pair and @qst:ias-model-correspondence.
:::

::: {.proof}

The @{term:def:cells/morphism} $\fentwo\to F^K_\En$ of @prop:fen2-forgetful-maps sends the $0$-cusp of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $e\in\ten$ to the $0$-cusp of the same vector $e$, so it @{term:def:group-orbit/preserves} the @{term:def:lattice/lattice} $e^{\perp}/e$. By @lem:w1_perp_calculation the @{term:def:codomain-of-a-map/image} of $(9,9,1)_1$ is the $0$-cusp $(10,8,0)_1$ of $F^K_\En$. By @prop:fen2-zero-cusp-lattices the cusps of $\fentwo$ with $e^{\perp}/e=(10,8,0)_1$ are cusps $2$ to $5$. The @{term:def:dual-complex/dual-complexes} of the corresponding AEGS Enriques dlt quotients are listed in @ex:fen2_five_cusps [@AEGS25, Proposition 4.8(1)--(2), pp. 603--604].
:::

::: {.lemma #lem:cusp-map-of-a-period-lattice-embedding title="Functoriality of zero-dimensional cusps"}

Let $\iota\colon T\injects T'$ be a @{term:def:primitive-embedding/primitive} embedding of @{term:def:even-lattice/plural} of @{term:def:signature} $(2,n)$ and $(2,n')$ with $n,n'\geq1$, let $v\in T$ be @{term:def:saturation/primitive} @{term:def:orthogonal-complement/isotropic} and $\ell=\ZZ v$. Let $\Gamma\subseteq\Orth^+(T)$ and $\Gamma'\subseteq\Orth^+(T')$ be @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroups} such that for every $g\in\Gamma$ there is a $g'\in\Gamma'$ with $\iota\circ g=g'\circ\iota$ --- one such $g'$ for each $g$, no multiplicativity assumed --- and such that the @{term:def:cells/morphism} $\bD(T)/\Gamma\to\bD(T')/\Gamma'$ thereby induced extends to a @{term:def:cells/morphism} $\Phi$ of Baily--Borel compactifications.

1. The @{term:def:hsd-boundary-component} of $\bD(T)$ attached to $\ell$ is the singleton $\{[\ell]\}$ of $\PP(T_\CC)$.
2. $\Phi$ carries the $0$-cusp $[\ell]$ of $\bD(T)/\Gamma$ to the $0$-cusp $[\iota(\ell)]$ of $\bD(T')/\Gamma'$.
:::

::: {.proof}

Choose $u_0\in T_\QQ$ with $(v,u_0)=1$, possible because $v\neq0$ and the form is @{term:def:polarization/nondegenerate} over $\QQ$, and replace it by $u=u_0-\tfrac12u_0^2\,v$: then $(v,u)=1$ and $u^2=u_0^2-(u_0,v)u_0^2=0$. Put $K=\generators{v,u}^{\perp T_\QQ}$ and $K'=\generators{\iota v,\iota u}^{\perp T'_\QQ}$. Then $K$ has @{term:def:signature} $(1,n-1)$, $K'$ has @{term:def:signature} $(1,n'-1)$ and $K\subset K'$. By @cons:hsd-tube-coordinates, applied to the @{term:def:hyperbolic-plane} $\generators{v,u}$,
$$\bD(T)=\{z\in K_\CC:\operatorname{Im}z\in C\},\qquad \bD(T')=\{z\in K'_\CC:\operatorname{Im}z\in C'\},$$
where $C$ is a component of $\{y\in K_\RR:y^2>0\}$ and $C'$ is a component of $\{y\in K'_\RR:y^2>0\}$ chosen so that $C=C'\intersect K_\RR$; the @{term:def:period-map/period} of $z=x+iy$ is $[w(z)]$ with $w(z)=u+z-\tfrac12(z,z)v$. The projection $K\to\ell^{\perp T_\QQ}/\QQ v$ is an @{term:def:isomorphism-of-objects/isomorphism}, so $K$ is the cusp @{term:def:closed-cone/cone} of $[\ell]$ in the sense of @rmk:hsd-toroidal and $C$ is one of its two @{term:not:reflection-groups-sign-convention/positive-cones}.

For $y_0\in C$ and $t>0$ put $z_t=i t y_0$. Then $w(z_t)=u+i t y_0+\tfrac12t^2y_0^2\,v$, so $[w(z_t)]\to[v]$ in $\PP(T_\CC)$ as $t\to\infty$. The points $w(z_t)$ lie, for $t$ large, in a Siegel [domain]{.other-sense} at $[\ell]$ and in one at $[\iota(\ell)]$, since $\operatorname{Im}z_t=t y_0\in C\subset C'$ and $(t y_0,w)\to\infty$ for $w$ in the interior of the @{term:def:closed-cone/cone}; by [@BB66, Lemma 4.7; §4.8] they lie in the closure of a fundamental set for $\Gamma$, respectively for $\Gamma'$, and by [@BB66, Thm. 4.9(i); Prop. 4.10] the Satake topology agrees with the natural topology on that closure. Hence the @{term:def:codomain-of-a-map/images} of $w(z_t)$ converge to the $0$-cusp $[\ell]$ in $\bbcpt{\bD(T)/\Gamma}$ and to the $0$-cusp $[\iota(\ell)]$ in $\bbcpt{\bD(T')/\Gamma'}$.

By [@Ste91, §4.1] the @{term:def:hsd-boundary-component/boundary-components} of $\bD(T)$ are the sets $F_I=\PP(I_\CC)\intersect\overline{\bD(T)}$ for the nonzero @{term:def:isotropic-subspace/isotropic-subspaces} $I\subset T_\RR$, and $F_I$ is a singleton when $\dim I=1$; by [@Ste91, §4.2] and [@AEGS25, Def. 2.9] the zero-dimensional @{term:def:hsd-boundary-component/boundary-components} of $\bD(T)/\Gamma$ are the $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines. The point $[v]$ lies in $\overline{\bD(T)}$ by the previous paragraph, so $F_\ell=\{[v]\}$: the $0$-cusp is the point that the line names. The @{term:def:lattice/lattice} $\ell^{\perp T}/\ell$ has @{term:def:signature} $(1,n-1)$, so it carries no positive $2$-plane at all; it is the cusp @{term:def:closed-cone/cone} of the @{term:def:toroidal-compactification} at $[\ell]$ (@rmk:hsd-toroidal), not a @{term:def:hsd-period-domain/period-domain}, and in particular not the @{term:def:hsd-boundary-component}.

Finally, $\Phi$ is continuous and agrees with the inclusion on the dense open $\bD(T)/\Gamma$, so
$$\Phi([\ell])=\lim_{t\to\infty}\Phi([w(z_t)])=\lim_{t\to\infty}[w(z_t)]=[\iota(\ell)].$$
:::

::: {.proposition #prop:unpolarized-coble-k3-cusp-nondescend title="The degree-two cusp map does not factor through the unpolarized arithmetic quotient"}

Write $T=T_\Co=\langle2\rangle\oplus U(2)\oplus E_8(2)$ in the embedding of @lem:sequence_of_embeddings, and let $G=\Orth^+(T)$, $H=R_{\gent}\cap G$. Choose one component $D=\bD(T)$. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:cells/morphism}
$$
\overline{D/H}^{\mathrm{BB}}
\longrightarrow \overline{F_{\En,2}}^{\mathrm{BB}}
\longrightarrow \overline{F_{(2,2,0)}}^{\mathrm{BB}}
$$
of @cons:coble-embedding-extensions does not factor through the quotient map
$\overline{D/H}^{\mathrm{BB}}\to\overline{D/G}^{\mathrm{BB}}$.
In particular, the fixed period-lattice embedding does not define a map on zero-dimensional cusp @{term:def:group-orbit/orbits} from the unpolarized @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient to $F_{(2,2,0)}$. The analogous factorization with @{term:def:codomain-of-a-map/target} $\overline{F_{\En,2}}^{\mathrm{BB}}$ does not exist either.

:::

::: {.proof}

Let $p,q$ be the @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} of $U(2)$, with $(p,q)=2$, and let $r$ be the vector of $E_8(2)$ corresponding to a root $r_0\in E_8$, so $r^2=-4$. Put $b=q+r$. The @{term:def:reflection-in-a-vector/reflection}
$$
s_b(x)=x-2\frac{(x,b)}{(b,b)}b
=x+\frac{(x,b)}2 b
$$
is an integral isometry of $T$: all pairings in $T$ are @{term:def:even-lattice/even}, and the @{term:def:reflection-in-a-vector/reflection} is its own inverse. Since $b^2=-4$, the real perpendicular $b^\perp$ has @{term:def:signature} $(2,8)$; fixing an oriented positive plane there shows $s_b\in G$. Thus the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}
$$
p,\qquad p'=s_b(p)=p+q+r
$$
give the same $G$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines. Directly, $(p')^2=4-4=0$, and the coefficient of $p$ is one.

In $T_\En=U\oplus U(2)\oplus E_8(2)$, these vectors both have @{term:def:lattice-divisibility/divisibility} two: their pairings are [even]{.other-sense} and their pairing with $q$ equals two. For $T_{\mathrm{dP}}=U\oplus U(2)\oplus E_8^{\oplus2}$, use the inclusion of [@AEGS25, Def. 2.3]: it sends $r$ to the anti-diagonal $(r_0,-r_0)$. The diagonal convention of @lem:sequence_of_embeddings is conjugate by negation in the second $E_8$ summand and has the same divisibilities. The root $r_0$ is @{term:def:saturation/primitive}, since the square of a nontrivial integral multiple of a vector of the @{term:def:even-lattice} $E_8$ cannot be $-2$. Unimodularity gives an $x_0\in E_8$ with $(r_0,x_0)=1$. Consequently
$$
\operatorname{div}_{T_{\mathrm{dP}}}(p)=2,\qquad
\operatorname{div}_{T_{\mathrm{dP}}}(p')=1;
$$
the first equality follows from the @{term:def:orthogonal-complement/orthogonal} $U(2)$ summand, the second from the pairing with $x_0$ in the first $E_8$ summand. Both @{term:def:codomain-of-a-map/images} are @{term:def:saturation/primitive} because the inclusions are @{term:def:saturation/primitive} ([@AEGS25, Lem. 2.4] and @lem:primitive_embedding_eta).

For each $h\in H$, choose $a\in\Stab_{\gent}(\delta)$ whose restriction to $T$ is $h$. By [@AEGS25, Lem. 2.8], choose an ambient isometry $\widetilde a\in\Stab_{\Gamma_\dP}(T_\En)$ restricting to $a$ on $T_\En$. Thus $\widetilde a(\iota v)=\iota(hv)$ for $v\in T$, so the displayed divisibilities are invariants of the $H$-orbits. In particular the two $H$-cusps are distinct, with distinct @{term:def:codomain-of-a-map/images} under the composite, by @lem:cusp-map-of-a-period-lattice-embedding and [@AEGS25, §3.1]. Their @{term:def:codomain-of-a-map/images} are the $(18,0,0)_1$ and $(18,2,0)_1$ cusps respectively. By [@AEGS25, Lem. 3.2 and Fig. 4], the first line maps to Sterk cusp $2$. The second maps to one of cusps $3,4,5$: it has @{term:def:lattice-divisibility/divisibility} two in $T_\En$, excluding cusp $1$, and @{term:def:lattice-divisibility/divisibility} one in $T_{\mathrm{dP}}$, excluding cusp $2$. The quotient to $\overline{D/G}^{\mathrm{BB}}$ identifies the two $H$-cusps.

Let $\Psi\colon\overline{D/H}^{\mathrm{BB}}\to\bbcpt{\fttz}$ be the map induced by the period-lattice inclusion: the inverse of the restriction @{term:def:isomorphism-of-objects/isomorphism} $\Stab_{\gent}(\delta)\to R_{\gent}$, restricted to $H$, makes $\bD(T)/H\to\fentwo$ a @{term:def:cells/morphism} of @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients, which extends to the Baily--Borel compactifications by @lem:locally_closed_embedding_BB, and [@AEGS25, Lem. 3.2] extends $\fentwo\to\fttz$. Let $q\colon\overline{D/H}^{\mathrm{BB}}\to\overline{D/G}^{\mathrm{BB}}$ be the quotient map, and suppose that $\Phi\colon\overline{D/G}^{\mathrm{BB}}\to\bbcpt{\fttz}$ were a @{term:def:cells/morphism} extending the map induced by the inclusion on $\bD(T)/G$. On the dense open $\bD(T)/H$ the @{term:def:cells/morphisms} $\Phi\circ q$ and $\Psi$ agree, both being induced by the period-lattice inclusion; $\bbcpt{\fttz}$ is separated, a Baily--Borel compactification being @{term:def:projective-variety/projective} (see [@BB66]), so $\Phi\circ q=\Psi$ on all of $\overline{D/H}^{\mathrm{BB}}$. But $q$ identifies the two $H$-cusps $[\ZZ p]$ and $[\ZZ p']$, since $p'=s_b(p)$ with $s_b\in G$, while $\Psi$ carries them to the two distinct cusps $(18,0,0)_1$ and $(18,2,0)_1$ displayed above. This is a contradiction, so no such $\Phi$ exists and neither @{term:def:cells/morphism} of the statement factors through $\overline{D/G}^{\mathrm{BB}}$.

:::

::: {.remark #rmk:cusp-correspondence-morphism-chain title="The maps in the cusp correspondence"}

The quotient by $\Orth^+(T_\Co)$ identifies two $H$-cusps with different @{term:def:codomain-of-a-map/images} in $\fttz$. Hence the degree-two cusp map fails to descend to the unpolarized @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient.
:::

::: {.proposition #prop:coble-k3-cusp-descent-group title="The largest arithmetic subgroup admitting the degree-two K3 cusp map"}

Retain $T,G,H,D,p,q$ of @prop:unpolarized-coble-k3-cusp-nondescend. Write $\iota:T\injects T_{\mathrm{dP}}$ for the composite embedding of @lem:sequence_of_embeddings, and let $\rho$ be the @{term:def:discriminant-rep/discriminant-representation} of $T$ (@def:discriminant-rep). For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell=\ZZ v$ of $T$ put
$$
d(\ell)=\operatorname{div}_{T_{\mathrm{dP}}}(\iota v),
\qquad c(\ell)=[v/2]\in A_T.
$$
These are independent of the choice of @{term:def:saturation/primitive} generator. Then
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
&=\operatorname{im}\qty{\operatorname{Stab}_{\Orth^+(T_{\mathrm{dP}})}
                 (\iota T)\longrightarrow G}.
\end{aligned}
$$
Here $\operatorname{Stab}_G(d)$ consists of the isometries preserving $d$ on every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line, and the last map is restriction along $\iota$.

For an @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} $J\leq G$, the assignment $\ell\mapsto[\iota\ell]$ to the two zero-cusps of $F_{(2,2,0)}$ is constant on $J$-orbits if and only if $J\leq H$. Equivalently, $H$ is the largest subgroup admitting this assignment, and the fixed embedding induces the corresponding @{term:def:hsd-arithmetic-subgroup/arithmetic} Baily--Borel @{term:def:cells/morphism} for every @{term:def:hsd-arithmetic-subgroup/arithmetic} $J\leq H$.

:::

::: {.proof}

Write $v=mh+ap+bq+y$ with $m,a,b\in\ZZ$ and $y\in E_8(2)$, and denote by $y_0$ the same vector in $E_8$. Isotropy gives
$$
m^2+2ab+y_0^2=0.
$$
Since $E_8$ is @{term:def:even-lattice/even}, $m$ is [even]{.other-sense}. In the embedding of [@AEGS25, Def. 2.3] and @lem:primitive_embedding_eta, the vector $\iota v$ has components $(m(e+f),ap+bq,y_0,-y_0)$. Its pairings with the two @{term:def:hyperbolic-plane/hyperbolic} summands generate the ideal $(m,2a,2b)$; its pairings with the two $E_8$ summands are @{term:def:even-lattice/even} exactly when $y_0\in 2E_8$, by unimodularity. So the @{term:def:lattice-divisibility/divisibility} of $\iota v$ is the generator of $(m,2a,2b,\operatorname{content}(y_0))$, where $\operatorname{content}(y_0)$ is the gcd of the coordinates in an $E_8$ @{term:def:based-module}. That generator is $1$ or $2$. It has no [odd]{.other-sense} prime divisor: an [odd]{.other-sense} $p$ dividing $m$, $2a$, $2b$ and $\operatorname{content}(y_0)$ divides $m,a,b$ and every coordinate of $y_0$, hence divides $v$, contrary to primitivity. And $4$ does not divide it: if $a$ is [odd]{.other-sense} then $2a$ has [exact]{.other-sense} $2$-adic valuation one, and the same holds for $b$; while if $a$ and $b$ are both [even]{.other-sense} then $\operatorname{content}(y_0)$ is [odd]{.other-sense}, since otherwise $2$ would divide $m,a,b,y_0$ and hence $v$. Thus $d(\ell)=2$ exactly when $y_0\in2E_8$: if $y_0\in2E_8$ then $\operatorname{content}(y_0)$ is [even]{.other-sense}, so $a$ or $b$ is [odd]{.other-sense} and the generator is [even]{.other-sense}, hence $2$; conversely a generator $2$ forces $\operatorname{content}(y_0)$ [even]{.other-sense}, that is, $y_0\in 2E_8$.

If $y_0\in 2E_8$, the isotropy equation modulo $4$ gives $ab\equiv0\pmod2$. At least one of $a,b$ is [odd]{.other-sense}, by primitivity and the evenness of $m,y_0$. Exactly one is therefore [odd]{.other-sense}. Hence $[v/2]$ equals $[p/2]$ or $[q/2]$. The converse follows by reading the $E_8(2)$ component of either class, which is zero.

If $g$ @{term:def:group-orbit/preserves} $d$, apply the [equivalence]{.other-sense} to the two lines $\ZZ p,\ZZ q$. Equivariance of $c$ and invertibility of $\rho(g)$ imply that $\rho(g)$ permutes their two classes. Conversely, any permutation of that pair @{term:def:group-orbit/preserves} membership in the pair for every class, so @{term:def:group-orbit/preserves} $d$. The two classes span $A_{U(2)}$, and are its only nonzero @{term:def:descent-class/isotropic-classes}. Their setwise @{term:def:group-orbit/stabilizer} in $\Orth(q_T)$ is therefore the @{term:def:group-orbit/stabilizer} of $A_{U(2)}$. By @prop:coble-cong-point-stabilizer(1), the preimage of this @{term:def:group-orbit/stabilizer} in $\Orth(T)$ is $R_{\gent}$; intersecting with $G$ proves the first three equalities.

An isometry of $T_{\mathrm{dP}}$ preserving $\iota T$ restricts to an isometry preserving $d$. If it is positive, its restriction is positive: the two components of the @{term:def:hsd-period-domain/period-domain} of $T$ lie in the corresponding two components of that of $T_{\mathrm{dP}}$. Its restriction belongs to $H$. Conversely every $g\in H$ extends first to an element of $\gent$ fixing $\delta$, by the definition of the restricted @{term:def:group-orbit/stabilizer}, and then to an isometry of $T_{\mathrm{dP}}$ preserving $T_\En$, by [@AEGS25, Lem. 2.8]. This extension @{term:def:group-orbit/preserves} $\iota T$ and is positive because it sends a @{term:def:period-map/period} in $D$ to a @{term:def:period-map/period} in $D$. This proves the last equality.

By [@AEGS25, §3.1], two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $T_{\mathrm{dP}}$ determine the same zero-cusp precisely when their divisibilities agree. Thus the cusp assignment on $J$-orbits exists exactly when $J$ @{term:def:group-orbit/preserves} $d$, equivalently $J\leq H$. In that case the Baily--Borel quotient @{term:def:cells/morphism} $\overline{D/J}^{\mathrm{BB}}\to\overline{D/H}^{\mathrm{BB}}$ followed by @cons:coble-embedding-extensions gives the asserted extension.

:::

::: {.theorem #thm:coble-k3-cusp-target-images title="The four $0$-cusps over $\fttz$: one at $(18,0,0)_1$ and three at $(18,2,0)_1$"}

Retain $T=T_\Co$, $M=T_{\mathrm{dP}}$, the @{term:def:primitive-embedding} $\iota\colon T\injects M$, $G=\Orth^+(T)$ and $H=R_{\gent}\cap G$ of @prop:coble-k3-cusp-descent-group, and for a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell=\bZ v$ the invariants $c(\ell)=[v/2]\in A_T$ and $d(\ell)=\divisibility_{T_{\mathrm{dP}}}(\iota v)$ of that proposition. Write $A^0=[h/2]^{\perp}=A_{U(2)}\oplus A_{E_8(2)}$, with $u_1=[p/2]$ and $u_2=[q/2]$ the two nonzero @{term:def:descent-class/isotropic-classes} of $A_{U(2)}$, $u_3=[(p+q)/2]$ its [nonsingular]{.other-sense} class, and $E_0$, $E_1$ the $135$ nonzero singular and the $120$ [nonsingular]{.other-sense} classes of $A_{E_8(2)}$.

1. **The four $H$-orbits.** $H$ has exactly four @{term:def:group-orbit/orbits} on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $T$. The class map $\ell\mapsto c(\ell)$ identifies them with the @{term:def:group-orbit/orbits} of $P=\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ on the $527$ nonzero @{term:def:descent-class/isotropic-classes} $\mathcal C$ of $A^0$, and these are the four types of classes
$$
\begin{aligned}
(\text{nonzero singular},0) &= \theset{u_1,u_2} &&(2\text{ classes}),\\
(0,\text{nonzero singular}) &= \theset{(0,e):e\in E_0} &&(135\text{ classes}),\\
(\text{nonzero singular},\text{nonzero singular}) &= \theset{(u,e):u\in\theset{u_1,u_2},\ e\in E_0} &&(270\text{ classes}),\\
(\text{nonsingular},\text{nonsingular}) &= \theset{(u_3,e'):e'\in E_1} &&(120\text{ classes}).
\end{aligned}
$$
The cardinalities $2$, $135$, $270$, $120$ are those of the four $P$-orbits, that is, the numbers of classes; the corresponding $H$-orbits of lines are the full preimages of these sets, one $\widetilde\Orth^+$-fibre over each class (@lem:o2-line-classmap(3)).
2. **The cusp map.** $\iota v$ is @{term:def:saturation/primitive} in $M$ for every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$ of $T$, so $\bZ\iota v$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line and names a $0$-cusp of $\bbcpt{\fttz}$ (@lem:cusp-map-of-a-period-lattice-embedding(1)). Every $h\in H$ lifts to the element $\varphi(h)\in\gent$ with $\varphi(h)(\eta v)=\eta(hv)$ for the inclusion $\eta\colon T\injects\ten$, constructed below from the restriction @{term:def:isomorphism-of-objects/isomorphism} $\Stab_{\gent}(\delta)\iso R_{\gent}$, and the resulting @{term:def:cells/morphism} $\bD(T)/H\to\fentwo$, extended to the Baily--Borel compactifications, carries the $0$-cusp $[\ell]$ to $[\eta\ell]$ (@lem:cusp-map-of-a-period-lattice-embedding(2)); composing with $\fentwo\to\fttz$ [@AEGS25, Lem. 3.2] gives the cusp of $\bbcpt{\fttz}$ that $\iota\ell$ names. Hence the @{term:def:codomain-of-a-map/image} cusp depends only on the $H$-orbit of $\ell$.
3. @{term:def:codomain-of-a-map/initial-target} @{term:def:codomain-of-a-map/images} and Sterk labels. The invariant $d$ is constant on $H$-orbits and equals $2$ exactly on the first type of (1); on the other three types it is $1$. So exactly one $H$-orbit --- the one over the two-class type $\theset{u_1,u_2}$ --- has @{term:def:codomain-of-a-map/image} the $(18,0,0)_1$ cusp of $\bbcpt{\fttz}$, whose boundary @{term:def:lattice/lattice} is $U\oplus E_8^2$, and the other three have @{term:def:codomain-of-a-map/image} the $(18,2,0)_1$ cusp, whose boundary @{term:def:lattice/lattice} is $U(2)\oplus E_8^2$ [@AEGS25, §3.1]. Each of the four @{term:def:group-orbit/orbits} has an explicit representative: in the marking of [@Ste91, (4.2.3)] the vectors $e'$, $e'+f'+\omega$, $e'+2f'+\alpha$ and $2e+2f+\alpha$, with $\omega^2=-4$ and $\alpha^2=-8$ in $E_8(2)$, have equal $e,f$ coefficients and so lie in $T=\delta^{\perp\ten}$; the first three are @{term:def:saturation/primitive} because a $U(2)$ coordinate is $1$, and the fourth is @{term:def:saturation/primitive} because its $h=e+f$ coordinate is $2$ and $\alpha\notin 2E_8(2)$. Indeed, if $z\in 2E_8(2)$ then $z=2w$ with $w\in E_8(2)$ and $z^2=4w^2\in16\ZZ$, since $E_8$ is @{term:def:even-lattice/even}. Thus neither $\alpha^2=-8$ nor $\omega^2=-4$ is possible for a vector in $2E_8(2)$; and their divided classes $[v/2]\in A_T$ are of the four types of (1), respectively of sizes $2$, $120$, $270$ and $135$. By [@Ste91, Prop. 4.2.3 and Rem. 4.2.4] these four vectors are pairwise inequivalent modulo $\gent$, so their $0$-cusps of $\fentwo$ are four distinct ones, namely Sterk's cusps $2$, $3$, $4$ and $5$ in that order (@ex:sterk-isotropic-divisibilities). The map on $0$-cusps of $\fentwo\to\fttz$ is read off the divisibilities [@AEGS25, Lem. 3.2]. Among these four representatives, $d=2$ holds only for $e'$, by @prop:coble-k3-cusp-descent-group; Sterk cusp $1$ is [represented]{.other-sense} by $e$ in the unscaled $U$ summand and has @{term:def:lattice-divisibility/divisibility} $1$ in $M$. Hence the @{term:def:group-orbit/orbit} of $e'$ is the one over the two-class type, with @{term:def:codomain-of-a-map/image} $(18,0,0)_1$, and the @{term:def:group-orbit/orbits} of $e'+f'+\omega$, $e'+2f'+\alpha$ and $2e+2f+\alpha$ are the @{term:def:group-orbit/orbits} over the class types of sizes $120$, $270$ and $135$, with @{term:def:codomain-of-a-map/image} $(18,2,0)_1$, and are Sterk's cusps $3$, $4$ and $5$ respectively: exactly one $H$-orbit over each Sterk label $2$, $3$, $4$, $5$.
4. Change of @{term:def:arithmetic-group}. The assignment of (3) --- the map $\ell\mapsto[\iota\ell]$ on @{term:def:group-orbit/orbits} --- is available for $H$ and for every @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} of $H$, and for no larger @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} of $G$ (@prop:coble-k3-cusp-descent-group). The numbers of cusps over the two @{term:def:codomain-of-a-map/images} are not inherited by a proper subgroup: a proper subgroup can [split]{.other-sense} an $H$-orbit, and for $\ker\rho\cap\Orth^+(T)$ it does, giving $527$ cusps, of which $2$ lie over $(18,0,0)_1$ and $525$ over $(18,2,0)_1$, its @{term:def:group-orbit/orbits} being the @{term:def:injective-map/fibres} of the class map $c$ (@lem:o2-line-classmap(3)); the one-versus-three [distribution]{.other-sense} of (3) is the count for $H$. No such assignment exists on the @{term:def:group-orbit/orbits} of $G$ itself: for the full positive @{term:def:group/group} it is not well defined, and no @{term:def:cells/morphism} of $\overline{\bD(T)/G}^{\mathrm{BB}}\to\bbcpt{\fttz}$ extends the period-lattice inclusion (@prop:unpolarized-coble-k3-cusp-nondescend).
:::

::: {.proof}

The class map and the four @{term:def:group-orbit/orbits}. $H=R_{\gent}\cap\Orth^+(T)$ contains $\widetilde\Orth^+(T)=\ker\rho\cap\Orth^+(T)$, because $\ker\rho\subseteq R_{\gent}$ (@prop:gamma-co-images(3)). By @lem:o2-line-classmap the assignment $\ell\mapsto[\ell/2]=[v/2]$ is well defined on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, is nonzero and @{term:def:isotropic-subspace/isotropic}, takes values in $\mathcal C$, is $\Orth(T)$-equivariant, and its @{term:def:injective-map/fibres} are single $\widetilde\Orth^+$-orbits; by @thm:o2-lines(1) with $\Gamma=H$ it therefore induces a bijection between the $H$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and the @{term:def:group-orbit/orbits} of $\rho(H)$ on $\mathcal C$. That $\rho(H)=P$ is the sign correction: $\rho(R_{\gent})=P$ (@prop:gamma-co-images(3)), and for $g\in R_{\gent}$ the @{term:def:reflection-in-a-vector/reflection} $s_\zeta$ in a @{term:def:saturation/primitive-vector} $\zeta$ of square $2$ lies in $\ker\rho\subseteq R_{\gent}$ and outside $\Orth^+(T)$ (@prop:gamma-co-reflective-set(2)), so $g$ or $gs_\zeta$ lies in $H$ and has the same @{term:def:codomain-of-a-map/image} as $g$.

*The four types.* On $A_{U(2)}$ the three nonzero classes have $q(u_1)=q(u_2)=0$ and $q(u_3)=1$; on $A_{E_8(2)}$ the $135$ nonzero classes of value $0$ form one $\Orth(q_{E_8(2)})$-orbit and the $120$ of value $1$ form one (@lem:coble-discriminant-blocks(2), by Witt's extension theorem applied to the quadratic space $(A^0,q)$ over $\mathbf F_2$, whose polar form is @{term:def:polarization/nondegenerate} because $A^0$ is an @{term:def:orthogonal-sum/orthogonal} summand of the @{term:def:polarization/nondegenerate} discriminant form of $T_\Co$); and $P$ acts on the two blocks through the two factors (@lem:coble-discriminant-blocks(4)). Both blocks take their $q$-values in $\theset{0,1}\subset\tfrac12\bZ/2\bZ$, so an @{term:def:descent-class/isotropic-class} of $A^0=A_{U(2)}\perp A_{E_8(2)}$ is one whose two values are equal, since $q=q_{U(2)}+q_{E_8(2)}$ on an @{term:def:orthogonal-sum}; these are exactly the four displayed types, and the $P$-orbits are the four displayed sets, of the four stated sizes, whose sum is $2+135+270+120=527$. This is @prop:coble-cong-point-stabilizer(2), read in the two block coordinates. The $527$ classes lie in $A^0$: writing $k=[h/2]$, one has $q_T(k+a)=\tfrac12+q_{A^0}(a)\neq0$ for $a\in A^0$, since $q_{A^0}$ takes only the values $0$ and $1$, so no @{term:def:descent-class/isotropic-class} of $A_T$ involves $k$ (@lem:coble-discriminant-blocks(3)), and $\abs{\mathcal C}=527$ is @lem:isotropic-classes-lift(2). The record `computations/reports/coble_771-target-cusps-run.txt` reproduces the class count $527$, the four cardinalities and one @{term:def:lattice-divisibility/divisibility} value at each type exactly.

*Primitivity.* A @{term:def:saturation/primitive-vector} of $T$ stays @{term:def:saturation/primitive} in $M$: if $v=kw$ with $w\in M$ and $k\geq2$, then $k[w]=[v]=0$ in the @{term:def:torsion-free-module/torsion-free} quotient $M/\iota T$, so $w\in\iota T$, contrary to primitivity of $v$. The inclusion $\iota$ is @{term:def:saturation/primitive} (@lem:primitive_embedding_eta and [@AEGS25, Lem. 2.4]). Hence $\bZ\iota v$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of $M$ and names a $0$-cusp of $\bbcpt{\fttz}$, and its boundary @{term:def:lattice/lattice} is computed from $\divisibility_{T_{\mathrm{dP}}}$ as in [@AEGS25, §3.1].

The map for $H$, and the restriction @{term:def:isomorphism-of-objects/isomorphism}. Restriction is an @{term:def:isomorphism-of-objects/isomorphism} $\Stab_{\gent}(\delta)\to R_{\gent}$: it is @{term:def:injective-map/injective} because an isometry of $\ten$ fixing $\delta$ and acting trivially on $\delta^{\perp\ten}=T$ is the identity on $\ten\tensor_\ZZ\QQ$, and it is onto $R_{\gent}$ because $R_{\gent}$ is by definition the @{term:def:codomain-of-a-map/image} of that @{term:def:group-orbit/stabilizer} (@def:gamma-co-groups, @prop:gamma-co-images(3)). Let $\psi\colon R_{\gent}\to\Stab_{\gent}(\delta)$ be the inverse @{term:def:isomorphism-of-objects/isomorphism} and put $\varphi\definedas\psi|_H$, a homomorphism $H\to\gent$ with $\varphi(h)(\eta v)=\eta(hv)$ for $v\in T$, where $\eta\colon T\injects\ten$ denotes the first inclusion and $\iota$ the composite into $M$. If an oriented positive plane $P$ represents a point of the chosen component $\bD(T)$, then $hP$ belongs to that same component, since $h\in\Orth^+(T)$. The @{term:def:codomain-of-a-map/images} of $P$ and $hP$ under $\eta$ lie in the same component of the Enriques @{term:def:hsd-period-domain/period-domain}, and $\varphi(h)$ carries the first to the second. Hence $\varphi(h)\in\Orth^+(\ten)$ and $\varphi(h)$ @{term:def:group-orbit/preserves} the @{term:def:codomain-of-a-map/image} of $\bD(T)$. Thus $\eta$ is $H$-equivariant along the homomorphism $\varphi$, the map $\bD(T)/H\to\fentwo$ is a @{term:def:cells/morphism} of @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients, and it extends to the Baily--Borel compactifications by @lem:locally_closed_embedding_BB; by @lem:cusp-map-of-a-period-lattice-embedding(2) that extension carries $[\ell]$ to $[\eta\ell]$, so the @{term:def:codomain-of-a-map/image} depends only on the $H$-orbit. Composing with the published extension $\fentwo\to\fttz$ of [@AEGS25, Lem. 3.2] gives the degree-two map of @cons:coble-embedding-extensions restricted to $H$, and for an @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} $J\leq H$ the composite with the finite quotient map $\overline{\bD(T)/J}^{\mathrm{BB}}\to\overline{\bD(T)/H}^{\mathrm{BB}}$ gives the map for $J$.

The ambient restriction map has nontrivial @{term:def:kernel-cokernel}: the negated swap $(x,y)\mapsto(-y,-x)$ of the two $E_8$ summands of $M$ fixes the anti-diagonal pointwise, negates the diagonal and fixes both @{term:def:hyperbolic-plane/hyperbolic} summands. It is a positive integral isometry acting trivially on $T_\En$. Thus ambient lifts are not unique. The equivariant map above uses the inverse of $\Stab_{\gent}(\delta)\simeq R_{\gent}$.

The @{term:def:lattice-divisibility/divisibility}, and the @{term:def:codomain-of-a-map/target} cusp. By @prop:coble-k3-cusp-descent-group, $d(\ell)=2$ holds exactly for $c(\ell)\in\theset{u_1,u_2}$, which is the first type of (1); the other three types have $d=1$. By [@AEGS25, §3.1] the $0$-cusps of $\bbcpt{\fttz}$ are the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines modulo $\Gamma_\dP$, there are two of them, they are distinguished by $\divisibility_{T_{\mathrm{dP}}}\in\theset{1,2}$, and the boundary @{term:def:lattice/lattices} are $e^{\perp}/e\cong U\oplus E_8^2=(18,0,0)_1$ when the @{term:def:lattice-divisibility/divisibility} is $2$ and $U(2)\oplus E_8^2=(18,2,0)_1$ when it is $1$. So the first type alone has @{term:def:codomain-of-a-map/image} $(18,0,0)_1$ and the other three have @{term:def:codomain-of-a-map/image} $(18,2,0)_1$.

*The Sterk labels.* They are settled in (3): the four printed representatives of [@Ste91, (4.2.3)] are inequivalent modulo $\gent$ [@Ste91, Prop. 4.2.3 and Rem. 4.2.4], their divided classes separate the four types of (1), and the @{term:def:codomain-of-a-map/target} @{term:def:lattice-divisibility/divisibility} of [@AEGS25, Lem. 3.2 and its proof] separates $(18,0,0)_1$ from $(18,2,0)_1$. Every one of Sterk's cusps $2$ to $5$ therefore carries exactly one $H$-orbit.

*The full quotient.* For $G=\Orth^+(T)$ itself the assignment is not well defined: the @{term:def:reflection-in-a-vector/reflection} $s_b$ in $b=q+r$, $r$ a root of $E_8(2)$, lies in $G$ and carries $p$ to $p+q+r$, and the two @{term:def:codomain-of-a-map/images} have @{term:def:lattice-divisibility/divisibility} $2$ and $1$ in $M$ and hence distinct @{term:def:codomain-of-a-map/target} cusps (@prop:unpolarized-coble-k3-cusp-nondescend). Accordingly no @{term:def:cells/morphism} $\overline{\bD(T)/G}^{\mathrm{BB}}\to\bbcpt{\fttz}$ extends the period-lattice inclusion on $\bD(T)/G$: such a @{term:def:cells/morphism}, precomposed with $q\colon\overline{\bD(T)/H}^{\mathrm{BB}}\to\overline{\bD(T)/G}^{\mathrm{BB}}$, would agree with the $H$-map of the paragraph above on the dense open $\bD(T)/H$ and hence, the @{term:def:codomain-of-a-map/target} being separated, on all of $\overline{\bD(T)/H}^{\mathrm{BB}}$; but $q$ identifies the two $H$-cusps $\bZ p$ and $\bZ(p+q+r)$, which that map carries to the distinct cusps $(18,0,0)_1$ and $(18,2,0)_1$. This is the non-descent of @prop:unpolarized-coble-k3-cusp-nondescend. In particular no extension whose zero-dimensional cusps all have @{term:def:codomain-of-a-map/image} $(18,0,0)_1$ exists.
:::

::: {.remark #rmk:coble-k3-cusp-target-images title="The degree-two group and its period image"}

The @{term:def:group/group} $H=R_{\gent}\cap\Orth^+(T_\Co)$ is the universal @{term:def:transport-and-monodromy/monodromy-group} $\Gamma_{\Co,2}$ of @def:gamma-co-groups(5) by @thm:gamma-co-is-the-stack-monodromy. Its @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient has the four cusps of @thm:coble-k3-cusp-target-images; the smooth geometric @{term:def:hsd-period-domain/period} locus is described in @lem:d2-degree-two-base.
:::

::: {.proposition #prop:coble-boundary-modular-cover-degrees title="The degrees and cusp widths of the seven degree-two boundary curves"}

Retain $G=\Orth^+(T_\Co)$ and $H=R_{\gent}\cap G$ of @prop:coble-k3-cusp-descent-group. For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $I$ of $T_\Co$, write
$$
\Lambda_I=\operatorname{im}\qty{\operatorname{Stab}_H(I)\longrightarrow\operatorname{GL}(I)}.
$$
Choose an oriented @{term:def:based-module} of $I$ compatible with the @{term:def:hsd-period-domain/period} component, so that $\operatorname{SL}(I)=\operatorname{SL}_2(\ZZ)$. The compactified modular curve of this @{term:def:hsd-boundary-component} is denoted by $X(\Lambda_I)$; the full modular curve is $X(1)=X(\operatorname{SL}_2(\ZZ))$. Put
$$
\Gamma(2)=\ker(\operatorname{SL}_2(\ZZ)\to\operatorname{SL}_2(\mathbf F_2)),
\qquad
\Gamma_0(2)=\{A\in\operatorname{SL}_2(\ZZ):A_{21}\equiv0\pmod2\}.
$$
The seven planes, indexed by the increasing marked-space @{term:def:group-orbit/orbit} sizes of @thm:coble-integral-marked-flag-incidence(3), have the following boundary @{term:def:group/groups} up to an oriented integral change of @{term:def:based-module}. The @{term:def:degree-of-finite-morphism/degrees} are those of $X(\Lambda_I)\to X(1)$ induced on the normalized closures of the one-dimensional Baily--Borel strata by $\overline{D/H}^{\mathrm{BB}}\to\overline{D/G}^{\mathrm{BB}}$. The numbers in the final column are the ramification indices over the zero-cusp of $X(1)$, labelled by the [source]{.other-sense} zero-cusps using their Sterk @{term:def:codomain-of-a-map/images}.

| Plane @{term:def:index} | Marked-space @{term:def:group-orbit/orbit} size | $\Lambda_I$ | @{term:def:degree-of-finite-morphism/initial-degree} | Sterk label : ramification [index]{.other-sense} |
|---:|---:|:---|---:|:---|
| 0 | 768 | $\Gamma(2)$ | 6 | $2:2,\ 4:2,\ 5:2$ |
| 1 | 1120 | $\operatorname{SL}_2(\ZZ)$ | 1 | $5:1$ |
| 2 | 2688 | $\Gamma_0(2)$ | 3 | $5:1,\ 3:2$ |
| 3 | 3360 | $\operatorname{SL}_2(\ZZ)$ | 1 | $5:1$ |
| 4 | 8064 | $\Gamma_0(2)$ | 3 | $5:1,\ 3:2$ |
| 5 | 24576 | $\Gamma_0(2)$ | 3 | $3:1,\ 4:2$ |
| 6 | 26880 | $\Gamma_0(2)$ | 3 | $5:1,\ 4:2$ |

The full @{term:def:hsd-parabolic-subgroup/parabolic} indices $[\operatorname{Stab}_G(I):\operatorname{Stab}_H(I)]$ are instead the marked-space @{term:def:group-orbit/orbit} sizes in the second column.

:::

::: {.proof}

*The integral action on a boundary plane.* By @thm:plane-transitivity-tco, the underlying unscaled @{term:def:lattice/lattice} is $B=U_1\perp U_2\perp K_0$, $K_0=\langle-1\rangle^7$, and one may transport $I$ to $I_0=\ZZ e_1+\ZZ e_2$ with the @{term:def:dualizable-object/dual} @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} $f_1,f_2$. Transport the distinguished discriminant marking along this same isometry. In this [split]{.other-sense} model each $A\in\operatorname{GL}_2(\ZZ)$ has the integral Levi extension $A\oplus A^{-t}\oplus\operatorname{id}_{K_0}$. The sign of the determinant on $I$ is the sign of the action on the two @{term:def:hsd-period-domain/period} components: for every oriented positive real two-plane $V$, the pairing map $V\to I_\RR^*$ is [invertible]{.other-sense} since $I_\RR^\perp$ contains no positive vector. Its @{term:def:orientation-classes/orientation} sign distinguishes the two components, and under an isometry stabilizing $I$ it changes by the sign of the determinant on $I$. Consequently the positive full @{term:def:group-orbit/stabilizer} induces precisely $\operatorname{SL}(I)$. The @{term:def:codomain-of-a-map/image} of the connected discriminant-kernel @{term:def:hsd-parabolic-subgroup/parabolic} on a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane of an @{term:def:even-lattice} is the subgroup of $\operatorname{SL}(I)$ acting trivially on $(I_\QQ\cap T_\Co^\vee)/I$ [@Zem20, Prop. 3.2 and Thm. 3.4, arXiv:1902.08264v2]. Here $T_\Co=B(2)$ with $B$ unimodular, so primitivity gives $I_\QQ\cap T_\Co^\vee=\frac12 I$, and this @{term:def:codomain-of-a-map/image} is $\Gamma(2)$. In the [split]{.other-sense} model the Levi extensions of matrices congruent to the identity modulo two directly realize this subgroup: they act trivially on $B/2B=A_{T_\Co}$, hence belong to $H$ by @prop:gamma-co-images(3). Thus $\Gamma(2)\leq\Lambda_I\leq\operatorname{SL}(I)$.

The @{term:def:hsd-boundary-component/rational-boundary-component} is one of the two half-planes in $\PP(I_\CC)\setminus\PP(I_\RR)$; the action there factors through the @{term:def:projective-action} of the @{term:def:group-orbit/stabilizer} on $I$ [@AEGS25, Def. 2.9, printed p. 588; @Ste91, §4.1]. Its quotient is the open modular curve. Compactifying it adds the @{term:def:group-orbit/orbits} of rational lines in $I_\QQ$. The map from this compactified curve to the Baily--Borel closure is an @{term:def:isomorphism-of-objects/isomorphism} over the open stratum and identifies only cusps as prescribed by the integral incidence relation; this is the normalization of that closure. The finite-index quotient maps are induced by the identity on the half-plane and extend at the rational boundary points. In particular the curve @{term:def:degree-of-finite-morphism/degree} is $[\operatorname{SL}(I):\Lambda_I]$ because $-\operatorname{id}_I\in\Gamma(2)$ and the generic @{term:def:projective-action/projective} @{term:def:group-orbit/stabilizer} is trivial.

*The action on the three nonzero classes.* Let $J=I/2I\subset B/2B$ (equivalently, the subgroup of half-vector classes in $A_{T_\Co}$), and let $S_I$ be the reduction of $\Lambda_I$ in $\operatorname{SL}(J)\cong S_3$. The @{term:def:group/group} $\Gamma(2)$ is transitive on the @{term:def:saturation/primitive} lines with a given nonzero class in $J$: given @{term:def:saturation/primitive} columns of the same parity, [complete]{.other-sense} each to a determinant-one integral matrix and adjust the second columns by multiples of the first so their reductions agree. The quotient of the two matrices is then in $\Gamma(2)$. It follows that $\Lambda_I$ is the full @{term:def:codomain-of-a-map/inverse-image} of $S_I$, and its cusp set is the set of $S_I$-orbits on $J\setminus\{0\}$. These are precisely the integral flag @{term:def:group-orbit/orbits} over $I$ for $H$. Their distinct endpoint labels and counts are @thm:coble-integral-marked-flag-incidence(3), with the positive-group [comparison]{.other-sense} of @thm:o2-positive-parabolic-families(1). In particular three flags imply $S_I=1$, and two imply $S_I$ is an order-two @{term:def:group-orbit/stabilizer} of one of the three classes.

*The one-flag case.* It remains to distinguish $S_I=S_3$ from a @{term:def:group/cyclic} @{term:def:group/group} of order three when there is just one flag. Write $W=A_{U(2)}$ for the distinguished @{term:def:polarization/nondegenerate} @{term:def:hyperbolic-model/hyperbolic} discriminant plane, transported with $I$; its complement in the @{term:def:two-elementary-isotropic-types/characteristic} perpendicular is $A_{E_8(2)}$ (@prop:coble-cong-point-stabilizer(1)). In a one-flag case all three nonzero elements of $J$ are in the same @{term:def:group-orbit/orbit} under the block @{term:def:group-orbit/stabilizer} of $W$. Their projections to $W$ must all be zero: a rank-one projection would have both a zero and nonzero @{term:def:codomain-of-a-map/image} among them, and a rank-two projection would have the two @{term:def:isotropic-subspace/isotropic} and the one anisotropic nonzero @{term:def:codomain-of-a-map/images} of $W$. Each distinction is invariant under the block @{term:def:group-orbit/stabilizer}. Hence $J\perp W$.

Now use the [split]{.other-sense} model above and put $J=I_0/2I_0$. For the reduction of the unscaled pairing, $J^\perp=J\oplus(K_0/2K_0)$. Since the @{term:def:discquad} is integral on $W$, its projection to $K_0/2K_0$ lies in the even-coordinate-sum hyperplane $V_0$. This hyperplane is @{term:def:polarization/nondegenerate} for the reduced bilinear pairing: its perpendicular in the seven-dimensional coordinate space is the all-ones line, not contained in $V_0$. The projection $W\to V_0$ is @{term:def:injective-map/injective} since $W\cap J=0$ by nondegeneracy of $W$ and $W\perp J$. Thus $W$ is the graph of a linear map from a two-space $W_0\subset V_0$ to $J$.

For $z\in K_0$ of [even]{.other-sense} square, the integral Eichler transvection $E_{e_i,z}$ fixes $I_0$ pointwise and acts on $J^\perp$ modulo two by
$$
x\longmapsto x-(x,z)_B e_i .
$$
This follows from the formula of @thm:coble-plane-stabilizer-image(2); integrality holds because $z^2/2\in\ZZ$. Each linear functional on $W_0$ is a pairing with an element of $V_0$ by nondegeneracy of $V_0$, and each such element has an integral lift of [even]{.other-sense} square in $K_0$. Choose the two functionals to cancel the two graph coordinates. The product of the corresponding transvections therefore moves $W$ onto $W_0$ while fixing $I_0$ pointwise. Every Levi extension of $A\in\operatorname{SL}_2(\ZZ)$ fixes $W_0$ modulo two. Conjugating these extensions back by this product yields integral positive isometries preserving $W$ and $I_0$, inducing all of $\operatorname{SL}(I_0)$. They belong to $H$ by @prop:coble-cong-point-stabilizer(1). This excludes the @{term:def:group/cyclic} order-three alternative. The three cases give the respective @{term:def:group/groups} $\Gamma(2)$, a conjugate of $\Gamma_0(2)$, and the full modular @{term:def:group/group}.

*Widths and labels.* At the rational line [represented]{.other-sense} by a @{term:def:saturation/primitive} column, choose a determinant-one matrix taking the first @{term:def:based-module} vector to that column. In the corresponding half-plane coordinate, the cusp @{term:def:group-orbit/stabilizer} of the full @{term:def:group/group} acts by integer translations and the least positive translation in the subgroup gives the ramification [index]{.other-sense}, since the two local parameters are $\exp(2\pi i\tau/w)$ and $\exp(2\pi i\tau)$ for width $w$ [@DS05, §2.4, pp. 59--61]. Because $\Gamma(2)\leq\Lambda_I$, $w\in\{1,2\}$. Reduction of translation by one is the transposition of the other two nonzero classes fixing the given class. Thus in the trivial-image case all three widths are two; in the order-two case the fixed class has width one and the @{term:def:group-orbit/orbit} of size two has width two; in the full-image case the width is one.

To identify the fixed classes in the order-two cases, use the [complete]{.other-sense} @{term:def:group-orbit/orbit} record computations/reports/coble_834_835_orbit_fibres_run.txt of @thm:coble-integral-marked-flag-incidence(3), not merely its count of @{term:def:signature-two-tits-building/edges}. With $Q=\Orth(q_{T_\Co})$, $P=\operatorname{Stab}_Q(W)$, and $Q_I,Q_f$ the finite @{term:def:codomain-of-a-map/images} of the full plane and incident flag @{term:def:group-orbit/stabilizers}, one has $[Q_I:Q_f]=3$ by the integral Levi action and @thm:coble-integral-marked-flag-incidence(1). The size of the @{term:def:group-orbit/orbit} of a flag under the marked plane @{term:def:group-orbit/stabilizer} on its three classes is
$$
\frac{3\,(\text{flag marked-space orbit size})}
     {\text{plane marked-space orbit size}} .
$$
Indeed the numerator and denominator use the @{term:def:group-orbit/orbit} sizes of $Q_f$ and $Q_I$ on the same $Q/P$ with @{term:def:group-orbit/stabilizers} $Q_f\cap Q'$ and $Q_I\cap Q'$, for the conjugate $Q'$ of $P$ at that marked space. The displayed ratio is $[Q_I\cap Q':Q_f\cap Q']$. These are actual reduced integral @{term:def:group-orbit/stabilizers}; the positive restriction has the same discriminant @{term:def:codomain-of-a-map/images} by @thm:o2-positive-parabolic-families(1). The @{term:def:kernel-cokernel} of reduction on $\operatorname{Stab}_G(I)$ is contained in $\operatorname{Stab}_H(I)$, so the full @{term:def:hsd-parabolic-subgroup/parabolic} @{term:def:index} is $[Q_I:Q_I\cap Q']$, the marked-space @{term:def:group-orbit/orbit} size of the plane.

Similarly the marked-space @{term:def:group-orbit/orbit} size at a line is its $P$-orbit size among the nonzero @{term:def:descent-class/isotropic-classes} multiplied by $|Q_\ell|/|P|=67456/527=128$, by @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} on the two corresponding double-coset actions. Hence the increasing line indices $0,1,2,3$ have Sterk labels $2,3,5,4$ by @thm:orbit-per-cusp. In the [exact]{.other-sense} record the singleton and two-element class @{term:def:group-orbit/orbits} for plane indices $2,4,5,6$ have flag marked-space sizes respectively $(896,1792)$, $(2688,5376)$, $(8192,16384)$ and $(8960,17920)$. Combining these with the endpoint indices in the record gives the table. The @{term:def:degree-of-finite-morphism/degrees} follow from the subgroup indices $6,3,1$ in $\operatorname{SL}_2(\mathbf F_2)$. The @{term:def:degree-of-finite-morphism/degree} sums over the cusp agree with the stated widths in every row.

:::

::: {.theorem #thm:coble-zero-cusp-sterk-two title="Which cusp of $\fentwo$ carries the Coble $0$-cusp: cusps $2$--$5$ for the boundary lattice, cusp $2$ for the chamber"}

Let $\delta = e-f$, $T_\Co = \delta^{\perp\ten}$, $R_{\gent}$ the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\delta)$ in $\Orth(T_\Co)$ (@prop:gamma-co-images(3)), and let $\eta_1,\dots,\eta_5$ be Sterk's five cusp vectors in $\ten = U\oplus U(2)\oplus E_8(2)$, [@Ste91, (4.2.2)--(4.2.3), printed p. 16], whose coordinates and divisibilities are tabulated in @ex:sterk-isotropic-divisibilities.
Then:

1. **Cusp $1$ carries no Coble $0$-cusp.** The pairing $(\eta_1,\delta)=-1$ gives $\eta_1$ @{term:def:lattice-divisibility/divisibility} one in $\ten$. @{term:def:lattice-divisibility/initial-divisibility} is constant on its @{term:def:group-orbit/orbit}, and every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} in $\eta(T_\Co)$ has @{term:def:lattice-divisibility/divisibility} two in $\ten$ (@prop:cusp-map-not-onto).
2. The four cusp @{term:def:lattice/lattices}. For $k=2,3,4,5$, the vector $\eta_k$ is @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic}, lies in $T_\Co=\delta^{\perp\ten}$, and has @{term:def:lattice-divisibility/divisibility} two in $\ten$. Its boundary @{term:def:lattice/lattice} is
   $$
   K_{\eta_k}=\eta_k^{\perp T_\Co}/\ZZ\eta_k
   \cong I_{1,8}(2)
   \cong\langle2\rangle\oplus E_8(2)=(9,9,1)_1.
   $$
   It has @{term:def:rank-of-free-module/rank} nine, determinant $512$, @{term:def:signature} $(1,8)$, and two-elementary invariants $a=9$, $\delta=1$. These are the four zero-dimensional cusps for $H=R_{\gent}\cap O^+(T_\Co)$, with no splitting on passage to the positive @{term:def:group/group} (@thm:o2-positive-parabolic-families). All four map to the unique zero-dimensional cusp of
   $$
   F^{\mathrm{un}}_\Co=\Omega(T_\Co)/O(T_\Co)
     =\bD(T_\Co)/O^+(T_\Co),
   $$
   where $\Omega(T_\Co)$ has both @{term:def:hsd-period-domain/period} components and $\bD(T_\Co)$ is the chosen component. The period-lattice inclusion induces no @{term:def:cells/morphism} from its Baily--Borel compactification to either $\overline{\fentwo}^{\mathrm{BB}}$ or $\bbcpt{\fttz}$ (@prop:unpolarized-coble-k3-cusp-nondescend). The largest subgroup of $O^+(T_\Co)$ admitting the cusp assignment is $H$ (@prop:coble-k3-cusp-descent-group), which is the universal degree-two @{term:def:transport-and-monodromy/monodromy-group} $\Gamma_{\Co,2}$ (@thm:gamma-co-is-the-stack-monodromy).
3. **The chamber singles out cusp $2$.** Fix $k\in\theset{2,3,4,5}$, put $v=\eta_k$, and write $K_v = (v^{\perp\ten}\intersect\delta^{\perp\ten})/\ZZ v$ for the boundary @{term:def:lattice/lattice} of (2). Among Sterk's printed @{term:not:coxeter-polytope-faces/walls} at that cusp exactly one is a rational multiple of $\delta$ --- the printed $\alpha_{10} = e-f$ at cusp $2$, and the printed $f-e$ at cusps $3$, $4$ and $5$ --- and it is a @{term:def:facet-maximal-face/facet} of the printed chamber. The trace of that chamber on $\delta^\perp$, transported to $K_v$, is a @{term:def:closed-cone/cone} whose @{term:def:facet-maximal-face/facets} are exactly the traces of the other printed @{term:not:coxeter-polytope-faces/walls}: there are $9$, $11$, $10$ and $13$ of them at cusps $2$, $3$, $4$ and $5$, each carries an [exact]{.other-sense} vector of positive square on it that satisfies every other non-proportional inequality strictly, and no two of the @{term:not:coxeter-polytope-faces/walls} name the same hyperplane of $K_v$. So these are numbers of @{term:def:facet-maximal-face/facets}, and not only numbers of printed @{term:not:coxeter-polytope-faces/walls}.
   The counts do not depend on the choice of chamber of $W_v = W(\Gamma_{\En,2,v})$: every chamber whose closure meets $\delta^\perp$ in a @{term:def:facet-maximal-face/facet} gives the trace of the printed chamber at a printed $(-2)$-wall, and each printed $(-2)$-wall gives that cusp's count, by the reduction in the proof; that the printed chamber is a fundamental chamber for $W(\Gamma_{\En,2,v})$ and not merely a @{term:def:closed-cone/cone} with the printed diagram is [@AEGS25, Lemma 3.8], whose maximal-dimension hypothesis the proof checks. The count is $9$ at the one $(-2)$-wall $\alpha_{10}$ of cusp $2$, $11$ at each of the printed @{term:not:coxeter-polytope-faces/walls} $8$ and $12$ of cusp $3$ (that is $\alpha_9$ and $\alpha_{13}$), $10$ at each of the printed @{term:not:coxeter-polytope-faces/walls} $8$ and $10$ of cusp $4$ ($\alpha_9$ and $\alpha_{11}$), and $13$ at each of the printed @{term:not:coxeter-polytope-faces/walls} $11$, $12$, $13$ and $14$ of cusp $5$ ($\alpha_{11},\alpha_{12},\alpha_{13},\alpha_{14}$); each of the nine trace @{term:def:lattice/lattices} has $\abs{\det}=512$, Smith invariants nine $2$s and @{term:def:lattice-coparity} $\delta=1$, so by the uniqueness clause of @thm:two-elementary-classification each is again $(9,9,1)_1$; the determinant alone would not decide that, and the Smith data and the discriminant form are what the record computes.
   At cusp $2$ the nine traces are eight vectors of square $-4$ and one of square $-2$, their Gram matrix is entry by entry the matrix of the bond list of @thm:coble-cusp-chamber --- the tree with arms of [lengths]{.other-sense} $1$, $2$ and $5$ at its branch vertex, the @{term:not:coxeter-polytope-faces} of square $-2$ at the end of the long arm, every bond of label $3$ except the last bond of the long arm, of label $4$ --- they are a $\ZZ$-basis of $K_v$ --- their coordinates in the @{term:def:saturation/saturated} $\ZZ$-basis of $K_v$ form an integral matrix of determinant $\pm1$ --- whereas $K_v^*$ has determinant $1/512$ and is not what they span, and their Gram matrix has determinant $512 = \abs{\det K_v}$. The @{term:def:closed-cone/cone} they bound has nine extreme rays, one of them @{term:def:isotropic-subspace/isotropic}, which is the simplex with eight finite and one ideal vertex recorded in @thm:coble-cusp-chamber. Two @{term:def:closed-cone/cones} whose @{term:def:facet-maximal-face/facet} normals have the same Gram matrix are isometric, by the linear map taking one list of normals to the other. Here that map is integral in both directions: the traced normals are a $\ZZ$-basis of $K_v$, and the chamber's simple roots are one too, because the common Gram matrix has determinant $512 = \abs{\det K_v}$ and so spans a sublattice of @{term:def:index} one. The trace at cusp $2$ is therefore the Coble chamber of @thm:coble-cusp-chamber as a chamber in the integral @{term:def:lattice/lattice} $K_v$, and by [@AN06, Thm. 3.1 and Table 1] that chamber is the chamber of the @{term:def:reflection} $W^{(2,4)}(K_v)$.
   At cusps $3$, $4$ and $5$ the traces have $11$, $10$ and $13$ @{term:def:facet-maximal-face/facets}, so none of those three @{term:def:closed-cone/cones} is isometric to the nine-facet @{term:def:closed-cone/cone} at cusp $2$, and no two of them are isometric to one another. Hence cusp $2$ is the unique one of the four cusps of $\fentwo$ that carry a Coble $0$-cusp whose local @{term:def:reflection-in-a-vector/reflection} chamber at the Coble @{term:not:coxeter-polytope-faces} is the Coble chamber.
4. Cusp $2$ is also the unique one of @{term:def:lattice-divisibility/divisibility} $2$ in $\tdp$. $\divisibility_{\tdp}(\eta_2) = 2$ while $\divisibility_{\tdp}(\eta_k) = 1$ for $k = 3,4,5$, so cusp $2$ alone maps to the $(18,0,0)_1$ cusp of $\bbcpt{\fttz}$ and cusps $3$, $4$, $5$ to $(18,2,0)_1$ ([@AEGS25, §3.1, printed p. 589; Lem. 3.2, printed p. 590; §3.8 with Lems. 3.9--3.10, printed pp. 594--595]).
   Its vector is $\eta_2 = e' = v_1$ of @lem:divisibilityTcoOne, the $U(2)$ generator of $T_\Co$. That vector is a chosen representative: $\ZZ e'$ is one line of the $H$-orbit of (3) over the two-element class type $\theset{u_1,u_2}$, and $\Orth(T_\Co)$ is transitive on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines (@thm:unpolarized-cusps), so neither $e'$ nor its line is determined by an @{term:def:group-orbit/orbit}.
5. @{term:def:dual-complex/initial-dual-complexes} of the AEGS quotients. At each of cusps $2$ to $5$, the AEGS Enriques dlt quotient has $\Gamma(\mcz_0)\cong\Dc^2$; at cusp $1$ it has $\RP^2$ (@ex:fen2_five_cusps; [@AEGS25, Proposition 4.8(1)--(2), pp. 603--604]). The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:codomain-of-a-map/image} of a Coble cusp excludes cusp $1$ by (1), but the disc topology cannot distinguish cusps $2$, $3$, $4$, $5$. Its transfer to the specified direct Coble degeneration requires the actual compatible geometric construction, including the retained root, @{term:def:endomorphism-monoid/involution} and divisor, in research#738/#666/#669.
:::

::: {.proof}

The integral calculations for (1), (2) and (4) are in `computations/reports/coble_672-zero-cusp-sterk-two-run.txt`, in the @{term:def:base-scheme/bases}
$$
T_\Co=\langle2\rangle\oplus U(2)\oplus E_8(2),\qquad
T_\En=U\oplus U(2)\oplus E_8(2),\qquad
T_{\mathrm{dP}}=U\oplus U(2)\oplus E_8^{\oplus2}.
$$
The chamber calculation uses Sterk's @{term:not:coxeter-polytope-faces} vectors in `computations/scripts/sterk-enriques-cusps/sterk_cusp_diagrams.sage`, reproduced in `computations/reports/sterk-cusp-diagrams-run.txt`; the [exact]{.other-sense} @{term:def:facet-maximal-face/facet} computations are in `computations/reports/coble_772-cusp-chamber-trace.py`.

For (1) and the @{term:def:lattice-divisibility/divisibility} of (2): $\delta^2 = -2$ and $\divisibility_{\ten}(\delta) = 1$, and $\delta^{\perp\ten}$ — the perpendicular of the line $\ZZ\delta$ — is isometric to $T_\Co$, of @{term:def:rank-of-free-module/rank} $11$, determinant $-2048$ and @{term:def:signature} $(2,9)$.
The pairing of $\eta_1$ with $\delta$ is $-1$, so $\eta_1$ is not a vector of $T_\Co$; for $k=2,3,4,5$ the pairing is $0$ and the @{term:def:lattice-divisibility} in $\ten$ is $2\ZZ$.

For (2): $\eta_k$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of $T_\Co$, so @cor:tco-isotropic-splitting identifies the boundary @{term:def:lattice/lattice} $\eta_k^{\perp T_\Co}/\ZZ\eta_k$ with the @{term:def:form-twist} $\latI_{1,8}(2) = \generators{2}\oplus\generators{-2}^{\oplus8}$. That [twist]{.other-sense} is @{term:def:even-lattice/even}, of @{term:def:rank-of-free-module/rank} $9$, of determinant $\pm 2^9$ and of @{term:def:signature} $(1,8)$; its @{term:def:metric-dual/discriminant-group} is $(\bZ/2)^9$, one $\bZ/2$ from each of the nine rank-one summands, so $a = 9$; and half a generator of the $\generators{2}$ summand has discriminant value $\tfrac12\bmod2\bZ$, so $\delta = 1$ in the sense of @thm:two-elementary-classification. The @{term:def:lattice/lattice} $\generators{2}\oplus E_8(2)$ has the same @{term:def:rank-of-free-module/rank}, determinant, @{term:def:signature}, @{term:def:metric-dual/discriminant-group} and nonintegral discriminant value, hence the same invariants $(9,9,1)$; both are @{term:def:definiteness/indefinite}, and the uniqueness clause of @thm:two-elementary-classification, which is [@Nik80, Thm. 3.6.2, printed p. 144], gives $\latI_{1,8}(2)\iso\generators{2}\oplus E_8(2) = (9,9,1)_1$.
That each is a $0$-cusp of $\bD(T_\Co)/R_{\gent}$ over the cusp named by the same vector is @lem:cusp-map-of-a-period-lattice-embedding applied to $\bD(T_\Co)\subset\bD(\ten)$ with $R_{\gent}\subseteq\gent$; the equivariance it asks for is the definition of $R_\gent$ as the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\delta)$ in $\Orth(T_\Co)$ (@def:gamma-co-groups).
Cusp $4$ has two printed representatives, (4.2.3)'s and the one its chamber is drawn at [@Ste91, Fig. 10]; both are in $T_\Co$, both have @{term:def:lattice-divisibility/divisibility} $1$ in $\tdp$, and the swap of $e$ with $f$ and of $e'$ with $f'$ is an isometry of $\ten$ carrying one to the other and preserving $\ZZ\delta$, so the two choices give isometric Coble boundary data.

The @{term:not:coxeter-polytope-faces/walls}, and the Coble @{term:not:coxeter-polytope-faces} at each cusp. Sterk prints the @{term:not:coxeter-polytope-faces/walls} of each cusp chamber as vectors of $\ten$: at cusp $2$ the ten vectors $\alpha_1,\dots,\alpha_8$, $\alpha_9 = \bar\alpha_8+2f$ and $\alpha_{10} = e-f$ [@Ste91, §4.3.6]; at cusp $3$ the twelve vectors $\alpha_1,\dots,\alpha_7,\alpha_9,\dots,\alpha_{13}$ [@Ste91, §4.3.7]; at cusp $4$ the eleven vectors $\alpha_2,\dots,\alpha_{12}$, the chamber being drawn at the representative $2e'+f'+\bar\alpha_1$ [@Ste91, §4.3.8]; and at cusp $5$ the fourteen vectors $\alpha_2,\alpha_4,\dots,\alpha_8,\bar\alpha_1,\bar\alpha_8,\alpha_9,\dots,\alpha_{14}$ of [@Ste91, §4.3.9] --- here and in the cusp-$2$ list $\bar\alpha_i$ is Sterk's dual-basis vector of the $E_8(-2)$ summand, not a projection, while $\alpha'$ denotes the projection of this proof. Their Gram matrices are the printed diagrams, with $10$, $12$, $11$ and $14$ nodes, and those diagrams are the @{term:def:coxeter-diagram/coxeter-diagrams} of the @{term:def:reflection-group/reflection-groups} $W(\Gamma_{\En,2,e})$ at the cusps [@AEGS25, Cor. 3.12]. That each printed list is the @{term:def:facet-maximal-face/facet} set of the chamber it describes is [@AEGS25, Lemma 3.8], whose hypothesis is checked below, and not the corollary, which classifies the five diagrams. The record `computations/reports/coble_772-cusp-chamber-trace.py` decides the same thing directly, by the [exact]{.other-sense} @{term:def:facet-maximal-face/facet} test given below.
At each of the four cusps exactly one printed @{term:not:coxeter-polytope-faces} is a rational multiple of $\delta$: $\alpha_{10} = \delta$ at cusp $2$, and $\alpha_9 = f-e$ at cusps $3$ and $4$ and $\alpha_{11} = f-e$ at cusp $5$. Each is a @{term:def:facet-maximal-face/facet} of the printed chamber, so the trace of the chamber on its hyperplane is that @{term:def:facet-maximal-face/facet} and is full-dimensional in $\delta^\perp$. The record checks the @{term:def:facet-maximal-face/facet} property on each printed chamber before cutting, so the cut is never a slice through the interior of a chamber.

The projection to the boundary @{term:def:lattice/lattice}. Write $\alpha' = \alpha+\tfrac12(\alpha,\delta)\delta$ for the projection to $\delta^\perp$; it is integral because $\delta^2 = -2$ and every printed @{term:not:coxeter-polytope-faces} pairs $0$ or $\pm2$ with $\delta$, and the ambient pairing gives $(\alpha')^2 = \alpha^2+\tfrac12(\alpha,\delta)^2$ and $(\alpha',\beta') = (\alpha,\beta)+\tfrac12(\alpha,\delta)(\beta,\delta)$. The class of $\alpha'$ in $K_v = (v^{\perp\ten}\intersect\delta^{\perp\ten})/\ZZ v$ is the normal of the trace of the @{term:not:coxeter-polytope-faces} $\alpha^\perp$ on $\delta^\perp$, and the trace of the chamber is $\{x\in K_v : (x,\alpha_i')\ge0 \text{ for all } i\}$, the class of $\delta$ itself being zero.

The @{term:def:facet-maximal-face/facets} of the trace. In a full-dimensional pointed rational @{term:def:closed-cone/cone} of dimension nine, every extreme ray is the intersection of eight independent supporting hyperplanes. An inequality defines a @{term:def:facet-maximal-face/facet} exactly when the extreme rays on its hyperplane span dimension eight. Applying this test in $K_v$ gives $9,11,10,13$ @{term:def:facet-maximal-face/facets} at cusps $2,3,4,5$. For each @{term:def:facet-maximal-face/facet}, the sum of its extreme rays has positive square and satisfies every other nonproportional inequality strictly; the vectors are recorded in `computations/reports/coble_772-cusp-chamber-trace.py`.

Two projected @{term:not:coxeter-polytope-faces/walls} name the same hyperplane of $K_v$ exactly when their classes are proportional over $\QQ$ in $K_v$, not in the ambient coordinates: classes differing by an integral multiple of $v$ are one class, and the record tests proportionality after the quotient by $v$. At none of the four cusps are two projected @{term:not:coxeter-polytope-faces/walls} proportional, so no two of them are identified in these counts. The equality $b(x,y)^2=q(x)q(y)$ says that the two-by-two Gram matrix is singular: at cusp $3$ a projected pair has $q(x) = q(y) = -2$ and $b(x,y) = 2$, and the two are linearly independent, while cusp $5$ has two such pairs.

*The chamber at cusp $2$.* The nine traces are $\alpha_1,\dots,\alpha_8$ and $\alpha_9' = \alpha_9+\delta$: the first eight are the simple roots of $E_8(2)$ and the ninth is the printed $\alpha_9$ moved by $\delta$, so its square is $-4+2 = -2$ and its pairing with $\alpha_8$ is $2$. Their Gram matrix is, entry by entry, the matrix of the bond list of @thm:coble-cusp-chamber: the tree with arms of [lengths]{.other-sense} $1$, $2$ and $5$ at its branch vertex, the bond at the end of the long arm of label $4$, every other bond of label $3$, and the @{term:not:coxeter-polytope-faces} of square $-2$ at the end of the long arm. The nine normals span $K_v$: in the quotient @{term:def:based-module} $\{e+f,\alpha_1,\dots,\alpha_8\}$ of $K_v$ that the record exhibits --- the first vector of square $2$ and @{term:def:orthogonal-complement/orthogonal} to the other eight, which carry the $E_8$ bonds and square $-4$, so that the Gram matrix of $K_v$ in that @{term:def:based-module} is, entry by entry, that of $\generators{2}\oplus E_8(2)$ --- their coordinates form an integral matrix of determinant $1$. They are therefore a $\ZZ$-basis of $K_v$ and not of $K_v^*$, whose Gram matrix is the inverse and has determinant $1/512$. Each of the nine is a root: the eight of square $-4$ have $(n,K_v) = 2\ZZ$ and the one of square $-2$ has $(n,n) = -2$, so the criterion of [@AEGS25, §3.4] --- that twice the @{term:def:lattice-divisibility} of $n$ lie in $(n,n)\ZZ$ --- holds for all nine. Primitivity alone would not do it: a vector of square $-2$ or $-4$ in an @{term:def:even-lattice} is @{term:def:saturation/primitive}, and it is the @{term:def:lattice-divisibility/divisibility} that makes a $(-4)$-vector a root. Since the map taking the chamber's simple roots to the nine traced normals is integral in both directions, it is an integral isometry of the @{term:def:lattice/lattice}, and the identification is one of @{term:def:reflection-in-a-vector/reflection} chambers in $K_v$ and not merely of @{term:def:closed-cone/cones} in its real span.

The chamber $C_v$ is the intersection of the ambient chamber for $W(\Gamma_{\mathrm{dP},v})$ with the Enriques cusp subspace. Its dimension is ten, as shown by the @{term:def:facet-maximal-face/facet} calculation. Thus the maximal-dimension hypothesis of [@AEGS25, Lemma 3.8] holds, and $C_v$ is a fundamental chamber for $W(\Gamma_{\En,2,v})$; its diagram is among the five of [@AEGS25, Cor. 3.12].

For the @{term:def:lattice/lattice} $(9,9,1)_1$, [@AN06, Thm. 3.1 and Table 1, entry $N=10$] gives the full $W^{(2,4)}$-chamber with $g=2$, $k=0$ and the same nine-root Gram matrix. That matrix has determinant $512=\abs{\det K_v}$, so both its simple roots and the nine traced normals form integral @{term:def:based-module/bases}. The map between the @{term:def:based-module/bases} is an integral isometry carrying the two chambers to each other.

*Independence of the chamber.* Let $g\in W(\Gamma_{\En,2,v})$ and suppose $gC_v\cap\delta^\perp$ is a @{term:def:facet-maximal-face/facet}. Then
$$
(g^{-1}\delta)^\perp=\alpha_i^\perp
$$
for a @{term:not:coxeter-polytope-faces} normal $\alpha_i$ of $C_v$. Thus $g^{-1}\delta=t\alpha_i$ for $t\in\QQ^\times$, and $-2=t^2\alpha_i^2$. If $\alpha_i^2=-4$, this requires the impossible rational square $t^2=1/2$. Hence $\alpha_i^2=-2$ and $t=\pm1$. The isometry $g^{-1}$ identifies the trace with $C_v\cap\alpha_i^\perp$.

The relevant $(-2)$-walls are $\alpha_{10}$ at cusp $2$; $\alpha_9,\alpha_{13}$, numbered $8,12$, at cusp $3$; $\alpha_9,\alpha_{11}$, numbered $8,10$, at cusp $4$; and $\alpha_{11},\ldots,\alpha_{14}$ at cusp $5$. For each such normal $d$, take the trace in
$$
(v^{\perp\ten}\cap d^{\perp\ten})/\ZZ v
$$
with projected normals
$$
\bar w=w+\tfrac12(w,d)d,\qquad
\bar w^2=w^2+\tfrac12(w,d)^2.
$$
The pairings $(w,d)$ are [even]{.other-sense}, so these projections are integral. Their nonzero squares are $-2$ or $-4$, hence they are @{term:def:saturation/primitive} in the @{term:def:even-lattice/even} quotient @{term:def:lattice/lattice}. At cusp $2$, the eight square-$-4$ normals have @{term:def:lattice-divisibility/divisibility} two, giving integral @{term:def:reflection-in-a-vector/reflections} by the criterion used above.

The @{term:def:facet-maximal-face/facet} calculation at all nine @{term:not:coxeter-polytope-faces/walls} gives the same count at every @{term:not:coxeter-polytope-faces} of a fixed cusp: $9,11,10,13$, respectively. Each trace @{term:def:lattice/lattice} has determinant $512$, Smith invariants nine $2$'s and @{term:def:lattice-coparity} one, so is $(9,9,1)_1$ by @thm:two-elementary-classification. Thus the count is independent of the chamber.

*The other three cusps.* The traces at cusps $3$, $4$ and $5$ have $11$, $10$ and $13$ @{term:def:facet-maximal-face/facets}. A linear isometry of @{term:def:closed-cone/cones} carries @{term:def:facet-maximal-face/facets} to @{term:def:facet-maximal-face/facets}, so the count $9$ excludes an isometry with the trace at cusp $2$, and the three counts being pairwise different excludes an isometry between any two of them. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:reflection/reflection-groups} of all four chambers are identified in @thm:coble-four-arithmetic-cusp-groups.

For (4), the @{term:def:lattice-divisibility/divisibility} in $\tdp$ is that of the @{term:def:codomain-of-a-map/image} under the library's $\ten\injects\tdp$ embedding, and its ideal is $2\ZZ$ for cusp $2$ and $\ZZ$ for cusps $1,3,4,5$; the record also reduces the @{term:def:codomain-of-a-map/image} at each cusp and confirms by isometry that cusp $2$'s is $U\oplus E_8^{\oplus2}=(18,0,0)_1$ and cusps $1,3,4,5$'s are $U(2)\oplus E_8^{\oplus2}=(18,2,0)_1$.
The two $0$-cusps of $\bbcpt{\fttz}$ are distinguished by $\divisibility_{\tdp}\in\theset{1,2}$ [@AEGS25, §3.1, printed p. 589], and the map on $0$-cusps of $\fentwo\to\fttz$ reads off those divisibilities [@AEGS25, Lem. 3.2 and its proof, printed p. 590].

For (5), [@AEGS25, Proposition 4.8(1)--(2), pp. 603--604] gives the stated @{term:def:dual-complex/dual-complexes} for its Enriques dlt quotients. Items (1)--(2) identify the four @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:codomain-of-a-map/image} cusps and exclude cusp $1$.
:::

::: {.remark #rmk:coble-zero-cusp-sterk-two title="Boundary lattices and cusp chambers"}

All four degree-two cusps have boundary @{term:def:lattice/lattice} $(9,9,1)_1$, while their @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:reflection-in-a-vector/reflection} chambers have $9$, $11$, $10$ and $13$ @{term:def:facet-maximal-face/facets}. Their AEGS quotient @{term:def:dual-complex/dual-complexes} are all discs. The chamber and the embedded cusp data distinguish these four cusps [even]{.other-sense} though the abstract @{term:def:lattice/lattice} and dual-complex topology agree.
:::

## Terminal Coble surfaces

::: {#def:terminal-coble-surface .definition title="Terminal" defines="terminal Coble surface; terminal|terminal; terminal-coble-surfaces|terminal Coble surfaces; initial-terminal|Terminal"}

A @{term:def:coble-surface} is @{term:def:terminal-coble-surface/terminal} when it is not the @{term:def:codomain-of-a-map/image} of any birational but not biregular @{term:def:cells/morphism} from another @{term:def:coble-surface} (see [@DZ99, §1.1]).
:::

::: {.example #ex:terminal-coble-one-boundary title="The plane sextic with one boundary component"}
In the one-component case of @thm:coble-smooth-antibicanonical-is-a-plane-blowup, the surface is the blowup of the plane at the ten double points of a sextic, including infinitely near points when necessary. The unique smooth bi-anticanonical curve has square $-4$ by that theorem. The converse in [@DZ99, Prop. 6.4(2)] therefore gives terminality (@def:terminal-coble-surface).
:::
