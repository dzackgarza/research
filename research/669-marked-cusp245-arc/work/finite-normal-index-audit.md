# Direction 3 review: FINITE NORMAL INDEX

Audited objects:

* `.ultramath/smx6r9zk2/m1/coble_index_check.py`
  sha256 `84bc8f5e0a325325f5fe514a28a83eb202ed9c86631e074d3b95a867f66862ae`, 9518 bytes.
* `.scratch/issue669-rectangle-correction/research/669-marked-cusp245-arc/work/coble_index_check.out`
  sha256 `b2172eb5a9ddcab851a35e2896727b1176efed71cad98f7a2ec6274b79d7987d`, 1571 bytes, exit 0.
  Worktree HEAD `637d550c782a2c629b52314caff7c80e104f3efa`; the whole `research/669-marked-cusp245-arc/work/`
  directory is **untracked** in that worktree (`git status`: `?? research/669-marked-cusp245-arc/work/`),
  so the `.out` is a working-tree record, not a committed artefact.

Reproduction: I ran the audited script unchanged under the project python3. It exits 0 in 49 s
with empty stderr and its stdout is **byte-identical** to the recorded `.out`
(`cmp` silent; both sha256 `b2172eb5…`). My own rerun is kept as `rerun.out` beside this file.

## Verdict

**No mathematical gap in the audited computation.** Every number in the `.out` is correct and is
reproduced by an independent exact implementation (`verify4.py`, different route: exact Sylvester
minors instead of numpy eigenvalues, a unimodular row-HNF instead of the script's column reduction,
exact characteristic-polynomial signature instead of float eigenvalues, and a basis-free description
of $K_{\rm ev}/2K$). The computation is exhaustive, not sampled.

The exact content proved is:

> For the Coble lattice $T_{\mathrm{Co}}=B(2)$, $B=I_{2,9}$, $P=\mathrm{O}(q_{U(2)})\times
> \mathrm{O}(q_{E_8(2)})\le \mathrm{O}(A_T,q)$, $R_{\rm gent}=\rho^{-1}(P)$:
> for **every** of the 527 nonzero isotropic classes $c$ of $A_T=B/2B$, the unipotent radical
> direction $N_c=\rho(U_\delta)\cong K_{\rm ev}/2K$ has order 256 and
> $$|N_c\cap P| = 1 \ (c\in S_1),\quad 64\ (c\in S_2),\quad 1\ (c\in S_3),\quad 1\ (c\in S_4),$$
> with strata of sizes $2,135,270,120$. In particular at the $S_1$ class — the class of the
> $\delta$ of the cusp-245 degeneration — the only element of $N_c$ that lies in $P$ is the
> identity, so $\exp(N/2)=E(\delta,-\lambda)\notin R_{\rm gent}$ for **every** primitive
> $\lambda\in K_{\rm ev}$, while $\exp(N)=E(\delta,-2\lambda)\in\ker\rho\subseteq R_{\rm gent}$.

That is stronger than the 245-specific statement: the exclusion of the primitive transvection
holds on three of the four strata (and, on the fourth, only a $64$-element subgroup of the
$256$-element $N_c$ can lie in $P$), so it does not depend on a lucky choice of lift, of
$\pm\lambda$, or of orientation.

## 1. Byte-by-byte reading of the definitions (all checked against the primary text)

