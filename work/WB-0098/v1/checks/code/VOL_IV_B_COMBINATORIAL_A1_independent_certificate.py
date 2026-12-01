#!/usr/bin/env python3
"""Fresh exact reconstruction from the A1 statement-only packet.

No candidate program or output was read. The finite groups, literal affine
incidences, links, flags and actions are all constructed from the packet data.
The all-base statements require the accompanying mathematical proof.
"""
from collections import deque,Counter
from itertools import product,combinations
from math import lcm
from pathlib import Path
import argparse,json,hashlib

TESTS=[]
def check(name,condition):
    if not condition:raise AssertionError(name)
    TESTS.append(name)
def closure(gens,one,mul):
    seen={one};q=deque([one])
    while q:
        a=q.popleft()
        for b in gens:
            c=mul(a,b)
            if c not in seen:seen.add(c);q.append(c)
    return sorted(seen)
def components(nodes,adj):
    todo=set(nodes);ans=[]
    while todo:
        root=min(todo);todo.remove(root);seen={root};q=deque([root])
        while q:
            a=q.popleft()
            for b in adj[a]:
                if b in todo:todo.remove(b);seen.add(b);q.append(b)
        ans.append(sorted(seen))
    return sorted(ans)
def pc(p,q):return tuple(p[q[i]] for i in range(len(p)))
def po(p):
    todo=set(range(len(p)));ans=1
    while todo:
        i=min(todo);j=i;n=0
        while j in todo:todo.remove(j);n+=1;j=p[j]
        ans=lcm(ans,n)
    return ans
def inverse(p):
    q=[0]*len(p)
    for i,j in enumerate(p):q[j]=i
    return tuple(q)
def rankmod(rows,p):
    a=[list(r) for r in rows];i=0
    for j in range(len(a[0])):
        k=next((k for k in range(i,len(a)) if a[k][j]%p),None)
        if k is None:continue
        a[i],a[k]=a[k],a[i];t=pow(a[i][j]%p,-1,p);a[i]=[(x*t)%p for x in a[i]]
        for k in range(len(a)):
            if k!=i:
                t=a[k][j];a[k]=[(x-t*y)%p for x,y in zip(a[k],a[i])]
        i+=1
        if i==len(a):break
    return i

def incidence(vertices,edges,faces,face_vertices,edge_vertices):
    """Use the actual supplied containment predicates, not assumed counts."""
    pe={p:[] for p in vertices};pf={p:[] for p in vertices};ef={e:[] for e in edges}
    for p in vertices:
        pe[p]=[e for e in edges if p in edge_vertices[e]]
        pf[p]=[f for f in faces if p in face_vertices[f]]
    for e in edges:ef[e]=[f for f in faces if edge_vertices[e]<=face_vertices[f]]
    flags=sorted((p,e,f) for p in vertices for e in pe[p] for f in ef[e])
    check('each line exactly two selected points',all(len(edge_vertices[e]&set(vertices))==2 for e in edges))
    check('each line exactly two selected planes',all(len(ef[e])==2 for e in edges))
    check('every incident point-plane has exactly two selected lines',all(sum(e in pe[p] for e in edges if f in ef[e])==2 for p in vertices for f in pf[p]))
    check('every selected vertex, edge, face extends to a flag',set(p for p,e,f in flags)==set(vertices) and set(e for p,e,f in flags)==set(edges) and set(f for p,e,f in flags)==set(faces))
    index={f:i for i,f in enumerate(flags)};changes=[]
    for rank in range(3):
        fibres={}
        for flag in flags:
            key=flag[:rank]+flag[rank+1:];fibres.setdefault(key,[]).append(flag)
        check('thin full-flag rank '+str(rank),all(len(v)==2 for v in fibres.values()))
        changes.append(tuple(index[next(g for g in fibres[f[:rank]+f[rank+1:]] if g!=f)] for f in flags))
    adj={i:{p[i] for p in changes} for i in range(len(flags))}
    check('rank-change flag graph connected',len(components(range(len(flags)),adj))==1)
    residues=[]
    for p in vertices:
        nodes=[(0,e) for e in pe[p]]+[(1,f) for f in pf[p]]
        adj={node:set() for node in nodes}
        for e in pe[p]:
            for f in ef[e]:adj[(0,e)].add((1,f));adj[(1,f)].add((0,e))
        check('bipartite point residue has degree two',all(len(adj[v])==2 for v in nodes))
        residues.append(sorted(map(len,components(nodes,adj))))
    return flags,changes,residues,pe,pf,ef

