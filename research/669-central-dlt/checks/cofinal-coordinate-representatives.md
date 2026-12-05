# Same-$K$ coordinate realizations of the accepted arc, and the exact remaining coefficient datum

## Conclusion

The contact-one analytic construction does **not** supply a numerical branch section from which its original $(v,\delta,f_0)$ can be evaluated. More precisely, it does not specify an integral coordinate presentation of the Horikawa quotient, a linearization at a fixed corner, or the valuations of the coefficients of $F$.

This note does something more specific than record that absence. Starting with the *actual, but unnamed*, branch section $F$ of the accepted $K=C((t))$-fibre, it constructs explicit finite flat double covers over $C[[t]]$, all isomorphic over the **same** $K$ to the accepted marked generic family. For a cofinal sequence of these representatives:

* the least valuation is $2N+h$, so the coefficient parity is exactly $h\bmod 2$;
* the entire central branch is the explicit quadratic section $Ax^2+Bxy+Cy^2$;
* its homogeneous central equation has the nonreduced factor $x_0^2y_0^2$.

Here
$$h=\min\{v(c_{20}),v(c_{11}),v(c_{02})\}$$
and $(A,B,C)$ are the leading coefficients of
$t^{-h}(c_{20},c_{11},c_{02})$, with the coefficients taken at the persistent node. Thus the original problem, for these explicit representatives, is reduced exactly to the valuation and three leading constants of the quadratic jet. Those four data are not present in B24/B25 or in the contact-one descent. There is still no reduced-SNC filling or adapted chamber claim.

## 1. What the period construction fixes

B24 (`thm:B24`, *The exact period image of the one-node cover tuples*) identifies the fine fully marked one-node space with the explicit open $O$, and reconstructs a resolved one-node Horikawa cover with both involutions, $H$, and the exceptional class at every point of $O$. B25 (`thm:B25`, *Universal monodromy of the one-node cover-tuple stack*) identifies the local period charts of the fine marked space with $O$ and identifies its universal anti-invariant monodromy with $\Gamma_{\rm lab}$. These are exactly the existence statements used below; no broader period coverage is assumed.

In `research/669-marked-cusp245-arc/work/global-marking.md`, §4.2, the selected analytic branch satisfies
$$Q\circ\gamma(t)=ct(1+O(t)),\qquad c\ne0,$$
and the universal family is pulled back to the universal cover of the punctured branch and descended by the monodromy identification. The alternative presentation in `cusp245_exact_arc.md`, §3.1, uses local period equations $x_i=a_iq$ and $q=t$. Neither assertion is a formula in the thirteen coefficients of an invariant $(4,4)$ section. The descent in §3.2 specifies the full lift
$$G_0=\mathrm{id}_{S_{\rm Co}}\oplus\exp(N_{0,T}),$$
and uses marked Torelli to obtain the endpoint isomorphism. This fixes the generic marked family and exact $N_0$, but it does not select Laurent coefficients in a presentation of $Y$.

In particular, the period arc must not be confused with an algebraic arc
$$t\longmapsto [c_{ij}(t)]\in B\subset |\mathcal O_Y(4,4)|^\tau.$$
No such map, and no integral trivialization of the Horikawa linearization after Torelli descent, is supplied by the accepted text.

## 2. Exact coordinate action on the actual branch section

For this construction, take the supplied algebraic generic fibre with
logarithm $\mu N_0$, where $\mu=m$ is the full multiplier in
`typeii-central-constraint.md`. The contact-one analytic period calculation
above has logarithm $N_0$; its formal or algebraic realization over the
original trait is a separate requirement. The coordinate changes below
preserve the supplied multiplier.


Use coordinates $([x_0:x_1],[y_0:y_1])$ on $Y$, put $x=x_1/x_0$, $y=y_1/y_0$, and take the node at $p=(0,0)$. The invariant affine monomials are $x^iy^j$ with
$$0\le i,j\le4,\qquad i+j\equiv0\pmod2.$$
Write the actual branch section as
$$F=\sum_{i+j\ \mathrm{even}}c_{ij}(t)x^iy^j\in V_K,
\qquad V=H^0(Y,\mathcal O_Y(4,4))^\tau.$$
The monomial description and the node criterion are the statements in `writing/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md`, `sec-invariant-system` and `lem:node-condition`. The family hypotheses are those of `@prop:one-node-family` in `writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group/the-one-node-direct-projective-construction.md`: the branch has exactly one ordinary node at the chosen fixed corner, is smooth elsewhere, and its coefficient is nonzero at a second fixed corner. Thus the following three facts hold over $K$ and are all that is used below:

