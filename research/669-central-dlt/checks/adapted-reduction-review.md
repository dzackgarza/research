# Independent mathematical review of the adapted-model reduction

The bounded proofs were written by members `m3`, `m4`, `m6`, `m7` and `m8` of
`smx738il0`, not by the orchestrator. The orchestrator read them independently,
including the final copied statement of the residue lemma, before accepting them.
The final Type II note differs from its submitted form only by removing a
printed-page parenthetical from a citation; no mathematical wording was changed.

## Direct family and ampleness

The source page `prop:local-operators`,
`prop:del-pezzo-type-on-the-resolution`, `prop:tuple-of-the-construction`,
`prop:det-saturation-del-pezzo`, and `lem:face-at-H` establish the fixed loci,
the minimal $A_1$ resolution, the genus-eight normalized ramification curve,
the two transverse intersections with $E$, and the unique $H$-null effective
class $E$. Pulling back the ramification class changes it by one copy of $E$:
$(R+mE).E=2-2m$ and $2H.E=0$, hence $m=1$. Thus $R=2H-E$ and the stated
positivity and $(3,3,1)$ invariants follow. This verifies genuine geometry on
the accepted arc, not the discarded $F_4$ family. AE22's $g=0$ ramification
choice is the covering fixed divisor, whereas the genus-eight divisor belongs
to the separate dP problem. A simultaneous common-family recognizability step
is not inferred.

## Type II and the arc chamber

For the limit lattice, $S_{Co}$ is orthogonal to the Type II summand inside
$T_{Co}$. On each actual involution, $T_{Co}$ is negated. Thus the two plus/minus
rank pairs are $(11,7)$ and $(3,15)$. Restricting a period to $S_{dP}\subset
S_{Co}$ makes dP anti-invariance necessary from covering anti-invariance, but
only as a map to $E[2]$, not identically zero. The $S$-kernel component gives
both vanishing conditions. This is only a necessary period constraint.

Theorem B24 gives the exact $A$-ample complement through the root hyperplanes
$d^2=-2$ and $d.A=0$. Riemann--Roch makes one sign of $d$ effective there, and
$A$ consequently cannot be ample. No arbitrary AE22 $F_S$ smoothing can evoke
the accepted marked arc without factorizing through this locus. AET19 Theorem
6.35 confirms that non-general central fibres can carry only a birational
extension of the wanted action.

## Full-lattice primitivity and residue

If the null class were $k\mu+c\eta$ with $k\ge2$, the corresponding transvection
gives $N_0=kM$. Integrality of $M$ on the full K3 lattice forces $k=2$ from
the content-two restriction to $T_{Co}$. Then $M$ is trivial on $S_{Co}$ and
its discriminant; unimodular gluing would force the half-transvection to be
trivial on $A_{T_{Co}}$, contrary to the explicit $E_8(2)$ leakage. AE23
Theorem 3.13 consequently gives one elliptic double curve and two components.

The relative canonical character remains $-1$ when an involution extends
regularly. Using $dt/t\wedge\sigma$, component exchange would preserve the
elliptic $1$-form and induce $+1$ on $H^1(D)$, whereas specialization identifies
that group with the rank-two plane negated by the involution. The action
therefore preserves each component and is $z\mapsto-z+b$ on the elliptic curve.
Its four fixed points exclude the whole curve from either central fixed divisor.
Pure dimension from the relative Cartier closures excludes any central
component, and Type II has no triple points. AEGS Proposition 4.8 is used for
the residue mechanism only, without applying its model hypotheses here.

## Generic product section

The section argument requires the finite $G$-orbit of chosen stratum points.
Relative basepoint-freeness makes all central evaluations surjective. A general
central section avoids the finitely many proper evaluation hyperplanes and
lifts globally. At every orbit point each translated section is nonzero, so
their product misses every component, double curve and triple point. The
permuted tensor action makes the product invariant. Positive multiples of the
punctured class, flat closures and the exact-$N_0$ statement retain their stated
scopes. AET Theorem 3.14/Claim 3.15's ramified Newton-fan repair is neither used
nor silently specialized to base index one.

## Crepant choices and independent exact check

On $xy=uv$, $(x,u)$ and $(x,v)$ define the distinct small resolutions and are
interchanged by $(x,y,u,v)\mapsto(x,y,v,u)$. Neither ideal is principal in the
regular local ring at the vertex: each has two-dimensional image modulo the cube
of the maximal ideal. This establishes precisely why stable regularity does not
supply a regular crepant lift; no occurrence on the accepted arc is inferred.

`verify_adapted_reduction.py` was run with `python3 -u`. It finally exited 0
and printed the discriminant leakage check successfully. The earlier coordinate,
sign and rectangular-solve mistakes were in the new checker and were corrected;
none was promoted to a mathematical counterexample.

## Boundary of the review

No simultaneous regular nef Kulikov chamber was constructed or proved to be
$G$-fixed. No divisor/Kulikov completion, global dlt quotient, normalized
conductor, stable contraction or component gluing was accepted on that basis.
The unramified transport certificate and split-square rejection do not supply it.
The spec-kit run remains paused, the total ledger remains NOT YET, and no broad
suite, engineering test suite, book render, compilation or QC gate was run.

