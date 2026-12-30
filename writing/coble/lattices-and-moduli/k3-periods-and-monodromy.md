# K3 periods and monodromy {#sec-k3-periods-monodromy}

## Quasi-polarizations and ADE models

The local deformation space of a smooth @{term:def:k3-surface/k3-surface} is smooth of dimension
$20$; this local assertion does not provide a separated coarse moduli
space of all unpolarized @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surfaces}. For a @{term:def:saturation/primitive}
@{term:def:definiteness/hyperbolic} @{term:def:numerical-polarization/polarization} @{term:def:lattice/lattice} $M\hookrightarrow\lkt$ of @{term:def:rank-of-free-module/rank} $r$,
fix the positive chamber and quasi-polarization data of
[@AE23, Definition 2.6]. The marked quasi-polarized moduli space
$\mathcal M_M$ is a possibly non-Hausdorff complex manifold of dimension
$20-r$. Its @{term:def:period-map/period-map} to $\Omega_{M^\perp}$ has @{term:def:base-scheme/fiber} over $x$ a
torsor under
$$
W_x=\langle s_\delta:\delta\in M^\perp\cap x^\perp,
\ \delta^2=-2\rangle
$$
[@AE23, Theorem 2.8].

Let $\Gamma=\{\gamma\in O(\lkt):\gamma|_M=\mathrm{id}\}$.
The stack of unmarked quasi-polarized @{term:def:k3-surface/k3-surfaces} is
$[\mathcal M_M/\Gamma]$. Contracting the curves @{term:def:orthogonal-complement/orthogonal} to the
quasi-polarization gives its separated ADE moduli stack, whose coarse
space is $\Omega_{M^\perp}/\Gamma$. The ADE stack is not the quotient
stack $[\Omega_{M^\perp}/\Gamma]$: its @{term:def:group-orbit/stabilizer} at $x$ is
$\Gamma_x/W_x$, not $\Gamma_x$
[@AE23, Corollary 2.9, Theorem 2.11 and Remark 2.12].

For $M=\ZZ h$ with $h^2=2d$, the changes of marking are the @{term:def:group-orbit/stabilizer}
of $h$ in $O(\lkt)$, and the @{term:def:saturation/primitive} @{term:def:period-map/period} @{term:def:lattice/lattice} is
$h^\perp\cong U^2\oplus E_8^2\oplus\langle-2d\rangle$.
This gives the degree-$2d$ quasi-polarized and ADE coarse @{term:def:hsd-period-domain/period} space
of dimension $19$.

## Families and their period maps

