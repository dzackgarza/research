# Period jets of the accepted cusp-245 arc, and an explicit same-$K$ normalization

## Conclusion and quantifiers

The contact-one period calculation determines only the logarithmic period
coefficient, hence the exact monodromy logarithm.  It does **not** evaluate the
Laurent coefficients of the Horikawa branch section in the original projective
frame. More precisely, the analytic construction leaves all higher transverse
Taylor jets free while preserving the same contact order and the same displayed
$N_0$. This is demonstrated below on the very equations used in
`cusp245_exact_arc.md`, not on another moduli problem.

Diagonal projective clearing gives an explicit integral representative of the
accepted family over the **same** $K=\mathbf C((t))$, with new valuation
$v'=0$, parity $\delta'=0$, and central branch
$$f'_0=X_0^4Y_0^4.$$
This uses the direct $F(q)=1$ presentation. Section 3 proves that this
presentation really descends: if two normalized sections are compared by an
isomorphism of marked cover tuples, their cover-coordinate comparison gives
$F_1=b^2F_2$, and evaluation at the common normalized corner forces $b^2=1$.
The normalized sections therefore agree even when the cover coordinate changes
sign. No odd scalar twist is involved.

The coordinate change itself is an isomorphism of punctured families, so
naturality of the integral Betti local systems proves preservation of the full
generic marking and the supplied logarithm $\mu N_0$, where $\mu=m$ is the
full algebraic multiplier in `typeii-central-constraint.md`. The contact-one
analytic family in Sections 1–2 has $N_0$ and requires a separate formal or
algebraic realization over its original trait. No substitution $t=s^r$ is made. Section 4 computes
the central components and both involutions. For completeness it also records
what happens if one starts with an arbitrary unnormalized section of corner
valuation $n$: the formula is $\delta=n\bmod2$, and odd $n$ cannot be discarded
by scalar stripping.

The period jets still do not calculate an arbitrary original-frame $v$. The
displayed central model is not claimed to be SNC.

## 1. The exact normal period jet

### 1.1 The $Q$-coordinate used in `global-marking.md`

The accepted normal calculation has
$$\Theta(u)=\Omega+\frac u2\mathsf v,\qquad
\mathsf v=N_0\Omega,\qquad Q=e^{\pi i u},$$
with $N_0^2=0$. On the normal slice, after using the unramified analytic unit
reparametrization $Q=t$ permitted by $Q=ct(1+O(t))$, $c\ne0$,
$$\boxed{\qquad \Theta(t)=\Omega+\frac{\log t}{2\pi i}\mathsf v.\qquad}$$
Consequently, with $\mathcal L=t\,d/dt$,
$$\boxed{\qquad 2\pi i\,\mathcal L\Theta=\mathsf v,
\qquad \mathcal L^2\Theta=0.\qquad}$$
Thus there is no quadratic logarithmic term. An oriented unit $t$-loop adds
$\mathsf v$ to $\Theta$. Since $N_0^2=0$,
$$N_0\Theta(t)=N_0\Omega=\mathsf v,$$
and therefore $\exp(N_0)\Theta(t)=\Theta(t)+\mathsf v$. This is the exact
monodromy calculation, expressed as a period-jet formula.

A unit change of the local parameter $t$ does not alter this conclusion: its
oriented loop still lifts by the same translation. It also does not change a
coefficient valuation, although it can multiply the constant term of a
normalized section by a nonzero scalar.

### 1.2 The explicit tube chart in `cusp245_exact_arc.md`

For comparison, the second accepted presentation puts
$$z(\tau)=z_0+\tau\widehat\lambda,\qquad
\Omega(\tau)=f_0+z(\tau)-\frac12(z(\tau),z(\tau))\delta_N,
\qquad q=e^{2\pi i\tau},$$
where $\widehat\lambda^2=0$ and $\widetilde N=-N_0$ satisfies
$$\widetilde N f_0=\widehat\lambda,\qquad
\widetilde Nz=-(z,\widehat\lambda)\delta_N,
\qquad \widetilde N\delta_N=0.$$
Define
$$A=f_0+z_0-\frac12(z_0,z_0)\delta_N,\qquad
B=\widehat\lambda-(z_0,\widehat\lambda)\delta_N=\widetilde N A.$$
Isotropy of $\widehat\lambda$ makes the quadratic term in $\tau$ vanish. Hence,
on $q=t$,
$$\boxed{\qquad \Omega(t)=A+\frac{\log t}{2\pi i}B,
\qquad 2\pi i\,\mathcal L\Omega=B,
\qquad \mathcal L^2\Omega=0.\qquad}$$
Moreover $B=\widetilde N\Omega(\tau+1)$.

