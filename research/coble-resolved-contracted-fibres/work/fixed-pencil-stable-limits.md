# The fixed-node pencil: normalized stable limits and a finite graph fibre

## 1. The marked input

Work over $\mathbb C$ and put $Y=\mathbb P^1\times\mathbb P^1$, with affine coordinates $(x,y)$ and
$\tau(x,y)=(-x,-y)$. Let $p=(0,0)$ and choose
$$
F=x^2+xy+y^2+x^2y^2,\qquad
G=1+x^2+2xy+3y^2+x^2y^2,
$$
$$
H=x^4+y^4+x^3y+xy^3+x^2y^2+x^2+xy+2y^2+x^2y^4+3x^4y^2.
$$
Take the proper algebraic pencil over the trait $B=\Spec\mathbb C[[t]]$ given by
$$
f_t=FG+tH.
$$
The exact four-chart computation in `computations/reports/coble_650-fixed-pencil-first-run.txt` and
`computations/reports/coble_650-fixed-pencil-charts-run.txt` verifies that $F$ has only an ordinary node at $p$, $G$ is smooth,
and their intersection is eight transverse nodes in four free $\tau$-orbits. For generic $t\ne0$ the
branch has only the ordinary node at $p$; at $t=0$ it has precisely these nine nodes. The quadratic part at
$p$ is
$$(1+t)x^2+(1+t)xy+(1+2t)y^2,$$ whose discriminant $b^2-4ac$ is $-(1+t)(3+7t)$, so it is an ordinary node away from the
finitely many excluded members. This is the marked algebraic input, not an identification inferred from a
fan or a local singularity label.

Let
$$
\mathcal X^\sharp=\{z^2=f_t\},\qquad
\delta(x,y,z,t)=(x,y,-z,t),\qquad
\iota(x,y,z,t)=(-x,-y,-z,t).
$$
These commuting involutions preserve the branch divisor. The del Pezzo ramification divisor is
$\widehat R=(z=0)$, and the $\iota$-ramification on the fixed-node resolution is the exceptional curve
over $p$. The factor $\iota$ is the Coble involution.

**2. Actual resolution of just the fixed node**

On generic fibres, $\mathcal X^\sharp_t$ has only the $A_1$ node at $p$, fixed by $\iota$. On the closed
fibre there are the eight additional $A_1$ points, exchanged in four free pairs. Resolve only that fixed
point, keeping the other fibre-nodal positions in place.

The global construction is to blow up $p\times B$ in the smooth family $Y\times B$, not to blow up a
smoothing $A_1$ threefold (a different degeneration from this pencil). Write $\pi:\Bl_pY\to Y$. Its two
usual charts are $(x,y)=(u,uv)$ and $(x,y)=(sr,r)$, with $(s,r)=(1/v,uv)$. By the usual transverse
$A_1$ double cover, the base change of $\mathcal X^\sharp$ and its normalization give a proper
projective partial resolution. Unlike an ordinary blowup at a fixed total-space ideal, this
normalization step does not create a central exceptional surface component.

To see that explicitly, present the branch germ as $xy$ and compute in the first chart:
$$z^2=xy=u^2v.$$
Normalized cover coordinates are
$$w=z/u,\qquad w^2=v,\qquad (x,y,z)=(u,uw^2,uw).$$
Likewise, the second chart has coordinates $(r,\xi)$ with
$$\xi=z/r,\qquad \xi^2=s,\qquad (x,y,z)=(\xi^2r,r,r\xi).$$
The charts are planes, and on the overlap $r=uw^2$, $\xi=1/w$, $u=\xi^2r$.
Consequently the exceptional curve is $E_p=\{u=r=0\}$, a $\mathbb P^1$ with coordinate $w/\xi$.
Its normal bundle is $\mathcal O(-2)$: on that curve the normal-coordinate transition is $\xi^2$,
and the A1 canonical class makes its self-intersection $-2$. The pulled-back branch has multiplicity
$2E_{\rm bl}$, whereas its strict transform is what defines the double-cover branches; the normalized
cover has no extra central surface component.

