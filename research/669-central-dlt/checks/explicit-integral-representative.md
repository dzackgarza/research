# A same-$K$ integral branch model, its exact central cover, and the scalar square class

Write \(\mu N_0\) for the logarithm of the supplied algebraic family, with
\(\mu=m\) the full multiplier recorded in
[typeii-central-constraint.md](typeii-central-constraint.md).

## Status

This note works on the accepted cusp-245 one-node Horikawa family. It does not choose another K3 family, classify Kulikov types, or make a base change.

There are two different normalization questions:

* In the direct-projective frame of `@prop:one-node-family`, the branch section is normalized to have value $1$ at an off-branch fixed corner $q$. In that frame a diagonal quotient gauge gives an explicit integral representative over the **same** $K=\mathbf C((t))$ with $v=0$, $\delta=0$, and $f_0=X_0^4Y_0^4$. The generic marked pair and exact $\mu N_0$ are unchanged. Its central cover is reduced but not SNC.
* This does **not** evaluate the least valuation of the original section in an arbitrary, ungauged frame. For that original section the missing datum remains its Laurent coefficient vector. In particular, one must not infer the new representative's parity by an odd scalar strip: an odd quadratic twist changes the full monodromy.

## 1. Coordinates and the actual one-node normalization

Let
$$Y=\mathbf P^1_{[X_0:X_1]}\times\mathbf P^1_{[Y_0:Y_1]},\qquad
\tau([X_0:X_1],[Y_0:Y_1])=([X_0:-X_1],[Y_0:-Y_1]).$$
Use the $\tau$-invariant monomials
$$m_{ij}=X_0^{4-i}X_1^iY_0^{4-j}Y_1^j,
 \qquad 0\le i,j\le4,\quad i+j\equiv0\pmod2.$$
They form the monomial basis of $V=H^0(Y,\mathcal O_Y(4,4))^\tau$. Write the actual branch section as
$$F=\sum_{i+j\ \mathrm{even}}a_{ij}(t)m_{ij},\qquad a_{ij}\in K.$$
Only finitely many coefficients are nonzero, and each has finite $t$-order.

Choose the corners as follows:
$$q=([1:0],[1:0]),\qquad p=([0:1],[0:1]).$$
Thus $a_{00}=F(q)$ and $a_{44}=F(p)$. Here $p$ is the persistent node and $q$ is the off-branch corner used in the proof of `@prop:one-node-family`. That proposition states, in its displayed normalization step, that the coefficient at $q$ never vanishes on the one-node locus and is normalized to one. Hence in that direct-projective presentation
$$a_{00}=1,\qquad a_{44}=0.$$
Incidence at neither of the other two fixed corners gives $a_{04},a_{40}\neq0$. Nondegeneracy of the node is a condition on $a_{24},a_{33},a_{42}$; none of those coefficients is needed for the clearing theorem below.

The normalization must be traced through the accepted period descent, rather than ascribed to the bare period theorem. On the universal cover of the punctured arc, the B24 geometric reconstruction and `@prop:one-node-family` provide local direct-projective equations normalized by value one at $q$. Suppose another such local equation is compared by an isomorphism of marked cover tuples. If its cover coordinate differs by $b$, comparison at the normalized corner gives $b^2=1$; hence the two normalized branch **sections**, not merely their projective classes, agree under the tuple comparison. The fixed node fixes $p$. A quotient automorphism commuting with $\tau$ can only preserve or exchange the two fixed points in each factor; preserving $p$ rules out each exchange, so the residual gauge fixes $q$ and the other corners as well. Thus the locally normalized equations glue on the universal cover. The specified deck isomorphism used to descend the accepted arc is such a marked-tuple comparison and therefore preserves the normalized branch section. Thus $a_{00}=1$ on the descended arc. The cover coordinate and full lift are retained separately from the accepted family; a possible sign of that coordinate is invisible in the branch section and is not being inferred from the normalization. Different global quotient trivializations give precisely the gauge choices analyzed next.

If one deliberately forgets that descended normalization and starts with an arbitrary cover section, the unnormalized formula in Section 3 still applies; no assertion about the bare period map is needed there.