These formulas exhibit precise first and second logarithmic jets. Both fix
only $N_0$ (with its orientation convention), not a branch polynomial.

## 2. The actual construction has free higher contact jets

Section 3.1 of `cusp245_exact_arc.md` completes the normal coordinate to etale
coordinates $(q,x_2,\ldots,x_d)$ at the selected regular boundary point and
uses the algebraic arc $x_i=a_iq$, with $q=t$. Its only contact requirement is
$q\circ\gamma(t)=t$. The same tangent argument equally permits the actual
algebraic arcs
$$\boxed{\qquad \gamma_{a,b}(t)=
\bigl(t,\ a_2t+b_2t^2,\ldots,a_dt+b_dt^2\bigr).\qquad}$$
They satisfy
$$q\circ\gamma_{a,b}=t,\qquad
x_i'(0)=a_i,\qquad x_i''(0)=2b_i.$$
Fix a good first jet $a$ as in the accepted tangent-controlled selection: its
tangent line avoids the boundary tangent and the tangent cone of the closed
nonactual locus. Every $b$ has that same tangent line, so the corresponding
curve is regular at $p$ and its generic point lies in the prescribed dense open,
after the same shrinking of the punctured arc. Distinct $b$ are distinct arc
data, not reparametrizations, because $q=t$ is held fixed.

For every such arc, a unit $t$-loop has unit $q$-winding. The transverse
coordinates $x_i$ are single-valued, so the two accepted normal calculations
above give exactly the same $N_0$. B24--B25, in the scope quoted in the actual
arc construction, then supply the pulled-back fine one-node family, its full
marking, both involutions, $H$, and the fixed exceptional divisor.

Thus one can keep the first jet $(1;a)$ fixed and vary the second jet $b$
without changing contact one or exact $N_0$. The accepted existence argument
does not select these coefficients. More importantly, the B24 geometric
reconstruction quoted in the report is an existence/uniqueness argument through
Torelli, quotient classification, and reconstruction of the nodal $(4,4)$
curve. It supplies no analytic formula sending $(a,b)$, or any higher jets, to
the Laurent coefficients of that curve. The period-log jet therefore does not
compute the original-frame parity or central branch.

This is a located non-specification, not a claim that original-frame valuations
must vary with $b$. Such a stronger numerical claim would require the missing
period-to-branch comparison.

## 3. An explicit representative over the same $K$

I now use the actual one-node presentation, not the period jets, to obtain the
permitted alternative representative. Let
$$m_{ij}=X_0^{4-i}X_1^iY_0^{4-j}Y_1^j,\qquad i+j\equiv0\pmod2,$$
be the invariant monomial basis, and write the genuine accepted branch section
as
$$F=\sum_{i,j}a_{ij}(t)m_{ij}\in V_K,
\qquad V=H^0(Y,\mathcal O_Y(4,4))^\tau.$$
Choose an off-node second fixed corner $q$, so $a_{00}\ne0$, and put the
persistent node at the opposite fixed corner, so $a_{44}=0$.

### 3.0 Why the $F(q)=1$ presentation descends

Locally, `prop:one-node-family` supplies direct-projective equations normalized
by value one at $q$. Suppose two such equations are compared by an isomorphism
of fully marked one-node cover tuples. The comparison preserves the del Pezzo
quotient, $\tau$, the unique node $p$, and the selected opposite corner $q$.
(An automorphism commuting with $\tau$ and fixing $p$ cannot exchange the two
fixed points of either projective factor; hence it fixes $q$.) If the cover
coordinate comparison has factor $b$, then $F_1=b^2F_2$ downstairs. Since
$F_1(q)=F_2(q)=1$, evaluation gives $b^2=1$. Consequently $F_1=F_2$: the
normalized **branch sections**, not merely their projective classes, glue.
The sign $b=-1$, if present, is only cover-coordinate information.

Apply this on the universal cover of the accepted punctured arc and to the
specified deck isomorphism used for its marked descent. That deck isomorphism
is itself a comparison of fully marked tuples, so it preserves the normalized
branch section. The resulting descended actual cover therefore has $a_{00}=1$.
This uses B24/B25's geometric tuple comparisons, not a coefficient formula or
an odd rescaling of an arbitrary branch section.

