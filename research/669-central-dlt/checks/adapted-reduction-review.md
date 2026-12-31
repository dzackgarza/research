# Recorded review of the adapted-model reduction

The incoming review attributes the bounded proofs to members
`m3`, `m4`, `m6`, `m7` and `m8` of `smx738il0`, and their
independent reading to the orchestrator. It records that the
submitted Type II note was changed only by removing a
printed-page parenthetical before that review was accepted.
The integration corrections below change its mathematical
argument; they are source repairs, not a new independent
review or a rerun of the saved computations.

## Direct family and ampleness

The source results @prop:local-operators,
@prop:del-pezzo-type-on-the-resolution,
@prop:tuple-of-the-construction,
@prop:det-saturation-del-pezzo and @lem:face-at-H identify
the genus-eight ramification curve \(R\), the rational
covering-fixed exceptional curve \(E\), and the unique
\(H\)-null curve. Pulling back the ramification class gives
\(R+cE=2H\); intersection with \(E\) gives \(c=1\).
Thus \(R=2H-E\), with the positivity and invariant types
stated in [canonical-fixed-divisors.md](canonical-fixed-divisors.md).

The ramification choices for the two involutions are
\(E\) and \(R\), respectively. Simultaneous realization
of their ordered pair in one divisor-\(\lambda\) family
remains required for that recognizability route.

## Integral periods and the ample chamber

The rational eigenspace ranks remain \((11,7)\) and
\((3,15)\). The earlier review inferred anti-invariance
from the restrictions \(\psi(S)\subset D[2]\) and
\(\psi(S_{\rm dP})\subset D[2]\). Those restrictions
alone do not account for integral gluing.

The corrected proof in
[arc-chamber-compatibility.md](arc-chamber-compatibility.md)
uses
\[
 \psi\circ g=-\psi
 \quad\Longleftrightarrow\quad
 \psi((1+g)\Lambda)=0
\]
and proves \((1+j)\Lambda\subseteq(1+\iota)\Lambda\)
in the actual reflected marking. Thus the original
implication is retained on every component of the
character group.

The root hyperplanes \(d^2=-2,\ d\cdot A=0\) obstruct
the \(A\)-ample chamber in @thm:B24. The marked arc,
its full period map and descent cocycle still require
comparison with the one-involution smoothing. Additional
equatorial \((-2)\)-curves can obstruct regularity on
that smoothing [@AET23, proof of Theorem 6.35].

## Full-lattice primitivity and fixed-curve specialization

The primitivity argument survives: if
\(\lambda=k\mu+c\eta\), then \(N_0=kM\) with \(M\)
integral on the full lattice. Its restriction has
content two, forcing \(k=2\). Unimodular gluing would
then make the half-transvection discriminant-trivial,
contrary to its nonzero \(E_8(2)\) discriminant component.
For the actual algebraic logarithm \(mN_0\),
[@AE23, Theorem 3.13] gives \(m\) double curves.

The earlier review's exclusion of component exchange
omitted the minus sign on the overlap term of
Mayer–Vietoris. With exchange,
\(g|_I=-g_D^*\), so a translation on \(D\) is compatible
with \(g|_I=-1\). The example in
[@AEGS25, Proposition 4.8 and Example 4.16] realizes this
case with empty fixed locus.

The repaired proposition in
[typeii-central-constraint.md](typeii-central-constraint.md)
uses the actual fixed curves of genera \(0\) and \(8\).
Their horizontal fixed-surface closures are regular,
proper and flat. Reversal across the middle edge would
make the entire central fibre \(2D\); its Euler
characteristic is zero, forcing generic genus one.
Adjacent components therefore cannot be exchanged. For odd $m$, interval
reversal would exchange the middle adjacent pair, so every component is
preserved. For even $m$, reversal about the middle vertex remains possible.
On preserved double curves the residue character is
\(-1\), giving four fixed points. The literal fixed
divisors consequently avoid every stratum on a supplied
common regular model. Existence with their relative
nefness remains required.

## The product section and the prescribed boundary

The finite \(G\)-orbit of selected stratum points
makes the product-section argument valid. Relative
generation gives surjective central evaluations,
and a section outside their finitely many kernels
has an invariant tensor product nonzero at every
selected point.