## 2. Diagonal quotient gauge preserves every accepted generic datum

For $a,b\in\mathbf Z$, let
$$G_{a,b}([X_0:X_1],[Y_0:Y_1])
 =([X_0:t^aX_1],[Y_0:t^bY_1]).$$
This is a $K$-automorphism of $Y$, fixes $p$ and $q$, commutes exactly with $\tau$, and pulls back the branch section by
$$\boxed{\quad G_{a,b}^*F
 =\sum_{i,j}a_{ij}t^{ai+bj}m_{ij}.\quad}\tag{2.1}$$

Let $\mathfrak C(F)$ be the singular double cover with algebra coordinate $z^2=F$, and use the same square root $\mathcal O_Y(2,2)$ after pullback. The pullback square for $G_{a,b}$ gives a $K$-isomorphism
$$\Psi_{a,b}:\mathfrak C(G_{a,b}^*F)\xrightarrow{\sim}\mathfrak C(F),
 \qquad (y,z)\longmapsto(G_{a,b}(y),z).\tag{2.2}$$
Its inverse is defined over $K$; no square root of $t$ and no substitution $t=s^r$ occurs.

The involutions on the new cover are again
$$\iota_{\mathrm{dP}}:(y,z)\mapsto(y,-z),\qquad
 \iota_{\mathrm{Co}}:(y,z)\mapsto(\tau y,-z).$$
Indeed $G_{a,b}$ commutes with $\tau$, so these are precisely the pullbacks by $\Psi_{a,b}$ of the two actual involutions. They commute. Since $G_{a,b}^*\mathcal O(1,1)\simeq\mathcal O(1,1)$, the degree-four class $H$ is preserved. The fixed node $p$ is fixed, so $\Psi_{a,b}$ lifts to the minimal $A_1$ resolutions, identifies their exceptional conics, and intertwines the resolved involutions. Consequently the pointwise-$\iota_{\mathrm{Co}}$-fixed conic $E$ and the genus-eight ramification curve $R=2H-E$ are transported as divisors, not merely as numerical classes.

These isomorphisms are relative over the punctured arc. They therefore identify the Gauss--Manin local systems, both flat actions, $H$, $E$, and $R$. Transporting the accepted full marking through (2.2) leaves its monodromy logarithm exactly $\mu N_0$; it is not multiplied or replaced by a quadratic twist. The generic pair $(R,E)$ and $B_\kappa=R+\kappa E$ are preserved literally under this identification.

## 3. Clearing gives a computable integral representative

Assume first the actual one-node normalization $a_{00}=1$. Put
$$n_{ij}=\operatorname{ord}_t a_{ij}\in\mathbf Z$$
for each nonzero coefficient. Choose a positive integer $M$ such that
$$M(i+j)>-n_{ij}$$
for every nonzero coefficient other than $a_{00}$. This is possible because the set is finite and $i+j\ge2$ for every non-$q$ invariant monomial. Use the symmetric gauge $G_M=G_{M,M}$.

By (2.1),
$$F_M:=G_M^*F=\sum_{i,j}a_{ij}t^{M(i+j)}m_{ij}$$
has its $q$-coefficient equal to $1$ and every other nonzero coefficient of strictly positive order. Hence its least coefficient order is exactly zero, and it is already primitive and integral over $R=\mathbf C[[t]]$:
$$\boxed{\quad v(F_M)=0,\qquad \delta(F_M)=0,\qquad
 F_M(0)=m_{00}=X_0^4Y_0^4.\quad}\tag{3.1}$$
No coefficient of the original $F$ has to be guessed. The integer $M$ can be computed directly as soon as the original Laurent orders are supplied.

The desired same-$K$ finite flat integral cover is therefore
$$\boxed{\quad \mathfrak C_M=\underline{\operatorname{Spec}}_{Y_R}
 (\mathcal O_{Y_R}\oplus\mathcal O_Y(-2,-2)w),
 \qquad w^2=F_M.\quad}\tag{3.2}$$
Its $K$-fibre is the accepted singular one-node cover by (2.2), including the two regular actions, the generic marked pair and exact $\mu N_0$. The double-cover formula gives
$$\omega_{\mathfrak C_M/R}\simeq
 \pi^*(\omega_{Y_R/R}\otimes\mathcal O_Y(2,2))\simeq\mathcal O.$$
