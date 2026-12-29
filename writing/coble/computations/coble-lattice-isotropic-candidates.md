---
unit: computation
status: partial
tags:
  - coble
  - isotropic-orbits
  - divisibility
  - cusps
notes: >-
  Provenance: archived notebook `Coble Lattice Invariants.ipynb` and Sage bootstrap `init.sage` in the computational-research corpus. Absent from the dissertation, which contains no Coble lattice at all.
---

# Candidate isotropic vectors in $T_{\Co}$ {#sec-coble-lattice-isotropic-candidates}

## The lattices

$$
T_{\Co} = \generators{2} \oplus E_{10}(2) = \generators{2}\oplus U(2)\oplus E_8(2),
\qquad
S_{\Co} = \generators{-2} \oplus E_{10}(2),
$$
of @{term:def:rank-of-free-module/rank} 11, with $T_{\Co} = (11,11,1)_2$ and $S_{\Co} = (11,11,1)_1$.

## The 17 candidate vectors

In the @{term:def:based-module} $h,\, e',\, f',\, a_1,\ldots,a_8$ of $T_{\Co}$, the candidates are

$$
\begin{aligned}
&e', \quad f', \quad 2h+a_1+a_2, \quad e'+f'+a_1, \quad 2h-f'-a_1-a_6-a_7-a_8, \\
&8e'+f'+a_4-2a_5-a_8, \quad 2h+e'-a_1-a_2, \quad 2h+e'-a_2-a_3, \quad 2h-a_1+a_2-a_3, \\
&2e'+f'-a_1-a_8, \quad 5e'+f'+a_2+2a_3, \quad 2h+a_1-a_4, \quad 2h+a_2-a_5, \\
&2h+a_3-a_6, \quad 2h+a_4-a_7, \quad 2h+a_5-a_8, \quad 2h-a_6-a_8 .
\end{aligned}
$$

## The images under the embedding chain

::: {#cons:isotropic-transport-embedding-chain .construction title="Term-by-term transport along the embedding chain" defines="term-by-term transport along the embedding chain"}

Apply @{term:cons:isotropic-transport-embedding-chain} to the same 17 vectors, using $T_{\Co}\injects \ten\injects \tdp$:

- into $\ten = U \oplus U(2) \oplus E_8(2)$ by $h \mapsto e+f$;

- into $\tdp = U \oplus U(2) \oplus E_8^{\oplus 2}$ by $a_i \mapsto a_i + b_i$.
:::

::: {#rmk:isotropic-trichotomy .remark title="The isotropic trichotomy used as a separating invariant"}

A @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} is classified as @{term:def:two-elementary-isotropic-types/initial-odd}, @{term:def:two-elementary-isotropic-types/initial-even-ordinary}, or @{term:def:two-elementary-isotropic-types/initial-even-characteristic}, by testing $(v^\perp/v)^\perp$ against $U$, $U(2)$ and $I_{1,1}(2)$.
:::

## Sterk's five representatives

In $\ten = U \oplus E_{10}(2)$ with $\omega = 2w_8$ (@{term:not:lattice-basic-invariants} 4) and $\alpha = 2w_1$ (@{term:not:lattice-basic-invariants} 8):
$$
\eta_1 = e,\quad \eta_2 = e',\quad \eta_3 = e'+f'+\omega,\quad \eta_4 = e'+2f'+\alpha,\quad \eta_5 = 2e+2f+\alpha,
$$
with the invariants $\divisibility(e)=1$ and $e^\perp/e \cong E_{10}(2) = \EnriquesInvariants$; $\divisibility(e')=2$ and $e'^\perp/e' \cong U\oplus E_8(2) = (10,8,0)$; $\generators{e,e'}^\perp/\generators{e,e'} \cong E_8(2) = (8,8,0)$; and for $v' = 2e+2f+2w_1$, $\generators{e',v'}^\perp \cong (8,6,0)$.

The $(r,a,\delta)$ invariants of further @{term:def:lattice/lattices} are $U(2)\to(2,2,0)$, $U(2)\oplus E_8(2)\to\EnriquesInvariants$, $U^3\oplus E_8(2)\to(14,8,0)$, $U\oplus U(2)\oplus E_8^{\oplus2}\to(20,2,0)$, $U\oplus U(2)\oplus E_8(2)\to(12,10,0)$, $E_8(2)\to(8,8,0)$.
Here $\delta = 1$ when some diagonal entry of the @{term:def:discquad}, in a @{term:def:based-module} of $A_L$, is non-integral, and $\delta = 0$ otherwise [@AE22, Def. 2.3].
