# Exact symbolic checks

Ran coble_650-fixed-pencil-first.py and coble_650-fixed-pencil-charts.py after final edits. Exits were 0
and both transcript diffs were empty (`first=0 charts=0 first_same=0 charts_same=0`). The first returns
one singularity of F, none for G, and only p for FG+H. The second returns nine distinct singular points
at t=0, one point at t=1,2,1/2, and Bézout-compatible intersection structure. It was necessary to correct
the original harness loop `for (X0,X1,Y0,Y1)`, which unpacked two nested coordinate pairs as scalars and
failed before computing. The fixed harness offsets only that loop; the outputs are recorded at
computations/reports/coble_650-fixed-pencil-first-run.txt and ...charts-run.txt. This symbolically checks
the marked family data, not the pending other normalized graph fibres.