For additional bookkeeping, first allow an unnormalized frame and write
$$a_{00}=t^n u,\qquad n=\operatorname{ord}a_{00},\qquad u\in R^\times.$$
Let
$$r=\min_{(i,j)\ne(0,0),\,a_{ij}\ne0}
\bigl(\operatorname{ord}a_{ij}-n\bigr),$$
and choose a positive integer $M>-r$. Define the $K$-automorphism $D_M$ of
$Y=\mathbf P^1\times\mathbf P^1$ by
$$D_M([X_0:X_1],[Y_0:Y_1])=
([X_0:t^MX_1],[Y_0:t^MY_1]).$$
Then
$$\boxed{\qquad D_M^*F=a_{00}m_{00}+
\sum_{(i,j)\ne(0,0)}a_{ij}(t)t^{M(i+j)}m_{ij}.\qquad}$$
The order of $a_{00}m_{00}$ is $n$, and every other nonzero coefficient has
order strictly greater than $n$. Put
$$h=(t^nu)^{-1}D_M^*F.$$
It is an integral $\tau$-invariant section, has least coefficient order zero,
and satisfies
$$\boxed{\qquad h(0)=m_{00}=X_0^4Y_0^4,\qquad
\delta:=n\bmod2.\qquad}$$
The original normalization rule now gives the same-$K$ cover as an integral
representative
$$\mathfrak C_M=\underline{\operatorname{Spec}}_{Y_R}
(\mathcal O_{Y_R}\oplus\mathcal O_Y(-2,-2)w),
\qquad w^2=t^\delta h,$$
where the cover coordinate has been rescaled by $t^{(\delta-n)/2}u^{-1/2}$.
Every unit of $R$ has a square root, so $u^{1/2}$ exists. This is only a scalar
change of cover coordinate on the generic fibre, exactly as in the accepted
normalization theorem, not a base change. If $n$ is even (in particular in an
accepted unit-corner presentation), this gives $w^2=h$ with integral $h$ of
least coefficient order zero and $\delta=0$. If $n$ is odd, dividing the branch
section alone by $a_{00}$ would be an impermissible odd twist, and the actual
same-$K$ equation retains the factor $t$.

Section 3.0 puts the actual accepted descended cover in the case $a_{00}=1$.
Hence its parameters are $n=0$, $\delta=0$, and $D_M^*F$ itself already has
least coefficient order zero. The general-$n$ display is useful only when one
forgets that normalization; it is not an alternative value for the accepted
normalized presentation.

The representative is finite flat and projective, and the finite-double-cover
formula used in `prop:one-node-family` gives
$\omega_{\mathfrak C_M/R}\simeq\mathcal O_{\mathfrak C_M}$.

### 3.1 Generic pair, marking, and exact monodromy

On $Y_K$, $D_M$ fixes both chosen fixed corners, commutes with
$\tau([X_0:X_1],[Y_0:Y_1])=([X_0:-X_1],[Y_0:-Y_1])$, and preserves the class
$\mathcal O(1,1)$. Pulling back the double cover gives a $K$-isomorphism of
singular covers, with $w$ identified with the old cover coordinate. The two
involutions remain
$$\iota_{\rm dP}:(Y,w)\mapsto(Y,-w),\qquad
\iota_{\rm Co}:(Y,w)\mapsto(\tau Y,-w).$$
The node section is preserved, so the $A_1$-blow-up is equivariant and $D_M$
identifies the exceptional conics. Hence $H$, $E$, $R=2H-E$, and
$B_\kappa=R+\kappa E$ are transported, with all their generic intersection and
ampleness statements unchanged.

For the stronger full-marking assertion, let
$\Phi:\widehat{\mathcal X}^*\to\widehat{\mathcal X}'^*$ be the isomorphism over
the punctured disc induced by $D_M$. Pullback along $\Phi$ is a morphism of
integral Betti local systems
$$\Phi^*:\mathcal H'\longrightarrow\mathcal H,$$
not just a fibrewise numerical comparison. If $m:L_{\Delta^*}\to\mathcal H$ is
the accepted flat full K3 marking, define
$$m'=(\Phi^*)^{-1}\circ m.$$
This is flat and carries the two fixed involutions, $H$, and $E$ to their stated
counterparts. Naturality under the deck transformation gives literally the
same operator on the fixed reference lattice:
$$\log T'=\log T=\mu N_0.$$
The isomorphism introduces no further finite-order factor or ramification multiplier; it retains those already recorded in the algebraic construction.
The base parameter is unchanged throughout.

