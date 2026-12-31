# Explicit central geometry of a same-$K$ representative of the accepted arc

Write \(\mu N_0\) for the logarithm of the supplied algebraic family, with
\(\mu=m\) the full multiplier recorded in
[typeii-central-constraint.md](typeii-central-constraint.md).

## Result

The accepted contact-one arc has an integral representative with
$$v=0,\qquad \delta=0,\qquad f_0=X_0^4Y_0^4.$$
This is not an assertion that $v$ or $\delta$ is intrinsic to a fixed initial
integral presentation. It is a representative obtained by an automorphism
over the **same** $K=\mathbf C((t))$, without changing $t$.

For this representative I compute the complete central geometry after the
base blow-up at the persistent one-node section. Let $A=\{X_0=0\}$ and
$B=\{Y_0=0\}$, with strict transforms $A',B'$ and exceptional line $e$. The
strict central branch is a square,
$$\overline f_0=s_0^2,\qquad
 (s_0)=2A'+2B'+3e.$$
Consequently the $\delta=0$ central cover is reduced and has two smooth
components $V_\pm$, each isomorphic to $\operatorname{Bl}_p(Y)$. It is not
SNC: on either component the other component cuts out the nonreduced divisor
$2A'+2B'+3e$. The flat exceptional conic remains effective, but its central
fibre is the nonreduced double $\mathbf P^1$
$$\mathcal O_{\mathcal E_0}=\mathcal O_{\mathbf P^1}\oplus
\mathcal O_{\mathbf P^1}(-1)w,\qquad w^2=0.$$
The deck and covering involutions each exchange $V_+$ and $V_-$ and preserve
$A',B',e$. On the double root algebra the covering involution is the
identity, while the deck involution negates $w$ and fixes only its reduced
underlying $\mathbf P^1$. The literal central ramification divisor is
$4A'+4B'+6e$, so it contains every double curve; the literal
$R_0+\kappa E_0$ is therefore not adapted.

Thus diagonal clearing gives completely computable central data, but not a
Kulikov filling. The missing filling modification must remove these split,
tangent components and their nonreduced intersection/root data; merely
resolving the generic node cannot do so.

## 1. The actual normalization and diagonal clearing

The accepted formal-cover note supplies a nonzero $\tau$-invariant
$F\in V_K$, where
$$V=H^0(Y,\mathcal O_Y(4,4))^\tau,\qquad
Y=\mathbf P^1\times\mathbf P^1,$$
and the actual singular cover is $z^2=F$ in the square root
$\mathcal O_Y(2,2)$. `@prop:one-node-family` states the following more
precise presentation of this same family. Its node is at the $\tau$-fixed
corner $p$; at a second $\tau$-fixed corner $q$, evaluation is nonzero. A
basis of $\mathcal O(4,4)|_q$ is fixed and the value at $q$ is normalized to
one. Its two involutions are $z\mapsto-z$ over $\mathrm{id}_Y$ and
$z\mapsto-z$ over $\tau$, and the exceptional conic is obtained by resolving
the node section.

Choose projective coordinates so that
$$q:\ X_1=Y_1=0,\qquad p:\ X_0=Y_0=0,$$
and $\tau$ changes the signs of $X_1,Y_1$. Write
$$F=\sum_{i,j}a_{ij}X_0^{4-i}X_1^iY_0^{4-j}Y_1^j,$$
with $a_{00}=1$ and $a_{44}=0$. Only finitely many $a_{ij}\in K$ are
nonzero, and each has finite order. For integers $a,b$, let $\phi_{a,b}$ be
the projective $K$-automorphism
$$[X_0:X_1]\longmapsto[X_0:t^aX_1],\qquad
[Y_0:Y_1]\longmapsto[Y_0:t^bY_1].$$
It commutes with $\tau$, fixes $p,q$, and preserves $\mathcal O(1,1)$. Pulling
back the coherent double-cover algebra, with the same cover coordinate,
therefore gives a $K$-isomorphism commuting with both involutions and
preserving the node and its exceptional curve. In $F'=\phi_{a,b}^*F$, the
new coefficient of $a_{ij}$ is $t^{ai+bj}a_{ij}$.

