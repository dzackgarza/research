# Stabilizers of primitive vectors {#sec-primitive-vector-stabilizers}

A Schreier family over a generating set of $\Orth(L)$ does not generate $\Stab_{\Orth(L)}(v)$: the $\Orth(L)$-orbit of a primitive vector is infinite, so the index $[\Orth(L):\Stab_{\Orth(L)}(v)]$ is infinite and the orbit-stabilizer argument that produces a finite family for a finite-index subgroup does not apply.
This page proves what does generate it, for an arbitrary even indefinite integral lattice $L$ (@def:even-lattice) and an arbitrary primitive $v\in L$ (@def:primitive-embedding), with no hypothesis on the divisibility (@def:lattice-divisibility) in the isotropic case.
The answer has two layers: an explicitly computed lattice of Eichler transvections (@def:eichler-siegel), and the lifts of a Schreier family for an explicit finite-index subgroup of the orthogonal group of the orthogonal complement.
The isotropic case is @thm:isotropic-stabilizer-kernel, @prop:isotropic-stabilizer-image and @thm:isotropic-stabilizer-generators; the anisotropic case is @thm:anisotropic-stabilizer-image and @thm:anisotropic-stabilizer-generators.
The analogue of the isotropic factorization for an isotropic *plane*, where the unipotent radical carries two Eichler parameters instead of one and the Levi part is normalized by the plane rather than by one vector, is a computation for $B=U\perp U\perp\generators{-1}^{7}$ at @thm:coble-plane-stabilizer-image(1); this page is the general statement for a single primitive vector.

## A general generating family for the orthogonal group

Throughout this section $M$ is a nondegenerate even integral lattice and $B$ is its Gram matrix in a selected $\ZZ$-basis. There is no hyperbolic-splitting hypothesis.

