#!/usr/bin/env python3
"""Exact adversarial checks for finite cap-jet recovery; Python 3 + SymPy.

Run from any empty working folder:
  python /path/to/VOL_IV_B_COMBINATORIAL_papers_finite_jets.py
The program generates its input from definitions and writes nothing.
It is a finite check of identities/examples, not a proof of the theorem.
CC0 1.0; GPT-6 Astra Pro, 2 December 2026.
"""
import sympy as S

z, t = S.symbols('z t')

def schwarz(f, v):
    return S.diff(f, v, 3)/S.diff(f, v) - S.Rational(3, 2)*(S.diff(f, v, 2)/S.diff(f, v))**2

def sextic(p, q, c, v, derivative_coefficient=S.Rational(5, 8)):
    return S.factor(q*q*p-S.diff(q,v,2)*q/2+derivative_coefficient*S.diff(q,v)**2-c*q**3)

def trunc(f, v, order):
    return S.series(f, v, 0, order).removeO().expand()

def connection(a, b, c):
    return a/z**2+b/(z-1)**2+(c-a-b)/(z*(z-1))

def cap_jet(length_parameters, order=7):
    """Use Frobenius solutions of y''+P*y/2=0, not cap coefficient formulas."""
    l0,l1,l2=map(S.Rational,length_parameters)
    a,b,c=[(1+l*l)/2 for l in (l0,l1,l2)]
    p=connection(a,b,c)
    regular=trunc(p-a/z**2,z,order)
    solutions=[]
    for sign in (1,-1):
        coeff=[S.Integer(1)]
        for k in range(1,order):
            rhs=sum(regular.coeff(z,j)*coeff[k-j-2]/2 for j in range(-1,k-1))
            coeff.append(S.simplify(-rhs/(k*(k+sign*S.I*l0))))
        solutions.append(sum(v*z**k for k,v in enumerate(coeff)))
    # Formal logarithm and exponential by polynomial convolution.
    logs=[]
    for f in solutions:
        u=f-1
        logs.append(trunc(sum((-1)**(j+1)*u**j/S.Integer(j) for j in range(1,order)),z,order))
    log_h=trunc((logs[0]-logs[1])/(S.I*l0),z,order)
    exp=S.Integer(1);power=S.Integer(1)
    for j in range(1,order):
        power=trunc(power*log_h,z,order)
        exp+=power/S.factorial(j)
    return trunc(z*exp,z,order+1), (a,b,c)

def reconstruct(h, order):
    a,b,c=S.symbols('A0 A1 Ainf')
    v=trunc(S.diff(h,z)/h,z,order)
    sh=trunc(schwarz(h,z),z,order-2)
    residual=trunc(connection(a,b,c)-sh-a*v*v,z,order-2)
    equations=[residual.coeff(z,j) for j in range(-1,order-2)]
    return S.linsolve(equations,(a,b,c))

def main():
    h=z+2*z*z+S.Rational(3,5)*z**3
    q=(S.diff(h,z)/h)**2
    p=schwarz(h,z)+S.Rational(7,3)*q
    assert sextic(p,q,S.Rational(7,3)-S.Rational(1,2),z)==0
    print('PASS: logarithmic cap Schwarzian gives the sextic identity')

    p=connection(S.Rational(3,2),S.Rational(5,2),S.Rational(7,2))
    q=1/z**2+2/(z-1)**2+1/(z*(z-1))
    f=t+t*t
    qt=q.subs(z,f)*S.diff(f,t)**2
    pt=p.subs(z,f)*S.diff(f,t)**2+schwarz(f,t)
    c=S.Rational(4,3)
    assert S.factor(sextic(pt,qt,c,t)-sextic(p,q,c,z).subs(z,f)*S.diff(f,t)**6)==0
    print('PASS: sextic covariance under the non-Mobius map z=t+t^2')
    wrong=S.factor(sextic(pt,qt,c,t,S.Rational(3,8))-sextic(p,q,c,z,S.Rational(3,8)).subs(z,f)*S.diff(f,t)**6)
    assert wrong!=0 and wrong.subs(t,S.Rational(1,10))!=0
    print('PASS negative control: replacing 5/8 by 3/8 breaks covariance')

    for m in (-1,1,2,5):
        coefficient=S.simplify((S.diff(z**m,z,2)/(2*z**m)-S.Rational(5,8)*(S.diff(z**m,z)/(z**m))**2)*z**2)
        assert coefficient==-S.Rational(m*(m+4),8)
    print('PASS: zero and simple-pole obstruction coefficients')

    for lengths in [(1,0,0),(1,1,1),(1,2,1),(2,0,3),(3,2,4)]:
        h,expected=cap_jet(lengths)
        actual=list(reconstruct(h,7))
        assert actual==[expected], (lengths,actual,expected)
        print('PASS: order-7 recovery from Frobenius jets, lambda =',lengths)
    h,_=cap_jet((1,1,1),order=2)
    low=list(reconstruct(h,2))[0]
    assert any(v.free_symbols for v in low)
    print('PASS negative control: two normalized coefficients do not recover all three lengths')

    a=S.symbols('A')
    assert sextic(a/z**2,1/z**2,a-S.Rational(1,2),z)==0
    print('PASS negative control: the unstable two-punctured cylinder has h=z at every circumference')
    print('All exact finite-jet checks passed; the genus-dependent theorem is proved in the manuscript.')

if __name__=='__main__':
    main()