## 4. Full central branch and involution data

In either parity case, set $s=X_0^2Y_0^2$, a section of
$\mathcal O_Y(2,2)$. The normalized branch section specializes to the exact
divisor
$$V(h(0))=4L_X+4L_Y,
\qquad L_X=V(X_0),\quad L_Y=V(Y_0).$$
Thus it has two nonreduced components, each of multiplicity four. At their
intersection $p=L_X\cap L_Y$, affine coordinates $x=X_0/X_1$, $y=Y_0/Y_1$ give
$$h(0)=x^4y^4,$$
of total multiplicity eight. These are higher-multiplicity, nonreduced central
branch data, as required for consistency with nonzero unipotent monodromy; no
ordinary-double-point-only assertion is being made.

For $\delta=0$ the central cover is reduced but reducible and is not reduced
SNC:
$$w^2-s^2=(w-s)(w+s).$$
It has two components
$$\Sigma_+=\{w=s\},\qquad \Sigma_-=\{w=-s\},$$
each mapping isomorphically to $Y$. Their scheme intersection is
$$\Sigma_+\cap\Sigma_-=\{w=s=0\},$$
whose reduction is $L_X\cup L_Y$. At a general point of either line, $s=0$ has
order two, so the components intersect with nonreduced multiplicity two; their
tangent planes coincide there. The intersection point $p$ is still more
singular. The two actions exchange these components:
$$\iota_{\rm dP}(\Sigma_\pm)=\Sigma_\mp,\qquad
\iota_{\rm Co}(Y,w)=(\tau Y,-w),$$
while their product $(Y,w)\mapsto(\tau Y,w)$ preserves each component.

For $\delta=1$ the central cover has equation
$$w^2=0.$$
It is nonreduced, with reduced underlying surface $Y$ and nilpotent ideal
generated by $w$. The regular formulas $(Y,w)\mapsto(Y,-w)$ and
$(Y,w)\mapsto(\tau Y,-w)$ preserve that ideal and specialize both involutions.
This is a genuinely different central degeneration, not something that may be
silently identified with the $\delta=0$ component splitting.

In both cases, closure of the horizontal fixed exceptional divisor in the
equivariant $A_1$-resolution retains an effective central cycle, and
$B_\kappa$ and both involutions are transported by the same $K$-isomorphism.
No purity or SNC conclusion is inferred from that closure alone. In a general
unnormalized frame the parity $n\bmod2$ at the selected off-node corner is the
remaining coefficient datum; in the actual descended $F(q)=1$ presentation it
is zero by Section 3.0.

### 4.1 The fixed-node step, polarizer, and retained root

For the actual case $\delta=0$, let $b:\widetilde Y_R=\operatorname{Bl}_{p(R)}Y_R\to Y_R$,
with exceptional divisor $\varepsilon$. The generic ordinary node makes $h$ vanish
to order at least two along $p(R)$, so define
$\overline h=b^*h/\varepsilon^2$ and
$$\overline{\mathfrak C}=\{u^2=\overline h\},\qquad
\overline s=b^*s/\varepsilon,$$
where $u$ lies in $M=b^*\mathcal O(2,2)(-\varepsilon)$. The canonical calculation
$$\omega_{\widetilde Y_R/R}\otimes M
=b^*\bigl(\omega_{Y_R/R}(\varepsilon)\bigr)
 \otimes b^*\mathcal O(2,2)(-\varepsilon)
\simeq\mathcal O$$
shows that this finite flat model is relatively $K$-trivial and agrees with the
accepted resolved family over $K$. In the chart $(x,y)=(x,xY)$ and $w=xu$, the
actions are
$$\iota_{\rm dP}(x,Y,u)=(x,Y,-u),\qquad
\iota_{\rm Co}(x,Y,u)=(-x,Y,u).$$
Thus $\iota_{\rm Co}$ fixes $\varepsilon=\{x=0\}$ pointwise. Its pullback gives
an effective root family $E$, finite flat of degree two over $\varepsilon$;
hence effective root closure is retained on the original trait.

