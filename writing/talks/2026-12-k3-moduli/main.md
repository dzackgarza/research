---
title: "K3 moduli: families, periods, and canonical divisors"
author:
  - name: D. Zack Garza
date: December 2026
lang: en
link-citations: true
colorlinks: true
---

# Families, classifying objects, and Hodge data

## The Grothendieck construction

Let $F:\mathcal C\to\mathcal D$ be a functor of $\infty$-categories and let $y\in\mathcal D$.
Define

\begin{align*}
\int_{\mathcal C}^{y}F
&:=\mathcal C\times_{\mathcal D}\mathcal D_{y/}
\longrightarrow\mathcal C,
\\
(c,p:y\to F(c))&\longmapsto c.
\end{align*}

This is the left fibration classifying $\operatorname{Map}_{\mathcal D}(y,F(-))$; in particular,

\begin{align*}
\left(\int_{\mathcal C}^{y}F\right)_c
&\simeq\operatorname{Map}_{\mathcal D}(y,F(c)).
\end{align*}

For $\mathcal D=\operatorname{Cat}_{\infty}$ and $y=*$, the fibre is $F(c)^\simeq$.
Here $(-)^\simeq:\operatorname{Cat}_{\infty}\to\operatorname{Grpd}_{\infty}$ is the core functor. [@Lur18c, Definition 5.6.2.1 and Example 5.6.2.9]

For $F:\mathcal C^{\mathrm{op}}\to\operatorname{Grpd}_{\infty}$, write $BF\to\mathcal C$ for its Grothendieck construction as a right fibration.
Under

\begin{align*}
\operatorname{RFib}(\mathcal C)
&\simeq\mathcal P(\mathcal C)
:=\operatorname{Fun}(\mathcal C^{\mathrm{op}},\operatorname{Grpd}_{\infty}),
\end{align*}

the right fibration $\mathcal C_{/T}\to\mathcal C$ represents $h_T=\operatorname{Map}_{\mathcal C}(-,T)$.
Yoneda gives

\begin{align*}
\operatorname{Map}_{\operatorname{RFib}(\mathcal C)}
(\mathcal C_{/T},BF)
&\simeq\operatorname{Map}_{\mathcal P(\mathcal C)}(h_T,F)
\simeq F(T).
\end{align*}

We also use $BF$ for the corresponding presheaf, and write $\operatorname{Map}(T,BF)$ for this mapping space. [@Lur18c, §7.4.2 and Proposition 8.3.1.3]

## Family functors and the universal family

Let $\mathcal V$ be a class of geometric fibres invariant under isomorphism and extension of algebraically closed fields.
On derived schemes over $\ZZ$, set

\begin{align*}
F_{\mathcal V}(T)
&=
\left\{
X\to T\text{ a separated, flat, finitely presented derived algebraic space}:
X_{\bar t}\in\mathcal V\ \forall\bar t
\right\}^{\simeq},
\\
F_{\mathcal V}^{\mathrm{prop}}(T)
&=
\left\{X/T\in F_{\mathcal V}(T):X\to T\text{ proper}\right\}^{\simeq}.
\end{align*}

Derived base change defines these functors on $\mathrm{dSch}_{\ZZ}^{\mathrm{op}}$.
For an fppf cover $U\to T$, they satisfy

\begin{align*}
F_{\mathcal V}(T)
&\simeq\varprojlim_{[n]\in\Delta}
F_{\mathcal V}(U^{\times_T(n+1)}),
\end{align*}

and likewise for $F_{\mathcal V}^{\mathrm{prop}}$.
Cartesian descent glues the family in the derived fppf stack category; geometricity is local, and the descended object is a derived algebraic space. [@TV06, Propositions 1.3.3.4 and 1.3.5.1; @Toe10, §1.2 and Theorem 2.1; @stacks-0ADV, Lemma 80.11.3]
Flatness and finite presentation descend, as do separatedness and properness. [@TV06, Proposition 2.2.2.4 and Corollary 1.3.7.8; @stacks-041V; @stacks-0421; @stacks-0422]
Invariance under algebraically closed field extension descends the geometric-fibre condition.

For either family functor $F$, put $\mathcal M=BF$ and define

\begin{align*}
\mathcal E(T)
&=\int_{x\in F(T)}\operatorname{Map}_{/T}(T,X_x),
&
\pi:\mathcal E&\longrightarrow\mathcal M.
\end{align*}

If $p:T\to\mathcal M$ classifies $X_p\to T$, then

\begin{align*}
X_p&\simeq T\times_{\mathcal M}\mathcal E.
\end{align*}

Indeed, for $u:S\to T$, a point of the right side over $u$ is a section of $X_p\times_TS\to S$, hence a map $S\to X_p$ over $T$.
Yoneda gives the Cartesian square

\begin{center}
\input{figures/universal-family.tikz}
\end{center}

For a fixed oriented smooth K3 manifold $M$, the analytic family functor is

\begin{align*}
F_{K3}^{\mathrm{an}}(T)
&=\left\{
X\to T\text{ smooth proper holomorphic}:
X_t\text{ a K3 surface diffeomorphic to }M
\right\}^{\simeq}.
\end{align*}

Write $\mathcal F_{\mathcal V}=BF_{\mathcal V}$ for the classifying stack of a family functor.
Over $\CC$, $F_{K3}^{\mathrm{alg}}$ is the proper algebraic family functor with K3 geometric fibres.

## Torsors and quotient stacks

For a sheaf of groups $G$ on the chosen site, let

\begin{align*}
F_G(T)&=\{G\text{-torsors on }T\}^{\simeq},
&
BF_G&=\operatorname{Bun}_G=BG.
\end{align*}

If $G$ acts on $Y$, its quotient stack satisfies

\begin{align*}
[Y/G](T)
&=
\{P\to T\text{ a }G\text{-torsor},\
P\to Y\text{ a }G\text{-equivariant map}\}^{\simeq}.
\end{align*}

Trivializations of $P$ give local maps to $Y$ whose transition functions are the action-groupoid descent data. [@stacks-036Z; @stacks-044Q]

If markings of every family form a $G$-torsor, descent along that torsor gives

\begin{align*}
\mathcal M&\simeq[\mathcal M^{\mathrm{mark}}/G].
\end{align*}

## Genus-one curves and elliptic curves

For the oriented torus $\Sigma_1$, set

\begin{align*}
F_{\Sigma_1}^{\mathrm{an}}(T)
&=\{X\to T\text{ smooth proper holomorphic}:
X_t\text{ a connected genus-one curve}\}^{\simeq},
&
\mathcal M_1^{\mathrm{an}}&=BF_{\Sigma_1}^{\mathrm{an}}.
\end{align*}

Adding a section gives

\begin{align*}
\mathcal M_{1,1}^{\mathrm{an}}(T)
&=\int_{X\in F_{\Sigma_1}^{\mathrm{an}}(T)}
\operatorname{Map}_{/T}(T,X).
\end{align*}

The forgetful morphism $\mathcal M_{1,1}^{\mathrm{an}}\to\mathcal M_1^{\mathrm{an}}$ is the universal genus-one curve; its pullback along the classifying map of $X/T$ is $X/T$.

Complex uniformization gives

\begin{align*}
E_\tau&=\CC/(\ZZ+\tau\ZZ),
&
\tau&\in\mathfrak H=\{\operatorname{Im}\tau>0\}.
\end{align*}

For $\gamma=\begin{psmallmatrix}a&b\\c&d\end{psmallmatrix}\in\operatorname{SL}_2(\ZZ)$, the change of oriented lattice basis acts by

\begin{align*}
(z,\tau)&\longmapsto
\left(\frac{z}{c\tau+d},\frac{a\tau+b}{c\tau+d}\right).
\end{align*}

An origin-preserving isomorphism of complex tori lifts to a complex linear map between their lattices.
Consequently

\begin{align*}
\mathcal M_{1,1}^{\mathrm{an}}
&\simeq[\mathfrak H/\operatorname{SL}_2(\ZZ)].
\end{align*}

In families, a local marking of $R^1f_*\ZZ$ and integration of a relative holomorphic one-form give the map to $\mathfrak H$; integration from the section identifies the family with the pullback of $E_\tau$. [@Sil09, Chapter VI, §5]

Let $\mathcal E_{1,1}\to\mathcal M_{1,1}^{\mathrm{an}}$ be the universal elliptic curve.
The Jacobian morphism is

\begin{align*}
J:\mathcal M_1^{\mathrm{an}}
&\simeq B_{\mathcal M_{1,1}^{\mathrm{an}}}\mathcal E_{1,1}
\longrightarrow\mathcal M_{1,1}^{\mathrm{an}},
&
X/T&\longmapsto\operatorname{Pic}^0_{X/T}.
\end{align*}

A genus-one family is a torsor under its relative Jacobian: local sections identify it with that elliptic family, and changing the section acts by translation. [@Tae15, §2, Lemma 4, Proposition 1, and Theorem 4(3)–(4)]
For an individual curve, choosing an origin gives

\begin{align*}
\operatorname{Aut}(E)&\simeq E\rtimes\operatorname{Aut}(E,0).
\end{align*}

Indeed, $a=t_{a(0)}\circ(t_{-a(0)}\circ a)$ uniquely expresses an automorphism as a translation followed by an origin-preserving automorphism.
Nonzero translations are automorphisms of the unpointed curve and act trivially on $H^1$; they do not preserve the chosen origin.

For the oriented torus $M=T^2$,

\begin{align*}
\operatorname{Teich}(T^2)
&=\mathcal J(T^2)/\operatorname{Diff}_0(T^2)
\simeq\mathfrak H
\simeq\operatorname{SL}_2(\RR)/\operatorname{SO}_2(\RR),
\\
\operatorname{MCG}(T^2)
&=\operatorname{Diff}^+(T^2)/\operatorname{Diff}_0(T^2)
\simeq\operatorname{SL}_2(\ZZ).
\end{align*}

