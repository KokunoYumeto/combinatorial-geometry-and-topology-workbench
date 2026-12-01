#!/usr/bin/env python3
"""Export every arithmetic test from the frozen independent A1 certificate.

This is a source-informed post-freeze completeness replay, not a new blind check.
It imports only the team's original independent implementation, and leaves that
program and its frozen JSON unchanged.  No supplied source program is imported.
"""
from argparse import ArgumentParser
from collections import Counter
import hashlib
import importlib.util
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROGRAM = ROOT / 'code/VOL_IV_B_COMBINATORIAL_A1_surface_blind_check.py'
FROZEN = ROOT / 'audits/combinatorial/VOL_IV_B_COMBINATORIAL_A1_surface_blind_check.json'
FROZEN_SHA = '09fa22e2ff021fc92dd73132d39796a986d9c6beb52a2d3dde44fdf1f73ca897'
PROGRAM_SHA = '86335e6bb7ae07a6c559b871ef63ec99849df90f189c893e13c34d0906621ac0'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def tuples(x):
    return tuple(tuples(v) for v in x) if isinstance(x, list) else x

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'audits/combinatorial/VOL_IV_B_COMBINATORIAL_A1_arithmetic_replay.json')
    args = parser.parse_args()
    before = {str(p.relative_to(ROOT)): sha(p) for p in (PROGRAM, FROZEN)}
    assert sha(PROGRAM) == PROGRAM_SHA
    assert sha(FROZEN) == FROZEN_SHA
    spec = importlib.util.spec_from_file_location('a1_frozen_independent', PROGRAM)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    source = json.loads(FROZEN.read_text())
    cases = []
    total = 0
    for result in source['results']:
        data = result['certificate']
        matrices = tuples(data['matrices'])
        vertices = tuples(data['vertices'])
        lines = tuples(data['lines'])
        planes = tuples(data['planes'])
        words = data['words']
        assert words[0] == '' and matrices[0] == module.I
        positions = {g: i for i, g in enumerate(matrices)}
        word_positions = {word: i for i, word in enumerate(words)}
        generators = [matrices[word_positions[str(i)]] for i in range(3)]
        transitions = [[positions[module.mm(g, matrix)] for g in generators] for matrix in matrices]
        for matrix, word in zip(matrices, words):
            value = module.I
            for digit in reversed(word):
                value = module.mm(generators[int(digit)], value)
            assert value == matrix
        assert all(0 <= j < len(matrices) for row in transitions for j in row)
        rows = []
        zero_counts = Counter()
        nonzero_counts = Counter()

        def test(kind, indices, values):
            values = list(values)
            if not any(value != module.Z for value in values):
                zero_counts[kind] += 1
                return
            index = module.ideal_index(values, result['golden_ring'])
            assert index == 1, (result['name'], kind, indices, values, index)
            nonzero_counts[kind] += 1
            rows.append({'kind': kind, 'objects': indices,
                         'coefficients_u_plus_vt': values, 'ideal_index': index})

        for i, j in combinations(range(len(vertices)), 2):
            test('distinct_vertices', [i, j],
                 [module.sub(x, y) for x, y in zip(vertices[i], vertices[j])])
        pluckers = [module.wedge2(*line) for line in lines]
        for i, j in combinations(range(len(lines)), 2):
            test('distinct_lines', [i, j], module.pm(pluckers[i], pluckers[j]))
        for i, j in combinations(range(len(planes)), 2):
            test('distinct_planes', [i, j], module.pm(planes[i], planes[j]))
        for i, vertex in enumerate(vertices):
            for j, line in enumerate(lines):
                test('vertex_line', [i, j], module.point_line(vertex, line))
            for k, plane in enumerate(planes):
                test('vertex_plane', [i, k], [module.dot(plane, vertex)])
        for j, line in enumerate(lines):
            for k, plane in enumerate(planes):
                test('line_plane', [j, k], [module.dot(plane, u) for u in line])
        assert dict(nonzero_counts) == result['unit_ideal_tests']
        total += len(rows)
        record = {'name': result['name'], 'parameters': result['parameters'],
                  'coefficient_ring': 'Z[t]/(t^2+t-1)' if result['golden_ring'] else 'Z',
                  'object_coordinates': 'Frozen independent JSON, results[name].certificate; zero-based indices',
                  'group_order': len(matrices), 'group_words': words,
                  'left_generator_transition_indices': transitions,
                  'nonzero_test_counts': dict(nonzero_counts),
                  'prescribed_zero_test_counts': dict(zero_counts),
                  'unit_ideal_tests': rows}
        cases.append(record)
        print(json.dumps({'name': result['name'], 'group': len(matrices),
                          'explicit_unit_ideal_lists': len(rows), 'all_pass': True}), flush=True)
    assert total == 9907
    after = {str(p.relative_to(ROOT)): sha(p) for p in (PROGRAM, FROZEN)}
    assert before == after
    output = {'description': 'Source-informed post-freeze explicit arithmetic replay of the independently reconstructed certificate.',
              'model': 'GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime)',
              'date': '2026-11-30', 'independence_claim': False,
              'frozen_inputs_sha256': before, 'frozen_inputs_unchanged': True,
              'integer_pair_convention': '(u,v) means u+v*t; t^2=1-t; integer rows have v=0',
              'ideal_index_method': 'Z: coefficient gcd; golden ring: gcd of all 2x2 determinants of coefficient vectors and their t-multiples',
              'total_explicit_unit_ideal_lists': total, 'all_pass': True, 'cases': cases}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'sha256': sha(args.output), 'total': total}), flush=True)

if __name__ == '__main__':
    main()
