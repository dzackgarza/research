# Quarter-singularity + Du Val normalized graph fibres

**Status: PROVED.** Gate output:

```
PROVED #10. The argument was checked by: model.
  model: PASS.
```

This proves both normalized graph projections finite at every endpoint on the normal irreducible one-quarter-singularity plus Du Val locus, in both orientations. The exact closed normalized endpoint has precisely one $1/4(1,1)$ point, all other singularities Du Val. It asserts neither Type II/III nor full #650, unibranching, or global normalization finiteness.

The full proof is `checks/4-proof.md`. It uses Artin's simultaneous RDP resolution, the accepted Wahl-section extraction, specialization of the actual integral degree-two class, numerical pushforward to the ordinary minimal resolution, independent crepant canonical computation, and ADE-null descent to an ample class. Forward and reverse families are actual generic-$U$ stable reductions, with actual boundary data and high-Veronese arbitrary-base-change arguments.

Checks:
- Independent final numerical audit `smx6zopmu/m1`, plus the earlier independent family audit `smx6yomu8/m2`; see `checks/7-model.md`.
- Independent intersection checker exits 0 with all checks passed: `checks/intersection-final.out`.
- Self-reading of both directions: `checks/8-read.md`.
- `docs_check --source` exited 1 on pre-existing findings, with only the older inline URL on this page; no missing new declaration or citation: `checks/source-final.out`.
- No general render, engineering suite, Lean build or CI has been run.

Primary external statements read: Artin Theorem 2 and its exact application in Liedtke--Matsumoto Proposition 3.1; Hacking equation (2.1) and the paragraph following Remark 2.1; Stacks 0C0Z and 0B91.

Remaining open: Type II/III model realization, nonnormal or reducible strata, other non-Gorenstein singularities, the complete global normalized graph comparison, and all other requirements of #650.
