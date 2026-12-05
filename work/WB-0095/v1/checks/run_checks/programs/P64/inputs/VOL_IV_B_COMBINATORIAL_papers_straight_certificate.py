#!/usr/bin/env python3
"""Exact certificate for the fixed six-line realization and polygon obstruction.

All inputs are literal below. Python 3 standard library only; no source archive,
network, installed algebra system, or working-directory dependency. Writes JSON
and a TeX table to the requested output directory (default: current directory).
The cross-product method is a fresh implementation of the earlier manuscript's
finite enumeration, not an independent proof of a different theorem. The general
surface and polygon arguments are in the manuscript, not inferred from counts.
"""
from collections import Counter
from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys

PREFIX = "VOL_IV_B_COMBINATORIAL_papers_"
A = ((1, 0, 1), (2, 0, 1), (0, 1, 1), (0, 3, 1), (1, 1, 1), (4, 4, 1))
WORD = (1, 2, -3, -4, -6, -5, -1, -2, 3, 4, 6, 5)


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def normalize(v):
    assert any(v)
    d = reduce(gcd, (abs(x) for x in v))
    if next(x for x in v if x) < 0:
        d = -d
    return tuple(x//d for x in v)


def sign(x):
    return (x > 0) - (x < 0)


def pair_sign(i, j):
    pos = {v: k for k, v in enumerate(WORD)}
    start, end = pos[i], pos[-i]
    inside = lambda x: 0 < (pos[x]-start) % len(WORD) < (end-start) % len(WORD)
    if inside(j) == inside(-j):
        return 0
    return 1 if inside(j) else -1


def chi(i, j, k):
    rows = tuple((1, t, t*t) for t in (i-1, j-1, k-1))
    return sign(dot(rows[0], cross(rows[1], rows[2])))


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    pair_rows = [(i+1, j+1, normalize(cross(A[i], A[j]))) for i, j in combinations(range(6), 2)]
    walls = [row[2] for row in pair_rows]
    assert len(set(walls)) == 15
    vertices = sorted({normalize(cross(u, v)) for u, v in combinations(walls, 2)})
    incidence = {p: [f"{i}{j}" for i, j, v in pair_rows if dot(p, v) == 0] for p in vertices}
    multiplicities = Counter(map(len, incidence.values()))
    assert multiplicities == {2: 42, 3: 1, 5: 6}, multiplicities
    assert sum(m*(m-1)//2 for m in map(len, incidence.values())) == 105
    centers = {normalize(a) for a in A}
    assert {p for p in vertices if len(incidence[p]) == 5} == centers
    assert [p for p in vertices if len(incidence[p]) == 3] == [(0, 0, 1)]
    V, E = len(vertices), sum(map(len, incidence.values()))
    F = 1 - V + E
    ordinary = [F, E, sum(len(incidence[p]) == 2 for p in vertices), sum(len(incidence[p]) == 3 for p in vertices)]
    assert ordinary == [69, 117, 42, 1]
    candidates = []
    tests = []
    for u, v in zip(WORD, WORD[1:] + WORD[:1]):
        i, j = abs(u), abs(v)
        triples = [tuple((chi(i, j, k)*pair_sign(i, j), sign(u)*pair_sign(i, k), sign(v)*pair_sign(j, k))) for k in range(1, 7) if k not in (i, j)]
        passed = all(len(set(t)-{0}) <= 1 for t in triples)
        tests.append({"arc": [u, v], "sign_triples": triples, "passes": passed})
        if passed:
            candidates.append([u, v])
    assert candidates == [[2, -3], [-1, -2], [3, 4]], candidates
    gp = [chi(5, 1, 3)*pair_sign(5, 6), -chi(5, 1, 6)*pair_sign(5, 3), pair_sign(5, 1)*chi(5, 3, 6)]
    assert gp == [-1, -1, -1]
    record = {"input_vectors": A, "wall_normals": pair_rows, "vertices": [{"point": p, "walls": incidence[p], "multiplicity": len(incidence[p])} for p in vertices], "multiplicities": dict(sorted(multiplicities.items())), "dual_f_vector": [V, E, F], "ordinary_contact_counts": ordinary, "strict_transform_f_vector": [V-6+30, E+30, F], "blowup_dual_f_vector": [2*E, 4*E, sum(ordinary)], "checks": {"wall_pairs_covered": 105, "Euler_characteristic": (V-6+30)-(E+30)+F, "three_contact_line": [0, 0, 1], "false_single_resolution": "two retained collinear contact points force the third"}, "polygon_obstruction": {"word": WORD, "triangle_tests": tests, "negative_GP_terms": gp}}
    (out/(PREFIX+"straight_certificate.json")).write_text(json.dumps(record, indent=2)+"\n")
    doubles = [p for p in vertices if len(incidence[p]) == 2]
    rows = []
    for start in range(0, len(doubles), 3):
        rows.append(" & ".join("$["+":".join(map(str,p))+"]$" for p in doubles[start:start+3])+r" \\")
    tex = "\\begin{tabular}{rrr}\n\\toprule\n"+"\n".join(rows)+"\n\\bottomrule\n\\end{tabular}\n"
    (out/(PREFIX+"straight_double_vertices.tex")).write_text(tex)
    print(json.dumps({"dual": [V, E, F], "ordinary": ordinary, "pair_coverage": 105, "polygon_candidates": len(candidates), "negative_GP_terms": gp, "status": "pass"}, sort_keys=True))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd())
