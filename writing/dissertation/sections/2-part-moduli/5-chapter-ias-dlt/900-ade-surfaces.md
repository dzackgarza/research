### ADE Surfaces

This section presents the theory of ADE surfaces [@AT17], which provides a classification of log canonical log del Pezzo surfaces of index two with ADE boundary configurations.
All definitions, constructions, and results in this section are from @AT17 unless otherwise noted.

#### $\ADE$ and $\tADE$ Surfaces: Combinatorics and Constructions

Let $Y$ be a normal projective surface defined over an algebraically closed field of characteristic zero, and let $C = \sum_i C_i$ be a reduced, effective Cartier divisor on $Y$, with irreducible components $C_i$.
The pair $(Y, C)$ is called an ADE surface if the dual intersection graph of the $C_i$ is isomorphic, as an abstract graph, to the Dynkin diagram of type $A_n$, $D_n$, or $E_n$ in its simply-laced incarnation.
This graph records the incidence structure of the boundary: each vertex corresponds to a component $C_i$, and an edge reflects a simple transverse intersection between $C_i$ and $C_j$.
These are log canonical log del Pezzo surfaces of index two: pairs $(Y, C)$ such that $2K_Y + C$ is Cartier, $-(K_Y + C)$ is ample, and $(Y, C)$ admits strictly log canonical singularities in the sense of the MMP. ADE configurations as boundary graphs result from surface birational geometry and log canonical threshold constraints, which restrict admissible degenerations and underlie the KSBA compactification for surfaces of general type [@AT17, §3].

Pure ADE surfaces admit canonical toric models.
For each simply-laced root system $\Phi$, there exists a toric surface $Y_\Phi$ whose Coxeter fan reflects the arrangement of simple roots.
The boundary divisor $C$ is supported on certain torus-invariant irreducible divisors such that the dual intersection graph of $C$ coincides with the diagram of $\Phi$.
The geometry of $(Y_\Phi, C)$ is encoded by the class of a convex lattice polytope $P \subset \ZZ^2$, with vertices explicitly given according to type: for instance, for type $A_{2n-1}$, the polytope is the triangle with vertices at $(0,2), (0,0), (2n,0)$, and $C$ equals the sum of the divisors supported on the two edges meeting at $(0,2)$.
For type $D_{2n}$, the polytope is a quadrilateral with vertices $(2,2), (0,2), (0,0), (2n-2,0)$; the configuration of toric divisors reflects the fork of the $D$-type diagram.
The exceptional types $E_6$, $E_7$, and $E_8$ correspond to quadrilaterals whose rightmost vertex differentiates the respective diagram [@AT17, Table 1].
The polytope $P$ has sides of length one or two as measured in the lattice $N \cong \ZZ^2$.
An edge of length two is a long side (white node); an edge of length one is a short side (black node).
Long and short sides determine which priming operations are allowed.
Priming [@AT17, §3C] blows up (potentially with weight) a smooth point on a boundary component $C_j$.
A blowup at an edge of length two decreases this length to one and is marked by a prime at the corresponding node.
Multiple sequential blowups (primings) are encoded by repeated primes or node-circling conventions, and a minus sign denotes a side that has become short.
Allowed primings are classified in [@AT17, Table 4], with only certain operations preserving normality, log canonicity, and toric structure.
Pure shapes have simple undecorated boundary divisors; primed shapes arise from permissible priming sequences.
*Affine* $\ADE$ surfaces have boundary graphs $\widetilde{A}_n$ (cycle of $n+1$ curves), $\widetilde{D}_{2n}$, or $\widetilde{E}_{7,8}$.
Explicit models assign boundary configurations to toric (or stacky or nontoric) surfaces according to Coxeter fan data, combinatorial encodings of birational modifications, and MMP constraints.

Let $Y$ be a normal projective surface as in Section 1, and $C$ a reduced effective divisor whose dual intersection graph is of ADE type.
These surfaces admit a canonical double cover encoding the relationship between boundary and branch data in stable pairs and moduli of surfaces of general type.
Suppose $(Y, C)$ is as above and admits additional data consisting of an effective divisor $B$, called the branch divisor, satisfying the numerical equivalence $B \sim 2K_Y + C$ in the Picard group $\Pic(Y)$.
The normalization of the double covering $\pi: X \to Y$ branched over $B$ gives a normal surface $X$ with $D = \pi^{-1}_*C$ the reduced preimage of $C$.
The involution on $X$ induced by the double cover is nontrivial and fixed by a ramification divisor $R \subset X$, equal to the reduced preimage of $B$.
The canonical divisor satisfies
$$
K_X + D + R = \pi^*\left(K_Y + C + \tfrac{1}{2}B\right)
,$$
When $B$ is effective, Cartier, and disjoint from $C$, this gives a semi-log canonical surface pair of index two in the sense of classification theory [@AT17, §4, Lemma 4.1].