The mapping-class isomorphism is induced by $H_1(T^2,\ZZ)$; normalized periods identify the marked complex structures with $\mathfrak H$. [@FM12, Theorem 2.5 and §10.2]
The real group acts transitively, and the stabilizer of $i$ is $\operatorname{SO}_2(\RR)$.

For $L=\ZZ e\oplus\ZZ f$ with $B(e,f)=-1$, the weight-one Hodge line $\CC(\tau e+f)$ satisfies

\begin{align*}
iB(\tau e+f,\overline{\tau e+f})
&=2\operatorname{Im}\tau>0.
\end{align*}

This identifies $\mathfrak H$ with the period domain of the marked symplectic lattice.

Let $U_3\subset\PP H^0(\PP^2,\OO(3))$ be the smooth-cubic locus.
The stack $[U_3/\operatorname{PGL}_3]$ classifies genus-one curves with a degree-three line-bundle class.
For the embedding of $(E,0)$ by $L=\OO_E(3\cdot0)$,

\begin{align*}
1\longrightarrow E[3]\longrightarrow\operatorname{Aut}(E,L)
&\longrightarrow\operatorname{Aut}(E,0)\longrightarrow1
\end{align*}

is split: $t_p^*L\otimes L^{-1}$ corresponds to $-3p\in E\simeq\operatorname{Pic}^0(E)$, so the translations preserving $L$ are precisely $E[3]$.
For $\tau$ not quadratic over $\QQ$, the equation
$c\tau^2+(d-a)\tau-b=0$ forces its $\operatorname{SL}_2(\ZZ)$ stabilizer to be $\{\pm I\}$.
Thus a generic plane cubic has stabilizer of order $18$, whereas its pointed elliptic curve has stabilizer of order $2$.

## The Picard mapping stack

For $f:X\to S$, define

\begin{align*}
\mathscr{Pic}_{X/S}(T)
&=\operatorname{Map}_{\mathrm{dSt}/T}(X_T,B\mathbb G_{m,T}),
\\
\mathscr{Pic}^{\mathrm{amp}}_{X/S}(T)
&=
\left\{\mathcal L\in\mathscr{Pic}_{X/S}(T):
\mathcal L|_{\tau_0(X_T)}
\text{ is ample relative to }\tau_0(T)\right\}.
\end{align*}

Here $\tau_0(\operatorname{Spec}A)=\operatorname{Spec}\pi_0A$.
The polarized family functor is the indexed sum

\begin{align*}
F_{\mathcal V}^{\mathrm{pol}}(T)
&=\int_{x\in F_{\mathcal V}(T)}
\mathscr{Pic}^{\mathrm{amp}}_{X_x/T}(T).
\end{align*}

For a classical proper flat finitely presented family with $f_*\OO_X=\OO_S$ universally, the morphism

\begin{align*}
\mathscr{Pic}_{X/S}&\longrightarrow\operatorname{Pic}_{X/S}
\end{align*}

is a $\mathbb G_m$-gerbe, where $\operatorname{Pic}_{X/S}$ is the fppf sheafification of $T\mapsto\operatorname{Pic}(X_T)$.
Its band is given by $\operatorname{Aut}(\mathcal L)=\Gamma(X_T,\OO_{X_T}^{*})=\mathbb G_m(T)$.
This morphism rigidifies the scalar automorphisms. [@stacks-0DME; @stacks-04V2]
Relative ampleness is local on the base and, in this setting, is detected on geometric fibres. [@stacks-01VG; @stacks-0D2S]

## Analytification and realization

Analytification gives the comparison

\begin{align*}
A:F_{\mathcal V}^{\mathrm{alg}}
&\longrightarrow(-)^{\mathrm{an},*}F_{\mathcal V}^{\mathrm{an}},
&
A_T:X/T&\longmapsto X^{\mathrm{an}}/T^{\mathrm{an}}.
\end{align*}

For a proper complex algebraic variety $X$, coherent GAGA gives
$\operatorname{Coh}(X)\simeq\operatorname{Coh}(X^{\mathrm{an}})$. [@Huy16, Chapter 1, §3.1]
A holomorphic map between proper algebraic varieties algebraizes: its graph ideal algebraizes in $X\times Y$, and the resulting projection $\Gamma\to X$ is proper and quasi-finite, hence finite.
GAGA identifies its finite structure algebra with $\OO_X$, so $\Gamma\to X$ is an isomorphism.

Thus, at a fixed proper analytic variety $Y$, the algebraization fibre is

\begin{align*}
\operatorname{fib}_Y(A)
&=\{(X,\phi:X^{\mathrm{an}}\xrightarrow{\sim}Y)\}^{\simeq}
\simeq
\begin{cases}
*,&Y\text{ admits an algebraization},\\
\varnothing,&\text{otherwise}.
\end{cases}
\end{align*}

Full faithfulness gives a unique arrow between any two objects of a nonempty fibre.

For $T=\mathbb A^1$, the proper family $\PP^1\times T\to T$ has the analytic relative automorphism $(z,t)\mapsto(e^t z,t)$, which is not algebraic: evaluation on $z=1$ would make $e^t$ a polynomial.
Hence $A_T$ need not be fully faithful.

For a period morphism $p:\mathcal M\to\mathcal H$ in the chosen $\infty$-topos of moduli sheaves and $\eta:T\to\mathcal H$, form

\begin{align*}
\operatorname{fib}_{\eta}(p)&=T\times_{\mathcal H}\mathcal M,
&
\operatorname{cofib}(p)&=\mathcal H\amalg_{\mathcal M}*.
\end{align*}

The fibre parametrizes realizations of $\eta$ with their specified cohomological identification.
The compactification problem is to construct a dense open immersion $\mathcal M\hookrightarrow\overline{\mathcal M}$ with $\overline{\mathcal M}$ proper.

## Hodge structures in arbitrary weight

Fix a finite-rank free lattice $L$ with a nondegenerate integral bilinear form $B$, a weight $w\geq0$, and Hodge numbers $\mathbf a=(a_0,\ldots,a_w)$ satisfying
$a_p=a_{w-p}$ and $\sum_pa_p=\operatorname{rank}L$.
Require $B(y,x)=(-1)^wB(x,y)$.

Define $\operatorname{Hodge}(L,w,\mathbf a)$ by the decompositions

\begin{align*}
L_{\CC}&=\bigoplus_{p+q=w}H^{p,q},
&
\dim_{\CC}H^{p,w-p}&=a_p,
\\
\overline{H^{p,q}}&=H^{q,p},
&
B(H^{p,q},H^{r,s})&=0
\quad\text{if }(p+r,q+s)\ne(w,w),
\end{align*}

with the Hodge–Riemann inequalities

\begin{align*}
(-1)^{w(w-1)/2}i^{p-q}B(v,\bar v)
&>0\qquad(0\ne v\in H^{p,q}).
\end{align*}

Equivalently, if the Weil operator acts by $C|_{H^{p,q}}=i^{p-q}$, the Hermitian form $(-1)^{w(w-1)/2}B(Cv,\bar v)$ is positive definite. [@Huy16, Chapter 3, §1]

Transport by isometries makes this construction functorial in $L$.
For $\Gamma_L=\operatorname{Aut}(L,B)$, set

\begin{align*}
B\operatorname{Hodge}(L,w,\mathbf a)
&=[\operatorname{Hodge}(L,w,\mathbf a)/\Gamma_L].
\end{align*}

### Filtrations and the compact dual

The increasing filtration $F_p=\bigoplus_{j\leq p}H^{j,w-j}$ satisfies

\begin{align*}
\dim F_p&=\sum_{j\leq p}a_j,
\\
L_{\CC}&=F_p\oplus\overline{F_{w-p-1}},
\\
B(F_p,F_{w-p-1})&=0.
\end{align*}

Conversely, opposedness reconstructs the decomposition by

\begin{align*}
H^{p,q}&=F_p\cap\overline{F_q}\qquad(p+q=w).
\end{align*}

Opposedness gives $L_{\CC}=F_{p-1}\oplus\overline{F_{w-p}}$.
Projection along $F_{p-1}$ restricts to $F_p$ with kernel $F_{p-1}$ and image $F_p\cap\overline{F_{w-p}}$.
The intersection has dimension $a_p$, and the intersections reconstruct the filtration.
Conjugation and bilinear orthogonality recover the decomposition conditions.

Let $G=\operatorname{Aut}(L_{\QQ},B)$, and let $P\subset G_{\CC}$ stabilize an admissible flag of the prescribed dimensions.
The compact dual is

\begin{align*}
\check D&=G(\CC)/P.
\end{align*}

Extending an adapted isotropic basis to a basis adapted to $B$ proves transitivity.
A component is $G_{\CC}^{\circ}/(P\cap G_{\CC}^{\circ})$.
Opposedness and the Hodge–Riemann inequalities define the period domain in $\check D$.
Each connected component is an open $G(\RR)^\circ$-orbit with compact stabilizer: Hodge-orthonormal bases identify any two decompositions in the orbit, and the stabilizer preserves their positive Hermitian form. [@Huy16, Chapters 3 and 6]

For a unimodular symplectic lattice of rank $2g$ in weight one, a symplectic basis with $B(e_i,f_j)=-\delta_{ij}$ identifies

\begin{align*}
\operatorname{Hodge}(L,1,(g,g))
&\simeq\mathfrak H_g
:=\{Z\in\operatorname{Mat}_g(\CC):Z^{\mathsf T}=Z,\ \operatorname{Im}Z>0\}
\\
&\simeq\operatorname{Sp}_{2g}(\RR)/U(g).
\end{align*}

