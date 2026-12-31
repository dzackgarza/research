"""Acceptance gate for research#672 (A29): which Sterk cusp carries the Coble 0-cusp.

The acceptance is a single sentence: "Done when the question is settled in ``writing/`` with a
proof, a disproof, or a computation record, and every page that cites the open form is updated."

  item 1   the question is settled on the page as a theorem with its proof, or as a disproof.
           Here the settlement is both: the identification with cusp 2 alone is false as a
           statement about the boundary lattice, and what is true is the chamber statement.
  item 2   every page that cites the open form is updated -- the page itself, the research
           statement, and the open-question register row that pointed at the section.
  item 1b  the record builds its lattices from the cited formulas by library construction and
           not from typed Gram matrices, and its invariants are the library's, not hand-written
           linear algebra (research#672 review, finding 1).

The tests below do three kinds of check.  The structural ones read the record's source.  The
transcript ones read what the library returned.  ``test_a1b_the_chamber_half_recomputed`` is a
genuine re-derivation: it recomputes the labelled graph of the restricted chamber at each of the
four cusps from the committed figure transcript, in the standard library, with no Sage, and
compares it with `thm:coble-cusp-chamber`'s adjacency table.  Nothing here needs the Sage runtime;
the quarter of the record that does is the transcript's, and the test says which lines it trusts.
"""

from __future__ import annotations

import pathlib
import re
from fractions import Fraction as F

from book_pages import chapters, page_text, proof_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / "writing/coble/coble-moduli/cusp-correspondence-morphism-chain.md"
DIAGRAM_PAGE = ROOT / "writing/coble/cusp-correspondence/cusp-diagrams-by-moduli-space.md"
OPEN_QUESTIONS = ROOT / "writing/open-questions.md"
RECORD = ROOT / "computations/reports/coble_672-zero-cusp-sterk-two-run.txt"
SCRIPT = ROOT / "computations/reports/coble_672-zero-cusp-sterk-two.py"
WHITE = ROOT / "computations/reports/coble_enriques-white-root-facets-run.txt"
PAIR = ROOT / "computations/reports/coble_pair-semifan-cusps-run.txt"


def page() -> str:
    return PAGE.read_text(encoding="utf-8")


def record() -> str:
    return RECORD.read_text(encoding="utf-8")


def script() -> str:
    return SCRIPT.read_text(encoding="utf-8")



def test_a1_the_conjecture_is_gone_and_a_theorem_stands_in_its_place():
    text = page()
    assert "conj:coble-zero-cusp-sterk-two" not in text, "the open form is still on the page"
    assert re.search(r"::: \{\.theorem #thm:coble-zero-cusp-sterk-two", text)
    assert proof_text(text, "thm:coble-zero-cusp-sterk-two")


def test_a1_the_page_states_both_halves_of_the_settlement():
    text = page()
    assert "boundary lattice" in text and "(9,9,1)_1" in text
    # The lattice half: the four cusps have the same boundary lattice, so it separates none of them.
    assert "**The four cusp lattices.** For \\(k=2,3,4,5\\)" in text
    assert "=(9,9,1)_1." in text
    assert "These are the four zero-dimensional cusps for \\(H=R_{\\gent}\\cap O^+(T_\\Co)\\)" in text
    # The chamber half: the wall counts separate cusp 2.
    assert "**The chamber singles out cusp $2$.**" in text
    assert "there are $9$, $11$, $10$ and $13$ of them at cusps $2$, $3$, $4$ and $5$" in text


def test_a1_the_cusp_map_lemma_the_argument_rests_on_is_stated_and_proved():
    assert re.search(r"::: \{\.lemma #lem:cusp-map-of-a-period-lattice-embedding", page())



FORBIDDEN = ("det_bareiss", "smith_normal_form", "quotient_gram", "reduce_row", "inverse_unimodular",
             "white-root-facets", "pair-semifan-cusps",
             "CartanMatrix", "IntegralLattice(", "np.linalg", "import numpy")


