# Limiting periods for the two involutions, and the first missing arc-identification lemma

## Verdict

I do **not** construct the requested adapted equivariant Kulikov model. The
period computation gives a precise positive statement: in Type II, the second
reflected del Pezzo involution imposes **no anti-invariance condition beyond
the covering involution's condition**. Nevertheless, AE22 Theorem 8.3/8H
cannot on that account be identified with the accepted cusp-245 arc. The
first missing hypothesis is an **arc--chamber compatibility lemma**: its
punctured smoothing must land in the actual marked one-node locus, with the
same $A=2H-\delta$ ample chamber. Membership in $F_S$ and anti-invariance do
not imply this, and there are explicit period hyperplanes on which it is
impossible. Later issues (a regular second action centrally and adaptedness
of $R+\kappa E$) need not be reached until this first identification is made.

No finite base change is used anywhere below.

## 1. What the primary sources actually assert

AE22 Theorem 8.3 concludes, after choosing the period of a central surface
appropriately,

> “there is a smoothing $X\to(C,0)$ with involution $\iota$ whose general
> fiber $X_t$ lies in $F_S$ and whose monodromy invariant is $\lambda\in T$.”

Its proof analyzes central deformations retaining one involution. In its
words,

> “the period point $\psi_{X_0''}\in\operatorname{Hom}(\Lambda,\mathbb C^*)$
> must be anti-invariant with respect to $\iota_0^*$”

and the corresponding generic involutive periods satisfy
$\ker(\psi_{X_0''})\supset\Lambda^+$. Section 8H treats $\lambda^2=0$, the
Type II case. Neither statement has a second commuting involution or a marked
one-node tuple in its conclusion.

The distinction between $F_S$ and the actual marked locus is explicit in AE22
Section 2C:

> “Note that for the surfaces parameterized by $F_S$ the Picard lattice $S_X$
> could be bigger than $S$ but the $(+1)$-eigenspace $S_X^+$ can be identified
> with $S$.”

Thus $X_t\in F_S$ is not by itself a generic-Picard or ample-chamber
assertion.

There is also a direct regularity warning in the proof of AET19 Theorem 6.35
(the result cited in the proof of AE22 Theorem 8.3):

> “For $X_0(\vec a)$ non-generic ... the involution $\iota_0$ does not extend
> to a regular involution $\iota$ of $X$. Instead, $X^*$ admits an involution
> $\iota^*$ which only extends as a birational involution ... whose locus of
> indeterminacy is the $(-2)$-curves in the equatorial components.”

Consequently, even after a central involution has been found, anti-invariance
alone cannot be quoted as regularity on every selected smoothing.

For reference, AE23 Definition 3.11 requires a divisor model to be a
relatively nef divisor $R\in|L|$ for which $R_0$ contains no strata of $X_0$.
This is a further geometric property, not part of the period equation.

## 2. A Type-II eigenspace computation for both involutions

Let $L=L_{K3}$, let $S=S_{\rm Co}$ and $T=T_{\rm Co}=S^{\perp L}$, and write
$\iota=I_{\rm Co}$ and $j=J_{\rm dP}$. The accepted reflected marking gives

$$\iota|_S=1,\qquad \iota|_T=-1,\qquad j|_T=-1,$$

and the fixed lattice $S_{\rm dP}=L^{j=1}$ has rank three and is contained in
$S$. More precisely, in the reflected model
$S_{\rm dP}=\Delta U(2)\perp\mathbb Z\delta$, while $j$ is $-1$ on its rank
8 complement in $S$. The $-1$ assertion on $T$ is also explicitly checked in
`thm:direct-eq-heegner`, fact 2, and used again in its proof. It is not being
inferred merely from $[N,j]=0$.

Let $\eta,\lambda$ be the accepted isotropic vectors and let
$I=(\mathbb Z\eta+\mathbb Z\lambda)^{\rm sat}$. Since the accepted plane is
primitive, $I=\mathbb Z\eta+\mathbb Z\lambda$. For a Type-II Kulikov model,
AE23 Proposition 3.20 identifies the period lattice with

$$\Lambda\simeq I^\perp/I.$$

