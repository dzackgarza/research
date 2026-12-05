# Regular actions and crepant Kulikov models

Let
\[
 G=\langle\iota_{\rm dP},\iota_{\rm Co}\rangle
 \simeq(\mathbf Z/2)^2
\]
act on the given punctured one-node Horikawa family.

**Problem (FC).** Construct, over the same trait, a proper
regular \(K\)-trivial reduced-SNC Kulikov model \(\mathscr X\)
carrying both regular involutions and an effective relatively
big and nef divisor \(\mathscr D\) in a positive multiple of
the generic class \(B_\kappa=R+\kappa E\), with
\(\mathscr D_0\) containing no component, double curve or
triple point.

For the algebraic family, retain its recorded logarithm
\(mN_0\) and all indices in
[corrected-cusp245-marking.md](../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md).
For the contact-one analytic arc, construct its exact-\(N_0\)
realization over the original trait. For the prescribed
stable pair, require the literal
\(\mathcal R+\kappa\mathcal E\) to be relatively nef,
or prove the auxiliary-divisor comparison of
[invariant-adapted-sections.md](invariant-adapted-sections.md).

## Symmetrization

If \((\mathscr X,\mathscr D)\) satisfies FC, then
\[
 \mathscr D'=\sum_{g\in G}g^*\mathscr D
\]
is invariant, effective and relatively big and nef.
Every \(g\) permutes the central strata. No irreducible
stratum lies in a summand, so none lies in their finite
union. Thus \(\mathscr D'_0\) also avoids all strata,
and its generic class is four times that of \(\mathscr D\).

The literal closures of \(E_K\) and \(R_K\) remain
effective, flat and \(G\)-invariant. In Type II they
avoid the central strata by
[typeii-central-constraint.md](typeii-central-constraint.md).
This statement concerns these closures and their generic
labels; symmetrization of an auxiliary \(\mathscr D\)
changes its effective boundary.

The regular extensions commute because their commutator
is the identity on the dense generic fibre. The
modifications and section operations use the same trait,
so they retain the supplied logarithm \(mN_0\).

## Stable actions and nonequivariant models

For an algebraic K3 surface over \(\mathbf C((t))\),
unipotent monodromy gives a Kulikov model over the same
trait [@HT17, Theorem 35]. Nef extension and higher-power
generation are the nonequivariant constructions in
[@AET23, proof of Theorem 3.14; @Laz16, Theorem 2.8].

The prescribed two-labelled stable completion in
[corrected-cusp245-marking.md, §§5–6](../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md)
has regular actions by the proper separated diagonal
of its moduli stack. This is the stable family to which
that argument applies; generic invariance of a class
does not identify the section algebra of an arbitrary
\(A=2H-\alpha\) model with its transforms.

If \(c:\mathscr X\to Z\) is a specified contraction to
a model with regular \(G\)-action, the birational lift
of \(g\) is regular over every \(G\)-invariant open
\(U\subset Z\) on which \(c\) is an isomorphism.
Extension across the exceptional locus depends on the
contraction. That locus need not be small.
An equivariant resolution by itself does not preserve
the Kulikov conditions: blowing up a smooth point of
a smooth threefold gives
\[
 K_{\widetilde X}=\pi^*K_X+2F
\]
for the exceptional divisor \(F\).

## The two small resolutions of an ordinary double point

**Example.** Let
\[
 Z=(xy=uv)\subset\mathbf A^4,\qquad
 \tau(x,y,u,v)=(x,y,v,u).
\]
The involution is regular on \(Z\) and interchanges
the two small crepant resolutions
\[
 Y_1=\operatorname{Bl}_{(x,u)}Z,\qquad
 Y_2=\operatorname{Bl}_{(x,v)}Z.
\]
It has no regular lift to either one over \(\tau\).

**Proof.** In the chart of \(Y_1\) where the ratio
\(q=u/x\) is defined, the strict-transform equations are
\[
 u=qx,\qquad y=qv.
\]
Thus the chart is affine three-space with coordinates
\((x,v,q)\). The other chart, with \(p=x/u\), has
\(x=pu,\ v=py\) and coordinates \((u,y,p)\).
The exceptional fibre is \(\mathbf P^1\), and the
map is an isomorphism away from the origin. The
resolution is small and crepant: \(Z\) is Gorenstein,
and the two canonical divisors agree outside a set
of codimension two, with no exceptional divisor to
support a discrepancy. The same holds for \(Y_2\).

Now \(\tau^*(x,u)=(x,v)\). Universality of blowup
therefore gives an isomorphism \(Y_1\to Y_2\) over
\(\tau\). If \(\tau\) lifted to an automorphism of
\(Y_1\), the invertible ideal
\((x,u)\mathcal O_{Y_1}\) would pull back to an
invertible ideal \((x,v)\mathcal O_{Y_1}\).
On the displayed chart this is the height-two ideal
\((x,v)\) in the regular local ring at \((0,0,0)\);
it is not principal. This contradiction excludes
the lift. Interchanging \(u,v\) gives the same
argument for \(Y_2\). \(\square\)

The ordinary blowup of the vertex is not a crepant
replacement: adjunction in the blowup of
\(\mathbf A^4\), where the hypersurface has
multiplicity two, gives discrepancy \(3-2=1\).
This example refutes automatic regular lifting;
its equation has not been identified on the
chosen cusp-245 degeneration.

For a contraction with this local structure,
the stabilizer must preserve a small-resolution
choice in order to lift to that resolution.
The global existence problem also includes
compatibility of the local choices and relative
nefness. Birational connectivity by the
modifications of [@AE23, Definition 7.15,
Theorems 7.19 and 7.28] does not specify a
\(G\)-fixed model.

## The source constructions and the given arc

In the Heegner specialization of [@AE22, Lemma 4.10],
the generic involution extends regularly after a small
contraction of the additional \((-2)\)-curve.
In the \((+1,-1)\) case the central curve is fixed
pointwise although it is absent from the flat
generic ramification divisor.

For the Enriques construction, [@AEGS25, Theorem 4.6]
constructs the second involution on a general divisor
model with specified monodromy invariant.
[@AEGS25, Remark 4.11] records that on other
degenerations the extension may be birational,
including when a Type I fibre acquires a
\((-2)\)-curve. The one-involution Type II construction
is [@AE22, §8H].

Applying these constructions to the selected one-node
family requires the marked arc and chamber comparison
of [arc-chamber-compatibility.md](arc-chamber-compatibility.md),
with both fixed-divisor labels retained. The full
simultaneous regular nef model, stable-root
comparison, quotient/conductor formula and
component gluing remain the requirements of
[problem.md](../problem.md).