def test_a1b_the_record_builds_its_lattices_from_the_library():
    text = script()
    for name in ("NamedLattices.Tco", "NamedLattices.TEn", "NamedLattices.TdP",
                 "Sterk.selected_isotropic_vectors()", "Embeddings.TEn_into_TdP"):
        assert name in text, name


def test_a1b_the_record_writes_no_linear_algebra_and_types_no_gram_matrix():
    text = script()
    for token in FORBIDDEN:
        assert token not in text, f"{token} is hand-written linear algebra in the record"
    assert not re.search(r"\[\s*\[[^\]]*\d[^\]]*\]\s*,", text), "a matrix literal is typed"


def test_a1b_the_record_uses_the_library_operations_the_page_names():
    text = script()
    for op in ("primitive_sublattice_from", "orthogonal_complement", "radical_quotient",
               "primitive_isotropic_subobject", "isotropic_reduction", "divisibility_ideal",
               "two_elementary_invariants", "is_isometric"):
        assert op in text, op


def test_a1b_the_transcript_is_the_library_speaking():
    text = record()
    assert text.count("is <2> + E8(2) = (9,9,1)_1: True") == 4
    assert "T_Co = NamedLattices.Tco rank 11  det -2048  signature (2, 9)  even True" in text
    assert "delta^perp is T_Co                : True" in text
    assert "invariants (18, 0, 0)" in text and "invariants (18, 2, 0)" in text
    assert "not a vector of T_Co = delta^perp" in text


def test_a1b_no_line_of_the_transcript_reports_a_contradictory_rank():
    text = record()
    for line in text.splitlines():
        if "delta^perp in T_En" in line:
            assert "rank 11" in line, line



def wall_gram(cusp: int) -> list[list[int]]:
    lines = WHITE.read_text(encoding="utf-8").splitlines()
    start = next(i for i, ln in enumerate(lines) if re.match(r"=== cusp %d; eta" % cusp, ln))
    j = start
    while not lines[j].startswith("wall Gram matrix"):
        j += 1
    j += 1
    M = []
    while j < len(lines) and lines[j].strip().startswith("["):
        M.append([int(x) for x in lines[j].strip().strip("[]").split()])
        j += 1
    return M


def figure_data(cusp: int):
    """The white node and the printed (r_i, delta) pairings of one cusp, from the transcript."""
    white, pairs = None, {}
    current = None
    for ln in PAIR.read_text(encoding="utf-8").splitlines():
        m = re.match(r"-- the 0-cusp over Sterk cusp (\d+)", ln)
        if m:
            current = int(m.group(1))
            continue
        if current != cusp:
            continue
        m = re.search(r"the white node is figure node (\d+)", ln)
        if m:
            white = int(m.group(1))
        m = re.match(r"\s+pairings \(r_i,delta\) nonzero only for \[([^\]]*)\], with values \[([^\]]*)\]", ln)
        if m and m.group(1).strip():
            pairs = dict(zip([int(x) for x in m.group(1).split(",")],
                             [int(x) for x in m.group(2).split(",")]))
    return white, pairs


