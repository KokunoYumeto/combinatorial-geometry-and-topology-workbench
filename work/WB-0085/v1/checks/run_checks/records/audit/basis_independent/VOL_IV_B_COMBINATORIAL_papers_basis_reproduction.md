# Reproduction and limits of the A–C finite checks

Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. 2 December 2026. No human check performed.

The proof is in `VOL_IV_B_COMBINATORIAL_papers_basis_independent_proof.md`. The computation is supporting finite evidence and does not replace that proof.

## Delivered inputs

- `VOL_IV_B_COMBINATORIAL_papers_basis_finite_check.py`: all finite ring definitions and all tests.
- `VOL_IV_B_COMBINATORIAL_papers_basis_requirements.txt`: SymPy 1.14.0, used only for integer Smith normal form.
- `VOL_IV_B_COMBINATORIAL_papers_basis_reproduce.py`: the empty-directory replay harness.

The finite checker reads no mathematical input from any project file. Its ring operations are explicitly implemented. It enumerates primitive vectors by a Bezout search, basis pairs by their determinant, the abelian relations from the presentation, and triangle-preserving permutations from the literal unordered triples. The matrix-generated permutations are enumerated separately. No formula for the expected automorphism set is used to generate that set.

## Running again

To preserve the original frozen files, copy the three delivered inputs into a new directory and run:

```bash
python VOL_IV_B_COMBINATORIAL_papers_basis_reproduce.py
```

The harness first executes the checker in Python isolated mode. It then creates another empty directory, copies in only the checker and dependency declaration, executes the checker there in isolated mode, and requires byte equality of the JSON outputs. The installed Python and SymPy runtime remains a declared dependency. No network and no project imports are used.

Alternatively, in a directory containing only the checker, with SymPy installed, run:

```bash
python -I VOL_IV_B_COMBINATORIAL_papers_basis_finite_check.py
```

The checker prints deterministic JSON. Its assertions cover the positive cases and four deliberately false controls. A successful result has `"status": "PASS"`; the false controls are required to fail the relaxed mathematical claims.

## Actual run

The delivered run used Python 3.12.16 and SymPy 1.14.0. All nine ring presentations were constructed directly. The three exhaustive permutation checks gave 6, 48, and 72 unit-equivariant triangle automorphisms over the rings of orders 2, 3, and the product of two fields of order 2, respectively. Their matrix permutation counts were 6, 48, and 36.

The concrete fresh-directory replay and file digests are recorded in `VOL_IV_B_COMBINATORIAL_papers_basis_replay_report.json`. The original and replayed result SHA-256 digests are both:

`f7efbb04184d39db0088c0612220167c60a178a5df144d3a819d51cf5cc2109c`.

These computations do not establish the theorem for arbitrary rings, infinitely many components, or continuous-function rings. The written derivation handles those cases.