Projection of $H^{1,0}$ to the span of the $f_i$ is an isomorphism: a vector in its kernel has $iB(v,\bar v)=0$, contradicting positivity.
Thus $H^{1,0}$ is the graph of a matrix $Z$.
Writing $v(a)=\sum_i(Za)_i e_i+\sum_i a_i f_i$ gives

\begin{align*}
B(v(a),v(b))&=a^{\mathsf T}(Z-Z^{\mathsf T})b,
\\
iB(v(a),\overline{v(a)})&=
2a^{\mathsf T}(\operatorname{Im}Z)\bar a
\qquad(Z^{\mathsf T}=Z).
\end{align*}

The isotropy and positivity conditions are therefore exactly the displayed matrix conditions.
The real symplectic group is transitive by the preceding basis argument, and the stabilizer of $iI_g$ is $U(g)$.

### Relaxing middle positivity

For $w=2m$, define $\operatorname{Hodge}'(L,w,\mathbf a)$ by the same decomposition, dimensions, conjugation and bilinear orthogonality, with Hodge–Riemann positivity imposed only for $p\ne q$.
For odd $w$, set $\operatorname{Hodge}'=\operatorname{Hodge}$.
The quotient under $\Gamma_L$ defines $B\operatorname{Hodge}'$.

In weight two with $a_0=a_2=1$, the period line $\CC\omega$ satisfies

\begin{align*}
B(\omega,\omega)&=0,
&
B(\omega,\bar\omega)&>0.
\end{align*}

Writing $\omega=u+iv$ gives
$B(u,u)=B(v,v)>0$ and $B(u,v)=0$.
Conversely, such a line determines

\begin{align*}
H^{2,0}&=\CC\omega,
&
H^{0,2}&=\CC\bar\omega,
&
H^{1,1}&=(\CC\omega\oplus\CC\bar\omega)^\perp.
\end{align*}

The ordinary polarized condition requires this orthogonal to be negative definite.
For $\operatorname{Hodge}'$, its signature is the ambient signature minus $(2,0)$.

# K3 surfaces, periods, and decorations {#sec:k3}

## The full cohomology lattice

A *complex K3 surface* is a smooth compact complex surface $X$ with $K_X\simeq\OO_X$ and $H^1(X,\OO_X)=0$.
Every such surface is Kähler.
Its second integral cohomology, equipped with cup product, is the even unimodular lattice

\begin{align*}
H^2(X,\ZZ)                  &\simeq\Lambda:=U^{\oplus3}\oplus E_8(-1)^{\oplus2},
\\
\operatorname{sign}(\Lambda)&=(3,19).
\end{align*}

Here $U$ is the hyperbolic plane and $E_8$ denotes the positive definite root lattice.
The Hodge decomposition has dimensions $(1,20,1)$.
These statements, including the independence of the oriented differentiable type from the complex structure, are reviewed in [@Huy16, Chapter 1, §3; @AE25, arXiv:2505.22557v4, §§2–3].
We write $(\alpha,\beta)=\int_X\alpha\smile\beta$ for the pairing, extending it bilinearly to complex cohomology.

The surface supplies an integral Hodge structure on $H^2$; the cup-product form is not a polarization on this entire Hodge structure.
With the sign convention of the preceding section, ordinary weight-two positivity would require $H^{1,1}_{\RR}$ to be negative definite.
For a K3 surface it instead has signature $(1,19)$: its positive direction includes every Kähler class.

::: {#prop:k3-relaxed-periods .proposition title="The full K3 period domain"}
For the fixed lattice $\Lambda$,

\begin{align*}
\operatorname{Hodge}'(\Lambda,2,(1,20,1))
&=\mathbb D_{\Lambda}
=\{[\omega]\in\PP(\Lambda_{\CC}):(\omega,\omega)=0,\ (\omega,\bar\omega)>0\}.
\end{align*}

It is an open subset of a smooth quadric of complex dimension $20$.
The corresponding space satisfying ordinary positivity on every summand is empty.
:::

::: {.proof title="Proof"}
The positive real two-plane $\RR\operatorname{Re}\omega\oplus\RR\operatorname{Im}\omega$ has orthogonal of signature $(1,19)$.
The weight-two reconstruction above gives the required decomposition.
Full middle positivity would require signature $(2,20)$ on the total real space, contradicting $(3,19)$.
Finally, nondegeneracy of the form makes its projective quadric smooth; its dimension is $22-2=20$, and the strict inequality defines an analytic open subset.
:::

The period morphism is

\begin{align*}
\operatorname{per}:\mathcal F_{K3}^{\mathrm{an}}
&\longrightarrow B\operatorname{Hodge}'(\Lambda,2,(1,20,1)),
&X&\longmapsto H^2(X,\ZZ).
\end{align*}

Let $Q\subset\PP(\Lambda_{\CC})$ be the isotropic quadric.
Differentiating the equation $(\omega,\omega)=0$ in a direction $v$ gives $2(\omega,v)=0$.
Since a projective tangent vector is a map from the line $\CC\omega$ to its quotient, this yields

\begin{align*}
T_{[\omega]}Q&=\operatorname{Hom}_{\CC}(\CC\omega,\omega^{\perp}/\CC\omega).
\end{align*}

Its embedded projective tangent hyperplane is $\PP(\omega^{\perp})$.

For comparison, choose an orthogonal real decomposition $\Lambda_{\RR}\simeq\RR^3\oplus\RR^{19}$ in which the quadratic form is $\lVert x\rVert^2-\lVert y\rVert^2$.
Its nonzero real null cone is

\begin{align*}
\mathcal N\setminus\{0\}&\simeq(0,\infty)\times S^2\times S^{18},
\\
(r,a,b)                 &\longmapsto(ra,rb).
\end{align*}

Projectivizing removes $r$ and identifies $(a,b)$ with $(-a,-b)$.

For $q(z)=B(z,z)$ and a nonzero null vector $z$, the differential $dq_z=2B(z,-)$ is nonzero, so the cone is smooth there with tangent space $z^\perp$.
Choose a null vector $z'$ with $B(z,z')=1$; together they span a hyperbolic plane.
Its orthogonal has signature $(2,18)$, and $z^\perp$ is the direct sum of that orthogonal with the radical $\RR z$.
The restriction of the Hessian $2B$ to the tangent space therefore has two positive, eighteen negative, and one zero direction.
Up to a nonzero scalar, it is the second fundamental form of the cone, so the nonzero cone has mixed curvature and a flat radial direction.
The origin is instead a singular point of the cone.

The unpolarized domain is not a Hermitian symmetric domain of noncompact type.
Indeed, if $W\subset\Lambda_{\RR}$ is a positive definite three-plane, the nonsingular conic

\begin{align*}
C_W&=\{[\omega]\in\PP(W_{\CC}):(\omega,\omega)=0\}\simeq\PP^1
\end{align*}

lies entirely inside $\mathbb D_\Lambda$: for nonzero $u+iv$ in $W_{\CC}$ satisfying the null equation, positivity of $W$ gives $(\omega,\bar\omega)>0$.
A bounded realization of a Hermitian symmetric domain of noncompact type admits no nonconstant holomorphic map from $\PP^1$, since each coordinate function on $\PP^1$ is constant.
When $W$ is spanned by the real and imaginary parts of a K3 holomorphic two-form together with an actual Kähler class, $C_W$ is the period image of the associated twistor family [@Huy16, Chapter 6, §1; Chapter 7, §3].

## Cohomological decorations in families

Fix a degree $n$.
Let $F_{\mathcal V}$ be a family functor equipped with pullback-compatible bilinear cohomology sheaves $(\mathbb V_X,\beta_X)$ on the base of each family $X/T$, with $\mathbb V_X$ locally constant and finite free and $\beta_X$ $(-1)^n$-symmetric:

\begin{align*}
\beta_X:\mathbb V_X\otimes\mathbb V_X
&\longrightarrow\underline{\ZZ}_T.
\end{align*}

Fix a lattice $S$ with a pairing of the same symmetry.
Define

\begin{align*}
F_{\mathcal V,S}^{\mathrm{coh}}(T)
&=
\int_{x\in F_{\mathcal V}(T)}
\operatorname{Emb}^{\mathrm{prim}}_{\mathrm{Bil}}
(\underline S_T,\mathbb V_{X_x}),
\\
F_{\mathcal V,S}^{\mathrm{coh}}&\longrightarrow F_{\mathcal V}.
\end{align*}

The embeddings are isometric, with fibrewise torsion-free cokernel.
For $S=0$ this is $F_{\mathcal V}$.
For the full reference lattice $L$, an equal-rank primitive embedding is an isomorphism.
Writing a full marking in the inverse direction gives

\begin{align*}
F_{\mathcal V}^{\mathrm{mk}}(T)
&=
\int_{x\in F_{\mathcal V}(T)}
\operatorname{Isom}_{\mathrm{Bil}}
(\mathbb V_{X_x},\underline L_T).
\end{align*}

For a locally trivial family $f:X\to T$ of closed oriented real $2n$-manifolds, take

\begin{align*}
\mathbb V_X&=R^nf_*\underline{\ZZ}/\mathrm{torsion},
&
\beta_X&:\mathbb V_X\otimes\mathbb V_X
\xrightarrow{\smile}R^{2n}f_*\underline{\ZZ}
\xrightarrow{\operatorname{tr}}\underline{\ZZ}_T.
\end{align*}

Poincaré duality makes this pairing unimodular, and graded commutativity gives its $(-1)^n$ symmetry.
Smooth proper holomorphic families are differentiably locally trivial; for complex algebraic families use their analytifications. [@Huy16, Chapter 6, §2]