On both charts the lifted involution is
$$\iota(u,w)=(-u,w),\qquad \iota(r,\xi)=(-r,\xi).$$
It fixes $E_p$ pointwise and acts by $-1$ on its normal direction. In particular the fixed-locus body on
the partial resolution is a relative curve, not an exceptional surface contained in the special fibre.
At each of the other eight nodes, $H\ne0$, so the $t$-derivative of
$z^2-FG-tH$ is nonzero and the total threefold is regular. On that threefold,
$t=(z^2-FG)/H$ has $dt=0$ at the node; the morphism to the trait is singular
there. Thus $\mathcal X$ is a regular projective partial resolution whose
closed fibre retains those eight ordinary double points.

Finite invariants commute with base change and preserve normality. Hence $\mathcal S=\mathcal X/\iota$
is flat, projective and normal over the trait. In fact the local quotients are invariants under charts
of pseudo-reflection type along the branch at $p$, and the quotient is étale
near each of the other eight points. Its total space is therefore regular.
Its closed fibre $F_0=\mathcal S_0$ is one normal surface with four $A_1$ points,
coming from four $\iota$-orbits on which $\iota$ is etale. The separately contracted model
$X_0^\sharp/\iota$ has the fixed $1/4(1,1)$ singularity, because on the standard smooth A1 cover the
involution is $i$. It therefore has four $A_1$ points and one $1/4(1,1)$ point. No two-component
$F_0\cup C$ central fibre occurs here.

Write
$$E=E_p,\qquad C=\psi(E),\qquad \psi:\mathcal X\to\mathcal S.$$
The central surface is $F_0$, and $\widetilde S\to F_0$ is the further resolution of its four $A_1$ points
with exceptional curves $D_1,\ldots,D_4$. Since $\psi^*C=2E$, Hurwitz gives
$\psi^*K_{\mathcal S/B}=-E$. Hence on the central model
$$C^2=-4,\qquad K=-C/2,\qquad K+C/2=0.$$
The covering exceptional curves give $D_i^2=-2$, pairwise disjoint from one another and from $C$.

## 3. Marking, log divisors, and essential stability on the central fibres

Write $\mu:\widetilde S\to F_0$ for the resolution in Section 2 and
$\widetilde X_0$ for the minimal resolution of $\mathcal X_0$.
The induced quotient is $\psi_{\rm res}:\widetilde X_0\to\widetilde S$,
and $q:\widetilde X_0\to Y$ is the composite double cover and resolution.
The direct $(1,1)$ class satisfies
$$\psi_{\rm res}^*h=q^*\mathcal O_Y(1,1).$$
Thus $h^2=2$, and precisely $E_p$ and the eight
other resolution curves have zero $h$-degree upstairs. Their quotients give
$$\operatorname{Null}(h)=\{C,D_1,\ldots,D_4\}.$$
Every other curve has positive integral $h$-degree: its image curve on $Y$ has positive bidegree against
the ample class $(1,1)$.

Let $\delta$ be the deck transformation of the degree-two map, and let $W_D$ be the specialization
on $F_0$ of its ramification marking $W$. It is not the ramification of an arbitrary subsidiary double cover.
In the actual K3-over-Coble square, $\delta$ acts by $z\mapsto-z$, while the fixed Coble involution is
$\iota(x,y,z)=(-x,-y,-z)$. On $\mathcal X_0$, the pullback of $W_D$
under $\psi_0:\mathcal X_0\to F_0$ is the specialization of the
$\delta$-fixed ramification curve $\widehat R=(z=0)$.
Let $\widetilde B_F,\widetilde B_G$ be the strict ramification curves
over $F,G$ on $\widetilde X_0$. The complete pullback on $\widetilde S$ is
$$\widehat W=\mu^*W_D=\sum_{i=1}^{4}D_i+
\psi_{\rm res}(\widetilde B_F)+\psi_{\rm res}(\widetilde B_G).$$
At each extra $A_1$ point, the surface equation is $z^2=ab$ and the complete
marking is the Cartier divisor $(z=0)$. Its two strict branches meet the
exceptional $(-2)$-curve once each, at distinct transverse points. In the
normalized chart $z=uw$, the exceptional divisor has multiplicity one in
the pullback, so each $D_i$ occurs once in $\widehat W$. The strict branch classes give
$$\widehat W=K+2h,\qquad \widehat W+C/2=2h,\qquad
\widehat W^2=7,\qquad (2h)^2=8,\qquad \widehat W.C=2.$$
This is the complete flat ramification specialization, not its strict transform alone. At the four $A_1$
points, quotienting a nodal divisor by a free action gives local quotient coordinate axes with weight one;
at the fixed $1/4(1,1)$ point the branch is $\{s=0,t=0\}$. The log-canonical boundary conditions therefore
hold for my fixed rational $0<\varepsilon<\varepsilon'\le1/2$.

