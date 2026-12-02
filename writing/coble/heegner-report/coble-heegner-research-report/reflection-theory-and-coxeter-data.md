# Reflection theory and Coxeter data {#sec-coxeter}

## The unpolarized cusp chamber {#sec-unpolarized-coxeter}

Write

\[
I_{1,8}(2)
 =\bZ H_0\oplus\bigoplus_{i=1}^8\bZ E_i,
\qquad
H_0^2=2,
\qquad
E_i^2=-2.
\]

Define

\[
r_0=H_0-E_1-E_2-E_3,
\]

\[
r_i=E_i-E_{i+1}\quad(1\le i\le7),
\qquad
r_8=E_8.
\]

Then

\[
r_0^2=\cdots=r_7^2=-4,
\qquad
r_8^2=-2.
\]

::: {.theorem #thm:unpolarized-coxeter title="unpolarized Coble Coxeter chamber"}
A fundamental chamber (@cons:chamber-cone) for the reflection group (@def:reflection-group) (@def:group) of $I_{1,8}(2)$ is defined, for

\[
x=aH_0-\Sum_{i=1}^8b_iE_i,
\]

by

\[
b_1\ge b_2\ge\cdots\ge b_8\ge0,
\qquad
 a\ge b_1+b_2+b_3.
\]

The simple roots are $r_0,\ldots,r_8$.
The diagram is the chain

\[
r_1-r_2-r_3-r_4-r_5-r_6-r_7\dto r_8
\]

with $r_0$ attached to $r_3$ by a single edge.
:::

::: {.proof}
Signed permutations of the $E_i$ reduce to the ordered region, and the Cremona reflection in $r_0$ reduces the final inequality.
This is the standard Vinberg chamber for $I_{1,8}$, with the form scaled by $2$.

The unique maximal parabolic subdiagram (@def:parabolic-subdiagram) is obtained by deleting $r_1$ and has type $\widetilde B_7$.
The rank-$8$ elliptic subdiagrams (@def:elliptic-subdiagram) are listed in @tbl-unpolarized-elliptic.

| Deleted node | Elliptic type |
| :--- | :--- |
| $r_0$ | $B_8$ |
| $r_2$ | $A_1+B_7$ |
| $r_3$ | $A_1+A_2+B_5$ |
| $r_4$ | $A_4+B_4$ |
| $r_5$ | $D_5+B_3$ |
| $r_6$ | $E_6+B_2$ |
| $r_7$ | $E_7+A_1$ |
| $r_8$ | $E_8$ |

: Rank-$8$ elliptic subdiagrams of the unpolarized chamber. {#tbl-unpolarized-elliptic}
:::

## Orthogonal wall links {#sec-orthogonal-link}

Let $a$ be a $(-2)$ root in a hyperbolic lattice $M$, and let $b$ be another negative wall normal.
The normal inside $a^\perp$ to the intersection $b^\perp\intersect a^\perp$ is the primitive vector proportional to the orthogonal projection of $b$ to $a^\perp$.

::: {.construction #cons:wall-link title="orthogonal wall link" defines="orthogonal wall link; $b_{\operatorname{link}}$"}
Define

\[
b_{\operatorname{link}}
 :=\operatorname{prim}\bigl(2b+(b,a)a\bigr).
\]
:::

The formula is integral and defines the correct hyperplane in $a^\perp$.
It does not imply that $b_{\operatorname{link}}$ is a root of the orthogonal lattice.

## The composite involution at a cusp {#sec-cusp-coble-involution}

At the full K3-lattice level one has the composite involution $I_{\Co}=w_\alpha I_{\mathrm{En}}$.
If a primitive isotropic line $e$ is orthogonal to $\alpha$, the involutions induce actions on the cusp quotient $e^\perp/e$.
This suggests the cusp-level candidate $J_{\Co}=w_{\bar\alpha}J_{\mathrm{En}}$, where $\bar\alpha$ is the image of $\alpha$ in the cusp lattice.

This formula is not yet a direct folding theorem.
One must prove that the cusp action lifts through the full discriminant gluing and corresponds to the geometric involution, just as AEGS separately prove their lifting lemma.

## Gram data of the square K3 cusp diagram {#sec-gram-correction}

In the square K3 cusp diagram of AEGS, the two black roots $\alpha_{20}$ and $\alpha_{21}$ both have square $-4$.
The edge joining them is thick.
Therefore $(\alpha_{20},\alpha_{21})=4$.

The value $2$ gives a Gram matrix of rank $20$, incompatible with the rank-$18$ cusp lattice.
The value $4$ gives the correct rank $18$.

## Candidate wall-slice diagrams {#sec-wall-slices}

With the Gram entry of @sec-gram-correction, intersect selected Enriques chambers with selected white-root hyperplanes.
This produces four explicit hyperplane arrangements, denoted

\[
G_{\mathrm{slice}}^2,
\quad
G_{\mathrm{slice}}^3,
\quad
G_{\mathrm{slice}}^4,
\quad
G_{\mathrm{slice}}^5.
\]

The chosen roots are $\alpha_{10}$, $\alpha_0$, $\alpha_6$, and $\alpha_{16}$, respectively.
Whether the displayed walls form a complete simple system is @prob:coxeter-completeness.

::: {.theorem #thm:one-cusp-lattice title="one cusp lattice for every $0$-cusp of $\bD(T_\Co)$"}
Let $\Gamma\le\Orth(T_\Co)$ be any arithmetic subgroup (@def:hsd-arithmetic-subgroup) and let $e$ be a primitive isotropic vector (@def:isotropic-subspace) of $T_\Co$ whose line is a $0$-cusp of $\bD(T_\Co)/\Gamma$.
Then
$$e^{\perp}/\bZ e\cong I_{1,8}(2).$$
In particular the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$ and the one $0$-cusp of $F^{\mathrm{un}}_{\Co}$ have one and the same cusp lattice, and the Coxeter data by which they differ are the images $\Gamma_e\le\Orth(I_{1,8}(2))$ of their stabilizers (@def:group-orbit), not the lattice.
:::

::: {.proof}
By @prop:tco-as-twist, $T_\Co=I_{2,9}(2)$, and $O^+(T_\Co)$ is transitive on the primitive isotropic vectors of $T_\Co$ (@thm:unpolarized-cusps, whose proof is @lem:I29-plus-line-transitivity).
So there is an isometry $g$ of $T_\Co$ with $g(e)=e_0$ for the representative $e_0$ of @thm:unpolarized-cusps; it carries $\bZ e$ onto $\bZ e_0$ and hence induces an isometry $e^{\perp}/\bZ e\to e_0^{\perp}/\bZ e_0$, which is $I_{1,8}(2)$ by that theorem.
The cusp lattice therefore depends on no orbit (@def:group-orbit), and in particular on no arithmetic group (@def:arithmetic-group).
:::

::: {.remark #rmk:what-this-fixes-in-prob-coxeter-completeness-and-what-it-leaves title="The cusp-stabilizer criterion and the remaining chamber question"}
Item 1 of @prob:coxeter-completeness asks for the arithmetic cusp lattice and the image of its stabilizer.
The lattice half is one computation and is done, for every cusp at once, at @thm:one-cusp-lattice; what that item still owes is the second half, the subgroups $\Gamma_e\le\Orth(I_{1,8}(2))$, which do depend on the cusp.
Items 2 to 5 are therefore four problems on one diagram rather than one problem on four lattices, the candidates $G^2_{\mathrm{slice}},\dots,G^5_{\mathrm{slice}}$ above being read as the folded charts of that diagram at the four stabilizer images.
At the one $0$-cusp of $F^{\mathrm{un}}_\Co$, whose group is $\Orth(T_\Co)$, the full reflection group's chamber is @thm:unpolarized-coxeter and its rank-$8$ elliptic subdiagrams are @tbl-unpolarized-elliptic, so the Type III cones are determined there and the comparison with the labelled cusps is a comparison of subgroups.

::: {.lemma #lem:cusp-image-is-finite title="the cusp stabilizer image is a congruence subgroup, fixed by a finite datum"}
Let $\eta$ be a primitive isotropic vector (@def:isotropic-subspace) of $T_\Co$ of divisibility $2$ and let $K=\eta^{\perp}/\bZ\eta$.
The image $\Gamma_e$ of $\Stab_{R_{\gent}}(\eta)$ in $\Orth(K)$ is a congruence subgroup: it is the set of $\bar g\in\Orth(K)$ having a lift $\tilde g\in\Orth(T_\Co)$ that fixes $\eta$ and satisfies $\rho_{T_\Co}(\tilde g)\in P$, and the lifts of a fixed $\bar g$ have discriminant actions forming one coset of the finite group $\rho_{T_\Co}(\ker(\Orth(T_\Co)\to\Orth(K)))$.
Consequently $\Gamma_e$ is determined by a finite computation on $O(A_{T_\Co})$, not by a stabilizer (@def:group-orbit) computation in the infinite group $R_{\gent}$.
:::

::: {.proof}
$R_{\gent}=\rho_{T_\Co}^{-1}(P)$ (@prop:gamma-co-images(3)), so every element of $\Stab_{R_{\gent}}(\eta)$ has discriminant action in $P$; conversely an isometry of $T_\Co$ fixing $\eta$ whose discriminant action lies in $P$ lies in $R_{\gent}$. Hence the image is exactly the set of $\bar g\in\Orth(K)$ admitting such a lift.
Lifts exist: the section $g\mapsto\id_{U(2)}\oplus g$ of @prop:cusp-stabilizer-orthogonal-coble(2) inverts the restriction on $\Orth(K_I)$, so the image of $\Stab_{\Orth(T_\Co)}(\eta)$ is all of $\Orth(K)$.
Two lifts of one $\bar g$ differ by an element of the kernel of $\Orth(T_\Co)\to\Orth(K)$; such an element fixes $K\otimes\bQ$ and therefore acts on its orthogonal complement, the $U(2)$ summand of $T_\Co=\langle h\rangle\oplus U(2)\oplus E_8(2)$, preserving its integral structure, and that group is finite: a unipotent $f\mapsto f+ke$ or $e\mapsto e+kf$ moves a basis vector to one of square $4k$, so it is integral only for $k=0$, and what remains is the finite group of signed permutations of the two isotropic basis (@def:isotropic-basis-hyperbolic-plane) vectors.
Since $\rho_{T_\Co}$ is a homomorphism, the discriminant actions of the lifts of $\bar g$ are one coset of the image of that kernel, which is finite.
:::

::: {.lemma #lem:root-reflections-in-the-labelled-cusp title="the $(-2)$-reflections of the cusp lattice lie in the image at every labelled cusp"}
Let $\eta$ be a primitive isotropic vector (@def:isotropic-subspace) of $T_\Co$ of divisibility $2$, put $K=\eta^{\perp}/\bZ\eta$, and let $r\in K$ have $r^2=-2$.
Then the reflection $s_r$ is an integral isometry of $K$, it acts trivially on the discriminant group $A_K$, and it lies in $\Gamma_e$ for every subgroup $\Gamma=\rho_{T_\Co}^{-1}(Q)$ with $\id\in Q\le O(A_{T_\Co})$ — in particular for $R_{\gent}$.
Hence the image at a labelled $0$-cusp contains the group $W^{(-2)}(K)$ generated by the reflections in the $(-2)$-vectors of the cusp lattice, and what the $P$-condition can still exclude is the $(-4)$-reflections alone.
:::

::: {.proof}
Integrality and membership in $O^+(K)$ are Part C of `computations/reports/coble_cusp-stabilizer-orthogonal-run.txt`, which also prints that such an $s_r$ is trivial on $A_{K}$; and @prop:cusp-stabilizer-orthogonal-coble(3) records that every root of $K_I$ has divisibility $2$, so the reflection is an integral isometry of the lattice.
By @lem:cusp-image-is-finite it suffices to exhibit one lift fixing $\eta$ whose discriminant action lies in $Q$: take the section lift $\id_{U(2)}\oplus s_r$ of @prop:cusp-stabilizer-orthogonal-coble(2).
On $A_{T_\Co}=A_{\langle h\rangle}\perp A_{U(2)}\perp A_{E_8(2)}$ its action is trivial on the first two summands and $\rho_K(s_r)=\id$ on the third, so its discriminant action is the identity, which lies in every such $Q$.
Since $\ker\rho_{T_\Co}\subseteq\Gamma$, the lift lies in $\Gamma$, and $s_r$ lies in the image.
:::

::: {.lemma #lem:cusp-image-is-the-stabilizer-of-a-class title="the image of the labelled cusp stabilizer is the stabilizer of one class of $A_K$"}
Let $\eta$ be the primitive isotropic vector (@def:isotropic-subspace) $e$ of the $U(2)$ summand of $T_\Co=\langle h\rangle\oplus U(2)\oplus E_8(2)$, so that $K=\eta^{\perp}/\bZ\eta=\langle h\rangle\oplus E_8(2)$ (@prop:cusp-stabilizer-orthogonal-coble(1)), and let $\Gamma_e$ be the image of $\Stab_{R_{\gent}}(\eta)$ in $\Orth(K)$.
Then
$$
\Gamma_e=\rho_K^{-1}\bigl(\Stab_{\Orth(q_K)}(e_0)\bigr),\qquad e_0\definedas[h/2]\in A_K,
$$
so that a root $r$ of $K$ has $s_r\in\Gamma_e$ exactly when $\rho_K(s_r)$ fixes $e_0$; for $r^2=-4$ that is exactly when $4\mid(r,h)$.
:::

::: {.proof}
A lift of $\bar g\in\Orth(K)$ is $\sigma(\bar g)=\id_{U(2)}\oplus\bar g$ of @prop:cusp-stabilizer-orthogonal-coble(2), and its discriminant action on $A_{T_\Co}=A_{\langle h\rangle}\perp A_{U(2)}\perp A_{E_8(2)}$ is the identity on $A_{U(2)}$ and $\rho_K(\bar g)$ on the rest.
Every lift differs from $\sigma(\bar g)$ by an element of $\ker(\Orth(T_\Co)\to\Orth(K))$, which is trivial on $K\otimes\bQ$ and hence on $A_K=K^*/K$, so all lifts of one $\bar g$ act alike there (@lem:cusp-image-is-finite).
Since $R_{\gent}=\rho_{T_\Co}^{-1}(P)$ and $P=O(q_{U(2)})\times O(q_{E_8(2)})$ acts on the last two summands and trivially on $A_{\langle h\rangle}$, the condition that some lift have discriminant action in $P$ is exactly that $\rho_K(\bar g)$ be the identity on $A_{\langle h\rangle}$, that is that it fix $e_0$: the class $e_0$ spans that summand.
No action on the $U(2)$ block is prescribed.
For $r^2=-4$ one has $s_r(v)=v+\tfrac12(v,r)r$ on $K$, so $s_r(h/2)=h/2+\tfrac14(r,h)r$, which is $h/2$ modulo $K$ exactly when $4\mid(r,h)$; and $b_K([r/2],e_0)=\tfrac14(r,h)\bmod1$ (`computations/reports/coble_671-cusp-image-and-the-labelled-chamber-run.txt`, Part A, which computes the action on all $512$ classes rather than paraphrasing it).
:::

::: {.theorem #thm:labelled-chamber-is-the-unpolarized-chamber title="at a labelled cusp the reflection group is the full one, so the labelled chamber is the unpolarized chamber"}
In the notation of @lem:cusp-image-is-the-stabilizer-of-a-class, $\Gamma_e$ contains $s_r$ for **every** root $r$ of $K$.
Hence $W_e=W(K)$, and the chamber of $W_e$ containing the unpolarized chamber $C$ of @thm:unpolarized-coxeter is $C$ itself: the labelled diagram at a $0$-cusp is the nine-node Coble diagram, and no node is deleted.
In particular all nine simple roots $r_0,\dots,r_8$ of the unpolarized chamber are walls (@not:coxeter-polytope-faces) of the labelled chamber.
:::

::: {.proof}
*Which class $e_0$ is.*
$h$ is primitive, so $K=\bZ h\oplus h^{\perp}$ is a direct sum and $A_K=\langle e_0\rangle\perp e_0^{\perp}$ with $q(e_0)=\tfrac12$ and $e_0^{\perp}$ the discriminant form of $h^{\perp}=E_8(2)$, which is the $(a,\delta)=(8,0)$ form.
Over the $512$ classes of $A_K$ exactly one class of square $\tfrac12$ has that orthogonal complement, and in the model $\langle2\rangle_{H_0}\oplus\langle-2\rangle^{E_1,\dots,E_8}$ it is the all-ones class (`computations/reports/coble_671-cusp-image-and-the-labelled-chamber-run.txt`, Part B); that is the class of $[h/2]$ for every $h$ of square $2$ with $h^{\perp}\cong E_8(2)$ (same transcript, Part A, where $h=3H_0-E_1-\cdots-E_8$ is taken).
So $e_0$ is pinned by the lattice and not by a choice of model.

*Every root fixes it.*
A $(-2)$-root acts trivially on $A_K$ (@lem:root-reflections-in-the-labelled-cusp) and so fixes $e_0$.
Let $r=aH_0-\sum b_iE_i$ be a $(-4)$-root in the model; it is primitive, so $a^2-\sum b_i^2=-2$.
If $a$ is even then $\sum b_i^2\equiv2\pmod4$, so the number of odd $b_i$ is $2$ or $6$; if $a$ is odd then $a^2\equiv1\pmod8$ and $\sum b_i^2\equiv3\pmod4$, so that number is $3$ or $7$.
Either way the number of odd coordinates of $r$ is even, and $(r,h)=2(3a-\sum b_i)$ is therefore divisible by $4$, so $s_r$ fixes $e_0$ by @lem:cusp-image-is-the-stabilizer-of-a-class (transcript, Part C, which verifies the parity over every $(-4)$-root pattern with $|a|,|b_i|\le4$).
Hence every reflection of $W(K)$ lies in $\Gamma_e$.

*The group and its chamber.*
Every reflection in $\Gamma_e$ is the reflection in a root of $K$, so $W_e\subseteq W(K)$, and with the previous paragraph $W_e=W(K)$.
A fundamental chamber of $W_e$ is then a fundamental chamber of $W(K)$, and $C$ is one (@thm:unpolarized-coxeter); the chamber of $W_e$ containing $C$ is $C$, its simple system is $\{r_0,\dots,r_8\}$, and its diagram is the nine-node Coble diagram of @thm:unpolarized-coxeter.
:::

::: {.remark #rmk:what-this-withdraws-and-why-the-earlier-census-differed title="what this withdraws, and why the earlier census differed"}
Two statements stood in this place and are withdrawn: `thm:unpolarized-root-outside-labelled`, that $s_{r_0}\notin\Gamma_e$ at a labelled cusp, and `cor:labelled-simple-system-census`, that exactly $r_0$ of the nine simple roots is outside, on the ground that the class of $r_0/2$ "mixes $A_{\langle h\rangle}$ with $A_{E_8(2)}$".
That computation was made against the class $[H_0/2]$ of the model $I_{1,8}(2)=\langle2\rangle_{H_0}\oplus\langle-2\rangle^{E_1,\dots,E_8}$ and read as though it were the class $[h/2]$ of $A_{\langle h\rangle}$; the two are different classes.
$H_0^{\perp}$ is $\langle-2\rangle^{8}$ and $h^{\perp}$ is $E_8(2)$, and these are not isometric: their discriminant forms have $(a,\delta)=(8,1)$ and $(8,0)$, and their smallest vectors are $16$ of square $-2$ against none of square $-2$ and $240$ of square $-4$.
So no isometry of $K$ carries $H_0$ to $h$, and a criterion computed against $[H_0/2]$ is a criterion for a class that is not the cusp's.
Against $[H_0/2]$ the test reads $b([r/2],[H_0/2])=0$, which is "$a$ is even", and that is where the earlier verdicts came from; against the cusp's $[h/2]$ every root passes (`computations/reports/coble_671-cusp-image-and-the-labelled-chamber-run.txt`, Part E, prints both tables side by side).
The earlier record `computations/reports/coble_671-unpolarized-root-not-in-labelled-run.txt` stays as the record of what was run; its criterion is the $[H_0/2]$ one.
The theorem `thm:labelled-chamber-extra-wall` and the parity criterion quoted in it are withdrawn with them.
:::

::: {.remark #rmk:the-lifting-theory-the-earlier-form-of-this-section-said-was-needed title="the lifting theory the earlier form of this section said was needed"}
An earlier form of this page said that deciding the labelled image needed the $\bZ_2$-orthogonal-group theory of [@Wal62], because it asked for a lift "with a prescribed action on the other block".
It does not: $P$ contains all of $O(q_{U(2)})$, so only *some* action on the $U(2)$ block is required and the identity will do, and the only coordinate the condition pins is that of $\langle h\rangle$.
That is @lem:cusp-image-is-the-stabilizer-of-a-class, which uses nothing beyond the two facts @lem:cusp-image-is-finite already records, and it is the reason the first of the two inputs this section used to name is no longer missing.
:::

**What item 1 still waits on, at the four cusps of $\bD(T_\Co)/R_{\gent}$.** One input, and the other is supplied.
Supplied at a labelled cusp in the shape of @prop:cusp-stabilizer-orthogonal-coble, that is for the representative $\eta=e$ of the $U(2)$ summand: the image is $\rho_K^{-1}(\Stab_{\Orth(q_K)}(e_0))$ with $e_0=[h/2]$, it contains every reflection of $K$, and the labelled chamber is the unpolarized chamber (@lem:cusp-image-is-the-stabilizer-of-a-class, @thm:labelled-chamber-is-the-unpolarized-chamber).
What the four published representatives still need is the transport of that one class to each of them: for $\eta_i$ carried to $e$ by $g_i\in\Orth(T_\Co)$ the group $R_{\gent}$ is carried to $\rho^{-1}(\rho(g_i)P\rho(g_i)^{-1})$, so the class whose stabilizer is the image at the $i$-th cusp is $\rho(g_i)(e_0)$ and not $e_0$ unless $g_i$ normalizes $P$.
So the image at a labelled cusp is now a single class of $A_K$ per cusp, and the four classes are computable from the four recorded representatives.
Run 43556671111, archived as `computations/reports/coble_gco_public_incidence_source-run.log`, prints four lines `[Gamma_{Co,2}] line cusp 0` to `line cusp 3` with integral coordinate vectors, but it prints no stabilizer.
What those images are is not an infinite stabilizer computation, and an earlier form of this remark said it was; the corrected reason is @lem:cusp-image-is-finite.
The basis of that row is archived after all, in an object rather than in a transcript: the artifact `computations/reports/coble_proper_plane_stabilizer_image.json` carries the key `standard_gram`, the Gram matrix of $B=\langle1\rangle\oplus U\oplus E_8(-1)$ in the provider's standard basis, and the four printed vectors are isotropic in it (`computations/reports/coble_671-four-cusps.py`, transcript `-run.txt`; the model $\langle2\rangle\oplus U(2)\oplus E_8(-2)$ of @prop:tco-as-twist is $B(2)$, and the four are isotropic in $B$ and hence in $B(2)$).
An earlier form of this remark said that Gram was archived nowhere in the repository; that was wrong, its ground was a search of the text records and not of the artifacts, and it is withdrawn here.

**The four cusps' lattice data, computed.** With that Gram the four representatives check out and their cusp lattices follow: each is primitive, isotropic and of divisibility $2$, the four classes $[v/2]$ of $A_{T_\Co}$ are pairwise distinct singular classes, and every one of the four cusp lattices $v^{\perp}/\bZ v$ has rank $9$, determinant $512$, signature $(1,8)$, is $2$-elementary with $a=9$ and $\delta=1$, and has level profile $\set{0:136,\ \tfrac12:136,\ 1:120,\ \tfrac32:120}$.
By [@Nik80, Thm. 3.6.2] that is $\langle2\rangle\oplus E_8(-2)=I_{1,8}(2)$, so @thm:one-cusp-lattice is instantiated at the four public representatives, and the four Gram matrices are on record as the input a folding computation needs.
The input that remains is the relevance marking: "fan versus semifan" at a cusp is a statement about the walls the retained roots generate, and the dictionary from a simple root of the chamber to a curve of the Coble surface is what @warn:coble-marking records as missing, so the phrase is not yet readable at a Coble cusp at all.
:::

::: {.problem #prob:coxeter-completeness title="Required theorem (Coble Vinberg and root completeness)"}
For every polarized Coble $0$-cusp:

1. determine the arithmetic cusp lattice and the image of its stabilizer;

2. run Vinberg's algorithm or prove a two-sided root-link theorem;

3. prove that the resulting simple roots define a fundamental chamber;

4. compute the chamber automorphism group and reflection index; and

5. enumerate all maximal parabolic and elliptic subdiagrams modulo the full arithmetic group.
:::

The reflections of $T_\Co$ that lie in $\widetilde\Orth^+(T_\Co)$ are given by @prop:gamma-co-reflective-set, and the index in $\widetilde\Orth^+(T_\Co)$ of the group they generate is @qst:gamma-co-generators.

## Appendix: candidate wall-slice arrangements {#sec-appendix-wall-slices}

This appendix gives the finite arrangements obtained by slicing selected AEGS Enriques chambers by selected white-root hyperplanes, with the Gram entry of @sec-gram-correction.
Whether each is a complete Coxeter diagram is @prob:coxeter-completeness.

White vertices below have square $-2$ and black vertices have square $-4$.
A double arrow denotes the non-simply-laced Coxeter edge between roots of unequal length; $==$ denotes a thick edge; and $\cdots$ denotes a dotted edge.

### Slice over the triangular AEGS cusp {#sec-slice-2}

The arrangement $G_{\mathrm{slice}}^2$ has nine vertices.
The vertices $c_0,\ldots,c_7$ are black and $c_8$ is white.
Its edges are

\[
c_0-c_3,
\qquad
c_1-c_2-c_3-c_4-c_5-c_6-c_7\dto c_8.
\]

This arrangement agrees with the standard unpolarized chamber after a relabelling.

### First square-cusp slice {#sec-slice-3}

The white vertices are $c_0,c_7,c_8$ and the black vertices are $c_1,\ldots,c_6,c_9,c_{10}$.
The nonzero edges are

\[
c_0\dto c_1,
\qquad
c_0==c_8,
\]

\[
c_1-c_2-c_3-c_4-c_5-c_6\dto c_7,
\]

\[
c_3-c_9,
\qquad
c_7\dto c_{10},
\qquad
c_8\cdots c_{10}.
\]

### Second square-cusp slice {#sec-slice-4}

The white vertices are $c_5,c_7$ and all other displayed vertices are black.
The edges are

\[
c_0-c_1-c_2-c_3-c_4\dto c_5,
\]

\[
c_0-c_6\dto c_7,
\qquad
c_0-c_8,
\qquad
c_4-c_9.
\]

### Third square-cusp slice {#sec-slice-5}

The white vertices are $c_0,c_8,c_9,c_{10},c_{11}$ and the black vertices are $c_1,\ldots,c_7,c_{12}$.
The edges are

\[
c_0\dto c_1,
\qquad
c_0\dto c_7,
\qquad
c_0==c_{11},
\]

\[
c_1-c_2-c_3-c_4-c_5-c_6-c_7,
\]

\[
c_2\dto c_8,
\qquad
c_4\dto c_9,
\qquad
c_6\dto c_{10},
\]

\[
c_8\dto c_{12},
\qquad
c_{10}\dto c_{12},
\qquad
c_9==c_{11},
\qquad
c_{11}\cdots c_{12}.
\]
