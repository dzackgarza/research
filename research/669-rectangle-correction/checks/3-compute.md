# Recomputation for entry 3

Command: `python3 research/669-rectangle-correction/checks/3-compute.py`.

Output: `3-compute.txt`, exit status zero. It checks the actual A1 hypersurface
and its Jacobian substitution, the invariant-variable conductor substitution,
Riemann--Hurwitz's g(D)=0 for four simple elliptic branch points, and the
2n+2=10 parameter substitution. The non-Cartier and index assertions were then
read directly: (a,b) requires two local generators, (a)=2D, and the A1 surface
is Gorenstein. The index-two and index-one type assignments come from separate
numbered source statements, not from label arithmetic alone.

The first checker erroneously asserted ac-b^2=0 without substitution, and its
first Jacobian call used an unavailable SymPy helper. Those checker errors were
replaced by a direct Jacobian and no vacuous zero assertion. The substantive
outputs still execute the original mathematical checks; no proof input was
redefined to obtain a pass. No numerical census, sampled classification or
Lean engine is used.
