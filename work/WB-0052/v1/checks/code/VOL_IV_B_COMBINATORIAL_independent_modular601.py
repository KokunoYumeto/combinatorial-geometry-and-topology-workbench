#!/usr/bin/env python3
"""Fresh exact corroboration of the statement-only modular genus-601 packet.

Written without access to SA04 A2 proofs/programs. The full automorphism and
noncongruence conclusions also use the accompanying mathematical argument;
this program does not enumerate Sym(1200) or prove Wohlfahrt's theorem.
"""
from pathlib import Path
from itertools import product,combinations
from collections import deque
import argparse, json

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path,
                    default=ROOT/'audits/inventory/INDEPENDENT_MODULAR601_RESULT.json')
OUT=parser.parse_args().output
def mm(a,b,n):
    return ((a[0]*b[0]+a[1]*b[2])%n,(a[0]*b[1]+a[1]*b[3])%n,
            (a[2]*b[0]+a[3]*b[2])%n,(a[2]*b[1]+a[3]*b[3])%n)
def mv(a,v,n):return ((a[0]*v[0]+a[1]*v[1])%n,(a[2]*v[0]+a[3]*v[1])%n)
def canon(v,n=12):return min(tuple(t%n for t in v),tuple(-t%n for t in v))
def mq(a,b):return canon(mm(a,b,12))
I=(1,0,0,1); X=canon((0,-1,1,0)); U=(1,1,0,1); Z=(5,0,0,5)
A=(1,4,1,0); B=(1,4,0,4)
Ap=[I]
for k in range(6):Ap.append(mm(Ap[-1],A,5))
assert Ap[3]==(4,0,0,4) and Ap[6]==I and len(set(Ap[:6]))==6
Q=sorted({canon(a) for a in product(range(12),repeat=4) if (a[0]*a[3]-a[1]*a[2])%12==1})
P=sorted({canon(v) for v in product(range(12),repeat=2) if any((v[0]*b-v[1]*a)%12==1 for a,b in product(range(12),repeat=2))})
assert len(Q)==576 and len(P)==48
Q8={a for a in product(range(3),repeat=4) if (a[0]*a[3]-a[1]*a[2])%3==1 and ((a[0]+a[3])%3==0 or a in [I,(2,0,0,2)])}
assert len(Q8)==8 and all(mm(a,b,3) in Q8 for a in Q8 for b in Q8)
u3=(1,1,0,1); powers3=[I,u3,mm(u3,u3,3)]
quotient3={mm(a,p,3):(2*j)%3 for j,p in enumerate(powers3) for a in Q8}
assert len(quotient3)==24
v2=[(1,0),(0,1),(1,1)]
def psi(q):
    perm=[v2.index(mv(q,v,2)) for v in v2]
    parity=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))%2
    residue=quotient3[tuple(x%3 for x in q)]
    return next(k for k in range(6) if k%2==parity and k%3==residue)
ps={q:psi(q) for q in Q}
assert ps[X]==3 and ps[U]==5 and ps[Z]==0
assert all(ps[mq(q,t)]==(ps[q]+ps[t])%6 for q in Q for t in Q)

# Elements of V semidirect Q are (translation vector, projective matrix).
def gm(g,h):
    u,q=g;v,t=h;w=mv(Ap[ps[q]],v,5)
    return (((u[0]+w[0])%5,(u[1]+w[1])%5),mq(q,t))
one=((0,0),I); x=((1,0),X); r=((0,0),U); lam=((0,0),Z)
def gp(g,n):
    h=one
    for _ in range(n):h=gm(h,g)
    return h
assert gp(x,2)==one and gp(gm(x,r),3)==one
assert gp(r,12)==one and all(gp(r,j)!=one for j in range(1,12))
y=gm(x,gp(r,3))
assert gp(y,6)==((1,0),Z) and gp(y,12)==((2,0),I) and gp(y,36)==((1,0),I)
seen={one};todo=deque([one])
while todo:
    g=todo.popleft()
    for a in [x,r]:
        h=gm(g,a)
        if h not in seen:seen.add(h);todo.append(h)
