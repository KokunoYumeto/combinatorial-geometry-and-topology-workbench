#!/usr/bin/env python3
"""Exact checks from the defining permutations; no theorem count enters generation.
Usage: python VOL_IV_B_COMBINATORIAL_papers_triangulation_family_check.py
Standard library only. Integer m is the coefficient modulus, never the Farey level.
"""
from collections import deque, Counter
from itertools import product, combinations
from math import gcd
import json

def mm(a,b,n):
 return tuple((a[2*i]*b[j]+a[2*i+1]*b[j+2])%n for i in range(2) for j in range(2))
def mv(a,v,n):return ((a[0]*v[0]+a[1]*v[1])%n,(a[2]*v[0]+a[3]*v[1])%n)
def cp(v):return min(tuple(v),tuple(-a%12 for a in v))
def cq(q):return min(tuple(q),tuple(-a%12 for a in q))
def mp(a,n,k):
 out=(1%n,0,0,1%n)
 for _ in range(k):out=mm(out,a,n)
 return out
P=tuple(sorted({cp(v) for v in product(range(12),repeat=2) if gcd(v[0],v[1],12)==1}))
A=(1,-1,1,0);B=(1,-1,0,-1);X=(0,-1,1,0);U=(1,1,0,1)

def check(m,full=True):
 I=(1%m,0,0,1%m);qI=cq((1,0,0,1)); a5=mp(A,m,5)
 # Each element is an affine transformation over Z/m followed by a sign-class
 # matrix over Z/12. Its two components are multiplied directly.
 def mul(g,h):
  w,l,q=g;z,k,t=h;v=mv(l,z,m)
  return (((w[0]+v[0])%m,(w[1]+v[1])%m),mm(l,k,m),cq(mm(q,t,12)))
 e=((0,0),I,qI);x=((1%m,0),tuple(-i%m for i in I),cq(tuple(i%12 for i in X)))
 r=((0,0),a5,cq(U));gs={e};todo=[e]
 for g in todo:
  for h in (x,r):
   gh=mul(g,h)
   if gh not in gs:gs.add(gh);todo.append(gh)
 def action(g,v):
  w,l,q=g;u,p=v;t=mv(l,u,m)
  return (((w[0]+t[0])%m,(w[1]+t[1])%m),cp(mv(q,p,12)))
 def power(g,k):
  z=e
  for _ in range(k):z=mul(z,g)
  return z
 points=[(u,p) for u in product(range(m),repeat=2) for p in P];idx={v:i for i,v in enumerate(points)}
 s=((0,0),cp((1,0)));si=idx[s];xs=action(x,s)
 E0={tuple(sorted((idx[action(g,s)],idx[action(g,xs)]))) for g in todo}
 orbit={action(g,s) for g in todo};stab=[g for g in todo if action(g,s)==s]
 out={'m':m,'coprime_to_6':gcd(m,6)==1,'group_generated':len(todo),'vertices_in_orbit':len(orbit),'ambient_vertices':len(points),'stabilizer':len(stab),'edges':len(E0),'x_square':power(x,2)==e,'xr_cube':power(mul(x,r),3)==e,'r_order':next(k for k in range(1,25) if power(r,k)==e)}
 if not full:return out
 def perm(fun):return [idx[fun(v)] for v in points]
 lam=perm(lambda v:(v[0],cp(tuple(5*z%12 for z in v[1]))))
 theta=perm(lambda v:(mv(B,v[0],m),cp((v[1][0],-v[1][1]%12))))
 f=perm(lambda v:(mv(B,v[0],m),cp((5*v[1][0]%12,v[1][1]))))
 xp=perm(lambda v:action(x,v));rp=perm(lambda v:action(r,v))
 E1={tuple(sorted((a,lam[b]))) for i,j in E0 for a,b in ((i,j),(j,i))}
 def adjset(edges):
  adj=[set() for _ in points]
  for i,j in edges:adj[i].add(j);adj[j].add(i)
  return adj
 adj0=adjset(E0);adj1=adjset(E1)
 def triangles_and_links(adj):
  triangles=set();signatures=[]
  for i,ns in enumerate(adj):
   ledges={tuple(sorted((a,b))) for a in ns for b in (adj[a]&ns) if a!=b}
   for a,b in ledges:triangles.add(tuple(sorted((i,a,b))))
   la={a:set() for a in ns}
   for a,b in ledges:la[a].add(b);la[b].add(a)
   reached=set();queue=list(ns)[:1]
   for a in queue:
    if a in reached:continue
    reached.add(a);queue.extend(la[a]-reached)
   signatures.append((len(ns),len(ledges),tuple(sorted(Counter(map(len,la.values())).items())),len(reached)))
  return triangles,Counter(signatures)
 F0,L0=triangles_and_links(adj0);F1,L1=triangles_and_links(adj1)
 def image(edges,p):return {tuple(sorted((p[i],p[j]))) for i,j in edges}
 def comp(a,b):return [a[j] for j in b]
 def pp(a,k):
  b=list(range(len(a)))
  for _ in range(k):b=comp(a,b)
  return b
 fixed_r=[i for i in range(len(points)) if rp[i]==i]
 n=[];v=xs
 for _ in range(12):n.append(idx[v]);v=action(r,v)
 oldsteps=sorted({(j-k)%12 for j,k in product(range(12),repeat=2) if n[k] in adj0[n[j]]})
 newsteps=sorted({(j-k)%12 for j,k in product(range(12),repeat=2) if n[k] in adj1[n[j]]})
 U0={power(r,k) for k in range(12)};U1={mul(mul(x,u),x) for u in U0}
 lambda_element=next(g for g in todo if action(g,s)==points[lam[si]] and g[0]==(0,0) and g[2]==cq((5,0,0,5)))
 T={e,lambda_element};N={mul(t,u) for t in T for u in (e,x)};B0={mul(t,u) for t in T for u in U0}
 products={mul(mul(u,t),v) for u,t,v in product(U0,T,U1)}
 out.update({'faces':len(F0),'new_edges':len(E1),'new_faces':len(F1),'euler_characteristic':len(points)-len(E0)+len(F0),'old_link_signatures':repr(L0),'new_link_signatures':repr(L1),'edge_disjoint':E0.isdisjoint(E1),'face_disjoint':F0.isdisjoint(F1),'no_twisted_loops':all(i!=j for i,j in E1),'theta_preserves_edges':image(E0,theta)==E0,'f_exchanges_edges':image(E0,f)==E1,'lambda_preserves_edges':image(E0,lam)==E0,'f_x_f_lambda_x':comp(comp(f,xp),f)==comp(lam,xp),'f_r_f_r5':comp(comp(f,rp),f)==pp(rp,5),'fixed_r_count':len(fixed_r),'fixed_r_expected_two':set(fixed_r)=={si,lam[si]},'common_neighbours_everywhere':all(adj0[i]==adj1[lam[i]] for i in range(len(points))),'old_link_steps':oldsteps,'new_link_steps':newsteps,'subgroup_orders':[len(U0),len(U1),len(T),len(N),len(B0)],'intersections':[len(U0&U1),len(B0&N),len(B0&U1)],'ordered_products_distinct':len(products),'identity_twist_disjoint_control':E0.isdisjoint(E0),'false_same_centres_neighbours_control':all(adj0[i]==adj1[i] for i in range(len(points)))})
 assert len(todo)==576*m*m and len(orbit)==48*m*m and len(stab)==12
 assert out['x_square'] and out['xr_cube'] and out['r_order']==12
 assert len(E0)==288*m*m and len(F0)==192*m*m and F0.isdisjoint(F1)
 wanted=(12,12,((2,12),),12)
 assert set(L0)==set(L1)=={wanted}
 for key in ['edge_disjoint','no_twisted_loops','theta_preserves_edges','f_exchanges_edges','lambda_preserves_edges','f_x_f_lambda_x','f_r_f_r5','fixed_r_expected_two','common_neighbours_everywhere']:
  assert out[key],key
 assert oldsteps==[1,11] and newsteps==[5,7]
 assert out['subgroup_orders']==[12,12,2,4,24] and out['intersections']==[1,2,1] and len(products)==288
 assert not out['identity_twist_disjoint_control'] and not out['false_same_centres_neighbours_control']
 return out

if __name__=='__main__':
 results=[check(m) for m in (1,5,7,25)]
 controls=[check(m,False) for m in (2,3)]
 assert all(d['group_generated']!=576*d['m']**2 for d in controls)
 print(json.dumps({'tests':results,'removed_coprimality_negative_controls':controls,'status':'PASS'},indent=2))