Choose $a,b$ sufficiently positive that
$$\operatorname{ord}(a_{ij})+ai+bj>0$$
for every nonzero $(i,j)\ne(0,0)$. Call the resulting section $f$. It is
integral, its constant coefficient vector is that of $X_0^4Y_0^4$, and its
least coefficient valuation in this presentation is zero. Hence its
accepted normalization is $w^2=f$, with $v=\delta=0$ and the displayed $f_0$.
This is the representative used below. More generally, before imposing the
proposition's cover-section normalization, put $n=\operatorname{ord}a_{00}$.
The same clearing gives $v=n$, $\delta=n\bmod2$, $f=t^{-n}F'$ and the
same monomial $f_0$ (after a constant-square normalization of its leading
coefficient). Thus if only the **projective branch divisor**, rather than the
cover section with its square root, was normalized at $q$, the parity of $n$
is precisely the scalar square-class datum that must not be discarded.

The map $\phi_{a,b}$ is defined over $K$ and leaves $t$ untouched. On the
punctured family it transports the flat $H,E$ classes, both involutions and
the full marking. Gauss--Manin transport is compatible with this
isomorphism, so its exact logarithm remains the accepted $\mu N_0$. No
substitution $t=s^r$ or quadratic twist is involved.

## 2. Strict central branch at the persistent node

Blow up the node section $p(R)$ in $Y_R$, with exceptional divisor $\epsilon$,
and use the actual fixed-node model
$$u^2=\overline f,\qquad
\overline f=b^*f/\epsilon^2\in
H^0(\widetilde Y_R,b^*\mathcal O(4,4)(-2\epsilon)).$$
The root bundle is $M=b^*\mathcal O(2,2)(-\epsilon)$. Over $K$ this is the
usual resolution of the persistent $A_1$ point. The division is legitimate
centrally as well: $f_0$ vanishes to order at least two at $p$, so
$\overline f_0$ is a nonzero section.

The cover-coordinate signs after this division matter. If $z$ is the old
coordinate and $z=\epsilon u$ in a blow-up trivialization, the deck action
still sends $u$ to $-u$. For the covering involution, $z\mapsto-z$ and the
local exceptional coordinate $\epsilon\mapsto-\epsilon$ give $u\mapsto u$.
Thus its induced action is $(\widetilde\tau,u)$, not
$(\widetilde\tau,-u)$; this is precisely the fixed-node chart action.

Put
$$g_0=X_0^2Y_0^2\in H^0(Y,\mathcal O(2,2)),\qquad f_0=g_0^2.$$
Since $A,B$ meet at $p$,
$$b^*(2A+2B)=2A'+2B'+4\epsilon.$$
Consequently
$$b^*g_0=\epsilon s_0,\qquad
 (s_0)=2A'+2B'+3\epsilon,$$
and
$$\overline f_0=b^*f_0/\epsilon^2=s_0^2.$$
As a check in the chart $x=u,\ y=uv,\ \epsilon=u$, one has
$$b^*f_0=u^8v^4,\qquad \overline f_0=u^6v^4,\qquad s_0=u^3v^2.$$
The other blow-up chart is symmetric. There are no further coefficients in
these central formulas.

## 3. Central components and their intersections

