"""Acceptance gate for research#671 (A28), item 1 of prob:coxeter-completeness at the labelled cusp.

The issue's acceptance is one sentence: "Done when the question is settled in ``writing/`` with a
proof, a disproof, or a computation record, and every page that cites the open form is updated."
Neither target theorem is settled.  What this gate locks is the state of item 1 of
@prob:coxeter-completeness -- the cusp lattice and the image of its stabilizer:

  item 1a  the image of the labelled cusp stabilizer is determined: it is the preimage under the
           discriminant representation of the stabilizer of ONE class e_0 = [h/2] of A_K, and no
           prescribed action on the U(2) block is needed, so the lifting theory the page used to
           name is not needed either.
  item 1b  that class is pinned by the lattice: it is the only class of square 1/2 whose
           orthogonal complement carries the E_8(-2) form, and it is the all-ones class.
  item 1c  every root of the cusp lattice fixes it, so the image contains every reflection and the
           chamber at cusp 2 is the unpolarized nine-wall chamber.  The other three degree-two
           cusps have the groups and chambers of thm:coble-four-arithmetic-cusp-groups.
  item 2   the statements that stood on the page against a DIFFERENT class ([H_0/2], whose
           complement is <-2>^8 and not E_8(-2)) are withdrawn, and no page still declares, cites
           or asserts them.

The tests read the page and the transcript for structure, and ``test_b_the_arithmetic_is_re_derived``
rebuilds A_K, e_0 and the verdicts in exact arithmetic.  Nothing here claims either target theorem
settled.
"""

from __future__ import annotations

import pathlib
import re
from fractions import Fraction as F
from itertools import product

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / "writing/coble/heegner-report"
OPEN_QUESTIONS = ROOT / "writing/open-questions.md"
SCRIPT = ROOT / "computations/reports/coble_671-cusp-image-and-the-labelled-chamber.py"
RECORD = ROOT / "computations/reports/coble_671-cusp-image-and-the-labelled-chamber-run.txt"

LEMMA = "lem:cusp-image-is-the-stabilizer-of-a-class"
THEOREM = "thm:labelled-chamber-is-the-unpolarized-chamber"
WITHDRAWN = ("thm:unpolarized-root-outside-labelled", "cor:labelled-simple-system-census",
             "thm:labelled-chamber-extra-wall")

N = 9


def page() -> str:
    return page_text(PAGE)


def record() -> str:
    return RECORD.read_text(encoding="utf-8")


def block(text: str, ident: str) -> str:
    start = text.index(f"#{ident}")
    return text[start:text.index("\n:::", start)]



def proof_after(text: str, ident: str) -> str:
    """The proof that follows the labelled block, with nothing but blank lines between them."""
    start = text.index(f"#{ident}")
    end = text.index("\n:::", start) + len("\n:::")
    rest = text[end:].lstrip("\n")
    assert rest.startswith("::: {.proof}"), f"{ident} is not followed by its proof"
    return rest[:rest.index("\n:::", 4)]


def test_a1_the_image_is_stated_as_the_stabilizer_of_one_class() -> None:
    text = page()
    body = block(text, LEMMA)
    assert "\\Stab_{O(A_K)}([h/2])" in body
    assert "$K=\\langle h\\rangle\\perp E_8(-2)$" in body
    assert "corresponding to cusp $2$" in body
    assert "it is not the formula for the other three cusps" in body
    assert "Every isometry of $A_K$ fixes its characteristic class $c=[h/2]$" in proof_after(text, LEMMA)


def test_a1_the_theorem_stands_with_its_proof() -> None:
    text = page()
    assert re.search(r"::: \{\.theorem #" + THEOREM + r"\b", text)
    body = block(text, THEOREM)
    assert "Its chamber is the nine-wall chamber of @thm:unpolarized-coxeter." in body
    assert "The other three degree-two cusps have the different groups and chambers of @thm:coble-four-arithmetic-cusp-groups." in body
    assert "The equality of groups is the preceding lemma." in proof_after(text, THEOREM)


def test_a1_the_page_no_longer_needs_the_lifting_theory_it_named() -> None:
    """The proof of the lemma uses the finite computation on A_K and one cited lemma, and no lift."""
    text = page()
    assert "A shortcut for the first is not available either" not in text
    proof = proof_after(text, LEMMA)
    assert "lift" not in proof
    assert re.findall(r"@([a-z]+:[\w-]+)", proof) == ["lem:cusp-image-is-finite"]


def test_a2_the_withdrawn_statements_are_gone() -> None:
    """No page declares or cites a withdrawn statement."""
    pages = [p for p in (ROOT / "writing").rglob("*.md") if ".book" not in p.parts]
    assert len(pages) > 100, "the sweep found too few pages"
    for path in pages:
        text = path.read_text(encoding="utf-8", errors="replace")
        for ident in WITHDRAWN:
            assert f"#{ident}" not in text, f"{path}: {ident} is still declared as a statement"
            assert f"@{ident}" not in text, f"{path}: {ident} is still referred to as live"


