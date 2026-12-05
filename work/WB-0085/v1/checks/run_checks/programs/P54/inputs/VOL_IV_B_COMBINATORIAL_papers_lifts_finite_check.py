#!/usr/bin/env python3
"""Definition-first finite checks for the signed Latin factorization packet.

Uses only Python's standard library. No project inputs or mathematical source
files are read. The factorization equations are solved over F_2 directly.
"""

import argparse
from collections import Counter
import itertools
import json
from pathlib import Path


def latin_squares(n):
    permutations = list(itertools.permutations(range(n)))
    rows = []
    used = [set() for _ in range(n)]

    def extend():
        if len(rows) == n:
            yield tuple(rows)
            return
        for row in permutations:
            if any(row[j] in used[j] for j in range(n)):
                continue
            rows.append(row)
            for j in range(n):
                used[j].add(row[j])
            yield from extend()
            for j in range(n):
                used[j].remove(row[j])
            rows.pop()

    yield from extend()


def is_three_net(relation, n):
    pairs = list(itertools.combinations(range(3), 2))
    expected = set(itertools.product(range(n), repeat=2))
    return bool(relation) and all(
        Counter((triple[a], triple[b]) for triple in relation) ==
        Counter({pair: 1 for pair in expected})
        for a, b in pairs)


def equations(n, relation, on_relation_only=False):
    m = 3 * n * n
    result = []
    for i, j, k in itertools.product(range(n), repeat=3):
        on = (i, j, k) in relation
        if on_relation_only and not on:
            continue
        row = (1 << (i * n + j))
        row |= 1 << (n * n + j * n + k)
        row |= 1 << (2 * n * n + k * n + i)
        if not on:
            row |= 1 << m
        result.append(row)
    return m, result


def solve_binary(m, rows):
    mask = (1 << m) - 1
    echelon = {}
    for original in rows:
        row = original
        while row & mask:
            pivot = ((row & mask) & -(row & mask)).bit_length() - 1
            if pivot in echelon:
                row ^= echelon[pivot]
            else:
                echelon[pivot] = row
                break
        if not row & mask and (row >> m) & 1:
            return None

    def back_substitute(seed, homogeneous):
        answer = seed
        for pivot in sorted(echelon, reverse=True):
            row = echelon[pivot]
            rhs = 0 if homogeneous else (row >> m) & 1
            value = rhs ^ ((row & mask & answer).bit_count() & 1)
            if value:
                answer |= 1 << pivot
        return answer

    particular = back_substitute(0, False)
    free = [j for j in range(m) if j not in echelon]
    kernel_basis = [back_substitute(1 << j, True) for j in free]
    assert all(((row & mask & particular).bit_count() & 1) == ((row >> m) & 1)
               for row in rows)
    assert all(not ((row & mask & vector).bit_count() & 1)
               for row in rows for vector in kernel_basis)
    return particular, kernel_basis, len(echelon)


def span(basis):
    elements = {0}
    for vector in basis:
        elements |= {old ^ vector for old in tuple(elements)}
    return elements


def relation_of(square):
    return {(i, j, square[i][j]) for i in range(len(square)) for j in range(len(square))}


def isotopes_of_xor(n):
    assert n in (1, 2, 4)
    permutations = list(itertools.permutations(range(n)))
    return {
        tuple(tuple(symbols[rows[i] ^ columns[j]] for j in range(n))
              for i in range(n))
        for rows, columns, symbols in itertools.product(permutations, repeat=3)
    }


def gauge_vector(n, signs):
    answer = 0
    for i, j in itertools.product(range(n), repeat=2):
        if ((signs >> i) ^ (signs >> (n + j))) & 1:
            answer |= 1 << (i * n + j)
    for j, k in itertools.product(range(n), repeat=2):
        if ((signs >> (n + j)) ^ (signs >> (2 * n + k))) & 1:
            answer |= 1 << (n * n + j * n + k)
    for k, i in itertools.product(range(n), repeat=2):
        if ((signs >> (2 * n + k)) ^ (signs >> i)) & 1:
            answer |= 1 << (2 * n * n + k * n + i)
    return answer


def first_odd_box(n, relation):
    for rows, columns, symbols in itertools.product(
            itertools.combinations(range(n), 2), repeat=3):
        count = sum((i, j, k) in relation
                    for i, j, k in itertools.product(rows, columns, symbols))
        if count % 2:
            return {"rows": rows, "columns": columns, "symbols": symbols,
                    "relation_points_in_box": count}
    return None