The central equation is
$$u^2-s_0^2=(u-s_0)(u+s_0)=0.$$
It is reduced: a repeated factor in characteristic zero would divide both
the equation and $2u$, forcing $s_0$ to vanish identically, which it does
not. The two irreducible components are the graphs
$$V_+:\ u=s_0,\qquad V_-:\ u=-s_0,$$
and each graph is isomorphic to $\widetilde Y_0=\operatorname{Bl}_p(Y)$.
Their underlying intersection is
$$\{s_0=0\}_{\rm red}=A'\cup B'\cup e,$$
where $e=\epsilon_0$. On $V_+$, for example, the equation of $V_-$ is
$2s_0=0$, hence the intersection divisor is exactly
$$2A'+2B'+3e.$$
This proves that the central scheme is reduced but is not normal crossings:
along each of these curves the two components have the same tangent plane,
and the component intersection has multiplicity at least two. At the two
points $A'\cap e$ and $B'\cap e$, the local central equations are
$u^2=x^6y^4$ and $u^2=x^4y^6$ respectively.

In particular, describing only the polynomial $f_0$ would omit these strict
intersection multiplicities and the central exceptional-root structure.

## 4. The exceptional root is flat but centrally nonreduced

Let $\mathcal E$ be the inverse image of the exceptional divisor
$e_R\simeq\mathbf P^1_R$ in the finite flat strict cover. It is finite flat
over $e_R$, hence flat over $R$, and over $K$ it is the accepted pointwise-
cover-fixed exceptional conic. It therefore supplies the effective flat
root closure.

Since $(s_0)$ contains $e$ with multiplicity three,
$\overline f_0|_e=0$. Also
$$M|_e=(b^*\mathcal O(2,2)(-\epsilon))|_e
\simeq\mathcal O_{\mathbf P^1}(1),$$
because $b^*\mathcal O(2,2)$ is trivial on $e$ and
$\mathcal O(-\epsilon)|_e\simeq\mathcal O_e(1)$. Thus
$$\mathcal E_0=\underline{\operatorname{Spec}}_{\mathbf P^1}
(\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-1)w),
\qquad w^2=0.$$
Its reduction is $\mathbf P^1$, its nonzero nilpotent ideal is
$\mathcal O(-1)w$, and
$$\chi(\mathcal O_{\mathcal E_0})=1+0=1,$$
so its arithmetic genus remains zero. This is a flat, effective, nonreduced
root specialization, not a smooth central conic and not a lost root.

The central ramification divisor is equally explicit:
$$(\overline f_0)=2(s_0)=4A'+4B'+6e.$$
It contains all three component intersections. The covering-fixed root has
underlying central curve $e$, also a component intersection. Therefore the
literal specialization of $R+\kappa E$ cannot be an adapted divisor avoiding
central strata, regardless of its numerical positivity.

## 5. Both actions on the central schemes

Write $\iota_{\rm dP}$ for the deck involution and $\iota_{\rm Co}$ for the
other actual involution. In the induced linearization on $M$, their strict
actions are respectively
$$\iota_{\rm dP}=(\mathrm{id},u\longmapsto-u),\qquad
\iota_{\rm Co}=(\widetilde\tau,u\longmapsto u).$$
The minus sign in the old cover coordinate and the minus sign of the
exceptional coordinate cancel in the second formula. Moreover
$\widetilde\tau^*s_0=-s_0$ in this linearization: $g_0$ is invariant and the
exceptional coordinate is anti-invariant. In the chart $x=u,\ y=uv$ this is
simply $u^3v^2\mapsto(-u)^3v^2=-u^3v^2$.

The deck action exchanges $V_+$ and $V_-$. So does $\iota_{\rm Co}$: its
positive sign on the cover coordinate is accompanied by the sign change of
$s_0$ on the base. The product $\iota_{\rm Co}\iota_{\rm dP}$, which is
$(\widetilde\tau,u\mapsto-u)$, preserves each component. Each generator
preserves $A',B',e$: the deck action is evident, and $\tau$ preserves the
two ruling lines and the blow-up centre. On the projectivized tangent line
$e$, $\widetilde\tau$ is the identity, since $d\tau_p=-I$ acts trivially on
$\mathbf P(T_pY)$.

