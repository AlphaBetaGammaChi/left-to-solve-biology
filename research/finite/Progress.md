# Computational notes by AlphaBetaGammaChi with Codex

These are partial results and replications, with no priority claim. Run from this directory using Python 3.9+ with assertions enabled.

## Tanglegrams
Run python3 verify16.py. Both trees are perfect binary trees, leaves matched by equal labels. The initial left order is 0 through 15 and the right order is p in the script. Of the 15 left flips, fixing the root loses nothing by simultaneous reflection. Gray code visits the other 14 bits, toggling pairs at their unique lowest common ancestor. Right flips affect disjoint pair sets, so their costs minimize independently. Partial sums can only increase. The minimum is 48 for this witness, not a proof of global optimality. This independently reproduces the score already reported in https://github.com/lefttosolve-bio/left-to-solve-biology/pull/16 and others. See also PR 129 for a separate upper-bound claim. Compile optimize.c with cc -O3 for the signed pair matrix search. Random streams depend on libc. The verifier is deterministic.

## AND-networks
Compile alternating.cpp with c++ -O3 and run. The search covers loopless rules with one common signed offset pattern or two alternating patterns on a cyclic index set. If every row has a positive literal, zero is fixed. Otherwise rotate a row without positive literals to position zero. Thus one pattern is purely negative (possibly empty). Two patterns require even size. For an arc to be active all other inputs must be satisfied. The depth-first search accumulates these constraints along simple cycles, rejecting inconsistent assignments. Rotating a vertex to 0 or 1 suffices by symmetry. A cycle through 0 is covered by the first root. All survivors were tested for a fixed point. Counts include duplicates under symmetry. Run python3 crosscheck.py alongside and_search.py for a separate signed reachability check at n=6. This excludes only the specified families.

## Other finite tests
python3 finite.py gives exact small tanglegram maxima for n=4,5,6 by shape and matching enumeration, plus heuristic larger examples. For ice the transfer matrix counts two outgoing edges per A vertex, two incoming at each B vertex, on periodic 2 by 2 by L diamond cells. Its power trace gives finite counts only. No infinite-volume entropy bound follows here.
