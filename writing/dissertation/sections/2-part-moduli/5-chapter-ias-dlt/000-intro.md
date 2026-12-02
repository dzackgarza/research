## Integral Affine Geometry and Comparing Compactifications {#sec:chapter-5}

This chapter uses the Kulikov, integral-affine, and stable-pair constructions in [@AE23, §§3–4; @AE22, §§6–9; @AEGS25, §4]. The relevant literature and version-specific theorem numbering are recorded in the [backward literature tree](#sec-coble-annotated-bibliography). The construction requires both the combinatorial data and the periods and line bundles described below.

### Kulikov surfaces and their affine structures

After finite base change, a projective degeneration of complex K3 surfaces has a Kulikov model. Its central fibre is smooth in Type I, a chain with rational ends and elliptic ruled intermediate components in Type II, and a union of rational surfaces with dual complex a triangulated sphere in Type III. On each component the double locus is anticanonical. The Type II dual complex is an interval, not a sphere [@AE23, Theorem 3.2 and Proposition 3.3]. For Enriques degenerations these statements apply to the K3 cover; the quotient model has to be constructed separately.

For a Type III component pair $(V,D)$ with a nodal rational anticanonical cycle of $r$ components, its **charge** is
$$
Q(V,D)=\chi_{\mathrm{top}}(V\setminus D)=12-D^2-r.
$$
Equivalently, for $r\ge2$ it is $12+\sum_j(-3-D_j^2)$, and for an irreducible nodal boundary it is $11-D^2$. Here $D^2=K_V^2$, $\chi_{\mathrm{top}}(V)=12-K_V^2$, and $\chi_{\mathrm{top}}(D)=r$, giving the displayed formula. A corner blowup at a node preserves the charge; an internal blowup at a smooth point **of $D$** increases it by one. The resulting anticanonical boundary is respectively the reduced total transform and the strict transform. In Type III, charge zero characterizes toric pairs, and the component charges sum to $24$ [@AE23, Definition 3.7, Proposition 3.8 and Definition 3.9; @AE22, Definitions 6.2–6.4].

The integral-affine sphere consists of an oriented integral-affine atlas away from its singularities, with transition functions in $\mathrm{SL}_2(\ZZ)\ltimes\RR^2$, and local pseudofan data specifying the corner-blowup-equivalence class of each anticanonical pair. The unit lattice triangles encode the triple points. A shear matrix alone does not specify all the local data at a collision. The precise definitions used here are @def:singular_ias and @def:integral-affine-divisor; the latter retains the component line bundles as well as the weighted graph [@AE22, Definitions 6.11–6.14 and Construction 6.15; @ABE22, Definitions 5.17–5.21].

The condition of $d$-semistability is imposed on the **glued normal-crossing surface** $X_0$, as the isomorphism $\mathcal Ext^1(\Omega_{X_0},\OO_{X_0})\simeq\OO_{\operatorname{Sing}X_0}$. For a Kulikov surface satisfying the component, double-curve and dual-complex conditions of [@AE23, Definition 3.4], it is equivalent to smoothability to a K3 surface [@AE23, Theorem 3.5]. Thus an affine sphere is first realized by component pairs and gluing maps; it is not itself a scheme to which this Ext condition can be applied.

### Symington surgery, periods and the monodromy invariant

A Symington polytope is constructed from an actual anticanonical pair, a toric model and a big and nef line bundle. The coefficients of exceptional curves give the sizes of the surgery triangles, whose remaining sides are identified by integral shears. The toric model must admit the required nonintersecting triangles. This is the construction of [@Sym03, §6; @AE22, Construction 6.16], used with its existence input and the nodal-slide and collision operations of [@AE22, §§6E and 8G]. See @def:symington_polytope for the data and maps.

In the mirror construction, the equality $\lambda=L$ is an identification with a **mirror** line bundle under a specified lattice isometry. It is not an identification of the original family's polarization with its monodromy invariant. Likewise, $\ell_i=(\lambda,\alpha_i)$ are intersection coordinates; the polygon and its surgery data come from the chosen mirror pair and toric model, not from treating these coordinates as unspecified barycentric coefficients [@AE22, Theorems 7.4 and 8.3].

Write $N=\log T$ for the monodromy logarithm. In Type III, for a primitive isotropic vanishing cycle $\delta$ and a lift of $\lambda\in\delta^\perp/\ZZ\delta$, the convention
$$
N(x)=(x,\delta)\lambda-(x,\lambda)\delta
$$
gives $N^2(x)=-\lambda^2(x,\delta)\delta$ and $N^3=0$. Consequently
$$
T(x)=x+(x,\delta)\lambda-(x,\lambda)\delta
-\tfrac12\lambda^2(x,\delta)\delta.
$$
The last term is required: $T=\exp(N)=1+N+N^2/2$. The monodromy invariant and its integral-affine interpretation are described in [@AE23, §3C; @AET23, Theorem 2.43] and @sec-ias-monodromy-volume. Its square counts normalized affine area, equivalently triple points in the chosen model; it is distinct from the total singularity charge $24$.

Even after fixing the triangulated affine sphere and the component deformation types, gluing periods remain. In the Type III construction they vary in $\operatorname{Hom}(\Lambda,\CC^*)$, subject to the appropriate period and polarization conditions [@AE22, §6A and Construction 6.15]. Hence $\lambda$ does not determine the individual surface, its gluing maps, or its stable-pair isomorphism class. The lattice $\Lambda$ of the glued surface, the full K3 lattice, the cusp quotient and each component's Picard group have different definitions; any use of one to identify a class in another requires the specified specialization or mirror map.

### The equivariant realization and stable-pair theorem

Theorem 8.3 of [@AE22] starts with a mirror move $S\rightsquigarrow T\simeq\widehat S$, an ample mirror line bundle, its quotient's Symington polytope $P$, the prescribed gluing $B=P\cup P^{\mathrm{op}}$, and an involution-invariant unit triangulation containing the equator. It produces a Type III Kulikov surface with involution and, after the required choice of period, an equivariant smoothing with monodromy invariant $\lambda$. The anticanonical periods are part of the proof; symmetry of the diagram alone is not its hypothesis. Boundary faces, collisions and Type II models use the additional constructions of [@AE22, §§8D–8H].

A **recognizable** divisor is a canonical generic polarizing divisor whose limit on each quasipolarized Kulikov surface is independent of the chosen smoothing, up to the action of $\Aut^0(X_0)$, with the exact quantifiers of [@AE23, Definition 6.2]. For the fixed component of genus at least two of a nonsymplectic automorphism, use [@AEH24, Theorem 3.24]; the whole fixed locus need not be big and nef. Divisor models and their stable contractions are defined in [@AE22, Definitions 6.7–6.9]. Recognizability gives constancy of the **slc combinatorial type** for fixed projective monodromy invariant and a semitoroidal normalization of the stable-pair compactification [@AE23, Corollary 8.13 and Theorems 9.1–9.3]. It does not assert constancy of all moduli or gluing parameters.

For degree-two Enriques surfaces, [@AEGS25, Theorems 4.4 and 4.6, Proposition 4.8 and Corollary 4.9] constructs the two commuting involutions, the equivariant divisor models and the dlt quotient. The quotient affine surface may be a disk or $\RP^2$; generic freeness of the Enriques involution does not imply freeness on every central affine sphere. A regular involution of a total family restricts regularly to an invariant central fibre. The birational models discussed in [@AEGS25, Remark 4.11] must be distinguished from such a regular action.

The Coble construction must supply the corresponding decorated affine models, equivariant triangulations, algebraic involutions, component periods, dlt quotients, and stable contractions on its actual moduli problem. These are the precise goals of research#785, #655, #669 and #740, and of @qst:coble-monodromy-stable-models. The published Enriques and K3 constructions provide the inputs and method; each Coble realization and its compatibility with the chosen divisor remains to be established in those statements.
