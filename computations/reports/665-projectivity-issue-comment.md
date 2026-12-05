Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-quotient-family-projectivity`: the section indexing repaired

The review of `f19448dffecfd2332a1664c7185564620206230f` accepted the linearization and sign
argument, the Reynolds retraction, the fixed-point differential and the categorical-quotient
conclusion, and found that the norm sections were indexed for the wrong bundle, so that as written
they did not define the stated morphism. That is repaired in the proof, not in the wording.

**1. Correct indexing.** With $\mathcal P=\mathcal M^{\otimes N}$ and
$\mathcal N=\mathcal M^{\otimes2N}=\mathcal P^{\otimes2}$, products are taken from $\Gamma(\mathcal P)$:
for $t\in H^0(\mathcal M^N)$ the section $t\cdot\iota^*t$ lies in $H^0(\mathcal M^{2N})=H^0(\mathcal N)$
and is invariant. The proposition now says explicitly that a section of $\mathcal N$ times its
translate would lie in $\mathcal N^{\otimes2}$, one twist too high. The fixed-point device uses
sections of $\mathcal N$: for $s\in\Gamma(\mathcal N)$, the sum $s+\iota^*s$ is an invariant section
of $\mathcal N$.

**2. Nonvanishing on the whole orbit.** The product is evaluated as
$(t\cdot\iota^*t)(x')=t(x')\,t(\iota x')$, so nonvanishing at $x'$ alone is not enough. The
statement now chooses $t$ vanishing on the whole orbit of $x$ and nonvanishing on the whole orbit of
$x'$, which is the generation/separation at *finite sets* stated in item (3) as a consequence of
relative ampleness for large $N$.

**2b. Why the even power is what is needed.** Item (2) now says it outright: at a fixed point the action of $\iota$ on a fibre is a sign $\epsilon$, so an even power acts by $+1$ while an odd power acts by $\epsilon$, which may be $-1$ — and then every invariant section would vanish at $x$. This is stated before the morphism is defined.

**3. Generation of $\mathcal N$ at every orbit.** Stated before the morphism is defined: away from
$E$, $t\cdot\iota^*t$ is nonzero at $x$ for $t$ nonzero at both $x$ and $\iota x$; at $x\in E$,
$s+\iota^*s$ has value $2s(x)\ne0$, which is exactly where the even power is needed to kill the
stabilizer $-1$.

**4. The accepted steps, now after the sections are shown to define the morphism.** The differential
computations — $d_x(t\cdot\iota^*t)=t(\iota x)d_xt$ away from $E$, and $d_x(s+\iota^*s)=2d_xs$ on
$T_xE$ — the categorical-quotient factorization and the proper-monomorphism-to-closed-immersion step
are unchanged, and now follow the generation statement.

**5. `direct-coble-geometry.md:394`.** The clause "the relative projectivity of that quotient family"
is deleted, since projectivity is proved; the bullet lists the relative class, the $A_f$ conditions
and the later intrinsic-stack comparisons.

What is not claimed is unchanged: no line bundle is descended to $S$, no class on $S$ is produced,
$h_S$ is not constructed, nothing is said about the descent of $h$ or the $A_f$ conditions, and no
linearization of $h$ is produced.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic or undefined macro,
including the nested list of item (4).

**6. Heading.** With the projectivity proof accepted, item 2 of `prop:presented-quotient-family` is
now titled "The quotient family"; the former title recorded that projectivity was open. No other
change is made in this commit.
