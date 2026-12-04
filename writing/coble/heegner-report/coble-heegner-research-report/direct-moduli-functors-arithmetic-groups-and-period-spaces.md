# Direct moduli functors, arithmetic groups, and period spaces {#sec-moduli-groups}

## The resolved-cover moduli problem {#sec-cover-moduli}

The surface target is the functor of @def:coble-surface-family, with the chosen degree-two variant of @def:coble-family-degree-two where stated. The auxiliary direct construction retains further cover and involution data. The next two definitions fix those data on the one-node open locus over locally Noetherian complex schemes; they do not define all smooth Coble surfaces, and their relationship is @prob:cover-singular-equivalence.

::: {.definition #def:resolved-coble-cover-tuple title="Coble K3 covers with a second involution and a contraction" defines="$\mathfrak R_2$"}
Consider the groupoid over $B$ whose objects consist of an object $(q:X\to S,h_S)$ of $\mathcal K_2(B)$, a second involution $j\in\operatorname{Aut}_B(X)$, and a projective contraction $c:X\to X^\sharp$ over $B$ with the following properties. Write $\iota=\iota_{\Co}$ for the cover involution, $E$ for its ramification divisor and $h=q^*h_S$.

1. $X\to B$ is a smooth proper K3 family. The involutions $j$ and $\iota$ commute, $j^*$ is $-1$ on each fibre's holomorphic two-form, and $j^*h=h$. The divisorial fixed locus $R_X$ of $j$ is a relative effective Cartier divisor flat over $B$.
2. $X^\sharp\to B$ is flat and projective. On every geometric fibre, $c$ is the contraction of $E$ to one $A_1$ point and is an isomorphism elsewhere; no other ADE singularities are included in this definition.
3. The morphism $c$ is equivariant for both involutions, and $h$ is the pullback of a relatively ample class in $\operatorname{Pic}_{X^\sharp/B}(B)$. Thus the prescribed contraction exists in the family, rather than being inferred from fibrewise intersection numbers.
4. The induced involution on $S=X/\langle\iota\rangle$ preserves $h_S$ and its branch divisor.

Arrows are Cartesian isomorphisms of the families commuting with $q$, $c$, $\iota$ and $j$ and carrying $h_S$ and the indicated divisors to their counterparts. Pullback gives the functor on bases. A relative Picard class is the chosen polarization datum; a representing line bundle is additional data. Let $\mathfrak R_2$ denote the fppf stackification of this groupoid.
:::

The symbols $\iota_{\mathrm{dP}}$ and $\mch$ in the calculations below refer to $j$ and $h$. A marked object's chamber $\mcc$ is the image of its actual ample cone under that marking; its closure is the marked nef cone. This chamber is determined by the surface and the marking. Extra markings are defined in @def:coble-marking-change-group. Forgetting $j$, $c$ and a marking gives maps to the corresponding cover problem; for the map forgetting $j$ and $c$ the fibre structure is @prop:enriched-forgetful-two-fibres, while its essential image over an arbitrary base and the images of the further forgetful maps must still be determined. In particular, an integral lattice involution need not be induced by an automorphism of a given surface (@cor:no-del-pezzo-involution-coble-cover).

::: {.proposition #prop:enriched-forgetful-two-fibres title="The enriched forgetful map: its 2-fibres, and what a geometric-point statement does not give"}

Work over locally Noetherian complex schemes, and let
$$
F:\mathfrak R_2\longrightarrow\mathcal K_2,\qquad (q:X\to S,h_S,j,c)\longmapsto(q:X\to S,h_S),
$$
be the map of @def:resolved-coble-cover-tuple forgetting the second involution and the contraction, with the conventions of @def:coble-family-degree-two for its target. Over $\bC$ this is the functor of @thm:direct-projective-essential-image, whose item 1 already gives that it is faithful and that, on geometric points and isomorphism classes, its essential image is the objects of $\mathcal K_2^{\mathrm{an}}$ whose period lies in $O$. What that statement does not give is the fibre structure, which is the following.

1. *The 2-fibre at a complex point.* Let $Y\in\mathcal K_2^{\mathrm{an}}(\Spec\bC)$ have period in $O$. Then the 2-fibre $F^{-1}(Y)$ is the connected groupoid whose objects are the set $T(Y)$ of @prop:second-involution-fibre and whose automorphism group at $b\in T(Y)$ is $\im(\Aut(b)\to\Aut(Y))$; hence $F^{-1}(Y)$ is equivalent to the classifying groupoid of that group. The comparison $\Aut_{\mathfrak R_2}(b)\to\Aut_{\mathcal K_2}(Y)$ is injective with that image, of index $\abs{T(Y)}$, and is the band of the fibre.
2. *Fullness is exactly the singleton condition.* The comparison on isomorphism sheaves at $Y$ is surjective, that is every automorphism of $Y$ lifts to an enriched one, if and only if $T(Y)$ is a single point, that is if and only if $\Aut(Y)=\im(\Aut(b)\to\Aut(Y))$. When $\abs{T(Y)}>1$ an automorphism of $Y$ outside that image carries $(j,c)$ to a different pair and lifts to no arrow of $\mathfrak R_2$ at $b$; the index of (1) is then a genuine defect of fullness and not an artefact of the presentation.
3. *What the geometric-point statement does not give, for families.* Let $Y$ be an object of $\mathcal K_2$ over a complex base $B$, and for a geometric point $b$ of $B$ let $Y_b$ be its fibre. The fibre category of $F$ over $Y_b$ is $F^{-1}(Y_b)$; by (1) it is nonempty and connected exactly when the period of $Y_b$ lies in $O$, and empty otherwise by @thm:direct-projective-essential-image(1), so nothing is asserted about a geometric point whose period lies outside $O$. An object of $\mathfrak R_2$ over $Y$ is a section over $B$ of the stack in groupoids of pairs $(j,c)$ with the four properties of @def:resolved-coble-cover-tuple on the fibres of $Y$, and the fibre category of that stack at $b$ is $F^{-1}(Y_b)$: that is the whole of what (1) computes. A computation of fibre categories at geometric points does not decide the sections of a stack over a base, and none is produced here; in particular whether every $Y$ whose geometric fibres have period in $O$ carries an object of $\mathfrak R_2$ --- that is, whether the enriched essential image over an arbitrary base equals that locus --- is not determined by (1) and is left open, as is the corresponding statement for $\mathcal K_2^{\mathrm{an}}$ as a whole. Finally, an isomorphism of the underlying families on every geometric fibre is not by itself an isomorphism of enriched families: for a specified underlying isomorphism $\varphi:Y\to Y'$, a lift is a section over $B$ of the enriched Isom sheaf at the pair $(\xi,\xi')$ of object-sections, that is a morphism $\xi\to\xi'$ lying over $\varphi$, and not another object-section of the stack of pairs $(j,c)$. Item (2) is precisely the statement of when such a lift exists at a complex point, and no lift over a general base is constructed here.
4. *Not treated here.* The further forgetful maps to $\mathcal C_2$ and to $\mathcal V_2$, which forget the cover and the involution, the comparison with the moduli of all double covers of $Y\times S$ carrying a $\tau$-lift, and the excluded walls are @prob:cover-singular-equivalence, @prob:B21 and @rmk:direct-coverage-scope, and are not decided by (1)--(3).
:::

::: {.proposition #prop:enriched-essential-image-sections title="The essential image over a base: sections, their descent, and two bases where it is decided"}

Keep $F:\mathfrak R_2\to\mathcal K_2$ of @prop:enriched-forgetful-two-fibres, and for $Y\in\mathcal K_2(B)$ over a locally Noetherian complex base $B$ let $\mathcal J_Y$ be the stack in groupoids over $B$ whose objects over $B'\to B$ are the pairs $(j,c)$ on the fibres of $Y_{B'}$ with the four properties of @def:resolved-coble-cover-tuple, natural in $B'$, so that its fibre category $\mathcal J_Y(B')$ is the fibre category of $F$ over $Y_{B'}$. Then:

1. *The essential image is exactly the objects carrying a section.* An object of $\mathfrak R_2$ over $Y$ is by definition an element of $\mathcal J_Y(B)$, so $Y$ lies in the essential image of $F$ if and only if $\mathcal J_Y$ has a section over $B$, and the objects of $\mathfrak R_2$ over $Y$ are exactly those sections.
2. *The necessary condition and the period locus.* A section restricts to a section at every geometric point, so a necessary condition is that every geometric fibre of $Y$ have period in $O$: outside that locus every fibre category is empty, by @prop:enriched-forgetful-two-fibres(1) with @thm:direct-projective-essential-image(1). Hence the essential image is contained in the objects all of whose geometric fibres have period in $O$, and no object with a fibre of period outside $O$ lies in it.
3. *The criterion: local existence plus descent of the object.* Let $B'\to B$ be an fppf cover and $\xi'$ an object of $\mathfrak R_2$ over $Y_{B'}$. It descends to an object over $Y$ exactly when it carries a descent datum: an isomorphism $\varphi:\mathrm{pr}_1^*\xi'\to\mathrm{pr}_2^*\xi'$ over $Y_{B'\times_BB'}$ satisfying the cocycle on $B'\times_BB'\times_BB'$. Such a $\varphi$ is a section of the Isom sheaf $\underline{\mathrm{Isom}}(\mathrm{pr}_1^*\xi',\mathrm{pr}_2^*\xi')$ over $B'\times_BB'$, that is a morphism between the two object-sections — not a further object-section of $\mathcal J_Y$ — and by the stack property of $\mathfrak R_2$ an effective descent datum gives exactly one isomorphism class of sections over $B$. So on an arbitrary base the essential image consists of those $Y$ whose geometric fibres have period in $O$ and over which some fppf-local object carries such a compatible family of Isom-sheaf sections.
4. *Two bases where this is decided.* (a) For $B=\Spec\bC$ the answer is exact: $Y$ lies in the essential image if and only if its period lies in $O$, which is @thm:direct-projective-essential-image(1). (b) For a constant family $Y=Y_0\times B$ a section over $B$ exists if and only if one exists over $\Spec\bC$, by restriction to a point and by pullback along $B\to\Spec\bC$; so on this class the essential image is exactly the period locus, and $\mathcal J_Y$ is nonempty exactly when the period of $Y_0$ lies in $O$. It is *not* claimed that $\mathcal J_Y$ is then equivalent to the complex-point fibre $F^{-1}(Y_0)$ of @prop:enriched-forgetful-two-fibres: a section over $B$ need not be constant, and no such comparison is made.
5. *What is missing for a general base.* Neither (2) nor the geometric-point computation of @prop:enriched-forgetful-two-fibres(1) produces an object even fppf-locally over a non-constant family, and none is produced here: what is missing is a natural assignment of pairs $(j,c)$ to families with period in $O$, equivalently a supply of local objects for (3). That question is reduced in @prop:general-base-local-objects to three separate things: representability of the $(j,c)$-functor by a flat, locally finitely presented, surjective $B$-scheme, which would give fppf-local existence only; a section of the Isom sheaf of the two pullbacks over $J\times_BJ$ with its cocycle; and effective descent. None of the three is proved. Accordingly the essential image on a general base is asserted neither to be the whole period locus nor to be smaller, and the induced 2-fibres there are left open.
:::

::: {.proof}
*1.* An object of $\mathfrak R_2$ over $Y$ is an object of $\mathfrak R_2(B)$ whose underlying object of $\mathcal K_2(B)$ is $Y$; unwinding @def:resolved-coble-cover-tuple that is exactly a section of $\mathcal J_Y$, and conversely. This is the definition of the essential image.

*2.* Restriction of a section along $\Spec\bC\to B$ gives an object of the fibre category at that geometric point, so a section forces every fibre category to be nonempty; by @prop:enriched-forgetful-two-fibres(1) and @thm:direct-projective-essential-image(1) that happens exactly when the period of the fibre lies in $O$.

*3.* $\mathfrak R_2$ is an fppf stack by @def:resolved-coble-cover-tuple, so a descent datum on an object is effective and the category of objects over $Y$ is equivalent to the category of objects over $Y_{B'}$ with descent datum; the datum is a morphism $\mathrm{pr}_1^*\xi'\to\mathrm{pr}_2^*\xi'$ over $Y_{B'\times_BB'}$, which is a section of the Isom sheaf of those two objects and not an object of $\mathcal J_Y$. The cocycle condition is the usual one on the triple product, and the statement about isomorphism classes follows because the descent equivalence is an equivalence of categories.

*4.* (a) is @thm:direct-projective-essential-image(1). For (b), a section over $B$ restricts along any point of $B$ to a section over $\Spec\bC$, and conversely an object over $\Spec\bC$ pulls back along $B\to\Spec\bC$ to one over $B$ with underlying object $Y_0\times B$; the two operations exhibit the equivalence of nonemptiness. Nothing is asserted about sections over $B$ being pulled back from the point, so the fibre over the constant family is not compared with $F^{-1}(Y_0)$.

*5.* records what is not supplied.
:::

::: {.proposition #prop:enriched-two-fibres-over-a-base title="The 2-fibre where sections exist, and the input missing on the presented locus"}

Keep $F:\mathfrak R_2\to\mathcal K_2$ and the stacks $\mathcal J_Y$ over a locally Noetherian complex base $B$ of @prop:enriched-essential-image-sections. Then:

1. *The automorphism sheaf of a section.* Let $\xi\in\mathfrak R_2(B)$ have underlying object $Y\in\mathcal K_2(B)$. Its automorphism sheaf $\underline{\mathrm{Aut}}(\xi)$ is a sheaf of groups on $B$ whose geometric fibre at $b$ is $\im(\Aut(\xi_b)\to\Aut(Y_b))$, with $\xi_b$ the restriction of $\xi$ to $b$, of index $\abs{T(Y_b)}$ in $\Aut(Y_b)$ by @prop:second-involution-fibre(3); the comparison $\underline{\mathrm{Aut}}(\xi)\to\underline{\mathrm{Aut}}_{\mathcal K_2}(Y)$ is injective, with those fibres.
2. *Isomorphisms between sections, and what the fibre is not.* For two sections $\xi,\xi'$ the sheaf $\underline{\mathrm{Isom}}(\xi,\xi')$ is either empty or a torsor under $\underline{\mathrm{Aut}}(\xi)$, and the sections are isomorphic over $B$ exactly when it has a section over $B$. So on a base where sections exist the 2-fibre is described by its set of objects together with these torsors, and it is not the groupoid computed at a geometric point: the fibre order of $\underline{\mathrm{Aut}}(\xi)$ at $b$ is $\abs{\Aut(Y_b)}/\abs{T(Y_b)}$, and nothing here asserts that this order, or the sheaf, is locally constant on $B$.
3. *A conditional construction on the presented locus, and what it does not settle.* Let $X\to B$ be the resolved presented family over an open piece of $V^\circ$ of @thm:presented-universal-family with its involutions $\iota,j$, its contraction $c$, its class $h$, and let $q:X\to S$ be the Coble quotient $S=X/\langle\iota\rangle$, which exists as the categorical quotient of the finite group action. Then:
   - *What is necessary.* For any object of $\mathfrak R_2$ whose underlying surface family is $X$ and whose involutions and contraction are $\iota,j,c$, the underlying object of $\mathcal K_2$ is a Coble-cover family $Y=(S\to B,q,\iota,h_S)$ and, by @def:resolved-coble-cover-tuple, its class $h$ is $q^*h_S$; so a class $h_S$ with $q^*h_S=h$ is necessary. Necessity is all that this gives.
   - *What is sufficient, and is now proved.* Suppose that (i) $S\to B$ is itself a Coble family in the sense of @def:coble-surface-family, that is smooth, proper and of finite presentation over $B$ with the relative canonical conditions required there, (ii) $q:X\to S$ is finite locally free of degree two, and (iii) there is $h_S\in\mathrm{Pic}_{S/B}(B)$ with $q^*h_S=h$, nef on every geometric fibre, with $h_b^2=2$ and $h_b\cdot K_{S_b}=0$. Then $(S\to B,q,\iota,h_S)$ is an object of $\mathcal K_2(B)$ by @def:coble-family-degree-two, and $(Y,j,c)$ is an object of $\mathfrak R_2$ over it, items 1--4 of @def:resolved-coble-cover-tuple being items 3 and 4 of @thm:presented-universal-family. **All three are now proved for the constructed family over the open piece of $V^\circ$, which is reduced**, so the conjunction below is met and not merely conditional. @prop:presented-quotient-family(1) gives the finite locally free cover, (2) flatness, smoothness, properness and finite presentation of the quotient family, (3) the fibrewise canonical conditions, @prop:quotient-family-projectivity its projectivity, and @prop:relative-class-descends the relative class of (iii) with $q^*h_S=h$, $h_S^2=2$, nefness and $h_S\cdot K_{S_b}=0$. The conditions on $A_f$ required by @def:coble-surface-family, which belong to (i), are @prop:af-cohomology, by @thm:coble-relative-branch-fitting-locus on the reduced base. So (i), (ii) and (iii) all hold on each reduced presented open base.
   - *Consequence.* On the presented locus the conjunction (i)--(iii) is now met: $(S\to B,q,\iota,h_S)$ is an object of $\mathcal K_2(B)$ by (i) and (ii), and $(Y,j,c)$ an object of $\mathfrak R_2$ over it, with $h_S$ of square two and zero against the relative canonical class. What that does not give is any statement about a general base, where $\mathcal C$ and $\mathcal C^{\mathrm{fib}}$ differ and the fitting ideal need not vanish.
4. *Not claimed.* No gerbe-hood, no cohomological triviality or vanishing statement, no atlas, no quotient or wall result, and no reduction of the essential image to the period locus or to any finer substack. Item (3) now records completed status rather than a conditional: on each reduced presented open base (ii) is @prop:presented-quotient-family(1), (i) is @prop:presented-quotient-family(2) and (3) together with @prop:quotient-family-projectivity and @prop:af-cohomology, and (iii) is @prop:relative-class-descends, so all three hold. What remains open is not this statement but the general-base comparisons listed in @rmk:direct-coverage-scope. It does not claim an equivalence, nor that the descent of $h$ is the whole of what is missing, nor any part of the essential image. Items (1)--(2) compute the fibre only where a section is given.
:::

::: {.proof}
*1.* By the sheaf property of $\mathfrak R_2$ the automorphism sheaf of $\xi$ is $B'\mapsto\Aut(\xi_{B'})$, and at a geometric point it is $\Aut(\xi_b)$, which is $\im(\Aut(b_b)\to\Aut(Y_b))$ by @prop:second-involution-fibre(3); the comparison with $\Aut_{\mathcal K_2}(Y)$ is injective because an automorphism of a tuple is determined by its underlying automorphism of $Y$.

*2.* For any groupoid and two of its objects the Isom sheaf is either empty or a torsor under the automorphism sheaf of either object, by composing with a section; the criterion for isomorphism is the definition. The fibre order at $b$ is $\abs{\im(\Aut(b_b)\to\Aut(Y_b))}=\abs{\Aut(Y_b)}/\abs{T(Y_b)}$ by the index formula of @prop:second-involution-fibre(3), and no statement here makes it locally constant.

*3.* By @def:coble-family-degree-two an object of $\mathcal K_2(B)$ is $(f,\pi,\iota,h)$ with $f:S\to B$ a Coble family and $h$ a relative degree-two class, so the definitions require the surface family to satisfy the conditions of @def:coble-surface-family and the cover to be finite locally free of degree two; a categorical quotient of the constructed family supplies neither. That gives the two directions: every object of $\mathfrak R_2$ whose underlying surface family is $X$ carries a class $h_S$ with $q^*h_S=h$, because its $h$ is $q^*h_S$ by @def:resolved-coble-cover-tuple; and conversely, under (i)--(iii) of the statement, the tuple data of items 3 and 4 of @thm:presented-universal-family satisfy items 1--4 of @def:resolved-coble-cover-tuple. The hypotheses are all available on each reduced presented open base: @prop:presented-quotient-family gives that $q$ is finite locally free and that the quotient family is flat, smooth, proper and of finite presentation, @prop:quotient-family-projectivity its projectivity, @prop:relative-class-descends the relative class $h_S$, and @prop:af-cohomology the conditions on $A_f$.

*4.* records the scope.
:::

::: {.proposition #prop:presented-quotient-family title="The quotient family of the presented construction and its degree-two cover"}

Let $X\to B$ be the resolved presented family over an open piece of $V^\circ$ of @thm:presented-universal-family, with its Coble involution $\iota=\iota_\Co$, its del Pezzo involution $j$, its contraction $c$, its class $h$, and put $E=\Fix(\iota)$ and $q:X\to S=X/\langle\iota\rangle$. Then:

1. *The cover is finite locally free of degree two.* $E\to B$ is a conic bundle, hence smooth with geometrically connected fibres, by @thm:presented-universal-family(2). At a point of $E$ the involution acts by $+1$ on the tangent space of $E$, by $-1$ on the normal line, and trivially on $B$, so in suitable étale coordinates over $B$ it is $(u,y,t)\mapsto(-u,y,t)$ with $E=\{u=0\}$, and $q$ is there $(u,y,t)\mapsto(u^2,y,t)$; off $E$ the action is free and $q$ is étale. Hence $q$ is finite locally free of degree two.
2. *The quotient family.* $S\to B$ is flat, $\OO_S$ being locally the invariants of $\OO_X$ under $\tfrac12(1+\iota)$, an $\OO_B$-module direct summand of a flat module; smooth, by the local model of (1) along $E$ and by the étaleness of $q$ off $E$; proper, $X\to B$ being proper and $X\to S$ finite surjective; and of finite presentation, being of finite type over a locally Noetherian base. Projectivity is @prop:quotient-family-projectivity, proved with an $\iota$-linearized relatively ample class and the invariant-section argument; nothing in (3)--(5) uses it.
3. *The fibrewise canonical conditions.* On each fibre $q^*K_{S_b}=\OO(-E_b)$, because $K_{X_b}=\OO$ and $q$ is ramified along $E_b$; hence $|-K_{S_b}|=\emptyset$, a nonzero section pulling back to one of $\OO(-E_b)$, which has none. Moreover $q^*(-2K_{S_b})=2E_b$, so $-2K_{S_b}$ is the branch divisor of $q$, namely $q(E_b)$, and $\iota$ fixes $E_b$ pointwise, $q$ is injective there and $E_b\cong\PP^1$, so $q(E_b)$ is a smooth connected rational curve. That $S_b$ is a nonsingular projective rational surface with $|-2K_{S_b}|$ consisting of that single curve, of self-intersection $-4$, and that $X_b\to S_b$ is the double cover branched along it, is @lem:d0-coble-stack-in-involution-stack(2): the invariant lattice of $\iota_b$ is $S_\Co$, of invariants $(11,11,1)$, so $(X_b,\iota_b)$ is an object of the stack $\mathfrak{Inv}$ that the lemma requires. The two computations above agree with it, $(2E_b)^2/2=-4$.
4. *The class on a fibre: what is forced and what is not.* $h_b$ is $\iota$-invariant, since $h$ is pulled back from $Y$ along $\pi c$ and $\iota$ induces $\tau$ there, and it is nef, being the pullback of a relatively ample class under the birational contraction. The norm of an invariant class satisfies $q^*\Nm(h_b)=h_b^{\otimes2}$, so $2[h_b]$ lies in the image of $q^*$ and the obstruction to a class $h_{S,b}$ with $q^*h_{S,b}=h_b$ is $2$-torsion; **that obstruction is not shown to vanish**, and a free $\Pic(X_b)$ does not remove it, since an index-two subgroup of a free group has a $\ZZ/2$ quotient. So the existence of $h_{S,b}$ is not claimed. What is forced if it exists: $h_{S,b}^2=h_b^2/2=2$; $h_{S,b}$ is nef, as nefness descends along the finite surjective $q$; it is **not ample**, since $h_b=q^*h_{S,b}$ would then be ample while $h_b\cdot E_b=0$ with $E_b$ effective; it is big, being nef with positive square; and $h_{S,b}\cdot K_{S_b}=0$, because $2h_{S,b}\cdot K_{S_b}=q^*h_{S,b}\cdot q^*K_{S_b}=h_b\cdot(-E_b)=0$ by @thm:presented-universal-family(4). @def:coble-family-degree-two asks for a nef class with $h_b^2=2$ and $h_b\cdot K_{S_b}=0$; it does not ask for ampleness, which is impossible here and is not asserted.
5. *What is not proved here.* Nothing of the Coble-family conditions of @def:coble-surface-family remains: those are @prop:af-cohomology, which applies @thm:coble-relative-branch-fitting-locus on the reduced base, and the relative class is @prop:relative-class-descends. Nothing about the essential image or the 2-fibres follows from (1)--(4).
:::

::: {.proof}
*1.* The action of $\iota$ on the tangent space at a point of $E$ fixes the tangent space of the smooth curve $E$ pointwise and acts on the normal line by an eigenvalue $\lambda$ with $\lambda^2=1$ and $\lambda\ne1$, so $\lambda=-1$; it acts trivially on the base because it is a $B$-automorphism. Choosing $u$ a local equation of $E$ with $\iota^*u=-u$ and $y$ a coordinate along $E$ gives the displayed form, and then $\OO_S=\OO_B[u^2,y]$ locally, so $q$ is finite locally free of the stated rank. Off $E$ the involution is free, and a quotient by a free finite group action is étale.

*2.* Locally at $s$ with image $b$, the algebra $\OO_{S,s}$ is $(\OO_{X,x})^\iota$, a direct summand of $\OO_{X,x}$ as $\OO_{B,b}$-module via the $B$-linear retraction $\tfrac12(1+\iota)$; a direct summand of a flat module is flat, and flatness is local, so $S\to B$ is flat. Smoothness is the local model of (1) along $E$, and off $E$ follows from $X\to B$ smooth and $X\to S$ étale surjective. Properness: for every $B'\to B$ the map $X_{B'}\to S_{B'}$ is finite surjective, so for a closed $Z\subset S_{B'}$ the image of $Z$ in $B'$ equals that of its preimage in $X_{B'}$ and is closed; separatedness follows from $X\to B$ separated with $X\to S$ finite. Finite presentation is finite type over a locally Noetherian base. Projectivity is not argued here: it is @prop:quotient-family-projectivity, whose argument uses an $\iota$-linearized relatively ample class and an even power of it, so that the action at the fixed locus is trivial and the invariant sections do not vanish there.

