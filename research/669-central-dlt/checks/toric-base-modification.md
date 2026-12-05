# Exact base-first and toric checks on the normalized strict cover

## Result and scope

This is a modification of the **actual same-$K$ normalized strict cover**, not
another normalization. It gives an explicit crepant double-cover base
blow-up, its exact action and fixed-root transport, and a checked terminal
normal form. It does **not** produce the requested regular reduced-SNC
chamber. In particular, no adapted-section, global-dlt, section-ring, or
conductor theorem is invoked.

Let $\mathfrak X\to\operatorname{Spec}R$ be the strict cover in
`explicit-root-scheme.md`. In the displayed fixed-node chart its equation is
$$u^2=\Phi(x,Y,t),\qquad \Phi_0=x^6Y^4,\qquad s_0=x^3Y^2.$$
The persistent-node restriction $\Phi(0,Y,t)$ is the quadratic Hessian on the
exceptional line. The actual strict actions are
$$\iota_{\rm dP}=(x,Y,u,t)\longmapsto(x,Y,-u,t),\qquad
 \iota_{\rm Co}=(-x,Y,u,t).$$
In particular $\Phi$ is even in $x$. Nothing below assumes a uniform normal
form for its positive $t$-terms, and no substitution $t=s^r$ is made.

## 1. The ordinary central base blow-up of $e$

