# Arithmetic quotients and boundary components {#sec-hsd-arithmetic-boundary}

::: {.definition #def:commensurability title="Commensurability" defines="commensurable"}

Two subgroups of a @{term:def:group/group} are @{term:def:commensurability} when their intersection has finite @{term:def:index} in both [@BH62, §6.1; @Vin67, §5].
:::

::: {.definition #def:faithful-rational-representation title="Faithful rational representation" defines="faithful rational representation of an algebraic group; rational representation; faithful; representation"}

Let $G$ be an algebraic @{term:def:group/group} defined over $\mathbb Q$.
A @{term:def:faithful-rational-representation/rational-representation} of $G$ is a @{term:def:cells/morphism} of algebraic @{term:def:group-object/groups} $\alpha\colon G\to\operatorname{GL}_V$, and it is defined over $\mathbb Q$ when it is a $\mathbb Q$-morphism [@Bor91, §1.6].
It is @{term:def:faithful-rational-representation/faithful} when it is @{term:def:injective-map/injective}, so that $G$ is identified with its @{term:def:codomain-of-a-map/image} in $\operatorname{GL}_n$ by a rational @{term:def:injective-map/injective} homomorphism defined over $\mathbb Q$ [@BH62, §6.1].
:::

:::{.definition #def:hsd-arithmetic-subgroup title="Arithmetic subgroups" defines="$G(\mathbb Z)$; arithmetic subgroup; arithmetic subgroups; arithmetic; initial-arithmetic|Arithmetic; initial-arithmetic-subgroups|Arithmetic subgroups; initial-arithmetic-subgroup|Arithmetic subgroup"}
Let $G$ be a linear algebraic @{term:def:group-object/group} over $\mathbb Q$ with a fixed @{term:def:faithful-rational-representation/faithful} @{term:def:faithful-rational-representation/rational-representation} $G\hookrightarrow\operatorname{GL}_m$. Put $G(\mathbb Z)=G(\mathbb Q)\cap\operatorname{GL}_m(\mathbb Z)$. A subgroup $\Gamma\subset G(\mathbb Q)$ is @{term:def:hsd-arithmetic-subgroup/arithmetic} if it is @{term:def:commensurability} with $G(\mathbb Z)$. This condition is independent of the chosen @{term:def:faithful-rational-representation/faithful} @{term:def:faithful-rational-representation/rational-representation} (see [@BB66, 3.1]).
:::

:::{.definition #def:hsd-parabolic-subgroup title="Parabolic subgroups" defines="parabolic subgroup; rational parabolic; parabolic; parabolics; initial-parabolic|Parabolic"}
For a connected reductive algebraic @{term:def:group-object/group} $G$ over $\mathbb Q$, a subgroup $P\subset G$ is @{term:def:hsd-parabolic-subgroup/parabolic} if $G/P$ is @{term:def:projective-variety/projective}. A @{term:def:hsd-parabolic-subgroup/rational-parabolic} is one defined over $\mathbb Q$. In $\operatorname{SL}_2$, the @{term:def:group-orbit/stabilizer} of a line is @{term:def:hsd-parabolic-subgroup/parabolic}; for the upper-triangular subgroup $B$, the map $gB\mapsto g\langle e_1\rangle$ identifies $\operatorname{SL}_2(\mathbb Q)/B(\mathbb Q)$ with $\mathbb P^1(\mathbb Q)$ [@DS05, §1.5].
:::

Let $\operatorname O(L)^+$ be the subgroup preserving $\Omega_L^+$. For an @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} $\Gamma\subset\operatorname O(L_{\mathbb Q})\cap\operatorname O^+(L_{\mathbb R})$, put

\begin{align*}
F_L(\Gamma)&=\Gamma\backslash\Omega_L^+.
\end{align*}

This is a locally @{term:def:hsd-symmetric-space/symmetric} @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient. Baily–Borel theory makes it a @{term:def:projective-variety/quasiprojective-variety} with a [canonical]{.other-sense} @{term:def:projective-variety/projective} compactification [@BB66]. If $\Gamma$ is @{term:def:group/torsion-free}, its properly discontinuous action makes $F_L(\Gamma)$ a complex manifold. In general, finite @{term:def:group-orbit/stabilizers} give local analytic models that are finite quotients of a complex ball [@GHS13, §5.1].

::: {.definition #def:hsd-orthogonal-modular-form title="Orthogonal modular form" defines="modular form of weight $k$ and character $\chi$; m-k-gamma-chi|$M_k(\Gamma,\chi)$; orthogonal"}
Suppose $n\geq3$, and let $\widetilde\Omega_L^+\subset L\otimes\mathbb C$
be the @{term:def:codomain-of-a-map/inverse-image} of $\Omega_L^+$ under projectivization, with the zero
vector removed. A @{term:def:hsd-orthogonal-modular-form} for a
finite-index subgroup $\Gamma\subset\operatorname O^+(L)$ is a holomorphic
function $f:\widetilde\Omega_L^+\to\mathbb C$ satisfying
$$
f(tz)=t^{-k}f(z),\qquad f(\gamma z)=\chi(\gamma)f(z)
\quad(t\in\mathbb C^*,\ \gamma\in\Gamma).
$$
Write $M_k(\Gamma,\chi)$ for this vector space. The homogeneity condition is
on the affine @{term:def:closed-cone/cone}, not on its projectivization [@GHS13, Definition 6.4].
:::

For $n\geq3$, Koecher's principle supplies holomorphy at the rational
boundary. In lower dimensions that condition must be imposed separately
[@GHS13, §6.1]. With trivial character, multiplication of forms gives the
graded ring
$$
M_\bullet(\Gamma)=\bigoplus_{k\geq0}M_k(\Gamma,1),\qquad
F_L(\Gamma)^{\mathrm{BB}}=\operatorname{Proj}M_\bullet(\Gamma).
$$
The degree-zero term contains the constants. A sufficiently divisible power
of the automorphic line descends to an @{term:def:ample-line-bundle/ample-line-bundle} $\mathcal L$ on the
compactification; passing to the corresponding Veronese subring gives the
same Proj. Its degree-$m$ piece is $H^0(F_L(\Gamma)^{\mathrm{BB}},\mathcal
L^{\otimes m})$. This is the section-ring interpretation of the
Baily–Borel construction [@BB66, Thm. 10.11].

Its @{term:def:hsd-boundary-component/rational-boundary-components} are associated with nonzero @{term:def:isotropic-subspace/totally-isotropic} rational subspaces. Since the real @{term:def:signature} is $(2,n)$, these have dimension at most two:

| Rational @{term:def:isotropic-subspace} | @{term:def:hsd-boundary-component/initial-boundary-component} before @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient | Stratum in the compactification |
| --- | --- | --- |
| Line $I$ | A point | A $0$-cusp |
| Plane $J$ | An upper half-plane | A modular curve, a $1$-cusp |

Strata are indexed by $\Gamma$-orbits of these subspaces. The incidence $I\subset J$ gives a point in the closure of the corresponding curve. Their @{term:def:group-orbit/stabilizers} give the rational boundary @{term:def:hsd-parabolic-subgroup/parabolics}; in the usual type IV range $n\geq3$ these are [maximal]{.other-sense} @{term:def:hsd-parabolic-subgroup/parabolics}. This is the boundary correspondence used in @thm:baily-borel-isotropic-boundary.

::: {.definition #def:hsd-boundary-component title="Boundary components of a Hermitian symmetric domain" defines="boundary component; rational boundary component; rational boundary components; initial-boundary-component|Boundary component; initial-rational-boundary-components|Rational boundary components; boundary components; initial-boundary-components|Boundary components"}
In the Harish-Chandra realization $D\subset\mathbb C^N$, a @{term:def:hsd-boundary-component} $F$ is an @{term:def:equivalence-relation/equivalence-class} in $\overline D$ under chains of holomorphic discs. Its normalizer $N_G(F)$ is a @{term:def:hsd-parabolic-subgroup} of the connected @{term:def:endomorphism-monoid/automorphism-group} $G$, and $F$ is rational relative to a specified $\mathbb Q$-form of $G$ when this normalizer is defined over $\mathbb Q$ [@Viv14, §4.1, Theorem 4.5; @BB66, Thm. 3.7].
:::

:::{.remark #rmk:hsd-boundary-components title="Boundary components and rationality"}
The @{term:def:arithmetic-group} permutes @{term:def:hsd-boundary-component/rational-boundary-components}. The Baily–Borel topology on the union of $D$ with these components gives the compactification after taking the $\Gamma$-quotient. The compact [dual]{.other-sense} from the Borel embedding is a different compactification of $D$; its full [projective]{.other-sense} boundary is not the Baily–Borel boundary of $\Gamma\backslash D$.
:::

The other classical @{term:def:ring-with-involution/hermitian} @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients include Siegel modular varieties of type $III_n$ from $\operatorname{Sp}(2n,\mathbb R)$, @{term:def:hsd-symmetric-space/hermitian} modular varieties of type $I_{n,n}$ from $\operatorname{SU}(n,n)$, and type $II_{2n}$ quotients from $\operatorname{SO}^*(4n)$. The compact [duals]{.other-sense} are respectively $\operatorname{LGr}(\mathbb C^{2n})$, $\operatorname{Gr}_n(\mathbb C^{2n})$, and one component of $\operatorname{OGr}_{2n}(\mathbb C^{4n})$ [@Viv14, §§3.1–3.3]. An @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient requires a specified rational form and @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} of its real @{term:def:group/group}. In particular, the type $II_{2n}$ @{term:def:group/group} is the quaternionic skew-Hermitian @{term:def:lattice-isometries} of @rmk:hsd-quaternionic-orthogonal, not the quaternionic @{term:def:ring-with-involution/hermitian} @{term:def:group/group} $\operatorname{Sp}(p,q)$.

The Riemannian @{term:def:hsd-symmetric-space} $\operatorname{SL}(n,\mathbb C)/\operatorname{SU}(n)$ of determinant-one positive @{term:def:hsd-symmetric-space/hermitian} forms is not @{term:def:hsd-symmetric-space/hermitian-symmetric} for $n\geq2$: the center of $\operatorname{SU}(n)$ is finite, whereas the [maximal]{.other-sense} compact subgroup of a noncompact @{term:def:hsd-symmetric-space/hermitian-symmetric} space has a one-dimensional center [@Hel01, Chapter VIII, §4; @Viv14, Theorem 2.12]. Its @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients therefore do not acquire the holomorphic boundary-component description just given for bounded @{term:def:hsd-symmetric-space/symmetric} [domains]{.other-sense}.

:::{.example #ex:hsd-k3-boundary title="Polarized K3 surfaces"}
Write $\Lambda_{\mathrm{K3}}=U^3\oplus E_8(-1)^2$, choose a @{term:def:saturation/primitive-vector} $h$ with $h^2=2d>0$, and put

\begin{align*}
L_{2d}&=h^\perp\subset\Lambda_{\mathrm{K3}},&
A_{L_{2d}}&=L_{2d}^\vee/L_{2d},\\
\widetilde{\operatorname O}^+(L_{2d})
&=\ker\qty{\operatorname O(L_{2d})^+\longrightarrow\operatorname O(A_{L_{2d}})}.
\end{align*}

The @{term:def:lattice/lattice} $L_{2d}$ has @{term:def:signature} $(2,19)$. The polarized K3 @{term:def:hsd-period-domain/period} quotient uses this @{term:def:discriminant-rep/discriminant-kernel}. For @{term:def:ample-line-bundle} @{term:def:polarized-integral-vhs/polarizations} the @{term:def:hsd-period-domain/period-domain} excludes the hyperplanes $\delta^\perp$ with $\delta\in L_{2d}$ and $\delta^2=-2$; the full quotient also permits the quasi-polarized @{term:def:period-map/periods} (see [@GHS13, Thm. 2.9]).

For a Kulikov–Persson–Pinkham degeneration, after finite @{term:def:base-scheme/base-change} to unipotent monodromy, let $N$ be the logarithm of monodromy. Type II has $N\ne0$ and $N^2=0$ and determines an @{term:def:isotropic-subspace/isotropic} plane, hence a $1$-cusp. Its [elliptic]{.other-sense} double curve supplies the limiting point of that modular curve. Type III has $N^2\ne0$ and $N^3=0$ and determines an @{term:def:isotropic-subspace/isotropic} line, hence a $0$-cusp. Type II central @{term:def:base-scheme/fibers} have a chain of components with [elliptic]{.other-sense} double curves; Type III @{term:def:base-scheme/fibers} have rational components with @{term:def:dual-complex} a @{term:def:path-connectedness/sphere} (see [@AE23, Prop. 3.3 and Thm. 3.13]). The Baily–Borel boundary records limiting @{term:def:period-map/periods}; it does not classify central @{term:def:base-scheme/fibers} up to @{term:def:isomorphism-of-objects/isomorphism}.
:::

:::{.remark #rmk:hsd-toroidal title="Toroidal compactification at a type IV cusp"}
For each $\Gamma$-orbit of rational @{term:def:isotropic-subspace/isotropic} lines $I\subset L_{\mathbb Q}$, put $P_I=\operatorname{Stab}(I)$ and let $U(I)$ be its unipotent [radical]{.other-sense}. The quadratic pairing identifies its rational vector @{term:def:group/group} with $(I^\perp/I)\otimes I$. The quotient $I^\perp/I$ has @{term:def:signature} $(1,n-1)$, and a choice of component of its @{term:not:reflection-groups-sign-convention/positive-cone} determines a cusp @{term:def:closed-cone/cone} $C_I$. A @{term:def:toroidal-compactification} uses a $\Gamma$-admissible rational polyhedral fan $\Sigma_I$ in the rational closure of $C_I$, with finitely many @{term:def:closed-cone/cone} @{term:def:group-orbit/orbits} under the cusp @{term:def:group-orbit/stabilizer} and compatible choices for equivalent cusps [@Eng23, §2.4, Definition 2.13; @AE23, Defs. 5.8 and 5.9].

Write $U(I)_{\mathbb Z}=\Gamma\cap U(I)(\mathbb Q)$. The tube realization gives an open immersion $D/U(I)_{\mathbb Z}\hookrightarrow U(I)_{\mathbb C}/U(I)_{\mathbb Z}$, and $\Sigma_I$ supplies a @{term:def:split-torus/torus} embedding at this cusp. The cusp charts glue to a compactification $\overline{F_L(\Gamma)}^{\Sigma}$ with a @{term:def:cells/morphism} to the Baily–Borel compactification [@Eng23, §2.4, Theorem 2.12 and Definition 2.13; @AE23, Prop. 4.13 and Constr. 5.10]. An @{term:def:isotropic-subspace/isotropic} boundary ray in $I^\perp/I$ is associated with an @{term:def:isotropic-subspace/isotropic} plane containing $I$ and hence with a $1$-cusp; its chart must agree with that curve's boundary chart [@Eng23, §2.4, Remark 2.14].

Each @{term:def:closed-cone/cone} $\sigma\in\Sigma_I$ gives a @{term:def:split-torus/torus} @{term:def:group-orbit/orbit} in the partial compactification. @{term:def:group-orbit/initial-orbits} for @{term:def:closed-cone/cones} meeting the interior of $C_I$ lie over the $0$-cusp of $I$; rational @{term:def:isotropic-subspace/isotropic} boundary rays lie over the incident $1$-cusps. The partial charts at $1$-cusps are [canonical]{.other-sense} and need no independent fan. Their gluing is a proper algebraic space over $\mathbb C$ [@Eng23, §2.4; @AMRT10, Chapter III, Theorem 5.2].
:::

:::{.example #ex:hsd-modular-curve title="The modular curve and its cusps"}
For a finite-index subgroup $\Gamma\subset\operatorname{SL}_2(\mathbb Z)$, set $Y(\Gamma)=\Gamma\backslash\mathfrak H_1$. Its rational cusps are the $\Gamma$-orbits of $\mathbb P^1(\mathbb Q)$; adjoining them gives the compact modular curve $X(\Gamma)$ [@DS05, §§1.5, 2.4]. The line @{term:def:group-orbit/stabilizers} are the @{term:def:hsd-parabolic-subgroup/rational-parabolic} subgroups from @def:hsd-parabolic-subgroup.

For $N\geq1$, let $\Gamma(N)$ be the @{term:def:kernel-cokernel} of reduction $\operatorname{SL}_2(\mathbb Z)\to\operatorname{SL}_2(\mathbb Z/N\mathbb Z)$; let $\Gamma_0(N)$ and $\Gamma_1(N)$ be the @{term:def:codomain-of-a-map/inverse-images} of the upper-triangular and upper-unitriangular subgroups, respectively. Their quotients $Y(N)$, $Y_0(N)$, and $Y_1(N)$ parametrize, over $\mathbb C$, [elliptic]{.other-sense} curves with a symplectic @{term:def:based-module} $(P,Q)$ of $E[N]$ satisfying $e_N(P,Q)=e^{2\pi i/N}$, a @{term:def:group/cyclic} subgroup of order $N$, and a point of [exact]{.other-sense} order $N$, respectively [@DS05, §1.5, Theorem 1.5.1].

For the full modular @{term:def:group/group}, the graded ring of holomorphic modular forms is $\bigoplus_k M_k(\operatorname{SL}_2(\mathbb Z))=\mathbb C[E_4,E_6]$, with weights $4$ and $6$ [@DS05, Theorem 3.5.2]. The cusp form $\Delta=(E_4^3-E_6^2)/1728$ has weight $12$. The two weight-$12$ sections give $[E_4^3:\Delta]$ on $X(1)$, and $j=E_4^3/\Delta$ is its affine coordinate. Thus $X(1)$ is the coarse @{term:def:projective-morphism-of-schemes/projective} line obtained from this graded ring; the modular curve carries orbifold @{term:def:group-orbit/stabilizers} at [elliptic]{.other-sense} points [@DS05, §§1.1, 2.4, 3.5].

The line-bundle form of this map uses the Hodge line $\lambda_E=H^0(E,\Omega_E^1)$ on the moduli stack of [elliptic]{.other-sense} curves, extended across the cusp by invariant differentials on the generalized [elliptic]{.other-sense} curve. A weight-$k$ modular form is a section of $\lambda^{\otimes k}$: under $\tau\mapsto(a\tau+b)/(c\tau+d)$, the standard differential transforms by $dz\mapsto dz/(c\tau+d)$ while the form transforms by $(c\tau+d)^k$ [@DS05, §§1.1, 1.5]. The bundle $\lambda^{\otimes12}$ descends to the coarse curve $X(1)$, and its @{term:def:complete-linear-system} comes from the weight-$12$ forms. The only monomials of weight $12$ in the polynomial ring of [@DS05, Theorem 3.5.2] are $E_4^3$ and $E_6^2$. Replacing the second by $\Delta$ gives the @{term:def:based-module} $E_4^3,\Delta$. Its map $[E_4^3:\Delta]$ identifies $X(1)$ with $\mathbb P^1$.

More generally, suppose a power of the automorphic line descends to a line bundle $\mathcal L$ on the compactified quotient. A basepoint-free space of sections with @{term:def:based-module} $f_0,\ldots,f_N$ defines

\begin{align*}
\phi_{\mathcal L}:x&\longmapsto[f_0(x):\cdots:f_N(x)].
\end{align*}

A change of local trivialization multiplies all coordinates by the same nonzero scalar, so the @{term:def:projective-morphism-of-schemes/projective} point is well-defined; basepoint-freeness ensures that the coordinates do not vanish simultaneously. A @{term:def:ample-line-bundle/very-ample} @{term:def:complete-linear-system} gives a [closed]{.other-sense} embedding. Baily–Borel theory supplies such embeddings from sufficiently high powers of its @{term:def:ample-line-bundle} automorphic line [@BB66, Thm. 10.11].
:::

:::{.remark #rmk:hsd-siegel-boundary title="The Siegel boundary"}
For a unimodular symplectic @{term:def:lattice/lattice} $\Lambda$ of @{term:def:rank-of-free-module/rank} $2g$, the Satake–Baily–Borel compactification of $\mathcal A_g=\operatorname{Sp}(\Lambda)\backslash\mathfrak H_g$ has the set-theoretic stratification

\begin{align*}
\mathcal A_g^*&=\bigsqcup_{r=0}^{g}\mathcal A_{g-r},&
\partial\mathcal A_g^*&=\bigsqcup_{k=0}^{g-1}\mathcal A_k,
\end{align*}

where $\mathcal A_0$ is one point [@Mum64, §2]. @{term:def:hsd-boundary-component/initial-rational-boundary-components} correspond to @{term:def:isotropic-subspace/totally-isotropic} rational subspaces $I\subset\Lambda_{\mathbb Q}$; for the full symplectic @{term:def:group/group} their @{term:def:group-orbit/orbits} are indexed by $r=\dim I$, and the component for $r$ has Siegel [degree]{.other-sense} $g-r$. In particular, $X(1)=\mathcal A_1^*$.

For $g\geq2$, every finite-index subgroup of $\operatorname{Sp}(\Lambda)$ contains the @{term:def:kernel-cokernel} of reduction modulo some positive integer $N$. Thus every such subgroup is a congruence subgroup [@BMS67, Theorem 14.1].

The [domain]{.other-sense} also has a @{term:def:lagrangian/initial-lagrangian} model. In a symplectic @{term:def:based-module} with form matrix $J_g$, the point $Z\in\mathfrak H_g$ corresponds to the plane spanned by the columns of $\binom{Z}{I_g}$. It is @{term:def:isotropic-subspace/isotropic}, and $-i\omega(w,\bar w)>0$ for every nonzero $w$ in that plane [@Viv14, §3.3]. A @{term:def:isotropic-subspace/maximal} @{term:def:isotropic-subspace/isotropic} rational $I$ has $r=g$, so its @{term:def:hsd-boundary-component/rational-boundary-component} is a point.
:::

:::{.remark #rmk:hsd-siegel-toroidal title="Toroidal compactifications of Siegel modular varieties"}
For an @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} $\Gamma\subset\operatorname{Sp}(\Lambda)$ and each rational @{term:def:isotropic-subspace} $I\subset\Lambda_{\mathbb Q}$, the center $U(I)$ of the unipotent [radical]{.other-sense} of $\operatorname{Stab}(I)$ is the vector @{term:def:group/group} $\operatorname{Sym}^2 I$. Its @{term:def:closed-cone/cone} consists of @{term:def:definiteness/positive-semidefinite} tensors whose @{term:def:kernel-cokernel} is rational. A $\Gamma$-admissible system of rational polyhedral fans $\Sigma_I$ subdivides these @{term:def:closed-cone/cones} and is compatible under the @{term:def:arithmetic-group} and inclusions of @{term:def:hsd-boundary-component/boundary-components} (see [@FC91, Chapter IV; @AMRT10, Chapter III, §§5–7]).

The fan gives a @{term:def:split-torus/torus} embedding for $U(I)_{\mathbb C}/U(I)_{\mathbb Z}$, where $U(I)_{\mathbb Z}=\Gamma\cap U(I)(\mathbb Q)$, and a partial compactification of the cusp chart $\mathfrak H_g/U(I)_{\mathbb Z}$. The @{term:def:group-orbit/stabilizer} $\Gamma_I=\Gamma\cap\operatorname{Stab}(I)$ acts on this chart through $\Gamma_I/U(I)_{\mathbb Z}$. Gluing the resulting quotients gives a compact Moishezon space with a @{term:def:cells/morphism} to $\mathcal A_g^*$. A suitable [projective]{.other-sense} fan yields a [projective]{.other-sense} compactification [@FC91, Chapter IV; @AMRT10, Chapter IV, §2].
:::

:::{.example #ex:hsd-hilbert-modular title="Hilbert modular varieties"}
Let $F$ be a totally real field of @{term:def:degree-of-finite-morphism/degree} $d>1$. Its real embeddings give an action of $\operatorname{SL}_2(F)$ on $\mathfrak H_1^d$. For a finite-index subgroup $\Gamma\subset\operatorname{SL}_2(\mathcal O_F)$, the quotient $Y_F(\Gamma)=\Gamma\backslash\mathfrak H_1^d$ is a Hilbert modular variety. Its Baily–Borel compactification adds finitely many point cusps indexed by $\Gamma\backslash\mathbb P^1(F)$ [@BB66, §10; @AMRT10, Chapter I, §5].

Every such $\Gamma$ contains the @{term:def:kernel-cokernel} of reduction $\operatorname{SL}_2(\mathcal O_F)\to\operatorname{SL}_2(\mathcal O_F/\mathfrak a)$ for some nonzero ideal $\mathfrak a\subset\mathcal O_F$. Hence it is a congruence subgroup [@Ser70, §1.2 and Theorem 2].

At each cusp, the additive unipotent @{term:def:group/group} has real vector space $F\otimes_{\mathbb Q}\mathbb R\cong\mathbb R^d$. A $\Gamma$-admissible fan in the @{term:def:closed-cone/cone} of totally positive elements determines a toroidal cusp chart. The charts glue to a @{term:def:toroidal-compactification} with a map to the Baily–Borel compactification; its boundary is a divisor over the finite cusp set [@AMRT10, Chapters I and III].
:::
