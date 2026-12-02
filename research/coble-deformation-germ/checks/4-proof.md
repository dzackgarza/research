::: {.lemma #lem:coble-deformations-are-not-all-of-Def-S title="The logarithmic tangent sequence and the three normal obstruction directions"}
Let $p\colon X\to S$ be the Coble double cover, with $X$ a $\mathrm{K3}$ surface, $S=\Bl_{10}\PP^2$, and branch $C\in\abs{-2K_S}$. Let $\iota$ be its deck involution and let $\Theta_S(-\log C)$ be the sheaf of derivations preserving the ideal of $C$. Then:

1. $h^1(X,\Theta_X)=20$ and its $\iota$-invariant part has complex dimension $9$. Under the identification $\Theta_X\iso\Omega^1_X$ by contraction with the holomorphic $2$-form, which anti-commutes with $\iota$ because $\iota^*\omega=-\omega$, the eigenspaces are exchanged, so $H^1(X,\Theta_X)^{\iota}\iso H^{1,1}(X,\CC)^{-}=\qty(\Pi^{\perp}\intersect\qty(T_\Co\otimes\RR))_\CC$, of complex dimension $\rank T_\Co-2=9$.
2. There are canonical isomorphisms
   $$
   (p_*\Theta_X)^{\iota}\cong\Theta_S(-\log C),\qquad
   H^j(S,\Theta_S(-\log C))\cong H^j(X,\Theta_X)^{\iota}\quad(j\ge0).
   $$
   The logarithmic tangent sequence and its first-order consequence are
   $$
   0\to\Theta_S(-\log C)\to\Theta_S\to N_{C/S}\to0,
   $$
   $$
   0\to H^1(X,\Theta_X)^{\iota}\to H^1(S,\Theta_S)
     \xrightarrow{\partial}H^1(C,N_{C/S})\to0.
   $$
   In particular the quotient by the image of the invariant cover deformations is exactly the three-dimensional normal obstruction space $H^1(C,N_{C/S})$. The pair-deformation interpretation of these groups is [@CvS06, equation (2.1) and Proposition 2.2(a)--(b)].
3. $H^2(S,\Theta_S)=0$, so the versal deformation functor of $S$ is smooth with tangent $H^1(S,\Theta_S)$, and $h^1(S,\Theta_S)=12$. The local smooth-branch pair germ embedded by (2) consequently has dimension nine and codimension three; its precise scheme-theoretic description is @prop:coble-one-boundary-deformation-germ.
:::

::: {.proof}
1. $h^1(\Theta_X)=20$ for a $\mathrm{K3}$ surface; $H^2(X,\CC)=M_\CC\oplus(T_\Co)_\CC$ with $\rank M=11$, and the period plane $\Pi$ is a positive $2$-plane inside $(T_\Co)_\RR$, so $H^{1,1}(X,\CC)$ has complex dimension $20$ and splits as $M_\CC$ of complex dimension $11$ and $\qty(\Pi^{\perp}\intersect(T_\Co)_\RR)_\CC$ of complex dimension $11-2=9$; since $\iota$ acts as $-1$ on $T_\Co$, the anti-invariant part is the complexification of the second real summand. The contraction $\Theta_X\iso\Omega^1_X$ sends $w$ to $\iota_w\omega$, and $\alpha_{\iota_*w}=\iota^*\iota_w\omega=-\iota_w\iota^*\omega=-\iota^*\alpha_w$ because $\iota^*\omega=-\omega$; so the invariant part of $H^1(X,\Theta_X)$ is the anti-invariant part of $H^{1,1}(X,\CC)$. Serre duality also gives $H^2(X,\Theta_X)=H^0(X,\Omega^1_X)^*=0$, and $H^0(X,\Theta_X)=0$.

2. The cover data satisfy the hypotheses of [@CvS06, §2]: $S$ and $C$ are smooth, $p$ is a double cover, and, with $\mathcal L=\omega_S^{-1}$,
   $$
   \mathcal L^{\otimes2}\cong\OO_S(C),\qquad
   p_*\OO_X\cong\OO_S\oplus\omega_S=\OO_S\oplus\mathcal L^{-1}.
   $$
   For completeness, here is the local scheme-theoretic calculation. Write $C=(t)$ and $X=(z^2=t)$, with another coordinate $y$. An invariant derivation has $D(z)=za(t,y)$ and $D(y)=b(t,y)$, hence descends to $D_*(t)=2ta$ and $D_*(y)=b$. Conversely, if $\widetilde D(t)=tc$ and $\widetilde D(y)=b$, then $D(z)=\tfrac12cz$ and $D(y)=b$ is the unique invariant lift. These formulas preserve the ideal $(t)$, are compatible with the off-branch identification, and glue. Evaluation on $t$ gives the exact sequence in (2.1) of the citation; its quotient is $N_{C/S}$ because ordinary tangent directions can realize every normal section on a smooth branch divisor.

   Since $p$ is finite, $R^jp_*\Theta_X=0$ for $j>0$. Averaging by $\iota$ in characteristic zero is exact and gives the cohomology isomorphism in (2). In particular $H^0$ and $H^2$ of $\Theta_S(-\log C)$ vanish by the K3 vanishing in (1). Since $p^*C=2R$ and $R^2=-2$, one has $C^2=-4$, and $C\cong\PP^1$ gives
   $$
   N_{C/S}\cong\OO_{\PP^1}(-4),\qquad h^0(N_{C/S})=0,
   \quad h^1(N_{C/S})=3,\quad h^2(N_{C/S})=0.
   $$
   The long exact sequence therefore has the displayed short exact segment. Its map is the deformation map of [@CvS06, Proposition 2.2(a)--(b)], not a map obtained from a cotangent pullback. It also gives $H^2(S,\Theta_S)=0$ and $h^1(S,\Theta_S)=9+3=12$; the unobstructed versal statement then follows. @prop:coble-one-boundary-deformation-germ proves the embedded-germ statement independently of the numerical dimensions.
:::

::: {.proposition #prop:coble-one-boundary-deformation-germ title="The one-smooth-boundary germ is a smooth codimension-three subgerm of the surface deformation germ"}
Let $(S,C)$ be as in @lem:coble-deformations-are-not-all-of-Def-S, and let $f:\mathcal S\to B$ be a smooth versal algebraic deformation chart of $S$ at a point $b$. Put $L=\omega_{f}^{-2}$ and let $c_b\in H^0(S,L_b)$ be the anti-bicanonical section defining $C$. After shrinking $B$ about $b$:

1. $B$ is smooth of dimension $12$.
2. There is a closed smooth subscheme $Z\subset B$ of dimension $9$ and codimension $3$ at $b$ such that, for every based local test family over $T\to B$, the map to $B$ factors through $Z$ exactly when $c_b$ extends to a section of $L_T$ lifting it. Its tangent and normal spaces at $b$ are
   $$
   T_bZ=H^1(S,\Theta_S(-\log C)),\qquad
   T_bB/T_bZ\cong H^1(C,N_{C/S}).
   $$
3. Evaluation gives a relative effective Cartier divisor $\mathcal C\subset\mathcal S_Z$ with $\mathcal C_b=C$. On a further open neighbourhood of $b$ in $Z$, the fibres $\mathcal C_z$ are smooth and geometrically connected, each $S_z$ is a smooth projective rational surface, and
   $$
   \abs{-K_{S_z}}=\varnothing,\qquad
   \abs{-2K_{S_z}}=\{\mathcal C_z\}.
   $$
   This neighbourhood is the local one-smooth-boundary deformation germ of $(S,C)$: every deformation of the central smooth branch pair factors through $Z$, and those satisfying the one-boundary conditions lie in this neighbourhood.
4. Conversely, the same construction identifies the section-preserving germ with the smooth-branch pair deformation problem whose first-order tangent space is computed by [@CvS06, Proposition 2.2(b)]. The construction gives the local isomorphism of germs independently of that citation. In particular the map from that pair germ to the versal surface germ is an embedded nine-dimensional germ, not merely an injection on tangent spaces.

These are local identifications at $(S,b)$, not an equivalence of global Coble moduli functors.
:::

::: {.proof}
*A smooth embedded versal chart.* Choose a sufficiently positive projective embedding of $S$. For a square-zero lifting, $H^2(S,\OO_S)=0$ removes the line-bundle obstruction in the units sequence. After replacing the embedding bundle by a sufficiently positive power, higher cohomology vanishing lets a basis of its sections lift; Nakayama's lemma then preserves the projective embedding. Thus the embedded Hilbert deformation chart is formally smooth over the abstract deformation functor. Algebraicity of the polarized-proper stack [@stacks-0D4X] supplies the algebraic chart, and a slice transverse to the auxiliary embedding data gives $B$. By @lem:coble-deformations-are-not-all-of-Def-S, $B$ is smooth with $\dim T_bB=h^1(S,\Theta_S)=12$.

*Cohomology of the anti-bicanonical line.* By assumption $h^0(S,L_b)=1$. Serre duality gives $h^2(S,L_b)=h^0(S,3K_S)$. The latter group is zero: on the blow-down $S\to\PP^2$, a section restricts to a section on the complement of the centres, extends across their finite union, and $3K_{\PP^2}=\OO_{\PP^2}(-9)$ has no sections. Riemann--Roch now gives
$$
\chi(S,L_b)=1+\frac{(-2K_S)(-3K_S)}2=1+3K_S^2=-2,
$$
so $h^1(S,L_b)=3$. Write $i:C\hookrightarrow S$ for the inclusion. Tensoring the branch-section sequence by $L_b$ yields
$$
0\to\OO_S\xrightarrow{c_b}L_b\to i_*N_{C/S}\to0,
$$
where $L_b=\OO_S(C)$. Since $H^1(S,\OO_S)=H^2(S,\OO_S)=0$, its cohomology sequence identifies
$$
H^1(S,L_b)\xrightarrow{\sim}H^1(C,N_{C/S}).
$$

*The section zero scheme.* The morphism $f$ is proper and of finite presentation, and $L$ is of finite presentation and flat over $B$. Consequently $Rf_*L$ is perfect and commutes with arbitrary derived base change [@stacks-0B91]. Locally at $b$, represent it by a bounded complex of finite free modules. Whenever an entry of a differential becomes an isomorphism at $b$, choose complements, invert the entry after shrinking, and contract that two-term isomorphism. The remaining minimal complex has zero differentials at $b$. The central cohomology computed above therefore leaves only a two-term complex in degrees $0$ and $1$,
$$
E^\bullet:\qquad E^0\xrightarrow{d}E^1,\qquad
\rank E^0=1,\quad \rank E^1=3,\quad d_b=0.
$$
Let $Z=V(d:E^0\to E^1)$ be its zero scheme. For a test base $T\to B$, use $LT^*E^\bullet$: a lift of $c_b$ to a section of the pulled-back $L_T$ amounts locally to a generator of $T^*E^0$ annihilated by $T^*d$, so the map factors through $Z$. This argument uses the differential after base change; it does not assume that $\ker d$ commutes with base change.

*The three equations and their Jacobian.* Given a tangent vector $v\in T_bB$, take its first-order versal family and choose local equations for $c_b$, with its transition functions. Lift those equations and functions. After twisting back by the central transition functions, the first-order differences of local lifts form a Čech cocycle with coefficients in $L_b$; its class in $H^1(S,L_b)$ is precisely $d(v)(c_b)$. Its image under the isomorphism $H^1(S,L_b)\xrightarrow{\sim}H^1(C,N_{C/S})$ is the obstruction to lifting the local equations of $C$, and is the normal obstruction described in the proof of [@CvS06, Proposition 2.2(a)]. These two identifications agree up to sign. Versality and the surjectivity in @lem:coble-deformations-are-not-all-of-Def-S therefore make the derivative of $d$ at $b$ a surjection from $T_bB$ to $\operatorname{Hom}(E^0_b,E^1_b)$. After trivializing the rank-one and rank-three bundles, the three components of $d$ consequently have linearly independent linear terms. Since $B$ is smooth of dimension $12$, these components extend to a regular system of local parameters at $b$, so $Z$ is smooth of codimension $3$ and dimension $9$ at $b$, with the stated tangent and normal spaces.

*Cartier and smoothness of the universal divisor.* The zero-differential section on $Z$ and derived base change give a section $\sigma$ of $L_Z$ lifting $c_b$. Let $\mathcal C=V(\sigma)$. This is locally principal, and its central fibre is $C$, a smooth effective Cartier divisor. Because $\mathcal S_Z\to Z$ is flat and locally of finite presentation, the fibrewise Cartier criterion [@stacks-062Y] makes $\mathcal C$ a relative effective Cartier divisor after shrinking.

The morphism $\mathcal C\to Z$ is proper, being closed in $\mathcal S_Z\to Z$. At every point of $\mathcal C_b=C$ it is flat and of finite presentation with smooth central fibre, so the criterion [@stacks-01V4] gives smoothness there. Its smooth locus is open and contains the whole central curve; the image of its complement is closed by properness. Remove this image from $Z$. Smoothness makes the image of $\mathcal C\to Z$ open [@stacks-01V4], while properness makes it closed. On the connected local base every fibre is therefore nonempty. Finally, $h^0(C,\OO_C)=1$. Perfectness and base change [@stacks-0B91] with upper semicontinuity [@stacks-0BDI] give $h^0(\mathcal C_z,\OO_{\mathcal C_z})\le1$ after shrinking, hence equality on the nonempty smooth proper geometric fibres. Those fibres are thus geometrically connected.

*The open one-boundary conditions.* The equations defining the section on $Z$ make $h^0(S_z,L_z)\ge1$. Upper semicontinuity and the central value give $h^0(S_z,L_z)\le1$, hence equality. The Coble hypothesis gives $h^0(S,-K_S)=0$, and $h^0(S,K_S)=0$ by Serre duality. Also $2K_S\sim-C$; if $D\ge0$ were a nonzero effective member of $|2K_S|$, then the nonzero effective divisor $C+D$ would be principal, which is impossible by pairing with an ample class. Thus $h^0(S,2K_S)=0$. By semicontinuity again, after shrinking,
$$
H^1(S_z,\OO_{S_z})=0,\qquad
H^0(S_z,K_{S_z})=H^0(S_z,2K_{S_z})=0.
$$
These are the hypotheses of the Castelnuovo--Zariski rationality criterion used in the proof of @thm:coble-stackification-smooth-finite-type, so every $S_z$ is rational. The same semicontinuity step for $\omega_f^{-1}$ retains $h^0(S_z,-K_{S_z})=0$. Hence $\mathcal C_z$ is the unique member of $\abs{-2K_{S_z}}$, while $\abs{-K_{S_z}}$ remains empty. This proves the local one-smooth-boundary assertion.

*The converse identification.* Let $(S_T,C_T)$ be a based deformation of $(S,C)$ over $T$. Put $M=\OO_{S_T}(C_T)\otimes\omega_{S_T/T}^2$. Then $M_b\cong\OO_S$, and $S$ rational gives $H^i(S,M_b)=0$ for $i>0$. Apply [@stacks-0B91] to $M$ and repeat the cancellation argument: after shrinking, $Rf_*M$ is an invertible sheaf in degree $0$ and commutes with base change. Evaluation $f^*f_*M\to M$ is an isomorphism on the central fibre and hence, by Nakayama, near it. Thus
$$
\OO_{S_T}(C_T)\cong\omega_{S_T/T}^{-2}\otimes f^*N
$$
for an invertible sheaf $N$ on $T$. After trivializing $N$, the canonical section of $C_T$ gives a lift of $c_b$, so the classifying map $T\to B$ factors through $Z$. This is the section-preserving germ constructed above. Over Artin bases the same conclusion also follows inductively from $H^1(S,\OO_S)=H^2(S,\OO_S)=0$.

On $Z$, conversely, the relative Cartier and smoothness steps give a smooth-branch pair, with the one-boundary conditions imposed exactly on the open neighbourhood described above. These two constructions are inverse on their based local families and commute with base change. They therefore identify the germs, not merely tangent spaces or dimensions. The statement remains local to the chosen chart and makes no global stack assertion.
:::

