# Gluing the explicit fixed-root component to a zero-polarization end

This file continues `fixed-root-component.md`. Notation from Sections 1--5 of that file is used without
repetition. The goal is a fully explicit central SNC surface with the effective fixed root, its two regular
involutions, the glued effective polarization, and the scheme-theoretic contracted conductor. This is an
abstract Type-II-shaped central construction; no cusp marking or Kulikov smoothing is inferred.

## 1. A second anticanonical model of the same elliptic curve

On the elliptic boundary $E$ of $S_t$ write
$$p_1:E\longrightarrow C=\mathbf P^1$$
for the double cover induced by $\pi_t:E\to C$, and $L_1=p_1^*\mathcal O(1)$. The deck involution is
the restriction of $\delta$. Both $\delta$ and $\sigma$ restrict to elliptic involutions with fixed points.
Choose an origin on $E$. Their product is a nonzero translation $T\in E[2]$: commutativity makes it
a translation, and it has order two. Choose
$$0\neq\eta\in E[2],\qquad \eta\neq T,$$
and put
$$L_2=L_1\otimes\eta,\qquad p_2:E\longrightarrow\mathbf P^1$$
where $p_2$ is the complete degree-two pencil $|L_2|$. Its deck involution is $h=t_\eta\delta$. Both pencils
are basepoint free by Riemann--Roch. Since $\delta,\sigma,t_\eta$ commute, both involutions descend under
both pencils.

The product map
$$i=(p_1,p_2):E\longrightarrow W=\mathbf P^1\times\mathbf P^1$$
is a closed embedding. It is injective: equality in both coordinates for two distinct points would require
$y=\delta x$ and $y=t_\eta\delta x$, impossible because $t_\eta$ has no fixed point. Its differential is
injective because $\operatorname{Fix}\delta$ and $\operatorname{Fix}h$ are disjoint; a common point would
again imply $t_\eta x=x$. Its image has bidegree $(2,2)$, hence is anticanonical. I identify $E$ with this
image. The restriction and normal-bundle identities are
$$K_W=-E,\qquad \mathcal O_W(E)|_E=L_1^2\otimes L_2^2=L_1^4,$$
because $\eta$ is $2$-torsion.

## 2. Induced involutions and the matching effective polarization

Write $\bar\delta,\bar\sigma$ for the product involutions induced on $W$. Under the first projection
$\bar\delta$ is trivial and $\bar\sigma$ is nontrivial. Under the second projection both are nontrivial:
a trivial quotient action would make $\sigma$ fix a generic pencil fibre pointwise, while the alternative
$\sigma x=\delta x$ is impossible since $\delta\sigma=T$ is fixed-point free; the same argument applies
to the second pencil, with $\delta\sigma$ again involved after coordinate inversion.

Consequently $\bar\delta$ has two divisorial fixed fibres of the second projection, while $\bar\sigma$ has
four isolated fixed points on $W$. All four lie on $E$ and are its four $\sigma$-fixed points. Indeed,
if a projected point is fixed by $\bar\sigma$, either the point upstairs is $\sigma$-fixed or the two
members of its pencil fibre are exchanged by $\sigma$; the latter would give a fixed point of a nonzero
translation, $\delta\sigma$ or $h\sigma=t_\eta T$, which is impossible. Counting two quotient fixed points
from each pencil proves the assertion.

Define $R_W$ to be the union of the two $\bar\delta$-fixed fibres. It is the divisorial fixed locus of
$\bar\delta$. Each fibre meets $E$ transversely, and the total intersection consists of the four
$\delta$-fixed points of $E$. The line bundle and effective-divisor restrictions match those from the
marked component:
$$\mathcal O_W(R_W)|_E=p_2^*\mathcal O(2)=L_2^2=L_1^2,$$
$$R_W|_E=\operatorname{Fix}(\delta|_E)=\widehat R_t|_E.$$
On the fixed-root resolution $V$ at $t=0$ the Cartier class $H=R+E_0$ has exactly this same restriction,
because $E_0\cap E=\varnothing$.

The two normal degrees are
$$\deg N_{E/V}=E^2=-8,\qquad
\deg N_{E/W}=\deg L_1^4=4\deg L_1=8.$$
More intrinsically, on the fixed-root end $N_{E/V}=L_1^{-4}$, whereas on $W$ it is $L_1^4$. Thus
$$X_0=V\cup_E W$$
is reduced SNC with one elliptic double curve and satisfies the two-component d-semistability identity.
The divisors $H$ and $R_W$ glue to an effective Cartier divisor $\mathscr R_0$, with its section, after
choosing the line-bundle isomorphism determined by their common effective restriction. It is nef on both
components and has total square $16+0=16$. At $t\neq0$ the same construction with $S_t$ in place of $V$
gives $X_t=S_t\cup_E W$, with no resolution required.

