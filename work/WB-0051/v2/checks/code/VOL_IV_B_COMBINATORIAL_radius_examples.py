"""Exact checks for the explicit radius and Strebel examples.

Run from the workspace root with Python 3 and SymPy. The proof is in the
radius paper; these symbolic identities and rational inequalities check its
calculations without substituting numerical sampling for the argument.
"""
from pathlib import Path
from fractions import Fraction
import json
import sympy as s

z, u, t = s.symbols('z u t')
q_one = 1 / (z**2 * (z-1))
q_two = -1 / (z**2 * (z-1)**2)
q_three = -(z**2-z+1) / (z**2 * (z-1)**2)
phi_one = 4*u/(1+u)**2
phi_two = u/(1+u)

def pullback(q, phi):
    return s.factor(q.subs(z, phi) * s.diff(phi, u)**2)

assert pullback(q_one, phi_one) == -1/u**2
assert pullback(q_two, phi_two) == -1/u**2
assert s.diff(phi_one, u).subs(u, 0) == 4
assert s.diff(phi_two, u).subs(u, 0) == 1

vertical = s.factor(q_three.subs(z, s.Rational(1,2)+s.I*t) * s.I**2)
assert s.simplify(vertical - (s.Rational(3,4)-t**2)/(s.Rational(1,4)+t**2)**2) == 0
c = (z+1/z)/2
angular = s.factor(q_three * (s.I*z)**2)
assert s.factor(angular - (1-2*c)/(2*(1-c))) == 0

alpha=(1+s.I*s.sqrt(3))/2
beta=(1-s.I*s.sqrt(3))/2
m=(z-alpha)/(z-beta)
log_derivative=s.simplify((s.diff(m,z)/m).subs(z,0))
assert log_derivative == s.I*s.sqrt(3)
# The sector branch v=(exp(-i*pi/3)*m)^(3/2) has v(0)=i.
v_derivative=s.simplify(s.I*s.Rational(3,2)*log_derivative)
unit_derivative=s.simplify((-s.I/2)*v_derivative)
assert s.simplify(unit_derivative*s.conjugate(unit_derivative)) == s.Rational(27,16)

# Certify pi<22/7 using Machin's identity and alternating rational bounds.
def atan_bounds(q, terms=12):
    total=Fraction(0)
    for j in range(terms):
        total += (-1 if j%2 else 1)*q**(2*j+1)/ (2*j+1)
    nxt=(-1 if terms%2 else 1)*q**(2*terms+1)/(2*terms+1)
    return min(total,total+nxt),max(total,total+nxt)

l5,h5=atan_bounds(Fraction(1,5))
l239,h239=atan_bounds(Fraction(1,239))
pi_low,pi_high=16*l5-4*h239,16*h5-4*l239
assert pi_high < Fraction(22,7)
assert Fraction(1024,21) > 4*Fraction(22,7)**2
assert Fraction(7,4) < Fraction(4,3)**2
assert Fraction(4,3)<Fraction(7,5)<Fraction(3,2)

result={
 'sympy_version':s.__version__,
 'one_weight_pullback':str(pullback(q_one,phi_one)),
 'two_weight_pullback':str(pullback(q_two,phi_two)),
 'one_weight_radius':4,
 'two_weight_radius_each':1,
 'three_weight_vertical_trajectory':str(vertical),
 'three_weight_unit_map_derivative_squared':'27/16',
 'three_weight_radius_squared':'16/27',
 'separating_tensor_modulus_supremum':16,
 'loop_tensor_modulus_supremum':1,
 'orange_annulus_rational_certificate':'1024/21 > 4*(22/7)^2 > 4*pi^2',
 'pi_upper_bound':str(pi_high),
 'all_assertions_passed':True,
}
out=Path(__file__).resolve().parents[1]/'audits/conformal/VOL_IV_B_COMBINATORIAL_radius_examples.json'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
