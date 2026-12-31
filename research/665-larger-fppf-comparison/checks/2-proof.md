# The cohomological quadric and its fixed section over an arbitrary base

This note proves only the first reconstruction step; it does not assume or prove the later blow-up, trace-deck, or enhancement-classification claims.

## Hypotheses

Let $B$ be a locally Noetherian $\mathbf C$-scheme. Let $p:X\to B$ be a proper, flat, finitely presented algebraic space with K3 geometric fibres, and let $q:X\to S$ be a finite locally free degree-two cover with deck involution $\iota$. Put $s:S\to B$, and assume $S/B$ is proper, flat and finitely presented with rational-surface geometric fibres. Let $M$ be an invertible sheaf on $S$, put $L=q^*M$, and put $V_n=p_*L^n$. Assume

* $M_b^2=2$ and $K_{S_b}M_b=0$ on every geometric fibre;
* on every geometric fibre, $(X_b,L_b,\iota_b)$ is the resolved singular double cover of a smooth quadric $Q_b\simeq\mathbf P^1\times\mathbf P^1$ occurring in an actual one-node $(4,4)$ presentation, and $L_b$ is the pullback of $\mathcal O_{Q_b}(1,1)$.

These are consequences of the stated actual-one-node hypothesis and the normalized representative $M=L_{h_S}$. Let $E=\operatorname{Fix}(\iota)$. In the application $E/B$ is a smooth proper genus-zero curve, $E\to B$ is faithfully flat, $L|_E$ has a canonical trivialization compatible with $\iota$, and $p_{E*}\mathcal O_E=\mathcal O_B$ universally; these follow by pulling back the branch normalization of $M$ along the ramification isomorphism $E\to C$.

Write $V_n=V_n^+\oplus V_n^-$ for the splitting induced by $(1\pm\iota)/2$. All constructions below commute with arbitrary parameter base change.

## Theorem

The sheaves $V_n$ ($n>0$) are locally free and commute with arbitrary base change, and
$$
\operatorname{rk}V_1^+=\operatorname{rk}V_1^-=2,\qquad
\operatorname{rk}V_2^+=\operatorname{rk}V_2^-=5.
$$
Multiplication $\mu:\operatorname{Sym}^2V_1\to V_2$ has
$$
\mu^+:\operatorname{Sym}^2V_1^+\oplus\operatorname{Sym}^2V_1^-
 \twoheadrightarrow V_2^+,\qquad
\mu^-:V_1^+\otimes V_1^-\hookrightarrow V_2^-,
$$
where $\mu^+$ is surjective with invertible kernel $K$, and $\mu^-$ is locally split injective with invertible cokernel. Both split surjection/injection statements and $K$ commute with arbitrary base change. In particular $\ker\mu=K$, an invariant invertible subbundle.

The resulting zero scheme $Q\subset\mathbf P_B(V_1)$ is a smooth projective relative quadric surface. Evaluation gives a $B$-morphism $m:X\to Q$ which on every geometric fibre is the map supplied by the actual presentation. Moreover the restriction of evaluation to $E$ gives a surjection $V_1\to\mathcal O_B$, hence a section $a:B\to Q$, and $m|_E=a\circ p_E$. The section $a$ is fixed by the involution $\tau$ on $Q$ induced by $\iota$.

## Proof

**1. Fibre cohomology.** Let $c_b:X_b\to W_b$ be the $A_1$ resolution in the actual presentation and $\pi_b:W_b\to Q_b$ the singular double cover. We have $Rc_{b*}\mathcal O=\mathcal O$ (the direct-image assertion follows from normality, and the higher direct images vanish for the resolution of a rational double point), and
$$
\pi_{b*}\mathcal O_{W_b}=\mathcal O_{Q_b}\oplus\mathcal O_{Q_b}(-2,-2).
$$
The projection formula therefore identifies, for $n>0$,
$$
H^i(X_b,L_b^n)=H^i(Q_b,\mathcal O(n,n))
 \oplus H^i(Q_b,\mathcal O(n-2,n-2)).
$$
Kunneth gives vanishing for $i>0$ and dimension $2n^2+2$ for $i=0$. Since this holds on every geometric fibre, proper flat cohomology and base change for algebraic spaces makes $V_n$ a vector bundle of rank $2n^2+2$, universally base-changing. Its $\iota$-eigensheaves are direct summands and have the same properties.

Because $q$ is finite locally free, trace splitting gives $\mathcal O_S$ as a direct summand of $q_*\mathcal O_X$; the projection formula then makes $H^i(S_b,M_b^n)$ a direct summand of $H^i(X_b,L_b^n)$. It therefore vanishes for $i>0$. Riemann--Roch on the rational surface $S_b$ gives
$$
h^0(S_b,M_b^n)=1+{1\over2}(n^2M_b^2-nM_bK_{S_b})=1+n^2.
$$
Descending $\iota$-invariant sections through the affine cover identifies $V_n^+$ with $s_*M^n$, so $\operatorname{rk}V_n^+=1+n^2$. Subtracting from $\operatorname{rk}V_n=2+2n^2$ gives $\operatorname{rk}V_n^-=1+n^2$ as well.

