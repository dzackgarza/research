# Notes

Entries 1--21 retain the earlier candidates and review history. The current
proofs and their model comparisons are recorded in entries 22--28.
The saved arithmetic outputs predate this source correction; no tests,
checkers or renders were run for it.

1. Candidate: `.ultramath/smx6h9o3i/m6/marked-cusp245.md` (member m6, direction d5), copied verbatim at `checks/claim.md`.
2. Primary checks read at source: `prop:ksba-period-extension-normalized-closure`; the curve-selection/lifting argument used in `prop:coble-type-ii-root-does-not-determine-pair`; AE23 v3 Definitions 3.1, 3.10--3.12, Proposition 3.3 and Theorem 3.13; its mixed/toroidal Type II period extension, Theorems 4.16 and 5.4--5.6; Ascher--Bejleri--Inchiostro--Patakfalvi Definitions 2.11--2.12 and Theorem 2.13; Fujino Theorem 1.10. These give real algebraic families and stable models, not just a fan label.
3. AE23 3B directly states: start with a K3 family with ADE singularities, resolve simultaneously if needed, then after finite base change obtain a divisor model whose stable extension is unique and base-change compatible. Generic smooth resolved one-node K3 covers satisfy that starting input; regular marked involutions extend by separatedness. The selected two-divisor stable functor is proper.
4. The initial assessment treated this as real progress on actual marked realization, not the full stable theorem. Later independent review invalidated the marked-family construction at points 6--8 below; nothing in the completed record supplies an actual marked arc or identifies the original stable component/conductor.
5. Publication review remains separate.
6. The independent period review subsequently exposed a branch-normalization gap: actual curve selection did not establish the transversality assumed for the displayed \(N\). Its contact order \(k\) is uncontrolled, and later degree-\(r\) base change gives \(rkN\). The fixed-\(N\) and initial-\(m=1\) claims were therefore retracted; see `checks/5-gap-read.md` and ledger entries 5--6. The corrected report is `checks/5-period-review-corrected.md`.
7. A separately accepted lifting review found another independent gap. For the already-selected normalized curve \(C\), a lift over a finite extension of \(K(C)\) requires \(P_{\operatorname{Spec}K(C)}\ne\varnothing\). Dominance of the finite-type Horikawa map, or even an image containing some dense open, does not supply that point. The cited Type II proposition repeats this invalid inference rather than proving pointwise coverage. See `checks/7-lifting-gap.md` and ledger entry 7.
8. The initial stable review was copied to `checks/8-stable-review-initial.md`. Its exact central quotient formula was sent back for one missing hypothesis: the argument excludes a whole vertical ramification divisor on the total family but not new fixed curves occurring only on the central fibre. The original proof proves only \(E_0\subseteq\operatorname{Fix}(\iota_{\rm Co})\), not equality or a full account of central ramification. The rest of that conditional review is not a resolution of the two earlier arc gaps.
9. The revised stable review at `checks/9-stable-quotient-gap.md` withdrew the initial no-gap verdict. For an extra central branch \(F_0\), \(q_0^*F_0=2G_0\) gives the required \(+F_0/2\) and omission changes the pullback by \(-G_0\). The boxed central coefficient is therefore withdrawn unless its total correction vanishes; slc and ampleness of the uncorrected quotient do not follow. ABI(P) separatedness, root retention, and the section-ring argument were independently checked only conditionally on an actual arc and AE23 divisor model, including applying that model to \(\mathcal O(rB_\kappa^*)\) for relative nefness. All three independent reports have now been judged; none supplies the missing marked arc, and no cusp-245 theorem is accepted.
10. The final source review found an additional gap inside the revised report's retained item (4): flatness of the stable root closure does not imply a pure central curve or transfer genus zero to its divisorial marking. Section 3 now proves the adapted Cartier complete-intersection statement and separates the stable ordinary fibre, its pure curve, its cycle, its scheme-theoretic central image and the component curves on normalized surfaces. If \(T_0\) is the maximal zero-dimensional subsheaf of the ordinary stable fibre, its pure curve has arithmetic genus \(\operatorname{length}T_0\); vanishing and the scheme comparison remain `qst:coble-stable-root-purity-and-genus` under #669. The generic degree \(2(1-\kappa)>0\) still proves that not all root components contract. No all-root-contracted example at \(\kappa=1\) is used as a counterexample here. The adjacent `qst:coble-global-dlt-realization` also retains the original global dlt construction: proving it under the additional no-identification condition (A) does not prove that the actual proper K3 family satisfies (A), and the free-translation local model is not such a family.

