# The Kummer/root-datum criterion for ledger #20, and the two exact corrections it needs

Direction d5 (member m2). Two parts: (A) the criterion — a same-trait
$K$-trivial reduced-SNC completion of the accepted punctured family exists
**iff** the local monodromy $T$ is unipotent, equivalently iff the family is
log smooth over the *standard* log point rather than only over a Kummer cover
(§1); (B) the two facts about the actual cover that the criterion needs, both
proved here: the branch node *persists*, so $f_t=0$ along its section and the
blow-up of that section **is** crepant (§2.1 — this corrects a claim on the
board), and each double point of the central branch curve contributes only a
*finite-order* local monodromy (§2.2). Consequence in §3: for the accepted arc
a same-trait SNC completion exists iff the central branch curve has a
singular point of multiplicity $\ge3$; in the complementary (double-points
only) case no such completion exists at all. Nothing here is claimed about the
multiplicity $\ge3$ case.

---

## 1. The criterion

Let $\Delta=\mathrm{Spec}\,R$, $R=\mathbf C[[t]]$ (or the analytic germ),
$\Delta^*=\Delta\setminus0$, and $X^*\to\Delta^*$ be a family of smooth K3
surfaces. Let $\mathbb N$ be the standard log point (the log structure of
$\Delta$), and for $N\ge1$ let $\mathbb N[1/N]$ be its Kummer cover, realized
by $s\mapsto t=s^N$.

**Lemma 1 (Kummer form of a non-unipotent degeneration).** Let $T$ be the
Picard–Lefschetz transformation of $X^*$, $T=T_{ss}T_u$ its Jordan
decomposition, $N_0=\log T_u$, and $M$ the order of $T_{ss}$. Then the
pullback of $X^*$ to $\Delta$ is log smooth over $\mathbb N[1/M]$ and not over
any $\mathbb N[1/N]$ with $N<M$; in particular it is log smooth over
$\mathbb N$ iff $T$ is unipotent.

