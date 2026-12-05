#!/usr/bin/env python3
"""Definition-based tests of signed-adjoint cell supports over every odd modulus sampled.
GPT-6 Astra Pro, 2 December 2026; separate reasoning setting not exposed.
No external data. Python standard library. Run with --output PATH (optional).
The theorem is proved separately: these finite tests can disprove, not prove, its universal quantifier.
"""
from collections import deque
from math import gcd
import argparse,json,time
I3=(1,0,0,0,1,0,0,0,1)
R=[(0,1,1,0),(-1,1,0,1),(-1,0,0,1)]
B=[(1,0,0,-1),(0,1,0,0),(0,0,1,0)]
def mm2(a,b,n):
 return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%n for i in range(2) for j in range(2))
def action(g,n):
 a,b,c,d=g; invdet=pow((a*d-b*c)%n,-1,n); gi=tuple(x*invdet%n for x in (d,-b,-c,a))
 cols=[]
 for b0 in B:
  x=mm2(mm2(g,b0,n),gi,n);x=tuple(-v%n for v in x)
  assert (x[0]+x[3])%n==0
  cols.append((x[0],x[1],x[2]))
 return tuple(cols[j][i] for i in range(3) for j in range(3))
def mm3(a,b,n):
 return tuple(sum(a[3*i+k]*b[3*k+j] for k in range(3))%n for i in range(3) for j in range(3))
def av(a,v,n):return tuple(sum(a[3*i+k]*v[k] for k in range(3))%n for i in range(3))
def gen(gs,n):
 found={I3};q=deque([I3])
 while q:
  a=q.popleft()
  for b in gs:
   v=mm3(a,b,n)
   if v not in found:found.add(v);q.append(v)
 return found
def factor(n):
 p=3;d={}
 while p*p<=n:
  while n%p==0:d[p]=d.get(p,0)+1;n//=p
  p+=2
 if n>1:d[n]=d.get(n,0)+1
 return d
