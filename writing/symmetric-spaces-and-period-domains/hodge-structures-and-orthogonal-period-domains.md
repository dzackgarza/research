# Hodge structures and orthogonal period domains {#sec-hsd-hodge-period-domains}

## Hodge structures and Tate twists {#sec-hsd-hodge-structures}

A pure integral Hodge structure of weight $n$ consists of a finite-rank
@{term:def:free-module/free} abelian @{term:def:group/group} $H$ and a decomposition
$$
H_\CC=\bigoplus_{p+q=n}H^{p,q},
\qquad
\overline{H^{p,q}}=H^{q,p}.
$$
Its decreasing Hodge filtration is
$F^pH_\CC=\bigoplus_{r\geq p}H^{r,n-r}$; conversely
$H^{p,q}=F^pH_\CC\cap\overline{F^qH_\CC}$.
The integral classes of type $(p,p)$ in a weight-$2p$ structure are
$H\cap H^{p,p}$; rational Hodge classes lie in
$H_\QQ\cap H^{p,p}$ [@Del71].

The Tate structure $\ZZ(1)$ has weight $-2$ and type $(-1,-1)$.
For $k\in\ZZ$, the [twist]{.other-sense} $H(k)=H\tensor\ZZ(k)$ has weight $n-2k$
and $H(k)^{p,q}=H^{p+k,q+k}$. Thus the first Chern class of a line
bundle on a complex surface is naturally a @{term:def:cells/morphism} into
$H^2(X,\ZZ(1))$, while its untwisted class has type $(1,1)$
[@Del71]. A @{term:def:polarized-integral-vhs/polarization} is a bilinear form satisfying the
Hodge orthogonality and positivity conditions; for a @{term:def:k3-surface/k3-surface},
the cup-product form polarizes the @{term:def:saturation/primitive} weight-two structure
[@Huy16, §1.2].

Two integral Hodge structures are *isogenous* when their rational
Hodge structures are isomorphic. For a @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surface} $X$,
the first Chern class identifies
$\operatorname{NS}(X)=H^2(X,\ZZ)\cap H^{1,1}(X)$, and its
@{term:not:k3-automorphism-data/transcendental-lattice} is
$T(X)=\operatorname{NS}(X)^\perp\subset H^2(X,\ZZ)$.
It is an integral Hodge substructure; after tensoring with $\QQ$,
the @{term:def:polarized-integral-vhs/polarization} [splits]{.other-sense} $H^2(X,\QQ)$ into its algebraic and
transcendental parts. Integral @{term:def:orthogonal-complement/orthogonal} direct-sum splitting need
not hold because the two @{term:def:saturation/primitive-sublattices} can be glued through
their @{term:def:metric-dual/discriminant-groups} (see [@Huy16, §§1.2–1.3]).
For a nonprojective compact complex @{term:def:k3-surface/k3-surface}, the same @{term:def:orthogonal-complement/orthogonal}
definition of $T(X)$ is available, but $\operatorname{NS}(X)$ need not
have @{term:def:definiteness/hyperbolic} @{term:def:signature}. Consequently its @{term:def:orthogonal-complement/orthogonal-complement}
need not be a polarizable, @{term:def:irreducible-closed-subset/irreducible} Hodge structure
[@Huy16, Ch. 3, §2].

The Hodge conjecture asks, for a smooth @{term:def:projective-variety/projective} complex variety
$X$, whether every rational Hodge class of @{term:def:graded-object/degree} $2p$ is a rational
linear combination of codimension-$p$ algebraic cycle classes:
$$
H^{2p}(X,\QQ)\cap H^{p,p}(X)
=\operatorname{span}_{\QQ}
\theset{[Z]\st Z\subset X\text{ has codimension }p}.
$$
The Lefschetz $(1,1)$ theorem proves this for $p=1$. Hence it holds
for every Hodge class on a @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surface}, where the only
@{term:def:numerical-polarization/degrees} are $0$, $2$ and $4$ [@Voi07].

