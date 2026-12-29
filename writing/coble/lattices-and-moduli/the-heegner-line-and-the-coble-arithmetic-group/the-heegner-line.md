# The Heegner line and its arithmetic restriction group {#sec-heegner-line}

## The Heegner vector inside $\ten$

::: {.lemma #lem:coble-heegner-vector title="An explicit $(-2)$ vector with Coble complement"}

Write $\ten = U\oplus U(2)\oplus E_8(2)$ and let $U = \ZZ u\oplus\ZZ w$ be the unimodular @{term:def:hyperbolic-plane/hyperbolic} summand, so $u^2 = w^2 = 0$ and $u\cdot w = 1$.
Set
$$
\delta \definedas u - w,
\qquad
\zeta \definedas u + w
.
$$
Then $\delta^2 = -2$, $\zeta^2 = 2$ and $\delta\cdot\zeta = 0$, and
$$
\delta^{\perp \ten} = \ZZ\zeta\oplus U(2)\oplus E_8(2)
\cong \generators{2}\oplus U(2)\oplus E_8(2)
= \generators{2}\oplus E_{10}(2)
= T_\Co
.
$$
The sublattice $\ZZ\delta\oplus\delta^{\perp\ten}$ has @{term:def:index} $2$ in $\ten$, the missing generator being $u = \tfrac{1}{2}(\delta + \zeta)$, and the associated gluing class in $A_{\delta^{\perp\ten}}$ is $\tfrac{1}{2}\zeta$.
:::

::: {.proof}

The three pairings are immediate from $u^2 = w^2 = 0$ and $u\cdot w = 1$.
A vector $x\in \ten$ decomposes as $x = au + bw + y$ with $y\in U(2)\oplus E_8(2)$, and $x\cdot\delta = a\,\qty{u\cdot(u-w)} + b\,\qty{w\cdot(u-w)} = -a + b$, so $x\in\delta^{\perp\ten}$ if and only if $a = b$, that is $x\in\ZZ\zeta\oplus U(2)\oplus E_8(2)$.
Since $\zeta^2 = 2$, this sublattice is $\generators{2}\oplus E_{10}(2) = T_\Co$ by @def:enriques-lattice.

For the @{term:def:index}, $\delta$ and $\zeta$ have coordinate matrix $\begin{bmatrix}1 & -1\\ 1 & 1\end{bmatrix}$ of determinant $2$ in the @{term:def:based-module} $(u, w)$, so $\ZZ\delta\oplus\ZZ\zeta$ has @{term:def:index} $2$ in $U$ and hence $\ZZ\delta\oplus\delta^{\perp\ten}$ has @{term:def:index} $2$ in $\ten$; the class of $u = \tfrac12(\delta+\zeta)$ generates the quotient.
By Nikulin's gluing theorem (@thm:nikulin-gluing) the corresponding @{term:def:discriminant/isotropic-subgroup} of $A_{\ZZ\delta}\oplus A_{\delta^{\perp\ten}}$ is the graph of the isometry sending $\tfrac12\delta$ to $\tfrac12\zeta$, whose component in $A_{\delta^{\perp\ten}}$ is the stated class.
:::

::: {.corollary #cor:eta-is-heegner-complement title="The embedding $\eta$ is the inclusion of $\delta^{\perp\ten}$"}

Take $(u,w) = (\tilde e,\tilde f)$.
The @{term:def:primitive-embedding} $\eta\colon T_\Co\injects\ten$ of @lem:primitive_embedding_eta has @{term:def:codomain-of-a-map/image} $\delta^{\perp\ten}$, and the gluing class of $\eta(T_\Co)\subset\ten$ is $\tfrac12\eta(h) = \tfrac12\zeta$.
:::

::: {.proof}

The map $\eta$ sends $h$ to $\tilde e+\tilde f = u+w = \zeta$ and is the identity on the summand $E_{10}(2) = U(2)\oplus E_8(2)$.
So $\eta(T_\Co) = \ZZ\zeta\oplus U(2)\oplus E_8(2)$, which is $\delta^{\perp\ten}$ with gluing class $\tfrac12\zeta$ by @lem:coble-heegner-vector.
:::

## Uniqueness of the Heegner line

::: {.theorem #thm:coble-heegner-line-unique title="The Coble Heegner line is unique up to $\gent$"}

By @lem:coble-heegner-vector, the line $\ZZ\delta\subset\ten$ represents the unique $\gent$-orbit of lines spanned by a $(-2)$ vector of $\ten$.
:::

::: {.proof}

There is a single $\Orth(\ten)$-orbit of $(-2)$ vectors in $\ten$ [@Nam85, Thm. 2.13], so it suffices to show that this @{term:def:group-orbit/orbit} does not [split]{.other-sense} under the subgroup $\gent\leq\Orth(\ten)$.

Write $\mathcal A\definedas\im\qty{\gent\to\Orth(A_{\ten}, q_{\ten})}$, so that $\gent\iscontainedin\Orth_{\mathcal A}(\ten)\definedas \theset{\, g\in\Orth(\ten) \mid \bar g\in\mathcal A \,}$.
By @prop:sterk-group-identification(2) the @{term:def:codomain-of-a-map/image} $\rho(\gent)$ is $M = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ and $\gent = \rho^{-1}(M)$, so $\Orth_{\mathcal A}(\ten) = \rho^{-1}(\mathcal A) = \gent$: the preimage subgroup and the polarized @{term:def:group/group} coincide.
[@Daw22, Alg. 2.2] decides $\Orth_{\mathcal A}(\ten)$-equivalence of non-isotropic vectors under three hypotheses: the vector is non-isotropic, its @{term:def:orthogonal-complement/orthogonal-complement} is @{term:def:definiteness/indefinite}, and $\Orth(\ten)\to\Orth(q_{\ten})$ is surjective.
All three hold here.
Indeed $\delta^2 = -2\neq 0$; the complement $\delta^{\perp\ten} = T_\Co$ has @{term:def:signature} $(2,9)$; and $\ten$ is an @{term:def:definiteness/indefinite} $2$-elementary @{term:def:lattice/lattice}, so $\Orth(\ten)\to\Orth(q_{\ten})$ is surjective by @thm:two-elementary-surjectivity.
The test the algorithm applies is the discriminant-gluing condition of Nikulin's gluing theorem (@thm:nikulin-gluing) for the rank-one sublattice $\ZZ\delta$ and its complement: an isometry of $\delta^{\perp\ten}$ extends over the line $\ZZ\delta$ exactly when it @{term:def:group-orbit/preserves} the gluing class $\tfrac12\zeta\in A_{\delta^{\perp\ten}}$ of @lem:coble-heegner-vector.

That condition is vacuous here.
The class $\tfrac12\zeta$ satisfies $q_{T_\Co}(\tfrac12\zeta) = \tfrac12$, and by @prop:coble-discriminant-group every isometry of $q_{T_\Co}$ @{term:def:group-orbit/preserves} the @{term:def:orthogonal-sum/orthogonal} decomposition $A_{T_\Co} = \ZZ\tfrac12\zeta\perp A^0$ and fixes $\tfrac12\zeta$, so
$$
\Stab_{\Orth(A_{T_\Co}, q_{T_\Co})}\qty{\tfrac12\zeta}
= \Orth(A_{T_\Co}, q_{T_\Co})
.
$$
The double coset set controlling the [split]{.other-sense} of the full $\Orth(\ten)$-orbit by the preimage subgroup is therefore a singleton, and the @{term:def:group-orbit/orbit} does not [split]{.other-sense}.
:::

::: {.question #qst:coble_root_orbit_uniqueness title="Are the $(-2)$ vectors of $\ten$ with Coble complement one $\gent$-orbit?"}

A Coble root is a $(-2)$ vector $\alpha\in\ten$ with $\alpha^{\perp\ten}\cong T_\Co$, and $\delta$ is one, with $\delta^{\perp\ten} = T_\Co$ itself (@lem:coble-heegner-vector).
The question is whether the Coble roots are one @{term:def:group-orbit/orbit} under $\gent$, the @{term:def:group/group} of the degree-$2$ Enriques family: in the notation of @def:gamma-co-groups it is $\gent = \rho^{-1}(M)$, for $\rho$ the @{term:def:discriminant-rep/discriminant-representation} and $M$ the subgroup of $\Orth(A_{\ten},q_{\ten})$ preserving the two summands, and [@AEGS25, Defs. 2.6--2.7] define it as the @{term:def:codomain-of-a-map/image} of the isometries of the K3 @{term:def:lattice/lattice} that commute with the @{term:def:enriques-surface/enriques-involution} and fix the degree-$2$ @{term:def:numerical-polarization/polarization}.
Sterk writes this @{term:def:group/group} $\Gamma$, and it is $\gent$ and not $\Orth(\ten)$ by @prop:sterk-group-identification(1); the full @{term:def:group/group} contains it with @{term:def:index} $2^7\cdot17\cdot31 = 67\,456$ (@prop:gamma-en-two-index).
That difference is the whole content of the question, since a single $\Orth(\ten)$-orbit can [split]{.other-sense} into several $\gent$-orbits, so the single $\Orth(\ten)$-orbit of $(-2)$ vectors [@Nam85, Thm. 2.13] is not an answer.

A semitoroidal structure of $\fentwo$ restricts to the Heegner divisor of a Coble root. Transitivity identifies the restrictions for all Coble roots.

The answer is affirmative by @thm:coble-root-orbit-uniqueness-published [@Ste91, 2.10, 3.3 and 3.6].
:::

::: {.theorem #thm:coble-root-orbit-uniqueness-published title="The $(-2)$ vectors of $\ten$ are one $\gent$-orbit"}

Let $\delta = u-w\in\ten$ be the Heegner vector of @lem:coble-heegner-vector.

1. The set $R_- \definedas \theset{\alpha\in\ten \st \alpha^2 = -2}$ is one $\gent$-orbit of $\ten$, namely the @{term:def:group-orbit/orbit} of $\delta$.
2. The Coble roots are the $(-2)$ vectors of $\ten$, and they are one $\gent$-orbit.

The statement is [@Ste91, 2.10 and the sentence after it], proved at [@Ste91, 3.6] on [@Ste91, 3.3], for Sterk's @{term:def:group/group} $\Gamma$; that @{term:def:group/group} is $\gent$ (@prop:sterk-group-identification(1)), so the statement transfers to $\gent$.
Sterk compares this with full-group transitivity [@Nam85, Theorem 2.13]. Part (1) also implies @thm:coble-heegner-line-unique.
:::

::: {.proof}

Sterk's root set, @{term:def:group/group} and vectors agree with those in (1)--(2), as follows.

(i) @{term:def:lattice/initial-lattice} and signs. By [@Ste91, 1.3] the K3 @{term:def:lattice/lattice} is $L = \mathbf H^{\oplus 3}\oplus E_8(-1)^{\oplus 2}$ with the @{term:def:enriques-surface/enriques-involution} $I\colon (m,m',h)\mapsto (m',m,-h)$, and its anti-invariant @{term:def:lattice/lattice} is
$$
L_- = \theset{(m,-m,h) \st m\in M,\ h\in\mathbf H} \cong \mathbf H\oplus M(2) = \mathbf H\oplus\mathbf H(2)\oplus E_8(-2)
$$
for $M = \mathbf H\oplus E_8(-1)$, of @{term:def:signature} $(2,10)$ [@Ste91, 1.3, 1.4].
That is $\ten = U\oplus U(2)\oplus E_8(2)$ summand by summand, with the same signs: $\mathbf H = U$, and $E_8(-2)$ is the negative-definite $E_8$ with its form doubled, which is $E_8(2)$ for the $E_8$ of @def:enriques-lattice, @{term:def:definiteness/negative-definite} as that definition says and as [@AEGS25, §2.3] repeats, where the same @{term:def:lattice/lattice} is written $T_\En = (12,10,0)_2$.
$R_-$ is the set of $(-2)$ vectors of $\ten$ and the class of vectors in @qst:coble_root_orbit_uniqueness is the same class on both sides.

(ii) @{term:def:group/initial-group}. Sterk's $\Gamma$ is the @{term:def:codomain-of-a-map/image} in $\Orth(L_-)$ of
$$
\theset{g\in\Orth(L) \st g\circ I = I\circ g,\quad g(e+f, e+f, 0) = (e+f, e+f, 0)},
$$
where $e+f\in L_+ = M(2)$ has square $4$ [@Ste91, §2], and [@Ste91, Prop. 2.7] characterises it as the set of isometries whose discriminant action @{term:def:group-orbit/preserves} the two summands $\tfrac12\mathbf H(2)/\mathbf H(2)$ and $\tfrac12 E_8(-2)/E_8(-2)$ of $L_-^*/L_-$.
Read on $\ten$ these are the definition of $\gent$ [@AEGS25, Def. 2.6] and its description by the summands $A_{U(2)}$ and $A_{E_8(2)}$ of $A_{\ten}$, which is @prop:sterk-group-identification(1), (2).
The @{term:def:index} of $\Gamma$ in $\Orth(\ten)$ is $2^7\cdot17\cdot31=67\,456$ [@Ste91, Remark 2.12] (@prop:gamma-en-two-index).

**(iii) The class of vectors.** A $(-2)$ vector is @{term:def:saturation/primitive}: if $\alpha = k\beta$ with $\abs{k}\geq 2$, then $\alpha^2 = k^2\beta^2$ is divisible by $4$, the @{term:def:lattice/lattice} being @{term:def:even-bilinear-form/even}.
Hence the set in (2) is a subset of $R_-$ that contains $\delta$ (@lem:coble-heegner-vector) and is $\gent$-invariant, since an isometry carries $\alpha^{\perp\ten}$ to an isometric @{term:def:lattice/lattice}; so it equals $R_-$ as soon as $R_-$ is one @{term:def:group-orbit/orbit}, and (2) follows from (1).

**Integral discriminant-kernel transitivity.** Apply @thm:stable-roots-of-doubled-unimodular-summand to $L_-=U\perp E(2)$ with $E=U\perp E_8$ @{term:def:even-lattice/even} unimodular of @{term:def:signature} $(1,9)$. This gives $\delta^{\perp L_-}\cong I_{2,9}(2)$, and transitivity on the actual vectors of square $-2$ under $\ker\rho_{L_-}$. Since $\gent$ is the discriminant preimage of the block @{term:def:group-orbit/stabilizer}, it contains this @{term:def:kernel-cokernel}. This proves (1) and hence (2). Sterk's conclusion thus follows also from Allcock's Lemma 1 (arXiv:math/9905166, manuscript p. 2) and Nikulin's Theorem 3.6.3 (printed pp. 144--145).
:::

::: {.remark #rmk:coble-root-orbit-uniqueness-conventions title="Lattice, group and period-domain conventions"}


The sign: the set is $\theset{x \st x^2 = -2}$ and not $\theset{x \st x^2 = 2}$, on $L_- = \mathbf H\oplus\mathbf H(2)\oplus E_8(-2)$, which is $\ten$ with the signs of @def:enriques-lattice and of [@AEGS25, §2.3].
The @{term:def:group/group}: Sterk's $\Gamma$ is $\gent$, of @{term:def:index} $67\,456$ in $\Orth(\ten)$.
The vectors: they are vectors of the @{term:def:lattice/lattice} and not lines, and not classes modulo $\ten$, so (1) is the statement @thm:coble-heegner-line-unique gives only after projectivising.

Sterk's $\Omega_-$ is the union of the two components of the @{term:def:hsd-period-domain/period-domain}, and $\Gamma$ contains the isometry $-\id_{\mathbf H}\oplus\id$ interchanging them [@Ste91, Rem. 2.9], whereas $\bD(\ten)$ is one component (AEGS 2025, Def. 2.5).
That element is $\sigma_U = -\id_U\oplus\id_{U(2)}\oplus\id_{E_8(2)}$, which acts trivially on $A_{\ten}$ because $U$ is unimodular, so it lies in $\ker\rho\subseteq\gent$ (@prop:sterk-group-identification(2)) and the two descriptions of the @{term:def:group/group} agree on it.
The @{term:def:group-orbit/orbit} statement is about the action on the @{term:def:lattice/lattice}, so it is unaffected by which of the two quotients of the @{term:def:hsd-period-domain/period-domain} one forms.
:::

## Restriction from the degree-two Enriques group

::: {.definition #def:gamma-co-en title="The Enriques restriction and its positive subgroup" defines="$R_{\gent}^{+}$"}

For the Heegner vector $\delta$ of @lem:coble-heegner-vector, use the restriction @{term:def:codomain-of-a-map/image} $R_{\gent}\leq\Orth(T_\Co)$ of @def:gamma-co-groups(4). Its subgroup @{term:def:gamma-co-en} acting on the chosen @{term:def:hsd-period-domain/period} component is
$$
R_{\gent}^{+}=R_{\gent}\cap\Orth^+(T_\Co).
$$
:::

::: {.proposition #prop:coble-root-line-restriction title="Vector and line stabilizers have the same restriction image"}

Restriction to $\delta^\perp=T_\Co$ gives
$$
\operatorname{im}\qty{\operatorname{Stab}_{\gent}(\ZZ\delta)\to\Orth(T_\Co)}
=R_{\gent}.
$$
The @{term:def:group/group} $R_{\gent}$ is not contained in $\Orth^+(T_\Co)$, and $R_{\gent}^{+}$ is not the @{term:conv:stable-subgroup/stable} @{term:def:group/group} $\widetilde\Orth^+(T_\Co)$.
:::

::: {.proof}

The @{term:def:reflection-in-a-vector/reflection} $s_\delta$ belongs to $\gent$: it acts trivially on the discriminant of $T_\En$, since $\delta$ lies in its unimodular $U$ summand. It restricts to the identity on $\delta^\perp$. If $g\delta=-\delta$, then $s_\delta g$ fixes $\delta$ and has the same restriction as $g$. This proves equality with the vector-stabilizer @{term:def:codomain-of-a-map/image} defining $R_{\gent}$.

The @{term:def:reflection-in-a-vector/reflection} $s_\zeta$ in the square-two vector $\zeta=u+w$ fixes $\delta$, acts trivially on the discriminant, and reverses the @{term:def:hsd-period-domain/period} component. Thus $s_\zeta|_{T_\Co}\in R_{\gent}\setminus\Orth^+(T_\Co)$. For a root $r$ of the $E_8(2)$ summand, $r^2=-4$ and $s_r$ is integral, @{term:def:group-orbit/preserves} the component and the discriminant summands, and fixes $\delta$; hence $s_r|_{T_\Co}\in R_{\gent}^{+}$. Choose an adjacent root $r'$ with $(r,r')=-2$. Then $r'/2\in T_\Co^\vee$ and
$$
s_r(r'/2)-r'/2=-r/2\notin T_\Co.
$$
Its discriminant action is nontrivial, so it is outside the @{term:conv:stable-subgroup/stable} @{term:def:group/group}. These are the @{term:def:reflection-in-a-vector/reflection} criteria of @prop:gamma-co-reflective-set.
:::

The universal degree-two monodromy is
$\Gamma_{\Co,2}=R_{\gent}^{+}$ by @thm:gamma-co-is-the-stack-monodromy.

::: {.proposition #prop:gamma-en-two-gluing title="Discriminant description of $\gent$"}

Let $\sen = U(2)\oplus E_8(2)$ and $\ten$ be the invariant and coinvariant @{term:def:lattice/lattices} of the @{term:def:enriques-surface/enriques-involution} on $\lkt$, and let
$$
\gamma\colon A_{\sen}\iso A_{\ten},
\qquad
q_{\ten}\circ\gamma = -q_{\sen}
$$
be the gluing anti-isometry supplied by the embedding-gluing description (@cons:embedding-gluing-data) for the @{term:def:primitive-embedding} $\sen\injects\lkt$ with complement $\ten$.
Then
$$
\gent
= \theset{\,
g_T\in\Orth(\ten)
\;\middle|\;
\exists\, g_S\in\Orth(\sen) \text{ with } g_S(h) = h
\textand \bar g_T\circ\gamma = \gamma\circ\bar g_S
\,}
,
$$
where $h = e + f\in U(2) = \sdp\iscontainedin \sen$ is the degree-$2$ @{term:def:polarization-vector}, with $e^2 = f^2 = 0$ and $e\cdot f = 2$, so that $h^2 = 4$ [@AEGS25 Def. 2.5 and Def. 2.6].
Equivalently, the @{term:def:codomain-of-a-map/image} of $\gent$ in $\Orth(q_{\ten})$ is the $\gamma$-transport of the @{term:def:codomain-of-a-map/image} of $\Stab_{\Orth(\sen)}(h)$ in $\Orth(q_{\sen})$.
:::

::: {.proof}

By definition $\gent$ is the @{term:def:codomain-of-a-map/image} in $\Orth(\ten)$ of the isometries of $\lkt$ that commute with $\Ien$ and fix $h$ [@AEGS25 Def. 2.6].
An isometry of $\lkt$ commuting with $\Ien$ is the same as a pair $(g_S, g_T)\in\Orth(\sen)\times\Orth(\ten)$ preserving the two eigenlattices, and by Nikulin's gluing theorem (@thm:nikulin-gluing) such a pair extends over the @{term:def:overlattice} $\lkt$ of $\sen\oplus \ten$ exactly when it @{term:def:group-orbit/preserves} the graph of $\gamma$, that is when $\bar g_T\circ\gamma = \gamma\circ\bar g_S$.
The @{term:def:numerical-polarization/polarization} $h$ lies in $\sen$, so the condition $g(h) = h$ on $\lkt$ is the condition $g_S(h) = h$.
:::

::: {.question #qst:enriques-polarization-ambient-lattice title="Can a polarization be absorbed into a change of ambient lattice?"}

Let $\iota$ be an @{term:def:enriques-surface/enriques-involution} on the K3 @{term:def:lattice/lattice} $\Lambda$, and $h$ the @{term:def:saturation/primitive} invariant class of square four pulled back from a @{term:def:numerical-polarization} of @{term:def:numerical-polarization/degree} two. Replace $\Lambda$ by $K=h^\perp$ *before* taking the centralizer of $\iota$. What happens to the @{term:def:period-map/period} @{term:def:lattice/lattice}, and what happens to the @{term:def:group/group} acting on it?

The anti-invariant @{term:def:lattice/lattice} $T=\ker(1+\iota)$ is unchanged, @{term:def:even-lattice/even} integrally. For $x\in T$, the identity $(x,h)=(\iota x,\iota h)=-(x,h)$ gives $x\in K$. For the @{term:def:group/groups}, restriction gives
$$
\{g\in O(\Lambda):g\iota=\iota g,\ g(h)=h\}
\longrightarrow C_{O(K)}(\iota|_K)\longrightarrow O(T).
$$
An isometry in the middle @{term:def:group/group} lifts fixing $h$ precisely when it acts trivially on $A_K$. Indeed $\Lambda$ is unimodular, so the glue of $\ZZ h\perp K$ is the graph of an anti-isometry of the full @{term:def:metric-dual/discriminant-groups} (@cor:lifting-unimodular). The extension @{term:def:commutative-diagram/commutes} with $\iota$ because it does so on the finite-index sum.

Do the two @{term:def:group/groups} have the same @{term:def:codomain-of-a-map/image} on $T$? Here $A_K\cong\ZZ/4$, since $h^2=4$. An element $g$ of the middle @{term:def:group/group} acts there by $+1$ or $-1$. In the latter case multiply it by $(-\id_K)\iota|_K$. This factor acts by $-1$ on $A_K$, since $\iota$ extends fixing $h$, and it acts by $+1$ on $T$, since $\iota|_T=-\id_T$. Thus the corrected element extends and has exactly the same restriction to $T$. The integral @{term:def:codomain-of-a-map/images} coincide, hence so do their actions on either chosen @{term:def:hsd-period-domain/period} component after restricting to its @{term:def:group-orbit/stabilizer}. The extension condition still distinguishes isometries of $K$ itself. Compare @prop:polarization-stabilizer-enriques.
:::

::: {.proposition #prop:polarization-stabilizer-enriques title="The integral stabilizer of the degree-$2$ polarization"}

Write $\sen = C(2)$ with $C = U\oplus E_8$ @{term:def:even-lattice/even} unimodular of @{term:def:signature} $(1,9)$, and let $h\in \sen$ be the @{term:def:numerical-polarization/polarization} vector of the discriminant description of $\gent$ (@prop:gamma-en-two-gluing), so that $h = u_0 + w_0$ for a @{term:def:based-module} $u_0, w_0$ of the $U$ summand of $C$ with $u_0\cdot w_0 = 1$.
After identifying $\Orth(\sen)=\Orth(C)$, restriction to $h^{\perp C}$ gives an @{term:def:isomorphism-of-objects/isomorphism}
$$
\Stab_{\Orth(\sen)}(h)
\;\iso\;
\Orth\qty{\generators{-2}\oplus E_8}
= \theset{\pm 1}\times W(E_8)
,
$$
of order $2\abs{W(E_8)} = 1\,393\,459\,200$, and the element $\id_U\oplus(-\id_{E_8})$ lies in the @{term:def:kernel-cokernel} of the reduction $\Stab_{\Orth(\sen)}(h)\to\Orth(A_{\sen}, q_{\sen})$.
:::

::: {.proof}

Twisting does not change the isometry @{term:def:group/group}, so $\Orth(\sen) = \Orth(C)$ and $\Stab_{\Orth(\sen)}(h) = \Stab_{\Orth(C)}(h)$.
Computing in $C$, one has $h^2 = 2$ and $h^{\perp C} = \ZZ(u_0 - w_0)\oplus E_8$ with $(u_0-w_0)^2 = -2$, so $h^{\perp C}\cong\generators{-2}\oplus E_8$.
An isometry fixing $h$ @{term:def:group-orbit/preserves} $h^{\perp C}$, giving the restriction homomorphism, which is @{term:def:injective-map/injective} because $C_\QQ = \QQ h\oplus (h^{\perp C})_\QQ$.
It is surjective: $A_{h^{\perp C}}\cong A_{\generators{-2}}\cong\ZZ/2\ZZ$ has trivial @{term:def:endomorphism-monoid/automorphism-group}, so every isometry of $h^{\perp C}$ @{term:def:group-orbit/preserves} the gluing class of the index-two @{term:def:overlattice} $C$ of $\ZZ h\oplus h^{\perp C}$ and extends over $C$ fixing $h$, by Nikulin's gluing theorem (@thm:nikulin-gluing).
The @{term:def:lattice/lattice} $\generators{-2}\oplus E_8$ is @{term:def:definiteness/negative-definite} and generated by its $(-2)$ vectors, whose @{term:def:root-system-base/root-system} is $A_1\oplus E_8$; no isometry mixes summands of different @{term:def:rank-of-free-module/ranks}, so its isometry @{term:def:group/group} is $\Orth(\generators{-2})\times\Orth(E_8) = \theset{\pm1}\times W(E_8)$.

For the last claim, $\id_U\oplus(-\id_{E_8})$ fixes $h\in U$ and acts on $A_{\sen}\cong C/2C$ as in @prop:twisted-unimodular-discriminant, by the identity on $U/2U$ and by $x\mapsto -x\equiv x$ on $E_8/2E_8$.
:::

::: {.lemma #lem:gco-orbit-transfer title="The $G_\Co$ action on the $S_\En$ summand"}

By @prop:tco-as-twist $T_\Co = B(2) = \generators{2}\oplus U(2)\oplus E_8(2)$, so $T_\Co = \generators{\zeta}\perp S_\En$ with $\zeta^2 = 2$ and $S_\En = U(2)\oplus E_8(2)$, and discriminant forms add over @{term:def:orthogonal-sum/orthogonal-sums}:
$$
A_{T_\Co} = A_{\generators{2}}\perp A_{S_\En},
\qquad
q_{T_\Co} = q_{\generators{2}} + q_{S_\En},
$$
with $q_{\generators{2}}$ taking the value $\tfrac12$ on the nonzero class and $q_{S_\En}$ taking values in $\ZZ/2\ZZ$.
Then the @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$ are exactly the classes whose $A_{\generators{2}}$-coordinate vanishes, and they number $528$, the same as the @{term:def:descent-class/isotropic-classes} of $A_{S_\En}$.
Each of the nine @{term:def:group/group} generators of $G_\Co$ is the @{term:def:reflection-in-a-vector/reflection} in a vector of $S_\En$, hence fixes $\zeta$, @{term:def:group-orbit/preserves} the splitting, and acts on $A_{T_\Co}$ as $\id\oplus\rho_{S_\En}(g_i)$.
Consequently the @{term:def:group-orbit/orbits} of $G_\Co$ on the @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$ are its @{term:def:group-orbit/orbits} on the @{term:def:descent-class/isotropic-classes} of $A_{S_\En}$, with the same sizes.
:::

::: {.proof}

The splitting is the one displayed; $q_{\generators{2}}(\tfrac12\zeta) = \tfrac14\zeta^2 = \tfrac12$, and the values of $q_{S_\En}$ are integers.
A class $(a, y)$ with $a\in\{0,1\}$ has $q_{T_\Co}(a,y) = \tfrac{a}{2} + q_{S_\En}(y)$, which vanishes in $\QQ/2\ZZ$ only if $a = 0$ and $q_{S_\En}(y) = 0$: for $a = 1$ it would require $q_{S_\En}(y) = -\tfrac12$, and no class of $A_{S_\En}$ has that value.
So the @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$ are the @{term:def:descent-class/isotropic-classes} of $A_{S_\En}$ with first coordinate $0$, and their number is the one recorded for $A_{S_\En}$.
The nine vectors generating $G_\Co$ are $u_0 - w_0$ and the eight simple roots of $E_8(2)$ (@prop:polarization-stabilizer-enriques), all of them in the $S_\En$ summand, hence @{term:def:orthogonal-complement/orthogonal} to $\zeta$; so each @{term:def:reflection-in-a-vector/reflection} fixes $\zeta$ and acts as $\id\oplus\rho_{S_\En}(g_i)$ on the discriminant module.
An @{term:def:group-orbit/orbit} of $G_\Co$ on $A_{T_\Co}$ therefore stays in its first coordinate, and on the first coordinate $0$ it is an @{term:def:group-orbit/orbit} on $A_{S_\En}$.
:::

::: {.theorem #thm:coble-heegner-finite-orbits title="The finite image and its isotropic orbits"}

With the notation of @prop:polarization-stabilizer-enriques and @lem:coble-heegner-vector:

1. the @{term:def:codomain-of-a-map/image} of the integral @{term:def:group-orbit/stabilizer} in the @{term:def:metric-dual/discriminant-group},
   $$
   G \definedas \im\qty{\Stab_{\Orth(\sen)}(h)\to\Orth(A_{\sen}, q_{\sen})}
   ,
   $$
   has order $\abs{W(E_8)} = 696\,729\,600$, and is generated by the @{term:def:codomain-of-a-map/images} of the swap of the two @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors $u_0, w_0$ of the $U$ summand of $C$, which fixes $h$, and of the @{term:def:reflection-in-a-vector/reflections} in the simple roots of the $E_8$ summand;

2. the corresponding @{term:def:group/group} $G_\Co\leq\Orth(A_{T_\Co}, q_{T_\Co})$, obtained by transporting $G$ along $\gamma$ and restricting to the Coble Heegner complement $\delta^{\perp\ten} = T_\Co$, has order $\abs{W(E_8)}$ and acts on the $528$ @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$ with @{term:def:group-orbit/orbit} [lengths]{.other-sense}
   $$
   [\,1,\ 2,\ 120,\ 135,\ 270\,]
   ;$$

3. let $c\in A_{T_\Co}$ be the class of the transported @{term:def:numerical-polarization/polarization}, the @{term:def:codomain-of-a-map/image} of the class $[h/2]\in A_{\sen}$ under $\gamma$; the finite @{term:def:group-orbit/stabilizer} $H\definedas\Stab_{\Orth(q_{T_\Co})}(c)$ has order $94\,755\,225\,600$, contains $G_\Co$ with @{term:def:index} $136$, and acts on the same $528$ @{term:def:descent-class/isotropic-classes} with @{term:def:group-orbit/orbit} [lengths]{.other-sense} $[\,1,\ 255,\ 272\,]$.
:::

::: {.proof}

Let $A^0\subset A_{T_\Co}$ be the index-$2$ subgroup of @prop:coble-discriminant-group, identified with $A_{\ten}$ as in the proof of @prop:gamma-co-in-heegner-group.
An @{term:def:descent-class/isotropic-class} has $q_{T_\Co} = 0\in\ZZ/2\ZZ$, so it lies in $A^0$, and restriction to $A^0$ is an @{term:def:isomorphism-of-objects/isomorphism} $\Orth(q_{T_\Co})\iso\Orth(q_{T_\Co}|_{A^0})$ by @prop:coble-discriminant-group.
The forms $q_{\sen}$ and $q_{T_\Co}|_{A^0}$ take values in $\ZZ/2\ZZ$, where $-1 = 1$, so the anti-isometry $\gamma\colon A_{\sen}\iso A^0$ is an isometry.
Conjugation by $\gamma$ therefore carries $G$ to $G_\Co$, the @{term:def:group-orbit/stabilizer} of $[h/2]$ to $H$, and the @{term:def:descent-class/isotropic-classes} of $A_{\sen}$ to those of $A_{T_\Co}$.
So all three items may be computed on $A_{\sen} = A_{U(2)}\perp A_{E_8(2)}$, and since $\gamma$ is a bijection, $\abs{G_\Co} = \abs{G}$.

(1) By @prop:polarization-stabilizer-enriques, $\Stab_{\Orth(\sen)}(h) = \theset{\pm1}\times W(E_8)$.
The first factor is generated by the @{term:def:reflection-in-a-vector/reflection} $s_{u_0-w_0}$, which in $C$ sends $u_0$ to $u_0 + \qty{u_0\cdot(u_0-w_0)}(u_0-w_0) = w_0$ and so is the swap $u_0\leftrightarrow w_0$; the second is generated by the @{term:def:reflection-in-a-vector/reflections} in the simple roots of $E_8$.
So the @{term:def:codomain-of-a-map/images} of these isometries generate $G$, and $\abs{G} = \abs{W(E_8)}$ is the last step of the proof of @prop:gamma-co-heegner-strict.
Each of these isometries @{term:def:group-orbit/preserves} the splitting $A_{\sen} = A_{U(2)}\perp A_{E_8(2)}$, so $G\leq P\definedas\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$; by @prop:gamma-cong-eq-heegner(1), $\abs{P} = \abs{W(E_8)} = \abs{G}$, hence $G = P$.

(2) By the proof of @prop:gamma-cong-eq-heegner(1), $q_{U(2)}$ takes the values $0, 0, 1$ on the nonzero classes $[u_0/2]$, $[w_0/2]$, $[h/2]$, and $\Orth(q_{U(2)})$ has the @{term:def:group-orbit/orbits} $\theset{0}$, $\theset{[h/2]}$ and $\theset{[u_0/2], [w_0/2]}$.
By the proof of @prop:coble-q-fibers, $q_{E_8(2)}$ is a @{term:def:polarization/nondegenerate} quadratic form of plus type on the $8$-dimensional $\bF_2$-space $E_8/2E_8$ with $136$ zeros, so it has $135$ nonzero singular vectors and $256 - 136 = 120$ [nonsingular]{.other-sense} vectors.
Witt's extension theorem, applied as in the proof of @thm:coble-isotropic-class-orbits, makes $\Orth(q_{E_8(2)})$ transitive on each of these two sets; its @{term:def:group-orbit/orbits} are $\theset{0}$, the $135$ nonzero singular vectors and the $120$ [nonsingular]{.other-sense} vectors.
The @{term:def:group-orbit/orbits} of the product $P$ on $A_{U(2)}\perp A_{E_8(2)}$ are the products of these @{term:def:group-orbit/orbits}, and a class $(a,y)$ is @{term:def:isotropic-subspace/isotropic} exactly when $q_{U(2)}(a) = q_{E_8(2)}(y)$.
The @{term:def:isotropic-subspace/isotropic} @{term:def:group-orbit/orbits} are therefore

| $a$ | $y$ | @{term:def:group-orbit/orbit} [length]{.other-sense} |
| --- | --- | --- |
| $0$ | $0$ | $1$ |
| $[u_0/2]$ or $[w_0/2]$ | $0$ | $2$ |
| $[h/2]$ | [nonsingular]{.other-sense} | $120$ |
| $0$ | nonzero singular | $135$ |
| $[u_0/2]$ or $[w_0/2]$ | nonzero singular | $2\cdot 135 = 270$ |

and their [lengths]{.other-sense} sum to $528$, the number of @{term:def:descent-class/isotropic-classes} in @prop:coble-q-fibers.

(3) $G$ fixes $[h/2]$, since it is the @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} of $h$, so $G_\Co\leq H$.
The class $c$ has $q_{T_\Co}(c) = -q_{\sen}([h/2]) = -1 = 1$ in $\ZZ/2\ZZ$.
The classes of $A_{T_\Co}$ with $q_{T_\Co} = 1$ lie in $A^0$ and are the $496$ classes of the @{term:def:injective-map/fiber} $\inverseof{Q}(2)$ of @prop:coble-q-fibers.
The form $q_{T_\Co}|_{A^0}\cong q_{E_{10}(2)}$ is @{term:def:polarization/nondegenerate}, so by Witt's extension theorem $\Orth(q_{T_\Co})$ is transitive on these $496$ classes, and by @prop:coble-discriminant-group
$$
\abs{H} = \frac{46\,998\,591\,897\,600}{496} = 94\,755\,225\,600,
\qquad
[H:G_\Co] = \frac{94\,755\,225\,600}{696\,729\,600} = 136
.$$
For the @{term:def:group-orbit/orbits}, work in $A_{\sen}$ with $c = [h/2]$.
A nonzero @{term:def:descent-class/isotropic-class} $x$ is not $[h/2]$, because $q([h/2]) = 1$, so $x$ and $[h/2]$ span a plane, whose quadratic form is fixed by $q(x) = 0$, $q([h/2]) = 1$ and the value $b(x, [h/2])\in\theset{0,\tfrac12}$.
By Witt's extension theorem, two nonzero @{term:def:descent-class/isotropic-classes} with the same value of $b(x,[h/2])$ are exchanged by an isometry fixing $[h/2]$, so the nonzero @{term:def:descent-class/isotropic-classes} form at most two $H$-orbits, indexed by that value.
For $x = (a,y)$ one has $b(x,[h/2]) = b(a,[h/2])$, which is $0$ for $a\in\theset{0,[h/2]}$ and $\tfrac12$ for $a\in\theset{[u_0/2],[w_0/2]}$, because distinct nonzero classes of $A_{U(2)}$ pair to $\tfrac12$.
By the table in (2), the first value occurs on $135 + 120 = 255$ classes and the second on $2 + 270 = 272$ classes, so the $H$-orbits have [lengths]{.other-sense} $1$, $255$ and $272$.
:::

::: {.corollary #cor:coble-heegner-orbit-refinement title="Refinement of the two orbit decompositions"}

In the notation of @thm:coble-heegner-finite-orbits, the $H$-orbit of [length]{.other-sense} $255$ is the union of the $G_\Co$-orbits of [lengths]{.other-sense} $135$ and $120$, and the $H$-orbit of [length]{.other-sense} $272$ is the union of those of [lengths]{.other-sense} $2$ and $270$.
For an @{term:def:descent-class/isotropic-class} $x$ whose $G_\Co$-orbit has [length]{.other-sense} $n$ and whose $H$-orbit has [length]{.other-sense} $m$,
$$
[\Stab_H(x):\Stab_{G_\Co}(x)] = \frac{136\,n}{m},
$$
which is $1$ for $n = 2$, $135$ for $n = 270$, $72$ for $n = 135$ and $64$ for $n = 120$.
:::

::: {.proof}

The first claim is the last step of the proof of @thm:coble-heegner-finite-orbits(3).
For the indices, $\abs{\Stab_H(x)} = \abs{H}/m$ and $\abs{\Stab_{G_\Co}(x)} = \abs{G_\Co}/n$, and $\abs{H}/\abs{G_\Co} = 136$.
The four values are $136\cdot 2/272 = 1$, $136\cdot 270/272 = 135$, $136\cdot 135/255 = 72$ and $136\cdot 120/255 = 64$.
:::