def restricted_chamber(cusp: int):
    """The walls C cap delta^perp: project each root other than delta, then label the graph.

    ``pg`` is the Gram matrix of the projections, ``(alpha_bar, beta_bar) = g_ab + g_ad g_bd / 2``,
    which is what the transcripts support.  A pair whose two projections span a *degenerate* plane is
    labelled ``"degenerate"``: in an indefinite form ``b(x,y)^2 = q(x)q(y)`` says only that, it does not
    make the two walls equal, and an earlier version of the gate subtracted such pairs.  Whether two
    projections are proportional is decided below from ``pg``, by the necessary condition of the row.
    """
    G = wall_gram(cusp)
    white, pairs = figure_data(cusp)
    pd = {i: 0 for i in range(1, len(G) + 1)}
    pd.update(pairs)
    keep = [i for i in range(1, len(G) + 1) if i != white]
    square = {a: F(G[a - 1][a - 1]) + F(pd[a] * pd[a], 2) for a in keep}
    pg = {(a, b): F(2 * G[a - 1][b - 1] + pd[a] * pd[b], 2) for a in keep for b in keep}
    edges, labels = [], {}
    for i, a in enumerate(keep):
        for b in keep[i + 1:]:
            val = pg[(a, b)]
            if val == 0:
                continue
            edges.append((a, b))
            cos2 = val * val / (square[a] * square[b])
            labels[(a, b)] = 3 if cos2 == F(1, 4) else 4 if cos2 == F(1, 2) else (
                "degenerate" if cos2 == 1 else "other")
    return keep, square, edges, labels, pg


def proportional_walls(keep, square, pg):
    """The pairs of projected walls the transcripts do not rule out as proportional.

    If ``x`` and ``y`` are proportional then, since ``q(x) = q(y) != 0`` forces the factor to be
    ``+-1``, the row of the Gram matrix at ``x`` equals the row at ``y`` or its negative.  A pair whose
    rows are neither cannot be proportional, whatever its own ``q`` and ``b`` are.
    """
    out = []
    for i, a in enumerate(keep):
        for b in keep[i + 1:]:
            if all(pg[(a, c)] == pg[(b, c)] for c in keep):
                out.append((a, b))
            elif all(pg[(a, c)] == -pg[(b, c)] for c in keep):
                out.append((a, b))
    return out


def arm_signature(keep, square, edges, labels):
    """(arm lengths from the single branch vertex, label of each arm's last edge, square at its end)."""
    deg = {a: 0 for a in keep}
    for a, b in edges:
        deg[a] += 1
        deg[b] += 1
    branch = [a for a in keep if deg[a] >= 3]
    if len(branch) != 1:
        return None
    b0 = branch[0]
    arms = []
    for a, b in edges:
        if b0 not in (a, b):
            continue
        prev, cur = b0, (b if a == b0 else a)
        length, last = 1, (min(prev, cur), max(prev, cur))
        while deg[cur] == 2:
            nxt = [z for (x, y) in edges for z in ((y,) if x == cur else (x,) if y == cur else ()) if z != prev]
            prev, cur = cur, nxt[0]
            length += 1
            last = (min(prev, cur), max(prev, cur))
        arms.append((length, labels[last], square[cur]))
    return tuple(sorted(arms))


AN06_BONDS = {(1, 3): 3, (2, 4): 3, (3, 4): 3, (4, 5): 3, (5, 6): 3, (6, 7): 3, (7, 8): 3, (8, 9): 4}
AN06_ARMS = ((1, 3, -4), (2, 3, -4), (5, 4, -2))


def test_a1b_the_chamber_half_recomputed():
    """An independent recomputation, in the standard library, of the facet at cusp 2.

    This does not touch the record's route: it reads the #654 figure transcript's wall Gram matrices
    and projects them with plain arithmetic, so the record's library computation and this one are two
    implementations.  The expected shape is `AN06_BONDS`' arms above, from the printed table.
    """
    keep, square, edges, labels, pg = restricted_chamber(2)
    assert len(keep) == 9 and len(edges) == 8
    assert sorted(square.values()) == [-4] * 8 + [-2]
    assert arm_signature(keep, square, edges, labels) == AN06_ARMS
    assert proportional_walls(keep, square, pg) == []