For a compact Kähler manifold $X$ of complex dimension $n$ and a
Kähler class $\ell$, write $L(\alpha)=\ell\smile\alpha$. Hard Lefschetz
states that $L^{n-k}:H^k(X,\mathbb R)\to H^{2n-k}(X,\mathbb R)$ is an
@{term:def:isomorphism-of-objects/isomorphism} for $k\leq n$. With
$P^k=\ker(L^{n-k+1}:H^k\to H^{2n-k+2})$, the @{term:def:saturation/primitive} decomposition is
$$
H^k(X,\mathbb R)=
\bigoplus_{j\geq0}L^jP^{k-2j}.
$$
The summands respect the Hodge decomposition. On a compact Kähler
surface the real cup-product form has @{term:def:signature}
$(2h^{2,0}+1,h^{1,1}-1)$ and its restriction to real $(1,1)$ classes
has @{term:def:signature} $(1,h^{1,1}-1)$. In particular, the @{term:def:orthogonal-complement/orthogonal-complement} of a Kähler class in $H^{1,1}(X,\mathbb R)$ is @{term:def:definiteness/negative-definite} (see [@Voi07; @Huy05, Ch. 3]). The corresponding statement for
the Néron–Severi @{term:def:group/group} is the algebraic Hodge [index]{.other-sense} theorem.

## Orthogonal period domains {#sec-hsd-period-domains}

:::{.definition #def:hsd-period-domain title="The type IV period domain" defines="type IV period domain; omega-l|$\Omega_L$; omega-l-plus|$\Omega_L^+$; omega-l-2|$\Omega_L^-$; period domain; period domains; period; domain; domains; type IV period domains; initial-period|Period"}
Let $L$ be a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} of @{term:def:signature} $(2,n)$, with $n\geq1$. Extend its pairing complex-bilinearly. The @{term:def:hsd-period-domain} of $L$ is

\begin{align*}
\Omega_L&=\{[z]\in\mathbb P(L_{\mathbb C}):(z,z)=0,\ (z,\bar z)>0\}
=\Omega_L^+\sqcup\Omega_L^-.
\end{align*}

The superscripts name the two connected components. Choose one, @{term:def:hsd-period-domain/omega-l-plus}.
:::

:::{.remark #rmk:hsd-oriented-periods title="Oriented positive planes"}
Write $z=x+iy$. The @{term:def:period-map/period} conditions say

\begin{align*}
x^2&=y^2>0,&(x,y)&=0.
\end{align*}

Thus $(x,y)$ is an oriented @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module} of a positive plane. Multiplication by $a+ib\ne0$ changes this @{term:def:based-module} by a matrix of determinant $a^2+b^2>0$. Conversely, an oriented positive plane admits an oriented @{term:def:orthogonal-complement/orthogonal} @{term:def:based-module} of equal [length]{.other-sense}, unique up to rotation and positive rescaling. We obtain

\begin{align*}
\Omega_L&\xrightarrow{\sim}\operatorname{Gr}^{+,\mathrm{or}}_2(L_{\mathbb R}),&
[x+iy]&\longmapsto\langle x,y\rangle,\\
\Omega_L^+&\cong\operatorname{SO}^0(2,n)/(\operatorname{SO}(2)\times\operatorname{SO}(n)).
\end{align*}

Complex conjugation reverses the @{term:def:orientation-classes/orientation} and exchanges the components. The connected @{term:def:group-orbit/stabilizer} contains $\operatorname{SO}(2)\cong\operatorname U(1)$, which supplies the invariant complex structure.
:::

