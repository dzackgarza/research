# Hyperbolic index and integral splitting {#sec-integral-hyperbolic-index}

Let $R$ be $\bZ$, $\bQ$, or $\bR$, and let $(L,b)$ be a finite @{term:def:free-module/free} @{term:def:form-axioms/symmetric} bilinear $R$-module. Write $q(x)=b(x,x)$. The @{term:def:hyperbolic-plane} $U_R$ has a @{term:def:based-module} $e,f$ with
$$
q(e)=q(f)=0,\qquad b(e,f)=1,\qquad
H=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
The bilinear convention gives $q(x+y)=q(x)+2b(x,y)+q(y)$ [Conrad, *Bilinear Forms*, §§2, 6](https://kconrad.math.uconn.edu/blurbs/linmultialg/bilinearform.pdf).

::: {.definition #def:integral-hyperbolic-index title="Integral hyperbolic index" defines="integral hyperbolic index; h-b-z-l|$h_{\bZ}(L)$"}

For an integral @{term:def:lattice/lattice} $L$, its @{term:def:integral-hyperbolic-index} is
$$
h_{\bZ}(L)=\max\{r\geq0:U_{\bZ}^{\perp r}\perp M\cong L\text{ for some }M\}.
$$
:::

Over $\bQ$ and $\bR$ the same formula defines $h_R(L)$; for a @{term:def:polarization/nondegenerate} form it is the @{term:def:witt-index} Knebusch, “Specialization of Quadratic and @{term:def:form-axioms/initial-symmetric} Bilinear Forms”, [§2, Theorem 1](https://homepages.uni-regensburg.de/~knm22087/book.pdf). If $G$ is the Gram matrix in a selected @{term:def:based-module}, a constructive splitting is a Gram matrix $G_M$ and a matrix $P\in\mathrm{GL}_n(R)$ such that
$$
P^TGP=H^{\oplus h_R(L)}\oplus G_M. \tag{1}
$$
The columns of $P$ define the isometry $U_R^{\perp h_R(L)}\perp M\to L$. Over $\bZ$, $\det P=\pm1$ is essential.

::: {.proposition #prop:hyperbolic-index-base-change title="Indices under base change"}

For an integral @{term:def:lattice/lattice} $L$,
$$
h_{\bZ}(L)\leq h_{\bQ}(L\otimes\bQ)\leq h_{\bR}(L\otimes\bR).
$$
If $L$ is @{term:def:polarization/nondegenerate} of @{term:def:signature} $(n_+,n_-)$, then
$$
h_{\bZ}(L)\leq i_W(L_{\bQ})\leq\min(n_+,n_-).
$$
:::

::: {.proof proves="prop:hyperbolic-index-base-change"}

Tensor an @{term:def:lattice-split} with $\bQ$ and then $\bR$. The rational span of one @{term:def:orthogonal-complement/isotropic} vector in each integral @{term:def:hyperbolic-plane} is @{term:def:isotropic-subspace/totally-isotropic}. A @{term:def:isotropic-subspace/totally-isotropic-subspace} of $L_{\bR}=V^+\perp V^-$ meets (@def:replete-full-meet) either @{term:def:definiteness/definite} summand trivially, so both projections from it are @{term:def:injective-map/injective}. Its dimension is at most $n_+$ and $n_-$. Nondegeneracy matters: a @{term:def:two-witnesses} is @{term:def:isotropic-subspace/totally-isotropic} but contributes no sign to the @{term:def:signature}.
:::

## A specified summand and its complement {#sec-hyperbolic-summand}

::: {.proposition #prop:hyperbolic-summand-splits title="Splitting a hyperbolic summand"}

Suppose $e_1,f_1,\ldots,e_r,f_r\in L$ satisfy
$$b(e_i,e_j)=b(f_i,f_j)=0,\qquad b(e_i,f_j)=\delta_{ij}.$$
Let $S$ be their span. Then addition gives an isometry $S\perp S^\perp\xrightarrow{\sim}L$, with complementary projection
$$\pi_{S^\perp}(x)=x-\sum_{i=1}^r\qty{b(x,f_i)e_i+b(x,e_i)f_i}. \tag{2}$$
In particular an isometric integral embedding $U_{\bZ}^{\perp r}\to L$ has @{term:def:saturation/primitive} @{term:def:codomain-of-a-map/image}.
:::

::: {.proof proves="prop:hyperbolic-summand-splits"}

Pairing (2) with any $e_j$ or $f_j$ gives zero. The difference $x-\pi_{S^\perp}(x)$ lies in $S$, and pairing an element of $S\cap S^\perp$ with $f_j$ and $e_j$ kills every coefficient. Thus $L=S\oplus S^\perp$, with vanishing cross pairing. The integral formula makes this a direct sum of integral modules, so the quotient by $S$ is @{term:def:free-module/free}.
:::

## Radical reduction {#sec-hyperbolic-radical}

::: {.proposition #prop:hyperbolic-radical-reduction title="Radical reduction"}

Let $N=\operatorname{rad}(L)$. Over each of the three rings above, $N$ is @{term:def:saturation/saturated}, $L/N$ is @{term:def:free-module/free} and @{term:def:polarization/nondegenerate}, and
$$L\cong N\perp(L/N),\qquad h_R(L)=h_R(L/N).$$
A splitting of $L/N$ lifts to a splitting of $L$ whose complement contains $N$.
:::

::: {.proof proves="prop:hyperbolic-radical-reduction"}

If $ax\in N$ for nonzero $a\in R$, then $ab(x,y)=0$ for every $y$, hence $x\in N$. The quotient is @{term:def:free-module/free} because $R$ is a field or $\bZ$; choose a linear section. The @{term:def:two-witnesses} is perpendicular to the section, proving the first decomposition. Its quotient form has zero @{term:def:two-witnesses}. A @{term:def:hyperbolic-plane/hyperbolic} summand of $L/N$ lifts along the section, and @prop:hyperbolic-summand-splits [splits]{.other-sense} (@def:hyperbolic-plane) it in $L$. Conversely, the @{term:def:codomain-of-a-map/image} of a @{term:def:hyperbolic-plane/hyperbolic} summand in $L/N$ remains @{term:def:hyperbolic-plane/hyperbolic}.
:::

The zero module has @{term:def:integral-hyperbolic-index} zero; the empty @{term:def:based-module} change has determinant one.

In selected @{term:def:based-module/bases}, let $X$ have the @{term:def:definiteness/hyperbolic} columns, $X^TGX=H^{\oplus r}$. A *full* @{term:def:based-module} $Y$ of $\ker_R(X^TG)$ gives
$$P=(X\mid Y),\qquad G_M=Y^TGY,\qquad P^TGP=H^{\oplus r}\oplus G_M. \tag{3}$$
Over $\bZ$, a Smith decomposition $W(X^TG)V=D$ provides the full integer @{term:def:kernel-cokernel} from the columns of unimodular $V$ corresponding to zero columns of $D$. Clearing denominators of a rational @{term:def:kernel-cokernel} @{term:def:based-module} may yield a proper sublattice. @prop:hyperbolic-summand-splits proves that $P$ is unimodular.

The specified inclusion $\iota_S:S\to L$ and complementary inclusion $\iota_M:M\to L$ induce the forward isometry. Its inverse is $x\mapsto(x-\pi_M(x),\pi_M(x))$. A chosen @{term:def:saturation/primitive} integral embedding alone does not imply such a decomposition: $(1,1)$ in $\langle1,1\rangle$ is @{term:def:saturation/primitive}, while it and its perpendicular $(1,-1)$ span @{term:def:index} two.

## Integral hyperbolic pairs {#sec-integral-hyperbolic-pairs}

For $e\in L$, the @{term:def:lattice-divisibility/divisibility} $\operatorname{div}(e)$ is the positive generator of $b(e,L)$, equivalently the gcd of the entries of $Ge$. Suppose $q(e)=0$ and $\operatorname{div}(e)=1$. Bézout gives $v$ with $b(e,v)=1$; then
$$f=v-\frac{q(v)}2e,\qquad b(e,f)=1,\quad q(f)=0. \tag{4}$$
This is integral precisely when $q(v)$ is [even]{.other-sense}. In an @{term:def:even-lattice} every such $e$ has a partner.

In an @{term:def:odd-lattice}, choose one Bézout solution $v_0$ and an integer @{term:def:based-module} $k_i$ of $\ker b(e,-)$. Every solution is $v_0+k$, and
$$q(v_0+k)\equiv q(v_0)+q(k)\pmod2.$$
The @{term:not:lattice-basic-invariants} modulo two is additive, so an even-norm solution exists precisely when $q(v_0)$ is [even]{.other-sense} or one of the $k_i$ has [odd]{.other-sense} @{term:not:lattice-basic-invariants}. The same calculation gives a partner of a supplied vector. It does not decide whether an unsupplied suitable $e$ exists.

## Maximality over the integers {#sec-integral-hyperbolic-algorithm}

The bounded searches of @sec-effective-integral-embedding-bounds give a finite existence decision for each $\operatorname{Emb}_{\bZ}(U^{\perp r},L)$ when the @{term:def:polarization/nondegenerate} quotient has @{term:def:rank-of-free-module/rank} at least three. Search $r$ from the rational @{term:def:index} down to one. At the first nonempty embedding space, take its map $j$, then form (3) from its @{term:def:codomain-of-a-map/images}. If every space is empty, return the identity $L\to L$ as the index-zero splitting. Each search is finite, and @prop:hyperbolic-summand-splits turns a successful embedding into the required integral isometry. Searching in $L$ for every $r$ avoids an integral cancellation premise: a complement with no further $U$ need not certify that the first choice was [maximal]{.other-sense}.

@{term:def:rank-of-free-module/initial-rank} zero and one have @{term:def:index} zero. A @{term:def:polarization/nondegenerate} rank-two integral form has @{term:def:index} one exactly when it is @{term:def:even-lattice/even} and has determinant $-1$. Necessity follows from $H$. Conversely, the determinant makes the binary form @{term:def:definiteness/indefinite} and rationally @{term:def:isotropic-subspace/isotropic}. Clear denominators of a rational zero and divide by its coordinate gcd to get a @{term:def:saturation/primitive} integral @{term:def:isotropic-subspace/isotropic} $e$. Unimodularity makes $Ge$ @{term:def:saturation/primitive}, and (4) supplies an integral partner.

For $L\cong U^{\perp r}\perp M$, the @{term:def:metric-dual/discriminant-group} of $L$ is that of $M$, so its [minimum]{.other-sense} number of generators is at most $\operatorname{rank}(L)-2r$. If $2r=\operatorname{rank}(L)$, then $L$ is @{term:def:even-lattice/even}.

Genus equality is not a general isometry decision. Peters's “[Primitive]{.other-sense} @{term:def:lattice/lattices}”, [Theorem 2.3](https://www-fourier.ujf-grenoble.fr/~peters/Articles/PrimLats.pdf) gives a uniqueness range for an @{term:def:definiteness/indefinite} @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $n$: discriminant @{term:def:coble-discriminant-forms/length} at most $n-2$ for @{term:def:even-lattice/plural} and at most $n-3$ for @{term:def:odd-lattice/plural}. Since $U^r$ is unimodular, a [comparison]{.other-sense} with $U^r\perp M$ lies in that range when the @{term:def:lattice/lattice} is @{term:def:even-lattice/even} and $r\ge1$, or @{term:def:odd-lattice/odd} and $r\ge2$. The [odd]{.other-sense} $r=1$ case requires an actual embedding or isometry decision.

::: {.example #ex:hyperbolic-indices title="Three base rings"}

For $\langle1,-2\rangle$, the indices over $(\bZ,\bQ,\bR)$ are $(0,0,1)$: $x^2=2y^2$ has no nonzero rational solution. For $2H$ they are $(0,1,1)$: $e=(1,0)^T$, $f=(0,1/2)^T$ form a rational @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-pair}, while every integral pairing is @{term:def:even-bilinear-form/even}. For $\langle1,-1\rangle$ they are also $(0,1,1)$: $e=(1,1)^T$, $f=(1/2,-1/2)^T$ form a rational pair, but the @{term:def:lattice/lattice} is @{term:def:odd-lattice/odd} [even]{.other-sense} though the integral $e$ has @{term:def:lattice-divisibility/divisibility} one. Finally $H\oplus2H$ has indices $(1,2,2)$; its displayed first plane @{term:def:lattice-split/splits} integrally, and a second integral plane would force determinant one, whereas its determinant is four.
:::
