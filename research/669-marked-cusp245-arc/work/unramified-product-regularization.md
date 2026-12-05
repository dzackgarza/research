# A compatible full K3 marking on an actual cusp-245 Type II degeneration

## 1. Statement and scope

The original transported root \(\delta=e-f\) and null vector
\(\lambda\) are realized on the algebraic finite-base-change
family of [corrected-cusp245-marking.md](corrected-cusp245-marking.md).
Its full logarithm is \(mN\), with all central, contact and
ramification factors specified there. Given that algebraic family,
the graph construction below produces a regular proper flat model
with both regular involutions and the effective fixed root over
the same trait, without introducing another base change.

This regularization need not be a reduced-SNC Kulikov divisor
model: it does not assert trivial canonical class, adaptedness,
or the required stable quotient/conductor comparison. The
genus-zero root on this regular model must still be compared
with its stable image in the original problem.

## 2. Root, plane, and logarithm

### 2.1 The root dictionary is the common lift $\delta$

Write
$$
T_{\rm En}=U\perp U(2)\perp E_8(2)
$$
in the basis $(e,f,e',f',a_1,\ldots,a_8)$, with
$$
e^2=f^2=0,\qquad e.f=1,\qquad e'^2=f'^2=0,\qquad e'.f'=2,
$$
and with the $a_i$ simple roots of $E_8(2)$. Put
$$
\delta=e-f,\qquad \zeta=e+f,\qquad
T_{\rm Co}=\delta^{\perp T_{\rm En}}
 =\mathbb Z\zeta\perp U(2)\perp E_8(2).
$$
Then $\delta^2=-2$, $\zeta^2=2$, and in the standard full K3 marking $\delta=e_0-e_1$ is the actual fixed exceptional class, while $H=e_2+e_3+e_4+e_5$ satisfies $H^2=4$ and $H.\delta=0$.

The source-level comparison is `thm:coble-cusp-admissibility(2),(4)` in `writing/coble/stable-limits/ksba.md`: Sterk's cusp-2 white root 10 is $\pm\delta$, and the common lift descends to the $\{2,4,5\}$ incidence. The record `computations/reports/coble_cusp-admissibility-run.txt` prints respectively `is +-delta: True` and `white nodes descending ... [10]`. Thus a full K3 marking carrying the actual fixed curve to $\delta$ carries it to the required cusp root. No folded node is treated as a fixed vector, and the actual covering involution is not identified with the separate cusp operator $w_{\alpha_{10}}I_{\rm En}$.

### 2.2 The 245 plane

Let $\eta=e'$ and
$$
\boxed{\lambda=2\zeta-4a_1-5a_2-7a_3-10a_4-8a_5-6a_6-4a_7-2a_8.}
$$
The exact script below derives this vector independently as the primitive radical of the $\{2,4,5\}$ maximal parabolic on Sterk roots $2,\ldots,10$. It also verifies
$$
\eta^2=\lambda^2=\eta.\lambda=\eta.\delta=\lambda.\delta=0,
$$
that $\eta,\lambda$ span a primitive plane, and that their three nonzero primitive lines have labels $2,5,4$, respectively. Hence their span is the cusp-$245$ plane. The unit-minor check proves saturation, rather than just a mod-2 coincidence.

On $T_{\rm Co}$ define
$$
\boxed{Nx=(x,\lambda)\eta-(x,\eta)\lambda.}
$$
Then $N\neq0$, $N^2=0$, $N$ is skew and has rank two. Explicitly,
$$
N\zeta=4\eta,\qquad Nf'=-2\lambda,\qquad N\eta=N\lambda=0,
$$
and all other nonzero values are multiples of $\eta$.

Use the same pairing formula on all of \(L_{K3}\). It is integral
and kills \(S_{\mathrm{Co}}\), since \(\eta,\lambda\in T_{\mathrm{Co}}\).
For the analytic cyclic descent the full lift is explicitly
\(\operatorname{id}_S\oplus\exp N_T\). For the algebraic family
the finite-level construction fixes the full lift before monodromy
is read. Thus no additional finite action on \(S\) is inferred
to vanish merely from a logarithm on \(T\).
Direct calculation gives
$$
[N,I_{\rm Co}]=[N,I_{\rm dP}]=0,\qquad N\delta=NH=0.
$$
Here the covering action is the actual $I_{\rm Co}=w_\delta I_{\rm En}=-\theta_{\rm Co}$; there is no assertion of centrality in place of this calculation.

