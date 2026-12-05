# Research #665: external-source audit and two load-bearing lemmas

**Scope.** Starting revision `ee6dc73b6a73017c2f1110c74f0003711ca9b434`, unit `research-665-larger-fppf-comparison`. This note checks every external Stacks/SGA/Huybrechts citation used in leads 7405570196, 7403146748, 7411070710 and 7412221056. It also proves the cohomology/base-change step, the framed-fibre and arrow-lift formulas, and the clopen-section statement. It does **not** by itself reprove the normalized-atlas classification or the geometric fixed-section reconstruction.

Primary sources below are Stacks at `https://stacks.math.columbia.edu/tag/<tag>`, SGA 3 XII.9 at <https://grothendiecksga.com/read/sga3/en/XII-9.html>, and Huybrechts, *Lectures on K3 Surfaces*, ch. 2 at <https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf>.

## 1. Relative cohomology and the equivariant quadric relation

### Lemma 1.1 (perfect complex to vector bundle)

Let $B$ be a locally Noetherian scheme, let $f:X\to B$ be a proper, flat morphism of finite presentation of algebraic spaces, and let $L$ be an invertible $\mathcal O_X$-module. Fix $n$. Suppose that for every geometric point $\bar b$ of $B$,
$$H^i(X_{\bar b},L_{\bar b}^n)=0\quad(i>0),\qquad h^0(X_{\bar b},L_{\bar b}^n)=r$$
with $r$ independent of $\bar b$. Then $f_*L^n$ is locally free of rank $r$ and its formation commutes with arbitrary base change.

**Proof.** Stacks `0CTM` (Lemma 75.25.4(1)) applies: $f$ is proper of finite presentation and flat, and $L^n$ is perfect. Thus $K=Rf_*L^n$ is perfect and commutes with arbitrary base change. Its cohomology is bounded and coherent. At a geometric point $\bar b$, the base-change formula identifies $K\otimes_B^{\mathbf L}\kappa(\bar b)$ with the derived cohomology of $L_{\bar b}^n$, whose cohomology is concentrated in degree zero and has dimension $r$ there.

Work over a Noetherian local ring at $b\in B$. If $H^t(K)$ is a top nonzero cohomology module, then
$$H^t(K)\otimes\kappa(b)=H^t(K\otimes^{\mathbf L}\kappa(b))=0$$
for $t>0$, so derived Nakayama kills all cohomology in positive degrees. Starting instead with a bottom nonzero cohomology module similarly kills all negative-degree cohomology. Hence $K\simeq M[0]$ for a finite module $M$. Perfectness of $K$ and concentration of $M\otimes^{\mathbf L}\kappa(b)$ in degree zero give $\operatorname{Tor}_i(M,\kappa(b))=0$ for $i>0$; consequently $M$ is finite free, of rank $r$ by the geometric-fibre dimension. Finally, because $M$ is flat, arbitrary base change of $K$ is ordinary base change of $M$, proving the last assertion. $\square$

This last derived-Nakayama step is necessary: `0CTM` alone asserts perfectness, not local freeness of $f_*L^n$.

### Corollary 1.2 (the relation is scheme-theoretic)

In the actual one-node $(4,4)$ locus, set $V_n=p_*L^n$. On the presented geometric fibres, the cohomology calculation gives $H^i(X_{\bar b},L_{\bar b}^n)=0$ for $i>0$ and $h^0=2n^2+2$ for $n>0$. Therefore every $V_n$ is a vector bundle commuting with arbitrary base change. Since $2$ is invertible, the idempotents $(1\pm\iota)/2$ split each $V_n$ into direct summands, also locally free and base-change compatible. The stated fibre calculations give
$$\operatorname{rk}V_1^+=\operatorname{rk}V_1^-=2,\qquad
\operatorname{rk}V_2^+=\operatorname{rk}V_2^-=5.$$