def run():
    exhaustive = []
    for n in (1, 2, 3, 4):
        squares = list(latin_squares(n))
        accepted = set()
        nullities = set()
        for square in squares:
            relation = relation_of(square)
            assert is_three_net(relation, n)
            m, rows = equations(n, relation)
            solution = solve_binary(m, rows)
            if solution is not None:
                accepted.add(square)
                nullities.add(len(solution[1]))
        xor_isotopes = isotopes_of_xor(n) if n in (1, 2, 4) else set()
        assert accepted == xor_isotopes
        exhaustive.append({"order": n, "literal_latin_squares": len(squares),
                           "factorizable_squares": len(accepted),
                           "separately_enumerated_xor_isotopes": len(xor_isotopes),
                           "sets_equal": True, "solution_nullities": sorted(nullities)})

    gauge_results = []
    for n in (1, 2, 4):
        square = tuple(tuple(i ^ j for j in range(n)) for i in range(n))
        m, rows = equations(n, relation_of(square))
        particular, kernel_basis, rank = solve_binary(m, rows)
        kernel = span(kernel_basis)
        images = Counter(gauge_vector(n, signs) for signs in range(1 << (3 * n)))
        assert set(images) == kernel
        assert set(images.values()) == {2}
        gauge_results.append({"order": n, "linear_system_rank": rank,
                              "kernel_dimension": len(kernel_basis),
                              "factorizations": len(kernel), "gauge_fiber_sizes": [2],
                              "gauge_image_equals_entire_kernel": True})

    # A nonidentity quotient automorphism of the order-four XOR net:
    # phi_0(i)=i xor 1, phi_1(j)=j, phi_2(k)=k xor 1.
    n = 4
    square = tuple(tuple(i ^ j for j in range(n)) for i in range(n))
    relation = relation_of(square)
    m, rows = equations(n, relation)
    particular, kernel_basis, _ = solve_binary(m, rows)
    target = particular ^ kernel_basis[-1]
    phi0, phi1, phi2 = (lambda i: i ^ 1), (lambda j: j), (lambda k: k ^ 1)
    assert {(phi0(i), phi1(j), phi2(k)) for i, j, k in relation} == relation
    pullback = 0
    for i, j in itertools.product(range(n), repeat=2):
        if (target >> (phi0(i) * n + phi1(j))) & 1:
            pullback |= 1 << (i * n + j)
    for j, k in itertools.product(range(n), repeat=2):
        if (target >> (n * n + phi1(j) * n + phi2(k))) & 1:
            pullback |= 1 << (n * n + j * n + k)
    for k, i in itertools.product(range(n), repeat=2):
        if (target >> (2 * n * n + phi2(k) * n + phi0(i))) & 1:
            pullback |= 1 << (2 * n * n + k * n + i)
    lifts = [signs for signs in range(1 << (3 * n))
             if gauge_vector(n, signs) == particular ^ pullback]
    assert len(lifts) == 2 and lifts[0] ^ lifts[1] == (1 << (3 * n)) - 1

    # Rejection controls: order alone is insufficient, and d=3 fails.
    rejected = []
    for name, n, operation in (
            ("cyclic_order_3", 3, lambda i, j: (i + j) % 3),
            ("cyclic_order_4", 4, lambda i, j: (i + j) % 4),
            ("xor_order_8", 8, lambda i, j: i ^ j)):
        relation = {(i, j, operation(i, j)) for i, j in itertools.product(range(n), repeat=2)}
        assert is_three_net(relation, n)
        m, rows = equations(n, relation)
        assert solve_binary(m, rows) is None
        obstruction = first_odd_box(n, relation)
        assert obstruction is not None
        rejected.append({"name": name, "factorizable": False,
                         "explicit_odd_box": obstruction})

    # Deliberately false relaxation: require the product only on Gamma.
    n = 2
    relation = {(i, j, i ^ j) for i, j in itertools.product(range(n), repeat=2)}
    m, complete_rows = equations(n, relation)
    complete = solve_binary(m, complete_rows)
    _, restricted_rows = equations(n, relation, on_relation_only=True)
    restricted = solve_binary(m, restricted_rows)
    assert len(restricted[1]) > len(complete[1])

    # Deliberately false relaxation: remove the Latin condition.
    n = 3
    complete_relation = set(itertools.product(range(n), repeat=3))
    m, rows = equations(n, complete_relation)
    assert not is_three_net(complete_relation, n)
    assert solve_binary(m, rows) is not None

    return {
        "status": "PASS",
        "construction": "all labeled Latin squares through order four; literal F2 factor equations",
        "exhaustive_classification": exhaustive,
        "gauge_checks": gauge_results,
        "nonidentity_quotient_isomorphism_lifts": {"order": 4, "number_of_lifts": len(lifts),
                                                "lifts_differ_by_global_flip": True},
        "rejection_controls": rejected,
        "deliberately_false_relaxations": {
            "constraints_only_on_Gamma": {"complete_solution_dimension": len(complete[1]),
                                        "restricted_solution_dimension": len(restricted[1])},
            "omit_Latin_condition": {"order": 3, "factorizable": True, "three_net": False}},
        "scope_limit": "Finite evidence only; exclusion of initially infinite nets is proved in the written argument.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(run(), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
