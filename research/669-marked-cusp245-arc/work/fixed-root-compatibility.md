# Fixed-root compatibility at cusp 245: exact certificate and specialization theorem

## What is proved

This note does four things, with their scopes kept separate.

1. It gives an explicit isometric transport of the prescribed cusp-2 root and null vector into the **actual reflected one-node K3 marking**. The cusp root goes to the class of the actual pointwise-fixed exceptional curve, not to $w_9=e_3-e_2$.
2. It constructs the corresponding full-K3 integral skew logarithm $N$, proves $N^2=0$, commutation with the actual covering involution, and $N\alpha=NH=0$, and exhibits a positive Type II nilpotent orbit. It also compares $\exp N$ and $\exp(N/2)$ on the discriminant group.
3. It proves the geometric fixed-curve statements on every actual one-node Horikawa fibre: uniqueness of the effective $H$-null $(-2)$-class, flatness of its class, $T\alpha=\alpha$, hence $N\alpha=0$, and commutation of the covering action with Gauss--Manin transport.
4. It assembles those data on an actual unramified punctured one-node family, using the fine marked family rather than a dominance lift, and then states exactly what follows for the effective specialization on the completed model. The unramified Kulikov theorem applies because the displayed monodromy is already unipotent. It does **not** by itself make the involutions regular on the central model; that further assertion is not smuggled into the conclusion.

The exact computational certificate is `fixed_root_certificate.py`; its output `fixed_root_certificate.out` ends with `TOTAL 40 PASS`. Run:

```bash
python3 -u fixed_root_certificate.py
```

## 1. The corrected cusp dictionary

Use the AEGS unimodular cusp model $C=U\perp E_8^2$ and its nineteen roots in the standard numbering: the chain $2-3-\cdots-18$, leaf $1$ at $4$, and leaf $19$ at $16$. Put

$$\lambda_{\rm cusp}=\alpha_1+\alpha_3+2\sum_{k=4}^{16}\alpha_k+\alpha_{17}+\alpha_{19},$$

and put

$$v=3\alpha_1+2\alpha_2+4\alpha_3+6\alpha_4+5\alpha_5+4\alpha_6+3\alpha_7+2\alpha_8+\alpha_9.$$

Direct integer pairing gives

$$v^2=0,\qquad (v,\alpha_{10})=1,\qquad \lambda_{\rm cusp}^2=0,\qquad
(\lambda_{\rm cusp},\alpha_{10})=0,$$

and $(\lambda_{\rm cusp},\alpha_i)$ is exactly $(0,1,0^7,0,0^7,1,0)$. In the clean coordinate model of `computations/reports/coble_cusp2-quotient-imprimitivity.py`, $v$ is the first isotropic basis vector of $U$, $v+\alpha_{10}$ is the second, and

$$\lambda_{\rm cusp}=2\bigl(v+(v+\alpha_{10})\bigr)+z,
\qquad z\in U^\perp,\quad z^2=-8.$$

More precisely, $z=(-y,y)$ in $E_8\perp E_8$, where

$$y=-4\gamma_1-5\gamma_2-7\gamma_3-10\gamma_4-8\gamma_5-6\gamma_6-4\gamma_7-2\gamma_8$$

in the displayed $E_8$ bases. Its odd coefficients show that the discriminant class of $z$ is nonzero.

Now take the actual standard K3 lattice

$$L=U_1\perp U_2\perp U_3\perp E_{8,1}\perp E_{8,2}$$

with basis $(e_0,\ldots,e_{21})$ as in `thm:theta-co-coordinates`. Define an isometric embedding $\Psi:C\to L$ as follows: on $U$, send $v\mapsto e_1$ and $v+\alpha_{10}\mapsto e_0$; on the first $E_8$, use $e_6,\ldots,e_{13}$; on the second, use $e_{14},\ldots,e_{21}$ without a sign change. The certificate checks $\Psi^TG_L\Psi=G_C$ on all coordinates. It gives

$$\boxed{\alpha:=\Psi(\alpha_{10})=e_0-e_1}$$

and

