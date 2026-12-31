# Independent-review defect and repair

`smx75t9oh/m1` identified two defects in the first draft, recorded in `.ultramath/smx75t9oh/m1/audit-m1.md`.

1. The draft inferred that the fibres of an arbitrary Artin simultaneous RDP resolution were smooth K3s. The accepted quarter+Du Val proof explicitly allows a nonminimal resolution, so its fibres need not have trivial canonical class. The corrected proof uses Wahl's introductory definition of simultaneous resolution, in which each fibre's induced map is a **minimal** resolution, plus Brieskorn's theorem stated there for versal RDP deformations after a Galois base change. Pullbacks at finitely many local RDP points glue to give a simultaneous proper smooth resolution whose every fibre is K3 by the preceding ordinary-minimal-resolution calculation. It does not keep the invalid Artin inference or add a different construction.
2. The index-one-cover wording inherited “away from the isolated point,” but under the new hypothesis the non-Gorenstein locus may contain several points. The proof now states agreement on the normal locus of the special fibre and reflexive extension across the non-Gorenstein locus, without imposing isolation.

The first swarm ended exhausted and supplied no accepted verdict. These are independently checked findings, not acceptance of the repaired proposition. A new independent review of the corrected complete artifact is required before publication.