In degree two, a Picard lift of $j$ is a monoidal lift in

\begin{center}
\begin{tikzcd}[row sep=large, column sep=huge]
& \mathscr{Pic}_{X/T}\arrow[d,"c_1"]\\
\underline S_T \arrow[ur,dashed,"\widetilde j"]
\arrow[r,"j"'] & R^2f_*\underline{\ZZ}.
\end{tikzcd}
\end{center}

For an individual complex K3 surface, $c_1$ has image $\operatorname{NS}(X)\subset H^2(X,\ZZ)$ by the Lefschetz $(1,1)$ theorem. [@Huy16, Chapter 1, §3]

For a K3 family, $L=\Lambda$ and $\mu:\mathbb V_X\xrightarrow{\sim}\underline\Lambda_T$ sends its Hodge line bundle to a holomorphic period map $T\to\mathbb D_\Lambda$.
The marking sheaf is an $O(\Lambda)$-torsor, so

\begin{align*}
\mathcal F_{K3}^{\mathrm{an}}
&\simeq[\mathcal F_{K3}^{\mathrm{mk}}/O(\Lambda)].
\end{align*}

The following square is Cartesian:

\begin{center}
\input{figures/marking-torsor.tikz}
\end{center}

Local triviality gives local markings, and two markings differ by a unique isometry of $\Lambda$.
Descent along this torsor proves the quotient presentation.
On a connected locally contractible base, a global marking exists exactly when the monodromy is trivial. [@AE25, Definitions 3.6–3.8]

The two lattice decorations to consider for K3 surfaces are

\begin{align*}
S&=h^\perp\subset\Lambda,\qquad h^2=2d>0,
\\
S&=\Lambda^\iota,\qquad \iota\text{ a nonsymplectic involution}.
\end{align*}

For the first, a degree-$2d$ polarization gives the local subsystem $c_1(L)^\perp$; an isometry $\underline S_T\simeq c_1(L)^\perp$ defines an $S$-decoration.
Its signature is $(2,19)$, so it cannot lift through $c_1$ into the real $(1,19)$-space $H^{1,1}(X,\RR)$.
For the second, the invariant lattice lies in $\operatorname{NS}(X)$, as proved below.

If $n$ is odd, the unimodular alternating middle pairing admits a symplectic basis.
Choose a primitive $e_1$; unimodularity gives $f_1$ with $\beta(e_1,f_1)=1$, and their span splits off orthogonally.
Induction gives a basis $e_1,\ldots,e_g,f_1,\ldots,f_g$ with

\begin{align*}
\beta(e_i,e_j)&=\beta(f_i,f_j)=0,
&
\beta(e_i,f_j)&=\delta_{ij}.
\end{align*}

Thus the form-preserving group is $\operatorname{Sp}_{2g}(\ZZ)$.

## Torelli, chambers, and differentiable markings

If $\mathcal K_X\subset H^{1,1}(X,\RR)$ denotes the *Kähler cone*, then an integral Hodge isometry $i:H^2(Y,\ZZ)\to H^2(X,\ZZ)$ is the pullback of a unique isomorphism $X\to Y$ exactly when

\begin{align*}
i(\mathcal K_Y)&=\mathcal K_X.
\end{align*}

In particular, a K3 automorphism acting trivially on $H^2$ is the identity [@Huy16, Chapter 7; @AE25, Theorem 3.4].
Full cohomological markings therefore eliminate stabilizers.
The marked family problem is represented by a smooth nonseparated complex analytic space of dimension $20$, with a universal family and a surjective period map that is locally an isomorphism [@AE25, Theorems 3.11–3.12].

An *algebraic root* is a class $\delta\in\operatorname{NS}(X)$ with $\delta^2=-2$.
Its reflection is

\begin{align*}
s_\delta(v)&=v+(v,\delta)\delta.
\end{align*}

These reflections generate the *Weyl group* $W_X$.
In the component of positive-square $(1,1)$ classes containing a Kähler class, the root hyperplanes cut out chambers; the Kähler cone is one chamber.
The root reflections preserve the Hodge line but need not preserve that chamber [@Huy16, Chapter 8; @AE25, Definition 3.1 and Theorem 3.4].

\begin{center}
\input{figures/kaehler-chambers.tikz}
\end{center}

For a concrete obstruction to fullness of the Hodge functor, $-1$ preserves every Hodge decomposition but sends a Kähler class to its negative, which cannot be Kähler because its pairing with the original class is negative.
Restricting to positive-orientation isometries does not remove every obstruction.
On a smooth quartic containing a line, that line gives an effective root $\delta$; its reflection preserves the orientation of positive three-planes and sends $\delta$ to $-\delta$.
A surface automorphism cannot do so, since pullback preserves effectivity and $-\delta$ has negative intersection with an ample class.

At a period $x$, let $W_x$ be generated by the roots in $\Lambda\cap x^\perp$.
The period fibre is a torsor under $\{\pm1\}\times W_x$, and the marked space has two components, interchanged by changing the sign of the marking [@AE25, Corollary 3.13].
On each component, identifying the inseparable points gives the period domain as the Hausdorff reduction [@Huy16, Chapter 7, §§2 and 5].

Torelli and period surjectivity give

\begin{align*}
\{\text{complex analytic K3 surfaces}\}/\simeq
&\xrightarrow{\sim}O(\Lambda)\backslash\mathbb D_\Lambda.
\end{align*}

Surjectivity realizes every period, and two periods in the same integral-isometry orbit give Hodge-isometric K3 surfaces, which are isomorphic by Torelli after adjusting the isometry by a sign and Weyl element [@AE25, Theorems 3.4 and 3.12].

Fix the oriented smooth K3 manifold $M$ and put

\begin{align*}
\mathcal J_{K3}(M)
&=\{J\in\Gamma(\operatorname{End}TM):J^2=-1,\ N_J=0,\ (M,J)\text{ is a K3 surface with the chosen orientation}\}.
\end{align*}

Here $N_J$ is the Nijenhuis tensor.
Define

\begin{align*}
\operatorname{Teich}(M)&=\mathcal J_{K3}(M)/\operatorname{Diff}_0(M),
\\
\operatorname{MCG}(M)  &=\operatorname{Diff}^+(M)/\operatorname{Diff}_0(M).
\end{align*}

An isotopy acts trivially on cohomology, so a fixed identification $H^2(M,\ZZ)\simeq\Lambda$ makes the period construction descend to $\operatorname{Teich}(M)$.
The mapping class group acts on this space and on cohomology, compatibly with periods.
For each connected component $\operatorname{Teich}^{\circ}(M)$, the period map induces an isomorphism

\begin{align*}
\bigl(\operatorname{Teich}^{\circ}(M)\bigr)^{\mathrm{Haus}}
&\xrightarrow[\;\mathrm{Per}\;]{\sim}\mathbb D_\Lambda,
\end{align*}

where the Hausdorff reduction identifies inseparable points [@Loo20, arXiv:1912.02550v2, Remark 2.6 and Theorem 3.1].

A *differentiable marking* is an isotopy class of orientation-preserving diffeomorphisms $M\to X$.
An automorphism preserving it acts trivially on $H^2$ and hence is the identity by Torelli.
The almost-universal Teichmüller family therefore has trivial automorphism ambiguity and represents the differentiably marked K3 family problem. [@Loo20, Corollary 4.6]
Differentiable local triviality supplies local markings; their isotopy classes form an $\operatorname{MCG}(M)$-torsor.
Descent along this torsor gives

\begin{align*}
\mathcal F_{K3}^{\mathrm{an}}
&\simeq[\operatorname{Teich}(M)/\operatorname{MCG}(M)].
\end{align*}

On isomorphism classes,

\begin{align*}
\mathcal J_{K3}(M)/\operatorname{Diff}^+(M)
&\simeq\operatorname{Teich}(M)/\operatorname{MCG}(M)
\\
&\simeq\{\text{complex analytic K3 surfaces}\}/\simeq.
\end{align*}

Define the *algebraic complex-structure locus* and its Teichmüller quotient by

\begin{align*}
\mathcal J_{K3}^{\mathrm{alg}}(M)
&=\{J\in\mathcal J_{K3}(M):(M,J)\text{ is projective}\},
\\
\operatorname{Teich}^{\mathrm{alg}}(M)
&=\mathcal J_{K3}^{\mathrm{alg}}(M)/\operatorname{Diff}_0(M).
\end{align*}

Their orbit quotient $\operatorname{Teich}^{\mathrm{alg}}(M)/\operatorname{MCG}(M)$ classifies projective K3 surfaces up to isomorphism.
If $P:\operatorname{Teich}(M)\to\mathbb D_\Lambda$ is the period map, the projectivity criterion below identifies $\operatorname{Teich}^{\mathrm{alg}}(M)$ with $P^{-1}(\mathbb D_{\mathrm{alg}})$.
For an algebraic base $T$ and an analytic K3 family $Y/T^{\mathrm{an}}$, the family comparison asks for

\begin{align*}
\operatorname{fib}_{Y}(A_T)
&\longrightarrow F_{K3}^{\mathrm{alg}}(T)
\xrightarrow{A_T}F_{K3}^{\mathrm{an}}(T^{\mathrm{an}})
\longrightarrow\operatorname{cofib}(A_T).
\end{align*}

## Projectivity and primitive polarization

For a complex K3 surface, projectivity has equivalent formulations:

\begin{align*}
X\text{ is projective}
&\Longleftrightarrow\mathcal K_X\cap H^2(X,\ZZ)\ne\varnothing
\\
&\Longleftrightarrow\text{there exists }h\in\operatorname{NS}(X)\text{ with }h^2>0.
\end{align*}

The first equivalence is the integral Kähler criterion for projectivity; the second is the K3 projectivity criterion [@Huy16, Chapter 1, §3; Chapter 17, §1].
The positive integral class in the last condition need not itself be ample.
By the Lefschetz $(1,1)$ theorem, a marked surface of period $[\omega]$ has $\operatorname{NS}(X)=\Lambda\cap\omega^\perp$.
Consequently the pointwise projective period locus is

\begin{align*}
\mathbb D_{\mathrm{alg}}
&=\bigcup_{\substack{
h\in\Lambda
\\
h^2>0
}}\bigl(\mathbb D_\Lambda\cap\PP(h^\perp_{\CC})\bigr).
\end{align*}

\begin{center}
\input{figures/projective-locus.tikz}
\end{center}

Each section has dimension $19$, because $h^\perp$ has signature $(2,19)$.

A countable union of these proper closed hypersurfaces contains no open subset of the period domain, by the Baire theorem applied in a coordinate ball.

For an algebraic K3 surface $X/\CC$, define its *algebraic deformation functor* on Artinian local $\CC$-algebras $A$ with residue field $\CC$ by taking isomorphism classes of flat proper $A$-schemes $\mathcal X$ with an identification $\mathcal X\otimes_A\CC\simeq X$.
It is prorepresented by a smooth formal scheme

\begin{align*}
\operatorname{Def}^{\mathrm{alg}}(X)&\simeq\operatorname{Spf}\CC[[t_1,\ldots,t_{20}]].
\end{align*}

The tangent space is $H^1(X,T_X)$ of dimension $20$, while $H^0(X,T_X)=H^2(X,T_X)=0$ gives the absence of infinitesimal automorphisms and obstruction classes [@Huy16, Chapter 9, §5, Proposition 5.2].

Retaining an ample line bundle $L$ requires $c_1(L)$ to remain of type $(1,1)$; under the local period isomorphism this cuts a smooth hypersurface and gives a $19$-dimensional formal deformation space for the polarized problem [@Huy16, Chapter 6, §2].

The *everywhere-nonprojective family problem* is the full subfunctor

\begin{align*}
\mathcal F_{K3}^{\mathrm{nonproj}}(T)
&=\{X/T\in\mathcal F_{K3}^{\mathrm{an}}(T):
\mathcal K_{X_t}\cap H^2(X_t,\ZZ)=\varnothing\text{ for every }t\in T\}^{\simeq}.
\end{align*}

For a marked family, this is precisely the condition that its period image lie in $\mathbb D_\Lambda\setminus\mathbb D_{\mathrm{alg}}$.

The same incidence description records the Picard-rank strata.
Define $\rho([\omega])=\operatorname{rank}(\Lambda\cap\omega^\perp)$ and $\mathbb D(h)=\mathbb D_\Lambda\cap\PP(h^\perp_{\CC})$.
Then

\begin{align*}
\mathbb D_{\rho=0}
&=\mathbb D_\Lambda\setminus\bigcup_{0\ne v\in\Lambda}\mathbb D(v).
\end{align*}

For a primitive nonzero $h\in\Lambda$, the periods with exactly $\operatorname{NS}(X)=\ZZ h$ form

\begin{align*}
\mathbb D(h)^{\mathrm{exact}}
&=\mathbb D(h)\setminus
\bigcup_{v\in\Lambda\setminus\QQ h}\bigl(\mathbb D(h)\cap\mathbb D(v)\bigr).
\end{align*}

These formulas follow directly from the Lefschetz $(1,1)$ identification.
Each additional integral class cuts a proper hyperplane section: when $v\notin\QQ h$, the linear forms defined by $v$ and $h$ are independent, and the period quadric in $\PP(h^\perp_{\CC})$ is not contained in the further hyperplane.
Baire's theorem therefore shows that a very general unpolarized period has $\rho=0$, while a very general degree-$2d$ polarized period has $\operatorname{NS}(X)=\ZZ h$ and $\rho=1$.
For a rank-one Picard lattice $\ZZ h$, projectivity is equivalent to $h^2>0$.

Choose now a primitive ample class $h$ of square $2d$, with $d$ a positive integer.
Its *primitive cohomology* is $T_{2d}=h^\perp$.
The Hodge index theorem makes the $(1,1)$ part of $T_{2d,\RR}$ negative definite, so the cup product is a polarization on this Hodge structure, with Hodge numbers $(1,19,1)$ and signature $(2,19)$.
Its lattice is

\begin{align*}
T_{2d}&\simeq U^{\oplus2}\oplus E_8(-1)^{\oplus2}\oplus\langle-2d\rangle.
\end{align*}

To see the model, take $h=e+df$ in one hyperbolic plane; the orthogonal vector $e-df$ has square $-2d$.
Primitive vectors of a fixed positive square in $\Lambda$ lie in one isometry orbit [@Huy16, Chapter 14, Corollary 1.10].

::: {#prop:primitive-gluing .proposition title="The integral gluing index"}
There is an orthogonal rational decomposition $\Lambda_{\QQ}=\QQ h\oplus T_{2d,\QQ}$, but

\begin{align*}
[\Lambda:\ZZ h\oplus T_{2d}]&=2d.
\end{align*}

:::

::: {.proof title="Proof"}
Unimodularity identifies $\Lambda$ with its integral dual.
Since $h$ is primitive, the homomorphism $x\mapsto(x,h)$ has image $\ZZ$ and kernel $h^\perp$.
The inverse image of $2d\ZZ$ is $\ZZ h+h^\perp$: if $(x,h)=2dk$, then $x-kh\in h^\perp$.
The quotient is therefore $\ZZ/(2d)$.
Orthogonality and $h^2\ne0$ give the rational direct sum.
:::

## Polarized moduli and its arithmetic period space

On ordinary complex schemes, the degree-$2d$ restriction of the Picard-stack construction is

\begin{align*}
F_{K3,2d}^{\mathrm{line}}(T)
&=
\int_{x\in F_{K3}^{\mathrm{alg}}(T)}
\left\{L\in\mathscr{Pic}^{\mathrm{amp}}_{X_x/T}(T):
c_1(L_{\bar t})\text{ primitive},\
L_{\bar t}^{\,2}=2d\ \forall\bar t\right\}.
\end{align*}

Its forgetful fibre over a specified $X$ is $\mathscr{Pic}^{\mathrm{amp,prim},2d}(X)$.
Every projective K3 has a primitive ample line bundle: dividing an ample class by its maximal integral factor gives such a class, since ampleness is detected by a positive tensor power.
Therefore

\begin{align*}
\coprod_{d>0}BF_{K3,2d}^{\mathrm{line}}
&\longrightarrow\mathcal F_{K3}^{\mathrm{alg}}
\end{align*}

has the projective K3 surfaces as its image on complex points.

Let $\mathcal F_{2d}^{\mathrm{sm}}$ be the scalar rigidification of $BF_{K3,2d}^{\mathrm{line}}$.
It classifies primitive ample relative Picard classes, and

\begin{align*}
BF_{K3,2d}^{\mathrm{line}}
&\longrightarrow\mathcal F_{2d}^{\mathrm{sm}}
\end{align*}

is a $\mathbb G_m$-gerbe. [@stacks-0E0S; @stacks-0DME; @stacks-04V2; @Huy16, Chapter 5, §1]

Fix a component $\mathbb D_h^+$ of $\mathbb D_\Lambda\cap\PP(h^\perp_{\CC})$, and define

\begin{align*}
\mathbb D_h^\circ
&=\mathbb D_h^+\setminus
\bigcup_{\substack{\delta\in h^\perp\\\delta^2=-2}}\delta^\perp,
\\
\Gamma_h
&=\{g\in O(\Lambda):g(h)=h,\ g(\mathbb D_h^+)=\mathbb D_h^+\}.
\end{align*}

Polarized Torelli and period surjectivity give

\begin{align*}
(\mathcal F_{2d}^{\mathrm{sm}})^{\mathrm{an}}
&\simeq[\mathbb D_h^\circ/\Gamma_h].
\end{align*}

A Hodge isometry fixing an ample class preserves its Kähler chamber and hence comes from a unique isomorphism.
Descending the marked polarized universal family gives the stack presentation. [@Huy16, Chapter 6, Theorem 3.4 and Remark 3.7; @LFV23, §§1.2–1.3, §1.11, and the proof of Lemma 1.12]
The restriction of $\Gamma_h$ to $h^\perp$ is the component-preserving discriminant kernel: extension fixing $h$ is equivalent to preservation of the integral gluing. [@Huy16, Chapter 6, §3 and Chapter 14]

For an integral $(1,1)$ class $\delta$ with $\delta^2=-2$, Riemann–Roch and Serre duality give

\begin{align*}
h^0(\OO_X(\delta))+h^0(\OO_X(-\delta))
&\geq\chi(\OO_X(\delta))=1.
\end{align*}

One sign is effective, so an ample class cannot be orthogonal to $\delta$.
The polarized period theorem realizes every point off the root hyperplanes.

A big and nef class contracts its orthogonal rational curves to ADE singularities.
The ample-polarized ADE moduli stack $\mathcal F_{2d}$ has coarse space

\begin{align*}
F_{2d}&=\Gamma_h\backslash\mathbb D_h^+.
\end{align*}

At a period $x$, its stabilizer is $\Gamma_x/W_x(h^\perp)$, where $W_x(h^\perp)$ is generated by the orthogonal root reflections in the arithmetic stabilizer $\Gamma_x$. [@AE23b, arXiv:2101.12186v3, Theorem 2.11 and Remark 2.12]

## Lattice polarizations

Fix a primitive embedding $J:S\hookrightarrow\Lambda$ of a nondegenerate hyperbolic lattice of rank $r$ and signature $(1,r-1)$.
A *Picard lattice decoration* is a primitive embedding $j:S\hookrightarrow\operatorname{NS}(X)$.
A compatible full marking satisfies $\mu\circ j=J$.
The period lies in

\begin{align*}
\mathbb D_{S^\perp}&=\{[\omega]\in\PP(S^\perp_{\CC}):(\omega,\omega)=0,\ (\omega,\bar\omega)>0\}.
\end{align*}

Its lattice has signature $(2,20-r)$, and the same quadric calculation gives dimension $20-r$.

Fix a positive vector $h\in S_{\RR}$ lying in no proper rational subspace. [@AE25, Definitions 4.1–4.4]
Require $j(h)$ to be a Kähler class for the polarized problem, or to be big and nef for the quasipolarized problem.
Such an $h$ is called *very irrational*.

With the stated datum, the marked quasipolarized moduli space is smooth, possibly nonseparated, of dimension $20-r$, with an étale period map [@AE25, Theorem 4.7].

For $S=\langle2d\rangle$ this recovers a degree-$2d$ polarization or quasipolarization.

## Group actions and eigenspace periods

Let $a:G\to\operatorname{Aut}(X)$ be a group action.
Since pullback reverses composition, fix the left cohomological representation

\begin{align*}
\rho_a(g)&=(a(g^{-1}))^*.
\end{align*}

The line $H^{2,0}(X)$ is stable, giving a character $\chi_a:G\to\CC^*$.
The subgroup acting symplectically is its kernel, and hence

\begin{align*}
1\longrightarrow G_{\mathrm{symp}}
&\longrightarrow G\xrightarrow{\chi_a}\chi_a(G)\longrightarrow1.
\end{align*}

If the image is finite, it is $\mu_m$ for its order $m$: every element is an $m$th root of unity and there are exactly $m$ such roots.
In particular this applies to finite $G$.
There exist K3 automorphisms $f$ with a Siegel disk, on which $f$ is conjugate to $(z_1,z_2)\mapsto(\lambda_1z_1,\lambda_2z_2)$ for multiplicatively independent $\lambda_1,\lambda_2\in S^1$. [@McM02, Theorem 1.1 and the definition of a Siegel disk in §1]
At its fixed point, the action on the nonvanishing holomorphic two-form is multiplication by $\lambda_1\lambda_2$.
For $G=\langle f\rangle$, the character in our inverse-pullback convention has value $(\lambda_1\lambda_2)^{-1}$ on $f$ and hence has infinite image.
A *nonsymplectic action* has nontrivial character; a *purely nonsymplectic cyclic action* has faithful character.
Inverting pullback inverts the usual character without changing its kernel or faithfulness [@Huy16, Chapter 15, §1].

For a prescribed character $\chi$, the family functor has objects $(X/T,a)$ with an action over $T$ inducing $\chi$ on every Hodge line; arrows intertwine the labelled $G$-actions.

To prescribe an integral representation $\rho:G\to O(\Lambda)$, add a full marking and require

\begin{align*}
\mu\rho_a(g)\mu^{-1}&=\rho(g)\qquad(g\in G).
\end{align*}

The period lies in the projectivized $\chi$-eigenspace, intersected with $\mathbb D_\Lambda$.
Markings inducing $\rho$ differ by the centralizer $Z_{O(\Lambda)}(\rho(G))$.

::: {#prop:involution-lattice .proposition title="The lattice of a nonsymplectic involution"}
Let $\iota$ be a nonsymplectic involution on a K3 surface.
Its invariant lattice $S=H^2(X,\ZZ)^\iota$ is primitive, lies in $\operatorname{NS}(X)$, and has signature $(1,r-1)$, where $r=\operatorname{rank}S$.
The surface is projective and its period lies in $\mathbb D_{S^\perp}$.
:::

::: {.proof title="Proof"}
The involution acts as $-1$ on $H^{2,0}$.
For an invariant integral class $s$,

\begin{align*}
(s,\omega)&=(\iota s,\iota\omega)=-(s,\omega),
\end{align*}

so $s$ is orthogonal to the Hodge line and, being real, also to its conjugate.
The Lefschetz $(1,1)$ theorem gives $s\in\operatorname{NS}(X)$.
If a nonzero integer multiple of an integral class is invariant, torsion-freeness shows the class itself is invariant; this proves primitivity.
The two rational eigenspaces are orthogonal and nondegenerate because the involution is an isometry and the total pairing is nondegenerate.
Averaging a Kähler class with its pullback gives an invariant Kähler class.
The invariant real subspace therefore has a positive direction; inside the $(1,19)$ real $(1,1)$ space, it has signature $(1,r-1)$.
Rational positive vectors are dense in its nonempty positive cone.
Scaling one gives a positive integral $(1,1)$ class, so the projectivity criterion applies.
Finally $S\perp H^{2,0}$ gives the asserted period condition.
:::

# Canonical divisors and compactifications

## Relative divisors over the universal family

Let $\pi:\mathcal E_{\mathcal V}\to\mathcal M_{\mathcal V}$ be the universal classical family.
For $u:T\to\mathcal M_{\mathcal V}$, put $X_u=T\times_{\mathcal M_{\mathcal V}}\mathcal E_{\mathcal V}$.
Define

\begin{align*}
\operatorname{CDiv}_{\pi}(T)
&=
\int_{u\in\mathcal M_{\mathcal V}(T)}
\operatorname{CDiv}(X_u/T),
&
\operatorname{CDiv}_{\pi}&\longrightarrow\mathcal M_{\mathcal V}.
\end{align*}

Here $\operatorname{CDiv}(X/T)$ is the group of sections of the sheaf locally generated by differences of relative effective Cartier divisors.
A relative effective Cartier divisor is an effective Cartier divisor flat over $T$.
This flatness preserves the Cartier property under arbitrary base change. [@stacks-056P]
Over a field, $\operatorname{CDiv}(X/T)$ is the usual Cartier-divisor group. [@stacks-02AQ, Definition 111.49.1(6)–(7)]

The effective subfunctor and divisor-to-line-bundle morphism are

\begin{align*}
\operatorname{CDiv}^{+}_{\pi}(T)
&=
\int_{u\in\mathcal M_{\mathcal V}(T)}
\operatorname{CDiv}^{+}(X_u/T),
\\
\operatorname{CDiv}_{\pi}
&\longrightarrow\mathcal{P}\!ic_{\pi},
&
D&\longmapsto\OO(D),
\end{align*}

where

\begin{align*}
\mathcal{P}\!ic_{\pi}(T)
&=
\int_{u\in\mathcal M_{\mathcal V}(T)}
\mathscr{Pic}_{X_u/T}(T).
\end{align*}

The construction $\OO(D)$ commutes with pullback and addition; for $D$ effective it carries the canonical regular section vanishing on $D$. [@stacks-0C4S, Lemmas 31.15.4–5 and 31.15.10]
Set

\begin{align*}
\operatorname{CDiv}^{+,\mathrm{amp}}_{\pi}
&=
\operatorname{CDiv}^{+}_{\pi}
\times_{\mathcal{P}\!ic_{\pi}}
\mathcal{P}\!ic^{\mathrm{amp}}_{\pi}.
\end{align*}

The canonical-divisor problem is to construct a section

\begin{align*}
R:\mathcal M_{\mathcal V}&\longrightarrow
\operatorname{CDiv}^{+,\mathrm{amp}}_{\pi}.
\end{align*}

## The KSBA divisor subfunctor

Fix $\epsilon=p/q\in\QQ_{>0}$ in lowest terms.
Consider proper flat finitely presented families $X\to T$ with demi-normal geometric fibres and relative effective Cartier divisors $D$ avoiding the generic points of the nonnormal locus.
Assume the relative dualizing sheaf is rank-one reflexive and the log powers satisfy the Kollár base-change condition:

\begin{align*}
g_X^*\bigl(\omega_{X/T}^{[r]}\otimes\OO_X(r\epsilon D)\bigr)
&\simeq
\omega_{X_{T'}/T'}^{[r]}\otimes\OO_{X_{T'}}(r\epsilon D_{T'})
\end{align*}

for every $T'\to T$ and every positive $r$ divisible by $q$, with these sheaves flat over the base.
Choose $m$ divisible by $q$ such that

\begin{align*}
\mathcal L_{\epsilon,m}(D)
&=\omega_{X/T}^{[m]}\otimes\OO_X(m\epsilon D)
\end{align*}

is invertible.
Here $\omega^{[m]}=(\omega^{\otimes m})^{**}$.

Let $\mathcal D^{\mathrm{slc}}_{\epsilon,m}$ be the subfunctor of these admissible families for which every geometric pair $(X_t,\epsilon D_t)$ is semi-log-canonical.
For a fibre with normalization $\nu:X^\nu\to X$ and conductor divisor $B^\nu$, this means that $K_X+\epsilon D$ is $\QQ$-Cartier and $(X^\nu,B^\nu+\epsilon D^\nu)$ is log canonical.
The stable-pair subfunctor is

\begin{align*}
\mathcal D^{\mathrm{KSBA}}_{\epsilon,m}
&=
\mathcal D^{\mathrm{slc}}_{\epsilon,m}
\times_{\mathcal{P}\!ic_{\pi}}
\mathcal{P}\!ic^{\mathrm{amp}}_{\pi}.
\end{align*}

Both vertical maps in the Cartesian square are $\mathcal L_{\epsilon,m}$:

\begin{center}
\input{figures/ksba-divisors.tikz}
\end{center}

Its geometric fibres are stable pairs: $K_X+\epsilon D$ is $\QQ$-Cartier and ample, and $(X,\epsilon D)$ is semi-log-canonical. [@AE23b, Section 6B]
Replacing $m$ by a positive multiple tensors $\mathcal L_{\epsilon,m}$ by a positive power and leaves its ample locus unchanged.
For a K3 surface, $K_X\sim0$ gives $K_X+\epsilon D\sim_{\QQ}\epsilon D$.

## The fixed-degree K3 problem

Fix $d\in\ZZ_{>0}$.
Let $\mathcal F_{2d}^{\mathrm{sm}}$ denote smooth K3 surfaces with a primitive ample polarization of square $2d$, and let $\mathcal F_{2d}$ denote the corresponding stack of ample-polarized K3 surfaces with at worst ADE singularities.
Let $\mathcal F_{2d}^{q}$ denote the smooth quasipolarized version, with primitive big and nef polarization.
We use roman $F$ for their coarse spaces.

The smooth quasipolarized stack is nonseparated; its ADE contraction is separated and preserves periods. [@AE25, Section 2; @AE23b, Theorem 2.11 and Remark 2.12]

### Canonical polarizing divisors

Fix an integer $N\in\ZZ_{>0}$.
For a polarized surface $(X,L)$, a divisor $R\in|NL|$ has square $2dN^2$.
Over smooth quasipolarized moduli, the relative linear system has fibers $|NL|$.
For a smooth K3 with $L$ big and nef, vanishing and Riemann--Roch give

\begin{align*}
h^0(X,NL)&=dN^2+2,
\qquad |NL|\simeq\PP^{dN^2+1}.
\end{align*}

The relative pushforward is locally free with this rank.
The projectivized linear system descends from the Picard-polarized gerbe to $\mathcal F_{2d}^{q}$: tensoring $L$ by a line bundle pulled back from the base leaves that projectivization unchanged. [@AE23b, Section 6A]

::: {.definition #def:canonical-polarizing-divisor title="A canonical polarizing divisor"}

A *canonical choice of polarizing divisor* is a rational section of the relative linear system of $NL$.
Its domain is a dense open substack $U$ of the relevant K3 moduli problem, and its value is a divisor $R_X\in|NL|$, compatible with isomorphisms and base change. [@AE23b, Definition 6.1]

:::

Over the common smooth ample open $U$, write $\mathcal P_{N,2d}|_U$ for this relative linear system and $s_R$ for its chosen section.

\begin{center}
\input{figures/canonical-divisor.tikz}
\end{center}

Fix a rational coefficient $0<\epsilon\leq\epsilon_0(2dN^2)$ as in the bounded-degree stable K-trivial pair construction.
The resulting stable K-trivial pairs have Gorenstein surface $X$ with $\omega_X\simeq\OO_X$, an effective ample Cartier divisor $R$ of fixed square, and semi-log-canonical pair $(X,\epsilon R)$. [@AE23b, Definitions 6.4--6.6]

## The rational-curve divisor

On a suitable dense open $U\subset\mathcal F_{2d}^{q}$, all rational curves in $|L|$ are irreducible and nodal, and there are finitely many of them.
Define

\begin{align*}
R_X^{\mathrm{rc}}&=
\sum_{G\in|L|,\ G\ \mathrm{rational}}G.
\end{align*}

Every automorphism of $(X,L)$ permutes this finite set of curves, hence fixes its sum.
The generic count and its behavior in families give a canonical choice of divisor in a fixed multiple of $L$. [@AE23b, Theorem 10.2 and Definition 10.3]

By adjunction, any integral member of $|L|$ has arithmetic genus

\begin{align*}
p_a(G)&=1+\frac{L^2}{2}=d+1.
\end{align*}

Consequently a nodal rational member has $d+1$ nodes.

### The primitive curve-counting formula

::: {.theorem #thm:primitive-rational-curve-count title="The primitive rational-curve count"}

For the degree convention $L^2=2d$, the number $n_d$ of rational curves on the generic locus is

\begin{align*}
n_d           &=[q^d]\,\Delta(q)^{-1},
\\
\Delta(q)^{-1}&=q^{-1}\prod_{k\geq1}(1-q^k)^{-24}
=\eta(\tau)^{-24},\qquad q=e^{2\pi i\tau}.
\end{align*}

In particular,

\begin{align*}
\Delta(q)^{-1}   &=q^{-1}+24+324q+3200q^2+\cdots,
\\
R_X^{\mathrm{rc}}&\in|n_dL|,
\qquad n_1=324,\qquad n_2=3200.
\end{align*}

[@BL00, Theorem 1.1, pp. 371--372; @AE23b, Theorem 10.2]

:::

The indexing agrees directly with the published convention

\begin{align*}
F_g(q)&=\sum_{n\geq0}N_g(n)q^{g+n-1}.
\end{align*}

For genus zero and square $2d$, the relation $d=g+n-1$ gives $n=d+1$, so $F_0=\Delta^{-1}$ and $n_d=[q^d]F_0$.
The terms $q^{-1}$ and $24$ correspond to square $-2$ and square $0$ in the extended series. [@BL00, Theorem 1.1, pp. 371--372]

### Specialization and reduced virtual multiplicities

Let $\overline{\mathcal M}_{0,0}(X,L)$ be the proper Deligne--Mumford stack of stable maps $f:T\to X$ from connected nodal curves of arithmetic genus zero with $f_*[T]=c_1(L)$.
Such a domain is a tree of rational components.
Its image is an effective cycle whose components are rational; that cycle need not be irreducible or reduced.

The ordinary expected dimension is

\begin{align*}
\operatorname{vdim}\overline{\mathcal M}_{0,0}(X,L)
&=(\dim X-3)(1-0)+c_1(T_X)\cdot L=-1.
\end{align*}

The reduced obstruction theory removes the one-dimensional obstruction associated with the K3 holomorphic two-form and provides a virtual class of dimension zero.
The construction is applied within the polarized deformation problem, where the class remains algebraic. [@AE23b, Section 10A]

::: {.lemma #lem:stable-map-image-rigidity title="Rigidity of the image cycle"}

The image cycle of a genus-zero stable map to a fixed smooth K3 surface is constant on each connected component of the stable-map space. [@AE23b, Lemma 10.5]

:::

::: {.proof title="Proof"}

If the image cycle moved, some irreducible rational component would sweep out the surface.
After restricting to a curve in the parameter space and normalizing the relevant family, this would yield a generically finite dominant map from a ruled surface to the K3 surface.
In characteristic zero, the pullback of the nonzero holomorphic two-form would be nonzero.
A ruled surface has no such form: locally over its base, a two-form would require a holomorphic one-form along the $\PP^1$ fibers, which does not exist.
This contradiction shows that the image cycle cannot move.
The same argument applies after passing to a local parameter space for stable maps, so the cycle is constant on connected components.

:::

For an effective rational cycle $G\in|L|$, let $\mathcal M_G(X)$ denote the union of connected components having image cycle $G$.
Define

\begin{align*}
n_G&=\deg_{\mathcal M_G(X)}
[\overline{\mathcal M}_{0,0}(X,L)]^{\mathrm{vir,red}}.
\end{align*}

::: {.theorem #thm:rational-curve-divisor-specialization title="The rational-curve divisor on special fibers"}

For a smooth primitively quasipolarized K3 surface $(X,L)$, the canonical rational-curve divisor extends by

\begin{align*}
R_X^{\mathrm{rc}}&=\sum_G n_GG,
\\
n_G              &\in\ZZ_{\geq0},
\qquad \sum_Gn_G=n_d,
\qquad R_X^{\mathrm{rc}}\in|n_dL|.
\end{align*}

The sum is over rational image cycles in $|L|$.
On the generic locus these cycles are irreducible and nodal and their weights equal one.
Some possible cycles on a special surface can have weight zero. [@AE23b, Definition 10.6, Proposition 10.7, and Remark 10.8]

:::

The comparison uses a polarized one-parameter deformation to a generic surface and the relative reduced obstruction theory.
Rigidity makes the decomposition according to image cycles meaningful; the relative virtual class identifies the special contribution with the total contributions of the generic curves specializing to it.

## Recognizability and Kulikov degenerations

A *Kulikov model* of a K3 degeneration is a proper flat family $\mathcal X\to(C,0)$ with smooth total space, trivial relative canonical class, and reduced normal-crossings central fiber with Kähler components.
*Type I* has a smooth central K3; *Type II* has double curves but no triple points; *Type III* has triple points. [@AE23b, Definition 3.1 and Theorem 3.2]

Fix a quasipolarized or lattice-polarized K3 moduli problem with its prescribed positivity datum, and let $U$ be the domain of a canonical generic divisor $R$.

::: {.definition #def:recognizable-divisor title="Recognizability"}

The divisor choice $R$ is *recognizable* if, for every quasipolarized Kulikov central fiber $X_0$ of Type I, II, or III in the specified moduli problem, there is a divisor $R_0\subset X_0$ such that every compatible quasipolarized Kulikov smoothing $\mathcal X\to(C,0)$ with punctured base mapping to $U$ satisfies

\begin{align*}
\lim_{t\to0}R_{X_t}&\in\operatorname{Aut}^{0}(X_0)\cdot R_0,
\end{align*}

where the limit is the flat limit on that model. [@AE23b, Definition 6.2]

:::

Type I recognizability already extends the rational section to the smooth quasipolarized moduli problem.
One tests it on curves through a missing point and uses uniqueness of the limiting divisor together with normality to extend the section. [@AE23b, Proposition 6.3]

### Limiting rational cycles

Begin with a Kulikov family and a flat family of irreducible rational curves on its punctured fibers.
Suppose the central image cycle contains no singular strata.
After the finite base change and resolution required by the degeneration construction, the central cycle has the form

\begin{align*}
G_0&=f_*[T],\qquad f:T\longrightarrow X_0,
\end{align*}

where $T$ is a tree of rational curves and $f$ is a *predeformable stable map*.
At a node mapping to a double curve, the branches lying on opposite components have equal contact orders.
No component is mapped into the double locus. [@AE23b, Lemma 10.12 and Definition 10.13]

For a family of these maps on a fixed Kulikov surface with fixed combinatorial type, the image cycle is constant. [@AE23b, Lemma 10.14]

::: {.theorem #thm:rational-curve-recognizability title="Recognizability of the rational-curve divisor"}

For every $d>0$, the canonical rational-curve divisor on the degree-$2d$ K3 moduli problem is recognizable. [@AE23b, Theorem 10.11]

:::

## The stable-pair closure and its period description

A canonical divisor $R\in|NL|$ on an open $U$ gives a morphism to the bounded stable-pair problem with degree $e=2dN^2$ and the fixed small coefficient $\epsilon$.
Let $\mathcal P_{N,2d}$ denote the stack of pairs $(X,R)$ with $X$ an ample-polarized ADE K3 and $R\in|NL|$.
Let $\overline{\mathcal P}_{N,2d}$ denote its closure in the corresponding stable K-trivial pair stack.
Define

\begin{align*}
\overline{\mathcal F}_{2d}^{\,R}&=
\overline{\operatorname{im}(U\longrightarrow\mathcal P_{N,2d})}
\ \subset\ \overline{\mathcal P}_{N,2d}.
\end{align*}

Use the domain $U$ in the ADE stack, and write $\overline F_{2d}^{\,R}$ for the coarse space of this closure. [@AE23b, Definitions 6.8--6.11 and Remark 6.10]

::: {.theorem #thm:ksba-compactification-k3 title="The canonical stable-pair compactification"}

If $R$ is recognizable, $\overline{\mathcal F}_{2d}^{\,R}$ contains $\mathcal F_{2d}$ as an open substack, and $\overline F_{2d}^{\,R}$ is projective. [@AE23b, Proposition 6.12 and Theorem 6.13]

:::

### Semifans and semitoroidal compactifications

Set $T=T_{2d}$, $D=\mathbb D_h^+$, $\Gamma=\Gamma_h$, and $F=\Gamma\backslash D$.
More generally, the same construction applies to the selected type-IV component for a lattice of signature $(2,n)$.
Rational boundary components correspond to primitive isotropic sublattices: a rank-one lattice $I=\ZZ\delta$ gives a Type III boundary point, and a rank-two lattice $J$ gives a Type II upper half-plane.
Their arithmetic quotients are respectively the zero-dimensional cusps and modular-curve cusps of the Baily--Borel compactification $\overline F^{\mathrm{BB}}$. [@AE23b, Definitions 5.3 and 5.5 and Theorem 5.4]

For $I=\ZZ\delta$, put $K_\delta=I^\perp/I$, of signature $(1,n-1)$.
The chosen component $D$ determines a positive cone $C_\delta\subset K_{\delta,\RR}$.
Its *rational closure* $C_\delta^+$ consists of $C_\delta$, the rational isotropic boundary rays, and the origin.
A *$\Gamma$-admissible fan* assigns a rational polyhedral fan $\Psi_\delta$ with support $C_\delta^+$ to every such cusp.
The collection is $\Gamma$-invariant, has finitely many $\Gamma$-orbits of cones, is closed under faces and intersections, and is locally finite inside $C_\delta$.
Local finiteness at the isotropic boundary rays is not required. [@AE23b, Definitions 5.8--5.9]

A *semifan* $\Phi$ retains these incidence, support, invariance, and finiteness conditions, but allows cones that are only rationally polyhedral locally in $C_\delta$, rather than globally finitely generated.
There is an additional compatibility condition at every Type II cusp.
Write $J=\ZZ\delta\oplus\ZZ\lambda$.
The cones incident to the ray $\RR_{\geq0}\lambda$ induce a periodic polyhedral tiling $\Phi_{\delta,J}$ of $(J^\perp/J)_\RR$, obtained on a horosphere at that ray in $\PP C_\delta$.
Its tiles must be inverse images of bounded polytopes under

\begin{align*}
(J^\perp/J)_\RR&\longrightarrow
(J^\perp/J)_\RR/H_{J,\delta,\RR},
\end{align*}

where $H_{J,\delta}\subset J^\perp/J$ is primitive.
Compatibility requires a single $H_J=H_{J,\delta}$ independent of the primitive vector $\delta\in J$.
This is the condition that the adjacent Type III descriptions contract the same directions at their common Type II cusp. [@AE23b, Construction 5.10 and Definition 5.11]

The compactification can be constructed using a $\Gamma$-admissible rational polyhedral refinement $\Psi$ of $\Phi$.
First construct $\overline F^{\,\Psi}$ toroidally.
For a sufficiently small punctured horoball neighborhood $N_I$ of a cusp, quotient by the integral unipotent subgroup $U_I$ of its stabilizer.
At a rank-one cusp this embeds in a torus; take its closure in the toric variety specified by $\Psi_\delta$, and then quotient by the residual arithmetic stabilizer.
At a rank-two cusp, fill the punctured disk bundle over the corresponding family of abelian varieties.
Glue these charts to $F$ along their common open subsets.
The periodic horospherical tilings give the Mumford degenerations identifying the Type II and III charts on their overlaps. [@AE23b, Theorem 5.7 and Construction 5.10]

To pass to $\overline F^{\,\Phi}$, coarsen the toroidal boundary by the quotient maps prescribed by $\Phi$.
For a cone $\sigma\subset C_\delta^+$ meeting $C_\delta$, write

\begin{align*}
K_{\delta,\sigma}&=
K_\delta/(K_\delta\cap\operatorname{span}_{\RR}\sigma).
\end{align*}

Its Type III stratum is a finite quotient of $K_{\delta,\sigma}\otimes\CC^*$.
For a refining cone $\tau\in\Psi_\delta$ meeting $C_\delta$, let $\sigma$ be the smallest cone of $\Phi_\delta$ containing $\tau$.
The $\tau$-stratum then maps to the $\sigma$-stratum through the natural quotient $K_{\delta,\tau}\to K_{\delta,\sigma}$ [@Loo02, Lemma 6.6].
At a Type II cusp $J$, the boundary over an elliptic curve $E$ is obtained by contracting the abelian subgroup $H_J\otimes E$ of $(J^\perp/J)\otimes E$, followed by the finite arithmetic quotient.
These contractions are glued using the same cusp charts; independence of $H_J$ makes their Type II and III restrictions agree.
The semitoroidal construction proves that this quotient exists as a normal compactification, is independent of the chosen refinement, and has these boundary strata and morphisms. [@AE23b, Theorem 5.13]

Thus refinement gives morphisms restricting to the identity on $F$,

\begin{align*}
\overline F^{\,\Psi}&\longrightarrow
\overline F^{\,\Phi}\longrightarrow\overline F^{\mathrm{BB}}.
\end{align*}

Ordinary fans have $H_J=0$ and recover toroidal compactifications.
The coarsest decomposition has $H_J=J^\perp/J$ and recovers Baily--Borel.
Conversely, every normal compactification between some toroidal compactification and Baily--Borel is semitoroidal. [@AE23b, Example 5.12 and Theorem 5.14]

::: {.theorem #thm:semitoroidal-normalization title="Semitoroidal normalization"}

A recognizable divisor determines a unique semifan $\Phi_R$ for which

\begin{align*}
\bigl(\overline F_{2d}^{\,R}\bigr)^{\nu}
&\simeq\overline F_{2d}^{\,\Phi_R},
\end{align*}

where the left side is the normalization of the coarse stable-pair compactification and the right side is the corresponding semitoroidal compactification of the arithmetic period space.
The result also applies to the specified lattice-polarized moduli problems. [@AE23b, Theorem 9.1]

:::

\begin{center}
\input{figures/compactification.tikz}
\end{center}

## Factorization and canonical-divisor questions

Given a functorial K3 construction $\kappa:\mathcal M_{\mathcal V}\to\mathcal F_{K3}^{\mathrm{alg}}$ over $\CC$, does it admit either lift

\begin{center}
\begin{tikzcd}[row sep=large, column sep=large]
& BF_{K3,2d}^{\mathrm{line}}\arrow[d]\\
\mathcal M_{\mathcal V}\arrow[ur,dashed,"\widetilde\kappa"]
\arrow[r,"\kappa"']&\mathcal F_{K3}^{\mathrm{alg}}
\end{tikzcd}
\qquad
\begin{tikzcd}[row sep=large, column sep=large]
& BF_{K3,S}^{\mathrm{coh}}\arrow[d]\\
\mathcal M_{\mathcal V}\arrow[ur,dashed,"\widetilde\kappa_S"]
\arrow[r,"\kappa"']&\mathcal F_{K3}^{\mathrm{alg}}\,?
\end{tikzcd}
\end{center}

Does the cohomological lift admit a Picard lift through $c_1$?

For the original universal family $\pi:\mathcal E_{\mathcal V}\to\mathcal M_{\mathcal V}$, does there exist a section

\begin{align*}
R:\mathcal M_{\mathcal V}
&\longrightarrow
\operatorname{CDiv}^{+,\mathrm{amp}}_{\pi}
\end{align*}

whose stable pairs extend to a proper compactification

\begin{align*}
\mathcal M_{\mathcal V}
&\hookrightarrow\overline{\mathcal M}_{\mathcal V}^{\,R}\,?
\end{align*}

For primitively polarized K3 surfaces, $R^{\mathrm{rc}}$ is such a canonical choice, and its recognizable limits give
$(\overline F_{2d}^{\,R^{\mathrm{rc}}})^\nu
\simeq\overline F_{2d}^{\,\Phi_{R^{\mathrm{rc}}}}$. [@AE23b, Theorems 9.1 and 10.11]
