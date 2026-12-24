"""Acceptance gate for research#645 (A2): the Coble plane/flag application.

The issue's acceptance is the "Ready work" paragraph of its body plus the
constraints stated around it:

  A1  the chapter's plane/flag application using the actual group constructions,
      public entry points, counted objects and records;
  A2  the group bookkeeping --- the universal group ``Gamma_Co = Orth^+(T_Co)`` and
      ``Gamma_{Co,2} = R_gent cap Orth^+(T_Co)`` by thm:gamma-co-is-the-stack-monodromy,
      ``Otilde^+(T_Co)`` the group of the invariant marking, ``F^un_Co`` the
      ``Orth(T_Co)`` row;
  A3  the exact subgroup and fibre hypotheses connected to the public rows,
      never finite containment read as arithmetic flag transitivity;
  A4  the page's stale claim that every plane row is still uncomputed reconciled;
  A5  endpoint incidence kept apart from flag-orbit multiplicity;
  A6  the proved stable flag theorem preserved, with the kernel incidence resting on
      its own integral transporters;
  A7  the counts read off this repository's records and off no lattice-database card.

Each test states the smallest input that decides its item: the discriminant
module for the counted objects, the page's own orders for the fibre index, the
committed records for the numbers the prose quotes, and a two-dimensional model
for the endpoint-versus-flag inequality.  No Sage and no provider call: these
are checks on arithmetic and on committed records, not new computations, and
they replace nothing that sage-extensions owes (#381) or that the card owns.

Run standalone (``python3 tests/engineering/test_coble_a2_acceptance.py``) or
under pytest; the module imports nothing outside the standard library.
"""

from __future__ import annotations

import itertools
import re
from pathlib import Path

from book_pages import page_text

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group"
LATTICES = ROOT / "writing/coble/lattices-and-moduli/lattices"
CONVENTIONS = ROOT / "writing/coble/reference-tables/lattice-and-diagram-conventions.md"


def parens_normalised(text):
    r"""The text with \left( ... \right) spelled as \pqty{ ... }.

    The prose must not use \pqty: scripts/docs_check.py's check 8 refuses it as a macro the
    corpus does not define, so the pages write the same delimiter as \left( ... \right).  The
    assertions below are written once, in the \pqty spelling, and read either.
    """
    return text.replace("\\left(", "\\pqty{").replace("\\right)", "}")

DESCENT = ROOT / "writing/coble/computations/discriminant-form-descent.md"
LOG_391 = ROOT / "computations/reports/coble_gco_public_incidence_source-run.log"
QUOTIENT_RUN = ROOT / "computations/reports/coble_integral_flag_quotient-run.txt"

def _nums(text: str) -> list[int]:
    """Integers written with LaTeX thin spaces (``189\\,720``) or plain."""
    return [int(t.replace("\\,", "").replace(",", "")) for t in re.findall(r"\d[\d\\,]*", text)]


def test_a1_counted_objects_of_the_discriminant_module():
    """B = I_{2,9}, T_Co = B(2), A = B/2B, q([x/2]) = (x,x)_B/2.

    Decides: 527 nonzero isotropic classes, 23 715 isotropic 2-planes, 135 of
    them through one fixed class -- the three numbers the page counts and the
    rows return.
    """
    n = 11
    gram = [1, 1] + [-1] * 9

    def square(x):
        return sum(gram[i] * x[i] for i in range(n))

    vectors = list(itertools.product((0, 1), repeat=n))
    nonzero = [x for x in vectors if any(x)]
    isotropic = [x for x in nonzero if square(x) % 4 == 0]
    assert len(nonzero) == 2047
    assert len(isotropic) == 527, len(isotropic)

    isoset = set(isotropic)
    planes = set()
    for i, u in enumerate(isotropic):
        for v in isotropic[i + 1:]:
            w = tuple((u[k] + v[k]) % 2 for k in range(n))
            if w in isoset:
                planes.add(frozenset((u, v, w)))
    assert len(planes) == 23715, len(planes)

    c = isotropic[0]
    through = sum(1 for plane in planes if c in plane)
    assert through == 135, through
    assert 8 * len(planes) == 189720
    assert 3 * len(planes) == 71145


