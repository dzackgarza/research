# Fixed divisors on a regular Type II completion

Let \(A=\operatorname{Spec}\mathbf C[[t]]\), with fraction field \(K\), and
let \(X_K\) be the resolved one-node Horikawa surface in
[the algebraic cusp-245 construction](../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md).
Its full logarithm is
\[
 N=mN_0,\qquad m=dk\prod_i r_i,
\]
where the central-lattice index \(d\), contact \(k\), and ramification
indices \(r_i\) are those of that construction. The contact-one analytic
family in
[global-marking.md](../../669-marked-cusp245-arc/work/global-marking.md)
has logarithm \(N_0\); a formal or algebraic realization over its original
trait is a separate requirement.

Write \(E_K\) for the covering-fixed exceptional curve and \(R_K\) for the
ramification curve of the reflected del Pezzo involution. They are smooth
and geometrically integral, of genera \(0\) and \(8\), respectively
(@prop:local-operators, @prop:del-pezzo-type-on-the-resolution,
@prop:tuple-of-the-construction). Their divisor classes satisfy
\(R_K=2H-E_K\).

## Primitivity and the number of double curves

Use the null vectors \(\eta,\lambda\) of
[global-marking.md, §2](../../669-marked-cusp245-arc/work/global-marking.md),
with \(N_0x=(x,\lambda)\eta-(x,\eta)\lambda\).

**Proposition.** The class of \(\lambda\) in
\(\eta^\perp/\mathbf Z\eta\), taken in the full K3 lattice, is primitive.
A Kulikov model with logarithm \(mN_0\) has \(m\) elliptic double curves
and \(m+1\) components.

**Proof.** The vectors of
[global-marking.md, §§2–3](../../669-marked-cusp245-arc/work/global-marking.md)
satisfy
\[
 N_0x=(x,\lambda)\eta-(x,\eta)\lambda,\qquad
 \eta^2=\lambda^2=(\eta,\lambda)=0.
\]
Suppose \(\lambda=k\mu+c\eta\), with \(k\ge2\) and
\(\mu\in\eta^\perp\cap L_{K3}\). Then
\[
 Mx=(x,\mu)\eta-(x,\eta)\mu,\qquad N_0=kM.
\]
Here \(\mu^2=0\), so \(M^2=0\) and \(1+M\) is an integral isometry
of \(L_{K3}\). It fixes \(S_{\rm Co}\) pointwise and preserves
\(T_{\rm Co}\), the primitive orthogonal complement. The matrix of
\(N_0|_{T_{\rm Co}}\) displayed in the cited calculation has entry gcd
\(2\), so \(k=2\).

