# Status: NOT YET — the zero-degree normalized pushout remains open

The established direct statement is the flat projective invariant quotient with corresponding characteristic-zero base change, central geometric fibre $X_0/G$, descended relatively $\mathbf Q$-ample log class, and nonzero specialized fixed-root one-cycle of degree $2(1-\kappa)>0$. Its proof and exact hypotheses are in `checks/2-proof.md`, Proposition 1.1. It is not a normalized marked stable-family or normalized-graph-fibre theorem.

The additional normalized conclusion is conditional: if the actual quotient is demi-normal and its complete effective branch and log-crepant identity are supplied, finite-cover discrepancy comparison, invariance of the different, and Kollár's gluing criterion give an slc pair with ample log canonical divisor. The actual zero-degree inputs needed to invoke that statement are not supplied by the checked construction: demi-normality of the central quotient, complete central ramification and old-branch specialization (including any nonreduced corrections), normalized conductor/different and gluing, normalized marked components and ABIP relative conditions, and both coefficient-specific contractions of those data.

ABIP Definition 2.7 makes the marking issue precise: a newly supported central branch outside the generic labeled closures cannot belong to the unchanged marked family, even when the raw quotient can be made slc and log-ample with its complete effective boundary. The normalized graph criterion consequently cannot be applied from a period or precontraction pair alone. Both zero-degree graph projections remain undetermined on the checked inputs, with no assertion of finiteness or nonfiniteness. Full #650, wholly Type III, other fibres, and the unpolarized target remain open.

## Ledger gate

```
NOT YET: the goal #1 is open
```

The supportive scoped proposition is entry #2 and has model and compute checks. The deliberately incomplete original goal was not marked PROVED.

## Checks

- Source reading: accepted weighted-model/common-model statements and graph-fibre criterion; #669 stable-Proj, fixed-root, exact-arc, conductor-local and component-period records; Friedman Theorems 4.12 and 4.18 for the separate general anticanonical-pair context; ABIP Definitions 1.6, 2.2, 2.6–2.7, 2.11–2.12 and 7.3; Kollár Definition–Lemma 12, Proposition 14, Theorem 54, Proposition 99 and Corollary 100.
- Independent model review: all three directions in `smx73w1jz` were independently read and accepted; see `checks/3-model.md`. m1 checked internal logic, m2 checked hypotheses/base change/branches/markings, and m3 checked adversarial graph scope. m3 also supplied the demi-normality correction now included as a separate input. The first swarm `smx73f55j` ended exhausted with no submitted solution and supplied no acceptance.
- Numerical/formal checks: no new numerical classification is asserted. No Lean statement was produced or attempted.
- Publication disposition: this is an independently checked input-gap record, not completion of the requested zero-degree construction and not a substitute deliverable. The Siege goal remains OPEN; no PROVED status is claimed for it.
