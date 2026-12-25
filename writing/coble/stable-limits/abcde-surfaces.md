# ADE and folded components of stable Enriques limits {#sec-abcde-surfaces}

## Anticanonical and del Pezzo ADE surfaces

An irreducible component of a stable K3 pair with a nonsymplectic involution is an anticanonical ADE surface of the form
$$
\pi\colon (X,D+\eps R)\longrightarrow
\left(Y,C+\frac{1+\eps}{2}B\right).
$$
Here $(Y,C)$ is a log del Pezzo pair of index at most $2$ with reduced boundary and nonempty non-klt locus, $B\in\abs{-2(K_Y+C)}$ is ample Cartier, and
$$
X=\operatorname{Spec}_Y\bigl(\mathcal O_Y\oplus\mathcal O_Y(K_Y+C)\bigr),
\qquad R=\tfrac12\pi^*B,\quad D=\pi^*C.
$$
The equation of $B$ supplies the multiplication in the algebra. The index-one cover satisfies $K_X+D\sim0$, and the Hurwitz identity is
$$
K_X+D+\eps R
=\pi^*\left(K_Y+C+\frac{1+\eps}{2}B\right).
$$
The two kinds of pair correspond bijectively [@AT17, Lem. 2.3; @AEGS25, (6.1)]. The components in Type III carry ordinary ADE Dynkin labels; those in Type II carry affine $\widetilde A$, $\widetilde D$, or $\widetilde E$ labels.

## Type III equations and priming

For the toric examples, let $Q\subset\RR^2$ be the lattice polygon with vertices in $\ZZ^2$ of the del Pezzo pair $(Y,C)$ and $L_Q$ its ample line bundle. The torus-invariant prime divisors $C_1,C_2$ corresponding to the two sides at a distinguished vertex give $C=C_1+C_2$. A section $f$ of $L_Q$ has coefficient $1$ at the three distinguished vertices, coefficients $a_i$ at the Dynkin nodes, and zero at the other lattice points. In the examples of [@AEGS25, §6.1], the equations are

| Type | Section $f$ |
| --- | --- |
| $A_5$ | $1+y^2+x^6+\sum_{i=1}^{5}a_ix^i$ |
| ${}^-A_1^-$ | $x+y^2+x^3+a_1x^2$ |
| $A_0^-$ | $1+y^2+x$ |
| ${}'A_4^-$ | $y+x^2y^2+x^3+a_1xy+a_2+a_3x+a_4x^2$ |
| $D_5^-$ | $y^2+x^2y^2+x^3+a_1xy+a_2y+a_3+a_4x+a_5x^2$ |
| $D'_8$ | $y^2+x^2y^2+x^4y+a_1xy+a_2y+\sum_{i=0}^{4}a_{i+3}x^i+a_8x^3y$ |
| ${}^-E_7$ | $y^3+x^2y^2+x^4+a_1xy+a_2y^2+a_3y+a_4+a_5x+a_6x^2+a_7x^3$ |

The remaining sides of $Q$ have lattice distance $2$ from the distinguished vertex, the polygonal form of $B\sim-2(K_Y+C)$. Embed $Q$ as $Q\times\{0\}\subset\RR^3$ and add the vertex $(p_0,2)$ over the distinguished vertex $p_0\in\ZZ^2$. The pyramid $P$ gives the toric variety $V_P$; the anticanonical ADE surface is the hypersurface
$$
X=\{z^2+f(x,y)=0\}\subset V_P,
\qquad \iota_{\mathrm{dP}}(x,y,z)=(x,y,-z).
$$
Its quotient is $Y=V_Q$. Varying the Dynkin coefficients gives $\CC^n$, the Weyl quotient of $\operatorname{Hom}(\Lambda^*,\CC^*)$ for the ADE root lattice $\Lambda$ of rank $n$ [@AEGS25, §6.1].

