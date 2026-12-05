# The one-node $(4,4)$ presentation does not cover the wider smooth degree-two Coble locus

## 1. Objects and period groups

Work over $\mathbb C$. Let $\mathfrak R_2^{\mathrm{node}}$ be the resolved one-node cover-tuple stack defined in `direct-moduli-functors-arithmetic-groups-and-period-spaces.md`, Definition `def:geometric-monodromy`. Its objects retain the smooth K3 cover, the Coble and del Pezzo involutions, the one-$A_1$ contraction, the degree-four class, and the exceptional root. Forgetting the additional del Pezzo/contraction data gives its underlying object in the **wider smooth** cover stack $\mathcal K_2^{\mathrm{an}}$ (classical plane presentations are not required). An object of the latter has a nef quotient class $h$ satisfying
\[
h^2=2,\qquad h\cdot K_S=0,
\]
and its K3 pullback $\widetilde h$ has square four.

Write
\[
D^+\subset \mathbb D(T_{\mathrm{Co}}),\qquad
Z_T=\bigcup_{\substack{\delta\in T_{\mathrm{Co}}\\\delta^2=-2}}(\delta^\perp\cap D^+),
\qquad
\Gamma=R_{\mathrm{gent}}\cap O^+(T_{\mathrm{Co}}).
\]
The common group equality used below is the four-label equality of Theorem `thm:B25`, combined with the monodromy identification in Lemma `lem:d2-degree-two-base`; no memberwise chamber-preserving group is used. The intrinsic smooth polarized period realization used below is exactly Lemma `lem:d2-degree-two-base`(2): every point of $(D^+\setminus Z_T)/\Gamma$ is realized by an actual object of $\mathcal K_2^{\mathrm{an}}$, with the prescribed integral ramification and numerical polarization labels. Its proof uses Alexeev--Engel--Han, *Compact moduli of K3 surfaces with a nonsymplectic automorphism*, Lemma 2.7(1), namely realization away from the anti-invariant root arrangement when an invariant ample class exists, together with the explicit argument putting $h_M$ in the closure of the chosen chamber. Lemma 2.8 of the same paper supplies the corresponding marked moduli space, but is not being used as a substitute for the polarization argument.

For the direct one-node family, Proposition `prop:one-node-period-image`(2) says that its period image contains a nonempty Zariski-open subset of a component of $\Gamma\backslash\mathbb D(T_{\mathrm{Co}})$. Theorem `thm:coble-degree-two-torelli` gives point-level Torelli on the exact intrinsic locus, not an equivalence of stacks.

## 2. An explicit integral root and its wall

Use the standard block-compatible gluing of Propositions `prop:coble-enriques-ambient-isometry` and `prop:coble-block-compatibility`. In the $U(2)$ summand of $S_{\mathrm{Co}}$, let $e,f$ be an isotropic basis with $e\cdot f=2$, and let $e',f'$ be such a basis in the $U(2)$ summand of $T_{\mathrm{Co}}$. Put
\[
H=e+f,\qquad s=e-f,\qquad t=e'-f',\qquad A=2H-\alpha.
\]
Here $\alpha$ is the additional $(-2)$-summand of $S_{\mathrm{Co}}$, orthogonal to the displayed $U(2)$. Thus
\[
H^2=4,\quad H\cdot\alpha=0,\quad s^2=t^2=-4,\quad H\cdot s=0,
\]
and $t$ is primitive in $T_{\mathrm{Co}}$.

The $U(2)$ discriminant block has four elements. Its unique class of quadratic value $1$ is
\[
[(e'+f')/2]=[(e'-f')/2]=[t/2],
\]
the equality holding in $A_{U(2)}=U(2)^\vee/U(2)$: the two half-vectors differ by $f^{\prime}\in U(2)$. Since $[s/2]$ has value $1$ on the source and the gluing is a block-compatible anti-isometry, $(s+t)/2$ belongs to the unimodular overlattice $L_{K3}$. Define
\[
r:=\frac{s+t}{2}\in L_{K3},\qquad W_t:=t^\perp\cap D^+.
\]
The intersection form gives
\[
r^2=\frac{s^2+t^2}{4}=-2,
\qquad H\cdot r=\frac{H\cdot s}{2}=0,
\qquad \alpha\cdot r=0,
\qquad A\cdot r=0.
\]
Moreover $s\in S_{\mathrm{Co}}$ is orthogonal to every period in $\mathbb D(T_{\mathrm{Co}})$, so
\[
r^\perp\cap D^+=W_t.
\]
Unlike the pure anti-invariant roots used to define $Z_T$, this is an integral mixed root whose $T_{\mathrm{Co}}$-normal $t$ has square $-4$.

