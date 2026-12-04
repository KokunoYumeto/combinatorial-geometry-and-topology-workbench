#!/usr/bin/env python3
"""Independent exact finite tests for the convolution referee, 2 Dec 2026.

No input files or third-party packages are used. Group products and convolutions
are computed from multiplication tables; formulas are checked against them.
Run: python3 VOL_IV_B_COMBINATORIAL_papers_referee_checks.py
The JSON stdout is deterministic. Finite checks do not replace the proofs.
"""

import itertools
import json
import math


def cyclic(n):
    return {'name': f'C{n}', 'mul': [[(a+b) % n for b in range(n)] for a in range(n)]}


def binary(n):
    q = 2**n
    return {'name': f'C2^{n}', 'mul': [[a ^ b for b in range(q)] for a in range(q)]}


def dihedral(n):
    elems = [(a, b) for b in range(2) for a in range(n)]
    ix = {x: i for i, x in enumerate(elems)}
    return {'name': f'D{2*n}', 'mul': [[ix[((a+(-1)**b*c) % n, (b+d) % 2)]
            for c, d in elems] for a, b in elems]}


def symmetric3():
    elems = list(itertools.permutations(range(3)))
    ix = {x: i for i, x in enumerate(elems)}
    return {'name': 'S3', 'mul': [[ix[tuple(a[b[t]] for t in range(3))]
            for b in elems] for a in elems], 'elements': elems}


def setup(g):
    g['n'] = len(g['mul'])
    g['inv'] = [next(b for b in range(g['n']) if g['mul'][a][b] == 0)
                for a in range(g['n'])]
    return g


def power(g, a, r):
    x = 0
    for _ in range(r):
        x = g['mul'][x][a]
    return x


def order(g, a):
    return next(r for r in range(1, g['n']+1) if power(g, a, r) == 0)


def conv(g, f, h):
    z = [0]*g['n']
    for a, fa in enumerate(f):
        if fa:
            for b, hb in enumerate(h):
                z[g['mul'][a][b]] += fa*hb
    return tuple(z)


def ind(g, a):
    return tuple(int(x in a) for x in range(g['n']))


def ps(f):
    return tuple(itertools.accumulate(sorted(f, reverse=True)))


def levels(f):
    return {frozenset(x for x, y in enumerate(f) if y >= t)
            for t in set(f) if t > 0}


def chain(sets):
    return all(a <= b or b <= a for a in sets for b in sets)


def subsets(n):
    return [frozenset(x for x in range(n) if mask >> x & 1) for mask in range(2**n)]


def left(g, t, a):
    return frozenset(g['mul'][t][x] for x in a)


def right(g, a, t):
    return frozenset(g['mul'][x][t] for x in a)


def subgroups(g):
    return [a for a in subsets(g['n']) if 0 in a and
            all(g['mul'][x][y] in a for x in a for y in a)]


def orbit_components(g, a, d):
    # Counts connected occupied runs in each incomplete cycle, independently
    # of the paper's predecessor-count identity.
    unseen = set(range(g['n']))
    runs = 0
    while unseen:
        x = min(unseen)
        orbit = []
        y = x
        while y not in orbit:
            orbit.append(y)
            y = g['mul'][y][d]
        unseen.difference_update(orbit)
        occupied = set(orbit) & a
        if len(occupied) == len(orbit):
            continue
        while occupied:
            runs += 1
            todo = [occupied.pop()]
            while todo:
                y = todo.pop()
                for z in (g['mul'][y][d], g['mul'][y][g['inv'][d]]):
                    if z in occupied:
                        occupied.remove(z)
                        todo.append(z)
    return runs


