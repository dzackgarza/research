Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Work unit `research-665-presented-universal-family`: the universal direct family over the presented locus

Native run `dfdf1a10`, paused and blocked at `audit-contribution` (owner): this agent holds
no tool that starts an independent non-author reviewer, and self-alignment is not
accepted. The six earlier runs are completed and were not advanced.

### What `thm:presented-universal-family` proves

Over $V^\circ=\coprod_{i=1}^{4}V^\circ_i$, the disjoint union of the four cones over the
one-node loci at the four $\tau$-fixed points $p_i$:

1. **Universal branch divisor.** The evaluation section $f^{\mathrm{univ}}(y,s)=s(y)$ of
   $L^2\boxtimes\OO_{V^\circ}$ is $\tau$-invariant; its zero locus $\mathcal B$ is a
   relative effective Cartier divisor, flat over $V^\circ$, with fibre over $s\in V^\circ_i$
   the branch curve of $s$ — smooth off $p_i$, ordinary node there.
2. **Doubling locus, resolution, contraction.** $\Sigma=\coprod_i(\{p_i\}\times V^\circ_i)$
   is a smooth closed subvariety of codimension two, the constant-corner section of the
   relative family $Y\times V^\circ\to V^\circ$, with ideal generated locally by the two
   coordinates of $Y$ at $p_i$; $\Sigma\to V^\circ$ is an isomorphism. The section
   $f^{\mathrm{univ}}$ vanishes to order exactly two along it. Blowing up along $\Sigma$
   and taking the strict transform $\widetilde{\mathcal B}=\sigma^*\mathcal B-2\mathcal E$,
   the double cover $\widehat{\mathcal X}\to\widetilde{Y\times V^\circ}$ is smooth and
   proper with K3 fibres: trivial canonical class by adjunction, and $h^1(\OO)=0$ because
   $\pi_*\OO=\OO\oplus\mathcal N'$ with $\mathcal N'^{\otimes2}=\OO(-\widetilde{\mathcal B})=\OO(2K_{\widetilde Y})$,
   so $\mathcal N'=K_{\widetilde Y}$ and $H^1(\OO)\oplus H^1(K_{\widetilde Y})=0$ by
   rationality and Serre duality. The pushforward algebra
   $g_*\OO=\OO\oplus L^{-1}$ for $g=\sigma\circ\pi$ gives the global Stein factorisation
   $\widehat{\mathcal X}\to\mathcal X\to Y\times V^\circ$, whose first map $c$ is the
   contraction, with $c_*\OO=\OO_{\mathcal X}$ and positive-dimensional fibres exactly the
   curves $E_s$ (the minimal-resolution curves of the nodes). $E=\pi^{-1}(\mathcal E)$ is a
   conic bundle over $V^\circ$, nonempty over every parameter, each fibre a smooth rational
   curve of self-intersection $-2$.
3. **Involutions and divisors.** $\iota_{\mathrm{dP}}$ (deck) and $\iota_\Co$ (lift of
   $\tau$) commute and both act by $-1$ on the relative two-form; $\pi^{-1}(\widetilde{\mathcal B})=2R$
   with the reduced ramification divisor $R=\Fix(\iota_{\mathrm{dP}})$ mapping isomorphically
   to $\widetilde{\mathcal B}$, smooth proper flat of relative genus $8$ and $R^2=14$;
   $\Fix(\iota_\Co)=E$; $R\cdot E=2$.
4. **Polarization.** $h:=g^*[\OO_Y(1,1)]$ and $h_{\mathcal X}:=q^*[\OO_Y(1,1)]$, so
   $h=c^*h_{\mathcal X}$ identically because $q\circ c=g$, and $h_{\mathcal X}$ is relatively
   ample because $q$ is finite. Numerically $h^2=4$, $\alpha^2=-2$, $h\cdot\alpha=0$,
   $A=2h-\alpha=R=\pi^*(-K_{\widetilde Y})$ relatively ample.
