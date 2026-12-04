#!/usr/bin/env python3
"""Definition-based exact checks, 2 December 2026.

Author: GPT-6 Astra (ChatGPT Pro mode; separate effort not exposed).
Python standard library only. Run in an empty directory containing this file:
    python VOL_IV_B_COMBINATORIAL_papers_check_convolution.py
The JSON written to stdout is deterministic. No attached or external file is read.
Finite computations corroborate the separately written proofs; they do not prove
the statements for arbitrary groups, orders, or real weak-majorization inputs.
"""
import itertools as it
import json
import math
from fractions import Fraction


class Group:
    def __init__(self, name, elements, operation):
        self.name = name
        self.elements = tuple(elements)
        self.n = len(self.elements)
        lookup = {x: j for j, x in enumerate(self.elements)}
        self.mul = [[lookup[operation(x, y)] for y in self.elements]
                    for x in self.elements]
        self.e = next(x for x in range(self.n)
                      if all(self.mul[x][y] == y == self.mul[y][x]
                             for y in range(self.n)))
        self.inv = [next(y for y in range(self.n)
                         if self.mul[x][y] == self.e == self.mul[y][x])
                    for x in range(self.n)]
        assert all(self.mul[self.mul[x][y]][z] == self.mul[x][self.mul[y][z]]
                   for x in range(self.n) for y in range(self.n)
                   for z in range(self.n))

    def power(self, x, k):
        out = self.e
        for _ in range(k):
            out = self.mul[out][x]
        return out

    def order(self, x):
        return next(k for k in range(1, self.n + 1) if self.power(x, k) == self.e)

    def indicator(self, a):
        return tuple(int(x in a) for x in range(self.n))

    def convolution(self, f, g):
        # Count ordered products directly; no overlap or power identity is used.
        out = [0] * self.n
        for x, u in enumerate(f):
            if u:
                for y, v in enumerate(g):
                    if v:
                        out[self.mul[x][y]] += u * v
        return tuple(out)


def cyclic(n):
    return Group('C' + str(n), range(n), lambda a, b: (a + b) % n)


def product(moduli):
    return Group('x'.join('C' + str(n) for n in moduli),
                 it.product(*(range(n) for n in moduli)),
                 lambda a, b: tuple((x + y) % n
                                    for x, y, n in zip(a, b, moduli)))


def symmetric3():
    return Group('S3', it.permutations(range(3)),
                 lambda a, b: tuple(a[b[j]] for j in range(3)))


def dihedral4():
    return Group('D8', it.product(range(4), range(2)),
                 lambda a, b: ((a[0] + (-1) ** a[1] * b[0]) % 4,
                               (a[1] + b[1]) % 2))


def quaternion():
    t = {(0, j): (1, j) for j in range(4)}
    t.update({(j, 0): (1, j) for j in range(4)})
    t.update({(j, j): (-1, 0) for j in range(1, 4)})
    for x, y, z in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
        t[x, y] = (1, z)
        t[y, x] = (-1, z)
    return Group('Q8', it.product((1, -1), range(4)),
                 lambda a, b: (a[0] * b[0] * t[a[1], b[1]][0],
                               t[a[1], b[1]][1]))


def profile(f):
    return tuple(sorted(f, reverse=True))


def partials(f):
    return tuple(it.accumulate(profile(f)))


def majorized(f, g):
    return all(a <= b for a, b in zip(partials(f), partials(g)))


def subsets(n):
    return [frozenset(j for j in range(n) if mask & (1 << j))
            for mask in range(1 << n)]


def levels(f):
    return {frozenset(j for j, v in enumerate(f) if v >= threshold)
            for threshold in set(f) if threshold > 0}


def is_chain(family):
    return all(a <= b or b <= a for a, b in it.combinations(family, 2))


def interval_families(n):
    out = []
    for label in range(2 * n):
        fam = {frozenset(range(n))}
        for length in range(1, n):
            if (length - label - 1) % 2 == 0:
                start = (label - length + 1) // 2
                fam.add(frozenset((start + j) % n for j in range(length)))
        out.append(fam)
    return out


def check_core(g, families, rho):
    count = 0
    labels = len(families)
    for a, fam in enumerate(families):
        assert is_chain(fam)
        for aset in fam:
            assert {g.mul[rho[a]][g.inv[x]] for x in aset} == set(aset)
        for b, other in enumerate(families):
            assert any(is_chain(fam | {frozenset(g.mul[t][x] for x in s)
                                       for s in other}) for t in range(g.n))
            for aset in fam:
                for bset in other:
                    out = g.convolution(g.indicator(aset), g.indicator(bset))
                    assert levels(out) <= families[(a + b) % labels]
                    count += 1
    return count


