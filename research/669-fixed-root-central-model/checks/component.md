# An explicit fixed-root component and its resolved/contracted stable pairs

Throughout, the base field is $\mathbf C$, the weight $\varepsilon$ is rational with $0<\varepsilon<1$, and $\Delta$ is a sufficiently small
neighbourhood of $0\in\mathbf A^1_t$. This note constructs actual equations and proves their singularity,
involution, quotient and polarization statements. The companion file `two-end-glued-pair.md` constructs an
explicit second end and scheme-theoretic conductor, but neither file asserts that the object is the central
fibre of the marked cusp-$245$ family or that its root is the $\alpha_{10}$ marking.

## 1. The equation and its two regular involutions

Let $Y=\mathbf F_4$, let $C$ be its negative section and $F$ a ruling fibre. Thus
$$C^2=-4,\qquad C\cdot F=1,\qquad F^2=0,\qquad K_Y=-2C-6F.$$
Put
$$M=C+6F=-(K_Y+C),\qquad M^2=8,\qquad M\cdot C=2.$$
Nakai--Moishezon shows that $M$ is ample. On $Y-C=\operatorname{Tot}\mathcal O_{\mathbf P^1}(4)$ use base and fibre
coordinates $(x,w)$, with transitions
$$x'=x^{-1},\qquad w'=w/x^4.$$
A section of $2M=2C+12F$ has equation $a(x)w^2+c(x)=0$, where $a$ and $c$ homogenize in
degrees $4$ and $12$. In the other chart its coefficients are $x^4a(x^{-1})$ and $x^{12}c(x^{-1})$.

Define
$$a=x^4+1,\qquad q=1+x^2+x^4+x^6+x^8+x^{10},$$
$$c_t=q\big((x-1)^2+t(x+1)^2\big),\qquad B_t=(a(x)w^2+c_t(x)=0).$$
Both $a$ and $c_t$ are reciprocal in the above sense. Consequently the double cover
$$\pi_t:S_t\longrightarrow Y,\qquad z^2=a(x)w^2+c_t(x),\qquad z'=z/x^6,$$
is well defined, branched over $B_t$, for every $t$. It carries the commuting regular involutions
$$\delta:(x,w,z)\mapsto(x,w,-z),$$
$$\sigma:(x,w,z)\mapsto(x^{-1},-w/x^4,-z/x^6),\qquad \sigma(t)=t.$$
Indeed reciprocity is exactly preservation of $B_t$ by $\sigma$, and direct substitution gives
$\sigma^2=\delta^2=1$ and $\delta\sigma=\sigma\delta$. Their restrictions to the central fibre $t=0$
are given by the same formulas.

The reduced preimage $E=\pi_t^{-1}C$ is independent of $t$. Near $C$, with $u=w^{-1}$ and $s=z/w$,
the equations are
$$s^2=a(x)+c_t(x)u^2,\qquad E=(u=0,\ s^2=a(x)).$$
Since $K_Y+M=-C$, adjunction for the double cover gives
$$K_{S_t}=-E$$
away from singular points and, by crepant passage to du Val resolutions, on any such resolution.
The curve $E$ is elliptic: it is the double cover of $C\cong\mathbf P^1$ branched at the four simple
roots of $a$. Also
$$E^2=2C^2=-8,\qquad (\pi_t^*M)^2=2M^2=16,\qquad \pi_t^*M\cdot E=2M\cdot C=4.$$

## 2. There is exactly one fixed $A_1$ at $t=0$, and none for $t\neq0$

