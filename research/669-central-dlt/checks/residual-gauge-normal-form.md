# Bi-double-cover normal form and a computable central representative

Write \(\mu N_0\) for the logarithm of the supplied algebraic family, with
\(\mu=m\) the full multiplier recorded in
[typeii-central-constraint.md](typeii-central-constraint.md).

## Scope

All objects below are the accepted one-node Horikawa arc, not a new K3 example. The geometric inputs are `@prop:local-operators`, `@prop:del-pezzo-type-on-the-resolution`, `@prop:tuple-of-the-construction`, and `@prop:one-node-family` in `the-one-node-direct-projective-construction.md`, together with the reconstruction step of B24. No AE23/AEGS theorem is used.

Write $K=\mathbf C((t))$, $R=\mathbf C[[t]]$, $Y=\mathbf P^1\times\mathbf P^1$, and $G=\langle\iota_{\rm Co},\iota_{\rm dP}\rangle\cong(\mathbf Z/2)^2$.

## 1. The accepted tuple has a forced invariant presentation

On the generic resolved cover $\widehat X_K$, put $\rho=\iota_{\rm Co}\iota_{\rm dP}$. The two named involutions are nonsymplectic and $\rho$ is symplectic. The actual double-cover geometry gives the following quotient diagram.

1. $\widehat X_K/\iota_{\rm dP}=\widehat Y_K:=\operatorname{Bl}_pY_K$, and $\widehat X_K\to\widehat Y_K$ is the double cover branched along the smooth strict transform of the one-nodal $(4,4)$ branch curve. Its exceptional curve downstairs is $e$, with $\widehat\pi^*e=E$ and $e^2=-1$.
2. $\widehat X_K/\rho$ has precisely eight $A_1$ singularities. Indeed $\rho$ has eight isolated fixed points and no fixed curve (`@ex:product-eight-points`); locally its tangent action is $-\mathrm{id}$, with invariant coordinates $u^2,uv,v^2$. The minimal resolution is a K3 surface.
3. $\widehat X_K/\iota_{\rm Co}$ is smooth: its only divisorial fixed locus is the smooth curve $E$, and away from $E$ the action is free. Its Euler characteristic and second Betti number are
   $$\chi=\frac{24+\chi(E)}2=13,\qquad b_2=11,$$
   using $\chi(E)=2$ and rank $H^2(\widehat X,\mathbf Q)^{\iota_{\rm Co}}=11$.
4. The quotient by the whole group is
   $$\widehat X_K/G=Y_K/\tau\cong\mathbf P^1\times\mathbf P^1,$$
   because $\tau=[-1]\times[-1]$ and $\mathbf P^1/[-1]\cong\mathbf P^1$.

Thus the accepted tuple is intrinsically a bi-double cover. It is not an $F_4$ presentation. B24's reconstruction supplies the same quotient and fixes $\tau$ up to conjugacy, so coordinates can be chosen with
$$\tau([X_0:X_1],[Y_0:Y_1])=([X_0:-X_1],[Y_0:-Y_1]).$$

This presentation is also unique up to explicitly computable gauge. The branch divisor determines $F$ up to a nonzero scalar, which normalization at $q$ eliminates. A matrix commuting with $[-1]$ in $\operatorname{PGL}_2(K)$ is diagonal or anti-diagonal. Consequently the residual automorphisms of $(Y,\tau)$ are diagonal scalings and inversions in each factor, together with the possible swap of the two factors. Inversions and the swap can permute corners; **after the ordered corners $p,q$ are fixed, the residual group is exactly diagonal scaling $(K^\times)^2$**. These are precisely the transformations used below. A full K3 marking rigidifies the abstract marked surface, but it does not choose an integral coordinate trivialization of this residual quotient geometry.

In these coordinates every branch section is
$$F=\sum_{\substack{0\le i,j\le4\\i+j\equiv0\pmod2}}a_{ij}(t)
 X_0^{4-i}X_1^iY_0^{4-j}Y_1^j.\tag{1}$$
There are $3+2+3+2+3=13$ coefficients. The four corner coefficients are $a_{00},a_{04},a_{40},a_{44}$. Choose $p=([0:1],[0:1])$ and $q=([1:0],[1:0])$. The one-node normalization is
$$a_{44}=0,\qquad a_{00}=1,\qquad a_{04}a_{40}\ne0\ \text{in }K,$$
and the nondegenerate node at $p$ is
$$Q_p(u,v)=a_{24}u^2+a_{33}uv+a_{43}v^2,
\qquad4a_{24}a_{43}-a_{33}^2\ne0,\tag{2}$$
where $u=X_0/X_1,v=Y_0/Y_1$. The cover and actions are
$$z^2=F,\qquad
\iota_{\rm dP}:(y,z)\mapsto(y,-z),\qquad
\iota_{\rm Co}:(y,z)\mapsto(\tau y,-z).\tag{3}$$