Blow up the central curve $e$ in the blown-up quadric. Locally its ideal is
$(x,t)$, with $Y$ a coordinate along the curve. Call the base blow-up
$b:Y'\to\widetilde Y$ and its exceptional divisor $P$. This center has
codimension two, so
$$K_{Y'}=b^*K_{\widetilde Y}+P,\qquad b^*(t)=S'+P$$
as divisors in the chart where $S'$ is the strict old central base. To retain
the finite flat double cover and trivial relative dualizing sheaf, use
$$M'=b^*M(-P),\qquad \pi':\mathfrak X'\to Y',\qquad u=Pv$$
in every chart in which $P$ denotes a local equation of the exceptional
divisor. The corrected equation is
$$v^2=\widehat\Phi:=b^*\Phi/P^2.$$
Indeed
$$\omega_{\mathfrak X'/R}=\pi'^*(K_{Y'}+M')
 =b_{\mathfrak X}^*\pi^*(K_{\widetilde Y}+M)
 \simeq\mathcal O_{\mathfrak X'}.$$
The map is projective, is an isomorphism over $K$, and has reduced simple
normal-crossing **base** central fibre. It changes neither the generic marked
pair nor the local system.

### Chart A: $x=\xi\tau$, $t=\tau$, $u=\tau v$

Here $P=\{\tau=0\}$. The actions lift as
$$\iota_{\rm dP}:(\xi,Y,\tau,v)\mapsto(\xi,Y,\tau,-v),\qquad
 \iota_{\rm Co}:(\xi,Y,\tau,v)\mapsto(-\xi,Y,\tau,v).$$
They are regular and commute, and $\iota_{\rm Co}$ fixes $\xi=\tau=0$
pointwise.

### Chart B: $x=\chi$, $t=\chi\theta$, $u=\chi v$

Here $P=\{\chi=0\}$ and $S'=\{\theta=0\}$, so $t=\chi\theta$. The actions are
$$\iota_{\rm dP}:(\chi,Y,\theta,v)\mapsto(\chi,Y,\theta,-v),\qquad
 \iota_{\rm Co}:(\chi,Y,\theta,v)\mapsto(-\chi,Y,-\theta,-v).$$
Again they preserve the equation and commute. These sign changes are needed;
one cannot use $(\chi,\theta,v)\mapsto(-\chi,\theta,v)$.

## 2. The exact $\omega$-trichotomy

At the generic point of $e$, give $x$ and $t$ weight $1$, and give $Y$ weight
$0$. For every monomial of $\Phi$ set
$$\operatorname{wt}(x^iY^jt^n)=i+n,$$
and let $\omega$ be the minimum weight occurring. The central monomial gives
weight $6$, so $\omega\le 6$. The same finite coefficient set determines the
two charts; $\omega$ is the divisorial valuation of $\Phi$ along $P$.

**Case $\omega<2$.** Then $\widehat\Phi$ has a pole along $P$. The corrected
square-root algebra is not the required integral finite flat cover. An
ordinary blow-up followed by omitting the root correction would instead change
$K_{\mathfrak X/R}$.

**Case $\omega>2$.** The branch divisor contains $P$ with coefficient
$\omega-2>0$. At the generic central point of $P$ the central equation is
$v^2=0$. Hence the new central cover is nonreduced, even though the base
central fibre is reduced SNC and the cover still has trivial dualizing sheaf.

**Case $\omega=2$.** This is the only case with an integral cover and no
vertical branch along the generic new central component. There is a useful
exact simplification. Positive-$t$ monomials have $n\ge1$, and nonzero
$x$-exponents are positive and even, hence at least $2$. The **only** possible
weight-two monomial is therefore $t^2H(Y)$. Thus
$$\Phi=x^6Y^4+t^2H(Y)+\Phi_{>2},$$
where every monomial of $\Phi_{>2}$ has weight at least $3$. Chart A gives
$$\widehat\Phi=\tau^4\xi^6Y^4+H(Y)+\tau\Psi(\xi,Y,\tau),$$
so the new central cover is generically the reduced equation $v^2=H(Y)$.
Chart B is more consequential:
$$\boxed{\quad v^2=\chi^4Y^4+\theta^2H(Y)+\chi\Psi(\chi,Y,\theta).\quad}
\tag{2.1}$$
On the line $L=\{v=\chi=\theta=0\}$ in $P\cap S'$, every derivative of the
right-hand side vanishes. Explicitly, the two leading terms have zero
first derivative there; the remainder has a factor $\chi$, while $\Psi$
contains $\theta$ in every positive-$t$ term and has weight at least $3$.
Consequently $\mathfrak X'$ is singular along every point of $L$ in this
chart, independently of $H$ and of all higher coefficients. Taking
$\partial/\partial Y$ does not help, because $\theta^2H_Y$ and
$\chi\Psi_Y$ also vanish on $L$.

Therefore **one ordinary $e$-blow-up never gives a regular reduced-SNC
model**: it is either nonintegral after the required root correction,
centrally nonreduced, or still singular along (2.1).

## 3. The other graph curves: the same calculation

At a generic point of $A'$ or $B'$ (and symmetrically in the other
fixed-node chart), the central equation is
$$u^2=x^{2m}U+t(\cdots),\qquad m=2,2,3\quad\text{on }A',B',e,$$
with $U$ a unit. The invariant-center condition again makes the transverse
$x$-exponents even. For the ordinary blow-up of $(x,t)$, define $\omega$ as
above. The trichotomy is identical. In the case $\omega=2$ the residual Chart
B equation is
$$v^2=\chi^{2m-2}U+\theta^2H+\chi\Psi.$$
All first derivatives vanish on $v=\chi=\theta=0$ for $m=2,3$. Thus no
ordinary separate blow-up of $A'$, $B'$, or $e$ is a one-step filling.
For $m=2$ the leading transverse singularity is $A_1$; for $m=3$ it is
$A_3$. Naming those singularity types does not resolve the model, and a later
resolution would require a new central-component and action check.

At $p=A'\cap B'$, an ordinary codimension-three point blow-up has discrepancy
$2$, not $1$. The corresponding crepant root correction is $M'=b^*M(-2P)$,
and the integrality/vertical-branch weights must be compared with $4$, not
with $2$. Using the curve discrepancy there would be another calculation
error.

## 4. Exact fixed-root transport through the blow-up

Let $\varepsilon\cong\mathbf P^1_R$ be the horizontal exceptional divisor in
the blown-up quadric, and let $\varepsilon'$ be its strict transform. In
Chart A it is $\xi=0$. The center $e$ is a Cartier divisor inside
$\varepsilon$, so $\varepsilon'\cong\varepsilon\cong\mathbf P^1_R$. Define
$$\mathcal E'=\pi'^*\varepsilon'.$$
Over $K$ it is exactly the accepted fixed exceptional conic. It is finite
flat of degree two over $\varepsilon'$, hence flat over $R$, and is the
effective flat closure of the generic fixed root (flatness excludes extra
vertical associated components).

Since $P$ is vertical, $M'|_{\varepsilon'_K}\simeq M|_{\varepsilon_K}$. The
line bundle $M'|_{\varepsilon'}$ therefore has degree $1$ on every fibre of
$\varepsilon'\to\operatorname{Spec}R$. Put
$$Q(Y,t)=\Phi(0,Y,t).$$
The root equation is
$$v^2=t^{-2}Q(Y,t).$$
Let $q=\operatorname{ord}_tQ(Y,t)$ at the generic point of $\mathbf P^1$, and
write $Q=t^q\widetilde Q$ with $\widetilde Q$ generically nonzero at $t=0$.
Integrality forces $q\ge2$, and centrally
$$\mathcal E_0'=\underline{\operatorname{Spec}}_{\mathbf P^1}
 (\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-1)v),\qquad
 \begin{cases}
 v^2=\widetilde Q(Y,0)\ne0,&q=2,\\
 v^2=0,&q>2.
 \end{cases}\tag{4.1}$$
Here $\widetilde Q$ is a quadratic section because $M'^2|_{\varepsilon'}$ has
degree two. In the case $\omega=2$ one has $q=2$ and
$\widetilde Q(Y,0)=H(Y)$. Thus that case changes the previous nilpotent
central root algebra into a nonzero reduced quadratic double cover; it does
**not** make the ambient total space regular. If $q>2$, the effective
nilpotent root is retained rather than discarded. If $q<2$, this particular
root-corrected base blow-up is not integral.

