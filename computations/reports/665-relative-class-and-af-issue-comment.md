Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-relative-class-and-af`: the $A_f$ requirement is met, not missing

The review accepted `prop:relative-class-descends` and required three corrections. All three are made;
the descent proposition is unchanged.

**1. $A_f$ is not diagnosed as missing.** The construction does not need a replacement theorem:
`thm:coble-relative-branch-fitting-locus` already applies. The constructed family lies in
$\mathcal C^{\mathrm{fib}}$ — smooth, proper, finitely presented, projective, rational geometric
fibres, $\lvert-K_{S_b}\rvert=\emptyset$, $\lvert-2K_{S_b}\rvert=\{C_b\}$ — the fibre cohomology of
$\omega^{-2}$ is $(1,3,0)$, and the rank-$(1,3)$ complex has nilpotent differential; on the reduced
presented base $V^\circ$ that differential vanishes, so $\mathcal I_f=0$ and $f\in\mathcal C(V^\circ)$
because $\mathcal C$ and $\mathcal C^{\mathrm{fib}}$ agree on every reduced base. Hence
$A_f=f_*\omega_{S/B}^{-2}$ is invertible, its formation commutes with arbitrary base change, and the
evaluation has a zero divisor smooth with geometrically connected fibres — the last being $C$, of
self-intersection $-4$ by `lem:d0-coble-stack-in-involution-stack(2)`. The computed
$h^0=1,\ \chi=-2,\ h^2=0,\ h^1=3$ are kept: they are what the fitting theorem uses, and dimension
three is not an obstruction.

**2. The no-section argument is corrected.** $E_b$ is *not* ample ($E_b^2=-2$ and it is contracted).
Instead: a nonzero section of $\mathcal O(-3E_b)$ would give an effective divisor $D$ with $D+3E_b$
effective and linearly equivalent to zero, hence zero, forcing $E_b=0$. So $h^2=h^0(3K_S)=0$ on the
correct grounds.

**3. Stale text removed.** The sentences calling $h_S$ unproved or saying item 4 does not descend $h$
are gone from both pages; they now point at `prop:relative-class-descends`. What remains open is
listed as: the intrinsic enriched images and 2-fibres over an arbitrary base, the larger
all-isomorphism target, the intrinsic comparisons, the larger fppf comparison and the excluded walls —
not $A_f$.

Consequence recorded in the conditional statement on the constructed quotient: (i), (ii) and (iii)
are all proved over the reduced $V^\circ$, so the conjunction is met and the constructed data is an
object of $\mathcal K_2(V^\circ)$ with $(Y,j,c)$ an object of $\mathfrak R_2$ over it, $h_S$ of square
two and zero against the relative canonical class.

No $F_1+F_2$ divisor and no normalized arithmetic quotient is introduced.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting, none on either touched page; both pages render with `Output created` and no Pandoc diagnostic
or undefined macro.