*3.* The ramification formula $K_X=q^*K_S+\OO(E)$ for a double cover ramified along $E$ becomes $\OO=q^*K_S\otimes\OO(E)$, so $q^*K_S=\OO(-E)$; restricting to $b$ gives the first identity, and pulling back a nonzero section of $-K_{S_b}$ would give one of $\OO(-E_b)$, none of which exists since $E_b$ is a nonzero effective divisor. For the second, $q^*(-2K_{S_b})=2E_b=q^*B$ for the branch divisor $B$, and $q^*$ is injective on Picard groups because $\Pic(S_b)$ is torsion-free and $\Nm\circ q^*$ is squaring; hence $-2K_{S_b}=B=q(E_b)$, smooth, connected and rational as computed. The remaining assertions of the statement --- that $S_b$ is a nonsingular projective rational surface, that $|-2K_{S_b}|$ is this single curve, of self-intersection $-4$, and that $X_b\to S_b$ is the double cover branched along it --- are @lem:d0-coble-stack-in-involution-stack(2) applied to $(X_b,\iota_b)$, whose invariant lattice $S_\Co$ has invariants $(11,11,1)$; the self-intersection agrees with the computation $(2E_b)^2/2=-4$.

*4.* Nefness of $h_b$: $h=c^*h_{\mathcal X}$ with $h_{\mathcal X}$ relatively ample by @thm:presented-universal-family(4), and a pullback of a nef class is nef. The norm identity $q^*\Nm(L)=L^{\otimes2}$ for an invariant $L$ shows only that $2[h_b]$ lies in the image of $q^*$, so the cokernel is killed by $2$ and no more; an index-two subgroup of a free group has a $\ZZ/2$ quotient, so freeness of $\Pic(X_b)$ does not make the cokernel vanish, and the existence of $h_{S,b}$ is left unproved. The consequences recorded in the statement are conditional on it: $h_{S,b}^2=h_b^2/2=2$ by the degree-two projection formula; nefness descends along the finite surjective $q$; ampleness would make $h_b$ ample and contradict $h_b\cdot E_b=0$ with $E_b$ effective; bigness is nefness with positive square; and $2h_{S,b}\cdot K_{S_b}=q^*h_{S,b}\cdot q^*K_{S_b}=h_b\cdot(-E_b)=0$ by $q^*K_{S_b}=\OO(-E_b)$ and @thm:presented-universal-family(4).

