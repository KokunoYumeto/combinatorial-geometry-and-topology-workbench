# Review of E_IVB_TRI

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode. Date: 3 December 2026.

Decision: accept the mathematical additions and the known-work credits, with the editorial integration and provenance qualifications below.

## Scope and provenance

`ITEM.md` identifies this as a posted paper made from an earlier Pro text. I read its supplied original, posted source, complete `changes.diff`, and `CHANGES.tsv`; the latter is a list of pointers, not the coverage boundary. Every material hunk has a verdict below and in `VERDICTS.tsv`. The current integrated successor was read in context. The 2 December checkpoint11 authoring, independent reconstructions, and final referee records are continuation evidence. They are preserved with their historical dates and exposure status; this letter does not relabel them as new whole-paper independent proofs.

Fresh work on 3 December comprises the changed-claim checks, source-locator reopening, deterministic isolated computation replays, editorial integration, three-pass compilation, and actual visual inspection of all final pages. The supplied historical claims about Claude’s review are credited as claims in the posted record; the new computation replays corroborate their numerical conclusions but do not independently establish who performed the historical checks.

## Editorial revisions and their complete justification

The title dedication is accepted and restored in the integrated paper. Attribution now uses the user’s specified identity and mode. Historical Claude Opus5.5 (Anthropic), effort max, checking remains explicitly historical. The abstract states the main result first and has ordinary research-paper length; its last sentence records AI production and the review dates. Its mathematical assertions are unchanged consequences of the displayed theorems, so this edit adds no unstated hypothesis or theorem. Deleting the AI sentence altogether would fail the governing prompt; retaining the old long attribution would unnecessarily lengthen the abstract.

The workbench substitution is revised to the URL expressly required by the active main prompt, `https://github.com/KokunoYumeto/shapes-and-stratifications-workbench`. The records index stays `https://github.com/KokunoYumeto/mathematics-workbenches`. This is a documentary instruction, not a mathematical inference. The title footnote, CC0 dedication, exact series line, and closing dated-review sentence are present. No external publication, repository push, or message to an author is asserted.

Expanded bibliography entries are evaluated individually in `SOURCE_CHECKS.tsv`. A named earlier theorem is an input, not a novelty claim. A contextual comparison does not imply that the cited paper proves the particular construction here. Downloaded third-party text remains outside the deliverable. Only source locators, hashes where bytes were obtained, and this review’s own descriptions are included.
## Fresh finite checks and the precise counterexample

The existing defining-permutation program was copied alone into a new empty directory and executed with `python -I -S`, returning0 with empty stderr. At m=5 it recovered1200vertices,7200edges and4800faces in each surface, and orientation-preserving group order14400. Thus χ=1200−7200+4800=−1200 and the genus is601. It checked the two disjoint edge sets and face sets, every twelve-cycle link, the formulas for θ, λ and f, the two r-fixed vertices, the equality of neighbour sets at the displaced centres, and the link steps±1and±5. The subgroup orders are12,12,2,4,24, the three relevant intersection orders are1,2,1, and all288ordered products are distinct. It also checked m=1,7,25; moduli2and3 and the identity twist supply false controls. These fresh replays corroborate the numerical claims added in the posted method paragraph. They are not described as an exhaustive search for the full symmetric-group automorphism group; that conclusion uses the propagation-from-a-flag proof in the paper.

For completeness, the short noncongruence deduction preserved here is as follows. The modular kernel is normal, U has order12in the quotient, and therefore every cusp has width12. Hsu (1996, Theorem2.3), the cited form of Wohlfahrt’s theorem, implies that a congruence kernel of this geometric level contains Γ(12). In the m=5example the faithful quotient has order14400, whereas |PSL2(Z/12)|=576. A quotient through Γ/Γ(12) cannot have order14400. Hence the kernel is noncongruence. In the integrated family, Proposition3.3 gives the precise kernel Γ(12)∩Γ′(m), and the same comparison576m²>576holds for m>1; at m=1the kernel is Γ(12). This is a deduction from a known theorem, not a new level theorem.

## Known work and exact scope

Grothendieck’s cote79scans130–144 specify the simultaneous simplicial-surface and displaced-link conditions; scan132adds nontriviality. Scan136expressly anticipates further restrictions for the broader recognition programme. Scans248–249and270supply the subgroup-product and pinned-intersection conditions. The current examples satisfy the displayed conditions and disprove their sufficiency for congruence; they do not settle the broader programme.

Babei, Fiori, and Franc (2023; preprint2206.12442v2, §§3.1,3.2.1–3.2.2) already supply the affine modular representation and genus-one isogeny subgroups. The switch to PSL2(Z) is explicit in their §3.2.1. The current kernel formula credits that factor and proves its intersection with Γ(12). The m=5predecessor is credited by Hexagon number. Asciak etal. (2023, §3) supplies the standard parallel-product mechanism. Wilson’s H_j operations (1979, pp560–564) keep the underlying edge graph while changing local order; here the endpoint involution changes from x to λx, giving a disjoint graph. Conder and Širáň (2016, Theorem1) give arbitrary exponent groups at a prescribed valence, but their §3 explicitly does not control face length. That theorem therefore does not already supply this simultaneous triangulation.

Cohn (1966, §2) and Mirzaii and Torres Pérez (2025, §3) are valid ring-theoretic background for residue2,3phenomena. They are not proofs that the displayed construction works exactly under its stated coprimality hypotheses. The successor derives those hypotheses directly and omits these unused contextual references. Its bibliography also omits Conder–Širáň because the retained Asciak comparison covers the relevant current discussion; the removed historical references were nevertheless opened and checked for this letter. Hua (2026, §59) is used with the local hypotheses intact. The auxiliary genus14example only refutes deletion of the local hypothesis from the distance conclusion; it does not contradict the conditional theorem.

The letter changes no theorem or proof in the posted body. The larger uniform family, exact kernel, covering maps and auxiliary statements in this successor are retained checkpoint11 results with their existing independent checks. This continuation does not relabel their earlier proofs as new.

## Delivery and check boundary

The complete integrated source and built PDF are in `next_version/`. Its mathematical body is the restored, independently reviewed checkpoint11 successor. This letter revision changes the abstract, restored title footnote, series attribution where missing, model/mode wording, date and closing review record; no body theorem or proof is silently replaced. The source manifest and assembled-source diff identify the exact relationship to the posted paper. Compilation and all-page visual checks are fresh3December events. The manifest distinguishes all retained historical checking records from this continuation.

A next version in `next_version/`, restoring the title dedication and series attribution, updating the theorem-first abstract and review provenance, and retaining the accepted mathematical additions and exact source credits.
