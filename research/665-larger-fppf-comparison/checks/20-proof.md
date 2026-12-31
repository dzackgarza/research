# The normalized atlas and the complete enhancement scheme

## Statement and inputs

This note proves the normalized-atlas part of the one-node problem from an
explicitly presented family.  The passage from an arbitrary intrinsic family to
such a presentation fppf locally is used only in the final global corollary and
must be supplied by the independent algebraic reconstruction; the atlas
calculation does not prove that input.  It uses the following two presentation
and contraction inputs, not the proposed issue-comment formula as evidence.

1. On an explicitly presented one-node invariant $(4,4)$ family, the complete
   polarization linear system gives the contracted double cover of a smooth
   quadric and its minimal resolution.  In particular, a presented
   polarized-cover arrow acts on this complete system and hence on the quadric
   and cover algebra.  Once an intrinsic family has been presented fppf locally,
   this input applies after that base change.
2. By `thm:all-isomorphism-target(1)`, an allowed contraction and its compatible
   target arrows are uniquely reconstructed from the section algebra of $h$.
   Thus an enhancement has no choice beyond its involution $j$, and an underlying
   arrow lifts once it intertwines the involutions.

All schemes below are over $\mathbf C$.  The nonreduced-base assertions are made
for arbitrary bases of the normalized families; locally Noetherian hypotheses
suffice for all finite-presentation statements.  Let $\mathsf A=\{g\in P:g^2=1\}$
below.  We state both conventions for the phrase “second involution”: if $j$ is
required to differ from the Coble deck $\iota$, delete $\tau$ from $\mathsf A$.
The literal four clauses in `def:resolved-coble-cover-tuple` do not impose this
inequality, and then the summand labelled $\tau$ must be retained.

The conclusion is the finite equalizer formula \eqref{eq:J}, its arrow and
stabilizer formulas, the stabilizer-type fibre counts, finite unramified descent,
the canonical clopen section, and the exact nonflat deformation.  It does not
classify enhancements off the one-node locus.

## 1. The normalized chart and its complete arrow groupoid

Put $Q=\mathbf P^1_x\times\mathbf P^1_y$ and let
$\tau(x,y)=(-x,-y)$.  On an actual one-node cover, move the unique node of the
invariant branch to $(0,0)$.  In affine coordinates its equation is
$\tau$-invariant.  The other three fixed corners are not on the branch: an
invariant equation vanishing at such a corner has no linear term there, and the
double cover would have another singular point.  Consequently
$a_{40},a_{04},a_{44}$ are units.  The substitution
$f\mapsto \lambda f(sx,ty)$ normalizes all three coefficients to one, with
$$
\lambda=\frac{a_{44}}{a_{40}a_{04}},\qquad
s^4=\frac{a_{04}}{a_{44}},\qquad
t^4=\frac{a_{40}}{a_{44}}.                 \label{eq:normalize}
$$
These roots exist etale locally over every complex base, including a nonreduced
one, because the coefficients are units and $4$ is invertible.  Hence the
normalized parameters are
$$
f_b=x^4+y^4+x^4y^4+\sum_{(i,j)\in I}b_{ij}x^iy^j,
$$
$$
I=\{02,11,13,20,22,24,31,33,42\}.
$$
The omitted monomials are exactly $00$ (node incidence), the three normalized
corner monomials, and those forbidden by $\tau$-invariance.  Let $W\subset
\mathbf A^9$ be the open on which the origin is an ordinary node and there is no
other singularity of the double cover.  The ordinary-node condition is the
nonvanishing Hessian of
$b_{20}x^2+b_{11}xy+b_{02}y^2$; the remaining condition is open by properness of
the projective branch and the flat simultaneous resolution.

Normalize the covering line and the sheets at the diagonally opposite fixed
corner, which is off the branch.  The residual normalized base-coordinate
freedom is exactly
$$
P=\mu_4^2\rtimes C_2,
$$
where the $C_2$ exchanges $x,y$, and choosing the other normalized sheet gives a
further central $\mu_2$.  Indeed, any residual transformation must preserve the
node and has the form $(sx,ty)$ or $(sy,tx)$.  Comparing the three normalized
corner coefficients forces $s,t\in\mu_4$ and scalar one; the remaining sheet
choice is central.  The uniqueness of \eqref{eq:normalize} gives the cocycle,
and effective descent of the normalized rank-two cover algebras gives the
converse construction.  Thus the normalized fppf model of the underlying
polarized-cover locus, with all covering arrows, is
$$
[W/(P\times\mu_2)].
$$
The central element $\tau=(-1,-1)$ acts trivially on $W$, but not on $Q$.  On a
normalized cover the Coble and presenting involutions are respectively
$$
\iota=(\tau,-1),\qquad j_0=(1,-1).
$$
At a complex normalized member $f$, define the exact stabilizer
$$
P_f=\{r\in P:f\circ r=f\}.
$$
Its underlying polarized-cover automorphism group is $P_f\times\mu_2$.  Over a
general test base the same definition, with equality of coefficient functions,
defines the stabilizer subgroup sheaf.  It is essential to use equality of
sections, not just equality on geometric points.

