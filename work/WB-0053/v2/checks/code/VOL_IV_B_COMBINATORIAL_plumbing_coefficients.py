"""Exact symbolic audit of the plumbing coefficients and two known examples.

Source-informed current-run calculation, written30November2026. This is
not an independent theorem reconstruction. The analytic convergence,
uniformization, cap extension, and isotopy arguments are proved in text.
Run with Python3 and SymPy; the output path is relative to this program.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import platform
import time
import sympy as s

start=time.perf_counter()
w,t,b1,b2,c2,d2=s.symbols('w t beta_1 beta_2 gamma_2 delta_2')
g=w+w**2/2+b2*w**3+c2*w**4+d2*w**5
inv={j:s.series(g**(-j),w,0,2).removeO().expand() for j in (1,2,3)}
A1,A2=b1-s.Rational(1,4),b2-s.Rational(1,4)
a1=s.Rational(1,2)-b1
negative=s.expand(t*inv[1]-t**2*inv[2]/2+a1*t**3*inv[3]
                  +A1*A2*t**3*inv[1])
D={j:s.factor(negative.coeff(w,-j)) for j in (1,2,3)}
B1=s.Rational(1,2)
B2=s.simplify(s.expand(D[1]).coeff(t,2)/2-A2/2
              -s.Rational(1,2)*(2*b2-s.Rational(1,4)))
Z1_at_one=1+B1*t+(B2+A2)*t**2
Z2_at_one=sum(D.values())
Lambda=s.series(Z2_at_one/Z1_at_one,t,0,4).removeO().expand()
cubic=s.factor(Lambda.coeff(t,3))
expected=s.Rational(9,16)-5*(b1+b2)/4+4*b1*b2
l1,l2=s.symbols('lambda_1 lambda_2',positive=True)
beta=lambda l:s.Rational(5,16)+1/(16*(l*l+4))
cap=s.factor(cubic.subs({b1:beta(l1),b2:beta(l2)}))
cap_expected=s.Rational(11,64)+1/(64*(l1*l1+4)*(l2*l2+4))
checks={
 'generic_linear':Lambda.coeff(t,1)==1,
 'generic_quadratic':Lambda.coeff(t,2)==-s.Rational(1,2),
 'generic_cubic':s.simplify(cubic-expected)==0,
 'higher_germs_absent':not(cubic.has(c2) or cubic.has(d2)),
 'first_laurent_coefficient':s.simplify(D[1]-(t+t*t/2+
     (a1*(s.Rational(3,2)-3*b2)+A1*A2)*t**3))==0,
 'second_laurent_coefficient':s.simplify(D[2]+t*t/2+s.Rational(3,2)*a1*t**3)==0,
 'third_laurent_coefficient':s.simplify(D[3]-a1*t**3)==0,
 'first_chart_constant':B2==s.Rational(1,2)-3*b2/2,
 'cap_specialization':s.simplify(cap-cap_expected)==0,
 'strict_coefficient_gap':(s.Rational(16,289)-s.Rational(1,20))/64
       ==s.Rational(31,369920),
}
examples={}
R,A,B,C=map(s.Rational,['3/2','420/569','3/4','10'])
phi=lambda z:(R-z)**2
for key,epsilon in [('polish',s.Rational(1,10)),('run2',s.Rational(1,100))]:
 t0=(1-epsilon)/(1+epsilon)
 f=s.factor((phi(t*A/t0)-phi(C))/(phi(t*B/t0)-phi(C)))
 fp=s.factor(s.diff(f,t));fpp=s.factor(s.diff(fp,t))
 roots={label:s.solve(s.together(expr).as_numer_denom()[0],t)
        for label,expr in [('zero',f),('pole',1/f),('one',f-1),('critical',fp)]}
 local={
  'nonzero_parameter':0<t0<1,
  'phi_injective_radius':1+epsilon<R,
  'marks_in_retained_first_piece':0<A<B<1-epsilon,
  'external_mark_outside':C>1+epsilon and abs(2*R-C)>1+epsilon,
  'critical':fp.subs(t,t0)==0,
  'simple':fpp.subs(t,t0)!=0,
  'smoothing_unramified':fp.subs(t,0)!=0,
  'zeros_outside':all(abs(x)>1 for x in roots['zero']),
  'poles_outside':all(abs(x)>1 for x in roots['pole']),
  'one_only_at_zero':all(x==0 or abs(x)>1 for x in roots['one']),
 }
 checks.update({key+'_'+k:bool(v) for k,v in local.items()})
 examples[key]={'epsilon':str(epsilon),'t0':str(t0),'crossratio':str(f),
   'derivative':str(fp),'second_derivative_at_t0':str(fpp.subs(t,t0)),
   'derivative_at_zero':str(fp.subs(t,0)),
   'roots':{k:list(map(str,v)) for k,v in roots.items()}}
checks['polish_second_derivative']=examples['polish']['second_derivative_at_t0']=='271040/371353867'
checks['run2_second_derivative']=examples['run2']['second_derivative_at_t0']=='22850240/44933817907'
assert all(checks.values()),checks
result={'time_utc':datetime.now(timezone.utc).isoformat(),
 'model':'GPT-6 Astra (OpenAI); reasoning effort not exposed by runtime',
 'scope':'source-informed exact identities; not a convergence or isotopy proof',
 'python':platform.python_version(),'sympy':s.__version__,
 'generic_cubic':str(cubic),'cap_cubic':str(cap),
 'D_coefficients':{str(j):str(v) for j,v in D.items()},
 'chart_one_at_one':str(Z1_at_one),'chart_two_at_one':str(s.expand(Z2_at_one)),
 'examples':examples,'checks':{k:bool(v) for k,v in checks.items()},
 'check_count':len(checks),'seconds':time.perf_counter()-start,
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
out=Path(__file__).resolve().parents[1]/'audits/conformal/VOL_IV_B_COMBINATORIAL_plumbing_coefficients.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
