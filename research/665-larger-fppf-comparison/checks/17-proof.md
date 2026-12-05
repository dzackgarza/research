# Exact nonflat enhancement calculation on the symmetric deformation

## Result

Let $Q=\mathbb P^1_x\times\mathbb P^1_y$ and let $f_t$ be the bihomogenization of
$$
f_t=x^2+y^2+x^4+y^4+x^4y^4+t\,xy.
$$
Let $U\subset\mathbb A^1_t$ be an open on which the double covers $z^2=f_t$ and their minimal $A_1$-resolutions $c_t:X_t\to Z_t$ form the actual one-node invariant $(4,4)$ family. Such an open containing $0$ exists: at $t=0$ this is the accepted example in `thm:presentation-fails-on-complex-points`, and the node and smooth-elsewhere conditions are open. Put $U_0=\{0\}\subset U$.

Write $\iota=(-x,-y,-z)$ for the Coble involution and $j_0=(x,y,-z)$ for the deck of the map defined by $|H|$, $H=m^*\mathcal O_Q(1,1)$. If the Coble deck itself is excluded as a second involution, the full enhancement scheme over this line is
$$
\boxed{J_t\simeq U^{\sqcup3}\sqcup U_0^{\sqcup2}.}
$$
The three sections have labels $1,s,\tau s$ below, and the two special components have labels $a,b$. In particular $J_t\to U$ is finite unramified but is not flat. Its framed enhancement fibre has three points at every $t\ne0$ and five points at $t=0$. If the definition permits $j=\iota$, add one further copy of $U$; the counts are then four and six.

Only the section labelled $1$ is the presenting section $j_0$. The other labels act nontrivially on $Q$, whereas $j_0$ is the unique nonidentity deck transformation of the complete-$|H|$ map. At $t=0$, the special label $a$ is precisely the accepted nonpresented enhancement $k=(-x,y,z)$: its retained-involution quotient has $K^2=0$, whereas the presenting del Pezzo quotient has $K^2=8$. Thus the calculation enlarges, and does not identify away, the accepted counterexample.

## 1. Why the monomial labels are exhaustive

On each member, the section-ring description of the contraction gives $Rc_{t*}\mathcal O_X=\mathcal O_Z$, and the double-cover algebra is $\mathcal O_Q\oplus\mathcal O_Q(-2,-2)$. Consequently
$$
H^0(X_t,H)=H^0(Q,\mathcal O_Q(1,1)),
$$
and the complete linear system is the resolved double-cover map $m_t:X_t\to Q$ followed by the Segre embedding.

Every automorphism of the underlying polarized Coble cover, and every involution in an allowed enhancement, preserves $H$. It therefore induces an automorphism of $Q$ and of $m_t$. It also preserves the unique contracted node $p=(0,0)$ and commutes with the projection $\tau:(x,y)\mapsto(-x,-y)$ of $\iota$. The centralizer of $\tau$ in $\operatorname{Aut}(Q)$ consists, in each of the ruling-preserving and ruling-exchanging cases, of diagonal and anti-diagonal Möbius maps; fixing $p$ excludes the anti-diagonal ones. Thus its $Q$-action is
$$
g(x,y)=(\alpha x,\beta y)\quad\text{or}\quad g(x,y)=(\alpha y,\beta x).
$$

A lift to the double cover gives $f_t\circ g=\lambda f_t$ for some $\lambda\ne0$. Comparing the coefficients of $x^4,y^4,x^4y^4$ gives $\alpha^4=\beta^4=\lambda$ (in either order) and $\alpha^4\beta^4=\lambda$. Hence $\lambda^2=\lambda$, so $\lambda=1$ and $\alpha^4=\beta^4=1$. Therefore $g$ belongs to
$$
P=\mu_4^2\rtimes C_2,
$$
with $C_2$ exchanging the coordinates, and in fact to the exact stabilizer $P_{f_t}$. There are precisely two lifts of each such $g$, distinguished by the sign $\epsilon$ of $z\mapsto\epsilon z$.

