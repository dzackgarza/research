# Checked statement: invariant quotient and exact remaining zero-degree input

## Scope

This statement concerns only the whole-component/zero-degree Type II part of `qst:coble-resolved-contracted-ksba-comparison`. It does not assert a quarter-singularity/Du Val result, a wholly Type III result, a fibre of either normalized graph projection, or the original unpolarized comparison.

Use the accepted objects and notation of `thm:coble-two-pair-arcwise-models`, `thm:coble-weighted-model-over-graph`, and `prop:coble-normalized-graph-fibre-criterion`, and the stable-family/log-section hypotheses restated in `research/669-central-dlt/checks/stable_proj.md`, §§0–1. Thus $\bar f:(\bar{\mathcal X},\Delta)\to\operatorname{Spec}A$ is the supplied flat projective stable surface family over the complex trait, $\Delta=\epsilon(\mathcal R+\kappa\mathcal E)$, $G\simeq\mathbf Z/2$ acts over $A$ preserving both labels, and the prescribed log-section algebra $\mathscr R$ is finitely generated, finite free graded piece by graded piece, and compatible with the corresponding base changes. Put

$$\bar{\mathcal V}^{\rm inv}=\operatorname{Proj}_A(\mathscr R^G).$$

The two coefficient-specific models in the #650 question are those of the accepted common log-resolution theorem, not an alternative moduli problem introduced here.

## 1. What the checked inputs prove unconditionally

**Proposition 1.1.** The invariant quotient is flat and projective over $A$, with finitely generated invariant section algebra, and has the corresponding base-change compatibility. Its generic fibre is the prescribed geometric quotient and its special fibre is the actual central geometric quotient $X_0/G$. The fixed-root log class descends to a relatively $\mathbf Q$-ample class. The specialized effective one-cycle has fixed-root degree $2(1-\kappa)>0$, and its image in the special quotient is a nonzero effective one-cycle.

**Proof.** The Reynolds projector splits each $\mathscr R_m$ as $\mathscr R_m^G\oplus\ker\rho_m$. Over the DVR each invariant piece is therefore finite free. Noether's finite-group theorem gives finite generation of $\mathscr R^G$, and taking invariants commutes with the corresponding tensor base changes by the same splitting. The GIT identification on a common $G$-linearized Veronese identifies both fibres with the geometric quotient. A positive power of the log polarization descends to an ample line bundle on each fibre; finite surjective pullback detects ampleness. The degree identity in the stable-cover model is $B_\kappa\cdot E=2(1-\kappa)$, which is positive when $0<\kappa<1$. A finite map cannot send a one-dimensional irreducible component to a point, so the pushforward cycle is nonzero. This proves dimension and effectivity only, not genus, purity, irreducibility, or identification of the cycle's components. $\square$

The generic branch identity is the exact substitution

$$K_X+\epsilon(\mathcal R+\kappa\mathcal E)
 =q^*\!\left(K_V+\epsilon\mathcal W+\frac{1+\kappa\epsilon}{2}\mathcal C\right),\tag{1}$$

using $q^*W=R$, $q^*C=2E$, and $K_X=q^*(K_V+C/2)$ on the generic fibre. Formula (1) is not asserted to specialize without a central ramification/conductor calculation.

The base-change statement above is confined to the characteristic-zero bases used by the supplied stable-family hypotheses. In particular, the order-two Reynolds argument supplies no characteristic-two assertion.

## 2. The strongest normalized statement available, with its hypotheses explicit

**Proposition 2.1.** Fix $b\in\{\eta,0\}$, let $q_b:X_b\to V_b=X_b/G$, and assume additionally that:

1. $V_b$ is demi-normal;
2. the descended relatively $\mathbf Q$-ample class is represented by $K_{V_b}+\Gamma_b$ for an effective $\mathbf Q$-divisor $\Gamma_b$ supported away from the conductor; and
3. all branch primes are included in the exact log-crepant identity
   $$q_b^*(K_{V_b}+\Gamma_b)=K_{X_b}+\Delta_b.\tag{2}$$

Then $(V_b,\Gamma_b)$ is slc with ample log canonical divisor. On normalizations and conductors the required identity is

