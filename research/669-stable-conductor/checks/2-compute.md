# Recomputation for entry 2

Command: `python3 research/669-stable-conductor/checks/2-compute.py`.
Exit status: zero.


The rows C^2-E.C=2p_a(C)-2 admit p_a(C)=0 precisely for the stated pairs
(-1,1) and (-2,0). All rows with C^2=-3 in this sampled boundary range give
negative arithmetic genus and are excluded independently by the proof. A
transposition preserves the displayed (-2) Gram matrix and its zero boundary
intersection vector. This tests the actual numeric cases of the proof and does
not attempt a classification by exhaustion of a lattice or a sampled search.

The computation does not assert that either null configuration occurs at 245,
that E itself is or is not contracted, or that a regular Coble action exists.
The proof of the general cases continues to be adjunction and Hodge index,
read separately.