Consequently $\iota_{\rm Co}$ is the identity on the **whole** algebra of
$\mathcal E_0$, exactly as required for the pointwise-cover-fixed root. The
deck involution negates $w$ there and fixes its reduced underlying
$\mathbf P^1$; their product also negates $w$. The literal deck fixed scheme
centrally is
$$u=0\quad\Longrightarrow\quad \overline f_0=0,$$
with underlying locus $A'\cup B'\cup e$. This is an acquired central fixed
locus, not evidence about a future SNC modification.

These formulas do not depend on any positive-order coefficient of $f$.

## 6. A numerical polarized chamber and root degree, before any SNC claim

The strict model is $K$-trivial: adjunction for the base blow-up gives
$\omega_{\widetilde Y/R}=b^*\omega_{Y/R}(\epsilon)$, so the double-cover
formula yields
$$\omega_{\widetilde{\mathfrak C}/R}
 =\pi^*(\omega_{\widetilde Y/R}\otimes M)
 =\pi^*b^*(\omega_{Y/R}\otimes\mathcal O(2,2))\simeq\mathcal O.$$

Put $S=\operatorname{Bl}_pY$. Its anticanonical class is ample. Indeed
$-K_S=b^*\mathcal O(2,2)(-e)$ has square $7$ and degree $1$ on $e$. On the
strict transform of an irreducible $(a,b)$-curve with multiplicity $m$ at
$p$, its degree is $2a+2b-m$. The two strict rulings through $p$ give
$m\le a$ and $m\le b$, so this number is positive. Nakai--Moishezon on the
smooth projective surface $S$ therefore proves ampleness.

Let
$$A_{\rm pol}=\pi^*(-K_{\widetilde Y/R}),\qquad
 \widetilde H=(b\circ\pi)^*\mathcal O(1,1).$$
The finite pullback of the central anticanonical bundle is ample: on each
$V_\pm\cong S$ it is $-K_S$. Equivalently, Stacks Lemma 29.38.7(2), Tag 0892,
applies because the central cover map is finite, hence quasi-affine. The
bundle $\widetilde H_0$ is nef. Hence
$$\mathcal B_\kappa:=(1-\kappa)A_{\rm pol}+2\kappa\widetilde H$$
has ample central restriction for every real $0<\kappa<1$. For rational
$\kappa$, a positive integral multiple is relatively ample: Stacks Lemma
74.13.2, Tag 0D3D, states openness of the relative-ample locus for a proper
morphism, and the locus contains the closed point of the local trait. This
is a numerical chamber on the non-SNC strict model, not an adapted SNC
chamber.

On the generic fibre $\mathcal B_\kappa$ is the accepted
$(1-\kappa)R+2\kappa H=R+\kappa E$. Projection to the exceptional line gives
$$A_{\rm pol}\cdot\mathcal E=2,\qquad
 \widetilde H\cdot\mathcal E=0,\qquad
 \mathcal B_\kappa\cdot\mathcal E=2(1-\kappa)>0.$$
Flatness preserves these degrees centrally, including on the double root
algebra computed above. Thus the effective root and its positive polarized
degree are retained explicitly, despite the nonreduced central scheme.
No replacement section avoiding strata is asserted before such an SNC
chamber exists.

## 7. Source scope and exact remaining gap

AE23 Theorem 3.2 was not used: it permits a base change and does not assert
regularity of a finite group action. AEGS Theorem 4.6 states that a general
divisor model of a degeneration of **Enriques K3 surfaces** carries a regular
extension of the Enriques involution. Its generic Enriques involution is
fixed-free, whereas the accepted one-node covering involution fixes $E_K$
pointwise. It therefore cannot be quoted directly for this marked pair.
The calculations above need neither assertion.

The same-$K$ representative, its generic pair and $\mu N_0$ comparison, its
central components, every central component intersection, the nonreduced
exceptional root, and both actions are explicit. What remains unconstructed
is a further modification over the same trait which is regular, reduced SNC
and $K$-trivial, with both actions regular. No such modification, adapted
product section, or stable Proj is inferred from the present model.