Let $\mu:\operatorname{Sym}^2V_1\to V_2$ be multiplication. Its source has ranks $6$ and $4$ in the $+$ and $-$ summands. If on each geometric fibre $\mu^+$ has rank $5$ and $\mu^-$ has rank $4$, Nakayama and local maximal-minor splittings imply:
* $\mu^+$ is surjective, with locally free rank-one kernel $K$;
* $\mu^-$ is locally split injective, with locally free rank-one cokernel;
* the kernel, cokernel and these ranks commute with arbitrary base change.

Thus $K\subset\operatorname{Sym}^2V_1$ persists over nonreduced bases. This is stronger than an assertion about the rank of an unsplit $10\times10$ multiplication matrix. The remaining smoothness/nondegeneracy statement for the quadric is a separate geometric input, not supplied by `0CTM`.

## 2. Exact hypotheses of all other cited reconstruction results

### 2.1 Fixed section, blowup and finite double cover

* **`062Y` = Lemma 31.19.9.** The ambient $X\to S$ must be flat and locally of finite presentation. A closed $Z\subset X$ whose fibre at $s$ is Cartier is a relative effective Cartier divisor if either (a) $Z\to X$ is finitely presented and $Z\to S$ is flat, or (b) $Z$ is locally principal. The lemma does not supply fibrewise Cartierness, nondegeneracy or smoothness. In the lead, the explicit principal branch/fixed equations allow part (b); smoothness plus flatness allows part (a).
* **`0H1G` is a section tag; `0FUT` = Lemma 37.17.3.** For a closed immersion $Z\to X$ of schemes smooth over $S$, it says that $\operatorname{Bl}_ZX$ and its exceptional divisor are smooth over $S$. It does not itself state arbitrary parameter-base-change compatibility. That compatibility follows after invoking `0FUE`: étale locally the center is a zero section in affine space; the standard Rees charts are polynomial over $S$, flat and preserved by arbitrary base change. These charts must be included in a complete proof.
* **`085U` = Lemma 71.17.5 (algebraic spaces).** The blowup is final among morphisms for which the inverse image of the center is an effective Cartier divisor. It does not suffice to know an equality only on geometric fibres. The required global ideal identity $J\mathcal O_X=\mathcal O_X(-E)$ is therefore a genuine necessary input; once established, the unique factorization does follow.
* **`0A4X` = Lemma 76.35.1.** For algebraic spaces, proper + locally quasi-finite is equivalent to finite (and there are two other equivalent formulations). It applies directly to $\widehat\pi:X\to\widehat Q$ after fibrewise quasi-finiteness and properness are checked.
* **`039A` is a section tag; Theorem 37.16.1 = `039B`.** Its Noetherian version requires $S,X,Y$ locally Noetherian and a coherent module, with the module flat over $S$ and its fibre flat over $Y_s$. For the structure sheaf and a surjective map, the simplified `039D` also gives $Y/S$ flat. In the lead it is important that $X$ has already become a scheme finite over $\widehat Q$; the scheme citation is not being applied prematurely to an arbitrary algebraic space.
* **`0416` = Lemma 67.46.6.** For algebraic spaces, finite + flat + locally of finite presentation is finite locally free. If the target is locally Noetherian, finite + flat alone suffices. It does not assert the rank; rank two comes separately from a geometric fibre.
* **SGA 3 XII Corollary 9.8.** $G$ must be flat of finite presentation over $S$, acting on a smooth $S$-scheme $X$ of finite presentation. A composition series is required with factors of the listed types; the present case is a finite étale group whose degree is invertible. The conclusion is representability of $X^G$ by a finitely presented closed subscheme smooth over $S$. It applies to the order-two action after $X$ is known to be a scheme. It proves smoothness of the whole fixed subscheme, not just reducedness of its geometric fibres; selecting/calculating the divisorial fixed component remains part of the local cover computation.

### 2.2 Uniqueness of the contracted model

