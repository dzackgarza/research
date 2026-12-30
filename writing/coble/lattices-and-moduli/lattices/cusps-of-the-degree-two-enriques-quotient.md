# The group $\gent$ and the cusps of $\fentwo$ {#sec-gamma-en-two-cusps}

::: {.proposition #prop:sterk-group-identification title="The discriminant image of $\gent$"}

Let $\rho\colon\Orth(\ten)\to\Orth(A_{\ten}, q_{\ten})$ be the @{term:def:discriminant-rep/discriminant-representation} and $K = \ker\rho$.
Identify $\ten = U\oplus U(2)\oplus E_8(2)$ with the @{term:def:lattice/lattice} $L_- = \mathbf H\oplus\mathbf H(2)\oplus E_8(-2)$ of [@Ste91, 1.3] summand by summand, and let $e', f'$ be the @{term:def:isotropic-subspace/isotropic} @{term:def:based-module} of $U(2)$, with $(e', f') = 2$.

1. $\gent$ is the @{term:def:group/group} $\Gamma$ of [@Ste91, §2, Prop. 2.7], and $\gent = \theset{g\in\Orth(\ten) \st \rho(g)\text{ preserves the summands } A_{U(2)} \text{ and } A_{E_8(2)} \text{ of } A_{\ten}}$.
2. $\rho(\gent) = M\definedas\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$, and $\gent = \rho^{-1}(M)$; in particular $K\subseteq\gent$.
3. $\gent$ is a proper subgroup of $\Stab_{\Orth(\ten)}\qty{[(e'+f')/2]}$.
:::

::: {.proof}

(1) The @{term:def:group/group} $\Gamma$ of [@Ste91, Prop. 2.7] is the @{term:def:codomain-of-a-map/image} in $\Orth(L_-)$ of the isometries of the K3 @{term:def:lattice/lattice} that commute with the @{term:def:enriques-surface/enriques-involution} and fix the @{term:def:polarization-vector}, and $\gent$ is the @{term:def:codomain-of-a-map/image} in $\Orth(\ten)$ of the same @{term:def:group/group} (see [@AEGS25 Def. 2.6]).
The description by the two summands is [@Ste91, Prop. 2.7].

(2) Because $U$ is unimodular, $A_{\ten} = A_{U(2)}\perp A_{E_8(2)}$, and an isometry of $q_{\ten}$ @{term:def:group-orbit/preserves} both summands exactly when it is a pair of isometries of the summands.
So (1) says $\gent = \rho^{-1}(M)$.
The @{term:def:lattice/lattice} $\ten$ is @{term:def:even-bilinear-form/even}, @{term:def:definiteness/indefinite} and $2$-elementary, so $\rho$ is surjective (@thm:two-elementary-surjectivity), and $\rho(\gent) = M$.

(3) The three nonzero classes of $A_{U(2)}$ are $[e'/2]$, $[f'/2]$ and $[(e'+f')/2]$, with $q$-values $0$, $0$ and $(e'+f')^2/4 = 1$.
So every element of $\Orth(q_{U(2)})$ fixes $[(e'+f')/2]$, and $\gent$ stabilizes it by (2).
Since $f'\in\ten$, the classes $[(e'+f')/2]$ and $[(e'-f')/2]$ are equal.
The isometry $\psi\in\Orth(L_-)$ of [@Ste91, Rem. 2.8] stabilizes $\tfrac12(e'-f')+L_-$ and is not in $\Gamma$.
:::

::: {.proposition #prop:gamma-en-two-index title="The index of $\gent$"}

With $\rho$, $K$ and $M$ as in @prop:sterk-group-identification,
$$
[\Orth(\ten) : \gent] \;=\; [\Orth(A_{\ten},q_{\ten}) : M] \;=\; 2^7\cdot 17\cdot 31 \;=\; 67\,456 .
$$
:::

::: {.proof}

By @prop:sterk-group-identification, $\gent = \rho^{-1}(M)$ and $\rho$ is surjective, so $\rho$ induces a bijection $\Orth(\ten)/\gent\to\Orth(A_{\ten},q_{\ten})/M$.
Because $U$ is unimodular, $A_{\ten} = A_{E_{10}(2)}$, so $\abs{\Orth(A_{\ten},q_{\ten})} = 2^{21}\cdot3^5\cdot5^2\cdot7\cdot17\cdot31$ by @prop:coble-discriminant-group.
By @prop:gamma-en-two-gluing, $M = \rho(\gent)$ is the $\gamma$-transport of the @{term:def:codomain-of-a-map/image} of $\Stab_{\Orth(\sen)}(h)$ in $\Orth(q_{\sen})$, which has order $\abs{W(E_8)} = 2^{14}\cdot3^5\cdot5^2\cdot7$ by @thm:coble-heegner-finite-orbits(1).
The quotient of the two orders is $2^7\cdot17\cdot31$.
This is the @{term:def:index} computed in [@Ste91, Rem. 2.12].
:::

::: {.proposition #prop:ten-plane-classes title="The two classes of primitive isotropic planes of $\ten$"}

Write $e,f$ for the @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} (@def:based-module) of $U$ and $e',f'$ for that of $U(2)$, with $(e,f) = 1$ and $(e',f') = 2$.
Identify the summand $E_8(2)$ with $E_8 = \theset{y_0\in\ZZ^8\cup(\ZZ^8+s) \st \textstyle\sum_i y_{0,i}\in2\ZZ}$, $s = \tfrac12(1,\dots,1)$ [@CS10, Ch. 4, §8.1], so that $y\leftrightarrow y_0$ and $(y,y') = -2\,y_0\cdot y_0'$.
Let $\alpha\in E_8(2)$ correspond to $2e_1$, and put $z\definedas 2e+2f+\alpha$.
For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} plane $\varPi\subseteq\ten$ let $D(\varPi)\leq A_{\ten}$ be the @{term:def:codomain-of-a-map/image} of $\varPi_\QQ\cap\ten^*$, as in @not:isotropic-reduction-setup.

1. $\varPi_1 = \generators{e,e'}$ and $\varPi_2 = \generators{z,e'}$ are @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} planes.
   Every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} plane $\varPi$ is $\Orth(\ten)$-equivalent to exactly one of them, and to $\varPi_1$ exactly when it contains a vector of @{term:def:lattice-divisibility/divisibility} one.
2. If $\varPi$ contains a vector of @{term:def:lattice-divisibility/divisibility} one, then $D(\varPi)$ has order $2$, its nonzero element is $[v/2]$ for every @{term:def:saturation/primitive} $v\in\varPi$ of @{term:def:lattice-divisibility/divisibility} two, and $\varPi^\perp/\varPi\cong E_8(2)$.
3. If $\varPi$ contains no vector of @{term:def:lattice-divisibility/divisibility} one, then $D(\varPi)$ has order $4$, its three nonzero elements are the classes $[p/2]$ of the @{term:def:saturation/primitive} $p\in\varPi$, and $\varPi^\perp/\varPi\cong D_8^*(2)$, where $D_8^*$ carries the negative of the @{term:def:euclidean-structure/euclidean} form.
:::

::: {.proof}

(1) The vectors $e$, $e'$ and $z$ are @{term:def:isotropic-subspace/isotropic}, since $(2e+2f)^2=8$ and $\alpha^2=-2\cdot4=-8$. The summand $U(2)$ is @{term:def:orthogonal-complement/orthogonal} to $U\perp E_8(2)$, so $(e,e')=(z,e')=0$. These are precisely the orthogonality relations required for the two displayed planes; $(e,z)=2$ is nonzero.
The vector $\alpha/2$ corresponds to $e_1\notin E_8$, so $z$ is @{term:def:saturation/primitive} in $U\oplus E_8(2)$, and $e'$ is @{term:def:saturation/primitive} in $U(2)$; a span of @{term:def:saturation/primitive-vectors} of two @{term:def:orthogonal-sum/orthogonal} summands is @{term:def:saturation/primitive} in their sum, so $\varPi_2$ is @{term:def:saturation/primitive}, and so is $\varPi_1$.
The vector $e$ has @{term:def:lattice-divisibility/divisibility} one.
For a @{term:def:saturation/primitive} $az+be'\in\varPi_2$, the ideal $(az+be',\ten)$ contains $(az+be',f) = 2a$ and $(az+be',f') = 2b$, and it lies in $2\ZZ$ because $(z,\ten)$ and $(e',\ten)$ do; so $az+be'$ has @{term:def:lattice-divisibility/divisibility} two.
By [@Ste91, Prop. 4.6] there are exactly two $\Orth(\ten)$-classes of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes. An independent proof of both rank-one and rank-two transitivity classifications is [@All99, Lemma 1 and Corollary 4]: the intrinsic @{term:def:lattice/lattice} construction identifies the full isometry @{term:def:group/group} of $U\perp U(2)\perp E_8(2)$ with that of the @{term:def:odd-lattice/odd} @{term:def:unimodular/unimodular-lattice} $I_{2,10}$, where Corollary 4 proves that each of the two @{term:def:rank-of-free-module/ranks} has exactly two @{term:def:group-orbit/orbits}. The correspondence on @{term:def:saturation/primitive-sublattices} sends a rational @{term:def:isotropic-subspace/totally-isotropic-subspace} to its @{term:def:saturation/saturated} intersection with the respective @{term:def:lattice/lattice} (after the common scalar rescaling in Lemma 1); it is bijective and equivariant for the identical actions. Thus the @{term:def:group-orbit/orbit} counts apply to $\ten$ itself, not merely to its finite discriminant form. @{term:def:lattice-divisibility/initial-divisibility} is invariant under $\Orth(\ten)$, so $\varPi_1$ and $\varPi_2$ represent the two classes.

(2), (3): the subgroup $D(\varPi)$.
$A_{\ten}$ has @{term:def:exponent-of-abelian-group/exponent} two, so $2\ten^*\subseteq\ten$, and primitivity of $\varPi$ gives $\varPi_\QQ\cap\ten^*\subseteq\tfrac12(\varPi_\QQ\cap\ten) = \tfrac12\varPi$.
A vector $p/2$ with $p\in\varPi$ lies in $\ten^*$ exactly when $(p,\ten)\subseteq 2\ZZ$, and $[p/2] = 0$ exactly when $p\in 2\varPi$.
So $D(\varPi)$ is the @{term:def:codomain-of-a-map/image} of $\theset{p\in\varPi \st (p,\ten)\subseteq 2\ZZ}$ in $\varPi/2\varPi$.
If $\varPi$ contains a vector of @{term:def:lattice-divisibility/divisibility} one, then by (1) it is the @{term:def:codomain-of-a-map/image} of $\varPi_1$ under an isometry, so it has a @{term:def:based-module} $u, v$ with $\operatorname{div}(u) = 1$ and $\operatorname{div}(v) = 2$.
Then $(au+bv,\ten)\subseteq 2\ZZ$ exactly when $a$ is [even]{.other-sense}, so $D(\varPi) = \theset{0,[v/2]}$; a @{term:def:saturation/primitive} $au+bv$ with $a$ [even]{.other-sense} has $b$ [odd]{.other-sense} and the class $[v/2]$.
If $\varPi$ contains no vector of @{term:def:lattice-divisibility/divisibility} one, then every $p\in\varPi$ has $(p,\ten)\subseteq 2\ZZ$, so $D(\varPi) = \varPi/2\varPi$ has order $4$, and its nonzero elements are the classes of the @{term:def:saturation/primitive-vectors}.