The central strict branch is completely explicit:
$$\operatorname{div}(\overline h_0)
=4\widetilde L_X+4\widetilde L_Y+6\varepsilon_0.$$
Indeed, in the two charts it is $x^6Y^4$ and $X^4y^6$. Also
$\overline h_0=\overline s^{\,2}$, so the central cover has two reduced graph
components isomorphic to $\widetilde Y_0$, with intersection restricting on
either one to
$$\operatorname{div}(\overline s)
=2\widetilde L_X+2\widetilde L_Y+3\varepsilon_0.$$
It is therefore still not SNC, but these equations identify every remaining
multiplicity rather than hiding it in an unknown central branch type.

On the resolved model put
$$A=\pi^*(-K_{\widetilde Y}),\qquad
B_\kappa=(1-\kappa)A+2\kappa H.$$
The central class $-K_{\widetilde Y_0}$ is ample: its square is $7$, its degree
on the exceptional line is $1$, its degree on a strict ruling through $p_0$ is
$1$, and for any other strict transform of an $(a,b)$-curve of multiplicity
$m\le\min(a,b)$ its degree is $2a+2b-m>0$. The exact Nakai--Moishezon
statement used here is Hartshorne, *Algebraic Geometry*, Appendix A, Theorem
5.1: on a scheme proper over an algebraically closed field, a Cartier divisor
$D$ is ample precisely when $D^r\cdot Z>0$ for every integral closed
$r$-dimensional subscheme $Z$, $r>0$. The hypotheses are the displayed
positivity on the proper blown-up surface and on every integral curve, so the
theorem makes $-K_{\widetilde Y_0}$ ample.
Finite pullback makes $A_0$ ample, while $H_0$ is nef. For rational
$0<\kappa<1$, clear denominators in
$(1-\kappa)A_0+2\kappa H_0$ and apply the same criterion: the $A_0^2$ term is
positive, all cross terms are nonnegative, and every integral curve has positive
$A_0$-degree and nonnegative $H_0$-degree. Thus
$$B_{\kappa,0}=(1-\kappa)A_0+2\kappa H_0$$
is ample; real $\kappa$ follows by openness and density of the rational chamber.
Moreover
$$B_\kappa\cdot E=(1-\kappa)A\cdot E=2(1-\kappa)>0,$$
so positive basepoint-free multiples do not contract the root.

Finally, fix rational $0<\kappa<1$. Replace $B_\kappa$ by a positive Cartier,
relatively basepoint-free, $G$-linearized multiple, where $G$ is the four-element
group of the two involutions. Choose points on every central surface component
and every irreducible positive-dimensional singular stratum, together with all
designated zero-dimensional singular strata, and close this finite set under
$G$. Relative basepoint-freeness gives a global section $s$ nonzero at each of
these finitely many points. The orbit product $\prod_{g\in G}g^*s$ is invariant,
represents a positive multiple of $B_\kappa$, and avoids all those central
strata. This is an effective invariant adapted divisor **on the displayed
non-SNC model**; no stable Proj is needed and no section is claimed for a future
chamber.

## 5. Exact remaining modification problem

What is now explicit is a same-$K$, $K$-trivial representative of the accepted
normalized cover, with $v'=0$, $\delta'=0$, central branch $4L_X+4L_Y$, both
regular actions, and the proof that the marked generic pair and $\mu N_0$ are
unchanged. The arbitrary-frame parity is separately recorded by
$\operatorname{ord}a_{00}\bmod2$; it is not needed in the accepted normalized
presentation.

What remains is the genuine reduced-SNC Kulikov modification of $w^2=h$,
simultaneously with the persistent node-section resolution, both involutions,
and the central adapted polarizer. The equations above supply the actual
nonreduced strata that such a modification must address. They do not themselves
constitute that filling.

## Source scope used

* `@prop:one-node-family`: normalization at a second fixed corner, the finite
  flat $(4,4)$ double cover, its equivariant $A_1$-resolution, both actions, and
  the trivial-dualizing-sheaf formula.
* B24--B25 as used in `global-marking.md`: the fine marked one-node family over
  $O$ and descent with the specified full monodromy lift. No explicit period
  polynomial inversion is attributed to them.
* `global-marking.md`, Section 4.1--4.2, and `cusp245_exact_arc.md`, Section
  3.1: the two displayed tube coordinates and the contact-one algebraic-branch
  construction. The derivative and higher-jet formulas above are direct
  computations from those statements.
