#!/usr/bin/env python3
"""Independent, standard-library checks from the displayed definitions.

Run in any empty directory containing this file:
    python VOL_IV_B_COMBINATORIAL_papers_referee_checks.py > output.json
No repository files or prior computation outputs are read.
This verifies finite incidence data, not a permutation-group search or a proof
of the uniform theorems. All positive and deliberately false controls are local.
"""
from collections import Counter, deque
from math import gcd
import json


def matmul(a, b, p):
    return ((a[0]*b[0]+a[1]*b[2]) % p,
            (a[0]*b[1]+a[1]*b[3]) % p,
            (a[2]*b[0]+a[3]*b[2]) % p,
            (a[2]*b[1]+a[3]*b[3]) % p)


def canon(a, p):
    a = tuple(x % p for x in a)
    return min(a, tuple(-x % p for x in a))


def distance_certificate():
    p = 13
    one = (1, 0, 0, 1)
    x = (0, 1, 12, 0)
    y = (1, 4, 9, 11)
    z = (4, 11, 12, 4)
    a = (1, 2, 12, 12)
    def mul(g, h):
        return canon(matmul(g, h, p), p)
    def power(g, k):
        ans = one
        for _ in range(k):
            ans = mul(ans, g)
        return ans
    C = [power(z, j) for j in range(7)]
    assert len(set(C)) == 7 and power(z, 7) == one
    assert power(x, 2) == power(a, 2) == power(y, 3) == one
    assert mul(mul(x, y), z) == one
    group = {one}
    queue = deque([one])
    while queue:
        g = queue.popleft()
        for h in (x, z):
            q = mul(g, h)
            if q not in group:
                group.add(q)
                queue.append(q)
    direct = {canon((b,c,d,e),p) for b in range(p) for c in range(p)
              for d in range(p) for e in range(p) if (b*e-c*d)%p == 1}
    assert group == direct and len(group) == 1092
    def coset(g):
        return min(mul(g, h) for h in C)
    vertices = sorted({coset(g) for g in group})
    number = {g:i for i,g in enumerate(vertices)}
    def vid(g):
        return number[coset(g)]
    adjacency = [set() for _ in vertices]
    faces = set()
    y2 = mul(y,y)
    for g in group:
        u, v = vid(g), vid(mul(g,x))
        adjacency[u].add(v)
        faces.add(tuple(sorted((u,vid(mul(g,y)),vid(mul(g,y2))))))
    assert all(len(s)==7 for s in adjacency)
    assert all(len(set(t))==3 for t in faces)
    graph_faces = {tuple(sorted((u,v,w))) for u in range(len(vertices))
                   for v in adjacency[u] for w in adjacency[u] & adjacency[v]}
    assert graph_faces == faces and len(faces)==364
    assert sum(map(len,adjacency))//2 == 546
    for u in range(len(vertices)):
        link = adjacency[u]
        assert all(len(adjacency[v] & link)==2 for v in link)
        seen={next(iter(link))}; todo=list(seen)
        while todo:
            v=todo.pop()
            for w in adjacency[v] & link:
                if w not in seen:
                    seen.add(w);todo.append(w)
        assert seen==link
    eta = [vid(mul(g,a)) for g in vertices]
    assert all(eta[eta[u]]==u and eta[u]!=u for u in range(len(vertices)))
    assert all({eta[v] for v in adjacency[u]}==adjacency[eta[u]]
               for u in range(len(vertices)))
    assert mul(mul(a,z),a)==power(z,6)
    assert mul(mul(a,x),a)==mul(mul(power(z,5),x),power(z,2))
    root = vid(one)
    dist = {root:0}; queue=deque([root])
    while queue:
        u=queue.popleft()
        for v in adjacency[u]:
            if v not in dist:
                dist[v]=dist[u]+1;queue.append(v)
    distribution=[Counter(dist.values())[i] for i in range(8)]
    assert distribution==[1,7,21,49,49,21,7,1]
    assert dist[eta[root]]==7
    twist=[{eta[v] for v in adjacency[u]} for u in range(len(vertices))]
    twisted_triangles=sum(len(twist[u]&twist[v]) for u in range(len(vertices))
                          for v in twist[u])//6
    assert twisted_triangles==0
    # All rows are independently used as matrix/coset input, not as BFS output.
    rows=[
      ((1,0,0,1),0,[2,2,2,2,2,2,2]),
      ((0,1,12,0),1,[1,2,2,3,3,4,5]),
      ((0,1,12,3),2,[2,2,4,5,6,8,10]),
      ((0,3,4,1),2,[2,3,5,9,10,11,12]),
      ((0,3,4,12),2,[2,3,4,6,7,11,12]),
      ((0,1,12,1),3,[3,5,7,8,14,16,18]),
      ((0,1,12,4),3,[5,6,8,9,11,14,18]),
      ((0,1,12,6),3,[3,6,7,9,10,13,14]),
      ((0,1,12,9),3,[4,7,8,10,11,13,17]),
      ((0,1,12,12),3,[3,4,8,9,13,16,17]),
      ((0,3,4,0),3,[4,5,7,9,12,12,19]),
      ((0,4,3,1),3,[4,5,11,11,15,19,19]),
      ((0,1,12,2),4,[8,9,10,16,17,20,22]),
      ((0,1,12,11),4,[6,7,8,16,18,21,22]),
      ((0,2,6,0),4,[12,17,18,19,19,20,21]),
      ((0,3,4,4),4,[6,10,13,14,17,18,22]),
      ((0,3,4,6),4,[9,10,13,15,16,18,20]),
      ((0,3,4,7),4,[6,7,14,15,16,17,21]),
      ((0,4,3,5),4,[11,12,12,15,15,20,21]),
      ((0,1,12,5),5,[13,15,17,19,21,22,23]),
      ((0,1,12,8),5,[14,15,18,19,20,22,23]),
      ((0,2,6,3),5,[13,14,16,20,21,23,23]),
      ((0,5,5,0),6,[20,21,22,22,23,23,24]),
      ((1,2,12,12),7,[23,23,23,23,23,23,23])]
    orbit_ids={}
    orbit_sizes=[]
    for i,(g,level,ns) in enumerate(rows,1):
        orbit={vid(mul(h,g)) for h in C}
        orbit_sizes.append(len(orbit))
        assert all(v not in orbit_ids for v in orbit)
        assert all(dist[v]==level for v in orbit)
        orbit_ids.update({v:i for v in orbit})
    assert len(orbit_ids)==156 and orbit_sizes==[1]+[7]*22+[1]
    actual_neighbors=[]
    for i,(g,level,ns) in enumerate(rows,1):
        actual=sorted(orbit_ids[v] for v in adjacency[vid(g)])
        assert actual==ns, (i,actual,ns)
        actual_neighbors.append(actual)
    # Explicit rejection controls: wrong marking conclusion and corrupted table.
    assert dist[eta[root]] != 5
    assert rows[-1][1]-1 != dist[eta[root]]
    corrupted=rows[1][2].copy();corrupted[0]=24
    assert corrupted != actual_neighbors[1]
    assert len(graph_faces)>0  # Identity endpoint twist has triangles.
    return {'group_order':len(group),'vertices':len(vertices),'edges':546,
            'faces':len(faces),'genus':14,'distance_distribution':distribution,
            'antipodal_distance':dist[eta[root]],'twisted_triangles':twisted_triangles,
            'certificate_rows_checked':len(rows),'certificate_orbit_sizes':orbit_sizes,
            'false_controls_rejected':['distance_five','last_level_six',
                                       'corrupted_neighbor_row','identity_twist_triangle_free']}


