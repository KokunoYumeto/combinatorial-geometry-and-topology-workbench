# Fresh blind B: exact finite controls

`exact_algebra_checks.py` contains the same 14 assertions executed before target-proof access, including two negative controls. `ORIGINAL_EXECUTION_PROVENANCE.json` retains the exact earlier stdin source as data and records the two I/O-only edits needed for a standalone delivered script; `IO_ONLY.diff` shows them literally. No mathematical expression was changed.

The original JSON output is preserved as `ORIGINAL_RESULT.json`. The required final delivery replay ran once in a new directory containing only the delivered script at launch. It exited 0 with empty stderr and produced byte-identical JSON. `DELIVERY_REPLAY.json`, `REPLAY_STDOUT.txt`, `REPLAY_STDERR.txt` and `REPLAY_RESULT.json` record that run. It used Python and SymPy 1.14.0; it read no manuscript, statement packet, fixture or other worker file. No extra mathematical controls were added.

Run `python exact_algebra_checks.py` in an empty directory containing that script. It writes `RESULT.json` and prints the result and its hash. The checks concern finite algebraic identities; the convergence/extremality proof is in the separately frozen `records/FRESH_BLIND_B.md`. Neither the frozen proof nor its receipt was modified.