## 3. Main theorem

**Theorem (exact scope: smooth degree-two covers).**
Let $\mathcal P_{\mathrm{dir}}\subset D^+$ be the set of periods of full integral markings of resolved one-node invariant $(4,4)$ tuples which carry their four labels to the standard model. It is invariant under the common group $\Gamma$ (the four-label group): re-marking a tuple by a label-preserving ambient isometry changes neither the tuple nor any of the calculations below. Let $F:\mathfrak R_2^{\mathrm{node}}\to\mathcal K_2^{\mathrm{an}}$ be the forgetful construction on underlying nef-degree-two Coble covers. Then:

1. $\mathcal P_{\mathrm{dir}}\cap W_t=\varnothing$.
2. $W_t\setminus Z_T$ is dense and open in $W_t$. Every one of its $\Gamma$-orbits is the period of an actual object of $\mathcal K_2^{\mathrm{an}}$. These objects are not isomorphic, as polarized Coble covers, to the underlying object of any one-node $(4,4)$ tuple.
3. Consequently $F$ is not essentially surjective, and the direct one-node period map is not onto $(D^+\setminus Z_T)/\Gamma$. In particular, the invariant nodal $(4,4)$ locus cannot be equivalent, by the forgetful comparison, to the whole wider smooth degree-two Coble stack, and its Target-B period comparison cannot use the whole smooth open of the normalized Heegner divisor.
4. The failure is on special Heegner strata, not at a general point. There is a nonempty Zariski-open $U$ in the relevant arithmetic period component such that every intrinsic smooth polarized object whose period lies in $U$ is isomorphic to the underlying object of a one-node $(4,4)$ tuple. Statement 3 is compatible with coarse general-point coverage, but not with full essential surjectivity or a full-stack equivalence.

### 4. Proof of (1)

On the one-node model one has
\[
A=2H-\alpha=\widehat\pi^*(-K_{\widehat Y}),
\]
where $\widehat\pi$ is finite and $\widehat Y$ is the degree-seven del Pezzo blow-up of $\mathbb P^1\times\mathbb P^1$ at the node. Hence $A$ is genuinely ample; this is Proposition `prop:one-node-period-image`, proof of part (1), not only a numerical class.

If $x\in\mathcal P_{\mathrm{dir}}\cap W_t$, then $r$ is orthogonal to $x$ and hence is algebraic on the corresponding marked K3 surface. Riemann--Roch gives
\[
h^0(r)+h^0(-r)=h^1(r)+\frac{r^2}{2}+2\ge1.
\]
Thus one of $r,-r$ is effective. Ampleness of $A$ makes its intersection with either nonzero effective representative strictly positive, whereas $A\cdot r=0$. Contradiction. Therefore no marked period of the direct construction lies in $W_t$.

### 5. Proof of (2)

The root mirrors in $Z_T$ form a countable locally finite analytic arrangement. For a root $\delta\in T_{\mathrm{Co}}$, the intersections $\delta^\perp\cap W_t$ cannot all equal $W_t$: equality of the two hyperplanes would imply $\delta\in\mathbb Q t\cap T_{\mathrm{Co}}=\mathbb Zt$ by primitivity of $t$, impossible because $\delta^2=-2$ and $t^2=-4$. Hence these intersections are proper closed analytic subsets of $W_t$. Baire's theorem shows that their union does not cover $W_t$, and local finiteness shows that $W_t\setminus Z_T$ is open as well as dense.

By the exact intrinsic realization cited in §1, every point of $(W_t\setminus Z_T)/\Gamma$ is the period of an actual object of $\mathcal K_2^{\mathrm{an}}$. If such an object were isomorphic to $F(b)$ for a one-node tuple $b$, its period orbit would belong to $\mathcal P_{\mathrm{dir}}/\Gamma$. Since $\mathcal P_{\mathrm{dir}}$ is $\Gamma$-invariant, a representative in that same orbit would lie in $\mathcal P_{\mathrm{dir}}\cap W_t$, contrary to (1). This proves both assertions.

