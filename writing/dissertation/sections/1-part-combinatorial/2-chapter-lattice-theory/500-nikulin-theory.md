### Nikulin's Embedding Theorems {#section-2-5}

Throughout this section, we adopt some simplifying notational conventions: for any lattice $L$, writing $\signature(L) = (p, q)$, we define $\tau(L) = p+q$, $\min \signature(L) = \min\theset{p, q}$, and $\max\signature(L)$ similarly.
Let $S \injects L$ be an embedding of lattices.
We say $L$ is an **overlattice** of $S$ if $\iota(S)$ is a finite index sublattice.
We will be primarily interested in the case where $S\injects L$ is a primitive embedding with $T\definedas S^{\perp L} \injects L$ its (primitively embedded) orthogonal complement.
In this situation, $L$ is an overlattice of $S\oplus T$, and we would like to know when it is of index 1. When this happens, we will say that $S$ **splits** $L$.
We first note a basic tool: for any lattice $L$, there is a canonical primitive embedding \begin{align*}
\delta: L(2) &\to L \oplus L \\
v &\mapsto (v, v)
\end{align*}

#### Scattone's Methods

::: {.remark
    title="Scattone's Method: Enumerating Boundary Components via Niemeier Lattices"
    #rmk:scattone-method-niemeier
}
To motivate the detailed study of primitive embeddings, we note that the method of @Sca87 provides a concrete arithmetic approach to enumerating $0$-cusps in the Baily–Borel compactification $\bbcpt{\ftd}$ of the moduli space of degree-$2d$ polarized K3 surfaces.

By the classification of boundary components for arithmetic quotients of Hermitian symmetric domains [@BB66], $0$-cusps correspond to $\Gamma_{2d}$-orbits of primitive isotropic lines $I \subset L_{2d}$, where
$$
\lkttd \definedas  \generators{-2d} \oplus U^{ 2} \oplus E_8^{ 2}
$$
is the rank-$21$ lattice of signature $(2,19)$ associated to degree-$2d$ polarized K3 surfaces.

Each such cusp corresponds to a degeneration of K3 surfaces with associated lattice $I^\perp / I$, an even lattice of signature $(1,18)$, which encodes the limiting Hodge structure for degenerations to that cusp.
@Sca87 classified boundary components by studying primitive embeddings $U\injects L$ where $L$ is one of the $24$ **Niemeier lattices** -- the even, negative-definite, unimodular lattices of rank $24$.
For each such embedding $U \injects L$, the orthogonal complement $T \definedas  U^{\perp_L}$ is an even, negative-definite, unimodular lattice of rank $22$.
These are the possible isometry classes of lattices of the form $I^{\perp}/I$ at $0$-cusps of $\bbcpt{\ftd}$.
The enumeration of $0$-cusps is thus reduced to counting the orbits of primitive embeddings $U \injects L$ for each Niemeier lattice $L$ up to $\Orth(L)$, where @Sca87 establishes that each such orbit corresponds to a *distinct* $0$-cusp, allowing for an explicit enumeration and thus an understanding of the entire cusp diagram for $\ftd$ for a wide range of values of $d$.
From this, we find that the class number $\cl(T)$ directly influences the number of 0-cusps, and representatives of isometry classes can be used to provide an explicit indexing set.
:::

#### Existence and Uniqueness

::: {.theorem
    title="Nikulin's Analog of Witt's Theorem [@Nik80, Thm. 1.14.4]"
    #thm:nik79-1-14-4
}
Let $S$ be an even lattice and $L$ an even unimodular lattice.
Then

1. **The weak case:**  
  If $\signature(L) > \signature(S)$ and
  $\rank(L) - \rank(S) \geq 2 + \ell(A_S)$,
  then there exists a primitive embedding $S \injects L$ that is unique up to isometry.

1. **The generic case:**  
  If $\signature(L) > \signature(S)$ and
  $\rank(L) - \rank(S) \geq 2 + \max_{p \neq 2} \ell(A_{S_p})$,
  then there exists a primitive embedding $S \injects L$ that is unique up to isometry.

1. **The exceptional 2-adic case:**  
  If $\signature(L) > \signature(S)$ and
  $\rank(L) - \rank(S) = \ell(A_{S_2})$,
  then a primitive embedding exists **if and only if** there exists some $q'$ such that $q_S$ satisfies
  $$
  q_S \cong u_{+}^{(2)}(2) \oplus q' \quad \textor \quad q_S \cong v_{+}^{(2)}(2) \oplus q'
  .$$