## Actual normalized formal cover (after bounded technical review)

The oldest split-square test is not used as an input for this conclusion. On
the accepted generic Horikawa fibre, $F$ is the invariant branch section of the
actual $(4,4)$ double cover. Taking $v$ to be its least coefficient valuation,
$f=t^{-v}F$ is integral with at least one unit coefficient. If $v$ has parity
$\delta$, then $\lambda=t^{(\delta-v)/2}$ gives
$(\lambda z)^2=t^{\delta-v}F=t^\delta f$, exactly the normalization in the
accepted report. The involutions use the same cover-coordinate negation and
act regularly after the rescaling; the chosen Linearized $(2,2)$ root permits
their integral extension. The finite-cover dualizing formula has trivial
$\omega_{Y_R/R}\otimes\mathcal O_Y(2,2)$ and is valid before any resolution.

No coefficient data or SNC central fibre is inferred from this construction.
Odd $\delta$ has $w^2=0$ centrally and is nonreduced; even $\delta$ still
requires the birational reduced-SNC $K$-trivial modification and the same
simultaneous regularity/adaptedness checks. The earlier broad adaptation review
does not turn this into a Kulikov model.

## Kummer criterion and the double-point restriction (direction d5)

The citation “AE23 Theorem 3.2 with $N=1$” is not itself the needed converse:
AE23 Theorem 3.2 supplies a finite base change. The exact converse used below
is Hassett--Tschinkel, Theorem 35, which gives a Kulikov completion on the
present trait when the monodromy is already unipotent. That is the applicable
root criterion; regularity of the two involutions remains a separate problem.
The first version's missing whole-central control is not being revived.

The node section satisfies $f(x(t),y(t),t)=0$, so its parametric partial in $t$
also vanishes. The cover really is singular along it, with transverse cA1
form; its resolution is crepant rather than smoothing a smoothing node.

At a multiplicity-two point of $C_0$, preparation yields $f=x^2+a(y,t)$,
where $a(y,0)=y^m u(y)$ with a unit $u$. The central cover is locally
$w^2=x^2+y^m$ and has an $A_{m-1}$ surface singularity. Splitting $v^2=f(s^2)$
and using the invariant rings reproduces the deck descent, but does not change
$N_0$ without a base change.

To check the full finite-order claim, I used Kerr--Laza--Saito, *Deformation
of rational singularities and Hodge structure* (arXiv:1906.03917v3). Its
introduction explicitly says that after suitable base change a simultaneous
resolution makes the local monodromy semisimple in the complex surface rational
singularity case; Corollary 1 then gives the improved nilpotence bounds. The
result is cited there for finite simultaneous rational-singularity cases,
ordinary double points included. Its relevance is genuine semisimplicity, not
just an $A_{m-1}$ label or a mixed-characteristic inertia observation. The
report's expected Coxeter-power description is compatible with this finite
alternative, which is all Theorem 4 requires.

Accordingly: if all central branch singularities are ordinary double points,
the monodromy has finite order. It is unipotent only when it is the identity;
Kulikov completion then is Type I, and otherwise the same-trait completion does
not exist. A nonzero $N_0$ for the accepted cover forces multiplicity at least
three or nonreduced central branch data. That case is still completely open:
no proof was supplied of its actual multiplicities, of the parity, or of an
actual Type-II chamber. `verify_kummer_criterion.py` exits 0 with these local
normal-form and intersection identities and confirms the deck descent.

## Actual fixed-node modification and positivity (direction d2)

This is a genuine integral model of the accepted normalized cover, not a
Type-I or ADE-only assertion. The order along the actual $p(R)$ is at least
two, so $\overline f=b^*f/\varepsilon^2$ is integral; its central form is
nonzero by birationality. Double-cover duality gives trivial relative
$\omega$. In the chosen chart $y=xY$, $z=xu$,
$$\iota_{dP}=(x,Y,-u),\qquad \iota_{Co}=(-x,Y,u),$$
so the del Pezzo ramification is $u=0$, whereas Co fixes $E=(x=0)$ pointwise.
The density/composition calculations give regular commuting actions over the
same punctured trait, with no base change and hence exactly the same $N_0$.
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
parity replaces $G_0=\exp N_0$ by a nonunipotent sign-multiple when used as a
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
exactly $N_0$, without a base change or odd scalar twist. This is separate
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
and $S_-$, in agreement with the report's explicit formulae and therefore
excluding any direct identification with the expected regular two-component
Kulikov action. A further modification is still required.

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
from $N_0$ itself: the twist pair still satisfies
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
then preserve literal integral full markings and $N_0$, not just period shape.

On the actual normal/tube periods, $\Omega(t)=A+(2\pi i)^{-1}(\log t)B$, so
$(2\pi i\mathcal L)\Omega=B$ and $\mathcal L^2\Omega=0$. Yet accepted arcs
$(t,a_i t+b_i t^2)$ retain unit contact and $N_0$ with free higher jets, since
they share the same transverse tangent selection. There is accordingly no
branch-Laurent inversion hiding in the nilpotent orbit computation. The third
independent diagonal-clearing report was checked to agree with these same
representative equations and the still-ungauged scalar datum. All three
supplementary exact checkers have byte-identical transcripts to the members'.
