# An alternate cusp-245 arithmetic and analytic certificate

## Statement and relation to the prescribed marking

This note retains the second explicit lattice certificate and its tube
calculation. Write its operator as \(N_{\mathrm{alt}}\), to distinguish it
from the operator \(N\) of
[corrected-cusp245-marking.md](corrected-cusp245-marking.md), which uses the
original transported \(\ell\)-vector. The coordinate \(q=e^{2\pi i\tau}\)
below has positive-loop logarithm \(-N_{\mathrm{alt}}\). Its exact
normalization is a statement on the partial toroidal chart before the
residual arithmetic quotient.

The alternate certificate does not replace the prescribed marked vector.
Section 5 specifies the full marked comparison that would be necessary to
use it for that purpose. Nor does the analytic construction by itself give
an algebraic K3 surface over \(\mathbb C((t))\). The actual algebraic family
and the completion of the prescribed pair after finite extension are
constructed in corrected-cusp245-marking.md, Sections 4--6, with every local
index included in the final logarithm \(mN\).

The stronger assertion formerly made here, that the specified divisor
\(R+\kappa D\), both regular actions, and its stable model are obtained over
the original analytic chart base without further ramification, is not
proved by [@HT17, arXiv:1411.6259v2, Theorem 35]. The same-base adapted-divisor
question remains precise; it is not replaced by a choice of a general
section of a high multiple. The original problem also continues to require
the genus-zero effective root on the required model, the full quotient
formula, and the actual conductor comparison.

## 1. The alternate root-and-plane dictionary

Write
\[
 T_{\mathrm{En}}=U\oplus U(2)\oplus E_8(2)
\]
with hyperbolic bases \((u,v)\), \((A,B)\), where
\(uv=1\), \(AB=2\), and all four basis vectors are isotropic. Set
\[
 \delta=u-v,\qquad \zeta=u+v,\qquad
 T_{\mathrm{Co}}=\delta^{\perp T_{\mathrm{En}}}
   =\mathbb Z\zeta\oplus U(2)\oplus E_8(2).
\]
Thus \(\delta^2=-2\) and \(\zeta^2=2\). Sterk's cusp-2 white root 10
has common lift \(\pm\delta\), as used in
thm:coble-cusp-admissibility(2),(4). The full reflected-pair marking
thm:reflected-pair-integral-gluing carries the actual exceptional curve
\(D\) of a one-node Horikawa cover to \(\delta\), carries \(H\) to the
standard degree-four class, and intertwines both reflected involutions.
It includes the full unimodular K3 gluing. In particular, the fixed node
of the old diagram is not substituted for this vector.

Choose the two orthogonal roots \(c_1,c_2\) used in the retained
coordinate certificate and put
\[
 \lambda_{\mathrm{alt}}=2A+B+c_1+c_2,\qquad
 \delta_N=-2\zeta+2A-B,\qquad
 w_N=\delta_N-\lambda_{\mathrm{alt}}.
\]
Here \(c_i^2=-4\) in \(E_8(2)\). Expansion gives
\[
 \lambda_{\mathrm{alt}}^2=\delta_N^2=w_N^2=0,\qquad
 (\lambda_{\mathrm{alt}},\delta_N)
 =(\lambda_{\mathrm{alt}},w_N)=(\delta_N,w_N)=0.
\]
The displayed coordinates are
\[
 \lambda_{\mathrm{alt}}=(0,0,2,1,1,1,0^6),\qquad
 w_N=(-2,-2,0,-2,-1,-1,0^6).
\]
The minor on the \(B,c_1\) coordinates of
\((\delta_N,\lambda_{\mathrm{alt}})\) is \(-1\), proving that their
span \(J_{\mathrm{alt}}\) is primitive. Its three nonzero divided
discriminant classes have the following block supports:
\[
 \delta_N/2:\ U(2),\qquad
 w_N/2:\ E_8(2),\qquad
 \lambda_{\mathrm{alt}}/2:\ U(2)\oplus E_8(2).
\]
Their labels are respectively \(2,5,4\). This supplies a decorated
245 plane orthogonal to \(\delta\). It does not identify
\(w_N\) or \(\lambda_{\mathrm{alt}}\) with the prescribed transported
\(\ell\)-vector in the original full marking.

## 2. The integral operator and the restricted central lattice