For an integral curve $N$ on the smooth $\widetilde S$ with $(K+2h).N=0$, the positive square of the class
forces $N^2<0$, and adjunction reads
$$2h.N=2+N^2-2p_a(N).$$
For $N^2=-1$, the positive integral degree of every non-$h$-null curve makes this impossible. For
$N^2\le-3$, it is negative, impossible. Before applying Nakai--Moishezon, we must check that $W_D$ really is nef, not merely that some
curves have zero degree. The central rational surface makes that a direct calculation fixed to the actual
class $h$. Put $W=K+2h$, and write an irreducible curve with $N^2<0$ as $N=x+mK$, where $m=-K.N$.
Then $x.h=N.h$, $x.K=0$, adjunction gives $1+(N^2-m)/2=p_a(N)\ge0$ (hence $m\le1$), and
$$W.N=2(h.x)-m.$$
If $m\le-1$ this is at least one, from $-m\ge1$ and $h$ nef. If $m=0$ then $N^2=-2$ and $W.N$ is
nonnegative. If $m=1$, then $N^2=-1$, $p_a(N)=0$ and $W.N$ is at least one: the construction gives
$x^2=0$. The case $x=0$ would give $N=K=-C/2$, and hence
$A.N=-A.C/2<0$ for an ample divisor $A$, contradicting the effectiveness of $N$.
Thus $x\ne0$. Since $K^\perp$ is hyperbolic and $h^2>0$, the orthogonal
complement of $h$ in $K^\perp$ is negative definite. Therefore $h.x>0$.
An $N$ with nonnegative square lies in the same positive-cone component as $W$; if it is not
proportional to $W$, write $N=aW+N'$ with $N'.W=0$. Negative definiteness on $W^\perp$ and $N^2\ge0$
force $a>0$, hence $W.N>0$. This proves nefness, not only a numerical list of null curves.

For $N^2=-2$ it forces $p_a(N)=0$ and $h.N=0$. Hence
$$\operatorname{Null}(K+2h)=\{D_1,\ldots,D_4\},\qquad
\operatorname{Null}(2h)=\{C,D_1,\ldots,D_4\}.$$
After contracting the $D_i$, every curve of $F_0$ has positive degree against $W_D$, whose square is $7$;
thus $W_D$ is ample by Nakai--Moishezon (Cartierness at the four nodal $A_1$ points has been checked). The
two log classes are exactly
$$K+C/2+\varepsilon\widehat W=\varepsilon(K+2h),$$
$$K+\frac{1+\varepsilon}{2}C+\varepsilon\widehat W=2\varepsilon h.$$
Their corresponding log volumes are $7\varepsilon^2$ and $8\varepsilon^2$.

On the contracted model $Z_c=X_0^\sharp/\iota$, write $\widehat P=\widehat W+C/2=2h$, whose null set is
exactly the full exceptional configuration. The pullback formulas at the Wahl resolution are
$$\mu_C^*K_{Z_c}=K+C/2,\qquad \mu_C^*\bar W=W_D+C/2.$$
Consequently
$$\mu_C^*(K_{Z_c}+\varepsilon\bar W)
=K+\frac{1+\varepsilon}{2}C+\varepsilon W_D.$$
The contracted log class is ample on $Z_c$ because all five $h$-null curves have been contracted.
Log canonicity follows from the local quotient models and their reduced branch divisors. Therefore the two
closed-fibre pairs
$$F_{\mathrm{res}}=(F_0,C/2+\varepsilon W_D),\qquad
F_{\mathrm{con}}=(Z_c,\varepsilon\bar W)$$
are actually KSBA-stable. These are statements about explicit surfaces and divisors, not about a fan class.