For $(g,\epsilon)$ to be an involution one needs $g^2=1$ and $\epsilon^2=1$. On the smooth chart the nonzero two-form is $\omega=dx\wedge dy/z$, so
$$
(g,\epsilon)^*\omega=\frac{\det(g)}{\epsilon}\,\omega.
$$
Thus antisymplecticity forces the unique sign
$$
\epsilon=-\det(g).
$$
Conversely, every such pair with $g^2=1$ preserves $H$, commutes with $\iota$, and descends through $c_t$. On each geometric fibre it preserves $E\simeq\mathbb P^1$, so has a fixed point; at every fixed point, tangent eigenvalues are $(1,-1)$ by antisymplecticity, and linearization of the order-two action gives a smooth fixed curve.

There is also a relative version, needed on nonreduced test bases. Let $j$ be any of these involutions on the smooth $U$-family $X$. Its fixed scheme $X^j$ is formally smooth over $U$: lift a square-zero fixed point first to $X$ by smoothness; the lifts form a torsor under a tangent module, on which $j$ acts affinely, and averaging a lift with its $j$-image (with $2$ invertible) gives a fixed lift. Since $X^j$ is locally of finite presentation, it is smooth over $U$. Its geometric fibres are nonempty and smooth of pure dimension one. Thus $X^j\subset X$ is a relatively effective Cartier divisor by the relative divisor criterion (a finitely presented, base-flat closed subscheme which is fibrewise Cartier in a flat, finitely presented ambient family; Stacks Lemma 31.19.9, tag 062Y). Consequently this clause commutes with arbitrary base change; it is not being inferred merely from reduced fibres. On this explicit family $h_S$ is obtained by descending $m^*\mathcal O_Q(1,1)$, which is preserved by every $g\in P$, so the induced involution preserves $h_S$. Equivalently, on a geometric fibre the norm kills $\ker q^*$ by $2$ and the Picard group of the rational surface is torsion-free. The branch of $q$ is preserved because $j$ commutes with $\iota$. Hence all four tuple clauses hold over $U$ and after pullback. By `thm:all-isomorphism-target(1)`, the contraction and its compatible arrow introduce no further choice. This proves exhaustiveness, not merely a count of some involutions.

## 2. Exact coefficient equations and scheme decomposition

Use the labels
$$
a(x,y)=(-x,y),\qquad b(x,y)=(x,-y),\qquad \tau(x,y)=(-x,-y),
$$
$$s(x,y)=(y,x),\qquad \tau s(x,y)=(-y,-x).
$$
All five labels $1,a,b,s,\tau s$ have square one and determinant respectively $+1,-1,-1,-1,-1$. Their antisymplectic sheet signs are respectively $-1,+1,+1,+1,+1$. The label $\tau$ with sheet sign $-1$ is $\iota$ and is excluded from the displayed $J_t$.

The remaining coefficient equations are immediate:
$$
f_t\circ a=f_t\circ b=f_t-2t\,xy,
$$
whereas $1,s,\tau s$ preserve $f_t$ for every $t$. Hence the equalizers for $a,b$ are both $V(2t)=V(t)$ scheme-theoretically; over $\mathbb C[t]$, this is $U_0$, not an open generic region. The two other square-one exchange elements $(x,y)\mapsto(iy,-ix)$ and $(x,y)\mapsto(-iy,ix)$ cannot stabilize $f_t$, since they send the coefficient of $x^2$ to its negative. No other element of $P$ has square one after imposing these coefficient equations.

More directly, for $t\ne0$ the diagonal equations from $x^2,y^2,xy$ force $\alpha^2=\beta^2=1$ and $\alpha\beta=1$, leaving $\{1,\tau\}$; invariance of an exchange forces its two signs to be equal, leaving $\{s,\tau s\}$. Thus
$$
P_{f_t}=\{1,\tau,s,\tau s\}\simeq C_2^2\qquad(t\ne0).
$$
At $t=0$, the diagonal stabilizer is $\{1,a,b,\tau\}\simeq C_2^2$, and all four signed exchanges stabilize $f_0$. The signed exchanges are $s,\tau s,r,\tau r$, where $r(x,y)=(y,-x)$ has $r^2=\tau$. The presentation $D_8=\langle r,s\mid r^4=s^2=1,\ srs=r^{-1}\rangle$ identifies $P_{f_0}$ with the order-eight dihedral group. Its six square-one elements are $1,\tau,a,b,s,\tau s$. Removing $\iota$ therefore leaves five framed enhancements, against three for $t\ne0$.