def test_a1_fibre_identity_and_the_plane_cusps():
    """The four orders the page divides, and the identities that reconcile them."""
    order_q = 46998591897600
    stab_plane = 1981808640
    image_s = 247726080
    assert order_q // stab_plane == 23715
    assert order_q // image_s == 189720
    assert stab_plane // image_s == 8
    assert 30240 * 2 ** 13 == image_s
    assert 8 * 23715 == 189720
    page = page_text(PAGE)
    assert "$F^{\\mathrm{un}}_\\Co=\\bD(T_\\Co)/\\Orth(T_\\Co)$ has one $1$-cusp" in page
    assert "$\\bD(T_\\Co)/\\widetilde\\Orth^+(T_\\Co)$ has $23\\,715\\cdot8=189\\,720$ $1$-cusps" in page
    assert "seven orbits under $R_{\\gent}\\intersect\\Orth^+(T_\\Co)$" in page


def _remark(label: str) -> str:
    """The labelled block of the page, up to its closing fence."""
    text = page_text(PAGE)
    start = text.index("#" + label)
    return text[start:text.index("\n:::", start)]


def test_a1_the_plane_rows_report_the_two_kernel_groups():
    """The theorem on plane orbits names both kernel groups with their common count."""
    counts = _remark("thm:coble-plane-orbit-counts")
    assert "$K = \\ker\\rho_{T_\\Co}$" in counts
    assert "$189\\,720$ orbits under $K$ and under each of $K\\intersect SO$, $K\\intersect O^+$ and $K\\intersect SO^+$" in counts
    rows = _remark("rmk:coble-plane-incidence-rows")
    assert "The groups $K$ and $K^+$ have the same line, plane and flag orbit sets." in rows
    assert "contain all $23\\,715$ finite planes, their integral transport words" in rows


def test_a1_the_plane_rows_record_is_archived():
    """The record of run 43798731423 is in this repository.

    The run's log archive needs admin rights on sage-extensions (the API answers
    403), so the record archived here is the issue's closing comment, retrieved
    verbatim from the public API.  It must carry the run, the revision, both
    counts and both durations.  The page no longer quotes that run: its counts rest
    on the representative data named in the provenance remark, which must exist here.
    """
    rec = (ROOT / "computations/reports/coble_kernel_plane_rows-issue390-run-record.txt").read_text()
    assert "43798731423" in rec and "897e7f7fd4" in rec
    assert rec.count("189720") >= 2
    assert "4013.4" in rec and "1821.2" in rec
    assert "double-coset count" in rec
    named = re.findall(r"`(computations/reports/[\w.-]+)`", _remark("rmk:coble-plane-incidence-row-provenance"))
    assert len(named) == 4, named
    for path in named:
        assert (ROOT / path).exists(), path


def test_a2_every_gamma_co_equality_is_named_with_its_base():
    """The universal group is Orth^+(T_Co); Otilde^+(T_Co) belongs to the invariant marking.

    The equality of the universal group with the stable positive group is false, so the only
    place the string may occur is the sentence that says so.
    """
    offenders = []
    denials = 0
    for path in (ROOT / "writing").rglob("*.md"):
        for lineno, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
            if not re.search(r"\\Gamma_\\Co\s*=\s*\\widetilde\\Orth", line):
                continue
            if "for the actual universal stack is false, by @thm:gamma-co-is-the-stack-monodromy" in line:
                denials += 1
                continue
            offenders.append(f"{path.relative_to(ROOT)}:{lineno}")
    assert offenders == [], offenders
    assert denials == 1, denials
    lattices = page_text(LATTICES)
    assert "#thm:gamma-co-is-stable" in lattices
    assert "The universal unmarked group is $\\Orth^+(T_\\Co)$" in lattices
    assert ("the unpolarized cover-retaining stack has $\\Gamma_\\Co=\\Orth^+(T_\\Co)$, and the "
            "degree-two stack has $\\Gamma_{\\Co,2}=R_{\\gent}\\cap\\Orth^+(T_\\Co)$") in page_text(PAGE)


