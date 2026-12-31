# Candidate proof: both normalized graph fibres at the extra-node endpoints

## Statement

Let $F_{\rm res}=(F_0,C/2+\varepsilon W_D)$ and $F_{\rm con}=(Z_c,\varepsilon\bar W)$ be the two explicit stable pairs already computed for the fixed-node pencil, and let $y\in Y_{\rm res}$ and $z\in Y_{\rm con}$ be their normalized coarse classes. Every normalized graph point above $y$ (respectively $z$) has the other coarse pair $F_{\rm con}$ (respectively $F_{\rm res}$). Both graph projections therefore have finite fibre at the corresponding endpoint and are isomorphisms on neighbourhoods of the two endpoints. This makes no assertion at any other boundary point.

## 1. A trait through a graph point

For an arbitrary normalized graph point above $y$ or $z$, first take the corresponding point of the unnormalized reduced graph and a coarse point of the common high-weight model above it. An étale atlas and a smooth curve through a lift supply a trait $T$ over $\mathbb C$, with generic point in $U$ and with the chosen graph point as closed high-weight class. Pull back the universal normalized marked family. Its two reductions are genuine stable families over $T$; separatedness identifies their closed coarse classes with the two coordinates of the selected graph point. Thus it is enough to identify the opposite stable reduction of every such trait from its one given endpoint, including its horizontal marking.

The special surfaces here are geometrically integral and normal. Their flat families over $T$ are normal: $S_2$ follows from flatness and normality of the fibres, and $R_1$ at a codimension-one point over $0$ follows because the uniformizer generates the maximal ideal of the one-dimensional local ring there.

## 2. Forward: the increased-weight relative log canonical model

Start with the resolved stable family $f:\mathcal S\to T$, with special pair $F_{\rm res}$ and horizontal divisors $\mathcal C,\mathcal W$. Put $c_1=(1+\varepsilon)/2$ and
$$D=K_{\mathcal S/T}+c_1\mathcal C+\varepsilon\mathcal W.$$
The given stable log class differs from $D$ by $-\varepsilon\mathcal C/2$, so $D$ is $\mathbb Q$-Cartier. On the generic and special fibres the increased-weight pairs are klt: this was computed at the special $A_1$ points and at the special $1/4(1,1)$ point. Ample support and klt support of an effective $\mathbb Q$-Cartier divisor are fibre-local properties; on the special fibre $D_0$ is the pullback of the ample contracted log class, with null locus exactly $C$. Hence $D$ is relatively nef and big. Inversion of adjunction gives log canonicity after adding the reduced special fibre.

Choose $m$ sufficiently divisible. On each fibre $\mathcal S_t$ the Cartier divisor $mD_t$ satisfies $mD_t-(K_{\mathcal S_t}+c_1\mathcal C_t+\varepsilon\mathcal W_t)=(m-1)D_t$, which is nef and big. Fujino, *Fundamental theorems for semi log canonical pairs*, Theorems 1.10 and 1.16, gives higher vanishing and, after a further Veronese, relative generation. Stacks Project, Lemma 36.30.4 (Tag 0B91), and cohomology and base change identify the direct images after arbitrary base change, while degree zero uses reduced geometrically connected fibres and $f_*\mathcal O_{\mathcal S}=\mathcal O_T$. Flatness of all graded pieces therefore gives flat relative Proj commuting with arbitrary base change. Its special fibre is the contraction of $C$ to $F_{\rm con}$, not the empty Proj of negative powers of $\mathcal C$.

To identify this Proj with the already existing contracted stable reduction, use a common regular log resolution, exactly as in `thm:coble-two-pair-arcwise-models`. Include coefficient one on the reduced vertical support and on every horizontal prime exceptional over the generic resolved surface, and coefficient $c_1$ on the strict transform of $C$. On the contracted side, the coefficient at the last horizontal prime is zero by the generic crepant identity. Both pullback log divisors differ from this common log divisor by effective exceptional divisors. Normality and the projection formula identify their sufficiently divisible section rings after discarding the common twist by the special fibre. The boundary is the strict horizontal pushforward. This identifies the contracted stable reduction and proves arbitrary-coefficient specialization of its log section ring on every such trait.

## 3. Reverse: a simultaneous extraction of the persistent Wahl point

Start instead with a contracted stable family $f:\mathcal Z\to T$ with generic point in $U$ and special pair $F_{\rm con}$.

### 3.1. The underlying family is $\mathbb Q$-Gorenstein

On the generic contracted Coble surface, `prop:coble-log-enriques-resolution` gives $2K\sim0$; equivalently, on its minimal resolution $2K_S+C\sim0$ and $\mu^*(2K_Z)=2K_S+C$. After finite base extension a rational function witnessing this linear equivalence descends to the generic function field. Extend it to the function field of $\mathcal Z$. Its divisor differs from $2K_{\mathcal Z/T}$ only vertically. Since $\mathcal Z_0$ is integral and reduced, there is only one vertical prime, and it is principal over the trait. Thus $2K_{\mathcal Z/T}$ is principal and in particular Cartier. The relative dualizing module is compatible with base change because the fibres are Cohen–Macaulay; Stacks Project, Lemma 48.23.3 (Tag 0C0Z), provides the flat Cohen–Macaulay dualizing statement. Its locus of invertibility is open. Consequently the non-Gorenstein locus has the same single generic and closed point as the two fibres' $1/4(1,1)$ points, and after finite base extension their common point extends to a section $\sigma:T\to\mathcal Z$.

### 3.2. The completed local germ is a product

