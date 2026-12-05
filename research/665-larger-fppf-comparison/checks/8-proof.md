# Fixed-section blowup and the trace deck over nonreduced bases

This note proves two load-bearing lemmas for the algebraic reconstruction on the actual one-node invariant $(4,4)$ locus. It does **not** assume or prove that every retained enhancement is presented. The section-module/quadric input and the finite generation of the section ring are stated explicitly rather than smuggled into the proof.

Throughout, $B$ is a locally Noetherian $\mathbb C$-scheme. Before Lemma 1 makes the source finite over a scheme, algebraic spaces are allowed; all local assertions there can be checked on étale local rings. Afterwards all relevant objects are schemes.

## 1. The fixed-section blowup gives a canonical double cover

### Lemma 1

Let $p:X\to B$ be a smooth proper family, of finite presentation and relative dimension two, with an involution $\iota$, and let $E=\operatorname{Fix}(\iota)$ be a smooth proper $\mathbb P^1$-bundle and a relative effective Cartier divisor in $X$. Let $Q\to B$ be a smooth proper scheme family, of finite presentation and relative dimension two, with an involution $\tau$, and let $m:X\to Q$ be $\iota/\tau$-equivariant. Assume:

1. $L$ is a line bundle on $X$ with $L=m^*H$ for a line bundle $H$ on $Q$;
2. $m|_E$ contracts $E$ to a $\tau$-fixed section $a:B\to Q$, that is, $m|_E=a\circ p_E$;
3. on every geometric fibre, $m_b$ is the map from the minimal resolution of the usual contracted one-node $(4,4)$ double cover to its smooth quadric, and, scheme-theoretically,
   $$m_b^{-1}(a_b)=E_b;$$
4. the induced map $\widehat\pi_b:X_b\to\operatorname{Bl}_{a_b}Q_b$ is the usual finite flat double cover of the blown-up quadric.

Put $\widehat Q=\operatorname{Bl}_{a(B)}Q$, with exceptional divisor $e$, and let $\beta:\widehat Q\to Q$ be the blowdown. Then there is a unique factorization
$$m=\beta\circ\widehat\pi,\qquad \widehat\pi:X\to\widehat Q,$$
with $\widehat\pi^{-1}(e)=E$. The map $\widehat\pi$ is finite locally free of rank two. Its trace deck $j$ has the following properties.

* $j$ is canonical and commutes with arbitrary parameter base change.
* $j$ commutes with $\iota$ and satisfies $m\circ j=m$, hence $j^*L=L$.
* If $S=X/\langle\iota\rangle$ is a Coble family and $L=q^*L_{h_S}$ for the branch-normalized representative $L_{h_S}$, then the involution $\bar j$ induced on $S$ preserves its branch and the class $h_S$.
* $\operatorname{Fix}(j)$ is a relative effective Cartier divisor in $X$. On each geometric fibre $j_b$ is the presenting del Pezzo deck, so it is antisymplectic.

Every construction is natural in isomorphisms of the input data.

### Proof

**The pullback ideal.** Let $J\subset\mathcal O_Q$ be the ideal of $a(B)$. We first prove
$$J\mathcal O_X=\mathcal O_X(-E).\tag{1}$$
No flatness assertion for a cokernel is needed. Étale locally along $a$, choose relative coordinates $x,y$ on $Q$ with $J=(x,y)$. At a point of $E$, choose a local equation $r$ for $E$. Since $m|_E=a\circ p_E$, we can write
$$m^*x=r x_1,\qquad m^*y=r y_1.$$
On the geometric fibre through the point, hypothesis (3) gives
$$r_b(x_{1,b},y_{1,b})=(r_b).$$
Since $r_b$ is a nonzerodivisor in the fibre local ring, $(x_{1,b},y_{1,b})$ is the unit ideal. A linear combination which is a unit modulo the base maximal ideal is already a unit in the total local ring. Thus $(x,y)=J\mathcal O_X=(r)$ near that point. Away from $E$, the same fibre equality shows that one pulled-back generator is a unit. This proves (1), including over nonreduced bases.

