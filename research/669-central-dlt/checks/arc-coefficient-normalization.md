# The accepted arc: an exact scalar-normalization formula and the missing coefficient datum

## Verdict

The accepted documents do **not** evaluate the requested parity or central
branch. This is not because the normalization is formally ambiguous: after
fixing the integral quadric, its monomial basis, and the actual Horikawa cover
section, both are well defined. The missing datum is the Laurent comparison
between that section and a primitive integral representative of the projective
branch arc.

I reduce the computation to the following two objects:

1. a primitive integral branch section `g`, equivalently the extension to
   `Spec R` of the projective branch arc in `P(V)`, including its constant
   term `g_0`; and
2. the scalar `c in K^*` comparing the actual cover section `F` with `g`.

The exact formulas are `F=cg`, `v=ord(c)`, `delta=ord(c) mod 2`, and
`C_0=V(g_0)` (up to a nonzero scalar). Neither the fine period theorem nor
the contact-one tube calculation supplies these two objects. In the
`q`-normalized direct-projective presentation, the second datum is just the
order of vanishing of the coefficient at the second fixed corner `q`.

No replacement family is used below. All formulas concern the actual
one-node Horikawa presentation already accepted for research #669.

## 1. The coefficient formula

Put `R=C[[t]]`, `K=C((t))`, `Y=P^1 x P^1`, and

`V=H^0(Y,O_Y(4,4))^tau`.

In affine coordinates at the chosen fixed corner `p=(0,0)`, a basis of `V` is

`m_ij=x_0^(4-i)x_1^i y_0^(4-j)y_1^j`,
`0<=i,j<=4`, `i+j even`.

There are exactly thirteen such monomials. Write the actual branch section as

`F=sum a_ij(t)m_ij in V tensor_C K`.

The generic one-node conditions used in `@prop:one-node-family` include

`a_00=0`,       `D:=a_11^2-4a_20a_02 != 0 in K`.

The first equation is the persistent incidence at `p`; the second is the
nondegenerate quadratic-part condition. Incidence at none of the other three
fixed corners also gives `a_40,a_04,a_44 != 0 in K`.

Let `v=min{ord a_ij}` and let `a_ij=sum_(n>=ord a_ij) a_(ij,n)t^n`.
Then the normalized section and its central value are, without approximation,

`f=t^(-v)F`,

`f_0=sum_(ord a_ij=v) a_(ij,v)m_ij`.       (1)

All central singularities, multiplicities, nonreduced factors and components
are exactly those of (1). In particular no period-diagram argument is needed
to decide whether a component is doubled: that is factorization of the
explicit polynomial (1). What is absent from the accepted record is every
valuation and leading coefficient needed in the sum (1).

### The exact jet at the persistent node

Set `r=min(ord a_20,ord a_11,ord a_02)`. Tau-invariance eliminates all
odd-degree terms at `p`. Consequently:

* If `r>v`, then (1) has no quadratic term and `f_0 in (x,y)^4`; in
  particular `mult_p(f_0)>=4`.
* If `r=v`, then `mult_p(f_0)=2`, and its tangent cone is exactly
  `Q_0=sum_(ord a_ij=v, i+j=2) a_(ij,v)x^i y^j`.
  It is an ordinary node precisely when `Q_0` is nondegenerate. Since `v` is
  the minimum coefficient order, this is equivalent to `ord D=2v` with the
  order-`2v` coefficient of `D` equal to `disc(Q_0)` and nonzero.

This computes the complete first central singularity invariant directly from
the arc coefficients, including the nonordinary-double-point case.

## 2. Primitive projective normalization

The following lemma removes the apparent arbitrariness in (1).

**Lemma 1.** Let `g in V tensor R` be primitive, meaning that its least
coefficient order is zero, and suppose `F=cg` with `c in K^*`. Such a pair
`(c,g)` exists, and `g` is unique up to `R^*`. Moreover

`v=ord(c)`,        `f=(t^(-ord c)c)g`,

`delta = ord(c) (mod 2)`,       `f_0=u_0 g_0`,     (2)

where `t^(-ord c)c=u in R^*` and `u_0=u(0)`. Thus the embedded central branch
`V(f_0)=V(g_0)` is independent of the remaining unit.

