# Marked curves in the resolved and contracted Coble models

## Result and scope

This note proves two independent statements and does **not** use them as a substitute for the marked cusp-245 Coble construction.

1. In the actual Picard-general non-unigonal degree-two Coble model, contraction of the anti-bicanonical $(-4)$-curve does not preserve the abstract ramification curve. If $W$ is the resolved curve and $\bar W$ its image, then $W$ is smooth of genus $4$, while $\bar W$ is irreducible with one ordinary node, geometric genus $4$, and arithmetic genus $5$. More precisely, the reduced curve $W+C$ has arithmetic genus $5$ and its Deligne--Mumford stabilization is $\bar W$. Thus the surface contraction and the marked-curve stabilization are the same operation on $W+C$.
2. In a regular single-rectangle half-divisor model at cusp 245, the Enriques conductor is a four-pointed $\mathbf P^1$, hence is already stable as a pointed curve. Its normalization gluing must respect the four $A_1$ points. A model which contracts this conductor while claiming to retain AEGS's four-point Enriques modulus is inconsistent. After putting three branch points at $0,1,\infty$, the fourth coordinate $\lambda$ and the Legendre formula give the modulus exactly.

The first assertion refutes only the naive identification of the two *underlying marked curves*. It does not decide whether the two abstract compactified moduli spaces are isomorphic. The second assertion uses the Enriques involution, not the unconstructed direct Coble involution.

All varieties below are over $\mathbf C$.

## 1. The realized one-node model

Use the non-unigonal model
\[
Y=\mathbf P^1\times\mathbf P^1,\qquad \tau(x,y)=(-x,-y),\qquad
X^\sharp=(z^2=f),\qquad
\iota_{\rm Co}(x,y,z)=(-x,-y,-z).
\]
The del Pezzo deck involution changes only the sign of $z$. On the Picard-general one-node locus, resolution of the unique $A_1$ point and the two commuting involutions gives
\[
\mu:S\longrightarrow Z,
\]
where $S$ is the smooth rational Coble resolution, $C\subset S$ is the unique anti-bicanonical curve, and $Z$ has a $\frac14(1,1)$ singularity at $q=\mu(C)$. Write $W$ for the divisorial ramification of the descended del Pezzo involution and $\bar W=\mu_*W$. The established degree-two numerics are
\[
C\simeq\mathbf P^1,\qquad C^2=-4,\qquad W^2=7,\qquad W\cdot C=2,
\]
and $C+W$ is simple normal crossing on this general locus. In particular $W$ is smooth, irreducible of genus $4$, and meets $C$ transversely at two distinct points. The two surface pairs under comparison are
\[
(S,\tfrac12C+\epsilon W),\qquad (Z,\epsilon\bar W),
\]
with log volumes $7\epsilon^2$ and $8\epsilon^2$, respectively. No equality of these moduli functors is assumed here.

There is an explicit nonempty one-node family. In the central affine chart take
\[
\begin{aligned}
f_0={}&29x^4y^4+23x^4y^2+19x^4+17x^3y^3+13x^3y\\
&+11x^2y^4+7x^2y^2+x^2+5xy^3+xy+3y^4+2y^2 .
\end{aligned}
\]
Its monomial exponents have even sum, its constant term is zero, and its quadratic part is $x^2+xy+2y^2$, of discriminant $-7$. The script `verify_curves.py` computes the singular-locus Gröbner basis $(x,y)$ on this chart and $(1)$ on each of the other three standard affine charts. Thus the explicit curve has exactly one singularity, an ordinary node at the $\tau$-fixed origin. This computation is evidence for existence of the local model only; Picard-generality is a hypothesis of the global theorem, not something inferred from this polynomial.

## 2. The local curve on the quarter quotient is a node

The following calculation is elementary but essential: arithmetic genus cannot be computed here by pretending that $\bar W$ is Cartier on $Z$.

### Lemma 2.1 (the completed local ring)

Let $A=\mathbf C[[u,v]]^{\mu_4}$, where $\zeta\cdot(u,v)=(\zeta u,\zeta v)$ and $\zeta^4=1$. Let $R$ be the reduced image of the union of the coordinate axes under $\operatorname{Spec}A'\to\operatorname{Spec}A$, with $A'=\mathbf C[[u,v]]$, and put
\[
J=A\cap uvA'.
\]
Then
\[
A/J\;\cong\;\mathbf C[[a,b]]/(ab).
\]
Consequently $R$ has an ordinary node at the image of the origin, with delta invariant one.

