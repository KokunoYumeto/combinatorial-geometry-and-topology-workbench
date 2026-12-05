#!/usr/bin/env python3
"""Independent exact combinatorial disk/port/gluing verifier.

Original referee implementation, 2026-12-02. No author checker is imported.
Only integer fixture vectors and the definitions are inputs. Old and extended
covectors recover boundary circles and arc paths; no claimed f-vector initializes
the gluing. The JSON report records observed corner cycles and counts.
"""
import argparse
import collections
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


def sign(x):
    return (x > 0) - (x < 0)


def det(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def normalized(v):
    v = tuple(v)
    first = next((x for x in v if x), 1)
    return tuple(first*x for x in v)


def conformal(a, b):
    return all(x*y >= 0 for x, y in zip(a, b))


def cyclic_order(vectors):
    nodes = set(vectors)
    adjacent = {v: sorted(w for w in nodes if w != v and conformal(v, w))
                for v in nodes}
    assert all(len(a) == 2 for a in adjacent.values()), ('circle degrees', adjacent)
    first = min(nodes)
    cycle = [first, adjacent[first][0]]
    while True:
        nxt = next(w for w in adjacent[cycle[-1]] if w != cycle[-2])
        if nxt == first:
            break
        assert nxt not in cycle
        cycle.append(nxt)
    assert len(cycle) == len(nodes)
    return cycle, adjacent


class Old:
    def __init__(self, vectors):
        self.vectors = tuple(map(tuple, vectors))
        self.n = n = len(vectors)
        self.old_chi = {(i, j, k): sign(det(vectors[i], vectors[j], vectors[k]))
                        for i, j, k in itertools.permutations(range(n), 3)}
        vertices = {}
        for i, j in itertools.combinations(range(n), 2):
            y = normalized(self.chi(i, j, k) for k in range(n))
            assert any(y), 'non-simple old elements'
            vertices[y] = tuple(k for k, s in enumerate(y) if not s)
        self.ys = sorted(vertices)
        self.supports = [vertices[y] for y in self.ys]
        self.by_support = {b: v for v, b in enumerate(self.supports)}
        self.pair_vertex = {(i, j): v for v, b in enumerate(self.supports)
                            for i, j in itertools.permutations(b, 2)}
        self.on_line = [tuple(v for v, b in enumerate(self.supports) if i in b)
                        for i in range(n)]
        assert min(map(len, self.on_line)) >= 2, 'pencil input'
        self.b = sum(map(len, self.supports))
        self.row_patterns = []
        for i in range(n):
            variables = self.on_line[i]
            patterns = {tuple(0 for _ in variables)}
            for k, ell in itertools.permutations(range(n), 2):
                if k == i or ell == i or not self.chi(i, k, ell):
                    continue
                for orientation in (-1, 1):
                    for side in (-1, 0, 1):
                        row = []
                        for v in variables:
                            a = self.ys[v][k]
                            b = self.ys[v][ell]
                            row.append(orientation*(a if a else side*b))
                        patterns.add(tuple(row))
            assert len(patterns) == 4*len(variables)+1
            self.row_patterns.append(sorted(patterns))

    def chi(self, i, j, k):
        return self.old_chi.get((i, j, k), 0)

    def enumerate(self):
        output = set()
        assignments = {}

        def rec(remaining):
            if not remaining:
                sigma = tuple(assignments[v] for v in range(len(self.ys)))
                if any(sigma):
                    output.add(normalized(sigma))
                return
            possibilities = []
            for i in remaining:
                variables = self.on_line[i]
                compatible = [row for row in self.row_patterns[i]
                              if all(v not in assignments or assignments[v] == s
                                     for v, s in zip(variables, row))]
                if not compatible:
                    return
                possibilities.append((len(compatible), i, compatible))
            _, i, compatible = min(possibilities)
            new_variables = [v for v in self.on_line[i] if v not in assignments]
            for row in compatible:
                assignments.update(zip(self.on_line[i], row))
                rec(remaining-{i})
                for v in new_variables:
                    del assignments[v]

        rec(set(range(self.n)))
        self.all_positions = sorted(output)
        self.ordinary = {s for s in output if all(any(s[v] for v in variables)
                                                for variables in self.on_line)}
        assert len(output-self.ordinary) == self.n
        return self.ordinary

    def extended_chi(self, sigma):
        n = self.n
        q = {}
        for i, j in itertools.permutations(range(n), 2):
            v = self.pair_vertex[i, j]
            k = next(k for k, s in enumerate(self.ys[v]) if s)
            q[i, j] = sigma[v]*self.chi(i, j, k)*self.ys[v][k]

        def chi(i, j, k):
            if len({i, j, k}) < 3:
                return 0
            if k == n:
                return q[i, j]
            if i == n:
                return q[j, k]
            if j == n:
                return -q[i, k]
            return self.chi(i, j, k)
        return chi


class Disk:
    def __init__(self, old, sigma):
        self.old, self.sigma = old, sigma
        self.n = n = old.n
        self.chi = chi = old.extended_chi(sigma)
        covectors = set()
        for i, j in itertools.combinations(range(n+1), 2):
            y = tuple(chi(i, j, k) for k in range(n+1))
            assert any(y)
            covectors.add(y)
            covectors.add(tuple(-s for s in y))
        self.cocircuits = covectors
        self.boundary, _ = cyclic_order(y for y in covectors if y[n] == 0)
        self.boundary_index = {y: k for k, y in enumerate(self.boundary)}
        self.support = {y: tuple(i for i in range(n) if y[i] == 0)
                        for y in self.boundary}
        self.paths = []
        self.first = {}
        for i in range(n):
            _, adjacent = cyclic_order(y for y in covectors if y[i] == 0)
            endpoints = [y for y in self.boundary if y[i] == 0]
            assert len(endpoints) == 2
            current, target = endpoints
            path = [current]
            while current != target:
                choices = [z for z in adjacent[current]
                           if z[n] >= 0 and (len(path) == 1 or z != path[-2])]
                assert len(choices) == 1, (i, choices)
                current = choices[0]
                path.append(current)
                assert len(path) <= len(adjacent)
            assert len(path) >= 3
            self.paths.append(path)
            for endpoint, neighbor in ((path[0], path[1]), (path[-1], path[-2])):
                b = tuple(k for k in range(n) if neighbor[k] == 0)
                self.first[endpoint, i] = old.by_support[b]
        self.contacts = [v for v, s in enumerate(sigma) if s == 0]
        self.events = []
        self.make_ordinary_events()
        self.make_corridors()
        self.events.sort(key=lambda e: e['position'])
        assert len({e['position'] for e in self.events}) == len(self.events)
        assert len(self.events) >= 3

    def make_ordinary_events(self):
        old, sigma, n = self.old, self.sigma, self.n
        circle = self.boundary
        length = len(circle)
        for j, y in enumerate(circle):
            b = self.support[y]
            if len(b) < 2:
                continue
            v = old.by_support[b]
            assert sigma[v] == 0
            anchor = next(k for k in range(n) if old.ys[v][k])
            refined = list(sigma)
            refined[v] = y[anchor]*old.ys[v][anchor]
            target = normalized(refined)
            assert target in old.ordinary
            labels = []
            for neighbor in (circle[j-1], circle[(j+1) % length]):
                tangent = tuple(neighbor[k] for k in b)+(0,)
                candidates = []
                for i in b:
                    direction = self.chi(i, n, anchor)
                    ray = tuple(direction*self.chi(i, k, anchor) for k in b)+(1,)
                    if conformal(tangent, ray):
                        candidates.append(i)
                assert len(candidates) == 1, (sigma, y, neighbor, candidates)
                labels.append(candidates[0])
            assert len(set(labels)) == 2
            self.events.append(dict(kind='ordinary', move='resolve', vertex=v,
                                    target=target, position=Fraction(j), labels=tuple(labels)))

        found = collections.Counter()
        used_lines = set().union(*(set(old.supports[v]) for v in self.contacts))
        for v, b in enumerate(old.supports):
            if not sigma[v] or set(b) & used_lines:
                continue
            for start in range(length):
                window = [circle[(start+a) % length] for a in range(len(b))]
                if not all(len(self.support[y]) == 1 for y in window):
                    continue
                lines = [self.support[y][0] for y in window]
                if set(lines) != set(b):
                    continue
                if not all(self.first[y, i] == v for y, i in zip(window, lines)):
                    continue
                specialized = list(sigma)
                specialized[v] = 0
                target = normalized(specialized)
                assert target in old.ordinary, ('geometric fan not a valid extension', sigma, v)
                found[v] += 1
                self.events.append(dict(kind='ordinary', move='specialize', vertex=v,
                                        target=target,
                                        position=(Fraction(start)+Fraction(len(b)-1, 2)) % length,
                                        labels=(lines[0], lines[-1])))
        expected = set()
        for v, value in enumerate(sigma):
            if value:
                s = list(sigma)
                s[v] = 0
                if normalized(s) in old.ordinary:
                    expected.add(v)
        assert set(found) == expected, ('fan/extension mismatch', sigma, found, expected)
        assert all(count == 1 for count in found.values()), ('duplicate fan base', sigma, found)
        self.events.sort(key=lambda e: e['position'])

    def old_edge_at(self, i, target):
        chi = self.old.extended_chi(target)
        return normalized(chi(i, self.n, k) for k in range(self.n))

    def make_corridors(self):
        if len(self.contacts) > 1:
            return
        old, n, circle = self.old, self.n, self.boundary
        length = len(circle)
        interior = [y for y in self.cocircuits if y[n] > 0]
        ordinary = list(self.events)
        inserted_gaps = set()
        for i in range(n):
            if self.contacts and i not in old.supports[self.contacts[0]]:
                continue
            for side in (-1, 1):
                if any(y[i] == side for y in interior):
                    continue
                endpoint_indices = [j for j, y in enumerate(circle) if y[i] == 0]
                assert len(endpoint_indices) == 2
                a, b = endpoint_indices
                if circle[(a+1) % length][i] != side:
                    a, b = b, a
                assert circle[(a+1) % length][i] == side
                distance = (b-a) % length
                in_arc = sorted((((e['position']-a) % length, k, e)
                                 for k, e in enumerate(ordinary)
                                 if (e['position']-a) % length <= distance))
                assert len(in_arc) == 2, ('corridor does not occupy a single gap', self.sigma, i, side, in_arc)
                (_, before, left), (_, after, right) = in_arc
                gap = (before, after)
                assert gap not in inserted_gaps, ('two corridor walls in one gap', self.sigma, i)
                inserted_gaps.add(gap)
                assert (after-before) % len(ordinary) == 1
                names = []
                for event in (left, right):
                    if not self.contacts:
                        assert event['move'] == 'specialize'
                        assert i in old.supports[event['vertex']]
                        names.append(('v', event['vertex']))
                    else:
                        assert event['move'] == 'resolve'
                        assert event['vertex'] == self.contacts[0]
                        names.append(('e', self.old_edge_at(i, event['target'])))
                assert names[0] != names[1]
                target = list(self.sigma)
                for v in old.on_line[i]:
                    target[v] *= -1
                target = normalized(target)
                assert target in old.ordinary and target != self.sigma
                position = (a+(in_arc[0][0]+in_arc[1][0])/2) % length
                self.events.append(dict(kind='exceptional', line=i, target=target,
                                        position=position, labels=tuple(names)))


class DSU:
    def __init__(self, keys):
        self.parent = {k: k for k in keys}
    def find(self, k):
        while self.parent[k] != k:
            self.parent[k] = self.parent[self.parent[k]]
            k = self.parent[k]
        return k
    def union(self, a, b):
        self.parent[self.find(a)] = self.find(b)


def saturated_partition_check(old):
    partitions = []

    def cover(remaining, blocks):
        if not remaining:
            if len(blocks) >= 2:
                partitions.append(tuple(blocks))
            return
        first = min(remaining)
        for v, b in enumerate(old.supports):
            if first in b and set(b) <= remaining:
                cover(remaining-set(b), blocks+[v])
    cover(set(range(old.n)), [])
    accepted = 0
    mate_choice_checks = 0
    for partition in partitions:
        actual = [s for s in old.ordinary
                  if tuple(v for v, x in enumerate(s) if not x) == tuple(sorted(partition))]
        assert len(actual) <= 1
        result_positions = []
        # Two different mate rules, including a nontrivial choice in larger blocks.
        for reverse in (False, True):
            part = {i: v for v in partition for i in old.supports[v]}
            mate = {i: sorted((j for j in old.supports[part[i]] if j != i),
                              reverse=reverse)[0] for i in range(old.n)}
            epsilon = {0: 1}
            queue = [0]
            balanced = True
            for i in queue:
                for j in range(old.n):
                    if part[i] == part[j]:
                        continue
                    a = old.chi(i, j, mate[i])*old.chi(i, j, mate[j])
                    assert a
                    wanted = epsilon[i]*a
                    if j not in epsilon:
                        epsilon[j] = wanted
                        queue.append(j)
                    elif epsilon[j] != wanted:
                        balanced = False
            assert len(epsilon) == old.n
            assert balanced == bool(actual)
            if balanced:
                candidate = []
                for v, b in enumerate(old.supports):
                    i, j = b[:2]
                    if part[i] == part[j]:
                        candidate.append(0)
                    else:
                        k = next(k for k, s in enumerate(old.ys[v]) if s)
                        q = epsilon[i]*old.chi(i, j, mate[i])
                        candidate.append(q*old.chi(i, j, k)*old.ys[v][k])
                assert normalized(candidate) == actual[0]
                result_positions.append(normalized(candidate))
            mate_choice_checks += 1
        if actual:
            accepted += 1
            assert len(set(result_positions)) == 1
    return {'prescribed_partitions': len(partitions), 'accepted_partitions': accepted,
            'mate_choice_checks': mate_choice_checks,
            'agrees_with_complete_extension_enumeration': True}


def check_fixture(name, vectors, swap_ordinary_names=True):
    old = Old(vectors)
    old.enumerate()
    positions = sorted(old.ordinary)
    disks = [Disk(old, sigma) for sigma in positions]
    number = {s: i for i, s in enumerate(positions)}
    corners = [(f, j) for f, disk in enumerate(disks) for j in range(len(disk.events))]
    corner_dsu = DSU(corners)
    corner_graph = {k: [] for k in corners}
    edge_seen = set()
    orientation_graph = collections.defaultdict(list)
    edge_kinds = collections.Counter()
    for f, disk in enumerate(disks):
        degree = len(disk.events)
        for side, event in enumerate(disk.events):
            target = number[event['target']]
            candidates = []
            for other_side, other in enumerate(disks[target].events):
                if other['target'] != positions[f] or other['kind'] != event['kind']:
                    continue
                if event['kind'] == 'ordinary' and other['vertex'] != event['vertex']:
                    continue
                if event['kind'] == 'exceptional' and other['line'] != event['line']:
                    continue
                candidates.append((other_side, other))
            assert len(candidates) == 1, ('unpaired event', f, side, event, candidates)
            other_side, other = candidates[0]
            edge_key = tuple(sorted(((f, side), (target, other_side))))
            if edge_key in edge_seen:
                continue
            edge_seen.add(edge_key)
            edge_kinds[event['kind']] += 1
            mapping = []
            for end in (0, 1):
                label = event['labels'][1-end] if event['kind'] == 'ordinary' and swap_ordinary_names else event['labels'][end]
                assert label in other['labels'], ('endpoint name mismatch', event, other)
                target_end = other['labels'].index(label)
                mapping.append(target_end)
                source_corner = (f, (side+end) % degree)
                target_corner = (target, (other_side+target_end) % len(disks[target].events))
                corner_dsu.union(source_corner, target_corner)
                corner_graph[source_corner].append(target_corner)
                corner_graph[target_corner].append(source_corner)
            relation = 1 if mapping[0] == 1 else -1
            orientation_graph[f].append((target, relation))
            orientation_graph[target].append((f, relation))
    classes = collections.defaultdict(list)
    for corner in corners:
        assert len(corner_graph[corner]) == 2
        classes[corner_dsu.find(corner)].append(corner)
    link_hist = collections.Counter(map(len, classes.values()))
    repeated_faces = [v for v in classes.values() if len(set(f for f, _ in v)) != len(v)]
    orientations = {0: 1}
    queue = [0]
    orientable = True
    for f in queue:
        for target, relation in orientation_graph[f]:
            value = orientations[f]*relation
            if target not in orientations:
                orientations[target] = value
                queue.append(target)
            elif orientations[target] != value:
                orientable = False
    coefficients = collections.Counter(s.count(0) for s in positions)
    contact_sum = sum(k*v for k, v in coefficients.items())
    f0, f1, f2 = len(classes), len(edge_seen), len(disks)
    result = dict(name=name, n=old.n, old_vertices=len(old.ys), b=old.b,
                  coefficients=[coefficients[k] for k in range(max(coefficients)+1)],
                  observed_f_vector=[f0, f1, f2], corner_lengths=dict(sorted(link_hist.items())),
                  repeated_face_corner_classes=len(repeated_faces), connected=len(queue) == f2,
                  orientable=orientable, edges_by_kind=dict(edge_kinds),
                  euler=f0-f1+f2, ordinary_name_rule='swap' if swap_ordinary_names else 'preserve',
                  cell_formula_agreement=[f0 == contact_sum+old.b,
                                          f1 == 2*contact_sum+2*old.b],
                  boundary_identity=sum((-1)**k*v for k, v in coefficients.items()) == 1-old.n,
                  derivative_identity=sum(k*(-1)**(k-1)*v for k, v in coefficients.items() if k) == old.b)
    result['saturated_partition_check'] = saturated_partition_check(old)
    result['all_vertexwise_identities'] = all(
        sum((-1)**(s.count(0)-1) for s in positions if not s[v]) == len(b)
        for v, b in enumerate(old.supports))
    # Identify the actual corner orbits with literal resolution diamonds.
    # This is checked after gluing; diamonds never initialize corner classes.
    selected = set()
    band_squares = 0
    all_diamonds = set()
    for sigma in positions:
        zeros = [v for v, value in enumerate(sigma) if not value]
        for v, w in itertools.combinations(zeros, 2):
            for a, b in itertools.product((-1, 1), repeat=2):
                vertices = [sigma]
                for chosen in ((v,), (w,), (v, w)):
                    s = list(sigma)
                    for coordinate in chosen:
                        s[coordinate] = a if coordinate == v else b
                    vertices.append(normalized(s))
                assert all(s in number for s in vertices)
                all_diamonds.add(tuple(sorted(number[s] for s in vertices)))
    for corner_class in classes.values():
        events = [disks[f].events[k] for f, j in corner_class
                  for k in (j-1, j)]
        if any(e['kind'] == 'exceptional' for e in events):
            band_squares += 1
        elif len(corner_class) == 4:
            square = tuple(sorted(f for f, _ in corner_class))
            assert square in all_diamonds
            assert square not in selected
            selected.add(square)
    result['all_ordinary_diamonds'] = len(all_diamonds)
    result['selected_ordinary_diamonds'] = len(selected)
    result['unselected_ordinary_diamonds'] = len(all_diamonds-selected)
    result['band_squares'] = band_squares
    if swap_ordinary_names:
        assert band_squares == 2*old.b
        assert len(selected) == contact_sum-old.b
        assert len(all_diamonds) == sum(2*k*(k-1)*v for k, v in coefficients.items())
        # The same squares must be selected by literal adjacent resolution ports.
        adjacent_selected = set()
        for f, disk in enumerate(disks):
            for j, first in enumerate(disk.events):
                second = disk.events[(j+1) % len(disk.events)]
                if (first.get('move') == 'resolve' and second.get('move') == 'resolve'):
                    assert first['vertex'] != second['vertex']
                    s = list(disk.sigma)
                    anchor = next(k for k, value in enumerate(disk.sigma) if value)
                    for event in (first, second):
                        target = event['target']
                        factor = disk.sigma[anchor]*target[anchor]
                        s[event['vertex']] = factor*target[event['vertex']]
                    last = number[normalized(s)]
                    adjacent_selected.add(tuple(sorted((f, number[first['target']],
                                                        number[second['target']], last))))
        assert adjacent_selected == selected
    result['valid_surface'] = (link_hist == {4: f0} and not repeated_faces
                               and len(queue) == f2 and not orientable)
    return result


FIXTURES = {
    'A3': [(1, t, t*t) for t in range(3)],
    'A4': [(1, t, t*t) for t in range(4)],
    'A5': [(1, t, t*t) for t in range(5)],
    'A6': [(1, t, t*t) for t in range(6)],
    'A7': [(1, t, t*t) for t in range(7)],
    'A8': [(1, t, t*t) for t in range(8)],
    'B6': [(1, 0, 1), (2, 0, 1), (0, 1, 1), (0, 3, 1), (1, 1, 1), (4, 4, 1)],
    'near_pencil4': [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)],
    'two_triples6': [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 2)],
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--fixtures', nargs='+', default=list(FIXTURES))
    parser.add_argument('--output', default='VOL_IV_B_COMBINATORIAL_papers_referee_gluing.json')
    parser.add_argument('--preserve-ordinary-names', action='store_true')
    args = parser.parse_args()
    reports = []
    for name in args.fixtures:
        result = check_fixture(name, FIXTURES[name], not args.preserve_ordinary_names)
        reports.append(result)
        print(json.dumps(result, sort_keys=True), flush=True)
    payload = dict(implementation_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   source='independent covector, arc-path, fan, corridor and endpoint construction',
                   fixtures=reports)
    Path(args.output).write_text(json.dumps(payload, indent=2, sort_keys=True)+'\n')
    assert all(r['valid_surface'] for r in reports), 'one or more actual corner gluings failed'


if __name__ == '__main__':
    main()
