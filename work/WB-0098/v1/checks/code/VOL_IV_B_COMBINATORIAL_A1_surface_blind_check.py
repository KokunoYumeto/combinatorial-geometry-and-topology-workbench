#!/usr/bin/env python3
"""Fresh exact reconstruction from the A1 statement packet only.

No candidate program or proof is imported. Ring elements are u+v*t,
t*t=1-t. The Z cases use v=0. Output contains finite certificate summaries
and any failure of the ideal criteria needed for all nonzero base changes.
"""
from collections import deque, Counter
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
import json

Z=(0,0); ONE=(1,0); T=(0,1); TP=(-1,-1)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def conj(a): return (a[0]-a[1],-a[1])
def norm(a): return a[0]*a[0]-a[0]*a[1]-a[1]*a[1]
def div(a,b):
 c=mul(a,conj(b)); d=norm(b)
 return (Fraction(c[0],d),Fraction(c[1],d))
def dot(a,b):
 s=Z
 for x,y in zip(a,b):s=add(s,mul(x,y))
 return s
def mat(rows):return tuple(x for row in rows for x in row)
I=mat([[ONE if i==j else Z for j in range(4)] for i in range(4)])
def mm(a,b):return tuple(dot(a[4*i:4*i+4],b[j::4]) for i in range(4) for j in range(4))
def mv(a,v):return tuple(dot(a[4*i:4*i+4],v) for i in range(4))
def projective_key(v):
 p=next(x for x in v if x!=Z)
 return tuple(div(x,p) for x in v)
PAIRS=list(combinations(range(4),2))
def wedge2(a,b):return tuple(sub(mul(a[i],b[j]),mul(a[j],b[i])) for i,j in PAIRS)
def point_line(p,uv):
 a,b=uv
 return tuple(add(sub(mul(p[i],sub(mul(a[j],b[k]),mul(a[k],b[j]))),
                      mul(p[j],sub(mul(a[i],b[k]),mul(a[k],b[i])))),
                  mul(p[k],sub(mul(a[i],b[j]),mul(a[j],b[i]))))
              for i,j,k in combinations(range(4),3))
def ideal_index(vals,golden):
 """Z-index of the generated ideal; 1 exactly means the unit ideal."""
 if not golden:
  d=0
  for a,b in vals:
   assert b==0;d=gcd(d,abs(a))
  return d
 cols=[]
 for x in vals:cols.extend((x,mul(T,x)))
 d=0
 for a,b in combinations(cols,2):
  d=gcd(d,abs(a[0]*b[1]-a[1]*b[0]))
  if d==1:return 1
 return d