**The blowup and finite flatness.** By (1), the inverse image of $a(B)$ is the effective Cartier divisor $E$. The universal property of blowing up for algebraic spaces ([Stacks 085U](https://stacks.math.columbia.edu/tag/085U)) gives the unique $\widehat\pi$ and the equality $\widehat\pi^{-1}(e)=E$.

Along a section of a smooth relative surface, the blowup has the ordinary charts obtained from $\operatorname{Bl}_{(0,0)}\mathbb A^2_B$. Explicitly, its two charts and the exceptional divisor are defined by the same equations after every base change. Consequently $\widehat Q\to B$ is smooth and proper and commutes with parameter base change.

The composition $\beta\widehat\pi=m$ is proper and $\beta$ is separated, so $\widehat\pi$ is proper. Its geometric fibres are finite by hypothesis (4). Proper plus discrete geometric fibres gives finiteness for algebraic spaces ([Stacks 0A4X](https://stacks.math.columbia.edu/tag/0A4X)). Since $\widehat Q$ is a scheme, $X$ is now a scheme finite over it. The families $X,\widehat Q$ are locally Noetherian over $B$, $X/B$ is flat, and every $\widehat\pi_b$ is flat. The fibral flatness criterion ([Stacks 039D](https://stacks.math.columbia.edu/tag/039D), the global scheme case of section 37.16) therefore makes $\widehat\pi$ flat. Finite and flat over a locally Noetherian target is finite locally free ([Stacks 0416](https://stacks.math.columbia.edu/tag/0416)); its rank is two by (4).

**The trace deck and its fixed divisor.** Because $2$ is invertible, trace splits the rank-two cover algebra as
$$\widehat\pi_*\mathcal O_X=\mathcal O_{\widehat Q}\oplus\widehat N,$$
where $\widehat N$ is the invertible trace-zero summand. Locally a generator $z$ of $\widehat N$ satisfies $z^2=u$ for $u\in\mathcal O_{\widehat Q}$: Cayley--Hamilton for multiplication by $z$ on the basis $1,z$ proves this directly. The trace deck is
$$j(a+bz)=a-bz,$$
or globally $j(t)=\operatorname{Tr}(t)-t$. It is a canonical algebra involution and commutes with base change.

Let $D=V(u)\subset\widehat Q$ be the local branch. Its geometric fibres are the smooth strict transforms of the presented branch. Since $\widehat Q/B$ is flat of finite presentation and $D$ is locally principal with Cartier geometric fibres, [Stacks 062Y(3)](https://stacks.math.columbia.edu/tag/062Y) makes $D$ a relative effective Cartier divisor. In particular $u$ is a nonzerodivisor and $D/B$ is flat. The scheme-theoretic fixed locus of $j$ is locally
$$\operatorname{Spec}\bigl(\mathcal O_{\widehat Q}[z]/(z^2-u,z)\bigr)
 =\operatorname{Spec}\bigl(\mathcal O_{\widehat Q}/(u)\bigr).$$
Moreover $z$ is a nonzerodivisor: if $z(a+bz)=0$, freeness on $1,z$ gives $a=0$ and $bu=0$, hence $b=0$. Thus $\operatorname{Fix}(j)$ is a relative effective Cartier divisor in $X$ and is flat over $B$. Fixed schemes and trace splitting commute with base change.

The involution $\iota$ stabilizes $a(B)$ and therefore lifts canonically to $\widehat Q$. Uniqueness in the blowup universal property proves equivariance of $\widehat\pi$. Conjugating the trace deck by this lift preserves it, so $j\iota=\iota j$. Since $j$ is a deck transformation over $\widehat Q$,
$$m j=\beta\widehat\pi j=\beta\widehat\pi=m,$$
and hence $j^*L=L$. On geometric fibres $j_b$ is the stated presenting deck, so its sign on the symplectic form is $-1$.

**The induced Coble involution.** Let $q:X\to S$ be the degree-two Coble cover and write $s:S\to B$. Since $j$ commutes with $\iota$, it induces an involution $\bar j$ on $S$ with $q j=\bar j q$. It preserves $E$, hence preserves the intrinsic branch $q(E)$. It remains to prove preservation of $h_S$ scheme-theoretically, not just fibrewise.

Put
$$M=\bar j^{\,*}L_{h_S}\otimes L_{h_S}^{-1}.$$
From $j^*L=L$ we obtain $q^*M\simeq\mathcal O_X$. Taking norms gives $M^{\otimes2}\simeq\mathcal O_S$ after any geometric base change. On a geometric fibre, $\operatorname{Pic}(S_b)$ is torsion-free and $q_b^*$ is injective, so $M_b\simeq\mathcal O_{S_b}$. Thus $M_b$ has one-dimensional $H^0$ and vanishing higher cohomology. Perfect cohomology and base change ([Stacks 0CTM](https://stacks.math.columbia.edu/tag/0CTM)) for the proper flat family $S/B$ and the $B$-flat line bundle $M$, followed by cancellation of the top possible cohomology degree, shows that $s_*M$ is invertible and
$$s^*s_*M\xrightarrow{\sim}M.$$
Consequently $M$ is the pullback of a base line and is zero in $\operatorname{Pic}_{S/B}(B)$. Hence $\bar j^{\,*}h_S=h_S$, including over nilpotent bases. $\square$

For the actual intrinsic quadric map, assumption (2) is not extra data. The branch normalization gives $L|_E\simeq\mathcal O_E$ canonically; since $p_{E*}\mathcal O_E=\mathcal O_B$ universally, restriction gives $p_*L\to\mathcal O_B$. Base-point freeness on fibres makes it surjective, hence gives the section $a$. Its factorization through the quadric and its $\tau$-fixedness follow by pullback along the fppf cover $E\to B$.

## 2. Comparing the contracted cover and the blown-up trace algebra

### Lemma 2

Retain Lemma 1. Suppose in addition that:

1. $c:X\to W$ and $\pi:W\to Q$ satisfy $m=\pi c$;
2. $\pi$ is finite locally free of rank two, with trace splitting
   $$\pi_*\mathcal O_W=\mathcal O_Q\oplus N,\qquad z^2=f$$
   locally;
3. $c$ is equivariant for $\iota$ and $j$, and on every geometric fibre $(c_b,\pi_b)$ is the original contraction and contracted double cover;
4. $c|_E$ factors through a section $b:B\to W$ over $a$, and $W^\iota=b(B)$ scheme-theoretically.

Then
$$\widehat N(-e)\simeq\beta^*N,$$
canonically, or equivalently $\widehat N\simeq\beta^*N(e)$. The multiplication on $\widehat N$ is obtained by cancelling $e^2$ from $f$. Thus $X$ is canonically the normalized double cover
$$\underline{\operatorname{Spec}}_{\widehat Q}
  \bigl(\mathcal O_{\widehat Q}\oplus\beta^*N(e)\bigr),
  \qquad v^2=\beta^*f/e^2.$$
This identification, the involutions, and the contraction commute with arbitrary parameter base change.

### Proof

The deck induced by $j$ on $W$ is the trace deck. To check this with nilpotents, write its local action on a trace-zero generator as $g(z)=a+bz$. Since $g$ is an involution over $Q$, $b^2=1$ and $a(1+b)=0$; compatibility with $z^2=f$ also gives $2ab=0$. On every geometric fibre $b=-1$. Put $n=b+1$. Then $b^2=1$ gives $n(n-2)=0$, and $n-2$ is a unit, so $n=0$ and $b=-1$. Now $2ab=0$ gives $a=0$. Hence $g(z)=-z$ locally, as required.

The fibre product $\widehat W=W\times_Q\widehat Q$ has cover algebra $\mathcal O_{\widehat Q}\oplus\beta^*N$. The map
$$\gamma=(c,\widehat\pi):X\to\widehat W$$
is $j$-equivariant. It therefore induces a map of trace-zero lines
$$\phi:\beta^*N\longrightarrow\widehat N.$$
Note that $\gamma$ is a normalization map, **not** generally an isomorphism. In the standard local coordinates the fibre product has equation $z^2=r^2\widehat f$, while $X$ has $v^2=\widehat f$ and $z=rv$.

We must justify the divisibility by $e$ scheme-theoretically. The Coble involution covers $\tau$, so it need not be an $\mathcal O_Q$-linear endomorphism of $N$ globally. It does, however, stabilize $a$, and therefore induces an $\mathcal O_B$-linear endomorphism of the line $a^*N$. That endomorphism is $-1$ on every presented geometric fibre. If it is multiplication by $u$, then $u^2=1$. Put $n=u+1$, which vanishes on the geometric fibres. The equation $u^2=1$ gives $n(n+2)=0$; since $n+2$ is a unit, $n=0$. Thus $\iota$ acts as $-1$ on $a^*N$. (Involutivity is essential here: fibrewise vanishing of a scalar alone would not suffice over a nonreduced base.) If $z$ is a local generator of $N$, the fixed-subscheme ideal over $a$ contains $z|_a-\iota(z|_a)=2z|_a$. Since $2$ is invertible and $W^\iota=b(B)$, we get $z|_a\in I_b$. Since $c|_E$ factors through $b$, the corresponding negative coordinate pulled back to $X$ vanishes on $E$.

Write $e=(r)$ locally. Because $E=\widehat\pi^{-1}(e)$, this pulled-back negative coordinate belongs to $r\widehat\pi_*\mathcal O_X$. It is $j$-anti-invariant and $r$ is $j$-invariant, so it belongs to $r\widehat N$. Hence $\phi$ factors as a map of line bundles
$$\phi_e:\beta^*N\longrightarrow\widehat N(-e).$$
On every geometric fibre the standard charts have $z=rv$, so $\phi_e$ sends a generator to a generator. A line-bundle map which is surjective on every geometric fibre is surjective by Nakayama, hence an isomorphism. Therefore $\widehat N(-e)\simeq\beta^*N$.

Comparing squares in the two cover algebras and cancelling the square of the relative Cartier equation $r$ gives the multiplication $v^2=f/r^2$; the cancellation is legitimate because $r$ is a nonzerodivisor. The identity on $\mathcal O_{\widehat Q}$ together with $\phi_e$ identifies the original rank-two algebra $\widehat\pi_*\mathcal O_X$ with the normalized double-cover algebra in the statement. All steps used only trace, fibre product, the fixed section and the Cartier divisor $e$, so they commute with base change and natural isomorphisms. $\square$

Hypothesis (4) of Lemma 2 can itself be checked without any reduced-base assumption if $b$ has been obtained from the graded restriction of sections and every geometric fibre is the standard contracted cover. Indeed $W^\iota$ is closed in the proper scheme $W$, its geometric fibres are the reduced node, and it is therefore finite over $B$. The section $b$ splits its finite pushforward algebra as $\mathcal O_B\oplus K$. The finite module $K$ has zero geometric fibres and hence is zero by ordinary Nakayama. Thus $W^\iota=b(B)$. In the affine node ring, the same calculation shows why the fixed locus is reduced: $\iota(x,y,z)=(-x,-y,-z)$ generates the ideal $(x,y,z)$.

## 3. Scope and source checks

The cited criteria were checked at their actual statements:

* [085U](https://stacks.math.columbia.edu/tag/085U) requires exactly that the inverse image of the centre be effective Cartier; (1) verifies that hypothesis.
* [0A4X](https://stacks.math.columbia.edu/tag/0A4X) applies to algebraic spaces and allows the discrete-geometric-fibre formulation.
* The flatness argument uses the scheme statement **039D**, after finiteness over $\widehat Q$ has made $X$ a scheme; it does not apply the scheme-only tag prematurely to an algebraic space.
* [0416](https://stacks.math.columbia.edu/tag/0416) gives finite locally free from finite and flat over a locally Noetherian target.
* [062Y(3)](https://stacks.math.columbia.edu/tag/062Y) is used for a locally principal closed subscheme with Cartier fibres, so no prior flatness of the fixed locus is hidden in the argument.

These two lemmas supply the fixed-section, trace-deck and normalized-cover part of the reconstruction. They do not classify the additional nonpresented enhancements, and they are fully compatible with the accepted counterexample to essential surjectivity of the presented atlas.