def model5():
    p=5
    def mm(a,b):return tuple(sum(a[4*i+k]*b[4*k+j] for k in range(4))%p for i in range(4) for j in range(4))
    one=tuple(int(i==j) for i in range(4) for j in range(4))
    s0=(4,1,1,1,0,1,0,0,0,0,1,0,0,0,0,1)
    s1=(0,1,0,0,1,0,0,0,0,0,1,0,0,0,0,1)
    s2=(1,0,0,0,0,0,1,0,0,1,0,0,0,0,0,1)
    gens=[s0,s1,s2];G=closure(gens,one,mm)
    def act(g,v):return tuple((sum(g[4*i+j]*v[j] for j in range(3))+g[4*i+3])%p for i in range(3))
    def flat(g,V):return frozenset(act(g,v) for v in V)
    O=(0,0,0);axis=frozenset((t,0,0) for t in range(5));plane=frozenset((t,u,0) for t,u in product(range(5),repeat=2))
    P=sorted({act(g,O) for g in G});Es=sorted({tuple(sorted(flat(g,axis))) for g in G});Fs=sorted({tuple(sorted(flat(g,plane))) for g in G})
    E=list(range(len(Es)));F=list(range(len(Fs)));ep={e:set(Es[e]) for e in E};fp={f:set(Fs[f]) for f in F}
    flags,changes,res,pe,pf,ef=incidence(P,E,F,fp,ep)
    check('F5 group300',len(G)==300)
    check('F5 counts25-75-25-300',(len(P),len(E),len(F),len(flags))==(25,75,25,300))
    check('F5 planes each six selected points and six lines',all(len(fp[f]&set(P))==6 and sum(f in ef[e] for e in E)==6 for f in F))
    check('F5 selected points span affine3',rankmod([tuple(v)+(1,) for v in P],5)==4)
    check('F5 generators involutions and distant commute',all(mm(g,g)==one for g in gens) and mm(s0,s2)==mm(s2,s0))
    gi={g:i for i,g in enumerate(G)}
    orders=[po(tuple(gi[mm(g,h)] for g in G)) for h in [mm(s0,s1),mm(s1,s2)]]
    check('F5 adjacent orders6-3',orders==[6,3])
    ei={v:i for i,v in enumerate(Es)};fi={v:i for i,v in enumerate(Fs)}
    base=(O,ei[tuple(sorted(axis))],fi[tuple(sorted(plane))])
    flagimages=[(act(g,O),ei[tuple(sorted(flat(g,axis)))],fi[tuple(sorted(flat(g,plane)))]) for g in G]
    check('F5 group acts regularly on all actual flags',len(set(flagimages))==len(G) and set(flagimages)==set(flags))
    check('F5 displayed generators are actual base rank changes',all(tuple(flagimages[gi[gens[i]]][j]==base[j] for j in range(3))==tuple(j!=i for j in range(3)) for i in range(3)))
    stab=[g for g in G if act(g,O)==O];par=closure([s1,s2],one,mm)
    check('F5 origin stabilizer12 versus parabolic6',(len(stab),len(par))==(12,6))
    check('F5 all point residues two bipartite6-cycles',all(r==[6,6] for r in res))
    return {'group_order':len(G),'points':len(P),'lines':len(E),'planes':len(F),'flags':len(flags),'adjacent_orders':orders,'origin_stabilizer':len(stab),'origin_parabolic':len(par),'point_residue_bipartite_cycle_lengths':res[0],'affine_rank':4,'flags_sha256':hashlib.sha256(repr(flags).encode()).hexdigest()}

