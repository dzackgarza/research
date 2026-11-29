# Stabilizers of primitive vectors {#sec-primitive-vector-stabilizers}

A Schreier family over a generating set of $\Orth(L)$ does not generate $\Stab_{\Orth(L)}(v)$: the $\Orth(L)$-orbit of a primitive vector is infinite, so the index $[\Orth(L):\Stab_{\Orth(L)}(v)]$ is infinite and the orbit-stabilizer argument that produces a finite family for a finite-index subgroup does not apply.
This page proves what does generate it, for an arbitrary even indefinite integral lattice $L$ (@def:even-lattice) and an arbitrary primitive $v\in L$ (@def:primitive-embedding), with no hypothesis on the divisibility (@def:lattice-divisibility) in the isotropic case.
The answer has two layers: an explicitly computed lattice of Eichler transvections (@def:eichler-siegel), and the lifts of a Schreier family for an explicit finite-index subgroup of the orthogonal group of the orthogonal complement.
The isotropic case is @thm:isotropic-stabilizer-kernel, @prop:isotropic-stabilizer-image and @thm:isotropic-stabilizer-generators, and is the content of research#856; the anisotropic case is @thm:anisotropic-stabilizer-image and @thm:anisotropic-stabilizer-generators, and its review stays with research#783, which this page does not close.
The general generating family of the first section is an input to both: @thm:isotropic-stabilizer-generators needs only that its set $S$ generate $\Orth(K_v)$, and the computations of $S(M)$ are @lem:definite-orthogonal-enumeration, @lem:indefinite-binary-orthogonal-generators and @lem:li-margulis-generating-box.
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
Write $\pi_v\colon M_v\too K_v$ for the projection.
By @lem:isotropic-complement-structure the vector $v$ is primitive in $M_v$, so $M_v$ has a $\ZZ$-basis
$$
m_1\definedas v,\ m_2,\ \dots,\ m_{n-1},
$$ {#eq-isotropic-complement-basis}
and the **section** $s\colon K_v\too M_v$ is the splitting of $\pi_v$ with $s(m_i+\ZZ v)=m_i$ for $i\ge2$.
Every section differs from $s$ by a homomorphism $\lambda\colon K_v\too\ZZ$, the section $s+\lambda v$ sending $z$ to $s(z)+\lambda(z)v$; the change of section is used in @lem:isotropic-image-well-defined and nowhere else.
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
P_v\definedas\theset{\tfrac1dm+\QQ v\mid m\in\tilde P_v}\subseteq K_{v,\QQ}=M_{v,\QQ}/\QQ v
$$ {#eq-isotropic-kernel-lattice}
is a free abelian group of rank $n-2$ containing $K_v=M_v/\ZZ v$, and
$$
U_v=\ker\rho_v=\theset{t(v,a)\mid a\in P_v}\cong P_v
$$
under $a\mapsto t(v,a)$.
Finally
$$
[P_v:K_v]=[\tilde P_v:dM_v+\ZZ v],\qquad
P_v/K_v\cong\tilde P_v/(dM_v+\ZZ v),
$$ {#eq-isotropic-kernel-index}
so $[P_v:K_v]$ divides $d^{n-2}$; in particular $P_v=K_v$ when $d=1$, and $P_v\ne K_v$ precisely when $dM_v+\ZZ v\subsetneq\tilde P_v$.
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
So the image of $\tfrac1d\tilde P_v$ in $K_{v,\QQ}$ is free of rank $n-2$: the kernel of $\tfrac1d\tilde P_v\too K_{v,\QQ}$ is $\tfrac1d\tilde P_v\cap\QQ v=\tfrac1d\ZZ v$, since $\tilde P_v\cap\QQ v=\ZZ v$.
The inclusion $K_v\subseteq P_v$ holds because $dM_v\subseteq\tilde P_v$: every $y\in M_v$ is $\tfrac1d(dy)$ modulo $\QQ v$.
The two lattices $K_v$ and $P_v$ both have rank $n-2$ in $K_{v,\QQ}$, so the quotient in @eq-isotropic-kernel-index is finite.
Note that $P_v$ is *not* $\tilde P_v/\ZZ v$: the assignment $m+\ZZ v\mapsto\tfrac1dm+\QQ v$ is an isomorphism of abstract groups onto $P_v$, but it carries $\tilde P_v/\ZZ v$ onto $dP_v\subseteq K_v$, so it is not compatible with the inclusions.
Identifying the two would place $P_v$ inside $K_v$ and make $K_v\subseteq P_v$ false whenever $P_v\ne K_v$; the inclusion proved here is one of lattices in $K_{v,\QQ}$, and $\tilde P_v/\ZZ v$ is a sublattice of $K_v$ of index $[K_v:\tilde P_v/\ZZ v]$ dividing $d^{n-2}$.

*The isomorphism.* By @lem:isotropic-kernel-rational the map $a\mapsto t(v,a)$ is injective on $K_{v,\QQ}$, hence on $P_v$.
An element $t(v,a)$ with $a\in P_v$ is integral by the equivalence above and acts as $x\mapsto x-(\tilde a,x)v$ on $M_v$, hence trivially on $K_v$; so it lies in $U_v$.
Conversely an element of $U_v$ is $t(v,a)$ for a unique $a\in K_{v,\QQ}$ by @lem:isotropic-kernel-rational, and it is integral, so $a\in P_v$.
Therefore $U_v=\{t(v,a)\mid a\in P_v\}\cong P_v$.

*The index.* The composite $\tilde P_v\to P_v\to P_v/K_v$ sends $m$ to the class of $\tfrac1dm$ modulo $M_v+\QQ v$, and its kernel is $\tilde P_v\cap(dM_v+\QQ v)=dM_v+\ZZ v$: the inclusion $\supseteq$ is clear, and an element of $\tilde P_v$ lying in $dM_v+\QQ v$ differs from an element of $dM_v$ by an element of $\tilde P_v\cap\QQ v=\ZZ v$.
This proves @eq-isotropic-kernel-index. The right-hand quotient is a subquotient of $M_v/(dM_v+\ZZ v)$, whose order is $d^{n-1}/d=d^{n-2}$; so $[P_v:K_v]$ divides $d^{n-2}$, and the multiplied identity
$$
[M_v:\tilde P_v]\cdot[P_v:K_v]=d^{n-2}
$$
shows the same for the index of $\tilde P_v/\ZZ v$ in $K_v$.
For $d=1$ we have $dM_v+\ZZ v=M_v$, so $P_v=K_v$; in general $P_v=K_v$ exactly when $\tilde P_v=dM_v+\ZZ v$.

:::

::: {.corollary #cor:isotropic-kernel-basis title="A basis of the isotropic unipotent kernel"}

Let $m_1=v,m_2,\dots,m_{n-1}$ be a $\ZZ$-basis of $\tilde P_v$ with $m_1=v$, which exists because $v$ is primitive in $\tilde P_v$ (@def:primitive-embedding).
Then
$$
t\left(v,\tfrac1dm_2\right),\ \dots,\ t\left(v,\tfrac1dm_{n-1}\right)
$$
is a $\ZZ$-basis of $U_v=\ker\rho_v$.
:::

::: {.proof}

The vectors $\tfrac1dm_1,\dots,\tfrac1dm_{n-1}$ form a $\ZZ$-basis of $\tfrac1d\tilde P_v$, and the image of $\tfrac1dm_1=\tfrac1dv$ in $K_{v,\QQ}$ is zero.
So the classes of $\tfrac1dm_2,\dots,\tfrac1dm_{n-1}$ form a $\ZZ$-basis of $P_v$, by @eq-isotropic-kernel-lattice.
The map $a\mapsto t(v,a)$ is an isomorphism $P_v\iso U_v$ by @thm:isotropic-stabilizer-kernel, so the displayed transvections form a $\ZZ$-basis of $U_v$.
In particular $t(v,\tfrac1dv)=\id$: the parameter $v$ is the class of $\ZZ v$ in $K_{v,\QQ}$, and it is exactly the basis vector that is dropped.

:::

::: {.remark #rem:isotropic-kernel-classical-case title="The divisibility-one case, and the exact condition for growth"}

For $d=1$ the lattice $\tilde P_v$ is all of $M_v$: $(m,M_v)\subseteq\ZZ$ holds for every $m\in M_v$ because $L$ is integral, and $(m,f)+\tfrac12m^2\in\ZZ$ because $(m,f)\in\ZZ$ and $m^2$ is even.
So @thm:isotropic-stabilizer-kernel reduces to the classical statement that the kernel is $\{t(v,a)\mid a\in K_v\}\cong K_v$, generated by the Eichler transvections of @def:eichler-group.
For $d>1$ the transvections with $a\in K_v$ are still integral, since $K_v\subseteq P_v$, and by @eq-isotropic-kernel-index they generate a proper subgroup of $U_v$ exactly when
$$
dM_v+\ZZ v\subsetneq\tilde P_v ,
$$ {#eq-isotropic-kernel-growth}
with quotient of order $[P_v:K_v]$ dividing $d^{n-2}$.
The weaker-looking condition $dM_v+\ZZ v\ne M_v$ does **not** force growth: @ex:isotropic-kernel-does-not-grow is a lattice with $dM_v+\ZZ v\subsetneq M_v$ and yet $\tilde P_v=dM_v+\ZZ v$, so $P_v=K_v$ there.
The two ways of getting the kernel wrong are opposite, and both occur.
A computation that tests only the classes $a\in K_v$ when $d>1$ **undercounts** $U_v$, missing the classes of $P_v\setminus K_v$; @ex:isotropic-integrality-pairing records the smallest case, $n=3$, $d=2$, $[P_v:K_v]=d^{n-2}=2$, with $t(v,\tfrac12e_3)$ integral although $\tfrac12e_3\notin K_v$.
A computation that instead tests the two terms of @eq-isotropic-integrality separately **overcounts** it: @ex:isotropic-naive-conditions-not-sufficient exhibits an $a$ for which $(a,L)\subseteq\ZZ$, $da\in L+\QQ v$ and $\tfrac12d(a,a)\in\ZZ$ all hold, while every representative gives a non-integral $t(v,a)$.
Neither the separate conditions nor the smaller parameter lattice is the kernel; the pair consisting of $\tilde P_v$ and the combined congruence @eq-isotropic-integrality of @thm:isotropic-stabilizer-kernel is.
:::

::: {.notation #not:isotropic-image-section-data title="Section data for the image criterion" defines="$s$; $\kappa_s$; $\kappa_s^*$; $\bar\nu_{\psi,s}$; $\Phi_s$"}

Keep the data of @not:primitive-vector-stabilizer-data, a vector $f\in L$ with $(v,f)=d$, and the section $s$ of @eq-isotropic-complement-basis.
Put
$$
\kappa_s\in K_v^*\definedas\Hom(K_v,\ZZ),\qquad \kappa_s(y)\definedas(f,s(y)),
$$
which is integral-valued because $s(y)\in M_v\subseteq L$ and $L$ is integral, and let $\kappa_s^*\in K_v^\#$ be the unique element with $(\kappa_s^*,y)=\kappa_s(y)$ for all $y\in K_v$; it exists because $K_v$ is nondegenerate of rank $n-2$ (@lem:isotropic-complement-structure) and $\kappa_s$ is integral.
For $\psi\in\Orth(K_v)$, let $\psi$ act on $K_v^\#$ through $(\psi x,y)\definedas(x,\psi^{-1}y)$, and put
$$
\bar\nu_{\psi,s}\definedas\psi\kappa_s^*-\kappa_s^*\in K_v^\# ,
$$
which represents the functional $y\mapsto\kappa_s(\psi^{-1}y)-\kappa_s(y)$.
Finally put
$$
\Phi_s(p)\definedas\kappa_s(p)+\tfrac12p^2\in\ZZ\qquad(p\in K_v),
$$
an integer because $p^2$ is even on the even lattice $K_v$.
Replacing $s$ by the section $s+\lambda v$ of @not:primitive-vector-stabilizer-data replaces $\kappa_s$ by $\kappa_s+d\lambda$, hence $\kappa_s^*$ by $\kappa_s^*+d\hat\lambda$ for the dual $\hat\lambda\in K_v^\#$ of $\lambda$; @lem:isotropic-image-well-defined shows that the criterion below is unchanged.
:::

::: {.lemma #lem:isotropic-image-well-defined title="The criterion depends on the class modulo $d$, not on the lift or on the section"}

With the notation of @not:isotropic-image-section-data:
1. For $\lambda\in\Hom(K_v,\ZZ)$ let $h_\lambda\in\Orth(M_v)$ be the lift of $\psi$ defined by
   $$
   h_\lambda\colon s(z)+\mu v\longmapsto s(\psi z)+(\mu+\lambda(z))v .
   $$ {#eq-isotropic-lift-family}
   The $h_\lambda$ are exactly the elements of $\Orth(M_v)$ that fix $v$ and induce $\psi$ on $K_v$, and each is an isometry of $M_v$.
2. The classes $p\in K_v$ that solve the linear system
   $$
   (p,h_\lambda y)=(f,y-h_\lambda y)\qquad\text{for all }y\in M_v
   $$ {#eq-isotropic-linear-condition}
   for at least one lift $h_\lambda$ form the set
   $$
   \Sigma_\psi\definedas\theset{p+dK_v\mid p\in K_v,\ p-\bar\nu_{\psi,s}\in dK_v^\#}\subseteq K_v/dK_v ,
   $$ {#eq-isotropic-finite-test-set}
   which is independent of the chosen lift; for each $\lambda$ the solution is unique, and as $\lambda$ runs over $\Hom(K_v,\ZZ)$ its class runs over $\Sigma_\psi$.
   The set $\Sigma_\psi$ is finite, of order dividing $d^{n-2}$.
3. $\Phi_s$ induces a function $\bar\Phi_s\colon K_v/dK_v\too\ZZ/d\ZZ$, and the value $\bar\Phi_s(\bar p)$ is independent of $s$.
4. $\bar\nu_{\psi,s}+dK_v^\#$ and $\Sigma_\psi$ are unchanged when $s$ is replaced by $s+\lambda v$ and when $\psi$ is replaced by $\psi\gamma$ with $\gamma\in\Gamma_v(d)=\ker(\Orth(K_v)\to\Orth(K_v/dK_v))$.
:::

::: {.proof}

*Item 1.* An $h$ fixing $v$ maps $s(z)$ to a vector of $M_v$ whose class is $\psi z$, hence to $s(\psi z)+\lambda(z)v$ for a unique $\lambda(z)\in\ZZ$, and $\lambda$ is additive because $h$ is; this gives @eq-isotropic-lift-family and shows that the family is exactly the set of lifts.
It is an isometry: $h_\lambda(s(z)+\mu v)$ and $h_\lambda(s(z')+\mu'v)$ pair to
$$
(s(\psi z),s(\psi z'))=(\psi z,\psi z')_{K_v}=(z,z')_{K_v}=(s(z),s(z')),
$$
because $(v,M_v)=0$ and the bilinear form of $K_v$ is the one induced from $M_v$; and $h_\lambda$ is a bijection, with inverse the lift of $\psi^{-1}$ sending $s(z)+\mu v$ to $s(\psi^{-1}z)+(\mu-\lambda(\psi^{-1}z))v$.

*Item 2.* Apply @eq-isotropic-linear-condition to $y=s(z)$, using $(p,v)=0$ and $(f,v)=d$:
$$
(p,s(\psi z))=(f,s(z))-(f,s(\psi z))-\lambda(z)d .
$$
Writing $\eta_\psi(z)\definedas(f,s(z))-(f,s(\psi z))=\kappa_s(z)-\kappa_s(\psi z)$, and using $(p,s(\psi z))=(\psi^{-1}p,s(z))$, this is the single equation
$$
\psi^{-1}p=\hat\eta_\psi-d\hat\lambda\qquad\text{in }K_{v,\QQ},
$$
where $\hat\eta_\psi$ and $\hat\lambda$ are the elements of $K_v^\#$ dual to $\eta_\psi$ and $\lambda$.
Now $\eta_\psi(z)=\kappa_s(z)-(\psi^{-1}\kappa_s^*,z)$, so $\hat\eta_\psi=\kappa_s^*-\psi^{-1}\kappa_s^*$ and
$$
\psi\hat\eta_\psi=\psi\kappa_s^*-\kappa_s^*=\bar\nu_{\psi,s} .
$$ {#eq-isotropic-nu-is-psi-eta}
Hence $p=\bar\nu_{\psi,s}-d\psi\hat\lambda$, and as $\lambda$ runs over $\Hom(K_v,\ZZ)$ the element $\hat\lambda$ runs over representatives of $K_v^\#/K_v$, so $d\psi\hat\lambda$ runs over $dK_v^\#$ modulo $dK_v$.
So the class of $p$ modulo $dK_v$ runs over $\Sigma_\psi$, and it is a class in $K_v/dK_v$ exactly for those $\lambda$ with $p\in K_v$.
The solution for a fixed $\lambda$ is unique: two solutions differ by an element of $M_v$ pairing to zero with $M_v$, that is by an element of the radical $\ZZ v$.
Finally $\Sigma_\psi$ is a coset of $(dK_v^\#\cap K_v)/dK_v\subseteq K_v/dK_v$, a finite group of order dividing $|K_v/dK_v|=d^{n-2}$.
Note that the set $\{\bar\nu_{\psi,s}+x\mid x\in dK_v^\#\}\cap K_v$, whose image in $K_v/dK_v$ is $\Sigma_\psi$, is *not* in general finite as a set: when $dK_v^\#\supseteq K_v$, as in @ex:isotropic-kernel-grows, it is all of $K_v$. It is its image $\Sigma_\psi$ in $K_v/dK_v$ that is finite, and by item 3 the value of $\bar\Phi_s$ is constant on the fibres, so testing the whole intersection and testing $\Sigma_\psi$ give the same answer.

*Item 3.* For $k\in K_v$,
$$
\Phi_s(p+dk)-\Phi_s(p)=d\kappa_s(k)+d(p,k)+\tfrac12d^2k^2=d\left(\kappa_s(k)+(p,k)+\tfrac12dk^2\right)\in d\ZZ ,
$$
because $\kappa_s(k)\in\ZZ$, $(p,k)\in\ZZ$ and $k^2$ is even; so $\Phi_s$ is constant modulo $d\ZZ$ on the cosets of $dK_v$, which is the first claim.
For the second, replacing $s$ by $s+\lambda v$ replaces $\kappa_s(p)$ by $\kappa_s(p)+d\lambda(p)$, so $\Phi_s$ changes by a multiple of $d$.

*Item 4.* By item 2 the criterion is the pair $(\Sigma_\psi,\bar\Phi_s)$, and the second part of item 3 disposes of the section.
For $\gamma\in\Gamma_v(d)$, i.e. $\gamma^{-1}z-z\in dK_v$ for all $z\in K_v$, and $x\in K_v^\#$,
$$
(\psi(\gamma-\id)x,z)=(x,(\gamma^{-1}-\id)\psi^{-1}z)\in d\ZZ
$$
because $(\gamma^{-1}-\id)K_v\subseteq dK_v$ and $x\in K_v^\#$ pairs integrally with $K_v$; so $\psi(\gamma-\id)\kappa_s^*\in dK_v^\#$, the two cosets $\bar\nu_{\psi\gamma,s}+dK_v^\#$ and $\bar\nu_{\psi,s}+dK_v^\#$ coincide, and $\Sigma_{\psi\gamma}=\Sigma_\psi$.

:::

::: {.proposition #prop:isotropic-stabilizer-image title="The exact image in the orthogonal group of the quotient"}

Keep the notation of @not:isotropic-image-section-data.
Then $\psi\in\overline G_v$ if and only if some class $\bar p\in\Sigma_\psi$ of @eq-isotropic-finite-test-set satisfies $\bar\Phi_s(\bar p)=0$ in $\ZZ/d\ZZ$.
Explicitly: for such a $\bar p$, choose a representative $p\in K_v$, let $\hat\lambda\definedas\psi^{-1}(\bar\nu_{\psi,s}-p)/d\in K_v^\#$, let $\lambda(z)\definedas(\hat\lambda,z)$, and put
$$
\mu\definedas-\frac{\Phi_s(p)}{d}\in\ZZ .
$$
Then the map $g$ equal to $h_\lambda$ of @eq-isotropic-lift-family on $M_v$ and sending
$$
f\longmapsto f+s(p)+\mu v
$$ {#eq-isotropic-explicit-lift}
lies in $\Stab_{\Orth(L)}(v)$ and induces $\psi$, and in the basis @eq-isotropic-complement-basis of $M_v$ together with $f$ its matrix is
$$
\begin{pmatrix}h_\lambda&p+\mu e_1\\0&1\end{pmatrix},
$$
where $e_1$ is the first coordinate vector.
:::

::: {.proof}

*From an isometry to the criterion.* Let $g\in\Stab_{\Orth(L)}(v)$ induce $\psi$, and write $g(f)=f+p+\mu v$ with $p\in M_v$ and $\mu\in\QQ$; this is possible because $L=M_v\oplus\ZZ f$ by @eq-isotropic-complement-splitting.
The restriction $h\definedas\restrictionof{g}{M_v}$ fixes $v$ and induces $\psi$, so $h=h_\lambda$ for some $\lambda$ by @lem:isotropic-image-well-defined(1).
Since $g$ preserves the form and fixes $v$,
$$
(p,h_\lambda y)=(gf,gy)-(f,gy)=(f,y)-(f,h_\lambda y)
$$
for $y\in M_v$: the linear condition @eq-isotropic-linear-condition holds, and $p\in M_v$ represents a class in $K_v$.
Comparing $(gf,gf)=(f,f)$ and using $(v,v)=(p,v)=0$ gives
$$
0=(f,f)-(gf,gf)=-2(f,p)-2\mu d-p^2 ,
$$
that is $\mu=-\left[(f,p)+\tfrac12p^2\right]/d=-\Phi_s(p)/d\in\ZZ$; here $(f,p)$ may be computed with the representative $s(p)$ of the class $p$, because two representatives differ by a multiple of $v$ and $(f,v)=d$.
So the class of $p$ lies in $\Sigma_\psi$ and satisfies $\bar\Phi_s=0$.

*From the criterion to an isometry.* Conversely let $\bar p\in\Sigma_\psi$ satisfy $\bar\Phi_s(\bar p)=0$, choose $p\in K_v$ and put $\hat\lambda=\psi^{-1}(\bar\nu_{\psi,s}-p)/d$, which lies in $K_v^\#$ because $p-\bar\nu_{\psi,s}\in dK_v^\#$; then $\lambda(z)=(\hat\lambda,z)$ is an integer for every $z\in K_v$, and $p=\bar\nu_{\psi,s}-d\psi\hat\lambda$ is exactly the solution of @eq-isotropic-linear-condition for $h_\lambda$ by @lem:isotropic-image-well-defined(2).
Define $g$ by @eq-isotropic-explicit-lift; it is $\ZZ$-linear, fixes $v$, restricts to the isometry $h_\lambda$ on $M_v$, and satisfies $(gf,gy)=(f,y)$ for all $y\in M_v$ by the linear condition, together with $(gf,gf)=(f,f)$ by the definition of $\mu$.
Since $M_v\cup\{f\}$ spans $L_\QQ$ and generates $L$ over $\ZZ$, the map $g$ is an isometry of $L$ with the displayed matrix.

:::

::: {.remark #rem:isotropic-image-lift-dependence title="The criterion quantifies over all lifts, and a single lift will not do"}

Fixing one lift $h_\lambda$ of $\psi$ and testing only the class $p$ that @eq-isotropic-linear-condition produces from it is *not* a criterion for $\psi\in\overline G_v$: @prop:isotropic-stabilizer-image quantifies over every class in $\Sigma_\psi$, that is over every lift in the family @eq-isotropic-lift-family.
An example is $L=U(2)\perp\langle 2\rangle$: a basis $e,f,k$ with $e^2=f^2=(e,k)=(f,k)=0$, $(e,f)=2$ and $k^2=2$, and $v\definedas e$.
Then $d=2$, $M_v=\langle e,k\rangle$, $K_v=\langle k\rangle\cong\langle 2\rangle$ and $\kappa_s=0$ for the section with $s(k)=k$, so $\bar\nu_{\psi,s}=0$ and $\Sigma_\psi$ is the single coset $dK_v^\#/dK_v=K_v/2K_v$ of order $2$.
The lifts of $-\id_{K_v}$ are $h_c(k)=-k+ce$ for $c\in\ZZ$, that is $\lambda(k)=c$ in @eq-isotropic-lift-family; the lift $h_c$ produces the class $p_c=ck$, and $\Phi_s(p_c)=c^2$ by @eq-isotropic-nu-is-psi-eta and @eq-isotropic-explicit-lift.
This lies in $d\ZZ=2\ZZ$ exactly for $c$ even, so the fixed-lift test rejects $-\id_{K_v}$ for every odd $c$, although $-\id_{K_v}\in\overline G_v$ by @cor:isotropic-stabilizer-split, realised by the lift $h_0$ and the class $p=0$.
The class $p_c$ depends on $c$ only modulo $2$: $p_{c+2}-p_c=2k\in dK_v$, in agreement with @lem:isotropic-image-well-defined(3).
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
\nu_\psi(y)\definedas\kappa_s(\psi^{-1}y)-\kappa_s(y)=\kappa_s(\psi^{-1}y-y)\in\kappa_s(dK_v)\subseteq d\ZZ ,
$$
and $\bar\nu_{\psi,s}\in dK_v^\#$.
Hence $0\in\bar\nu_{\psi,s}+dK_v^\#$, so the class of $0$ lies in $\Sigma_\psi$, and $\bar\Phi_s(0)=0$; so $\psi\in\overline G_v$ by @prop:isotropic-stabilizer-image.
The index bound follows because $\Gamma_v(d)$ is the kernel of a homomorphism into the finite group $\Orth(K_v/dK_v)$.
For $d=1$ this gives $\overline G_v=\Orth(K_v)$.

:::

::: {.corollary #cor:isotropic-stabilizer-split title="The stabilizer is a semidirect product over a split hyperbolic plane"}

Assume that $\kappa_s^*\in K_v$, that is $\bar\kappa_v\definedas\kappa_s^*+K_v=0$ in $A_{K_v}=K_v^\#/K_v$; equivalently there is $f'\in L$ with $(v,f')=d$ and $(f',M_v)=0$.
Such an $f'$ is unique when it exists, because $(f'-f'',M_v+M_{v,\QQ})=0$ forces $f'-f''\in\QQ v$ and $(v,f'-f'')=0$; hence the hypothesis does not depend on the choice of $f$, although the element $\bar\kappa_v$ of $A_{K_v}$ does (@not:isotropic-image-section-data).
Then $\overline G_v=\Orth(K_v)$ and
$$
\Stab_{\Orth(L)}(v)=U_v\rtimes\Orth(K_v),\qquad U_v\cong P_v ,
$$
the splitting $\psi\mapsto\id_{\ZZ v\oplus\ZZ f'}\oplus\psi$ acting trivially on $\ZZ v\oplus\ZZ f'$ and as $\psi$ on $K_v$.
If moreover $d=1$ then $\bar\kappa_v=0$ is the statement $L\cong U\perp K_v$, and $\Stab_{\Orth(L)}(v)\cong K_v\rtimes\Orth(K_v)$.
:::

::: {.proof}

If $\bar\kappa_v=0$ then, with $f'$ as in the statement, $\kappa_s(z)=(f',s(z))=0$ for every $z\in K_v$, hence $\kappa_s=0$, $\kappa_s^*=0$, $\bar\nu_{\psi,s}=0$ for every $\psi$, and the class of $0$ lies in $\Sigma_\psi$ with $\bar\Phi_s(0)=0$; so $\overline G_v=\Orth(K_v)$ by @prop:isotropic-stabilizer-image.
For the converse implication, if $\kappa_s^*(z)=(k_0,z)$ for some $k_0\in K_v$, then $f'\definedas f-s(k_0)$ satisfies $(f',s(z))=\kappa_s(z)-(k_0,z)=0$ and $(v,f')=d$, so $(f',M_v)=0$.
With $(v,K_v)=(f',K_v)=0$ the module $L=\ZZ v\oplus\ZZ f'\oplus K_v$ is an orthogonal direct sum of $\langle v,f'\rangle$ and $K_v$, so the map fixing $v$ and $f'$ and acting as $\psi$ on $K_v$ is an isometry of $L$; it is a homomorphism splitting $\rho_v$.
A splitting identifies the stabilizer with the semidirect product of the kernel $U_v$ and the image (@def:group).
For $d=1$ we have $P_v=K_v$ by @thm:isotropic-stabilizer-kernel, and $\ZZ v\oplus\ZZ f'$ with $(v,f')=1$ and $v^2=0$ is a hyperbolic plane (@def:hyperbolic-plane) after replacing $f'$ by $f'-\tfrac12f'^2v$, which changes neither $(v,f')$ nor the hypothesis $(f',K_v)=0$.

:::

::: {.theorem #thm:isotropic-stabilizer-generators title="A finite generating family for the isotropic stabilizer"}

Let $S$ be a finite generating set of $\Orth(K_v)$, for instance $S(K_v)$ of @thm:even-orthogonal-group-generators, and put $X\definedas S\cup S^{-1}$.
Let $r_d\colon\Orth(K_v)\too\Orth(K_v/dK_v)$ be reduction modulo $d$, put $F_v\definedas\im r_d=\langle r_d(S)\rangle$, and let
$$
D_v\definedas\theset{\bar\psi\in F_v:\ \text{some }\bar p\in\Sigma_{\bar\psi}\text{ has }\bar\Phi_s(\bar p)=0}
$$
be the set of classes whose test of @prop:isotropic-stabilizer-image passes; $D_v$ is a computable subgroup of the finite group $F_v$, and $\overline G_v=r_d^{-1}(D_v)$.
Let $T$ and the Schreier elements $\sigma_{t,x}\definedas tx\,\overline{tx}^{-1}$ be the output of @lem:finite-image-schreier-transversal for the triple $(S,r_d,D_v)$.
For each of them choose a class $\bar p\in\Sigma_{\sigma_{t,x}}$ with $\bar\Phi_s(\bar p)=0$ and let $g_{t,x}\in\Stab_{\Orth(L)}(v)$ be the element constructed in @prop:isotropic-stabilizer-image from it, with explicit matrix $\begin{pmatrix}h_\lambda&p+\mu e_1\\0&1\end{pmatrix}$.
Then
$$
\Stab_{\Orth(L)}(v)=\left\langle U_v,\ g_{t,x}\ (t\in T,\ x\in X)\right\rangle ,
\qquad
\Stab_{\Orth(L)}(\ZZ v)=\left\langle\Stab_{\Orth(L)}(v),\ -\id_L\right\rangle ,
$$
$U_v$ has the explicit $\ZZ$-basis of @cor:isotropic-kernel-basis, and the second subgroup contains the first with index $2$.
In particular, no definite-complement or hyperbolic-splitting hypothesis remains on $K_v$.
:::

::: {.proof}

Membership in $\overline G_v$ depends only on $r_d(\psi)$ by @lem:isotropic-image-well-defined(4), so $\overline G_v=r_d^{-1}(D_v)$; the set $D_v$ is computed by applying the finite test of @prop:isotropic-stabilizer-image to each element of the finite group $F_v$, and it is a subgroup because $\overline G_v$ is one.
The elements $\sigma_{t,x}$ generate $\overline G_v$ by @lem:finite-image-schreier-transversal, since $S$ generates $\Orth(K_v)$ and $T$ is its computed transversal.
Each $\sigma_{t,x}$ lies in $\overline G_v$, so by definition of $D_v$ its test passes and the lift $g_{t,x}$ exists by @prop:isotropic-stabilizer-image; it fixes $v$ and maps to $\sigma_{t,x}$ under $\rho_v$.
So the displayed subgroup maps onto $\langle\sigma_{t,x}\rangle=\overline G_v$ under $\rho_v$ and contains $\ker\rho_v=U_v$; hence it equals the full preimage of $\overline G_v$, which is $\Stab_{\Orth(L)}(v)$.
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

The two results of this section are the second clause of the original question and remain with research#783; nothing on this page establishes them independently, and the isotropic results above do not use them.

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

The family of @thm:even-orthogonal-group-generators generates the full group $\Orth(M)$, without a discriminant-kernel or spinor-norm restriction. In the isotropic theorem, $U_v$ is the full unipotent kernel of @thm:isotropic-stabilizer-kernel, generated by the explicit basis of @cor:isotropic-kernel-basis; it is not only the subgroup with integral Eichler parameters in $K_v$, and by @eq-isotropic-kernel-growth it is strictly larger than that subgroup for some $L$ and $v$. The Schreier lifts need not form a Levi subgroup, and no such assertion is made. The semidirect-product statement is used only under the separate hypothesis of @cor:isotropic-stabilizer-split. In the anisotropic theorem, the generators lie in exactly the discriminant-gluing preimage of @thm:anisotropic-stabilizer-image.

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
\tilde P_v=\theset{\lambda v+xg_2+yh_2\mid x\equiv y\pmod2},
$$
which strictly contains $dM_v+\ZZ v$ since $g_2+h_2\in\tilde P_v$ but $g_2+h_2\notin2M_v+\ZZ v$; hence $P_v$ strictly contains $K_v$, with $[P_v:K_v]=2$ by @eq-isotropic-kernel-index.
Concretely $P_v$ is generated by the class of $\tfrac12(g_2+h_2)$ together with the classes of $g_2$ and $h_2$, which are those of $K_v$; the parameters $\tfrac12g_2$ and $\tfrac12h_2$ are not in $P_v$.
Accordingly $t\left(v,\tfrac12(g_2+h_2)\right)$ is an isometry of $L$ in the kernel of $\rho_v$, with matrix in the basis $(g_1,g_2,h_1,h_2)$
$$
\begin{pmatrix}
1&-1&0&1\\
1&1&-1&0\\
0&-1&1&1\\
1&0&-1&1
\end{pmatrix},
$$
which satisfies $T^TGT=G$ for $G=\operatorname{diag}(2,2,-2,-2)$, fixes $v=(1,0,1,0)$, and acts on $K_v$ as the identity.
Whereas $t\left(v,\tfrac12g_2\right)$ is not integral: it sends $h_1$ to $h_1-g_2+\tfrac12v$, which is not in $L$.
Since $\kappa_s=0$ for the section with $s(g_2)=g_2$, $s(h_2)=h_2$ here, $\overline G_v=\Orth(K_v)$ by @cor:isotropic-stabilizer-split.
:::

::: {.example #ex:isotropic-integrality-pairing title="The two terms of the integrality condition cancel"}

Let $L$ be the rank-three lattice with basis $e_1,e_2,e_3$ and Gram matrix
$$
\begin{pmatrix}0&2&0\\2&0&1\\0&1&2\end{pmatrix},
$$
which is even of determinant $-8$; let $v\definedas e_1$ and $f\definedas e_2$, so that $v$ is primitive isotropic with $d=2$ and $(v,f)=2$.
Then $M_v=\langle e_1,e_3\rangle$ and $K_v=\langle e_3\rangle\cong\langle 2\rangle$.
The class $a=\tfrac12e_3$ satisfies $(a,L)\not\subseteq\ZZ$, since $(a,e_2)=\tfrac12$, and $\tfrac12d(a,a)=\tfrac12$, and $a\notin K_v$; so neither of the two conditions tested separately, and neither the class space $K_v$, sees it.
Nevertheless $t(v,a)\in\Orth(L)$: it fixes $e_1$, sends $e_2$ to $e_2+e_3-e_1$ and $e_3$ to $e_3-e_1$, so its matrix in the basis $(e_1,e_2,e_3)$ is
$$
\begin{pmatrix}1&-1&-1\\0&1&0\\0&1&1\end{pmatrix},
$$
and $T^TGT=G$ and $\det T=1$ for $G=\begin{pmatrix}0&2&0\\2&0&1\\0&1&2\end{pmatrix}$.
In @eq-isotropic-integrality the two terms $d\tilde a=2a=e_3$ and $\left[(a,f)+\tfrac12d(a,a)\right]v=(\tfrac12+\tfrac12)v=v$ combine to $e_3-v\in L$.
Correspondingly $m\definedas e_3$ lies in $\tilde P_v$, because $(e_3,M_v)\subseteq2\ZZ$ and $(e_3,f)+\tfrac12e_3^2=1+1=2\in2\ZZ$, and here $\tilde P_v=M_v$, so $K_v\subsetneq P_v$ with $[P_v:K_v]=d^{n-2}=2$, the largest value the bound allows in rank three.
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

::: {.example #ex:isotropic-kernel-does-not-grow title="A divisibility-two vector whose unipotent kernel is the complement class"}

Let $L=U(2)\perp\langle 2\rangle$, with basis $e,f,k$ and Gram matrix
$$
\begin{pmatrix}0&2&0\\2&0&0\\0&0&2\end{pmatrix},
$$
and put $v\definedas e$ and $f\definedas f$; the same lattice occurs again below, read there for the lift dependence of the image criterion and here for its unipotent kernel.
Then $v$ is primitive isotropic with $d=2$, $M_v=\langle e,k\rangle$, $K_v=\langle k\rangle\cong\langle 2\rangle$, $(v,f)=2$ and $(f,K_v)=0$.
For $m=\lambda e+yk$ the condition $(m,M_v)\subseteq2\ZZ$ is automatic, and
$$
(m,f)+\tfrac12m^2=2\lambda+y^2\in2\ZZ
\iff y\in2\ZZ ,
$$
so $\tilde P_v=\langle e,2k\rangle=2M_v+\ZZ v$ exactly.
Thus $dM_v+\ZZ v\subsetneq M_v$, since $k\notin2M_v+\ZZ v$, and yet $\tilde P_v=dM_v+\ZZ v$; by @eq-isotropic-kernel-index $[P_v:K_v]=1$ and $P_v=K_v$.
So the condition $dM_v+\ZZ v\ne M_v$ would wrongly predict that the kernel exceeds $\{t(v,a)\mid a\in K_v\}$, which is the reason @eq-isotropic-kernel-growth is stated with $\tilde P_v$ on the right.
Here $U_v=K_v=\ZZ k$ is generated by $t(v,k)$, and $\kappa_s=0$ for the section with $s(k)=k$, so $\overline G_v=\Orth(K_v)=\{\pm\id\}$ by @cor:isotropic-stabilizer-split, with $f$ itself the vector $f'$ of that corollary.
:::

::: {.example #ex:isotropic-image-trivial title="A purely unipotent stabilizer"}

Let $L$ be the rank-three lattice with basis $v,f,w$ and Gram matrix
$$
\begin{pmatrix}0&3&0\\3&2&1\\0&1&6\end{pmatrix},
$$
which is even of determinant $-54$, and put $v\definedas(1,0,0)$.
Then $v$ is primitive isotropic with $d=3$, $M_v=\langle v,w\rangle$, $K_v=\langle 6\rangle$, and $\kappa_s(w)=1$ for the section with $s(w)=w$, so $\kappa_s^*$ is the class of $\tfrac16w$ in $A_{K_v}\cong\ZZ/6\ZZ$.
Here $\Orth(K_v)=\{\pm\id\}$.
For $\psi=\id$ the class $\bar\nu_{\psi,s}$ is $0$, and $\Sigma_\psi=K_v/dK_v\cong\ZZ/3\ZZ$ has the three classes $0,w,2w$, on which
$$
\bar\Phi_s(cw)=c+3c^2\equiv c\pmod3,\qquad c=0,1,2 ,
$$
so exactly the class $0$ admits an integral $\mu$, namely $\mu=0$, and the identity lifts; the classes $w$ and $2w$ give $\mu=-\tfrac43$ and $\mu=-\tfrac{14}3$.
For $\psi=-\id$ one has $\bar\nu_{\psi,s}=-2\kappa_s^*\equiv-\tfrac13w$, and $dK_v^\#=\tfrac12\ZZ w$, so $\bar\nu_{\psi,s}+dK_v^\#=-\tfrac13w+\tfrac12\ZZ w$ meets $K_v=\ZZ w$ in no element at all, because $-\tfrac13+\tfrac12\ZZ$ contains no integer; hence $\Sigma_{-\id}$ is empty and $-\id\notin\overline G_v$ by @prop:isotropic-stabilizer-image.
So
$$
\overline G_v=\{\id\},\qquad \Stab_{\Orth(L)}(v)=U_v\cong\ZZ ,
$$
with $U_v$ generated by $t(v,w)$ by @cor:isotropic-kernel-basis, since $\tilde P_v=\ZZ v\oplus3\ZZ w$ here: the stabilizer is purely unipotent.
This is also the smallest specimen in which the test set $\Sigma_\psi$ has three classes; the intersection $\left(\bar\nu_{\psi,s}+dK_v^\#\right)\cap K_v$ of @prop:isotropic-stabilizer-image is here the infinite set $K_v$ itself for $\psi=\id$, which is why the criterion is stated on $\Sigma_\psi\subseteq K_v/dK_v$.
:::

::: {.example #ex:isotropic-image-proper title="A proper finite-index image"}

Let $L$ be the rank-four lattice with basis $v,f,w_1,w_2$ and Gram matrix
$$
\begin{pmatrix}0&2&0&0\\2&0&1&0\\0&1&2&0\\0&0&0&2\end{pmatrix},
$$
which is even of signature $(3,1)$, and put $v\definedas(1,0,0,0)$.
Then $d=2$, $M_v=\langle v,w_1,w_2\rangle$, $K_v=\langle 2\rangle\oplus\langle 2\rangle$, and $\kappa_s$ is $(f,s(-))$ with $\kappa_s(w_1)=1$ and $\kappa_s(w_2)=0$ for the section with $s(w_i)=w_i$, so $\kappa_s^*$ is the class of $\tfrac12w_1$.
The group $\Orth(K_v)$ is the group of signed coordinate permutations, of order $8$, and $\Gamma_v(2)$ is its subgroup of diagonal sign changes, of order $4$.
The transposition $\psi$ of $w_1,w_2$ has $\bar\nu_{\psi,s}=\tfrac12w_2-\tfrac12w_1$, and $dK_v^\#=2K_v^\#=K_v$, so $\bar\nu_{\psi,s}+dK_v^\#$ meets $K_v$ in no element and $\Sigma_\psi$ is empty; thus $\psi\notin\overline G_v$, and the signed transposition is excluded in the same way.
The identity, $\mathrm{diag}(1,-1)$, $\mathrm{diag}(-1,1)$ and $-\id$ do lie in $\overline G_v$.
Hence $\overline G_v=\Gamma_v(2)$ has index $2$ in $\Orth(K_v)$: the congruence subgroup of @thm:isotropic-stabilizer-image-level is attained here, while the crude bound $\abs{\Orth(K_v/dK_v)}$ is not sharp.
:::

::: {.example #ex:isotropic-image-weyl title="The image can be the Weyl group of a root lattice"}

Let $L$ have basis $k_1,k_2,f,v$ and Gram matrix
$$
\begin{pmatrix}2&1&1&0\\1&2&0&0\\1&0&0&3\\0&0&3&0\end{pmatrix},
$$
which is even of determinant $-27$ and signature $(3,1)$; let $v$ be the fourth basis vector and $f$ the third.
Then $v$ is primitive isotropic with $d=3$, $M_v=\langle k_1,k_2,v\rangle$, and $K_v=\langle k_1,k_2\rangle$ is the root lattice $A_2$ with Gram matrix $\begin{pmatrix}2&1\\1&2\end{pmatrix}$, so $\Orth(K_v)\cong D_6$ has order $12$.
Here $\kappa_s(k_1)=1$ and $\kappa_s(k_2)=0$ for the section with $s(k_i)=k_i$, so $\kappa_s^*=\tfrac23k_1-\tfrac13k_2$, and $\overline G_v$ is the Weyl group $W(A_2)\cong S_3$, of index $2$: the six elements
$$
\id,\quad \begin{pmatrix}-1&-1\\0&1\end{pmatrix},\quad \begin{pmatrix}-1&-1\\1&0\end{pmatrix},\quad
\begin{pmatrix}0&1\\-1&-1\end{pmatrix},\quad \begin{pmatrix}0&1\\1&0\end{pmatrix},\quad \begin{pmatrix}1&0\\-1&-1\end{pmatrix}
$$
lie in $\overline G_v$ and the other six, including $-\id$, do not.
For $-\id$ the criterion fails already at the first step: $\bar\nu_{-\id,s}=-2\kappa_s^*=-\tfrac43k_1+\tfrac23k_2$, which is not in $K_v+3K_v^\#=K_v$ because $3K_v^\#\subseteq K_v$; so the coset $\bar\nu_{-\id,s}+3K_v^\#$ misses $K_v$ and $\Sigma_{-\id}$ is empty.
For $\id$ the class of $0$ is in $\Sigma_\id$ and $\bar\Phi_s=0$, so $\id\in\overline G_v$.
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
Then $d=1$, $M_v=\langle v,w\rangle$, $K_v=\langle 2\rangle$, and $\kappa_s^*$ is the class of $\tfrac12w\ne0$ for the section with $s(w)=w$, so $L$ is not an orthogonal direct sum $U\perp K$.
By @thm:isotropic-stabilizer-image-level we still have $\overline G_v=\Orth(K_v)=\{\pm\id\}$, and both elements lift.
The lift of $-\id$ fixes $v$ and $f$ and sends $w$ to $-w+2v$.
Since it fixes the other two basis vectors, it is an isometry exactly when the three pairings of the image of $w$ with $v,f,w$ agree with $(v,w)=0$, $(f,w)=1$, $(w,w)=2$; and they do:
$$
(-w+2v,v)=0,\qquad(-w+2v,f)=-1+2\cdot1=1,\qquad(-w+2v,-w+2v)=2-0+0=2 .
$$
The shorter candidate $w\mapsto-w+v$ fails the second of them: $(-w+v,f)=-1+1=0\ne1=(w,f)$; so the coefficient $2$ in front of $v$ is the one the pairings force.
So the surjectivity for $d=1$ does not require the hyperbolic plane to split off; only the splitting of @cor:isotropic-stabilizer-split does.
:::
