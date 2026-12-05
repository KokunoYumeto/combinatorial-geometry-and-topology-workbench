#!/usr/bin/env python3
"""Export the eighty authored cote-76 placement records from their own JSON.

Run in a new directory containing only this program and FLAGS_NOTE_ROWS.json:
  python -I VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_EXPORT.py --input VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_ROWS.json --output-dir out
Expected: 80 unique rows, four K76 packets, exact nine-column TSV and PASS.
This program verifies serialization and identifiers, not source reading or proofs.
"""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path

FIELDS = ['item_id', 'source_locator', 'paraphrase', 'disposition',
          'destination_paper', 'destination_labels', 'reason', 'credit', 'check_scope']


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input', type=Path, default=Path(__file__).with_name('VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_ROWS.json'))
    ap.add_argument('--output-dir', type=Path, default=Path('.'))
    a = ap.parse_args()
    raw = a.input.read_bytes()
    data = json.loads(raw)
    rows = data['rows']
    assert len(rows) == 80
    assert len({r['item_id'] for r in rows}) == 80
    assert set(r['item_id'][:6] for r in rows) == {'K76-01', 'K76-02', 'K76-03', 'K76-04'}
    for r in rows:
        assert set(r) == set(FIELDS)
        assert all(r[k].strip() for k in FIELDS if k not in {'destination_paper', 'destination_labels'})
    f = io.StringIO(newline='')
    w = csv.DictWriter(f, fieldnames=FIELDS, delimiter='\t', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    body = f.getvalue().encode('utf-8')
    assert list(csv.DictReader(io.StringIO(body.decode()), delimiter='\t')) == rows
    a.output_dir.mkdir(parents=True, exist_ok=True)
    target = a.output_dir / 'VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_INVENTORY.tsv'
    target.write_bytes(body)
    report = {'status': 'PASS', 'rows': len(rows), 'fields': FIELDS,
              'by_packet': dict(sorted(Counter(r['item_id'][:6] for r in rows).items())),
              'by_disposition': dict(sorted(Counter(r['disposition'] for r in rows).items())),
              'input_sha256': hashlib.sha256(raw).hexdigest(),
              'output_sha256': hashlib.sha256(body).hexdigest(),
              'scope': 'Exact export of authored reading/placement judgments; does not repeat source reading, infer theorem truth or promote historical checks to fresh ones.'}
    (a.output_dir / 'VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_EXPORT_CHECK.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