This is a genuine same-$K$ integral representative, with no forbidden ramified base change.

### Unnormalized version

If one uses a frame with $A:=a_{00}=F(q)\in K^\times$ rather than $A=1$, the same proof still gives a precise formula. Put $r=\operatorname{ord}A$ and choose $M$ so every other nonzero coefficient of $G_M^*F$ has order strictly greater than $r$. Then
$$v(G_M^*F)=r,\qquad \delta=r\bmod2,\qquad
 f_0=A_rX_0^4Y_0^4,$$
where $A_r=(t^{-r}A)(0)\in\mathbf C^\times$. Thus the off-corner value controls the cleared representative. The normalization $A=1$ is exactly what makes this representative completely numerical.

This formula also locates the remaining indeterminacy of an **arbitrary original frame**: B24/B25 and the contact-one tube calculation do not list its $a_{ij}(t)$, so they do not compute its original $v$ or its original leading sum. The displayed $F_M$ is a valid replacement presentation of the same family, not a computation of the ungauged original $v$.

## 4. Every central component and singularity of the cleared branch

Write $L_X=V(X_0)$ and $L_Y=V(Y_0)$, rulings of respective types $(1,0)$ and $(0,1)$. Equation (3.1) gives the exact branch divisor
$$\boxed{\quad \operatorname{div}(F_M(0))=4L_X+4L_Y.\quad}\tag{4.1}$$
There are no other central branch components. The branch is singular and nonreduced along every point of $L_X\cup L_Y$: away from their intersection, its local equation is respectively $x^4u$ or $y^4u$ with $u$ a unit. The two lines meet at the original fixed-node corner $p$, where, with $x=X_0/X_1$ and $y=Y_0/Y_1$,
$$F_M(0)=x^4y^4.\tag{4.2}$$
Thus the central branch has multiplicity $8$ at $p$ and nonreduced multiplicity $4$ along each of its two supports. This is the full central singularity/nonreduced-component statement for $f_0$; no ordinary-ADE assumption is made.

The central cover itself has the global factorization
$$w^2-X_0^4Y_0^4=(w-s)(w+s),\qquad s:=X_0^2Y_0^2.\tag{4.3}$$
Here $s$ is a section of $\mathcal O_Y(2,2)$. The two factors are distinct and nonassociated in every regular local ring, so the central hypersurface is **reduced**, despite the nonreduced branch. It has two irreducible components
$$D_\pm:V(w\mp s)\cong Y.$$
Their scheme-theoretic intersection is $w=s=0$. Restricted to either component it is
$$\operatorname{div}(s)=2L_X+2L_Y,$$
which is nonreduced. Consequently the central cover is not SNC. At generic points of $L_X$ or $L_Y$ its local equation $w^2=x^4$ or $w^2=y^4$ shows the failure of normal crossings directly.

The two actions remain explicit:
$$\iota_{\mathrm{dP}}(y,w)=(y,-w),\qquad
 \iota_{\mathrm{Co}}(y,w)=(\tau y,-w).$$
Because $\tau^*s=s$, each of these two involutions exchanges $D_+$ and $D_-$; their product $(y,w)\mapsto(\tau y,w)$ preserves each component. In particular this reduced central model is not being mistaken for the desired regular Kulikov filling.

## 5. Fixed-node resolution: the exact central strict branch and root transport

The standard fixed-node modification in the accepted construction can be applied directly to (3.2). Let
$$b:\widetilde Y_R=\operatorname{Bl}_{p(R)}Y_R\to Y_R$$
with exceptional divisor $\varepsilon\simeq\mathbf P^1_R$. Since $F_M$ vanishes to order at least two along $p(R)$, define
$$\overline F_M=b^*F_M/\varepsilon^2.$$
The resolved cover is the finite flat double cover over $\widetilde Y_R$ with square root
$$M=b^*\mathcal O_Y(2,2)(-\varepsilon),\qquad u^2=\overline F_M.$$
Over $K$ this is the accepted resolved one-node K3 cover. Both involutions lift; in the chart $y=xY$, $w=xu$ they are
$$\iota_{\mathrm{dP}}:(x,Y,u)\mapsto(x,Y,-u),\qquad
 \iota_{\mathrm{Co}}:(x,Y,u)\mapsto(-x,Y,u).$$