*5.* records what is not supplied.
:::

::: {.proposition #prop:quotient-family-projectivity title="Projectivity of the quotient family"}

Keep $X\to B$, $\iota$, $E=\Fix(\iota)$ and $q:X\to S=X/\langle\iota\rangle$ of @prop:presented-quotient-family. Then $S\to B$ is projective: there are a locally free $\OO_B$-module $\mathcal E$ of finite rank and a closed $B$-immersion $S\hookrightarrow\PP_B(\mathcal E)$.

1. *A linearized relatively ample bundle.* By @thm:presented-universal-family(4) the class $A=2h-\alpha$ equals $\widehat\pi^*(-K_{\widetilde Y})$ and is relatively ample, so $\mathcal M:=\widehat\pi^*(-K_{\widetilde Y})$ is a relatively ample line bundle on $X$. It carries an $\iota$-linearization: $\iota$ preserves the centre $\Sigma$ and the exceptional divisor $\mathcal E$, hence acts on the blow-up $\widetilde Y$ and on $-K_{\widetilde Y}$ through the canonical linearization of the canonical bundle.
2. *Even powers act trivially at the fixed locus, and odd powers may not.* At a point $x\in E$ the action of $\iota$ on a fibre is by a sign $\epsilon$, so on $\mathcal M^{\otimes 2n}$ it is by $+1$ for every $n\ge1$. For an odd power it is $\epsilon$, which may be $-1$; in that case every invariant section vanishes at $x$, and this is why the sections used below are sections of the even power $\mathcal N$.
3. *The two sheaves.* Put $\mathcal P=\mathcal M^{\otimes N}$ and $\mathcal N=\mathcal M^{\otimes 2N}$, so that $\mathcal N=\mathcal P^{\otimes2}$. For $N\gg0$ and $\mathcal S$ equal to either, $f_*\mathcal S$ is locally free of finite rank with base change (cohomology and base change after Serre vanishing on the geometric fibres), its sections separate any two finite disjoint subsets of a fibre and generate the fibre at any finite set of points, and $(f_*\mathcal S)^\iota$ is a direct summand of $f_*\mathcal S$ through the $\OO_B$-linear Reynolds projection $\frac12(1+\iota)$, hence locally free of finite rank.
4. *Invariant sections of $\mathcal N$, correctly indexed.* Two constructions give invariant sections **of $\mathcal N$**:
   - *products*: for $t\in\Gamma(\mathcal P)=H^0(X,\mathcal M^{\otimes N})$ the product $t\cdot\iota^*t$ lies in $H^0(X,\mathcal P^{\otimes2})=H^0(X,\mathcal N)$ and is invariant. It is the product of sections of $\mathcal P$, not of $\mathcal N$: a section of $\mathcal N$ times its translate would lie in $\mathcal N^{\otimes2}$, one twist too high;
   - *sums at the fixed locus*: for $s\in\Gamma(\mathcal N)$ the sum $s+\iota^*s$ lies in $\Gamma(\mathcal N)$ and is invariant.
5. *Generation, separation of orbits and of directions.* These invariant sections generate $\mathcal N$ at every geometric point. At $x\notin E$ choose $t\in\Gamma(\mathcal P)$ nonzero at both $x$ and $\iota x$, which the generation in (3) allows on the finite set $\{x,\iota x\}$; then $(t\cdot\iota^*t)(x)=t(x)\,t(\iota x)\ne0$. At $x\in E$ choose $s\in\Gamma(\mathcal N)$ with $s(x)\ne0$; then $(s+\iota^*s)(x)=2s(x)\ne0$ by (2). For two points $x,x'$ in different orbits choose $t\in\Gamma(\mathcal P)$ vanishing on the whole orbit $\{x,\iota x\}$ and nonzero on the whole orbit $\{x',\iota x'\}$; then $t\cdot\iota^*t$ vanishes on the orbit of $x$ and equals $t(x')t(\iota x')\ne0$ at $x'$. For a nonzero $v\in T_xX$: if $x\notin E$ choose $t$ with $t(x)=0$, $t(\iota x)\ne0$ and $d_xt(v)\ne0$, so that $d_x(t\cdot\iota^*t)=t(\iota x)\,d_xt$ is nonzero on $v$; if $x\in E$, a vector of $T_xX$ outside the $+1$ eigenspace $T_xE$ is contracted by $q$, and for $v\in T_xE$ choose $s$ with $s(x)=0$ and $d_xs(v)\ne0$, so that $d_x(s+\iota^*s)=2d_xs$ is nonzero on $v$ because $\iota_*v=v$.
6. *Conclusion.* By (5) the invariant sections generate $\mathcal N$, so they define a $B$-morphism $\varphi:X\to\PP_B(V)$ with $V=(f_*\mathcal N)^\iota$, which is $\iota$-invariant and therefore factors through the categorical quotient as $\bar\varphi:S\to\PP_B(V)$. By (5) $\bar\varphi$ is a monomorphism: it separates orbits and its differential is injective. Since $S\to B$ is proper by @prop:presented-quotient-family(2), $\bar\varphi$ is a proper monomorphism, hence a closed immersion, and $V$ is locally free of finite rank by (3). So $S\to B$ is projective.
7. *What is not claimed in this proposition.* Nothing is descended to $S$ here: the relative class is @prop:relative-class-descends and the conditions on $A_f$ are @prop:af-cohomology.
:::

::: {.proof}
*1.* Relative ampleness is @thm:presented-universal-family(4). For the linearization: $\iota$ acts on the blow-up because it preserves $\Sigma$ and $\mathcal E$, and on $-K_{\widetilde Y}$ because it acts on the canonical bundle through the canonical linearization of a canonical bundle under an automorphism.

*2.* At a fixed point the linear automorphism of the fibre squares to the identity, so its eigenvalue is $\pm1$ and its $2n$-th power is $+1$.

*3.* $f$ is proper and of finite presentation and $\mathcal S$ is relatively ample; by Serre vanishing on the geometric fibres the higher direct images vanish after twisting and cohomology and base change makes $f_*\mathcal S$ locally free with base change. Since $\iota$ is a $B$-automorphism, $\frac12(1+\iota)$ is an idempotent $\OO_B$-linear endomorphism of $f_*\mathcal S$, so its image is a direct summand, hence locally free. Separation of finite disjoint subsets and generation at finite sets are the standard consequences of relative ampleness for large $N$, applied on the fibres.

*4.* Both constructions are sections of line bundles on $X$: $\iota^*t$ is a section of $\iota^*\mathcal P=\mathcal P$ because the class of $\mathcal P$ is $\iota$-invariant and the linearization identifies the two, so $t\cdot\iota^*t$ is a section of $\mathcal P^{\otimes2}=\mathcal N$; and $s+\iota^*s$ is a section of $\mathcal N$ because $\iota^*\mathcal N=\mathcal N$. Invariance: $\iota^*(t\cdot\iota^*t)=\iota^*t\cdot t$, and $\iota^*(s+\iota^*s)=\iota^*s+s$; both are the same section by commutativity of the tensor product. The remark about the index is the point of the item: with $t\in\Gamma(\mathcal N)$ instead, the product would lie in $\Gamma(\mathcal N^{\otimes2})$.

*5.* At $x\notin E$ the values stated are computed from $\iota^*t(x)=t(\iota x)$; at $x\in E$ one uses $s(\iota x)=s(x)$ and the action $+1$ on the fibre, which is (2). The differentials are the product rule at a point where $t(x)=0$, together with $\iota_*v=v$ for $v\in T_xE$. Generation at every point is exactly the first two computations, separation of orbits the third, and separation of directions the fourth.

*6.* The morphism is defined by (5) and $\iota$-invariant because each section of $V$ is; the categorical quotient $S$ therefore receives it. Injectivity on geometric points and on tangent vectors is (5), so $\bar\varphi$ is a monomorphism; $S\to B$ is proper by @prop:presented-quotient-family(2), hence $\bar\varphi$ is proper, and a proper monomorphism is a closed immersion. The target is projective over $B$ because $V$ is locally free of finite rank by (3).

*7.* records the scope.
:::

::: {.proposition #prop:relative-class-descends title="The relative degree-two class on the Coble quotient"}

Keep $X\to B$, $\iota$, $E=\Fix(\iota)$, $q:X\to S=X/\langle\iota\rangle$ of @prop:presented-quotient-family, and the class $h$ of @thm:presented-universal-family(2), represented by the line bundle $\mathcal L=(\pi c)^*\OO_Y(1,1)$. Then:

1. *A linearization with trivial action at the fixed locus.* $\mathcal L$ carries an $\iota$-linearization. Indeed $\pi c$ is $\iota$-equivariant for $\tau$ on $Y$, and $\OO_Y(1,1)$ carries a $\tau$-linearization, whose pullback is one for $\mathcal L$. At a point $x\in E$ the action on the fibre $\mathcal L|_x$ is a sign $\epsilon(x)$, constant on $E$ because $E$ is connected over a connected base. If $\epsilon=-1$, tensor the linearization with that of the trivial bundle $K_X=\OO_X$, on which $\iota$ acts by $-1$ because $\iota$ is nonsymplectic; the underlying line bundle is unchanged and the new action at every point of $E$ is $+1$.
2. *Descent.* A line bundle on $X$ with an $\iota$-linearization acting trivially at every fixed point descends along $q$. The linearization is a descent datum over the action groupoid inside $X\times_SX$: over the graph of $\iota$ it is the linearization, over the diagonal the identity, the two agree where the graph meets the diagonal, which is exactly the fixed locus $E$, and the cocycle holds because $\iota^2=\id$. Effective descent for quasi-coherent sheaves along the finite surjective $q$ then gives a line bundle on $S$, over $B$.
3. *The class and its invariants.* Its class $h_S\in\operatorname{Pic}_{S/B}(B)$ satisfies $q^*h_S=h$, and then $h_S^2=h^2/2=2$; $h_S$ is nef, $q^*$ of it being nef; $h_S$ is **not** ample, since $h_b\cdot E_b=0$ by @thm:presented-universal-family(4) while $E_b$ is effective and $q^*$ of an ample class is ample; and $h_S\cdot K_{S_b}=0$, because $2h_S\cdot K_{S_b}=q^*h_S\cdot q^*K_{S_b}=h_b\cdot(-E_b)=0$ with $q^*K_{S_b}=\OO(-E_b)$.
4. *Relation to the norm obstruction.* The norm identity $q^*\Nm(\mathcal L)=\mathcal L^{\otimes2}$ says that $2[h]$ lies in the image of $q^*$ and so leaves a $2$-torsion ambiguity; it does not vanish by inspection. What (2) supplies is different: a linearization with the required triviality, which is exactly the criterion missing in item 4 of @thm:presented-universal-family. Both statements are compatible, and no claim is made that every invariant class of this family descends.
5. *Not claimed.* Nothing is asserted here about $A_f=f_*\omega_{S/B}^{-2}$, about the Coble-family conditions of @def:coble-surface-family beyond the fibrewise ones, or about any arithmetic quotient.
:::

::: {.proof}
*1.* $\iota$ covers $\tau$, so pullback of a $\tau$-linearized bundle along the equivariant $\pi c$ is $\iota$-linearized. The action on a fibre at a fixed point is a linear automorphism of a line squaring to the identity, hence $\pm1$; on the connected $E$ it is constant because it is locally constant (both signs are open and closed conditions). Tensoring two linearizations is a linearization, and $\OO_X$ with the action of $\iota$ by $-1$ is one, $\iota$ acting by $-1$ on $H^0(K_X)$ because it is nonsymplectic.

*2.* A descent datum along $q$ is an isomorphism $\mathrm{pr}_1^*\mathcal L\to\mathrm{pr}_2^*\mathcal L$ over $X\times_SX$ with the cocycle on $X\times_SX\times_SX$. For the quotient by $\langle\iota\rangle$ the fibre product is the union of the diagonal and the graph of $\iota$, which meet exactly in the fixed locus; the datum is the identity on the diagonal and the linearization on the graph, and the hypothesis makes them agree on the intersection. The cocycle over the triple product is $\iota^2=\id$ together with the diagonal identities. Descent for quasi-coherent sheaves along the finite surjective $q$ is effective, so the descended line bundle exists.

*3.* $q^*h_S=h$ by construction; the degree-two projection formula gives $h_S^2=h^2/2$, and $h^2=4$ by @thm:presented-universal-family(4). Nefness descends along the finite surjective $q$. Ampleness would make $h_b=q^*h_{S,b}$ ample, contradicting $h_b\cdot E_b=0$ for the effective curve $E_b$. The canonical computation is that of @prop:presented-quotient-family(4), using $q^*K_{S_b}=\OO(-E_b)$.

*4.* The norm identity is the standard one for double covers, and the two statements concern different objects: a splitting of the norm versus a linearization.

*5.* records the scope.
:::

::: {.proposition #prop:af-cohomology title="The sheaf $A_f=f_*\omega_{S/B}^{-2}$: what holds and what fails"}

Keep $S\to B$ of @prop:presented-quotient-family with $q:X\to S$, $E=\Fix(\iota)$ and $C_b=q(E_b)$ the branch curve of @lem:d0-coble-stack-in-involution-stack(2). Then:

1. *Identification.* $\omega_{S/B}^{-2}=\OO_S(C)$ with $C$ the branch divisor of $q$: $q^*\omega_{S/B}^{-2}=\OO(2E)$ by $q^*K_S=\OO(-E)$, $q^*\OO(C)=\OO(2E)$ by definition of the branch divisor, and $q^*$ is injective on Picard groups.
2. *The degree of $A_f$ on a fibre.* $h^0(\omega^{-2}_{S_b})=1$, because $|-2K_{S_b}|=\{C_b\}$ by @lem:d0-coble-stack-in-involution-stack(2).
3. *The first cohomology of a fibre does not vanish.* $C_b\cong\PP^1$ with $C_b^2=-4$. From $0\to\OO_S\to\OO_S(C)\to\OO_C(C)\to0$ one gets $\chi(\OO_S(C))=\chi(\OO_S)+\chi(\OO_{\PP^1}(-4))=1-3=-2$; and $h^2(\OO_S(C))=h^0(3K_S)=0$, since $q^*(3K_S)=\OO(-3E)$ has no nonzero section: $E_b^2=-2$ and $E_b$ is contracted, so it is not ample, but a section would give an effective divisor $D$ with $D+3E_b$ effective and linearly equivalent to zero, hence zero, forcing $E_b=0$. Hence
$$
h^1\bigl(S_b,\omega^{-2}_{S_b}\bigr)=3
$$
on every geometric fibre.
4. *The requirement nevertheless holds, by the fitting theorem.* The fibrewise conditions of (1)--(3) are exactly the hypotheses of @def:coble-fibrewise-family: $S\to B$ is smooth, proper, finitely presented and projective with rational geometric fibres, $|-K_{S_b}|=\emptyset$ and $|-2K_{S_b}|=\{C_b\}$. So $f\in\mathcal C^{\mathrm{fib}}(B)$, and the fibre cohomology is $(1,3,0)$ with a rank-$(1,3)$ complex whose differential is nilpotent; on the reduced base $B$ that differential is zero, and @thm:coble-relative-branch-fitting-locus then gives $f\in\mathcal C(B)$, because $\mathcal C$ and $\mathcal C^{\mathrm{fib}}$ agree on every reduced base. Consequently $A_f=f_*\omega_{S/B}^{-2}$ is invertible, its formation commutes with arbitrary base change, and the evaluation $f^*A_f\to\omega_{S/B}^{-2}$ has a zero divisor smooth with geometrically connected fibres. The vanishing of $H^1$ is not what delivers this, and the dimension three computed in (3) is not an obstruction.
5. *The evaluation morphism, and its zero divisor.* The evaluation $f^*A_f\to\omega_{S/B}^{-2}$ is not an isomorphism and is not the identity of $\OO_S(C)$: being a morphism between invertible sheaves it corresponds to a section of $\omega_{S/B}^{-2}\otimes f^*A_f^{-1}$, and that section vanishes exactly where the evaluation fails to be an isomorphism, that is along $C$. So the correct statement is that the evaluation is a section of $\omega_{S/B}^{-2}\otimes f^*A_f^{-1}$ whose zero divisor is $C$; by @lem:d0-coble-stack-in-involution-stack(2) each $C_b$ is a smooth connected rational curve of self-intersection $-4$, so that zero divisor is smooth with geometrically connected fibres over $B$, which is what @thm:coble-relative-branch-fitting-locus supplies as part of $f\in\mathcal C(B)$.
6. *Not claimed.* No universal divisor $F_1+F_2$, no normalization of the arithmetic restriction and no unpolarized KSBA space is introduced; the class $h_S$ of @prop:relative-class-descends has square two, zero intersection with the relative canonical class, and K3 pullback of square four, and no other polarization is substituted for it.
:::

::: {.proof}
*1.* $q^*K_S=\OO(-E)$ is @prop:presented-quotient-family(3); squaring gives $q^*\omega^{-2}=\OO(2E)$, which is also $q^*\OO(q(E))$; and $q^*$ is injective on Picard groups because $\Pic(S)$ is torsion-free.

*2.* is the statement of @lem:d0-coble-stack-in-involution-stack(2) that the anti-bicanonical system consists of the single curve $C_b$.

*3.* The sequence is that of the effective Cartier divisor $C$; $\OO_C(C)=\OO_{\PP^1}(C^2)=\OO_{\PP^1}(-4)$ and $\chi(\OO_{\PP^1}(-4))=1-4=-3$, while $\chi(\OO_S)=1$ because $S_b$ is a rational surface. For $h^2$: $h^2(\OO_S(C))=h^0(K_S-C)=h^0(3K_S)$ because $K_S=-C/2$, and $q^*(3K_S)=\OO(-3E)$, which has no nonzero section: a nonzero section of $3K_S$ would pull back to one of $\OO(-3E)$, i.e. an effective divisor $D$ on $X_b$ with $D+3E_b$ effective and principal, hence equal to zero, forcing $E_b=0$. With $h^0=1$ and $h^2=0$, $\chi=-2$ gives $h^1=3$.

*4.* The requirement is decided by @thm:coble-relative-branch-fitting-locus, which gives $f\in\mathcal C(B)$ and hence invertibility with base change and the evaluation divisor, on the reduced base: it does not ask for the vanishing of $H^1$ on the fibres. The computation of (3) is compatible input rather than an obstruction: the fibre cohomology is $(1,3,0)$, the rank-$(1,3)$ complex has nilpotent differential, and the differential vanishes on the reduced base.

*5.* The evaluation $f^*f_*\omega^{-2}\to\omega^{-2}$ is the map adjoint to the identity of $f_*\omega^{-2}$; as a morphism of invertible sheaves it is multiplication by a global section of $\omega^{-2}\otimes f^*A_f^{-1}$, and this section vanishes precisely where the evaluation is not an isomorphism, which by the statement of $f\in\mathcal C(B)$ is along $C$ and nowhere else. In particular the evaluation is not the identity of $\OO(C)$, since it is not an isomorphism.

*6.* records the scope.
:::


::: {.proposition #prop:general-base-local-objects title="Local objects over a general base: the functor, and what its representability would and would not give"}

Let $B$ be a locally Noetherian complex scheme and $Y=(q:X\to S,\iota,h_S)$ an object of $\mathcal K_2(B)$ whose geometric fibres have period in $O$, and put $h=q^*h_S\in\operatorname{Pic}_{X/B}(B)$. Then:

1. *The functor, with the complete data.* Let $\mathcal J_Y$ be the functor on $B$-schemes whose value at $B'\to B$ is the set of pairs $(j,c)$ where $j\in\operatorname{Aut}_{B'}(X_{B'})$ and $c:X_{B'}\to X'^\sharp$ is a morphism to a flat projective $B'$-scheme, such that the four items of @def:resolved-coble-cover-tuple hold on the whole data: (1) $X_{B'}\to B'$ is a smooth proper K3 family, $j$ and $\iota_{B'}$ commute, $j$ acts by $-1$ on the holomorphic two-form of every geometric fibre, $j^*h=h$, and $\Fix(j)$ is a relative effective Cartier divisor flat over $B'$; (2) $c$ is, on every geometric fibre, the contraction of the fixed curve $E_b$ of $\iota_b$ to one $A_1$ point and an isomorphism elsewhere; (3) $c$ is equivariant for both involutions and $h=c^*A$ for a relatively ample $A\in\operatorname{Pic}_{X'^\sharp/B'}(B')$; (4) the induced involution on $S_{B'}$ preserves $h_S$ and its branch divisor. The fourth clause is retained as a condition and is not deduced from the others, and the second quantifies over geometric fibres rather than asserting a global equality of maps over a possibly nonreduced base.
2. *What is not proved about $\mathcal J_Y$.* It is **not** claimed that $\mathcal J_Y$ is a locally closed subfunctor of the relative automorphism functor of $X$: the contraction $c$, its target, the conditions (2) and (3) and the uniqueness of that data are further structure, and no such identification is proved. Nor is $\mathcal J_Y$ shown here to be an fppf sheaf, and the descent of the complete data along an fppf cover is not proved.
3. *The one local consequence, and its limits.* Suppose $\mathcal J_Y$ is representable by a $B$-scheme $J$ which is flat, locally of finite presentation and surjective, surjectivity meaning nonempty over every geometric point. Then $J\to B$ is an fppf cover, and the universal pair over $J$, that is the image of $\mathrm{id}_J$, is a local object: this is what representability with flatness and surjectivity gives. It gives no object over $B$: for that the two pullbacks of the universal pair over $J\times_BJ$ still need a section of their Isom sheaf and the cocycle, and the descent must be effective. Effective descent is therefore an independent obligation, not a consequence of (3).
4. *The fibres.* At a geometric point $b$ the value $\mathcal J_Y(b)$ is the set $T(Y_b)$ of @prop:second-involution-fibre, nonempty when the period lies in $O$ by @prop:enriched-forgetful-two-fibres(1) with @thm:direct-projective-essential-image(1). Fibrewise nonemptiness alone does not produce a section: a quasi-finite nonempty morphism of $B$-schemes need not have one, so the geometric-point computation cannot replace representability or descent.
5. *Image and 2-fibres, conditional on a descended object.* Once a global object over $Y$ is available --- by descent, not by (3) alone --- membership in the enriched essential image and the 2-fibre are governed by @prop:enriched-essential-image-sections(3) and @prop:enriched-two-fibres-over-a-base(1)--(2).
6. *Scope.* Nothing here replaces the quantifier over $B$: the completed presented family gives objects only over the reduced presented opens, and geometric-point, constant-family, arithmetic-quotient and KSBA statements are not substituted. The larger all-isomorphism target, the arrow-class comparison behind $T(Y)$, the larger fppf comparison and the excluded walls remain separate.
:::

::: {.proof}
*1.* This is the definition of the objects of $\mathfrak R_2$ over $Y$ read off @def:resolved-coble-cover-tuple clause by clause, with $h=q^*h_S$ so that the condition on $j$ is stated on $X$ where $h$ lives, and with clause (4) kept as a clause of its own. The condition on the two-form is a condition on each geometric fibre, as in that definition.

*2.* Each of the extra pieces --- the target of $c$, the property of being a contraction fibrewise, relative ampleness of $A$ --- is structure carried by the object and not an equation on a single automorphism, so no locally closed embedding into the automorphism functor follows, and none is asserted. Fppf descent for this data would have to descend $c$, its target and the numerical conditions together; that is not carried out here.

*3.* Flat, locally of finite presentation and surjective makes $J\to B$ an fppf cover, and the universal pair over $J$ is the required local object; nothing is said about $J\times_BJ$ or about effectivity, which are separate.

*4.* The identification of the value with $T(Y_b)$ is the definition of that set, and nonemptiness is @prop:enriched-forgetful-two-fibres(1). The failure of the converse is the standard one: a nontrivial finite double cover of $B$ is nonempty over every geometric point and has no section.

*5.* is @prop:enriched-essential-image-sections(3) and @prop:enriched-two-fibres-over-a-base(1)--(2), applied to the descended object.

*6.* records the scope.
:::


::: {.proposition #prop:marked-tuple-algebraizes title="The marked analytic tuple algebraizes over the marked algebraic base"}

Let $B$ be a scheme of finite type over $\CC$, let $Y=(q:X\to S,\iota,h_S)\in\mathcal K_2(B)$ with $h=q^*h_S$, and let $B'\to B$ be a finite étale cover trivializing the lattice local system, with marked periods in $O$. Then the analytic tuple over $B'^{\mathrm{an}}$ supplied by @thm:B24 and @thm:B25 is the analytification of an algebraic tuple over $B'$ satisfying the four clauses of @def:resolved-coble-cover-tuple, with algebraic comparison isomorphisms over $B'\times_BB'$ satisfying the cocycle, hence descends to a tuple over $Y$.

1. *The functor, as an algebraic space.* Let $\underline{\mathrm{Aut}}_{(q,\iota,h_S)}$ be the functor on $B'$-schemes of pairs $(g_S,g_X)$ with $q g_X=g_Sq$, $g_X\iota=\iota g_X$, $g_X^2=\mathrm{id}$, $g_X^*h=h$, $g_S^*h_S=h_S$, acting by $-1$ on the two-form of every geometric fibre, and with $\Fix(g_X)$ a relative effective Cartier divisor. It is the closed subfunctor of $\underline{\mathrm{Isom}}_{B'}(X,X)\times_{B'}\underline{\mathrm{Isom}}_{B'}(S,S)$ cut out by those conditions, and these relative Isom functors are **algebraic spaces**, not schemes: $X\to B'$ and $S\to B'$ are flat, proper families of finite presentation of algebraic spaces by @def:coble-surface-family and @def:resolved-coble-cover-tuple, so $\underline{\mathrm{Mor}}_{B'}(X,X)$ is an algebraic space locally of finite presentation over $B'$ by [@stacks-0DPL], its structure morphism is separated and locally of finite presentation by [@stacks-0DPM] and [@stacks-0DPN], and $\underline{\mathrm{Isom}}_{B'}(X,X)$ is an open subspace of it because $X\to B'$ is proper, by [@stacks-0DPP]; the same three statements with $S$ in place of $X$. No projectivity of either family and no projective-scheme presentation is assumed here, and no Hilbert- or Hom-scheme theorem for projective families is applied. The conditions are closed: $g_X\iota=\iota g_X$, $g_X^2=\mathrm{id}$ and $qg_X=g_Sq$ are equalities of morphisms into the separated spaces $X$ and $S$, the condition $g_S^*h_S=h_S$ is closed by item 1 of the proof, which uses the canonical representative of @thm:coble-branch-normalized-picard, and the two-form sign is closed by item 3 of the proof, and once these hold, $\Fix(g_X)$ is automatically a relative effective Cartier divisor by the argument of item 5. For $(g_S,g_X)$ in this functor one has $g_X^*h=g_X^*q^*h_S=q^*g_S^*h_S=h$, so the class is preserved automatically and no smaller subfunctor is introduced.
2. *The marked null locus, the canonical representative, and the $E$-only contraction.* By @thm:coble-branch-normalized-picard the relative class $h_S$ of $Y$ has a canonical representative $L_{h_S}$, unique up to a unique rigidified isomorphism, commuting with arbitrary base change and with isomorphisms of families; pull it back to $L:=q^*L_{h_S}$, an actual line bundle representing $h$. The null locus of $h$ is exactly $E=\Fix(\iota)$: clauses 2 and 3 of @def:resolved-coble-cover-tuple, read on the analytic tuple the statement starts from, give a contraction which is an isomorphism off $E_b$ and a relatively ample class $A^{\mathrm{an}}$ with $h^{\mathrm{an}}=(c^{\mathrm{an}})^*A^{\mathrm{an}}$, so $h\cdot D=A^{\mathrm{an}}\cdot c^{\mathrm{an}}_*D>0$ for a curve $D\not\subset E$, while $h\cdot E=0$. This is a property of the marked tuple and not of $Y$ alone: for a bare object of $\mathcal K_2$ the relative class is null also on the additional $h$-null ADE configurations of @def:coble-contracted-polarized-family, which is why the one-node locus is the only one carrying tuples. Apply the construction of the first step of the proof of @thm:coble-relative-degree-two-contraction, which gives the intrinsic relative section ring together with its base change and its projectivity, to the K3 family $X$ and the representative $L$: $H^i(X_b,L_b^m)=0$ for $i>0$ and $m>0$ on a K3 fibre, so $f_*L^m$ is locally free and commutes with arbitrary base change by [@stacks-0D4E], the basepoint-free theorem gives relative generation of two consecutive powers, and
$X^\sharp=\Proj_{B'}\bigoplus_{m\ge0}f_*L^m$, with section-ring morphism $c:X\to X^\sharp$, is flat and projective over $B'$, with $c_*\OO_X=\OO_{X^\sharp}$ universally, $L=c^*\OO_{X^\sharp}(1)$ and $A:=\OO_{X^\sharp}(1)$ relatively ample. On a geometric fibre this is the Stein contraction of the null locus of $h_b$, which is $E_b$: the contraction of the single $(-2)$-curve $E_b$ to one $A_1$ point, and an isomorphism elsewhere. Because the null locus is $E_b$ alone, this is the $E$-only marked contraction; it is not the branch-side contraction $S\to Z=\Proj_B\bigoplus f_*L_{h_S}^m$ of @thm:coble-relative-degree-two-contraction, which contracts the branch and the additional $h$-null ADE trees and is a different morphism. Together with $c_*\OO_X=\OO_{X^\sharp}$, those fibre descriptions determine $c$: a proper surjective morphism with these fibres and this direct image is a categorical contraction, so $c$ is unique up to unique isomorphism, it commutes with base change, and it is equivariant for $j$ and for $\iota$, both of which preserve $h$ and hence $E$. Finally $\underline{\mathrm{Aut}}_{(q,\iota,h_S)}$ is **unramified** over $B'$: by the fibre criterion [@stacks-02GF] and the vanishing of $H^0(X_b,T_{X_b})$ for a K3 surface; no finiteness of any automorphism group is asserted or used.
3. *The section is algebraic.* Write $\widetilde B\to B'$ for an fppf cover over which $X$ and $S$ admit projective-scheme presentations; such a cover exists by @def:involution-stack, whose objects are exactly the smooth proper finite-presentation algebraic spaces admitting them fppf locally, and neither the finite étale marking cover $B'\to B$ nor a finite étale cover in general makes a proper algebraic space a scheme or a projective scheme; over the same cover $S=X/\langle\iota\rangle$ is projective too, being the quotient of a projective family by a finite group, as in the proof of @lem:involution-stack(2). Over $\widetilde B$ both families and their relative Isom functors are therefore **schemes**, and the rest of this item runs in the category of schemes. The analytic tuple over $B'^{\mathrm{an}}$ restricts to a family of fully marked one-node cover tuples over $\widetilde B^{\mathrm{an}}$, and the analytification of $(X_{\widetilde B},\iota,h)$ is another such family with the same marked period map into $O$; since $O$ is the fine space of fully marked one-node cover tuples by @thm:B24, the two are isomorphic, by a unique isomorphism $\varphi$. Hence $\varphi j\varphi^{-1}$ is an admissible automorphism of the analytification of the scheme $X_{\widetilde B}$, so $j$ gives an analytic section of $I_{\widetilde B}\to\widetilde B$, a separated unramified morphism of schemes by (1) and (2). By [@stacks-024T] a section of such a morphism is an open and closed immersion, so it identifies $\widetilde B^{\mathrm{an}}$ with a clopen subspace of $I_{\widetilde B}^{\mathrm{an}}$; connected components of a $\CC$-scheme locally of finite type and of its analytification form the same partition, by SGA 1, Exposé XII, Proposition 2.4 and Corollaire 2.6, so that subspace is $C^{\mathrm{an}}$ for a clopen subscheme $C\subset I_{\widetilde B}$; and $C\to\widetilde B$ is an isomorphism because its analytification is one, by SGA 1, Exposé XII, Proposition 3.1(ix). Thus $j$ is algebraic over $\widetilde B$: it is the analytification of an admissible algebraic automorphism $g$ of $X_{\widetilde B}$. And no finiteness is used in the descent: let $V=\widetilde B\times_{B'}\widetilde B$, a scheme. The two pullbacks $g_1,g_2$ of $g$ to $X_V$ are admissible, and they induce the same automorphism on every geometric fibre, since at a geometric point of $V$ both are the pullback of the same admissible automorphism at the corresponding point of $\widetilde B$. By the rigidity lemma below, $g_1=g_2$; the cocycle over the triple product is checked in the same way; so fppf descent for morphisms of algebraic spaces gives an admissible algebraic automorphism $j$ of $X$ over $B'$. The conditions $j^2=\mathrm{id}$, $j\iota=\iota j$ and $qj=\bar jq$ then hold algebraically, and the two-form sign and $\Fix(j)$ are dealt with in (3) of the proof. The rigidity lemma used there is this: let $T$ be locally of finite type over $\CC$, let $p:J\to T$ be a separated morphism of algebraic spaces with $\Omega^1_{J/T}=0$, and let $s_1,s_2:T\to J$ be sections agreeing at every $\CC$-point of $T$. Then $s_1=s_2$. Indeed the equalizer of $s_1,s_2$ is the fibre product of $T$ with itself over $J\times_TJ$ along the diagonal of $p$, hence a closed subspace because $p$ is separated; it contains all $\CC$-points, which are dense in a scheme locally of finite type over the algebraically closed field $\CC$, so it equals $T$ on the reduction; and $\Omega^1_{J/T}=0$ is the lifting property, which gives uniqueness of extensions across nilpotent thickenings, so it equals $T$. This replaces a finiteness argument: the fibre of $I$ over $b$ may be infinite, and only rigidity is used. Finally $\varphi$ itself descends from $\widetilde B^{\mathrm{an}}$ to $B'^{\mathrm{an}}$: its two pullbacks to $\widetilde B^{\mathrm{an}}\times_{B'^{\mathrm{an}}}\widetilde B^{\mathrm{an}}$, which is the analytification of the scheme $\widetilde B\times_{B'}\widetilde B$, are isomorphisms between the same pair of fully marked families with the same classifying map into $O$, hence are equal by the uniqueness in the fine-moduli property of @thm:B24. So the analytic tuple is the analytification of the algebraic one over $B'^{\mathrm{an}}$ itself, not only over the chart.
4. *Both equivariances and the contraction's identification.* Since $j$ commutes with $\iota$ it preserves $E$, so it descends through $c$ to $\bar j$ on $X^\sharp$ with $cj=\bar jc$ and $\iota$'s equivariance holds for the same reason; $h=c^*A$ with $A$ relatively ample. The algebraic contraction $c$ of (2) and the analytic contraction of clause 2 coincide: both are proper, contract exactly $E_b$ to a point, are isomorphisms elsewhere, and have structure-sheaf direct image the structure sheaf of the target, so both are categorical contractions of the same fibre map, and such a contraction is unique. The analytic contraction data are therefore algebraized, not merely reconstructed.
5. *The fixed locus, and clause 4.* By SGA 3, Exposé XII, Corollaire 9.8 the fixed scheme of a constant group of order invertible on the base, acting on a smooth $B'$-scheme, is smooth over $B'$: applied to $\langle j\rangle\cong\ZZ/2$ acting on the smooth family $X$, $\Fix(j)$ is smooth over $B'$; at a fixed point $j$ is diagonalisable with eigenvalues $\pm1$ and $j^*$ is $-1$ on the two-form, so $\det=-1$ there and the eigenvalues are $(1,-1)$, whence $\Fix(j)$ is of relative dimension one. A smooth closed immersion of relative codimension one is a relative effective Cartier divisor flat over $B'$. Clause 4 follows: the induced $\bar j$ on $S$ preserves $h_S$ because $j^*h=h$ and $q^*$ is injective on Picard groups, and it preserves the branch divisor because the branch divisor is the image of the intrinsic ramification divisor of the double cover, which $j$ preserves as it commutes with $\iota$.
6. *The comparison isomorphisms and descent.* Over $B'\times_BB'$ the two pullbacks of the analytic tuple are fully marked tuples with the same marked period, hence are isomorphic, and by faithfulness of automorphisms on cohomology the isomorphism is unique; applying (1)--(3) to the relative $\mathrm{Isom}$ functor *between* the two pullback tuples, whose arrows carry $(j,c)$-compatibility as part of the data, makes that unique comparison isomorphism algebraic; that functor is an algebraic space locally of finite presentation and separated over $B'\times_BB'$ by [@stacks-0DPL], [@stacks-0DPM] and [@stacks-0DPP] --- the same three statements, with the two pullback tuples in place of $X$ --- and it is unramified because the tangent space at an isomorphism $g:X_1\to X_2$ is $H^0(X_1,g^*T_{X_2})=H^0(X_1,T_{X_1})=0$. The algebraic cocycle over the triple product is obtained as in (3): the two composites are admissible isomorphisms of the same pair of fully marked algebraic tuples and agree on every geometric fibre, so the rigidity lemma of (3) applied over the triple product makes them equal; finite étale descent gives the tuple over $Y$, and $Y$ lies in the enriched essential image of @prop:enriched-essential-image-sections.
:::

::: {.proof}
*1.* Representability in the algebraic-space category is [@stacks-0DPL]: for $B$ an algebraic space and $X,Y$ algebraic spaces over $B$ with $Y\to B$ flat, proper and of finite presentation and $X\to B$ separated and of finite presentation, $\mathit{Mor}_B(Y,X)$ is an algebraic space locally of finite presentation over $B$. Here $B=B'$ is a scheme of finite type over $\CC$, and both $X\to B'$ and $S\to B'$ are flat, proper and of finite presentation, so both relative morphism functors are algebraic spaces locally of finite presentation over $B'$, separated over $B'$ by [@stacks-0DPM] and [@stacks-0DPN], and their $\mathrm{Isom}$ subfunctors are open subspaces because the sources are proper, by [@stacks-0DPP]. The comparison of their analytifications with the analytic $\mathrm{Isom}$ functors, and the analytification of an algebraic space of finite type over $\CC$, are used only in item 3, and there only after an fppf base change to a scheme. The equations $qg_X=g_Sq$, $g_X\iota=\iota g_X$ and $g_X^2=\mathrm{id}$ are closed conditions of equality of morphisms into the separated $X$ and $S$. So is $g_S^*h_S=h_S$, and here the representative matters: by @thm:coble-branch-normalized-picard the class $h_S$ has a canonical representative $L_{h_S}$ with $i^*L_{h_S}\cong\omega_{C/B}^{\otimes k}$, unique up to a unique rigidified isomorphism and commuting with base change and with isomorphisms of families, and by its multiplicativity $L_{h_S}\otimes(g_S^*L_{h_S})^{-1}$ is the canonical representative of $h_S-g_S^*h_S$, so $g_S^*h_S=h_S$ if and only if that line bundle is trivial. Over the $\mathrm{Isom}$ scheme $I_S$ there is a universal isomorphism $g$, hence a line bundle $\mathcal M=(g^*L_{h_S})\otimes L_{h_S}^{-1}$ on $S_{I_S}$, and for a proper geometrically connected fibre $S_i$ one has $\mathcal M_i\cong\OO$ exactly when $h^0(\mathcal M_i)\ge1$ and $h^0(\mathcal M_i^{-1})\ge1$, each a closed condition on $I_S$ by upper semicontinuity of $h^0$. All three are stable under base change. The automatic preservation of $h$ is the computation displayed.

*2.* Nefness, bigness and $h_b\cdot E_b=0$ are @thm:presented-universal-family(4), the last as recorded in @prop:relative-class-descends(3); the canonical representative $L$ of $h$ is $q^*L_{h_S}$ by @thm:coble-branch-normalized-picard, first applying that theorem to the class $h_S$ over the same base. *The null locus.* Clauses 2 and 3 of @def:resolved-coble-cover-tuple, read on the analytic tuple, give a contraction which is an isomorphism off $E_b$ and a relatively ample $A^{\mathrm{an}}$ with $h_b^{\mathrm{an}}=(c^{\mathrm{an}})^*A^{\mathrm{an}}$; hence $h_b^{\mathrm{an}}\cdot D^{\mathrm{an}}=A^{\mathrm{an}}\cdot c^{\mathrm{an}}_*(D^{\mathrm{an}})>0$ for every curve $D\not\subset E_b$, while $h_b\cdot E_b=0$. Intersection numbers of algebraic curve classes with $h_b$ are their topological intersection numbers with $h_b^{\mathrm{an}}$, and the first Chern class is injective on $\mathrm{Pic}(X_b)$ because $H^1(X_b,\OO_X)=0$, so an algebraic curve $D$ with $h_b\cdot D=0$ is contained in $E_b$. This is where the marked contraction is used and bigness and nefness alone are not: on the wider $\mathcal V_2$ of @def:coble-contracted-polarized-family the class is null on further ADE configurations, and those are exactly the curves that would be contracted by a section ring that did not know $c^{\mathrm{an}}$. *The section ring.* The construction is that of the first step of the proof of @thm:coble-relative-degree-two-contraction, applied to the K3 family $X$ rather than to $S$ and with its Kawamata--Viehweg and basepoint-free inputs: on a geometric fibre $X_b$ is a K3 surface, so $H^i(X_b,L_b^m)=0$ for $i>0$ and $m>0$, since $K_{X_b}$ is trivial, and $h^0(X_b,L_b^m)=2+m^2h_b^2/2$ by Riemann–Roch; hence $f_*L^m$ is locally free and commutes with arbitrary base change, including nonreduced bases, by [@stacks-0D4E]. The pair $(X_b,0)$ is klt with $K_{X_b}\sim0$, so the basepoint-free theorem applies to the nef and big class $h_b$ and gives generation of every sufficiently large power, in particular of two consecutive powers, and by the base change just stated, Nakayama and properness those two powers are relatively generated near every base point. Set $A^\bullet=\bigoplus_{m\ge0}f_*L^m$ and $X^\sharp=\Proj_{B'}A^\bullet$. The algebra is locally finitely generated, because a generated power defines a proper morphism to a projective space and the residue-class modules $\bigoplus_{k\ge0}f_*L^{kn+j}$ are finite over its coordinate algebra; the section-ring morphism is the standard one, Stacks §27.14 [@stacks-01NJ]; $\Proj$ commutes with base change and each degree-zero localization is a filtered colimit of flat graded pieces, so $X^\sharp\to B'$ is flat and projective with $\OO_{X^\sharp}(1)$ relatively ample. With $c:X\to X^\sharp$ the section-ring morphism, $c_*\OO_X=\OO_{X^\sharp}$ universally, so $f_*L^m=g_*\OO_{X^\sharp}(m)$ for all $m$ by the projection formula, where $g:X^\sharp\to B'$; the identity of section rings $\bigoplus_m g_*\OO_{X^\sharp}(m)$ defines the relatively ample $A=\OO_{X^\sharp}(1)$, whose pullback is $L$ by the same identification, so $h=c^*A$. *The fibres.* On a geometric fibre the section ring of a semiample class is the section ring of the ample class of its Stein target, and bigness makes the morphism birational; the null locus of $h_b$ is $E_b$, so $c_b$ contracts exactly $E_b$, which is a single smooth rational curve of square $-2$, to one ordinary double point and is an isomorphism elsewhere. Neither $c$ nor $A$ presupposes the analytic tuple, and $c^{\mathrm{an}}$ is identified with $c$ in item 4. *Uniqueness and equivariance.* With $c_*\OO_X=\OO_{X^\sharp}$, a proper surjective morphism with these fibres is a categorical contraction: any morphism constant on the fibres factors uniquely through it, first on topological spaces and then on structure sheaves. So $c$ is unique up to unique isomorphism and commutes with base change. Both $\iota$ and any $g_X$ of the functor preserve $h$, hence preserve the section ring degree by degree and descend to $X^\sharp$, which gives the equivariance required by clause 3. *Unramifiedness.* Let $b$ be a geometric point of $B'$ and $(g_S,g_X)$ a point of the fibre of $I=\underline{\mathrm{Aut}}_{(q,\iota,h_S)}$; its tangent space is a subspace of $H^0(X_b,T_{X_b})\oplus H^0(S_b,T_{S_b})$ in which the second component is determined by the first, since $qg_X=g_Sq$ differentiates to $\mathrm{d}q\cdot v_X=v_S\circ q$ and $q$ is surjective. Now $H^0(X_b,T_{X_b})=H^0(X_b,\Omega^1_{X_b})=0$, because $T_{X_b}\cong\Omega^1_{X_b}$ through the symplectic form and a K3 surface has no nonzero holomorphic one-form. Vanishing of the relative differentials at every point of every fibre is the fibre criterion [@stacks-02GF], so $I\to B'$ is unramified; it is enough to check closed points because the support of $\Omega^1_{I/B'}$ is closed and every nonempty closed subset of a scheme locally of finite type over $\CC$ contains a $\CC$-point.

*3.* On the chart $\widetilde B$, where $X_{\widetilde B}$ and $S_{\widetilde B}$ are projective schemes, the relative $\mathrm{Isom}$ functors are schemes, coordinate rings and analytifications are those of schemes, and SGA 1, Exposé XII applies directly. [@stacks-024T] gives that a section of an unramified morphism is an open immersion and a section of a separated morphism a closed immersion, hence that a section of a separated unramified morphism is an open and closed immersion; $I_{\widetilde B}\to\widetilde B$ is separated by (1) and unramified by (2), and the analytic morphism $I_{\widetilde B}^{\mathrm{an}}\to\widetilde B^{\mathrm{an}}$ has the same two properties by SGA 1, Exposé XII, Proposition 3.1(ii) and (viii). So the transported analytic automorphism identifies $\widetilde B^{\mathrm{an}}$ with a clopen subspace of $I_{\widetilde B}^{\mathrm{an}}$. By SGA 1, Exposé XII, Proposition 2.4 and Corollaire 2.6 the connected components of $I_{\widetilde B}$ and of $I_{\widetilde B}^{\mathrm{an}}$ form the same partition, and components of a locally Noetherian scheme are open, so that subspace is $C^{\mathrm{an}}$ for the clopen subscheme $C\subset I_{\widetilde B}$ which is the union of the corresponding components; and $C\to\widetilde B$ is an isomorphism because its analytification is one, by SGA 1, Exposé XII, Proposition 3.1(ix). Hence the section is algebraic over the chart, as claimed. For the action on the two-form over a possibly nonreduced base one uses the $\pm1$-eigensheaf decomposition of $f_*\Omega^2_{X/B'}$: the condition that the automorphism act by $-1$ on every geometric fibre says the $(+1)$-eigensheaf has zero geometric fibres, hence vanishes by Nakayama, which is a condition checked fibrewise and hence after the fppf base change. The rigidity lemma used for the descent was stated in item 3; its two hypotheses are (1) separatedness, and $\Omega^1_{I/B'}=0$ from (2), and its conclusion compares the two pullbacks on the reduction and then across nilpotent thickenings, so no reducedness of $V$ is assumed.

*4.* The descent of $j$ through the contraction uses only that $j$ maps $E$ to itself, which follows from $j\iota=\iota j$ and $\Fix(\iota)=E$; both $\iota$ and $j$ preserve $h$ and hence the section ring, so both descend to $X^\sharp$ and the equivariance of clause 3 is the universal property of $c$. The algebraic contraction of (2) is the analytic one of clause 2: both are proper, contract exactly $E_b$ to a point, are isomorphisms elsewhere and have structure-sheaf direct image the structure sheaf of the target, so both are categorical contractions of the same map on each geometric fibre, and a categorical contraction is unique. This is an identification of the two contractions, not a reconstruction of one from the other.

*5.* SGA 3, Exposé XII, Corollaire 9.8 gives that $\Fix(j)$ is smooth over $B'$; at a fixed point $j$ is diagonalisable with eigenvalues $\pm1$ in characteristic zero and $j^*\omega=-\omega$ forces $\det=-1$, so the eigenvalues are $(1,-1)$ and $\Fix(j)$ has relative dimension one. A smooth closed immersion of relative codimension one is a relative effective Cartier divisor, flat over $B'$. The rest is the two clause-4 computations.

*6.* is @thm:B25's injectivity, together with the argument of (1)--(3) applied to the relative $\mathrm{Isom}$ functor between the two pullbacks instead of $I$: it is an algebraic space locally of finite presentation and separated over $B'\times_BB'$ by [@stacks-0DPL], [@stacks-0DPM] and [@stacks-0DPP], and unramified because the tangent space at an isomorphism $g:X_1\to X_2$ is $H^0(X_1,g^*T_{X_2})=H^0(X_1,T_{X_1})=0$. On an fppf chart over which the two tuples are projective schemes, SGA 1, Exposé XII, Propositions 2.4 and 3.1 make the unique marked comparison isomorphism algebraic, exactly as in (3), and the two pullbacks to the triple product agree by the rigidity lemma of (3); so the algebraic cocycle exists. Finite étale descent for the tuple then gives the object over $Y$ by [@stacks-0D1G], whose statement covers flat proper finite-presentation algebraic spaces, together with full faithfulness for the involution and the contraction data, as in @lem:involution-stack(1). Hence $Y$ lies in the enriched essential image of @prop:enriched-essential-image-sections.
:::












::: {.proof}
*1.* By @thm:direct-projective-essential-image(1) the fibre is nonempty. By @prop:second-involution-fibre(2) its object set is $T(Y)$ and it is connected, since two pairs lie in one orbit exactly when the corresponding tuples are isomorphic; by (3) of the same proposition the automorphism group of $b$ in the fibre is $\im(\Aut(b)\to\Aut(Y))$, which is also the image of $\Aut_{\mathfrak R_2}(b)\to\Aut_{\mathcal K_2}(Y)$, the map on the underlying object. A connected groupoid is equivalent to the classifying groupoid of any of its automorphism groups, which gives the equivalence and the band together with the index formula of that proposition.

*2.* For $b\in T(Y)$ the comparison on isomorphism sheaves at $Y$ is the inclusion $\Aut_{\mathfrak R_2}(b)\to\Aut_{\mathcal K_2}(Y)$, and its image is the stabiliser of $(j,c)$ in $\Aut(Y)$, by @prop:second-involution-fibre(3). That image is all of $\Aut(Y)$ exactly when $\Aut(Y)$ fixes $(j,c)$, which by @prop:second-involution-fibre(2) is exactly the condition that $T(Y)$ be a single point. When $\abs{T(Y)}>1$, (2) of that proposition supplies $\sigma\in\Aut(Y)$ with $\sigma\cdot(j,c)\ne(j,c)$; an arrow of $\mathfrak R_2$ at $b$ with underlying $\sigma$ would have to carry $(j,c)$ to itself, so no such arrow exists.

*3.* By @def:resolved-coble-cover-tuple an object of $\mathfrak R_2$ over $Y$ is a pair $(j,c)$ on the fibres of $Y$ satisfying the four items and natural in the base, that is a section of the stack of such pairs, and its fibre category at a geometric point $b$ is $F^{-1}(Y_b)$, which (1) computes as empty or as nonempty and connected according to the period, by @thm:direct-projective-essential-image(1). The fibre categories at geometric points are not the sections of a stack over a base, and no argument producing a section is given, so the essential image over an arbitrary base is left undetermined. For the last clause, a lift of $\varphi$ is by definition a morphism between the two object-sections lying over $\varphi$, which is a section of the Isom sheaf and not an object-section; (2) computes the surjectivity of the comparison on isomorphism sheaves at a complex point, and nothing here supplies such a section over a general base.

*4.* records the scope.
:::

## The singular-pair moduli problem {#sec-singular-moduli}

::: {.definition #def:coble-contracted-polarized-family title="Contracted Coble surfaces with an ample relative class" defines="$\mathcal V_2$; $\mathcal V_2^{\mathrm{one}}$"}

Over locally Noetherian complex schemes, let $\mathcal V_2$ be the fppf stackification of the following groupoid. An object over $B$ is $(g:Z\to B,a^\sharp)$, where $g$ is flat and projective with normal rational geometric fibres. Each fibre has exactly one singularity of type $\frac14(1,1)$, may have additional Du Val singularities, and is smooth elsewhere. Require the relative reflexive canonical powers to be flat over $B$ and to commute with arbitrary base change, require $\omega_{Z/B}^{[2]}$ to be invertible, and require $\omega_{Z_b}^{[2]}\simeq\mathcal O_{Z_b}$ for every geometric $b$. The datum
$$
a^\sharp\in\operatorname{Pic}_{Z/B}(B)
$$
is relatively ample, in the sense of @def:coble-ample-family, and has square two on every geometric fibre. Arrows are Cartesian isomorphisms preserving the relative Picard class; pullback is base change.

The subfunctor $\mathcal V_2^{\mathrm{one}}$ permits no additional Du Val singularities. Neither functor retains an involution, a fixed-locus divisor, a canonical cover, a simultaneous resolution, a marking, a line-bundle representative, or a trivialization of $\omega^{[2]}$. These are the bare polarized targets underlying the next pair definition. The global canonical-power and family conditions are imposed explicitly; they are not consequences of the local $\frac14(1,1)$ singularity (research#841).
:::

::: {.definition #def:singular-coble-pair-tuple title="Polarized log Enriques pairs with an involution" defines="$\mathfrak S_2$"}
Consider the groupoid over $B$ whose objects are $(g:V^\sharp\to B,h^\sharp,\tau,R^\sharp)$ with the following properties.

1. The polarized family $(g,h^\sharp)$ is an object of $\mathcal V_2^{\mathrm{one}}$ of @def:coble-contracted-polarized-family.
2. In particular $h^\sharp$ is a relatively ample relative Picard section of square two. It need not have a chosen representative on the total space.
3. The element $\tau\in\operatorname{Aut}_B(V^\sharp)$ is an involution preserving $h^\sharp$. Its divisorial fixed locus $R^\sharp$ is a relative effective $\mathbb Q$-Cartier divisor, flat over $B$, relatively ample, with $(R_b^\sharp)^2=8$.
4. For a fixed sufficiently small rational $\epsilon>0$, the pair $(V^\sharp,\epsilon R^\sharp)$ is a family of KSBA stable pairs: the geometric fibres are klt and $K_{V^\sharp/B}+\epsilon R^\sharp$ is relatively ample, with the reflexive log-canonical powers satisfying the Kollár base-change condition.

Arrows are Cartesian isomorphisms preserving the class, involution and divisor. Let $\mathfrak S_2$ denote the fppf stackification. A global canonical cover, its deck automorphism, a simultaneous resolution, a marking and a trivialization of $\omega^{[2]}$ are not part of this datum.

Forgetting $\tau$ and $R^\sharp$ defines $\mathfrak S_2\to\mathcal V_2^{\mathrm{one}}$. Its image and fibres are part of @prob:cover-singular-equivalence; the extra data are not presumed to exist or to be recoverable on every bare polarized surface.
:::

::: {.definition #def:coble-resolution-correspondence title="The smooth and contracted polarization correspondence" defines="$\mathfrak{Res}_2$"}

Let $\mathfrak{Res}_2$ be the fppf stackification of the groupoid whose objects over $B$ are $(S,h)\in\mathcal C_2(B)$, $(Z,a^\sharp)\in\mathcal V_2(B)$, and a projective $B$-morphism $\mu:S\to Z$ whose geometric fibres are minimal resolutions and for which $h=\mu^*a^\sharp$ in $\operatorname{Pic}_{S/B}(B)$. Arrows are pairs of isomorphisms preserving both relative classes and commuting with $\mu$; pullback is Cartesian base change. Forgetting one side gives
$$
\mathcal C_2\longleftarrow\mathfrak{Res}_2\longrightarrow\mathcal V_2.
$$
Here $\mu$ contracts the entire noncrepant anti-bicanonical boundary; any other contracted configurations are crepant ADE configurations, retained separately by @thm:coble-log-enriques-resolution. The global relation $\omega_{Z_b}^{[2]}\simeq\mathcal O_{Z_b}$ remains essential even after the local singularity types are imposed.

The endpoint definitions do not impose existence of a correspondence object. @thm:coble-relative-degree-two-contraction proves that the projection to $\mathcal C_2$ is an equivalence and that the projection to $\mathcal V_2$ is an equivalence on geometric-point groupoids. The relative simultaneous-resolution question for the latter remains @qst:coble-relative-degree-two-polarization and @prob:cover-singular-equivalence.
:::

::: {.theorem #thm:coble-relative-degree-two-contraction title="The degree-two contraction and the resolution correspondence"}
Over locally Noetherian complex schemes the left projection
$$
\mathfrak{Res}_2\longrightarrow\mathcal C_2
$$
of @def:coble-resolution-correspondence is an equivalence, compatible with arbitrary base change and isomorphism sheaves. The contraction is
$$
S\longrightarrow Z=\operatorname{Proj}_B\bigoplus_{m\ge0}f_*L_h^m,
$$
using the representative of @thm:coble-branch-normalized-picard; its descended $\OO_Z(1)$ is an actual relatively ample line of square two, with pullback $L_h$. It contracts the entire branch and exactly the additional $h$-null ADE configurations. The target satisfies the relative reflexive-canonical-power conditions of $\mathcal V_2$.

The right projection $\mathfrak{Res}_2\to\mathcal V_2$ is an equivalence on groupoids over algebraically closed complex fields. Over general bases its essential image is the polarized families admitting the specified simultaneous minimal resolution, and its fibres retain that resolution data. This theorem does not assert existence or uniqueness of a simultaneous resolution over an arbitrary target base, nor the auxiliary involution and fixed divisor of $\mathfrak S_2$.
:::

::: {.proof}

**1. Relative section ring and descent of the actual degree-one line.** Use the branch-normalized representative of @thm:coble-branch-normalized-picard; the following construction and verification may be made fppf locally on the locally Noetherian complex base \(B\), with a smooth K3 double cover \(p:X\to S\). Write \(f:S\to B\). The geometric fibres of \(S\) are rational, and \(p_b^*L_b\) is nef and big on the smooth K3. Kawamata–Viehweg vanishing for \(m p_b^*L_b\), \(m>0\), and the trace summand \(\mathcal O_{S_b}\subset (p_b)_*\mathcal O_{X_b}\) give \(H^i(S_b,L_b^m)=0\) for \(i>0\); rationality gives the same for \(m=0\). Thus \(f_*L^m\) is locally free and commutes with arbitrary base change, including nonreduced bases, by perfect cohomology and base change (Stacks Lemma 36.32.4 [@stacks-0D4E], together with the derived fibre test for the vanishing of the positive cohomology). Riemann–Roch gives its rank \(1+m^2\).

On a geometric fibre the pair \((S_b,C_b/2)\) is klt (smooth surface and smooth boundary of coefficient \(1/2\)), and \(K_{S_b}+C_b/2\sim_{\mathbb Q}0\). Since \(L_b\) is nef and big, the actual basepoint-free theorem applies to this pair: [Kollár–Mori, *Birational Geometry of Algebraic Varieties*, Theorem 3.3, p. 75](https://www.cambridge.org/core/books/abs/birational-geometry-of-algebraic-varieties/cone-theorems/709F6311379EA9A5E6EAF73AD4B7FB09) asserts generation for **every sufficiently large integer**, not just sufficiently divisible integers. In particular choose consecutive \(n,n+1>0\) generated on a given fibre. By the preceding base change, Nakayama and properness (the image of each evaluation cokernel's support is closed), both powers are relatively generated near that base point. This argument uses only fibrewise characteristic-zero vanishing and BPF; it does not apply a relative MMP to a nonreduced total space.

Set
\[
A=\bigoplus_{m\ge0}f_*L^m,\qquad Z=\operatorname{Proj}_B A,\qquad \mu:S\to Z.
\]
The algebra is locally finitely generated: a generated power \(L^n\) defines a proper morphism to a projective space, and the residue-class graded modules \(\bigoplus_{k\ge0}f_*L^{kn+j}\) for \(0\le j<n\) are finite over its polynomial coordinate algebra by the coherent direct images of \(L^j\) and Serre's theorem for projective space. The standard section-ring morphism is Stacks §27.14 [@stacks-01NJ]. Formation of Proj commutes with base change; each degree-zero localization is a filtered colimit of flat graded pieces, so \(Z\to B\) is flat. On each geometric fibre this is the normal birational Stein contraction: the ring of a semiample line is the section ring of the ample line on its Stein target by projection formula, and bigness gives birationality. Hence \(\mu\) is surjective, also after base change.

There is a small but important integral descent argument. The opens \(D_+(s)\) for sections \(s\) of degree \(n\) cover \(Z\) by surjectivity and generation; the analogous degree-\(n+1\) opens cover it as well. On their common refinements both \(s\) and \(t\) (of degree \(n+1\)) are invertible homogeneous elements, so \(t/s\) is a unit of degree one in the graded localization. Consequently \(\mathcal O_Z(1)\) is an invertible sheaf, and the natural comparison identifies \(\mu^*\mathcal O_Z(1)\simeq L\), not just a power thereof. A sufficiently divisible positive power is relatively ample by Proj, so the line itself is relatively ample. Its square on every fibre is two.

Moreover \(\mu_*\mathcal O_S=\mathcal O_Z\) universally: on each standard open this is precisely the localization identity of Stacks Lemma 28.18.2 [@stacks-01PW], applied to the section ring after the specified base change. It follows by projection formula that pullback of line bundles from \(Z\) is fully faithful. Twisting \(L\) by a line from \(B\) twists each graded piece by its corresponding power, leaves Proj unchanged canonically, and twists \(\mathcal O_Z(1)\) by that base line. Thus the construction is intrinsic to the relative Picard section. On the actual one-boundary source the representative exists canonically by @thm:coble-branch-normalized-picard. The two \(\mathbb G_m\)-gerbes of actual representatives of \(h\) and \(a^\sharp\) are equivalent: locally the constructed line is a preimage and any two representatives differ fppf locally by base pullbacks, while the Hom comparison follows from universal \(\mu_*\mathcal O_S=\mathcal O_Z\). In particular the obstruction to a global line-bundle representative is exactly the same on the two sides; both obstructions vanish on this image, and contraction introduces no new Cartier-index or Brauer obstruction.

**2. Exact exceptional configurations.** Fix a geometric fibre and an irreducible null curve \(D\ne C\). The Hodge index theorem gives \(D^2<0\). As \(K_S=-C/2\) numerically, \(K_SD\le0\), and adjunction forces either \(D^2=-2,\ K_SD=0\), or \(D^2=-1,\ K_SD=-1\), with \(D\) smooth rational in either case. The latter is impossible: \((D-K_S)^2=0\), \(h(D-K_S)=0\) and \(K_S^2=-1\), so Hodge index forces \(D-K_S=0\) numerically, contradicting the negative ample pairing of \(K_S\). All the other null curves are thus disjoint from \(C\) and are \((-2)\)-curves. The negative-definite exceptional matrix (for the birational surface contraction) makes their connected configurations ADE: two vertices cannot intersect twice, and the graph has positive-definite simply-laced Cartan matrix. The lone boundary \(C\) has square \(-4\), so its contraction is \(1/4(1,1)\); the additional trees contract to rational double points. These conclusions follow from the minimal resolution classification, or from the K3 cover construction below. No \((-1)\)-curve is contracted, hence \(\mu_b\) is the minimal resolution. This is exactly the singularity allowance in \(\mathcal V_2\), not only \(\mathcal V_2^{\rm one}\).

**3. The relative canonical-power condition, including at moving ADE walls.** Locally take the actual smooth double cover \(p:X\to S\). Repeat the section-ring construction with \(p^*L\), using K3 vanishing in positive degrees (and universal \(H^0(\mathcal O_X)=\mathcal O_B\) in degree zero). The resulting flat projective \(W\to B\) has normal K3 fibres with only rational double points: the null curves upstairs are the ramification \((-2)\)-curve and two disjoint copies of each downstairs ADE tree, because the cover is étale along those trees and an étale double cover of a tree of projective lines is split. Its fibre contractions are crepant. The degree-one descent argument applies here too, using BPF for the smooth K3. The invariant section ring is exactly \(A\) by projection formula and the degree-two Reynolds projector. The finite graded invariant-ring quotient therefore gives \(q:W\to Z\), commuting with arbitrary base change. For instance on invariant principal Proj charts the map is the finite affine invariant-ring quotient, and such charts cover by taking products of translates of nonvanishing sections (after a common degree and choosing a section nonzero at each point of the finite orbit).

Here is a way of checking the Kollár powers without requiring the singular locus to be a disjoint union of sections. \(W/B\) is Gorenstein, \(Z/B\) is Cohen–Macaulay (all geometric fibres have the indicated singularities); use relative duality, Stacks Lemmas 48.23.3 [@stacks-0C0Z] and 48.25.10 [@stacks-0C08]. The invertible relative dualizing sheaf of \(W/B\) is \(w^*\lambda\), where \(w:W\to B\) and \(\lambda=w_*\omega_{W/B}\) is a line: each fibre has trivial dualizing line and \(H^1(\omega)=0\), so cohomology and base change plus fibrewise evaluation give this assertion even on nilpotents. Deck acts on \(\lambda\) by \(-1\) (on the dense smooth cover it negates the two-form); the identity holds over nonreduced bases since an involution on a line is a unit squaring to one and 2 is invertible.

Write \(q_*\mathcal O_W=\mathcal O_Z\oplus M\), the positive and negative summands. Both summands are \(B\)-flat and commute with base change. Put \(j:U\hookrightarrow Z\) for the relative smooth locus. Over \(U\) the cover is an étale double torsor and \(M|_U\) is its order-two associated line. The canonical descent of the negative two-form gives \(\omega_{U/B}\simeq M|_U\otimes g^*\lambda\). Both sides extend uniquely across the relative finite singular set. In detail, \(M\) has depth two on the geometric fibres at the omitted points: a local system of parameters on the downstairs normal surface is also a system of parameters in the finite upstairs Cohen–Macaulay semilocal algebra; it is a regular sequence there and hence on the direct summands. The relative dualizing module is also fibrewise maximal Cohen–Macaulay. For a base-flat module, the depth formula Stacks Lemma 10.163.1 [@stacks-0338] gives depth at least two on the total space at these points, also after each locally Noetherian base change. The depth-two Hartogs criterion identifies each module with the pushforward of its restriction to \(U\). The same applies to \(\mathcal O_Z\). Therefore double duals of tensor powers are the unique extensions of the corresponding line powers on \(U\): indeed \(\mathcal O_Z=j_*\mathcal O_U\) implies by Hom adjunction that double duals of any sheaf locally invertible on \(U\) are \(j_*\) of that line. We obtain
\[
\omega_{Z/B}^{[m]}\ \simeq\
g^*\lambda^{\otimes m}\otimes
\begin{cases}\mathcal O_Z&m\text{ even},\\ M&m\text{ odd}.\end{cases}
\]
This proves flatness and the required base-change identities for all the reflexive powers in the stated category, not just fibrewise numerical triviality of \(2K\). In particular \(\omega_{Z/B}^{[2]}\simeq g^*\lambda^2\) is invertible and its geometric restrictions are trivial. The local index at the singularity of type \(1/4(1,1)\) is exactly two. No trivialization of the base line is asserted. Since these properties are local in the fppf topology, the verification is independent of the chosen cover and line representative.

**4. Uniqueness on families and the image on geometric objects.** For any object of the stipulated \(\mathfrak{Res}_2\) above \((S,h)\), write its morphism as \(\nu:S\to Z'\). The fibre morphisms are minimal resolutions of quotient (hence rational) singularities, so \(R\nu_{b*}\mathcal O_{S_b}=\mathcal O_{Z'_b}\). This gives the same assertion relatively and after base change: both families are flat over \(B\), so the derived base change to a fibre for this square is Tor-independent (or compute with a finite affine Čech complex on the inverse image of an affine in \(Z'\), with terms flat over \(B\)). The cone of the unit is bounded coherent by properness; derived Nakayama on its highest nonzero cohomology shows it vanishes. The same proof applies after base change. Choose local representatives of the classes with \(L=\nu^*L'\), absorbing a base twist if necessary. Projection formula identifies their section rings, and relative ampleness recovers \(Z'\) as the Proj of its full section ring. This identifies \(\nu\) uniquely with the constructed contraction, functorially on isomorphism sheaves. Thus the left projection \(\mathfrak{Res}_2\to\mathcal C_2\) is an equivalence, including on automorphisms, not simply surjective on closed points.

Conversely over an algebraically closed complex field, every object of \(\mathcal V_2\) has a unique minimal resolution. The singularity of type \(1/4(1,1)\) contributes the unique exceptional \((-4)\)-curve \(C\); the ADE part is crepant. Adjunction gives discrepancy \(-1/2\) at \(C\), and the imposed global second-canonical triviality gives \(2K_S+C\sim0\). Negativity and reducedness give \(|-2K_S|=\{C\}\) and \(|-K_S|=\varnothing\), as in @thm:coble-log-enriques-resolution. The resolution is rational. The pullback of its ample line is nef, square two, and perpendicular to \(K_S\). Uniqueness of minimal resolution lifts every geometric isomorphism, so the right projection is an equivalence on geometric-point groupoids, with the same statement on the sole-null-curve locus for \(\mathcal V_2^{\rm one}\). This does **not** imply an equivalence over bases: the simultaneous-resolution problem and its Weyl ambiguity remain, and the bare target must not be confused with a choice of simultaneous resolution. Nor does this prove existence/descent of the auxiliary involution or the actual ramification divisor in \(\mathfrak S_2\), or the KSBA boundary comparison.

:::

::: {.problem #prob:cover-singular-equivalence title="The resolved-cover and contracted-pair comparison in families"}

Research: [research#797](https://github.com/dzackgarza/research/issues/797), [research#666](https://github.com/dzackgarza/research/issues/666).

Construct the contraction-and-quotient map on the locus of $\mathfrak R_2$ whose quotient has the properties of $\mathfrak S_2$. Determine its essential image, prove the required relative contraction and canonical-cover statements, and identify the inverse construction with its precise gerbe and simultaneous-resolution data. In particular, determine whether deck rigidification of this locus is equivalent to $\mathfrak S_2$, or what additional data and locus restrictions are necessary. The comparison must respect arbitrary base change and isomorphism sheaves, including stabilizers.

Then compare these functors with $\mathcal C_2$ and $\mathcal K_2$: characterize exactly when the auxiliary involution and contraction exist, and determine their forgetting maps. The fibrewise local $\frac14(1,1)$ calculation supplies none of these family assertions. A raw equivalence that forgets the cover's deck subgroup cannot be fully faithful, since that nontrivial automorphism maps to the identity; @prop:coble-cover-root-gerbe gives the corresponding rigidification for the smooth branch-pair problem. These are the original geometric comparison obligations of research#666, with the necessary inertia correction made explicit.

For the bare target, use the relative contraction and Cartier descent of @thm:coble-relative-degree-two-contraction. Determine the essential image and fibres of $\mathfrak{Res}_2\to\mathcal V_2$ over arbitrary bases: characterize simultaneous resolutions, the necessary base changes and Weyl data, and their isomorphism sheaves. The geometric-point equivalence does not answer this relative question. Determine separately the image and fibres of $\mathfrak S_2\to\mathcal V_2^{\mathrm{one}}$: when do the auxiliary involution and fixed divisor exist, and when can they be recovered from $(Z,a^\sharp)$? Compare the one-node locus with the wider $\mathcal V_2$ admitting additional Du Val points, and determine their actual geometric period images. Neither the direct one-node construction nor its arithmetic group may redefine the full target.
:::

## Four arithmetic groups that must not be conflated {#sec-four-groups}

Fix an embedded root $\alpha\in T_{\mathrm{En}}$ and put $T_{\Co}=\alpha^\perp$.
There are at least four natural groups.

::: {.definition #def:unpolarized-centralizer-image title="The image of the unpolarized centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co}^{\mathrm{dir}}$"}
Dropping the degree-$4$ polarization (@def:numerical-polarization) and the del Pezzo involution from the labeled datum gives the image

\[
\Gamma_{\Co}^{\mathrm{dir}}
 :=\im\left(
 Z_{O(L_{K3})}(I_{\Co})_{\alpha,\mcc}
 \too O^+(T_{\Co})
 \right).
\]

The chamber in this displayed group belongs to a specified marked member. The universal group $\Gamma_\Co$ is instead the monodromy of the anti-invariant integral VHS on the universal K3 family over the cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)); it equals $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. That theorem realizes the full ambient restriction image by paths of actual marked families. It does not identify a chamber stabilizer at every special member with the universal image.

The labelled plane-presentation group $\Gamma_\Co(B)$ is separately defined in @def:coble-family-unpolarized(3) and lies in $\widetilde\Orth^+(T_\Co)$; its specified integral lift has the residual central-sign question @qst:gamma-co-sign-is-realised. Neither this presentation group nor the memberwise group in the display is a definition of $\Gamma_\Co$. The integral anti-invariant VHS does not descend to the surface stack (@prop:coble-cover-vhs-rigidification).
:::

::: {.definition #def:heegner-stabilizer-image title="The image of the Heegner stabilizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{Hdg}}$"}

\[
\Gamma_{\Co,2}^{\mathrm{Hdg}}
 :=\im\left(
   \Stab_{\Gamma_{\mathrm{En},2}}(\bZ\alpha)
   \too O(T_{\Co})
  \right)\cap O^+(T_{\Co}).
\]
:::

This image is the natural group of a fixed normalized Heegner component once the Enriques construction has been fixed.

::: {.definition #def:labeled-centralizer-image title="The image of the labeled centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{dir}}$"}

\[
\Gamma_{\Co,2}^{\mathrm{dir}}
 :=\im\left(
 Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha,\mcc}
 \too O^+(T_{\Co})
 \right).
\]
:::

::: {.remark #rmk:labeled-centralizer-chamber title="The chamber in the datum of the labeled centralizer"}

The chamber $\mcc$ is part of the datum of @def:labeled-centralizer-image. It is not an extra label at a member whose Picard lattice is the invariant lattice $S_{\Co,b}$: there the chamber is a function of $H$ and $\alpha$, so every element of the centralizer $Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha}$ preserves it and the group above is the one @prop:direct-eq-heegner computes, $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$. At a member whose Picard lattice is larger the chamber is cut finer and the subscript is a genuine condition on the centralizer (@rmk:chamber-pinned-scope, and @thm:chamber-subscript-is-a-condition for the element that witnesses it); it is not one on the elements that preserve the member's period, which preserve its chamber at every member (@lem:chamber-preserved-on-period). So the group below is the group of a member and not of the labels, and @thm:chamber-subscript-image proves that it changes the full image at $b_\star$: the restriction image is the Heegner group intersected with the stabilizer of $\Pic(\widehat X_b)\cap T_\Co$.
:::

This is the arithmetic group naturally attached to the autonomous lattice datum, provided the labeled rigidity theorem holds.

::: {.definition #def:geometric-monodromy title="geometric monodromy group" defines="geometric monodromy group; $\Gamma_{\Co,2}^{\mathrm{geom}}$"}
Let $\mathfrak R_2^{\mathrm{node}}$ be the full analytic substack of $\mathfrak R_2$ whose geometric objects are the one-node Horikawa cover tuples of @prop:one-node-family and @prop:tuple-of-the-construction, with the labelled conjugacy type of @thm:reflected-pair-integral-gluing and a chosen period component. Its arrows are all isomorphisms of those tuples, not only changes of plane coordinates. It retains the actual cover, both involutions, the relative Picard class and the contraction. The local marked families and connectedness are proved in @thm:B25.

Define $\Gamma_{\Co,2}^{\mathrm{geom}}$ to be the image of the fundamental group of this analytic stack on the universal anti-invariant integral local system $\mathbf T$. A base object and marking identify the image with a subgroup of $\Orth(T_\Co)$, determined up to conjugacy. This is universal monodromy for this specified auxiliary cover-tuple problem. It is distinct by definition from the image of a particular parameter family, from a member's chamber stabilizer, and from the universal image on the intrinsic $\mathcal K_2$ before their comparisons are proved.
:::

Finally, the degree-$2$ marking gives an orthogonal decomposition $A_{T_{\mathrm{En}}} \cong A_{U(2)}\perp A_{E_8(2)}$, and hence the finite subgroup $P:=O(q_{U(2)})\cross O(q_{E_8(2)})$.

Using the characteristic class $\eta/2$ to identify the remaining finite quadratic space with the Enriques discriminant space, discriminant gluing suggests the congruence subgroup

\[
\Gamma_{\Co,2}^{\mathrm{cong}}
 :=\rho_{T_{\Co}}^{-1}(P).
\]

::: {.problem #prob:group-identification title="Arithmetic comparisons and their geometric consequences"}


Research: [research#663](https://github.com/dzackgarza/research/issues/663), [research#665](https://github.com/dzackgarza/research/issues/665), [research#666](https://github.com/dzackgarza/research/issues/666).

The universal image of @def:geometric-monodromy, the chamber-preserving image of @def:labeled-centralizer-image, the Heegner image of @def:heegner-stabilizer-image and the preceding congruence group have different definitions. Their established comparison on the one-node cover-tuple stack is
\[
\Gamma_{\Co,2}^{\mathrm{geom}}
 =\Gamma_{\mathrm{lab}}
 =\Gamma_{\Co,2}^{\mathrm{Hdg}}
 =\Gamma_{\Co,2}^{\mathrm{cong}}\cap\Orth^+(T_{\Co}),
\]
where $\Gamma_{\mathrm{lab}}$ is the four-label restriction image of @thm:B25. The universal geometric equality is @thm:B25; the labelled embedding and discriminant-gluing equalities are @thm:reflected-pair-integral-gluing and @cor:gamma-hdg-is-congruence.

Write $\Gamma_{\Co,2}^{\mathrm{dir}}(b)$ for the chamber-preserving group of @def:labeled-centralizer-image at a specified marked member $b$. It equals the Heegner group when $\Pic(\widehat X_b)=S_{\Co,b}$ (@prop:direct-eq-heegner), but is strictly smaller at the member of @thm:chamber-subscript-image. The full congruence group also contains the component-reversing $s_\zeta$-coset. Thus the former unconditional four-group equality is false: neither the chamber condition nor component preservation can be suppressed.

The remaining geometric comparison is to determine the consequences of these independently defined groups for the actual functors. Under the forgetful, contraction and quotient constructions of @prob:cover-singular-equivalence, determine the essential images, allowed marking changes and induced period maps for $\mathfrak R_2^{\mathrm{node}}$, $\mathcal K_2$, $\mathcal C_2$, $\mathcal V_2$ and $\mathfrak S_2$. Compare the universal integral local systems on the cover stacks, their projective systems after deck rigidification, and the resulting stack and coarse period maps. Prove their compatibility with the Enriques restriction in @prob:comparison-theorem. Equality of restriction images on $T_{\Co}$ does not establish any of these equivalences of functors, descent statements or identifications of geometric period loci.

With $\alpha=\delta$ of @lem:coble-heegner-vector, the Heegner group here is the positive restriction group of @prop:gamma-co-in-heegner-group. Its discriminant image and index over $\widetilde\Orth^+(T_{\Co})$ are computed in @prop:gamma-cong-eq-heegner.
:::

## A lattice-theoretic stabilizer sequence {#sec-stabilizer-sequence}

There is a useful pure lattice calculation.
Let $L_0=\bZ\alpha\oplus T_{\Co}$.

The lattice $T_{\mathrm{En}}$ is an index-$2$ overlattice of $L_0$, obtained by adjoining $(\alpha+\eta)/2$.
The gluing subgroup in $A_{\bZ\alpha}\oplus A_{T_{\Co}}$ is generated by

\[
\left(\frac\alpha2,\frac\eta2\right).
\]

The class $\eta/2$ is the characteristic element of the discriminant form of $T_{\Co}\cong I_{2,9}(2)$ and is fixed by every isometry.

::: {.lemma #lem:full-stabilizer title="full orthogonal stabilizer"}
Restriction gives an exact sequence

\[
1\too\langle w_\alpha\rangle
\too
\Stab_{O^+(T_{\mathrm{En}})}(\bZ\alpha)
\too
O^+(T_{\Co})
\too1.
\]
:::

::: {.proof}

The exact sequence is the one relating the two orthogonal groups through the index-$2$ overlattice: $T_{\En}$ contains $\bZ\alpha\oplus T_{\Co}$ as an overlattice of index $2$, with $T_{\Co}=\alpha^{\perp}_{T_{\En}}$, so restriction of an isometry of $T_{\En}$ preserving $\bZ\alpha$ gives one of $T_{\Co}$.

*Surjectivity.*
An isometry $g\in O^+(T_{\Co})$ preserves the discriminant form $q_{T_{\Co}}$, since $A_{T_{\Co}}$ is computed from $T_{\Co}$ alone.
To extend it must also fix the gluing class $[\eta/2]$, and it does: by @prop:coble-discriminant-group the discriminant representation (@def:discriminant-rep) of $\Orth(T_{\Co})$ factors through the isomorphism $\Orth(A_{T_{\Co}}, q_{T_{\Co}})\iso\Orth(A^0, q_{T_{\Co}}|_{A^0})$, where $A^0$ is the index-$2$ subgroup carrying the classes of integral $q$-value, and injectivity of that restriction together with the orthogonality of the decomposition $A_{T_{\Co}} = \ZZ\overline{h}\perp A^0$ forces the image of $\overline{h} = [\eta/2]$ to be $\overline{h}$ itself.
The classes of $q$-value $\tfrac12$ modulo $\ZZ$ form the coset $\overline{h} + A^0$, of order $2^{10}$, so the value of $q$ alone does not determine $\overline{h}$.
So $g$ preserves the gluing subgroup $H$ of @thm:nikulin-gluing determined by the primitive (@def:primitive-embedding) vector $\eta$, and hence extends to the overlattice: by the gluing criterion, isometries of the two summands preserving $H$ glue to an isometry of the overlattice.
The two choices of sign of the action on the line $\ZZ\alpha$ are the two extensions, and both lie in $O^+(T_{\En})$ because $\alpha$ is negative and the positive plane is untouched.

*The kernel.*
The kernel of the restriction is the subgroup of $\Stab_{O^+(T_{\En})}(\bZ\alpha)$ acting trivially on $\alpha^{\perp}$.
Such an isometry preserves $\alpha$ (the stabilizer (@def:group-orbit) condition) and the whole of $T_{\Co}$, and acts trivially there; it therefore acts by a scalar on the rank-one complement $\bZ\alpha$, and being an isometry with $\alpha^2=-2$ the only scalars are $\pm1$.
The scalar $+1$ is the identity, and the scalar $-1$ is the reflection $w_\alpha$ in the root $\alpha$.
So the kernel is $\langle w_\alpha\rangle$, of order $2$.
:::

## Period domains {#sec-coble-period-domains}

Define $\bD_{\Co}:=\bD(T_{\Co})$.

The unpolarized Hodge quotient is naturally

\[
\mcf_{\Co}^{\mathrm{Hdg}}
 :=O^+(T_{\Co})\backslash\bD_{\Co}.
\]

For the fixed one-node cover-tuple stack of @thm:B25, write
\[
\Gamma_{\mathrm{lab}}=\Gamma^{\mathrm{lab}}_{\Co,2}
 :=\Gamma^{\mathrm{geom}}_{\Co,2}
 =\Gamma^{\mathrm{Hdg}}_{\Co,2}
 =\Gamma^{\mathrm{cong}}_{\Co,2}\cap O^+(T_\Co),
\qquad
F^{\mathrm{lab,arith}}_{\Co,2}:=\Gamma_{\mathrm{lab}}\backslash\bD_\Co.
\]
This arithmetic quotient uses a single group. The chamber-preserving group $\Gamma^{\mathrm{dir}}_{\Co,2}(b)$ of @def:labeled-centralizer-image depends on a member and cannot serve as its global denominator. A period statement for another functor must name that functor's universal local system and its monodromy, and construct the comparison map to this quotient.

The classical Coble period theorem [@DK13, Proposition 3.2] and the degree-two cover-tuple image concern specified open loci. The comparisons with the intrinsic surface, added-structure, ample, coarse and contracted moduli functors are @prob:cover-singular-equivalence and @prob:period-diagram. Equality of the fixed arithmetic groups does not identify all these moduli problems.

## The required diagram of period quotients {#sec-period-diagram}

At the level of fixed embedded period domains, one has inclusions

\[
\bD(T_{\Co})
 \subset\bD(T_{\mathrm{En}})
 \subset\bD(T_{\mathrm{dP}}).
\]

The desired quotient diagram is

\[
\begin{tikzcd}[column sep=large,row sep=large]
\mcf_{\Co,2}
  \arrow[r]
  \arrow[d]
& \mcf_{\mathrm{En},2}
  \arrow[r]
  \arrow[d]
& \mcf_{(2,2,0)}
  \arrow[r]
& \mcf_4\\
\mcf_{\Co}
  \arrow[r]
& \mcf_{\mathrm{En}}.
\end{tikzcd}
\]

A diagram of rational domains is not automatically a diagram of arithmetic quotients.
To construct each arrow, one must prove that the relevant group acts through a compatible subgroup of a common $O(L_{K3})$, and one must identify the image group.
The direct arrow to $\mcf_{(2,2,0)}$ must later be shown to factor through the Enriques Heegner component.

::: {.problem #prob:period-diagram title="Required theorem (commuting period diagram)"}

Research: [research#663](https://github.com/dzackgarza/research/issues/663), [research#665](https://github.com/dzackgarza/research/issues/665), [research#666](https://github.com/dzackgarza/research/issues/666).

The direct and Heegner arithmetic groups are compatible with the common labeled embedding chain; all arrows in the displayed diagram are well defined on quotients; and the direct Coble construction factors through the normalized $(-2)$-Heegner divisor in $\mcf_{\mathrm{En},2}$.
:::