The sublattice $2\ZZ^2$ marks even vertices. A blue boundary edge ending at an even vertex has length $2$ and is undecorated; an edge ending at an odd vertex has length $1$ and receives a minus or prime decoration. Priming blows up $D\cap R$ on $X$, or makes the corresponding weighted blowup at $C\cap B$ on $Y$ (@def:priming). The boundary component $D_i$ of $X$ over a long side has $D_i\cdot R=2$, and the component over a short side has $D_i\cdot R=1$. Once the prescribed primings remove these intersections on that component, the strict transforms satisfy $D_i'\cdot R'=0$, and $\abs{mR'}$, for sufficiently large $m$, contracts $D_i'$. This explains the loss of one or both boundary components in the primed shapes [@AT17, §3C; @AEGS25, §6.2].

For example, priming a long side of $A_n$ once gives $A_n'$ and twice gives $A_n''$; priming a short side of $A_n^-$ gives $A_n^+$. The shapes $A_n''$ and $A_n^+$ have one boundary component. Priming both sides gives the zero-boundary shapes ${}''A_n''$, ${}''A_n^+$, and ${}^{+}A_n^+$ [@AEGS25, §6.2]. The decorations on the left and right record which sides were primed; they are distinct from the minus decoration on a short side.

## Type II equations

The two ends of the distinguished boundary segment have coefficient $1$; its interior distinguished point has coefficient $\lambda$. Three sections from [@AEGS25, §6.3] are

| Type | Section $f$ |
| --- | --- |
| $\widetilde E_7$ | $y^4+\lambda x^2y^2+x^4+a_1xy+a_2y^3+a_3y^2+a_4y+a_5+a_6x+a_7x^2+a_8x^3$ |
| $\widetilde E_8^-$ | $y^3+\lambda x^2y^2+x^6+a_1xy+a_2y^2+a_3y+\sum_{i=0}^{5}a_{4+i}x^i$ |
| $\widetilde D_8^-$ | $y^2+\lambda x^2y^2+x^4y^2+a_1xy+a_2x^3y+a_4x^4y+\sum_{i=0}^{4}a_{i+5}x^i$ |

The nonzero tuple $(a_i)$ has weighted projective coordinates with weights equal to lattice distances from the distinguished segment. For fixed $\lambda$ the parameter spaces are, respectively,
$$
\PP(1^2,2^3,3^2,4),\qquad
\PP(1,2^2,3^2,4^2,5,6),\qquad
\PP(1^4,2^{2n-3})\quad(\widetilde D_{2n}).
$$
The section on the distinguished segment defines a double cover of $\PP^1$ by an elliptic curve. Varying $\lambda$ gives a family of weighted projective spaces over the $j$-line; its fiber over $j(E)$ is the Weyl quotient of $\operatorname{Hom}(\Lambda,E)$ [@AEGS25, §6.3].

The affine $\widetilde A_{2d-1}$ case uses a cone over an elliptic curve. The analytic formulas require a specified line bundle and automorphy factor; a degree alone does not fix the equivariant construction.

::: {.proposition #prop:affine-a-theta-automorphy title="An equivariant theta basis on the Tate curve"}
Fix $E_q=\CC^*/q^\ZZ$, $0<|q|<1$, a logarithm of $q$, $d>0$ and $m=2d$. Let $L$ be the degree-$d$ bundle defined by $(x,y)\sim(qx,x^{-d}y)$. Then
\[
T_i(x)=\sum_{k\equiv i\pmod m}q^{k(k-m)/(2m)}x^k,\qquad i\in\ZZ/m,
\]
is the classical level-$m$ theta basis of $H^0(E_q,L^2)$, translated to the specified automorphy factor. More precisely, in the theta-with-characteristics notation of Mumford, as stated by Burban and Kreussler [@BK12, Lemma 8.14], write $q=e^{2\pi i\tau}$ and $x=e^{2\pi i s}$; then $T_i(x)=\theta[i/m,0](m(s-\tau/2)\mid m\tau)$. Equivalently it is the level-$m$ series of Candelori ([*Metaplectic stacks and vector-valued modular forms of half-integral weight*, 2014, Proposition 2.3.2, pp. 72–74](https://www.math.mcgill.ca/~darmon/theses/candelori/PhDthesis.pdf#page=72)) with the variable replaced by $q^{-1/2}x$ and the differential trivialization suppressed. It satisfies
\[
T_i(qx)=x^{-m}T_i(x),\qquad
T_i(q/x)=T_{-i}(x),\qquad
T_i(-x)=(-1)^iT_i(x).
\]
For $g=\sum c_iT_i$, the chart
\[
X^\circ=\{z^2+y^2+g(x)=0\}\subset\operatorname{Tot}(L\oplus L)
\]
has the del Pezzo involution $(x,y,z)\mapsto(x,y,-z)$. The lift $(x,y,z)\mapsto(-x,-y,-z)$ is well-defined for this factor exactly when $d$ is even, and preserves the equation exactly when $c_i=0$ for odd $i$. The lift $(x,y,z)\mapsto(q/x,-y,-z)$ is well-defined and preserves the equation exactly when $c_i=c_{-i}$.
:::

::: {.proof}
The positive quadratic term in $k$ gives normal convergence on compact annuli. For $a(k)=q^{k(k-m)/(2m)}$, the identities $a(k+m)=q^ka(k)$ and $q^ka(k)=a(-k)$ give the three transformations by reindexing. The transition factor $x^{-r}$ has winding number giving degree $r$; equivalently, the argument principle on a fundamental annulus counts $r$ zeros of a nonzero section. Thus $\deg L=d$. The classical Laurent-coefficient argument of Tate ([*A review of non-Archimedean elliptic functions*, 1995, author manuscript p. 14](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf#page=14)), applied here over $\CC$, gives the basis assertion: Laurent expansion of a section with factor $x^{-m}$ forces its coefficients to satisfy $a_{k+m}=q^ka_k$, and they are determined by one coefficient per residue class. The convergence here follows from the quadratic exponent; the zero count uses the complex argument principle rather than Tate's nonarchimedean Newton polygon.

For the translation lift, comparison with $(x,y,z)\sim(qx,x^{-d}y,x^{-d}z)$ gives the condition $(-1)^d=1$; the displayed parity formula then gives exactly the odd-coefficient condition. For inversion, applying the lift after the $q$ identification differs by the inverse identification at $q/x$, so it descends. Its action on the basis gives exactly $c_i=c_{-i}$.
:::

The series $\sum_{k\equiv i\pmod m}q^{k(k-1)/2}x^k$ printed in [@AEGS25, §6.3] do not have the claimed common factor on $E_q$: their transformation is $F_i(qx)=x^{-1}F_{i+1}(x)$, which permutes the residue classes. They instead have common factor $q^{-m(m-1)/2}x^{-m}$ under $x\mapsto q^m x$. The preceding proposition applies the classical theta basis to correct the formula on the stated $E_q$; the specific lift calculations below are checks of the AEGS equations, not a new theta construction.

For the $\widetilde A_{4n-1}$ rows below, take $d=2n$ and $m=4n$. The two invariant coefficient spaces have dimensions $2n$ and $2n+1$ respectively, before projectivization and further isomorphism identifications. In the translation case $u=x^2$, $Y=xy$, $Z=xz$ give the quotient chart
\[
Z^2+Y^2+h(u)=0,\qquad h(x^2)=x^2g(x)
\]
over $E_{q^2}$, where the descended degree-$n$ line bundle has factor $q\,u^{-n}$. This follows directly by applying $x\mapsto qx$ to $xy$ and $xz$; changing the chosen square root of $u$ is precisely the translation involution. The other lift $(x,y,z)\mapsto(-x,-y,z)$ instead gives the factor $u^{-n}$ for the $z$ coordinate, differing by the nontrivial order-two bundle of constant factor $q$. Their formed quotient families cannot be identified solely from a shared Dynkin label. Moreover on the smooth chart the residue generator $\omega=(dx/x)\wedge dy/z$ is invariant under $(x,y,z)\mapsto(-x,-y,-z)$, since the two fiber signs cancel, but changes sign under $(x,y,z)\mapsto(-x,-y,z)$. Thus the equal-bundle chart above is the symplectic intermediate quotient $Z'$, and the distinct-bundle chart is the nonsymplectic quotient $Z$. This corrects the assignment of the translation lift in [AEGS25, §6.5, Lemma 6.2(6)](https://arxiv.org/html/2312.03638v2#S6.SS5); see also the dated correction to [research#875](https://github.com/dzackgarza/research/issues/875#issuecomment-7347965100). In contrast, the inversion lift $(x,y,z)\mapsto(q/x,-y,-z)$ is nonsymplectic because the base logarithmic differential changes sign. The corrected translation character alone does not establish the global marked Coble realization.

The cone compactification, extension of these lifts across its boundary and vertex, all branch multiplicities, and the decorated shapes in the two affine rows remain part of @qst:abcde-two-covers. A correct open chart is an input to that full projective classification, not a substitute for it.

## Two commuting involutions

For a normal projective log canonical pair $(X,D)$ with reduced $D$
and $K_X+D\sim0$, call an involution preserving $D$ symplectic or
nonsymplectic according as it acts by $+1$ or $-1$ on
$H^0(X,\mathcal O_X(K_X+D))$. At a general smooth point of $D$, an
involution fixing $D$ pointwise has local action $(x,y)\mapsto(-x,y)$
with $D=(x=0)$. It preserves $dx/x\wedge dy$, so a nonsymplectic
involution cannot have a boundary component in its ramification locus
[@AEGS25, §6.4]. A symplectic involution can have such ramification.

[]{#prop:abcde-two-covers}

::: {.question #qst:abcde-two-covers title="Hypotheses and boundary data for the index-one and index-two quotients"}


Research: [research#875](https://github.com/dzackgarza/research/issues/875).

Let $(X,D,\sigma)$ be an anticanonical ADE involution pair
(@def:dlt-involution-pair), with ramification divisor $R$, and let
$\eta$ be a distinct commuting involution preserving $D$ and acting
by $-1$ on $H^0(X,\mathcal O_X(K_X+D))$. Write
$$
\sigma=\iota_{\mathrm{dP}},\qquad
\eta=\iota_{\mathrm{En}},\qquad
\nu=\sigma\eta=\iota_{\mathrm{Nik}},
$$
and form
$$
Y=X/\sigma,\quad Z=X/\eta,\quad Z'=X/\nu,
\quad W=X/\langle\sigma,\eta\rangle=Y/\tau.
$$
Denote the quotient maps by $\pi,\psi,\psi',\varphi,\rho,\rho'$ as
in [@AEGS25, Diagram (6.2)], and use $D_Z,D_{Z'},C_W$ for the reduced
images of the boundary and $R_Z,R_{Z'},B_W$ for the reduced images
of the ramification divisor.

Determine and prove the precise hypotheses and divisor conventions
under which the full quotient classification of
[@AEGS25, Proposition 6.1 and Lemmas 6.2 and 6.5] holds. The required
conclusions are:

1. $(W,C_W+\tfrac{1+\eps}{2}B_W)$ is a del Pezzo ADE pair, $Z'$ is
   its index-one anticanonical cover, and
   $2(K_Z+D_Z)\sim0$ while $K_Z+D_Z\not\sim0$.
2. The maps $\psi,\psi',\rho,\rho'$ satisfy the logarithmic
   Hurwitz identities of Proposition 6.1(5), with the ramification multiplicities in the
   pullbacks of $D_Z,D_{Z'},C_W$ recorded explicitly. The Cartier or
   reflexive status of every descended polarization and boundary
   class must be determined.
3. The branch loci over $B_W$, over the boundary $C_W$, and over
   isolated quotient points give the ADE and folded shapes in the
   cited lemmas, including the boundary-ramified triangle of
   Example 6.4. The complementary-branching argument at an isolated
   point must specify when the intermediate anticanonical cover is
   étale there and therefore has two distinct points in its fiber.

In particular, the hypotheses must admit the boundary fixed curves
in the example below. Requiring both the Enriques involution and
$\tau$ to have finite fixed loci would exclude that example.
:::

The published Proposition 6.1, on pp. 615--616, requires
$\iota_{\mathrm{dP}}$ to have finite fixed locus, although its fixed
locus contains the nonzero ample divisor $R$. This is incompatible
with the definition of the anticanonical cover
[@AT17, Definition 2.1]. Merely replacing that symbol by
$\iota_{\mathrm{En}}$ does not reconcile the statement with Example
6.4: the latter has a fixed boundary curve for $\tau$, and the
symplectic quotient ramifies on the boundary. Also, the common branch
divisor in the published items (7)--(8) is written as $C_W$, whereas
Examples 6.3--6.4 specify $B_W$ and distinguish additional boundary
branching [@AEGS25, pp. 616--618]. The question retains the full
classification target while these hypotheses and identities are
reconciled.

**The boundary-ramified quadric.** A concrete instance of
[@AEGS25, Example 6.4] is
$$
X=\{Z^2=U^2+V^2+W^2\}\subset\PP^3,\qquad
\pi\colon X\to\PP^2_{[U:V:W]},
$$
with $C=(U=0)+(V=0)$, $D=\pi^{-1}C=D_U+D_V$, and $R=(Z=0)$.
The conic $B=(U^2+V^2+W^2=0)$ is smooth, meets $C$ transversely, and
avoids its node. The quadric is smooth, $D\sim2H=-K_X$, and $R\sim H$
is ample Cartier. The three curves have normal crossings and no
triple intersection, so $(X,D+\eps R)$ is log canonical for
$0<\eps\leq1$.

Take
$$
\begin{aligned}
\sigma[U:V:W:Z]&=[U:V:W:-Z],\\
\eta[U:V:W:Z]&=[U:-V:W:-Z],\\
\nu[U:V:W:Z]&=[U:-V:W:Z].
\end{aligned}
$$
On $W=1$, the logarithmic residue form
$\omega=du\wedge dv/(2zuv)$ generates $K_X+D$. Substitution gives
$\sigma^*\omega=\eta^*\omega=-\omega$ and $\nu^*\omega=\omega$.
The two projective eigenspaces of $\eta$ each meet the quadric in
two points, so $\eta$ has four fixed points. The fixed locus of
$\nu$ is the conic $D_V$; its other projective eigenspace is a point
outside $X$. The induced involution
$\tau[U:V:W]=[U:-V:W]$ fixes the boundary line $(V=0)$ and one
isolated point.

The invariant homogeneous ring gives
$$
Z'=X/\nu\simeq\PP^2_{[U:W:Z]},\qquad
W=Y/\tau\simeq\PP(1,1,2)_{[U:W:V^2]}.
$$
Indeed, in the first invariant ring the equation eliminates
$V^2=Z^2-U^2-W^2$. The reduced image of $D$ in $Z'$ is
$$
D_{Z'}=(U=0)+Q,\qquad Q=(Z^2-U^2-W^2=0).
$$
The quotient is ramified along $D_V$, whence
$$
\psi'^*D_{Z'}=D_U+2D_V\neq D_U+D_V=D.
$$
Thus the boundary pullback in the printed Proposition 6.1(3) fails in
this example. The logarithmic identity nevertheless holds: Hurwitz
and the displayed pullback give
$$
K_X=\psi'^*K_{Z'}+D_V,\qquad
K_X+D=\psi'^*(K_{Z'}+D_{Z'}).
$$
Here $K_{Z'}+D_{Z'}\sim0$ since the reduced boundary in $\PP^2$ is a
line plus a conic. More generally, for a double quotient $f$ of normal surfaces in
characteristic zero, suppose the reduced ramification divisor $F$ is
contained in an invariant reduced boundary $D$. The codimension-one
ramification indices give
$f^*D_T=D+F$ for the reduced image $D_T$. Interpreting pullbacks of Weil divisors in codimension one and choosing
compatible canonical divisors, $K_X=f^*K_T+F$ gives the same logarithmic
Hurwitz identity.

## Quotients on the torus and by polytope symmetries

Suppose $X$ has equation $z^2+f(x,y)=0$ and $\iota_{\mathrm{En}}(x,y,z)=(-x,-y,-z)$. If all monomials of $f$ lie in
$$
\ZZ^2_{\mathrm{even}}=\{(a,b)\in\ZZ^2:a+b\in2\ZZ\},
$$
then $Y$ and $W$ are toric for the same polygon $Q$, with lattices $\ZZ^2$ and $\ZZ^2_{\mathrm{even}}$, respectively. Likewise $X$ and $Z$ use the same pyramid $P$ with lattices $\ZZ^3$ and $\{(a,b,c):a+b+c\in2\ZZ\}$. The quotient map $Y\to W$ branches at torus-fixed points corresponding to the polygon vertices, and along the boundary divisors corresponding to the sides adjacent to the distinguished vertex that are long in $\ZZ^2_{\mathrm{even}}$ [@AEGS25, §6.5]. The boundary and isolated branch loci of the further covers $Z\to W$ and $Z'\to W$ must be distinguished from their common branch divisor $B_W$; their precise comparison is part of @qst:abcde-two-covers. In the square example $Q=[0,2]^2$, $Y=\PP^1\times\PP^1$ and $W$ has four torus-fixed points of type $A_1$. In the triangle with vertices $(0,0),(2,0),(2,2)$, $Y=\PP^2$ and $W=\PP(1,1,2)$; this is the boundary-ramified case computed above [@AEGS25, Examples 6.3--6.4].

Write $\alpha:2={}_2\beta\subset\gamma$ when $\alpha$ is the ADE type of $X\to Y$, ${}_2\beta$ is the type of the index-two cover $Z\to W$, and $\gamma$ is the ADE type of the index-one cover $Z'\to W$; omit $\gamma$ when $\beta=\gamma$. The torus involution gives the following families as listed by Alexeev–Engel–Garza–Schaffler [@AEGS25, §6.5]. In the affine $\widetilde A_{4n-1}$ row, the index-two quotient must use the nonsymplectic translation lift distinguished above, not the two-negative-fiber lift. The table records the published labels; the full corrected decorated classification remains part of @qst:abcde-two-covers.

| ADE cover | Index-two type | Index-one type when distinct |
| --- | --- | --- |
| $A_{4n-1}$ | ${}_2A_{2n-1}$ | |
| $A_{4n+1}$ | ${}_2{}^-A_{2n-1}^{-}$ (see correction below), ${}_2{}^{-}\!A_{2n}$, or ${}_2A_{2n}^{-}$ | |
| $D_{4n}$ | ${}_2{}'B_{2n}^{-}$ | ${}'D_{2n+1}^{-}$ |
| $D_{4n+2}$ | ${}_2{}'B_{2n+1}^{-}$ | ${}'D_{2n+2}$ |
| $\widetilde D_{4n}$ | ${}_2\widetilde C_{2n}$ | $\widetilde D_{2n+2}$ (see correction below) |
| $\widetilde E_7$ | ${}_2\widetilde B_3$ | $\widetilde D_4$ |
| $\widetilde A_{4n-1}$ | ${}_2\widetilde A_{2n-1}$ | |

**Correction (2026-12-26).** The two annotated labels of [@AEGS25, Lemma 6.2(1), (4)] are incompatible with the polarization in the specified degree-two quotients with $\psi^*R_Z=R$. Alexeev–Thompson [@AT17, Definition 3.16, Lemma 3.17 and Tables 2–3] define the volume as $L^2/2$ on the del Pezzo base, equal to $R^2$ on its anticanonical double cover. The projection formula gives $R_Z^2=R^2/2$. Thus the double-minus finite A row requires volume $2n+1$, whereas ${}^-A_{2n-1}^-$ has volume $2n$; the affine D row requires volume $2n$, whereas the unprimed $\widetilde D_{2n+2}$ has volume $2n+2$. The twice-primed $\widetilde D_{2n+2}^{\prime\prime}$ has the required volume, but this numerical check does not by itself identify the marked index-two type. These checks apply the published tables to the quotient constructions of [@AEGS25, §6.5]; see the [dated provenance and mathematical corrections](https://github.com/dzackgarza/research/issues/669#issuecomment-7893672504). The marked diagram comparison and realization on the actual Coble degeneration remain part of @prob:component-classification.

The toric quotient $(W,C_W)$ has the same polygon $Q$ in the even lattice. Its ADE label is read from this polygon, with the decorated cases determined by the non-klt singularities [@AT17, Fig. 9, Tables 2–3]. If $c$ is the distinguished vertex and $v_i$ the adjacent vertices, the sides $(c,v_i)$ that are long in the even lattice can be indexed by $i\equiv0\pmod4$. The map $Z\to W$ branches along $B_W$, along the boundary divisors corresponding to these sides, and at the torus-fixed point of $W$ corresponding to $c$, has one $A_1$ point over each transverse intersection of such a divisor with $B_W$ at which the two independent sign changes act on smooth local coordinates upstairs, and is unramified over the torus-fixed points of $W$ corresponding to the vertices $v_i$ indexed by $i\equiv2\pmod4$ [@AEGS25, §6.5].

The per-intersection count corrects the statement following [@AEGS25, Lemma 6.2]. In their triangular example, one can take $X=\{z^2=u^2+v^2+w^2\}\subset\PP^3$, with the del Pezzo involution changing the sign of $z$ and the Enriques-type involution changing the signs of $v,z$. At either of the two points $v=z=0$, $u^2+w^2=0$, the ratios $v/u,z/u$ are smooth local parameters. Writing these as $x,y$, the completed quotient rings of $W$ and $Z$ are respectively
$$
\CC[[x^2,y^2]],\qquad \CC[[a,b,c]]/(ac-b^2),\quad (a,b,c)=(x^2,xy,y^2).
$$
The first is regular and the second is the $A_1$ singularity, with a single closed point over the crossing. The two reduced ramification axes on $Z$ have Cartier index two, since their pullback equations transform by the nontrivial sign character, which cannot be canceled by a unit at the fixed point. This calculation checks the local quotient in [@AEGS25, Example 6.4], not the realization of a Coble component.

For $Q=[0,2]^2$, take the two boundary fibers on $Y$ corresponding to the sides meeting at $(2,2)$ and $B\in|\mathcal O(2,2)|$. The del Pezzo ADE type of $(Y,C+B/2)$ is $D_4$, that of $(W,C_W)$ is ${}'D_3^{-}$, and the index-two type is ${}_2{}'B_2^{-}$. The two anticanonical double covers of $W$ branch over complementary pairs of its four torus-fixed $A_1$ points, as well as over $B_W$. For the triangular $Q$, take $C$ to be the sum of the boundary curves on $Y$ corresponding to the two sides meeting at $(2,2)$ and $B\in|\mathcal O_{\PP^2}(2)|$. The quotient $W$ is the quadratic cone; $(Y,C)$ has type $A_1$ and $(W,C_W)$ type $A_0^-$. The index-two cover branches over $B_W$ and the boundary divisor corresponding to the long side, with one $A_1$ point over each of its two transverse intersections with $B_W$ (two in total) and two further $A_1$ points over the apex. The index-one cover branches over $B_W$ and the apex and is isomorphic to $\PP^2$ [@AEGS25, §6.5].

For a polytope involution $\tau(x,y)=(x^{-1},-y)$, take $\iota_{\mathrm{En}}(x,y,z)=(x^{-1},-y,-z)$. In the affine $\widetilde A_{4n-1}$ row, use $d=2n$, $m=4n$ and the basis of @prop:affine-a-theta-automorphy. The involution $(x,y,z)\mapsto(qx^{-1},-y,-z)$ sends $T_i$ to $T_{-i}$, so the defining equation is invariant exactly when $c_i=c_{-i}$. In the finite $A_{4n-1}$ example, the symmetric equation has
$$
f=y^2+x^{-2n}+\sum_{i=1}^{2n-1}a_ix^{-2n+i}+a_{2n}
+\sum_{i=1}^{2n-1}a_{4n-i}x^{2n-i}+x^{2n},
\qquad a_i=a_{4n-i},
$$
giving $2n$ free parameters. Write $f=y^2+G(x)$, with $G(x)=G(x^{-1})$ as displayed. Since $u=y+\sqrt{-1}z$ and $v=y-\sqrt{-1}z$ satisfy $uv=y^2+z^2$, the equation is $uv+G(x)=0$, not $uv+f=0$. On the chart where elimination is defined the involution acts by $(x,u)\mapsto(x^{-1},-u)$ [@AEGS25, §6.6].

The polytope involution gives these further families [@AEGS25, §6.6]:

| ADE cover | Index-two type | Index-one type |
| --- | --- | --- |
| $A_{4n-1}$ | ${}_2{}''B_{2n}$ | ${}''D_{2n+2}$ |
| ${}^-A_{4n-3}^{-}$ | ${}_2{}''B_{2n-1}^{-}$ | ${}''D_{2n+1}^{-}$ |
| ${}'A_{4n-1}'$ | ${}_2{}''B_{2n}'$ | ${}''D_{2n+2}'$ |
| $\widetilde D_{4n}$ | ${}_2\widetilde B_{2n}$ | $\widetilde D_{2n+2}^{\prime\prime}$ |
| $\widetilde A_{4n-1}$ | ${}_2\widetilde C_{2n}$ | $\widetilde D_{2n+4}^{\prime\prime\prime\prime}$ |

In the first row $Y=\PP(1,1,2n)$ and its minimal resolution is $\mathbb F_{2n}$. The lifted involution fixes four points: two on the negative section and two on a positive section. Their images give four $A_1$ points in the quotient of $\mathbb F_{2n}$; after the contraction to $W$, three singularities remain. The one on $C_W$ has resolution chain with negatives of self-intersections $(2,n+1,2)$. The symmetry condition $a_i=a_{4n-i}$ yields the $2n$ parameters above. The corresponding formula for $A_{4n-3}$ has a fixed curve, so it does not define an Enriques-type involution [@AEGS25, §6.6].

## Components in stable Enriques degenerations

For the $(18,2,0)_1$ cusp of the degree-four hyperelliptic K3 moduli space, the maximal Type III degeneration has sixteen $A_0^-$ components; the other degenerations arise by smoothing double curves according to relevant elliptic subdiagrams. The $C_3$ drawing in the third row of [@AEGS25, Fig. 19] must be read as a primed $A_3$ diagram when passing from the full reflection diagram, with both $(-2)$- and $(-4)$-roots, to the $(-2)$ reflection diagram that labels components [@AE22, Fig. 15]. For the $(18,0,0)_1$ cusp, the maximal model starts with eighteen $A_0^-$ components. The blowup at $R\cap D_1$ on adjacent components, followed by contraction of the resulting fiber classes, produces the partially collapsed “smashed pumpkin” model. This edge contracts in every non-maximal degeneration; its adjacent components contract only when their $A_0^-$ conic sides have not been smoothed. Relevant maximal parabolic subdiagrams determine Type II components of affine ADE type [@AEGS25, §§7.1–7.2].

The Enriques quotient of a Type III K3 stable model is determined by the folding involution $J$ at each of the five cusps (@cons:fen2-cusp-involutions). At cusp $1$ the action on the spherical dual complex is antipodal, and the quotient has dual complex $\RP^2$; its components occur in exchanged pairs. At cusps $2$, $3$, and $4$ the action is a reflection, giving both exchanged components and fixed components of B type. At cusp $5$ the action agrees on the dual complex with the del Pezzo involution: every component is fixed and its quotient belongs to the torus-involution family above. The ramification divisor forms a cycle at cusps $1$ and $5$ and a chain at cusps $2$, $3$, and $4$. Type II components correspond to relevant connected parts of maximal parabolic subdiagrams, with the same folding rule [@AEGS25, §7C–D].

An exchanged pair of K3 components contributes one Enriques component whose normalization is either member of that pair. A fixed component contributes its quotient by the restricted involution. In the first maximal connected diagram of [@AEGS25, Fig. 19], the folded component is irreducible with normalization of type ${}^-E_8^-$; its two boundary sides are identified with each other. The gluing of all components follows the incidence edges of the folded Coxeter diagram [@AEGS25, §7C].

The Coxeter diagram and its folded elliptic or parabolic subdiagram therefore specify which component shapes and double curves survive. The invariant root coordinates $\ell_i$ specify the corresponding integral affine sphere or its Type II segment (@sec-ias-degenerations). An equivariant divisor model realizes that affine data; quotienting by the Enriques involution gives the dlt Enriques model, and contracting by the descended ramification divisor gives its KSBA pair [@AEGS25, §§4, 7]. On the moduli space, an irrelevant folded root labels a wall that this contraction erases. The union of Coxeter chambers under the subgroup generated by irrelevant reflections is a maximal generalized chamber. Its translates and their faces form the generalized Coxeter semifans of @thm:ksba_semitoroidal_En2 [@AEGS25, Def. 5.4, Lem. 5.5] (@def:generalized-coxeter-semifan).