### Proof

The scheme-theoretic image of the axes has local ring $A/J$. The invariant monomials are precisely $u^mv^n$ with $m+n\equiv0\pmod4$. Modulo $J$, every term with $mn>0$ vanishes. Every remaining invariant term is a power of $u^4$ or of $v^4$. Setting $a=u^4$ and $b=v^4$ therefore gives a surjection
\[
\phi:\mathbf C[[a,b]]/(ab)\longrightarrow A/J.
\]
It is well defined because $ab=u^4v^4\in J$. To prove injectivity, write a representative of an element of the source as
\[
F(a,b)=c+F_1(a)+F_2(b),
\]
where $F_1,F_2$ have zero constant terms. If $\phi(F)=0$, then $c+F_1(u^4)+F_2(v^4)$ belongs to $uvA'$. It has no monomial divisible by $uv$, so all its coefficients vanish. Hence $F=0$. The displayed isomorphism is proved.

The normalization of $\mathbf C[[a,b]]/(ab)$ is $\mathbf C[[a]]\times\mathbf C[[b]]$, and the quotient of the normalization by the original local ring has length one. This is exactly an ordinary node. $\square$

### Remark 2.2 (the actual ideal)

In the degree-four Veronese generators
\[
u^4,\quad u^3v,\quad u^2v^2,\quad uv^3,\quad v^4
\]
of $A$, the ideal $J$ is generated by the three mixed generators. Eliminating them imposes $ab=0$, not the two independent equations $a=b=0$. This distinction is what makes the image a curve with a node rather than a regular surface point or a cusp.

## 3. Global normalization and stabilization

### Theorem 3.1 (resolved versus contracted ramification curves)

In the setting of Section 1:

1. $\bar W$ is irreducible and has no singularity other than an ordinary node at $q$.
2. $\mu|_W:W\to\bar W$ is the normalization. It separates the two points $W\cap C$ to the two branches at $q$.
3. The geometric genus of $\bar W$ is $4$ and its arithmetic genus is $5$.
4. The reduced curve $W+C$ has arithmetic genus $5$. Its only non-stable component is $C$, which is rational and meets the rest of the curve at two points. Contracting $C$ gives $\bar W$, and this is the Deligne--Mumford stabilization of $W+C$.
5. Both $\bar W$ and $W+C$ have arithmetic genus $5$, equal to the genus of the ramification curves on the nearby smooth Enriques fibres. The isolated curve $W$, in contrast, lies in $\mathcal M_4$ and is not isomorphic to $\bar W\in\overline{\mathcal M}_5$.

### Proof

The map $\mu$ is an isomorphism off $C$. Thus $\bar W$ is smooth away from $q$ and is irreducible because $W$ is irreducible. Locally at $q$, the established quarter-singularity model identifies $\bar W$ with the image of the two coordinate axes. Lemma 2.1 proves that this point is an ordinary node.

Since $W$ is not contained in the $\mu$-exceptional curve, $\mu|_W$ is projective with finite fibres, hence finite. It is birational onto $\bar W$, and $W$ is normal. It is therefore the normalization, by uniqueness of normalization. This proves (1)--(2).

For a reduced curve $R$ with normalization $\nu:\widetilde R\to R$, the finite exact sequence
\[
0\to\mathcal O_R\to\nu_*\mathcal O_{\widetilde R}\to Q\to0
\]
gives $p_a(R)=g(\widetilde R)+\operatorname{length}Q$. Here there is only one singular point, of delta invariant one, so
\[
p_a(\bar W)=4+1=5.
\]
This proves (3) without applying Cartier adjunction at a non-Cartier divisor.

