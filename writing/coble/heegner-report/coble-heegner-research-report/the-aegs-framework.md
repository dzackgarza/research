# The AEGS framework {#sec-aegs-framework}

## The projective Klein-four diagram {#sec-aegs-projective}

Let $Y=\bP^1\cross\bP^1$ and $\tau(x,y)=(-x,-y)$ on the dense @{term:def:split-torus/torus}.
Let $B\in|-2K_Y|=|\mathcal O_Y(4,4)|$ be $\tau$-invariant, with at worst ADE singularities, and assume that $B$ avoids the four fixed points of $\tau$.
The double cover $\pi:X\too Y$ branched along $B$ is a @{term:def:k3-surface/k3-surface} with at worst ADE singularities.
Writing $X$ as $z^2+f(x,y)=0$, one has three commuting @{term:def:endomorphism-monoid/involutions}

$$
\iota_{\mathrm{dP}}(x,y,z)=(x,y,-z),
$$

$$
\iota_{\mathrm{En}}(x,y,z)=(-x,-y,-z),
$$

$$
\iota_{\mathrm{Nik}}(x,y,z)=(-x,-y,z)
  =\iota_{\mathrm{dP}}\iota_{\mathrm{En}}.
$$

The first two are nonsymplectic and the product is symplectic.
The quotient $Z=X/\iota_{\mathrm{En}}$ is generically Enriques, while $X/\iota_{\mathrm{Nik}}$ is a @{term:def:k3-surface/k3-surface} with eight $A_1$ singularities.
The AEGS stable-pair divisor is the ramification of the del Pezzo @{term:def:endomorphism-monoid/involution} (see [@AEGS25, §§2.1, 2.4]).

## Lattice conventions of AEGS {#sec-aegs-lattices}

The @{term:def:endomorphism-monoid/involutions} act on $L_{K3}=U^3\oplus E_8^2$ with eigenspaces

$$
S_{\mathrm{dP}}\cong U(2),
\qquad
T_{\mathrm{dP}}\cong U\oplus U(2)\oplus E_8^2,
$$

$$
S_{\mathrm{En}}\cong U(2)\oplus E_8(2),
\qquad
T_{\mathrm{En}}\cong U\oplus U(2)\oplus E_8(2).
$$

The degree-$4$ K3 @{term:def:numerical-polarization/polarization} is a vector $H\in S_{\mathrm{dP}}\subset S_{\mathrm{En}}$ with $H^2=4$.

