# Notes

## 1. Exact object and what counts as done

Over C, an object is a Coble surface S in the sense of Dolgachev–Zhang, Introduction, for which |-2K_S|={C} with C one connected smooth curve, together with its anti-bicanonical double cover and covering involution. Classical means that some plane presentation is the blow-up of P^2 at ten distinct points that are ordinary nodes of an irreducible plane sextic. A response must decide existence of non-classical objects, decide whether they form an additional connected or irreducible component of the cover-retaining stack, and must not replace stack monodromy by a plane-model group.

## 2. Source audit

Dolgachev–Zhang 6.1 defines K3-type by reducedness. Lemma 6.2 gives the normal K3 double cover. Theorem 6.3 excludes rational type for every reduced-member surface. Proposition 6.4(2) characterizes terminal surfaces by a unique reduced disjoint union of (-4)-curves. Theorem 6.5 gives the fibre conditions for K3-type; Theorem 6.6 constructs a non-minimal rational Jacobian elliptic double cover in a non-K3-type case. Theorem 6.7 is a finiteness theorem for general terminal elliptic K3-type surfaces, not a plane-model or moduli theorem. Example 6.10 has unique anti-bicanonical divisor R_1+...+R_4+2R_5, non-reduced, so it is outside #807 although its anti-bicanonical system is nonempty.

## 3. Proposed decision to check

The current main-line page claims the third alternative: non-classical objects exist (Z_8 and Z_64), but classical objects are open, dense, and connected, hence there is no additional component. Existence uses explicit sextics and an E_8 obstruction. Density uses the nine-dimensional fixed-involution deformation and Noether–Lefschetz hypersurfaces. Connectedness of the classical locus uses Harris, Lemma (1.2), whose full symmetric monodromy on the nodes was read, and Harris–Morrison §6.E, Initial reductions and Uniform position principle (6.45).

## 4. Monodromy boundary

There is no new component whose monodromy is to be computed. For the actual cover stack of @def:coble-moduli-functor, the analytic chart and descent inputs are established, and @cor:coble-monodromy-on-m-of-the-whole-stack computes the universal invariant-lattice monodromy as $W(E_{10})$. The algebraic stack properties are established by @prop:coble-cover-stackification-dm and @thm:coble-stackification-smooth-finite-type.

The universal anti-invariant group of @def:gamma-co-groups(1) is $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The sign question for the specified resultant-square-root family on $B$ remains separate (@qst:gamma-co-sign-is-realised). The cover-stack sign and the scalar equation loop do not answer that chosen-family question (@rmk:where-the-sign-is-a-loop).


## 5. Independent review outcome

Review-A verified the explicit sextics and full E8 obstruction and was accepted after the projective-irreducibility sentence was split into its two separate inferences. Review-B verified freeness, openness, density, connectedness and irreducibility and was accepted after the tangent/open-image calculation, smoothness citation and local-finiteness inequality were repaired. Review-C verified all Dolgachev–Zhang hypotheses and monodromy scope and was accepted after the canonical identity, Halphen reference, node/cusp proof and rank/type citation repairs. The accepted independent model check and final self-read pass on ledger entry 16; the separate independent Kimi MET acceptance clause remains open.
