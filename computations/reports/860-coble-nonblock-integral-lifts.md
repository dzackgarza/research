# Five non-block odd Coble discriminant classes: integral lifts

## Result

Rows `t17`, `t18`, `t22`, `t13`, and `t14` of the plus-type dimension-ten table in `computations/reports/860-binary-table.md` have integral representatives of exact orders $21$, $21$, $45$, $15$, and $15$, respectively. The certificates are in `860-coble-nonblock-integral-lifts.sage`; its complete output is in `860-coble-nonblock-integral-lifts.log`.

For each case, the script constructs a rank-eleven overlattice $E$ and an integral matrix $h_E$ satisfying
\[
h_E^{\mathsf T}G_Eh_E=G_E,\qquad h_E^N=I,\qquad h_E^{N/p}\neq I
\quad(p\mid N\text{ prime}).
\]
It verifies that $G_E$ is integral, odd, unimodular, and of signature $(2,9)$. By `thm:indefinite-unimodular-classification` in `writing/lattice-theory/classification/unimodular-lattices.md`, therefore $E\cong I_{2,9}=\langle1\rangle^2\perp\langle-1\rangle^9$. Then `prop:tco-as-twist` in `writing/coble/lattices-and-moduli/discriminant-orbits-of-the-coble-lattice.md` gives $E(2)\cong T_{\mathrm{Co}}=\langle2\rangle\perp U(2)\perp E_8(2)$, with $E_8$ negative definite. Twisting preserves the underlying module and the exact order of $h_E$, so each construction gives an integral isometry of $T_{\mathrm{Co}}$.

## The five gluings

Write $A_n$ for the usual positive Cartan matrix, $c_n$ for its Coxeter action, and $\omega_n=C(A_n)^{-1}e_1$. Set
\[
B_4=\begin{pmatrix}
0&-1&1&1\\
-1&0&-1&1\\
1&-1&0&-1\\
1&1&-1&0
\end{pmatrix}.
\]
For `t22`, $w_9$ is an order-nine representative from the $E_6$ Weyl group whose characteristic and minimal polynomials are both $\Phi_9$. The vector $\eta$ is a denominator-three dual $E_6$ vector with $\eta^{\mathsf T}(-C(E_6))\eta=-4/3$.

| Row | $D$ | $h_D$ | Glue vectors | Scale $s$ |
| --- | --- | --- | --- | ---: |
| `t17` | $-A_6\perp A_2\perp(-A_2)\perp\langle-28\rangle$ | $c_6\perp c_2\perp1\perp1$ | $\omega_6+3e/7$, $\omega_2+\omega_2$, $e/2$ | 42 |
| `t18` | $-A_6\perp A_2\perp(-A_2)\perp\langle-7\rangle$ | $c_6\perp c_2\perp c_2\perp1$ | $\omega_6+e/7$, $\omega_2+\omega_2$ | 21 |
| `t22` | $B_4\perp(-E_6)\perp\langle-15\rangle$ | $c_4\perp w_9\perp1$ | $B_4^{-1}e_1+2e/5$, $\eta+e/3$ | 15 |
| `t13` | $-A_4\perp A_2\perp(-A_2)\perp\langle-1,-1,-5\rangle$ | $c_4\perp c_2\perp c_2\perp1$ | $\omega_4+e/5$, $\omega_2+\omega_2$ | 15 |
| `t14` | $B_4\perp3(-A_2)\perp\langle-15\rangle$ | $c_4\perp c_2\perp c_2\perp c_2\perp1$ | $B_4^{-1}e_1+2e/5$, $\omega_2+\omega_2+\omega_2$, $\omega_2-\omega_2+e/3$ | 45 |

For each row, let $H$ be the row Hermite form of the integer generators $sD$ and $s$ times the glue vectors, and put $C=H/s$. The script uses
\[
G_E=CG_DC^{\mathsf T},\qquad h_E=C^{-\mathsf T}h_DC^{\mathsf T}.
\]
It checks $\lvert\det G_D\rvert=s^2$, $\lvert\det C\rvert=1/s$, integrality of both $G_E$ and $h_E$, $\lvert\det G_E\rvert=1$, signature $(2,9)$, oddness, Gram preservation of $h_D$ and $h_E$, and the exact order displayed above. This construction uses the stated glue vectors themselves, rather than an $E_8$ or finite-index substitute.

