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

Let $F\in\operatorname{Fun}(\mathcal B,\mathcal D)$ and $y\in\mathcal D$.
The construction
\[
\int_{\mathcal B}^{y}F
:=
\left\{
(x \in \mcb,p: y\to F(x))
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
Usually $y=*$ is terminal; write $BF:=\int^*_{\mathcal B}F$.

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

For a group scheme $G$, define
\[
\begin{aligned}
F_G:\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\theset{
\begin{matrix}P\\\downarrow\\T\end{matrix}
\in\operatorname{AlgSp}_{/T} \intersect \mathrm{Tors}_G(T)
}
^{\simeq}
\end{aligned}
\]

Then $\B F_G = \BG$ and $\operatorname{Map}_{\mathrm{St}_\infty}(T,\B F_G)\simeq F_G(T)$.
The functor $F_G$ is more commonly written as $\Bun_G$, and there is a presentation $\B G \simeq [*/G]$ as a quotient stack

More generally for $X\in G\dash\Top \da \Fun(\B G, \Top)$, there is a quotient stack whose values are spans of the following form: [@stacks-04WM]

\input{figures/quotient-span.tikz}

## Families and Picard data

Let $\mathcal C$ be a class of varieties, and define
\[
\begin{aligned}
F_{\mathcal C}:
\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\begin{matrix}X\\\downarrow\\T\end{matrix}
\in\operatorname{AlgSp}_{/T}
\ \right|\
\begin{array}{l}
X\to T\text{ flat and finitely presented},\\
X\times_T \Spec(k) \in\mathcal C
\quad\forall\,\operatorname{Spec}k\to T,\quad k=\bar k
\end{array}
\right\}^{\simeq}.
\end{aligned}
,\]
which should be thought of as the "algebraic" moduli problem classifying families of varieties "of type" $\mcc$, i.e. those whose geometric fibres lie in $\mcc$.
Note that really one should take the domain to be $\d \Sch^\op\slice{\ZZ}$; here we will apply the usual convention that everything is implicitly derived. 
One can also define substacks by imposing further conditions, e.g. properness:
\[
\begin{aligned}
F_{\mathcal C}^{\mathrm{prop}}:
\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\begin{matrix}\widetilde T\\\downarrow\\T\end{matrix}
\in\mathrm d\operatorname{AlgSp}_{/T}
\ \right|\
\begin{array}{l}
\widetilde T\to T\text{ proper, flat, finitely presented},\\
\widetilde T\times_T \Spec(k) \in\mathcal C
\quad\forall\,\operatorname{Spec}k\to T,\quad k=\bar k
\end{array}
\right\}^{\simeq}.
\end{aligned}
\]
Write $F_{\mathcal C}:\mathrm d\operatorname{Sch}_{/\ZZ}^{\mathrm{op}}\to\operatorname{Grpd}_\infty$ for the derived variant with separated, flat, finitely presented families.
Here $(-)^\simeq:\operatorname{Cat}_\infty\to\operatorname{Grpd}_\infty$ is the core.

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

The Hodge construction varies the lattice, weight, and Hodge numbers:
\[
\begin{aligned}
\operatorname{Hodge}:
\operatorname{Lat}_{\ZZ}\times\NN\times\NN^\infty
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
(4)&(-1)^{w(w-1)/2}\,i^{2p-w}\beta(v,\bar v)>0
      \quad(0\ne v\in L_{\CC}^{p,w-p})
\end{array}
\right\}.
\end{aligned}
\]
In weight two, condition (4) requires positive signs on $H^{2,0}$ and $H^{0,2}$ and a negative sign on $H^{1,1}$.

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
For the flag presentation, the positivity condition is written
\[
(-1)^{w(w-1)/2}\,i^{2p-w}\beta(v,\bar v)>0
\qquad(0\ne v\in L_{\CC}^{p,w-p}).
\]