For later use, exhaustion of arrows can also be checked intrinsically.  An
automorphism preserves $h$, hence the complete linear system, the quadric, and
the unique contracted node.  It commutes with the projection of $\iota$.  In one
ruling factor the centralizer of $z\mapsto-z$ consists of scalings and
inversions; fixing $(0,0)$ excludes inversions.  Thus its base map is
$(\alpha x,\beta y)$ or $(\alpha y,\beta x)$.  A lift to the double cover gives
$f\circ g=\lambda f$.  Comparing $x^4,y^4,x^4y^4$ gives
$\alpha^4=\beta^4=\lambda$ (in either order) and
$\alpha^4\beta^4=\lambda$, hence $\lambda^2=\lambda$ and $\lambda=1$.  This is
exactly the residual computation above.

## 2. The exact enhancement equalizers

For $g\in P$, let $W^g$ be the scheme-theoretic equalizer of $g$ and the identity
on $W$.  Since $W$ is affine, its ideal is generated by the coefficients of
$f_b\circ g-f_b$; these are linear forms in the $b_{ij}$.  This scheme structure
is required for base change and must not be replaced by its reduced fixed-point
set.

A sheet lift of $g$ has local form $(g(x,y),\epsilon z)$.  Involutivity requires
$g^2=1$ and $\epsilon^2=1$.  Conversely these conditions give an involution on
the normalized cover and its minimal resolution.  On the smooth chart the
nonzero holomorphic two-form is $\omega=dx\wedge dy/z$, and
$$
(g,\epsilon)^*\omega=\frac{\det g}{\epsilon}\,\omega.
$$
Hence antisymplecticity forces the unique sign
$$
\epsilon_g=-\det g.                                  \label{eq:sign}
$$
There is no nilpotent ambiguity in this statement.  Since $2$ is invertible,
$\mu_2$ is the constant two-point etale group scheme, so $\epsilon$ is locally
constant.  The required value on geometric fibres determines it on the whole
connected (equivalently, each clopen labelled) test piece.

For diagonal $g=(s,t)$, $g^2=1$ means $s,t\in\mu_2$, and $\det g=st$.  For an
exchange $g(x,y)=(sy,tx)$, one has $g^2=(st,st)$; square-one therefore means
$st=1$, and $\det g=-st=-1$.  Thus the involutive exchange labels also have
$\epsilon=1$.  The labels $1$ and $\tau$ have $\epsilon=-1$ and give $j_0$ and
$\iota$ respectively.

The proposed candidate is therefore
$$
\boxed{\qquad J_W=\coprod_{g\in\mathsf A}W^g.\qquad}
                                                     \label{eq:J}
$$
Under the $j\ne\iota$ convention, $\mathsf A$ has seven elements; under the
literal four clauses it has eight.  A $T$-point is a clopen decomposition of $T$
on which the label $g$ is locally constant and the coefficient equations of
$W^g$ hold.  The rest of this section proves that \eqref{eq:J} is neither too
large nor too small.

### 2.1 Every label satisfies all four tuple clauses

On $W^g$, $(g,\epsilon_g)$ commutes with $\iota$, since $\tau$ and the sheet sign
are central.  It preserves $h$ because it acts on the complete normalized linear
system.  It descends through the canonical contraction, and antisymplecticity is
\eqref{eq:sign}.  The induced automorphism of $S$ preserves the intrinsic branch
because it commutes with $\iota$; it preserves $h_S$ by injectivity of $q^*$ on
relative Picard classes.  The canonical contraction supplies the relatively
ample class required by clause (3).

