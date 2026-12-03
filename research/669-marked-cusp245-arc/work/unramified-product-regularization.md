# A compatible full K3 marking on an actual cusp-245 Type II degeneration

## 1. Statement and scope

I construct a genuine punctured one-node K3-cover degeneration with both regular involutions, its polarization and its pointwise-fixed exceptional curve, and with exactly the displayed integral monodromy logarithm. I then complete it over the same completed base, without ramification, so that both involutions remain regular and the fixed curve has an effective central specialization. The transported root is the actual cusp-2 root $\delta=e-f$, not $w_9=e_3-e_2$.

The completion argument gives a regular proper flat model with an effective fixed central cycle. It does **not** assert that this model is an adapted SNC Kulikov divisor model, and does not compute a conductor, a stable log quotient, a section ring, or an AEGS visible-curve configuration. Those stronger geometric conclusions are outside the present single-marking target.

The fine one-node family and the common cusp-root lift are the two corrections to the failed transport. No use is made of the old $w_9$ dictionary, of a bare discriminant computation as a substitute for a family, or of dominance to lift a preselected function-field point.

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

The extension to the full K3 lattice is forced. Indeed, $H$ is flat, so $NH=0$. Since $I_{\rm Co}$ is flat and is $+1$ on $S_{\rm Co}$ and $-1$ on $T_{\rm Co}$, commutation with monodromy implies that $N$ preserves $S_{\rm Co}$ and $T_{\rm Co}$. For $x\in S_{\rm Co}$, skewness gives $Nx\in H^\perp\cap S_{\rm Co}$, which is negative definite. Also $N^2=0$ gives $(Nx,Ny)=-(x,N^2y)=0$. Therefore $N|_{S_{\rm Co}}=0$. The same formula above is meaningful on all of $L_{K3}$ and supplies that integral extension. Direct calculation gives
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
Also $\Omega,v$ are projectively independent. Thus $N$ is a genuine Hodge-Type II nilpotent orbit generator, and the actual variation has $N(F^p)\subset F^{p-1}$ by Gauss--Manin transversality. These formulae are used to normalize the translation in the next section, not as a replacement for an actual K3 family.

## 3. An actual arc with exactly $N$

### 3.1 The full-radical and restricted normal coordinates

AE23, Proposition 4.13 (arXiv:2101.12186v3) embeds the Type II unipotent-quotient period space openly in a punctured holomorphic disk bundle; the central $\mathbb Z$ acts by fibrewise translation. Definition 4.14 fills that bundle by its zero section. Theorem 4.16 uses the nilpotent-orbit theorem for mixed-marked families over a smooth base with smooth discriminant. Here I use those statements only for the local normal coordinate, not to infer the existence of a geometric family.

Set $u=2z$ and $\Theta(u)=\Omega+(u/2)v$. Then
$$
\Theta(u+1)=\exp(N/2)\Theta(u),\qquad
\Theta(u+2)=\exp N\,\Theta(u).
$$
Projective independence of $\Omega,v$ excludes a smaller translation becoming scalar on the period. Thus, in the notation of Section 2.3,
$$
q=e^{2\pi i u}
$$
is the full-radical disk coordinate, while
$$
Q=e^{\pi i u},\qquad q=Q^2,
$$
is the coordinate on the index-two restricted quotient. The zero section is respectively $q=0$ and $Q=0$. A positively oriented unit $q$-loop lifts $u$ by $1$, with action $\exp(N/2)$; a positively oriented unit $Q$-loop lifts $u$ by $2$, with action **exactly** $\exp N$. At a very general boundary point, residual elements with fixed loci are discarded so that no further orbifold winding enters.

### 3.2 A contact-one branch in this same coordinate

Use a normal semitoroidal compactification $Y$ of the arithmetic period quotient containing the prescribed 245 Type II boundary stratum. Choose a very general point $p$ on that boundary curve, regular on $Y$, at which the residual quotient is a local analytic isomorphism. Let $D$ be the reduced principal zero-section divisor $Q=0$. Let $V$ be a nonempty Zariski-open set of realized one-node periods (the original one-node period theorem supplies one; B24 describes the full fine analytic locus).

At a regular point of an integral analytic germ, select a tangent line outside $T_pD$ and outside the tangent cone of $Y\setminus V$. Cut out that line by regular equations. This gives an integral curve germ $\gamma$ through $p$, smooth there, with generic point in $V$ and
$$
Q\circ\gamma(t)=ct(1+O(t)),\qquad c\neq0.
$$
The order is therefore one in **the same** $Q$ used in Section 3.1, not one in an arbitrary reduced boundary equation. After shrinking and deleting finitely many nonactual points, the oriented unit $t$-loop has unit $Q$-winding. Its monodromy is therefore $\exp N$, not zero, $\exp(N/2)$, or $\exp(mN)$ with $m>1$. No finite base change occurs.

### 3.3 Pullback of the genuine fully marked tuple family

Theorems B24--B25 identify the fine fully marked one-node cover-tuple space with an explicit dense invariant open $O\subset D(T_{\rm Co})$. The actual family over it has resolved one-node K3 covers, both regular involutions, $H$, the prescribed contraction, and the pointwise-cover-fixed rational $(-2)$-curve of class $\delta$. The second involution is the actual reflected rank-three del Pezzo label; no unreflected rank-two transport is used.

