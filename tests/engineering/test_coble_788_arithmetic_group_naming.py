"""research#788: the monodromy group is never identified with the full restricted stabilizer.

``thm:gamma-co-is-the-stack-monodromy`` proves ``Gamma_{Co,2} = R_gent cap O^+(T_Co)``.
The restricted stabilizer ``R_gent = rho-bar^{-1}(P)`` itself is larger: a reflection in a
vector of square two lies in it and exchanges the period components, so the index is two
(``thm:coble-monodromy-versus-enriques(2),(3)``).  A page that writes
``Gamma_{Co,2} = R_gent`` without the positive part says something false about the
monodromy group, and a set or a count computed through it is the larger group's.

The first version of this file was written while the reverse inclusion was the open
question ``qst:coble-monodromy-equality``.  That question is answered, its label is gone,
and the cases below require the proved equality in its place.

Run: python3 tests/engineering/test_coble_788_arithmetic_group_naming.py
"""

from __future__ import annotations

import pathlib
import re

from book_pages import chapters, page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
WRITING = ROOT / "writing"
PAGE = WRITING / "coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group"

IDENTITY = re.compile(
    r"\\Gamma_\{\\Co,2\}\s*=\s*"
    r"(?:\\bar\\rho\^\{-1\}\(P\)|R_\{\\gent\})(?!\s*\\(?:intersect|cap)\s*(?:\\Orth|O)\^\+|\^\{?\+)")

REFUTING = ("is false", r"\neq", "refut")


def conditional_sites() -> list[str]:
    """Every line of writing/ that asserts the equality outside a refuting context."""
    out = []
    for path in sorted(WRITING.rglob("*.md")):
        if ".book" in path.parts or ".assets" in path.parts:
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if not IDENTITY.search(line):
                continue
            if any(mark in line for mark in REFUTING):
                continue
            out.append(f"{path.relative_to(ROOT)}:{n}")
    return out


def test_no_page_identifies_the_monodromy_group_with_the_arithmetic_one():
    sites = conditional_sites()
    assert not sites, sites


def test_the_identity_guard_separates_the_positive_part():
    for false in (r"\Gamma_{\Co,2}=R_{\gent}$", r"\Gamma_{\Co,2} = \bar\rho^{-1}(P)$",
                  r"\Gamma_{\Co,2}=R_{\gent}, of index"):
        assert IDENTITY.search(false), false
    for proved in (r"\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)", r"\Gamma_{\Co,2}=R_{\gent}^{+}",
                   r"\Gamma_{\Co,2}=\bar\rho^{-1}(P)\intersect\Orth^+(T_\Co)"):
        assert not IDENTITY.search(proved), proved


def test_the_pages_state_the_containment_the_equality_and_the_index():
    lattices = page_text(LATTICES)
    assert "\\Gamma_{\\Co,2}\\subseteq R_{\\gent}\\cap\\Orth^+(T_\\Co)" in lattices
    assert "3. $\\Gamma_{\\Co,2}\\ne R$." in lattices
    assert "$R=H\\sqcup s_\\zeta H$, $[R:H]=2$" in lattices
    assert "\\Gamma_{\\Co,2}=R_{\\gent}\\cap\\Orth^+(T_\\Co)" in page_text(CONSTRUCTION)
    for path in (*chapters(LATTICES), *chapters(CONSTRUCTION), *chapters(PAGE), KSBA):
        assert "qst:coble-monodromy-equality" not in path.read_text(), path.name


LATTICES = WRITING / "coble/lattices-and-moduli/lattices"
CONSTRUCTION = WRITING / "coble/lattices-and-moduli/moduli-construction"
KSBA = WRITING / "coble/stable-limits/ksba.md"


def test_no_prose_says_the_monodromy_group_is_the_restricted_stabilizer():
    """`Gamma_{Co,2} is the restricted stabilizer R_gent` is the refuted identity in prose."""
    for path in (*chapters(PAGE), KSBA):
        text = path.read_text()
        assert "$\\Gamma_{\\Co,2}$ is the restricted stabilizer" not in text, path.name
        assert "\\Gamma_{\\Co,2} is the restricted stabilizer" not in text, path.name
    ksba = KSBA.read_text()
    assert "The group $\\Gamma_{\\Co,2}$ is not this full stabilizer" in ksba
    assert "The full two-component stabilizer is not the monodromy group." in ksba


