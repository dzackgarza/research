# Status

**PROVED #27, within the stated one-node scope.** The independent review at a34fb4d3ee found the essential-image converse defective. The direct geometric-point repair is now incorporated and independently accepted in review-second.md. Entry #14 stays retracted as history; #25 accepts the repair and #27 re-closes the goal. The current gate output is recorded below.

The result covers arbitrary locally Noetherian complex bases whose geometric fibres are actual one-node invariant $(4,4)$ presentations. It gives the canonical algebraic presentation, the full finite-unramified framed enhancement scheme and its clopen canonical component, all enhanced arrow/stabilizer conditions, and the exact arbitrary-base essential image. The literal clauses permit $j=\iota$, so the $\tauau$-summand is included. If “second” means $j
e\iota$, delete exactly that summand and subtract one from each fibre count.

This does not assert that every enhancement is presented, that the full enhancement scheme is flat or connected, that the presented quotient is an atlas of all tuples, or anything about excluded walls or off-locus enhancements. Further forgetful comparisons remain separate.

Checks performed: the independent whole-proof, external-source and normalized-atlas readings; exact enumerations over all 32 labels; the second-pass review of the direct converse in review-second.md. The final sign is checked explicitly: $dx\wedge dy/z$ scales by $\det(\tauau)/\epsilon$, and antisymplecticity forces $\epsilon=-1$. The first-pass MET report was rejected for missing the citation gap; the corrected review was accepted.

Checks not claimed: no Lean proof (no Lean statement was requested or supplied), no excluded-wall verification, and no CI gate claim. Document source/render checks are reported separately in `computations/reports/665-larger-fppf-comparison-report.md`.

Sources read: the worktree definitions and theorems at revision ee6dc73b6a; the checked Stacks/SGA statements; Huybrechts, *Lectures on K3 Surfaces*, chapter 2, Proposition 3.1, Corollary 3.15(ii) and Remark 3.4. Public issue comments supplied leads only; no comment is used as an unverified proof citation.

The direct converse lemma follows first, then the full reconstruction and enhancement proof.

---