$$K_{X_b^\nu}+C_{X_b}+\Delta_b^\nu
 =\widetilde q_b^{\,*}\bigl(K_{V_b^\nu}+C_{V_b}+\Gamma_b^\nu\bigr).\tag{3}$$

Every new ramification prime, every old prime with a changed coefficient, and the full normalized conductor/different enter (2)–(3) as actually computed; no reducedness of the schematic flat-limit branch is assumed.

**Proof.** Hypothesis (2) is exactly the condition in Kollár, *Semi Log Canonical Pairs*, Definition–Lemma 12, including effectivity and exclusion of conductor support. Formula (3) is obtained by normalization and adjunction. On each normalized component the finite-cover discrepancy comparison, Kollár Proposition 99 and Corollary 100 in characteristic zero, applies to normal varieties and transfers log canonicity from the upstairs normalized cover to the downstairs normalized quotient pair. Proposition 14 gives invariance of the different under the gluing involution because $K_{V_b}+\Gamma_b$ is $\mathbf Q$-Cartier; Theorem 54 then gives the slc equivalence. The descended log class is ample by finite descent, as in Proposition 1.1. $\square$

Proposition 2.1 is conditional. The present fine one-node construction supplies regular generic involutions, polarization, effective fixed-root specialization, and Proposition 1.1, but not the hypotheses in this proposition at the actual zero-degree Type II end. It therefore does not yet provide an actual normalized conductor pushout, normalized marked components, or their gluing involutions there.

## 3. The unchanged marked-family obstruction

Ascher–Bejleri–Inchiostro–Patakfalvi, *Wall crossing for moduli of stable log pairs*, Definition 2.7 requires every component of a nonempty marked support to dominate an irreducible base component; Definitions 2.11 and 2.12 impose this separately on every label and then impose stability and the relative $\mathbf Q$-Cartier condition. Definition 2.2 independently gives the demi-normal/effective-boundary slc definition used above.

Consequently, if (2) forces a central branch prime $F_0$ outside the central supports of both old generic labeled closures, the raw quotient together with the unchanged generic labels is not an ABIP marked stable family. A new total marked prime covering that support would dominate the trait and hence would appear on the generic fibre, contrary to the prescribed generic pair. The raw quotient may nevertheless satisfy Proposition 2.1 after its complete effective boundary is supplied. These are different assertions.

The currently unchecked zero-degree inputs are therefore exactly:

1. demi-normality of the actual central quotient, meaning its $S_2$ property and ordinary nodal singularities in codimension one;
2. the complete central fixed/ramification locus, including every newly acquired prime and its coefficient, and the full schematic old-branch specialization, reduced or nonreduced as it occurs;
3. the normalization on every retained component, all conductor preimages and differents, and the gluing involution(s);
4. the actual normalized marked components and ABIP relative Mumford/Cartier conditions giving the two marked stable reductions;
5. the two coefficient-specific relative log canonical contractions of those normalized data and their identifications with the actual reductions in `thm:cobble-two-pair-arcwise-models`.

## 4. Why neither normalized graph projection follows

`prop:coble-normalized-graph-fibre-criterion` says that $\pi_e$ is an isomorphism exactly when it has finite fibres, equivalently when the other weighted reduction is constant on every fibre of $\phi_e$. A nonfinite projection requires an integral curve $L$ in the common weighted model contracted by $\phi_e$ but not by $\phi_{1-e}$; contraction by both is inconclusive. The accepted fixed-modulus statement applies only to a resolved-constant family in the retained-conductor Type II stratum, and the reduced-gluing theorem applies only after normalized polarized components and reduced gluing data are fixed. Neither supplies items (1)–(5) above.

Thus a fixed elliptic modulus, a precontraction central pair, or a common log-volume defect does not decide either graph fibre in the zero-degree case. On the checked present inputs, both projections remain undetermined in this case: no finite-fibre conclusion and no positive-dimensional fibre witness has been established. Likewise, Proposition 1.1 is not repackaged as the requested normalized pushout.

## 5. Exact disposition

The strongest conclusion justified by the checked inputs is Proposition 1.1, together with the conditional normalized Proposition 2.1 and the marked-support dichotomy in §3. The requested zero-degree result requires the five geometric inputs listed there. The full #650 question, wholly Type III comparison, reducible/nonnormal comparison, other graph fibres, and unpolarized target all remain open; this statement narrows none of them.
