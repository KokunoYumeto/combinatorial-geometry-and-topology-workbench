#!/usr/bin/env python3
"""Independent exact calculations from binary matrices and permutations of four.

No external packages or source data. Python 3.11+. Prints JSON to standard output.
The 256-element group is constructed as actual 5 by 5 matrices over F_2;
A4 is constructed as the even permutations of four letters. The implementations
and encodings differ from the published coordinate computation.
"""
from collections import Counter, deque
from itertools import permutations, product
from math import gcd
import json


def closure(generators, multiplication, identity):
    seen = {identity}
    queue = [identity]
    for a in queue:
        for b in generators:
            c = multiplication(a, b)
            if c not in seen:
                seen.add(c)
                queue.append(c)
    return seen


def finite_table(elements, multiplication, identity):
    index = {x: j for j, x in enumerate(elements)}
    table = [[index[multiplication(a, b)] for b in elements] for a in elements]
    e = index[identity]
    inverses = [row.index(e) for row in table]
    return index, table, e, inverses


def generated_pair(a, b, table, e):
    reached = {e}
    queue = [e]
    for u in queue:
        for v in (a, b):
            w = table[u][v]
            if w not in reached:
                reached.add(w)
                queue.append(w)
    return len(reached) == len(table)


def orbit_partition(points, maps):
    remaining = set(points)
    parts = []
    while remaining:
        seed = min(remaining)
        component = {seed}
        queue = [seed]
        for point in queue:
            for f in maps:
                image = f(point)
                if image not in component:
                    component.add(image)
                    queue.append(image)
        assert component <= remaining
        remaining -= component
        parts.append(component)
    return parts


def binary_matrix_group():
    identity = tuple(1 << j for j in range(5))
    positions = [(i, j) for i in range(5) for j in range(i + 1, 5)]

    def multiply(left, right):
        result = []
        for mask in left:
            row = 0
            for k in range(5):
                if mask >> k & 1:
                    row ^= right[k]
            result.append(row)
        return tuple(result)

    matrices = []
    for bits in product(range(2), repeat=len(positions)):
        rows = list(identity)
        for (i, j), bit in zip(positions, bits):
            rows[i] ^= bit << j
        if ((rows[0] >> 1) & 1) == ((rows[1] >> 2) & 1) and ((rows[2] >> 3) & 1) == ((rows[3] >> 4) & 1):
            matrices.append(tuple(rows))
    index, table, e, inv = finite_table(matrices, multiply, identity)

    def power(a, n):
        z = e
        for _ in range(n):
            z = table[z][a]
        return z

    def commutator(a, b):
        return table[table[table[a][b]][inv[a]]][inv[b]]

    def conjugate(a, g):
        return table[table[g][a]][inv[g]]

    def entry(a, i, j):
        return (matrices[a][i] >> j) & 1

    def invariant(pair):
        a = commutator(*pair)
        return entry(a, 0, 4) ^ (entry(a, 0, 3) & entry(a, 1, 4))

    # Membership of all 65,536 pairs is decided by subgroup generation, not by
    # the mod-two determinant formula that the mathematical proof predicts.
    pairs = [(a, b) for a in range(len(matrices)) for b in range(len(matrices)) if generated_pair(a, b, table, e)]
    predicted = [(a, b) for a in range(len(matrices)) for b in range(len(matrices)) if (entry(a, 0, 1) * entry(b, 2, 3) ^ entry(b, 0, 1) * entry(a, 2, 3)) == 1]
    assert pairs == predicted
    maps = [lambda p: (p[1], inv[table[p[0]][p[1]]]),
            lambda p: (inv[p[1]], inv[p[0]])]
    for coordinate in range(2):
        for exponent in (7, 5):
            maps.append(lambda p, c=coordinate, k=exponent: tuple(power(a, k) if j == c else a for j, a in enumerate(p)))
    parts = orbit_partition(pairs, maps)
    separating_values = [sorted({invariant(p) for p in component}) for component in parts]
    assert sorted(map(len, parts)) == [12288, 12288]
    assert sorted(separating_values) == [[0], [1]]

    # Independently check all 16 unit-power combinations in all three
    # peripheral bases; do not rely solely on orbit-generator sufficiency.
    def rebuild(i, j, a, b):
        triple = [None, None, None]
        triple[i], triple[j] = a, b
        k = 3 - i - j
        if k == 0:
            triple[0] = inv[table[triple[1]][triple[2]]]
        elif k == 1:
            triple[1] = table[inv[triple[0]]][inv[triple[2]]]
        else:
            triple[2] = inv[table[triple[0]][triple[1]]]
        return tuple(triple[:2])

    odd = (1, 3, 5, 7)
    powers = [[power(a, n) for n in odd] for a in range(len(matrices))]
    basis_checks = 0
    for pair in pairs:
        a, b = pair
        triple = (a, b, inv[table[a][b]])
        value = invariant(pair)
        for i, j in ((0, 1), (0, 2), (1, 2)):
            for ap, bp in product(powers[triple[i]], powers[triple[j]]):
                assert invariant(rebuild(i, j, ap, bp)) == value
                basis_checks += 1
    conjugacy_checks = all(invariant((conjugate(a, g), conjugate(b, g))) == invariant((a, b)) for a, b in pairs[:1] for g in range(len(matrices)))
    commutators = {commutator(a, b) for a, b in pairs}
    commutator_classes = orbit_partition(commutators, [lambda a, g=g: conjugate(a, g) for g in range(len(matrices))])
    assert sorted(map(len, commutator_classes)) == [4, 4]
    assert all(power(a, 2) == e for a in commutators)
    fourths = {power(a, 4) for a in range(len(matrices))}
    assert all(table[a][b] == table[b][a] for a in fourths for b in range(len(matrices)))

    def matrix(entries):
        rows = list(identity)
        for i, j in entries:
            rows[i - 1] ^= 1 << (j - 1)
        return index[tuple(rows)]

    x = matrix([(1, 2), (2, 3)])
    ys = [matrix([(3, 4), (4, 5)]), matrix([(3, 4), (4, 5), (2, 5)])]
    assert all(generated_pair(x, y, table, e) for y in ys)
    witnesses = [invariant((x, y)) for y in ys]
    assert witnesses == [0, 1]
    # The intentionally coarse invariant (entry24 alone) must fail to separate.
    coarse = [entry(commutator(x, y), 1, 3) for y in ys]
    assert coarse == [1, 1]
    return {"group_order": len(matrices), "generating_pairs": len(pairs),
            "exponent": max(next(k for k in range(1, 9) if power(a, k) == e) for a in range(len(matrices))),
            "all_pairs_generation_matches_determinant": True,
            "elementary_orbits": sorted(map(len, parts)), "orbit_invariants": separating_values,
            "unit_power_all_bases_checks": basis_checks,
            "commutator_conjugacy_classes": sorted(map(len, commutator_classes)),
            "fourth_power_set_size": len(fourths), "fourth_powers_central": True,
            "witness_invariants": witnesses, "coarse_invariant_negative_control": coarse,
            "one_pair_all_conjugates_checked": conjugacy_checks}