def recomputed_counts():
    """The projected walls at each cusp, from the figure transcripts, and the degenerate pairs.

    The count of walls is the number of projected walls: no pair of them is proportional, so no pair
    is one wall (see `proportional_walls`).  An earlier version of this function subtracted the pairs
    with ``b(x,y)^2 = q(x)q(y)``, which are the pairs at cusps 3 and 5 listed below and are not pairs
    of equal walls at all -- research#672 review, finding 1.
    """
    counts, degenerate = {}, {}
    for cusp in (2, 3, 4, 5):
        keep, square, edges, labels, pg = restricted_chamber(cusp)
        assert proportional_walls(keep, square, pg) == [], f"cusp {cusp} has a proportional pair"
        counts[cusp] = len(keep)
        degenerate[cusp] = sum(1 for lab in labels.values() if lab == "degenerate")
    return counts, degenerate


def record_counts():
    """The counts the record prints, which its library calls produce."""
    out = {}
    for name, number in (("Sterk_2", 2), ("Sterk_3", 3), ("Sterk_4", 4), ("Sterk_5", 5)):
        m = re.search(name + r"\s+(\d+) distinct walls,\s+(\d+) facets", record())
        assert m, f"the record does not print a count for {name}"
        out[number] = (int(m.group(1)), int(m.group(2)))
    return out


def test_a1b_the_two_implementations_agree_on_the_four_counts():
    """No typed counts: the record's library computation and the recomputation must agree.

    The record's two numbers are the distinct walls and the facets, which agree with one another
    because every projected normal is an extreme ray; the recomputation supplies the first of them
    from the printed figure data alone.
    """
    counts, degenerate = recomputed_counts()
    printed = record_counts()
    assert {cusp: printed[cusp][0] for cusp in printed} == counts
    assert all(walls == facets for walls, facets in printed.values())
    assert degenerate == {2: 0, 3: 1, 4: 0, 5: 2}


def test_a1b_part_f_takes_its_walls_from_the_library_and_reads_no_transcript():
    """The decisive chamber construction must be the library's, and part F must read no transcript.

    (research#672 review, finding 1: part F typed the Coble Gram matrix, hand-wrote the graph
    classification, and asserted typed counts against a transcript.)
    """
    text = script()
    for call in ("Sterk.cusp_roots_in_TEn", "CoxeterDiagrams().from_roots", "CoxeterDiagrams()(AN06_ROWS)",
                 "coxeter_entry"):
        assert call in text, call
    for transcript in ("white-root-facets-run.txt", "pair-semifan-cusps-run.txt"):
        assert transcript not in text, f"part F reads {transcript}; the library returns the walls"
    for typed in ("COBLE_ARMS", "spider(", "wall_gram_from_white"):
        assert typed not in text, f"{typed} is a hand-written chamber routine in the record"
    assert not re.search(r"\{\s*3\s*:\s*10", text), "a typed count dictionary is in the record"


def test_a1b_the_record_compares_the_two_diagrams_in_the_library():
    text = record()
    assert "the printed table as a library diagram: vertices 9, hyperbolic True, form rank 9" in text
    assert "the two Coxeter matrices agree entry by entry: True" in text
    assert "hence cusp 2's facet, as the library computes it, IS the Coble chamber" in text



def test_a2_the_open_question_register_no_longer_asks_it():
    text = OPEN_QUESTIONS.read_text(encoding="utf-8")
    assert "The Coble cusps in the morphism chain" not in text
    assert "@sec-cusp-correspondence-morphism-chain" not in text


def pages():
    """Every authored page under writing/, excluding the book's symlinked mirror."""
    out = []
    for path in sorted((ROOT / "writing").rglob("*.md")):
        parts = path.parts
        if ".book" in parts or ".assets" in parts:
            continue
        out.append(path)
    assert len(out) > 100, f"only {len(out)} pages found: the sweep is not sweeping"
    return out


FORBIDDEN_CLAIMS = (
    "the identification of Sterk cusp 2",
    "Coble 0-cusp corresponds with cusp 2",
    "Coble 0-cusp corresponds to cusp 2",
    "the Coble cusps correspond to",
    "conj:coble-zero-cusp-sterk-two",
)