*Proof.* Choose any nonzero coefficient of `F` and divide all coefficients by
it. Clearing a common denominator and then a common power of `t` gives a
primitive `g`; projectively `[F]=[g]`, hence `F=cg`. Conversely, if
`F=cg=c'g'` with both `g,g'` primitive, then `g'` and `g` differ by a scalar,
and primitivity forces that scalar to be in `R^*`. Since every coefficient of
`g` has nonnegative order and at least one has order zero,

`min ord(cg_ij)=ord c`.

The remaining formulas in (2) follow immediately, proving the lemma.

Equivalently, the `K`-point `[F]` of `P(V)` extends to an `R`-point. This is
proved directly by clearing denominators in homogeneous coordinates; no
valuative-criterion theorem or extension of the K3 family is needed. The
central point of that `R`-morphism is `[g_0]`. It is essential not to confuse
this projective extension with an extension of the double cover: the scalar
`square class of c` still has to be retained.

### The second-corner version

In the proof of `@prop:one-node-family`, a second fixed corner `q` is chosen
and the section is normalized by `F(q)=1`. If the actual section is presented
in that normalization, write `a=ord g_q`. Since `F=g/g_q`, Lemma 1 gives

`c=g_q^(-1)`,       `v=-a`,       `delta=a (mod 2)`,

`f=(t^a/g_q)g`,     `f_0=(unit)g_0`.                 (3)

Hence the parity question is exactly the order of vanishing at `q` of a
primitive integral coordinate representative of the projective arc. The
assertion `F(q)=1` by itself says nothing about that order: the other twelve
coordinates can have poles, and `a` is precisely what measures their common
pole order after primitivization. Here `a>=0`, and `a>0` if and only if
`g_0(q)=0`. Thus, in this normalization, odd `delta` implies `a>=1` and hence
that `V(f_0)` passes through both fixed corners `p` and `q`; an even `a>0`
also gives this incidence, so the converse is not asserted.

## 3. Coefficient stripping: what preserves the accepted family

Every unit `u in R^*` has a square root in `R^*`. Indeed its constant term
has a square root in `C`, and Hensel's lemma for `Z^2-u`, or the binomial
series for `(1+t h(t))^(1/2)`, lifts it formally. Consequently

`c=t^v u` has square class `t^delta` in `K^*/(K^*)^2`.

**Lemma 2.** With `Y_R`, the monomial basis, and the node presentation fixed:

1. Replacing `F` by `b^2F`, `b in K^*`, gives a `K`-isomorphic double cover by
   `z maps to bz`. It changes `v` by the even integer `2 ord b`, leaves
   `delta` unchanged, and changes `f_0` only by the nonzero square scalar
   `(t^(-ord b)b)(0)^2`; in particular the embedded central branch remains
   the same.
2. In particular, an even-power strip `F maps to t^(2m)F` preserves the same
   marked `K`-family, both actions, the generic pair, and the full monodromy.
   It neither changes `delta` nor produces a new central branch.
3. An odd-power strip is not such a normalization. If `G_g` is the full
   monodromy of the cover of `g`, then the covers of `t^delta g` and `g` are
   related by the deck quadratic twist:

   `G_(delta)=I_dP^delta G_g`.                       (4)

   Here `I_dP` is the Horikawa deck involution (not `I_Co`). Since
   `T_Co` is contained in its anti-invariant lattice, `I_dP|T_Co=-id`.
   Thus if the accepted cover has full monodromy
   `G_0=id_S direct-sum exp(mu N_0)`, with `mu` the recorded algebraic
   multiplier in `typeii-central-constraint.md`, then
   `G_g=G_0` for `delta=0`, whereas for `delta=1`
   `G_g|T=(-id_T)exp(mu N_0)`. The latter is not unipotent.

*Proof of (4).* After absorbing the unit square, the two equations are
`w^2=t^delta g` and `z^2=g`. On the auxiliary analytic base `t=s^2`, put
`w=s^delta z`; they have the same pullback. The deck transformation
`s maps to -s` leaves `w` fixed on the original cover and sends
`z=w/s^delta` to `(-1)^delta z`. It therefore lifts by the stated power of
the Horikawa deck involution. Descending gives (4). This auxiliary base is
used only for the comparison; no base change of the accepted family is made.

