# Kulikov existence and central branch multiplicities

Let \(A=\operatorname{Spec}\mathbf C[[t]]\), \(K=\mathbf C((t))\), and
\(Y_A=(\mathbf P^1\times\mathbf P^1)_A\). The integral representative in
[actual-arc-formal-double-cover.md](actual-arc-formal-double-cover.md) is
\[
 \mathfrak X_\delta^\sharp=\{w^2=t^\delta f\},\qquad
 \delta\in\{0,1\},\qquad
 f\in H^0(Y_A,\mathcal O(4,4))^\tau,\qquad f_0\ne0.
\]
Write \(C_0=V(f_0)\). The smooth generic K3 surface \(X_K\) is the minimal
resolution of \(\mathfrak X_{\delta,K}^\sharp\); its branch curve has one
ordinary node. The exceptional curve is the labelled \(E_K\) of
[canonical-fixed-divisors.md](canonical-fixed-divisors.md).

For the algebraic family in
[corrected-cusp245-marking.md](../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md),
the full monodromy is \(T=\exp(mN_0)\), where
\[
 m=dk\prod_i r_i,\qquad N_0\ne0,\qquad N_0^2=0.
\]
The analytic contact-one family has logarithm \(N_0\); its formal or
algebraic realization over the original trait remains a separate
requirement.

## Kulikov existence and the base-change exponent

**Proposition 1.** Let \(T=T_{\mathrm{ss}}T_{\mathrm u}\) be the Jordan
decomposition of the full monodromy of an algebraic K3 surface over \(K\),
and let \(M\) be the order of \(T_{\mathrm{ss}}\). After \(t=s^e\), a
proper algebraic-space Kulikov model exists if and only if \(M\mid e\).
In particular, a Kulikov
model over the original trait exists if and only if \(T\) is unipotent.

**Proof.** Base change replaces \(T\) by \(T^e\). Its semisimple part is
\(T_{\mathrm{ss}}^e\), so \(T^e\) is unipotent exactly when \(M\mid e\).
A semistable model has unipotent monodromy
[@AE23, §3C]. The converse for a K3 surface over \(\mathbf C((s))\) is
[@HT17, Theorem 35]. Thus the least possible positive exponent is \(M\).
\(\square\)

The finite-base-change statement of [@AE23, Theorem 3.2] alone does not
give this converse over the original trait. Regularity of both specified
involutions, a reduced-SNC model with the required literal divisor
relatively big and nef, and comparison with the prescribed stable pair
are additional requirements.

For the supplied algebraic cusp family, \(T=\exp(mN_0)\) is already
unipotent, so \(M=1\). Nonequivariant Kulikov existence over this trait
therefore follows from Proposition 1. Its logarithm remains \(mN_0\);
a further base change of degree \(e\) would replace it by \(emN_0\).

## The persistent node and its blow-up

First take \(\delta=0\). The unique geometric node of the generic branch
curve is a \(K\)-point. Properness of \(Y_A\) extends it uniquely to a
section \(N\to A\). In local coordinates its defining identities are
\[
 f(t,x(t),y(t))=f_x(t,x(t),y(t))=f_y(t,x(t),y(t))=0.
\]
They hold on the whole section because they hold at its generic point.
Differentiating the first identity gives
\[
 f_t(t,x(t),y(t))
 +f_x(t,x(t),y(t))x'(t)+f_y(t,x(t),y(t))y'(t)=0,
\]
hence \(f_t=0\) along \(N\). Thus the double-cover total space is singular
along the section \(w=0\) over \(N\).

This argument extends the unique generic node. It does not identify the
entire relative singular locus with that section: additional singularities
can occur centrally, and the branch Hessian can degenerate at the special
point of the section.

**Proposition 2.** Blowing up this section preserves the relative
dualizing class. If the branch Hessian remains nondegenerate along the
whole section, the blow-up resolves the transverse \(A_1\) singularities
there. Without that hypothesis the blow-up need not be regular.

