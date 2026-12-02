# Reproduction of the defect at the starting revision

Starting revision: `7852c8a64cc4ad1b0e47f932e1ef6fc33c1a6122`.

The old clause asserted
`p^*(Omega^1_S tensor K_S) = Omega^1_X` for `p:X -> S`.

The bundles have ranks two and one respectively, so taking determinants would give
`p^*(3K_S) = K_X = O_X`.
The left side has self-intersection

`deg(p) * (3K_S)^2 = 2 * 9 * (-1) = -18`,

whereas the trivial line bundle has self-intersection `0`. Therefore the claimed vector-bundle isomorphism cannot exist. This independently reproduces the red evidence already recorded in issue #820 before the repair.

The replacement at `2ad0b1144870ca465be4a1dbc621163813dd4c56` uses no pullback isomorphism. Its logarithmic sequence supplies the exact dimensions and the germ construction independently of the false premise.