One can see the sign directly on the nonvanishing holomorphic form. If
`z_c^2=cg` and `z_g^2=g`, then locally
`Omega_c=c^(-1/2)Omega_g`. For `c=t`, one turn around the puncture multiplies
`c^(-1/2)` by `-1`, whereas the projective branch arc is unchanged. This is
also why contact of the projective period coordinate cannot by itself compute
the scalar square class.

**Consequence.** One cannot force `delta=0` by multiplying the actual section
by an odd power of `t` and then claim the same marked family with logarithm `mu N_0`. That
operation changes unipotent monodromy `exp(mu N_0)` to `-exp(mu N_0)` on `T_Co`.
Nor can one manufacture two different central branches by even coefficient
stripping: Lemma 2(1)--(2) shows that the embedded `V(f_0)` is unchanged.
Within the fixed presentation, `f_0` and `delta` are genuine data of the
accepted cover, not free choices made by the stripping operation.

## 4. Exactly where the accepted construction stops

### B24--B25

The statement of B24 characterizes the marked period image as an explicit open
subset `O` of the period domain. Its geometric reconstruction first uses
strong Torelli to obtain the two involutions, then identifies the del Pezzo
quotient, an exceptional `(-1)`-curve, and finally a nodal `(4,4)` curve.
This proves existence and uniqueness of the marked tuple. It does not give a
polynomial or Laurent formula for that curve from the period coordinates.

B25 constructs and glues genuine fine local families and identifies their
period space with `O`. The statement and proof record neither a global direct
`(4,4)` trivialization along the later cusp arc nor the coefficients of its
branch section. Pulling back this universal family proves that `F,c,g`
exist; it does not evaluate them.

### The contact-one arc

`global-marking.md`, section 4.2, fixes exactly the condition

`Q(gamma(t))=ct(1+O(t))`, `c != 0`.

This computes unit winding and hence the logarithm `N_0` for that analytic arc. Its formal or algebraic realization over the same trait is a separate requirement; the supplied algebraic family retains the recorded multiplier. The second version,
`cusp245_exact_arc.md`, section 3.1, chooses the transverse period coordinates
in the form `x_i=a_iq` and normalizes `q=t`. The tube formula then proves
`Omega(tau+1)=exp(tilde N)Omega(tau)` and the positivity identity. These are
lattice/period calculations only.

Neither document specifies the direct-projective coefficients `a_ij(t)`, the
primitive projective limit `g_0`, the scalar `c(t)`, or (in the second-corner
presentation) `ord g_q`. The free transverse coefficients `a_i` are not
translated into branch coefficients. Exact `N_0` controls winding and the
choice of full deck lift; it does not evaluate a valuation in `V`.

Therefore the precise missing statement is:

> **ARC-COEFFICIENTS.** For the chosen accepted contact-one arc, give an
> explicit `R`-point `g:Spec R -> P(V)` with generic point in the one-node
> locus, together with the scalar `c` identifying its generic double cover
> with the actual descended marked Horikawa family (including the full lift
> `G_0`). Equivalently, in the second-corner normalization, give `g_0` and
> `ord g_q` and verify that same identification.

Once this lemma is supplied, equations (1)--(3) compute `delta` and every
central singularity/nonreduced component directly. Before it is supplied,
choosing `delta=0`, choosing `delta=1`, or replacing `g_0` by a purported
ordinary-ADE branch would all add information not present in the accepted
construction.

This is a located indeterminacy in the accepted data, not an assertion that a
future explicit coefficient model cannot exist, and not a nonexistence claim
about the requested filling. It also explains why two genuinely different
central branches cannot honestly be exhibited merely by stripping the same
`F`: Lemma 2 proves the opposite. A two-model demonstration would first
require two specified arc/lift choices and a proof that both induce the same
actual marked `K`-family with full monodromy `G_0`; the accepted record does
not provide such a comparison.

## Scope

No Kulikov filling, adapted chamber, or root-transport conclusion is inferred
from this scalar calculation. Those questions remain downstream of the
missing coefficient datum for this particular normalized cover. No ramified
base change is performed.
