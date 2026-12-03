"""Finite verification of the Type II interval statements in global-dlt-resolution.md."""
for n in range(1, 10):
    reversal = lambda i: n - i
    swapped_adjacent = any(
        reversal(i) != i and abs(reversal(i) - i) == 1 for i in range(n + 1)
    )
    fixed_vertices = [i for i in range(n + 1) if reversal(i) == i]
    # Edge j joins vertices j and j+1; reversal sends it to edge n-j-1.
    fixed_edges = [j for j in range(n) if n - j - 1 == j]
    assert swapped_adjacent == (n % 2 == 1)
    if swapped_adjacent:
        assert not fixed_vertices
        assert fixed_edges == [(n - 1) // 2]
    print(
        f"n={n}  swapped-adjacent={str(swapped_adjacent):5} "
        f" fixed-vertices={fixed_vertices}  fixed-edges={fixed_edges}"
    )
print("all finite interval assertions passed")
