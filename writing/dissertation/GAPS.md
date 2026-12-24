# Evidence record of the dissertation move

What was noticed while moving the dissertation from LaTeX back to Markdown, with the evidence for each item.
The open items are work units in the [issue tree](https://github.com/dzackgarza/research/issues/46): #721, #722, #723 and #724. None of them blocks the build, which compiles with no LaTeX errors.
What has since been settled is listed at the end, so that a reader can tell "resolved" from "never noticed".

The book writes $\Gamma_{\mathrm{Co}}$ for the anti-invariant monodromy group of the unmarked stack of Coble covers (@def:gamma-co-groups(1)). This group is $\Orth^+(T_{\mathrm{Co}})$ by @thm:gamma-co-is-the-stack-monodromy. The invariant-marked stack on the component of @cor:coble-invariant-marking-monodromy has the stable positive group. Read the historical entries below that assume trivial discriminant action with the stable group as their hypothesis. The monodromy of the labelled plane presentation is a subgroup of that stable group (@thm:gamma-co-is-stable).

## Historical evidence chain for research #658

The archived reports in `computations/reports/` record the original questions and computations, not the current theorem statements. In particular the historical “induces” clause cannot be interpreted as a restriction of a smooth family: there is no period-compatible map to smooth Enriques moduli from the Coble locus, since its periods lie in the excluded Heegner divisor (@thm:normalization). The integral boundary restriction is instead @thm:coble-boundary-integral-vhs. The stable arithmetic Enriques notation is distinct from the full group in [@AEGS25, Definition 2.6] (@def:gamma-co-groups).

- `coble_658-gamma-co-discriminant-probe`, `coble_658-nodal-pair-refutation-probe`, `coble_658-pointwise-criterion-probe`, `coble_658-forward-half-probe`, `coble_658-conditional-corollary-probe`, `coble_658-polarized-containment-probe`, and `coble_658-polarized-not-kernel-probe`: the unmarked and numerical degree-two monodromy groups are now determined by @thm:gamma-co-is-the-stack-monodromy; both contain the discriminant-moving swap exhibited in @cor:coble-lifting-under-conjecture. The invariant-marked group is stable by @cor:coble-invariant-marking-monodromy. The nodal-pair calculation is arithmetic; its realization as a specified local geometric meridian still requires the comparison in @rmk:gamma-co-nodal-pair-proposal.
- `coble_658-meridian-lemma-probe`, `coble_658-reflective-generation-probe`, `coble_658-cusp-parabolic-probe`, `coble_658-kernel-exceeds-short-roots-probe`, and `coble_658-meridians-do-not-generate-probe`: these arithmetic computations concern the kernel in @lem:meridian-kernel and @prop:kernel-exceeds-short-roots. The latter's computation checks 47 short-root reflections in the kernel and the positive component stabilizer, whereas the positive summand reflection reverses the period component while remaining in the kernel. These computations do not assert generation by the checked elements.
- `coble_658-isotropic-separates-probe`, `coble_658-index-narrowing-probe`, `coble_658-equivalent-forms-probe`, `coble_658-dichotomy-probe`: reconciled below using the already published results, not new numbered claims.
- `coble_658-source-census-probe`, `coble_658-enriques-monodromy-gap-probe`, `coble_658-induces-tension-probe`, and `coble_658-strong-reading-false-probe`: the original census examined 41 files in `tmp/sources` and reported zero candidate monodromy statements; this is not a proof of absence from the literature. The source-reading reports refer to historical manuscript revisions, not the current definitions. The modern statements are @def:gamma-co-groups, @thm:gamma-co-is-the-stack-monodromy and @thm:normalization.
- `coble_658-pushoff-fails-probe`: the eleven displayed root lines have square minus two and are distinct. Countability does not imply nonclosedness (even a countable union consisting of a single closed divisor is closed), and distinct root lines upstairs need not be distinct divisors downstairs. The original inference to nonclosedness is invalid. The actual proof uses the locally finite root arrangement and marked paths, as in @thm:gamma-co-is-full.
- `coble_658-ten-transitivity-probe`, `coble_658-image-witness-probe`, `coble_658-stabilizer-image-probe`, `coble_658-class-orbit-probe`, `coble_658-two-step-transporter-probe`, `coble_658-image-census-probe`, and `coble_658-class-surjectivity-probe`: the historical search and its explicit transporters are retained. The bounded search without a certificate is not an obstruction; the image question is settled by the integral line lifting in @thm:coble-zero-cusp-count and the cusp correspondence in @prop:cusp-correspondence-descends.


### Existing stable-cusp action and index statements

For $H\leq\Orth^+(T_\Co)$ the four equivalent forms recorded in the historical probe are:

1. $\rho(H)=\{\id\}$;
2. $H$ fixes each of the $527$ nonzero isotropic classes;
3. $H$ fixes each of the $527$ $0$-cusps of the stable quotient $\bD(T_\Co)/\widetilde\Orth^+(T_\Co)$;
4. $[H:H\cap\widetilde\Orth^+(T_\Co)]=1$.

The sources are the faithful action in @lem:coble-full-finite-image-root-lifts, the stable bijection @thm:coble-zero-cusp-count(2) and the equivariant class map of @thm:coble-integral-line-lifting(1), and the index of the kernel of reduction by the first isomorphism theorem, $[H:H\cap\widetilde\Orth^+(T_\Co)]=\abs{\rho(H)}$. The stable condition must not be substituted for the actual group in @thm:gamma-co-is-the-stack-monodromy. For the unmarked group $\Gamma_\Co$ and the actual degree-two group $\Gamma_{\Co,2}$ the indices are respectively $46\,998\,591\,897\,600$ and $696\,729\,600$, as recorded in @rmk:gamma-co-stable and @prop:d2b-index-exact (cf. @lem:coble-monodromy-reverse-reduction and @prop:coble-discriminant-group). Hence neither satisfies (1)--(4). For the degree-two group the four nonzero isotropic orbits of sizes $2,120,135,270$ come from $G_\Co=P$ in @thm:coble-integral-lifting-fibre(4)(b) and @thm:coble-heegner-finite-orbits(2).

### Scope of the #658 regression reconciliation

The 25 originally marked obligations below are identified at published revision
[4cc0b135a9](https://github.com/dzackgarza/research/tree/4cc0b135a98e6207021e772fa8cf54f67a946270)
against the closure of [#658](https://github.com/dzackgarza/research/issues/658).
Module names omit the common prefix in tests/engineering/test_coble_658_*.py;
the marked case names omit test_. The right column records the live obligation
and the already established mathematical source or historical evidence owner.
Unmarked modules are included because the reconciliation also changed them.
The archived probe/transcript pairs themselves are unchanged.

| Module | Originally marked case (if any) | Reconciled obligation and owner |
|---|---|---|
| acceptance | item_1e_the_discriminant_half_is_decided | Item 1e: integral extension and spinor sign, actual stack vs invariant-marked group, class-moving swap; @thm:coble-strong-lifting, @prop:gamma-co-strong-lifting, @thm:gamma-co-is-the-stack-monodromy, @cor:coble-invariant-marking-monodromy. Original generator probe still distinguishes inclusion, exclusion and no data. |
| chain_index | the_chain_index_is_in_the_book | Index all 28 historical scripts, preserve their transcripts and verdicts, and point to this existing evidence chain. |
| class_orbit | the_class_reduction_is_recorded | Item 1f: explicit same-class witness and transporter; @thm:sterk-line-fibres and @thm:enriques-spinor-orbit-agreement. |
| conditional_corollary | — | Conditional lifting vs actual group and marked subgroup; @cor:coble-lifting-under-conjecture, @prop:gamma-co-strong-lifting. Historical conditional probe replayed against historical source. |
| cusp_parabolic | the_cusp_parabolic_record_is_on_a_page | 16 transvections with trivial discriminant action and nontrivial swap control; @lem:meridian-kernel. No geometric generation claim. |
| dichotomy | the_dichotomy_is_on_a_page | Actual groups have nontrivial action and degree-two four orbits; @thm:coble-heegner-finite-orbits, @thm:coble-integral-lifting-fibre, @thm:gamma-co-is-the-stack-monodromy; exact historical orbit computation. |
| enriques_monodromy_gap | the_enriques_monodromy_gap_is_on_a_page | Stable Enriques convention vs full AEGS25 group, historical citation-gap evidence; @def:gamma-co-groups and [@AEGS25, Definition 2.6]. |
| equivalent_forms | the_four_forms_are_on_a_page | Four equivalent kernel/fixed-class/fixed-cusp/index conditions; preceding existing-source comparison, @lem:coble-full-finite-image-root-lifts and @thm:coble-zero-cusp-count. Preserve exact arithmetic replay. |
| forward_half | the_forward_half_is_on_a_page | Stable positive containment for invariant-marked group, not universal unmarked or degree-two group; @cor:coble-invariant-marking-monodromy, @thm:gamma-co-is-the-stack-monodromy. |
| image_census | the_census_is_recorded_on_a_page | Item 1f: class census all 527 attained, bounded root search and exact transcript; @prop:cusp-map-surjective-on-classes. |
| image_residue | the_image_of_phi_is_recorded | Item 1f: root-orthogonality criterion, explicit witness and exact replay; settled stable orbit bijection @prop:cusp-map-onto-criterion, not an open image residue. |
| index_narrowing | the_index_form_is_on_a_page | Exact indices and group orders, not a hypothetical divisor; @rmk:gamma-co-stable, @prop:d2b-index-exact, @prop:coble-discriminant-group; replay order arithmetic. |
| induces_tension | the_tension_is_on_a_page | Historical induces-clause refuted, no smooth restriction, actual integral boundary VHS; @thm:normalization and @thm:coble-boundary-integral-vhs. |
| isotropic_separates | the_isotropic_reduction_is_on_a_page | Faithful action on 527 classes spanning 1024-element even-norm subgroup; existing @lem:coble-full-finite-image-root-lifts and exact original spanning computation. |
| kernel_exceeds | the_kernel_exceeds_record_is_on_a_page | 47 tested negative short-root reflections in the stable positive group; positive summand reflection in kernel outside positive group; @prop:kernel-exceeds-short-roots. No generation assertion. |
| meridian_lemma | — | Short-root reflection and Eichler transvection give trivial discriminant action; @lem:meridian-kernel, exact smallest-case arithmetic replay. |
| meridians_do_not_generate | the_refutation_is_on_a_page | Discriminant-moving swap prevents the two arithmetic forms generating either actual group; @lem:meridian-kernel, @cor:coble-lifting-under-conjecture. No claim about all geometric meridians. |
| no_stale_text | — | Withdrawn phrases and dated correction remain absent/preserved respectively; current divisor form @thm:normalization and current source owners. |
| nodal_pair | the_nodal_pair_monodromy_is_on_a_page | Computed -4 reflection moves discriminant; geometric local-loop comparison remains conditional @rmk:gamma-co-nodal-pair-proposal; actual group @thm:gamma-co-is-the-stack-monodromy. Check persistence of the classical classes and moved proposal text. |
| page_invariants | — | Existing relevant manuscript pages parse, have defined macros and resolvable references; multi-class div IDs counted; fix already dangling references rather than disable checks. |
| pointwise_criterion | the_pointwise_criterion_is_on_a_page | Pointwise fixing of invariant lattice implies trivial discriminant action by unimodular gluing; @cor:coble-invariant-marking-monodromy; actual unmarked group differs. Replay original substitution. |
| polarized_containment | the_consequence_is_on_a_page | Actual degree-two group is a subgroup of unmarked group; neither is in kernel; @thm:gamma-co-is-the-stack-monodromy and @cor:coble-lifting-under-conjecture, original swap control. |
| polarized_not_kernel | the_polarized_contrast_is_recorded | Integral discriminant-moving swap in actual degree-two group; @prop:gamma-co-images(3), @thm:gamma-co-is-the-stack-monodromy; replay exact swap. |
| pushoff_fails | the_pushoff_failure_is_on_a_page | Eleven distinct root lines are verified; invalid inference to nonclosedness is withdrawn, current proof uses locally finite arrangement and marked paths; @thm:gamma-co-is-the-stack-monodromy. |
| reflection_distance | the_distance_two_exclusion_is_recorded | Replaced false universal distance-two exclusion with exact bounded search record, 614 roots, 306 first-layer images, width 150, undecided verdict; @prop:cusp-map-onto-criterion supplies independent orbit result. |
| reflective_generation | the_reflective_generation_reduction_is_recorded | 2668 reflections, 200 transvections, 100 products in kernel, nontrivial swap control; @lem:meridian-kernel and @prop:kernel-exceeds-short-roots. Reflection index belongs to stable positive group. |
| source_census | the_census_is_on_a_page | Original 41-file, zero-candidate search and its bounded conclusion retained; no literature-wide absence assertion. |
| stabilizer_image | the_witness_class_is_recorded | Item 1f: explicit 28 elementary transporters, trivial discriminant action, sign absorbed; @prop:cusp-map-onto-criterion and @thm:enriques-spinor-orbit-agreement. |
| strong_reading_false | the_resolution_is_on_a_page | Smooth moduli excludes Heegner divisor, hence no smooth restriction; @thm:normalization, @thm:coble-boundary-integral-vhs. |
| surjects_on_classes | — | Exact 527-class bijection @prop:cusp-map-surjective-on-classes; original Enriques and Coble class counts replayed. |
| ten_transitivity | — | Item 1f: nonunimodularity refutes transitivity shortcut, @prop:ten-no-second-plane and actual Gram parity obstruction; settled @prop:cusp-map-onto-criterion and @thm:sterk-line-fibres. Register now records resolved orbit bijection. |

The other changed engineering file, book_pages.py, replays the historical
source-dependent probes in their pinned manuscript revisions and compares
the regenerated output to both the historical and current transcript.

The six unmarked failures in the first complete reconciled run were separate
from the marked obligations: test_the_pages_point_at_the_divisor_form and
test_every_reference_resolves had obsolete source references, while
test_the_page_states_one_f_at_the_strength_of_its_proof,
test_one_f_is_reduced_to_an_orbit_count_per_class,
test_the_eichler_criterion_is_unavailable_for_t_en and
test_the_register_states_the_class_level_answer_and_the_open_orbit_count
still required superseded text or an obsolete open-question row.
The replacement assertions use the current divisor, the resolved reference
owners, @prop:cusp-map-surjective-on-classes, @prop:cusp-map-onto-criterion
and @prop:ten-no-second-plane. They do not re-open the completed orbit question.

The removed test_the_register_tracks_both_residues required two open rows
that no longer exist at the cited revision. Its mathematical obligations now
belong to @thm:gamma-co-is-the-stack-monodromy, @prop:gamma-co-strong-lifting
and @prop:cusp-map-onto-criterion, with remaining geometric/sign questions
still in the register. The removed
test_the_register_row_states_the_criterion_and_not_a_claim required the
image question to remain open; that contract is invalidated by
@prop:cusp-map-onto-criterion and is replaced by the completed integral
correspondence check. The removed
test_the_register_states_the_class_level_answer_and_the_open_orbit_count is
replaced by test_the_register_states_the_resolved_orbit_bijection for the
same reason. The renamed test_no_page_asserts_the_false_universal_stable_equality
rejects the superseded conjectural equality in the actual unmarked setting.
The removed test_the_distance_two_exclusion_is_recorded is replaced by the
bounded-search test: the historical finite search did not establish the
claimed exclusion, and the current orbit bijection does not rely on it.

### Scope of the page-text reconciliation

The regression cases below quoted manuscript passages that later corrections replaced.
Each one keeps its recorded computation and now requires the statement and the proof that the
manuscript carries at present. The case names omit test_ and are the names before the
change, at published revision
[6de61774d0](https://github.com/dzackgarza/research/tree/6de61774d0); a case that is not
listed in one of these modules was not changed.

| Module | Case before the change | Reconciled obligation and owner |
|---|---|---|
| 760_acceptance | item_1_the_page_states_the_verdict, item_2_every_step_is_cited_at_a_printed_page, item_3_the_conjecture_is_corrected_not_proved, item_3_beneath_the_library_the_statement_is_unstatable, item_3_the_vacuity_claim_is_withdrawn_and_the_pair_named, item_6_the_object_is_defined, item_7_the_inequivalence_leg_and_its_bound, the_body_letter_of_route_b_and_the_comment_that_tightens_it, item_7_the_two_records_agree_on_what_is_open, item_7_the_mod_two_probe_is_one_sided_and_says_so, item_7_the_gent_family_is_named_by_the_call_that_fails, item_7_the_orbit_call_exists_and_its_family_is_refuted, open_questions_row_names_the_open_step | The retained root is a full marking by @thm:face-irrelevant-marking, and the arithmetic orbit partition by cusp is @thm:no-moduli-loss. @prop:coble-root-orbits-cusp-five replaces rmk:coble-root-orbits-cusp-five; @prop:coble-marking-class-is-heegner and @def:coble-additional-root-marking replace def:coble-marking-dictionary. The stable-pair half is open: @conj:no_moduli_loss, @qst:cusp-five-stable-pairs, @warn:coble-marking. |
| 780_arrangement_classes | the_classes_are_classified, the_ample_hypothesis_is_not_misused, the_generated_subgroup_stays_in_the_stable_group | Square $-8+2\sum n_i^2$, only the norms $-8,-6,-4,-2$; signature argument with no ampleness hypothesis; short-root reflections in the stable positive group, strictly larger arrangement; @lem:d2-arrangement-classes, @lem:d2-vanishing-reflections. |
| 780_dolgachev_kernel | the_lemma_cites_two_numbered_statements, the_lemma_says_why_the_reverse_is_out_of_reach, the_forward_inclusion_cites_it | Containment in the discriminant kernel by direct gluing in place of the citation, equality only modulo the sign; @lem:d2-monodromy-in-discriminant-kernel, @thm:gamma-co-is-stable. |
| 780_enriques_stabilizer | the_lemma_states_both_inclusions, the_reverse_inclusion_uses_the_complement_of_the_other_divisors, the_coble_locus_is_cited_by_number | The withdrawn identification of the monodromy with the Enriques stabilizer stays absent; $R_{\Gamma_\En}=\widetilde\Orth^+$ against the universal monodromy $\Orth^+(T_\Co)$; @prop:gamma-co-images, @thm:gamma-co-is-the-stack-monodromy, @lem:d2a-coble-moduli-quotient, @thm:gamma-co-sextic-group. |
| 780_labelled_index | the_cover_index_is_a_lemma, the_labeled_identification_is_the_inclusion_and_the_open_equality, the_withdrawn_enriques_route_cannot_return, the_sextic_theorem_uses_the_cover_index_not_the_labelled_theorem | Cover index by @lem:d2-local-system(4), integral index one or two over the projective equality, sign loop @prop:sign-is-a-loop-of-the-labelled-base, relative index $10!$. |
| 780_sextic_group | the_corollary_points_at_the_proved_identification | @cor:gamma-co-inclusions rests on @thm:gamma-co-is-stable and the stack monodromy; strict chain in @thm:gamma-co-sextic-group. |
| 780_torelli_citation | the_lemma_is_a_proved_statement_with_a_numbered_source, the_lemma_checks_the_hypotheses_of_the_citation, item_three_cites_the_lemma | Torelli citation [@DK13, Proposition 3.2] carried by @lem:d2a-coble-moduli-quotient, which took over the third item of @prop:coble-period-domain. |
| 780_vanishing_reflections | the_arrangement_is_computed_not_asserted, the_withdrawn_equality_cannot_return, the_meridian_step_is_not_overstated, the_arrangement_is_strictly_larger_with_an_explicit_root | The additional mirror has square $-4$ and replaces the isotropic vector; @lem:d2-vanishing-reflections. |
| 788_arithmetic_group_naming | no_page_identifies_the_monodromy_group_with_the_arithmetic_one, the_page_keeps_the_containment_and_the_question, no_prose_says_the_monodromy_group_is_the_restricted_stabilizer, no_page_infers_membership_in_the_monodromy_group, the_cusp_five_orbits_are_the_arithmetic_groups, no_page_infers_r_gent_from_the_full_stabilizer, no_page_reads_discriminant_triviality_as_monodromy_membership, root_reflections_are_split_by_the_square_at_552, no_page_asserts_non_membership_that_is_the_open_question, the_register_row_names_the_arithmetic_group_for_the_cusp_five_orbits, the_volume_sends_each_group_to_its_own_question | The question is answered: $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$, of index two in $R_{\gent}$; @thm:coble-monodromy-versus-enriques, @thm:gamma-co-is-the-stack-monodromy. The register keeps only the stable-pair half, @qst:cusp-five-stable-pairs. Membership in $R_{\gent}$ by preservation of both summands and in $\Gamma_{\Co,2}$ by a fixed oriented positive plane; the transporter printed on the page is multiplied out; @prop:coble-root-orbits-cusp-five, @prop:sterk-group-identification(2). |
| 797_comparison | the_functor_is_fully_faithful_with_the_stated_image, openness_is_not_claimed_without_a_citation | The same statement in the notation $S=X/\iota$; openness and density by @thm:coble-classical-substack-is-open-dense-and-proper. |
| 797_items34 | the_quotient_presentation_is_stated_with_its_hypotheses, item5_states_the_route_that_supplies_torelli, item5_deformations_are_9_into_12_and_not_onto, stack_transfer_keeps_the_inertia_comparison_open, item6_says_which_group_a_restriction_gives, item6_the_two_maps_and_what_each_does_to_the_local_system, reconstruction_of_the_coble_cover_from_the_period, the_monodromy_of_the_labelled_stack_is_the_marking_group, the_equality_is_a_conjecture_and_the_inclusion_is_what_is_proved, iota_is_settled_as_isotropy_not_loop, the_family_is_pseudo_ample_so_dol96_thm_3_1_applies, the_sign_reconciliation_names_both_moduli_problems, the_bad_locus_is_closed_and_the_coble_locus_is_its_complement, the_two_arrangements_are_distinguished, step_one_is_the_surjectivity_theorem_and_step_two_is_open, the_subclass_with_a_plane_model_is_named, the_labelled_equality_and_its_hypothesis, the_generic_group_is_the_global_group, the_assembled_theorem_lists_every_input_with_its_status, injectivity_comes_from_the_chamber_not_from_an_ample_class, the_picard_general_locus_is_the_complement_of_all_the_heegner_divisors, the_refuted_sentence_is_gone_and_the_case_split_is_a_remark, the_withdrawn_diagnosis_of_the_universal_property_is_gone, the_universal_property_is_proved_by_descent_to_a_manifold_chart, the_period_charts_do_not_decide_smoothness_and_algebraicity_stays_open, the_isomorphism_sheaf_is_representable_and_glued_on_the_whole_locus, the_atlas_is_analytic_and_does_not_assert_an_algebraic_stack, fppf_effectivity_is_not_inferred_from_base_change_stability, the_polarized_return_checks_each_descent_hypothesis, the_projective_return_is_one_statement_for_the_original_functor, the_deformation_claim_keeps_the_cover_and_does_not_assert_stack_smoothness, the_hodge_rank_claim_is_only_the_distinct_centre_case | The conditional period argument is replaced by the marked one: @thm:coble-torelli-for-pairs, @thm:coble-period-map-of-the-stack (bijection on isomorphism classes, not an equivalence of groupoids), @prop:coble-monodromy-is-the-marking-group, @thm:gamma-co-is-the-stack-monodromy and @thm:gamma-co-labelled-equality in place of the two conjectures; the pullback $e_0$ is nef and not ample while $j(M)$ has an ample class (@prop:d2a-family-is-pseudo-ample); algebraicity and smoothness by @prop:coble-cover-stackification-algebraic and @thm:coble-stackification-smooth-finite-type; fppf object descent is refuted, not only unproved (@lem:coble-moduli-functor-fppf). The coarse algebraic space over $\ZZ[1/2]$ and @qst:coble-projective-return stay open. |
| a20_acceptance | item1b_page_quotes_the_witness_the_transcript_prints, item1_pages_citing_the_open_form_are_updated, item1c_the_block_test_is_in_the_record_and_the_transcript_decides_it, item2b_the_direct_group_equals_the_heegner_one, item2_direct_group_is_defined_and_its_comparison_handed_on, item2b_the_chamber_subscript_stands_and_is_preserved, item2b_the_theorem_has_its_three_parts_and_its_scope, item3_geometric_entry_is_decided_by_the_direct_period_theorems, absorbed_d1_monodromy_maximality_is_b25_proved, absorbed_ri_names_the_input_that_would_settle_it, absorbed_inv_is_answered_by_the_theorem, absorbed_rel_is_the_splitting_question, absorbed_inv_names_the_member_where_it_holds, absorbed_pair_is_formulated_now_and_decided, open_items_a20_2_and_rel_are_not_claimed_decided, item2_the_higher_degree_wall_exists_so_the_count_does_not_suffice, open_items_name_the_input_they_wait_on, every_block_this_issue_added_is_cited_somewhere, item2_the_known_part_of_the_picard_lattice_at_the_test_member, the_report_holds_the_acceptance_item_by_item, every_record_path_the_pages_cite_exists, the_open_question_asks_about_the_group_the_proposition_computes, item2_the_difference_class_leaves_exactly_two_cases, item2_the_root_exclusion_does_not_decide_the_dichotomy, item2_the_dichotomy_s_indices_are_finite_by_the_rank_count, absorbed_ri_unrestricted_form_is_false, absorbed_rel_names_the_missing_operation, absorbed_rel_block_diagonal_section_leaves_one_query, item3_the_chamber_step_is_proved_against_its_counterexample | The comparison of the four groups is @cor:four-groups-decided for the four labels and @thm:chamber-subscript-image for the chamber of one member; the split-fibre member has a strictly smaller chamber-preserving image. The section modulo the short-root reflections is @cor:coble-rel-section. The known part of the Picard lattice at that member is glued by the anti-invariant class of square $-4$, not by a class of square $-8$. The Picard number of that member ($12$ or $13$) and the finite quotient of @qst:gamma-co-reflection-index remain open. |
| a28_acceptance | a1_the_image_is_stated_as_the_stabilizer_of_one_class, a1_the_theorem_stands_with_its_proof, a1_the_page_no_longer_needs_the_lifting_theory_it_named, a2_the_withdrawn_statements_are_named_as_withdrawn, a3_the_status_ledger_carries_the_new_state, a3_the_open_question_register_names_it | @lem:cusp-image-is-the-stabilizer-of-a-class and @thm:labelled-chamber-is-the-unpolarized-chamber describe cusp $2$ only; the other three cusps are @thm:coble-four-arithmetic-cusp-groups. The three withdrawn labels are declared and cited nowhere. |
| a29_acceptance | a1_the_page_states_both_halves_of_the_settlement, a2_no_page_anywhere_still_asserts_the_unique_correspondence, a2_the_research_statement_no_longer_asserts_the_unique_correspondence, a2_the_cusp_vectors_printed_on_the_diagram_page_are_the_library_ones, a2_the_pages_this_issue_owns_and_the_research_report_use_only_defined_macros | @thm:coble-zero-cusp-sterk-two(2), (3) state the lattice half and the chamber half. A superseded first-person sentence of the research statement is the author's to revise under STMT-03, and its collaborator note states the correction. The macro check reads the manuscript text, without raw LaTeX spans and row ends. |
| a2_acceptance | a1_fibre_identity_and_the_plane_cusps, a1_the_plane_rows_report_the_two_kernel_groups, a1_the_plane_rows_record_is_archived, a2_every_gamma_co_equality_is_named_with_its_base, a2_the_four_groups_are_named_with_their_rows, a3_subgroup_hypothesis_is_the_row_s_group, a3_no_unconditional_identity_of_the_monodromy_and_arithmetic_groups, a3_no_integral_orbit_count_from_a_finite_containment, a3_the_fibre_hypothesis_is_the_row_s_double_coset_count, a6_kernel_incidence_row_is_not_claimed_returned, a7_rows_are_records_and_the_card_is_owned | The universal group is $\Orth^+(T_\Co)$ and $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The plane rows are @thm:coble-plane-orbit-counts and @rmk:coble-plane-incidence-rows, and the kernel incidence rests on the integral transporters named in @rmk:coble-plane-incidence-row-provenance. |
| a36_acceptance | the_withdrawn_counterexample_is_not_back, the_proportionality_probe_reproduces_its_record, the_locus_probe_reproduces_its_record, what_the_unigonal_restriction_gives, the_f2_argument_does_not_transfer_to_the_k_one_cusps, the_f2_cusp_is_the_refinement_case, the_semifan_is_determined_on_one_chamber_whatever_the_half, the_page_says_w_is_the_coarsening_half_of_the_dichotomy, the_recognizability_inventory_reproduces_and_names_the_gap, the_lemma_is_proved_from_the_published_sources, the_two_questions_are_reduced_to_one_inventory, no_bound_on_the_search_delivers_the_chamber, the_two_blockers_of_the_open_rows_are_what_the_records_say, a_recognizable_divisor_failing_the_coarsening_is_exhibited, the_citations_and_the_open_status_carry_their_printed_pages, the_wall_criterion_is_on_the_page, the_k_one_two_cusps_are_the_survivors_and_nothing_printed_decides_them, the_coble_pair_semifan_table_merges_no_walls, the_register_row_records_where_the_question_now_stands, the_dissertation_states_what_is_known_beyond_d_one, the_p_greater_one_cusp_lattice_record_reproduces_and_the_page_states_it, the_unigonal_locus_meets_only_the_p_one_cusp, the_k_greater_one_comparison_group_is_not_a_lattice, the_k_greater_one_comparison_fan_is_not_a_prism, the_p_greater_one_cusp_shares_a_one_cusp_with_the_unigonal_one, the_mirror_trace_step_does_not_claim_the_lattice_has_no_minus_four_vector | The page decides the $F_2$ comparison by @lem:rcop-refinement-criterion on the unigonal hyperplane only; the full semifan off that hyperplane remains open. @rmk:recognizable-gap proves the section-and-fibre divisor recognizable by an equality of divisors at $d=24m-1$, not by proportionality. The register and the dissertation cite the counterexample, the constraint and the question, not every cusp lemma. The recorded probes are kept; the proportionality probe had the Yau--Zaslow number of the wrong genus ($24$ for $n_1=324$) and is corrected, with the same decision. |
| a667_lifting_citations | item1_the_morphism_chain_page_cites_the_theorem_at_the_count | The count is used for the $527$ stable line classes and cites @thm:coble-integral-lifting-fibre there. |

## Possibly missing content

- [[450-scattone|Scattone boundary analysis]] carries
  the Scattone boundary analysis only for $F_2$, where it lists the four
  lattices of the genus $G(1)$ containing $A_{17}$. Working notes in the old
  dissertation tree also carried the parallel analysis for $F_4$, where
  $N \cong D_7$: the seven Niemeier lattices containing $D_7$

  $$\tilde E_8^{3},\ \tilde E_8 \oplus \tilde D_{16},\ \tilde E_7^{2} \oplus \tilde D_{10},\ \tilde D_{12}^{2},\ \tilde D_8^{3},\ \tilde D_9 \oplus \tilde A_{15},\ \tilde E_6 \oplus \tilde D_7 \oplus \tilde A_{11}$$

  and their orthogonal complements, giving nine possibilities, among them
  $\tilde D_{17}$, $\tilde D_{12} \oplus \tilde D_5$,
  $\langle -4 \rangle \oplus \tilde D_8^{2}$,
  $\tilde A_1^{2} \oplus \tilde A_{15}$, and $\tilde E_6 \oplus \tilde A_{11}$.
  The list displayed is the one the working notes carried. It is unsettled, and a revision of
  this note that replaced one of its items was wrong to do so; the list as it stands is neither
  verified nor known to be complete.
  Counting subdiagrams of one fixed simple-root diagram does not enumerate root embeddings: in
  the model of $E_8$ whose roots are the $\pm e_i\pm e_j$ and the half-spinors, the simple roots
  $e_1-e_2,\dots,e_6-e_7,e_6+e_7$ generate a $D_7$ inside the coordinates $1,\dots,7$, so $E_8$
  does contain $D_7$, although $D_7$ is no subdiagram of the standard $E_8$ diagram.
  Nor is $D_7$ an orthogonal direct summand of $D_n$ in the coordinate block: $D_7\oplus
  D_{n-7}$ has index $2$ in $D_n$, since $D_n$ imposes one parity condition on the whole
  coordinate vector and that block imposes two, so the gluing has to be kept and primitivity
  checked rather than assumed.
  Both points were got wrong in the previous revision of this note, which therefore does not
  correct the list either: which lattice-theoretic condition on a Niemeier lattice these seven
  items are meant to satisfy is still to be read off Scattone's construction, and until it is,
  the degree-$4$ case is open and no replacement list should be quoted.
  What the certified degree-2 data now says about the shape of the condition.  The four
  boundary lattices computed from the source presentation are one genus: rank 17, signature
  (0,17), even, determinant -2, discriminant module Z/2.  The sentence above, that the four are
  "the four lattices of the genus G(1) containing A_17", is therefore the kind of statement the
  degree-4 case needs -- a genus plus a root lattice contained with finite index -- and not a
  list of complements.  It is not yet reproduced for degree 4: the genus of the corresponding
  T_8 quotient and the root lattice whose containments enumerate the cusps would have to come
  from Scattone's ch. 5-6, which have not been read, and the seven-item list above should not be
  quoted until they are.
  The degree-4 condition has an accessible primary source, and the attribution is to
  Laza--O'Grady directly: *GIT stability of K3 surfaces of degree 4*, arXiv:1801.04845, Appendix A.
  Their Sec. 2.1 sets Lambda_N = U^2 + D_{N-2}, with D_N the negative definite Dynkin lattice and
  D_1 the rank one lattice with generator of square -4 (the family's low-rank convention, not one
  of the root types below), and F(N) = Gamma(N)\D^+(N) with Gamma(N) = O^+(Lambda_N) unless
  N = 6 mod 8, where Gamma(N) is a subgroup of index 3 in O^+(Lambda_N).  So n = 17 in Corollary
  A.5 and Theorem A.6 is N = 19 and Lambda_19 = U^2 + D_17, of rank 21; a rank two isotropic J
  leaves J^perp/J of rank 21 - 4 = 17.  Corollary A.5 identifies the image of alpha_N with the
  lattices in the genus of D_{N-2}; Theorem A.6 says a lattice in the genus of D_n (1 <= n <= 18)
  is determined by its root sublattice and lists them -- for n = 17 nine of them: D_17,
  D_9 + E_8, D_12 + D_5, D_3 + (E_7)^2, A_15 + D_2, A_11 + E_6, (D_8)^2, D_16, (E_8)^2 -- and,
  when the root sublattice has rank one less than the lattice, the lattice is an overlattice of
  R(M) + D_1.  Remark A.7 credits the cases n = 17, 18 to Scattone [Sca87, Sec. 6.3] and Camere,
  the method being the embeddings of D_k into the Niemeier lattices, tabulated in Table 9;
  Theorem A.12 and its table count the Type II components.

  It applies to the manuscript, and that is a computation rather than an inference.  The
  manuscript's convention is T_{2d} = <-2d> + U^2 + E8^2 of rank 21, so degree 4 means 2d = 4 and
  T_4 = <-4> + U^2 + E8^2.  `t4_is_lambda19.py` checks on the maintained baseline that
  T_4 is isometric to Lambda_19 = U^2 + D_17: is_isometric returns True, both being even of rank
  21, signature (2,19), determinant -4 and discriminant module Z/4.  Hence Corollary A.5 and
  Theorem A.6 do classify the rank-17 quotients in the degree-4 case, and the seven-item
  Niemeier list with its nine complements in the working notes is Theorem A.6(9) -- the nine
  lattices above, each named by its root sublattice, with D_1 = <-4> entering only the
  overlattice clause and not the list itself.

  An earlier version of this note got the indexing wrong (writing Lambda_18 = U^2 + D_16 for
  n = 17), called the case hyperelliptic degree 4 on the strength of the source's own summary
  sentence rather than its moduli definition, identified degree 4 with T_8, and called the
  difference a change of polarization.  All four were wrong; the determinant comparison alone
  settles that the n = 18 lattice is not T_4, and the isometry above settles that the n = 17 one
  is.  The count, and the two things it is a count of.  Laza--O'Grady's Sec. A.3 defines, for J in
  I_2(Lambda_N) -- rank two *saturated* isotropic -- the map alpha_N from their group's orbits,
  tilde Gamma^xi_N \ I_2(Lambda_N), to isomorphism classes of negative definite lattices of rank
  N - 2, by [J] -> [J^perp/J]; this is well defined because tilde Gamma^xi_N < O(Lambda_N) and
  O(Lambda_N)-equivalent J give isomorphic quotients.  Proposition A.4 gives the dichotomy for
  saturated J: either Lambda_N -> Hom(J, Z) is surjective, in which case J sits in U + U and
  J^perp/J lies in the genus of D_{N-2}, or its image has index two, in which case J sits in
  U + U(2) and J^perp/J is even, negative definite and unimodular -- and the second case cannot
  occur when N is not 2 mod 8.  Proposition A.11 says alpha_N is injective for N not 6 mod 8
  (with N = 14 the one exception), and Theorem A.12 draws the consequence: for N not 2 mod 8 the
  Type II components are uniquely labelled by the lattices in the genus of D_{N-2} listed in
  Theorem A.6.  For N = 19, which is 3 mod 8, all of that applies, so there are exactly nine Type
  II components, in bijection with the nine lattices.

  Two distinctions have to survive that sentence, and both are now settled rather than noted.
  First, nine quotient-lattice classes is not the same statement as nine orbits of primitive
  isotropic planes under an arbitrary group: it is nine orbits for the group the source's period
  space is divided by, and the bijection with lattices is Proposition A.11's injectivity.  Second,
  the two groups are read from their definitions and compared, not matched by name.

  The definitions, from the sources.  AET (arXiv:1903.09742, Sec. 3A, p. 15) take Gamma_{2d} to be
  the spinor-norm-one subgroup of the stabilizer of h in O(Lambda_K3).  The chapter's sentence had
  dropped the spinor condition and read "the intersection of the original orthogonal group with the
  subgroup stabilizing h", which is a different, larger group; it is corrected in
  sections/1-part-combinatorial/3-chapter-enriques-k3/450-scattone.md to the source's definition,
  and the group itself is not redefined anywhere.  Laza--O'Grady's degree-four period space is the
  quotient by the *stable* orthogonal group: eq. (2.1.2) of arXiv:1607.01324, p. 27, reads
  O~^+(Lambda_19)\D^+ = F(19), which was read in the source and not taken from a summary; for
  N = 19,
  which is odd and 3 mod 8, their Gamma^xi_19 equals O^+(Lambda_19) with no index-3 case (ibid.
  Def. 1.1.2, Def. 1.2.1, Prop. 1.2.3, pp. 9-10), and the same proposition places the stable
  orthogonal group in O^+ with index two, the quotient generated by -id, which acts trivially on
  the projective domain.

  The bridge, proved.  Let Lambda = Lambda_K3, h primitive of square 2d > 0, T = h^perp.  These do
  not split integrally -- Lambda versus Zh + T has index 2d and determinant (2d)^2 against the
  unimodular determinant 1, and the certificate reproduces the mismatch for d = 2 -- only over Q;
  the integral statement is a gluing, treated in full in the paragraph on the splitting below, and
  the extension criterion used here is the one proved there: an isometry of T extends to Lambda
  fixing h exactly when it acts trivially on A_T.  With that, restriction rho: Stab_{O(Lambda)}(h)
  -> O(T) is injective, an isometry fixing h and acting trivially on T being the identity, and its
  image is the discriminant kernel O~(T) = ker(O(T) -> O(A_T)).  (ii) The spinor norms agree:
  g = id_{Qh} + g|_T on Lambda_Q, a factorization of g|_T into m reflections is one of g, and the
  multiplier c enters both the same way, so sn_Lambda(g) = sn_T(g|_T) under either normalization;
  and g preserves each component of the period domain exactly when g|_T does, since h is positive
  and the positive 3-space of Lambda_Q is Qh plus the positive 2-space of T_Q.  Hence

      Gamma_{2d} = {g in O~^+(T_{2d}) : sn_T(g) = 1},

  and the spinor norm has to be the one AET's period-group definition uses.  Gritsenko--Hulek--
  Sankaran, Abelianisation of orthogonal groups, Sec. 1 p. 3 [@GHS08], distinguish two objects:
  O^+ = ker(sn_R), the kernel of the *real* spinor norm, and O' = SO cap ker(sn_Q), the intersection
  of the special orthogonal group with the kernel of the *rational* one, with sn_K of a reflection
  given by [-r^2/2] in K^times / (K^times)^2.  These are different groups and the rational kernel
  need not have index at most two -- an earlier version of this note assumed it did, and that is
  withdrawn.  AET ask for the spinor-norm-one subgroup of the stabilizer, in the same breath as
  saying that the period domain is a component associated to O^+(2,19); under the real normalisation
  O^+ *is* that kernel, so the condition is the component condition, and
  ker(sn_R) cap O~^+ = O~^+ by definition.  Hence

      Gamma_{2d} = O~^+(T_{2d}),

  not merely a subgroup of index at most two: the isometry of the stabilizer of h is in Gamma_{2d}
  exactly when its restriction to T_{2d} lies in the stable orthogonal group.  The same reading is
  what Laza--O'Grady's Prop. 1.2.3 records, where -1 lies in Gamma^xi for every N and -1 lies in
  O~ only when N is even, so that for N = 19 odd the centre generates O^+/O~^+ and sits inside
  O^+, not outside it.

  The transport is canonical, which is what makes "under the retained isometry" unambiguous.  O~ is
  the kernel of the map to the discriminant module; an isometry T_4 -> Lambda_19 carries that
  module and its quadratic form to the other side (both are Z/4 here, printed by
  computations/reports/t4_group_comparison.py), so it carries one discriminant kernel onto the
  other, and different isometries give the same subgroup of O(Lambda_19).  The certificate retains
  the isometry decision and does not print a matrix: the witness search is unavailable on this
  image, because Lattices.isometry_to() imports sage-indefinite-port, whose import of
  dzack_research.preamble.categories fails against the preamble checkout the image carries.

  The splitting, correctly stated.  Lambda_K3 is unimodular and h is primitive of square 2d > 0,
  so Lambda_K3 and Zh + T_{2d}, with T_{2d} = h^perp, are *not* equal: det(Zh + T_{2d}) = -(2d)^2
  in signature (3,19), of absolute value (2d)^2, and the index is 2d, against the unimodular
  determinant +-1; the certificate reproduces the mismatch (T_4 has determinant -4 and Zh the
  determinant +4, while Lambda_K3 is unimodular).  What holds is an orthogonal decomposition over Q, Lambda_QQ = Qh + T_{2d,QQ}, and
  integrally a finite-index gluing: A_{T_{2d}} = Z/2d = A_{Zh}, and Lambda_K3 is obtained from
  Zh + T_{2d} by adjoining the graph of an anti-isometry gamma: A_{Zh} -> A_{T_{2d}} of discriminant
  forms.  An isometry g of Lambda_K3 fixing h restricts to T_{2d}, and an isometry g_T of T_{2d}
  extends to Lambda_K3 fixing h exactly when g_T x id on A_{T} + A_{Zh} preserves that graph.  The
  graph is the image of gamma, so it is preserved exactly when g_T o gamma = gamma, and gamma is an
  isomorphism onto A_T: hence g_T is the identity on A_T.  (No appeal to the automorphism group of
  Z/2d is made or needed -- that group is {+1, -1} only for 2d = 4, 6 and a few others, and is
  larger for 2d = 12, so a claim phrased through it would have been false as stated.)  So the image
  of restriction is exactly O~(T_{2d}) = ker(O(T_{2d}) -> O(A_{T_{2d}})), the discriminant kernel
  and not the whole of O(T_{2d}); no splitting was needed for this, only the gluing.

  The spinor norm and the component.  For g with g(h) = h, g = id_{Qh} + g|_T on Lambda_QQ, a
  factorization of g|_T into m reflections is one of g, and the multiplier enters both sides the
  same way, so sn_Lambda(g) = sn_T(g|_T); and g preserves D^+ exactly when g|_T does, since the
  positive 3-space of Lambda_QQ is Rh plus the positive 2-space of T_QQ.  AET (Sec. 3A) define
  Gamma_{2d} as the spinor-norm-one subgroup of the stabilizer of h, in the same breath as calling
  the period domain a component of a domain associated to O^+(2,19); in the normalisation
  Gritsenko--Hulek--Sankaran fix [@GHS08, Sec. 1], O^+ *is* the kernel of the real spinor norm, and
  their sn_K of a reflection is [-r^2/2].  With that, ker(sn_R) cap O~^+ = O~^+ by definition, and

      Gamma_{2d} = {g in O~^+(T_{2d}) : sn_R(g) = 1} = O~^+(T_{2d});

  the rational object O' = SO cap ker(sn_Q) is a different subgroup and is not compared with the
  real component character anywhere here.  In particular a (-2)-root reflection has
  [-r^2/2] = [+1], so it lies in every kernel under discussion, which is the point of GHS's
  normalisation.

  Which reflections are in the discriminant kernel, measured.  For a *primitive* r, rho_r fixes A_L
  exactly when |q(r)| = 2, as the arithmetic above shows; measured through the owner's morphism
  isometry.discriminant_morphism() with Lattices.stable_orthogonal_group() as the kernel, the
  (-2)-root a_1 of Lambda_19 is in the kernel, a_16 + a_17 of square -4 is not, -1 on one hyperbolic
  summand is, the uniform -1 on H = U + U is, and the generator of T_4's <-4> summand is not.  The
  earlier claims that a (-4)-vector of even divisibility is a witness, and that the (-2)-root lies
  outside the kernel, are both withdrawn: the first is false, the second came from a transposed
  contragredient in my own test file.  The primitivity hypothesis is not decorative -- r = 2a with
  a^2 = -2 gives the same reflection as a while |q(2a)|/2 = 4 -- and the library's reflection()
  refuses r = 2a because it tests the scalar coefficient.  A minimal reproduction and the exact
  contract are in computations/reports/se_reflection_nonprimitive_repro.py: the published contract
  says the reflection exists exactly when the scalar is integral, which is false for non-primitive
  root, so the defect is a false negative and belongs to sage-extensions; the fix is either to
  state the contract for primitive root or to test the image rather than the scalar.  Nothing here
  works around it.

  The orbits, in both quotients, and then the count.  Let I_2 be the set of rank-2 saturated
  isotropic sublattices.
  (i) O~^+ inside O^+.  The centre -id lies in O^+(Lambda_19) -- the positive plane is two
  dimensional and det on it is (-1)^2 = +1 -- and not in O~(Lambda_19), since A_{Lambda_19} = Z/4
  and -1 acts on it non-trivially.  It maps every sublattice onto itself as a set, so it fixes each
  J in I_2 setwise; hence Stab_{O^+}(J) meets O^+ \ O~^+ and, by Laza--O'Grady's Remark A.9
  [@LO21], the fibre of O~^+\I_2 -> O^+\I_2 is a singleton: the two groups have the same orbits.
  (ii) The O/O^+ component quotient.  This is the step the centre does not supply.  Lemma A.10(1)
  [@LO21] states that for every J in I_2(U + U) there is an element of O(U + U) \ O^+(U + U) fixing
  J; with Prop. A.4 writing Lambda_19 = H + L, H = U + U, such an element extended by the identity
  on L is an isometry of Lambda_19 outside O^+ fixing J, and it lies in O~(Lambda_19) because H is
  unimodular and it acts identically on L, where the discriminant lives.  The concrete instance is
  -1 on ONE hyperbolic summand with +1 on the other and on L: measured, it fixes J = <e_1, e_2> as
  a sublattice, lies in the stable group, has -1-eigenspace of signature (1,1) so det on the
  positive plane is -1, and its spinor character is c^2 * 2 * (-2).  So O-, O^+, O~- and O~^+-orbits
  on I_2 are one and the same set of orbits.
  (iii) The count.  For N = 19, Prop. A.11's injectivity and Cor. A.5 give the image of alpha_19 as
  the genus of D_17, and Theorem A.12 with Table 8 gives nine Type II components; A.6(9) lists the
  nine by root sublattice -- six of rank 17 (D_17, D_9 + E_8, D_12 + D_5, D_3 + (E_7)^2,
  A_15 + D_2, A_11 + E_6) and three of rank 16 (D_16, (E_8)^2, (D_8)^2), which complete to rank 17
  as overlattices of the root lattice plus D_1 = <-4>.  Hence there are nine orbits, and by the two
  steps above they are the orbits of Gamma_{2d} as well.

  The next open gap, named and not yet done.  The nine labels of Theorem A.6(9) are quoted from the
  source and have not been constructed here.  Remark A.8 prints the construction: the lattices of
  the genus of D_n other than D_n itself are index two overlattices of D_a + D_b (a + b = n) given
  by adjoining the norm -4 vector named by an order two isotropic subgroup of A_{D_a} + A_{D_b} --
  H = <(xi_a, xi_b)> always gives D_n, and for special pairs the source writes out
  H = <(alpha_a, alpha_b)> and H = <(alpha_12, xi_b)> with their glued vectors.  Carrying that out
  for the nine, and checking rank 17, evenness, negative definiteness and the discriminant form
  against D_17, is work unit #721; nothing above depends on it beyond the citation of A.6,
  and the chapter says as much.

  What is claimed, and what is not.  The degree-four space has nine Type II boundary components,
  labelled by the nine lattices in the genus of D_17, and the same nine are the Gamma_{2d}-orbits of
  primitive isotropic planes: the count is not conditional and no index-two refinement survives.
  Withdrawn in the course of this: that the comparison was the open step; that Gamma sat in the
  discriminant kernel with index at most two; that a rational squareclass should be compared with a
  real component character; that the central -id lies outside O^+; that a (-4)-vector can be a
  witness; and the plan of settling anything by a search over gluings.  The isometry T_4 = Lambda_19
  is a change of coordinates, never a change of polarization.

  The general cusp mechanism corrected, and two chapter statements retired.  The section claimed
  that cusp enumeration reduces to isotropic subgroups of the discriminant group A_{T_{2d}}.  At
  d = 1 it does not: A_{T_2} = Z/2, and its non-zero element is not isotropic -- the retained form
  D.q, evaluated in D.quadratic_value_module() = Q/2Z, does not vanish on it -- so {0} is the only
  isotropic subgroup, one class, while the Baily-Borel boundary of F_2 has four 1-cusps
  (AET Sec. 3B).  What classifies the orbits is the quotient lattice J = I^perp/I together with the
  gluing of J back into T_{2d}; at d = 1 the four quotients are pairwise non-isometric, and at
  d = 2 nine classes in a single genus give nine orbits (Prop. A.11 injectivity), so neither the
  discriminant group nor the genus is the classifier.  The splitting that makes J = L and
  A_{T_{2d}} = A_L is Prop. A.4's and is quoted only inside its hypotheses (Lambda_N = U^2 +
  D_{N-2}, 3 <= N, I a rank two saturated isotropic sublattice, case (1) surjectivity, second case
  excluded for N not 2 mod 8); in this book it is used only for T_4 = Lambda_19 with
  19 = 3 mod 8.  The chapter now says that.  The second retirement is the Type III
  sentence: the Baily-Borel stratum at a 0-cusp is a point (AET Sec. 3B), and eta^perp/eta for a
  primitive isotropic line has rank 19 and signature (1,18), which is not a Type IV signature, so
  no period domain is attached to it; the boundary point, the weight-two Hodge structure on the
  graded piece, and the toroidal data (which at a Type III cusp is nothing) are now kept apart in
  the chapter, with a correction made in turn: the Type III point has no Baily-Borel stratum of
  positive dimension, but it does carry fan data, and AET construct it -- for a 0-cusp I the lattice
  I^perp/I has signature (1,18) and the fan is supported on the rational closure of its positive
  cone (Sec. 3C), realised for the unique 0-cusp of F_2 as the Coxeter fan (Sec. 4A, 4C).  The
  earlier sentence in this note that the toroidal data at a Type III cusp is "nothing" was wrong and
  is withdrawn, and so is the sentence that replaced it, that the 0-cusp contributes no divisor:
  rays of the fan inside the open positive cone give toric divisors over the Type III point, and
  the null rays are the ones whose strata the open set V_I does not fully contain (AET Sec. 3C),
  the strata themselves being AET's torus quotients of elliptic subdiagrams and j-line fibre
  products of maximal parabolic ones (Prop. 4.13).  Both facts are computed in
  computations/reports/cusp_mechanism_audit.py, and that certificate was itself rewritten twice.  The object is the formed finite module
  D = T.discriminant_quadratic_form(), which is A_L *with* its quadratic form; D(x) coerces an
  element and is not the form, so the value is D.q(x), with values in D.quadratic_value_module()
  (QQ/2Z here, Nikulin's convention mod 2Z, nothing hand-divided), and isotropy is asked of the
  same object through D.isotropic_elements().  Earlier versions counted the 21 module generators of
  the embedding as elements, hand-divided a Gram entry, and called the module as if it were the
  form -- mistakes of mine as consumer, not library defects -- and those versions are retired.  Laza--O'Grady's Prop. A.4 is quoted in the chapter
  only inside its own hypotheses (Lambda_N = U^2 + D_{N-2}, 3 <= N, I a rank two saturated
  isotropic, case (1) surjectivity, excluded second case for N not 2 mod 8), and only for the
  degree-four case, where T_4 = Lambda_19 and 19 = 3 mod 8; it is not asserted for a general T_{2d}.

  The Sterk construction has been run against the five subsections, on the shared image with its
  OCI environment (JULIA_DEPOT_PATH=/root/.julia:/opt/julia-depot:) and the canonical
  sage-extensions, and its transcript is kept at computations/reports/sterk-cusp-diagrams-run.txt.
  It works through five named isotropic representatives and, for each, the roots of
  v^perp/Zv and the maximal parabolic subdiagrams:

    v = e                    12 roots    9 maximal parabolic subdiagrams
    v = e'                   10 roots    2
    v = e' + f' + abar_8     12 roots    4
    v = 2e' + f' + abar_1    11 roots    5
    v = 2e + 2f + abar_1     14 roots   13

  What that does and does not settle for the chapter's claims.  The subdiagram arithmetic is
  reproduced with its named representatives, so the *structures* behind the ray counts are now
  machine output rather than assertion.  But the chapter's counts are 4/4, 2/8, 3/15, 4/12, 5/17
  (Type II/III in the Coxeter compactification), and matching those to the five rows above is not
  a lookup: the counts are orbit counts under the diagram's symmetries rather than counts of
  subdiagrams, and that reduction had to be done at all five cusps.  The Type III side of it was
  got wrong here, and the sentence that stood in this place is corrected: those rays are not among
  the maximal *parabolic* subdiagrams at all -- they are the elliptic subdiagrams of rank 9, as the
  rank-9 paragraph below records.  The nine maximal parabolic subdiagrams of v = e and their four
  orbits (E8, E7 + A1, D8, A7 + A1) are cusp 1's four Type *II* rays; its Type III rays are a
  separate four, elliptic.

  Nor is the correspondence
  between the manuscript's five cusps and Sterk's five representatives yet written down: the
  manuscript distinguishes cusp 1 by the label (10,10,0) and the others by (10,8,0), which does
  not by itself order them.

  The reduction is done on the maintained API's labelled action on the original vertices
  (G.add_vertices(range(n)) first, so no source root is only a partition member; vertices carry
  their norm through the partition, edges their labels; algorithm="sage" named explicitly, since
  this image's default Bliss backend segfaults on the smallest input).  It verifies the Type II
  counts and says nothing yet about the Type III ones:

    representative                roots  |Aut|  parabolic orbits  manuscript Type II
    3.3.7   v = e                 12     4      4                 4     verified
    3.3.9   v = e'                10     1      2                 2     verified
    3.3.10  v = e' + f' + abar_8  12     2      3                 3     verified
    3.3.11  v = 2e' + f' + abar_1 11     2      4                 4     verified
    3.3.12  v = 2e + 2f + abar_1  14     8      5                 5     verified

  A claim of "Type III does not reproduce" was made here and is withdrawn.  It came from a
  selection error, not from the manuscript: v^perp/Zv has signature (1,9) and rank 10, and by
  AET's Theorem 4.3 the cone dimension is the ambient rank minus the elliptic rank, so a Type III
  *ray* (dimension one) needs elliptic rank 10 - 1 = 9, while rank 8 counts two-dimensional cones;
  parabolic rank 8 stays right for the Type II rays.  The numbers I compared (35, 45, 84, 65, 88
  against 4, 8, 15, 12, 17) were therefore orbits of the wrong-rank subdiagrams, and the agreement
  between my two readings was tautological besides: the local maximal_elliptic(M, rank=8)
  discarded subsets larger than 8 before testing maximality, so "rank exactly 8" and
  "inclusion-maximal within rank 8" were the same set by construction and tested nothing.

  The local checker is retired.  The Type III count is taken from the owner's enumeration instead,
  maximal_elliptic_subdiagrams(connected=False), which is maximality by inclusion with no rank cap,
  and its vertex sets are acted on by the labelled automorphisms of the diagram rather than by the
  coarser Coxeter-order group of the owner's own orbit methods.  Removing the local rank cap did
  not by itself fix the count, because maximality by inclusion is still not the right *selection*
  at these cusps: the maximal elliptic subdiagrams occur in two ranks, and the chapter's Type III
  rays are only those of rank 9.  For the five cusps in Sterk's order the owner returns
  44, 9, 34, 29 and 132 maximal elliptic subdiagrams, of which 30, 1, 5, 8 and 30 have elliptic
  rank 8 and 14, 8, 29, 21 and 102 have rank 9.  A Type III *ray* needs rank 9 because
  v^perp/Zv has rank 10 and signature (1,9) and the cone dimension is the ambient rank minus the
  elliptic rank (AET, Thm 4.3); a rank-8 elliptic subdiagram spans a two-dimensional cone and is
  not a ray.  So the mixed-rank orbit counts 15, 9, 18, 17 were that selection error, not a
  contradiction of the chapter, and the run that produced them
  (computations/reports/sterk_owner_subdiagrams.py, background job jmvx3lwga) is superseded; it
  stopped at the fifth cusp and its output is kept as it stood.

  With rank 9 selected the counts are 14, 8, 29, 21, 102 subdiagrams and 4, 8, 15, 12, 17 orbits
  under the labelled action, which is the chapter's list exactly, at all five cusps and in all
  five entries.  That is computations/reports/sterk_type_iii_rays.py with transcript
  sterk_type_iii_rays-run.txt, and it runs on the maintained rooted diagrams
  (Sterk.diagrams(), vertices r_0..r_{n-1}) as well as on the reconstruction's own root family,
  the two being carried into one another set for set.  The enumeration is also cheap now:
  sage-extensions 6ce8cdeb2b6d579c766f30f41811f482d333ae3c decides inertia and maximality on
  vertex sets and constructs only the survivors, so the five diagrams take tens of seconds where
  building every induced diagram took about half an hour.

  The semifan and irrelevant-subgroup statements, audited against the *retained figure
  numbering* -- which is not the Sterk script's a-indexing and had to be found first.  The diagram
  objects live in the pandoc configuration, not in this repository:
  figures/objects/coxeter/sterk-cusp-{1,3,4,5}.tikz and vinberg-10-8-0.tikz in the .pandoc
  checkout, drawn through styles/macros/tikz/constructors/dzg-coxeter.tex.  Each states its
  provenance and its numbering: "Roots: dzack_research.preamble.sterk, Sterk.sterk_roots()[Sterk_k],
  the folds of the (18,2,0) roots under J_k ... Root i is the (i+1)-th root there and is labelled
  r_i, as in 900-five-cusps.md".  So the manuscript's r_i is the object's root i, and the objects
  also fix the correspondence: cusp 1 is "Sterk 1991, diagram I", cusp 3 diagram III, cusp 4
  diagram IV, cusp 5 diagram V, and vinberg-10-8-0 is "the Coxeter diagram of the 0-cusp eta_2
  (Sterk's diagram II)".

  The exact label correspondence, from the canonical ordered root family.  The objects are the
  pinned pandoc configuration, pandoc-config@a84f0becc5b777cf193b1ca6466cd4922556f5fa, and they
  read their roots from the maintained library rather than from the archived preamble:
  sage-extensions/src/sage_extensions/sterk.py:240-281.  That block orders the five configurations
  explicitly and, zero-based, gives

    Sterk_1  r_9  = v_21                    r_10 = v_22
    Sterk_3  r_10 = orbit_sum(v_20)         r_11 = orbit_sum(v_18)
    Sterk_5  r_12 = v_21                    r_13 = v_22

  with orbit_sum the folded orbit sum used for the two Sterk_3 roots; an earlier version of this
  note called it reflect, after the archived preamble, and that name is wrong for the maintained
  source.  So the pairs the manuscript names are particular roots of these ordered configurations:
  (v_21, v_22) for cusp 1, (orbit_sum(v_20), orbit_sum(v_18)) for cusp 3, (v_21, v_22) again for
  cusp 5.  The assets mark exactly those index pairs with the infinity weight -- cusp 1 "8-9-10-11
  bold (inner products 4)", cusp 3 \coxeteredges{infinity}{10/11}, cusp 5
  \coxeteredges{infinity}{12/13} -- so b(r_i, r_j) = 4 with both norms -4 at each named pair, an
  affine A~1.  The manuscript's named pairs are present in its own diagram source and are not to be
  reinterpreted through the Sterk script's a-numbering.

  Two orderings must not be confused, and the assets say so themselves: vinberg-10-8-0.tikz 5-11
  maps the folded Sterk_2 indices 0..9 to diagram vertices 1, 3, 4, 5, 6, 7, 8, 9, 10, 2, and the
  library exposes sterks_in_TEn() and sterk5_in_U_E8_2() in orderings of their own.  The transport
  from the separate Sterk script's a-indices to the manuscript's r_i is nevertheless established,
  and not by position or by count: it is the isomorphism of the two angle-labelled graphs -- root
  norm on the vertex, Coxeter weight on the edge, the sign of a pairing dropped as the diagram
  drops it -- and it is determined up to the diagram's own labelled automorphism group, of order
  4, 1, 2, 2, 8 at cusps 1 to 5, and no further.  Two independent readings of the r-side agree on
  the same map at every cusp: the parsed tikz objects, whose r_i is root i of the ordered family,
  and Sterk.diagrams(), which names its vertices r_0..r_{n-1} and is generated from that same
  family.  The maps are in computations/reports/sterk_figure_labels-run.txt and
  sterk_type_iii_rays-run.txt; anything that needs both numbering systems can now be read in
  either, with that residual ambiguity stated rather than resolved.

  The transport is checked on the signed Gram and not only on the diagram.  Norm and Coxeter
  weight do not pin a pairing down: b and -b give one weight, and between roots of unequal length
  the magnitudes 2 and 4 do too, so an angle-preserving map need not preserve a single signed
  pairing.  Each retained transport is therefore required to carry every entry of the
  reconstruction's Gram to the maintained diagram's -- signs and magnitudes, the full matrix and
  not its norms and angles -- and sterk_type_iii_rays.py reports how many of the angle-preserving
  coset elements do so: 4 of 4 at cusp 1, 1 of 1 at cusp 2, 2 of 2 at cusp 3, 2 of 2 at cusp 4
  and 8 of 8 at cusp 5.  So the transport is an isometry of the two Gram matrices and not only of
  their Coxeter diagrams, and the statement survives passing from the reconstruction's roots to
  the library's.  This was a missing check, not a found mismatch: adding it changes no count.

  With that numbering the three named-root statements check out, and my earlier "these pairs are
  not edges" conclusion is withdrawn -- it compared the manuscript's r-indices with the Sterk
  script's unrelated a-labels.  From the object files themselves: cusp 1 has "8-9-10-11 bold
  (inner products 4)", so r_9 . r_10 = 4 with both norms -4 and the pair spans an affine A~1, as
  the text says; cusp 3 has "10-11 bold"; cusp 5 has "12-13 bold".  All three statements are
  therefore consistent with the retained figure data.  What is still not computed is the finiteness
  or infinitude of any irrelevant subgroup, i.e. the semifan statements proper: the Sterk script
  does not implement the semifan construction, and nothing here substitutes for it.

  The representative-to-subsection matching is settled by source, not by counts: each object names
  its Sterk diagram number and its root family, and the root counts agree with the script's five
  representatives in the order 3.3.7, 3.3.9, 3.3.10, 3.3.11, 3.3.12 as 12, 10, 12, 11, 14.  Cusp 1
  is diagram I (12 roots), cusp 2 diagram II (10), cusp 3 diagram III (12), cusp 4 diagram IV (11),
  cusp 5 diagram V (14).

  The Type II counts, now computed at the owner.  sage-extensions
  2a1babbbc530430f1836707d6f2a4e8ad7a458ee publishes the complete caller query:
  is_componentwise_affine() accepts every nonempty subdiagram all of whose connected components are
  affine -- a single affine component included -- and maximal_componentwise_affine_subdiagrams()
  decides maximality over that whole family *before* any cap, with form_rank() the geometric rank
  (vertices less nullity) and max_rank still the vertex-count cap.  Computations/reports/
  sterk_type_ii_rays.py runs that query on the five cusp families and filters to form_rank() == 8
  explicitly, because a cap is not an equality: it returns 9, 2, 4, 5 and 13 maximal componentwise-
  affine subdiagrams, all of geometric rank 8 at these five cusps, and their orbit counts under the
  labelled action are 4, 2, 3, 4 and 5, the chapter's list in all five entries.  Each cusp's
  transport was re-decided on the signed Gram (4 of 4, 1 of 1, 2 of 2, 2 of 2 and 8 of 8 coset
  elements pass), and the two families -- the reconstruction's a_i Gram and Sterk.diagrams()'s r_i --
  are asserted to give the same rank-eight maximal unions element for element under it.  So the
  Type II numbers are no longer local-checker output: they are the owner's, and they agree with the
  provisional enumeration they replace.  The provisional numbers stay in the record as
  sterk-cusp-diagrams-run.txt, and sterk_figure_labels.py no longer calls the reconstruction's
  enumeration at all.

  Two properties of the query, recorded so that a reader does not repeat the hazard: the family
  includes a single affine component, so a connected affine subdiagram is in it -- is_parabolic_union(),
  which needs at least two components, would have missed exactly those; and max_rank caps the vertex
  count, not the geometric rank, so max_rank=8 is not the rank-eight condition and is not passed
  anywhere in these two scripts.

  So, separated: the Type II counts are *computed and accepted*, from the reconstruction script's
  per-component enumeration of rank-8 semidefinite subdiagrams together with the labelled action;
  the lattice data are *computed and accepted*; the Type III counts are *computed and accepted* as
  the orbits of the rank-9 elliptic subdiagrams; and the semifan/irrelevant-subgroup statements
  remain *source claims only*, one of them corroborated at the level of named roots, because
  nothing here implements the semifan construction -- the labelling obstacle is gone, the
  construction is not.  The owner's predicate is not a substitute for the Type II convention:
  is_parabolic() asks for nullity exactly one, while the chapter's Type II subdiagrams include
  disconnected ones (E~7 + A~1, A~7 + A~1, B~4 + B~4) whose nullity is one per component, so
  maximal_parabolic_subdiagrams() does not reproduce those counts and the reconstruction script's
  enumeration stays the one that does, for now.  That enumeration is a *local* checker and the
  Type II counts carry that provenance: they were not computed by the maintained API, so wherever
  they are quoted they are marked as checked against the reconstruction's per-component test and
  not as owner output, and they are to be re-derived and compared once the library query lands.

  Two facts about the published partial affine API, recorded so that nobody closes the gap with
  the wrong parameter.  is_parabolic_union() covers at least two affine components, so a single
  connected affine subdiagram -- which is most of what these counts are made of -- is outside it.
  And max_rank bounds the *vertex count*, not the Gram rank: the geometric condition here is
  nodes minus components equal to eight, i.e. nine vertices for a single affine component, so
  max_rank=8 is not that condition and must not be passed for it.  The reconstruction script's own
  maximal_parabolic_subdiagrams(M, rank) takes the geometric rank (nodes minus components), which
  is a different parameter from the library's max_rank; computations/reports/sterk_figure_labels.py
  calls it with 8 in that sense, and the two ought not to be read as the same thing.

  That query has since landed -- see the paragraph below on the owner computation -- and the
  provisional enumeration it replaces is kept only as the record of what was checked before it.

  The displayed subdiagrams, read from the chapter itself and transported through that map.  Cusp
  1 draws {0,1,2,4,5,6,7,8,11}, {0,1,3,4,5,6,7,8,10,11}, {0,1,2,3,5,6,7,8,11} and
  {0,1,2,3,4,5,6,7,9,10} in the figure's indexing, and each of the four is a maximal parabolic
  subdiagram, one from each of the four Type II orbits.  So the sentence that called them "the four
  elliptic subdiagrams displayed above" was wrong about the pictures: they are parabolic, and the
  four Type III orbits are the rank-9 elliptic subdiagrams, which the pictures do not show.  The
  sentence now attributes the display to the Type II orbits and states the Type III counting rule
  instead of pointing at the pictures.

  As the chapter stood, 14 of the 18 displayed sets over the five cusps were maximal parabolic
  subdiagrams and covered the orbits one for one -- cusp 1 four of four, cusp 2 two of two, cusp 3
  one of three, cusp 4 four of four, cusp 5 three of five -- and the four that were not have been
  replaced by computed orbit representatives of the orbits their cusp had left uncovered.  The four
  were cusp 3's second (ten nodes, indefinite) and third (eight nodes, of rank 7), and cusp 5's
  second (ten nodes, indefinite) and third (eleven nodes, indefinite).  The change is forced by type
  and node count and not by the choice of transport: a maximal parabolic subdiagram is negative
  semidefinite with one null direction per component, and no relabelling carries an indefinite set
  to one.  With the four replaced, all 18 are maximal parabolic subdiagrams and each cusp's
  displayed sets cover its Type II orbits exactly once.  The displayed sets are read from the
  chapter by the certificate rather than copied into it, so the two cannot drift apart unnoticed.

  What the chapter unit still does not claim.  The five cusps' identification with Sterk's five
  representatives is source-settled (each object names its diagram number and its root family, the
  root counts 12, 10, 12, 11, 14 agreeing in the order 3.3.7, 3.3.9, 3.3.10, 3.3.11, 3.3.12), but
  the Type II and Type III counts are orbit counts under the *diagram's* labelled symmetries, which
  is what the chapter says they are counted by, and whether those orbits are the Gamma-orbits of
  the chapter's fans is the group comparison recorded above and stays open.  The semifan statements
  are untouched and remain source claims.

  The five Enriques cusps' lattice data are checked as one unit in
  enriques_cusp_lattice_data.py.  Cusps 1, 3, 4 and 5 all quote T-bar = (18,2,0)_1 = U(2) + E8^2
  with invariant sublattice U(2) + E8(2); cusp 2 quotes (18,0,0)_1 = U + E8^2 with U + E8(2).  The
  maintained two-elementary API gives (18,2,0) and (10,10,0) for the first pair and (18,0,0) and
  (10,8,0) for the second, matching the text in all five subsections.

  The degree-two glue sentences in the chapter, reconciled with its own table.  Two sentences there
  still said the boundary lattices were "not settled" and that the overlattice was undetermined,
  which contradicted the marked-inclusion paragraph above them that records S, its index and its
  gluing subgroup for all four rows.  They now say what the table certifies (the marked inclusion,
  not a reading of the discriminant form) and what is not claimed (that an isometry class of
  J^perp/J follows from discriminant data alone), which is the formulation GAPS withdrew to earlier.

  The rank rule behind the Type III counts, from the source.  AET's Theorem 4.3 is an order
  reversing bijection between the faces of the fundamental chamber and the elliptic and maximal
  parabolic subdiagrams, under which a Type III cone of dimension d corresponds to an elliptic
  subdiagram of rank 19 - d and a Type II ray to a maximal parabolic subdiagram with 17 vertices;
  in the rank-10 quotient of an Enriques cusp that reads 10 - 1 = 9 for a Type III ray, which is
  exactly the rank AEGS25's Lemma 5.2 enumerates and exactly the rank the computation above used.
  The chapter now cites both where it states the rank.

  The irrelevant sets, now computed for four of the five cusps.  AEGS25's Figure 5 is read off the
  e-print artwork: the square panel (the (18,2,0) diagram) has vertices 0-15 on its boundary and
  16-21 in its interior, and Definition 5.4's irrelevant roots are the non-boundary ones.  With the
  retained fold data from Sterk.sterk_roots() -- every folded root written as a sum of the K3 roots
  -- and the identification v_i = figure vertex i-1 (which three independent agreements support: the
  manuscript's named pairs at cusps 1, 3 and 5 all land in the interior), the folded roots whose
  constituents are all non-boundary are, at cusp 1, the four entries r_8, r_9, r_10, r_11 (folding
  figure vertices {16,18}, {20}, {21}, {17,19}); at cusp 3, r_9, r_10, r_11 ({16,18}, {19}, {17});
  at cusp 4, r_9, r_10 ({16,19}, {17,18}); at cusp 5, r_8 to r_13 ({16}, ..., {21}).  The
  computation is computations/reports/sterk_irrelevant_roots.py.
  What that settles, against the retained labelled diagrams: at cusp 1 the four irrelevant roots are
  joined by the bold edges 8-9-10-11, so their Gram is indefinite and W_irr is infinite, which is
  Lemma 5.6's claim there; at cusp 3 the two roots r_10, r_11 are joined by the bold edge 10-11 while
  r_9 is orthogonal to both, so W_irr contains an affine A_1 factor and is infinite; at cusp 5 the
  bold edge 12-13 again gives an affine A_1 factor and infinitude; at cusp 4 the two irrelevant roots
  r_9 and r_10 are joined by no edge of the labelled diagram, so they are orthogonal and
  W_irr = S_2 x S_2, which is Lemma 5.6's S_2^2 there.  So three of the five finiteness verdicts and
  one of the two finiteness verdicts are now checked against the labelled data, and the manuscript's
  named pairs are inside the computed sets in each case.
  Cusp 2 closes too, with the triangle's own transport.  Figure 5's triangle panel has boundary
  alpha_2..alpha_18 and interior alpha_1, alpha_19, and the printed numbers map to the library's
  w-roots by alpha_1 = w18, alpha_i = w_{i-1} for 2 <= i <= 18 and alpha_19 = w19.  The double
  circles in the figure mark boundary-node parity and not irrelevance, so the interior pair is
  exactly {w18, w19}; the single folded root whose constituents lie there is Sterk_2's tenth entry,
  w18 + w19, i.e. the manuscript's r_9.  So W_irr at cusp 2 is the group generated by one reflection,
  which is S_2, exactly Lemma 5.6's verdict.  Figure 7 corroborates the folding rather than the
  count: its left panel is the triangle with the two interior leaves, its right panel the quotient of
  10 vertices in which those two leaves are identified -- which is what w18 + w19 is.
  The transport, checked against the figure's incidences rather than against counts.  On the triangle
  side: alpha_1 = w18 = a2 is attached to w3 = a4, which is the printed edge alpha_1 - alpha_4, and
  alpha_19 = w19 = b2 is attached to w15 = b4, which is the printed edge alpha_19 - alpha_16.  On the
  square side, with alpha_i = v_{i+1}: v18 = alpha_17 branches to v5 = alpha_4, matching alpha_17 -
  alpha_4; v20 = alpha_19 branches to v13 = alpha_12, matching alpha_19 - alpha_12; and v17 = alpha_16
  and v19 = alpha_18 attach to v1 = alpha_0 and v9 = alpha_8, matching alpha_16 - alpha_0 and
  alpha_18 - alpha_8.  So the two transports are fixed by the figure's own adjacency, on both panels,
  at more points than a count could fake.  The full Gram check is still to be run once the runtime
  hold is released; what is done here is the incidence part.

  The candidate irrelevant sets these transports produce, in the manuscript's r-numbering, are
  therefore: cusp 1 {r_8, r_9, r_10, r_11}; cusp 2 {r_9}; cusp 3 {r_9, r_10, r_11}; cusp 4 {r_9, r_10};
  cusp 5 {r_8, ..., r_13}.

  What the transport rests on, and what it does not.  The square identification alpha_i = v_{i+1} and
  the triangle one above are supported by incidences of the figure, not by counts: the bold edge
  alpha_20 - alpha_21 is the manuscript's affine A_1 pair r_9, r_10 at cusp 1 (v21, v22), the
  interior alpha_18, alpha_19 are the constituents of the folded r_8 and r_11 there, and at cusp 3
  and cusp 5 the named pairs land in the computed interiors the same way -- three independent
  agreements on the square side, and on the triangle side the fold w18 + w19 is the only root of
  Sterk_2 with both constituents interior.  What is *not* claimed is a proof that Figure 5's printed
  labelling is this transport; the figures are vector art and no machine-readable incidence list for
  them exists in the repository.
  That passage is now checked in full, not by anchors.  computations/reports/sterk_figure5_adjacency.py
  transcribes both panels of Figure 5 as data -- every root's square and every nonzero pairing, with
  AEGS25 Sec. 3.4's normalization of the pairings to 1, 2 and 4 -- and the transcription is of the
  artwork rendered at 300 dpi, read once here and once in an independent visual review, so it is a
  source reading and not something inferred.  Under alpha_i = v_{i+1} for the square and alpha_1 =
  w18, alpha_i = w_{i-1}, alpha_19 = w19 for the triangle, every entry is asserted against the
  retained pairing: all 231 pairs of the 22 roots and all 171 of the 19, not a sample.  So the
  transport is an isomorphism of the figure's labelled diagram onto the library's, and the number of
  transports consistent with the table -- the automorphism group of the table read as a graph with
  the squares as vertex classes and the pairings as edge labels -- is 8 for the square and 2 for the
  triangle; that is the ambiguity, and it is stated rather than assumed away.  What remains
  irreducibly a reading is the table itself: the figure is vector art with no machine-readable
  incidence list, so a transcription error would have to agree with the retained pairings at all 402
  assertions to survive, which confines any such error to the table's own symmetry group.
  The folding provenance then comes with it.  The certificate transcribes Sterk.sterk_roots()'s fold
  as data -- each of the 59 folded roots as an explicit sum of the K3 roots -- and asserts each
  against the library's own root vectors, so the fold is verified rather than inverted (the v-family
  has rank 18 of 22, so coefficients cannot be recovered by solving, and none are).  Composed with
  the transport, the fold reads each r_i as a set of printed Figure 5 labels; Definition 5.4's
  irrelevant roots are the interior ones (16..21 in the square, {1, 19} in the triangle), and the
  folded roots whose constituents are all interior come out as {r_8, r_9, r_10, r_11} at cusp 1,
  {r_9} at cusp 2, {r_9, r_10, r_11} at cusp 3, {r_9, r_10} at cusp 4 and {r_8,...,r_13} at cusp 5 --
  the five sets this audit has used, now asserted equal to what the figure and the fold data give.
  So the five sets are not fitted to the counts they later feed: they are read off the source's own
  diagram and the retained fold, and the certificate fails if either changes.
  Lemma 5.6's finiteness verdicts, decided by inertia at the owner.  The irrelevant subgroup W_irr is
  generated by the reflections in the irrelevant roots, so it is finite exactly when the Schlaefli
  form on the induced subdiagram is definite: elliptic gives a finite reflection group, affine or
  indefinite an infinite one.  computations/reports/sterk_irrelevant_inertia.py takes the induced
  subdiagram of each of the five sets off Sterk.diagrams() -- the same r-numbered diagrams the orbit
  counts use, so no transport enters this step -- and reports its components and its inertia.
  Cusp 1, {r_8, r_9, r_10, r_11}: one component, inertia (n+, n-, n0) = (3, 1, 0), indefinite, W_irr
  infinite.  Cusp 2, {r_9}: (1, 0, 0), elliptic, W_irr = S_2.  Cusp 3, {r_9, r_10, r_11}: two
  components {r_10, r_11} and {r_9}, inertia (2, 0, 1) -- degenerate of form rank 2, the pair carrying
  the null direction, so affine -- W_irr infinite.  Cusp 4, {r_9, r_10}: two components, each a
  single root, (2, 0, 0), elliptic, W_irr = S_2 x S_2.  Cusp 5, {r_8,...,r_13}: one component,
  inertia (5, 1, 0) of form rank 6, indefinite, W_irr infinite.  So the verdicts are finite at cusps
  2 and 4 in the shapes S_2 and S_2^2, infinite at cusps 1, 3 and 5, which is Lemma 5.6 in all five
  places; the component split is what upgrades ellipticity to the stated group, a single-root
  component being one S_2.  This supersedes the edge-by-edge reading above, which settled three
  infinities and one S_2^2 from the bold edges and left cusp 2 to the fold: the same verdicts, now
  from the inertia of the induced subdiagrams rather than from named pairs, and with cusp 3's null
  direction read as the zero inertia index of the induced three-node form rather than inferred from
  a bold edge.
  What a bold edge does and does not settle, since the earlier reading leaned on it.  The pair
  r_12, r_13 at cusp 5 has both squares -4 and inner product 4, Gram [[-4, 4], [4, -4]], which is
  degenerate with null vector r_12 + r_13 -- square -4 - 4 + 2*4 = 0 -- while r_12 - r_13 has square
  -16.  It does not follow that the six-node form {r_8,...,r_13} has a null direction, and it does not:
  on those six roots the retained Gram is -2 on r_8..r_11 and -4 on r_12, r_13, with b(r_8, r_12) =
  b(r_10, r_12) = 2, b(r_9, r_13) = b(r_11, r_13) = 2, b(r_12, r_13) = 4 and every other off-diagonal
  zero, so r_12 + r_13 pairs 2 with each of r_8, r_9, r_10 and r_11 and the pair's null vector is not in
  the radical of the larger form, whose inertia is (5, 1, 0) with zero nullity.  An isotropic vector in
  an indefinite form is not a nullity, and "an affine A_1 factor" -- which would mean a direct
  summand -- was the wrong name for what the bold edge shows.  The infinitude the earlier reading got
  there is right, by the indefinite inertia rather than by an affine summand, and cusp 3 is the one
  place where the null direction survives, because there the two-node component is a direct summand:
  its Gram is -4 on r_10, r_11 with b(r_10, r_11) = 4 and r_9 orthogonal to both, so r_10 + r_11 is a
  null vector of the whole three-node form, whose inertia is (2, 0, 1).  What it does not do is
  recompute Lemma 5.7: its 0-cusp half is that lemma's own proof of Lemma 5.6, but its 1-cusp half
  rests on an examination of the maximal parabolic diagrams at the 1-cusps, and no 1-cusp is treated
  in this audit.
  Lemma 5.8's deletion counts, computed.  The rule is the lemma's own: from the per-cusp ray lists
  of Lemma 5.3 -- the 4+4, 2+8, 3+15, 4+12, 5+17 that this audit has already re-derived at the
  owner -- discard every subgraph having a connected component entirely of irrelevant vertices, and
  count what remains.  computations/reports/sterk_semitoroidal_counts.py does exactly that on the
  owner's maximal componentwise-affine subdiagrams of form rank 8 and maximal elliptic subdiagrams
  of rank 9, takes orbits under the labelled action, and first re-derives the five Coxeter counts as
  a guard that it asks the same two queries with the same action.  Type II: 6 of 9, 2 of 2, 3 of 4,
  5 of 5 and 10 of 13 subdiagrams survive, giving 2, 2, 2, 4 and 3 orbits.  Type III: 0 of 14, 7 of
  8, 14 of 29, 12 of 21 and 0 of 102 survive, giving 0, 7, 7, 7 and 0 orbits.  So the semitoroidal
  pairs are 2+0, 2+7, 2+7, 4+7, 3+0, which is the chapter's list in all five entries, computed
  rather than only cited.
  Two further assertions make the action the right one.  The graph whose automorphisms are counted is
  angle-labelled -- vertices by root square, edges by Coxeter weight -- and that labelling cannot see
  a sign: b and -b give one weight, and 2 and 4 give one too between roots of unequal length.  So the
  certificate requires every element of the retained action to preserve the signed Gram of the
  diagram entry by entry, which is what makes it an isometry of the formed root system and not merely
  a symmetry of a diagram; sterk_type_iii_rays.py established the same for the retained transport
  from the reconstruction's a_i family, and this file needs only the action, so it asserts it
  locally.  Second, each cusp's pair is asserted against Lemma 5.8's and the Coxeter pair against
  Lemma 5.3's, so a mismatch raises rather than being tallied.
  One thing the rule needs, which the source does not state and which the certificate therefore
  tests: the deletion is by a labelled property of a vertex set, so it is a rule on orbits --
  independent of which representative is singled out, and so comparable with a Gamma_k-count -- only
  if the acting group preserves the irrelevant set.  At all five cusps it does, with every generator
  and every element of the action checked and the set having a single image under the whole action,
  and the certificate asserts in addition that every survivor's orbit stays among the survivors.  So
  these are orbit counts in the only sense available here, not an artefact of the choice of
  representatives.
  The per-cusp numbers are ray counts, and the lemma's own total, 6 + 21 = 27, is a divisor count:
  as its proof of Lemma 5.3 records, one Type II divisor can pass through several 0-cusps, which is
  why the 18 Type II rays there are 9 divisors.  The Type II rays here accordingly sum to 13 where
  the divisors number 6, and nothing in this audit adds the per-cusp numbers into 27; the chapter
  states the pairs, one cusp at a time.
  What is left of the semifan audit is Lemma 5.7's 1-cusp half -- which maximal parabolic diagrams
  at the 1-cusps carry an all-irrelevant component.  Its 0-cusp half is Lemma 5.6, computed above,
  and no 1-cusp is treated anywhere in this audit.  Both computations rest on the irrelevant sets,
  which are no longer conditional on an unchecked reading: they are derived in
  computations/reports/sterk_figure5_adjacency.py from the transcribed Figure 5 and the retained fold,
  exhaustively checked, as recorded above.

  The semifan provenance, carried as far as the sources allow.  The e-print of AEGS25 is retained
  at .scratch/refs/aegs_src, and its figure numbering can now be read off en.tex instead of guessed:
  Figure 5 of the paper is fig-k3-cusps-circled.pdf, captioned "Coxeter diagrams for (18,2,0)_1 and
  (18,0,0)_1" -- the diagrams whose non-boundary roots Definition 5.4 calls irrelevant -- and its
  Figures 7 and 8 are fig-cusp2.pdf ("Folded diagram for cusp 2") and fig-cusps1345.pdf ("Folded
  diagrams for cusps 1, 3, 4, 5"), which are the diagrams the pandoc objects sterk-cusp-{1,3,4,5}
  and vinberg-10-8-0 transcribe in the manuscript's r-numbering.  The folded side is therefore
  retained in full: the library's Sterk.sterk_roots() records every folded root as an explicit sum
  of the K3 roots, e.g. Sterk_1's r_9 = v21, r_10 = v22, r_8 = v17 + v19, r_11 = v18 + v20, and
  Sterk_3's r_10, r_11 as orbit sums of v20, v18.
  What cannot yet be done, stated exactly: the correspondence between Figure 5's printed root
  numbers and the library's v1,...,v22 (or w1,...,w19) is not recorded anywhere in the repository,
  so the irrelevant subset of each *folded* diagram -- which is what Definition 5.4 transports --
  cannot be recomputed here, and with it neither can Lemma 5.6's S_2 and S_2^2 cases be checked
  independently nor Lemma 5.8's deletion counts be re-derived.  The labels are text in the artwork
  (pdftotext returns 6, 7, 8, ..., 21 from fig-k3-cusps-circled.pdf), but the circling and the
  square/triangle boundary membership are vector strokes; the same technique used for AET's Figure 1
  in writing/coble/scripts/certificates/read_fig1.py would read them, and that reading is the
  concrete next step rather than a library matter.
  What is verified without that correspondence: the three labelled pairs the manuscript names are
  affine A_1's (b = 4 with both squares -4, from the retained assets), which is what makes the
  irrelevant subgroup infinite at cusps 1, 3 and 5 once those roots are known to be irrelevant; the
  rank rule of AET Thm. 4.3 gives the rank-9 elliptic class that both AEGS25 Lemma 5.2 and the
  certificate enumerate; and the orbit counts agree with Lemma 5.2's numbers.
  The Gamma_k bridge, as far as it goes, and phrased the way the source supports.  By [Ste91] the
  groups induced on e^perp/e are Gamma_k = Aut(G_r^k) x| W(G_r^k) [AEGS25, Sec. 5.1].  The passage
  from Gamma_k-orbits of rays to Aut(G_r^k)-orbits of subdiagrams is not that W fixes subdiagrams --
  it does not act on them at all -- but that W permutes the chambers of the fan, so every ray has a
  representative in the fundamental chamber, after which the residual ambiguity is Aut(G_r^k)
  permuting the subdiagrams.  That is what Lemma 5.2 enumerates, and it is why the two computations
  can be compared at all.  The action computed here is Aut(G) on the
  Gram-labelled diagram, and it reproduces Lemma 5.2's counts exactly; what a reader of the source
  is entitled to ask, and what is not yet shown here, is that Aut(G) on subdiagram classes is the
  same quotient as Gamma_k on the fan -- equivalently, that the reflection factor W(G_r^k) moves no
  subdiagram class.  That is a statement about two actions, and it is the one piece of the bridge
  left open.

  The semifan claims, resolved as source statements with their hypotheses.  They are
  Alexeev--Engel--Garza--Schaffler's, not something this repository proves, and the chapter now
  carries the citations: Definition 5.4 (a folded root is irrelevant if it is the fold of an
  irrelevant root of Figure 5, i.e. of a root not on the boundary of the square or the triangle),
  Lemma 5.5 (the semifans are the generalized Coxeter fans with those roots), Lemma 5.6 (the
  irrelevant subgroup is S_2 at cusp 2 and S_2^2 at cusp 4, finite, and infinite at cusps 1, 3 and 5
  -- the cones there have infinitely many generators), Lemma 5.7 (toroidal over 0-cusps 2 and 4 and
  their adjacent 1-cusps and over 1-cusp 35, strictly semitoroidal elsewhere), and Lemma 5.8 (the
  deletion rule -- discard subgraphs with a connected component entirely of irrelevant vertices --
  giving 2+0, 2+7, 2+7, 4+7, 3+0, which are the chapter's semitoroidal rows exactly).  Also
  Lemma 5.2: the Coxeter-compactification counts 4+4, 2+8, 3+15, 4+12, 5+17 are that lemma's, its
  proof being a direct enumeration of maximal parabolic and rank-nine elliptic subdiagrams.  The
  affinity with the computations recorded above is exact -- the independent labelled-orbit
  enumeration gives 4/2/3/4/5 parabolic and 4/8/15/12/17 rank-nine elliptic orbits -- so the
  chapter's numbers are corroborated as well as cited.
  The diagram-to-arithmetic bridge is in the source too, §5.1: by [Ste91] the groups induced on
  e^perp/e are Gamma_k = Aut(G_r^k) x| W(G_r^k).  The action used in this book's computations is
  Aut(G) on the Gram-labelled diagram, and it gives the lemma's numbers; what is *not* established
  here is that Aut(G) acting on subdiagrams is the same quotient as Gamma_k acting on the fan --
  the reflection factor must be seen to move no subdiagram class.  That is the precise remaining
  step, and it is a statement about the two actions rather than a computation to be invented.
  No semifan implementation was written, and none is needed for the claims as they stand.

  The "Sigma versus N" note is not in the repository.  Searched: the whole tree for the phrase and
  for "zero-cusp invariant", for the glyph and the macro in markdown and text, the vault plans under
  .scratch/vault, the inbox, INTENT.md and the ultramath reports.  What turns up is unrelated
  (a ruled surface Sigma_4 in the Morrison--Flowerpot material, a Sigma in INTENT.md's algebra).  So
  the item stays unlocated: there is no original note to interpret, and nothing is asserted about
  what it meant.

  The five Enriques boundary types, computed.  What this note recorded as unsettled -- the
  boundary labels (10,10,0)_1 and (10,8,0)_1, which "need the five isotropic orbits and their
  quotients" -- is now computed: for each of Sterk's five representatives v of the Gamma_{En}-orbits
  of primitive isotropic vectors in L_- = H + H(2) + E8(-2), K = v^perp/Zv has rank 10 and
  signature (1,9), and its two-elementary invariants are (10,10,0) for v = e and (10,8,0) for the
  other four, matching the chapter's labels in all five rows (determinants -1024 and -256
  respectively).  The route is the retained one -- v.isotropic_reduction() for the quotient and
  EvenTwoElementaryLattices(K.base_ring())(K).two_elementary_invariants() for the type -- and the
  certificate is computations/reports/enriques_cusp_boundary_labels.py.

  The earlier six-minute stall was my call, not the library's.  A step-by-step timing certificate
  (computations/reports/enriques_quotient_timing.py, sixty-second alarm per step) shows the lattice
  building in 0.04 s, v.is_primitive() in 0.22 s, v.sublattice() in 0.03 s,
  v.orthogonal_complement() in 0.63 s and v.isotropic_reduction() -- the whole kernel, cokernel,
  Smith, lift and Gram evaluation -- in 0.89 s, returning rank 10, determinant -1024, signature
  (1,9).  So no orbit enumeration, no Julia call and no dual-hash bottleneck is involved on this
  route, and no library defect or owner gap is claimed: the stalled call was the subobject wrapper
  around the same reduction, and it is simply not used.

  The Niemeier-complement description of the four degree-two lattices is withdrawn rather than
  repaired.  The chapter now says which support it uses (AET's four labels, and the boundary
  lattices computed with their marked inclusions) and which it does not (reading each class as an
  E_7-complement in a Niemeier lattice), and why not: a complement is not a root sublattice of a
  fixed diagram, the witness being D_7 inside E_8 in the half-spinor model, so deleting nodes
  enumerates neither the embeddings nor their complements.  Three of the four still read visibly as
  complements; D_16 + A_1 does not, and closing that would mean exhibiting primitive embeddings,
  which is not done here and which nothing in the chapter depends on.

  Two things the audit did not settle and does not claim.  The boundary labels (10,10,0)_1 and
  (10,8,0)_1 are the manuscript's Enriques-cusp invariants and were not recomputed here from
  L_- = H + H(2) + E8(-2); they need the five isotropic orbits and their quotients, which is the
  Sterk transcription's job.  The arithmetic-group comparison, recorded here as open when this
  paragraph was written, is settled above: the manuscript's Gamma_{2d} is Laza--O'Grady's stable
  orthogonal group, and the nine Type II components of the degree-four space are its orbits on
  primitive isotropic planes, so that count does transfer.  Nothing in the Enriques chapter depends
  on it either way.

  The "Sigma versus N zero-cusp invariant" still does not resolve.  Inspected as asked: the
  introduction and historical context carry no such phrase, and the nearest textual home is the
  Enriques chapter's "The five cusps" section, where the five 0-cusps of F_{En,2} carry semifans
  Sigma_k and where N-type lattices appear in the AET sense; a Sigma-versus-N comparison could
  plausibly be about the Enriques transcendental lattice against that N.  That is a reading, not
  an identification, so nothing is asserted and the item needs its original note.
  Acceptance of the glue, when it is done, must keep the source-root images and the maintained
  inclusion and index maps -- the actual inclusion whose codomain is the computed quotient, with
  its index -- rather than resting on an isometry-class match or a determinant ratio.  For
  degree 2 that is in hand for all four rows (one inclusion for A_17 and for E_8^2 + A_1, two
  each for the two D rows, the quotient being determined in the first two cases and one of a
  pair in the others).
  The nine complements listed here and in the working notes have not been recomputed and
  should not be quoted until they are. What a complement names is a root system and not a
  lattice: at $d=1$ the four labels are root lattices of rank $17$ and determinants $2,8,8,18$,
  each sitting with finite index in the boundary lattice $J^\perp/J$ it labels, so a boundary
  lattice may be a proper overlattice of its label, and the glue subgroup is data the root
  system does not carry; for one of the four the boundary lattice is the label itself, and for
  the other three which overlattice occurs is not settled here (see
  [[450-scattone|Scattone boundary analysis]]).
  What is settled is the index. A unimodular sublattice of an integral lattice splits it
  orthogonally with no index, and `formalization/coble-enriques/Splitting.lean` proves that
  (`splits_of_unimodular`, `det_eq_mul_of_unimodular_block_diagonal`); since $J\oplus J'
  \cong U^{\oplus 2}$ for AET's complementary isotropic plane, $\det(J^\perp/J) = \pm 2$ for
  all four, and the index of the label is $1$, $2$, $2$, $3$. The lattice follows for
  $A_1\oplus E_8^{\oplus 2}$ and did not follow for the other three without a certified quotient
  and overlattice computation.  That computation has since been run, and its result is recorded
  below under the marked inclusion; the paragraph that follows describes the state before it, and
  is kept only for the API inventory it lists, `sage-extensions` at revision
  `441519c574cec12ada06ad586f6c3862fbca96d0` (clean checkout) has every operation it needs --
  `primitive_isotropic_subobject` (`lattices.py:7312`), `isotropic_reduction`
  (`lattices.py:5688`, `:8414`), `even_overlattice_inclusions` (`lattices.py:5937`),
  `discriminant_module` (`lattices.py:5583`), `discriminant_projection` (`lattices.py:5588`),
  `saturation` (`lattices.py:2990`), `is_primitive` (`lattices.py:8379`,
  `module_morphisms.py:1665`) with `is_saturated := is_primitive` (`module_morphisms.py:1671`)
  -- and the calls that express the cusps are written out, unexecuted, in
  `writing/coble/scripts/certificates/cusps_degree_two.sage`.
  The numbered-root Gram data is settled, and the four cusp boundary lattices are computed on
  the maintained baseline from it: each has rank 17, signature (0,17), is even, has determinant
  -2 and discriminant module Z/2, with label index k = 3, 2, 1, 2.  The glue, settled through the marked inclusion rather than through isometry.  The label's
  roots are pushed through P -> Q and the reduction of the plane, and the sublattice S of
  J^perp/J that their images span is recorded with its inclusion, index and gluing subgroup:
  A_17 gives S of determinant -18 and index 3 with glue Z/3; D_10 + E_7 gives index 2 and glue
  Z/2; E_8^2 + A_1 gives index 1 and trivial glue, i.e. the label is the boundary; D_16 + A_1
  gives index 2 and glue Z/2.  So nothing here waits on an invariant that could distinguish
  isometric candidates -- that formulation was withdrawn -- and the marked data is complete for
  all four rows.
  The library targets the research image's Sage development baseline on Python 3.14. It was not
  run on this container's Sage 10.8 / Python 3.12, which is not a supported host: nothing about
  the library is thereby in question, and provisioning an environment, or changing the library,
  belongs to the `sage` and `sage-extensions` projects rather than to this one. Until those
  calls are run on the supported baseline, no result of them is verified -- and in particular
  nothing in `writing/coble/scripts/certificates/two_elementary_checks.py` counts as verified,
  since it reimplements quotient, saturation and discriminant-group arithmetic in plain
  integers instead of going through the library. The same caution applies term by term to the
  nine items below. What the seven-item list is for is the analogue of the
  $d=1$ construction, where the four boundary lattices arise from $E_7$-complements in Niemeier
  lattices — and even there the bookkeeping is not uniform: at the level of root systems only
  three of the four come from an $E_7$ subdiagram (see [[450-scattone|Scattone boundary
  analysis]]), the fourth needing an embedding that is not a root subsystem. So the
  degree-$4$ case is incomplete, and the bound on what is missing is not a list but the
  construction itself.

  The note observes that the complements can be recovered by running Vinberg's algorithm
  on $\langle -4 \rangle \oplus U \oplus E_8^{2}$, and that the resulting
  Coxeter diagram matches Scattone 1987, Figure 6.3.1, while differing from the
  one for $(18,2,0)$ in AET. Whether the thesis wants the degree 4 case is a
  completeness decision, not a loss: the content is in Scattone.

  The 528 isotropic classes of A_{T_Co}, counted, which closes the item this audit inherited open.
  It had been left with two failed routes behind it: a hand-assembled E8 Cartan matrix of
  determinant 12, so that the lattice counted was not E8, and an abstract formula for an
  11-dimensional mod-2 form with a radical of rank 1 giving 2^10 +- 2^5 = 1056 or 992, which is not
  the chapter's number.  The chapter's number stands.
  computations/reports/coble_528_isotropic_classes.py builds B = <1> + U + E8(-1) from the Cartan
  matrix of E8 and the hyperbolic plane, twists it with the library's twist to T_Co = B(2) =
  <2> + U(2) + E8(-2), and reads the discriminant quadratic form the library computes for it: 2048
  classes, the four fibers of q of sizes 528, 528, 496 and 496, isotropic 528 of which 527 are
  nonzero -- prop:coble-q-fibers in all four entries.  That the lattice counted is this chapter's
  and not merely one of rank 11 is asserted too: rank 11, determinant -2^11, signature (2,9), and
  two_elementary_invariants (11,11,1), which is the Coble lattice table's row and open-problems'
  T_Co.  The summands are counted the same way, E8(-2) with 136 zeros of 256 classes and U(2) with 3
  of 4, and the convolution 3*136 + 1*120 = 528 that the proposition's proof uses is asserted.
  Where the 2^10 +- 2^5 formula went wrong: it belongs to a mod-2 quadratic form on an 11-dimensional
  space whose polar form has a radical of rank 1, and q_{T_Co} is not that object.  Its value group
  is (1/2)Z/2Z, the class of the <2> summand carries 1/2 and so separates the classes into two even
  fibers and two odd ones, and what is left to count is one nondegenerate plus-type form in
  dimension 10, i.e. 2^9 + 2^4 = 528.  The two descriptions agree term by term: the fibers are
  N_0, N_0, 2^10 - N_0, 2^10 - N_0 with N_0 = 528.
  The sign of E8, which the computation had to settle and the book does not state uniformly.
  def:enriques-lattice declares E_10 = U + E_8 with E_8 *negative definite*, and that is what makes
  U + E_8 be II_{1,9} of signature (1,9), B of signature (2,9) and T_Co of signature (2,9); the
  certificate writes the same lattice on the positive-definite root lattice, as U + E8(-1) and
  <2> + U(2) + E8(-2), and asserts signature (2,9), so the two readings agree on this side of the
  book.  They do not agree on the other: the Enriques chapter's L_- = H + H(2) + E8(-2) has
  signature (2,10) only if E8 there is the positive-definite root lattice, which is what
  enriques_cusp_boundary_labels.py uses (-2*Cartan(E8)) and what makes its quotients come out (1,9),
  while under the declared negative-definite reading the twist E8(-2) would be positive definite and
  L_- would have signature (10,2).  So the bare symbol E8 denotes opposite lattices in the two
  chapters, and prop:degree-2d-k3-lattice's U^3 + E8^2 = II_{3,19} follows the Coble reading.  No
  number above depends on the choice: with E8 taken positive definite, T_Co gets signature (10,1)
  and the four fibers and the 528 are unchanged, which the certificate checks by counting both.  It
  The two orbits on the 528 classes: accepted at the maintained action, after the blocker was published
  and repaired.  The obstruction recorded below was a library performance defect -- the orbit partition
  did not materialise -- and it has since been fixed by the library owner: at sage-extensions provider
  9dc89ac1d9e4ab074da8872386aaf5b9df290f63, exported read-only from the image's clone into
  .scratch/se-provider and bound per process (no rootfs write, no hand closure), D.orbits() materialises
  the partition of the 2048 classes in about thirty seconds.  computations/reports/
  coble_isotropic_orbits.py now checks the theorem on it, with the trap stated because it is easy to fall
  into: the partition has six orbits of sizes 1, 1, 496, 496, 527, 527, and the two 527's do NOT both
  consist of isotropic classes.  Classifying every orbit by the value of q gives (1, 0), (1, 1/2),
  (496, 1), (496, 3/2), (527, 0) and (527, 1/2); restricting explicitly to D.isotropic_elements() leaves
  exactly two orbits, of sizes 1 and 527, whose union is the whole isotropic set.  So the claimed {0} and
  one orbit of 527 hold, the group order 46,998,591,897,600 is reproduced, and the T_Co type (11,11,1)
  with it.  The paragraphs that follow record how the blocker was isolated, and are kept for that.
  The earlier state, when the partition did not materialise, was this: thm:coble-isotropic-class-orbits
  was *not* accepted as computed.  What the pinned library does give, on the same T_Co as the 528 itself, is the order:
  computations/reports/se_orbit_partition_repro.py builds B = <1> + U + E8(-1), twists to T_Co, takes
  the discriminant quadratic form (2048 classes) and the orthogonal group the library returns for it,
  and reports |Orth| = 46,998,591,897,600 = 2^21*3^5*5^2*7*17*31, which is prop:coble-discriminant-
  group's number exactly.
  What it does not give is the orbit decomposition, and the reason is a library performance defect,
  published in that file as a minimal specimen.  orthogonal_group().element_action().orbits() returns
  its object at once and is lazy; materialising it -- len(...) or list(...), the partition of the
  2048-point set -- did not return in over thirty minutes, and since
  TorsionFormOrthogonalGroup.orbit(x) is defined as element_action().orbits().orbit_of(x), there is
  no public single-orbit call either.  The pieces it is built from are cheap, timed in the same
  transcript: the discriminant form 3.3 s, the element enumeration 14 s, the group 0.01 s, its order
  38 s, its four generators 0.29 s, the represented action 1 s, one generator applied to one point
  immediate, and the closure of one orbit under those generators 3.3 s for 527 of the 528 singular
  classes.
  The repeated path, from frames captured inside the call: _orbits -> __iter__ ->
  _cardinality_decision -> _richcmp_ -> _decided_orbit_relation -> in_same_orbit ->
  _orbit_relation_decision -> _orbit_labels.  _orbit_labels is not a lookup but a recomputation, and
  two stacks show its two halves -- one at g_sets.py:370 in _permutation_from_point_map ->
  permutation_group(images), building permutation-group elements through GAP, and one at
  g_sets.py:359 in group_generators -> selected_group_resolution -> _computed_group_generators ->
  _engine_group -> finite_form_isometry_group, resolving the group through the Julia bridge.  So each
  pairwise relation decision over the point set rebuilds the permutation image of the group and can
  re-enter the group construction, where four generators are already in hand.  Memoising
  _orbit_labels, or closing orbits under the retained generators, would make the partition usable at
  this size; neither is done from this repository, and the specimen with its timings is the handover
  to the sage-extensions project.
  The theorem does not wait on it: its proof is Witt's extension theorem applied to two nonzero
  singular vectors of the nondegenerate plus-type form in dimension 10, and no step of that argument
  is computational.  What stays open is the computational support.  A draft of it along the closure
  route -- the library's group, generators, action and q, with only the closure loop written out --
  reaches one orbit of 527, and is deliberately not committed and not cited until the maintained
  action returns or the library owner rules on the route; the source claim is left standing on its
  proof in the meantime.


  Gamma versus Gamma_k: the two definitions, the map between them, and which orbit statement needs
  which.  The chapter's Gamma and AEGS25's Gamma_k are different groups, and the counts at the cusps
  belong to the second.  Nothing identifies them by matching numbers, and the point of this paragraph
  is to fix what each is, from the sources, so that no sentence has to.
  The arithmetic group.  400-group-actions.md defines Gamma <= Orth(T) generically -- an arithmetic
  subgroup, "a subgroup of finite index such as the discriminant kernel" -- with the 0-cusps of the
  Baily-Borel compactification in bijection with Gamma-orbits of primitive rank-1 isotropic
  sublattices, and then specializes: for T = T_En "the appropriate arithmetic group" has exactly 5
  orbits of primitive isotropic vectors, one of divisibility 1 and four of divisibility 2.  AEGS25
  make the same specialization with their groups named: Gamma_En = O(T_En) and Gamma_dP = O(T_dP) by
  their Definition, and the group the period quotient actually uses -- their script-Gamma_En -- is
  the image in O(T_En) of {g in O(L) : g I_En = I_En g, g(h) = h}, so that script-Gamma_En =
  Gamma_En cap Gamma_dP, of finite index in Gamma_En = O(T_En), the map F_En -> F_En^K having degree
  2^7*17*31 by Sterk's Remark 2.12 as they quote it.  Two things follow that the text has to keep:
  the five cusps are orbits of the twisted group (the manuscript's \gent), not of O(T_En); and since
  a finite-index subgroup has finer or equal orbits, quoting the count for the smaller group says
  nothing about whether the two orbit sets coincide.  The manuscript's symbol Gamma in the
  five-cusps chapter is that twisted group, and it is fixed there silently enough to be worth
  writing down.
  Written out, the book has four of these and they differ only in the subscript.  $\Gamma_{\En,2}$ --
  the dissertation's macro, which renders as $\Gamma_{\En,2}$ against AEGS25's script $\Gamma_\En$ --
  is the twisted group on $\ten$ that the period quotient uses; the coble chapters say of it exactly
  the two things AEGS25 say of theirs, that it is of finite index in the full Enriques group
  $\Gamma_\En$ and that it is the stabilizer of $\ten$ in $\Gamma_\dP$.  $\Gamma_{\En,2,e}$ is the
  cusp group, i.e. the $\Gamma_k$ of the next paragraph, and differs from $\Gamma_{\En,2}$ only by
  the $e$.  $\Gamma_{2d}$ is the degree-$2d$ K3 group of the Scattone chapter, settled in an earlier
  entry as the stable orthogonal group $\widetilde O^+(T_{2d})$.  $\Gamma_\Co$ is the Heegner
  chapter's monodromy group of the integral anti-invariant VHS of the universal K3 family over
  the cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)); it equals
  $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The integral local system does not
  descend to the surface stack $\mathcal C^{\mathrm{an}}$ (@prop:coble-cover-vhs-rigidification).
  The chosen labelled presentation instead has the monodromy group $\Gamma_\Co(B)$ of its
  pulled-back cover family (@def:coble-family-unpolarized(3)); its discriminant image is measured
  in $\Orth(A_{T_\Co},q)$ by @def:discriminant-rep. A bare $\Gamma$ belongs to the hypotheses of the cusp
  correspondence and should not be read as any one of the four.
  The lemma numbers, reconciled against the version of record.  The retained e-print's source order
  and the published numbering disagree by one in Section 3: assembling the e-print's numbered
  environments puts the cusp-lattice lemma (lem:cusps1345) at 3.9, where the published text prints it
  as Lemma 3.10, with its companions at 3.9 (the cusp-2 diagram, lem:cusp2) and 3.11 (the lift,
  lem:lift).  In Section 5 the two agree -- the ray-count lemma is Lemma 5.2 in the printed text,
  which is what the chapter cites, and 5.5 to 5.8 there are the statements the chapter cites as 5.6
  to 5.8 -- so the chapter's citations stand as written and the numbers used in GAPS are the printed
  ones: 3.10 for the cusp lattices and their index-two root sublattices, 5.2 for the ray counts.
  Reading the printed text also turns up the source of Lemma 5.7's 1-cusp half, which was recorded
  above as resting on an examination of the maximal parabolic diagrams at the 1-cusps and not done
  here: that examination is Lemma 3.13 of the same paper, which identifies the 1-cusps of F_En,2 with
  the maximal parabolic subdiagrams of the Coxeter diagrams of U + E_8^2 and U(2) + E_8^2 symmetric
  under one of the five involutions of Lemma 3.10.  So that half is a citation too, and no
  computation of 1-cusps is owed; what is owed is reading it against the printed lemma when the
  chapter next states the 1-cusp counts.
  The cusp group.  For primitive isotropic e in T_En, AEGS25's Definition puts the stabilizer in an
  exact sequence 0 -> U_e -> Stab_{script-Gamma_En}(e) -> Gamma_{En,2,e} -> 0, where U_e is the
  unipotent subgroup acting trivially on e^perp/e = T~_En.  Read off: the domain is the stabilizer of
  the cusp in the twisted Gamma_En; the kernel is U_e, exactly the elements acting trivially on
  e^perp/e; and the image Gamma_{En,2,e} therefore embeds in O(T~_En), with T~_En of rank 10 and
  signature (1,9).  AEGS25 write Gamma_k for the group induced on e^perp/e and state
  Gamma_k = Aut(G_r^k) lt W(G_r^k), citing Sterk.  W(Gamma_{En,2,e}), the reflection subgroup of the
  image, is by their Definition generated by the reflections in the roots alpha in T_En with
  alpha.e = 0 -- the roots of the folded diagram they compute -- so that the two factors of the
  formula have separate meanings: W is the reflection subgroup of the image, Aut is the rest.
  Which statement needs which.  Three groups are in play and they must not be interchanged:
    * the five 0-cusps, 5 = 1 + 4 split by divisibility: orbits of the twisted Gamma_En on primitive
      isotropic vectors of T_En.  Gamma_k does not act on T_En at all.
    * the Type II and Type III ray counts 4+4, 2+8, 3+15, 4+12, 5+17: AEGS25's lemma states them as
      rays in F^k/Gamma_k, so they need Gamma_k.  What the computations in this repository count is
      orbits of the labelled Coxeter diagram, i.e. of Aut(G_r^k).
    * Lemmas 5.6, 5.7 and 5.8 -- finiteness of W_irr, the toroidal/strictly-semitoroidal split, and
      the deletion rule with its counts: statements about the semifan and its cones with no group in
      them, except that 5.8's numbers are again per-cusp ray counts and so inherit the Gamma_k
      reading of the lists they delete from.
    * the Heegner chapter's Gamma_Co acting on the 528 isotropic classes of A_{T_Co}: a subgroup of
      the orthogonal group of a discriminant form, so neither of the above, and it should never be
      written Gamma without its subscript.
  What the bridge rests on, and why the citation closes it.  Given Gamma_k = Aut lt W, every count
  here is exactly a Gamma_k-count: W permutes the chambers of the fan, so every ray is W-equivalent to
  one in a fixed chamber, and what remains of Gamma_k on that chamber is its Aut factor permuting the
  simple roots, i.e. permuting subdiagrams.  That is the chapter's argument.  It needs the formula,
  and the formula is stated by AEGS25 for exactly the group this book uses: their Definition of the
  cusp group -- the exact sequence with kernel U_e and image Gamma_{En,2,e} -- and their section
  5.1, which writes Gamma_k = Aut(G_r^k) lt W(G_r^k) for the induced group on e^perp/e and cites
  Sterk.  Since the source audit above identifies the book's Gamma with that polarized Gamma_{En,2},
  the bridge is closed by citation and no independent lift is required of this repository.
  The equivariance obligation at the Coble-Enriques cusps, and its resolution.  The cusp
  correspondence first asserted a bijection of Gamma-orbits and was then downgraded to a statement
  about representatives, with the equivariance recorded as an open obligation: for every
  phi in Gamma_Co, an isometry phi~ of T_En with phi~ eta = eta phi.  The obligation is discharged for
  the stable group by thm:coble-strong-lifting: the section Ext with res o Ext = id, its image
  Ext(O~+(T_Co)) = Stab_{Gamma_En}(k), the kernel {1, s_k} of res, and the direct product for the line
  stabilizer, resting on Nikulin's extension criterion (Prop. 1.5.1 and Cor. 1.5.2, printed p. 111) and
  on the published descriptions of the two lattices, so the earlier route through the stabilizer step of
  thm:normalization is superseded.  For Gamma_Co itself the obligation stays conditional: the section is
  stated for O~+(T_Co) and the equality Gamma_Co = O~+(T_Co) is open (conj:gamma-co-stable), the
  labelled base proving only Gamma_Co(B) <= O~+(T_Co) (thm:gamma-co-is-stable(1)), so the section
  applies to the monodromy group only under that equality, together with Gamma_Co = Gamma_Co(B)
  (research#797, item 6).

  What the conditionality reduces to, so that it is not left as a bare unknown.  The forward
  inclusion fails as soon as the parameter space of the family meets a Heegner divisor of square
  $-4$ in $T_{\mathrm{Co}}$: a loop around such a divisor carries the reflection $s_\delta$, which
  lies in $\mathrm{O}^+(T_{\mathrm{Co}})$ and outside the discriminant kernel
  (@prop:gamma-co-reflective-set(3), @rmk:gamma-co-nodal-pair-proposal).  Two inputs are therefore
  missing, and both are named rather than assumed: a printed statement of the Picard--Lefschetz
  identification, which @prop:monodromy-contains-root-reflections takes as a hypothesis and
  @cons:lefschetz-periods states without a source; and the answer to which Heegner divisors of
  $T_{\mathrm{Co}}$ the parameter space meets, which neither [@DK13, Prop. 3.2, printed p. 513] (an
  open-subset statement that constrains no Heegner divisor) nor [@DZ01] (a classification paper,
  with no moduli, period or deformation statement) decides.  The routes closed, with their records,
  are: the Eichler criterion, which needs two hyperbolic planes and neither $T_{\mathrm{Co}}$ nor
  $T_{\mathrm{En}}$ has them (@prop:tco-no-hyperbolic-plane, @prop:ten-no-second-plane);
  transitivity of $\Gamma_{\mathrm{En}}$ on the primitive isotropic vectors of $T_{\mathrm{En}}$,
  false because that lattice is $2$-elementary (`coble_658-ten-transitivity-probe-run.txt`); and
  reading the collision of two nodes in [@DK13]'s classical model as producing a class of square
  $-4$ in $T_{\mathrm{Co}}$, which fails because the classes $e_0,\dots,e_{10}$ are algebraic on
  every member and vanish on none.
  The exact content, with the kernel checked
  because that is where it is easy to be wrong: K = T_Co^{perp T_En} = Z k with k = e~ - f~ and
  k^2 = -2; the gluing group is H = <(h/2, k/2)> in A_{T_Co} + A_K, of order 2 and isotropic because
  q(h/2) + q_K(k/2) = 1/2 - 1/2 = 0; every phi in O~+(T_Co) preserves H as phi + id_K, since phi-bar is
  the identity on A_{T_Co}, and so extends to T_En by Nikulin's extension criterion, which is
  thm:coble-strong-lifting's own step and not thm:automorphism-lifting-criterion read through
  thm:normalization, and the extension lies in Gamma_En.  Hence Ext: O~+(T_Co) -> Stab_{Gamma_En}(T_Co),
  phi |-> the extension fixing k.  Here is where the monodromy group stops: "phi-bar is the identity on
  A_{T_Co}" is the unproved inclusion Gamma_Co <= O~+(T_Co), and nothing below may be read for Gamma_Co
  without it.  Ext is injective, restriction is a left inverse, and restriction is not injective: its
  kernel is {1, s_k}, the reflection in the (-2)-vector k, which fixes T_Co pointwise and negates k.
  So the stabilizer of the vector k is Ext(O~+(T_Co)) and the stabilizer of the line Z k is
  Ext(O~+(T_Co)) x <s_k>; the equivariant assignment is the section fixing k, not restriction.  With
  it, eta(phi v) = Ext(phi) eta(v), so the object map descends to a map of orbit sets
  O~+(T_Co)\I(T_Co) -> Gamma_En\I(T_En).  That is the first step and it is now written down in the
  chapter for the stable group; under conj:gamma-co-stable the same sentences hold with Gamma_Co.
  The 0-cusp orbit map: fibre, image, and the two things settled.  With Phi: O~+(T_Co)\I(T_Co) ->
  Gamma_En\I(T_En), v |-> [eta(v)], and the stable groups fixed on both sides (O~+(T_Co) =
  Orth^+(T_Co)^* intersect ker rho_{T_Co}, Gamma_En = Orth^+(T_En)^*; AEGS25's larger
  Gamma^K_En = Orth(T_En) is a different group and now written with the K), the fibre over a target
  class [w~] is the double-coset set
  Stab_{Gamma_En}(w~) \ Y / Ext(O~+(T_Co)) with Y = {gamma : gamma^{-1}w~ in eta(T_Co)} -- stabilizer on
  the LEFT, Ext(O~+(T_Co)) on the RIGHT, the two actions being v_{h gamma} = v_gamma and
  v_{gamma Ext(phi)} = phi^{-1}v_gamma, with the converse giving the double cosets exactly.  The earlier
  Gamma_Co\Y/Stab was the reversed expression and is gone; nothing derives from it.
  Two results on the 0-cusp map, both by all-vector arguments rather than by sampling.  Surjectivity
  fails: every primitive isotropic v of T_Co has div_En(eta(v)) even, hence 2, so the divisibility-1
  cusp with boundary lattice (10,10,0)_1 is missed (prop:cusp-map-not-onto).  And injectivity holds, in two
  steps: because a Gamma_En element acts trivially on A_T_En, the class
  x-bar = x/2 in A_T_En of a divisibility-2 vector is Gamma_En-invariant, so eta(v) and eta(v') in one
  Gamma_En-orbit force v = v' mod 2T_Co (prop:cusp-map-separates-mod-two); and congruence mod 2T_Co is
  exactly equality of the classes v* = [v/2], on which thm:coble-zero-cusp-count(1) gives one
  discriminant-kernel orbit per class.  So each fibre is a single orbit
  (prop:cusp-map-injective), and no injectivity residue is left.  The same argument separates the two Coble 0-cusps the book knows: e' and f', the
  isotropic generators of the U(2) summand, are in different O~+(T_Co)-orbits
  (@lem:stable-orthogonal-not-transitive, whose group is the stable one) and incongruent mod 2, so their
  images are distinct -- Phi does not collapse them.
  What is a finite check and what is not: the divisibility identity
  div_En(eta(v)) = gcd(div_Co(v), beta_Co(v,h)/2), the evenness of both entries, the mod-4 vanishing
  that forces a even, and the class separation of e' and f' are verified on and for the representatives
  in computations/reports/coble_enriques_cusp_orbit_map.py; the two propositions above are all-vector
  arguments and do not rest on that transcript.
  The exact image locus is therefore: the Gamma_En-orbits of primitive isotropic vectors of T_En that
  meet eta(T_Co) and have divisibility 2 -- nonempty, containing the two distinct classes of
  eta(v_1) = eta(e') and eta(f') (v_1 is e', so those are two examples, not three), and disjoint from the
  divisibility-1 classes.  The divisibility-2 hypothesis in the separation argument is a property of image
  vectors only: a primitive isotropic vector of T_En can have divisibility 1, e~ being the example already
  used for nonsurjectivity, so the argument must start from x = eta(v) and cannot be run on T_En.
  The Heegner orbit decompositions: what the chapter proves, what it computes, and the state of the
  verification.  thm:coble-heegner-finite-orbits states three things: the image G of the integral
  stabilizer in Orth(A_S_En, q) has order |W(E_8)| = 696,729,600; the transported group G_Co has that
  order and acts on the 528 isotropic classes of A_T_Co with orbit lengths [1, 2, 120, 135, 270]; and the
  full stabilizer Stab_{Orth(q_T_Co)}(1/2 h~_Co) has order 94,755,225,600 and acts with [1, 255, 272].
  Its proof establishes only finiteness -- that is what the proof paragraph says -- and the remark records
  the three numerical assertions as "exact computations in the finite quadratic space A_T_Co ~ B/2B,
  carried out by stabilizing the four fibers of Q inside GL(B/2B) and then computing orbits on Q^{-1}(0)".
  So the orbit lengths are computed claims awaiting their certificate, not proved statements, and that is
  the status to read them with.
  The arithmetic consistency checks in that theorem can be, and are, made without any orbit computation:
  1 + 2 + 120 + 135 + 270 = 528 and 1 + 255 + 272 = 528, so each decomposition refines the 527 nonzero
  isotropic classes plus the zero class as @thm:coble-isotropic-class-orbits requires; the index relation
  136 * 696,729,600 = 94,755,225,600 holds; and 496 * 94,755,225,600 = 46,998,591,897,600 is the order of
  Orth(A_T_Co, q) reproduced by the maintained action.  What is *not* yet checked is the decomposition
  itself, under either group.
  The verification run, its bound, and its phase evidence.  The first copy was launched with a 2400 s
  bound; the call stabilizer_of_element alone took 2013 s of it, so even had the subsequent API existed
  there was no budget for the orbits, and the copy died on an AttributeError because the object returned
  is a G-set stabilizer without an orbit method.  The current copy was therefore launched with a 3 h
  bound -- raised once, at launch, not extended in flight, and it will not be extended further.  Its own
  transcript is empty for a defect of this harness, not of the library: the prints were block-buffered to
  the redirect, and the script now line-buffers so that any later run reports its phase.
  The copy's outcome, 2364 s of its 10800 s bound: it verified the class and the order twice over and then
  hit a *missing API*, not a stall.  Recorded in order: |Orth(A_T_Co, q)| = 46,998,591,897,600; 496 classes
  of value q = 1; the chosen class doubles to zero; its Orbit-orbit has 496 classes in 13.3 s, giving
  stabilizer order 94,755,225,600; stabilizer_of_element returns that same order in 2254.7 s; 528
  isotropic classes; 1984 stabilizer generators, and rebuilding them inside Orth(q) reproduces the order
  94,755,225,600.  Then subgroup.orbits() raises AttributeError, and so does the G-set stabilizer's: the
  subgroup returned by subgroup_on is a _GroupEngine object without an orbit method.
  The route, as published: provider c546077dce79a76eb32e92d080aa9c44e4c67552 carries the restriction
  interface and a subgroup-action regression, and the maintained form of it is
  elements = G.element_action(); inclusion = H.inclusion(); restricted = elements.restrict_action(inclusion),
  with restricted.act(h, x) = elements.act(inclusion(h), x).  The isotropic subset is then presented
  explicitly, FiniteGSets(H)(D.isotropic_elements(), lambda h, x: h(x)), and no H.orbits convenience is
  needed.  The certificate is rewritten to that route -- the earlier FiniteGSets call went through plain
  element application rather than the maintained act -- and it is pinned to c546077d, exported read-only
  into .scratch/se-provider-c546 beside the earlier export so that the finished copy is not disturbed.
  The earlier interface finding, kept: a
  subgroup object does not carry an orbit partition, and the object that does is the subgroup's *action*
  on the module, obtained by restricting the ambient action through the inclusion H -> G.  The interface
  constructs exactly that from an action map, FiniteGSets(H)(point_set, action) with action(h, x) = h(x),
  and it accepts a proper subset of the module -- so the isotropic-only partition, which is what the
  chapter's decompositions need, is expressible without any subgroup orbit method.  Both facts are checked
  at a scale that costs seconds in computations/reports/se_subgroup_action_route.py: on the order-4
  discriminant form of U(2), H = G.subgroup_on(generators) has no orbits() and no element_action(),
  FiniteGSets(H)(subset, lambda h, x: h(x)) constructs, and its orbits() returns the partition on a
  three-element subset ([1, 2]) and on all four classes ([1, 2, 1]).  So H.orbits() and an inherited
  element_action() were the wrong calls, not a missing capability, and this paragraph records that rather
  than filing a contract request that the interface already answers.
  The earlier handoff, kept for the record of what was looked for: for the full
  group the repair gave TorsionFormOrthogonalGroup.orbits() and orbit(x); for a *subgroup* there is no
  counterpart.  stabilizer_of_element(x) returns a G-set stabilizer with order() and group_generators()
  but no orbits(); G.subgroup_on(generators) returns a group whose order() is correct and which likewise
  has no orbits(); and TorsionFormOrthogonalGroup.element_action() -- the object whose orbits() the repair
  made usable -- has no subgroup analogue.  What is needed is either an orbit method on a subgroup of the
  formed-module orthogonal group, or stabilizer_of_element returning an object that carries the module
  action.  Cost data for the owner: the full partition of 2048 classes takes about 30 s and one orbit
  13 s, while stabilizer_of_element alone takes about 2255 s on a group of order 4.7e13, so the missing
  piece is not the expensive one.
  Until that lands the two decompositions of thm:coble-heegner-finite-orbits stay unaccepted, and the
  order 94,755,225,600 with the value-1 fiber being a single 496-orbit are the two facts that *are*
  established.
  What can be measured about the running copy without a stack sampler (py-spy and gdb are absent and
  /proc/<pid>/syscall is unreadable): the sage process is in state R with bursts at about 100% CPU (80 to
  490 ticks per five-second window), while its Julia bridge is in state S and gained *zero* CPU ticks over
  the same windows with RSS flat at 1.8 GB.  So the run is not in repeated construction or engine
  admission, and it is not deadlocked: it is spending its time in Python, in the first step after the
  stabilizer (group_generators, subgroup_on, or the subgroup's orbit partition).  There is consequently
  no engine-admission handoff to publish; the only owner-facing facts already established are the 2013 s
  cost of stabilizer_of_element and the missing orbit method on its return value, both recorded above.
  Known phases from the completed copy: q = 1 for the chosen class plus its doubling to zero, 13 s for the
  496-element Orbit-orbit, and 2013 s for the stabilizer's order -- all reproduced in this copy before the
  step it is now in.
  The corpus-first search, done for the obligations recorded here, with its result scoped.  Before
  recording the remaining items as gaps, the formalization corpus was queried as AGENTS.md requires
  (search the formalization corpus first, always on), through its API at
  https://formalization-corpus.dzackgarza.com/api/search, on four questions: Witt extension for isometries
  of primitive sublattices; transitivity on primitive isotropic vectors under an orthogonal group; the
  stable orthogonal group as a discriminant kernel; characteristic vectors of quadratic forms modulo two;
  and the splitting of even unimodular lattices by a hyperbolic plane.  What came back was roadmaps and
  index files rather than formal theorems -- TauCetiRoadmap's IntegralLattices/Suggested and
  QuadraticFormInvariants/Suggested, Mathlib.lean's index, and TauCeti's Cancellation.lean and
  Modular.lean as the closest real material -- so on the corpus as currently indexed there is no formal
  statement of James' integral Witt theorem, of the split-maximal isotropic transitivity, or of the image
  of a stable orthogonal group in the orthogonal group of its discriminant form.  Per the same rule this
  is a dated, scoped negative -- not found at the index the corpus holds -- and not a claim that nobody
  has formalized them; and for lattice theory over rings the corpus explicitly defers to the literature,
  which is where the citations here point (James for the odd rank-one case, Dawes for the even split
  case, Nikulin for the gluing).
  What the project's own formalization does already carry, and what the prose now cites rather than
  restating: formalization/coble-enriques/Splitting.lean has splits_of_unimodular and
  det_eq_mul_of_unimodular_block_diagonal, i.e. the correct-hypothesis form of the orthogonal splitting
  -- unimodularity of the restricted Gram, not primitivity -- which is exactly the point at
  moduli-construction.md where the integral splitting of a primitive embedding was corrected; and
  IsotropicPlanes.lean has the objects of the cusp statements themselves, IsIsotropic, IsIsotropicPlane,
  IsPrimitivePlane, O_T_Co and SameOrbit.  So the definitions the cusp correspondence works with are
  already formalized in this repository and are cited there; the two items that remain open -- the plane
  statement for B and the stable-level stabilizer image -- are open for want of a source theorem, not for
  want of a definition.
  The plane-transitivity claim: an open source obligation, with the evidence.  thm:unpolarized-cusps
  asserts transitivity of O(I_{2,9}) on primitive isotropic lines *and planes*, citing [@Wal62; @DK13].
  The two citations were checked and neither carries the plane half.  Dolgachev--Kondo [@DK13] is
  arXiv:1201.6093, on the rationality of the Coble and nodal-Enriques moduli spaces: its §2 introduces
  O(L), O(A_L) and O(L)^*, its §3 the period domains, and the words "isotropic", "transitivity" and "orbit"
  do not occur anywhere in the text -- zero occurrences, not few -- so it contains no orbit statement at
  all.  Wall [@Wal62] is not in the retained corpus and Math. Annalen is not freely available; its content
  as the literature records it is a classification of *vectors* by norm, divisor, index and type under
  r - |s| >= 4, which is the line half and says nothing about subspaces.  James' inequality does not reach
  the case at hand either: rank-two J needs 2(2+1) = 6 against r - |s| = 4.
  The reduction the obligation now has, so that the next attempt is targeted rather than a survey.  Plane
  transitivity decomposes along an isotropic line: if $l\subset J$ is a primitive isotropic line of a
  primitive isotropic plane $J$, then $J/l$ is an isotropic line in $l^\perp/l$, which here is the
  two-elementary lattice $\latI_{1,8}(2)$ of rank $9$ and signature $(1,8)$, and conversely.  So plane
  transitivity would follow from three ingredients: line transitivity in $L = \latI_{2,9}$ (which is
  established, by Wall's vector invariants and James), line transitivity in $\latI_{1,8}(2)$, and the
  lifting of isometries of $l^\perp/l$ to isometries of $L$ fixing $l$.  The third is *not* asserted to be
  a discriminant-kernel condition: the question is about the full orthogonal group and its stabilizer,
  not about the kernel of the discriminant map, and no constraint of that kind is derived here.
  Neither cited theorem reaches $\latI_{1,8}(2)$: its $r-\abs{\fs}$ is $9-7 = 2$, below the $4$ both Wall
  and James require.
  The middle ingredient is *not* accepted.  The first version of prop:rank-nine-line-transitivity claimed
  transitivity on primitive isotropic *vectors* for Orth and Orth^+, and both halves of that are withdrawn.
  The component-switching map it used -- v |-> v, w |-> w + tv, M |-> -M in the splitting L = P perp M --
  is not an isometry: with v^2 = w^2 = 0 and (v,w) = 1 one has (w + tv)^2 = 2t, so Gram preservation fails
  for every t != 0.  That is checked exactly in computations/reports/sigma_t_not_an_isometry.py and its
  transcript, not argued in prose.  What survives is the *line* statement, and for the component it needs no
  construction at all: -id fixes every line and lies in Orth \ Orth^+, since it interchanges the two
  components of the positive cone in signature (1,8) (lem:minus-identity-spinor-norm), so Orth and Orth^+
  have the same orbits on lines.  The
  vector-level statement is not a single orbit either: by prop:rank-nine-vector-transitivity Orth^+ has
  exactly two, v and -v, the two sides of the positive cone.  The target of the manuscript's cusp statements
  is lines (Baily-Borel cusps are orbits of primitive isotropic lines), not vectors.
  Two further points from the audit of the splitting step.  The corollary used is cor:hyperbolic-splitting,
  whose hypotheses are a nondegenerate unimodular lattice with a primitive isotropic vector, and which for
  odd L produces the odd hyperbolic plane I_{1,1} and not U; the proof now says so.  And the rank-7 input --
  uniqueness of the odd unimodular negative-definite lattice in rank 7 -- is *assumed* in the proposition
  rather than cited: it is the low-rank classification of odd unimodular forms, and a primary source is owed.
  The earlier, unaccepted version: prop:rank-nine-line-transitivity shows that Orth(I_{1,8}) -- and Orth^+(I_{1,8}), and the same
  for the twist -- acts transitively on primitive isotropic vectors.  The proof is the splitting argument:
  for primitive isotropic v in the unimodular lattice, beta(v,-) is surjective, so v lies in a unimodular
  hyperbolic plane P, which splits L = P perp M by cor:hyperbolic-splitting with M unimodular of signature
  (0,7); rank 7 forces M odd, and the odd unimodular negative-definite rank-7 lattice is I_{0,7}.  The one
  classical input is that last uniqueness of odd unimodular forms in rank <= 8, flagged in the proof rather
  than hidden.  The component statement needs an element of Orth \ Orth^+ fixing v, and one is written down:
  sigma_t sends v to v, w to w+tv, M to -M, is an isometry for every t, and reverses the positive ray for a
  suitable t; composing with it puts any transiting isometry into Orth^+.  So obligation (A) is closed, for
  both O and O^+, and the manifold of "two unresolved statements" is now one.
  What is *not* obtained: plane transitivity, which is a statement about subspaces and not a corollary of
  the vector argument, and nothing about proper arithmetic subgroups.
  The earlier position on this ingredient, kept for the record, was that it was settled only as far as the
  discriminant can settle it:
  computations/reports/line_transitivity_I18_2.py computes, at provider c546077d, the maintained orbit
  partition of Orth(q) on the 512 classes of $A$ for $\latI_{1,8}(2)$, rank 9, signature (1,8), determinant
  512: six orbits of sizes 1, 1, 120, 120, 135, 135, of which two lie in the isotropic classes, of sizes
  *1 and 135* -- the zero class and the 135 nonzero ones.  The distinction matters and a first reading of
  that output was wrong because of it: a primitive isotropic vector of $\latI_{1,8}(2)$ has divisibility
  2, so $v/2$ is outside $L$ and its class is nonzero, hence the zero class-orbit is not attained by any
  primitive vector and every primitive isotropic vector has its class in the single 135-element orbit.
  The discriminant therefore separates *nothing* among the vectors in question and cannot decide line
  transitivity in $\latI_{1,8}(2)$ either way.  So the obligation stands as exactly two statements -- the
  Eichler-type step at $r-\abs{\fs}=2$, and the lifting -- and the first has been shown not to be
  reachable from the discriminant alone.
  What the sources therefore support is the line half only, and the plane half is marked in the chapter as
  an open source obligation: the statements that use it are supported at the planes actually exhibited --
  J and its image in the cusp correspondence -- and not as a claim that every primitive isotropic plane of
  I_{2,9} lies in one orbit.  No replacement is invented; the next step is to find a source or an argument
  for subspace transitivity, and the formalization corpus was queried for one
  ("isotropic plane transitivity orthogonal group lattice") without a hit on this statement, which is a
  scoped negative at the corpus's current index.
  The odd-lattice justification, sourced -- and narrowed once, because the first version was too broad.
  The proposition was stated for every unimodular L with r - |s| >= 4, and that is false: James extends
  only isometries that preserve characteristic status, and isometries preserve it always, so transitivity
  fails as soon as both a characteristic and an ordinary isotropic vector exist.  I_{2,2} is the
  counterexample -- r - |s| = 4 - 0 = 4, with c = (1,1,1,1) characteristic of square 0 and v = (1,0,1,0)
  ordinary of square 0 -- and it is verified with the maintained lattice operations in
  computations/reports/james_characteristic_counterexample.py.  What makes B = I_{2,9} different is a
  congruence, not the rank inequality: a characteristic vector of I_{p,q} has odd coordinates and square
  p - q mod 8, which is 1 mod 8 for I_{2,9} and 0 mod 8 for I_{2,2}, so in B no characteristic vector is
  isotropic and the clause is vacuous.  The proposition is now stated for B alone, the universal claim
  "no isotropic vector is characteristic" is gone, and the two statements it does not give -- O^+, and
  planes, and stable-level descent -- remain separate.
  The sourced statement itself.  The transitivity the Coble chapter needs for the odd
  B = I_{2,9} has a primary source that no even-lattice hypothesis obstructs: James' integral Witt theorem
  [@Jam68, Theorem, p. 303], which takes L *unimodular* -- no parity assumption -- and extends an isometry
  between primitive sublattices J, K of ranks with r(L) - |s(L)| >= 2(r(J)+1) exactly when it preserves
  characteristic vectors.  The paper has been read at the statement: the definitions of primitive
  (divisor 1), of characteristic (a.b = b^2 mod 2 for all b), and the theorem are as quoted, and the
  theorem is an "if and only if" on the characteristic clause.  For B: r - |s| = 11 - 7 = 4 and a
  primitive rank-one J needs 2(1+1) = 4, so the inequality holds with equality; the clause is vacuous
  because a characteristic vector of I_{p,q} has all coordinates odd, hence square = p - q mod 8, which in
  I_{2,9} is -7 = 1 mod 8, while an isotropic vector has square 0.  So Orth(B) is transitive on primitive
  isotropic vectors by that theorem, and the earlier caveat -- that the even-lattice results do not cover
  the odd B -- is now a caveat with a replacement rather than a gap.  Two limits are kept: rank-two J
  would need 6 > 4, so nothing is claimed for primitive isotropic *planes*; and the theorem says nothing
  about the image of an integral group in Orth(q), which is the stable/level-2 descent question and stays
  open exactly as recorded in the preceding paragraph.
  The odd-lattice question as it stood before that source was found.  The B = I_{2,9}
  transitivity question is bypassed rather than transferred: what the fibre/image criterion needs is not
  Orth^+(B)-transitivity but the Gamma_En-orbit of the (-2)-vector k inside T_En, and that is a finite
  orbit problem, so the criterion is decidable without any even-lattice theorem.  In closed form: w~ is
  in the image iff some gamma in Gamma_En carries it into k^perp, iff beta(w~, gamma^{-1}k) = 0, iff w~
  is orthogonal to a (-2)-vector in the Gamma_En-orbit of k; the (-2)-vectors of T_En are the solutions of
  2ab + y^2 = -2 with y in the U(2) + E8(2) block, a finite set, since y^2 is a multiple of 4 and the
  U-coordinates satisfy a fixed Diophantine condition per y.  The necessary condition "orthogonal to some
  (-2)-vector" is NOT sufficient, and the candidate 2e~ + e~' shows it: it is primitive isotropic of
  divisibility 2 with the same boundary lattice type (10,8,0) as eta(v_1), and it is orthogonal to the
  (-2)-vector e~ - f~ + f~', so the cheap test does not exclude it.  Whether that vector lies in the
  Gamma_En-orbit of k is exactly what is not decided here: an earlier draft of this argument claimed no
  such vector existed, on the mistaken identity beta(k', 2e~ + e~') = 2b (it is 2b + beta(y, e~')), and
  that claim was withdrawn before publication.  So the transcript records the criterion and the witness,
  not a conclusion.
  The subgroup-descent citation, audited before it is used, and the exact gap.  The manuscript's route to
  the same-mod-2 fibre question is the reduction map v |-> v* in A_{T_Co} and the finite orbit
  decomposition, with the descent from rho(Gamma_Co)-orbits on the finite group to Gamma_Co-orbits on
  primitive vectors attributed to [@Daw22].  That attribution does not hold as written, and it fails on
  both presentations of the lattice.  Dawes assumes even lattices from §1.1, and the split-maximal
  stabilizer results of his §3.1 and §3.2 assume a U^{oplus2} decomposition; T_Co is even but is not
  U^{oplus2}-decomposable -- the Eichler remark in the same section proves T_Co contains no copy of U --
  while the odd B = U + U + I_{0,7} has the decomposition but lies outside the parity hypothesis.  So
  neither lattice satisfies both hypotheses, and no descent is available for Gamma_Co from that source.
  The same mismatch sits one level down, in the book's own theorem: thm:split-maximal-isotropic-
  transitivity is stated without a parity hypothesis, proved by citation to Dawes §3.1, and applied in
  this chapter to the odd B, so it now carries an explicit caveat and the applications to B inherit the
  gap.  What survives is one-directional: for a group that fixes every class of A_{T_Co} -- which
  O~+(T_Co) does, and Gamma_Co does under conj:gamma-co-stable, its discriminant action being otherwise
  unknown -- vectors in different classes lie in different orbits, so the finite count is a lower bound
  for the integral one
  and never an upper one.
  Consequence for the cusp correspondence, stated rather than glossed: the mod-2 invariant of
  prop:cusp-map-separates-mod-two is the discriminant class v*, since for divisibility 2 the class of v/2
  is v*, so the fibre question is a question about the group studied in the discriminant-orbits section
  and not a new invariant; and injectivity *is* concluded, without the descent that the audited theorem
  would have supplied: thm:coble-zero-cusp-count(1) is that descent, one discriminant-kernel orbit per
  isotropic class, so the stable group needs nothing from [@Daw22] here (prop:cusp-map-injective).  What
  is not concluded is the same statement for Gamma_Co, the monodromy group: the map proved injective has
  O~+(T_Co) on the source, and Gamma_Co = O~+(T_Co) is conj:gamma-co-stable, proved on the labelled
  base only in one direction, Gamma_Co(B) <= O~+(T_Co) (thm:gamma-co-is-stable(1)), with Gamma_Co =
  Gamma_Co(B) the comparison of research#797, item 6, so the two agree under that conjecture only.  Surjectivity onto
  the divisibility-2 locus is a further, independent question, stated in the chapter as: does some
  Gamma_En element carry a divisibility-2 primitive isotropic w~ into eta(T_Co) = k^perp, equivalently is
  beta(w~, gamma^{-1}k) = 0 for some (-2)-vector in the Gamma_En-orbit of k.  Neither implies the other.
  Whether every divisibility-2 Gamma_En-orbit meets eta(T_Co) is now the whole of the residue, and it is
  a question about the target.  All of this is about
  rank-1 isotropic lines, i.e. 0-cusps; the rank-2 (plane, 1-cusp) fibre is a separate question and
  nothing here is asserted about it.
  Finally, the two maps must not be conflated in the manuscript: the arrow of the correspondence figure
  records a matching of boundary-lattice *types* at the displayed representatives, which is what the
  lemmas prove, while the stable cusp-orbit map is Phi, defined and equivariant (thm:coble-strong-lifting),
  not onto (prop:cusp-map-not-onto) and injective (prop:cusp-map-injective).  The chapter now says so, and
  no bijection claim survives anywhere:
  the original statement is refuted, not merely weakened.
  Two prose corrections went with it.  The target of the map is the ambient quotient
  B(T_En)/Gamma_En and not the moduli space F_En = (B(T_En) minus H_{-2})/Gamma_En of
  moduli-construction.md: every period of T_Co is orthogonal to k and k^2 = -2, so the image lies in
  the Heegner divisor H_{-2}/Gamma_En and in no open complement of it -- thm:normalization's statement
  and proof now say "closed subvariety of the ambient quotient, namely of its Heegner divisor" instead
  of "of F_En", which as F_En is defined was false.  And rmk:descent-of-an-equivariant-inclusion
  overstated what descent needs: a set map of orbit spaces exists as soon as orbits are carried into
  orbits, pointwise, with no uniform assignment; a homomorphism is sufficient and stronger, and it is
  the strong form the geometry uses (equivariance, comparison of stabilizers).  The remark now
  separates the two and says which one the theorem supplies.
  What must *not* be used to close the Gamma_k bridge, and why the obvious argument fails.  It is tempting to say that
  Aut(G_r^k) lies in O(T~_En) because an automorphism of the Gram-labelled diagram permutes a
  rationally spanning set of root vectors, so its matrix is integral with integral inverse.  That
  argument is wrong here, and AEGS25's Lemma 3.10 is where it fails: in all five cases the folded
  roots generate an index-two sublattice of the fixed lattice T~_En = T~_dP^{J=1}, not the lattice
  itself.  A permutation of the roots therefore preserves the index-two root lattice and says nothing
  about the full boundary lattice; passing to it requires showing the glue of the index-two overlattice
  is preserved, which is a different and stronger statement.  So the containment is not established by
  spanning, and this paragraph records it as unproved rather than as an oversight.  The same lemma
  also fixes the lattices the chapter displays: U(2) + E_8(2) at cusp 1 and U + E_8(2) at cusps 3, 4
  and 5 (U + E_8(2) at cusp 2 by their cusp-2 lemma), which is what the computed quotient invariants
  say independently -- (10,10,0) at cusp 1 and (10,8,0) at the other four, in
  computations/reports/enriques_cusp_boundary_labels.py.  The chapter had U(2) + E_8(2) at cusps 3, 4
  and 5, contradicting both the lemma and those invariants, and the three displays are corrected to
  U + E_8(2) with the lemma cited.  If the lift question is ever wanted on its own, it is bounded: for
  each of the five diagrams and each of its at most 8 automorphisms, lift the induced permutation
  through the roots of T_En orthogonal to e, and check that it preserves the *full* boundary lattice --
  not only the index-two root lattice -- and fixes e.  That is the check Lemma 3.10 makes necessary
  and it is not done here, because the citation above already carries the claim.

  The plane obligation, discharged internally -- and the two slips that came with the discharge.  The entry
  above records plane transitivity for I_{2,9} as an open source obligation, and that entry is now
  superseded: thm:plane-transitivity-tco proves transitivity of Orth^+(T_Co) on primitive isotropic planes
  from the split unimodular model, with the isotropic reduction l^perp/l = I_{1,8} computed at the owner in
  computations/reports/split_quotient_I18.py, the lift phi |-> id_P perp phi shown surjective, and the
  component read off def:period-component-character rather than assumed.  Two steps of that proof needed
  fixing, and both are of the kind that reads as correct until the placement is checked.  First, the
  component step: the element that moves a transiting isometry into Orth^+ has to fix the *target*, and
  id_P perp (-id_M) built at the source fixes the source line while carrying the target line away; with
  sigma' = id_{P'} perp (-id_{M'}) at the target chi_per(sigma') = (+1)(-1) = -1, and chi_per being a
  character, sigma' g carries l to sigma'(l') = l'.  It is the product and not a conjugate; the last step
  had the same slip, writing id_P perp phi into the stabilizer of l' where the splitting in force is the one
  at l', and it is now id_{P'} perp phi.  Second, thm:unpolarized-cusps still ended by calling plane
  transitivity an open source obligation, in the same proof block whose *Planes* half cites the theorem that
  proves it; that paragraph is gone, replaced by the statement that the obligation is discharged by an
  argument rather than a citation and that the Gamma_Co-analogue of either half is untouched.
  The same theorem's Orth^+ claim had no proof, and that is item 5 of the handover's open list, now closed.
  The line half is Wall and James, both Orth-statements, and the Lorentzian shortcut -- multiply by -id,
  which fixes every line -- does not transfer: in signature (2,9) the centre -id is *inside* Orth^+, its
  determinant on the positive plane being (-1)^2 = +1.  The proof now carries the target-side step, at a
  primitive isotropic line, for both halves, and it records the consequence that for (2,9) line transitivity
  gives transitivity on primitive isotropic *vectors* too, since -id supplies the sign -- which is what the
  downstream citations of thm:unpolarized-cusps assert, and which stays false in (1,8): there the two orbits
  of prop:rank-nine-vector-transitivity are v and -v, and the passage between them is the sign, not the
  group.
  The plane's own invariant, and the formula that was wrong in the first draft of the correction.  The
  open-problems item that had declared a plane to have no discriminant invariant now says which invariant it
  has, and the first version of that correction named the wrong object: J^vee/J for the *restricted* form is
  infinite, since b vanishes on J and the dual condition is then vacuous.  What is finite, and what an
  isometry does preserve, is the subgroup that J cuts out of A_{T_Co}, namely (T_Co^vee cap J_Q)/J with
  T_Co^vee = {x : b(x,T_Co) in Z}, together with the form induced on J^{perp T_Co}/J (that second one is the
  quotient computed at the owner, not a dual).  For the exhibited plane J = <e', 2h + a_1 + a_2> every
  primitive vector has divisibility 2, so that subgroup is (Z/2)^2 inside A_{T_Co} of order 2048, with zero
  pairing, while J^{perp T_Co}/J = I_{0,7}(2); the two halves are computed in
  computations/reports/plane_gluing_subgroup.py -- integral linear algebra in Fractions, no Sage, so the
  certificate does not share a code path with the maintained isotropic quotient -- and in
  computations/reports/one_cusp_plane_quotient.py.  Whether these invariants separate the Gamma_Co-orbits of
  planes remains open, and the number of 1-cusps of F_Co with it.

  The subgroup conventions, audited where one symbol was doing two jobs -- plus one defect that is not a
  convention.  Three things.
  First, undefined notation.  open-problems.md and 475-our-cusps.md wrote Orth^*(T) for the discriminant
  kernel, a symbol defined nowhere in the tree; the defined object is \discriminantkernel{L} = ker(psi) for
  psi: Orth(L) -> Orth(A_L), introduced in the lattice-theory foundations and used everywhere else.  Both
  sites now say \discriminantkernel.  The macros themselves are not in the markdown at all: they live in
  writing/.book/.assets/mathjax-macros.html, where \gent is Gamma_{En,2} and \discriminantkernel{#1} renders
  as Orth^{discker}(#1) -- that file is where a later reader should look, and where the dissertation's
  pandoc build takes them from too.
  Second, the two-group question at the open problem is now stated so that it can be answered.  For T_Co,
  Gamma_Co = Orth^+(T_Co) cap ker, and chi_per takes values in {+1,-1}, so [ker : Gamma_Co] <= 2 and the two
  orbit counts agree exactly when the kernel holds no component-reversing element.  Counts may be fed from
  one group to the other in one direction only: lem:stable-orthogonal-not-transitive uses nothing but
  triviality on A_{T_Co}, so its non-transitivity holds for the whole kernel, while an orbit statement for
  the kernel says nothing about Gamma_Co.
  Third, the defect.  475-our-cusps.md's proof of Ste91's Lemma 4.2.1 -- divisibility-one vectors form one
  orbit -- ran "v ~_{ker(T_En)} e and thus v ~_{gent} e", with gent = Gamma_{En,2} the twisted group of the
  period quotient.  That implication is invalid as it stands: a subgroup's orbits refine the ambient group's,
  so kernel-equivalence does not descend to the twisted group, and thm:orbit-classification-sterk, quoted
  from Ste91's Cor. 3.3, compares Gamma_{En,2} with nothing.  The proposition cites Ste91 Lemma 4.2.1
  directly, so the statement is presumably the source's and the derivation was what went wrong; the proof now
  derives the kernel statement explicitly and says that the stated form is quoted from the source.  What
  would close it is Ste91's Lemma 4.2.1 as printed, naming its group: the paper is not retained here (no copy
  of Ste91 under .scratch/refs), so this is a scoped gap rather than a refutation -- and if Sterk's lemma is
  stated for the twisted group, the alternative repair is to restate thm:orbit-classification-sterk with the
  group Cor. 3.3 actually produces.
  The second exhibited plane's gluing, computed.  prop:tco-split-maximal's plane, spanned by isotropic
  generators of the two hyperbolic summands of B = U + U + I_{0,7}, carries the same gluing datum as the cusp
  correspondence's plane: both generators have divisibility 2 and the subgroup cut out of A_{T_Co} is
  (Z/2)^2 with zero pairing, now computed in both presentations in plane_gluing_subgroup.py.  The agreement is
  forced by thm:plane-transitivity-tco, the two being one Orth^+ orbit, so it is a check that the invariant is
  an invariant rather than a separator for this pair: on these two planes it cannot witness a Gamma_Co
  difference even if one exists.

  Orbit splitting for the kernel of a character -- and the Coble instance, which is settled.  The entry above
  stated "[ker : Gamma_Co] <= 2, so the two counts coincide exactly when the kernel has no component-reversing
  element".  That is wrong, and wrong in the way the index invites: a subgroup of index two can have the same
  orbits as the group containing it (when each orbit's stabilizer meets the nontrivial coset) or half as many
  (when none does), and the index sees neither.  The correct statement is per orbit, and it is now
  lem:character-kernel-orbits: for a character chi : G -> {+1,-1} with kernel H, Hx = Gx exactly when Stab_G(x)
  contains an element with chi = -1, and the number of H-orbits exceeds the number of G-orbits by the number of
  G-orbits whose stabilizers lie in H.  computations/reports/orbit_splitting_criterion.py checks it orbit by
  orbit on the orthogonal groups of A_1^n and D_4 acting on roots, on norm-4 vectors, on L/2L and on root
  lines, and exhibits both outcomes with chi onto G: Orth(A_1^2) on the four roots has equal counts, its
  regular action has unequal counts.
  Applied to T_Co the instance goes the unexpected way, and both halves are now proved, as
  prop:discriminant-kernel-orbits.  The groups differ: B = I_{2,9} is odd, so it has a unit vector v, and the
  reflection s_v is integral, is the identity modulo 2B -- hence lies in the discriminant kernel -- and has
  chi_per = sgn(-q(v)) = -1 because q(v) = 1/2 > 0.  So the kernel is not inside Orth^+, and it has index 2
  over Gamma_Co.  And yet the partitions coincide: for a primitive isotropic line L the splitting
  L^perp = L perp I_{1,8} gives a unit vector v perpendicular to L, so s_v lies in Stab_K(L) and has
  chi = -1, which by the criterion makes every kernel orbit Gamma_Co-stable.  Vectors and lines give the same
  count for either group, since -id lies in Gamma_Co: it acts trivially on the 2-torsion A_T_Co and has
  chi_per = +1.  Consequence for the manuscript: the open problem's two counts are one count.  The number of
  orbits is still open, at least two and with no upper bound.  Of the certificate, the reflection identities
  are checked exactly and the witness is sampled at 25 primitive isotropic vectors; the statement for every
  line is the splitting argument and not the sample.
  The plane invariant, corrected a second time.  The first repair named J^vee/J, which is infinite for the
  restricted form; the second called "(Z/2)^2 with zero pairing is an isometry invariant and hence a candidate
  separator", which is a contradiction in terms, an isometry invariant being constant on all planes because
  Orth^+ is transitive on them.  The datum that is not an isometry invariant is the subspace
  J-bar = (T_Co^vee cap J_Q)/J <= A_T_Co, the image of J in T_Co/2T_Co = B/2B: Gamma_Co fixes it because
  Gamma_Co acts trivially on A_T_Co, while an isometry g carries it to the image of g(J).  A_T_Co has 23715
  two-dimensional totally isotropic subspaces, so the datum is far from constant; whether it separates the
  Gamma_Co-orbits is open, with the number of 1-cusps.  For the two planes the book exhibits only the type has
  been compared, and that is forced; comparing the subspaces needs an identification of the two presentations
  of T_Co that the book does not construct, and that is the concrete blocker for the exhibited pair.
  The Ste91 premise, kept open and made exact.  thm:orbit-classification-sterk, and the Ste91 Lemma 4.2.1 of
  475-our-cusps.md, rest on a paper that is not retained here, and this audit could not close that.
    * The formalization corpus (https://formalization-corpus.dzackgarza.com/api/search) returns 0 matches on
      2026-11-01 for "Sterk compactifications period space Enriques surfaces Lemma 4.2.1 discriminant kernel"
      -- a dated, scoped negative at the corpus's current index, not a claim that nobody formalized it.
    * The primary text is not reachable from this VM: eudml.org/doc/174253 answers 403, and the Radboud
      repository's copy of Sterk's 1988 thesis answers 403 to a scripted fetch.  Both refuse automated access
      and were not worked around.
    * What the retained secondary sources say.  AEGS (aegs_src/en.tex, the section "Cusp diagram of F_En")
      attribute the five 0-cusps to Sterk's computation of the cusp diagram of the Baily-Borel
      compactification of F_En = D(T_En)/script-Gamma_En, i.e. of the period quotient by the twisted group.
      Koca--Sertoz (arXiv:math/0509687, Sec. 3) report Sterk's isotropic vectors "for notation see [10,
      propositions 4.2.3 and 4.5]" and his orbit split of e from the other four, and name no group in that
      sentence.
  So the group Sterk's own statement uses is unverified here, and the manuscript keeps his group as the stated
  one instead of substituting another: no other group is proposed, and the citation is marked as a quotation.
  Two things a later reader can do that this audit could not: read Lemma 4.2.1 and Cor. 3.3 in the paper, and
  check the item numbering -- the book cites "Lem. 4.2.1" while the secondary source cites Propositions 4.2.3
  and 4.5 for the orbit statements it reports.
  The Heegner run, terminal state.  jmvxrnrry (cap 10800 s, no restart, no duplicate) ended timed_out at the
  cap.  Its transcript closes at "stabilizer generators: 1984": the three-orbit partition [1, 255, 272] of the
  528 isotropic classes under the finite stabilizer is printed and partition-checked (disjoint, covering,
  singleton equal to {0}), while the block asserting that each of the 1984 generators fixes the chosen class
  and preserves q on all 528 classes never ran.  The [1, 255, 272] entry above therefore stays a computed
  claim with a checked partition and an unchecked generator-invariance step; it is not closed.

  The acceptance route for the Heegner generator checks, audited but not changed.  The capped run's last block
  asserted two properties of each of the 1984 stabilizer generators: that it fixes the polarization class, and
  that it preserves q on all 528 isotropic classes.  What the maintained layer offers for those two, read at
  provider c546077d rather than guessed from the element type:
    * the group and its action.  T.discriminant_quadratic_form() gives the torsion form module; its
      orthogonal_group() is TorsionFormOrthogonalGroup (torsion_form_modules.py:1195), whose generators come
      from the engine group (OSCAR's normal-form algorithm for the 2-primary part, GAP's GO for odd elementary
      parts: _engine_orthogonal_group, line 1752).  element_action() (line 1512) is
      _torsion_form_element_action (line 678): the G-set FiniteGSets(G)(form.elements(), lambda g, x: g(x)),
      i.e. the action IS application of the isometry's forward map.  Restriction to a subgroup goes through
      GObjects.restrict_action (g_objects.py:1645) and FiniteGSets(H)(points, action), whose validator
      validate_point_closure (g_sets.py:269) proves the point set is stable under the H-generators.
      stabilizer_of_element (1538) and subgroup_on (1523) give the stabilizer and generated subgroups.
    * the q-preservation law.  TorsionFormIsometry.validate_form_preservation
      (torsion_form_modules.py:192) checks q on module_generators() together with all pairwise sums.  That is
      a complete test and not a sample: for a quadratic form with polar b, q on a generating set and on the
      pairwise sums determines q on every element, by q(x+y) = q(x) + q(y) + b(x,y) and bilinearity of b.  So
      the law, when run, is stronger than testing the 528 isotropic classes, since it covers the whole module.
    * what the element's TYPE establishes, which is nothing.  TorsionFormAutomorphism.__init__ (1116) calls the
      base initializer without check=True, and validation.validator runs its law only when check or
      strict_checking() is on; accepts (used by _to_engine) is the inherited structural predicate
      (mor_categories.py:1066), not a form test.  So admission to the group does not by itself certify
      q-preservation, and the forward map is moreover transported through the normalization isometry
      (_transported_map, _from_engine, 1326-1375), which is itself built with the default unchecked
      construction.  q-preservation therefore rests on the engine's contract for the 2-primary orthogonal
      group, plus the normalization isometry being genuine, and neither is asserted inside the provider.
    * the proposal, for review and NOT applied: keep the fixity check per generator; replace the 528-point
      q-scan by validate_form_preservation() per generator (66 probes, complete on the module, ~1.3e5 module
      evaluations against 1.05e6); wrap the rerun in strict_checking(True) so the normalization isometries and
      the subgroup's element constructions validate; and validate_point_closure() on the H-set, which the
      current restrict() helper in heegner_orbit_checks.py does not do.  A public subgroup-containment
      predicate (H <= Stab of the polarization) would be the cheapest form of the fixity check, and it does not
      exist: _engine_subgroup_contains is private.  The verifier is unchanged pending that review, which is work unit #722.
  Downstream uses of the new criterion, corrected.  The Heegner chapter said the arithmetic group "is strictly
  smaller and its orbits on lines and planes are strictly finer".  On lines that is right and now cites
  lem:stable-orthogonal-not-transitive; on planes the number of orbits is open, and strictness on lines does
  not imply it.  The same paragraph now also says that properness of a subgroup does not by itself give
  strictness, with prop:discriminant-kernel-orbits as the counterexample.  The discriminant-orbits remark that
  "the passage runs the other way and is not automatic" now names the criterion and the two failures it can
  have (refinement without strictness, and strict refinement).  And the index 136 of thm:coble-heegner-
  finite-orbits now yields the four stabilizer indices 136n/m = 1, 135, 64, 72 for the fine orbits of sizes
  2, 270, 120, 135 inside the coarse orbits of sizes 272, 272, 255, 255 -- integers, and at most 136 as
  [S_x : (G_Co)_x] <= [S : G_Co] forces, which is a second independent check on the two orbit lists.

## Settled since this list was written

Each of these was open when this list was written and is settled now; the two that appeared above have been removed from it.
The check is the one each item names.

- **The stable Coble cusp image.** The stable cusp correspondence is bijective onto the divisibility-two Enriques cusps (@prop:cusp-map-onto-criterion). The divided class of a primitive line identifies the source and the image with the same nonzero isotropic discriminant classes. Passage to the full Enriques group sends them to one cusp.

- **Five targets with no label.** The text no longer uses `\Cref` at all; every cross-reference is written `@label`, and each of those names a label `sections/` declares.
  The five were:

  | target | was referenced from |
  | --- | --- |
  | <code>def:<wbr>hyperbolic-plane</code> | intro, the K3 and Enriques lattices |
  | <code>ex:<wbr>root-lattices</code> | intro, the K3 and Enriques lattices |
  | <code>thm:<wbr>complete-classification-0-cusps-fen2</code> | part III, main theorem statement |
  | <code>lem:<wbr>fent-semitoroidal-semifans-at-cusps</code> | part III, main theorem statement |
  | <code>thm:<wbr>five-semifans</code> | chapter 7, five cusps |

  The first two were referenced by the LaTeX too, so they predate the move.

- **The appendix's $D_n$ entry.** It now reads "We take $D_n$ to mean $D_n(-1)$, and identify the Coxeter diagram as:" and carries the $\dynkin$ diagram, so nothing stops mid-word.

- **Three `\todo` markers.** The lattice-classification and five-cusps markers are gone; the Scattone one remains, and is the only item under "Unfinished text".

- **The two 2-adic displays.** $V_k$ and $U_k$ are both written over $\ZZtwoadic$, so the neighbouring displays agree.

- **The toroidal boundary paragraph.** It now attributes $\signature$ and $\rank$ to the boundary lattice $\bar T_I$ rather than to the isotropic sublattice $I$.

- **Every statement block has a proof block.** The twenty-nine theorem, lemma, proposition and corollary blocks that had none now carry one, in the form the book's chapters use: a short derivation where the statement follows from the definitions on the page, and a one- or two-sentence citing block where it is quoted from the literature. Nothing was padded and no statement was weakened to make a proof easier.

  Three of them were not proofs waiting to be written but claims of a different status, and are now labelled as such. The Noether--Lefschetz non-normality discussion is a remark whose three mechanisms are recorded as observed rather than proved, and its second item no longer asserts that a non-snc intersection of divisors makes a variety non-normal, which is false. The determination of the KSBA limit by its dual complex is a conjecture, and it now says which direction is established (from the divisor model to the data) and that neither properness of the KSBA functor nor the invariance of dual complexes supplies the other. Superseded (research#678): the determination of the *combinatorial type* of the limit by $\lambda$ and the data is a theorem of the literature, [@AEGS25, §4.1, printed p. 599, after @AE23, Corollary 8.13], and the reading in which the data determine the pair itself is false, refuted at a $1$-cusp by counting the monodromy invariants against the $j$-invariants; both are recorded as @thm:ia-data-verdict (1)--(3) with `computations/reports/coble_678-lambda-versus-j-run.txt`, and the unavailability sentence that stood in the divisor-models chapter is withdrawn with them. Zariski's Main Theorem is stated in the finite form — a finite birational morphism onto a normal variety is an isomorphism — and proved by integral closure, because that is the case the classifying map uses and the previous list of four hypotheses included normality of the source and properness of the target, neither of which appears in any form of the theorem. The quasi-finite form, which concludes only an open immersion, is recorded with it as the classical statement and is cited at [@Har77, §V.5]; `Har77` and `Mum70` were the citations before, and neither carries the theorem in this bibliography, the `Mum70` entry being *Varieties defined by quadratic equations*.

- **Six Nikulin citations.** The tree cited `@Nik79` for Witt's analogue, the surjectivity of $\Orth(T)\to\Orth(q_T)$, and the discriminant theory. In the shared bibliography `Nik79` is *Finite groups of automorphisms of Kählerian K3 surfaces*; those results are in *Integral symmetric bilinear forms and some of their applications*, which is `Nik80`. The six sites now cite `@Nik80`, and `@Nik79` is left to the automorphism paper, which the research statement uses it for.

- **The one numeric citation.** The recognition statement in the divisor-models chapter cited `[6, Sec. 5C]`; it cites `[@AEGS25, §5C]`, which is the key the rest of the chapter uses for the same work.

- **Two references in the notation paragraph of the K3 chapter.** It cited `@def:root-lattice` and `@def:weyl-group`; the tree declares neither, and the paragraph states each symbol it introduces, so the parenthetical is gone rather than pointing at nothing.
  The root lattices themselves are presented in [[200-examples|Lattice examples]], which declares no label for them.
