# Recomputation (kind: compute)

Command, from this research directory:

```sh
python3 checks/d8_compute.py > checks/d8_compute.out 2>&1
```

Exit status: `0`.

The fresh SymPy program reconstructs all four standard affine charts of the explicit invariant $(4,4)$ branch, checks its exponent parity, and computes reduced lex Gröbner bases of $(f,f_x,f_y)$: $(x,y)$ on the original chart and $(1)$ on the other three. It confirms discriminant $-7x^2$ for the quadratic part.

It independently checks the local $\mu_4$ surviving monomial patterns through a finite range (the infinite proof is given in the reading), the arithmetic-genus calculations $4+1=5$ and $4+0+2-2+1=5$, and the etale-cover equality $16=2(2\cdot5-2)$. It directly constructs $b_2,b_4,b_6,b_8$ for $y^2=x(x-1)(x-\lambda)$ and finds $c_4=16(\lambda^2-\lambda+1)$, $\Delta=16\lambda^2(\lambda-1)^2$ and $j=c_4^3/\Delta$, with $j(2)=1728$.

The program verifies no marked Coble degeneration, regular root action, retained stable family, total compactification isomorphism or stable-pair classification.
