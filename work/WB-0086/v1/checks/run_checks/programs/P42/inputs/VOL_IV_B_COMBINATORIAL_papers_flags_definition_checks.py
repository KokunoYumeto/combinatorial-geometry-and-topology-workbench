#!/usr/bin/env python3
"""Independent finite checks from cell incidences; standard library only.

This verifies explicit examples, not the general topological proofs. It was
written without opening the candidate manuscript or the author's checker.
"""

import argparse
import hashlib
import itertools
import json
from collections import deque
from pathlib import Path


def cycle(size):
    vertices = tuple(range(size))
    edges = tuple((i, (i + 1) % size) for i in vertices)
    flags = tuple((e, v) for e, ends in enumerate(edges) for v in ends)
    incident = {v: tuple(e for e, ends in enumerate(edges) if v in ends)
                for v in vertices}
    changes = []
    changes.append({(e, v): (e, next(w for w in edges[e] if w != v))
                    for e, v in flags})
    changes.append({(e, v): (next(k for k in incident[v] if k != e), v)
                    for e, v in flags})
    return vertices, edges, flags, changes


def commute(mapping, source, target):
    return [all(mapping[change[a]] == target[i][mapping[a]] for a in mapping)
            for i, change in enumerate(source)]


def cycle_map(images, target_size):
    _, edges, flags, src_changes = cycle(len(images))
    _, target_edges, _, tgt_changes = cycle(target_size)
    target_lookup = {frozenset(ends): i for i, ends in enumerate(target_edges)}
    edge_image = {}
    for e, (u, v) in enumerate(edges):
        endpoints = frozenset((images[u], images[v]))
        if endpoints not in target_lookup:
            raise ValueError("An edge does not map homeomorphically to an edge")
        edge_image[e] = target_lookup[endpoints]
    mapping = {(e, v): (edge_image[e], images[v]) for e, v in flags}
    # Geometric local test: the two source edge germs at a vertex must have
    # different target edge germs. This is obtained from incidence lists.
    germs_distinct = all(len({edge_image[e] for e, ends in enumerate(edges)
                             if v in ends}) == 2 for v in range(len(images)))
    return {
        "equivariant_generators": commute(mapping, src_changes, tgt_changes),
        "distinct_incident_edge_images": germs_distinct,
        "surjective_on_vertices": set(images) == set(range(target_size)),
        "surjective_on_edges": set(edge_image.values()) == set(range(target_size)),
    }


def sphere_polygons(size):
    _, edges, edge_flags, _ = cycle(size)
    faces = ("north", "south")
    flags = tuple((face, e, v) for face in faces for e, v in edge_flags)
    incident = {v: tuple(e for e, ends in enumerate(edges) if v in ends)
                for v in range(size)}
    r0 = {(f, e, v): (f, e, next(w for w in edges[e] if w != v))
          for f, e, v in flags}
    r1 = {(f, e, v): (f, next(k for k in incident[v] if k != e), v)
          for f, e, v in flags}
    r2 = {(f, e, v): (next(g for g in faces if g != f), e, v)
          for f, e, v in flags}
    return flags, (r0, r1, r2)


def orbits(points, changes):
    remaining = set(points)
    answer = []
    while remaining:
        seed = min(remaining, key=repr)
        found = {seed}
        todo = [seed]
        while todo:
            a = todo.pop()
            for change in changes:
                b = change[a]
                if b not in found:
                    found.add(b)
                    todo.append(b)
        remaining.difference_update(found)
        answer.append(found)
    return answer


def equivariant_maps(points, changes, target_points, target_changes):
    """Exhaustive propagation from the image of one flag; no formula presumed."""
    assert len(orbits(points, changes)) == 1
    for target_seed in target_points:
        mapping = {points[0]: target_seed}
        queue = deque([points[0]])
        consistent = True
        while queue and consistent:
            a = queue.popleft()
            for src, dst in zip(changes, target_changes):
                b, image = src[a], dst[mapping[a]]
                if b in mapping:
                    if mapping[b] != image:
                        consistent = False
                        break
                else:
                    mapping[b] = image
                    queue.append(b)
        if consistent:
            assert len(mapping) == len(points)
            assert all(commute(mapping, changes, target_changes))
            yield mapping