**Proof.** Translate coordinates so that \(N=(x=y=0)\). The identities
above give \(f\in(x,y)^2\). Embed the cover in the smooth four-dimensional
space
\[
 W=\operatorname{Tot}_{Y_A}\mathcal O_{Y_A}(2,2).
\]
Its equation \(w^2-f\) has multiplicity exactly two along the smooth
codimension-three centre \(N=(x=y=w=0)\), because the coefficient of
\(w^2\) is one. Let \(b:\widetilde W\to W\) be the blow-up, with exceptional
divisor \(F\), and let \(\widetilde{\mathfrak Z}\) be the strict transform
of \(\mathfrak Z=\{w^2=f\}\). On an \(x\)-chart, the substitutions
\(y=xu,\ w=xv\) give a
Jacobian factor \(x^2\). Hence
\[
 K_{\widetilde W/A}=b^*K_{W/A}+2F,\qquad
 \widetilde{\mathfrak Z}=b^*\mathfrak Z-2F.
\]
The map \(\pi:\widetilde{\mathfrak Z}\to\mathfrak Z\) is the blow-up
of the cover along \(N\).
Adjunction therefore gives
\[
 \omega_{\widetilde{\mathfrak Z}/A}
 \simeq\pi^*\omega_{\mathfrak Z/A}
 \simeq\mathcal O_{\widetilde{\mathfrak Z}}.
\]
If the branch Hessian is nondegenerate, the formal Morse lemma over
\(\mathbf C[[t]]\) reduces the branch equation near \(N\) to \(x^2+y^2\).
The cover is then a transverse \(A_1\) family. Blowing up the section gives
the minimal resolution in each fibre; its exceptional divisor is a smooth
conic over the trait.

For a degeneration of the Hessian, consider
\[
 f=x^2+t^2y^2+y^4.
\]
The origin is an ordinary branch node for \(t\ne0\). On the \(y\)-chart
of the blow-up, \(x=yu,\ w=yv\) gives
\[
 v^2-u^2-t^2-y^2=0.
\]
All four partial derivatives vanish at the origin. The transformed total
space is still singular, although the adjunction calculation remains
valid. \(\square\)

## Reduced branch curves with multiplicity-two singularities

**Lemma 3.** Suppose \(C_0\) is reduced and every singular point of
\(C_0\) has multiplicity two. Then the central surface
\(\mathfrak X_{0,0}^\sharp=\{w^2=f_0\}\) is normal and has only rational
double points.

**Proof.** At a singular point, choose a coordinate \(x\) for which
the quadratic part has a nonzero \(x^2\) coefficient. Weierstrass
preparation writes the completed local branch equation as
\[
 f_0=u(x,y)\bigl(x^2+a(y)x+b(y)\bigr),
\]
with \(u\) a unit. A square root of \(u\) can be absorbed into \(w\).
Completing the square in \(x\) gives
\[
 w'^2=x'^2+c(y).
\]
Reducedness implies \(c\ne0\), while the multiplicity-two hypothesis gives
\(\operatorname{ord}_y(c)=r\ge2\). Write \(c=y^r v(y)\), with \(v\) a unit,
and absorb an \(r\)-th root of \(v\) into \(y\). The resulting surface
equation is
\[
 uv=y^r,
\]
the rational double point \(A_{r-1}\). Away from these finitely many
points the double cover is smooth, including above smooth points of the
branch curve. The central cover is therefore normal with only the stated
rational double points. \(\square\)

The lemma includes cusps and higher tangencies of multiplicity two.
An ordinary node is only the case \(r=2\); the hypothesis is not restricted
to ordinary nodes.

**Proposition 4.** Under the hypotheses of Lemma 3, the monodromy of the
smooth generic K3 surface has finite order, for either parity \(\delta\).
If it is unipotent, it is the identity; a Kulikov completion then has
Type I central fibre.

**Proof.** For \(\delta=0\), the generic contracted cover has its single
\(A_1\) singularity, and Lemma 3 describes every singularity of the
central fibre. Thus all geometric fibres are normal surfaces with only
rational double points. The relative singular locus is proper with finite
fibres, hence finite over \(A\).

