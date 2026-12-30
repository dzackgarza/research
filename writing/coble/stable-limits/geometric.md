# Geometric preliminaries {#sec-geometric-preliminaries}

::: {.proposition #prop:terminal-coble-basic-rational title="Numerical invariants and plane models of terminal Coble surfaces"}

Let $S$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with $n$ @{term:def:coble-boundary-component/boundary-components}.
Then
$$
K_S^2 = -n, \qquad e(S) = 12 + n, \qquad \rho(S) = b_2(S) = 10 + n, \qquad n \le 10
$$
[@DK25, Sec. 9.1 and Cor. 9.1.5].
The surface $S$ admits a birational @{term:def:cells/morphism} $\pi\colon S\to\PP^2$.
The @{term:def:codomain-of-a-map/image} $\pi(C)$ is a plane sextic with only double points, possibly infinitely near, and each @{term:def:irreducible-closed-subset/irreducible} component of $\pi(C)$ is rational [@DK25, Prop. 9.1.3].
The @{term:def:cells/morphism} $\pi$ is the blowup of $N = 9 + n$ double points of $\pi(C)$, some possibly infinitely near [@Dol17, Sec. 5.1].
:::

::: {.proof proves="prop:terminal-coble-basic-rational"}
Squaring $C\sim-2K_S$ and using @lem:coble-boundary-disjoint and @lem:coble-boundary-self-intersection gives $4K_S^2=-4n$.
Since $S$ is rational, Noether's formula gives $e(S)=12-K_S^2$ and the divisor classes span second cohomology, of @{term:def:rank-of-free-module/rank} $e(S)-2$.
The bound on $n$ is [@DK25, Corollary 9.1.5].
By [@DK25, Proposition 9.1.3] there is a plane contraction with the asserted double-point centres.
Pushing forward the anti-bicanonical class gives @{term:def:degree-of-plane-pencil/degree} six.
Each noncontracted component is rational by @lem:coble-boundary-rational and birationality.
Each blowup lowers the @{term:def:canonical-bundle/canonical} square by one, so $9-N=-n$.
:::

::: {.proposition #prop:coble-sextic-model title="Coble surfaces with one boundary component"}

Let $S$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with $n = 1$.
Then $\pi(C)$ is an @{term:def:irreducible-closed-subset/irreducible} rational plane sextic $B$, and $S$ is the blowup of $\PP^2$ at the $10$ double points of $B$ [@Dol17, Sec. 5.1].
The double points of $B$ are @{term:def:nodal-curve/ordinary-nodes} or cusps, possibly infinitely near [@DK25, Ex. 9.1.7].
:::

::: {.proof proves="prop:coble-sextic-model"}
Apply @prop:terminal-coble-basic-rational with $n=1$.
The boundary is @{term:def:irreducible-closed-subset/irreducible}, so its positive-degree @{term:def:codomain-of-a-map/image} is an @{term:def:irreducible-closed-subset/irreducible} rational sextic.
There are $9+1$ successive double centres.
The genus defect is $(6-1)(6-2)/2=10$ and each multiplicity-two centre accounts for one.
The node and cusp description with infinitely near centres is that of [@DK25, Example 9.1.7].
:::

::: {.proposition #prop:coble-enriques-degeneration title="Coble surfaces as degenerations of Enriques quotients"}

Let $S$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) over an @{term:def:algebraically-closed-field} of @{term:def:characteristic-of-field/characteristic} $p\neq2$, with anti-bicanonical divisor $C$.
The double cover $X_0\to S$ branched along $C$ is separable and $X_0$ is a smooth @{term:def:k3-surface/k3-surface}, with covering @{term:def:endomorphism-monoid/involution} $\tau_0$ [@DK25, Proposition 9.1.1 and the $p\neq2$ case of its proof; @KK21, Introduction].
After contracting the fixed curves, the resulting @{term:def:nodal-curve/nodal} pair is a degeneration of a pair $(X, \tau)$ of a @{term:def:k3-surface/k3-surface} $X$ and a fixed-point-free @{term:def:endomorphism-monoid/involution} $\tau$ [@Dol17, §5.1]. The original pair is the equivariant resolution of the special @{term:def:base-scheme/fibre}.
:::

::: {.proof proves="prop:coble-enriques-degeneration"}
Since two is [invertible]{.other-sense}, the cover is separable and smooth along its smooth branch.
The double-cover formulas give $\omega_{X_0}=\OO_{X_0}$ and the direct [image]{.other-sense} $\OO_S\oplus\omega_S$ of its structure sheaf.
Rationality gives $H^1(X_0,\OO_{X_0})=0$, proving the K3 assertion [@DK25, Proposition 9.1.1].

For the degeneration contract the disjoint ramification curves $R_i$ of square $-2$ to obtain a @{term:def:nodal-k3-surface/nodal} surface $Y$.
Locally the @{term:def:endomorphism-monoid/involution} on $xy=z^2$ negates all three coordinates.
It @{term:def:group-orbit/preserves} the smoothing $xy=z^2+t$ and has no fixed point there for $t\neq0$.
We explain why the nodes can be smoothed together.
Write $c:X_0\to Y$ and $R=\sum R_i$.
Then $c_*\Theta_{X_0}(-\log R)=\Theta_Y$, since @{term:def:calculus-derivation/derivations} at a node preserve its [maximal]{.other-sense} ideal and lift to its blowup.
The higher direct [images]{.other-sense} vanish by formal functions [@stacks-020C].
Indeed the restriction to each $R_i$ is an extension of $T_{R_i}$ by $\OO_{R_i}$, and the successive [twists]{.other-sense} on the thickenings are by $\OO_{\PP^1}(2a)$ with $a\geq0$.
All have vanishing first cohomology.
Serre duality now identifies $H^2(Y,\Theta_Y)^*$ with $H^0(X_0,\Omega^1_{X_0}(\log R))$.
There are no [regular]{.other-sense} one-forms on a @{term:def:k3-surface/k3-surface}, and the residue connecting map is @{term:def:injective-map/injective} since the classes of $R_i$ restrict with matrix $-2I$ on the curves.
Thus the obstruction @{term:def:group/group} vanishes.

The local-to-global Ext sequence for these hypersurface singularities consequently maps first-order deformations onto all the local smoothing parameters and has vanishing second Ext @{term:def:group/group} (see [@stacks-08UZ]).
Taking invariants is @{term:def:exact-pair/exact} and all the local parameters are invariant.
The equivariant smoothing is @{term:def:projective-variety/projective}: an invariant @{term:def:ample-line-bundle} bundle, obtained by tensoring one with its translate, extends since $H^2(Y,\OO_Y)^{\tau_0}=0$ by the negative action on the two-form.
Formal existence for the polarized deformation gives an algebraic family over a [complete]{.other-sense} trait.
The general @{term:def:base-scheme/fibre} is smooth with irregularity zero and trivial @{term:def:canonical-bundle} by semicontinuity and invariance of $\chi(\OO)$, since a nonzero [canonical]{.other-sense} section has @{term:def:degree-line-bundle-curve/degree} zero against the relative @{term:def:ample-line-bundle} bundle.
The local equations and properness exclude fixed points on that @{term:def:base-scheme/fibre}.
Resolving the central @{term:def:base-scheme/fibre} equivariantly recovers $(X_0,\tau_0)$, which is the resolved limit in [@Dol17, §5.1].
:::

::: {.proposition #prop:coble-bielliptic-map title="The bielliptic maps of a Coble surface with one boundary component"}

Let $S$ be a @{term:def:terminal-coble-surface/terminal} @{term:def:coble-surface} of K3 type (@def:terminal-coble-k3-type) with $n = 1$, and assume that the $10$ double points $p_1, \dots, p_{10}$ of $B = \pi(C)$ are nodes, none infinitely near.
Let $e_0$ be the class of the preimage of a line and let $e_1, \dots, e_{10}$ be the classes of the exceptional curves of $\pi$.
Then $K_S^{\perp}\iscontainedin\Num(S)$ is isometric to $E_{10}$.
For $i = 1, \dots, 10$, let
$$
f_i = 3e_0 - (e_1 + \cdots + e_{10}) + e_i
,
$$
the class of the @{term:def:strict-transform/proper-transform} of a plane cubic through the nine double points $p_j$, $j \neq i$.
For $i \neq j$, the @{term:def:linear-system-divisors/linear-system} $\abs{2f_i + 2f_j}$ defines a degree-$2$ map
$$
\phi_{ij}\colon S \to D
$$
onto a quartic @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} $D$ with four @{term:def:ordinary-double-point/ordinary-double-points}.
The map $\phi_{ij}$ is not finite: it contracts $C$ to one of the four double points of $D$.
The deck transformation of $\phi_{ij}$ is a biregular automorphism of $S$ [@Dol17, Sec. 5.1].
:::

::: {.proof proves="prop:coble-bielliptic-map"}
The vector $K_S=-3e_0+\sum e_i$ is @{term:def:characteristic-vector/characteristic} of square $-1$ in the @{term:def:odd-lattice/odd} unimodular plane blowup @{term:def:lattice/lattice}.
Its @{term:def:orthogonal-complement/orthogonal-complement} is therefore @{term:def:even-lattice/even} unimodular of @{term:def:signature} $(1,9)$, hence isometric to $E_{10}$.
The displayed classes are $f_i=-K_S+e_i$.
They satisfy $f_i^2=f_i\cdot K_S=0$ and $f_i\cdot f_j=1$ for $i\neq j$.
The nine-point cubic exists by the dimension count and cannot pass through the remaining node since $\abs{-K_S}$ is empty.
These are exactly the classes defining Dolgachev's bielliptic map [@Dol17, §5.1].
The construction there gives the four-nodal quartic and the [regular]{.other-sense} deck transformation.
The @{term:def:numerical-polarization/polarization} has square eight, twice the @{term:def:numerical-polarization/degree} of the @{term:def:codomain-of-a-map/image}, and pairs trivially with $C\sim-2K_S$.
Thus $C$ is contracted, to the node in the branch construction.
:::

::: {.proposition #prop:polarized-enriques-double-cover title="The double cover defined by a degree-$2$ numerical polarization"}

Let $Z$ be an @{term:def:enriques-surface} with $ADE$ singularities, and let $[\mcl_Z]\in\Pic(Z)/\ZZ_2$ be an @{term:def:ample-line-bundle} @{term:def:numerical-polarization} of @{term:def:numerical-polarization/degree} $2$.
Let $\mathcal{M} = \mcl_Z^{\tensor_{\OO_Z} 2}$, a $2$-divisible @{term:def:numerical-polarization/polarization} (@def:numerical-polarization) of @{term:def:numerical-polarization/degree} $8$.
Then $\abs{\mathcal{M}}$ is basepoint-free and defines a double cover $\rho\colon Z\to W$ onto a quartic @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} $W$ with singularities of type $4A_1$ or $A_3 + 2A_1$.
The ramification divisor $R_Z\in\abs{\mathcal{M}}$ of $\rho$ is @{term:def:ample-line-bundle}, and the pair $(Z, \eps R_Z)$ is log @{term:def:mmp-singularities/canonical} for $0 < \eps \ll 1$ [@AEGS25, Sec. 1].
:::

::: {.proof proves="prop:polarized-enriques-double-cover"}
Replacing $\mcl_Z$ by its [canonical]{.other-sense} [twist]{.other-sense} leaves $\mathcal M$ unchanged, and its square as a numerical class is $4\cdot2=8$.
The general and special models of [@AEGS25, §§2.1 and 2.2] realize the [complete]{.other-sense} system as the map to the quartic quotient, with the two singularity configurations indicated.
Its @{term:def:pullback-of-divisor/pullback} of a hyperplane is @{term:def:ample-line-bundle}, so it contracts no curves and the intersection formula gives $8=4\deg(\rho)$, hence $\deg(\rho)=2$.
The branch construction identifies the ramification with a member of the doubled system, hence with an @{term:def:ample-line-bundle} divisor.
The Du Val singularities of $Z$ are @{term:def:mmp-singularities/canonical}, hence klt. On a log resolution the discrepancies for $(Z,\eps R_Z)$ vary linearly in $\eps$ and exceed $-1$ at $\eps=0$. Only finitely many exceptional curves and components of the @{term:def:strict-transform} have to be checked.
This proves the assertion for sufficiently small positive $\eps$.
:::

## The components of a stable degeneration

::: {.definition #def:ade-surfaces title="ADE surfaces" defines="ADE surface; ade-surfaces|ADE surfaces"}

The @{term:def:ade-surfaces/ade-surfaces} are the @{term:def:irreducible-closed-subset/irreducible} components of the KSBA @{term:def:ksba-compactification/stable} degenerations of @{term:def:k3-surface/k3-surfaces} with a nonsymplectic @{term:def:endomorphism-monoid/involution}.
A Type III component is labelled by a Dynkin diagram $A_n$, $D_n$ or $E_n$, and a Type II component by an affine diagram $\wA_n$, $\wD_n$ or $\wE_n$, matching the [elliptic]{.other-sense} and @{term:def:elliptic-subdiagram/parabolic-subdiagrams} of the @{term:def:coxeter-vinberg-diagram} (@def:elliptic-subdiagram). Each @{term:def:ade-surfaces} $(X, D + \eps R)$ comes with a double cover $\pi\colon X\to Y$ onto a del Pezzo @{term:def:ade-surfaces} $\qty{Y,\ C + \tfrac{1+\eps}{2}B}$ of [index]{.other-sense} $2$ [@AEGS25 §6].
:::

::: {.definition #def:bcde-surfaces title="BCDE surfaces and the folding labels" defines="BCDE surface; folding label; type B component; type C component; bcde-surfaces|BCDE surfaces; type-b-components|Type B components; type-c-components|type C components"}

The @{term:def:bcde-surfaces/bcde-surfaces} are the quotients of @{term:def:ade-surfaces/ade-surfaces} by @{term:def:endomorphism-monoid/involutions}, and they correspond to the @{term:def:folding-bc/foldings} of the ADE Dynkin diagrams.
@{term:def:bcde-surfaces/type-b-components} are the quotients by an @{term:def:enriques-surface/enriques-involution} $\ien$, acting in suitable coordinates as $(x, y, z)\mapsto (\inverseof{x}, -y, -z)$; @{term:def:bcde-surfaces/type-c-components} are the quotients by the symplectic @{term:def:endomorphism-monoid/involution} $\inik$.
The label
$$
\alpha : 2 = {}_2\beta \subset \gamma
$$
records three types at once: $\alpha$ is the ADE type of the double cover $X\to Y$, $\gamma$ the ADE type of the symplectic quotient $Z'\to W$, and ${}_2\beta$ the ABCDE type of the index-two nonsymplectic quotient $Z\to W$ [@AEGS25, §6.4].
:::
