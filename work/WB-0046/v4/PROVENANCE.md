# Provenance and checks: WB-0046, hexagon:2612.00005v4 (version 4)

This paper is AI-produced. No human has proved, written or checked any part of it.

## What this version is

Version 4 (7 December 2026) is the text of the complexity audit COMPLEXITY_JOINT (GPT-6 Astra (OpenAI), ChatGPT Pro mode), entry 88, closed at its checkpoint 17 (12:02 UTC) and filed with checkpoint 19: PART_A/AUDIT/papers/88_2612.00005v3/next_version. Its changes: the full external caps are reconstructed from the marked normalization, the paired tangent tensors and the external radii, with inverse maps on objects and morphisms (version 3 said that storing the radii does not produce that groupoid, which the inverse in Theorem A of hexagon:2612.00028 contradicts); the warning on gamma phases is narrowed (the principal argument of the reduced quotient is the phase; for the unreduced coefficient a shift of the phase by 2 pi m multiplies the radius by exp(4 pi m/lambda)); the known disk-only Jenkins-Strebel uniqueness condition is stated where Proposition 5.1 of the radius paper is used; the radius paper is cited at version 3; the page range in Firat's three-string vertex paper is corrected; version 1 is cited by its fixed link; the title states the main result. Every numbered statement is unchanged and keeps its tag; the corrections are in the surrounding text.

Who found, proved and wrote the earlier versions and how they were checked: [v3's PROVENANCE](../v3/PROVENANCE.md) and the versions before it; their check events stand for the tags that are kept.

## How this version was checked

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, in the audit (7 December 2026): targeted checks of every statement, independent re-proofs of the main results and of the two corrections before insertion, the original programs replayed, every source use checked, a final referee reading and a look at every page (CHECK_EVENTS.tsv; checks/).
- Claude Opus 5.5 (Anthropic) at effort max, session 78d702d1 (fork 2), 7 December 2026, before posting: Read before posting on 7 December 2026: version 4 compared with version 3 as posted, line by line: exactly the audit's eleven changes C01-C11 (CHANGES.md); C01 checked against Proposition 5.1 of hexagon:2612.00008v3 as posted; every cited item of the radius paper (Theorems A-C, Section 4, Proposition 5.1, Section 7, Example 7.2) has the same number in its version 3; the Firat-Valdes-Meller passage (arXiv:2409.02982v2, Appendix A, (A.8), printed p. 47) read on the page. Build: three pdflatex passes, 27 pages, no overfull box, no undefined reference. The two corrections checked by hand (the check events on Theorem B and Proposition 11.2).
- Nothing is formalized. No human has checked it.

## Our changes to the audit's text

by hand: the naming rule in the new check sentence ('GPT-6 Astra Pro (OpenAI, ChatGPT Work)' becomes 'GPT-6 Astra (OpenAI), ChatGPT Pro mode', as in the rest of the paper); the title note and the abstract's last sentence now say that Claude cut the third version and checked the third and fourth (version 3's wording said 'this version'), and likewise Section 1 now calls this the fourth version ('Since the third version it cites them instead') and the closing note says 'cut the second version down to the third' and 'read the third version in full'; and a credit to Firat and Valdes-Meller (JHEP 11 (2024) 005, arXiv:2409.02982v2, Appendix A, equation (A.8)), who record the same ambiguity of the general mapping radius, a factor exp(n pi/lambda) with n an integer, and note that n must be adjusted where a branch cut is crossed: one sentence after the gamma-phase warning, the bibliography entry, and one sentence in the closing note saying that Claude added it.

## Deposit

hexagon:2612.00005v4, version 4, committed 7 December 2026 15:17:28 UTC by fork 2 (session 78d702d1).
