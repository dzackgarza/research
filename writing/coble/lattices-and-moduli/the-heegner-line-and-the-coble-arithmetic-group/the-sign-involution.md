# The sign involution of the Coble primitive embedding {#sec-coble-sign-involution}

::: {.proposition #prop:theta-co-exists title="The sign involution of the Coble primitive embedding"}

Let $S_\Co\injects\lkt$ be the @{term:def:primitive-embedding} from @prop:coble-invariant-lattice, with complement $T_\Co = S_\Co^{\perp\lkt}$, and let
$$
\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co},
\qquad
q_{T_\Co}\circ\gamma_\Co = -q_{S_\Co}
$$
be the associated gluing anti-isometry.
Then the pair $(-\id_{S_\Co}, \id_{T_\Co})$ @{term:def:group-orbit/preserves} the graph of $\gamma_\Co$ and therefore defines an isometry
$$
\theta_\Co\in\Orth(\lkt),
\qquad
\restrictionof{\theta_\Co}{S_\Co} = -\id,
\qquad
\restrictionof{\theta_\Co}{T_\Co} = \id
,
$$
whose $(+1)$ and $(-1)$ eigenlattices are $T_\Co$ and $S_\Co$.
An isometry of $\lkt$ @{term:def:commutative-diagram/commutes} with $\theta_\Co$ if and only if it @{term:def:group-orbit/preserves} both eigenlattices.
:::

::: {.proof proves="prop:theta-co-exists"}

Both $A_{S_\Co}$ and $A_{T_\Co}$ are $2$-elementary, so $-\id$ and $\id$ agree on each of them; the pair therefore acts as the identity on the graph of $\gamma_\Co$ and by Nikulin's gluing theorem (@thm:nikulin-gluing) extends over the @{term:def:overlattice} $\lkt$ of $S_\Co\oplus T_\Co$.
The eigenlattice description is the definition of the extension.
For the last claim, an isometry commuting with an @{term:def:endomorphism-monoid/involution} @{term:def:group-orbit/preserves} its eigenspaces, which by @prop:involution_eigenspaces are the rational spans of $T_\Co$ and $S_\Co$; conversely an isometry preserving both eigenlattices @{term:def:commutative-diagram/commutes} with $\theta_\Co$ on each of them and hence on $\lkt$.
:::

## The double-plane model of an unnodal Coble surface

