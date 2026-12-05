#!/usr/bin/env python3
"""Definition-based tests for faithful pinned polygon parameter schemes.

GPT-6 Astra Pro, 2 December 2026; separate reasoning setting not exposed.
New source-informed implementation. Standard library only, no source imports.
Checks actual affine powers and residue-field orders over finite rings,
including nonreduced rings. Also verifies trace-cyclotomic identities over Z.
Finite tests supplement the all-n proof; they do not prove it by extrapolation.
"""
import argparse,json,math

def trim(p):
 p=list(p)
 while len(p)>1 and p[-1]==0:p.pop()
 return p
def add(p,q):
 return trim([(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))])
def scale(c,p):return trim([c*x for x in p])
def mul(p,q):
 out=[0]*(len(p)+len(q)-1)
 for i,a in enumerate(p):
  for j,b in enumerate(q):out[i+j]+=a*b
 return trim(out)
def exact_div(p,q):
 p=trim(p);q=trim(q);out=[0]*max(1,(len(p)-len(q)+1))
 while p!=[0] and len(p)>=len(q):
  k=len(p)-len(q);a,r=divmod(p[-1],q[-1]);assert r==0
  out[k]=a
  for i,b in enumerate(q):p[i+k]-=a*b
  p=trim(p)
 assert p==[0]
 return trim(out)
def divisors(n):return [d for d in range(1,n+1) if n%d==0]
def prime_divisors(n):return [p for p in range(2,n+1) if n%p==0 and all(p%d for d in range(2,math.isqrt(p)+1))]
def isprime(n):return n>=2 and len(prime_divisors(n))==1 and prime_divisors(n)[0]==n

class Ring:
 def __init__(self,n,kind='integer'):
  self.n=n;self.kind=kind;self.zero=(0,0);self.one=(1,0)
  self.c,self.d=((1,1) if kind=='field4' else (-1,0) if kind=='field9' else (0,0))
 def plus(self,a,b):return ((a[0]+b[0])%self.n,(a[1]+b[1])%self.n)
 def times(self,a,b):
  return ((a[0]*b[0]+self.c*a[1]*b[1])%self.n,(a[0]*b[1]+a[1]*b[0]+self.d*a[1]*b[1])%self.n)
 def elt(self,a):return (a%self.n,0)
 def sum(self,xs):
  z=self.zero
  for x in xs:z=self.plus(z,x)
  return z
 def unit(self,a):return math.gcd(a[0]*(a[0]+self.d*a[1])-self.c*a[1]*a[1],self.n)==1
 def elements(self):return [(a,b) for a in range(self.n) for b in (range(self.n) if self.kind!='integer' else [0])]
 def residues(self,a):
  if self.kind=='integer':return [(Ring(p),a) for p in prime_divisors(self.n)]
  if self.kind=='dual':return [(Ring(self.n),(a[0],0))]
  return [(self,a)]
 def label(self):return f'{self.kind}_{self.n}'

def evaluate(p,a,R):
 x=R.zero
 for c in reversed(p):x=R.plus(R.times(x,a),R.elt(c))
 return x
def mm(a,b,R):
 return tuple(R.sum(R.times(a[3*i+k],b[3*k+j]) for k in range(3)) for i in range(3) for j in range(3))
def identity(R):return tuple(R.one if i==j else R.zero for i in range(3) for j in range(3))
def power_data(alpha,R,maximum):
 alpha=(alpha[0]%R.n,alpha[1]%R.n)
 M=(alpha,R.elt(-1),R.one,R.one,R.zero,R.zero,R.zero,R.zero,R.one)
 I=identity(R);P=I;closed=set();point_closed=set()
 for k in range(1,maximum+1):
  P=mm(P,M,R)
  if P==I:closed.add(k)
  if P[2]==R.zero and P[5]==R.zero:point_closed.add(k)
 return closed,point_closed