Only the fixed-divisor clause remains.  We give a relative proof valid with
nilpotents.  Let $X\to T$ be any smooth family with an involution $j$ over $T$
and $2$ invertible.  Its fixed scheme $X^j$ is the closed equalizer of
$\operatorname{id},j:X\rightrightarrows X$.  It is locally of finite
presentation.  To check formal smoothness over $T$ for a square-zero thickening,
first lift a fixed section to $X$ using smoothness of $X/T$.  The local lifts
form a torsor under the corresponding tangent module tensored with the
square-zero ideal.  The involution acts affinely on this torsor, with square the
identity, so averaging a lift and its $j$-image gives a fixed lift.  Hence
$X^j/T$ is smooth.

On every geometric fibre of our normalized family, $j$ preserves
$E=\operatorname{Fix}(\iota)\simeq\mathbf P^1$, because it commutes with
$\iota$.  Every automorphism of $\mathbf P^1$ over an algebraically closed field
has a fixed point, so $X^j$ has nonempty geometric fibres.  At a fixed point the
tangent action is diagonalizable with eigenvalues $\pm1$.  Pulling back a
nowhere-zero two-form and using antisymplecticity shows that the determinant is
$-1$; therefore the eigenvalues are one $+1$ and one $-1$.  The fixed tangent
space is one-dimensional, and smoothness identifies this with the dimension of
the fixed fibre there.  Thus every geometric fixed fibre is a smooth nonempty
curve.  In particular $X^j\to T$ is flat of relative dimension one.  The final
statement of Stacks Lemma 31.19.9 (Tag 062Y), whose hypotheses are flat,
locally-finitely-presented $X/T$, flat locally-finitely-presented $Z/T$, and
fibrewise Cartier $Z_s\subset X_s$, now makes $X^j$ a relative effective Cartier
divisor.  Equalizers commute with base change, so this verification applies
after every parameter pullback.  No separate reduced-base or exceptional-cone
assumption is needed.

### 2.2 Every allowed enhancement occurs

Conversely, an allowed $j$ preserves $h$ and commutes with $\iota$.  Clause (4)
then makes it an automorphism of the underlying polarized Coble cover.  By the
accepted contraction reconstruction it descends to the canonical contracted
cover.  By Section 1 its action on the normalized presentation is exactly an
atlas automorphism $(g,\epsilon)$ with $g\in P_f$.  Involutivity and the two-form
condition give $g^2=1$ and \eqref{eq:sign}; these are precisely the points of
\eqref{eq:J}.  Distinct labels give distinct automorphisms on the dense affine
cover chart, so there are no further identifications.  Uniqueness of the
contraction and of its compatible target arrows introduces neither another
factor nor a quotient.

Each $W^g\to W$ is a closed immersion, hence finite and unramified.  The finite
coproduct $J_W\to W$ is therefore finite unramified, separated, and compatible
with arbitrary base change.  It need not be flat; Section 6 gives the exact
obstruction.

## 3. Arrows, framed fibres, and automorphism sheaves

