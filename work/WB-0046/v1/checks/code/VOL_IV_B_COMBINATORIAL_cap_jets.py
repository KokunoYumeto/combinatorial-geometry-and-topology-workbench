"""Exact formal check of the cap-coordinate coefficients.

Run: python deliverables/code/VOL_IV_B_COMBINATORIAL_cap_jets.py
Requires SymPy. Expected: the two coefficient identities and inverse-series
identity all vanish; the two example coefficients are 1/2 and 5/4.
This verifies algebra only. It is not a proof of cap rigidity.
"""
import json
from pathlib import Path
import sympy as s

z, w = s.symbols('z w')
A, B, C, b, c, d = s.symbols('A B C b c d')
u = z * (1 + b*z + c*z**2 + d*z**3)
schwarzian = s.diff(u,z,3)/s.diff(u,z) - s.Rational(3,2)*(s.diff(u,z,2)/s.diff(u,z))**2
P = schwarzian + A*(s.diff(u,z)/u)**2
model = A/z**2 + B/(z-1)**2 + (C-A-B)/(z*(z-1))
coeff_minus_one = s.expand(s.series(P-model,z,0,1).removeO()).coeff(z,-1)
coeff_zero = s.expand(s.series(P-model,z,0,1).removeO()).coeff(z,0)
bb = (A+B-C)/(2*A)
cc = (A+2*B-C+(A+6)*bb**2)/(4*A+6)
assert s.simplify(coeff_minus_one.subs(b,bb)) == 0
assert s.simplify(coeff_zero.subs({b:bb,c:cc})) == 0
inverse = w-b*w**2+(2*b**2-c)*w**3
assert s.series(u.subs(z,inverse),w,0,4).removeO().expand() == w
examples = [s.simplify(bb.subs({A:1,B:1,C:1})),s.simplify(bb.subs({A:1,B:s.Rational(5,2),C:1}))]
assert examples == [s.Rational(1,2),s.Rational(5,4)]
result = {'sympy_version':s.__version__, 'minus_one_coefficient':str(coeff_minus_one),
          'constant_coefficient':str(coeff_zero), 'b':str(bb), 'c':str(cc),
          'inverse_series':'z=w-b*w^2+(2*b^2-c)*w^3+O(w^4)',
          'example_b':[str(x) for x in examples], 'checks':'all assertions passed'}
out = Path('deliverables/audits/conformal/VOL_IV_B_COMBINATORIAL_cap_jets.json')
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
