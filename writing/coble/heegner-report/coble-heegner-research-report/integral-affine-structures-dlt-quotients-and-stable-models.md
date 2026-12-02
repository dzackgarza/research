# Integral-affine structures, dlt quotients, and stable models {#sec-integral-affine}

## Correspondence between the degeneration data of AEGS {#sec-aegs-correspondence}

AEGS relate five forms of degeneration data:

\[
\text{period and monodromy}
\longleftrightarrow
\text{Coxeter chamber}
\longleftrightarrow
\text{integral-affine dual complex}
\longleftrightarrow
\text{dlt quotient}
\longleftrightarrow
\text{KSBA stable pair}.
\]

For a primitive isotropic line $e$, a Type III monodromy invariant is a vector $\lambda\in\oT_e\tensor_\ZZ\bR$ in the closure of a positive chamber.
If $\{r_i\}$ is a simple-root system, the root coordinates are $\ell_i=(\lambda,r_i)\ge0$.

They become edge lengths, internal blowup parameters, and nodal-surgery sizes in a moment or Symington polygon.
A zero coordinate places the monodromy on a wall.
If the wall corresponds to a visible curve, the zero can collapse a path joining two focus-focus singularities.

The direct Coble theory should preserve this correspondence but must add the data of the fixed exceptional root and its quotient branch curve.

## The tuple of integral-affine data {#sec-coble-integral-affine-tuple}

