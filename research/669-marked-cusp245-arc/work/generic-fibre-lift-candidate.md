# Generic-fibre lifting: the valid reordering and the remaining root obstruction

## Status

At the assigned revision `637d550c782a2c629b52314caff7c80e104f3efa`, the proposed change of order **does repair the abstract function-field lifting error**, provided the open $V$ is chosen inside the actual image of the Horikawa parameter map *before* the curve is chosen. One then obtains an actual one-node Horikawa resolved K3 cover, its two commuting involutions, polarization, exceptional divisor and integral local systems over a finite extension of the function field, and these data spread out over a punctured curve.

This does **not** restore the retracted cusp-245 theorem. In particular:

* it says nothing about contact order one or the displayed $N$;
* it does not prove the inverse resolved-cover/singular-pair equivalence of research #666;
* it does not establish new central ramification or the modified central model; and
* the further assertion in `research/669-marked-cusp245-arc/checks/claim.md` that the Horikawa exceptional cycle is the prescribed $\alpha_{10}$ and satisfies $I_{\mathrm{Co}}\alpha_{10}=\alpha_{10}$ is incompatible with the current standard coordinate dictionary, for a precise reason explained below.

Thus the lift is proved with the **actual Horikawa root marking**, not with the stronger $\alpha_{10}$ assertion. This is not a nonexistence proof for every conceivable arc at cusp 245; it is a precise obstruction to using the one-node Horikawa lift as proof of that stronger assertion.

## 1. The finite-type lifting lemma, with no dominance-only inference

I isolate the general statement so that every use of dominance is visible.

**Lemma 1.1.** Let $f:P\to U$ be a dominant morphism of finite-type $\mathbf C$-schemes, with $U$ integral. Suppose that $P$ carries a finitely presented family of objects of a specified kind. Then there is a nonempty open $V\subset U$ contained set-theoretically in $f(P)$, with the following property.

Let $C$ be an integral $\mathbf C$-curve and let $C\to U$ be a nonconstant morphism whose generic point $\eta$ lands in $V$. Put $K=\mathbf C(C)$. Then:

1. $P_\eta=P\times_U\operatorname{Spec}K$ is nonempty.
2. There are a finite field extension $K'/K$ and a morphism $\operatorname{Spec}K'\to P$ over $\operatorname{Spec}K\to U$.
3. If $C'$ is the normalization of $C$ in $K'$, then, after removing finitely many points from $C'$, the family over $P$ pulls back to a family over the resulting open curve $C'^\circ$, and the composite $C'^\circ\to C\to U$ is the restriction of the natural map $C'\to C$.

**Proof.** Chevalley's theorem (Stacks, Theorem 10.29.10, tag `00FE`, for finite-presentation ring maps, applied on affine covers) says that $f(P)$ is constructible. A dense constructible subset of a Noetherian integral scheme contains a nonempty open. Indeed, write it as a finite union of locally closed pieces. One piece contains the generic point of $U$; density forces the closed part of that piece to be all of $U$, so the open part of that piece is the required $V$. The key point is that $V$ is not merely dense in the image: it is **contained in the image**.

Because $\eta\in V\subset f(P)$, the fibre $P_\eta$ is nonempty. This is pointwise coverage at $\eta$, not an inference from density. The scheme $P_\eta$ is of finite type over the field $K$. Choose a closed point $x\in P_\eta$. By Hilbert's Nullstellensatz (Stacks, Theorem 10.34.1, tag `00FV`, including its final sentence for finite-type $K$-algebras), its residue field $K'=\kappa(x)$ is a **finite** extension of $K$. The closed point gives the required $K'$-point of $P$.