def pm(v,w):return [sub(mul(v[i],w[j]),mul(v[j],w[i])) for i,j in combinations(range(len(v)),2)]
def run(name,a,b,golden):
 gens=[mat([[neg(ONE),a,a,ONE],[Z,ONE,Z,Z],[Z,Z,ONE,Z],[Z,Z,Z,ONE]]),
       mat([[Z,ONE,neg(add(ONE,b)),Z],[ONE,Z,add(ONE,b),Z],[Z,Z,ONE,Z],[Z,Z,Z,ONE]]),
       mat([[ONE,Z,Z,Z],[Z,Z,ONE,Z],[Z,ONE,Z,Z],[Z,Z,Z,ONE]])]
 assert all(mm(g,g)==I for g in gens)
 assert mm(gens[0],gens[2])==mm(gens[2],gens[0])
 matrices=[I]; inverses=[I]; words=[''];pos={I:0};queue=deque([0])
 while queue:
  k=queue.popleft()
  for i,g in enumerate(gens):
   h=mm(g,matrices[k])
   if h not in pos:
    pos[h]=len(matrices);matrices.append(h);inverses.append(mm(inverses[k],g));words.append(str(i)+words[k]);queue.append(pos[h])
    if len(matrices)>1000:raise RuntimeError('unexpected group size')
 assert all(mm(g,h)==I for g,h in zip(matrices,inverses))
 vertices=[];lines=[];planes=[];vp={};lp={};pp={};gflags=[]
 for k,(g,gi) in enumerate(zip(matrices,inverses)):
  v=g[3::4];uv=(g[0::4],g[3::4]);p=gi[8:12]
  lk=projective_key(wedge2(*uv));pk=projective_key(p)
  if v not in vp:vp[v]=len(vertices);vertices.append(v)
  if lk not in lp:lp[lk]=len(lines);lines.append(uv)
  if pk not in pp:pp[pk]=len(planes);planes.append(p)
  gflags.append((vp[v],lp[lk],pp[pk]))
 failures=[];tested=Counter()
 def test(kind,ids,values):
  if not any(x!=Z for x in values):return True
  tested[kind]+=1;d=ideal_index(values,golden)
  if d!=1:failures.append({'kind':kind,'objects':ids,'values':values,'ideal_index':d})
  return False
 for i,j in combinations(range(len(vertices)),2):test('distinct_vertices',[i,j],[sub(x,y) for x,y in zip(vertices[i],vertices[j])])
 pluckers=[wedge2(*uv) for uv in lines]
 for i,j in combinations(range(len(lines)),2):test('distinct_lines',[i,j],pm(pluckers[i],pluckers[j]))
 for i,j in combinations(range(len(planes)),2):test('distinct_planes',[i,j],pm(planes[i],planes[j]))
 vl=set();lpairs=set();vpairs=set()
 for i,v in enumerate(vertices):
  for j,l in enumerate(lines):
   if test('vertex_line',[i,j],point_line(v,l)):vl.add((i,j))
  for k,p in enumerate(planes):
   if test('vertex_plane',[i,k],[dot(p,v)]):vpairs.add((i,k))
 for j,l in enumerate(lines):
  for k,p in enumerate(planes):
   if test('line_plane',[j,k],[dot(p,u) for u in l]):lpairs.add((j,k))
 flags={(i,j,k) for i,j in vl for jj,k in lpairs if j==jj}
 assert all((i,k) in vpairs for i,j,k in flags)
 adjacency={}
 diamond=True
 for f in flags:
  adjacency[f]=[]
  for rank in range(3):
   alternatives=[h for h in flags if h!=f and all(h[r]==f[r] for r in range(3) if r!=rank)]
   diamond &= len(alternatives)==1
   adjacency[f].extend(alternatives)
 def connected(fs):
  fs=set(fs)
  if not fs:return False
  reached={next(iter(fs))};q=list(reached)
  for f in q:
   for h in adjacency[f]:
    if h in fs and h not in reached:reached.add(h);q.append(h)
  return reached==fs
 base=gflags[0]
 gen_rank_changes=[]
 for r,g in enumerate(gens):
  f=gflags[pos[g]]
  gen_rank_changes.append(f!=base and all(f[k]==base[k] for k in range(3) if k!=r))
 frame=[(Z,Z,Z,ONE),(ONE,Z,Z,ONE),(Z,ONE,Z,ONE),(Z,Z,ONE,ONE)]
 result={'name':name,'golden_ring':golden,'parameters':[a,b],
  'counts':{'group':len(matrices),'vertices':len(vertices),'lines':len(lines),'planes':len(planes),'flags':len(flags)},
  'all_unit_ideal_tests_pass':not failures,'unit_ideal_tests':dict(tested),'failures':failures,
  'group_flag_regular':len(set(gflags))==len(matrices) and set(gflags)==flags,
  'diamond':diamond,'flag_connected':connected(flags),
  'vertex_residues_connected':all(connected(f for f in flags if f[0]==i) for i in range(len(vertices))),
  'face_residues_connected':all(connected(f for f in flags if f[2]==k) for k in range(len(planes))),
  'base_generators_are_rank_changes':gen_rank_changes,'contains_affine_frame':all(v in vp for v in frame),
  'line_vertex_counts':sorted(set(sum(ii==j for _,ii in vl) for j in range(len(lines)))),
  'line_plane_counts':sorted(set(sum(jj==j for jj,_ in lpairs) for j in range(len(lines)))),
  'vertex_plane_line_counts':sorted(set(sum((i,j) in vl and (j,k) in lpairs for j in range(len(lines))) for i,k in vpairs))}
 # Full exact finite data, including closure words, make independent replay possible.
 result['certificate']={'matrices':matrices,'words':words,'vertices':vertices,'lines':lines,'planes':planes,'flags':sorted(flags),'group_base_flags':gflags}
 return result

if __name__=='__main__':
 cases=[('tetrahedral',(-1,0),(-1,0),False),('cubic',Z,(-1,0),False),('octahedral',(-1,0),Z,False),
 ('icosahedral',(-1,0),T,True),('dodecahedral',T,(-1,0),True),('first_star',(-1,0),TP,True),
 ('second_star',TP,(-1,0),True),('third_star',T,TP,True),('fourth_star',TP,T,True)]
 results=[]
 for args in cases:
  r=run(*args);results.append(r)
  print(json.dumps({k:v for k,v in r.items() if k not in ('certificate','failures')}),flush=True)
  if r['failures']:print('FIRST_FAILURE '+json.dumps(r['failures'][0]),flush=True)
 root=Path(__file__).resolve().parents[1]
 out=root/'audits/combinatorial/VOL_IV_B_COMBINATORIAL_A1_surface_blind_check.json'
 out.write_text(json.dumps({'description':'Fresh exact packet-only computation; no candidate code imported.','results':results},indent=2)+'\n')