STATEMENT = ROOT / "writing/research-statement/sections"
# The author's first-person sentences and the collaborator note that corrects each one.  The statement
# is the author's text: `STMT-03` (CONTRIBUTING.md) has a changed result noted beside the sentence and
# leaves the sentence for the author to revise.  A sentence listed here is accepted only while its note
# stands directly after it and names the theorem that corrects it.
NOTED_SENTENCES = {
    "I have computed that the Coble 0-cusp corresponds with cusp 2 of @fig:sterk-cusp-diagram.":
        (r"#thm:unpolarized-cusps}", r"#thm:cusp-diagram-tco}{one over each of \(2,3,4,5\)}"),
    "I determined that the Coble cusps correspond to \\( U\\oplus E_8^2 \\), the lattice with invariants "
    "\\( (18, 0, 0)_1 \\) in @fig:220-cusps-diagram.":
        ("Only the cusp over \\(2\\) maps there.", r"#thm:coble-k3-cusp-target-images}{map to \((18,2,0)_1\)}"),
}


def without_noted_sentences(text: str) -> str:
    """``text`` less each author's sentence that carries its correcting note."""
    for sentence, needles in NOTED_SENTENCES.items():
        note = re.compile(re.escape(sentence) + r"`\\todoinline\{(.*?)\}`\{=latex\}", re.S)
        text = note.sub(lambda m: "" if all(n.replace("\\#", "#") in m.group(1).replace("\\#", "#") for n in needles)
                        else m.group(0), text)
    return text


def test_a2_no_page_anywhere_still_asserts_the_unique_correspondence():
    hits = []
    for path in list(pages()) + authored_tex():
        text = path.read_text(encoding="utf-8")
        if STATEMENT in path.parents:
            text = without_noted_sentences(text)
        for claim in FORBIDDEN_CLAIMS:
            if claim in text:
                hits.append((path.relative_to(ROOT).as_posix(), claim))
    assert not hits, hits


def test_a2_the_bibliography_note_on_sterk_cites_the_theorem():
    text = (ROOT / "writing/coble/extracted-references/extracted-references.md").read_text(encoding="utf-8")
    entry = text[text.index("## Ste91"):]
    entry = entry[: entry.index("\n## ", 10)] if "\n## " in entry[10:] else entry
    assert "@thm:coble-zero-cusp-sterk-two" in entry
    assert "the identification of Sterk cusp 2" not in entry


def test_a2_the_restricted_semifan_page_says_cusp_2_is_where_the_chamber_occurs():
    text = page_text(ROOT / "writing/coble/heegner-report")
    assert "Cusp $2$ is the one cusp of $\\fentwo$ at which this chamber occurs" in text
    assert "carry Coble $0$-cusps with boundary lattice $(9,9,1)_1$" in text


def test_a2_the_research_statement_notes_the_correction_beside_each_claim():
    """Each superseded first-person sentence carries its correction, and a bare one is caught."""
    text = "\n".join(path.read_text(encoding="utf-8") for path in STATEMENT.glob("*.md"))
    assert set(NOTED_SENTENCES) == {s for s in NOTED_SENTENCES if s in text}
    rest = without_noted_sentences(text)
    for sentence in NOTED_SENTENCES:
        assert sentence not in rest, f"no correcting note beside: {sentence}"
        assert sentence in without_noted_sentences(sentence), "an unnoted sentence passes"
        assert sentence in without_noted_sentences(sentence + r"`\todoinline{See the book.}`{=latex}")


def test_a2_every_computed_number_names_its_record():
    text = page()
    assert "computations/reports/coble_672-zero-cusp-sterk-two-run.txt" in text
    assert "coble_pair-semifan-cusps-run.txt" not in text


def test_a2_the_source_citations_carry_printed_pages():
    text = page()
    for cite in ("printed p. 589", "printed p. 590", "printed pp. 594--595", "printed p. 144",
                 "printed p. 16"):
        assert cite in text, cite


