#!/usr/bin/env python3
"""Fresh coefficient-level checks of the all-rank quadratic statements.
No external inputs or packages. Finite tests supplement the uniform proof.
"""
from itertools import product,combinations
from fractions import Fraction
from pathlib import Path
import json,sys

def rank(A,p):
 A=[[a%p for a in row] for row in A];r=0
 if not A:return 0
 for j in range(len(A[0])):
  pivot=next((i for i in range(r,len(A)) if A[i][j]),None)
  if pivot is None:continue
  A[r],A[pivot]=A[pivot],A[r];v=pow(A[r][j],-1,p);A[r]=[a*v%p for a in A[r]]
  for i in range(len(A)):
   if i!=r and A[i][j]:v=A[i][j];A[i]=[(a-v*b)%p for a,b in zip(A[i],A[r])]
  r+=1
  if r==len(A):break
 return r

def kernel(A,p):
 A=[[a%p for a in row] for row in A];r=0;pv=[];n=len(A[0])
 for j in range(n):
  pivot=next((i for i in range(r,len(A)) if A[i][j]),None)
  if pivot is None:continue
  A[r],A[pivot]=A[pivot],A[r];v=pow(A[r][j],-1,p);A[r]=[a*v%p for a in A[r]]
  for i in range(len(A)):
   if i!=r and A[i][j]:v=A[i][j];A[i]=[(a-v*b)%p for a,b in zip(A[i],A[r])]
  pv.append(j);r+=1
  if r==len(A):break
 out=[]
 for j in set(range(n))-set(pv):
  v=[0]*n;v[j]=1
  for i,k in enumerate(pv):v[k]=-A[i][j]%p
  out.append(v)
 return out

def det(A):
 A=[[Fraction(x) for x in row] for row in A];d=Fraction(1);n=len(A)
 for i in range(n):
  k=next((k for k in range(i,n) if A[k][i]),None)
  if k is None:return 0
  if k!=i:A[i],A[k]=A[k],A[i];d=-d
  v=A[i][i];d*=v
  for j in range(i+1,n):
   t=A[j][i]/v
   for k in range(i,n):A[j][k]-=t*A[i][k]
 assert d.denominator==1
 return int(d)

def continuant(b):
 d0,d1=1,2
 for beta in b:d0,d1=d1,2*d1-beta*d0
 return d1

def case(m,p,b):
 c=[1]
 for beta in b:c.append(c[-1]*beta)
 H=[[0]*m for _ in range(m)]
 for i in range(m):H[i][i]=2*c[i]
 for i in range(m-1):H[i][i+1]=H[i+1][i]=-c[i+1]
 K=[[0]*(m+1) for _ in range(m+1)]
 K[0][1]=K[1][0]=-1
 for i in range(m):
  for j in range(m):K[i+1][j+1]=H[i][j]
 B=1
 for v in c:B*=v
 dh,dk=det(H),det(K)
 assert dh==B*continuant(b) and dk==-B*continuant(b[1:])
 def q(v):return (sum(c[i]*v[i]**2 for i in range(m))-sum(c[i+1]*v[i]*v[i+1] for i in range(m-1)))%p
 def F(v):return (q(v[1:])-v[0]*v[1])%p
 for A,f in ((H,q),(K,F)):
  n=len(A);D=det(A)//(2 if n%2 else 1);rad=kernel(A,p)
  smooth=(not rad) or (p==2 and len(rad)==1 and f(rad[0])!=0)
  assert (D%p!=0)==smooth,(m,p,b,'smoothness',n,D,rad)
 centre=rank(H,p)==rank([row+[1 if i==0 else 0] for i,row in enumerate(H)],p)
 if all(beta%p for beta in b):assert centre==(dh%p!=0)
 # Matrices on formal degree<=2 polynomials, never function-value interpolation.
 exps=[(0,)*m]
 for i in range(m):v=[0]*m;v[i]=1;exps.append(tuple(v))
 for i in range(m):
  for j in range(i,m):v=[0]*m;v[i]+=1;v[j]+=1;exps.append(tuple(v))
 ix={e:i for i,e in enumerate(exps)};n=len(exps)
 def pmul(f,g):
  h={}
  for a,aa in f.items():
   for bb,bv in g.items():
    z=tuple(x+y for x,y in zip(a,bb));h[z]=(h.get(z,0)+aa*bv)%p
  return {a:v for a,v in h.items() if v}
 equations=[]
 for k in range(m):
  forms=[{exps[1+i]:1} for i in range(m)]
  forms[k]={exps[1+k]:-1%p}
  if k:forms[k][exps[k]]=1
  if k<m-1:forms[k][exps[k+2]]=b[k]%p
  if k==0:forms[k][exps[0]]=1
  T=[[0]*n for _ in range(n)]
  for j,e in enumerate(exps):
   f={exps[0]:1}
   for i,power in enumerate(e):
    for _ in range(power):f=pmul(f,forms[i])
   for a,v in f.items():T[ix[a]][j]=v
   T[j][j]-=1
  equations.extend(T)
 assert n-rank(equations,p)==2,(m,p,b,'invariant dimension')
 return dict(m=m,p=p,b=list(b),detH=dh%p,centre=centre,quadric_disc=(dh//(2 if m%2 else 1))%p,compact_disc=(dk//(2 if (m+1)%2 else 1))%p)

if __name__=='__main__':
 cases=[]
 for p,ms in ((2,range(2,7)),(3,range(2,6)),(5,range(2,5))):
  for m in ms:
   for b in product(range(p),repeat=m-1):cases.append(case(m,p,b))
 # A singular polar form can have a centre when a neighbouring coefficient vanishes.
 control=next(x for x in cases if x['m']==2 and x['p']==3 and x['b']==[0])
 assert control['centre'] and control['detH']==0
 # In F4, t^2=t+1: q(t,0,1)=t^2+t=1, while H(t,0,1)=0.
 # Thus smooth direction conic does not imply a nonsingular polar matrix or a centre.
 def f4mul(a,b):
  r=0
  for i in range(2):
   for j in range(2):
    if (a>>i)&1 and (b>>j)&1:r^=1<<(i+j)
  if r&4:r^=7
  return r
 t=2;assert f4mul(t,t)^t==1
 result=dict(cases=len(cases),ranks=sorted(set(x['m'] for x in cases)),characteristics=[2,3,5],all_degree_two_invariant_spaces_dimension_two=True,all_polar_and_half_discriminants_match_geometric_smoothness=True,all_centres_match_determinant_when_neighbouring_coefficients_nonzero=True,false_centre_criterion_without_neighbour_hypothesis_rejected=control,false_polar_determinant_criterion_in_odd_characteristic_two_rejected=True,characteristic_two_golden_conic_radical_quadratic_value=1)
 out=json.dumps(result,sort_keys=True,indent=2)+'\n'
 if len(sys.argv)>1:Path(sys.argv[1]).write_text(out)
 print(out)
