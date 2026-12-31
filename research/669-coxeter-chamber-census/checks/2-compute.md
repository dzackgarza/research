# Recomputation (kind: compute)

Command, from this research directory:

```sh
python3 checks/d4_compute.py > checks/d4_compute.out 2>&1
```

Exit status: `0`. The script is newly written for this review rather than a rerun of the submitted enumerator. It uses SymPy's exact matrices, rank/nullspace and negative-definiteness tests, and reconstructs the deletion rays directly.

Covered:

- all 81 Gram entries and the eight bonds;
- primitive integrality of every $v_j$, all 81 deletion pairings and all nine norms $2,0,4,12,10,8,6,4,2$;
- the explicit affine relation, rank $7$ and negative-semidefinite definiteness of the exceptional eight-root subset;
- all $512$ subdiagrams, with elliptic counts $1,9,36,84,126,126,84,36,8,0$, total $510$;
- the integral basis $v_1,E_2,\ldots,E_8$ of $v_1^\perp$, completed by $E_1$ to an integral basis of $K$ of determinant $\pm1$, giving quotient Gram $-2I_7$;
- every seven-subset of the affine diagram being elliptic, as used in the subset-exhaustion argument.

The output includes the eigenvalue list as a diagnostic; the theorem uses SymPy's exact definiteness result and explicit rank/null relation, not approximate numerical positivity. The program did not test stable-pair realization or any geometric exhaustion statement.
