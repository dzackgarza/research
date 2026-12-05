# Limiting periods and the marked one-node chamber

Let \(L=L_{K3}\), \(S=S_{\rm Co}\), \(T=S^\perp\), and write
\(\iota=I_{\rm Co}\), \(j=J_{\rm dP}\) for the actual reflected
involutions. Let
\[
 I=\mathbf Z\eta+\mathbf Z\lambda\subset T,\qquad
 \Lambda=I^\perp/I.
\]
The plane \(I\) is primitive in the full K3 lattice by
[global-marking.md, §2](../../669-marked-cusp245-arc/work/global-marking.md)
and primitivity of \(T\subset L\). The Type II period lattice
is \(\Lambda\) [@AE23, Proposition 3.20].
Multiplication of the monodromy logarithm \(N_0\) by the
recorded positive integer \(m\) leaves \(I\) and \(\Lambda\)
unchanged.

## Integral anti-invariance

The reflected marking gives
\[
 \iota|_S=1,\qquad \iota|_T=-1,\qquad j|_T=-1,\qquad
 S_{\rm dP}=L^{j=1}\subset S
\]
(@thm:reflected-pair-integral-gluing).
Consequently
\[
 \begin{aligned}
 \Lambda_{\mathbf Q}^{+\iota}&=S_{\mathbf Q},&
 \operatorname{rk}\Lambda_{\mathbf Q}^{-\iota}&=7,\\
 \Lambda_{\mathbf Q}^{+j}&=(S_{\rm dP})_{\mathbf Q},&
 \operatorname{rk}\Lambda_{\mathbf Q}^{-j}&=15.
 \end{aligned}
\]
The positive eigenspace ranks are \(11\) and \(3\).

**Proposition.** Let \(D\) be an elliptic curve and
\(\psi\in\operatorname{Hom}(\Lambda,D)\). For an involution \(g\),
\[
 \psi\circ g=-\psi
 \quad\Longleftrightarrow\quad
 \psi\bigl((1+g)\Lambda\bigr)=0.
\]
For the displayed cusp-245 marking,
\[
 (1+j)\Lambda\subseteq(1+\iota)\Lambda.
\]
Hence \(\iota\)-anti-invariance implies \(j\)-anti-invariance,
including on every finite component of these character groups.

**Proof.** The equivalence is the identity
\(\psi(x+gx)=\psi(x)+\psi(gx)\).
For the inclusion, use the integral decomposition
\[
 L=U_1\perp U_2\perp U_3\perp E_{8,1}\perp E_{8,2}
\]
of @thm:reflected-pair-integral-gluing. Put
\(\delta=e_0-e_1\), \(\zeta=e_0+e_1\), and identify the two
\(E_8\) summands through their displayed bases. The involutions
agree on \(U_1\perp U_2\perp U_3\); on the \(E_8\) summands,
\[
 \iota(p,q)=(q,p),\qquad j(p,q)=(-p,-q).
\]
The cusp vectors are
\[
 \eta=e_2-e_4,\qquad
 \lambda=2\zeta+(\ell,-\ell),
 \qquad
 \ell=-4a_1-5a_2-7a_3-10a_4-8a_5-6a_6-4a_7-2a_8.
\]
These are the integral coordinates of
[unramified-ae-coordinate-log-stable.md, §1](../../669-marked-cusp245-arc/work/unramified-ae-coordinate-log-stable.md).
The vector \(\ell\) is primitive in the unimodular \(E_8\)
summand, so \(z\mapsto(z,\ell)\) maps it onto \(\mathbf Z\).

For \(x=(x_U,p,q)\in I^\perp\), write the \(U_1\)-part of
\(x_U\) as \(ae_0+be_1\). Choose \(z\in E_8\) with
\((z,\ell)=-(a+b)\), and put \(y=(x_U,z,-z)\).
Then
\[
 (y,\eta)=(x,\eta)=0,\qquad
 (y,\lambda)=2(a+b)+2(z,\ell)=0.
\]
Thus \(y\in I^\perp\). The actions agree on \(x_U\), and
\[
 (1+\iota)(z,-z)=0=(1+j)(p,q),
\]
so \((1+\iota)y=(1+j)x\) in \(L\). Both involutions negate
\(I\), and the equality descends to \(\Lambda\). \(\square\)