def tetrahedral_group():
    all_permutations = list(permutations(range(4)))
    identity = tuple(range(4))

    def parity(p):
        return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2

    def compose(p, q):
        return tuple(p[j] for j in q)

    even = [p for p in all_permutations if not parity(p)]
    index, table, e, inv = finite_table(even, compose, identity)
    pairs = [(a, b) for a in range(len(even)) for b in range(len(even)) if generated_pair(a, b, table, e)]
    pair_index = {p: i for i, p in enumerate(pairs)}
    operations = [lambda p: (inv[p[0]], p[1]),
                  lambda p: (inv[p[1]], inv[p[0]]),
                  lambda p: (p[1], inv[table[p[0]][p[1]]])]
    # Bytes store a permutation of the 96 systems exactly in a compact format.
    generators = [bytes(pair_index[f(p)] for p in pairs) for f in operations]
    group = closure(generators, lambda a, b: bytes(a[j] for j in b), bytes(range(len(pairs))))
    assert len(group) == 110592
    base = []
    factors = []
    stabilizer = group
    for i in range(len(pairs)):
        orbit = {p[i] for p in stabilizer}
        if len(orbit) > 1:
            base.append(i)
            factors.append(len(orbit))
            stabilizer = {p for p in stabilizer if p[i] == i}
        if len(stabilizer) == 1:
            break

    def simultaneous_conjugation(p, g):
        gi = tuple(g.index(j) for j in range(4))
        return tuple(index[compose(compose(g, even[a]), gi)] for a in p)

    inner_classes = orbit_partition(pairs, [lambda p, g=g: simultaneous_conjugation(p, g) for g in even])
    aut_classes = orbit_partition(pairs, [lambda p, g=g: simultaneous_conjugation(p, g) for g in all_permutations])

    def quotient_image(classes):
        class_number = {p: i for i, c in enumerate(classes) for p in c}
        action = []
        for f in operations:
            permutation = []
            for component in classes:
                images = {class_number[f(p)] for p in component}
                assert len(images) == 1
                permutation.append(images.pop())
            action.append(bytes(permutation))
        return closure(action, lambda a, b: bytes(a[j] for j in b), bytes(range(len(classes))))

    inner_image = quotient_image(inner_classes)
    aut_image = quotient_image(aut_classes)
    assert (len(inner_classes), len(aut_classes), len(inner_image), len(aut_image)) == (8, 4, 48, 24)

    def order(a):
        z = a
        k = 1
        while z != e:
            z = table[z][a]
            k += 1
        return k

    types = Counter(tuple(order(a) for a in (p[0], p[1], inv[table[p[0]][p[1]]])) for p in pairs)
    assert dict(types) == {(3, 3, 2): 24, (3, 2, 3): 24, (2, 3, 3): 24, (3, 3, 3): 24}
    assert len(group) != 48  # Collapsing conjugacy classes is a different action.
    return {"construction": "even permutations of four letters", "group_order": len(even),
            "generating_pairs": len(pairs), "operation_image_order": len(group),
            "base_indices": base, "stabilizer_factors": factors,
            "inner_classes": len(inner_classes), "inner_image_order": len(inner_image),
            "automorphism_classes": len(aut_classes), "automorphism_image_order": len(aut_image),
            "ordered_type_counts": {str(k): v for k, v in sorted(types.items())},
            "false_identification_with_inner_image_control": False}


if __name__ == "__main__":
    result = {"binary_matrices": binary_matrix_group(), "tetrahedral": tetrahedral_group(), "status": "PASS"}
    print(json.dumps(result, indent=2, sort_keys=True))