def test_a2_the_four_groups_are_named_with_their_rows():
    text = page_text(PAGE)
    assert "$F^{\\mathrm{un}}_\\Co=\\bD(T_\\Co)/\\Orth(T_\\Co)$" in text
    counts = _remark("thm:coble-plane-orbit-counts")
    assert "The universal group $\\Gamma_\\Co=\\Orth^+(T_\\Co)$ has one plane orbit" in counts
    assert "For the invariant-marked base, $\\Gamma_\\Co(B)\\subseteq\\widetilde\\Orth^+(T_\\Co)$" in counts
    assert "so $189\\,720$ is a lower bound for its plane-orbit count" in counts
    assert "def:gamma-co-groups" in text
    lattices = page_text(LATTICES)
    assert "These describe the arithmetic quotient of the invariant-marked stack image" in lattices


def test_a3_subgroup_hypothesis_is_the_row_s_group():
    text = parens_normalised(page_text(PAGE))
    section = text[text.index("{#sec-plane-flag-rows}"):]
    assert ("\\rho_{T_\\Co}^{-1}\\pqty{\\Stab_{\\Orth(q_{T_\\Co})}\\bigl(A_{U(2)}\\bigr)} = \\rho_{T_\\Co}^{-1}(P) "
            "= \\Gamma^{\\mathrm{cong}}_{\\Co,2} = R_{\\gent}") in " ".join(text.split())
    assert ("Its positive subgroup is the universal monodromy group $\\Gamma_{\\Co,2}$ "
            "(@thm:gamma-co-is-the-stack-monodromy).") in section
    assert "qst:coble-monodromy-equality" not in text, "the settled question is still cited"
    assert "Thus $[F:S]=8$ and $[Q:S]=189\\,720$." in section


def test_a3_no_unconditional_identity_of_the_monodromy_and_arithmetic_groups():
    """The monodromy group is the positive subgroup of R_{gent}, never R_{gent} itself.

    thm:gamma-co-is-the-stack-monodromy proves Gamma_{Co,2} = R_{gent} cap O^+.  An equality
    with R_{gent} that drops the positive subgroup is false: R_{gent} also has
    elements that exchange the two period components.
    """
    text = page_text(PAGE)
    equality = re.compile(r"\\Gamma_\{\\Co,2\}\s*=\s*R_\{\\gent\}")
    positive = re.compile(r"\\Gamma_\{\\Co,2\}\s*=\s*R_\{\\gent\}(\s*\\(intersect|cap)\s*(\\Orth|O)\^\+|\^\{\+\})")
    written = [(n, line) for n, line in enumerate(text.splitlines(), 1) for _ in equality.finditer(line)]
    assert written, "the page no longer states the equality"
    bad = [f"{n}: {line.strip()[:120]}" for n, line in written
           if len(equality.findall(line)) != len(positive.findall(line))]
    assert not bad, bad
    assert not positive.search("$\\Gamma_{\\Co,2} = R_{\\gent}$")


def test_a3_no_integral_orbit_count_from_a_finite_containment():
    """Every transitivity used in the section is integral, or counts classes.

    The failure mode the issue names is reading finite containment (a subgroup of
    Orth(q)) as arithmetic flag transitivity.  The section's two uses of a finite
    action are the class action of GL(J_0)<=S_3, which counts H_0-orbits on a
    three-element set, and the class-orbit reduction, whose integral step is
    thm:cusp-lifting(1), (4).  Both must be present with their integral support.
    """
    text = page_text(PAGE)
    section = text[text.index("{#sec-plane-flag-rows}"):]
    assert "GL(J_0)\\cong S_3" in section
    assert "By @thm:cusp-lifting(1), (4), the fibres of this class map are single $\\widetilde\\Orth^+(T_\\Co)$-orbits." in section
    assert "By @lem:I29-plus-line-transitivity there is $g\\in\\Orth(B)$ with $gu=v$." in section
    assert "then $tk\\in\\widetilde\\Orth^+(T_\\Co)$ still sends $u$ to $v$" in section
    assert "The integral double-coset reduction and the common integral transporter give the actual flag and endpoint bijections." in section


