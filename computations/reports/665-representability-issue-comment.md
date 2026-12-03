Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-presented-family-representability`: the five defects of the fifth review repaired

Native run `2533d663`. The review of `158aef6dab6021546aac3add716948d75050daa9` returned NOT MET on
five precise defects. This revision answers each one and keeps what that review accepted.

**Kept as accepted.** Faithfulness of the covering arrows on fibre categories over an arbitrary base;
the fppf presentation $V^\circ\times_{\mathcal P}V^\circ\cong\widetilde G\times V^\circ$ and the
descent of the universal family; the presented-stack Isom sheaves
$\underline{\mathrm{Isom}}_{\mathcal P}(f,f')(T')=\{(g,t)\in\widetilde G(T'):f'=t^2(g\cdot f)\}$
with $\underline{\mathrm{Aut}}_{\mathcal P}(f)=\mathrm{Stab}_{\widetilde G}(f)$; and the vanishing of
the fibre-product kernel over $\Spec\mathbb C$.

**1. Self-product inertia.** The false triviality assertion is deleted. In
$\mathcal P\times_{\mathfrak F}\mathcal P$ an automorphism of $(f,\mathrm{id})$ is a pair $(u_1,u_2)$
with $\Phi(u_1)=\Phi(u_2)$, and faithfulness yields only $u_1=u_2$: that group is the diagonal copy
of $\mathrm{Stab}_{\widetilde G}(f)$, which is $\langle\tau,(1,-1)\rangle\cong(\mathbb Z/2)^2$ at the
points of `lem:direct-presented-quotient(5)` and is not trivial. The triviality statement is now
confined to $\Spec\mathbb C\times_{\Phi(f),\mathfrak F,\Phi}\mathcal P$.

**2. Algebraic-stack status proved, not invoked.** The Artin/bounded-moduli sentence is gone. Item
(4) identifies the stackification of the presented covers with their covering-$g$ arrows with
$\mathcal P$ by `lem:direct-presented-quotient(2)-(3)` and proves $\mathcal P$ algebraic by
`stacks-06FI` applied to the groupoid $(V^\circ,\widetilde G\times V^\circ)$: $s$ is the projection,
$\widetilde G$ is smooth over $\mathbb C$ by Cartier, and $t$ differs from $s$ by the automorphism
$(g,x)\mapsto(g,g\cdot x)$. No deformation theory is used, and no unproved larger enriched stack is
substituted. For the all-isomorphisms tuple stack only the conditional of item (5) is kept, stated
as a conditional, with its missing algebraicity — fppf descent, representable Isom sheaves or
diagonal, an atlas — named.

**3. Algebraic spaces, not schemes.** The descended total families are representable by algebraic
spaces, by `stacks-04ZP` with $W=V^\circ\to\mathcal P$; the scheme level is explicitly not proved,
and what it would need is named: a $\widetilde G$-equivariant relatively ample invertible sheaf with
a compatible linearization, that is effective polarized descent, for the singular and for the
resolved family. Item 4 of `thm:presented-universal-family` does not descend $h$, so no numerical
class stands in for it.

**4. Finite-flat cancellation.** Faithfulness now cites the accepted finite locally free rank-two
presentation $q_T$ as the faithfully flat/fppf cover, and states that equality of arrows is checked
fppf-locally and descends, both sides being fppf sheaves.

**5. Full-Isom comparison at the correct target.** $\mathfrak F$ is now defined with *all*
isomorphisms of tuples as arrows, so the open question — whether every isomorphism of tuples is a
covering arrow — is a statement about that target and not about a covering-arrow stack.

Still open in research#665, untouched: the geometric automorphism sheaves; the algebraicity of the
all-isomorphisms tuple stack and the intrinsic enriched images and 2-fibres over arbitrary bases with
descent of $j$ and $c$; the descent of $h$ to the Coble quotient and the quotient family; the larger
fppf comparison; the excluded-wall replacement construction.

Checks: `docs_check --source` reports the same 45 findings as at the base, none on the edited pages;
one-page render of `direct-coble-geometry.md`: `Output created`, no Pandoc diagnostic; fence depth 0,
14 blocks, no duplicate block ids.
