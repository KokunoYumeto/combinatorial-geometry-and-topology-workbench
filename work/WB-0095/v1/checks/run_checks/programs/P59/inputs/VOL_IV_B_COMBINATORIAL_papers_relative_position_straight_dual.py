#!/usr/bin/env python3
# Adapted from the earlier POLISH_TOPOLOGY_PERIODS deliverable, programs/relative_position_straight_dual.py
# Original SHA-256: 63b0b29fa86f69bbb9dda7fac030cd29fdc53a84439ce1c40c55e4d12178e72e
# Adaptation: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026.
# Mathematical algorithm retained; local imports and invocation names made explicit.
# This is an attributed replay/adaptation of prior code, not a new independent checker.
"""Exact projective dual-arrangement audit, independent of extension enumeration.

Run: python3 VOL_IV_B_COMBINATORIAL_papers_relative_position_straight_dual.py
The six old coefficient vectors are the input. All arithmetic is integral.
No source enumeration code or stored source output is imported.
"""
from collections import Counter
from itertools import combinations
from math import gcd
from functools import reduce
import json


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def primitive(v):
    d = reduce(gcd, (abs(x) for x in v))
    assert d
    w = tuple(x//d for x in v)
    return w if next(x for x in w if x) > 0 else tuple(-x for x in w)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def audit():
    old = tuple(map(primitive, [(1,0,1), (2,0,1), (0,1,1),
                               (0,3,1), (1,1,1), (4,4,1)]))
    assert all(dot(cross(a,b),c) for a,b,c in combinations(old,3))
    dual = sorted({primitive(cross(a,b)) for a,b in combinations(old,2)})
    assert len(dual) == 15
    vertices = sorted({primitive(cross(a,b)) for a,b in combinations(dual,2)})
    incidences = {v: tuple(i for i,w in enumerate(dual) if dot(v,w)==0)
                  for v in vertices}
    n_on_line = [sum(i in ids for ids in incidences.values())
                 for i in range(len(dual))]
    v_count = len(vertices)
    e_count = sum(n_on_line)
    f_count = 1-v_count+e_count
    assert set(old) <= set(vertices)
    ordinary_vertex_counts = Counter(len(ids) for v,ids in incidences.items()
                                     if v not in old)
    counts = {0:f_count, 1:e_count, **dict(sorted(ordinary_vertex_counts.items()))}
    # A straight generic position has a dual face; a one-zero position is
    # an open dual edge. Dual vertices equal to old lines are excluded.
    weighted_zeros = sum(k*n for k,n in counts.items())
    result = {
        'method':'exact primitive-integer intersections of the 15 dual lines',
        'dual_vertices':v_count, 'dual_edges':e_count, 'dual_faces':f_count,
        'ordinary_counts_by_zeros':counts,
        'ordinary_straight_positions':sum(counts.values()),
        'sum_zeros_over_ordinary_straight_positions':weighted_zeros,
        'dual_vertices_on_each_dual_line':n_on_line,
        'dual_vertex_multiplicities':dict(sorted(Counter(map(len,incidences.values())).items())),
        'dual_lines':dual,
        'ordinary_multiple_vertices':[{'point':v,'zeros':len(ids)}
                                      for v,ids in incidences.items() if v not in old],
    }
    assert (v_count,e_count,f_count,sum(counts.values())) == (49,117,69,229)
    assert weighted_zeros == 204
    result['status']='PASS'
    return result


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2, sort_keys=True))