The latter fixes $\varepsilon=\{x=0\}$ pointwise. Pulling back $\varepsilon$ gives the effective root family $E$, finite flat of degree two over $\varepsilon$; it is therefore flat over $R$. This transports the effective root, not just its cohomology class.

For the cleared central section, the exact strict branch divisor is
$$\boxed{\quad \operatorname{div}(\overline F_M(0))
 =4\widetilde L_X+4\widetilde L_Y+6\varepsilon_0.\quad}\tag{5.1}$$
Indeed $F_M(0)$ has multiplicity $8$ at $p$, and subtracting $2\varepsilon_0$ leaves coefficient $6$ on the exceptional divisor. Equivalently, in the two blow-up charts its equations are
$$x^6Y^4\quad(y=xY),\qquad X^4y^6\quad(x=Xy).$$
Moreover
$$\overline F_M(0)=\overline s^2,
 \qquad \overline s=b^*s/\varepsilon,$$
so the resolved central cover is still reduced, with two components isomorphic to $\widetilde Y_0$, whose intersection restricts on either component to
$$\operatorname{div}(\overline s)=2\widetilde L_X+2\widetilde L_Y+3\varepsilon_0.$$
This is an explicit reduced, $K$-trivial, two-action model with effective root transport, over the original trait. It is still not regular SNC; (5.1) records every remaining central branch multiplicity on this model.

For completeness, the accepted classes on the resolved model are
$$A=2H-E=\pi^*M,\qquad B_\kappa=(1-\kappa)A+2\kappa H.$$
To check central ampleness explicitly, $M_0=-K_{\widetilde Y_0}$ has $M_0^2=7$ and $M_0\cdot\varepsilon_0=1$. For the strict transform $C$ of an $(a,b)$-curve of multiplicity $m$ at $p_0$, absence of a ruling component gives $m\le\min(a,b)$ and hence
$$M_0\cdot C=2a+2b-m>0;$$
a strict ruling through $p_0$ has $M_0$-degree $2-1=1$. Thus Nakai--Moishezon, in its proper-surface form (positive self-intersection and positive degree on every irreducible curve), proves $M_0$ ample. The central double-cover map is finite, so $A_0=\pi_0^*M_0$ is ample. Also $H_0$ is pullback of the nef class $\mathcal O(1,1)$. Consequently $B_{\kappa,0}=(1-\kappa)A_0+2\kappa H_0$ is ample for $0<\kappa<1$, and
$$B_\kappa\cdot E=(1-\kappa)(A\cdot E)=2(1-\kappa)>0.$$
Thus the retained root is not contracted by a morphism associated to a positive basepoint-free multiple of $B_\kappa$. This positivity and adapted-chamber input is now available before any section-ring argument; no stable Proj is asserted here.

### An effective invariant adapted divisor on this central model

Fix rational $0<\kappa<1$. After replacing it by a positive multiple, $dB_\kappa$ is Cartier, relatively ample, and relatively basepoint-free over $R$; after a further positive multiple it carries a linearization of the finite group $G=\langle\iota_{\mathrm{Co}},\iota_{\mathrm{dP}}\rangle$. Take one closed point on each irreducible central surface component and on each irreducible positive-dimensional component of the central singular locus, and include every designated zero-dimensional singular stratum. Close this finite set under $G$.

Relative basepoint-freeness makes evaluation at each chosen point surjective. A general global section $s$ of the chosen multiple is therefore nonzero at every point of this finite $G$-set. Its orbit product
$$\sigma=\prod_{g\in G}g^*s$$
is $G$-invariant and is nonzero at every chosen point. Consequently $\operatorname{div}(\sigma)_0$ contains no selected central surface or curve stratum and misses every designated zero-dimensional stratum. Its class is a positive multiple of the prescribed $B_\kappa$. This is an effective invariant adapted divisor on the displayed model; it is not an assertion about a future, as-yet-unconstructed SNC modification.

