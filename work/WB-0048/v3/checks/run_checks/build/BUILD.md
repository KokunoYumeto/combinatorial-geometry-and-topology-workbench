# Historical checkpoint11 build and checks

Work from this directory. The manuscript uses standard TeX Live packages and manual APA-style author–year references through `natbib`; no BibTeX pass is needed.

```sh
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_profinite_operations.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_profinite_operations.tex
python -I -S code/operations_check.py > checks/operations_check.json
```

The checker is original to this revision and uses only the Python standard library. Its complete permutation closure on 96 points is deterministic. Main theorem proofs do not depend on execution of this program. `checks/A4_STRUCTURE_PROOF.md` records the derivation of the new structural theorem and its exposure status. The separately owned `audit/operations_root/` contains the root's independent statement-only reconstruction and its original checker; the writing agent does not relabel that work as its own.

All downloaded literature and extracted external text stay outside the deliverable tree. The authoring manifest records input hashes and inspection locators, not copied sources. The supplied TeX inputs, original checker, records, and built PDF are sufficient to build and inspect this paper.

The original `checks/AUTHORING_MANIFEST.json` remains the historical16-page authoring freeze. The dated `VOL_IV_B_COMBINATORIAL_papers_FINAL_REVIEW.json` in this directory is its explicit final successor: it records the accepted17-page mathematical review and the final editorial attribution update.

## Execution image used for this build

The installed engine was pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian), with LaTeX2e 2024-11-01 patch level 2. This image's standard format lookup was incomplete. A format and font map already prepared by the parent were used with these environment variables:

```sh
export TEXMF='{runtime/usr/share/texlive/texmf-dist,runtime/usr/share/texmf,runtime/etc/texmf}'
export TEXMFVAR=runtime/tmp/vol_ivb_tex_local
export TEXFORMATS=runtime/tmp/vol_ivb_tex_local:
export TEXFONTMAPS=runtime/tmp/vol_ivb_tex_local:
```

The repair does not alter the manuscript or require downloaded TeX packages. A normal complete TeX Live installation needs no override. The final three passes produce17pages with zero warnings, unresolved references, overfull boxes and underfull boxes. Root actually displayed and inspected all17pages of this final PDF. The historical numbered authoring passes remain records of their earlier16-page state.

## Final review

Root independently reconstructed the original index and witness statements before proof exposure. A further uninvolved worker independently reconstructed all final main statements, including the new tetrahedral module structure and full-image comparison, before opening the candidate proof. That worker then read all621lines of the assembled source, every proof and primary-source comparison, resolved OR-1–OR-3, and inspected every final17page. Root subsequently read the entire assembled source as the second reader, checking both mathematics and exposition. The independent structure reconstruction and author proof are distinct arguments.

After final referee acceptance root only added the explicit production date and organization to the abstract; no mathematical statement, proof, formula, or citation changed.

## 3 December 2026 letter continuation

The preceding final-review descriptions refer to the preserved2December checkpoint11 state. The fresh letter successor restores the title footnote, keeps the required series and record links, makes the abstract theorem-first and concise, and adds a dated review sentence with historical credit separated. No mathematical body statement or proof changed in this letter continuation. Three new build passes returned0; the resulting PDF has 17pages and no warnings, unresolved references, overfull boxes or underfull boxes. All pages were rendered, displayed and visually inspected by the letter reviewer. The current PDF SHA-256 is `8cd13a44fdca971d075ec20ea87324d91a5f2dbd545fc01c238fbc6a6e9dd746`. Fresh evidence is in `../../audit/continuation_operations_tri/`; the historical final-review JSON is intentionally retained as historical evidence.
