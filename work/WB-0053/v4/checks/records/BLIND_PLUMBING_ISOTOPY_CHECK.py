#!/usr/bin/env python3
"""Standalone exact algebra for the statement-only reconstruction of paper 5.

No input files, network access, manuscript formulas, or cached outputs are read.
The plumbing coefficients are recovered by solving Laurent matching equations.
Run with Python 3 and SymPy 1.14.0 (the version used for the frozen replay).
"""

import sys
import sympy as sp


def inverse_jet(coefficients, variable, order):
    """Revert g(z)=z+sum(coefficients[d]*z**d) by coefficient equations."""
    jet = variable
    for degree in range(2, order + 1):
        unknown = sp.Symbol("inverse_unknown")
        trial = jet + unknown * variable**degree
        composition = trial
        for exponent, coefficient in coefficients.items():
            if exponent <= degree:
                composition += coefficient * trial**exponent
        residual = sp.series(composition, variable, 0, degree + 1).removeO()
        value = sp.solve(sp.Eq(sp.expand(residual).coeff(variable, degree), 0), unknown)[0]
        jet = sp.expand(jet + value * variable**degree)
    return jet


def reciprocal_coefficients(inverse, variable, order):
    """Coefficients of G(variable)**(-j), for j=0,...,order."""
    normalized_remainder = sp.expand(inverse / variable - 1)
    powers = {}
    for pole_order in range(order + 1):
        expression = sum(
            sp.binomial(-pole_order, degree) * normalized_remainder**degree
            for degree in range(order)
        )
        powers[pole_order] = sp.Poly(
            sp.series(expression, variable, 0, order).removeO(), variable
        )

    def coefficient(pole_order, exponent):
        normalized_exponent = exponent + pole_order
        if normalized_exponent < 0 or normalized_exponent >= order:
            return sp.S.Zero
        return powers[pole_order].coeff_monomial(variable**normalized_exponent)

    return coefficient


def plumbing_coefficients(first_germ, second_germ, order):
    """Solve all order**2 equations needed for the normalized cross ratio.

    F_plus = z + sum(t**k A_k(z)); A_k is a polynomial in 1/z of
    degree k-1.  F_minus = sum(t**n B_n(w)); B_n has no constant and
    degree n in 1/w.  For n=1,...,order and k=0,...,order-1, match
    [x**(n-k)] A_k(G1(x)) = [y**(k-n)] B_n(G2(y)).
    These are the coefficients of the identical holomorphic function
    on xy=t; the reconstruction proves their applicability to the actual
    analytic family before using this finite algebra.
    """
    x, y = sp.symbols("x y")
    first_inverse = inverse_jet(first_germ, x, order)
    second_inverse = inverse_jet(second_germ, y, order)
    first_coefficient = reciprocal_coefficients(first_inverse, x, order)
    second_coefficient = reciprocal_coefficients(second_inverse, y, order)
    a = {
        (k, j): sp.Symbol(f"a_{k}_{j}")
        for k in range(1, order)
        for j in range(k)
    }
    b = {
        (n, j): sp.Symbol(f"b_{n}_{j}")
        for n in range(1, order + 1)
        for j in range(1, n + 1)
    }
    equations = []
    for k in range(order):
        for n in range(1, order + 1):
            exponent = n - k
            if k == 0:
                left = sp.expand(first_inverse).coeff(x, exponent)
            else:
                left = sum(a[k, j] * first_coefficient(j, exponent) for j in range(k))
            right = sum(
                b[n, j] * second_coefficient(j, -exponent)
                for j in range(1, n + 1)
            )
            equations.append(sp.expand(left - right))
    unknowns = list(a.values()) + list(b.values())
    solution_set = sp.linsolve(equations, unknowns)
    assert len(solution_set) == 1
    solution = dict(zip(unknowns, tuple(solution_set)[0]))
    assert not set(unknowns).intersection(set().union(*(value.free_symbols for value in solution.values())))
    assert all(sp.expand(equation.subs(solution)) == 0 for equation in equations)
    denominator = {
        k: sp.expand(sum(solution[a[k, j]] for j in range(k)))
        for k in range(1, order)
    }
    numerator = {
        n: sp.expand(sum(solution[b[n, j]] for j in range(1, n + 1)))
        for n in range(1, order + 1)
    }
    quotient = {}
    for n in range(1, order + 1):
        quotient[n] = sp.expand(
            numerator[n] - sum(denominator[k] * quotient[n - k] for k in range(1, n))
        )
    return quotient, len(equations), solution


