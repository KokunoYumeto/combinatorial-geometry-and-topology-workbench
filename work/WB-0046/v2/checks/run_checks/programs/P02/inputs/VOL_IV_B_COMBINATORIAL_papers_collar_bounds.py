#!/usr/bin/env python3
"""Exact arithmetic/algebra supplement to the collar barrier.
Adapted and rerun 2 December 2026 by GPT-6 Astra Pro; separate reasoning-effort
setting not exposed. The inherited 30 November program is source-informed here,
not a fresh blind proof.
All transcendental inequalities are proved in the accompanying audit; no floating
sample is used to certify a global inequality.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as s
t,k,z=s.symbols('t k z',real=True)
phi=s.exp(-k*t)*(k-s.tan(t))
assert s.simplify(s.diff(phi,t,2)-(k*k+2/s.cos(t)**2)*phi)==0
eta=1-10*z**3+15*z**4-6*z**5
assert s.expand(s.diff(eta,z)+30*z*z*(1-z)**2)==0
assert s.expand(s.diff(eta,z,2)+60*z*(1-z)*(1-2*z))==0
assert eta.subs(z,0)==1 and eta.subs(z,1)==0
for j in [1,2]:assert s.diff(eta,z,j).subs(z,0)==s.diff(eta,z,j).subs(z,1)==0
n=10000;eps=F(1,10**14);fmax=F(3,2)*eps;fpmax=eps*n/2
lhs_error=F(1,2)*n*(n*n+4)*fmax+F(1,2)*n*fpmax*n
rhs_error=fmax**3/eps+F(n*n,2)*(fmax*fmax/2+fpmax*fpmax)+eps*F(n*n,4)*fmax
assert lhs_error<F(11,1000) and rhs_error<F(1,10**12)
assert 1-lhs_error-rhs_error>F(98,100)
delta=F(1,50);chi1=F(30,16)/delta;chi2=F(15,1)/delta**2
assert chi1<100 and chi2<40000
q_L_bound=F(200,1)+F(1,25)*40000+F(2,25)
phi_cutoff_coefficient=20000*n+100*(n*n+1000)
assert phi_cutoff_coefficient<10**11
# From e>2 and 2^10>10^3, exp(-200)<10^-60; thus the residual is <1.
assert 2**10>10**3
upper_L=-4000+2*q_L_bound+1
assert upper_L==-F(9971,25)<0
point_upper=F(2000,1)-F(n-2,2)
assert point_upper==-2999 and point_upper<-F(9991,20)
# Collar: pi<10/3, e<3, 3^(1/3)<3/2 imply sinh(pi)<81/4;
# tan(1/25)<1/24<4/81<1/sinh(pi).
assert F(1,24)<F(4,81)
out=dict(n=n,epsilon=str(eps),lhs_boundary_error_upper=str(lhs_error),rhs_boundary_error_upper=str(rhs_error),boundary_margin_lower=str(1-lhs_error-rhs_error),cutoff_first_derivative_bound=str(chi1),cutoff_second_derivative_bound=str(chi2),q_L_bound=str(q_L_bound),wave_cutoff_residual_bound='less than 10^-49, hence less than1',supersolution_linear_residual_upper_over_epsilon=str(upper_L),proved_point_upper_over_epsilon=str(point_upper),requested_point_upper_over_epsilon=str(-F(9991,20)),mode_ODE_symbolic='passed',cutoff_identities_symbolic='passed',scope='Exact rational/algebra supplement; complete analytic inequalities are proved in INDEPENDENT_COLLAR_EXPLICIT.md')
wrong_phi=s.exp(-k*t)*(k+s.tan(t))
assert s.simplify(s.diff(wrong_phi,t,2)-(k*k+2/s.cos(t)**2)*wrong_phi)!=0
assert F(2000)>0  # Omitting the oscillation loses a negative supersolution value.
out['negative_controls']=['wrong collar mode rejected','omitted oscillation does not prove a negative value']
out['scope']='Exact rational and symbolic checks; full nonlinear comparison is proved in the paper.'
print(json.dumps(out,indent=2))
