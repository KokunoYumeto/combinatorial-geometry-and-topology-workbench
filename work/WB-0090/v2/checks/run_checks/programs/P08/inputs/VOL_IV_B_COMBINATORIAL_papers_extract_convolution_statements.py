#!/usr/bin/env python3
"""Regenerate the convolution statement table and all 32 old dispositions.

Only delivered TeX, its delivered label-number table, and the author's
delivered old-item inventory are read. No attachment or network is accessed.
"""
import argparse
import csv
import json
from pathlib import Path
import re

PREFIX = "VOL_IV_B_COMBINATORIAL_papers_"


def write_tsv(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paper", type=Path, default=Path("."))
    parser.add_argument("--inventory", type=Path, default=Path(
        "../../audit/convolution/" + PREFIX + "formal_result_inventory.tsv"))
    args = parser.parse_args()
    paper = args.paper
    main_tex = paper / (PREFIX + "convolution_chains.tex")
    with (paper / (PREFIX + "convolution_label_numbers.tsv")).open(newline="") as stream:
        labels = {row["label"]: (row["number"], row["pdf_page"], row["anchor_page"])
                  for row in csv.DictReader(stream, delimiter="\t")}
    inputs = re.findall(r"\\input\{([^}]+)\}", main_tex.read_text())
    pattern = re.compile(
        r"\\begin\{(maintheorem|theorem|proposition|lemma|corollary|definition|example)\}"
        r"(?:\[([^\]]+)\])?(.*?)\\end\{\1\}", re.S)
    special_proofs = {
        "thm-convolution-cosets": "Section 4 in convolution_cosets.tex",
        "thm-convolution-two-point": "Sections 5.1–5.3 in convolution_two_point.tex",
        "thm-convolution-chain-boundary": "Section 6 in convolution_core.tex",
        "thm-convolution-c3": "Section 4.3 and Corollary 9.3",
    }
    rows = []
    for source in [main_tex] + [paper / name for name in inputs]:
        text = source.read_text()
        for match in pattern.finditer(text):
            label = re.search(r"\\label\{([^}]+)\}", match[3])[1]
            number, page, anchor_page = labels[label]
            proof = special_proofs.get(label,
                "Following proof or explicit calculation in the same source file")
            if match[1] == "definition":
                proof = "Definition; subsequent constructions are verified separately"
            rows.append({
                "statement_id": label, "kind": match[1], "number": number,
                "pdf_page": page, "tex_anchor_page": anchor_page, "title": match[2] or "",
                "source_file": source.name,
                "source_line": text[:match.start()].count("\n") + 1,
                "full_statement_tex": match[3].strip(), "proof_locator": proof,
                "author_check": "2026-12-02 targeted full-proof reading; complete second reading of built text; no human verification",
            })
    write_tsv(paper / (PREFIX + "convolution_statements.tsv"), rows)
    with args.inventory.open(newline="") as stream:
        old = list(csv.DictReader(stream, delimiter="\t"))
    current = {row["statement_id"]: row for row in rows}
    aliases = {
        "lem-convolution-overlap-profile": ("thm-convolution-two-point",
            "Absorbed and strengthened: unequal positive weights and exact profile, Section 5.1"),
        "lem-convolution-maximum-overlap": ("thm-convolution-two-point",
            "Absorbed and strengthened: complete inverse classification and exact orbit defect, Section 5.2"),
        "cor-convolution-involution-profiles": ("cor-convolution-involution",
            "Retained with the exact ambient torsion condition, plus Example 5.2"),
    }
    stronger = {
        "thm-convolution-c3": "Strengthened from the C3 obstruction to all finite odd-order groups by the full coset classification",
        "thm-convolution-two-point": "Strengthened to arbitrary positive two-point weights, all inverse cases, and exact orbit defect",
        "prop-convolution-generator": "Strengthened to arbitrary nonnegative function generators; only common target order is required",
        "prop-convolution-saturation": "Cardinality completeness is unnecessary once a singleton is given; translation saturation proof retained",
        "prop-convolution-four-three": "Strengthened from four-element groups to all finite groups",
    }
    dispositions = []
    for row in old:
        old_id = row["item"]
        new_id, judgment = aliases.get(old_id, (old_id, stronger.get(old_id,
            "Retained, with complete proof or explicit example; current full-proof check found no fault")))
        target = current[new_id]
        dispositions.append({
            "old_item": old_id, "existing_ledger_ids": row["existing_ledger_ids"],
            "new_item": new_id, "new_number": target["number"],
            "pdf_page": target["pdf_page"], "disposition": judgment,
            "old_source": row["current_source"],
            "historical_only_ids": row["historical_only_ids"],
        })
    write_tsv(paper / (PREFIX + "old_convolution_disposition.tsv"), dispositions)
    assert len(rows) == 36 and len(dispositions) == 32
    print(json.dumps({"current_formal_items": len(rows),
        "old_formal_items_with_explicit_disposition": len(dispositions),
        "new_items": sorted(set(current) - {row["item"] for row in old})},
        indent=2))


if __name__ == "__main__":
    main()