def polygon_check(p, q):
    points, changes = sphere_polygons(p)
    target, target_changes = sphere_polygons(q)
    face_orbits = orbits(points, changes[:2])
    target_orbits = orbits(target, target_changes[:2])
    count = 0
    bijective = 0
    for mapping in equivariant_maps(points, changes, target, target_changes):
        count += 1
        all_bijective = True
        for orbit in face_orbits:
            image = {mapping[a] for a in orbit}
            assert image in target_orbits
            all_bijective &= len(image) == len(orbit)
        bijective += int(all_bijective)
    return {"source_polygon": p, "target_polygon": q,
            "equivariant_maps": count, "face_bijective_maps": bijective}


def actual_chamber_faces(points, changes):
    """Build faces by coordinate support and omitted-generator orbits."""
    dimension = len(changes) - 1
    faces = []
    for size in range(1, dimension + 2):
        for support in itertools.combinations(range(dimension + 1), size):
            omitted = [changes[k] for k in range(dimension + 1) if k not in support]
            for orbit in orbits(points, omitted):
                faces.append((support, frozenset(orbit)))
    return faces


def run(config):
    assert config["minimum_cycle"] >= 3
    circle_cases = 0
    circle_equivariant = 0
    for m in range(config["minimum_cycle"], config["maximum_source_cycle"] + 1):
        for q in range(config["minimum_cycle"], config["maximum_target_cycle"] + 1):
            for start in range(q):
                for steps in itertools.product((-1, 1), repeat=m):
                    walk = [start]
                    for step in steps:
                        walk.append((walk[-1] + step) % q)
                    if walk[-1] != start:
                        continue
                    result = cycle_map(walk[:-1], q)
                    assert result["equivariant_generators"][0]
                    assert result["equivariant_generators"][1] == result["distinct_incident_edge_images"]
                    if all(result["equivariant_generators"]):
                        assert result["surjective_on_vertices"] and result["surjective_on_edges"]
                        circle_equivariant += 1
                    circle_cases += 1
    cover = cycle_map(config["true_circle_cover"], 3)
    fold = cycle_map(config["false_circle_fold"], 3)
    assert all(cover["equivariant_generators"])
    assert fold["surjective_on_vertices"] and fold["surjective_on_edges"]
    assert fold["equivariant_generators"] == [True, False]
    polygons = [polygon_check(p, q)
                for p in range(3, config["maximum_source_polygon"] + 1)
                for q in range(3, config["maximum_target_polygon"] + 1)]
    true_polygon = polygon_check(3, 3)
    false_polygon = polygon_check(6, 3)
    assert true_polygon["equivariant_maps"] > 0
    assert true_polygon["equivariant_maps"] == true_polygon["face_bijective_maps"]
    assert false_polygon["equivariant_maps"] > 0
    assert false_polygon["face_bijective_maps"] == 0
    # Two chamber intervals with both endpoint-colour pairings interchanging
    # the chambers. Distinct actual edges have the same two vertex identities.
    swap = {0: 1, 1: 0}
    actual = actual_chamber_faces((0, 1), (swap, swap))
    vertices = [face for face in actual if len(face[0]) == 1]
    edges = [face for face in actual if len(face[0]) == 2]
    vertex_sets = set()
    degrees = {vertex: 0 for vertex in vertices}
    for edge in edges:
        endpoints = frozenset(v for v in vertices if edge[1].issubset(v[1]))
        assert len(endpoints) == 2
        vertex_sets.add(endpoints)
        for vertex in endpoints:
            degrees[vertex] += 1
    assert len(vertices) == 2 and len(edges) == 2 and set(degrees.values()) == {2}
    assert len(vertex_sets) == 1
    return {
        "status": "all checks passed, including expected false controls",
        "scope": "finite incidence examples; no claim to verify the topological theorems",
        "circle_closed_walks_examined": circle_cases,
        "circle_equivariant_maps": circle_equivariant,
        "true_circle_cover": cover,
        "false_circle_fold": fold,
        "polygon_cases": polygons,
        "true_polygon_control": true_polygon,
        "false_polygon_control": false_polygon,
        "actual_face_control": {"actual_vertices": len(vertices), "actual_edges": len(edges),
                                "edges_after_wrong_vertex_set_collapse": len(vertex_sets)},
        "deliberately_false_assertions_rejected": [
            "Every edgewise admissible circle map commutes with the top switch",
            "Every equivariant two-polygon sphere map is bijective on face flags",
            "Replacing actual faces by vertex sets preserves the chamber complex",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    raw = args.input.read_bytes()
    result = run(json.loads(raw))
    result["input_sha256"] = hashlib.sha256(raw).hexdigest()
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: result[key] for key in (
        "status", "circle_closed_walks_examined", "circle_equivariant_maps")}, sort_keys=True))


if __name__ == "__main__":
    main()
