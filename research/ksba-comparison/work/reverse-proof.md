# Candidate counterexample to the reverse marked-root implication

**Claim.** The reverse implication is also false. There are two actual stable degenerations $\xi_0,\xi_1$ of degree-two Coble pairs in the Type II boundary over the marked cusp-five chart with the same additional $T_{\mathrm{Co}}$-root decoration $r_{12}$ and the same Picard--Lefschetz transform, but nonisomorphic KSBA stable pairs. The identity of $\Gamma_{\mathrm{Co},2}$ transports the first decoration to the second.

## Exact lattice data

Use the basis and roots of `computations/reports/coble_650-cusp-five-converse.py`. Put
$$v=r_1+r_2+r_{10}+r_{11}+r_{14}=(2,2,6,7,-4,3,5,6,4,3,2,1)^t,$$
where these five roots occur with coefficient one in the radical of the printed maximal parabolic configuration with labels $1,2,4,5,6,10,11,12,13,14$. The configuration is the type $\{4,5\}$ entry of the exact cusp admissibility audit. Then
$$J=\ZZ\eta_5+\ZZ v$$
satisfies
$$\eta_5^2=v^2=\eta_5\cdot v=0,\qquad \delta\cdot\eta_5=\delta\cdot v=0,$$
$$r_{12}^2=-2,\qquad r_{12}\cdot\eta_5=r_{12}\cdot v=0.$$
Both generator rows are primitive and their Smith invariants are $(1,1)$. Hence $J$ is a primitive totally isotropic plane in $T_{\mathrm{Co}}=\delta^\perp$, and every Type II monodromy representative in $J$ is orthogonal to $r_{12}$. This is not AEGS Example 4.16's unmarked $\{1,4\}$ ray.

## Two actual stable limits with the same transform and different $j$

The normalized arithmetic restriction `cor:coble-polarized-semitoroidal-closures` gives the restricted Type II component with its induced rank-two compatibility data. Since $J\subset\delta^\perp$, that component is a Type II boundary curve of the standard degree-two Coble closure. The map to the ambient Enriques Baily--Borel curve is finite, so the classical $j$ takes uncountably many values there.

At the fixed plane $J$, after using $\eta_5$ to normalize the vanishing cycle, the Picard--Lefschetz transform depends only on a class in $J/\ZZ\eta_5$, which has rank one. Hence countably many monodromy transforms occur, and each is Type II because $J$ is totally isotropic. Comparing the two cardinalities gives one Picard--Lefschetz transform for which two stable pairs $P_0,P_1$ occur with different $j$. This is precisely `thm:ia-data-verdict(3)`, restricted to the marked $J$ whose exact lattice data are above. Items (1)--(2) of that same theorem say that $(\Gamma(X_0),R_{\mathrm{IA})$ may be chosen identically and that these data determine the common combinatorial type/stratum, not the point within it.

The actual-degeneration step is as follows. For a chosen class in $J$, use the corresponding monodromy direction in the type-IV tube domain over $\delta^\perp$, with the residual component period chosen in $\delta^\perp\cap r_{12}^\perp$. In coordinates $z(t)=z_0+(\log t/2\pi i)\lambda$ over a pointed disc, the line is represented by
$$\Omega(t)=f_0+z(t)-\tfrac12(z(t),z(t))\eta_5,$$
where $f_0$ is a rational isotropic partner to $\eta_5$ in $\Delta^\perp$ with $(f_0,\eta_5)=1$. The root equations are
$$(r_{12},z(t))=(r_{12},z_0)=0,\qquad(\delta,\Omega(t))=0.$$
Small $|t|$ gives a positive-tube period arc. Replacing the direction by a positive integral multiple gives a representative in the actual unipotent translation lattice. In a toroidal refinement the arc extends over the disc, and the residual choice of $z_0$ gives the Type II modulus. The actual degree-two Coble period locus contains a dense algebraic open of the full Heegner quotient (`prop:coble-polarized-actual-period-loci`). Varying $z_0$ in the open tube avoids the proper analytic complement of that locus on the punctured arc. A finite base change lifts the resulting coarse arc to the finite-inertia moduli stack, and properness of the KSBA stable-pair moduli problem extends the stable family. Separatedness identifies its central value with the already computed stable limit; ramified base change only multiplies the monodromy direction by a positive integer and does not change the wall equations.

Unnormalized pairs, not normalized coarse points. The published AEGS revision, proof of Theorem 5.9 (Nagoya Math. J. 259 (2025), printed p. 612), states that the normalization dominates Baily--Borel and that a Type II stable surface recovers its $j$-invariant: either from an elliptic double curve, or from the double cover of $\mathbb P^1$ branched at the four distinguished $A_1$ points on a $\mathbb P^1$ double curve. Therefore $j(P_0)\ne j(P_1)$ implies $P_0\not\simeq P_1$ as KSBA pairs. This is stronger than merely distinguishing their normalized arithmetic boundary points.

## The common root decoration and conclusion

Choose a permitted degree-two Enriques marking $h_0$ with $h_0\delta=r_{12}$ and $h_0(\ZZ\eta_5)=\ZZ\eta_5$, as in the accepted forward example. Use that same external marking on both degenerations, preserving their families and central pairs. Their actual Coble vanishing class is $\delta$, and $h_0^{-1}(r_{12})=\delta$ on both. The additional $T_{\mathrm{Co}}$-root decoration is the additional cusp/monodromy datum, not a second persistent nodal class on a smooth Coble K3 cover. Both realizations satisfy the stronger $r_{12}$-wall equation because the tube arcs were chosen in $r_{12}^\perp$.

The two literal decorations are both $r_{12}$, and $\operatorname{id}_{T_{\mathrm{Co}}}\in\Gamma_{\mathrm{Co},2}$ transports one to the other. Yet the pairs are nonisomorphic. Hence
$$\Gamma_{\mathrm{Co},2}\text{-transport of the extra marked root}\not\Longrightarrow
\text{isomorphism of the actual decorated stable pairs.}$$

Together with `ex:coble-no-moduli-loss-counterexample`, this decides both directions negatively. It does not supply an unnormalized decorated semitoroidal identification or #671 Target B. It also does not refute `thm:ia-data-verdict(1)--(2)` or the normalized restriction: common combinatorial types and cone strata are retained, while the point within a Type II stratum is not determined by its monodromy or root decoration.
