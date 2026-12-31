# An integral double cover for the algebraic cusp-245 family

Let \(A=\operatorname{Spec}\mathbf C[[t]]\), \(K=\mathbf C((t))\),
and let \(\widehat X_K\) be the resolved one-node Horikawa surface
from [the algebraic construction](../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md).
Its full logarithm is \(mN_0\), with
\(m=dk\prod_i r_i\) as recorded there. The separate contact-one
analytic arc has logarithm \(N_0\); it supplies a \(K\)-surface
only after a formal or algebraic realization has been established.

The Horikawa structure contracts the exceptional curve \(E_K\)
and gives
\[
 \widehat X_K\longrightarrow X_K^\sharp
 \xrightarrow{\pi_K}Y_K,\qquad Y=\mathbf P^1\times\mathbf P^1.
\]
Let \(L=\mathcal O_Y(2,2)\), and write \(z^2=F\) for its double
cover equation, with
\[
 F\in H^0(Y,L^{\otimes2})^\tau\otimes_{\mathbf C}K.
\]
The actual involutions act by \(z\mapsto-z\), over
\(\operatorname{id}_Y\) and over \(\tau\), respectively
(@prop:local-operators, @prop:one-node-family).

## Integral normalization

**Proposition.** There are
\[
 f\in H^0(Y,L^{\otimes2})^\tau\otimes_{\mathbf C}\mathbf C[[t]],
 \qquad f(0)\ne0,\qquad \delta\in\{0,1\},
\]
such that
\[
 \mathfrak C^\sharp
 =\underline{\operatorname{Spec}}_{Y_A}
   (\mathcal O_{Y_A}\oplus L_A^{-1}),\qquad w^2=t^\delta f,
\]
is a projective flat \(A\)-scheme, finite flat of degree two over
\(Y_A\), with both involutions regular and
\(\omega_{\mathfrak C^\sharp/A}\simeq\mathcal O_{\mathfrak C^\sharp}\).
Its generic contracted cover, and hence its minimal resolution
with the labelled \(E_K,R_K,H\), is the supplied Horikawa cover
over the same field \(K\).

**Proof.** In a fixed basis of \(H^0(Y,L^{\otimes2})^\tau\),
let \(v\) be the least valuation of the coefficients of \(F\).
Put
\[
 f=t^{-v}F,\qquad
 \delta\equiv v\pmod2,\quad 0\le\delta\le1,\qquad
 w=t^{(\delta-v)/2}z.
\]
One coefficient of \(f\) is a unit and
\[
 w^2=t^{\delta-v}F=t^\delta f.
\]
The scalar change lies in \(K^\times\); no extension of \(K\)
occurs. The two involutions retain their formulas and preserve
the integral equation because \(f\) is \(\tau\)-invariant.
Their relations hold on this algebra.

The covering algebra is locally free of rank two. Its relative
dualizing sheaf is
\[
 \omega_{\mathfrak C^\sharp/A}
 \simeq\pi^*(\omega_{Y_A/A}\otimes L_A)
 \simeq\mathcal O_{\mathfrak C^\sharp}.
\]
Indeed, locally the cover is the Cartier hypersurface
\(w^2-t^\delta f=0\) in the total space of \(L_A\);
adjunction gives the displayed formula, including when the
central fibre is nonreduced. Projectivity follows from finiteness
over the projective scheme \(Y_A\). \(\square\)

The central equations are
\[
 \mathfrak C^\sharp_0:
 \begin{cases}
  w^2=f(0),&\delta=0,\\
  w^2=0,&\delta=1.
 \end{cases}
\]
The second is nonreduced. In the first, \(f(0)\ne0\) means a
nonzero section, not a smooth branch curve; its central
singularities depend on that section.

## Equivariant Kulikov modification

**Problem (ARC-SEMISTABLE).** For the actual data \((f,\delta)\),
construct a proper birational model \(\mathfrak X\to A\) with
generic fibre the supplied resolved \(\widehat X_K\), regular
total space, reduced SNC central fibre, and trivial relative
canonical bundle. Extend both actual involutions regularly to
this model. Construct an invariant effective relatively big
and nef divisor in a positive multiple of \(B_\kappa=R+\kappa E\),
whose central restriction contains no component, double curve,
or triple point, and retain the closure of \(E_K\).

For the prescribed pair, require the literal closures
\(\mathcal R+\kappa\mathcal E\) to give the divisor model.
If an auxiliary section is used, compare its stable contraction
and labels with those of
\((X_K,\epsilon(R_K+\kappa E_K))\), as specified in
[invariant-adapted-sections.md](invariant-adapted-sections.md).
The fixed-divisor argument in
[typeii-central-constraint.md](typeii-central-constraint.md)
proves stratum avoidance once a common regular model exists;
relative nefness and that model's existence remain required.

A model over this unchanged trait retains \(mN_0\).
For the analytic contact-one arc, the corresponding problem also
includes its formal or algebraic realization over the original
trait, with logarithm \(N_0\). The normalization proposition
does not eliminate any ramification index already used to
construct the algebraic family.
