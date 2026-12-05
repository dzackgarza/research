#!/usr/bin/env python3
"""Guard the AEGS rectangle cases used by the cusp-245 geometry.

The independent mathematical oracle is AEGS25, Figure 4 and Proposition 4.8:
Figure 4 draws 245 with a single border, and Proposition 4.8 states that the
single-rectangle involution preserves every component and has four fixed
points on every elliptic double curve. This is a text regression, not a
substitute for that source proof. It examines the three implicated blocks.
"""

from pathlib import Path

REPORT = (
    Path(__file__).resolve().parents[2]
    / "writing/coble/heegner-report/coble-heegner-research-report.md"
)


def block(text: str, label: str) -> str:
    """Return one fenced statement and its proof, ending at the next statement."""
    start = text.index(label)
    ends = [
        position
        for marker in ("\n::: {.proposition", "\n::: {.problem", "\n::: {.theorem")
        if (position := text.find(marker, start + len(label))) >= 0
    ]
    return text[start : min(ends) if ends else len(text)]


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    images = block(text, "#prop:possible-cusp-images")
    normalization = block(text, "#prop:cusp2-typeii-normalization")
    end_model = block(text, "#prop:cusp2-245-typeii-model")
    errors: list[str] = []

    if "one of the double-rectangle cusps $12,\\ 13,\\ 14,\\ 15,\\ 245$" in images:
        errors.append("possible-cusp-images still excludes 245 as a double rectangle")
    if "one of $34,\\ 35,\\ 45,\\ 55,\\ 245$" not in images:
        errors.append("possible-cusp-images lacks the necessary five-candidate set")
    if "Because $245$ is a single rectangle" not in normalization:
        errors.append("the quotient proposition lacks the primary-source premise")
    if "preserves every component" not in normalization:
        errors.append("the quotient proposition lacks component preservation")
    if "D\\cong\\mathbb P^1" not in normalization:
        errors.append("the quotient proposition lacks the rational conductor")
    if "K_{W_i}+D_i$ has local Cartier index exactly $2$" not in normalization:
        errors.append("the normalized local log-Cartier index is missing")
    if "${}_2\\widetilde B_8$" not in normalization or "\\widetilde D_{10}''" not in normalization:
        errors.append("the retained stable-component types are missing")
    if "double-rectangle case" in end_model:
        errors.append("the end model still applies the wrong rectangle case")
    if "E^2=K_V^2=0" in end_model or "b_2(V)=\\rho(V)=10" in end_model:
        errors.append("the end model reintroduces the discarded normal-degree inference")
    if "$2(K_Z+D_Z)\\sim0$ and $K_Z+D_Z\\not\\sim0$" not in normalization:
        errors.append("the retained normalized log order is missing")
    if "Theorem 5.9] recovers the Enriques Baily--Borel modulus from the stable pair itself" not in normalization:
        errors.append("Theorem 5.9's modulus recovery is missing")
    if "{.proof}:::" in text:
        errors.append("a statement-block splice is malformed")

    if errors:
        raise SystemExit("RED: " + "\nRED: ".join(errors))
    print("GREEN: 245 is single-rectangled in all three affected statements.")
    print("GREEN: the candidate set is {34, 35, 45, 55, 245}.")
    print("GREEN: the local quotient uses preserved components and a rational conductor.")
    print("Source oracle: AEGS25 Figure 4 and Proposition 4.8 (inspected separately).")


if __name__ == "__main__":
    main()