$$\begin{aligned}
\lambda:=\Psi(\lambda_{\rm cusp})
={}&2e_0+2e_1+\sum_{k=0}^7c_k(e_{6+k}-e_{14+k}),\\
(c_0,\ldots,c_7)={}&(-4,-5,-7,-10,-8,-6,-4,-2).
\end{aligned}$$

This $\Psi$ is an isometry of the actual cusp representation, not a diagram-label map. In particular it preserves the displayed $\ell$-coordinates.

The vector $\alpha$ is the actual reflected one-node exceptional class in `thm:reflected-pair-integral-gluing`. Independently, `thm:coble-cusp-admissibility(2),(4)` identifies Sterk's cusp-2 root 10 with the common lift $\pm(e-f)$ at the incident marked one-cusp. Those two uses of $\alpha$ are therefore compatible. We do **not** use $w_9$, and we do not identify the separate cusp-lattice operator $w_{\alpha_{10}}I_{\rm En}$ with the actual K3 covering involution.

Set

$$\eta=e_2-e_4,\qquad h=e_0+e_1,\qquad H=e_2+e_3+e_4+e_5.$$

Then

$$\alpha^2=-2,\quad H^2=4,\quad H.\alpha=0,\qquad
\eta^2=\lambda^2=\eta.\lambda=0,$$

and $\eta,\lambda$ lie in

$$T_{\rm Co}=\mathbb Zh\perp\Delta^-(U_2,U_3)\perp\Delta^-(E_{8,1},E_{8,2}).$$

They are orthogonal to $\alpha$ and $H$, independent, and primitive as a plane: odd entries survive in the $2\times2$ coordinate minors. The discriminant classes of the three nonzero primitive lines belong respectively to the $U(2)$ block, the $E_8(2)$ block, and their sum. These are the labels $2,5,4$, respectively, so the plane is the $\{2,4,5\}$ plane over cusp 245.

## 2. The full-K3 logarithm and its Hodge/discriminant checks

On all of $L$, define

$$\boxed{Nx=(x.\lambda)\eta-(x.\eta)\lambda.}$$

Let $I_{\rm Co}=-\theta_{\rm Co}$. Then $I_{\rm Co}(\alpha)=\alpha$, while $I_{\rm Co}$ acts as $-1$ on $T_{\rm Co}$, hence on $\eta,\lambda$. Direct expansion proves

$$N^2=0,\qquad N\in\mathfrak{so}(L),\qquad \operatorname{rank}N=2,\qquad
[N,I_{\rm Co}]=0,\qquad N\alpha=NH=0.$$

For example, commutation follows by splitting $L_{\mathbb Q}=S_{\mathbb Q}\perp T_{\mathbb Q}$: $N$ kills $S$ and maps into $T$, so both $NI_{\rm Co}$ and $I_{\rm Co}N$ kill $S$ and equal $-N$ on $T$.

There is also an explicit Type II nilpotent orbit. Put

$$\Omega=(e_3-e_5)+\frac12(e_2-e_4)-i(e_0+e_1).$$

Then $N\Omega=-4i\eta-2\lambda$ and

$$\Omega^2=0,\qquad \Omega.\bar\Omega=4,$$

while $\Omega(z)=\exp(zN)\Omega=\Omega+zN\Omega$ satisfies

$$\Omega(z)^2=0,\qquad
\Omega(z).\overline{\Omega(z)}=4+32\,\operatorname{Im}z.$$

For $\operatorname{Im}z>0$ this is a positive Type II nilpotent orbit; in particular $N$ satisfies the required filtration shift on it and on any actual variation realizing this normal monodromy.

For the normal-generator comparison, write $T_{\rm Co}=B(2)$ with $B$ unimodular. On dual vectors, $x.(2\lambda)$ and $x.(2\eta)$ are integral, so $N(T_{\rm Co}^\vee)\subset T_{\rm Co}$ and $\exp N$ is trivial on $A_{T_{\rm Co}}=T_{\rm Co}^\vee/T_{\rm Co}$. The real path $s\mapsto\exp(sN)$ also proves preservation of the period component. Thus $\exp N$ belongs to the discriminant-kernel positive subgroup.