::: {.lemma #lem:definite-orthogonal-enumeration title="Exact enumeration in the definite case"}

If $M$ is definite of rank $r$, then $\Orth(M)$ is finite and its elements can be enumerated exactly. More precisely, replace $B$ by $-B$ if necessary so that $B$ is positive definite. The image of the $j$-th basis vector under an isometry satisfies
$$
|x_i|\le \left\lfloor\sqrt{B_{jj}(B^{-1})_{ii}}\right\rfloor .
$$
Enumerating these integral boxes and retaining the matrices $g$ with $g^TBg=B$ therefore returns a finite generating set $S_{\mathrm{def}}(M)$ of $\Orth(M)$.
:::

::: {.proof}

The displayed bounds are @prop:definite-coordinate-bound. There are finitely many candidate images of the selected basis. Every isometry occurs among them, and the matrix equation selects exactly the isometries; it also implies $\det(g)^2=1$. Thus the returned set is all of the finite group $\Orth(M)$, not merely a spanning subset.
:::

::: {.lemma #lem:indefinite-binary-orthogonal-generators title="An explicit binary indefinite generating family"}

Suppose that $M$ is indefinite of rank $2$, and write
$$
B=\begin{pmatrix}2a&b\\b&2c\end{pmatrix},\qquad
q(x,y)=ax^2+bxy+cy^2 .
$$
Put $k=\gcd(a,b,c)$, $q_0=q/k=a_0x^2+b_0xy+c_0y^2$, and $D=b_0^2-4a_0c_0>0$. Then $\Orth(M)=\Orth(q_0)$, and the following finite procedure returns a generating set $S_{\mathrm{bin}}(M)$.

1. **Square discriminant.** If $D$ is a square, transport $q_0$ by a computable element of $\GL_2(\ZZ)$ so that $q_0=y\ell$ with $\ell=b'x+c'y$ and $\gcd(b',c')=1$. For each $\varepsilon=\pm1$, solve the two linear systems
   $$
   (g^*y,g^*\ell)=(\varepsilon y,\varepsilon\ell),\qquad
   (g^*y,g^*\ell)=(\varepsilon\ell,\varepsilon y).
   $$
   Retain the integral solutions and transport them back. These at most four matrices are all of $\Orth(q_0)$.
2. **Non-square discriminant.** Compute the fundamental solution $(t,u)$, with $t>0$ and with $u>0$ minimal, of the Pell equation $t^2-Du^2=4$ by binary-form reduction, and put
   $$
   A(t,u)=\begin{pmatrix}
   (t-b_0u)/2&-c_0u\\
   a_0u&(t+b_0u)/2
   \end{pmatrix}.
   $$
   Buchmann–Vollmer, *Binary Quadratic Forms*, Proposition 6.12.7, as quoted by [Uludağ–Zeytin–Durmuş, §4, eqs. (2)–(4)](https://www.numdam.org/item/JTNB_2017__29_2_445_0.pdf), identifies the fundamental proper automorphism by this minimality condition and gives the displayed parametrization of all proper automorphisms. Thus the proper automorphism group is $\langle-\id,A(t,u)\rangle$.
   To decide whether there is an improper automorphism, put $J=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and compare the reduction cycles of $q_0$ and $q_0\circ J$ using Conway–Sloane [@CS10, Chap. 15, §3.1, Thm. 1]. If they coincide, the tracked unimodular transformations give $H\in\SL_2(\ZZ)$ with $H^T B_0H=J^TB_0J$, where $B_0=B/k$; set $R=HJ$. Then
   $$
   S_{\mathrm{bin}}(M)=\{-\id,A(t,u)\}\cup\theset{R:\text{such an }H\text{ exists}},
   $$
   where the last set has at most one element. Transport the matrices to the selected basis of $M$ if the reduction used another basis.

In both cases $S_{\mathrm{bin}}(M)$ generates $\Orth(M)$.
:::

::: {.proof}

Scaling by $k$ does not change the isometry group. In the square-discriminant case, primitive integral isotropic vectors exist, and extending one to a basis gives the displayed factorization. Gauss's lemma says that $y$ and $\ell$ are primitive irreducible linear polynomials. An integral automorphism must permute these two factors up to signs, and preservation of their product forces the same sign on both. The four systems therefore exhaust the group; in particular it is finite.

In the non-square case, $q_0$ is primitive, as required by the cited Pell parametrization. Its proper automorphism group is infinite cyclic modulo $\pm\id$, and the cited proposition selects a generator by the least positive Pell second coordinate. Every automorphism of determinant $+1$ is taken care of by $-\id$ and $A(t,u)$. If $g$ has determinant $-1$, then $H=gJ$ has determinant $+1$ and $H^TB_0H=J^TB_0J$, so the cycle comparison finds an $H$. Conversely, such an $H$ gives $R^TB_0R=B_0$ for $R=HJ$, with $\det R=-1$. Thus the improper elements are either empty or the single coset $R\langle-\id,A(t,u)\rangle$. The cycle theorem applies because $\det B_0=-D$ is nonzero and not a square, and its tracked steps are integral unimodular transformations.
:::

::: {.lemma #lem:li-margulis-generating-box title="The Li–Margulis generating box"}

Suppose that $M$ has rank $r\ge3$ and write $\|B\|_\infty=\max_{i,j}|B_{ij}|$. There is a computable constant $C_r$, depending only on $r$, such that
$$
S_{\mathrm{LM}}(M)=\theset{g\in\Mat_r(\ZZ):\ g^TBg=B,\quad
\|g\|_\infty<C_r|\det B|^{r^6}\|B\|_\infty^{3r^4}}
$$
is finite and generates $\Orth(M)$.
:::

::: {.proof}

Since $B$ is integral, symmetric and nondegenerate, Li–Margulis [@LM16b, Theorem 2] applies with $n=r$. It asserts precisely that this set generates. Their §1.7 states that the dimensional constants can be evaluated from the argument, and their appendix supplies the compact set needed for the one constant singled out there. Hence the bound can be evaluated algorithmically from $r$. The set is finite because it is contained in a finite matrix box, and the congruence test is exact. Neither isotropy nor an integral split hyperbolic plane is a hypothesis of their theorem.
:::

::: {.theorem #thm:even-orthogonal-group-generators title="A computable finite generating family for every even orthogonal group"}

Define $S(M)$ as follows: the empty set for rank zero; $S_{\mathrm{def}}(M)$ from @lem:definite-orthogonal-enumeration if $M$ is definite; $S_{\mathrm{bin}}(M)$ from @lem:indefinite-binary-orthogonal-generators if $M$ is indefinite of rank $2$; and $S_{\mathrm{LM}}(M)$ from @lem:li-margulis-generating-box if $M$ is indefinite of rank at least $3$. Then $S(M)$ is finite, computable from the Gram matrix of $M$, and
$$
\Orth(M)=\langle S(M)\rangle .
$$
:::

::: {.proof}

A nondegenerate form of positive rank is definite or indefinite. Rank one is definite, so the four items exhaust every possibility. The three preceding lemmas prove each one.
:::

::: {.lemma #lem:finite-image-schreier-transversal title="A computable Schreier transversal in a finite quotient"}

Let $G$ be generated by a finite set $S$, let $\varrho:G\to F$ be a homomorphism to a finite group, and let $H=\varrho^{-1}(D)$ for a subgroup $D\le F$. Put $X=S\cup S^{-1}$. Enumerate $F$ from $\varrho(X)$ and breadth-first traverse the right-coset graph $D\backslash F$, with an edge $C\mapsto C\varrho(x)$ for $x\in X$. Store a word $t_C$ in $X$ lifting a representative of each reached coset, with $t_D=1$. Then $T=\{t_C:C\in D\backslash F\}$ is a right transversal for $H$ in $G$, and
$$
H=\left\langle t_Cx\,t_{C\varrho(x)}^{-1}\ \middle|\ C\in D\backslash F,\ x\in X\right\rangle .
$$
:::

::: {.proof}

Because $S$ generates $G$, $\varrho(X)$ generates $F$, so the traversal reaches every right coset. If $C=Df$, then $C\varrho(x)=Df\varrho(x)$ is independent of $f$, hence the graph is well defined. The displayed products lie in $H$ because the two endpoint cosets agree. They are the Schreier family associated with the inverse-closed generating alphabet $X$ and the transversal $T$; the ordinary Schreier telescope proves generation.
:::

## The isotropic case

::: {.notation #not:primitive-vector-stabilizer-data title="Data of a primitive isotropic vector" defines="$d$; $M_v$; $K_v$; $\rho_v$; $U_v$; $\overline G_v$"}

Let $L$ be a nondegenerate (@def:metric-dual) even integral lattice (@def:even-lattice) of rank $n$, and let $v\in L$ be primitive (@def:primitive-embedding) and isotropic (@def:orthogonal-complement), $v^2=0$.
Put
$$
d\definedas\divisibility_L(v),\qquad M_v\definedas v^{\perp L},\qquad K_v\definedas M_v/\ZZ v .
$$
By @def:lattice-divisibility there is $f\in L$ with $(v,f)=d$, and then
$$
L=M_v\oplus\ZZ f
$$ {#eq-isotropic-complement-splitting}
as abelian groups: $M_v\cap\ZZ f=0$ because $(v,f)=d\ne0$, and $x-(v,x)f/d\in M_v$ for every $x\in L$.
Write
$$
\rho_v\colon\Stab_{\Orth(L)}(v)\too\Orth(K_v),\qquad
U_v\definedas\ker\rho_v,\qquad
\overline G_v\definedas\im\rho_v .
$$
An element of $\Stab_{\Orth(L)}(v)$ preserves $M_v$ and the line $\ZZ v\subseteq M_v$, so $\rho_v$ is a well-defined homomorphism of groups (@def:group).
:::

::: {.lemma #lem:isotropic-complement-structure title="The orthogonal complement of a primitive isotropic vector"}

With the notation of @not:primitive-vector-stabilizer-data, $M_v$ is primitive of rank $n-1$ in $L$, its radical (@def:two-witnesses) is $\ZZ v$, and $K_v$ is an even integral lattice of rank $n-2$ with nondegenerate polarization, so $A_{K_v}=K_v^\#/K_v$ (@def:metric-dual) is finite.
Moreover $\ZZ v$ is primitive in $M_v$.
:::

::: {.proof}

The functional $\beta_L(v,-)\colon L\to\ZZ$ has image $d\ZZ$, so its kernel $M_v$ has rank $n-1$ and $L/M_v\cong d\ZZ$; in particular $M_v$ is primitive in $L$.
The radical of the restriction of $\beta_L$ to $M_v$ is $(M_{v,\QQ})^{\perp}\cap M_v$, and the orthogonal complement of $M_{v,\QQ}$ in $L_\QQ$ is $\QQ v$ because $M_v$ has rank $n-1$ and $L$ is nondegenerate; so the radical is $\QQ v\cap L=\ZZ v$, by primitivity of $v$.
Again by primitivity, $\QQ v\cap M_v=\ZZ v$, so $\ZZ v$ is primitive in $M_v$ and $K_v$ is torsion-free of rank $n-2$.
The polarization of $K_v$ is the restriction of $\beta_L$ to $M_v$ modulo its radical, hence integral and nondegenerate, and its values are even because $L$ is even and $v^2=0$.

:::

::: {.proposition #prop:orthogonal-group-of-the-complement title="The orthogonal group of the degenerate complement"}

With the notation of @not:primitive-vector-stabilizer-data, every isometry of $M_v$ preserves $\ZZ v$ and induces an isometry of $K_v$, and
$$
\Orth(M_v)\cong\Hom(K_v,\ZZ v)\rtimes\qty{\Aut(\ZZ v)\times\Orth(K_v)} ,
$$
the normal factor $\Hom(K_v,\ZZ v)$ consisting of the maps $y\mapsto y+\lambda(y)v$.
The subgroup fixing $v$ is $\Hom(K_v,\ZZ v)\rtimes\Orth(K_v)$.
:::

::: {.proof}

This is @prop:orthogonal-group-degenerate applied to $M_v$, whose radical is $\ZZ v$ and whose nondegenerate quotient is $K_v$ by @lem:isotropic-complement-structure.
The subgroup fixing $v$ is the preimage of $\{\id_{\ZZ v}\}\times\Orth(K_v)$ under the displayed isomorphism.

:::

::: {.lemma #lem:isotropic-kernel-rational title="The rational kernel is the Eichler transvection group"}

Let $V\definedas L_\QQ$, let $e\definedas v$, and let $K_{v,\QQ}\definedas M_{v,\QQ}/\QQ v$.
Then
$$
\ker\qty{\Stab_{\Orth(V)}(e)\too\Orth(K_{v,\QQ})}=\theset{t(e,a)\mid a\in K_{v,\QQ}},
$$
and $a\mapsto t(e,a)$ is an isomorphism of $K_{v,\QQ}$ onto that kernel.
Its inverse sends $g$ to the class modulo $\QQ e$ of the unique $a\in e^{\perp V}$ whose transvection agrees with $g$ on $e^{\perp V}$.
:::

::: {.proof}

Let $a\in K_{v,\QQ}$ and let $a'\in e^{\perp V}$ be a representative.
By [@GHS08, §3.1, Lem. 3.1, eq. (4)] the transvection
$$
t(e,a')(x)=x-(a',x)e+(e,x)a'-\tfrac12(a',a')(e,x)e
$$
is the unique isometry of $V$ whose restriction to $e^{\perp V}$ is $x\mapsto x-(a',x)e$; it fixes $e$, and it acts as the identity on $e^{\perp V}/\QQ e$.
Replacing $a'$ by $a'+ce$ does not change $(a',x)$ for $x\in e^{\perp V}$, so $t(e,a')$ depends only on $a$, and the uniqueness statement makes $a\mapsto t(e,a)$ well defined with $t(e,0)=\id$.
Multiplicativity $t(e,a)t(e,b)=t(e,a+b)$ is [@GHS08, §3.1, eq. (5)].

Conversely let $g$ fix $e$ and act as the identity on $e^{\perp V}/\QQ e$.
Then $g(x)-x\in\QQ e$ for $x\in e^{\perp V}$, and $c(x)$ defined by $g(x)=x+c(x)e$ is a $\QQ$-linear functional on $e^{\perp V}$ with $c(e)=0$.
The restriction of the form to $e^{\perp V}$ has radical exactly $\QQ e$ and $V$ is nondegenerate, so the induced pairing identifies $e^{\perp V}/\QQ e$ with its dual; hence there is a unique $a\in e^{\perp V}/\QQ e$ with $c(x)=-(a,x)$ for all $x\in e^{\perp V}$.
Then $g$ and $t(e,a)$ agree on $e$ and on $e^{\perp V}$, and an isometry of $V$ is determined by its restriction to $e^{\perp V}$ together with the image of $e$, as in the first step of the proof of [@GHS08, §3.1, Lem. 3.1].

:::

::: {.theorem #thm:isotropic-stabilizer-kernel title="The kernel of the isotropic stabilizer is an explicitly computed transvection lattice"}

Let $v\in L$ be primitive isotropic, let $d=\divisibility_L(v)$, let $f\in L$ satisfy $(v,f)=d$, and let $a\in K_{v,\QQ}=M_{v,\QQ}/\QQ v$.
Then $t(v,a)\in\Orth(L)$ if and only if $a$ has a representative $\tilde a\in M_{v,\QQ}$ with
$$
(\tilde a,M_v)\subseteq\ZZ,\qquad d\tilde a-\left[(\tilde a,f)+\tfrac12d(\tilde a,\tilde a)\right]v\in L .
$$ {#eq-isotropic-integrality}
Equivalently, $a=\tfrac1dm+\QQ v$ for some $m$ in
$$
\tilde P_v\definedas\theset{m\in M_v\mid (m,M_v)\subseteq d\ZZ,\ (m,f)+\tfrac12m^2\in d\ZZ}.
$$
Moreover $\tilde P_v$ is a subgroup of $M_v$ containing $dM_v$ and $\ZZ v$, with $\tilde P_v\cap\QQ v=\ZZ v$, so
$$
P_v\definedas\tilde P_v/\ZZ v
$$
is free abelian of rank $n-2$ and
$$
U_v=\ker\rho_v=\theset{t(v,a)\mid a\in P_v}\cong P_v
$$
under $a\mapsto t(v,a)$.
Finally $K_v\subseteq P_v$ and
$$
P_v/K_v\cong\tilde P_v/(dM_v+\ZZ v),
$$ {#eq-isotropic-kernel-index}
so $[P_v:K_v]$ divides $d^{n-2}$; in particular $P_v=K_v$ when $d=1$.
:::

::: {.proof}

*The formula.* By [@GHS08, §3.1, eq. (4)], for a representative $\tilde a\in M_{v,\QQ}$ of $a$ and $x\in L$,
$$
t(v,a)(x)=x-(\tilde a,x)v+(v,x)\tilde a-\tfrac12(\tilde a,\tilde a)(v,x)v .
$$ {#eq-isotropic-transvection-formula}
The right-hand side does not depend on the representative: replacing $\tilde a$ by $\tilde a+ce$ changes it by $-(ce,x)v+(v,x)ce=0$.
It suffices to evaluate it on $M_v$ and on $f$, because $M_v\cup\{f\}$ generates $L$ over $\ZZ$ by @eq-isotropic-complement-splitting and $t(v,a)$ is $\QQ$-linear.

*On $M_v$.* Here $(v,x)=0$, so @eq-isotropic-transvection-formula reads $t(v,a)(x)=x-(\tilde a,x)v$, and $(\tilde a,x)$ is independent of the representative.
Since $v$ is primitive, $\QQ v\cap L=\ZZ v$, so $x-(\tilde a,x)v\in L$ for every $x\in M_v$ exactly when $(\tilde a,M_v)\subseteq\ZZ$.

*On $f$.* Here $(v,f)=d$, so @eq-isotropic-transvection-formula reads
$$
t(v,a)(f)=f+d\tilde a-\left[(\tilde a,f)+\tfrac12d(\tilde a,\tilde a)\right]v .
$$
This is one condition, not two: the coefficient of $\tilde a$ and the multiple of $v$ must be integral together, and since $v$ is isotropic a fractional part of one can be cancelled by the other.
So $t(v,a)(f)\in L$ exactly when the second condition of @eq-isotropic-integrality holds, and it does not decompose into separate integrality of $(\tilde a,f)$ and of $\tfrac12d(\tilde a,\tilde a)$; @ex:isotropic-integrality-pairing records the smallest failure of that stronger reading.

*The conditions.* Adding the two paragraphs, $t(v,a)(L)\subseteq L$ if and only if @eq-isotropic-integrality holds.
That condition is invariant under $a\mapsto-a$, with representative $-\tilde a$, so it holds if and only if it holds for $-a$, and since $t(v,a)^{-1}=t(v,-a)$ this is equivalent to $t(v,a)\in\Orth(L)$.

*The equivalent form.* Assume @eq-isotropic-integrality and put $\lambda\definedas(\tilde a,f)+\tfrac12d(\tilde a,\tilde a)$ and $m\definedas d\tilde a-\lambda v$. Then $m\in L$ and $(m,v)=d(\tilde a,v)-\lambda(v,v)=0$, so $m\in M_v$; further $m/d=\tilde a-\tfrac{\lambda}{d}v\equiv a\bmod\QQ v$ and
$$
(m,M_v)=d(\tilde a,M_v)-\lambda(v,M_v)\subseteq d\ZZ .
$$
Because $v^2=0$ and $(\tilde a,v)=0$ we have $(d\tilde a-\lambda v)^2=d^2(\tilde a,\tilde a)$, hence
$$
(m,f)+\tfrac12m^2=d(\tilde a,f)-\lambda d+\tfrac12d^2(\tilde a,\tilde a)=d\left[(\tilde a,f)+\tfrac12d(\tilde a,\tilde a)\right]-d\lambda=0\in d\ZZ .
$$
So $m\in\tilde P_v$ and $a=\tfrac1dm+\QQ v$.

Conversely let $a=\tfrac1dm+\QQ v$ with $m\in\tilde P_v$ and take $\tilde a\definedas\tfrac1dm$. Then $(\tilde a,M_v)=\tfrac1d(m,M_v)\subseteq\ZZ$, and
$$
d\tilde a-\left[(\tilde a,f)+\tfrac12d(\tilde a,\tilde a)\right]v=m-\frac{(m,f)+\tfrac12m^2}{d}\,v\in L ,
$$
because the coefficient of $v$ is an integer by hypothesis and $v\in L$.
So @eq-isotropic-integrality holds, and the two displayed conditions are equivalent.

*The lattice $\tilde P_v$.* If $m_1,m_2\in\tilde P_v$ then $(m_1+m_2,M_v)\subseteq d\ZZ$, and $(m_1,m_2)\in(m_1,M_v)\subseteq d\ZZ$ together with
$$
(m_1+m_2,f)+\tfrac12(m_1+m_2)^2=\left[(m_1,f)+\tfrac12m_1^2\right]+\left[(m_2,f)+\tfrac12m_2^2\right]+(m_1,m_2)
$$
shows that the second condition is additive as well; so $\tilde P_v$ is a subgroup.
It contains $dM_v$: for $m\in M_v$ one has $(dm,M_v)\subseteq d\ZZ$, and $(dm,f)+\tfrac12(dm)^2=d\left[(m,f)+\tfrac12dm^2\right]\in d\ZZ$ because $(m,f)\in\ZZ$ and $\tfrac12dm^2\in\ZZ$ as $m^2$ is even.
It contains $\ZZ v$: $(v,M_v)=0$ and $(v,f)+\tfrac12v^2=d$.
Hence $\tilde P_v$ has rank $n-1$, and $\tilde P_v\cap\QQ v=\ZZ v$: an element of the intersection is $\lambda v$ with $(\lambda v,f)+\tfrac12(\lambda v)^2=\lambda d\in d\ZZ$, so $\lambda\in\ZZ$.
So $P_v$ is free of rank $n-2$, and $M_v\subseteq\tfrac1d\tilde P_v$ because $dM_v\subseteq\tilde P_v$; this is the inclusion $K_v\subseteq P_v$.

*The isomorphism.* By @lem:isotropic-kernel-rational the map $a\mapsto t(v,a)$ is injective on $K_{v,\QQ}$, hence on $P_v$.
An element $t(v,a)$ with $a\in P_v$ is integral by the equivalence above and acts as $x\mapsto x-(\tilde a,x)v$ on $M_v$, hence trivially on $K_v$; so it lies in $U_v$.
Conversely an element of $U_v$ is $t(v,a)$ for a unique $a\in K_{v,\QQ}$ by @lem:isotropic-kernel-rational, and it is integral, so $a\in P_v$.
Therefore $U_v=\{t(v,a)\mid a\in P_v\}\cong P_v$.

*The index.* The composite $\tilde P_v\to P_v\to P_v/K_v$ sends $m$ to the class of $\tfrac1dm$ modulo $M_v+\QQ v$, and its kernel is $\tilde P_v\cap(dM_v+\QQ v)=dM_v+\ZZ v$: the inclusion $\supseteq$ is clear, and an element of $\tilde P_v$ lying in $dM_v+\QQ v$ differs from an element of $dM_v$ by an element of $\tilde P_v\cap\QQ v=\ZZ v$.
This proves @eq-isotropic-kernel-index. The right-hand quotient is a subquotient of $M_v/(dM_v+\ZZ v)$, of order $d^{n-1}/d=d^{n-2}$, so $[P_v:K_v]$ divides $d^{n-2}$. For $d=1$ we have $dM_v+\ZZ v=M_v$, so $P_v=K_v$.

:::

::: {.corollary #cor:isotropic-kernel-basis title="A basis of the isotropic unipotent kernel"}

Let $m_1=v,m_2,\dots,m_{n-1}$ be a $\ZZ$-basis of $\tilde P_v$, which exists because $v$ is primitive in $\tilde P_v$.
Then
$$
t\left(v,\tfrac1dm_2\right),\ \dots,\ t\left(v,\tfrac1dm_{n-1}\right)
$$
is a $\ZZ$-basis of $U_v=\ker\rho_v$.
:::

::: {.proof}

The images of $m_2,\dots,m_{n-1}$ form a $\ZZ$-basis of $\tilde P_v/\ZZ v=P_v$, and $a\mapsto t(v,a)$ is an isomorphism $P_v\iso U_v$ by @thm:isotropic-stabilizer-kernel.

:::

::: {.remark #rem:isotropic-kernel-classical-case title="The divisibility-one case and the correction it needs"}

For $d=1$ the lattice $\tilde P_v$ is all of $M_v$: $(m,M_v)\subseteq\ZZ$ holds for every $m\in M_v$ because $L$ is integral, and $(m,f)+\tfrac12m^2\in\ZZ$ because $(m,f)\in\ZZ$ and $m^2$ is even.
So @thm:isotropic-stabilizer-kernel reduces to the classical statement that the kernel is $\{t(v,a)\mid a\in K_v\}\cong K_v$, generated by the Eichler transvections of @def:eichler-group.
For $d>1$ the kernel is strictly larger than $\{t(v,a)\mid a\in K_v\}$ whenever $dM_v+\ZZ v\ne M_v$, since then $K_v\subsetneq P_v$ with quotient of order dividing $d^{n-2}$; @ex:isotropic-kernel-grows and @ex:isotropic-integrality-pairing record the smallest cases, of index $2$ with $d=2$.
The transvections with $a\in K_v$ are always integral, necessarily, since $K_v\subseteq P_v$.
So a computation that tests only the classes $a\in K_v$ when $d>1$ undercounts the kernel, and one that tests the two terms of @eq-isotropic-integrality separately overcounts it (@ex:isotropic-integrality-pairing).
:::

::: {.proposition #prop:isotropic-stabilizer-image title="The exact image in the orthogonal group of the quotient"}

Let $v$ be primitive isotropic, let $f\in L$ satisfy $(v,f)=d$, and let $\kappa_v\in K_v^*$ be the functional $\kappa_v(y)\definedas(f,y)$.
Let $\kappa_v^*\in K_v^\#$ be the element with $(\kappa_v^*,y)=\kappa_v(y)$ for all $y\in K_v$, which exists and is unique because $K_v$ is nondegenerate and $\kappa_v$ is integral-valued on $K_v$, and let $\bar\kappa_v$ be its class in $A_{K_v}=K_v^\#/K_v$.
For $\psi\in\Orth(K_v)$ let
$$
\bar\nu_\psi\definedas\psi\kappa_v^*-\kappa_v^*\in K_v^\# ,
$$
which represents the functional $y\mapsto\kappa_v(\psi^{-1}y)-\kappa_v(y)$, and put
$$
\Phi_v(p)\definedas\kappa_v(p)+\tfrac12p^2\qquad(p\in K_v).
$$
Then $\psi\in\overline G_v$ if and only if the finite set
$$
\left(\bar\nu_\psi+dK_v^\#\right)\cap K_v
$$
contains an element $p$ with $\Phi_v(p)\in d\ZZ$.
:::

::: {.proof}

*Lifts of $\psi$.* By @prop:orthogonal-group-of-the-complement the isometries $h$ of $M_v$ with $h(v)=v$ and induced map $\psi$ on $K_v$ form a coset of $\Hom(K_v,\ZZ v)$; write $h(y)=\psi y+\lambda(y)v$ with $\lambda\in\Hom(K_v,\ZZ)$. Then $h^{-1}(y)=\psi^{-1}y-\lambda(\psi^{-1}y)v$.

*The extension condition.* Let $g$ be a $\QQ$-linear endomorphism of $L_\QQ$ that fixes $v$ and equals $h$ on $M_v$, and write $g(f)=f+p+\mu v$ with $p\in M_v$ and $\mu\in\QQ$; the class of $p$ in $K_v$ is well defined, because $p\mapsto p+\lambda v$ and $\mu\mapsto\mu-\lambda$ with $\lambda\in\ZZ$ give the same map. Since $M_v$ and $f$ span $L$, such a $g$ preserves $L$ exactly when $\mu\in\ZZ$.
The isometry conditions are, first, $(gf,gy)=(f,y)$ for all $y\in M_v$, which reads
$$
(p,hy)=(f,y)-(f,hy)\qquad\text{for all }y\in M_v ,
$$ {#eq-isotropic-image-linear}
and second $(gf,gf)=(f,f)$, which, since $(v,v)=(p,v)=0$, reads
$$
\mu=-\frac{(f,p)+\tfrac12p^2}{d} .
$$ {#eq-isotropic-image-mu}
Conversely, if $h\in\Orth(M_v)$ fixes $v$, if $p\in K_v$ satisfies @eq-isotropic-image-linear and if $\mu$ given by @eq-isotropic-image-mu is an integer, then the map $g$ equal to $h$ on $M_v$ and sending $f$ to $f+p+\mu v$ preserves $L$ and preserves the form on the generating set $M_v\cup\{f\}$ of $L_\QQ$, hence lies in $\Orth(L)$.

*Solving the linear condition.* Substitute $y=hz$ into @eq-isotropic-image-linear:
$$
(p,z)=(f,h^{-1}z)-(f,z)=\kappa_v(\psi^{-1}z)-\kappa_v(z)-d\lambda(\psi^{-1}z) .
$$
So the classes in $K_v$ satisfying it are exactly the elements of $K_v$ in the coset $\bar\nu_\psi+dK_v^\#$: as $\lambda$ runs over $\Hom(K_v,\ZZ)$ the element $\overline{\lambda\psi^{-1}}$ runs over the representatives of $K_v^\#/K_v$, so $d\overline{\lambda\psi^{-1}}$ runs over $dK_v^\#/dK_v$.
Hence $\psi$ admits a lift exactly when some $p$ in the displayed set satisfies $\Phi_v(p)\in d\ZZ$, by @eq-isotropic-image-mu.
The set is finite because $K_v\subseteq K_v^\#$ has finite index and $dK_v^\#\supseteq dK_v$.

:::

::: {.remark #rem:isotropic-image-lift-dependence title="The criterion quantifies over lifts, and a single lift will not do"}

Fixing one lift $h$ of $\psi$ and testing only the class $p$ that @eq-isotropic-image-linear produces from it is *not* a criterion for $\psi\in\overline G_v$; the criterion of @prop:isotropic-stabilizer-image quantifies over the whole coset $\bar\nu_\psi+dK_v^\#$, which is the set of classes produced by all lifts.
An example is $L=U(2)\perp\langle 2\rangle$: a basis $e,f,k$ with $e^2=f^2=(e,k)=(f,k)=0$, $(e,f)=2$ and $k^2=2$, and $v\definedas e$.
Then $d=2$, $M_v=\langle e,k\rangle$, $K_v=\langle k\rangle\cong\langle 2\rangle$ and $\kappa_v=0$, so $\bar\nu_\psi=0$ and the coset is $dK_v^\#=K_v$.
The lifts of $-\id_{K_v}$ are $h_c(k)=-k+ce$ for $c\in\ZZ$; the lift $h_c$ produces $p_h=-ck$, and $\Phi_v(p_h)=c^2$ by @prop:isotropic-stabilizer-image, which lies in $d\ZZ=2\ZZ$ exactly for $c$ even.
So the fixed-lift test rejects $-\id_{K_v}$ for $c$ odd, although $-\id_{K_v}\in\overline G_v$ by @cor:isotropic-stabilizer-split: the lift $h_0$ realises it.
:::

::: {.theorem #thm:isotropic-stabilizer-image-level title="The image has finite index, with an explicit congruence level"}

Let $R$ be a positive integer and let $\Gamma_v(R)\definedas\ker\qty{\Orth(K_v)\too\Orth(K_v/RK_v)}$ be the principal congruence subgroup (@def:discriminant-rep) of level $R$ of $\Orth(K_v)$.
Then $\Gamma_v(d)\subseteq\overline G_v$.
Consequently $\overline G_v$ has finite index in $\Orth(K_v)$, bounded by
$$
[\Orth(K_v):\overline G_v]\le\abs{\Orth(K_v/dK_v)},
$$
and $\overline G_v=\Orth(K_v)$ when $d=1$.
:::

::: {.proof}

Let $\psi\in\Gamma_v(d)$; then $\psi^{-1}y-y\in dK_v$ for all $y\in K_v$, so
$$
\nu_\psi(y)=\kappa_v(\psi^{-1}y)-\kappa_v(y)=\kappa_v(\psi^{-1}y-y)\in\kappa_v(dK_v)\subseteq d\ZZ .
$$
Hence $\bar\nu_\psi\in dK_v^\#$, the coset $\bar\nu_\psi+dK_v^\#$ contains $0$, and $\Phi_v(0)=0$; so $\psi\in\overline G_v$ by @prop:isotropic-stabilizer-image.
The index bound follows because $\Gamma_v(d)$ is the kernel of a homomorphism into the finite group $\Orth(K_v/dK_v)$.
For $d=1$ this gives $\overline G_v=\Orth(K_v)$.

:::

::: {.corollary #cor:isotropic-stabilizer-split title="The stabilizer is a semidirect product over a split hyperbolic plane"}

Assume that $\bar\kappa_v=0$ in $A_{K_v}$, which is independent of the choice of $f$ by @prop:isotropic-stabilizer-image.
Then $\overline G_v=\Orth(K_v)$ and
$$
\Stab_{\Orth(L)}(v)=U_v\rtimes\Orth(K_v),\qquad U_v\cong P_v ,
$$
the splitting $\psi\mapsto\id_{\ZZ v\oplus\ZZ f}\oplus\psi$ acting trivially on $\ZZ v\oplus\ZZ f$ and as $\psi$ on $K_v$.
If moreover $d=1$ then $\bar\kappa_v=0$ is the statement $L\cong U\perp K_v$, and $\Stab_{\Orth(L)}(v)\cong K_v\rtimes\Orth(K_v)$.
:::

::: {.proof}

If $\bar\kappa_v=0$ then $\kappa_v=0$ after the choice of a suitable $f$, hence $\kappa_v^*=0$, $\bar\nu_\psi=0$ for every $\psi$, and $\Phi_v(0)=0$ with $0\in dK_v^\#$; so $\overline G_v=\Orth(K_v)$ by @prop:isotropic-stabilizer-image.
With $(v,K_v)=(f,K_v)=0$ the module $L=\ZZ v\oplus\ZZ f\oplus K_v$ is an orthogonal direct sum of $\langle v,f\rangle$ and $K_v$, so the map fixing $v$ and $f$ and acting as $\psi$ on $K_v$ is an isometry of $L$; it is a homomorphism splitting $\rho_v$.
A splitting identifies the stabilizer with the semidirect product of the kernel $U_v$ and the image (@def:group).
For $d=1$ we have $P_v=K_v$ by @thm:isotropic-stabilizer-kernel, and $\ZZ v\oplus\ZZ f$ with $(v,f)=1$ and $v^2=0$ is a hyperbolic plane (@def:hyperbolic-plane) after replacing $f$ by $f-\tfrac12f^2v$, which changes neither $(v,f)$ nor the hypothesis $(f,K_v)=0$.

:::

::: {.theorem #thm:isotropic-stabilizer-generators title="A finite generating family for the isotropic stabilizer"}

Take $S=S(K_v)$ from @thm:even-orthogonal-group-generators and put $X=S\cup S^{-1}$. Let $r_d$ be reduction of $\Orth(K_v)$ on $K_v/dK_v$. The criterion of @prop:isotropic-stabilizer-image is invariant under $\Gamma_v(d)$, so $\overline G_v=r_d^{-1}(D_v)$ for an explicitly computable subgroup $D_v$ of the finite image $F_v=\im r_d$. Let $T$ and the Schreier elements $\sigma_{t,x}=tx\,\overline{tx}^{-1}$ be the output of @lem:finite-image-schreier-transversal for $(S,r_d,D_v)$. Let $g_{t,x}\in\Stab_{\Orth(L)}(v)$ be a lift of $\sigma_{t,x}$, constructed as in the proof of @prop:isotropic-stabilizer-image.
Then
$$
\Stab_{\Orth(L)}(v)=\left\langle U_v,\ g_{t,x}\ (t\in T,\ x\in X)\right\rangle ,
\qquad
\Stab_{\Orth(L)}(\ZZ v)=\left\langle\Stab_{\Orth(L)}(v),\ -\id_L\right\rangle ,
$$
and the second subgroup contains the first with index $2$. In particular, no definite-complement or hyperbolic-splitting hypothesis remains on $K_v$.
:::

::: {.proof}

If $\psi'=\psi\gamma$ with $\gamma\in\Gamma_v(d)$, then for $z\in K_v$ and $y=\psi^{-1}z$,
$$
\left(\psi(\gamma-\id)\kappa_v^*,z\right)
=\left(\kappa_v^*,(\gamma^{-1}-\id)y\right)\in d\ZZ ,
$$
because $(\gamma^{-1}-\id)K_v\subseteq dK_v$ and $\kappa_v^*\in K_v^\#$. Hence $(\psi'\kappa_v^*-\kappa_v^*)-(\psi\kappa_v^*-\kappa_v^*)=\psi(\gamma-\id)\kappa_v^*\in dK_v^\#$. Thus the coset in @prop:isotropic-stabilizer-image, and hence membership in $\overline G_v$, depends only on $r_d(\psi)$. This proves $\overline G_v=r_d^{-1}(D_v)$, where $D_v$ is computed by applying that finite membership test to the enumerated elements of $F_v$.
The elements $\sigma_{t,x}$ generate $\overline G_v$ by @lem:finite-image-schreier-transversal, since $S$ generates $\Orth(K_v)$ by @thm:even-orthogonal-group-generators and $T$ is its computed transversal.
The subgroup on the right of the first display maps onto $\langle\sigma_{t,x}\rangle=\overline G_v$ under $\rho_v$ and contains $\ker\rho_v=U_v$; hence it equals the full preimage of $\overline G_v$, which is $\Stab_{\Orth(L)}(v)$.
The element $-\id_L$ is an isometry of $L$ sending $v$ to $-v$, so $\Stab_{\Orth(L)}(\ZZ v)=\Stab_{\Orth(L)}(v)\cup(-\id_L)\Stab_{\Orth(L)}(v)$, and $-\id_L\notin\Stab_{\Orth(L)}(v)$ since $v\ne0$.

:::

::: {.corollary #cor:two-sided-transfer title="The two stabilizers generate each other"}

Let $u\definedas-\id_L$ and let $X\subseteq\Stab_{\Orth(L)}(\ZZ v)$ be a generating set with $X^{-1}=X$.
Put $X_0\definedas X\cap\Stab_{\Orth(L)}(v)$ and $X_1\definedas X\setminus X_0$, and for $x\in X$ let $\varepsilon(x)\in\{\pm1\}$ be the sign with $x(v)=\varepsilon(x)v$.
Then
$$
\Stab_{\Orth(L)}(v)=\left\langle X_0,\ \theset{xu,\ ux\mid x\in X_1},\ \theset{uxu\mid x\in X_0}\right\rangle .
$$
Together with @thm:isotropic-stabilizer-generators, which passes from a generating set of $\Stab_{\Orth(L)}(v)$ to one of $\Stab_{\Orth(L)}(\ZZ v)$, this shows that the two stabilizers generate each other.
:::

::: {.proof}

Every listed element fixes $v$: for $x\in X_0$ both $x$ and $u x u$ do, and for $x\in X_1$ one has $x(v)=-v$, so $(xu)(v)=x(-v)=v$ and $(ux)(v)=u(-v)=v$.
Conversely let $g\in\Stab_{\Orth(L)}(v)$ and write $g=y_1\cdots y_k$ with $y_i\in X$; put $g_i\definedas y_1\cdots y_i$ and $\eta_i\definedas\varepsilon(g_i)\in\{\pm1\}$, so $\eta_0=1$ and $\eta_k=\varepsilon(g)=1$, and let $\bar g_i\in\{\id,u\}$ be $u$ if $\eta_i=-1$ and $\id$ otherwise.
Then $y_i=\bar g_{i-1}^{-1}c_i\bar g_i$ with $c_i\definedas\bar g_{i-1}y_i\bar g_i^{-1}$, and $c_i$ fixes $v$ because $\varepsilon(c_i)=\eta_{i-1}\varepsilon(y_i)\eta_i^{-1}=1$; moreover $c_i$ is one of $y_i$, $u y_i u$, $y_i u$, $u y_i$ according as $y_i\in X_0$ or $X_1$ and $\eta_{i-1}=\pm1$.
Multiplying, the factors $\bar g_i^{-1}\bar g_i$ telescope and $\bar g_k=\id$, so $g=c_1\cdots c_k$ lies in the displayed subgroup.

:::

## The anisotropic case

::: {.notation #not:anisotropic-vector-stabilizer-data title="Data of a primitive anisotropic vector" defines="$M_v$; $H_v$; $G_{v,\mathrm{glue}}$"}

Let $v\in L$ be primitive with $v^2\ne0$, put $M_v\definedas v^{\perp L}$, and let
$$
H_v\definedas L/(\ZZ v\oplus M_v)
$$
be the gluing subobject of $A_{\ZZ v}\oplus A_{M_v}$ (@def:gluing-datum-of-a-pair), that is, the cokernel of the primitive inclusion $\ZZ v\perp M_v\injects L$; it has finite length.
Since $v^2\ne0$, $M_v$ is nondegenerate of rank $n-1$ and $L_\QQ=\QQ v\perp M_{v,\QQ}$.
Put
$$
G_{v,\mathrm{glue}}\definedas\theset{\psi\in\Orth(M_v)\mid(\id_{\ZZ v}\oplus\bar\psi)(H_v)=H_v},
$$
where $\bar\psi$ is the discriminant action of $\psi$ (@def:discriminant-rep).
:::

::: {.theorem #thm:anisotropic-stabilizer-image title="The anisotropic stabilizer is the gluing subgroup of the complement"}

With the notation of @not:anisotropic-vector-stabilizer-data, the restriction
$$
\rho_v\colon\Stab_{\Orth(L)}(v)\too\Orth(M_v),\qquad g\longmapsto\restrictionof{g}{M_v},
$$
is injective with image $G_{v,\mathrm{glue}}$, and its inverse sends $\psi$ to the unique isometry of $L$ acting as $\psi$ on $M_v$ and as the identity on $\QQ v$.
Moreover
$$
G_{v,\mathrm{glue}}=\rho_{M_v}^{-1}\qty{\Stab_{\Orth(A_{M_v})}(H_v)}
$$
is the preimage of a finite subgroup of $\Orth(A_{M_v})$ under $\Orth(M_v)\too\Orth(A_{M_v})$, hence has finite index in $\Orth(M_v)$.
:::

::: {.proof}

*Injectivity.* An isometry fixing $v$ and $M_v$ pointwise fixes the spanning set $\QQ v\perp M_{v,\QQ}=L_\QQ$ pointwise.

*Image.* Let $\psi\in\Orth(M_v)$, put $\varphi_N\definedas\id_{\ZZ v}$ and $\varphi_M\definedas\psi$ in @thm:automorphism-lifting-criterion, whose hypotheses hold with $N=\ZZ v$ and $M=M_v$: these are primitive (@def:primitive-embedding) subobjects of $L$ that are orthogonal complements, and the gluing subobject is $H_v$ by @def:gluing-datum-of-a-pair.
That theorem states that $\id_{\ZZ v}\perp\psi$ extends to an isometry of $L$ if and only if the induced discriminant automorphism $\id_{A_{\ZZ v}}\oplus\bar\psi$ preserves the subobject $H_v$, which is the defining condition of $G_{v,\mathrm{glue}}$; the extension is then unique, and it is $\id_{\QQ v}\perp\psi$.
This is Nikulin's criterion [@Nik80, Cor. 1.5.2] in the form used by @thm:automorphism-lifting-criterion.

*Finite index.* The subgroup $H_v$ of the finite group $A_{\ZZ v}\oplus A_{M_v}$ has finitely many images under the finite group $\Orth(A_{M_v})$, so its stabilizer has finite index; the preimage of a finite-index subgroup has finite index.

:::

::: {.theorem #thm:anisotropic-stabilizer-generators title="A finite generating family for the anisotropic stabilizer"}

Take $S=S(M_v)$ from @thm:even-orthogonal-group-generators and put $X=S\cup S^{-1}$. Let $\rho_{M_v}:\Orth(M_v)\to\Orth(A_{M_v})$ be the discriminant representation, put $F_v=\im\rho_{M_v}$, and let $D_v=F_v\cap\Stab_{\Orth(A_{M_v})}(H_v)$. Let $T$ and the Schreier elements $\sigma_{t,x}=tx\,\overline{tx}^{-1}$ be the output of @lem:finite-image-schreier-transversal for $(S,\rho_{M_v},D_v)$. Put $g_{t,x}\definedas\id_{\QQ v}\perp\sigma_{t,x}$, which lies in $\Stab_{\Orth(L)}(v)$ by @thm:anisotropic-stabilizer-image.
Then
$$
\Stab_{\Orth(L)}(v)=\left\langle g_{t,x}\ (t\in T,\ x\in X)\right\rangle ,
\qquad
\Stab_{\Orth(L)}(\ZZ v)=\left\langle\Stab_{\Orth(L)}(v),\ -\id_L\right\rangle ,
$$
and the second subgroup contains the first with index $2$. In particular, no definite-complement or hyperbolic-splitting hypothesis remains on $M_v$.
:::

::: {.proof}

The $\sigma_{t,x}$ generate $G_{v,\mathrm{glue}}=\rho_{M_v}^{-1}(D_v)$ by @lem:finite-image-schreier-transversal, and $\rho_v$ is a bijection onto $G_{v,\mathrm{glue}}$ by @thm:anisotropic-stabilizer-image, so their lifts generate $\Stab_{\Orth(L)}(v)$.
The last sentence is the argument of @thm:isotropic-stabilizer-generators.

:::

## The quantifiers in the original question

::: {.remark #rem:primitive-stabilizer-quantifiers title="Unipotent, Levi, gluing and spinor roles"}

The family of @thm:even-orthogonal-group-generators generates the full group $\Orth(M)$, without a discriminant-kernel or spinor-norm restriction. In the isotropic theorem, $U_v$ is the full unipotent kernel of @thm:isotropic-stabilizer-kernel, generated by the explicit basis of @cor:isotropic-kernel-basis; it is not only the subgroup with integral Eichler parameters in $K_v$. The Schreier lifts need not form a Levi subgroup, and no such assertion is made. The semidirect-product statement is used only under the separate hypothesis of @cor:isotropic-stabilizer-split. In the anisotropic theorem, the generators lie in exactly the discriminant-gluing preimage of @thm:anisotropic-stabilizer-image.

Consequently no spinor computation is hidden in either generating family. If a consumer instead wants the preimage of a stable, discriminant, or spinor subgroup, it must name a finite representation deciding that subgroup and apply @lem:finite-image-schreier-transversal to that representation; membership is not inferred from the lifts constructed here.
:::

## Examples

::: {.example #ex:isotropic-kernel-grows title="The kernel is strictly larger than the transvections of a complement class"}

Let $L=\langle 2\rangle\oplus\langle 2\rangle\oplus\langle -2\rangle\oplus\langle -2\rangle$ with coordinate basis $g_1,g_2,h_1,h_2$ of squares $2,2,-2,-2$, and let $v\definedas(1,0,1,0)$.
Then $v^2=2-2=0$, $(v,g_2)=(v,h_2)=0$, $(v,g_1)=2$ and $(v,h_1)=-2$, so $v$ is primitive isotropic with $d=2$, and
$$
M_v=\theset{\lambda v+xg_2+yh_2},\qquad K_v=\langle 2\rangle\oplus\langle -2\rangle .
$$
The vector $f\definedas g_1$ satisfies $(v,f)=2=d$ and $(f,K_v)=0$.
The lattice $\tilde P_v$ consists of the $m=\lambda v+xg_2+yh_2$ with $(m,M_v)\subseteq2\ZZ$, which is automatic, and
$$
(m,f)+\tfrac12m^2=2\lambda+x^2-y^2\in2\ZZ ,
$$
since $(m,f)=2\lambda$ and $m^2=2x^2-2y^2$; this is $x\equiv y\pmod2$. So
$$
\tilde P_v=\theset{\lambda v+xg_2+yh_2\mid x\equiv y\pmod2},\qquad
P_v=\left\langle g_2,\ \tfrac12(g_2+h_2)\right\rangle ,
$$
and $[P_v:K_v]=2$ by @eq-isotropic-kernel-index.
Accordingly $t\left(v,\tfrac12(g_2+h_2\right))$ is an isometry of $L$ in the kernel of $\rho_v$, whereas $t\left(v,\tfrac12g_2\right)$ is not: it sends $h_1$ to $h_1-g_2+\tfrac12v$, which is not in $L$.
Since $\kappa_v=0$ here, $\overline G_v=\Orth(K_v)$ by @cor:isotropic-stabilizer-split.
:::

::: {.example #ex:isotropic-integrality-pairing title="The two terms of the integrality condition cancel"}

Let $L$ be the rank-three lattice with basis $e_1,e_2,e_3$ and Gram matrix
$$
\begin{pmatrix}0&2&0\\2&0&1\\0&1&2\end{pmatrix},
$$
which is even of determinant $-8$; let $v\definedas e_1$ and $f\definedas e_2$, so that $v$ is primitive isotropic with $d=2$ and $(v,f)=2$.
Then $M_v=\langle e_1,e_3\rangle$ and $K_v=\langle e_3\rangle\cong\langle 2\rangle$.
The class $a=\tfrac12e_3$ satisfies $(a,L)\not\subseteq\ZZ$, since $(a,e_2)=\tfrac12$, and $\tfrac12d(a,a)=\tfrac12$, and $a\notin K_v$; so neither of the two conditions tested separately, and neither the class space $K_v$, sees it.
Nevertheless $t(v,a)\in\Orth(L)$: it fixes $e_1$, sends $e_2$ to $e_2+e_3-e_1$ and $e_3$ to $e_3-e_1$.
In @eq-isotropic-integrality the two terms $d\tilde a=2a=e_3$ and $\left[(a,f)+\tfrac12d(a,a)\right]v=(\tfrac12+\tfrac12)v=v$ combine to $e_3-v\in L$.
Correspondingly $m\definedas e_3$ lies in $\tilde P_v$, because $(e_3,M_v)\subseteq2\ZZ$ and $(e_3,f)+\tfrac12e_3^2=1+1=2\in2\ZZ$, and here $\tilde P_v=M_v$, so $P_v\supseteq K_v$ has index $2$ with $[P_v:K_v]=d^{n-2}=2$.
:::

::: {.example #ex:isotropic-naive-conditions-not-sufficient title="The separate conditions are not sufficient either"}

Let $L$ be the lattice with basis $e_1,e_2,e_3,e_4$ and Gram matrix
$$
\begin{pmatrix}0&2&0&0\\2&0&1&0\\0&1&2&0\\0&0&0&2\end{pmatrix},
$$
which is even of determinant $-16$; let $v\definedas e_1$ and $f\definedas e_2$, so that $v$ is primitive isotropic with $d=2$, $M_v=\langle e_1,e_3,e_4\rangle$, $K_v=\langle e_3,e_4\rangle\cong\langle2\rangle\oplus\langle2\rangle$ and $(v,f)=2$.
Put $a\definedas\tfrac14e_1+\tfrac12e_3+\tfrac12e_4$. Then
$$
(a,L)=(0,1,1,1)\subseteq\ZZ,\qquad
da=\tfrac12v+(e_3+e_4)\in L+\QQ v,\qquad
\tfrac12d(a,a)=1\in\ZZ ,
$$
so the three conditions tested separately all hold, and yet $t(v,a)\notin\Orth(L)$: it sends $e_2$ to $-\tfrac32e_1+e_2+e_3+e_4$, which is not in $L$.
The condition of @thm:isotropic-stabilizer-kernel is the correct one: the class of $a$ modulo $\QQ v$ is $\tfrac12(e_3+e_4)+\QQ v$, and for $m=e_3+e_4$ its second condition reads $(m,f)+\tfrac12m^2=1+2=3\notin d\ZZ=2\ZZ$.
So the two terms cannot be separated in either direction: @ex:isotropic-integrality-pairing shows that they can cancel when both separate conditions fail, and this example shows that they can fail to combine when every separate condition holds.
:::

::: {.example #ex:isotropic-image-trivial title="A purely unipotent stabilizer"}

Let $L$ be the rank-three lattice with basis $v,f,w$ and Gram matrix
$$
\begin{pmatrix}0&3&0\\3&2&1\\0&1&6\end{pmatrix},
$$
which is even of determinant $-54$, and put $v\definedas(1,0,0)$.
Then $v$ is primitive isotropic with $d=3$, $M_v=\langle v,w\rangle$, $K_v=\langle 6\rangle$, and $\kappa_v(w)=1$, so $\kappa_v^*$ is the class of $\tfrac16w$ in $A_{K_v}\cong\ZZ/6\ZZ$.
Here $\Orth(K_v)=\{\pm\id\}$ and $\bar\nu_{-\id}=-2\kappa_v^*\equiv-\tfrac13w$, which is not in $K_v+dK_v^\#=\ZZ w+\tfrac12\ZZ w$; so $-\id\notin\overline G_v$ by @prop:isotropic-stabilizer-image and
$$
\overline G_v=\{\id\},\qquad \Stab_{\Orth(L)}(v)=U_v\cong\ZZ ,
$$
with $U_v$ generated by $t(v,w)$ by @cor:isotropic-kernel-basis, since $\tilde P_v=\ZZ v\oplus3\ZZ w$ here: the stabilizer is purely unipotent.
:::

::: {.example #ex:isotropic-image-proper title="A proper finite-index image"}

Let $L$ be the rank-four lattice with basis $v,f,w_1,w_2$ and Gram matrix
$$
\begin{pmatrix}0&2&0&0\\2&0&1&0\\0&1&2&0\\0&0&0&2\end{pmatrix},
$$
which is even of signature $(3,1)$, and put $v\definedas(1,0,0,0)$.
Then $d=2$, $M_v=\langle v,w_1,w_2\rangle$, $K_v=\langle 2\rangle\oplus\langle 2\rangle$, and $\kappa_v$ is $(f,-)$ with $\kappa_v(w_1)=1$ and $\kappa_v(w_2)=0$, so $\kappa_v^*$ is the class of $\tfrac12w_1$.
The group $\Orth(K_v)$ is the group of signed coordinate permutations, of order $8$, and $\Gamma_v(2)$ is its subgroup of diagonal sign changes, of order $4$.
The transposition $\psi$ of $w_1,w_2$ has $\bar\nu_\psi=\tfrac12w_2-\tfrac12w_1\notin K_v+2K_v^\#=K_v$, so $\psi\notin\overline G_v$, and the signed transposition is excluded in the same way.
The identity, $\mathrm{diag}(1,-1)$ and $-\id$ do lie in $\overline G_v$.
Hence $\overline G_v=\Gamma_v(2)$ has index $2$ in $\Orth(K_v)$: the congruence subgroup of @thm:isotropic-stabilizer-image-level is attained here, while the crude bound $\abs{\Orth(K_v/dK_v)}$ is not sharp.
:::

::: {.example #ex:isotropic-image-weyl title="The image can be the Weyl group of a root lattice"}

Let $L$ have basis $k_1,k_2,f,v$ and Gram matrix
$$
\begin{pmatrix}2&1&1&0\\1&2&0&0\\1&0&0&3\\0&0&3&0\end{pmatrix},
$$
which is even of determinant $-27$ and signature $(3,1)$; let $v$ be the fourth basis vector and $f$ the third.
Then $v$ is primitive isotropic with $d=3$, $M_v=\langle k_1,k_2,v\rangle$, and $K_v=\langle k_1,k_2\rangle$ is the root lattice $A_2$ with Gram matrix $\begin{pmatrix}2&1\\1&2\end{pmatrix}$, so $\Orth(K_v)\cong D_6$ has order $12$.
Here $\kappa_v(k_1)=1$ and $\kappa_v(k_2)=0$, so $\kappa_v^*=\tfrac23k_1-\tfrac13k_2$, and $\overline G_v$ is the Weyl group $W(A_2)\cong S_3$, of index $2$: the six elements
$$
\id,\quad \begin{pmatrix}-1&-1\\0&1\end{pmatrix},\quad \begin{pmatrix}-1&-1\\1&0\end{pmatrix},\quad
\begin{pmatrix}0&1\\-1&-1\end{pmatrix},\quad \begin{pmatrix}0&1\\1&0\end{pmatrix},\quad \begin{pmatrix}1&0\\-1&-1\end{pmatrix}
$$
lie in $\overline G_v$ and the other six, including $-\id$, do not.
For $-\id$ the criterion fails already at the first step: $\bar\nu_{-\id}=-2\kappa_v^*=-\tfrac43k_1+\tfrac23k_2$, and no element of $(\bar\nu_{-\id}+3K_v^\#)\cap K_v$ has $\Phi_v$ divisible by $3$.
The six lifts are realised by the integral isometries with matrices, in the basis $(k_1,k_2,f,v)$,
$$
\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\quad
\begin{pmatrix}-1&-1&-1&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\quad
\begin{pmatrix}-1&-1&-1&0\\1&0&1&0\\0&0&1&0\\0&0&0&1\end{pmatrix},
$$
$$
\begin{pmatrix}0&1&-1&0\\-1&-1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\quad
\begin{pmatrix}0&1&-1&0\\1&0&1&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\quad
\begin{pmatrix}1&0&0&0\\-1&-1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},
$$
each of which is a $\ZZ$-linear isometry of $L$ fixing $v$ and inducing the corresponding element above.
So the image is neither all of $\Orth(K_v)$ nor of diagonal type: it is one of the three index-two subgroups of $D_6$, namely the Weyl group $W(A_2)$, and the excluded coset is $-\id\cdot W(A_2)$.
:::

::: {.example #ex:isotropic-image-all title="Divisibility one is always surjective, split or not"}

Let $L$ be the rank-three lattice with basis $v,f,w$ and Gram matrix
$$
\begin{pmatrix}0&1&0\\1&0&1\\0&1&2\end{pmatrix},
$$
which is even of determinant $-2$, and put $v\definedas(1,0,0)$.
Then $d=1$, $M_v=\langle v,w\rangle$, $K_v=\langle 2\rangle$, and $\kappa_v^*$ is the class of $\tfrac12w\ne0$, so $L$ is not an orthogonal direct sum $U\perp K$.
By @thm:isotropic-stabilizer-image-level we still have $\overline G_v=\Orth(K_v)=\{\pm\id\}$, and both elements lift: the lift of $-\id$ fixes $v$ and $f$ and sends $w$ to $-w+v$.
So the surjectivity for $d=1$ does not require the hyperbolic plane to split off; only the splitting of @cor:isotropic-stabilizer-split does.
:::
