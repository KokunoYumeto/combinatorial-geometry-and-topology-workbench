#!/usr/bin/env python3
"""Independent referee computations from displayed defining matrices; stdlib only.
Writes only the report passed as argv[1], and reads no inherited certificates.
"""
from itertools import combinations, product
from collections import deque, Counter
from math import gcd
from functools import reduce
from pathlib import Path
import json, sys
Z=(0,0); O=(1,0)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]+a[1]*b[1], a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def sm(xs): return reduce(add,xs,Z)
def dot(x,y): return sm(mul(a,b) for a,b in zip(x,y))
def matmul(a,b): return tuple(tuple(dot(row,col) for col in zip(*b)) for row in a)
def ident(n): return tuple(tuple(O if i==j else Z for j in range(n)) for i in range(n))
def col(a,j): return tuple(row[j] for row in a)
def wedge(u,v): return tuple(sub(mul(u[i],v[j]),mul(u[j],v[i])) for i,j in combinations(range(len(u)),2))
def det3(a,b,c):
 return sub(add(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0])))),mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0]))))
def wedge3(a,b,c): return tuple(det3(tuple(a[i] for i in ix),tuple(b[i] for i in ix),tuple(c[i] for i in ix)) for ix in combinations(range(4),3))
def iszero(x): return all(a==Z for a in x)
def same(a,b): return iszero(wedge(a,b))
def ideal_gcd(xs,golden):
 if not golden: return reduce(gcd,(abs(u) for u,v in xs),0)
 vs=[x for u,v in xs for x in ((u,v),(v,u-v))]
 return reduce(gcd,(abs(a*d-b*c) for (a,b),(c,d) in combinations(vs,2)),0)
def Echeck(name,a,b,golden,expected):
 nO=neg(O); oneb=add(O,b)
 ss=[((nO,a,a,O),(Z,O,Z,Z),(Z,Z,O,Z),(Z,Z,Z,O)),((Z,O,neg(oneb),Z),(O,Z,oneb,Z),(Z,Z,O,Z),(Z,Z,Z,O)),((O,Z,Z,Z),(Z,Z,O,Z),(Z,O,Z,Z),(Z,Z,Z,O))]
 I=ident(4); queue=deque([(I,I,0)]); seen={I}; mats=[]; invs=[]; depths=[]
 while queue:
  g,gi,d=queue.popleft(); mats.append(g); invs.append(gi); depths.append(d)
  for s in ss:
   h=matmul(s,g)
   if h not in seen:
    seen.add(h); queue.append((h,matmul(gi,s),d+1))
  assert len(seen)<=120, (name,'group did not close')
 pts=[]; lines=[]; planes=[]; flags=set()
 for g,gi in zip(mats,invs):
  p=col(g,3); u=col(g,0); w=wedge(u,p); n=gi[2]
  if p not in pts: pts.append(p)
  li=next((i for i,(ww,uu,pp) in enumerate(lines) if same(w,ww)),None)
  if li is None: li=len(lines); lines.append((w,u,p))
  fi=next((i for i,nn in enumerate(planes) if same(n,nn)),None)
  if fi is None: fi=len(planes); planes.append(n)
  flags.add((pts.index(p),li,fi))
 nv,ne,nf=len(pts),len(lines),len(planes)
 assert (nv,ne,nf,len(mats),max(depths))==tuple(expected),(name,'counts',(nv,ne,nf,len(mats),max(depths)))
 counts=Counter(); incVE=set(); incVF=set(); incEF=set()
 def test(key,coeff):
  assert not iszero(coeff)
  g=ideal_gcd(coeff,golden)
  assert g==1,(name,key,coeff,g)
  counts[key]+=1
 for p,p2 in combinations(pts,2): test('VV',[sub(a,b) for a,b in zip(p,p2)])
 for (w,_,_),(ww,_,_) in combinations(lines,2): test('EE',wedge(w,ww))
 for n,nn in combinations(planes,2): test('FF',wedge(n,nn))
 for i,p in enumerate(pts):
  for j,(w,u,v) in enumerate(lines):
   cc=wedge3(p,u,v)
   if iszero(cc): incVE.add((i,j))
   else: test('VE',cc)
  for j,n in enumerate(planes):
   cc=[dot(n,p)]
   if iszero(cc): incVF.add((i,j))
   else: test('VF',cc)
 for i,(w,u,v) in enumerate(lines):
  for j,n in enumerate(planes):
   cc=[dot(n,u),dot(n,v)]
   if iszero(cc): incEF.add((i,j))
   else: test('EF',cc)
 full={(i,j,k) for i,j in incVE for jj,k in incEF if jj==j}
 assert full==flags and len(full)==len(mats)
 for j in range(ne):
  assert sum(jj==j for i,jj in incVE)==sum(jj==j for jj,k in incEF)==2
 for i,k in incVF: assert sum((i,j,k) in full for j in range(ne))==2
 for i in range(nv):
  es={j for ii,j in incVE if ii==i}; fs={k for ii,k in incVF if ii==i}
  graph={('e',j):{('f',k) for k in fs if (j,k) in incEF} for j in es}
  graph.update({('f',k):{('e',j) for j in es if (j,k) in incEF} for k in fs})
  reached={next(iter(graph))}; todo=list(reached)
  while todo:
   v=todo.pop()
   for w in graph[v]-reached: reached.add(w);todo.append(w)
  assert len(reached)==len(graph)
 return dict(name=name,counts=[nv,ne,nf,len(mats),max(depths)],unit_test_counts=dict(counts),total=sum(counts.values()),flag_bijection=True,vertex_residues_connected=True)
