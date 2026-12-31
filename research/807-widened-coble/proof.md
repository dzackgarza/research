# #807: the widened smooth-member Coble family

**Status**: PROVED #16. The argument was checked by: model.

  model: PASS: accepted independent DeepSeek reviews A, B and C cover all three proof layers after their requested repairs; scope limits are explicit
  self: PASS: final self-reading of the repaired page, source hypotheses, E8 obstruction, deformation and component logic, and monodromy separation

Review-A was accepted with a clarification separating affine irreducibility from exclusion of the line at infinity. Review-B was accepted after the fixed-locus differential, smoothness-citation and local-finiteness repairs. Review-C was accepted after the canonical identity, Halphen-plane-model citation, node/cusp proof and lattice-rank citation repairs. Details are in `checks/accepted-reviews.md`.

Acceptance item 2 of the issue (an independent Kimi MET review) remains NOT MET; the accepted DeepSeek reviews are not that review.

## Decision

Over the complex numbers, let S be a Coble surface in the sense of Dolgachev–Zhang, Introduction, with |-2K_S|={C} and C one connected smooth curve, together with its anti-bicanonical double cover and involution. Then:

1. Non-classical objects exist. The surfaces S_Z8 and S_Z64 are objects of the cover-retaining stack, but neither has any presentation as the blow-up of P^2 at ten distinct ordinary nodes of an irreducible plane sextic.
2. The classical objects form an open, dense, connected, irreducible substack strictly smaller than the full stack. Every non-classical object is therefore a limit of classical objects. There is no additional connected or irreducible component.
3. Thus the issue's dichotomy (every object classical, or a further component) is false. No identity of the widened stack with the classical quotient is asserted.

## Decisive reduction

Smoothness implies reducedness. Dolgachev–Zhang Definition 6.1 puts every object in the K3-type case and Lemma 6.2 gives the normal K3 double cover, smooth in this case. Lemma 1.2(1) and adjunction give p_a(C)=0, C^2=-4 and K_S^2=-1; Proposition 6.4(2) gives terminality. Theorem 6.3 excludes rational type and Theorem 4.3 gives a birational morphism to P^2. The total-transform canonical-class calculation gives ten centres and an irreducible rational plane sextic, all of whose singular and infinitely near singular points are double points. It does not imply ten distinct centres or ordinary nodes.

Conversely, blowing up an irreducible rational sextic at its successive double points resolves it after ten blow-ups because a plane sextic has arithmetic genus 10 and each double-point blow-up lowers delta by one. The strict transform C satisfies C=-2K and C^2=-4, and it is the unique anti-bicanonical member; |−K| is empty.

Dolgachev–Zhang Theorem 6.7 is not a classification theorem: it adds elliptic, terminal, K3-type and invariant-Picard generality hypotheses and concludes finiteness of negative-curve orbits. The non-classical examples have anti-invariant classes, so that generality fails. Example 6.10 has the unique anti-bicanonical divisor R_1+...+R_4+2R_5: nonempty but non-reduced, hence outside the smooth-member family and outside K3 type. Empty, reduced-but-singular and uniquely non-reduced systems are kept distinct.

## Existence of non-classical objects

Z8 is

  (y^2 z - x^3 - 3xz^2 + 4z^3)^2
    + 8z^3(y^2 z - x^3 + 3xz^2 - 2z^3) = 0,

and Z64 is

  (y^2 z - x^3 + 15xz^2 - 22z^3)^2
    + 64z^3(y^2 z - x^3 + 12xz^2 - 16z^3) = 0.

Both are irreducible rational sextics. Their singularities are A_15+2A_1 and A_15+A_1+A_2, so the reduction above makes them objects. Eight resolution curves from the A_15 point and the strict transform of z=0 form an E_8 diagram of (-2)-curves, with R_i=E_i-E_{i+1} and L=H-E_1-E_2-E_3.

The general obstruction is prop:coble-e8-configuration-excludes-ten-distinct-centres. If ten disjoint (-1)-curves existed, unimodularity of E_8 would split Pic(S), a mod-two pigeonhole argument in its rank-three complement would give [E_i]-[E_j]=alpha+2x for an E_8 root alpha, and lifting to the K3 cover would produce a class Gamma of square -2. Riemann–Roch makes Gamma or -Gamma effective. Pushforward then forces E_j+pi_*G=E_i as divisors, impossible because E_i is the only effective divisor in its class. Hence no ten-distinct-point blow-down exists on either surface.