(2), (3): the quotients.
An isometry carrying $\varPi$ to $\varPi'$ induces an isometry $\varPi^\perp/\varPi\to\varPi'^\perp/\varPi'$, so by (1) it suffices to compute the quotients for $\varPi_1$ and $\varPi_2$.
Write $x = ae+bf+ce'+df'+y$ with $y\in E_8(2)$.
Then $(x,e) = b$ and $(x,e') = 2d$, so $\varPi_1^\perp = \ZZ e\oplus\ZZ e'\oplus E_8(2)$ and $\varPi_1^\perp/\varPi_1\cong E_8(2)$.

For $\varPi_2$, one has $(y,\alpha) = -4y_{0,1}$, so $x$ is @{term:def:orthogonal-complement/orthogonal} to $e'$ exactly when $d = 0$, and @{term:def:orthogonal-complement/orthogonal} to $z$ exactly when $2a+2b-4y_{0,1} = 0$, that is $a+b = 2y_{0,1}$.
So $\varPi_2^\perp = \ZZ e'\oplus W$ with $W = \theset{ae+bf+y \st a+b = 2y_{0,1}}$, and $z\in W$, so $\varPi_2^\perp/\varPi_2 = W/\ZZ z$.
For $x = ae+bf+y\in W$ put $u\definedas a - y_{0,1}$, so that $a = y_{0,1}+u$ and $b = y_{0,1}-u$, and define the linear map
$$
\pi\colon W\too\QQ^8,\qquad ae+bf+y\longmapsto(u, y_{0,2},\dots,y_{0,8}).
$$
Then $x^2 = 2ab + y^2 = 2(y_{0,1}^2-u^2) - 2\abs{y_0}^2 = -2\abs{\pi(x)}^2$, so $(x,x') = -2\,\pi(x)\cdot\pi(x')$.
If $\pi(x) = 0$, then $y_0 = y_{0,1}e_1\in E_8$ forces $y_{0,1} = 2k$ with $k\in\ZZ$, so $a = b = 2k$, $y = k\alpha$ and $x = kz$; hence $\ker\pi = \ZZ z$.
The @{term:def:codomain-of-a-map/image} of $\pi$ is $\ZZ^8\cup(\ZZ^8+s)$.
It is contained in this set, because $u$ and $y_{0,1}$ are both integers or both in $\ZZ+\tfrac12$.
For $(u,y')\in\ZZ^8\cup(\ZZ^8+s)$ choose $y_{0,1}$ in $\ZZ$ or in $\ZZ+\tfrac12$, matching $u$, with $y_{0,1}+\sum_j y'_j$ [even]{.other-sense}; then $y_0 = (y_{0,1},y')\in E_8$, the numbers $a = y_{0,1}+u$ and $b = y_{0,1}-u$ are integers, and $\pi(ae+bf+y) = (u,y')$.
The set $\ZZ^8\cup(\ZZ^8+s)$ is $D_8^*$ [@CS10, Ch. 4, §7.1], so $\pi$ induces an isometry $\varPi_2^\perp/\varPi_2\cong D_8^*(2)$.

There is also a direct obstruction to a third, trivial-discriminant stratum, independent of the classification in (1). Reduce $N=U\perp U(2)\perp E_8(2)$ modulo $2N$. The @{term:def:alternating-form} induced by its integral pairing is supported entirely on $U/2U$, where it is @{term:def:polarization/nondegenerate} of dimension two. For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} plane $\varPi$, primitivity gives an injection $\varPi/2\varPi\injects N/2N$. Its @{term:def:codomain-of-a-map/image} is @{term:def:isotropic-subspace/isotropic} for the mod-two pairing, so its projection onto $U/2U$ has dimension at most one. Consequently a nonzero class of $\varPi/2\varPi$ has zero $U/2U$-projection. Choose a @{term:def:saturation/primitive} lift $p\in\varPi$ of that nonzero parity class (any nonzero element of $\bF_2^2$ lifts to a @{term:def:saturation/primitive-vector} of $\ZZ^2$). Its $U$-coordinates are [even]{.other-sense}, while all pairings in the other two summands are @{term:def:even-lattice/even}, so $(p,N)\subseteq2\ZZ$ and $p/2\in N^*$. The class $[p/2]\in A_N$ is nonzero: otherwise $p\in2N$, and primitivity of $\varPi$ would give $p\in2\varPi$, contrary to its nonzero parity class. In particular $D(\varPi)$ is never trivial: the zero-dimensional finite discriminant stratum cannot lift to a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane. The other two strata are realized by $\varPi_1$ and $\varPi_2$, and all their finite subgroups are realized by the transitivity and surjectivity arguments of the cusp theorem (2).
:::

::: {.lemma #lem:half-vector-eichler title="Eichler transvections along a vector of divisibility two"}

Let $A = A_{\ten}$ with its @{term:def:discquad} $q$ of @def:discriminant.
Then $q([x/2]) = x^2/4\bmod 2$, so $(A, q)$ is a quadratic space over $\bF_2$, with polar form $\beta_q([x/2],[y/2]) = (x,y)/2\bmod 2$.
Let $d\in A$ be @{term:def:isotropic-subspace/isotropic} and nonzero, and for $c\in d^\perp$ define
$$
T_{d,c}(a)\definedas a+\beta_q(a,d)\,c+\qty{\beta_q(a,c)+q(c)\,\beta_q(a,d)}\,d .
$$
Let $\eta\in\ten$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of @{term:def:lattice-divisibility/divisibility} two with $[\eta/2] = d$.

1. For $w\in\ten^*$ with $(w,\eta) = 0$, the @{term:def:eichler-siegel} $E_{\eta,w}$ of @def:eichler-siegel lies in $\Orth(\ten)$, fixes $\eta$, maps every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} plane that contains $\eta$ onto itself, and satisfies $\rho(E_{\eta,w}) = T_{d,[w]}$.
2. Every $c\in d^\perp$ is $[w]$ for some $w\in\ten^*$ with $(w,\eta) = 0$.
3. $c\mapsto T_{d,c}$ is a homomorphism $d^\perp\to\Orth(A,q)$ with @{term:def:kernel-cokernel} $\generators{d}$; its @{term:def:codomain-of-a-map/image} $U_d$ has order $2^8$.
4. Each $T_{d,c}$ fixes $d$ and acts trivially on $d^\perp/\generators{d}$.
   If $D\ni d$ is an @{term:def:discriminant/isotropic-subgroup}, then $T_{d,c}$ acts trivially on $D^\perp/D$, and trivially on $D$ when $c\in D^\perp$.
:::

::: {.proof}

Squares of vectors of $\ten^* = U\oplus\tfrac12U(2)\oplus\tfrac12E_8(2)$ are integers: $(ae'+bf')^2/4 = ab$, and $y^2/4 = -\abs{y_0}^2/2\in\ZZ$ for $y\in E_8(2)$ in the coordinates of @prop:ten-plane-classes.
For $x/2\in\ten^*$ and $t\in\ten$ one has $(x+2t)^2/4 = x^2/4+(x,t)+t^2$ with $(x,t)+t^2\in2\ZZ$, so $q([x/2]) = x^2/4\bmod 2$ is well defined, and $\beta_q$ is its polar form because $(x+y)^2/4 = x^2/4+y^2/4+(x,y)/2$.

(1) For $x\in\ten$ one has $(\eta,x)\in2\ZZ$ and $2w\in\ten$, so $(\eta,x)w\in\ten$; also $(w,x)\in\ZZ$ and $\tfrac12 w^2(\eta,x)\in\ZZ$.
So the formula of @def:eichler-siegel maps $\ten$ into $\ten$.
$E_{\eta,w}$ is an isometry of $\ten_\QQ$, so $E_{\eta,w}(\ten)$ has the discriminant of $\ten$ and $E_{\eta,w}(\ten) = \ten$.
For $p\perp\eta$ the formula reads $E_{\eta,w}(p) = p-(w,p)\eta$; so $E_{\eta,w}$ fixes $\eta$ and maps a @{term:def:isotropic-subspace/totally-isotropic} plane $\varPi\ni\eta$ into itself, and onto itself because $E_{\eta,w}|_\varPi$ is unipotent.
For the discriminant action let $x'\in\ten^*$ represent $a\in A$.
Then $(\eta,x')\equiv\beta_q(a,d)$, $2(w,x')\equiv\beta_q(a,[w])$ and $w^2\equiv q([w])$ modulo $2$.
The formula gives
$$
E_{\eta,w}(x') = x' + (\eta,x')\,w - \qty{2(w,x')+w^2(\eta,x')}\tfrac{\eta}{2} .
$$
The two coefficients are integers, $2w\in\ten$ and $\eta\in\ten$, so modulo $\ten$ only their residues modulo $2$ matter, and $A$ has [exponent]{.other-sense} two.
So $\rho(E_{\eta,w})(a) = T_{d,[w]}(a)$.

(2) Let $c = [w_0]$ with $w_0\in\ten^*$.
Then $\beta_q(c,d) = (w_0,\eta)\bmod 2 = 0$, so $(w_0,\eta)\in2\ZZ = (\ten,\eta)$, and there is $t\in\ten$ with $(t,\eta) = -(w_0,\eta)$.
Then $w = w_0+t$ has $(w,\eta) = 0$ and $[w] = c$.

(3) Put $b = T_{d,c'}(a)$.
Since $\beta_q(c',d) = \beta_q(d,d) = 0$, one has $\beta_q(b,d) = \beta_q(a,d)$ and $\beta_q(b,c) = \beta_q(a,c)+\beta_q(a,d)\beta_q(c,c')$.
Substituting, and using $q(c+c') = q(c)+q(c')+\beta_q(c,c')$, gives $T_{d,c}T_{d,c'} = T_{d,c+c'}$.
$T_{d,0} = \id$, and $T_{d,d}(a) = a+\beta_q(a,d)d+\beta_q(a,d)d = a$.
Conversely, if $T_{d,c} = \id$, choose $a$ with $\beta_q(a,d) = 1$, which exists because $\beta_q$ is @{term:def:polarization/nondegenerate}; then $c = (\beta_q(a,c)+q(c))d\in\generators{d}$.
By (1) and (2) every $T_{d,c}$ is the @{term:def:codomain-of-a-map/image} of an isometry of $\ten$, so it lies in $\Orth(A,q)$.
$d^\perp$ has order $2^9$, so $U_d$ has order $2^8$.

(4) For $a\in d^\perp$ the formula reads $T_{d,c}(a) = a+\beta_q(a,c)d$, and $T_{d,c}(d) = d$.
If $D\ni d$, then $D^\perp\subseteq d^\perp$, so $T_{d,c}$ acts trivially on $D^\perp/D$.
For $a\in D$ one has $T_{d,c}(a) = a+\beta_q(a,c)d$, which is $a$ when $c\in D^\perp$.
:::

::: {.lemma #lem:ten-base-stabilizers title="The stabilizers of $\ZZ e$, $\ZZ e'$ and $\generators{e,e'}$"}

With the notation of @prop:ten-plane-classes and @lem:half-vector-eichler, put $d_1 = [e'/2]$ and $F_1 = \Stab_{\Orth(A,q)}(d_1)$.
Then $\abs{F_1} = 89\,181\,388\,800$, and
$$
\rho\qty{\Stab_{\Orth(\ten)}(\ZZ e)} = \Orth(A,q),\qquad
\rho\qty{\Stab_{\Orth(\ten)}(\ZZ e')} = \rho\qty{\Stab_{\Orth(\ten)}(\varPi_1)} = F_1 .
$$
:::

::: {.proof}

*The line $\ZZ e$.* The isometries $\id_U\oplus g$ with $g\in\Orth(\sen)$, $\sen = U(2)\oplus E_8(2)$, fix $e$, and they act on $A = A_{\sen}$ through $g$.
$\sen$ is @{term:def:even-lattice/even}, @{term:def:definiteness/indefinite} and $2$-elementary, so $\Orth(\sen)\to\Orth(A,q)$ is surjective (@thm:two-elementary-surjectivity).

*The order of $F_1$.* $A = A_{U(2)}\perp A_{E_8(2)}$ is the @{term:def:group/group} $A^0$ of @lem:coble-discriminant-blocks, and $\Orth(A,q)$ is transitive on its $527$ nonzero @{term:def:discriminant/isotropic} elements (@lem:coble-discriminant-blocks(2)).
So $\abs{F_1} = 2^{21}\cdot3^5\cdot5^2\cdot7\cdot17\cdot31/527 = 89\,181\,388\,800$.

*The line $\ZZ e'$ and the plane $\varPi_1$.*
An isometry that stabilizes $\ZZ e'$ fixes $[\pm e'/2] = d_1$, and an isometry that stabilizes $\varPi_1$ fixes the nonzero element $d_1$ of $D(\varPi_1)$ (@prop:ten-plane-classes(2)).
So both @{term:def:codomain-of-a-map/images} lie in $F_1$.
Let $S_0\leq\Orth(\ten)$ be the @{term:def:group/group} generated by the isometries $\id_{U\oplus U(2)}\oplus w$ with $w\in\Orth(E_8(2)) = W(E_8)$ and the transvections $E_{e',w}$ of @lem:half-vector-eichler(1).
Each generator fixes $e'$ and stabilizes $\varPi_1$, so $\rho(S_0)$ lies in both @{term:def:codomain-of-a-map/images}.

Let $L = \rho\qty{\theset{\id\oplus w \st w\in W(E_8)}}$.
In the coordinates of @prop:ten-plane-classes, $A_{E_8(2)} = \tfrac12E_8(2)/E_8(2)$ is $E_8/2E_8$, and $\id\oplus w$ acts as the identity on $A_{U(2)}$ and as the reduction $\bar w$ of $w$ on $E_8/2E_8$.
By @lem:weyl-E8-mod-two, $w\mapsto\bar w$ has @{term:def:kernel-cokernel} $\theset{\pm\id}$, so $\abs{L} = \abs{W(E_8)}/2 = 348\,364\,800$.

The @{term:def:group/group} $U_{d_1}$ of @lem:half-vector-eichler lies in $\rho(S_0)$ by @lem:half-vector-eichler(1) and (2), and it has order $2^8$.
Since $d_1^\perp = \generators{d_1}\perp A_{E_8(2)}$, the quotient $d_1^\perp/\generators{d_1}$ is $A_{E_8(2)}$, on which $\id\oplus w$ acts by $\bar w$ and $U_{d_1}$ acts trivially (@lem:half-vector-eichler(4)).
So $L\cap U_{d_1} = 1$, and $\rho(S_0)\supseteq L\,U_{d_1}$ has at least $348\,364\,800\cdot 2^8 = 89\,181\,388\,800 = \abs{F_1}$ elements.
Hence $\rho(S_0) = F_1$, and both @{term:def:codomain-of-a-map/images} equal $F_1$.
:::

::: {.lemma #lem:line-stabilizer-image title="The stabilizer of a primitive isotropic line maps onto the stabilizer of its class"}

For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v\in\ten$ let $c(\ZZ v) = [v/\operatorname{div}(v)]\in A_{\ten}$; it does not depend on the sign of $v$, because $A_{\ten}$ has [exponent]{.other-sense} two.
Let $\Gamma\leq\Orth(\ten)$ contain $K$, and put $H = \rho(\Gamma)$.
Then
$$
\rho\qty{\Stab_{\Orth(\ten)}(\ZZ v)} = \Stab_{\Orth(A,q)}\qty{c(\ZZ v)},
\qquad
\rho\qty{\Stab_{\Gamma}(\ZZ v)} = \Stab_{H}\qty{c(\ZZ v)}.
$$
:::

::: {.proof}

For $g\in\Orth(\ten)$ one has $c(g\ZZ v) = \rho(g)\,c(\ZZ v)$, because $g$ [preserves]{.other-sense} @{term:def:lattice-divisibility/divisibility}.
By the rank-one classification of [@Ste91, Prop. 4.5] (also Allcock, Lemma 1 and Corollary 4, with the saturated-subspace correspondence in @prop:ten-plane-classes), there are exactly two @{term:def:group-orbit/orbits} on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines. The lines $\ZZ e$ and $\ZZ e'$ have distinct divisibilities $1$ and $2$, so one can choose $g\in\Orth(\ten)$ with $g\ZZ v_0=\ZZ v$ for $v_0=e$ or $e'$.
Conjugation by $g$ carries $\Stab_{\Orth(\ten)}(\ZZ v_0)$ to $\Stab_{\Orth(\ten)}(\ZZ v)$, and conjugation by $\rho(g)$ carries the @{term:def:group-orbit/stabilizer} of $c(\ZZ v_0)$ to the @{term:def:group-orbit/stabilizer} of $c(\ZZ v)$.
The first equality holds for $v_0$ by @lem:ten-base-stabilizers, because $c(\ZZ e) = 0$ and $c(\ZZ e') = d_1$.

For the second, the inclusion $\subseteq$ is clear.
Let $h\in\Stab_H(c(\ZZ v))$.
By the first equality $h = \rho(s)$ with $s\in\Stab_{\Orth(\ten)}(\ZZ v)$, and $h = \rho(\gamma)$ with $\gamma\in\Gamma$.
Then $s\gamma^{-1}\in K\subseteq\Gamma$, so $s\in\Stab_\Gamma(\ZZ v)$.
:::

::: {.theorem #thm:sterk-line-fibres title="Primitive isotropic lines up to a discriminant preimage"}

Let $\Gamma\leq\Orth(\ten)$ contain $K$, and put $H = \rho(\Gamma)$.
Two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines $\ell,\ell'\subseteq\ten$ are $\Gamma$-equivalent if and only if $c(\ell')\in H\,c(\ell)$.
:::

::: {.proof}

If $\ell' = \gamma\ell$ with $\gamma\in\Gamma$, then $c(\ell') = \rho(\gamma)c(\ell)$.
Conversely let $c(\ell') = h\,c(\ell)$ with $h\in H$.
The class $c(\ell)$ is $0$ exactly when $\operatorname{div}(\ell) = 1$, so $\ell$ and $\ell'$ have the same @{term:def:lattice-divisibility/divisibility}, and the two full line @{term:def:group-orbit/orbits} are distinguished by @{term:def:lattice-divisibility/divisibility}, as proved using the rank-one classification in @lem:line-stabilizer-image. Hence there is $g\in\Orth(\ten)$ with $g\ell=\ell'$.
Then $h^{-1}\rho(g)$ fixes $c(\ell)$, so by @lem:line-stabilizer-image $h^{-1}\rho(g) = \rho(s)$ with $s\in\Stab_{\Orth(\ten)}(\ell)$.
The element $\gamma = gs^{-1}$ carries $\ell$ to $\ell'$ and has $\rho(\gamma) = h$, so $\gamma\in\rho^{-1}(H) = \Gamma$.
:::

## Spinor agreement for the polarization families of $\ten$

::: {.lemma #lem:spinor-orbit-agreement title="When the orbits of a subgroup and of its spinor-positive half agree"}

Let $L$ be a @{term:def:lattice/lattice} for which $\Orth^+(L)$ of @def:lattice-spinor-kernels has @{term:def:index} two in $\Orth(L)$, let $\Gamma\leq\Orth(L)$ satisfy $\Gamma\not\subseteq\Orth^+(L)$, put $\Gamma^+=\Gamma\intersect\Orth^+(L)$, and let $X$ be a $\Gamma$-set.
Then $\Gamma$ and $\Gamma^+$ have the same @{term:def:group-orbit/orbits} on $X$ if and only if $\Stab_\Gamma(x)\not\subseteq\Orth^+(L)$ for every $x\in X$.
:::

::: {.proof}

Since $[\Gamma:\Gamma^+]=2$, the complement $\Gamma\setminus\Gamma^+$ is a coset of $\Gamma^+$, so a product of two elements of $\Gamma\setminus\Gamma^+$ lies in $\Gamma^+$, and a product of one element of each lies in $\Gamma\setminus\Gamma^+$.

Suppose first that $\Stab_\Gamma(x)\subseteq\Orth^+(L)$ for some $x$, and choose $\gamma\in\Gamma\setminus\Gamma^+$.
If $\gamma x=\gamma' x$ with $\gamma'\in\Gamma^+$, then $\gamma'^{-1}\gamma\in\Stab_\Gamma(x)\subseteq\Orth^+(L)$, contradicting $\gamma'^{-1}\gamma\in\Gamma\setminus\Gamma^+$.
Hence $\gamma x$ lies in the $\Gamma$-orbit of $x$ but not in its $\Gamma^+$-orbit, and the @{term:def:group-orbit/orbit} sets differ.

Conversely suppose $\Stab_\Gamma(x)\not\subseteq\Orth^+(L)$ for every $x$, and let $y=\gamma x$ with $\gamma\in\Gamma$.
If $\gamma\in\Gamma^+$ then $y\in\Gamma^+x$.
If not, choose $\tau\in\Stab_\Gamma(x)\setminus\Orth^+(L)$; then $\gamma\tau\in\Gamma^+$ and $\gamma\tau x=\gamma x=y$, so again $y\in\Gamma^+x$.
Every $\Gamma$-orbit is therefore a single $\Gamma^+$-orbit.
:::

::: {.lemma #lem:congruence-two-transitivity title="Level-two transitivity on the three parity classes, and the shear that leaves them"}

Let
$$
A\definedas\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
B\definedas\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad
\mu\definedas\begin{pmatrix}1&0\\1&1\end{pmatrix},
$$
let $\Gamma(2)\definedas\ker\qty(\SL_2(\bZ)\too\SL_2(\bF_2))$ act on $\bZ^2$ and on $\PP^1(\bZ)$, and let $\Lambda\definedas\generators{A,B,-\id}$.
Then $\Lambda\leq\Gamma(2)$, and for a @{term:def:saturation/primitive} $(a,c)\in\bZ^2$:

1. there is $\lambda\in\Lambda$ with $\lambda(a,c)$ equal to $\pm(1,0)$ if $a$ is [odd]{.other-sense} and $c$ [even]{.other-sense}, to $\pm(0,1)$ if $a$ is [even]{.other-sense} and $c$ [odd]{.other-sense}, and to $\pm(1,1)$ if $a$ and $c$ are both [odd]{.other-sense};
2. every element of $\Gamma(2)$ is congruent to the identity modulo $2$ and therefore @{term:def:group-orbit/preserves} the class of a vector modulo $2$ and sign, so the $\Gamma(2)$-orbits on $\PP^1(\bZ)$ are exactly the three classes $[1:0]$, $[0:1]$, $[1:1]$, and each of them is a single $\Lambda$-orbit of @{term:def:saturation/primitive-vectors};
3. $\mu$ is not congruent to the identity modulo $2$; it carries $[1:0]$ to $[1:1]$, and fixes $[0:1]$; and every element of $\generators{\Lambda,\mu}$ @{term:def:group-orbit/preserves} the parity of the first coordinate, so that $\generators{\Lambda,\mu}$ has exactly two @{term:def:group-orbit/orbits} on $\PP^1(\bZ)$, the @{term:def:saturation/primitive} lines $[a:c]$ with $a$ [odd]{.other-sense} and those with $a$ [even]{.other-sense}.

:::

::: {.proof}

*The three moves.*
$A^k$ and $B^k$ lie in $\Lambda$ for every $k\in\bZ$ and act by
$$
A^k\colon(a,c)\mapsto(a+2kc,\,c),\qquad
B^k\colon(a,c)\mapsto(a,\,c+2ka),
$$
while $-\id$ acts by $(a,c)\mapsto(-a,-c)$.
All three carry @{term:def:saturation/primitive-vectors} to @{term:def:saturation/primitive-vectors}, because $\gcd(a+2kc,c)=\gcd(a,c)$ and $\gcd(a,c+2ka)=\gcd(a,c)$; and all three preserve the parity type of the pair, that is each of the three alternatives of item 1.

*[Odd]{.other-sense}–[odd]{.other-sense}.*
Let $a$ and $c$ be [odd]{.other-sense}.
If $\abs a>\abs c$, choose $k$ with $\abs{a+2kc}\leq\abs{c}$ and apply $A^k$; if $\abs c>\abs a$, choose $k$ with $\abs{c+2ka}\leq\abs{a}$ and apply $B^k$.
In either case both entries remain [odd]{.other-sense}, so neither becomes $0$, and the maximum of the absolute values strictly decreases. If the absolute values are equal, the reduction terminates.
Iterating, we reach a pair on which no move reduces the maximum; such a pair has $\abs a=\abs c$, and primitivity forces $\abs a=\abs c=1$.
So the [terminal pair]{.other-sense} is one of $(1,1)$, $(1,-1)$, $(-1,1)$, $(-1,-1)$.
Of these, $(-1,-1)=-\id(1,1)$ and $(-1,1)=-\id(1,-1)$ are reached from $(1,1)$ and $(1,-1)$ by $-\id$, and $B(1,-1)=(1,-1+2)=(1,1)$; so all four lie in the $\Lambda$-orbit of $(1,1)$, and no sign is left unaccounted for.

*[Odd]{.other-sense}–[even]{.other-sense}.*
Let $a$ be [odd]{.other-sense} and $c$ [even]{.other-sense}.
Reducing the larger absolute value by a multiple of twice the smaller keeps $a$ [odd]{.other-sense} and $c$ [even]{.other-sense}, and strictly decreases the maximum until no move reduces it; then either $\abs a=\abs c$, which the parities forbid, or an entry is $0$, which cannot be $a$.
So $c=0$ and $\abs a=1$ by primitivity, the [terminal pair]{.other-sense} is $\pm(1,0)$, and $-\id$ settles the sign.

*[Even]{.other-sense}–[odd]{.other-sense}.*
Symmetrically, a @{term:def:saturation/primitive} pair with $a$ [even]{.other-sense} and $c$ [odd]{.other-sense} is carried to $\pm(0,1)$.

*Item 2.*
Every element of $\Gamma(2)$ is congruent to the identity modulo $2$, hence acts trivially on $\bF_2^2$ and @{term:def:group-orbit/preserves} the class of every vector; and by item 1 each class is a single $\Lambda$-orbit, with $\Lambda\leq\Gamma(2)$.
So no $\Gamma(2)$-orbit is a union of two classes, and the $\Gamma(2)$-orbits on @{term:def:saturation/primitive-vectors} are exactly the three classes.
Passing to lines changes nothing, since $-\id$ acts trivially on $\PP^1(\bZ)$; and the three classes are distinct because they are distinct modulo $2$.

*Item 3.*
$\mu\equiv\begin{pmatrix}1&0\\1&1\end{pmatrix}\not\equiv\id\pmod 2$, and $\mu(a,c)=(a,\,a+c)$.
For $a$ [odd]{.other-sense} the second coordinate changes parity. On integral @{term:def:saturation/primitive} lines $\mu[1:0]=[1:1]$ and $\mu[1:1]=[1:2]$; modulo $2$ these exchange the two odd-first-coordinate classes. For $a$ [even]{.other-sense} the second coordinate keeps its parity, and $\mu$ fixes the representative $[0:1]$.
Hence $\mu$ @{term:def:group-orbit/preserves} the parity of the first coordinate, and so do $A$, $B$ and $-\id$, so every element of $\generators{\Lambda,\mu}$ does.
Within the [odd part]{.other-sense}, $\Lambda$ is transitive on each of the parity classes [represented]{.other-sense} by $[1:0]$ and $[1:1]$ by item 2; the element $\mu$ carries the first representative to the second, so the two classes form one @{term:def:group-orbit/orbit} under the enlarged @{term:def:group/group}. Within the [even part]{.other-sense}, $\Lambda$ is transitive on the class [represented]{.other-sense} by $[0:1]$. The first-coordinate parity is invariant, so these two sets are exactly the @{term:def:group-orbit/orbits}.

:::

::: {.lemma #lem:unipotent-spinor-trivial title="The normalized real spinor norm is trivial on unipotent isometries"}

Let $N$ be a @{term:def:polarization/nondegenerate} @{term:def:lattice/lattice} and $g\in\Orth(N_\bR)$ unipotent. Then $\spinornorm_\bR(g)=1$.
:::

::: {.proof}

Put $V\definedas N\otimes_\bZ\bR$; unipotence says that $n\definedas g-\id$ is @{term:def:nilpotency-index/nilpotent}.
Then
$$
\nu\definedas\log g\definedas\sum_{k\geq1}\frac{(-1)^{k+1}}{k}n^k
$$
is a finite sum, hence a @{term:def:nilpotency-index/nilpotent} endomorphism of $V$ with $\exp(\nu)=g$; both statements are the formal identities for a @{term:def:nilpotency-index/nilpotent} endomorphism evaluated in the finite-dimensional @{term:def:operation-axioms/commutative} algebra $\bR[n]$.

*All real powers of $g$ are isometries.*
Put $g^t\definedas\exp(t\nu)=\sum_{k\geq0}t^k\nu^k/k!$, again a finite sum.
For integral $t$ this is the $t$-th power of $g$ and hence an isometry, so for fixed $x,y\in V$ the function $t\mapsto\beta(g^tx,g^ty)-\beta(x,y)$ is a polynomial in $t$ vanishing on $\bZ$, hence identically zero.
Thus $g^t\in\Orth(V)$ for every real $t$; and $g^sg^t$ and $g^{s+t}$ agree for integral $s,t$, so their difference, again a polynomial in $(s,t)$, vanishes identically.
Hence $t\mapsto g^t$ is a homomorphism $(\bR,+)\to\Orth(V)$ carrying $1$ to $g$.

*Conclusion.*
The composite $\chi\colon t\mapsto\spinornorm_\bR(g^t)$ is a homomorphism from $(\bR,+)$ into $\bR^\times/(\bR^\times)^2$, a @{term:def:group/group} of @{term:def:exponent-of-abelian-group/exponent} two, and $t=2\cdot(t/2)$ gives $\chi(t)=\chi(t/2)^2=1$.
Therefore $\spinornorm_\bR(g)=\chi(1)=1$.
:::

::: {.lemma #lem:enriques-level-two-transvections title="The level-two transvections of $\ten$: images, plane actions and spinor signs"}

Let $N=\ten=U\oplus U(2)\oplus E_8(2)$, with $e,f$ the @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} of $U$, $e',f'$ that of $U(2)$, and $r_1,r_2$ two @{term:def:orthogonal-complement/orthogonal} roots of the summand $E_8(2)$ — the roots corresponding to $e_1-e_2$ and $e_1+e_2$ in the coordinates of @prop:ten-plane-classes; the summand is @{term:def:definiteness/negative-definite}, so its @{term:not:lattice-basic-invariants/norms} lie in $4\bZ$ and its inner products in $2\bZ$.
Put $\alpha\definedas r_1+r_2$ and $z\definedas 2e+2f+\alpha$.
Then $\alpha^2=-8$, the vector $z$ is @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} of @{term:def:lattice-divisibility/divisibility} $2$, and $\beta(x,\alpha)\in2\bZ$ for every $x\in N$.

Write $E_{a,w}$ in the notation of @def:eichler-siegel — $a$ the @{term:def:isotropic-subspace/isotropic-vector}, $w$ the vector @{term:def:orthogonal-complement/orthogonal} to it — so that
$$
E_{a,w}(x)=x+\beta(x,a)w-\beta(x,w)a
$$
when $w$ is @{term:def:isotropic-subspace/isotropic} as well, and put
$$
\sigma_U\definedas-\id_U\oplus\id\oplus\id,\qquad
\tau_0\definedas\id\oplus(-\id_{U(2)})\oplus\id,\qquad
E_1\definedas E_{f,e'},\qquad
E_2\definedas E_{f',e},\qquad
E_3\definedas E_{f',z}.
$$
Then:

1. These five are integral isometries of $N$, with the @{term:def:codomain-of-a-map/images}
$$
\begin{aligned}
E_1&\colon e\mapsto e+e',\quad e'\mapsto e',\quad f\mapsto f,\quad f'\mapsto f'-2f,\\
E_2&\colon e\mapsto e,\quad e'\mapsto e'+2e,\quad f\mapsto f-f',\quad f'\mapsto f',\\
E_3&\colon e\mapsto e-2f',\quad f\mapsto f-2f',\quad e'\mapsto e'+2z,\quad f'\mapsto f',\quad x\mapsto x-\beta(x,\alpha)f',
\end{aligned}
$$
the last line for $x$ in the summand $E_8(2)$, on which $E_1$ and $E_2$ act identically; and the inverses
$$
E_1^{-1}=E_{f,-e'},\qquad E_2^{-1}=E_{f',-e},\qquad E_3^{-1}=E_{f',-z}
$$
are again integral isometries.
2. All five lie in $\widetilde\Orth(N)=\ker\rho$.
3. $\spinornorm_\bR(\sigma_U)=\spinornorm_\bR(\tau_0)=-1$, and $\spinornorm_\bR(E_1)=\spinornorm_\bR(E_2)=\spinornorm_\bR(E_3)=1$.
4. $E_1$, $E_1^2$ and $E_2$ stabilize $P_1=\generators{e,e'}$; $E_1$ and $E_3$ stabilize $P_2=\generators{z,e'}$; $\sigma_U$ stabilizes $P_1$; $\tau_0$ stabilizes both. For a @{term:def:saturation/primitive} $v=ae+ce'$ of $P_1$ the @{term:def:lattice-divisibility/divisibility} is $\gcd(a,2c)$, and every @{term:def:saturation/primitive-vector} of $P_2$ has @{term:def:lattice-divisibility/divisibility} $2$.

:::

::: {.proof}

*The vector $z$.*
$r_1^2=r_2^2=-4$ and $\beta(r_1,r_2)=0$, so $\alpha^2=-8$.
Since $(2e+2f)^2=4\beta(e,f)+4\beta(f,e)=8$, we get $z^2=8-8=0$.
The pairings of $z$ are $\beta(z,e)=\beta(z,f)=2$, $\beta(z,e')=\beta(z,f')=0$ and $\beta(z,x)=\beta(\alpha,x)\in2\bZ$ for $x$ in the summand $E_8(2)$, whose bilinear form takes its values in $2\bZ$; so $(\ten,z)=2\bZ$.
If $z=my$ with $y\in N$ and $m\geq2$, comparing the $U$-components gives $m\mid2$, so $m=2$ and $\alpha/2\in E_8(2)$; but $\alpha^2/4=-2$ while every @{term:not:lattice-basic-invariants} of that summand lies in $4\bZ$.
Hence $z$ is @{term:def:saturation/primitive}.
Finally $\beta(x,\alpha)=0$ for $x\in U\perp U(2)$, and $\beta(x,\alpha)\in2\bZ$ for $x\in E_8(2)$.

Integrality and the @{term:def:codomain-of-a-map/images}.
Each of the pairs $(a,w)=(f,e')$, $(f',e)$, $(f',z)$ consists of @{term:def:isotropic-subspace/isotropic-vectors} with $\beta(a,w)=0$, so @def:eichler-siegel applies with the simplified formula displayed above.
Substituting the @{term:def:based-module} vectors, using $\beta(e,f)=1$, $\beta(e',f')=2$ and $\beta(e,e')=\beta(e,f')=\beta(e',f)=\beta(f,f')=0$:
$$
E_1\colon e\mapsto e+\beta(e,f)e'=e+e',\quad e'\mapsto e',\quad f\mapsto f,\quad f'\mapsto f'+\beta(f',f)e'-\beta(f',e')f=f'-2f,
$$
$$
E_2\colon e\mapsto e,\quad e'\mapsto e'+2e,\quad f\mapsto f+\beta(f,f')e-\beta(f,e)f'=f-f',\quad f'\mapsto f',
$$
$$
E_3\colon e\mapsto e-\beta(e,z)f'=e-2f',\quad f\mapsto f-2f',\quad e'\mapsto e'+2z,\quad f'\mapsto f',\quad x\mapsto x-\beta(x,\alpha)f'.
$$
Every @{term:def:codomain-of-a-map/image} is an integral vector, and the @{term:def:based-module} vectors have integral @{term:def:codomain-of-a-map/images}, so each $E_i$ is an integral isometry of $N$; the three displayed inverses are integral by the same computation, and $E_{a,w}E_{a,-w}=\id$ because the two shears cancel.
$\sigma_U$ and $\tau_0$ are evidently integral isometries.

The @{term:def:discriminant-rep/discriminant-kernel}, on a full generating set.
$U$ is unimodular, $E_8$ is unimodular, so
$$
N^\#=U\oplus\tfrac12U(2)\oplus\tfrac12E_8(2),\qquad A_\ten=N^\#/N ,
$$
and $A_\ten$ is generated by the classes of $e'/2$, $f'/2$ and $x/2$ for $x$ in a $\bZ$-basis of $E_8(2)$.
Each $E_i$ @{term:def:group-orbit/preserves} $N$ and hence $N^\#$, since an isometry carries $\theset{y\in N_\QQ \st \beta(y,N)\subseteq\bZ}$ to itself; so its action on $A_\ten$ is read off on that generating set:
$$
\begin{array}{c|ccc}
 & e'/2 & f'/2 & x/2\\ \hline
E_1 & e'/2 & f'/2-f & x/2\\
E_2 & e'/2+e & f'/2 & x/2\\
E_3 & e'/2+z & f'/2 & x/2-\tfrac12\beta(x,\alpha)f'
\end{array}
$$
Every entry differs from the class in the left column by an element of $N$: $f$ and $z$ lie in $N$, and $\tfrac12\beta(x,\alpha)\in\bZ$ because the bilinear form of the summand $E_8(2)$ takes its values in $2\bZ$.
So all three act trivially on $A_\ten$, that is, lie in $\ker\rho$.
$\sigma_U$ and $\tau_0$ act by $-\id$ on one summand and identically on the others, and $-\id$ is the identity on a @{term:def:group/group} annihilated by $2$; so they lie in $\ker\rho$ as well.

*Spinor signs.*
For $t\in\bR$ put
$$
\sigma^{(1)}_t(x)=x+t\qty[\beta(x,f)e'-\beta(x,e')f],\quad
\sigma^{(2)}_t(x)=x+t\qty[\beta(x,f')e-\beta(x,e)f'],\quad
\sigma^{(3)}_t(x)=x+t\qty[\beta(x,f')z-\beta(x,z)f'],
$$
each of the form $x\mapsto x+t\qty[\beta(x,a)w-\beta(x,w)a]$ with $a,w$ @{term:def:isotropic-subspace/isotropic} and $\beta(a,w)=0$.
The coefficient of $t$ in $\beta(\sigma_tx,\sigma_ty)$ is
$\beta(x,a)\beta(w,y)-\beta(x,w)\beta(a,y)+\beta(y,a)\beta(x,w)-\beta(y,w)\beta(x,a)$, which vanishes by cancellation, and the coefficient of $t^2$ is
$\beta(x,a)\beta(y,a)\beta(w,w)-\beta(x,a)\beta(y,w)\beta(w,a)-\beta(x,w)\beta(y,a)\beta(a,w)+\beta(x,w)\beta(y,w)\beta(a,a)$, which vanishes because $a$ and $w$ are @{term:def:isotropic-subspace/isotropic} and @{term:def:orthogonal-complement/orthogonal}.
So $\sigma^{(i)}_t\in\Orth(N_\bR)$ for every $t$, and $\sigma^{(i)}_s\sigma^{(i)}_t=\sigma^{(i)}_{s+t}$ because $\sigma^{(i)}_t$ fixes both $a$ and $w$ and @{term:def:group-orbit/preserves} the two pairings $\beta(\cdot,a)$, $\beta(\cdot,w)$.
Thus $\sigma^{(i)}_1=E_i$ lies in a one-parameter subgroup of $\Orth(N_\bR)$, and $t\mapsto\spinornorm_\bR(\sigma^{(i)}_t)$ is a homomorphism from $(\bR,+)$ to a @{term:def:group/group} of @{term:def:exponent-of-abelian-group/exponent} two, hence trivial; so $\spinornorm_\bR(E_i)=1$, which is also the statement of @lem:unipotent-spinor-trivial.
For the two sign changes, @lem:minus-identity-spinor-norm gives $\spinornorm_\bR(-\id_U)=[(-1)^1]$ and $\spinornorm_\bR(-\id_{U(2)})=[(-1)^1]$, the summands having @{term:def:maximal-positive-definite-subspace/positive-index} one, and the spinor @{term:def:spinor-norm/norm} of an @{term:def:orthogonal-sum} is the product of the spinor @{term:def:spinor-norm/norms} of its summands, since a @{term:def:reflection-in-a-vector/reflection} of a summand is the corresponding @{term:def:reflection-in-a-vector/reflection} of the sum; so both have spinor @{term:def:spinor-norm/norm} $-1$.

*The planes.*
From the displayed @{term:def:codomain-of-a-map/images}: $E_1(e)=e+e'$ and $E_1(e')=e'$ give $E_1^2(e)=e+2e'$, and $E_2(e')=e'+2e$; all three stabilize $P_1$.
Next $E_1(z)=z+\beta(z,f)e'=z+2e'$ and $E_1(e')=e'$, so $E_1$ stabilizes $P_2$, and $E_3(z)=z$, $E_3(e')=e'+2z$ do the same.
The @{term:def:lattice-divisibility/divisibility} of $v=ae+ce'\in P_1$ is read off from $\beta(v,f)=a$, $\beta(v,f')=2c$ and the vanishing of the other pairings, so it is $\gcd(a,2c)$; and for $v=az+be'$ of $P_2$ the values are $\beta(v,e)=\beta(v,f)=2a$, $\beta(v,f')=2b$, $\beta(v,e')=0$ and $\beta(v,x)=a\beta(\alpha,x)\in2\bZ$, so the @{term:def:lattice-divisibility/divisibility} is $2$ because $\gcd(a,b)=1$.

:::

::: {.theorem #thm:enriques-flag-witnesses title="Flag stabilizers of $\ten$: every primitive line in either plane class has a spinor-negative level-two stabilizer"}

Let $N=\ten=U\oplus U(2)\oplus E_8(2)$, and let $\Gamma\leq\Orth(N)$ contain $\ker\rho$.
With $\sigma_U$, $\tau_0$, $E_1$, $E_2$, $E_3$ as in @lem:enriques-level-two-transvections, put
$$
P_1\definedas\generators{e,e'},\qquad P_2\definedas\generators{z,e'},\qquad \theta\definedas E_1\tau_0 .
$$
The two planes represent the two $\Orth(N)$-classes of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes ([@Ste91, 4.6]), and in the coordinates $[a:c]$ of $\ZZ(ae+ce')$ and of $\ZZ(az+ce')$ the elements act by
$$
\begin{array}{ll}
\sigma_U|_{P_1}\colon[a:c]\mapsto[a:-c],&\qquad \tau_0|_{P_2}\colon[a:c]\mapsto[a:-c],\\[2pt]
E_1|_{P_1}\colon[a:c]\mapsto[a:a+c],&\qquad E_2|_{P_1}\colon[a:c]\mapsto[a+2c:c],\\[2pt]
E_1|_{P_2}\colon[a:c]\mapsto[a:c+2a],&\qquad E_3|_{P_2}\colon[a:c]\mapsto[a+2c:c],
\end{array}
$$
while $E_1^2$ acts on $P_1$ by $[a:c]\mapsto[a:2a+c]$. Then:

1. $\theta$ stabilizes $P_2$, lies in $\ker\rho$, and fixes the *vector* $z+e'$; its spinor @{term:def:spinor-norm/norm} is $-1$.
2. For every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell\subset P_1$ there is $k\in\ker\rho\cap\Gamma$ with $\spinornorm_\bR(k)=-1$, $k(P_1)=P_1$ and $k(\ell)=\ell$.
3. For every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell\subset P_2$ there is such a $k$.
4. For every flag $\ell\subset P$, with $\ell$ a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line in a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane, there is such a $k$ with $k(\ell)=\ell$ and $k(P)=P$.

:::

::: {.proof}

*The witnesses at the [base]{.other-sense} lines.*
$\sigma_U$ negates $e$ and fixes $e'$, so it fixes $\ZZ e$ and stabilizes $P_1$; $\tau_0$ fixes $e$, negates $e'$ and fixes $z$, so it fixes $\ZZ e'$, $\ZZ z$ and stabilizes both $P_1$ and $P_2$.
For the product, $\tau_0(z+e')=z-e'$ and $E_1(z-e')=(z+2e')-e'=z+e'$, using $E_1(z)=z+2e'$ and $E_1(e')=e'$; so $\theta$ fixes the vector $z+e'$, and both factors stabilizing $P_2$, it stabilizes $P_2$.
By @lem:enriques-level-two-transvections all of these lie in $\ker\rho$, and $\spinornorm_\bR(\sigma_U)=\spinornorm_\bR(\tau_0)=-1$ while $\spinornorm_\bR(E_1)=1$, so $\spinornorm_\bR(\theta)=-1$.
A conjugate $gkg^{-1}$ of a witness has $\spinornorm_\bR(gkg^{-1})=\spinornorm_\bR(k)$ and lies in $\ker\rho$, which is normal in $\Orth(N)$.

*The lines of $P_1$.*
The subgroup generated by $E_1$ and $E_2$ stabilizes $P_1$ and acts on it by the shears
$$
E_1\mapsto\mu=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad E_1^2\mapsto\mu^2=B=\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad E_2\mapsto A=\begin{pmatrix}1&2\\0&1\end{pmatrix},
$$
and $-\id_N\in\ker\rho$ acts by $-I$.
By part 3 of @lem:congruence-two-transitivity the @{term:def:group/group} generated by these matrices is transitive on the @{term:def:saturation/primitive} lines of $P_1$ with first coordinate [odd]{.other-sense}, and on those with first coordinate [even]{.other-sense}; and those two sets are exactly the two @{term:def:lattice-divisibility/divisibility} classes of $P_1$ computed in @lem:enriques-level-two-transvections.
So a @{term:def:saturation/primitive} line $\ell\subset P_1$ of @{term:def:lattice-divisibility/divisibility} one is $g\ZZ e$ for some $g\in\generators{E_1,E_2}$, and $g\sigma_Ug^{-1}$ is a witness for it; a line of @{term:def:lattice-divisibility/divisibility} two is $g\ZZ e'$ for some such $g$, and $g\tau_0g^{-1}$ is a witness.

*The lines of $P_2$.*
The subgroup generated by $E_1$ and $E_3$, together with $-\id_N$, stabilizes $P_2$ and acts on it by
$$
E_1\mapsto B=\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad E_3\mapsto A=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad -\id_N\mapsto-I .
$$
By parts 1 and 2 of @lem:congruence-two-transitivity this @{term:def:group/group} @{term:def:group-orbit/preserves} the class modulo $2$ of a @{term:def:saturation/primitive-vector} of $P_2$ and is transitive on the @{term:def:saturation/primitive-vectors} of each of the three classes.
The [base]{.other-sense} lines are $\ZZ z$ and $\ZZ e'$, both fixed by $\tau_0$, and $\ZZ(z+e')$, fixed by $\theta$; the three have pairwise distinct classes, since $z\equiv(1,0)$, $e'\equiv(0,1)$ and $z+e'\equiv(1,1)$ modulo $2$.
So every @{term:def:saturation/primitive} line of $P_2$ is the @{term:def:codomain-of-a-map/image} of one of these three under an element of the @{term:def:group/group}, and the corresponding conjugate is a witness for it.

*Every flag.*
Let $\ell\subset P$ be a flag.
By [@Ste91, 4.6] there are exactly two $\Orth(N)$-classes of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes, [represented]{.other-sense} by $P_1$ and $P_2$ (@prop:ten-plane-classes(1)), so there is $g\in\Orth(N)$ with $gP_1=P$ or with $gP_2=P$.
Then $g^{-1}\ell$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of that representative plane, hence has a witness $k$ by the two paragraphs above, and $gkg^{-1}\in\ker\rho$ has spinor @{term:def:spinor-norm/norm} $-1$ and fixes $P$ and $\ell$.
Since every witness lies in $\ker\rho\subseteq\Gamma$, the @{term:def:group-orbit/stabilizer} inside $\Gamma$ of each of these objects meets $\Gamma\setminus\Orth^+(N)$.

:::

::: {.theorem #thm:enriques-spinor-orbit-agreement title="Spinor agreement for every polarization family of $\ten$: isotropic lines, isotropic planes and flags"}

Let $N=\ten=U\oplus U(2)\oplus E_8(2)$ with @{term:def:signature} $(2,10)$, let $\rho$ be its @{term:def:discriminant-rep/quadratic-discriminant-representation} and $\widetilde\Orth(N)=\ker\rho$ its @{term:def:discriminant-rep/discriminant-kernel}, and let $\Gamma\leq\Orth(N)$ be a subgroup with $\widetilde\Orth(N)\subseteq\Gamma$.
Every preimage $\rho^{-1}(M)$ with $M\leq\Orth(A_\ten,q_\ten)$ is of this form.
Put $\Gamma^+=\Gamma\intersect\Orth^+(N)$.
Then $\Gamma$ and $\Gamma^+$ have the same @{term:def:group-orbit/orbits} on

1. the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $N$;
2. the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes of $N$;
3. the flags $\ell\subset P$ consisting of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line contained in a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane.

For the lines the same holds for @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}: $-\id_N$ lies in $\ker\rho$ and in $\Orth^+(N)$, being level two because $A_\ten$ is annihilated by $2$ and spinor-positive by @lem:minus-identity-spinor-norm at @{term:def:maximal-positive-definite-subspace/positive-index} two, so $-\id_N\in\Gamma\intersect\Gamma^+$ and the two generators of a line lie in one @{term:def:group-orbit/orbit} of both @{term:def:group/groups}.
:::

::: {.proof}

*Notation.*
Write $e,f$ for the @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} of the summand $U$, $e',f'$ for that of $U(2)$, and $r_1,r_2$ for two @{term:def:orthogonal-complement/orthogonal} roots of the summand $E_8(2)$ — the roots corresponding to $e_1-e_2$ and $e_1+e_2$ in the coordinates of @prop:ten-plane-classes, of square $-4$ — with $\alpha\definedas r_1+r_2$ and $z\definedas 2e+2f+\alpha$.
Put
$$
\tau\definedas\id_U\oplus(-\id_{U(2)})\oplus\id_{E_8(2)} ,
$$
the $\tau_0$ of @lem:enriques-level-two-transvections.
By @lem:enriques-level-two-transvections, $\alpha^2=-8$, $z$ is @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} of @{term:def:lattice-divisibility/divisibility} two, and
$$
\sigma_U\definedas-\id_U\oplus\id\oplus\id,\qquad E_1\definedas E_{f,e'},\qquad E_2\definedas E_{f',e},\qquad E_3\definedas E_{f',z}
$$
are integral isometries of $N$ lying in $\ker\rho$; together with $\tau$ they satisfy $\spinornorm_\bR(\sigma_U)=\spinornorm_\bR(\tau)=-1$ and $\spinornorm_\bR(E_i)=1$.
In particular $\Gamma$ is not contained in $\Orth^+(N)$, since $\sigma_U\in\ker\rho\subseteq\Gamma$ and $\sigma_U\notin\Orth^+(N)$.

*The objects the two witnesses stabilize.*
$\tau(e)=e$, $\tau(e')=-e'$ and $\tau(z)=z$; so $\tau$ fixes the lines $\ZZ e$, $\ZZ e'$, $\ZZ z$ and stabilizes the two planes
$$
P_1\definedas\generators{e,e'},\qquad P_2\definedas\generators{z,e'}
$$
setwise.
Likewise $\sigma_U(e)=-e$ and $\sigma_U(e')=e'$, so $\sigma_U$ fixes $\ZZ e$ and stabilizes $P_1$.

*Transport.*
$\ker\rho$ is normal in $\Orth(N)$, being the @{term:def:kernel-cokernel} of a homomorphism, and $\spinornorm_\bR(gkg^{-1})=\spinornorm_\bR(g)\spinornorm_\bR(k)\spinornorm_\bR(g)^{-1}=\spinornorm_\bR(k)$.
So for $g\in\Orth(N)$ the conjugate $gkg^{-1}$ of a witness $k$ is again a witness, and it stabilizes the objects $k$ stabilizes, transported by $g$; it lies in $\Gamma$ because $\ker\rho\subseteq\Gamma$.

The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines.
By [@Ste91, 4.5] the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $L_-\cong\ten$ form exactly two $\Orth$-orbits, [represented]{.other-sense} by $e$ on the vectors of @{term:def:lattice-divisibility/divisibility} one and by $e'$ on those of @{term:def:lattice-divisibility/divisibility} two, and $-\id_N$ carries $v$ to $-v$; so the same holds for @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} *lines*.
Let $\ell$ be such a line.
If $\operatorname{div}(\ell)=1$, choose $g\in\Orth(N)$ with $g\ZZ e=\ell$ and put $k\definedas g\sigma_Ug^{-1}$; if $\operatorname{div}(\ell)=2$, choose $g$ with $g\ZZ e'=\ell$ and put $k\definedas g\tau g^{-1}$.
In both cases $k\in\ker\rho\setminus\Orth^+(N)$, $k\ell=\ell$, and $k\in\Gamma$.

The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes.
By @prop:ten-plane-classes(1), $P_1 = \varPi_1$ and $P_2 = \varPi_2$ represent the two $\Orth(N)$-classes of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} planes.
For a plane $P$ choose $g$ with $gP_1=P$ or with $gP_2=P$, and put $k\definedas g\sigma_Ug^{-1}$ in the first case and $k\definedas g\tau g^{-1}$ in the second; then $k\in\ker\rho\setminus\Orth^+(N)$ and $k$ stabilizes $P$.

*Conclusion.*
The hypotheses of @lem:spinor-orbit-agreement are met: $\Orth^+(\ten)$ has @{term:def:index} two in $\Orth(\ten)$, because $\spinornorm_\bR$ is a homomorphism from $\Orth(\ten)$ to $\{\pm1\}$ with @{term:def:kernel-cokernel} $\Orth^+(\ten)$ and it is onto, $\sigma_U$ being an integral isometry of $\ten$ with $\spinornorm_\bR(\sigma_U)=-1$; and at every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line and at every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane the @{term:def:group-orbit/stabilizer} inside $\Gamma$ meets $\Gamma\setminus\Orth^+(\ten)$.
Items 1 and 2 follow on those two sets.
Item 3 is @thm:enriques-flag-witnesses, which produces such a $k$ for every flag, after which the same lemma gives item 3.
:::

::: {.corollary #cor:enriques-preimage-vs-positive title="The spinor-positive half of a discriminant preimage"}

Let $N = \ten$, let $M\leq\Orth(A_\ten,q_\ten)$ and $\Gamma=\rho^{-1}(M)$, so that $\rho(\Gamma)=M$ by @thm:two-elementary-surjectivity; put $\Gamma^+=\Gamma\intersect\Orth^+(N)$, and let $\tau_0$ be as in @lem:enriques-level-two-transvections.

1. $\Gamma = \Gamma^+\sqcup\Gamma^+\tau_0$, so $\Gamma^+$ has @{term:def:index} two in $\Gamma$, and $\rho(\Gamma^+)=\rho(\Gamma)=M$.
2. $\Gamma$ and $\Gamma^+$ have the same @{term:def:group-orbit/orbits} on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes and on flags.
   On a $\Gamma$-set $X$ their @{term:def:group-orbit/orbits} agree exactly when $\Stab_\Gamma(x)$ meets $\Gamma\setminus\Orth^+(N)$ for every $x\in X$.
:::

::: {.proof}

(1) $\tau_0\in\widetilde\Orth(N)\subseteq\Gamma$ is spinor-negative (@lem:enriques-level-two-transvections), so for $g\in\Gamma$ one has $g\tau_0\in\Gamma$ with $\rho(g\tau_0)=\rho(g)$ and $\spinornorm_\bR(g\tau_0)=-\spinornorm_\bR(g)$.
So exactly one of $g$ and $g\tau_0$ lies in $\Gamma^+$, which gives $\Gamma=\Gamma^+\sqcup\Gamma^+\tau_0$ and $\rho(\Gamma^+)=\rho(\Gamma)$.

(2) The first sentence is @thm:enriques-spinor-orbit-agreement, with @thm:enriques-flag-witnesses for the flags, and the second is @lem:spinor-orbit-agreement.

Application to the @{term:def:numerical-polarization/polarization} tables of Dutour Sikirić--Hulek. In [@SH23, arXiv v2, pp. 6--7, equation (5)], the invariant and coinvariant @{term:def:lattice/lattices} are $M=U(2)\oplus E_8(2)$ and $N=U\oplus M$, and the @{term:def:group/group} before taking the component-preserving half is $\Gamma_h=\pi_N^{-1}(\pi_M(\Orth(M,h)))$, with the discriminant actions identified through the gluing anti-isometry. This is a full preimage: since the @{term:def:saturation/primitive} @{term:def:orthogonal-sum/orthogonal} summands are glued along their entire discriminant forms in the unimodular K3 @{term:def:lattice/lattice}, a pair of isometries extends precisely when their discriminant actions agree under that anti-isometry ([@Nik80, Cor. 1.5.2], @thm:automorphism-lifting-criterion). Thus the restriction of the centralizer of the @{term:def:enriques-surface/enriques-involution} fixing $h$ is exactly $\Gamma_h$, and contains $\ker\pi_N$. The scaling of the invariant form by two does not change its isometry @{term:def:group/group} or its @{term:def:numerical-polarization/polarization} @{term:def:group-orbit/stabilizer}.

The counts on pp. 12--14 (Tables 1--2) are stated for $\Gamma_h^+$, whereas Section 3.6, pp. 22--23, uses the full preimage in computing the @{term:def:group-orbit/orbits}. For any @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} flag $x=(\ell\subset P)$, @thm:enriques-flag-witnesses gives $k\in\ker\pi_N$ fixing $x$ with negative real spinor sign. In particular this includes the [odd]{.other-sense}–[odd]{.other-sense} @{term:def:saturation/primitive} lines in the second plane class: the witness there is $E_1\tau_0$ transported by the level-two shears. If $g\in\Gamma_h$ takes $x$ to $y$, either $g$ or $gk$ belongs to $\Gamma_h^+$ and takes $x$ to $y$. The same argument applies to lines and planes by @thm:enriques-spinor-orbit-agreement. Consequently the two @{term:def:group/groups} have identical @{term:def:group-orbit/orbit} partitions on each of the three sets, for every $h$. This justifies using the full polarization-stabilizer preimage in the computation. For Table 4 (p. 17), the conjugacy classes counted are those of the finite discriminant @{term:def:codomain-of-a-map/images}; equality of these @{term:def:codomain-of-a-map/images} for $\Gamma_h$ and $\Gamma_h^+$ follows from (1).
:::

## Plane stabilizers and the arithmetic quotient

::: {.theorem #thm:enriques-integral-plane-stabilizers title="The stabilizers of primitive isotropic planes of $\ten$"}

For every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} plane $\varPi\subseteq\ten$,
$$
\rho\qty{\Stab_{\Orth(\ten)}(\varPi)} = \Stab_{\Orth(A,q)}\qty{D(\varPi)}.
$$
Let $\Gamma\leq\Orth(\ten)$ contain $K$, put $H = \rho(\Gamma)$ and $\Gamma^+ = \Gamma\cap\Orth^+(\ten)$.
Then:

1. $\rho(\Stab_\Gamma(\varPi)) = \rho(\Stab_{\Gamma^+}(\varPi)) = \Stab_H(D(\varPi))$;
2. two @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} planes $\varPi,\varPi'$ are $\Gamma$-equivalent if and only if $D(\varPi')\in H\,D(\varPi)$.
:::

::: {.proof}

For $g\in\Orth(\ten)$ one has $D(g\varPi) = \rho(g)D(\varPi)$, so, as in the proof of @lem:line-stabilizer-image, it suffices by @prop:ten-plane-classes(1) to prove the first equality for $\varPi_1$ and $\varPi_2$.
For $\varPi_1$ it is @lem:ten-base-stabilizers, since $D(\varPi_1) = \generators{d_1}$.

Let $D = D(\varPi_2) = \theset{0, d_1, d_2, d_1+d_2}$ with $d_1 = [e'/2]$ and $d_2 = [z/2]$, let $F = \Stab_{\Orth(A,q)}(D)$ and $S = \rho(\Stab_{\Orth(\ten)}(\varPi_2))\subseteq F$.

*The order of $F$.* The @{term:def:group/group} $A$ is $A^0$ of @lem:coble-discriminant-blocks, so $A_{T_\Co} = \ZZ k\perp A$, and restriction is an @{term:def:isomorphism-of-objects/isomorphism} $\Orth(q_{A_{T_\Co}})\to\Orth(A,q)$ (@lem:coble-discriminant-blocks(3)).
The @{term:def:discriminant/isotropic-subgroups} of order $4$ of $A_{T_\Co}$ lie in $k^\perp = A$ (proof of @prop:coble-planecusp-finite(2)), so they are the @{term:def:discriminant/isotropic-subgroups} of order $4$ of $A$.
By @prop:coble-planecusp-finite(4), $\abs F = 1\,981\,808\,640 = 6\cdot 40\,320\cdot 2^{13}$.

Consider the homomorphism $\Phi\colon S\to\GL(D)\times\Orth(D^\perp/D)$.

*The Levi part.* Let $R$ be the set of the following vectors of $\varPi_2^\perp$, in the coordinates of @prop:ten-plane-classes: $r = y$ with $y_0 = \pm e_i\pm e_j$ and $2\leq i<j\leq 8$; and $r = 2ue+y$ with $u = \pm1$ and $y_0 = ue_1\pm e_j$, $2\leq j\leq 8$.
Each $r$ has $r^2 = -4$, $(r,\ten)\subseteq2\ZZ$ and $(r,e') = (r,z) = 0$, so the @{term:def:reflection-in-a-vector/reflection} $s_r(x) = x+\tfrac12(x,r)\,r$ lies in $\Orth(\ten)$ and fixes $\varPi_2$ pointwise.
So $s_r\in\Stab_{\Orth(\ten)}(\varPi_2)$, and $\rho(s_r)$ acts trivially on $D\subseteq\tfrac12\varPi_2/\varPi_2$.
The map $\pi$ of @prop:ten-plane-classes sends $R$ bijectively onto the $112$ roots $\pm e_i\pm e_j$ of $D_8$, and since $(x,r) = -2\,\pi(x)\cdot\pi(r)$, the vector $\pi(s_r x)$ is the @{term:def:euclidean-structure/euclidean} @{term:def:reflection-in-a-vector/reflection} of $\pi(x)$ in $\pi(r)$.
So the $s_r$ induce $W(D_8)$ on $\varPi_2^\perp/\varPi_2\cong D_8^*(2)$.
The @{term:def:metric-dual/discriminant-group} of $D_8^*(2)$ is $\tfrac12D_8/D_8^*$, which multiplication by $2$ identifies with $D_8/2D_8^*$; and $2D_8^*$ is the set of integral vectors whose coordinates all have the same parity.
Sign changes act trivially on $D_8/2D_8^*$, since $x-\varepsilon x$ has [even]{.other-sense} coordinates.
The @{term:def:kernel-cokernel} of $S_8\to\Aut(D_8/2D_8^*)$ is normal in $S_8$ and contains neither the transposition $(1\,2)$ nor the $3$-cycle $(1\,2\,3)$, because they move $e_1+e_3$ and $e_1+e_4$, respectively, by $e_2-e_1\notin2D_8^*$; so it is trivial.
Hence the $s_r$ induce a @{term:def:group/group} of order $8! = 40\,320$ on the @{term:def:metric-dual/discriminant-group} of $\varPi_2^\perp/\varPi_2$.
By @cor:isotropic-reduction-stabilizer(2), the @{term:def:isomorphism-of-objects/isomorphism} $\varphi_{\varPi_2}$ of @thm:isotropic-reduction-discriminant intertwines this action with the action of $\rho(s_r)$ on $D^\perp/D$.
So $\Phi(S)\supseteq 1\times\bar R$ with $\abs{\bar R} = 40\,320$.

*The action on $D$.* By @lem:half-vector-eichler(1), $g_1 = E_{z,f'/2}$ and $g_2 = E_{e',y_s/2}$, with $y_s\in E_8(2)$ corresponding to $s$, lie in $\Stab_{\Orth(\ten)}(\varPi_2)$, and by @lem:half-vector-eichler(4) they act trivially on $D^\perp/D$.
One has $g_1(e') = e'-\tfrac12(f',e')z = e'-z$, and $g_2(z) = z-\tfrac12(y_s,\alpha)e' = z+e'$ because $(y_s,\alpha) = -2\,s\cdot2e_1 = -2$.
So $\rho(g_1)$ fixes $d_2$ and sends $d_1$ to $d_1+d_2$, and $\rho(g_2)$ fixes $d_1$ and sends $d_2$ to $d_1+d_2$; these two transvections generate $\GL(D)\cong\GL_2(\bF_2)$.
So $\Phi(S)\supseteq\GL(D)\times 1$, and $\abs{\Phi(S)}\geq 6\cdot40\,320$.

The @{term:def:kernel-cokernel} of $\Phi$. For $i = 1,2$ let $U_i = \theset{T_{d_i,c} \st c\in D^\perp}$.
By @lem:half-vector-eichler, with $\eta = e'$ and $\eta = z$, these lie in $\ker\Phi$, and $\abs{U_i} = \abs{D^\perp}/2 = 2^7$.
Let $T_{d_1,c} = T_{d_2,c'}$, and choose $a$ with $\beta_q(a,d_1) = 1$ and $\beta_q(a,d_2) = 0$.
Evaluating both sides at $a$ gives $c+(\beta_q(a,c)+q(c))d_1 = \beta_q(a,c')d_2$, so $c\in D$, and $T_{d_1,c}\in\theset{\id, T_{d_1,d_2}}$.
So $\abs{U_1\cap U_2}\leq2$, the set $U_1U_2$ has at least $2^{13}$ elements, and $\abs{\ker\Phi}\geq2^{13}$.

Hence $\abs S\geq 6\cdot40\,320\cdot2^{13} = \abs F$, and $S = F$.

(1) Let $h\in\Stab_H(D(\varPi))$.
By the first equality $h = \rho(s)$ with $s\in\Stab_{\Orth(\ten)}(\varPi)$, and $h = \rho(\gamma)$ with $\gamma\in\Gamma$; then $s\gamma^{-1}\in K\subseteq\Gamma$, so $s\in\Stab_\Gamma(\varPi)$.
The proof of @thm:enriques-spinor-orbit-agreement gives $k\in K\setminus\Orth^+(\ten)$ with $k\varPi = \varPi$.
Then $s$ or $sk$ lies in $\Stab_{\Gamma^+}(\varPi)$, and both have @{term:def:codomain-of-a-map/image} $h$.

(2) If $\varPi' = \gamma\varPi$ with $\gamma\in\Gamma$, then $D(\varPi') = \rho(\gamma)D(\varPi)$.
Conversely let $D(\varPi') = h\,D(\varPi)$ with $h\in H$.
The two subgroups have the same order, so by @prop:ten-plane-classes the planes lie in one $\Orth(\ten)$-class, and $g\varPi = \varPi'$ for some $g\in\Orth(\ten)$.
Then $h^{-1}\rho(g)$ stabilizes $D(\varPi)$, so $h^{-1}\rho(g) = \rho(s)$ with $s\in\Stab_{\Orth(\ten)}(\varPi)$, and $\gamma = gs^{-1}\in\rho^{-1}(H) = \Gamma$ carries $\varPi$ to $\varPi'$.
:::

::: {.theorem #thm:enriques-degree-two-arithmetic title="The cusps of $\fentwo$"}

Let $M = \rho(\gent)$ as in @prop:sterk-group-identification.
Use the four $M$-orbits $A$, $B$, $C$, $D$ of nonzero @{term:def:discriminant/isotropic} elements of $A_{\ten}$ and the five $M$-orbits $AAA$, $ABC$, $ACC$, $ADD$, $CCD$ of @{term:def:discriminant/isotropic-subgroups} of order $4$ of @ex:gco-finite-orbits, with $[e'/2]$, $[f'/2]$, $[(e'+f')/2]$ in place of $[u_0/2]$, $[w_0/2]$, $[h/2]$.

1. The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $\ten$ form five $\gent$-orbits, the @{term:def:group-orbit/orbits} of the vectors of [@Ste91, Prop. 4.2.3]:

   | type | representative | class $c(\ZZ v)$ | $M$-orbit of the class |
   | :--- | :--- | :--- | :--- |
   | $1$ | $e$ | $0$ | $\theset{0}$ |
   | $2$ | $e'$ | $[e'/2]$ | $B$ |
   | $3$ | $e'+f'+\omega$ | $[(e'+f')/2]+[\omega/2]$ | $D$ |
   | $4$ | $e'+2f'+\alpha$ | $[e'/2]+[\alpha/2]$ | $C$ |
   | $5$ | $z = 2e+2f+\alpha$ | $[\alpha/2]$ | $A$ |

   Here $\alpha$ and $z$ are as in @prop:ten-plane-classes, and $\omega\in E_8(2)$ has $\omega^2 = -4$.
2. The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} planes of $\ten$ form nine $\gent$-orbits.
   Four contain a vector of @{term:def:lattice-divisibility/divisibility} one; for them $D(\varPi) = \generators{c}$ with $c$ in $B$, $D$, $C$ or $A$.
   Five contain no vector of @{term:def:lattice-divisibility/divisibility} one; for them $D(\varPi)$ lies in $ABC$, $ACC$, $ADD$, $CCD$ or $AAA$.
3. Label a plane by the types of the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} it contains, as in [@Ste91, §4.3.15].
   The labels of the nine @{term:def:group-orbit/orbits} of item 2 are, in the order listed there, $\theset{1,2}$, $\theset{1,3}$, $\theset{1,4}$, $\theset{1,5}$ and $\theset{2,4,5}$, $\theset{4,5}$, $\theset{3,5}$, $\theset{3,4}$, $\theset{5,5}$.
   A plane @{term:def:group-orbit/orbit} is incident to a line @{term:def:group-orbit/orbit} of type $t$ exactly when $t$ occurs in its label.
   For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$, the planes containing $v$ correspond to the @{term:def:isotropic-subspace/isotropic} lines of $v^\perp/\ZZ v$, and their $\Stab_{\gent}(v)$-orbits correspond to the @{term:def:elliptic-subdiagram/parabolic-subdiagrams} of @{term:def:rank-of-free-module/rank} $8$, modulo symmetry, of the Vinberg diagram of the @{term:def:reflection-in-a-vector/reflection} subgroup of the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(v)$ in $\Orth(v^\perp/\ZZ v)$ [@Ste91, §4.3.1--4.3.3].
   The @{term:def:coxeter-subdiagram} of each plane @{term:def:group-orbit/orbit} at a vector of each type in its label is:

   | label | type $1$ | type $2$ | type $3$ | type $4$ | type $5$ |
   | :--- | :--- | :--- | :--- | :--- | :--- |
   | $\theset{1,2}$ | $\tilde E_8$ | $\tilde E_8$ | | | |
   | $\theset{1,3}$ | $\tilde E_7\oplus\tilde A_1$ | | $\tilde E_7\oplus\tilde A_1$ | | |
   | $\theset{1,4}$ | $\tilde D_8$ | | | $\tilde D_8$ | |
   | $\theset{1,5}$ | $\tilde A_7\oplus\tilde A_1$ | | | | $\tilde A_7\oplus\tilde A_1$ |
   | $\theset{2,4,5}$ | | $\tilde B_8$ | | $\tilde B_8$ | $\tilde C_8$ |
   | $\theset{4,5}$ | | | | $\tilde B_4\oplus\tilde B_4$ | $\tilde C_4\oplus\tilde C_4$ |
   | $\theset{3,5}$ | | | $\tilde B_6\oplus\tilde C_2$ | | $\tilde C_6\oplus\tilde C_2$ |
   | $\theset{3,4}$ | | | $\tilde C_8$ | $\tilde C_8$ | |
   | $\theset{5,5}$ | | | | | $\tilde B_3\oplus\tilde B_3\oplus\tilde C_2$ |
4. For a plane $\varPi$ with label $\lambda$, the intersection of the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\varPi)$ in $\GL(\varPi)$ with $\SL(\varPi)$ is $\Gamma^1(2)$ for $\lambda = \theset{1,t}$ [@Ste91, §4.3.16]; it is $\Gamma(2)$ for $\theset{2,4,5}$, $\Gamma^1(2)$ for $\theset{4,5}$, $\theset{3,5}$ and $\theset{3,4}$, and $\SL_2(\ZZ)$ for $\theset{5,5}$ [@Ste91, §4.3.17, and the proof of Prop. 4.7].
5. The @{term:def:group-orbit/orbits} of $\gent^+ = \gent\cap\Orth^+(\ten)$ on lines and on planes are the @{term:def:group-orbit/orbits} of $\gent$.

So the Baily--Borel compactification of $\fentwo$ has five $0$-dimensional and nine $1$-dimensional @{term:def:hsd-boundary-component/boundary-components}, with the incidence of item 3 [@Ste91, §4.2, §4.4].
:::

::: {.proof}

$\gent = \rho^{-1}(M)$ contains $K$ (@prop:sterk-group-identification).

(1) Each representative is @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic}: $(e'+f')^2 = 4 = -\omega^2$, $(e'+2f')^2 = 8 = -\alpha^2$, and $z$ is treated in @prop:ten-plane-classes(1).
The last four pair evenly with $\ten$, and each pairs to $2$ with $e$ or $f'$, so they have @{term:def:lattice-divisibility/divisibility} two, and their classes are the displayed ones.
The class $[\omega/2]$ has $q = -1\equiv1$, and $[\alpha/2]$ has $q = -2\equiv0$ and is nonzero because $\alpha/2\notin\ten$.
So the five classes lie in the five $M$-orbits $\theset{0}$, $B$, $D$, $C$, $A$, which are all the $M$-orbits of @{term:def:discriminant/isotropic} elements.
By @thm:sterk-line-fibres the $\gent$-orbits of lines correspond to these $M$-orbits.

(2) By @thm:enriques-integral-plane-stabilizers(2), the $\gent$-orbits of planes correspond to the $M$-orbits of the subgroups $D(\varPi)$.
For a plane with a vector of @{term:def:lattice-divisibility/divisibility} one, $D(\varPi)$ has order $2$ and is generated by a nonzero @{term:def:discriminant/isotropic} element (@prop:ten-plane-classes(2)).
$\Orth(A,q)$ is transitive on the nonzero @{term:def:discriminant/isotropic} elements (@lem:coble-discriminant-blocks(2)), $\rho$ is surjective and $D(g\varPi_1) = \rho(g)D(\varPi_1)$, so every subgroup $\generators{c}$ with $c$ nonzero @{term:def:isotropic-subspace/isotropic} occurs; these form four $M$-orbits.
For a plane without such a vector, $D(\varPi)$ is @{term:def:isotropic-subspace/isotropic} of order $4$ (@prop:ten-plane-classes(3)).
$\Orth(A,q)$ is transitive on these subgroups (@prop:coble-planecusp-finite(2) and the identification in the proof of @thm:enriques-integral-plane-stabilizers), so every one occurs, and they form five $M$-orbits.
Subgroups of different orders are not $M$-equivalent, so there are nine @{term:def:group-orbit/orbits}.

(3) A @{term:def:saturation/primitive} $v\in\varPi$ of @{term:def:lattice-divisibility/divisibility} one has class $0$ and type $1$, and one of @{term:def:lattice-divisibility/divisibility} two has class $[v/2]\in D(\varPi)\setminus0$.
For a plane with a vector of @{term:def:lattice-divisibility/divisibility} one, every @{term:def:saturation/primitive-vector} of @{term:def:lattice-divisibility/divisibility} two has the class $c$ (@prop:ten-plane-classes(2)), and such vectors exist, for example $e'\in\varPi_1$.
For a plane without one, the classes of the @{term:def:saturation/primitive-vectors} are the three nonzero elements of $D(\varPi)$ (@prop:ten-plane-classes(3)).
By item 1 the type of a vector is read off from the $M$-orbit of its class, which gives the labels.
A $0$-dimensional @{term:def:hsd-boundary-component} lies in the closure of a $1$-dimensional one exactly when the line is $\gent$-equivalent to a line in the plane [@Ste91, §4.4].
The diagrams at the vectors of types $1$ to $5$ are those of [@Ste91, Figs. 5, 7, 9, 11, 13]; there are $4$, $2$, $3$, $4$ and $5$ of them, the number of labels that contain each type.
The plane @{term:def:group-orbit/orbits} are matched across types in [@Ste91, §4.3.6--4.3.9].
The $\tilde E_8$ class at $e'$ is the class of $\ZZ e\oplus\ZZ e'$, the $\tilde E_8$ class at $e$ (§4.3.6), so its label is $\theset{1,2}$.
The $\tilde E_7\oplus\tilde A_1$ class at type $3$ and the $\tilde D_8$ class at type $4$ are the classes of the same diagrams at $e$, and the $\tilde C_8$ class at type $4$ is the $\tilde C_8$ class at type $3$ (§4.3.7, §4.3.8).
At type $5$, the classes $\tilde A_7\oplus\tilde A_1$, $\tilde C_8$, $\tilde C_6\oplus\tilde C_2$ and $\tilde C_4\oplus\tilde C_4$ are the classes $\tilde A_7\oplus\tilde A_1$ at type $1$, $\tilde B_8$ at type $2$, $\tilde B_6\oplus\tilde C_2$ at type $3$ and $\tilde B_4\oplus\tilde B_4$ at type $4$ (§4.3.9).
So the $\tilde A_7\oplus\tilde A_1$ class contains vectors of types $1$ and $5$, and its label is $\theset{1,5}$.
The four classes at $e$ are distinct, and the $\theset{1,2}$ class is the $\tilde E_8$ class, so the example "$\tilde A_7\oplus\tilde A_1\leftrightarrow\theset{1,2}$" of [@Ste91, §4.3.15] contradicts §4.3.6 and §4.3.9.
The remaining diagram at type $4$, $\tilde B_8$, belongs to the one remaining label containing $4$, which is $\theset{2,4,5}$; the remaining diagram at type $5$, $\tilde B_3\oplus\tilde B_3\oplus\tilde C_2$, belongs to $\theset{5,5}$.

(4) The nine labels are pairwise distinct.
The planes of [@Ste91, §4.3.16] are the planes $\ZZ e\oplus\ZZ v$ with $v$ of type $2$, $3$, $4$ or $5$, of labels $\theset{1,t}$, and the planes of [@Ste91, §4.3.17] have the five labels without $1$; the @{term:def:group/groups} are computed there.

(5) This is @thm:enriques-spinor-orbit-agreement, items 1 and 2.
:::

## The gluing anti-isometry for $\gent$

::: {.lemma #lem:gamma-transport-identity title="The gluing anti-isometry for $\gent$"}

Write $A_{\sen} = A_{U(2)}\oplus A_{E_8(2)}$ and $A_{\ten} = A_U\oplus A_{U(2)}\oplus A_{E_8(2)}$ for the two @{term:def:metric-dual/discriminant-groups}, summand by summand, with $A_U = 0$ because $U$ is unimodular.
Under the identification of the common summands the two forms agree, $q_{\ten} = q_{\sen}$; both take values in $\ZZ/2\ZZ$, where $-1 = 1$, so $q_{\ten}\circ\gamma = -q_{\sen}$ holds for $\gamma = \id$.
Consequently
$$
\rho_{\ten}(\gent) \;=\; \rho_{\sen}\qty{\Stab_{\Orth(\sen)}(h)} \;\leq\; \Orth(A_{\ten}, q_{\ten}),
$$
and that @{term:def:group/group} is generated by the discriminant @{term:def:codomain-of-a-map/images} of the @{term:def:reflection-in-a-vector/reflection} in $u_0-w_0$ and the eight @{term:def:reflection-in-a-vector/reflections} in the simple roots of $E_8(2)$ — all nine of which are isometries of $\ten$ itself, since $U(2)$ and $E_8(2)$ are summands of $\ten = U\oplus U(2)\oplus E_8(2)$.
Any other admissible anti-isometry gives a preimage conjugate to $\gent$ in $\Orth(\ten)$.

:::

::: {.proof}

The @{term:def:metric-dual/discriminant-groups} of $U(2)$ and of $E_8(2)$ are the same in the two @{term:def:lattice/lattices}, because both @{term:def:lattice/lattices} contain those summands isometrically; $U$ contributes nothing. So the [canonical]{.other-sense} identification is an isometry of quadratic spaces, and $\gamma = \id$ is an anti-isometry because negating a $\ZZ/2\ZZ$-valued form changes nothing.
The generators act on the discriminant through their own summands and trivially on the other, so the @{term:def:codomain-of-a-map/images} of the nine isometries of $\ten$ are the nine generators of the @{term:def:group/group} in @thm:coble-heegner-finite-orbits' first item and equal the $\gamma$-transport of @prop:gamma-en-two-gluing's @{term:def:codomain-of-a-map/image}.
Two admissible anti-isometries differ by $\tau\in\Orth(A_{\ten},q_{\ten})$, since both satisfy $q_{\ten}(\gamma x) = -q_{\sen}(x)$; by the surjectivity of the @{term:def:discriminant-rep/discriminant-representation} (@thm:two-elementary-surjectivity) $\tau = \rho_{\ten}(s)$ for some isometry $s$ of $\ten$, and then
$$
\rho_{\ten}^{-1}(\tau M\tau^{-1}) = s\,\rho_{\ten}^{-1}(M)\,s^{-1},
$$
so the two preimages are conjugate in $\Orth(\ten)$.

:::

::: {.remark #rmk:gamma-en-two-fibres title="Discriminant classes and integral cusp orbits"}

The $0$-cusps of $\fentwo$ are the $\gent$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v\in\ten$.
The finite @{term:def:index} $[\Gamma^K_\En:\gent]$ is the @{term:def:index} of $\rho(\gent)$ in the finite @{term:def:lattice-isometries}. Cusp @{term:def:group-orbit/orbits} are determined by the @{term:def:injective-map/fibres} of the discriminant-class map.

Surjectivity of the @{term:def:lattice-divisibility/divisibility} map.
A @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$ with $\operatorname{div}(v) = 2$ satisfies $v^2 = 0$, so $v/2\in\ten^*$ has $q_{\ten}([v/2]) = 0$ and $[v/2]\neq 0$; and $\operatorname{div}(v)=1$ gives the class $0$.
By [@AEGS25, §3.2], $\Orth(\ten)$ has two @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}, distinguished by @{term:def:lattice-divisibility/divisibility} $1$ or $2$, and $\Orth(A_{\ten},q_{\ten})$ is transitive on the $527$ nonzero @{term:def:descent-class/isotropic-classes}.

A $0$-cusp is a @{term:def:saturation/primitive} @{term:def:discriminant/isotropic} line $\ZZ v$, whose @{term:def:saturation/primitive} generators are $v$ and $-v$.
The two counts agree because $-\id_{\ten}\in\Orth(\ten)$ sends $v$ to $-v$, so a line's $\Orth(\ten)$-orbit is the @{term:def:codomain-of-a-map/image} of a single vector @{term:def:group-orbit/orbit} and the map $\text{vector orbits}\to\text{line orbits}$ is bijective: it is onto by definition of the action on @{term:def:subobject-relation/subobjects}, and @{term:def:injective-map/injective} because the two generators of a line lie in one vector @{term:def:group-orbit/orbit}.
The same argument makes the class $[v/\operatorname{div}(v)]$ an invariant of the line, since $v$ and $-v$ have the same class in $A_{\ten}$. So the @{term:def:codomain-of-a-map/image} of the $\operatorname{div}=2$ class is a single $\Orth(q)$-orbit, and it is nonempty: every one of the $527$ classes is $[v/2]$ for some @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} $v$ with $\operatorname{div}(v)=2$. The @{term:def:lattice-divisibility/divisibility} map is therefore surjective onto the classes, and $\gent$-orbits map onto $\rho(\gent)$-orbits.

@{term:def:injective-map/initial-fibres} of the discriminant-class map.
Surjectivity on point sets does not make the map on @{term:def:group-orbit/orbits} @{term:def:injective-map/injective}, and the correct criterion is not transitivity of the @{term:def:kernel-cokernel}.
Let $X$ be a $\Gamma^K_\En$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, $x\in X$, $H = \Stab_{\Gamma^K_\En}(x)$, $c = \varphi(x)$ its class, $M_c = \Stab_M(c)$ for $M = \rho(\gent)$, and $\Gamma_c = \Stab_{\Gamma^K_\En}(c)$, $\gent_c = \rho^{-1}(M_c)$.
The $\gent$-orbits on $X$ are the double cosets $\gent\backslash\Gamma^K_\En/H$, the @{term:def:group-orbit/orbit} of $gx$ has size $[\gent : \gent\cap gHg^{-1}]$, and the $\gent$-orbits lying over one $M$-orbit of classes are the double cosets $\gent_c\backslash\Gamma_c/H$.
There is exactly one of those --- that is, the finite count below is [exact]{.other-sense} on that class --- if and only if
$$
\Gamma_c = \gent_c\cdot H
\quad\Longleftrightarrow\quad
\rho(\Gamma_c) = M_c\cdot\rho(H)
\quad\Longleftrightarrow\quad
\Stab_{\rho(\Gamma^K_\En)}(c) = M_c\cdot\rho(H),
$$
the middle equality being the @{term:def:codomain-of-a-map/image} of the first under $\rho$ and the last a rewriting of it; the criterion is stated in $\rho(\Gamma^K_\En)$, and replacing that @{term:def:group/group} by all of $\Orth(q_{\ten})$ uses the surjectivity of the @{term:def:discriminant-rep/discriminant-representation} (@thm:two-elementary-surjectivity), not the definition.
It holds in particular when $\rho(H) = \Stab_{\rho(\Gamma^K_\En)}(c)$: when the discriminant @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} of the chosen line is the *whole* @{term:def:group-orbit/stabilizer} of its class in the @{term:def:codomain-of-a-map/image} @{term:def:group/group}.
Transitivity of the @{term:def:kernel-cokernel} $K = \ker\rho$ on the @{term:def:injective-map/fibre} is sufficient for a single $\gent$-orbit there: $K\subseteq\gent_c$ by @prop:gamma-en-two-index, so $K$ transitive gives $\Gamma_c = K\cdot H$, whence $\rho(\Gamma_c) = \rho(H)$, and the criterion holds because $M_c\subseteq\rho(\Gamma_c)$. It is not necessary, and the obstruction is exactly the lifting of $M_c$: $\gent_c/K\cong M_c$ acts on the set of $K$-orbits in the @{term:def:injective-map/fibre}, the @{term:def:injective-map/fibre} is one $\gent_c$-orbit exactly when that action is transitive, and $M_c$ may permute several $K$-orbits cyclically. That is why the criterion is stated with $\rho(H)$ and not with $K$, and why $K$-transitivity is a sufficient but not a necessary condition.
What the criterion needs is the @{term:def:codomain-of-a-map/image} of $\Stab_{\Orth(\ten)}(x)$: by @lem:line-stabilizer-image that @{term:def:codomain-of-a-map/image} *is* the @{term:def:group-orbit/stabilizer} of the class — $M_c$ at the $\gent$ level — so the criterion holds with equality and the finite count $5 = 1+4$ is the number of $0$-cusps of $\fentwo$, not merely a count of $\rho(\gent)$-orbits on classes.

@{term:def:saturation/initial-saturation} and a bounded rank-four enumeration.
Let $L$ be a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $r$ with Gram matrix $G$, and let the rows of a $2\times r$ integer matrix $B$ be a @{term:def:based-module} of a @{term:def:isotropic-subspace/totally-isotropic} plane $\varPi\subset L$. Put
$$
\varPi^*\definedas\varPi_\QQ\cap L^\vee,\qquad
R\definedas\operatorname{row}_{\ZZ}(BG),\qquad
R^{\mathrm{sat}}\definedas(R\tensor\QQ)\cap\ZZ^r.
$$
The map $\varPi_\QQ\to\operatorname{row}_{\QQ}(BG)$ sending a vector to its pairings with the fixed @{term:def:based-module} of $L$ identifies $\varPi$ with $R$ and $\varPi^*$ with $R^{\mathrm{sat}}$. Hence
$$
\varPi^*/\varPi\cong R^{\mathrm{sat}}/R.
$$
Its order is the product of the two nonzero Smith invariant factors of $BG$. Applying the same @{term:def:saturation} calculation to the rows of $B$ itself shows that $\varPi$ is @{term:def:saturation/primitive} in $L$ exactly when that product for $B$ is $1$.

The script `computations/reports/coble_gammaEn2-plane-strata.py` applies these two tests in the rank-four summand $U\oplus U(2)$ of $\ten=U\oplus U(2)\oplus E_8(2)$. It enumerates pairs of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} with coordinates in $[-3,3]$, retaining the pairs that span a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} plane. The stored transcript `computations/reports/coble_gammaEn2-plane-strata-run.txt` gives $1\,040$ unordered @{term:def:based-module} presentations with $|\varPi^*/\varPi|=2$, and no presentations of order $1$ or $4$ in that box. Distinct @{term:def:base-scheme/bases} of the same plane contribute distinct presentations, so $1\,040$ is not a count of planes or of @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbits}. The plane $\varPi_1=\generators{e,e'}$ of @prop:ten-plane-classes is an order-two example. The bounded enumeration concerns only the four coordinates of this summand; a calculation in the full rank-twelve @{term:def:lattice/lattice} also has the $E_8(2)$ coordinates.

*Reduction and halving questions.*
What reduction relates a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane in $\ten$ to the rank-four summand? For the proposed halving argument, can one choose a @{term:def:saturation/primitive-vector} $w\in\varPi\cap U(2)$? If such a vector is available, is the next half-vector integral in $\ten$? The existence and primitivity of $w$ and the integrality of the subsequent halving are separate conditions.

For @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes, the order-$1$ case is impossible and the order-$4$ case occurs by @prop:ten-plane-classes. Together with the order-$2$ case, their integral @{term:def:group-orbit/orbit} classification gives the nine $1$-cusps described above. These conclusions use that classification, independently of the bounded rank-four enumeration.

:::

## The polarized Enriques computation

::: {.theorem #thm:sh23-enriques-moduli-groups title="The arithmetic groups of polarized Enriques moduli"}

Let $\ten = U\oplus U(2)\oplus E_8(2)$, of @{term:def:signature} $(2,10)$.
For a @{term:def:numerical-polarization/polarization} $h$ of an @{term:def:enriques-surface}, let $\Gamma_h^+\leq\Orth^+(\ten)$ be the @{term:def:arithmetic-group} with $\mathcal M_{\En,h} = \Gamma_h^+\backslash\mathcal D_{\ten}$ [@SH23, §2, (5)].

1. The @{term:def:group/groups} $\Gamma_h^+$ fall into exactly $87$ conjugacy classes [@SH23, Thm. 3.5].

2. Every moduli space $\mathcal M_{\En,h}$ is dominated by a moduli space of polarized @{term:def:enriques-surface/enriques-surfaces} (@def:numerical-polarization) of @{term:def:numerical-polarization/degree} $1240$ [@SH23, §3.4].

3. The $0$- and $1$-dimensional cusps of $\mathcal M_{\En,h}$ are the $\Gamma_h^+$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines and planes of $\ten$, and $\Gamma_h^+\backslash\mathcal B(\ten)$ is computed for every $h$ [@SH23, §3.6, Tables 1 and 2].
:::

::: {.proof}
Reduction on the @{term:def:metric-dual/discriminant-group} identifies the possible @{term:def:group/groups} with the @{term:def:codomain-of-a-map/inverse-images} of the finite @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/images} of @{term:def:numerical-polarization/polarizations} (see [@SH23, equation (5)]).
The @{term:def:group-orbit/orbit} and conjugacy calculation of [@SH23, Theorems 3.3 and 3.5] gives the $87$ classes.
By [@SH23, Theorem 3.1] a vector of square $1240$ realizes the @{term:conv:stable-subgroup/stable} @{term:def:group/group}.
This @{term:def:group/group} lies in every $\Gamma_h^+$, so the map on @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients gives the asserted domination.
Finally the @{term:def:hsd-boundary-component/rational-boundary-components} are indexed by @{term:def:isotropic-subspace/isotropic} lines and planes.
Intersecting with $\ten$ gives their @{term:def:saturation/primitive} representatives.
The resulting quotient calculations for the @{term:def:group/groups} just classified are [@SH23, §3.6, Tables 1 and 2].
:::

::: {.corollary #cor:sh23-full-preimage-positive-comparison title="Full discriminant preimages compute the polarized Enriques cusp orbits"}

For each @{term:def:numerical-polarization/polarization} $h$ in the families of @thm:sh23-enriques-moduli-groups, let $M_h\leq\Orth(A_{\ten},q_{\ten})$ denote the finite discriminant @{term:def:codomain-of-a-map/image} defining the associated full @{term:def:hsd-arithmetic-subgroup/arithmetic} preimage $\Gamma_h=\rho^{-1}(M_h)$, and put $\Gamma_h^+=\Gamma_h\intersect\Orth^+(\ten)$. Then the natural maps
$$
\Gamma_h^+\backslash\mathcal I_k(\ten)\longrightarrow\Gamma_h\backslash\mathcal I_k(\ten),\qquad k=1,2,
$$
and
$$
\Gamma_h^+\backslash\mathcal F_{1,2}(\ten)\longrightarrow\Gamma_h\backslash\mathcal F_{1,2}(\ten)
$$
are bijections, where $\mathcal I_k$ denotes @{term:def:saturation/primitive} @{term:def:isotropic-subspace/totally-isotropic} rank-$k$ sublattices and $\mathcal F_{1,2}$ their incident flags. Moreover $\rho(\Gamma_h^+)=\rho(\Gamma_h)=M_h$. The cusp tables of [@SH23, §3.6] therefore also give the $\Gamma_h$-orbits for this polarization-family @{term:def:codomain-of-a-map/image} $M_h$.

:::

::: {.proof}

Apply @cor:enriques-preimage-vs-positive with $N=\ten$ and $M=M_h$. Its first item gives the equality of finite @{term:def:codomain-of-a-map/images}; its second gives the two @{term:def:group-orbit/orbit} bijections for lines and planes and, by @thm:enriques-flag-witnesses, for flags. The argument uses the spinor-negative elements of $\ker\rho$ in every object @{term:def:group-orbit/stabilizer}. An arbitrary proper subgroup of $\rho^{-1}(M_h)$ with the same finite @{term:def:codomain-of-a-map/image} need not contain these elements. The finite @{term:def:codomain-of-a-map/image} $M_h$ is determined by the @{term:def:numerical-polarization/polarization} family in [@SH23, §2, (5)].

:::