By contrast, for $f'=e_3-e_5$, the correction of $\exp(N/2)$ on $f'/2$ is $-\lambda/2$. Under $A_{T_{\rm Co}}\simeq B/2B$ this is $-\lambda\pmod{2B}$: its odd $E_8$ coefficients give a nonzero $E_8(2)$-class. Hence $\exp(N/2)$ moves a $U(2)$ discriminant class into a class with nonzero $E_8(2)$-component and is outside the block-preserving group defining $R_{\rm gent}$. The permitted primitive normal generator in this direction is $\exp N$, not $\exp(N/2)$; unit normal contact is what identifies it with an arc.

## 3. What the actual smooth one-node family forces

Let $\widehat{\mathcal X}\to B$ be `prop:one-node-family`. On each fibre let $D_b$ be its actual exceptional curve, and let $\iota_{\rm Co}$ be the regular covering involution. Then:

* $D_b$ is pointwise fixed by $\iota_{\rm Co}$, and it is the **full divisorial fixed locus** at one node;
* $D_b^2=-2$ and $H_b.D_b=0$;
* both $[D_b]$ and $H_b$ are Gauss--Manin-flat, and parallel transport intertwines both regular involutions;
* `thm:effective-roots-are-the-h-positive-ones` proves $D_b$ is the unique effective $(-2)$-class orthogonal to $H_b$, on the whole Picard group, not merely in $S_{\rm Co}$.

Consequently any compatible marking on this actual family must send $[D_b]$ to the cusp root, and the only candidate is the exceptional $\alpha$ above. Moreover, if $T=\exp N$ is unipotent monodromy, flatness gives $T[D_b]=[D_b]$. Since $N$ is the finite polynomial $\log T$ in $T-I$, this implies $N[D_b]=0$. The regular involution commutes with Gauss--Manin transport, hence with $T$ and $N$. These are geometric facts, not assertions of centrality inferred from a lattice label.

The actual reflected marking in Section 1 carries out exactly this identification. Thus there is no remaining smooth-fibre root obstruction: the old $w_9$ contradiction was an obstruction to the wrong dictionary, not to this assignment.

## 4. Actual realization on an unramified punctured family

Let $O\subset D(T_{\rm Co})$ be the exact fine marked one-node locus of Theorems B24--B25. Its geometric fibres are resolved one-node Horikawa covers, with both regular involutions, the degree-four class, and the pointwise-fixed effective curve of class $\alpha$. The fine marked family is defined over $O$; full K3 markings remove inertia. This is a genuine family theorem, unlike an inference from a bare coarse-period point.

For the curve-selection step, use a **nonempty Zariski-open** $V_0$ contained in the exact image $O/\Gamma_{\rm lab}$, as supplied by `prop:one-node-period-image(2)`, rather than treating the analytic dense open $O/\Gamma_{\rm lab}$ itself as a Zariski-open. In an algebraic semitoroidal compactification of the arithmetic period quotient, choose a very general point $p$ of the prescribed open 245 Type II stratum, regular on the compactification and with the residual quotient a local analytic isomorphism of coarse spaces.

### The precise normal coordinate and its translation

The normalization of the logarithm must be checked on a specific coordinate, not inferred from nonvanishing of $N$ or from exclusion of $N/2$ alone. Use the Type II disk-bundle construction of AE23 Proposition 4.13 and Definition 4.14 at the displayed isotropic plane, for the group
$$G=\Gamma_{\rm lab}=\Gamma^\theta_{\rm Co}=R_{\rm gent}\cap O^+(T_{\rm Co}),$$
the equality being `thm:gamma-co-2-comparison` and B25. The punctured disk bundle is obtained from the upper-half-plane bundle by quotienting fibre translations by the **central integral** subgroup of the unipotent radical. Its unit coordinate circle represents the positive central translation. After choosing the orientation of Section 2, that translation in our one-vector direction is $\exp N$. It is not the identity, $\exp(mN)$ with $m\ge2$, or $\exp(N/2)$: Section 2 proves that $\exp N$ itself belongs to the discriminant-kernel positive subgroup, whereas $\exp(N/2)$ does not even belong to $R_{\rm gent}$. For completeness, discreteness of the arithmetic subgroup in this one-parameter real direction reduces a possible smaller positive generator to $\exp(N/k)$ for an integer $k\ge2$. Integrality of $\exp(N/k)=1+N/k$ on $f'$ requires $(2/k)\lambda\in T_{\rm Co}$, which the odd entries of $\lambda$ rule out for $k>2$; the remaining $k=2$ is exactly the case excluded by the discriminant calculation. There is therefore no smaller or nonidentity alternative generator: the positive generator of the restricted central translation here is exactly $\exp N$. The multiples $\exp(mN)$, $m\ge2$, correspond to powers $q^m$, not to $q$.