def test_no_page_infers_membership_in_the_monodromy_group():
    """A lattice computation places an element in R_gent; Gamma_{Co,2} needs the orientation too.

    The transporter at cusp 5 is an isometry fixing delta and preserving the discriminant
    decomposition, that is an element of Gent, so its restriction lies in R_gent.  It lies in
    Gamma_{Co,2} = R_gent cap O^+ only because it also fixes an oriented positive plane, and
    the page has to give that second step.
    """
    text = KSBA.read_text()
    for phrase in ("form-preserving, in $\\Gamma_{\\Co,2}$",
                   "places in $\\Gamma_{\\Co,2}$",
                   "returns an element of $\\Gamma_{\\Co,2}$",
                   "The membership test in $\\Gamma_{\\Co,2}$"):
        assert phrase not in text, phrase
    proof = text[text.index("#prop:coble-root-orbits-cusp-five"):]
    assert "and its restriction to $T$ lies in $R_{\\gent}$" in proof
    assert "The oriented positive plane they span is fixed pointwise." in proof
    assert "Thus $A|_T\\in R_{\\gent}\\cap\\Orth^+(T)$." in proof


def test_the_cusp_five_orbits_are_the_arithmetic_groups():
    """The cusp-5 orbits are computed for R_gent and for its positive part separately.

    A positive R_gent-relation does not descend to a subgroup by itself; the transporter of
    roots 13 and 14 is orientation-preserving, so the relation holds in Gamma_{Co,2}.  The
    negative relation (12,13) is decided in the larger group and hence in the smaller.
    """
    text = KSBA.read_text()
    statement = text[text.index("#prop:coble-root-orbits-cusp-five"):]
    statement = statement[:statement.index("\n:::")]
    assert "the orbits for $R_{\\gent}$ are $\\{12\\}$ and $\\{13,14\\}$" in statement
    assert ("The same partition holds for $R_{\\gent}\\cap\\Orth^+(T)$, hence for the actual "
            "$\\Gamma_{\\Co,2}$ by @thm:gamma-co-is-the-stack-monodromy") in statement
    assert "**An orientation-preserving transporter.**" in text


def test_the_cusp_five_transporter_has_the_stated_properties():
    """The matrix printed on the page, multiplied out."""
    text = KSBA.read_text()
    block = text[text.index("**An orientation-preserving transporter.**"):]
    rows = re.search(r"\\begin\{pmatrix\}\n(.*?)\n\\end\{pmatrix\}", block, re.S).group(1)
    a = [[int(x) for x in row.removesuffix("\\\\").split("&")] for row in rows.splitlines()]
    assert len(a) == 12 and all(len(row) == 12 for row in a)

    def apply(v):
        return [sum(x * y for x, y in zip(row, v)) for row in a]

    def vector(name):
        entries = re.search(re.escape(name) + r"&=\(([-\d,]+)\)\^t", text).group(1)
        return [int(x) for x in entries.split(",")]

    delta = [1, -1] + [0] * 10
    eta, r12, r13, r14 = map(vector, ("\\eta", "r_{12}", "r_{13}", "r_{14}"))
    assert [apply(apply(row)) for row in ([int(i == j) for j in range(12)] for i in range(12))] == \
        [[int(i == j) for j in range(12)] for i in range(12)]
    assert apply(delta) == delta and apply(eta) == eta
    assert apply(r13) == r14 and apply(r14) == r13
    quadratic = [(v[2] % 2) * (v[3] % 2) for v in (r12, r13, r14)]
    assert quadratic == [1, 0, 0]
    for p in ([1, 1] + [0] * 10, [0, 0, 5, 3, 0, 6, 6, 10, 8, 6, 4, 2]):
        assert apply(p) == p


def test_no_page_infers_r_gent_from_the_full_stabilizer():
    """R_gent is the image of Stab_{Gent}(delta), not of Stab_{O(T_En)}(delta).

    Gent = rho^{-1}(M) is the summand-preserving subgroup of O(T_En)
    (prop:sterk-group-identification(2)), so an isometry that fixes delta but is not
    checked to preserve the two summands of A_{T_En} lies only in the image of the full
    stabilizer, which strictly contains R_gent (prop:gamma-co-images(3)).  Two valid
    criteria remain: membership in Gent, and membership in ker(rho_{T_En}), the second
    because a reflection in a vector of the lattice is discriminant-trivial.
    """
    text = KSBA.read_text()
    for phrase in ("so its restriction to $T_\\Co$ lies in $R_{\\gent}$ (@prop:gamma-co-images(3))",
                   "that is in $R_{\\gent}$",
                   "and preserving both summands, so its restriction"):
        assert phrase not in text, phrase
    assert "An isometry of $T_\\En$ fixing $\\delta$ and $\\eta_5$ need not lie in $\\gent$." in text
    assert ("the discriminant action preserves both marked summands, so $A\\in\\gent$ by "
            "@prop:sterk-group-identification(2)") in text
    assert "the discriminant kernel, which is contained in $\\gent$ by @prop:sterk-group-identification(2)" in text


