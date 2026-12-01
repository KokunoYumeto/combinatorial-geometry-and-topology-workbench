# First conformal paper: proof and reading audit

Date: 30 November2026. Checker: GPT-6 Astra (OpenAI), current run, reasoning
effort not exposed by the runtime. This record is not a human check.

## Mathematical check

The main proof was checked line by line against its local collar construction.
The core developing map `i exp(zeta)` continues across the seam. The unit-cap
coordinate is `exp(2*pi*i*zeta/ell)`, yielding exponent `-i*ell/(2*pi)`.
The Schwarzian convention is `f'''/f' - 3/2*(f''/f')^2`; its double-pole
coefficient is `(1+(ell/(2*pi))^2)/2`, including cusp coefficient1/2.

The logarithmic-derivative identity is an identity of meromorphic forms on
the universal cover, so it requires no global logarithm. Infinite-order
peripheral holonomy proves that the lifted cap is its full universal cover.
Its developing image is C*. A faithful free group of rank at least2 cannot
preserve a two-point set: its index-at-most2 diagonal subgroup would force
two noncommuting free-generator squares to commute. A deck translate thus
contains a simple zero or pole. Local univalence gives residue±1 and forces
the proportionality constant±1. Equality of all nonnegative lengths follows
from the projective coefficients. Mondello's theorem is used only for the
last core/cap uniqueness conclusion.

The independent statement-only re-proof by a separate current-run instance
of the same model is frozen in
`audits/surface/VOL_IV_B_COMBINATORIAL_conformal_blind_reproof.md`.
That checker had not opened the conformal draft or its proofs. Its local-model
condition was discharged by the explicit calculation just described and now
printed as Lemma3.2. This event is an independent same-model re-proof, not
independent human verification or formal verification.

All auxiliary results were checked: the forgetting corollary is the immediate
contrapositive at a changed positive end; the three-puncture formula is known
and credited to Fırat; the coefficients b,c follow by comparing the simple
pole and constant term; the two examples give1/2 and5/4; concentric rescaling
changes the linear coefficient only. The source program
`code/VOL_IV_B_COMBINATORIAL_cap_jets.py` was newly written and run with
SymPy1.14.0. All exact assertions passed. The JSON is an algebra check only.

## Reading the manuscript and the readers' notes

The source wording used by the paper was read in the transcription of record:
cote67 scans64–82, especially65–68 and75–81. The own-length dependence on
scan68 is explicitly tentative, so it is called a suggestion, not an established
theorem or settled conjectural package. The doubts and changes for65–68 in
K67-04 and75–81 inK67-05 were checked. The uncertain words at68.01–.04
concern an abbreviation, a parenthesis, and singular/plural; none changes
the own-length clause. The target notation at75–81 includes substantial
diagram and wording ambiguity, so the cusp interpretation is made an
explicit convention, not silently reconstructed as the unique manuscript
meaning. No transcription was changed, and no doubtful ink was resolved
merely because the mathematics suggests a convenient reading.

Root read K67-04 andK67-05 mathnotes and the relevant Pro053–101 notes.
The inventory worker subsequently completed all remaining designated
cote67 mathnotes/notes including Pro002–052, K67-01/02/03/06 and all six
Codex notes files. Its coverage/disposition record documents the ranges.
No additional one-cap theorem was found. Michel Hua's extremal-length
orange-cell obstruction and Koebe obstruction are not claimed here.

## Two readings and visual QA

The expert reading checked the local projective extension, cap-lift
incompressibility, holonomy argument, residue step, cusp case, rational
connection, coefficient expansions and precise use of Mondello. The newcomer
reading checked that core, cap, cusp, length vector, marking, projective
connection and radius/full-disk distinction are introduced before use; that
the source question precedes the theorem; and that the proof overview explains
where each assumption enters.

The PDF was built using pdfLaTeX1.40.26 (TeX Live2025/dev/Debian), BibTeX,
and latexmk4.86. It has7pages. Each page was rendered by Poppler at110dpi
and opened for visual inspection. All equations, theorem headings, page
breaks and reference entries are legible, with no clipping or overlap.
The build log has zero overfull boxes, zero underfull boxes and no unresolved
cross-reference/citation. A final bibliography-only cleanup moved verification
flags into nonprinting BibTeX annotations; the final page was re-inspected.

## Environment repair

The installed TeX files lacked filename databases, format files and font maps.
Tectonic's default-bundle download returned403. The existing local TeX source
was used to build a pdfLaTeX format, and standard installed Latin Modern and
AMS maps were enabled in the user configuration. No third-party source is
included in the deliverable. Exact reconstruction instructions are recorded
in the environment-repair script, separate from the normal standalone build.
