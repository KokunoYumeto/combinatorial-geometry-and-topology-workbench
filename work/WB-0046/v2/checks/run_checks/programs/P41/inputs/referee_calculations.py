"""Targeted referee calculations, GPT-6 Astra Pro, 2 December 2026.

This program is an exact algebra/constant check after reading the proofs.
It is not a statement-only reconstruction or a proof certificate for the
analytic or global theorems. Requires Python 3 and SymPy.
"""

import json
from fractions import Fraction

import sympy as s


def trunc(expr, var, order):
    return s.series(expr, var, 0, order).removeO().expand()


def schwarz(f, z):
    return s.diff(f, z, 3) / s.diff(f, z) - s.Rational(3, 2) * (
        s.diff(f, z, 2) / s.diff(f, z)
    ) ** 2


def require_zero(name, expr):
    result = s.factor(expr)
    assert result == 0, (name, result)
    return {"check": name, "result": "PASS"}


results = []
z, t, xi = s.symbols("z t xi")
A, b, c = s.symbols("A b c")
h = z + b * z**2 + c * z**3
local = trunc(schwarz(h, z) + A * (s.diff(h, z) / h) ** 2, z, 1)
expected = A / z**2 + 2 * A * b / z + (4 * A + 6) * c - (A + 6) * b**2
results.append(require_zero("cap connection through the constant term", local - expected))

# Check the sextic transformation law directly with arbitrary functions.
v = s.Function("v")(z)
q = s.Function("q")
p = s.Function("p")
constant = s.symbols("constant")
qz = q(v) * s.diff(v, z) ** 2
pz = p(v) * s.diff(v, z) ** 2 + schwarz(v, z)
rz = qz**2 * pz - qz * s.diff(qz, z, 2) / 2 + s.Rational(5, 8) * s.diff(qz, z) ** 2 - constant * qz**3
u = s.symbols("u")
ru = q(u) ** 2 * p(u) - q(u) * s.diff(q(u), u, 2) / 2 + s.Rational(5, 8) * s.diff(q(u), u) ** 2 - constant * q(u) ** 3
results.append(require_zero("sextic covariance under arbitrary coordinate change", rz - ru.subs(u, v) * s.diff(v, z) ** 6))

# Build a genuine three-end formal cap jet from its projective ODE, then
# reconstruct the connection by linear coefficient equations.
A0, A1, Ainf = s.Integer(1), s.Rational(5, 2), s.Integer(1)
projective = A0 / z**2 + A1 / (z - 1) ** 2 + (Ainf - A0 - A1) / (z * (z - 1))
jet = z
jet_coefficients = {}
for k in range(2, 8):
    ck = s.symbols(f"h{k}")
    trial = jet + ck * z**k
    error = trunc(schwarz(trial, z) + A0 * (s.diff(trial, z) / trial) ** 2 - projective, z, k - 2)
    ck_value = s.solve(error.coeff(z, k - 3), ck)[0]
    jet += ck_value * z**k
    jet_coefficients[str(k)] = str(ck_value)
unknowns = s.symbols("u0 u1 uinf a")
u0, u1, uinf, aa = unknowns
trial_projective = u0 / z**2 + u1 / (z - 1) ** 2 + (uinf - u0 - u1) / (z * (z - 1))
linear_error = trunc(trial_projective - schwarz(jet, z) - aa * (s.diff(jet, z) / jet) ** 2, z, 5)
equations = [linear_error.coeff(z, k) for k in range(-2, 5)]
matrix, vector = s.linear_eq_to_matrix(equations, unknowns)
solution = s.linsolve((matrix, vector), unknowns)
assert matrix.rank() == 4
assert solution == s.FiniteSet((A0, A1, Ainf, A0))
results.append({"check": "seven-jet linear recovery on the three-marked sphere", "result": "PASS", "rank": matrix.rank(), "solution": str(solution), "jet": jet_coefficients})

# Negative control: the derivative-one two-jet is not rigid. A1=Ainf
# gives coefficient 1/2 for distinct positive distinguished lengths.
two_jet_a = (1 + 1 - 1) / s.Integer(2)
two_jet_b = (2 + 1 - 1) / s.Integer(4)
assert two_jet_a == two_jet_b == s.Rational(1, 2)
results.append({"check": "negative control: a universal two-jet rigidity claim fails", "result": "EXPECTED FAILURE", "different_A0": [1, 2], "common_z2_coefficient": "1/2"})