def main():
    beta1, beta2, gamma1, gamma2, delta1, delta2 = sp.symbols(
        "beta1 beta2 gamma1 gamma2 delta1 delta2"
    )
    half = sp.Rational(1, 2)
    first = {2: half, 3: beta1, 4: gamma1, 5: delta1}
    second = {2: half, 3: beta2, 4: gamma2, 5: delta2}
    coefficients, number_equations, _ = plumbing_coefficients(first, second, 4)
    expected_cubic = (
        sp.Rational(9, 16)
        - sp.Rational(5, 4) * (beta1 + beta2)
        + 4 * beta1 * beta2
    )
    assert coefficients[1] == 1
    assert coefficients[2] == -half
    assert sp.expand(coefficients[3] - expected_cubic) == 0
    print(f"Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    print(f"SymPy {sp.__version__}")
    print(f"Laurent matching equations solved exactly: {number_equations}")
    for n in range(1, 5):
        print(f"lambda_t^{n} = {coefficients[n]}")
    for higher in (gamma1, gamma2, delta1, delta2):
        derivative = sp.diff(coefficients[3], higher)
        assert derivative == 0
        print(f"d(cubic)/d({higher}) = {derivative}")
    for quartic in (gamma1, gamma2):
        derivative = sp.factor(sp.diff(coefficients[4], quartic))
        assert derivative != 0
        print(f"d(quartic)/d({quartic}) = {derivative}")

    t = sp.Symbol("t")
    mobius_cross_ratio = 16 * t / (4 + t) ** 2
    mobius_coefficients = sp.series(mobius_cross_ratio, t, 0, 5).removeO()
    mobius_substitution = {
        beta1: sp.Rational(1, 4), beta2: sp.Rational(1, 4),
        gamma1: sp.Rational(1, 8), gamma2: sp.Rational(1, 8),
    }
    for degree in range(1, 5):
        assert sp.expand(coefficients[degree].subs(mobius_substitution)
                         - mobius_coefficients.coeff(t, degree)) == 0
    print(f"Exact Mobius-family control: {mobius_coefficients}")
    omitted_mixed_term = expected_cubic - 4 * beta1 * beta2
    mutant_residual = sp.expand((omitted_mixed_term - coefficients[3]).subs(mobius_substitution))
    assert mutant_residual != 0
    print(f"Adverse control (remove mixed cubic term), residual = {mutant_residual}")

    z, a, beta, gamma, delta, length_squared = sp.symbols("z a beta gamma delta length_squared")
    germ = z + a*z**2 + beta*z**3 + gamma*z**4 + delta*z**5
    derivative = sp.diff(germ, z)
    schwarzian = sp.diff(germ, z, 3)/derivative - sp.Rational(3, 2)*(sp.diff(germ, z, 2)/derivative)**2
    leading = (1 + length_squared)/2
    projective_connection = schwarzian + leading*(derivative/germ)**2
    prescribed_connection = leading/z**2 + sp.Rational(1, 2)/(z-1)**2 - leading/(z*(z-1))
    residual = sp.series(projective_connection-prescribed_connection, z, 0, 1).removeO().expand()
    a_solution = sp.solve(sp.Eq(residual.coeff(z, -1), 0), a)[0]
    beta_solution = sp.factor(sp.solve(sp.Eq(residual.coeff(z, 0).subs(a, a_solution), 0), beta)[0])
    assert a_solution == half
    assert sp.factor(beta_solution - (sp.Rational(5, 16) + 1/(16*(length_squared+4)))) == 0
    print(f"Canonical quadratic coefficient = {a_solution}")
    print(f"Canonical cubic germ coefficient = {beta_solution}")

    s1, s2 = sp.symbols("s1 s2")
    canonical_sewing = sp.factor(expected_cubic.subs({
        beta1: beta_solution.subs(length_squared, s1),
        beta2: beta_solution.subs(length_squared, s2),
    }))
    canonical_target = sp.Rational(11, 64) + 1/(64*(s1+4)*(s2+4))
    assert sp.factor(canonical_sewing - canonical_target) == 0
    print(f"Canonical sewing cubic = {canonical_sewing}")
    balanced = sp.factor(canonical_target.subs({s1:1, s2:1}))
    alpha_squared = sp.Symbol("alpha_squared", positive=True)
    unbalanced = canonical_target.subs({s1:alpha_squared, s2:4})
    difference = sp.factor(balanced-unbalanced)
    assert sp.factor(difference - (8*alpha_squared+7)/(12800*(alpha_squared+4))) == 0
    print(f"Balanced (1,1) sewing cubic = {balanced}")
    print(f"Balanced minus (alpha,2) sewing cubic = {difference}")
    print("The last rational expression is strictly positive for 0 < alpha < 1.")
    print("PASS: all exact coefficient identities and adverse controls.")


if __name__ == "__main__":
    main()