The conditions on $Y$, $C$, and $B$ are: The pair $(Y, C)$ must be log canonical, with $B$ an effective, reduced Cartier divisor whose support does not contain any component of $C$, and all singularities of $Y$ lying along $B$ must be Du Val singularities (rational double points).
This determines the singularities of $X$ and the positivity of canonical bundles.

Let $f: X \to Y$ be a double cover of a normal surface $Y$, branched over a reduced effective divisor $C \subset Y$, with $D \subset X$ the reduced branch divisor, i.e., the reduced preimage $D = f^{-1}(C)_{\text{red}}$.
The classification of such double covers can be organized according to the possible configurations of the boundary divisor $D$:

- **Case I:** $D = \varnothing$ (empty boundary).
  If the double cover is explicitly assumed to be étale, then it has $C = \varnothing$ and no fixed points. If $Y$ is canonical, then $X$ is canonical as well. In particular, an Enriques surface $Y$ has its canonical K3 cover $X$, whose covering involution is fixed-point free. In this flat branched-double-cover setting, an empty $C$ indeed gives the étale case.

  There is a distinct, wider class of finite generically $2:1$ covers that may be quasi-étale without being flat or étale. At a $1/4(1,1)$ point $Y=\mathbb A^2_{u,v}/\mu_4$, the index-one canonical cover is
  $$
  \mathbb A^2/\mu_2\longrightarrow\mathbb A^2/\mu_4,
  $$
  with invariant ring $\mathbb C[u^2,uv,v^2]\cong\mathbb C[a,b,c]/(ac-b^2)$. The total space is an $A_1$ point. The residual involution $(a,b,c)\mapsto(-a,-b,-c)$ fixes its vertex and acts freely elsewhere, so the map is quasi-étale, not étale. Its vertex fibre has coordinate ring $\mathbb C[a,b,c]/(a,b,c)^2$, of length $4$, rather than the length $2$ of a finite flat double cover, while the generic fibre has length $2$. Thus an empty divisorial branch locus alone does not imply that a finite generically $2:1$ cover is étale, and no identification with the flat branched-double-cover setting is made.

- **Case II:** $D = f^{-1}(C)_{\text{red}}$ is a union of one or two smooth (not necessarily connected) elliptic curves.
  Here, $C \subset Y$ is a union of smooth elliptic curves, and the ramification is transverse and reduced.
  The pair $(X, D)$ is strictly log canonical: at generic points of $D$, the pair is log smooth, and at intersection points, at worst strictly log canonical but not log terminal.
  The boundary reflects elliptic phenomena: both the covering $X$ and the base $Y$ can have log canonical singularities along $D$ and $C$ (respectively), but no worse.
  This case corresponds to degenerations where the branch locus acquires smooth elliptic components.

- **Case III:** $D = f^{-1}(C)_{\text{red}}$ is a cycle of smooth rational curves, i.e., $D = \cup_{i=1}^r D_i$ with $D_i \simeq \PP^1$, and the dual graph of $D$ is a cycle or a fork (a configuration star-shaped at a node with three branches).
  These configurations arise from branch curves $C$ with normal crossings whose preimages under $f$ arrange as such.
  The pair $(X, D)$ is strictly log canonical: the discrepancies at components of $D$ are zero and at singularities of $D$ (nodes), the log canonical threshold is one.
  These local configurations describe only the pair $(X,D)$ and the intersections on its resolution. The additional admissibility and gluing conditions that construct a stable limit are separate inputs.

The local configuration of $(X,D)$ describes only the double cover: it does not, by itself, identify a stable limit or a stratum of a moduli space. In particular, $(Y,C)$ alone does not determine a unique cover; with $C=\varnothing$, a split cover and the quasi-étale $A_1$ cover just described are different. The boundary strata of the KSBA or generalized stable pair compactification require the additional admissibility, polarization, ramification, and gluing data of the stable-pair problem. At a general point of $B$, if $Y$ is smooth, the covering $\pi$ yields ordinary double points (type $A_1$) on the ramified locus of $X$.
More generally, at points of transverse intersection $p \in B \cap C$, the local equation near $p$ can be written as $u^2 = f(x, y)$ where $f$ defines the local analytic germ of $B$, and the preimage in $X$ typically acquires a singularity of type $A_n$, reflecting the connection with the minimal resolution data of Du Val singularities.

Along the boundary, the intersection behavior is controlled by the combinatorics of the dual graph.
Each component of $C$ meets its neighbors transversely; self-intersection numbers are determined by the toric or decorated polytope but do not introduce further singularities.
Ramification along $C$ is precluded by requiring that $B$ does not contain any component of $C$, so the preimage in $X$ is unramified away from the finite set of intersection points $B \cap C$.

