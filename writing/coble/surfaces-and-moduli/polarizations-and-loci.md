# Numerical polarizations and Noether–Lefschetz loci

## Numerical polarizations

::: {.definition #def:noether-lefschetz-k3 title="Noether–Lefschetz loci for polarized K3 surfaces" defines="Noether–Lefschetz locus"}

Fix a polarized @{term:def:k3-surface/k3-surface} moduli space with @{term:def:numerical-polarization/polarization} class $h$. A @{term:def:noether-lefschetz-k3} imposes that an additional integral class independent of $h$ become algebraic. Its members have $\rho(X)\geq2$. The inequality $\rho(X)\geq1$ already follows from the presence of $h$.
:::

::: {.definition #def:lattice-polarization-k3 title="Lattice polarization of a K3 surface" defines="lattice polarization of a K3 surface; lattice polarization; m--polarized-k3-surface|$M$-polarized K3 surface; ample; polarization|polarization; polarization-vectors|polarization vectors"}

Let $M$ be a @{term:def:lattice/lattice} of @{term:def:signature} $(1,t)$ and $X$ a @{term:def:k3-surface/k3-surface}.
A @{term:def:lattice-polarization-k3/lattice-polarization} of $X$ by $M$ is a @{term:def:primitive-embedding} $j\colon M\hookrightarrow\operatorname{Pic}(X)$ (@def:primitive-embedding); the pair $(X,j)$ is an @{term:def:lattice-polarization-k3/m--polarized-k3-surface}.
Fix a component of the @{term:not:reflection-groups-sign-convention/positive-cone} in $M_{\bR}$ and a set $\Delta(M)^{+}$ of positive roots, the vectors of @{term:not:lattice-basic-invariants} $-2$. Write $C(M)^{+}$ for the open real @{term:def:weyl-chamber} of that component defined by positive pairings with $\Delta(M)^{+}$; its integral points $C(M)^{+}\cap M$ are Dolgachev’s original set of @{term:def:lattice-polarization-k3/polarization-vectors}.
The @{term:def:numerical-polarization/polarization} is @{term:def:lattice-polarization-k3/ample} when $j(C(M)^{+}\cap M)$ contains an @{term:def:ample-line-bundle/ample-class} (see [@Dol96, §1, Definition]).
:::

::: {.definition #def:small-cone-k3 title="Small cones" defines="small cone; plural|small cones"}

Fix a @{term:def:primitive-embedding} of $M$ into the K3 @{term:def:lattice/lattice} $\Lambda_{\mathrm{K3}}$. The @term:def:small-cone-k3/plural are the connected components of the @{term:not:reflection-groups-sign-convention/positive-cone} in $M_{\bR}$ after removing the restrictions of the hyperplanes $\beta^\perp$ for roots $\beta\in\Lambda_{\mathrm{K3}}\setminus M^\perp$ for which $\langle M,\beta\rangle$ is @{term:def:polarization/nondegenerate} of @{term:def:signature} $(1,s)$ for some $s\geq0$ [@AE25, Definition 4.9].
:::

::: {.definition #def:very-irrational-vector title="Very irrational vector" defines="very irrational vector"}
A @term:def:very-irrational-vector is a vector $h\in M_{\bR}$ that lies in no proper rational hyperplane of $M_{\bR}$ [@AE25, Definition 4.1].
:::

::: {.definition #def:fixed-vector-k3-polarization title="Fixed-vector K3 polarization" defines="fixed-vector K3 polarization; ample fixed-vector K3 polarization; quasipolarized fixed-vector K3 polarization"}
Fix a @term:def:small-cone-k3 $\sigma\subset C(M)^{+}$ and a @term:def:very-irrational-vector $h\in\sigma$. For the chosen @{term:def:primitive-embedding} type, a @term:def:fixed-vector-k3-polarization (an $(M,h)$-polarization) is the @{term:def:lattice-polarization-k3/lattice-polarization} $j$ of @def:lattice-polarization-k3 with this fixed choice of $h$. It is an @term:def:fixed-vector-k3-polarization/ample-fixed-vector-k3-polarization if $j_{\bR}(h)$ is @{term:def:ample-line-bundle} and a @term:def:fixed-vector-k3-polarization/quasipolarized-fixed-vector-k3-polarization if $j_{\bR}(h)$ is big and @{term:def:nef-cone/nef}, with the conditions on real classes as in [@AE25, Definitions 4.1–4.2].
:::

For a @term:def:fixed-vector-k3-polarization, the @{term:def:lattice-polarization-k3/ample} condition depends only on $\sigma$ [@AE25, Proposition 4.17; @BBV25, Proposition 3.8]. The @{term:def:lattice-polarization-k3/ample} predicate of @def:lattice-polarization-k3 instead allows the choice of an @{term:def:ample-line-bundle/ample-class} to vary over the entire chamber $C(M)^{+}$. The @{term:def:hsd-period-domain/period} presentations of the two functors are given in @thm:k3-ample-period-chamber-gluing.

::: {.definition #def:polarization-vector title="Polarization vector" defines="polarization vector"}

Let $X$ be a @{term:def:k3-surface/k3-surface} with a @{term:def:numerical-polarization/polarization} $L$, an @{term:def:ample-line-bundle/ample-line-bundle} that is @{term:def:saturation/primitive} in $\operatorname{Pic}(X)$ and has @{term:def:numerical-polarization/degree} $2d=(L)^2$ [@Huy16, Ch. 2, Def. 4.1].
The @{term:def:polarization-vector} is the class $h=c_1(L)\in\operatorname{Pic}(X)$, a vector of @{term:not:lattice-basic-invariants} $2d$ in the @{term:def:lattice/lattice} $\operatorname{Pic}(X)$.
For a @{term:def:rank-of-free-module/rank} one @{term:def:lattice-polarization-k3/lattice-polarization} $j\colon\bZ\,h_0\hookrightarrow\operatorname{Pic}(X)$ (@def:lattice-polarization-k3) it is $j(h_0)$ [@Dol96, §1].
:::

An @{term:def:ample-line-bundle} @{term:def:numerical-polarization} differs from a *numerical
quasi-polarization*, for which the representative is big and @{term:def:nef-cone/nef}.
The latter permits curves @{term:def:orthogonal-complement/orthogonal} to the class. For @{term:def:k3-surface/k3-surfaces} the
semiample contraction gives a polarized @{term:def:ade-surfaces}; its behavior in
families is part of the distinction between smooth quasipolarized and
ADE polarized moduli [@AE25, §2 and Theorem 5.5]. A contraction of a
general rational surface need not have ADE singularities. In the Coble
problem the anti-bicanonical curve instead leads to the
$\frac14(1,1)$ singularity of @prop:coble-quarter-singularity.
On a smooth complex @{term:def:enriques-surface}, the two line bundles with a given numerical class differ by
$K_Z$. @{term:def:numerical-polarization/initial-numerical-polarization} forgets this choice. For [comparison]{.other-sense},
on an abelian variety $A$ an @{term:def:ample-line-bundle/ample-line-bundle} $L$ induces
$$
\lambda_L\colon A\longrightarrow A^\vee,\qquad
x\longmapsto t_x^*L\otimes L^{-1},
$$
which depends on its class in $\operatorname{NS}(A)$ rather than on
the representative line bundle.

For a @{term:def:saturation/primitive} positive class $h\in\operatorname{Num}(Z)\cong E_{10}$,
the @{term:def:arithmetic-group} of the numerically polarized @{term:def:hsd-period-domain/period} space is the
@{term:def:codomain-of-a-map/image} on $\ten$ of the isometries of $\lkt$ that commute with the
@{term:def:enriques-surface/enriques-involution} and fix the @{term:def:pullback-of-divisor/pullback} of $h$. Write this @{term:def:codomain-of-a-map/image} as $\Gamma_h^+$
after restriction to the chosen component of the @{term:def:hsd-period-domain/period-domain}. By
discriminant gluing it contains the @{term:conv:stable-subgroup/stable} @{term:def:lattice-isometries}
$\widetilde\Orth^+(\ten)$ and lies in $\Orth^+(\ten)$, so there are
finite maps
$$
\bD(\ten)/\widetilde\Orth^+(\ten)
\longrightarrow \bD(\ten)/\Gamma_h^+
\longrightarrow \bD(\ten)/\Orth^+(\ten).
$$
For @{term:def:numerical-polarization/degree} two, this middle @{term:def:group/group} is $\gent^{+}$, described explicitly in
@prop:gamma-en-two-gluing. The possible middle @{term:def:group/groups} are controlled
by subgroups of the finite @{term:def:lattice-isometries} of the discriminant form;
their inclusions form a finite partially ordered set. Gritsenko and
Hulek prove that, as $h$ varies, there are only finitely many
@{term:def:isomorphism-of-objects/isomorphism} classes of the numerically polarized Enriques moduli spaces
[@GH15, §3 and Cor. 3.5]. The open moduli loci also depend on which
@{term:def:nodal-enriques-surface/nodal} divisors are removed for $h$.

Let $F^{\mathrm{pol}}_{\En,2}$ and $F^{\mathrm{num}}_{\En,2}$ denote
the moduli spaces of smooth @{term:def:enriques-surface/enriques-surfaces} with an @{term:def:ample-line-bundle/ample-line-bundle}
of square $2$ and with its numerical class, respectively. Forgetting
the representative gives the étale double cover
$$
F^{\mathrm{pol}}_{\En,2}\longrightarrow F^{\mathrm{num}}_{\En,2},
\qquad (Z,L)\longmapsto(Z,[L]),
$$
whose two lifts are $L$ and $L\otimes\omega_Z$
[@GH15, Proposition 4.1; @Knu20, introduction]. The polarized space
is @{term:def:irreducible-closed-subset/irreducible}: the numerical degree-two component is @{term:def:irreducible-closed-subset/irreducible},
and a class of square $2$ cannot be twice an integral class, so
[@Knu20, Theorem 1.1] applies.

The @{term:def:group/group} $\Aut(Z,[L]_{\operatorname{Pic}})$ of surface automorphisms $g$ with $g^*L\simeq L$ is finite. For sufficiently large $m$, $L^m$ embeds $Z$ in @{term:def:projective-morphism-of-schemes}, so this @{term:def:group/group} is an algebraic @{term:def:group-object/group} of finite type. Its tangent space is $H^0(Z,T_Z)=0$: a @{term:def:calculus-tangent/vector-field} would lift to the étale K3 cover, where contraction with a nonzero holomorphic two-form identifies it with a holomorphic one-form, and $h^{1,0}=0$. Thus the @{term:def:group/group} is zero-dimensional and finite in @{term:def:characteristic-of-field/characteristic} zero. An automorphism preserving the numerical class $[L]$ permutes $L$ and $L\otimes\omega_Z$, so $\Aut(Z,[L])$ is finite as well. If the moduli object instead retains a line bundle and the arrows include a chosen line-bundle @{term:def:isomorphism-of-objects/isomorphism}, its @{term:def:group-orbit/stabilizer} also contains the scalar $\mathbb G_m$: every nonzero scalar acts on $L$ over the identity of $Z$. The finite @{term:def:group/group} just proved is the @{term:def:group/group} after removing those scalar automorphisms. This distinguishes both polarized moduli problems from the unpolarized one, whose surfaces can have infinite @{term:def:endomorphism-monoid/automorphism-groups} (see [@Ste91, §2]). The unpolarized @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotient parametrizes @{term:def:isomorphism-of-objects/isomorphism} classes set-theoretically [@AEH24, Thm. 2.9].

For a normal compactification $\overline F^{\mathrm{num}}_{\En,2}$,
the polarized compactification is its normalization in the finite
extension
$$
\CC(F^{\mathrm{num}}_{\En,2})
\subset\CC(F^{\mathrm{pol}}_{\En,2}).
$$
On an affine chart $\operatorname{Spec}A$ this means replacing $A$
by its integral closure in the larger field. These integral closures
glue and give a finite map extending the double cover. Normalizing
$A$ in its own fraction field would instead leave the normal @{term:def:base-scheme/base}
unchanged.

## Degree-four K3 models {#sec-degree-four-k3-models}

For an @{term:def:ample-line-bundle/ample-line-bundle} $H$ with $H^2=4$ on a smooth @{term:def:k3-surface/k3-surface},
the @{term:def:complete-linear-system} has the following forms
[@Sha81, introduction, pp. 271–272]:

| Case | @{term:def:linear-system-divisors/initial-linear-system} and @{term:def:codomain-of-a-map/image} |
| --- | --- |
| @{term:def:ample-line-bundle/initial-very-ample} | $X\hookrightarrow\PP^3$ is a quartic surface. |
| Hyperelliptic | $|H|$ is @{term:def:base-point-free-linear-system/base-point-free} and maps two-to-one onto a smooth quadric or a quadric @{term:def:closed-cone/cone}. |
| Unigonal | $H\sim3E+\Gamma$, with $|E|$ an [elliptic]{.other-sense} pencil and $\Gamma$ a section; after removing the fixed component $\Gamma$, the @{term:def:codomain-of-a-map/image} is a twisted cubic. |

In the last row $E^2=0$, $E\cdot\Gamma=1$, and $\Gamma^2=-2$, so
$(3E+\Gamma)^2=4$. For a double cover
$\pi\colon X\to\PP^1\times\PP^1$ branched in bidegree $(4,4)$,
$H=\pi^*\OO(1,1)$ has square $4$. The smooth quartic locus is
open in the degree-four moduli space of dimension $19$, whereas
the hyperelliptic locus has dimension $18$: its general member is
polarized by $U(2)$, of @{term:def:rank-of-free-module/rank} two, and
@cor:m-polarized-k3-dimension gives $20-2=18$.

## The Noether–Lefschetz locus for Enriques surfaces

::: {.proposition #prop:enriques-cover-two-involutions title="The two involutions on the K3 cover of a degree-$2$ polarized Enriques surface"}

Let $Z$ be an @{term:def:enriques-surface} with a @{term:def:numerical-polarization} $[\mcl_Z]$ of @{term:def:numerical-polarization/degree} $2$ (@def:numerical-polarization), and let $\pi\colon X\to Z$ be its [canonical]{.other-sense} double cover.
Then the @{term:def:k3-surface/k3-surface} $X$ has two commuting @{term:def:endomorphism-monoid/involutions}: the fixed-point-free @{term:def:enriques-surface/enriques-involution} $\ien$, which is the deck transformation of $\pi$, and the del Pezzo @{term:def:endomorphism-monoid/involution} $\idp$.
The surface $X$ and both @{term:def:endomorphism-monoid/involutions} are determined by the pair $(Z,[\mcl_Z])$ [@AEGS25, §2.1, Rem. 2.2].
:::

::: {.proof proves="prop:enriques-cover-two-involutions"}
The two line bundles representing the numerical class differ by $K_Z$, so they determine the same doubled @{term:def:linear-system-divisors/linear-system}.
Its @{term:def:codomain-of-a-map/image} $W$ and the double cover $Z\to W$ are intrinsic.
The nonzero @{term:def:torsion-module/torsion} class of $\operatorname{Cl}(W)$ determines a second double cover $Y\to W$.
By [@AEGS25, Remark 2.2], in both the general and special models the covering diagram is recovered from these two maps.
On the common unramified locus their two deck transformations act independently on the two factors of the @{term:def:base-scheme/fibre-product}.
They therefore commute, and their actions extend to the K3 cover by that diagram.
The quotient maps to $Z$ and $Y$ distinguish $\ien$ and $\idp$, respectively, without a choice of representative of the @{term:def:numerical-polarization/polarization}.
:::

::: {.definition #def:nl-locus-enriques title="Noether–Lefschetz locus \\mathrm{NL}_{S_{\\mathrm{En}}}" defines="Noether–Lefschetz locus; nl-s-en|$\mathrm{NL}_{S_{\mathrm{En}}}$; sen|$\sen$; b|$B$; noether-lefschetz-closure|Noether–Lefschetz closure"}

The moduli space $\fentwo$ of degree-$2$ numerically polarized @{term:def:enriques-surface/enriques-surfaces} maps to the K3 moduli space $\fttz$ via the [canonical]{.other-sense} @{term:def:cells/morphism} $j$ of @lem:fen2_normalization. Its map to the scheme-theoretic [image]{.other-sense} is the normalization. The [image]{.other-sense} lies in the @{term:def:nl-locus-enriques} $\mathrm{NL}_{S_{\mathrm{En}}}$ defined by the @{term:def:primitive-embedding/primitive-embedding} of the invariant (algebraic) @{term:def:lattice/lattice} of $\ien$,
$$
\sen = E_{10}(2) = U(2)\oplus E_8(2)
,
$$
the rank-$10$, $2$-elementary, signature-$(1,9)$ @{term:def:lattice/lattice} of type $(10,10,0)$ (see the Enriques-lattice definition (@def:enriques-lattice) and the Special @{term:def:lattice/initial-lattices} section).
The @{term:def:nl-locus-enriques/noether-lefschetz-closure} is the Zariski closure
$$
B \definedas \overline{j(\fentwo)}\iscontainedin \ksbacpt{\fttz}
.
$$
:::

## Two polarization classes on a Coble surface

::: {.notation #not:coble-ten-point-blowup title="The ten-point blowup and its K3 double cover" defines="ten-point blowup; s|$S$; pic-s|$\Pic(S)$; f|$f$; K3 double cover; x|$X$"}

In this section, $S = \Bl_{p_1,\dots,p_{10}}\PP^2$ is the @{term:not:coble-ten-point-blowup}, $\Pic(S) = \generators{H, E_1,\dots,E_{10}}\cong\latI_{1,10}$ is its Picard @{term:def:lattice/lattice} with $H^2 = 1$, $E_i^2 = -1$ and $H\cdot E_i = E_i\cdot E_j = 0$ for $i\neq j$, and $f\colon X\to S$ is the @{term:not:coble-ten-point-blowup/k3-double-cover}.
:::

::: {.proposition #prop:canonical-perp-is-e10 title="The canonical complement is the Enriques lattice"}

In $\Pic(S)\cong\latI_{1,10}$ one has $K_S = -3H + \Sum_{i=1}^{10} E_i$, and a divisor $D = aH - \Sum_i b_i E_i$ lies in $K_S^{\perp}$ if and only if
$$
\Sum_{i=1}^{10} b_i = 3a
.
$$
The sublattice $K_S^{\perp}$ is @{term:def:even-bilinear-form/even} and unimodular of @{term:def:signature} $(1, 9)$, hence
$$
K_S^{\perp} \cong E_{10} = U\oplus E_8
,
$$
the @{term:def:enriques-lattice} of the Enriques-lattice definition (@def:enriques-lattice).
The anti-bicanonical curve $C \in \abs{-2K_S}$ has class
$$
C = 6H - 2\Sum_{i=1}^{10} E_i = -2K_S
.
$$
:::

::: {.proof proves="prop:canonical-perp-is-e10"}

The expression for $K_S$ is the blowup formula, and $D\cdot K_S = -3a + \Sum_i b_i$, which vanishes if and only if $\Sum_i b_i = 3a$.
Since $K_S^2 = 9 - 10 = -1$, the rank-one sublattice $\generators{K_S}\cong\generators{-1}$ is unimodular, so by the unimodular-splitting proposition (@prop:unimodular-splits) it [splits]{.other-sense} (@def:lattice-split) $\Pic(S)$ and its complement $K_S^{\perp}$ is unimodular of @{term:def:signature} $(1, 9)$.
That complement is @{term:def:even-lattice/even}: for $D = aH - \Sum_i b_iE_i$ with $\Sum_i b_i = 3a$,
$$
D^2 = a^2 - \Sum_i b_i^2 \equiv a^2 - \Sum_i b_i = a^2 - 3a \equiv a(a-1) \equiv 0
\pmod 2
,
$$
using $b^2\equiv b\bmod 2$.
An @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(1,9)$ is isometric to $E_{10}$ by the @{term:def:definiteness/indefinite} unimodular classification (@thm:indefinite-unimodular-classification).
Finally $C = -2K_S = 6H - 2\Sum_i E_i$ by the description of $K_S$.
:::

::: {.definition #def:coble-plane-hyperplane-class title="The class of a chosen plane model" defines="plane hyperplane class; h|$H$; e-0|$e_0$"}

For the chosen blowdown $b:S\to\PP^2$ in @not:coble-ten-point-blowup,
the @term:def:coble-plane-hyperplane-class is
$H=b^*c_1(\OO_{\PP^2}(1))$. Write $e_0=f^*H$ on its K3 cover.
:::

::: {.definition #def:coble-polarization-classes title="Degree-two numerical quasi-polarizations of smooth Coble surfaces" defines="degree-two numerical quasi-polarization; h-co|$h_\Co$; tilde-h-co|$\tilde h_\Co$; hyperplane-classes|hyperplane classes; degree--2-numerical-polarization|degree-$2$ numerical polarization"}

Let $S$ be a smooth one-boundary @{term:def:coble-surface} with
$C\sim-2K_S$. A @term:def:coble-polarization-classes on $S$ is a
class $h_\Co\in\Pic(S)=\Num(S)$ satisfying
$$
h_\Co\ \text{nef},\qquad h_\Co^2=2,\qquad h_\Co\cdot K_S=0.
$$
Write $\tilde h_\Co=f^*h_\Co$ when a @{term:not:coble-ten-point-blowup/k3-double-cover} $f:X\to S$
has been chosen.
:::

In a family the datum is the relative Picard section of @def:coble-family-degree-two. Choosing a line bundle representing that section requires additional data.

The orthogonality condition is the degree-two Coble construction of
[@DK13, §8, p. 522], where on an @{term:def:unnodal-coble-point-set/unnodal} surface
$h_\Co=F_1+F_2$ for @{term:def:nef-cone/nef} @{term:def:isotropic-subspace/isotropic-classes} with $F_1\cdot F_2=1$.
It selects the quasi-polarizations used in the contraction and
Enriques [comparison]{.other-sense}. An [ordinary]{.other-sense} @{term:def:ample-line-bundle} @{term:def:numerical-polarization/polarization} on $S$ is the
different family datum of @def:coble-ample-family. The correspondence
retaining both classes, and its [comparison]{.other-sense} questions, are
@qst:coble-ample-quasipolarized-comparison.

::: {.proposition #prop:coble-polarization-degrees title="The degrees and null curve of the Coble quasi-polarization"}

For the classes above,
$$
H^2=1,\quad e_0^2=2,\quad
h_\Co^2=2,\quad \tilde h_\Co^2=4,\quad h_\Co\cdot C=0.
$$
The class $h_\Co$ is big and @{term:def:nef-cone/nef} and is not @{term:def:ample-line-bundle}. Relative semiampleness and Cartier descent are established in @thm:coble-relative-degree-two-contraction.
:::

::: {.proof proves="prop:coble-polarization-degrees"}

The blowdown has @{term:def:degree-of-finite-morphism/degree} one and the cover has @{term:def:degree-of-finite-morphism/degree} two, so the
projection formula gives the four self-intersections.
The equality $C\sim-2K_S$ gives $h_\Co\cdot C=0$, whereas an @{term:def:ample-line-bundle/ample-class} has positive @{term:def:degree-line-bundle-curve/degree} on the effective curve $C$.
For a line bundle $L$ with class $h_\Co$, Riemann--Roch on the
rational surface gives
$\chi(L^m)=1+\frac12(m^2h_\Co^2-mh_\Co K_S)=1+m^2$.
For an @{term:def:ample-line-bundle/ample-class} $A$ one has $h_\Co A>0$, since $h_\Co$ is
@{term:def:nef-cone/nef} of positive square. Thus $(K_S-mh_\Co)A<0$ for large $m$,
so Serre duality gives $H^2(S,L^m)=0$ and
$h^0(S,L^m)\geq 1+m^2$. Hence $h_\Co$ is big.
:::

::: {.definition #def:coble-kahler-chamber title="The chamber of a Coble K3 cover" defines="chamber of a Coble K3 cover; c|$\mathfrak c$"}

Let $\mathcal C_X\subset\NS(X)\otimes\RR$ be the positive-cone
component containing $\Amp(X)$, and let $\Delta_X$ be the effective
classes of square $-2$ on $X$. The
@term:def:coble-kahler-chamber is the connected component
$\mathfrak c$ of
$\mathcal C_X\setminus\bigcup_{\delta\in\Delta_X}\delta^\perp$
containing $\Amp(X)$.
:::

::: {.example #ex:coble-polarization-small-degree title="$h_\Co$ against $(-2)$-classes of $H$-degree at most $3$"}
Let $h_\Co = 6H-2\Sum_{i\le8}E_i-E_9-E_{10}$, as in @prop:coble-cover-marking.
On @{term:def:unnodal-coble-point-set/unnodal} members $\abs{2h_\Co}$ is @{term:def:base-point-free-linear-system/base-point-free} (see [@CD12, Lemmas 3.7--3.10]).

The class $h_\Co$ meets the exceptional curves as $h_\Co\cdot E_i = 2$ for $i\le8$ and $h_\Co\cdot E_i = 1$ for $i = 9,10$, and it meets the anti-bicanonical curve $C = 6H-2\Sum_iE_i$ as $h_\Co\cdot C = 36-32-4 = 0$.

Let $\delta = aH-\Sum_ib_iE_i\in\Pic(S)$ with $\delta^2 = -2$ and $0\le\delta\cdot H = a\le 3$, so that $\Sum_ib_i^2 = a^2+2$.
For $a = 0,1,2,3$ there are $180$, $960$, $16\,320$ and $175\,680$ such classes, $193\,140$ in all.
By Riemann--Roch, $\chi(\delta) = 1+\tfrac12\delta\cdot(\delta-K_S) = -\tfrac12\delta\cdot K_S$, and $h^0(K_S-\delta) = 0$ because $H$ is @{term:def:nef-cone/nef} and $H\cdot(K_S-\delta) = -3-a<0$.
So $\delta$ is effective when $\delta\cdot K_S = \Sum_ib_i-3a\le-2$.
Among the $193\,140$ classes, those with $h_\Co\cdot\delta = 6a-2\Sum_{i\le8}b_i-b_9-b_{10}<0$ all have $\delta\cdot K_S\ge0$, and there are $61$ of them.

So $h_\Co$ is nonnegative on each $E_i$, on $C$, and on every class $\delta$ with $\delta^2=-2$, $0\le\delta\cdot H\le3$ and $\delta\cdot K_S\le-2$.
:::

::: {.lemma #lem:hyperplane-class-not-coble-polarization title="$H$ and $h_\Co$ are different classes"}
$H\cdot K_S = -3$ and $h_\Co\cdot K_S = 0$. So $H\notin K_S^{\perp}$ and $H\neq h_\Co$.
:::

::: {.proof proves="lem:hyperplane-class-not-coble-polarization"}
By @prop:canonical-perp-is-e10, $K_S = -3H+\Sum_iE_i$, so $H\cdot K_S = -3$.
By @def:coble-polarization-classes, $h_\Co\in K_S^{\perp}$.
:::
