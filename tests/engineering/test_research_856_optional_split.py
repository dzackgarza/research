from pathlib import Path

PAGE = (
    Path(__file__).resolve().parents[2]
    / "writing/lattice-theory/arithmetic/primitive-vector-stabilizer-generators.md"
)


def split_block() -> str:
    text = PAGE.read_text(encoding="utf-8")
    start = text.index("::: {.corollary #cor:isotropic-stabilizer-split")
    end = text.index("::: {.theorem #thm:isotropic-stabilizer-generators")
    return text[start:end]


def test_the_optional_split_uses_the_section_without_full_m_orthogonality_or_absolute_uniqueness():
    block = split_block()
    assert "f-s(k_0)" in block
    assert "(f',K_v)=0" in block or "(f',s(K_v))=0" in block
    assert "(f',M_v)=0" not in block
    assert "is unique" not in block