For a reference flag $F_\bullet^\circ$ of type $\vec a$, put
\[
\begin{aligned}
G(\CC)&=O(L_{\CC}),&
P&=\operatorname{Stab}_{G(\CC)}(F_\bullet^\circ),\\
\Omega_L:=G(\RR)\cdot F_\bullet^\circ
&\subseteq G(\CC)/P
\subseteq\operatorname{Flag}_{\vec a}(L_{\CC}).
\end{aligned}
\]
The value $\operatorname{Hodge}(L,w,\vec a)$ is the Griffiths period domain $\Omega_L$.
Write $O(L):=\{g\in\operatorname{Aut}_{\ZZ}(L):g^*\beta=\beta\}$.
For the middle cohomology of an oriented $2n$-manifold, $\beta$ is $(-1)^n$-symmetric.
A unimodular alternating lattice of rank $m$ has $O(L)\simeq\operatorname{Sp}_{m}(\ZZ)$ after choosing a symplectic basis.

## Families of Hodge structures

The construction for one lattice extends to a local system of lattices.
For $T\in\operatorname{An}_{\CC}$, let $\operatorname{Loc}_L(T)$ be the groupoid of local systems of lattices on $T$ with fibres isometric to $L$.
The family problem is
\[
\begin{aligned}
\underline{\operatorname{Hodge}}(L,w,\vec a):
\operatorname{An}_{\CC}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left.
\left(
\mathbb L\in\operatorname{Loc}_L(T),
\quad
F_\bullet\subseteq\mathbb L\otimes_{\ZZ}\OO_T
\right)
\ \right|\
(F_\bullet)_t\in\operatorname{Hodge}(\mathbb L_t,w,\vec a)
\quad(t\in T)
\right\}^{\simeq},
\end{aligned}
\]
with $F_\bullet$ a flag of holomorphic subbundles.
Its classifying object is
\[
B\operatorname{Hodge}(L,w,\vec a):=B\underline{\operatorname{Hodge}}(L,w,\vec a),
\]
and it carries the tautological local system $\mathbb L^{\mathrm{univ}}$.

A marking is a trivialization $m:\mathbb L\xrightarrow{\sim}\underline L_T$.
The marked problem is represented by $\Omega_L$, and forgetting the marking is a torsor under $O(L)\simeq\operatorname{Aut}(\mathbb L^{\mathrm{univ}}_x)$:
\[
\Omega_L\longrightarrow B\operatorname{Hodge}(L,w,\vec a),
\qquad
B\operatorname{Hodge}(L,w,\vec a)\simeq[O(L)\backslash\Omega_L].
\]
For a connected family problem with a comparison $f:BF_{\mathcal C}\to B\operatorname{Hodge}(L,w,\vec a)$ and a point $x$, the local system $f^*\mathbb L^{\mathrm{univ}}$ has monodromy
\[
K_x\hookrightarrow\pi_1(BF_{\mathcal C};x)
\xrightarrow{\ \rho_x\ }
\operatorname{Aut}(\mathbb L^{\mathrm{univ}}_{f(x)}),
\qquad
K_x:=\ker\rho_x.
\]
The cover $E_{K_x}F_{\mathcal C}\to BF_{\mathcal C}$ with fundamental group $K_x$ has deck group $\operatorname{im}\rho_x$, and
\[
BF_{\mathcal C}\simeq[\operatorname{im}\rho_x\backslash E_{K_x}F_{\mathcal C}].
\]

::: {.question #q:general-period-comparison}
For the family problem, construct the period comparison

\begin{tikzcd}[ampersand replacement=\&, row sep=large, column sep=small]
\operatorname{fib}(f)\arrow[r]
\&BF_{\mathcal C}\arrow[r,"f"]
\&B\operatorname{Hodge}(L,w,\vec a)\arrow[r]\arrow[d,hook]
\&\operatorname{cof}(f)\\
\&\&\operatorname{Flag}_{\vec a}(L_{\CC})\&
\end{tikzcd}

and a compactification $BF_{\mathcal C}\hookrightarrow\overline{BF}_{\mathcal C}$ by a proper stack.
The displayed flag comparison requires the marking data to be specified.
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
\in\operatorname{An}_{/T}
\ \right|\
\begin{array}{l}
X\to T\text{ proper and smooth},\\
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
\operatorname{Per}:\mathcal J(K3)&\longrightarrow\Omega_{L_{K3}},\\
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
\operatorname{Teich}(K3)&\twoheadrightarrow\Omega_{L_{K3}},\\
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
\Omega_L&:=
\left\{
[v]\in Q_L
\ \middle|\
\beta(v,\bar v)>0
\right\}.
\end{aligned}
\]
For $L=L_{K3}$, this has complex dimension $20$.
It is the full K3 period domain, rather than a polarized Hodge classifying space or a Hermitian symmetric domain [@Huy16, Chapter 6, Proposition 1.2 and the following paragraph; @AE23b, proof of Proposition 4.13].