Let $q$ be the corresponding fibre-disk coordinate, not an arbitrary equation of the boundary. In the disk-bundle enlargement, the added zero section $q=0$ is precisely the Type II boundary divisor. In Construction 5.10 the only further step is the residual Levi quotient. At the very general point $p$ chosen above, this quotient is a local analytic isomorphism on underlying coarse spaces. Hence $q$ descends to a reduced local equation of the same Type II discriminant near $p$; its extension has neither an extra power from a residual isotropy group nor a second boundary component to account for. Residual isotropy acting trivially on the coarse period point is part of the orbifold local system, but it cannot replace or rescale the winding of the explicit $q$-loop.

Apply the tangent-controlled algebraic-branch lemma **to this $q$**. It gives an integral algebraic curve $C$ through $p$, regular at $p$, with generic point in $V_0$, and
$$\operatorname{ord}_p(q|_C)=1.$$
Indeed, choose the tangent outside both $dq_p=0$ and the tangent cone of the complement of $V_0$. Locally on $C$ one may therefore put $q=t$ after a holomorphic change of parameter. The positive unit $t$-loop has unit winding in this same disk coordinate, so its deck transformation is the positive central translation identified in the preceding paragraph. Consequently
$$\log T_C=\boxed{N},$$
not $mN$ for an undetermined $m\ge2$, not $N/2$, and not zero. This is also the monodromy of the orbifold integral local system obtained in Section 2; no appeal to an ordinary local system on a nonfree coarse quotient is being made. Delete the finitely many non-$V_0$ points from the resulting punctured local branch $\Delta^*$.

Lift the period map to the universal cover $\widetilde\Delta\to\Delta^*$. By definition of $V_0$, the lift lands in $O$. Pull back the fine actual one-node family over $O$. The endpoint deck equivalence is precisely the monodromy of the arithmetic integral system, so the unmarked family and its full integral K3 local system descend to $\Delta^*$. No function-field extension and no ramified reparametrization has occurred. A full marking chosen on the universal cover therefore gives one global marking $m$ on the whole marked local system, with $m$ and $N$ understood in the standard based-fibre/universal-cover sense, not as a false assertion of a single-valued trivialization on the puncture.

This one object now has, simultaneously:

* actual smooth resolved one-node K3 covers and both regular involutions;
* the flat degree-four class $H$ and flat pointwise-fixed effective curve $\mathcal E^*$;
* $m[\mathcal E^*]=\alpha$, with the common cusp-lift interpretation of Section 1;
* the exact normal logarithm $N$ of Section 2, integral and skew with $N^2=0$ and the Hodge shift;
* $[N,I_{\rm Co}]=0$, $N\alpha=0$, and $H.\alpha=0$ by both the explicit calculation and Gauss--Manin flatness.

On the full lattice, one can also see why there is no hidden term on $S_{\rm Co}$. Flatness gives $NH=0$. Skewness puts $\operatorname{im}(N|_S)$ in $H^\perp$, and $N^2=0$ makes that image totally isotropic. Since $H^2>0$, $H^\perp\cap S_{\rm Co}$ is negative definite, so $N|_S=0$. Commutation with $I_{\rm Co}$ preserves its rational eigenspaces; hence the full operator really is $0_S\oplus N_T$, not merely an operator assumed to vanish on the algebraic classes.

