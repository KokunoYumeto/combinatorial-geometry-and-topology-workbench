#!/usr/bin/env python3
"""Independent exact Laurent matching for the statement-only cubic plumbing claim.

This program was written before opening the candidate plumbing proof/program.
It checks a finite Taylor coefficient, not convergence. The accompanying proof
establishes that these are coefficients of the genuine analytic plumbing family.
"""
from pathlib import Path
import json
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'audits' / 'inventory' / 'INDEPENDENT_TORIC_CUBIC_RESULT.json'
t, zeta, eta = sp.symbols('t zeta eta')
a1, a2, b1, b2, c1, c2, d1, d2 = sp.symbols('a1 a2 b1 b2 c1 c2 d1 d2')


def inverse_jet(u, a, b, c, d):
    # Reversion of u + a*u^2 + b*u^3 + c*u^4 + d*u^5.
    return (u - a*u**2 + (2*a**2-b)*u**3
            + (-5*a**3+5*a*b-c)*u**4
            + (14*a**4-21*a**2*b+3*b**2+6*a*c-d)*u**5)


def coeff(expr, var, n):
    return sp.expand(expr).coeff(var, n)


h1 = inverse_jet(zeta, a1, b1, c1, d1)
h2 = inverse_jet(eta, a2, b2, c2, d2)
# Verify reversion, including unrestricted fourth/fifth germ coefficients.
for h, u, a, b, c, d in [(h1,zeta,a1,b1,c1,d1),(h2,eta,a2,b2,c2,d2)]:
    remainder = sp.series(h+a*h**2+b*h**3+c*h**4+d*h**5-u, u, 0, 6).removeO()
    assert sp.expand(remainder) == 0

# Only these Laurent coefficients can affect the requested cubic cross-ratio.
# The proof explains the valuations B_n=O(t^n), A_n=O(t^(n+1)).
inverse_powers_1 = [None] + [sp.series(h1**(-n),zeta,0,3).removeO() for n in range(1,4)]
inverse_powers_2 = [None] + [sp.series(h2**(-n),eta,0,3).removeO() for n in range(1,4)]
A01,A02,A12,B11,B12,B13,B22,B23,B33 = sp.symbols('A01 A02 A12 B11 B12 B13 B22 B23 B33')
A0=A01*t+A02*t**2
A1=A12*t**2
B1=B11*t+B12*t**2+B13*t**3
B2=B22*t**2+B23*t**3
B3=B33*t**3
lhs = h1 + A0 + A1*inverse_powers_1[1]
rhs = sp.expand(sum(B*inverse_powers_2[n].subs(eta,t/zeta)
                    for n,B in [(1,B1),(2,B2),(3,B3)]))
# (Laurent exponent in zeta, Taylor exponent in t).
# Omitted A_2, A_3,... and B_4,... cannot affect these nine coefficients.
slots=[(3,0),(2,0),(2,1),(1,0),(1,1),(1,2),(-1,2),(0,1),(0,2)]
equations=[sp.expand(coeff(coeff(lhs-rhs,zeta,k),t,j)) for k,j in slots]
unknowns=[A01,A02,A12,B11,B12,B13,B22,B23,B33]
solutions=sp.solve(equations,unknowns,dict=True)
assert len(solutions)==1
sol=solutions[0]
assert not any(set([c1,c2,d1,d2]) & expr.free_symbols for expr in sol.values())

numerator=sp.expand((B1+B2+B3).subs(sol))
denominator=sp.expand((1+A0+A1).subs(sol))
cross_ratio=sp.series(numerator/denominator,t,0,4).removeO()
special=sp.expand(cross_ratio.subs({a1:sp.Rational(1,2),a2:sp.Rational(1,2)}))
expected=(t-t**2/2+(sp.Rational(9,16)-sp.Rational(5,4)*(b1+b2)+4*b1*b2)*t**3)
assert sp.expand(special-expected)==0

l1,l2=sp.symbols('lambda1 lambda2',positive=True)
canonical=sp.factor(coeff(special,t,3).subs({
    b1:sp.Rational(5,16)+1/(16*(l1**2+4)),
    b2:sp.Rational(5,16)+1/(16*(l2**2+4))}))
canonical_expected=sp.Rational(11,64)+1/(64*(l1**2+4)*(l2**2+4))
assert sp.simplify(canonical-canonical_expected)==0

# Claim C uses balanced lengths (1,1) and unbalanced lengths (2,b), 0<b<1,
# with their cap-radius products equal. This positive coefficient gap does
# not require an approximate value of b or an unsupported numerical phase.
balanced=sp.simplify(canonical_expected.subs({l1:1,l2:1}))
unbalanced_upper=sp.Rational(11,64)+sp.Rational(1,64*32)
strict_gap=sp.simplify(balanced-unbalanced_upper)
assert strict_gap==sp.Rational(7,51200)>0

result={
    'method':'fresh exact symbolic Laurent matching; analytic convergence is proved separately',
    'matched_slots':slots,
    'solution':{str(k):str(sp.factor(v)) for k,v in sol.items()},
    'cross_ratio_through_cubic':str(special),
    'canonical_cubic_coefficient':str(canonical_expected),
    'higher_fourth_and_fifth_germ_coefficients_absent':True,
    'balanced_1_1_cubic':str(balanced),
    'unbalanced_2_b_cubic_strict_upper_for_positive_b':str(unbalanced_upper),
    'strict_cubic_gap_lower_bound':str(strict_gap),
    'assertions':'all passed',
}
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(result,indent=2,sort_keys=True))
