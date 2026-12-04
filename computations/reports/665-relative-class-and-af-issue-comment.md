Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-relative-class-and-af`: the relative class proved, and the $A_f$ cohomology computed

Native run `b227685e`. Two propositions on the moduli-functors page.

**`prop:relative-class-descends` — the relative class exists.** The line bundle
$\mathcal L=(\pi c)^*\mathcal O_Y(1,1)$ representing $h$ carries an $\iota$-linearization, pulled back
along the $\iota$-equivariant $\pi c$ from a $\tau$-linearization of $\mathcal O_Y(1,1)$. At a point of
$E$ the action on a fibre is a sign, constant because $E$ is connected; if it is $-1$, tensoring the
linearization with that of $K_X=\mathcal O_X$ — on which $\iota$ acts by $-1$, being nonsymplectic —
makes it $+1$ at every fixed point without changing the bundle. A linearization that acts trivially
at the fixed locus *is* a descent datum along the action groupoid, well defined because the graph of
$\iota$ meets the diagonal exactly in $E$, with cocycle $\iota^2=\id$; effective descent along the
finite surjective $q$ gives a line bundle on $S$ over $B$. Its class $h_S\in\operatorname{Pic}_{S/B}(B)$
satisfies $q^*h_S=h$, hence $h_S^2=2$, $h_S$ is nef, **not ample** ($h_b\cdot E_b=0$ with $E_b$
effective), and $h_S\cdot K_{S_b}=0$. The norm identity $q^*\mathrm{Nm}(\mathcal L)=\mathcal L^{\otimes2}$
is not contradicted: it records the 2-torsion ambiguity in *splitting the norm*, which is a different
question from producing a linearization, and nothing here claims that every invariant class descends.

**`prop:af-cohomology` — the $A_f$ requirement, and the input it needs.** $\omega_{S/B}^{-2}=\mathcal
O_S(C)$ with $C$ the branch divisor. On each geometric fibre $h^0(\omega^{-2}_{S_b})=1$, because
$|-2K_{S_b}|=\{C_b\}$; and from $0\to\mathcal O_S\to\mathcal O_S(C)\to\mathcal O_C(C)\to0$ with
$C_b\cong\mathbb P^1$, $C_b^2=-4$, one gets $\chi=1-3=-2$, while $h^2=h^0(3K_S)=0$ because
$q^*(3K_S)=\mathcal O(-3E)$ has no section. Hence $h^1(S_b,\omega^{-2}_{S_b})=3$ on every geometric
fibre. The standard sufficient criterion for invertibility-with-base-change — vanishing of $H^1$ on
the fibres — therefore **fails**, and whether $f_*\omega^{-2}$ is nonetheless invertible with base
change is not decided here. That vanishing, or an argument replacing it, is the precise input missing
for the $A_f$ requirement of `def:coble-surface-family`. Conditionally on it, $f^*A_f=\mathcal O_S(C)$
and the evaluation is the tautological section, whose zero divisor is $C$, smooth and geometrically
connected of self-intersection $-4$ by `lem:d0-coble-stack-in-involution-stack(2)`.

No universal $F_1+F_2$ divisor, no normalization of the arithmetic restriction and no unpolarized
KSBA space is introduced; the polarization retained is $h_S$, of square two, zero against the
relative canonical class and of square four on the K3.

Consequence recorded in the scope: in the conditional statement on the constructed quotient, (ii) and
(iii) are now proved and (i) only in part, the missing part being exactly the $A_f$ conditions.
`prob:B21`, `rmk:direct-coverage-scope`, `thm:presented-universal-family(7)`, the $B_f$ description,
the report status row and `open-questions.md` are brought into line.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic or undefined macro.