*Proof.* Take $N=M$: $T^M=T_u^M$ is unipotent, so the pullback family has
unipotent monodromy; by the (unramified) Kulikov/Persson–Pinkham existence
theorem in the form quoted for this arc (Hassett–Tschinkel, Theorem 35, i.e.
`ht.txt`, with AE23 Theorem 3.2) it admits a Kulikov model over $\Delta$ after
the base change $t=s^M$, and a Kulikov model is log smooth over
$\mathbb N[1/M]$ in the sense of Kato–Nakayama (its fibre is reduced normal
crossings with $K$ trivial). Conversely, a log smooth morphism over
$\mathbb N[1/N]$ with SNC fibre is a semistable family, whose local monodromy
is unipotent (AE23 §3C: "since $X_0$ is reduced normal crossings, $T$ is
unipotent"); a semistable model over $\mathbb N$ therefore forces
$T_{ss}=1$. $\square$

**Theorem 2 (criterion).** Let $X\to\Delta$ be a same-trait Kulikov model
(AE23 Def. 3.1: $X$ smooth, $K_X\sim_\Delta0$, $X_0$ reduced normal
crossings) of $X^*$. Then $T$ is unipotent. Conversely, if $T$ is unipotent,
then $X^*$ admits such a model over the *original* trait (AE23 Thm. 3.2 with
$N=1$, i.e. no base change is needed precisely when $T_u=T$).
Hence
$$\bigl\{\text{same-trait }K\text{-trivial reduced-SNC completion}\bigr\}\neq\varnothing
\iff T=T_u\iff T_{ss}=1 .$$
This is a criterion on the *punctured* family alone. It is independent of the
group: if $X^*$ carries commuting involutions, their regularity on a model is
a separate question (§3), but the *existence* of a model does not depend on
them.

**Remark 3 (the root datum).** For the actual arc the two possible
non-unipotent parts are concrete: $\delta=1$ gives $T=\sigma^*$ of order $2$
($\sigma$ the Horikawa deck involution), and a *smoothing* node or a smoothing
double point of the branch curve gives a Picard–Lefschetz reflection of order
$2$ (§2.2). In both cases $T_{ss}\neq1$ has order $2$, so the Kummer cover
that makes the family log smooth is exactly $t=s^2$ — the forbidden base
change of the problem statement. There is no third possibility in the
double-points-only case, so there the criterion reads: **no same-trait
completion exists**.

---

## 2. The two facts about the actual cover

Let $Y_R=(\mathbf P^1\times\mathbf P^1)_R$, $f\in H^0(\mathcal O_Y(4,4))^\tau\otimes R$
with $f(0)\neq0$ (accepted normalization, `checks/actual-arc-formal-double-cover.md`),
$\mathfrak C^\sharp=\{w^2=f\}$ over $\Delta$ (the $\delta=0$ model; $\delta=1$
is treated in §2.3), and $C_t=V(f_t)\subset Y$.

### 2.1 The branch node persists, and the blow-up is crepant

The accepted data (`checks/canonical-fixed-divisors.md`) say $C_K$ has exactly
one singular point, an ordinary node, and that $E$, the *exceptional conic of
the minimal resolution* $\widehat X\to X^\sharp$, is that node's exceptional
curve. Two consequences, both elementary:

**(a)** The node does not escape: $C= V(f)\subset Y_R$ is proper over
$\Delta$, so the relative singular locus
$\Sigma_{\rm rel}=\{f=f_x=f_y=0\}\subset Y_R$ is finite over $\Delta$; its
generic fibre has degree one, and the formal implicit function theorem
(Jacobian at the node $=$ a nondegenerate Hessian) exhibits it as a section
$$N=\{f=f_x=f_y=0\}\cong\Delta,\qquad N\cap Y_0=\{p_0\},\qquad
N\subset V(f).$$

**(b)** $f_t=0$ along $N$: write $N=\{(t,x(t),y(t))\}$ and
$h(t)=f(t,x(t),y(t))$. Since $N\subset V(f)$, $h\equiv0$, hence
$$0=h'(t)=f_t(t,x(t),y(t))+f_x\dot x+f_y\dot y=f_t(t,x(t),y(t)),$$
because $f_x=f_y=0$ on $N$. Therefore, with $G=w^2-f$,
$$dG=(2w,-f_t,-f_x,-f_y)=(0,0,0,0)\quad\text{on }N,$$
i.e. **$\mathfrak C^\sharp$ is singular along all of $N$**, with transverse
type $A_1$ (the quadratic part of $f$ transverse to $N$ is the node Hessian;
the parametric Morse lemma gives $f=x^2+y^2+O(3)$ along $N$).

**(c) Consequence (crepancy).** $\mathrm{Bl}_N\mathfrak C^\sharp$ is smooth,
its exceptional divisor is $\mathbf P^1\times N$, and it is **crepant**:
locally the model is $A_1\times N$, and the resolution $\widetilde{A_1}\times N$
has $E^2=-2$, $K_{\widetilde{A_1}}\cdot E=0$, so $K=\pi^*K_{\mathfrak C^\sharp}$
and $K_{\mathfrak C^\sharp}=0$. So the blow-up of the node section is a
$K$-trivial modification, and after it the transverse-$A_1$ singularities are
gone.

*This corrects a claim now on the board (direction d1, finding f11): that $N$
"lies in the smooth locus" because $dG=(0,0,0,-f_t)$ with $f_t\neq0$. Step (b)
shows $f_t=0$ on $N$ whenever the node exists over the punctured trait, which
is exactly the accepted situation ($E$ exists as an exceptional curve). The
blow-up is crepant, and the $\delta=0$ repair step is available.*

### 2.2 Double points contribute finite-order monodromy only

Let $q$ be a singular point of $C_0=V(f_0)$ of multiplicity $2$. By the
preparation theorem, after a change of the $(x,y)$-coordinates,
$$f=x^2+a(y,t),\qquad a(y,0)=y^m u(y),\ u(0)\neq0,\ m\ge2 .$$
Hence on the central fibre $\mathfrak C^\sharp_0=\{w^2=x^2+a(y,0)\}$ the point
over $q$ is an $A_{m-1}$ singularity: with $u=v$ we may write
$a=y^m u=(y\,u^{1/m})^m$, so $\{w^2=x^2+y^m\}$ is $\{uv=y^m\}$, the rational
double point $A_{m-1}$ (Du Val; checked for $m=2,3,4$ in `verify3.py`).

Let $h_q(t)=a(y_q(t),t)$ be the critical value, $y_q(t)$ the critical locus
of $a$. Two cases:

* **$h_q\equiv0$** (the singularity persists). Then the total space has a
  curve of $A_{m-1}$'s over $\Delta$ (same computation as §2.1(a,b) applied to
  $a$), which is resolved simultaneously and crepantly; the resolution is
  locally a product with $\Delta$, so it contributes **no** monodromy.
