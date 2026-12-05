#!/usr/bin/env python3
"""Independent, standard-library-only finite checker; no author files are read.

Run from any empty working directory:
    python3 /absolute/path/to/this_file.py > checker-output.json
The integer group orders are verification data, not a proof of an isomorphism.
"""
import collections
import hashlib
import itertools
import json


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def rejected(test, label):
    try:
        test()
    except AssertionError:
        return {"control": label, "rejected": True}
    raise AssertionError("false control was accepted: " + label)


def generated(generators, identity, multiply):
    found = {identity}
    queue = collections.deque([identity])
    while queue:
        a = queue.popleft()
        for b in generators:
            c = multiply(a, b)
            if c not in found:
                found.add(c)
                queue.append(c)
    return found


def permutation_group(generators):
    n = len(generators[0])
    require(n <= 256, "byte permutation degree")
    identity = bytes(range(n))
    tables = [g + bytes(range(n, 256)) for g in generators]
    found = {identity}
    queue = collections.deque([identity])
    while queue:
        p = queue.popleft()
        for table in tables:
            q = p.translate(table)
            if q not in found:
                found.add(q)
                queue.append(q)
    return found


def small_group_table(elements, multiply, identity):
    locate = {a: i for i, a in enumerate(elements)}
    table = [[locate[multiply(a, b)] for b in elements] for a in elements]
    one = locate[identity]
    inv = [next(j for j in range(len(elements)) if table[i][j] == one)
           for i in range(len(elements))]
    order = []
    for i in range(len(elements)):
        j, k = one, 0
        while True:
            j, k = table[j][i], k + 1
            if j == one:
                order.append(k)
                break
    return locate, table, one, inv, order


def check_a4():
    def compose(a, b):
        return tuple(a[b[i]] for i in range(4))

    def inverse(p):
        return tuple(p.index(i) for i in range(4))

    def even(p):
        return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0

    s4 = list(itertools.permutations(range(4)))
    a4 = [p for p in s4 if even(p)]
    locate, table, one, inv, orders = small_group_table(a4, compose, tuple(range(4)))
    mul = lambda a, b: table[a][b]
    pairs = [(a, b) for a in range(12) for b in range(12)
             if len(generated([a, b], one, mul)) == 12]
    pair_index = {p: i for i, p in enumerate(pairs)}
    require(len(pairs) == 96, "A4 generating pair count")
    types = collections.Counter((orders[a], orders[b], orders[inv[mul(a, b)]])
                                for a, b in pairs)
    require(types == {(3, 3, 2): 24, (3, 2, 3): 24, (2, 3, 3): 24,
                      (3, 3, 3): 24}, "A4 ordered types")

    def conjugate_element(a, s):
        return locate[compose(compose(s, a4[a]), inverse(s))]

    def conjugate_pair(p, s):
        return tuple(conjugate_element(a, s) for a in p)

    def classes(conjugators):
        unseen = set(pairs)
        result = []
        while unseen:
            p = min(unseen)
            orbit = {conjugate_pair(p, s) for s in conjugators}
            result.append(sorted(orbit))
            unseen.difference_update(orbit)
        return result

    inner_classes, automorphism_classes = classes(a4), classes(s4)
    require([len(c) for c in inner_classes] == [12] * 8, "eight free inner orbits")
    require([len(c) for c in automorphism_classes] == [24] * 4,
            "four free automorphism orbits")
    operations = [lambda a, b: (inv[a], b),
                  lambda a, b: (inv[b], inv[a]),
                  lambda a, b: (b, mul(inv[b], inv[a]))]
    generators = [bytes(pair_index[f(a, b)] for a, b in pairs) for f in operations]
    elementary = permutation_group(generators)
    require(len(elementary) == 110592, "elementary permutation group order")
    quotient_orders = []
    for partition in [inner_classes, automorphism_classes]:
        block = {pair_index[p]: i for i, orbit in enumerate(partition) for p in orbit}
        induced = []
        for g in generators:
            for orbit in partition:
                require(len({block[g[pair_index[p]]] for p in orbit}) == 1,
                        "quotient action is well defined")
            induced.append(bytes(block[g[pair_index[orbit[0]]]] for orbit in partition))
        quotient_orders.append(len(permutation_group(induced)))
    require(quotient_orders == [48, 24], "quotient image orders")

    representatives = [orbit[0] for orbit in automorphism_classes]
    qx = tuple(p[0] for p in representatives)
    qy = tuple(p[1] for p in representatives)
    qone = (one,) * 4
    qmul = lambda a, b: tuple(mul(x, y) for x, y in zip(a, b))
    qinv = lambda a: tuple(inv[x] for x in a)
    q = generated([qx, qy], qone, qmul)
    require(len(q) == 2304, "universal A4 quotient order")
    commutator = qmul(qmul(qmul(qx, qy), qinv(qx)), qinv(qy))
    conjugates = {qmul(qmul(t, commutator), qinv(t)) for t in q}
    require(len(conjugates) == 9, "commutator conjugacy class size")
    derived = generated(sorted(conjugates), qone, qmul)
    require(len(derived) == 256, "derived subgroup order")
    require(all(qmul(v, v) == qone for v in derived), "derived subgroup exponent two")
    require(all(qmul(v, w) == qmul(w, v) for v in derived for w in derived),
            "derived subgroup is abelian")

    three_cycle = next(i for i, order in enumerate(orders) if order == 3)
    conjugator = a4[three_cycle]
    diagonal = lambda z: (conjugate_element(z[0], conjugator),) + z[1:]
    require(all(diagonal(z) in q for z in q), "coordinate diagonal preserves Q")
    require(len(generated([diagonal(qx), diagonal(qy)], qone, qmul)) == len(q),
            "coordinate diagonal is an automorphism of Q")
    extended = [None] * 96
    for i, p in enumerate(representatives):
        changed = conjugate_pair(p, conjugator) if i == 0 else p
        for s in s4:
            source = pair_index[conjugate_pair(p, s)]
            target = pair_index[conjugate_pair(changed, s)]
            require(extended[source] in (None, target), "diagonal extension consistency")
            extended[source] = target
    extended = bytes(extended)
    require(len(set(extended)) == 96, "diagonal extension is a permutation")
    require(extended not in elementary, "genuine extra automorphism")
    inner_x = bytes(pair_index[(a, mul(mul(a, b), inv[a]))] for a, b in pairs)
    require(inner_x in elementary, "positive inner automorphism control")
    false_controls = [rejected(lambda: require(inner_x not in elementary,
                                              "supposed extra inner map"),
                               "an inner automorphism does not enlarge the image"),
                      rejected(lambda: require(len(pairs[:-1]) == 96,
                                              "missing pair"),
                               "deleting one pair invalidates the action domain"),
                      rejected(lambda: require(len(conjugates) == 1,
                                              "supposed central commutator"),
                               "the commutator is not central")]
    elementary_digest = hashlib.sha256(b"".join(sorted(elementary))).hexdigest()
    del elementary
    full = permutation_group(generators + [extended])
    require(len(full) == 995328, "full-image generator order")
    full_digest = hashlib.sha256(b"".join(sorted(full))).hexdigest()
    del full
    return {"group_order": 12, "generating_pairs": len(pairs),
            "triple_type_counts": {str(k): v for k, v in sorted(types.items())},
            "inner_classes": len(inner_classes), "automorphism_classes": len(automorphism_classes),
            "elementary_image_order": 110592, "quotient_orders": quotient_orders,
            "universal_quotient_order": len(q), "derived_subgroup_order": len(derived),
            "commutator_conjugacy_class_size": len(conjugates),
            "full_image_generated_order": 995328, "index": 9,
            "elementary_group_sorted_bytes_sha256": elementary_digest,
            "full_group_sorted_bytes_sha256": full_digest,
            "false_controls": false_controls}