def check_two_point(groups):
    cases = 0
    defects = 0
    maxima = {}
    wrong_side = None
    for g in groups:
        max_overlap = [-1]*(g['n']+1)
        for a in subsets(g['n']):
            m = len(a)
            for d in range(1, g['n']):
                overlap = len(a & right(g, a, d))
                assert m-overlap == orbit_components(g, a, d)
                max_overlap[m] = max(max_overlap[m], overlap)
                defects += 1
            # Every ordered displacement in the noncommutative test; one
            # fixed first point suffices for the abelian profile tests.
            bs = range(g['n']) if g['name'] == 'S3' else [0]
            for b in bs:
                for c in range(g['n']):
                    if b == c:
                        continue
                    d = g['mul'][c][g['inv'][b]]
                    overlap = len(a & right(g, a, d))
                    for alpha, beta in [(1, 1), (3, 1), (3, 2)]:
                        h = [0]*g['n']; h[b] = alpha; h[c] = beta
                        actual = sorted(conv(g, ind(g, a), h), reverse=True)
                        expected = ([alpha+beta]*overlap+[alpha]*(m-overlap)
                                    +[beta]*(m-overlap)+[0]*(g['n']-2*m+overlap))
                        assert actual == expected
                        cases += 1
                    d_wrong = g['mul'][g['inv'][b]][c]
                    if wrong_side is None and len(a & right(g, a, d_wrong)) != overlap:
                        wrong_side = {'group': g['name'], 'A': sorted(a), 'b': b,
                                      'c': c, 'right_overlap': overlap,
                                      'wrong_overlap': len(a & right(g, a, d_wrong))}
        expected = [0]+[m if math.gcd(m, g['n']) > 1 else m-1
                        for m in range(1, g['n']+1)]
        assert max_overlap == expected
        maxima[g['name']] = max_overlap
    assert wrong_side is not None, 'The intentionally wrong noncommutative displacement must fail.'
    return {'weighted_cases': cases, 'orbit_defect_cases': defects,
            'overlap_maxima': maxima, 'wrong_displacement_control': wrong_side}


def check_cosets(groups):
    total = 0
    normalizer_rejections = 0
    index_two = 0
    for g in groups:
        universe = frozenset(range(g['n']))
        for k in subgroups(g):
            if k == universe:
                continue
            for v in range(g['n']):
                conjugate = right(g, left(g, v, k), g['inv'][v])
                if conjugate != k:
                    # The normalizer-free multiplication table is a false control.
                    f = ind(g, left(g, v, k))
                    formula = tuple(len(k)*z for z in ind(g, left(g, power(g, v, 2), k)))
                    normalizer_rejections += conv(g, f, f) != formula
                    continue
                for r in range(1, 9):
                    parity = (power(g, v, r) in k if r % 2 == 0 else
                              power(g, v, 2*r) in k and power(g, v, r) not in k)
                    f = ind(g, universe-left(g, v, k))
                    h = (1,)+(0,)*(g['n']-1)
                    by_label = [set() for _ in range(r)]
                    for n in range(1, math.lcm(2, order(g, v), r)+1):
                        h = conv(g, h, f)
                        by_label[n % r] |= levels(h)
                    assert all(chain(s) for s in by_label) == parity
                    total += 1
                    if not parity:
                        continue
                    fam = []
                    for j in range(r):
                        if r % 2 == 0:
                            cos = left(g, power(g, v, j), k)
                            fam.append({universe, cos if j % 2 == 0 else universe-cos})
                        else:
                            e = left(g, power(g, v, (r+1)*j), k)
                            o = left(g, power(g, v, (r+1)*j+r), k)
                            fam.append({universe, e, universe-o})
                    assert ind(g, universe-left(g, v, k)) in [ind(g, a) for a in fam[1 % r]]
                    for i, j in itertools.product(range(r), repeat=2):
                        assert any(chain(fam[i] | {left(g, t, a) for a in fam[j]})
                                   for t in range(g['n']))
                        for a, b in itertools.product(fam[i], fam[j]):
                            assert levels(conv(g, ind(g, a), ind(g, b))) <= fam[(i+j) % r]
                    lifts = left(g, power(g, v, 2), k)
                    direct = []
                    for h0 in range(g['n']):
                        reflection = all(
                            a == frozenset(g['mul'][power(g, h0, j)][g['inv'][x]] for x in a)
                            for j in range(r) for a in fam[j])
                        if power(g, h0, r) == 0 and reflection:
                            direct.append(h0)
                    assert set(direct) == {x for x in lifts if power(g, x, r) == 0}
                    index_two += (2*len(k) == g['n'])
    c9 = setup(cyclic(9)); k = frozenset([0, 3, 6]); lifts = left(c9, 2, k)
    assert power(c9, 1, 6) in k
    assert not any(power(c9, h, 6) == 0 for h in lifts)
    assert normalizer_rejections > 0
    return {'label_order_cases': total, 'valid_index_two_cases': index_two,
            'normalizer_free_formula_rejections': normalizer_rejections,
            'quotient_without_lift_control': {'G': 'C9', 'K': [0, 3, 6], 'r': 6,
                                             'candidate_lifts': sorted(lifts),
                                             'sixfold_values': [power(c9, x, 6) for x in sorted(lifts)]}}