def test_a2_the_cusp_vectors_printed_on_the_diagram_page_are_the_library_ones():
    text = DIAGRAM_PAGE.read_text(encoding="utf-8")
    assert "\\overline{\\alpha}_8$ | 2 | 1" not in text
    assert "y_3 = -(2\\alpha_1+3\\alpha_2+4\\alpha_3+6\\alpha_4" in text
    assert "| 2 | $e'$ | 2 | 2 |" in text
    record_name = "computations/reports/coble_672-zero-cusp-sterk-two-run.txt"
    assert f"The two divisibilities and the reduction at each cusp are computed in `{record_name}`." in text
    assert (ROOT / record_name) == RECORD and RECORD.exists()





MACRO_CORPUS = ROOT / "writing/.assets/mathjax-macros.html"

STANDARD_MACROS = set("""
alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi
omicron pi varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega
Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega
frac dfrac tfrac sqrt sum prod int oint iint lim inf sup max min bigcup bigcap
left right big Big bigg Bigg bigl bigr Bigl Bigr middle
langle rangle lfloor rfloor lceil rceil vert Vert backslash lvert rvert
cdot cdots ldots dots vdots ddots times oplus ominus otimes odot bigoplus wedge vee neg
le ge leq geq neq ne lt gt equiv sim simeq approx cong propto perp parallel asymp doteq
subset subseteq supset supseteq subsetneq supsetneq nsubseteq nsupseteq in notin ni not
cup cap setminus emptyset varnothing sqcup sqcap uplus
to mapsto rightarrow leftarrow Rightarrow Leftarrow leftrightarrow Leftrightarrow
rightsquigarrow leadsto dashrightarrow
longleftrightarrow implies iff hookrightarrow longrightarrow longleftarrow
infty partial nabla forall exists nexists aleph hbar ell wp Re Im
mathbb mathbf mathcal mathfrak mathrm mathit mathsf mathtt operatorname mathop mathbin mathrel
rm bf it sf tt cal em
text textbf textit overline underline widehat widetilde hat bar vec dot ddot tilde acute grave
breve check over stackrel overset underset binom choose atop
quad qquad enspace thinspace hspace hfill mkern
pm mp ast star circ bullet div mid nmid dashv vdash models vDash
zmod limits nolimits pmod pod bmod mod
begin end boldsymbol bm dots colon
ker dim deg arg hom det coker rank gcd arccos log ln exp sin cos tan
veebar barwedge curlyvee curlywedge lhd rhd unlhd unrhd
triangleleft triangleright trianglelefteq trianglerighteq
square blacksquare Box boxtimes ltimes rtimes
ll gg sharp flat natural
hline arrow cline multicolumn
Longrightarrow Longleftrightarrow longmapsto twoheadrightarrow rightrightarrows xrightarrow
coprod substack prime boxed tag texttt
input include pic usepackage newtheorem theoremstyle set
newcommand renewcommand DeclareMathOperator
""".split())


def undefined_macros(page: pathlib.Path) -> set[str]:
    """The macros a page uses that neither the book's corpus nor standard LaTeX defines."""
    text = MACRO_CORPUS.read_text(encoding="utf-8")
    defined = set(re.findall(r"\\(?:newcommand|renewcommand)\s*\{?\\?([A-Za-z]+)", text))
    defined |= set(re.findall(r"\\DeclareMathOperator\s*\{?\\?([A-Za-z]+)", text))
    # A raw LaTeX span reaches the PDF template alone, and `\\\\` ends a row rather than opening a macro.
    body = re.sub(r"`[^`]*`\{=latex\}", "", page.read_text(encoding="utf-8")).replace("\\\\", " ")
    used = set(re.findall(r"\\([A-Za-z]+)", body))
    return {m for m in used if m not in defined and m not in STANDARD_MACROS}