def test_a2_no_page_still_asserts_the_old_census() -> None:
    for path in [PAGE, OPEN_QUESTIONS]:
        text = page_text(path)
        assert "exactly one lies outside" not in text, path
        assert "loses exactly the node" not in text, path



def test_a2_the_record_prints_what_the_page_cites() -> None:
    text = record()
    for line in ("with the E_8(-2) complement: 1",
                 "and it is [(1, 1, 1, 1, 1, 1, 1, 1, 1)]",
                 "primitive (-4)-root patterns tested: 23",
                 "with an odd number of odd coordinates: 0",
                 "complement of 3H_0 - E_1 - ... - E_8:   0 vectors of square -2,  240 of square -4"):
        assert line in text, line


def test_a2_the_record_says_what_it_does_not_use() -> None:
    assert "No provider call" in SCRIPT.read_text(encoding="utf-8")
    assert "No provider call" in record()


def test_b_the_arithmetic_is_re_derived() -> None:
    """A_K, the candidate class, the complement forms and the nine verdicts, from scratch."""
    def q(m):
        return (m[0] - sum(m[1:])) % 4

    def b(m, k):
        return (m[0] * k[0] - sum(m[i] * k[i] for i in range(1, N))) % 2

    classes = [tuple(m) for m in product((0, 1), repeat=N)]
    profile = {}
    for m in classes:
        profile[q(m)] = profile.get(q(m), 0) + 1
    assert profile == {0: 136, 1: 136, 2: 120, 3: 120}, "not the cusp lattice's level profile"

    def orth_basis(f):
        e = [tuple(1 if j == i else 0 for j in range(N)) for i in range(N)]
        piv = [(i, e[i]) for i in range(N) if b(f, e[i]) == 1]
        i0, e0 = piv[0]
        bas = [tuple((v[j] + e0[j]) % 2 for j in range(N)) for i, v in piv[1:]]
        return bas + [e[i] for i in range(N) if not any(i == p[0] for p in piv)]

    def sub(f):
        bas = orth_basis(f)
        vecs, prof = [], {}
        for coeff in product((0, 1), repeat=len(bas)):
            v = [0] * N
            for c, w in zip(coeff, bas):
                if c:
                    v = [t + u for t, u in zip(v, w)]
            v = tuple(t % 2 for t in v)
            vecs.append(v)
            prof[q(v)] = prof.get(q(v), 0) + 1
        return prof

    cands = [f for f in classes if q(f) == 1 and sub(f) == {0: 136, 2: 120}]
    assert cands == [tuple([1] * N)], cands
    e0 = cands[0]

    assert sub(tuple(1 if i == 0 else 0 for i in range(N))) != {0: 136, 2: 120}

    r = {"r_0": tuple(1 if i in (0, 1, 2, 3) else 0 for i in range(N))}
    for i in range(1, 8):
        v = [0] * N
        v[i], v[i + 1] = 1, 1
        r[f"r_{i}"] = tuple(v)
    for name, cl in r.items():
        assert b(e0, cl) == 0, f"{name} does not fix e_0"
    eH = tuple(1 if i == 0 else 0 for i in range(N))
    assert b(eH, r["r_0"]) == 1, "the withdrawn criterion should differ exactly on r_0"

    def patterns(target, parts, biggest):
        if target < 0:
            return
        if parts == 0:
            if target == 0:
                yield ()
            return
        for v in range(min(biggest, int(target ** 0.5)), -1, -1):
            for rest in patterns(target - v * v, parts - 1, v):
                yield (v,) + rest

    seen = 0
    for a in range(-4, 5):
        for bpat in patterns(a * a + 2, 8, 4):
            seen += 1
            assert (abs(a) % 2 + sum(1 for v in bpat if v % 2)) % 2 == 0, (a, bpat)
    assert seen > 10, seen



def test_a3_the_status_ledger_carries_the_new_state() -> None:
    text = page()
    row = [l for l in text.split("\n") if l.startswith("| The four arithmetic cusp groups have chambers of AN types")]
    assert len(row) == 1
    assert "$10a,10i,10f,10c$, with $9,11,10,13$ walls" in row[0]
    assert "The nine-wall unpolarized chamber is the degree-two cusp-$2$ case." in row[0]
    assert "@thm:coble-four-arithmetic-cusp-groups" in row[0]


def test_a3_the_open_question_register_names_it() -> None:
    """The register lists the settled chambers as established, with the issue that settled them."""
    text = OPEN_QUESTIONS.read_text(encoding="utf-8")
    line = [l for l in text.split("\n") if "completeness of the four arithmetic chambers" in l]
    assert len(line) == 1
    assert "research#781" in line[0]
    assert "are established" in line[0]


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
