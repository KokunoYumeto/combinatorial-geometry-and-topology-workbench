#!/usr/bin/env python3
"""Export the delivered historical-note judgments; no mathematical computation.

Input is the accompanying derived inventory JSON, not the original source files.
Only Python's standard library is needed. The script does not read paper proofs.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

PREFIX = "VOL_IV_B_COMBINATORIAL_papers_"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name(
        PREFIX + "TRI_NOTES_INVENTORY_DATA.json"))
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    args = parser.parse_args()
    data = json.loads(args.data.read_text(encoding="utf-8"))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    specs = [
        ("items", "TRI_NOTE_ITEMS.tsv"),
        ("curated_inventory", "TRI_NOTE_ONLY_INVENTORY.tsv"),
        ("source_reconciliations", "TRI_SOURCE_RECONCILIATION.tsv"),
    ]
    result = {}
    for key, name in specs:
        rows = data[key]
        if not rows:
            raise ValueError(f"Empty inventory section: {key}")
        fields = list(rows[0])
        if any(set(row) != set(fields) for row in rows):
            raise ValueError(f"Inconsistent columns: {key}")
        path = args.output_dir / (PREFIX + name)
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t",
                                    lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        result[path.name] = {
            "rows": len(rows),
            "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
