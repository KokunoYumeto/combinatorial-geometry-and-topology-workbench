#!/usr/bin/env python3
"""Definition-based checks for flag morphisms. Python 3 standard library only.

No input files or network. Run: python -I -S <this-file>
AI-produced: GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not
separately exposed, 2 December 2026. No human check. CC0 1.0.
"""
from itertools import product
from collections import Counter
import json


def cycle_flags(n):
    flags = [(i, e) for i in range(n) for e in (0, 1)]
    zero = {(i, e): (i, 1-e) for i, e in flags}
    one = {(i, e): ((i-1) % n, 1) if e == 0 else ((i+1) % n, 0)
           for i, e in flags}
    return flags, (zero, one)


def walk_flag_map(steps, q):
    # Each step maps one closed source edge to one closed target edge.
    x = 0
    images = {}
    edge_images = []
    vertices = [0]
    for i, sign in enumerate(steps):
        edge = x if sign == 1 else (x-1) % q
        for endpoint in (0, 1):
            images[i, endpoint] = (edge, endpoint if sign == 1 else 1-endpoint)
        edge_images.append(edge)
        x = (x+sign) % q
        vertices.append(x)
    return images, edge_images, vertices


def commutes(phi, src, dst):
    return all(phi[src[x]] == dst[phi[x]] for x in src)


def sphere_flags(p):
    flags = [(i, e, f) for i in range(p) for e in (0, 1) for f in (0, 1)]
    zero = {(i, e, f): (i, 1-e, f) for i, e, f in flags}
    one = {(i, e, f): ((i-1) % p, 1, f) if e == 0 else ((i+1) % p, 0, f)
           for i, e, f in flags}
    two = {(i, e, f): (i, e, 1-f) for i, e, f in flags}
    return flags, (zero, one, two)


def orbits(flags, operators):
    unseen = set(flags)
    answer = []
    while unseen:
        start = min(unseen)
        reached = {start}
        todo = [start]
        for x in todo:
            for op in operators:
                y = op[x]
                if y not in reached:
                    reached.add(y)
                    todo.append(y)
        unseen -= reached
        answer.append(reached)
    return answer


def main():
    counts = Counter()
    for m in range(3, 11):
        src, sop = cycle_flags(m)
        for q in range(3, 7):
            dst, dop = cycle_flags(q)
            for steps in product((-1, 1), repeat=m):
                if sum(steps) % q:
                    continue
                phi, edge_images, vertices = walk_flag_map(steps, q)
                assert vertices[-1] == vertices[0]
                assert commutes(phi, sop[0], dop[0])
                # At each source vertex its two incident edges must map to
                # distinct target edge incidences for the map to be unfolded.
                unfolded = all(steps[i-1] == steps[i] for i in range(m))
                assert commutes(phi, sop[1], dop[1]) == unfolded
                counts['closed_edgewise_homeomorphic_circle_maps'] += 1
                counts['top_equivariant_circle_maps'] += unfolded
                if set(edge_images) == set(range(q)):
                    counts['surjective_circle_maps'] += 1
                    counts['surjective_folded_circle_maps'] += not unfolded

    steps = (1, 1, 1, -1, -1, -1)
    phi, edges, vertices = walk_flag_map(steps, 3)
    src, sop = cycle_flags(6)
    dst, dop = cycle_flags(3)
    assert vertices == [0, 1, 2, 0, 2, 1, 0]
    assert Counter(edges) == {0: 2, 1: 2, 2: 2}
    assert commutes(phi, sop[0], dop[0])
    assert not commutes(phi, sop[1], dop[1])
    fold_witness = next(x for x in src if phi[sop[1][x]] != dop[1][phi[x]])

    examples = []
    for p in range(3, 25):
        src, sop = sphere_flags(p)
        assert all(op[op[x]] == x and op[x] != x for op in sop for x in src)
        assert all(sop[0][sop[2][x]] == sop[2][sop[0][x]] for x in src)
        assert len(orbits(src, sop)) == 1
        source_faces = orbits(src, sop[:2])
        assert sorted(map(len, source_faces)) == [2*p, 2*p]
        for q in range(3, p+1):
            dst, dop = sphere_flags(q)
            reduction = {(i, e, f): (i % q, e, f) for i, e, f in src}
            equivariant = all(commutes(reduction, sop[j], dop[j]) for j in range(3))
            assert equivariant == (p % q == 0)
            counts['doubled_polygon_reduction_tests'] += 1
            if not equivariant:
                counts['nondivisibility_negative_controls'] += 1
                continue
            face_bijective = all(len({reduction[x] for x in face}) == len(face)
                                 for face in source_faces)
            assert face_bijective == (p == q)
            assert all(len({reduction[x] for x in face}) == 2*q for face in source_faces)
            counts['equivariant_polygon_maps'] += 1
            counts['nonrealizable_equivariant_polygon_maps'] += p != q
            if (p, q) in ((3, 3), (6, 3), (12, 3), (12, 6)):
                examples.append({'source_polygon': p, 'target_polygon': q,
                                 'boundary_degree': p//q,
                                 'all_generators_commute': True,
                                 'top_cell_flag_bijection': face_bijective,
                                 'source_cell_flags': 2*p,
                                 'target_cell_flags': 2*q})

    assert counts['surjective_folded_circle_maps'] > 0
    assert counts['nonrealizable_equivariant_polygon_maps'] > 0
    print(json.dumps({'checks': dict(sorted(counts.items())),
                      'fold_counterexample': {'vertex_images': vertices,
                          'target_open_edge_sheet_counts': [2, 2, 2],
                          'source_flag': fold_witness,
                          'map_after_top_change': phi[sop1_cycle(fold_witness, 6)],
                          'top_change_after_map': cycle_flags(3)[1][1][phi[fold_witness]],
                          'false_claim_rejected': 'Every admissible filtered map is top-equivariant'},
                      'polygon_examples': examples,
                      'positive_controls': ['Identity doubled-polygon maps',
                                            'Unfolded closed circle walks'],
                      'negative_controls': ['Surjective circle fold',
                          'Equivariant six-gon to triangle map has degree two on a face boundary',
                          'Nondividing polygon reductions fail equivariance'],
                      'scope': 'Finite permutations and incidences only; disk extension and isotopy classification are proved separately.'},
                     indent=2, sort_keys=True))


def sop1_cycle(x, n):
    i, e = x
    return ((i-1) % n, 1) if e == 0 else ((i+1) % n, 0)


if __name__ == '__main__':
    main()