* **`02OC` = Theorem 30.20.5 (formal functions).** It requires a Noetherian ring $A$, an ideal $I$, a proper $f:X\to\operatorname{Spec}A$ and coherent $\mathcal F$. It identifies the $I$-adic completion of $H^p(X,\mathcal F)$ with $\varprojlim H^p(X,\mathcal F/I^n\mathcal F)$. It does not by itself prove $Rc_*\mathcal O=\mathcal O$. The separate exceptional-filtration computation (successive conormal pieces $\mathcal O_{\mathbb P^1}(2n)$, cofinality with the singular-point ideal, and vanishing of their higher cohomology) and normality are essential.
* **`08IR` = Lemma 75.20.4.** In a base-change square of algebraic spaces, $f$ must be quasi-compact and quasi-separated and $X,Y'$ must be Tor-independent over $Y$; then $Rf'_*L(g')^*=Lg^*Rf_*$. In the contraction argument, $X/B$ and $Z/B$ flat imply the claimed Tor-independence of $X$ and $Z_b$ over $Z$: use the derived flat-base-change identities for $Z_b=Z\otimes_B^{\mathbf L}\kappa(b)$ and $X_b=X\otimes_B^{\mathbf L}\kappa(b)$. This justifies **parameter** base change, not arbitrary base change of the target $Z$. Derived Nakayama on the bounded coherent cone remains a separate step.
* **`01PR` is only the section “Ample invertible sheaves”; Proposition 28.27.13 is `01Q3`.** For a quasi-compact scheme $Z$ with invertible $\mathfrak a$, ampleness is equivalent to the canonical map $Z\to\operatorname{Proj}\Gamma_*(Z,\mathfrak a)$ being an open immersion (subject to the equivalent principal-open conditions). It is not literally an assertion that every section-ring Proj map is surjective. Here the missing argument is as follows. Over affine $B$, $Z\to B$ is proper and the Proj target is separated, so the open immersion is proper and has open-and-closed image. More directly, on a standard principal open $D_+(s)$, the section-extension/localization description identifies the map from $Z_s$ to $D_+(s)$; ampleness makes $Z_s$ affine and this map an isomorphism. The principal opens cover the target, so the canonical map is surjective and hence an isomorphism. This supplementation should be written explicitly.

### 2.3 The open-immersion and finite-unramified descent arguments

* **`04ZZ` = Lemma 100.8.4.** For algebraic stacks it identifies monomorphism, full faithfulness, equivalence of the relative diagonal, and an atlas-level monomorphism condition. It does not say that a map is étale or open.
* **`05W5` = Lemma 67.51.2.** It says that an **étale and universally injective** morphism of algebraic spaces is an open immersion. Thus the same-dimension smooth monomorphism argument must first establish étaleness (for example by its unramified/cotangent and local flatness calculation). The two tags then give the open-immersion conclusion; neither tag replaces that calculation.
* **`0245` = Lemma 35.37.1.** An fpqc descent datum is effective if every $V_i\to X_i$ is affine. A finite morphism is affine, so the locally constructed finite choice schemes have effective scheme descent.
* **`02VM` = Lemma 35.23.30.** “Unramified” (and “G-unramified”) is fpqc local on the base. Finiteness is not asserted by this tag: it follows separately by descending the finite quasi-coherent algebra/module in the affine descent datum. Flatness is not being descended and, indeed, is false in the advertised deformation.

These checks support finite-unramified descent once the normalized-atlas formula, its equivariant descent datum, and its claim to exhaust all enhancements are independently established. They do not prove those three atlas inputs.

## 3. Underlying-cover citations: exact statements and the small algebraic checks

* Huybrechts ch. 2, Proposition 3.1 states $H^1(X,M)=0$ for a big and nef line bundle $M$ on a K3 surface over an algebraically closed field. For $M=nH$ with $n>0$, Serre duality gives $H^2(X,nH)=H^0(X,-nH)^\vee=0$ because $H$ is big and nef. Riemann–Roch then gives $h^0=2+n^2H^2/2$. Remark 3.3 itself discusses the mobile/fixed decomposition, not an additional all-degrees vanishing theorem.
* Corollary 3.15(ii) assumes characteristic different from $2,3$ and says that a non-base-point-free big and nef $H$ has $H=mF+\Gamma$, with $F$ smooth elliptic, $\Gamma\simeq\mathbb P^1$, and $m\ge2$. Here $h^0(H)=4$ forces $m=3$. Then $F^2=0$, $\Gamma^2=-2$ and $H^2=4$ yield $F\Gamma=1$ and $H\Gamma=1$. Since $\iota$ preserves the unique fixed curve but cannot fix it pointwise (that curve would be $E$, whereas $HE=0$), $\Gamma\to q(\Gamma)$ has generic degree two. The projection formula for the actual pullback $H=q^*h_S$ makes $H\Gamma$ even, a contradiction. Thus the Saint-Donat alternative is genuinely excluded on the whole complex intrinsic cover locus.
* Remark 3.4 states semiampleness of big and nef classes and that the contracted curves and singularities on the section-ring image are ADE. It supports the $A_1$ identification after the single-null-curve hypothesis; it is not a relative base-change theorem.
* **`00R4` = Lemma 10.128.1 (miracle flatness).** For a local homomorphism of Noetherian local rings, the source must be regular, the target Cohen–Macaulay, and $\dim S=\dim R+\dim S/\mathfrak m_RS$. It is applied on a complex geometric fibre, with $R$ a regular local ring of the smooth quadric and $S$ a Cohen–Macaulay local ring of the normal ADE surface; finiteness gives the fibre dimension zero and the dimension equality. It does not directly give flatness over a nonreduced parameter base. The relative proof instead uses `039A`.

The cone-exclusion parity computation is also correct: from $H=2D+mE$, $HE=0$ and $E^2=-2$ one gets $DE=m$, hence $4=H^2=4D^2+2m^2$. Since $D^2$ is even, the right side is $0$ or $2\pmod8$, never $4$.

## 4. Framed 2-fibres, arrow lifts and stabilizers: complete proof

Stacks `06W7` is Lemma 96.5.2, a representability criterion involving $\operatorname{Mor}_{\mathcal Y}(f(x),y)$. It is **not** the quoted framed-fibre-product computation. The needed result can be proved directly from faithfulness, without that citation.

Let $F:\mathfrak R_2\to\mathcal K_2$ be the forgetful morphism, and let $Y$ be a complex object. Consider the framed fibre whose objects are $(\xi,\alpha)$ with $\xi$ an enhancement and $\alpha:F(\xi)\xrightarrow{\sim}Y$, and whose arrows lie over $\operatorname{id}_{\operatorname{Spec}\mathbb C}$ and are compatible with the frames.

**Lemma 4.1.** If $F$ is faithful, this framed fibre is a setoid: between any two objects there is at most one arrow, and every object has only its identity automorphism. It is therefore equivalent to the discrete groupoid on its set $A(Y)$ of framed isomorphism classes.

**Proof.** An arrow $\theta:(\xi,\alpha)\to(\xi',\alpha')$ satisfies $\alpha'\circ F(\theta)=\alpha$. If $\theta_1,\theta_2$ are two such arrows, then $F(\theta_2^{-1}\theta_1)=\operatorname{id}$, so faithfulness gives $\theta_1=\theta_2$. For an automorphism $\theta$ of $(\xi,\alpha)$, frame compatibility gives $\alpha\circ F(\theta)=\alpha$, hence $F(\theta)=\operatorname{id}_{F(\xi)}$ and $\theta=\operatorname{id}_\xi$. $\square$

For $\xi$ over $Y$ and $\xi'$ over $Y'$, and a specified $\varphi:Y\to Y'$, write $\operatorname{Lift}_\varphi(\xi,\xi')$ for tuple arrows $\theta:\xi\to\xi'$ with $F(\theta)=\varphi$. Transport along $\varphi$ gives $\varphi_*\xi$, an enhancement of $Y'$ well defined up to canonical isomorphism on isomorphism classes.