## 6. Scalar coefficient stripping versus quotient gauge: the monodromy square class

The diagonal gauge above is an isomorphism of the accepted family. A scalar change of the branch section must instead be treated through its square class. The relation is exact and resolves the possible confusion about $\delta$ and a Kummer base change.

Fix one quotient frame and write
$$F=cg,\qquad g\in V\otimes R\ \text{primitive},\qquad c\in K^\times.$$
Primitive means that the least coefficient order of $g$ is zero. Such a $g$ is unique up to $R^\times$, and
$$v=\operatorname{ord}c,\qquad c=t^v u,\quad u\in R^\times.$$
A unit $u\in R^\times$ has a square root in $R^\times$: choose a square root of $u(0)$ and lift a root of $Z^2-u$ by Hensel's lemma, whose derivative $2Z$ is a unit. After this square-unit absorption, the two covers are
$$X_\delta:\ z_\delta^2=t^\delta g,\qquad X_g:\ z_g^2=g.$$
Over the **auxiliary comparison** base $t=s^2$, put $z_\delta=s^\delta z_g$. The deck transformation $s\mapsto-s$ therefore gives the full-monodromy relation
$$\boxed{\quad G_\delta=\iota_{\mathrm{dP}}^{\ \delta}\,G_g.\quad}\tag{6.1}$$
This auxiliary base is used only to compare the two covers; it is not applied to the accepted family or to the construction in Sections 2--5.

On $T_{\mathrm{Co}}$ the Horikawa deck action is $-\operatorname{id}$. The accepted family has $G_\delta=\exp(\mu N_0)$ there. Hence (6.1) says
$$G_g|T_{\mathrm{Co}}=
 \begin{cases}
 \exp(\mu N_0),&\delta=0,\\
 -\exp(\mu N_0),&\delta=1.
 \end{cases}$$
In the odd case $-\exp(\mu N_0)$ is not unipotent: $\mu N_0$ is nilpotent and nonzero, so every generalized eigenvalue is $-1$. The correct conclusion is about the **comparison cover** $X_g$, not that the accepted unipotent cover $X_\delta$ has order-two monodromy or requires a new base change.

In particular:

1. Multiplying the accepted branch by $t$ while leaving its cover coordinate unchanged is a quadratic twist. On $T_{\mathrm{Co}}$ it changes $\exp(\mu N_0)$ to $-\exp(\mu N_0)$, so it is forbidden when exact $\mu N_0$ and the same marked family are required.
2. The normalization $f=t^{-v}F$ together with the cover-coordinate rescaling used in the accepted formal-double-cover theorem is not such a twist: it retains precisely the class $t^\delta$ and is a $K$-isomorphism.
3. Square scalar changes $F\mapsto b^2F$ preserve the same cover, shift $v$ by $2\operatorname{ord}b$, preserve $\delta$, and change the embedded central branch only by the corresponding nonzero square scalar.
4. The diagonal gauge (2.1) is different again: it is a quotient-coordinate isomorphism and needs no scalar square class at all. This is why it can legally supply the computable representative (3.1)--(3.2) without touching $\mu N_0$.

Accordingly, parity by itself does not add a Kummer cover to the accepted family. Any statement that $\delta=1$ makes the *accepted* monodromy nonunipotent confuses $G_g$ with $G_\delta$ in (6.1).

## 7. Exact remaining obstruction

Sections 3--5 supply a same-$K$, finite flat, $K$-trivial, reduced central model after fixed-node resolution, with both regular actions, an ample $B_\kappa$-chamber and flat effective root transport. They do not make its total space regular or its central fibre SNC.

To obtain the requested Kulikov filling one must still modify the explicit resolved equation
$$u^2=\overline F_M,\qquad
 \overline F_M(0)=\overline s^2$$
to a regular reduced-SNC model while retaining the two involutions, exact $\mu N_0$, the $B_\kappa$-chamber and the root. The higher-order terms of $\overline F_M$ are precisely the remaining input for such a local resolution. Nothing in this note infers that modification from unipotence, from the central factorization, or from a ramified base change.