assert len(seen)==14400

points=[(v,p) for v in product(range(5),repeat=2) for p in P]
index={p:i for i,p in enumerate(points)};N=len(points)
s=index[((0,0),canon((1,0)))];ident=tuple(range(N))
def action(g,p):
    w,q=g;v,t=p;av=mv(Ap[ps[q]],v,5)
    return (((w[0]+av[0])%5,(w[1]+av[1])%5),canon(mv(q,t,12)))
def perm(g):return tuple(index[action(g,p)] for p in points)
xp=perm(x);rp=perm(r);lp=perm(lam)
tp=tuple(index[(mv(B,v,5),canon((p[0],-p[1])))] for v,p in points)
fp=tuple(index[(mv(B,v,5),canon((5*p[0],p[1])))] for v,p in points)
def comp(p,q):return tuple(p[q[i]] for i in range(N))
def pp(p,k):
    a=ident
    for _ in range(k):a=comp(a,p)
    return a
for p in [xp,rp,lp,tp,fp]:assert set(p)==set(ident)
assert pp(tp,2)==pp(fp,2)==pp(lp,2)==ident
assert comp(tp,comp(xp,tp))==xp
assert comp(tp,comp(rp,tp))==pp(rp,11)
assert comp(fp,comp(xp,fp))==comp(lp,xp)
assert comp(fp,comp(rp,fp))==pp(rp,5)
assert comp(fp,tp)==comp(tp,fp) and comp(fp,lp)==comp(lp,fp)
assert all(comp(lp,p)==comp(p,lp) for p in [xp,rp,tp])
assert sum(action(g,points[s])==points[s] for g in seen)==12

def orbit_subset(start):
    start=tuple(sorted(start));done={start};todo=deque([start])
    while todo:
        z=todo.popleft()
        for p in [xp,rp]:
            t=tuple(sorted(p[j] for j in z))
            if t not in done:done.add(t);todo.append(t)
    return done
edges=orbit_subset((s,xp[s]))
faces=orbit_subset((s,xp[s],xp[rp[xp[s]]]))
assert len(edges)==7200 and len(faces)==4800
def adjacency(es):
    out=[set() for _ in points]
    for a,b in es:
        assert a!=b
        out[a].add(b);out[b].add(a)
    return out
adj=adjacency(edges)
assert all(len(a)==12 for a in adj)
def triangles(adj):
    return {(a,b,c) for a in range(N) for b in adj[a] if b>a for c in adj[a]&adj[b] if c>b}
assert triangles(adj)==faces
inc={e:0 for e in edges}
for face in faces:
    for a,b in combinations(face,2):inc[(a,b)]+=1
assert set(inc.values())=={2}
def all_links_cycles(adj):
    for p in range(N):
        neighbours=adj[p]
        link={q:adj[q]&neighbours for q in neighbours}
        assert all(len(e)==2 for e in link.values())
        done={min(neighbours)};todo=list(done)
        while todo:
            q=todo.pop()
            for z in link[q]-done:done.add(z);todo.append(z)
        assert done==neighbours
    return True
assert all_links_cycles(adj)
done={s};todo=[s]
while todo:
    p=todo.pop()
    for q in adj[p]-done:done.add(q);todo.append(q)
assert len(done)==1200
assert {tuple(sorted(tp[a] for a in e)) for e in edges}==edges
assert {tuple(sorted(lp[a] for a in e)) for e in edges}==edges