## 2. Exact consequence for coefficient stripping

Let $v$ be the minimum of the finitely many valuations of the nonzero $a_{ij}$. Since $a_{00}=1$, one always has $v\le0$. Put $f=t^{-v}F$ and $\delta=v\bmod2$. The invariant form of (1) persists after every diagonal coordinate change and after stripping.

At the central fibre, independently of the unknown individual coefficients:
$$f_0(p)=0,\qquad (df_0)(p)=0.\tag{4}$$
This follows because the constant term and both linear terms at $p$ vanish identically in the invariant one-node family. Moreover the normalized value at $q$ is exactly
$$\boxed{\qquad f_0(q)=\begin{cases}1,&v=0,\\0,&v<0.\end{cases}\qquad}\tag{5}$$
If $v<0$, $\tau$-invariance makes the least order at $q$ even, so $q$ is a central singular or nonreduced branch point. The other two corner values can be zero or nonzero according to whether their original valuations equal $v$. No more precise singularity is forced by $Q$-contact one: that contact fixes the period-coordinate valuation, not the thirteen valuations in (1) or the normalized one-jets (2). By the uniqueness calculation above, allowing inversions or a factor swap only permutes these coefficients; it does not add an unexplained family of presentations.

This locates the coefficient indeterminacy inside the actual family. In particular, a central assertion that forgets the persistent singularity at $p$ is impossible, and negative $v$ has a computable geometric signature at $q$.

Inside one **fixed integral** $(Y_R,p,q)$ presentation, the same centralizer calculation leaves only diagonal $R^\times$-units (inversions would exchange corners). They do not change any valuation, so scalar stripping has a well-defined embedded $f_0$ up to central units there. The later changes occur because a $K$-isomorphism with nonconstant diagonal coefficients need not extend to that chosen integral $Y_R$. Coefficient stripping alone therefore cannot select or remove this global arc gauge, while every displayed gauge identification preserves the marked local system and exact $\mu N_0$.

## 3. A same-$K$ integral representative with completely explicit $f_0$

For integers $a,b$, define
$$g_{a,b}([X_0:X_1],[Y_0:Y_1])
 =([X_0:t^aX_1],[Y_0:t^bY_1]).$$
This is a $K$-automorphism of $Y_K$, commutes with $\tau$, and fixes all four corners. Pulling back (1) multiplies $a_{ij}$ by $t^{ai+bj}$ and leaves $a_{00}=1$. It therefore preserves the generic one-node condition, both actions (3), $H$ up to the explicit pullback line-bundle isomorphism, and the exceptional curve over $p$.

There is an integer $M$ such that $a=b=M$ makes every non-$a_{00}$ coefficient strictly positive in valuation: take
$$M(i+j)>-\operatorname{ord}_t(a_{ij})$$
for every nonzero coefficient with $(i,j)\ne(0,0)$. This is a finite condition and $i+j\ge2$. The transformed section is then its own integral stripping: $v=0$, $\delta=0$, and
$$\boxed{\qquad f_0=X_0^4Y_0^4.\qquad}\tag{6}$$
The corresponding integral model is the finite flat projective $R$-scheme
$$\mathfrak C^\sharp=\underline{\operatorname{Spec}}_{Y_R}
 (\mathcal O_{Y_R}\oplus\mathcal O_{Y_R}(-2,-2)w),\qquad w^2=f,$$
with the two regular actions $w\mapsto-w$ over $\mathrm{id}_Y$ and $\tau$. Relative double-cover duality gives
$$\omega_{\mathfrak C^\sharp/R}\simeq
 \pi^*(\omega_{Y_R/R}\otimes\mathcal O_{Y_R}(2,2))\simeq\mathcal O,$$
so this starting model is relatively $K$-trivial. No substitution $t=s^r$ occurs. The transformed generic cover is explicitly isomorphic over $K$ to the accepted cover by $g_{M,M}$. Consequently its marked pair and full integral local system, hence its exact $\mu N_0$, are those of the accepted arc; period contact and monodromy have not been replaced or rescaled.

There is a second, also exact, normalization of this same $K$-family. Let $n_{ij}>0$ be the cleared valuations and put
$$h=\min(n_{24},n_{33},n_{43}),$$
taking the minimum only over coefficients that are nonzero; this set is nonempty by (2). For every sufficiently large positive integer $N$, pullback by $g_{-N,-N}$ gives
$$oxed{\qquad v_N=h-6N<0,\qquad \delta_N\equiv h\pmod2.\qquad}	ag{6a}$$
Indeed $i+j$ is even, $a_{44}=0$, and the only exponent pairs with $i+j=6$ are $(2,4),(3,3),(4,2)$. After stripping, all lower-degree terms vanish centrally. Writing $H=\{(i,j):n_{ij}=h,i+j=6\}$ and $c_{ij}$ for the corresponding leading coefficients, the central branch is the constant Hessian triangle
$$oxed{\qquad f_0^{(N)}=\sum_{(i,j)\in H}c_{ij}
 X_0^{4-i}X_1^iY_0^{4-j}Y_1^j.\qquad}	ag{6b}$$
