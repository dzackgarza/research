# Hermitian symmetric domains {#sec-hsd-domains}

:::{.remark #rmk:hsd-type-dictionary title="Cartan's domains and compact duals"}
The classical bounded [domains]{.other-sense}, their transitive @{term:def:group/groups}, and compact [duals]{.other-sense} are [@Viv14, §§3.1–3.4]:

| [Domain]{.other-sense} | Bounded realization | Noncompact quotient | Compact [dual]{.other-sense} | Root type |
| --- | --- | --- | --- | --- |
| $I_{p,q}$ | $Z\in\operatorname{Mat}_{p\times q}(\mathbb C),\ I_q-Z^*Z>0$ | $\operatorname{SU}(p,q)/S(\operatorname U(p)\times\operatorname U(q))$ | $\operatorname{Gr}_q(\mathbb C^{p+q})$ | $A_{p+q-1}$ |
| $II_n$ | $Z^{\mathsf t}=-Z,\ I_n-Z^*Z>0$ | $\operatorname{SO}^*(2n)/\operatorname U(n)$ | One component of $\operatorname{OGr}_n(\mathbb C^{2n},D_n)$ | $D_n$ |
| $III_n$ | $Z^{\mathsf t}=Z,\ I_n-Z^*Z>0$ | $\operatorname{Sp}(2n,\mathbb R)/\operatorname U(n)$ | $\operatorname{LGr}(\mathbb C^{2n},J_n)$ | $C_n$ |
| $IV_n$ | $z\in\mathbb C^n,\ 2z^*z<1+|z^{\mathsf t}z|^2,\ z^*z<1$ | $\operatorname{SO}^0(2,n)/(\operatorname{SO}(2)\times\operatorname{SO}(n))$ | $Q^n\subset\mathbb P^{n+1}_{\mathbb C}$ | $D_{n/2+1}$ for [even]{.other-sense} $n$; $B_{(n+1)/2}$ for [odd]{.other-sense} $n$ |

Here $Q^n=\{[z]:\sum_{j=0}^{n+1}z_j^2=0\}$. The correspondence $[x+iy]\mapsto\langle x,y\rangle$ with its ordered @{term:def:orientation-classes/orientation} gives $Q^n\cong\operatorname{Gr}^{\mathrm{or}}_2(\mathbb R^{n+2})$. Its compact @{term:def:group/group} is $\operatorname{SO}(n+2)$: indeed $g^{\mathsf t}g=g^*g=1$ implies $g=\bar g$.

The Helgason labels are respectively AIII, DIII, CI, and BDI with a @{term:def:signature} [index]{.other-sense} two. The exceptional [domains]{.other-sense} $V$ and $VI$ have labels EIII and EVII. Their explicit models use complexified octonionic constructions [@Viv14, §§3.5–3.6]. Low-rank coincidences are listed in [@Viv14, Table 7]; in particular $IV_2$ is a product of discs rather than an [irreducible]{.other-sense} [domain]{.other-sense}.

On each @{term:def:irreducible-closed-subset/irreducible} non-Euclidean @{term:def:form-axioms/symmetric} factor, the invariant complex structure compatible with its @{term:def:form-axioms/symmetric} metric has two choices, $J$ and $-J$. The corresponding @{term:def:ring-with-involution/hermitian} metrics have the same Riemannian part and conjugate complex structures. In a product, the sign can be chosen independently on each factor [@Viv14, Theorem 2.16 and Definition 2.15; @Hel01, §VIII.4].

For $q=1$, $I_{p,1}$ is the unit ball in $\mathbb C^p$. For type IV, the real graph [domain]{.other-sense} in @rmk:hsd-positive-graphs is a real-analytic model of a component. Its real matrix entries are not the holomorphic Harish-Chandra coordinates $z$ in the table.
:::

:::{.remark #rmk:hsd-automorphic-tautological title="Tautological and automorphic bundles"}
For type $I_{p,q}$, write $D\subset\operatorname{Gr}_p(V)$ for the positive $p$-planes in a @{term:def:ring-with-involution/hermitian} space $V$ of @{term:def:signature} $(p,q)$, and let $S\subset V\otimes\mathcal O_D$ and $Q$ be the tautological subbundle and quotient. The graph chart at $F\in D$ gives

\begin{align*}
T_D&\cong\mathcal H om(S,Q)=S^\vee\otimes Q,\\
K_D&\cong(\det S)^{p+q}\otimes(\det V)^{-p}.
\end{align*}

Indeed, a first-order graph is a map $F\to V/F$, and $\det Q\otimes\det S\cong\det V$. Graph coordinates for positive $p$-planes are $q\times p$ matrices; transposition gives the $p\times q$ realization in the table. The line $\det S$ is the tautological automorphic line for this realization. After fixing a volume form on $V$, the @{term:def:canonical-bundle} is its $(p+q)$th power; for the ball $I_{1,q}$ the [exponent]{.other-sense} is $q+1$, not the dimension $q$. The bounded graph realization and Grassmannian compact [dual]{.other-sense} are those of [@Viv14, §3.1].

The [split]{.other-sense} real @{term:def:lattice-isometries} $\operatorname O(g,g)$ does not give type $II_g$ by selecting positive [maximal]{.other-sense} complex @{term:def:isotropic-subspace/isotropics}: if $z=x+iy$ is complex @{term:def:isotropic-subspace/isotropic} and $\beta(z,\bar z)>0$, then $x,y$ span a positive real two-plane, and a positive complex $g$-plane would require a positive real $2g$-plane in @{term:def:signature} $(g,g)$. Type $II_g$ has real form $\operatorname{SO}^*(2g)$, as in the table [@Viv14, §3.2].
:::

:::{.definition #def:hsd-tube-type title="Tube domains" defines="tube domain; tube type; of tube type; tube types; initial-tube-domain|Tube domain"}
A @{term:def:hsd-tube-type} is $V+iC\subset V_{\mathbb C}$, where $V$ is a real vector space and $C\subset V$ is an open @{term:def:closed-cone/cone}. A bounded @{term:def:hsd-symmetric-space/symmetric} [domain]{.other-sense} is @{term:def:hsd-tube-type/of-tube-type} if it is biholomorphic to such a [domain]{.other-sense}.
:::

The @{term:def:irreducible-closed-subset/irreducible} @{term:def:hsd-tube-type/tube-types} are $I_{n,n}$, $II_{2n}$, $III_n$, $IV_n$ for $n\ne2$, and $VI$ [@Viv14, Corollary 4.45]. The product $IV_2$ is also @{term:def:hsd-tube-type/of-tube-type}. In BDI this is the @{term:def:hsd-symmetric-space/hermitian} case, where one @{term:def:signature} [index]{.other-sense} is two.

## Siegel space and polarized tori {#sec-hsd-siegel}

:::{.definition #def:hsd-siegel title="Siegel upper half-space and disc" defines="Siegel upper half-space; h-n|$\mathfrak H_n$; Siegel disc; d-n|$\mathfrak D_n$"}
Define the @{term:def:hsd-siegel} and the @{term:def:hsd-siegel/siegel-disc} by

\begin{align*}
\mathfrak H_n&=\{Z=A+iB:A,B\in\operatorname{Sym}_n(\mathbb R),\ B>0\},\\
\mathfrak D_n&=\{W\in\operatorname{Sym}_n(\mathbb C):I_n-W^*W>0\}
=\{W\in\operatorname{Sym}_n(\mathbb C):\|W\|_{\mathrm{op}}<1\}.
\end{align*}

The Cayley transform $Z\mapsto(Z-iI_n)(Z+iI_n)^{-1}$ identifies them. Both have homogeneous model $\operatorname{Sp}(2n,\mathbb R)/\operatorname U(n)$ [@Viv14, §3.3].
:::

:::{.remark #rmk:hsd-siegel-action title="Symplectic action and the unitary stabilizer"}
For $g=\begin{pmatrix}A&B\\C&D\end{pmatrix}\in\operatorname{Sp}(2n,\mathbb R)$, the action in Siegel coordinates is

\begin{align*}
g\cdot Z&=(AZ+B)(CZ+D)^{-1},&
\operatorname{Im}(g\cdot Z)&=(CZ+D)^{-*}(\operatorname{Im}Z)(CZ+D)^{-1}.
\end{align*}

The second formula shows that the action @{term:def:group-orbit/preserves} $\mathfrak H_n$; the symplectic equations show that $g\cdot Z$ is @{term:def:form-axioms/symmetric}. The @{term:def:group-orbit/stabilizer} of $iI_n$ consists of

\begin{align*}
\Bqty{\begin{pmatrix}A&B\\-B&A\end{pmatrix}:A+iB\in\operatorname U(n)}\cong\operatorname U(n).
\end{align*}

This also gives $\dim_{\mathbb C}\mathfrak H_n=n(n+1)/2$. The Cayley transform in @def:hsd-siegel is the bounded realization by complex @{term:def:form-axioms/symmetric} matrices of @{term:def:operator-norm} less than one [@BL04, §8.1; @Viv14, §3.3].
:::

:::{.remark #rmk:hsd-siegel-complex-structures title="Compatible complex structures"}
Fix a symplectic space $(V,\omega)$ of real dimension $2n$. Siegel space parametrizes endomorphisms $J$ with

\begin{align*}
J^2&=-1,&\omega(Ju,Jv)&=\omega(u,v),&g_J(u,v)&=\omega(u,Jv)>0\quad(u=v\ne0).
\end{align*}

The symplectic @{term:def:group/group} acts transitively by conjugation: a $g_J$-orthonormal complex @{term:def:based-module} is a symplectic @{term:def:based-module}. The @{term:def:group-orbit/stabilizer} @{term:def:group-orbit/preserves} both $\omega$ and $J$, hence is $\operatorname U(n)$. This gives the quotient above and the positive @{term:def:ring-with-involution/hermitian} form $h_J=g_J-i\omega$, linear in the first argument: $h_J(Ju,v)=ih_J(u,v)$.

The space $\operatorname{Sp}(2n,\mathbb R)/(\operatorname U(k)\times\operatorname{Sp}(2n-2k,\mathbb R))$ has a related interpretation: a symplectic $2k$-subspace together with a positive compatible complex structure on it.
:::

:::{.remark #rmk:hsd-ppav title="Marked principally polarized abelian varieties"}
Let $(\Lambda,\omega)$ be an integral unimodular symplectic @{term:def:lattice/lattice}. A positive compatible complex structure $J$ on $\Lambda_{\mathbb R}$ gives

\begin{align*}
X_J&=(\Lambda_{\mathbb R},J)/\Lambda.
\end{align*}

The integral @{term:def:alternating-form} $\omega$, with $\omega(Ju,Jv)=\omega(u,v)$ and $\omega(u,Ju)>0$, is a Riemann form, so $X_J$ is @{term:def:projective-variety/projective} (see [@Huy05, Corollary 5.3.5]). It defines a principal @{term:def:polarized-integral-vhs/polarization}: unimodularity makes the induced homomorphism $\Lambda\to\Lambda^\vee$ an @{term:def:isomorphism-of-objects/isomorphism}. Conversely, the marking $\Lambda\xrightarrow{\sim}H_1(X,\mathbb Z)$ of a principally polarized abelian variety is required to preserve its @{term:def:polarized-integral-vhs/polarization} pairing; pulling back its complex structure recovers $J$. These constructions are inverse, so $\mathfrak H_n$ parametrizes the marked @{term:def:isomorphism-of-objects/isomorphism} classes. The form $g_J$ is the associated positive @{term:def:form-axioms}; the integral Riemann form is $\omega$. Forgetting the symplectic marking gives $\operatorname{Sp}(2n,\mathbb Z)\backslash\mathfrak H_n$ [@Kon20, Remark 5.7].
:::

:::{.remark #rmk:hsd-polarization-types title="Period matrices for general polarization type"}
For an @{term:def:ample-line-bundle/ample-line-bundle} $L$ on a complex [torus]{.other-sense} $X=\mathbb C^n/\Lambda$, use @{term:def:ring-with-involution/hermitian} forms linear in the first argument, as in @rmk:hsd-siegel-complex-structures, and set $E_L=-\operatorname{Im}H_L$. Then $E_L(u,Ju)>0$. It has a @{term:def:based-module} $\lambda_1,\ldots,\lambda_n,\mu_1,\ldots,\mu_n$ in which its matrix is

\begin{align*}
J_D&=\begin{pmatrix}0&D\\-D&0\end{pmatrix},&
D&=\operatorname{diag}(d_1,\ldots,d_n),\qquad 0<d_1\mid\cdots\mid d_n.
\end{align*}

The tuple $(d_1,\ldots,d_n)$ is the @{term:def:polarized-integral-vhs/polarization} type. A @{term:def:based-module} $\omega_1,\ldots,\omega_n$ of $H^0(X,\Omega_X^1)$ gives the $n\times2n$ @{term:def:period-map} $\Pi_{ij}=\int_{\gamma_j}\omega_i$, where $\gamma_j$ are the @{term:def:homology/homology} cycles corresponding to the chosen @{term:def:based-module} of $\Lambda$. Normalizing the @{term:def:based-module} of forms gives

\begin{align*}
\Pi&=(D,Z),&Z^{\mathsf t}&=Z,&\operatorname{Im}Z&>0.
\end{align*}

Conversely $Z\in\mathfrak H_n$ gives $X_Z=\mathbb C^n/(D,Z)\mathbb Z^{2n}$ and the positive @{term:def:ring-with-involution/hermitian} form $H_Z(v,w)=v^{\mathsf t}(\operatorname{Im}Z)^{-1}\bar w$, whose negative imaginary part has matrix $J_D$ on the displayed @{term:def:lattice/lattice}. Thus $\mathfrak H_n$ parametrizes polarized complex tori of type $D$ with symplectic @{term:def:based-module}. The integral change-of-basis @{term:def:group/group} is $\Gamma_D=\{M\in\operatorname{GL}(2n,\mathbb Z):M^{\mathsf t}J_DM=J_D\}$; forgetting the @{term:def:based-module} gives $\Gamma_D\backslash\mathfrak H_n$ with its induced action. For $D=I_n$ this is the principal case of @rmk:hsd-ppav. Birkenhake–Lange use $E_L=\operatorname{Im}H_L$ and order the @{term:def:based-module} so the @{term:def:period-map} is $(Z,D)$; exchanging the two blocks and using $-\operatorname{Im}H_L$ gives the convention here [@BL04, §4.2 and §8.1, Propositions 8.1.1–8.1.3].
:::

For a @{term:def:polarized-integral-vhs/polarization} of type $(d_1,\ldots,d_n)$, the abelian variety has trivial @{term:def:canonical-bundle}. Kodaira vanishing and Riemann--Roch therefore give $h^0(X,L)=\chi(X,L)=c_1(L)^n/n!=d_1\cdots d_n$. Thus $L$ is principal exactly when $h^0(X,L)=1$; on an abelian surface, $L^2=2h^0(X,L)$ [@BL04, §3.6].

:::{.remark #rmk:hsd-hodge-line title="The Hodge line and the tangent bundle"}
Use the cohomological realization $W=H^1(X,\mathbb R)$ of a marked polarized [torus]{.other-sense}, with its @{term:def:alternating-form/alternating} @{term:def:polarized-integral-vhs/polarization-form} $Q$. A point of $\mathfrak H_n$ is a weight-one Hodge decomposition

\begin{align*}
W_{\mathbb C}&=F\oplus\bar F,&F&=H^{1,0}(X),&Q_{\mathbb C}(F,F)&=0,&iQ_{\mathbb C}(v,\bar v)&>0\quad(v\in F\setminus0).
\end{align*}

Let $\mathcal F$ be the tautological rank-$n$ Hodge bundle and $\lambda=\det\mathcal F$ [@Huy05, §3.C, Definition 3.C.5 and Proposition 3.C.10]. The @{term:def:polarized-integral-vhs/polarization} identifies $W_{\mathbb C}/F\cong F^\vee$. A tangent vector to the @{term:def:hsd-isotropic-grassmannians/lagrangian-grassmannian} is a map $F\to W_{\mathbb C}/F$ whose induced bilinear form is @{term:def:form-axioms/symmetric}. Consequently

\begin{align*}
T_{\mathfrak H_n}&\cong\operatorname{Sym}^2\mathcal F^\vee,&
K_{\mathfrak H_n}&\cong(\det\mathcal F)^{n+1}=\lambda^{n+1}.
\end{align*}

The determinant identity follows by diagonalizing a transition matrix of $\mathcal F$: its eigenvalues $t_i$ act on $\operatorname{Sym}^2\mathcal F$ with product $\prod_{i\leq j}t_it_j=(\prod_i t_i)^{n+1}$. These are equivariant line-bundle identities and descend to a @{term:def:group/torsion-free} @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient. The Borel embedding into the complex @{term:def:hsd-isotropic-grassmannians/lagrangian-grassmannian} is described in [@Viv14, §3.3]; the @{term:def:period-map/period} and Hodge interpretation is [@BL04, §8.1].
:::

## The circle action and Shimura data {#sec-hsd-shimura-circle}

For an [irreducible]{.other-sense} @{term:def:hsd-symmetric-space/hermitian-symmetric} [domain]{.other-sense} $D$ and a point $o\in D$, let $H$ be its associated [adjoint]{.other-sense} real algebraic @{term:def:group-object/group}, so that $H(\mathbb R)^+=\operatorname{Hol}(D)^+$. The symmetry at $o$ belongs to the compact @{term:def:group-orbit/stabilizer} $K_o$. More precisely, there is a homomorphism

\begin{align*}
u_o:U(1)&\longrightarrow H(\mathbb R),&u_o(z)(o)&=o,&(du_o(z))_o&=z\,\operatorname{id}_{T_oD}.
\end{align*}

The @{term:def:group-orbit/stabilizer} $K_o$ is the centralizer of $u_o(U(1))$ in $H(\mathbb R)^+$, and $D\cong H(\mathbb R)^+/K_o$. The pair $(H,u_o)$ describes the pointed [domain]{.other-sense}. Conjugating $u_o$ by $H(\mathbb R)^+$ moves the @{term:def:base-point-linear-system/base-point} (see [@Mil05, Theorem 1.9]).

To pass from this real pair to a Shimura datum, one requires a reductive @{term:def:group/group} over $\mathbb Q$ and a conjugacy class of homomorphisms from the Deligne [torus]{.other-sense} $\mathbb S=\operatorname{Res}_{\mathbb C/\mathbb R}\mathbb G_m$ satisfying the Shimura axioms. The circle $U(1)$ is a real subgroup of $\mathbb S(\mathbb R)=\mathbb C^\times$. In Milne's normalization the restriction of the Shimura homomorphism acts on $T_oD$ by $z^2$, whereas $u_o(z)$ above acts by $z$. The rational @{term:def:group/group} and the remaining axioms are additional [arithmetic]{.other-sense} data [@Mil05, §§1.5–1.7 and 5].

## Symmetric cones and tube domains {#sec-hsd-jordan-tubes}

A finite-dimensional real *Jordan algebra* is a @{term:def:operation-axioms/commutative} algebra $(J,\circ)$ satisfying $x^2\circ(x\circ y)=x\circ(x^2\circ y)$. It is @{term:def:euclidean-structure/euclidean} if its trace pairing $\operatorname{tr}(L_{x\circ y})$, where $L_x(y)=x\circ y$, is @{term:def:definiteness/positive-definite}. For a unital [Euclidean]{.other-sense} Jordan algebra, the @{term:def:closed-cone/cone}

\begin{align*}
C_J&=\{x^2:x\in J\text{ invertible}\}\subset J,
\end{align*}

which is the component of the [invertible]{.other-sense} elements containing the unit, is a homogeneous self-dual @{term:def:closed-cone/cone}. Conversely, a @{term:def:form-axioms/symmetric} @{term:def:closed-cone/cone} together with a @{term:def:base-point-linear-system/base-point} determines a @{term:def:euclidean-structure/euclidean} Jordan product. The correspondence respects products and irreducibility [@Viv14, Definition 4.20 and Theorem 4.26]. The associated tube is $J+iC_J\subset J_{\mathbb C}$. This realizes exactly the [irreducible]{.other-sense} @{term:def:hsd-symmetric-space/hermitian-symmetric} [domains]{.other-sense} @{term:def:hsd-tube-type/of-tube-type} (see [@Viv14, §4.3 and Corollary 4.45]).

| [Euclidean]{.other-sense} Jordan algebra $J$ | @{term:def:closed-cone/initial-cone} $C_J$ | Tube-domain family |
| --- | --- | --- |
| $\operatorname{Sym}_n(\mathbb R)$ | @{term:def:definiteness/initial-positive-definite} real @{term:def:form-axioms/symmetric} matrices | $III_n$, the @{term:def:hsd-siegel} |
| $\operatorname{Herm}_n(\mathbb C)$ | @{term:def:definiteness/initial-positive-definite} complex @{term:def:ring-with-involution/hermitian} matrices | $I_{n,n}$ |
| $\operatorname{Herm}_n(\mathbb H)$ | @{term:def:definiteness/initial-positive-definite} quaternionic @{term:def:ring-with-involution/hermitian} matrices | $II_{2n}$ |
| $\mathbb R\oplus\mathbb R^{n-1}$, the spin factor | A component of the Lorentz @{term:def:closed-cone/cone} | $IV_n$ |
| $\operatorname{Herm}_3(\mathbb O)$, the Albert algebra | Positive elements in the Albert algebra | $VI$, the $E_7$ @{term:def:codomain-of-a-map/domain} |

In the Siegel case this recovers $\operatorname{Sym}_n(\mathbb R)+i\operatorname{Sym}_n^{>0}(\mathbb R)$ from @def:hsd-siegel. Low-rank @{term:def:isomorphism-of-objects/isomorphisms} can identify rows; the classification is by simple Jordan algebras and their @{term:def:closed-cone/cones} (see [@Viv14, Theorems 4.24 and 4.28]).

## Marked Dynkin diagrams {#sec-hsd-marked-diagrams}

A simple root is *cominuscule* if it occurs with coefficient one in the expansion of the highest positive root. Its [maximal]{.other-sense} @{term:def:hsd-parabolic-subgroup/parabolic} has abelian unipotent [radical]{.other-sense}. Marking this root on a Dynkin diagram determines the compact [dual]{.other-sense} as a cominuscule homogeneous variety. Its noncompact [dual]{.other-sense} is the corresponding @{term:def:hsd-symmetric-space/hermitian-symmetric} [domain]{.other-sense} [@Viv14, Definition 2.33, Remark 2.34, and Table 5]. The [marked roots]{.other-sense} are:

| [Domain]{.other-sense} | Complex root diagram | Marked simple root | Compact [dual]{.other-sense} |
| --- | --- | --- | --- |
| $I_{p,q}$ | $A_{p+q-1}$ | $\alpha_p$ (or $\alpha_q$ after reversing the chain) | $\operatorname{Gr}_p(\mathbb C^{p+q})$ |
| $II_n$, $n\geq4$ | $D_n$ | Either fork endpoint, $\alpha_{n-1}$ or $\alpha_n$ | One component of the [maximal]{.other-sense} @{term:def:lattice-isometries/orthogonal} Grassmannian |
| $III_n$, $n\geq2$ | $C_n$ | The long-root endpoint $\alpha_n$ | @{term:def:hsd-isotropic-grassmannians/lagrangian-grassmannian} |
| $IV_{2m-1}$, $m\geq2$ | $B_m$ | The long-root endpoint $\alpha_1$ | Smooth quadric |
| $IV_{2m-2}$, $m\geq4$ | $D_m$ | The endpoint opposite the fork, $\alpha_1$ | Smooth quadric |
| $V$ | $E_6$ | Either of the two exchanged outer nodes, $\alpha_1$ or $\alpha_6$ | The $E_6$ cominuscule variety |
| $VI$ | $E_7$ | Its unique cominuscule node, $\alpha_7$ | The $E_7$ cominuscule variety |

Here the indices use Bourbaki's standard numbering. The diagrams and their marked-node incidence can be read from the following @{term:def:free-category/edge} lists, with $m\geq2$ for $B_m,C_m$ and $m\geq4$ for $D_m$. A dash joins adjacent nodes; the double bonds have their arrows directed toward the @{term:def:2elementary-roots}.

| Diagram | Numbered @{term:def:coxeter-diagram-edge/edges} | Cominuscule nodes |
| --- | --- | --- |
| $A_m$ | $1-2-\cdots-m$ | Every node $1,\ldots,m$ |
| $B_m$ | $1-2-\cdots-(m-1)\Rightarrow m$ | $1$ |
| $C_m$ | $1-2-\cdots-(m-1)\Leftarrow m$ | $m$ |
| $D_m$ | $1-2-\cdots-(m-2)$ with $(m-2)-(m-1)$ and $(m-2)-m$ | $1,m-1,m$ |
| $E_6$ | $1-3-4-5-6$ with $2-4$ | $1,6$ |
| $E_7$ | $1-3-4-5-6-7$ with $2-4$ | $7$ |

The two choices in types $A$ and $E_6$ are exchanged by diagram automorphisms; the two spinor marks in $D_n$ likewise give isomorphic compact [duals]{.other-sense}. The low-rank cases are read through

\begin{align*}
I_{1,1}&\cong II_2\cong III_1\cong IV_1,&
I_{3,1}&\cong II_3,\\
III_2&\cong IV_3,&I_{2,2}&\cong IV_4,&II_4&\cong IV_6.
\end{align*}

These are the coincidences of [@Viv14, Table 7]. The disc uses the single-node diagram $A_1$, and $IV_2$ is a product of two discs.
