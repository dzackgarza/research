# Cusp 245: the pure D8 branch specialization is still undetermined

## Status

The accepted total cohomology identifies the central section ring, but it does
not choose an effective null configuration. Explicit Type II end models with
all of the following invariants nevertheless have different null sets:

- $K_V=-E$, $E^2=K_V^2=0$ and $b_2(V)=\rho(V)=10$;
- ramification restriction $R^2=8$ and $R.E=4$;
- nef, big and semiample $H=rR$, with conductor degree $H.E/2=2r>0$.

These examples are alternate end models, not alternative cusp-245 smoothings.
Their purpose is to prove why an actual branch presentation is indispensable.
The pure $\widetilde D_8$ branch construction also gives the normal-bundle
calculation needed for d-semistability of each corresponding two-end model.

## One branch family

Let $Y=\mathbb P^1\times\mathbb P^1$, with classes $s,f$ satisfying
$s^2=f^2=0$ and $s.f=1$, and fix the ruling $C=s$. Put $A=s+2f$ and choose a
reduced branch curve $B\in|2A|=|2s+4f|$ transverse to $C$. The class $A$ is
ample. Let $\pi:S\to Y$ be the double cover branched over $B$, with reduced
ramification divisor $R$, and let $D=\pi^{-1}C$. Double-cover adjunction and
the projection formula give

$$K_S=-D,\qquad R^2=2A^2=8,\qquad R.D=2A.C=4,\qquad D^2=2C^2=0.$$

The curve $D$ is elliptic because $B.C=4$; its double cover of $C$ ramifies at
$B\cap C$. The ramification divisor $R$ is ample since $\pi$ is finite and $A$
is ample. Coordinates $([x:u],[y:v])$ on $Y$ with $C=(v=0)$ give the family

$$F_t=x^2u^2v^2+(u^4+x^4)y^2+t(u^4+x^4)v^2.$$

Let $B_t=(F_t)$, of bidegree $(4,2)$. Its restriction to $C$ is
$(u^4+x^4)y^2$, with four simple roots and no dependence on $t$. Hence every
model has the same elliptic boundary. The smooth branch case and the
crepant-resolution case have $q=p_g=P_2=0$, hence are rational, and Noether's
formula plus $K^2=0$ gives $b_2=\rho=10$.

## Smooth member: empty null configuration

On the chart $u=v=1$,

$$F_1=x^2+(1+x^4)(y^2+1).$$

If $y\ne0$, the $y$-derivative forces $1+x^4=0$, and $F_1$ reduces to $x^2$,
so $x=0$, incompatible with $1+x^4=0$. If $y=0$, the $x$-derivative $2x(1+2x^2)$ forces either $x=0$ or $x^2=-1/2$. In the first case $F_1=1$; in the second it is $3/4$. Hence the chart has no simultaneous zero and critical point. The other symmetric chart has the same form, so $B_1$ is smooth, as is the cover. Put $V=S$ and $E=D$. Then
$R$ is ample, so $\mathcal N_H=\varnothing$ for every positive $r$ and
$H=rR$. The requested effective divisor is simply $rR\in|rR|$. In the basis
$(R,E)$, the complete display is

$$\begin{pmatrix}8&4\\4&0\end{pmatrix},\qquad
(H.E,H^2)=(4r,8r^2).$$

## Two-node member: a $2A_1$ null configuration

On the same chart,

$$F_0=x^2+(1+x^4)y^2,$$

which has an ordinary node $x^2+y^2$ at $(0,0)$. The symmetric chart has the
same node. The derivative calculation above, now with constant term $0$,
shows there are no further singularities on these charts, while the four
points on $C$ remain transverse. This is ordinary $A_1$ branch geometry, so
the cover has exactly two $A_1$ points away from $D$.

Let $\nu:V\to S$ be the minimal resolution, with exceptional curves $C_1,C_2$,
put $E=\nu^*D$, and let $R_V=\nu^*R$. Crepancy gives $K_V=-E$, hence
$K_V^2=E^2=0$. Projection formula gives the same
$R_V^2=8$ and $R_V.E=4$, while $H=rR_V$ is big and semiample. Since $R$ is
ample downstairs, every nonexceptional curve has positive degree. Hence

