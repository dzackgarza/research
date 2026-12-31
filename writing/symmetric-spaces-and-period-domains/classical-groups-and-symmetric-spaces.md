# Classical groups and their symmetric spaces {#sec-hsd-classical-symmetric-spaces}

## Lie groups and representations

::: {.definition #def:real-lie-group title="Real Lie group" defines="real Lie group; groups; group; initial-groups|Groups"}

A @{term:def:real-lie-group} is a @{term:def:group/group} $G$ that is a @{term:def:smooth-manifold/smooth-manifold} over $\RR$ such that the map $(\sigma,\tau)\mapsto\sigma\tau^{-1}$ from $G\times G$ to $G$ is smooth; then multiplication and inversion are smooth [@War11, §3.1].
:::

::: {.definition #def:complex-representation-of-lie-group title="Complex representation of a real Lie group" defines="complex representation of SL(n,H); complex representation of a real Lie group; complex-representation|complex representation"}

Let $G$ be a @{term:def:real-lie-group}, for instance $\operatorname{SL}(n,\mathbb H)$.
A @{term:def:complex-representation-of-lie-group/complex-representation} of $G$ is a Lie @{term:def:real-lie-group/group} homomorphism $\rho\colon G\to\operatorname{GL}(V)$ into the general linear @{term:def:group/group} of a finite-dimensional complex vector space $V$ [@FH91, §7.2].
:::

## Classical groups {#sec-hsd-groups}

Write $A^*=\overline A^{\mathsf t}$, and set

\begin{align*}
I_{p,q}&=\begin{pmatrix}I_p&0\\0&-I_q\end{pmatrix},&
J_n&=\begin{pmatrix}0&I_n\\-I_n&0\end{pmatrix},&
D_n&=\begin{pmatrix}0&I_n\\I_n&0\end{pmatrix}.
\end{align*}

The subscript in $\operatorname{Sp}(2n,k)$ is the dimension of its defining vector space. We use $\operatorname{Sp}(n)$ for the compact quaternionic unitary @{term:def:group/group}. Thus

\begin{align*}
\operatorname O(p,q)&=\{g\in\operatorname{GL}(p+q,\mathbb R):g^{\mathsf t}I_{p,q}g=I_{p,q}\},\\
\operatorname{SO}(p,q)&=\operatorname O(p,q)\cap\operatorname{SL}(p+q,\mathbb R),\\
\operatorname U(p,q)&=\{g\in\operatorname{GL}(p+q,\mathbb C):g^*I_{p,q}g=I_{p,q}\},\\
\operatorname{SU}(p,q)&=\operatorname U(p,q)\cap\operatorname{SL}(p+q,\mathbb C),\\
\operatorname{Sp}(2n,k)&=\{g\in\operatorname{GL}(2n,k):g^{\mathsf t}J_ng=J_n\},\qquad k=\mathbb R,\mathbb C,\\
\operatorname{Sp}(n)&=\{g\in\operatorname{GL}(n,\mathbb H):g^*g=I_n\}
\cong\operatorname{Sp}(2n,\mathbb C)\cap\operatorname U(2n),\\
\operatorname{Sp}(p,q)&=\{g\in\operatorname{GL}(p+q,\mathbb H):g^*I_{p,q}g=I_{p,q}\}.
\end{align*}

Here $*$ on quaternionic matrices is quaternionic conjugate transpose. Under the @{term:def:complex-representation-of-lie-group/complex-representation} of $\mathbb H^{p+q}$, the last @{term:def:group/group} is

\begin{align*}
\operatorname{Sp}(2(p+q),\mathbb C)\cap\operatorname U(2p,2q),
\end{align*}

with the @{term:def:ring-with-involution/hermitian} form [represented]{.other-sense} by $\operatorname{diag}(I_{p,q},I_{p,q})$ in the corresponding @{term:def:based-module}. The compact @{term:def:group/group} $\operatorname{Sp}(n)$ is also denoted $\operatorname{USp}(2n)$; the notation $\operatorname{USp}_n$ counts quaternionic dimension.

:::{.definition #def:hsd-quaternionic-real-forms title="Quaternionic real forms" defines="$\operatorname{SU}^*(2n)$; so-star-2n|$\operatorname{SO}^*(2n)$"}
Let $\jmath(z)=J_n\bar z$ on $\mathbb C^{2n}$. Define the @{term:def:group/groups} @{term:def:hsd-quaternionic-real-forms} and @{term:def:hsd-quaternionic-real-forms/so-star-2n} by

\begin{align*}
\operatorname{SU}^*(2n)&=\{g\in\operatorname{SL}(2n,\mathbb C):g\jmath=\jmath g\},\\
\operatorname{SO}^*(2n)&=\{g\in\operatorname{SL}(2n,\mathbb C):g^{\mathsf t}g=I_{2n},\ g^*J_ng=J_n\}.
\end{align*}

The first @{term:def:group/group} is $\operatorname{SL}(n,\mathbb H)$, with determinant understood via its @{term:def:complex-representation-of-lie-group/complex-representation}. The second @{term:def:form-categories/preserves} a complex @{term:def:form-axioms} and a skew-Hermitian form [@Hel01, §X.2].
:::

:::{.remark #rmk:hsd-quaternionic-orthogonal title="Quaternionic orthogonal notation"}
For the quaternions $i,j,k$, the map
$\tau(a+bi+cj+dk)=a+bi-cj+dk$ is an anti-involution. It satisfies $\tau(q)=j^{-1}\bar qj$. Hence

\begin{align*}
\tau(g)^{\mathsf t}g=I_n
\quad\Longleftrightarrow\quad
g^*(jI_n)g=jI_n.
\end{align*}

This is the quaternionic skew-Hermitian description of $\operatorname{SO}^*(2n)$, sometimes written $\operatorname{SO}(n,\mathbb H)$. It is distinct from $\operatorname{Sp}(n)$, which @{term:def:group-orbit/preserves} a quaternionic @{term:def:ring-with-involution/hermitian} form.
:::

Write $G^0$ for the identity component of a @{term:def:real-lie-group}. For block diagonal @{term:def:group/groups}, $S(G_1\times G_2)$ means the subgroup with product of determinants equal to one.

## Homogeneous spaces and Grassmannians {#sec-hsd-grassmannians}

:::{.definition #def:hsd-symmetric-space title="Symmetric spaces" defines="symmetric space; Hermitian symmetric; symmetric; symmetric spaces; Hermitian; hermitian-symmetric-2|Hermitian Symmetric"}
A connected Riemannian manifold is @{term:def:hsd-symmetric-space/symmetric} if every point $x$ admits an isometry $s_x$ with $s_x(x)=x$ and $(ds_x)_x=-1$. It is @{term:def:hsd-symmetric-space/hermitian-symmetric} if it is @{term:def:hsd-symmetric-space/hermitian} and each $s_x$ can be chosen holomorphic [@Hel01, §IV.3 and §VIII.4; @Viv14, Definition 2.4].
:::

:::{.remark #rmk:hsd-local-symmetry title="Local and global symmetries"}
In normal coordinates the geodesic symmetry at $x$ is $s_x(\exp_xv)=\exp_x(-v)$. For the Levi-Civita @{term:def:calculus-connection} it is a local isometry at every point precisely when $\nabla R=0$ [@Hel01, Chapter IV, §1, Theorems 1.1 and 1.3]. If also $\nabla J=0$, the local symmetries preserve $J$: they preserve the @{term:def:calculus-connection}, and their differentials commute with $J$ at $x$ and hence throughout a normal neighborhood by @{term:def:transport-and-monodromy/parallel-transport}. The latter equation is the Kähler criterion of @thm:calculus-kahler-equivalences. A global symmetry is a holomorphic isometry defined on all of $M$; the local condition alone does not give one on a quotient of $M$.

An involutive holomorphic isometry fixing $x$ with $x$ isolated in its fixed locus has $(ds_x)_x=-1$. Indeed, the differential of an @{term:def:endomorphism-monoid/involution} has eigenvalues $\pm1$, and the $+1$ eigenspace is tangent to its local fixed locus. This is the isolated-fixed-point formulation in [@Viv14, Definition 2.4 and Remark 2.5].
:::

:::{.remark #rmk:hsd-types title="Euclidean, compact, and noncompact types"}
A @{term:def:hsd-symmetric-space/hermitian-symmetric} manifold of @{term:def:euclidean-coxeter-system/initial-euclidean} type is $\mathbb C^m/\Lambda$ with its @{term:def:calculus-flat/flat} metric, for a discrete additive subgroup $\Lambda\subset\mathbb C^m$. A non-Euclidean one is [irreducible]{.other-sense} if it has no nontrivial product decomposition. Every @{term:def:hsd-symmetric-space/hermitian-symmetric} manifold has a unique product decomposition into a @{term:def:euclidean-structure/euclidean} factor, a product of compact [irreducible]{.other-sense} factors, and a product of noncompact [irreducible]{.other-sense} factors [@Viv14, Definition 2.7 and Theorem 2.9]. The last factors are @{term:def:hsd-symmetric-space/hermitian-symmetric} [domains]{.other-sense}. Their Borel embeddings are open embeddings into the corresponding compact [duals]{.other-sense} [@Viv14, §2.4].

A bounded @{term:def:hsd-symmetric-space/symmetric} [domain]{.other-sense} is a connected bounded open set $D\subset\mathbb C^N$ with an involutive biholomorphism fixing each chosen point in isolation. Its Bergman metric makes it a @{term:def:hsd-symmetric-space/hermitian-symmetric} manifold of noncompact type; conversely, the Harish-Chandra embedding realizes each manifold of noncompact type as such a [domain]{.other-sense} [@Viv14, Theorems 2.25 and 2.27].
:::

The quotients below are diffeomorphisms of homogeneous manifolds. Their invariant metrics have a choice of scale. For a transitive action, the map $G/G_x\to Gx$, $gG_x\mapsto gx$, gives the identification.

:::{.example #ex:hsd-compact-grassmannians title="Ordinary Grassmannians"}
Let $\operatorname{Gr}_p(k^{p+q})$ denote the space of $p$-dimensional $k$-subspaces. @{term:def:orthonormal-basis/orthonormal-bases} give

\begin{align*}
\operatorname{Gr}_p(\mathbb R^{p+q})
&\cong\frac{\operatorname O(p+q)}{\operatorname O(p)\times\operatorname O(q)}
\cong\frac{\operatorname{SO}(p+q)}{S(\operatorname O(p)\times\operatorname O(q))},\\
\operatorname{Gr}^{\mathrm{or}}_p(\mathbb R^{p+q})
&\cong\frac{\operatorname{SO}(p+q)}{\operatorname{SO}(p)\times\operatorname{SO}(q)},\\
\operatorname{Gr}_p(\mathbb C^{p+q})
&\cong\frac{\operatorname U(p+q)}{\operatorname U(p)\times\operatorname U(q)}
\cong\frac{\operatorname{SU}(p+q)}{S(\operatorname U(p)\times\operatorname U(q))},\\
\operatorname{Gr}_p(\mathbb H^{p+q})
&\cong\frac{\operatorname{Sp}(p+q)}{\operatorname{Sp}(p)\times\operatorname{Sp}(q)}.
\end{align*}

The oriented formula is for $p,q>0$. In particular,

\begin{align*}
S^n&\cong\operatorname{SO}(n+1)/\operatorname{SO}(n)
\cong\operatorname{Gr}^{\mathrm{or}}_1(\mathbb R^{n+1}),\\
\mathbb P^n(\mathbb R)&\cong\operatorname{SO}(n+1)/S(\operatorname O(n)\times\operatorname O(1)),\\
\mathbb P^n(\mathbb C)&\cong\operatorname{SU}(n+1)/S(\operatorname U(n)\times\operatorname U(1)),\\
\mathbb P^n(\mathbb H)&\cong\operatorname{Sp}(n+1)/(\operatorname{Sp}(n)\times\operatorname{Sp}(1)).
\end{align*}

The @{term:def:path-connectedness/sphere} has isometry @{term:def:group/group} $\operatorname O(n+1)$; its antipodal quotient has isometry @{term:def:group/group} $\operatorname{PO}(n+1)$. @{term:def:euclidean-structure/initial-euclidean-space} has the homogeneous description $\mathbb R^n\cong(\mathbb R^n\rtimes\operatorname O(n))/\operatorname O(n)$.
:::

:::{.definition #def:hsd-positive-grassmannians title="Positive Grassmannians" defines="positive Grassmannian; gr-k-plus-r-p-q|$\operatorname{Gr}_k^+(\mathbb R^{p,q})$; oriented positive Grassmannian; gr-k-plus-or-r-p-q|$\operatorname{Gr}_k^{+,\mathrm{or}}(\mathbb R^{p,q})$"}
On $\mathbb R^{p,q}$ use the form with matrix $I_{p,q}$. Define the @{term:def:hsd-positive-grassmannians} by

\begin{align*}
\operatorname{Gr}_k^+(\mathbb R^{p,q})
&=\{V\subset\mathbb R^{p,q}:\dim V=k,\ (\ ,\ )|_V>0\}.
\end{align*}

Adding an @{term:def:free-module-orientation/orientation} gives $\operatorname{Gr}_k^{+,\mathrm{or}}$. For $0\leq k\leq p$, extension of @{term:def:orthonormal-basis/orthonormal-bases-e4afc65} gives

\begin{align*}
\operatorname{Gr}_k^+(\mathbb R^{p,q})
&\cong\frac{\operatorname O(p,q)}{\operatorname O(k)\times\operatorname O(p-k,q)},\\
\operatorname{Gr}_k^{+,\mathrm{or}}(\mathbb R^{p,q})
&\cong\frac{\operatorname O(p,q)}{\operatorname{SO}(k)\times\operatorname O(p-k,q)}.
\end{align*}

In particular, the @{term:def:group-orbit/stabilizer} of the standard [maximal]{.other-sense} positive subspace $\mathbb R^p\oplus0$ is $\operatorname O(p)\times\operatorname O(q)$. For $p,q>0$, the oriented [maximal]{.other-sense} @{term:def:hsd-positive-grassmannians} has two components, each isomorphic to

\begin{align*}
\frac{\operatorname{SO}^0(p,q)}{\operatorname{SO}(p)\times\operatorname{SO}(q)}.
\end{align*}

Over $\mathbb C$, the corresponding @{term:def:hsd-positive-grassmannians} is
$\operatorname{Gr}_p^+(\mathbb C^{p,q})\cong\operatorname U(p,q)/(\operatorname U(p)\times\operatorname U(q))\cong\operatorname{SU}(p,q)/S(\operatorname U(p)\times\operatorname U(q))$.
:::

:::{.remark #rmk:hsd-positive-graphs title="Graph coordinates"}
Every [maximal]{.other-sense} positive subspace of $\mathbb R^p\oplus\mathbb R^q$ is the graph of a unique map $A:\mathbb R^p\to\mathbb R^q$. Its restricted form is $I_p-A^{\mathsf t}A$, so

\begin{align*}
\operatorname{Gr}_p^+(\mathbb R^{p,q})
&\cong\{A\in\operatorname{Mat}_{q\times p}(\mathbb R):I_p-A^{\mathsf t}A>0\}.
\end{align*}

An @{term:def:orientation-classes/orientation} on the graph is specified by an @{term:def:orientation-classes/orientation} of its projection onto $\mathbb R^p$. For $p=2$, transposing $A$ gives the model $\{B\in\operatorname{Mat}_{2\times q}(\mathbb R):I_2-BB^{\mathsf t}>0\}$ for either component.
:::

### Isotropic Grassmannians and complex structures

:::{.definition #def:hsd-isotropic-grassmannians title="Isotropic Grassmannians" defines="$\operatorname{OGr}_k(V,b)$; sgr-k-v-omega|$\operatorname{SGr}_k(V,\omega)$; Lagrangian Grassmannian; lgr-v-omega|$\operatorname{LGr}(V,\omega)$"}
For a @{term:def:polarization/nondegenerate} @{term:def:form-axioms} $b$ on $V$, write $\operatorname{OGr}_k(V,b)=\{W\in\operatorname{Gr}_k(V):b|_{W\times W}=0\}$. For an @{term:def:alternating-form/alternating} form $\omega$, use $\operatorname{SGr}_k(V,\omega)$ for the same condition. In symplectic dimension $2n$, $\operatorname{LGr}(V,\omega)=\operatorname{SGr}_n(V,\omega)$ is the @{term:def:hsd-isotropic-grassmannians/lagrangian-grassmannian}.
:::

:::{.example #ex:hsd-isotropic-models title="Compact models for isotropic Grassmannians"}
Choose a positive compatible complex structure on $(\mathbb R^{2n},\omega)$. A real @{term:def:isotropic-subspace/isotropic} $k$-frame is unitary after orthonormalization, and its @{term:def:group-orbit/stabilizer} gives

\begin{align*}
\operatorname{SGr}_k(\mathbb R^{2n},\omega)
&\cong\frac{\operatorname U(n)}{\operatorname O(k)\times\operatorname U(n-k)},&
\operatorname{LGr}(\mathbb R^{2n},\omega)&\cong\operatorname U(n)/\operatorname O(n),\\
\operatorname{LGr}(\mathbb C^{2n},\omega)
&\cong\operatorname{Sp}(n)/\operatorname U(n).
\end{align*}

In the complex case, extend an @{term:def:orthonormal-basis} of a @{term:def:lagrangian/initial-lagrangian} using the standard quaternionic structure to obtain a symplectic unitary @{term:def:based-module}; its @{term:def:group-orbit/stabilizer} is $\operatorname U(n)$.

For real @{term:def:signature} $(p,q)$ and $k\leq\min(p,q)$, an @{term:def:isotropic-subspace/isotropic} plane is the graph of an isometry between $k$-planes in the positive and negative factors. Consequently

\begin{align*}
\operatorname{OGr}_k(\mathbb R^{p,q})
&\cong\frac{\operatorname O(p)\times\operatorname O(q)}
{\Delta\operatorname O(k)\times\operatorname O(p-k)\times\operatorname O(q-k)}.
\end{align*}

For the complexification of a positive real quadratic space,

\begin{align*}
\operatorname{OGr}_k(\mathbb C^N,\textstyle\sum z_i^2)
&\cong\frac{\operatorname O(N)}{\operatorname U(k)\times\operatorname O(N-2k)}.
\end{align*}

Indeed, a complex @{term:def:isotropic-subspace/isotropic} $k$-plane determines an @{term:def:orthogonal-complement/orthogonal} complex structure on its underlying real $2k$-plane, and conversely its $i$-eigenspace recovers the @{term:def:isotropic-subspace/isotropic} plane. For $N=2n$, this gives $\operatorname O(2n)/\operatorname U(n)$, with two components $\operatorname{SO}(2n)/\operatorname U(n)$. Changing the complex quadratic form to the [split]{.other-sense} matrix $D_n$ gives an isomorphic variety.
:::

:::{.remark #rmk:hsd-structures-versus-subspaces title="Spaces of compatible structures"}
- @{term:def:orthogonal-complement/initial-orthogonal} complex structures on $\mathbb R^{2n}$ form $\operatorname O(2n)/\operatorname U(n)$.
- Quaternionic-linear @{term:def:orthogonal-complement/orthogonal} complex structures on $\mathbb H^n$ form $\operatorname{Sp}(n)/\operatorname U(n)$: conjugate left multiplication by $i$, whose centralizer is $\operatorname U(n)$.
- Conjugate-linear isometric @{term:def:endomorphism-monoid/involutions} on $\mathbb C^n$ form $\operatorname U(n)/\operatorname O(n)$. Their fixed real subspaces are @{term:def:lagrangian/initial-lagrangian} for the imaginary part of the @{term:def:ring-with-involution/hermitian} form.
- Conjugate-linear isometries $Q$ on $\mathbb C^{2n}$ with $Q^2=-1$ form $\operatorname U(2n)/\operatorname{Sp}(n)$; these are compatible quaternionic structures.
- Positive $\omega$-compatible complex structures on $\mathbb R^{2n}$ form $\operatorname{Sp}(2n,\mathbb R)/\operatorname U(n)$, as in @sec-hsd-siegel.

Each quotient follows by taking an @{term:def:orthonormal-basis} adapted to the structure and computing its @{term:def:group-orbit/stabilizer}. In particular, a quaternionic @{term:def:ring-with-involution/hermitian} vector space needs a specified additional form before an @{term:def:isotropic-subspace/isotropic} Grassmannian is defined.
:::

:::{.example #ex:hsd-split-isotropics title="Split Hermitian and skew-Hermitian forms"}
For $k=\mathbb R,\mathbb C,\mathbb H$, put $U_k(n)=\operatorname O(n),\operatorname U(n),\operatorname{Sp}(n)$ respectively. The @{term:def:isotropic-subspace/maximal} @{term:def:isotropic-subspace/isotropic-subspaces} for the [split]{.other-sense} @{term:def:ring-with-involution/hermitian} form with matrix $D_n$ on $k^{2n}$ form

\begin{align*}
\frac{U_k(n)\times U_k(n)}{\Delta U_k(n)}\cong U_k(n).
\end{align*}

After diagonalizing the form to $I_{n,n}$, every such subspace is the graph of an isometry $k^n\to k^n$.

The [maximal]{.other-sense} quaternionic @{term:def:isotropic-subspace/isotropic} $n$-planes for the skew-Hermitian form $b(x,y)=x^*J_ny$ on $\mathbb H^{2n}$ form $\operatorname U(2n)/\operatorname{Sp}(n)$. To see the @{term:def:group-orbit/stabilizer}, regard $J_n$ as an @{term:def:orthogonal-complement/orthogonal} quaternionic-linear complex structure. An @{term:def:isotropic-subspace/isotropic} plane $W$ has $J_nW=W^\perp$. @{term:def:orthonormal-basis/orthonormal-bases} of $W$ and $J_nW$ identify any two such decompositions; transformations commuting with $J_n$ form $\operatorname U(2n)$, and those fixing $W$ form $\operatorname{Sp}(n)$.
:::

## Matrix spaces and symmetric pairs {#sec-hsd-matrices}

Let $\operatorname{Sym}_n(\mathbb R)=\{A:A^{\mathsf t}=A\}$ and $\operatorname{Herm}_n(\mathbb C)=\{A:A^*=A\}$. A superscript $+$ denotes the positive-definite @{term:def:closed-cone/cone}, and a subscript $1$ imposes determinant one. These @{term:def:closed-cone/cones} parametrize positive inner products in a chosen @{term:def:based-module}. The maps $g\mapsto gg^{\mathsf t}$ and $g\mapsto gg^*$ give

\begin{align*}
\operatorname{Sym}_n^+(\mathbb R)&\cong\operatorname{GL}(n,\mathbb R)/\operatorname O(n),&
\operatorname{Sym}_{n,1}^+(\mathbb R)&\cong\operatorname{SL}(n,\mathbb R)/\operatorname{SO}(n),\\
\operatorname{Herm}_n^+(\mathbb C)&\cong\operatorname{GL}(n,\mathbb C)/\operatorname U(n),&
\operatorname{Herm}_{n,1}^+(\mathbb C)&\cong\operatorname{SL}(n,\mathbb C)/\operatorname{SU}(n).
\end{align*}

Surjectivity follows from the positive square root; the displayed compact @{term:def:group/groups} are the @{term:def:group-orbit/stabilizers} of $I_n$. Here positivity includes symmetry or @{term:def:hsd-symmetric-space/hermitian} symmetry. The real dimension of $\operatorname{Sym}_{n,1}^+(\mathbb R)$ is $n(n+1)/2-1$: @{term:def:form-axioms/symmetric} matrices have $n(n+1)/2$ independent entries, and the derivative of determinant at $I_n$ is the nonzero trace functional.

:::{.example #ex:hsd-classical-pairs title="Classical symmetric pairs"}
The classical compact/noncompact pairs are [@Hel01, §X.6, Table V]:

| Type | Noncompact space | Compact [dual]{.other-sense} |
| --- | --- | --- |
| AI | $\operatorname{SL}(n,\mathbb R)/\operatorname{SO}(n)$ | $\operatorname{SU}(n)/\operatorname{SO}(n)$ |
| AII | $\operatorname{SU}^*(2n)/\operatorname{Sp}(n)$ | $\operatorname{SU}(2n)/\operatorname{Sp}(n)$ |
| AIII | $\operatorname{SU}(p,q)/S(\operatorname U(p)\times\operatorname U(q))$ | $\operatorname{SU}(p+q)/S(\operatorname U(p)\times\operatorname U(q))$ |
| BDI | $\operatorname{SO}^0(p,q)/(\operatorname{SO}(p)\times\operatorname{SO}(q))$ | $\operatorname{SO}(p+q)/(\operatorname{SO}(p)\times\operatorname{SO}(q))$ |
| DIII | $\operatorname{SO}^*(2n)/\operatorname U(n)$ | $\operatorname{SO}(2n)/\operatorname U(n)$ |
| CI | $\operatorname{Sp}(2n,\mathbb R)/\operatorname U(n)$ | $\operatorname{Sp}(n)/\operatorname U(n)$ |
| CII | $\operatorname{Sp}(p,q)/(\operatorname{Sp}(p)\times\operatorname{Sp}(q))$ | $\operatorname{Sp}(p+q)/(\operatorname{Sp}(p)\times\operatorname{Sp}(q))$ |

The @{term:def:hsd-symmetric-space/hermitian} families are AIII, DIII, CI, and BDI when one @{term:def:signature} [index]{.other-sense} is two, together with EIII and EVII. The exceptional EIII space has complex dimension $16$ and @{term:def:group/group} locally $E_{6(-14)}$ with [maximal]{.other-sense} compact locally $\operatorname{Spin}(10)\times\operatorname U(1)$; EVII has complex dimension $27$ and @{term:def:group/group} locally $E_{7(-25)}$ with [maximal]{.other-sense} compact locally $E_6\times\operatorname U(1)$. Their compact [duals]{.other-sense} use the compact real forms of $E_6$ and $E_7$ [@Viv14, §§3.5–3.6].
:::

## Hyperbolic models {#sec-hsd-hyperbolic}

:::{.example #ex:hsd-hyperbolic-spaces title="Negative lines"}
For $k=\mathbb R,\mathbb C,\mathbb H$, regard $k^{n+1}$ as a right $k$-vector space. In this model we use the form $h$ linear in the second variable:

\begin{align*}
h(x,y)&=\sum_{j=1}^n\overline{x_j}y_j-\overline{x_{n+1}}y_{n+1},&
\mathbb H_k^n&=\{\ell\in\mathbb P(k^{n+1}):h|_\ell<0\}.
\end{align*}

The positive @{term:def:orthogonal-complement/orthogonal-complement} identifies negative lines with [maximal]{.other-sense} positive $n$-planes. Their homogeneous descriptions are

\begin{align*}
\mathbb H_{\mathbb R}^n&\cong\operatorname{SO}^0(n,1)/\operatorname{SO}(n),\\
\mathbb H_{\mathbb C}^n&\cong\operatorname{SU}(n,1)/S(\operatorname U(n)\times\operatorname U(1)),\\
\mathbb H_{\mathbb H}^n&\cong\operatorname{Sp}(n,1)/(\operatorname{Sp}(n)\times\operatorname{Sp}(1)).
\end{align*}

The real model also identifies with either component of $\operatorname{Gr}^{+,\mathrm{or}}_n(\mathbb R^{n,1})$. The @{term:def:group-orbit} is transitive by an @{term:def:orthonormal-basis} calculation, with the displayed @{term:def:group-orbit/stabilizers}.
:::

:::{.remark #rmk:hsd-hyperboloid title="The hyperboloid"}
Start instead with $\mathbb R^{1,n}$ and $q(x)=x_0^2-\sum_{j=1}^nx_j^2$. The locus $q(x)=1$ is $H^+\sqcup H^-$, where $H^+$ is the sheet $x_0>0$. At $x\in H^+$, $T_xH^+=x^\perp$ is @{term:def:definiteness/negative-definite}, so the @{term:def:hyperbolic-model/hyperbolic} metric is $-q|_{T_xH^+}$. Sending $x$ to its positive line identifies $H^+$ with $\mathbb H_{\mathbb R}^n$ after reversing the sign of the form.

The full isometry @{term:def:group/group} is the sheet-preserving subgroup $\operatorname O^{\mathrm{sheet}}(1,n)$, isomorphic to $\operatorname{PO}(1,n)$: in each pair $\{g,-g\}$ exactly one @{term:def:group-orbit/preserves} $H^+$. Thus the hyperboloid has dimension $n$.

![The two sheets of the hyperboloid $q=-1$ in the opposite-sign convention of $\mathbb R^{2,1}$.](/rendered/fig_hyperbolic_quadric.png){#fig-hyperbolic-two-sheets}

::: {#fig-hyperboloid-cone-sheet .figure}
![](/rendered/fig_hyperboloid_sheet.png){fig-alt="Cone in three-dimensional Minkowski space cut by a level surface"}

A @{term:not:reflection-groups-sign-convention/positive-cone} and one normalized sheet in $\mathbb R^{1,2}$.
:::

Stereographic projection from $(-1,0,\ldots,0)$ gives the [Poincaré]{.other-sense} ball
model. With $x=(x_0,x_1,\ldots,x_n)\in H^+$, its map and inverse are
$$
\phi(x)=\frac{(x_1,\ldots,x_n)}{1+x_0}\in B^n,
\qquad
\phi^{-1}(u)=\frac{(1+\lVert u\rVert^2,\,2u)}{1-\lVert u\rVert^2}.
$$
The hyperboloid equation gives $\lVert\phi(x)\rVert<1$ and verifies the
inverse formula. In this model geodesics are diameters or circular arcs
@{term:def:orthogonal-complement/orthogonal} to $\partial B^n$. Central projection $x\mapsto(x_1,\ldots,x_n)/x_0$
instead gives the @{term:def:hyperbolic-model/projective} (Klein) ball model; it is not the [Poincaré]{.other-sense}
projection.
:::

:::{.example #ex:hsd-upper-half-plane title="The hyperbolic plane"}
The following models are diffeomorphic, with invariant metrics matched by a scale choice:

\begin{align*}
\mathbb H_{\mathbb R}^2
&\cong\{z\in\mathbb C:\operatorname{Im}z>0\}
\cong\operatorname{SL}(2,\mathbb R)/\operatorname{SO}(2)\\
&\cong\operatorname{Sym}_{2,1}^+(\mathbb R)
\cong\operatorname{SO}^0(2,1)/\operatorname{SO}(2)
\cong\operatorname{Sp}(2,\mathbb R)/\operatorname U(1).
\end{align*}

The Cayley transform $z\mapsto(z-i)/(z+i)$ gives the unit disc, also $\mathbb H_{\mathbb C}^1\cong\operatorname{SU}(1,1)/S(\operatorname U(1)\times\operatorname U(1))$.
Among the spaces $\operatorname{SL}(n,\mathbb R)/\operatorname{SO}(n)$ with $n\geq2$, only $n=2$ is @{term:def:hsd-symmetric-space/hermitian-symmetric}: the @{term:def:irreducible-closed-subset/irreducible} @{term:def:hsd-symmetric-space/hermitian} families in @rmk:hsd-type-dictionary contain the rank-one coincidence $AI_2\cong CI_1$, but no higher-rank $AI_n$ [@Hel01, §X.6.3 and Table V].
:::

:::{.example #ex:hsd-one-dimensional title="The disc, projective line, and flat quotients"}
On $\mathfrak H_1=\{x+iy:y>0\}$, the metric $y^{-2}(dx^2+dy^2)$ has [curvature]{.other-sense} $-1$. The holomorphic isometry $z\mapsto-1/z$ fixes $i$ in isolation; conjugating it by the transitive $\operatorname{PSL}(2,\mathbb R)$ action gives a symmetry at every point. Under the Cayley transform the symmetry at $0\in\mathbb D$ is $z\mapsto-z$. Explicitly,

\begin{align*}
\operatorname{SU}(1,1)&=\Bqty{\begin{pmatrix}a&b\\\bar b&\bar a\end{pmatrix}:|a|^2-|b|^2=1},&
\begin{pmatrix}a&b\\\bar b&\bar a\end{pmatrix}\cdot z&=\frac{az+b}{\bar bz+\bar a}.
\end{align*}

The complex @{term:def:projective-morphism-of-schemes/projective} line, with a Fubini–Study metric scaled to make $\mathbb P^1(\mathbb C)\cong S^2$ the unit round @{term:def:path-connectedness/sphere}, is the compact counterpart. Its holomorphic isometry $[z_0:z_1]\mapsto[z_0:-z_1]$ fixes $[1:0]$ in isolation; $\operatorname{PSU}(2)\cong\operatorname{SO}(3)$ moves this symmetry to every point. Finally, $\mathbb C^m/\Lambda$ is of @{term:def:euclidean-coxeter-system/initial-euclidean} type: translations are transitive and $[z]\mapsto[2a-z]$ is the symmetry at $[a]$ [@Viv14, Example 2.6].
:::