::: {.theorem #thm:aegs-rigidity title="AEGS embedding rigidity"}
The @{term:def:primitive-embedding} chain

$$
T_{\mathrm{En}}\embeds T_{\mathrm{dP}}
  \embeds L_{K3}
$$

is unique up to $O(L_{K3})$.
:::

::: {.proof proves="thm:aegs-rigidity"}

This is [@AEGS25, Lem. 2.4].
:::

## AEGS arithmetic groups and period maps {#sec-aegs-groups}

For a chosen @{term:def:hsd-period-domain/period} component, the AEGS @{term:def:group/group} is

$$
\Gamma_{\mathrm{En},2}
 =\im\qty{
   \{g\in O(L_{K3}):gI_{\mathrm{En}}=I_{\mathrm{En}}g,
                         \ g(H)=H,\ g(\bD(T_{\mathrm{En}}))=\bD(T_{\mathrm{En}})\}
   \too O(T_{\mathrm{En}})
  }.
$$

They prove that this is the @{term:def:group-orbit/stabilizer} of the Enriques @{term:def:period-map/period} subdomain inside the del Pezzo @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient.
Consequently the period-domain inclusion gives a finite generically @{term:def:injective-map} $\mcf_{\mathrm{En},2} \too \mcf_{(2,2,0)}$.

::: {.proposition #prop:coble-and-unigonal-heegner-divisors title="The Coble divisor and the unigonal divisor"}
With the full @{term:def:group/group} $\Gamma^K_{\mathrm{En}}=O(T_{\mathrm{En}})$ of @def:gamma-co-groups, the quotient $\mcf_{(10,10,0)}$ of the two-component [domain]{.other-sense} by $\Gamma^K_{\mathrm{En}}$ is equivalently the quotient of $\bD(T_{\mathrm{En}})$ by the component @{term:def:group-orbit/stabilizer} $O^+(T_{\mathrm{En}})$, as in @thm:normalization.

1. Up to $\Gamma^K_{\mathrm{En}}$ there is a unique $(-2)$-vector $\alpha\in T_{\mathrm{En}}$. The discriminant divisor $\Delta=\alpha^\perp\subset\bD(T_{\mathrm{En}})/\Gamma^K_{\mathrm{En}}$ generically parameterizes quotients of @{term:def:nodal-k3-surface/nodal-k3-surfaces} by an @{term:def:endomorphism-monoid/involution} that fixes a node. These quotients are singular models of rational @{term:def:coble-surface/coble-surfaces} with a $\frac{1}{4}(1,1)$ singularity.

2. Namikawa (1985, Thm. 2.15 and Prop. 6.2), as recalled by [Gritsenko--Hulek, §3, p. 8](https://arxiv.org/pdf/1502.02723#page=8), distinguishes two full-group @{term:def:group-orbit/orbits} of $(-4)$-vectors in $T_{\mathrm{En}}$ by @{term:def:lattice-divisibility/divisibility}. The @{term:def:two-elementary-isotropic-types/even} @{term:def:group-orbit/orbit} has @{term:def:lattice-divisibility/divisibility} two and complement $\langle4\rangle\oplus U\oplus E_8(2)$; away from the $(-2)$ arrangement its divisor parameterizes @{term:def:nodal-enriques-surface/nodal-enriques-surfaces}. The @{term:def:two-elementary-isotropic-types/odd} @{term:def:group-orbit/orbit} has @{term:def:lattice-divisibility/divisibility} one and complement $\langle4\rangle\oplus U(2)\oplus E_8(2)$; its general point is @{term:def:unnodal-coble-point-set/unnodal}. It must not be identified with the quadric-cone model.

3. Alexeev--Engel--Garza--Schaffler [@AEGS25, §2.2] describe the special @{term:def:projective-variety/projective} diagram with $(Y,L)=(\bP(1,1,2),\mathcal O(4))$. In the smooth Enriques resolution of the general @{term:def:closed-cone/cone} presentation, the @{term:def:numerical-polarization/polarization} is @{term:def:nef-cone/nef} but not @{term:def:ample-line-bundle}: the double cover of the quadric @{term:def:closed-cone/cone} is the contracted K3 model, not the Enriques quotient. The Horikawa construction (as described by Creutz--Viray [@CV15, §7.1]) has branch avoiding the vertex, so on the resolved K3 the exceptional section of the ruled resolution lifts to two disjoint rational curves $C_1,C_2$ interchanged by the @{term:def:free-group-action/free} @{term:def:endomorphism-monoid/involution}. Their difference $r=C_1-C_2$ is a @{term:def:saturation/primitive} anti-invariant vector of square $-4$ with $(r,t)=2(C_1,t)$ for all anti-invariant $t$. Thus $r$ has @{term:def:lattice-divisibility/divisibility} two in the 2-elementary @{term:def:lattice/lattice}. For the pulled-back hyperplane class $H$, one has $H=C_1+C_2+2F$, where $F$ is the @{term:def:pullback-of-divisor/pullback} of the ruling @{term:def:base-scheme/fibre}. Hence $H\cdot C_i=0$ and unimodular gluing identifies $[r/2]$ with the @{term:def:codomain-of-a-map/image} of $[H/2]$ in the anti-invariant @{term:def:metric-dual/discriminant-group}. This is a polarization-null component of the @{term:def:two-elementary-isotropic-types/even} arrangement, in the sense of [Gritsenko--Hulek, §3, eqs. (9)--(11) and Remark 3.3](https://arxiv.org/pdf/1502.02723#page=9).

Item 1 is [@AEGS25, §2.3]. Item 3 corrects the identification in §2.3 after Def. 2.7, using the authors' §2.2 @{term:def:projective-variety/projective} diagram and the cited antecedents; see the [[source]{.other-sense} [comparison]{.other-sense} and dated correction in research#910](https://github.com/dzackgarza/research/issues/910#issuecomment-7678429660). The [exact]{.other-sense} geometric monodromy and compactification [comparison]{.other-sense} are not consequences of this necessary @{term:def:group-orbit/orbit} identification.
:::

::: {.proof proves="prop:coble-and-unigonal-heegner-divisors"}
The @{term:def:reflection-in-a-vector/reflection} in a vector of square two in $U$ exchanges the two @{term:def:hsd-period-domain/period} components, so @lem:period-quotient-full-domain gives the quotient convention.
The root @{term:def:group-orbit/orbit} is @prop:enriques-period-domain and the local quotient calculation is @prop:horikawa-model.
The @{term:def:two-elementary-isotropic-types/even} and @{term:def:two-elementary-isotropic-types/odd} @{term:def:group-orbit/orbits} and their perpendicular @{term:def:lattice/lattices} are @prop:enriques-nodal-coble-heegner.
The @{term:def:two-elementary-isotropic-types/odd} @{term:not:hyperbolic-polytope-setting/mirror} is distinct from the @{term:def:two-elementary-isotropic-types/even} @{term:def:group-orbit/orbit}, so its general point lies off the @{term:def:nodal-curve/nodal} arrangement.

For the @{term:def:closed-cone/cone} presentation the branch avoids the vertex by [@CV15, §7.1].
Consequently the exceptional section lifts étale to two copies of $\PP^1$.
The @{term:def:endomorphism-monoid/involution} interchanges these copies, so $r=C_1-C_2$ is anti-invariant and $r^2=-4$.
For $t$ anti-invariant, $(r,t)=2(C_1,t)$, and primitivity and @{term:def:exponent-of-abelian-group/exponent} two give @{term:def:lattice-divisibility/divisibility} two.
The @{term:def:pullback-of-divisor/pullback} of the hyperplane on the @{term:def:closed-cone/cone} is the sum of the exceptional section and twice the ruling on the resolution, giving $H=C_1+C_2+2F$ upstairs.
Thus $H\cdot C_i=-2+2=0$ and $(H+r)/2=C_1+F$ is integral.
This last equality is exactly the gluing of the two @{term:def:lattice-discriminant-class/discriminant-classes} and gives the polarization-null component.
:::

## The AEGS compactification theorem {#sec-aegs-main-theorem}

AEGS define @{term:def:ksba-compactification/stable-pairs} $(Z,\epsilon R_Z)$, where $R_Z$ is the divisorial ramification of the descended del Pezzo @{term:def:endomorphism-monoid/involution}.
Their main theorem identifies the normalization of the KSBA closure with a @{term:def:semitoroidal-compactification} described by five explicit @{term:def:semitoroidal-compactification/semifans}.
The @{term:def:ksba-compactification/stable} strata are determined by the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifans} of the five cusp @{term:def:lattice/lattices} (see [@AEGS25, Thm. 5.9]). The proof constructs @{term:def:integral-affine-divisor} models, extends their @{term:def:endomorphism-monoid/involutions}, and takes dlt quotients; the resulting @{term:def:ksba-compactification/stable} contractions determine the relevant @{term:not:coxeter-polytope-faces/walls}.