Artin's simultaneous-resolution theorem applies to this whole proper
family. After a finite extension \(A'\to A\), it gives a smooth proper
algebraic space over \(A'\), whose fibres are the minimal resolutions
[@Art74, Theorem 2; @LM18, proof of Proposition 3.1].
The generic fibre is the given \(X_K\) after extension, by uniqueness
of the minimal resolution. Smooth proper base change applies to these
algebraic-space models [@LM18, Theorem 2.4 and the preceding paragraph].
The residue field is \(\mathbf C\), so the absolute Galois group equals
inertia and acts trivially. If \(e\) is the ramification index, then
\(T^e=1\).

For \(\delta=1\), first take \(t=s^2\). On the generic fibre,
\(v=w/s\) gives
\[
 v^2=f(s^2).
\]
The integral double cover defined by this equation has the same
reduced central branch curve and only rational double points in its
fibres. Its relative singular locus is finite, so the total space is
regular in codimension one; as a hypersurface it satisfies \(S_2\).
It is therefore normal. Adjoining \(v=w/s\), which satisfies the monic
equation \(v^2=f(s^2)\), is finite and birational over the base-changed
cover. Thus this new model is its normalization. Applying
the preceding simultaneous-resolution argument after this quadratic
extension again gives potential good reduction. Thus a finite power of
the original monodromy is the identity.

A finite-order unipotent transformation in characteristic zero is the
identity. The Kulikov type for trivial monodromy is Type I
[@AE23, Theorem 3.13]. \(\square\)

The quadratic change in the proof removes the scalar twist; it need not
be the least base change giving a Kulikov model. Under an identification
of the generic fibres, the two descents satisfy
\[
 T_1=\sigma^*T_0,\qquad \sigma^*T_0=T_0\sigma^*,
\]
where \(\sigma\) is the double-cover involution. Indeed, \(s\mapsto-s\)
fixes \(w=sv\) precisely when it also sends \(v\mapsto-v\).
The order of this product is not determined by \(\delta\) alone.

A multiplicity-two central branch germ also does not determine a
one-parameter deformation of the form \(uv=y^r+h(t)\).
For the particular family \(uv=y^r+t^k\), the roots of \(y^r+t^k\)
are permuted by the \(k\)-th power of an \(r\)-cycle. Under the
\(A_{r-1}\) Weyl-group description of the simultaneous-resolution cover
[@Art74, discussion after Theorem 2], this is the corresponding Coxeter
power on the vanishing lattice.
For \(r=2\), this is the Picard–Lefschetz reflection to the \(k\)-th
power, trivial for even \(k\).

For a different deformation, take
\[
 uv=y^3+ty.
\]
The roots are \(0,\sqrt{-t},-\sqrt{-t}\). A loop around \(t=0\)
exchanges the last two and fixes the first, giving a transposition in
\(W(A_2)=S_3\). On
\(A_2=\{(a,b,c)\in\mathbf Z^3:a+b+c=0\}\), this action has order two.
A Coxeter element is a three-cycle, whose powers have orders one or
three. Thus this deformation has finite monodromy which is not a
Coxeter power.

## Consequence for the cusp-245 family

For the supplied algebraic family,
\[
 T=\exp(mN_0)\ne1
\]
is unipotent. Proposition 4 therefore forces the alternative
\[
 C_0\ \text{is nonreduced}
 \quad\text{or}\quad
 C_0\ \text{has a point of multiplicity at least three}.
\]
This is a necessary condition on its central branch section. Neither
alternative is a sufficient condition for a Type II degeneration or for
the required simultaneous regular nef model. The precise \(f_0\), its
singularities, and the parity \(\delta\) still require determination.

Construct the common regular \(K\)-trivial reduced-SNC model over this
same trait with both regular involutions and the literal
\(\mathcal R+\kappa\mathcal E\) relatively big and nef. Preserve its
logarithm \(mN_0\), the full marking and the separate divisor labels.
For the analytic contact-one family, supply its formal or algebraic
realization with exact logarithm \(N_0\). The fixed-locus analysis,
stable-root purity and comparison, quotient/conductor formula, prescribed
stable contraction and component gluing remain the requirements of
[problem.md](../problem.md).

## Retained computation record

The incoming proof was attributed to member `m2` of direction `d5`.
The saved output of `verify_kummer_criterion.py` records a zero exit for
local normal forms, reflection powers, deck descent and intersection
identities. Those identities do not establish a nondegenerate Hessian at the
special point, a Coxeter-power form for every deformation, or an exact
quadratic Kulikov base-change exponent. The global finite-order statement
above follows from simultaneous resolution. The saved script and output
are unchanged; no tests, checkers, builds or renders were run during this
source correction.