:::{.remark #rmk:hsd-spinor-conventions title="Components and the real spinor norm"}
Use the real spinor @{term:def:spinor-norm/norm} $\theta(r_v)=\operatorname{sign}(v^2)$ for the @{term:def:reflection-in-a-vector/reflection}
$r_v(x)=x-2(x,v)v/(v,v)$. For @{term:def:signature} $(p,q)$, let $\varepsilon_+(g)$ be the character describing whether $g$ @{term:def:group-orbit/preserves} the @{term:def:orientation-classes/orientation} component of [maximal]{.other-sense} positive planes. Then

\begin{align*}
\varepsilon_+(g)&=\det(g)\theta(g).
\end{align*}

Indeed, @{term:def:reflection-in-a-vector/reflection} in a positive vector has $(\det,\theta,\varepsilon_+)=(-1,+1,-1)$, while @{term:def:reflection-in-a-vector/reflection} in a negative vector has $(-1,-1,+1)$. The Cartan–Dieudonné theorem extends the identity to every isometry. Hence

\begin{align*}
\operatorname O^+(p,q)&=\ker(\det\cdot\theta),&
\operatorname{SO}^0(p,q)&=\ker(\det)\cap\ker(\theta)\qquad(p,q>0),\\
\Omega_L^+&\cong\operatorname O^+(2,n)/(\operatorname{SO}(2)\times\operatorname O(n)).
\end{align*}

Some references normalize the spinor @{term:def:spinor-norm/norm} by $\theta'(r_v)=-\operatorname{sign}(v^2)$; then $\theta'=\det\cdot\theta$, and $\operatorname O^+$ is its @{term:def:kernel-cokernel}. With the first convention, the sheet-preserving @{term:def:group/group} in @{term:def:signature} $(1,n)$ satisfies $\theta(g)=\det(g)$.
:::

:::{.construction #cons:hsd-tube-coordinates title="Tube coordinates for the orthogonal domain" defines="tube coordinates; v|$V$; w-z|$w(z)$"}
Choose real @{term:def:isotropic-subspace/isotropic} vectors $e,f$ with $(e,f)=1$, and put $V=\langle e,f\rangle^\perp$, of @{term:def:signature} $(1,n-1)$. In @{term:cons:hsd-tube-coordinates}, @{term:cons:hsd-tube-coordinates/w-z} is given, for $z\in V_{\mathbb C}$, by

\begin{align*}
w(z)&=f+z-\tfrac12(z,z)e.
\end{align*}

Then $(w,w)=0$, $(w,e)=1$, and $(w,\bar w)=2(\operatorname{Im}z,\operatorname{Im}z)$. Every @{term:def:period-map/period} has nonzero pairing with $e$: otherwise its positive real plane would lie in $e^\perp$, whose quotient by $\mathbb Re$ has only one positive direction. Normalize $(w,e)=1$ and solve the isotropy equation to recover the displayed formula. Thus

\begin{align*}
\Omega_L^+&\cong V+iC^+,\qquad
C^+\text{ a component of }\{y\in V:(y,y)>0\}.
\end{align*}

For $n=1$, this is the [ordinary]{.other-sense} upper half-plane. Rational choices of $e,f$ are available when the rational quadratic space contains a @{term:def:hyperbolic-plane}.
:::

:::{.example #ex:hsd-conic-half-plane title="The conic and the upper half-plane"}
Take coordinates $(a,b,c)$ with quadratic form $a^2+2bc$, of @{term:def:signature} $(2,1)$. The preceding construction becomes

\begin{align*}
\mathbb H&\longrightarrow\{[a:b:c]\in\mathbb P^2_{\mathbb C}:a^2+2bc=0\},&
z&\longmapsto[z:-z^2/2:1].
\end{align*}

The @{term:def:ring-with-involution/hermitian} square of this representative is $|z|^2-\operatorname{Re}(z^2)=2(\operatorname{Im}z)^2$. Positivity therefore selects the upper and lower half-planes; choose the component $\operatorname{Im}z>0$. Projection from the @{term:def:isotropic-subspace/isotropic} point $[0:1:0]$ gives the inverse $[a:b:c]\mapsto a/c$. The denominator cannot vanish at a positive @{term:def:period-map/period}: the conic equation would then force $a=0$, leaving that @{term:def:isotropic-subspace/isotropic} point, whose @{term:def:ring-with-involution/hermitian} square is zero.
:::

::: {.definition #def:noether-lefschetz-k3 title="Noether–Lefschetz loci for polarized K3 surfaces" defines="Noether–Lefschetz locus"}

Fix a polarized @{term:def:k3-surface/k3-surface} moduli space with @{term:def:numerical-polarization/polarization} class $h$. A @{term:def:noether-lefschetz-k3} imposes that an additional integral class independent of $h$ become algebraic. Its members have $\rho(X)\geq2$. The inequality $\rho(X)\geq1$ already follows from the presence of $h$.
:::

:::{.remark #rmk:hsd-discriminant-arrangements title="Discriminant arrangements"}
For a @{term:def:lattice/lattice} $L$ of @{term:def:signature} $(2,n)$, put

\begin{align*}
R_{-2}(L)&=\{\delta\in L:(\delta,\delta)=-2\},&
\mathcal H_L&=\bigcup_{\delta\in R_{-2}(L)}\qty{\delta^\perp\cap\Omega_L^+}.
\end{align*}

This is the root hyperplane arrangement, or *discriminant arrangement*. For polarized @{term:def:k3-surface/k3-surfaces} the @{term:def:ample-line-bundle} @{term:def:period-map/periods} form its complement in the appropriate [domain]{.other-sense}; the quasi-polarized @{term:def:period-map/periods} permit these hyperplanes [@GHS13, Thm. 2.9]. In other @{term:def:period-map/period} problems the excluded arrangement depends on the moduli problem and its Torelli theorem.

The @{term:def:lattice-isometries/orthogonal} @{term:def:period-map/period} @{term:def:lattice/lattices} have the following @{term:def:signature/signatures} (see [@GHS13, Proposition 3.2 and §5.1]):

| @{term:def:period-map/initial-period} problem | @{term:def:signature/initial-signature} of the @{term:def:lattice-isometries/orthogonal} @{term:def:period-map/period} @{term:def:lattice/lattice} |
| --- | --- |
| Polarized @{term:def:k3-surface/k3-surfaces} | $(2,19)$ |
| @{term:def:k3-surface/k3-surfaces} polarized by a @{term:def:lattice/lattice} of @{term:def:signature} $(1,r-1)$ | $(2,20-r)$ |
| Polarized abelian surfaces and their Kummer surfaces | $(2,3)$ |
| @{term:def:enriques-surface/enriques-surfaces} | $(2,10)$ |
| Polarized generalized Kummer varieties | $(2,4)$ |
| Polarized O'Grady sixfolds | $(2,5)$ |
| Polarized manifolds of K3$^{[m]}$ type, $m\geq2$ | $(2,20)$ |
| Polarized O'Grady tenfolds | $(2,21)$ |

For lattice-polarized @{term:def:k3-surface/k3-surfaces} the @{term:def:period-map/period} @{term:def:lattice/lattice} is the @{term:def:orthogonal-complement/orthogonal-complement} of the prescribed @{term:def:polarized-integral-vhs/polarization} @{term:def:lattice/lattice} in $\Lambda_{\mathrm{K3}}$. For the @{term:def:irreducible-closed-subset/irreducible} symplectic examples, it is the @{term:def:orthogonal-complement/orthogonal-complement} of a positive @{term:def:polarized-integral-vhs/polarization} class in the Beauville @{term:def:lattice/lattice}. Removing a positive direction explains the @{term:def:signature/signatures} in the table. These [domains]{.other-sense} supply @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotients; the actual moduli @{term:def:codomain-of-a-map/image} and @{term:def:arithmetic-group} still depend on the marking and @{term:def:polarized-integral-vhs/polarization} data. In particular, the abelian and Kummer moduli problems need not have the same @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient [@GHS13, §3.2].

The marked complex K3 @{term:def:hsd-period-domain/period-domain} has complex dimension $20$.
Fixing a @{term:def:saturation/primitive} positive class $h$ of square $2d$ imposes the
single @{term:def:period-map/period} equation $(\omega,h)=0$ and gives a type IV @{term:def:hsd-period-domain/domain} of
dimension $19$. Its @{term:def:ample-line-bundle} open locus modulo the appropriate @{term:def:arithmetic-group} is the quasiprojective moduli space of primitively polarized @{term:def:k3-surface/k3-surfaces} of @{term:def:numerical-polarization/degree} $2d$. Varying over all possible @{term:def:polarized-integral-vhs/polarizations} does
not give one $19$-dimensional moduli space of *all* @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surfaces} (see [@Huy16, Chs. 6--7]).
The moduli stack retains automorphisms of each polarized pair;
its coarse space retains only @{term:def:isomorphism-of-objects/isomorphism} classes. In @{term:def:characteristic-of-field/characteristic}
zero the stack of primitively polarized @{term:def:k3-surface/k3-surfaces} of fixed @{term:def:numerical-polarization/degree} is
Deligne--Mumford and its coarse space is quasiprojective. The @{term:def:hsd-period-domain/period}
quotient describes the coarse space after the @{term:def:ample-line-bundle} root hyperplanes
are removed [@Huy16, Ch. 7; @GHS13, Thm. 2.9].
:::