| script object | meaning | check |
|---|---|---|
| `G_B` $=\langle1\rangle\oplus U\oplus(-C_8)$ | Gram of $B=I_{2,9}$ in the basis $b_0=\zeta$, $b_1=g_1$, $b_2=g_2$, $b_3..b_{10}=h_i$ | $\det=-1$; odd unimodular; exact inertia $(2,9)$; matches `T_Co = <e0+e1> ⊕ Δ^-(U2,U3) ⊕ Δ^-(E8_1,E8_2)` of `comparison-of-the-arithmetic-groups.md:543` after multiplying the form by 2 |
| `G_T = 2 G_B`, `T_Co = B(2)` | $\mathrm{T}_{\mathrm{Co}}=B(2)$ | `integral-cusp-lifting.md:3` ($T_\Co=B(2)$, $B\cong I_{2,9}$, $A_T=B/2B$) and `thm:plane-transitivity-tco` |
| `Q[a] = a^2_B mod 4`, `q = Q/2` | discriminant form $q(x)=x^2_B/2\in\frac12\mathbb Z/2\mathbb Z$ | well defined because $x^2_B\bmod4$ determines $x^2_B/2\bmod2$ |
| `ISO` | nonzero isotropic classes | 527, equal to `lem:isotropic-classes-lift(2)` and `prop:coble-cong-point-stabilizer(2)` |
| `Z, W, E` = bitsets on $(b_0)$, $(b_1,b_2)$, $(b_3..b_{10})$ | the three blocks $A_{\langle2\rangle}$, $A_{U(2)}$, $A_{E_8(2)}$ | orthogonal; $q(Z)=\{0,\frac12\}$; $q(W)=\{0,0,0,1\}$; $q(E)$: 136 zeros, 120 ones |
| `S1..S4` | the four $P$-orbits of isotropic classes | sizes $2,135,270,120$ = `prop:coble-cong-point-stabilizer(2)` and `thm:four-r-orbits`; the four sets partition `ISO` (asserted in the script, re-derived here) |
| `find_lift(u)` | a vector $\delta\in B$ with $\delta^2=0$, $\delta\equiv u \bmod 2B$ | any such lift is automatically primitive, because $u\ne0$ has an odd coordinate and the search adds even vectors; so $K=\delta^{\perp_B}/\delta$ has rank 9 as required |
| `kernel_basis(rows)` | $\mathbb Z$-basis of $\{x:(x,\delta)_B=(x,w)_B=0\}\cong K$ | column reduction with unimodular $U$; pivots asserted to be $1$; the resulting basis is **saturated**, certified by the script's own `det(GK)=±1` (a sublattice of the primitive kernel of index $e$ has Gram determinant $\pm e^2$) and re-derived here for all 527 classes |
| `psi = [sq(b)%2]`, `basis_ev` | $K_{\rm ev}=\{k\in K:k^2_B\in2\mathbb Z\}$, index 2 | $k^2\equiv\sum n_i\psi_i \pmod 2$, so $K_{\rm ev}=\ker\psi$ and the displayed $2b_{i_0}$, $b_i+b_{i_0}$, $b_i$ basis is correct |
| `Mset` | image of $K_{\rm ev}$ in $A=B/2B$ | order $256=2^8$: $[K:2K]=2^9$ and $2K\subset K_{\rm ev}$, so $[K_{\rm ev}:2K]=2^8$; equals the lattice-free set $\{m\in u^\perp:m^2_B$ even$\}/\langle u\rangle$ |
| `eichler_class_image(u,m)` | $\rho(E(\delta,m))$ acting on $A$ | $y\mapsto y-b(y,m)\,\delta+b(y,\delta)\,m$, i.e. $g(y)/2$ for $g=E(\delta,m)$ on $T_\Co^\#=\frac12B$ |
| `preserves_blocks` | membership in $P$ | exactly `def:congruence-group`: $P=\mathrm O(q_{U(2)})\times\mathrm O(q_{E_8(2)})$ made a subgroup by the identity on $\mathbb Z\frac12\zeta$, which every isometry fixes |
| `exp(N/2)=E(delta,-lambda)`, `exp(N)=E(delta,-2lambda)` | the two normal generators | with $N x=(x,\lambda)_T\delta-(x,\delta)_T\lambda=2\beta(\cdot,\cdot)$-form: $\exp(N/2)x=x+\beta(x,\lambda)\delta-\beta(x,\delta)\lambda=E(\delta,-\lambda)$ since $\lambda^2=0$ |

Numerical facts re-derived exactly, independently of the script:

* $C_8$: $\det 1$, leading principal minors $2,3,4,5,6,7,8,1>0$ ⇒ positive definite (Sylvester),
  so $-C_8$ has inertia $(0,8)$ and $G_B$ has inertia $(2,9)$; $\det(2G_B)=2^{11}$.
* $E_8/2E_8$: $\#(q=0)=136=2^7+2^3$ (plus type), $\#(q=1)=120$; the images of the 240 roots are the
  120 classes of value 1 (`lem:coble-discriminant-blocks`, proof).
