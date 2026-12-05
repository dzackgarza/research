# The relative node-branch scheme and its ordered variant

## Scope

This is a self-contained local lemma for the one-node invariant-$(4,4)$ construction. It does **not** attempt the global quadric reconstruction or the full enhancement classification. Its purpose is to make the expressions “the two branches”, “ordered branches”, and “normalization of the branch curve” precise over an arbitrary base, including a nonreduced locally Noetherian complex base.

The main conclusion is that the unordered pair of branches is canonical and finite étale of degree two. Ordering the branches is a genuine additional finite étale choice. An isomorphism preserves the unordered pair automatically, but lifts to ordered-branch data exactly when it fixes both sections of the branch scheme.

## 1. Exact hypotheses

Let $B$ be a scheme over $\mathbf Z[1/2]$ (a complex scheme suffices; local Noetherianity is not needed for the local algebra). Let $p:Z\to B$ be smooth, separated, and of finite presentation, of relative dimension two, and let $\sigma:B\to Z$ be a section. Let $C\subset Z$ be a relative effective Cartier divisor, flat over $B$, with $C\to B$ locally of finite presentation.

Assume the following along $\sigma$.

**(N1) Scheme-theoretic double incidence.** The section $\sigma$ factors through $C$, and the relative equation of $C$ has zero linear term along $\sigma$. Equivalently, locally on $Z$,
$$\mathcal I_C\subset \mathcal I_\sigma^2.$$

Choose coordinates $x,y$ normal to $\sigma$. Thus locally $C$ has equation
$$f=q_2(x,y)+h,\qquad h\in(x,y)^3,$$
where, modulo $\mathcal I_\sigma$,
$$q_2=a_0x^2+2b_0xy+c_0y^2,\qquad a_0,b_0,c_0\in\mathcal O_B.$$
More invariantly, $q_2$ is a binary quadratic form on the rank-two conormal bundle $\mathscr N=\mathcal I_\sigma/\mathcal I_\sigma^2$, with values in the line in which the equation of $C$ takes values.

**(N2) Ordinary-node tangent cone.** The discriminant
$$\delta=b_0^2-a_0c_0$$
is a unit. Equivalently, $q_2$ is nondegenerate on every geometric fibre.

Away from $\sigma$, assume **(N3)** $C\to B$ is smooth. If $C$ is proper over $B$, this permits the global properness and fibrewise-normalization conclusions below.

Conditions (N1)–(N2) are stronger than saying that every geometric fibre has an ordinary node at $\sigma$: they impose the incidence and the linear term scheme-theoretically. This distinction is essential; see §6.

## 2. Statement

Let
$$\beta:\widetilde Z=\operatorname{Bl}_{\sigma(B)}Z\longrightarrow Z$$
with exceptional divisor $E$. Then $\beta$ is an isomorphism off $\sigma$, $\widetilde Z\to B$ is smooth, and $E\simeq\mathbf P(\mathscr N)$. Define the strict transform and branch scheme by
$$\widetilde C=\beta^*C-2E,\qquad \operatorname{Br}=\widetilde C\cap E.$$

Under (N1)–(N3):

1. $\widetilde C$ is a relative effective Cartier divisor on $\widetilde Z$ and is smooth over $B$. Its local equation is obtained by dividing $f$ by the square of the exceptional coordinate. The morphism $\nu:\widetilde C\to C$ is an isomorphism off $\sigma$, and $\nu^{-1}(\sigma)=\operatorname{Br}$ scheme-theoretically.
2. $\operatorname{Br}\to B$ is finite étale of rank two. On the $x$-chart, with $y=xv$, it is locally cut out on $E$ by
   $$q_x(v)=\bar a_0+2\bar b_0v+\bar c_0v^2.$$
   Nondegeneracy makes $q_x$ and $q_x'$ generate the unit ideal at its zeros.
3. These constructions commute with **arbitrary** base change $T\to B$. If $C$ is proper over $B$, then $\widetilde C\to B$ is smooth and proper, $\nu$ is finite and surjective, and on every geometric fibre $\nu_b$ is the normalization of the nodal curve $C_b$ (and is an isomorphism away from its node).
4. After pullback to $\operatorname{Br}$ there is a canonical splitting
   $$\operatorname{Br}\times_B\operatorname{Br}
     \simeq \operatorname{Br}\sqcup\operatorname{Br}.$$
   Hence ordered branches exist after the finite étale cover $\operatorname{Br}\to B$. They need not exist over $B$.
