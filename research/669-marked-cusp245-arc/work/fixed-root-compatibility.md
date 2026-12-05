# Fixed-root compatibility at cusp 245: exact certificate and specialization theorem

## What is proved

This note does four things, with their scopes kept separate.

1. It gives an explicit isometric transport of the prescribed cusp-2 root and null vector into the **actual reflected one-node K3 marking**. The cusp root goes to the class of the actual pointwise-fixed exceptional curve, not to $w_9=e_3-e_2$.
2. It constructs the corresponding full-K3 integral skew logarithm $N$, proves $N^2=0$, commutation with the actual covering involution, and $N\alpha=NH=0$, and exhibits a positive Type II nilpotent orbit. It also compares $\exp N$ and $\exp(N/2)$ on the discriminant group.
3. It proves the geometric fixed-curve statements on every actual one-node Horikawa fibre: uniqueness of the effective $H$-null $(-2)$-class, flatness of its class, $T\alpha=\alpha$, hence $N\alpha=0$, and commutation of the covering action with Gauss--Manin transport.
4. It uses the explicit full cyclic lift for the analytic toroidal chart arc and the actual algebraic family construction after finite base change. Regular central actions below are proved on the two-marked stable model by the proper separated diagonal. The claim that generic invariance automatically preserves an arbitrary integral section algebra of $A=2H-\alpha$ is corrected in Section 5.

The retained arithmetic certificate is `fixed_root_certificate.py`; its saved output `fixed_root_certificate.out` ends with `TOTAL 40 PASS`. Its recorded command is:

```bash
python3 -u fixed_root_certificate.py
```

## 1. The corrected cusp dictionary

Use the AEGS unimodular cusp model $C=U\perp E_8^2$ and its nineteen roots in the standard numbering: the chain $2-3-\cdots-18$, leaf $1$ at $4$, and leaf $19$ at $16$. Put

$$\lambda_{\rm cusp}=\alpha_1+\alpha_3+2\sum_{k=4}^{16}\alpha_k+\alpha_{17}+\alpha_{19},$$

and put

$$v=3\alpha_1+2\alpha_2+4\alpha_3+6\alpha_4+5\alpha_5+4\alpha_6+3\alpha_7+2\alpha_8+\alpha_9.$$

Direct integer pairing gives

$$v^2=0,\qquad (v,\alpha_{10})=1,\qquad \lambda_{\rm cusp}^2=0,\qquad
(\lambda_{\rm cusp},\alpha_{10})=0,$$

and $(\lambda_{\rm cusp},\alpha_i)$ is exactly $(0,1,0^7,0,0^7,1,0)$. In the clean coordinate model of `computations/reports/coble_cusp2-quotient-imprimitivity.py`, $v$ is the first isotropic basis vector of $U$, $v+\alpha_{10}$ is the second, and

$$\lambda_{\rm cusp}=2\bigl(v+(v+\alpha_{10})\bigr)+z,
\qquad z\in U^\perp,\quad z^2=-8.$$

More precisely, $z=(y,-y)$ in $E_8\perp E_8$, where

$$y=-4\gamma_1-5\gamma_2-7\gamma_3-10\gamma_4-8\gamma_5-6\gamma_6-4\gamma_7-2\gamma_8$$

in the displayed $E_8$ bases. Its odd coefficients show that the discriminant class of $z$ is nonzero.

Now take the actual standard K3 lattice

$$L=U_1\perp U_2\perp U_3\perp E_{8,1}\perp E_{8,2}$$

with basis $(e_0,\ldots,e_{21})$ as in `thm:theta-co-coordinates`. Define an isometric embedding $\Psi:C\to L$ as follows: on $U$, send $v\mapsto e_1$ and $v+\alpha_{10}\mapsto e_0$; on the first $E_8$, use $e_6,\ldots,e_{13}$; on the second, use $e_{14},\ldots,e_{21}$ without a sign change. The certificate checks $\Psi^TG_L\Psi=G_C$ on all coordinates. It gives

$$\boxed{\alpha:=\Psi(\alpha_{10})=e_0-e_1}$$

and

$$\begin{aligned}
\lambda:=\Psi(\lambda_{\rm cusp})
={}&2e_0+2e_1+\sum_{k=0}^7c_k(e_{6+k}-e_{14+k}),\\
(c_0,\ldots,c_7)={}&(-4,-5,-7,-10,-8,-6,-4,-2).
\end{aligned}$$