$$\mathcal N_H=\{C_1,C_2\},\qquad C_i^2=-2,\qquad H.C_i=E.C_i=0,$$

and in the order $(C_1,C_2,E)$ the complete matrix is

$$\begin{pmatrix}-2&0&0\\0&-2&0\\0&0&0\end{pmatrix},\qquad
(H.C_1,H.C_2,H.E)=(0,0,4r).$$

Write $\widehat R_0$ for the strict transform of the ramification divisor.
The standard resolution of a Cartier ramification divisor at an $A_1$ point
gives $\nu^*R=\widehat R_0+C_1+C_2$. Thus $r\nu^*R\in|H|$ is an effective
divisor containing both null curves. In the order
$(\widehat R_0,C_1,C_2,E)$ its full component matrix is

$$\begin{pmatrix}4&2&2&4\\2&-2&0&0\\2&0&-2&0\\4&0&0&0\end{pmatrix},$$

with $R_V$-degrees $(8,0,0,4)$. These identities also follow directly by
subtracting $C_1+C_2$ and applying the projection formula. The exact replay
is `computations/reports/coble_cusp245_null_alternatives.py`, with output in
`computations/reports/coble_cusp245_null_alternatives-run.txt`.

## Two-copy and quotient checks

In the smooth pure $\widetilde D_8$ model, $D=\pi^{-1}C$ and $C^2=0$, so its
normal bundle is pulled back from the trivial normal bundle of $C$. It stays
trivial on $E$ after resolving the interior $A_1$ singularities. Two copies of
$V$ glued by their prescribed nonzero $\tau\in E[2]$ therefore meet the
normal-bundle criterion used in AE22, Lemma 7.1. The exchange involution is
fixed-point-free, acts by $\tau$ on the preserved double curve, and produces
the nonnormal quotient with normalization $V$ self-glued by $\tau$.
Translation preserves the ramification set $E[2]$ on $E$, so the two effective
ramification restrictions glue. After replacing a line bundle by a positive
Cartier multiple if needed, it descends to give $H=rR$ on $V$.
The conductor degree is $2r>0$. Descended semiampleness follows from
ampleness before the crepant resolution.

These checks do not assert that either model has been identified with the
actual global cusp-245 degeneration or its period point. They establish that
the recorded local Type II hypotheses alone cannot select the null set.

## The precise remaining theorem

The needed effective statement is:

> Construct, for the actual cusp-245 end, a birational contraction $q:V\to S$,
> a smooth rational base $(Y,C)$ with $M=-(K_Y+C)$ ample, and an explicit
> reduced branch curve $B\in|2M|$ transverse to $C$ such that $S\to Y$ is its
> double cover, $E=q^*\pi^{-1}C$, and $R=q^*\pi^*M$. Specify the centres of
> $q$ and the effective singularity scheme of $B$, and prove that this is the
> specialization occurring in the AEGS stable contraction.

Projection formula then identifies the null curves as the $q$-exceptional
curves and the exceptional curves over the listed singularities, with the
full Du Val intersection matrix computed from the centres and resolutions.
Pulling back an explicit member of $|mrM|$ supplies the effective divisor.
If one grants the stronger pure-$\widetilde D_8$ reading, this reduces to:

> Determine $\operatorname{Sing}(B_{245})$ away from $C$ for the actual
> $(4,2)$-branch (or, equivalently, identify $\operatorname{Exc}(\nu)$).

The smooth and $2A_1$ examples prove that even the branch class, volume,
boundary, quotient and polarization data do not answer that question. A
$\widetilde D_{16}$ root label supplies none of $q,(Y,C),B$ or the singularity
scheme. Total vanishing, base change and semiampleness supply no more.

Consequently $\mathcal N_H$ remains open. No normalized retained contraction,
induced $\tau$-gluing, log-canonical index, $\widetilde D''_{10}$ label,
Enriques modulus or direct regular Coble action is assigned. Research #669,
its dlt/stable-Proj/component-classification obligations and the direct Coble
construction remain open.