def predicted(n):
 fs=factor(n);omega=len(fs);prim=n*n
 for p in fs:prim=prim//(p*p)*(p*p-1)
 c=1
 for p,k in fs.items():
  chi=0 if p==3 else (1 if pow(-3%p,(p-1)//2,p)==1 else -1)
  c*=2*3**k if p==3 else p**(k-1)*(p-chi)
 return {'group':2*n*prim//2**omega,'vertices':prim//2**omega,'edge_fibre':2**(omega-1),'face_fibre':c//(3*2**omega),'norm_solutions':c}
def test(n):
 t=time.time();gs=[action(g,n) for g in R];G=gen(gs,n)
 p=(0,n-1,0);d=(0,1,1);e=(1,0,1)
 line=lambda v:(v[0]==0 and (v[2]-v[1])%n==1)
 ld=lambda v:(v[0]==0 and (v[2]-v[1])%n==0)
 plane=lambda v:(v[2]-v[0]-v[1])%n==1
 pd=lambda v:(v[2]-v[0]-v[1])%n==0
 sv=[];se=[];sf=[];sflag=[];vs=set()
 for a in G:
  p1=av(a,p,n);d1=av(a,d,n);e1=av(a,e,n);vs.add(p1)
  v=p1==p;l=line(p1) and ld(d1);f=plane(p1) and pd(d1) and pd(e1)
  if v:sv.append(a)
  if l:se.append(a)
  if f:sf.append(a)
  if v and l and f:sflag.append(a)
 Ps=[gen([gs[1],gs[2]],n),gen([gs[0],gs[2]],n),gen([gs[0],gs[1]],n)]
 assert Ps[0]==set(sv) and Ps[1]<=set(se) and Ps[2]<=set(sf)
 assert len(sflag)==1 and [len(x) for x in Ps]==[2*n,4,6]
 assert set(sv)&set(se)==gen([gs[2]],n)
 assert set(sv)&set(sf)==gen([gs[1]],n)
 assert set(se)&set(sf)==gen([gs[0]],n)
 actual={'group':len(G),'vertices':len(vs),'edge_fibre':len(se)//len(Ps[1]),'face_fibre':len(sf)//len(Ps[2]),'norm_solutions':sum((r*r+3*s*s-1)%n==0 for r in range(n) for s in range(n))}
 assert actual==predicted(n),(n,actual,predicted(n))
 endpoints=[v for v in vs if line(v)]
 assert len(endpoints)==2**len(factor(n))
 plane_vertices={v for v in vs if plane(v)}
 assert plane_vertices=={av(a,p,n) for a in sf}
 assert len(plane_vertices)==actual['norm_solutions']//2**len(factor(n))
 # Build the actual incident vertex sets of every edge/face above a base support.
 # Their distinct sets must partition that support's orbit vertices.
 for stabilizer,parabolic,vertices,cell_size in [(se,Ps[1],set(endpoints),2),(sf,Ps[2],plane_vertices,3)]:
  base={av(a,p,n) for a in parabolic}
  cells={frozenset(av(a,v,n) for v in base) for a in stabilizer}
  assert all(len(cell)==cell_size for cell in cells)
  assert set().union(*cells)==vertices
  assert sum(map(len,cells))==len(vertices)
  assert len(cells)==len(stabilizer)//len(parabolic)
 return {'N':n,**actual,'abstract_edges':len(G)//len(Ps[1]),'abstract_faces':len(G)//len(Ps[2]),'line_supports':len(G)//len(se),'plane_supports':len(G)//len(sf),'point_stabilizer':len(sv),'line_stabilizer':len(se),'plane_stabilizer':len(sf),'flag_stabilizer':len(sflag),'line_point_parameters':sorted(v[2] for v in endpoints),'vertices_on_base_plane':len(plane_vertices),'pairwise_stabilizers':'three reflection subgroups','cell_fibres_partition_support_vertices':True,'seconds':round(time.time()-t,3)}
def main():
 a=argparse.ArgumentParser();a.add_argument('--output');a.add_argument('--max-n',type=int,default=35);a.add_argument('--extra',default='105');args=a.parse_args()
 if args.max_n<15:a.error('--max-n must be at least 15 to include all negative controls')
 levels=set(range(3,args.max_n+1,2))|{int(n) for n in args.extra.split(',') if n}
 if any(n<3 or n%2==0 for n in levels):a.error('levels must be odd and at least three')
 rows=[test(n) for n in sorted(levels)]
 d={r['N']:r for r in rows}
 controls={'known_tetrahedron_N3':(d[3]['vertices'],d[3]['abstract_edges'],d[3]['abstract_faces'])==(4,6,4),'false_all_planes_injective_rejected':d[9]['face_fibre']>1,'false_all_lines_injective_rejected':d[15]['edge_fibre']>1,'false_prime_level_planes_always_injective_rejected':d[11]['face_fibre']>1,'false_scalar_kernel_explains_every_loss_rejected':d[9]['face_fibre']>1 and len(factor(9))==1}
 assert all(controls.values())
 # Independent enumeration of 2-by-2 determinant-one matrices detects a
 # published overgeneralization of Farey covering degrees (Stanier 2022,
 # Lemma 2.1, p.6). No group-order formula is used in this control.
 sl2={n:sum((a*d-b*c)%n==1 for a in range(n) for b in range(n) for c in range(n) for d in range(n)) for n in (3,4,8,15)}
 degree15to3=sl2[15]//sl2[3];degree8to4=sl2[8]//sl2[4]
 controls['printed_general_degree_125_rejected']=degree15to3==120 and degree15to3!=5**3
 controls['printed_general_d2_degree4_rejected']=degree8to4==8 and degree8to4!=4
 assert all(controls.values())
 out={'status':'PASS','definitions':'T_i=-Ad(R_i) on trace-zero matrices; group enumerated by matrix multiplication; affine support stabilizers tested on a point and free direction basis','scope':'all odd N between 3 and '+str(args.max_n)+'; additional levels '+args.extra,'rows':rows,'negative_and_known_controls':controls,'published_lemma_control':{'SL2_orders_from_definition':sl2,'Farey_cover_degree_15_to_3':degree15to3,'Farey_cover_degree_8_to_4':degree8to4}}
 s=json.dumps(out,indent=2)+'\n'
 if args.output:open(args.output,'w').write(s)
 print(s)
if __name__=='__main__':main()