This $\Psi$ is an isometry of the actual cusp representation, not a diagram-label map. In particular it preserves the displayed $\ell$-coordinates.

The vector $\alpha$ is the actual reflected one-node exceptional class in `thm:reflected-pair-integral-gluing`. Independently, `thm:coble-cusp-admissibility(2),(4)` identifies Sterk's cusp-2 root 10 with the common lift $\pm(e-f)$ at the incident marked one-cusp. Those two uses of $\alpha$ are therefore compatible. We do **not** use $w_9$, and we do not identify the separate cusp-lattice operator $w_{\alpha_{10}}I_{\rm En}$ with the actual K3 covering involution.

Set

$$\eta=e_2-e_4,\qquad h=e_0+e_1,\qquad H=e_2+e_3+e_4+e_5.$$

Then

$$\alpha^2=-2,\quad H^2=4,\quad H.\alpha=0,\qquad
\eta^2=\lambda^2=\eta.\lambda=0,$$

and $\eta,\lambda$ lie in

$$T_{\rm Co}=\mathbb Zh\perp\Delta^-(U_2,U_3)\perp\Delta^-(E_{8,1},E_{8,2}).$$

They are orthogonal to $\alpha$ and $H$ and are independent. Their span is primitive: the $2\times2$ coordinate minors using the $e_2$ row and respectively the $e_0,e_7$ rows have absolute values $2,5$, whose greatest common divisor is one. The discriminant classes of the three nonzero primitive lines belong respectively to the $U(2)$ block, the $E_8(2)$ block, and their sum. These are the labels $2,5,4$, respectively, so the plane is the $\{2,4,5\}$ plane over cusp 245.

## 2. The full-K3 logarithm and its Hodge/discriminant checks

On all of $L$, define

$$\boxed{Nx=(x.\lambda)\eta-(x.\eta)\lambda.}$$

Let $I_{\rm Co}=-\theta_{\rm Co}$. Then $I_{\rm Co}(\alpha)=\alpha$, while $I_{\rm Co}$ acts as $-1$ on $T_{\rm Co}$, hence on $\eta,\lambda$. Direct expansion proves

$$N^2=0,\qquad N\in\mathfrak{so}(L),\qquad \operatorname{rank}N=2,\qquad
[N,I_{\rm Co}]=0,\qquad N\alpha=NH=0.$$

For example, commutation follows by splitting $L_{\mathbb Q}=S_{\mathbb Q}\perp T_{\mathbb Q}$: $N$ kills $S$ and maps into $T$, so both $NI_{\rm Co}$ and $I_{\rm Co}N$ kill $S$ and equal $-N$ on $T$.

There is also an explicit Type II nilpotent orbit. Put

$$\Omega=(e_3-e_5)+\frac12(e_2-e_4)-i(e_0+e_1).$$

Then $N\Omega=-4i\eta-2\lambda$ and

$$\Omega^2=0,\qquad \Omega.\bar\Omega=4,$$

while $\Omega(z)=\exp(zN)\Omega=\Omega+zN\Omega$ satisfies

$$\Omega(z)^2=0,\qquad
\Omega(z).\overline{\Omega(z)}=4+32\,\operatorname{Im}z.$$

For $\operatorname{Im}z>0$ this is a positive Type II nilpotent orbit. At any actual K3 period $F^2=\mathbb C\omega$, $F^1=\omega^\perp$, skewness gives $(N\omega,\omega)=0$, hence $NF^2\subset F^1$; the other filtration inclusions are automatic. This proves the shift without asserting that the actual period map equals this exact orbit.

For the normal-generator comparison, write $T_{\rm Co}=B(2)$ with $B$ unimodular. On dual vectors, $x.\lambda$ and $x.\eta$ are integral, so $N(T_{\rm Co}^\vee)\subset T_{\rm Co}$ and $\exp N$ is trivial on $A_{T_{\rm Co}}=T_{\rm Co}^\vee/T_{\rm Co}$. The real path $s\mapsto\exp(sN)$ also proves preservation of the period component. Thus $\exp N$ belongs to the discriminant-kernel positive subgroup.