Finally, let $p\in P$ be the image of that $K'$-point and choose an affine open $\operatorname{Spec}A\subset P$ containing $p$. The morphism corresponds to a ring map $A\to K'$. Each of the finitely many generators of the finitely generated $\mathbf C$-algebra $A$ maps to an element of the function field $K'=\mathbf C(C')$. All these elements are regular on a common nonempty open $C'^\circ\subset C'$. Hence the ring map spreads to $A\to\mathcal O(C'^\circ)$, proving (3). Pulling back the finitely presented universal family requires no further choice. Normalization in a finite extension is finite here because $C$ is a finite-type $\mathbf C$-curve. $\square$

The argument extends to a **marked Coble curve** $C$ by regarding its marking as a section of the relevant finite-type period/moduli atlas or as a marking of the pulled-back local system after passing to $C'$. It does not allow an arbitrary relabelling: any prescribed label must be one retained by the parameter family and by its marking-change group. This distinction matters in §4.

### 1.2 The failed old ordering, in a hand-checkable example

Let $U=\mathbf A^2=\operatorname{Spec}\mathbf C[x,y]$, let $P=D(x)\subset U$, and let $f$ be inclusion. Then $f$ is dominant and $V=D(x)$ is an open contained in its image. If one first chooses $C=V(x)$ (the $y$-axis), then $\eta_C\notin f(P)$ and $P_{\eta_C}=\varnothing$. Every base change of the empty scheme remains empty. Choosing $C$ afterward with generic point in $D(x)$ avoids exactly this failure.

### 1.3 Curve selection after $V$

In the cusp application, $p$ has already been selected in the normalized proper closure $Y_{\mathrm{con}}$. After producing $V$, choose a curve through $p$ whose generic point is in $V$: in a projective embedding, take successive general hyperplane sections through $p$ until the intersection is a curve, using Bertini irreducibility at the last step (or take the whole normalization if $Y_{\mathrm{con}}$ is already a curve). At every step, avoiding the proper closed complement of $V$ is a nonempty open condition. Normalize the curve and choose a local branch at $p$. Lemma 1.1 then applies. This order is essential.

The degree of the resulting finite map of function fields and the ramification index of the selected local branch must be retained subsequently. The lifting lemma itself supplies no monodromy normalization.

## 2. What the one-node Horikawa parameter family actually carries

Let $B$ be the one-node locus of `prop:one-node-family`: $\tau$-invariant $(4,4)$ sections on $Y=\mathbf P^1\times\mathbf P^1$, vanishing at the chosen $\tau$-fixed point $p_0$, with a nondegenerate ordinary node there and no other singularity. This is a nonempty open of an irreducible projective incidence hyperplane, hence finite type and irreducible.

### 2.1 Forward resolved-cover transport

`prop:one-node-family`(1)--(4) gives, over all of $B$:

* a flat projective singular double cover $\mathcal X^\sharp\to B$ and a smooth proper resolved K3 family $\widehat{\mathcal X}\to B$;
* the fibrewise regular commuting involutions $\iota_{\mathrm{Co}}$ and $\iota_{\mathrm{dP}}$ on both models;
* the relatively big nef line bundle $\mathcal H$, of square four on each resolved fibre; and
* the exceptional divisor $\mathcal D$, a smooth conic bundle with $\mathcal D_b^2=-2$ and $\mathcal H_b\cdot\mathcal D_b=0$.

`prop:tuple-of-the-construction` identifies $\iota_{\mathrm{Co}}$ and $\iota_{\mathrm{dP}}$ as nonsymplectic, shows that their product is symplectic, and proves that $H$ and the exceptional class are fixed by both involutions. Its fixed-locus calculation is important below: for exactly one node, the divisorial fixed locus of $\iota_{\mathrm{Co}}$ is precisely the exceptional curve $\mathcal D_b$.

The contraction is not inferred from numerical intersection numbers: $\widehat{\mathcal X}$ was obtained from the already prescribed $\mathcal X^\sharp$ by blowing up the nodal section. The quotient by $\iota_{\mathrm{Co}}$ and the descended ruling classes give the degree-two class $h_S$, whose pullback is $H$. Hence these are genuine objects of `def:resolved-coble-cover-tuple`, and therefore of the genuine one-node cover-tuple stack $\mathfrak R_2^{\mathrm{node}}$ used in `def:geometric-monodromy`. This is the **forward** transport $B\to\mathfrak R_2^{\mathrm{node}}$. It does not assume `prob:cover-singular-equivalence`.

Since $\widehat{\mathcal X}\to B$ is smooth and proper, $R^2\widehat\pi_*\mathbf Z$ and the invariant/anti-invariant integral subsystems are local systems wherever their ranks are constant, in particular on the one-node tuple locus. The classes $c_1(\mathcal H)$ and $[\mathcal D]$ are flat for Gauss--Manin (`prop:one-node-family`(4)); the actions of the two regular involutions are compatible with parallel transport. Consequently, pullback along $C'^\circ\to B$ supplies actual integral local-system compatibility, not merely an equality of coarse period points. Markings are chosen analytically on the punctured curve; no transcendental marking is being mistaken for an algebraic family.

### 2.2 Forward contracted-pair transport

For completeness, here is why the same parameter base also has a forward map to the contracted-pair closure, without claiming an inverse equivalence.

Take the finite quotient
$$q_{\mathrm{Co}}:\mathcal X^\sharp\longrightarrow\mathcal Z=\mathcal X^\sharp/\langle\iota_{\mathrm{Co}}\rangle.$$
Characteristic-zero invariants form an exact direct summand, so $\mathcal Z\to B$ is flat and formation of the quotient commutes with base change; projectivity follows from the quotient presentation used in `prop:coble-nodal-ksba-specialization`. Fibrewise, `prop:coble-quarter-singularity` proves that $\mathcal Z_b$ has exactly one $\tfrac14(1,1)$ singularity and no other singularity. The second involution descends to an involution $\tau_{\mathcal Z}$. Let $\overline{\mathcal W}$ be the image of the branch divisor $\mathcal R=(z=0)$; it is flat because it is again described by a direct-summand invariant construction. The descended ruling classes give a relative Picard class $h^\sharp$ with $(q_{\mathrm{Co}}^*h^\sharp)_b=\pi_b^*\mathcal O_Y(1,1)$ and $(h^\sharp_b)^2=2$. The local choice of linearization at the unique fixed point is exactly the one explained in the polarization paragraph of `prop:coble-nodal-ksba-specialization`; after fppf localization it gives the required relative Picard section. On the resolved Coble surface, `prop:coble-two-pair-log-volumes` gives $W^2=7$, $C^2=-4$, $W\cdot C=2$ and $\mu^*\overline W=W+C/2$. Hence $(\overline W_b)^2=7+2-1=8$, and $\overline W_b$ is $\mathbf Q$-Cartier because the unique cyclic quotient singularity has finite local divisor-class group.

Away from the unique fixed point $q_{\mathrm{Co}}$ is étale. Thus, in codimension one and then reflexively across that point,
$$q_{\mathrm{Co},b}^*(K_{Z_b}+\varepsilon\overline W_b)=K_{X_b^\sharp}+\varepsilon R_b=\varepsilon R_b.$$
The right side is ample because $R_b=\pi_b^*\mathcal O_Y(2,2)$ and $\pi_b$ is finite. Finite pullback therefore gives relative ampleness. Off the fixed point the pair is klt for sufficiently small $\varepsilon$; at that point the same $A_1$ chart and finite-cover calculation written out in `prop:coble-nodal-ksba-specialization` proves log canonicity (and klt for the stated small coefficient). The invariant direct-summand formulae in that proposition give flat relative reflexive log pluricanonical sheaves commuting with base change. Consequently $(\mathcal Z,\varepsilon\overline{\mathcal W})\to B$ is an object of the relevant KSBA family functor and yields a classifying map to $\overline\Delta$.

Since $B$ is normal and this map is dominant on the classical dense locus, it lifts to the normalization $Y_{\mathrm{con}}$. Dominance is checked by `prop:one-node-period-image`(2): its period image contains a nonempty open of a period component, its period fibres are the two-dimensional gauge orbits, and the actual polarized pair/period identifications on the dense locus are those of `prop:coble-polarized-actual-period-loci` and `cor:coble-degree-two-ksba-normalization`. Call the resulting map
$$\Phi:B\longrightarrow U\subset Y_{\mathrm{con}},$$
after shrinking $U$ to the actual contracted-pair open. Chevalley now produces $V\subset\Phi(B)$ as in Lemma 1.1.

This is only a forward construction. `prob:cover-singular-equivalence`, and current issue #666 clauses 2--6, still ask for canonical covers and simultaneous resolutions starting from a bare contracted pair, essential images and fibres, gerbes, automorphisms and the broader ADE locus. None of those inverse assertions is used or proved here.

## 3. The repaired generic-fibre conclusion

Combining §§1--2 gives the following precise statement.

**Theorem 3.1.** After replacing the initial dense open in $Y_{\mathrm{con}}$ by a nonempty dense open $V$ contained in $\Phi(B)$, and only then choosing the normalized local curve $C$ through the prescribed boundary point, there is a finite extension $K'/\mathbf C(C)$ such that the one-node Horikawa family pulls back to $\operatorname{Spec}K'$. After shrinking the normalization $C'$ in $K'$, this spreads to a genuine punctured family in $\mathfrak R_2^{\mathrm{node}}$ over $C'^\circ$. It includes:

1. the actual smooth resolved K3 cover and its singular contraction;
2. regular commuting $\iota_{\mathrm{Co}}$ and $\iota_{\mathrm{dP}}$;
3. the degree-four class $H$, the descended degree-two polarization and the relative contraction;
4. the actual exceptional $(-2)$-divisor fixed pointwise by $\iota_{\mathrm{Co}}$ and preserved by $\iota_{\mathrm{dP}}$;
5. the pulled-back integral local systems, with flat $H$ and exceptional class and equivariant parallel transport; and
6. the forward contracted stable pair and its base-change-compatible family data.

The map on the contracted coarse locus is the originally selected $C\to Y_{\mathrm{con}}$ pulled back to $C'^\circ$. Further stable reduction can therefore be applied to an actual family, rather than to a hypothetical object obtained from dominance.

This discharges the generic-fibre objection in `checks/7-lifting-gap.md` **only after the reordering**. It does not validate the old sentence “the parameter family dominates $U$; in particular its fibre over the generic point of the already selected curve is nonempty after finite extension.”

## 4. Exact obstruction to the additional $\alpha_{10}$ assertion

The retracted candidate asserts simultaneously that its $\mathcal E^*$ is the actual fixed exceptional root on every one-node Horikawa fibre, that its class is the cusp-diagram root $\alpha_{10}$, and that $I_{\mathrm{Co}}\alpha_{10}=\alpha_{10}$. These statements do not follow from the family above; the current coordinate theorems give a direct obstruction.

### 4.1 Two different copies of the root diagram

Use `thm:theta-co-coordinates` and `thm:diagram-roots-coordinates`. In $L_{K3}=U^3\oplus E_8^2$, the Heegner exceptional class is
$$\alpha_{\mathrm{ex}}=e_0-e_1,$$
often denoted $\delta$ in the writing. (This $(-2)$-class is not the primitive **isotropic** cusp vector also denoted $\delta$ in the retracted candidate.) The central root of the cusp-two 19-root diagram, numbered $\alpha_{10}$ in AEGS Figure 5, is the vector called $w_9$ in the current dictionary:
$$\alpha_{10}=w_9=e_3-e_2\in W=U_2\oplus E_{8,1}\oplus E_{8,2}.$$
There is a second copy $W'=U_3\oplus E_{8,1}\oplus E_{8,2}$, with corresponding central vector
$$w'_9=e_5-e_4.$$
The polarization satisfies $H\cdot\alpha_{\mathrm{ex}}=H\cdot w_9=0$, and both $\alpha_{\mathrm{ex}}$ and $w_9$ have square $-2$, but they are different vectors and occupy different label positions.

The covering involution is $I_{\mathrm{Co}}=-\theta_{\mathrm{Co}}$. The explicit signed-permutation matrix in `thm:theta-co-coordinates` gives
$$\theta_{\mathrm{Co}}(w_9)=-e_5+e_4=-w'_9,
\qquad I_{\mathrm{Co}}(w_9)=w'_9,$$
and similarly $I_{\mathrm{Co}}(w'_9)=w_9$, whereas
$$\theta_{\mathrm{Co}}(\alpha_{\mathrm{ex}})=-\alpha_{\mathrm{ex}},
\qquad I_{\mathrm{Co}}(\alpha_{\mathrm{ex}})=\alpha_{\mathrm{ex}}.$$
Thus neither choice of lift $w_9$ or $w'_9$ is $I_{\mathrm{Co}}$-fixed. Their sum and difference are fixed or anti-fixed respectively, but
$$(w_9\pm w'_9)^2=-4,$$
because $w_9\cdot w'_9=0$, so neither symmetrization is a $(-2)$-root.

The phrase “$I_{\mathrm{Co}}$ fixes the node $w_9$” in `thm:diagram-roots-coordinates`(4) means that it sends the central **node label** of the diagram in $W$ to the central node label of the isomorphic diagram in $W'$. The computation transcript `computations/reports/coble_a13-diagram-roots-run.txt`, section 6, constructs $W'$ with new $U_3$ coordinates and then prints `w_9 -> w_9`; it is not the vector equality $I_{\mathrm{Co}}(e_3-e_2)=e_3-e_2$.

### 4.2 Why no label-preserving re-marking fixes this

On a one-node Horikawa fibre, `prop:tuple-of-the-construction` and its proof identify the full divisorial fixed locus of $\iota_{\mathrm{Co}}$ as the unique exceptional curve $D$, whose class is $\alpha_{\mathrm{ex}}$. Hence a relative divisor that is fixed **pointwise** by $\iota_{\mathrm{Co}}$ on every such fibre and is a smooth rational $(-2)$-curve must be $D$, with class $\alpha_{\mathrm{ex}}$. An equivariant isomorphism of Horikawa tuples preserves this fixed divisor and intertwines $I_{\mathrm{Co}}$. It therefore cannot turn either $w_9$ or $w'_9$ into that same fixed-root datum; in particular it cannot make the non-invariant vector $w_9$ satisfy $I_{\mathrm{Co}}w_9=w_9$.

`def:geometric-monodromy` allows all isomorphisms of the tuples, but not arbitrary lattice re-markings. The four-label/component-preserving re-markings discussed there and in `thm:B25` preserve exactly this equivariant structure. The one-copy 19-root Gram computation in `research/669-marked-cusp245-arc/checks/d5_compute.py` never constructs the identification $W\simeq W'$ as an $I_{\mathrm{Co}}$-equivariant identification of integral local systems. Consequently it cannot prove the sentence $I_{\mathrm{Co}}\alpha_{10}=\alpha_{10}$ on the actual nearby family.

Accordingly, the reorder in Theorem 3.1 supplies the actual exceptional root $\alpha_{\mathrm{ex}}$, but it does not supply an actual fixed exceptional cycle whose class is the prescribed $\alpha_{10}=w_9$. To obtain that stronger assertion one must either:

* provide a different genuine family with the prescribed geometric root and compatible markings, together with the missing $W/W'$ and cusp-limit dictionary; or
* correct the affected statement and every downstream use to the root actually carried by the Horikawa family, and reprove its cusp-245 compatibility.

The second option is a correction, not a way to declare the original $\alpha_{10}$ obligation discharged.

## 5. Source audit and exact scope

The following statements were read at revision `637d550c`:

* `def:resolved-coble-cover-tuple`: starts with a genuine object of $\mathcal K_2$ and retains $q,c,\iota_{\mathrm{Co}},j$ and $h_S$. The forward pullback in §2 satisfies this object type; the definition does not assert that every contracted pair determines one.
* `def:geometric-monodromy`: defines $\mathfrak R_2^{\mathrm{node}}$ using the actual one-node Horikawa tuples and their integral local system. It does not license arbitrary root re-marking.
* `prop:one-node-family`: supplies the total families, both total-space involutions, $H$ and the flat exceptional divisor. These are the inputs used in Theorem 3.1.
* `prop:tuple-of-the-construction`: proves the fixed-locus and label calculations. Its unique one-node fixed exceptional curve is the geometric input used in §4.2.
* `prop:one-node-period-image`: its conclusions are period fibres, an image **containing** an open, and Picard-generality. It is not pointwise surjectivity onto the whole arithmetic interior. Here Chevalley plus postselection of $C$ is what turns the image statement into a lift.
* `prop:coble-nodal-ksba-specialization`: states the pair at a Picard-general point; its proof constructs a pencil and verifies stability and reflexive base change. Section 2.2 repeats the construction on the universal one-node base, but does not generalize the proposition to an unproved pointwise inverse for every contracted pair.
* `prop:coble-quarter-singularity`: gives the fibrewise quarter singularity and resolution/contraction, not an equivalence of stacks.
* `prob:cover-singular-equivalence` and public issue #666: the inverse comparison, exact images/fibres, gerbes and ADE scope remain open. They are not needed for the forward pullback from a genuine Horikawa point, but they prevent an assertion for an arbitrary point of the bare contracted target.
* `prop:ksba-period-extension-normalized-closure`: gives a period-map extension, not a universal family or generic-fibre lift.
* `prop:coble-type-ii-root-does-not-determine-pair`: its printed dominance-to-generic-fibre sentence has the same defect as the retracted candidate. Lemma 1.1 gives the required repair only when the curve is selected after $V$.
* `thm:theta-co-coordinates` and `thm:diagram-roots-coordinates`: provide the exact $\Theta$, the two copies $W,W'$, and $w_9=e_3-e_2$. Section 4 is new: it distinguishes a fixed node name from a fixed vector and draws the consequence for the claimed actual root cycle.
* `def:coble-marked-root` and `def:coble-additional-root-marking`: distinguish the transported Heegner node class from additional root data in the Coble local system. A geometric additional-root assignment is not supplied merely by transporting $D$.

The public bodies of issues #669 and #666 were also read. Issue #669 requires the complete affine-to-stable theorem; issue #666 expressly requires the unresolved object comparison. Nothing here closes either issue.

## 6. Residual obligations

1. Choose/contact-normalize an actual branch with the prescribed displayed $N$; the finite extension in Theorem 3.1 can change its logarithm.
2. Resolve the exact $\alpha_{10}$/two-copy root-dictionary obstruction, or correct the statement and its uses; transporting $D$ alone is insufficient.
3. For an assertion beginning with an **arbitrary** bare contracted pair, prove the relevant part of #666; membership in the previously selected image $V$ is indispensable.
4. Supply the modified central model and compute all central fixed loci, branch components and conductors. The generic lift proves none of these.
5. The Type II/III realization and exhaustion and the rest of direct #669 remain untouched.

The next permitted use of this note is therefore: **after independently establishing the required contact-order and root-marking data, use Theorem 3.1 to replace the invalid dominance-only lifting step.** It is not an independent renewal of the retracted arc.