## Open, dense, connected and no new component

Grivaux Proposition 3.1 supplies completeness on the free PGL_3 configuration locus, proving that ten distinct centres and ordinary nodes persist locally. Huybrechts Chapter 6, Corollary 2.7, Remark 2.6, Proposition 2.8 and §2.4 supply the smooth universal deformation, the involution on its base, the local period isomorphism and the (1,1)-hyperplanes. The relative quotient construction turns the nine-dimensional fixed-involution deformation into a family of objects.

Every (-2)-curve or tangent (-1)-curve creates an anti-invariant class of square -4 or -6; without either obstruction every plane presentation is classical. The two norm conditions cut out locally finite proper analytic hypersurfaces, and the still larger countable Noether–Lefschetz union has dense complement. Therefore classical objects are dense in every such local family and every object is a limit of them.

Harris–Morrison §6.E, Initial reductions and (6.45), proves that V_6,0 is irreducible and that node monodromy is the full symmetric group. Hence the labelled classical configuration space is connected and its quotient images are connected and irreducible. With openness and density, this proves there is no further connected or irreducible component.

## Monodromy boundary

There is no extra component whose monodromy remains to be computed. The current object is the actual cover stack $\mathcal K^{\mathrm{an}}$ of @def:coble-moduli-functor, over the intrinsic surface stack of @def:coble-surface-family. The analytic chart property is proved by @thm:coble-chamber-stack-presentations(1), and @cor:coble-monodromy-on-m-of-the-whole-stack computes the universal invariant-lattice monodromy as $W(E_{10})$. Algebraicity and Deligne--Mumford status are established in @prop:coble-cover-stackification-dm; smoothness and finite type are established in @thm:coble-stackification-smooth-finite-type.

The universal anti-invariant group is separately defined by @def:gamma-co-groups(1) and computed as $\Gamma_\Co=\Orth^+(T_\Co)$ in @thm:gamma-co-is-the-stack-monodromy, including on the classical open substack. For the specified resultant-square-root family on the effective labelled presentation $B$, the remaining integral sign question is @qst:gamma-co-sign-is-realised. Neither the universal group nor the lattice identity $-\id\in W(T_\Co)$ settles that particular-family question (@rmk:where-the-sign-is-a-loop). These current monodromy conclusions use the cited book theorems; the historical #807 reviews below remain reviews of their recorded submissions.

## Checks and skipped checks

- Exact symbolic substitution and E_8 Gram determinant: PASS, `checks/exact-symbolic.txt`; the standard-basis root computation gives 240 roots, 120 classes modulo 2E_8, each one antipodal pair: `checks/e8-root-classes.txt`.
- Singular absolute-factor, genus and singularity rerun: PASS, `checks/singular-run.txt`.
- Pandoc parse: no warning.
- `docs_check.py --source`: byte-identical to detached main; 28 pre-existing bibliography findings on other pages, none on this page.
- Dependency graph: same 125 pre-existing findings as main after normalization; no new finding; one new block and 23 new edges.
- `git diff --check`: clean.
- Two targeted pytest commands did not run: collection fails because `dzack_research` is unavailable (pytest exit 4). No Sage suite, full engineering suite, render, or CI result is claimed.
- Independent model reports: accepted in all three scopes, `checks/accepted-reviews.md`. Scope boundaries are recorded there and are not silently extended to universal-stack monodromy.

Sources read for this result: Dolgachev–Zhang Introduction, §1.1–§1.10, §2.1, §4.1–§4.3, §6.1–§6.7 and Example 6.10; Grivaux Proposition 3.1; Harris Lemma (1.2); Alexeev–Engel–Han Definition 2.2 and Lemma 2.7; Harris–Morrison Definition (1.48), Theorem (1.49)(1), §6.E Initial reductions and (6.45); Huybrechts Chapter 1 (2.5) and Chapter 6 Remark 2.6, Corollary 2.7, Proposition 2.8 and §2.4. All citations in the new text use author and numbered statement, not page locators.
