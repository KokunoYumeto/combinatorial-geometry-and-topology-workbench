#!/usr/bin/env python3
"""Exact definition-based audit of nine affine reflection models.

New implementation, informed by the printed statements and historical programs.
It is not a blind reconstruction. GPT-6 Astra Pro, 2 December 2026; separate
reasoning setting not exposed. Python standard library only.

The group is generated from affine matrices. Supports are exterior products of
actual image bases. Every forbidden incidence and support coincidence produces
an ideal in Z[t]/(t^2+t-1); its index is calculated as a lattice determinant gcd.
This tests universal unit-ideal certificates, not only reduction modulo primes.
"""
import argparse,json,math,time
from itertools import combinations,permutations
from collections import deque,Counter

class QuadraticRing:
 def __init__(self,modulus=0):self.modulus=modulus;self.zero=(0,0);self.one=(1,0)
 def elt(self,a,b=0):return (a%self.modulus,b%self.modulus) if self.modulus else (a,b)
 def plus(self,x,y):return self.elt(x[0]+y[0],x[1]+y[1])
 def minus(self,x,y):return self.elt(x[0]-y[0],x[1]-y[1])
 def times(self,x,y):return self.elt(x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
 def sum(self,xs):
  a=self.zero
  for x in xs:a=self.plus(a,x)
  return a
 def product(self,xs):
  a=self.one
  for x in xs:a=self.times(a,x)
  return a
 def inverse(self,x):
  a,b=x;n=a*a-a*b-b*b
  if self.modulus:ni=pow(n,-1,self.modulus)
  elif abs(n)==1:ni=n
  else:raise ValueError('not a unit')
  return self.elt((a-b)*ni,-b*ni)
 def normalize(self,v):
  for x in v:
   try:y=self.inverse(x)
   except ValueError:continue
   return tuple(self.times(y,z) for z in v)
  raise AssertionError('no unit coordinate in free support data')

def matmul(a,b,R):
 return tuple(R.sum(R.times(a[4*i+k],b[4*k+j]) for k in range(4)) for i in range(4) for j in range(4))
def mv(a,v,R):return tuple(R.sum(R.times(a[4*i+k],v[k]) for k in range(4)) for i in range(4))
def identity(R):return tuple(R.one if i==j else R.zero for i in range(4) for j in range(4))
def group(gs,R):
 I=identity(R);words={I:()};todo=deque([I])
 while todo:
  a=todo.popleft()
  for i,s in enumerate(gs):
   b=matmul(s,a,R)
   if b not in words:words[b]=(i,)+words[a];todo.append(b)
   if len(words)>120:raise AssertionError('group exceeded the largest asserted model')
 return words
def minor(columns,rows,R):
 k=len(columns);terms=[]
 for p in permutations(range(k)):
  sign=(-1)**sum(p[i]>p[j] for i in range(k) for j in range(i+1,k))
  terms.append(R.times(R.elt(sign),R.product(columns[j][rows[p[j]]] for j in range(k))))
 return R.sum(terms)
def exterior(columns,R):return tuple(minor(columns,rows,R) for rows in combinations(range(4),len(columns)))
def covector(columns,R):
 return tuple(R.times(R.elt((-1)**i),minor(columns,tuple(j for j in range(4) if j!=i),R)) for i in range(4))
def dot(x,y,R):return R.sum(R.times(a,b) for a,b in zip(x,y))
def ideal_index(elements):
 columns=[v for a,b in elements for v in ((a,b),(b,a-b))]
 return math.gcd(*(a*d-b*c for (a,b),(c,d) in combinations(columns,2))) if len(columns)>=2 else 0
def components(vertices,edges):
 neighbors={v:set() for v in vertices}
 for a,b in edges:neighbors[a].add(b);neighbors[b].add(a)
 sizes=[];unseen=set(vertices)
 while unseen:
  seed=next(iter(unseen));seen={seed};todo=[seed]
  while todo:
   for v in neighbors[todo.pop()]:
    if v not in seen:seen.add(v);todo.append(v)
  sizes.append(len(seen));unseen-=seen
 return sorted(sizes)

MODELS=[
 ('tetrahedron',(-1,0),(-1,0),(24,4,6,4)),
 ('cube',(0,0),(-1,0),(48,8,12,6)),
 ('octahedron',(-1,0),(0,0),(48,6,12,8)),
 ('icosahedron',(-1,0),(0,1),(120,12,30,20)),
 ('dodecahedron',(0,1),(-1,0),(120,20,30,12)),
 ('great_icosahedron',(-1,0),(-1,-1),(120,12,30,20)),
 ('great_stellated_dodecahedron',(-1,-1),(-1,0),(120,20,30,12)),
 # The inherited first_run LaTeX table reversed these two parameter pairs.
 ('small_stellated_dodecahedron',(-1,-1),(0,1),(120,12,30,12)),
 ('great_dodecahedron',(0,1),(-1,-1),(120,12,30,12))]

def check_model(model,modulus=0):
 start=time.monotonic();name,a,b,expected=model;R=QuadraticRing(modulus)
 a=R.elt(*a);b=R.elt(*b);oneplusb=R.plus(R.one,b)
 arrays=[[-1,a,a,1,0,1,0,0,0,0,1,0,0,0,0,1],
         [0,1,R.minus(R.zero,oneplusb),0,1,0,oneplusb,0,0,0,1,0,0,0,0,1],
         [1,0,0,0,0,0,1,0,0,1,0,0,0,0,0,1]]
 gs=[tuple(R.elt(x) if isinstance(x,int) else x for x in arr) for arr in arrays]
 G=group(gs,R);vertices=set();line_bases={};plane_bases={}
 for g in G:
  v=tuple(g[4*i+3] for i in range(4))
  d=tuple(g[4*i] for i in range(4));e=tuple(g[4*i+1] for i in range(4))
  vertices.add(v);line_bases[R.normalize(exterior([v,d],R))]=(v,d)
  plane_bases[R.normalize(covector([v,d,e],R))]=(v,d,e)
 vertices=sorted(vertices);lines=sorted(line_bases);planes=sorted(plane_bases)
 assert (len(G),len(vertices),len(lines),len(planes))==expected
 pv={(i,k) for i,v in enumerate(vertices) for k,f in enumerate(planes) if dot(v,f,R)==R.zero}
 lv={(i,j) for i,v in enumerate(vertices) for j,l in enumerate(lines) if all(x==R.zero for x in exterior([*line_bases[l],v],R))}
 lp={(j,k) for j,l in enumerate(lines) for k,f in enumerate(planes) if all(dot(x,f,R)==R.zero for x in line_bases[l])}
 flags={(i,j,k) for i,j in lv for j1,k in lp if j1==j}
 assert len(flags)==len(G)
 for j in range(len(lines)):
  assert sum(j1==j for i,j1 in lv)==2 and sum(j1==j for j1,k in lp)==2
 for i,k in pv:assert sum((i,j) in lv and (j,k) in lp for j in range(len(lines)))==2
 adj={};edges=[]
 for f in flags:
  for rank in range(3):
   key=(rank,tuple(f[i] for i in range(3) if i!=rank))
   adj.setdefault(key,[]).append(f)
 assert all(len(v)==2 for v in adj.values())
 edges=[tuple(v) for v in adj.values()]
 assert components(flags,edges)==[len(flags)]
 for rank,count in [(0,len(vertices)),(2,len(planes))]:
  for index in range(count):
   fs={f for f in flags if f[rank]==index}
   assert components(fs,[(x,y) for x,y in edges if x in fs and y in fs])==[len(fs)]
 # Compute ideals only over the universal quadratic integer ring.
 counts=Counter()
 if modulus==0:
  def unit_check(kind,elements):
   counts[kind]+=1
   assert ideal_index(elements)==1,(name,kind,elements)
  for i,v in enumerate(vertices):
   for k,f in enumerate(planes):
    if (i,k) not in pv:unit_check('vertex_plane',[dot(v,f,R)])
   for j,l in enumerate(lines):
    if (i,j) not in lv:unit_check('vertex_line',exterior([*line_bases[l],v],R))
  for j,l in enumerate(lines):
   for k,f in enumerate(planes):
    if (j,k) not in lp:unit_check('line_plane',[dot(x,f,R) for x in line_bases[l]])
  for kind,objects in [('distinct_vertices',vertices),('distinct_lines',lines),('distinct_planes',planes)]:
   for x,y in combinations(objects,2):
    unit_check(kind,[R.minus(R.times(x[i],y[j]),R.times(x[j],y[i])) for i,j in combinations(range(len(x)),2)])
 # On z=0 the face rotation s0*s1 has linear part [[a,-1],[1,0]].
 frot=matmul(gs[0],gs[1],R)
 trace=R.plus(frot[0],frot[5]);assert trace==a
 return {'model':name,'modulus':modulus,'parameters':[a,b],'group':len(G),'vertices':len(vertices),'lines':len(lines),'planes':len(planes),'flags':len(flags),'max_shortest_word':max(map(len,G.values())),'unit_ideal_tests':dict(counts),'all_residues_connected':True,'face_rotation_trace':trace,'seconds':round(time.monotonic()-start,3)}

def main():
 a=argparse.ArgumentParser();a.add_argument('--output');args=a.parse_args()
 rows=[check_model(m) for m in MODELS]
 fibers=[check_model(m,p) for p in (2,5) for m in MODELS[3:]]
 byname={r['model']:r for r in rows}
 controls={'known_tetrahedron_counts':(rows[0]['vertices'],rows[0]['lines'],rows[0]['planes'])==(4,6,4),'inherited_swapped_stellation_labels_rejected':byname['small_stellated_dodecahedron']['face_rotation_trace']==(-1,-1) and byname['great_dodecahedron']['face_rotation_trace']==(0,1),'mod5_is_nonreduced_quadratic_ring':QuadraticRing(5).times((3,1),(3,1))==(0,0) and (3,1)!=(0,0),'nonunit_incidence_negative_control':ideal_index([(2,0)])==4}
 assert all(controls.values())
 out={'status':'PASS','provenance':'new definition-based implementation, source-informed, not blind','universal_rows':rows,'fibres':fibers,'universal_unit_ideal_tests':sum(sum(r['unit_ideal_tests'].values()) for r in rows),'controls':controls}
 s=json.dumps(out,indent=2)+'\n'
 if args.output:open(args.output,'w').write(s)
 print(s)
if __name__=='__main__':main()
