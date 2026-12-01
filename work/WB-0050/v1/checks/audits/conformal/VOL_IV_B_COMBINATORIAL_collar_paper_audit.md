# Final collar-paper audit

Date: 30 November 2026. Reader and assembler: GPT-6 Astra (OpenAI;
reasoning effort not exposed by runtime), current root worker.

**Complete.** Both main theorems and all four supporting statements have
complete proofs in the standalone paper. There is no unresolved proof
gap in a claimed theorem. The broader request for a closed-form metric
in arbitrary proposed disk parameters is explicitly left outside the
proved conclusion; it is not silently recorded as solved.

## Readings and independent checks

All relevant cote67 mathematical notes and notes were read substantively
before completion; reading certificates distinguish full readings from
earlier partial extracts. The source comparison uses the transcription
of record at scans020–021, its doubts and later audit. It confirms a
question about comparing metrics, with no monotonicity theorem asserted
by Grothendieck. Source provenance is in the separate inventory tables.

The independent general proof was frozen at 15:03:49 UTC, SHA256
`a86b15ea6f71c4b9b128a0bfb60bd8a71f09080c467199a15df5173f75d63453`.
The fixed nonlinear proof was frozen at 15:11:40 UTC, SHA256
`31084833b519512b9d12053b59593f2690122258d30061dcbbf97dd75fbf63b7`.
Both are separate same-model reconstructions from statement and published
background, before source-proof exposure. The root subsequently read
both complete proofs and requested no correction. Their freeze and
exposure records remain separate from later readings.

The full 560-line assembled source received a prior-exposed expert
reading by another worker. Its report is
`audits/surface/VOL_IV_B_COMBINATORIAL_collar_full_expert_check.md`,
SHA256 `aec092f054de33ff30856bd7471f7116abaeccea9a74942adebed379529afe72`.
It rederived every sign, both proofs of the universal response and every
constant in the fixed nonlinear example. It passed without substantive
correction. The exact reviewed TeX hash is preserved in that report.

The root then read the complete 11-page PDF as a newcomer, page by page,
and visually inspected every page using PyMuPDF renders. A final edit
removed the unnecessary background assertion about uniqueness of pants
from their lengths; no theorem or proof changed. Only pages2–3 changed
visually, and both were rendered and inspected again. The final PDF and
source hashes are in the build manifest. The bibliography title of
McMullen's book was also checked against its downloaded title page.

## Mathematical checks

The sign convention is outward curvature g(nabla_T T,n) and Laplacian
div grad. It gives normal derivative k_g, positive tanh(d) for an inward
equidistant cut, and graph linearization a−a''. Coercivity removes any
Neumann compatibility condition. The arbitrary-identification derivative
is unchanged because the initial conformal factor is zero.

The exact separated solution e^(−kt)(k−tan t) has the required ODE and
boundary values. The cutoff error is exponentially small in frequency;
the constant Neumann barrier controls its global correction. The second
proof checks the O(1/k) mean, the lower bound proportional to k on the
Fourier coefficient and the admissible H1 test-function extension. Both
proofs fix the frequency before sending the cut size to zero.

The fixed example uses full disjoint collars after doubling, a C2 quintic
cutoff and the globally defined function epsilon(2000+2Q+H). The bulk
margin is −9971/25 times epsilon. Every term in the normal derivative and
curvature is bounded, including the tangential derivative and denominator
correction. The boundary margin exceeds 0.98 after normalization. The
positive-part energy comparison is valid even where the upper function
is negative, since exp(2U)−1 is at least 2U for every real U. The strict
−2999 epsilon bound follows at the specified crest, and the area identity
forces a positive value elsewhere.

The source program was read and rerun after its path-only portability
edit, then rerun once more against the final manuscript. It verifies the
symbolic mode/cutoff identities and exact rational budgets. Output SHA256:
`d963eac9a0b7298f5bd19a47b534c29999e844a1932b72ce3c8717c809fee362`.
This is an algebraic check, not a proof-assistant certificate or numerical
PDE computation. The full analytic proof remains in the paper.

## Bibliographic and layout checks

All four bibliography entries support only opened, matched material.
Rupflin's primary TeX was read at Lemma2.1 and Lemma2.9(ii), equation2.22;
the boundary sign is converted explicitly. McMullen's Theorem2.18 and
proof, pp.22–24, provide the collar convention. The primary TeX and
journal version of Hassannezhad–Métras–Perrin were read at Theorem3.8
and its proof, with its geodesic-boundary hypothesis preserved. Full
download/source hashes and searches remain in LITERATURE.md and the
source-download records. No downloaded source is copied into a deliverable.

The final build has 11 pages and zero overfull boxes, underfull boxes,
warnings or undefined references. Equations fit the text block, the
cutoff cases are readable, theorem/proof boundaries are clear and the
closing references are complete. The paper contains no run labels,
internal statement IDs, local paths or source-copy figures. Author line
is empty, both required URL macros occur once, the overview has the
required heading, main theorems are lettered and the closing note is CC0.