1. $c_{00}=0$, since the branch passes through $p$;
2. $c_{44}\ne0$ in $K$, since a second fixed corner is off the branch;
3. $c_{11}^2-4c_{20}c_{02}\ne0$ in $K$, since $p$ is an ordinary node on the generic fibre.

For integers $n,m$, let
$$\phi_{n,m}(x,y)=(t^n x,t^m y).$$
This is an automorphism of $Y_K$ commuting with $\tau(x,y)=(-x,-y)$. Its pullback section is
$$F_{n,m}=\phi_{n,m}^*F
 =\sum c_{ij}(t)t^{ni+mj}x^iy^j. \tag{2.1}$$
The same formula holds after an inversion in a projective coordinate: replacing $x$ by $t^n/x$ and homogenizing sends the coefficient at $(i,j)$ to the coefficient at $(4-i,j)$, with the same factor $t^{ni}$.

On the singular double covers, an isomorphism over $K$ is
$$\{z_{n,m}^2=F_{n,m}(p)\}\longrightarrow \{z^2=F(q)\},
\qquad (p,z_{n,m})\longmapsto(\phi_{n,m}(p),z_{n,m}). \tag{2.2}$$
It commutes with the deck involution and, because $\phi_{n,m}\tau=\tau\phi_{n,m}$, with the covering involution. It pulls back $\mathcal O_Y(1,1)$ to the same class and carries the one-node section to the one-node section. After the generic minimal resolution, the full marked tuple $(H,E,\iota_{\rm dP},\iota_{\rm Co})$ is transported, as are
$$R=2H-E,\qquad B_\kappa=R+\kappa E.$$
Transporting the accepted full marking through (2.2) identifies the two integral local systems with the same operator $\mu N_0$. The parameter is literally the same $t$; no substitution $t=s^r$ occurs.

Let
$$v_{n,m}=\min_{i,j}\bigl(v(c_{ij})+ni+mj\bigr),\qquad
 f_{n,m}=t^{-v_{n,m}}F_{n,m},\qquad
 \delta_{n,m}\equiv v_{n,m}\pmod2.$$
Excluding $c_{00}=0$ from the minimum is immaterial because its valuation is infinite. Exactly as in the accepted normalization,
$$w=t^{(\delta_{n,m}-v_{n,m})/2}z_{n,m}
\quad\Longrightarrow\quad w^2=t^{\delta_{n,m}}f_{n,m}. \tag{2.3}$$
The exponent is an integer. This is a finite flat projective $R$-scheme, $R=C[[t]]$, with trivial relative dualizing sheaf and the two regular commuting actions $w\mapsto-w$ over $\mathrm{id}_Y$ and $\tau$. Equation (2.2), followed by the scalar cover-coordinate change (2.3), identifies its $K$-fibre with the accepted generic family. Hence the generic marked pair and exact $\mu N_0$ are preserved and no ramified base change is made.

### Fixed-presentation versus coordinate-dependent parity

If the coordinates on $Y$ and the linearization are fixed, replacing $F$ by $a^2F$, $a\in K^\times$, changes $v$ by $2v(a)$ and leaves $\delta$ and $f_0$ unchanged up to a unit. Multiplication by a non-square is not allowed: it generally gives a different quadratic twist over $K$. Likewise, automorphisms of a fixed integral $Y_R$ have $n=m=0$ in (2.1), so coefficient stripping is well-defined in that fixed presentation.

The accepted construction, however, does not fix an integral coordinate model. The $K$-automorphisms $\phi_{n,m}$ are genuine isomorphisms of the generic marked family, but their coefficient valuations differ. Thus an intrinsic parity of the arc cannot be quoted without specifying that presentation. This is separate from the numerical gap for the particular presentation chosen in `actual-arc-formal-double-cover.md`.

