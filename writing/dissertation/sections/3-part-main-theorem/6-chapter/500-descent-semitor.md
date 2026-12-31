### Descent of Semitoroidal Data {#section-7-5}

In order to construct a modular compactification of the moduli space of stable Enriques pairs -- with explicit control of the boundary -- it is necessary to analyze the singularities along the boundary of the Noether–Lefschetz locus $B \subset \cpt{\fttz}$ and to pass to the normalization.
This normalization process allows the descent of the ramification semifans from $\fttz$ to $\fentwo$, which defines $\semitorcpt{\fen}$.

::: {.proposition
    title="{Normalization and Pullback Family}"
    #prop:normalization-pullback-family
}
Let $\nu: \normalize{B} \to B$ be the normalization of a reduced irreducible closed subvariety $B$ of the projective coarse stable-pair space. Then:

- $\normalize{B}$ is a normal projective variety,

- The morphism $\nu$ is finite, surjective, birational, and proper,

- If an actual stable family $(\mcz,\epsilon\mcr_Z)$ has been constructed over $B$ as a morphism to the KSBA stack, its pullback along $\nu$ is a stable family over $\normalize{B}$.
:::

::: {.proof}
Finiteness and birationality follow from Stacks Project, Tag 0BXR [@stacks-0BXR]; a finite morphism to a projective variety is projective. The last assertion follows from base change of an actual object of the stable-pair stack. Neither the existence of such an object on the coarse base nor its universality follows from normalization.
:::

