#!/usr/bin/env python3
"""Finite arithmetic checks, not a realization of the marked family."""
from itertools import product

rows = []
for c_squared, e_degree in product([-1, -2, -3], [0, 1, 2]):
    # C^2 - E.C = 2*p_a(C)-2, hence 2*p_a(C)=C^2-E.C+2.
    arithmetic_genus = (c_squared - e_degree + 2) / 2
    rows.append((c_squared, e_degree, arithmetic_genus))
admissible = [row for row in rows if row[2] == 0]
assert admissible == [(-1, 1, 0.0), (-2, 0, 0.0)]
assert all(row[2] < 0 for row in rows if row[0] == -3)

# A countercheck on a (-2) graph alone: permuting its vertices preserves it
# and its boundary intersection vector (here shown as two zeros).
gram = [[-2, 0], [0, -2]]
boundary = [0, 0]
reordered_gram = [[gram[1][1], gram[1][0]], [gram[0][1], gram[0][0]]]
assert reordered_gram == gram
assert list(reversed(boundary)) == boundary

print("The only rows with p_a(C)=0 are (C^2,E.C)=(-1,1) and (-2,0).")
print("A transposition preserves the (-2) graph and its zero boundary degrees.")
print("No actual realization, null configuration, E-null status or Coble action is asserted.")