The involutions $\delta,\sigma$ on the marked component glue to those on $W$ because they preserve $E$
and induce the same automorphisms there. The effective polarization is preserved by both. At $t=0$ the
fixed locus of $\sigma$ on $X_0$ is the effective root $E_0$ together with the four points of $E$; at
$t\neq0$ it consists only of the latter four points.

## 3. The contraction is the Ferrand pushout along $p_2$

Set $P=\mathbf P^1$ to be the target of the second pencil $p_2:E\to P$. The marked component already
satisfies $H=\nu^*A$ on $t=0$, with $A=\pi_0^*M$ ample on $S_0$; for $t\neq0$, $A=\pi_t^*M$ is already
ample on $S_t$. On $W$, $R_W$ is the pullback of $\mathcal O_P(2)$.

For large $m$, restriction
$$H^0(S_t,mA)\longrightarrow H^0(E,L_1^{2m})$$
is surjective by Serre vanishing (and $H^0(V,mH)=H^0(S_0,mA)$ at $t=0$). Projection formula on $W$ gives
$$H^0(W,mR_W)=p_2^*H^0(P,\mathcal O_P(2m)).$$
Therefore a section on the glued surface, equivalently two sections with equal restriction to $E$, is
exactly a section on $S_t$ whose restriction to $E$ comes from the complete linear system
$|\mathcal O_P(2m)|$. Large sections separate all information on $S_t$ except the root resolution on $t=0$,
and on $E$ they collapse exactly the $p_2$-fibres. On $W$ they reproduce the morphism to $P$.

Thus the glued polarization is semiample and its image has normalization $S_t$. More precisely, let
$$\bar X_t=S_t\amalg_{p_2}P$$
be the Ferrand pushout of the closed immersion $E\hookrightarrow S_t$ along the finite map $p_2$.
Stacks Project Proposition 37.67.3 (tag 0E25) applies: the fibres of $p_2$ have affine neighbourhoods in
the projective surface $S_t$. Its structure sheaf is
$$\mathcal O_{\bar X_t}=\nu_*\mathcal O_{S_t}\times_{(p_2)_*\mathcal O_E}\mathcal O_P,$$
and the natural morphism $S_t\to\bar X_t$ is integral, in fact finite here. The line bundle obtained from
$A$ and $\mathcal O_P(2)$ by matching their restrictions has ample pullback under this finite morphism,
hence is ample. The preceding section calculation identifies its full linear systems with those of the
glued polarization. Consequently the stable contraction is exactly this pushout, not a set-theoretic
identification imposed after the fact.

At $t=0$ it contracts the fixed root on $V$ to the $A_1$ of $S_0$ and contracts $W$ to $P$. No other
curve on the retained normalization is exceptional, since $A$ is ample on $S_0$.

### Local rings and reduced conductors

The conductor on the normalization $S_t$ is $E$ with its reduced structure. Indeed the conductor ideal
contains $\mathcal I_E$, and a strictly larger ideal would give a nonzero ideal of the quadratic function
field extension $\mathbf C(E)/\mathbf C(P)$ contained in $\mathbf C(P)$, impossible at its generic point.
The same argument gives the reduced conductor $P$ downstairs.

Away from the four $h$-fixed points, the pushout is an ordinary double crossing. At an $h$-fixed point,
choose a local parameter $u$ on $E$ with $p_2^*s=u^2$, and a transverse parameter $v$ on $S_t$. The
completed local ring is
$$\mathbf C[[u^2]]+v\mathbf C[[u,v]]\cong
\mathbf C[[s,v,r]]/(r^2-sv^2),\qquad r=uv.$$
Its normalization is $\mathbf C[[u,v]]$, and the two conductor ideals are $(v)$ upstairs and $(v,r)$
downstairs. Hence $\bar X_t$ has precisely four pinch points on its conductor. Adjunction on the
normalization gives trivial dualizing sheaf; the same pinch-point residue computation verifies it locally.

## 4. Quotient of the contraction and its complete singularity list

The induced involutions on $W$ descend to $P$. Taking quotients commutes with the Ferrand pushout:
invariants are exact in characteristic zero and preserve the matching relations in the structure-sheaf
fibre product. Therefore
$$\bar Z_t:=\bar X_t/\sigma=Z_t\amalg_{D\to \bar P}\bar P,$$
where
$$Z_t=S_t/\sigma,\qquad D=E/\sigma,\qquad \bar P=P/\bar\sigma,$$
and $D\to\bar P$ is the degree-two map induced by $p_2$. Both $D$ and $\bar P$ are rational. The deck
involution of $D\to\bar P$ is $\bar h$. Since $h\sigma=t_\eta T$ is a nonzero translation, the fixed
points of $h$ and of $\sigma$ on $E$ are disjoint.

