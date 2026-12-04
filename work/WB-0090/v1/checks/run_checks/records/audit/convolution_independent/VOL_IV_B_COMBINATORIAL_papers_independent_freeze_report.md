# Independent reconstruction freeze report

## Verdict

All three designated new main claims are proved from the two frozen statement-only packets: the exact cyclic grading criterion for complements of subgroup cosets, the exact additional torsion-lift condition for a reflection homomorphism, and weighted two-point concentration with its full original-pair equality classification, weak-majorization extension, and exact segment defect. Index two, r = 1, nonnormal subgroups with a normalizing representative, unequal and equal positive weights, zero weight, empty sets, singletons, and full sets are addressed explicitly.

The co-singleton criterion and odd-order/kernel-parity consequences are rederived as corollaries. No candidate proof, prior convolution manuscript, handoff, root derivation, or external mathematical code/output/audit was accessed before this freeze. No literature was consulted. The reconstruction supplies proofs, not a novelty or priority assessment. Its author is GPT-6 Astra Pro (OpenAI), dated 2 December 2026; the separate reasoning-effort setting is not exposed. Independence is same-model independence. There was no human or proof-assistant verification.

## Computational evidence

The delivered standard-library Python program builds and exhaustively checks associative group tables, computes convolution by summing products over ordered element pairs, extracts positive superlevel sets, tests chain inclusion and every generator product, searches all left translations for alignment, and checks every possible cyclic homomorphism generator for reflection. It obtains the candidate constructions from the levels of literal convolution powers, without reading the independently written proof or using its convolution-power formula.

- 186,870 occupied-set/displacement cases and 560,610 literal weighted convolutions were enumerated.
- 16,560 deterministic rational weak-majorization replacements were sampled, including beta = 0.
- 3,066 finite-window tests on Z checked the segment defect and progression equality characterization.
- 6,128 subgroup/normalizer/label-order cases were checked for r = 1 through 8.
- Those include 1,824 index-two cases and 1,168 cases with a subgroup nonnormal in the ambient group.
- There were 3,514 true grading cases, 2,614 false grading controls, and six permitted gradings without a reflection lift.
- The construction checks include 453,514 literal generator products, 96,626 alignment checks, and 72,886 generator reflection checks.
- Explicit false controls distinguish nonmaximal overlap from maximal overlap and fixed-displacement optimality from global extremality. C9 with K = {0, 3, 6}, v = 1, r = 6 is a direct grading-true/reflection-false control. A reflection subgroup of D8 with the central half-turn gives a direct nonnormal-subgroup true control.

All checks passed. The general theorems rest on the full derivations, not on finite testing. Arbitrary chain-cone systems were not exhaustively enumerated; necessity is tested through their forced superlevel sets and proved in general. Interior weak replacements are sampled only; their unrestricted real-valued bound is proved by an explicit polytope decomposition.

## Clean replay and frozen inputs

The program was replayed in an initially empty directory containing exactly the program and the two delivered statement packets. Both packet hashes were checked by the program before any mathematics was computed. The replay completed successfully, and its JSON output and stdout are byte-for-byte identical to the original run. The replay record documents the three initial files, command, interpreter version, exit status, and hashes. The freeze manifest hashes every delivered reconstruction, input, program, output, and replay record; the SHA-256 index also binds the manifest.

Candidate-proof access may begin only after this freeze. Any later comparison or referee report must be saved as a separate later artifact; these frozen files are not to be rewritten.
