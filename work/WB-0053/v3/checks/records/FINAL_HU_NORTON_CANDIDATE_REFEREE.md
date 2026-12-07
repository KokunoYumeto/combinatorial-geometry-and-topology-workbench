# Final Hu–Norton candidate: independent referee supplement

## Decision

**Approved at the mathematical-preservation, source-credit, and stored-diff levels. No fix is required by this check.**

This supplement binds the final TeX candidate to SHA-256

`c6a9b8cdf57b3893f563ff4071f13d37187c2d919e1aa6a988a178601e245870`.

The file is **62,765 bytes and 727 lines**. The first clock recorded for this final delta check was **2026-12-07 04:00:39 UTC**; the successful diff replay and final hash comparison were completed by **04:01:59 UTC**.

The previous whole-candidate referee report remains unchanged. Its candidate, SHA-256 `cb034b44c836cf7c56cbd07dd67797431f9ab36dbfa2e33fe350d02465fbe4ac`, was retained at `/tmp/paper5_final_diff_check_7AbUQj/isotopic_cuts_canonical_tangent_tensors.tex`. I independently rehashed that retained file before comparing it with the new candidate.

## 1. Complete delta from the previously approved candidate

The complete `diff -u` between the retained prior candidate and this final candidate has exactly three changes. I read all three hunks and their full current source contexts.

### A. Exact approved methods sentence

The existing Yamada paragraph now includes the literal independently approved sentence:

```tex
Hu and Norton give a convergent recursive construction of normalized Abelian differentials under simultaneous plumbing \cite[Theorem~3.3, equations~(3.3) and~(3.9); Remark~3.5; \S5.3]{HuNorton}.
```

It occurs between the existing Yamada attribution and the existing sentence identifying this paper's normalized four-point coefficient. It matches `NONAUTHOR_HU_NORTON_CHECK.md/json` exactly. That primary-source check proves the auxiliary stable genus-two construction, exact coordinate and cycle maps, the source's A-period normalization by \(2\pi i\), and the actual period limit recovering \(\Lambda(t)\). It also records the exact limited effect of five v2 source cautions. The final candidate credits the supported construction without importing the problematic general-period formulas into a target proof.

### B. Exact versioned bibliography entry

The new entry is:

```tex
\bibitem{HuNorton}
Xuntao Hu and Chaya Norton.
\newblock General variational formulas for Abelian differentials, 2018.
\newblock arXiv:1706.05366v2, Theorem 3.3, equations (3.3) and (3.9),
  Remark 3.5 and \S5.3.
\newblock \url{https://arxiv.org/abs/1706.05366v2}.
```

The authors, title, version, year, and numerical locators agree with the actual primary PDF/TeX inspected in the independent nonauthor report. The title's sentence capitalization preserves the same title. The primary PDF's version date is 16 May 2018. The citation key used by the new sentence matches this entry.

### C. Closing check sentence

The existing single version-3 sentence now reads:

```tex
Version~3 (7 December 2026): GPT-6 Astra Pro (OpenAI, ChatGPT Work) checked this paper, added the Radnell--Schippers, Yamada, Hu--Norton and Erbin credits, and corrected the title and version of the radius-paper citation.
```

The only new content in this closing sentence is the Hu–Norton name and accompanying list punctuation. It accurately records the added credit. The historical check paragraphs remain unchanged.

## 2. Original mathematics remains unchanged

I also generated and read the complete diff directly from the deposited source to the final candidate. The deposited source was independently rehashed as

`1c3a949058d3e527989d4dea9a7b2c11389f452ee982964af44511a460c9434f`.

Every changed hunk belongs to the previously reviewed date, credit paragraphs, bibliography entries/title correction, or the closing version-3 sentence. No change lies inside an original mathematical statement, proof, numbered equation, or aligned display. The complete delta therefore verifies that every such original block is byte-identical, with its labels and order preserved.

The corresponding independent source counts are:

| Original mathematical material | Deposited source | Final candidate | Result |
|---|---:|---:|---|
| Named statement environments, including Definition 1.1 | 19 | 19 | All unchanged |
| Proof environments | 17 | 17 | All unchanged |
| Numbered equation labels | 22 | 22 | All unchanged |

The 22 numbered equations consist of 18 `equation` environments and one numbered line in each of four `align` environments; the other aligned lines retain their original `\notag` directives. The earlier full mathematical review in `SOURCE_COMPARISON_AND_REFEREE.md/json` consequently applies to this candidate without a new mathematical amendment. The earlier whole-candidate review plus this complete three-change delta supplies the reading continuity; this supplement does not claim another independent line-by-line rereading of all 727 lines.

## 3. Actual stored diff: complete reading and fresh replay

The root updated `next_version.diff` during this check. I read the complete updated file, independently verified its hash, and applied that actual stored diff to a fresh copy of the exact deposited source.

| Item | Observed value |
|---|---|
| Stored diff SHA-256 | `8c2604e46d5aec319b8c721d8958c3e076afe761e0ddf691300d20d314aa4013` |
| Fresh replay directory | `/tmp/paper5_final_hn_diff_check_gLZfxC` |
| Initial directory check | `ls -A` produced no entries, exit 0 |
| Input | Copy of the exact deposited source named `isotopic_cuts_canonical_tangent_tensors.tex` |
| Replay command | `patch --batch -p1 < /workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/05_2612.00028v2/next_version.diff` |
| Working directory | The fresh replay directory above |
| Patch exit code | 0 |
| Patch stdout | `patching file isotopic_cuts_canonical_tangent_tensors.tex` followed by a newline |
| Rejected or failed hunks | None |
| Patched source SHA-256 | `c6a9b8cdf57b3893f563ff4071f13d37187c2d919e1aa6a988a178601e245870` |
| Direct `cmp` with final candidate | Exit 0, no output |

This is the actual shipped diff's successful replay, rather than a comparison with an independently generated diff's formatting. The stored diff precisely reproduces the final candidate.

## 4. Scope and preservation

No manuscript edit or new proof was made by this reviewer. No bespoke verification program was written or run. The checks used standard file-reading, diff, patch, comparison, counting, and hashing utilities. Their commands and observed results are recorded above and in the machine receipt.

This is the final source and mathematical-preservation supplement. The root owns the final build and complete rendered-page inspection. This report does not claim independent PDF rendering or page inspection. The previous frozen blind proof, earlier referee reports, and the independent Hu–Norton source report are preserved.