def two_point_checks(groups):
    records = []
    total = 0
    for g in groups:
        sets = subsets(g.n)
        groupcount = 0
        maxima = {}
        observed = []
        for weights in ((1, 1), (3, 1), (4, 3)):
            alpha, beta = weights
            for aset in sets:
                m = len(aset)
                f = g.indicator(aset)
                for b, c in it.permutations(range(g.n), 2):
                    h = [0] * g.n
                    h[b], h[c] = weights
                    out = g.convolution(f, h)
                    d = g.mul[c][g.inv[b]]
                    translated = {g.mul[x][d] for x in aset}
                    r = len(aset & translated)
                    expected = ((alpha + beta,) * r + (alpha,) * (m - r)
                                + (beta,) * (m - r))
                    expected += (0,) * (g.n - len(expected))
                    assert profile(out) == expected
                    # The count of occupied directed segments is derived from
                    # the graph boundary; it is not read from the profile.
                    boundary = sum(g.mul[x][d] not in aset for x in aset)
                    assert boundary == m - r
                    key = (weights, m)
                    sums = partials(out)
                    maxima[key] = tuple(max(x, y) for x, y in
                                        zip(maxima.get(key, (0,) * g.n), sums))
                    observed.append((key, sums, r))
                    groupcount += 1
        for key, sums, r in observed:
            weights, m = key
            dmax = 0 if m == 0 else m if math.gcd(m, g.n) > 1 else m - 1
            assert (sums == maxima[key]) == (r == dmax)
        records.append({'group': g.name, 'ordered_weighted_support_pairs': groupcount,
                        'global_profile_maxima_checked': len(maxima)})
        total += groupcount
    return {'groups': records, 'total_ordered_weighted_support_pairs': total}


def parity_checks(groups):
    tested = positive = coreproducts = 0
    for g in groups:
        if g.n < 3:
            continue
        whole = frozenset(range(g.n))
        for v in range(g.n):
            f = g.indicator(whole - {v})
            for r in range(1, 2 * g.n + 1):
                powers = [g.indicator({g.e})]
                family = [set() for _ in range(r)]
                for k in range(1, 3 * r + 1):
                    powers.append(g.convolution(powers[-1], f))
                    family[k % r] |= levels(powers[-1])
                compatible = all(is_chain(c) for c in family)
                t = g.power(v, r)
                predicted = (t == g.e) if r % 2 == 0 else (
                    t != g.e and g.mul[t][t] == g.e)
                assert compatible == predicted
                tested += 1
                if predicted:
                    positive += 1
                    if r % 2 == 0:
                        families = [{whole, (frozenset({g.power(v, j)})
                                              if j % 2 == 0 else
                                              whole - {g.power(v, j)})}
                                    for j in range(r)]
                    else:
                        families = []
                        for j in range(r):
                            s = g.power(v, j + r * (j % 2))
                            families.append({whole, frozenset({s}),
                                             whole - {g.mul[s][t]}})
                    assert whole - {v} in families[1 % r]
                    rho = [g.power(v, 2 * j) for j in range(r)]
                    coreproducts += check_core(g, families, rho)
    return {'finite_label_cases': tested, 'positive_constructions': positive,
            'generator_products_in_positive_constructions': coreproducts}