Trivialize $2K_{\mathcal Z/T}$ locally along $\sigma$. The cyclic algebra $\mathcal O_{\mathcal Z}\oplus\omega_{\mathcal Z/T}$, with multiplication chosen by that trivialization, gives the index-one cover over $\sigma$. It is a flat Cohen–Macaulay family and its dualizing module commutes with base change. On the special fibre, its multiplication agrees with the canonical index-one-cover multiplication away from the isolated non-Gorenstein point; $S_2$ extension identifies it everywhere. Thus the special germ is an equivariant deformation of the $A_1$ index-one cover and the completed family along $\sigma$ is a $\mathbb Q$-Gorenstein deformation of $1/4(1,1)$.

Hacking, *Exceptional bundles associated to degenerations of surfaces*, equation (2.1) and the paragraph following Remark 2.1, gives the versal $\mathbb Q$-Gorenstein deformation. At $n=2,a=1$ it is
$$\{xy=z^2+s(t)\}/\mu_2,\qquad (x,y,z)\mapsto(-x,-y,-z),\qquad s(0)=0.$$
The fixed locus of the action on the total space is $(x=y=z=0)$, which lies entirely over $s(t)=0$. If $s$ were not identically zero, every generic fibre would be free of fixed points and hence Gorenstein downstairs, contrary to the horizontal non-Gorenstein section $\sigma$. Therefore $s\equiv0$, and the completed germ of $(\mathcal Z,\sigma)$ over $T$ is the product of the quarter singularity with $T$.

### 3.3. Extraction and recovery of the marking

Blow up the ideal of $\sigma(T)$ in $\mathcal Z$ and write $\mu:\widehat{\mathcal S}\to\mathcal Z$ for this projective morphism. Locally the quarter surface is the cone on the fourth Veronese of $\mathbb P^1$. Its vertex blowup is the total space of $\mathcal O_{\mathbb P^1}(-4)$: on the two standard charts the other degree-one generators are powers of the ratio $v/u$, respectively $u/v$. The product presentation proves this over the completed base. Faithfully flat descent gives flatness of the algebraic blowup near the exceptional locus and identifies its two fibres: each is the minimal resolution of the quarter point with one $(-4)$-curve, not a special-fibre surface component. Away from $\sigma$ the blowup is an isomorphism. Hence $\widehat{\mathcal S}$ has reduced geometrically connected normal projective fibres, with generic resolved Coble surface and special surface $F_0$. Let $\mathcal E$ be its exceptional relative curve.

The original horizontal marking is $\mathbb Q$-Cartier because both the original stable log class and $2K_{\mathcal Z/T}$ are $\mathbb Q$-Cartier. Define
$$\mathcal W'=\mu^*\bar{\mathcal W}-\tfrac12\mathcal E.$$
On each fibre, intersecting the complete pullback with the $(-4)$-curve gives exceptional coefficient $1/2$; hence $\mathcal W'$ is the horizontal strict transform. Restricting a sufficiently divisible Cartier multiple and using the same product charts gives special marking $W_D$, while the generic marking is the prescribed $W$. Similarly
$$K_{\widehat{\mathcal S}/T}=\mu^*K_{\mathcal Z/T}-\tfrac12\mathcal E.$$
So the new boundary is $\mathcal E/2+\varepsilon\mathcal W'$, its log class is $\mathbb Q$-Cartier and relatively ample (both fibre classes are ample), and its generic and special pairs are the already proved stable resolved pairs. Inversion of adjunction gives log canonicity after adding the special fibre.

Finally identify this extracted family with the actual resolved stable reduction by the same common-regular-resolution and effective-exceptional-discrepancy comparison used in Section 2. Their generic pairs agree. The special pair is therefore precisely $F_{\rm res}$, with no additional $C$-coefficient in its marking. The common-resolution identity also identifies the coefficient-changing section rings; there is no inference from the isolated special surface to an arbitrary family.

## 4. Normalized fibres and the local comparison

Section 2 assigns $F_{\rm con}$ to every trait selected in Section 1 above $y$, and Section 3 assigns $F_{\rm res}$ to every such trait above $z$. Thus each specified projection fibre maps to the single stated unnormalized coarse class. The normalizations of the reduced closures and of the reduced graph have finite fibres over those coarse classes, so the normalized fibre is a finite set.

Each $\pi_e$ is proper and birational to a normal target. Stacks Project, Lemma 37.44.2 (Tag 02UP), makes it finite over a neighbourhood of the endpoint, and a finite birational morphism of integral varieties over a normal target is an isomorphism there (equivalently use Lemma 33.17.3(3), Tag 0BFP). Taking the two resulting neighbourhoods on the normalized graph identifies neighbourhoods of $y$ and $z$. This is a local comparison at the two explicit endpoints only; it asserts neither global unibranching nor either global projection's finiteness.

## Sources whose hypotheses were read

* Hacking, *Exceptional bundles associated to degenerations of surfaces*, equation (2.1) and the paragraph following Remark 2.1: the family is versal among $\mathbb Q$-Gorenstein deformations, not among all deformations; the $\mathbb Q$-Gorenstein input is proved in Section 3.1.
* Fujino, *Fundamental theorems for semi log canonical pairs*, Theorems 1.10 and 1.16: applied fibrewise after clearing denominators, with the positive multiple of a nef and big log class as the required difference.
* Stacks Project, Lemmas 36.30.4 (0B91), 48.23.3 (0C0Z), 37.44.2 (02UP), and 33.17.3 (0BFP).
* Ascher–Bejleri–Inchiostro–Patakfalvi, Definitions 1.3, 1.6, 2.2, 2.6–2.12, Remark 1.7 and Theorem 1.8, only for the normalized marked families and their reductions already used in the manuscript.
