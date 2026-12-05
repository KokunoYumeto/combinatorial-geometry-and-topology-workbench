#!/usr/bin/env python3
"""Finite checks built directly from the actual-vector presentation.

No project file is imported.  The only mathematical dependency is SymPy's
integer Smith-normal-form routine.  Ring operations, primitive vectors, basis
edges, triangle triples, relations, and permutation tests are enumerated here.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from dataclasses import dataclass
from pathlib import Path

import sympy
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


@dataclass
class Ring:
    name: str
    elements: tuple
    zero: object
    one: object
    add: object
    mul: object
    neg: object

    def units(self):
        return tuple(a for a in self.elements
                     if any(self.mul(a, b) == self.one for b in self.elements))


def zn(n):
    return Ring(f"Z/{n}Z", tuple(range(n)), 0, 1,
                lambda a, b: (a + b) % n,
                lambda a, b: (a * b) % n,
                lambda a: (-a) % n)


def product_ring(m, n):
    return Ring(f"Z/{m}Z x Z/{n}Z",
                tuple(itertools.product(range(m), range(n))), (0, 0), (1, 1),
                lambda a, b: ((a[0] + b[0]) % m, (a[1] + b[1]) % n),
                lambda a, b: ((a[0] * b[0]) % m, (a[1] * b[1]) % n),
                lambda a: ((-a[0]) % m, (-a[1]) % n))


def f4():
    # Bit-polynomials over F_2, reduced modulo x^2+x+1.
    def multiply(a, b):
        value = 0
        for i in range(2):
            if (b >> i) & 1:
                value ^= a << i
        if value & 4:
            value ^= 7
        return value
    return Ring("F4", tuple(range(4)), 0, 1,
                lambda a, b: a ^ b, multiply, lambda a: a)


def additive_span(generators, zero, add):
    seen = {zero}
    frontier = [zero]
    while frontier:
        a = frontier.pop()
        for b in generators:
            c = add(a, b)
            if c not in seen:
                seen.add(c)
                frontier.append(c)
    return seen


class Geometry:
    def __init__(self, ring):
        self.r = r = ring
        self.units = set(r.units())
        self.all_vectors = tuple(itertools.product(r.elements, repeat=2))
        self.add = lambda a, b: (r.add(a[0], b[0]), r.add(a[1], b[1]))
        self.neg = lambda a: (r.neg(a[0]), r.neg(a[1]))
        self.scale = lambda t, a: (r.mul(t, a[0]), r.mul(t, a[1]))
        self.det = lambda a, b: r.add(r.mul(a[0], b[1]), r.neg(r.mul(a[1], b[0])))
        self.vertices = tuple(a for a in self.all_vectors if any(
            r.add(r.mul(a[0], x), r.mul(a[1], y)) == r.one
            for x, y in self.all_vectors))
        self.index = {a: i for i, a in enumerate(self.vertices)}
        self.edges = tuple((i, j) for i in range(len(self.vertices))
                           for j in range(i + 1, len(self.vertices))
                           if self.det(self.vertices[i], self.vertices[j]) in self.units)
        self.triangles = set()
        for i, j in self.edges:
            third = self.neg(self.add(self.vertices[i], self.vertices[j]))
            tri = frozenset((i, j, self.index[third]))
            assert len(tri) == 3
            self.triangles.add(tri)
        neighbors = {i: set() for i in range(len(self.vertices))}
        for i, j in self.edges:
            neighbors[i].add(j)
            neighbors[j].add(i)
        self.components = []
        remaining = set(neighbors)
        while remaining:
            start = min(remaining)
            comp, frontier = {start}, [start]
            while frontier:
                for j in neighbors[frontier.pop()]:
                    if j not in comp:
                        comp.add(j)
                        frontier.append(j)
            remaining -= comp
            self.components.append(tuple(sorted(comp)))
        self.component_of = {i: k for k, comp in enumerate(self.components) for i in comp}

    def relation_rows(self, include_basis_relations=True):
        count = len(self.vertices)
        rows = []
        for i, a in enumerate(self.vertices):
            row = [0] * count
            row[i] += 1
            row[self.index[self.neg(a)]] += 1
            rows.append(row)
        if include_basis_relations:
            for i, j in self.edges:
                row = [0] * count
                row[i] += 1
                row[j] += 1
                row[self.index[self.add(self.vertices[i], self.vertices[j])]] -= 1
                rows.append(row)
        return rows

    def presentation(self, include_basis_relations=True):
        rows = self.relation_rows(include_basis_relations)
        zero_vector = (self.r.zero, self.r.zero)
        # Check the proposed coordinate map against each literal relation.
        for row in rows:
            support = [i for i, coefficient in enumerate(row) if coefficient]
            assert len({self.component_of[i] for i in support}) <= 1
            value = zero_vector
            for coefficient, a in zip(row, self.vertices):
                term = a if coefficient >= 0 else self.neg(a)
                for _ in range(abs(coefficient)):
                    value = self.add(value, term)
            assert value == zero_vector
        diagonal = smith_normal_form(Matrix(rows), domain=ZZ)
        entries = [abs(int(diagonal[i, i])) for i in range(min(diagonal.shape))]
        nonzero = [d for d in entries if d]
        free_rank = len(self.vertices) - len(nonzero)
        torsion = [d for d in nonzero if d != 1]
        order = None if free_rank else math.prod(torsion)
        image_sizes = [len(additive_span(
            [self.vertices[i] for i in comp], zero_vector, self.add))
            for comp in self.components]
        codomain_order = len(self.all_vectors) ** len(self.components)
        onto = all(size == len(self.all_vectors) for size in image_sizes)
        return {
            "relation_rows": len(rows), "free_rank": free_rank,
            "torsion_invariant_factors": torsion, "presentation_order": order,
            "coordinate_image_sizes": image_sizes, "coordinate_map_onto": onto,
            "coordinate_codomain_order": codomain_order,
            "coordinate_map_isomorphism": onto and order == codomain_order,
        }

    def permutation_is_triangle_automorphism(self, permutation):
        if sorted(permutation) != list(range(len(self.vertices))):
            return False
        # Finiteness and injectivity make equality of triangle sets follow.
        return all(frozenset(permutation[i] for i in tri) in self.triangles
                   for tri in self.triangles)

    def permutation_is_unit_equivariant(self, permutation):
        return all(
            permutation[self.index[self.scale(u, a)]] ==
            self.index[self.scale(u, self.vertices[permutation[i]])]
            for u in self.units for i, a in enumerate(self.vertices))

    def all_triangle_automorphisms(self, require_units=True):
        result = set()
        for permutation in itertools.permutations(range(len(self.vertices))):
            if require_units and not self.permutation_is_unit_equivariant(permutation):
                continue
            if self.permutation_is_triangle_automorphism(permutation):
                result.add(permutation)
        return result

    def matrix_permutations(self):
        r = self.r
        answer = set()
        for a, b, c, d in itertools.product(r.elements, repeat=4):
            if r.add(r.mul(a, d), r.neg(r.mul(b, c))) not in self.units:
                continue
            permutation = tuple(self.index[(
                r.add(r.mul(a, x), r.mul(b, y)),
                r.add(r.mul(c, x), r.mul(d, y))) ]
                for x, y in self.vertices)
            answer.add(permutation)
        return answer


def run():
    rings = [zn(2), zn(3), zn(4), zn(5), zn(6), zn(8), f4(),
             product_ring(2, 2), product_ring(2, 3)]
    summaries = []
    geometries = {}
    for r in rings:
        g = Geometry(r)
        geometries[r.name] = g
        unit_generated = additive_span(r.units(), r.zero, r.add) == set(r.elements)
        presentation = g.presentation()
        if unit_generated:
            assert presentation["coordinate_map_isomorphism"]
        summaries.append({
            "ring": r.name, "ring_order": len(r.elements),
            "units": len(g.units), "additively_generated_by_units": unit_generated,
            "primitive_vectors": len(g.vertices), "basis_edges": len(g.edges),
            "basis_triangles": len(g.triangles),
            "graph_components": len(g.components), "presentation": presentation,
        })

    automorphisms = []
    for name in ("Z/2Z", "Z/3Z", "Z/2Z x Z/2Z"):
        g = geometries[name]
        literal = g.all_triangle_automorphisms()
        linear = g.matrix_permutations()
        assert linear <= literal
        if name != "Z/2Z x Z/2Z":
            assert literal == linear
        automorphisms.append({"ring": name,
                              "literal_unit_equivariant_triangle_automorphisms": len(literal),
                              "matrix_permutations": len(linear),
                              "sets_equal": literal == linear})

    # Deliberately false control 1: omit the addition relations over F_2.
    damaged = geometries["Z/2Z"].presentation(include_basis_relations=False)
    assert not damaged["coordinate_map_isomorphism"]

    # Deliberately false control 2: omit unit equivariance over F_4.
    g4 = geometries["F4"]
    frobenius = tuple(g4.index[(g4.r.mul(a, a), g4.r.mul(b, b))]
                      for a, b in g4.vertices)
    frobenius_triangle = g4.permutation_is_triangle_automorphism(frobenius)
    frobenius_units = g4.permutation_is_unit_equivariant(frobenius)
    frobenius_linear = frobenius in g4.matrix_permutations()
    assert frobenius_triangle and not frobenius_units and not frobenius_linear

    # Deliberately false control 3: drop the additive-unit hypothesis.
    gp = geometries["Z/2Z x Z/2Z"]
    factor_swap = tuple(gp.index[((a[1], a[0]), (b[1], b[0]))]
                        for a, b in gp.vertices)
    swap_triangle = gp.permutation_is_triangle_automorphism(factor_swap)
    swap_units = gp.permutation_is_unit_equivariant(factor_swap)
    swap_linear = factor_swap in gp.matrix_permutations()
    assert swap_triangle and swap_units and not swap_linear

    # Deliberately false control 4: a general invertible determinant need not
    # preserve determinant modulo {1,-1}. Test the literal standard triangle.
    g5 = geometries["Z/5Z"]
    determinant_class = lambda value: sorted({value, g5.r.neg(value)})
    e1, e2 = (1, 0), (0, 1)
    before = determinant_class(g5.det(e1, e2))
    after_bad = determinant_class(g5.det((2, 0), e2))
    after_good = determinant_class(g5.det((4, 0), e2))
    assert before != after_bad and before == after_good

    return {
        "status": "PASS", "construction": "literal finite definitions plus integer Smith normal form",
        "sympy_version": sympy.__version__, "rings": summaries,
        "automorphism_enumerations": automorphisms,
        "deliberately_false_controls": {
            "omit_basis_relations_over_F2": damaged,
            "F4_frobenius_without_unit_equivariance": {
                "triangle_automorphism": frobenius_triangle,
                "unit_equivariant": frobenius_units,
                "matrix_induced": frobenius_linear},
            "F2_product_factor_swap_without_unit_generation": {
                "triangle_automorphism": swap_triangle,
                "unit_equivariant": swap_units,
                "matrix_induced": swap_linear},
            "F5_determinant_type": {"original": before,
                "determinant_2": after_bad, "determinant_minus_1": after_good},
        },
        "scope_limit": "Finite evidence only; it does not prove the infinite-ring or compact-space results.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(run(), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