## Discriminant identification

The characteristic class $k$ is computed from
\[
G_Ek\equiv\operatorname{diag}(G_E)\pmod2.
\]
The script checks $h_E(k)=k$ and $q(k)=1/4$. In one row-coordinate convention, it constructs $A^0=k^\perp$, the change of basis $J$ with rows $[k]$ followed by a basis of $A^0$, and the ten-dimensional row action $H_0$. It verifies the full block conjugation
\[
J\bar h_E^{\mathsf T}J^{-1}=1\oplus H_0.
\]
Fixed coordinates are computed in the left kernel of $H_0-I$. All $1024$ vectors of $A^0$ are checked for preservation of $q(x)=x^{\mathsf T}G_Ex/4\pmod{\mathbf Z}$; their Arf invariant is zero. Every nonzero fixed vector, when present, is included in the following results.

The expected rows are the independently established table rows, not choices based on the displayed order. Here $\chi_0$ and $\mu_0$ are the actual binary characteristic and minimal polynomials on $A^0$, and $F=\ker(H_0-I)$.

| Row | $\chi_0$ | $\mu_0$ | $\dim F$ | $q$ on all vectors of $F$ | $\operatorname{Arf}(F)$ |
| --- | --- | --- | ---: | --- | ---: |
| `t17` | $(X+1)^2\Phi_3\Phi_7$ | $(X+1)\Phi_3\Phi_7$ | 2 | $[0,1/2,1/2,1/2]$ | 1 |
| `t18` | $\Phi_3^2\Phi_7$ | $\Phi_3\Phi_7$ | 0 | $[0]$ | 0 |
| `t22` | $\Phi_5\Phi_9$ | $\Phi_5\Phi_9$ | 0 | $[0]$ | 0 |
| `t13` | $(X+1)^2\Phi_3^2\Phi_5$ | $(X+1)\Phi_3\Phi_5$ | 2 | $[0,1/2,1/2,1/2]$ | 1 |
| `t14` | $\Phi_3^3\Phi_5$ | $\Phi_3\Phi_5$ | 0 | $[0]$ | 0 |

The script also checks $\Phi_7=(X^3+X+1)(X^3+X^2+1)$ over $\mathbf F_2$. Thus these polynomial multiplicities, minimal polynomials, fixed-space dimensions and quadratic refinements, and ambient Arf invariant match precisely rows 17, 18, 22, 13, and 14 of the accepted plus-type table. The primary-refinement classification identifies the rows by these complete data, not by their names.

## Odd lifting coverage and the separate dyadic clause

The previous rank argument excludes the remaining seven table rows. If $N$ is the order of a finite integral isometry and $p\mid N$ is prime, the $(N/p)$-th power has order $p$. Its rational minimal polynomial is divisible by $\Phi_p$, so $p-1\leq11$. This excludes the two order-17 rows and the three order-31 rows. Cubing an isometry of order 51 leaves one of order 17, so the same argument excludes both order-51 rows.

With the twelve block-meeting constructions at commit `5e86f08ea3`, the five exact constructions here, and those seven exact exclusions, the odd `LIFT_OBSTRUCTION` coverage is complete: $12+5+7=24$ classes. `DYADIC_AND_OTHER_LIFTS` remains a separate open clause, and research#860 remains open.

## Focused run

```text
/usr/bin/time -p /home/dzack/.local/bin/sage computations/reports/860-coble-nonblock-integral-lifts.sage > computations/reports/860-coble-nonblock-integral-lifts.log 2>&1
exit 0
real 19.68
user 0.13
sys 0.15
```

The log contains the actual Hermite bases, Gram matrices, integral actions, all five class tuples, the fixed-space refinement values, and $5\times1024$ complement-vector checks.