def Dcheck():
 p=13
 def norm(g):
  a=next(x for x in g if x); c=pow(a,-1,p)
  return tuple(x*c%p for x in g)
 def mm(a,b): return norm(((a[0]*b[0]+a[1]*b[2])%p,(a[0]*b[1]+a[1]*b[3])%p,(a[2]*b[0]+a[3]*b[2])%p,(a[2]*b[1]+a[3]*b[3])%p))
 def inv(a): return norm((a[3],-a[1]%p,-a[2]%p,a[0]))
 I=(1,0,0,1); x=norm((0,1,12,0)); y=norm((1,2,5,11)); z=inv(mm(x,y)); a=norm((1,10,5,12)); h=norm((1,7,7,12))
 def cyc(g):
  ar=[I]; w=g
  while w!=I: ar.append(w);w=mm(w,g)
  return ar
 assert [len(cyc(k)) for k in (x,y,z,a,h)]==[2,3,7,2,2]
 gg={I}; todo=[I]
 while todo:
  g=todo.pop()
  for s in (x,y):
   v=mm(g,s)
   if v not in gg: gg.add(v);todo.append(v)
 assert len(gg)==1092
 U=cyc(z)
 def cos(g): return min(mm(g,u) for u in U)
 S=sorted({cos(g) for g in gg}); si={g:i for i,g in enumerate(S)}
 E={frozenset((si[cos(g)],si[cos(mm(g,x))])) for g in gg}
 F={frozenset((si[cos(g)],si[cos(mm(g,y))],si[cos(mm(mm(g,y),y))])) for g in gg}
 assert (len(S),len(E),len(F))==(156,546,364)
 lam={i:si[cos(mm(g,a))] for i,g in enumerate(S)}
 assert all(lam[i]!=i and lam[lam[i]]==i for i in lam)
 lE={frozenset(lam[i] for i in e) for e in E}
 assert not E&lE
 adj={i:set() for i in range(156)}
 for e in E:
  i,j=tuple(e);adj[i].add(j);adj[j].add(i)
 base=si[cos(I)]; dist={base:0};todo=deque([base])
 while todo:
  i=todo.popleft()
  for j in adj[i]-dist.keys(): dist[j]=dist[i]+1;todo.append(j)
 assert dist[lam[base]]==5
 part={i:min(i,lam[i]) for i in range(156)}
 ee={frozenset(part[i] for i in e) for e in E}; ff={frozenset(part[i] for i in f) for f in F}; vv=set(part.values())
 assert (len(vv),len(ee),len(ff))==(78,546,364)
 assert all(len(e)==2 for e in ee) and all(len(f)==3 for f in ff)
 newflags={(v,e,f) for f in ff for e in ee if e<=f for v in e}
 assert len(newflags)==2184
 comps=[]
 for v in vv:
  ve={e for e in ee if v in e}; vf={f for f in ff if v in f}
  graph={('e',e):{('f',f) for f in vf if e<=f} for e in ve}
  graph.update({('f',f):{('e',e) for e in ve if e<=f} for f in vf})
  assert all(len(ns)==2 for ns in graph.values())
  rest=set(graph); cs=[]
  while rest:
   i=rest.pop();todo=[i];size=1
   while todo:
    j=todo.pop()
    for k in graph[j]&rest: rest.remove(k);todo.append(k);size+=1
   cs.append(size)
  assert sorted(cs)==[14,14];comps.append(cs)
 # Check the actual reflected group on the folded vertices.
 def theta(g): return mm(mm(h,g),inv(h))
 rr={i:si[cos(mm(theta(g),x))] for i,g in enumerate(S)}
 assert all(rr[rr[i]]==i and rr[lam[i]]==lam[rr[i]] for i in rr)
 assert {frozenset(rr[i] for i in e) for e in E}==E
 assert {frozenset(rr[i] for i in f) for f in F}==F
 vlist=sorted(vv);vi={v:i for i,v in enumerate(vlist)}
 def per(g):return tuple(vi[part[si[cos(mm(g,S[v]))]]] for v in vlist)
 rp=tuple(vi[part[rr[v]]] for v in vlist);xp=per(x);yp=per(y)
 def cp(f,g):return tuple(f[g[i]] for i in range(len(f)))
 gens=[rp,cp(rp,yp),cp(rp,xp)]
 assert all(cp(g,g)==tuple(range(78)) for g in gens)
 perms={tuple(range(78))}; todo=list(perms)
 while todo:
  pp=todo.pop()
  for g in gens:
   v=cp(g,pp)
   if v not in perms:perms.add(v);todo.append(v)
 assert len(perms)==2184
 # Recompute every double-coset orbit and its neighbour set independently.
 def dbl(g): return min(mm(mm(ui,g),uj) for ui in U for uj in U)
 reps=sorted({dbl(g) for g in S}); neighbours={g:{dbl(mm(mm(g,u),x)) for u in U} for g in reps}
 return dict(group=1092,old=[156,546,364],distance_histogram=dict(sorted(Counter(dist.values()).items())),pair_distance=5,disjoint_edge_orbits=True,folded=[78,546,364],flags=2184,generated_folded_group=2184,vertex_residue_components=[14,14],double_cosets=len(reps),double_coset_neighbours=[dict(rep=r,neighbours=sorted(neighbours[r])) for r in reps],false_connected_residue_control_rejected=True)
