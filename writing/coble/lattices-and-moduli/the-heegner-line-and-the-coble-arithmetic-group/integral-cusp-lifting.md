# Integral cusp lifting {#sec-cusp-lifting}

Let $T_\Co = B(2)$ with $B\cong\latI_{2,9}$ (@prop:tco-as-twist), so that $\Orth(T_\Co) = \Orth(B)$, $T_\Co^\# = \tfrac12T_\Co$ and $A_{T_\Co} = B/2B$; write $\rho = \rho_{T_\Co}$ and $q = q_{T_\Co}$.

::: {.lemma #lem:isotropic-classes-lift title="The classes of primitive isotropic vectors"}

1. For a @{term:def:saturation/primitive} isotropic $v\in T_\Co$ the class $[v/2]\in A_{T_\Co}$ is nonzero and isotropic, and $\rho(g)[v/2] = [gv/2]$ for $g\in\Orth(T_\Co)$.
2. The classes $[v/2]$ of the @{term:def:saturation/primitive} isotropic $v\in T_\Co$ are exactly the $527$ nonzero isotropic classes (@def:descent-class) of $A_{T_\Co}$, and these form one $\Orth(q)$-orbit.
:::

::: {.proof}

(1) $q([v/2]) = v^2/4 = 0$, and $[v/2]\neq0$ because a primitive vector of $B$ does not lie in $2B$. The equivariance is the definition of $\rho$.

(2) An isotropic class lies in the subgroup $A^0$ of @prop:coble-discriminant-group: $A_{T_\Co}=\ZZ k\perp A^0$ with $q(k)=\tfrac12$, so a class outside $A^0$ is $k+a$ with $q(k+a)=\tfrac12+q(a)\in\tfrac12+\ZZ/2\ZZ$, never $0$. Also $A^0\cong A_{E_{10}(2)} = A_{U(2)}\perp A_{E_8(2)}$, with $\Orth(q)\iso\Orth(q_{A^0})$ by restriction. So by @lem:coble-discriminant-blocks(2) the nonzero isotropic classes number $527$ and form one $\Orth(q)$-orbit.

*The full discriminant surjectivity.* The representation $\rho_{T_\Co}\colon\Orth(T_\Co)\too\Orth(q_{T_\Co})$ is surjective. This is Nikulin's theorem for an even indefinite $2$-elementary @{term:def:lattice/lattice}, applied to $T_\Co=B(2)$: [@Nik80, Theorem 3.6.3] (@thm:two-elementary-surjectivity). It is the surjectivity onto the orthogonal group of the full discriminant group $A_{T_\Co}=B/2B$; the surjectivity for the complement $K(2)$ is a separate instance.

*Every class occurs.* Let $S\definedas\theset{[v/2] : v\in T_\Co\ \text{primitive isotropic}}$. The set $S$ is nonempty: in the [diagonal]{.other-sense} model $B=\latI_{2,9}$ the vector $e_0+e_2$ has $e_0^2=1$, $e_2^2=-1$ and @{term:def:saturation/primitive} coordinates, so it is a @{term:def:saturation/primitive} isotropic vector (@def:isotropic-subspace) of $B=T_\Co$. By (1) each element of $S$ is a nonzero isotropic class. For $g\in\Orth(T_\Co)$ and $v$ @{term:def:saturation/primitive} isotropic, $gv$ is @{term:def:saturation/primitive} isotropic and $[gv/2]=\rho_{T_\Co}(g)[v/2]$ by (1); since $\rho_{T_\Co}$ is onto, $S$ is stable under all of $\Orth(q)$. A nonempty $\Orth(q)$-stable subset of the single orbit (@def:group-orbit) of @lem:coble-discriminant-blocks(2) is that orbit. Therefore $S$ is exactly the $527$ nonzero isotropic classes, and these form one $\Orth(q)$-orbit.
:::

::: {.lemma #lem:cusp-vector-stabilizer-image title="The stabilizer of a primitive isotropic vector"}

Let $v\in T_\Co$ be @{term:def:saturation/primitive} isotropic and $c = [v/2]$. Then

1. $\rho\qty{\Stab_{\Orth(B)}(v)} = \Stab_{\Orth(q)}(c)$;
2. $\Stab_{\Orth(B)}(v)\intersect\ker\rho$ contains an element outside $\Orth^+(B)$.
:::

::: {.proof}

By @lem:odd-unimodular-isotropic-splitting(1), $B = P\perp K$ with $v\in P\cong\latI_{1,1}$ and $K\cong\latI_{1,8}$, and $v^{\perp} = \ZZ v\perp K$, so $v^\perp/v\cong K$. Write $P=\ZZ v\oplus\ZZ w$ with $(v,w)=1$.

*The parabolic decomposition.* Let $P_v=\Stab_{\Orth(B)}(v)$ and $K_{\mathrm{ev}}\definedas\theset{k\in K : k^2\in2\ZZ}$, a sublattice of @{term:def:index} $2$ in $K$. For $k\in K_{\mathrm{ev}}$ define, after [@Eic74, eq. (3.2)],
$$
E(v,k)(x)\definedas x-(x,k)v+(x,v)k-\tfrac12(k,k)(x,v)v .
$$
This is the Eichler transvection $t(v,k)$ of [@GHS08, §3.1, equation (4)], written for the integral form of $B$; GHS08 state it for an even lattice, $B$ is odd, and the coefficient $\tfrac12(k,k)$ is an integer exactly because $k\in K_{\mathrm{ev}}$, which is the integrality criterion of @prop:eichler-integrality-criterion at $\divisibility_B(v)=1$. Since $(x,k),(x,v)\in\ZZ$ as well, $E(v,k)$ is integral, and $E(v,k)(v)=v$, so $E(v,k)\in P_v$. Thus $P_v$ contains $\Orth(K)$, acting trivially on $P$, and the transvections $E(v,k)$ for $k\in K_{\mathrm{ev}}$.

*The unipotent radical.* Every $g\in P_v$ acting trivially on $v^\perp/v$ is $E(v,k)$ for a unique $k\in K_{\mathrm{ev}}$. Indeed, $g(v)=v$ and $g(y)=y+\lambda(y)v$ for $y\in K$, with $\lambda$ an additive map $K\to\ZZ$; and $g(w)=w+\alpha v+k$ with $k\in K$ and $\alpha\in\ZZ$, the coefficient of $w$ being $(g(w),v)=(w,v)=1$. Preservation of the form gives $(g(w),g(y))=(w,y)+(k,y)+\lambda(y)$, hence $\lambda(y)=-(y,k)$, and $(g(w),g(w))=(w,w)+k^2+2\alpha=(w,w)$, hence $\alpha=-\tfrac12(k,k)$ and $k\in K_{\mathrm{ev}}$. Then $g=E(v,k)$, and $E(v,k)(w)=w-\tfrac12(k,k)v+k$ shows that $k$ is determined by $g$. By [@GHS08, equation (5)], $E(v,k)E(v,k')=E(v,k+k')$ and $E(v,xv)=\id$, so $k\mapsto E(v,k)$ is an @{term:def:isomorphism-of-objects/isomorphism} from $K_{\mathrm{ev}}$ onto the unipotent radical $U$ of $P_v$. Every $g\in P_v$ differs from the lift $\id_P\oplus\bar g\in\Orth(K)$ of its induced isometry $\bar g\in\Orth(v^\perp/v)$ by an element of $U$, so $P_v=\Orth(K)\,U$ with $\Orth(K)\cap U=1$.

*The image of $U$.* For $y\in K$, $E(v,k)(y)=y-(y,k)v\equiv y\pmod{\ZZ v}$; hence $\rho(E(v,k))$ acts trivially on $c^\perp/c\cong K/2K$ and lies in the @{term:def:kernel-cokernel} $N$ of $\Stab_{\Orth(q)}(c)\to\Orth(c^\perp/c)$. Moreover $E(v,k)\equiv\id\pmod{2B}$ if and only if $k\in2K$: the $K$-component of $E(v,k)(w)-w$ is $k$, and $k\in2K$ makes $(y,k)$ and $\tfrac12(k,k)$ even for every $y\in K$. So $\rho$ induces an @{term:def:isomorphism-of-objects/isomorphism} $K_{\mathrm{ev}}/2K\iso\rho(U)$. The quotient $K_{\mathrm{ev}}/2K$ has order $2^8$: $K/2K$ is $9$-dimensional and $k\mapsto k^2\bmod2$ is a nonzero linear form on it, because $K$ is odd and represents $1$.

*The Levi image.* The inclusion $\Orth(K)\subset P_v$ acts by the prescribed isometry of $K$ on $v^\perp/v=K$, and the composite $\Orth(K)\subset P_v\xrightarrow{\rho}\Orth(q)$ is the discriminant representation of $K(2)$ on $c^\perp/c=K/2K$. The @{term:def:lattice/lattice} $K(2)$ is even, indefinite and $2$-elementary of rank $9$, so this representation is onto by [@Nik80, Theorem 3.6.3] (@thm:two-elementary-surjectivity). Moreover $q_{K(2)}\iso q|_{c^\perp/c}$: the class of $y\in K$ in $c^\perp/c$ corresponds to $y/2\in A_{K(2)}$, and both forms take there the value $\tfrac12(y,y)_B$, the form of $T_\Co$ being twice that of $B$. Therefore $\rho(P_v)$ maps onto $\Stab_{\Orth(q)}(c)/N$.

*The kernel.* By @lem:isotropic-classes-lift(2) and @prop:coble-discriminant-group, $\abs{\Stab_{\Orth(q)}(c)}=\abs{\Orth(q)}/527$, and $\abs{\Orth(c^\perp/c)}=348\,364\,800$. For the identification, $q_{K(2)}$ takes values in $\ZZ/2\ZZ$ exactly on the hyperplane $H=K_{\mathrm{ev}}/2K$, of dimension $8$, and on $H$ it is an $\bF_2$-valued form with nondegenerate polar form: $H^\perp$ is spanned by the characteristic class $n$, with $b(n,h)\equiv h^2\pmod2$ equal to $0$ for $h\in H$, and $n\notin H$. To identify the form on $H$, use that $K$ is odd unimodular of signature $(1,8)$, hence isometric to $\generators{1}\oplus E_8(-1)$ by @thm:indefinite-unimodular-classification: a vector $ae+y$ with $e^2=1$ and $y\in E_8(-1)$ has square $a^2+y^2$, even exactly when $a$ is even, so $K_{\mathrm{ev}}=2\ZZ e\oplus E_8(-1)$ and $2K=2\ZZ e\oplus 2E_8(-1)$, and
$$
H=K_{\mathrm{ev}}/2K\cong E_8(-1)/2E_8(-1),\qquad q_H(y)=\tfrac12 y^2_{E_8(-1)}=-\tfrac12 y^2_{E_8}=\bar q_{E_8}(y)\ \text{in }\ZZ/2\ZZ .
$$
By @lem:even-unimodular-mod-two-form this form is of plus type with $136=2^7+2^3$ zeros, so $\Orth(q|_H)=\operatorname{GO}^+_8(2)$. Restriction $\Orth(q_{K(2)})\to\Orth(q|_H)$ is an @{term:def:isomorphism-of-objects/isomorphism}: an isometry fixing $H$ pointwise is the identity, since $g(n)=n+h$ forces $b(h,H)=0$; and an isometry of $H$ extends by fixing $n$, because $b(n,H)=0$. Hence $\abs{\Orth(c^\perp/c)}=\abs{\operatorname{GO}^+_8(2)}=348\,364\,800$ by @lem:weyl-E8-mod-two, whose order $348\,364\,800$ is the full @{term:def:group/group} construction in `computations/reports/coble_orthogonal_group_orders.g`. Hence
$$
\abs{N} = \frac{\abs{\Stab_{\Orth(q)}(c)}}{\abs{\Orth(c^{\perp}/c)}} = \frac{\abs{\Orth(q)}/527}{\abs{\operatorname{GO}^+_8(2)}} = \frac{89\,181\,388\,800}{348\,364\,800} = 2^8 = \abs{\rho(U)} .
$$
Since $\rho(U)\subseteq N$, this gives $\rho(U)=N$, and $\rho(P_v)=\rho(\Orth(K))\,\rho(U)$ is all of $\Stab_{\Orth(q)}(c)$.

At the base vector $u=e_0+e_2$, every one of the $240$ nonsingular classes $x\in A^0\cap c^\perp$ has an integral norm-$\pm2$ lift $r_x\in u^\perp$ in its parity class. The reflection $s_{r_x}$ fixes $u$ and reduces to the nonsingular symmetry determined by $x$. The roots with parity masks $(1919,215,58,359,311,335,591,538,2016,594)$ generate a finite @{term:def:codomain-of-a-map/image} of order $89\,181\,388\,800=\abs{\Orth(q)}/527=\abs{\Stab_{\Orth(q)}(c)}$, hence the whole stabilizer. Their standard-basis matrices are in `computations/reports/coble_singular_integral_representatives.json`; the $240$ roots and the permutation-group calculation are given in `computations/reports/coble_full_discriminant_root_lifts.py`. Transitivity on @{term:def:saturation/primitive} isotropic vectors (@def:isotropic-subspace) (@lem:I29-plus-line-transitivity) carries this equality to every $v$.
At the standard vector $v=e_1$ in the first hyperbolic summand of $B$, the nine transvections $E(v,k_i)$ for the $\ZZ$-basis $e_2,f_2,d_1+d_7,\dots,d_6+d_7,2d_7$ of $K_{\mathrm{ev}}$ have finite @{term:def:codomain-of-a-map/image} of order $2^8$. The reflections of $K$ in vectors of square $\pm2$ have @{term:def:codomain-of-a-map/image} of order $348\,364\,800=\abs{\Orth(q_{K(2)})}$. Together these @{term:def:codomain-of-a-map/images} have order $89\,181\,388\,800=\abs{\Stab_{\Orth(q)}(c)}$; see `computations/reports/coble_vector_parabolic_generators.py`. These families therefore generate the finite stabilizer @{term:def:codomain-of-a-map/image}.

(2) Let $g = \id_P\oplus(-\id_K)$. It fixes $v$, and it is the identity modulo $2B$, so $g\in\ker\rho$. By @lem:split-isometry-spinor-norm and @lem:minus-identity-spinor-norm, $\spinornorm_\bR(g) = \spinornorm_\bR(-\id_K) = -1$, because the positive index (@def:maximal-positive-definite-subspace) of $K$ is $1$. So $g\notin\Orth^+(B)$.
:::

The complete integral family of $P_v$ is proved in @thm:o2-line-family, including the full residual Levi @{term:def:group/group}; its stable level-two family is @thm:o2-stable-line.


::: {.theorem #thm:coble-integral-line-lifting title="Integral line lifting and the fibre over a discriminant class"}
Let $B=\latI_{2,9}$, $T_\Co=B(2)$, $q=q_{T_\Co}$, $\rho=\rho_{T_\Co}\colon\Orth(T_\Co)\too\Orth(q)$, $K=\discriminantkernel{T_\Co}=\ker\rho$ and $\widetilde\Orth^+(T_\Co)=K\intersect\Orth^+(T_\Co)$. Let $\mathcal L$ be the set of @{term:def:saturation/primitive} isotropic lines of $T_\Co$ and $\mathcal C$ the set of nonzero isotropic classes of $A_{T_\Co}$. For a subgroup $\Gamma$ with $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$:

1. (Discriminant @{term:def:codomain-of-a-map/image} and surjectivity.) The class map $\ell=\ZZ v\mapsto[\ell/2]\definedas[v/2]$ is $\Gamma$-equivariant, $\rho(g)[v/2]=[gv/2]$, and its @{term:def:codomain-of-a-map/image} is all of $\mathcal C$; hence it induces a map $\Gamma\backslash\mathcal L\to\rho(\Gamma)\backslash\mathcal C$.
2. (@{term:def:injective-map/initial-fibres}.) That map is a bijection: $\ell$ and $\ell'$ lie in one $\Gamma$-orbit if and only if $[\ell/2]$ and $[\ell'/2]$ lie in one $\rho(\Gamma)$-orbit. Each @{term:def:injective-map/fibre} of the raw class map is a single $\widetilde\Orth^+(T_\Co)$-orbit.
3. (The stated @{term:def:group/groups}.) $\rho(\Orth(T_\Co))=\Orth(q)$, and $\Orth(q)$ is transitive on $\mathcal C$, so $\Orth(T_\Co)$ has one line orbit. $\widetilde\Orth(T_\Co)=K$ and $\widetilde\Orth^+(T_\Co)\iscontainedin K$, so their @{term:def:codomain-of-a-map/images} are trivial and each has exactly $\abs{\mathcal C}=527$ line orbits. For $R_{\Gamma_{\mathrm{En},2}}=\bar\rho^{-1}(P)$ with $P=\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ (@thm:gamma-co-2-comparison(3)), which contains $K$, the @{term:def:codomain-of-a-map/image} is $P$ and the line orbits are the $P$-orbits of $\mathcal C$, of sizes $2,135,270,120$.
4. (Universal monodromy.) By @thm:gamma-co-is-the-stack-monodromy the unpolarized cover-retaining stack has $\Gamma_\Co=\Orth^+(T_\Co)$, and the degree-two stack has $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$. By @thm:o2-positive-parabolic-families, the line orbit counts are respectively one and four; these are arithmetic boundary counts, not counts for the invariant-marked stack or identifications of the whole @{term:def:hsd-period-domain/period} quotients with smooth geometric loci.
:::

::: {.proof}
(1) Equivariance is @lem:isotropic-classes-lift(1), and the @{term:def:codomain-of-a-map/image} is $\mathcal C$ by @lem:isotropic-classes-lift(2). Since the class of a line does not depend on the choice of its @{term:def:saturation/primitive} generator, the map is well defined on $\Gamma$-orbits.
(2) Let $\ell=\ZZ v$, $\ell'=\ZZ v'$ with $[\ell'/2]=\rho(g)[\ell/2]$ for some $g\in\Gamma$. Replacing $\ell'$ by $g^{-1}\ell'$ we may assume $[v'/2]=[v/2]$; then $v'=kv$ for some $k\in K$ by @thm:coble-zero-cusp-count(1). Choose $\varepsilon\in\Stab_K(v)$ with $\spinornorm_\bR(\varepsilon)=\spinornorm_\bR(k)$; this is possible because $\Stab_K(v)$ contains an element of spinor norm $-1$ (@lem:cusp-vector-stabilizer-image(2)) and the identity, so one of the two has the required norm. Then $k^+\definedas k\varepsilon^{-1}$ lies in $K\intersect\Orth^+(B)=\widetilde\Orth^+(T_\Co)$ and $k^+v=k\varepsilon^{-1}v=kv=v'$, because $\varepsilon v=v$. So $\ell'$ lies in the $\widetilde\Orth^+(T_\Co)$-orbit of $\ell$, hence in its $\Gamma$-orbit as $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$. Thus every fixed-class @{term:def:injective-map/fibre} is a single $\widetilde\Orth^+(T_\Co)$-orbit. Restoring the initial transport by $g$ shows that the inverse image of each $\rho(\Gamma)$-orbit is a single $\Gamma$-orbit, proving injectivity on orbit sets; surjectivity is (1).
(3) $\rho(\Orth(T_\Co))=\Orth(q)$ is @thm:two-elementary-surjectivity and transitivity on $\mathcal C$ is @lem:isotropic-classes-lift(2). The other two @{term:def:codomain-of-a-map/images} are trivial because $\widetilde\Orth(T_\Co)=K$ and $\widetilde\Orth^+(T_\Co)\iscontainedin K$, and the number of classes is @lem:isotropic-classes-lift(2). For $R_{\Gamma_{\mathrm{En},2}}$ the defining equation $\bar\rho=\rho$ gives $\rho(R_{\Gamma_{\mathrm{En},2}})=P$, and $K\iscontainedin R_{\Gamma_{\mathrm{En},2}}$, so (2) applies.
:::

::: {.theorem #thm:coble-integral-plane-lifting title="Integral plane lifting, and the fibre over one decorated plane"}

Let $B=\latI_{2,9}$, $T_\Co=B(2)$, $q=q_{T_\Co}$, $\rho=\rho_{T_\Co}\colon\Orth(T_\Co)\too\Orth(q)$, $K=\discriminantkernel{T_\Co}=\ker\rho$ and $\widetilde\Orth^+(T_\Co)=K\intersect\Orth^+(T_\Co)$ (@thm:coble-zero-cusp-count). Let $\mathcal P$ be the set of @{term:def:saturation/primitive} isotropic planes (@def:isotropic-subspace) of $T_\Co$; for $P\in\mathcal P$ let $J(P)\leq A_{T_\Co}$ be the order-$4$ isotropic subgroup of @prop:coble-planecusp-finite(1) and $s(P)$ the star of $J(P)$ (@def:plane-star), and let
$$\mathcal D\definedas\theset{(J,s) : J\leq A_{T_\Co}\ \text{isotropic of order } 4,\ s\ \text{a star of}\ J}$$
be the set of decorated planes. Let $\Gamma$ be a subgroup with $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$ and put $H\definedas\rho(\Gamma)$.

1. (Equivariance and attainment.) $(J(gP),s(gP))=\rho(g)(J(P),s(P))$ for every $g\in\Orth(T_\Co)$ and $P\in\mathcal P$, and $P\mapsto(J(P),s(P))$ maps $\mathcal P$ onto $\mathcal D$; hence it induces a map $\Gamma\backslash\mathcal P\to H\backslash\mathcal D$ of orbit sets (@def:group-orbit).
2. (@{term:def:injective-map/initial-fibres}.) That map is a bijection, and every @{term:def:injective-map/fibre} of the raw datum map is a single $\widetilde\Orth^+(T_\Co)$-orbit: two @{term:def:saturation/primitive} isotropic planes lie in one $\Gamma$-orbit if and only if their decorated pairs lie in one $H$-orbit. Consequently the number of $\Gamma$-orbits of @{term:def:saturation/primitive} isotropic planes is the number of $H$-orbits on $\mathcal D$.
3. (The arithmetic rows.) Put $O=\Orth(T_\Co)$, $O^+=\ker\spinornorm_\bR$, $SO=\ker\det$ and $SO^+=SO\intersect O^+$. The number of orbits (@def:group-orbit) of @{term:def:saturation/primitive} isotropic planes is
   a. $1$ for each of $\Gamma=O$, $SO$, $O^+$, $SO^+$, whose common discriminant @{term:def:codomain-of-a-map/image} is $\Orth(q)$;
   b. $189\,720=8\cdot 23\,715$ for each of $\Gamma=K$, $K\intersect SO$, $K\intersect O^+$, $K\intersect SO^+$, whose discriminant @{term:def:codomain-of-a-map/image} is trivial;
   c. $7$ for $\Gamma=R_{\gent}=\bar\rho^{-1}(P)$, whose discriminant @{term:def:codomain-of-a-map/image} is $P=\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ (@prop:coble-cong-point-stabilizer(1)); the seven are the $P$-orbits on $\mathcal D$ enumerated in @cor:coble-heegner-integral-plane-descent.

4. (Universal monodromy.) The @{term:def:group/groups} of the stacks are $\Gamma_\Co=\Orth^+(T_\Co)$ and $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The corresponding plane orbit sets are exactly those of $O$ and $R_{\gent}$, respectively, so their arithmetic quotients have one and seven plane orbits.
:::

::: {.proof}

*(1) Equivariance and attainment.* The subgroup half of the first display is @prop:coble-planecusp-finite(1) and the star half is @lem:plane-stars(2), which is the formula $s(gP)=\rho(g)s(P)$. For attainment let $(J,s)\in\mathcal D$: by @prop:coble-planecusp-finite(2) there is $P'\in\mathcal P$ with $J(P')=J$, and by @lem:plane-stars(1) the @{term:def:group/group} $F\definedas\Stab_{\Orth(q)}(J)$ is transitive on the eight stars of $J$, so $s=h\,s(P')$ for some $h\in F$; by the surjectivity of $\rho$ onto the orthogonal group of the full discriminant form (@thm:two-elementary-surjectivity) $h=\rho(g)$ for some $g\in\Orth(T_\Co)$, and then $(J(gP'),s(gP'))=\rho(g)\qty{J(P'),s(P')}=(J,s)$. An equivariant map carries $\Gamma$-orbits into $H$-orbits, which is the induced map of the statement.

*(2) The fibres.* Planes in one $\Gamma$-orbit have pairs in one $H$-orbit by (1). Conversely let $P,P'\in\mathcal P$ have $H$-related pairs, so that $(J(P'),s(P'))=\rho(g)(J(P),s(P))=(J(gP),s(gP))$ for some $g\in\Gamma$. Choose $h\in\Orth(T_\Co)$ with $hP=P'$ (@thm:plane-transitivity-tco). Then $\rho(g)$ and $\rho(h)$ carry $(J(P),s(P))$ to the same pair, so $\rho(g^{-1}h)$ lies in $\Stab_F(s(P))$ with $F=\Stab_{\Orth(q)}(J(P))$; by @lem:plane-stars(2) that stabilizer is $\rho\qty{\Stab_{\Orth(B)}(P)}$, so $\rho(g^{-1}h)=\rho(h_0)$ for some $h_0\in\Stab_{\Orth(B)}(P)$. Then
$$k\definedas g^{-1}hh_0^{-1}\in\ker\rho=K,\qquad kP=g^{-1}hP=g^{-1}P' .$$
A plane stabilizer contains an element of $K$ of spinor norm $-1$: for the standard plane that is $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ of @thm:coble-plane-stabilizer-image(5), which preserves $P$ and has $\spinornorm_\bR(\tau)=-1$, and for an arbitrary plane it is a conjugate of $\tau$. Multiplying $k$ by that witness if need be, we may assume $k\in K\intersect\Orth^+(T_\Co)=\widetilde\Orth^+(T_\Co)$ without changing $kP$. Since $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$, the plane $g^{-1}P'=kP$ lies in the $\Gamma$-orbit of $P$, and so does $P'$. The same computation with $g=1$ shows that two planes with the same decorated pair are related by an element of $\widetilde\Orth^+(T_\Co)$, so every @{term:def:injective-map/fibre} is a single such orbit; with (1) this is the bijection.

*(3) The rows.* (a) $\rho$ is onto $\Orth(q)$ (@thm:two-elementary-surjectivity) and $\Orth(q)$ is transitive on $\mathcal D$ by (1), so $O$ has one orbit. For the three proper subgroups use the following two independent witnesses in the plane stabilizer: $-\id_B$ has $(\det,\spinornorm_\bR)=(-1,+1)$ and $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ has $(+1,-1)$; both are the identity modulo $2B$ and preserve the standard plane. Their conjugates preserve any integral plane, by @thm:plane-transitivity-tco. Thus the joint character on $K$ and on its plane stabilizer is onto, so $K\cdot SO=K\cdot O^+=K\cdot SO^+=\Orth(T_\Co)$ and the discriminant @{term:def:codomain-of-a-map/images} are $\Orth(q)$. The same stabilizer corrections show directly that the full orbit does not split; this is necessary for $SO$ and $SO^+$ because neither contains $\widetilde\Orth^+(T_\Co)$.
(b) For $K$ and $K\intersect O^+$, $H=1$, so by (2) the orbits are the elements of $\mathcal D$; the determinant-negative central element $-\id_B$ fixes every plane and belongs to $K\intersect O^+$, so intersecting either @{term:def:group/group} with $SO$ does not split its plane orbits. Thus $\abs{\mathcal D}=8\cdot 23\,715$ by @lem:plane-stars(1) and @prop:coble-planecusp-finite(3); the four @{term:def:group/groups} have the same @{term:def:codomain-of-a-map/image}, namely $1$.
(c) $H=P$ by @prop:coble-cong-point-stabilizer(1), so the count is the number of $P$-orbits on $\mathcal D$; the seven are the enumeration of @cor:coble-heegner-integral-plane-descent, reproduced by the public row of @rmk:coble-plane-incidence-rows.
(4) The actual stack monodromy theorem gives the two subgroups in the statement. The sign-negative witness from (2) lies in $K$ and stabilizes the source plane. As $K\subseteq R_{\gent}\subseteq O$, right multiplication by this witness corrects the sign of every transporter in either @{term:def:group/group} without changing its @{term:def:codomain-of-a-map/image} plane. Thus the positive halves have precisely the orbit sets computed in (3)(a) and (3)(c).
:::

::: {.theorem #thm:coble-integral-flag-lifting title="Integral flag lifting, and the class of the line adjoined to its plane"}

Let $B$, $T_\Co$, $q$, $\rho$, $K$, $\widetilde\Orth^+(T_\Co)$, $\mathcal D$ and $\Gamma$, $H$ be as in @thm:coble-integral-plane-lifting. Let $\mathcal F$ be the set of flags $L\subset P$ of a @{term:def:saturation/primitive} isotropic line (@def:isotropic-subspace) in a @{term:def:saturation/primitive} isotropic plane, and
$$\mathcal T\definedas\theset{(J,s,c) : (J,s)\in\mathcal D,\ c\in J\sm\generators{0}}$$
the set of decorated planes with one nonzero class of their subgroup adjoined. For a flag let $v_L$ be a primitive vector of $L$.

1. (Equivariance and attainment.) The class $[\ell/2]\definedas[v_L/2]$ does not depend on the choice of the primitive vector of the line, and $[gv_L/2]=\rho(g)[v_L/2]$; so $(L\subset P)\mapsto\qty{J(P),s(P),[L/2]}$ is $\rho$-equivariant and maps $\mathcal F$ onto $\mathcal T$, and induces a map $\Gamma\backslash\mathcal F\to H\backslash\mathcal T$ of orbit sets (@def:group-orbit).
2. (@{term:def:injective-map/initial-fibres}.) That map is a bijection, and every @{term:def:injective-map/fibre} of the raw flag datum map is a single $\widetilde\Orth^+(T_\Co)$-orbit: two flags lie in one $\Gamma$-orbit if and only if their triples lie in one $H$-orbit.
3. (The spinor check.) The witness $\tau=-\id_{U_1}\oplus\id_{U_2\perp D}$ fixes the standard flag $\ZZ e_2\subset\generators{e_1,e_2}$, lies in $K$, and has $\spinornorm_\bR(\tau)=-1$; its conjugates fix the flags of all planes. Hence the $\ker\rho$-orbits and the $\widetilde\Orth^+(T_\Co)$-orbits of flags coincide, so the flag counts of the two @{term:def:group/groups} agree.
4. (The arithmetic rows.) One flag orbit for each of $O$, $SO$, $O^+$, $SO^+$; $569\,160=3\cdot 189\,720$ for each of $K$, $K\intersect SO$, $K\intersect O^+$, $K\intersect SO^+$; thirteen for $R_{\gent}$. For the actual monodromy groups $\Gamma_\Co=O^+$ and $\Gamma_{\Co,2}=R_{\gent}\cap O^+$ the flag counts are one and thirteen by @thm:o2-positive-parabolic-families and @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.proof}

*(1) Equivariance and attainment.* Two primitive vectors of a line of $T_\Co$ are $\pm v_L$, and $[-v_L/2]=[v_L/2]$ because $-v_L-v_L=-2v_L\in 2B$; so the class is a function of the line. The equivariance is @lem:isotropic-classes-lift(1). For attainment let $(J,s,c)\in\mathcal T$: by @thm:coble-integral-plane-lifting(1) there is $P\in\mathcal P$ with $(J(P),s(P))=(J,s)$, and by @prop:coble-planecusp-finite(1) the three nonzero elements of $J(P)$ are the classes of the primitive vectors of $P$, so $c=[v_L/2]$ for a @{term:def:saturation/primitive} $v_L\in P$ and $L=\ZZ v_L$ is a @{term:def:saturation/primitive} line of $P$.

*(2) The fibres.* Let $(L\subset P)$ and $(L'\subset P')$ have the same triple. By @thm:coble-integral-plane-lifting(2) there is $k_1\in\widetilde\Orth^+(T_\Co)$ with $k_1P=P'$, and then $k_1L$ is a @{term:def:saturation/primitive} line of $P'$ with
$$\bqty{k_1L/2}=\rho(k_1)\bqty{L/2}=\bqty{L/2}=c=\bqty{L'/2},$$
since $\rho(k_1)=1$. The stabilizer of a plane inside $\widetilde\Orth^+(T_\Co)$ is transitive on the @{term:def:saturation/primitive} lines of that plane in a fixed nonzero class: for the standard plane $P_0=\generators{e_1,e_2}$ this is @prop:coble-arithmetic-flag-incidence(1), (2), where the @{term:def:codomain-of-a-map/image} of $\Stab_{\widetilde\Orth^+(T_\Co)}(P_0)$ in $GL(P_0)$ is $\theset{A\in SL_2(\ZZ) : A\equiv I_2\pmod 2}$ and that @{term:def:group/group} carries a primitive vector to any other with the same reduction modulo $2$; for an arbitrary plane it follows by conjugating, $\widetilde\Orth^+(T_\Co)$ being normal in $\Orth(T_\Co)$. So there is $k_2\in\Stab_{\widetilde\Orth^+(T_\Co)}(P')$ with $k_2(k_1L)=L'$, and $k_2k_1\in\widetilde\Orth^+(T_\Co)$ carries $(L\subset P)$ to $(L'\subset P')$. Hence every @{term:def:injective-map/fibre} is a single $\widetilde\Orth^+(T_\Co)$-orbit, which together with (1) is the bijection.

*(3) The spinor check.* $\tau$ sends $e_1\mapsto-e_1$ and fixes $e_2$ and $D$, so it preserves $P_0=\generators{e_1,e_2}$ and fixes the line $\ZZ e_2$; it fixes $\ZZ e_1$ as a line as well, so it fixes each standard flag whose line is generated by one of $e_1,e_2$. It is the identity modulo $2B$, hence lies in $K$, and $\spinornorm_\bR(-\id_{U_1})=[(-1)^1]=-1$ by @lem:minus-identity-spinor-norm, $U_1$ having positive index one. For an arbitrary flag $(L\subset P)$: by @thm:plane-transitivity-tco choose $g_1\in\Orth(T_\Co)$ with $g_1P_0=P$, and by the Levi factor of @thm:coble-plane-stabilizer-image(1), which acts on $P_0$ through $GL_2(\ZZ)$, choose $g_2$ fixing $P$ and carrying $g_1(\ZZ e_2)$ to $L$; then $g=g_2g_1$ carries the standard flag to $(L\subset P)$, and $g\tau g^{-1}$ lies in $K$ because $K$ is normal, fixes that flag, and has spinor norm $-1$. So each $\ker\rho$-orbit of flags contains a spinor-negative element of $K$ in the stabilizer of each of its points, and no $\ker\rho$-orbit splits on intersection with $\Orth^+(T_\Co)$.

*(4) The rows.* For the four full @{term:def:group/groups}, the two independent character corrections of @thm:coble-integral-marked-flag-incidence(2) ensure that their discriminant @{term:def:codomain-of-a-map/images} equal $\Orth(q)$ and their integral flag orbits coincide with those of $O$. The @{term:def:group/group} $H=\Orth(q)$ is transitive on $\mathcal D$ by @thm:coble-integral-plane-lifting(1), and at a decorated plane the stabilizer acts on $J\sm\generators{0}$ through a @{term:def:group/group} containing $GL(J)\cong S_3$ — that is @thm:coble-plane-stabilizer-image(2), whose Levi @{term:def:codomain-of-a-map/image} is $S_3\times S_7$ with the $S_3$ factor mapping onto $GL(J)$ — so it is transitive there and $\Orth(q)$ is transitive on $\mathcal T$; one flag orbit. For $K$ and $K\intersect O^+$, $H=1$, so by (2) the orbits are the elements of $\mathcal T$; intersecting either with $SO$ changes none of these orbits because $-\id_B$ is in $K\intersect O^+$, has determinant $-1$, and fixes every flag. Hence $\abs{\mathcal T}=3\cdot 189\,720=569\,160$ by @thm:coble-integral-plane-lifting(3)(b) and @prop:coble-planecusp-finite(1). For $R_{\gent}$ the count is the number of $P$-orbits on $\mathcal T$, which is thirteen by @cor:coble-flag-counts-per-group(3), the finite triple enumeration of @cor:coble-heegner-integral-plane-descent; and the actual degree-two monodromy group has the same orbit set by the stabilizer correction of @thm:o2-positive-parabolic-families.
:::

::: {.lemma #lem:coble-plane-stabilizer-descends title="The stabilizer of a decorated plane inside $\Gamma$"}

In the notation of @thm:coble-integral-plane-lifting let $P\in\mathcal P$, $(J,s)=(J(P),s(P))$, $F=\Stab_{\Orth(q)}(J)$ and $S_{(J,s)}\definedas\Stab_F(s)$. Then
$$\rho\qty{\Stab_\Gamma(P)}=H\intersect S_{(J,s)},$$
that is, the discriminant @{term:def:codomain-of-a-map/image} of the $\Gamma$-stabilizer of $P$ is exactly the stabilizer in $H$ of the decorated plane of $P$.
:::

::: {.proof}
An element of $\Stab_\Gamma(P)$ fixes $(J,s)$ by the equivariance of @thm:coble-integral-plane-lifting(1) and has its @{term:def:codomain-of-a-map/image} in $H$, so $\rho\qty{\Stab_\Gamma(P)}\subseteq H\intersect S_{(J,s)}$. Conversely let $h\in H\intersect S_{(J,s)}$ and choose $\gamma\in\Gamma$ with $\rho(\gamma)=h$. The plane $\gamma P$ has decorated pair $\rho(\gamma)(J,s)=(J,s)=(J(P),s(P))$, so by the @{term:def:injective-map/fibre} statement of @thm:coble-integral-plane-lifting(2) there is $k\in\widetilde\Orth^+(T_\Co)$ with $k\gamma P=P$. Then $k\gamma\in\Gamma$ because $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$, it lies in $\Stab_\Gamma(P)$, and $\rho(k\gamma)=\rho(\gamma)=h$.
:::

::: {.theorem #thm:coble-integral-incidence title="When the forgetful map from flag orbits to incidence edges is a bijection"}

Let $\Gamma$ be a subgroup with $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$, put $H=\rho(\Gamma)$, let $\mathcal F(\Gamma)$ be the set of $\Gamma$-orbits of flags (@thm:coble-integral-flag-lifting) and let
$$E(\Gamma)\definedas\theset{\qty{\Gamma L,\ \Gamma P} : L\subset P\ \text{a flag}}$$
be the endpoint relation, that is the incidence edges of @prop:coble-flag-orbits-and-edges. The forgetful map
$$e\colon\mathcal F(\Gamma)\too E(\Gamma),\qquad \Gamma(L\subset P)\longmapsto\qty{\Gamma L,\ \Gamma P}$$
is well defined and onto, and it is injective — hence bijective — if and only if

($\ast$) for every decorated plane $(J,s)\in\mathcal D$ and every pair $c,c'\in J\sm\generators{0}$ that lies in one $H$-orbit there is $k\in H\intersect S_{(J,s)}$ with $kc=c'$; by @lem:coble-plane-stabilizer-descends this says that the partition of $J\sm\generators{0}$ into orbits of the decorated-plane stabilizer equals the restriction of the global $H$-orbit partition to those three classes. It does not require every permutation of the classes to lift.
:::

::: {.proof}
By @thm:coble-integral-flag-lifting the triples of $\mathcal T$ classify the $\Gamma$-orbits of flags, by @thm:coble-integral-plane-lifting the decorated pairs classify the plane orbits, and by @thm:coble-integral-line-lifting the nonzero classes classify the line orbits. Under these three bijections $e$ becomes the map
$$\bar e\colon H\backslash\mathcal T\longrightarrow H\backslash\mathcal D\times H\backslash\mathcal C,\qquad H\cdot(J,s,c)\longmapsto\qty{H\cdot(J,s),\ H\cdot c},$$
read on the @{term:def:codomain-of-a-map/image}; and $e$ is onto $E(\Gamma)$ because an edge is by definition a pair of orbits realized by a flag.

*If ($\ast$) holds, then $\bar e$ is injective.* Let two triples have the same @{term:def:codomain-of-a-map/image}: $(J',s')=h(J,s)$ and $c'=h'c$ with $h,h'\in H$. Replacing $(J',s',c')$ by its $h^{-1}$-image, which does not change its @{term:def:codomain-of-a-map/image} under $\bar e$, we may assume $(J',s')=(J,s)$; then $c,c'\in J\sm\generators{0}$ lie in one $H$-orbit, so by ($\ast$) there is $k\in H\intersect S_{(J,s)}$ with $kc=c'$, and $k(J,s,c)=(J,s,c')$. So the two triples are $H$-conjugate.

*If ($\ast$) fails at $(J,s)$, then $\bar e$ is not injective.* Let $c,c'\in J\sm\generators{0}$ lie in one $H$-orbit, say $c'=hc$ with $h\in H$, and let no element of $H\intersect S_{(J,s)}$ carry $c$ to $c'$. Then $(J,s,c)$ and $(J,s,c')$ have the same decorated pair and their classes lie in one $H$-orbit, while the two triples are not $H$-conjugate: an element carrying one to the other fixes $(J,s)$, hence lies in $H\intersect S_{(J,s)}$, and would carry $c$ to $c'$. So $\bar e$ identifies two distinct $\Gamma$-orbits of flags over one edge.
:::

::: {.corollary #cor:coble-integral-incidence-rows title="The incidence bijection for the eight standard subgroups, and the condition the arithmetic row needs"}

1. For each of $\Gamma=K$, $K\intersect SO$, $K\intersect O^+$, $K\intersect SO^+$ one has $H=1$, the condition ($\ast$) of @thm:coble-integral-incidence is vacuous, and $e$ is a bijection: the flag orbits are the edges, they number $569\,160$ (@thm:coble-integral-flag-lifting(4)), and the incidence graph is $(1080,3)$-biregular, each nonzero class lying in $135$ subgroups $J$ (@cor:coble-zero-one-cusp-incidence) and each $J$ carrying eight stars (@lem:plane-stars(1)), so that $527\cdot 1080=189\,720\cdot 3=569\,160$.
2. For each of $\Gamma=O$, $SO$, $O^+$, $SO^+$ there is one line orbit, one plane orbit and one flag orbit by @thm:coble-integral-flag-lifting(4), so $e$ is a bijection of single points.
3. For $\Gamma=R_{\gent}$ condition ($\ast$) holds: the map from integral flag orbits to endpoint pairs is a bijection with thirteen edges. This follows from the complete integral flag stabilizer and the exhaustive marked-space calculation in @thm:coble-integral-marked-flag-incidence, which gives the endpoint map. The same holds for $R_{\gent}\cap O^+$ by the spinor-negative flag witness.
:::

::: {.proof}
For $K$ the global orbit of a discriminant class is a singleton, so the identity witnesses condition $(\ast)$ of @thm:coble-integral-incidence.
Each decorated plane supplies three choices of nonzero class.
Conversely each nonzero isotropic class belongs to $135$ planes, with eight decorations apiece.
This gives valencies $3$ and $135\cdot8=1080$.
By @thm:coble-integral-marked-flag-incidence(2) the determinant and spinor restrictions retain all these endpoint pairs.
For the four full @{term:def:group/groups} the source and target are both singletons by @thm:coble-integral-flag-lifting(4).

For $R_{\gent}$ the four neighbourhoods in @thm:coble-integral-marked-flag-incidence(3) have respective sizes $1,3,6,3$.
They give thirteen distinct pairs, exhausting the thirteen flag orbits by surjectivity.
The same theorem preserves the pairs and flag orbits under the spinor restriction.
The equivalence of injectivity with $(\ast)$ gives the claimed condition.
:::

::: {.theorem #thm:coble-integral-marked-flag-incidence title="Complete integral flag stabilizers and the marked incidence relation"}
Retain the unscaled model $B=U_1\perp U_2\perp\generators{-1}^7$, $T_\Co=B(2)$, the fixed marking $W$ and $R_\Gamma=\rho^{-1}(P)$ of @def:o2-groups, and the standard flag $\ell_0=\bZ e_1\subset P_0=\bZ e_1+\bZ e_2$. Write $S_\ell,S_p,S_f$ for its full integral line, plane and flag stabilizers, and $H_i=\rho(S_i)$ for $i=\ell,p,f$.

1. The full flag stabilizer is generated by the plane family of @thm:o2-plane-family with its hyperbolic swap removed and the two lifts of $\operatorname{diag}(-1,1)$ and $\operatorname{diag}(1,-1)$ on $P_0$ adjoined. This is a complete 31-element integral family. The @{term:def:codomain-of-a-map/images} satisfy
$$H_f=\Stab_{H_p}([e_1/2])=H_\ell\cap H_p.$$
2. For $\Gamma=\ker\rho$ the incidence map identifies the flags $Q/H_f$ with their endpoint relation in $Q/H_\ell\times Q/H_p$. There are 569,160 distinct edges. The same holds for the spinor-positive @{term:def:kernel-cokernel} and its determinant restrictions.
3. For $R_\Gamma$, enumerate the $H_\ell$- and $H_p$-orbits of the marked-space set $\Omega=QW$ in increasing order of component size, starting at @{term:def:index} zero. Their respective sizes are $(256,15360,17280,34560)$ and $(768,1120,2688,3360,8064,24576,26880)$. The integral endpoint relation is the following list of neighbours:

| line @{term:def:index} | incident plane indices |
| ---: | --- |
| 0 | 0 |
| 1 | 2, 4, 5 |
| 2 | 0, 1, 2, 3, 4, 6 |
| 3 | 0, 5, 6 |

There are exactly thirteen flag orbits, each yielding one distinct listed edge. These statements hold unchanged after intersecting $R_\Gamma$ with $O^+$, $SO$, or $SO^+$. For the four full @{term:def:group/groups} there is one edge. By the independent monodromy identification @thm:gamma-co-is-the-stack-monodromy, these incidence relations give the arithmetic boundaries of the actual unpolarized and degree-two stack @{term:def:hsd-period-domain/period} quotients, respectively.
:::

::: {.proof}

(1) The full plane stabilizer acts on the @{term:def:saturation/primitive} plane through $GL_2(\bZ)$ and has the split parabolic description of @thm:coble-plane-stabilizer-image(1). The stabilizer of $\bZ e_1$ in this Levi factor consists exactly of triangular matrices $\qty{\begin{smallmatrix}\epsilon&n\\0&\delta\end{smallmatrix}}$ with $\epsilon,\delta\in\{\pm1\}$ and $n\in\bZ$. These are generated by the two diagonal signs and the upper unit shear, since after multiplication by the diagonal signs the remaining upper triangular matrix is a power of that shear. All other plane generators fix $P_0$ pointwise, so replacing the swap with the two signs gives the entire flag stabilizer. Full integral plane transitivity (@thm:plane-transitivity-tco), followed by $GL_2(\bZ)$-transitivity on its @{term:def:saturation/primitive} lines (completion of a @{term:def:saturation/primitive} column by Bézout), proves full integral flag transitivity.

Clearly $H_f\subseteq\Stab_{H_p}([e_1/2])$. Conversely let $h\in H_p$ fix $[e_1/2]$, and take an integral lift in $S_p$. Its first column on $P_0$ is $(a,c)^t$ with $a$ odd, $c$ even, and $\gcd(a,c)=1$. Complete this column to a matrix in $SL_2(\bZ)$: choose $b,d$ with $ad-bc=1$, whence $d$ is odd, and change the second column by a multiple of $(a,c)^t$ to make $b$ even. The resulting matrix is the identity modulo two and maps $e_1$ to that first column. Its plane Levi lift on $B$ is integral, fixes the plane, and is trivial modulo two. Composing the original lift on the left with the inverse of this lift gives a flag stabilizer with the same reduction $h$. This proves the reverse inclusion. By @lem:cusp-vector-stabilizer-image(1) and the central sign of the full line stabilizer, $H_\ell=\Stab_Q([e_1/2])$, so the second equality follows.

(2) The normal-kernel double-coset bijection of @thm:o2-orbit-fibres(2) gives the three homogeneous finite sets. The forgetful map sends $qH_f$ to $(qH_\ell,qH_p)$. If two flags have the same endpoints, the relative element belongs to $H_\ell\cap H_p=H_f$, so the flag cosets are equal. Every edge has an integral flag by definition, and integral transitivity and the bijection account for all of them. The complete integral family of (1), reduced and acted on all nonzero elements of $B/2B$ as in @thm:o2-orbit-fibres(4), gives $|H_f|=82\,575\,360$ by direct finite @{term:def:group/group} generation. Thus the @{term:def:index} is 569,160. Independently the exact permutation calculation verifies the two @{term:def:group/group} equalities of (1).

For all the character restrictions, the witness $-\id_{U_1}\oplus\id_{U_2\perp D}$ is discriminant-trivial, spinor-negative and fixes the standard unoriented flag, with determinant $+1$; the central $-\id_B$ has trivial reduction, spinor sign $+1$, determinant $-1$, and fixes all unoriented subobjects. Conjugating the first witness by an integral flag transporter supplies both independent character signs in every flag stabilizer. Right multiplication by the appropriate stabilizer element corrects the character of a transporter without altering its @{term:def:codomain-of-a-map/image} flag. Since both witnesses lie in $\ker\rho$, the same argument applies to every @{term:def:group/group} containing the @{term:def:discriminant-rep/discriminant-kernel}, and to the line and plane endpoints. Hence all the stated restricted orbit sets and their endpoint maps coincide with those for the corresponding @{term:def:group/group} without the character restrictions.

(3) The marked-space double-coset bijection of @thm:o2-orbit-fibres(4) applies to $H_f$ as well as to $H_\ell,H_p$. For each marked space $V=\rho(g)^{-1}W$, the $H_f$-orbit of $V$ projects to the unique $H_\ell$- and $H_p$-orbits containing $V$. This is the integral endpoint map, since the same integral transporter $g$ gives the flag $g\ell_0\subset gP_0$ and both endpoints. The $31$ integral flag-preserving generators in `computations/reports/coble_834_835_orbit_fibres.py` partition the $67\,456$ marked spaces into components of sizes
$$256,256,256,896,1120,1792,2688,3360,5376,8192,8960,16384,17920.$$
Their sum is $67\,456$, and the disjoint components exhaust the marked-space set. Their endpoint pairs are distinct and are the thirteen entries in the table. For each component, a transporter word in the ambient integral generators gives a @{term:def:saturation/primitive} isotropic plane and its incident @{term:def:saturation/primitive} line; the matrices and words are in `computations/reports/coble_834_835_flag_representatives.json`. The double-coset correspondence proves exhaustiveness of this integral flag list, and distinctness of the endpoint pairs proves injectivity. The character corrections in (2) give the same endpoint map for the stated intersections; full integral transitivity gives the one edge for $O$ and its character restrictions.
:::

::: {.proposition #prop:coble-incidence-not-automatic title="Condition ($\ast$) is not automatic for a group containing $\widetilde\Orth^+(T_\Co)$"}

There is a subgroup $\Gamma$ with $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$ for which the forgetful map $e$ of @thm:coble-integral-incidence is not injective: over the standard order-$4$ subgroup $J_0$ it carries eight flag orbits onto four edges. So the bijectivity of $e$ does not follow from the containment $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$.
:::

::: {.proof}
By @thm:coble-plane-stabilizer-image(4) the Levi factor of $F=\Stab_{\Orth(q)}(J_0)$ is $S_3\times\Orth^+(6,2)$, the first factor acting on $J_0$ through $GL(J_0)\cong S_3$ and the second on $V_6$, hence on the eight stars, through $\Orth^+(6,2)\cong S_8$ (@lem:plane-stars). Let $h\in F$ be the product of an element of order $3$ of the first factor and an element of order $3$ of the second whose cycle type on the eight stars is $(3)(3)(1)(1)$; such an element of $S_8$ exists and the @{term:def:isomorphism-of-objects/isomorphism} of @lem:plane-stars carries it to an isometry of $V_6$. Put $\Gamma\definedas\rho^{-1}\qty{\generators{h}}$: it contains $K=\ker\rho$, hence $\widetilde\Orth^+(T_\Co)$, and it lies in $\Orth(T_\Co)$.

Over $J_0$: the eight stars fall into four $\generators{h}$-orbits, two of size one and two of size three, so there are four $\Gamma$-orbits of planes over $J_0$; the three nonzero classes of $J_0$ are permuted cyclically, so they form one $\Gamma$-orbit of lines. The $24$ triples over $J_0$ fall into eight $\generators{h}$-orbits: for each of the two fixed stars the three classes give one orbit, and for each of the two three-cycles of stars the nine triples give three orbits. Each of the four plane orbits is joined to the one line orbit, because a @{term:def:saturation/primitive} isotropic plane contains @{term:def:saturation/primitive} lines of all three classes of its $J$ (@prop:coble-planecusp-finite(1)). So the eight flag orbits over $J_0$ map onto four edges and $e$ is not injective. Condition ($\ast$) fails at $(J_0,s)$ for each star $s$ moved by $h$: the three classes of $J_0$ lie in one $H$-orbit, while $H\intersect S_{(J_0,s)}=1$ for such a star, which is what @thm:coble-integral-incidence predicts.
:::

::: {.remark #rmk:coble-integral-lifting-status title="Finite invariants and integral orbit fibres"}

Let $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma\iscontainedin\Orth(T_\Co)$. The equivariant finite invariants classify its line, plane and flag orbits by @thm:coble-integral-line-lifting, @thm:coble-integral-plane-lifting(2) and @thm:coble-integral-flag-lifting(2). In each case every finite datum is attained, the integral stabilizer has the full finite stabilizer as its discriminant @{term:def:codomain-of-a-map/image}, and integral transitivity together with a spinor-negative stabilizer element makes each @{term:def:injective-map/fibre} a single $\widetilde\Orth^+(T_\Co)$-orbit. For planes, the stabilizer-image equality is @lem:coble-plane-stabilizer-descends. The endpoint map is a bijection exactly when condition ($\ast$) of @thm:coble-integral-incidence holds. By @prop:coble-incidence-not-automatic this condition does not follow from the containment $\widetilde\Orth^+(T_\Co)\iscontainedin\Gamma$.

The eight standard subgroups and $R_{\gent}$ satisfy ($\ast$), with incidence relations given by @cor:coble-integral-incidence-rows and @thm:coble-integral-marked-flag-incidence. By @thm:o2-positive-parabolic-families and @thm:gamma-co-is-the-stack-monodromy the unpolarized and degree-two stack @{term:def:hsd-period-domain/period} quotients have the incidence of $O^+$ and $R_{\gent}\cap O^+$, respectively.
:::

## The orbits of primitive isotropic lines of $T_\Co$

::: {.theorem #thm:coble-zero-cusp-count title="The $527$ orbits of primitive isotropic lines of $T_\Co$"}

Let $B=\latI_{2,9}$, $T_\Co=B(2)$, $q=q_{T_\Co}$ and $\rho=\rho_{T_\Co}\colon\Orth(T_\Co)\too\Orth(q)$, and put
$$
K \definedas \discriminantkernel{T_\Co}=\ker\rho,
\qquad
\widetilde\Orth^+(T_\Co)\definedas K\intersect\Orth^+(T_\Co),
$$
the @{term:def:discriminant-rep/discriminant-kernel} and its real-spinor-positive part (@conv:spinor-positive-subgroup).

1. If $v,v'\in T_\Co$ are @{term:def:saturation/primitive} isotropic with $[v'/2]=[v/2]$, then $v'=kv$ for some $k\in K$. So $v\mapsto[v/2]$ is a bijection from the $K$-orbits of @{term:def:saturation/primitive} isotropic vectors (@def:isotropic-subspace) onto the $527$ nonzero isotropic classes of $A_{T_\Co}$, and it is a bijection from the $K$-orbits of @{term:def:saturation/primitive} isotropic lines onto the same classes.
2. Consequently $K$ has exactly $527$ orbits (@def:group-orbit) of @{term:def:saturation/primitive} isotropic vectors and exactly $527$ orbits of @{term:def:saturation/primitive} isotropic lines, one for each nonzero isotropic class of $A_{T_\Co}$, and so does $\widetilde\Orth^+(T_\Co)$. The @{term:def:index} is
$$
\abs{\Orth(q)}/\abs{\rho\qty{\Stab_{\Orth(B)}(v)}} = \frac{46\,998\,591\,897\,600}{89\,181\,388\,800} = 527 .
$$
3. For $\Gamma=\Orth(T_\Co)$ the count is $1$ (@thm:unpolarized-cusps), giving the single $0$-cusp of $F^{\mathrm{un}}_\Co=\bD(T_\Co)/\Orth(T_\Co)$. The unpolarized stack @{term:def:hsd-period-domain/period} quotient, whose @{term:def:group/group} is $\Orth^+(T_\Co)$, has the same cusp. For $\ker\rho\subseteq\Gamma\subseteq\Orth(T_\Co)$ the count is the number of $\rho(\Gamma)$-orbits on the $527$ nonzero isotropic classes.
4. The representative data for the two stable-group rows are described in @rmk:coble-zero-cusp-reproduction.
:::

::: {.proof}

$B$ is odd unimodular, so $\Orth(B)$ is transitive on its @{term:def:saturation/primitive} isotropic vectors (@lem:I29-plus-line-transitivity).

*The fibre over a class.* Let $v$ be @{term:def:saturation/primitive} isotropic and $c\definedas[v/2]$, a nonzero isotropic class (@lem:isotropic-classes-lift(1)). By @lem:cusp-vector-stabilizer-image(1), $\rho\qty{\Stab_{\Orth(B)}(v)}=\Stab_{\Orth(q)}(c)$. So for $v'$ @{term:def:saturation/primitive} isotropic with $[v'/2]=c$ and $v'=gv$ one has $\rho(g)\in\Stab_{\Orth(q)}(c)$, that is $\rho(g)=\rho(h)$ for some $h\in\Stab_{\Orth(B)}(v)$, and then $v'=kv$ with $k=gh^{-1}\in\ker\rho$. The @{term:def:injective-map/fibre} over $c$ is therefore a single $K$-orbit.

*The classes that occur.* By @lem:isotropic-classes-lift(2) the classes $[v/2]$ of the @{term:def:saturation/primitive} isotropic $v$ are exactly the $527$ nonzero isotropic classes of $A_{T_\Co}$. With the previous paragraph, $v\mapsto[v/2]$ is a bijection from the $K$-orbits of @{term:def:saturation/primitive} isotropic vectors onto them.

*Lines.* $A_{T_\Co}=B/2B$ is $2$-torsion, so $-\id\in K$ and $[-v/2]=[v/2]$ for every $v\in T_\Co$: the map is constant on the two vectors spanning a line, and those two vectors lie in one $K$-orbit, so the orbits of @{term:def:saturation/primitive} isotropic vectors and of @{term:def:saturation/primitive} isotropic lines are the same partition and the bijection above is one of line orbits.

*Intermediate groups.* For a subgroup $\Gamma$ with $K\subseteq\Gamma$, the induced action on the discriminant classes of @{term:def:saturation/primitive} isotropic vectors is through $\rho(\Gamma)$, and each @{term:def:injective-map/fibre} above is a single orbit of $K\subseteq\Gamma$, so the $\Gamma$-orbits correspond to the $\rho(\Gamma)$-orbits on the classes that occur; this is the reduction of the double cosets through the normal subgroup $K$ to the finite @{term:def:group/group} $\Orth(q)$ [@DH23, Lemma 3.6].

*The two stable groups.* By @prop:discriminant-kernel-orbits(2), $K$ and $\widetilde\Orth^+(T_\Co)=K\intersect\Orth^+(T_\Co)$ have the same orbits on the @{term:def:saturation/primitive} isotropic vectors and on the @{term:def:saturation/primitive} isotropic lines, so the count belongs to both. In the @{term:def:index} of item 2, $\abs{\Orth(q)}$ is that of @prop:coble-discriminant-group, computed by the full @{term:def:group/group} construction in `computations/reports/coble_orthogonal_group_orders.g`, and $\abs{\rho\qty{\Stab_{\Orth(B)}(v)}}=\abs{\Orth(q)}/527$ is @lem:cusp-vector-stabilizer-image(1) together with the class count of @lem:isotropic-classes-lift(2), namely $89\,181\,388\,800$.

*The groups of item 3.* The full orthogonal group is transitive on @{term:def:saturation/primitive} isotropic vectors (@thm:unpolarized-cusps). By @thm:gamma-co-is-the-stack-monodromy the actual unpolarized stack @{term:def:group/group} is $\Orth^+(T_\Co)$ and the actual degree-two stack @{term:def:group/group} is $R_{\gent}\cap\Orth^+(T_\Co)$; these differ from the invariant-marked @{term:def:group/group}. For every @{term:def:saturation/primitive} isotropic line $\ell$, @lem:odd-unimodular-isotropic-splitting gives an orthogonal splitting $B=P\perp M$ with $\ell\subset P$ and $P\cong I_{1,1}$. The isometry $t=-\id_P\perp\id_M$ belongs to $K$, since it is the identity modulo $2B$, stabilizes $\ell$, and has real spinor sign $-1$ by @lem:minus-identity-spinor-norm. For every subgroup $K\leq\Gamma\leq\Orth(B)$, replacing any negative-sign $g$ carrying $\ell$ to another line by $gt$ gives a positive-sign isometry in $\Gamma$ with the same @{term:def:codomain-of-a-map/image} of $\ell$. In particular $\Orth^+(T_\Co)$ has the full @{term:def:group/group}'s one line orbit. The same argument applies to $R_{\gent}$, and its number of line orbits is its number of finite $P$-orbits by the intermediate-group assertion just proved. The labelled presentation’s central sign question (@qst:gamma-co-sign-is-realised) is immaterial for unoriented line orbits, since the two signs fix every line.
:::

::: {.remark #rmk:coble-zero-cusp-count-subgroups title="The $0$-cusp count for $R_{\gent}$ and $\Gamma_{\Co,2}$"}

In @thm:coble-zero-cusp-count(3), the count for $R_{\gent}=\rho^{-1}(P)$ is four by @thm:cusp-lifting(1) and @prop:coble-cong-point-stabilizer. By the integral sign correction of @thm:o2-positive-parabolic-families and the actual stack @{term:def:group/group} identification, the degree-two arithmetic quotient has the same four line orbits.
:::

::: {.corollary #cor:coble-eight-standard-line-counts title="Line, plane and flag orbits for all eight standard orthogonal subgroups"}

Let $T=T_\Co=B(2)$, $O=\Orth(T)$, $K=\ker\rho_T$, and let $O^+=\ker\spinornorm_\bR$, $SO=\ker\det$, and $SO^+=SO\intersect O^+$. Then the numbers of orbits (@def:group-orbit) of @{term:def:saturation/primitive} isotropic lines, @{term:def:saturation/primitive} isotropic planes and incident line-plane flags are

| Arithmetic subgroup of $\Orth(T)$ | Line orbits | Plane orbits | Flag orbits | Incidence edges |
| --- | ---: | ---: | ---: | ---: |
| $O$, $SO$, $O^+$, $SO^+$ | $1$ each | $1$ each | $1$ each | $1$ each |
| $K$, $K\intersect SO$, $K\intersect O^+$, $K\intersect SO^+$ | $527$ each | $189\,720$ each | $569\,160$ each | $569\,160$ each |

The line counts also hold for @{term:def:saturation/primitive} isotropic vectors.

:::

::: {.proof}

Fix a @{term:def:saturation/primitive} isotropic vector (@def:isotropic-subspace) $v\in B$. By @lem:odd-unimodular-isotropic-splitting(1), there is an integral orthogonal decomposition $B=U\perp M$ with $v\in U$ and $M\cong\latI_{1,8}$. Choose a vector $d$ of square $-1$ in the standard [diagonal]{.other-sense} basis of $M$. Its integral reflection $r_d$ fixes $U$ pointwise, so fixes $v$, and satisfies $r_d(x)=x+2(x,d)_B d\equiv x\pmod{2B}$ for every $x\in B$. Thus $r_d\in K\intersect\Stab_O(v)$, with $\det(r_d)=-1$ and normalized real spinor norm $+1$ (the reflection is in a negative vector; see @def:spinor-norm).

The isometry $h=\id_U\oplus(-\id_M)$ also fixes $v$ and belongs to $K$, since it is the identity modulo $2B$. It has $\det(h)=(-1)^9=-1$ and $\spinornorm_\bR(h)=-1$ by @lem:minus-identity-spinor-norm, since $M$ has positive index (@def:maximal-positive-definite-subspace) one. Hence the pairs $(\det,\spinornorm_\bR)$ of $r_d$ and $h$ are $(-1,+1)$ and $(-1,-1)$, which generate $\{\pm1\}^2$. Therefore the stabilizer (@def:group-orbit) of every @{term:def:saturation/primitive} isotropic vector inside $K$ maps onto both determinant and normalized-spinor characters simultaneously: transport these two witnesses by an isometry of $B$, using transitivity from @lem:I29-plus-line-transitivity and normality of $K$.

If $G$ is any of $O,SO,O^+,SO^+$, every $O$-orbit of @{term:def:saturation/primitive} isotropic vectors is one $G$-orbit: for $g\in O$ sending $v$ to $v'$, multiply $g$ on the right by a suitable element of $\Stab_K(v)$ to make both required characters equal to $+1$, without changing $gv=v'$. Since $O$ is transitive, each of the four @{term:def:group/groups} has one orbit. Likewise, every $K$-orbit is one orbit for each of $K$, $K\intersect SO$, $K\intersect O^+$ and $K\intersect SO^+$, because the same adjustment can be made inside $K$. There are $527$ such $K$-orbits by @thm:coble-zero-cusp-count(1), (2). Finally, the vector-to-line map is a bijection on orbit sets for each of the eight @{term:def:group/groups}: $O$ is transitive on primitive vectors, and for each $v$ the vectors $v$ and $-v$ are already in one $K\intersect SO^+$-orbit by the same character-adjustment argument applied to $-\id_B\in K$. Thus no further identification occurs upon passing to unoriented lines.

For planes and flags, take the standard @{term:def:saturation/primitive} isotropic plane $P=\generators{e_1,e_2}$ of the Witt decomposition $B=U_1\perp U_2\perp\generators{-1}^{7}$, and the line $\ell=\ZZ e_2\subset P$. Reflection in one of the seven negative norm-one basis vectors of $\generators{-1}^{7}$ fixes $P$ and $\ell$ pointwise, lies in $K$ and has $(\det,\spinornorm_\bR)=(-1,+1)$ by the same reflection formula as above. The isometry $\tau=-\id_{U_1}\oplus\id_{U_2\perp\generators{-1}^{7}}$ preserves $P$, fixes $\ell$ pointwise, lies in $K$ and has $(\det,\spinornorm_\bR)=(+1,-1)$ by @thm:coble-plane-stabilizer-image(5). These two elements generate all four determinant/spinor character pairs inside the stabilizer of the flag. By @thm:plane-transitivity-tco and the integral $GL_2(\ZZ)$ Levi action of @thm:coble-plane-stabilizer-image(1), $O$ is transitive on @{term:def:saturation/primitive} isotropic flags; conjugating the two witnesses gives full character @{term:def:codomain-of-a-map/image} in every flag stabilizer, hence also every plane stabilizer. The same character-adjustment argument shows that none of the three character restrictions splits an $O$-orbit or a $K$-orbit of planes or flags. The full @{term:def:group/group} therefore has one plane orbit and one flag orbit; the @{term:def:kernel-cokernel} has $189\,720$ plane orbits and $569\,160$ flag orbits by @thm:coble-plane-stabilizer-image(5) and @thm:cusp-lifting(3), respectively. This proves the remaining columns.

For $K$, a line orbit is specified by its nonzero discriminant class $c$, and a plane orbit by its pair $(J,s)$, by @thm:cusp-lifting(1), (2). A flag orbit is specified by $(J,s,c)$ with $0\ne c\in J$, by @thm:cusp-lifting(3). Consequently the forgetful map from flag orbits to incidence edges is injective (@def:injective-map), hence bijective: it is the map $e$ of @thm:coble-integral-incidence at $H=1$, whose condition ($\ast$) is vacuous there (@cor:coble-integral-incidence-rows(1)). The three determinant/spinor restrictions of $K$ have exactly the same line, plane and flag orbits, so the same edge count $569\,160$ applies to them. Each full-group character restriction has just one line and one plane orbit and a flag between them, so its incidence relation consists of one edge. This proves the final column.

More precisely, the incidence graph of each of the four @{term:def:kernel-cokernel} character subgroups is $(1080,3)$-biregular: each of its $527$ line vertices $c$ belongs to $135$ isotropic subgroups $J$ (@cor:coble-zero-one-cusp-incidence), and each $J$ has eight stars (@def:plane-star) (@lem:plane-stars), so $c$ has $135\cdot8=1080$ neighboring plane vertices $(J,s)$. Each of its $189\,720$ plane vertices has exactly the three nonzero elements of $J$ as neighbors. Both sums of vertex degrees give $527\cdot1080=189\,720\cdot3=569\,160$ edges. This determines the complete finite combinatorial incidence relation from the proved integral orbit @{term:def:injective-map/fibres}. The enumeration is given in `computations/reports/coble_gco_plane-orbits.py`.

:::

::: {.remark #rmk:coble-zero-cusp-reproduction title="Primitive isotropic line representatives"}

The representative lists for $K$ and $K\cap\Orth^+(T_\Co)$ each contain $527$ @{term:def:saturation/primitive} isotropic vectors of divisor $2$ with distinct nonzero divided classes; see the computation record sage-extensions#357 at `4533f0fdbe`. The split-signature and complement-surjectivity assertions used in that calculation are proved in @lem:isotropic-classes-lift and @lem:cusp-vector-stabilizer-image.
:::

## The isotropic subgroups of order $4$ and the integral plane stabilizer

::: {.proposition #prop:coble-planecusp-finite title="The isotropic subgroups of order $4$ of $A_{T_\Co}$"}
Let $B$, $T_\Co = B(2)$, $\rho$, $q$ and $A = A_{T_\Co}$ be as in this section, and let $P\subset B$ be a @{term:def:saturation/primitive} isotropic plane.

1. Every primitive vector $p\in P$ has $\operatorname{div}_{T_\Co}(p) = 2$ and a nonzero class $[p/2]\in A$. The subgroup $J(P)\definedas\im(P/2)\leq A$ is isotropic of order $4$, its three nonzero elements are the classes of the primitive vectors of $P$, and $\rho(g)(J(P)) = J(g(P))$ for $g\in\Orth(B)$.
2. $\Orth(q)$ acts transitively on the isotropic subgroups of order $4$ of $A$, and each of them is $J(P')$ for a @{term:def:saturation/primitive} isotropic plane $P'\subset B$.
3. There are $23715 = 527\cdot 270/6$ isotropic subgroups of order $4$ of $A$, and $23715 = 1575+270+9450+3780+8640$ is the sum of the five orbit (@def:group-orbit) sizes of @tbl-finite-plane-orbits.
4. For each such subgroup $J$, $\abs{\Stab_{\Orth(q)}(J)} = 1\,981\,808\,640 = 2^{21}\cdot 3^3\cdot 5\cdot 7$.
:::

::: {.proof}

(1) The pairing $B\to P^*$, $b\mapsto(p\mapsto(p,b))$, is onto because $B$ is unimodular and $P$ is @{term:def:saturation/primitive}. So $\operatorname{div}_B(p) = 1$ and $\operatorname{div}_{T_\Co}(p) = 2$. Primitivity gives $P\intersect 2B = 2P$, so $P/2P$ injects into $A = B/2B$ and $[p/2]\neq 0$. Thus $J(P)\cong P/2P$ has order $4$, and its nonzero elements are the classes of the primitive vectors of $P$. For $p\in P$, $q([p/2]) = (p,p)_B/2 = 0$, so $J(P)$ is isotropic. The equivariance is the definition of $\rho$.

(2) Let $\bar w_0$ be the characteristic class of $q$, the class with $b(x,x) = b(x,\bar w_0)$ for all $x\in A$. For $x$ in an isotropic subgroup $J$, $b(x,\bar w_0) = b(x,x) \equiv q(x) = 0 \pmod\ZZ$, so $J\iscontainedin\bar w_0^{\perp}$. So the isotropic subgroups of order $4$ are the totally isotropic $2$-planes of the plus-type quadratic space $\bar w_0^{\perp}$, and $2$ is less than its Witt index $5$. So $\Orth(q)$ is transitive on them by Witt's theorem over $\bF_2$. The map $\rho$ is onto $\Orth(q)$ (@thm:two-elementary-surjectivity), so every such $J$ is $\rho(g)(J(P)) = J(g(P))$ for some $g\in\Orth(B)$.

(3) For each nonzero isotropic $u\in A$, the isotropic $v\in u^{\perp}\sm\generators{u}$ number $270$: $u^{\perp}/\generators{u}$ is of plus type and dimension $8$ with $135$ nonzero singular vectors, and each of them lifts to the two vectors $au+w$, $a\in\bF_2$. There are $527$ nonzero isotropic $u$ (@lem:isotropic-classes-lift(2)), and each subgroup of order $4$ contains $\abs{GL_2(\bF_2)} = 6$ ordered pairs $(u,v)$ of distinct nonzero elements. So there are $527\cdot 270/6 = 23715$ subgroups.

(4) By (2) and (3), $\abs{\Stab_{\Orth(q)}(J)} = \abs{\Orth(q)}/23715$. By @lem:isotropic-classes-lift(2) and @lem:cusp-vector-stabilizer-image(1), $\abs{\Orth(q)}/527 = 89\,181\,388\,800$. So $\abs{\Stab_{\Orth(q)}(J)} = 89\,181\,388\,800\cdot 527/23715 = 1\,981\,808\,640$.
:::

::: {.theorem #thm:coble-plane-stabilizer-image title="The integral plane stabilizer and its discriminant image"}
Let $B = U\perp U\perp\generators{-1}^{7}$, with isotropic bases $e_1,f_1$ and $e_2,f_2$ of the two hyperbolic planes and the basis $d_1,\dots,d_7$ of $D = \generators{-1}^{7}$. Let $P = \generators{e_1,e_2}$, so that $D\cong P^{\perp B}/P$, and let $J = \im(P/2)$. Normalize the discriminant forms on $A = A_{T_\Co} = B/2B$ by
$$ b\qty{[x/2],[y/2]} = \tfrac{(x,y)_B}{2}\ \mathrm{mod}\ \ZZ, \qquad q\qty{[x/2]} = \tfrac{(x,x)_B}{2}\ \mathrm{mod}\ 2\ZZ , $$
and put $\beta = 2b\bmod 2$, so that $\beta([x/2],[y/2]) = (x,y)_B\bmod 2$. Write $j_i = [e_i/2]$, $\bar d_i = [d_i/2]$ and $\bar w = [w/2]$ for $w\in B$, and let $\bar w_0 = [w_0/2]$ with $w_0 = \sum_i d_i$.

1. (Parabolic factorization.) $\Stab_{\Orth(B)}(P) = L\ltimes U$. Here $L\cong GL_2(\ZZ)\times\Orth(D)$ is the @{term:def:group/group} of the isometries $\gamma\oplus(\gamma^{-1})^{T}\oplus\delta$ of the Witt decomposition $B = P\oplus\generators{f_1,f_2}\oplus D$, in the block order $P$, $P^*\cong\generators{f_1,f_2}$, $D$. The @{term:def:group/group} $U$ is the @{term:def:kernel-cokernel} of the action of $\Stab_{\Orth(B)}(P)$ on $P$ and on $P^{\perp B}/P$.
2. (Discriminant @{term:def:codomain-of-a-map/images}.) The transposition of the two hyperbolic planes and the shears of $GL_2(\ZZ)$ map onto $GL(J)\cong S_3$. The signed permutations of $D$ map onto the @{term:def:group/group} $S_7$ of the coordinate permutations of the $\bar d_i$. For $w\in D^{\mathrm{ev}}$, the sublattice of the $w\in D$ with $w^2$ even, the Eichler transvection $E_{e_i,w}$ maps to
$$ \bar x\mapsto\bar x + \beta(\bar x,j_i)\bar w + \qty{\beta(\bar x,\bar w) + \tfrac{w^2}{2}\beta(\bar x,j_i)}j_i , $$
and $\sigma = E_{e_1,e_2}$ maps to the transvection $\bar x\mapsto\bar x + \beta(\bar x,j_1)j_2 + \beta(\bar x,j_2)j_1$.
3. (The @{term:def:codomain-of-a-map/image}.) $\abs{\rho\qty{\Stab_{\Orth(B)}(P)}} = 30240\cdot 2^{13} = 247\,726\,080 = 2^{18}\cdot 3^3\cdot 5\cdot 7$.
4. (The @{term:def:index}.) $\bqty{\Stab_{\Orth(q)}(J) : \rho(\Stab_{\Orth(B)}(P))} = 8 = \bqty{\Orth^+(6,2) : S_7} = \bqty{S_8 : S_7}$.
5. (The orbit (@def:group-orbit) @{term:def:injective-map/fibres}.) Let $\ker\rho\iscontainedin\Gamma\iscontainedin\Orth(B)$, and put $Q = \Orth(q)$, $H = \rho(\Gamma)$, $F = \Stab_Q(J)$ and $S = \rho\qty{\Stab_{\Orth(B)}(P)}$. For $k\in Q$, put $\Gamma_{kJ}=\Gamma\intersect\rho^{-1}(\Stab_Q(kJ))$. The $\Gamma_{kJ}$-orbits of the @{term:def:saturation/primitive} isotropic planes $P'\subset B$ with $J(P') = kJ$ are in bijection with the double cosets
$$ \qty{k^{-1}Hk\intersect F}\backslash F / S . $$
In particular:
   a. for $\Gamma = \ker\rho$ there are $\abs{F/S} = 8$ orbits over each $J'$;
   b. for $\Gamma = \Orth(B)$ there is one orbit;
   c. for $\widetilde\Orth^+(T_\Co) = \Orth^+(B)\intersect\ker\rho$ there are $8$ orbits over each of the $23715$ subgroups of @prop:coble-planecusp-finite, so $8\times 23715 = 189\,720$ orbits of @{term:def:saturation/primitive} isotropic planes in all.
:::

::: {.proof}

(1) The @{term:def:group/group} $\Stab_{\Orth(B)}(P)$ acts on $P$ and on $P^{\perp B}/P\cong D$, and $U$ is the @{term:def:kernel-cokernel} of the resulting map $\Stab_{\Orth(B)}(P)\to GL(P)\times\Orth(D)$. In the Witt decomposition, $P$ and $D$ are orthogonal, $\generators{f_1,f_2}$ is orthogonal to $D$ and in hyperbolic duality with $P$, and $GL(P)$ acts on $\generators{f_1,f_2}\cong P^*$ by the contragredient action. So each $\gamma\oplus(\gamma^{-1})^{T}\oplus\delta$ is an isometry of $B$ that stabilizes $P$ and induces $(\gamma,\delta)$. These elements form a subgroup $L$ that maps isomorphically onto $GL_2(\ZZ)\times\Orth(D)$. So the map is onto, $L$ splits it, and $\Stab_{\Orth(B)}(P) = L\ltimes U$.

Let $u\in U$. Since $u$ fixes $P$ and $P^\perp/P$, its action on $f_i$ is $f_i+w_i+p_i$ for $w_i\in D$ and $p_i\in P$. The isotropy of $u(f_i)$ forces $(w_i,w_i)_D$ to be even (the remaining [diagonal]{.other-sense} term is twice an integer), so $w_i\in D^{\mathrm{ev}}$. Composing with the inverses of the integral Eichler transvections $E_{e_i,w_i}$ removes both $D$-components. Write $u'\in U$ for what remains. Since $u'$ still fixes $P$ and $P^{\perp B}/P$, it acts by $u'(f_i) = f_i+p_i$ and $u'(d) = d+p'_d$ with $p_i,p'_d\in P$: the $D$-components have been removed from $u'(f_i)$, and the transvections move $d$ only by $-(w_i,d)e_i\in P$.
No translation $D\to P$ survives. For $d\in D$ the isometry property gives
$$ 0 = (u'(d),u'(f_i)) = (d,f_i)+(d,p_i)+(p'_d,f_i)+(p'_d,p_i) = (p'_d,f_i), $$
where $(d,f_i) = 0$ because $D$ is orthogonal to $P$ and to $\generators{f_1,f_2}$, $(d,p_i) = 0$ because $P\perp D$, and $(p'_d,p_i) = 0$ because $P$ is totally isotropic. Writing $p'_d = a_1e_1+a_2e_2$, one has $(p'_d,f_i) = a_i$ because $(e_j,f_i) = \delta_{ji}$, so $a_1 = a_2 = 0$ and $p'_d = 0$.
What remains therefore fixes $P$ and $D$ pointwise and maps $f_i\mapsto f_i+\sum_j c_{ji}e_j$; preservation of the bilinear form then gives
$$ 0 = (u'(f_i),u'(f_k)) = (f_i,f_k)+(f_i,p_k)+(p_i,f_k)+(p_i,p_k) = c_{ik}+c_{ki}, $$
so $C=(c_{ji})$ is skew-symmetric with zero diagonal. For $\rank P=2$ this is an integral power of the central shear $E_{e_1,e_2}$.
The integral congruence conditions met here are exactly these: $w_i^2$ even, which is what makes $E_{e_i,w_i}$ integral (@prop:eichler-integrality-criterion, applied in the odd lattice $B$); $\alpha = -\tfrac12 w_i^2\in\ZZ$, the coefficient of $e_i$ that the transvection contributes to $f_i$; and $c_{ik}+c_{ki} = 0$, the remaining $c_{ji}$ being arbitrary integers. There is no further condition: for $w_i\in D^{\mathrm{ev}}$ and any integral skew-symmetric $C$, the two transvections and the resulting central shear are integral isometries of $B$ fixing $P$. Hence $U$ is generated by the two families $E_{e_i,w}$, $w\in D^{\mathrm{ev}}$, and the central shear. The vectors $d_j+d_7$ for $1\leq j\leq6$ together with their conjugates $d_j-d_7$ under the sign reflection of $d_7$ generate $D^{\mathrm{ev}}$: the first six sums and $2d_7$ form an integral basis of determinant $2$. The six adjacent swaps and the seven sign reflections generate $\Orth(D)=(\ZZ/2)^7\rtimes S_7$, while the displayed swap and shear generate $GL_2(\ZZ)$. This proves that the $28$ integral matrices in `computations/reports/coble_complete_plane_parabolic_generators.json` generate the entire $L\ltimes U$. The seven sign reflections are trivial modulo $2$.

(2) $GL_2(\ZZ)\to GL_2(\bF_2)\cong S_3$ is onto, and $GL(P)$ acts on $J = P/2P$ by its reduction. $\Orth(D)$ is the @{term:def:group/group} of signed permutations of the $d_i$, and the signs act trivially modulo $2$. So $\rho(\Orth(D))\cong S_7$, of order $5040$, inside $\Orth(\generators{-\tfrac12}^{7})$. For $w\in D^{\mathrm{ev}}$, @def:eichler-siegel gives $E_{e_i,w}(x) = x + (e_i,x)w - \qty{(w,x) + \tfrac{w^2}{2}(e_i,x)}e_i$ with $\tfrac{w^2}{2}\in\ZZ$; its reduction modulo $2B$ is the displayed map. The vector $e_2$ is isotropic and orthogonal to $e_1$, so $E_{e_1,e_2}(x) = x + (e_1,x)e_2 - (e_2,x)e_1$, whose reduction is the displayed transvection. The elements $E_{e_i,w}$ and $\sigma$ fix $P$ and $P^{\perp B}/P$ pointwise, so they lie in $U$.

(3) $U$ fixes $P$ and $P^{\perp B}/P$ pointwise, so $\rho(U)$ fixes $J$ and $J^{\perp}/J$ pointwise and lies in the unipotent radical of $\Stab_{\Orth(q)}(J)$. By (2), the @{term:def:codomain-of-a-map/image} of $L$ is $S_3\times S_7$, of order $30240$. The unipotent radical has order $2^{13}$. In the Witt block order $J\oplus J^*\oplus V_6$ of the plus-type ten-space $\bar w_0^{\perp}$, which matches $P\oplus P^*\oplus D$, its elements are the block matrices with identity diagonal blocks. Their free parameters are the blocks of linear maps $J\to V_6$, of size $2\times 6$ over $\bF_2$, which give $2^{12}$ elements, and the $J$-valued block. A $J$-valued block map
$$ \bar x\mapsto\bar x + a_1\beta_1 j_1 + a_2\beta_1 j_2 + a_3\beta_2 j_1 + a_4\beta_2 j_2, \qquad \beta_i = \beta(\bar x,j_i),\ a_i\in\bF_2, $$
preserves $q$ if and only if $a_1\beta_1 + (a_2+a_3)\beta_1\beta_2 + a_4\beta_2 \equiv 0$ identically, because $q(\bar x+\delta) = q(\bar x)+\beta(\bar x,\delta)$ and $q(\delta) = 0$ for $\delta\in J$. This forces $a_1 = a_4 = 0$ and $a_2 = a_3$. So the block has the two elements: the identity and the transvection $\bar x\mapsto\bar x+\beta(\bar x,j_1)j_2+\beta(\bar x,j_2)j_1$. This gives $2^{12}\cdot 2 = 2^{13}$.
The elements of (2) attain each block. The classes $[w/2]$ of $w\in D^{\mathrm{ev}}$ are the even-weight classes, that is all of $V_6$, so the $E_{e_i,w}$ realize all linear maps $\generators{j_i}\to V_6$ for each $i$. The element $\sigma$ realizes the $J$-valued block. Hence $\abs{\rho(\Stab_{\Orth(B)}(P))} = 30240\cdot 2^{13} = 247\,726\,080$.

(4) The space $J^{\perp}/J$ is seven-dimensional over $\bF_2$ and spanned by the $\bar d_i$. It has the descended quadratic form, because $J$ is totally isotropic and $b(J,J^{\perp}) = 0$, so $q(x+j) = q(x)$. Since $(w_0,w_0)_B = -7$, $q(\bar w_0) = -\tfrac72 \equiv \tfrac12$ and $b(\bar w_0,\bar w_0) = -\tfrac72 \equiv \tfrac12 \neq 0$. So $\bar w_0$ is not in the radical of $b$, and
$$ V_6 \definedas \bar w_0^{\perp} \cap J^{\perp}/J = \theset{\textstyle\sum c_i \bar d_i : \sum c_i \equiv 0 \pmod 2} $$
is six-dimensional, with $J^{\perp}/J = \generators{\bar w_0} \perp V_6$. On $V_6$ the form is $q(\sum c_i \bar d_i) = -\tfrac{\mathrm{wt}}{2} \bmod 2$, where $\mathrm{wt} = \sum c_i$ is even, so $q$ is $\bF_2$-valued on $V_6$. It is nondegenerate of plus type. The classes with $q = 0$ are those of weight $\equiv 0 \pmod 4$, and they number $\binom70 + \binom74 = 36 = 2^5 + 2^2$, the plus-type count $2^{2m-1}+2^{m-1}$ at $m = 3$.
The Levi factor of $\Stab_{\Orth(q)}(J)$ is $S_3\times\Orth^+(6,2)$, and $\Orth^+(6,2)\cong S_8$ acts on $V_6$ and fixes the characteristic class $\bar w_0$. The Levi factor $L$ acts on $P^{\perp B}/P\cong D$ through $\Orth(D)$, the signed permutation @{term:def:group/group} of order $2^7\cdot 7!$, whose @{term:def:codomain-of-a-map/image} modulo $2$ is the $S_7$ of (2). By (3), $\rho(\Stab_{\Orth(B)}(P))$ contains the unipotent radical of $\Stab_{\Orth(q)}(J)$, and its Levi @{term:def:codomain-of-a-map/image} is $S_3\times S_7$. So the @{term:def:index} is $\bqty{S_3\times S_8 : S_3\times S_7} = \bqty{S_8 : S_7} = 8$, and indeed $1\,981\,808\,640/247\,726\,080 = 8$ by (3) and @prop:coble-planecusp-finite(4).

(5) By @thm:plane-transitivity-tco, every @{term:def:saturation/primitive} isotropic plane of $B$ is $g(P)$ for some $g\in\Orth(B)$. By @prop:coble-planecusp-finite(1), $J(g(P)) = \rho(g)J$. So the planes $P'$ with $J(P') = J$ form the orbit of $P$ under $\rho^{-1}(F)$, and the $\Gamma$-orbits on it are the double cosets
$$ \qty{\Gamma\intersect\rho^{-1}(F)}\backslash \rho^{-1}(F) / \Stab_{\rho^{-1}(F)}(P) . $$
Since $\ker\rho\iscontainedin\Gamma$, they reduce modulo $\ker\rho$ to $(H\intersect F)\backslash F/S$. For $k\in Q$ with a lift $\tilde k\in\Orth(B)$, the planes $P'$ with $J(P') = kJ$ form the orbit of $\tilde k(P)$ under $\rho^{-1}(kFk^{-1})$. The full @{term:def:group/group} $\Gamma$ need not preserve this @{term:def:injective-map/fibre}; its subgroup $\Gamma_{kJ}$ does. Conjugation by $\tilde k$ identifies the $\Gamma_{kJ}$-orbits in that @{term:def:injective-map/fibre} with the double cosets $(k^{-1}Hk\intersect F)\backslash F/S$. The full $\Gamma$-orbit classification is obtained by taking one $kJ$ from each $H$-orbit on isotropic order-$4$ subgroups and then taking these @{term:def:injective-map/fibre} orbit sets: any element of $\Gamma$ relating two planes over the same $kJ$ necessarily belongs to $\Gamma_{kJ}$.
For $H = 1$ this is $F/S$, of order $8$ by (4). For $H = Q$ there is one double coset over each $J'$, and $Q$ is transitive on the $J'$ (@prop:coble-planecusp-finite(2)), so there is one orbit.
For (c), $\widetilde\Orth^+(T_\Co)\iscontainedin\ker\rho$ has @{term:def:index} at most $2$, and a $\ker\rho$-orbit of planes is one $\widetilde\Orth^+(T_\Co)$-orbit if the stabilizer (@def:group-orbit) in $\ker\rho$ of one of its planes contains an element outside $\Orth^+(B)$. Let $\tau = -\id_{U_1}\oplus\id_{U_2\perp D}$. Then $\tau(e_1) = -e_1$ and $\tau(e_2) = e_2$, so $\tau$ stabilizes $P$. It is the identity modulo $2B$, so $\tau\in\ker\rho$. Its normalized real spinor norm (@sec-lattice-spinor-norm) is $\spinornorm_\bR(-\id_{U_1}) = [(-1)^1] = -1$ by @lem:minus-identity-spinor-norm, since $U_1$ has positive index (@def:maximal-positive-definite-subspace) one. For $k\in\Orth(B)$, $k\tau k^{-1}$ lies in $\ker\rho$, stabilizes $k(P)$ and has spinor norm $-1$. So no $\ker\rho$-orbit splits, and (a) together with @prop:coble-planecusp-finite(3) gives $8\times 23715 = 189\,720$ orbits.
:::