Next, $W+C$ is connected and nodal, with two vertices of genera $4$ and $0$ and two distinct edges joining them. The arithmetic genus computed from its structure sheaf, equivalently from its dual graph, is
\[
4+0+2-2+1=5.
\]
The $\mathbf P^1$ component $C$ has valency two. Deligne--Mumford stabilization contracts precisely such a component. Contraction turns the two edges into a self-loop at the genus-four normalization vertex; geometrically this is exactly $\mu:S\to Z$ on $W+C$, and its result is $\bar W$. Its unique component after stabilization has normalization genus $4\geq2$, so there are no remaining unstable rational components. This proves (4).

For (5), take the explicit smoothing pencil $f_t=f_0+t$, or any general invariant transverse pencil of the same model. For general $t\ne0$, the branch curve $B_t$ is a smooth $(4,4)$ curve, so its genus is $(4-1)^2=9$. On the K3 double cover the fixed curve of the del Pezzo deck map is isomorphic to $B_t$. The Coble involution is fixed-point free on $X_t$, so its restriction gives an étale degree-two map from that genus-$9$ curve to the downstairs ramification curve $W_t$. Riemann--Hurwitz gives
\[
2\cdot9-2=2(2g(W_t)-2),
\]
hence $g(W_t)=5$. Comparison with (3)--(4) proves the last statement. $\square$

### Corollary 3.2 (the exact comparison, and what it does not imply)

An isomorphism of compactification charts cannot be justified by saying that $\mu$ identifies $W$ with $\bar W$ as abstract stable curves: their genera and singularity types differ. The correct statement is
\[
\operatorname{Stab}(W+C)=\bar W,\qquad (\bar W)^\nu=W.
\]
Equivalently, the necessary discrepancy correction on the surface has a visible curve counterpart: the coefficient correction $\epsilon C/2$ is not redundant, and the bridge $C$ is essential before forgetting the resolved geometry.

This corollary does not prove that the normalizations $Y_{\rm con}$ and $Y_{\rm res}$ are non-isomorphic. A morphism between different surface-pair functors can legitimately replace a curve by its image. Deciding the global compactification comparison still requires a family-level argument.

## 4. The marked Type II conductor at cusp 245

Now make the separate regular half-divisor hypothesis used in the accepted single-rectangle computation. Let
\[
X_0=V_1\cup_E V_2
\]
be the cusp-245 Type II central fibre, and let $\sigma=\iota_{\rm En}$ preserve both components, act on $E$ by an elliptic involution with exactly four fixed points, and have no other fixed points. Let $Z_0=X_0/\sigma$ and let $W_i=V_i/\sigma$. The normalization of $Z_0$ is $W_1\sqcup W_2$, and its common reduced conductor is denoted by $D$. These are exactly the hypotheses of AEGS Proposition 4.8 in the single-rectangle case; no direct Coble involution is introduced.

### Theorem 4.1 (stable marked conductor and its gluing)

1. Each normalized conductor $D_i\subset W_i$ is a smooth rational curve with four distinguished $A_1$ points. The quotient gluing identifies these as four-pointed curves:
\[
(D_1,p^1_1,\dots,p^1_4)\xrightarrow{\sim}(D_2,p^2_1,\dots,p^2_4).
\]
After choosing an ordering, there is no remaining $\mathbf{PGL}_2$ freedom; without an ordering, the residual freedom is only the finite subgroup preserving the unordered four-point set.
2. $(D_i;p^i_1,\dots,p^i_4)$ is stable in $\mathcal M_{0,4}$ and its Deligne--Mumford pointed stabilization is the identity. Thus any comparison implemented by marked-curve stabilization restricts to the identity on it. A proposed retained four-point conductor cannot instead be a point or have coalesced distinguished points.
3. Choose coordinates sending three branch points to $0,1,\infty$, and let the fourth be $\lambda\notin\{0,1,\infty\}$. The original elliptic double curve is the smooth projective model of
\[
E_\lambda:\quad y^2=x(x-1)(x-\lambda),
\]
and
\[
j(E_\lambda)=\frac{256(\lambda^2-\lambda+1)^3}{\lambda^2(\lambda-1)^2}.
\]
The ordered coordinate $\lambda$ depends on the chosen model; the displayed double cover and its unordered four branch points are intrinsic.

### Proof