def Acheck():
 def F(n,u,q):
  if n<=2:return 1%q
  arr=[0,1]
  for j in range(1,n): arr.append((u*arr[-1]-arr[-2])%q)
  return arr[n//2] if n%2==0 else (arr[n//2+1]+arr[n//2])%q
 def mm(A,B,q): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3))%q for j in range(3)) for i in range(3))
 I=((1,0,0),(0,1,0),(0,0,1));num=0
 for q in range(2,26):
  for u in range(q):
   M=((u,(-1)%q,1),(1,0,0),(0,0,1));g=I
   for n in range(1,61):
    g=mm(g,M,q);assert (g==I)==(F(n,u,q)==0),(q,u,n)
    num+=1
 return dict(residue_ring_closure_comparisons=num,moduli=list(range(2,26)),powers=list(range(1,61)))
def Bcheck():
 out=[]
 for n in (3,5,7,9,11,15,21,25,27,33,35):
  prim=[(a,c) for a in range(n) for c in range(n) if gcd(gcd(a,c),n)==1]
  v={(a*c%n,-a*a%n,c*c%n) for a,c in prim}
  L={p for p in v if p[0]==0 and (p[2]-p[1])%n==1}
  P={p for p in v if (p[2]-p[0]-p[1])%n==1}
  roots=[u for u in range(n) if u*u%n==1];C=sum((a*a+3*b*b)%n==1 for a in range(n) for b in range(n))
  assert len(v)==len(prim)//len(roots) and len(L)==len(roots) and len(P)==C//len(roots)
  ef=len(L)//2;ff=len(P)//3
  assert len(L)%2==len(P)%3==0
  out.append(dict(n=n,vertices=len(v),points_per_line=len(L),points_per_plane=len(P),edge_fibre=ef,face_fibre=ff))
 assert next(o for o in out if o['n']==15)['edge_fibre']==2
 assert next(o for o in out if o['n']==9)['face_fibre']==3
 return dict(levels=out,false_all_supports_injective_control_rejected=True)
