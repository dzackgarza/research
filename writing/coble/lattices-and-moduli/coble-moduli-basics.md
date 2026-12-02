# Moduli

::: {.proposition #prop:coble-from-nodal-enriques-cover title="The resolved quotient of the specified nodal Enriques cover"}

Work over $\CC$. Suppose a degeneration of the K3 cover of an Enriques surface has a normal central K3 surface with exactly one $A_1$ point, and its involution is regular, nonsymplectic and free away from that point. Require the local quotient action of @prop:coble-quarter-singularity; thus the quotient $Z$ has exactly one $\frac14(1,1)$ point and is otherwise smooth. If $\mu:S\to Z$ is its minimal resolution and $C$ its exceptional curve, then $S$ is a smooth rational surface with
$$
C\simeq\PP^1,\quad C^2=-4,\quad
\mathcal O_S(C)\simeq\omega_S^{-2},\quad
|-K_S|=\varnothing,\quad |-2K_S|=\{C\}.
$$
It is a one-boundary Coble surface in the specified wider sense. A presentation as the blow-up of ten distinct nodes of a plane sextic requires the additional classical-locus condition; the local singularity does not prove that condition (@thm:coble-classical-substack-is-open-dense-and-proper).
:::

::: {.proof}
The local quotient has the single $(-4)$ exceptional curve by @prop:coble-quarter-singularity. Its canonical index is two. The nonsymplectic quotient has $2K_Z\sim0$, and its discrepancy formula is
$K_S=\mu^*K_Z-\tfrac12C$; consequently $2K_S+C\sim0$.
The K3 central surface has $H^1(\mathcal O)=0$, and the trace splitting for the finite quotient gives $H^1(Z,\mathcal O_Z)=0$. The quotient singularity is rational, so $H^1(S,\mathcal O_S)=0$. Since $2K_S\sim-C$ and $C\ne0$ is effective, $K_S$ has negative intersection with an ample class and no positive multiple has a section. The classification of smooth projective surfaces of Kodaira dimension $-\infty$ with irregularity zero gives that $S$ is rational [@Bea96, Chapter III].

Any effective divisor linearly equivalent to $C$ must contain $C$, since its intersection with $C$ is $-4$; the residual effective divisor is linearly trivial and hence zero. Thus $|-2K_S|=\{C\}$. If $-K_S$ were effective, doubling it would give the reduced divisor $C$, which is impossible. The classical plane presentation is a separate global condition.
:::

::: {.proposition #prop:coble-k3-cover-degenerates-enriques-cover title="The canonical K3 cover and its role in an Enriques specialization"}

Let $S$ be a smooth rational one-boundary Coble surface with smooth $C\in|-2K_S|$. The double cover defined by
$$
X=\operatorname{Spec}_S(\mathcal O_S\oplus\omega_S),
$$
with multiplication $\omega_S^{\otimes2}\to\mathcal O_S$ given by $C$, is a smooth K3 surface branched along the full divisor $C$. In a family one retains the specified relative double-cover algebra and its square-root/descent data; a fibrewise description by an arbitrary reduced sextic is not that datum.

For the specified nodal Enriques specialization in @prop:coble-from-nodal-enriques-cover, this $X$ is the minimal resolution of the central nodal K3 cover. The existence and equivariant extension of a chosen smoothing are separate family statements. In particular, an Enriques involution regular on the nodal model need not extend regularly to every simultaneous resolution or Kulikov model [@AEGS25, Remark 4.11].
:::

::: {.proof}
The double cover is smooth because its branch divisor is smooth. The double-cover canonical formula gives $K_X=\pi^*(K_S-K_S)=0$. Its direct image is $\pi_*\mathcal O_X=\mathcal O_S\oplus\omega_S$, so $H^1(X,\mathcal O_X)=0$ by rationality of $S$ and Serre duality. The branched cover is connected; hence it is K3. Over the complement of $C$ it agrees with the canonical cover of the quotient $Z$ above, and the local resolution of the $A_1\to\frac14(1,1)$ cover identifies its smooth extension with the minimal resolution of the nodal K3 surface (@prop:coble-quarter-singularity). This proves the assertion for that given specialization, without asserting an unspecified smoothing for every object of a broader functor.
:::

::: {.question #conj:coble-degenerations-flower-pot title="Flower-pot models, nodal Enriques specializations, and degenerations of Coble pairs"}


Research: [research#669](https://github.com/dzackgarza/research/issues/669), [research#740](https://github.com/dzackgarza/research/issues/740).

Compare the given nodal Enriques specialization above with the weakly projective flower-pot models of @def:flower-pot-degeneration and [@Mor81, Example 1.6 and Corollary 6.2]. Determine the precise correspondence, including finite base changes, equivariant birational modifications, the resolved pot $S$, attached flowers/stalks, their double curves, and the contraction to $Z$. Prove the necessary and sufficient hypotheses and the converse realization statement for the intended Coble family functor.

Keep this interior Enriques-to-Coble specialization distinct from a Type II or Type III degeneration of the Coble family itself. In the published comparison [@AEGS25, Remark 4.12], Morrison's flower-pot case (i b) is Type I with a klt singularity. It is not the statement that a Type III K3 Kulikov model has a disc as its dual complex. The dual complex of a Type III K3 Kulikov model is a sphere (@def:kulikov-types); the disc and $\mathbb{RP}^2$ in [@AEGS25, Remarks 4.10--4.12] are quotient dual complexes, determined by the specified involution.

For degenerations of the direct Coble pairs, construct and classify the actual equivariant Kulikov models, quotient dlt pot components, stalk assemblies and stable contractions, with their divisors, conductors and gluing. Determine the quotient topology from the actual action, and prove how these models specialize from the Enriques construction. These are the full construction and comparison obligations of research#669 and research#740, also stated in @qst:coble-dlt-models-pot-geometry; a local quarter singularity or a topological quotient alone does not settle them.
:::