Both $\eta$ and $\lambda$ lie in $T$. Over $\mathbb Q$ we have
$L_{\mathbb Q}=S_{\mathbb Q}\perp T_{\mathbb Q}$, hence

$$\Lambda_{\mathbb Q}\simeq S_{\mathbb Q}\perp
  \big((T_{\mathbb Q}\cap I^\perp)/I_{\mathbb Q}\big).$$

The two summands have ranks $11$ and $7$. If the two actions extend regularly
to the Kulikov model, functoriality of $c_t^*$ and of this identification
gives

$$\Lambda_{\mathbb Q}^{+\iota}=S_{\mathbb Q},\qquad
  \Lambda_{\mathbb Q}^{-\iota}=
  (T_{\mathbb Q}\cap I^\perp)/I_{\mathbb Q},$$

whereas

$$\Lambda_{\mathbb Q}^{+j}=(S_{\rm dP})_{\mathbb Q}
  \subseteq \Lambda_{\mathbb Q}^{+\iota},\qquad
  \Lambda_{\mathbb Q}^{-j}=
  (S\cap S_{\rm dP}^{\perp})_{\mathbb Q}\perp
  (T_{\mathbb Q}\cap I^\perp)/I_{\mathbb Q}.$$

In particular the $(+1,-1)$ ranks are $(11,7)$ for $\iota$ and $(3,15)$ for
$j$.

### Proposition (simultaneous anti-invariance)

For a Type-II period $\psi\in\operatorname{Hom}(\Lambda,E)$, write the
AE-type anti-invariance condition for $g\in\{\iota,j\}$ as

$$\psi(g_*x)=-\psi(x)\qquad(x\in\Lambda).$$

The condition for $\iota$ is $\psi(S)\subseteq E[2]$, and the condition
for $j$ is $\psi(S_{\rm dP})\subseteq E[2]$. Therefore

$$\psi\circ\iota_*=-\psi\quad\Longrightarrow\quad
  \psi\circ j_*=-\psi.$$

In particular, on the principal component $S\subseteq\ker\psi$, or more
generally on an $S$-quasipolarized central period, both necessary
anti-invariance conditions hold. On the tangent space
$\operatorname{Hom}(\Lambda,\mathbb C)$ the conditions are respectively
$\Psi(S)=0$ and $\Psi(S_{\rm dP})=0$, so the same implication holds without
finite-component qualifications.

**Proof.** On the $(-1)$-eigenspace the equation is automatic. On the
$(+1)$-eigenspace it says $2\psi(x)=0$, i.e. $\psi(x)$ is a $2$-torsion point
of $E$; divisibility of $E$ does **not** make such a point zero. Since
$S_{\rm dP}\subseteq S$, vanishing after restriction to $S$ (or merely
landing in $E[2]$ on $S$) implies the corresponding statement on $S_{\rm dP}$.
The tangent group $\mathbb C$ is torsion-free, giving the stated linearized
form. $\square$

The finite translates coming from nontrivial characters into $E[2]$ are the
Type-II analogue of the non-simple-mirror components in AE22's proof. They do
not affect the containment argument.

This proposition is only a comparison of necessary period conditions. It does
not produce a central geometric involution $j_0$ realizing $j_*$, nor does it
prove regularity of a smoothing. In particular, one cannot introduce a second
anti-invariance equation and claim that it singles out the accepted
deformation: there is no additional equation to introduce.

## 3. The monodromy is of the right formal Type-II shape

There is no simple lattice-type mismatch to exploit instead of the geometric
gap. With $\eta=e'$ in $U(2)$ and $\zeta^2=2$,

$$\eta^{\perp T}/\mathbb Z\eta
  =\mathbb Z\zeta\perp E_8(2),$$

which has signature $(1,8)$ and the $2$-elementary invariants $(9,9,1)$.
The accepted $\lambda$ lies in this lattice and satisfies $\lambda^2=0$.
Thus AE23's formula

$$N(x)=(x\cdot\lambda)\eta-(x\cdot\eta)\lambda$$