def main():
 a=argparse.ArgumentParser();a.add_argument('--output');a.add_argument('--max-n',type=int,default=60);args=a.parse_args();maximum=args.max_n
 assert maximum>=12
 S={-1:[0],0:[1]}
 C={0:[2],1:[0,1]}
 for k in range(1,maximum+1):S[k]=add([0]+S[k-1],scale(-1,S[k-2]))
 for k in range(2,maximum+1):C[k]=add([0]+C[k-1],scale(-1,C[k-2]))
 F={n:(S[n//2-1] if n%2==0 else add(S[n//2],S[n//2-1])) for n in range(1,maximum+1)}
 phi={};psi={}
 for n in range(1,maximum+1):
  p=[-1]+[0]*(n-1)+[1]
  for d in divisors(n)[:-1]:p=exact_div(p,phi[d])
  phi[n]=p
  if n>=3:
   h=(len(p)-1)//2;f=[p[h]]
   for k in range(1,h+1):f=add(f,scale(p[h+k],C[k]))
   psi[n]=f
 factors=[]
 for n in range(3,maximum+1):
  p=[1]
  for d in divisors(n):
   if d>=3:p=mul(p,psi[d])
  assert p==F[n]
  factors.append({'n':n,'F':F[n],'Psi':psi[n]})
 rings=[Ring(m) for m in range(2,31)]+[Ring(2,'field4'),Ring(3,'field9'),Ring(2,'dual'),Ring(3,'dual'),Ring(5,'dual')]
 rows=[];comparisons=0
 for R in rings:
  counts={n:0 for n in range(3,maximum+1)}
  for alpha in R.elements():
   closed,point_closed=power_data(alpha,R,maximum)
   assert closed==point_closed
   orders=[]
   for Sring,beta in R.residues(alpha):
    fibre_closed,_=power_data(beta,Sring,maximum)
    assert fibre_closed
    orders.append(min(fibre_closed))
   for n in range(3,maximum+1):
    closure=evaluate(F[n],alpha,R)==R.zero
    assert closure==(n in closed)
    definition=closure and all(order==n for order in orders)
    localized=closure and all(R.unit(evaluate(F[d],alpha,R)) for d in divisors(n) if d<n)
    denominator=1 if isprime(n) or n==4 else 2 if n%2==0 and isprime(n//2) and n//2>2 else n
    classified=R.unit(R.elt(denominator)) and evaluate(psi[n],alpha,R)==R.zero
    assert definition==localized==classified,(R.label(),alpha,n,orders,closure,localized,classified)
    counts[n]+=definition;comparisons+=1
  rows.append({'ring':R.label(),'number_of_elements':len(R.elements()),'faithful_parameter_counts':{str(n):c for n,c in counts.items() if c}})
 R3=Ring(3,'dual');c3,_=power_data((2,1),R3,maximum)
 R5=Ring(5,'dual');c5,_=power_data((2,1),R5,maximum)
 c2,_=power_data((0,0),Ring(2),maximum)
 controls={'nonreduced_triangle_fibre_exact_order_does_not_imply_global_closure':3 not in c3,'nonreduced_pentagon_parameter_is_retained':5 in c5,'false_invert_all_primes_dividing_n_rejected':evaluate(psi[5],(2,0),Ring(5))==(0,0),'false_primitive_trace_equation_alone_rejected_at_n9_p3':evaluate(psi[9],(2,0),Ring(3))==(0,0) and min(power_data((2,0),Ring(3),maximum)[0])==3,'characteristic_two_affine_order_is_four':min(c2)==4}
 assert all(controls.values())
 out={'status':'PASS','provenance':'new definition-based implementation, source-informed, not blind','maximum_n':maximum,'exact_polynomial_factorizations':factors,'finite_rings':rows,'parameter_functor_comparisons':comparisons,'controls':controls}
 s=json.dumps(out,indent=2)+'\n'
 if args.output:open(args.output,'w').write(s)
 print(s)
if __name__=='__main__':main()
