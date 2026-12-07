"""Original finite controls, written for this audit, 2 December 2026.

No legacy program, manuscript formula, or saved calculation output is imported.
The definitions are the classical determinant graphs on F5^2/{+1,-1}
and the trace-product graph of matrices over F4.
"""
from itertools import product, combinations
import json
from pathlib import Path


def f5_controls():
    neg = lambda v: tuple((-x) % 5 for x in v)
    rep = lambda v: min(v, neg(v))
    vertices = sorted({rep(v) for v in product(range(5), repeat=2) if any(v)})
    det = lambda u, v: (u[0]*v[1]-u[1]*v[0]) % 5
    line = lambda v: tuple((x*pow(next(t for t in v if t), -1, 5)) % 5 for x in v)
    directions = set(map(line, vertices))
    edges = [{frozenset((u, v)) for u, v in combinations(vertices, 2)
              if det(u, v) in values} for values in ({1, 4}, {2, 3})]
    triangles = [{frozenset(t) for t in combinations(vertices, 3)
                  if all(frozenset(e) in graph for e in combinations(t, 2))}
                 for graph in edges]
    projected = [{frozenset(map(line, t)) for t in ts} for ts in triangles]
    anti = {v: rep(tuple(2*x % 5 for x in v)) for v in vertices}
    assert len(vertices) == 12 and len(directions) == 6
    assert all(len(e) == 30 for e in edges)
    assert all(len(t) == 20 for t in triangles)
    assert all(len(t) == 10 for t in projected)
    assert projected[0].isdisjoint(projected[1])
    assert projected[0] | projected[1] == set(map(frozenset, combinations(directions, 3)))
    complement = [{frozenset(directions-t) for t in ps} for ps in projected]
    assert complement[0] == projected[1] and complement[1] == projected[0]
    for u, v in combinations(vertices, 2):
        assert (frozenset((u, v)) in edges[1]) == (frozenset((u, anti[v])) in edges[0])
    return {"vertices":len(vertices), "directions":len(directions),
            "edges":[len(e) for e in edges], "triangles":[len(t) for t in triangles],
            "projected_triangle_sets":[len(t) for t in projected],
            "six_set_complement_swaps_triangle_sets":True,
            "antipode_of_one_endpoint_swaps_edge_relations":True}


def f4_controls():
    # Binary polynomial coordinates with t^2=t+1.
    def mul(a,b):
        q=0
        for i in range(2):
            if (b >> i)&1:q ^= a << i
        if q&4:q ^= 7
        return q
    def mm(a,b):
        return (mul(a[0],b[0])^mul(a[1],b[2]),
                mul(a[0],b[1])^mul(a[1],b[3]),
                mul(a[2],b[0])^mul(a[3],b[2]),
                mul(a[2],b[1])^mul(a[3],b[3]))
    tr=lambda a:a[0]^a[3]
    det=lambda a:mul(a[0],a[3])^mul(a[1],a[2])
    matrices=list(product(range(4),repeat=4))
    trace1=[a for a in matrices if tr(a)==1]
    sizes=[sum(det(a)==d for a in trace1) for d in range(4)]
    vertices=[a for a in trace1 if det(a)==3]  # alpha=t+1, the parent's convention.
    antipode=lambda a:(a[0]^1,a[1],a[2],a[3]^1)
    graphs=[{frozenset((u,v)) for u,v in combinations(vertices,2) if tr(mm(u,v))==d}
            for d in (3,2)]
    triangles=[{frozenset(t) for t in combinations(vertices,3)
                if all(frozenset(e) in graph for e in combinations(t,2))} for graph in graphs]
    assert sizes==[20,20,12,12] and len(vertices)==12
    assert all(antipode(a) in vertices and antipode(a)!=a for a in vertices)
    assert all(len(e)==30 for e in graphs) and all(len(t)==20 for t in triangles)
    for v in vertices:
        for graph in graphs:
            nb={next(iter(e-{v})) for e in graph if v in e}
            assert len(nb)==5
            induced={e for e in graph if e<=nb}
            assert len(induced)==5 and all(sum(x in e for e in induced)==2 for x in nb)
    return {"trace1_determinant_fibers":sizes,"selected_determinant":"t+1",
            "vertices":len(vertices),"edges":[len(g) for g in graphs],
            "triangles":[len(t) for t in triangles],"all_vertex_links_are_5_cycles":True,
            "antipodism_is_U_plus_I":True}


if __name__ == '__main__':
    report={"checker":"GPT-6 Astra Pro", "method":"original exhaustive finite control; no prior script imported",
            "f5":f5_controls(),"f4":f4_controls()}
    target=Path(__file__).with_name('finite_controls.json')
    target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
