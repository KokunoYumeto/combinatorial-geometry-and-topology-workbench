#!/usr/bin/env python3
"""Definition-based independent checks; Python standard library only.

No proof or precomputed mathematical output is read. The only required files
beside this program are the two hash-identified statement packets.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
from functools import lru_cache
import hashlib
import itertools
import json
import math
from pathlib import Path
import random
import sys

PREFIX = "VOL_IV_B_COMBINATORIAL_papers_"
INPUT_HASHES = {
    PREFIX + "statement_packet.md": "ecbbce380f6ff43c7f4d553e24b1155189fcae28c539b0097f15bb4321f6526f",
    PREFIX + "coset_statement_addendum.md": "a8b818953b555ef19304ebaee1fd68355a97a75659f19ecb4c17ba429a7a5519",
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


class Group:
    def __init__(self, name, elements, operation, identity):
        self.name = name
        self.elements = tuple(elements)
        self.n = len(self.elements)
        index = {x: j for j, x in enumerate(self.elements)}
        self.e = index[identity]
        self.mul = tuple(tuple(index[operation(x, y)] for y in self.elements)
                         for x in self.elements)
        self.inv = tuple(next(y for y in range(self.n)
                              if self.mul[x][y] == self.e and self.mul[y][x] == self.e)
                         for x in range(self.n))
        self.full = (1 << self.n) - 1
        self.orders = tuple(self.order(x) for x in range(self.n))
        self.validate()

    def power(self, x, exponent):
        result = self.e
        for _ in range(exponent):
            result = self.mul[result][x]
        return result

    def order(self, x):
        result = self.e
        for exponent in range(1, self.n + 1):
            result = self.mul[result][x]
            if result == self.e:
                return exponent
        raise AssertionError("Missing finite order")

    def validate(self):
        for x in range(self.n):
            require(self.mul[self.e][x] == x == self.mul[x][self.e], "Identity")
            for y in range(self.n):
                for z in range(self.n):
                    require(self.mul[self.mul[x][y]][z] == self.mul[x][self.mul[y][z]],
                            self.name + ": associativity")

    def bits(self, mask):
        return tuple(j for j in range(self.n) if mask >> j & 1)

    def mask(self, elements):
        return sum(1 << x for x in set(elements))

    def left(self, x, mask):
        return self.mask(self.mul[x][y] for y in self.bits(mask))

    def right(self, mask, x):
        return self.mask(self.mul[y][x] for y in self.bits(mask))

    def inverse_set(self, mask):
        return self.mask(self.inv[x] for x in self.bits(mask))

    def convolution(self, f, g):
        out = [0] * self.n
        for x, fx in enumerate(f):
            if fx:
                for y, gy in enumerate(g):
                    if gy:
                        out[self.mul[x][y]] += fx * gy
        return tuple(out)

    def indicator(self, mask):
        return tuple(int(mask >> j & 1) for j in range(self.n))

    def levels(self, function):
        return frozenset(self.mask(j for j, value in enumerate(function) if value >= level)
                         for level in set(function) if level > 0)

    @lru_cache(maxsize=None)
    def indicator_product_levels(self, first, second):
        return self.levels(self.convolution(self.indicator(first), self.indicator(second)))

    def generated_subgroup(self, generators):
        steps = tuple(set(generators) | {self.inv[x] for x in generators})
        seen = {self.e}
        pending = [self.e]
        while pending:
            x = pending.pop()
            for y in steps:
                z = self.mul[x][y]
                if z not in seen:
                    seen.add(z)
                    pending.append(z)
        return self.mask(seen)

    def subgroups(self):
        initial = 1 << self.e
        seen = {initial}
        pending = [initial]
        while pending:
            subgroup = pending.pop()
            base = self.bits(subgroup)
            for x in range(self.n):
                if not subgroup >> x & 1:
                    generated = self.generated_subgroup(base + (x,))
                    if generated not in seen:
                        seen.add(generated)
                        pending.append(generated)
        return sorted(seen, key=lambda x: (x.bit_count(), x))

    def normalizer(self, subgroup):
        return tuple(x for x in range(self.n)
                     if self.right(self.left(x, subgroup), self.inv[x]) == subgroup)


def cyclic(n):
    return Group("C" + str(n), range(n), lambda a, b: (a + b) % n, 0)


def elementary_two(rank):
    return Group("C2^" + str(rank), range(1 << rank), lambda a, b: a ^ b, 0)


def dihedral(rotation_order):
    elements = list(itertools.product(range(rotation_order), range(2)))
    def product(a, b):
        return ((a[0] + (-1 if a[1] else 1) * b[0]) % rotation_order,
                (a[1] + b[1]) % 2)
    return Group("D" + str(2 * rotation_order), elements, product, (0, 0))


def quaternion():
    # Positive basis 1, i, j, k, each accompanied by an independent sign.
    basis = (
        ((0, 0), (0, 1), (0, 2), (0, 3)),
        ((0, 1), (1, 0), (0, 3), (1, 2)),
        ((0, 2), (1, 3), (1, 0), (0, 1)),
        ((0, 3), (0, 2), (1, 1), (1, 0)),
    )
    def product(a, b):
        flip, unit = basis[a[1]][b[1]]
        return (a[0] ^ b[0] ^ flip, unit)
    return Group("Q8", itertools.product(range(2), range(4)), product, (0, 0))


def alternating_four():
    def parity(p):
        return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2
    elements = [p for p in itertools.permutations(range(4)) if not parity(p)]
    return Group("A4", elements, lambda p, q: tuple(p[q[j]] for j in range(4)), tuple(range(4)))


def direct_product(first, second, name):
    return Group(name, itertools.product(range(first.n), range(second.n)),
                 lambda a, b: (first.mul[a[0]][b[0]], second.mul[a[1]][b[1]]),
                 (first.e, second.e))


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def partial_sums(profile):
    out = []
    value = 0
    for x in sorted(profile, reverse=True):
        value += x
        out.append(value)
    return tuple(out)


def weakly_below(first, second):
    return all(x <= y for x, y in zip(partial_sums(first), partial_sums(second)))


def expected_profile(n, m, overlap, alpha, beta):
    values = ([alpha + beta] * overlap + [alpha] * (m - overlap)
              + [beta] * (m - overlap))
    require(len(values) <= n, "An asserted profile does not fit the group")
    return tuple(values + [0] * (n - len(values)))


def orbit_segment_count(group, occupied, displacement):
    """Count components by graph traversal, not by the overlap formula."""
    unseen = set(range(group.n))
    count = 0
    full_orbits = 0
    while unseen:
        start = min(unseen)
        orbit = set()
        x = start
        while x not in orbit:
            orbit.add(x)
            unseen.remove(x)
            x = group.mul[x][displacement]
        active = {x for x in orbit if occupied >> x & 1}
        if active == orbit:
            full_orbits += 1
            continue
        while active:
            count += 1
            component = [active.pop()]
            while component:
                x = component.pop()
                for y in (group.mul[x][displacement], group.mul[x][group.inv[displacement]]):
                    if y in active:
                        active.remove(y)
                        component.append(y)
    return count, full_orbits


def weighted_exhaustion(groups):
    weights = ((1, 1), (3, 1), (3, 2))
    summary = []
    total_cases = total_profiles = 0
    for group in groups:
        observed_overlap = [-1] * (group.n + 1)
        distinct_profiles = {(m, w): set() for m in range(1, group.n + 1) for w in weights}
        orbit_cases = 0
        for occupied in range(1, group.full + 1):
            m = occupied.bit_count()
            f = group.indicator(occupied)
            for d in range(group.n):
                if d == group.e:
                    continue
                overlap = (occupied & group.right(occupied, d)).bit_count()
                observed_overlap[m] = max(observed_overlap[m], overlap)
                components, full_count = orbit_segment_count(group, occupied, d)
                require(m - overlap == components,
                        (group.name, "defect", occupied, d, overlap, components))
                require((overlap == m) == (components == 0), "Whole-orbit equality")
                require((overlap == m - 1) == (components == 1), "One-segment equality")
                orbit_cases += 1
                for alpha, beta in weights:
                    g = [0] * group.n
                    g[group.e] = alpha
                    g[d] = beta
                    actual = tuple(sorted(group.convolution(f, g), reverse=True))
                    expected = expected_profile(group.n, m, overlap, alpha, beta)
                    require(actual == expected,
                            (group.name, "literal weighted profile", occupied, d, alpha, beta))
                    distinct_profiles[m, (alpha, beta)].add((overlap, actual))
                    total_profiles += 1
        expected_maxima = []
        for m in range(1, group.n + 1):
            prime_torsion = any(is_prime(order) and m % order == 0 for order in group.orders)
            expected_max = m if prime_torsion else m - 1
            require(expected_max == (m if math.gcd(m, group.n) > 1 else m - 1),
                    (group.name, "finite gcd formulation", m))
            require(observed_overlap[m] == expected_max,
                    (group.name, "maximum overlap", m, observed_overlap[m], expected_max))
            expected_maxima.append(expected_max)
            for alpha, beta in weights:
                records = distinct_profiles[m, (alpha, beta)]
                componentwise_maxima = tuple(max(partial_sums(p)[k] for _, p in records)
                                            for k in range(group.n))
                maximum = expected_profile(group.n, m, expected_max, alpha, beta)
                require(partial_sums(maximum) == componentwise_maxima,
                        (group.name, "common majorization maximum", m, alpha, beta))
                for overlap, actual in records:
                    is_maximum = partial_sums(actual) == componentwise_maxima
                    require(is_maximum == (overlap == expected_max),
                            (group.name, "extremality classification", m, overlap, alpha, beta))
                    if overlap < expected_max:
                        gap = partial_sums(maximum)[overlap] - partial_sums(actual)[overlap]
                        require(gap >= beta, "Strict positive-weight failure witness")
        zero = (0,) * group.n
        require(group.convolution(zero, tuple(range(group.n))) == zero, "m=0")
        total_cases += orbit_cases
        summary.append({"group": group.name, "order": group.n,
                        "occupied_set_displacement_cases": orbit_cases,
                        "maxima_by_m": expected_maxima})
        print("Weighted exhaustive:", group.name, orbit_cases, "set/displacement cases", flush=True)
    return {"groups": summary, "set_displacement_cases": total_cases,
            "literal_weighted_convolutions": total_profiles, "weights": weights}


def random_bounded_vector(rng, n, cap, total_cap):
    target = rng.randrange(total_cap + 1)
    vector = [0] * n
    while target:
        available = [j for j in range(n) if vector[j] < cap]
        j = rng.choice(available)
        amount = rng.randint(1, min(cap - vector[j], target))
        vector[j] += amount
        target -= amount
    return tuple(vector)


def weak_replacement_checks(groups):
    rng = random.Random(20261202)
    cases = 0
    for group in groups:
        if group.n > 8:
            continue
        for m in range(1, group.n + 1):
            maximum_overlap = m if math.gcd(m, group.n) > 1 else m - 1
            for alpha, beta in ((1, 1), (3, 1), (3, 2), (3, 0)):
                maximum = (tuple(alpha if j < m else 0 for j in range(group.n)) if beta == 0
                           else expected_profile(group.n, m, maximum_overlap, alpha, beta))
                scaled_maximum = tuple(100 * x for x in maximum)
                for _ in range(60):
                    f = random_bounded_vector(rng, group.n, 10, 10 * m)
                    g = random_bounded_vector(rng, group.n, 10 * alpha, 10 * (alpha + beta))
                    require(max(f) <= 10 and sum(f) <= 10 * m, "f hypothesis")
                    require(max(g) <= 10 * alpha and sum(g) <= 10 * (alpha + beta), "g hypothesis")
                    actual = group.convolution(f, g)
                    require(weakly_below(actual, scaled_maximum),
                            (group.name, "weak replacement", m, alpha, beta, f, g))
                    cases += 1
    return {"seed": 20261202, "denominator_each_input": 10,
            "cases": cases, "includes_zero_beta": True}


def infinite_cyclic_checks():
    universe = tuple(range(-4, 5))
    cases = 0
    for mask in range(1, 1 << len(universe)):
        occupied = {universe[j] for j in range(len(universe)) if mask >> j & 1}
        for d in (-3, -2, -1, 1, 2, 3):
            overlap = len(occupied & {x + d for x in occupied})
            remaining = set(occupied)
            components = 0
            while remaining:
                components += 1
                pending = [remaining.pop()]
                while pending:
                    x = pending.pop()
                    for y in (x - d, x + d):
                        if y in remaining:
                            remaining.remove(y)
                            pending.append(y)
            require(len(occupied) - overlap == components, "Z exact defect")
            ordered = sorted(occupied, reverse=d < 0)
            progression = all(ordered[j + 1] - ordered[j] == d for j in range(len(ordered) - 1))
            require((components == 1) == progression, "Z inverse equality")
            cases += 1
    return {"window": [-4, 4], "displacements": [-3, -2, -1, 1, 2, 3], "cases": cases}


def comparable(first, second):
    return first & second in (first, second)


def chain(sets):
    return all(comparable(a, b) for a, b in itertools.combinations(sets, 2))


def grading_checks(groups):
    summary = []
    totals = Counter()
    for group in groups:
        group_counts = Counter()
        subgroups = group.subgroups()
        for subgroup in subgroups:
            size = subgroup.bit_count()
            if size == group.n:
                continue
            normalizer = group.normalizer(subgroup)
            nonnormal = len(normalizer) < group.n
            for v in normalizer:
                coset = group.left(v, subgroup)
                target_mask = group.full ^ coset
                target = group.indicator(target_mask)
                powers = [None, target]
                for exponent in range(2, 18):
                    powers.append(group.convolution(powers[-1], target))
                for r in range(1, 9):
                    qr_trivial = bool(subgroup >> group.power(v, r) & 1)
                    q2r_trivial = bool(subgroup >> group.power(v, 2 * r) & 1)
                    criterion = qr_trivial if r % 2 == 0 else (q2r_trivial and not qr_trivial)
                    forced = [set() for _ in range(r)]
                    for exponent in range(1, 2 * r + 2):
                        forced[exponent % r].update(group.levels(powers[exponent]))
                    compatible = all(chain(family) for family in forced)
                    require(compatible == criterion,
                            (group.name, "local power compatibility", subgroup, v, r))
                    group_counts["cases"] += 1
                    group_counts["index_two_cases"] += int(group.n == 2 * size)
                    group_counts["nonnormal_subgroup_cases"] += int(nonnormal)
                    if not criterion:
                        group_counts["false_grading_controls"] += 1
                        continue
                    group_counts["true_grading_controls"] += 1
                    # The construction is extracted from literal powers, not the proof formula.
                    families = [set(family) | {group.full} for family in forced]
                    require(all(len(family) <= 3 for family in families), "At most three generators")
                    require(target_mask in families[1 % r], "Target in label one")
                    for i in range(r):
                        for j in range(r):
                            target_family = families[(i + j) % r]
                            for a in families[i]:
                                for b in families[j]:
                                    require(group.indicator_product_levels(a, b) <= target_family,
                                            (group.name, "cone closure", subgroup, v, r, i, j, a, b))
                                    group_counts["generator_product_checks"] += 1
                            has_alignment = any(chain(families[i] | {group.left(t, b) for b in families[j]})
                                                for t in range(group.n))
                            require(has_alignment,
                                    (group.name, "left translation alignment", subgroup, v, r, i, j))
                            group_counts["alignment_checks"] += 1
                    lift_coset = group.left(group.power(v, 2), subgroup)
                    quotient_lifts = {h for h in group.bits(lift_coset) if group.power(h, r) == group.e}
                    literal_reflection_lifts = {
                        h for h in range(group.n)
                        if group.power(h, r) == group.e
                        and group.left(h, group.inverse_set(target_mask)) == target_mask
                    }
                    require(quotient_lifts == literal_reflection_lifts,
                            (group.name, "exact reflection lift necessity", subgroup, v, r))
                    if not quotient_lifts:
                        group_counts["grading_without_reflection_lift"] += 1
                    for h in quotient_lifts:
                        for j, family in enumerate(families):
                            hj = group.power(h, j)
                            for a in family:
                                require(group.left(hj, group.inverse_set(a)) == a,
                                        (group.name, "all-generator reflection", subgroup, v, r, h, j, a))
                                group_counts["reflection_generator_checks"] += 1
                    if nonnormal:
                        group_counts["nonnormal_true_controls"] += 1
        totals.update(group_counts)
        summary.append({"group": group.name, "order": group.n,
                        "subgroups": len(subgroups), **dict(sorted(group_counts.items()))})
        print("Grading exhaustive:", group.name, group_counts["cases"], "K/v/r cases", flush=True)
    return {"r_values": list(range(1, 9)), "groups": summary, "totals": dict(sorted(totals.items()))}


def explicit_controls():
    c5 = cyclic(5)
    alpha, beta = 3, 1
    separated = c5.mask((0, 2))
    adjacent = c5.mask((0, 1))
    g = (3, 1, 0, 0, 0)
    bad = tuple(sorted(c5.convolution(c5.indicator(separated), g), reverse=True))
    good = tuple(sorted(c5.convolution(c5.indicator(adjacent), g), reverse=True))
    require(bad == (3, 3, 1, 1, 0) and good == (4, 3, 1, 0, 0), "C5 strict false control")
    require(weakly_below(bad, good) and not weakly_below(good, bad), "C5 direction control")
    c6 = cyclic(6)
    interval = c6.convolution(c6.indicator(c6.mask((0, 1))), (3, 1, 0, 0, 0, 0))
    subgroup_max = c6.convolution(c6.indicator(c6.mask((0, 3))), (3, 0, 0, 1, 0, 0))
    require(weakly_below(interval, subgroup_max) and not weakly_below(subgroup_max, interval),
            "Fixed displacement optimum need not be global")
    c9 = cyclic(9)
    subgroup = c9.mask((0, 3, 6))
    coset = c9.left(1, subgroup)
    target = c9.indicator(c9.full ^ coset)
    power = target
    families = [set((c9.full,)) for _ in range(6)]
    for exponent in range(1, 13):
        if exponent > 1:
            power = c9.convolution(power, target)
        families[exponent % 6].update(c9.levels(power))
    require(all(chain(family) for family in families), "C9 quotient grading true")
    for i in range(6):
        for j in range(6):
            for a in families[i]:
                for b in families[j]:
                    require(c9.indicator_product_levels(a, b) <= families[(i + j) % 6], "C9 closure")
    lift_coset = c9.bits(c9.left(2, subgroup))
    require(lift_coset == (2, 5, 8), "C9 lift coset")
    require(all(c9.power(h, 6) != c9.e for h in lift_coset), "C9 reflection false")
    d8 = dihedral(4)
    k = d8.mask(d8.elements.index(x) for x in ((0, 0), (0, 1)))
    v = d8.elements.index((2, 0))
    require(len(d8.normalizer(k)) < d8.n and v in d8.normalizer(k), "D8 nonnormal control")
    require(not k >> v & 1 and k >> d8.power(v, 2) & 1, "D8 involution quotient")
    return {
        "weighted_strict_failure_C5": {"nonextremal": bad, "maximum": good},
        "fixed_displacement_failure_C6": {
            "interval": sorted(interval, reverse=True), "global_maximum": sorted(subgroup_max, reverse=True)},
        "C9_grading_without_homomorphism": {
            "K": [0, 3, 6], "v": 1, "r": 6, "lift_coset": lift_coset,
            "sixfold_lift_powers": [c9.elements[c9.power(h, 6)] for h in lift_coset],
            "families": [[list(c9.bits(a)) for a in sorted(family)] for family in families]},
        "D8_nonnormal_true_control": {
            "K": [d8.elements[x] for x in d8.bits(k)], "v": d8.elements[v], "r": 1,
            "normalizer_order": len(d8.normalizer(k))},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    actual_hashes = {}
    for name, expected in INPUT_HASHES.items():
        actual = hashlib.sha256((args.inputs / name).read_bytes()).hexdigest()
        require(actual == expected, "Statement packet hash mismatch: " + name)
        actual_hashes[name] = actual
    groups = [cyclic(n) for n in range(2, 13)]
    groups += [elementary_two(2), elementary_two(3), dihedral(3), dihedral(4),
               dihedral(5), dihedral(6), quaternion(), alternating_four()]
    larger = direct_product(dihedral(3), cyclic(3), "S3xC3")
    results = {
        "status": "PASS",
        "model": "GPT-6 Astra Pro (OpenAI)",
        "date": "2026-12-02",
        "separate_reasoning_effort": "not exposed",
        "independence": "same-model statement-only reconstruction; no human or formal check",
        "input_sha256": actual_hashes,
        "group_tables": [{"name": g.name, "order": g.n, "associativity_exhaustively_checked": True}
                         for g in groups + [larger]],
        "weighted_exhaustion": weighted_exhaustion(groups),
        "weak_replacement_samples": weak_replacement_checks(groups),
        "infinite_cyclic_finite_window": infinite_cyclic_checks(),
        "grading_exhaustion": grading_checks(groups + [larger]),
        "explicit_true_false_controls": explicit_controls(),
        "limitations": [
            "Finite verification supports but does not replace the independently written general proofs.",
            "Arbitrary graded chain systems are not enumerated; forced power compatibility, literal closure, alignment, and every possible reflection lift are checked.",
            "Weak-majorization interior cases are deterministic samples; the proof covers all real-valued replacements.",
            "The infinite cyclic calculation uses a finite window; infinite groups are covered by the proof.",
        ],
    }
    args.output.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    print("PASS: all independent assertions, true/false controls, and replay checks completed.", flush=True)
    print("Weighted literal convolutions:", results["weighted_exhaustion"]["literal_weighted_convolutions"])
    print("Weak replacement samples:", results["weak_replacement_samples"]["cases"])
    print("Grading cases:", results["grading_exhaustion"]["totals"]["cases"])
    print("Output SHA-256:", hashlib.sha256(args.output.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