::: {.definition #def:k3-moduli-functors title="K3 families, markings, periods, and monodromy" defines="$\lkt$; f-kthree-s|$F_{\Kthree}(S)$; b-v-f|$\bV_f$; beta-f|$\beta_f$; marked K3 functor; f-kthree-marked-s|$F_{\Kthree}^{\mathrm{marked}}(S)$; omega-l|$\Omega_L$; per-f-eta|$\per_{f,\eta}$; rho-f-s-0|$\rho_{f,s_0}$; rho-f-s-0-eta-s-0|$\rho_{f,s_0}^{\eta_{s_0}}$; monodromy group of the marked base fiber; mon-f-s-0-eta-s-0|$\operatorname{Mon}(f,s_0,\eta_{s_0})$; mon-lkt|$\operatorname{Mon}(\lkt)$"}

Let
$$
\lkt\definedas U^3\oplus E_8^2
$$
with its integral @{term:def:form-axioms/symmetric} bilinear form; this is the K3 @{term:def:lattice/lattice} of @{term:def:signature} $(3,19)$.

For a connected complex manifold $S$, let $F_{\Kthree}(S)$ be the groupoid of smooth proper @{term:def:calculus-holomorphic-map/holomorphic-maps}
$$
f\colon\mcx\too S
$$
whose @{term:def:base-scheme/fibers} $X_s$ are @{term:def:k3-surface/k3-surfaces}, with @{term:def:cells/morphisms} the cartesian @{term:def:isomorphism-of-objects/isomorphisms} over $S$.
No @{term:def:numerical-polarization/polarization}, marking, or level structure is part of an object of $F_{\Kthree}$.

For $f\in F_{\Kthree}(S)$, set
$$
\bV_f\definedas R^2f_*\underline{\ZZ}_{\mcx}.
$$
Cup product gives a @{term:def:cells/morphism} of integral local systems
$$
\beta_f\colon
\bV_f\tensor_{\underline{\ZZ}_S}\bV_f
\too
\underline{\ZZ}_S,
$$
whose @{term:def:base-scheme/fiber} at $s\in S$ is the K3 @{term:def:lattice/lattice}
$$
\qty{H^2(X_s,\ZZ),\cupprod}.
$$
The weight-two Hodge filtration has
$$
F^2\qty{\bV_f\tensor_\ZZ\OO_S}
=
f_*\Omega^2_{\mcx/S},
$$
a line bundle whose @{term:def:base-scheme/fiber} is $H^{2,0}(X_s)=\CC\omega_s$.

The @{term:def:k3-moduli-functors/marked-k3-functor} $F_{\Kthree}^{\mathrm{marked}}(S)$ has objects $(f,\eta)$ with $f\in F_{\Kthree}(S)$ and
$$
\eta\colon
\qty{\bV_f,\beta_f}
\iso
\qty{\underline{\lkt}_S,\beta_{\lkt}}
$$
an isometry of local systems.
Equivalently, $\eta$ is a compatible family of @{term:def:base-scheme/fiber} markings
$$
\eta_s\colon
\qty{H^2(X_s,\ZZ),\cupprod}
\iso
\lkt.
$$
A global marking trivializes $\bV_f$ and hence its @{term:def:transport-and-monodromy/monodromy-representation}.

For any @{term:def:lattice/lattice} $L$, write
$$
\Omega_L
\definedas
\theset{
[\omega]\in\PP(L_\CC)
\st
(\omega,\omega)=0,\ (\omega,\bar\omega)>0
}.
$$
If $(f,\eta)\in F_{\Kthree}^{\mathrm{marked}}(S)$, its @{term:def:period-map/period-map} is
$$
\per_{f,\eta}\colon
S\too\Omega_{\lkt},
\qquad
s\longmapsto
[\eta_{s,\CC}(\omega_s)],
$$
where $0\neq\omega_s\in H^{2,0}(X_s)$.
The notation $[\omega]$ always denotes the @{term:def:projective-action/projective} class of a nonzero holomorphic @{term:def:calculus-symplectic} after the relevant marking.

Let $f\in F_{\Kthree}(S)$, choose $s_0\in S$, and choose a marking of the single @{term:def:base-scheme/fiber}
$$
\eta_{s_0}\colon
H^2(X_{s_0},\ZZ)\iso\lkt.
$$
The local system $\bV_f$ has @{term:def:transport-and-monodromy/monodromy-representation}
$$
\rho_{f,s_0}\colon
\pi_1(S,s_0)
\too
\Orth\qty{H^2(X_{s_0},\ZZ),\cupprod}.
$$
Transporting through $\eta_{s_0}$ gives
$$
\rho_{f,s_0}^{\eta_{s_0}}
\definedas
\eta_{s_0}\rho_{f,s_0}\eta_{s_0}^{-1}
\colon
\pi_1(S,s_0)
\too
\Orth(\lkt).
$$
Define the @{term:def:k3-moduli-functors/monodromy-group-of-the-marked-base-fiber} of the marked @{term:def:base-scheme/base} @{term:def:base-scheme/fiber} of the family by
$$
\operatorname{Mon}(f,s_0,\eta_{s_0})
\definedas
\im\rho_{f,s_0}^{\eta_{s_0}}
\iscontainedin
\Orth(\lkt).
$$


Define
$$
\operatorname{Mon}(\lkt)
$$
to be the subgroup of $\Orth(\lkt)$ generated by the @{term:def:codomain-of-a-map/images}
$\operatorname{Mon}(f,s_0,\eta_{s_0})$ as $f$, $S$, $s_0$, and the base-fiber marking vary.
:::

::: {.proposition #prop:k3-monodromy-positive title="K3 monodromy preserves the positive orientation classes"}

Let $f\in F_{\Kthree}(S)$ with $S$ connected, let $s_0\in S$, and choose a @{term:def:base-scheme/fiber} marking
$$
\eta_{s_0}\colon H^2(X_{s_0},\ZZ)\iso\lkt.
$$
Then
$$
\operatorname{Mon}(f,s_0,\eta_{s_0})
\iscontainedin
\Orth^+(\lkt).
$$
Consequently
$$
\operatorname{Mon}(\lkt)
\iscontainedin
\Orth^+(\lkt).
$$
:::

::: {.proof proves="prop:k3-monodromy-positive"}

For each $s\in S$, choose $0\neq\omega_s\in H^{2,0}(X_s)$ and a Kähler class
$$
H_s\in H^{1,1}(X_s,\RR).
$$
The real three-plane
$$
W_s
\definedas
\spanof_\RR\qty{\Re\omega_s,\Im\omega_s,H_s}
\iscontainedin
H^2(X_s,\RR)
$$
is @{term:def:definiteness/positive-definite} for the cup-product form.
The @{term:def:lattice/lattice} $\lkt$ has @{term:def:signature} $(3,19)$, so $W_s$ is a @{term:def:maximal-positive-definite-subspace/maximal-positive-definite-subspace-dc8bdee}, and the ordered @{term:def:based-module}
$$
\qty{\Re\omega_s,\Im\omega_s,H_s}
$$
defines a @{term:def:orientation-classes} $o_s$ of $H^2(X_s,\RR)$ (@def:orientation-classes).

This class is independent of the choices: replacing $\omega_s$ by $a\omega_s$ with $a\in\CC^*$ acts orientation-preservingly on the real plane $H^{2,0}(X_s)\oplus H^{0,2}(X_s)$, and the Kähler @{term:def:closed-cone/cone} is connected.
In a local trivialization of $\bV_f$, the Hodge line and a Kähler class vary continuously, so $(o_s)_{s\in S}$ is a global section of the sheaf $\operatorname{Or}^+_{\bV_f}$ of @def:orientation-sheaf.
By @prop:orientation-sheaf-section, $\rho_{f,s_0}$ takes values in $\Orth^+\qty{H^2(X_{s_0},\ZZ)}$.
The marking $\eta_{s_0}$ is an isometry, so conjugation by $\eta_{s_0}$ maps $\Orth^+\qty{H^2(X_{s_0},\ZZ)}$ onto $\Orth^+(\lkt)$ (@def:lattice-spinor-kernels).
Hence
$$
\im\rho_{f,s_0}^{\eta_{s_0}}
\iscontainedin
\Orth^+(\lkt).
$$
Taking the subgroup generated by all such family monodromy @{term:def:codomain-of-a-map/images} gives the second containment.
:::

::: {.definition #def:degree-2d-k3-period-data title="Degree-$2d$ K3 families and the primitive period lattice" defines="degree-$2d$ primitive K3 lattice; lkttd|$\lkttd$; ftd-s|$\ftd(S)$"}

Fix a @{term:def:saturation/primitive} vector
$$
h\in\lkt,
\qquad
h^2=2d,
$$
and set
$$
\lkttd
\definedas
\generators{h}^{\perp\lkt}
\cong
\generators{-2d}\oplus U^2\oplus E_8^2.
$$


For a connected complex manifold $S$, an object of @{term:def:degree-2d-k3-period-data/ftd-s} is a pair
$$
\qty{f\colon\mcx\too S,\mcl}
$$
with $f\in F_{\Kthree}(S)$ and $\mcl$ a @{term:def:ample-line-bundle/relatively-ample} @{term:def:saturation/primitive} line bundle satisfying
$$
c_1(\mcl_s)^2=2d
$$
on every @{term:def:base-scheme/fiber}.
The classes $c_1(\mcl_s)$ form a @{term:def:transport-and-monodromy/flat-section}
$$
c_1(\mcl)\in\Gamma(S,\bV_f),
$$
so the @{term:def:primitive-cohomology/primitive} local system
$$
\bV_{f,\mcl}^{\mathrm{prim}}
\definedas
c_1(\mcl)^\perp
\iscontainedin
\bV_f
$$
is monodromy invariant.

A marking of the polarized family is a marking
$$
\eta\colon\bV_f\iso\underline{\lkt}_S
$$
such that
$$
\eta\qty{c_1(\mcl)}=h.
$$
It restricts to
$$
\eta^{\mathrm{prim}}\colon
\bV_{f,\mcl}^{\mathrm{prim}}
\iso
\underline{\lkttd}_S.
$$
The marked polarized @{term:def:period-map/period-map} is therefore
$$
\per_{f,\mcl,\eta}
\colon
S\too\Omega_{\lkttd},
\qquad
s\longmapsto
[\eta_{s,\CC}(\omega_s)].
$$

For an unmarked polarized family, the @{term:def:transport-and-monodromy/monodromy-representation} of
$\bV_{f,\mcl}^{\mathrm{prim}}$ lands, after a base-fiber marking carrying
$c_1(\mcl_{s_0})$ to $h$, in
$$
\Orth^+(\lkttd),
$$
equivalently in the subgroup preserving a connected component of the type-IV @{term:def:hsd-period-domain/domain}
$\Omega_{\lkttd}$.
See @prop:polarized-k3-monodromy-positive.
:::

::: {.proposition #prop:polarized-k3-monodromy-positive title="Polarized K3 monodromy preserves the primitive period component"}

Let $(f\colon\mcx\to S,\mcl)\in \ftd(S)$ with $S$ connected, choose $s_0\in S$, and choose a @{term:def:base-scheme/fiber} marking
$$
\eta_{s_0}\colon H^2(X_{s_0},\ZZ)\iso\lkt
$$
with
$$
\eta_{s_0}\qty{c_1(\mcl_{s_0})}=h.
$$
Then the @{term:def:transport-and-monodromy/monodromy-representation} of the @{term:def:primitive-cohomology/primitive} local system
$$
\bV_{f,\mcl}^{\mathrm{prim}}
$$
lands, after the induced identification with $\lkttd=h^{\perp\lkt}$, in
$$
\Orth^+(\lkttd).
$$
:::

::: {.proof proves="prop:polarized-k3-monodromy-positive"}

Because $c_1(\mcl)$ is a @{term:def:transport-and-monodromy/flat-section} of $\bV_f$, every element
$$
g\in\operatorname{Mon}(f,s_0,\eta_{s_0})
\iscontainedin\Orth(\lkt)
$$
fixes $h$.
By @prop:k3-monodromy-positive, $g\in\Orth^+(\lkt)$.
Let
$$
P\iscontainedin\lkttd_\RR
$$
be an oriented positive two-plane.
Since $h^2>0$ and $P\perp h$, the direct sum
$$
\RR h\oplus P\iscontainedin\lkt_\RR
$$
is a positive three-plane.
Orient it by the positive vector $h$ followed by an oriented @{term:def:based-module} of $P$.
Because $g(h)=h$, preservation by $g$ of the @{term:def:free-module-orientation/orientation} of $\RR h\oplus P$ is equivalent to preservation by $g\vert_{\lkttd}$ of the @{term:def:orientation-classes/orientation} of $P$.
Hence
$$
g\vert_{\lkttd}\in\Orth^+(\lkttd),
$$
which is equivalently the subgroup preserving a connected component of $\Omega_{\lkttd}$.
:::