Together with Section 1, these formulas prove the displayed coproduct decomposition. Finite unramifiedness follows because each component is either the identity on $U$ or the closed central-fibre inclusion $U_0\to U$.

## 3. Nonflatness and failure of first-order lifting

Take any affine open $V=\operatorname{Spec}R\subset U$ containing $0$. Since $R$ is a nonzero localization of $\mathbb C[t]$ at elements invertible on $V$, it is a domain and multiplication by $t$ is injective. On
$$
M=R^3\oplus(R/tR)^2,
$$
however, multiplication by $t$ has nonzero kernel. Tensoring the injection $R\xrightarrow{t}R$ with $M$ therefore fails to be injective, so $M$ is not $R$-flat. This is a proof for the total representing scheme, not just for an individual component.

Equivalently, the rank of $M\otimes\kappa(v)$ jumps from $3$ generically to $5$ at $0$; finite flat $M$ would be locally free of constant rank on the connected base $V$.

For the first-order base $D=\operatorname{Spec}\mathbb C[\varepsilon]/(\varepsilon^2)$ mapping $\varepsilon\mapsto t$, either special label would have to satisfy $2\varepsilon=0$. But $2\varepsilon\ne0$ in the dual numbers. Thus neither $a$ nor $b$ lifts to $D$. Base change of either special component gives $\operatorname{Spec}\mathbb C\to D$, which has no $D$-section; it is not a flat first-order family. Meanwhile the three persistent labels, including the presenting section $j_0$, do lift to $D$.

## 4. Exact arrow lifts and stabilizers

On this model the underlying polarized-cover automorphism group is
$$
G_t=P_{f_t}\times\mu_2,
$$
where $\mu_2=\{1,j_0\}$ changes the sheet sign. Sheet signs are central and a base element $h$ acts on enhancement labels by conjugation. Hence an underlying arrow $(h,\delta)$ lifts from $(Y_t,j_g,c_t)$ to $(Y_t,j_{g'},c_t)$ exactly when
$$
hgh^{-1}=g'.
$$
Compatibility with the contraction is then automatic by uniqueness. In particular the stabilizer at $j_g$ is $C_{P_{f_t}}(g)\times\mu_2$. In the strictly framed fibre over $\operatorname{id}_{Y_t}$, there is an arrow only between equal labels and it is unique, so the framed fibre is discrete as asserted above.

For $t\ne0$, $G_t\simeq C_2^2\times\mu_2$ has order $8$ and is abelian. Each of the labels $1,s,\tau s$ has singleton orbit and full stabilizer $G_t$. At $t=0$, the orbits and liftable subgroups are
$$
\begin{array}{c|c|c|c}
\text{labels}&\text{orbit size}&C_{P_{f_0}}(g)&|\operatorname{Aut}(Y_0,j_g,c_0)|\\ \hline
1\ (j_0)&1&P_{f_0}\simeq D_8&16\\
a,b&2&\{1,a,b,\tau\}\simeq C_2^2&8\\
s,\tau s&2&\{1,\tau,s,\tau s\}\simeq C_2^2&8
\end{array}
$$
Thus every underlying automorphism lifts at the canonical presenting enhancement, even though the framed fibre has five points at the central member. This also distinguishes the framed fibre points from the three unframed conjugacy classes at $t=0$.

## Verification

`nonflat_calculation.py` enumerates all 32 elements of $P$ exactly, checks associativity and inverses, verifies the generic and central stabilizers and square-one labels, computes the conjugacy orbits and centralizers, and checks the two equations $f_t\circ a=f_t\circ b=f_t-2txy$. Its output is in `nonflat_output.txt`. The algebraic arguments above, rather than this enumeration, prove the coefficient classification and nonflatness.
