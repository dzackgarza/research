# Relative log canonical rings for a direct Coble dlt model

## Theorem (all positive degrees of a Veronese)

Work over **C**. Let $B$ be a smooth curve and let $f\colon V\to B$ be a flat projective morphism from a normal variety. Let $\Delta$ be an effective $\mathbf Q$-divisor such that $(V,\Delta)$ is klt. Put
$$D=K_{V/B}+\Delta,$$
and assume that $D$ is $\mathbf Q$-Cartier, $f$-nef and $f$-big. Choose a positive integer $r$ for which $rD$ is Cartier, and set $\mathcal L=\mathcal O_V(2rD)$. Assume also that every closed fibre is reduced and geometrically connected and that $f_*\mathcal O_V=\mathcal O_B$. Then:

1. For every $m>0$ and $i>0$,
   $$R^if_*(\mathcal L^{\otimes m})=0.$$
2. For every morphism $B'\to B$, with primes denoting base change, and every $m>0$,
   $$f_*(\mathcal L^{\otimes m})\otimes_{\mathcal O_B}\mathcal O_{B'}
   \xrightarrow{\sim}f'_*(\mathcal L'^{\otimes m}),$$
   and these sheaves are locally free on $B$. Consequently
   $$\left(\bigoplus_{m\ge0}f_*(\mathcal L^{\otimes m})\right)\otimes_{\mathcal O_B}\mathcal O_{B'}
   \cong \bigoplus_{m\ge0}f'_*(\mathcal L'^{\otimes m}).$$
3. The graded algebra in (2) is finitely generated over $\mathcal O_B$, and $\mathcal L^{\otimes a}$ is $f$-generated for every $a\gg0$. Its relative Proj is flat over $B$ and commutes with arbitrary base change. In particular, at a closed point $b\in B$,
   $$\left(\operatorname{Proj}_B\bigoplus_{m\ge0}f_*(\mathcal L^{\otimes m})\right)_b
   =\operatorname{Proj}\bigoplus_{m\ge0}H^0(V_b,\mathcal L_b^{\otimes m}).$$
4. The restriction $\mathcal L_b$ is semiample. After replacing $\mathcal L$ by a sufficiently high power, let $\phi$ be the morphism associated with its relative base-point-free linear system and take its Stein factorization. A complete curve $\Gamma$ in a fibre is contracted by $\phi$ if and only if $D\cdot\Gamma=0$. This criterion applies componentwise to the central fibre and does not require $D_b$ itself to be big.

### Proof

Since $B$ is a smooth curve, replacing $K_V$ by $K_{V/B}$ changes no intersection with a fibre and no relative nefness or bigness. For the Cartier divisor $L_m=2rmD$, the exact identity of $\mathbf Q$-Cartier divisors is
$$L_m-(K_V+\Delta)=(2rm-1)D-f^*K_B.$$
The coefficient $2rm-1$ is positive for every $m\ge1$, because $r,m\ge1$. A divisor pulled back from $B$ is numerically trivial over $B$, so this difference is $f$-nef and $f$-big. Fujino's hypothesis requires $L_m$ to be Cartier and the difference to be nef and log big; the difference need not itself be integral Cartier.

For a klt pair the only slc stratum is $V$ itself: there are no lc centres. Hence `$f$-big' is precisely `$f$-nef and log big' in Fujino's Definition 2.7. Fujino, *Fundamental theorems for semi log canonical pairs*, Theorem 1.10, therefore gives (1). No vanishing on a singular central fibre is assumed here.

The sheaves $f_*(\mathcal L^{\otimes m})$ are coherent because $f$ is proper. They are torsion-free: for a local nonzero divisor $a$ on $B$, flatness of $f$ and of $\mathcal L^{\otimes m}$ makes multiplication by $a$ injective on the line bundle, hence on its sections. Since $B$ is a smooth curve, every such direct image is locally free. By Stacks Lemma 36.30.4, $K_m=Rf_*(\mathcal L^{\otimes m})$ is a perfect complex whose formation commutes with arbitrary base change. Its higher cohomology vanishes by (1), and its only remaining cohomology sheaf $H^0(K_m)$ is locally free over the Dedekind base, so $K_m$ is represented by that sheaf in degree zero. Taking degree-zero cohomology after base change proves (2) for every $m>0$; it does not require the central fibre to be klt. Degree zero uses the fibre hypothesis: $H^0(V_b,\mathcal O_{V_b})=\mathbf C$ at every closed point, so $\phi^0(b)$ is surjective for $\mathcal O_V$. Ordinary cohomology and base change therefore gives its degree-zero comparison after arbitrary base change as well. The ring is consequently formed from sheaves all of whose homogeneous pieces are flat and commute with base change.