def model13():
    p=13
    def norm(m):
        a=next(x for x in m if x%p);u=pow(a%p,-1,p);return tuple(x*u%p for x in m)
    def mm(a,b):return norm((a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
    def mi(a):return norm((a[3],-a[1],-a[2],a[0]))
    one=norm((1,0,0,1));x=norm((0,1,12,0));y=norm((1,2,5,11));z=norm((2,11,12,8));a=norm((1,10,5,12));s=norm((1,7,7,12))
    check('F13 z inverse xy',z==mi(mm(x,y)))
    G=closure([x,y],one,mm);U=closure([z],one,mm)
    check('F13 PSL group1092 and U7',(len(G),len(U))==(1092,7))
    check('F13 all G elements square determinant class',all(pow((g[0]*g[3]-g[1]*g[2])%p,6,p)==1 for g in G))
    cosets=sorted({tuple(sorted(mm(g,u) for u in U)) for g in G});reps=[c[0] for c in cosets];ci={g:i for i,c in enumerate(cosets) for g in c};N=len(cosets)
    check('F13 all cosets size7 and count156',N==156 and all(len(c)==7 for c in cosets))
    check('F13 a normalizes U',{mm(mm(a,u),mi(a)) for u in U}==set(U))
    lam=tuple(ci[mm(g,a)] for g in reps);Id=tuple(range(N))
    check('F13 lambda free involution',pc(lam,lam)==Id and all(lam[i]!=i for i in range(N)))
    edges=sorted({tuple(sorted((ci[g],ci[mm(g,x)]))) for g in G})
    faces=sorted({tuple(sorted((ci[g],ci[mm(g,y)],ci[mm(g,mm(y,y))]))) for g in G})
    check('F13 old counts156-546-364',(N,len(edges),len(faces))==(156,546,364))
    check('F13 old edges/faces noncollapsed',all(len(set(e))==2 for e in edges) and all(len(set(f))==3 for f in faces))
    oldflags,oldchanges,oldres,_,_,_=incidence(list(range(N)),list(range(len(edges))),list(range(len(faces))),
        {i:set(f) for i,f in enumerate(faces)},{i:set(e) for i,e in enumerate(edges)})
    check('F13 old triangular map has one14-cycle incidence link at every vertex',all(r==[14] for r in oldres))
    adj={v:set() for v in range(N)}
    for u,v in edges:adj[u].add(v);adj[v].add(u)
    check('F13 old graph connected',len(components(range(N),adj))==1)
    distances=[]
    for v in range(N):
        q=deque([v]);ds={v:0}
        while q:
            u=q.popleft()
            for w in adj[u]:
                if w not in ds:ds[w]=ds[u]+1;q.append(w)
        distances.append(ds[lam[v]])
    check('F13 all lambda distances5',set(distances)=={5})
    ledges={tuple(sorted(lam[v] for v in e)) for e in edges}
    check('F13 lambda edge set disjoint',not ledges.intersection(edges))
    theta=lambda g:mm(mm(s,g),mi(s))
    check('F13 r well-defined on every coset',all(len({ci[mm(theta(g),x)] for g in c})==1 for c in cosets))
    rr=tuple(ci[mm(theta(g),x)] for g in reps)
    check('F13 r involution and commutes lambda',pc(rr,rr)==Id and pc(rr,lam)==pc(lam,rr))
    Lx=tuple(ci[mm(x,g)] for g in reps);Ly=tuple(ci[mm(y,g)] for g in reps)
    pairs=sorted({tuple(sorted((v,lam[v]))) for v in range(N)});pv={v:i for i,c in enumerate(pairs) for v in c};V=list(range(len(pairs)))
    def descend(t):
        check('F13 action descends to every lambda pair',all(len({pv[t[v]] for v in c})==1 for c in pairs))
        return tuple(pv[t[c[0]]] for c in pairs)
    sig=[descend(rr),descend(pc(rr,Ly)),descend(pc(rr,Lx))];oneV=tuple(V)
    E=sorted({tuple(sorted(pv[v] for v in e)) for e in edges});F=sorted({tuple(sorted(pv[v] for v in f)) for f in faces})
    check('F13 projected counts78-546-364',(len(V),len(E),len(F))==(78,546,364))
    check('F13 projected edge and face maps injective',len(E)==len(edges) and len(F)==len(faces))
    check('F13 no projected collapsed edge or face',all(len(set(e))==2 for e in E) and all(len(set(f))==3 for f in F))
    ei={e:i for i,e in enumerate(E)};fi={f:i for i,f in enumerate(F)};ep={i:set(e) for i,e in enumerate(E)};fp={i:set(f) for i,f in enumerate(F)}
    flags,changes,res,pe,pf,ef=incidence(V,list(ep),list(fp),fp,ep)
    check('F13 projected actual flags2184',len(flags)==2184)
    check('F13 sigma are structure automorphisms',all({tuple(sorted(g[v] for v in e)) for e in E}==set(E) and {tuple(sorted(g[v] for v in f)) for f in F}==set(F) for g in sig))
    check('F13 sigma involutions and distant commute',all(pc(g,g)==oneV for g in sig) and pc(sig[0],sig[2])==pc(sig[2],sig[0]))
    orders=[po(pc(sig[0],sig[1])),po(pc(sig[1],sig[2]))]
    check('F13 adjacent orders3-7',orders==[3,7])
    GG=closure(sig,oneV,pc);check('F13 full flag group2184',len(GG)==2184)
    v0=pv[ci[one]];base=(v0,ei[tuple(sorted((v0,pv[ci[x]])))],fi[tuple(sorted((v0,pv[ci[y]],pv[ci[mm(y,y)]])))])
    def onflag(g,f):return (g[f[0]],ei[tuple(sorted(g[v] for v in E[f[1]]))],fi[tuple(sorted(g[v] for v in F[f[2]]))])
    images=[onflag(g,base) for g in GG]
    check('F13 regular action on all geometric flags',len(set(images))==len(GG) and set(images)==set(flags))
    check('F13 sigma are actual base rank changes',all(tuple(onflag(sig[i],base)[j]==base[j] for j in range(3))==tuple(j!=i for j in range(3)) for i in range(3)))
    par=closure(sig[1:],oneV,pc);stab=[g for g in GG if g[v0]==v0]
    check('F13 point stabilizer28 versus parabolic14',(len(stab),len(par))==(28,14))
    check('F13 point incidence residues two14-cycles',all(r==[14,14] for r in res))
    ordinary=[]
    for v in V:
        near={w for e in E if v in e for w in e if w!=v};ladj={w:set() for w in near}
        for f in F:
            if v in f:
                u,w=[x for x in f if x!=v];ladj[u].add(w);ladj[w].add(u)
        check('F13 ordinary point links degree2',all(len(ladj[w])==2 for w in near))
        ordinary.append(sorted(map(len,components(near,ladj))))
    check('F13 ordinary point links two7-cycles',all(z==[7,7] for z in ordinary))
    return {'PSL_order':len(G),'U_order':len(U),'old_vertices':N,'old_edges':len(edges),'old_faces':len(faces),'old_flags':len(oldflags),'old_bipartite_residue_cycle_lengths':oldres[0],'lambda_distance_histogram':dict(Counter(distances)),'lambda_edge_intersection':len(ledges.intersection(edges)),'vertices':len(V),'edges':len(E),'faces':len(F),'flags':len(flags),'group_order':len(GG),'adjacent_orders':orders,'point_stabilizer':len(stab),'point_parabolic':len(par),'ordinary_link_cycle_lengths':ordinary[0],'bipartite_residue_cycle_lengths':res[0],'ambient_affine_dimension':len(V)-1,'flags_sha256':hashlib.sha256(repr(flags).encode()).hexdigest(),'generators_sha256':hashlib.sha256(repr(sig).encode()).hexdigest()}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'audits/inventory/VOL_IV_B_COMBINATORIAL_A1_independent_certificate.json');args=parser.parse_args()
    result={'F5':model5(),'PSL2_F13':model13(),'exact_checks_passed':len(TESTS),'check_names':TESTS,'scope':'Exact finite groups, affine F5 incidences, projected F13 subset incidences, all point links, all flags and actual group actions. All-base conclusions proved separately; no candidate code reused.'}
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='check_names'},indent=2))
if __name__=='__main__':main()
