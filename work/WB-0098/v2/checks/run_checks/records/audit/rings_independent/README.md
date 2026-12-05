# Independent ring-configuration audit

This folder contains the completed **statement-only independent reproof** of the F5 weak configuration, the folded 78-vertex configuration, and the nine integral models. It is not the earlier conformal referee audit and is not a manuscript referee report.

**Attribution:** GPT-6 Astra Pro; separate reasoning-effort setting not exposed; no human check.

## Read first

- INDEPENDENT_REPROOF.md: complete mathematical argument, the exact finite-enumeration method, universal base-change proof, controls, correction, and exposure boundary.
- REPLAY_AND_EXPOSURE.json: the actual empty-folder replay and source-exposure record.
- ring_reproof_results.json: concise numerical results and artifact hashes.

The only correction found in the candidate statements is the interchange of their final two names:

| Parameters | Correct type | Correct name |
|---|---|---|
| \((t,t')\) | \(\{5,5/2\}\) | Great dodecahedron |
| \((t',t)\) | \(\{5/2,5\}\) | Small stellated dodecahedron |

## Executable and exact witnesses

ring_reproof.py is self-contained and uses only the Python standard library. Run it in any newly empty directory after copying that file alone:

~~~bash
python -I -S ring_reproof.py
~~~

It writes three deterministic files:

1. ring_reproof_results.json: all target counts, residues, lengths, controls, and hashes.
2. ring_incidence_certificates.json: 6,457 explicit identities proving point distinctions and all cross-rank nonincidences persist over every nonzero base ring.
3. ring_finite_witnesses.json: generated matrices, shortest words, affine-subspace representatives, complete incidence lists, and the folded project's cosets and permutations.

Assertions are proof obligations. The executable refuses optimized mode. No old program, downloaded table, third-party package, or additional data file is required.

The saved empty_folder_rerun directory records the actual replay using this one input. All three outputs matched byte for byte. replay_from_empty.py is the harness; it refuses an existing replay directory. To repeat that harness, use a fresh copy of the bundle without its already saved empty_folder_rerun directory. A simple direct run of ring_reproof.py in a new directory is sufficient to reproduce the mathematical outputs.

## Data conventions

For the three-dimensional affine models, a coefficient pair \([a,b]\) means \(a+bt\); the second coordinate is zero for the integer and F5 cases. The golden relation is \(t^2=1-t\). Modular coefficients are reduced to the canonical residue range. Homogeneous affine matrices are flattened row by row and act on \((x,y,z,1)^T\).

Vertex, line, and plane identifiers are zero-based indices of the supplied representative lists. Group words use generator indices 0, 1, 2 and the stated matrix-product convention. Certificate labels identify the configuration, relation type, and object indices. Each record contains residuals r and coefficients c with \(\sum_i c_i r_i=1\).

For the 78-vertex model, projective matrices are flattened four-tuples, normalized by setting the first nonzero entry to 1 in F13. A permutation list p means \(i\mapsto p[i]\). Edges and faces are sorted lists of vertex identifiers. The folding map identifies original coset indices with folded coset indices.

STATEMENT_INPUT.md is the unchanged statement-only input. It contains other targets that this audit explicitly excludes; no proof of those targets is claimed.

## Completed mathematical checks

- F5: \((V,E,F,G)=(25,75,25,300)\), vertex stabilizer/complement \(12/6\), residue two six-cycles.
- Folded F13 model: \((78,546,364,2184)\), vertex stabilizer/complement \(28/14\), ordinary link two seven-cycles, bipartite residue two fourteen-cycles.
- All nine integral rows: every stated count and maximal shortest-word length; connected face and vertex residues; 6,457 universal unit-ideal certificates; the full affine automorphism assertion for all nonzero base rings.
- The characteristic-five dual-number ring and the distinction between within-row permanence and between-row coalescence.
- Positive and deliberately false controls, followed by isolated empty-folder replay.