For generation, $\mathcal L$ is $f$-nef and
$$a(2rD)-(K_V+\Delta)=(2ra-1)D-f^*K_B
\ \equiv_B\ (2ra-1)D$$
is $f$-nef and log big for every real $a>1/(2r)$ (in particular for $a=1$), again because the pair is klt. Fujino's Theorem 1.16 gives relative generation of $\mathcal L^{\otimes a}$ for every sufficiently large integer $a$. Semiample section rings are finitely generated: after replacing $\mathcal L$ by a generated power, the Stein factorization $V\to Z\to Y$ of its projective morphism has $\mathcal L=\phi^*M$ with $M$ ample on $Z$, and all higher twists with summands $\mathcal L^{\otimes j}$ are coherent $M$-modules. This also proves the corresponding statement over a fibre, since base-point freeness restricts to fibres. All homogeneous pieces of the algebra are $\mathcal O_B$-flat, so the degree-zero charts of its relative Proj are flat; relative Proj and flat graded tensor products commute with base change. This proves (3).

Finally, after the replacement in (4), $\mathcal L$ is a positive integral multiple of $2rD$ and $\mathcal L=\phi^*M$ with $M$ ample on the Stein factor image. If a fibre curve $\Gamma$ is contracted, then $\deg(\mathcal L|_\Gamma)=0$, hence $D\cdot\Gamma=0$. Conversely, if $D\cdot\Gamma=0$ and $\phi(\Gamma)$ were a curve, ampleness of $M$ would make $\deg(\mathcal L|_\Gamma)$ strictly positive. Thus (4) follows.

## Direct Coble specialization

Suppose the direct construction has actually produced a flat projective family $\widetilde{\mathcal V}\to B$ and effective divisors $\mathcal C,\mathcal R_{\widetilde{\mathcal V}}$ such that, for $0<\epsilon<1$,
$$\Delta=\frac{1+\epsilon}{2}\mathcal C+\epsilon\mathcal R_{\widetilde{\mathcal V}}$$
has $(V,\Delta)$ klt, every closed fibre is reduced and geometrically connected, $f_*\mathcal O_V=\mathcal O_B$, and $D=K_{V/B}+\Delta$ is relatively big and nef. Then the theorem applies verbatim. It supplies finite generation, arbitrary base change and the central section ring for a Veronese of the **prescribed log canonical algebra**. Taking $q=2r$ avoids the unproved degree-one vanishing: for all $m\ge1$, $(2rm-1)D$ is big and nef. This does not select a different model: for every positive integer $q$, the Veronese $S^{(q)}=\bigoplus_m S_{qm}$ has the same relative Proj as $S$. Hence the output is the Proj prescribed in `prob:stable-proj`, not a new moduli problem.

If "dlt over the base" means that $(V,\Delta+V_0)$ is dlt for the reduced central fibre $V_0$, and $\lfloor\Delta\rfloor=0$, then the klt input follows by lowering the coefficient of $V_0$ from $1$ to $0$. The extra condition excludes coefficient-one horizontal components. When $\mathcal C$ is reduced and the marked horizontal divisors are fixed, it holds after choosing $\epsilon>0$ sufficiently small; the bound $\epsilon<1$ alone does not control their multiplicities. No discrepancy decreases. A discrepancy $-1$ for the original dlt pair can occur only over its lc centres, hence over $V_0$; a divisor computing it has positive multiplicity along $V_0$, so its discrepancy strictly increases. All discrepancies for the new pair are $>-1$. Equivalently one may use $(V,\Delta+(1-\delta)V_0)$ for small $\delta>0$ and then let $\delta\to1$ at the level of the discrepancy inequalities.

Flatness of the quotient is not another ad hoc assumption. If $X\to B$ is flat projective with a $\mathbf Z/2$-action, then $V=X/(\mathbf Z/2)$ is projective and flat over $B$: the Reynolds projector realizes $\mathcal O_V$ as a direct summand of the base-flat sheaf $\mathcal O_X$ locally on the quotient, and invariants commute with base change in characteristic zero. If, in addition, the finite-cover setup below gives $q^*(K_V+\Delta)=K_X+\epsilon P$ with $(X,\epsilon P)$ klt, Kollár–Mori Proposition 5.20 gives that $(V,\Delta)$ is klt. Reducedness and connectedness of the quotient fibres are the only fibre-structure inputs still to be checked; they are not inferred from lattice data.

### Branch-corrected positivity on a double quotient