An atlas arrow $(r,u)$ acts trivially on the label through the central sheet sign
$u$ and acts on $W^g$ by
$$
g\longmapsto rgr^{-1},\qquad
(r,u):W^g\xrightarrow{\sim}W^{rgr^{-1}}.                \label{eq:transport}
$$
This is a scheme isomorphism, not merely a bijection of fixed sets.  If
$\varphi=(r,u):Y_f\to Y_{f'}$ is a specified underlying arrow, it lifts to an
arrow from the enhancement labelled $g$ to the one labelled $g'$ if and only if
$g'=rgr^{-1}$.  The lift is unique, and contraction compatibility follows from
uniqueness.  At $g=1$, and also at $g=\tau$ when it is allowed, every underlying
arrow lifts.

Over the identity of a framed underlying object, an arrow between enhancements
would force the two involutions to agree; the compatible contraction arrow is
then unique.  Thus the genuine framed 2-fibre is a setoid, represented by
$J_Y(T)$, with no residual band.  It must be distinguished from the automorphism
sheaf of an enhanced object in $\mathfrak R_2$.  The latter is the closed
subsheaf of $\underline{\operatorname{Aut}}(Y)$ cut out by conjugation-fixing:
$$
\underline{\operatorname{Aut}}(Y,j_g,c)
 =\{\varphi:\varphi j_g\varphi^{-1}=j_g\}.
$$
On a normalized chart its $T$-sections are
$$
\{(r,u)\in P(T)\times\mu_2(T):r\cdot f=f\text{ on }T,
\quad rgr^{-1}=g\}.                                      \label{eq:aut}
$$
At a complex point this is
$$
\boxed{\operatorname{Aut}(Y,j_g,c)=C_{P_f}(g)\times\mu_2.}
$$
Its index in $\operatorname{Aut}(Y)$ is $[P_f:C_{P_f}(g)]$, the size of the
conjugacy orbit of this particular enhancement.  It is not the number of all
enhancements.  Allowing all changes of frame gives the action groupoid of
$\mathsf A_f=\mathsf A\cap P_f$ under $P_f\times\mu_2$, with action
\eqref{eq:transport}; its object stabilizers are the groups just displayed.
The strictly framed fibre remains the discrete set $\mathsf A_f$.

## 4. Descent, the canonical section, and the essential image

The isomorphisms \eqref{eq:transport} are exactly the descent data for the
underlying normalized atlas groupoid.  Suppose now that $Y$ has an actual
presentation fppf locally, as the independent algebraic reconstruction proves on
the entire geometric one-node locus.  Pull back the resulting normalized chart
to an fppf chart $\widetilde B\to B$.  Then
$J_{\widetilde B}=\widetilde B\times_WJ_W$, with its induced conjugation descent
datum.  Since $J_W\to W$ is finite, it is affine; affine fpqc descent is
effective (Stacks Lemma 35.37.1, Tag 0245).  Finiteness descends through the
corresponding finite-module statement, and unramifiedness is fpqc-local on the
base (Stacks Lemma 35.23.30, Tag 02VM).  Effective descent of the involution and
the canonical contraction identifies the descended $B$-scheme $J_Y$ with the
complete framed enhancement sheaf, by the universal calculation in Sections 2
and 3.

The label $1$ is fixed by every conjugation, and $W^1=W$.  Its universal object
is the trace deck of the complete polarization map, so no sheet or coordinate
cocycle remains.  Consequently it descends to a canonical section
$$
s_0:B\longrightarrow J_Y,\qquad s_0=(j_0,c_0).
$$
Therefore, once the fppf-local presentation reconstruction is invoked, every
underlying family on the stated one-node locus is in the essential image of the
enhancement-forgetting functor.  On this locus this is the exact essential
image; no off-locus implication is asserted.  Without that separate input, the
unconditional result of this note is the explicit normalized-atlas formula and
its descent for already presented families.

Since $J_Y\to B$ is finite unramified, it is separated and unramified.  A section
of a separated unramified morphism is open and closed (Stacks Proposition
41.6.1, Tag 024T).  Hence the canonical presented component is clopen in the
full choice scheme.  This does not say that every enhancement is presented:
Section 6 contains labels other than $1$, including the accepted nonpresented
coordinate-sign enhancement.  The full presented map is fully faithful at its
canonical component because every underlying arrow lifts there, but it is not
an atlas of all enhancements.

## 5. Geometric stabilizer types and exact fibre counts

The possible geometric stabilizers and counts follow directly from the
quadratic jet.  Let $D=P_f\cap\mu_4^2$.  Nondegeneracy at the node gives
$b_{11}\ne0$ or $b_{20}b_{02}\ne0$.  In the first case, invariance of $xy$ gives
$st=1$ on every $(s,t)\in D$, so $D$ is either $\langle\tau\rangle\simeq C_2$ or
$\langle(i,-i)\rangle\simeq C_4$.  In the second case, invariance of $x^2,y^2$
gives $s^2=t^2=1$, so $D$ is $C_2$ or $C_2^2$.

If an exchange element exists, all exchange elements form one coset of $D$.
The square of any exchange lies in $D$, and either nondegeneracy alternative
forces its coefficient product to be $\pm1$.  For $D=C_2$, the exchange square is
$1$ or $\tau$, yielding respectively $C_2^2$ or $C_4$.  For $D=C_4$, the
quadratic jet forces $b_{11}\ne0$; an exchange of square one exists and
conjugates the diagonal generator to its inverse, yielding $D_8$ (order eight).
For $D=C_2^2$, an exchange interchanges the two independent diagonal signs, and
multiplying it by an independent sign makes its square one; again the group is
$D_8$.  With no exchange the group is $D$.  Hence the only possibilities are
$$
P_f\simeq C_2,\quad C_2^2,\quad C_4,\quad D_8.
$$
Their numbers of square-one elements, including $\tau$, are respectively
$2,4,2,6$.  Therefore the framed enhancement counts are
$$
\begin{array}{c|rrrr}
P_f&C_2&C_2^2&C_4&D_8\\ \hline
\text{literal clauses, including }\iota&2&4&2&6\\
\text{distinct second involution}&1&3&1&5 .
\end{array}
$$
These are counts before taking conjugacy classes.  Conjugacy classes and their
stabilizers are computed separately by \eqref{eq:aut}.

## 6. The symmetric line: exact scheme and nonflatness

Consider
$$
f_t=x^2+y^2+x^4+y^4+x^4y^4+t\,xy.
$$
At $t=0$ this is the accepted smooth-elsewhere one-node member.  Its Hessian at
the origin is $4-t^2$, so a Zariski open $U\subset\mathbf A^1_t$ containing zero
lies in $W$.  Put $U_0=V(t)\subset U$.  Define
$$
a(x,y)=(-x,y),\quad b(x,y)=(x,-y),\quad
s(x,y)=(y,x),\quad \tau s(x,y)=(-y,-x).
$$
The labels $1,s,\tau s$ stabilize every $f_t$.  Direct substitution gives
$$
f_t\circ a-f_t=f_t\circ b-f_t=-2t\,xy.
$$
Thus the equalizer ideals of both $a$ and $b$ are $(2t)=(t)$, scheme-theoretically.
The other two involutive exchange elements, $(x,y)\mapsto(iy,-ix)$ and
$(x,y)\mapsto(-iy,ix)$, send the coefficient of $x^2$ to its negative and have
empty equalizer on this line.  Consequently, under the $j\ne\iota$ convention,
the entire enhancement scheme over $U$ is
$$
\boxed{J_t\simeq U^{\sqcup3}\sqcup U_0^{\sqcup2},}
$$
with labels $1,s,\tau s$ on the three sections and $a,b$ on the two central
components.  Under the literal clauses, add one further $U$ labelled $\tau$.

For $t\ne0$, invariance of $x^2,y^2,xy$ and direct exchange substitution give
$$
P_{f_t}=\{1,\tau,s,\tau s\}\simeq C_2^2.
$$
At zero,
$$
P_{f_0}=\{1,a,b,\tau,s,\tau s,r,\tau r\}\simeq D_8,
\qquad r(x,y)=(y,-x),\quad r^2=\tau.
$$
Thus the framed fibre has three points for $t\ne0$ and five at zero (four and
six if $\iota$ is included).  At $t\ne0$ all three labels have singleton orbits.
At zero the three orbits are $\{1\}$, $\{a,b\}$, and $\{s,\tau s\}$.  The
corresponding enhanced automorphism groups have orders $16,8,8$; the first is
all of $\operatorname{Aut}(Y_0)$, while the two order-eight groups are
$C_2^2\times\mu_2$.

To prove nonflatness on an affine open $\operatorname{Spec}R\subset U$
containing zero, note that $R$ is a domain and multiplication by $t$ is
injective.  On
$$
M=R^3\oplus(R/tR)^2
$$
(add one $R$ summand in the literal convention), multiplication by $t$ has
nonzero kernel.  Tensoring $R\xrightarrow{t}R$ with $M$ therefore fails to be
injective, so $M$ is not $R$-flat.  The same conclusion follows from the rank
jump from three to five.  On the dual-number base
$D=\operatorname{Spec}\mathbf C[\varepsilon]/(\varepsilon^2)$, the labels $a,b$
would require $2\varepsilon=0$, which is false; neither special involution lifts
to first order.  The canonical label $1$ does lift.

Finally, $a$ with sheet sign $+1$ is the accepted coordinate-sign enhancement
$(-x,y,z)$.  It acts nontrivially on $Q$, so it is not the trace deck $j_0$ of the
complete polarization map.  The accepted canonical-square computation identifies
it as nonpresented.  Thus the exact full scheme enlarges, rather than removes,
the required counterexample.

## Verification record

`atlas_check.py` independently enumerates all 32 elements of $P$ exactly,
checks composition and inverses, computes the two stabilizers, all square-one
labels, conjugacy orbits, centralizers, and the equalizer polynomials.  Its
output `atlas_check.out` confirms $|P_{f_0}|=8$, six central square-one labels,
central orbit sizes $1,2,2$, and the whole-line stabilizer $C_2^2$.  The proof
above does not depend on that computation.  Stacks Tags 062Y, 024T, 0245, and
02VM were read at their full statements; their hypotheses used here are stated
in the corresponding sections.