Use the pairing on the full K3 lattice to define
\[
 \boxed{\quad
 N_{\mathrm{alt}}(x)
   =(x,\lambda_{\mathrm{alt}})\delta_N
       -(x,\delta_N)\lambda_{\mathrm{alt}}.
 \quad}                                                     \tag{2.1}
\]
Both vectors are integral, so this is an integral endomorphism of the
full lattice; it is zero on \(S_{\mathrm{Co}}\). Isotropy proves
\(N_{\mathrm{alt}}^2=0\), skewness and rank two. The retained
full-coordinate certificate also gives
\[
 [N_{\mathrm{alt}},I_{\mathrm{Co}}]
 =[N_{\mathrm{alt}},I_{\mathrm{dP}}]=0,\qquad
 N_{\mathrm{alt}}\delta=N_{\mathrm{alt}}H=0.
\]
These are assertions about the full reflected actions, not about a
restriction image with an unspecified ambient lift.

Write \(T_{\mathrm{Co}}=B_0(2)\), with \(B_0\) unimodular.
All pairings of vectors in \(T_{\mathrm{Co}}\) are even, so
\(N_{\mathrm{alt}}(T_{\mathrm{Co}})\subset2T_{\mathrm{Co}}\).
It follows that \(\exp N_{\mathrm{alt}}=1+N_{\mathrm{alt}}\)
acts trivially on \(T_{\mathrm{Co}}^\vee/T_{\mathrm{Co}}\).
The path \(\exp(sN_{\mathrm{alt}})\) preserves the period component.
Thus this element belongs to the positive discriminant kernel and to
the labelled subgroup.

The integral content is exactly two: for example
\[
 N_{\mathrm{alt}}A=2(\delta_N+\lambda_{\mathrm{alt}})
\]
has \(c_1\)-coefficient \(2\). Hence integrality of \(aN_{\mathrm{alt}}\)
on \(T_{\mathrm{Co}}\) forces \(2a\in\mathbb Z\). The half translation
is integral on \(T_{\mathrm{Co}}\), but
\[
 \exp(N_{\mathrm{alt}}/2)(A/2)-A/2
   =(\delta_N+\lambda_{\mathrm{alt}})/2
   =-\zeta+2A+(c_1+c_2)/2.
\]
This takes a class in the \(U(2)\) discriminant block outside that
block. It is excluded from the block-preserving labelled group.
The retained full-lattice calculation also shows that
\(N_{\mathrm{alt}}/2\) is not integral on the K3 lattice. Therefore
\[
 \Gamma_{\mathrm{lab}}\cap
       \exp(\mathbb R N_{\mathrm{alt}})
       =\langle\exp N_{\mathrm{alt}}\rangle.                 \tag{2.2}
\]
The count of 1536 moved discriminant classes in the saved computation
is compatible with this explicit block obstruction; the count alone
is not used to establish primitivity.

For any actual K3 period \(F^2=\mathbb C\omega\),
\(F^1=\omega^\perp\). Skewness gives
\((N_{\mathrm{alt}}\omega,\omega)=0\), hence
\(N_{\mathrm{alt}}F^2\subset F^1\); the other filtration-shift
inclusions are automatic. This argument does not identify an actual
period map with the exact orbit constructed next.

## 3. A chart coordinate and its full cyclic lift

### 3.1 The tube calculation and orientation

Put
\[
 f_0=B/4,\qquad
 V=(\mathbb Q\delta_N+\mathbb Qf_0)^\perp,\qquad
 \widehat\lambda=\lambda_{\mathrm{alt}}-\delta_N
       =2\zeta+2B+c_1+c_2.
\]
Then \((f_0,\delta_N)=(f_0,\lambda_{\mathrm{alt}})=1\),
\(\widehat\lambda^2=0\), and
\(V_{\mathbb R}=\mathbb R(\zeta+B)\oplus E_{8,\mathbb R}\).
With \(\widetilde N=-N_{\mathrm{alt}}\), direct substitution gives
\[
 \widetilde Nf_0=\widehat\lambda,\qquad
 \widetilde Nv=-(v,\widehat\lambda)\delta_N\ (v\in V),\qquad
 \widetilde N\delta_N=0.                                    \tag{3.1a}
\]
For \(z(\tau)=z_0+\tau\widehat\lambda\), set
\[
 \Omega(\tau)=f_0+z(\tau)-\tfrac12(z(\tau),z(\tau))\delta_N.
\]
Then
\[
 \Omega(\tau)^2=0,\qquad
 \Omega(\tau+1)=\exp(-N_{\mathrm{alt}})\Omega(\tau).           \tag{3.1b}
\]
If \(z_0=x_0+i(\zeta+B)\), with \(x_0\in V_{\mathbb R}\), then
\[
 \Omega(\tau)\overline{\Omega(\tau)}
       =4+16\operatorname{Im}\tau>0
\]
for sufficiently large \(\operatorname{Im}\tau\). Thus this is a
genuine exact nilpotent-orbit certificate. The coordinate
\[
 q=e^{2\pi i\tau}
\]
has positive unit loop represented by \(\exp(-N_{\mathrm{alt}})\).
Reversing the chosen loop changes the sign of the logarithm; it
does not change its integral content or central subgroup.