::: {.definition #def:coble-integral-affine-tuple title="The tuple $(B(\lambda),R_{\IA},E_{\IA},\iota_{\Co,IA},\iota_{\mathrm{dP,IA}})$" defines="$B(\lambda)$; $R_{\IA}$; $E_{\IA}$; $\iota_{\Co,IA}$; $\iota_{\mathrm{dP,IA}}$"}
Consider the tuple

\[
\bigl(B(\lambda),R_{\IA},E_{\IA},
      \iota_{\Co,IA},\iota_{\mathrm{dP,IA}}\bigr)
\]

where

1. $B(\lambda)$ is the integral-affine dual sphere (@def:spheres) (@def:singular-integral-affine-surface) or Type II segment of a K3 divisor model;

2. $R_{\IA}$ is the weighted balanced graph recording the del Pezzo ramification divisor;

3. $E_{\IA}$ records the visible class, collapsed path (@def:path-connectedness), or marked affine stratum associated with the exceptional root $\alpha$;

4. the two affine involutions commute and preserve all five entries of this tuple;

5. the quotient data predicts the branch curve $C$ and the divisor $R_{\wV}$ on a Coble dlt model (@def:dlt-model).
:::

The notation $E_{\IA}$ is schematic.
Depending on the cusp, the exceptional root can be represented by a visible path, a collapsed edge, an $I_2$ affine singularity, or equivalent marked data in the triangulation.
A direct theory must specify the correct object cusp by cusp.

## Heegner-wall specialization of an AEGS integral-affine model {#sec-heegner-affine-specialization}

Suppose a degeneration lies in the $\alpha$-Heegner locus and approaches a Type III cusp represented by $e$.
After a suitable marking and base change, one expects $(\alpha,e)=0$ and $(\alpha,\lambda)=0$.

If $\alpha$ is represented by a visible path in the chosen integral-affine model, the second equation says that the path has zero affine length.
The corresponding pair of parallel $I_1$ singularities coalesces to an $I_2$ singularity.
This is the same local operation used by AEGS for crossed nodes, but in the Coble problem it records the persistent $A_1$ singularity of the K3 cover.

## Required realization theorem {#sec-affine-realization}

::: {.problem #prob:affine-realization title="Which marked integral-affine spheres occur as actual Coble degenerations?"}
For every sufficiently divisible monodromy invariant in each direct Coble cusp chamber, is there a K3 divisor model $(\mcx,\mcr,\mce)\too(C,0)$ realizing the prescribed marked sphere as its dual complex? Which choices of component periods and gluing parameters realize its markings and extend its affine symmetries to the algebraic involutions of @prob:algebraic-extension? Conversely, does every direct Coble degeneration admit such a model after finite base change and an allowed dlt modification?
:::

The proof must include polygon closure, parity and divisibility conditions, triangulation, component periods, gluing parameters, and the realization of the exceptional class as a Cartier divisor or contractible ADE configuration.

## Required algebraic extension theorem {#sec-algebraic-extension}

An affine symmetry is not automatically an algebraic involution.
AEGS use limiting-period conditions and invariant component/gluing parameters to extend their involution over a general divisor model.
The Coble version must also retain the exceptional root.

::: {.problem #prob:algebraic-extension title="Required theorem (algebraic extension of the tuple of integral-affine data)"}
A general divisor model with direct Coble monodromy admits commuting regular involutions $\iota_{\Co}$ and $\iota_{\mathrm{dP}}$ such that

\[
\iota_{\Co}(\mce)=\mce,
\qquad
\iota_{\Co}(\mcr)=\mcr.
\]

The cohomological action is the prescribed labeled lattice action, the involutions commute on the total space, and equivariant simultaneous resolution and contraction are compatible with the family.
:::

A proof must not infer regularity solely from the action on the dual complex.
For special degenerations the initial action can be birational and may require contraction of ADE configurations before it becomes regular.

## The direct dlt Coble model {#sec-coble-dlt}

Assume the algebraic extension theorem.
Form the quotient $\widetilde{\mcv}:=\mcx/\iota_{\Co}$.

Let $\mcc$ be the divisorial branch locus descending from $\mce$, and let $\mcr_{\wV}$ be the quotient of the del Pezzo ramification divisor.
The natural crepant pair is

\[
\left(
\widetilde{\mcv},
\frac{1+\epsilon}{2}\mcc
 +\epsilon\mcr_{\wV}
\right).
\]

::: {.problem #prob:dlt-quotient title="Required theorem (direct dlt quotient)"}
After the prescribed dlt modification, the above pair is dlt over the base; its fibers are slc; the boundary contains no prohibited log canonical center; and

\[
K_{\widetilde{\mcv}}
 +\frac{1+\epsilon}{2}\mcc
 +\epsilon\mcr_{\wV}
\]

is relatively big and nef.
:::

The local analysis differs from the Enriques case because the Coble involution has a divisorial fixed locus on the resolved K3 model.
One must analyze fixed components, fixed double curves, triple points, and the interaction between $\mcc$ and the conductor.

## Relative Proj and the stable model {#sec-relative-proj}

The dlt model is not the KSBA stable model.
The stable model is the relative log canonical model

\[
\Proj_C
\bigoplus_{m\ge0}
H^0\!\left(
\widetilde{\mcv},
 m\left(
 K_{\widetilde{\mcv}}
 +\frac{1+\epsilon}{2}\mcc
 +\epsilon\mcr_{\wV}
 \right)
\right).
\]

After contracting $\mcc$ to the singular Coble family, its agreement with the relative Proj for a sufficiently divisible multiple of $\mcr^\sharp$ is @prob:stable-proj.

::: {.problem #prob:stable-proj title="Required theorem (stable contraction)"}
Determine exactly which curves, components, and conductor strata are contracted by the above relative Proj, and prove that the resulting family is the KSBA stable family of pairs $(V^\sharp,\epsilon R^\sharp)$.
:::

## Component classification problem {#sec-component-classification}

The direct Coble quotient can produce surface components with branch boundary $C$, conductor boundary $D$, and ramification divisor $R$.
The appropriate normalized component datum is

\[
\left(
V,
D+\frac{1+\epsilon}{2}C+\epsilon R
\right).
\]

::: {.problem #prob:component-classification title="Which component pairs actually occur on the KSBA boundary?"}
Which finite Type III and affine Type II component pairs arise in direct Coble stable limits? For each type, what are its equations or toric model, involution, quotient singularities, branch divisors, decorations, and stable contraction? Which degeneration realizes each type, and why does every component of a direct stable limit occur in the classification?
:::

This is the Coble analogue of the AEGS ABCDE surface classification.
It cannot be obtained merely by replacing the Enriques involution in the existing tables: the resolved Coble involution has a fixed curve.

## Adapting AEGS examples {#sec-example-status}

::: {.proposition #prop:aegs-nonsimple-mirror-bottom-edge title="The non-simple mirror cusp $(18,0,0)_1$"}
The $0$-cusp $(18,0,0)_1$ of $\mcf_{(2,2,0)}$ corresponds to a non-simple mirror (@not:hyperbolic-polytope-setting) of $\mcf_{(2,2,0)}$.
At this cusp the integral-affine polarization $R_{\IA}\subset B(\ell)$ has no support on the bottom edge of the Symington polytope (@def:symington_polytope) $P(\ell)$, and the ramification divisor $R_0$ is empty on the corresponding components of the central fiber (@def:fiber-cofiber) $X_0$ [@AEGS25, §4.2].
:::

Three recipes adapt AEGS examples:

- start with the AEGS cusp-$3$ integral-affine model and impose one additional Coble-root equation;

- start with the cusp-$5$ model, where several crossed-root coordinates already vanish, and impose an independent Coble-root condition;

- start with the non-simple cusp-$2$ model and impose the appropriate white-root wall while retaining @prop:aegs-nonsimple-mirror-bottom-edge.

An example must specify the integral root, the visible path, the compatible triangulation, the component periods and gluings, the two algebraic involutions, all quotient singularities, and the final $R^\sharp$-trivial contraction.
