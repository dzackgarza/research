# The restricted stabilizers and normalization {#sec-restricted-stabilizers-normalization}

::: {.lemma #lem:gluing-discriminant-identification title="The gluing identification $\kappa\colon A_{E_{10}(2)}\isoto A_{T_\En}$"}

With $T_\Co = \generators{h}\perp E_{10}(2)$, $T_\En = U\perp E_{10}(2)$, $\delta$ and $H = \generators{(h/2,\delta/2)}$ as in @def:gamma-co-groups, put $S\definedas T_\Co\perp\ZZ\delta$, so that $T_\En = S_H$ and $A_{T_\En} = H^{\perp}/H$ carries the quadratic form induced by $q_S$ (@thm:nikulin-gluing); the map $\kappa$ below is the quotient $A_{E_{10}(2)}\isoto H^{\perp}/H$ and is not the inclusion $\kappa_h$ of that theorem.
Write $A_S = A_{T_\Co}\oplus A_{\ZZ\delta} = \generators{[h/2]}\perp A_{E_{10}(2)}\perp\generators{[\delta/2]}$. Then:

1. $H^{\perp} = \theset{a[h/2] + y + a[\delta/2]\ \mid\ a\in\{0,1\},\ y\in A_{E_{10}(2)}}$ and $[(a,y,a)] = [(0,y,0)]$ for these elements, so that
$$
\kappa\colon A_{E_{10}(2)}\too H^{\perp}/H = A_{T_\En},\qquad y\longmapsto[(0,y,0)],
$$
is a bijection.
2. $\kappa$ is an isometry of quadratic forms: $q_{T_\En}(\kappa(y)) = q_{E_{10}(2)}(y)$ for every $y\in A_{E_{10}(2)}$.
3. $\kappa$ carries the summands $A_{U(2)}$ and $A_{E_8(2)}$ of $A_{E_{10}(2)}$ onto the summands of the same names in $A_{T_\En} = A_{U(2)}\perp A_{E_8(2)}$; hence it conjugates the summand-preserving group $M\definedas\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})\leq\Orth(A_{T_\En},q)$ to the same product in $\Orth(q_{E_{10}(2)})$, which is the group $P$ of @def:congruence-group under the restriction isomorphism $\Orth(q_{T_\Co})\iso\Orth(q_{E_{10}(2)})$ of @lem:coble-discriminant-blocks(3).
4. Let $\varphi\in\Orth(T_\Co)$ fix $[h/2]$, so that $\varphi\oplus\id_{\ZZ\delta}$ preserves $H$ and extends to an isometry $g$ of $T_\En$ with $\restrictionof{g}{T_\Co} = \varphi$ (@thm:automorphism-lifting-criterion). Then
$$
\kappa^{-1}\,\bar\rho_{T_\En}(g)\,\kappa = \restrictionof{\bar\rho_{T_\Co}(\varphi)}{A_{E_{10}(2)}} ;
$$
in particular $g\in\discriminantkernel{T_\En}$ exactly when $\bar\rho_{T_\Co}(\varphi)$ acts trivially on $A_{E_{10}(2)}$, and, since $\bar\rho_{T_\Co}(\varphi)$ fixes $[h/2]$ and $A_{T_\Co} = \generators{[h/2]}\perp A_{E_{10}(2)}$, exactly when $\bar\rho_{T_\Co}(\varphi) = \id$.
:::

::: {.proof}

*The gluing data.* $S$ is even, and $H$ has order $2$ and is isotropic: the element $(h/2,\delta/2)$ has
$$
q_S = q_{T_\Co}(h/2) + q_{\ZZ\delta}(\delta/2) = \tfrac12 - \tfrac12 = 0 \pmod{2\ZZ},
$$
and its pairing with itself is $0$ in $\QQ/\ZZ$ for the same reason. So $A_{T_\En} = H^{\perp}/H$ with $q_{T_\En}$ induced by $\restrictionof{q_S}{H^{\perp}}$ (@thm:nikulin-gluing). On the two generators $q(h/2) = h^2/4 = \tfrac12$ and $q(\delta/2) = \delta^2/4 = -\tfrac12$, so $b(h/2,h/2) = h^2/4 = \tfrac12$ and $b(\delta/2,\delta/2) = \delta^2/4 = -\tfrac12$ in $\QQ/\ZZ$.

*(1)* An element $z = a[h/2] + y + c[\delta/2]$, with $a,c\in\{0,1\}$ and $y\in A_{E_{10}(2)}$, lies in $H^{\perp}$ exactly when
$$
b\bigl(z,(h/2,\delta/2)\bigr) = a\,b(h/2,h/2) + b(y,h/2) + c\,b(\delta/2,\delta/2) = \tfrac{a-c}{2}
$$
vanishes in $\QQ/\ZZ$, that is exactly when $a = c$; the middle term vanishes because $b(A_{E_{10}(2)},[h/2]) = 0$, $T_\Co = \generators{h}\perp E_{10}(2)$ being an orthogonal sum. This is the set displayed in (1). For such a $z$ one has $z - a(h/2,\delta/2) = (0,y,0)$ with $a(h/2,\delta/2)\in H$, so $[z] = [(0,y,0)]$, and every class of $H^{\perp}/H$ is of this form. The map is injective (@def:injective-map) on these representatives: if $(0,y,0)\in H$, then $y$ is the $A_{E_{10}(2)}$-coordinate of $0$ or of $(h/2,\delta/2)$, and in both cases $y = 0$. Hence $\kappa$ is a bijection.

*(2)* $q_{T_\En}(\kappa(y)) = q_S(0,y,0) = q_{T_\Co}(y) = q_{E_{10}(2)}(y)$, the middle term because $q_{T_\En}$ is induced by $q_S$ on $H^{\perp}$ and $(0,y,0)\in H^{\perp}$, the last because $T_\Co = \generators{h}\perp E_{10}(2)$ is an orthogonal sum.

*(3)* Since $U$ is unimodular, $T_\En^* = U\oplus U(2)^*\oplus E_8(2)^*$, so the classes modulo $T_\En$ of $U(2)^*$ and of $E_8(2)^*$ are the two summands of $A_{T_\En} = A_{U(2)}\perp A_{E_8(2)}$. For $y\in A_{U(2)}$ or $y\in A_{E_8(2)}$ one has $y\in E_{10}(2)^* = U(2)^*\oplus E_8(2)^*\subseteq T_\Co^*\cap T_\En^*$, the $U(2)^*\oplus E_8(2)^*$ summand being common to $T_\Co^* = \generators{h/2}\oplus E_{10}(2)^*$ and to $T_\En^* = U\oplus E_{10}(2)^*$, and the class of $y$ modulo $T_\En$ is $\kappa(y) = [(0,y,0)]$; so $\kappa$ maps the two summands of $A_{E_{10}(2)}$ onto those of $A_{T_\En}$ and conjugates $\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ to the same product. For the last clause, $A_{T_\Co} = \generators{[h/2]}\perp A^0$ with $A^0 = A_{E_{10}(2)}$, so restriction is an isomorphism $\Orth(q_{T_\Co})\iso\Orth(q_{A^0})$, and it carries the stabilizer (@def:group-orbit) $P$ of the decomposition $[h/2]^{\perp} = A_{U(2)}\oplus A_{E_8(2)}$ to $\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ (@lem:coble-discriminant-blocks(3), (4)).

*(4)* Let $y\in A_{E_{10}(2)}$, represented by the functional that is $y$ on $E_{10}(2)$ and vanishes on $\generators{h}$ and on $\delta$. That representative lies in $E_{10}(2)^* = U(2)^*\oplus E_8(2)^*$, which is a summand of $T_\Co^* = \generators{h/2}\oplus E_{10}(2)^*$ and of $T_\En^* = U\oplus E_{10}(2)^*$; so $y$ may be read indifferently as a class of $A_{T_\Co}$ or of $A_{T_\En}$. The discriminant action of $g$ is $[x]\mapsto[g(x)]$ on $T_\En^*$. Choose a representative $z\in E_{10}(2)^*$ of $y$. Since $g$ restricts to $\varphi$ on $T_\Co$, its rational extension sends $z$ to $\varphi(z)\in T_\Co^*$. The class of $\varphi(z)$ modulo $T_\Co$ is $\bar\rho_{T_\Co}(\varphi)(y)$. Moreover $T_\Co\subseteq T_\En$, so replacing $\varphi(z)$ by an equivalent representative changes its class modulo $T_\En$ by zero. Note also that $\bar\rho_{T_\Co}(\varphi)$ preserves $A_{E_{10}(2)} = [h/2]^{\perp}$, because it fixes $[h/2]$. So
$$
\bar\rho_{T_\En}(g)(\kappa(y)) = [g(y)] = [\bar\rho_{T_\Co}(\varphi)(y)] = \kappa\bigl(\bar\rho_{T_\Co}(\varphi)(y)\bigr),
$$
which is the displayed identity. Its last clause is then immediate, and $\bar\rho_{T_\Co}(\varphi)$ acts on the direct sum $A_{T_\Co} = \generators{[h/2]}\perp A_{E_{10}(2)}$ as the identity on the first summand by hypothesis.
:::

