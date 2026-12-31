# Fixed divisors of the two one-node involutions

Let \(X_t\) be a fibre of the resolved one-node Horikawa family,
\(H\) its degree-four class, \(E\) the covering-fixed exceptional
curve, and \(R\) the fixed curve of the reflected del Pezzo
involution. These are the geometric labels of
@prop:tuple-of-the-construction.

## Divisor classes and positivity

**Proposition.** The fixed loci and divisor classes satisfy
\[
 \operatorname{Fix}(\iota_{\rm Co})=E,\qquad
 \operatorname{Fix}(\iota_{\rm dP})=R,\qquad
 g(E)=0,\quad E^2=-2,\quad g(R)=8,
\]
\[
 R=2H-E\ \text{in }\operatorname{Pic}(X_t),\qquad
 R^2=14,\quad R\cdot E=2,\quad H\cdot E=0.
\]
The curves \(R,E\) are smooth and geometrically irreducible,
meet transversely in two points, and are preserved by both
involutions. The divisors \(R\) and \(R+E=2H\) are big and nef.
For \(0<\kappa<1\),
\[
 B_\kappa=R+\kappa E=(1-\kappa)R+\kappa(2H)
\]
is ample, with
\[
 B_\kappa^2=14+4\kappa-2\kappa^2,\qquad
 B_\kappa\cdot E=2(1-\kappa).
\]
The invariant lattices have types \((11,11,1)\) and
\((3,3,1)\), respectively, and
\[
 S_{\rm dP}\simeq U(2)\perp\langle-2\rangle.
\]

**Proof.** Write \(X^\sharp\to Y=\mathbf P^1\times\mathbf P^1\)
as the double cover branched along the invariant \((4,4)\)
curve \(C\), with one ordinary node and otherwise smooth.
The fixed loci and local resolution are
@prop:local-operators and @prop:del-pezzo-type-on-the-resolution.
The exceptional conic \(E\) is fixed pointwise by
\(\iota_{\rm Co}\), while \(R\) is the normalization of \(C\).

The curve \(C\) is irreducible. A proper decomposition into
nonzero effective curves of bidegrees \((a,b)\) and
\((4-a,4-b)\) would have intersection
\(4a+4b-2ab\ge4\). Their intersection would instead be
supported at the unique ordinary node with multiplicity one.
Thus \(R\) is a smooth integral curve of genus \(9-1=8\);
the two branches at the node give its two transverse
intersections with \(E\).

The ramification divisor on \(X^\sharp\) is the divisor of
the cover coordinate, of class
\(\pi^*\mathcal O_Y(2,2)=2H\). Its Cartier pullback is
\(R+cE\), and
\[
 0=(R+cE)\cdot E=2-2c
\]
gives \(c=1\). The intersection formulas follow from
\(H^2=4\), \(H\cdot E=0\) and \(E^2=-2\).
The branch curve is \(\tau\)-invariant, so \(\iota_{\rm Co}\)
preserves \(R\), and the local resolution shows that
\(\iota_{\rm dP}\) preserves \(E\).

The irreducible effective curve \(R\) is nef: it intersects
every different irreducible curve nonnegatively and has
\(R^2=14>0\). K3 Riemann–Roch gives
\(h^0(nR)\ge\chi(\mathcal O(nR))=2+7n^2\), since
\(-nR\) is not effective for \(n>0\); hence \(R\) is big.
The class \(2H\) is big and nef. The only irreducible
\(H\)-null curve is \(E\) (@lem:face-at-H). Therefore
\(B_\kappa\cdot C'>0\) for \(C'\ne E\), and its displayed
intersection with \(E\) is positive as well. For rational
\(\kappa\), Nakai–Moishezon gives ampleness
[@Laz04, Theorem 1.2.23]. A real
\(\kappa\in(0,1)\) lies between two such rational values,
and its \(B_\kappa\) is a convex combination of the two
ample classes.

The invariant-lattice saturation is
@prop:det-saturation-del-pezzo:
\(S_{\rm dP}=U(2)\perp\langle-2\rangle\), of discriminant
order \(8\) and coparity \(1\). The covering fixed locus is
the single rational curve \(E\), with invariant type
\((11,11,1)\) by @prop:tuple-of-the-construction.
\(\square\)

On the punctured total family, \(R,E,H\) are relative
divisor labels. Their Chern classes are monodromy invariant:
\[
 N_0H=N_0E=N_0R=0.
\]
The same holds for \(N=mN_0\) in
[the algebraic construction](../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md).
The line bundle \(\mathcal O(dB_\kappa)\) is defined for
rational \(\kappa\) and an integer \(d\) clearing its
denominator.

## The two ramification choices

For the covering involution of type \((11,11,1)\), the
ramification choice in [@AE22, §4C] is \(E\).
For the reflected del Pezzo involution of type \((3,3,1)\),
it is \(R\). In particular \(B_\kappa=R+\kappa E\) is
neither of these two ramification divisors when
\(0<\kappa<1\).

The adapted-model statement of [@AE22, Proposition 8.1]
uses the ramification divisor of one specified involution:
its flat limit contains no stratum, and its positive-genus
components have nef limit. The smoothing in
[@AE22, Theorem 8.3 and §8H] likewise retains that
involution and its monodromy invariant. For the second
Enriques involution, [@AEGS25, Theorem 4.6 and Remark 4.11]
specifies a general divisor model; on other degenerations
the extension can be birational.

**Problem.** Realize the ordered pair \((R,E)\) and the two
commuting involutions in one divisor \(\lambda\)-family on
the reflected one-node locus. Compare its marked smoothing
with the chosen cusp-245 arc, including the full logarithm
and all base-change indices. Establish simultaneous
recognizability of the two labels if using this route to
the prescribed stable-pair compactification.

The same-trait alternative requires one common regular
Kulikov model on which the literal
\(\mathcal R+\kappa\mathcal E\) is relatively big and nef.
The fixed-curve proposition in
[typeii-central-constraint.md](typeii-central-constraint.md)
then gives central stratum avoidance. On such a model,
flatness of \(\mathcal E\) and degree constancy give
\[
 B_{\kappa,0}\cdot[E_0]_1=2(1-\kappa)>0.
\]
After stable contraction, purity of the root fibre,
comparison with the divisorial label, separate
\(\mathbf Q\)-Cartierness and the full branch/conductor
formula remain the requirements of
[problem.md](../problem.md).