For the weight computation, let $P=\mathbb Q\eta\oplus\mathbb Q\lambda$. Skewness gives $\ker N_{\mathbb Q}=P^\perp$. The monodromy weight filtration centered at $2$ is
$$
W_1=P,\qquad W_2=P^\perp=\ker N_{\mathbb Q},\qquad
N:\operatorname{Gr}_3^W\simeq\operatorname{Gr}_1^W.
$$
Since $\delta^2=-2$, the class $\delta$ is not in the isotropic space $W_1$, so it gives a **nonzero** $I_{\rm Co}$-fixed class in $\operatorname{Gr}_2^W$. There is no weight-filtration obstruction to its effective specialization.

### 2.3 Discriminant and normal-generator comparison

Write $T_{\rm Co}=B(2)$, with $B$ unimodular. The displayed action obeys $N(B)\subset2B$. Consequently
$$
(\exp N-1)(T_{\rm Co}^\vee)\subset T_{\rm Co},
$$
so $\exp N$ is trivial on $A_{T_{\rm Co}}$; the path $\exp(sN)$ also shows that it is in the positive stable subgroup.

The half operator $\exp(N/2)$ is integral on $T_{\rm Co}$, but
$$
\exp(N/2)(f'/2)-f'/2=-\lambda/2.
$$
Its correction modulo integral vectors has nonzero $E_8(2)$ component $(a_2+a_3)/2$. Hence $\exp(N/2)$ does not preserve the two discriminant blocks defining $R_{\rm gent}$. Nor is $\exp(N/2)$ integral on the full K3 lattice. In contrast, $\exp N$ is discriminant-trivial and belongs to the allowed group. This is an explicit normal/discriminant comparison, not an exclusion based on primitivity alone.

For the Type II tube normalization, the primitive central transvection on the full $O(T_{\rm Co})$ radical in this direction is $\exp(N/2)$: exp$(N/4)$ is not integral on $T_{\rm Co}$. Its square $\exp N$ is the first positive power lying in the restricted block group. Therefore the restricted group has index two in the central $\mathbb Z$ of that full-radical direction. This is the index fact used for the disk coordinate below.

### 2.4 Hodge-orbit certificate

Put
$$
\Omega=f'+\frac12\eta-i\zeta,\qquad v=N\Omega=-4i\eta-2\lambda.
$$
Direct substitution gives
$$
\Omega^2=\Omega.v=v^2=0,\qquad
\Omega.\bar\Omega=4,\qquad v.\bar\Omega=-16i.
$$
For $\Omega(z)=\Omega+zv=\exp(zN)\Omega$ it follows that
$$
\boxed{\Omega(z)^2=0,\qquad
\Omega(z).\overline{\Omega(z)}=4+32\,\operatorname{Im}z.}
$$
Also $\Omega,v$ are projectively independent. At an actual K3 period $F^2=\mathbb C\omega$, $F^1=\omega^\perp$, skewness gives $(N\omega,\omega)=0$, hence $NF^2\subset F^1$; the remaining inclusions are automatic. The exact orbit above normalizes a translation, but is not asserted to equal the actual period map.

## 3. The chart arc and the algebraic family

The central lattice is computed from the displayed \(N\):
integrality of \(aN\) forces \(2a\in\mathbb Z\), and the
half-integral candidate fails the discriminant blocks. Thus
\[
 \Gamma_{\mathrm{lab}}\cap\exp(\mathbb RN)
  =\langle\exp N\rangle.
\]
[@AE23, arXiv:2101.12186v3, Proposition 4.13 and Definition 4.14] gives the
disk-bundle coordinate \(Q=e^{2\pi iz}\) for this subgroup.
It vanishes on the toroidal zero section, an eight-dimensional
divisor over the one-dimensional Baily--Borel 245 curve.

In [global-marking.md](global-marking.md), Section 4, a chart
arc \(Q=t\) is chosen before the residual quotient, with
punctured image in an actual Horikawa period open. The full
lift \(\operatorname{id}_S\oplus\exp N_T\) fixes the ample
class and both involution labels. Unique Torelli endpoint
isomorphisms satisfy the cyclic cocycle, producing an
analytic punctured family with this exact oriented
monodromy. Its marking is based on one fibre and transported
equivariantly on the universal cover. No freeness of the
residual quotient or contact-one assertion on its coarse
image is used.

For the algebraic model below, use instead the actual
family level cover and proper-graph curve construction in
corrected-cusp245-marking.md, Section 4. If \(d\) is the
central subgroup index, \(k\) its curve contact, and the
later local indices are \(r_i\), then
\[
 \log T_{\mathrm{full}}=mN,\qquad m=dk\prod_i r_i .
\]
This supplies an algebraic K3 surface and its actual
involutions over the fraction field of the trait. It does
not formalize an arbitrary punctured analytic family over
\(\mathbb C((t))\).

## 4. Regular finite actions without a further base change

Let \(A_0\) be the resulting DVR, \(F\) its fraction field,
and \(G\) the finite group generated by the two given
generic involutions. Let \(\mathfrak X/A_0\) be a proper
model of the algebraic generic K3 surface, for instance
the stable model already constructed.

**Graph regularization.**

1. In \(\mathfrak X^{|G|}_{A_0}\), index the factors by
   \(g\in G\), and take the scheme-theoretic closure \(Y\)
   of the generic graph
   \[
    x\longmapsto(g^{-1}x)_{g\in G}.
   \]
   It is integral and proper. For \(h\in G\), the
   permutation \((y_g)_g\mapsto(y_{h^{-1}g})_g\) carries
   this graph to itself and restricts there to \(x\mapsto hx\).
   Hence it preserves its scheme-theoretic closure.
2. The integral \(Y\) dominates the trait, so multiplication
   by its parameter is injective and \(Y\) is flat over
   \(A_0\). Its generic fibre is the original smooth K3.
3. Apply functorial desingularization to \(Y\). Temkin's theorem
   [@Tem12, arXiv:0904.1592v2, Theorem 1.2.1] gives a regular
   proper modification, unchanged over the regular locus,
   functorial under regular morphisms. Every automorphism
   is a regular morphism, so the finite \(G\)-action lifts,
   with its relations, to the resulting \(\widetilde Y\).
   This applies both over the algebraic curve trait and
   over its excellent characteristic-zero completion.
   The generic fibre is unchanged, and the integral
   \(\widetilde Y\) remains flat over \(A_0\).

This argument introduces no further extension of \(A_0\).
It preserves the logarithm \(mN\) already recorded; it does
not change that integer to one.

Let \(\overline{\mathcal E}\) be the root closure in
\(\widetilde Y\). It is integral, horizontal, and Cartier
on the regular total space. Its central ordinary fibre
is a complete intersection cut out by the root equation
and the base parameter, which is a regular sequence.
It is consequently a pure Cohen--Macaulay curve.
Proper flatness gives
\(\chi(\mathcal O_{\overline{\mathcal E}_0})=1\), hence
arithmetic genus zero. Its fundamental one-cycle is
nonzero and effective. The fixed scheme is closed, so
\[
 \overline{\mathcal E}_0
   \subset\operatorname{Fix}(\iota_{\mathrm{Co},0}),
\]
and the second involution preserves it. The Cartier
closures of the generic divisor classes also exist on
this regular model; their nefness is not asserted.

The central fibre of \(\widetilde Y\) need not be reduced
SNC, its canonical class need not be trivial, and the
root need not be adapted to its strata. [@HT17, arXiv:1411.6259v2, Theorem 35] separately gives same-trait Kulikov existence
for the algebraic generic surface with unipotent monodromy,
but it does not identify that Kulikov model with this
regular \(G\)-model. Constructing the required adapted
equivariant model and comparing the genus-zero root with
its stable image remain the original requirements.

## 5. Exact computational record

The retained arithmetic source is `cusp245_exact.py`. Its earlier command was:
```sh
python3 -u cusp245_exact.py > cusp245_exact.out 2>&1
```
Its saved output records exit status $0$. The code computes the parabolic radical from the root Gram matrix; checks the three cusp labels and saturation; verifies skewness, rank, $N^2$, integrality and the half/squared monodromy; tests every dual generator for discriminant triviality; exhibits the $E_8(2)$ block obstruction for $\exp(N/2)$; and symbolically verifies every Hodge-orbit identity above. The output ends with
```text
Omega and v are linearly independent: PASS
nilpotent orbit: Omega(z)^2=0, Omega(z).conjugate(Omega(z))=4+32 Im(z): PASS
ALL EXACT ASSERTIONS PASSED
```

The independent `weight_245_check.py` also ran with $26$ checks and no failures. That separate arithmetic example uses the 245 plane generated by
$$
\eta_0=e_2-e_4,\qquad
\nu_0=2(e_0+e_1)+(e_6-e_{14})+(e_7-e_{15}),
$$
and verifies full-K3 commutation, root/H polarization, half-generator block mixing, and the nonzero $\operatorname{Gr}_2^W$ argument in coordinates. It is an arithmetic example. An identification with the prescribed original $\lambda$ requires an explicit full marked transport; none is inferred merely from the same cusp labels.

## 6. The required comparison

The regular graph model carries the actual commuting actions
and a pure genus-zero fixed root fibre, while the stable
model carries the relatively ample log class and its
section-ring comparison. The original question requires
the appropriate data on the specified final model,
including its full branch and conductor equation.
Neither the graph construction nor the nilpotent-orbit
calculation identifies those models or proves the
stable-root scheme comparison.
