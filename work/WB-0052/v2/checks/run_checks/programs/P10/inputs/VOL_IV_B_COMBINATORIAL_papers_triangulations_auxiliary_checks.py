"""Exact checks and a finite distance certificate for the auxiliary examples.

Original code: GPT-6 Astra Pro, 2026-12-02; separate reasoning setting not exposed.
Written from the displayed matrices, without reading the earlier A234 program.
"""

from collections import Counter, deque
from itertools import combinations, product
from pathlib import Path
import json


def psl13_certificate():
    p = 13

    def canonical(g):
        g = tuple(v % p for v in g)
        return min(g, tuple(-v % p for v in g))

    def multiply(g, h):
        a, b, c, d = g
        e, f, k, l = h
        return canonical((a*e+b*k, a*f+b*l, c*e+d*k, c*f+d*l))

    def inverse(g):
        a, b, c, d = g
        return canonical((d, -b, -c, a))

    identity = canonical((1, 0, 0, 1))
    x = canonical((0, 1, 12, 0))
    y = canonical((1, 4, 9, 11))
    z = inverse(multiply(x, y))
    a = canonical((1, 2, 12, 12))
    group = {canonical(g) for g in product(range(p), repeat=4) if (g[0]*g[3]-g[1]*g[2]) % p == 1}
    assert len(group) == 1092

    generated = {identity}
    pending = deque([identity])
    while pending:
        g = pending.popleft()
        for h in (x, y):
            gh = multiply(g, h)
            if gh not in generated:
                generated.add(gh)
                pending.append(gh)
    assert generated == group

    def cyclic(g):
        ans = []
        h = identity
        while h not in ans:
            ans.append(h)
            h = multiply(h, g)
        assert h == identity
        return ans

    rotations = cyclic(z)
    assert [len(cyclic(g)) for g in (x, y, z, a)] == [2, 3, 7, 2]
    assert multiply(multiply(a, z), a) == inverse(z)
    conjugate_x = multiply(multiply(a, x), a)
    conjugate_x_word = [(i, j) for i in range(7) for j in range(7)
                        if multiply(multiply(rotations[i], x), rotations[j]) == conjugate_x]
    assert conjugate_x_word

    def coset(g):
        return min(multiply(g, u) for u in rotations)

    vertices = sorted({coset(g) for g in group})
    vertex_set = set(vertices)
    assert len(vertices) == 156
    origin = coset(identity)
    antipode = coset(a)
    edges = {tuple(sorted((coset(g), coset(multiply(g, x))))) for g in group}
    assert all(v != w for v, w in edges)
    adj = {v: set() for v in vertices}
    for v, w in edges:
        adj[v].add(w)
        adj[w].add(v)
    assert len(edges) == 546 and {len(v) for v in adj.values()} == {7}
    triangles = {tuple(sorted((v, w, u))) for v in vertices for w in adj[v]
                 for u in adj[v] & adj[w]}
    faces = {tuple(sorted((coset(g), coset(multiply(g, y)), coset(multiply(multiply(g, y), y))))) for g in group}
    assert triangles == faces and len(faces) == 364
    incidence = Counter(e for face in faces for e in combinations(face, 2))
    assert set(incidence.values()) == {2}

    lam = {v: coset(multiply(v, a)) for v in vertices}
    assert all(lam[v] != v and lam[lam[v]] == v for v in vertices)
    assert {tuple(sorted((lam[v], lam[w]))) for v, w in edges} == edges
    assert {tuple(sorted(lam[v] for v in f)) for f in faces} == faces
    twist_edges = {tuple(sorted((v, lam[w]))) for v, w in edges}
    twist_edges |= {tuple(sorted((w, lam[v]))) for v, w in edges}
    twist_adj = {v: set() for v in vertices}
    for v, w in twist_edges:
        assert v != w
        twist_adj[v].add(w)
        twist_adj[w].add(v)
    twist_triangles = {tuple(sorted((v, w, u))) for v in vertices for w in twist_adj[v]
                       for u in twist_adj[v] & twist_adj[w]}
    assert not twist_triangles

    distances = {origin: 0}
    pending = deque([origin])
    while pending:
        v = pending.popleft()
        for w in adj[v]:
            if w not in distances:
                distances[w] = distances[v] + 1
                pending.append(w)
    assert len(distances) == 156 and distances[antipode] == 7

    root_neighbours = [coset(multiply(u, x)) for u in rotations]
    link_steps = [j for j in range(1, 7) if root_neighbours[j] in adj[root_neighbours[0]]]
    assert link_steps == [1, 6]

    # U-orbits give a small, reproducible certificate for the exact distance.
    orbits = {}
    orbit_of = {}
    for v in vertices:
        members = frozenset(coset(multiply(u, v)) for u in rotations)
        key = min(members)
        orbits[key] = members
        for w in members:
            if w in orbit_of:
                assert orbit_of[w] == key
            orbit_of[w] = key
    ordered = sorted(orbits, key=lambda g: (distances[g], g))
    assert len(ordered) == 24
    names = {g: i+1 for i, g in enumerate(ordered)}
    certificate = []
    for g in ordered:
        k = distances[g]
        assert {distances[w] for w in orbits[g]} == {k}
        profile = Counter(distances[w] for w in adj[g])
        assert set(profile) <= {k-1, k, k+1}
        if k:
            assert profile[k-1] > 0
        # The profile is constant along each row's orbit.
        assert all(Counter(distances[w] for w in adj[v]) == profile for v in orbits[g])
        certificate.append({'id': names[g], 'representative': list(g), 'orbit_size': len(orbits[g]),
                            'distance': k, 'neighbours_below_same_above': [profile[k-1], profile[k], profile[k+1]],
                            'neighbour_orbits': sorted(names[orbit_of[w]] for w in adj[g])})

    assert sum(row['orbit_size'] for row in certificate) == 156
    assert orbits[ordered[0]] == {origin} and orbits[ordered[-1]] == {antipode}
    commutator = multiply(multiply(multiply(x, z), inverse(x)), inverse(z))
    assert len(cyclic(commutator)) == 13
    return {'group_order': len(group), 'vertices': len(vertices), 'edges': len(edges),
            'faces': len(faces), 'euler': len(vertices)-len(edges)+len(faces),
            'distance_distribution': dict(sorted(Counter(distances.values()).items())),
            'centralizer_displacement': distances[antipode], 'twisted_triangles': len(twist_triangles),
            'root_link_steps': link_steps, 'a_x_a_word_z_i_x_z_j': conjugate_x_word,
            'commutator_order': len(cyclic(commutator)), 'distance_certificate': certificate,
            'origin_coset_representative': list(origin), 'antipode_coset_representative': list(antipode)}


