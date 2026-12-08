# Symmetry-closed clearance verification: proposition and proof

Date: 2026-12-08. AI-assisted research note; human mathematical and maintainer review required.

## Scope and contribution boundary

The signed-permutation implementation of quarter-turn rotations is a numerical correctness repair, not a new group-theoretic or exact-arithmetic algorithm. The research contribution investigated here is the benchmark-level failure mode: a finite best-of-eight orientation search can convert a geometrically closed contact into a false-clear result when a trigonometric approximation is used for an exact right-angle transformation. The accompanying contribution is a reproducible metamorphic audit that drives the real scorer through contact, strict-gap and penetration witnesses.

## Definitions

Let
[
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
S=\begin{pmatrix}-1&0\\0&1\end{pmatrix}.
]
Let (G=\{R^k,R^kS:k\in\{0,1,2,3\}\}), the eight signed-permutation matrices of the square's dihedral symmetry group (D_4). For a point (p\in\mathbb R^2) and a frame centre (c\in\mathbb R^2), write (T_g(p;c)=g(p-c)).

Let (F(M,P)) be any deterministic score computed from a fixed mesh (M) and a transformed footprint (P), including a closed-prism intersection check. Define the orientation-search score
[
\Phi(M,P;c)=\max_{g\in G} F(M,T_g(P;c)).
]

## Proposition 1 — representation invariance of the finite symmetry search

For any (h\in G), let (P'=hP) and (c'=hc). Then
[
\Phi(M,P';c')=\Phi(M,P;c).
]

**Proof.** For every (g\in G),
[
T_g(p';c')=g(hp-hc)=(gh)(p-c)=T_{gh}(p;c).
]
Since (G) is a group, right multiplication by (h) is a bijection of (G). Thus the multiset of transformed footprints searched on the left is exactly the multiset searched on the right. Taking the maximum of the same deterministic scores proves the identity. (square)

The same argument applies to a minimum or any permutation-invariant aggregation over the complete finite transform set. It does not automatically apply if the implementation prunes orientations, uses non-equivariant secondary checks, or changes tie-breaking outputs that are themselves graded.

## Proposition 2 — exactness of the linear quarter-turn/mirror operation

Every (g\in G) has exactly one nonzero entry in each row and column, and every nonzero entry is (+1) or (-1). For finite binary floating-point coordinates, evaluating (gp) by swaps and sign changes performs no rounded multiplication or addition of distinct coordinates; it is exact for the represented input values (including signed zero equivalence). A sine/cosine approximation to (R^k), by contrast, generally introduces a nonzero residual in coordinates that are mathematically zero. If a downstream predicate classifies closed contact, an arbitrarily small residual can change the represented relation from contact to strict separation.

**Qualification.** Subtracting the frame centre (p-c) may itself round. This proposition certifies only the signed-permutation linear part after centering; it does not certify arbitrary coordinate normalization, mesh loading, STL tessellation, or physical manufacturing.

## Constructed witness and audit

The test fixture uses a rational tetrahedron with a face on (x+y+z=0), plus a closed unit prism in the positive octant. The origin is in the relative interior of the tetrahedron face. A downward (1/64) z-translation gives a strict gap; an upward (1/64) translation has a strictly interior common point. Symmetric anchor solids keep the scorer's normalization frame fixed. Seven alternative footprint orientations are blocked so that the full eight-orientation scorer cannot evade the target orientation.

The actual `checks.evaluate()` entry point was run on 96 correlated constructed cases:
- contact: 14 false clears in 32 baseline cases; 0 in the exact-transform candidate;
- strict gap: 0/32 baseline errors; 0/32 candidate errors;
- penetration: 0/32 baseline errors; 0/32 candidate errors.

The remote GitHub Actions run is [48022195213](https://github.com/lindicaphxag-tech/prompt-to-bench/actions/runs/48022195213), successful. It emitted the counts above and uploaded the JSON artifact. These are metamorphic controls derived from a small number of exact witnesses, not 96 independent CAD models, model rollouts, historical benchmark score changes, or real-world error rates.

## What remains unproved

1. No general guarantee is claimed for arbitrary-angle rotations, arbitrary floating translations, imported meshes with invalid topology, or STL discretization error.
2. The synthetic audit does not establish the prevalence of the defect in naturally generated designs.
3. It does not establish a change in historical task/model scores.
4. It does not establish physical fit, optical performance, or clinical suitability.
5. The exact transformation and the group action are standard mathematics; novelty must be judged on the concrete benchmark failure, reproducible witnesses, task design and its measured effect, not on claiming a new (D_4) algorithm.

## Reproduction

From repository root:
```sh
python research/scorer_invariance/audit.py
```