The period diagram is [@Loo20, Theorem 3.1; @Huy16, Chapter 7, Theorems 5.3 and 5.7]

\begin{tikzcd}[ampersand replacement=\&, column sep=huge, row sep=large]
\operatorname{Teich}(K3)
 \arrow[r,"\text{Haus. red.}"]\arrow[dd,"\text{forget differentiable marking}"']
\&
\widetilde{\operatorname{Teich}(K3)}
 \arrow[d,two heads,"\mathrm{per}"]\\
\&\Omega_{L_{K3}}\arrow[d]\\
\mathcal J(K3)/\operatorname{Diff}(K3)
 \arrow[r,"\sim","\text{Torelli}"']
\&O(L_{K3})\backslash \Omega_{L_{K3}}\\
\mathcal J^{\mathrm{alg}}(K3)/\operatorname{Diff}(K3)
 \arrow[u,hook]\arrow[r,"\sim"]
\&O(L_{K3})\backslash \Omega_{L_{K3}}^{\mathrm{alg}}
 \arrow[u,hook]
\end{tikzcd}

The horizontal Torelli arrows are bijections on isomorphism classes.
The further quotient comparison is

\begin{tikzcd}[ampersand replacement=\&, row sep=large, column sep=huge]
O(L_{K3})\backslash\Omega_{L_{K3}}\\
O^+(L_{K3})\backslash \Omega_{L_{K3}}
 \arrow[u,"\wr"]
 \arrow[r,dashed,"\text{period comparison}"]
\&BF_{K3}^{\mathrm{an}}
\end{tikzcd}

::: {.question #q:k3-period-comparison}
What marking and quotient data make the comparison with $\operatorname{Hodge}'(L_{K3},2,(1,20,1))$ recover the analytic K3 family problem?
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
The conditions are imposed on a representative $\omega$ of the class.
Writing $\mathcal K_X=\mathcal K_J$, the algebraic moduli locus on complex points is [@Huy16, Chapter 8, Remark 1.3(i) and §5.1]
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
\Omega_L^{\mathrm{alg}}
&:=
\left\{
\left.
[v]\in \Omega_L
\ \right|\
\begin{array}{l}
\exists\,h\in L,\\
\beta(h,h)>0,\\
\beta(h,v)=0
\end{array}
\right\}
=
\bigcup_{\substack{h\in L\\\beta(h,h)>0}}
\bigl(\Omega_L\cap\PP(h^\perp_{\CC})\bigr),\\
\Omega_L^{\mathrm{nonalg}}&:=\Omega_L\setminus \Omega_L^{\mathrm{alg}},
\\
F_L&:=O(L)\backslash \Omega_L,\\
F_L^{\mathrm{alg}}&:=O(L)\backslash \Omega_L^{\mathrm{alg}}.
\end{aligned}
\]
The analytic and algebraic period squares are

\input{figures/period-squares.tikz}

The embedded projective tangent hyperplane to $Q_L$ at $[v]$ is $\PP(v^\perp_{\CC})$.
For the real form of signature $(3,19)$, the null cone is a cone on $S^2\times S^{18}$; its nonvertex points have saddle geometry.
The sketch asks whether the indicated tangent-plane interior can avoid rational points.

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
\in F_{K3}^{\mathrm{hol}}(T)
\ \right|\
\mathcal K_{\widetilde T_t}\cap H^2(\widetilde T_t;\ZZ)=\varnothing
\quad(t\in T)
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
\begin{matrix}X\\\downarrow\\T\end{matrix}
\in F_{K3}^{\mathrm{alg}}(T),
\quad
\lambda\in\operatorname{Pic}_{X/T}(T)
\right)
\ \right|\
\begin{array}{l}
\lambda|_{X\times_T k}\text{ ample},\\
\lambda|_{X\times_T k}\text{ primitive},\\
c_1(\lambda|_{X\times_T k})^2=2d
\quad\forall\,\operatorname{Spec}k\to T,\quad k=\bar k
\end{array}
\right\}^{\simeq}.
\end{aligned}
\]
The proposed fixed-degree comparison is
\[
F_{K3,2d}^{\mathrm{alg}}
\xrightarrow{\ \exists\ }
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
Changing $m$ acts on the period by $O(L_{2d})$; the unmarked primitive Hodge structure therefore lies in $O(L_{2d})\backslash \Omega_{L_{2d}}$.
For the polarized surface, fix a primitive $h\in L_{K3}$ of square $2d$ and identify $L_{2d}=h^\perp$.
Nikulin's integral gluing criterion (Corollary 1.5.2), as applied by Gritsenko–Hulek–Sankaran ([§2.5, Theorem 2.9 and proof](https://arxiv.org/pdf/1012.4155v2#page=11)), gives
\[
\begin{aligned}
\Gamma_h&=\operatorname{im}\bigl(\operatorname{Stab}_{O(L_{K3})}(h)\to O(L_{2d})\bigr)
=\ker\bigl(O(L_{2d})\to O(A_{L_{2d}},q_{L_{2d}})\bigr),\\
\Omega_{L_{2d}}^\circ&=\Omega_{L_{2d}}\setminus
\bigcup_{\substack{\delta\in L_{2d}\\\delta^2=-2}}
\PP(\delta^\perp_{\CC}),
\end{aligned}
\]
where $A_{L_{2d}}=L_{2d}^\vee/L_{2d}$ and $q_{L_{2d}}$ is its discriminant quadratic form.
Their polarized Torelli theorem identifies the complex coarse moduli points of smooth primitively ample polarized K3 surfaces with $\Gamma_h\backslash\Omega_{L_{2d}}^\circ$.

The inclusion $h^\perp\hookrightarrow L_{K3}$ gives the upward forgetful comparison on period orbits for $\Gamma_h$, not for the full orthogonal denominator.
Stellari ([Theorem 2.2, Lemmas 2.3 and 2.6, proof in §2.3](https://arxiv.org/pdf/math/0505535v2#page=3)), using Mukai's duality and Orlov's derived Torelli theorem, proves that the effective residual group acts freely and transitively on the polarized Fourier–Mukai partners in Picard rank one.
In degree $12$ it has order two; both surfaces have a unique primitive ample generator, so the two polarized partners are also distinct unpolarized surfaces.
Their periods coincide in the full primitive quotient but not in $O(L_{K3})\backslash\Omega_{L_{K3}}$ by weak Torelli.
Consequently the original full-quotient upward arrow does not descend even on complex isomorphism classes.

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
O(L_{K3})\backslash\Omega_{L_{K3}}\\
\underbrace{BF_{K3}^{\mathrm{alg}}}_{\dim 19}
\arrow[u]\arrow[r,dashed]
\&
\operatorname{MCG}(K3)\backslash\operatorname{Teich}^{\mathrm{alg}}(K3)
\arrow[u,hook]\arrow[r,dashed]
\&
O(L_{K3})\backslash\Omega_{L_{K3}}^{\mathrm{alg}}\arrow[u,hook]\\
\underbrace{\displaystyle
\coprod_{d>0}BF_{K3,2d}^{\mathrm{alg}}}_{\text{coarse dim }19}
\arrow[u]\arrow[rr,dashed]
\&\&
\displaystyle
\coprod_{d>0}\Gamma_h\backslash \Omega_{L_{2d}}^\circ
\arrow[u]
\end{tikzcd}

The fixed-degree period locus is a divisor in the full period domain; the union over polarizations is not one divisor.

# Lattice data, markings, and actions

## The general decoration problem

Let $\mathcal C$ be a class of varieties whose analytifications have a common oriented homeomorphism type of real dimension $2n$.
For $X\in\mathcal C$, write
\[
L_X:=\bigl(H^n(X;\ZZ),\cup\bigr).
\]
Fix a lattice $L\simeq L_X$ and a primitive embedding $S\hookrightarrow L$.
The proposed decorated-family construction is

\input{figures/decorated-family.tikz}

The degree of the displayed Chern-class map is part of the problem.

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
For a complex K3 surface, taking the right-hand comparison to be the identity would force $c_1:\operatorname{Pic}(X)\to H^2(X;\ZZ)$ to be surjective.
But its image lies in $H^{1,1}(X)\cap H^2(X;\ZZ)$, of rank at most $20$, whereas $H^2(X;\ZZ)$ has rank $22$ [@Huy16, Chapter 1, §§3.2–3.3, (3.1)–(3.3)].
That identity comparison is therefore incompatible with the Picard lift.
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
\left(
\begin{matrix}X\\\downarrow f\\T\end{matrix}
\in F_{K3}^{\mathrm{an}}(T),
\quad
\underbrace{
m\in H^0\!\left(
T,\underline{\operatorname{Isom}}_{\operatorname{Bil}}
(R^2f_*\underline\ZZ_X,\underline{L_{K3}}_T)
\right)}_{\text{section of the marking sheaf}}
\right)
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
When its image is finite, write $\operatorname{im}\chi=\mu_n$.
Then
\[
1\longrightarrow
\underbrace{\ker\chi}_{\text{symplectic subgroup}}
\longrightarrow G
\xrightarrow{\ \chi\ }
\mu_n
\longrightarrow1.
\]
An action is symplectic when $\chi=1$; a nontrivial character is the nonsymplectic case.
The two proposed family problems retain respectively
\[
\begin{aligned}
F_{K3,\chi}:\operatorname{An}_{\CC}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left(
\begin{matrix}X\\\downarrow f\\T\end{matrix}
\in F_{K3}^{\mathrm{an}}(T),
\quad
\chi:G\longrightarrow\operatorname{Aut}\bigl(f_*\Omega^2_{X/T}\bigr)
\right)
\right\}^{\simeq},\\
F_{K3,\rho}:\operatorname{An}_{\CC}^{\mathrm{op}}
&\longrightarrow\operatorname{Grpd}_\infty,\\
T&\longmapsto
\left\{
\left(
\begin{matrix}X\\\downarrow f\\T\end{matrix}
\in F_{K3}^{\mathrm{an}}(T),
\quad
\rho:G\longrightarrow\operatorname{Aut}_T(X)
\right)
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
For a class mapping to K3 moduli, does $\mathcal M_{\mathcal C}\to BF_{K3}$ factor through $BF_{K3,2d}$ or $BF_{K3,S}$?

\begin{tikzcd}[ampersand replacement=\&, column sep=huge, row sep=large]
\&BF_{K3,2d}\arrow[d]\\
\mathcal M_{\mathcal C}
 \arrow[ur,dashed,"\exists\,?"]
 \arrow[r]
 \arrow[dr,dashed,"\exists\,?"']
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

A KSBA construction asks for a global effective ample divisor section $R_{\mathcal C}$.
For $\varepsilon=p/q$, the log-polarization assignment is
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

For a primitively polarized K3 surface $(X,\mathcal L)$ with $c_1(\mathcal L)^2=2d$, the candidate is the weighted divisor
\[
R^{\mathrm{rc}}_X
:=
\sum_{\substack{C\in|\mathcal L|\\p_g(C)=0}}
n_C[C].
\]
Here the rational-curve condition means that every irreducible component has rational normalization.
If $\mathcal M(X;C)$ denotes the part of the genus-zero Kontsevich stable-map space with image cycle $C$, the multiplicity is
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