This gives the following complete list.

* **Four pinch points on $\bar X_t$.** They are exchanged in pairs by $\sigma$, so $\bar Z_t$ has two
pinch points. Their completed rings are the one already displayed, and their canonical Cartier index is one.
* **Two index-two crossing points on $\bar Z_t$.** The four $\sigma$-fixed points of $E$ form two
$h$-orbits. Away from the pinch points the local equation of $\bar X_t$ is $ab=0$. At a $\sigma$-fixed
point each branch is preserved, and linearization gives simultaneous negation of the two normal
coordinates and the conductor coordinate. The quotient is
$$(ab=0)/(a,b,s)\sim(-a,-b,-s),$$
the local model of AEGS Proposition 4.8, equation (6). Its normalization has two $A_1$'s. The residue
character is $-1$, while its square descends, so its dualizing class has exact local index two. The four
points map to two such quotient crossings after identifying by $h$.
* **The root point on $\bar Z_0$.** In addition to the preceding conductor singularities, $\bar Z_0$ has the unique interior $\tfrac14(1,1)$ point constructed on $Z_0$ in `component.md`. The conductor pushout is an isomorphism off $D$, so it preserves a neighborhood of this root point; $\bar Z_0$ is not globally equal to its normalization $Z_0$. There is no such
point for $t\neq0$.

There are no other non-Gorenstein or non-SNC points: off $E$ and off the central root each component is
smooth and $\sigma$ is free, and exchanged singular points have the same completed local ring.

On the normalization $Z_t$, the reduced conductor is $D_t$; no second copy is added. The quotient branch
curves are empty in codimension one on $\bar X_t$ (the fixed root is exceptional only on the resolution),
while the separate $\delta$-ramification supplies the polarizing divisor. It glues over the conductor
because the effective restrictions were matched before contraction. Write $\bar R_t$ for its descent.
The preceding local list and the normalized computation
$$2(K_{Z_t}+D_t)\sim0,$$
together with the pinch-point residue calculation, give that $2K_{\bar Z_t}$ and $2\bar R_t$ are Cartier
after reflexive/Veronese multiples, and that $K_{\bar Z_t}$ is numerically trivial.

The pair
$$(\bar Z_t,\varepsilon\bar R_t)$$
is slc. Away from the displayed points this is immediate; at the two kinds of conductor point it follows
from the explicit hypersurface and quotient equations, and at the retained normalization it is the log
canonical pair $(Z_t,D_t+\varepsilon R_{Z_t})$ already proved. Its log canonical divisor is
$\varepsilon\bar R_t$ up to torsion. The finite cover from the pushout of $S_t$ has pullback of $\bar R_t$
equal to the ample glued polarization, so $\bar R_t$ is ample. Equivalently, its normalization restriction
is the ample $R_{Z_t}$ and the conductor is allowed by the same finite-cover descent. These are therefore
abstract KSBA-stable pairs with one retained normalized surface component and the displayed scheme-theoretic
conductor.

Volume is computed on normalization, including the reduced conductor once:
$$\big(K_{\bar Z_t}+\varepsilon\bar R_t\big)^2
=\big(K_{Z_t}+D_t+\varepsilon R_{Z_t}\big)^2=8\varepsilon^2.$$
The four distinguished $\sigma$-branch points on $D_t$ survive contraction and recover the original
elliptic double cover $E\to D_t$. On the unnormalized conductor $\bar P$, the four points comprise two
pinch values and two index-two crossing values. The branched double cover defined by those four points is
$E/(h\sigma)$, not $E$: $h\sigma$ is the fixed-point-free translation $t_\eta T$. This is why period recovery
must use the normalization conductor, not simply a four-tuple on the unnormalized curve.

## 5. Scope of the central construction

The equations supply a genuine effective root, a regular action on $V\cup_E W$, glued effective branch and
polarization data, a dlt resolution on the retained normalization, all contractions, and the stable
conductor scheme with its singularities. The remaining assertion needed for cusp $245$ is geometric
realization: one must prove that this glued central object (or a precisely identified modification) is
the central fibre of the marked cusp-$245$ family, identify $E_0$ with $\alpha_{10}$, and extend the
construction to the smoothing. No such identification follows from the $\mathbf F_4$ equation alone.
The abstract stable pairs above are not asserted to exhaust any Type II/III locus.
