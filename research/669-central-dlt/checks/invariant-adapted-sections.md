# Invariant adapted sections on a supplied Kulikov model

Let \(A=\operatorname{Spec}\mathbf C[[t]]\), and let
\(\mathscr X\to A\) be a proper regular Kulikov model with a
regular action of
\(G=\langle\iota_{\rm dP},\iota_{\rm Co}\rangle\simeq(\mathbf Z/2)^2\).
Fix \(\kappa\in\mathbf Q\cap(0,1)\) and a positive integer \(d\)
with \(d\kappa\in\mathbf Z\).
Put \(K=\mathbf C((t))\) and
\(B_{\kappa,K}=R_K+\kappa E_K\) on the given generic fibre.

**Problem (GBP).** For the given punctured cusp-245 family,
construct such a model over the same trait, together with a
relatively big and nef extension \(\mathscr L\) of
\(\mathcal O(dB_{\kappa,K})\) and a relatively basepoint-free power
\(\mathscr M=\mathscr L^{\otimes n}\).

For the algebraic family, this trait and its logarithm \(mN_0\)
are those of
[corrected-cusp245-marking.md](../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md),
with all finite-cover indices included in \(m\). The
contact-one analytic family has a separate exact-\(N_0\)
realization requirement. A common regular model for both
actions is required in either case.

## The product section

**Proposition.** On a model satisfying GBP, the line bundle
\[
 \mathscr Q=\bigotimes_{g\in G}g^*\mathscr M
\]
has a \(G\)-invariant section whose effective Cartier divisor
\(\mathscr D\) is flat over \(A\). The divisor
\(\mathscr D_0\) contains no irreducible component or double
curve of \(\mathscr X_0\) and passes through no triple point.
The bundle \(\mathscr Q\) is relatively big and nef, and
\[
 [\mathscr D_K]=4nd[B_{\kappa,K}]
 \quad\text{in }\operatorname{Pic}(X_K).
\]

**Proof.** Choose one closed point on each irreducible component
and each double curve of \(\mathscr X_0\), and include every
triple point. Enlarge this finite set to its \(G\)-orbit \(S\).

Relative basepoint-freeness means
\(\pi^*\pi_*\mathscr M\twoheadrightarrow\mathscr M\).
Hence, for every \(p\in S\), evaluation gives a surjection
\[
 V=H^0(\mathscr X,\mathscr M)\otimes_{\mathbf C[[t]]}\mathbf C
 \longrightarrow\mathscr M_0(p).
\]
Properness makes \(V\) finite-dimensional. Choose \(s_0\in V\)
outside the finitely many kernels and lift it to
\(s\in H^0(\mathscr X,\mathscr M)\). The norm section
\[
 F=\bigotimes_{g\in G}g^*s
 \in H^0(\mathscr X,\mathscr Q)
\]
is invariant for the tensor-permutation linearization of
\(\mathscr Q\). At \(p\in S\), every factor is nonzero since
\(S\) is \(G\)-stable. Thus \(F_0(p)\ne0\), which excludes
each chosen central stratum from \(\mathscr D=(F=0)\).

The nonzero section defines a Cartier divisor on the regular
integral total space. Its equation is a nonzerodivisor on the
SNC central fibre, since it vanishes on no component. The
pair consisting of that equation and \(t\) is a regular
sequence, so \(t\) is a nonzerodivisor on
\(\mathcal O_{\mathscr D}\). This proves flatness.

Pullback by each \(g\) preserves relative nefness and bigness.
The tensor product is therefore relatively big and nef.
Each \(g\) preserves the actual generic divisors \(R_K,E_K\),
so \(g^*\mathscr M_K\simeq\mathcal O(ndB_{\kappa,K})\).
The tensor product has class \(4nd[B_{\kappa,K}]\). \(\square\)

For a finite group of any order, the same construction uses
\(|G|\) factors. It requires no prior linearization of the
individual line bundles.

## The two labelled divisors and the prescribed pair

The closures \(\mathcal R=\overline{R_K}\) and
\(\mathcal E=\overline{E_K}\) remain defined on this model.
They are Cartier, proper and flat, and lie in the respective
fixed schemes. Their central one-dimensional cycles are
nonzero and effective. They are preserved by the other
involution because their generic divisors are preserved.
For the actual Type II family,
[typeii-central-constraint.md](typeii-central-constraint.md)
also proves regularity of these fixed surfaces, stratum
avoidance and \(\chi(\mathcal O_{E_0})=1\).

The product section retains the marked surface and these
separate labels, but specifies the auxiliary boundary
\[
 \frac{1}{4nd}\mathscr D_K
 \sim_{\mathbf Q}R_K+\kappa E_K.
\]
Linear equivalence is the conclusion; equality of the
effective boundaries is not. Therefore its stable pair
\((X_K,\epsilon\mathscr D_K/(4nd))\) need not be the
prescribed pair
\((X_K,\epsilon(R_K+\kappa E_K))\).

**Problem.** Construct the common \(G\)-regular model with
the literal \(\mathcal R+\kappa\mathcal E\) relatively big
and nef, or, if using the auxiliary divisor, prove the
comparison with the prescribed labelled stable model.
That comparison must identify the stable contraction, the
two retained labels and their scheme-theoretic central
fibres. The root-purity and full quotient/conductor
requirements of [problem.md](../problem.md) remain.

The section construction makes no base change, so the
supplied logarithm is unchanged: \(mN_0\) for the
algebraic family, and \(N_0\) for an exact realization of
the contact-one arc.

## Prescribed sections and base change

A nef model and a divisor model have different input:
the latter includes an effective central divisor avoiding
all strata [@AE23, Definitions 3.10–3.12].
The extension of a prescribed divisor in
[@AET23, Theorem 3.14 and Claim 3.15; @Laz16, Theorem 2.11
and Remark 2.12] permits ramified base change.

At a double curve, use
\[
 xy=t,\qquad D=(x=y=0),
\]
with the third local coordinate along \(D\). The horizontal
divisor \(x+y=0\) has central fibre \(2D\).
Its Newton fan has the diagonal ray \((1,1)\), of exponent
sum \(2\). The toric refinement in the proof of
[@AET23, Claim 3.15] realizes this ray after \(t=s^2\);
the length-one segment at base index one has no interior
lattice point for it. This local example explains the
base-change index in the prescribed-section construction;
no such equation has been identified for the actual
\(R+\kappa E\).

Starting instead with a nef class, the nonequivariant
extension is over the same base
[@AET23, proof of Theorem 3.14]. Its higher powers are
relatively generated [@Laz16, Theorem 2.8]. On a supplied
\(G\)-regular model the product-section proposition then
constructs an auxiliary adapted member without that
prescribed-section base change.

Regularity on the contracted target does not select a
regular action on a smooth crepant model: the involution
of \(xy=uv\) exchanging the two small resolutions is
proved in [crepant-chamber-obstruction.md](crepant-chamber-obstruction.md).
Thus GBP still requires simultaneous regularity on one
nef model. The product-section argument and the
prescribed-pair comparison address different requirements.
