#!/usr/bin/env python3
"""Regenerate archived, authored review records from the delivered snapshot.

This is a deterministic record exporter, not a mathematical checker, a fresh
reading of source files, or authentication of historical review claims. The
snapshot includes original source hashes and exact authored record text; it
contains no external paper. Usage: python SCRIPT --output-dir DESTINATION
"""
import argparse
import hashlib
import json
from pathlib import Path
import re


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', type=Path, default=Path(__file__).with_name(Path(__file__).stem + '_inputs.json'))
    p.add_argument('--output-dir', type=Path, required=True)
    a = p.parse_args()
    raw = a.input.read_bytes()
    data = json.loads(raw)
    assert data['schema_version'] == 1
    assert re.fullmatch(r'[0-9a-f]{64}', data['original_generator_sha256'])
    a.output_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for item in data['outputs']:
        name = item['name']
        assert Path(name).name == name and name not in {'.', '..'}
        content = item['text'].encode('utf-8')
        assert hashlib.sha256(content).hexdigest() == item['sha256'], name
        target = a.output_dir / name
        target.write_bytes(content)
        assert target.read_bytes() == content
        records.append({'name': name, 'sha256': item['sha256'], 'bytes': len(content)})
    print(json.dumps({'status': 'PASS', 'input_sha256': hashlib.sha256(raw).hexdigest(),
                      'records': records, 'scope': data['scope']}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