def test_no_page_reads_discriminant_triviality_as_monodromy_membership():
    """ker(rho-bar) <= R_gent (prop:gamma-co-images(3)), but ker(rho-bar) is not in Gamma_{Co,2}.

    The reflection in a vector of square two is discriminant-trivial and exchanges the
    period components.  So a page may pass from trivial discriminant action to
    Gamma_{Co,2} only together with preservation of the period component.
    """
    text = KSBA.read_text()
    assert "so $s_m\\in\\Gamma_{\\Co,2}$" not in text
    assert ("so it preserves the period component. Thus it belongs to the stable positive "
            "subgroup, hence to $\\Gamma_{\\Co,2}$") in text
    assert ("A reflection $s_\\zeta$ in a vector of square two belongs to $\\ker\\bar\\rho\\subset R$ "
            "but exchanges the period components") in page_text(LATTICES)


def test_the_shear_is_placed_in_the_arithmetic_group_corpus_wide():
    """The same inference outside ksba.md: the shear is discriminant-trivial, hence in R_gent."""
    sites = []
    for path in sorted(WRITING.rglob("*.md")):
        if ".book" in path.parts or ".assets" in path.parts:
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if "\\Gamma_{\\Co,2}" not in line:
                continue
            if "not in $\\Gamma_{\\Co,2}$" in line:
                continue
            if re.search(r"(shear|reflection in a vector|trivially on .?A_|ker\\bar\\rho)"
                         r"[^.;]{0,160}\\Gamma_{\\Co,2}", line):
                sites.append(f"{path.relative_to(ROOT)}:{n}")
    assert not sites, sites


def test_root_reflections_are_split_by_the_square():
    """A lattice reflection is discriminant-trivial by integrality only for w^2 = -2.

    The coefficient 2(x*,w)/(w,w) is integral when w^2 = -2 and a half-integer in general
    when w^2 = -4, so only the (-2)-roots lie in ker(rho_{T_En}) by integrality; the
    lift-dependence of the (-4)-roots is a separate criterion, and the page must say which
    is which.
    """
    text = KSBA.read_text()
    assert "moves every dual vector by an integral multiple of that vector" not in text
    assert "a $(-2)$ vector $\\alpha$ of $\\ten$ has $s_\\alpha(x) = x + (x, \\alpha)\\alpha$" in text
    assert ("the lift-dependence that @lem:sterk-reflection-lift-criterion(3) records for the "
            "printed $(-4)$ roots at cusps $2$, $3$ and $4$") in text


def test_the_former_question_is_answered_the_same_way_on_every_page():
    text = KSBA.read_text()
    assert "and not in $\\Gamma_{\\Co,2}$" not in text
    assert "is not asserted either way" not in text
    assert ("$\\Gamma_{\\Co,2}=R_{\\gent}\\cap\\Orth^+(T)\\subset\\Gamma_\\Co=\\Orth^+(T)$ by "
            "@thm:gamma-co-is-the-stack-monodromy") in text


REGISTER = WRITING / "open-questions.md"
RS_SECTIONS = WRITING / "research-statement/sections"


def test_the_register_keeps_only_the_stable_pair_half_of_the_cusp_five_question():
    """The root orbits at cusp 5 are decided (prop:coble-root-orbits-cusp-five), so the register
    may list only the comparison of the stable pairs, and may not call the orbits open."""
    rows = [l for l in REGISTER.read_text(encoding="utf-8").splitlines()
            if "no-moduli-loss" in l or "no_moduli_loss" in l]
    assert len(rows) == 1, rows
    assert "Decorated stable-pair separation at cusp five" in rows[0]
    assert "@qst:cusp-five-stable-pairs" in rows[0]
    assert "orbit" not in rows[0]


def test_the_volume_names_each_group_by_its_own_statement():
    """Gamma_Co and Gamma_{Co,2} are different groups, and both are determined.

    Gamma_Co = O^+(T_Co) and Gamma_{Co,2} = R_gent cap O^+(T_Co).  No page of the book and no
    section of the research statement may still send either group to the question it
    replaced, or name the stable group Otilde^+(T_Co) as a conjectural value of Gamma_Co.
    """
    rs = "\n".join(path.read_text() for path in RS_SECTIONS.glob("*.md"))
    book = "\n".join(p.read_text(encoding="utf-8") for p in (WRITING / "coble").rglob("*.md"))
    for label in ("qst:coble-monodromy-equality", "conj:gamma-co-stable"):
        assert label not in rs and label not in book, label
    assert "R_{\\gent}\\cap\\Orth^+(T_{\\Co})" in rs
    assert "\\Gamma_\\Co=\\Orth^+(T_\\Co)" in page_text(CONSTRUCTION)


def _run_all() -> int:
    tests = [(n, f) for n, f in sorted(globals().items())
             if n.startswith("test_") and callable(f)]
    failures = 0
    for name, fn in tests:
        try:
            fn()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
        else:
            print(f"ok   {name}")
    print(f"\n{len(tests) - failures}/{len(tests)} checks pass")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(_run_all())