def family(m, test_full=True):
    P=sorted({canon((c,d),12) for c in range(12) for d in range(12)
              if gcd(gcd(c,d),12)==1})
    assert len(P)==48
    pindex={p:i for i,p in enumerate(P)}
    count=48*m*m
    def encode(u,v,c,d):
        return (u % m*m+v % m)*48+pindex[canon((c,d),12)]
    permutations=[[] for _ in range(5)]
    for u in range(m):
      for v in range(m):
       for c,d in P:
        vals=[encode(1-u,-v,-d,c),
              encode(v,v-u,c+d,d),
              encode(u-v,-v,c,-d),
              encode(u,v,5*c,5*d),
              encode(u-v,-v,5*c,d)]
        for dest,value in zip(permutations,vals):dest.append(value)
    x,r,theta,lam,f=permutations
    assert all(len(set(g))==count for g in permutations)
    root=encode(0,0,1,0)
    edge=root*count+x[root]
    darts={edge};queue=deque([edge])
    while queue:
        d=queue.popleft();u,v=divmod(d,count)
        for g in (x,r):
            q=g[u]*count+g[v]
            if q not in darts:darts.add(q);queue.append(q)
    adjacency=[set() for _ in range(count)]
    for d in darts:
        u,v=divmod(d,count);adjacency[u].add(v)
    occupied=sum(bool(s) for s in adjacency)
    out={'m':m,'prescribed_vertices':count,'vertices_in_edge_orbit':occupied,
         'directed_edges_in_generator_orbit':len(darts),
         'valence_distribution':dict(sorted(Counter(map(len,adjacency)).items()))}
    if not test_full:
        assert occupied<count or len(darts)!=576*m*m
        out['false_full_vertex_surface_claim_rejected']=True
        return out
    assert occupied==count and len(darts)==576*m*m
    assert all(len(s)==12 for s in adjacency)
    assert all(u not in adjacency[u] and all(u in adjacency[v] for v in adjacency[u])
               for u in range(count))
    for u in range(count):
        assert x[x[u]]==u and theta[theta[u]]==u and f[f[u]]==u
        assert x[r[x[r[x[r[u]]]]]]==u
        assert theta[x[theta[u]]]==x[u]
        assert f[x[f[u]]]==lam[x[u]]
        v=u
        for _ in range(5):v=r[v]
        assert f[r[f[u]]]==v
        v=u
        for _ in range(11):v=r[v]
        assert theta[r[theta[u]]]==v and r[v]==u
        assert f[lam[u]]==lam[f[u]] and theta[lam[u]]==lam[theta[u]]
        assert f[theta[u]]==theta[f[u]]
        assert lam[x[u]]==x[lam[u]] and lam[r[u]]==r[lam[u]]
        assert {f[v] for v in adjacency[u]}=={lam[v] for v in adjacency[f[u]]}
        assert not adjacency[u] & {lam[v] for v in adjacency[u]}
        link=adjacency[u]
        assert all(len(adjacency[v]&link)==2 for v in link)
        seen={next(iter(link))};todo=list(seen)
        while todo:
            v=todo.pop()
            for w in adjacency[v]&link:
                if w not in seen:seen.add(w);todo.append(w)
        assert seen==link
    assert [u for u in range(count) if r[u]==u]==sorted((root,lam[root]))
    n=[];v=x[root]
    for _ in range(12):n.append(v);v=r[v]
    assert len(set(n))==12
    assert all(f[n[j]]==n[5*j % 12] for j in range(12))
    dist={root:0};queue=deque([root])
    while queue:
        u=queue.popleft()
        for v in adjacency[u]:
            if v not in dist:dist[v]=dist[u]+1;queue.append(v)
    assert len(dist)==count and dist[lam[root]]==3
    out.update(edges=len(darts)//2,faces=sum(len(adjacency[v]&adjacency[u])
             for u in range(count) for v in adjacency[u])//6,
             fixed_points_of_r=2,lambda_distance=dist[lam[root]],
             all_links_twelve_cycles=True,all_conjugation_formulas=True,
             disjoint_endpoint_twist=True)
    assert out['faces']==192*m*m
    return out