::: {.lemma #lem:literal-tuple-underlying-presentation title="Underlying presentations of arbitrary retained enhancements"}

Let $Y=(q:X\to S,\iota,h_S)$ be a complex object of $\mathcal K_2^{\mathrm{an}}$, and suppose that $j$ and $c$ exist satisfying every clause of @def:resolved-coble-cover-tuple, with no condition that $j$ be the presenting involution or $j\ne\iota$. Then $Y$ is isomorphic, as a polarized Coble cover, to the underlying object of an actual one-node invariant $(4,4)$ presentation. In particular its period lies in $O$.

::: {.proof}
Write $E=\Fix(\iota)$, $h=q^*h_S$, and choose a line $H$ representing $h$. The allowed contraction gives $h=c^*A$ with $A$ ample, so $H$ is nef and big, $H\cdot E=0$, and every irreducible curve $D$ with $H\cdot D=0$ is contained in $E$. Throughout this proof $D^2$ is even, by adjunction on the K3 surface. No condition on $j$ is used below; only this permitted contraction and the Coble cover are needed.

**1. Cohomology and base-point freeness.** Big-and-nef vanishing and Riemann--Roch on a K3 surface [@Huy16, Chapter 2, Proposition 3.1 and Remark 3.3] give, for $n>0$,
$$
H^i(X,nH)=0\quad(i>0),\qquad h^0(X,nH)=2+2n^2.
$$
Trace splitting for $q$ identifies the invariant part with $H^0(S,nh_S)$. It is a direct summand, so its higher cohomology also vanishes. Rationality of $S$, $h_S^2=2$, $K_S h_S=0$, and Riemann--Roch give
$$
h^0(V_n^+)=h^0(V_n^-)=1+n^2,\qquad V_n=H^0(X,nH).
$$
In particular $h^0(H)=4$. If $|H|$ were not base-point free, Saint-Donat's fixed-part theorem [@Huy16, Chapter 2, Corollary 3.15(ii)] would give $H=mF+\Gamma$, with $F$ a smooth elliptic pencil fibre, $\Gamma\cong\PP^1$ the unique fixed rational component, $m\ge2$, and $m+1=h^0(H)=4$. Hence $m=3$, $F\Gamma=1$, and $H\Gamma=1$. The involution $\iota$ preserves $\Gamma$ but cannot fix it pointwise: its only fixed curve is $E$, and $H\Gamma=1\ne0=H\cdot E$. Thus $q|_\Gamma$ has generic degree two, and the projection formula for the actual pullback $H=q^*h_S$ makes $H\Gamma$ even, a contradiction. Therefore $|H|$ is base-point free.

**2. The image is a smooth quadric and a double cover.** The complete system gives $\varphi:X\to\PP^3$. Its image is integral and nondegenerate. In the notation of step 1, multiplication on the invariant part maps a rank-six source to $V_2^+$ of dimension five, so there is a nonzero invariant quadratic equation containing that image. The nondegeneracy and integrality force the image to be the whole quadric $Q$, and the degree formula gives
$$
4=H^2=\deg(\varphi)\,\deg(Q).
$$
Consequently $\varphi$ has generic degree two.

Suppose $Q$ were a cone. A tangent plane along a ruling has intersection $2\ell$ with $Q$ away from the vertex. Since $E$ is the only $H$-null curve, its pullback would have the form $H=2D+mE$ in $\Pic(X)$ for an integral divisor $D$ and an integer $m$. From $H\cdot E=0$ and $E^2=-2$ one obtains $DE=m$, and hence
$$
4=H^2=4D^2+2m^2.
$$
The right side is $0$ or $2\pmod8$ because $D^2$ is even, a contradiction. Therefore $Q$ is smooth, $Q\cong\PP^1\times\PP^1$. The positive-dimensional fibres of $\varphi$ are exactly the curves null for $H$, hence only $E$.

Let $X\to W\to Q$ be the Stein factorization [@stacks-03GY]. Then $W$ is normal, $\varphi$ factors as $X\xrightarrow{c_0}W\xrightarrow{\pi}Q$ with $c_{0*}\OO_X=\OO_W$, and $W$ has precisely the singularities of the section-ring contraction of a big-and-nef K3 class [@Huy16, Chapter 2, Remark 3.4]. Since only the single $(-2)$-curve $E$ is contracted, $W$ has exactly one $A_1$ point and is smooth elsewhere. The trivializing two-form on $X$ descends off that point and extends across the normal Gorenstein surface, so $\omega_W\simeq\OO_W$. Finally $\pi$ is finite of degree two and flat by miracle flatness [@stacks-00R4]: its source local rings are Cohen--Macaulay, those of $Q$ are regular, and finiteness gives the dimension equality. Thus
$$
\pi_*\OO_W=\OO_Q\oplus M^{-1},\qquad z^2=f
$$
for a line $M$ and a section $f$. The double-cover canonical formula gives $\omega_W=\pi^*(\omega_Q\otimes M)$. Since $\Pic(Q)$ is torsion-free and $\omega_W\simeq\OO_W$, $M=\omega_Q^{-1}=\OO_Q(2,2)$. The section $f$ has bidegree $(4,4)$, with exactly the ordinary node corresponding to the $A_1$ point of $W$ and no other singularity. The original $X$ is its minimal resolution, unique up to unique isomorphism; $c_0$ is the standard contraction and its trace deck is the presenting del Pezzo involution.

**3. The involution and the node have the standard form.** The Coble deck acts on the complete system and on $Q$. Step 1 gives each of its eigenspaces on $V_1$ dimension two, so its fixed locus in $\PP^3$ consists only of the projectivizations of those two subspaces. The invariant quadratic equation is block diagonal between them, and both binary blocks are nondegenerate. Hence each line meets $Q$ in two distinct points, giving four fixed corners and no fixed ruling or ruling-exchange graph on $Q$.

It follows that $\iota$ preserves both rulings and is conjugate on $Q$ to $\tau(x,y)=(-x,-y)$. If $\epsilon$ is its sheet multiplier on the covering line, then the two-form $dx\wedge dy/z$ changes by $\det(\tau)/\epsilon$. Since the given Coble involution is antisymplectic and $\det(\tau)=1$, $\epsilon=-1$; this is precisely the negative Coble lift. The unique $A_1$ node is fixed by $\iota$, hence is one of the four corners. The other corners avoid $f$: vanishing there would make the invariant equation have no linear term and would give a second singular point of the double cover. This is exactly the invariant one-node $(4,4)$ presentation of the actual construction, with the same $H$ and branch data. The unique compatible isomorphism of contracted targets identifies the original $(q,h_S)$ with that of this presentation; the retained arbitrary $j$ is not used in this identification. Its period is consequently in $O$ by the forward direction of @thm:direct-projective-essential-image(1).

:::

---

# Algebraic reconstruction and the complete enhancement fibre on the one-node locus

This note is at accepted revision `ee6dc73b6a73017c2f1110c74f0003711ca9b434`.
All bases are locally Noetherian schemes over $\mathbf C$.  Denote by
$\mathcal K_2^{\mathrm{node}}$ the full substack of $\mathcal K_2$ whose objects
have every geometric fibre isomorphic, as a polarized Coble cover, to an actual
one-node invariant $(4,4)$ presentation.  No assertion is made on excluded walls.

**Convention about the word “second”.**  The literal four clauses of
`def:resolved-coble-cover-tuple` do not say $j\ne\iota$.  Thus the literal answer
includes $j=\iota$; indeed its fixed divisor is $E$, it commutes with itself, and
its induced involution on $S$ is the identity.  Below $\mathsf A=P$ always includes
the label $\tau$ giving $\iota$.  If “second” is intended as an additional axiom
$j\ne\iota$, delete exactly the $\tau$-summand from $\mathsf A$ and subtract one
from each displayed fibre count.  Nothing else changes.

## Theorem

For every $Y\in\mathcal K_2^{\mathrm{node}}(B)$:

1. $Y$ has an actual presentation fppf locally.  Its presenting involution $j_0$
   and contraction $c_0$ are canonical over $B$ and commute with all parameter
   base changes and all isomorphisms of the underlying objects.  Every underlying
   arrow lifts to $(j_0,c_0)$.
2. The framed enhancement functor is represented by a finite unramified
   $B$-scheme $J_Y$.  It has a canonical global section $j_0$, which is open and
   closed.  It need not be flat.  The normalized-atlas model, all arrow lifts,
   and all enhanced automorphism sheaves are given in Sections 2--4.
3. The essential image of $F$ over $B$ is exactly
   $\mathcal K_2^{\mathrm{node}}(B)$.  On this locus the presented quotient is
   the canonical clopen component, not an atlas of all enhancements.

The proof does not identify two different notions: the **framed** 2-fibre is a
setoid, whereas the automorphism group of an enhanced tuple is the centralizer of
its retained involution in the underlying automorphism group.

## 1. Canonical algebraic presentation

### 1.1 The complete linear system gives a smooth relative quadric

Put $p:X\to B$, $L=q^*L_{h_S}$ with the branch-normalized representative, and
$V_n=p_*L^n$.  On an actual presented geometric fibre write
$c_b:X_b\to\bar X_b$ for the $A_1$ resolution and
$\pi_b:\bar X_b\to Q_b=\mathbf P^1\times\mathbf P^1$ for the double cover.  Its
algebra is $\mathcal O\oplus\mathcal O(-2,-2)$ and
$Rc_{b*}\mathcal O_{X_b}=\mathcal O_{\bar X_b}$.  Hence, for $n>0$,
$$H^i(X_b,L_b^n)=H^i(Q_b,\mathcal O(n,n))\oplus
 H^i(Q_b,\mathcal O(n-2,n-2))=0\quad(i>0),$$
and $h^0=2n^2+2$.  Proper flat perfect cohomology and base change therefore makes
$V_n$ locally free, with arbitrary parameter base change.  The same assertion in
degree zero uses $p_*\mathcal O_X=\mathcal O_B$.

Trace splitting for $q$ identifies the $+1$ eigenspace with
$H^0(S_b,L_{h_S,b}^n)$.  Its higher cohomology vanishes by the direct-summand
argument, and Riemann--Roch on the rational fibre gives $h^0=1+n^2$.  Since 2 is
invertible, the two idempotents commute with base change and
$$\operatorname{rk}V_1^+=\operatorname{rk}V_1^-=2,\qquad
\operatorname{rk}V_2^+=\operatorname{rk}V_2^-=5.$$

Let $\mu:\operatorname{Sym}^2V_1\to V_2$ be multiplication.  Its plus and minus
sources have ranks $6$ and $4$.  On each presented fibre $\mu^+$ is surjective,
with kernel the Segre determinant, and $\mu^-$ is injective.  Over a local base,
fibrewise maximal rank makes a maximal minor a unit.  Thus globally $\mu^+$ is a
surjection with invertible kernel $K$, and $\mu^-$ is a locally split injection
with invertible cokernel.  These kernels and cokernels commute with base change;
this is stronger than a constant-rank assertion for the unsplit matrix.

Evaluation $p^*V_1\to L$ is surjective by fibrewise generation and Nakayama.  It
defines $m:X\to\mathbf P_B(V_1)$, and $m$ factors through the smooth relative
quadric $Q\subset\mathbf P_B(V_1)$ cut out by $K$.  The fibre $m_b$ is the given
resolved double-cover map.

### 1.2 The fixed section, blowup, and trace deck

The branch normalization gives $L|_E\simeq\mathcal O_E$, and
$p_{E*}\mathcal O_E=\mathcal O_B$ universally.  Restriction defines a surjection
$V_1\to\mathcal O_B$, hence a section $a:B\to Q$ with $m|_E=a\,p_E$.  It is fixed
by the involution $\tau$ induced by $\iota$.

Let $J\subset\mathcal O_Q$ be the ideal of $a(B)$.  The section equality gives
$J\mathcal O_X\subset\mathcal O_X(-E)$.  On a presented fibre the two ordinary
blowup charts have $(x,y)=(r,ru)$ or $(ru,r)$, and in them the pullback of
$(x,y)$ is $(r)$.  These charts cover the exceptional conic.  Nakayama on the
coherent cokernel therefore proves the scheme identity
$$J\mathcal O_X=\mathcal O_X(-E).$$
The blowup universal property now gives a unique factorization
$$X\xrightarrow{\widehat\pi}\widehat Q=\operatorname{Bl}_{a(B)}Q
 \xrightarrow{\beta}Q,\qquad \widehat\pi^{-1}(e)=E$$
scheme-theoretically.  Blowing up a section of a smooth relative surface commutes
with base change and is smooth over $B$.

The map $\widehat\pi$ is proper and quasi-finite, hence finite.  Both families
are $B$-flat and every geometric fibre of $\widehat\pi$ is the standard finite
flat double cover, so the fibral flatness criterion makes it finite locally free
of rank two.  Its trace decomposition and the map $z\mapsto-z$ on the trace-zero
line define a canonical deck involution $j_0$ on $X$.  Functoriality of trace
proves $j_0\iota=\iota j_0$, and $j_0$ preserves $L$.  Its fixed scheme is the
branch divisor, a smooth relative effective Cartier divisor, and on every fibre
$j_0$ is the antisymplectic presenting deck.

For clause (4), commutation with $\iota$ makes the induced involution on $S$
preserve the intrinsic branch.  To prove preservation of $h_S$ over nilpotents,
let $M$ be the normalized line representing
$\bar j_0^{\,*}h_S-h_S$.  Then $q^*M\simeq\mathcal O_X$, so the norm gives
$M^2\simeq\mathcal O_S$.  Torsion-freeness on the rational geometric fibres
gives $M_b\simeq\mathcal O_{S_b}$.  Perfect cohomology and evaluation therefore
identify $M$ with the pullback of its degree-zero direct image, a base line.
Thus the relative class is zero and $\bar j_0^{\,*}(h_S)=h_S$.

The section algebra $R=\bigoplus_{n\ge0}V_n$ is generated in degrees 1 and 2:
this generation holds on the presented fibres and hence globally by Nakayama.
Its second Veronese is generated in degree one.  Degree-zero chart localizations
are graded direct summands of $B$-flat localizations, so
$$\bar X=\operatorname{Proj}_B R$$
is flat and projective and commutes with parameter base change.  The degree-one
charts cover and $\mathcal O_{\bar X}(1)$ is invertible and relatively ample.
Evaluation gives $c_0:X\to\bar X$ with $L=c_0^*\mathcal O(1)$.  Both involutions
act on $R$ and descend.  This is the prescribed contraction on every fibre.

### 1.3 Exact branch incidence and the actual presentation

Degree-one sections also define $\pi:\bar X\to Q$ with $m=\pi c_0$.  The same
proper/quasi-finite and fibral-flatness arguments make $\pi$ finite locally free
of rank two.  To compare the descended $j_0$ with the trace deck even over a
nonreduced base, write its local action on a trace-zero generator as
$g(z)=a+bz$.  Involutivity and $z^2=f$ give $b^2=1$, $a(1+b)=0$ and $2ab=0$.
Since $b=-1$ on every geometric fibre, $b+1$ times the unit $b-1$ is zero,
so $b=-1$; then $2ab=0$ gives $a=0$.  Hence $g$ is exactly the trace deck.

Restriction of $R$ to $E$ is surjective in degree one and defines a section
$b:B\to\bar X$ through which $c_0|_E$ factors.  It is $\iota$-fixed.  The fixed
scheme $\bar X^\iota$ is proper and quasi-finite over $B$, hence finite.  On
every geometric fibre its reduced fixed-point calculation at the node gives one
reduced point and no other point: in local coordinates the fixed ideal is
$(2x,2y,2z)=(x,y,z)$.  The augmentation defined by $b$ splits the finite
algebra, and the kernel has zero geometric fibres, hence vanishes by Nakayama.
Consequently $\bar X^\iota=b(B)$ scheme-theoretically, not just topologically.

Fppf locally, split the nondegenerate quadratic on the two rank-two eigenbundles,
obtaining $Q=\mathbf P^1\times\mathbf P^1$ with
$\tau(x,y)=(-x,-y)$ and $a=(0,0)$.  The trace-zero line of $\pi$ differs from
$\mathcal O(-2,-2)$ by a base line: after twisting by $\mathcal O(2,2)$ it is
fibrewise trivial, so cohomology and evaluation identify it with a base line.
Trivialize that line.  The ratio of the given lift with the canonical
anticanonical lift is a base unit $u$ with $u^2=1$ and residue $-1$ everywhere.
Since $u-1$ is then a unit and $(u-1)(u+1)=0$, $u=-1$ exactly.  The equation is
therefore an invariant $(4,4)$ section $f$ with the Coble lift
$(x,y,z)\mapsto(-x,-y,-z)$.

Because $j_0$ preserves $c_0(E)$, $b$ is a section of the fixed scheme of the
trace deck.  Locally that fixed scheme is $\operatorname{Spec}R[z]/(z^2-f,z)$,
which is also $\operatorname{Spec}R/(f)$.  Thus $b$ forces $f(a)=0$ **in the
base ring**, including on nonreduced bases.  Nondegeneracy of the quadratic jet
at $a$ and smoothness away from $a$ are the open conditions on the actual
node-incidence hyperplane.  By the definition of $V^\circ$, these are exactly
its incidence and open conditions, so $f$ is a $V^\circ$-point and the accepted
universal presented family applies; this is not merely a geometric-fibre nodal
cover.

Finally compare $X$ with the standard resolved double cover.  The raw fibre
product $\bar X\times_Q\widehat Q$ must not be identified with $X$ directly: in
local equations it is $z^2=r^2\widehat f$, whereas $X$ has $v^2=\widehat f$ and
$z=rv$, so it is generally nonnormal along $e$.  To prove divisibility by $e$,
note that the negative canonical lift proved above makes $\iota$ act by $-1$ on
$a^*N$.  The fixed-subscheme ideal therefore contains twice the trace-zero
coordinate, hence that coordinate itself.  Since $\bar X^\iota=b(B)$, the
coordinate lies in the ideal of $b$.  Its pullback vanishes on
$E=\widehat\pi^{-1}(e)$; as it is $j_0$-anti-invariant and $e$ is invariant, it
belongs to $e\widehat N$.  Thus the map of trace-zero lines factors through
$\widehat N(-e)$, and its twist gives
$\widehat N\leftarrow\beta^*N(e)$.  This is an isomorphism on each fibre and
away from $e$, hence globally by Nakayama.  Cancelling the square of the
relative Cartier equation identifies the multiplication section with $f/e^2$.
Consequently $\widehat\pi_*\mathcal O_X$ is exactly the normalized pullback
algebra $\mathcal O\oplus\beta^*N(e)$, and the original $X$, both involutions,
and $c_0$ are the standard resolved presentation (the map to the raw fibre
product being its normalization).

Every step was intrinsic to $(Y,L,E)$ and commuted with base change.  An
isomorphism of underlying objects induces an isomorphism of these constructions;
conjugation preserves a unique rank-two trace deck.  This proves canonicity and
all underlying arrow lifts for $(j_0,c_0)$.

## 2. A finite normalized atlas and all enhancements

First remove the contraction from the choice problem.  By the accepted
`thm:all-isomorphism-target(1)`, every allowed contraction and every compatible
contraction arrow is uniquely recovered from the section algebra of $h$.  Thus an
enhancement is determined by $j$, and an underlying arrow is compatible with the
contractions as soon as it intertwines the retained involutions.

### 2.1 Normalization

Use the actual presentation from Section 1.  Move its unique node to
$(0,0)$, and use the opposite corner to normalize the covering line and the two
sheets.  The corner coefficients $a_{40},a_{04},a_{44}$ are units: vanishing at
any other fixed corner would be another singular point of the invariant branch.
After replacing $f$ by $\lambda f(sx,ty)$, the normalization equations are
$$\lambda=\frac{a_{44}}{a_{40}a_{04}},\qquad
s^4=\frac{a_{04}}{a_{44}},\qquad t^4=\frac{a_{40}}{a_{44}}.$$
These choices exist etale locally, including over nonreduced bases.  Hence every
object lies fppf locally in
$$W=\left\{x^4+y^4+x^4y^4+\sum_{(i,j)\in I}b_{ij}x^iy^j\right\},
\quad I=\{02,11,13,20,22,24,31,33,42\},$$
subject to the open ordinary-node-at-zero and smooth-elsewhere conditions.

The residual coordinate freedom is exactly
$P=\mu_4^2\rtimes C_2$, where $\tau=(-1,-1)$ acts trivially on $W$.  Choosing
the other sheet over the opposite corner contributes a central $\mu_2$.
Uniqueness of the normalization gives the cocycle, and effective fppf descent of
the cover algebras gives the converse construction.  Since $j_0$ is preserved
by every underlying arrow, the accepted presented-arrow calculation identifies
all arrows, not only complex stabilizers.  The resulting fppf model of the
underlying polarized-cover locus is
$$[W/(P\times\mu_2)].$$
At $f$, write $P_f=\{r\in P:r\cdot f=f\}$, with equality as sections on the
entire test base.  The underlying automorphism group at a geometric point is
$P_f\times\mu_2$.

### 2.2 The finite equalizer formula

For $g\in P$, let $W^g$ be the scheme-theoretic equalizer of $g$ and the identity
on $W$.  A sheet lift is $(x,y,z)\mapsto(g(x,y),\epsilon z)$.  On
$dx\wedge dy/z$ its scalar is $\det(g)/\epsilon$, so antisymplecticity forces
$$\epsilon_g=-\det(g).$$
For diagonal square-one elements $\det(g)=st$; for an exchange
$(x,y)\mapsto(sy,tx)$, square-one forces $st=1$ and $\det(g)=-st=-1$.  Thus the
sheet sign is unique even over a nonreduced base: two signs differ by a unit
$u$ with $u^2=1$ and the same sign on all geometric fibres, so the same
unit-residue argument as above makes them equal.

Put
$$\mathsf A=\{g\in P:g^2=1\}$$
(or delete $\tau$ under the $j\ne\iota$ convention), and
$$\boxed{J_W=\coprod_{g\in\mathsf A}W^g.}$$
On $W^g$, $(g,\epsilon_g)$ is the required involution.  It commutes with
$\iota=(\tau,-1)$ and preserves $h$ because it acts on the complete linear
system.  Its fixed divisor has the required relative Cartier and flatness
properties: if $g=1$ it is the smooth covering branch; if $g=\tau$ it is $E$;
in the remaining cases $\det g=-1$ and $Q^g$ is a smooth fixed curve.  To rule
out an additional isolated component at the resolved node, note that in the
last case the tangent action has a rank-two $+1$ eigenspace and a rank-one
$-1$ eigenspace.  The nondegenerate invariant quadratic form has no mixed term
in this eigenbasis, so the $-1$ eigenvector does not lie on the exceptional
tangent cone.  The fixed points on that cone are therefore the intersection
with the $+1$ plane, exactly the points on the strict fixed curves.  The cases
$g=1,\tau$ give respectively the strict branch and the whole exceptional conic.
Thus there is no hidden isolated component; tame fixed-locus linearization and
the fibrewise Cartier criterion then give the relative smooth divisor.  The
induced involution on $S$ preserves the branch since it commutes with $\iota$, and it
preserves $h_S$ by injectivity of $q^*$ on relative Picard classes.  The unique
canonical contraction is equivariant.

Conversely, any allowed $j$ preserves $h$, hence acts on the complete linear
system, the canonical contraction, and the normalized presentation.  Commuting
with $\iota$ makes it an underlying polarized-cover automorphism.  On this atlas
it is therefore exactly one $(g,\epsilon)$ above.  Its two defining conditions
are precisely $g^2=1$ and $\epsilon=-\det g$.  Thus $J_W$ is the complete model,
with no additional contraction quotient.

An atlas arrow $(r,u)$ sends the label $g$ to $rgr^{-1}$ and sends $W^g$
isomorphically to $W^{rgr^{-1}}$; $u$ acts trivially on labels.  These maps are
the descent data.  Each $W^g\to W$ is a closed immersion, so $J_W\to W$ is finite
unramified.  Affine descent is effective for this finite cover, and finiteness
and unramifiedness descend.  Effective descent of the involution and canonical
contraction identifies the resulting $B$-scheme $J_Y$ with the complete framed
enhancement functor.  The label $1$ is fixed by conjugation, so its summand
$W^1=W$ descends to a canonical section $B\to J_Y$, namely $(j_0,c_0)$.

## 3. Exact 2-fibres, arrow lifts, and stabilizers

A framed enhancement of $Y_T$ has no nontrivial automorphism over
$\operatorname{id}_{Y_T}$: after transport by its frame such an arrow would be
the identity on the underlying object and would force the retained involution
to equal itself.  Two framed enhancements have an arrow over the identity
exactly when their transported data agree, and then uniquely.  Hence the framed
2-fibre is precisely the setoid $J_Y(T)$.

Let $\xi_a$ be the enhancement labelled by $a$ on a normalized chart.  An
underlying arrow $\varphi=(r,u):Y_f\to Y_{f'}$ lifts to an arrow
$\xi_a\to\xi_{a'}$ if and only if
$$\boxed{a'=r a r^{-1}}$$
(the sheet signs then agree automatically).  The lift for the specified
$\varphi$ is unique, and contraction compatibility is automatic.  In terms of
Isom sheaves, the forgetful map is the inclusion of exactly this
conjugation-transport subsheaf.  At $a=1$ every underlying arrow lifts.

The automorphism sheaf of the **enhanced tuple**, rather than of its framed
fibre object, is
$$\underline{\operatorname{Aut}}(\xi_a)=
\{ \varphi\in\underline{\operatorname{Aut}}(Y):
   \varphi\,j_a\,\varphi^{-1}=j_a\}.$$
On the atlas its $T$-sections are
$$\{(r,u)\in P(T)\times\mu_2(T):
  r\cdot f=f\ \text{on }T,\quad rar^{-1}=a\}.$$
At a complex point this is simply
$$C_{P_f}(a)\times\mu_2.$$
It is a closed subgroup sheaf of the underlying automorphism sheaf.  It is all
of $P_f\times\mu_2$ at $a=1$ and at $a=\tau$, but can be strictly smaller at an
extra enhancement.  The groupoid obtained by allowing all changes of frame is
therefore $\mathsf A_f//P_f$, with these centralizers; replacing this by the
full framed set $\mathsf A_f$ would lose the stabilizer information.

For the fibre count, let $D=P_f\cap\mu_4^2$.  Nondegeneracy of the quadratic
jet gives $b_{11}\ne0$ or $b_{20}b_{02}\ne0$.  In the first case $st=1$ on $D$,
so $D$ is $\langle\tau\rangle\cong C_2$ or
$\langle(i,-i)\rangle\cong C_4$; in the second $s^2=t^2=1$, so $D$ is $C_2$ or
$C_2^2$.  An exchange coset has index at most two.  Its square and conjugation
action leave exactly the possibilities $C_2,C_2^2,C_4,D_8$ (order 8): an
exchange over $D=C_4$ inverts its generator, while the independent-sign case
has commuting independent signs.  Hence the framed counts, including $\iota$,
are respectively
$$2,\quad 4,\quad 2,\quad 6,$$
because these groups have $2,4,2,6$ square-one elements.  Delete one under the
$j\ne\iota$ convention.  The orbit index at $a$ is $[P_f:C_{P_f}(a)]$, not the
size of the full framed fibre.

## 4. Essential image, nonflatness, and the clopen component

The canonical section constructed above has no residual descent obstruction.
Hence every $Y\in\mathcal K_2^{\mathrm{node}}(B)$ lies in the essential image.
Conversely, if an enhancement exists over $B$, @lem:literal-tuple-underlying-presentation puts its geometric fibres in the actual presentation locus, and the forward inclusion of @thm:direct-projective-essential-image(1) puts their periods in $O$.  This proves the exact arbitrary-base
essential image in the theorem.

To see that flatness of the whole choice scheme is false, take a Zariski
neighbourhood of $0$ in the $t$-line and
$$f_t=x^2+y^2+x^4+y^4+x^4y^4+txy.$$
The quadratic jet is nondegenerate for $t^2\ne4$, and shrinking makes the
smooth-elsewhere open condition hold throughout.  For $g=(-1,1)$,
$$f_t\circ g-f_t=-2txy.$$
Thus the $g$-label summand of $J_Y$ in this one-parameter family is exactly
$\operatorname{Spec}\mathbf C[t]/(t)$.  It is not flat: multiplication by $t$
is injective on
$\mathbf C[t]$ but zero on $\mathbf C[t]/(t)$.  After pullback to
$\mathbf C[\varepsilon]/(\varepsilon^2)$ this component has fibre ring $\mathbf C$,
so this special involution does not lift to the displayed first-order family,
although $j_0$ does.

The direct finite computation in `atlas_compute.py` checks that the central
stabilizer has eight elements and is $D_8$, with six square-one labels, while
for $t\ne0$ the residual stabilizer is
$\{1,\tau,r,\tau r\}\cong C_2^2$, with four square-one labels.  Here $r$ swaps
$x$ and $y$.  The two independent-sign labels are cut out by $(t)$; the labels
$1,\tau,r,\tau r$ survive over the whole line.  This also checks the nonpresentation
example: $k=(-x,y,z)$ is one of the independent-sign labels.  Its quotient has
$K^2=0$, against $8$ for the presented quotient by the already accepted explicit
calculation, so it cannot belong to the presented component on any nonempty
fppf cover.

Finally, $J_Y\to B$ is finite, hence separated, and unramified.  The canonical
section is therefore an open-and-closed immersion by Stacks Proposition 41.6.1
(tag 024T): sections of unramified maps are open immersions and sections of
separated maps are closed immersions.  Its image is exactly the canonical
presenting enhancement.  Universality over every $Y$ identifies the presented
quotient with this clopen component on the one-node locus.  This statement does
not require flatness of $J_Y$, does not make the presented map an atlas of all
tuples, and does not assert anything on the excluded-wall target.

## Additional independent checks

Ultramath m3 independently proves the relative node-branch lemma: the strict transform is smooth, the branch scheme is finite étale of rank two and ordered branches exist after pullback to it. This does not split the exceptional conic.

Ultramath m4 independently enumerates and verifies the full symmetric deformation. With Coble deck excluded its enhancement scheme is $U^{\sqcup3}\sqcup U_0^{\sqcup2}$; allowing $j=\iota$ adds one copy of $U$. The special labels have equalizer $V(2t)$ and fail dual-number lifting. The enhanced centralizers and the discrete framed fibres are distinct. These results are in `checks/17-proof.md` and `checks/18-proof.md`, with readings `checks/17-read.md` and `checks/18-read.md`, and exact computation `checks/17-compute.md` plus `checks/nonflat_output.txt`.
