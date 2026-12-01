#!/usr/bin/env python3
"""Exact small matrix data for the analytic regular-polyhedra proofs.

Original implementation, GPT-6 Astra (OpenAI; effort not exposed), 2026-11-30.
This is a source-informed supplementary calculation, not a blind reproof.
Only the Python standard library is required.
"""
import argparse
import json
from collections import Counter, deque
from pathlib import Path

P = 13

def normal(m):
    c = pow(next(v % P for v in m if v % P), -1, P)
    return tuple(v * c % P for v in m)

def mul(a, b):
    return normal((a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
                   a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3]))

def inv(a):
    return normal((a[3], -a[1], -a[2], a[0]))

I = (1, 0, 0, 1)
X = normal((0, 1, 12, 0))
Y = normal((1, 2, 5, 11))
Z = inv(mul(X, Y))
A = normal((1, 10, 5, 12))
S = normal((1, 7, 7, 12))

def power(a, n):
    b = I
    for _ in range(n):
        b = mul(b, a)
    return b

def order(a):
    b = a
    for n in range(1, 2000):
        if b == I:
            return n
        b = mul(b, a)
    raise AssertionError("order bound exceeded")

def main():
    words = {I: ""}
    queue = deque([I])
    while queue:
        g = queue.popleft()
        for name, h in (("x", X), ("y", Y), ("Y", inv(Y))):
            gh = mul(g, h)
            if gh not in words:
                words[gh] = words[g] + name
                queue.append(gh)
    assert len(words) == 1092
    T = normal((1, 1, 0, 1))
    assert T in words
    U = [power(Z, j) for j in range(7)]
    assert len(set(U)) == 7
    def coset(g):
        return min(mul(g, u) for u in U)
    vertices = sorted({coset(g) for g in words})
    assert len(vertices) == 156
    root = coset(I)
    neighbour = {g: sorted({coset(mul(mul(g, u), X)) for u in U})
                 for g in vertices}
    assert {len(v) for v in neighbour.values()} == {7}
    distance = {root: 0}
    paths = {root: []}
    path_matrices = {root: I}
    queue = deque([root])
    while queue:
        g = queue.popleft()
        for j, u in enumerate(U):
            raw = mul(mul(path_matrices[g], u), X)
            h = coset(raw)
            if h not in distance:
                distance[h] = distance[g]+1
                paths[h] = paths[g]+[j]
                path_matrices[h] = raw
                queue.append(h)
    assert len(distance) == 156
    antipode = coset(A)
    assert distance[antipode] == 5
    ux_u = {mul(mul(u, X), v) for u in U for v in U}
    axa = mul(mul(A, X), inv(A))
    assert axa not in ux_u
    theta = lambda g: mul(mul(S, g), inv(S))
    assert theta(X) == X
    assert coset(mul(theta(power(Y, 2)), X)) == coset(power(Y, 2))
    assert {theta(u) for u in U} == {mul(mul(X,u),X) for u in U}
    assert coset(mul(theta(A), X)) == coset(mul(X, A))
    assert mul(mul(A,Z),A) == inv(Z)
    remaining = set(vertices)
    orbit_table = []
    while remaining:
        g = min(remaining)
        orbit = {coset(mul(u,g)) for u in U}
        remaining -= orbit
        assert len({distance[v] for v in orbit}) == 1
        orbit_table.append(dict(representative=g, size=len(orbit),
                                distance=distance[g]))
    orbit_table.sort(key=lambda q:(q['distance'],q['representative']))
    orbit_index = {}
    for i,row in enumerate(orbit_table):
        row['index']=i
        for u in U:
            orbit_index[coset(mul(u,row['representative']))]=i
    for row in orbit_table:
        row['neighbour_orbits']=sorted({orbit_index[v]
            for v in neighbour[row['representative']]})
    result = dict(
        modulus=P, convention="projective matrices normalized at first nonzero entry; words multiply left to right; Y=y inverse",
        matrices=dict(x=X,y=Y,z=Z,a=A,s=S),
        orders={k:order(v) for k,v in dict(x=X,y=Y,z=Z,a=A,s=S).items()},
        generated_group_order=len(words),
        upper_unipotent=dict(matrix=T,word=words[T]),
        vertex_count=len(vertices),
        distance_spheres=dict(sorted(Counter(distance.values()).items())),
        a_coset=antipode,a_distance=distance[antipode],
        a_path_indices=paths[antipode],
        path_convention="the product z^j1 x z^j2 x ... z^j5 x belongs to aU",
        a_path_matrix=path_matrices[antipode],
        U_double_coset_size=len(ux_u),a_x_a=axa,
        a_x_a_in_U_x_U=axa in ux_u,
        a_x_a_vertex_distance=distance[coset(axa)],
        a_conjugates_z_to_inverse=True,theta_fixes_x=True,
        theta_U_equals_xUx=True,reflection_fixes_third_triangle_vertex=True,
        reflection_commutes_with_pairing=True,
        U_orbits=orbit_table,
    )
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({k:result[k] for k in (
        "orders","generated_group_order","upper_unipotent","distance_spheres",
        "a_distance","a_path_indices","U_double_coset_size","a_x_a")}))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=str(Path(__file__).resolve().parents[1]/
        "audits/combinatorial/VOL_IV_B_COMBINATORIAL_regular_polyhedra_proof_data.json"))
    args = parser.parse_args()
    main()
