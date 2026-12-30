# Bilinear and quadratic forms {#sec-form-theory}

Fix a @{term:def:operation-axioms/commutative} ring $R$ and an $R$-module $W$, the *value module*.

::: {.definition #def:form-presheaves title="Bilinear and quadratic form presheaves" defines="$T_R(M)_2$; bil-r-w|$\Bil_{R,W}$; quad-r-w|$\operatorname{Quad}_{R,W}$; gamma-r-2-m|$\Gamma_R^2(M)$"}

For $M\in R\text{-}\mathbf{Mod}$, write
$$
T_R(M)_2\definedas M\tensor_RM
$$
for the degree-two homogeneous summand of the tensor algebra $T_R(M)$. Define
$$
\Bil_{R,W}(M)
\definedas
\Hom_{R\text{-}\mathbf{Mod}}\qty{T_R(M)_2,W}.
$$
For $f\colon M\to N$, @{term:def:pullback-square} is
$$
f^*\colon\Bil_{R,W}(N)\too\Bil_{R,W}(M),
\qquad
b\longmapsto b\circ(f\tensor_Rf),
$$
so
$$
\Bil_{R,W}\colon(R\text{-}\mathbf{Mod})^{\opop}\too R\text{-}\mathbf{Mod}
$$
is a presheaf.

For $M\in R\text{-}\mathbf{Mod}$, let @{term:def:form-presheaves/gamma-r-2-m} be the quotient of the @{term:def:free-module/free} $R$-module on symbols $[x]$, $x\in M$, by the relations
$$
\begin{aligned}
[rx]&=r^2[x],\\
[x+y+z]-[x+y]-[x+z]-[y+z]+[x]+[y]+[z]&=0,\\
[rx+y]-[rx]-[y]&=r\qty{[x+y]-[x]-[y]}.
\end{aligned}
$$
The map $\gamma_M\colon M\to\Gamma_R^2(M)$, $x\mapsto[x]$, is universal among maps $q\colon M\to W$ satisfying $q(rx)=r^2q(x)$ and having $R$-bilinear @{term:def:polarization-functors/polarization}.
Hence
$$
\operatorname{Quad}_{R,W}(M)
\definedas
\Hom_{R\text{-}\mathbf{Mod}}\qty{\Gamma_R^2(M),W}.
$$
For $f\colon M\to N$, the @{term:def:cells/morphism} $\Gamma_R^2(f)[x]=[f(x)]$ gives @{term:def:pullback-square} by precomposition, so
$$
\operatorname{Quad}_{R,W}\colon(R\text{-}\mathbf{Mod})^{\opop}\too R\text{-}\mathbf{Mod}
$$
is a presheaf.
:::

::: {.definition #def:form-categories title="Form categories" defines="$\mathcal B_{R,W}$; mcq-r-w|$\mcq_{R,W}$; variable-value category; bil-mod-r|$\mathbf{BilMod}_R$; p-bil|$p_{\mathrm{Bil}}$; quad-mod-r|$\mathbf{QuadMod}_R$; p-quad|$p_{\mathrm{Quad}}$; preserves"}

For fixed value module $W$, define $\mathcal B_{R,W}$ to have pairs $(M,b)$ with $b\in\Bil_{R,W}(M)$ and @{term:def:cells/morphisms}
$$
f\in\Hom_{R\text{-}\mathbf{Mod}}(M,N)
$$
satisfying
$$
b_M=b_N\circ(f\tensor_Rf).
$$
Define $\mcq_{R,W}$ similarly from $\operatorname{Quad}_{R,W}$.

Define the @{term:def:form-categories/variable-value-category} $\mathbf{BilMod}_R$ to have triples $(M,W,b)$ and @{term:def:cells/morphisms}
$$
(f,u)\colon(M,W,b_M)\too(N,V,b_N)
$$
with $f\colon M\to N$, $u\colon W\to V$ in $R\text{-}\mathbf{Mod}$ and
$$
u\circ b_M=b_N\circ(f\tensor_Rf).
$$
The projection
$$
p_{\mathrm{Bil}}\colon\mathbf{BilMod}_R\too R\text{-}\mathbf{Mod},
\qquad
(M,W,b)\longmapsto W
$$
has @{term:def:fiber-over-point/fibre} $p_{\mathrm{Bil}}^{-1}(W)=\mathcal B_{R,W}$.
Define $\mathbf{QuadMod}_R$ and $p_{\mathrm{Quad}}$ analogously using $\Gamma_R^2(M)$; its @{term:def:fiber-over-point/fibre} over $W$ is $\mcq_{R,W}$.
:::

::: {.proposition #prop:bilmod-cokernels title="Cokernels in the variable-value form category"}
The category $\mathbf{BilMod}_R$ has @{term:def:preadditive/zero-object} $(0,0,0)$. For a @{term:def:cells/morphism}
$(f,u):(M,W,b)\to(N,V,c)$, put
$$
J=\operatorname{im}u+
 \langle c(f(M),N),\,c(N,f(M))\rangle_R\subseteq V.
$$
Its @{term:def:kernel-cokernel/cokernel} is $(N/f(M),V/J,\bar c)$ with the quotient maps. Its @{term:def:kernel-cokernel} is
$(\ker f,\ker u,b|_{\ker f})$. These constructions do not make this category abelian: $\mathbf{BilMod}_{\mathbb Z}$ is not additive.
:::

::: {.proof}
Bilinearity makes the form descend to $V/J$ in both arguments. If a form @{term:def:cells/morphism} $(g,v)$ kills $(f,u)$, then $g f=0$ and $v u=0$, and
$v c(fm,n)=c'(gfm,gn)=0$, with the analogous equality in the other argument. Thus both components factor uniquely through the displayed quotients, and the factored maps still preserve the form. This is the @{term:def:kernel-cokernel/cokernel} universal property. The @{term:def:kernel-cokernel} follows because $u b(x,y)=c(fx,fy)=0$ on $\ker f$; every @{term:def:cells/morphism} killed by $(f,u)$ factors through both module @{term:def:kernel-cokernel/kernels}.

For nonadditivity, let $A=(\mathbb Z,0,0)$ and $P=(\mathbb Z^2,0,0)$. Maps from any object to $A$ are arbitrary maps of its module to $\mathbb Z$, so $P=A\times A$. Let $H=(\mathbb Z^2,\mathbb Z,c)$, with $c(x,y)=x_1y_2+x_2y_1$. The two coordinate inclusions $A\to H$ are form @{term:def:cells/morphisms}, but no map $P\to H$ restricts to both: its module map would be identity and its value map zero, contradicting $c(e_1,e_2)=1$. The product with its [canonical]{.other-sense} inclusions is therefore not a @{term:def:preadditive/biproduct}. In particular the @{term:def:kernel-cokernel/cokernel} of $A\to H$, $1\mapsto e_1$, has value module zero, not $\mathbb Z$. Componentwise quotients are valid only when the mixed pairings already lie in $\operatorname{im}u$.
:::

::: {.notation #not:form-diagonal title="Diagonal and switch of a bilinear form" defines="$U$; delta-m|$\Delta_M$; q-b|$q_b$; tau|$\tau$"}
Let $U\colon R\text{-}\mathbf{Mod}\to\mathbf{Set}$ be the forgetful functor and let $M$ be an $R$-module. The natural diagonal @{term:not:form-diagonal/delta-m} of the @{term:def:concrete-category/underlying-sets} is
$$
\Delta_M\colon U(M)\too U(M\tensor_R M),\qquad x\longmapsto x\tensor x.
$$
For a bilinear map $b\colon M\tensor_R M\to W$, define
$$
q_b\definedas U(b)\circ\Delta_M\colon U(M)\too U(W).
$$
The tensor-factor switch is
$$
\tau\colon M\tensor_R M\isoto M\tensor_R M,\qquad x\tensor y\longmapsto y\tensor x.
$$
:::

::: {.definition #def:form-axioms title="Symmetric bilinear forms" defines="symmetric form; symmetric-forms|symmetric forms; symmetric|symmetric; initial-symmetric|Symmetric"}
The form $b$ is @{term:def:form-axioms/symmetric} if $b\circ\tau=b$, with $\tau$ as in @not:form-diagonal.
:::

::: {.definition #def:skew-symmetric-form title="Skew-symmetric bilinear forms" defines="skew-symmetric form; skew-symmetric"}
The form $b$ is @{term:def:skew-symmetric-form/skew-symmetric} if $b\circ\tau=-b$ (@not:form-diagonal).
:::

::: {.definition #def:alternating-form title="Alternating bilinear forms" defines="alternating form; alternating; alternating forms"}
The form $b$ is @{term:def:alternating-form/alternating} if $q_b=0$ (@not:form-diagonal).
:::

::: {.definition #def:even-bilinear-form title="Even bilinear forms" defines="even bilinear form; even|even"}
Let $2W$ be the @{term:def:codomain-of-a-map/image} of multiplication by $2$ on $W$. The form $b$ is @{term:def:even-bilinear-form/even} if $q_b$ (@not:form-diagonal) factors through a quadratic map $\widetilde q_b\in\operatorname{Quad}_{R,2W}(M)$:
$$
q_b=U(2W\injects W)\circ U(\widetilde q_b).
$$
:::

::: {.proposition #prop:form-symmetry-relations title="Relations between alternation, skew-symmetry and evenness"}
Every @{term:def:alternating-form} is @{term:def:skew-symmetric-form/skew-symmetric}. If multiplication by $2$ on $W$ is @{term:def:injective-map/injective}, every @{term:def:skew-symmetric-form} is @{term:def:alternating-form/alternating}. If multiplication by $2$ on $W$ is surjective, every bilinear form is @{term:def:even-bilinear-form/even}.
:::

::: {.proof}
For an @{term:def:alternating-form}, $0=q_b(x+y)-q_b(x)-q_b(y)=b(x,y)+b(y,x)$ by bilinearity. If $b$ is @{term:def:skew-symmetric-form/skew-symmetric}, then $2b(x,x)=0$, hence $b(x,x)=0$ when multiplication by $2$ is @{term:def:injective-map/injective}. If $2W=W$, take $\widetilde q_b=q_b$; the diagonal of a bilinear form is quadratic since $q_b(rx)=r^2q_b(x)$ and its @{term:def:polarization-functors/polarization} is bilinear.
:::

::: {.definition #def:polarization title="Adjoints, radicals, and nondegeneracy" defines="$b^\sharp$; sharp-b|${}^\sharp b$; nondegenerate; perfect; coradicals; radical; coradical; initial-perfect|Perfect"}

For a bilinear module $(M,W,b)$ define
$$
b^\sharp\colon M\too\Hom_R(M,W),
\qquad
{}^\sharp b\colon M\too\Hom_R(M,W)
$$
by
$$
b^\sharp(x)(y)=b(x,y),
\qquad
{}^\sharp b(y)(x)=b(x,y).
$$
Define the left and @{term:def:pairing-adjoints/right-radicals} and @{term:def:polarization/coradicals} (@def:pairing-adjoints) by the @{term:def:exact-pair/exact-sequences}
$$
0\too\radic_{\mathrm L}(M)
\too M
\xrightarrow{b^\sharp}
\Hom_R(M,W)
\too\operatorname{corad}_{\mathrm L}(M)
\too0
$$
and
$$
0\too\radic_{\mathrm R}(M)
\too M
\xrightarrow{{}^\sharp b}
\Hom_R(M,W)
\too\operatorname{corad}_{\mathrm R}(M)
\too0.
$$
The form is @{term:def:polarization/nondegenerate} exactly when
$$
\radic_{\mathrm L}(M)=0=\radic_{\mathrm R}(M).
$$
It is @{term:def:polarization/perfect} exactly when
$$
\radic_{\mathrm L}(M)=\radic_{\mathrm R}(M)
=\operatorname{corad}_{\mathrm L}(M)=\operatorname{corad}_{\mathrm R}(M)=0.
$$

If $b$ is @{term:def:form-axioms/symmetric}, $b^\sharp={}^\sharp b$, so the two @{term:def:exact-pair/exact-sequences} are the same and the common @{term:def:polarization/radical} and @{term:def:polarization/coradical} are written $\radic(M)$ and $\operatorname{corad}(M)$.
If $b$ is @{term:def:skew-symmetric-form/skew-symmetric}, ${}^\sharp b=-b^\sharp$; multiplication by $-1$ on $\Hom_R(M,W)$ induces the unique @{term:def:isomorphism-of-objects/isomorphisms} between the corresponding @{term:def:kernel-cokernel/kernels} and @{term:def:kernel-cokernel/cokernels}.
:::

::: {.definition #def:orthogonal-sum title="Orthogonal sum" defines="orthogonal sum; orthogonal-sums|orthogonal sums; orthogonal; initial-orthogonal|Orthogonal; initial-orthogonal-sum|Orthogonal sum"}

Let $\iota_M\colon M\to M\oplus N$ and $\iota_N\colon N\to M\oplus N$ be the @{term:def:preadditive/biproduct} injections.
The @{term:def:orthogonal-sum} $(M,b_M)\perp(N,b_N)$ is the unique bilinear module $(M\oplus N,b_{M\perp N})$ satisfying
$$
\begin{aligned}
b_{M\perp N}\circ(\iota_M\tensor\iota_M)&=b_M,
&
b_{M\perp N}\circ(\iota_N\tensor\iota_N)&=b_N,\\
b_{M\perp N}\circ(\iota_M\tensor\iota_N)&=0,
&
b_{M\perp N}\circ(\iota_N\tensor\iota_M)&=0.
\end{aligned}
$$
The @{term:def:preadditive/biproduct} coherence @{term:def:cells/morphisms} of $R\text{-}\mathbf{Mod}$ are form-preserving for these forms, giving the @{term:def:braided-symmetric/symmetric-monoidal-category}
$$
\qty{
\mathcal B_{R,W},
\perp,
(0,0),
a^\perp,
\lambda^\perp,
\rho^\perp,
\sigma^\perp
}.
$$
The quadratic form category has the analogous @{term:def:orthogonal-sum}.
:::

## Orthogonality {#sec-orthogonality}

::: {.definition #def:orthogonal-complement title="Left and right orthogonal complements" defines="left orthogonal complement; right orthogonal complement; lambda-iota-l|$\lambda_{\iota}^{\mathrm L}$; lambda-iota-r|$\lambda_{\iota}^{\mathrm R}$; perp-b-t|${}^{\perp_b}T$; t-perp-b|$T^{\perp_b}$; isotropic; orthogonal; orthogonal complement; totally isotropic; initial-orthogonal|Orthogonal; orthogonal complements"}

Let $(M,W,b)$ be a bilinear module and let $\iota\colon T\injects M$ be a monomorphism of $R$-modules.
Define
$$
\lambda_{\iota}^{\mathrm L}\colon
M
\too
\Hom_R(T,W),
\qquad
\lambda_{\iota}^{\mathrm L}(x)(t)
=
b(x,\iota(t)),
$$
and
$$
\lambda_{\iota}^{\mathrm R}\colon
M
\too
\Hom_R(T,W),
\qquad
\lambda_{\iota}^{\mathrm R}(x)(t)
=
b(\iota(t),x).
$$
Define the @{term:def:orthogonal-complement} ${}^{\perp_b}T$, the @{term:def:orthogonal-complement/right-orthogonal-complement} $T^{\perp_b}$, and the corresponding @{term:def:polarization/coradicals} by the @{term:def:exact-complex/exact} sequences in $R\text{-}\mathbf{Mod}$
$$
0
\too
{}^{\perp_b}T
\xrightarrow{\kappa_{\iota}^{\mathrm L}}
M
\xrightarrow{\lambda_{\iota}^{\mathrm L}}
\Hom_R(T,W)
\too\operatorname{corad}_{\mathrm L}(\iota)
\too0
$$
and
$$
0
\too
T^{\perp_b}
\xrightarrow{\kappa_{\iota}^{\mathrm R}}
M
\xrightarrow{\lambda_{\iota}^{\mathrm R}}
\Hom_R(T,W)
\too\operatorname{corad}_{\mathrm R}(\iota)
\too0.
$$
If $b$ is @{term:def:form-axioms/symmetric}, then $\lambda_{\iota}^{\mathrm L}=\lambda_{\iota}^{\mathrm R}$; the universal properties of @{term:def:kernel-cokernel} and @{term:def:kernel-cokernel/cokernel} give unique @{term:def:isomorphism-of-objects/isomorphisms}
$$
{}^{\perp_b}T\isoto T^{\perp_b},
\qquad
\operatorname{corad}_{\mathrm L}(\iota)\isoto\operatorname{corad}_{\mathrm R}(\iota)
$$
commuting with the four structure @{term:def:cells/morphisms} above.

The @{term:def:subobject-relation} $\iota$ is @{term:def:orthogonal-complement/isotropic} when
$$
\iota^*b=0.
$$
Equivalently, there are unique lifts $\ell_{\iota}^{\mathrm L}$ and $\ell_{\iota}^{\mathrm R}$ in the commuting triangles

\begin{tikzcd}
& {}^{\perp_b}T \arrow[d,"\kappa_{\iota}^{\mathrm L}"]
&
& T^{\perp_b} \arrow[d,"\kappa_{\iota}^{\mathrm R}"] \\
T \arrow[ur,dashed,"\ell_{\iota}^{\mathrm L}"] \arrow[r,"\iota"']
& M
&
T \arrow[ur,dashed,"\ell_{\iota}^{\mathrm R}"] \arrow[r,"\iota"']
& M
\end{tikzcd}

so that
$$
\kappa_{\iota}^{\mathrm L}\circ\ell_{\iota}^{\mathrm L}=\iota,
\qquad
\kappa_{\iota}^{\mathrm R}\circ\ell_{\iota}^{\mathrm R}=\iota.
$$

For a @{term:def:form-axioms} the two complements coincide. We call their common submodule the @{term:def:orthogonal-complement/orthogonal-complement} of $T$. Thus $x$ is @{term:def:orthogonal-complement/orthogonal} to $T$ if $b(x,t)=0$ for every $t\in T$.
:::

::: {.proposition #prop:orthogonal-galois-connection title="The orthogonal complement is an antitone Galois connection"}

Let $(M,W,b)$ be a @{term:def:form-axioms/symmetric} bilinear module, and let $\operatorname{Sub}(M)$ be the @{term:def:preorder-category/poset} of @{term:def:subobject-relation/subobjects} of $M$ in $R\text{-}\mathbf{Mod}$ (@def:subobject-relation), with $S\subseteq T$ when $S$ factors through $T$.
For a @{term:def:subobject-relation} $S$ @{term:def:subobject-relation/represented} by $\iota\colon S\injects M$, let $S^\perp$ be the @{term:def:subobject-relation} @{term:def:subobject-relation/represented} by $\kappa_\iota^{\mathrm R}\colon S^{\perp_b}\injects M$ of @def:orthogonal-complement.
Then $S\mapsto S^\perp$ is a well-defined order-reversing map $\operatorname{Sub}(M)\too\operatorname{Sub}(M)$, and for all $S,T\in\operatorname{Sub}(M)$
$$
S\subseteq T^\perp
\quad\Longleftrightarrow\quad
T\subseteq S^\perp .
$$
Thus $(-)^\perp$ is an @{term:def:galois-connection} of $\operatorname{Sub}(M)$ with itself, and
$$
S\subseteq S^{\perp\perp},
\qquad
S^\perp=S^{\perp\perp\perp}
$$
[@Mac98, §IV.5, Thm. 1].
:::

::: {.proof}

In $R\text{-}\mathbf{Mod}$ a @{term:def:subobject-relation} of $M$ is determined by the @{term:def:codomain-of-a-map/image} of any representative, and $S\subseteq T$ holds exactly when the @{term:def:abelian-category/image} of $S$ is contained in the @{term:def:abelian-category/image} of $T$.
By the @{term:def:exact-complex/exact} sequence that defines $S^{\perp_b}$, the @{term:def:abelian-category/image} of $\kappa_\iota^{\mathrm R}$ is
$$
\{x\in M : b(y,x)=0\text{ for all }y\in\iota(S)\},
$$
which depends only on $\iota(S)$, so $S^\perp$ depends only on the @{term:def:subobject-relation} $S$.
If $\iota(S)\subseteq\iota'(T)$, every $x$ @{term:def:orthogonal-complement/orthogonal} to $\iota'(T)$ is @{term:def:orthogonal-complement/orthogonal} to $\iota(S)$, so $T^\perp\subseteq S^\perp$.

Both $S\subseteq T^\perp$ and $T\subseteq S^\perp$ state that $b(y,z)=0$ for all $y$ in the @{term:def:codomain-of-a-map/image} of $T$ and $z$ in the @{term:def:codomain-of-a-map/image} of $S$, the second after the symmetry $b(y,z)=b(z,y)$.
So the two conditions are equivalent.

Regard $(-)^\perp$ as two order-preserving maps $F\colon\operatorname{Sub}(M)\too\operatorname{Sub}(M)^{\mathrm{op}}$ and $G\colon\operatorname{Sub}(M)^{\mathrm{op}}\too\operatorname{Sub}(M)$.
The displayed [equivalence]{.other-sense} states that $FS\supseteq T$ in $\operatorname{Sub}(M)$ if and only if $S\subseteq GT$, so $F$ is @{term:def:adjunction/left-adjoint} to $G$ and the pair is a @{term:def:galois-connection/galois-connection} (see [@Mac98, §IV.5, Thm. 1]).
Taking $T=S^\perp$ gives $S\subseteq S^{\perp\perp}$.
Applying the order-reversing map to $S\subseteq S^{\perp\perp}$ gives $S^{\perp\perp\perp}\subseteq S^\perp$, and $S^\perp\subseteq(S^\perp)^{\perp\perp}$ is the previous inclusion for $S^\perp$.
Hence $S^\perp=S^{\perp\perp\perp}$.
:::

::: {.definition #def:nondegenerate-reduction title="Nondegenerate reduction" defines="$B^{\mathrm{nd}}$; nondegenerate reduction; t-perp|$T^\perp$; nondegenerate reductions"}

Let $B=(M,W,b)$ be a @{term:def:form-axioms/symmetric} bilinear module, and let $\iota\colon\radic(B)\injects M$ be the @{term:def:kernel-cokernel} of $b^\sharp$ (@def:polarization).
The @{term:def:polarization/radical} inclusion defines the @{term:def:cells/morphism}
$$
\rho_B=(\iota,0)\colon(\radic(B),0,0)\too(M,W,b)
$$
in $\mathbf{BilMod}_R$.
Define the @{term:def:nondegenerate-reduction/nondegenerate-reduction} @{term:def:nondegenerate-reduction} by
$$
B^{\mathrm{nd}}
\definedas
\coker_{\mathbf{BilMod}_R}(\rho_B).
$$

If $L$ is @{term:def:form-axioms/symmetric} and @{term:def:polarization/nondegenerate} and
$$
\iota\colon T\injects L
$$
is an @{term:def:orthogonal-complement/isotropic} sublattice over the @{term:def:operation-axioms/commutative} ring $R$, then in lattice-theoretic notation
$$
T^\perp
\definedas
\qty{T^\perp_{\mathbf{BilMod}_R}}^{\mathrm{nd}}.
$$
:::

::: {.proposition #prop:radical-quotient-descent title="Morphisms induced on radical quotients"}

For a @{term:def:form-axioms/symmetric} bilinear module $B=(M,W,b)$, the object $B^{\mathrm{nd}}$ is $(M/\radic(B),W,\bar b)$, where $\bar b([x],[y])=b(x,y)$, and its form is @{term:def:polarization/nondegenerate}.
Let $(f,u)\colon B\to C=(N,V,c)$ be a @{term:def:cells/morphism} of $\mathbf{BilMod}_R$ between @{term:def:form-axioms/symmetric} bilinear modules.
It induces a @{term:def:cells/morphism} $(\bar f,u)\colon B^{\mathrm{nd}}\to C^{\mathrm{nd}}$ commuting with the quotient maps if and only if
$$
f(\radic(B))\subseteq\radic(C).
$$
The induced @{term:def:cells/morphism} is unique, with $\bar f([x])=[f(x)]$.
These induced maps preserve identities and composition; in particular, every @{term:def:isomorphism-of-objects/isomorphism} of @{term:def:form-axioms/symmetric} bilinear modules induces an @{term:def:isomorphism-of-objects/isomorphism} of their @{term:def:nondegenerate-reduction/nondegenerate-reductions}.
:::

::: {.proof}

Symmetry gives $b(\radic(B),M)=0=b(M,\radic(B))$. The @{term:def:kernel-cokernel/cokernel} formula of @prop:bilmod-cokernels therefore leaves the value module $W$ unchanged and gives the asserted quotient form. If $[x]$ lies in its @{term:def:polarization/radical}, then $b(x,y)=0$ for every $y\in M$, so $x\in\radic(B)$ and $[x]=0$.

The universal property of the module quotient gives $\bar f$ exactly under the displayed containment. The equation $c(fx,fy)=u(b(x,y))$ then descends to $\bar c(\bar f[x],\bar f[y])=u(\bar b([x],[y]))$, proving that $(\bar f,u)$ is a form @{term:def:cells/morphism}. Uniqueness gives the assertions about identities and composition. If $(f,u)$ is an @{term:def:isomorphism-of-objects/isomorphism}, then for $x\in\radic(B)$ and $n=f(y)\in N$ one has $c(fx,n)=u(b(x,y))=0$. Applying the same argument to the inverse gives $f(\radic(B))=\radic(C)$, so the two induced maps are inverse.
:::

::: {.example #ex:radical-quotient-not-functor title="A form morphism that does not descend"}

Let $B=(\bZ,\bZ,0)$ and $C=(\bZ^2,\bZ,h)$, where $h((x_1,x_2),(y_1,y_2))=x_1y_2+x_2y_1$.
The map $(f,\id_\bZ)$ with $f(x)=(x,0)$ is a bilinear-module @{term:def:cells/morphism}, since $h(fx,fy)=0$.
But $\radic(B)=\bZ$ and $\radic(C)=0$, whereas $f(\bZ)\ne0$.
Thus this @{term:def:cells/morphism} does not induce a map on @{term:def:polarization/radical} quotients, and the objectwise construction of @def:nondegenerate-reduction does not define an endofunctor on all @{term:def:cells/morphisms} of $\mathbf{BilMod}_R$.
:::

::: {.theorem #thm:orthogonal-decomposition title="Orthogonal decomposition"}

Let $(M,W,b)$ be @{term:def:form-axioms/symmetric} and let
$$
\iota\colon T\injects M
$$
be a bilinear submodule on which the restricted form is @{term:def:polarization/perfect}.
Then the [canonical]{.other-sense} orthogonal-sum @{term:def:cells/morphism}
$$
T\perp T^{\perp_b}
\too
M
$$
is an @{term:def:isomorphism-of-objects/isomorphism}.
:::

::: {.proof}

When $W=R$, $M\cong T\perp T^{\perp_b}$ [@MH73, I §3.1].
For arbitrary $W$ and each $m\in M$, the functional $t\mapsto b(m,\iota(t))$ equals $b(\iota(t_0),\iota(t))$ for a unique $t_0\in T$ by perfectness of $b|_T$, and then $m-\iota(t_0)\in T^{\perp_b}$ by symmetry. The @{term:def:kernel-cokernel} of the sum map is zero because $T\cap T^{\perp_b}$ is the @{term:def:kernel-cokernel} of the @{term:def:polarization/perfect} form $b_T$. Here $T^{\perp_b}$ is the @{term:def:orthogonal-complement/orthogonal-complement} of @def:orthogonal-complement with its restricted form.
:::

## Gram matrices and the determinant {#sec-gram-determinant}

::: {.proposition #prop:gram-matrix-free-module title="Gram matrix"}

Let $M$ be @{term:def:free-module/free} as an $R$-module on $E=\{e_i\}_{i\in I}$, and let $b$ be a bilinear form on $M$ with values in $R$.
The *Gram matrix* of $b$ with respect to $E$ is the family $G_{ij}=b(e_i,e_j)$ indexed by $I\times I$.
If $v=\Sum_i a_i e_i$ and $w=\Sum_j c_j e_j$, then
$$
b(v,w)=\Sum_{i,j\in I} a_i\, G_{ij}\, c_j,
$$
a finite sum by finite support of the coordinates.
Every family $(G_{ij})_{i,j\in I}$ in $R$ arises uniquely in this way.
:::

::: {.proof}

The first claim is bilinearity applied to two finite sums, and the second is that a bilinear form is determined by its values on pairs of @{term:def:based-module} vectors, with the displayed formula reconstructing it.
This is the standard bijection between forms and matrices on a @{term:def:free-module} (see [@MH73, I §2.1]).
:::

::: {.proposition #prop:gram-congruence title="Congruence"}

Let $M$ be @{term:def:free-module/free} with @{term:def:based-module} $e_1,\dots,e_n$ and Gram matrix $G=\qty{b(e_i,e_j)}$ as in @prop:gram-matrix-free-module.
Let $e'_1,\dots,e'_n$ be a second @{term:def:based-module} and let $P$ be the @{term:def:equivalence-of-categories/invertible} matrix whose $j$-th column holds the coordinates of $e'_j$ in the @{term:def:based-module} $e$.
Then the Gram matrix in the @{term:def:based-module} $e'$ is
$$
G'=P^{\mathsf T}GP,
$$
and two Gram matrices present isomorphic forms exactly when they are congruent in this sense [@MH73, I §2.3].
:::

::: {.proof}

The change of coordinates in @prop:generating-frame-matrix-lifts specializes to finite @{term:def:based-module/bases}. If $e'_j=\Sum_iP_{ij}e_i$ then
$$
G'_{ij}=b(e'_i,e'_j)=\Sum_{k,l}P_{ki}\,G_{kl}\,P_{lj}=(P^{\mathsf T}GP)_{ij}
$$
by bilinearity; and conversely an @{term:def:equivalence-of-categories/invertible} $P$ defines a second @{term:def:based-module} $e'$ of the same form, so congruent matrices are the Gram matrices of one form in two @{term:def:based-module/bases} (@prop:gram-matrix-free-module) [@MH73, I §2.3].
:::

::: {.definition #def:cartan-matrix title="The Cartan matrix" defines="Cartan matrix; Cartan integer; d-j|$d_j$; cartan-integers|Cartan integers"}

Let $b$ be a @{term:def:form-axioms/symmetric} bilinear form on $M$ with values in $R$, and let $\alpha_1,\dots,\alpha_\ell$ be an ordered family in $M$ with each $b(\alpha_j,\alpha_j)$ @{term:def:equivalence-of-categories/invertible} in $R$.
The @{term:def:cartan-matrix} of the family is
$$
A_{ij}=\frac{2\,b(\alpha_i,\alpha_j)}{b(\alpha_j,\alpha_j)} ,
$$
normalized by the second [index]{.other-sense}.
For the simple roots of a @{term:def:root-system-base/root-system} these entries are the @{term:def:cartan-matrix/cartan-integers}, as in [@Hum72, §11.1].

Write $G=(b(\alpha_i,\alpha_j))_{i,j}$ for the Gram matrix of the family, obtained by pulling $b$ back to $R^\ell$ along $e_i\mapsto\alpha_i$ as in @prop:gram-matrix-free-module. Then
$$
A=G\cdot\diag\!\qty{\tfrac{2}{G_{jj}}}.
$$
If $2$ is a unit, put $d_j=b(\alpha_j,\alpha_j)/2$; the entries then satisfy
$$
G_{ij}=d_j\,A_{ij}.
$$

Normalizing by the first [index]{.other-sense} instead produces $A^{\mathsf T}$, and when $2$ is a unit the recovery identity is $G_{ij}=d_i(A^{\mathsf T})_{ij}$.

$G$ is @{term:def:form-axioms/symmetric}, while $A$ need not be. A nonsymmetric $A$ cannot be the Gram matrix of a @{term:def:form-axioms}. For $R=\bQ$ and $\ell=2$, take
$$
G=\begin{pmatrix}-2&2\\2&-4\end{pmatrix},
\qquad
d=(-1,-2),
\qquad
A=\begin{pmatrix}2&-1\\-2&2\end{pmatrix}.
$$
Here $d_2A_{12}=(-2)(-1)=2=G_{12}$, whereas $d_1A_{12}=(-1)(-1)=1$, so only the second [index]{.other-sense} recovers $G$ from $A$.
Unequal diagonal weights alone do not force nonsymmetry: $G=\operatorname{diag}(2,4)$ gives $d=(1,2)$ and $A=2I_2$.
:::

::: {.definition #def:determinant-class title="The determinant" defines="$R^{\bullet}$; r-bullet-2|$(R^{\bullet})^{2}$; determinant class"}

Let the underlying @{term:def:free-module} have finite @{term:def:rank-of-free-module/rank}. Write @{term:def:determinant-class} for the @{term:def:group/group} of units of $R$ and $(R^{\bullet})^{2}$ for the subgroup of squares of units.
By @prop:gram-congruence the determinant of a Gram matrix changes by the square of a unit under change of @{term:def:based-module}, so a @{term:def:polarization/perfect} form on a @{term:def:free-module/free} module has a well-defined
$$
\det(b)\in R^{\bullet}/(R^{\bullet})^{2},
$$
and a general form on a @{term:def:free-module} has a well-defined class in the quotient @{term:def:semigroup-monoid/monoid} $R/(R^{\bullet})^{2}$ [@MH73, I §2.5].
Under @{term:def:orthogonal-sum} the @{term:def:rank-of-free-module/rank} adds and the determinant multiplies [@MH73, I §3, display before (3.1)].
:::

::: {.proposition #prop:alternating-gram title="Alternating forms in a basis"}

Let $b$ be @{term:def:skew-symmetric-form/skew-symmetric} on a @{term:def:free-module/free} module with @{term:def:based-module} $e_1,\dots,e_n$.
Then $b$ is @{term:def:alternating-form/alternating} if and only if $b(e_i,e_i)=0$ for every $i$.
:::

::: {.proof}

For $x=\Sum_ix_ie_i$, bilinearity gives
$$
b(x,x)=\Sum_i x_i^{2}\,b(e_i,e_i)+\Sum_{i<j}x_ix_j\qty{b(e_i,e_j)+b(e_j,e_i)},
$$
a finite sum, and skew-symmetry makes $b(e_i,e_j)+b(e_j,e_i)=0$, so
$$
b(x,x)=\Sum_i x_i^{2}\,b(e_i,e_i).
$$
If every $b(e_i,e_i)$ vanishes then $b(x,x)=0$ for every $x$; conversely $b(e_i,e_i)=0$ is the case $x=e_i$.
:::

::: {.example #ex:symmetric-zero-diagonal-not-alternating title="A symmetric form with vanishing diagonal that is not alternating"}

Let $b$ be the @{term:def:form-axioms} on $\bZ^{2}$ with Gram matrix $\qty{\begin{smallmatrix}0&1\\1&0\end{smallmatrix}}$ in the standard @{term:def:based-module} $e_1,e_2$.
Then $b(e_1,e_1)=b(e_2,e_2)=0$, and
$$
b(e_1+e_2,e_1+e_2)=b(e_1,e_1)+2\,b(e_1,e_2)+b(e_2,e_2)=2\neq0,
$$
so $b$ is not @{term:def:alternating-form/alternating}.
The form $b$ is not @{term:def:skew-symmetric-form/skew-symmetric}, because $b(e_2,e_1)=1\neq-1=-b(e_1,e_2)$.
So @prop:alternating-gram fails without its skew-symmetry hypothesis.
:::

## Tensor product and twisting {#sec-form-tensor}

::: {.definition #def:form-tensor title="Tensor product of forms" defines="tensor product of forms; eps--symmetric|$\eps$-symmetric; initial-tensor-product-of-forms|Tensor product of forms"}

Let $b_M$ have value module $W_M$ and $b_N$ have value module $W_N$.
There is exactly one bilinear map
$$
b_M\tensor_R b_N\colon (M\tensor_RN)\times(M\tensor_RN)\too W_M\tensor_RW_N
$$
with
$$
(b_M\tensor_R b_N)(x\tensor_R u,\;y\tensor_R v)=b_M(x,y)\tensor_R b_N(u,v),
$$
induced by the @{term:def:cells/morphism}
$$
M\tensor_RN\tensor_RM\tensor_RN
\too
W_M\tensor_RW_N,
\qquad
x\tensor u\tensor y\tensor v
\longmapsto
b_M(x,y)\tensor b_N(u,v),
$$
after the symmetry @{term:def:isomorphism-of-objects/isomorphism} carrying $(M\tensor_RN)^{\tensor2}$ to $M\tensor_RM\tensor_RN\tensor_RN$ [@MH73, I §5.1].
For $W_M=W_N=R$ the value module is $R$.

Call a form @{term:def:form-tensor/eps--symmetric} when $b(x,y)=\eps\,b(y,x)$, so that $1$-symmetric means @{term:def:form-axioms/symmetric} and $(-1)$-symmetric means @{term:def:skew-symmetric-form/skew-symmetric}.
The tensor product of an $\eps$-symmetric and an $\eps'$-symmetric form is $\eps\eps'$-symmetric [@MH73, I §5.2].
If both forms are @{term:def:polarization/perfect} and both modules are @{term:def:finitely-generated-projective-module}, the tensor product is @{term:def:polarization/perfect} (see [@MH73, I §5.3]).
:::

::: {.proposition #prop:tensor-gram title="Gram matrix and determinant of a tensor product"}

If $M$ and $N$ are @{term:def:free-module/free} of @{term:def:rank-of-free-module/ranks} $m$ and $n$ with Gram matrices $G_M$ and $G_N$, the Gram matrix of $b_M\tensor_R b_N$ in the product @{term:def:based-module} is the Kronecker product $G_M\tensor_R G_N$, and
$$
\det(b_M\tensor_R b_N)=\det(b_M)^{\,n}\det(b_N)^{\,m}.
$$
:::

::: {.proof}

The Gram matrix is the Kronecker product because $(b_M\tensor b_N)(e_i\tensor f_a,e_j\tensor f_b)=b_M(e_i,e_j)b_N(f_a,f_b)$ by @def:form-tensor, and the determinant identity follows from $\det(A\tensor B)=\det(A)^{n}\det(B)^{m}$ [@MH73, I §5.3], which is the multiplicativity of the determinant applied to the factorization $A\tensor B=(A\tensor I_n)(I_m\tensor B)$.
:::

::: {.definition #def:form-twist title="Twisting" defines="twist; b-lambda|$b(\lambda)$; m-lambda|$M(\lambda)$; twists|twists"}

For $\lambda\in R$ the @{term:def:form-twist} $b(\lambda)$ of $(M,b)$ is the form $\lambda b$ on the same module, written $M(\lambda)$.
Its Gram matrix in a @{term:def:based-module} is $\lambda G$, its @{term:def:pairing-adjoints/adjoint} (@def:polarization) maps are $\lambda\,b^{\sharp}$ and $\lambda\,{}^{\sharp}b$, and on a @{term:def:free-module/free} module of @{term:def:rank-of-free-module/rank} $n$
$$
\det\qty{b(\lambda)}=\lambda^{\,n}\det(b).
$$

A @{term:def:cells/morphism} $f$ of @def:form-categories satisfies $f^{*}b_N=b_M$ and hence $f^{*}(\lambda b_N)=\lambda b_M$, so $(-)(\lambda)$ is an endofunctor of $\mathcal B_{R,W}$ which is the identity on underlying maps.
For $\lambda$ a unit it is an @{term:def:isomorphism-of-objects/isomorphism} of categories with inverse $(-)(\lambda^{-1})$, and $(-)(-1)$ is an @{term:def:endomorphism-monoid/involution}.
:::

## Signatures at real places {#sec-signature}

::: {.definition #def:signature title="Signature" defines="signature; sig-v-b|$\operatorname{sig}(V,b)$; r|$r$; set of real places; sigma-infty-r|$\Sigma_\infty(R)$; sig-sigma-m-b|$\operatorname{sig}_\sigma(M,b)$; sig-r-m-b|$\operatorname{sig}_R(M,b)$; signatures|signatures; initial-signature|Signature; initial-signatures|Signatures"}

Let $F$ be an ordered field and let $b$ be a @{term:def:form-axioms/symmetric} bilinear form on a finite-dimensional $F$-vector space $V$.
Define
$$
\operatorname{sig}(V,b)\definedas(p,q,r),
$$
where $p$ and $q$ are the [maximal]{.other-sense} dimensions of positive- and negative-definite subspaces and
$$
r\definedas\dim_F\radic(V).
$$

For a @{term:def:operation-axioms/commutative} ring $R$, define the @{term:def:signature/set-of-real-places}
$$
\Sigma_\infty(R)
\definedas
\Hom_{\mathbf{CRing}}(R,\bR).
$$
Let $b$ be an $R$-valued @{term:def:form-axioms} on an $R$-module $M$ such that $M\tensor_{R,\sigma}\bR$ is finite-dimensional for every $\sigma\in\Sigma_\infty(R)$. For such a $\sigma$, let
$$
\operatorname{sig}_\sigma(M,b)
$$
be the @{term:def:signature} of the scalar extension along $\sigma$ from @def:module-base-change.
The @{term:def:signature} over $R$ is the tuple
$$
\operatorname{sig}_R(M,b)
\definedas
\qty{\operatorname{sig}_\sigma(M,b)}_{\sigma\in\Sigma_\infty(R)}.
$$
For $R=\bZ$ there is one real place and the tuple is identified with its single component.

Each component with @{term:def:polarization/radical} dimension $0$ is written as a pair.
:::

::: {.proposition #prop:perfect-form-real-specializations title="Real specializations of a perfect form"}
Let $M$ be a @{term:def:finitely-generated-projective-module} $R$-module and $b$ a @{term:def:polarization/perfect} @{term:def:form-axioms/symmetric} $R$-valued form on $M$.
Then every component of $\operatorname{sig}_R(M,b)$ has @{term:def:polarization/radical} dimension $0$.
:::

::: {.proof}
By @prop:pairing-duality-base-change, the @{term:def:pairing-adjoints/adjoint} after scalar extension along $\sigma$ is the scalar extension of $b^\sharp$. It remains an @{term:def:isomorphism-of-objects/isomorphism}, so its @{term:def:kernel-cokernel} is zero.
:::

::: {.example #ex:nondegenerate-real-specialization title="An injective adjoint with a degenerate real specialization"}
Take $R=\bR[t]$, $M=R$ and $b(x,y)=txy$.
Both @{term:def:pairing-adjoints/adjoints} are multiplication by $t$, which is @{term:def:injective-map/injective} because $R$ is an integral [domain]{.other-sense}, so $b$ is @{term:def:polarization/nondegenerate}.
For $\sigma\colon R\to\bR$, $p(t)\mapsto p(0)$, the scalar-extended form is zero on the one-dimensional space $M\tensor_{R,\sigma}\bR$.
Hence $\operatorname{sig}_\sigma(M,b)=(0,0,1)$.
:::

::: {.theorem #thm:sylvester title="Sylvester's law of inertia"}

Let $F$ be an ordered field and let $b$ be a @{term:def:polarization/perfect} @{term:def:form-axioms/symmetric} bilinear form on a finite-dimensional $F$-vector space $V$.
Then $V\cong V^{+}\perp V^{-}$ with $b$ @{term:def:definiteness/positive-definite} on $V^{+}$ and @{term:def:definiteness/negative-definite} on $V^{-}$, and the two dimensions depend only on the @{term:def:isomorphism-of-objects/isomorphism} class of $(V,b)$: $\dim V^{+}$ is the greatest dimension of a @{term:def:definiteness/positive-definite} subspace of $V$ [@MH73, III §2.5].
So the @{term:def:signature} of @def:signature is $(\dim V^{+},\dim V^{-},0)$ and $p+q=\dim V$.
For a @{term:def:definiteness} $b$ the same conclusions hold with $r=\dim\radic(V)$ nonzero, and $p+q+r=\dim V$.
:::

::: {.proof}

This is [@MH73, III §2.5].
An ordered field has @{term:def:characteristic-of-field/characteristic} $0$, hence $2$ is a unit and
$$
2\,b(u,v)=b(u+v,u+v)-b(u,u)-b(v,v).
$$
That identity gives a vector of nonzero square and hence, by @thm:orthogonal-decomposition, an @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module}.
Given an @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module}, $V=V^{+}\perp V^{-}$ with the two summands @{term:def:definiteness/definite}, and $\dim V^{+}$ is [maximal]{.other-sense} among @{term:def:definiteness/positive-definite} subspaces because such a subspace meets (@def:replete-full-meet) $V^{-}$ only at $0$.

For @{term:def:definiteness} $b$, let $N$ be a complement of $\radic(V)$.
Every pairing with $\radic(V)$ vanishes, so $V\cong\radic(V)\perp N$; the restriction $b|_N$ is @{term:def:polarization/perfect}, because an element of $N$ pairing to zero with $N$ pairs to zero with all of $V$; and the @{term:def:polarization/perfect} case applied to $N$ gives $V\cong V^{+}\perp V^{-}\perp\radic(V)$ and $p+q+r=\dim V$.
:::

::: {.definition #def:definiteness title="Definiteness" defines="degenerate; positive definite; negative definite; definite; indefinite; hyperbolic form; Lorentzian signature; parabolic form; hyperbolic|hyperbolic; parabolic|parabolic; lorentzian|Lorentzian; initial-positive-definite|Positive definite; initial-indefinite|Indefinite; degenerates; initial-hyperbolic|Hyperbolic; initial-definite|Definite; positive semidefinite"}

Let $b$ be a @{term:def:form-axioms/symmetric} bilinear form of @{term:def:signature} $(p,q,r)$ and set $n=p+q+r$.
Then $b$ is

- @{term:def:definiteness} if $r>0$;

- @{term:def:definiteness/positive-semidefinite} if $q=0$,

- @{term:def:definiteness/positive-definite} if $(p,q,r)=(n,0,0)$, and @{term:def:definiteness/negative-definite} if $(p,q,r)=(0,n,0)$;

- @{term:def:definiteness/definite} if it is @{term:def:definiteness/positive-definite} or @{term:def:definiteness/negative-definite};

- @{term:def:definiteness/indefinite} if $p\geq1$ and $q\geq1$;

- @{term:def:definiteness/hyperbolic}, or of @{term:def:definiteness/lorentzian-signature}, if $n\geq2$ and $(p,q,r)=(1,n-1,0)$;

- @{term:def:definiteness/parabolic} if $n\geq2$ and $(p,q,r)=(0,n-1,1)$.
:::

::: {#conv:negative-definite-root-lattices .convention defines="negative definite root lattice; negative definite root lattices" title="Sign of the root lattices"}
We use @{term:conv:negative-definite-root-lattices/negative-definite-root-lattices} (@def:definiteness) here, so the forms on $A_n$, $D_n$ and $E_n$ are @{term:def:definiteness/negative-definite} and the @{term:def:definiteness/hyperbolic} @{term:def:signature} is $(1,n-1,0)$.
:::

## Isotropy and Witt decomposition {#sec-witt}

::: {.notation #not:rank-one-form title="Rank-one forms" defines="$\langle u\rangle$"}
For a unit $u\in R^\times$, write @{term:not:rank-one-form} for the @{term:def:free-module} of @{term:def:rank-of-free-module/rank} $1$ with @{term:def:based-module} $e$ and bilinear form $b(e,e)=u$.
:::

::: {.proposition #prop:rank-one-isometries title="Isometry of rank-one forms"}
For units $u,u'\in R^\times$, $\langle u\rangle\cong\langle u'\rangle$ if and only if $u'=\alpha^2u$ for some $\alpha\in R^\times$.
:::

::: {.proof}
An @{term:def:isomorphism-of-objects/isomorphism} of the underlying rank-one @{term:def:free-module/free-modules} sends the @{term:def:based-module} of the second to $\alpha e$ in the first for a unit $\alpha$. It @{term:def:form-categories/preserves} the form precisely when $u'=b(\alpha e,\alpha e)=\alpha^2u$.
:::

::: {.definition #def:hyperbolic-plane title="The hyperbolic plane" defines="hyperbolic plane; u|$U$; hyperbolic-planes|hyperbolic planes; hyperbolic"}
The @{term:def:hyperbolic-plane} $U$ over $R$ is the @{term:def:free-module} on $e,f$ with bilinear form
$$
b(e,e)=b(f,f)=0,\qquad b(e,f)=b(f,e)=1.
$$
:::

Its Gram matrix $\qty{\begin{smallmatrix}0&1\\1&0\end{smallmatrix}}$ has determinant $-1$, so the form is @{term:def:polarization/perfect}. It is @{term:def:even-bilinear-form/even}, since $b(xe+yf,xe+yf)=2xy$. Over an ordered field its eigenvalues are $1,-1$, giving @{term:def:signature} $(1,1,0)$.

::: {.definition #def:split-form title="Split forms" defines="split form; split|split"}
A @{term:def:polarization/perfect} @{term:def:form-axioms} $b$ on $M$ is @{term:def:split-form/split} if $M$ has a direct summand $N$ with $N=N^{\perp_b}$ [@MH73, I §6.1].
:::

Over a ring whose @{term:def:finitely-generated-projective-module} modules are @{term:def:free-module/free} and in which $2$ is a unit, a @{term:def:split-form} is an @{term:def:orthogonal-sum} of @{term:def:hyperbolic-plane/hyperbolic-planes} by @thm:metabolic-is-hyperbolic. This applies to a field of @{term:def:characteristic-of-field/characteristic} other than $2$.

::: {.definition #def:witt-index title="Witt index" defines="Witt index; i-v|$i(V)$"}

The @{term:def:witt-index} $i(V)$ of a @{term:def:polarization/perfect} @{term:def:form-axioms} on a finite-dimensional vector space $V$ over a field is the greatest dimension of a totally @{term:def:orthogonal-complement/isotropic} subspace.
It satisfies
$$
0\leq i(V)\leq\tfrac12\dim V,
$$
with $i(V)=0$ exactly when the form is anisotropic and $i(V)=\tfrac12\dim V$ exactly when the form is @{term:def:split-form/split} (see [@MH73, III §1.2]).
:::

::: {.theorem #thm:witt-decomposition title="Witt decomposition"}

Every @{term:def:polarization/perfect} @{term:def:form-axioms} on a finite-dimensional vector space $V$ over a field $F$ decomposes as
$$
V\cong S\perp A
$$
with $S$ @{term:def:split-form/split} and $A$ anisotropic [@MH73, III §1.1], and $A$ is determined up to @{term:def:isomorphism-of-objects/isomorphism} by the @{term:def:witt-class} of $V$ [@MH73, III §1.7].
Here $\dim S=2\,i(V)$ and $\dim A=\dim V-2\,i(V)$.
:::

::: {.proof}

This is [@MH73, III §1.1 and §1.7].

Existence does not need $2$ to be a unit: if $v$ is @{term:def:orthogonal-complement/isotropic} and $b(v,w)=\lambda\neq0$, then $P=\langle v,w\rangle$ has Gram matrix with determinant $-\lambda^2$, nonzero in the field, so $P$ @{term:def:lattice-split/splits} off by @thm:orthogonal-decomposition, and the line $\langle v\rangle$ is a @{term:def:lagrangian/lagrangian} of $P$ because $b(v,\alpha v+\beta w)=\beta\lambda$ vanishes exactly on $\langle v\rangle$ — whatever $b(w,w)$ is.
So the induction produces $S\perp A$ with $A$ anisotropic over any field.

Since $A$ is anisotropic, $i(S\perp A)+i(S)\leq\dim S=2i(S)$ [@MH73, III Lem. 1.3 and the paragraph following its proof].
Every @{term:def:isotropic-subspace/totally-isotropic-subspace} of $S$ is also @{term:def:orthogonal-complement/totally-isotropic} in $S\perp A$, so the reverse inequality gives $i(V)=i(S)$.
The anisotropic representative of a @{term:def:witt-class} is unique up to @{term:def:isomorphism-of-objects/isomorphism} over every field, including @{term:def:characteristic-of-field/characteristic} $2$ [@MH73, III Thm. 1.7].
For $S=0$ and $A=H(F)$ (@def:hyperbolic-form), the standard @{term:def:orthogonal-complement/isotropic} line in $A$ has dimension $1=\tfrac12\dim A$, so $i(S\perp A)=1$ whereas $i(S)=0$.
:::

::: {.example #ex:witt-index-over-Q title="Witt index and signature"}

Over a real @{term:def:closed-subset/closed} field every positive element is a square, so by @thm:sylvester a @{term:def:polarization/perfect} @{term:def:form-axioms} of @{term:def:signature} $(p,q,0)$ is $p\langle1\rangle\perp q\langle-1\rangle$.
Each summand $\langle1\rangle\perp\langle-1\rangle$ is @{term:def:split-form/split} (see [@MH73, I §6.1]), so the @{term:def:witt-index} is $\min(p,q)$.

Over $\bQ$ the @{term:def:witt-index} can be strictly smaller.
The form $x^{2}+y^{2}-3z^{2}$ has @{term:def:signature} $(2,1,0)$, so $\min(p,q)=1$, and it is anisotropic over $\bQ$, so its @{term:def:witt-index} is $0$.
For a @{term:def:saturation/primitive} integral solution of $x^{2}+y^{2}=3z^{2}$, reduction modulo $3$ forces $3\mid x$ and $3\mid y$ because $-1$ is not a square modulo $3$; then $9\mid3z^{2}$ gives $3\mid z$, contradicting primitivity.
:::

::: {#not:signature-pair-and-integer .notation title="The signature as a pair and as an integer" defines="signature at the ordering; signature"}
For a @{term:def:polarization/nondegenerate} @{term:def:form-axioms} over an ordered field $F$, the @{term:def:signature} is the pair $(p,q)$ of @def:signature.
[@MH73, III §2.5] calls the integer $p-q$ the @{term:not:signature-pair-and-integer}. This integer depends only on the @{term:def:witt-class}. It is additive over @{term:def:orthogonal-sum/orthogonal-sums} and multiplicative over tensor products, and so defines a ring homomorphism $W(F)\to\bZ$ [@MH73, III Lem. 2.6].
:::

## Diagonal and polarization {#sec-polarization-functors}

::: {.definition #def:polarization-functors title="Diagonal and polarization functors" defines="$\diag$; diagonal functor; polar|$\operatorname{polar}$; polarization functor; symbil-r-w|$\Symbil_{R,W}$; polarization"}
Diagonal and @{term:def:polarization-functors/polarization} define natural transformations
$$
\diag\colon\Symbil_{R,W}
\Longrightarrow\operatorname{Quad}_{R,W},
\qquad
\operatorname{polar}\colon\operatorname{Quad}_{R,W}
\Longrightarrow\Symbil_{R,W},
$$
with
$$
\diag(b)(x)=b(x,x),
\qquad
\operatorname{polar}(q)(x,y)=q(x+y)-q(x)-q(y).
$$
Here @{term:def:polarization-functors/symbil-r-w} is the $R$-submodule-valued presheaf of @{term:def:form-axioms/symmetric} bilinear forms.
The composites satisfy
$$
\operatorname{polar}(\diag(b))=2b,
\qquad
\diag(\operatorname{polar}(q))=2q.
$$
If $2$ is @{term:def:equivalence-of-categories/invertible} on $W$, division by $2$ gives inverse @{term:def:equivalence-of-objects/equivalences} between @{term:def:form-axioms/symmetric} bilinear forms and quadratic forms.
For a general value module, they define @{term:def:globular-boundary/parallel} functors whose composites are multiplication by $2$.

For discriminant forms, the @{term:def:isomorphism-of-objects/isomorphism}
$$
\bQ/2\bZ\too\bQ/\bZ,
\qquad w\longmapsto w/2,
$$
followed by @{term:def:polarization-functors/polarization} gives the bilinearization functor from $\bQ/2\bZ$-valued quadratic forms to $\bQ/\bZ$-valued @{term:def:form-axioms/symmetric} bilinear forms.
:::