Let $q_i:E\to D_i$ be the restriction of the degree-two quotient on a normalized component. Riemann--Hurwitz reads
\[
0=2g(E)-2=2(2g(D_i)-2)+4,
\]
so $D_i\simeq\mathbf P^1$, and the four branch points are the images of the fixed points. AEGS's local model $\{xz=0\}/(x,y,z)\mapsto(-x,-y,-z)$ shows that each is an $A_1$ point of $W_i$ lying on $D_i$. The original gluing on $X_0$ commutes with $\sigma$, so it descends to an isomorphism $D_1\to D_2$ carrying the four singularities to one another.

A smooth rational curve component is pointed-stable when it carries at least three distinct marked/nodal points. Here there are four, so the pointed curve is already stable and no rational bridge can be stabilized away. Once three marked points are fixed as $0,1,\infty$, an automorphism preserving the ordered marks is the identity. This proves (1)--(2), including the finite-group statement in the unordered case.

The double cover of $D_i$ branched at the four marked points is precisely $E$. The birational map $(x,y)\mapsto x$ identifies its Legendre model as stated. For the model in the conventional Weierstrass coefficients, one has
\[
b_2=-4(1+\lambda),\quad b_4=2\lambda,\quad b_6=0,\quad b_8=-\lambda^2,
\]
so
\[
c_4=b_2^2-24b_4=16(\lambda^2-\lambda+1),
\qquad
\Delta=16\lambda^2(\lambda-1)^2.
\]
Thus $j=c_4^3/\Delta$ gives the displayed formula. $\square$

### Corollary 4.2 (a necessary retained-conductor condition)

Suppose a proposed stable output at cusp 245 uses AEGS Theorem 5.9's four-point alternative to recover the Enriques modulus. On a normalized retained component its conductor cannot have been collapsed to a point, and its four $A_1$ points cannot have been coalesced. If the output has instead a smooth elliptic double curve, that belongs to the other alternative and cannot silently be substituted for the single-rectangle four-point model. The stable four-point gluing is not a nonzero elliptic translation and not a two-isogeny.

In particular, a conductor computation for a discarded precontraction component is not by itself a computation of the retained stable conductor. One must prove that the relevant normalized component survives and exhibit the image of its four marked points.

## 5. Exact residual statement

The two theorems above settle the marked-curve part of the resolved/contracted comparison and the pointed-stability condition on the already accepted Enriques conductor. They do **not** supply:

* an actual cusp-245 algebraic marked Coble degeneration or its effective $\alpha_{10}$ curve;
* a regular $w_{\alpha_{10}}\iota_{\rm En}$ action, its fixed curve, or a direct Coble dlt quotient;
* the component- and polarization-dependent normalized stable contraction at 245, a numerical fourth branch-point coordinate for a chosen realization, or the retained component identification;
* a global morphism in either direction between $Y_{\rm res}$ and $Y_{\rm con}$;
* Type III realization, exhaustion, or the direct Coble component classification.

The local $\frac14(1,1)$ calculation above belongs to the realized one-node degree-two model. It is not asserted to be the missing cusp-245 chart.

## Verification record and primary inputs

Run `python3 verify_curves.py`; its output is saved in `verify_curves.out`. It checks the explicit four-chart singular locus, the nondegenerate node, both genus-$5$ graph computations, and the Legendre $j$-formula at $\lambda=2$ (where it gives $1728$).

The geometric hypotheses and numerical inputs were read at revision `7852c8a64cc4ad1b0e47f932e1ef6fc33c1a6122` in:

* `writing/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md`, `lem:node-condition`, `prop:local-quarter`, and `ex:one-node-branch-curve`;
* `writing/coble/heegner-report/coble-heegner-research-report/the-resolved-surface-and-the-stable-divisor.md`, `prop:ramification-numerics` and `sec-canonical-contraction`;
* `writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md`, `prop:coble-nodal-ksba-specialization`, `prop:coble-two-pair-log-volumes`, and `qst:coble-resolved-contracted-ksba-comparison`;
* `writing/coble/coble-moduli/coble-surface-structure-and-classification.md`, `prop:coble-degree-two-branch-geometry`, which independently records the smooth genus-$4$ resolved curve and the arithmetic-genus-$5$ image with a double point;
* AEGS25, Proposition 4.8, Corollary 4.9, and Theorem 5.9, for the actual fixed-point quotient, stable contraction, and two modulus-recovery alternatives.