and AE22 Section 8H's $\lambda^2=0$ Type-II case have the same formal shape.
This observation does **not** verify the mirror-construction's chamber input,
any smoothing's marked pair, or any second action; I therefore do not present
it as an application of Theorem 8.3.

## 4. First failed hypothesis: factorization through the actual ample-chamber locus

The fine marked one-node theorem B24 identifies its period locus $O$ by an
explicit ample-root obstruction. Put $A=2H-\delta$. On the actual one-node
fibres, $A$ is the class of the reflected dP ramification curve $R$ (and the
direct double-cover calculation also gives $R=2H-E$), so
$B_\kappa=A+\kappa\delta$. Thus losing the marked $A$-ample chamber loses
the exact polarizer problem, not merely an auxiliary polarization. The
complement of $O$ in the chosen period component is a locally finite union of
hyperplanes $d^\perp$ coming from integral classes $d$ with

$$d^2=-2,\qquad d\cdot A=0.$$

On any K3 surface whose period lies on such a hyperplane, $d$ is of type
$(1,1)$. Riemann--Roch makes one of $\pm d$ effective. Consequently $A$
cannot be ample: an ample divisor has nonzero intersection with every nonzero
effective divisor, whereas $A\cdot d=0$. Such a point therefore cannot be a
fibre of the accepted marked family, where $A$ is ample.

This gives a precise, checkable missing hypothesis.

### Missing Lemma (arc--chamber compatibility at exact $N_0$)

Let $\mathscr X^{\rm AE}\to\Delta$ be a Type-II smoothing produced by the
AE22 one-involution construction for the accepted $(\eta,\lambda)$. One must
prove that, after its given marking and without a base change,

$$\Delta^*\longrightarrow F_S$$

factors through the actual one-node period image $O/\Gamma_{\rm lab}$ (or at
least through the accepted family image $V_0$), with holomorphic logarithm
exactly the accepted $N_0$, and with the limit mixed marking equal to the
chosen central one.

Until that is proved, the AE22 conclusion “$X_t\in F_S$” leaves the two
possibilities $X_t\in O$ and $X_t\in d^\perp$ open, and the second possibility
is a mathematical obstruction to having the same generic marked pair. Calling
the fibres “generic” without proving which of these loci they meet would be an
unsupported genericity assertion.

This is the **first** failure in a proposed period-based proof. If the lemma
were supplied, B24/B25 would at least supply the actual fibrewise marked pair,
both fibrewise involutions, $H$, effective $\delta$, and ample
$A=2H-\delta$. It still would not by itself prove that the second action is
regular centrally or that $B_\kappa=R+\kappa E$ is an adapted relatively nef
divisor whose central restriction contains no component, double curve or
triple point. Those are subsequent obligations, not conclusions of the
anti-invariance computation.

## 5. Bounded conclusion

The limiting-period data neither obstruct nor establish the requested
construction. They give the equality of the two necessary anti-invariance
conditions proved above, but they do not tie a selected AE22 divisor model to
this arc. The precise failed hypothesis is therefore the arc--chamber
compatibility lemma in Section 4, with the displayed root hyperplanes as the
obstruction to replacing it by membership in $F_S$. No success is claimed
from stable Proj, from lattice commutation with $N_0$, or from the existence
of an unrelated smoothing in $F_S$.

## Sources read

- AE22 (`ae22.txt`): Section 2C; Remark 5.7; Sections 4F, 8A (especially
  Proposition 8.1 and Theorem 8.3 with full proof), and 8H.
- AE23 (`ae23.txt`): Definitions 3.10--3.12, Proposition 3.20,
  Proposition 4.13, Definition 4.14 and Theorem 3.13.
- AET19, arXiv:1903.09742 (`aet19.pdf`, `aet19.txt` in this directory):
  Lemma 6.34 and Theorem 6.35 with full proof.
- Accepted `global-marking.md`, `fixed-root-compatibility.md`,
  `unramified-product-regularization.md`, and
  `unramified-ae-coordinate-log-stable.md`, within their stated scopes.
- B24/B25 source text and `thm:reflected-pair-integral-gluing` in the existing
  read-only worktree, for the exact ample-root complement and the verified
  involution eigenspaces.
