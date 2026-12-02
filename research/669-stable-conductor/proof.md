# Status


**Accepted bounded result after independent review.** A Kimi reviewer returned
no gap in `smx5xi8ms/m1/review.md`; the orchestrator read the report and source
proof and accepted that review. The genuine marked realization and all its
downstream gluing/direct Coble obligations remain OPEN. Research #669 is not
complete.

# Proved restricted statement


Let V be a smooth projective rational surface with K_V=-E for an integral
elliptic curve E, and let H be big and nef on V. Any integral curve C distinct
from E with H.C=0 is smooth rational and has exactly one of
(C^2,E.C)=(-1,1) and (-2,0). Their full null-span intersection matrix is
negative definite. An automorphism preserving H and E preserves this set and
its intersection products.

The proof is adjunction plus Hodge index. Since H is big, C^2<0. Since C
differs from integral E, E.C>=0. Adjunction with K_V=-E gives
C^2-E.C=2p_a(C)-2. The left side is at most -1 and the right side at least -2,
so the two listed integer solutions, with p_a(C)=0, are the only cases. An
integral curve of arithmetic genus zero has rational normalization and no
singularities, because singular points contribute positive delta-invariants.
Finally, every finite principal intersection matrix is negative definite
because every null class lies in H^perp. No finite enumeration of curves is
needed for this conclusion.


For C=E, E.C=E^2 and need not be nonnegative, so no positivity or
non-contraction of the boundary is claimed. The proof does not supply a big
nef restriction, actual null configuration, retained normalized _2B~_8
component, or any regular Coble action.

# Evidence

- `checks/2-proof.md` contains the complete proof.
- `checks/2-compute.txt` verifies the numeric genus cases and permuted (-2)
  intersection form without claiming a classification or realization.
- `checks/2-read.md` and `checks/2-compute.md` distinguish the proof from the
  open effective-realization problem.
- `../../computations/reports/669-stable-conductor-independent-review.md` is
  the accepted independent review, byte-identical to the reviewer artifact.
- The documentation source check has 48 pre-existing missing-bibliography
  findings on untouched pages and none on the edited Heegner report.


No full render, Lean proof, lattice enumeration or engineering suite was run.
No external absence of a realization theorem is claimed; the qualification is
only that these direct sources and the current proof do not construct it.

# Exact residual theorem

For a genuine root-effective marked realization, supply its component effective
polarizations and complete effective null configurations with their boundary
intersections. Compute the normalized map and retained conductor pushout,
component periods, gluing parameters and fourth branch-point coordinate. If a
direct Coble action is used, realize its prescribed lattice action as a regular
compatible automorphism after any required contraction, with effective fixed
curve and preserved ramification. Neither that regular action nor its effective
marked divisor model follows from the Type II ray, generic component type,
section-ring comparison, or Baily--Borel modulus recovery. All general affine
realization, algebraic extension, direct dlt quotient, stable Proj/component
classification and direct Coble obligations remain open.