def interval_families(n):
    all_g = frozenset(range(n)); families = []
    for k in range(2*n):
        fam = {all_g}
        for m in range(1, n):
            if (m-k-1) % 2 == 0:
                start = (k-m+1)//2
                fam.add(frozenset((start+j) % n for j in range(m)))
        families.append(fam)
    return families


def check_intervals():
    products = 0
    results = {}
    for n in range(2, 13):
        g = setup(cyclic(n)); families = interval_families(n)
        assert {len(a) for fam in families for a in fam} == set(range(1, n+1))
        for k, fam in enumerate(families):
            assert chain(fam)
            assert all(a == frozenset((k-x) % n for x in a) for a in fam)
            for t in range(n):
                assert {left(g, t, a) for a in fam} == families[(k+2*t) % (2*n)]
        for i, j in itertools.product(range(2*n), repeat=2):
            assert any(chain(families[i] | {left(g, t, a) for a in families[j]}) for t in range(n))
            for a, b in itertools.product(families[i], families[j]):
                assert levels(conv(g, ind(g, a), ind(g, b))) <= families[(i+j) % (2*n)]
                products += 1
        torsion = [x for x in range(n) if (2*x) % n == 0]
        kernel = [x for x in range(2*n) if x % n == 0]
        exact = len(torsion) == len(kernel)
        assert exact == (n % 2 == 0)
        if exact:
            for k, fam in enumerate(families):
                assert families[(k+n) % (2*n)] == {left(g, n//2, a) for a in fam}
        results[str(n)] = {'T': torsion, 'kernel': kernel, 'exact': exact}
    assert results['3']['exact'] is False
    g = setup(cyclic(4)); a = ind(g, {0, 1}); h = ind(g, {0, 2})
    aa, hh = conv(g, a, a), conv(g, h, h)
    aaa, hhh = conv(g, aa, a), conv(g, hh, h)
    assert ps(aa)[1] == 3 < 4 == ps(hh)[1]
    assert max(aaa) == 3 < 4 == max(hhh)
    return {'generator_products': products, 'kernel_parity': results,
            'C4_control': {'interval_square': aa, 'subgroup_square': hh,
                           'interval_cube': aaa, 'subgroup_cube': hhh}}


def check_binary():
    products = 0
    for n in range(1, 4):
        g = setup(binary(n)); q = g['n']; universe = frozenset(range(q))
        initial = [frozenset(range(m)) for m in range(1, q+1)]
        labels = list(itertools.product(range(q), repeat=2))
        families = {label: ({left(g, label[1], a) for a in initial} if label[0] == 0
                            else {universe}) for label in labels}
        for (x, t), fam in families.items():
            assert chain(fam)
            assert all(a == frozenset(x ^ z for z in a) for a in fam)
            for u in range(q):
                assert families[(x, t ^ u)] == {left(g, u, a) for a in fam}
        for (x, t), (y, u) in itertools.product(labels, repeat=2):
            fa, fb = families[(x, t)], families[(y, u)]
            assert any(chain(fa | {left(g, v, a) for a in fb}) for v in range(q))
            for a, b in itertools.product(fa, fb):
                assert levels(conv(g, ind(g, a), ind(g, b))) <= families[(x ^ y, t ^ u)]
                products += 1
    # Entire set-pair majorization comparison on C2^3, including empty sets.
    g = setup(binary(3)); all_sets = subsets(8); cases = 0
    target = {(m, n): conv(g, ind(g, set(range(m))), ind(g, set(range(n))))
              for m in range(9) for n in range(9)}
    assert all(list(v) == sorted(v, reverse=True) for v in target.values())
    for a, b in itertools.product(all_sets, repeat=2):
        actual = ps(conv(g, ind(g, a), ind(g, b)))
        bound = ps(target[(len(a), len(b))])
        assert all(x <= y for x, y in zip(actual, bound))
        cases += 1
    return {'exact_kernel_core_products': products, 'C2_cubed_set_pair_cases': cases}


def check_complements(groups):
    count = 0
    for g in groups:
        ss = subsets(g['n']); profiles = {}; largest = {}
        for a, b in itertools.product(ss, repeat=2):
            p = ps(conv(g, ind(g, a), ind(g, b))); profiles[(a, b)] = p
            key = len(a), len(b)
            largest[key] = tuple(max(x, y) for x, y in zip(largest.get(key, p), p))
        u = frozenset(range(g['n']))
        for a, b in itertools.product(ss, repeat=2):
            extreme = profiles[(a, b)] == largest[(len(a), len(b))]
            assert extreme == (profiles[(u-a, b)] == largest[(g['n']-len(a), len(b))])
            assert extreme == (profiles[(a, u-b)] == largest[(len(a), g['n']-len(b))])
            count += 1
    return count


def check_controls():
    # False sorted-coordinate inequality, while the valid partial-sum bound holds.
    f, g = (2, 0), (0, 2)
    summed = tuple(x+y for x, y in zip(f, g))
    sorted_entrywise = tuple(x+y for x, y in zip(sorted(f, reverse=True), sorted(g, reverse=True)))
    assert sorted(summed, reverse=True)[1] > sorted_entrywise[1]
    assert all(x <= y for x, y in zip(ps(summed), ps(sorted_entrywise)))
    # Without common target order, singleton generator pairs are all extremal,
    # but their cones contain the non-extremal C4 interval pair above.
    c4 = setup(cyclic(4)); j = (1,)*4
    u = [ind(c4, {0}), ind(c4, {1})]
    assert not chain(levels(u[0]) | levels(u[1]))
    assert all(conv(c4, x, j) == j for x in u)
    assert not chain(set.union(*(levels(conv(c4, x, y)) for x in u for y in u)))
    # Check the ordered S3 weighted and indicator witnesses from multiplication.
    s3 = setup(symmetric3()); ix = {p: i for i, p in enumerate(s3['elements'])}
    a, b = ix[(1, 0, 2)], ix[(0, 2, 1)]
    f = [0]*6; f[0] = 1; f[a] = 2
    g = [0]*6; g[b] = 1; g[s3['mul'][a][b]] = 2
    assert sorted(conv(s3, f, g), reverse=True) == [5, 4, 0, 0, 0, 0]
    assert max(conv(s3, g, f)) == 4
    wrong = conv(s3, ind(s3, {s3['inv'][b]}), g)
    assert max(conv(s3, f, wrong)) == 4
    return {'false_entrywise': {'actual_sorted': sorted(summed, reverse=True),
                               'false_bound': sorted_entrywise},
            'nonnested_input_constant_targets': True,
            'target_order_omission_rejected': True,
            'S3_forward_peak': 5, 'S3_reverse_and_wrong_side_peak': 4}


def main():
    groups = [setup(cyclic(n)) for n in range(2, 10)] + [setup(binary(3)), setup(symmetric3()), setup(dihedral(4))]
    out = {'review_date': '2026-12-02', 'program_version': 1,
           'two_point': check_two_point(groups),
           'cosets': check_cosets([setup(cyclic(n)) for n in range(2, 10)] + [setup(symmetric3()), setup(dihedral(4))]),
           'intervals': check_intervals(), 'binary_initial_segments': check_binary(),
           'complement_invariance_cases': check_complements([setup(cyclic(4)), setup(symmetric3())]),
           'adverse_controls': check_controls(), 'status': 'PASS'}
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