By contrast, for $f'=e_3-e_5$, the correction of $\exp(N/2)$ on $f'/2$ is $-\lambda/2$. Under $A_{T_{\rm Co}}\simeq B/2B$ this is $-\lambda\pmod{2B}$: its odd $E_8$ coefficients give a nonzero $E_8(2)$-class. Hence $\exp(N/2)$ moves a $U(2)$ discriminant class into a class with nonzero $E_8(2)$-component and is outside the block-preserving group defining $R_{\rm gent}$. The permitted primitive normal generator in this direction is $\exp N$, not $\exp(N/2)$; unit normal contact is what identifies it with an arc.

## 3. What the actual smooth one-node family forces

Let $\widehat{\mathcal X}\to B$ be `prop:one-node-family`. On each fibre let $D_b$ be its actual exceptional curve, and let $\iota_{\rm Co}$ be the regular covering involution. Then:

* $D_b$ is pointwise fixed by $\iota_{\rm Co}$, and it is the **full divisorial fixed locus** at one node;
* $D_b^2=-2$ and $H_b.D_b=0$;
* both $[D_b]$ and $H_b$ are Gauss--Manin-flat, and parallel transport intertwines both regular involutions;
* `thm:effective-roots-are-the-h-positive-ones` proves $D_b$ is the unique effective $(-2)$-class orthogonal to $H_b$, on the whole Picard group, not merely in $S_{\rm Co}$.

Consequently any compatible marking on this actual family must send $[D_b]$ to the cusp root, and the only candidate is the exceptional $\alpha$ above. Moreover, if $T=\exp N$ is unipotent monodromy, flatness gives $T[D_b]=[D_b]$. Since $N$ is the finite polynomial $\log T$ in $T-I$, this implies $N[D_b]=0$. The regular involution commutes with Gauss--Manin transport, hence with $T$ and $N$. These are geometric facts, not assertions of centrality inferred from a lattice label.

The actual reflected marking in Section 1 carries out exactly this identification. Thus there is no remaining smooth-fibre root obstruction: the old $w_9$ contradiction was an obstruction to the wrong dictionary, not to this assignment.

## 4. Actual families with the prescribed transported vector