The following calculation makes the big-nef input explicit. Let $q\colon X\to V$ be a finite degree-two map of normal varieties, with reduced ramification divisor $E$ and branch divisor $C$, so $q^*C=2E$. Suppose that $P$ is a $q$-invariant divisor on $X$ and $P=q^*P_V$. Define $W=P_V-C/2$. Since $q^*K_V=K_X-E$ and $q^*W=P-E$, direct expansion gives
$$q^*\left(K_V+\frac{1+\epsilon}{2}C+\epsilon W\right)=K_X+\epsilon P.$$
Finite surjective pullback detects nefness and bigness. Consequently, on such a family the prescribed direct divisor is relatively big and nef exactly when its upstairs counterpart $K_{X/B}+\epsilon P$ is; in the K-trivial case, big-nefness of $P$ suffices.

For a nodal A1-resolution satisfying $E^2=-2$, $R\cdot E=2$ and $R^2=14$, put $P=R+E$, with $R=q^*W$. The definitions imply
$$P\cdot E=0,\qquad P^2=16,\qquad W^2=7.$$
Moreover $P^2=(q^*P_V)^2=2P_V^2$ and $q^*C=2E$ give $P_V^2=8$, $C^2=-4$ and $P_V\cdot C=0$, so $(P_V-C/2)^2=7$ independently. This is a polarization and intersection consistency check only; verifying the three input intersections in a geometric model, let alone its cusp marking, is a separate task.

The $1/2$ in $(1+\epsilon)/2$ is essential. For an Enriques half-divisor model AEGS Proposition 4.8 uses finite fixed locus to obtain $K_{\mathcal Z}\equiv0$, and Corollary 4.9 uses the ring of $\mathcal R_{\mathcal Z}$. A direct Coble involution has divisorial fixed locus, so that numerical-triviality argument is unavailable and the Enriques ring must not be substituted for the ring above.

## Exact residual for research #669

This theorem does **not** construct the marked cusp-245 Kulikov model, the effective $\alpha_{10}$ curve, or a regular/birational Coble involution. It also does not prove that any supplied quotient is dlt, compute its discrepancies, identify the retained component, or construct its conductor gluing. Those are separate inputs. Until an actual marked dlt family is supplied, the Proj above is only a structural consequence for such a family, not a new marked stable limit.

Even after such a family is supplied, (4) reduces classification of the contraction to explicit restrictions of $D$ to central normalized components. A generic relatively big divisor need not be big on every central stratum; hence this theorem does not claim central log-bigness or infer which component survives. The remaining geometric work is to calculate those restrictions and the induced conductor pushout, and then to prove that the Proj boundary is a stable-pair family with the prescribed generic pair. No resolved-pair/contracted-pair identification follows.

## Primary source used

O. Fujino, *Fundamental theorems for semi log canonical pairs*, Algebraic Geometry 1 (2014), Definitions 2.3 and 2.7 and Theorems 1.10 and 1.16. Retrieved from the author's copy: https://www.math.kyoto-u.ac.jp/~fujino/funda-slc-ag-final.pdf . Theorem 1.10 assumes a Cartier (or allowed Q-Cartier Weil) $D$ with $D-(K_X+\Delta)$ nef and log big over the base; Theorem 1.16 assumes a nef Cartier $D$ and a real $a$ with $aD-(K_X+\Delta)$ nef and log big. These are the statements applied above.

The derived base-change input is The Stacks project, Lemma 36.30.4 (tag 0B91), in Section 36.30: https://stacks.math.columbia.edu/tag/0B91 . For a proper finite-presentation $f$ and a finite-presentation $\mathcal O_X$-module flat over the base, it gives a perfect $Rf_*\mathcal G$ commuting with arbitrary base change. This is the exact statement used above; $f$ need not be flat for part (2) of that lemma, although flatness of $f$ is separately used to make the direct images torsion-free and to discuss the fibres.

The exact quotient and intersection computations in the note are independently reproduced by `verify_section_ring.py`; its successful output is `verify_section_ring.out`. Those computations are evidence for the displayed algebra only, not a proof of the existence of a marked model.


## Corrections incorporated in the merge review

The earlier exact equality omitted the pullback of the base canonical divisor and incorrectly called its difference integral Cartier. The corrected relative equality above proves the same vanishing and generation assertions on every smooth base curve. The earlier dlt-to-klt explanation also omitted the absence of coefficient-one horizontal boundary: on a smooth product, a horizontal divisor with coefficient one stays non-klt after the central fibre is removed. The theorem already assumes klt; the corrected sufficient condition explains when the geometric application supplies it. The volume calculation now pulls back the downstairs divisor $P_V$, with $P=q^*P_V$.