Its class is a positive multiple of \(B_\kappa\);
its effective generic boundary need not be that
multiple of \(R+\kappa E\). The marked surface and
the separate \(R,E\) labels remain, while comparison
with the prescribed stable pair is required.
The construction preserves the supplied \(mN_0\).
The ramified prescribed-section construction of
[@AET23, Theorem 3.14 and Claim 3.15] is a separate
construction.

## Crepant choices and retained computation

On \(xy=uv\), the involution interchanges
\((x,u)\) and \((x,v)\). On the \((x,u)\)-resolution,
the pullback of \((x,v)\) is a height-two
nonprincipal ideal in a smooth chart. This prevents
a regular lift to that resolution; the other
resolution is symmetric. The vertex of \(xy=uv\)
itself is singular, contrary to the earlier review's
description of its local ring as regular.
The complete chart argument is in
[crepant-chamber-obstruction.md](crepant-chamber-obstruction.md).

The incoming record reports that
`verify_adapted_reduction.py` was run with
`python3 -u` and finally exited zero after
coordinate, sign and rectangular-solve corrections.
That arithmetic output is retained unchanged.
No tests, checkers, builds or renders were run
during the integration repairs.

## Integral representative and realization requirements

For a supplied algebraic generic Horikawa cover,
the valuation normalization
\[
 F=t^vf,\qquad
 w=t^{(\delta-v)/2}z,\qquad
 w^2=t^\delta f,\qquad f(0)\ne0
\]
is over the same field. It extends the two actions
and gives trivial relative dualizing sheaf by
double-cover adjunction. Its logarithm remains
\(mN_0\); the analytic contact-one arc has a
separate formal or algebraic realization
requirement. Odd \(\delta\) is centrally
nonreduced. Even \(\delta\) leaves regularity,
reduced-SNC modification and simultaneous
equivariant choices to be established.

The split-square test was not an identification
of this generic cover. Neither the incoming
review nor these source corrections constructs
the common regular nef Kulikov model. The full
adapted/dlt realization, stable-root purity and
comparison, quotient/conductor formula, stable
contraction and component gluing remain required
by [problem.md](../problem.md).

## Kulikov existence and branch specialization

The incoming direction `d5` review attributes the criterion to member
`m2`. It corrects the appeal to [@AE23, Theorem 3.2]: existence over
the original trait for an algebraic K3 surface with unipotent monodromy
uses [@HT17, Theorem 35]. The current statement records the exact
condition \(M\mid e\), where \(M\) is the order of the semisimple part
and \(t=s^e\). For the actual algebraic family, \(M=1\) and the
logarithm is \(mN_0\). This criterion concerns existence of a model;
it does not define log smoothness for an unspecified completion.

The generic branch node extends to a section by properness of \(Y_A\).
The identities \(f=f_x=f_y=0\) along it imply \(f_t=0\).
They do not make the entire relative singular locus finite or keep the
special Hessian nondegenerate. Blowing up the section preserves the
relative dualizing class: the ambient codimension-three blow-up has
discrepancy \(2\), and the hypersurface has multiplicity \(2\).
The example \(f=x^2+t^2y^2+y^4\) leaves the singular chart
\(v^2-u^2-t^2-y^2=0\) after this blow-up. Smoothness requires further
analysis of the actual special branch data.

If \(C_0\) is reduced and all its singularities have multiplicity two,
Weierstrass preparation gives central surface germs \(uv=y^r\).
Together with the generic \(A_1\) point, these satisfy the hypotheses
of [@Art74, Theorem 2]. A finite extension gives a smooth proper
simultaneous resolution as an algebraic space, so the full monodromy
has finite order. For \(\delta=1\), the quadratic extension first gives
the normalized model \(v^2=f(s^2)\), to which the same argument applies.
This does not determine the least base-change exponent or a projective
simultaneous resolution [@LM18, proof of Proposition 3.1].