PAGES_THIS_ISSUE_OWNS = (
    "writing/coble/coble-moduli/cusp-correspondence-morphism-chain.md",
    "writing/coble/cusp-correspondence/cusp-diagrams-by-moduli-space.md",
    "writing/coble/extracted-references/extracted-references.md",
    "writing/research-statement/ResearchStatement.md",
    *(str(path.relative_to(ROOT)) for path in (ROOT / "writing/research-statement/sections").glob("*.md")),
    "writing/open-questions.md",
)


def test_a2_the_pages_this_issue_owns_and_the_research_report_use_only_defined_macros():
    if not MACRO_CORPUS.exists():
        return
    offenders = {rel: sorted(undefined_macros(ROOT / rel))
                 for rel in PAGES_THIS_ISSUE_OWNS + tuple(
                     path.relative_to(ROOT).as_posix()
                     for path in chapters(ROOT / "writing/coble/heegner-report"))}
    offenders = {k: v for k, v in offenders.items() if v}
    assert not offenders, offenders


def test_a2_no_book_page_uses_an_undefined_project_macro_spelling():
    """A list of spellings the book's macro corpus does not define, checked over every authored page.

    These are the ones the render layer found: `\\Gent` (this issue), and, on pages outside it,
    `\\Fcox`, `\\Fgen`, `\\Fco`, `\\Fen`, `\\Fram`, `\\TEn`, `\\rk`, `\\bqty`, `\\pqty`.  A page that
    carries one leaves it raw in the html as a MathJax error box while the parse and the source
    layer both pass, so this list is asserted empty tree-wide rather than per page.  The repairs,
    all of them meaning-preserving and each onto a macro the corpus defines: `\\Gent` -> `\\gent`,
    `\\Fcox` -> `\\F^{\\cox}`, `\\Fgen` -> `\\F^{\\gen}`, `\\Fco` -> `\\fco`, `\\Fen,2` -> `\\fentwo`,
    `\\Fram` -> `\\fram`, `\\TEn` -> `\\ten`, `\\rk` -> `\\rank`, `\\bqty{X}` -> `\\left[X\\right]`,
    `\\pqty{X}` -> `\\left(X\\right)`.
    """
    bad = re.compile(r"\\(Gent|Fcox|Fgen|Fco|Fen|Fram|TEn)(?![A-Za-z])|\\rk(?![A-Za-z])"
                     r"|\\bqty(?![A-Za-z])|\\pqty(?![A-Za-z])")
    hits = []
    for path in pages():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            m = bad.search(line)
            if m:
                hits.append((path.relative_to(ROOT).as_posix(), number, m.group(0)))
    assert not hits, hits


def authored_tex():
    """Authored prose in another markup: the Beamer talks.  `writing/coble/papers/` is excluded --
    those are other authors' deposited sources, not this book's text, and may say anything."""
    out = sorted((ROOT / "writing" / "talks").rglob("*.tex"))
    assert out, "no authored .tex found: the talks moved, and this sweep is looking in the wrong place"
    return out


ENVIRONMENT = re.compile(r"\\begin\{(conjecture|theorem)\}(.*?)\\end\{\1\}", re.S)
CLAIM = "has four 0-cusps"


def settled_slide_blocks(path):
    """Every (kind, body, line) block of `path` whose body states the four-0-cusp claim."""
    text = path.read_text(encoding="utf-8")
    out = []
    for m in ENVIRONMENT.finditer(text):
        if CLAIM in m.group(2):
            out.append((m.group(1), m.group(2), text[: m.start()].count("\n") + 1))
    return out