The following identities are exact:
$$\gcd(a,c_0)=1,\qquad \gcd(c_0,c_0')=x-1,$$
$$c_0(1)=0,\qquad c_0''(1)=12,\qquad a(1)=2,\qquad c_0(-1)=24.$$
They are verified in `verify_fixed_root.py`. Since $q(x^2-1)=x^{12}-1$, $q$ has only simple roots.
The quadratic factor
$$r_t=(x-1)^2+t(x+1)^2$$
has discriminant $-16t$. Moreover $\operatorname{Res}(q,r_t)$ is a polynomial in $t$ whose value at
$t=0$ is $q(1)^2=36$, while $\operatorname{Res}(a,c_t)$ is a polynomial in $t$ whose value at $0$ is $16$.
After shrinking $\Delta$, for $0\neq t\in\Delta$ the polynomial $c_t$ is squarefree and prime to $a$.

At a finite-$w$ singular point of $B_t$, differentiation gives
$$aw^2+c_t=0,\qquad 2aw=0,\qquad a'w^2+c_t'=0.$$
Coprimality forces $w=0$ and $c_t=c_t'=0$. Thus $B_t$ is smooth for $t\neq0$, while for $t=0$
its only singularity is $x=1,w=0$. Its quadratic part there is
$$2w^2+6(x-1)^2,$$
so it is an ordinary node. Reciprocity gives the same conclusion in the other base chart. On $C$,
$B_t$ is transverse to the boundary because $a$ is squarefree and prime to $c_t$. Consequently
$S_t$ is smooth for $t\neq0$, and $S_0$ has exactly one singular point
$$p=(1,0,0),$$
which is an $A_1$. The covers are reduced and normal since their branch divisors are reduced with
only these isolated singularities. The same analysis proves smoothness of the branch curve and
transversality in the charts at infinity.

The description of $S_t$ as $\mathcal O_Y\oplus\mathcal O_Y(-M)$ in the standard double-cover
grading shows that $\mathcal S\to\Delta$ is projective and flat. The equations of
$\delta$ and $\sigma$ are constants on $\Delta$, so both are automorphisms of the total family.

### Fixed loci

In a finite base chart, a fixed point of $\sigma$ must satisfy $x=\pm1$, $w=0$ and $z=0$, hence
$c_t(x)=0$. The above formulas give $c_t(1)=24t$ and $c_t(-1)=24$. Thus for $t\neq0$ there are no
fixed points off $E$. On $E$, the action is
$$\sigma|_E:(x,s)\longmapsto(x^{-1},s/x^2),$$
with two fixed points over each of $x=1$ and $x=-1$; these four points are distinct from the four
ramification points of $E\to C$. Hence, for $t\neq0$,
$$\operatorname{Fix}(\sigma)=\operatorname{Fix}(\sigma|_E)=\{4\text{ points}\}.$$

At $t=0$ there is one additional fixed point, the node $p$. Let
$$\nu:V\longrightarrow S_0$$
be its minimal resolution and let $E_0=\nu^{-1}(p)$. Then $E_0$ is a smooth rational $(-2)$-curve,
disjoint from $E$. Linearizing $\sigma$ at $p$, its derivative on all three ambient coordinates
$(x-1,w,z)$ is $-1$. In the standard two-to-one smooth presentation of the $A_1$ germ, the lifted
action is scalar multiplication by $i$. It follows that the lift of $\sigma$ to $V$ fixes $E_0$
pointwise. This is an actual effective exceptional root with an actual regular involution, not an
action inferred from a lattice.

For later use put
$$H=\nu^*\pi_0^*M.$$
It is big and nef, and $E_0$ is its unique contracted exceptional curve. If $\widehat R_0\subset S_0$
is the reduced ramification divisor of $\pi_0$, and $R\subset V$ is its strict transform, then
$$\nu^*\widehat R_0=R+E_0,\qquad H\equiv R+E_0.$$
The coefficient of $E_0$ is one by intersecting with $E_0$: the strict transform meets it at two
points. The numerical identities are
$$H^2=16,\quad H.E=4,\quad H.E_0=0,\quad E_0^2=-2,$$
$$R^2=(H-E_0)^2=14,\qquad R.E_0=2,\qquad R.E=4.$$
The curve $R+E_0$ is reduced SNC: away from $p$ the branch is smooth, and the two node branches
meet $E_0$ transversely at two distinct points. In particular, $\sigma$ does not fix $E_0$ via the
deck involution $\delta$; the pointwise fixed curve belongs to $\sigma$ itself.

## 3. The resolved quotient and its exact discrepancies

Write
$$\psi:V\longrightarrow W=V/\sigma,$$
and let $D=\psi(E)$, $C_0=\psi(E_0)$, and $R_W=\psi(R)$. The quotient is smooth along $C_0$ because
$\sigma$ fixes $E_0$ pointwise. At each of the four fixed points on $E$ it has an $A_1$ singularity;
elsewhere the action is free. At each boundary $A_1$, $D$ is the smooth non-Cartier Weil divisor
obtained by quotienting a line through the origin of $\mathbf A^2$ by $(u,v)\mapsto(-u,-v)$.

In codimension one the ramification formulae give
$$\psi^*C_0=2E_0,\qquad \psi^*D=E,\qquad \psi^*R_W=R,$$
$$K_V=\psi^*(K_W+\tfrac12C_0),\qquad
K_V+E=\psi^*(K_W+D+\tfrac12C_0).$$
As a check, and for later intersections,
$$C_0^2=\frac{(2E_0)^2}{2}=-4,\qquad R_W^2=\frac{R^2}{2}=7,$$
$$R_W.C_0=R.E_0=2,\qquad R_W.D=\tfrac12R.E=2.$$
The log class and polarizing class therefore satisfy
$$\psi^*\big(K_W+D+\tfrac{1+\varepsilon}{2}C_0+\varepsilon R_W\big)
=K_V+E+\varepsilon H. \tag{1}$$

The resolved pair
$$\left(W,D+\frac{1+\varepsilon}{2}C_0+\varepsilon R_W\right)$$
is dlt and hence log canonical (not klt as a whole pair, because the conductor coefficient is one). Indeed $C_0+R_W+D$ is SNC away from the four boundary $A_1$'s: $C_0$ is disjoint
from $D$, the two branches of $R_W$ cross $C_0$ transversely at distinct points, and $R_W$ is
transverse to $D$ away from the fixed points of $\sigma$. At an $A_1$ point, if $\rho:U\to W_{
\mathrm{loc}}$ is the minimal resolution with exceptional $(-2)$-curve $F$, then
$$\rho^*K_W=K_U,\qquad \rho^*D=D'+\tfrac12F,\qquad
\rho^*(K_W+D)=K_U+D'+\tfrac12F.$$
Here $D'+F$ is SNC; the second equality follows by intersecting with $F$. This explicitly verifies
the dlt condition and that $K_W+D$ has Cartier index two at each such point.

## 4. Contraction to the $\tfrac14(1,1)$ model

Let $\mu:W\to Q$ contract $C_0$. Simultaneously contracting $E_0$ identifies $Q$ with $S_0/\sigma$.
At the image of $p$, the quotient is precisely $\tfrac14(1,1)$. To see this, use the local smooth
presentation of the $A_1$ cover:
$$\mathbf A^2_{u,v}/(u,v)\sim(-u,-v)\simeq(xy-z^2=0),\qquad
(x,y,z)=(u^2,v^2,uv).$$
The action of $\sigma$ lifts as $(u,v)\mapsto(iu,iv)$. Together with the presentation involution
this gives $\mu_4$ acting diagonally with weights $(1,1)$ on $\mathbf A^2$. There is no unspecified
local quotient chart in this construction.

The two discrepancy identities are
$$K_W=\mu^*K_Q-\tfrac12C_0, \tag{2}$$
$$\mu^*R_Q=R_W+\tfrac12C_0,\qquad R_Q:=\mu_*R_W. \tag{3}$$
Equation (2) follows by intersecting with $C_0$, using $K_W.C_0=2$ and $C_0^2=-4$. Equation (3)
follows similarly from $R_W.C_0=2$. The boundary is unaffected since $C_0\cap D=\varnothing$.
Combining (1)--(3) gives the exact log-crepant comparison
$$\mu^*\big(K_Q+D_Q+\varepsilon R_Q\big)
=K_W+D+\frac{1+\varepsilon}{2}C_0+\varepsilon R_W. \tag{4}$$
There is no branch divisor through the $\tfrac14(1,1)$ point on $Q$; the fixed curve has become
$C_0$ on the resolution $W$.

Define
$$L=R_W+\tfrac12C_0.$$
Then $\psi^*L=H$, $L^2=8$, and $\mu^*R_Q=L$. Thus $R_Q$ is $\mathbf Q$-Cartier of index at most two.
It is ample: pulling it back under the finite quotient $S_0\to Q$ gives the ample class $\pi_0^*M$.
Equivalently, $H$ is big and nef with exactly the contracted null curve $E_0$.

The pullback class $K_Q+D_Q$ is numerically trivial; more precisely the finite-cover calculation gives
$2(K_Q+D_Q)\sim0$ on the normalized component. Since $C_0\cap D=\varnothing$, the same four boundary
$A_1$ quotient points and their coordinates on $D\cong E/\sigma\cong\mathbf P^1$ survive contraction.

## 5. Flat normalized stable pairs and the volume comparison

For every $t\in\Delta$, put
$$Z_t=S_t/\sigma,\qquad D_t=E/\sigma,\qquad R_{Z_t}=q_t(\widehat R_t),$$
where $q_t:S_t\to Z_t$ is the quotient and $\widehat R_t$ is the double-cover ramification. The
quotient is unramified at a generic point of $\widehat R_t$, so $q_t^*R_{Z_t}=\widehat R_t$ as a
$\mathbf Q$-Cartier class. On $t=0$ this agrees with the $R_Q$ of the previous section. The quotient
pair is
$$(Z_t,D_t+\varepsilon R_{Z_t}).$$
For $t\neq0$ it is log canonical by the same boundary $A_1$ computation and the SNC intersection of ramification
with $E$; for $t=0$ it is log canonical by (4) and the resolved dlt pair. Its interior is klt, while the
reduced conductor has coefficient one. Since each surface is normal, these pairs are slc with their reduced
conductor included. In all cases $R_{Z_t}$ is an ample
$\mathbf Q$-Cartier divisor and $2(K_{Z_t}+D_t)\sim0$. Consequently
$$K_{Z_t}+D_t+\varepsilon R_{Z_t}\equiv\varepsilon R_{Z_t}$$
is ample, and these are normalized log-stable pairs.

Taking $\sigma$-invariants commutes with base change in characteristic zero. The Reynolds decomposition
also shows that the quotient of this flat double-cover family is flat. The boundary $E/\sigma$ and the
quotient ramification divisors are flat over $\Delta$; after a Veronese multiple the log polarizations
form a flat family of Cartier divisors. Hence the two presentations at $t=0$ are not unrelated examples:
$Q=Z_0$ is the central member of the same quotient family whose other members are smooth-cover quotients.

Finally,
$$R_{Z_t}^2=\frac{\widehat R_t^2}{2}=\frac{16}{2}=8,$$
so every normalized log volume equals
$$\big(K_{Z_t}+D_t+\varepsilon R_{Z_t}\big)^2=8\varepsilon^2. \tag{5}$$
At $t=0$, the same computation follows from (4), because
$$(K_V+E+\varepsilon H)^2=16\varepsilon^2$$
and $V\to Q$ has generic degree two. If one instead uses the divisor
$K_W+D+\tfrac12C_0+\varepsilon R_W$ on the resolved quotient, one obtains $7\varepsilon^2$. That divisor
is **not** the pullback of the contracted stable log divisor: equation (4) requires the coefficient
$(1+\varepsilon)/2$, not $1/2$, on $C_0$. This is an explicit resolved-pair versus contracted-pair
comparison with different naive log volumes and an actual common stable family.

## 6. The general effectivity obstruction, stated without overreach

The following elementary restriction explains why the concrete root $E_0$ must be contracted when
comparing with the generic Enriques lattice action. Let $X$ be a smooth projective surface, let
$C\subset X$ be an effective curve of class $\alpha$ with $\alpha^2=-2$, and put
$w_\alpha(x)=x+(x.\alpha)\alpha$. No automorphism of $X$ acts on $\operatorname{NS}(X)$ as $w_\alpha$:
it would send the effective class $\alpha$ to $-\alpha$, whereas $-\alpha$ has negative degree against
an ample divisor. More generally, if $h$ is an automorphism fixing $\alpha$, no automorphism $g$ can
satisfy $g^*=w_\alpha h^*$ on $\operatorname{NS}(X)$, since again $g^*\alpha=-\alpha$.

Thus the identity $I_{\mathrm{Co}}=w_\alpha I_{\mathrm{En}}$ cannot be read as two regular automorphisms
with unchanged actions on a smooth model carrying the effective root. In the equations above the
resolution carries the regular involution whose fixed curve is $E_0$, while the $\alpha$-reflection is
implemented by degeneration/contraction, not by an automorphism of $V$. Blowing up blindly does not
remove this argument: one must specify the transformed class and actual geometric action. Conversely,
the equations prove that a fixed effective $(-2)$-root by itself is not an obstruction to a regular
Coble-type involution on the minimal resolution or on its $A_1$ contraction.

## 7. Exact residual for cusp 245 and the original Type II/III programme

The proved object is an explicit flat family of anticanonical components, with regular $\delta,\sigma$,
a fixed effective root at $t=0$, and both quotient stable-pair models. The companion file performs the
actual second-end gluing and nonnormal conductor contraction. Neither is presented as a proof of the
marked cusp-$245$ theorem. In particular, the following remain separate:

1. identifying the constructed component period and the root $E_0$ with the prescribed $\alpha_{10}$,
and proving that the explicitly glued central object occurs in the marked cusp-$245$ family;
2. constructing the total two-end Kulikov smoothing through this central object, with all the displayed
involutions and branch/polarization extensions, rather than only the component deformation used here;
3. comparing the explicit central gluing parameters and stable pair to the cusp-$245$ stable curve;
4. Type III realization, exhaustion, and all remaining global stable-component classifications.

Nothing in Sections 1--6, or in the companion central construction, is conditional on those assertions,
and none of them is silently inferred from the lattice or from the $\mathbf F_4$ label.

## Computational verification

`verify_fixed_root.py` uses exact polynomial arithmetic to check reciprocity, the gcd and resultant
inputs, the node coefficients, all intersection-number substitutions, and the $8$-versus-$7$ volume
calculation. Its successful output is in `verify_fixed_root.out`.