For the original \(\lambda\) above,
[global-marking.md](global-marking.md), Section 4, constructs a
contact-one analytic arc in the Type II disk bundle before the
residual arithmetic quotient. The divisor is the zero section of
[@AE23, arXiv:2101.12186v3, Proposition 4.13 and Definition 4.14]; it is not the
Baily--Borel boundary curve. The central lattice is
\[
 \Gamma_{\mathrm{lab}}\cap\exp(\mathbb RN)
       =\{\exp(jN):j\in\mathbb Z\}.
\]
Indeed, \(Nf'=-2\lambda\) forces \(2a\in\mathbb Z\) if \(aN\)
is integral, while Section 2 excludes the half-translation from the
prescribed discriminant-block group.

The fine family over the actual period locus descends along the
explicit full lift
\[
 G=\operatorname{id}_{S_{\mathrm{Co}}}\oplus\exp N_T.
\]
It fixes the ample class \(A=2H-\alpha\). Strong Torelli supplies
the unique endpoint isomorphisms, and their composites agree because
their full cohomological maps are the same powers of \(G\).
This proves the cyclic cocycle and regularity of both commuting
involutions on the punctured analytic family. A reference-fibre
marking is transported equivariantly on its universal cover. The
restriction image alone does not choose this full lift.

The algebraic degeneration is constructed separately in
[corrected-cusp245-marking.md](corrected-cusp245-marking.md),
Section 4. A finite level cover is taken on the actual Horikawa
family, then a curve is chosen in the proper closure of its graph
over a neat toroidal period cover. The full logarithm is
\[
 mN,\qquad m=dk\prod_i r_i,
\]
where \(d\) is the central subgroup index, \(k\) is the contact of
the chosen algebraic branch, and every later ramification index
\(r_i\) is retained. Its generic root is the same transported
\(\alpha_{10}\), with the original nineteen \(\ell\)-pairings.
No algebraization of the contact-one analytic family over its
unchanged trait is inferred.

## 5. Integral actions and the fixed root on the completed model

### 5.1. The section-algebra extension that must actually be proved

Let \(A_0=\mathbb C[[t]]\), \(F=\mathbb C((t))\), and let
\(\mathscr A\) be a nef extension of \(A=2H-\alpha\) on a chosen
quasi-polarized Kulikov model. Generic invariance
\(g^*\mathscr A_F\simeq\mathscr A_F\) does not imply
\(g^*\mathscr A\simeq\mathscr A\). When both extensions are line
bundles, their ratio can be
\(\mathcal O(\sum_i a_iX_{0,i})\), a vertical divisor of
codimension one. Restriction across a codimension-two subset
does not remove that discrepancy.

Nor does torsion-freeness construct an integral algebra action.
The involution of \(F[x,y]\) defined by
\[
 x\longmapsto t^{-1}y,\qquad y\longmapsto tx
\]
has square one and preserves degree, but it does not preserve
the torsion-free \(A_0\)-algebra \(A_0[x,y]\).
Consequently the earlier argument did not establish regularity
on
\[
 Z_A=\operatorname{Proj}_{A_0}
       \bigoplus_{n\ge0}H^0(\mathscr X,\mathscr A^{\otimes n}).
\]
The precise question for this model is whether one can choose
the extension and its integral section algebra so that both
given generic involutions preserve it, with their group
relations and the required root specialization. Generic
invariance and uniqueness of a possible extension do not answer it.

### 5.2. Regularity on the prescribed two-marked stable completion

For rational \(0<\kappa<1\), take the actual pair
\((X,\epsilon R+\kappa\epsilon D)\), with
\(B_\kappa=R+\kappa D\). The construction in
[corrected-cusp245-marking.md](corrected-cusp245-marking.md),
Section 5, checks its positive weights, dimension, volume,
generic Cartier labels and seminormal trait, and applies
[@ABIP23, arXiv:2108.07402v2, Definitions 2.7, 2.11, 2.12 and Theorem 2.13]. The resulting stable family is obtained after
a finite extension whose local index is included in \(m\).

Here existence of each integral automorphism follows from the
proper diagonal of the stable-pair stack. Apply its valuative
criterion to the given generic automorphism of this same
two-labeled pair. Separatedness makes the extension unique;
applying uniqueness to its inverse and to the composites
proves the involution and commutation relations. This supplies
regularity on the actual stable model without using the
invalid section-algebra inference of Section 5.1.

Let \(\overline{\mathcal D}\) be the scheme-theoretic closure
of the generic fixed root in that stable family. Its structure
sheaf is torsion-free over the DVR and hence flat. Closedness
of the fixed scheme gives
\[
 \overline{\mathcal D}_0
    \subset\operatorname{Fix}(\iota_{\mathrm{Co},0}).
\]
For an ample Cartier multiple
\(\mathcal L=\mathcal O(b(K+\epsilon R+\kappa\epsilon D))\),
flat Hilbert-polynomial invariance gives
\[
 \deg_{\mathcal L_0}[\overline{\mathcal D}_0]_1
   =2b\epsilon(1-\kappa)>0.
\]
Thus its central fixed cycle is nonzero. Its ordinary fibre has
Euler characteristic one; purity and the genus of its pure
curve still require the scheme comparison in the original
problem. The regular adapted model has a Cartier root closure,
but its genus-zero complete-intersection fibre cannot be
identified with the stable pure curve by flatness alone.

On this stable model the plurilog line bundle has its natural
linearization, so its integral section algebra really is
preserved. Section 6 of the same proof establishes its
total-to-central comparison and invariant-ring base change.
This is a theorem about the prescribed \(B_\kappa\) stable
family. It does not identify that family with the separate
\(A\)-only contraction \(Z_A\).

### 5.3. Kulikov existence and the unchanged-trait question

[@HT17, arXiv:1411.6259v2, Theorem 35] gives a
Kulikov model over the same trait for an algebraic K3 surface
with full unipotent monodromy. Its proof uses auxiliary
semistable reduction and then returns to that trait. It does
not supply adaptation of \(R+\kappa D\) or regular actions
on its chosen Kulikov model. [@AE23, arXiv:2101.12186v3, Section 3B; @AET23, arXiv:1903.09742v3, Theorem 3.14 and Claim 3.15] allow a further finite base
change for the prescribed effective divisor; its degree
must remain in \(m\).

The full original target still asks for the genus-zero root
on the required final model and the complete central branch,
conductor and quotient formula. The fixed-locus inclusion
proved here is not exhaustion of the central fixed locus.