def Ccheck():
 p=5
 def N(a): return (a[0]*a[0]+a[0]*a[1]+a[1]*a[1])%p
 def B(a,b): return (2*a[0]*b[0]+a[0]*b[1]+a[1]*b[0]+2*a[1]*b[1])%p
 D=[a for a in product(range(p),repeat=2) if N(a)==1];P=list(product(range(p),repeat=2))
 E={frozenset((a,b)) for a,b in combinations(P,2) if N(((a[0]-b[0])%p,(a[1]-b[1])%p))==1}
 F={c:frozenset(a for a in P if N(((a[0]-c[0])%p,(a[1]-c[1])%p))==1) for c in P}
 flags={(a,e,c) for e in E for c,f in F.items() if e<=f for a in e}
 assert len(E)==75 and len(flags)==300 and all(len(f)==6 for f in F.values())
 assert all(sum(e<=f for f in F.values())==2 for e in E)
 graph={('d',d):{('c',c) for c in D if B(c,d)==1} for d in D}
 graph.update({('c',c):{('d',d) for d in D if B(c,d)==1} for c in D});rest=set(graph);sizes=[]
 while rest:
  todo=[rest.pop()];count=1
  while todo:
   for j in graph[todo.pop()]&rest:rest.remove(j);todo.append(j);count+=1
  sizes.append(count)
 assert sorted(sizes)==[6,6]
 return dict(vertices=25,edges=75,planes=25,flags=300,residue_components=sorted(sizes),false_connected_residue_control_rejected=True)
if __name__=='__main__':
 rows=[('tetrahedron',(-1,0),(-1,0),False,[4,6,4,24,6]),('cube',(0,0),(-1,0),False,[8,12,6,48,9]),('octahedron',(-1,0),(0,0),False,[6,12,8,48,9]),('icosahedron',(-1,0),(0,1),True,[12,30,20,120,15]),('dodecahedron',(0,1),(-1,0),True,[20,30,12,120,15]),('great icosahedron',(-1,0),(-1,-1),True,[12,30,20,120,15]),('great stellated dodecahedron',(-1,-1),(-1,0),True,[20,30,12,120,15]),('great dodecahedron',(0,1),(-1,-1),True,[12,30,12,120,9]),('small stellated dodecahedron',(-1,-1),(0,1),True,[12,30,12,120,9])]
 results={'author':'Independent referee; GPT-6 Astra Pro; no separate effort setting exposed','E':[Echeck(*r) for r in rows],'D':Dcheck(),'A':Acheck(),'B':Bcheck(),'C':Ccheck()}
 assert sum(r['total'] for r in results['E'])==9907
 assert ideal_gcd([(2,0),Z,Z],False)==2
 assert ideal_gcd([O,Z,Z],False)==1
 results['unit_control']={'known_tetrahedral_separation':True,'false_universal_separation_of_0_and_2e1_rejected':True}
 text=json.dumps(results,indent=2,sort_keys=True)+'\n'
 if len(sys.argv)>1:Path(sys.argv[1]).write_text(text)
 print(text)
