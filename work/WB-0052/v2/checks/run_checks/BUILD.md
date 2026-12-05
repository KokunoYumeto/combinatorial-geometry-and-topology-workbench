# Building this paper

Run from `predeposit/LOCAL-triangulated_surfaces/v0-predeposit/paper` using a normal TeX Live installation with the packages named in the source:

```sh
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_triangulated_surfaces.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_triangulated_surfaces.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_triangulated_surfaces.tex
```

The delivered PDF and all its own TeX components are beside one another. The build records under `checks/build/` preserve the prior observed passes, with machine-specific path prefixes removed. The current source bytes are unchanged. Rebuilding may change PDF timestamps and identifiers, so byte identity of a new PDF is not promised. The page-review records describe the actual prior visual review; running a renderer does not create another visual inspection. Runtime packages are software dependencies, not undeclared research-file inputs.