**2. The multiplication map on one presented fibre.** Choose coordinates on $Q_b$ so that the linear system has basis $a,b,c,d$, with relation $ad=bc$ in the section algebra of $Q_b$, and with $\iota$-eigenvalues $+,-,-,+$, respectively. This is the standard eigenbasis for the Coble lift on the $(1,1)$-system. Then
$$
V_{1,b}^+=\langle a,d\rangle,\qquad V_{1,b}^-=\langle b,c\rangle.
$$
By part 1, $V_{2,b}^+$ has dimension five. The five products
$$a^2,\ ad=bc,\ d^2,\ b^2,\ c^2$$
are linearly independent in $H^0(Q_b,\mathcal O(2,2))$, are $+$-eigensections, and hence form a basis of $V_{2,b}^+$. Thus $\mu_b^+$ is surjective and its kernel is exactly $\langle ad-bc\rangle$. On the minus parts, the products $ab,ac,db,dc$ are linearly independent in $H^0(Q_b,\mathcal O(2,2))$; hence $\mu_b^-$ is injective. Its image has dimension four in the five-dimensional $V_{2,b}^-$.

**3. Nakayama with the correct block sizes.** Locally on $B$, $\mu^+$ is a map from a rank-six to a rank-five free module and is surjective modulo the maximal ideal. Nakayama makes it surjective on the stalk, hence in a neighbourhood. A surjection of vector bundles locally splits, so its kernel $K$ is a line bundle and its formation commutes with base change.

For $\mu^-$, trivialize the rank-four source and rank-five target locally. Fibre injectivity says that at every local point some $4\times4$ minor is nonzero in the residue field. That minor is a unit on the local ring, so it remains invertible in a neighbourhood. Thus $\mu^-$ has a local left inverse, its cokernel is locally free of rank one, and it too commutes with arbitrary base change. This argument does not infer base change from an unsplit fibrewise rank assertion. Since $\mu$ respects the eigenspace decomposition, its full kernel is the invariant line $K$.

**4. The relative quadric and the map.** After trivializing $K$ locally, its inclusion cuts out one section of $\mathcal O(2)$ on $\mathbf P_B(V_1)$ (with the evident twist if $K$ is nontrivial). Its value on every geometric fibre is $ad-bc$, a nonzero nondegenerate quadratic form. Therefore the zero scheme is a relative effective Cartier divisor, flat over $B$, and its fibres are smooth quadric surfaces. Flatness plus fibrewise smoothness gives smoothness of $Q/B$.

Base-point freeness holds on every geometric fibre because $m_b$ is the complete-system map in the actual presentation. Nakayama therefore makes $p^*V_1\to L$ surjective, defining $m:X\to\mathbf P_B(V_1)$ with $m^*\mathcal O(1)=L$. The relation in $K$ maps to zero in $V_2$; after pullback to $X$ its image in $L^2$ is consequently zero. Thus $m$ factors scheme-theoretically through $Q$. On each geometric fibre this is precisely the actual resolved singular-double-cover map.

**5. The fixed section.** Adjunction to the normalized trivialization $L|_E\simeq\mathcal O_E$ and to $p_{E*}\mathcal O_E=\mathcal O_B$ gives $r:V_1\to\mathcal O_B$. It is surjective: on every geometric fibre, base-point freeness along $E_b$ makes $r_b$ a nonzero map to the one-dimensional $H^0(E_b,\mathcal O)$, and Nakayama applies. Its pullback to $E$ is evaluation. Thus the quotient-line convention for projective bundles gives a section $a:B\to\mathbf P_B(V_1)$ with $m|_E=a p_E$.

The pullback of the ideal of $Q$ by $a p_E$ vanishes because this map factors through $m$. Since $p_E:E\to B$ is faithfully flat, the pullback of that ideal by $a$ already vanishes, so $a(B)\subset Q$ scheme-theoretically. Finally the trivialization of $L|_E$ is compatible with the $\iota$-action (which is trivial on $E$ and on the pullback line there), so $r$ is $\iota$-equivariant. Hence $\tau a=a$. All inputs were normalized line bundles, section modules, idempotent splittings, evaluation and multiplication, so the stated base-change and isomorphism functoriality follows.

## Consequence for the next step

If $J$ is the ideal of $a(B)$ in $Q$, the equality $m|_E=a p_E$ gives an inclusion of the image of $m^*J\to\mathcal O_X$ in $\mathcal O_X(-E)$ as sheaves, not merely on fibres. Proving that this inclusion is equality is the separate local blow-up calculation; it is not used in the theorem above.