def test_a3_the_fibre_hypothesis_is_the_row_s_double_coset_count():
    """The fibre index is the number the row divides by, with both factors displayed.

    ``thm:plane-fibre(1)`` computes the fibre over one ``J`` as ``[F:S] = 8``; the
    row's count is the quotient of ``|Q|`` by the image of the integral plane
    stabilizer.  The page must display that quotient, its value and its
    factorisation, or the two hypotheses are not connected to the row.
    """
    section = " ".join(_remark("rmk:coble-plane-incidence-rows").split())
    assert "For $F=\\Stab_Q(J)$ and $S=\\rho(\\Stab_{\\Orth(B)}(P))$, the number of stable plane orbits is" in section
    assert ("\\frac{\\abs Q}{\\abs S} =\\frac{46\\,998\\,591\\,897\\,600}{247\\,726\\,080} =189\\,720 "
            "=\\frac{\\abs Q}{\\abs F}\\frac{\\abs F}{\\abs S} =23\\,715\\cdot8.") in section
    assert "The eight elements of $F/S$ index the integral lifts over each finite plane." in section


def test_a4_no_plane_row_is_described_as_uncomputed():
    pattern = re.compile(
        r"(plane\s+(row|orbit|fibre)|1-cusp)[^.]{0,140}(uncomputed|not computed|no page proof|never computed)",
        re.IGNORECASE,
    )
    hits = []
    for path in (ROOT / "writing").rglob("*.md"):
        for lineno, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
            if pattern.search(line):
                hits.append(f"{path.relative_to(ROOT)}:{lineno}")
    assert hits == [], hits


def _gamma_co_2_edges_from_log() -> dict[tuple[str, str], int]:
    edges = {}
    for line in LOG_391.read_text(errors="replace").splitlines():
        m = re.search(r"\[Gamma_\{Co,2\}\] edge \d+: (L_?\d) < (P_?\d); line=\(\((.+?)\),\); plane=\(\((.+?)\), \(", line)
        if m:
            assert m.group(3) and m.group(4), "edge without both witnesses"
            edges[(m.group(1).replace("_", ""), m.group(2).replace("_", ""))] = 0
    return edges


def _prose_edge_table() -> dict[tuple[str, str], int]:
    table = {}
    for line in page_text(PAGE).splitlines():
        for m in re.finditer(r"\$(L_?\d)<(P_?\d)\$\s*\|\s*\$(\d+)\$", line):
            table[(m.group(1).replace("_", ""), m.group(2).replace("_", ""))] = int(m.group(3))
    return table


def test_a5_public_incidence_matches_the_prose_table():
    """The archived #391 log's edges are exactly the page's thirteen labels."""
    log = LOG_391.read_text(errors="replace")
    lines = re.findall(r"\[Gamma_\{Co,2\}\] line cusp \d+:", log)
    planes = re.findall(r"\[Gamma_\{Co,2\}\] plane cusp \d+:", log)
    assert (len(lines), len(planes)) == (4, 7), (len(lines), len(planes))
    assert "[O(T_Co)] 1 edges over 1 line cusps and 1 plane cusps" in log
    assert "[Gamma_{Co,2}] 13 edges over 4 line cusps and 7 plane cusps" in log
    assert set(_gamma_co_2_edges_from_log()) == set(_prose_edge_table())


def test_a5_the_two_number_sets_are_the_parameter_and_the_measure():
    """13 edges, 13 flag orbits, but 569 160 integral flags: different objects.

    The edge table's weights are counts of integral flags over each endpoint
    pair; their sum must be the kernel's flag total, and their multiset must be
    the thirteen G_Co flag-orbit sizes from the committed transcript.  The
    *number* of edges (13) equals the number of flag orbits here only because
    the forgetful map happens to be injective for this group, which the page
    states as a computed special case and which prop:coble-flag-orbits-and-edges(3)
    does not assert in general.
    """
    table = _prose_edge_table()
    assert len(table) == 13
    assert sum(table.values()) == 569160
    run = QUOTIENT_RUN.read_text()
    sizes = _nums(re.search(r"star-decorated flag orbits: 13 \[(.*?)\]", run).group(1))
    assert len(sizes) == 13 and sum(sizes) == 569160
    assert sorted(table.values()) == sorted(sizes)
    j0 = [1, 2, 3]
    ident = lambda x: x
    trans = lambda x: x if x == 3 else {1: 2, 2: 1}[x]
    cyc = lambda x: {1: 2, 2: 3, 3: 1}[x]
    def orbit(p, group):
        seen, stack = {p}, [p]
        while stack:
            q = stack.pop()
            for g in group:
                r = g(q)
                if r not in seen:
                    seen.add(r)
                    stack.append(r)
        return seen
    def orbits(group):
        seen, out = set(), 0
        for p in j0:
            if p in seen:
                continue
            out += 1
            seen |= orbit(p, group)
        return out
    s2, s3 = [ident, trans], [ident, trans, cyc]
    assert orbits([ident]) == 3
    assert orbits(s2) == 2
    assert orbits(s3) == 1