[@AE23, arXiv:2101.12186v3, Proposition 4.13 and Definition 4.14] constructs the partial
toroidal disk bundle for this central subgroup. Its zero section is
a divisor. The one-dimensional Baily--Borel Type II boundary curve
is its contraction image, and is not itself a divisor in the
nine-dimensional period space.

Choose a trivializing chart of the disk bundle before taking the
residual arithmetic quotient. The construction in
[global-marking.md](global-marking.md), Section 4, chooses a branch
\(q=t\), with tangential coordinates \(x_j=c_jt\), whose puncture
lies in an open of actual Horikawa periods. Its contact with the
zero section is one. To see the required choice, take a nonzero
local equation vanishing on the forbidden analytic locus and
choose \(c\) on which its first homogeneous term at \((1,c)\)
does not vanish. The resulting restricted equation is nonzero
for all sufficiently small \(t\ne0\).
No local-isomorphism assumption on the residual coarse quotient
is needed. This construction supplies a holomorphic chart arc;
it does not assert that this arc is algebraic or that its coarse
image has the same contact.

The Legendre equation
\[
 E_a:\ y^2=x(x-1)(x-a)
\]
has \(c_4=16(a^2-a+1)\), discriminant
\(16a^2(a-1)^2\), and therefore
\[
 j(a)=256\frac{(a^2-a+1)^3}{a^2(a-1)^2},\qquad j(3)=21952/9.
                                                               \tag{3.3}
\]
This computes the elliptic modulus when the relevant curve and
four points have actually been identified with this equation.
It does not identify the conductor of a stable Coble quotient
from the fan labels alone.

### 3.2 Descent with a specified full lift

The fine fully marked one-node family in thm:B24--thm:B25
is the actual-family input. Its objects include the resolved
cover, both involutions, \(H\), and the actual root divisor \(D\);
\(A=2H-\delta\) is ample. Pull it back over the lifted punctured
chart on the universal cover. For the positive loop of Section
3.1, specify the full isometry
\[
 G_-=\operatorname{id}_{S_{\mathrm{Co}}}
              \oplus\exp(-N_{\mathrm{alt},T}).               \tag{3.4}
\]
The full integral formula (2.1) proves that \(G_-\) is an integral
K3 isometry. It preserves \(A,H,\delta\) and commutes with both
reflected involutions. Strong marked Torelli supplies the unique
endpoint isomorphism preserving the ample chamber. The
isomorphisms for powers of the deck generator satisfy the
cocycle: the two composites have the same full cohomology action,
so uniqueness identifies them. They preserve the actual root
and ramification labels, and descend the actual tuple.

This gives an analytic punctured family with the specified full
unipotent transport \(G_-\). A marking of a reference fibre
extends equivariantly on the universal cover; it is not a
global flat marking on the punctured disc. In particular,
no canonical action of the restriction image
\(\Gamma_{\mathrm{lab}}\) on a universal full K3 family is
assumed. The ambient kernel is bypassed by specifying the
full cyclic lift.

## 4. The prescribed divisor and finite-extension completion

The algebraic construction required for the original target is
corrected-cusp245-marking.md, Sections 4--6. It starts with the
actual parameter family, takes full cohomological level on that
family, and uses a curve in the proper graph closure over a
toroidal compactification. If \(d\) is the central subgroup index,
\(k>0\) the normal contact, and \(r_i\) the subsequent local
ramification indices, then its full logarithm is
\[
 mN,\qquad m=dk\prod_i r_i.
\]
The algebraic family has a K3 generic fibre over the completed
trait. This conclusion does not follow merely from relative
projectivity of an arbitrary punctured analytic family.