The following exact computation shows that this is not a merely verbal coordinate ambiguity. Suppose an integral presentation of the actual $F$ has $c_{44}$ and $c_{11}$ units, every coefficient with $i=0$ of order at least $2$, and all remaining coefficients integral. Initially $v=0$ and $\delta=0$. After $\phi_{1,0}$, the terms with $i=0$ still have order at least $2$, every term with $i\ge1$ has new order at least $1$, and the $xy$ term has order exactly $1$. Hence
$$v_{1,0}=1,\qquad \delta_{1,0}=1.$$
The two normalized covers have opposite parities, yet (2.2) identifies their generic marked families and their exact $\mu N_0$. If, in addition, $c_{13}$ has positive order and no other unit coefficient has $i=1$, then the second central branch is exactly $xy$; its higher-degree terms all specialize to zero. This calculation is a test on the coefficient data of the *same actual section*, not a replacement family. The accepted arc does not state whether these (or any other) valuation inequalities hold, so it cannot be used to select between such normalized coordinate models.

## 3. A representative whose central branch is only the node quadratic jet

Define, for $d\in\{2,4,6,8\}$,
$$a_d=\min_{i+j=d}v(c_{ij}),$$
taking $a_d=+\infty$ if there are no such nonzero coefficients. The node conditions imply $a_2<\infty$ and $a_8<\infty$; denote $h=a_2$.

Apply $\phi_{N,N}$. By (2.1), all monomials of total degree $d$ acquire the factor $t^{Nd}$. Consequently
$$v_{N,N}=\min\{2N+a_2,4N+a_4,6N+a_6,8N+a_8\}. \tag{3.1}$$
Choose $N$ so large that
$$2N+h<dN+a_d\qquad(d=4,6,8,\ a_d<\infty). \tag{3.2}$$
For example, it suffices that $N>(h-a_d)/(d-2)$ for every finite $a_d$ with $d\ge4$. There are only three such inequalities. Then
$$\boxed{v_{N,N}=2N+h,\qquad \delta_{N,N}\equiv h\pmod2.} \tag{3.3}$$
Moreover
$$f_{N,N}
 =t^{-h}(c_{20}x^2+c_{11}xy+c_{02}y^2)
 +\sum_{d=4,6,8}t^{N(d-2)-h}\sum_{i+j=d}c_{ij}x^iy^j. \tag{3.4}$$
Every higher-degree summand has positive $t$-order by (3.2). Write
$$t^{-h}c_{20}=A+O(t),\qquad
 t^{-h}c_{11}=B+O(t),\qquad
 t^{-h}c_{02}=C+O(t).$$
At least one of $A,B,C$ is nonzero, and
$$\boxed{f_{N,N}(0)=Ax^2+Bxy+Cy^2.} \tag{3.5}$$
So for this same-$K$ representative the parity is exactly $h\bmod2$, and the entire central branch is computed by the three leading coefficients $A,B,C$. No higher-order coefficient of $F$ survives at the centre.

Homogeneously, (3.5) is
$$f_{N,N}(0)=A x_1^2x_0^2y_0^4
 +B x_0^3x_1y_0^3y_1
 +C x_0^4y_0^2y_1^2
 =x_0^2y_0^2R_{A,B,C}, \tag{3.6}$$
where
$$R_{A,B,C}=A x_1^2y_0^2+B x_0x_1y_0y_1+C x_0^2y_1^2
 \in H^0(Y,\mathcal O_Y(2,2)). \tag{3.7}$$
Thus the central branch divisor is
$$2\{x_0=0\}+2\{y_0=0\}+\operatorname{div}(R_{A,B,C}). \tag{3.8}$$
It is always nonreduced, even when $B^2-4AC\ne0$ and the singularity at the original node $p$ is an ordinary double point. This explains why these models do not contradict the accepted double-point-only obstruction: their central data always contain nonreduced components.

The complete factorization of the residual curve is also explicit. Over $C$, write
$$Ax^2+Bxy+Cy^2=(\alpha_1x+\beta_1y)(\alpha_2x+\beta_2y),$$
and put $L_i=\alpha_i x_1y_0+\beta_i x_0y_1$. Direct expansion gives
$$R_{A,B,C}=L_1L_2,\qquad B^2-4AC=(\alpha_1\beta_2-\alpha_2\beta_1)^2. \tag{3.9}$$
The two factors coincide up to a scalar exactly when $B^2-4AC=0$; in that case $R_{A,B,C}$ is a square. If $\alpha_i\beta_i\ne0$, then $L_i$ is a smooth irreducible $(1,1)$-curve. If exactly one of $\alpha_i,\beta_i$ is zero, $L_i$ factors as two distinct coordinate rulings. For example, $Q=xy$ gives
$$f_{N,N}(0)=B\,x_0^3x_1y_0^3y_1,$$
with four coordinate lines of multiplicities $3,1,3,1$. When the two $L_i$ are irreducible and distinct, they meet transversely at two points. Together with (3.8), this lists every nonreduced component and expresses every singular point of the reduced central branch as a component intersection. At the original $p$, the local quadratic part is simply $Ax^2+Bxy+Cy^2$, which is an ordinary node exactly when its discriminant is nonzero.