def test_a5_the_seven_and_thirteen_are_reproduced_from_the_module():
    """The two orbit counts recomputed here, not only transcribed from a record.

    ``coble_a2-plane-flag-orbit-reproduction.py`` builds ``A_{S_En} = C/2C`` for
    ``C = U + E8(-1)``, the nine G_Co transvections, the eight stars of every
    isotropic plane and the flags, and counts the orbits with no Sage and no
    provider call.  Its transcript must carry the same seven and thirteen.
    """
    run = (ROOT / "computations/reports/coble_a2-plane-flag-orbit-reproduction-run.txt").read_text()
    assert "nonzero isotropic classes of A: 527" in run
    assert "isotropic 2-planes: 23715" in run
    assert "stars of each J: 8" in run
    assert "G_Co-orbits of decorated planes: 7" in run
    assert "G_Co-orbits of flags: 13" in run
    assert "151200" in run and "2160" in run


def test_a6_stable_flag_count_is_a_page_proof():
    text = page_text(PAGE)
    cor = text[text.index("#cor:coble-flag-counts-per-group"):]
    cor = cor[: cor.index(":::")]
    assert "3\\cdot 23\\,715\\cdot 8 = 569\\,160" in cor
    assert "for the stable group it is both the flag count and the edge count" in cor
    eight = text[text.index("#cor:coble-eight-standard-line-counts"):]
    eight = eight[: eight.index("::: {.proposition")]
    assert "569\\,160" in eight and "189\\,720" in eight and "527" in eight
    assert "527\\cdot1080=189\\,720\\cdot3=569\\,160" in eight


def test_a6_the_kernel_incidence_rests_on_its_integral_flags():
    """The kernel's incidence relation has its own integral certificate.

    The first form of this case kept the page from claiming that a pending call had returned.
    The page now gives an integral transporter for each of the 569160 flags instead, so it must
    say what each record proves, for which group, and what is checked about it.
    """
    rows = _remark("rmk:coble-plane-incidence-rows")
    assert "give all $569\\,160$ integral incidence flags" in rows
    assert "gives an integral $11\\times11$ transporter in $K$" in rows
    assert "These matrices establish the same orbit and endpoint relation for $K^+$" in rows
    assert "preserves the integral Gram form and acts trivially on $A_{T_\\Co}$" in rows
    assert "for $K^+$ it also preserves the chosen component of the positive two-plane domain" in rows
    audit = "computations/reports/coble_kernel_public_incidence_audit.py"
    assert audit in rows and (ROOT / audit).exists()
    sizes = _nums(rows[rows.index("form thirteen orbits of cardinalities"):].split("$$")[1].replace(",\\", " "))
    assert len(sizes) == 13 and sum(sizes) == 3 * 189720
    assert sorted(sizes) == sorted(_prose_edge_table().values())
    forbidden = re.compile(r"kernel[- ]incidence (row|relation) (has )?returned", re.IGNORECASE)
    for path in (ROOT / "writing").rglob("*.md"):
        assert not forbidden.search(path.read_text(errors="replace")), path


def test_a7_rows_are_records_and_no_count_is_read_off_a_card():
    """The representative data are this repository's records, and no database card is a source."""
    text = page_text(PAGE)
    assert "lattice-database" not in text
    provenance = _remark("rmk:coble-plane-incidence-row-provenance")
    assert "The full integral flag archive is indexed by" in provenance
    assert "computations/reports/coble_integral_flag_certificate_manifest.json" in provenance
    assert "The weighted incidence relation is given in" in provenance


def _run_all() -> int:
    items = [(name, fn) for name, fn in sorted(globals().items()) if name.startswith("test_")]
    failures = 0
    for name, fn in items:
        try:
            fn()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
        else:
            print(f"ok   {name}")
    print(f"\n{len(items) - failures}/{len(items)} checks pass")
    return failures


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
