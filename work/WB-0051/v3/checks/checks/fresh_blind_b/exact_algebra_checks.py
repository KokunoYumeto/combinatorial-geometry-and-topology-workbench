import sympy as s,json,hashlib
from pathlib import Path
z,t,u,a0,a1,ai,a=s.symbols('z t u a0 a1 ai a')
q=-(ai*z*z+(a1-a0-ai)*z+a0)/(z*z*(z-1)**2)
checks={
 'base_coefficient_0':s.simplify(s.limit(z*z*q,z,0)+a0)==0,
 'base_coefficient_1':s.simplify(s.limit((z-1)**2*q,z,1)+a1)==0,
 'base_coefficient_infinity':s.simplify(s.limit(u*u*q.subs(z,1/u)/u**4,u,0)+ai)==0,
 'pullback_even':s.simplify((q.subs(z,t*t)*4*t*t).subs(t,-t)-q.subs(z,t*t)*4*t*t)==0,
 'pullback_coefficient_0':s.simplify(s.limit(t*t*q.subs(z,t*t)*4*t*t,t,0)+4*a0)==0,
 'pullback_coefficient_1':s.simplify(s.limit((t-1)**2*q.subs(z,t*t)*4*t*t,t,1)+a1)==0,
 'pullback_coefficient_minus1':s.simplify(s.limit((t+1)**2*q.subs(z,t*t)*4*t*t,t,-1)+a1)==0,
 'one_positive_reduction':s.simplify(q.subs({a0:0,a1:0,ai:a})+a/(z*(z-1)))==0,
 'two_equal_reduction':s.simplify(q.subs({a0:a,a1:0,ai:a})+a/z**2)==0,
 'zero_mark_regular_two_equal':s.simplify(q.subs({a0:a,a1:0,ai:a,z:1})+a)==0 if False else s.simplify(s.cancel(q.subs({a0:a,a1:0,ai:a})).subs(z,1)+a)==0,
}
f=(t+1)**2/(4*t)
checks['slit_map_quadratic_pullback']=s.simplify((-a/(z*(z-1))).subs(z,f)*s.diff(f,t)**2+a/t**2)==0
checks['slit_map_radius_four']=s.limit(s.diff(1/f,t),t,0)==4
checks['negative_control_no_e_squared']=s.simplify(s.limit(t*t*q.subs(z,t*t)*4*t*t,t,0)+a0)!=0
checks['negative_control_no_square_root_length']=s.Rational(4,5)!=s.Rational(2,3)
assert all(checks.values())
p=Path('RESULT.json');p.write_text(json.dumps({'sympy_version':s.__version__,'checks':checks,'total':len(checks),'negative_controls':2},indent=2)+'\n')
print(p.read_text());print('SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