Singularities on $Y$ (and correspondingly on $X$ after normalization) for quadruples $(Y, C, B, X)$ are restricted to ADE (Du Val) types, as local analytic models near the branch locus must yield rational double points.
At each singularity of $Y$ on $B$, the pair $(Y, C + {1\over 2}B)$ is log canonical if and only if the singularity of $Y$ is Du Val and the point does not lie on $C$ by @AT17. This local criterion concerns the pair $(Y,C+\tfrac12B)$. The log-canonical and positivity conditions here do not supply a classification of KSBA or toroidal stable limits, whose construction also requires the global and relative gluing data.

If $\Phi$ is a simply-laced root system of ADE type, then *folding* passes from $\Phi$ to a (typically non-simply-laced) root system by quotienting the Dynkin diagram by a nontrivial automorphism.
When the diagram admits a symmetry of order two, the invariants of the automorphism define a new root system: for example, the outer automorphism of $A_{2n-1}$ induces the root system $C_n$, and a similar involution on $D_{n+1}$ yields $B_n$.
The resulting diagrams are those of $B_n$, $C_n$, and $BC_n$, characterized by double bonds and merged nodes indicating multiple edge multiplicities in the root lattice.

Folding is depicted diagrammatically by arrows or symmetrization marks on the original diagram indicating when distinct nodes are combined into an orbit when passing to the folded root system.
The quotient diagram thus acquires double bonds (for example, linking the unique short root in $B_n$ or $C_n$ to the adjacent node), and repeated nodes are merged.

Given an ADE or affine ADE surface $(Y, C)$, folding forms the quotient $Y' = Y/\tau$ by a finite group of automorphisms $\tau$ preserving the boundary divisor $C$.
In the simplest cases, $\tau$ is the involution corresponding to the automorphism of the Dynkin diagram that exchanges symmetric nodes, and the geometric realization may require passing to a stacky (orbifold) quotient in the presence of fixed points.

Folding affects the toric polytope associated to $Y$: the involution acts as a lattice symmetry, identifying pairs of vertices and edges in a manner determined by the automorphism.
The quotient polytope has fewer vertices and may possess edges of length one or two, mirroring the root length distinction in $BC$-type systems.
In the divisor data, the new boundary $C'$ is the quotient of the original $C$, and its components may now carry multiplicities, non-reduced structure, or even half-integral coefficients due to the branching behavior of the cover.

The boundary $C'$ may consist of components of multiplicity two (resulting from merging distinct branches) or of non-reduced components.
In the most general constructions, the quotient may possess reduced, non-reduced, or fractional boundary divisors, with the latter arising whenever the branch locus of the involution is ramified over the original boundary or when the quotient fails to be Cartier in codimension one.
Such half-integral divisorial data play a crucial role in moduli and are absorbed into the theory of stable pairs by considering pairs with boundary coefficients in ${1\over 2}\ZZ$, as required by the $\QQ$-Gorenstein property of the singularities and divisor configuration.

If $\pi: Y \to Y'$ is the quotient morphism and $C$ is the boundary on $Y$, then the pushforward $C' = \pi_*C$ may fail to be reduced, and the canonical divisor formula reflects half-divisors.
Specifically, the boundary on the quotient is typically expressible in the form $C' = \sum m_i C_i'$, where $m_i \in \{1, 2, {1\over 2}\}$ depending on the local ramification.
The canonical double cover inevitably restores the ADE type: the pullback $\pi^* C\prime$ decomposes into integral divisors on the cover, and the map is branched exactly along the non-reduced or half-integral components.
The divisor relation under folding is
$$
K_X + D + R = \pi^*(K_Y + C + \tfrac{1}{2}B)
,$$
where $K_X$ and $K_Y$ denote the canonical class on the cover and base, $D$ is the pullback of the boundary, $R$ is the ramification divisor, and $B$ is the branch divisor as described in @AT17. In various degenerations -- such as those of Enriques surfaces, realized via K3 surfaces with involution, or of log del Pezzo surfaces of index two -- the boundary components are precisely the surfaces associated with $\ADE$ or folded $BC$-type Dynkin diagrams, and passing to a double cover eliminates half-integral phenomena: it yields a normalization of the associated quotient surface in which the boundary becomes reduced and Cartier.
We give below several examples of the polytopes for such surfaces, indicating which sides are *long* and *short*. In particular, folded $BC$-type surfaces appear as irreducible components in the boundary of $\ksbacpt{\fentwo}$.

![The $A_3$ surface.](figures/rendered/objects/ade/A3.pdf){width=48%} ![The $A_4^-$ surface.](figures/rendered/objects/ade/A4-minus.pdf){width=48%}

*Left:* the $A_3$ surface.
*Right:* the $A_4^-$ surface.

![The $D_5^-$ surface.](figures/rendered/objects/ade/D5-minus.pdf){width=48%} ![The ${}^-E_8^-$ surface.](figures/rendered/objects/ade/minus-E8-minus.pdf){width=48%}

*Left:* the $D_5^-$ surface.
*Right:* the ${}^-E_8^-$ surface.
