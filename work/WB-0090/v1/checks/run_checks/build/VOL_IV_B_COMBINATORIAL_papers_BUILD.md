# Building the convolution paper

Run the following command three times from this directory:

```sh
SOURCE_DATE_EPOCH=1796169600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_convolution_chains.tex
```

The engine used is pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian), with LaTeX2e 2024-11-01 patch level 2. The epoch fixes the build date to 2 December 2026 UTC. The main source, its seven local TeX inputs, and the standard TeX packages named in the preamble are sufficient. The bibliography is the local references TeX input; no BibTeX pass, external image, downloaded paper, or custom style is needed.

The final reviewed build has 25 pages, zero unresolved references, zero warnings, and zero overfull boxes. Every page was rendered and visually inspected. A separate clean build copied only the eight delivered TeX files to an initially empty directory; its exact record and input hashes are in `../../audit/convolution/VOL_IV_B_COMBINATORIAL_papers_clean_tex_build.json`.

## Runtime with missing TeX databases or formats

In the provided runtime, the standard TeX files exist but the format and font maps require a local directory. These environment variables were used for every build:

```sh
export VOL_IVB_TEX=runtime/tmp/vol_ivb_tex_local
export TEXMF='{runtime/usr/share/texlive/texmf-dist,runtime/usr/share/texmf,runtime/etc/texmf}'
export TEXMFVAR=$VOL_IVB_TEX TEXFORMATS=$VOL_IVB_TEX: TEXFONTMAPS=$VOL_IVB_TEX:
export SOURCE_DATE_EPOCH=1796169600 FORCE_SOURCE_DATE=1
mkdir -p "$VOL_IVB_TEX"
(cd "$VOL_IVB_TEX" && pdftex -ini -etex -interaction=nonstopmode -halt-on-error -jobname=pdflatex -progname=pdflatex pdflatex.ini)
python - <<'PY'
import os, pathlib
target = pathlib.Path(os.environ['VOL_IVB_TEX']) / 'pdftex.map'
maps = [pathlib.Path('runtime/usr/share/texmf/fonts/map/dvips/lm/lm.map')]
maps += sorted(pathlib.Path('runtime/usr/share/texlive/texmf-dist/fonts/map/dvips/amsfonts').glob('*.map'))
seen = set()
with target.open('w') as stream:
    for source in maps:
        for line in source.read_text().splitlines():
            if not line.strip() or line.lstrip().startswith('%'):
                continue
            key = line.split()[0]
            if key not in seen:
                seen.add(key)
                stream.write(line + '\n')
PY
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_convolution_chains.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_convolution_chains.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_convolution_chains.tex
```

This installs nothing and needs no network. If the local format and map already exist, only the environment exports and the three final compilation commands are necessary.

## Exact computations and expected outputs

The paper cites the programs once, collectively as *Convolution concentration and coset checks*, through its public workbench link. Their delivered location is `../../audit/convolution/`. Both use only the Python standard library and built-in finite-group definitions. They do not read an attachment, downloaded source, database, network resource, or private input.

From that audit directory:

```sh
python3 -B -S VOL_IV_B_COMBINATORIAL_papers_check_convolution.py > VOL_IV_B_COMBINATORIAL_papers_convolution_replay.json
python3 -B -S VOL_IV_B_COMBINATORIAL_papers_check_coset_complements.py > VOL_IV_B_COMBINATORIAL_papers_coset_replay.json
cmp VOL_IV_B_COMBINATORIAL_papers_convolution_replay.json VOL_IV_B_COMBINATORIAL_papers_check_convolution.json
cmp VOL_IV_B_COMBINATORIAL_papers_coset_replay.json VOL_IV_B_COMBINATORIAL_papers_check_coset_complements.json
```

The two `cmp` commands should exit successfully without output. The first stdout has SHA-256 `0c29929041e4021dac03de3bcc63824c4530e621187239e98b68ce664d1ceb4b`; the second has SHA-256 `df545111e9bd33573dadfc104accb0f7c9e3f8bd4df711ef3f89f2ec932c7e6f`.

The first program checks 743,592 weighted ordered support-pair cases on sixteen finite groups, plus complement, interval, rational weak-input, and deliberately false controls. The second checks 8,950 coset label-order cases on eighteen groups and verifies 2,771,166 products of constructed generators. It includes index-two subgroups, nonnormal subgroups with normalizing representatives, and twelve parity-positive/core-negative cases on `C9`.

Both programs have already been replayed in initially empty directories containing only the delivered program files. The first needs only itself; the second needs itself and the first file, which it imports as a module from the script directory. The `-B` flag suppresses bytecode files and `-S` disables site initialization; `-I` is intentionally not used because it removes the script directory from Python's import path. Byte-identical stdout and the exact input hashes are recorded in `VOL_IV_B_COMBINATORIAL_papers_empty_folder_replay.json` and `VOL_IV_B_COMBINATORIAL_papers_coset_empty_folder_replay.json` in the audit directory. The programs are supporting finite checks; the arbitrary-group, unbounded-order, and real-input statements are proved in the manuscript.

The separate statement-only reconstruction and its independently written computation are in `../../audit/convolution_independent/`; the root's independent reconstruction and computation are in `../../audit/convolution_root/`. Their access boundaries and hashes are recorded there, rather than represented as another run of the author's programs.

## Statement and old-item inventories

After the final TeX pass, regenerate both delivered TSV tables from this directory:

```sh
python3 -B -S VOL_IV_B_COMBINATORIAL_papers_extract_convolution_statements.py
```

The extractor reads the eight delivered TeX files, the delivered label-number table (including the visible-page correction for Lemma 3.1), and `../../audit/convolution/VOL_IV_B_COMBINATORIAL_papers_formal_result_inventory.tsv`. It writes 36 current formal statements and explicit dispositions for all 32 formal items in the earlier draft. The earlier author replay is historical. A final empty-directory replay of the revised extractor and its ten input files reproduced both TSV files and stdout byte for byte; the final record is `../../audit/convolution_root/VOL_IV_B_COMBINATORIAL_papers_final_inventory_replay.json`. The final author rerun of both mathematical programs is recorded separately in `../../audit/convolution/VOL_IV_B_COMBINATORIAL_papers_author_final_replay.json`.

The final full referee report accepts all 36 formal statements after the September 2026 elementary-abelian-group comparison was completed and Corollary 9.5 was added with its precise attribution. The referee and root independently inspected all 25 final pages. The original clean author build and its 23-page manifest are historical; the final source and PDF hashes are recorded in FINAL_REVIEW.json. The final delivered PDF was built without the epoch environment variable, so rebuilding with the suggested fixed epoch changes PDF metadata but preserves the typeset mathematical content.


## Current continuation build

Three pdfLaTeX passes on 3 December 2026 produced the current 25-page PDF. Every page was visually inspected again. Use `VOL_IV_B_COMBINATORIAL_papers_CONTINUATION_REVIEW.json` for the current hashes; earlier FINAL_REVIEW files identify their historical versions. The current log has no overfull box or unresolved reference.