def check_h():
    positions = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    bit = {p: k for k, p in enumerate(positions)}
    entry = lambda a, i, j: (a >> bit[i, j]) & 1

    def multiply_raw(a, b):
        result = a ^ b
        for i, j in positions:
            for k in range(i + 1, j):
                result ^= (entry(a, i, k) & entry(b, k, j)) << bit[i, j]
        return result

    elements = [a for a in range(1024)
                if entry(a, 0, 1) == entry(a, 1, 2)
                and entry(a, 2, 3) == entry(a, 3, 4)]
    locate, table, one, inv, orders = small_group_table(elements, multiply_raw, 0)
    require(len(elements) == 256, "H group order")
    require(max(orders) == 8 and all(8 % o == 0 for o in orders), "H exponent")
    mul = lambda a, b: table[a][b]
    x = locate[(1 << bit[0, 1]) | (1 << bit[1, 2])]
    y0 = locate[(1 << bit[2, 3]) | (1 << bit[3, 4])]
    y1 = locate[(1 << bit[2, 3]) | (1 << bit[3, 4]) | (1 << bit[1, 4])]
    require(len(generated([x, y0], one, mul)) == 256, "first pair generates H")
    require(len(generated([x, y1], one, mul)) == 256, "second pair generates H")
    powers = {}
    for u in [3, 5]:
        values = []
        for a in range(256):
            b = one
            for _ in range(u):
                b = mul(b, a)
            values.append(b)
        powers[u] = values
    operations = [lambda a, b: (powers[3][a], b),
                  lambda a, b: (powers[5][a], b),
                  lambda a, b: (inv[b], inv[a]),
                  lambda a, b: (b, mul(inv[b], inv[a]))]

    def orbit(seed):
        found = {seed}
        queue = collections.deque([seed])
        while queue:
            a, b = queue.popleft()
            for f in operations:
                p = f(a, b)
                if p not in found:
                    found.add(p)
                    queue.append(p)
        return found

    o0, o1 = orbit((x, y0)), orbit((x, y1))
    require(o0.isdisjoint(o1), "H elementary orbits are disjoint")
    conjugated_second = {(mul(mul(g, x), inv[g]), mul(mul(g, y1), inv[g]))
                         for g in range(256)}
    require(o0.isdisjoint(conjugated_second), "H obstruction survives inner equivalence")
    require(operations[0](x, y0) in o0, "positive elementary operation control")
    false_controls = [rejected(lambda: require((x, y0) not in o0, "self orbit"),
                               "a seed cannot obstruct its own orbit"),
                      rejected(lambda: require(len(generated([x, x], one, mul)) == 256,
                                              "repeated generator"),
                               "a repeated-generator pair does not generate H"),
                      rejected(lambda: require((x, y1) in o0, "false orbit merger"),
                               "the two witness pairs are not elementary equivalent")]
    return {"group_order": len(elements), "exponent": max(orders),
            "seed_generator_orders": [orders[x], orders[y0], orders[y1]],
            "seed_product_orders": [orders[mul(x, y0)], orders[mul(x, y1)]],
            "orbit_sizes": [len(o0), len(o1)], "orbits_disjoint": True,
            "second_simultaneous_conjugacy_class_size": len(conjugated_second),
            "false_controls": false_controls}


if __name__ == "__main__":
    print(json.dumps({"description": "Independent finite definition-based checks; abstract structure requires the accompanying proof.",
                      "A4": check_a4(), "H": check_h()}, indent=2, sort_keys=True))