Restriction to \(S\) gives the necessary condition
\(\psi(S)\subset D[2]\). This restriction alone is insufficient
on an arbitrary integral involution lattice. For example, if
\(g\) exchanges the basis of \(\mathbf Z^2\), take
\(\psi(e_1)=p\ne0\) in \(D[2]\) and \(\psi(e_2)=0\).
Then \(\psi(\mathbf Z(e_1+e_2))\subset D[2]\), but
\(\psi\circ g\ne-\psi\).
The integral norm-image calculation supplies the implication
for the actual marking.

On the component \(S\subseteq\ker\psi\), both anti-invariance
conditions hold because \((1+\iota)\Lambda\subseteq S\).
On tangent spaces, their equations are
\(\Psi(S_{\mathbf Q})=0\) and
\(\Psi((S_{\rm dP})_{\mathbf Q})=0\), respectively.
These period equations impose no choice of a regular central
extension of either involution.

## The one-involution smoothing theorem

The smoothing of [@AE22, Theorem 8.3] retains one involution
and has general fibre in \(F_S\), with the specified monodromy
invariant \(\lambda\). Its proof uses an anti-invariant central
period. The Type II construction is [@AE22, §8H].
The space \(F_S\) allows Picard lattices larger than \(S\)
while fixing the invariant lattice of the involution
[@AE22, §2C].

The regularity distinction occurs in the source construction:
for nongeneric central surfaces with additional equatorial
\((-2)\)-curves, the smoothing involution can be birational
on the total space, with indeterminacy on those curves
[@AET23, proof of Theorem 6.35].
A divisor model also requires relative nefness and a central
divisor containing no stratum [@AE23, Definition 3.11].

For the cusp coordinates,
\[
 \eta^{\perp T}/\mathbf Z\eta
 \simeq\mathbf Z\zeta\perp E_8(2)
\]
has signature \((1,8)\) and two-elementary type \((9,9,1)\).
The vector \(\lambda\) is isotropic there, and the full
logarithm is
\[
 N_0x=(x,\lambda)\eta-(x,\eta)\lambda.
\]
For the algebraic family it is \(mN_0\), with monodromy
invariant \(m\lambda\) [@AE23, Theorem 3.13].
The integral anti-invariance proposition applies to either
normalization.

## The ample chamber and the actual arc

Put \(A=2H-\delta\), the class of \(R\), so
\(B_\kappa=A+\kappa\delta\). The marked one-node image
\(O\) of @thm:B24 has \(A\) ample. Its root-hyperplane
exclusions include the integral classes
\[
 d^2=-2,\qquad d\cdot A=0,\qquad \omega\cdot d=0.
\]
At such a period, \(d\) is algebraic and K3 Riemann–Roch
makes one of \(d,-d\) effective. The equality \(A\cdot d=0\)
then contradicts ampleness. Membership in \(F_S\) alone
does not specify the marked one-node ample chamber.

**Problem (arc–chamber compatibility).** Construct the
one-involution integral-affine smoothing with the full marked
period map of the chosen cusp-245 family. Its punctured map
must factor through \(O/\Gamma_{\rm lab}\), retain
\(H,\delta\), both labelled involutions and the chamber
containing \(A\), and agree with the given marked family,
including its descent cocycle. Match the full logarithm
\(mN_0\), the limiting mixed marking and all recorded
ramification indices. For the contact-one analytic arc,
establish this comparison over the original disk with
logarithm \(N_0\), together with the formal or algebraic
realization required by a trait construction.

Factorization through the one-node locus supplies the
fibrewise geometric tuple by @thm:B25. The simultaneous
regular extension to one Kulikov model and relative nefness
of the literal \(\mathcal R+\kappa\mathcal E\) remain the
realization problem of
[typeii-central-constraint.md](typeii-central-constraint.md).
A construction retaining a different effective section
also requires the prescribed-pair comparison in
[invariant-adapted-sections.md](invariant-adapted-sections.md).