## 5. Effective specialization and the precise central qualification

For the completion, Hassett--Tschinkel, *Rational points on K3 surfaces and derived equivalence*, Theorem 35 (arXiv:1411.6259v2) states that a K3 surface over $\mathbb C((t))$ admits a Kulikov model exactly when its monodromy is unipotent. If a presented arc already has the displayed $\exp N$ as its monodromy, no further ramified base change is needed at this implication. Its logarithm therefore stays the displayed $N$ rather than becoming $mN$.

On a resulting proper total family $\mathscr X\to\operatorname{Spec}\mathbb C[[t]]$, take the closure $\mathscr D$ of the horizontal effective divisor $\mathscr D^*$. It dominates the trait and its structure sheaf is torsion-free over the DVR, hence flat. Its one-dimensional central fundamental cycle $[\mathscr D_0]_1$ is an effective specialization of the horizontal fixed curve. No irreducibility, purity, genus, or numerical normal-degree assertion follows from closure alone.

### Regular actions on the quasi-polarized section-ring model

A sharper statement is available without asserting regularity on the smooth Kulikov threefold. Use the quasi-polarized version with
$$A=2H-\alpha.$$
On every punctured fibre $A$ is ample, $A^2=14$, and both involutions preserve it; also $A.\alpha=2>0$. Shepherd--Barron's extension, reviewed immediately before Lemma 38 in the cited Hassett--Tschinkel paper, supplies a Kulikov model with $A$ nef and semiample over the trait and gives its induced model
$$c:\mathscr X\longrightarrow Z,$$
where $Z$ is obtained from the relative section algebra of $A$.

The generic involutions act regularly on $Z$. Indeed, their birational lifts to the regular total space $\mathscr X$ are defined outside codimension at least two. Since each preserves $A$ on the generic fibre and restriction of line bundles is injective on a regular scheme in codimension two, each lift preserves the extended class of $A$. Codimension-two restriction of sections and torsion-freeness of the graded section algebra therefore give its unique graded algebra automorphism over the trait extending each generic involution. Relative Proj converts these algebra automorphisms into regular automorphisms of $Z$, with the same composition and inverse relations. This argument does not assert regularity on $\mathscr X$ itself.

Consequently $\operatorname{Fix}(\iota_{\rm Co})$ and the fixed scheme of the second involution are closed on $Z$. The image of the central effective cycle is contained in the central fixed scheme of the first. It is not contracted by $c$: the induced morphism is given by $A$, its intersection number with the flat closure is locally constant, and $A.\mathcal E^*=2$, hence is also two centrally. The second involution acts regularly on the same $Z$. Thus regular central actions and an effective non-contracted fixed root cycle are obtained on the **quasi-polarized section-ring model**, not on an unspecified model or on the smooth Kulikov space.

For completeness, the direct fixed-locus argument on any regular model is: if $\iota_{\rm Co}$ is regular there, then $\operatorname{Fix}(\iota_{\rm Co})$ is closed (the intersection of the graph with the diagonal), hence
$$\mathscr D_0\subseteq\operatorname{Fix}(\iota_{\rm Co}|_{X_0}).$$

The same closure argument applies to any other relative labeled effective divisor. If a flat relatively nef class $\mathscr B$ is supplied, the intersection $\mathscr B_t.\mathscr D_t$ is locally constant. In particular, positive generic degree excludes contraction of the central one-cycle on a model obtained by pulling back a $\mathbb Q$-Cartier polarization from a target on which $\mathscr B$ is trivial on that cycle. This is an additional positivity argument, not a consequence of effectivity.

**Deliberate limit.** The cited Kulikov existence theorem alone does not supply regular central extensions on the smooth threefold, an adapted total model, a central branch/conductor formula, or regularity on a different dlt/stable model. The preceding section-ring argument proves regularity only on the particular quasi-polarized model $Z$. Those further claims require their own adaptedness inputs. What is established here is the corrected global root/monodromy compatibility and the effective specialization statement above, not a nonexistence theorem for other cusp-245 models.
