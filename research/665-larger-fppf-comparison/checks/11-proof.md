# The presenting section and its clopen component

## Scope

This note proves the general scheme-theoretic and fibre-product statements needed to turn an **already constructed** finite-unramified enhancement scheme with a natural presenting section into a clopen presented component. It does not assume that construction, nor does it classify enhancements away from the one-node locus.

No flatness, Noetherian, or reducedness hypothesis is needed in Lemmas 1--3.

## 1. Sections and equality loci

**Lemma 1.** Let $\pi:J\to B$ be a separated unramified morphism of schemes and let $s:B\to J$ satisfy $\pi s=\mathrm{id}_B$. Then $s$ is an open and closed immersion.

**Proof.** Since $\pi$ is unramified, $\Delta_\pi:J\to J\times_BJ$ is an open immersion; since $\pi$ is separated, it is a closed immersion. Consider
$$e=(\mathrm{id}_J,s\pi):J\longrightarrow J\times_BJ.$$
The base change of $\Delta_\pi$ along $e$ is the fixed scheme of the idempotent $s\pi$, namely the locus $x=s\pi(x)$. Its projection to $B$ is an isomorphism, with inverse $s$. Thus $s$ is this base change, so it is both an open and a closed immersion. $\square$

This is precisely Stacks Proposition 41.6.1, tag [024T](https://stacks.math.columbia.edu/tag/024T), whose proof uses the openness of the diagonal for an unramified morphism (tag [02GE](https://stacks.math.columbia.edu/tag/02GE)). The proposition explicitly requires no Noetherian hypotheses.

The same base-change argument proves a slightly more general statement needed for test families.

**Lemma 2.** Let $\pi:J\to B$ be separated and unramified. For any $B$-scheme $T$ and any two $B$-morphisms $f,g:T\to J$, their equalizer
$$\operatorname{Eq}(f,g)=T\times_{(f,g),J\times_BJ,\Delta_\pi}J$$
is an open-and-closed subscheme of $T$. In particular, if $T$ is connected, the equalizer is either empty or all of $T$.

**Proof.** The diagonal is both an open and a closed immersion, and both properties are stable under base change. $\square$

For two sections $\tau_0,\tau_1:T\to J_Y$ of an enhancement scheme, Lemma 2 says that agreement is a clopen condition on the whole test scheme, not merely a fibrewise or reduced-base condition.

## 2. The complementary component, finiteness, and base change

**Lemma 3.** Keep the hypotheses of Lemma 1, put $C=s(B)$ with its open-and-closed subscheme structure, and let $D=J\setminus C$ with its complementary open subscheme structure. Then $C\simeq B$ and
$$J=C\sqcup D$$
as $B$-schemes. If $\pi$ is also finite, both $C\to B$ and $D\to B$ are finite unramified; the first is an isomorphism.

**Proof.** Lemma 1 makes $C$ an open-and-closed subscheme. Thus $J$ is the disjoint union of its two open subschemes $C$ and $D$, and $s:B\to C$ is an isomorphism. If $\pi$ is finite, write $J=\underline{\operatorname{Spec}}_B\mathcal A$ for a finite quasi-coherent $\mathcal O_B$-algebra. Working locally over an affine open of $B$, clopen subsets of the affine scheme $J$ correspond to idempotents in its coordinate ring. This gives an idempotent decomposition
$$\mathcal A=e\mathcal A\times(1-e)\mathcal A,$$
where the first factor is $C$ and the second is $D$. Both factors are direct summands of the finite $\mathcal O_B$-module $\mathcal A$, hence finite. Both are open in $J$, hence unramified over $B$. Finally $C\to B$ is the isomorphism inverse to $s$. $\square$

The complement $D$ need not be flat, surjective, or empty. The only general flat summand supplied by the lemma is $C\simeq B$.

Everything is stable under arbitrary base change. If $u:B'\to B$, then $\pi_{B'}$ is separated unramified (and finite if $\pi$ is), $s_{B'}$ is a section, and
$$C_{B'}=C\times_BB',\qquad D_{B'}=D\times_BB',\qquad J_{B'}=C_{B'}\sqcup D_{B'}.$$
No flatness of $J$ or $D$ is used.

### Terminology: component

The word “component” here should mean **clopen subscheme**. If $B$ is connected, then $C\simeq B$ is a connected component of $J$. If $B$ is disconnected, $C$ need not be connected, so “the canonical connected component” would be too strong.

## 3. Conditional application to enhancements

Assume now, on the actual one-node invariant-$(4,4)$ locus, the geometric/constructional inputs that are outside this note:

1. the framed enhancement groupoid $\mathcal J_Y$ is represented by a finite unramified $B$-scheme $J_Y$;
2. there is a presenting section $s_{0,Y}:B\to J_Y$, natural under arbitrary base change and every intrinsic polarized-cover isomorphism;
3. the contraction is functorially determined, so transporting a choice under an underlying arrow is transport along the induced isomorphism $J_Y\to J_{Y'}$.

Then the following conclusions are rigorous.

**(a) Canonical presented component.** The image $C_Y=s_{0,Y}(B)$ is a clopen finite-unramified component isomorphic to $B$, and its complement $D_Y$ is finite unramified, possibly nonflat. No nilpotent thickening can turn a section on a connected test base gradually from presented to nonpresented: its agreement locus with $s_{0,Y}$ is clopen by Lemma 2.

**(b) Exact arrow condition.** Let $\varphi:Y\to Y'$ be a specified underlying arrow and let $\xi,\xi'$ be enhancements on a common test base. Transport along $\varphi$ gives an isomorphism $\varphi_*:J_Y\to J_{Y'}$. A lift of $\varphi$ from $\xi$ to $\xi'$ exists exactly when
$$\varphi_*\xi=\xi'.$$
In the framed formulation the lift is then unique. At $\xi=\xi'=s_0$ this equation holds by naturality, so **every** underlying arrow lifts at the canonical presenting enhancement; in particular its full underlying automorphism group lifts. This does not say that every arrow lifts at a point of $D_Y$.

**(c) Open presented condition on test objects.** If $\tau:T\to J_Y$ is any retained enhancement, the condition that it be presenting is $\operatorname{Eq}(\tau,s_{0,Y}\pi_T)$, which is open and closed in $T$. Consequently, once the analogous base changes of the proposed presented stack have been identified with these equalizers, its morphism to the full tuple stack is representable by open-and-closed immersions. This last identification is a real prerequisite: a pointwise section assertion alone is not a proof that a morphism of stacks is an open immersion.

**(d) Essential image on the locus.** Under (1)--(3), every $Y$ in the stated locus has the global presenting enhancement $s_{0,Y}$ and therefore belongs to the essential image of the forgetful functor. Any enhancement lying in $D_Y$ (when that complement is nonempty) is retained but not presenting. This is compatible with the accepted counterexample and gives neither essential surjectivity of the presented atlas onto the full tuple stack nor uniqueness of the full enhancement fibre.

## 4. Sharpness and nonflat examples

### Separatedness is necessary for closedness

Let $J$ be the line with doubled origin and $\pi:J\to\mathbb A^1$ the usual unramified, nonseparated map. Inclusion of either branch gives a section. It is an open immersion but not closed: its preimage in the other standard chart is $\mathbb A^1\setminus\{0\}$, which is not closed in that chart. Equivalently, its complement in $J$ is the other doubled origin, which is closed but not open. Thus unramifiedness alone does not give a clopen component.

### Unramifiedness is necessary for openness

For $B=\operatorname{Spec}k$ and $J=\operatorname{Spec}k[\varepsilon]/(\varepsilon^2)$, the augmentation gives a section of $J\to B$. It is a closed but not open immersion. Here $J\to B$ is finite and separated but ramified.

### Finite unramified does not imply flat, even with a canonical section

Let $B=\mathbb A^1_{\mathbb C}=\operatorname{Spec}\mathbb C[t]$ and
$$J=B\sqcup\operatorname{Spec}\mathbb C,$$
where the second point maps to $t=0$. On $B=\operatorname{Spec}\mathbb C[t]$, the finite algebra is $\mathbb C[t]\times\mathbb C$ with
$$\mathbb C[t]\longrightarrow\mathbb C[t]\times\mathbb C,\qquad p(t)\longmapsto(p(t),p(0)).$$
Then $J\to B$ is finite, separated and unramified (on the two summands it is the identity and a closed immersion). The identity summand is a canonical section and is clopen, with complement the point over $t=0$. Yet $J\to B$ is not flat: $t$ is a nonzerodivisor in $\mathbb C[t]$, but multiplication by $t$ on $\mathbb C[t]\times\mathbb C$ kills the nonzero element $(0,1)$. Tensoring with this module therefore does not preserve injectivity of multiplication by $t$ on $\mathbb C[t]$.

The same computation works after base change to a nonreduced base such as $\operatorname{Spec}\mathbb C[t,\varepsilon]/(\varepsilon^2)$. Thus neither nonflatness nor nilpotents weakens Lemmas 1--3.

### Finiteness is needed for finiteness of the complement

Over $B=\operatorname{Spec}k$, take $J$ to be the disjoint union of $B$ with infinitely many copies of $\operatorname{Spec}k$. It is separated and unramified, and the first copy is a clopen section, but the complement is not finite over $B$.