::: {.proposition #prop:nef-big-finite-cover title="Nefness under a finite cover, and bigness on a projective surface"}

Let $f\colon X\to S$ be a finite surjective @{term:def:cells/morphism} of @{term:def:projective-variety/projective} varieties over $\CC$ and let $L$ be a line bundle on $S$.
Then $f^*L$ is @{term:def:nef-cone/nef} if and only if $L$ is @{term:def:nef-cone/nef}.
If $S$ is a @{term:def:projective-variety/projective} surface and $D$ is a @{term:def:nef-cone/nef} divisor class with $D^2>0$, then $D$ is big.
:::

::: {.proof proves="prop:nef-big-finite-cover"}

For a curve $C'\subset X$ the projection formula gives $f^*L\cdot C' = L\cdot f_*C'$, and $f_*C'$ is a nonzero effective $1$-cycle because $f$ is finite, so $L$ @{term:def:nef-cone/nef} implies $f^*L$ @{term:def:nef-cone/nef}.
Conversely, for a curve $C\subset S$ one has $\deg(f)\,(L\cdot C) = f^*L\cdot f^*C$, where $f^*C$ is a nonzero effective $1$-cycle and $f^*L$ is @{term:def:nef-cone/nef}, so $L\cdot C\ge 0$ and $L$ is @{term:def:nef-cone/nef}.
For the surface statement, $(K_S-nD)\cdot A<0$ against an @{term:def:ample-line-bundle} $A$ once $n\gg0$, and a nonzero effective class has nonnegative intersection with $A$, so $K_S-nD$ is not effective and $h^2(nD) = h^0(K_S-nD) = 0$; Riemann–Roch then gives $h^0(nD)\ge\chi(nD) = \tfrac12D^2n^2 + O(n)$, which is unbounded because $D^2>0$.
:::

::: {.proposition #prop:unnodal-coble-polarization-nef title="The degree-$2$ polarization of an unnodal Coble surface is nef and big"}

Let $S$ be an @{term:def:unnodal-coble-point-set/unnodal} @{term:def:coble-surface}, that is one with no $(-2)$-curves, let $F_1\in\abs{f_1}$ and $F_2\in\abs{f_2}$ be half-fibres of its two Halphen fibrations of @{term:def:halphen-surface-index/index} $2$, and put $h = F_1+F_2$, so that $F_i^2 = 0$, $F_1\cdot F_2 = 1$ and $h^2 = 2$.
Then $\abs{2h}$ has no @{term:def:base-point-linear-system/base-points}, and $h$ is @{term:def:nef-cone/nef} and big.
:::

::: {.proof proves="prop:unnodal-coble-polarization-nef"}

By [@CD12, Lemma 3.7], $\abs{2h}$ has no @{term:def:base-point-linear-system/base-points}; the proof there uses only the @{term:def:intersection-number-divisor-curve/intersection-numbers} of $f_1, f_2, K_S$ and the equalities $\abs{f_i} = \set{F_i}$, and not the effectivity of $-2K_S$ [@CD12, Remark 3.8].
A @{term:def:base-point-free-linear-system/base-point-free} class is @{term:def:nef-cone/nef}, so $2h$ and hence $h$ are @{term:def:nef-cone/nef}, and $h^2 = 2>0$ makes $h$ big by @prop:nef-big-finite-cover.
:::

::: {.construction #cons:cd12-double-plane title="The double-plane model of an unnodal Coble surface [@CD12, §3]" defines="double-plane model of an unnodal Coble surface; c|$\mathfrak C$; pi|$\pi$; widetilde-x|$\widetilde X$; i-co|$I_\Co$; r-pi|$R_\pi$; phi-h|$\phi_h$; mathsf-d|$\mathsf D$; bl-q|$\mathrm{bl}_q$; mathsf-d-prime|$\mathsf D'$; e-q|$E_q$; phi-prime|$\phi'$; tau|$\tau$; overline-w|$\overline W$; mathsf-h|$\mathsf H$; e-8|$E_8$"}

Let $S$ and $h$ be as in @prop:unnodal-coble-polarization-nef.

1. Let @{term:cons:cd12-double-plane/c} be the unique curve in $\abs{-2K_S}$; it is a smooth rational curve with $\mathfrak C^2 = -4$ [@CD12, §3.2].
2. $\pi\colon\widetilde X\to S$ is the @{term:not:coble-ten-point-blowup/k3-double-cover} branched along $\mathfrak C$, with $\pi_*\OO_{\widetilde X} = \OO_S\oplus\OO_S(K_S)$; $I_\Co$ is its deck @{term:def:endomorphism-monoid/involution}, and $R_\pi\definedas\pi^{-1}(\mathfrak C)$ is the fixed curve of $I_\Co$.
3. $\phi_h\colon S\to\mathsf D\subset\PP^4$ is the @{term:def:cells/morphism} defined by $\abs{2h}$. It is $2$-to-$1$ onto a @{term:def:degree-of-del-pezzo-surface/del-pezzo-surface} $\mathsf D$ of @{term:def:degree-of-del-pezzo-surface/degree} $4$ with four @{term:def:ordinary-double-point/ordinary-double-points} (see [@CD12, Lemmas 3.9, 3.10]), and it contracts $\mathfrak C$ to one of them, $q$, because $h\cdot\mathfrak C = h\cdot(-2K_S) = 0$.
4. $\mathrm{bl}_q\colon\mathsf D'\to\mathsf D$ is the blowup of $q$, with exceptional curve $E_q$, and $\phi'\colon S\to\mathsf D'$ is the induced finite double cover, so that $\mathfrak C = \phi'^{-1}(E_q)$; $\tau\in\Aut(S)$ is its deck @{term:def:endomorphism-monoid/involution}.
5. The fixed locus of $\tau$ is a smooth curve $\overline W\subset S$ of genus $4$ together with three isolated points, and $\overline W$ meets $\mathfrak C$ in two points [@DK13, §8].
6. $\mathsf H\definedas\langle f_1, f_2\rangle\subset K_S^{\perp}$ and $E_8\definedas\mathsf H^{\perp K_S^{\perp}}$. The classes $f_1, f_2, K_S$ are $\tau$-invariant, and $\tau^* = \id_{\mathsf H}\oplus(-\id_{E_8})$ on $K_S^{\perp}\otimes\QQ$ [@CD12, proof of Theorem 3.5].

The automorphism $I_\Co$ acts on $\widetilde X$ and $\tau$ acts on $S$; the curve $\overline W$ lies on $S$, and the curve $R_\pi$ lies on $\widetilde X$.
:::

::: {.proposition #prop:involution-lifting-double-cover title="Lifting an involution through a branched double cover, and when the lift is an involution"}

Let $S$ be a @{term:def:smooth-projective-surface} over $\CC$, let $\mcl$ be a line bundle, let $s\in H^0(\mcl^{\otimes2})$ be a section cutting out a smooth curve $B$, and let $\pi\colon\widetilde X\to S$ be the double cover with $\pi_*\OO_{\widetilde X} = \OO_S\oplus\mcl^{-1}$ and multiplication given by $s$; let $\iota$ be the deck @{term:def:endomorphism-monoid/involution}, $+1$ on $\OO_S$ and $-1$ on $\mcl^{-1}$.
Let $\tau\in\Aut(S)$ be an @{term:def:endomorphism-monoid/involution} with $\tau(B) = B$, and let $\lambda\colon\tau^*\mcl\to\mcl$ be an @{term:def:isomorphism-of-objects/isomorphism} with $\lambda(\tau^*s) = c\,s$ for some $c\in\CC^\times$; rescaling $\lambda$ by a square root of $c$ normalizes $c = 1$, and leaves the choice $\pm\lambda$. Then:

1. $\tau$ lifts to an automorphism $\tilde\tau$ of $\widetilde X$ with $\pi\tilde\tau = \tau\pi$, and the lifts of $\tau$ are exactly $\tilde\tau$ and $\tilde\tau\iota$;
2. $\tilde\tau^2\in\set{\id,\iota}$, and $(\tilde\tau\iota)^2 = \tilde\tau^2$;
3. let $p\in B$ be a fixed point of $\tau$ and let $\sigma\in\set{\pm1}$ be the sign by which $\tau$ acts on the normal line $N_{B/S,p}$. Then $\tilde\tau^2 = \id$ if $\sigma = +1$, and $\tilde\tau^2 = \iota$ if $\sigma = -1$; in particular, if a fixed curve of $\tau$ passes through $p$ transversally to $B$, then $\tilde\tau$ is an @{term:def:endomorphism-monoid/involution}.
:::

::: {.proof proves="prop:involution-lifting-double-cover"}

(1) The $\ZZ/2$-graded algebra $\mca = \OO_S\oplus\mcl^{-1}$ has $\Spec_S\mca = \widetilde X$. The action of $\tau$ on it is the identity in @{term:def:graded-object/degree} $0$ and $\mcl^{-1}\to\tau_*\mcl^{-1} = \tau_*(\tau^*\mcl)^{-1}\xrightarrow{\lambda^{-1}}\tau_*\mcl^{-1}$ in @{term:def:graded-object/degree} $1$; it is multiplicative because $\lambda(\tau^*s) = cs$ sends the structure section to a scalar multiple of itself. Any two such actions agree on $\OO_S$, so their quotient is an automorphism over $\OO_S$, that is an element of the deck @{term:def:group/group} $\set{\id,\iota}$ ($\widetilde X$ being connected as $B\neq\emptyset$).
(2) $\tilde\tau^2$ satisfies $\pi\tilde\tau^2 = \pi$, so it is a deck transformation. Since $\iota$ is central in $\Aut(\widetilde X/S)$, $(\tilde\tau\iota)^2 = \tilde\tau\iota\tilde\tau\iota = \tilde\tau^2\iota^2 = \tilde\tau^2$.
(3) Take coordinates $(u,v)$ at $p$ with $B = \set{u = 0}$ and $\mcl$ trivialized so that $s = u$; then $\widetilde X$ is $\set{w^2 = u}$ over that neighbourhood, and $\tau^*(u) = \sigma u + O(u^2)$ because $\tau$ fixes $p$ and @{term:def:group-orbit/preserves} $B$. A lift acts by $\tau^*(w) = \epsilon w$ with $\epsilon^2 w^2 = \tau^*(u)$, that is $\epsilon^2 = \sigma$. Then $\tilde\tau^2$ acts on $w$ by $\epsilon^2 = \sigma$, whereas $\iota$ acts by $-1$; so $\tilde\tau^2 = \id$ exactly when $\sigma = +1$, and when $\sigma = -1$ one has $\epsilon = \pm i$ and $\tilde\tau^2 = \iota$. If a fixed curve $C'$ of $\tau$ passes through $p$ transversally to $B$, then $T_pC' = N_{B/S,p}$ and $\tau$ fixes $C'$ pointwise, so $\sigma = +1$.
:::

::: {.corollary #cor:lift-in-cd12-model title="The lift of the deck transformation $\tau$ is an involution"}

In @cons:cd12-double-plane take $B = \mathfrak C$ and $\mcl = \OO_S(-K_S)$.
Then $\tau$ lifts to $\widetilde X$, every lift $\tilde\tau$ is an @{term:def:endomorphism-monoid/involution} commuting with $I_\Co$, and the three isolated fixed points of $\tau$ do not lie on $\mathfrak C$.
:::

::: {.proof proves="cor:lift-in-cd12-model"}

The hypotheses of @prop:involution-lifting-double-cover hold: $\tau$ is an @{term:def:endomorphism-monoid/involution}, $\mathfrak C$ is smooth, $\tau(\mathfrak C) = \mathfrak C$ because $\mathfrak C = \phi'^{-1}(E_q)$ and $\tau$ acts fibrewise over $\mathsf D'$, and $\tau^*\mcl\cong\mcl$ because $K_S$ is $\tau$-invariant (@cons:cd12-double-plane(6)).
The sections $s$ and $\tau^*s$ cut out the same divisor $\mathfrak C\in\abs{\mcl^{\otimes 2}}$, so they differ by a constant $c\in\CC^\times$.
So $\tau$ lifts, and the lifts are $\tilde\tau$ and $\tilde\tau I_\Co$.
Each lift $\tilde\tau$ @{term:def:commutative-diagram/commutes} with $I_\Co$: $\pi\tilde\tau I_\Co\tilde\tau^{-1} = \tau\pi I_\Co\tilde\tau^{-1} = \tau\pi\tilde\tau^{-1} = \pi$, so $\tilde\tau I_\Co\tilde\tau^{-1}$ is a deck transformation different from $\id$, that is $I_\Co$.

Let $p$ be one of the two points of $\overline W\cap\mathfrak C$ (@cons:cd12-double-plane(5)).
Since $\overline W$ is fixed pointwise, $\tau$ acts by $+1$ on $T_p\overline W$.
On $\mathfrak C\cong\PP^1$ the @{term:def:endomorphism-monoid/involution} $\tau$ is not the identity: otherwise $\mathfrak C$ would lie in the fixed locus, so it would be $\overline W$, of genus $4$, or one of three points.
So $\tau$ acts by $-1$ on $T_p\mathfrak C$, the two tangent lines at $p$ are different eigenlines, and $T_p\overline W$ is the normal line $N_{\mathfrak C/S,p}$.
Hence $\sigma = +1$ at $p$, and $\tilde\tau^2 = \id$ by @prop:involution-lifting-double-cover(3); by part (2) of that proposition the other lift has the same square.

At an isolated fixed point $p'$ of $\tau$ on $\mathfrak C$, both eigenvalues of $\tau$ on $T_{p'}S$ would be $-1$, so $\sigma = -1$ and $\tilde\tau^2 = \iota$ by @prop:involution-lifting-double-cover(3), which contradicts $\tilde\tau^2 = \id$.
:::

The @{term:def:coble-surface} $S$ is the blowup of $\PP^2$ at the ten nodes of a rational plane sextic [@DK13, §3].

::: {.proposition #prop:cd12-lift-on-lattice title="The lift of $\tau$ on the pulled-back lattice"}

In @cons:cd12-double-plane let $\tilde\tau$ be a lift of $\tau$ (@cor:lift-in-cd12-model). Then:

1. $\tilde\tau$ and $\tilde\tau I_\Co$ agree on $\pi^*\Pic(S)$; they fix $\pi^*\mathsf H$ and $\pi^*K_S$ and negate $\pi^*E_8$;
2. $\pi^*\mathsf H\cong U(2)$ and $(\pi^*K_S)^2 = -2$, so the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of $\tilde\tau$ contains $\pi^*\mathsf H\oplus\ZZ\pi^*K_S$, of @{term:def:rank-of-free-module/rank} $3$, and is not $\sdp\cong U(2)$;
3. $I_\Co$ acts by $-1$ on $H^{2,0}(\widetilde X)$, so exactly one of $\tilde\tau$ and $\tilde\tau I_\Co$ is nonsymplectic.
:::

::: {.proof proves="prop:cd12-lift-on-lattice"}

(1) $I_\Co$ acts trivially on $\pi^*\Pic(S)$, and $\tilde\tau(\pi^*D) = \pi^*(\tau D)$ for every divisor class $D$ on $S$.
So the two lifts act on $\pi^*\Pic(S)$ through $\tau^*$, which by @cons:cd12-double-plane(6) fixes $\mathsf H$ and $K_S$ and negates $E_8$.

(2) @{term:def:pullback-square/initial-pullback} along the double cover multiplies @{term:def:intersection-number-divisor-curve/intersection-numbers} by $2$.
So $(\pi^*f_i)^2 = 0$ and $\pi^*f_1\cdot\pi^*f_2 = 2$, which is $U(2)$, and $(\pi^*K_S)^2 = 2K_S^2 = -2$, because $K_S^2 = 9 - 10 = -1$ on the blowup of $\PP^2$ at ten points.
The class $K_S$ is @{term:def:orthogonal-complement/orthogonal} to $\mathsf H\subset K_S^{\perp}$, so the sum is @{term:def:orthogonal-complement/orthogonal}, and its @{term:def:rank-of-free-module/rank} $3$ exceeds the @{term:def:rank-of-free-module/rank} $2$ of $\sdp$.

(3) With $\mcl = \OO_S(-K_S)$ the @{term:def:canonical-bundle} $K_{\widetilde X} = \pi^*(K_S + \mcl)$ is trivial (@prop:double-cover-canonical-bundle), so $H^{2,0}(\widetilde X)$ is spanned by a nowhere vanishing $2$-form.
At a point of $R_\pi$, in coordinates with $\mathfrak C = \set{u = 0}$ and $\widetilde X = \set{w^2 = u}$, the functions $(w,v)$ are local coordinates on $\widetilde X$, $I_\Co$ sends $w$ to $-w$, and the local generator $dw\wedge dv$ goes to $-dw\wedge dv$.
So $I_\Co$ acts by $-1$ on $H^{2,0}(\widetilde X)$, and the two lifts, which differ by $I_\Co$, act on it with opposite signs.
:::

## The marking of the Coble cover and the del Pezzo slot

::: {.proposition #prop:coble-cover-marking title="The marking of the Coble cover and the del Pezzo slot"}

In the model of [@DK13, §3] let $S$ be the blowup of $\PP^2$ at the ten nodes of an @{term:def:irreducible-closed-subset/irreducible} plane sextic $C$ and let $f\colon X\to S$ be the double cover branched along the @{term:def:strict-transform/proper-transform} $\tilde C\in\abs{-2K_S}$, so that $X$ is a @{term:def:k3-surface/k3-surface}.
Then the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of the covering @{term:def:endomorphism-monoid/involution} is $f^*\Pic(S)$, spanned by $e_0 = f^*H$ and $e_i = f^*E_i$ for $i = 1,\dots,10$, with $e_0^2 = 2$ and $e_i^2 = -2$; this @{term:def:lattice/lattice} is $M_X$, it equals $S_\Co$, $N_X = T_\Co$, and the covering @{term:def:endomorphism-monoid/involution} acts on $H^2(X,\ZZ)\cong\lkt$ as $I_\Co^* = -\theta_\Co$ (@prop:theta-co-exists).
In that @{term:def:based-module}
$$
H = \tilde h_\Co = 6e_0 - 2\Sum_{i\le 8}e_i - e_9 - e_{10},
\qquad
\alpha = 3e_0 - \Sum_{i=1}^{10}e_i,
$$
and the two @{term:def:descent-class/isotropic-classes} $f^*F_1 = 3e_0-\Sum_{i\le9}e_i$ and $f^*F_2 = 3e_0-\Sum_{i\le8}e_i-e_{10}$ span a @{term:def:saturation/primitive} $U(2)$ inside $S_\Co$ with $H = f^*F_1+f^*F_2$.
Taking $+1$ on that $U(2)$, $-1$ on its @{term:def:orthogonal-complement/orthogonal-complement} $N\definedas\langle f^*F_1,f^*F_2\rangle^{\perp S_\Co}$ inside $S_\Co$, and $-\id$ on $T_\Co$ defines an integral isometry $\phi$ of $\lkt$: its $(+1)$-eigenspace is $\langle f^*F_1,f^*F_2\rangle\cong U(2)$, its $(-1)$-eigenspace is the @{term:def:definiteness/negative-definite} rank-$9$ @{term:def:lattice/lattice} $N$ together with $T_\Co$, it fixes $H$, and it reverses $\alpha$.
:::

::: {.proof proves="prop:coble-cover-marking"}

$\tilde C\cdot E_i = (6H - 2\Sum_j E_j)\cdot E_i = 2$, so $f^{-1}(E_i)\to E_i\cong\PP^1$ is a double cover branched at two points, hence a connected smooth rational curve; $E_i$ lies outside the branch locus, so $f^*E_i = [f^{-1}(E_i)]$ and $(f^*E_i)^2 = \deg(f)\,E_i^2 = -2$.
The span of the $e_i$ is $f^*\Pic(S)$, contained in $H^2(X,\ZZ)^{I_\Co}$; that @{term:def:group/group} has @{term:def:rank-of-free-module/rank} $b_2(S) = 11$ by $\pi^*\pi_* = \id+\iota^*$ over $\QQ$, and $f^*\Pic(S)$ has @{term:def:rank-of-free-module/rank} $11$ and determinant $2^{11}\det\Pic(S) = 2^{11}$, which is also $\det S_\Co$ — since $\det T_\Co = 2^{11}$ and $[\lkt:S_\Co\oplus T_\Co] = 2^{11}$ — so the containment is an equality, and the coordinates of $H$ and $\alpha$ are those of $f^*(F_1+F_2)$ and $f^*(3H-\Sum_iE_i)$.
The covering @{term:def:endomorphism-monoid/involution} is $+1$ on its @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_\Co$ and $-1$ on the @{term:def:orthogonal-complement/orthogonal-complement} $T_\Co$ (@prop:involution_eigenspaces), which is $-\theta_\Co$.
The classes $f^*F_1, f^*F_2$ are @{term:def:isotropic-subspace/isotropic} with $f^*F_1\cdot f^*F_2 = 2$: in the display, $(f^*F_1)^2 = 18-18 = 0$, $(f^*F_2)^2 = 18-18 = 0$ and $f^*F_1\cdot f^*F_2 = 18-16 = 2$, and the pair is @{term:def:saturation/primitive} in $S_\Co$ because $kv = ma+nb$ forces $k\mid m,n$ and then $v\in\langle a,b\rangle$.
The decomposition $S_\Co = \langle f^*F_1,f^*F_2\rangle\perp N$ is an @{term:def:orthogonal-sum/orthogonal} direct sum, because $\det\langle f^*F_1,f^*F_2\rangle\cdot\det N = (-4)(-512) = 2^{11} = \det S_\Co$.
On the two summands $\phi$ acts by $+1$ and by $-1$.
The @{term:def:metric-dual/discriminant-groups} $A_{S_\Co}$ and $A_{T_\Co}$ have @{term:def:exponent-of-abelian-group/exponent} $2$, because $S_\Co\cong\latI_{1,10}(2)$ and $T_\Co$ is $2$-elementary (@prop:coinvariant_involution_2elementary), so $-1 = 1$ on both and the pair $(\phi|_{S_\Co}, -\id_{T_\Co})$ acts trivially on $A_{S_\Co}\oplus A_{T_\Co}$.
The gluing subgroup of $S_\Co\perp T_\Co$ is the graph of the anti-isometry $\gamma_\Co$ of @prop:coble-invariant-lattice, and an automorphism of $A_{S_\Co}\oplus A_{T_\Co}$ acting trivially on each factor @{term:def:group-orbit/preserves} that graph; by @thm:automorphism-lifting-criterion the pair therefore extends, uniquely, to an isometry of $\lkt$.
That extension @{term:def:group-orbit/preserves} $S_\Co$ and $T_\Co$, hence @{term:def:commutative-diagram/commutes} with $I_\Co$, and it fixes $H$ because $H\in\langle f^*F_1,f^*F_2\rangle$.
Finally $\alpha\cdot f^*F_1 = 18-18 = 0$ and $\alpha\cdot f^*F_2 = 18-18 = 0$, so $\alpha\in N$ and $\phi(\alpha) = -\alpha$.
:::

::: {.lemma #lem:alpha-is-ramification-class title="The root $\alpha$ is the class of the ramification curve"}

In @prop:coble-cover-marking let $R\definedas f^{-1}(\tilde C)\subset X$ be the ramification curve.
Then $\alpha = [R]$; so $\alpha$ is effective and $-\alpha$ is the class of no effective divisor.
:::

::: {.proof proves="lem:alpha-is-ramification-class"}

The @{term:def:strict-transform} $\tilde C$ is smooth and $f$ is ramified along $R$ with @{term:def:index} $2$, so $f^*[\tilde C] = 2[R]$.
With $[\tilde C] = 6H-2\Sum_iE_i = -2K_S$ this gives $2[R] = f^*(-2K_S) = 2\alpha$, and $H^2(X,\ZZ)$ is @{term:def:torsion-free-module/torsion-free}, so $[R] = \alpha$.
If $D$ were effective with $[D] = -\alpha$, then $R+D$ would be a nonzero effective divisor of class $0$, whose intersection with an @{term:def:ample-line-bundle/ample-class} is $0$, which is impossible.
:::

::: {.corollary #cor:coble-polarization-nef-big title="The degree-$4$ class is nef and big exactly when $h_\Co$ is nef"}

In @prop:coble-cover-marking let $h_\Co = 6H-2\Sum_{i\le8}E_i-E_9-E_{10} = F_1+F_2\in\Pic(S)$ (@def:coble-polarization-classes), so that $\tilde h_\Co = f^*h_\Co$.
Then $f^*h_\Co$ is @{term:def:nef-cone/nef} and big if and only if $h_\Co$ is @{term:def:nef-cone/nef}.
:::

::: {.proof proves="cor:coble-polarization-nef-big"}

By @prop:nef-big-finite-cover, $f^*h_\Co$ is @{term:def:nef-cone/nef} if and only if $h_\Co$ is @{term:def:nef-cone/nef}, and a @{term:def:nef-cone/nef-class} with $(f^*h_\Co)^2 = 2h_\Co^2 = 4>0$ is big.
:::

::: {.example #ex:coble-polarization-window title="$h_\Co$ against the exceptional curves, the branch curve and a window of $(-2)$-classes"}

Let $h_\Co$ be as in @cor:coble-polarization-nef-big.

1. On the ten exceptional curves $E_i$ of the blowup [@DK13, §3], $h_\Co\cdot E_i = 2$ for $i\le8$ and $h_\Co\cdot E_i = 1$ for $i = 9,10$.
2. On the branch curve $\tilde C = -2K_S = 6H-2\Sum_iE_i$, of self-intersection $-4$, $h_\Co\cdot\tilde C = 36-(8\cdot4+2+2) = 0$.
3. Let $W$ be the set of classes $x = aH-\Sum_ib_iE_i$ with $x^2 = -2$ and $0\le a\le3$. For each $a$ the classes with $x\cdot H = a$ form a coset of the @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice} $H^{\perp} = \langle E_1,\dots,E_{10}\rangle$, so $W$ is finite. Enumeration of these cosets gives $\abs W = 193\,140$, of which $192\,929$ classes have $h_\Co\cdot x>0$, $150$ have $h_\Co\cdot x = 0$ and $61$ have $h_\Co\cdot x<0$.

The $61$ classes of the last kind are the $45$ classes $-E_i-E_j$ with $i<j$, on which $h_\Co$ takes the values $-4$, $-3$ and $-2$, and the $16$ classes $E_i-E_j$ with $i\in\set{9,10}$ and $j\le8$, on which $h_\Co$ takes the value $-1$: these lie in $W$ with $a = 0$ and there are $45+16 = 61$ of them.
None of them is effective.
The class $-E_i-E_j$ is the negative of a nonzero effective class.
An effective divisor $D$ with $H\cdot D = 0$ has only components contracted by the blowdown, because $H$ is @{term:def:nef-cone/nef}, so it is a nonnegative combination of the $E_k$; the class $E_i-E_j$ is not.
So no effective class of $W$ pairs negatively with $h_\Co$.
:::

::: {.proposition #prop:coble-enriques-polarized-match title="The polarized Coble and Enriques embeddings are conjugate"}

Let $S_\Co$, $T_\Co = S_\Co^{\perp\lkt}$ and $H = \tilde h_\Co$ be as in @prop:coble-cover-marking, and let $M\definedas S_\En\oplus\ZZ\delta$, with $h = e+f\in S_\En$ the @{term:def:numerical-polarization/polarization} of @prop:gamma-en-two-gluing and $\delta$ the Heegner vector of @lem:coble-heegner-vector.
Then $M = (\delta^{\perp\ten})^{\perp\lkt}$, and there is an isometry $\Phi\in\Orth(\lkt)$ with
$$
\Phi(S_\Co) = M,
\qquad
\Phi(T_\Co) = \delta^{\perp\ten},
\qquad
\Phi(H) = h
.$$
The vectors of square $-2$ in $H^{\perp S_\Co}$ are $\pm\alpha$, and $\Phi(\alpha) = -\delta$.
:::

::: {.proof proves="prop:coble-enriques-polarized-match"}

*The complement.*
$S_\En$ is @{term:def:orthogonal-complement/orthogonal} to $\ten\supset\delta^{\perp\ten}$ and $\delta\perp\delta^{\perp\ten}$, so $M\subseteq(\delta^{\perp\ten})^{\perp\lkt}$.
The @{term:def:lattice/lattice} $\delta^{\perp\ten}$ is @{term:def:saturation/primitive} in $\ten$, which is @{term:def:saturation/primitive} in $\lkt$, and $\lkt$ is unimodular, so $\abs{\det(\delta^{\perp\ten})^{\perp\lkt}} = \abs{\det\delta^{\perp\ten}} = \abs{\det T_\Co} = 2^{11}$.
Also $\abs{\det M} = \abs{\det S_\En}\cdot\abs{\delta^2} = 2^{10}\cdot 2 = 2^{11}$, and both @{term:def:lattice/lattices} have @{term:def:rank-of-free-module/rank} $11$, so $M = (\delta^{\perp\ten})^{\perp\lkt}$.

*An isometry $\psi\colon S_\Co\to M$ with $\psi(H) = h$.*
$\Pic(S)\cong\latI_{1,10}$ is unimodular, and $K_S^2 = -1$, so $\Pic(S) = \ZZ K_S\perp K_S^{\perp}$ with $K_S^{\perp}\cong U\oplus E_8$ @{term:def:even-lattice/even} unimodular (@prop:canonical-perp-is-e10).
The classes $F_1 = 3H_{\PP^2}-\Sum_{i\le9}E_i$ and $F_2 = 3H_{\PP^2}-\Sum_{i\le8}E_i-E_{10}$ of the plane model satisfy $\Sum_i b_i = 9 = 3a$, so they lie in $K_S^{\perp}$, and $F_i^2 = 0$, $F_1\cdot F_2 = 1$; so $\langle F_1,F_2\rangle\cong U$ is unimodular and $K_S^{\perp} = \langle F_1,F_2\rangle\perp E'$ with $E'$ @{term:def:even-lattice/even}, unimodular and @{term:def:definiteness/negative-definite} of @{term:def:rank-of-free-module/rank} $8$, hence $E'\cong E_8$.
@{term:def:pullback-square/initial-pullback} along $f$ multiplies the form by $2$ and $S_\Co = f^*\Pic(S)$ (@prop:coble-cover-marking), so
$$
S_\Co = \langle f^*F_1, f^*F_2\rangle\perp\ZZ f^*K_S\perp f^*E'
\cong U(2)\oplus\generators{-2}\oplus E_8(2)
.$$
Define $\psi$ by $f^*F_1\mapsto e$, $f^*F_2\mapsto f$, $f^*K_S\mapsto\delta$, and an isometry $f^*E'\iso E_8(2)$ onto the $E_8(2)$ summand of $S_\En$.
It is an isometry $S_\Co\iso M$, $\psi(H) = \psi(f^*F_1+f^*F_2) = e+f = h$, and $\psi(\alpha) = \psi(-f^*K_S) = -\delta$.

*The roots of $H^{\perp}$.*
Inside $U(2)$ the complement of $h = e+f$ is $\ZZ(e-f)$, of square $-4$, so $\psi(H^{\perp S_\Co}) = h^{\perp M} = \ZZ(e-f)\oplus E_8(2)\oplus\ZZ\delta$.
A vector $x = c(e-f)+v+d\delta$ there has $x^2 = -4c^2+v^2-2d^2$ with $v^2\in 4\ZZ_{\le0}$, so $x^2 = -2$ forces $c = 0$, $v = 0$ and $d = \pm1$.
So the vectors of square $-2$ in $h^{\perp M}$ are $\pm\delta = \mp\psi(\alpha)$.

*Extension to $\lkt$.*
Let $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}$ and $\gamma_M\colon A_M\iso A_{\delta^{\perp\ten}}$ be the gluing anti-isometries of the two @{term:def:primitive-embedding/primitive-embeddings} into $\lkt$, and choose any isometry $\varphi_0\colon T_\Co\iso\delta^{\perp\ten}$, which exists because $\delta^{\perp\ten}\cong T_\Co$ (@lem:coble-heegner-vector).
The map $\bar\varphi_0^{-1}\gamma_M\bar\psi\gamma_\Co^{-1}$ is an isometry of $q_{T_\Co}$, so by @thm:two-elementary-surjectivity it is $\bar\chi$ for some $\chi\in\Orth(T_\Co)$.
Then $\varphi\definedas\varphi_0\chi$ satisfies $\bar\varphi\gamma_\Co = \gamma_M\bar\psi$, so $\psi\oplus\varphi$ maps the graph of $\gamma_\Co$ to the graph of $\gamma_M$, and by Nikulin's gluing theorem (@thm:nikulin-gluing) it extends to an isometry $\Phi$ of the common @{term:def:overlattice} $\lkt$, which restricts to $\psi$ on $S_\Co$.
:::

::: {.proposition #prop:coble-enriques-ambient-isometry title="A marked ambient isometry"}
The isometry $\Phi$ of @prop:coble-enriques-polarized-match exists as an integral isometry of $\lkt$.
In the model $\lkt = U^3\oplus 2E_8(-1)$ with standard @{term:def:based-module} $e_0,\dots,e_{21}$ and blocks $U_1 = \langle e_0,e_1\rangle$, $U_2 = \langle e_2,e_3\rangle$, $U_3 = \langle e_4,e_5\rangle$, $E_{8,1} = \langle e_6,\dots,e_{13}\rangle$, $E_{8,2} = \langle e_{14},\dots,e_{21}\rangle$, let $I_{\mathrm{dP}}, I_\En$ be the two @{term:def:endomorphism-monoid/involutions} of [@AEGS25, Def. 2.3, printed p. 586], $w$ the @{term:def:reflection-in-a-vector/reflection} in $\alpha = e_0-e_1$, and $J_\Co = wI_\En$, $J_{\mathrm{dP}} = wI_{\mathrm{dP}}$; write $\Delta$, $\Delta^-$ for the diagonal and antidiagonal copies of a summand in a [split]{.other-sense} sum, and put
$$
S_\Co = \ker(J_\Co-\id),\qquad T_\Co = S_\Co^{\perp\lkt},\qquad \delta = e_0-e_1,
$$
$$
M = \Delta(U_2,U_3)\oplus\Delta(E_{8,1},E_{8,2})\oplus\ZZ\delta,\qquad H = h = e_2+e_3+e_4+e_5.
$$
Then:

1. $S_\Co\cong U(2)\oplus\generators{-2}\oplus E_8(2)$, $T_\Co = S_\Co^{\perp\lkt}\cong\generators{2}\oplus U(2)\oplus E_8(2)$, and $H\in S_\Co$ has $H^2 = 4$, $H\cdot\alpha = 0$, with $H$ and $\alpha$ @{term:def:saturation/primitive} of @{term:def:lattice-divisibility/divisibility} $2$ in $S_\Co$; $H$ is the corner of the @{term:def:saturation/primitive} $U(2) = \Delta(U_2,U_3)\subseteq S_\Co$, which is the unreflected del Pezzo slot; the @{term:def:invariant_coinvariant_lattices/invariant-lattice} of $J_{\mathrm{dP}}$ is this slot @{term:def:orthogonal-complement/orthogonal} to $\ZZ\alpha$;
2. $\Delta(U_2,U_3)\oplus\Delta(E_{8,1},E_{8,2}) = S_\En$, and $M = S_\En\oplus\ZZ\delta$ with $\delta^2 = -2$, $\delta\in S_\En^{\perp\lkt}$, $h^2 = 4$, $h\cdot\delta = 0$, $M\cong S_\Co$ and $M^{\perp\lkt} = \delta^{\perp T_\En}\cong T_\Co$;
3. $S_\Co = M$ and $H = h$, as sublattices and as classes of $\lkt$: the Coble @{term:def:invariant_coinvariant_lattices/invariant-lattice} is the Enriques one plus the line $\ZZ\alpha$;
4. the map $g$ exchanging $e_0$ and $e_1$ and fixing $e_2,\dots,e_{21}$ is an integral @{term:def:endomorphism-monoid/involution} of $\lkt$ with
$$
g(S_\Co) = M,\qquad g(T_\Co) = M^{\perp\lkt},\qquad g(H) = h,\qquad g(\alpha) = -\delta,
$$
fixing the slot $U(2) = \Delta(U_2,U_3)$ pointwise and commuting with $I_{\mathrm{dP}}$, $I_\En$, $J_\Co$ and $J_{\mathrm{dP}}$.
:::

::: {.proof proves="prop:coble-enriques-ambient-isometry"}

The integral coordinates are given in `computations/reports/coble_a21-ambient-extension.py`.

*The embeddings.* The @{term:def:saturation/primitive-sublattices} $S_\Co,S_\En,T_\Co,T_\En,M,M^{\perp\lkt}$ have @{term:def:rank-of-free-module/ranks} $11,10,11,12,11,11$, determinants $2^{11},-2^{10},-2^{11},2^{10},2^{11},-2^{11}$, and @{term:def:signature/signatures} $(1,10),(1,9),(2,9),(2,10),(1,10),(2,9)$. In the displayed coordinates $S_\Co=M$ and $H=h$, giving part 3. The labelled classes have the stated squares, pairings and primitivity.

*The isometry.* The matrix of $g$ exchanges $e_0,e_1$ and fixes the other standard @{term:def:based-module} vectors. It @{term:def:group-orbit/preserves} their pairings, has determinant $-1$ and satisfies $g^2=\id$. Its four labelled @{term:def:codomain-of-a-map/images} are those of part 4, and $g(S_\Co)=M$, $g(T_\Co)=M^{\perp\lkt}$. Commutation with the four @{term:def:endomorphism-monoid/involutions} follows on this @{term:def:based-module}.

*The glue.* Both inclusions $S_\Co\oplus T_\Co\subset\lkt$ and $M\oplus M^{\perp\lkt}\subset\lkt$ have @{term:def:index} $2^{11}$. Their gluing subgroups are the graphs of $\gamma_\Co$ and $\gamma_M$, of order $2048$. Since $g$ maps the ambient integral @{term:def:lattice/lattices}, its restrictions $\psi,\varphi$ satisfy $\bar\varphi\gamma_\Co=\gamma_M\bar\psi$, the criterion of @thm:automorphism-lifting-criterion.

*Discriminant surjectivity.* Both $S_\Co$ and $T_\Co$ are @{term:def:definiteness/indefinite}, @{term:def:even-lattice/even} and $2$-elementary, so their @{term:def:discriminant-rep/discriminant-representations} are surjective by @thm:two-elementary-surjectivity.
:::

::: {.remark #rmk:scope-of-object title="Lattice labels and chambers"}

In the abstract AEGS marking, part 3 identifies the @{term:def:numerical-polarization/polarization} and the @{term:def:primitive-embedding/primitive} @{term:def:lattice/lattice} embeddings, and part 4 gives the sign change on the root. The labelled extension to the geometric one-node member is @thm:reflected-pair-integral-gluing, including the reflected rank-three del Pezzo @{term:def:invariant_coinvariant_lattices/invariant-lattice} and the full integral glue.

The @{term:def:lattice/lattice} labels do not determine the member's effective chamber (@thm:chamber-clause-fails). The multi-node strata also have different del Pezzo invariant @{term:def:rank-of-free-module/ranks}: $\rank S_{\mathrm{dP}}=k+2$ (@prop:tuple-of-the-construction(5)), so one-node and two-node tuples are not conjugate (@prop:node-count-invariant). The @{term:def:saturation} identity for $k\ge2$ remains @prop:del-pezzo-saturation-higher-k. Both marked gluing anti-isometries are @{term:def:congruence-group/block-compatible} by @prop:coble-block-compatibility.

@{term:def:transport-and-monodromy/initial-parallel-transport} identifies the Coble labels on the one-node locus (@thm:a21-labels). The [comparison]{.other-sense} with the reflected Enriques labels is @thm:reflected-pair-integral-gluing; at the split-fibre member the full chamber-preserving @{term:def:codomain-of-a-map/image} is proper (@thm:chamber-subscript-image).
:::

## The rank of the del Pezzo slot

::: {.proposition #prop:del-pezzo-placement title="The del Pezzo slot under the lattice hypotheses"}

Let $\psi$ be an @{term:def:endomorphism-monoid/involution} of $\lkt$ whose @{term:def:invariant_coinvariant_lattices/invariant-lattice} is $\sdp\cong U(2)$, let $H\in\sdp$ with $H^2 = 4$, and suppose that $\psi$ @{term:def:commutative-diagram/commutes} with $I_\Co$ — equivalently, that it @{term:def:group-orbit/preserves} $S_\Co$.
Then $H = a+b$ for a @{term:def:definiteness/hyperbolic} @{term:def:based-module} $a,b$ of $\sdp$, and the @{term:def:descent-class/isotropic-classes} $a'\in\sdp$ with $a'\cdot H = 2$ are exactly $a$ and $b$.
Put $A \definedas S_\Co\cap\sdp$ and $B \definedas S_\Co\cap\sdp^{\perp\lkt}$. Then $S_\Co\otimes\QQ = A_\QQ\oplus B_\QQ$ and $2S_\Co\subseteq A\oplus B\subseteq S_\Co$, so $A\oplus B$ has @{term:def:index} a power of $2$ in $S_\Co$.
$A$ is @{term:def:saturation/primitive} in $S_\Co$ and contains $H$, so $\rank_\ZZ A\in\{1,2\}$; @{term:def:rank-of-free-module/rank} $1$ forces $A = \ZZ H$, and @{term:def:rank-of-free-module/rank} $2$ occurs exactly when $\sdp\subseteq S_\Co$, in which case $[S_\Co:\sdp\oplus B]$ is a power of $2$ and equals $1$ for the candidate of @prop:coble-cover-marking.
:::

::: {.proof proves="prop:del-pezzo-placement"}

In a @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} $a,b$ of $U(2)$ write $H = pa+qb$; since $H^2 = 4$ forces $4pq = 4$, one has $(p,q) = (1,1)$ or $(-1,-1)$ and $H = \pm(a+b)$, and replacing $(a,b)$ by $(-a,-b)$ gives $H = a+b$.
For an @{term:def:isotropic-subspace/isotropic} $a' = \lambda a+\mu b$ one has $(a')^2 = 4\lambda\mu = 0$ and $a'\cdot H = 2(\lambda+\mu)$, so $a'\cdot H = 2$ forces $\lambda\mu = 0$ and $\lambda+\mu = 1$, that is $(\lambda,\mu) = (1,0)$ or $(0,1)$: exactly two solutions, $a$ and $b$, with sum $H$.
Two @{term:def:endomorphism-monoid/involutions} commute exactly when each @{term:def:group-orbit/preserves} the other's eigenspaces, so $\psi(S_\Co) = S_\Co$. For $x\in S_\Co$ both $x+\psi x$ and $x-\psi x$ then lie in $S_\Co$, the first fixed by $\psi$ and the second negated by it, so they lie in $A$ and in $B$; hence $2S_\Co\subseteq A\oplus B$, and the @{term:def:index} divides $2^{11}$.
Over $\QQ$ the $(\pm1)$-eigenspaces of $\psi$ meet $S_\Co\otimes\QQ$ in $A_\QQ$ and $B_\QQ$, which therefore span it.
$A$ is @{term:def:saturation/primitive} in $S_\Co$: if $nx\in A$ with $x\in S_\Co$ and $n\neq0$, then $x\in\sdp$ because $\sdp$ is @{term:def:saturation/primitive} in $\lkt$, and so $x\in A$. It contains $H$, which is @{term:def:saturation/primitive} in $S_\Co$ since $H/2\notin S_\Co$; a @{term:def:saturation/primitive} rank-one sublattice of $S_\Co$ containing a @{term:def:saturation/primitive-vector} is its span, so @{term:def:rank-of-free-module/rank} $1$ gives $A = \ZZ H$. If $\sdp\subseteq S_\Co$ then $B = \sdp^{\perp S_\Co}$, and $\det\sdp\cdot\det B = [S_\Co:\sdp\oplus B]^2\det S_\Co$; for the candidate the three values are $-4$, $-512$ and $2048$, giving @{term:def:index} $1$.
:::

::: {.lemma #lem:rank-two-slot-unique title="The rank-two del Pezzo slot is unique"}

In @prop:coble-cover-marking let $N'\subseteq S_\Co$ be a sublattice isometric to $U(2)$ that contains $H$.
Then $N' = \langle f^*F_1, f^*F_2\rangle$.
Hence an @{term:def:endomorphism-monoid/involution} $\psi$ as in @prop:del-pezzo-placement with $\sdp\subseteq S_\Co$ is the isometry $\phi$ of @prop:coble-cover-marking.
:::

::: {.proof proves="lem:rank-two-slot-unique"}

By @prop:del-pezzo-placement, $N'$ has a @{term:def:definiteness/hyperbolic} @{term:def:based-module} $a,b$ with $a+b = H$, so $a$ and $b$ are @{term:def:descent-class/isotropic-classes} of $S_\Co$ with $a\cdot H = b\cdot H = 2$.
The map $a\mapsto y\definedas 2a-H$ is a bijection from the @{term:def:isotropic-subspace/isotropic} $a\in S_\Co$ with $a\cdot H = 2$ onto the $y\in H^{\perp S_\Co}$ with $y^2 = -4$ and $y\equiv H\pmod{2S_\Co}$.
Indeed $(2a-H)^2 = 4a^2-4a\cdot H+H^2 = -4$ and $(2a-H)\cdot H = 0$; conversely, for such a $y$ the class $a = (y+H)/2$ lies in $S_\Co$ by the congruence, $(y+H)^2 = y^2+H^2 = 0$ and $(y+H)\cdot H = H^2 = 4$.

Transport the count along the isometry $\psi\colon S_\Co\iso M$ of the proof of @prop:coble-enriques-polarized-match, which sends $H$ to $h = e+f$ and $H^{\perp S_\Co}$ to $\ZZ(e-f)\oplus E_8(2)\oplus\ZZ\delta$.
A vector $c(e-f)+v+d\delta$ there has square $-4c^2+v^2-2d^2$ with $v^2\in 4\ZZ_{\le0}$, so the vectors of square $-4$ are the $2$ vectors $\pm(e-f)$ and the $240$ vectors $v\in E_8(2)$ with $v^2 = -4$, which are the roots of $E_8$; there are $242$ in all.
Of these, $\pm(e-f)-(e+f)\in\set{-2f,-2e}$ lies in $2M$, and $v-(e+f)$ does not, because its coefficient of $e$ is [odd]{.other-sense}.
So the solutions are $a = (\pm(e-f)+h)/2\in\set{e,f}$, whose preimages under $\psi$ are $f^*F_1$ and $f^*F_2$.
Therefore $\set{a,b} = \set{f^*F_1,f^*F_2}$ and $N' = \langle a,b\rangle = \langle f^*F_1,f^*F_2\rangle$.

An @{term:def:endomorphism-monoid/involution} of $\lkt$ is $-\id$ on the @{term:def:orthogonal-complement/orthogonal-complement} of its @{term:def:invariant_coinvariant_lattices/invariant-lattice}, so it is determined by that @{term:def:lattice/lattice}; with @{term:def:invariant_coinvariant_lattices/invariant-lattice} $\langle f^*F_1,f^*F_2\rangle$ it is $\phi$.
:::

::: {.proposition #prop:rank-one-slot title="The rank-one del Pezzo slot"}

Let $S_\Co\injects\lkt$ be the @{term:def:primitive-embedding} of @prop:coble-invariant-lattice, with complement $T_\Co = S_\Co^{\perp\lkt}$ and gluing anti-isometry $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}(-1)$ (@prop:theta-co-exists), and let $H\in S_\Co$ be the degree-$4$ class of @prop:coble-cover-marking — the generator of $S_\Co\cap\sdp$ when that intersection has @{term:def:rank-of-free-module/rank} $1$ (@prop:del-pezzo-placement).
Then:
1. the values $x\cdot H$ for $x\in S_\Co$ generate $2\bZ$, and $\varphi(x)\definedas -x+\tfrac12(x\cdot H)H$ is an integral isometry of $S_\Co$ with $\varphi^2 = \id$, $\varphi(H) = H$, $\varphi = -\id$ on $H^{\perp S_\Co}$ and fixed @{term:def:lattice/lattice} exactly $\ZZ H$; the eigenspaces $\ZZ H$ and $H^{\perp S_\Co}$ nevertheless span only an index-$2$ sublattice of $S_\Co$;
2. $q_{T_\Co}\qty{\gamma_\Co(\overline{H/2})} = -1$, and every class of $A_{T_\Co,q}$ of [odd]{.other-sense} value contains a vector of $T_\Co^{\#}$ of square $-1$; there are $496$ such classes among the $2048$;
3. hence there is $t\in T_\Co^{\#}$ with $t^2 = -1$ and class $\gamma_\Co(\overline{H/2})$, and $b\definedas\tfrac12H+t$ lies in $\lkt$, is @{term:def:isotropic-subspace/isotropic}, satisfies $b\cdot H = 2$, and is @{term:def:orthogonal-complement/orthogonal} to $H^{\perp S_\Co}$;
4. the @{term:def:endomorphism-monoid/involution} $J$ of $\lkt$ with $(+1)$-eigenspace $\langle H,b\rangle$ is integral, fixes $H$, @{term:def:commutative-diagram/commutes} with $I_\Co$, has @{term:def:invariant_coinvariant_lattices/invariant-lattice} $\langle H,b\rangle\cong U(2) = \sdp$ meeting $S_\Co$ in $\ZZ H$, is conjugate to $I_{\mathrm{dP}}$ of [@AEGS25, Def. 2.3, printed p. 586] in $\Orth(\lkt)$, and is nonsymplectic for every action of it on a @{term:def:k3-surface/k3-surface} — so the product $I_\Co J$ is symplectic, both factors acting by $-1$ on the holomorphic $2$-form.
:::

::: {.proof proves="prop:rank-one-slot"}

Write $\overline{x}$ for the class in $A_{L,q}$ of $x\in L^{\#}$; by @def:discriminant $q_L(\overline{x}) = x^2$ modulo $2\bZ$.
(1) In the @{term:def:based-module} $e_0 = f^*H$, $e_i = f^*E_i$ of @prop:coble-invariant-lattice one has $H\cdot e_0 = 12$, $H\cdot e_i = 4$ for $1\le i\le 8$ and $H\cdot e_9 = H\cdot e_{10} = 2$, so those values generate $2\bZ$; and $H/2\notin S_\Co$ because $(H/2)^2 = 1$ is [odd]{.other-sense} while $S_\Co$ is @{term:def:even-lattice/even}. Hence $\varphi$ is integral, and it is $(-\id)\circ s_H$ with $s_H$ the @{term:def:reflection-in-a-vector/reflection} in $H$, an integral isometry because $2(x\cdot H)/H^2 = (x\cdot H)/2\in\bZ$ for $x\in S_\Co$; the scalar $-\id$ @{term:def:commutative-diagram/commutes} with $s_H$, so $\varphi^2 = s_H^2 = \id$. Moreover $\varphi(H) = -H+2H = H$, and $\varphi(x) = -x$ for $x\in H^{\perp S_\Co}$; conversely $\varphi(x) = x$ forces $2x = \tfrac12(x\cdot H)H$, that is $x\in\bQ H$, and then $x\in\ZZ H$ because $H$ is @{term:def:saturation/primitive} in $S_\Co$. Finally $H^2\det(H^{\perp S_\Co}) = 4\cdot 2^{11} = 4\det S_\Co$, so $\ZZ H+(H^{\perp S_\Co})$ has @{term:def:index} $2$ in $S_\Co$, and $2S_\Co$ lies in it by the argument with $x\pm\varphi x$ of @prop:del-pezzo-placement, so the @{term:def:index} is exactly $2$.
(2) By @prop:tco-split-maximal $T_\Co = B(2)$ with $B = U\oplus U\oplus\latI_{0,7}$, so $T_\Co\cong U(2)\perp U(2)\perp\generators{-2}^{\oplus7}$ and every pairing in $T_\Co$ lies in $2\ZZ$. Hence $\tfrac12T_\Co\subseteq T_\Co^{\#}$, and $\cardinality{A_{T_\Co}} = 2^{11} = [\tfrac12T_\Co:T_\Co]$ by @prop:twisted-unimodular-discriminant, so $T_\Co^{\#} = \tfrac12T_\Co$ and every class of $A_{T_\Co}$ is the class of some $\tfrac12\tau$ with $\tau\in T_\Co$. Replacing $\tau$ by $\tau+2\lambda$ adds $\lambda\in T_\Co$ to $\tfrac12\tau$ and leaves the class alone, while $\qty{\tfrac12\tau+\lambda}^2 = \tfrac14\tau^2+\tau\cdot\lambda+\lambda^2$.
Take $\tau = \sum_ic_ie_i$ with $c_i\in\set{0,1}$, in the @{term:def:based-module} $e_0,e_1$ of the first $U(2)$, $e_2,e_3$ of the second, and $e_4,\ldots,e_{10}$ the @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module} vectors of square $-2$. Two cases cover every class of [odd]{.other-sense} value. If $c_i = 1$ for some $i\le3$, say $c_0 = 1$, then $\tfrac12\tau\cdot e_1 = c_0 = 1$, so $\tfrac12\tau+p e_1$ has square $\tfrac14\tau^2+2p$, which is $-1$ for $p = -\tfrac12\qty{1+\tfrac14\tau^2}\in\bZ$ because $\tfrac14\tau^2$ is [odd]{.other-sense}; and $(c_1,e_0)$, $(c_2,e_3)$, $(c_3,e_2)$ do the same for the other three coordinates. If $c_0 = c_1 = c_2 = c_3 = 0$ then $\tfrac14\tau^2 = -\tfrac12k$, where $k$ is the number of $j$ with $c_{4+j} = 1$, and that is [odd]{.other-sense} exactly for $k = 2$ and $k = 6$: for $k = 2$ the square is already $-1$, and for $k = 6$ one has $\tfrac12\tau\cdot(e_0+e_1+e_j) = 0$ and $(e_0+e_1+e_j)^2 = 2$ for any $j$ with $c_{4+j} = 0$, so $\tfrac12\tau+e_0+e_1+e_j$ has square $-3+2 = -1$. So every class of [odd]{.other-sense} value contains a vector of square $-1$. Since $\gamma_\Co$ is an anti-isometry, $q_{T_\Co}\qty{\gamma_\Co(\overline{H/2})} = -q_{S_\Co}(\overline{H/2}) = -\tfrac14H^2 = -1$, which is [odd]{.other-sense}, so for every gluing anti-isometry $\gamma_\Co$ the class $\gamma_\Co(\overline{H/2})$ is one of the $496$ classes with $q = 1$ (@prop:coble-q-fibers).
(3) $t\perp S_\Co$ because $t\in T_\Co\otimes\bQ = (S_\Co\otimes\bQ)^{\perp}$, so $b\in(S_\Co\perp T_\Co)^{\#}$, with class $(\overline{H/2},\bar t)$ in the gluing subgroup; that subgroup is the graph of $\gamma_\Co$, so $b$ lies in the @{term:def:overlattice} it cuts out, which is $\lkt$ (@cor:lifting-unimodular). There $b^2 = \tfrac14H^2+t^2 = 1-1 = 0$, $b\cdot H = \tfrac12H^2 = 2$, and $b\perp H^{\perp S_\Co}$ because both summands are.
(4) Put $J(x)\definedas (x\cdot H)b+(x\cdot b)H-2(x\cdot b)b-x$; the Gram matrix of $H,b$ in that @{term:def:based-module} is $\begin{pmatrix}4&2\\2&0\end{pmatrix}$ with inverse $\begin{pmatrix}0&\tfrac12\\\tfrac12&-1\end{pmatrix}$, so $J$ is twice the projection onto $\langle H,b\rangle_{\bQ}$ minus the identity, and it is an integral combination of $H$, $b$ and $x$ for $x\in\lkt$. Hence $J$ is an isometry of $\lkt$ with $J^2 = \id$; it fixes $H$ and $b$ and negates the @{term:def:orthogonal-complement/orthogonal-complement} of $\langle H,b\rangle$, so its $(+1)$-eigenspace is $\langle H,b\rangle_{\bQ}\cap\lkt$, which is $\langle H,b\rangle$: if $mH+nb = 2y$ with $y\in\lkt$ then $2m+n = (mH+nb)\cdot e_9$ is [even]{.other-sense}, so $n$ is [even]{.other-sense}, and then $mH = 2y-nb$ forces $m$ [even]{.other-sense} because $H$ is @{term:def:saturation/primitive} in $\lkt$. The Gram matrix has determinant $-4$ and is @{term:def:even-lattice/even}, so $\langle H,b\rangle\cong U(2) = \sdp$; and $S_\Co\cap\langle H,b\rangle = \ZZ H$, since $(b+mH)\cdot H = 2+4m\neq0$ for every $m$. For commutation, $I_\Co$ is $+\id$ on $S_\Co$ and $-\id$ on $T_\Co$, so $I_\Co(t) = -t$ and $I_\Co(b) = \tfrac12H-t = H-b$, which @{term:def:group-orbit/preserves} $\langle H,b\rangle$, and an @{term:def:endomorphism-monoid/involution} is determined by its $(+1)$-eigenspace. The coinvariant @{term:def:lattice/lattice} $\langle H,b\rangle^{\perp\lkt}$ is @{term:def:even-lattice/even} of @{term:def:rank-of-free-module/rank} $20$ and @{term:def:signature} $(2,18)$, and its discriminant form is that of $U(2)$ up to sign — of order $4$, with integral values — so it is $2$-elementary with $a = 2$ and $\delta = 0$; $T_{\mathrm{dP}} = \Delta^-(U)\perp U\perp E_8^2\cong U(2)\perp U\perp E_8^2$ has the same invariants, so the two are isometric by @thm:two-elementary-classification. An isometry $\sdp\iso\langle H,b\rangle$ then extends to an isometry of $\lkt$: after fixing any isometry of the two complements, the remaining mismatch is an element of $\Orth\qty{A_{\langle H,b\rangle^{\perp}}}$, which @thm:two-elementary-surjectivity realises by an isometry of $\langle H,b\rangle^{\perp}$, and the compatible pair extends by @cor:lifting-unimodular. So $J$ is conjugate to $I_{\mathrm{dP}}$ in $\Orth(\lkt)$, and its @{term:def:group-orbit/orbit} is that of the @{term:def:endomorphism-monoid/involution} of [@AEGS25, Lem. 3.11, printed pp. 594--595]. Finally, a symplectic @{term:def:endomorphism-monoid/involution} fixes the holomorphic $2$-form, whose real and imaginary parts span a @{term:def:definiteness/positive-definite} $2$-plane inside the $(+1)$-eigenspace, and $U(2)$ has @{term:def:signature} $(1,1)$, which contains no @{term:def:definiteness/positive-definite} $2$-plane.
:::

::: {.proposition #prop:no-rank-one-automorphism title="A rank-one del Pezzo slot is induced by no automorphism"}

Let $\widetilde X$ be a @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surface} over $\CC$, let $\iota$ be a nonsymplectic @{term:def:endomorphism-monoid/involution} of it with @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S \definedas H^2(\widetilde X,\bZ)^{\iota}$, and let $\iota'$ be an @{term:def:endomorphism-monoid/involution} commuting with $\iota$ whose @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S'$ is isometric to $U(2)$.
Let $H\in S\cap S'$ with $H^2 = 4$, suppose $\rank(S\cap S') = 1$, and let $\alpha\in S$ be effective with $\alpha^2 = -2$ and $H\cdot\alpha = 0$.
Then $\iota'(\alpha) = -\alpha$, and no automorphism of $\widetilde X$ induces $\iota'$.
:::

::: {.proof proves="prop:no-rank-one-automorphism"}

$S$ is @{term:def:even-bilinear-form/even} because $H^2(\widetilde X,\bZ)$ is, and it has @{term:def:signature} $(1,\cdot)$: $\iota$ is nonsymplectic, so it acts as $-\id$ on $H^{2,0}\oplus H^{0,2}$, and a Kähler class can be averaged over $\set{\id,\iota}$ to an invariant one.
Hence $H$, of positive square, spans a @{term:def:maximal-positive-definite-subspace}, and $H^{\perp S}$ is @{term:def:definiteness/negative-definite}, the @{term:def:orthogonal-complement/orthogonal-complement} of a non-isotropic vector being @{term:def:polarization/nondegenerate}.
$\iota'$ @{term:def:commutative-diagram/commutes} with $\iota$, so it @{term:def:group-orbit/preserves} $S$, and $A \definedas S\cap S'$ is the fixed @{term:def:lattice/lattice} of $\iota'$ in $S$; it is @{term:def:saturation/saturated} in $S$ because both factors are @{term:def:saturation/saturated} in $H^2(\widetilde X,\bZ)$.
By hypothesis $\rank A = 1$ and $H\in A$, so $A = \ZZ H$: $H$ is @{term:def:saturation/primitive} in $S$, since $H/2\in S$ would give $(H/2)^2 = 1$, [odd]{.other-sense} in an @{term:def:even-lattice}.
Therefore $\iota'$ is $+\id$ on $\ZZ H$ and $-\id$ on $H^{\perp S}$, which is its $(-1)$-eigenspace in $S$.
The class $\alpha$ lies in $S$ and $\alpha\cdot H = 0$, so $\alpha\in H^{\perp S}$ and $\iota'(\alpha) = -\alpha$.
If $g\in\Aut(\widetilde X)$ had $g^* = \iota'$, then $g_*\alpha = (g^*)^{-1}\alpha = -\alpha$ would be the class of the effective divisor $g(D)$, for any effective divisor $D$ of class $\alpha$.
But $\alpha\cdot A_0>0$ for an @{term:def:ample-line-bundle/ample-class} $A_0$, since $\alpha\neq0$ is effective and $\widetilde X$ is @{term:def:projective-variety/projective}, whereas $(-\alpha)\cdot A_0<0$. Contradiction.
:::

## The discriminant blocks

::: {.definition #def:congruence-group title="The congruence group and block-compatibility" defines="$P$; congruence group; gamma-cong-co-2|$\Gamma^{\mathrm{cong}}_{\Co,2}$; block-compatible"}

Let
$$
P \definedas \Orth(q_{U(2)})\times\Orth(q_{E_8(2)}) \leq \Orth(A_{T_\Co}, q_{T_\Co}),
$$
made a subgroup of $\Orth(A_{T_\Co},q_{T_\Co})$ by the identity on $\ZZ\tfrac12\zeta$, which every isometry of $q_{T_\Co}$ fixes (@prop:coble-discriminant-group).
The @{term:def:congruence-group/congruence-group} is $\Gamma^{\mathrm{cong}}_{\Co,2}\definedas\rho_{T_\Co}^{-1}(P)\leq\Orth(T_\Co)$.
The gluing $\gamma$ of @prop:gamma-en-two-gluing, respectively $\gamma_\Co$ of @prop:theta-co-exists, is @{term:def:congruence-group/block-compatible} if it maps the $U(2)$ block $A_{U(2)}$ of its @{term:def:codomain-of-a-map/source} onto the $U(2)$ block $A_{U(2)}$ of $A_{T_\Co}$.
:::

::: {.lemma #lem:coble-discriminant-blocks title="The $U(2)$ block of the Coble discriminant forms"}

Let $A^0 = A_{U(2)}\perp A_{E_8(2)}$, of order $1024$, with the @{term:def:discquad} $q$ of $U(2)\oplus E_8(2)$ or of its negative.
Let $A$ be either $A^0$ or a @{term:def:polarization/nondegenerate} finite quadratic form $\ZZ k\perp A^0$ with $k$ of order $2$; these are the shapes of $A_{S_\En}$, and of $A_{S_\Co}$ with $k = [K/2]$ and $A_{T_\Co}$ with $k = [\zeta/2]$.
Then:

1. the only $\Orth(q_{E_8(2)})$-invariant subgroups of $A_{E_8(2)}$ are $0$ and $A_{E_8(2)}$, and $A_{U(2)}$ is the only subgroup of $A^0$ of order $4$ invariant under $\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$;
2. the @{term:def:group-orbit/orbits} of $\Orth(q_{A^0})$ on $A^0$ are $\set{0}$, the $527$ nonzero classes with $q = 0$, and the $496$ classes with $q = 1$;
3. if $A = \ZZ k\perp A^0$, every isometry of $q_A$ fixes $k$, restriction to $A^0$ is an @{term:def:isomorphism-of-objects/isomorphism} $\Orth(q_A)\iso\Orth(q_{A^0})$, and the @{term:def:group-orbit/orbits} of $\Orth(q_A)$ on $A$ are the @{term:def:group-orbit/orbits} of (2) and their translates by $k$, of sizes $1, 1, 527, 527, 496, 496$;
4. $\Stab_{\Orth(q_A)}\qty{A_{U(2)}} = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$, and some $g\in\Orth(q_A)$ has $g(A_{U(2)})\neq A_{U(2)}$; so if an anti-isometry $\gamma$ with @{term:def:codomain-of-a-map/source} $A$ is @{term:def:congruence-group/block-compatible}, then $\gamma\circ g$ is not;
5. if $A'$ is a second form of the shapes above with the same two summands $A_{U(2)}$, $A_{E_8(2)}$ — as $A_{S_\En}$ and $A_{T_\En}$ are — then there is an anti-isometry $A\too A'$ with $\gamma(A_{U(2)}) = A_{U(2)}$, and one without that property.
:::

::: {.proof proves="lem:coble-discriminant-blocks"}

Write $H = A_{U(2)}$ and $E = A_{E_8(2)} = E_8/2E_8$.
On $A^0$ the form $q$ takes values in $\ZZ/2\ZZ$, so $(A^0,q)$ is a quadratic space over $\bF_2$; its bilinear form is @{term:def:polarization/nondegenerate} because $A^0$ is an @{term:def:orthogonal-sum/orthogonal} summand of a @{term:def:polarization/nondegenerate} discriminant form, so Witt's extension theorem applies to it and to $E$.
On $H$ the three nonzero classes $[e'/2]$, $[f'/2]$ and $[(e'+f')/2]$, for a standard @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} (@def:based-module) $e',f'$ of $U(2)$ with $e'\cdot f' = 2$, have the values $q = \tfrac14(e')^2 = 0$, $\tfrac14(f')^2 = 0$ and $\tfrac14(e'+f')^2 = 1$; on $E$ the $120$ classes of value $1$ are the @{term:def:codomain-of-a-map/images} of the $240$ roots of $E_8$, and the other $135$ nonzero classes have value $0$.

(1) Let $W\leq E$ be a nonzero $\Orth(q_E)$-invariant subgroup and $x\in W$ nonzero. By Witt's extension theorem $\Orth(q_E)$ is transitive on the nonzero classes of each value of $q$, so $W$ contains every nonzero class of value $q(x)$. If $q(x) = 1$, these are the @{term:def:codomain-of-a-map/images} of the roots, which span $E$. If $q(x) = 0$, then $W$ has at least $136 > 128 = \tfrac12\abs{E}$ elements. In both cases $W = E$.
Let $W\leq A^0$ be a subgroup of order $4$ invariant under $\Orth(q_H)\times\Orth(q_E)$. Its projection to $E$ along $H$ is $\Orth(q_E)$-invariant of order at most $4 < 256$, hence $0$. So $W\leq H$, and $W = H$.

(2) For $h\in H$ and $e\in E$ one has $q(h+e) = q(h)+q(e)$. So $3\cdot136+1\cdot120 = 528$ classes of $A^0$ have value $0$, the zero class included, and $3\cdot120+1\cdot136 = 496$ have value $1$. By Witt's extension theorem the nonzero classes of one value form one @{term:def:group-orbit/orbit}.

(3) Since $k\perp A^0$ and $b_A$ is @{term:def:polarization/nondegenerate}, $b(k,k) = \tfrac12$. For $x = \epsilon k+a$ with $a\in A^0$ one has $b(a,a)\equiv q(a)\equiv0\pmod 1$, so $b(x,x) = \tfrac\epsilon2 = b(x,k)$. If $c\in A$ also satisfies $b(x,x) = b(x,c)$ for every $x$, then $c-k$ is @{term:def:orthogonal-complement/orthogonal} to $A$, so $c = k$. An isometry @{term:def:group-orbit/preserves} $b$, so it fixes $k$ and @{term:def:group-orbit/preserves} $k^\perp = A^0$; conversely every isometry of $q_{A^0}$ extends by $k\mapsto k$. The @{term:def:group-orbit/orbits} follow from (2), because $q(k+a) = q(k)+q(a)$.

(4) An isometry that @{term:def:group-orbit/preserves} $H$ fixes $k$ by (3) when $A = \ZZ k\perp A^0$, so it @{term:def:group-orbit/preserves} $A^0$ and hence $H^\perp\intersect A^0 = E$; this gives the @{term:def:group-orbit/stabilizer}. The class of value $1$ in $H$ and the @{term:def:codomain-of-a-map/image} $r\in E$ of a root lie in one @{term:def:group-orbit/orbit} by (2) and (3), so some $g$ maps the first to $r\notin H$, and $g(H)\neq H$. If $\gamma(H) = H$, then $\gamma(g(H))\neq\gamma(H) = H$.

(5) The map that is the identity on each of the two summands is an isometry $A\too A'$ carrying $H$ to $H$, and both $q_A$ and $q_{A'}$ take values in $\tfrac12\ZZ/\ZZ$, where $q = -q$; so that map is an anti-isometry, and composing it with the $g$ of (4) gives one that moves the block.
:::

::: {.proposition #prop:coble-block-compatibility title="Both marked gluings are block-compatible"}

The gluing anti-isometries $\gamma$ of @prop:gamma-en-two-gluing and $\gamma_\Co$ of @prop:theta-co-exists are @{term:def:congruence-group/block-compatible} in the sense of @def:congruence-group.
Precisely, in the model of @prop:coble-enriques-ambient-isometry with
$$
S_\En = \Delta(U_2,U_3)\oplus\Delta(E_{8,1},E_{8,2}),\quad S_\Co = S_\En\oplus\ZZ\alpha,
$$
$$
T_\En = U_1\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2}),\quad T_\Co = \langle\zeta\rangle\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2}),
$$
where $\zeta = e_0+e_1$ has $\zeta^2 = 2$:

1. each of $\gamma\colon A_{S_\En}\iso A_{T_\En}$ and $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}$ carries the $U(2)$ block of its @{term:def:codomain-of-a-map/source} onto the $U(2)$ block $\Delta^-(U_2,U_3)$ of its @{term:def:codomain-of-a-map/target}, and the $E_8(2)$ block onto the $E_8(2)$ block $\Delta^-(E_{8,1},E_{8,2})$ of its @{term:def:codomain-of-a-map/target};
2. the restriction to the two blocks is a bijection there: every one of the $1024$ classes of the two blocks has exactly one @{term:def:codomain-of-a-map/image}, and the eight generators of the $E_8(2)$ block are carried to eight distinct classes of the @{term:def:codomain-of-a-map/target} block;
3. $\gamma_\Co$ carries the remaining square-$2$ direction $[\alpha/2]$ to $[\zeta/2]$, which is $[\overline{K_S/2}]\mapsto[\bar\zeta/2]$ of @lem:coble-discriminant-blocks(3) under $\alpha = -f^*K_S$.
:::

::: {.proof proves="prop:coble-block-compatibility"}

The block @{term:def:codomain-of-a-map/images} are computed in `computations/reports/coble_a21-ambient-extension.py`, part 6.

*The gluing graph.* Let $x\in S^*$ represent a class of $A_S$ and $y\in T^*$ a class of $A_T$, with $S,T$ one of the two complementary pairs. By Nikulin's gluing theorem (@thm:nikulin-gluing) the class $\gamma(x)$ is the unique class of $A_T$ [represented]{.other-sense} by a $y$ with $x+y\in\lkt$; in the standard @{term:def:based-module} of $\lkt$ used by @prop:coble-enriques-ambient-isometry that membership is the integrality of the coordinate vector $x+y$. So the search over the @{term:def:codomain-of-a-map/target} block — four classes for $U(2)$, $256$ for $E_8(2)$, built as the classes of $u/2$ for $u$ running over the block vectors — is exhaustive. That each representative $u/2$ is a @{term:def:lattice-discriminant-class} is checked by the pairing test $u\cdot S\subseteq 2\ZZ$; the classes are the ones of @lem:coble-discriminant-blocks, the $U(2)$ block being the del Pezzo slot and the $E_8(2)$ block being $\Delta(E_{8,1},E_{8,2})$.

*The Coble side.* The three nonzero classes of the $U(2)$ block of $A_{S_\Co}$ land on the three nonzero classes of the $U(2)$ block of $A_{T_\Co}$; the eight generators of the $E_8(2)$ block land on the classes of the eight @{term:def:codomain-of-a-map/target} block generators, one each; all $255$ nonzero classes of the block have exactly one @{term:def:codomain-of-a-map/image} inside it; and $[\alpha/2]$ lands on $[\zeta/2]$. Hence $\gamma_\Co(A_{U(2)}) = A_{U(2)}$ and $\gamma_\Co$ @{term:def:group-orbit/preserves} the $E_8(2)$ block.

*The Enriques side.* The same three statements hold with $A_{S_\En}$ and $A_{T_\En}$ in place of $A_{S_\Co}$ and $A_{T_\Co}$, so $\gamma(A_{U(2)}) = A_{U(2)}$ as well.
:::

## The sign involution in coordinates

::: {.theorem #thm:theta-co-coordinates title="The sign involution of the Coble embedding in coordinates"}

In the model $\lkt = U^3\oplus E_8^2$ of @prop:coble-enriques-ambient-isometry, with standard @{term:def:based-module} $e_0,\dots,e_{21}$ and blocks
$$
U_1 = \generators{e_0,e_1},\quad U_2 = \generators{e_2,e_3},\quad U_3 = \generators{e_4,e_5},\quad
E_{8,1} = \generators{e_6,\dots,e_{13}},\quad E_{8,2} = \generators{e_{14},\dots,e_{21}},
$$
let $I_\En$ be the @{term:def:enriques-surface/enriques-involution} of [@AEGS25, Def. 2.3, printed p. 586], let $\alpha = e_0-e_1$, and let $w = s_\alpha$ be the @{term:def:reflection-in-a-vector/reflection} in $\alpha$, so that $J_\Co \definedas w\,I_\En$ is the @{term:def:endomorphism-monoid/involution} of @prop:coble-enriques-ambient-isometry with @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_\Co = \ker(J_\Co-\id)$.
Then the sign @{term:def:endomorphism-monoid/involution} $\theta_\Co$ of @prop:theta-co-exists is, in this marking,
$$
\theta_\Co = -J_\Co = -w\,I_\En .
$$
On the standard @{term:def:based-module} it is the signed permutation
$$
\theta_\Co(e_0) = e_1,\quad \theta_\Co(e_1) = e_0,\quad
\theta_\Co(e_2) = -e_4,\quad \theta_\Co(e_4) = -e_2,\quad
\theta_\Co(e_3) = -e_5,\quad \theta_\Co(e_5) = -e_3,
$$
$$
\theta_\Co(e_{6+k}) = -e_{14+k},\qquad \theta_\Co(e_{14+k}) = -e_{6+k},
\qquad k = 0,\dots,7,
$$
that is, the $22\times22$ matrix whose blocks are indexed by $(U_1,U_2,U_3,E_{8,1},E_{8,2})$,
$$
\Theta =
\begin{pmatrix}
P & 0 & 0 & 0 & 0\\
0 & 0 & -I_2 & 0 & 0\\
0 & -I_2 & 0 & 0 & 0\\
0 & 0 & 0 & 0 & -I_8\\
0 & 0 & 0 & -I_8 & 0
\end{pmatrix},
\qquad
P = \begin{pmatrix}0 & 1\\ 1 & 0\end{pmatrix},
$$
with $\Theta\in M_{22}(\bZ)$, $\Theta^2 = \id$, $\Theta^{\mathsf T}G\Theta = G$ for the Gram matrix $G$ of $\lkt$, $\trace\Theta = 0$ and $\det\Theta = -1$.

Its eigenspaces have the following @{term:def:based-module/bases} in the same coordinates:
$$
\lkt^{\theta_\Co} = T_\Co = \generators{e_0+e_1,\; e_2-e_4,\; e_3-e_5,\; e_{6+k}-e_{14+k}\ (k = 0,\dots,7)},
$$
$$
\lkt^{-\theta_\Co} = S_\Co = \generators{e_0-e_1,\; e_2+e_4,\; e_3+e_5,\; e_{6+k}+e_{14+k}\ (k = 0,\dots,7)},
$$
with Gram matrices $\generators{2}\perp U(2)\perp E_8(2)$ and $\generators{-2}\perp U(2)\perp E_8(2)$, the three blocks being pairwise @{term:def:orthogonal-complement/orthogonal} in each, the $E_8(2)$ block being @{term:def:definiteness/negative-definite} of determinant $2^8 = 256$, its Gram matrix in the @{term:def:based-module} $e_{6+k}-e_{14+k}$ being $-2\,\mathrm{Cartan}(E_8)$, of diagonal entries $-4$ and off-diagonal entries $0$ or $2$: that is $E_8(2) = 2E_8$ in the convention of @def:enriques-lattice, and not the diagonal @{term:def:lattice/lattice} $\generators{-4}^{8}$, whose determinant is $4^8$. Both @{term:def:lattice/lattices} have @{term:def:rank-of-free-module/rank} $11$, @{term:def:metric-dual/discriminant-group} $(\bZ/2\bZ)^{11}$ and @{term:def:lattice-coparity} $\delta = 1$, so by Nikulin's classification [@Nik80, Thm. 3.6.2, printed p. 144] each is determined by its @{term:def:signature}: $T_\Co\cong\generators{2}\oplus U(2)\oplus E_8(2)$ of @prop:theta-co-exists, of determinant $-2^{11}$ and @{term:def:signature} $(2,9)$, and $S_\Co\cong\generators{2}\oplus\generators{-2}^{10} = \latI_{1,10}(2)$ of @prop:coble-invariant-lattice, of determinant $2^{11}$ and @{term:def:signature} $(1,10)$. The two are @{term:def:orthogonal-complement/orthogonal} and of @{term:def:index}
$$
[\lkt : S_\Co\oplus T_\Co] = 2^{11}.
$$

The degree-$4$ Coble class is $H = \tilde h_\Co = e_2+e_3+e_4+e_5$ in this marking, with $H^2 = 4$ and $H\cdot\alpha = 0$, and
$$
\theta_\Co(H) = -H,
\qquad
\theta_\Co(\alpha) = -\alpha .
$$

The matrix is a representative and not an invariant of $\lkt$ alone: if $\theta'$ is any @{term:def:endomorphism-monoid/involution} of $\lkt$ whose $(+1)$- and $(-1)$-eigenspaces are isometric to $T_\Co$ and $S_\Co$, then $\theta'$ is $\Orth(\lkt)$-conjugate to $\theta_\Co$. Hence every marking of the Coble pair presents $\theta_\Co$ by a matrix conjugate to $\Theta$, and $\Theta$ exhibits the coordinates of $\theta_\Co$ up to that conjugacy.
:::

::: {.proof proves="thm:theta-co-coordinates"}

**The matrix.** The block $P$ exchanges the two @{term:def:isotropic-subspace/isotropic} generators of the unimodular plane $U_1$: its Gram matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ is $P$-invariant and $P^2 = \id$. The block on $U_2\oplus U_3$ sends $(u,u')$ to $(-u',-u)$, so it multiplies $\langle (u,u'),(v,v')\rangle = u\cdot v + u'\cdot v'$ by $(-1)(-1) = 1$, and its square is the identity; the same computation applies to $E_{8,1}\oplus E_{8,2}$, whose form is likewise the @{term:def:orthogonal-sum} of two isometric summands. Hence $\Theta^{\mathsf T}G\Theta = G$ and $\Theta^2 = \id$, and $\Theta$ is integral. Its trace is $0$ because every diagonal entry is $0$, and its determinant is $(-1)^{11}$: $\Theta$ moves the @{term:def:based-module} only through the eleven transpositions $(e_0\,e_1)$, $(e_2\,e_4)$, $(e_3\,e_5)$ and $(e_{6+k}\ e_{14+k})$, and the $2\times2$ block carrying each of them is $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ in the first case and $\begin{pmatrix}0&-1\\-1&0\end{pmatrix}$ in the other ten, of determinant $-1$ in every case.

**The eigenspaces.** Each vector of the first display is fixed and each vector of the second is negated: $\theta_\Co(e_0+e_1) = e_1+e_0$, $\theta_\Co(e_2-e_4) = -e_4+e_2$, $\theta_\Co(e_{6+k}-e_{14+k}) = -e_{14+k}+e_{6+k}$, and the same three computations with the signs reversed give $\theta_\Co(e_0-e_1) = -e_0+e_1$, $\theta_\Co(e_2+e_4) = -e_2-e_4$ and $\theta_\Co(e_{6+k}+e_{14+k}) = -e_{6+k}-e_{14+k}$. The eleven vectors of each display are linearly independent. Both eigenspaces therefore have @{term:def:rank-of-free-module/rank} $11$: $\trace\Theta = 0$ gives $\dim\lkt^{\theta_\Co} = \dim\lkt^{-\theta_\Co}$, and the two dimensions sum to $22$. Each display is thus a @{term:def:based-module} of its eigenspace. Both eigenspaces are @{term:def:saturation/primitive}, as the eigenspaces of an integral @{term:def:endomorphism-monoid/involution} always are: $kx\in\ker(\theta_\Co-\id)$ implies $\theta_\Co(x) = x$.

**The Gram matrices and the types.** In the first display $e_0+e_1$ has square $2$ and is @{term:def:orthogonal-complement/orthogonal} to the other ten vectors; $e_2-e_4$ and $e_3-e_5$ are @{term:def:isotropic-subspace/isotropic} and pair to $e_2\cdot e_3+e_4\cdot e_5 = 2$, so they span $U(2)$; and $e_{6+k}-e_{14+k}$ has square $-4$ and pairs with $e_{6+j}-e_{14+j}$ to $e_{6+k}\cdot e_{6+j} + e_{14+k}\cdot e_{14+j}$ --- the two cross terms vanish because $E_{8,1}$ and $E_{8,2}$ are @{term:def:orthogonal-complement/orthogonal} --- so these eight span $E_8(2)$, whose determinant is $2^8$. In the second display the same computation with the signs reversed gives the same three Gram matrices, with $\generators{-2}$ in place of $\generators{2}$. The @{term:def:rank-of-free-module/ranks}, determinants, @{term:def:signature/signatures}, Smith normal forms $(\bZ/2\bZ)^{11}$ and coparities $\delta = 1$ of the two Gram matrices, and the identity $[\lkt:S_\Co\oplus T_\Co] = 2^{11}$, are recorded in `computations/reports/coble_a13-theta-coordinates-run.txt`. Nikulin's classification [@Nik80, Thm. 3.6.2, printed p. 144] then identifies the two isometry classes from the @{term:def:signature}, the number $a = \dim_{\bF_2}A_L = 11$ of generators of the @{term:def:metric-dual/discriminant-group} and the @{term:def:lattice-coparity} $\delta = 1$, both @{term:def:lattice/lattices} being @{term:def:definiteness/indefinite}.

**The identification with $\theta_\Co$.** By @prop:theta-co-exists the sign @{term:def:endomorphism-monoid/involution} $\theta_\Co$ is the isometry of $\lkt$ that is $-\id$ on $S_\Co$ and $\id$ on $T_\Co$, and $J_\Co$ is $+\id$ on $S_\Co$ and $-\id$ on $T_\Co$ by the definition of $S_\Co$ in @prop:coble-enriques-ambient-isometry and the primitivity of the eigenspaces; so $-J_\Co$ has exactly the two restrictions that define $\theta_\Co$. Two isometries of $\lkt$ agreeing on $S_\Co$ and on $T_\Co$ agree on $\lkt$, since $S_\Co\oplus T_\Co$ has finite @{term:def:index} in $\lkt$. The two labelled @{term:def:codomain-of-a-map/images} are values of the displayed matrix: $\theta_\Co(e_2+e_3+e_4+e_5) = -e_4-e_5-e_2-e_3$ and $\theta_\Co(e_0-e_1) = e_1-e_0$.

**The conjugacy class.** Let $\theta'$ be an @{term:def:endomorphism-monoid/involution} of $\lkt$ with eigenspaces $T' = \lkt^{\theta'}$ and $S' = \lkt^{-\theta'}$ isometric to $T_\Co$ and $S_\Co$, and choose isometries $\psi\colon S'\iso S_\Co$ and $\varphi\colon T'\iso T_\Co$. Let $\gamma$, $\gamma'$ be the gluing anti-isometries of the two @{term:def:primitive-embedding/primitive-embeddings} $S_\Co\oplus T_\Co\injects\lkt$ and $S'\oplus T'\injects\lkt$, which exist by @thm:nikulin-gluing and are @{term:def:isomorphism-of-objects/isomorphisms} $A_{S_\Co}\iso A_{T_\Co}(-1)$ and $A_{S'}\iso A_{T'}(-1)$. By the lifting criterion (@thm:automorphism-lifting-criterion), $\psi\oplus\varphi$ extends to an isometry of $\lkt$ exactly when its discriminant action carries the graph of $\gamma'$ to the graph of $\gamma$, that is when
$$
\bar\varphi\,\gamma' = \gamma\,\bar\psi
,
$$
where $\bar\psi\colon A_{S'}\iso A_{S_\Co}$ and $\bar\varphi\colon A_{T'}\iso A_{T_\Co}$ are the induced maps. The composite $\eta_0\definedas\bar\varphi^{-1}\gamma\bar\psi\gamma'^{-1}$ is read from right to left as $\gamma'^{-1}\colon A_{T'}(-1)\iso A_{S'}$, then $\bar\psi$, then $\gamma\colon A_{S_\Co}\iso A_{T_\Co}(-1)$, so it is an isometry $A_{T'}(-1)\iso A_{T'}(-1)$, that is an element of $\Orth(q_{T'})$; and $\rho_{T'}$ is onto for the @{term:def:even-lattice/even} @{term:def:definiteness/indefinite} $2$-elementary @{term:def:lattice/lattice} $T'$ (@thm:two-elementary-surjectivity; [@Nik80, Thm. 3.6.3, printed p. 144]), so $\eta_0 = \bar\eta$ for some $\eta\in\Orth(T')$. With $\varphi_1\definedas\varphi\circ\eta$ one has $\bar\varphi_1\gamma' = \bar\varphi\,\bar\varphi^{-1}\gamma\bar\psi = \gamma\bar\psi$, so the pair $(\psi,\varphi_1)$ is compatible with the two gluings and $\psi\oplus\varphi_1$ extends over the common @{term:def:overlattice} $\lkt$ to an isometry $\Phi$ with $\Phi|_{S'} = \psi$ and $\Phi|_{T'} = \varphi_1$. Then $\Phi\theta'\Phi^{-1}$ is the @{term:def:endomorphism-monoid/involution} that is $-\id$ on $\Phi(S') = S_\Co$ and $+\id$ on $\Phi(T') = T_\Co$, that is $\theta_\Co$, an @{term:def:endomorphism-monoid/involution} being determined by its eigenspaces.
:::

::: {.remark #rmk:construction-and-records title="The summand construction"}

In `computations/reports/coble_a13-library-construction.py`, the @{term:def:lattice/lattice} is formed as $U^{\oplus3}\perp E_8^{\oplus2}$, the operators $I_\En,I_{\mathrm{dP}}$ act on the named summands, and $w=s_\alpha$, $J_\Co=wI_\En$, $\theta_\Co=-J_\Co$. The @{term:def:saturation/primitive} eigensublattices are $S_\Co=\ker(\theta_\Co+\id)$ and $T_\Co=\ker(\theta_\Co-\id)$, with the inclusions and coordinates displayed above.
:::

::: {.theorem #thm:gamma-co-coordinates title="The Coble gluing anti-isometry in coordinates"}

In the marking of @thm:theta-co-coordinates put $\alpha = e_0-e_1$ and $\beta = e_0+e_1$, and let $\iota$ be the identification of $U_2 = \generators{e_2,e_3}$ with $U_3 = \generators{e_4,e_5}$ given by $e_2\mapsto e_4$ and $e_3\mapsto e_5$, and of $E_{8,1} = \generators{e_6,\dots,e_{13}}$ with $E_{8,2} = \generators{e_{14},\dots,e_{21}}$ given by $e_{6+k}\mapsto e_{14+k}$. Write $\Delta(V_1,V_2)$ and $\Delta^-(V_1,V_2)$ for the diagonal (@def:diagonal-morphism) and antidiagonal copies of $V_1\oplus V_2$ in a doubled sum, and put $\Delta(V) := \Delta(V,\iota V)$ and $\Delta^-(V) := \Delta^-(V,\iota V)$ for $V = U_2$ and for $V = E_{8,1}$, so that there
$$
S_\Co = \generators{\alpha}\oplus\Delta(U_2,U_3)\oplus\Delta(E_{8,1},E_{8,2}),
\qquad
T_\Co = \generators{\beta}\oplus\Delta^-(U_2,U_3)\oplus\Delta^-(E_{8,1},E_{8,2}).
$$
Then the gluing anti-isometry $\gamma_\Co\colon A_{S_\Co}\iso A_{T_\Co}$ of @prop:theta-co-exists is
$$
\gamma_\Co\qty{[\alpha/2]} = [\beta/2],
\qquad
\gamma_\Co\qty{[(w,w)/2]} = [(w,-w)/2]
$$
for every $w$ in $U_2$ and every $w$ in $E_{8,1}$, with $(w,\pm w) := w\pm\iota(w)$; equivalently $\gamma_\Co$ is the identity map $A_{\Delta(V)}\iso A_{\Delta^-(V)}$ read through $w\mapsto (w,w)/2$ and $w\mapsto(w,-w)/2$. In particular:

1. the formula is well defined on classes and bijective, because $(w,w)/2\in\Delta(V)$ forces $w\in 2V$, so $w\mapsto(w,w)/2$ is @{term:def:injective-map/injective} on $V/2V$, whose order is that of $A_{\Delta(V)}$;
2. the eleven gluing vectors of the inclusion $S_\Co\oplus T_\Co\injects\lkt$ are the standard @{term:def:based-module} vectors
$$
\alpha/2+\beta/2 = e_0,\qquad (e_2+e_4)/2+(e_2-e_4)/2 = e_2,\qquad e_3,\qquad e_{6+k}\ (k = 0,\dots,7),
$$
and $\det[s_1,\dots,s_{11},\,e_0,e_2,e_3,e_6,\dots,e_{13}] = 1$, so that $\lkt = \generators{S_\Co, e_0, e_2, e_3, e_6,e_7,\dots,e_{13}}$: the eleven values determine $\gamma_\Co$ on the whole of $A_{S_\Co}$ and not only up to a coset;
3. $q_{T_\Co}\circ\gamma_\Co = -q_{S_\Co}$ on all $2048$ classes of $A_{S_\Co}$, and $b_{T_\Co}(\gamma_\Co x,\gamma_\Co x') = -b_{S_\Co}(x,x')$, so the displayed map is an anti-isometry;
4. it is @{term:def:congruence-group/block-compatible} in the sense of @def:congruence-group, with the two blocks and the remaining class explicit: $\gamma_\Co(A_{\Delta(U_2,U_3)}) = A_{\Delta^-(U_2,U_3)}$, $\gamma_\Co(A_{\Delta(E_{8,1},E_{8,2})}) = A_{\Delta^-(E_{8,1},E_{8,2})}$ and $\gamma_\Co([\alpha/2]) = [\zeta/2]$ for $\zeta = \beta$; this is the marked instance of @prop:coble-block-compatibility;
5. the class of the degree-$4$ @{term:def:numerical-polarization/polarization} goes to
$$
\gamma_\Co\qty{[H/2]} = [(e_2+e_3-e_4-e_5)/2],
$$
of value $-q_{S_\Co}(\overline{H/2}) = -H^2/4 \equiv -1 \pmod{2\ZZ}$, and the vector that @prop:rank-one-slot(3) asks for is
$$
t = \tfrac12\qty{-3e_2-e_3+3e_4+e_5} - e_6 + e_{14},
\qquad
t^2 = -1,
$$
whose class in $T_\Co^{\#} = \tfrac12T_\Co$ is $\gamma_\Co([H/2])$; with $b\definedas H/2+t = -e_2+2e_4+e_5-e_6+e_{14}$ one has $b\in\lkt$, $b^2 = 0$, $b\cdot H = 2$ and $b\perp H^{\perp S_\Co}$, the @{term:def:lattice/lattice} $\langle H,b\rangle$ has Gram matrix $\begin{pmatrix}4&2\\2&0\end{pmatrix}$ and is $U(2)$, and the @{term:def:endomorphism-monoid/involution} $J$ with $(+1)$-eigenspace $\langle H,b\rangle$ is integral, fixes $H$ and $b$, @{term:def:form-categories/preserves} the form and @{term:def:commutative-diagram/commutes} with $\theta_\Co$.
:::

::: {.proof proves="thm:gamma-co-coordinates"}

The gluing coordinates are also recorded in `computations/reports/coble_a13-gluing-anti-isometry-run.txt`, §§1--8.

*The gluing graph.* By Nikulin's gluing theorem (@thm:nikulin-gluing) the gluing subgroup of $A_{S_\Co}\oplus A_{T_\Co}$ is the graph of $\gamma_\Co$: for $x\in S_\Co^{\#}$ and $y\in T_\Co^{\#}$ the class $(x,y)$ lies in it if and only if $x+y\in\lkt$, and then $y$ represents $\gamma_\Co(x)$. The graph meets each @{term:def:injective-map/fibre} over $A_{S_\Co}$ in exactly one class, so an exhibited $y$ determines the @{term:def:codomain-of-a-map/image} class uniquely.

The classes are a @{term:def:based-module}. Each of $[\alpha/2]$, $[(e_2+e_4)/2]$, $[(e_3+e_5)/2]$ and $[(e_{6+k}+e_{14+k})/2]$ is [represented]{.other-sense} by a vector whose pairings with the $S_\Co$-basis $(\alpha,\,e_2+e_4,\,e_3+e_5,\,e_{6+k}+e_{14+k})$ are integers, so it is a class of $A_{S_\Co}$; and the $2^{11} = 2048$ sums of these eleven are distinct, which is the order of $A_{S_\Co}$, so they are a $\Z/2$-basis.

The @{term:def:codomain-of-a-map/images}. The announced sums are integral vectors of $\lkt$: $\alpha/2+\beta/2 = e_0$, $(e_2+e_4)/2+(e_2-e_4)/2 = e_2$, $(e_3+e_5)/2+(e_3-e_5)/2 = e_3$ and $(e_{6+k}+e_{14+k})/2+(e_{6+k}-e_{14+k})/2 = e_{6+k}$. For each of the eleven classes, the classes of $A_{T_\Co}$ whose representative $y$ makes $x+y$ integral were enumerated — the $2048$ classes $\tfrac12\sum\epsilon_jt_j$ of $T_\Co^{\#} = \tfrac12T_\Co$ — and exactly one does, the announced one. Hence the display is $\gamma_\Co$ on a [basis]{.other-sense} of $A_{S_\Co}$, and by linearity on all of $A_{S_\Co}$.

@{term:def:codomain-of-a-map/initial-images} of a @{term:def:based-module}. The $22\times22$ determinant $\det[s_1,\dots,s_{11},e_0,e_2,e_3,e_6,\dots,e_{13}]$ is $1$, so $\lkt$ is generated over $\Z$ by $S_\Co$ and those eleven vectors; an element of $A_{S_\Co}$ is therefore the class of a vector of $S_\Co^{\#}$ whose sum with the corresponding half of those vectors lies in $\lkt$.

**The anti-isometry.** For each of the $2048$ classes $x = \sum\epsilon_ix_i$ with its @{term:def:codomain-of-a-map/image} $y = \sum\epsilon_iy_i$ one has $x+y\in\lkt$ and hence $q_{S_\Co}(x)+q_{T_\Co}(y)\equiv0$ modulo $2\Z$, that is $q_{T_\Co}(\gamma_\Co x) = -q_{S_\Co}(x)$; the bilinear relation $b_{T_\Co}(\gamma_\Co x,\gamma_\Co x')\equiv -b_{S_\Co}(x,x')$ modulo $\Z$ holds on the $121$ pairs of @{term:def:based-module} classes and hence everywhere. Both signs are the ones of @prop:theta-co-exists, in the convention $q_L(\bar x) = x^2$ modulo $2\Z$ of @def:discriminant that @prop:rank-one-slot(2) uses.

**The blocks.** For $V$ one of $U_2$ and $E_{8,1}$, the map $w\mapsto[(w,w)/2]$ is a @{term:def:group/group} homomorphism $V/2V\to A_{\Delta(V)}$, @{term:def:injective-map/injective} because $(w,w)/2\in\Delta(V)$ forces $w\in2V$, and $|V/2V| = |A_{\Delta(V)}|$: $|U_2/2U_2| = 4 = |A_{\Delta(U_2,U_3)}|$, because $\Delta(U_2,U_3)\cong U(2)$ has determinant $-4$, and $|E_{8,1}/2E_{8,1}| = 2^8 = |A_{E_8(2)}|$, because $\det E_8(2) = 2^8$; so it is an @{term:def:isomorphism-of-objects/isomorphism}. The gluing is the graph of an anti-isometry [@Nik80, Prop. 1.5.1 and Cor. 1.5.2, printed p. 111], and the display says that $\gamma_\Co$ carries $A_{\Delta(V)}$ onto $A_{\Delta^-(V)}$ and $[\alpha/2]$ to $[\beta/2]$. That is @prop:coble-block-compatibility for $\gamma_\Co$ in this marking.

**The marked class and $t$.** $H$ has @{term:def:lattice-divisibility/divisibility} $2$ in $S_\Co$ — $H\cdot\alpha = 0$, $H\cdot(e_2+e_4) = H\cdot(e_3+e_5) = 2$ and $H\cdot(e_{6+k}+e_{14+k}) = 0$ — so $\overline{H/2}$ is a class, and $H/2 = (u,u)/2$ with $u = e_2+e_3$, whence $\gamma_\Co(\overline{H/2}) = [(u,-u)/2] = [(e_2+e_3-e_4-e_5)/2]$ and its square is $((e_2+e_3-e_4-e_5)/2)^2 = 1 \equiv -1 = -q_{S_\Co}(\overline{H/2}) \pmod{2\ZZ}$. The displayed $t$ satisfies $2t\in T_\Co$, $t\cdot T_\Co\subseteq\Z$ and $t^2 = -1$, so it is the vector of @prop:rank-one-slot(3) with that class; then $b = H/2+t$ is an integral vector because the two summands' classes are the two halves of a gluing vector, $b^2 = \tfrac14H^2+t^2 = 1-1 = 0$, $b\cdot H = \tfrac12H^2 = 2$, and $b$ is @{term:def:orthogonal-complement/orthogonal} to $H^{\perp S_\Co}$ because both summands are. The Gram matrix of $H,b$ is $\begin{pmatrix}4&2\\2&0\end{pmatrix}$, of determinant $-4$ and @{term:def:even-lattice/even}, so $\langle H,b\rangle\cong U(2)$; $J = 2\operatorname{proj}_{\langle H,b\rangle}-\id$, the projection being along the @{term:def:orthogonal-complement/orthogonal-complement}, is $+1$ on $\langle H,b\rangle$ and $-1$ on its complement, hence $J^2 = \id$ and $J$ @{term:def:form-categories/preserves} the form; it is integral, which the record checks column by column, and it fixes $H$ and $b$ by construction. Commutation with $\theta_\Co$: $\theta_\Co$ is $-\id$ on $S_\Co\ni H$ and $\id$ on $T_\Co\tensor_\ZZ\QQ\ni t$, so $\theta_\Co(b) = -H/2+t = b-H$; hence $\theta_\Co$ @{term:def:group-orbit/preserves} $\langle H,b\rangle$ and its @{term:def:orthogonal-complement/orthogonal-complement}, and $J$ is $+\id$ on the first and $-\id$ on the second, so $J$ @{term:def:commutative-diagram/commutes} with $\theta_\Co$, which is also what the record checks on the $22$ @{term:def:based-module} vectors.
:::

::: {.corollary #cor:no-del-pezzo-involution-coble-cover title="The isometry fixing $\langle f^*F_1,f^*F_2\rangle$ is not geometric"}

In the marking of @prop:coble-cover-marking, the isometry $\phi$ is a @{term:not:k3-automorphism-data/hodge-isometry} of $H^2(X,\ZZ)$, and it is not the action of an automorphism of $X$.
:::

::: {.proof proves="cor:no-del-pezzo-involution-coble-cover"}

The @{term:not:k3-automorphism-data/transcendental-lattice} of $X$ lies in $\Pic(X)^{\perp}\subseteq S_\Co^{\perp} = T_\Co$, on which $\phi$ is $-\id$, so $\phi$ acts on $H^{2,0}(X)$ by $-1$ and @{term:def:group-orbit/preserves} the Hodge decomposition.
By @prop:coble-cover-marking, $\phi(\alpha) = -\alpha$.
By @lem:alpha-is-ramification-class, $\alpha$ is effective and $-\alpha$ is not.
An automorphism of $X$ carries effective classes to effective classes, so no $\iota\in\Aut(X)$ has $\iota^* = \phi$.
:::