The two actions on (2.3) are exactly $w\mapsto-w$ over $\mathrm{id}_Y$ and over $\tau$, and the generic identities $B_\kappa.E=2(1-\kappa)$, $R^2=14$, and $R.E=2$ are transported by (2.2). No claim is made that their classes on this particular central scheme are nef or adapted.

## 4. Why exact $\mu N_0$ does not supply the missing parity

The following descent computation also rules out repairing the gap by a monodromy argument alone. Fix $f$ and compare the two models
$$\mathfrak C_0=\{z^2=f\},\qquad \mathfrak C_1=\{w^2=tf\}.$$
After $t=s^2$, the substitution $w=sz$ identifies $\mathfrak C_1$ with $\mathfrak C_0$. Under the deck transformation $s\mapsto-s$, the two descents differ by $z\mapsto-z$: indeed $w/s$ changes sign while $w$ is invariant. Consequently, if $M_0,M_1$ are the full $t$-loop monodromies and $\sigma=(\iota_{\rm dP})^*$, then
$$M_1=\sigma M_0,\qquad \sigma M_0=M_0\sigma,\qquad M_1^2=M_0^2,$$
up to the harmless inverse convention for a loop. If one of these families has the accepted unipotent monodromy $\exp(\mu N_0)$, the other therefore has monodromy $\sigma\exp(\mu N_0)$. Since $\sigma$ is a nontrivial finite-order isometry, $\sigma^2=1$, and $[\sigma,\mu N_0]=0$, this product is its commuting Jordan decomposition: $\sigma$ is the semisimple part and $\exp(\mu N_0)$ is the unipotent part.

Exact unipotent $\mu N_0$ selects one member of the quadratic-twist pair, but it does not evaluate the coefficient valuation of an unnamed $F$. Once the actual $F$ is fixed, equation (3.3) computes the parity of the displayed large-$N$ representative directly; once $F$ is not fixed numerically, $\mu N_0$ supplies no value of $h$.

## 5. Precisely located indeterminacy and remaining obstruction

For the particular normalized model in `actual-arc-formal-double-cover.md`, the missing numerical input is its chosen $F$ together with the $Y_K$-coordinate and linearization choices. Coefficient stripping is valid and parity-stable under square rescalings in that fixed presentation, but the accepted period/descent construction does not calculate those coefficients.

For the explicit representatives (2.3) with $N$ satisfying (3.2), the gap is smaller and completely explicit:

* **valuation datum:** $h=\min(v(c_{20}),v(c_{11}),v(c_{02}))$;
* **central branch datum:** the three leading constants $A,B,C$ of $t^{-h}(c_{20},c_{11},c_{02})$.

Without them, neither $\delta_{N,N}$ nor $f_{N,N}(0)$ has a numerical value. The contact-one equation $Q=ct(1+O(t))$, the cusp lattice, and the exact full monodromy $G_0$ do not state them. The nonreduced factorization (3.8) is proved for every representative in this cofinal sequence.

Accordingly, this is a precisely located indeterminacy in the accepted coefficient presentation, not a nonexistence assertion about the arc. The same-$K$, base-index-one, equivariant integral models (2.3) and their central factorization are a concrete modification step. What remains for a filling is the actual ARC-SEMISTABLE modification after choosing coefficient data: a crepant regular reduced-SNC model with both regular actions, followed by the relatively big/nef extension and an invariant adapted section avoiding central strata. This note does not construct that model, does not establish central $B_\kappa$-adaptedness, and does not claim a new root-closure theorem. The accepted root datum is preserved on the generic fibre by (2.2), and exact $\mu N_0$ is preserved without any forbidden ramified base change.