It is independent of sufficiently large $N$, vanishes at $q$, and is different from (6). Its exact support is the subset of $\{u^2,uv,v^2\}$ controlling the original node Hessian. Equation (6a) also says that an odd-parity integral presentation occurs in this diagonal sequence exactly when $h$ is odd. The period construction supplies neither $h$ nor these leading coefficients. Thus the indeterminacy is completely located in the actual arc; it is not a substitute counterfamily.


## 4. Every central stratum of (6), with both actions

Put $s=X_0^2Y_0^2$. The central algebra for (6) is
$$A_0=\mathcal O_Y[z]/(z^2-f_0)
 =\mathcal O_Y[z]/((z-s)(z+s)).\tag{7}$$
It has two smooth irreducible components
$$S_+=\{z=s\}\cong Y,\qquad S_-=\{z=-s\}\cong Y,$$
and is generically reduced along each. Their schematic intersection is
$$S_+\cap S_-=V(s)=D:=2L_x+2L_y,
\quad L_x=V(X_0),\quad L_y=V(Y_0).\tag{8}$$
Indeed in $A_0$ the sum of the ideals $(z-s)$ and $(z+s)$ is $(z,s)$. The central branch divisor itself is
$$V(f_0)=2D=4L_x+4L_y.$$
Thus every nonreduced branch component is known: $L_x,L_y$ have multiplicity four, their reduced supports meet only at $p$, and the order of $f_0$ at $p$ is eight. The normalization corner $q$ is off this central branch; the other two corners lie on $L_y$ and $L_x$, respectively. The central cover is reduced but is not the requested regular reduced-SNC total model.

The actions descend exactly as follows:
$$\begin{array}{c|c|c}
 &S_+&S_-\\ \hline
\iota_{\rm dP}&(y,s)\mapsto(y,-s)\in S_-&(y,-s)\mapsto(y,s)\in S_+\\
\iota_{\rm Co}&(y,s)\mapsto(\tau y,-s)\in S_-&(y,-s)\mapsto(\tau y,s)\in S_+\\
\rho&(y,s)\mapsto(\tau y,s)&(y,-s)\mapsto(\tau y,-s).
\end{array}$$
Here $s(\tau y)=s(y)$. Hence **both nonsymplectic involutions exchange the two central components**, while their symplectic product preserves each and restricts to $\tau$. On $D$, $\tau$ preserves each ruling line. The displayed algebra is not SNC. A final Kulikov model for $\mu N_0$ has $\mu+1$ components and $\mu$ elliptic double curves [@AE23, Proposition 3.3(3) and Theorem 3.13]. The fixed-curve specialization in `typeii-central-constraint.md` excludes adjacent-component exchange. For odd $\mu$, it excludes interval reversal and forces every final component to be preserved; the two exchanged graph valuations must then be replaced. For even $\mu$, reversal about the middle vertex remains possible, so that valuation conclusion requires a further argument. The required simultaneous regular model remains to be constructed for the supplied $\mu$.

## 5. Generic pair, $\mu N_0$, and effective root transport

The transformation in Section 3 is an isomorphism over the original $K$, not a stable-model substitution. It identifies $(H,E,R=2H-E)$ and both actions with those of the accepted generic fibre. Therefore $H^2=4$, $E^2=-2$, $R^2=14$, $R.E=2$ and $B_\kappa.E=2(1-\kappa)$ are unchanged, and the monodromy logarithm remains exactly the accepted $\mu N_0$. There is no base-change exponent.

Blow up the invariant horizontal node section $\{p\}\times\operatorname{Spec}R$ in this explicit integral cover. Over $K$ this is precisely the accepted $A_1$ resolution, so its exceptional curve is $E_K$. Both involutions lift regularly to the blow-up because the centre and equation are invariant. Take the Zariski closure of the generic exceptional curve in the blown-up proper model. It is integral and dominant over the DVR, hence flat, and gives a nonzero effective central one-cycle. Closedness of the fixed schemes shows that this cycle stays in the central fixed locus of the covering action and is preserved by the other action. This is effective root retention on the actual normalized representative; it is **not** a purity, adaptedness, nefness, or reduced-SNC assertion.

The remaining filling problem is therefore sharply located: modify (7), after its horizontal $A_1$ resolution, to a crepant regular reduced-SNC model on the same trait, while changing the component-swapping central action described above and retaining this effective root and a positive multiple of $B_\kappa$ away from all central strata. The period arc alone supplies neither the required modification nor a canonical initial tropical face.