5. An isomorphism $\Phi$ of the input data $(Z,C,\sigma)$ induces a canonical isomorphism $\operatorname{Br}(\Phi)$. It preserves unordered branch data automatically. Given two ordered sections $e_1,e_2:B\to\operatorname{Br}$, it preserves the ordering exactly when
   $$\operatorname{Br}(\Phi)\circ e_i=e_i\qquad(i=1,2).$$
   Thus the branch character on automorphisms is a homomorphism to the constant group $\mathbf Z/2$; the ordered-branch stabilizer is its kernel. This statement is local and scheme-theoretic, not merely a geometric-point calculation.

The word “normalization” in item 3 is deliberately fibrewise/relative. Smoothness over a nonnormal or nonreduced base does not imply that the total space is absolutely normal.

## 3. Proof of the local construction

The local structure of a closed immersion between smooth schemes gives ordinary blowup charts along $\sigma$; see Stacks [0FUE](https://stacks.math.columbia.edu/tag/0FUE) and [0FUT](https://stacks.math.columbia.edu/tag/0FUT). The latter identifies $E$ with the projectivized conormal bundle. In the $x$-chart one writes $y=xv$, and in the $y$-chart $x=yu$. Étale locally these charts are pulled back from $\operatorname{Bl}_0\mathbf A^2_B$, whose chart rings are the polynomial rings $\mathcal O_B[x,v]$ and $\mathcal O_B[y,u]$. These polynomial presentations visibly persist after arbitrary base change. Thus the blowup and its displayed charts also commute with arbitrary base change; no flat-base-change theorem is being used for that assertion.

By (N1), in the $x$-chart
$$\beta^*f=x^2F_x,\qquad
F_x=q_x(v)+xH_x(x,v),$$
where $q_x$ reduces on $E$ to the displayed quadratic polynomial. The other chart is analogous. At a point of $E\cap V(F_x)$ one has $q_x(v)=0$. Since $2$ is invertible, $q_x'=0$ gives $b_0+c_0v=0$; substituting this into $q_x=0$ then gives $a_0+b_0v=0$. Thus $(v,1)$ would be a nonzero kernel vector of the matrix $\left(\begin{smallmatrix}c_0&b_0\\b_0&a_0\end{smallmatrix}\right)$, whose determinant is $-\delta$. Since $\delta$ is a unit, no such common zero exists in any residue field. Hence $q_x'(v)$ is a unit at every point where $q_x(v)=0$, and therefore
$$\frac{\partial F_x}{\partial v}=q_x'(v)+x\frac{\partial H_x}{\partial v}$$
is also a unit there.

The Jacobian criterion for smoothness, in the standard-presentation form of Stacks [01V9](https://stacks.math.columbia.edu/tag/01V9), now proves smoothness of $V(F_x)$ over $B$ along $E$. In particular it is flat there. On each fibre $F_x$ is nonzero in the ambient surface, so the fibrewise relative-Cartier criterion [062Y](https://stacks.math.columbia.edu/tag/062Y) makes $V(F_x)$ a relative effective Cartier divisor.

To see that it is the strict transform, note first that the coefficients of $q_x$ generate the unit ideal: otherwise, in some residue field, all three would vanish, contradicting $\delta\ne0$. Consequently $q_x$ is a nonzerodivisor in $\mathcal O_B[v]$. (If it were a zero divisor, McCoy's theorem would give a nonzero scalar annihilating all its coefficients, impossible because their ideal is the unit ideal.) If $x^ng=F_xh$, reducing modulo $x$ gives $q_x\bar h=0$. Thus $h=xh_1$; cancelling $x$ and inducting on $n$ gives $g\in(F_x)$. Hence $(F_x)$ is saturated with respect to the exceptional coordinate and is exactly the strict-transform ideal. Away from $E$, $\beta$ is an isomorphism and $\widetilde C$ is smooth by (N3). This proves item 1 and the smoothness assertion.

On $E$, the equations of $\operatorname{Br}$ are $x=0$ and $F_x=0$, hence locally $q_x(v)=0$. At every point of this scheme $q_x'$ is a unit. The standard étale form of the Jacobian criterion, Stacks [02GU](https://stacks.math.columbia.edu/tag/02GU), therefore gives étaleness (and, in particular, flatness). Moreover $\operatorname{Br}$ is closed in $E$ and hence projective over $B$. It is quasi-finite, so finite. Every geometric fibre consists of the two distinct zeros of the nondegenerate binary form $q_2$, each reduced by the derivative computation. The locally constant rank is therefore two, proving item 2.

All the displayed equations, the unit-discriminant condition, and the Jacobian arguments persist after arbitrary base change. Relative effective Cartier divisors flat over the base also base change correctly [056Q](https://stacks.math.columbia.edu/tag/056Q). This proves the first part of item 3.

If $C$ is proper, $\widetilde C$ is proper because it is closed in the projective blowup. The map $\nu$ is proper and has finite fibres, hence is finite. It is an isomorphism off $\sigma$, and its image also contains the points over $\sigma$ by item 2, so it is surjective. On any geometric fibre, $\widetilde C_b$ is smooth (hence locally normal), $\nu_b$ is finite, surjective, and an isomorphism away from the node, with the two points of $\operatorname{Br}_b$ over the node. It is therefore the normalization of $C_b$. This completes item 3.

## 4. Ordered branches, descent, and arrows

For item 4, consider $p_1,p_2:\operatorname{Br}\times_B\operatorname{Br}\to\operatorname{Br}$. The diagonal is a section $d$ of $p_1$. Since $p_1$ is finite étale, hence separated and unramified, $d$ is an open-and-closed immersion by Stacks [024T](https://stacks.math.columbia.edu/tag/024T). Let $U$ be its complement. Because the original cover has rank two, both projections $U\to\operatorname{Br}$ are finite étale of rank one, hence isomorphisms. The diagonal supplies one section of $p_1^*\operatorname{Br}$, and $U$ supplies the other. Their disjoint union is all of $p_1^*\operatorname{Br}$, proving the displayed splitting. The second projection followed by the inverse of $p_1|_U$ also gives the canonical “other branch” involution of $\operatorname{Br}$ over $B$.

The same argument shows that a finite étale degree-two cover has no automorphisms other than the identity and this involution, locally on the base. Thus the automorphism sheaf of the unordered pair is the constant $\mathbf Z/2$-sheaf. The branch character and the ordered-stabilizer assertion in item 5 are immediate: an arrow always induces an isomorphism of the intrinsic branch schemes, and fixing the ordered pair is precisely fixing its two sections. On a geometric point, the index of the ordered stabilizer in the full branch-preserving group is consequently the size (one or two) of that group's orbit on the two branches.

There is no additional descent obstruction for $\operatorname{Br}$ itself: it is constructed from the input by blowup, strict transform, and intersection, all compatible with base change, so it inherits any descent datum on the input. Ordered branches are two sections. If their pullbacks agree on the two projections of an fppf cover, they descend by descent for morphisms to the affine-over-$B$ scheme $\operatorname{Br}$; the splitting then descends because disjointness and covering by the two sections are fpqc-local. Without this compatibility only the unordered pair descends.

## 5. Application to the presented family and two explicit checks

In `thm:presented-universal-family`, take $C=\mathcal B$ and $\sigma=\Sigma$. Its ordinary-node equation belongs scheme-theoretically to $(x,y)^2$, its quadratic part has unit discriminant, and it is smooth away from $\Sigma$ on every geometric fibre; flatness and the fibre criterion give (N3). Thus the strict transform $\widetilde{\mathcal B}$ is smooth over the base. Under the theorem's identification $R\simeq\widetilde{\mathcal B}$, its two points over the node become
$$\operatorname{Br}=R\cap E\longrightarrow B$$
is finite étale of degree two. Equivalently, the exceptional $\mathbf P^1$-bundle carries a canonical unordered pair of marked branch points, which splits after pullback to $\operatorname{Br}$. This is all that is needed for relative branch/normalization language; it neither splits the exceptional conic nor chooses a pair of ordered branches globally.

Now consider the explicit accepted example
$$f_0=x^2+y^2+x^4+y^4+x^4y^4.$$
Its quadratic tangent cone is $x^2+y^2$. In the $x$-chart,
$$F_x=1+v^2+x^2(1+v^4+x^4v^4),\qquad y=xv,$$
so $\operatorname{Br}=\{1+v^2=0\}=\{\pm i\}$ in $\mathbf A^1_x\subset\mathbf P^1_x$.

The coordinate involution $g(x,y)=(-x,y)$ preserves $f_0$ and acts on the exceptional coordinate by $v\mapsto-v$. It therefore interchanges $i$ and $-i$: it preserves the unordered pair but neither ordered branch. Likewise $(x,y)\mapsto(y,x)$ acts by $v\mapsto v^{-1}$ and also interchanges them. In contrast, $(x,y)\mapsto(-x,-y)$ induces the identity on $\mathbf P^1_x$ and fixes both.

Consequently the retained involution $k=(-x,y,z)$ of the accepted nonpresented enhancement preserves the canonical unordered branch scheme, but cannot be an arrow of the same object with either choice of ordered branches retained. This is a statement about extra ordered-branch rigidification, not a contradiction to the full tuple arrows, which do not retain that extra choice.

For the deformation $f_t=f_0+t\,xy$, substitution under $g$ gives
$$f_t(-x,y)-f_t(x,y)=-2t\,xy.$$
Thus its scheme-theoretic fixed equalizer is $2t=0$, or $t=0$ over a complex base. Independently, the branch-check above explains the action of the exceptional involution at $t=0$. Neither computation is offered as the global nonflatness proof.

## 6. Why (N1) cannot be replaced by geometric-fibre nodality

Take $B=\operatorname{Spec}\mathbf C[\varepsilon]/(\varepsilon^2)$, $Z=\mathbf A^2_B$, $\sigma=(0,0)$, and
$$C=V(x^2+y^2+\varepsilon).$$
The unique geometric fibre is an ordinary node $x^2+y^2=0$, and $C$ is flat and relative Cartier over $B$. Nevertheless $\sigma$ does not factor through $C$ scheme-theoretically, since $f|_\sigma=\varepsilon\ne0$, and (N1) fails. After blowing up,
$$\beta^*f=x^2(1+v^2)+\varepsilon,$$
which cannot be divided by $x^2$ to produce the asserted strict-transform equation. This is exactly the sort of infinitesimal incidence obstruction that a fibre-only argument misses.

## 7. A nonsplit unordered pair

Finally, global ordered branches genuinely can fail to exist. Put $R=\mathbf C[u,u^{-1}]$, $B=\operatorname{Spec}R$, and, locally at the node,
$$C=V(x^2-u\,y^2)\subset\mathbf A^2_B.$$
All hypotheses (N1)–(N3) hold at $\sigma=(0,0)$. In the $x$-chart the branch algebra is
$$A=R[v]/(1-u v^2).$$
Setting $w=uv$ identifies it with $R[w]/(w^2-u)$. This is finite étale of rank two, but has no $R$-algebra map to $R$: such a map would give a square root of the Laurent monomial $u$, which does not exist already in $\mathbf C(u)$. Hence the unordered pair exists globally while no global ordering exists. Pulling back along $\operatorname{Spec}A\to B$ splits it, as item 4 predicts.

## 8. Source hypotheses actually used

The external facts used above were checked at their statements:

- Stacks [0FUE/0FUT](https://stacks.math.columbia.edu/tag/0FUT): closed immersion of schemes smooth over the base; smooth blowup and $E=\mathbf P(\mathscr N)$. The arbitrary-base-change assertion here was instead checked in the explicit polynomial charts, not inferred from the theorem's flat-base-change argument.
- Stacks [01V9](https://stacks.math.columbia.edu/tag/01V9): finite-presentation smoothness, including its standard-presentation Jacobian criterion.
- Stacks [02GU](https://stacks.math.columbia.edu/tag/02GU): finite-presentation étaleness, including the standard étale Jacobian criterion.
- Stacks [062Y](https://stacks.math.columbia.edu/tag/062Y): fibrewise Cartier criterion, with the locally-principal/finite-presentation and flatness hypotheses as stated.
- Stacks [056Q](https://stacks.math.columbia.edu/tag/056Q): arbitrary base change of an effective Cartier divisor flat over the base.
- Stacks [024T](https://stacks.math.columbia.edu/tag/024T): a section of an unramified morphism is an open immersion, a section of a separated morphism is a closed immersion; finite étale implies both hypotheses.

No assertion about absolute normalization over a nonreduced base, global splitting, full enhancements, or the quadric reconstruction follows from this lemma alone.
