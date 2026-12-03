### Defining $\fentwo$ and $\cpt{\fentwo}$ {#section-7-1}

The notation $\fentwo$ in the period and compactification theorems denotes a **coarse moduli space**. We write $\mathscr E_2$ for the intrinsic family stack and use a separate symbol for the stable-pair stack. The distinction is necessary for the tautological families and their inertia in @prop:existence-uniqueness-universal-family.

::: {.definition #def:fent title="Degree-two numerical Enriques data"}
For a smooth complex Enriques surface $Z$, a degree-two numerical polarization is an ample class $h\in\Pic(Z)/\langle K_Z\rangle$ with $h^2=2$. It is not a choice between the two Picard lifts $L$ and $L\otimes\omega_Z$. The same definition applies to an Enriques surface with Du Val singularities, meaning a normal surface whose minimal resolution is Enriques, using a Cartier class on the contracted surface.

Over a complex scheme $S$, the intrinsic stack $\mathscr E_2$ has objects proper flat families $p:\mathcal Z\to S$ of such Du Val Enriques surfaces, such that $p$ is Gorenstein and $\omega_{\mathcal Z/S}^{\otimes2}\simeq\OO_{\mathcal Z}$ locally on $S$, together with a section
$$h\in\left(\operatorname{Pic}_{\mathcal Z/S}/\langle[\omega_{\mathcal Z/S}]\rangle\right)(S)$$
of the fppf sheaf quotient. Locally for the fppf topology this class is represented by a relatively ample line bundle $L$ with fibre square two. Isomorphisms are $S$-isomorphisms of surfaces carrying one relative class to the other; a scalar isomorphism of a chosen line-bundle representative is not additional inertia of this stack. The relative dualizing line bundle and its powers commute with arbitrary base change by the Gorenstein hypothesis; no chosen trivialization is included in the datum. The smooth family stack is the open substack $\mathscr E_2^{\mathrm{sm}}$.

The coarse period problem $\fentwo$ includes the ample Du Val models, as in [@AEGS25, Introduction and §2.2]; the smooth locus is a specified open subset. Pullback to the minimal resolution gives a big and nef class, with zero intersection on the exceptional curves. Thus allowing a smooth quasipolarized resolution is a different presentation from calling that class ample on the resolution.
:::

On a geometric fibre, $M=L^{\otimes2}$ is independent of the Picard lift since $\omega_Z^{\otimes2}\simeq\OO_Z$. It has square eight. The complete linear system $|M|$ gives the double cover $\rho:Z\to W$ of a quartic del Pezzo surface used in [@AEGS25, Introduction and §2.1], and its ramification divisor satisfies $\OO_Z(R_Z)=M$. The K3 cover $\psi:X\to Z$ is instead étale on the smooth Enriques locus; its branch divisor is empty. The relevant polarizing divisor is therefore $R_Z$ for $\rho$, with $R=\psi^*R_Z$ on the K3 cover. It is a specific effective divisor, not an arbitrary member of the numerical class $2h$.

::: {.definition #def:cpt-fent title="The ramification-pair closure and its stack"}
Fix the sufficiently small rational coefficient $\varepsilon>0$ of [@AEGS25, §2.4]. In the marked KSBA stack of @def:moduli-functor with dimension two, coefficient vector $(\varepsilon)$, and volume $8\varepsilon^2$, consider the geometric pairs $(Z,\varepsilon R_Z)$ from the preceding construction. Let $\mathfrak M_{\mathrm{En}}^{\mathrm{KSBA}}$ be their reduced closed stack closure. This specifies its scheme structure: a family over a nonreduced base must factor through this closed substack, not merely have geometric fibres in the underlying point set.

The reduced coarse closure of these pairs is $\cpt{\fentwo}$, the compactification of [@AEGS25, Def. 2.10]. Its normalization is denoted $(\cpt{\fentwo})^\nu$. A retained K3 cover, its two involutions, a simultaneous resolution, and a choice of Picard lift define further stacks and comparison maps; they are not incorporated silently into this definition.
:::

::: {.theorem #thm:basic-fent title="Properness, stable limits, and the separate normalization"}
The ramification-pair closure $\mathfrak M_{\mathrm{En}}^{\mathrm{KSBA}}$ is proper and Deligne--Mumford, and its coarse space is projective. A stable pair family in its interior admits stable reduction after finite base change. A specified generic isomorphism between two resulting stable families extends uniquely. Normality of the coarse closure is not part of this assertion: the semitoroidal identification in the main theorem concerns its normalization.
:::

::: {.proof}
The ambient fixed-data stack is proper and Deligne--Mumford with projective coarse space by @thm:moduli-properness. A reduced closed substack inherits properness and the Deligne--Mumford property, and its coarse space is the corresponding closed reduced subspace of the ambient coarse space (finite inertia is tame over $\CC$). Hence that coarse space is projective. Stable reduction in the ambient stack gives an extension after finite base change. Because the generic point lies in the closed substack and the trait is integral, the extension factors through its reduced closure. Separatedness gives uniqueness of the extension of the specified isomorphism. This does not remove automorphisms of an object and does not imply a universal surface family on the coarse space. The normalization comparison is the distinct theorem [@AEGS25, Thm. 5.9].
:::

The family comparison with the normalized stack retaining both involutions is formulated in @qst:enriques-nl-classifying-descent. In particular, extending an automorphism on that stack, producing its finite quotient, proving that the quotient satisfies the KSBA base-change conditions, and identifying the induced coarse classifying morphism are separate assertions. The actual coarse compactification theorem and the explicit dlt/half-divisor models remain established inputs; neither follows merely from naming a fibrewise moduli problem.