:::

::: {.proof}

This is [@Nik80, Thm. 1.14.4], in its three cases: the weak case under the discriminant-length bound, the generic case where only the odd part of the discriminant counts, and the exceptional 2-adic case, in which existence is not automatic but is equivalent to the displayed decomposition of $q_S$.
:::


We note that this is not how @Nik80 originally states the theorem, but rather extracts the case that is more commonly used in applications for clarity.
The generic case is both necessary and sufficient for the existence and uniqueness of a primitive embedding, The weak case, which uses the global invariant $\ell(A_S)$ is easier to check in practice, but only gives a sufficient condition and is thus strictly weaker than the generic case.
This is because if $A$ is any finite abelian group, one can consider the primary decomposition $A = \bigoplus_p A_p$, and there is an inequality $\max_p \ell(A_p) \leq \ell(A) \leq \Sum_p \ell(A_p)$.
Thus, using $\ell(A_S)$ in place of $\max_{p \neq 2} \ell(A_{S_p})$ can exclude embeddings that the generic case would allow.

The weak and generic embedding criteria for Nikulin's theorem coincide if and only if the minimal number of generators of the group equals the maximum of the minimal numbers of generators of its $p$-primary parts, i.e., $\ell(A) = \max_p \ell(A_p)$.
When $\ell(A) > \max_p \ell(A_p)$, the weak criterion requires a larger difference in ranks than the generic criterion, and thus gives only a sufficient (not necessary) condition for embedding.
This is best illustrated through concrete examples:

Let $A = \ZZ_6 \cong \ZZ_2 \times \ZZ_3$.
Then $A_2 = \ZZ_2$ with $\ell(A_2) = 1$, and $A_3 = \ZZ_3$ with $\ell(A_3) = 1$.
Since $A$ is cyclic, we have $\ell(A) = 1$, and $\max\{\ell(A_2), \ell(A_3)\} = 1$.
The weak and generic criteria coincide, since $\ell(A) = \max\{\ell(A_2), \ell(A_3)\}$.

Let $A = \ZZ_2 \oplus \ZZ_3$.
Then $A_2 = \ZZ_2$ with $\ell(A_2) = 1$, $A_3 = \ZZ_3$ with $\ell(A_3) = 1$, and $\ell(A) = 2$, since both factors are needed to generate $A$.
We have $\max\{\ell(A_2), \ell(A_3)\} = 1$, and the weak criterion now requires rank difference $d$ to satisfy $d\geq 2 + 2$, while the generic criterion only requires $d \geq 2 + 1$.
Thus, the weak case is strictly weaker and more restrictive: it may exclude embeddings allowed by the generic criterion.
Similarly, let $A = \ZZ_2 \oplus \ZZ_2$ Then $A_2 = \ZZ_2 \oplus \ZZ_2$ with $\ell(A_2) = 2$, and $\ell(A) = 2$ with $\max\{\ell(A_2)\} = 2$.
Here, the weak and generic criteria again coincide.
Thus the weak criterion is **always** sufficient, but only necessary when $\ell(A) = \max_p \ell(A_p)$, and the actual difference between the two cases depends highly on the structure of the group in question.
When $\ell(A) > \max_p \ell(A_p)$, the weak criterion is strictly more restrictive and does not capture all cases allowed by the generic condition.

#### Finiteness

::: {.proposition #prop:finiteness-of-embeddings-for-even-unimodular-lattices
  title="Finiteness of embeddings for even, unimodular lattices"
}
If $S$ and $L$ are even lattices and $L$ is unimodular, then $\Emb(S, L)$ is a finite set.
:::