::: {.proposition #prop:gamma-co-images title="The three restricted stabilizers"}
With $\delta$, $H$ and $R_\Gamma$ as in @def:gamma-co-groups, and $\bar\rho$ the discriminant representation (@def:discriminant-rep) of $T_\Co$:

1. $R_{\Gamma_\En} = \widetilde\Orth^+(T_\Co)$.
2. $R_{\Gamma^K_\En}$ is the stabilizer (@def:group-orbit) in $\Orth(T_\Co)$ of the class $[h/2]$ of $A_{T_\Co}$, and that stabilizer is all of $\Orth(T_\Co)$, because $[h/2]$ is the characteristic class of $q_{T_\Co}$:
$$
R_{\Gamma^K_\En} = \theset{\varphi\in\Orth(T_\Co)\ \mid\ \bar\rho(\varphi)(h/2) = h/2} = \Orth(T_\Co).
$$
3. $R_{\gent} = \bar\rho^{-1}(P)$, where $P\leq\Orth(q_{T_\Co})$ is the stabilizer of the decomposition $[h/2]^{\perp} = A_{U(2)}\oplus A_{E_8(2)}$ of the proof. It is a subgroup of $\Orth(T_\Co)$ of index $[\Orth(q_{T_\Co}) : P] = 2^7\cdot17\cdot31 = 67\,456$ (Step 6 of the proof), and it contains $\ker\bar\rho$.
:::

::: {.proof}

*Step 0: the two lattices and the gluing.* $T_\Co = \generators{h}\perp U(2)\perp E_8(2)$ and $T_\En = U\perp U(2)\perp E_8(2)$, and $\delta = \tilde e-\tilde f$ has $\delta^2 = -2$ and $\delta^{\perp T_\En} = \eta(T_\Co)$ (@lem:primitive_embedding_eta). By Nikulin's gluing theorem (@thm:nikulin-gluing, which is [@Nik80, Prop. 1.5.1]) an even overlattice of $T_\Co\perp\generators{\delta}$ is the same thing as an isotropic subgroup $H\subseteq A_{T_\Co}\oplus A_{\generators{\delta}}$, and $A_{(T_\Co\perp\generators{\delta})_H} = H^{\perp}/H$ as quadratic forms, the form on the quotient being the one induced by $q_{T_\Co}\oplus q_{\generators{\delta}}$ on $H^{\perp}$; here $H = \generators{(h/2,\delta/2)}$. Isotropy of this $H$ is the single congruence
$$
q_{T_\Co}(h/2)+q_{\generators{\delta}}(\delta/2) = \tfrac12-\tfrac12\equiv 0 \pmod{2\bZ},
$$
and it is what makes $T_\En$ an *even* lattice rather than merely an overlattice glued along a subgroup of order $2$. Since $\abs{H} = 2$,
$$
\abs{A_{T_\En}} = \abs{A_{T_\Co}}\cdot\abs{A_{\generators{\delta}}}/\abs{H}^2 = 2^{11}\cdot 2/4 = 2^{10},
$$
as the invariant $a = 10$ of $T_\En = (12,10,0)_2$ requires.

*Step 1: the discriminant form of $T_\Co$, and its characteristic class.* On the orthogonal decomposition $A_{T_\Co} = \generators{h/2}\perp A_{U(2)}\perp A_{E_8(2)}$, which is orthogonal because $T_\Co = \generators{h}\perp E_{10}(2)$ is, the values of $q$ are these:

- $q(h/2) = h^2/4 = 1/2$, and $b(h/2,h/2) = 1/2$;
- on $A_{U(2)}$, with the classes of $e'/2$ and $f'/2$ for the isotropic basis (@def:isotropic-basis-hyperbolic-plane) $e',f'$ of $U(2)$, $(e',f') = 2$: $q(e'/2) = q(f'/2) = 0$ and $q((e'+f')/2) = (e'+f')^2/4 = 1$, so the three nonzero classes have $q$-values $0,0,1$, all integers, and $q\bmod1$ vanishes on this block;
- on $A_{E_8(2)}$, with the classes of $\alpha_i/2$ for a basis $\alpha_i$ of $E_8$: $q(y/2) = y^2/2\in\bZ$ for every $y\in E_8$, so $q\bmod1$ vanishes here too, and $q$ on this block is the quadratic form $y\mapsto y^2/2\bmod 2\bZ$ of $E_8/2E_8$.

The form $b$ is nondegenerate on each block: on $\generators{h/2}$ it has $b(h/2,h/2)=1/2$; on $A_{U(2)}$ it has $b(e'/2,e'/2)=b(f'/2,f'/2)=0$ and $b(e'/2,f'/2)=1/2$; and on $A_{E_8(2)}$ the associated $\bF_2$-polar form is the $E_8$ Cartan matrix modulo $2$, of determinant $1$. Hence $b$ is nondegenerate on their orthogonal sum $A_{T_\Co}$.

The argument needs $2$-elementarity for $q$ to take values in $\tfrac12\bZ/2\bZ$ and for $q\bmod1$ to be linear: if $L$ is even and $2$-elementary then $2x\in L$ for $x\in L^*$, hence $q(x) = x^2$ lies in $\tfrac12\bZ/2\bZ$ and $2b(x,y)$ is integral for all $x,y\in A_L$, so $q(x+y)-q(x)-q(y) = 2b(x,y)$ vanishes modulo $1$. Since $b$ is nondegenerate there is therefore a *unique* $w$ with $b(w,x)\equiv q(x)\pmod1$ for all $x$, the characteristic element of $q$; additivity over orthogonal sums follows from uniqueness, and $w=0$ exactly when $q$ is $\bZ$-valued. Applied to $q_{T_\Co} = q_{\generators{h/2}}\oplus q_{E_{10}(2)}$ this gives $w = [h/2]$ in one line: $q(h/2) = h^2/4 = 1/2 = b(h/2,h/2)$ makes $[h/2]$ the characteristic element of the first summand, and $q_{E_{10}(2)}$ is $\bZ$-valued, $q(y/2) = y^2/2\in\bZ$ for $y\in E_{10}$, so its characteristic element is $0$. Hence for every isometry $\sigma$ of $(A_{T_\Co},q)$ and every $x$,
$$
b(\sigma(h/2),x) = b(h/2,\sigma^{-1}x)\equiv q(\sigma^{-1}x) = q(x)\equiv b(h/2,x)\pmod1,
$$
and nondegeneracy of $b$ gives $\sigma(h/2) = h/2$: every isometry of $q_{T_\Co}$ fixes $[h/2]$. This is the case $k = [h/2]$ of @lem:coble-discriminant-blocks(3), which proves the same thing for every form of the shape $\bZ k\perp A^0$; the argument is repeated here because (1) and (3) both use it, and because the vanishing of $q\bmod1$ has to be checked on the two blocks separately, with a different reason in each.

*Step 2: which isometries of $T_\Co$ lift over $\delta$.* Let $g\in\Orth(T_\En)$ fix $\delta$. Then $g$ preserves $\delta^{\perp T_\En} = \eta(T_\Co)$, so after scalar extension $g = \varphi\oplus\id_{\generators{\delta}}$ with $\varphi = \restrictionof{g}{T_\Co}$; in particular the restriction map $\Stab_{\Orth(T_\En)}(\delta)\to\Orth(T_\Co)$ is injective (@def:injective-map). And $\varphi\oplus\id$ preserves the overlattice $T_\En$ exactly when $(\bar\rho(\varphi)\oplus\id)(H) = H$ (@thm:automorphism-lifting-criterion, which is [@Nik80, Cor. 1.5.2] applied to the gluing datum of @def:gluing-datum-of-a-pair). The elements of $H$ are $0$ and $(h/2,\delta/2)$, and the second coordinate of $(\bar\rho(\varphi)\oplus\id)(h/2,\delta/2)$ is $\delta/2\neq0$, so the condition is $\bar\rho(\varphi)(h/2) = h/2$. Conversely that condition makes $\varphi\oplus\id$ preserve $H$, hence extend to an isometry of $T_\En$, which fixes $\delta$. So $\varphi$ extends to an isometry of $T_\En$ fixing $\delta$, uniquely, exactly when it fixes $[h/2]$; on discriminant groups, $\varphi\oplus\id$ acts by $\bar\rho(\varphi)$ on $A_{E_{10}(2)}$, which $\kappa$ identifies with the whole of $A_{T_\En}$ (@lem:gluing-discriminant-identification(4)).

*Step 3: part (2).* By Step 1 every isometry of $q_{T_\Co}$ fixes $[h/2]$, and by @thm:two-elementary-surjectivity ([@Nik80, Thm. 3.6.3]) the map $\bar\rho\colon\Orth(T_\Co)\to\Orth(q_{T_\Co})$ is onto, its hypotheses being exactly that $T_\Co$ is even, indefinite and $2$-elementary, which the table gives; $T_\Co$ is moreover the case $a = t_{(+)}+t_{(-)}$ of the proof of the theorem, $11 = 2+9$, where Nikulin reduces to the orthogonal summand $u_+^{(2)}(2)$ or $\upsilon_+^{(2)}(2)$ that $q_{T_\Co}$ has in its $U(2)$ block [@Nik80, Thm. 3.6.3]. So every $\varphi\in\Orth(T_\Co)$ satisfies the condition of Step 2, and
$$
\Stab_{\Orth(T_\En)}(\delta) = \theset{\varphi\oplus\id_{\generators{\delta}}\mid\varphi\in\Orth(T_\Co)}\;\cong\;\Orth(T_\Co),
$$
the restriction map being the inverse. That is (2), and with it: every isometry of $T_\Co$ extends to an isometry of $T_\En$ fixing $\delta$.

*Step 4: part (1).* Let $g = \varphi\oplus\id$ fix $\delta$. By @lem:gluing-discriminant-identification(4), $g\in\discriminantkernel{T_\En}$ exactly when $\bar\rho(\varphi)$ acts trivially on $A_{E_{10}(2)}$; since $\bar\rho(\varphi)$ fixes $[h/2]$ (Step 1) and $A_{T_\Co} = \generators{h/2}\oplus A_{E_{10}(2)}$, that holds exactly when $\bar\rho(\varphi) = \id$. For the sign, recall that $\Orth^+(L) = \Theta_\bR(L) = \ker\spinornorm_\bR$ is the kernel of the real spinor norm [@def:lattice-spinor-kernels], and that $g = \varphi\perp\id_{\generators{\delta}}$ is an orthogonal sum. The spinor norm is multiplicative on an orthogonal sum,
$$
\spinornorm_\bR(\varphi\perp\psi) = \spinornorm_\bR(\varphi)\,\spinornorm_\bR(\psi),
$$
because a reflection $s_w$ with $w\in T_\Co\tensor\bR$ acts on $T_\En\tensor\bR$ as the reflection in the same vector, with the same value $\spinornorm_\bR(s_w) = [-\tfrac12w^2]$ [@def:spinor-norm], and $\varphi\perp\psi = (\varphi\perp\id)(\id\perp\psi)$. So $\spinornorm_\bR(g) = \spinornorm_\bR(\varphi)\cdot\spinornorm_\bR(\id) = \spinornorm_\bR(\varphi)$, and $g\in\Orth^+(T_\En)$ exactly when $\varphi\in\Orth^+(T_\Co)$.

The sign is not read off positive definite subspaces, and the tempting argument that it is, is false: $\delta^2<0$ does not place every maximal positive definite subspace (@def:maximal-positive-definite-subspace) of $T_\En\tensor_\bR$ inside $\delta^{\perp}$, since $\eta(h)$ and $e'+f'+\delta$ span a positive definite plane --- of the maximal dimension $2$ --- with $(\eta(h),e'+f'+\delta) = 0$ and $(e'+f'+\delta,\delta) = -2$. What is true is the spinor statement above, and it is what the proof uses. So restriction carries $\Stab_{\Gamma_\En}(\delta)$ into $\widetilde\Orth^+(T_\Co)$; conversely, for $\varphi\in\widetilde\Orth^+(T_\Co)$ the element $\varphi\oplus\id$ lies in $\Stab_{\Gamma_\En}(\delta)$ by the two characterizations just proved. That is (1).

*Step 5: part (3).* By @prop:sterk-group-identification(2), $\gent = \rho^{-1}(M)$ with $M = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ the subgroup of $\Orth(A_{T_\En},q)$ preserving the decomposition, the identification of $\gent$ with the group of [@AEGS25, Def. 2.6] being @prop:sterk-group-identification(1) and the description by the two summands being [@Ste91, Prop. 2.7]. So $g = \varphi\oplus\id$ fixing $\delta$ lies in $\gent$ exactly when $\bar\rho(\varphi)$ preserves $A_{U(2)}$ and $A_{E_8(2)}$, the summands of $A_{T_\En}$ being $\kappa$ of the summands of $A_{E_{10}(2)}$ (@lem:gluing-discriminant-identification(3)). Every $\sigma\in\Orth(q_{T_\Co})$ fixes $w = [h/2]$ (Step 1), hence preserves $w^{\perp} = A_{U(2)}\oplus A_{E_8(2)}$, of dimension $10$; so restriction $\Orth(q_{T_\Co})\to\Orth(w^{\perp},q|_{w^{\perp}})$ is defined, and it is injective because an isometry fixing $w^{\perp}$ pointwise fixes $w$ too, $A_{T_\Co} = \generators{w}\oplus w^{\perp}$. The condition is therefore $\bar\rho(\varphi)\in P$, where $P$ is the stabilizer in $\Orth(q_{T_\Co})$ of the decomposition $w^{\perp} = A_{U(2)}\oplus A_{E_8(2)}$, and $P = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ by @lem:coble-discriminant-blocks(4). So $R_{\gent} = \bar\rho^{-1}(P)$, and it contains $\ker\bar\rho$.

*Step 6: the index.* Because $\bar\rho$ is onto (Step 3), $[\Orth(T_\Co):R_{\gent}] = [\Orth(q_{T_\Co}):P]$, and by orbit--stabilizer the latter is the number of elements in the orbit (@def:group-orbit) of the decomposition $D\colon w^{\perp} = A_{U(2)}\oplus A_{E_8(2)}$. Let $N$ be the number of decompositions of $w^{\perp}$ into a $2$-dimensional summand isometric to $A_{U(2)}$ and an $8$-dimensional one isometric to $A_{E_8(2)}$; the orbit lies in that set, so $[\Orth(q_{T_\Co}):P]\leq N$. The two are computed separately, and they agree.

*(i) $N = 67\,456$.* On $w^{\perp}$ the form $q$ is $\bZ$-valued (Step 1), so $(w^{\perp},q)$ is a quadratic space over $\bF_2$, and it is of plus type: $528$ of its classes have $q = 0$, the zero class included, and $496$ have $q = 1$ (@lem:coble-discriminant-blocks(2), whose count $3\cdot136+1\cdot120 = 528$ is this one). A $2$-dimensional subspace of $w^{\perp}$ is isometric to $A_{U(2)}$ exactly when it is spanned by classes $a,b$ with $q(a) = q(b) = 0$ and $b(a,b) = 1/2$, for then $q(a+b) = 1$ and $b$ is nondegenerate on the span. There are $527$ choices for $a$; for fixed $a$ the classes with $b(a,b) = 1/2$ form an affine hyperplane of order $2^9 = 512$, and the translation $b\mapsto b+a$ preserves it and sends $q(b)$ to $q(b)+q(a)+2b(a,b) = q(b)+1$, so exactly $256$ of them have $q(b) = 0$; each subspace is counted twice, through its two classes of value $0$. Hence
$$
N = \frac{527\cdot 256}{2} = 527\cdot 128 = 2^7\cdot17\cdot31 = 67\,456 .
$$
The orthogonal complement of such a subspace is a plus space of dimension $8$, that is $A_{E_8(2)}$ up to isometry, so every such subspace is one of the decompositions counted by $N$.

*(ii) $\abs{\Orth(q_{T_\Co})}/\abs{P} = 2^7\cdot17\cdot31$.* Here $\Orth(q_{T_\Co})\cong\Orth(w^{\perp},q)$ is the orthogonal group of a hyperbolic space of dimension $10$, and $P = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$. The restriction is an isomorphism, not only an injection: an isometry of $w^{\perp}$ extends by $w\mapsto w$, and that is an isometry because $\generators{w}\perp w^{\perp} = A_{T_\Co}$. Both orders are counts of ordered hyperbolic bases, an isometry of a hyperbolic space being determined by, and determining, the image of one fixed hyperbolic basis, and in dimension $2m$ the first hyperbolic pair (@def:isotropic-basis-hyperbolic-plane) can be chosen in $(2^{2m-1}+2^{m-1}-1)\cdot2^{2m-2}$ ways. This gives $\abs{\Orth(q_{U(2)})} = 2$, then $\abs{\Orth(q_{E_8(2)})} = 2\cdot(9\cdot4)\cdot(35\cdot16)\cdot(135\cdot64) = 348\,364\,800$, then $\abs{P} = 2\cdot 348\,364\,800 = 696\,729\,600 = \abs{W(E_8)}$ and $\abs{\Orth(q_{T_\Co})} = 527\cdot256\cdot 348\,364\,800 = 46\,998\,591\,897\,600 = 2^{21}3^55^27\cdot17\cdot31$, so that
$$
\frac{\abs{\Orth(q_{T_\Co})}}{\abs{P}} = 2^7\cdot17\cdot31 = 67\,456 .
$$
Both computations are in `computations/reports/coble_788-gamma-co-images-index-run.txt`, which also verifies the quadratic-form relation on all $2^{22}$ pairs, the characteristic class on all $2048$ classes, the plus type of $w^{\perp}$ and the type of the $67\,456$ complements. Since the orbit has $67\,456$ elements and the set it lies in has $67\,456$ elements, the orbit is that whole set and
$$
[\Orth(T_\Co):R_{\gent}] = [\Orth(q_{T_\Co}):P] = 2^7\cdot17\cdot31 = 67\,456 .
$$
The number is published, and the two orders are the two in the source: [@Ste91, Rem. 2.12] computes $[\Orth(L_-):\Gamma] = (2^{21}3^55^27\cdot17\cdot31)/(2\cdot2^{13}3^55^27) = 2^7\cdot17\cdot31$, and $[\Orth(L_-):\Gamma] = [\Orth(q_{T_\Co}):P]$ because $\kappa$ identifies $A_{T_\En}$ with $A_{E_{10}(2)}$ and carries $M$ to $P$ (@lem:gluing-discriminant-identification(2), (3), with the restriction $\Orth(q_{T_\Co})\iso\Orth(q_{E_{10}(2)})$ of @lem:coble-discriminant-blocks(3)), the lattice $L_-$ of the source being $T_\En$ summand by summand (@prop:sterk-group-identification(1)), and $\Gamma$ is $\gent$, whose discriminant image is $M = P$. The same number is the index in $\Orth^+$: the vector $\zeta\definedas h$ is primitive of square $2$, so $s_\zeta\in\ker\bar\rho\subseteq R_{\gent}$ and $s_\zeta\notin\Orth^+(T_\Co)$ (@prop:gamma-co-reflective-set(2), which proves both halves for a primitive vector of square $2$). The first holds because $s_\zeta(x^*) - x^* = -b(x^*,\zeta)\zeta$ lies in $T_\Co$ for every $x^*\in T_\Co^*$, a reflection in a vector of square $2$ being discriminant-trivial; the second because $\spinornorm_\bR(s_\zeta) = [-\tfrac12\zeta^2] = [-1]$ is not the identity (@prop:gamma-co-reflective-set(2), @def:spinor-norm). Hence $R_{\gent}\cdot\Orth^+(T_\Co) = \Orth(T_\Co)$, and
$$
[\Orth^+(T_\Co):R_{\gent}\intersect\Orth^+(T_\Co)] = [\Orth(T_\Co):R_{\gent}] = 67\,456 .
$$
:::

::: {.remark #rmk:gamma-co-images-inputs title="What each step of @prop:gamma-co-images needs, and where it stands"}

Each step of the proof above rests on a statement that the step itself does not prove. The eleven such statements are listed below with the step that uses each and with its status; *proved* means proved on this page, and the numbered source is the numbered statement that supplies the mathematical content, with its section. The list is the check that no step carries more than it says.

1. *$T_\Co$ is even, of signature $(2,9)$ and $2$-elementary with $a = 11$.* Needed in Step 1 (for $q$ to take values in $\tfrac12\bZ/2\bZ$), Step 0 ($\abs{A_{T_\Co}} = 2^{11}$) and Step 3 (the three hypotheses of Nikulin's theorem). Status: proved --- @prop:theta-co-exists with the table of the notation block at the head of this chapter; the isometry class is [@DK13, (3.6)] and [@Nik80, Thm. 3.6.2].
2. *$H = \generators{(h/2,\delta/2)}$ is isotropic.* Needed in Step 0: otherwise $(T_\Co\perp\generators{\delta})_H$ is not even and Nikulin's gluing theorem does not apply to it. Status: proved --- the one congruence displayed in Step 0.
3. *$[h/2]$ is the characteristic class of $q_{T_\Co}$, i.e. $b(h/2,x)\equiv q(x)\pmod1$ for all $x$.* Needed in Step 2, where the lifting condition becomes automatic, and hence in (2). Status: proved --- Step 1 checks the characteristic equation on the two summands, and nondegeneracy (item 4) gives uniqueness and invariance under every discriminant isometry; @lem:coble-discriminant-blocks(3) independently proves the same thing in the shape $k\perp A^0$.
4. *$b$ is nondegenerate on $A_{T_\Co}$.* Needed in Step 1 for the uniqueness of the characteristic class, and so for the passage from (2) to (3). Status: proved directly on the three orthogonal blocks in Step 1 --- the $U(2)$ pairing has determinant $-1/4$, and the $E_8$ Cartan matrix modulo $2$ has determinant $1$.
5. *$\Orth(T_\Co)\to\Orth(q_{T_\Co})$ is onto.* Needed in Step 3 and in Step 6, and it is what turns "every isometry of the discriminant form" into "every isometry of the lattice". Status: published --- [@Nik80, Thm. 3.6.3] = @thm:two-elementary-surjectivity, the hypotheses being verified in Step 3.
6. *$\gent$ is the group of [@AEGS25, Def. 2.6], and that group is the set of isometries of $T_\En$ whose discriminant action preserves the two summands $A_{U(2)}$, $A_{E_8(2)}$.* Needed in Step 5: it identifies the published degree-two Enriques arithmetic group and its restricted image $R_{\gent}$. Status: page proof --- @prop:sterk-group-identification(1), (2), resting on [@AEGS25, Defs. 2.6--2.7] and [@Ste91, Prop. 2.7]. This arithmetic identification does not identify geometric stacks. The actual degree-two Coble monodromy group is separately computed and equals $R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy; the stable positive group instead belongs to the moduli problem of @cor:coble-invariant-marking-monodromy.
7. *$\Orth^+$ is the kernel of the real spinor norm, and the spinor norm is multiplicative on an orthogonal sum, so $\spinornorm_\bR(\varphi\perp\id) = \spinornorm_\bR(\varphi)$.* Needed in Step 4 for the sign. It cannot be replaced by an argument about positive definite subspaces: $\delta^2<0$ does not put every maximal positive definite subspace of $T_\En\tensor\bR$ inside $\delta^{\perp}$, since $\eta(h)$ and $e'+f'+\delta$ span one with $(e'+f'+\delta,\delta) = -2$. Status: definition plus the reflection formula of @def:spinor-norm, and multiplicativity is what the exact sequence of @def:lattice-spinor-kernels asserts.
8. *The restriction $\Stab_{\Orth(T_\En)}(\delta)\to\Orth(T_\Co)$ is injective.* Needed for an equality, not only an inclusion, in (2) and (3): an isometry fixing $\delta$ and acting trivially on $\delta^{\perp T_\En}$ is the identity. Status: proved --- Step 2, where the scalar extension of $g$ is $\varphi\oplus\id$.
9. *The line stabilizer $\Stab_{\gent}(\ZZ\delta)$ and the vector stabilizer $\Stab_{\gent}(\delta)$ have the same image in $\Orth(T_\Co)$.* Needed only if the statement is read with the root fixed up to sign, which is how the stabilizer of a root class is usually written; with $\delta$ fixed as a vector, as in (2) and (3), it is not needed. Status: page proof --- the proof of @lem:coble-monodromy-in-stabilizer: if $\rho(\gamma)\delta = -\delta$ then $s_\delta\rho(\gamma)$ fixes $\delta$, and $s_\delta$ acts as the identity on $\delta^{\perp T_\En}$.
10. *$w^{\perp} = [h/2]^{\perp}$ is of plus type, and $[h/2]$ generates a direct summand of $A_{T_\Co}$.* Needed in Step 6, both for the count of the $527$ classes and for reading $\Orth(q_{T_\Co})\to\Orth(w^{\perp},q)$ as an isomorphism. Status: proved --- Step 1 and @lem:coble-discriminant-blocks(2), (3).
11. *The gluing identification $\kappa\colon A_{E_{10}(2)}\isoto A_{T_\En}$ is defined and is an isometry, it carries the two summands of $A_{E_{10}(2)}$ to those of $A_{T_\En}$, and $\varphi\oplus\id$ acts on $A_{T_\En}$ by $\bar\rho(\varphi)$.* Needed in Steps 2, 4, 5 and 6: it is what makes "$A_{E_{10}(2)}$" and "$A_{T_\En}$" the same object, hence what turns the vanishing of the discriminant action of $g$ into a condition on $\bar\rho(\varphi)$, and what transfers Sterk's group $M$ and its index to $P$. Status: proved --- @lem:gluing-discriminant-identification(1)--(4), which proves the bijectivity, the isometry, the two summands and the action formula from the gluing datum of @def:gamma-co-groups.

*The statements that the issue names.* The issue names four of Nikulin's; the proof uses three of them, and the fourth is read and recorded below as not needed. A fifth, Proposition 1.5.1, is the gluing theorem that Step 0 rests on. Proposition 1.5.1 is on the page as @thm:nikulin-gluing; Corollary 1.5.2 is the automorphism-lifting criterion used in Steps 2 and 5 and in @lem:gluing-discriminant-identification(4), on the page as @thm:automorphism-lifting-criterion; Theorem 3.6.2 is item 1 (the isometry class of an even $2$-elementary lattice by its invariants); Theorem 3.6.3 is item 5. The fourth of the issue's, **Theorem 1.14.4** [@Nik80, Thm. 1.14.4], is **not used** by the proof, and it is recorded here so that its absence is a statement and not an omission. It is the analogue of Witt's theorem: for an even lattice $M$ of signature $(t_{(+)},t_{(-)})$ and an even unimodular lattice $L$ of signature $(l_{(+)},l_{(-)})$, there is a *unique* primitive embedding $M\into L$ provided (1) $l_{(+)}-t_{(+)}>0$ and $l_{(-)}-t_{(-)}>0$, (2) $l_{(+)}-t_{(+)} + l_{(-)}-t_{(-)}\geq 2 + \ell(A_{M_p})$ for every $p\neq2$, and (3) if that difference equals $\ell(A_{M_2})$ then $q_M\cong u_+^{(2)}(2)\oplus q'$ or $q_M\cong v_+^{(2)}(2)\oplus q'$. [@AEGS25, Lemma 2.4], on the page as @lem:enriques-embedding-chain, invokes it for the uniqueness of the embedding $U(2)\oplus E_8(2)\into L$ of the Enriques theory, into the even unimodular lattice $(3,19)$: the three conditions hold there, $(1)$ as $3-1 = 2>0$ and $19-9 = 10>0$, $(2)$ as $12\geq 2+0$ for odd $p$, and $(3)$ is vacuous because $12\neq\ell(A_{M_2}) = 10$. The uniqueness that @prop:gamma-co-images(2) asserts is *not* an instance of it and does not need it: there the embedding $\eta$ is given, and uniqueness is injectivity of the restriction $\Stab_{\Orth(T_\En)}(\delta)\to\Orth(T_\Co)$ (item 8), while existence is Corollary 1.5.2. An embedding-uniqueness theorem about $M\into L$ with $L$ unimodular says nothing about which isometries of a fixed $\delta^{\perp}$ lift, which is what the proposition is about.

Two consequences are worth separating from the proposition. First, (2) is stronger than an existence statement for extensions: the extension of $\varphi\in\Orth(T_\Co)$ is not merely some isometry of $T_\En$ fixing a chosen root whose orthogonal complement is $T_\Co$, it is $\varphi\oplus\id_{\generators{\delta}}$, so the extension is a homomorphism and $\Stab_{\Orth(T_\En)}(\delta)$ is its graph. Second, the number in (3) is a lattice index, not by itself a geometric monodromy calculation. The latter is proved independently in @thm:gamma-co-is-the-stack-monodromy, where $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$. Restriction to one period component gives the finite arithmetic map of degree $67\,456$ by @prop:coble-polarized-actual-period-loci; that degree is not a count of a stack fibre.
:::

## The actual degree-two monodromy and the Enriques stabilizer

::: {.lemma #lem:coble-family-identification title="The family identification (F) from the universal family over the Heegner divisor"}

In the situation of @lem:coble-monodromy-in-stabilizer, assume

(U) the degree-$2$ Coble family over $\Delta$ and its marking are defined: the family is the restriction to $\Delta$ of the universal family (@def:classifying-object) of K3 surfaces with the Enriques involution over the moduli stack of degree-$2$ numerically polarized Enriques surfaces, whose coarse space is $F_{\En,2}$ [@AEGS25, introduction, and Defs. 2.5--2.7]; $\Gamma_{\Co,2}$ is its monodromy group on the local system with fibre $T_\Co$ (@def:gamma-co-groups); and on every fibre the covering involution has invariant lattice $S_\Co$, spanned by the classes of $E_0,\dots,E_{10}$ [@DK13, §3].

Then (F) holds: the local system with fibre $T_\Co$ is the $\delta^{\perp}$-part of the restriction to $\Delta$ of the local system with fibre $T_\En$.

:::

::: {.proof}

*The ambient family.* [@AEGS25] constructs it: "Consider the universal family $(X,\epsilon R)\to F(2,2,0)$ of KSBA-stable pairs (@def:ksba-compactification) over the compactified moduli stack. ... the pullback of the universal family $(X_B,\epsilon R_B)\to B$ is a family whose general fiber is a pair $(X,\epsilon R)$ of an Enriques K3 surface ... Taking the quotient gives a family $(Z,\epsilon R_Z)\to B$ over a compact base, extending the universal family of Enriques surfaces ... By Lemma 2.8, the normalization $B^\nu$ of $B$ is a compactification of $F_{\En,2}$ admitting a universal family of pairs. So we have a classifying morphism $B^\nu\to F_{\En,2}$." Over the preimage of $\Delta$ the K3 fibres are nodal, and their quotients are the Coble surfaces [@AEGS25, the paragraph after Def. 2.7]. That is the family of the lemma at the level of the finite cover $B^\nu$; read on the moduli stack, of which $F_{\En,2}$ is the coarse space, it is the universal family, and $\Gamma_{\Co,2}$ is the monodromy of that family.

*The fibre marking.* On a fibre the covering involution has invariant lattice $M_X = S_\Co$, spanned by the classes of $E_0,\dots,E_{10}$, and anti-invariant lattice $N_X = T_\Co$ [@DK13, (3.6); @prop:coble-cover-marking].

*The covering involution is the composite $w_\alpha I_{\mathrm{En}}$.* With that marking the involution acts on $H^2(X_b)\cong\lkt$ as $I_\Co = -\theta_\Co$ [@prop:coble-cover-marking]. The composite involution $w_\alpha I_\En$ of @cons:coble-involution has the same two eigenspaces, $S_\En\oplus\Z\alpha = S_\Co$ and $\alpha^{\perp T_\En} = T_\Co$ [@prop:coble-eigenspaces, @prop:coble-transcendental]. Two involutions of $L_{K3}$ with the same $(\pm1)$-eigenspaces coincide, so the covering involution is $w_\alpha I_\En$ on every fibre, and, the classes $e_0,\dots,e_{10}$ being canonical sections, as a family.

*Conclusion.* The local system with fibre $T_\Co$ of the Coble family is the anti-invariant local system $L_{K3}^{I_\Co=-1}$ of that involution, whose fibre is $\alpha^{\perp T_\En} = \delta^{\perp T_\En}$ [@prop:coble-eigenspaces]. That is (F).
:::

::: {.remark #rmk:coble-family-identification-status title="Where the two halves of the identification come from"}
The ambient family is [@AEGS25], at the level recorded in @rmk:coble-universal-family-level; the fibre marking is [@DK13, §3] and @prop:coble-cover-marking. The degree-$2$ Coble family as a moduli functor is @def:coble-family-degree-two. The one thing neither paper writes as a single statement is the pair for $\Delta$: [@AEGS25] identifies the *points* of $\Delta$ with the Coble quotients and [@DK13] describes the covers fibre by fibre. The rank of the period lattice, $11$ [@DK13, (3.6)], is the rank of the classical family, which is what makes the identification the right one. The identification of the points of $\Delta$ with the Coble quotients is [@AEGS25]; (F), the family-level statement used by @lem:coble-monodromy-in-stabilizer, is @lem:coble-family-identification under its hypothesis (U).

Hypothesis (U) of @lem:coble-family-identification has three parts, and the book supplies two of them. The degree-$2$ Coble family and its local system with fibre $T_\Co$ are @def:coble-family-degree-two, with $\Gamma_{\Co,2}$ its monodromy group (@def:gamma-co-groups(5)); on every fibre the covering involution has invariant lattice $S_\Co$, spanned by $e_0,\dots,e_{10}$ (@prop:coble-cover-marking). The third part asks for a comparison of stacks, and two statements are involved. (i) The actual monodromy computation needs no such comparison. On the K3 covers of an object of @def:coble-family-degree-two, $\alpha = f^*(-K_S)$ and $\tilde h$ are global sections, so the monodromy preserves $S_\En = \alpha^{\perp S_\Co}$ and its orthogonal complement, a local system with fibre $T_\En$ that contains $\delta = \alpha$ with $\delta^{\perp T_\En} = T_\Co$ (@prop:coble-eigenspaces). The monodromy therefore fixes $\delta$. The actual degree-two monodromy is not merely contained in the positive restricted stabilizer: it equals $R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, whose two-label ambient computation proves the required discriminant action directly. The separate stable positive group belongs to the moduli problem of @cor:coble-invariant-marking-monodromy. The older proposed deduction through arbitrary isometries of $S_\En$ is not needed and is not stated here. (ii) The identification of the stack of @def:coble-family-degree-two with the restriction to $\Delta$ of the stack of [@AEGS25] is a different statement. The period-domain identification $\bD(\delta^{\perp}) = \bD(T_\Co)$ (@thm:coble-heegner-line-unique) identifies points, so it gives at most a statement about coarse spaces, and over $\CC$ that statement is birational (@prop:coble-moduli-heegner-divisor). A statement about stacks needs both stacks to be equivalent to an orbifold quotient $[\bD(T_\Co)/\Gamma]$ for an explicit $\Gamma$. For $\Gamma = R_{\gent}$ this fails on the Coble side (@lem:d2b-forgets-to-d2a(3)). Over $\operatorname{Spec}\ZZ[1/N]$ there are no periods, and the comparison must go through the moduli functors. The statements to prove are in research#787.
:::

::: {.remark #rmk:coble-universal-family-level title="At which level the universal family over $F_{\En,2}$ exists"}
[@AEGS25, introduction] announces "a description of $F_{\En,2}$ and its universal family", and the body states the level at which the family is constructed: "Consider the universal family $(X,\epsilon R)\to F(2,2,0)$ of KSBA-stable pairs over the compactified moduli stack. ... By Lemma 2.8, the normalization $B^\nu$ of $B$ is a compactification of $F_{\En,2}$ admitting a universal family of pairs. So we have a classifying morphism $B^\nu\to F_{\En,2}$" [@AEGS25]. The same paper says that $F_{\En,2}$ itself is coarse: "the complement of the discriminant divisor in $F_{\En,2}=D(T_\En)/\Gamma_{\En,2}$ is the coarse moduli space of Enriques surfaces with a numerical polarization of degree 2" [@AEGS25].

So the universal family exists over the moduli stack, of which $F_{\En,2}$ is the coarse space, and over the finite cover $B^\nu$; it is not a family over $F_{\En,2}$ as a scheme, and what the paper gives over $F_{\En,2}$ is the classifying morphism $B^\nu\to F_{\En,2}$. The family of @lem:coble-family-identification is therefore the restriction of the universal family at the level of the stack, equivalently of the finite cover $B^\nu$; it is not a family over the coarse space $F_{\En,2}$, and $\Gamma_{\Co,2}$ is the monodromy of the family at that level (@def:gamma-co-groups).
:::

::: {.lemma #lem:coble-monodromy-in-stabilizer title="The monodromy of the degree-$2$ Coble family lies in the stabilizer of $\delta$"}

Let $\Delta\subset F_{\En,2} = \bD(T_\En)/\gent$ be the discriminant divisor, the image of $\alpha^{\perp}\subset\bD(T_\En)$ [@AEGS25, Def. 2.7 and the paragraph after it], whose points parameterize quotients of nodal K3 surfaces (@def:nodal-k3-surface) by an involution fixing a node, these quotients being rational Coble surfaces with a $(1,1)/4$-singularity. Let $\delta$ be the $(-2)$-vector of [@DK13, the sentence after Prop. 3.2] --- a representative of the class $\alpha$ of [@AEGS25] --- and let $T_\Co = N_X = M_X^{\perp}$ be the transcendental lattice of the K3 double cover $X$ of a Coble surface [@DK13, (3.6)], which is $\delta^{\perp T_\En}$. Let $\Gamma_{\Co,2}$ be the monodromy group of @def:gamma-co-groups(5) for the K3 covers over $\Delta$, and assume

(F) the local system with fibre $T_\Co$ of that family is the $\delta^{\perp}$-part of the restriction to $\Delta$ of the local system with fibre $T_\En$.

Under (F),
$$\Gamma_{\Co,2}\subseteq R_{\gent}.$$
:::

::: {.proof}

*The periods lie in $\delta^{\perp}$ and fill it.* For a fibre $X_b$ of the family over $\Delta$ the period $[\omega_b]$ lies in $\bD(T_\Co)$, because $T_\Co = M_X^{\perp}$ is the transcendental lattice of $X_b$ [@DK13, (3.6)]. Since $T_\Co = \delta^{\perp T_\En}$ [@DK13, the sentence after Prop. 3.2], one has $[\omega_b]\in\bD(\delta^{\perp})\subset\bD(T_\En)$. The image of the marked period map is the preimage of $\Delta$, and $\Delta$ is by definition the image of $\alpha^{\perp}$ in $\bD(T_\En)/\Gamma_\En$ [@AEGS25, Def. 2.7]; that preimage is a union of components of $\bD(\delta^{\perp})$, hence open in it. This is where the definition of $\Delta$ as a period divisor is used, and no Torelli theorem is invoked.

*The monodromy preserves the line $\ZZ\delta$.* Transport is an isometry of $T_\En$, and the period map is equivariant, $\Phi(\gamma\tilde b) = \rho(\gamma)\Phi(\tilde b)$ (@eq-period-map-equivariance), so $\rho(\gamma)$ carries the image $\Phi(\widetilde\Delta)$ of the period map to itself. Its image is open in $\bD(T_\Co)$ by the previous paragraph. For an isometry $g$ one has $g\,\bD(\delta^{\perp}) = \bD((g\delta)^{\perp})$; the two closed analytic hypersurfaces $\bD(\delta^{\perp})$ and $\bD((\rho(\gamma)\delta)^{\perp})$ of $\bD(T_\En)$ meet in the nonempty open subset $\Phi(\widetilde\Delta)$, hence coincide, so $(\rho(\gamma)\delta)^{\perp} = \delta^{\perp}$ and $\rho(\gamma)\delta = \pm\delta$.

*The image lies in $R_{\gent}$.* Hence $\rho(\gamma)$ lies in the line stabilizer (@def:group-orbit) $\Stab_{\gent}(\ZZ\delta)$, and its restriction to $\delta^{\perp} = T_\Co$ is the image of an element of that stabilizer. The line stabilizer and the vector stabilizer have the same image in $\Orth(T_\Co)$: if $\rho(\gamma)\delta = -\delta$ then $s_\delta\rho(\gamma)$ fixes $\delta$, and $s_\delta$ acts as the identity on $\delta^{\perp}$; and $s_\delta\in\ker\rho_{T_\En}\subseteq\gent$, because $\delta$ lies in the unimodular summand $U$ of $T_\En$ and $s_\delta$ therefore acts trivially on $A_{T_\En}$. So the image of $\Stab_{\gent}(\ZZ\delta)$ is the image of $\Stab_{\gent}(\delta)$, which is $R_{\gent}$ (@def:gamma-co-groups, @prop:gamma-co-images(3)).
:::

::: {.theorem #thm:coble-monodromy-versus-enriques title="The actual degree-two monodromy and the Enriques stabilizer"}
Put $R=R_{\gent}=\bar\rho^{-1}(P)$ as in @prop:gamma-co-images(3), and $H=R\cap\Orth^+(T_\Co)$. For the monodromy group of the actual cover-retaining stack of @def:coble-family-degree-two:
1. $\Gamma_{\Co,2}\subseteq\Orth^+(T_\Co)$.
2. A reflection $s_\zeta$ in a vector of square two belongs to $\ker\bar\rho\subset R$ but exchanges the period components. Hence $R=H\sqcup s_\zeta H$, $[R:H]=2$ and $[\Orth(T_\Co):H]=134\,912$.
3. $\Gamma_{\Co,2}\ne R$.
4. $\Gamma_{\Co,2}=H=\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co)=\Gamma^{\mathrm{Hdg}}_{\Co,2}$. The four-label arithmetic centralizer has this image, but the memberwise chamber-preserving image need not have it at a special direct-construction member, as @thm:reflected-pair-integral-gluing and @prop:direct-eq-heegner explain.
:::

::: {.proof}
The geometric monodromy equality, including the orientation inclusion and the reverse inclusion by actual paths, is @thm:gamma-co-is-the-stack-monodromy. The reflection assertion is @prop:gamma-co-reflective-set(2). Its other coset proves the component index two and, with the arithmetic index $67\,456$ from @prop:gamma-co-images(3), the asserted index in the full group. The definitions and @prop:direct-eq-heegner identify the arithmetic groups; the restriction on the memberwise special chamber is essential.
:::

::: {.remark #rmk:coble-monodromy-equality title="The actual degree-two monodromy is the positive restricted stabilizer"}
The question $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ is answered affirmatively by @thm:gamma-co-is-the-stack-monodromy. Equality with the whole two-component group $R_{\gent}$ is false by @thm:coble-monodromy-versus-enriques(2)--(3). The previous purported refutation of the positive-group equality used a plane-model classifier for the actual cover-retaining stack; the correction is @prop:coble-monodromy-equality-false.
:::

::: {.proposition #prop:coble-monodromy-equality-false title="Correction of the former degree-two strictness assertion"}
Let $H=R_{\gent}\cap\Orth^+(T_\Co)$ and $\Gamma_{10A_1}=\Orth^+(T_\Co)\cap\bar\rho^{-1}(\Theta)$ as before.
1. The claimed containment $\Gamma_{\Co,2}\subseteq\Gamma_{10A_1}$ is false for the actual cover-retaining stack.
2. $H$ is not contained in $\Gamma_{10A_1}$; the indices of these arithmetic groups in $\Orth^+(T_\Co)$ are respectively $67\,456$ and $12\,951\,552$.
3. $\Gamma_{\Co,2}=H$.
4. The actual indices are $[H:\Gamma_{\Co,2}]=1$ and $[R_{\gent}:\Gamma_{\Co,2}]=2$, not the formerly asserted lower bounds $192$ and $384$.
:::

::: {.proof}
Assertion (3) is @thm:gamma-co-is-the-stack-monodromy. The arithmetic index calculation of (2) is unchanged: reduction on the positive group is onto, since a reflection in the discriminant kernel changes the component, and the finite stabilizer indices are @prop:gamma-co-images(3) and @thm:gamma-co-sextic-group(3). Containment of $H$ in $\Gamma_{10A_1}$ would force the index of the latter to be no greater, contrary to the displayed numbers. Together with (3) this proves (1). The previous deduction of the containment from a global classifying map to $\bar B$ is invalid: $\bar B$ retains a plane presentation and does not classify all actual cover-retaining objects (@prop:coble-plane-model-comparison). Finally (4) follows from (3) and the component index in @thm:coble-monodromy-versus-enriques(2).
:::

::: {.remark #rmk:two-groups-named-gamma-co-2 title="Distinguishing the group images from the moduli problems"}
The numerical degree-two Coble stack has monodromy $H$ by @thm:gamma-co-is-the-stack-monodromy. The direct one-node construction has its own arithmetic four-label group with image $H$ by @prop:direct-eq-heegner. Equality of these images is not a proof that their moduli problems, special memberwise chamber stabilizers or universal families are identical. The former argument distinguishing their groups by the plane-model bound on $\Gamma_{\Co,2}$ is refuted by @prop:coble-monodromy-equality-false.
:::

::: {.lemma #lem:coble-monodromy-reverse-reduction title="The reverse inclusion splits into a discriminant surjectivity and the stable group"}

Let $\Gamma_{\Co,2}$ be the monodromy group of @def:gamma-co-groups(5), so that $\Gamma_{\Co,2}\subseteq\Orth^+(T_\Co)$ (@thm:coble-monodromy-versus-enriques(1)), and let $R_{\gent} = \bar\rho^{-1}(P)$ (@prop:gamma-co-images(3)). Then
$$\Gamma_{\Co,2} = R_{\gent}\intersect\Orth^+(T_\Co)$$
if and only if both

1. $\bar\rho(\Gamma_{\Co,2}) = P$, and
2. $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\Co,2}$.
:::

::: {.proof}
Since $R_{\gent} = \bar\rho^{-1}(P)$ and $\widetilde\Orth^+(T_\Co) = \ker\bar\rho\intersect\Orth^+(T_\Co)$, the group $R_{\gent}\intersect\Orth^+(T_\Co)$ is the preimage in $\Orth^+(T_\Co)$ of $P$.

If (1) and (2) hold and $g\in R_{\gent}\intersect\Orth^+(T_\Co)$, choose $\gamma\in\Gamma_{\Co,2}$ with $\bar\rho(\gamma) = \bar\rho(g)$, which (1) permits; then $g\gamma^{-1}\in\Orth^+(T_\Co)$ and $\bar\rho(g\gamma^{-1}) = \id$, so $g\gamma^{-1}\in\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\Co,2}$ by (2), and $g\in\Gamma_{\Co,2}$.

Conversely, if $\Gamma_{\Co,2} = R_{\gent}\intersect\Orth^+(T_\Co)$, then (2) holds because $\widetilde\Orth^+(T_\Co)\subseteq R_{\gent}\intersect\Orth^+(T_\Co)$, and (1) holds because $\bar\rho$ carries $R_{\gent}\intersect\Orth^+(T_\Co)$ onto $P$: $\bar\rho$ is onto (@thm:two-elementary-surjectivity), and if $x\in\bar\rho^{-1}(g)$ lies outside $\Orth^+(T_\Co)$, use the integral reflection $s_h$ in the square-$2$ vector $h$ of the summand $\langle h\rangle$ in $T_\Co$. For $y\in T_\Co^*$, $s_h(y)-y=-b(y,h)h\in T_\Co$, so $\bar\rho(s_h)=\id$, while $\spinornorm_\bR(s_h)=[-h^2/2]=[-1]$. Thus $s_hx\in\Orth^+(T_\Co)$ has the same discriminant image $g$, and lies in $R_{\gent}$ because $g\in P$ and $R_{\gent}=\bar\rho^{-1}(P)$ by @prop:gamma-co-images(3). The central isometry $-\id_{T_\Co}$ cannot correct this sign: its real spinor norm is $[(-1)^2]=[1]$ since $T_\Co$ has positive index two.
:::

::: {.remark #rmk:coble-monodromy-reverse-status title="The two halves of the reverse inclusion"}
Both the discriminant-image equality $\bar\rho(\Gamma_{\Co,2})=P$ and containment of the positive stable group follow from @thm:gamma-co-is-the-stack-monodromy and @lem:coble-monodromy-reverse-reduction. No generation assertion by a particular family of Picard--Lefschetz meridians is needed. The independent reflection-group index problem and the monodromy of a chosen parameter-space family remain distinct.
:::

::: {.remark #rmk:coble-monodromy-counts title="The index and the cusp counts after the correction"}
The index of the arithmetic model of the monodromy group is $[\Orth(T_\Co):R_{\gent}\intersect\Orth^+(T_\Co)] = 134\,912$, twice the $67\,456$ of @prop:gamma-co-images(3), and the degree of $\bD(T_\Co)/\widetilde\Orth^+(T_\Co)\to\bD(T_\Co)/(R_{\gent}\intersect\Orth^+(T_\Co))$ is $\abs{W(E_8)} = 696\,729\,600$ (@thm:gamma-co-2-comparison(3), halved).

The cusp counts are unchanged. Since $\ker\bar\rho\subseteq R_{\gent}$, @thm:cusp-lifting(4) applies with $\Gamma = R_{\gent}$: parts 1--3 of that theorem hold with $\Gamma\intersect\Orth^+(T_\Co)$ in place of $\Gamma$, and the finite images $H$ and $H^+$ agree because the hypothesis $\ker\rho\subseteq\Gamma$ of its last sentence is met. Hence $R_{\gent}$ and $R_{\gent}\intersect\Orth^+(T_\Co)$ have the same orbits on the primitive isotropic vectors, on the primitive isotropic planes and on the flags. Two witnesses of the kind that proof uses lie in $\ker\bar\rho$ and outside $\Orth^+(T_\Co)$: the reflection $s_\zeta$ in the square-$2$ vector $\zeta$ fixes the primitive isotropic vector $e'$ of the $U(2)$ summand, and $\tau\definedas\id_{\generators{h}}\oplus(-\id_{U(2)})\oplus\id_{E_8(2)}$ fixes the primitive isotropic plane $\generators{e',\,2h+y}$ for $y = \alpha+\beta$ with $\alpha,\beta$ orthogonal roots of $E_8(2)$; both are integral involutions acting trivially on $A_{T_\Co}$, and $\spinornorm_\bR(\tau) = [(-1)^1] = [-1]$ by @lem:minus-identity-spinor-norm, $\tau$ being $-\id$ on the rank-two summand $U(2)$ of positive index one (@prop:gamma-co-reflective-set(2) for $s_\zeta$); `computations/reports/coble_779-monodromy-vs-enriques-run.txt` checks the two isometries, the plane and the triviality of both actions on $A_{T_\Co}$. Hence the four $0$-cusps of @prop:coble-cong-point-stabilizer(3) and the seven $1$-cusps of @thm:plane-fibre(3) are counts for $R_{\gent}\intersect\Orth^+(T_\Co)$ as well as for $R_{\gent}$, and they apply to the arithmetic quotient for the actual group $\Gamma_{\Co,2}$ by @thm:coble-monodromy-versus-enriques(4).
:::

::: {.remark #rmk:gamma-co-counts title="The cusp counts name their group"}
The quotient $F^{\mathrm{un}}_\Co = \bD(T_\Co)/\Orth(T_\Co)$ has one $0$-cusp, $\Orth^+(T_\Co)$ being transitive on the primitive isotropic vectors (@thm:unpolarized-cusps), computed by the $\Orth(T_\Co)$ rows of run 43556671111 (@rmk:coble-plane-incidence-rows), and one $1$-cusp, by @thm:plane-transitivity-tco, certified by the same rows. The stable quotient $\bD(T_\Co)/\widetilde\Orth^+(T_\Co)$ has $527$ $0$-cusps (@thm:coble-zero-cusp-count(2)) and $189\,720$ $1$-cusps, one fibre of eight over each of the $23\,715$ liftable classes (@thm:plane-fibre(3)). The subgroup $R_{\gent} = \bar\rho^{-1}(P)$ has four orbits of primitive isotropic vectors (@thm:four-r-orbits, one over each of Sterk's cusps $2,3,4,5$ by @thm:orbit-per-cusp), hence $D(T_\Co)/R_{\gent}$ has four $0$-cusps (@thm:cusp-fibres-four), and of primitive isotropic planes it has $7$, none over the four $1$-cusp types containing $1$ and distributed over the five others as @thm:one-cusp-multiplicities gives: one over $\{2,4,5\}$, one over $\{4,5\}$, two over $\{3,5\}$, one over $\{3,4\}$ and two over $\{5,5\}$; the incidence is $0_k\rightsquigarrow T$ exactly when $k\in T$, with degrees $1,3,3,6$ at $0_2,0_3,0_4,0_5$ and $13$ edges (@thm:cusp-diagram-tco); these are counts for $R_{\gent}$ and for its component-preserving subgroup $\Gamma_{\Co,2}$ by @thm:coble-monodromy-versus-enriques(4). It also has seven orbits of primitive isotropic planes, proved by the integral decorated-plane lifting and finite $G_\Co$-orbit calculation of @cor:coble-heegner-integral-plane-descent and independently reproduced by that run's row (@thm:plane-fibre(3), @rmk:coble-plane-incidence-rows); by @rmk:coble-monodromy-counts the same orbits are those of $R_{\gent}\intersect\Orth^+(T_\Co)$, so $\bD(T_\Co)/(R_{\gent}\intersect\Orth^+(T_\Co))$ has four $0$-cusps and seven $1$-cusps, and these are the counts for the arithmetic quotient $F_{\Co,2} = \bD(T_\Co)/\Gamma_{\Co,2}$ by @thm:coble-monodromy-versus-enriques(4); the subgroup-orbit operation, which would count these for a prescribed subgroup rather than for $\Orth(T_\Co)$, is sage-extensions#286, and no count on this page is read off it. Each of these counts is a count of lattice orbits and not only of finite ones: every group named in this paragraph contains $\widetilde\Orth^+(T_\Co)$, so by @thm:coble-integral-lifting-fibre(1), (2) the fibre over one finite datum is a single orbit and contributes one.

The actual group is $\Gamma_\Co=\Orth^+(T_\Co)$ (@thm:gamma-co-is-the-stack-monodromy). Thus its arithmetic quotient has one zero-cusp and one one-cusp by the cited integral orbit theorems, rather than the counts of the stable subgroup. The stable counts remain statements about the stable arithmetic quotient, not about the actual unpolarized stack. These conclusions use the integral orbit results stated here; they do not substitute a finite-discriminant count for integral lifting.

[@DK13, Prop. 3.2] gives the moduli space as an open subset of the quotient by $\Orth(N)$, and the sentence after it states that the quotient of the $(-2)$-Heegner divisor by $\Orth(U\oplus E(2))$ is birational to that moduli space. By @thm:normalization for $\Gamma = \Gamma^K_\En$ the normalization of that second quotient is $\bD(T_\Co)/R_{\Gamma^K_\En}$, and $R_{\Gamma^K_\En} = \Orth(T_\Co)$ by @prop:gamma-co-images(2), in agreement with the first.
:::

## The normalization theorem

::: {.theorem #thm:normalization}

Let $\Gamma$ be one of $\Gamma_\En=\widetilde\Orth^+(T_\En)$, $\Gamma_\En^K=\Orth(T_\En)$ and $\gent$. Let $R_\Gamma$ be the restriction image of @def:gamma-co-groups, identified in @prop:gamma-co-images, and put
$$
\Gamma^+=\Gamma\cap\Orth^+(T_\En),\qquad
R_\Gamma^+=R_\Gamma\cap\Orth^+(T_\Co),\qquad
F_\Co^\Gamma=D_{T_\Co}^+/R_\Gamma^+.
$$
The embedding $\eta$ of @lem:primitive_embedding_eta induces a finite map
$$
f^\Gamma:F_\Co^\Gamma\longrightarrow D_{T_\En}^+/\Gamma^+.
$$
Its image is the Heegner divisor $(\mch_{-2}\cap D_{T_\En}^+)/\Gamma^+$, and it is birational onto that image. Hence $F_\Co^\Gamma$ is the normalization of that divisor.

:::

::: {.proof}

Restriction carries $\Stab_{\Gamma^+}(\delta)$ onto $R_\Gamma^+$: a lift fixing the negative vector $\delta$ preserves the chosen component precisely when its restriction to $\delta^\perp$ does, because the positive two-plane has the same orientation in both lattices. Hence @prop:gamma-co-images and the descent criterion (@rmk:descent-of-an-equivariant-inclusion) define $f^\Gamma$. The setwise stabilizer of $T_\Co$ is $\Stab_{\Gamma^+}(\ZZ\delta)$. Its restriction has exactly the same image: the reflection $s_\delta$ is integral, acts trivially on the discriminant group, and is spinor-positive because $\delta^2=-2$; hence it belongs to each of the three positive groups. If $g\delta=-\delta$, then $s_\delta g$ fixes $\delta$ and has the same restriction to $T_\Co$. The target is the period quotient $D_{T_\En}^+/\Gamma^+$ and not the complement $(D_{T_\En}^+\sm\mch_{-2})/\Gamma^+$ of @sec-moduli-construction. The full orthogonal group of $T_\En$ has one orbit of square-$-2$ vectors by the paragraph following [@AEGS25, Definition 2.7, p. 587], which cites Nikulin’s Theorem 2.13 in reference [37]. The vector stabilizer of $\delta$ maps onto $\Orth(q_{T_\En})$: @prop:gamma-co-images(2) and its Step 2 identify its restrictions with all of $\Orth(T_\Co)$ and identify the discriminant action through the characteristic complement $A^0\cong A_{T_\En}$; surjectivity follows from [@Nik80, Theorem 3.6.3] for the even indefinite $2$-elementary $T_\Co$. Given a full-group transporter of $\delta$ to another root, multiply on the right by a vector-stabilizing lift of the inverse discriminant action. Then correct its component, if necessary, by minus the identity on the orthogonal summand $U(2)$ and identity elsewhere in $T_\En$. This fixes $\delta$, is trivial on the discriminant group and reverses the component. Thus the positive discriminant kernel already acts transitively on these roots, and is contained in each $\Gamma^+$. Consequently the image of the one mirror quotient is the entire Heegner divisor $(\mch_{-2}\cap D_{T_\En}^+)/\Gamma^+$, not its complement. Nothing below uses more about $R_\Gamma^+$ than that it is this image, so the argument runs for each $\Gamma$. It has three steps: finiteness of the fibres, properness, and generic injectivity.

Fibres.
For $x = [\omega]\in\bD(T_\En)$ let $T(x)$ be the smallest primitive sublattice of $T_\En$ whose complexification contains $\omega$, namely $T(x)\definedas\bigl(T_\En\intersect\omega^{\perp_{T_\En\tensor_\ZZ\CC}}\bigr)^{\perp T_\En}$.
For a primitive sublattice $M\leq T_\En$ of signature $(2,\ast)$ one has $x\in\bD(M)$ if and only if $T(x)\iscontainedin M$.

Fix $y\in D_{T_\En}^+/\Gamma^+$ and a lift $\tilde y\in\bD(T_\En)$.
A point of $\inverseof{f^{\Gamma}}(y)$ is an $R_\Gamma^+$-orbit of a point $x = g\tilde y$ with $g\in\Gamma^+$ and $x\in\bD(T_\Co)$.
Writing $M'\definedas \inverseof{g}(T_\Co)$, that last condition says $T(\tilde y)\iscontainedin M'$.
Now $M'^{\perp T_\En} = \inverseof{g}(\ZZ\delta) = \ZZ v$ with $v^2 = -2$, and $v\perp T(\tilde y)$.
The space $T(\tilde y)\tensor_\ZZ\RR$ contains a positive definite plane and $T_\En$ has signature $(2,10)$, so $T(\tilde y)^{\perp T_\En}$ is negative definite and contains only finitely many vectors of square $-2$.
Each such $v$ determines $M' = v^{\perp T_\En}$, so only finitely many $M'$ occur.
For a fixed $M'$ the elements $g$ with $\inverseof{g}(T_\Co) = M'$ form one left orbit under $\Stab_{\Gamma^+}(\ZZ\delta)$: for two such $g,g'$ the element $g'g^{-1}$ preserves $T_\Co$, hence preserves its perpendicular line. The restriction of this stabilizer is $R_\Gamma^+$ by the sign correction above; the corresponding points $x$ therefore form a single $R_\Gamma^+$-orbit.
Hence $\inverseof{f^{\Gamma}}(y)$ is finite, of cardinality at most half the number of $(-2)$-vectors of $T(\tilde y)^{\perp T_\En}$.

Properness and finiteness.
By @lem:locally_closed_embedding_BB, the map $f^{\Gamma}$ extends to a morphism $\bar f^{\Gamma}\colon\overline{F^{\Gamma}_\Co}^{\operatorname{BB}}\to \overline{D_{T_\En}^+/\Gamma^+}^{\operatorname{BB}}$ of projective varieties, which is therefore proper.
A boundary component of $\overline{F^{\Gamma}_\Co}^{\operatorname{BB}}$ is indexed by a primitive isotropic sublattice $I\leq T_\Co$ of rank $1$ or $2$, and the saturation of $I$ in $T_\En$ is again primitive isotropic of the same rank.
So $\bar f^{\Gamma}$ carries boundary to boundary, giving $\inverseof{\bar f^{\Gamma}}(D_{T_\En}^+/\Gamma^+) = F^{\Gamma}_\Co$, and $f^{\Gamma}$ is proper because properness is stable under base change.
A proper morphism with finite fibres is finite ([@stacks-02LS]), so $f^{\Gamma}$ is finite.
Let $Z\definedas f^{\Gamma}(F^{\Gamma}_\Co)$, which is closed because a finite morphism is closed.

Generic injectivity.
A proper primitive sublattice $S\subsetneq T_\Co$ of signature $(2,\ast)$ cuts out a proper closed analytic subset (@def:closed-analytic-subset) $\bD(S)\subsetneq\bD(T_\Co)$, and there are countably many such $S$.
So the set of $x\in\bD(T_\Co)$ with $T(x) = T_\Co$ is the complement of countably many proper closed analytic subsets, hence dense.
For such an $x$ the fibre computation allows only $M' = T_\Co$: one has $T_\Co = T(x)\iscontainedin M'$ with both primitive of rank $11$.
The fibre through $x$ is therefore a single point.
Over $\CC$ the finite dominant map onto the reduced irreducible image $Z$ has separable generic field extension. On a nonempty Zariski open subset of $Z$ it is finite étale of degree equal to that field degree (generic flatness and removal of the branch locus). The inverse image of this open is nonempty and open in the irreducible source, so it meets the analytically dense locus above. Its fibre has exactly one point there, whence the degree is one. The equality of function fields proves birationality. The displayed quotients use the chosen components and their positive acting groups throughout.

Finally $F^{\Gamma}_\Co$ is normal, being the quotient of a bounded symmetric domain by a properly discontinuous group of automorphisms.
A finite birational morphism from a normal variety onto a reduced irreducible variety is its normalization, so $F^{\Gamma}_\Co$ is the normalization of $Z$.
:::

::: {.remark #rmk:normalization-enriques-analogue title="The Enriques case"}

For Enriques surfaces, $\fentwo$ is the normalization of a closed subvariety of $\fttz$ [@AEGS25 Lem. 2.8].
:::

::: {.remark #rmk:descent-of-an-equivariant-inclusion title="What the stabilizer statement has to supply"}

The stabilizer step of @thm:normalization is one instance of a criterion for descending a map to a pair of quotients, and the criterion has a weak form and a strong one that are worth separating.
Let $f\colon A\injects B$ be an inclusion of sets, with groups $G_A$ and $G_B$ acting on $A$ and on $B$.
A map of orbit sets $\bar f\colon G_A\backslash A\too G_B\backslash B$ is well defined as soon as $f$ carries orbits into orbits: for every $x\in A$ and every $g_A\in G_A$ there must be some $g_B\in G_B$, allowed to depend on both $x$ and $g_A$, with $g_B f(x) = f(g_A x)$.
That is all a set-theoretic descent needs, and it is strictly weaker than an equivariance statement.
The strong form is a uniform assignment, for instance a homomorphism $G_A\too G_B$ with $f\circ g_A = g_B\circ f$ for all $g_A$ at once.
It is not necessary for $\bar f$ to exist, but it is what the geometric statements here use: it makes $f$ equivariant rather than merely orbit-compatible, it is what identifies quotients rather than just producing a map between them, and it is what any comparison of stabilizers or of orbit decompositions has to stand on.
For the case at hand, $A = \bD(T_\Co)$ with $G_A = R_\Gamma$ of @def:gamma-co-groups and $B = \bD(T_\En)$ with $G_B = \Gamma$, and what @prop:gamma-co-images supplies is the strong form, with equality: restriction of $\Stab_{\Gamma}(\delta)$ to $T_\Co$ is exactly $R_\Gamma$, so $g_A\mapsto g_A\oplus\id_{\ZZ\delta}$ is a genuine homomorphism and $f^{\Gamma}$ is $G_A$-equivariant, not merely orbit-compatible.
On the stabilizer of the sublattice $T_\Co$ the kernel of restriction is $\{1, s_\delta\}$, where $s_\delta$ is the reflection in the $(-2)$-vector $\delta = \tilde e - \tilde f$, which fixes $T_\Co$ pointwise and negates $\delta$. On $\Stab_\Gamma(\delta)$ restriction is injective, and the equivariant assignment is its inverse, the extension that fixes $\delta$.
Equality of the images does not give injectivity of $\bar f$: two $G_A$-orbits may still be carried into one $G_B$-orbit, and it is the point of $\bD(T_\Co)$ lying on a second translate $\inverseof{g}(T_\Co)$ that the fibre count has to control.
:::