On its generic fibre retain the actual labelled divisor
\[
 B_\kappa=R+\kappa D,\qquad 0<\kappa<1.
\]
The identities \(R+D=2H\), \(R^2=14\), \(RD=2\) and \(HD=0\)
give \(B_\kappa D=2(1-\kappa)>0\).
The ampleness argument and all stable-pair hypotheses are given
in the owning proof. In particular a common integral multiple is
the actual divisor \(aR+a\kappa D\), not a general member of
its linear system.

[@HT17, arXiv:1411.6259v2, Theorem 35] gives a
Kulikov model over the same trait for an algebraic K3 surface
whose full monodromy is unipotent. Its proof uses auxiliary
semistable reduction and returns to that trait. It does not
supply regular involutions on the chosen model or adaptation
of the specified divisor. [@AET23, arXiv:1903.09742v3, Theorem 3.14 and Claim 3.15]
explicitly allows further finite base change for adaptation
of a specified divisor; those indices belong in \(m\).
Replacing it by a general section would change the marked pair.

Properness of the fixed-weight, two-labelled stable-pair stack
in [@ABIP23, arXiv:2108.07402v2, Theorem 2.13] supplies the stable completion after
finite extension. Its proper diagonal extends the generic
involutions as automorphisms of that same labelled stable
family; uniqueness proves their involution and commutation
relations. This is the regularity argument. Generic invariance
of a line bundle alone is not an extension theorem.

For a sufficiently divisible stable log line bundle
\[
 L=\mathcal O\bigl(b(K+\epsilon R+\kappa\epsilon D)\bigr),
\]
the flat ordinary closure \(\overline D\) has positive constant
degree \(2b\epsilon(1-\kappa)\) and lies in the closed covering
fixed scheme. Its central effective one-cycle is nonzero.
The closure's flatness and Euler characteristic do not by
themselves prove that its ordinary central fibre is pure or
equals the marked divisor fibre. Nor does
\(2\kappa H=B_\kappa-(1-\kappa)R\) prove separate
\(\mathbb Q\)-Cartier extensions on the stable model.
These exact issues, together with the full quotient and
conductor formula, remain required in the original problem.

## 5. Required full marked comparison

Let \(\eta,\lambda\) denote the original pair in
corrected-cusp245-marking.md. Any substitution of this
alternate certificate for that fixed pair requires an
integral full K3 isometry \(g\) preserving \(H,\delta\), both
labelled involutions and the ample chamber, with
\[
 g\eta=\delta_N,\qquad g\lambda=w_N.
\]
Indeed these equations would give
\[
 gNg^{-1}(x)=(x,w_N)\delta_N-(x,\delta_N)w_N
              =-N_{\mathrm{alt}}(x).
\]
This is the sign compatible with the positive \(q\)-loop
in Section 3.1. Coincidence of the three discriminant labels
does not exhibit such a full marked isometry, and none is
asserted here. The original \(\ell\)-vector therefore remains
the owner of the actual finite-base-change construction.

The exact stronger same-base question is whether the chart
family admits the specified adapted divisor model, both
regular actions and the required marked stable completion
without further ramification. The finite-base-change proof
does not answer it. Independently, the baseline still requires
the pure genus-zero root on the required final model,
the prescribed equivariant contraction, the full central
branch formula and the actual conductor gluing. Those
requirements are not discharged by this arithmetic
certificate or by the positive degree of a stable root cycle.

## Retained exact computation

The earlier command was
```sh
python3 cusp245_arc_check.py
```
Its saved output cusp245_arc_check.out records exit status zero
and ALL EXACT CHECKS PASSED. It contains the full matrix and
checks isotropy and the cusp-line data, integrality on all 22
K3 coordinates, nilpotence, skewness and commutation, the
discriminant action and half-generator obstruction, the tube
action and positivity, and the displayed root and
\(j\)-invariant arithmetic. The script's variable \(N_0\)
is the \(N_{\mathrm{alt}}\) of this note. These retained
computations were not rerun during the narration correction;
they do not establish algebraization, same-base adaptation
of the specified divisor, or the missing full marked
comparison.