Chart A shows $\iota_{\rm Co}|\mathcal E'=\mathrm{id}$ and
$\iota_{\rm dP}|\mathcal E':v\mapsto-v$, including on the central algebra.
The commutation and closedness of fixed loci give the required actual group
action, not a reflection defined only on the reduction.

Finally, $A'_{\rm pol}=b_{\mathfrak X}^*A_{\rm pol}$ and
$\widetilde H'=b_{\mathfrak X}^*\widetilde H$ agree generically with the
original bundles because $P$ is central. On the flat effective root family,
degree in $t$ is constant, so
$$A'_{\rm pol}\cdot\mathcal E'=2,\qquad
 \widetilde H'\cdot\mathcal E'=0,\qquad
 B'_\kappa\cdot\mathcal E'=2(1-\kappa)>0.\tag{4.2}$$
This is actual flat effectivity and positive root degree. It is not an
assertion that the pulled-back central polarization is ample or basepoint
free.

## 5. General weighted toric rays: required arithmetic, not a free resolution

The same local calculation gives a precise certificate for a proposed
weighted base blow-up. At $p$, let a toric ray have weights $(a,b,c)$ on
$(x,Y,t)$. Then
$$a(D,Y)=\Delta:=a+b+c-1,\qquad v_D(t)=c,$$
and the crepant square root must be $b^*M(-\Delta D)$. Put
$$\omega_D=\min\{ia+jb+nc\},$$
the minimum over the actual monomials of $\Phi$. For the corrected finite
flat double cover to have a reduced central fibre over a new central prime
$D$, the following local conditions at its generic point are necessary:
$$\omega_D\ge2\Delta\quad\text{(integrality)};$$
$$c=1\quad\text{(reduced base central component, hence no inherited
central nilpotent)};$$
$$\omega_D=2\Delta\quad\text{(no vertical branch component)}.$$
At a generic point of $e$, use the transverse weights $(a,c)$, so
$\Delta=a+c-1$ and the conditions specialize to $c=1$ and $\omega_D=2a$.
These equations must be checked against the actual coefficients; the central
monomial alone does not establish them. They also say nothing about
regularity at intersections with old central components, as Section 2 shows.

If $\omega_D>2\Delta$, a vertical branch coefficient appears and later toric
base blow-ups do not lower that coefficient on the strict transform of $D$:
subsequent root corrections subtract only their newly exceptional divisors.
If $c>1$, the multiplicity of $t$ along that fixed divisorial valuation is
also unchanged by later blow-ups. Thus a chain of base-only toric blow-ups
cannot erase these defects without eventually contracting the offending
component.

## 6. The graph-valuation obstruction for odd monodromy multiplier

Assume a finite flat double cover obtained only by base blow-ups is regular
and has reduced central fibre. The strict transform of the original central
base surface is still present. At its generic point the original central
section is the nonzero square \(s_0^2\). If the transformed branch vanished
along this central base prime, the finite flat cover would be centrally
nonreduced. Reducedness therefore forces splitting there into the same two
old graph valuations \(V_+\) and \(V_-\).

Write \(\mu N_0\) for the supplied algebraic logarithm, with \(\mu=m\)
as in `typeii-central-constraint.md`. A final Kulikov
model has \(\mu+1\) components and \(\mu\) elliptic double curves
[@AE23, Proposition 3.3(3) and Theorem 3.13]. The fixed-curve specialization
in `typeii-central-constraint.md` excludes adjacent-component exchange.
For odd \(\mu\), any nontrivial interval automorphism would exchange the
vertices of the middle edge, so every final component is preserved. Since
\(\iota_{\rm Co}\) exchanges \(V_+\) and \(V_-\), neither valuation can
then be a final component; both must be contracted or replaced, as proved
in `fixed-locus-chamber.md`, §4. This excludes the base-only blow-up route
for odd \(\mu\), including an exact-\(N_0\) realization.

For even \(\mu\), reversal about the middle vertex remains possible, so
this valuation argument alone does not exclude survival of the two old
graph components. Their role in the required arbitrary-\(\mu\) model
remains unresolved. The coefficient, discrepancy and central-multiplicity
obstructions in Sections 1–5 remain valid for every \(\mu\); none depends
on a two-component final model. No simultaneous regular reduced-SNC chamber
is constructed here, so the adapted-section, quotient/conductor and stable
component comparisons still require that model.

## 7. Exact verification

`check_toric_base.py` is an independent small SymPy calculation. It checks
both chart substitutions, the lifted involutions, all three $\omega$ cases,
the residual gradients for $m=2,3$, the horizontal root restrictions, and the
weighted discrepancy/centrality formulas. Its saved actual output is
`check_toric_base.out`. No broad tests or render/polling were run.
