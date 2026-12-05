"""Original algebra checks for the independently derived audit identities.

These are local exact-symbolic controls, not proofs of the global theorems.
No manuscript formula or source-code fixture was loaded.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import sympy as sp


z = sp.symbols("z")
x = sp.symbols("x", positive=True)
sigma = sp.symbols("sigma", real=True)
results = []


def schwarzian(f):
    return sp.diff(f, z, 3) / sp.diff(f, z) - sp.Rational(3, 2) * (
        sp.diff(f, z, 2) / sp.diff(f, z)
    ) ** 2


def T(q):
    return sp.diff(q, z, 2) / (2 * q) - sp.Rational(5, 8) * (
        sp.diff(q, z) / q
    ) ** 2


def check(name, residual):
    value = sp.factor(sp.cancel(residual))
    assert value == 0, (name, value)
    results.append({"check": name, "result": "exact zero"})


# The geometric second-derivative jump driving the energy identity.
u_core = sp.log(x) / 2 - sp.log(sp.cos(sp.sqrt(x) * sigma))
check("hyperbolic collar second derivative at seam", sp.diff(u_core, sigma, 2).subs(sigma, 0) - x)

# Directly verify the Schwarzian identities without importing projective formulas.
w = z / (1 - z)
q = (sp.diff(w, z) / w) ** 2
check("T((dlog w)^2) equals Schwarzian(log w)", T(q) - schwarzian(sp.log(w)))
check("logarithm chain-rule coefficient one half", schwarzian(sp.log(w)) - schwarzian(w) - q / 2)

# Pole/zero orders used in the stability contradiction.
leading_coefficients = {}
for m in range(-2, 9):
    qm = z**m
    expected = -sp.Rational(m * (m + 4), 8)
    check(f"T pole coefficient for quadratic order {m}", T(qm) * z**2 - expected)
    leading_coefficients[str(m)] = str(expected)

# A local jet perturbation calibrates the N-6 exponent. This is not a family
# of canonical global graftings, and is not presented as one.
x1, x2 = sp.Integer(2), sp.Integer(3)
d = (x2 - x1) / 2
c = x1 / (2 * d)
jet_controls = []
for N in (3, 4, 7):
    w1 = z
    w2 = z + z ** (N + 1)
    q1 = (sp.diff(w1, z) / w1) ** 2
    q2 = (sp.diff(w2, z) / w2) ** 2
    P1 = schwarzian(w1) + (1 + x1) * q1 / 2
    P2 = schwarzian(w2) + (1 + x2) * q2 / 2
    Q = sp.factor(P2 - P1)
    R = sp.factor(Q**2 * P1 - Q * sp.diff(Q, z, 2) / 2 + sp.Rational(5, 8) * sp.diff(Q, z)**2 - c * Q**3)
    coefficient = sp.simplify(sp.limit(R / z ** (N - 6), z, 0))
    expected = -d * N * (N**2 + x1) * (N**2 + x2) / 2
    check(f"sextic local jet leading coefficient N={N}", coefficient - expected)
    assert coefficient != 0
    jet_controls.append({"N": N, "first_power": N - 6, "coefficient": str(coefficient)})

# Negative control: an incorrect derivative coefficient does not preserve the
# exact proportional-germ relation even for w=z.
Q0 = d / z**2
P10 = (1 + x1) / (2 * z**2)
correct = Q0**2 * P10 - Q0 * sp.diff(Q0, z, 2) / 2 + sp.Rational(5, 8) * sp.diff(Q0, z)**2 - c * Q0**3
wrong = Q0**2 * P10 - Q0 * sp.diff(Q0, z, 2) / 2 + sp.Rational(3, 4) * sp.diff(Q0, z)**2 - c * Q0**3
check("sextic vanishes on exactly proportional germs", correct)
assert sp.simplify(wrong) != 0
results.append({"check": "negative control: replacing 5/8 by 3/4", "result": "correctly rejected", "residual": str(sp.simplify(wrong))})

# Boundary pairing sign and the Fourier multiplier in the independent energy
# identity. These boundary values are algebra controls, not an asserted core PDE
# solution, so their core energy is not interpreted geometrically.
theta = sp.symbols("theta", real=True)
xi = sp.Integer(2)
hi = sp.Integer(3)
Ai = -5 + sp.cos(theta) / 10 + sp.sin(2 * theta) / 20
Lambda_Ai = sp.cos(theta) / 10 + sp.sin(2 * theta) / 10
vi = hi / (2 * xi) + Lambda_Ai
flux = -sp.diff(Ai, theta, 2) + xi * Ai
core_boundary_pairing = -sp.integrate(vi * flux, (theta, 0, 2 * sp.pi))
positive_boundary_pairing = sp.integrate(Lambda_Ai * flux, (theta, 0, 2 * sp.pi))
Fdot = -sp.integrate(Ai, (theta, 0, 2 * sp.pi)) / (2 * sp.pi)
check("energy boundary sign and pi normalization", core_boundary_pairing + positive_boundary_pairing - sp.pi * hi * Fdot)
assert positive_boundary_pairing > 0

report = {
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "model": "GPT-6 Astra Pro",
    "reasoning_effort": "not separately exposed",
    "sympy_version": sp.__version__,
    "scope": "Exact local algebra controls for original reconstruction; not formal verification or a numerical test of global grafting.",
    "checks": results,
    "quadratic_order_to_projective_double_pole_coefficient": leading_coefficients,
    "local_jet_controls": jet_controls,
    "positive_boundary_pairing": str(positive_boundary_pairing),
    "human_check": False,
}
output = Path(__file__).with_name("symbolic_controls_result.json")
output.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"checks_passed": len(results), "output": str(output), "local_jet_controls": jet_controls}, indent=2))
