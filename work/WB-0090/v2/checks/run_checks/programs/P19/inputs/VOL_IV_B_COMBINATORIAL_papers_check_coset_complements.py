#!/usr/bin/env python3
"""Exact direct checks for the coset-complement extension.

Requires only the delivered check_convolution.py in the same folder and Python's
standard library. No source attachment, downloaded paper, or network is read.
"""
import json
from VOL_IV_B_COMBINATORIAL_papers_check_convolution import (
    cyclic, product, symmetric3, dihedral4, quaternion, subsets, levels,
    is_chain, check_core)


def left_coset(g, x, K):
    return frozenset(g.mul[x][k] for k in K)


def subgroup(g, K):
    return g.e in K and all(g.mul[x][y] in K for x in K for y in K)


def bare_checks(g, families):
    count = 0
    r = len(families)
    for i, fam in enumerate(families):
        assert is_chain(fam)
        for j, other in enumerate(families):
            assert any(is_chain(fam | {left_coset(g, t, A) for A in other})
                       for t in range(g.n))
            for A in fam:
                for B in other:
                    result = g.convolution(g.indicator(A), g.indicator(B))
                    assert levels(result) <= families[(i+j) % r]
                    count += 1
    return count


def main():
    groups = [cyclic(n) for n in range(2, 13)] + [
        product((2, 2)), product((2, 2, 2)), product((2, 4)),
        product((3, 3)), symmetric3(), dihedral4(), quaternion()]
    cases = positive = core_positive = products = powers = index_two = 0
    lift_failures = []
    for g in groups:
        U = frozenset(range(g.n))
        for K in subsets(g.n):
            if not subgroup(g, K) or K == U:
                continue
            k = len(K)
            for v in range(g.n):
                if left_coset(g, v, K) != frozenset(g.mul[x][v] for x in K):
                    continue
                f = g.indicator(U - left_coset(g, v, K))
                power = g.indicator({g.e})
                all_levels = []
                for n in range(1, 6*g.n+1):
                    power = g.convolution(power, f)
                    coset = left_coset(g, g.power(v, n), K)
                    numerator = (g.n-k)**n - (-k)**n
                    assert numerator % g.n == 0
                    c = numerator // g.n
                    claimed = tuple(c + (-1)**n * k**(n-1) * int(x in coset)
                                    for x in range(g.n))
                    assert power == claimed
                    all_levels.append(levels(power))
                    powers += 1
                for r in range(1, 2*g.n+1):
                    cases += 1
                    if g.n == 2*k:
                        index_two += 1
                    vr = g.power(v, r)
                    expected = ((r % 2 == 0 and vr in K) or
                                (r % 2 == 1 and vr not in K and
                                 g.power(v, 2*r) in K))
                    grouped = [set() for _ in range(r)]
                    for n, L in enumerate(all_levels[:3*r], 1):
                        grouped[n % r] |= L
                    assert all(is_chain(fam) for fam in grouped) == expected
                    if not expected:
                        continue
                    positive += 1
                    families = []
                    if r % 2 == 0:
                        for j in range(r):
                            A = left_coset(g, g.power(v, j), K)
                            families.append({U, A if j % 2 == 0 else U-A})
                    else:
                        for j in range(r):
                            s = g.power(v, j + r*(j % 2))
                            A = left_coset(g, s, K)
                            B = left_coset(g, g.mul[s][vr], K)
                            families.append({U, A, U-B})
                    assert U-left_coset(g, v, K) in families[1 % r]
                    products += bare_checks(g, families)
                    candidates = [h for h in left_coset(g, g.power(v, 2), K)
                                  if g.power(h, r) == g.e]
                    if candidates:
                        h = candidates[0]
                        rho = [g.power(h, j) for j in range(r)]
                        assert all(rho[(i+j) % r] == g.mul[rho[i]][rho[j]]
                                   for i in range(r) for j in range(r))
                        check_core(g, families, rho)
                        core_positive += 1
                    elif len(lift_failures) < 12:
                        lift_failures.append({'group': g.name, 'K': sorted(K),
                                              'v': v, 'label_order': r})
    # Concrete false control: quotient parity alone does not give a core lift.
    g = cyclic(9)
    K = frozenset((0, 3, 6))
    assert g.power(1, 6) in K
    assert not any(g.power(h, 6) == g.e for h in left_coset(g, 2, K))
    # Index one is excluded: the zero function has every label order, although
    # the proposed odd-order criterion for the identity quotient element fails.
    zero = cyclic(3).indicator(set())
    assert not levels(zero)
    assert is_chain(levels(zero))
    print(json.dumps({'schema': 'coset-complement-exact-checks-2026-12-02',
        'groups': [g.name for g in groups], 'local_order_cases': cases,
        'index_two_cases': index_two, 'direct_power_identity_cases': powers,
        'positive_cyclic_gradings': positive, 'positive_core_lifts': core_positive,
        'generator_products_in_bare_constructions': products,
        'sample_lift_failures': lift_failures,
        'C9_parity_only_core_claim_rejected': True,
        'index_one_zero_boundary_verified': True,
        'all_assertions_passed': True}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
