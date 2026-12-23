---
title: "K3 moduli: families, periods, and canonical divisors"
author:
  - name: D. Zack Garza
date: December 2026
lang: en
link-citations: true
colorlinks: true
---

# Moduli organization

## Classifying objects

Let $F\in\operatorname{Fun}(\mathcal B,\mathcal D)$ and $y\in\mathcal D$. The construction
\[
\int_{\mathcal B}^{y}F
:=
\left\{
(x,p)\ \middle|\
\begin{aligned}
x&\in\mathcal B,\\
p&:y\longrightarrow F(x)
\end{aligned}
\right\}
\]
has projection

\begin{tikzcd}[row sep=small, column sep=huge, ampersand replacement=\&]
\displaystyle\int_{\mathcal B}^{y}F \arrow[d]
\& (x,p)\arrow[d,mapsto]\\
\mathcal B \& x.
\end{tikzcd}

Its fibres are
\[
\begin{aligned}
\left(\int_{\mathcal B}^{y}F\right)_x
&\simeq\operatorname{Map}_{\mathcal D}(y,F(x)),\\
\left(\int_{\mathcal B}^{*}F\right)_x
&\simeq F(x)^\simeq
\qquad(\mathcal D=\operatorname{Cat}_\infty).
\end{aligned}
\]
Usually $y=*$ is terminal; write $BF:=\int_{\mathcal B}F$.

For a presheaf $F:\mathcal B^{\mathrm{op}}\to\operatorname{Grpd}_\infty$, the classifying formula is
\[
\begin{aligned}
\operatorname{Map}_{\operatorname{RFib}(\mathcal B)}
  (\mathcal B_{/T},BF)
&\simeq F(T),\\
\operatorname{RFib}(\mathcal B)
&\simeq\operatorname{Fun}(\mathcal B^{\mathrm{op}},
                         \operatorname{Grpd}_\infty).
\end{aligned}
\]
When $BF$ is represented in $\mathcal B$, this is $F(T)\simeq\operatorname{Map}_{\mathcal B}(T,BF)$ [@Lur09a, Proposition 5.1.1.1; @Lur18c, Proposition 8.3.1.3].
For a family problem, the represented classifying correspondence is
\[
\left\{
\begin{matrix}Y\\\downarrow\\T\end{matrix}
\in
\underbrace{\operatorname{Map}_{\mathcal D}(*,F(T))}
_{\text{fibre type}}
\right\}
\simeq\operatorname{Map}_{\mathcal B}(T,BF).
\]

## Torsors and quotients

For a group scheme $G$, the torsor functor is
\[
\begin{aligned}
F_G:\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\begin{matrix}P\\\downarrow\\T\end{matrix}
\ \right|\ P\to T\text{ a }G\text{-torsor}
\right\}^{\simeq},
\end{aligned}
\qquad
BF_G=\operatorname{Bun}_G.
\]
Thus $\operatorname{Map}_{\mathrm{St}_\infty}(T,\operatorname{Bun}_G)\simeq F_G(T)$.

For a $G$-space $X$, the quotient is defined by the span

\input{figures/quotient-span.tikz}

The two legs lie respectively in $\operatorname{Tors}_G(T)$ and
$\operatorname{Map}_{G\text{-}\mathrm{St}}(P,X)$ [@stacks-04WM].

## Families and Picard data

Let $\mathcal C$ be a class of varieties. The ordinary algebraic-family construction is
\[
\begin{aligned}
F_{\mathcal C}^{\mathrm{alg}}:
\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\begin{matrix}X\\\downarrow\\T\end{matrix}
\ \right|\
\begin{array}{l}
X\text{ an algebraic space},\\
X\to T\text{ flat and finitely presented},\\
X_{\bar t}\in\mathcal C\text{ for every geometric }\bar t
\end{array}
\right\}^{\simeq}.
\end{aligned}
\]
The derived proper-family construction is
\[
\begin{aligned}
F_{\mathcal C}^{\mathrm{prop}}:
\mathrm d\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\begin{matrix}\widetilde T\\\downarrow\\T\end{matrix}
\ \right|\
\begin{array}{l}
\widetilde T\in\mathrm d\operatorname{AlgSp}_{/T},\\
\widetilde T\to T\text{ proper, flat, finitely presented},\\
\widetilde T\times_T k\in\mathcal C
\quad\forall\,\operatorname{Spec}k\to T,\quad k=\bar k
\end{array}
\right\}^{\simeq}.
\end{aligned}
\]
Write $F_{\mathcal C}:\mathrm d\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}\to\operatorname{Grpd}_\infty$ for the derived variant with separated, flat, finitely presented families. Here $(-)^\simeq:\operatorname{Cat}_\infty\to\operatorname{Grpd}_\infty$ is the core.

For $X\to S$ and $T\in\mathrm d\operatorname{Sch}_{/S}$, set
\[
\begin{aligned}
\operatorname{Pic}_{X/S}(T)
&:=\operatorname{Map}_{\mathrm d\mathrm{St}}
       (X_T,B\mathbb G_m),\\
\operatorname{Pic}^{\mathrm{amp}}_{X/S}(T)
&:=
\left\{
\left.\mathcal L\in\operatorname{Pic}_{X/S}(T)\ \right|\
\mathcal L|_{\tau_0(X_T)}
\text{ ample over }\tau_0(T)
\right\},\\
\tau_0(\operatorname{Spec}A)&:=\operatorname{Spec}(\pi_0A).
\end{aligned}
\]
The polarized class $\mathcal C^p$ retains this ample Picard datum.