::: {.proof}
By [@Nik79a, Prop. 1.6.1], such a primitive embedding $\iota: S \injects L$ is determined by an isometry $\gamma: A_{S} \iso A_{T}(-1)$, two such primitive embeddings are equivalent if and only if $\gamma_{1}$ is conjugate to $\gamma_{2}$ under $\Orth\left(A_{T}\right)$, and $\iota_{1}\left(S_{1}\right) \iso \iota_{2}\left(S_{2}\right)$ are equivalent primitive sublattices if $\exists(\phi, \psi) \in \Orth(S) \oplus \Orth(T)$ such that $\left.\gamma_{1} \circ \phi\right|_{A_{S}}=\left.\psi\right|_{A_{T}} \circ \gamma_{2}$.
Since $A_{S}, A_{T}$ are finite abelian groups, $\Isom\left(A_{S}, A_{T}\right)$ is a finite set, as is $\Orth\left(A_{T}\right)$.
Moreover, noting that if $S_{1} \iso S_{2}$ then $A_{S_{1}} \iso A_{S_{2}}$ and thus $\Emb\left(S_{1}, L\right) \cong \Emb\left(S_{2}, L\right)$, so $\Emb(S, L)$ only depends on the isometry class of $S$.
Since gen $(S)$ is a finite set, there are only finitely many isometry classes of $S$, so the class group $\cl(S)$ is finite and thus $\Emb(S, L)$ a finite set.
:::

#### Splitting