def triangular_torus(m):
    vertices = list(product(range(m), repeat=2))
    directions = [(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)]

    def add(a, b):
        return tuple((x+y) % m for x, y in zip(a, b))

    edges = {tuple(sorted((v, add(v, d)))) for v in vertices for d in directions}
    adj = {v: set() for v in vertices}
    for v, w in edges:
        adj[v].add(w)
        adj[w].add(v)
    triangles = {tuple(sorted((v, w, u))) for v in vertices for w in adj[v]
                 for u in adj[v] & adj[w]}
    displayed = {tuple(sorted(f)) for v in vertices for f in
                 [(v, add(v, (1, 0)), add(v, (1, 1))),
                  (v, add(v, (0, 1)), add(v, (1, 1)))]}
    return {'m': m, 'vertices': len(vertices), 'edges': len(edges), 'displayed_faces': len(displayed),
            'three_cliques': len(triangles), 'complete_three_clique_condition': displayed == triangles}


if __name__ == '__main__':
    output = {'attribution': 'GPT-6 Astra Pro; separate reasoning setting not exposed',
              'arithmetic': 'exact integer residues and finite sets',
              'psl13': psl13_certificate(), 'triangular_tori': [triangular_torus(3), triangular_torus(4)]}
    assert output['triangular_tori'][0]['complete_three_clique_condition'] is False
    assert output['triangular_tori'][1]['complete_three_clique_condition'] is True
    path = Path(__file__).with_name('VOL_IV_B_COMBINATORIAL_papers_triangulations_auxiliary_output.json')
    path.write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(output, indent=2))