Over the punctured branch, take the principal period-marking bundle and its period lift. The lift lies in $O$ because the branch was chosen in the realized one-node open $V$. Pull back the universal tuple family from $O$. Full Torelli identifies deck endpoints uniquely, so the family, both involutions, polarization, contraction, and effective fixed curve descend to the punctured analytic disc. The coarse contracted-pair map agrees with the starting period branch.

A single reference-fibre full K3 marking $m$ now gives one global marking on the integral local system. Gauss--Manin transport preserves both actions, $H$, and $[\mathcal E^*]=\delta$. By construction of the $Q$-loop and of the marking bundle, its transport is $\exp N$. The simultaneous conditions are therefore
$$
m[\mathcal E^*_t]=\delta,\qquad
N\delta=0,\qquad H.\delta=0,\qquad
[N,I_{\rm Co}]=0,\qquad N(F^p)\subset F^{p-1}.
$$
This is a real equivariant K3-cover family, with no appeal to a preselected dominance lift or to a discriminant calculation as a family.

## 4. Completion without changing $N$, and equivariant root specialization

The descended family is relatively projective (a multiple of the ample class $A=2H-\delta$ gives a linearization). Pass to its generic K3 surface over $\mathbb C((t))$ by formal completion. The integral local system and therefore the presented monodromy are unchanged by completion.

Hassett--Tschinkel, *Rational points on K3 surfaces and derived equivalence*, Theorem 35 (arXiv:1411.6259v2), states directly: a K3 surface over $\mathbb C((t))$ admits a Kulikov model if and only if its monodromy is unipotent. Here $\exp N$ is already unipotent, so the result is over the **present** base, not after $t=s^r$. No scaling of $N$ occurs. AE23, Theorem 3.13 again gives the same nilpotent formula on a Kulikov model; since $N^2=0\neq N$, the central model is Type II.

To retain both regular involutions centrally instead of merely assuming them, use the following regularization. Let $G$ be the finite group generated by the two commuting generic involutions, and let $\mathfrak X/A$ be the proper model just obtained. In the $|G|$-fold fibre product $\mathfrak X^{|G|}_A$, index the factors by $g\in G$ and close the image of
$$
x\longmapsto(g^{-1}x)_{g\in G}
$$
on the generic fibre. The permutation action of $G$ on the product preserves this closure. The closure is proper and, being integral and dominating the trait, flat. An equivariant resolution of singularities in characteristic zero gives a regular proper flat model on which every element of $G$ acts regularly over $A$, with unchanged generic fibre. Extend the effective polarization divisors on this regular model as Cartier divisors.

Now let $\mathscr E$ be the closure of the pointwise-fixed generic exceptional family. It is integral and flat, and its one-dimensional central fundamental cycle $[\mathscr E_0]_1$ is nonzero and effective. The total fixed scheme of each regular involution is closed, so $\mathscr E$ remains inside the covering fixed scheme and is preserved by the other involution. The effective specialization is therefore invariant and pointwise fixed by the covering action, not merely an abstract lattice class. Its marked transported class is the same horizontal $\delta$.

No purity, irreducibility or arithmetic-genus assertion about $\mathscr E_0$ is needed. Nor does this last step assert reduced SNC or adaptedness of the newly regularized central model; the standard reduced-SNC Kulikov model was used one step earlier only to identify its Type II monodromy independently.

## 5. Exact computational record

Source: `cusp245_exact.py` in this member directory. Command:
```sh
python3 -u cusp245_exact.py > cusp245_exact.out 2>&1
```
It exited $0$. The code computes the parabolic radical from the root Gram matrix; checks the three cusp labels and saturation; verifies skewness, rank, $N^2$, integrality and the half/squared monodromy; tests every dual generator for discriminant triviality; exhibits the $E_8(2)$ block obstruction for $\exp(N/2)$; and symbolically verifies every Hodge-orbit identity above. The output ends with
```text
Omega and v are linearly independent: PASS
nilpotent orbit: Omega(z)^2=0, Omega(z).conjugate(Omega(z))=4+32 Im(z): PASS
ALL EXACT ASSERTIONS PASSED
```

The independent `weight_245_check.py` also ran with $26$ checks and no failures. That separate check uses the simpler basis of the same 245 plane,
$$
\eta_0=e_2-e_4,\qquad
\nu_0=2(e_0+e_1)+(e_6-e_{14})+(e_7-e_{15}),
$$
and verifies full-K3 commutation, root/H polarization, half-generator block mixing, and the nonzero $\operatorname{Gr}_2^W$ argument in coordinates. It is a cross-check, not an additional geometric input.

## 6. What this does not decide

This resolves the single compatible-marking condition positively for the corrected common root $\delta$, including exact normal monodromy, both actions and simultaneous fixed-root specialization. It does not prove or disprove existence of every cusp-245 arc, because one concrete arc is sufficient. It does not revive $w_9$, identify the folded node with a full K3 vector, assert a central $C_9,C_{10},C_{11}$ dictionary, or prove the direct Coble quotient, adapted-SNC, conductor, stable-component and section-ring problems.
