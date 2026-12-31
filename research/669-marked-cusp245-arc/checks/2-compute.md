# Recomputation (kind: compute)

Command from this research directory:

```sh
python3 checks/d5_compute.py > checks/d5_compute.out 2>&1
```

Exit status: `0`.

The fresh exact SymPy reconstruction of the 19-root Gram matrix returns precisely the prescribed ell vector, null lambda, primitive witness ell_2=1, ell_10=0, and 17 zero-root set of Gram rank 16. It also verifies explicit orthogonality of lambda to alpha_10, so the two N summands separately kill alpha_10.

A direct finite D16 root model has Gram determinant magnitude 4 (basis determinant magnitude 2). The spinor half-coset has even square 4 and integral pairings, is not in the D16 root lattice, and doubles to an integral vector: it gives the D16+ unimodular extension at index 2. This checks the named Type II period lattice without inventing a half-glue basis.

The B_kappa identities are checked at three independent kappa values, including the big/nef combination $(1-\kappa)R+\kappa(R+E)$ and $B_\kappa.E=2(1-\kappa)>0$. Direct intersection arithmetic verifies R+E=2H and the quotient C^2=-4,W^2=7. The initial m=1 double-curve count is recorded, avoiding a false primitive assertion after base change.

The computation verifies arithmetic and bounds; it does not independently certify algebraic curves or actual involutions. Those are established by the source-read period/moduli argument above. No original kappa=1 classification, retained component or exhaustion assertion is computed.