**Proposition 4.2.** Faithfulness gives
$$\operatorname{Lift}_\varphi(\xi,\xi')\ne\varnothing
\quad\Longleftrightarrow\quad \varphi_*\xi\simeq\xi',$$
and in that case the lift is unique. Consequently, as subsheaves of $\underline{\operatorname{Aut}}_{\mathcal K_2}(Y)$,
$$\underline{\operatorname{Aut}}_{\mathfrak R_2}(\xi)
=\underline{\operatorname{Stab}}_{\underline{\operatorname{Aut}}_{\mathcal K_2}(Y)}(\xi).$$
For two enhancements of a single $Y$, the underlying $\varphi$ conjugates the first label to the second. On a normalized atlas this is exactly conjugation of the monomial label; contraction compatibility follows from the canonical section-ring reconstruction. These are conditions on the **specified** orbit, not a formula involving the total number of enhancements.

The group $\operatorname{Aut}(Y)$ acts on $A(Y)$ by changing the frame, $\alpha\mapsto\varphi\circ\alpha$. At $a=(\xi,\alpha)$ its stabilizer is
$$H_a=\{\alpha\circ F(\theta)\circ\alpha^{-1}\mid \theta\in\operatorname{Aut}(\xi)\},$$
and its orbit has cardinality $[\operatorname{Aut}(Y):H_a]$. Changing frames quotients precisely by this action; ignoring frames identifies exactly these orbits. In particular, “every automorphism lifts at $a$” means $H_a=\operatorname{Aut}(Y)$ and the orbit of $a$ is a singleton. It does **not** imply that $A(Y)$ is a singleton or that $F$ is full at other enhancements.

If the presenting enhancement $\xi_0$ is obtained naturally from the complete linear system and the trace deck of its canonical finite double cover, then every underlying automorphism acts on that linear system, the section ring, the blowup and the trace-zero summand. The trace deck of a finite locally free rank-two algebra, $z\mapsto\operatorname{Tr}(z)-z$, is invariant under every algebra automorphism. Naturality and uniqueness of the contracted section-ring model therefore produce a tuple automorphism over every $\varphi\in\operatorname{Aut}(Y)$; this assignment respects identities and composition by uniqueness. Hence $H_{a_0}=\operatorname{Aut}(Y)$ at the presenting enhancement. A second enhancement with a different second-quotient invariant lies in a different, possibly non-singleton orbit, preserving the accepted non-fullness/nonpresentation phenomenon.

## 5. The canonical section is clopen, with exact logical scope

**Proposition 5.1.** Let $J\to B$ be finite unramified and let $s:B\to J$ be a section. Then $s$ is an open-and-closed immersion. Thus $J$ decomposes as the clopen canonical component $s(B)\simeq B$ and its open-and-closed complement. In particular $s$ is étale (it is an open immersion onto its image), although $J\to B$ need not be flat.

**Proof.** Finiteness implies separatedness. Stacks `024T` (Proposition 41.6.1) says that a section of an unramified morphism is an open immersion and a section of a separated morphism is a closed immersion; hence a section of a separated unramified morphism is open and closed. $\square$

The separated hypothesis is indispensable for the closed assertion. No flatness or surjectivity of $J/B$ is used. If $s$ represents the reconstructed presenting enhancement, this identifies the presented enhancements with a clopen component of the full choice scheme. Over a connected test base, every other component is disjoint from the presented one; it need not be empty. This is fully compatible with a retained but nonpresented enhancement and with a closed nonflat extra component such as $\operatorname{Spec}\mathbb C[t]/(t)\to\operatorname{Spec}\mathbb C[t]$.

Finally, there are two distinct logical statements:

1. **Essential image.** If the canonical reconstruction supplies $s$ for every $Y$ on the actual one-node geometric-fibre locus, every such $Y$ lies in the essential image of $F$, with no fppf-cover descent obstruction. Conversely, any object in the essential image restricts to an enhancement on every geometric fibre and hence lies on that locus (on the locus definition used in `problem.md`). Thus the essential image is exactly the stated locus.
2. **Full fibres.** Clopenness of $s(B)$ does not assert $J=s(B)$, fullness of $F$, connectedness of a full fibre, or essential surjectivity of $\mathcal P\to\mathfrak F_{\mathrm{all}}$. Those stronger assertions are precisely what the accepted additional enhancement rules out.

What remains external to this note is the proof that the normalized finite atlas exhausts every broad enhancement and descends to such a $J_Y$, together with the complete geometric reconstruction of $s$. Those are mathematical inputs, not consequences of any of the source tags above.