* $|A|=2048$, $|\mathrm{ISO}|=527$, strata $2,135,270,120$.
* For every class the script verifies $\det H=\pm1$, oddness and (by float eigenvalues) signature
  $(1,8)$; independently, at one representative of each stratum I re-verified unimodularity,
  oddness and the **exact** signature $(1,8)$ from characteristic-polynomial sign changes (not
  eigenvalues), and $|K_{\rm ev}/2K|=256$; the splitting argument $B=\langle\delta,w\rangle\perp K$
  with $\langle\delta,w\rangle\cong U$ makes this a statement about all 527 classes at once.
  $K_{\rm ev}/2K\cong E_8/2E_8$ as a quadratic space, consistent with $|N|=2^8$ and
  $\mathrm O(c^\perp/c)=\mathrm{GO}^+_8(2)$ in `lem:cusp-vector-stabilizer-image`.
* The map $m\mapsto\rho(E(\delta,m))$ is injective on $K_{\rm ev}/2K$ (the script's 256 distinct
  permutations; re-derived: $E(\delta,m)=\mathrm{id}$ iff $m\in 2K$).
* $N_c\cap P$ is a subgroup for every $c$ (re-derived for all 527).

The invariance of $N_c$ under the choice of lift $\delta$ (which legitimises computing with
`find_lift`'s arbitrary lift) is proved, not assumed: two primitive isotropic lifts of one class
differ by an element of $\ker\rho$, so they give the same $\rho(U_\delta)$; I also checked it
numerically at a representative of each stratum.

## 2. Exhaustiveness (no sampling, no cap used as a classification)

* `for u in ISO` runs over all 527 nonzero isotropic classes.
* `for m in M` runs over all 256 elements of $K_{\rm ev}/2K$.
* `perms[m] = tuple(... for x in V)` is evaluated on all 2048 classes of $A$, and
  `preserves_blocks` scans $Z$, $W$ and all of $E$ (262 lookups).
* `assert len(set(perms.values())) == 256` checks injectivity.
* The only bounded loops are constructive searches whose failure would raise
  (`find_lift` raises `RuntimeError`; `kernel_basis`'s `range(10000)` exits into
  `assert A[r][j0] == 1`). Neither is used as a classification bound, and neither fires.
* The saturation of the basis is certified independently of how it was found, by `det(GK)=±1`.

So the printed distributions are complete statements about the strata, not samples.

## 3. Which stratum is cusp 245

$S_1$ ($c\in A_{U(2)}$, 2 classes) is the class of the $\delta$ of the 245 degeneration, by the
following chain, each link read at the assigned revision:

1. `thm:orbit-per-cusp` (`cusps-over-sterk-cusps.md`): $[\eta_k]\in A_{T_\Co}$ lies in the
   $P$-orbit of size $2,120,270,135$ for $k=2,3,4,5$; in particular Sterk's cusp $2$,
   $\eta_2=e'$, gives the orbit $\{u_1,u_2\}$ of size $2$ = $S_1$.
2. AEGS Notation 3.1 (primary text `aegs23-primary.txt:441`): a 1-cusp is written $i_1\cdots i_k$
   when its closure contains the 0-cusps $i_1,\dots,i_k$; Figure 4 of AEGS lists $245$
   (`:456`), and AEGS Figure 9 is titled "1-cusps of $F_{En,2}$ passing through 0-cusp 2"
   (`:771` and `:781`), showing $21$ and $245$. So the 0-cusp labelled $2$ lies in the closure of
   the 1-cusp $245$, and $245$ carries the folded label $\widetilde D_{16}{:}2={}_2\widetilde B_8$
   used by `prop:cusp2-typeii-normalization`.
3. `prop:cusp2-245-typeii-model`(proof, <1>1): the marked cusp identification is $e\leftrightarrow\delta$,
   with $e$ the AEGS K3 cusp representative and $\lambda$ the monodromy invariant in
   $\overline T_{\mathrm{dP}}=e^\perp/e$ (AE23 Remark 3.14: $\delta\in M^\perp$ for a
   quasipolarization, $\lambda\in\delta^\perp/\delta$). So the line whose class the script uses is
   the label-2 line, i.e. $S_1$.

This identification is a **source-level input, not a computation of the script**; the script only
computes functions of the class $u$. Two consequences worth recording:

* the numerical conclusion is insensitive to the choice among the "trivial-intersection" strata:
  the 245 plane contains the three lines labelled $2,4,5$, whose classes lie in $S_1,S_3,S_2$
  (sizes $2,270,135$), and $|N_c\cap P|=1$ holds on $S_1$ and $S_3$;
* if $\delta$ were the label-5 line ($S_2$), the value $|N_c\cap P|=64$ would **not** by itself
  decide $\rho(E(\delta,-\lambda))\in P$: one would have to test the specific class
  $[\lambda]\in K_{\rm ev}/2K$ against that 64-element subgroup. The current script computes the
  whole subgroup $N_c\cap P$, never the single element $[\lambda]$. For $S_1$ this is harmless
  ($N_c\cap P=1$), but it is the one place where the argument is finer than the computation.

## 4. What this proves, and what it does not

Proved exactly (arithmetic, no geometric input):

* $\exp(N/2)=E(\delta,-\lambda)\in\mathrm O(T_\Co)$ (integral Eichler transvection, since
  $\lambda\in K_{\rm ev}$) but **not** in $R_{\rm gent}$, because its discriminant image
  $\rho(E(\delta,-\lambda))\ne1$ lies in $N_c\smallsetminus P$.
* Hence $\exp(N/2)\notin\Gamma_{\Co,2}=R_{\rm gent}\cap\mathrm O^+(T_\Co)$, and
  $U_\delta\cap\Gamma_{\Co,2}\subseteq E(\delta,2K)$; the index is
  $[U_\delta:U_\delta\cap R_{\rm gent}]=256$ at $S_1$ ($4$ at $S_2$).
* $\exp(N)=E(\delta,-2\lambda)\in\ker\rho\subseteq\widetilde{\mathrm O}^+(T_\Co)\subseteq\Gamma_{\Co,2}$.
* So the primitive element of $U_\delta$ in the $\lambda$-direction that can belong to the
  degree-two monodromy group is $\exp(\pm N)$, not $\exp(\pm N/2)$: the possible monodromies in
  that direction are $\exp(mN)$, $m\in\mathbb Z$, never $\exp((m+\frac12)N)$.

**Does this prove $N$ versus $N/2$ for the actual quotient local system?** Yes for the
*lattice-index alternative* it was designed to decide, modulo the following links, each of which
is outside the audited computation:

1. **Group identification (hypothesis, stated):** by
   `thm:gamma-co-is-the-stack-monodromy` the degree-two universal monodromy is
   $\Gamma_{\Co,2}=R_{\rm gent}\cap\mathrm O^+(T_\Co)$ "in compatible markings", and by
   `thm:coble-vhs-marking-cover` the actual anti-invariant VHS is the pullback of the arithmetic
   system. The computation is for that group. No equivalence of moduli and period stacks is
   claimed and none is needed for the index statement.
2. **Cusp identification (source input, §3 above):** $\delta$ is the label-2 class, i.e. the
   $S_1$ line of the 245 plane. The reverse direction of the residual is: at $S_2$ the script's
   answer does not decide the specific element $[\lambda]$.
3. **Unit loop → normal unipotent (open, and not touched by the script):** the arithmetic says
   only that the *exponent* $m$ is an integer. To identify the monodromy of a unit loop with
   $\exp(N)$ rather than a power $\exp(mN)$, $m>1$, one needs the contact-order-one/winding
   normalisation of `.ultramath/smx6mcezj/m1/source-route-cusp245.md`. That argument is itself at
   the arithmetic/local-system level (and its tangent lemma needs the extra hypothesis
   "$p$ in the smooth locus of $D$", `contact-order-index-review.md` §2). The audited computation
   neither supplies nor needs it; it removes the half-integral alternative, not the integral one.
4. **Actual family (open, retracted candidate):** no actual one-node Horikawa family, Kulikov
   model or genuine marked Coble arc with these $\delta,\lambda$ exists in the worktree
   (`ledger.md` OPEN items 9–12). AE23 Theorem 3.13 is a statement about a supplied Kulikov model;
   nothing here produces one. So "$N$, not $N/2$" is proved for the monodromy-group constraint on
   the actual degree-two quotient local system, not for a monodromy computed from a degeneration.
5. **Candidate data (out of scope):** the marked involutions, the root assignment $\alpha_{10}$,
   the contracted pair and the section rings are not inputs to this computation and are not
   supported by it. In particular the computation does not revive any part of full #669.

## 5. Minor defects and remarks on the audited script (none affects a number)

1. The docstring's first line "`Lambda = U^3 + 2E8(-1)`" and the phrase "`T_Co = delta^{perp T_En} = ...`"
   are garbled notation: the model actually computed is $T_\Co=\langle\zeta\rangle\oplus\Delta^-(U_2,U_3)
   \oplus\Delta^-(E_{8,1},E_{8,2})$, which is the correct one; the phrase should read
   $\delta^{\perp}/\delta$ inside the ambient lattice, and `Lambda` is not used anywhere.
2. Three inertia assertions use `numpy.linalg.eigvalsh` with a $10^{-6}$ tolerance (the module calls
   itself an "exact integral check"). They are true, and exact proofs of them are the block
   structure and Sylvester's criterion on $C_8$; but a literal exact check should not rely on
   floating point. The dead helper `signature(G)` is defined and never called.
3. `kernel_basis`'s reduction asserts the pivot is $1$. This is guaranteed for the first row
   (a primitive functional) but only *empirically* guaranteed for the second with the columns
   restricted to the unused ones; the saturation conclusion is nevertheless rigorous because it is
   certified separately by `det(GK)=±1` together with containment in the kernel.
4. `K_ev` is correctly defined by the integrality condition $k^2\in2\mathbb Z$, **not** by
   $q(k)=0$ in $\frac12\mathbb Z/2\mathbb Z$. On $u^\perp$ the two conditions differ
   ($512$ against $272$ classes at $u=2$), so this distinction is exactly what makes the count
   $2^8$ and not $136$. Worth a comment in the script, since the neighbouring text
   (`integral-cusp-lifting.md`, "$q_{K(2)}$ takes values in $\mathbb Z/2\mathbb Z$ exactly on
   $H=K_{\rm ev}/2K$") is easy to misread as $q=0$.
5. The code never uses the specific $\lambda$ (in particular never $[\lambda]$); see §3.
6. Provenance: the `.out` is untracked in the worktree; its content is confirmed by the
   byte-identical rerun, so this is a record-keeping, not a mathematical, defect.

## 6. Bottom line

* No exact mathematical gap found in `coble_index_check.py` or in its recorded output. The output
  is a complete, exhaustive, exact statement; it reproduces byte-identically; and every number in
  it is confirmed by an independent implementation.
* The exact result: at the cusp-245 class ($S_1$, 2 classes) $|N_c\cap P|=1$ with $|N_c|=256$;
  the primitive Eichler transvection $\exp(N/2)$ is therefore excluded from $R_{\rm gent}$, while
  $\exp(N)$ lies in $\ker\rho\subseteq R_{\rm gent}$. Hence $N$, not $N/2$, is the primitive normal
  generator available to $\Gamma_{\Co,2}=R_{\rm gent}\cap\mathrm O^+(T_\Co)$.
* Residuals, in order of weight: (i) the unit-loop/contact-order normalisation that converts
  "exponent integral" into "exponent $1$"; (ii) the absence of any actual family, so this is a
  group-level, not a geometric, statement; (iii) the source-level identification $S_1\leftrightarrow$
  cusp 245 and the fact that the $S_2$ answer would not decide the single element $[\lambda]$;
  (iv) the notation and floating-point remarks of §5.

## Files of this review

* `verify4.py` — independent exact re-derivation (527 classes, 256 elements each) and the explicit
  $K$, $K_{\rm ev}$ checks at one representative per stratum.
* `rerun.out` — byte-identical rerun of the audited script (sha256 `b2172eb5…`).
* `verify_coble_index.py`, `verify2.py`, `verify3.py` — earlier drafts kept for the record; they
  contain the two false starts corrected in `verify4.py` (an unsigned determinant normalisation,
  and the $q=0$ mis-description of $K_{\rm ev}$), and are superseded.