11. Candidate `work/contact-order-one-candidate.md` was retained only provisionally for its arithmetic/local-system normalization; this is not an accepted marked arc. Its proposed tangent-controlled algebraic branch has a unit normal winding and discriminant-trivial period-component normal generator, subject to the later review qualifications below. It does not supply the actual marked family lift, central modification, conductor calculation, or Type II/III exhaustion. Its final residual sentence is read with the following caveat: choosing the generic point of C inside an open image of the parameter functor would indeed make its generic fibre nonempty; merely choosing it in an arbitrary direct-period open does not. The contact-order obligation remains open pending independent proof review.
12. `work/singular-arc-scope.md` proves that arbitrary normalization need not give a contact-one branch, with explicit nodal branch orders (1,2) and (2,2); this is consistent with, not contrary to, the existence of the specially chosen tangent-controlled branch.
13. `work/root-action-obstruction.md` proves the explicit F4 family has no noncentral divisorial fixed locus for sigma: only four boundary points occur before the central A1 resolution adds E0. It is not a degeneration carrying a relative generic Coble root, and its deck fixed divisor has genus seven. It also proves no branch divisor passes through a contracted mu4(1,1) point: that curve exists on the crepant resolution and global conductor remains separate. This invalidates those specific promotion and literal branch-placement shortcuts only.
14. `work/central-ramification-proof.md` gives a no-new-normalized-central-ramification theorem for a regular non-symplectic involution on a smooth total space with reduced SNC central fibre, with all t=y,yz,xyz fixed charts and adaptedness required to preserve old strata. Outside those hypotheses actual computation is required; the F4 A1 example is outside because its central fibre is not SNC. The fixed-locus and conductor obligation remains open for the actual marked model.
15. `work/global-realization-audit.md` constructs Enriques Type II stable limits with identical PL operator and stable combinatorial data but different j-invariants, proving component periods/gluing are indispensable to object exhaustion. It also retains the conditional dilated equivariant triangulation theorem, not a Coble realization. Global Type II/III realization and exhaustion remain open.
16. Independent contact-order review `work/contact-order-index-review.md` found that the earlier tangent-construction conclusion needed dq_p nonzero, which is a repairable omitted hypothesis (D={xy=0} shows why), and that choosing V inside the actual open image of P gives P_eta nonempty exactly as item 11 already notes; the candidate's final residual P_eta sentence is therefore also corrected.
17. The same review gives a true arithmetic counterexample to the candidate's exact primitivity inference. N is even as an endomorphism: exp(N/2)=E(delta,-lambda), exp(N)=E(delta,-2lambda). With lambda^2=0 and primitive lambda, the first is the primitive full unipotent generator and the second its square, and exp(N/2) acts nontrivially on the discriminant. Nevertheless degree-two normal monodromy may be index two depending on R_gent membership, which the candidate never computed. Its exact-N conclusion is not retained; the separate discriminant computation below settles only that arithmetic alternative. The smooth curve construction can be repaired by requiring dq_p nonzero in the cusp-two SNC fan chart. Full #669 and the family lift remain open independently.
18. `work/generic-fibre-lift-candidate.md` and its independent review establish the repaired generic-fibre mechanism. The old dominance-only ordering is still invalid: first choose V contained set-theoretically in the forward map image, then choose C. The review isolated the separate dominance proof; `work/generic-fibre-dominance-completion.md` completes D1--D3 using the actual contracted-pair locus, the normalization proof's generic period injectivity, and P_U Phi=P from the actual forward construction. The supplied forward family really has the two involutions, H, exceptional root and integral local systems. The inverse #666 equivalence is not used.
19. The same review phase exposed a deeper root-dictionary failure. Current coordinate theorems give alpha10=w9=e3-e2 and I_Co(w9)=w9'=e5-e4, whereas the transported Horikawa exceptional class is e0-e1 and is fixed. The diagram-central node name w9 does not mean I_Co fixes w9 as a vector; symmetrization has square -4 and gives no (-2)-root. `thm:coble-boundary-integral-vhs` also says alpha10 is not in T_Co, so the earlier T_Co-local logarithm cannot literally be evaluated at it. Therefore the repaired lift is not yet the required marked arc at 245. The next compatibility proof must be one full cohomology marking with m(R)=alpha10 and the requested cusp monodromy.
20. The completed finite discriminant run `work/coble_index_check.out` (exit 0) classifies all 527 nonzero isotropic classes and all 256 transvection discriminant actions for the cusp-2 stratum. It finds N_c cap P={1}, while |N_c|=256. Since exp(N/2) has nontrivial discriminant action, it is excluded from R_gent; discriminant-kernel exp(N) remains a member. The separately preserved `work/finite-normal-index-audit.md` reports no mathematical gap in this exhaustive arithmetic and gives an independent exact re-derivation; its direction ended without a submitted swarm verdict, so it is retained as an audit rather than promoted to an accepted proof. It explicitly leaves the unit-loop/contact-order exponent, the actual family and the root assignment undecided. The computation therefore supersedes only the half-integral normal-generator alternative for that cusp; it does not repair the root compatibility in item 19.
21. The accepted independent review `work/alpha10-review.md` gives a precise counterexample to the old root/monodromy assignment, not to the existence of every cusp-245 arc. In the standard marking the actual covering involution is \(I_{\rm Co}=-\theta_{\rm Co}=w_{e_0-e_1}I_{\rm En}\). The old dictionary has \(\alpha_{10}=w_9=e_3-e_2\), but \(I_{\rm Co}(w_9)=w'_9=e_5-e_4\): it is neither fixed nor anti-fixed, both symmetrizations have square \(-4\), and \(w_9\) lies in neither \(S_{\rm Co}\), \(T_{\rm Co}\), nor their sum and is not orthogonal to \(T_{\rm Co}\). Thus a fixed central *node label* is not a fixed vector. For the old transported cusp vector \(\lambda\), the review also computes \(I_{\rm Co}(\lambda)-\lambda=-2e_2-2e_3+2e_4+2e_5\), and its exact linear solve shows that \([N_\delta,I_{\rm Co}]=0\) forces \(\delta\in\mathbf Q\lambda\), hence the displayed \(N=0\). The necessary commutation is the flat covering automorphism's commutation with Gauss--Manin monodromy. The new open obligation is one compatible full K3 marking \(m\) of a reference fibre, transported equivariantly on the universal cover: \(m([R])\) is the required root, \(N\) is integral, skew, Type II with \(N^2=0\) and the Hodge shift, \([N,I_{\rm Co}]=0\), \(N\alpha=0=H\cdot\alpha\), and the actual family, polarization, involutions and an effective specialization of the invariant fixed curve realize all of these data. All three retained exact scripts were rerun with exit 0 and reproduced their saved outputs.
22. The corrected finite-base-change construction is
    [work/corrected-cusp245-marking.md](work/corrected-cusp245-marking.md).
    It keeps the original transported \(\ell\)-vector and
    \(\delta=e-f\), with the reflected full K3 marking. The corrected
    folded root is \(r_9=-\bar a_8+2f\). The full pairing formula
    defines the integral skew Type II operator \(N\); the half
    translation is integral on \(T_{\rm Co}\) but fails the
    discriminant blocks and full K3 gluing. The actual algebraic
    family is obtained on a full cohomological level cover of the
    Horikawa parameter family, followed by a curve in its proper
    graph closure. Its full logarithm is \(mN\), where
    \(m=dk\prod_i r_i\) records the central subgroup index, curve
    contact and every later local ramification index. It is not
    inferred from a restriction image with an unspecified ambient
    action.

23. [work/global-marking.md](work/global-marking.md) constructs a
    contact-one analytic arc before the residual quotient of the
    partial toroidal disk bundle in [@AE23, arXiv:2101.12186v3, Proposition 4.13 and Definition 4.14]. The divisor is its zero section, not the
    Baily--Borel Type II curve. Integral content and the block
    calculation give central lattice \(\langle\exp N\rangle\).
    The explicit full lift
    \(\operatorname{id}_S\oplus\exp N_T\), together with unique
    marked Torelli endpoint isomorphisms and their cyclic cocycle,
    descends the actual analytic family with the specified oriented
    monodromy. The marking is on a reference fibre and equivariant
    on the universal cover. Neither coarse contact nor
    algebraization over \(\mathbb C((t))\) is inferred.

24. [work/finite-base-change-marking-m1.md](work/finite-base-change-marking-m1.md)
    records the same algebraic finite-extension construction. The
    specified divisor \(aR+a\kappa D\) is adapted using [@AET23, arXiv:1903.09742v3, Theorem 3.14 and Claim 3.15], with any further base change
    included in \(m\). [@HT17, arXiv:1411.6259v2, Theorem 35] supplies same-trait Kulikov
    existence for an algebraic K3 generic fibre with full
    unipotent monodromy; its proof uses auxiliary base changes
    and does not give regular actions or adaptation of the
    prescribed divisor. The stronger same-base adapted completion
    is an additional precise question, not a proved consequence.

25. [work/unramified-product-regularization.md](work/unramified-product-regularization.md)
    starts with that actual algebraic family. Closing its finite
    action graph and applying functorial desingularization gives
    a regular proper flat model with both regular actions, without
    another base change. The root closure is Cartier there;
    its ordinary fibre is a pure complete-intersection curve of
    arithmetic genus zero and lies in the covering fixed scheme.
    This regular graph model need not be Kulikov, adapted or the
    stable model. The required comparison of its root with the
    stable image remains part of the original target.

26. [work/unramified-ae-coordinate-log-stable.md](work/unramified-ae-coordinate-log-stable.md)
    distinguishes the exact analytic chart normalization from the
    algebraic completion with logarithm \(mN\). Properness of the
    fixed-weight, two-labelled stable-pair stack [@ABIP23, arXiv:2108.07402v2, Theorem 2.13] completes
    the prescribed pair after finite extension. Its proper
    diagonal, followed by uniqueness, extends both generic
    involutions and proves their relations. A high Cartier
    Veronese of the stable plurilog line bundle satisfies relative
    Serre vanishing and base change, yielding the total-to-central
    section-algebra comparison on this actual stable family.

27. [work/fixed-root-compatibility.md](work/fixed-root-compatibility.md)
    removes the invalid inference from generic \(A\)-invariance
    to regularity on an arbitrary \(A\)-section model. Vertical
    discrepancies can obstruct preservation of its integral
    algebra; torsion-freeness proves uniqueness only. Regularity
    on the marked stable model instead follows from the proper
    diagonal. The flat root closure has stable log degree
    \(2b\epsilon(1-\kappa)>0\), so its centrally fixed effective
    one-cycle is nonzero. Equality of its ordinary fibre with
    the pure marked divisor, vanishing of embedded torsion,
    genus zero on the required final model, and separate
    \(\mathbb Q\)-Cartier extensions of \(R,H\) still require
    the exact model comparison.

28. [work/cusp245_exact_arc.md](work/cusp245_exact_arc.md) retains
    an alternate arithmetic certificate \(N_{\rm alt}\) and
    the orbit of norm \(4+16\operatorname{Im}\tau\). Its positive
    \(q\)-loop has logarithm \(-N_{\rm alt}\). Using it for the
    prescribed original vector would require a full marked
    isometry fixing the root, polarization and both labels and
    sending \((\eta,\lambda)\) to \((\delta_N,w_N)\); the required
    conjugacy would be \(gNg^{-1}=-N_{\rm alt}\). Equal cusp
    labels alone do not supply this isometry.

The original problem is not declared complete by these corrections.
The effective genus-zero root on the required final model, regularity
of the prescribed equivariant contraction, the full central branch
formula including any additional \(F_0/2\), the actual conductor and
different, and the total-to-central comparison on each model used
in that construction remain the original obligations. No general
divisor or stronger hypothesis replaces the specified marked pair.