The incoming review also cited
[Kerr–Laza–Saito, introduction and Corollary 1](https://doi.org/10.14231/AG-2022-014)
for the relation between simultaneous resolution and semisimple
monodromy. Corollary 1 inherits Theorem 3's hypothesis that the total
space outside the central fibre is smooth. The contracted cover is
singular along its generic node, so direct application would require
a resolution first. The complete finite-order argument now uses Artin's
theorem on the whole proper family. A general deformation of an \(A_{r-1}\)
point need not have the single-parameter form \(uv=y^r+h(t)\);
Coxeter-power and reflection-power calculations apply to the stated
special normal forms.

Consequently, the actual nonzero \(mN_0\) forces a nonreduced \(C_0\)
or a point of multiplicity at least three. Neither condition is
sufficient for the prescribed simultaneous regular nef realization.
The actual coefficients, singularities and parity remain to be
determined. The analytic contact-one realization, the two labelled
divisors, stable-root comparison, full quotient/conductor formula and
component gluing remain required.

The incoming `verify_kummer_criterion.py` output records a zero exit
for local normal forms, reflection powers, deck descent and
intersection identities. It is retained unchanged. These source
repairs have not been independently reviewed, and no test, checker,
build or render was run during them.
## Actual fixed-node modification and positivity (direction d2)

This is a genuine integral model of the accepted normalized cover, not a
Type-I or ADE-only assertion. The order along the actual $p(R)$ is at least
two, so $\overline f=b^*f/\varepsilon^2$ is integral; its central form is
nonzero by birationality. Double-cover duality gives trivial relative
$\omega$. In the chosen chart $y=xY$, $z=xu$,
$$\iota_{dP}=(x,Y,-u),\qquad \iota_{Co}=(-x,Y,u),$$
so the del Pezzo ramification is $u=0$, whereas Co fixes $E=(x=0)$ pointwise.
The density/composition calculations give regular commuting actions over the
same punctured trait, with no base change and hence the same supplied $mN_0$.
The odd-parity central scheme is still nonreduced; the even one is reduced but
not asserted normal or SNC.

On the blown-up projective quadric, $M=-K$ has $M.\varepsilon=1$ and
$M.C=2a+2b-m>0$ for every other irreducible curve, so $M$ is ample. Its finite
pullback $A_0$ is ample by Stacks Morphisms, Lemma 29.38.7(2). Together with
nefness of $\mathcal H_0$, Kleiman's positivity characterization gives central
ampleness of $(1-\kappa)A_0+2\kappa\mathcal H_0$. I checked that Stacks
32.11.4 permits this same conclusion on a possibly nonreduced central scheme
and that Stacks 74.13.2 supplies the open relative-ample locus. This is a real
central positivity theorem, not a Kulikov extension theorem.

The degree-two pullback of $\varepsilon$ proves the exact flat root degrees:
$A.E=2$, $\mathcal H.E=0$, $E^2=-2$. Hence $\mathcal B_\kappa.E=2(1-\kappa)$
is nonzero centrally. The product section is then chosen at the $G$-orbits of
a finite set on the actual central strata, so it does not require a stable
Proj or an already existing divisor model. Open obligations are precisely the
normalized coefficients and any further central reduced-SNC modification,
which the proof explicitly leaves open.

`verify_fixed_node_model.py` exits 0; its saved output agrees with the member's
independent transcript. It verifies the pasted chart substitutions and signs,
the $(A,H,E)$ Gram table, $B_\kappa^2$ and $B_\kappa.E$, and the downstairs
anticanonical positivity identities.

## ARC-COEFFICIENTS: formal scalar control validated independently

Write the actual section as $F=cg$ with a primitive integral $g$, obtained
by clearing denominators. Primitivity makes $g$ unique up to $R^*$ and gives
$v=\operatorname{ord}c$. The normalized cover has coefficient $t^{-v}c$,
a unit, and embedded central branch $V(g_0)$ independent of the unit. This
removes any false claim that normalization is undefined or that it changes
the projective branch. The least-order coefficients enumerate every central
factor and repeated component. At $p$, if the three quadratic coefficients
all have order larger than $v$, the central multiplicity is at least $4$;
otherwise multiplicity two and the tangent cone/discriminant are computed
from the same minimum-order coefficients.

For the actual second-corner normalization in the direct-projective family,
$F(q)=1$. Primitive $g$ yields $F=g/g_q$, not $g$ alone, so
$c=g_q^{-1}$, $v=-\operatorname{ord}g_q$ and
$\delta=\operatorname{ord}g_q\bmod2$. With $a=\operatorname{ord}g_q\ge0$,
odd $\delta$ consequently makes the embedded central branch pass through $q$
as well as $p$; even $a>0$ also does, as stated correctly in the report.
This is the exact missing nonvanishing/coefficient data, not a parity proof.

Odd powers cannot be stripped as if generic family and monodromy were
unchanged. On $t=s^2$, the deck descent differs by the power of the Horikawa
deck involution: $G_\delta=I_{dP}^{\delta}G_g$. The forms satisfy
$\Omega_c=c^{-1/2}\Omega_g$ compatibly, and $I_{dP}|_{T_{Co}}=-1$, so odd
parity replaces $G_0=\exp(mN_0)$ by a nonunipotent sign-multiple when used as a
quadratic twist. Even stripping preserves the generic marked pair and exact
monodromy, and changes neither parity nor the embedded branch.

The contact-one proof controls unit winding via $Q\circ\gamma=ct(1+O(t))$;
it never translates the free transverse parameters into the thirteen direct
polynomial coefficients. B24/B25's fine families supply existence of $F,c,g$
but not their values. That verifies the exact located input
ARC-COEFFICIENTS: a specified primitive $g$ with its central $g_0$, and $c$
(or $\operatorname{ord}g_q$) proving generic identification with the actual
marked Horikawa descent. Nothing beyond this information gap is termed an
obstruction to a Kulikov modification, and no Kulikov filling is asserted.

## Explicit integral representative and residual quotient gauge (d3, d5, d6)

The new reports do not merely declare that arbitrary data are missing. On the
accepted generic one-node quotient, $a_{00}=1$ is the value-one normalization
at a second fixed corner $q$. Comparing normalized marked cover tuples, the
cover coordinate is determined up to sign at $q$ and the normalized generic
branch section is preserved by the descent. Fixing $p,q$ and the four corners
reduces the $\tau$-centralizer to ordinary diagonal scaling; inversions or the
factor exchange only permute corners, not an additional normalized subgroup.

Let $G_{a,b}([X_0:X_1],[Y_0:Y_1])=([X_0:t^aX_1],[Y_0:t^bY_1])$ on $Y_K$.
Pullback is a genuine $K$-isomorphism of the accepted double cover,
intertwining the two actual involutions. It preserves $\mathcal O(1,1)$,
the persistent node, the minimal-resolution conic and hence $(R,E)$ as
divisors, with the constant parameter $t$. Transport through this explicit
map identifies the integral local systems and leaves the given monodromy
exactly $mN_0$, without a further base change or odd scalar twist. This is separate
from the cover-coordinate rescaling of the normalized representatives.

Choose $M$ with $M(i+j)>-\operatorname{ord}a_{ij}$ for every nonzero
coefficient other than $a_{00}=1$. Then all those non-$q$ coefficients have
positive order after $G_{M,M}^*F$ while the $q$-coefficient stays one. It is
primitive, with $v=\delta=0$ and $F_M(0)=X_0^4Y_0^4$, and is a finite flat
projective $K$-trivial $R$-model of the same generic marked family. Without
normalizing $a_{00}=1$, the off-corner value instead leaves
$v=\operatorname{ord}F(q)$, explaining rather than contradicting the different
primitive-$g$ notation: if $F=g/g_q$, then $\operatorname{ord}g_q\ge0$.
These computations do not evaluate an original arbitrary ungauged frame.

The central branch is $4L_X+4L_Y$, with order eight at $p$. The central cover
splits as $(w-s)(w+s)$, $s=X_0^2Y_0^2$, into two smooth copies of $Y$ with
intersection $2L_X+2L_Y$. It is reduced but not SNC. The actions exchange $S_+$
and $S_-$. The displayed cover is not SNC. For the supplied logarithm
$mN_0$, a final Kulikov model has $m+1$ components and $m$ elliptic double
curves. For odd $m$, the fixed-curve specialization excludes interval
reversal and forces preservation of every final component, so the two
exchanged graph valuations must be replaced. For even $m$, middle-vertex
reversal remains possible and that valuation question is unresolved.
A simultaneous regular model is still required for the supplied $m$.

At $y=xY$, $z=xu$ the strict branch is $x^6Y^4$; at $x=Xy$, $z=yu$ it is
$X^4y^6$. After $\varepsilon^2$ is removed from order eight, the strict branch
is $4\widetilde L_X+4\widetilde L_Y+6\varepsilon_0$, exactly as stated, not a
smooth or unit-multiplicity exceptional stratum. The earlier flat root and
central positivity arguments apply to this same actual model; its cubic-class
class $B_\kappa=(1-\kappa)A+2\kappa H$ retains positive degree. This checks
the report's genuine coefficient and positivity advance, not the nonexistent
reduced-SNC completion.

## Complementary cofinal and residual-gauge results

For a raw Laurent branch section indexed by even total degree, putting
$h=\min(v(c_{20}),v(c_{11}),v(c_{02}))$ and scaling by $(t^N x,t^N y)$ with
$2N+h<dN+a_d$ for finite $d\ge4$ gives $v_{N,N}=2N+h$ and central branch
$Ax^2+Bxy+Cy^2$. Homogeneously this is $x_0^2y_0^2R$ with a $(2,2)$ residual
curve $R$; $R=L_1L_2$ and $B^2-4AC=(\alpha_1\beta_2-\alpha_2\beta_1)^2$.
Thus the representative contains explicit nonreduced branch parts even when
the node quadratic jet is nondegenerate. Other coefficient profiles move
$(v,\delta)$ from $(0,0)$ to $(1,1)$ after $(x,y)\mapsto(tx,y)$ while the
actual isomorphism identifies the same marked fibre. No parity is computed
from the supplied $mN_0$ itself: the twist pair still satisfies
$G_\delta=I_{dP}^{\delta}G_g$.

For the indexed $q$-normalized basis, diagonal pullback by
$g_{-N,-N}$ instead gives $v_N=h-6N$, using that $i+j=6$ is the only degree
occurring among $(i,j)=(2,4),(3,3),(4,2)$, and $a_{44}=0$ is the unique degree
eight coefficient. Its minimum-order triangle is computable explicitly.
All three checkers exited 0 and reproduced the independent transcripts
byte-for-byte. They check strict split factors, the residual-gauge basis and
corners, cofinal valuations, Hessian discriminants and the deck-sign relation.
No new SNC model or a numerical parity for the original ungauged frame is asserted.

## Explicit strict root, normalized descent and period jets (d4, d7, d8)

The strict branch satisfies $\overline f_0=s_0^2$ and
$(s_0)=2A'+2B'+3e$. Thus the cover has two graph components whose scheme
intersection on either component is $2A'+2B'+3e$, not SNC. The literal
central ramification is $4A'+4B'+6e$ and includes those double strata;
there is no accidental adaptedness despite numerical positivity.

The root restriction uses $M|_e=\mathcal O(1)$, as
$\mathcal O(-e)|_e=\mathcal O(1)$ and the remaining $(2,2)$ class is
trivial on $e$. Hence
$$\mathcal E_0=\underline{\operatorname{Spec}}_{\mathbf P^1}
(\mathcal O\oplus\mathcal O(-1)w),\qquad w^2=0,$$
with $\chi=1$. Its nonzero nilpotent ideal is $\mathcal O(-1)w$. The Co
action preserves the cover coordinate and fixes the whole scheme; the deck
action negates that coordinate and fixes only reduced $\mathbf P^1$. This
explicitly preserves effective root transport with nonzero degree, without
calling the root smooth, pure beyond the explicit scheme or adapted.

The normalized tuple comparison gives $F_1=b^2F_2$ downstairs, and both normalized
sections evaluate to one at the common $q$, so $b^2=1$ and $F_1=F_2$ even if
the cover coordinate changes sign. This validates the actual normalized
descent rather than assuming it from a period map. Gauss--Manin isomorphisms
then preserve literal integral full markings and the supplied $mN_0$, not just period shape.

For the separate analytic contact-one normal/tube periods, $\Omega(t)=A+(2\pi i)^{-1}(\log t)B$, so
$(2\pi i\mathcal L)\Omega=B$ and $\mathcal L^2\Omega=0$. Yet these analytic arcs
$(t,a_i t+b_i t^2)$ retain unit contact and $N_0$ with free higher jets, since
they share the same transverse tangent selection. There is accordingly no
branch-Laurent inversion hiding in the nilpotent orbit computation. The third
independent diagonal-clearing report was checked to agree with these same
representative equations and the still-ungauged scalar datum. All three
supplementary exact checkers have byte-identical transcripts to the members'.
