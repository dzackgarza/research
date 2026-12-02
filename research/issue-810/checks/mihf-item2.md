## Current status of the replacement text

The response below is preserved verbatim as the historical #810 review repair. Its quotient-local-system descent result remains the result of @thm:quotient-local-system-descent. Its former list of open moduli and monodromy conditions is superseded by the current owners:

- @def:coble-surface-family imposes the single smooth connected anti-bicanonical member and its relative base-change conditions; @def:coble-moduli-functor defines the actual cover stack $\mathcal K$. The claim below that connectedness is absent from the functor is obsolete.
- @prop:coble-cover-stackification-dm and @thm:coble-stackification-smooth-finite-type establish the algebraic stack properties. @thm:coble-chamber-stack-presentations gives the actual marked-space quotient, retaining chamber data.
- @def:gamma-co-groups(1) defines the universal anti-invariant group on $\mathcal K^{\mathrm{an}}$, and @thm:gamma-co-is-the-stack-monodromy proves $\Gamma_\Co=\Orth^+(T_\Co)$. The Picard-general invariant-marked statement is separately @thm:gamma-co-labelled-equality; it does not identify the actual stack with a full-domain arithmetic quotient.
- The chosen resultant-square-root family on the effective presentation $B$ retains its separate integral sign question, @qst:gamma-co-sign-is-realised.

The old input count and open-status assertions below are historical, not current acceptance conditions. The active ledger points to these owning statements.

### Historical response (verbatim)

# Review mihf item 2: conditional status cleanup

*The remaining hypotheses, excluding descent.* Clause 1 needs $\Aut$ of a labelled object to be exactly $\{\id,\iota\}$, which is a genericity statement at a special member strictly larger (@thm:sign-is-isotropy's normaliser and the plane-model image of 18c07a9cd7); it needs no object with $n>1$ anti-bicanonical components, since @lem:every-object-of-the-functor-is-labellable requires connectedness of $C$ and the functor does not impose it; and it needs openness, nonemptiness and connectedness of $\mcM^{\mathrm{gen}}$ and $U^{\mathrm{gen}}$, none of which is proved. The descent formerly called (v) adds no hypothesis: $\qty[\widetilde\Orth^+(T_\Co)\backslash U^{\mathrm{gen}}]$ is a stack with isotropy, and @thm:quotient-local-system-descent proves that its tautological system is a local system with the prescribed $2$-morphism comparisons and cocycles. A generic open substack is also not the owner's object: @def:gamma-co-groups(1) defines $\Gamma_\Co$ on the universal family over the whole stack. So this theorem is a statement about $\mcM^{\mathrm{gen}}$ and about nothing else, and @conj:gamma-co-orbifold-equality remains the global statement with the preceding hypotheses open.