::: {.question #q:family-stack}
Establish $F_{\mathcal C}\in\mathrm{St}_\infty$.
:::

## The universal family

For $p:T\to BF_{\mathcal C}$ corresponding to $X_p\to T$, define the total universal object through the relative representables:

\begin{tikzcd}[ampersand replacement=\&, row sep=large, column sep=huge]
\displaystyle
EF_{\mathcal C}:=
\int_{p\in\operatorname{El}(BF_{\mathcal C})}h_{X_p/T}
\arrow[d,"\pi"]
\\
\displaystyle BF_{\mathcal C}:=\int_{\mathrm d\operatorname{Sch}}F_{\mathcal C}.
\end{tikzcd}

Its objects over $T$ include a section:

\input{figures/universal-section.tikz}

The classifying correspondence and its universal square are
\[
\begin{aligned}
F_{\mathcal C}(T)&\simeq
\operatorname{Map}_{\mathrm d\mathrm{St}}(T,BF_{\mathcal C}),\\
X_p&\longleftrightarrow p,
\end{aligned}
\qquad
X_p\simeq T\times_{BF_{\mathcal C}}EF_{\mathcal C}.
\]

\begin{center}
\input{figures/universal-family.tikz}
\end{center}

# Hodge data and periods

## Decompositions and flags

Let $\mathcal L_{\mathrm{Hdg}}$ be the groupoid of triples $(L,w,\vec a)$, where $w\ge0$, $L=(L,\beta)$ is an integral lattice with nondegenerate $(-1)^w$-symmetric form, and $\vec a=(a_0,\ldots,a_w)$ consists of nonnegative integers satisfying
\[
a_p=a_{w-p},\qquad \sum_{p=0}^w a_p=\operatorname{rank}L.
\]
Arrows are invertible lattice isometries preserving $w$ and $\vec a$. Put $s_w=(-1)^{w(w-1)/2}$. The Hodge construction is
\[
\begin{aligned}
\operatorname{Hodge}:
\mathcal L_{\mathrm{Hdg}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
(L,w,\vec a)&\longmapsto
\left\{
\left.
L_{\CC}=\bigoplus_{p=0}^{w}L_{\CC}^{p,w-p}
\ \right|\
\begin{array}{rl}
(1)&\dim L_{\CC}^{p,w-p}=a_p,\\
(2)&\overline{L_{\CC}^{p,w-p}}=L_{\CC}^{w-p,p},\\
(3)&\beta(L_{\CC}^{p,w-p},L_{\CC}^{q,w-q})=0
      \quad(p+q\ne w),\\
(4)&s_w i^{2p-w}\beta(v,\bar v)>0
      \quad(0\ne v\in L_{\CC}^{p,w-p})
\end{array}
\right\}.
\end{aligned}
\]
The isometry $g:L\to L'$ acts by sending every summand to its image under $g_{\CC}$; this preserves the four conditions, including (4) since $g$ is real and preserves $\beta$.

The restriction to isometries is essential. At weight zero with $a_0=1$, the inclusion $(\ZZ,\langle1\rangle)\hookrightarrow(\ZZ^2,\langle1\rangle\perp\langle1\rangle)$ is a form-preserving embedding, but the Hodge locus of the source is a point and that of the target is empty because of the rank condition. There is no map between these loci in that direction.

## Positivity for the cup-product form

Extend $\beta$ complex bilinearly. The expression in (4) is real since
\[
\overline{\beta(v,\bar v)}=\beta(\bar v,v)=(-1)^w\beta(v,\bar v),
\qquad
\overline{i^{2p-w}}=(-1)^w i^{2p-w}.
\]
In particular,
\[
s_w i^{2p-w}=
\begin{cases}
(-1)^p,&w\text{ even},\\
(-1)^{p+1}i,&w\text{ odd}.
\end{cases}
\]
For a compact Kähler $n$-fold with Kähler form $\omega$ and $w\le n$, take the unsigned Lefschetz pairing $\beta(\alpha,\gamma)=\int_X\alpha\wedge\gamma\wedge\omega^{n-w}$. The Hodge–Riemann bilinear relations give, for a nonzero primitive harmonic form $\alpha$ of type $(p,w-p)$,
\[
s_w i^{2p-w}\beta(\alpha,\bar\alpha)=(n-w)!\|\alpha\|^2>0
\]
([Schnell, Complex Manifolds, Class 18](https://www.math.stonybrook.edu/~cschnell/mat545/class18.pdf#page=6), Theorem 18.15). Thus the original middle-degree cup-product pairing needs no change. In weight two, the signs on $H^{2,0},H^{1,1},H^{0,2}$ are respectively $+,-,+$.

## The equivalent flag presentation

The increasing flag is
\[
0\subseteq
\underbrace{L_{\CC}^{0,w}}_{F_0}
\subseteq
\underbrace{L_{\CC}^{0,w}\oplus L_{\CC}^{1,w-1}}_{F_1}
\subseteq\cdots\subseteq
\underbrace{\bigoplus_{j=0}^{w}L_{\CC}^{j,w-j}}_{F_w=L_{\CC}},
\]
with
\[
\begin{aligned}
\dim F_p&=\sum_{j=0}^{p}a_j,\\
L_{\CC}&=F_p\oplus\overline{F_{w-p-1}},\\
F_p^\perp&=F_{w-p-1}.
\end{aligned}
\]
Here $F_{-1}=0$, and the conditions hold for $0\le p\le w$. Positivity for the flag is
\[
s_w i^{2p-w}\beta(v,\bar v)>0
\qquad(0\ne v\in F_p\cap\overline{F_{w-p}}).
\]

## Equivalence of decompositions and flags

From a decomposition, set $F_p=\bigoplus_{j\le p}L_{\CC}^{j,w-j}$. Conjugation gives the complementary flag condition. Orthogonality of the summands gives $F_{w-p-1}\subseteq F_p^\perp$; nondegeneracy and $a_j=a_{w-j}$ give equality by dimension.

Conversely, define
\[
H^{p,w-p}:=F_p\cap\overline{F_{w-p}}.
\]
The complementary flag condition in degree $p-1$ (or $F_{-1}=0$ when $p=0$) gives
\[
F_p=F_{p-1}\oplus H^{p,w-p}.
\]
Iteration gives the decomposition and its dimensions. Conjugation interchanges $H^{p,w-p}$ and $H^{w-p,p}$. If $p+q<w$, then $H^{q,w-q}\subseteq F_{w-p-1}=F_p^\perp$; if $p+q>w$, apply this argument to the conjugate summands. The flag inequality is exactly (4) on the recovered summands.

The two operations are inverse: for a given decomposition the intersection recovers precisely the $p$-th summand, and for a given flag the direct sums recover $F_p$. Both commute with the complexification of any arrow in $\mathcal L_{\mathrm{Hdg}}$, which commutes with conjugation, sums, and intersections. They are continuous on these subspace loci of fixed dimensions (sum and intersection of constant rank), giving the same parameter space in $\operatorname{Grpd}_\infty$.

Equivalently, let $C$ act on $H^{p,w-p}$ by $i^{2p-w}$. The form $h(v,z)=s_w\beta(Cv,\bar z)$ is Hermitian: different Hodge summands are orthogonal for $h$, and on each summand Hermitian symmetry follows from the parity identities above. Condition (4) is exactly positive definiteness of $h$.

## Period domains and arithmetic quotients

For a reference flag $F_\bullet^\circ$ satisfying these conditions, put
\[
\begin{aligned}
G(\CC)&=O(L_{\CC})^\circ,&
P&=\operatorname{Stab}_{G(\CC)}(F_\bullet^\circ),\\
D(F_\bullet^\circ):=G(\RR)\cdot F_\bullet^\circ
&\subseteq G(\CC)/P
\subseteq\operatorname{Flag}_{\vec a}(L_{\CC}).
\end{aligned}
\]
Here $O$ denotes the isometry group of $\beta$ also in odd weight, and $G(\RR)$ is the real subgroup of $G(\CC)$.
The full real isometry group $O(L_{\RR})$ acts transitively on the nonempty Hodge locus. To map one decomposition to another, choose $h$-orthonormal bases on one summand of each conjugate pair and use their conjugates on the other; for a middle summand, choose real orthonormal bases for the positive form $s_w\beta$. The resulting complex linear map commutes with conjugation and preserves $\beta$, since the complementary pairings are determined by $h$ and the fixed phase on each summand. Thus it is the complexification of a real isometry.

The orbit $D(F_\bullet^\circ)$ under $G(\RR)=O(L_{\RR})\cap G(\CC)$ may be strictly smaller. The full Hodge locus is $O(L_{\RR})\cdot F_\bullet^\circ$, whose arithmetic quotient is
\[
B\operatorname{Hodge}(L,w,\vec a)
:=
[O(L)\backslash\operatorname{Hodge}(L,w,\vec a)],
\qquad
O(L):=\{g\in\operatorname{Aut}_{\ZZ}(L):g^*\beta=\beta\}.
\]
To restrict the arithmetic action to a chosen orbit, use its setwise stabilizer in $O(L)$, not necessarily all of $O(L)$.

## A disconnected orthogonal flag locus

Take $L=\ZZ^2$ with Gram matrix $2I_2$, weight $2$, and Hodge numbers $(1,0,1)$. Its isotropic complex lines are
\[
\ell_\pm=\CC(e_1\pm i e_2),\qquad
\beta(e_1\pm i e_2,e_1\mp i e_2)=4.
\]
They are complementary conjugates. Either choice $H^{0,2}=\ell_\pm$, $H^{2,0}=\ell_\mp$, $H^{1,1}=0$ satisfies all four conditions, with flag $F_0=F_1=\ell_\pm$, $F_2=L_{\CC}$. In the isotropic basis an isometry either preserves both lines, with matrix $\operatorname{diag}(a,a^{-1})$, or exchanges them, with an antidiagonal matrix of determinant $-1$. Hence $SO(2,\CC)$ fixes each flag, so the chosen orbit is a singleton. The integral isometry $\operatorname{diag}(1,-1)$ in the original basis exchanges the two flags. This proves why the full arithmetic action need not restrict to an individual orbit. Both the rank obstruction and this orbit obstruction are recorded in [the mathematical audit of issue 954](https://github.com/dzackgarza/research/issues/954#issuecomment-7652700556).

For the middle cohomology of an oriented $2n$-manifold, $\beta$ is $(-1)^n$-symmetric. A unimodular alternating lattice of rank $m$ has $O(L)\simeq\operatorname{Sp}_{m}(\ZZ)$ after choosing a symplectic basis.

::: {.question #q:general-period-comparison}
For the family problem, construct the period comparison

\begin{tikzcd}[ampersand replacement=\&, row sep=large, column sep=small]
\operatorname{fib}(f)\arrow[r]
\&BF_{\mathcal C}\arrow[r,"f"]
\&B\operatorname{Hodge}(L,w,\vec a)\arrow[r]\arrow[d,dashed,"?"]
\&\operatorname{cof}(f)\\
\&\&\operatorname{Flag}_{\vec a}(L_{\CC})\&
\end{tikzcd}

and a compactification $BF_{\mathcal C}\hookrightarrow\overline{BF}_{\mathcal C}$ by a proper stack. The displayed flag comparison requires the marking data to be specified.
:::

## Complex structures and the elliptic example

For an oriented smooth manifold $M$ of K3 type, the complex-structure construction is
\[
\mathcal J(M):=
\left\{
\left.
J\in\operatorname{End}(H^0(T_M))
\ \right|\
\begin{array}{l}
J^2=-\operatorname{id},\\
N_J=0,\\
\exists\,(K3,J_{K3})\text{ a complex K3 surface}:\\
(M,J)\simeq(K3,J_{K3})
\quad\text{as complex manifolds}
\end{array}
\right\}.
\]
Set
\[
\begin{aligned}
\operatorname{Teich}(M)
&:=\operatorname{Diff}^{0}(M)\backslash\mathcal J(M),\\
\operatorname{MCG}(M)
&:=\operatorname{cof}_{\operatorname{Grp}}\bigl(
\operatorname{Diff}^{0}(M)\hookrightarrow\operatorname{Diff}(M)
\bigr).
\end{aligned}
\]
A differentiable marking is represented by a diffeomorphism $M'\to M$.

For the oriented torus $\Sigma_1$ [@FM12, Theorem 2.5, Proposition 10.1, and §10.2; @Hai14a, Definition 3.12, Theorem 3.18, and Appendix B],
\[
\begin{aligned}
\operatorname{Teich}(\Sigma_1)
&\simeq\operatorname{SL}_2(\RR)/\operatorname{SO}_2(\RR)
\simeq\mathfrak H^1,\\
\operatorname{MCG}(\Sigma_1)
&\simeq\operatorname{SL}_2(\ZZ),\\
\mathcal M_{1,1}^{\mathrm{an}}
&\simeq[\operatorname{SL}_2(\ZZ)\backslash\mathfrak H^1].
\end{aligned}
\]
The cubic and Hodge descriptions give
\[
\begin{aligned}
|\OO_{\PP^2}(3)|^{\mathrm{sm}}
&\longrightarrow B\operatorname{Hodge}(\Lambda,1,(1,1)),\\
C&\longmapsto
\bigl(H^1(C;\ZZ)_{\CC}
=H^{1,0}(C)\oplus H^{0,1}(C)\bigr),\\
\mathcal M_{\mathrm{cub}}
&:=[|\OO_{\PP^2}(3)|^{\mathrm{sm}}/\operatorname{Aut}(\PP^2)],\\
D_\Lambda&:=
\{[v]\in\PP(\Lambda_{\CC}):i\beta_\Lambda(v,\bar v)>0\},\\
\Lambda&\simeq
\left(\ZZ^2,\begin{pmatrix}0&-1\\1&0\end{pmatrix}\right).
\end{aligned}
\]
For $w=p=1$, the coefficient in (4) is $i$. Taking $v=(\tau,1)$ gives
\[
\beta_\Lambda(v,\bar v)=\bar\tau-\tau,\qquad
i\beta_\Lambda(v,\bar v)=2\operatorname{Im}\tau>0
\quad\Longleftrightarrow\quad\tau\in\mathfrak H^1.
\]
The line with second coordinate zero has zero pairing with its conjugate and is excluded. Each positive line determines the conjugate $(0,1)$-line and hence the decomposition.

\begin{tikzcd}[ampersand replacement=\&, column sep=large, row sep=large]
D_\Lambda\arrow[r,"\sim"]\arrow[d]
\&\mathfrak H^1\\
B\operatorname{Hodge}(\Lambda,1,(1,1))\&
\end{tikzcd}

The cubic quotient and $\mathcal M_{1,1}$ have the same coarse parameter space; the quotient stacks are different [@Ber16, Propositions 6.1 and 6.4].

In the rank-two example,
\[
\mathfrak H^1=
\left\{
\left.
M\in\operatorname{Mat}_{1\times1}(\CC)
\ \right|\
\begin{array}{l}
M^t=M,\\
\operatorname{Im}(M)>0
\end{array}
\right\}.
\]

# K3 periods and algebraic loci

## Analytic families

The analytic family functor is
\[
\begin{aligned}
F_{K3}^{\mathrm{an}}=F_{K3}^{\mathrm{hol}}:
\operatorname{An}_{\CC}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\begin{matrix}X\\\downarrow\\T\end{matrix}
\ \right|\
\begin{array}{l}
X\to T\text{ proper, holomorphic, and smooth},\\
X_t\text{ diffeomorphic to a K3 for every }t\in T
\end{array}
\right\}^{\simeq}.
\end{aligned}
\]
Write
\[
\mathcal M_{K3}^{\mathrm{an}}:=BF_{K3}^{\mathrm{an}}.
\]
The complex-structure presentation asks for the comparison
\[
BF_{K3}^{\mathrm{an}}
\ \overset{?}{\simeq}\
[\operatorname{MCG}(K3)\backslash\operatorname{Teich}(K3)].
\]

The middle lattice and Hodge numbers are
\[
L_{K3}\simeq\mathrm{II}_{3,19},
\qquad
(h^{2,0},h^{1,1},h^{0,2})=(1,20,1).
\]
Consequently,
\[
\operatorname{Hodge}(L_{K3},2,(1,20,1))=\varnothing:
\qquad
\underbrace{+\ ,\ -\ ,\ +}_{H^{2,0},\,H^{1,1},\,H^{0,2}}
\quad\Longrightarrow\quad
(2,20)\ne(3,19).
\]
The full intersection form is not a polarization: a Kähler class $h\in H^{1,1}(X;\RR)$ has $\beta(h,h)>0$, whereas (4) requires $\beta(h,h)<0$ [@Huy16, Chapter 8, §5.1 and Definition 5.1].
For weight $2n$, define $\operatorname{Hodge}'$ by omitting condition (4) on the middle summand $H^{n,n}$ only, keeping the original lattice and all other conditions.

## The period maps

With the differentiable marking used to identify the cohomology lattice, the period assignment is
\[
\begin{aligned}
\operatorname{Per}:\mathcal J(K3)&\longrightarrow D_{L_{K3}},\\
J&\longmapsto[H^{2,0}(K3,J)].
\end{aligned}
\]
For fixed $J$, the orbit map gives [@Huy16, Chapter 15, Proposition 2.1]
\[
\operatorname{Diff}^{0}(K3)
\hookrightarrow\operatorname{fib}_{\operatorname{Per}(J)}(\operatorname{Per}).
\]
The induced period map is surjective [@Huy16, Chapter 7, Theorems 4.1 and 5.7]:
\[
\begin{aligned}
\operatorname{Teich}(K3)&\twoheadrightarrow D_{L_{K3}},\\
[J]&\longmapsto[H^{2,0}(K3,J)].
\end{aligned}
\]
For a lattice $L$, the quadric and its positive locus are
\[
\begin{aligned}
Q_L&:=
\left\{
[v]\in\PP(L_{\CC})
\ \middle|\
\beta(v,v)=0
\right\},\\
D_L&:=
\left\{
[v]\in Q_L
\ \middle|\
\beta(v,\bar v)>0
\right\}.
\end{aligned}
\]
For $L=L_{K3}$, the line $H^{2,0}=\CC\sigma$ determines the weakened Hodge decomposition:
\[
H^{0,2}=\CC\bar\sigma,\qquad
H^{1,1}=(\CC\sigma\oplus\CC\bar\sigma)^\perp.
\]
Indeed, writing $\sigma=x+iy$ with $x,y$ real, $\beta(\sigma,\sigma)=0$ and $\beta(\sigma,\bar\sigma)>0$ give $\beta(x,x)=\beta(y,y)>0$ and $\beta(x,y)=0$. Their real plane has signature $(2,0)$, and its orthogonal complement has signature $(1,19)$. Conversely (2), (3) and the retained positivity in $\operatorname{Hodge}'$ imply the two equations for $[\sigma]$. Thus $D_{L_{K3}}$ parametrizes precisely $\operatorname{Hodge}'(L_{K3},2,(1,20,1))$.
It has complex dimension $20$. It is the full K3 period domain, rather than a polarized Hodge classifying space or a Hermitian symmetric domain [@Huy16, Chapter 6, Proposition 1.2 and the following paragraph; @AE23b, proof of Proposition 4.13].

For a connected component $\operatorname{Teich}^{\circ}(K3)$, the period diagram is [@Loo20, Theorem 3.1; @Huy16, Chapter 7, Theorems 5.3 and 5.7]

\begin{tikzcd}[ampersand replacement=\&, column sep=huge, row sep=large]
\operatorname{Teich}^{\circ}(K3)
 \arrow[r]\arrow[dd,"\text{forget differentiable marking}"']
\&
\operatorname{Teich}^{\circ}(K3)_{\mathrm{Haus}}
 \arrow[d,"\mathrm{per}","\sim"']\\
\&D_{L_{K3}}\arrow[d]\\
\mathcal J(K3)/\operatorname{Diff}(K3)
 \arrow[r,"\sim","\text{Torelli}"']
\&O^+(L_{K3})\backslash D_{L_{K3}}\\
\mathcal J^{\mathrm{alg}}(K3)/\operatorname{Diff}(K3)
 \arrow[u,hook]\arrow[r,"\sim"]
\&O^+(L_{K3})\backslash D_{L_{K3}}^{\mathrm{alg}}
 \arrow[u,hook]
\end{tikzcd}

Here $\mathrm{Haus}$ denotes Hausdorff reduction; the horizontal Torelli arrows are bijections on isomorphism classes. The further quotient comparison is

\begin{tikzcd}[ampersand replacement=\&, row sep=large, column sep=huge]
O(L_{K3})\backslash D_{L_{K3}}\\
O^+(L_{K3})\backslash D_{L_{K3}}
 \arrow[u,"?"]
 \arrow[r,dashed,"\text{period comparison}"]
\&BF_{K3}^{\mathrm{an}}
\end{tikzcd}


::: {.question #q:k3-period-comparison}
What marking and quotient data make the comparison with
$\operatorname{Hodge}'(L_{K3},2,(1,20,1))$ recover the analytic K3 family problem?
:::

## The Kähler cone and projectivity

For $X=(M,J)$, write
\[
\mathcal K_J:=
\left\{
\left.
[\omega]\in H^2(X;\RR)
\ \right|\
\begin{array}{l}
d\omega=0,\\
\omega(Ju,Jv)=\omega(u,v),\\
\omega(u,Ju)>0\quad\text{for every }u\ne0
\end{array}
\right\}
\subseteq H^{1,1}(X;\RR).
\]
The conditions are imposed on a representative $\omega$ of the class. Writing $\mathcal K_X=\mathcal K_J$, the algebraic moduli locus on complex points is [@Huy16, Chapter 8, Remark 1.3(i) and §5.1]
\[
\begin{aligned}
\mathcal M_{K3}^{\mathrm{alg}}
&:=
\left\{
X\in\mathcal M_{K3}^{\mathrm{an}}
\ \middle|\
X\text{ is algebraic}
\right\}\\
&=
\left\{
X\in\mathcal M_{K3}^{\mathrm{an}}
\ \middle|\
H^2(X;\ZZ)\cap\mathcal K_X\ne\varnothing
\right\}\\
&=
\left\{
\left.
X\in\mathcal M_{K3}^{\mathrm{an}}
\ \right|\
\begin{array}{l}
\exists h\in H^{1,1}(X)\cap H^2(X;\ZZ),\\
\beta(h,h)>0
\end{array}
\right\}.
\end{aligned}
\]
The corresponding complex-structure loci are
\[
\begin{aligned}
\mathcal J^{\mathrm{alg}}(M)
&:=
\left\{
J\in\mathcal J(M)
\ \middle|\
\mathcal K_J\cap H^2(M;\ZZ)\ne\varnothing
\right\},\\
\operatorname{Teich}^{\mathrm{alg}}(M)
&:=
\left\{
[J]\in\operatorname{Teich}(M)
\ \middle|\
\mathcal K_J\cap H^2(M;\ZZ)\ne\varnothing
\right\}.
\end{aligned}
\]
The algebraic period locus and its quotient are
\[
\begin{aligned}
D_L^{\mathrm{alg}}
&:=
\left\{
\left.
[v]\in D_L
\ \right|\
\begin{array}{l}
\exists\,h\in L,\\
\beta(h,h)>0,\\
\beta(h,v)=0
\end{array}
\right\}
=
\bigcup_{\substack{h\in L\\\beta(h,h)>0}}
\bigl(D_L\cap\PP(h^\perp_{\CC})\bigr),\\
D_L^{\mathrm{nonalg}}&:=D_L\setminus D_L^{\mathrm{alg}},
\\
F_L&:=O(L)\backslash D_L,\\
F_L^{\mathrm{alg}}&:=O(L)\backslash D_L^{\mathrm{alg}}.
\end{aligned}
\]
The analytic and algebraic period squares are

\input{figures/period-squares.tikz}


The embedded projective tangent hyperplane to $Q_L$ at $[v]$ is
$\PP(v^\perp_{\CC})$. For the real form of signature $(3,19)$, the null cone is a cone on $S^2\times S^{18}$; its nonvertex points have saddle geometry. The sketch asks whether the indicated tangent-plane interior can avoid rational points.

\begin{center}
\input{figures/projective-locus.tikz}
\end{center}

## Algebraization

Over $\CC$, analytification gives
\[
\begin{aligned}
(-)^{\mathrm{an}}:
F_{K3}^{\mathrm{alg}}(\CC)
&\longrightarrow F_{K3}^{\mathrm{an}}(\CC),\\
X&\longmapsto X^{\mathrm{an}}.
\end{aligned}
\]
For proper complex objects, the pointwise fibre and cofibre comparison is [@Huy16, Chapter 1, §3.1]

\begin{tikzcd}[ampersand replacement=\&, column sep=large, row sep=large]
\underbrace{\operatorname{fib}_X((-)^{\mathrm{an}})}
_{\substack{*\text{ or }\varnothing\\\text{by GAGA}}}
\arrow[r]
\&
F_{K3}^{\mathrm{alg}}(\CC)
\arrow[r,"(-)^{\mathrm{an}}"]\arrow[d]
\&
F_{K3}^{\mathrm{an}}(\CC)
\arrow[r]\arrow[d]
\&
\underbrace{*\amalg F_{K3}^{\mathrm{nonalg}}(\CC)}
_{\text{failure of algebraization}}\\
\&
\mathcal J^{\mathrm{alg}}(K3)/\operatorname{Diff}(K3)
\arrow[r,hook]
\&
\mathcal J(K3)/\operatorname{Diff}(K3)
\&
\end{tikzcd}

On families,

\begin{tikzcd}[ampersand replacement=\&, row sep=large, column sep=huge]
\begin{matrix}\widetilde T\\\downarrow\\T\end{matrix}
\arrow[r,mapsto]
\&
\begin{matrix}\widetilde T^{\mathrm{an}}\\\downarrow\\T^{\mathrm{an}}\end{matrix}.
\end{tikzcd}

The nonalgebraic family functor is
\[
\begin{aligned}
F_{K3}^{\mathrm{nonalg}}:
\operatorname{An}_{\CC}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\begin{matrix}\widetilde T\\\downarrow\\T\end{matrix}
\ \right|\
\begin{array}{l}
\widetilde T/T\in F_{K3}^{\mathrm{hol}}(T),\\
\mathcal K_{\widetilde T_t}\cap H^2(\widetilde T_t;\ZZ)=\varnothing
\quad(t\in T)
\end{array}
\right\}^{\simeq}.
\end{aligned}
\]

## Primitive cohomology and polarization

For a primitive ample class $h$ with $h^2=2d$, define primitive cohomology by
\[
\operatorname{Prim}_hH^2(X;\ZZ)
:=
\ker\!\left(
h\cup-:H^2(X;\ZZ)\longrightarrow H^4(X;\ZZ)
\right).
\]
Then
\[
\begin{aligned}
\operatorname{Prim}_hH^2(X;\ZZ)
&=h^\perp=:L_{2d},\\
L_{2d}
&\simeq
\langle-2d\rangle\oplus U^{\oplus2}\oplus E_8(-1)^{\oplus2},\\
\operatorname{sig}(L_{2d})&=(2,19),\\
H^2(X;\QQ)
&=
\underbrace{\QQ h}_{\subset H^{1,1}}
\oplus
\underbrace{\operatorname{Prim}_hH^2(X;\QQ)}
_{\text{Hodge numbers }(1,19,1)}.
\end{aligned}
\]
The splitting here is rational [@Huy16, Chapter 3, Example 1.7(ii); Chapter 6, §1; Chapter 14, Example 1.11].
For $L_{2d}$, of signature $(2,19)$, the positive locus of $Q_{L_{2d}}$ has two components; write $\Omega_{L_{2d}}$ for this locus and $D_{L_{2d}}$ for one component.
The primitive pairing is the restriction of the original cup-product form. The Hodge–Riemann relations give (4) on each primitive summand, in particular negative definiteness on the primitive $(1,1)$-part. Conversely, for $[\sigma]\in \Omega_{L_{2d}}$ the positive real plane spanned by $\operatorname{Re}\sigma,\operatorname{Im}\sigma$ has negative definite orthogonal complement by signature $(2,19)$. The same reconstruction from the period line now satisfies all four conditions:
\[
\Omega_{L_{2d}}\longleftrightarrow\operatorname{Hodge}(L_{2d},2,(1,19,1)).
\]
The full lattice uses $\operatorname{Hodge}'$; the primitive lattice uses $\operatorname{Hodge}$.

The polarized family construction is
\[
\begin{aligned}
F_{K3,2d}^{\mathrm{alg}}:
\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\left(
\begin{matrix}X\\\downarrow\\T\end{matrix},
\lambda\in\operatorname{Pic}_{X/T}(T)
\right)
\ \right|\
\begin{array}{l}
X/T\in F_{K3}^{\mathrm{alg}}(T),\\
\lambda_{\bar t}\text{ ample},\\
\lambda_{\bar t}\text{ primitive},\\
c_1(\lambda_{\bar t})^2=2d
\quad\text{for every geometric }\bar t
\end{array}
\right\}^{\simeq}.
\end{aligned}
\]
The proposed fixed-degree comparison is
\[
F_{K3,2d}^{\mathrm{alg}}
\overset{\text{marking?}}{\dashrightarrow}
\Omega_{L_{2d}}.
\]
After analytification, a primitive marking of a family $f:X\to T$ is an isometry
\[
m:\operatorname{Prim}_{c_1(\lambda)}R^2f_*\underline\ZZ_X
\xrightarrow{\sim}\underline{L_{2d}}_T.
\]
It gives the period assignment [@Huy16, Chapter 6, Proposition 2.3]
\[
\begin{aligned}
T&\longrightarrow \Omega_{L_{2d}},\\
t&\longmapsto[m_{t,\CC}(H^{2,0}(X_t))].
\end{aligned}
\]
Changing $m$ acts on the period by $O(L_{2d})$; the unmarked period therefore lies in $O(L_{2d})\backslash \Omega_{L_{2d}}$.

The forgetful map and its assignment are

\begin{tikzcd}[ampersand replacement=\&, column sep=huge, row sep=large]
F_{K3,2d}^{\mathrm{alg}}\arrow[d]
\&
(X/T,\lambda)\arrow[d,mapsto]\\
F_{K3}^{\mathrm{alg}}
\&
X/T.
\end{tikzcd}

Together over all degrees,
\[
\phi:\coprod_{d>0}F_{K3,2d}^{\mathrm{alg}}
\longrightarrow F_{K3}^{\mathrm{alg}},
\qquad
\phi^{-1}(X)=\operatorname{Pic}^{\mathrm{amp,prim}}(X).
\]
The analytic, algebraic, and polarized comparisons are

\begin{tikzcd}[ampersand replacement=\&, column sep=small, row sep=huge]
\underbrace{BF_{K3}^{\mathrm{an}}}_{\dim 20}
\arrow[r,dashed]
\&
\operatorname{MCG}(K3)\backslash\operatorname{Teich}(K3)
\arrow[r,dashed]
\&
O(L_{K3})\backslash D_{L_{K3}}\\
\underbrace{BF_{K3}^{\mathrm{alg}}}_{\dim 19}
\arrow[u]\arrow[r,dashed]
\&
\operatorname{MCG}(K3)\backslash\operatorname{Teich}^{\mathrm{alg}}(K3)
\arrow[u,hook]\arrow[r,dashed]
\&
?\arrow[u]\\
\underbrace{\displaystyle
\coprod_{d>0}BF_{K3,2d}^{\mathrm{alg}}\,/\,?}_{\dim 19}
\arrow[u]\arrow[rr,dashed]
\&\&
\displaystyle
\coprod_{d>0}O(L_{2d})\backslash \Omega_{L_{2d}}\,/\,?
\arrow[u]
\end{tikzcd}

The fixed-degree period locus is a divisor in the full period domain; the union over polarizations is not one divisor.

# Lattice data, markings, and actions

## The general decoration problem

Let $\mathcal C$ be a class of varieties whose analytifications have a common oriented homeomorphism type of real dimension $2n$. For $X\in\mathcal C$, write
\[
L_X:=\bigl(H^n(X;\ZZ),\cup\bigr).
\]
Fix a lattice $L\simeq L_X$ and a primitive embedding $S\hookrightarrow L$. The proposed decorated-family construction is

\input{figures/decorated-family.tikz}

The vertical comparisons and the degree of the displayed Chern-class map are part of the problem.

Forgetting the decoration gives

\begin{tikzcd}[ampersand replacement=\&, column sep=huge, row sep=large]
F_{\mathcal C,S}\arrow[d]
\&(X/T,\text{displayed square})\arrow[d,mapsto]\\
F_{\mathcal C}\&X/T.
\end{tikzcd}

::: {.question #q:identity-decoration}
How should the displayed square be interpreted so that the full-lattice identity specialization satisfies
\[
\left.F_{\mathcal C,L}\right|_{\operatorname{id}_{L}}
=F_{\mathcal C}?
\]
For a complex K3 surface, taking the right-hand comparison to be the identity would force $c_1:\operatorname{Pic}(X)\to H^2(X;\ZZ)$ to be surjective. But its image lies in $H^{1,1}(X)\cap H^2(X;\ZZ)$, of rank at most $20$, whereas $H^2(X;\ZZ)$ has rank $22$ [@Huy16, Chapter 1, §§3.2–3.3, (3.1)–(3.3)]. That identity comparison is therefore incompatible with the Picard lift.
:::

::: {.question #q:lattice-specializations}
Understand this construction for
\[
\begin{aligned}
S&=\langle c_1(\mathcal L)\rangle=\langle2d\rangle,
\qquad S^\perp=c_1(\mathcal L)^\perp=L_{2d},\\
S&=L_{K3}^{\iota},
\qquad \iota\text{ a nonsymplectic involution}.
\end{aligned}
\]
:::

## Pairings in a family and markings

For a K3 family $f:X\to T$, the bilinear pairing of sheaves is
\[
\beta:
R^2f_*\underline\ZZ_X\otimes R^2f_*\underline\ZZ_X
\xrightarrow{\ \cup\ }
R^4f_*\underline\ZZ_X
\xrightarrow{\ \operatorname{tr}\ }
\underline\ZZ_T.
\]
On a stalk it is
\[
\begin{aligned}
\beta_t:
H^2(X_t;\ZZ)\otimes H^2(X_t;\ZZ)
&\longrightarrow\ZZ,\\
\alpha\otimes\gamma
&\longmapsto\int_{X_t}\alpha\cup\gamma.
\end{aligned}
\]
The marking is a section of the isometry sheaf:
\[
\begin{aligned}
F_{K3}^{m}:
\operatorname{An}_{\CC}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\left(
\begin{matrix}X\\\downarrow f\\T\end{matrix},
\quad
\underbrace{
m\in H^0\!\left(
T,\underline{\operatorname{Isom}}_{\operatorname{Bil}}
(R^2f_*\underline\ZZ_X,\underline{L_{K3}}_T)
\right)}_{\text{section of the marking sheaf}}
\right)
\ \right|\
X/T\in F_{K3}^{\mathrm{an}}(T)
\right\}^{\simeq}.
\end{aligned}
\]
Its group sheaf is
\[
\underline{O(L_{K3})}_T
=\underline{\operatorname{Aut}}_{\operatorname{Bil}}(\underline{L_{K3}}_T).
\]
The marking torsor gives the Cartesian square

\begin{center}
\input{figures/marking-torsor.tikz}
\end{center}

and the quotient presentation
\[
BF_{K3}^{\mathrm{an}}
\simeq
[BF_{K3}^{m}/\underline{O(L_{K3})}].
\]

## Geometric actions

For a geometric action
\[
\rho:G\longrightarrow\operatorname{Aut}(X),
\]
the induced character is
\[
\chi:
G\longrightarrow
\operatorname{Aut}\bigl(H^{2,0}(X)\bigr)
\simeq\CC^*.
\]
When its image is finite, write $\operatorname{im}\chi=\mu_n$. Then
\[
1\longrightarrow
\underbrace{\ker\chi}_{\text{symplectic subgroup}}
\longrightarrow G
\xrightarrow{\ \chi\ }
\mu_n
\longrightarrow1.
\]
An action is symplectic when $\chi=1$; a nontrivial character is the nonsymplectic case. The two proposed family problems retain respectively
\[
\begin{aligned}
F_{K3,\chi}:\operatorname{An}_{\CC}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\left(
\begin{matrix}X\\\downarrow f\\T\end{matrix},
\quad
\chi:G\longrightarrow\operatorname{Aut}\bigl(f_*\Omega^2_{X/T}\bigr)
\right)
\ \right|\
X/T\in F_{K3}^{\mathrm{an}}(T)
\right\}^{\simeq},\\
F_{K3,\rho}:\operatorname{An}_{\CC}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\left(
\begin{matrix}X\\\downarrow f\\T\end{matrix},
\quad
\rho:G\longrightarrow\operatorname{Aut}_T(X)
\right)
\ \right|\
X/T\in F_{K3}^{\mathrm{an}}(T)
\right\}^{\simeq}.
\end{aligned}
\]

# Canonical divisors and compactification

## The section and factorization questions

For a class $\mathcal C$, put
\[
\mathcal M_{\mathcal C}
:=
\{X\in\mathcal C\subseteq\operatorname{Sch}_{/\ZZ}\}/\simeq.
\]
The intended stable-pair compactification has the form
\[
\overline{\mathcal M}_{\mathcal C}^{R_{\mathcal C}}
:=
\left\{
\left.
(X,R_X)
\ \right|\
(X,R_X)\text{ stable}
\right\}/\simeq.
\]

::: {.question #q:canonical-section}
Find a canonical divisor assignment $X\mapsto R_X$ giving a section of the forgetful map and an embedding
\[
\mathcal M_{\mathcal C}
\hookrightarrow
\overline{\mathcal M}_{\mathcal C}^{R_{\mathcal C}}.
\]
For a class mapping to K3 moduli, does
$\mathcal M_{\mathcal C}\to BF_{K3}$ factor through
$BF_{K3,2d}$ or $BF_{K3,S}$?

\begin{tikzcd}[ampersand replacement=\&, column sep=huge, row sep=large]
\&BF_{K3,2d}\arrow[d]\\
\mathcal M_{\mathcal C}
 \arrow[ur,dashed,"?"]
 \arrow[r]
 \arrow[dr,dashed,"?"']
\&BF_{K3}\\
\&BF_{K3,S}\arrow[u]
\end{tikzcd}

:::

The relative divisor construction is taken over generalized families:
\[
\operatorname{CDiv}_{EF_{\mathcal C}/BF_{\mathcal C}}
:=
\int_{p\in\operatorname{El}(BF_{\mathcal C})}
\operatorname{CDiv}(X_p/T_p).
\]
The desired universal family and relative divisor object lie over the same moduli base:

\begin{center}
\input{figures/canonical-divisor.tikz}
\end{center}

## The KSBA divisor problem

A KSBA construction asks for a global effective ample divisor section $R_{\mathcal C}$. For $\varepsilon=p/q$, the log-polarization assignment is
\[
\begin{aligned}
\underline{\operatorname{CDiv}}^{+}_{EF_{\mathcal C}/BF_{\mathcal C}}
&\longrightarrow\operatorname{Pic}_{EF_{\mathcal C}/BF_{\mathcal C}},\\
R&\longmapsto
\omega^{\otimes q}\otimes\OO(pR).
\end{aligned}
\]
The divisor and Picard objects fit into the following proposed diagram; the semilog-canonical substack must be imposed.

\begin{center}
\input{figures/ksba-divisors.tikz}
\end{center}

## The rational-curve divisor

For a primitively polarized K3 surface $(X,\mathcal L)$ with
$c_1(\mathcal L)^2=2d$, the candidate is the weighted divisor
\[
R^{\mathrm{rc}}_X
:=
\sum_{\substack{C\in|\mathcal L|\\p_g(C)=0}}
n_C[C].
\]
Here the rational-curve condition means that every irreducible component has rational normalization. If $\mathcal M(X;C)$ denotes the part of the genus-zero Kontsevich stable-map space with image cycle $C$, the multiplicity is
\[
n_C
:=
\int_{[\mathcal M(X;C)]^{\mathrm{vir,red}}}1.
\]
The multiplicities use the reduced virtual class [@AE23b, §10A, Definitions 10.1 and 10.6, Proposition 10.7].

The total multiplicity is
\[
\begin{aligned}
\sum_{\substack{C\in|\mathcal L|\\p_g(C)=0}}n_C
&=n_d\\
&=[q^d]\frac{1}{\Delta(q)}\\
&=[q^d]\frac{1}{q}
  \prod_{k\ge1}(1-q^k)^{-24}\\
&=[q^d]\eta(q)^{-24},
\end{aligned}
\]
where
\[
\Delta(q)=q\prod_{k\ge1}(1-q^k)^{24}
=\sum_{m\ge1}\tau(m)q^m
=\eta(q)^{24}.
\]
This is the coefficient formula for degree $2d$ [@AE23b, Theorem 10.2].
