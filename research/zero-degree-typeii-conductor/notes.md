# Notes

The key barrier is not relative generation. `669-central-dlt/checks/stable_proj.md` already proves Reynolds splitting, GIT finite generation, flat projectivity, and every corresponding base change for the actual supplied stable-family and log-section comparison. It also computes the relative ample descended log class and positive-degree specialization of the root one-cycle.

The unresolved input is much more specific: in the zero-degree/whole-component case, the actual normalized conductor and its gluing involution(s), all newly supported central ramification primes and their coefficients, normalized marked components and their distinct gluing maps must be identified. Their complete branch and adaptedness data are not supplied by #669's current model or by an invariant quotient alone. If a central branch prime is new relative to the generic labels, ABIP marked-stability itself fails, even though the raw quotient is slc and log-ample after full effective boundary descent.

Possible outcomes:
1. An actual normalized pushout for accepted zero-degree family and graph-fibre decision, using both weighted reductions rather than a central pair;
2. a genuine distinguishing trait with nonconstant opposite normalized class and hence a positive-dimensional fibre;
3. a precise input-gap report retaining everything proved, if those data are not present.

Do not promote F4 abstract examples (which lack an accepted smoothing), discard nonreduced flat-limit branches, call a fan label a normalization, or use the accepted quarter+Du Val locus as evidence here. Type III and the unpolarized target stay required afterward.

## Settled source distinctions

1. Proposition 1.1 of `checks/2-proof.md` restates and verifies the unconditional invariant-Proj statement. Its base-change scope is the accepted characteristic-zero family, not arbitrary characteristics.
2. Proposition 2.1 isolates the exact additional demi-normal, effective-boundary and log-crepant hypotheses needed for the normalized slc/gluing conclusion. Current zero-degree inputs do not supply them.
3. ABIP Definition 2.7 supplies the marked-support obstruction independently of raw quotient slc/ampleness. A new central branch outside the old labeled closures would rule out the unchanged marked family rather than enlarge it silently.
4. Neither accepted graph projection follows from the current inputs. The next construction must supply demi-normality of the actual central quotient, complete central branch data, normalized conductor/different/gluing, normalized marked components, and both actual coefficient-specific contractions. No finite or infinite graph-fibre claim is made.
5. Independent scope reviewer `smx73w1jz/m3` confirmed the same graph-fibre obstruction and explicitly identified demi-normality as a separate missing input. It is now item 1 of the five-input list, not implicit in normalized conductor data.

6. `smx73w1jz/m2` completed the independent hypothesis audit with no gap. All three review directions are now accepted. The result may be published only as a scoped input-gap disposition, never as the requested zero-degree construction or a graph-fibre decision.
