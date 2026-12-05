"""Regression for the integral lifting criterion of research#658.

The historical generator probe remains unchanged. The existing stack monodromy
theorem now supplies geometric membership of its class-moving control; the
invariant-marked and labelled problems retain the stable lifting.
"""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md"
STACK = ROOT / "writing/coble/lattices-and-moduli/moduli-construction/quotient-stack-presentations-and-monodromy.md"
MONODROMY = ROOT / "writing/coble/lattices-and-moduli/lattices/monodromy-groups.md"
REGISTER = ROOT / "writing/open-questions.md"
TRANSCRIPT = ROOT / "computations/reports/coble_658-gamma-co-discriminant-probe-run.txt"
PROBE = ROOT / "computations/reports/coble_658-gamma-co-discriminant-probe.py"


def block(text: str, label: str) -> str:
    """The body of the div whose id is `label`."""
    start = text.index("#" + label)
    body_start = text.index("\n", start) + 1
    end = text.index("\n:::", body_start)
    return text[body_start:end]


def test_theorem_and_equivalence_are_on_the_page():
    text = PAGE.read_text(encoding="utf-8")
    lifting = block(text, "thm:coble-strong-lifting")
    assert r"\mathrm{res}\circ\mathrm{Ext} = \id" in lifting
    assert r"\{1,s_k\}" in lifting
    assert r"\mathrm{Ext}(\varphi)(k) = k" in lifting
    prop = block(text, "prop:gamma-co-strong-lifting")
    assert r"Let $G\leq\Orth^+(T_\Co)$" in prop
    assert r"if and only if $G\subseteq\widetilde\Orth^+(T_\Co)$" in prop
    assert r"if and only if $G=\widetilde\Orth^+(T_\Co)$" in prop


def test_the_sign_half_is_stated_in_the_spinor_kernel_and_not_in_SO():
    text = PAGE.read_text(encoding="utf-8")
    lemma = block(text, "lem:monodromy-is-spinor-positive")
    assert r"\Orth^+(T_\Co)=\Theta_\bR(T_\Co)" in lemma
    assert "SO^+" not in lemma
    proof = text[text.index("#lem:monodromy-is-spinor-positive"):]
    proof = proof[proof.index("::: {.proof}"):proof.index(":::", proof.index("::: {.proof}") + 10)]
    assert "determinant $-1$" in proof
    assert "$[-\\delta^2/2]=[1]$" in proof


def test_universal_and_invariant_marked_monodromy_are_not_conflated():
    text = STACK.read_text(encoding="utf-8")
    universal = block(text, "thm:gamma-co-is-the-stack-monodromy")
    assert r"\Gamma_\Co=\Orth^+(T_\Co)" in universal
    assert r"\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)" in universal
    marked = block(text, "cor:coble-invariant-marking-monodromy")
    assert r"\widetilde\Orth^+(T_\Co)" in marked
    assert "invariant-marked" in marked or "invariant marking" in marked
    labelled = block(MONODROMY.read_text(encoding="utf-8"), "thm:gamma-co-is-stable")
    assert r"\Gamma_\Co(B)\leq K^+" in labelled
    assert "integral" in labelled and "projective" in labelled


def test_no_page_asserts_the_false_universal_stable_equality():
    pattern = re.compile(r"\\Gamma_\\Co\s*=\s*\\widetilde\\Orth\^\+\(T_\\Co\)")
    occurrences = [
        (path.relative_to(ROOT), line)
        for path in (ROOT / "writing").rglob("*.md")
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines()
        if pattern.search(line)
    ]
    assert occurrences, "the explicit refutation must remain in the book"
    assert all("false" in line and "@thm:gamma-co-is-the-stack-monodromy" in line
               for _, line in occurrences), occurrences


def test_the_register_tracks_arithmetic_and_geometric_obligations():
    text = REGISTER.read_text(encoding="utf-8")
    assert "The integral cusp correspondence" in text and "/issues/658" in text
    assert "@thm:gamma-co-is-the-stack-monodromy" in text
    assert "@cor:coble-invariant-marking-monodromy" in text
    assert "@qst:coble-stable-limit-cusps" in text and "/issues/669" in text
    assert "@qst:gamma-co-sign-is-realised" in text and "/issues/663" in text


def test_the_probe_exercises_both_answers_on_known_elements():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "determinant -2048" in out
    assert "control 1, s_r for r = h + a_1 of square -2: isometry True, acts trivially on A_{T_Co} True" in out
    assert "control 2, the swap e' <-> f' of the U(2) block: isometry True, acts trivially on A_{T_Co} False" in out
    assert "generators of Gamma_Co on record: 0" in out
    assert PROBE.is_file()


def test_the_probe_decides_the_question_on_given_generators():
    """The probe's two verdicts are decided by the code, checked here without Sage."""
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    s_r, swap = ns["controls"]()
    assert ns["decide"]([]) [0] == "undecided"
    assert ns["decide"]([s_r])[0] == "inclusion-holds"
    verdict, detail = ns["decide"]([s_r, swap])
    assert verdict == "excluding" and detail and detail[0][0] == 1


def test_item_1e_the_discriminant_half_is_decided():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    _, swap = ns["controls"]()
    gram = ns["G_TCO"]
    h = [1] + [0] * 10
    positive_u = [0, 1, 1] + [0] * 8
    assert ns["is_isometry"](swap, gram)
    assert ns["mv"](swap, h) == h
    assert ns["mv"](swap, positive_u) == positive_u
    assert sum(x * y for x, y in zip(h, ns["mv"](gram, h))) == 2
    assert sum(x * y for x, y in zip(positive_u, ns["mv"](gram, positive_u))) == 4
    assert sum(x * y for x, y in zip(h, ns["mv"](gram, positive_u))) == 0
    assert ns["decide"]([swap]) == ("excluding", [(0, "moves a class of A_{T_Co}")])
    universal = block(STACK.read_text(encoding="utf-8"), "thm:gamma-co-is-the-stack-monodromy")
    assert r"\Gamma_\Co=\Orth^+(T_\Co)" in universal
    proof = PAGE.read_text(encoding="utf-8").split("#cor:coble-lifting-under-conjecture", 1)[1].split("#prop:cusp-correspondence-descends", 1)[0]
    assert "@thm:gamma-co-is-the-stack-monodromy" in proof
    assert r"$[e'/2]$ and $[f'/2]$" in proof


def _run_all() -> int:
    items = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    failures = 0
    for name, fn in items:
        try:
            fn()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
        else:
            print(f"ok   {name}")
    print(f"\n{len(items) - failures}/{len(items)} checks pass "
          f"(research#658 item 1e)")
    return failures


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
