#!/usr/bin/env python3
"""Original exact bounds for the blind collar supersolution; Python stdlib only.

Prepared by GPT-6 Astra Pro, 2 December 2026. A separate reasoning-effort
setting is not exposed. No conformal manuscript or existing proof was read.
This verifies the rational inequalities in the accompanying proof, not a
discretized PDE approximation.
"""
from fractions import Fraction as Q
from math import factorial
import json

N = 10000
eps = Q(1, 10**14)
delta = Q(1, 50)
fmax = 3 * eps / 2
pmax = eps * N / 2
f2max = eps * N * N / 2

# e^50 exceeds this finite Taylor sum, so its reciprocal bounds e^-50.
exp_minus_50_upper = 1 / sum((Q(50**j, factorial(j)) for j in range(101)), Q(0))
cutoff_residual = (Q(240000, 2) * N + 300 * (N*N + 2)) * exp_minus_50_upper

# Exact outward-normal derivative difference of the oscillatory mode at r=f.
normal_error = (
    fmax * (N**3 + 4*N) / 2
    + Q(N*N + 1, 4) * (4*fmax*fmax + pmax*pmax)
    + pmax * N*N / 2
)
barrier_normal_lower = 1 - fmax/delta - pmax*pmax/2

# Exact graph curvature differs from f-f'' by at most this expression.
curvature_error = (
    fmax**3/3
    + Q(7, 2)*fmax*pmax*pmax
    + f2max*(fmax*fmax + Q(3, 2)*pmax*pmax)
)
boundary_margin = 3*barrier_normal_lower - normal_error - 1 - curvature_error/eps

# At cos(Ns)=-1, f=eps/2 and rho<=f.
mode_point_lower = (1-N*eps/2)*(N-eps)
point_supersolution_over_eps = -mode_point_lower/2 + 3*(50+delta/2)

assert cutoff_residual < Q(1, 10**10)
assert normal_error < Q(11, 1000)
assert curvature_error < Q(1, 10**25)
assert barrier_normal_lower > Q(999999999999, 10**12)
assert boundary_margin > Q(198, 100)
assert point_supersolution_over_eps < Q(-484996, 100)
assert point_supersolution_over_eps < -2999
assert 3*(50+delta/2) > 0  # Removing the oscillation loses the negative bound.

def record(x):
    return {'numerator':x.numerator,'denominator':x.denominator,'decimal_for_reading':float(x)}

print(json.dumps({
    'status':'PASS',
    'method':'exact rational inequalities, not floating-point PDE numerics',
    'N':N,'epsilon':record(eps),'collar_hat_width':record(delta),
    'cutoff_L_residual_bound':record(cutoff_residual),
    'oscillatory_normal_error_bound':record(normal_error),
    'curvature_error_bound':record(curvature_error),
    'hat_normal_lower_bound':record(barrier_normal_lower),
    'normal_supersolution_margin_divided_by_epsilon':record(boundary_margin),
    'point_supersolution_divided_by_epsilon_upper_bound':record(point_supersolution_over_eps),
    'negative_control_point_bound_without_oscillation':record(3*(50+delta/2)),
},indent=2,sort_keys=True))