# One-endpoint transformation: test both endpoint conventions and loop absence.
newedges={tuple(sorted((p,lp[q]))) for p,q in edges}
reverse_newedges={tuple(sorted((lp[p],q))) for p,q in edges}
assert newedges==reverse_newedges
assert all(p!=q for p,q in newedges)
assert len(newedges)==7200 and not(edges&newedges)
assert newedges=={tuple(sorted(fp[a] for a in e)) for e in edges}
newadj=adjacency(newedges);newfaces=triangles(newadj)
assert len(newfaces)==4800 and not(faces&newfaces)
assert newfaces=={tuple(sorted(fp[a] for a in f)) for f in faces}
assert all_links_cycles(newadj)
assert all(adj[p]==newadj[lp[p]] for p in range(N))
n=[index[(mv(Ap[(5*j)%6],(1,0),5),canon((j,1)))] for j in range(12)]
assert len(set(n))==12 and set(n)==adj[s] and fp[s]==lp[s]
assert all(fp[n[j]]==n[(5*j)%12] for j in range(12))
old_link={(j,k) for j in range(12) for k in range(j+1,12) if n[k] in adj[n[j]]}
new_link={(j,k) for j in range(12) for k in range(j+1,12) if n[k] in newadj[n[j]]}
assert old_link=={(j,k) for j in range(12) for k in range(j+1,12) if (k-j)%12 in [1,11]}
assert new_link=={(j,k) for j in range(12) for k in range(j+1,12) if (k-j)%12 in [5,7]}
fixed=[i for i in range(N) if rp[i]==i and tp[i]==i]
assert set(fixed)=={s,lp[s]}

U0={gp(r,j) for j in range(12)};T={one,lam};Ng={one,lam,x,gm(lam,x)}
B0={gm(a,b) for a in T for b in U0}
assert len(U0)==12 and len(T)==2 and len(Ng)==4 and len(B0)==24
assert U0&T=={one} and B0&Ng==T
assert U0&{gm(x,gm(g,x)) for g in U0}=={one}
assert all(gp(g,2)==one for g in Ng-T)
result={
 'status':'PASS: exact finite corroboration; see independent proof for full automorphism and noncongruence arguments',
 'group_counts':{'Q':len(Q),'P':len(P),'S':N,'H_generated_exactly':len(seen),'H_point_stabilizer':12},
 'character':{'psi_X':ps[X],'psi_U':ps[U],'psi_5I':ps[Z],'all_ordered_products_checked':len(Q)**2},
 'triangulation':{'vertices':N,'edges':len(edges),'faces':len(faces),'euler_characteristic':N-len(edges)+len(faces),'genus_by_oriented_map_proof':601,'all_links_simple_12_cycles':True,'all_edges_two_faces':True,'faces_equal_all_three_cliques':True,'connected':True},
 'transformed_graph':{'edges':len(newedges),'faces':len(newfaces),'loops':0,'shared_old_edges':len(edges&newedges),'shared_old_faces':len(faces&newfaces),'endpoint_symmetry_checked':True,'common_neighbour_sets_at_p_and_lambda_p_checked':N},
 'base_link':{'old_index_steps':[1,11],'new_index_steps':[5,7],'f_index_multiplier':5,'neighbours':[points[j] for j in n]},
 'full_centralizer_proof_inputs':{'fixed_points_of_r_and_theta':[points[i] for i in fixed],'lambda_commutes_with_generators':True},
 'pinned_orders':{'U0':12,'T':2,'N':4,'B0':24},
 'full_group_orders_by_accompanying_flag_proof':{'orientation_preserving_automorphisms':14400,'all_automorphisms':28800,'two_structure_family_group':57600,'family_centre':2},
 'noncongruence':{'parabolic_order':12,'principal_level_12_quotient_order':576,'image_order':14400,'known_input':'Wohlfahrt level theorem, granted in statement packet; not independently reproved'},
 'exposure':'Only statement packet, earlier inventory titles/short statements and cote67 research notes; no SA04 A2 proof or program read before this implementation.'
}
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:result[k] for k in ['status','group_counts','triangulation','transformed_graph']},indent=2))