## 4. Arbitrary base change for the two genuine relative Projs

Apply the finite-generation/relative-generation theorem proved in
`research/669-relative-section-rings/checks/claim.md`. Its exact hypotheses are verified here, not merely
asserted on a generic trait.

For the resolved family take $V=\mathcal S$. For the contracted family take $\mathcal Z=\mathcal X^\sharp/\iota$,
with the same $\iota$. The projective double-cover families are flat and Cohen--Macaulay. Their finite
$\mathbf Z/2$-quotients are flat in characteristic zero: invariants are a direct summand of the flat
coordinate algebra, and taking invariants commutes with all base change. Both total spaces are normal, since
finite invariants preserve normality (the resolved case uses the normal partial resolution of Section 2).
All closed fibres are reduced: their branch sections are reduced $q$-divisible
hypersurfaces, and the fixed $A_1$ construction and the other ordinary nodes preserve this reducedness.
They are geometrically connected: the strict branch has precisely the stated nodal intersections, no
projective component of the double cover is discarded on normalization, and a finite quotient of these
connected projective models is itself connected. The invariant projector also gives
$f_*\mathcal O_V=\mathcal O_B$; this is a concrete fibre-cohomology check, not an inference from
normality of the total space.

The marked divisors are effective flat relative $\mathbb Q$-Cartier divisors; sufficiently divisible
Veronese multiples are Cartier. I restrict to $0<\varepsilon<1/2$, which is permitted by
$0<\varepsilon<\varepsilon'\le1/2$. At the fixed $1/4(1,1)$ point, the bare canonical-cover computation
has discrepancy $-1/2$, and the reduced branch gives the ordinary two-coordinate log-terminal threshold:
log canonicity pulls back to a pair of coordinate axes, with $2\varepsilon<1$ for klt. At the other $A_1$
points the finite-cover criterion [@KM98, Proposition 5.20] applies to the reduced nodal marking, with the same threshold.
Thus the actual $(V,\Delta)$ boundary is klt. The coefficient of the special fibre in $(V,\Delta)$ is
zero; no additional vertical divisor is silently added to it.

The prescribed $D=K_{V/B}+\Delta$ is $\mathbb Q$-Cartier, relatively big and relatively nef. Every nearby
non-excluded member has the stated stable-pair data: I use the exclusion finiteness of the nonzero degenerate
values, not merely the numerical stability of the smooth generic case. On the central fibre the direct
curve-cone argument of Section 3 proves the required positivity. It is not a closedness assumption about an
arbitrary modification.

For every sufficiently divisible $r$, put $\mathcal L=\mathcal O_V(2rD)$. Finite surjective pullback
along the stated double cover detects nefness and bigness, and the quotient log-class formulas are exactly
$$\psi^*(K_V+\Delta)=K_{\mathcal X/B}+\varepsilon P,$$
with $\widehat W$ on $\widetilde S$ used for the resolved comparison. On the K3 model, define explicitly
$$P_{\mathrm{res}}=2q^*\mathcal O_Y(1,1)-E,\qquad
P_{\mathrm{con}}=2q^*\mathcal O_Y(1,1).$$
Then $P_{\mathrm{res}}^2=14$, it is $\psi_{\rm res}^*\widehat W$ and has the null curves corresponding to the $D_i$;
$P_{\mathrm{con}}^2=16$ and its null curves are precisely $E$ and the eight other resolution curves.
The corresponding contractions recover $F_0$ and $Z_c$, respectively. No different ramification divisor
is substituted. In particular independence of Veronese indexing preserves the prescribed log canonical rings.

