# Exact convex-ring validation: candidate audit, 2026-12-08

AI-assisted implementation and experiments; human review required. Candidate source commit 052d49b8c2f2bb34c919dd16749617f74d15316c. Parent 84fecbe477fa129bdeb4352b9655c3203bfa3b8d. The prior validation checks every polygon vertex against every oriented edge. New validation constructs exact monotone chains of the integer-scaled dyadic coordinates, retaining collinear hull boundary vertices. It rejects interior points, all-collinear rings and any ring whose cyclic order does not equal the hull or its reversal. Convex boundary order is necessary and sufficient for the accepted polygon contract. Sorting uses O(m log m) comparisons and chain construction O(m) orientation tests (not a bit-complexity bound). All-separated batches return without interval operations. The narrow-phase predicate itself is unchanged.

Reproduce:
```sh
PYTHONPATH=bench python research/exact_hull_audit/test_hull_audit.py -v
```

Local CPU tests: 2880 permutations of four six-point sets plus 3000 randomly ordered sets, equal to the prior validator including returned ring orientation; 8000 triangle decisions, equal to the prior filter and exact integer fallback; empty and separated batches checked. Total local 38 unittest methods passed (34 previous tests plus four new). The prior exact fallback is not an independent mathematical oracle.

Seven-repeat median validation speed ratios on regular polygon vertex counts 4/32/128/512/1024: 1.20/4.28/13.26/56.74/119.78. Fifteen-repeat rotated-order timings for five reference footprint calls on rendered 1248-face microfluidic holder: old float 28.919 ms, previous exact 56.905 ms, candidate 43.829 ms. All three correctly accept all five footprints. Local Python 3.13.5, NumPy 2.3.5, Shapely 2.1.2, trimesh 4.11.1. Not a full scorer speedup or historical verdict replay. No CI or upstream acceptance or co-authorship claimed for this candidate. Monotone chain is established prior art, not a novel fundamental convex hull algorithm.