::: {.remark #rmk:non-normality-nl-locus title="What does not imply nonnormality of the Noether--Lefschetz locus"}

Noninjectivity, ramification, nontransverse intersections of boundary divisors, and fixed points of a finite group do not imply nonnormality of the image. The finite map $\AA^1\to\AA^1$, $t\mapsto t^2$, has normal image. The curves $y=0$ and $y=x^2$ meet tangentially in the smooth affine plane, whose local ring is regular. The quotient of $\AA^2$ by simultaneous sign change has normal invariant ring $\CC[x^2,xy,y^2]$ despite its fixed point and quotient singularity.

For the normalization $\nu$ of a reduced variety the question is whether $\OO_B\to\nu_*\OO_{B^\nu}$ is an isomorphism. In particular, distinct points over a point under a finite birational morphism with normal source do imply nonnormality there (Stacks Project, Tag 035E, Lemma 29.55.8 [@stacks-035E]). An arbitrary period-map fibre with two points does not establish the hypotheses of that criterion.
:::

::: {.proposition #prop:500-descent-semitor-2 title="Normalization of a finite quotient and the branch-gluing obstruction"}

Let $R$ be a reduced finitely generated $\CC$-algebra on which a finite group $G$ acts, and let $\widetilde R$ be its normalization in its total quotient ring. Then
$$
\operatorname{Nor}(R^G)=\widetilde R^G.
$$
If an affine finite quotient chart has finitely generated complex ambient ring $A$ with $G$-action and the inverse image of the locus is the reduced union of distinct translates $Y_i=V(I_i)$ of a normal irreducible branch $Y_0$, put $H=\operatorname{Stab}_G(Y_0)$ and $R=A/\bigcap_i I_i$. The image has ring $R^G$ and its normalization has ring
$$
\left(\prod_i A/I_i\right)^G\cong(A/I_0)^H.
$$
The image is normal if and only if
$$
\left(\left(\prod_i A/I_i\right)/R\right)^G=0.
$$
:::

::: {.proof}

Normalization of a reduced finite-type algebra over a field is finite (Stacks Project, Tag 0BXR [@stacks-0BXR]). The action of $G$ extends to $\widetilde R$. The inclusion $R^G\subset R$ is finite: adjoin the coefficients of the orbit polynomials of a finite set of algebra generators to obtain a Noetherian subalgebra of $R^G$ over which $R$ is finite. In particular $R^G$ is Noetherian, and $\widetilde R^G$ is finite over $R^G$. It is normal: $\widetilde R$ is a product of normal domains, $G$ permutes the factors, and the invariants on an orbit of factors identify with invariants of one normal domain under its stabilizer. For a normal domain $D$, an element of the fraction field of $D^G$ integral over $D^G$ belongs to $D$ by integrality and is invariant, hence lies in $D^G$.

Choose a nonzerodivisor $c\in R$ clearing denominators of a finite set of generators of $\widetilde R$ over $R$ and put $d=\prod_{g\in G}g(c)$. Then $d$ is an invariant nonzerodivisor and $R[1/d]=\widetilde R[1/d]$. Localization at $d$ commutes with taking invariants. These opens are dense on every component, so the finite map with normal source is birational and is the normalization.

For the branch model, the contraction of $I_0$ to $A^G$ equals that of $\bigcap_i I_i$, since invariant elements belong to all the translates if they belong to one. Taking invariants commutes with the quotient by the invariant ideal by averaging in characteristic zero. The distinct translates are the irreducible components and their rings are normal, so $\widetilde R=\prod_i A/I_i$. The preceding normalization theorem and the exactness of invariants prove the formula and criterion.
:::

::: {.theorem #thm:enriques-nl-interior-multibranch title="Actual nonnormality on the smooth double-quadric locus"}
The reduced Enriques Noether--Lefschetz image, and its reduced coarse KSBA closure $B$, have nonnormal points already in the locus of smooth double-quadric K3 pairs. A family of examples is the double cover branched over $C=(h(x^2)=y^2+y^{-2})$ for the general degree-two functions $h$ specified below. Each example has three inequivalent degree-two polarized Enriques structures over the same K3 ramification pair. The normalization map here is the finite birational map from the degree-two numerically polarized Enriques quotient proved by Alexeev–Engel–Garza–Schaffler [@AEGS25, Lem. 2.8], not a morphism of generic degree two and not a map from unpolarized Enriques moduli. The double-quadric construction used below is their §2.1 model, whose historical antecedents in Cossec, Horikawa and Enriques they identify in Remark 2.1. The particular choice of branch curve and the ensuing fibre calculation are separate applications of those published inputs, without any claim of research priority.
:::

::: {.proof}
### 1. Construct a smooth branch curve with three inequivalent product involutions

On the second projective line put
\[
G=\{1,\ y\mapsto-y,\ y\mapsto1/y,\ y\mapsto-1/y\},\qquad
g(y)=y^2+y^{-2}.
\]
This is the degree-four Galois quotient by the Klein four group G, branched exactly at infinity, 2 and -2. This follows either by differentiation including the poles or by observing the fixed points of the three nonidentity elements; each branch fiber consists of two points of ramification index two.

On the first projective line put \(f(x)=h(x^2)\), where \(h:\mathbb P^1\to\mathbb P^1\) has degree two. Choose its two distinct critical values \(b_1,b_2\) outside the three branch values of g, say 0 and 1. Write \(a_1=h(0)\), \(a_2=h(\infty)\); choose these two distinct, disjoint from the b's and from the branch values of g. They can be varied independently in this open set: start with \(h_0(z)=z^2/(1+z^2)\), choose distinct preimages \(z_i\) of \(a_i\) under \(h_0\), and precompose \(h_0\) with a projective linear transformation taking 0 and infinity to \(z_1,z_2\), respectively. The resulting f has precisely four branch values: over each \(b_i\) its ramification partition is (2,2), and over each \(a_i\) it is (2,1,1). This follows by composing the degree-two maps, since neither 0 nor infinity is a critical point of h.

Define the closed fiber product
\[
C=\{(x,y)\in\mathbb P^1\times\mathbb P^1:f(x)=g(y)\}.
\]
In homogeneous coordinates its equation is the cross-product of the two coprime pairs of degree-four forms, so it has bidegree (4,4). The two maps have disjoint branch loci: in a local coordinate on the common target at least one of the maps is étale, so the equation has a nonzero first derivative. Thus C is smooth, including over poles. It is also connected and hence irreducible: distinct components of a smooth curve would be disjoint, whereas two effective curve classes (r,s),(u,v) on the quadric have intersection rv+su; a disjoint union can only consist of fibers of one ruling, contrary to the total class (4,4).

Let \(s(x)=-x\). For every nonidentity \(k\in G\), the involution \(\tau_k=(s,k)\) preserves C and has four fixed points on the quadric. None belongs to C, because the f-values at 0 and infinity are the a's whereas the g-values of fixed points of k are branch values of g. These are exactly the hypotheses of AEGS §2.1 after independent changes of coordinates on the two rulings.

### 2. Prove inequivalence under automorphisms of the actual branch pair

It is essential here to rule out conjugation, not simply to count the three involutions.

First, the projection \(C\to\mathbb P^1_x\) is a connected degree-four Galois cover with deck group G, since G acts over x and has order equal to the degree. By contrast the projection \(C\to\mathbb P^1_y\) has degree four and has fibers with ramification partition (2,1,1): take any y with \(g(y)=a_i\), which is an unramified point of g. Such a partition is impossible for a Galois cover (the deck group is transitive on each geometric fiber, hence the ramification indices agree). Therefore no automorphism of the quadric preserving C interchanges the rulings. Every such automorphism is a pair \((A,M)\) of projective linear maps. Here one uses the two extremal rays of the nef cone of the quadric: a ruling-preserving automorphism induces maps on both bases, which determine it.

For the projection to y, the points of the base with partition (2,2) form the eight-point set
\[
D_b=g^{-1}(\{b_1,b_2\}),
\]
and those with partition (2,1,1) form the eight-point set \(D_a=g^{-1}(\{a_1,a_2\})\). Thus M preserves both sets individually. The group \(H=\operatorname{Aut}(\mathbb P^1,D_b)\) is finite, since a projectivity is determined by three distinct images and the set has eight distinct points. It contains G.

For a general allowed choice of the a's, the stabilizer in H of \(D_a\) is exactly G. Here is a proof of the genericity assertion, rather than an assumption of absence of accidental symmetry. For any \(M\in H\setminus G\), the rational maps \(g\circ M\) and g differ, since the deck group of g is precisely G. Choose y avoiding all exceptional values with \(g(My)\ne g(y)\), and take \(a_1=g(y)\) and \(a_2\ne g(My)\) subject to the preceding open conditions. Then y belongs to \(D_a\), but My does not. So the condition \(M(D_a)=D_a\) is a proper closed condition on the open parameter space of allowed unordered pairs \(\{a_1,a_2\}\): equivalently the two binary forms defining the degree-eight reduced divisors \(D_a\) and \(M^*D_a\) must be proportional, expressed by vanishing of their coefficient minors. Since H is finite, all these proper conditions can be avoided simultaneously in the irreducible parameter space. The construction of h in step 1 realizes every such pair. Conversely every member of G preserves every such divisor. This proves the exact claim.

It follows that every automorphism \((A,M)\) of the branch pair has \(M\in G\). Since G is abelian, conjugation by \((A,M)\) preserves the second component k of \(\tau_k\). The three choices of nonidentity k are therefore pairwise nonconjugate in \(\operatorname{Aut}(\mathbb P^1\times\mathbb P^1,C)\). No claim about the unpolarized automorphism group of the K3 surface is necessary.

### 3. Pass to the actual moduli map and its normalization

Take the double cover \(\pi:X\to\mathbb P^1\times\mathbb P^1\) branched in C, with deck involution j and ramification divisor R. It is smooth, and the double-cover canonical bundle formula gives \(K_X=0\); the decomposition \(\pi_*\mathcal O_X=\mathcal O\oplus\mathcal O(-2,-2)\) gives \(H^1(\mathcal O_X)=0\). Thus it is a K3 surface. Its degree-four polarization is \(L=\pi^*\mathcal O(1,1)\), with \(L^2=4\), and \(R\sim2L\).

For each \(\tau_k\), AEGS §2.1 gives the commuting free Enriques lift \(\epsilon_k\). Concretely in coordinates diagonalizing the two involutions the equation is \(z^2+F(x,y)=0\) with F invariant (an anti-invariant section would vanish at a joint fixed point); the lift \((x,y,z)\mapsto(-x,-y,-z)\) is free because the branch avoids those four points and the weight-two trivializations on the other affine charts give the same sign on z. The quotient is a smooth Enriques surface. The polarization descends as the degree-two numerical class of §2.1, with square 2 and ample since its pullback is ample. One can also see descent directly: the usual product linearization of \(\mathcal O(1,1)\) under \(\tau_k\) pulls back to an order-two linearization under the free action \(\epsilon_k\); free finite descent then gives the line bundle.

All three objects have exactly the same image (X,j,L), hence (X,R), in the del Pezzo K3 moduli. If two degree-two numerically polarized Enriques quotients were isomorphic, AEGS Remark 2.2 would induce an isomorphism of their entire intrinsic double-cover diagrams, giving a conjugation of the corresponding \(\tau_k\)'s by an automorphism of the same quadric branch pair. This is excluded by step 2. In particular no assumption that *all* Enriques involutions of an unpolarized K3 are nonconjugate is being made; the intrinsic polarization diagram is what distinguishes these points.

By AEGS Lemma 2.8 the period quotient map is finite birational onto the reduced image from a normal domain quotient. Its fiber at this point contains at least the three distinct points just constructed. A finite birational morphism onto a normal integral scheme is an isomorphism (Stacks Project, Lemma 29.55.8, Tag 035E [@stacks-035E]), so the image is nonnormal there. This point lies in the open smooth double-quadric locus, on which the period moduli and the KSBA moduli of the ramification pairs coincide (AEGS §§2.1, 2.3–2.4). Restriction of the reduced closure B to this open is the reduced NL image; normality is local. Hence B is nonnormal there as well.


:::

::: {.theorem #thm:enriques-nl-interior-conductor title="Completed local ring and conductor at the three-structure point"}
For a general point $p$ constructed in @thm:enriques-nl-interior-multibranch, let $H=\langle s\rangle\times G\simeq C_2^3$. The normalization has exactly three points over $p$. With the character blocks $t,x_i,y_i,z$ specified in the proof and $\{i,j,k\}=\{1,2,3\}$, put
$$D_i=\CC[[t,x_i,y_j,y_k]]^H,\qquad E_k=\CC[[t,y_k]]^H.$$
Then
$$
\widehat{\OO}_{B,p}=\{(F_i)\in\prod_iD_i:F_i|_{t,y_k}=F_j|_{t,y_k}\ \text{for every pair }i,j\},\qquad
\operatorname{Nor}(\widehat{\OO}_{B,p})=\prod_iD_i.
$$
The conductor in the normalized ring is $\prod_iJ_i$, where
$$J_i=((x_i)+(y_j)(y_k))\CC[[t,x_i,y_j,y_k]]\cap D_i.$$
It is radical. The nonnormal locus has three six-dimensional pairwise-intersection germs in this ten-dimensional germ, with common four-dimensional intersection; the completed local ring is seminormal. These statements concern this actual interior point and do not specify the global Type II/III boundary conductor.
:::

::: {.proof}
### 1. The exact stabilizer and why the chart applies

Keep the notation of that construction: \(C=(f(x)=g(y))\) with \(f=h(x^2)\), \(g=y^2+y^{-2}\), \(s:x\mapsto-x\) and \(G=\{1,k_1,k_2,k_3\}\cong C_2^2\). Use the same general choices of the two \(a\)-values avoiding accidental symmetry. The two projections have distinct Galois behavior, ruling out a ruling interchange. The construction in the preceding theorem using the ramification partitions over \(D_a,D_b\) shows that every branch-pair automorphism \((A,M)\) has \(M\in G\). Thus \(g\circ M=g\), so \(f\circ A=f\) (the projection from \(C\) onto the first ruling is surjective). The deck group of the degree-four function \(f\) has order dividing four, contains \(s\), and cannot have order four: the \((2,1,1)\) ramification fiber is incompatible with a Galois cover. Hence the full branch-pair stabilizer is exactly
\[
 H=\langle s\rangle\times G\cong C_2^3.
\]
The branch equation is invariant in the natural linear representation on \(H^0(\mathbb P^1\times\mathbb P^1,\mathcal O(4,4))\): both homogeneous numerator and denominator of \(f\) are even in the first coordinates; those of \(g\) are \(y_0^4+y_1^4,\ y_0^2y_1^2\), invariant under sign and interchange. The degree-four representations descend from \(\mathrm{SL}_2\) to \(\mathrm{PGL}_2\); choosing determinant-one lifts of these involutions gives the same signs.

Here the finite-quotient chart really is a moduli chart, not a hypothetical reflection arrangement. The open moduli stack of smooth quadric branch pairs is the quotient of the smooth-curve open in \(\mathbb P H^0(\mathcal O(4,4))\) by \(\operatorname{Aut}(\mathbb P^1\times\mathbb P^1)\). The quadric is rigid (\(H^1(T_Y)=0\) from \(T_Y=\mathcal O(2,0)\oplus\mathcal O(0,2)\)); thus this also gives its full local deformation space modulo changes of coordinates. The stack is separated DM: it is the smooth quadric-pair locus of stable pairs \((Y,\tfrac34 C)\), since \(K_Y+\tfrac34 C=\mathcal O(1,1)\) is ample and the smooth boundary has coefficient less than one. Use [@AEGS25, §2.4] for the stable-pair moduli theorem, and [@AOV08, Theorem 3.2 and Corollary 3.3], for the étale-local finite quotient over the coarse space in characteristic zero. Completing at the orbit of the chosen object gives the invariants of the completed smooth local chart under its stabilizer \(H\): indeed in a finite quotient the completion upstairs is a product over the orbit, and taking invariants identifies that product with the invariants of one factor under its stabilizer. The formal coordinate action can be made linear by taking an \(H\)-equivariant lift of the cotangent space into the maximal ideal (average a linear splitting), then using the formal inverse function theorem.

For comparison with the actual K3-pair moduli, use [@AEGS25, §2.1, Remark 2.2, Definitions 2.6--2.7 and Lemma 2.8]. The smooth double-quadric locus is described by these branch pairs. In more detail, the branch double cover has unique square-root line bundle \(\mathcal O(2,2)\), and choices of its squared-bundle identification are locally equivalent, with deck group of order two as the residual kernel. In families with the del Pezzo involution the finite quotient and branch recover the quadric pair; in the formal smooth-quadric neighborhood this follows also from splitting the cover algebra into invariant and anti-invariant summands and the rigidity of the quotient quadric. Conversely taking its square-root double cover gives the K3 pair. The deck kernel acts trivially on this deformation chart. There is no additional local identification from forgetting the deck involution: the ramification divisor determines \(L\) by \(2L=R\) (the smooth K3 Picard group is torsion-free), and the complete linear system \(|L|\) is the double cover onto the quadric. Its deck involution is intrinsic. Equivalently, the finite unramified inertia of stable pairs, restricted to the type-(2,2,0) involutions, has exactly one point over this smooth pair: the invariant degree-four class is the half-ramification class and its linear system is the quotient map. Locally the forgetful map is a closed immersion onto its reduced image, by Nakayama applied to the finite algebra with one reduced point in the fiber; taking coarse invariants is exact. Thus using the branch-pair chart on the open smooth double-quadric locus does not introduce extra normalization or a marked cover of \(B\).

A base involution of \(H\) with only one nonidentity factor fixes ruling fibers, which meet \(C\); neither of its lifts can be free, since a branch point has a unique point upstairs. The identity projects only the identity and deck involution, neither a free nontrivial Enriques involution. The three \(\tau_i=(s,k_i)\) have four joint fixed points disjoint from \(C\), and each has precisely one free lift by the double-cover formula in AEGS §2.1. They are central in \(H\) and hence not conjugate. In the finite quotient chart every nearby automorphism comes from an element of \(H\), and the fixed loci of these three elements represent the three choices of product involution; the avoidance condition stays open. The product versus single-factor distinction is constant locally (the corresponding involution types on the two smooth rulings are discrete). Therefore the reduced germ of the **actual** NL image, and hence of its closure \(B\) at this point, is the quotient of the union of the three fixed-space germs, with no extra branches. This uses the intrinsic degree-two diagram of Remark 2.2 and the finite normalization of Lemma 2.8, not a claim about all unpolarized Enriques structures.

### 2. Exact character computation

Let \(\epsilon\) be the nontrivial character of \(\langle s\rangle\), and \(\chi_i\) the nontrivial character of \(G\) with kernel \(\{1,k_i\}\). On binary quartics every nontrivial involution has trace one (eigenvalues \(+1,-1,+1,-1,+1\) in coordinates diagonalizing it). Thus the first five-dimensional representation has multiplicities \(3,2\) for \(1,\epsilon\); the second has multiplicity 2 for the trivial character and 1 for each \(\chi_i\), by character orthogonality. The orbit tangent in the projectivization is the six-dimensional Lie algebra of the two \(\mathrm{PGL}_2\)'s: the first summand has multiplicities \(1,2\) for \(1,\epsilon\) and the second is \(\chi_1\oplus\chi_2\oplus\chi_3\) (trace \(-1\) for each nonidentity involution). The orbit derivative is injective since the stabilizer is finite. Subtract the invariant line of the equation and these Lie-algebra summands. The resulting tangent representation is
\[
 T=1^{\oplus4}\oplus\epsilon^{\oplus2}
       \oplus\bigoplus_{i=1}^3
       \big(\chi_i^{\oplus2}\oplus(\epsilon\chi_i)^{\oplus2}\big).
\]
It has dimension 18 as required; each \(\tau_i\)-fixed space has dimension 10. All characters have order two, so the same decomposition holds on coordinate functions. Denote the two coordinates for \(\chi_i\) by \(x_i\), those for \(\epsilon\chi_i\) by \(y_i\), those for \(\epsilon\) by \(z\), and the four trivial coordinates by \(t\). Each symbol denotes an entire block. Then for \(\{i,j,k\}=\{1,2,3\}\),
\[
 W_i=T^{\tau_i}=\{z=0,\ x_j=x_k=0,\ y_i=0\},
\qquad \mathbb C[[W_i]]=\mathbb C[[t,x_i,y_j,y_k]].
\]
Every pairwise intersection \(W_i\cap W_j\) has coordinates \(t,y_k\), dimension six, and the triple intersection has just \(t\), dimension four. All are scheme-theoretic coordinate intersections. The stabilizer preserves every branch individually, rather than exchanging them.

### 3. The completed local ring and its normalization

Write \(D_i=\mathbb C[[t,x_i,y_j,y_k]]^H\) and \(E_k=\mathbb C[[t,y_k]]^H\). The latter is explicitly the power series ring in \(t\) tensored, with completion, with \(\mathbb C[[a,b,c]]/(ac-b^2)\), where \(a=y_{k,1}^2,\ b=y_{k,1}y_{k,2},\ c=y_{k,2}^2\). Indeed the only effective action on that block is simultaneous sign, so the even monomials generate these invariants with exactly this relation (reduce monomials using \(b^2=ac\)).

The answer is the following complete ring, with the restriction maps obtained by setting the absent coordinate blocks equal to zero:
\[
 \boxed{\quad
 \widehat{\mathcal O}_{B,p}
   =\{(F_1,F_2,F_3)\in D_1\times D_2\times D_3:
          F_i|_{t,y_k}=F_j|_{t,y_k}\text{ for each }\{i,j,k\}=\{1,2,3\}\}.
 \quad}
\]
Its normalization is \(D_1\times D_2\times D_3\).

To prove the ring formula, first omit invariants. The formal power series ring on \(T\) maps to the product of the three coordinate-subspace rings. Its image consists exactly of tuples with equal restrictions on each pairwise intersection: inspect any monomial. If it survives on more than one component, the pairwise equalities impose exactly equality of its coefficients there. Conversely choose a single coefficient for each monomial surviving somewhere and zero for the others, giving a formal power series lifting the tuple. The kernel is the intersection of the three coordinate ideals. Now take \(H\)-invariants; exactness by averaging proves the displayed formula. Each \(D_i\) is normal (invariants in a normal domain under a finite group are normal), and the normalization claim follows from finiteness and birationality on each distinct branch as in the chapter's proposition. Alternatively it follows directly from the finite normalization of the coordinate-subspace ring followed by invariants.

### 4. Conductor, including its scheme structure

In the normalized component \(D_i\), the conductor ideal is exactly
\[
 J_i=\big((x_i)+(y_j)(y_k)\big)
             \mathbb C[[t,x_i,y_j,y_k]]\ \cap\ D_i .
\]
Here \((y_j)(y_k)\) is the ideal generated by all four products of the two coordinates of block \(y_j\) with the two coordinates of block \(y_k\). This is the invariant intersection of the two coordinate ideals \((x_i,y_j)\) and \((x_i,y_k)\), i.e. precisely the functions vanishing on both pairwise intersections of this branch with the other two. The conductor in the normalized ring is
\[
 \boxed{\mathfrak c=J_1\times J_2\times J_3\ \subseteq\ \widehat{\mathcal O}_{B,p}.}
\]

Proof: if a tuple belongs to the conductor, multiply it by the idempotent of the normalized product supported on component \(i\). The product must still satisfy the gluing equalities, forcing the \(i\)-th component to vanish on both intersections. Conversely a tuple with these vanishings satisfies all the equalities, even after multiplication by an arbitrary normalized tuple. The coordinate ideal intersection is radical, and its contraction to invariants is radical, so the conductor is radical also in the image ring. The support of the nonnormal locus in this germ is exactly the union of the three dimension-six quotient intersection germs; their common intersection is the dimension-four trivial-coordinate germ. To see equality of supports, the conductor is the annihilator of the finite normalization quotient; outside all the intersections the branch restrictions are independent, and on any intersection the component idempotents violate the gluing equalities. The completed local ring is also seminormal: if \(b^2,b^3\) lie in the ring for an element \(b\) of its normalization, the two restrictions on each \(E_k\) have equal squares and cubes; since \(E_k\) is a domain they are equal, so \(b\) itself satisfies all the gluing equalities.


:::

::: {.question #qst:enriques-nl-closure-normality title="The local rings and conductor of the unnormalized Enriques Noether--Lefschetz closure"}


Research: [research#869](https://github.com/dzackgarza/research/issues/869).

For the actual reduced closure $B$ of the degree-two Enriques image in the coarse compactified K3 pair space in [@AEGS25, Lem. 2.8 and proof of Thm. 5.9, printed pp. 587, 611--612], determine the nonnormal locus and conductor of its finite normalization map. At each boundary stratum identify its local rings, and, where a finite quotient chart as in @prop:500-descent-semitor-2 exists, identify the normal branches, their scheme-theoretic intersections and the action of the stabilizers on their gluing module. Establish that the proposed charts apply to the actual locus, or compute the conductor by another method.

For two normal branches exchanged by an involution, the cokernel of $A/(I_1\cap I_2)\to A/I_1\oplus A/I_2$ is $A/(I_1+I_2)$, by the difference map. The induced action on that cokernel is minus the action of the involution on the intersection ring. Thus the obstruction is the anti-invariant part of the intersection ring. Exchanging $x,y$ in $\CC[x,y]/(xy)$ gives normal invariants $\CC[x+y]$; exchanging $x,y$ and negating $z$ in $\CC[x,y,z]/(xy)$ gives nonnormal invariants because the intersection ring $\CC[z]$ has nonzero anti-invariants. These are tests of the criterion, not charts asserted for $B$.

The actual interior nonnormality and completed conductor at the three-structure point are @thm:enriques-nl-interior-multibranch and @thm:enriques-nl-interior-conductor. Determine the remaining global locus and the Type II/III boundary rings; the interior coordinate-subspace description is not asserted for them. This question (research#869) is stronger than the normalized compactification theorem. The distinct Coble Heegner closure is addressed in @cor:coble-polarized-semitoroidal-closures.
:::

::: {.theorem #thm:universal-family-moduli title="Classifying map from an actual stable family"}

If an actual family of stable Enriques pairs has been constructed over $B^\nu$ as a morphism to the KSBA stack, it induces the corresponding classifying morphism $\phi:B^\nu\to\cpt{\fentwo}$ to the coarse stable-pair closure, provided its general member is in $\fentwo$ and $B^\nu$ is reduced and irreducible.
:::

::: {.proof}

Compose the morphism to the stable-pair stack with the coarse moduli map. Its image lies in the closure of $\fentwo$ since the generic image lies there; on a reduced source the morphism factors through the reduced closed locus. This does not establish a universal family over a coarse moduli space.
:::

::: {.question #qst:enriques-nl-classifying-descent title="Descent of the classifying family from the stack to the normalized coarse closure"}


Research: [research#710](https://github.com/dzackgarza/research/issues/710).

Use the actual normalized involution-retaining stack $\mathfrak E$ of @prop:existence-uniqueness-universal-family, its tautological K3 family and the finite flat quotient of @thm:global-extension-enriques-involution. Construct and compare the morphism from this stack to the KSBA stack of Enriques pairs: specify the quotient boundary, prove the relative reflexive log-canonical powers are flat and commute with arbitrary base change, and compare isomorphism sheaves and the deck kernel. The explicit equivariant integral-affine, dlt and stable models in [@AEGS25, §4 and Cor. 4.9] are the required geometric inputs; flatness of invariant algebras alone is insufficient.

There is already an actual stack carrying both stable families: take the normalization of the reduced closure of the interior graph in $\mathfrak E\times\mathfrak M_{\mathrm{En}}^{\mathrm{KSBA}}$. Its projections carry the tautological families, and its coarse space is the normalization of the graph of the published coarse map $\phi$, hence $B^\nu$: its proper map to that graph has finite geometric fibres and is generically one-to-one, so its normal coarse space is the graph normalization. Determine the relation of this graph stack to $\mathfrak E$, retaining its inertia, and whether its Enriques family agrees with the finite quotient as a KSBA family over arbitrary bases. The graph construction does not by itself establish that equality.

Tautological descent to the coarse space is disproved by @prop:enriques-tautological-coarse-nondescent; any alternative rigidification or base cover must be specified as a different functor. The published coarse morphism and its finiteness remain the established theorem @thm:classifying-map-finite, independent of this stronger stack comparison. This is research#710; the local normality/conductor question is research#869.
:::

@thm:semifan-restriction gives the cone statement. At cusp $2$ of $\fentwo$, @thm:coble-restricted-semifan checks all its mirror hypotheses and identifies the restricted generalized Coxeter semifan, including the inherited marking. The restricted facet is a fundamental chamber of the full group $W^{(2,4)}(\bar S)$.

For this $B$, @prop:normalized-nl-closure-semitoroidal supplies the semitoroidal compactification induced by the ramification semifan, and @thm:classifying-map-isomorphism identifies the resulting space with the normalization of the Enriques KSBA compactification. The Coble restriction @cor:coble-polarized-semitoroidal-closures instead concerns $W_\Delta$ and $\bar\Delta$, not this Noether--Lefschetz closure $B$, and is not substituted for it. The separate residual stable-pair constancy at a Coble Heegner divisor is @prob:restricted-semifan.

::: {.construction title="Folded semifans of the normalized coarse compactification" #const:folded-semifans}
The normalized coarse Enriques KSBA compactification is the semitoroidal compactification for the five compatible semifans $\{\mathcal F_k\}_{k=1}^5$ of [@AEGS25, Def. 5.3, Lem. 5.5 and Thm. 5.9]. These are obtained by intersecting the K3 ramification semifans with the appropriate invariant cusp subspaces, with the folded integral lattice and inherited root data. The five indices label Baily--Borel zero-dimensional cusps, not five maximal-dimensional boundary components.

At cusps 2 and 4 the irrelevant reflection group is finite and the generalized Coxeter semifan is a fan of rational polyhedral cones [@AEGS25, Lem. 5.6]. Finiteness of that group does not mean that the entire arithmetic-equivariant fan has finitely many cones. The compactification is toroidal over these cusps, over their adjacent one-dimensional cusps, and over cusp $35$; it is strictly semitoroidal over the other cusps [@AEGS25, Lem. 5.7, Thm. 5.9]. The cone orbits and face incidences encode the normalized coarse strata. Their stable components and gluings use the explicit quotient models, and the conductor of the unnormalized image is the additional question @qst:enriques-nl-closure-normality.
:::

::: {.proposition title="Properties of the coarse classifying morphism" #prop:properties-classifying}
The published morphism $\phi:B^\nu\to\ksbacpt{\fentwo}$ is a finite birational morphism of projective coarse varieties and restricts to the degree-two moduli identification on the interior. It is the normalization morphism after identifying $B^\nu$ with $\normksbacpt{\fentwo}$ by @thm:classifying-map-isomorphism. The normalized source has the folded-semifan stratification of @const:folded-semifans.
:::

::: {.proof}
Interior identification is [@AEGS25, Lem. 2.8]; finiteness and the semifan comparison are [@AEGS25, proof of Thm. 5.9], detailed in @thm:classifying-map-finite. Finite birationality with normal source gives the normalization, and finite morphisms are proper. These statements concern coarse varieties, not a claimed isomorphism of DM stacks or a universal-family descent.
:::