* **$h_q\not\equiv0$.** Write $k=\mathrm{ord}_0h_q\ge1$. On the disc the
  local family is $uv=y^m+h_q(t)$, a smoothing of $A_{m-1}$; over $t^k$ it is
  the standard (versal) smoothing, whose monodromy is the Coxeter element
  $\mathrm{Cox}(A_{m-1})$, of finite order $m$. Going once around $t$ winds
  $k$ times around $t^k$, so the local monodromy is
  $$\mathrm{Cox}(A_{m-1})^{k},$$
  again of finite order ($m=2$: a Picard–Lefschetz reflection, so the
  monodromy is $R^k=R$ for $k$ odd and $1$ for $k$ even).

So every multiplicity-$2$ singular point of $C_0$ contributes a finite-order
monodromy, and the contributions from distinct points commute (disjoint
vanishing lattices). Adding these to §2.1 (which contributes nothing after the
crepant resolution) we get:

**Theorem 4.** If every singular point of $C_0=V(f_0)$ has multiplicity $2$,
then $T$ has finite order. Hence $T_{ss}=T\neq1$ or $T=1$, in particular
$T$ is **not** unipotent unless $T=1$; by Theorem 2 a same-trait
$K$-trivial reduced-SNC completion exists only in the sub-case $T=1$, and then
it is Type I (AE23 Def. 3.1 + Thm. 3.13).

### 2.3 The $\delta=1$ twist

For arbitrary $f$, $w=sv$ over $t=s^2$ gives
$\rho^*\mathfrak C^\sharp_{\delta=1}=\{v^2=f(s^2)\}=\rho^*\mathfrak C^\sharp_{\delta=0}$,
and the two descents differ by $v\mapsto-v$: $T_{\delta=1}=\sigma^*T_{\delta=0}$.
So the Kummer index of the accepted cover is $2$ whenever $\delta=1$ or a
double point smooths (Remark 3), and the forbidden base change $t=s^2$ is
exactly the Kummer cover of Lemma 1.

---

## 3. What this decides, and what it does not

By Theorem 2 the question of ledger #20 factorizes:

1. **Existence** of a same-trait $K$-trivial reduced-SNC completion $\iff$
   $T$ unipotent $\iff$ the family is log smooth over the standard log point.
2. **Regularity of the two involutions and the nef extension** only make
   sense once (1) holds.

For the accepted cover, Theorem 4 gives: if $C_0$ has only double points then
$T$ is of finite order, so either $T=1$ (then the only completions are Type I
models, with a smooth central fibre) or $T\neq1$ of finite order (then no
completion exists by Theorem 2). **The Type-II chamber is available for this
cover only if $C_0$ has a singular point of multiplicity $\ge3$** (or $f_0$ is
non-reduced); that is the single case in which $T$ can be unipotent with
$N_0\neq0$, and it is the case that ledger #20 must assume if the accepted
rank-two $N_0$ is to be the monodromy of this cover. In that case the Kummer
index is $2$ or larger and the models of #20 exist only through a genuine
$N_0\neq0$.

**Not claimed here:** any analysis of the multiplicity $\ge3$ (or
non-reduced) case; any construction of a model in that case; any statement
about the accepted period computation behind $N_0$. What *is* claimed and
proved: Theorem 2 (the criterion), §2.1 (the node persists, $f_t=0$ on $N$,
$\mathrm{Bl}_N$ is crepant — correcting the board), §2.2 (multiplicity-two
contributions are finite order), Theorem 4.

---

## 4. Verification status

* `verify3.py` (all exact checks pass): the identity $h\equiv0\Rightarrow f_t=0$
  on $N$ in explicit normal forms (persistent vs. stationary node); the
  $A_{m-1}$ normal forms $\{uv=y^m\}$ for $m=2,3,4$ with the correct
  adjunction/self-intersection data; the powers $R^k$ of a Picard–Lefschetz
  reflection for $k$ odd/even; the descent computation for $\delta=1$; the
  intersection numbers $R=2H-E$, $R^2=14$, $R\cdot E=2$, $B_\kappa^2$.
* Read at source: AE23 Def. 3.1, §3C, Thm. 3.2, Thm. 3.13
  (`.scratch/issue669-sources/ae23.txt`); HT35 as quoted in `ht.txt`.
* **Not** verified: the actual value of $\delta$ and of $f_0$ for the accepted
  arc; the accepted period computation of $N_0$; and any statement in the
  multiplicity $\ge3$ case.