def interval_checks():
    records = []
    for n in range(2, 13):
        g = cyclic(n)
        fam = interval_families(n)
        products = check_core(g, fam, [j % n for j in range(2 * n)])
        assert set().union(*(set(map(len, x)) for x in fam)) == set(range(1, n + 1))
        if n % 2 == 0:
            assert all({frozenset((x + n // 2) % n for x in a) for a in fam[k]}
                       == fam[(k + n) % (2 * n)] for k in range(2 * n))
        extremal = None
        if n <= 8:
            ss = subsets(n)
            targets = {(a, b): g.convolution(g.indicator(range(a)),
                                            g.indicator(range(b)))
                       for a in range(n + 1) for b in range(n + 1)}
            extremal = all(majorized(g.convolution(g.indicator(a), g.indicator(b)),
                                    targets[len(a), len(b)])
                           for a in ss for b in ss)
            prime = all(n % d for d in range(2, n))
            assert extremal == prime
        records.append({'N': n, 'generator_products': products,
                        'all_indicator_pairs_extremal': extremal})
    return records


def complements_and_controls():
    results = {}
    # Complementation identity and its majorization consequence are tested from
    # complete pair profiles, not from already postulated extremality decisions.
    cases = 0
    for g in (cyclic(4), cyclic(5), symmetric3(), product((2, 2, 2))):
        ss = subsets(g.n)
        universe = frozenset(range(g.n))
        envelopes = {}
        records = []
        for a in ss:
            for b in ss:
                u = g.convolution(g.indicator(a), g.indicator(b))
                v = g.convolution(g.indicator(universe - a), g.indicator(b))
                assert v == tuple(len(b) - z for z in u)
                key = (len(a), len(b))
                p = partials(u)
                envelopes[key] = tuple(max(x, y) for x, y in
                                       zip(envelopes.get(key, (0,) * g.n), p))
                records.append((key, p, partials(v)))
                cases += 1
        for (m, n), a, b in records:
            assert (a == envelopes[m, n]) == (b == envelopes[g.n - m, n])
    results['complement_pair_cases'] = cases
    g = cyclic(4)
    f = g.indicator({0, 1})
    h = g.indicator({0, 2})
    f2, h2 = g.convolution(f, f), g.convolution(h, h)
    assert max(f2) == max(h2) == 2  # Positive peak-control.
    assert not majorized(h2, f2)  # False full-majorization implication.
    assert max(g.convolution(h2, h)) == 4 > 3 == max(g.convolution(f2, f))
    results['peak_does_not_imply_majorization'] = {'positive_peak': 2,
        'f_square': f2, 'h_square': h2, 'false_claim_rejected': True}
    # Published intermediate sentence is false, whereas its intended lemma is true.
    a, b = (1, 0, 0), (0, 1, 0)
    s = tuple(x + y for x, y in zip(a, b))
    assert profile(s)[1] > profile(a)[1] + profile(b)[1]
    assert majorized(s, (2, 0, 0))
    results['MWW_entrywise_false_control'] = {'a': a, 'b': b,
        'sum': s, 'second_statistic': 1, 'false_bound': 0,
        'correct_partial_sum_lemma_passed': True}
    # Non-common-order targets invalidate summation even for termwise equal profiles.
    assert majorized(a, a) and majorized(a, b)
    assert not majorized((2, 0, 0), s)
    results['common_order_hypothesis_false_control'] = True
    g = cyclic(3)
    bad = [g.indicator({0, 1})]
    for _ in range(5):
        bad.append(g.convolution(bad[-1], bad[0]))
    assert not is_chain(levels(bad[2]) | levels(bad[5]))
    # Positive doubled-index control: the same indicator is legal with C6 labels.
    assert frozenset({0, 1}) in interval_families(3)[1]
    results['odd_index_obstruction'] = {'cube': bad[2], 'sixth': bad[5],
        'incompatible_levels': True, 'doubled_index_positive_control': True}
    g = product((2, 2, 2))
    H = frozenset(j for j, x in enumerate(g.elements) if x[0] == 0)
    a = H - {g.e}
    x = next(j for j in range(g.n) if j not in H)
    b = H | {x}
    scratch = profile(g.convolution(g.indicator(a), g.indicator(b)))
    assert scratch == (3, 3, 3, 3, 1, 1, 1, 0)
    assert all(majorized(g.convolution(g.indicator(c), g.indicator(d)), scratch)
               for c in it.combinations(range(8), 3)
               for d in it.combinations(range(8), 5))
    results['omitted_scratch_profile_F2cubed'] = {'profile': scratch,
        'all_3136_equal_size_competitors_dominated': True}
    # Genuine weak-majorization checks using all rational vectors on a small grid.
    g = cyclic(3)
    f, h = (1, 1, 0), (3, 1, 0)
    target = g.convolution(f, h)
    fs = [v for v in it.product((Fraction(0), Fraction(1, 2), Fraction(1)), repeat=3)
          if majorized(v, f)]
    hs = [v for v in it.product(tuple(Fraction(j, 2) for j in range(7)), repeat=3)
          if majorized(v, h)]
    assert all(majorized(g.convolution(u, v), target) for u in fs for v in hs)
    results['weak_rational_replacement_pairs_C3'] = len(fs) * len(hs)
    return results


def odd_nonabelian_check():
    g = Group('C7_semidirect_C3', it.product(range(7), range(3)),
              lambda a, b: ((a[0] + pow(2, a[1], 7) * b[0]) % 7,
                            (a[1] + b[1]) % 3))
    exponent = math.lcm(*(g.order(x) for x in range(g.n)))
    assert exponent % 2 == 1
    for v in range(g.n):
        f = g.indicator(set(range(g.n)) - {v})
        power = g.indicator({g.e})
        for k in range(1, 2 * exponent + 1):
            power = g.convolution(power, f)
            if k == exponent:
                first = levels(power)
        assert not is_chain(first | levels(power))
    return {'group_order': g.n, 'exponent': exponent, 'cosingletons_checked': g.n}


def main():
    groups = [cyclic(n) for n in range(2, 11)] + [
        product((2, 2)), product((2, 2, 2)), product((2, 4)),
        product((3, 3)), symmetric3(), dihedral4(), quaternion()]
    result = {'schema': 'convolution-exact-checks-2026-12-02',
              'two_point': two_point_checks(groups),
              'label_parity': parity_checks(groups),
              'interval_cores': interval_checks(),
              'complementation_and_controls': complements_and_controls(),
              'odd_nonabelian_obstruction': odd_nonabelian_check(),
              'all_assertions_passed': True}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