# Direct local matching of two normalized meromorphic coordinates. The
# matching equations are generated from the plumbing transition, not
# entered as the triangular equations printed in the manuscript.
a1, a2, b1, b2, d1, d2 = s.symbols("a1 a2 b1 b2 d1 d2")
inv1 = xi - a1 * xi**2 + (2 * a1**2 - b1) * xi**3 + (-5 * a1**3 + 5 * a1 * b1 - d1) * xi**4
inv2 = xi - a2 * xi**2 + (2 * a2**2 - b2) * xi**3 + (-5 * a2**3 + 5 * a2 * b2 - d2) * xi**4
ac = {(k, m): s.symbols(f"A{k}_{m}") for k in range(1, 4) for m in range(k)}
bc = {(k, m): s.symbols(f"B{k}_{m}") for k in range(1, 4) for m in range(1, k + 1)}
left = inv1.subs(xi, z)
for (k, m), value in ac.items():
    left += value * t**k * (1 if m == 0 else trunc(inv1 ** (-m), xi, 4).subs(xi, z))
right = 0
for (k, m), value in bc.items():
    right += value * t**k * trunc(inv2 ** (-m), xi, 4).subs(xi, t / z)
residual = s.expand(left - right)
match = {}
for term in s.Add.make_args(residual):
    powers = term.as_powers_dict()
    kt = int(powers.get(t, 0))
    kz = int(powers.get(z, 0))
    if 0 <= kt <= 3 and kt + max(kz, 0) <= 3:
        key = (kt, kz)
        match[key] = match.get(key, 0) + term / (t**kt * z**kz)
all_unknowns = list(ac.values()) + list(bc.values())
sols = s.solve(list(match.values()), all_unknowns, dict=True)
assert len(sols) == 1
sol = sols[0]
first_at_one = 1 + sum(value * t**k for (k, _m), value in ac.items())
second_at_one = sum(value * t**k for (k, _m), value in bc.items())
crossratio = trunc(second_at_one.subs(sol) / first_at_one.subs(sol), t, 4)
crossratio = s.expand(crossratio.subs({a1: s.Rational(1, 2), a2: s.Rational(1, 2)}))
cubic = s.Rational(9, 16) - s.Rational(5, 4) * (b1 + b2) + 4 * b1 * b2
results.append(require_zero("cubic coefficient from generated plumbing matching", crossratio - (t - t**2 / 2 + cubic * t**3)))
assert not crossratio.has(d1, d2)
results.append({"check": "quartic input coefficients cancel from the cubic cross-ratio", "result": "PASS"})

# Exact control family: both germs are z/(1-z/2). Its cross-ratio can
# be computed by a global Mobius map, with no formal sewing argument.
mobius_exact = t / (1 + t / 4) ** 2
results.append(require_zero("exact Mobius-germ plumbing control", trunc(mobius_exact, t, 4) - crossratio.subs({b1: s.Rational(1, 4), b2: s.Rational(1, 4)})))
assert s.factor(cubic.subs({b1: s.Rational(1, 4), b2: s.Rational(1, 4)}) - cubic.subs({b1: s.Rational(1, 3), b2: s.Rational(1, 4)})) != 0
results.append({"check": "negative control: tensor alone does not fix the cubic", "result": "EXPECTED FAILURE"})

# Exact rational budgets for the nonlinear collar barrier.
N = Fraction(10000)
eps = Fraction(1, 10**14)
fmax = 3 * eps / 2
pmax = eps * N / 2
eleft = N * (N**2 + 4) * 3 * eps / 4 + eps * N**3 / 4
eright = fmax**3 / eps + (N**2 / 2) * (fmax**2 / 2 + pmax**2) + eps * (N**2 / 4) * fmax
assert eleft == Fraction(100000003, 10000000000)
assert eright == Fraction(10000000750000027, 80000000000000000000000000000)
assert eleft < Fraction(11, 1000)
assert eright < Fraction(1, 10**12)
assert 1 - eleft - eright > Fraction(98, 100)
bulk = -4000 + 2 * Fraction(45002, 25) + 1
assert bulk == -Fraction(9971, 25)
assert 2000 - (N - 2) / 2 == -2999
results.append({"check": "exact nonlinear collar budgets", "result": "PASS", "left_error": str(eleft), "right_error": str(eright), "bulk_margin": str(bulk)})

print(json.dumps({"attribution": "GPT-6 Astra Pro; separate reasoning-effort setting not exposed; no human check", "classification": "targeted calculations after proof reading", "results": results}, indent=2))