For every $m>0$, by [@Fuj14, Theorems 1.10 and 1.16] in the form used in that cited note,
$$R^i f_*(\mathcal L^{\otimes m})=0\qquad(i>0),$$
$h^0$ commutes with arbitrary base change, the relative Veronese is finitely generated and generated
relative-restriction-free after a further Veronese, and its relative Proj is flat and commutes with all base
changes. Perfectness and cohomology-and-base-change on the Dedekind base give
$$f'_*(\mathcal L')\cong f_*\mathcal L\otimes_B\mathcal O_{B'}.$$
The central normal forms therefore really are the closed fibres of the stable relative Projs,
$$\Proj_B\bigoplus_m f_*\mathcal O_V(mD),$$
and separatedness identifies them with the actual coarse KSBA stable limits of this trait. No $F_0\cup C$
conductor is produced by these models; their normalized components and conductors are the original one
component with empty conductor, not a proposed extra component left uncomputed.

## 5. Intrinsic comparison of the two normalized coarse classes

On $F_{\mathrm{res}}$, $C$ is the unique marked component with coefficient $1/2$, because
$\varepsilon\ne1/2$. It has square $-4$, and $K_{F_0}=-C/2$ and $W_D=K_{F_0}+2h$ determine $h$ from the marked
pair (rationality and Picard torsion-freeness on this explicit model). The intrinsic relative Proj of
$$K_{F_0}+\frac{1+\varepsilon}{2}C+\varepsilon W_D$$
is $\mu_C:F_0\to Z_c$ from Sections 3--4. It leaves the other four $A_1$ points unchanged and creates exactly
the stated $1/4(1,1)$ point. Conversely the unique $1/4(1,1)$ singularity recovers $F_0$ by resolving it, with
$W_D=\mu_C^*\bar W-C/2$. Thus these two normalized coarse-pair classes determine one another.

**6. Family-level proof in both directions**

The completed forward proof uses the increased-weight log class
$$D=K_{\mathcal S/T}+\frac{1+\varepsilon}{2}\mathcal C+\varepsilon\mathcal W,$$
not the empty Proj of negative powers of $\mathcal C$. Fibrewise vanishing and generation [@Fuj14, Theorems 1.10 and 1.16], together with arbitrary base change, give the correct family, and the common-resolution ring comparison identifies it with the actual contracted reduction. `../checks/18-proof.md`, Section 2, gives the exact argument. The old assertion of normal degree $+4$ and the negative-power Proj in this working draft are therefore discarded, not retained as an alternate construction.

`../checks/18-proof.md`, Section 3, supplies the previously missing reverse normalized family. On every generic-$U$ contracted stable trait, $2K_{\mathcal Z/T}$ is Cartier because the special fibre is integral; persistence of the generic quarter germ forces the completed Q-Gorenstein deformation to be a product Wahl germ [@Hac13, arXiv:1107.2644v1, (2.1) and the paragraph following Remark 2.1], and its section blowup gives the simultaneous extraction. The generic intersection equation $0=2-4a$ determines the exceptional coefficient $a=1/2$ on the total space. Restricting the resulting Cartier identity recovers the closed marking $W_D$. After identifying stability and coefficient-changing section rings, the closed resolved pair is precisely $F_{\rm res}$.

Both normalized graph fibres over the two explicit endpoints are finite. Only the opposite *unnormalized* coarse classes are identified; finite normalization preimages and a closed-C-point argument suffice. No unibranching or endpoint-to-endpoint neighbourhood comparison is asserted. See Section 4 of that proof and the independent review `../checks/20-model.md`.

## 7. Scope and the disposition of the earlier conductor assertion

This specimen gives a genuine normalized stable-limit input, explicit component/log-dualizing calculations,
and finite normalized graph fibres over both endpoints. The proposed unavoidable $F_0\cup C$ decomposition is false for the actual
fixed-node pencil used here: Section 2 constructs a different, explicit normal central quotient, Section 3
proves stability, and Section 4 proves its relative-Proj base change. It is therefore withdrawn as a model of
this specimen. The alternative smoothing of a single ordinary node, which can introduce a further exceptional
component, is a different family and cannot be substituted for the fixed-node pencil without a separate
flat-family computation.

No full #650 comparison, Type II/III period realization, or isomorphism of normalized graph projections is
claimed. The proved input is an actual extra-node stratum and its two finite endpoint fibres, not completion of A7.
