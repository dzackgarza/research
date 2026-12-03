# Independent source review for the bounded central-dlt results

The orchestrator did not write the four candidate proofs. It read them and their
exact scripts independently before accepting their stated scopes.

## Global-dlt statement and its counterexample

AEGS Proposition 4.8 was checked at the public primary text
<https://par.nsf.gov/servlets/purl/10642971>. It states slc fibres and relative
big-and-nefness for the half-divisor model, gives the Type II action on double
curves, and distinguishes the single- and double-rectangle cases.

AEGS Example 4.16 at the same source states explicitly that cusp 41 has two
copies of the same involution pair glued by a two-torsion twist, and that its
central quotient is non-normal with normalization gluing the elliptic curve by
the two-torsion translation. This supplies the literal E-empty counterexample.
The statement that coefficient-one components of dlt pairs are normal was
checked against de Fernex–Kollár–Xu, *The dual complex of singularities*,
Definition 8(1), available at <https://arxiv.org/pdf/1212.1675>.

The positive proof of condition (A) was read in terms of the fixed-point and
adaptedness hypotheses. Its interval reversal was independently checked by
rerunning `checks/interval_check.py`; the saved output was reproduced and all
finite assertions passed. There is no inference that the empty-fixed-locus
counterexample contradicts a fixed-root Coble model.

## F4 scoped counterexamples and period comparison

The proofs were checked against the already accepted bounded central equations,
not against a claimed smoothing. The noncentral family is reducible, has no
sigma-fixed divisor and has a genus-seven alternate deck fixed curve; therefore
no relative fixed root can be manufactured by base change or generic-birational
modification. The central A1 and quarter computations on the abstract
countermodel are retained, not repaired by relabelling.

The normalized conductor calculation was checked independently:

- xi=x+x^-1 and rho=s/x give rho²=xi²-2;
- in u=xi-rho the distinguished values are 2±sqrt2 and -2±sqrt2 with
  independent signs;
- the ordered cross ratio gives lambda=2;
- the Legendre invariant is consequently 1728.

`checks/verify_component_comparison.py` completed successfully with
byte-identical output. `checks/verify_fixed_family.py` exited 0 with all ten
checks passing and byte-identical output.
`checks/verify_smoothing_obstruction.py` exited 0 with byte-identical output,
including exact resultants and the genus formula.

No candidate is counterexampled as being an adapted/dlt family unless it
actually satisfies the acceptance hypotheses. In particular, the F4 equations
are not asserted to be Kulikov families of the accepted arc, and a different
candidate or the special modulus 1728 is not refuted.

## Conductor and stable-Proj qualifications

The exchanged $t=yz$ chart was read directly from its normalizing maps. Downstairs
the central quotient is the smooth plane with coordinates $(x,y+z)$; upstairs the
two planes map isomorphically. Hence no branch divisor occurs on the normalized
central cover, but the upstairs normalization has two conductor lines while $D_Z$
is empty. The flat limit of $(a^2-4b)$ is $2L$ with $L=(a=0)$, giving the exact
identity $K_X+D_X=q^*(K_Z+L)$. The older unconditional conductor formula was
therefore restricted to adapted/no-swapped-stratum hypotheses; its ramification
support conclusion is not removed. `checks/verify_local.py` exited 0 with 34
checks, including the quarter-cover discrepancy and the null unresolved quarter
class.

The stable-Proj argument was checked against ABIP's Definition 2.7 directly at
<https://arxiv.org/html/2108.07402v2>. Every component of a marked divisor's
support must dominate an irreducible component of the base. A newly supported
central branch prime outside the generic marked closures cannot be the
restriction of a new total marked prime without changing the generic pair.
Reynolds and GIT supply a candidate quotient and base-change algebra, but the
marked-family clause requires one further complete branch/conductor calculation.
`checks/stable_proj_checks.py` exited 0 with byte-identical output.

The monodromy counterexample is used only to exclude confusing necessary Euler
and Type II compatibility with actual smoothing. `checks/verify_scoped_counterexample.py`
exited 0 with all 16 checks and byte-identical output.