Compatibility with the discriminant gluing
\(A_{S_{\rm Co}}\simeq A_{T_{\rm Co}}\) would then make
\(1+N_0/2\) act trivially on \(A_{T_{\rm Co}}\). But
\[
 (N_0/2)(f'/2)=-\lambda/2
 \equiv (a_2+a_3)/2\not\equiv0
 \pmod {T_{\rm Co}}
\]
in its \(E_8(2)\) discriminant summand. This contradicts the required
trivial discriminant action and proves primitivity.

For \(N=mN_0\), the monodromy invariant is \(m\lambda\), of
imprimitivity \(m\). Its imprimitivity is the number of double curves
[@AE23, Theorem 3.13]. The Type II dual complex is an interval
[@AE23, Proposition 3.3(3)], so it has \(m+1\) vertices. For \(m=1\),
\[
 X_0=V_-\cup_D V_+
\]
has one smooth elliptic double curve. \(\square\)

## Component exchange and the specialization sign

For \(X_0=V_-\cup_DV_+\), the Mayer–Vietoris map to the overlap is the
difference of the two restrictions. Exchanging \(V_-\) and \(V_+\)
therefore multiplies the action on the overlap term by \(-1\). Under
the specialization identification of its \(H^1(D,\mathbf Z)\) term
with the saturated isotropic plane
\(I=(\mathbf Z\eta+\mathbf Z\lambda)^{\rm sat}
\subset H^2(X_t,\mathbf Z)\),
\[
 g|_I=
 \begin{cases}
  g_D^*,&g(V_\pm)=V_\pm,\\
  -g_D^*,&g(V_\pm)=V_\mp.
 \end{cases}
\]
This is the alternating-sign convention in the Mayer–Vietoris
construction of \(I\) [@AE23, §3C, after Definition 3.15].

Thus \(g|_I=-1\) permits component exchange with \(g_D^*=1\).
The two-component Type II degeneration of
[@AEGS25, Proposition 4.8 and Example 4.16] realizes this case:
the Enriques involution exchanges the components and restricts to
a nonzero two-torsion translation on the elliptic double curve.
Its fixed locus is empty. A nonempty horizontal fixed curve is
needed for the following argument.

## Specialization of the fixed curves

**Proposition.** Let \(X\to A\) be a proper regular Kulikov model
with reduced SNC Type II central fibre, and let \(g\) be a regular
nonsymplectic involution over \(A\). Suppose the generic fixed locus
contains a smooth geometrically integral curve \(C_K\) of genus
different from \(1\). Then \(g\) exchanges no two adjacent components
of \(X_0\). The closure \(F=\overline{C_K}\) is a regular proper flat
surface over \(A\), and \(F_0\) contains no double curve of \(X_0\).

**Proof.** The fixed scheme of \(g\) is regular. Indeed, at a fixed
closed point choose eigenvectors for the action on the cotangent
space and lift them to regular parameters by averaging with
\((1\pm g)/2\). In the completed regular local ring, \(g\) changes
the signs of the negative parameters and fixes the positive ones.
Its fixed scheme is the regular coordinate subspace on the latter
parameters. This is the local fixed-locus argument used for
horizontal fixed-divisor families in [@AET23, proof of Theorem 6.35].

The closure \(F\) is the horizontal component of this fixed scheme
containing \(C_K\). It is a regular integral surface, closed in the
proper model \(X\). Since \(t\) is nonzero on \(F\), it is flat over
the DVR. Properness makes \(F_0\) nonempty. It is the effective
Cartier divisor \((t)\) on the regular surface \(F\), hence is
Cohen–Macaulay and purely one-dimensional.

An automorphism of the dual interval either fixes all its vertices
or reverses their order. If \(g\) exchanges adjacent vertices, it
reverses the interval across its middle edge. Every component is
then paired with a different component, so every fixed point of
\(X_0\) lies on the middle elliptic double curve \(D\). Consequently
\(\operatorname{Supp}F_0=D\), and \(g\) fixes \(D\) pointwise.

At a point of \(D\), take a branch parameter \(x\), put
\(y=g^*x\), and choose an invariant parameter along \(D\).
The SNC equation has the form
\[
 t=u\,xy,\qquad u\ \text{a unit}.
\]
The fixed surface has equation \(x=y\), so \(t|_F=u x^2\).
It follows at every point of \(D\) that
\[
 F_0=2D
\]
as a Cartier divisor on \(F\), with no embedded points. Since
\(2D\) is the whole fibre,
\(\mathcal O_D(2D)\simeq\mathcal O_D\) and
\(\deg\mathcal O_D(D)=0\). The exact sequence
\[
 0\longrightarrow\mathcal O_D(-D)
 \longrightarrow\mathcal O_{2D}
 \longrightarrow\mathcal O_D
 \longrightarrow0
\]
therefore gives
\[
 \chi(\mathcal O_{F_0})
 =\chi(\mathcal O_D(-D))+\chi(\mathcal O_D)=0
\]
because \(D\) is elliptic and \(\mathcal O_D(-D)\) has degree zero
[@Stacks, Tag 0AYQ]. Proper flatness gives
\(\chi(\mathcal O_{C_K})=\chi(\mathcal O_{F_0})\)
[@Stacks, Tag 0B9T], forcing \(\operatorname{genus}(C_K)=1\), a contradiction.
Thus adjacent components cannot be exchanged.

If \(g\) preserves a double curve \(D_i\), it preserves its two
adjacent components individually. A generator \(\sigma\) of
\(\omega_{X/A}\) satisfies \(g^*\sigma=-\sigma\), since this
identity holds on the generic fibre. Taking the two successive
residues of \(dt/t\wedge\sigma\) gives
\[
 g_{D_i}^*\vartheta_i=-\vartheta_i
\]
for a nonzero holomorphic one-form on \(D_i\), as in
[@AEGS25, proof of Proposition 4.8]. Thus, after choosing an origin,
\(g_{D_i}(z)=-z+b_i\), whose fixed set has four points
(the solutions of \(2z=b_i\)). If \(g\) exchanges \(D_i\) with a
different double curve, it has no fixed point on \(D_i\), since
the Type II double curves are disjoint. In either case,
\(D_i\not\subset F_0\). \(\square\)

For an odd number \(m\) of edges, excluding reversal across the
middle edge forces \(g\) to preserve every component. For even
\(m\), reversal about the middle vertex is still possible.
The proposition excludes adjacent-component exchange in both cases.

## The literal two-divisor model

Assume both actual involutions extend regularly to the same model
\(X\to A\). Apply the proposition to \(C_K=E_K\), of genus \(0\),
and to \(C_K=R_K\), of genus \(8\). Their closures
\(\mathcal E,\mathcal R\) are regular proper flat surfaces and
Cartier divisors on \(X\). Their central fibres are purely
one-dimensional and contain no double curve. Type II has no
triple points. Hence, for \(0<\kappa<1\),
\[
 \mathcal B_{\kappa,0}=R_0+\kappa E_0
\]
contains no component, double curve, or triple point of \(X_0\).

The two closures are \(G\)-invariant: each generic curve is
preserved by both commuting involutions, and its closure is
unique. Moreover \(E_0\) is nonempty and
\(\chi(\mathcal O_{E_0})=1\). These assertions concern the root
on the regular model. Its image on a stable contraction still
requires the scheme-theoretic comparison and purity proof of
[the original problem](../problem.md).

For \(m=1\), both involutions preserve \(V_-\) and \(V_+\), and
\[
 \iota_{\rm Co}|_D(z)=-z+b_{\rm Co},\qquad
 \iota_{\rm dP}|_D(z)=-z+b_{\rm dP}.
\]
Their commuting product is translation by
\(b_{\rm dP}-b_{\rm Co}\), a point of order dividing two.

## Simultaneous regular nef realization

Construct, over the trait of the algebraic family with its recorded
logarithm \(mN_0\), one proper regular \(K\)-trivial reduced-SNC
Kulikov model carrying both regular involutions and on which the
literal divisor
\(\mathcal R+\kappa\mathcal E\) is relatively big and nef.
The proposition then supplies its stratum avoidance. For the
contact-one analytic family, construct the corresponding realization
over its original trait with logarithm \(N_0\), including the
formal or algebraic realization needed to apply a
\(\mathbf C((t))\)-model theorem.

Unipotent monodromy gives same-trait Kulikov existence for an
algebraic K3 surface [@HT17, Theorem 35]. Nef extension and
semiampleness are the nonequivariant steps in
[@AET23, proof of Theorem 3.14; @Laz16, Theorem 2.8].
Regularity of both actions on one such model, with the prescribed
literal divisors relatively nef, remains to be proved.
The full fixed-locus, quotient/conductor, stable-root and gluing
requirements of [problem.md](../problem.md) also remain.
