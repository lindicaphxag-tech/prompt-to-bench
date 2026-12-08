# Adaptive exact prism audit — research candidate

This branch isolates a candidate extension from upstream PR #3. AI assistance was used for implementation and validation; human technical review and maintainer review remain required.

Reproduce the exact-decision panels and analytic solid controls from this directory using Python 3.13 and NumPy 2.3.5, trimesh 4.11.1:
```sh
python verify.py
python -m unittest -v test_solid
```

The predicate uses a coordinate AABB rejection, outward-rounded interval half-plane signs, and exact homogeneous integer clipping in barycentric coordinates. The latter represents all binary64 inputs as dyadic rationals. Closed contacts count as intersections. Under ordinary correctly rounded IEEE 754 arithmetic with gradual underflow, the interval filters enclose exact operations; nonfinite intervals fall back to integers.

Solid clearance additionally assumes an embedded, closed, consistently oriented triangle surface with nonzero winding interpreted as occupied. It uses exact signed ray crossings and retries edge/vertex or coplanar rays. It does NOT certify mesh validity, general self-intersection handling, or physical print safety.

Local research experiments with an independent rational vertex-enumeration oracle returned 12,000/12,000 agreements in six synthetic panels. An earlier floating-point boundary transcription gave eight false-clear and 81 false-blocked cases over five rectangular panels (10,000 cases). These are stress-test counts, not real-world error rates. No full upstream scoring false pass is claimed. No upstream integration, CI success for this branch, external validation, acceptance, or authorship is claimed.

Prior art includes Shewchuk's adaptive exact predicates (1997), CGAL arithmetic filtering, and exact mesh CSG (DOI 10.1145/3744642). The contribution is a targeted design and empirical audit, not a claim of fundamental algorithmic novelty.