::: {.remark #rmk:discriminant-form-and-anti-isometry title="Discriminant form and anti-isometry"}
The discriminant group $A_S = S^\vee/S$ of $S$ carries a finite quadratic form $q_S$.
The structure of the orthogonal complement $T$ and the existence of an overlattice are governed by the existence of an **anti-isometry** between $(A_S, q_S)$ and $(A_T, -q_T)$.
This anti-isometry encodes the gluing data for constructing $L$ as an overlattice of $S \oplus T$.
The following results collect the relevant facts for this aspect of the theory:
:::

::: {.theorem
    title="Primitive Embedding Theorem [@PS24, Prop. 15.1.1]"
    #thm:primitive-embedding-corrected
}
Let $S$ be a primitive non-degenerate sublattice of a unimodular lattice $L$, and let $T = S^{\perp L}$ be its orthogonal complement.
Then:

1. $S \oplus T$ is a sublattice of $L$ of finite index.

2. $[L\colon S \oplus T] = |A_S| = |A_T|$, where $A_S = S^*/S$ and $A_T = T^*/T$ are the discriminant groups.

3. There is a canonical isomorphism $\psi: A_S \to A_T$ such that the discriminant forms are related by an **anti-isometry**:
   $$
   q_{A_T}(\psi(x)) = -q_{A_S}(x) \qquad \forall x\in A_S
   .$$

:::

::: {.proof}

This is [@PS24, Prop. 15.1.1].
For (2), $S\oplus T\iscontainedin L$ with all three of finite index in the common $S^*\oplus T^*$, and $\det L = \det S\cdot\det T / [L:S\oplus T]^2$; since $L$ is unimodular this gives $[L:S\oplus T]^2 = \abs{A_S}\abs{A_T}$, and the snake lemma applied to the two inclusions computes the index as $\abs{A_S}$, whence $\abs{A_S} = \abs{A_T}$.
For (3), an element of $L$ that is not in $S\oplus T$ pairs integrally with $S$ and with $T$, so $L/(S\oplus T)$ is the graph of an anti-isometry $A_S\to A_T$; this is the gluing datum.
:::


#### Gluing and Overlattices

Throughout this section, for a discriminant group $(G, q)$, we write $G(n)$ for the group $G$ with quadratic form $\tilde q \definedas n q$.
In particular, $G_1\iso G_2(-1)$ are isometric by a map $f$ if and only if $G_1\cong G_2$ as groups and $q_1(v) = -q_2(f(v))$ for all $v\in G_1$.
Let $L$ be as above; a primitive embedding $S \injects L$ with $T\definedas S^{\perp L}$ is uniquely determined by the choice of

1. A subgroup $H \leq A_{L}$, the *embedding subgroup*, and

2. An isometry $\gamma: H \iso H^{\prime} \iscontainedin A_{S}$, the *embedding isometry*, where $H'$ is the image of $H$.

Letting $\Gamma$ be the graph of $\gamma$ in $A_{L} \oplus A_{S}(-1)$, one has $A_{T}=\Gamma^{\perp} / \Gamma$ and we note that there is a discriminant formula
$$
|\disc{T}|=\frac{|\disc{L}| \cdot|\disc{S}|}{(\sharp H)^{2}}
.$$
Now let $\iota:S\hookrightarrow L$ be a full-rank inclusion of even integral lattices; identify them in their common rational quadratic space and set $H_L=L/S$. Then $S\subset L\subset L^\vee\subset S^\vee$ and $H_L$ is a finite subgroup of $A_S$. Unimodularity of $L$ is a separate possible condition and is not needed for the overlattice correspondence.
Using the chain of embeddings $S \injects L \injects L^{\vee} \injects S^{\vee}$ to produce embeddings $H_{L} \injects L^{\vee} / S \injects A_{S}$, one can regard $H_L$ as a subgroup of $A_S$.
Conversely, for a subgroup $H \leq A_{S}$, write $\eta: S^{\vee} \to A_{S}$ and define a lattice $S_{H}\definedas \inverseof{\eta}(H) \iscontainedin S^{\vee}$.
We note that $S_{H} \supseteq S$, so $S_{H}$ is an overlattice of $S$.

These constructions are mutually inverse and define a bijection: \begin{align*}
\{\text { Even overlattices } L \text { of } S\} & \mapstofrom
\left\{\text { Isotropic subgroups } H \leq A_{S}\right\} \\
L &\mapsto H_{L}\definedas L / S \\
L\definedas S_{H} & \leftarrow H
\end{align*}

We apply this to the following:

::: {.proposition #prop:500-nikulin-theory-2}
Let $L$ be an even unimodular lattice, let $\iota:S\hookrightarrow L$ be a primitive nondegenerate sublattice, and put $T=S^{\perp L}$.
Then $|\disc{S}|=|\disc{T}|$, and if $S$ is unimodular, then $L \cong$ $S \oplus T$.
:::

::: {.proof}
We have
$$
|\disc{S}|=\sharp A_{S} = \size A_{T}=|\disc{T}| .
$$
The isometry follows from Proposition 1.3.7: since $S \oplus T \leq L$ is a full-rank sublattice, $T$ is also unimodular and thus
$$
[L: S \oplus T]^{2}=\frac{\disc{S \oplus T}}{\disc{L}}=\frac{\disc{S} \cdot \disc{T}}{\disc{L}}=1 .
$$
Finally, a pair of isometries of $S$ and $T$ lifts to an isometry of $L$ if and only if they preserve $H_{L}$, or equivalently commute with the glue map.
Thus given $S\injects L$ as above with $T\definedas S^{\perp L}$, even if $S$ does not split $L$, we still have a way to construct isometries on $L$: one first constructs isometries $f_S\in \Orth(S)$ and $f_T \in \Orth(T)$ such that the restricted action of $f_S$ to $A_S$ and that of $f_T$ to $A_T$ agree, using the anti-isometry $A_S\iso A_T(-1)$, then produces a lift of $f_S \oplus f_T$ to an element of $f\in \Orth(L)$ that restricts to both $f_S$ and $f_T$.
In particular, $f$ stabilizes both $S$ and $T$, and thus defines isometries in the stabilizers $\Stab_{\Orth(L)}(S)$ and $\Stab_{\Orth(L)}(T)$.
:::

#### Applications to $\fentwo$ {#sec:applications-fent}

In this application $E_8$ denotes the negative-definite root lattice, namely $E_8(-1)$ relative to the positive Euclidean convention of @sec:root-lattices. Thus the K3 lattice is $L=U^{\oplus3}\oplus E_8^{\oplus2}$ with signature $(3,19)$.

To see some of this theory applied to the moduli problem at hand, we take a small detour to prove that $\fentwo$ is the normalization of a closed subvariety of $\fttz$ -- an essential ingredient in the main theorem.
The strategy is as follows:

1. Identify a morphism $\Psi: \fentwo \to \fttz$ arising from a lattice embedding $\tilde \Psi: \ten \injects \tdp$.

2. Establish a rigidity theorem at the level of lattice embeddings to assert that $\Psi$ is well-defined and canonically determined.

3. Restrict $\Psi$ to its scheme-theoretic image, i.e. the smallest closed subscheme of $\fttz$ through which $\Psi$ factors, to obtain $\Psi: \fentwo \to X$

4. Use normality of the arithmetic quotient source and the finite generically injective morphism of [@AEGS25, Lem. 2.8]. A finite birational morphism from a normal variety is the normalization of its reduced image; this does not require, or imply, normality of that image.

First the lattice embedding gives a holomorphic map of connected type IV domains \begin{align*}
\tilde \Psi: \halfpd{\ten} \to \halfpd{\tdp} \\
\end{align*}

This follows from defining an embedding of lattices by \begin{align*}
\tilde \Psi: \ten \definedas U \oplus U(2) \oplus E_8(2) &\injects \tdp\definedas  U \oplus U(2) \oplus E_8^2 \\
(u_1, u_2, v) &\mapsto (u_1, u_2, v, v)
\end{align*} which in block form is $(\id, \id, \delta)$ where $\delta$ is the canonical doubling embedding.
To see that this induces a well-defined morphism after passing from lattices to period domains, note that its construction is functorial: it involves tensoring to $\CC$, projectivizing, restricting to a quadric, and then further restricting to a semialgebraic subset in both the source and the target, cut out by precisely the same conditions.
The map $\tilde\Psi$ is holomorphic as the restriction of the projectivized linear map to the type IV domains. These domains are analytic open subsets of projective quadrics; quasiprojectivity and algebraicity are statements about their arithmetic quotients. For the arithmetic subgroup verified below, algebraicity of the induced quotient map is [@AEGS25, Lem. 2.8], using [@BB66].

We now claim this morphism is well-defined and canonical in the following sense: let $A_i\to B_i \to C_i$ for $i=1,2$ be two sequences of primitive embeddings.
We say two such sequences are **equivalent** if there exist isometries making the following diagram commute:

\begin{tikzcd}
A_1 \arrow[r, "f_1"] \arrow[d, "\phi_A", "\simeq"'] & B_1 \arrow[r, "g_1"] \arrow[d, "\phi_B", "\simeq"'] & C_1 \arrow[d, "\phi_C", "\simeq"'] \\
A_2 \arrow[r, "f_2"] & B_2 \arrow[r, "g_2"] & C_2
\end{tikzcd}

In particular, if $C_1 = C_2 = L$ is a fixed lattice, then $\phi_C\in\Orth(L)$ and we say the sequences are *equivalent up to $\Orth(L)$*. If $A_1 = A_2 = A$ and $B_1=B_2 = B$ are also fixed and any two such sequences $A \to B \to L$ are equivalent, we say the sequence is **unique up to isometry** or **unique up to $\Orth(L)$**. We observe several useful facts:

- $A\injects B\injects L$ is unique up to $\Orth(L)$ if and only if $B^{\perp L}\injects A^{\perp L}\injects L$ is,

- $A\injects B\injects L$ is unique if $B\injects L$ is unique and $A\injects B$ is unique,

- $A(n) \injects B(n)$ is unique if $A\injects B$ is unique

The following is proved as [@AEGS25, Lem. 2.4]:

::: {.proposition #prop:500-nikulin-theory-3}
The following sequence of primitive embeddings is unique up to isometry: \begin{align*}
\tilde \Psi: \ten \injects \tdp \injects \lkt
.\end{align*}
:::

::: {.proof}
Passing to orthogonal complements in $\lkt$ yields the sequence
$$
\qty{
  \sdp\injects\sen\injects L
} =
\qty{
  U(2) \injects U(2) \oplus E_8(2) \injects L
}
.$$
We first claim $U(2) \injects U(2) \oplus E_8(2)$ is unique.
By untwisting, it suffices to show that $U\injects U\oplus E_8$ is unique.
Write $U = S = \II_{1,1}$ and $U \oplus E_8 = L = \II_{1, 9}$, noting that both are the unique even unimodular lattices with those signatures.
The existence of an embedding $S\injects L$, is clear, since one can simply take $x\mapsto (x, 0)$ and check that the cokernel is isometric to $E_8$ and thus free.
For uniqueness, let $T\definedas S^{\perp L}$: then $T$ is an even unimodular lattice of signature $(0, 8)$, and thus isometric to $E_8 = \II_{0, 8}$, which is unique up to isometry.
So if $j_i: S_i \injects L$ are any two primitive embeddings, there are decompositions $L \cong S_1 \oplus T_1$ and $L\cong S_2 \oplus T_2$ where $S_1\cong S_2 \cong \II_{1,1}$ and $T_1\cong T_2 \cong \II_{0, 8}$ are both unique up to isometry.
So there exist isometries $\phi_S: S_1\to S_2$ and $\phi_T: T_1\to T_2$, and thus an isometry $\phi_S \oplus \phi_T: S_1\oplus T_1\to S_2\oplus T_2$.
Since $S_i, T_i$ are unimodular, $\phi_S$ and $\phi_T$ trivially act identically on the discriminant groups, and thus lift to an isometry $\phi\in \Orth(L)$.
So $j_1$ is equivalent to $j_2$ as an embedding.

We now claim that the second embedding $U(2)\oplus E_8(2)\injects\lkt=U^{\oplus3}\oplus E_8^{\oplus2}$ is unique.
This follows from Nikulin's version of Witt's @thm:nik79-1-14-4:

1. $\signature(\lkt) = (3, 19) > \signature(U(2) \oplus E_8(2)) = (1, 9)$,

2. $\rank(\lkt) - \rank(U(2) \oplus E_8(2)) = 22-10 \geq 2 + \ell(A_S) = 2 + 10$.

We conclude by the observations above.
:::

::: {.proposition #prop:500-nikulin-theory-4 title="The degree-two group is precisely the extension image"}
For the specified primitive inclusion $T_{\mathrm{En}}\subset T_{\mathrm{dP}}$, one has
$$\operatorname{im}\bigl(\operatorname{Stab}_{O(T_{\mathrm{dP}})}(T_{\mathrm{En}})\to O(T_{\mathrm{En}})\bigr)=\Gamma_{\mathrm{En},2}.$$
Consequently the period embedding descends to the algebraic morphism
$$\Psi:\fentwo\longrightarrow\fttz$$
of [@AEGS25, Lem. 2.8]. On connected domains use the component-preserving subgroups. The extension image is not all of $O^+(T_{\mathrm{En}})$, and this statement does not choose a homomorphic section of the restriction map.
:::

::: {.proof}
Let \(L\) denote the full unimodular K3 lattice, let \(S_{\mathrm{En}}=U(2)\perp E(2)\) and \(S_{\mathrm{dP}}=U(2)\subset S_{\mathrm{En}}\) be the invariant lattices, and write \(a,b\) for the isotropic basis of \(S_{\mathrm{dP}}\), with polarization \(H=a+b\). These are the invariant lattices and polarization of [@AEGS25, Defs. 2.3, 2.5–2.6]. Put $S=T_{\mathrm{En}}$ and $M=T_{\mathrm{dP}}$. The required group is exactly
\[
 \operatorname{im}\big(\operatorname{Stab}_{O(M)}(S)\to O(S)\big)=\Gamma_{\mathrm{En},2},
\]
not \(O(S)\). Here is an independent proof of both inclusions.

* If \(f\in\Gamma_{\mathrm{En},2}\), Definition 2.6 realizes it by an isometry of \(L\) commuting with \(I_{\mathrm{En}}\) and fixing \(H\), hence preserving \(S_{\mathrm{En}}\). The only isotropic vectors \(z\in S_{\mathrm{En}}\) with \((z,H)=2\) are \(a,b\): writing \(z=ma+nb+u\) gives \(m+n=1\) and \(4mn+u^2=0\), with \(mn=m(1-m)\le0\) and \(u^2\le0\), equality in both forcing \(u=0\) and \(m=0\) or \(1\). Thus the realizing isometry permutes \(a,b\), preserves their span \(S_{\mathrm{dP}}\), and hence preserves its orthogonal complement \(M\). Restriction gives the desired integral extension of \(f\).
* Conversely, for an isometry \(g\in O(M)\) preserving \(S\), its discriminant action transfers across the anti-isometry \(A_M\simeq A_{S_{\mathrm{dP}}}\) supplied by unimodular gluing in \(L\). The discriminant form of \(S_{\mathrm{dP}}=U(2)\) has precisely two nonzero isotropic classes \([a/2],[b/2]\) and one nonsingular class \([(a+b)/2]\). Every discriminant isometry is therefore induced either by the identity or by \(a\leftrightarrow b\), both fixing \(H\). Nikulin Proposition 1.6.1 and Corollary 1.5.2 lift this compatible pair to \(L\). The lift preserves \(S\) and its orthogonal complement, so commutes with \(I_{\mathrm{En}}\), and fixes \(H\). Its restriction belongs to \(\Gamma_{\mathrm{En},2}\).

Equivalently, gluing \(S\perp K\) into \(M\) uses the graph of the identification between the full \(A_{E(2)}\) summand of \(A_S=A_{U(2)}\perp A_{E(2)}\) and \(A_K\). Indeed the additional representatives are \((z,0)=((z,z)+(z,-z))/2\), for \(z\in E\). Thus preservation of this discriminant summand is a necessary condition for extension. The reflection in the following counterexample violates it by sending \([(t,t)/2]\) to a class with nonzero \(B\)-component \([p/2]\).

Restrict to the component-preserving subgroup when working on the connected type IV domain; an extension has the same action on an oriented positive two-plane in \(S\).


The denominator of the source is therefore the degree-two stabilizer, so all its representatives extend. This is the required equivariance, and algebraicity is the arithmetic quotient assertion in [@AEGS25, Lem. 2.8].
:::

::: {.example #ex:enriques-isometry-no-del-pezzo-extension title="A component-preserving Enriques isometry that does not extend"}
Write \(E=E_8(-1)\), \(B=U(2)\) with isotropic basis \(p,q\), \((p,q)=2\), and use the displayed primitive inclusion:
\[
 S=T_{\mathrm{En}}=U\perp B\perp\Delta E
 \subset M=T_{\mathrm{dP}}=U\perp B\perp(E\perp E).
\]
Here \(\Delta E=\{(z,z):z\in E\}\cong E(2)\). Choose adjacent simple roots \(r,t\in E\) with \(r^2=t^2=-2\), \((r,t)=1\). Put \(w=p+(r,r)\in S\). Then \(w^2=-4\), and \((w,S)\subseteq2\mathbb Z\). Consequently the reflection
\[
 s_w(x)=x+\frac{(x,w)}2w
\]
is an integral involutive isometry of \(S\). It preserves a positive-plane component because \(w^\perp\) has signature \((2,9)\) and it fixes every vector there.

Suppose \(g\in O(M)\) extends \(s_w\). It must preserve \(K=S^{\perp M}=\{(z,-z):z\in E\}\). In the rational orthogonal decomposition \(M_{\mathbb Q}=S_{\mathbb Q}\perp K_{\mathbb Q}\), take the integral vector \(x=(t,0)\) of the two \(E\) summands. Then
\[
 x=\tfrac12(t,t)+\tfrac12(t,-t),
 \qquad
 s_w\big(\tfrac12(t,t)\big)=\tfrac12(t,t)+\tfrac12 w.
\]
The second equality follows from \(((t,t)/2,w)=1\). Since \(g(K_{\mathbb Q})=K_{\mathbb Q}\) and \(K_{\mathbb Q}\) has zero \(B\)-component, the \(B\)-component of \(g(x)\) is \(p/2\). This is not in \(B\), contradicting the displayed direct-sum decomposition of \(M\) over \(\mathbb Z\). Thus there is **no** integral extension to \(M\).

This is an exact calculation, independent of any computational provider or completeness assumption.


:::

::: {.lemma
  title="[@AEGS25, Lemma 2.8]"
  #lem:fent-to-fttz-closed-immersion
}
There exists a closed subscheme $X \subset \fttz$ such that $\fentwo$ is canonically isomorphic to the normalization of $X$.
:::

::: {.proof}
By [@AEGS25, Lem. 2.8], with the degree-two extension image of @prop:500-nikulin-theory-4, $\Psi$ is finite and generically injective onto a reduced closed subvariety $X$. In characteristic zero this makes it birational onto $X$. The source arithmetic quotient is normal: locally its analytic ring is the invariant ring of a normal domain under a finite stabilizer, and such invariants are normal. An arithmetic quotient may have quotient singularities, so it need not be a complex manifold.

On an affine open $\Spec A$ of $X$, its finite inverse image has ring $D$ with $A\subset D\subset\Frac A$ and $D$ normal. Every element of the integral closure of $A$ is integral over $D$ and hence lies in $D$, while $D$ is integral over $A$. Thus $D$ is the integral closure of $A$, proving that the source is the normalization. The image need not be normal: $\CC[t^2,t^3]\subset\CC[t]$ is the elementary finite birational counterexample to inheriting normality from an ambient normal variety. Actual nonnormal points of this Enriques image are given in @thm:enriques-nl-interior-multibranch.
:::