def torus(m):
    verts=[(a,b) for a in range(m) for b in range(m)]
    dirs=[(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)]
    adj={u:{((u[0]+d[0])%m,(u[1]+d[1])%m) for d in dirs} for u in verts}
    faces={tuple(sorted((u,((u[0]+1)%m,u[1]),((u[0]+1)%m,(u[1]+1)%m)))) for u in verts}
    faces|={tuple(sorted((u,(u[0],(u[1]+1)%m),((u[0]+1)%m,(u[1]+1)%m)))) for u in verts}
    triangles={tuple(sorted((u,v,w))) for u in verts for v in adj[u] for w in adj[u]&adj[v]}
    if m>=4:assert triangles==faces and len(faces)==2*m*m
    else:assert triangles!=faces
    return {'m':m,'faces':len(faces),'graph_triangles':len(triangles),
            'clique_equality':triangles==faces,'false_m3_control_rejected':m!=3 or triangles!=faces}


def pinned_control():
    # D8 = <r,s | r^4=s^2=1, srs=r^-1>, elements r^i s^j.
    def mul(g,h):return ((g[0]+(-1)**g[1]*h[0])%4,(g[1]+h[1])%2)
    def prod(A,B):return {mul(a,b) for a in A for b in B}
    one=(0,0);T={one,(2,0)};U={one,(0,1)};w=(1,1)
    N=T|{mul(t,w) for t in T};B=prod(T,U)
    U1={mul(mul(w,u),w) for u in U}
    assert U&U1=={one} and B&N==T and B&U1==U1
    triples=prod(B,U1)
    assert len(triples)==4< len(U)*len(T)*len(U1)
    return {'group_order':8,'U_intersect_U1_order':1,'B_intersect_N_order':2,
            'B_intersect_U1_order':2,'triple_domain_size':8,'triple_image_size':4,
            'false_inference_from_pinned_intersection_rejected':True}


if __name__=='__main__':
    result={'description':'Independent definitions and full printed orbit-certificate check',
            'distance_example':distance_certificate(),
            'family':[family(m) for m in (1,5,7,35)],
            'excluded_moduli':[family(m,False) for m in (2,3)],
            'torus':[torus(m) for m in (3,4,5)],'pinned_control':pinned_control()}
    print(json.dumps(result,indent=2,sort_keys=True))
