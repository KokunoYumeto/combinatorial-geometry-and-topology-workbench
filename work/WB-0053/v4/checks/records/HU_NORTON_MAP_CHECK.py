#!/usr/bin/env python3
"""Exact rational identities for the Hu–Norton lead disposition.

This checks coordinate/marking and finite-jet algebra only. Analytic convergence,
period degeneration, and the geometric interpretation are proved or sourced in
the companion disposition; this program does not test those analytic claims.
"""
import sys
import sympy as sp

U, L, x, a, b, k1, k2, b1, b2, t = sp.symbols(
    'U L x a b k1 k2 b1 b2 t', nonzero=True
)

def zero(name, expression):
    value = sp.factor(sp.cancel(expression))
    print(f'{name}: {value}')
    assert value == 0

print('Python:', sys.version.split()[0])
print('SymPy:', sp.__version__)
phi = U / (U - 2)
zero('inverse_coordinate_residual', 2 * phi / (phi - 1) - U)
q1 = sp.Integer(0)
qm1 = sp.Integer(1)
q2 = L / (L - 2)
qm2 = sp.Integer(-1)
R = (q2-q1)*(qm2-qm1)/((q2-qm1)*(qm2-q1))
zero('ordered_cross_ratio_residual', R-L)
zero('dlog_pullback_residual', sp.diff(phi,U)*(1/phi-1/(phi-1))-1/U)
R_swap = (qm2-q1)*(q2-qm1)/((qm2-qm1)*(q2-q1))
zero('swapped_pair_reciprocal_residual', R_swap-1/L)
mutant = sp.factor(R_swap-L)
print('adverse_swapped_pair_minus_target:', mutant)
assert mutant != 0
h = x-a*x**2+(2*a**2-b)*x**3
kappa = sp.limit(sp.diff(h,x)/h**2-1/x**2,x,0)
zero('kernel_regular_coefficient_residual', kappa-(a**2-b))
C = sp.Rational(9,16)-sp.Rational(5,4)*(b1+b2)+4*b1*b2
Ck = sp.Rational(3,16)+(k1+k2)/4+4*k1*k2
zero('cubic_coefficient_dictionary_residual', C.subs({b1:sp.Rational(1,4)-k1,b2:sp.Rational(1,4)-k2})-Ck)
regular = sp.series(sp.log(1-t/2+Ck*t**2),t,0,3).removeO()
zero('regular_period_second_coefficient_residual', regular.coeff(t,2)-(sp.Rational(1,16)+(k1+k2)/4+4*k1*k2))
zero('mobius_special_case_residual', C.subs({b1:sp.Rational(1,4),b2:sp.Rational(1,4)})-sp.Rational(3,16))
print('PASS: all exact map identities; swapped-mark adverse control is nonzero.')
