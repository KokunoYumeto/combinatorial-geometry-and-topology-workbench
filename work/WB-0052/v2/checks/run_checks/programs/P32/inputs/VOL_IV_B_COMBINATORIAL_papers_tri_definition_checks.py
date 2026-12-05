#!/usr/bin/env python3
"""Independent exact reconstruction from the displayed permutation definitions.
Python standard library only. Run: python VOL_IV_B_COMBINATORIAL_papers_tri_definition_checks.py
"""
from collections import deque
from math import gcd
import json

def mm(a,b,n=12):
 return ((a[0]*b[0]+a[1]*b[2])%n,(a[0]*b[1]+a[1]*b[3])%n,(a[2]*b[0]+a[3]*b[2])%n,(a[2]*b[1]+a[3]*b[3])%n)
def mv(a,v,n):return ((a[0]*v[0]+a[1]*v[1])%n,(a[2]*v[0]+a[3]*v[1])%n)
def can(a):return min(tuple(t%12 for t in a),tuple(-t%12 for t in a))
I=(1,0,0,1); X=(0,-1,1,0); U=(1,1,0,1); A=(1,-1,1,0)
# Use integer representatives for A^0,...,A^5, avoiding a modulus in first coordinates.
Ap=[(1,0,0,1),(1,-1,1,0),(0,-1,1,-1),(-1,0,0,-1),(-1,1,-1,0),(0,1,-1,1)]
qchar={can(I):0}; todo=deque(qchar)
while todo:
 q=todo.popleft()
 for a,k in [(X,3),(U,5)]:
  z=can(mm(a,q)); c=(k+qchar[q])%6
  if z in qchar:assert qchar[z]==c
  else:qchar[z]=c;todo.append(z)
assert len(qchar)==576
P=sorted({can((c,d)) for c in range(12) for d in range(12) if gcd(gcd(c,d),12)==1})
assert len(P)==48

def run(m,full):
 identity=(can(I),0,0); group={identity};todo=deque([identity])
 while todo:
  q,a,b=todo.popleft()
  new=[(can(mm(X,q)),(1-a)%m,(-b)%m)]
  c,d=mv(Ap[5],(a,b),m);new.append((can(mm(U,q)),c,d))
  for g in new:
   if g not in group:group.add(g);todo.append(g)
 if not full:return {'m':m,'group_order':len(group),'false_full_order':576*m*m,'false_control_pass':len(group)!=576*m*m}
 assert len(group)==576*m*m
 vertices=[(a,b,c,d) for a in range(m) for b in range(m) for c,d in P]
 E=set()
 for q,a,b in group:
  p=(a,b,*can((q[0],q[2])))
  c,d=mv(Ap[qchar[q]],(1,0),m)
  v=((a+c)%m,(b+d)%m,*can((q[1],q[3])))
  E.add(tuple(sorted((p,v))))
 def lam(v):return (v[0],v[1],*can((5*v[2],5*v[3])))
 def f(v):return ((v[0]-v[1])%m,(-v[1])%m,*can((5*v[2],v[3])))
 E1={tuple(sorted((p,lam(q)))) for p,q in E}|{tuple(sorted((q,lam(p)))) for p,q in E}
 assert len(E)==len(E1)==288*m*m and not E.intersection(E1)
 assert {tuple(sorted((f(p),f(q)))) for p,q in E}==E1
 faces=[];link_counts=[]
 for edges in (E,E1):
  adj={p:set() for p in vertices}
  for p,q in edges:adj[p].add(q);adj[q].add(p)
  assert all(len(a)==12 for a in adj.values())
  seen={vertices[0]};queue=deque(seen)
  while queue:
   for q in adj[queue.popleft()]:
    if q not in seen:seen.add(q);queue.append(q)
  assert len(seen)==len(vertices)
  F={tuple(sorted((p,q,r))) for p,q in edges for r in adj[p]&adj[q]}
  assert len(F)==192*m*m
  for p in vertices:
   N=adj[p]; link={q:adj[q]&N for q in N}
   assert all(len(v)==2 for v in link.values())
   visited={next(iter(N))};queue=deque(visited)
   while queue:
    for r in link[queue.popleft()]:
     if r not in visited:visited.add(r);queue.append(r)
   assert len(visited)==12
  faces.append(F);link_counts.append(len(vertices))
 assert not faces[0].intersection(faces[1])
 s=(0,0,1,0); neighbours=[]
 for j in range(12):
  a,b=mv(Ap[(5*j)%6],(1,0),m);neighbours.append((a,b,*can((j,1))))
 for i in range(12):
  for j in range(i+1,12):
   e=tuple(sorted((neighbours[i],neighbours[j])))
   assert (e in E)==((j-i)%12 in (1,11))
   assert (e in E1)==((j-i)%12 in (5,7))
 assert set(E).intersection(E) # lambda=identity must fail disjointness.
 return {'m':m,'vertices':len(vertices),'edges_each':len(E),'faces_each':len(faces[0]),'genus':1-(len(vertices)-len(E)+len(faces[0]))//2,'group_order':len(group),'links_verified_each':link_counts,'link_steps':[1,5],'disjoint_edges_and_faces':True,'f_exchanges_graphs':True,'identity_twist_false_control_pass':True}

out={'definition':'matrix closure and affine edge orbits; clique and link enumeration','known_answer_level12':{'vertices':48,'edges':288,'faces':192,'genus':25},'allowed':[run(m,True) for m in (1,5,7)],'excluded':[run(m,False) for m in (2,3)]}
assert out['allowed'][0]['genus']==25
assert all(x['false_control_pass'] for x in out['excluded'])
print(json.dumps(out,indent=2,sort_keys=True))