It is important that (2) uses only $t^2=-4$, not Riemann--Roch effectivity of $t$: no smooth-Coble obstruction of the pure $(-2)$ type is being claimed at this wall.

### 6. Proof of (3) and (4)

Statement (3) is the functorial and period-level formulation of (2); failure of essential surjectivity already rules out an equivalence.

For (4), let $U$ be the nonempty Zariski-open set supplied by Proposition `prop:one-node-period-image`(2), shrunk inside the component containing the direct periods. Every direct period avoids $Z_T$ by the usual effective-root argument, so $U$ lies in the intrinsic smooth period locus. If $Q$ is an intrinsic smooth polarized object with period in $U$, choose a one-node tuple $b$ having that period after the common group identification. Theorem `thm:coble-degree-two-torelli` applies to the two actual nef-degree-two covers and gives an isomorphism $Q\simeq F(b)$ respecting their covers and numerical classes. This is a pointwise conclusion on isomorphism classes; no claim about isomorphism sheaves or a universal family over $U$ is made. Since $U$ is nonempty Zariski-open in the irreducible period component, it is dense, giving the stated general-point coverage.

## 7. What this does and does not settle

* It gives an explicit geometric counterexample to **full** coverage of the wider smooth degree-two Coble stack by the one-node invariant $(4,4)$ presentation, while preserving coarse general-point coverage.
* It says that any direct/Enriques arrow asserted on the whole smooth Heegner open must be restricted to the actual direct image. It does **not** disprove the arithmetic normalization map $D^+/\Gamma\to\Delta_2$, the existence of a direct arrow on its actual domain, or the normalized arithmetic Heegner restriction theorem.
* The counterexample is stated for the wider smooth stack $\mathcal K_2^{\mathrm{an}}$. It does not assert that the same wall meets the smaller classical locus $D_{\mathrm{cl}}$.
* It does not compare isomorphism sheaves of the plane-presentation groupoid, and does not decide whether the presentation is an equivalence onto a suitably restricted substack after deck rigidification.
* It concerns no KSBA boundary point. In particular it supplies no cusp-245 marked Coble degeneration, no regularization of the root action, no dlt/slc quotient or discrepancy statement, no stable contraction, no Type II/III realization, and no resolved-pair/contracted-pair comparison. Those original research#669 obligations remain open and are not reduced by this result.

## 8. Source locations used at revision `7852c8a`

Within `.scratch/issue669-rectangle-correction/`:

* `writing/coble/heegner-report/coble-heegner-research-report/direct-moduli-functors-arithmetic-groups-and-period-spaces.md`, Definitions `def:resolved-coble-cover-tuple` and `def:geometric-monodromy`.
* `writing/coble/heegner-report/coble-heegner-research-report/coble-lattice-conventions.md`, Proposition `prop:one-node-period-image`, especially lines 212--243 in that revision.
* `writing/coble/lattices-and-moduli/moduli-construction/the-family-of-degree-two-polarized-coble-surfaces.md`, Definition `def:coble-family-degree-two`, Lemma `lem:d2-degree-two-base` (2), and Theorem `thm:coble-degree-two-torelli`.
* `writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group/the-sign-involution.md`, Proposition `prop:coble-enriques-ambient-isometry`.
* `writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group/comparison-of-the-arithmetic-groups.md`, Proposition `prop:coble-block-compatibility` and Theorem `thm:reflected-pair-integral-gluing`.
* `writing/coble/heegner-report/coble-heegner-research-report/proof-strategies-and-research-programs.md`, Theorem `thm:B25`, only for the common four-label/Heegner period group.
* `writing/coble/lattices-and-moduli/moduli-construction/quotient-stack-presentations-and-monodromy.md`, Theorem `thm:coble-period-surjectivity`, for the pure-root obstruction and its proof by effectivity.

The independently fetched AEH manuscript is `aeh-nonsympK3.pdf`; text extraction is `aeh-nonsympK3.txt`. Its Lemma 2.7(1) has the exact root-avoidance/invariant-ampleness hypothesis described above. No unproved issue prerequisite is assumed in the one-wall argument.
