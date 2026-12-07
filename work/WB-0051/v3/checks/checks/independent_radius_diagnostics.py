"""Exact finite diagnostics for paper 2, authored independently of its program.

Run in an empty directory containing this file:
    python independent_radius_diagnostics.py

The program has no input files. It integrates polynomial gradient products
directly over the unit disk, constructs graph potentials from flag lists, and
tests adverse scalar inferences. These finite checks do not prove the global
analytic or Jenkins--Strebel theorems.
"""
import json
import sympy as s

u, v = s.symbols("u v", real=True)
edge, leg = s.symbols("edge leg", real=True)
records = []


def disk_integral(poly):
    """Integral from polar coordinates and the beta integral, term by term."""
    ans = 0
    for (a, b), coefficient in s.Poly(s.expand(poly), u, v).terms():
        if a % 2 or b % 2:
            continue
        aa, bb = a // 2, b // 2
        moment = (s.gamma(aa + s.Rational(1, 2))
                  * s.gamma(bb + s.Rational(1, 2))
                  / ((aa + bb + 1) * s.gamma(aa + bb + 1)))
        ans += coefficient * moment
    return s.simplify(ans)


def gradient_pair(f, g):
    return disk_integral(s.diff(f, u) * s.diff(g, u)
                         + s.diff(f, v) * s.diff(g, v))


def exact(name, actual, expected):
    difference = s.simplify(actual - expected)
    if difference != 0:
        raise AssertionError((name, actual, expected, difference))
    records.append({"name": name, "kind": "exact identity",
                    "actual": str(s.simplify(actual)),
                    "expected": str(s.simplify(expected)), "pass": True})


def adverse(name, actual, false_value):
    difference = s.simplify(actual - false_value)
    if difference == 0:
        raise AssertionError(("false control was not rejected", name))
    records.append({"name": name, "kind": "false control rejected",
                    "actual": str(s.simplify(actual)),
                    "false_value": str(s.simplify(false_value)),
                    "difference": str(difference), "pass": True})


exact("disk area normalization", disk_integral(1), s.pi)
exact("linear harmonic energy", gradient_pair(u, u), s.pi)

# Each pair consists of a Cartesian harmonic polynomial and its independently
# listed (cosine, sine) Fourier coefficients on the unit circle.
harmonics = [
    (1 + u + 2*v + u*u - v*v, {1: (1, 2), 2: (1, 0)}),
    (2 - 2*u + v + 2*u*v, {1: (-2, 1), 2: (0, 1)}),
    (3*u*u*v - v**3, {3: (0, 1)}),
]
for i, (f, f_modes) in enumerate(harmonics):
    exact(f"harmonic polynomial {i}", s.diff(f, u, 2) + s.diff(f, v, 2), 0)
    for j, (g, g_modes) in enumerate(harmonics):
        h_f = -(u*s.diff(f, u) + v*s.diff(f, v))
        h_g = -(u*s.diff(g, u) + v*s.diff(g, v))
        # A constant in h has zero Dirichlet energy.
        n1 = n3 = 0
        for n in set(f_modes) | set(g_modes):
            fc, fs = f_modes.get(n, (0, 0))
            gc, gs = g_modes.get(n, (0, 0))
            n1 += n * (fc*gc + fs*gs)
            n3 += n**3 * (fc*gc + fs*gs)
        exact(f"cap h pairing {i},{j}", gradient_pair(h_f, h_g), s.pi*n3)
        for lam in (1, 2):
            exact(f"cap shape pairing {i},{j},lambda={lam}",
                  gradient_pair(-lam*f, -lam*g), lam**2*s.pi*n1)

# The direct gradient definitions give pi + 4*pi in this known first mode.
h = -u
V = -2*u
cap_h = gradient_pair(h, h)
shape = gradient_pair(V, V)
exact("first mode whole cap contribution", cap_h + shape, 5*s.pi)
adverse("omitting shape energy", cap_h + shape, cap_h)
adverse("reversing shape-energy sign", cap_h + shape, cap_h - shape)

# Construct local potentials from the flag occurrences themselves.
def flag_potential(flags, matrix):
    column = s.Matrix(flags)
    return (column.T * matrix * column)[0] / 2

loop_matrix = s.Matrix([[2, 1], [1, 3]])
loop_phi = flag_potential([edge, edge], loop_matrix)
exact("loop two-flag derivative", s.diff(loop_phi, edge, 2), 7)
adverse("discarding second loop flag",
        s.diff(loop_phi, edge, 2), loop_matrix[0, 0])

first = flag_potential([edge, leg], s.Matrix([[2, 1], [1, 2]]))
second = flag_potential([edge], s.Matrix([[3]]))
graph_hessian = s.hessian(first + second, (edge, leg))
expected = s.Matrix([[5, 1], [1, 2]])
for i in range(2):
    for j in range(2):
        exact(f"separating-edge and leg Hessian {i},{j}",
              graph_hessian[i, j], expected[i, j])
exact("positive graph determinant", graph_hessian.det(), 9)

# Without an injective flag map, positive local energy can lose definiteness:
# the explicit null vector (1,-1) maps to zero under (edge,leg)->edge+leg.
bad_phi = (edge + leg)**2 / 2
bad_hessian = s.hessian(bad_phi, (edge, leg))
null = s.Matrix([1, -1])
exact("noninjective incidence null energy", (null.T*bad_hessian*null)[0], 0)
adverse("false positive-definiteness control", bad_hessian.det(), 1)

# A vanishing weighted zero-coordinate contribution alone does not force its
# radius to vanish: radius 1 stays fixed while its weight tends to zero.
m = s.symbols("m", positive=True)
exact("constant radius weighted contribution", s.log(1)/m, 0)
adverse("false collapse from scalar contribution", s.Integer(1), s.Integer(0))

result = {
    "scope": "Finite exact diagnostics; global proofs are in the audit records.",
    "sympy_version": s.__version__,
    "checks": len(records),
    "false_controls_rejected": sum(r["kind"] == "false control rejected"
                                    for r in records),
    "all_passed": all(r["pass"] for r in records),
    "records": records,
}
with open("independent_radius_diagnostics_result.json", "w") as stream:
    json.dump(result, stream, indent=2)
    stream.write("\n")
print(json.dumps(result, indent=2))
