::: {.proposition #prop:coble-quarter-ade-normalized-fibres title="Finite normalized fibres on the normal quarter-point plus ADE locus"}
Let $z$ be a closed point of $Y_{\rm con}$ whose underlying stable pair $(Z_0,\varepsilon\bar W_0)$ has a geometrically integral normal surface, exactly one $1/4(1,1)$ singularity and only Du Val singularities elsewhere. Then $\pi_1^{-1}(z)$ is finite. Likewise, let $\mu_0:X_0\to Z_0$ be the minimal extraction of the quarter point alone, with exceptional curve $C$, put $W_0'=\mu_0^*\bar W_0-C/2$, and let $y$ be the corresponding normalized resolved endpoint. Then $\pi_0^{-1}(y)$ is finite. Here $W_0'$ is the divisorial specialization, not necessarily the strict transform under increased branch contact.
:::

::: {.proof}
**Simultaneous extraction and integral class specialization.** For any generic-$U$ contracted stable trait $\mathcal Z\to T$, the construction in @prop:extra-node-reverse-fibre gives a section blowup $\mu:\widehat{\mathcal S}\to\mathcal Z$ with no exceptional vertical surface. In more detail, $2K_{\mathcal Z/T}$ is principal by the relation $2K\sim0$ on the generic contracted Coble surface and the single principal vertical fibre; Hacking's equation (2.1) and the paragraph following Remark 2.1 force the completed germ to be the product of the Wahl germ with the trait. Its section blowup yields the minimal quarter extraction on each fibre, with horizontal exceptional $(-4)$-curve $\mathcal C$, and any further special Du Val points remain ordinary Du Val points. As usual
$$K_{\widehat{\mathcal S}/T}=\mu^*K_{\mathcal Z/T}-\tfrac12\mathcal C,
\qquad \mathcal W'=\mu^*\bar{\mathcal W}-\tfrac12\mathcal C.$$

After a further finite extension, Artin's *Algebraic construction of Brieskorn's resolutions*, Theorem 2, applies to the remaining rational double points, in the exact application recorded in Liedtke--Matsumoto, Proposition 3.1. Its simultaneous resolution may be a regular proper algebraic space; no projectivity or minimality of its total space is required. Let $S_0$ be its special fibre, an ordinary projective but not necessarily minimal resolution of $X_0$, with map $S:S_0\to Z_0$ induced by the family. The generic integral class $h$ from $W\sim K_S+2h$ extends to a Cartier divisor $\mathcal H$ on the regular total space. On the generic fibre $S^*\bar{\mathcal W}\sim2\mathcal H$. Extending an integral multiple of this relation to the total function field and removing the vertical contribution, which is a multiple of the principal pulled-back point on $T$, yields
$$2H_S\sim_{\mathbf Q}S^*\bar W_0.$$
The intersection numbers are constant in the family, so $H_S^2=2$.

For the amplification calculation below, choose independently the ordinary minimal projective resolution $P_0$ of $X_0$. There is a natural blow-down $r:S_0\to P_0$, not a pullback in the other direction. Define $H_0:=r_*H_S$ only as a numerical class; no descent of a line bundle is asserted. Equivalently, for every $\mathbf Q$-Cartier class $A$ on $P_0$, set $H_0.A=H_S.r^*A$, an integer. Under $\lambda_S=\lambda_0\circ r$, where $\lambda_0:P_0\to Z_0$ is the canonical map, the projection formula gives
$$2r_*H_S=r_*r^*(\lambda_0^*\bar W_0)\sim_{\rm num}\lambda_0^*\bar W_0.$$
Hence $2H_0=\lambda_0^*\bar W_0$ numerically, inside $\operatorname{Pic}(P_0)\otimes\mathbf Q$, rather than by division in that group. The integral degree $2$ and nefness are inherited, and the null curves of $H_0$ are precisely $C$ and every remaining ADE exceptional curve: every other curve has positive integral degree. The global second-canonical relation gives $K_{Z_0}\sim_{\mathbf Q}0$, hence on this minimal resolution $K_{P_0}=-C/2$ by the Wahl discrepancy and crepancy along the ADE curves. This last relation is not transferred from Artin's special surface.

**Nefness, ADE-nullity, and descent.** Put $D=2H_0-C/2$, so $D^2=7$, $D.C=2$, $D.H_0=4$. Here $C$ is not a null curve of $D$, while every remaining ADE curve $E$ is null: $D.E=0$. Directly, $D$ is not claimed to be ample or positive on all curves of $P_0$. Therefore treat $C$ and every such ADE curve separately: $D.C=2$ and $D.E=0$.

For any other irreducible curve $N$, $H_0.N\ge1$ is integral and $C.N\ge0$. If $N^2<0$, adjunction gives
$$N^2-\tfrac12C.N=2p_a(N)-2\ge-2,$$
so $C.N/2\le1$, and hence
$$D.N=2H_0.N-C.N/2\ge1.$$
If $N^2\ge0$, put $p=H_0.N\ge1$ and $q=C.N\ge0$. The intersection projection of $N$ onto the span of $H_0$ and $C$ is
$$N_{\rm sp}=\frac{p}{2}H_0-\frac{q}{4}C,\qquad
N^2\le N_{\rm sp}^2=\frac{p^2}{2}-\frac{q^2}{4},$$
where the inequality comes from negative definiteness of the complementary numerical subspace. If $D.N=2p-q/2\le0$ then $q\ge4p$ and so
$$N^2\le N_{\rm sp}^2\le\frac{p^2}{2}-4p^2=-\frac{7p^2}{2}<0,$$
a contradiction. Hence $D.N>0$. This handles the negative-intersection case as well as the zero case without switching to a different polarization.

Thus $D$ is big and nef on $P_0$, with null locus exactly the remaining ADE curves. It descends numerically to a $\mathbf Q$-Cartier class on $X_0$ of square $7>0$ and positive degree on every curve there. Nakai--Moishezon on the Du Val surface therefore makes $W_0'$ ample. Arithmetic in the ordinary minimal resolution was used for the sign checks; no claim of ampleness on $P_0$ itself is being made.

**Actual stable families and normalized graph fibres.** On each fibre of $\widehat{\mathcal S}$,
$$K+\tfrac12C+\varepsilon W'=\varepsilon W',$$
is ample by the numerical descent above. Equivalently, the increased-coefficient log class is $\mu^*(K_Z+\varepsilon\bar W)$, relatively nef and big with special null locus exactly $C$. Extracting and subtracting the effective part gives log canonicity by decreasing an effective boundary, and the actual normal projective flat family has reduced geometrically connected fibres. The common-regular-log-resolution comparison of @thm:coble-two-pair-arcwise-models identifies its section ring with the actual stable reduction, including its boundary, rather than inferring a family from its special surface.

For arbitrary coefficient-changing base change, use a sufficiently divisible sufficiently high Veronese. Ample Serre vanishing on generic and special fibres, flatness of their Cartier multiples, and Stacks Project, Lemma 36.30.4 [@stacks-0B91], give locally free direct images and arbitrary base change in every positive degree of that Veronese; degree zero follows from the reduced connected projective fibres. Flat graded pieces give flat relative Proj commuting with base change. No claim about all reflexive pluricanonical powers is needed. Every closed normalized graph point above $z$ is realized by a trait of this construction after finite base change. Its opposite unnormalized class is consequently $(X_0,C/2+\varepsilon W_0')$, a single class. The possible normalized first coordinates lie in a finite normalization fibre over that class, hence $\pi_1^{-1}(z)$ is finite without unibranching.

Now start from a resolved stable family over generic $U$ with closed pair $(X_0,C/2+\varepsilon W_0')$. The increased class $K+(1+\varepsilon)C/2+\varepsilon\mathcal W'$ is $\mathbf Q$-Cartier and, on both fibres, is the pullback of the ample contracted log class. The discrepancy-and-common-resolution argument identifies the actual contracted stable reduction, with closed pair $(Z_0,\varepsilon\bar W_0)$, and the same high-Veronese argument proves arbitrary base change. Thus every closed graph point over $y$ has the unique unnormalized contracted class above, so $\pi_0^{-1}(y)$ also lies in a finite normalization fibre. Neither projection's opposite normalized coordinate is asserted unique, and no Type II/III comparison follows.
:::