5. **Base change over an arbitrary base** $T\to V^\circ$, by direct computation rather than
   a flat Stein-base-change lemma. $\Sigma$ is a relative regular immersion with ideal
   generated locally by the two coordinates at $p_i$, so $\Sigma_T$ is again one and
   $\widetilde W_T$ is the Proj of the pulled-back Rees algebra. Then $\sigma_{T*}\OO=\OO_{W_T}$:
   on each piece the centre is the pullback of $p_i\in Y$, so $\widetilde W$ restricts to
   $(\Bl_{p_i}Y)\times V^\circ_i$ and $\sigma$ to $\beta\times\id$ with $\beta$ proper
   birational onto the normal surface $Y$, so $\beta_*\OO=\OO_Y$ by Zariski. $\beta$ is not
   flat, and no flatness of it is used: the flat morphism in the cartesian square is the
   projection $\pi:Y\times T\to Y$, and with $\beta$ proper, hence quasi-compact and
   quasi-separated, flat base change (Stacks 02KH) along $\pi$ gives
   $\pi^*\beta_*\OO=\beta_{T*}\OO=\OO_{Y\times T}$. Next,
   $0\to\OO\to\OO(\mathcal E_T)\to\OO_{\mathcal E_T}(\mathcal E_T)\to0$ with
   $\OO_{\mathcal E_T}(\mathcal E_T)=\OO_{\PP^1}(-1)$ on the relative $\PP^1$, whose direct
   image and first direct image vanish fibrewise, gives $\sigma_{T*}\OO(\mathcal E_T)=\OO_{W_T}$.
   Finite-flat base change for the double cover identifies its odd summand as
   $\sigma_T^*L_T^{-1}(\mathcal E_T)$ — the identification $\mathcal N'=\sigma^*L^{-1}(\mathcal E)$
   is made once over the smooth base, where the two line bundles have the same square
   $\OO(-\widetilde{\mathcal B})=\sigma^*L^{-2}(2\mathcal E)$ and agree off the codimension-two
   $\Sigma$ — so the projection formula gives $g_{T*}\OO=\OO_{W_T}\oplus L_T^{-1}$. The
   multiplication is compared as a section of $L_T^2$ agreeing with $f^{\mathrm{univ}}$ on
   $U_T=W_T\setminus\Sigma_T$; the agreement propagates because, locally around $\Sigma_T$ on a
   chart with coordinates $x,y$ at $p_i$, the complement is $D(x)\cup D(y)$ and $x,y$ are
   nonzerodivisors (regular sequence), so each $A\to A_x$ is injective. Hence the
   pulled-back relative spectrum is the Stein factorisation of $g_T$ over an arbitrary $T$,
   with no flatness, reducedness or normality assumed and no reflexive-sheaf comparison over
   $T$. The pullback $R_T$ is the constructed divisor, not asserted reduced as an absolute
   scheme when $T$ is nonreduced.
6. **Equivariance** for $\widetilde G=G\times\GG_m$: $g$ permutes the four pieces,
   $g(V^\circ_i)=V^\circ_{g(i)}$, and the eigensheaf assignment $s\mapsto t^{-1}(g^{-1})^*s$
   is an algebra isomorphism onto the cover of $t^2(g\cdot f)$, composing on the nose. Where
   a statement singles out one fixed point it belongs to the stabilizer of that point; the
   full centralizer only permutes the pieces.

### What it does not prove

The Isom sheaves of the family; representability of the induced morphism to
$[V^\circ/\widetilde G]$ beyond the action-groupoid description; the descent of $h$ to the
Coble quotient $S=\widehat{\mathcal X}/\langle\iota_\Co\rangle$ — invariance of the
numerical class is necessary but not sufficient, a linearization with trivial stabilizer
action is needed, so neither $h_S$ nor $h_S^2=2$ is asserted; flatness and projectivity of
$S\to V^\circ$; the comparison with the moduli of all double covers of $Y\times S$ carrying
a $\tau$-lift; descent to $\mathcal C_2$ or $\mathcal K_2$ over an arbitrary base; and the
2-fibres of the enriched forgetful maps. These are recorded in `prob:B21` and
`rmk:direct-coverage-scope`, and the affected-status rows in `writing/open-questions.md` and
the report say the same.

### Checks

`docs_check --source`: 45 findings, all pre-existing, none on a touched page. One-page
render through the isolated `docs-lint` path: `Output created`, no Pandoc diagnostic. Both
transcripts are in `computations/reports/665-universal-family-checks-run.txt`.

### Still open in research#665

1. The intrinsic essential image and the 2-fibres of the enriched forgetful maps over
   arbitrary bases, with descent of $j$ and $c$, and the essential image as a substack of
   $\mathcal K_2^{\mathrm{an}}$.
2. Full source and target automorphism groups and their sheaves, and whether
   $\operatorname{Aut}(Y)=\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$,
   i.e. whether $T(Y)$ is a singleton.
3. The descent of the polarization to the Coble quotient, and the quotient family.
4. The larger fppf comparison with all double covers of $Y\times S$ admitting a $\tau$-lift:
   local transitions, cocycles, effective descent.
5. The excluded-wall replacement construction.

The historical complete-centralizer and full-period formulations remain refuted; that
refutation discharges none of these. Independent acceptance is a fresh review; nothing here
certifies it and the issue is not closed.