def test_a2_no_authored_tex_slide_wraps_the_four_cusp_count_as_a_conjecture():
    """The .md sweep cannot see a Beamer slide, and one carried the settled claim as a conjecture.

    `writing/talks/2026-07 PCRM/pcrm_pres.tex` had, until research#672, a slide reading
    `\\begin{conjecture}[Pending computation!]` -- "F_Co,2 has four 0-cusps and maps to F_En,2 as
    follows" -- with the theorem's own argument printed beneath it as an "Idea".  That slide is the
    one this test pins: the deck's other two conjectures (the semitoroidal comparison, and the
    involution as a limit of Enriques involutions) are still conjectures and are none of this
    issue's business, so the test matches the slide by its claim, not by the environment alone.  The
    block scan is by environment, so reformatting the slide does not defeat it.

    That the swap is *valid* was decided by the smallest LaTeX probe available: the full deck does
    not build on this machine (`tikzit.sty` is in no TeX tree here), but a document loading
    `booktabs`, `mathtools` and `dzg-beamer` -- the deck's own order, lines 3--5 -- and carrying one
    `theorem` and one `conjecture` block compiles, and `pdftotext` shows the claim under the label
    "Theorem".  So `dzg-beamer` supplies both environments and the block below is well formed.  The
    deck's other style file, `scuwqt.sty`, is tracked in this repository beside the deck.
    """
    hits = [(p.relative_to(ROOT).as_posix(), line, kind)
            for p in authored_tex() for kind, _body, line in settled_slide_blocks(p)]
    assert hits, "the slide this test pins is gone; delete the test rather than let it pass silently"
    assert all(kind == "theorem" for _, _, kind in hits), (
        f"the four-0-cusp correspondence is still stated as a {hits[0][2]}: {hits}"
    )


def test_a2_the_pcrm_slide_states_the_cusp_correspondence_as_proved():
    talk = ROOT / "writing/talks/2026-07 PCRM/pcrm_pres.tex"
    blocks = settled_slide_blocks(talk)
    assert blocks, "the four-0-cusp slide is gone from the PCRM deck"
    assert blocks[0][0] == "theorem", "the PCRM deck still marks the Coble cusp correspondence pending"
    assert "Pending computation!" not in talk.read_text(encoding="utf-8")


def test_a2_the_research_report_carries_the_corrected_wall_counts():
    """research#672 review, finding 2: the report still prints the withdrawn 10, 10, 11.

    The deciding probe is the recomputation from the committed figure transcripts below, not a
    typed constant: the three numbers must be what the printed wall Gram matrices give.
    """
    counts, _ = recomputed_counts()
    assert counts == {2: 9, 3: 11, 4: 10, 5: 13}, counts
    text = page_text(ROOT / "writing/coble/heegner-report")
    assert "$10$, $10$ and $11$ distinct walls" not in text, "the withdrawn counts are still in the report"
    sentence = ("at cusps $3$, $4$ and $5$ the facet of a white node has "
                "$%d$, $%d$ and $%d$ distinct walls" % (counts[3], counts[4], counts[5]))
    assert sentence in text, sentence


def test_a2_the_pcrm_cusp_slide_carries_the_proof_of_its_cusp_statement():
    """research#672 review, finding 2: the cusp slide's justification was a to-do list.

    ``Check that ... lift, argue non-splitting under Gamma_{Co,2}`` supplies no proof.  What the
    slide must carry instead is the two facts the book proves: the four nonzero orbits of
    ``P = rho(Gamma_{Co,2})`` on the 527 isotropic classes of ``A_{T_Co}`` (sizes 2, 135, 270,
    120), and the cusp map by the same isotropic line.
    """
    talk = (ROOT / "writing/talks/2026-07 PCRM/pcrm_pres.tex").read_text(encoding="utf-8")
    assert "Check that" not in talk, "the cusp slide still sets an exercise instead of a proof"
    assert "argue non-splitting" not in talk, "the cusp slide still sets an exercise instead of a proof"
    for token in ("527", "135", "270", "120"):
        assert token in talk, f"the slide does not carry the orbit count ({token} missing)"
    assert "the cusp of the same line" in talk, "the slide does not state how the cusp map acts"


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
